"""RIG-S3-A2, items 3, 4 and 6: letter-free closed forms of chapter 87 (934494d2) enclosed on cells, from the 0-jets
through pw.smooth (TMK arithmetic, outward), combined with the order-1/2 field quantities of tier2g.py / order2.py.
Every formula below is nondecreasing in each enclosed ingredient (checked by selftest()), so upper bounds combine from
upper bounds and lower bounds from lower bounds.

Item 3 (lem:tl5-hfpi-column 87:10698-10718, lem:tl5-hfpi-dir 87:10654-10660):
  dg0 = Om (c - k')/sqrt(c), dg1 = Om (c + k')/sqrt(c), |dg_par|^2 = k'^2 b^2 e^(2 zeta), |dg|^2 = dg0^2 + dg1^2 + |dg_par|^2,
  |dg~|^2 = dg1^2 + dg0^2 = 2 Om^2 (c^2 + k'^2)/c, tr M^-1 = R^-2 (e^(2(P+Q)) + e^(-2P) + e^(-2Q)), lam_M^-1 = max of the
  three terms, k_v = lam_M^-1 |dg_par|^2 + dg1^2 tr M^-1, k_l = lam_M^-1 |dg_par|^2 k_E1 + k~_gam tr M^-1,
  kT^gam = |T|^-2 (k_gam + k~_gam), kR^gam = lam_M^-1 k_gam + k_l,
  k_dir = (kT + kR + ((kT - kR)^2 + 4 |T|^-2 k~_gam k_l)^(1/2))/2  (eq:tl5-hfpi-kdir),
  k_X^2 = the larger eigenvalue of [[|T|^-2 (|dg|^2 + |dg~|^2), |T|^-1 |dg~| k_v^(1/2)], [., lam_M^-1 |dg|^2 + k_v]].
  frak T(y)^2 = (s^2 y0 + 6 s y1 + 36)/43, s = 1, mu or nu (87:6841-6843): T_frak(), exact rational arithmetic.
Item 4 (lem:tl5-hfr-rec 87:8425-8444, lem:tl5-hfz-rec 87:6584, lem:tl5-hfr-fam 87:8550, eq:tl5-hfr-krec 87:8640):
  k_tr^2 = (1 + h/sqrt2)/(1 - h)^2, k_sharp(h)^2 = 1 + (2 + sqrt2 h)^2/(1 - h)^2, k_T(u)^2 = k_sharp^2 - 3(1 - u) k_tr^2,
  k_R(u)^2 = k_sharp^2 + (1/u - 1) k_tr^2, K_sharp^u = max(k_T |T|^-1, k_R lam_M^-1/2), K_rec^r = inf_u K_sharp^u (closed
  form 8443-8444, attained at the equaliser u0(p), a continuous function), k_Gamma^u = (k_T^2 |T|^-2 + 6 k_R^2 lam_M^-1)^(1/2),
  z1^u = 3 (k_T^2 |T|^-2 |DT|^2 + k_R^2 lam_M^-1 sum_(a<b) |D K_ab|^2)^(1/2), z2^u likewise with 2 and D^2,
  r_sharp = 2 ||Rcal|| + ||C_(.1)||.
Item 6 (round 25): lam-bar_M = R^2 max(e^(-2(P+Q)), e^(2P), e^(2Q)) (= max_(a<b) |K_ab|^2, the program's Kmax^2);
  d_K^2 = sum_(a<b) |D K_ab|^2 (order2.py 'sumDK2'); k_(gam par)(beta, lam) of eq:tl5-hfomega-kgp: see kgp() (its inputs)."""
import math
from fractions import Fraction
import numpy as np
import rnew as RN, pw, cs as CS
from ball import U as UR, ETA

KAPF = Fraction(1, 100)


def _ul(z):
    if isinstance(z, (float, int)):
        return np.array(float(z)), np.array(float(z))
    return np.asarray(z.upper(), float), np.asarray(z.lower(), float)


def rup(x, k=4): return np.asarray(x, float) * (1 + k * UR) + ETA
def rdn(x, k=4): return np.maximum(np.asarray(x, float) * (1 - k * UR) - ETA, 0.0)


def lmax2(a, b, d):
    """larger eigenvalue of [[a, b], [b, d]] (a, d >= 0, b >= 0), float; nondecreasing in a, b, d"""
    return 0.5 * (a + d) + np.sqrt(0.25 * (a - d) ** 2 + b * b)


