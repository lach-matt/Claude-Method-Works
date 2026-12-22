"""WP-G1: the f port -- f_0, f_1, f_2, f_2^o, f_2^i of chapter 87 in outward-rounded interval arithmetic, per cell.

Text (chapters/87-ten-l5.md, md5 102eaeba528380ac7603eeddbef2c08b):
  87:5825-5826   f_0 := kap_0/c + (1/2)|T| ||C_(.0)|| (1/zb + 1/c),   f_1 := kap_0 + (1/2)|T| ||C_(.0)||,
                 f_2 := 2 Om (1 + 1/zb + 1/c)^(1/2)
  87:6394-6399   (lem:tl5-hfv-conv) A := 1/zb + 1/c; where c/zb^2 + 1/zb <= 2:
                 f_2^o := sqrt2 Om (A (1 + c A))^(1/2),  f_2^i := sqrt2 Om (1/A + c)^(1/2);
                 elsewhere f_2^o := f_2^i := f_2; and f_2^o, f_2^i <= f_2 everywhere (6398)
  87:9236-9244   (lem:tl5-hfj-conv) f_2^(o,j) <= f_2^o, f_2^(i,j) <= f_2^i, so f_2^o, f_2^i are upper ends of the j forms
                 the closing uses (9271).
Here zb is the chosen weight z-underbar of def:tl5-hf-current (87:3753), Om = Om-hat = e^W (87:2840), c = (1 - u^-2)/2 and
|T| = 2 sqrt(c) Om; kap_0 (87:4613/4616), ||C_(.0)|| (87:4544) are per-cell inputs.

Arithmetic: every quantity here is positive, so an interval is [lo, hi] with 0 <= lo <= hi; + and * of nonnegative
intervals and / by a positive one are exact interval operations, and each float operation (correctly rounded) is
followed by one nextafter step outward, so the result contains the real value whenever the arguments contain theirs.
Constants that are not binary64 (sqrt 2) are taken as [down(fl(sqrt 2)), up(fl(sqrt 2))].

The branch (87:6397-6399): per cell the test t := c/zb^2 + 1/zb is enclosed; t.hi <= 2 means every point of the cell is
in the branch region and f_2^o is the branch form; t.lo > 2 means none is, and f_2^o = f_2; otherwise (undecided) the
cell's upper end of f_2^o is f_2's (valid by 6398: f_2^o <= f_2 at every point).  On a decided branch cell the upper end
is min(branch.hi, f_2.hi) (both are upper ends there).  Lower ends are valid too (they are not used by an upper bound).

Monotonicity (WPP section 1.3): every f is nondecreasing in kap_0, |T|, ||C_(.0)|| and Om; f_0, f_1, f_2 are nonincreasing
in zb and c; f_2^i rises with c and zb, f_2^o is not monotone in c -- so the port does not rely on monotonicity: it
evaluates each expression in interval arithmetic, which encloses it for any argument intervals.

API: IV(lo, hi); fport(kap0, nT, C0, zb, c, Om) -> dict of IV f0, f1, f2, f2o, f2i, A, test and the int8 array 'branch'
(1 decided branch, 0 decided not, -1 undecided); text_check(path) -> list of failures (empty when the text is as cited).
stdlib + numpy."""
import hashlib
import numpy as np

INF = np.inf
TEXT_MD5 = '102eaeba528380ac7603eeddbef2c08b'
TEXT_LINES = {           # line -> substrings that must occur on it (the formulas this port implements)
    5825: ['𝔣₀ := ϰ₀/c + (1/2)|T| ‖𝒞_(·0)‖ (1/z̲ + 1/c)', '𝔣₁ := ϰ₀ +'],
    5826: ['(1/2)|T| ‖𝒞_(·0)‖ and 𝔣₂ := 2Ω̂ (1 + 1/z̲ + 1/c)^(1/2)'],
}


def dn(x):
    return np.nextafter(np.asarray(x, float), -INF)


def up(x):
    return np.nextafter(np.asarray(x, float), INF)


class IV:
    """a nonnegative interval array [lo, hi]"""
    __slots__ = ('lo', 'hi')

    def __init__(self, lo, hi=None):
        lo = np.asarray(lo, float)
        hi = lo if hi is None else np.asarray(hi, float)
        self.lo, self.hi = np.broadcast_arrays(lo, hi)
        self.lo = np.array(self.lo); self.hi = np.array(self.hi)

    @staticmethod
    def const(x):
        """an enclosure of the real number whose correctly rounded value is x (one step each way)"""
        return IV(dn(x), up(x))

    def _chk(self):
        if np.any(self.lo < 0) or np.any(self.hi < self.lo) or not np.all(np.isfinite(self.hi)):
            raise ValueError('IV: not a finite nonnegative interval')
        return self

    def __add__(self, o):
        o = o if isinstance(o, IV) else IV(o)
        return IV(np.maximum(dn(self.lo + o.lo), 0.0), up(self.hi + o.hi))

    __radd__ = __add__

    def __mul__(self, o):
        o = o if isinstance(o, IV) else IV(o)
        return IV(np.maximum(dn(self.lo * o.lo), 0.0), up(self.hi * o.hi))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, IV) else IV(o)
        if np.any(o.lo <= 0):
            raise ZeroDivisionError('IV: divisor not positive')
        return IV(np.maximum(dn(self.lo / o.hi), 0.0), up(self.hi / o.lo))

    def recip(self):
        return IV(1.0) / self

    def sqrt(self):
        return IV(np.maximum(dn(np.sqrt(self.lo)), 0.0), up(np.sqrt(self.hi)))

    def __getitem__(self, k):
        return IV(self.lo[k], self.hi[k])


