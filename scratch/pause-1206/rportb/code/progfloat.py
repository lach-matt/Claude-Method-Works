"""RIG-S3-A2: the program's float geometry at points (binary64, no enclosure), for validating the enclosures of the
Christoffel-level items against the program's own code: g0's approximant and geom.py (metric, Christoffels and their
derivatives, Riemann, the frame of pointx.extra), with the rotation fields K_ab written out in the real coordinates
(x, phi1, phi2) of the program, X1 = r1 cos phi1, X2 = r1 sin phi1, X3 = r2 cos phi2, X4 = r2 sin phi2,
r1^2 = (1 + x)/2, r2^2 = (1 - x)/2 (def:tl5-hf-fields 87:3977), and their covariant derivatives formed there:
    (D K)_mu^nu = d_mu K^nu + Gam^nu_(mu l) K^l,
    (D^2 K)_(r mu)^nu = d_r (D K)_mu^nu + Gam^nu_(r l) (D K)_mu^l - Gam^l_(r mu) (D K)_l^nu,
the partial derivatives of K's components by central differences (h = 1e-5, 1e-4), frame norms in the frame e_A of
pointx (k-orthonormal).  An independent route to the same numbers as che.py's chart (which works in (z, zb, phi2))."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('g0', 'g0c'):
    p = os.path.join(HERE, '..', d)
    if p not in sys.path: sys.path.insert(0, p)
import sources as S0, geom as Gm, lemmaF as LF
from jets import Jet

APP = {1: os.path.join(HERE, '..', 'g0', 'appC_R528_264_40_48.npz'), 2: os.path.join(HERE, '..', 'g0', 'appC2_R528_264_40_48.npz')}
_Z = {}


def geom_points(tg, sg, xg, seed):
    """tensor grid (tg, sg, xg) -> dict of flat arrays over the points (t-major): x, R, P, Q, c, b, G, Gam, dGam, E, Einv,
    Rdn (Riemann, all down, coordinates), Rf (frame), Ricf, T (vector), dT[p, k, nu] = d_k T^nu, ddT[p, k, l, nu]"""
    if seed not in _Z:
        Z = np.load(APP[seed]); _Z[seed] = {k: Z[k] for k in Z.files}
    ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    N = 3
    F, U3, V3, X3 = S0.approx_from_cheb(_Z[seed], ch, np.asarray(tg, float), np.asarray(sg, float), np.asarray(xg, float), N)
    Xj = Jet.var(2, X3, N)
    gj, bj, E2Wj = Gm.metric_jets({k: F[k].trunc(N) for k in F}, Xj, N)
    cj = LF.c_jet(U3, N)
    D = Gm.deriv_arrays(gj, N, 2)
    G, dG, ddG = D
    Gi, Gam, Rdn, dGam = Gm.riemann(G, dG, ddG)
    cf, bf, Ef = cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel()
    E, nX = Gm.frame(G, cf, bf, Ef)
    Einv = np.linalg.inv(E)
    Rf = Gm.to_frame4(Rdn, E)
    Ricf = np.einsum('pCACB,C->pAB', Rf, np.diag(Gm.ETA))
    x = X3.ravel(); R = F['R'].val.ravel(); m = F['m'].val.ravel(); n = F['n'].val.ravel()
    P = (2 * (1 + x) * m - (1 - x) * n) / 3; Q = (2 * (1 - x) * n - (1 + x) * m) / 3
    npts = len(x)
    T = np.zeros((npts, 5)); T[:, 0] = cf; T[:, 1] = 1.0; T[:, 2] = (cj * bj).val.ravel()
    dT = np.zeros((npts, 5, 5)); ddT = np.zeros((npts, 5, 5, 5))
    cb = cj * bj
    for k in range(3):
        dT[:, k, 0] = cj.d(k).val.ravel(); dT[:, k, 2] = cb.d(k).val.ravel()
        for l in range(3):
            ddT[:, k, l, 0] = cj.d(k).d(l).val.ravel(); ddT[:, k, l, 2] = cb.d(k).d(l).val.ravel()
    return dict(x=x, R=R, P=P, Q=Q, c=cf, b=bf, E2W=Ef, nX=nX, G=G, Gam=Gam, dGam=dGam, E=E, Einv=Einv, Rdn=Rdn, Rf=Rf,
                Ricf=Ricf, T=T, dT=dT, ddT=ddT, U=U3.ravel(), V=V3.ravel())


def _Xcoords(x, p1, p2):
    r1 = np.sqrt((1 + x) / 2); r2 = np.sqrt((1 - x) / 2)
    return np.stack([r1 * np.cos(p1), r1 * np.sin(p1), r2 * np.cos(p2), r2 * np.sin(p2)]), r1, r2


def kcomp(a, b, x, p1, p2):
    """components (K^x, K^phi1, K^phi2) of K_ab = X_a d_(X_b) - X_b d_(X_a) (1-based a < b) at (x, phi1, phi2)"""
    X, r1, r2 = _Xcoords(x, p1, p2)
    gx = np.stack([2 * X[0], 2 * X[1], -2 * X[2], -2 * X[3]])
    g1 = np.stack([-X[1] / r1 ** 2, X[0] / r1 ** 2, 0 * x, 0 * x])
    g2 = np.stack([0 * x, 0 * x, -X[3] / r2 ** 2, X[2] / r2 ** 2])
    a_, b_ = a - 1, b - 1
    return np.stack([X[a_] * g[b_] - X[b_] * g[a_] for g in (gx, g1, g2)])


def kjet(a, b, x, p1, p2, h1=1e-5, h2=1e-4):
    """K^nu (5,), d_mu K^nu (5, 5) and d_r d_mu K^nu (5, 5, 5), coordinates (u, v, x, phi1, phi2), by central differences"""
    npts = np.size(x)
    V = np.zeros((npts, 5)); dV = np.zeros((npts, 5, 5)); ddV = np.zeros((npts, 5, 5, 5))
    V[:, 2:] = kcomp(a, b, x, p1, p2).T
    def f(dx, d1, d2): return kcomp(a, b, x + dx, p1 + d1, p2 + d2).T
    steps = {2: (1, 0, 0), 3: (0, 1, 0), 4: (0, 0, 1)}
    for mu, e in steps.items():
        e = np.array(e, float)
        dV[:, mu, 2:] = (f(*(h1 * e)) - f(*(-h1 * e))) / (2 * h1)
        for r, e2 in steps.items():
            e2 = np.array(e2, float)
            ddV[:, r, mu, 2:] = (f(*(h2 * (e + e2))) - f(*(h2 * (e - e2))) - f(*(h2 * (-e + e2))) + f(*(-h2 * (e + e2)))) / (4 * h2 * h2)
    return V, dV, ddV


def cov1(g, V, dV):
    return dV + np.einsum('pnml,pl->pmn', g['Gam'], V)                     # [p, mu, nu]


def cov2(g, V, dV, ddV):
    DV = cov1(g, V, dV)
    dDV = ddV + np.einsum('prnml,pl->prmn', g['dGam'], V) + np.einsum('pnml,prl->prmn', g['Gam'], dV)
    return dDV + np.einsum('pnrl,pml->prmn', g['Gam'], DV) - np.einsum('plrm,pln->prmn', g['Gam'], DV)


def fnorm_vec(g, V):
    return np.sqrt(np.sum(np.einsum('pmA,pm->pA', g['Einv'], V) ** 2, axis=1))


def fnorm_11(g, DV):
    f = np.einsum('pAm,pmn,pnB->pAB', g['E'], DV, g['Einv'])
    return np.sqrt(np.sum(f ** 2, axis=(1, 2)))


def fnorm_21(g, DDV):
    f = np.einsum('pAr,pBm,prmn,pnC->pABC', g['E'], g['E'], DDV, g['Einv'])
    return np.sqrt(np.sum(f ** 2, axis=(1, 2, 3)))


def field_norms(g, name, p1=None, p2=None):
    """|Z|, |D Z|, |D^2 Z| at the points for Z = 'T' or 'Kab' (at angles p1, p2)"""
    if name == 'T':
        V, dV, ddV = g['T'], g['dT'], g['ddT']
    else:
        V, dV, ddV = kjet(int(name[1]), int(name[2]), g['x'], p1, p2)
    return fnorm_vec(g, V), fnorm_11(g, cov1(g, V, dV)), fnorm_21(g, cov2(g, V, dV, ddV))


def rhat_c1(g):
    """the program's ||Rcal|| and ||C_(.1)|| (pointx.extra's formulas: opnorm of Rcal on Sym^2, and the root of the
    largest eigenvalue of sum_A C_(A1)^T C_(A1))"""
    Rcal, _ = Gm.sym_ops(g['Rf'], g['Ricf'])
    eta = np.diag(Gm.ETA)
    C1s = []
    for A in range(5):
        Rc = g['Rf'][:, :, :, A, 1] * eta[None, :, None]
        Lc = -(np.einsum('pCM,kCN->pkMN', Rc, Gm._EB) + np.einsum('pCN,kMC->pkMN', Rc, Gm._EB))
        C1s.append(np.einsum('jMN,pkMN->pjk', Gm._EB, Lc))
    c1 = np.sqrt(np.linalg.eigvalsh(sum(np.einsum('pji,pjk->pik', C, C) for C in C1s))[:, -1])
    return Gm.opnorm(Rcal), c1
