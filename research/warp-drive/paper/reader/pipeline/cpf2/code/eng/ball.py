"""RIG-S2 (RIG-FAST copy: _up doubled, einsum radius fused): midpoint-radius ("ball") arrays in binary64 with outward-rounded radii, vectorised in numpy.

A Ball holds mid (float64 or complex128 array) and rad (float64 array >= 0, broadcast-compatible) and stands for the set
{z : |z - mid| <= rad} elementwise (a disk for complex mids).  Every operation returns a ball that contains the exact
result of the operation applied to every pair of members, under round-to-nearest binary64 arithmetic:
  - a floating operation's result y differs from the exact one by at most U|y| / (1 - U) <= 2U|y| (U = 2^-53), plus an
    absolute ETA for underflow; complex products by at most 4U|y| (Brent-Percival-Zimmermann: sqrt(5)U), sums of n
    terms by at most (n + 1) U sum|terms| in any order (FMA or not);
  - radii are formed in floating point and then multiplied by (1 + k U) and increased by ETA, where k exceeds the number
    of roundings in the radius formula, so the stored radius is an upper bound (rounding of the radius itself);
  - libm's exp, log, log1p, expm1, sinh, power are taken accurate to within 4 ulp (relative 8U), sqrt correctly rounded;
    these are the only assumptions on the platform.  RIG-FAST (after RIG-AUD1): every libm error is counted, expm1's in
    exp included (1 + 2 LIB); a libm function used as a bound is evaluated at an outward-rounded argument (sinh: cosh
    of |mid| + rad rounded up); pow(p) uses p - 1 only where it is exact in binary64, and x^p / x otherwise.
Real functions (exp, log, sqrt, pow, recip) require real mids; recip/log/sqrt/fractional pow require the ball to stay
away from 0 (asserted)."""
from fractions import Fraction
import numpy as np

U = 2.0 ** -53
ETA = 1e-300
LIB = 8 * U          # libm relative error allowance (4 ulp)


def _up(r, k):
    """an upper bound of a nonnegative quantity whose floating evaluation r took at most k - 2 roundings.
    RIG-FAST: the factor is 1 + 2kU (rig2 used 1 + kU, which covers k - 2 roundings only to first order: for odd k the
    factor itself rounds down by U, and (1 - U)^-(k-2) exceeds 1 + (k-2)U at second order; the libm allowances
    (1 + LIB) likewise cover 1/(1 - LIB) only to first order).  With 2kU every such shortfall is covered with a margin
    of at least kU relative."""
    return r * (1 + 2 * k * U) + ETA


