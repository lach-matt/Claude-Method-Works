"""Jets of order K (K = 3: twenty Taylor coefficients in (t, sigma, x); K = 0: values) with interval coefficients,
vectorised over N evaluations, by the rules of def:tl5-jets: endpoint rules for + and x, rounded outward in float64.
"""
import numpy as np
from fractions import Fraction
from math import comb, factorial

NINF, PINF = -np.inf, np.inf
def dn(x, k=1):
    for _ in range(k): x = np.nextafter(x, NINF)
    return x
def up(x, k=1):
    for _ in range(k): x = np.nextafter(x, PINF)
    return x

def mindices(K):
    out = []
    for s in range(K + 1):
        for a in range(s, -1, -1):
            for b in range(s - a, -1, -1):
                out.append((a, b, s - a - b))
    return out

class Ctx:
    def __init__(self, K):
        self.K = K
        self.A = mindices(K)
        self.idx = {a: i for i, a in enumerate(self.A)}
        self.pairs = []        # for each alpha: list of (i_beta, i_beta')
        for a in self.A:
            pl = []
            for b in self.A:
                bp = (a[0] - b[0], a[1] - b[1], a[2] - b[2])
                if min(bp) >= 0:
                    pl.append((self.idx[b], self.idx[bp]))
            self.pairs.append(pl)

def iv_mul(alo, ahi, blo, bhi):
    # midpoint-radius product rule [m +- r][m' +- r'] in [mm' +- (|m| r' + |m'| r + r r')]
    m1 = 0.5 * (alo + ahi); r1 = up(np.maximum(ahi - m1, m1 - alo))
    m2 = 0.5 * (blo + bhi); r2 = up(np.maximum(bhi - m2, m2 - blo))
    mm = m1 * m2
    rr = up(up(up(np.abs(m1) * r2) + up(np.abs(m2) * r1)) + up(r1 * r2))
    rr = up(rr + np.abs(mm) * 2.3e-16)
    return dn(mm - rr), up(mm + rr)

def const_iv(q):
    """Float enclosure of a rational or float constant."""
    if isinstance(q, Fraction) or isinstance(q, int):
        f = float(q)
        if Fraction(f) == Fraction(q): return f, f
        return float(dn(np.float64(f))), float(up(np.float64(f)))
    raise TypeError(q)

class Jet:
    __slots__ = ('c', 'lo', 'hi')
    def __init__(self, c, lo, hi):
        self.c, self.lo, self.hi = c, lo, hi
    # construction
    @staticmethod
    def const(c, lo, hi, n):
        L = np.zeros((len(c.A), n)); H = np.zeros((len(c.A), n))
        L[0] = lo; H[0] = hi
        return Jet(c, L, H)
    def __add__(self, o):
        if not isinstance(o, Jet): o = self.scalar_jet(o)
        return Jet(self.c, dn(self.lo + o.lo), up(self.hi + o.hi))
    __radd__ = __add__
    def __neg__(self):
        return Jet(self.c, -self.hi, -self.lo)
    def __sub__(self, o):
        if not isinstance(o, Jet): o = self.scalar_jet(o)
        return self + (-o)
    def __rsub__(self, o):
        return (-self) + o
    def scalar_jet(self, q):
        lo, hi = const_iv(Fraction(q))
        L = np.zeros_like(self.lo); H = np.zeros_like(self.hi)
        L[0] = lo; H[0] = hi
        return Jet(self.c, L, H)
    def scale_iv(self, slo, shi):
        """Multiply every coefficient by the interval [slo, shi] (arrays broadcast over N, or floats)."""
        lo, hi = iv_mul(self.lo, self.hi, slo, shi)
        return Jet(self.c, lo, hi)
    def scale(self, q):
        """Multiply by an exact rational q (enclosed in float)."""
        lo, hi = const_iv(Fraction(q))
        return self.scale_iv(lo, hi)
    def __mul__(self, o):
        if not isinstance(o, Jet):
            return self.scale(o)
        c = self.c
        n = self.lo.shape[1]
        L = np.empty_like(self.lo); H = np.empty_like(self.hi)
        for ia, pl in enumerate(c.pairs):
            slo = shi = None
            for (ib, ibp) in pl:
                plo, phi = iv_mul(self.lo[ib], self.hi[ib], o.lo[ibp], o.hi[ibp])
                if slo is None: slo, shi = plo, phi
                else: slo, shi = dn(slo + plo), up(shi + phi)
            L[ia] = slo; H[ia] = shi
        return Jet(c, L, H)
    __rmul__ = __mul__
    def nu(self):
        L = self.lo.copy(); H = self.hi.copy(); L[0] = 0.0; H[0] = 0.0
        return Jet(self.c, L, H)
    def a0(self):
        return self.lo[0], self.hi[0]

def _powers(nu, K):
    out = [None, nu]
    for j in range(2, K + 1):
        out.append(out[-1] * nu)          # nu^j := nu^(j-1) nu
    return out

def recip(a):
    """1/a := sum_{j=0..3} (-1)^j a0^(-j-1) nu^j ; constant term must be a positive interval."""
    p1, p2 = a.a0()
    if not (p1 > 0).all(): raise ValueError('reciprocal of a non-positive interval')
    K = a.c.K
    n = p1.shape[0]
    res = Jet.const(a.c, dn(1.0 / p2, 2), up(1.0 / p1, 2), n)
    if K == 0: return res
    nu = a.nu(); pw = _powers(nu, min(K, 3))
    for j in range(1, min(K, 3) + 1):
        clo = dn(p2 ** (-j - 1), 4); chi = up(p1 ** (-j - 1), 4)
        if j % 2 == 1: clo, chi = -chi, -clo
        res = res + pw[j].scale_iv(clo, chi)
    return res

def sqrt(a):
    """sqrt a := sum_{j=0..3} binom(1/2, j) a0^(1/2 - j) nu^j."""
    p1, p2 = a.a0()
    if not (p1 > 0).all(): raise ValueError('square root of a non-positive interval')
    K = a.c.K
    n = p1.shape[0]
    res = Jet.const(a.c, dn(np.sqrt(p1), 2), up(np.sqrt(p2), 2), n)
    if K == 0: return res
    nu = a.nu(); pw = _powers(nu, min(K, 3))
    binoms = {1: Fraction(1, 2), 2: Fraction(-1, 8), 3: Fraction(1, 16)}
    for j in range(1, min(K, 3) + 1):
        # a0^(1/2 - j) is decreasing in a0
        plo = dn(p2 ** (0.5 - j), 4); phi = up(p1 ** (0.5 - j), 4)
        bl, bh = const_iv(binoms[j])
        clo, chi = iv_mul(bl, bh, plo, phi)
        res = res + pw[j].scale_iv(clo, chi)
    return res

def exp(a):
    """e^a := e^(a0) sum_{j=0..3} nu^j/j!."""
    p1, p2 = a.a0()
    K = a.c.K
    n = p1.shape[0]
    elo = dn(np.exp(p1), 4); ehi = up(np.exp(p2), 4)
    if K == 0:
        return Jet.const(a.c, elo, ehi, n)
    nu = a.nu(); pw = _powers(nu, min(K, 3))
    s = Jet.const(a.c, np.ones(n), np.ones(n), n)
    for j in range(1, min(K, 3) + 1):
        s = s + pw[j].scale(Fraction(1, factorial(j)))
    return s.scale_iv(elo, ehi)
