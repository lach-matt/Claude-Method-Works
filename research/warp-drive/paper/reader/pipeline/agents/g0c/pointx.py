"""G0c (computed): pointwise background quantities that P-HF's constants need beyond G0's lemmaF.pointwise, on the
48 x 37 x 15 grid of G0b: P, Q, zeta, b, R, x; |D d_v|, |D d_u| (frame norms of the (1,1)-tensors D d_u, D d_v);
|D T|, div T; ||omega||_op (D_V E0 = sum_i omega_i(V) F_i), frak d = 4 ||omega||_op (rho(sum w_i D_i) = 4 |w|,
computed); ||C_.0||, ||C_.1||, ||Rcal|| (operator norms on Sym^2), |Riem|."""
import sys, numpy as np
sys.path.insert(0, '../g0')
import geom as Gm, lemmaF as LF
from jets import Jet

def extra(F, U, V, Xc, chunk=6000):
    N = 2
    Xj = Jet.var(2, Xc, N)
    gj, bj, E2Wj = Gm.metric_jets({k: F[k].trunc(N) for k in F}, Xj, N)
    cj = LF.c_jet(U, N)
    D = Gm.deriv_arrays(gj, N, 2)
    npts = D[0].shape[0]
    x = Xc.ravel(); R = F['R'].val.ravel(); m = F['m'].val.ravel(); n = F['n'].val.ravel(); s = F['s'].val.ravel()
    P = (2 * (1 + x) * m - (1 - x) * n) / 3; Q = (2 * (1 - x) * n - (1 + x) * m) / 3
    out = dict(x=x, R=R, P=P, Q=Q, s=s, b=(1 - x * x) * s, e2z=R ** 2 * np.exp(-2 * (P + Q)) / (4 * (1 - x * x)))
    for k in ('Ddv', 'Ddu', 'DT', 'divT', 'omop', 'C0', 'C1', 'Rc', 'HS'):
        out[k] = np.zeros(npts)
    Xvec = np.zeros((npts, 5)); dX = np.zeros((npts, 5, 5))
    Xvec[:, 0] = cj.val.ravel(); Xvec[:, 1] = 1.0; Xvec[:, 2] = (cj * bj).val.ravel()
    for k in range(3):
        dX[:, k, 0] = cj.d(k).val.ravel(); dX[:, k, 2] = (cj * bj).d(k).val.ravel()
    cf, bf, Ef = cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel()
    eta = np.diag(Gm.ETA)
    for s0 in range(0, npts, chunk):
        sl = slice(s0, min(npts, s0 + chunk))
        G, dG, ddG = D[0][sl], D[1][sl], D[2][sl]
        Gi, Gam, Rdn, dGam = Gm.riemann(G, dG, ddG)
        E, nX = Gm.frame(G, cf[sl], bf[sl], Ef[sl])
        Einv = np.linalg.inv(E)                     # columns: coframe; E[p, A, mu] e_A^mu ; Einv[p, mu, A]
        # (1,1)-tensor frame norm: T^rho_mu -> T_A^B = e_A^mu T^rho_mu theta^B_rho, theta = Einv^T
        def n11(Tmr):   # Tmr[p, mu, rho]
            f = np.einsum('pAm,pmr,prB->pAB', E, Tmr, Einv)
            return np.sqrt(np.sum(f ** 2, axis=(1, 2)))
        out['Ddv'][sl] = n11(Gam[:, :, :, 1].transpose(0, 2, 1))    # (D_mu d_v)^rho = Gam^rho_{mu v}
        out['Ddu'][sl] = n11(Gam[:, :, :, 0].transpose(0, 2, 1))
        nab = dX[sl] + np.einsum('prmc,pc->pmr', Gam, Xvec[sl])         # (nabla_mu T)^rho
        out['DT'][sl] = n11(nab); out['divT'][sl] = np.einsum('pmm->p', nab)
        nab_dn = np.einsum('pmr,prs->pms', nab, G)
        dnX = -2 * np.einsum('pms,ps->pm', nab_dn, Xvec[sl]) / (2 * nX[:, None])
        nab_e0 = nab / nX[:, None, None] - np.einsum('pr,pm->pmr', Xvec[sl], dnX) / nX[:, None, None] ** 2
        om = np.einsum('pAm,pmr,prs,pis->pAi', E, nab_e0, G, E)[:, :, 1:]
        out['omop'][sl] = np.linalg.norm(om, ord=2, axis=(1, 2))
        Rf = Gm.to_frame4(Rdn, E); Ricf = np.einsum('pCACB,C->pAB', Rf, eta)
        out['HS'][sl] = np.sqrt(np.sum(Rf ** 2, axis=(1, 2, 3, 4)))
        Rcal, Cs = Gm.sym_ops(Rf, Ricf)
        out['Rc'][sl] = Gm.opnorm(Rcal)
        out['C0'][sl] = np.sqrt(np.linalg.eigvalsh(sum(np.einsum('pji,pjk->pik', C, C) for C in Cs))[:, -1])
        C1s = []
        for A in range(5):
            Rc = Rf[:, :, :, A, 1] * eta[None, :, None]
            Lc = -(np.einsum('pCM,kCN->pkMN', Rc, Gm._EB) + np.einsum('pCN,kMC->pkMN', Rc, Gm._EB))
            C1s.append(np.einsum('jMN,pkMN->pjk', Gm._EB, Lc))
        out['C1'][sl] = np.sqrt(np.linalg.eigvalsh(sum(np.einsum('pji,pjk->pik', C, C) for C in C1s))[:, -1])
    out['frakd'] = 4 * out['omop']
    return out
