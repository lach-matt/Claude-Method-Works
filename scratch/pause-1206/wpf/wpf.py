"""WPF (work package F of SCOPE-R): the first-order constants, the recovery and W at N = 4 in their round-27 (index
Lambda / aleph) forms, as outward enclosures in interval arithmetic (slabg.IV: every binary64 operation followed by one
step outward).  Every letter and coupling enters as an argument, supplied by a provider (provider.py's interface, see
wprov.py); this module never sees where an argument came from.  Each function is a transcription of the CURRENT chapter
(chapters/87-ten-l5.md, md5 134adfed), cited as 87:line.

Arguments are IV (or floats, made exact intervals); every formula below is a composition of +, *, /, sqrt, max, min with
nonnegative inputs and is nondecreasing in each of its letters and couplings except where a denominator (1 - x) is
formed, which is nondecreasing in x as well; so upper ends compose (selftest() checks the monotonicity numerically).

Symbols (text -> argument):
  mu, nu (nu')                       the weights mu and nu' in (0, 1]
  L1, L2                             Lambda_1, Lambda_2 (letters)
  A[i][jj]                           an upper bound of max_(|C| = i) sum_(|J| = jj) ||A_CJ||  (the numbers A^Xi_(i jj) of
                                     lem:tl5-hfxi-couplings, 87:11899-11901); i = 0 .. N - 1, jj = 0 .. i
  aC[i]                              an upper bound of max_(|C| = i) a_C^aleph (87:11886-11888); aC[0] = 0 (a_empty := 0)
  M                                  M^aleph (87:11884-11886), with a_C^aleph <= |C| M^aleph (87:11897)
  Krec, ksharp, Krr                  K_rec (87:4219), k_sharp = k_sharp(h) (87:6627), K_rec^r (87:8479, 8486-8487)
  zp                                 frak z' = (frak z1'^2 + frak z2'^2)^1/2 (87:6865-6866)
  zmax                               sqrt7 (3 max_Z |DZ| + 2 max_Z |D^2 Z|) (87:5645, 6661)
  rsh, r0                            r_sharp (87:6627), r_0 (87:5645)
  s1                                 s_1 (index Theta onward, 87:9827-9830) or s_1^v
  xpsi, xpsiq, xPi                   x^psi, x^psi_q (87:9510), x^Pi = x^psi + s1 (1 - x^psi) (87:10830)
"""
import math
import numpy as np
from slabg import IV, rup, rdn

# ------------------------------------------------------------------------------------------------ constants
def cst(v):
    """an enclosure of the real number v given as a float that is correctly rounded (or exact)"""
    return IV(rdn(float(v)), rup(float(v)))


def csqrt(a):
    """sqrt(a) for an exact float a: math.sqrt is correctly rounded, so one step each way encloses it"""
    s = math.sqrt(a)
    return IV(rdn(s), rup(s))


def frac(p, q):
    """p/q (integers): the binary64 quotient is correctly rounded, one step each way encloses"""
    v = p / q
    return IV(rdn(v), rup(v))


SQ2, SQ3, SQ7 = csqrt(2.0), csqrt(3.0), csqrt(7.0)
SIX5, EIGHT3, FOUR3 = frac(6, 5), frac(8, 3), frac(4, 3)
ONE = IV(1.0, 1.0)


def I(x):
    return IV.of(x) if isinstance(x, IV) else IV(np.asarray(x, float), np.asarray(x, float))


