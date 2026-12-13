"""RIG-FAST: Taylor models of order K over a cell, binary64, outward rounded (real only).  Drop-in for rig2/tmk.py: the
same public API (TMK, set_order, kc, _tables, zeros, coerce, einsum, var, evalp, selftest, module K), the same
mathematics, faster arithmetic, and a radius accounting stated once and applied everywhere (below).

A TMK stands for the set of functions of the cell's normalised coordinates delta in [-1, 1]^3 of the form
    p(delta) + e(delta),   p = sum_(|alpha| <= K) c_alpha delta^alpha,   |e(delta)| <= rad,
shared by every quantity on the same cell.  c has shape (KC,) + S (KC = C(K+3, 3), multi-indices ordered by degree, so
degree d occupies the contiguous block DST[d] : DST[d+1]), rad has shape S.  A_d = sum_(|alpha| = d) |c_alpha| and
S = sum_d A_d bound |p| (|delta^alpha| <= 1).

ERROR MODEL (U = 2^-53, round to nearest, binary64; ETA = 1e-300 absorbs underflow):
 (E1) a sum of n terms, each a product of at most two floats, evaluated by numpy in any order (pairwise, blocked, BLAS,
      FMA or not) differs from the exact sum by at most gamma_n sum|terms|, gamma_n = nU/(1 - nU) <= 2nU.  Adding terms
      that are exactly zero (0 * x = 0 for finite x, and x + 0 = x) changes neither the sum nor the bound, so a matrix
      product with a 0/1 selection matrix (the small-shape coefficient product, _cmul) is such a sum.
 (E2) a nonnegative quantity built from nonnegative floats by + and x, whose expression tree has "depth" m (an addition
      adds 1 to the larger depth of its operands, a product adds 1 to the SUM of their depths; a sum of n terms counts
      n - 1), is overestimated by its exact value at most by the factor (1 - U)^-m <= 1 + 2mU (mU <= 1/4).
      rup(r, m) = fl(r * (1 + 2(m + 1)U)) + ETA is therefore an upper bound of the exact value (the factor is exact,
      the final product rounds by at most U, and 2(m + 1)U - U - (higher order) >= 2mU).  Every radius below is
      formed in floating point from nonnegative quantities and passed through rup with a depth bound that is at
      least its true depth; the depth bounds are generous (DEPTH, below), never tight.
 (E3) libm's exp, log, sinh, cosh, power are accurate to 4 ulp (relative LIB = 8U), sqrt and the basic operations are
      correctly rounded; these are the only platform assumptions (as in ball.py).  A libm value y of f(x) thus has
      f(x) <= y / (1 - 8U) <= y (1 - U)^-9: it enters (E2) with depth 9.
 Per operation (a, b TMKs; S, A_d of the stored coefficients, which are exact floats):
  - a +- b: c_q = fl(a_q +- b_q) errs by <= U|c_q|/(1 - U) per coefficient: rad = ra + rb + 2U sum|c_q|.
  - x * a (x an exact float array): rad = |x| ra + 2U sum|c_q|; Ball (m, rho) * a: rad = |m| ra + rho (S_a + ra)
    + 2U sum|c_q|.
  - a * b: the kept coefficients c_q = sum_(i+j=q) a_i b_j with at most pmax terms each err by <= gamma_pmax
    sum|a_i b_j| (E1), together <= 2 pmax U S_a S_b; the dropped part sum_(|i|+|j|>K) a_i b_j delta^(i+j) is bounded
    by sum_(d+e>K) A_d B_e; the remainders by S_a rb + ra S_b + ra rb:
        rad = S_a (rb + 2(pmax + 1) U S_b) + ra (S_b + rb) + sum_(d=1..K) A_d sum_(e >= K+1-d) B_e.
  - einsum of two TMKs with n terms per output entry: the same, with every product replaced by the contraction
    (rounding gamma_(n pmax), so 2(n pmax + 1)U), all terms in one stacked einsum of nonnegative arrays.
  - f(a) for f in recip, exp, log, pow, sqrt, sinh: the Taylor polynomial of order K at c_0 (coefficients as Balls,
    ball.py) evaluated by Horner in TMK arithmetic on D = a - c_0, plus the Lagrange remainder
    max_(hull)|f^(K+1)|/(K+1)! rho^(K+1), rho >= sup|D| (the inflated spread), the hull [c_0 - rho, c_0 + rho] rounded
    outward; max|f^(K+1)| from monotonicity, with libm's 4 ulp (E3).
  - bounds over the cell (upper, lower, absup, abslo, the hull) use the inflated spread and round the final sum
    outward by 2U|.| + ETA.
 (E4) ETA bounds the total of all underflow losses of an entry (each at most 2^-1075 per operation, magnitudes below
      1e20, far fewer than 1e20 operations per entry).  It is added only where an underflow can have occurred: sums of
      stored floats are exact in the subnormal range, and a product with an identically zero factor is exactly 0, so
      entries whose inputs are all exactly zero stay exactly zero (rupz, rupm).  This keeps structural zeros zero, which
      the term-list einsum and the jet products exploit.
 Unrounded sums (RIG-AUD1's M1).  S, A_d, the tails and the einsum sums of S are float sums of nonnegative stored
      numbers and are NOT rounded up where they are formed; their own depth (a sum of KC terms counts KC - 1, in any order
      by E1) is counted in the depth bound of the rup that finishes every radius in which they appear: the product
      (DEPTH = 2 KC + 3K + 16 >= 2 KC + K + 2, the depth of its radius formula with S_a, S_b and A_d at depth KC - 1),
      the einsums (DEPTH + (K + 3) n + 4), the scalar and Ball products (KC + 4), sums (KC + 2), segsum (cnt + KC + 4),
      spread (KC + 2).  RIG-AUD1's instance (a pure radius A times 1 + (KC - 1) coefficients U, which leaves rig2's and
      rig3c's product radius 0.61 U short at K = 3 and 11.7 U short at K = 4) is contained here with a margin of
      >= 80 U (K = 2), 130 U (K = 3), 195 U (K = 4) (t_aud1mul.py, run by t_fast.py beside the unpatched code).
 Constants (RIG-AUD1's nits).  Every series coefficient is a Ball or an exact float: 1/k in log is the Ball
      (fl(1/k), 2U/k); 1/k! divides by an exact float (Ball and TMK division count the rounding); p - k in pow is used
      as a float only where it is exact in binary64 (the half-integers and integers of production); otherwise x^(p-k) = x^p (1/x)^k with p - k a Ball, and the remainder's max|x^(p-K-1)| is x^p x^-(K+1) at an end
      of the hull (monotone).  A libm value used as a bound is
      evaluated at an outward-rounded argument: exp(hi) and cosh(m) take hi and m from _hull3, whose ends are
      fl(c_0 +- rho) moved outward by 2U|.| + ETA, which is at least one ulp beyond the rounded sum and therefore beyond
      the exact c_0 +- rho.
Speed (against rig2/tmk.py): one einsum per output coefficient over the gathered coefficient pairs with a cached
contraction path (small shapes: all pair products and one 0/1 matrix product), degree sums A_d by one 0/1 matrix product,
the truncation term by running tail sums, the radius terms of an
einsum fused into one stacked einsum, and fast paths for exact floats, Balls and constant TMKs (no pair products)."""
import itertools, math
from fractions import Fraction
import numpy as np
from ball import U, ETA, LIB, Ball