SQ2 = IV.const(np.sqrt(2.0))
HALF = IV(0.5)
TWO = IV(2.0)


def fport(kap0, nT, C0, zb, c, Om):
    """the five rate factors on cells; arguments IV (or arrays, taken exact), all positive (C0 >= 0)"""
    a = [x if isinstance(x, IV) else IV(x) for x in (kap0, nT, C0, zb, c, Om)]
    for x in a:
        x._chk()
    kap0, nT, C0, zb, c, Om = a
    A = zb.recip() + c.recip()                                   # 1/zb + 1/c
    h = HALF * nT * C0                                           # (1/2)|T| ||C_(.0)||
    f0 = kap0 + h * A                                            # BREAK B: 1/c dropped
    f1 = kap0 + h                                                # 87:5825-5826
    f2 = TWO * Om * (IV(1.0) + A).sqrt()                         # 87:5826
    test = c / (zb * zb) + zb.recip()                            # c/zb^2 + 1/zb  (87:6397)
    yes = test.hi <= 2.0
    no = test.lo > 2.0
    br_o = SQ2 * Om * (A * (IV(1.0) + c * A)).sqrt()             # sqrt2 Om (A(1 + cA))^(1/2)
    br_i = SQ2 * Om * (A.recip() + c).sqrt()                     # sqrt2 Om (1/A + c)^(1/2)
    def pick(br):
        hi = np.where(yes, np.minimum(br.hi, f2.hi), f2.hi)
        lo = np.where(yes, br.lo, np.where(no, f2.lo, np.minimum(br.lo, f2.lo)))
        return IV(np.minimum(lo, hi), hi)
    f2o, f2i = pick(br_o), pick(br_i)
    branch = np.where(yes, 1, np.where(no, 0, -1)).astype(np.int8)
    out = dict(f0=f0, f1=f1, f2=f2, f2o=f2o, f2i=f2i, A=A, test=test, branch=branch)
    # built-in checks: finite, ordered, and f_2^o, f_2^i <= f_2 at the upper ends (6398)
    for k in ('f0', 'f1', 'f2', 'f2o', 'f2i'):
        out[k]._chk()
    assert np.all(f2o.hi <= f2.hi) and np.all(f2i.hi <= f2.hi), 'f_2^o or f_2^i above f_2'
    return out


def fpoint(kap0, nT, C0, zb, c, Om):
    """the same formulas in plain floats at points (for the enclosure test; not a bound)"""
    A = 1 / zb + 1 / c
    h = 0.5 * nT * C0
    f0 = kap0 / c + h * A; f1 = kap0 + h; f2 = 2 * Om * np.sqrt(1 + A)
    m = (c / zb ** 2 + 1 / zb) <= 2
    f2o = np.where(m, np.sqrt(2) * Om * np.sqrt(A * (1 + c * A)), f2)
    f2i = np.where(m, np.sqrt(2) * Om * np.sqrt(1 / A + c), f2)
    return dict(f0=f0, f1=f1, f2=f2, f2o=f2o, f2i=f2i)


def text_check(path):
    """failures (empty list = the text is as cited): md5, the f lines 5825-5826 and the branch lines 6394-6399"""
    fails = []
    raw = open(path, 'rb').read()
    md5 = hashlib.md5(raw).hexdigest()
    if md5 != TEXT_MD5:
        fails.append('chapter md5 %s, not %s (re-check the cited lines)' % (md5, TEXT_MD5))
    L = raw.decode('utf-8').split('\n')
    for ln, subs in TEXT_LINES.items():
        for s in subs:
            if s not in L[ln - 1]:
                fails.append('87:%d does not contain %r' % (ln, s))
    blk = '\n'.join(L[6393:6400])                                # 87:6394-6400
    for s in ('c/z̲² + 1/z̲ ≤ 2', '√2 Ω̂ (A (1 + cA))^(1/2)', '√2 Ω̂ (1/A + c)^(1/2)', '𝔣₂^o := 𝔣₂^i := 𝔣₂', '𝔣₂^o ≤ 𝔣₂ and 𝔣₂^i ≤ 𝔣₂ everywhere'):
        if s not in blk:
            fails.append('87:6394-6400 does not contain %r' % s)
    blk2 = '\n'.join(L[9235:9244])                               # 87:9236-9244
    for s in ('𝔣₂^(o,j) ≤ 𝔣₂^o', '𝔣₂^(i,j) ≤ 𝔣₂^i'):
        if s not in blk2:
            fails.append('87:9236-9244 does not contain %r' % s)
    return fails


