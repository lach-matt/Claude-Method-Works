"""Geometry of a metric of the class, pointwise, from the fields' jets (computed, floating point).
Coordinates (u, v, x, phi1, phi2) = indices 0..4.  Metric
    g = -4 e^{2W} du dv + Gx (dx - b du)^2 + e^{2A} dphi1^2 + e^{2B} dphi2^2,
    Gx = R^2 e^{-2(P+Q)}/(4(1-x^2)), b = (1-x^2) s, e^{2A} = R^2 (1+x) e^{2P}/2, e^{2B} = R^2 (1-x) e^{2Q}/2.
Frame adapted to X = d_v + c (d_u + b d_x):  e0 = X/|X|, e1 = (d_v - c(d_u + b d_x))/|X|, e2 = d_x/sqrt(Gx),
e3 = d_phi1 e^{-A}, e4 = d_phi2 e^{-B};  |X| = 2 sqrt(c) Omega, Omega^2 = e^{2W}.
Sym^2 is given the fibre metric k = g + 2 e0 (x) e0 (Frobenius in the frame); V is the class subspace
{h_{a phi} = 0, h_{phi1 phi2} = 0} (8-dim)."""
import numpy as np
from jets import Jet

ETA = np.diag([-1.0, 1, 1, 1, 1])
SYM = [(A, B) for A in range(5) for B in range(A, 5)]                     # 15
VIDX = [k for k, (A, B) in enumerate(SYM) if (A < 3 and B < 3) or (A == B and A >= 3)]      # 8
MIX3 = [k for k, (A, B) in enumerate(SYM) if B == 3 and A < 3]
MIX4 = [k for k, (A, B) in enumerate(SYM) if B == 4 and A < 3]
_EB = np.zeros((15, 5, 5))
for _k, (_A, _B) in enumerate(SYM):
    if _A == _B:
        _EB[_k, _A, _A] = 1.0
    else:
        _EB[_k, _A, _B] = _EB[_k, _B, _A] = 1 / np.sqrt(2)


def metric_jets(F, X, N):
    """F: dict of jets R, m, n, W, s; X: jet of the coordinate x.  Returns dict (mu, nu) -> jet (mu <= nu)."""
    R, m, n, W, s = F['R'], F['m'], F['n'], F['W'], F['s']
    P = (2 * (1 + X) * m - (1 - X) * n) / 3.0
    Q = (2 * (1 - X) * n - (1 + X) * m) / 3.0
    w = 1 - X * X
    R2 = R * R
    Gx = R2 * (-2 * (P + Q)).exp() / (4 * w)
    b = w * s
    E2W = (2 * W).exp()
    g = {(0, 0): Gx * b * b, (0, 1): -2 * E2W, (0, 2): -1 * Gx * b, (2, 2): Gx,
         (3, 3): R2 * (1 + X) * (2 * P).exp() / 2, (4, 4): R2 * (1 - X) * (2 * Q).exp() / 2}
    return g, b, E2W


def deriv_arrays(gj, N, order):
    """arrays of the metric and its coordinate derivatives up to `order` (<= N): D[k] has shape (Npts, 5,..,5 (k), 5, 5)
    with derivative indices first (indices 3, 4 zero by T^2 invariance)."""
    from jets import basis
    shape = next(iter(gj.values())).c.shape[1:]
    npts = int(np.prod(shape))
    import itertools
    out = []
    for k in range(order + 1):
        arr = np.zeros((npts,) + (5,) * k + (5, 5))
        for dirs in itertools.product(range(3), repeat=k):
            a = [0, 0, 0]
            for d_ in dirs:
                a[d_] += 1
            for (mu, nu), J in gj.items():
                val = J.deriv_value(tuple(a)).reshape(npts)
                arr[(slice(None),) + dirs + (mu, nu)] = val
                arr[(slice(None),) + dirs + (nu, mu)] = val
        out.append(arr)
    return out


def christoffel(G, dG):
    Gi = np.linalg.inv(G)
    low = 0.5 * (np.einsum('pmsn->psmn', dG) + np.einsum('pnsm->psmn', dG) - dG)   # low[p, s, m, n] = Gamma_{s m n}
    # careful: dG[p, c, a, b] = d_c g_ab ; Gamma_{s m n} = 1/2 (d_m g_sn + d_n g_sm - d_s g_mn)
    low = 0.5 * (np.einsum('pmsn->psmn', dG) + np.einsum('pnsm->psmn', dG) - dG)
    Gam = np.einsum('prs,psmn->prmn', Gi, low)
    return Gi, Gam, low