NV = 3
K = 3
_T = {}
_F = {}
_PATH = {}


def _tables(k):
    """(idx, pos, deg, PI, PJ, pmax) exactly as rig2/tmk.py: idx the multi-indices by degree, PI/PJ per output q"""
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


class _FT:
    pass


def _ft(k):
    """fast tables for order k"""
    if k in _F:
        return _F[k]
    idx, pos, deg, PI, PJ, pmax = _tables(k)
    f = _FT()
    f.KC = len(idx)
    f.DST = np.searchsorted(deg, np.arange(k + 2))            # degree d: [DST[d], DST[d+1])
    f.PI, f.PJ, f.pmax = PI, PJ, pmax
    f.npair = sum(len(p) for p in PI)
    f.DSEL = np.zeros((k + 1, f.KC)); f.DSEL[deg, np.arange(f.KC)] = 1.0     # A_d = DSEL @ |c| (sums of |c|, E1)
    # the coefficient product as one gather and one matrix product (small shapes): pairs in output order, SM[q, pair] = 1
    f.PIa = np.concatenate(PI); f.PJa = np.concatenate(PJ)
    q_of = np.concatenate([np.full(len(p), q) for q, p in enumerate(PI)])
    f.SM = np.zeros((f.KC, f.npair)); f.SM[q_of, np.arange(f.npair)] = 1.0
    # depth bounds (E2): a coefficient sum has depth <= KC; the radius formulas add at most 3K + 12 more
    f.DEPTH = 2 * f.KC + 3 * k + 16
    _F[k] = f
    return f


def set_order(k):
    global K
    K = int(k); _tables(K); _ft(K)


def kc():
    return len(_tables(K)[0])


def rup(r, m):
    """an upper bound of the exact value of a nonnegative quantity computed in floating point with depth <= m (E2)"""
    return r * (1.0 + 2 * (m + 1) * U) + ETA