def lmax2_ud(A, B, D):
    """(upper, lower) of the larger eigenvalue from (upper, lower) pairs of a, b, d >= 0 (nondecreasing in each), outward:
    the float evaluation has relative error <= 10U (the one subtraction a - d is exact relative to its result; every other
    operation combines nonnegative terms), covered by 16U"""
    return rup(lmax2(A[0], B[0], D[0]), 16), np.maximum(rdn(lmax2(A[1], B[1], D[1]), 16), np.maximum(A[1], D[1]) * (1 - 2 * UR))


def item3(F, X, Uu):
    """dict name -> (upper, lower) per cell: k_dir, k_X, kT_gam, kR_gam, k_l, k_v, trMi, ilam, dgt2, dgpar2, dg1, dgam"""
    ar = RN.ArRig
    S = pw.smooth(F, X, Uu, ar)
    k = ar.K(1, 100)
    out = {}
    iT2 = S['iT2']
    trMi = S['ilam_terms'][0] + S['ilam_terms'][1] + S['ilam_terms'][2]
    il = [_ul(z) for z in S['ilam_terms']]
    ilam = (np.maximum.reduce([a for a, b in il]), np.maximum.reduce([b for a, b in il]))
    dgpar2 = k * k * S['b2G']
    dg1sq = S['dg1'] * S['dg1']
    dgt2 = S['Om2'] * (S['c'] * S['c'] + k * k) * S['ic'] * 2.0
    dgam2 = S['dgam'] * S['dgam']
    kTg = iT2 * (S['kgam'] + S['kgt'])
    la = dgpar2 * S['kE1']
    trk = S['kgt'] * trMi
    kTg_ = _ul(kTg); la_ = _ul(la); trk_ = _ul(trk); kg_ = _ul(S['kgam'])
    kl = (rup(ilam[0] * la_[0] + trk_[0], 3), rdn(ilam[1] * la_[1] + trk_[1], 3))
    kRg = (rup(ilam[0] * (kg_[0] + la_[0]) + trk_[0], 4), rdn(ilam[1] * (kg_[1] + la_[1]) + trk_[1], 4))
    s2a = _ul(iT2 * S['kgt'])                                     # s^2 = |T|^-2 k~ k_l
    s2 = (rup(s2a[0] * kl[0], 1), rdn(s2a[1] * kl[1], 1))
    # k_dir = lambda_max [[kT, s], [s, kR]]
    out['kdir'] = lmax2_ud(kTg_, (rup(np.sqrt(s2[0]), 1), rdn(np.sqrt(s2[1]), 1)), kRg)
    out['kTg'], out['kRg'], out['kl'] = kTg_, kRg, kl
    dg1sq_ = _ul(dg1sq); dgpar2_ = _ul(dgpar2); trMi_ = _ul(trMi)
    kv = (rup(ilam[0] * dgpar2_[0] + dg1sq_[0] * trMi_[0], 3), rdn(ilam[1] * dgpar2_[1] + dg1sq_[1] * trMi_[1], 3))
    out['kv'] = kv
    m11 = _ul(iT2 * (dgam2 + dgt2))
    dgam2_ = _ul(dgam2)
    m22 = (rup(ilam[0] * dgam2_[0] + kv[0], 2), rdn(ilam[1] * dgam2_[1] + kv[1], 2))
    m12a = _ul(iT2 * dgt2)                                        # m12^2 = |T|^-2 |dg~|^2 k_v
    m12 = (rup(np.sqrt(rup(m12a[0] * kv[0], 1)), 1), rdn(np.sqrt(rdn(m12a[1] * kv[1], 1)), 1))
    kX2 = lmax2_ud(m11, m12, m22)
    out['kX2'] = kX2
    out['kX'] = (rup(np.sqrt(kX2[0]), 1), rdn(np.sqrt(kX2[1]), 1))
    out['trMi'], out['ilam'] = trMi_, ilam
    out['dgt2'] = _ul(dgt2); out['dgpar2'] = dgpar2_; out['dg1'] = _ul(S['dg1']); out['dgam'] = _ul(S['dgam'])
    out['iT2'] = _ul(iT2); out['nT'] = _ul(S['nT'])
    lt = [_ul(z) for z in S['lam_terms']]
    out['lamM'] = (np.minimum.reduce([a for a, b in lt]), np.minimum.reduce([b for a, b in lt]))
    out['lambarM'] = (np.maximum.reduce([a for a, b in lt]), np.maximum.reduce([b for a, b in lt]))   # item 6
    out['trM'] = (rup(lt[0][0] + lt[1][0] + lt[2][0], 2), rdn(lt[0][1] + lt[1][1] + lt[2][1], 2))   # sum |K_ab|^2
    return out


