"""Vectorised double-double arithmetic on numpy arrays (error-free transformations; about 32 significant digits).
Used to time the residual kernel at the precision the tables need (computed)."""
import numpy as np


def two_sum(a, b):
    s = a + b; bb = s - a
    return s, (a - (s - bb)) + (b - bb)


def quick_two_sum(a, b):
    s = a + b
    return s, b - (s - a)


def two_prod(a, b):
    p = a * b
    # Dekker split (numpy has no fma)
    c = 134217729.0
    t = c * a; ah = t - (t - a); al = a - ah
    t = c * b; bh = t - (t - b); bl = b - bh
    return p, ((ah * bh - p) + ah * bl + al * bh) + al * bl


class DD:
    __array_priority__ = 1000
    __slots__ = ('hi', 'lo')

    def __init__(self, hi, lo=None):
        self.hi = np.asarray(hi, float)
        self.lo = np.zeros_like(self.hi) if lo is None else np.asarray(lo, float)

    @staticmethod
    def c(o, like):
        if isinstance(o, DD):
            return o
        return DD(np.broadcast_to(np.asarray(o, float), like.hi.shape))

    def __add__(self, o):
        o = DD.c(o, self)
        s, e = two_sum(self.hi, o.hi)
        t, f = two_sum(self.lo, o.lo)
        e = e + t; s, e = quick_two_sum(s, e); e = e + f
        return DD(*quick_two_sum(s, e))
    __radd__ = __add__

    def __neg__(self):
        return DD(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-DD.c(o, self))

    def __rsub__(self, o):
        return DD.c(o, self) - self

    def __mul__(self, o):
        if not isinstance(o, DD):
            o = np.asarray(o, float)
            p, e = two_prod(self.hi, o)
            e = e + self.lo * o
            return DD(*quick_two_sum(p, e))
        p, e = two_prod(self.hi, o.hi)
        e = e + (self.hi * o.lo + self.lo * o.hi)
        return DD(*quick_two_sum(p, e))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = DD.c(o, self)
        q1 = self.hi / o.hi
        r = self - o * q1
        q2 = r.hi / o.hi
        r = r - o * q2
        q3 = r.hi / o.hi
        q1, q2 = quick_two_sum(q1, q2)
        return DD(q1, q2) + q3

    def __rtruediv__(self, o):
        return DD.c(o, self) / self

    def exp(self):
        # exp(hi + lo) = exp(hi) (1 + lo + ...): refine exp(hi) with Newton on log is costly; use Taylor of the
        # reduced argument r = x - k ln2 with k = round(x / ln2), in double-double
        ln2 = DD(0.6931471805599453, 2.3190468138462996e-17)
        k = np.round(self.hi / 0.6931471805599453)
        r = self - ln2 * k
        r = r * (1.0 / 1024)                      # scale down, square 10 times
        s = DD(np.ones_like(r.hi)); term = DD(np.ones_like(r.hi))
        for n in range(1, 14):
            term = term * r / n
            s = s + term
        for _ in range(10):
            s = s * s
        return DD(np.ldexp(s.hi, k.astype(int)), np.ldexp(s.lo, k.astype(int)))
