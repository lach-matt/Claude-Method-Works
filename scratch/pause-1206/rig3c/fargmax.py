"""float |R^| on RIG-S1's node set dA2 (seed 1): where is the maximum?"""
import sys, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL
seed = int(sys.argv[1]); nd = sys.argv[2]
Z = np.load(CL.APP[seed]); Cd = {k: Z[k] for k in Z.files}
g = np.load('../rig/%s/grid.npz' % nd); tg, sg, xg = g['tg'], g['sg'], g['xg']
best = []
for i, t in enumerate(tg):
    Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, np.array([t]), sg, xg, 2)
    gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
    Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); c = 0.5 * (1 - 1 / U.ravel() ** 2)
    E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel())
    nf = np.sqrt((GE.to_frame4(Rdn, E) ** 2).reshape(len(c), -1).sum(axis=1)).reshape(len(sg), len(xg))
    j, k = np.unravel_index(np.argmax(nf), nf.shape)
    best.append((nf[j, k], t, sg[j], xg[k], float(CL.CHART.u_of_t(t))))
best.sort(reverse=True)
for r in best[:6]: print('|R^| %.4f at t %.5f s %.5f x %.6f (u %.4f)' % r)
print('profile over t (max over s, x):', ' '.join('%.2f' % r[0] for r in sorted(best, key=lambda r: r[1])))
