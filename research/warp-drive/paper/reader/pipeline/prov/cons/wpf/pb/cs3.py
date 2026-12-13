"""PORT-B item Pi1: the third way of C_S^(f,Omega) and C_S^(h,Omega) (lem:tl5-hfomega-zero, chapter 87 at de68ec5d, lines
11086-11101, eq:tl5-hfomega-cs 11101; lem:tl5-hfomega-rot 11048-11062, eq:tl5-hfomega-kgp 11055), per cell, on top of
cs.py's ways 1 and 2 (RIG-S3, d3caea63; the integrand of eq:tl5-hfa-cs 8917 with lem:tl5-hfj-face (b) 9146).

With alpha := u0^a + 4 l_gam = u0 + 4|D d_gam| (l_gam = 0, constant forms, as cs.py), beta := 1/u0, for theta in Theta_Omega
(SH_THS, the evaluator's eight values 0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995):
    lambda_theta = mu alpha lambda-bar_M / theta,   z_theta = 4 mu alpha d_K^2 k0j / (1 - theta),
    k_(1,theta) = max(k_(gamma par)(beta, lambda_theta), z_theta),
    k_(f,theta) = mu alpha max(theta^-1 max(lambda-bar_M k_par, 1 + c/kap'), 4 (1 - theta)^-1 (d_K^2 + |D T|^2) k0j),
    k_(h,theta) = max(k_(gamma par)(y0h mu^2 beta, lambda_theta), y0h mu^2 alpha k0j + z_theta),
    k_(gamma par)(b, l) = the larger eigenvalue of [[b k_gam, (b l k_par (k_gam - k~_gam))^1/2], [., l k_par]],
    way 3 (f) = min_theta max(k_(1,theta), k_(f,theta)),  way 3 (h) = min_theta max(k_(1,theta), k_(h,theta)),
and the integrand of C_S^(f,Omega)^2 is v0^4 R^-3 min(way 1, way 2 (f), way 3 (f)) (h likewise).
Ingredients: lambda-bar_M = max of pw's lam_terms (R^2 e^(-2(P+Q)), R^2 e^(2P), R^2 e^(2Q)); k_par = pw kpar = 1/((c + kap')
Om^2); k_gam - k~_gam = pw k1_terms[2] (= kap'^2 b^2 e^(2 zeta)/((c + kap') Om^2)); d_K^2 = tier2k dK2 (|DK12|^2 + |DK34|^2 +
(1/4) tr H0, the exact sum over the six rotations); d_K^2 + |D T|^2 = tier2k sumDZ2; k0j = 1/(2 Om^2 (zb + kap' z)) as cs.py;
u0 by cs.py's rule; |D d_gam| tier2's Ddg.  Every expression is nondecreasing in each enclosed factor (k_(gamma par) in b, l
and the off-diagonal; the products alpha X = u0 X + 4 Dd X are formed as one TMK u0 X plus 4 Dd times X's upper bound), and
the minimum over theta and over the ways of upper bounds is an upper bound of the minimum, so the result is an upper bound."""
import math
import numpy as np
import pw, rnew as RN
import cs as CS
from cs import par_for, ce0sq, _ce0sq, mu_inv_pow, form_v0w0, rup, rdn, KAPD, HERE   # noqa: F401  (EntryP0 uses them)
from lf3 import lmax2
from ball import U as UR, ETA
import tier2k as TK2

SH_THS = (0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995)
NAMES_T2 = TK2.NAMES2 + ('sumDZ2', 'dK2')


class T2shim:
    """tier2k in place of tier2g (identical outputs plus dK2): cell_bounds (tier 2) gives the names the third way needs;
    NAMES2 (what entry_p0 fills with zeros at tier 0) stays tier2g's, so that tier 0 takes the no-integrand path below"""
    NAMES2 = TK2.NAMES2

    @staticmethod
    def cell_bounds(bg, boxes, N=1, F=None, names=None):
        return TK2.cell_bounds(bg, boxes, N=N, F=F, names=NAMES_T2 if names is None else names)


def kgp(b11, off2, l22):
    """k_(gamma par) from upper (or lower) bounds: b11 = b k_gam, off2 = b l k_par (k_gam - k~_gam), l22 = l k_par"""
    return lmax2(b11, np.sqrt(np.maximum(off2, 0.0)), l22)


