"""WP-CPL validation float (FLOAT): the text's exact bulk matrix 2 Omega^2 (b_kl) of def:tl5-hf-blocks at points, built
independently of cpl.py: the geometry (metric jets, Christoffels, Riemann, the frame, pi = L_T g, omega_i(F_M) and the
divergences of L and Lb) is lemmaF.pointwise's real-chart float code (S/g0, copied), and the 90 x 90 form is assembled
here term by term from rem:tl5-hf-blocks in the variables (D_0..D_4 Psi, Psi), then moved to (w+, w-, xi_par, Psi).
WP-Z (2026-12-12): the weights z, zb are functions of (u, v) only, built on the seed radius R_s(u, v) of lem:tl5-seed
(sources.seed, the float evaluator's own); then b d_x zb = 0 and div Z is the remark's formula exactly.  WEIGHTS='approx'
(or WPZ_WEIGHTS=approx) gives WP-CPL's x-dependent weights on the approximant's R, kept as the negative control.
usage: python3 bfloat.py SEED t,s,x[;t,s,x...] CASES   (prints JSON)"""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
G0 = os.path.join(HERE, '..', 'ref', 'mex', 'g0')
sys.path.insert(0, G0)
import sources as S, geom as Gm
from jets import Jet
import lemmaF as LF

WEIGHTS = os.environ.get('WPZ_WEIGHTS', 'seed')
APP = {1: 'appC_R528_264_40_48.npz', 2: 'appC2_R528_264_40_48.npz'}
CASEKEY = {'A': '-2.00', 'S': '-1.10'}


def par_of(case):
    seed = int(case[0])
    d = json.load(open(os.path.join(HERE, 'ref', 'final3_s%d.json' % seed)))
    return [float(v) for v in d[CASEKEY[case[1]]]['par']]


def geometry(seed, pts, N=2):
    """per point: E, nX, O2, c, b, pif (frame pi_MN), om[A, i] = g(D_{F_A} E0, F_i), Rf, Ricf, divL, divLb, R, R_u, R_v, R_x"""
    Zc = np.load(os.path.join(G0, APP[seed])); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
    out = []
    for (t, s, x) in pts:
        F, U, V, X3 = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, np.array([t]), np.array([s]), np.array([x]), N)
        Xj = Jet.var(2, X3, N)
        gj, bj, E2Wj = Gm.metric_jets({k: F[k].trunc(N) for k in F}, Xj, N)
        cj = LF.c_jet(U, N)
        lsg = (2 * E2Wj).log() + 0.5 * (gj[(2, 2)] * gj[(3, 3)] * gj[(4, 4)]).log()
        divL = lsg.d(1).val.ravel()[0]
        divLb = (lsg.d(0).val + bj.d(2).val + bj.val * lsg.d(2).val).ravel()[0]
        D = Gm.deriv_arrays(gj, N, 2)
        G, dG, ddG = D[0], D[1], D[2]
        Gi, Gam, Rdn, dGam = Gm.riemann(G, dG, ddG)
        c = cj.val.ravel(); b = bj.val.ravel(); E2W = E2Wj.val.ravel()
        E, nX = Gm.frame(G, c, b, E2W)
        Rf = Gm.to_frame4(Rdn, E)
        eta = np.diag(Gm.ETA)
        Ricf = np.einsum('pCACB,C->pAB', Rf, eta)
        Xx = cj * bj
        Xs = np.array([[c[0], 1.0, Xx.val.ravel()[0], 0, 0]])
        dX = np.zeros((1, 5, 5))
        for k in range(3):
            dX[:, k, 0] = cj.d(k).val.ravel(); dX[:, k, 2] = Xx.d(k).val.ravel()
        nab = dX + np.einsum('prmc,pc->pmr', Gam, Xs)
        nab_dn = np.einsum('pmr,prs->pms', nab, G)
        pi = nab_dn + np.swapaxes(nab_dn, 1, 2)
        pif = Gm.to_frame2(pi, E)
        dnX2 = -2 * np.einsum('pms,ps->pm', nab_dn, Xs)
        dnX = dnX2 / (2 * nX[:, None])
        nab_e0 = nab / nX[:, None, None] - np.einsum('pr,pm->pmr', Xs, dnX) / nX[:, None, None] ** 2
        om = np.einsum('pAm,pmr,prs,pis->pAi', E, nab_e0, G, E)
        R = F['R']
        Rs = S.seed(U, V, X3, N)['R']
        trG = np.einsum('mmc->c', Gam[0])                                # Gamma^m_(m c)
        out.append(dict(Rs=Rs.val.ravel()[0], Rsu=Rs.d(0).val.ravel()[0], Rsv=Rs.d(1).val.ravel()[0],
                        Rsx=Rs.d(2).val.ravel()[0], trG=trG, bx=bj.d(2).val.ravel()[0],E=E[0], nX=nX[0], O2=E2W[0], c=c[0], b=b[0], pif=pif[0], om=om[0], Rf=Rf[0], Ricf=Ricf[0],
                        divL=divL, divLb=divLb, U=U.ravel()[0], V=V.ravel()[0], R=R.val.ravel()[0],
                        Ru=R.d(0).val.ravel()[0], Rv=R.d(1).val.ravel()[0], Rx=R.d(2).val.ravel()[0]))
    return out