def rupz(r, m):
    """rup for the radius of a SUM-type result (additions of stored floats, sums of stored terms): ETA only where
    r > 0.  Valid because floating addition is exact whenever its result is subnormal or zero (gradual underflow), so
    r = 0 means every input radius and every rounding term is 0 and the result is exact (E4)."""
    return r * (1.0 + 2 * (m + 1) * U) + ETA * (r > 0)


def rupm(r, m, mask):
    """rup for the radius of a PRODUCT-type result: ETA where mask, the entries whose factors are both not identically
    zero.  Where a factor is identically zero (all coefficients and radius 0) the product is exactly 0 (E4)."""
    return r * (1.0 + 2 * (m + 1) * U) + ETA * mask


CMUL_SMALL = 50000


def _cmul(ac, bc, f):
    """truncated coefficient product (same shapes): out[q] = sum_(i+j=q) ac[i] bc[j].  Small shapes (npair x entries <=
    CMUL_SMALL): every pair product at once, then SM @ products (a sum of the same at most pmax products plus exact
    zeros, E1); larger shapes: per output coefficient, its products added in sequence on contiguous rows (E1)."""
    n = ac[0].size
    if f.npair * n <= CMUL_SMALL:
        sh = ac.shape
        return (f.SM @ (ac.reshape(sh[0], n)[f.PIa] * bc.reshape(sh[0], n)[f.PJa])).reshape(sh)
    out = np.empty(ac.shape); tmp = np.empty(ac.shape[1:])
    for q in range(f.KC):                                   # sequential multiply-add on contiguous rows, no gathers
        I, J = f.PI[q], f.PJ[q]
        o = out[q]
        np.multiply(ac[I[0]], bc[J[0]], out=o)
        for t in range(1, len(I)):
            np.multiply(ac[I[t]], bc[J[t]], out=tmp); o += tmp
    return out


