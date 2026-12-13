"""W-DEC: PORT-B's zeroth-order integrand split into its u0-independent ingredients, and the integrand rebuilt from them
in floats at any choice of (u0, t = y0h mu^2, L0) and with the evaluator's two upper forms switchable.

ingredients(F, Xt, Ut, Vt, T2b, par): the same expressions as pb/cs.py cell_terms and pb/cs3.py cell_terms (S/portb,
md5 as pb_md5_src.txt), returned as upper bounds per box (on degenerate boxes these are thin enclosures of point values):
    kg (k_gamma), t3 (k_gamma - k~_gamma), lamk (3 x lambda_i k_par), onepc (1 + c/kap'), k0 (k_0^j), k2p (k2'), Dd
    (|D d_gamma|, tier 2), zf (frak z, tier 2 Gram bound), dK2, sdz (d_K^2 + |D T|^2), iR3, and the form pieces DU2, RXX,
    BR2, D2, VQ, M11, M22, and DT (|D T|, tier 2).
integrand(G, u0, mu, t, L0=0, DD2=None, Dd=None): R^-3 min(way 1, way 2, way 3) for f and h, in floats, exactly the
    algebra of cs.cell_terms (A, B1, B2f, B2h) and cs3.way3 (alpha = u0 + 4 Dd + L0, beta = 1/u0); DD2 replaces d_K^2 (in z_theta
    and in d_K^2 + |D T|^2 as DD2 + |DT|^2), Dd replaces |D d_gamma| (the evaluator's triangle form).
Every number from integrand() is FLOAT (a reconstruction for the decomposition); the PROVED values stay PORT-B's."""
import math
import numpy as np
import pw, rnew as RN

SH_THS = (0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995)


def ingredients(F, Xt, Ut, Vt, T2b, par):
    ar = RN.ArRig
    S = pw.smooth(F, Xt, Ut, ar)
    n = np.size(T2b['Ddg'][0])
    U_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.upper(), float), (n,)))
    L_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.lower(), float), (n,)))
    k = ar.K(1, 100)
    Rr = S['R']; O2 = S['Om2']; c = S['c']; ic = S['ic']
    iO2 = ar.recip(O2)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    lR = __import__('wz').logR(Rr, Ut, Vt)        # WP-Z: weights on the seed radius R_s(u, v)
    z = (lR * (-e_i) + (Vt + (-0.5)) * (-l_v) + k_i).exp()
    zb = (lR * (-e_o) + (Ut + 10.0) * (-l_u) + k_o).exp()
    k0 = iO2 * ar.recip((zb + k * z) * 2.0)
    k2p = iO2 * 50.0
    kg = S['kgam']
    b2G = S['b2G']
    RXX = Rr * Rr * ar.recip((S['P'] + S['Q']).exp() * (S['P'] + S['Q']).exp())
    DU2 = O2 * ic * 2.0 + b2G
    BR2 = b2G * RXX
    D2 = O2 * ic * RXX * 2.0
    VQ = O2 * c * 2.0
    M11 = Rr * Rr * (S['P'] * 2.0).exp(); M22 = Rr * Rr * (S['Q'] * 2.0).exp()
    kpar = S['kpar']
    out = dict(kg=U_(kg), kg_lo=L_(kg), t3=np.maximum(U_(S['k1_terms'][2]), 0.0), lamk=np.array([U_(lt * kpar) for lt in S['lam_terms']]),
               onepc=U_(c * 100.0 + 1.0), k0=U_(k0), k2p=U_(k2p), iR3=U_(S['iR3']), c=U_(c), O2=U_(O2), R=U_(Rr),
               DU2=U_(DU2), RXX=U_(RXX), BR2=U_(BR2), D2=U_(D2), VQ=U_(VQ), M11=U_(M11), M22=U_(M22),
               DU2_lo=L_(DU2), RXX_lo=L_(RXX), BR2_lo=L_(BR2), D2_lo=L_(D2), VQ_lo=L_(VQ), M11_lo=L_(M11), M22_lo=L_(M22))
    out['Dd'] = np.ravel(np.broadcast_to(np.asarray(T2b['Ddg'][0], float), (n,)))
    out['zf'] = np.ravel(np.broadcast_to(np.asarray(T2b['zfr'][0], float), (n,)))
    out['dK2'] = np.ravel(np.broadcast_to(np.asarray(T2b['dK2'][0], float), (n,)))
    out['sdz'] = np.ravel(np.broadcast_to(np.asarray(T2b['sumDZ2'][0], float), (n,)))
    out['DT'] = np.ravel(np.broadcast_to(np.asarray(T2b['DT'][0], float), (n,)))
    out['DZmax'] = np.ravel(np.broadcast_to(np.asarray(T2b['DZmax'][0], float), (n,))) if 'DZmax' in T2b else np.full(n, np.nan)
    return out


def u0_rule(G, rule, mu, Z0=6.7):
    """PORT-B's rules (cs.py), floats"""
    if rule == 'A':
        return np.sqrt(G['kg'] / G['k0'])
    if rule == 'B':
        return np.sqrt(G['kg'] / (G['k2p'] * 6.0 * mu * Z0 * Z0))
    return np.sqrt(G['kg'] / ((G['k2p'] * 6.0 + G['k0'] * 7.0) * mu * Z0 * Z0))