# ------------------------------------------------------------------------------------------- the j forms (9236-9244)
def _imax(a, b):
    return IV(np.maximum(a.lo, b.lo), np.maximum(a.hi, b.hi))


def fjport(Om, c, zb, z, n, f2o, f2i):
    """lem:tl5-hfj-conv (87:9236-9244) on cells: k_o := max(1/c, n/zb), k_i := max(1, (1 - n)/z),
    f^o := sqrt2 Om k_o (1/k_o + c/k_i)^(1/2), f^i := sqrt2 Om k_i (1/k_o + c/k_i)^(1/2); where f^o <= f_2^o and
    f^i <= f_2^i, f_2^(o,j) := f^o, f_2^(i,j) := f^i, elsewhere f_2^(o,j) := f_2^o, f_2^(i,j) := f_2^i.
    n is the enclosure of a continuous function on D-bar with values in [0, 1] (a constant, or clip(zb/c, 0, 1));
    f2o, f2i are fport's (upper ends of lem:tl5-hfv-conv's forms).  Per cell: the domination is decided true when
    fo.hi <= f2o.lo and fi.hi <= f2i.lo (then the cell's upper ends are min(fo.hi, f2o.hi), min(fi.hi, f2i.hi)); otherwise
    f_2^(o,j) <= f_2^o at every point (9244), so f2o.hi, f2i.hi are the upper ends.  Lower ends: min of both."""
    Om, c, zb, z = [x if isinstance(x, IV) else IV(x) for x in (Om, c, zb, z)]
    one = IV(1.0)
    if isinstance(n, str):
        # n = min(zb/c, 1), continuous on D-bar with values in [0, 1] (the evaluator's rule G0V_NW, measured: the j-forms it
        # gives equal the dump's f2o, f2i at every node).  Where zb/c <= 1 on the whole cell, n/zb = 1/c exactly, so
        # k_o = 1/c (no interval overestimate) and 1 - n = 1 - zb/c; where zb/c >= 1 on the cell, n = 1, k_o =
        # max(1/c, 1/zb), k_i = max(1, 0) = 1; where zb/c straddles 1, the general form with n in [lo(zb/c), 1].
        assert n == 'zb/c', n
        r = zb / c
        below = r.hi <= 1.0; above = r.lo >= 1.0
        nn = IV(np.minimum(r.lo, 1.0), np.minimum(r.hi, 1.0))
        m1 = IV(np.maximum(dn(1.0 - nn.hi), 0.0), np.maximum(up(1.0 - nn.lo), 0.0))
        kg = _imax(c.recip(), nn / zb)
        kc = c.recip()
        ko = IV(np.where(below, kc.lo, kg.lo), np.where(below, kc.hi, kg.hi))
        ki = _imax(one, m1 / z)
        ki = IV(np.where(above, 1.0, ki.lo), np.where(above, 1.0, ki.hi))
        n = nn
    else:
        n = n if isinstance(n, IV) else IV(n)
        if np.any(n.hi > 1) or np.any(n.lo < 0):
            raise ValueError('n must take values in [0, 1]')
        m1 = IV(np.maximum(dn(1.0 - n.hi), 0.0), up(1.0 - n.lo))      # 1 - n
        ko = _imax(c.recip(), n / zb)
        ki = _imax(one, m1 / z)
    s = (ko.recip() + c / ki).sqrt()
    fo = SQ2 * Om * ko * s
    fi = SQ2 * Om * ki * s
    dom = (fo.hi <= f2o.lo) & (fi.hi <= f2i.lo)
    jo = IV(np.minimum(fo.lo, f2o.lo), np.where(dom, np.minimum(fo.hi, f2o.hi), f2o.hi))
    ji = IV(np.minimum(fi.lo, f2i.lo), np.where(dom, np.minimum(fi.hi, f2i.hi), f2i.hi))
    jo._chk(); ji._chk()
    assert np.all(jo.hi <= f2o.hi) and np.all(ji.hi <= f2i.hi)
    return dict(f2oj=jo, f2ij=ji, fo=fo, fi=fi, dominated=dom)


def fjpoint(Om, c, zb, z, n, f2o, f2i):
    ko = np.maximum(1 / c, n / zb); ki = np.maximum(1.0, (1 - n) / z); s = np.sqrt(1 / ko + c / ki)
    fo = np.sqrt(2) * Om * ko * s; fi = np.sqrt(2) * Om * ki * s
    d = (fo <= f2o) & (fi <= f2i)
    return np.where(d, fo, f2o), np.where(d, fi, f2i)
