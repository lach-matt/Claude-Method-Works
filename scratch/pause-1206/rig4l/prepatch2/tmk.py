"""RIG-S2: Taylor models of order K over a cell, binary64, outward rounded (real only).

A TMK stands for the set of functions of the cell's normalised coordinates delta in [-1, 1]^3 of the form
    sum_(|alpha| <= K) c_alpha delta^alpha + e(delta),   |e| <= rad,
shared by every quantity on the same cell.  c has shape (KC,) + S (KC = C(K+3, 3), multi-indices ordered by degree),
rad shape S.  Range bound: |sum c_alpha delta^alpha| <= sum |c_alpha| (|delta^alpha| <= 1).  Products truncate at
degree K and put the dropped part into rad by sum_(d+e>K) A_d B_e (A_d = sum_(|alpha|=d) |a_alpha|); functions by the
Taylor series of order K at the constant term with the Lagrange remainder max|f^(K+1)| rho^(K+1)/(K+1)!, the maximum
over the hull of the range.  Rounding as in ball.py (U = 2^-53, libm to 4 ulp, radii inflated by _up).
K = 1 is tm.py's first-order model (with a cruder range bound for products); set the order with set_order(K)."""
import itertools, math
import numpy as np
from ball import U, ETA, LIB, _up, Ball

NV = 3
K = 3
_T = {}


def _tables(k):
    if k in _T:
        return _T[k]
    idx = [a for d in range(k + 1) for a in sorted((a for a in itertools.product(range(d + 1), repeat=NV) if sum(a) == d), reverse=True)]
    pos = {a: i for i, a in enumerate(idx)}
    deg = np.array([sum(a) for a in idx])
    byo = [[] for _ in idx]
    for i, a in enumerate(idx):
        for j, b in enumerate(idx):
            s = tuple(x + y for x, y in zip(a, b))
            if sum(s) <= k:
                byo[pos[s]].append((i, j))
    PI = [np.array([p[0] for p in L]) for L in byo]; PJ = [np.array([p[1] for p in L]) for L in byo]
    pmax = max(len(L) for L in byo)
    _T[k] = (idx, pos, deg, PI, PJ, pmax)
    return _T[k]


def set_order(k):
    global K
    K = int(k); _tables(K)


def kc():
    return len(_tables(K)[0])


