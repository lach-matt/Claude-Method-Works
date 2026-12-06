"""RIG-S3: the letter-free pointwise ingredients of W, enclosed on cells (TMK) and at points (thin balls), outward
rounded.  They are algebraic in the fields' 0-jets (R, m, n, W, s), u and x; none needs a derivative of the background,
none needs a letter (Lambda_k, couplings) and none cancels: every one is a sum, product, quotient, square root, maximum
or minimum of positive terms, so the enclosure of each term is the only source of width (the conditioning is measured
in val_pw.py and reported in RIG-S3.md).

Definitions (87:line; the program's form in levelJ.py where it differs):
  c = (1 - u^-2)/2, |T| = 2 sqrt(c) Om, Om = e^W, Om^2 = e^(2W)                          def:tl5-hf-frame 3680
  P = (2(1+x)m - (1-x)n)/3, Q = (2(1-x)n - (1+x)m)/3                                      sec:tl5-hf-setting 3678
  lam_M = R^2 min(e^(-2(P+Q)), e^(2P), e^(2Q))                                            eq:tl5-hf-lambda
  K_rec = max(|T|^-1, lam_M^-1/2)                                                         lem:tl5-hf-recovery 4213
  kG := k_Gamma = (|T|^-2 + 6 lam_M^-1)^(1/2)                                             lem:tl5-hfk-rec 8035
  Kmax = R max(e^-(P+Q), e^P, e^Q) (= lam_max(M)^(1/2); the program's Kmax)
  b^2 e^(2 zeta) = (1 - x^2) s^2 R^2 e^(-2(P+Q))/4  (b = (1 - x^2) s, e^(2 zeta) = Gx)
  k1 := frak k_1 = 3 max(1, kap'/c, kap'^2 b^2 e^(2zeta)/((c + kap') Om^2))               lem:tl5-hf-sobolev 4349
  kgam := k_gamma = 1 + kap'/c + kap'^2 b^2 e^(2zeta)/((c + kap') Om^2)                   eq:tl5-hfpi-dir 10659
  kgt := k~_gamma = 1 + kap'/c;  kE1 = (1/c + 1/kap')/(4 Om^2);  kpar = 1/((c + kap') Om^2)  eq:tl5-hfpi-dir 10659
  dg1 := d_gamma^1 = Om (c + kap')/sqrt(c);  dg0 := d_gamma^0 = Om (c - kap')/sqrt(c)      lem:tl5-hfpi-dir (a)
  dgam := |d_gamma| = ((dg0)^2 + (dg1)^2 + kap'^2 b^2 e^(2zeta))^(1/2)
          = (2 Om^2 (c^2 + kap'^2)/c + kap'^2 b^2 e^(2zeta))^(1/2)                        lem:tl5-hfpi-dir (a)
  dgam_prog = |d_v| + kap' |d_u| = (2c)^(1/2) Om + kap' (2 Om^2/c + b^2 e^(2zeta))^(1/2)   (levelJ.py:227; >= dgam)
  k2p := frak k_2' = max(1/c, 1/kap')/(2 Om^2)                                            def:tl5-hfp-constants 6823
  v2 = |d_u|^2 + |d_v|^2 + R^2 (e^(-2(P+Q)) + e^(2P) + e^(2Q))                            (levelJ.py:228; the v of eq:tl5-hf-cs)
  w2 = 2(1 + c^2)/|T|^2 + c^2 (1 - x^2) s^2/(2|T|^2) + R^-2 (e^(2(P+Q)) + e^(-2P) + e^(-2Q))   (levelJ.py:229)
  iR3 = R^-3
kap = kap' = 1/100 is carried as an exact enclosure (it is not dyadic).

API: smooth(F, X, Uu, ar) -> dict of objects of the arithmetic (TMK, Ball or float), for the smooth ingredients;
bounds(F, X, Uu) -> dict name -> (upper, lower) arrays, every ingredient including the max/min ones;
prog(tg, sg, xg) -> the program's own float values on a tensor grid (levelJ.py's formulas on g0's approximant)."""
import math
import numpy as np
from ball import Ball, U as UR, ETA
import rnew as RN

NAMES = ('Om2', 'c', 'nT', 'R', 'iR3', 'lamM', 'Krec', 'kG', 'Kmax', 'b2G', 'k1', 'kgam', 'kgt', 'kE1', 'kpar', 'dg1',
         'dgam', 'dgam_prog', 'k2p', 'v2', 'w2')


def _kap(ar):
    return ar.K(1, 100)


def jet0(F):
    """the values (0-jets) of the five fields: all that the letter-free ingredients need (cell_jets_tmk_shared(bg, cells, 0)
    suffices, 13x cheaper than the order-2 jets)"""
    return {k + '0': F[k].c[0] for k in ('R', 'm', 'n', 'W', 's')}


