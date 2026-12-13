"""level-3 surcharge (computed): pointwise pi_tot = (|pi^T|^2 + sum_E |pi^E|^2)^(1/2) (k-norms, frame), the recovery
constant K_rec^2 = max(4/|X|^2, 8/lambda_min(M)), M^{jk} = sum_i E_i^j E_i^k (frame), and |nabla pi^T|; the same-level
commutator coupling 2 Omega^2 |X| K_rec pi_tot (n.a)|Dn| <= 2 Omega^2 |X| K_rec pi_tot (lam aa^T + D^2/lam)/2 is added
to the bulk form of lemmaF.assemble (Sym^2 norms)."""
import numpy as np
from jets import Jet
import geom as Gm, lemmaF as LF, killing as K

def commutator_data(F, U, V, Xc, N=3, chunk=8000):
    Xj = Jet.var(2, Xc, N)
    gj, bj, E2Wj = Gm.metric_jets({k: F[k].trunc(N) for k in F}, Xj, N)
    cj = LF.c_jet(U, N)
    # pi^T as jets of order N-1: pi_mn = X^r d_r g_mn + g_rn d_m X^r + g_mr d_n X^r
    Xcomp = {0: cj, 1: None, 2: cj * bj}
    pij = {}
    for (m, n) in [(a, b) for a in range(5) for b in range(a, 5)]:
        acc = None
        def gget(a, b):
            return gj.get((min(a, b), max(a, b)))
        gmn = gget(m, n)
        if gmn is not None:
            for r in range(3):
                term = gmn.d(r) * (Xcomp[r].trunc(N - 1) if Xcomp[r] is not None else 1.0)
                acc = term if acc is None else acc + term
        for (a, b) in ((m, n), (n, m)):          # g_{r b} d_a X^r
            if a > 2:
                continue
            for r in (0, 2):
                gr = gget(r, b)
                if gr is None:
                    continue
                term = gr.trunc(N - 1) * Xcomp[r].d(a)
                acc = term if acc is None else acc + term
        if acc is not None:
            pij[(m, n)] = acc
    D = Gm.deriv_arrays(gj, N, 1)
    npts = D[0].shape[0]
    shape = U.shape
    out = {k: np.zeros(npts) for k in ('piT', 'piE2', 'lamM', 'Krec', 'dpiT')}
    cf = cj.val.ravel(); bf = bj.val.ravel(); Ef = E2Wj.val.ravel()
    # pi^T and its first derivatives as arrays
    P0 = np.zeros((npts, 5, 5)); P1 = np.zeros((npts, 5, 5, 5))
    for (m, n), J in pij.items():
        P0[:, m, n] = P0[:, n, m] = J.val.ravel()
        for c in range(3):
            d = J.deriv_value(tuple(int(c == q) for q in range(3))).ravel()
            P1[:, c, m, n] = P1[:, c, n, m] = d
    xf = Xc.ravel()
    for s0 in range(0, npts, chunk):
        sl = slice(s0, min(npts, s0 + chunk))
        G, dG = D[0][sl], D[1][sl]
        E, nX = Gm.frame(G, cf[sl], bf[sl], Ef[sl])
        Gi, Gam, low = Gm.christoffel(G, dG)
        piT = Gm.to_frame2(P0[sl], E)
        out['piT'][sl] = np.sqrt(np.sum(piT ** 2, axis=(1, 2)))
        # nabla pi^T: d_c pi_mn - Gam^r_{cm} pi_rn - Gam^r_{cn} pi_mr
        npi = P1[sl] - np.einsum('prcm,prn->pcmn', Gam, P0[sl]) - np.einsum('prcn,pmr->pcmn', Gam, P0[sl])
        npif = np.einsum('pcmn,pAc,pBm,pCn->pABC', npi, E, E, E)
        out['dpiT'][sl] = np.sqrt(np.sum(npif ** 2, axis=(1, 2, 3)))
        PE = K.pi_E(G, dG, E, xf[sl], 0.0, 0.0)
        out['piE2'][sl] = sum(np.sum(PE[k] ** 2, axis=(1, 2)) for k in ('13', '14', '23', '24'))
        vecs = np.stack([PE[k + '_vec'][:, 2:] for k in ('12', '34', '13', '14', '23', '24')], 1)   # [p, i, j]
        # frame components of E_i in e_2..e_4: use contravariant components: E^A = eta^{AA} g(E, e_A)
        M = np.einsum('pij,pik->pjk', vecs, vecs)
        out['lamM'][sl] = np.linalg.eigvalsh(M)[:, 0]
        out['Krec'][sl] = np.sqrt(np.maximum(4 / nX ** 2, 8 / out['lamM'][sl]))
    out['pitot'] = np.sqrt(out['piT'] ** 2 + out['piE2'])
    return out

def add_comm(B, geo, cd, lam=1.0):
    O2, nX = geo['O2'], geo['nX']
    a = np.array([0.5, 0.5, 0, 0, 0]); D2 = np.diag([0.5, 0.5, 1, 1, 0])
    form = 0.5 * (lam * np.outer(a, a) + D2 / lam)
    coef = 2 * O2 * nX * cd['Krec'] * cd['pitot']
    return B + coef[:, None, None] * form[None]