class TMK:
    __array_priority__ = 2600

    def __init__(self, c, rad=None):
        c = np.asarray(c, float)
        self.c = c
        if rad is None:
            self.rad = np.zeros(c.shape[1:])
        else:
            r = np.asarray(rad, float)
            self.rad = r if r.shape == c.shape[1:] else np.broadcast_to(r, c.shape[1:])
        self._cst = False            # hint: c[1:] is exactly zero (verified before any use)

    @staticmethod
    def const(x, rad=None):
        x = np.asarray(x, float)
        c = np.zeros((kc(),) + x.shape); c[0] = x
        t = TMK(c, rad); t._cst = True
        return t

    # structure
    @property
    def shape(self): return self.c.shape[1:]
    @property
    def is_complex(self): return False
    @property
    def mid(self): return self.c[0]

    def _like(self, c, rad, cst=False):
        t = TMK(c, rad); t._cst = cst
        return t

    def copy(self): return self._like(self.c.copy(), self.rad.copy(), self._cst)

    def _iscst(self):
        return self._cst and not self.c[1:].any()

    def _ad(self):
        """A_d (d = 0..K) as one array (K+1,) + S"""
        f = _ft(K)
        return (f.DSEL @ np.abs(self.c).reshape(f.KC, -1)).reshape((K + 1,) + self.c.shape[1:])

    def S(self): return np.abs(self.c).sum(axis=0)                      # range bound of the polynomial part
    def Adeg(self): return list(self._ad())

    def spread(self):
        """an upper bound of sup |x - c_0| over the cell (inflated: E2); +inf where the model holds a non-finite number"""
        r = rup(np.abs(self.c[1:]).sum(axis=0) + self.rad, _ft(K).KC + 2)
        return np.where(np.isnan(r), np.inf, r)

    def __getitem__(self, k):
        k2 = k if isinstance(k, tuple) else (k,)
        return self._like(self.c[(slice(None),) + k2], self.rad[k], self._cst)

    def __setitem__(self, k, v):
        v = self.coerce(v)
        if not self.c.flags.writeable: self.c = self.c.copy()
        if not self.rad.flags.writeable: self.rad = self.rad.copy()
        k2 = k if isinstance(k, tuple) else (k,)
        self.c[(slice(None),) + k2] = v.c; self.rad[k] = v.rad
        self._cst = self._cst and v._cst

    def reshape(self, *s):
        s = s[0] if len(s) == 1 and isinstance(s[0], tuple) else s
        return self._like(self.c.reshape((self.c.shape[0],) + tuple(s)), self.rad.reshape(s), self._cst)

    def moveaxis(self, a, b):
        a2 = a + 1 if a >= 0 else a; b2 = b + 1 if b >= 0 else b
        return self._like(np.moveaxis(self.c, a2, b2), np.moveaxis(self.rad, a, b), self._cst)

    def _bcto(self, sh):
        if self.shape == sh:
            return self
        c = self.c.reshape((self.c.shape[0],) + (1,) * (len(sh) - len(self.shape)) + self.shape)
        return self._like(np.broadcast_to(c, (self.c.shape[0],) + sh), np.broadcast_to(self.rad, sh), self._cst)

    def broadcast_to(self, s):
        b = self._bcto(tuple(s))
        return self._like(b.c.copy(), b.rad.copy(), self._cst)

    def _bc(self, o):
        if self.c.shape == o.c.shape:
            return self, o
        sh = np.broadcast_shapes(self.shape, o.shape)
        return self._bcto(sh), o._bcto(sh)

    def zeros(self, shape, cplx=False):
        assert not cplx
        t = TMK(np.zeros((kc(),) + tuple(shape))); t._cst = True
        return t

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
    # RIG-FAST: a non-finite model (nan from inf - inf or 0 * inf) gives the trivial bound, never a nan (which would
    # compare false and pass a test it should fail)
    def upper(self):
        s = self.c[0] + self.spread()
        with np.errstate(invalid='ignore'):                 # RIG-AUD2: s = -inf gives -inf + inf = nan below
            return np.where(np.isfinite(s), s + 2 * U * np.abs(s) + ETA, np.inf)

    def lower(self):
        s = self.c[0] - self.spread()
        with np.errstate(invalid='ignore'):
            return np.where(np.isfinite(s), s - 2 * U * np.abs(s) - ETA, -np.inf)

    def absup(self):
        s = np.abs(self.c[0]) + self.spread()
        return np.where(np.isnan(s), np.inf, s * (1 + 4 * U) + ETA)

    def abslo(self):
        s = np.abs(self.c[0]) - self.spread()
        with np.errstate(invalid='ignore'):                 # RIG-AUD2: s = +inf gives inf - inf = nan below
            return np.where(np.isfinite(s), np.maximum(s - 2 * U * np.abs(s) - ETA, 0.0), 0.0)

    def to_ball(self):
        return Ball(self.c[0], self.spread())

    # arithmetic
    def __neg__(self): return self._like(-self.c, self.rad, self._cst)

    def _addc(self, x, xr=None):
        """self + x for x an exact float array (or a Ball's mid with radius xr): only c_0 changes"""
        x = np.asarray(x, float)
        sh = np.broadcast_shapes(self.shape, x.shape)
        a = self._bcto(sh)
        c = np.array(a.c)                                   # a writeable copy
        c[0] = c[0] + x
        r = a.rad + 2 * U * np.abs(c[0])
        if xr is not None:
            r = r + xr
        return self._like(c, rupz(r, 3), a._cst)

    def _lin(self, o, sgn):
        if not isinstance(o, (TMK, Ball)) and not hasattr(o, 'g'):
            return self._addc(sgn * np.asarray(o, float))
        if isinstance(o, Ball):
            assert not o.is_complex
            return self._addc(sgn * o.mid, o.rad)
        a, b = self._bc(self.coerce(o))
        c = a.c + b.c if sgn > 0 else a.c - b.c
        r = a.rad + b.rad + 2 * U * np.abs(c).sum(axis=0)
        return self._like(c, rupz(r, _ft(K).KC + 2), a._cst and b._cst)

    def __add__(self, o): return self._lin(o, 1)
    __radd__ = __add__
    def __sub__(self, o): return self._lin(o, -1)
    def __rsub__(self, o): return (-self)._lin(o, 1)

    def _scal(self, x, xr=None):
        """self * x for x an exact float array, or a Ball (x, xr)"""
        x = np.asarray(x, float)
        sh = np.broadcast_shapes(self.shape, x.shape)
        a = self._bcto(sh)
        c = a.c * x
        f = _ft(K)
        r = np.abs(x) * a.rad + 2 * U * np.abs(c).sum(axis=0)
        xnz = x != 0
        if xr is not None and np.any(xr):
            r = r + xr * (a.S() + a.rad)
            xnz = xnz | (xr != 0)
        mask = xnz & (a.c.any(axis=0) | (a.rad != 0))
        return self._like(c, rupm(r, f.KC + 4, mask), a._cst)

    def __mul__(self, o):
        if not isinstance(o, (TMK, Ball)) and not hasattr(o, 'g'):
            return self._scal(o)
        if isinstance(o, Ball):
            assert not o.is_complex
            return self._scal(o.mid, o.rad)
        o = self.coerce(o)
        if o._iscst():
            return self._scal(o.c[0], o.rad)
        if self._iscst():
            return o._scal(self.c[0], self.rad)
        a, b = self._bc(o)
        f = _ft(K)
        c = _cmul(a.c, b.c, f)
        Aa, Bb = a._ad(), b._ad()
        Sa, Sb = Aa.sum(axis=0), Bb.sum(axis=0)
        r = Sa * (b.rad + 2 * (f.pmax + 1) * U * Sb) + a.rad * (Sb + b.rad)
        if K >= 1:
            t = Bb[K]; hi = Aa[1] * t                       # t = sum_(e >= K+1-d) B_e, built from the top
            for d in range(2, K + 1):
                t = t + Bb[K + 1 - d]
                hi = hi + Aa[d] * t
            r = r + hi
        mask = ((Sa > 0) | (a.rad != 0)) & ((Sb > 0) | (b.rad != 0))
        return self._like(c, rupm(r, f.DEPTH, mask))
    __rmul__ = __mul__

    def __truediv__(self, o):
        if isinstance(o, Ball):
            return self * o.recip()
        if isinstance(o, TMK) or hasattr(o, 'g'):
            return self * self.coerce(o).recip()
        o = np.asarray(o, float)
        q = 1.0 / o
        return self._scal(q, 2 * U * np.abs(q))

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

    def _series(self, co, fmax, rho=None):
        """sum_k co[k] D^k (co: Balls of f^(k)(c0)/k!, k <= K) + fmax rho^(K+1), D = self - c0 (Horner);
        rho >= sup|D| (the inflated spread), fmax >= max|f^(K+1)|/(K+1)! over the hull (both upper bounds)"""
        if rho is None:
            rho = self.spread()
        c = np.array(self.c); c[0] = 0.0
        D = self._like(c, self.rad)
        p = D._scal(co[K].mid, co[K].rad)
        for k in range(K - 1, 0, -1):
            p = (p + co[k]) * D
        p = p + co[0]
        rk = rho
        for _ in range(K):
            rk = rk * rho
        return self._like(p.c, rup(p.rad + fmax * rk, K + 3))

    def _hull3(self):
        """(rho, lo, hi): rho >= sup|x - c0|, [lo, hi] contains the range (outward rounded)"""
        rho = self.spread()
        lo = self.c[0] - rho; hi = self.c[0] + rho
        return rho, lo - 2 * U * np.abs(lo) - ETA, hi + 2 * U * np.abs(hi) + ETA

    def _hull(self):
        """(lo, hi) containing the range (outward rounded), as rig2/tmk.py"""
        return self._hull3()[1:]

    def recip(self):
        rho, lo, hi = self._hull3()
        assert np.all((lo > 0) | (hi < 0)), 'TMK recip: range contains 0'
        a = np.minimum(np.abs(lo), np.abs(hi))
        x = Ball(self.c[0])
        r0 = x.recip()
        co = []; t = r0
        for k in range(K + 1):
            co.append(t); t = -(t * r0)                    # (-1)^k x^-(k+1)
        ia = 1.0 / a                                        # |f^(K+1)|/(K+1)! = |x|^-(K+2) <= a^-(K+2)
        fm = ia
        for _ in range(K + 1):
            fm = fm * ia
        return self._series(co, rup(fm, 2 * K + 4), rho)

    def exp(self):
        rho, lo, hi = self._hull3()
        e0 = Ball(self.c[0]).exp()
        co = [e0 / float(math.factorial(k)) for k in range(K + 1)]
        fmax = rup(np.exp(hi) / math.factorial(K + 1), 10)  # hi is _hull3's outward-rounded upper end: exp(hi) >= max
        return self._series(co, fmax, rho)

    def log(self):
        rho, lo, hi = self._hull3()
        assert np.all(lo > 0), 'TMK log: range reaches 0'
        x = Ball(self.c[0]); r0 = x.recip()
        co = [x.log()]; t = r0
        for k in range(1, K + 1):                           # (-1)^(k+1) x^-k / k, with 1/k as the Ball (fl(1/k), 2U/k)
            co.append(t * Ball(np.array((-1.0) ** (k + 1) / k), np.array(2 * U / k))); t = t * r0
        il = 1.0 / lo                                       # |f^(K+1)|/(K+1)! = 1/((K+1) x^(K+1))
        fm = il
        for _ in range(K):
            fm = fm * il
        return self._series(co, rup(fm / (K + 1), 2 * K + 3), rho)

    def pow(self, p):
        rho, lo, hi = self._hull3()
        assert np.all(lo > 0), 'TMK pow: range reaches 0'
        p = float(p)
        x = Ball(self.c[0])
        co = []; b = Ball(np.array(1.0))
        exact = all(Fraction(p - k) == Fraction(p) - k for k in range(K + 2))     # p - k exact in binary64 (RIG-AUD1)
        if exact:                                            # p a half-integer or integer, as in production
            for k in range(K + 1):
                co.append(x.pow(p - k) * b)                  # C(p, k) x^(p-k)
                b = b * float(p - k) / float(k + 1)
        else:                                                # x^(p-k) = x^p (1/x)^k; p - k as the Ball p - k
            t = x.pow(p); ir = x.recip()
            for k in range(K + 1):
                co.append(t * b)
                b = b * (Ball(np.array(p)) - float(k)) / float(k + 1)
                t = t * ir
        bK = rup(abs(float(b.mid)) + float(b.rad), 2)        # |C(p, K+1)|
        if exact:
            e = p - K - 1
            fmax = rup(bK * np.maximum(np.power(lo, e), np.power(hi, e)), 11)
        else:                                                # x^(p-K-1) = x^p x^-(K+1), monotone: max at an end
            gl = il = 1.0 / lo; gh = ih = 1.0 / hi
            for _ in range(K):
                gl = gl * il; gh = gh * ih
            fmax = rup(bK * np.maximum(np.power(lo, p) * gl, np.power(hi, p) * gh), 2 * K + 13)
        return self._series(co, fmax, rho)

    def sqrt(self): return self.pow(0.5)

    def sinh(self):
        rho, lo, hi = self._hull3()
        x = Ball(self.c[0])
        s0, c0 = x.sinh(), (x.exp() + (-x).exp()) * 0.5
        co = [(s0 if k % 2 == 0 else c0) / float(math.factorial(k)) for k in range(K + 1)]
        m = np.maximum(np.abs(lo), np.abs(hi))              # lo, hi outward-rounded (_hull3): m >= sup |x|, exactly
        fmax = rup(np.cosh(m) / math.factorial(K + 1), 11)
        return self._series(co, fmax, rho)

    def segsum(self, starts, cnt):
        c = np.add.reduceat(self.c, starts, axis=1)
        sh = (-1,) + (1,) * (self.rad.ndim - 1)
        r = np.add.reduceat(self.rad, starts, axis=0) + (2 * (cnt + 1) * U).reshape(sh) * np.add.reduceat(self.S(), starts, axis=0)
        return self._like(c, rupz(r, int(cnt.max()) + _ft(K).KC + 4))