def smooth(F, X, Uu, ar):
    J = jet0(F)
    R, m, n, W, s = J['R0'], J['m0'], J['n0'], J['W0'], J['s0']
    k = _kap(ar)
    P = ((X + 1.0) * m * 2.0 - (1.0 - X) * n) * ar.K(1, 3)
    Q = ((1.0 - X) * n * 2.0 - (X + 1.0) * m) * ar.K(1, 3)
    ew = ar.exp(W); O2 = ew * ew
    eP2 = ar.exp(P * 2.0); eQ2 = ar.exp(Q * 2.0); eS2 = ar.exp((P + Q) * (-2.0))       # e^(2P), e^(2Q), e^(-2(P+Q))
    eP = ar.exp(P); eQ = ar.exp(Q); eS = ar.exp((P + Q) * (-1.0))
    iR = ar.recip(R)
    c = (1.0 - ar.recip(Uu * Uu)) * 0.5
    ic = ar.recip(c)
    sc = c.sqrt() if hasattr(c, 'sqrt') else np.sqrt(c)
    wx = 1.0 - X * X
    iO2 = ar.recip(O2)
    nT = sc * ew * 2.0
    iT2 = ic * iO2 * 0.25
    b2G = wx * s * s * R * R * eS2 * 0.25
    ck = c + k
    out = dict(P=P, Q=Q, Om=ew, Om2=O2, c=c, ic=ic, sc=sc, nT=nT, iT=ar.recip(nT), iT2=iT2, R=R, iR=iR, iR3=iR * iR * iR,
               lam_terms=(R * R * eS2, R * R * eP2, R * R * eQ2),
               ilam_terms=(iR * iR * ar.recip(eS2), iR * iR * ar.recip(eP2), iR * iR * ar.recip(eQ2)),
               ilamh_terms=(iR * ar.recip(eS), iR * ar.recip(eP), iR * ar.recip(eQ)),
               Kmax_terms=(R * eS, R * eP, R * eQ), b2G=b2G)
    t3 = k * k * b2G * ar.recip(ck * O2)
    out['k1_terms'] = (None, k * ic, t3)                       # None: the constant 1
    out['kgam'] = 1.0 + k * ic + t3
    out['kgt'] = 1.0 + k * ic
    out['kE1'] = (ic + 100.0) * iO2 * 0.25                       # 1/kap' = 100 exactly
    out['kpar'] = ar.recip(ck * O2)
    out['dg1'] = ew * ck * ar.recip(sc)
    dg2 = O2 * (c * c + k * k) * ic * 2.0 + k * k * b2G
    out['dgam'] = dg2.sqrt() if hasattr(dg2, 'sqrt') else np.sqrt(dg2)
    du2 = O2 * ic * 2.0 + b2G
    dv = sc * ew * ar.SQ(2)
    out['dgam_prog'] = dv + k * (du2.sqrt() if hasattr(du2, 'sqrt') else np.sqrt(du2))
    out['k2p_terms'] = (ic * iO2 * 0.5, iO2 * 50.0)
    out['v2'] = du2 + dv * dv + R * R * (eS2 + eP2 + eQ2)
    out['w2'] = (1.0 + c * c) * iT2 * 2.0 + c * c * wx * s * s * iT2 * 0.5 + iR * iR * (ar.recip(eS2) + ar.recip(eP2) + ar.recip(eQ2))
    return out


def _ul(z):
    """(upper, lower) arrays of an object of the arithmetic"""
    if isinstance(z, (float, int)):
        return np.array(float(z)), np.array(float(z))
    return np.asarray(z.upper()), np.asarray(z.lower())


def _rup(x, k=2): return np.asarray(x) * (1 + k * UR) + ETA     # outward rounding of a few float ops on positive numbers
def _rdn(x, k=2): return np.maximum(np.asarray(x) * (1 - k * UR) - ETA, 0.0)