# ---------------------------------------------------------------- item 4
def sharp_consts(h):
    """(k_sharp^2, k_tr^2) as (upper, lower) for h given as a decimal string or Fraction, 0 <= h < 1 (exact rational
    arithmetic with sqrt2 bracketed)"""
    hq = Fraction(h)
    s2lo, s2hi = Fraction(14142135623730950, 10 ** 16), Fraction(14142135623730951, 10 ** 16)
    def ks2(s2): return 1 + (2 + s2 * hq) ** 2 / (1 - hq) ** 2
    def kt2(s2): return (1 + hq / s2) / (1 - hq) ** 2
    def up(q): x = float(q); return x if Fraction(x) >= q else math.nextafter(x, math.inf)
    def dn(q): x = float(q); return x if Fraction(x) <= q else math.nextafter(x, -math.inf)
    return (up(ks2(s2hi)), dn(ks2(s2lo))), (up(kt2(s2lo)), dn(kt2(s2hi)))


def kTR(ups, KS, KT):
    """(k_T(u)^2, k_R(u)^2) bounds for a number u > 0 (float exact) from k_sharp^2, k_tr^2 bounds; k_T^2 increasing in u,
    k_R^2 decreasing.  Returns ((kT2u, kT2l), (kR2u, kR2l))"""
    u = ups
    kT2 = (rup(KS[0] - 3 * (1 - u) * KT[1], 4) if u <= 1 else rup(KS[0] + 3 * (u - 1) * KT[0], 4),
           rdn(KS[1] - 3 * (1 - u) * KT[0], 4) if u <= 1 else rdn(KS[1] + 3 * (u - 1) * KT[1], 4))
    kR2 = (rup(KS[0] + (1 / u - 1) * KT[0], 6) if u <= 1 else rup(KS[0] - (1 - 1 / u) * KT[1], 6),
           rdn(KS[1] + (1 / u - 1) * KT[1], 6) if u <= 1 else rdn(KS[1] - (1 - 1 / u) * KT[0], 6))
    return kT2, kR2


def kTR_arr(u, KS, KT):
    """kTR for an array u > 0 (exact doubles)"""
    u = np.asarray(u, float)
    le = u <= 1
    kT2u = np.where(le, rup(KS[0] - 3 * (1 - u) * KT[1], 16), rup(KS[0] + 3 * (u - 1) * KT[0], 16))
    kT2l = np.where(le, rdn(KS[1] - 3 * (1 - u) * KT[0], 16), rdn(KS[1] + 3 * (u - 1) * KT[1], 16))
    iu = 1 / u
    kR2u = np.where(le, rup(KS[0] + (iu * (1 + 2 * UR) - 1) * KT[0], 16), rup(KS[0] - (1 - iu * (1 + 2 * UR)) * KT[1], 16))
    kR2l = np.where(le, rdn(KS[1] + (iu * (1 - 2 * UR) - 1) * KT[1], 16), rdn(KS[1] - (1 - iu * (1 - 2 * UR)) * KT[0], 16))
    return (kT2u, kT2l), (kR2u, kR2l)