def kgp(b11, off2, l22):
    T = b11 + l22
    return T / 2 + np.sqrt(np.maximum((b11 - l22) ** 2 / 4 + np.maximum(off2, 0.0), 0.0))


def way3(G, u0, mu, t, L0=0.0, DD2=None, Dd=None, ths=SH_THS):
    Dd = G['Dd'] if Dd is None else Dd
    dK2 = G['dK2'] if DD2 is None else DD2
    sdz = G['sdz'] if DD2 is None else DD2 + np.maximum(G['sdz'] - G['dK2'], 0.0)
    al = u0 + 4 * Dd + L0; be = 1.0 / u0
    bkg = G['kg'] * be; bt3 = G['t3'] * be; alk = al * G['lamk'].max(axis=0); akt = al * G['onepc']; ak0 = al * G['k0']
    bf = bh = None
    for th in ths:
        lk = mu / th * alk
        zt = 4 * mu / (1 - th) * dK2 * ak0
        k1 = np.maximum(kgp(bkg, bt3 * lk, lk), zt)
        kf = mu * np.maximum(np.maximum(alk, akt) / th, 4 / (1 - th) * sdz * ak0)
        kh = np.maximum(kgp(t * bkg, t * bt3 * lk, lk), t * ak0 + zt)
        mf = np.maximum(k1, kf); mh = np.maximum(k1, kh)
        bf = mf if bf is None else np.minimum(bf, mf); bh = mh if bh is None else np.minimum(bh, mh)
    return bf, bh


def ways12(G, u0, mu, t, L0=0.0, Dd=None):
    Dd = G['Dd'] if Dd is None else Dd
    u0a = u0 + 4 * Dd + L0
    A = np.maximum(u0a * G['k0'], G['kg'] / u0)
    k2j = G['k2j'] if 'k2j' in G else np.maximum(G['k0'], G['k2p'])
    z2 = G['zf'] ** 2
    B1 = G['kg'] / u0 + 6 * mu * z2 * u0a * G['k2p']
    B2f = 7 * mu * z2 * u0a * k2j
    B2h = 6 * mu * z2 * u0a * k2j + t * A
    return A, np.maximum(B1, B2f), np.maximum(B1, B2h)


def integrand(G, u0, mu, t, L0=0.0, DD2=None, Dd=None, way3_on=True):
    """(R^-3 g_f, R^-3 g_h): min over the three ways (way 3 dropped if way3_on is False)"""
    A, Bf, Bh = ways12(G, u0, mu, t, L0, Dd)
    gf = np.minimum(A, Bf); gh = np.minimum(A, Bh)
    if way3_on:
        wf, wh = way3(G, u0, mu, t, L0, DD2, Dd)
        gf = np.minimum(gf, wf); gh = np.minimum(gh, wh)
    return G['iR3'] * gf, G['iR3'] * gh


def u0_opt(G, mu, t, cc, L0=0.0, DD2=None, Dd=None, lo=-8.0, hi=8.0, n=321, refine=41):
    """the pointwise minimiser of max(g_f, cc g_h) over u0 > 0 (log grid on [e^lo, e^hi], then a local refinement): the
    evaluator's rule (levelM_dz rfn_u) applied to this integrand.  Returns (u0, gf, gh)."""
    m = np.size(G['kg'])
    best = np.full(m, np.inf); bl = np.zeros(m)
    for i in range(n):
        lu = lo + (hi - lo) * i / (n - 1)
        gf, gh = integrand(G, np.full(m, math.exp(lu)), mu, t, L0, DD2, Dd)
        o = np.maximum(gf, cc * gh); k_ = o < best; best[k_] = o[k_]; bl[k_] = lu
    st = (hi - lo) / (n - 1)
    bl0 = bl.copy()
    for i in range(refine):
        lu = bl0 + st * (i - (refine - 1) / 2) / ((refine - 1) / 2)
        gf, gh = integrand(G, np.exp(lu), mu, t, L0, DD2, Dd)
        o = np.maximum(gf, cc * gh); k_ = o < best; best[k_] = o[k_]; bl[k_] = lu[k_]
    u = np.exp(bl)
    gf, gh = integrand(G, u, mu, t, L0, DD2, Dd)
    return u, gf, gh


def form_v0w0(G, t1, t2):
    """float v0^2, w0^2 at a form (t1, t2) (pb/cs.py form_v0w0 without the rounding): t1, t2 scalars or arrays"""
    a2 = np.exp(t1); b2 = np.exp(t2)
    au = G['DU2'] / a2; du = G['RXX']; o2u = G['BR2'] / a2
    lp = (au + du) / 2 + np.sqrt(((au - du) / 2) ** 2 + o2u)
    lm = (G['D2'] / a2) / lp
    v0sq = np.maximum.reduce([lp, G['VQ'] / b2, G['M11'], G['M22']])
    w0sq = 1.0 / np.minimum.reduce([lm, G['VQ'] / b2, G['M11'], G['M22']])
    return v0sq, w0sq