def zeros(shape, cplx=False):
    assert not cplx
    t = TMK(np.zeros((kc(),) + tuple(shape))); t._cst = True
    return t


def coerce(x):
    if isinstance(x, TMK):
        return x
    return TMK.const(0.0).coerce(x)


def _E(spec, *ops):
    """np.einsum with a contraction path cached per (spec, shapes)"""
    key = (spec,) + tuple(o.shape for o in ops)
    p = _PATH.get(key)
    if p is None:
        p = np.einsum_path(spec, *ops, optimize='greedy')[0]
        if len(_PATH) < 20000:
            _PATH[key] = p
    return np.einsum(spec, *ops, optimize=p)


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
    f = _ft(K)
    if len(ops) == 1:
        a = ops[0]
        c = np.einsum('z' + ins[0] + '->z' + out, a.c)
        if n == 1 and len(set(ins[0])) == len(ins[0]) and sorted(ins[0]) == sorted(out):
            return a._like(c, np.einsum(spec, a.rad), a._cst)          # a pure transpose: exact
        r = np.einsum(spec, a.rad) + 2 * (n + 1) * U * np.einsum(spec, a.S())
        return a._like(c, rupz(r, n + f.KC + 4))
    if len(ops) > 2:
        rest = ''.join(ins[2:]) + out
        keep = ''.join(dict.fromkeys(ch for ch in ins[0] + ins[1] if ch in rest))
        ab = einsum('%s,%s->%s' % (ins[0], ins[1], keep), ops[0], ops[1])
        return einsum(','.join([keep] + ins[2:]) + '->' + out, ab, *ops[2:])
    a, b = ops
    A, B = ins
    dep = f.DEPTH + (K + 3) * n + 4
    if b._iscst() or a._iscst():
        if a._iscst():                                      # keep the constant second
            a, b, A, B = b, a, B, A
        b0 = b.c[0]
        c = _E('z%s,%s->z%s' % (A, B, out), a.c, b0)
        Sa = a.S()
        X = np.stack(np.broadcast_arrays(Sa, a.rad))
        Y = np.stack(np.broadcast_arrays(b.rad + 2 * (n + 1) * U * np.abs(b0), np.abs(b0) + b.rad))
        r = _E('z%s,z%s->%s' % (A, B, out), X, Y)
        mask = _E('%s,%s->%s' % (A, B, out), ((Sa > 0) | (a.rad != 0)).astype(float), ((b0 != 0) | (b.rad != 0)).astype(float)) > 0
        return TMK(c, rupm(r, dep, mask))
    sp = _spein(A, B, out, a, b, sizes)
    if sp is not None:
        return sp
    s2 = 'P%s,P%s->%s' % (A, B, out)
    cs = [_E('%s,%s->%s' % (A, B, out), a.c[0], b.c[0])]
    for q in range(1, f.KC):
        cs.append(_E(s2, a.c[f.PI[q]], b.c[f.PJ[q]]))
    c = np.stack(cs)
    Aa, Bb = a._ad(), b._ad()
    Sa, Sb = Aa.sum(axis=0), Bb.sum(axis=0)
    tail = np.cumsum(Bb[::-1], axis=0)[::-1]
    # rad = E(Sa, rb + 2(n pmax + 1)U Sb) + E(ra, Sb + rb) + sum_d E(A_d, tail_(K+1-d)), as one stacked einsum
    X = [Sa, a.rad] + [Aa[d] for d in range(1, K + 1)]
    Y = [b.rad + 2 * (n * f.pmax + 1) * U * Sb, Sb + b.rad] + [tail[K + 1 - d] for d in range(1, K + 1)]
    X = np.stack(np.broadcast_arrays(*X)); Y = np.stack(np.broadcast_arrays(*Y))
    r = _E('z%s,z%s->%s' % (A, B, out), X, Y)
    mask = _E('%s,%s->%s' % (A, B, out), ((Sa > 0) | (a.rad != 0)).astype(float), ((Sb > 0) | (b.rad != 0)).astype(float)) > 0
    return TMK(c, rupm(r, dep, mask))