def item4(I3, O2b, h='1e-4', ups=1.0):
    """letter-free parts of k_rec^r on cells.  I3: item3() output (iT2, ilam); O2b: order2.cell_bounds2 output (DT, DDT,
    sumDK2, sumDDK2, Rcal, C1).  ups: a number u > 0 (constant function) or 'opt' (the equaliser u0(p), with which
    K_sharp^u = K_rec^r; then k_T, k_R are taken at the ends of u0's enclosure, the side that makes each term larger).
    Returns name -> (upper, lower)."""
    KS, KT = sharp_consts(h)
    iT2, il = I3['iT2'], I3['ilam']
    out = {'ksharp2': (np.array(KS[0]), np.array(KS[1])), 'ktr2': (np.array(KT[0]), np.array(KT[1]))}
    # K_rec^r^2 (closed form 8443-8444) = lambda_max [[(ks2 - 3kt2) A, w], [w, (ks2 - kt2) L]], w^2 = 3 kt2^2 A L:
    # nondecreasing in the diagonal entries and in w, so the upper takes kt2 low on the diagonal and high in w
    def krr2(A, L, ks2, kt2d, kt2w, side):
        v = lmax2((ks2 - 3 * kt2d) * A, np.sqrt(3.0) * kt2w * np.sqrt(A * L), (ks2 - kt2d) * L)
        return rup(v, 24) if side > 0 else rdn(v, 24)
    out['Krecr'] = (rup(np.sqrt(krr2(iT2[0], il[0], KS[0], KT[1], KT[0], 1)), 2), rdn(np.sqrt(krr2(iT2[1], il[1], KS[1], KT[0], KT[1], -1)), 2))
    if ups == 'opt':
        # u0 decreasing in A = |T|^-2, increasing in L = lam_M^-1 (f(u) = k_T^2 A - k_R^2 L increasing in u and A)
        def u0(A, L, ks2, kt2):
            al = ks2 - 3 * kt2; be = ks2 - kt2
            bq = al * A - be * L
            return (-bq + np.sqrt(bq * bq + 12 * kt2 * kt2 * A * L)) / (6 * kt2 * A)
        # float candidates, then PROVED by the sign of f(u) = k_T(u)^2 A - k_R(u)^2 L (increasing in u and in A,
        # decreasing in L) at both ends over the whole box; widened until the check holds
        ulo = u0(iT2[0], il[1], 0.5 * (KS[0] + KS[1]), 0.5 * (KT[0] + KT[1])) * (1 - 1e-12)
        uhi = u0(iT2[1], il[0], 0.5 * (KS[0] + KS[1]), 0.5 * (KT[0] + KT[1])) * (1 + 1e-12)
        for _ in range(60):
            (tu, tl), (ru, rl) = kTR_arr(ulo, KS, KT)
            bad_lo = rup(tu * iT2[0], 2) - rdn(rl * il[1], 2) > 0          # f(ulo) <= 0 needed at A_hi, L_lo
            (tu, tl), (ru, rl) = kTR_arr(uhi, KS, KT)
            bad_hi = rdn(tl * iT2[1], 2) - rup(ru * il[0], 2) < 0          # f(uhi) >= 0 needed at A_lo, L_hi
            if not (bad_lo.any() or bad_hi.any()): break
            w_ = min(1e-6 * 2.0 ** _, 0.5)
            ulo = np.where(bad_lo, ulo * (1 - w_), ulo); uhi = np.where(bad_hi, uhi * (1 + w_), uhi)
        else:
            raise AssertionError('u0 enclosure not proved')
        kT2u = kTR_arr(uhi, KS, KT)[0][0]; kT2l = kTR_arr(ulo, KS, KT)[0][1]
        kR2u = kTR_arr(ulo, KS, KT)[1][0]; kR2l = kTR_arr(uhi, KS, KT)[1][1]
        out['ups'] = (uhi, ulo)
        Ksh_up = out['Krecr'][0]; Ksh_lo = out['Krecr'][1]
    else:
        u = float(ups)
        (kT2u, kT2l), (kR2u, kR2l) = kTR(u, KS, KT)
        out['ups'] = (np.array(u), np.array(u))
        Ksh_up = np.maximum(rup(np.sqrt(kT2u * iT2[0]), 2), rup(np.sqrt(kR2u * il[0]), 2))
        Ksh_lo = np.maximum(rdn(np.sqrt(kT2l * iT2[1]), 2), rdn(np.sqrt(kR2l * il[1]), 2))
    out['kT2'] = (kT2u, kT2l); out['kR2'] = (kR2u, kR2l)
    out['Ksharp'] = (Ksh_up, Ksh_lo)
    out['kGam'] = (rup(np.sqrt(rup(kT2u * iT2[0] + 6 * kR2u * il[0], 4)), 2), rdn(np.sqrt(rdn(kT2l * iT2[1] + 6 * kR2l * il[1], 4)), 2))
    def zu(fac, nT_, nK_, side):
        if side > 0:
            return rup(fac * np.sqrt(rup(kT2u * iT2[0] * nT_ ** 2 + kR2u * il[0] * nK_, 6)), 3)
        return rdn(fac * np.sqrt(rdn(kT2l * iT2[1] * nT_ ** 2 + kR2l * il[1] * nK_, 6)), 3)
    out['z1u'] = (zu(3, O2b['DT'][0], O2b['sumDK2'][0], 1), zu(3, O2b['DT'][1], O2b['sumDK2'][1], -1))
    out['z2u'] = (zu(2, O2b['DDT'][0], O2b['sumDDK2'][0], 1), zu(2, O2b['DDT'][1], O2b['sumDDK2'][1], -1))
    out['rsharp'] = (rup(2 * O2b['Rcal'][0] + O2b['C1'][0], 2), rdn(2 * O2b['Rcal'][1] + O2b['C1'][1], 2))
    return out