def ipow(x, e):
    """x^e for an interval x >= 0 and a real exponent e = p/2 (p integer >= 0), through sqrt and products"""
    x = I(x)
    p = int(round(2 * e)); assert abs(2 * e - p) < 1e-12 and p >= 0
    out = ONE
    for _ in range(p // 2):
        out = out * x
    if p % 2:
        out = out * x.sqrt()
    return out


def one_minus_inv(x):
    """(1 - x)^-1 for 0 <= x < 1 (nondecreasing in x)"""
    x = I(x)
    d = IV(rdn(1.0 - x.hi), rup(1.0 - x.lo))
    return ONE / d


def imax(*a):
    out = I(a[0])
    for b in a[1:]:
        out = out.max(I(b))
    return out


def imin(*a):
    out = I(a[0])
    for b in a[1:]:
        out = out.min(I(b))
    return out


# ------------------------------------------------------------------------------------------------ F3
def varpi1(mu, L1, L2):
    """varpi_1 := 6 (2 mu^1/2 Lambda_1)^2 + 36 (4 mu^1/2 Lambda_1 + 2 mu Lambda_2)^2            (87:5794)"""
    sm = I(mu).sqrt(); L1 = I(L1); L2 = I(L2)
    return 6.0 * (2.0 * sm * L1).sq() + 36.0 * (4.0 * sm * L1 + 2.0 * I(mu) * L2).sq()


def varpip(mu, L1, L2):
    """rho_1' := 2 mu Lambda_1, rho_2' := 4 mu Lambda_1 + 2 mu^3/2 Lambda_2, varpi' := 6 rho_1'^2 + 36 rho_2'^2   (87:6523)"""
    mu = I(mu); L1 = I(L1); L2 = I(L2)
    r1 = 2.0 * mu * L1
    r2 = 4.0 * mu * L1 + 2.0 * ipow(mu, 1.5) * L2
    return 6.0 * r1.sq() + 36.0 * r2.sq()


# ------------------------------------------------------------------------------------------------ F4
def alpha(j, nu, A):
    """alpha_A^(j,nu) := sqrt2 max_(|C| <= j) sum_J nu^((|C|+1-|J|)/2) ||A_CJ||                      (87:5644)
    with the max over C of each sum over |J| = jj bounded by A[i][jj] (lem:tl5-hfxi-couplings)"""
    best = None
    for i in range(j + 1):
        s = IV(0.0, 0.0)
        for jj in range(i + 1):
            s = s + ipow(nu, (i + 1 - jj) / 2) * I(A[i][jj])
        best = s if best is None else best.max(s)
    return SQ2 * best


def alpha_aleph(j, nu, aC, A):
    """alpha_A^(j,nu',aleph) := sqrt2 max_(|C| <= j) (nu'^1/2 a_C^aleph + sum_(|J| < |C|) nu'^((|C|+1-|J|)/2) ||A_CJ||)
                                                                                                  (eq:tl5-hfaleph-alpha 87:11891)
    a_empty^aleph := 0 (87:11888), so the term with |C| = 0 is 0."""
    best = IV(0.0, 0.0)
    for i in range(1, j + 1):
        s = ipow(nu, 0.5) * I(aC[i])
        for jj in range(i):
            s = s + ipow(nu, (i + 1 - jj) / 2) * I(A[i][jj])
        best = best.max(s)
    return SQ2 * best


def alpha_aleph_M(j, nu, M, A):
    """the bound of lem:tl5-hfaleph-level (a) with a_C^aleph <= |C| M^aleph:
       sqrt2 max_(i <= j) (nu'^1/2 i M^aleph + sum_(j' < i) nu'^((i+1-j')/2) A^Xi_(ij'))         (87:11901)"""
    return alpha_aleph(j, nu, [IV(0.0, 0.0)] + [float(i) * I(M) for i in range(1, j + 1)], A)


def alpha_lt(L, mu, A):
    """alpha_A^(<) := sqrt2 max_C sum_(|K| < |C|) mu^((|C|+1-|K|)/2) ||A_CK||, rows of lengths <= L   (87:11912 lead-in)"""
    best = IV(0.0, 0.0)
    for i in range(1, L + 1):
        s = IV(0.0, 0.0)
        for jj in range(i):
            s = s + ipow(mu, (i + 1 - jj) / 2) * I(A[i][jj])
        best = best.max(s)
    return SQ2 * best


def family_aleph(mu, M, L, mprime, r, A, alpha_jmu_aleph=None):
    """||F|| <= mu^1/2 M^aleph (L m')^1/2 + (r/2)^1/2 alpha_A^(<)                       (eq:tl5-hfaleph-family 87:11912)
    and ||F|| <= (r/2)^1/2 alpha_A^(j,mu,aleph) if the rows have lengths at most j (87:11916); the smaller is returned.
    (L, r, m') = (|B| + 2, 43, 12 + |B|) for a_A(B); (b + 2, 43n, 12 + b min(n, 7)) for W; (j, n, j min(n, 7)) for V."""
    a = ipow(mu, 0.5) * I(M) * csqrt(float(L * mprime)) + csqrt(r / 2.0) * alpha_lt(L, mu, A)
    if alpha_jmu_aleph is not None:
        a = a.min(csqrt(r / 2.0) * I(alpha_jmu_aleph))
    return a


# ------------------------------------------------------------------------------------------------ F5
def ksharp(h):
    """k_sharp(h) := (1 + (2 + sqrt2 h)^2/(1 - h)^2)^1/2                                           (87:6627)"""
    h = I(h)
    return (ONE + ((2.0 + SQ2 * h) * one_minus_inv(h)).sq()).sqrt()


def ktr2(h):
    """k_tr^2 := (1 + h/sqrt2)/(1 - h)^2                                                            (87:8473)"""
    h = I(h)
    return (ONE + h / SQ2) * one_minus_inv(h).sq()


def Krec_r(h, nT, lamM):
    """K_rec^r^2 = ((ks^2 - 3 kt^2)|T|^-2 + (ks^2 - kt^2) lam^-1)/2 + (((ks^2 - 3kt^2)|T|^-2 - (ks^2 - kt^2) lam^-1)^2/4
       + 3 kt^4 |T|^-2 lam^-1)^1/2                                                                 (87:8486-8487)
    Enclosed through its definition K_rec^r = inf_u K_sharp^u (87:8479): the closed form is not monotone in each argument, so the
    interval evaluation is done on the expression directly (correct as an enclosure for any argument intervals)."""
    ks2 = ksharp(h).sq(); kt2 = ktr2(h)
    a = (ks2 + (-3.0) * kt2) / I(nT).sq()        # may be negative: IV handles signs in + and *
    b = (ks2 + (-1.0) * kt2) / I(lamM)
    s = (a + (-1.0) * b).sq() * 0.25 + 3.0 * kt2.sq() / (I(nT).sq() * I(lamM))
    return ((a + b) * 0.5 + s.sqrt()).sqrt()


def k1_s(nu, Krec, zmax, r0, alph):
    """k_1^(j,mu) := (6/5)((sqrt3 + 8/3) K_rec (1 + mu^1/2 sqrt7(3 max|DZ| + 2 max|D^2Z|)) + mu^1/2 r_0 + (4/3) alpha)
                                                                                                    (87:5645-5646)
    zmax = sqrt7 (3 max_Z |DZ| + 2 max_Z |D^2 Z|)"""
    sn = ipow(nu, 0.5)
    return SIX5 * ((SQ3 + EIGHT3) * I(Krec) * (ONE + sn * I(zmax)) + sn * I(r0) + FOUR3 * I(alph))


def k1_z(nu, ks, Krec, zmax, rsh, s1, alph):
    """k_1^(j,nu',z) := k_sharp K_rec (1 + nu'^1/2 sqrt7 (3 max|DZ| + 2 max|D^2Z|)) + (1 - s1^v)^-1 (nu'^1/2 r_sharp + alpha)
                                                                                                    (87:6661)"""
    sn = ipow(nu, 0.5)
    return I(ks) * I(Krec) * (ONE + sn * I(zmax)) + one_minus_inv(s1) * (sn * I(rsh) + I(alph))


def k1_p(nu, ks, Krec, zp, rsh, s1, alph):
    """k_1^(j,nu',p) := k_sharp K_rec (1 + nu'^1/2 z') + (1 - s1^v)^-1 (nu'^1/2 r_sharp + alpha)  (87:6865); k_1^D := k_sharp K_rec"""
    sn = ipow(nu, 0.5)
    return I(ks) * I(Krec) * (ONE + sn * I(zp)) + one_minus_inv(s1) * (sn * I(rsh) + I(alph))


def k1_r(nu, Krr, zp, rsh, s1, alph):
    """k_1^(j,nu',r) := K_rec^r (1 + nu'^1/2 z') + (1 - s1^v)^-1 (nu'^1/2 r_sharp + alpha);  k_1^(D,r) := K_rec^r   (87:8544-8545)"""
    sn = ipow(nu, 0.5)
    return I(Krr) * (ONE + sn * I(zp)) + one_minus_inv(s1) * (sn * I(rsh) + I(alph))


def f012(kap0, nT, C0, zlb, c, Om):
    """f_0 := kap0/c + (1/2)|T| ||C_(.0)|| (1/z + 1/c), f_1 := kap0 + (1/2)|T| ||C_(.0)||, f_2 := 2 Om (1 + 1/z + 1/c)^1/2
    (87:5825-5826; kap0 87:4616); the bootstrap's a_o, a_i of 87:4617-4618 become a_(o,s) := f_0 C_P + f_2 g_(J,s) K,
    a_(i,s) := f_1 C_P + f_2 g_(J,s) K from def:tl5-hfs-constants on (87:5832), then a_oi_aleph's form"""
    kap0, nT, C0, zlb, c, Om = map(I, (kap0, nT, C0, zlb, c, Om))
    t = 0.5 * nT * C0
    f0 = kap0 / c + t * (ONE / zlb + ONE / c)
    f1 = kap0 + t
    f2 = 2.0 * Om * (ONE + ONE / zlb + ONE / c).sqrt()
    return f0, f1, f2


def a_oi(f0, f1, f2, CP, gJ, K):
    """the form of def:tl5-hfs-constants: a_(o,s) := f_0 C_P + f_2 g_(J,s) K,  a_(i,s) := f_1 C_P + f_2 g_(J,s) K
    (87:5832, g_(J,s) 87:5829)"""
    t = I(f2) * I(gJ) * I(K)
    return I(f0) * I(CP) + t, I(f1) * I(CP) + t


def f2_conv(Om, zlb, c):
    """f_2 := 2 Om (1 + 1/z + 1/c)^1/2 (87:5826); where c/z^2 + 1/z <= 2: f_2^o := sqrt2 Om (A (1 + cA))^1/2,
    f_2^i := sqrt2 Om (1/A + c)^1/2, A := 1/z + 1/c, and f_2^o := f_2^i := f_2 elsewhere (lem:tl5-hfv-conv 87:6394-6399).
    Where the test c/z^2 + 1/z <= 2 is not decided by the intervals, f_2 is taken (f_2^o, f_2^i <= f_2, 87:6399).
    Returns (f2, f2o, f2i)."""
    Om, zlb, c = I(Om), I(zlb), I(c)
    A = ONE / zlb + ONE / c
    f2 = 2.0 * Om * (ONE + A).sqrt()
    fo = SQ2 * Om * (A * (ONE + c * A)).sqrt()
    fi = SQ2 * Om * (ONE / A + c).sqrt()
    test = c / zlb.sq() + ONE / zlb
    sure = np.asarray(test.hi <= 2.0)
    pick = lambda a, b: IV(np.where(sure, a.lo, b.lo), np.where(sure, a.hi, b.hi))
    return f2, pick(fo, f2), pick(fi, f2)


def a_oi_aleph(f0, f1, f2o, f2i, CP, Kal):
    """G6 in the form the closing of thm:tl5-hfaleph4 uses (N = 4):
       a_o := f_0 C_P^v + f_2^(o,j) K^aleph,   a_i := f_1 C_P^v + f_2^(i,j) K^aleph,
    from a_(o,s) of 87:5832 with C_P^v for C_P^natural and f_2^o, f_2^i for f_2 (def:tl5-hfv-constants 87:6432-6434),
    K^D for g_(J,s) K (87:7409-7410), f_2^(o,j), f_2^(i,j) of lem:tl5-hfj-conv for f_2^o, f_2^i (87:9271), and K^aleph for
    K^D (def:tl5-hfaleph-constants 87:11966).  C_P^v is the entry (with its factor in front); K^aleph is WP-G's (P4)."""
    t = I(CP)
    return I(f0) * t + I(f2o) * I(Kal), I(f1) * t + I(f2i) * I(Kal)


# ------------------------------------------------------------------------------------------------ F6
def ell_Theta(n, mu, Krr, zp, rsh, s1, aAW, xpsi, k1r):
    """l_D^Theta(W) := k_1^(D,r) (1 + (43n)^1/2 x^psi/(1 - x^psi)),
       l_J^Theta(W) := mu^1/2 (k_1^(D,r) z' + (1 - s1)^-1 r_sharp) + (1 - s1)^-1 a_A(W)
                       + (43n)^1/2 x^psi (k_1^r - k_1^(D,r) + 2)/(1 - x^psi)                         (87:10890-10892)
    n may be replaced by the ratio of lem:tl5-hfr-fam (43^1/2 k_Gam^u/K_sharp^u in place of (43n)^1/2): pass sq43n."""
    sq = csqrt(43.0 * n) if not isinstance(n, IV) else n
    ix = one_minus_inv(xpsi); i1 = one_minus_inv(s1)
    K = I(Krr); xp = I(xpsi)
    lD = K * (ONE + sq * xp * ix)
    lJ = ipow(mu, 0.5) * (K * I(zp) + i1 * I(rsh)) + i1 * I(aAW) + sq * xp * (I(k1r) + (-1.0) * K + 2.0) * ix
    return lD, lJ


def ell_Pi(n, mu, Krr, zp, rsh, s1, aAW, xpsi, k1r, kX, dgam, dg1):
    """l_D^Pi(W) := d_gam^1 (43n)^1/2 x^Pi k_1^(D,r)/(1 - x^psi),
       l_J^Pi(W) := mu^1/2 (k_X z' + |d_gam| r_sharp) + d_gam^1 a_A(W) + d_gam^1 (43n)^1/2 (x^Pi (k_1^r - k_1^(D,r)) + 2 x^psi)/(1 - x^psi),
       x^Pi := x^psi + s1 (1 - x^psi)                                                                 (87:10830-10835)"""
    sq = csqrt(43.0 * n) if not isinstance(n, IV) else n
    ix = one_minus_inv(xpsi); xp = I(xpsi); K = I(Krr)
    xPi = xp + I(s1) * IV(rdn(1.0 - xp.hi), rup(1.0 - xp.lo))
    lD = I(dg1) * sq * xPi * K * ix
    lJ = ipow(mu, 0.5) * (I(kX) * I(zp) + I(dgam) * I(rsh)) + I(dg1) * I(aAW) \
        + I(dg1) * sq * (xPi * (I(k1r) + (-1.0) * K) + 2.0 * xp) * ix
    return lD, lJ


def ell_Omega(n, mu, kD, zp, rsh, s1, aAV, xpsi, k1jp, kX=None, dgam=None, dg1=None):
    """l_D^Omega(V) := k_1^D (1 + n^1/2 x^psi/(1 - x^psi)),
       l_J^Omega(V) := mu^1/2 (k_1^D z' + (1 - s1)^-1 r_sharp) + (1 - s1)^-1 a_A(V) + n^1/2 x^psi (k_1^(j,mu,p) - k_1^D + 2)/(1 - x^psi),
       l_D^(Omega,d)(V) := d_gam^1 n^1/2 x^Pi k_1^D/(1 - x^psi),
       l_J^(Omega,d)(V) := mu^1/2 (k_X z' + |d_gam| r_sharp) + d_gam^1 a_A(V) + d_gam^1 n^1/2 (x^Pi (k_1^(j,mu,p) - k_1^D) + 2 x^psi)/(1 - x^psi)
                                                                                                 (eq:tl5-hfomega-fam 87:11227-11233)"""
    sq = csqrt(float(n)); ix = one_minus_inv(xpsi); i1 = one_minus_inv(s1); xp = I(xpsi); K = I(kD)
    lD = K * (ONE + sq * xp * ix)
    lJ = ipow(mu, 0.5) * (K * I(zp) + i1 * I(rsh)) + i1 * I(aAV) + sq * xp * (I(k1jp) + (-1.0) * K + 2.0) * ix
    if kX is None:
        return lD, lJ, None, None
    xPi = xp + I(s1) * IV(rdn(1.0 - xp.hi), rup(1.0 - xp.lo))
    lDd = I(dg1) * sq * xPi * K * ix
    lJd = ipow(mu, 0.5) * (I(kX) * I(zp) + I(dgam) * I(rsh)) + I(dg1) * I(aAV) + I(dg1) * sq * (xPi * (I(k1jp) + (-1.0) * K) + 2.0 * xp) * ix
    return lD, lJ, lDd, lJd


# ------------------------------------------------------------------------------------------------ F7
def c1_bracket(mu, iR3, u1, Ddg, lgam, k2p, k2j, varpi, dgam, kdir, lD, lJ, lDd, lJd):
    """the integrand of eq:tl5-hfpi-c1 (87:10882-10884) without C_(E,0)^2 w_0^6 v_0^6:
       R^-3 ((u1^a + 6 l_gam)(mu^1/2 k2'^1/2 + varpi'^1/2 (k2^j)^1/2)^2 + u1^-1 min(b_o, b_Pi)),  u1^a := u1 + 6|D d_gam|,
       b_o := |d_gam|^2 (l_D k2'^1/2 + l_J' (k2^j)^1/2)^2,  l_J' := l_J + (2 varpi')^1/2,
       b_Pi := (k_dir^1/2 + l_D^d k2'^1/2 + l_J^(d') (k2^j)^1/2)^2,  l_J^(d') := l_J^d + |d_gam| (2 varpi')^1/2   (87:10874-10878)
    k_dir is k_dir^Lambda from index Lambda on (eq:tl5-hflambda-kdir, def:tl5-hflambda-constants 87:11651-11653).
    Returns (bracket, b_o, b_Pi)."""
    s2p = I(k2p).sqrt(); s2j = I(k2j).sqrt(); w2 = (2.0 * I(varpi)).sqrt()
    lJp = I(lJ) + w2
    lJdp = I(lJd) + I(dgam) * w2
    bo = I(dgam).sq() * (I(lD) * s2p + lJp * s2j).sq()
    bP = (I(kdir).sqrt() + I(lDd) * s2p + lJdp * s2j).sq()
    u1a = I(u1) + 6.0 * I(Ddg)
    lead = (u1a + 6.0 * I(lgam)) * (ipow(mu, 0.5) * s2p + I(varpi).sqrt() * s2j).sq()
    br = I(iR3) * (lead + bo.min(bP) / I(u1))
    return br, bo, bP


# ------------------------------------------------------------------------------------------------ F8, F9
def krec_r(C1u, z1u, z2u, C1r, CSh, rsh, s1, mu):
    """k_rec^r := C_1^u + z1^u mu^1/2 C_1^r + z2^u mu C_S^h + (1 - s1^v)^-1 mu r_sharp C_S^h   (eq:tl5-hfr-krec 87:8683)
    in its forms with index Theta on (s1 for s1^v, 87:9827-9830), Pi (C_1^(u,Pi), C_1^Pi, 87:10969-10975), Omega
    (C_S^(h,Omega), 87:11355-11358), Lambda (k_dir^Lambda in the C_1 family, 87:11651-11654), aleph (alpha^aleph in k_1, 87:11961-11966)"""
    mu = I(mu)
    return I(C1u) + I(z1u) * ipow(mu, 0.5) * I(C1r) + I(z2u) * mu * I(CSh) + one_minus_inv(s1) * mu * I(rsh) * I(CSh)


def entry(CP0, C1, krec, xq):
    """C_P^v's entry: (1 - x^psi_q)^-1 max(C_P^0, C_1, k_rec)  (lem:tl5-hfv-rec 87:6415 with the factor of
    def:tl5-hfpsi-constants 87:9566-9568, C_P^0 := max(g_1 C_S^h, C_S^f) 87:7968 in its form with index Omega 87:11356-11357)"""
    return one_minus_inv(xq) * imax(CP0, C1, krec)


def CP0(g1, CSh, CSf):
    """C_P^0 := max(g_1 C_S^h, C_S^f)  (87:7968)"""
    return imax(I(g1) * I(CSh), CSf)