def riemann(G, dG, ddG):
    """R^r_{s m n} = d_m Gam^r_{n s} - d_n Gam^r_{m s} + Gam^r_{m l} Gam^l_{n s} - Gam^r_{n l} Gam^l_{m s};
    returns Gi, Gam, Riem_down[p, a, b, c, d] = g_{a r} R^r_{b c d}"""
    Gi, Gam, low = christoffel(G, dG)
    # d_c Gamma_{s m n}
    dlow = 0.5 * (np.einsum('pcmsn->pcsmn', ddG) + np.einsum('pcnsm->pcsmn', ddG) - ddG)
    dGi = -np.einsum('pab,pcbd,pde->pcae', Gi, dG, Gi)
    dGam = np.einsum('pcrs,psmn->pcrmn', dGi, low) + np.einsum('prs,pcsmn->pcrmn', Gi, dlow)
    # dGam[p, c, r, m, n] = d_c Gam^r_{m n}
    Rup = (np.einsum('pmrns->prsmn', dGam) - np.einsum('pnrms->prsmn', dGam)
           + np.einsum('prml,plns->prsmn', Gam, Gam) - np.einsum('prnl,plms->prsmn', Gam, Gam))
    Rdn = np.einsum('par,prbcd->pabcd', G, Rup)
    return Gi, Gam, Rdn, dGam


def frame(G, c, b, E2W):
    """frame rows e_A^mu (Npts, 5, 5)"""
    npts = G.shape[0]
    nX = 2 * np.sqrt(c * E2W)
    E = np.zeros((npts, 5, 5))
    E[:, 0, 0] = c / nX; E[:, 0, 1] = 1 / nX; E[:, 0, 2] = c * b / nX
    E[:, 1, 0] = -c / nX; E[:, 1, 1] = 1 / nX; E[:, 1, 2] = -c * b / nX
    E[:, 2, 2] = 1 / np.sqrt(G[:, 2, 2])
    E[:, 3, 3] = 1 / np.sqrt(G[:, 3, 3])
    E[:, 4, 4] = 1 / np.sqrt(G[:, 4, 4])
    return E, nX


def to_frame4(T, E):
    return np.einsum('pabcd,pAa,pBb,pCc,pDd->pABCD', T, E, E, E, E, optimize=True)


def to_frame2(T, E):
    return np.einsum('pab,pAa,pBb->pAB', T, E, E)


def sym_ops(Rf, Ricf):
    """matrices on Sym^2 (15 x 15, orthonormal basis for k) of
       Rcal h = Riem.h - (Ric o h + h o Ric)/2,   C_{A0} h = [nabla_A, nabla_0] h  (A = 0..4)
    from frame components Rf[p, A, B, C, D] = R(e_A, e_B, e_C, e_D) (all indices down) and Ricf."""
    eta = np.diag(ETA)
    # (Riem.h)_{MN} = sum_{CD} R_{MCND} eta_C eta_D h_{CD}
    Rme = Rf * eta[None, None, :, None, None] * eta[None, None, None, None, :]
    # action on basis elements
    Lr = np.einsum('pMCND,kCD->pkMN', Rme, _EB)
    Ric_e = Ricf * eta[None, None, :]                     # Ric_M^C
    Lr = Lr - 0.5 * (np.einsum('pMC,kCN->pkMN', Ric_e, _EB) + np.einsum('kMC,pCN->pkMN', _EB, Ric_e.transpose(0, 2, 1)))
    Rcal = np.einsum('jMN,pkMN->pjk', _EB, Lr)
    Cs = []
    for A in range(5):
        # (C_{A0} h)_{MN} = - sum_C eta_C (R_{C M A 0} h_{C N} + R_{C N A 0} h_{M C})
        Rc = Rf[:, :, :, A, 0] * eta[None, :, None]       # [p, C, M]
        Lc = -(np.einsum('pCM,kCN->pkMN', Rc, _EB) + np.einsum('pCN,kMC->pkMN', Rc, _EB))
        Cs.append(np.einsum('jMN,pkMN->pjk', _EB, Lc))
    return Rcal, Cs


def D_matrices():
    """D_i(A, B) = 4 sum_nu (A_{i nu} B_{0 nu} + A_{0 nu} B_{i nu}) as symmetric 15 x 15 matrices, i = 1..4"""
    out = []
    for i in range(1, 5):
        M = np.zeros((15, 15))
        for j in range(15):
            for k in range(15):
                A, B = _EB[j], _EB[k]
                M[j, k] = 4 * (A[i] @ B[0] + A[0] @ B[i])
        out.append(0.5 * (M + M.T))
    return out


DMAT = D_matrices()


def opnorm(M):
    """spectral norm of stacked matrices"""
    return np.linalg.norm(M, ord=2, axis=(-2, -1))


def symeig_absmax(M):
    ev = np.linalg.eigvalsh(0.5 * (M + np.swapaxes(M, -1, -2)))
    return np.max(np.abs(ev), axis=-1)


def symeig_max(M):
    ev = np.linalg.eigvalsh(0.5 * (M + np.swapaxes(M, -1, -2)))
    return ev[..., -1]