def weights(g, par, weights=None):
    """z, zb and their derivatives (d_v z, d_u zb, d_x zb) at the point: on the seed radius (WP-Z) or the approximant's R"""
    k_i, k_o, e_i, e_o, l_v, l_u = par
    w = weights or WEIGHTS
    if w == 'seed':
        R, Ru, Rv, Rx = g['Rs'], g['Rsu'], g['Rsv'], g['Rsx']
    elif w == 'approx':
        R, Ru, Rv, Rx = g['R'], g['Ru'], g['Rv'], g['Rx']
    else:
        raise ValueError('weights must be seed or approx')
    z = np.exp(k_i) * R ** (-e_i) * np.exp(-l_v * (g['V'] - 0.5))
    zb = np.exp(k_o) * R ** (-e_o) * np.exp(-l_u * (g['U'] + 10))
    return z, zb, z * (-e_i * Rv / R - l_v), zb * (-e_o * Ru / R - l_u), zb * (-e_o * Rx / R)


def divz(g, par, wts=None):
    """(the remark's formula, the covariant divergence d_mu Z^mu + Gamma^mu_(mu nu) Z^nu from the Christoffels, b d_x zb)
    of Z = zb e3 + z e4 = (zb, z, zb b, 0, 0) in (u, v, x, ., .)"""
    z, zb, dvz, duzb, dxzb = _w(g, par, wts)
    rem = z * g['divL'] + zb * g['divLb'] + dvz + duzb
    Z = np.array([zb, z, zb * g['b'], 0.0, 0.0])
    cov = duzb + dvz + dxzb * g['b'] + zb * g['bx'] + float(np.dot(g['trG'], Z))
    return rem, cov, g['b'] * dxzb


_w = weights


def blocks(g, par, xterm=True, weights=None):
    """the 90 x 90 symmetric matrix of B_p in (w+, w-, xi_1..3, Psi) and 2 Omega^2 (b_kl); xterm adds b d_x zb to the
    remark's div Z (the covariant divergence; zero for the (u, v) weights)"""
    eta = np.diag(Gm.ETA)
    Rcal, Cs = Gm.sym_ops(g['Rf'][None], g['Ricf'][None])
    Rcal = Rcal[0]; Cs = [C[0] for C in Cs]
    Dm = [np.array(d) for d in Gm.DMAT]
    nT = g['nX']; O = np.sqrt(g['O2']); sc = np.sqrt(g['c']); om = g['om']
    pup = g['pif'] * eta[:, None] * eta[None, :]
    trp = np.sum(np.diag(g['pif']) * eta)
    Smn = -0.5 * (pup - 0.5 * trp * np.diag(eta))
    I = np.eye(15)
    K = np.zeros((6, 6, 15, 15))
    for M in range(5):
        for N_ in range(5):
            K[M, N_] += Smn[M, N_] * I
    K[0, 5] += 2 * nT * Rcal
    K[1, 5] += -nT * Cs[1]
    for j in (2, 3, 4):
        K[j, 5] += -nT * Cs[j]
    DV = lambda w: sum(w[i - 1] * Dm[i - 1] for i in range(1, 5))
    for M in range(5):
        K[M, 0] += -nT * eta[M] * DV(om[M, 1:])
        K[M, M] += 0.5 * nT * eta[M] * DV(om[0, 1:])
    z, zb, dvz, duzb, dxzb = _w(g, par, weights)
    K[5, 0] += 2 * (z * sc * O + zb * O / sc) * I
    K[5, 1] += 2 * (z * sc * O - zb * O / sc) * I
    om4 = sc * O * (om[0, 1:] + om[1, 1:]); om3 = (O / sc) * (om[0, 1:] - om[1, 1:])
    divZ = z * g['divL'] + zb * g['divLb'] + dvz + duzb
    if xterm:
        divZ += g['b'] * dxzb                                            # b d_x zb: zero for the (u, v) weights
    K[5, 5] += DV(z * om4 + zb * om3) + divZ * I
    KY = K.transpose(0, 2, 1, 3).reshape(90, 90)
    Tm = np.zeros((5, 5)); Tm[0, 0] = Tm[0, 1] = Tm[1, 0] = 0.5; Tm[1, 1] = -0.5
    Tm[2, 2] = Tm[3, 3] = Tm[4, 4] = 1.0
    Tf = np.zeros((90, 90)); Tf[:75, :75] = np.kron(Tm, I); Tf[75:, 75:] = I
    Mx = Tf.T @ KY @ Tf
    Mx = 0.5 * (Mx + Mx.T)
    sl = [slice(0, 15), slice(15, 30), slice(30, 75), slice(75, 90)]
    Bk = np.zeros((4, 4))
    for k in range(4):
        for l in range(k, 4):
            blk = Mx[sl[k], sl[l]]
            Bk[k, l] = np.linalg.eigvalsh(blk)[-1] if k == l else np.linalg.norm(blk, 2)
    Bk = 2 * g['O2'] * Bk
    return Bk, dict(z=z, zb=zb, divZ=divZ, O2=g['O2'], c=g['c'], nT=nT)


def run(seed, pts, cases, weights=None):
    geo = geometry(seed, pts)
    res = []
    for g in geo:
        r = {}
        for case in cases:
            Bk, aux = blocks(g, par_of(case), weights=weights)
            for k in range(4):
                for l in range(k, 4):
                    r['B_%d_%d_%s' % (k, l, case)] = float(Bk[k, l])
            Bk0, _ = blocks(g, par_of(case), xterm=False, weights=weights)
            r['B_3_3_noxterm_%s' % case] = float(Bk0[3, 3])
            r['Eo_3_%s' % case] = float(2 * aux['O2'] * aux['zb']); r['Ei_3_%s' % case] = float(2 * aux['O2'] * aux['z'])
        r['sqcO3'] = float(np.sqrt(g['c']) * g['O2'] ** 1.5); r['T'] = float(g['nX'])
        res.append(r)
    return res


if __name__ == '__main__':
    seed = int(sys.argv[1])
    pts = [tuple(float(v) for v in p.split(',')) for p in sys.argv[2].split(';')]
    cases = sys.argv[3].split(',')
    print(json.dumps(run(seed, pts, cases)))