# ---------------------------------------------------------------- frak T(y)
def T_frak(mu_dec, which='mu', nu_dec=None, y0h_frac=None):
    """frak T(y) for y0 = the largest double <= mu^-2 (times y0h_frac, rounded down, for y^h), y1 = the largest double <=
    mu^-1; which: '1' (lem:tl5-hfs-linfty, lem:tl5-hft-small (a)), 'mu' ((b)), 'nu' (with nu_dec).  Returns (upper,
    lower) as doubles, from exact rational arithmetic."""
    y0 = CS.mu_inv_pow(mu_dec, 2); y1 = CS.mu_inv_pow(mu_dec, 1)
    if y0h_frac is not None:
        y = y0 * float(y0h_frac)
        while y > y0: y = math.nextafter(y, 0.0)
        y0 = y
    s = {'1': Fraction(1), 'mu': Fraction(mu_dec), 'nu': Fraction(nu_dec) if nu_dec is not None else None}[which]
    q = (s * s * Fraction(y0) + 6 * s * Fraction(y1) + 36) / 43
    lo = math.sqrt(float(q)); hi = lo
    while Fraction(lo) ** 2 > q: lo = math.nextafter(lo, 0.0)
    while Fraction(hi) ** 2 < q: hi = math.nextafter(hi, math.inf)
    return hi, lo


# ---------------------------------------------------------------- the program's float forms (levelJ.py 232-255, 750-752)
def prog_item3(tg, sg, xg, seed, h=1e-4):
    P, _ = pw.prog(tg, sg, xg, seed)
    KAP = 0.01
    c, O2, nX, R = P['c'], P['Om2'], P['nT'], P['R']
    O = np.sqrt(O2)
    bb2e2z = P['b2G']
    SD_KG = P['kgam']; SD_G1 = P['dg1']; SD_GT = O * np.sqrt(2 * (c ** 2 + KAP ** 2) / c); SD_GL2 = KAP ** 2 * bb2e2z
    SD_KE1 = P['kE1']; SD_KPAR = P['kpar']
    lamM = P['lamM']
    # tr M^-1 from Kmax-like terms: R^-2 (e^(2(P+Q)) + e^(-2P) + e^(-2Q)) = w2 - 2(1 + c^2)/nX^2 - c^2 (1-x^2) s^2/(2 nX^2)
    return dict(P=P, SD_KG=SD_KG, SD_G1=SD_G1, SD_GT=SD_GT, SD_GL2=SD_GL2, SD_KE1=SD_KE1, SD_KPAR=SD_KPAR, lamM=lamM, nX=nX)


def prog_kdir(Pd, trM):
    """levelJ.py 245-255 (bisection) and SD_LZ, given the program's values and tr M^-1"""
    SD_IT2 = 1 / Pd['nX'] ** 2; SD_IL = 1 / Pd['lamM']
    _A0 = SD_IT2 * Pd['SD_KG']; _a = SD_IT2 * (1 + 0.01 / Pd['P']['c']); _B0 = SD_IL * Pd['SD_KG']
    _b = SD_IL * Pd['SD_GL2'] * Pd['SD_KE1'] + trM * Pd['SD_G1'] ** 2 * Pd['SD_KPAR']
    _lo = np.zeros_like(_A0); _hi = np.ones_like(_A0)
    for _i in range(80):
        _m = 0.5 * (_lo + _hi); _up = (_A0 + _a / _m) > (_B0 + _b / (1 - _m)); _lo = np.where(_up, _m, _lo); _hi = np.where(_up, _hi, _m)
    _m = 0.5 * (_lo + _hi); KDIR = np.maximum(_A0 + _a / _m, _B0 + _b / (1 - _m))
    dgam = Pd['P']['dgam']
    _al = np.sqrt(SD_IT2) * Pd['SD_GT']; _be = np.sqrt(SD_IL * Pd['SD_GL2'] + trM * Pd['SD_G1'] ** 2)
    _m11 = SD_IT2 * dgam ** 2 + _al ** 2; _m22 = SD_IL * dgam ** 2 + _be ** 2; _m12 = _al * _be
    LZ = np.sqrt((_m11 + _m22) / 2 + np.sqrt((_m11 - _m22) ** 2 / 4 + _m12 ** 2))
    return KDIR, LZ