class Ball:
    __array_priority__ = 2000

    def __init__(self, mid, rad=None):
        mid = np.asarray(mid)
        if mid.dtype.kind not in 'fc':
            mid = mid.astype(float)
        self.mid = mid
        if rad is None:
            rad = np.zeros(mid.shape)
        self.rad = np.broadcast_to(np.asarray(rad, float), mid.shape).copy() if np.shape(rad) != mid.shape else np.asarray(rad, float)

    # ---- structure -------------------------------------------------------------------------------------------
    @property
    def shape(self): return self.mid.shape
    @property
    def ndim(self): return self.mid.ndim
    @property
    def is_complex(self): return self.mid.dtype.kind == 'c'
    def __len__(self): return self.mid.shape[0]
    def copy(self): return Ball(self.mid.copy(), self.rad.copy())
    def __getitem__(self, k): return Ball(self.mid[k], self.rad[k])

    def __setitem__(self, k, v):
        v = asball(v)
        if v.is_complex and not self.is_complex:
            self.mid = self.mid.astype(complex)
        self.mid[k] = v.mid; self.rad[k] = v.rad

    def reshape(self, *s): return Ball(self.mid.reshape(*s), self.rad.reshape(*s))
    def transpose(self, *a): return Ball(self.mid.transpose(*a), self.rad.transpose(*a))
    def moveaxis(self, a, b): return Ball(np.moveaxis(self.mid, a, b), np.moveaxis(self.rad, a, b))
    def broadcast_to(self, s): return Ball(np.broadcast_to(self.mid, s).copy(), np.broadcast_to(self.rad, s).copy())
    @property
    def real(self): return Ball(self.mid.real.copy(), self.rad.copy())
    @property
    def imag(self): return Ball(self.mid.imag.copy(), self.rad.copy())
    def conj(self): return Ball(np.conj(self.mid), self.rad.copy())

    def zeros(self, shape, cplx=False): return zeros(shape, cplx)
    def coerce(self, x): return asball(x)
    def segsum(self, starts, cnt):
        m = np.add.reduceat(self.mid, starts, axis=0)
        sh = (-1,) + (1,) * (self.mid.ndim - 1)
        r = np.add.reduceat(self.rad, starts, axis=0) + ((cnt + 1) * U).reshape(sh) * np.add.reduceat(np.abs(self.mid), starts, axis=0)
        return Ball(m, _up(r, int(cnt.max()) + 6))

    # ---- bounds ----------------------------------------------------------------------------------------------
    def upper(self):
        """an upper bound of the real ball (outward); RIG-AUD2: a non-finite ball gives the trivial bound, never nan"""
        s = self.mid + self.rad
        with np.errstate(invalid='ignore'):
            return np.where(np.isfinite(s), s + 2 * U * np.abs(s) + ETA, np.inf)

    def lower(self):
        s = self.mid - self.rad
        with np.errstate(invalid='ignore'):
            return np.where(np.isfinite(s), s - 2 * U * np.abs(s) - ETA, -np.inf)

    def absup(self):
        """an upper bound of |z| over the ball"""
        s = np.abs(self.mid) + self.rad
        return np.where(np.isnan(s), np.inf, s * (1 + 4 * U) + ETA)

    def abslo(self):
        s = np.abs(self.mid) - self.rad
        with np.errstate(invalid='ignore'):
            return np.where(np.isfinite(s), np.maximum(s - 4 * U * np.abs(s) - ETA, 0.0), 0.0)

    def contains(self, x, slack=0.0):
        return np.abs(np.asarray(x) - self.mid) <= self.rad * (1 + 8 * U) + slack + ETA

    # ---- arithmetic ------------------------------------------------------------------------------------------
    def __neg__(self): return Ball(-self.mid, self.rad)
    def __pos__(self): return self

    def __add__(self, o):
        o = asball(o)
        m = self.mid + o.mid
        return Ball(m, _up(self.rad + o.rad + 2 * U * np.abs(m), 6))
    __radd__ = __add__

    def __sub__(self, o):
        o = asball(o)
        m = self.mid - o.mid
        return Ball(m, _up(self.rad + o.rad + 2 * U * np.abs(m), 6))

    def __rsub__(self, o): return asball(o) - self

    def __mul__(self, o):
        o = asball(o)
        m = self.mid * o.mid
        e = (4 if (self.is_complex or o.is_complex) else 2) * U
        r = np.abs(self.mid) * o.rad + self.rad * (np.abs(o.mid) + o.rad) + e * np.abs(m)
        return Ball(m, _up(r, 10))
    __rmul__ = __mul__

    def recip(self):
        assert not self.is_complex
        am = np.abs(self.mid)
        assert np.all(am > self.rad * (1 + 16 * U) + ETA), 'recip: ball contains 0'
        m = 1.0 / self.mid
        den = am * (am - self.rad) * (1 - 16 * U)
        return Ball(m, _up(self.rad / den + 2 * U * np.abs(m), 8))

    def __truediv__(self, o):
        o = asball(o)
        if o.is_complex:
            raise NotImplementedError
        if np.all(o.rad == 0) and not o.is_complex:            # division by exact floats: one rounding
            m = self.mid / o.mid
            return Ball(m, _up(self.rad / np.abs(o.mid) * (1 + 4 * U) + 2 * U * np.abs(m), 8))
        return self * o.recip()

    def __rtruediv__(self, o): return asball(o) * self.recip()

    def __pow__(self, p):
        if isinstance(p, (int, np.integer)) and p >= 0:
            out = Ball(np.ones(self.shape)); b = self; q = int(p)
            while q:
                if q & 1: out = out * b
                q >>= 1
                if q: b = b * b
            return out
        return self.pow(float(p))

    # ---- real functions --------------------------------------------------------------------------------------
    def exp(self):
        assert not self.is_complex
        m = np.exp(self.mid)
        # |exp(x) - exp(mid)| <= exp(mid) expm1(rad); exp(mid) <= m / (1 - LIB) and expm1(rad) <= E / (1 - LIB) (both
        # libm, E3): the factor 1 + 2 LIB covers both to first order, _up the second order and the roundings
        r = m * np.expm1(self.rad) * (1 + 2 * LIB) + LIB * m
        return Ball(m, _up(r, 8))

    def log(self):
        assert not self.is_complex
        assert np.all(self.mid - self.rad > 0), 'log: ball reaches 0'
        m = np.log(self.mid)
        den = (self.mid - self.rad) * (1 - 16 * U)
        r = self.rad / den + LIB * np.abs(m) + ETA
        return Ball(m, _up(r, 8))

    def sqrt(self):
        assert not self.is_complex
        lo = (self.mid - self.rad) * (1 - 8 * U)
        assert np.all(lo > 0), 'sqrt: ball reaches 0'
        m = np.sqrt(self.mid)
        r = self.rad / ((np.sqrt(lo) + m) * (1 - 8 * U)) + 2 * U * m
        return Ball(m, _up(r, 8))

    def pow(self, p):
        """x^p for real p, x > 0: |x^p - m^p| <= |p| max over the ball of x^(p-1) * r"""
        assert not self.is_complex
        lo = (self.mid - self.rad) * (1 - 8 * U); hi = (self.mid + self.rad) * (1 + 8 * U)
        assert np.all(lo > 0), 'pow: ball reaches 0'
        p = float(p)
        m = np.power(self.mid, p)
        if Fraction(p - 1) == Fraction(p) - 1:
            dmax = np.maximum(np.power(lo, p - 1), np.power(hi, p - 1)) * (1 + LIB)
        else:                                       # p - 1 not exact in binary64 (RIG-AUD1): x^(p-1) = x^p / x
            dmax = np.maximum(np.power(lo, p) / lo, np.power(hi, p) / hi) * (1 + LIB + 2 * U)
        r = abs(p) * dmax * self.rad + LIB * np.abs(m)
        return Ball(m, _up(r, 8))

    def sinh(self):
        assert not self.is_complex
        m = np.sinh(self.mid)
        a = np.abs(self.mid) + self.rad
        a = a + 2 * U * a + ETA                                 # >= |mid| + rad exactly (one rounding, outward)
        dmax = np.cosh(a) * (1 + LIB)
        return Ball(m, _up(dmax * self.rad + LIB * np.abs(m), 8))

    def arsinh(self):
        """arsinh = log(x + sqrt(x^2 + 1)), with the odd symmetry for x < 0; derivative bound 1/sqrt(1 + x^2) <= 1"""
        assert not self.is_complex
        m = np.arcsinh(self.mid)
        dmax = 1.0 / np.sqrt(1 + np.maximum(np.abs(self.mid) - self.rad, 0) ** 2) * (1 + LIB)
        return Ball(m, _up(dmax * self.rad + LIB * np.abs(m), 8))

    def sq(self): return self * self

    def sum(self, axis=None):
        n = self.mid.size if axis is None else self.mid.shape[axis]
        m = self.mid.sum(axis=axis)
        r = self.rad.sum(axis=axis) + (n + 1) * U * np.abs(self.mid).sum(axis=axis)
        return Ball(m, _up(r, n + 4))