SPARSE_FRACTION = 0.5          # use the term-list path when it needs at most this fraction of the dense terms
TCHUNK_ELEMS = 1 << 17         # coefficient elements per batched product in the term-list path
_PLAN = {}


def _nzmask(t, nb):
    """entries (over the index axes after nb batch axes) that are not identically zero: some coefficient or the radius
    is nonzero.  An entry with every coefficient and the radius exactly 0 is the zero function on the cell."""
    m = t.c.any(axis=(0,) + tuple(range(1, nb + 1)))
    r = t.rad.any(axis=tuple(range(nb))) if nb else (t.rad != 0)
    return m | r


def _spein(A, B, out, a, b, sizes):
    """two-operand einsum as a list of nonzero terms: out[o] = sum_t a[ia_t] b[ib_t].  Each term is a TMK product (the
    rule of TMK.__mul__: rounding 2(pmax + 1)U S_a S_b, truncation sum A_d tail_(K+1-d)(B), remainders), and the terms
    of an output entry are added as in segsum (rounding 2(cnt + 1)U sum_t sum_q |c_q|, with sum_q |c_q| bounded by
    (1 + 2(pmax + 1)U) S_a S_b).  Used when the operands' structural zeros remove most dense terms.  Requires the batch
    letters (in A, B and out) to be a common prefix of A, B and out with equal sizes, and no repeated letter within A, B
    or out; returns None otherwise or when the term list is not much shorter than the dense one."""
    if len(set(A)) < len(A) or len(set(B)) < len(B) or len(set(out)) < len(out):
        return None
    nb = 0
    while nb < min(len(A), len(B), len(out)) and A[nb] == B[nb] == out[nb]:
        nb += 1
    if any(ch in A[nb:] and ch in B[nb:] and ch in out[nb:] for ch in A[nb:]):
        return None
    if a.shape[:nb] != b.shape[:nb]:
        return None
    # RIG-AUD2: the term list is built from the stored shapes; a letter stored with size 1 in one operand and
    # broadcast to a larger size by numpy's rules would lose its terms, so leave such a contraction to the dense path
    if any(d != sizes[ch] for ch, d in zip(A, a.shape)) or any(d != sizes[ch] for ch, d in zip(B, b.shape)):
        return None
    ai, bi, oi = A[nb:], B[nb:], out[nb:]
    if not ai or not bi:
        return None
    dense = 1
    for ch in set(ai + bi):
        dense *= sizes[ch]
    ma, mb = _nzmask(a, nb), _nzmask(b, nb)
    key = (A, B, out, a.shape, b.shape, ma.tobytes(), mb.tobytes())
    plan = _PLAN.get(key)
    if plan is None:
        plan = _mkplan(ai, bi, oi, a.shape[nb:], b.shape[nb:], ma, mb, sizes, dense)
        if len(_PLAN) < 5000:
            _PLAN[key] = plan
    if plan is False:
        return None
    ea, eb, ia, ib, starts, cnt, uo, nout, oshape = plan
    f = _ft(K)
    KC = f.KC
    bsh = a.shape[:nb]
    Bsz = int(np.prod(bsh)) if nb else 1
    # compact the nonzero entries, index axis before the batch axis: (KC, n_entries, Bsz), contiguous
    Act = np.ascontiguousarray(a.c.reshape((KC, Bsz, -1))[:, :, ea].transpose(0, 2, 1))
    Art = np.ascontiguousarray(np.broadcast_to(a.rad, a.shape).reshape((Bsz, -1))[:, ea].T)
    Bct = np.ascontiguousarray(b.c.reshape((KC, Bsz, -1))[:, :, eb].transpose(0, 2, 1))
    Brt = np.ascontiguousarray(np.broadcast_to(b.rad, b.shape).reshape((Bsz, -1))[:, eb].T)
    Aa = np.add.reduceat(np.abs(Act), f.DST[:-1], axis=0); Sa = Aa.sum(axis=0)
    Bb = np.add.reduceat(np.abs(Bct), f.DST[:-1], axis=0); Sb = Bb.sum(axis=0)
    tl = np.cumsum(Bb[::-1], axis=0)[::-1]
    g1 = 2 * (f.pmax + 1) * U
    Oc = np.zeros((KC, nout, Bsz)); Or = np.zeros((nout, Bsz))
    per = max(1, TCHUNK_ELEMS // (KC * max(Bsz, 1)))
    ns = len(starts)
    s0 = 0
    while s0 < ns:
        s1 = s0 + 1
        while s1 < ns and starts[s1] + cnt[s1] - starts[s0] <= per:
            s1 += 1
        t0 = int(starts[s0]); t1 = int(starts[s1 - 1] + cnt[s1 - 1])
        I = ia[t0:t1]; J = ib[t0:t1]
        c = np.empty((KC, t1 - t0, Bsz))
        c[0] = Act[0, I] * Bct[0, J]
        for q in range(1, KC):
            P, Q = f.PI[q], f.PJ[q]
            c[q] = np.einsum('p...,p...->...', Act[P[:, None], I], Bct[Q[:, None], J])
        SaI, SbJ = Sa[I], Sb[J]
        r = SaI * (Brt[J] + g1 * SbJ) + Art[I] * (SbJ + Brt[J])
        for d in range(1, K + 1):
            r = r + Aa[d, I] * tl[K + 1 - d, J]
        st = starts[s0:s1] - t0
        cn = cnt[s0:s1][:, None]
        Oc[:, uo[s0:s1]] = np.add.reduceat(c, st, axis=1)
        Or[uo[s0:s1]] = rup(np.add.reduceat(r, st, axis=0) + (2 * (cn + 1) * U * (1 + g1)) * np.add.reduceat(SaI * SbJ, st, axis=0),
                            f.DEPTH + int(cn.max()) + 6)
        s0 = s1
    Oc = np.moveaxis(Oc.reshape((KC, nout, Bsz)), 1, 2).reshape((KC,) + bsh + oshape)
    Or = np.moveaxis(Or, 0, 1).reshape(bsh + oshape)
    return TMK(Oc, Or)


def _mkplan(ai, bi, oi, ashp, bshp, ma, mb, sizes, dense):
    """the term list: the nonzero entries ea, eb (flat indices into a's and b's index axes), the terms as indices into
    those lists, sorted by output entry, and the output entries"""
    from collections import defaultdict
    shared = [ch for ch in ai if ch in bi]
    na = np.argwhere(ma); nbz = np.argwhere(mb)
    ea = np.flatnonzero(ma); eb = np.flatnonzero(mb)
    grp = defaultdict(list)
    for k, e in enumerate(nbz):
        grp[tuple(int(e[bi.index(ch)]) for ch in shared)].append((k, e))
    oshape = tuple(sizes[ch] for ch in oi)
    T = []
    for ka, e in enumerate(na):
        va = {ch: int(v) for ch, v in zip(ai, e)}
        for kb, g in grp.get(tuple(va[ch] for ch in shared), ()):
            v = dict(va); v.update({ch: int(x) for ch, x in zip(bi, g)})
            T.append((int(np.ravel_multi_index(tuple(v[ch] for ch in oi), oshape)) if oi else 0, ka, kb))
    if len(T) > SPARSE_FRACTION * dense or not T:
        return False
    T.sort()
    io = np.array([t[0] for t in T]); ia = np.array([t[1] for t in T]); ib = np.array([t[2] for t in T])
    uo, starts, cnt = np.unique(io, return_index=True, return_counts=True)
    nout = int(np.prod(oshape)) if oi else 1
    return ea, eb, ia, ib, starts, cnt, uo, nout, oshape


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