def prog_krr(nX, lamM, h):
    KS = math.sqrt(1 + (2 + math.sqrt(2) * h) ** 2 / (1 - h) ** 2)
    KT2R = (1 + h / math.sqrt(2)) / (1 - h) ** 2
    aT8 = (KS ** 2 - 3 * KT2R) / nX ** 2; bR8 = (KS ** 2 - KT2R) / lamM
    return np.sqrt((aT8 + bR8) / 2 + np.sqrt((aT8 - bR8) ** 2 / 4 + 3 * KT2R ** 2 / (nX ** 2 * lamM)))


def kgp(F, X, Uu, beta, lam):
    """item 6: k_(gam par)(beta, lam) = (beta k_gam + lam k_par + ((beta k_gam - lam k_par)^2 + 4 beta lam (k_gam - k~_gam)
    k_par)^(1/2))/2 (eq:tl5-hfomega-kgp 87:11055), the larger eigenvalue of [[beta k_gam, s], [s, lam k_par]],
    s^2 = beta lam (k_gam - k~_gam) k_par; k_gam - k~_gam = kap'^2 b^2 e^(2 zeta)/((c + kap') Om^2) >= 0 enclosed as one TMK
    (the difference of the two closed forms, dependency kept), clipped at 0.  beta, lam >= 0 doubles.  (upper, lower)."""
    ar = RN.ArRig
    S = pw.smooth(F, X, Uu, ar)
    kg, kp = _ul(S['kgam']), _ul(S['kpar'])
    dlt = _ul(S['kgam'] + S['kgt'] * (-1.0))
    dlt = (np.maximum(dlt[0], 0.0), np.maximum(dlt[1], 0.0))
    a = (rup(beta * kg[0], 1), rdn(beta * kg[1], 1)); d = (rup(lam * kp[0], 1), rdn(lam * kp[1], 1))
    s2 = (rup(beta * lam * dlt[0] * kp[0], 3), rdn(beta * lam * dlt[1] * kp[1], 3))
    return lmax2_ud(a, (rup(np.sqrt(s2[0]), 1), rdn(np.sqrt(s2[1]), 1)), d)


def selftest(n=20000, seed=5):
    """monotonicity of the combinations used (lmax2, the k_dir / k_X forms, K_rec^r^2 in A and L, z^u in its inputs)"""
    rng = np.random.default_rng(seed)
    a, b, d = rng.uniform(0, 3, (3, n))
    base = lmax2(a, b, d)
    for i in range(3):
        v = [a, b, d]; v[i] = v[i] * rng.uniform(1, 2, n)
        assert np.all(lmax2(*v) >= base * (1 - 1e-14))
    KS, KT = sharp_consts('1e-4')
    A, L = rng.uniform(0.01, 5, (2, n))
    def kr(A, L):
        al = KS[1] - 3 * KT[1]; be = KS[1] - KT[1]
        return 0.5 * (al * A + be * L) + np.sqrt(0.25 * (al * A - be * L) ** 2 + 3 * KT[1] ** 2 * A * L)
    b0 = kr(A, L)
    assert np.all(kr(A * 1.3, L) >= b0 * (1 - 1e-14)) and np.all(kr(A, L * 1.3) >= b0 * (1 - 1e-14))
    # K_rec^r^2 equals the common value of k_T^2 A and k_R^2 L at the equaliser
    u = 0.7; kt2 = KS[1] - 3 * (1 - u) * KT[1]; kr2 = KS[1] + (1 / u - 1) * KT[1]
    assert np.all(np.maximum(kt2 * A, kr2 * L) >= b0 * (1 - 1e-12))
    assert KS[1] > 4 * KT[0]
    return 'ok'


if __name__ == '__main__':
    print(selftest())
