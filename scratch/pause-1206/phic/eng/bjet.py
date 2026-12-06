"""RIG-S2: truncated Taylor jets in (u, v, x) with ball coefficients (g0/jets.py's conventions: c[alpha] = f_alpha/alpha!,
shape (K, *grid)).  Jet arithmetic is polynomial in the coefficients and uses each function only at the constant term,
so with ball coefficients every operation is inclusion-isotone: if the input balls contain the jets of the fields at
every point of a cell, the output balls contain the jet of the result at every point of that cell (the natural interval
extension), and at a point (thin balls) they enclose the exact jet with the rounding included.

RIG-FAST (drop-in for rig2/bjet.py, same API): products skip the coefficient pairs in which either factor is
identically zero (every stored number exactly 0, so the factor is the zero function and the term is exactly 0), and
broadcast without materialising the operands; a jet times a coefficient multiplies only the nonzero slots;
compose_chart uses the separable form when each chart jet depends on its own variable only (t on u, sigma on v, x on
x: the case of cells.py), which needs a handful of coefficient products instead of hundreds.  Every result is the same
sum of the same products as before, so the enclosure argument is unchanged; only exact zeros are skipped."""
import itertools, math
from fractions import Fraction
import numpy as np
import ball as BL
from ball import Ball, U

_CACHE = {}
_PAIRS = {}


def basis(N):
    if N in _CACHE:
        return _CACHE[N]
    idx = [a for d in range(N + 1) for a in itertools.product(range(d + 1), repeat=3) if sum(a) == d]
    pos = {a: i for i, a in enumerate(idx)}
    K = len(idx)
    M = np.zeros((K, K, K))
    for i, a in enumerate(idx):
        for j, b in enumerate(idx):
            c = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            if sum(c) <= N:
                M[pos[c], i, j] = 1.0
    fact = np.array([math.factorial(a[0]) * math.factorial(a[1]) * math.factorial(a[2]) for a in idx], float)
    pr = sorted((pos[(a[0] + b[0], a[1] + b[1], a[2] + b[2])], i, j) for i, a in enumerate(idx) for j, b in enumerate(idx)
                if sum(a) + sum(b) <= N)
    PK = np.array([p[0] for p in pr]); PI = np.array([p[1] for p in pr]); PJ = np.array([p[2] for p in pr])
    starts = np.searchsorted(PK, np.arange(K)); cnt = np.diff(np.append(starts, len(PK)))
    _PAIRS[N] = (PI, PJ, starts, cnt, PK)
    _CACHE[N] = (idx, pos, M, fact)
    return _CACHE[N]


def _nz(c):
    """boolean array over the jet axis: True where the coefficient is not identically zero"""
    if hasattr(c, 'g'):                                         # tm.TM
        ax = tuple(range(1, c.mid.ndim))
        return (c.mid != 0).any(axis=ax) | (c.g != 0).any(axis=(0,) + tuple(range(2, c.g.ndim))) | (c.rad != 0).any(axis=ax)
    if hasattr(c, 'c') and not isinstance(c, Ball):             # tmk.TMK
        return c.c.any(axis=(0,) + tuple(range(2, c.c.ndim))) | np.asarray(c.rad != 0).any(axis=tuple(range(1, c.rad.ndim)))
    ax = tuple(range(1, c.mid.ndim))
    return (c.mid != 0).any(axis=ax) | (np.asarray(c.rad) != 0).any(axis=ax)


def _cdim(x):
    """the data shape of a coefficient container"""
    return x.shape


