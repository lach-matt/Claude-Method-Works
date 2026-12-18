"""frame norms |nabla Z|_k of the commutation fields on an approximant (computed)"""
import numpy as np, sys
from jets import Jet
import sources as S, geom as Gm, lemmaF as LF, killing as K, evalapp as EA
Z = np.load(sys.argv[1]); ch = S.Chart(-10., -1.1, .5, 3.5)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(33), EA.nodes(25), EA.gauss(13), 2)
Xj = Jet.var(2, X, 2); gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2); D = Gm.deriv_arrays(gj, 2, 1)
cj = LF.c_jet(U, 2); G, dG = D[0], D[1]
Gi, Gam, low = Gm.christoffel(G, dG); E, nX = Gm.frame(G, cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
npts = len(nX)
def nab_norm(Zv, dZ):
    nab = dZ + np.einsum('prmc,pc->pmr', Gam, Zv)                      # (nabla_m Z)^r
    nd = np.einsum('pmr,prs->pms', nab, G)
    f = Gm.to_frame2(nd, E)
    return np.sqrt(np.sum(f ** 2, axis=(1, 2)))
Zv = np.zeros((npts, 5)); dZ = np.zeros((npts, 5, 5))
Zv[:, 0] = cj.val.ravel(); Zv[:, 1] = 1; Zv[:, 2] = (cj * bj).val.ravel()
for k in range(3):
    dZ[:, k, 0] = cj.d(k).val.ravel(); dZ[:, k, 2] = (cj * bj).d(k).val.ravel()
nT = nab_norm(Zv, dZ)
print('|nabla T|_k: max %.3f median %.3f (|T| = |X|: max %.3f)' % (nT.max(), np.median(nT), nX.max()))
Fe = K.E_fields(X.ravel(), 0.3, 1.1)
mx = 0
for name in ('13', '14', '23', '24'):
    comp, dxc, dp1, dp2 = Fe[name]
    Zv = np.zeros((npts, 5)); Zv[:, 2:] = comp.T
    dZ = np.zeros((npts, 5, 5)); dZ[:, 2, 2:] = dxc.T; dZ[:, 3, 2:] = dp1.T; dZ[:, 4, 2:] = dp2.T
    mx = max(mx, nab_norm(Zv, dZ).max())
print('|nabla E_ab|_k: max over the four mixing fields %.3f' % mx)