class TMK:
    __array_priority__ = 2600

    def __init__(self, c, rad=None):
        c = np.asarray(c, float)
        self.c = c
        self.rad = np.zeros(c.shape[1:]) if rad is None else np.broadcast_to(np.asarray(rad, float), c.shape[1:])

    @staticmethod
    def const(x, rad=None):
        x = np.asarray(x, float)
        c = np.zeros((kc(),) + x.shape); c[0] = x
        return TMK(c, rad)

    # structure
    @property
    def shape(self): return self.c.shape[1:]
    @property
    def is_complex(self): return False
    @property
    def mid(self): return self.c[0]
    def copy(self): return TMK(self.c.copy(), self.rad.copy())
    def S(self): return np.abs(self.c).sum(axis=0) * (1 + 2 * (len(self.c) + 1) * U) + ETA   # RIG-AUD1: rounded up
    def spread(self):                                                   # |x - c_0| <= spread
        # RIG-COND: a float sum of len(c) nonnegative terms is short by at most len(c) U relative; round it up so that
        # upper/lower/absup/abslo/_hull/_series (which add only 4-8 U) are outward for every K
        s = np.abs(self.c[1:]).sum(axis=0) + self.rad
        return s * (1 + 2 * (len(self.c) + 1) * U) + ETA
    def Adeg(self):
        deg = _tables(K)[2]
        return [np.abs(self.c[deg == d]).sum(axis=0) * (1 + 2 * (len(self.c) + 1) * U) + ETA for d in range(K + 1)]   # RIG-AUD1

    def __getitem__(self, k):
        k2 = k if isinstance(k, tuple) else (k,)
        return TMK(self.c[(slice(None),) + k2], self.rad[k])

    def __setitem__(self, k, v):
        v = self.coerce(v)
        if not self.c.flags.writeable: self.c = self.c.copy()
        if not self.rad.flags.writeable: self.rad = self.rad.copy()
        k2 = k if isinstance(k, tuple) else (k,)
        self.c[(slice(None),) + k2] = v.c; self.rad[k] = v.rad

    def reshape(self, *s):
        s = s[0] if len(s) == 1 and isinstance(s[0], tuple) else s
        return TMK(self.c.reshape((self.c.shape[0],) + tuple(s)), self.rad.reshape(s))

    def moveaxis(self, a, b):
        a2 = a + 1 if a >= 0 else a; b2 = b + 1 if b >= 0 else b
        return TMK(np.moveaxis(self.c, a2, b2), np.moveaxis(self.rad, a, b))

    def _bcto(self, sh):
        if self.shape == sh:
            return self
        c = self.c.reshape((self.c.shape[0],) + (1,) * (len(sh) - len(self.shape)) + self.shape)
        return TMK(np.broadcast_to(c, (self.c.shape[0],) + sh), np.broadcast_to(self.rad, sh))

    def broadcast_to(self, s):
        b = self._bcto(tuple(s))
        return TMK(b.c.copy(), b.rad.copy())

    def _bc(self, o):
        sh = np.broadcast_shapes(self.shape, o.shape)
        return self._bcto(sh), o._bcto(sh)

    def zeros(self, shape, cplx=False):
        assert not cplx
        return TMK(np.zeros((kc(),) + tuple(shape)))

    def coerce(self, x):
        if isinstance(x, TMK):
            return x
        if isinstance(x, Ball):
            assert not x.is_complex
            return TMK.const(x.mid, x.rad)
        if hasattr(x, 'g'):                                 # a first-order tm.TM
            c = np.zeros((kc(),) + x.mid.shape); c[0] = x.mid; c[1:1 + NV] = x.g
            return TMK(c, x.rad)
        return TMK.const(np.asarray(x, float))

    # bounds over the cell
    def upper(self):
        s = self.c[0] + self.spread()
        return s + 4 * U * np.abs(s) + ETA

    def lower(self):
        s = self.c[0] - self.spread()
        return s - 4 * U * np.abs(s) - ETA

    def absup(self):
        s = np.abs(self.c[0]) + self.spread()
        return s * (1 + 8 * U) + ETA

    def abslo(self):
        s = np.abs(self.c[0]) - self.spread()
        return np.maximum(s - 8 * U * np.abs(s) - ETA, 0.0)

    def to_ball(self):
        return Ball(self.c[0], _up(self.spread(), 8))

    # arithmetic
    def __neg__(self): return TMK(-self.c, self.rad)

    def _lin(self, o, sgn):
        a, b = self._bc(self.coerce(o))
        c = a.c + sgn * b.c
        r = a.rad + b.rad + 2 * U * np.abs(c).sum(axis=0)
        return TMK(c, _up(r, 8))

    def __add__(self, o): return self._lin(o, 1)
    __radd__ = __add__
    def __sub__(self, o): return self._lin(o, -1)
    def __rsub__(self, o): return self.coerce(o)._lin(self, -1)

    def __mul__(self, o):
        a, b = self._bc(self.coerce(o))
        idx, pos, deg, PI, PJ, pmax = _tables(K)
        c = np.empty(a.c.shape)
        for q in range(len(idx)):
            c[q] = (a.c[PI[q]] * b.c[PJ[q]]).sum(axis=0)
        Aa, Bb = a.Adeg(), b.Adeg()
        Sa, Sb = a.S(), b.S()
        hi = np.zeros(a.shape)
        for d in range(1, K + 1):
            hi = hi + Aa[d] * sum(Bb[e] for e in range(K - d + 1, K + 1))
        r = Sa * b.rad + a.rad * (Sb + b.rad) + hi + (pmax + 2) * 2 * U * Sa * Sb
        return TMK(c, _up(r, pmax + 12))
    __rmul__ = __mul__

    def __truediv__(self, o):
        if isinstance(o, (TMK, Ball)) or hasattr(o, 'g'):
            return self * self.coerce(o).recip()
        o = np.asarray(o, float)
        q = 1.0 / o
        return self * TMK.const(q, 2 * U * np.abs(q))

    def __rtruediv__(self, o): return self.coerce(o) * self.recip()

    def __pow__(self, p):
        if isinstance(p, (int, np.integer)) and p >= 0:
            out = self.coerce(np.ones(self.shape)); b = self; q = int(p)
            while q:
                if q & 1: out = out * b
                q >>= 1
                if q: b = b * b
            return out
        return self.pow(float(p))

    def _series(self, co, fmax):
        """sum_k co[k] D^k (co: Balls of f^(k)(c0)/k!, k <= K) + fmax rho^(K+1), D = self - c0 (Horner)"""
        D = TMK(self.c.copy(), self.rad); D.c[0] = 0.0
        rho = self.spread() * (1 + 4 * U)
        p = self.coerce(co[K])
        for k in range(K - 1, -1, -1):
            p = D * p + self.coerce(co[k])
        p = TMK(p.c, _up(p.rad + fmax * rho ** (K + 1), 4))
        return p

    def _hull(self):
        rho = self.spread() * (1 + 8 * U) + ETA
        return self.c[0] - rho, self.c[0] + rho

    def recip(self):
        lo, hi = self._hull()
        assert np.all((lo > 0) | (hi < 0)), 'TMK recip: range contains 0'
        a = np.minimum(np.abs(lo), np.abs(hi)) * (1 - 8 * U)
        x = Ball(self.c[0])
        r0 = x.recip()
        co = []; t = r0
        for k in range(K + 1):
            co.append(t); t = -(t * r0)                    # (-1)^k x^-(k+1)
        fmax = a ** (-(K + 2.0)) * (1 + 16 * U)              # |f^(K+1)|/(K+1)! = |x|^-(K+2)
        return self._series(co, fmax)

    def exp(self):
        lo, hi = self._hull()
        e0 = Ball(self.c[0]).exp()
        co = [e0 / float(math.factorial(k)) for k in range(K + 1)]
        fmax = np.exp(hi + 2 * U * np.abs(hi) + ETA) * (1 + LIB) / math.factorial(K + 1) * (1 + 4 * U)   # RIG-AUD1
        return self._series(co, fmax)

    def log(self):
        lo, hi = self._hull()
        assert np.all(lo > 0), 'TMK log: range reaches 0'
        lo = lo * (1 - 8 * U)
        x = Ball(self.c[0]); r0 = x.recip()
        co = [x.log()]; t = r0
        for k in range(1, K + 1):
            co.append(t * Ball(np.array((-1.0) ** (k + 1) / k), np.array(2 * U / k))); t = t * r0   # RIG-AUD1: 1/k as a ball
        fmax = lo ** (-(K + 1.0)) / (K + 1) * (1 + 16 * U)    # |f^(K+1)|/(K+1)! = 1/((K+1) x^(K+1))
        return self._series(co, fmax)

    def pow(self, p):
        lo, hi = self._hull()
        assert np.all(lo > 0), 'TMK pow: range reaches 0'
        lo = lo * (1 - 8 * U); hi = hi * (1 + 8 * U)
        x = Ball(self.c[0])
        co = []; b = Ball(np.array(1.0))
        for k in range(K + 1):
            co.append(x.pow(p - k) * b)                      # C(p, k) x^(p-k)
            b = b * float(p - k) / float(k + 1)
        bK = abs(float(b.mid)) + float(b.rad)               # |C(p, K+1)|
        e = p - K - 1
        fmax = bK * np.maximum(np.power(lo, e), np.power(hi, e)) * (1 + LIB) * (1 + 16 * U)
        return self._series(co, fmax)

    def sqrt(self): return self.pow(0.5)

    def sinh(self):
        lo, hi = self._hull()
        x = Ball(self.c[0])
        s0, c0 = x.sinh(), (x.exp() + (-x).exp()) * 0.5
        co = [(s0 if k % 2 == 0 else c0) / float(math.factorial(k)) for k in range(K + 1)]
        m = np.maximum(np.abs(lo), np.abs(hi)) * (1 + 2 * U) + ETA   # RIG-AUD1
        fmax = np.cosh(m) * (1 + LIB) / math.factorial(K + 1) * (1 + 4 * U)
        return self._series(co, fmax)

    def segsum(self, starts, cnt):
        c = np.add.reduceat(self.c, starts, axis=1)
        sh = (-1,) + (1,) * (self.rad.ndim - 1)
        r = np.add.reduceat(self.rad, starts, axis=0) + ((cnt + 1) * U).reshape(sh) * np.add.reduceat(self.S(), starts, axis=0)
        return TMK(c, _up(r, int(cnt.max()) + 8))


