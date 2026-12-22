"""RIG-S3 builder A, item 1: the letter-free ingredients that need the background's first derivatives (Christoffel
symbols), enclosed on chart cells through RIG-LIE's chart engine che.py (copied unchanged; BJets of order N = 1 in
(u, v, x) with TMK coefficients from cells3; outward rounded throughout).

  Ddg   := |D d_gamma|, d_gamma = d_v - kap' d_u (lem:tl5-hfpi-dir 87:10654; in u0^a = u0 + 4|D d_gamma| + 4 l_gamma,
           lem:tl5-hfj-face 87:9146, and u1^a = u1 + 6|D d_gamma|, lem:tl5-hfpi-c1 87:10816).  The exact k-norm of the
           2-tensor D d_gamma = D d_v - kap' D d_u.  kap' = 1/100 is not a double: with k~ the double 0.01 and
           |k~ - 1/100| <= 2.1e-19, |D d_gamma| <= |D d_v - k~ D d_u| + 2.1e-19 |D d_u|.
  Ddg_prog := |D d_v| + kap' |D d_u|   (the program's triangle form, levelJ.py:227; >= Ddg; for the record)
  nT, DT := |T|, |D T|
  zfr   := frak z = max over Z in Gamma of (|Z|^2 + 4|D Z|^2)^(1/2)   (87:5226), Gamma = {T, K12, K34, K13, K14, K23, K24}.
           K12, K34: i d_phi1 = -z d_z + zb d_zb and i d_phi2 = e_f (real components; |iK| = |K|).  K13, K14, K23, K24
           are sums of the four complex Z_s with coefficients of modulus 1/4 (RIG-LIE §1), so at every phase
           |K| <= (1/4) sum_s |Z_s| and |D K| <= (1/4) sum_s |D Z_s| (triangle inequality; an upper bound).
  DZmax := max over Gamma of |D Z| (the same bounds); the program's DZ1 is a sampled record constant (levelJ.py:18).
Returned as name -> (upper, lower) arrays, lower = 0 where only an upper bound is formed (DZmax, Ddg_prog); zfr's lower is
the maximum over T, K12, K34 (exact norms), a lower bound of the maximum over Gamma."""
import numpy as np
import cells3 as C3, che as CH, ball as BL
from ball import U, ETA

KAPD = 0.01
KAP_ERR = 2.1e-19
NAMES2 = ('Ddg', 'Ddg_prog', 'nT', 'DT', 'zfr', 'DZmax', 'zfr3')


def _vec(C, comps):
    any_ = C.c_
    c = {}
    for idx, val in comps.items():
        c[(idx,)] = CH.const_like(any_, val, C.N)
    return CH.Ten('u', (0, 0), c, C.N)


def _n(C, A, lower=False):
    S = C.norm2(A)
    if S is None:
        z = np.zeros(C.Xval.shape if hasattr(C.Xval, 'shape') else np.shape(C.Xval.upper()))
        return (z, z) if lower else z
    up = np.sqrt(np.maximum(np.asarray(S.c[0].upper(), float), 0.0)) * (1 + 4 * U) + ETA
    if not lower:
        return up
    lo = np.sqrt(np.maximum(np.asarray(S.c[0].lower(), float), 0.0)) * (1 - 4 * U)
    return up, np.maximum(lo - ETA, 0.0)


def side_bounds(C):
    out = {}
    dv = _vec(C, {1: 1.0}); du = _vec(C, {0: 1.0})
    Ddv = C.cov(dv); Ddu = C.cov(du)
    dgk = CH.Ten('u', (0, 0), {(0,): CH.const_like(C.c_, -KAPD, C.N), (1,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    Ddgk = C.cov(dgk)
    nu_up, nu_lo = _n(C, Ddu, True)
    a_up, a_lo = _n(C, Ddgk, True)
    out['Ddg'] = (a_up + KAP_ERR * nu_up * (1 + U), np.maximum(a_lo - KAP_ERR * nu_up * (1 + U), 0.0))
    nv_up = _n(C, Ddv)
    out['Ddg_prog'] = (nv_up + (KAPD + KAP_ERR) * nu_up * (1 + 2 * U), np.zeros_like(nv_up))
    T = C.T
    out['nT'] = _n(C, T, True)
    DT = C.cov(T)
    out['DT'] = _n(C, DT, True)
    zf2 = out['nT'][0] ** 2 + 4 * out['DT'][0] ** 2
    dz = out['DT'][0]
    # i d_phi1 = -z d_z + zb d_zb: tagged components (z: -1 with tag z; zb: +1 with tag zb), mode (0, 0)
    K12 = CH.Ten('u', (0, 0), {(2,): CH.const_like(C.c_, -1.0, C.N), (3,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    K34 = CH.Ten('u', (0, 0), {(4,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    zl2 = out['nT'][1] ** 2 + 4 * out['DT'][1] ** 2          # frak z >= (|Z|^2 + 4|D Z|^2)^(1/2) for Z = T, K12, K34 (exact norms)
    for K in (K12, K34):
        nk, nkl = _n(C, K, True); dk, dkl = _n(C, C.cov(K), True)
        zf2 = np.maximum(zf2, nk ** 2 + 4 * dk ** 2); dz = np.maximum(dz, dk)
        zl2 = np.maximum(zl2, nkl ** 2 + 4 * dkl ** 2)
    out['zfr3'] = (np.sqrt(zf2 * (1 + 4 * U)) * (1 + 2 * U) + ETA, np.zeros_like(zf2))   # T, K12, K34 only (diagnostic)
    sZ = 0.0; sDZ = 0.0
    for (s1, s2) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        Z = C.field_Z(s1, s2)
        sZ = sZ + _n(C, Z); sDZ = sDZ + _n(C, C.cov(Z))
    kz = 0.25 * sZ * (1 + 4 * U); kdz = 0.25 * sDZ * (1 + 4 * U)
    zf2 = np.maximum(zf2, kz ** 2 + 4 * kdz ** 2); dz = np.maximum(dz, kdz)
    out['zfr'] = (np.sqrt(zf2 * (1 + 4 * U)) * (1 + 2 * U) + ETA, np.maximum(np.sqrt(zl2 * (1 - 4 * U)) * (1 - 2 * U) - ETA, 0.0))
    out['DZmax'] = (dz, np.zeros_like(dz))
    return out


def cell_bounds(bg, boxes, N=1, F=None):
    """boxes (n, 3, 2) in (t, sigma, x), none straddling x = 0; returns name -> (upper, lower) arrays (n,)"""
    n = len(boxes)
    if F is None:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, N)
    else:
        F, (Ut, Vt, Xt) = F
    sideA = boxes[:, 2, 1] <= 0; sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    res = {k: (np.zeros(n), np.zeros(n)) for k in NAMES2}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], N, side=side)
        ob = side_bounds(C)
        for k in NAMES2:
            res[k][0][sel] = np.ravel(ob[k][0]); res[k][1][sel] = np.ravel(ob[k][1])
    return res


def prog_points(tg, sg, xg, seed):
    """the program's floats at a tensor grid: Ddv, Ddu, DT from g0c pointx.extra (levelJ.py:227, 337), and |T|"""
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
    return dict(Ddv=np.ravel(ex['Ddv']), Ddu=np.ravel(ex['Ddu']), DT=np.ravel(ex['DT']), Ddg_prog=np.ravel(ex['Ddv'] + 0.01 * ex['Ddu']))