class BJet:
    __array_priority__ = 3000

    def __init__(self, c, N):
        self.c = c if hasattr(c, "coerce") else BL.asball(c)
        self.N = N

    @staticmethod
    def const(val, N, shape=None, like=None):
        idx = basis(N)[0]
        val = (like.coerce(val) if like is not None else BL.asball(val)) if not hasattr(val, 'coerce') else val
        shape = val.shape if shape is None else tuple(shape)
        c = val.zeros((len(idx),) + shape, val.is_complex)
        c[0] = val.broadcast_to(shape)
        return BJet(c, N)

    @staticmethod
    def var(k, val, N):
        idx, pos, _, _ = basis(N)
        val = BL.asball(val) if not hasattr(val, 'coerce') else val
        c = val.zeros((len(idx),) + val.shape)
        c[0] = val
        if N >= 1:
            e = [0, 0, 0]; e[k] = 1
            c[pos[tuple(e)]] = val.coerce(np.ones(val.shape))
        return BJet(c, N)

    @staticmethod
    def from_derivs(d, N):
        idx, pos, _, fact = basis(N)
        shape = d[(0, 0, 0)].shape
        c = BL.zeros((len(idx),) + shape)
        for i, a in enumerate(idx):
            c[i] = d[a] / fact[i]
        return BJet(c, N)

    @property
    def val(self): return self.c[0]

    def deriv_value(self, a):
        idx, pos, _, fact = basis(self.N)
        return self.c[pos[tuple(a)]] * fact[pos[tuple(a)]]

    def _coerce(self, o):
        if isinstance(o, BJet):
            return o
        o = self.c.coerce(o)
        return BJet.const(o.broadcast_to(self.c.shape[1:]), self.N)

    def __add__(self, o): return BJet(self.c + self._coerce(o).c, self.N)
    __radd__ = __add__
    def __neg__(self): return BJet(-self.c, self.N)
    def __sub__(self, o): return BJet(self.c - self._coerce(o).c, self.N)
    def __rsub__(self, o): return self._coerce(o) - self

    def _scale(self, o):
        """self * o for a coefficient o (not a jet): only the slots that are not identically zero are multiplied"""
        o = self.c.coerce(o)
        nz = _nz(self.c)
        if nz.all():
            return BJet(self.c * o, self.N)
        sh = np.broadcast_shapes(self.c.shape[1:], o.shape)
        out = self.c.zeros((self.c.shape[0],) + sh, self.c.is_complex or o.is_complex)
        if nz.any():
            w = np.nonzero(nz)[0]
            out[w] = self.c[w] * o
        return BJet(out, self.N)

    def __mul__(self, o):
        if not isinstance(o, BJet):
            return self._scale(o)
        basis(self.N); PI, PJ, starts, cnt, PK = _PAIRS[self.N]
        a, b = self.c, o.c
        sh = np.broadcast_shapes(a.shape[1:], b.shape[1:])
        keep = _nz(a)[PI] & _nz(b)[PJ]
        L = a.shape[0]
        out = a.zeros((L,) + sh, a.is_complex or b.is_complex)
        if not keep.any():
            return BJet(out, self.N)
        PIk, PJk, PKk = PI[keep], PJ[keep], PK[keep]
        uq, st, cn = np.unique(PKk, return_index=True, return_counts=True)
        npair = len(PIk)
        tot = npair * (int(np.prod(sh)) if sh else 1)
        CH = 1 << 16
        if tot <= CH or not sh or sh[0] == 1 or len(a.shape) != len(sh) + 1 or len(b.shape) != len(sh) + 1:
            pr = a[PIk] * b[PJk]                                    # (npair,) + sh, broadcast in the product
            out[uq] = pr.segsum(st, cn)
        else:
            step = max(1, CH // (tot // sh[0]))
            for s0 in range(0, sh[0], step):
                sa = a[PIk] if a.shape[1] == 1 else a[PIk, s0:s0 + step]
                sb = b[PJk] if b.shape[1] == 1 else b[PJk, s0:s0 + step]
                pr = sa * sb
                n0 = pr.shape[1]
                out[uq, s0:s0 + n0] = pr.segsum(st, cn)
        return BJet(out, self.N)
    __rmul__ = __mul__

    def _series(self, coeffs):
        d = BJet(self.c.copy(), self.N); d.c[0] = self.c.zeros(self.c.shape[1:])
        out = BJet.const(coeffs[0], self.N, self.c.shape[1:])
        p = None
        for k in range(1, self.N + 1):
            p = d if p is None else p * d
            out = out + p * coeffs[k]
        return out

    def recip(self):
        f0 = self.c[0]; r0 = f0.recip()
        co = [r0]; t = r0
        for k in range(1, self.N + 1):
            t = -(t * r0); co.append(t)
        return self._series(co)

    def __truediv__(self, o):
        if not isinstance(o, BJet):
            return BJet(self.c / o, self.N)
        return self * o.recip()

    def __rtruediv__(self, o): return self._coerce(o) * self.recip()

    def exp(self):
        e0 = self.c[0].exp()
        return self._series([e0 / float(math.factorial(k)) for k in range(self.N + 1)])

    def log(self):
        f0 = self.c[0]; r0 = f0.recip()
        co = [f0.log()]; t = f0.coerce(np.ones(f0.shape))
        for k in range(1, self.N + 1):
            t = t * r0
            co.append(t * Ball(np.array((-1.0) ** (k + 1) / k), np.array(2 * U / k)))   # 1/k as a Ball (RIG-AUD1)
        return self._series(co)

    def pow(self, p):
        f0 = self.c[0]
        p = float(p)
        co = []
        b = BL.asball(np.array(1.0))
        if all(Fraction(p - k) == Fraction(p) - k for k in range(self.N + 1)):      # p - k exact in binary64
            for k in range(self.N + 1):
                co.append(f0.pow(p - k) * b)       # b = C(p, k) as a ball
                b = b * float(p - k) / float(k + 1)
        else:                                      # f0^(p-k) = f0^p (1/f0)^k; p - k as the Ball p - k (RIG-AUD1)
            t = f0.pow(p); ir = f0.recip()
            for k in range(self.N + 1):
                co.append(t * b)
                b = b * (BL.asball(np.array(p)) - float(k)) / float(k + 1)
                t = t * ir
        return self._series(co)

    def sqrt(self): return self.pow(0.5)

    def d(self, k):
        idx, pos, _, _ = basis(self.N)
        idx2 = basis(self.N - 1)[0]
        out = self.c.zeros((len(idx2),) + self.c.shape[1:], self.c.is_complex)
        for i, a in enumerate(idx2):
            b = list(a); b[k] += 1
            out[i] = self.c[pos[tuple(b)]] * float(a[k] + 1)
        return BJet(out, self.N - 1)

    def trunc(self, M):
        n = len(basis(M)[0])
        return BJet(self.c[:n].copy(), M)


def _mark_const(t):
    """for a TMK slot that is verified constant (c[1:] exactly zero), set the hint that enables the scalar fast path"""
    if hasattr(t, '_cst') and not t._cst and not t.c[1:].any():
        t._cst = True
    return t


def _univariate(dj, k, N):
    """if the displacement jet dj depends on variable k only, the list tau[p] (p = 1..N) of its coefficients of
    z_k^p (None where identically zero); otherwise None"""
    idx, pos, _, _ = basis(N)
    nz = _nz(dj.c)
    tau = [None] * (N + 1)
    for i, a in enumerate(idx):
        if not nz[i]:
            continue
        if i == 0 or any(a[j] for j in range(3) if j != k):
            return None
        tau[a[k]] = _mark_const(dj.c[i])
    return tau


def _upowers(tau, N):
    """P[m][p] = [z^p] (sum_j tau_j z^j)^m for m, p <= N (None where identically zero; P[0][0] = 'one')"""
    P = [[None] * (N + 1) for _ in range(N + 1)]
    P[0][0] = 'one'
    for m in range(1, N + 1):
        for p in range(m, N + 1):
            acc = None
            for j in range(1, p - m + 2):
                if tau[j] is None or P[m - 1][p - j] is None:
                    continue
                t = tau[j] if P[m - 1][p - j] == 'one' else P[m - 1][p - j] * tau[j]
                acc = t if acc is None else acc + t
            P[m][p] = acc
    return P


def _is_one(t):
    """True if t is the exact constant 1 (every stored number exactly 1 or 0 as appropriate)"""
    if isinstance(t, str):
        return True
    if hasattr(t, 'c') and not isinstance(t, Ball):
        return bool(np.all(t.c[0] == 1.0) and not t.c[1:].any() and not np.any(t.rad))
    if hasattr(t, 'g'):
        return bool(np.all(t.mid == 1.0) and not np.any(t.g) and not np.any(t.rad))
    return bool(np.all(t.mid == 1.0) and not np.any(t.rad))


def compose_chart(Fd, tj, sj, xj, N):
    """F(t(u), sigma(v), x) as a jet in (u, v, x): Fd dict alpha -> ball of d^alpha F/d(t, s, x)^alpha (at the point, or
    enclosing its values over the cell), tj, sj, xj jets of t, sigma, x (ball coefficients)."""
    idx, pos, _, fact = basis(N)
    zero = tj.c.zeros(tj.c.shape[1:])
    dt = BJet(tj.c.copy(), N); dt.c[0] = zero
    ds = BJet(sj.c.copy(), N); ds.c[0] = sj.c.zeros(sj.c.shape[1:])
    dx = BJet(xj.c.copy(), N); dx.c[0] = xj.c.zeros(xj.c.shape[1:])
    taus = [_univariate(dj, k, N) for k, dj in enumerate((dt, ds, dx))]
    if all(t is not None for t in taus):
        return _compose_separable(Fd, taus, N)
    pw = {}
    for name, dj in (('t', dt), ('s', ds), ('x', dx)):
        pw[name] = [BJet.const(dj.c.coerce(1.0), N, dj.c.shape[1:])]
        for k in range(1, N + 1):
            pw[name].append(pw[name][-1] * dj)
    out = None
    for i, a in enumerate(idx):
        term = pw['t'][a[0]] * pw['s'][a[1]] * pw['x'][a[2]] * (Fd[a] / fact[i])
        out = term if out is None else out + term
    return out


def _compose_separable(Fd, taus, N):
    """the separable case: coefficient of u^p v^q x^r = sum over alpha <= (p, q, r) of
    (d^alpha F / alpha!) [u^p] dt^a0 [v^q] ds^a1 [x^r] dx^a2 (the same terms as the general product, exact zeros
    skipped)"""
    idx, pos, _, fact = basis(N)
    P = [_upowers(t, N) for t in taus]
    F0 = Fd[(0, 0, 0)]
    shp = np.broadcast_shapes(*[Fd[a].shape for a in idx])
    for k in range(3):
        for m in range(N + 1):
            for p in range(N + 1):
                if P[k][m][p] is not None and not isinstance(P[k][m][p], str):
                    shp = np.broadcast_shapes(shp, P[k][m][p].shape)
    cplx = any(Fd[a].is_complex for a in idx)
    out = F0.zeros((len(idx),) + shp, cplx)
    for io, o in enumerate(idx):
        acc = None
        for a in idx:
            if a[0] > o[0] or a[1] > o[1] or a[2] > o[2]:
                continue
            fs = [P[k][a[k]][o[k]] for k in range(3)]
            if any(f is None for f in fs):
                continue
            g = None
            for f in fs:                                          # the chart factor (small shapes first)
                if _is_one(f):
                    continue
                g = f if g is None else g * f
            fa = fact[pos[a]]
            if fa == 1.0:
                term = Fd[a]
            elif math.frexp(fa)[0] == 0.5:                       # a power of two: exact scaling
                term = Fd[a] * (1.0 / fa)
            else:
                term = Fd[a] / fa
            if g is not None:
                term = term * g
            acc = term if acc is None else acc + term
        if acc is not None:
            out[io] = acc                                         # numpy broadcasts the assignment
    return BJet(out, N)