def bounds(F, X, Uu):
    """dict name -> (upper, lower) per cell (TMK/Ball input), every ingredient of NAMES"""
    S = smooth(F, X, Uu, RN.ArRig)
    out = {}
    for nm in ('Om2', 'c', 'nT', 'R', 'iR3', 'b2G', 'kgam', 'kgt', 'kE1', 'kpar', 'dg1', 'dgam', 'dgam_prog', 'v2', 'w2'):
        out[nm] = _ul(S[nm])
    lt = [_ul(z) for z in S['lam_terms']]
    out['lamM'] = (np.minimum.reduce([a for a, b in lt]), np.minimum.reduce([b for a, b in lt]))
    it = [_ul(z) for z in S['ilamh_terms']] + [_ul(S['iT'])]
    out['Krec'] = (np.maximum.reduce([a for a, b in it]), np.maximum.reduce([b for a, b in it]))
    il = [_ul(z) for z in S['ilam_terms']]
    iT2u, iT2l = _ul(S['iT2'])
    ilu = np.maximum.reduce([a for a, b in il]); ill = np.maximum.reduce([b for a, b in il])
    out['kG'] = (_rup(np.sqrt(_rup(iT2u + 6.0 * ilu, 3)), 2), _rdn(np.sqrt(_rdn(iT2l + 6.0 * ill, 3)), 2))
    km = [_ul(z) for z in S['Kmax_terms']]
    out['Kmax'] = (np.maximum.reduce([a for a, b in km]), np.maximum.reduce([b for a, b in km]))
    t2u, t2l = _ul(S['k1_terms'][1]); t3u, t3l = _ul(S['k1_terms'][2])
    out['k1'] = (_rup(3.0 * np.maximum.reduce([np.ones_like(t2u), t2u, t3u]), 1), _rdn(3.0 * np.maximum.reduce([np.ones_like(t2l), t2l, t3l]), 1))
    a1, b1 = _ul(S['k2p_terms'][0]); a2, b2 = _ul(S['k2p_terms'][1])
    out['k2p'] = (np.maximum(a1, a2), np.maximum(b1, b2))
    return out


def point_values(bg, tg, sg, xg):
    """thin-ball values on the tensor grid of chart points tg x sg x xg: dict name -> (upper, lower), shape (nt, ns, nx)"""
    import cells as CL
    F, (Uu, Vv, Xx) = CL.cell_jets(bg, [(ti, ti) for ti in tg], [(si, si) for si in sg], [(xi, xi) for xi in xg], 0, point=True)
    return bounds(F, Xx, Uu)


def prog(tg, sg, xg, seed):
    """the program's float values (levelJ.py 225-231, 322, 883; SD_KG, SD_G1 of SCOPE-D) on g0's approximant, on the
    tensor grid (tg, sg, xg); kap = 0.01 as a float, as there"""
    import sys, os
    here = os.path.dirname(os.path.abspath(__file__))
    for d in ('g0', 'g0c'):
        p = os.path.join(here, '..', d)
        if p not in sys.path: sys.path.insert(0, p)
    import sources as S0, pointx as PX
    APP = {1: os.path.join(here, '..', 'g0', 'appC_R528_264_40_48.npz'), 2: os.path.join(here, '..', 'g0', 'appC2_R528_264_40_48.npz')}[seed]
    Z = np.load(APP); ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    F, U3, V3, X3 = S0.approx_from_cheb({k: Z[k] for k in Z.files}, ch, np.asarray(tg), np.asarray(sg), np.asarray(xg), 2)
    ex = PX.extra(F, U3, V3, X3)
    KAP = 0.01
    O2 = np.exp(2 * F['W'].val).ravel(); O = np.sqrt(O2); c = ((1 - U3 ** -2) / 2).ravel(); nX = 2 * np.sqrt(c) * O
    R = ex['R']; x = ex['x']; Pp, Qq = ex['P'], ex['Q']; e2z = ex['e2z']; bb = ex['b']; ss = ex['s']
    du2 = 2 * O2 / c + bb ** 2 * e2z; dv = np.sqrt(2 * c) * O
    lamM = R ** 2 * np.minimum.reduce([np.exp(-2 * (Pp + Qq)), np.exp(2 * Pp), np.exp(2 * Qq)])
    out = dict(Om2=O2, c=c, nT=nX, R=R, iR3=R ** -3, lamM=lamM, Krec=np.maximum(1 / nX, 1 / np.sqrt(lamM)),
               kG=np.sqrt(1 / nX ** 2 + 6 / lamM), Kmax=R * np.maximum.reduce([np.exp(-(Pp + Qq)), np.exp(Pp), np.exp(Qq)]),
               b2G=bb ** 2 * e2z,
               k1=3 * np.maximum.reduce([np.ones_like(c), KAP / c, KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)]),
               kgam=1 + KAP / c + KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2), kgt=1 + KAP / c,
               kE1=(1 / c + 1 / KAP) / (4 * O2), kpar=1 / ((c + KAP) * O2), dg1=O * (c + KAP) / np.sqrt(c),
               dgam=np.sqrt(2 * O2 * (c ** 2 + KAP ** 2) / c + KAP ** 2 * bb ** 2 * e2z), dgam_prog=dv + KAP * np.sqrt(du2),
               k2p=np.maximum(1 / c, 1 / KAP) / (2 * O2),
               v2=du2 + dv ** 2 + R ** 2 * (np.exp(-2 * (Pp + Qq)) + np.exp(2 * Pp) + np.exp(2 * Qq)),
               w2=2 * (1 + c ** 2) / nX ** 2 + c ** 2 * (1 - x ** 2) * ss ** 2 / (2 * nX ** 2) + R ** -2 * (np.exp(2 * (Pp + Qq)) + np.exp(-2 * Pp) + np.exp(-2 * Qq)))
    return out, (U3.ravel(), V3.ravel(), X3.ravel())
