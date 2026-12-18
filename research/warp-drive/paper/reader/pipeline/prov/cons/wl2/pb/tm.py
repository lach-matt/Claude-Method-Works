"""RIG-S2: first-order Taylor models over a cell (affine forms with an interval remainder), binary64, outward rounded.

A TM stands for the set of functions of the cell's normalised coordinates delta in [-1, 1]^3 of the form
    mid + sum_i g_i delta_i + e(delta),   |e| <= rad,
shared by every quantity on the same cell, so that first-order dependencies cancel exactly (the cure for the
cancellation that makes the natural interval extension of the curvature useless; see NOTES).  mid has shape S, g shape
(3,) + S, rad shape S.  Rounding is accounted as in ball.py (U = 2^-53, radii inflated, libm to 4 ulp).  Products and
functions put the second-order part into rad: (|a.g|_1 + a.r)(|b.g|_1 + b.r) for a product, and
max|f''|/2 (|g|_1 + r)^2 for a function, with the maximum of |f''| taken over the hull of the TM's range."""
import numpy as np
from ball import U, ETA, LIB, _up, Ball

NV = 3


class TM:
    __array_priority__ = 2500

    def __init__(self, mid, g=None, rad=None):
        mid = np.asarray(mid)
        if mid.dtype.kind not in 'fc':
            mid = mid.astype(float)
        self.mid = mid
        self.g = np.zeros((NV,) + mid.shape, mid.dtype) if g is None else np.broadcast_to(np.asarray(g), (NV,) + mid.shape)
        self.rad = np.zeros(mid.shape) if rad is None else np.broadcast_to(np.asarray(rad, float), mid.shape)

    # structure
    @property
    def shape(self): return self.mid.shape
    @property
    def is_complex(self): return self.mid.dtype.kind == 'c'
    def g1(self): return np.abs(self.g).sum(axis=0)
    def spread(self): return self.g1() + self.rad
    def copy(self): return TM(self.mid.copy(), self.g.copy(), self.rad.copy())

    def __getitem__(self, k):
        k2 = k if isinstance(k, tuple) else (k,)
        return TM(self.mid[k], self.g[(slice(None),) + k2], self.rad[k])

    def __setitem__(self, k, v):
        v = self.coerce(v)
        if not self.g.flags.writeable or not self.rad.flags.writeable:
            self.g = self.g.copy(); self.rad = self.rad.copy()
        if v.is_complex and not self.is_complex:
            self.mid = self.mid.astype(complex); self.g = self.g.astype(complex)
        k2 = k if isinstance(k, tuple) else (k,)
        self.mid[k] = v.mid; self.g[(slice(None),) + k2] = v.g; self.rad[k] = v.rad

    def reshape(self, *s):
        s = s[0] if len(s) == 1 and isinstance(s[0], tuple) else s
        return TM(self.mid.reshape(s), self.g.reshape((NV,) + tuple(s)), self.rad.reshape(s))

    def moveaxis(self, a, b):
        a2 = a + 1 if a >= 0 else a; b2 = b + 1 if b >= 0 else b
        return TM(np.moveaxis(self.mid, a, b), np.moveaxis(self.g, a2, b2), np.moveaxis(self.rad, a, b))

    def broadcast_to(self, s):
        b = self._bcto(tuple(s))
        return TM(b.mid.copy(), b.g.copy(), b.rad.copy())

    def zeros(self, shape, cplx=False):
        return TM(np.zeros(shape, complex if cplx else float))

    def coerce(self, x):
        if isinstance(x, TM):
            return x
        if isinstance(x, Ball):
            return TM(x.mid, None, x.rad)
        return TM(np.asarray(x) if np.asarray(x).dtype.kind in 'fc' else np.asarray(x, float))

    # bounds over the cell
    def upper(self):
        s = self.mid.real + self.spread()
        return s + 4 * U * np.abs(s) + ETA

    def lower(self):
        s = self.mid.real - self.spread()
        return s - 4 * U * np.abs(s) - ETA

    def absup(self):
        s = np.abs(self.mid) + self.spread()
        return s * (1 + 8 * U) + ETA

    def abslo(self):
        s = np.abs(self.mid) - self.spread()
        return np.maximum(s - 8 * U * np.abs(s) - ETA, 0.0)

    def to_ball(self):
        return Ball(self.mid, _up(self.spread(), 8))

    # arithmetic
    def __neg__(self): return TM(-self.mid, -self.g, self.rad)

    def _bcto(self, sh):
        if self.shape == sh:
            return self
        g = self.g.reshape((NV,) + (1,) * (len(sh) - self.mid.ndim) + self.shape)
        return TM(np.broadcast_to(self.mid, sh), np.broadcast_to(g, (NV,) + sh), np.broadcast_to(self.rad, sh))

    def _bc(self, o):
        sh = np.broadcast_shapes(self.shape, o.shape)
        return self._bcto(sh), o._bcto(sh)

    def _lin(self, o, sgn):
        self, o = self._bc(self.coerce(o))
        m = self.mid + sgn * o.mid
        g = self.g + sgn * o.g
        r = self.rad + o.rad + 2 * U * (np.abs(m) + np.abs(g).sum(axis=0))
        return TM(m, g, _up(r, 8))

    def __add__(self, o): return self._lin(o, 1)
    __radd__ = __add__
    def __sub__(self, o): return self._lin(o, -1)
    def __rsub__(self, o): return self.coerce(o)._lin(self, -1)

    def __mul__(self, o):
        self, o = self._bc(self.coerce(o))
        m = self.mid * o.mid
        g = self.mid[None] * o.g + o.mid[None] * self.g
        e = (4 if (self.is_complex or o.is_complex) else 2) * U
        r = (np.abs(self.mid) * o.rad + np.abs(o.mid) * self.rad + self.spread() * o.spread()
             + e * (np.abs(m) + 2 * (np.abs(self.mid[None] * o.g) + np.abs(o.mid[None] * self.g)).sum(axis=0)))
        return TM(m, g, _up(r, 12))
    __rmul__ = __mul__

    def _fun(self, f0, f1, f2max, libm=True):
        """f(m + D) = f(m) + f'(m) D + f''(xi) D^2 / 2, D = g.delta + e, |D| <= rho"""
        rho = self.spread()
        m = f0
        g = f1[None] * self.g
        r = (np.abs(f1) * self.rad + 0.5 * f2max * rho * rho) * (1 + 8 * U) + (LIB if libm else 2 * U) * (np.abs(m) + np.abs(g).sum(axis=0))
        return TM(m, g, _up(r, 10))

    def _lohi(self):
        rho = self.spread() * (1 + 8 * U) + ETA
        return self.mid - rho, self.mid + rho

    def recip(self):
        assert not self.is_complex
        lo, hi = self._lohi()
        assert np.all((lo > 0) | (hi < 0)), 'TM recip: range contains 0'
        a = np.minimum(np.abs(lo), np.abs(hi)) * (1 - 8 * U)
        m = 1.0 / self.mid
        f1 = -m * m * (1 + 4 * U)
        return self._fun(m, -m * m, 2.0 / a ** 3, libm=False)

    def __truediv__(self, o):
        if isinstance(o, (TM, Ball)):
            return self * self.coerce(o).recip()
        o = np.asarray(o, float)
        return self * TM(1.0 / o, None, 2 * U * np.abs(1.0 / o))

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

    def exp(self):
        lo, hi = self._lohi()
        m = np.exp(self.mid)
        return self._fun(m, m, np.exp(hi) * (1 + LIB))

    def log(self):
        lo, hi = self._lohi()
        assert np.all(lo > 0), 'TM log: range reaches 0'
        lo = lo * (1 - 8 * U)
        return self._fun(np.log(self.mid), 1.0 / self.mid, 1.0 / lo ** 2)

    def pow(self, p):
        lo, hi = self._lohi()
        assert np.all(lo > 0), 'TM pow: range reaches 0'
        lo = lo * (1 - 8 * U); hi = hi * (1 + 8 * U)
        m = np.power(self.mid, p)
        f1 = p * np.power(self.mid, p - 1)
        f2 = abs(p * (p - 1)) * np.maximum(np.power(lo, p - 2), np.power(hi, p - 2)) * (1 + LIB)
        out = self._fun(m, f1, f2)
        out.rad = out.rad + LIB * np.abs(f1) * self.spread()          # f1 itself from libm
        return out

    def sqrt(self): return self.pow(0.5)

    def sinh(self):
        lo, hi = self._lohi()
        m = np.sinh(self.mid); f1 = np.cosh(self.mid)
        out = self._fun(m, f1, np.maximum(np.abs(np.sinh(lo)), np.abs(np.sinh(hi))) * (1 + LIB))
        out.rad = out.rad + LIB * np.abs(f1) * self.spread()
        return out

    def segsum(self, starts, cnt):
        m = np.add.reduceat(self.mid, starts, axis=0)
        g = np.add.reduceat(self.g, starts, axis=1)
        sh = (-1,) + (1,) * (self.mid.ndim - 1)
        r = (np.add.reduceat(self.rad, starts, axis=0)
             + ((cnt + 1) * U).reshape(sh) * (np.add.reduceat(np.abs(self.mid), starts, axis=0) + np.add.reduceat(np.abs(self.g), starts, axis=1).sum(axis=0)))
        return TM(m, g, _up(r, int(cnt.max()) + 8))


