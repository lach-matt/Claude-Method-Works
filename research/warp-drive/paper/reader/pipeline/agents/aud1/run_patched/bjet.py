"""RIG-S2: truncated Taylor jets in (u, v, x) with ball coefficients (g0/jets.py's conventions: c[alpha] = f_alpha/alpha!,
shape (K, *grid)).  Jet arithmetic is polynomial in the coefficients and uses each function only at the constant term,
so with ball coefficients every operation is inclusion-isotone: if the input balls contain the jets of the fields at
every point of a cell, the output balls contain the jet of the result at every point of that cell (the natural interval
extension), and at a point (thin balls) they enclose the exact jet with the rounding included."""
import itertools, math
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
    _PAIRS[N] = (PI, PJ, starts, cnt)
    _CACHE[N] = (idx, pos, M, fact)
    return _CACHE[N]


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

    def __mul__(self, o):
        if not isinstance(o, BJet):
            return BJet(self.c * self.c.coerce(o), self.N)
        basis(self.N); PI, PJ, starts, cnt = _PAIRS[self.N]
        a, b = self.c, o.c
        sh = np.broadcast_shapes(a.shape[1:], b.shape[1:])
        a = a.broadcast_to(a.shape[:1] + sh); b = b.broadcast_to(b.shape[:1] + sh)
        flat = int(np.prod(sh)) if sh else 1
        a2 = a.reshape(a.shape[0], flat); b2 = b.reshape(b.shape[0], flat)
        out = a.zeros((a.shape[0], flat), a.is_complex or b.is_complex)
        CH = 4096
        CH = 8192
        for s in range(0, flat, CH):
            pr = a2[PI, s:s + CH] * b2[PJ, s:s + CH]
            out[:, s:s + CH] = pr.segsum(starts, cnt)
        return BJet(out.reshape((a.shape[0],) + sh), self.N)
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
            co.append(t * BL.Ball(np.array((-1.0) ** (k + 1) / k), np.array(2 * BL.U / k)))   # RIG-AUD1
        return self._series(co)

    def pow(self, p):
        f0 = self.c[0]
        co = []
        b = BL.asball(np.array(1.0))
        for k in range(self.N + 1):
            co.append(f0.pow(p - k) * b)       # b = C(p, k) as a ball
            b = b * float(p - k) / float(k + 1)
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


def compose_chart(Fd, tj, sj, xj, N):
    """F(t(u), sigma(v), x) as a jet in (u, v, x): Fd dict alpha -> ball of d^alpha F/d(t, s, x)^alpha (at the point, or
    enclosing its values over the cell), tj, sj, xj jets of t, sigma, x (ball coefficients)."""
    idx, pos, _, fact = basis(N)
    zero = tj.c.zeros(tj.c.shape[1:])
    dt = BJet(tj.c.copy(), N); dt.c[0] = zero
    ds = BJet(sj.c.copy(), N); ds.c[0] = zero
    dx = BJet(xj.c.copy(), N); dx.c[0] = zero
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