def asball(x):
    if isinstance(x, Ball):
        return x
    return Ball(np.asarray(x) if np.asarray(x).dtype.kind in 'fc' else np.asarray(x, float))


def zeros(shape, complex_=False):
    return Ball(np.zeros(shape, complex if complex_ else float), np.zeros(shape))


_PATHS = {}
def _ein(spec, x, y):
    """np.einsum(spec, x, y, optimize=True) with the contraction path cached per (spec, shapes) (RIG-FAST: the path search
    was repeated on every call; the arithmetic is the same)"""
    key = (spec, x.shape, y.shape)
    p = _PATHS.get(key)
    if p is None:
        p = _PATHS[key] = np.einsum_path(spec, x, y, optimize='greedy')[0]
    return np.einsum(spec, x, y, optimize=p)


def einsum(spec, *ops):
    """einsum of balls (and plain arrays, taken as exact).  Two operands: mid = einsum(m1, m2); radius
    einsum(|m1|, r2) + einsum(r1, |m2| + r2) + (n + 2) e einsum(|m1|, |m2|), n the number of terms per output entry and
    e = 2U (4U if complex); one operand: a sum (or a transpose)."""
    ops = [asball(o) for o in ops]
    ins, out = spec.split('->')
    ins = ins.split(',')
    sizes = {}
    for s, o in zip(ins, ops):
        for ch, d in zip(s, o.shape):
            sizes[ch] = max(sizes.get(ch, 1), d)
    n = 1
    for ch in set(''.join(ins)) - set(out):
        n *= sizes[ch]
    if len(ops) == 1:
        a = ops[0]
        m = np.einsum(spec, a.mid)
        r = np.einsum(spec, a.rad) + (n + 1) * U * np.einsum(spec, np.abs(a.mid))
        return Ball(m, _up(r, n + 4))
    if len(ops) > 2:
        # left fold, keeping the stated output: contract the first two over the indices not used later
        rest = ''.join(ins[2:]) + out
        keep = ''.join(dict.fromkeys(ch for ch in ins[0] + ins[1] if ch in rest))
        ab = einsum('%s,%s->%s' % (ins[0], ins[1], keep), ops[0], ops[1])
        return einsum(','.join([keep] + ins[2:]) + '->' + out, ab, *ops[2:])
    a, b = ops
    cplx = a.is_complex or b.is_complex
    e = (4 if cplx else 2) * U
    m = _ein(spec, a.mid, b.mid)
    am, bm = np.abs(a.mid), np.abs(b.mid)
    # RIG-FAST: the same three terms, fused: einsum(|m1|, r2 + (n + 2) e |m2|) + einsum(r1, |m2| + r2), the second
    # skipped when r1 is identically zero (it then vanishes exactly)
    r = _ein(spec, am, b.rad + (n + 2) * e * bm)
    if np.any(a.rad):
        r = r + _ein(spec, a.rad, bm + b.rad)
    return Ball(m, _up(r, 2 * n + 12))