def zeros(shape, cplx=False):
    return TM(np.zeros(shape, complex if cplx else float))


def coerce(x):
    return TM(0.0).coerce(x)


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
    if len(ops) == 1:
        a = ops[0]
        gs = '...' if False else 'z'
        m = np.einsum(spec, a.mid)
        g = np.einsum('z' + ins[0] + '->z' + out, a.g)
        r = np.einsum(spec, a.rad) + (n + 1) * U * (np.einsum(spec, np.abs(a.mid)) + np.einsum('z' + ins[0] + '->' + out, np.abs(a.g)))
        return TM(m, g, _up(r, n + 6))
    if len(ops) > 2:
        rest = ''.join(ins[2:]) + out
        keep = ''.join(dict.fromkeys(ch for ch in ins[0] + ins[1] if ch in rest))
        ab = einsum('%s,%s->%s' % (ins[0], ins[1], keep), ops[0], ops[1])
        return einsum(','.join([keep] + ins[2:]) + '->' + out, ab, *ops[2:])
    a, b = ops
    A, B = ins
    e = (4 if (a.is_complex or b.is_complex) else 2) * U
    E = lambda s, x, y: np.einsum(s, x, y, optimize=True)
    m = E(spec, a.mid, b.mid)
    g = E('%s,z%s->z%s' % (A, B, out), a.mid, b.g) + E('z%s,%s->z%s' % (A, B, out), a.g, b.mid)
    am, bm = np.abs(a.mid), np.abs(b.mid)
    ag, bg = a.g1(), b.g1()
    r = (E(spec, am, b.rad) + E(spec, a.rad, bm + bg + b.rad) + E(spec, ag, bg + b.rad)
         + (n + 2) * e * (E(spec, am, bm) + E('%s,z%s->%s' % (A, B, out), am, np.abs(b.g)) + E('z%s,%s->%s' % (A, B, out), np.abs(a.g), bm)))
    return TM(m, g, _up(r, 2 * n + 16))


def var(center, halfwidth, i):
    """the cell coordinate i: center + halfwidth * delta_i (center, halfwidth exact floats)"""
    c = np.asarray(center, float)
    g = np.zeros((NV,) + c.shape); g[i] = halfwidth
    return TM(c, g, 0.0)