def zeros(shape, cplx=False):
    assert not cplx
    return TMK(np.zeros((kc(),) + tuple(shape)))


def coerce(x):
    return TMK.const(0.0).coerce(x)


def einsum(spec, *ops):
    ops = [coerce(o) for o in ops]
    ins, out = spec.split('->'); ins = ins.split(',')
    sizes = {}
    for s, o in zip(ins, ops):
        for ch, d in zip(s, o.shape):
            sizes[ch] = max(sizes.get(ch, 1), d)
    n = 1
    for ch in set(''.join(ins)) - set(out):
        n *= sizes[ch]
    E = lambda s, *x: np.einsum(s, *x, optimize=True)
    if len(ops) == 1:
        a = ops[0]
        c = E('z' + ins[0] + '->z' + out, a.c)
        r = E(spec, a.rad) + (n + 1) * U * E(spec, a.S())
        return TMK(c, _up(r, n + 6))
    if len(ops) > 2:
        rest = ''.join(ins[2:]) + out
        keep = ''.join(dict.fromkeys(ch for ch in ins[0] + ins[1] if ch in rest))
        ab = einsum('%s,%s->%s' % (ins[0], ins[1], keep), ops[0], ops[1])
        return einsum(','.join([keep] + ins[2:]) + '->' + out, ab, *ops[2:])
    a, b = ops
    A, B = ins
    idx, pos, deg, PI, PJ, pmax = _tables(K)
    cs = [E('P%s,P%s->%s' % (A, B, out), a.c[PI[q]], b.c[PJ[q]]) for q in range(len(idx))]
    c = np.stack(cs)
    Aa, Bb = a.Adeg(), b.Adeg()
    Sa, Sb = a.S(), b.S()
    r = E(spec, Sa, b.rad) + E(spec, a.rad, Sb + b.rad) + (n * pmax + 2) * 2 * U * E(spec, Sa, Sb)
    for d in range(1, K + 1):
        Bt = sum(Bb[e] for e in range(K - d + 1, K + 1))
        r = r + E(spec, Aa[d], Bt)
    return TMK(c, _up(r, 2 * n * pmax + 16))