def concatenate(bs, axis=0):
    bs = [asball(b) for b in bs]
    return Ball(np.concatenate([b.mid for b in bs], axis), np.concatenate([b.rad for b in bs], axis))


def stack(bs, axis=0):
    bs = [asball(b) for b in bs]
    return Ball(np.stack([b.mid for b in bs], axis), np.stack([b.rad for b in bs], axis))


def hull(a, b):
    """the smallest ball (up to rounding) containing two real balls"""
    lo = np.minimum(a.lower(), b.lower()); hi = np.maximum(a.upper(), b.upper())
    return from_interval(lo, hi)


def from_interval(lo, hi):
    lo = np.asarray(lo, float); hi = np.asarray(hi, float)
    m = 0.5 * (lo + hi)
    r = np.maximum(hi - m, m - lo)
    return Ball(m, _up(r + 2 * U * np.abs(m), 6))


def selftest():
    from flint import arb, ctx
    ctx.prec = 300
    rng = np.random.default_rng(1)
    x = Ball(rng.uniform(0.5, 3, 50), rng.uniform(0, 1e-3, 50)); y = Ball(rng.uniform(-3, 3, 50), rng.uniform(0, 1e-6, 50))
    def chk(name, b, f):
        bad = 0
        for i in range(50):
            for s in (-1, 0, 1):
                xa = arb(float(x.mid[i])) + s * arb(float(x.rad[i])); ya = arb(float(y.mid[i])) - s * arb(float(y.rad[i]))
                v = f(xa, ya)
                if abs(float(v.mid()) - b.mid[i]) > b.rad[i]:
                    bad += 1
        print('  %-6s %s (max rad %.2e)' % (name, 'ok' if bad == 0 else 'FAIL %d' % bad, b.rad.max()))
        return bad
    bad = 0
    bad += chk('add', x + y, lambda a, b: a + b); bad += chk('mul', x * y, lambda a, b: a * b)
    bad += chk('div', y / x, lambda a, b: b / a); bad += chk('exp', y.exp(), lambda a, b: b.exp())
    bad += chk('log', x.log(), lambda a, b: a.log()); bad += chk('sqrt', x.sqrt(), lambda a, b: a.sqrt())
    bad += chk('pow', x.pow(-1.5), lambda a, b: a ** arb(-1.5)); bad += chk('sinh', y.sinh(), lambda a, b: b.sinh())
    bad += chk('asinh', y.arsinh(), lambda a, b: b.asinh())
    A = Ball(rng.normal(size=(50, 7)), 1e-9); B = Ball(rng.normal(size=(7,)), 1e-12)
    E = einsum('ij,j->i', A, B)
    ok = all(abs(sum(float(A.mid[i, j]) * float(B.mid[j]) for j in range(7)) - E.mid[i]) <= E.rad[i] for i in range(50))
    print('  einsum', 'ok' if ok else 'FAIL'); bad += (not ok)
    return bad


if __name__ == '__main__':
    raise SystemExit(selftest())
