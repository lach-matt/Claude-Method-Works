"""G0c (computed): the exact operator norm of the same-level principal coupling at level j (the recovery of
D^2 Psi_(I\\k) from D L_Z Psi_(I\\k) in the j terms -pi^(Z_k) . D^2 Psi_(I\\k) of eq:tl5-hf-system, lower-order terms
dropped), against j times the per-letter norm, at selected nodes.  The component index of Psi is carried unchanged,
so the operator is (m (x) 1) on letters x directions; m[W, Z, A'] = sum_AB pi^(W,AB) coef^Z_(AB,A')."""
import sys, numpy as np
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA, geom as Gm, lemmaF as LF, killing as K
from jets import Jet
seed = int(sys.argv[1]); APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[seed]
Z = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
cdb = dict(np.load('../g0/cdb_s%d.npz' % seed))
tg, sg, xg = EA.nodes(48), EA.nodes(37), EA.gauss(15)
order = np.argsort(-cdb['cs'])
picks = list(order[:3]) + list(order[[len(order) // 20, len(order) // 5]])
U3, V3, X3 = np.meshgrid(EA.nodes(48), EA.nodes(37), EA.gauss(15), indexing='ij')
eta = np.diag(Gm.ETA)
for p in picks:
    it, js, kx = np.unravel_index(p, (48, 37, 15))
    F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg[[it]], sg[[js]], xg[[kx]], 2)
    Xj = Jet.var(2, X, 2); gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2); cj = LF.c_jet(U, 2)
    D = Gm.deriv_arrays(gj, 2, 1); G, dG = D[0], D[1]
    E, nX = Gm.frame(G, cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
    Gi, Gam, low = Gm.christoffel(G, dG)
    # pi^T
    Xv = np.zeros((1, 5)); dX = np.zeros((1, 5, 5)); Xv[:, 0] = cj.val.ravel(); Xv[:, 1] = 1; Xv[:, 2] = (cj * bj).val.ravel()
    for k in range(3):
        dX[:, k, 0] = cj.d(k).val.ravel(); dX[:, k, 2] = (cj * bj).d(k).val.ravel()
    nab = dX + np.einsum('prmc,pc->pmr', Gam, Xv); nd = np.einsum('pmr,prs->pms', nab, G); piT = Gm.to_frame2(nd + nd.transpose(0, 2, 1), E)[0]
    best = None
    for ph in ((0.0, 0.0), (np.pi / 4, np.pi / 4), (0.3, 1.1)):
        PE = K.pi_E(G, dG, E, X.ravel(), *ph)
        names = ['12', '34', '13', '14', '23', '24']
        pis = [piT] + [PE[n][0] for n in names]              # letters: T, K12, K34, K13, K14, K23, K24
        vecs = np.stack([PE[n + '_vec'][0, 2:] for n in names], 0)      # (6, 3): leaf frame components of K_ab
        Mjl = vecs.T @ vecs; cab = np.linalg.solve(Mjl, vecs.T)          # (3, 6): f_j = sum_ab cab[j, ab] K_ab
        # coef^Z_(AB, A'): D^2 Psi(A, B) = sum_Z,A' coef * v_Z[A']
        coef = np.zeros((7, 5, 5, 5))
        for A in range(5):
            for B in range(5):
                if B == 0 and A != 1:
                    coef[0, A, B, A] += 1 / nX[0]
                elif B >= 2 and A != 1:
                    coef[1:, A, B, A] += cab[B - 2]
                elif B == 1 and A != 1:                  # D^2(A,1) = D^2(1,A) (+ C, dropped)
                    if A == 0:
                        coef[0, A, B, 1] += 1 / nX[0]
                    else:
                        coef[1:, A, B, 1] += cab[A - 2]
                elif A == 1 and B != 1:
                    if B == 0:
                        coef[0, A, B, 1] += 1 / nX[0]
                    else:
                        coef[1:, A, B, 1] += cab[B - 2]
                else:                                    # (1,1): D^2(0,0) - sum_j D^2(j,j) (+ L Psi - 2 R Psi, dropped)
                    coef[0, 1, 1, 0] += 1 / nX[0]
                    for jj in range(3):
                        coef[1:, 1, 1, jj + 2] -= cab[jj]
        m = np.zeros((7, 7, 5))
        for W in range(7):
            piU = pis[W] * eta[:, None] * eta[None, :]
            m[W] = np.einsum('AB,ZABa->Za', piU, coef)
        m1 = np.linalg.norm(m.reshape(7, 35), 2)
        res = [m1]
        rng = np.random.default_rng(0)
        for j in range(1, 6):
            shp = (7,) * j + (5,)
            def Aop(x):                                  # x: (Z, J1..J_{j-1}, A')
                out = 0
                for k in range(j):
                    y = np.tensordot(m, x, axes=([1, 2], [0, j]))   # (W, J1..J_{j-1})
                    out = out + np.moveaxis(y, 0, k)
                return out
            def ATop(y):                                 # y: (I1..Ij)
                out = 0
                for k in range(j):
                    yk = np.moveaxis(y, k, 0)            # (W, rest)
                    x = np.tensordot(m, yk, axes=([0], [0]))   # (Z, A', rest)
                    out = out + np.moveaxis(x, 1, -1)
                return out
            x = rng.standard_normal(shp); lam = 0
            for _ in range(60):
                x = ATop(Aop(x)); lam = np.linalg.norm(x); x /= lam
            res.append(np.sqrt(lam))
        if best is None or res[1] > best[1]:
            best = res
    m1 = best[0]
    print('node u=%.3f v=%.2f x=%.2f cs(G0b)=%.2f |m|=%.2f: exact norms j=1..5: %s; ratio to j|m|: %s; to sqrt(j)|m|: %s' %
          (U3.ravel()[p] if False else S.Chart(-10.0, -1.1, 0.5, 3.5).u_of_t(tg[it]), S.Chart(-10.0, -1.1, 0.5, 3.5).v_of_s(sg[js]), xg[kx], cdb['cs'][p], m1,
           ' '.join('%.2f' % r for r in best[1:]), ' '.join('%.2f' % (r / (j * m1)) for j, r in enumerate(best[1:], 1)),
           ' '.join('%.2f' % (r / (np.sqrt(j) * m1)) for j, r in enumerate(best[1:], 1))), flush=True)