def way3(P, mu, y0h, ths=SH_THS, side='up'):
    """P: dict of float arrays (bounds of one side): bkg (beta k_gam), bt3 (beta (k_gam - k~_gam)), alk (alpha lambda-bar_M
    k_par), akt (alpha (1 + c/kap')), ak0 (alpha k0j), dK2, sdz (d_K^2 + |DT|^2).  Returns (way3_f, way3_h, theta index f, h)"""
    r = (lambda x, k=8: rup(x, k)) if side == 'up' else (lambda x, k=8: rdn(x, k))
    bf = bh = None; jf = jh = None
    yh = y0h * mu * mu
    for i, th in enumerate(ths):
        lk = r(mu / th * P['alk'])                                   # lambda_theta k_par
        zt = r(4 * mu / (1 - th) * P['dK2'] * P['ak0'])
        k1 = np.maximum(r(kgp(P['bkg'], P['bt3'] * lk, lk), 16), zt)
        kf = r(mu * np.maximum(np.maximum(P['alk'], P['akt']) / th, 4 / (1 - th) * P['sdz'] * P['ak0']))
        kh = np.maximum(r(kgp(r(yh * P['bkg']), r(yh * P['bt3']) * lk, lk), 16), r(yh * P['ak0'] + zt))
        mf = np.maximum(k1, kf); mh = np.maximum(k1, kh)
        if bf is None:
            bf, bh = mf, mh; jf = np.zeros(mf.shape, int); jh = np.zeros(mh.shape, int)
        else:
            jf = np.where(mf < bf, i, jf); jh = np.where(mh < bh, i, jh)
            bf = np.minimum(bf, mf); bh = np.minimum(bh, mh)
    return bf, bh, jf, jh


def cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, rule='A', Z0=None):
    """cs.cell_terms (ways 1 and 2: If, Ih, If_lo, Ih_lo and the form pieces, unchanged) plus the third way:
    W3f, W3h (way 3), If3, Ih3 (R^-3 min of the three ways, upper),
    If3_lo, Ih3_lo (lower), way3wins_f/h (way 3 strictly below ways 1, 2 on the upper bounds)"""
    out = CS.cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, rule, Z0)
    n = np.size(out['If'])
    if 'dK2' not in T2b:                                             # tier 0 (w0 only): no integrand needed
        z = np.zeros(n)
        out.update(W3f=z, W3h=z, W3f_lo=z, W3h_lo=z, If3=out['If'], Ih3=out['Ih'], If3_lo=out['If_lo'], Ih3_lo=out['Ih_lo'],
                   way3wins_f=np.zeros(n, bool), way3wins_h=np.zeros(n, bool), th3f=np.zeros(n, int), th3h=np.zeros(n, int),
                   u0k0=(z, z), k0=(z, z), u0c=(z, z))
        return out
    ar = RN.ArRig
    S = pw.smooth(F, Xt, Ut, ar)
    k = ar.K(1, 100)
    Rr = S['R']; O2 = S['Om2']; c = S['c']
    iO2 = ar.recip(O2)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    lR = __import__('wz').logR(Rr, Ut, Vt)        # WP-Z: weights on the seed radius R_s(u, v)
    z = (lR * (-e_i) + (Vt + (-0.5)) * (-l_v) + k_i).exp()
    zb = (lR * (-e_o) + (Ut + 10.0) * (-l_u) + k_o).exp()
    k0 = iO2 * ar.recip((zb + k * z) * 2.0)
    k2p = iO2 * 50.0
    kg = S['kgam']
    if rule == 'A':
        u0 = (kg * ar.recip(k0)).sqrt()
    elif rule == 'B':
        u0 = (kg * ar.recip(k2p * (6.0 * mu * Z0 * Z0))).sqrt()
    else:
        u0 = (kg * ar.recip((k2p * 6.0 + k0 * 7.0) * (mu * Z0 * Z0))).sqrt()
    iu0 = ar.recip(u0)
    t3 = S['k1_terms'][2]
    kpar = S['kpar']
    lamk = [lt * kpar for lt in S['lam_terms']]
    onepc = c * 100.0 + 1.0                                          # 1 + c/kap', kap' = 1/100 exactly
    U_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.upper(), float), (n,)))
    L_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.lower(), float), (n,)))
    Dd, Dl = T2b['Ddg']
    out_ = {}
    for side, G, D, r in (('up', U_, Dd, rup), ('lo', L_, Dl, rdn)):
        alk = np.maximum.reduce([r(G(u0 * lk) + 4 * D * G(lk)) for lk in lamk])
        P = dict(bkg=G(kg * iu0), bt3=np.maximum(G(t3 * iu0), 0.0), alk=alk, akt=r(G(u0 * onepc) + 4 * D * G(onepc)),
                 ak0=r(G(u0 * k0) + 4 * D * G(k0)),
                 dK2=T2b['dK2'][0 if side == 'up' else 1], sdz=T2b['sumDZ2'][0 if side == 'up' else 1])
        out_[side] = way3(P, mu if side == 'up' else mu * (1 - 2 * UR), y0h if side == 'up' else y0h * (1 - 2 * UR), side=side)
    W3f, W3h, jf, jh = out_['up']
    iR3u, iR3l = out['iR3']
    # ways 1, 2 without R^-3 (cs.py's If = rup(min(A, max(B1, B2)) iR3)): recover them as If / iR3 would lose rounding, so
    # take the minimum on the R^-3 level: If3 = min(If, rup(W3 iR3))
    If3 = np.minimum(out['If'], rup(W3f * iR3u, 2)); Ih3 = np.minimum(out['Ih'], rup(W3h * iR3u, 2))
    If3l = np.minimum(out['If_lo'], rdn(out_['lo'][0] * iR3l, 2)); Ih3l = np.minimum(out['Ih_lo'], rdn(out_['lo'][1] * iR3l, 2))
    out.update(W3f=W3f, W3h=W3h, W3f_lo=out_['lo'][0], W3h_lo=out_['lo'][1], If3=If3, Ih3=Ih3, If3_lo=If3l, Ih3_lo=Ih3l,
               way3wins_f=rup(W3f * iR3u, 2) < out['If'], way3wins_h=rup(W3h * iR3u, 2) < out['Ih'], th3f=jf, th3h=jh,
               u0k0=(U_(u0 * k0), L_(u0 * k0)), k0=(U_(k0), L_(k0)), u0c=(U_(u0), L_(u0)))
    return out