def var(center, halfwidth, i):
    """the cell coordinate i: center + halfwidth * delta_i (center, halfwidth exact floats)"""
    cn = np.asarray(center, float)
    c = np.zeros((kc(),) + cn.shape); c[0] = cn
    e = [0] * NV; e[i] = 1
    c[_tables(K)[1][tuple(e)]] = halfwidth
    return TMK(c)


def evalp(t, delta):
    """the polynomial part at points delta (shape (NV, ...) broadcast against t.shape); for tests"""
    idx = _tables(K)[0]
    out = 0.0
    for q, a in enumerate(idx):
        mon = 1.0
        for i in range(NV):
            if a[i]:
                mon = mon * delta[i] ** a[i]
        out = out + t.c[q] * mon
    return out


def selftest(kk=3, n=2000, seed=3):
    """containment of f(x(delta)) for random cells and points, for each operation"""
    set_order(kk)
    rng = np.random.default_rng(seed)
    c = rng.uniform(0.5, 2.0, (NV, n)); h = rng.uniform(0.0, 0.2, (NV, n))
    X = [var(c[i], h[i], i) for i in range(NV)]
    d = rng.uniform(-1, 1, (NV, n))
    x = [c[i] + h[i] * d[i] for i in range(NV)]
    tests = {
        'mul': (X[0] * X[1] * X[2] + X[0] * 2.0, x[0] * x[1] * x[2] + 2 * x[0]),
        'recip': ((X[0] + X[1]).recip(), 1 / (x[0] + x[1])),
        'exp': ((X[0] - X[2]).exp(), np.exp(x[0] - x[2])),
        'log': ((X[0] * X[1]).log(), np.log(x[0] * x[1])),
        'pow': ((X[0] + X[2] * 0.5).pow(-1.5), (x[0] + 0.5 * x[2]) ** -1.5),
        'sqrt': (X[1].sqrt(), np.sqrt(x[1])),
        'sinh': ((X[0] - X[1]).sinh(), np.sinh(x[0] - x[1])),
        'div': (X[0] / (X[1] * X[2]), x[0] / (x[1] * x[2])),
    }
    ok = True
    for nm, (T, f) in tests.items():
        p = evalp(T, d)
        bad = np.abs(f - p) > T.rad + 1e-14 * np.abs(f)
        w = np.median(T.rad / np.abs(f))
        print('  %-6s contained %s  median rad/|f| %.2e' % (nm, not bad.any(), w))
        ok &= not bad.any()
    A = np.stack([X[0], X[1], X[2]]) if False else None
    M1 = zeros((n, 2, 2)); M1[:, 0, 0] = X[0]; M1[:, 0, 1] = X[1]; M1[:, 1, 0] = X[2]; M1[:, 1, 1] = X[0] * X[1]
    P = einsum('pab,pbc->pac', M1, M1)
    m1 = np.zeros((n, 2, 2)); m1[:, 0, 0] = x[0]; m1[:, 0, 1] = x[1]; m1[:, 1, 0] = x[2]; m1[:, 1, 1] = x[0] * x[1]
    pf = np.einsum('pab,pbc->pac', m1, m1)
    pp = evalp(P, d[:, :, None, None])
    bad = np.abs(pf - pp) > P.rad + 1e-14 * np.abs(pf)
    print('  einsum contained %s' % (not bad.any()))
    ok &= not bad.any()
    return ok


if __name__ == '__main__':
    for kk in (1, 2, 3, 4):
        print('K =', kk)
        assert selftest(kk)
    print('tmk selftest passed')