def selftest(n=20000, seed=4):
    """(1) monotonicity of way3 in every ingredient; (2) way3 = the evaluator's lines (progx.way3, levelM_dz 369-405) at the
    same float inputs with DD2 = d_K^2 and L = 0; (3) negative control: the smaller eigenvalue in place of k_(gamma par)
    is rejected by (1)"""
    import progx as PXF
    rng = np.random.default_rng(seed)
    keys = ('bkg', 'bt3', 'alk', 'akt', 'ak0', 'dK2', 'sdz')
    P = {kk: np.exp(rng.uniform(-3, 3, n)) for kk in keys}
    mu, y0h = 3e-6, 0.003 / 3e-6 ** 2
    b = way3(P, mu, y0h)
    for kk in keys:
        Q = dict(P); Q[kk] = P[kk] * rng.uniform(1, 2, n)
        b2 = way3(Q, mu, y0h)
        assert np.all(b2[0] >= b[0] * (1 - 1e-14)) and np.all(b2[1] >= b[1] * (1 - 1e-14)), kk
    # (2) against the evaluator's lines at random float fields
    c = rng.uniform(0.09, 0.5, n); O2 = np.exp(rng.uniform(-4, 2, n)); b2e = np.exp(rng.uniform(-6, 2, n))
    lam = np.exp(rng.uniform(-2, 3, (3, n))); u = np.exp(rng.uniform(-2, 2, n)); Dd = rng.uniform(0, 2, n)
    k0 = np.exp(rng.uniform(-3, 2, n)); dK2 = np.exp(rng.uniform(-3, 2, n)); DT = np.exp(rng.uniform(-3, 1, n))
    KAP = 0.01
    q = dict(c=c, SD_KG=1 + KAP / c + KAP ** 2 * b2e / ((c + KAP) * O2), SD_KPAR=1 / ((c + KAP) * O2), Kmax2=lam.max(0), DT=DT)
    t = y0h * mu * mu
    ef, eh = PXF.way3(q, u, Dd, k0, mu, t, dK2, L=0.0)
    al = u + 4 * Dd
    P2 = dict(bkg=q['SD_KG'] / u, bt3=(q['SD_KG'] - (1 + KAP / c)) / u, alk=al * lam.max(0) * q['SD_KPAR'], akt=al * (1 + c / KAP),
              ak0=al * k0, dK2=dK2, sdz=dK2 + DT ** 2)
    mf, mh, _, _ = way3(P2, mu, y0h)
    rf = mf / ef - 1; rh = mh / eh - 1
    assert np.all(np.abs(rf) < 1e-12) and np.all(np.abs(rh) < 1e-12), (np.abs(rf).max(), np.abs(rh).max())
    # negative control: k_(gamma par) without its off-diagonal (max of the diagonal, the b-hat = 0 form) must be rejected
    # by the same comparison
    global kgp
    kgp0 = kgp
    kgp = lambda b11, off2, l22: np.maximum(b11, l22)
    try:
        wf, wh, _, _ = way3(P2, mu, y0h)
    finally:
        kgp = kgp0
    bad = int(np.sum((np.abs(wf / ef - 1) > 1e-12) | (np.abs(wh / eh - 1) > 1e-12)))
    assert bad > 0
    # the evaluator's DD2 = 6 DZ1^2 >= d_K^2 can only raise its way 3
    ef6, eh6 = PXF.way3(q, u, Dd, k0, mu, t, 6 * dK2, L=0.0)
    assert np.all(ef6 >= ef * (1 - 1e-14)) and np.all(eh6 >= eh * (1 - 1e-14))
    return dict(monotone='way 3 (f, h) nondecreasing in its 7 ingredients over %d random inputs' % n,
                neg_offdiag='k_(gamma par) without its off-diagonal: rejected at %d of %d (must be > 0)' % (bad, n),
                evaluator_lines='way 3 equals levelM_dz 369-405 (progx.way3, DD2 = d_K^2, L = 0) to %.1e (f) and %.1e (h)'
                                % (np.abs(rf).max(), np.abs(rh).max()))


if __name__ == '__main__':
    import json
    print(json.dumps(selftest(), indent=1))
