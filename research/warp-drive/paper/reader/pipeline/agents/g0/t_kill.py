import numpy as np
from jets import Jet
import sources as S, geom as Gm, lemmaF as LF, killing as K
u = np.array([-4., -1.3]); v = np.array([0.6, 1.5]); x = np.array([-0.7, 0.1, 0.8])
U, V, X = np.meshgrid(u, v, x, indexing='ij')
for tag in ('seed', 'pi'):
    if tag == 'seed':
        F = S.seed(U, V, X, 2); XX = X
    else:
        Z = np.load(S.NPZ_R); ch = S.Chart(-4.0, -1.1, 11/20, 8/5)
        F, U2, V2, XX = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, np.array([-0.5, 0.9]), np.array([-0.3, 0.6]), x, 2)
    Xj = Jet.var(2, XX, 2)
    gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2)
    D = Gm.deriv_arrays(gj, 2, 1)
    cj = LF.c_jet(U if tag == 'seed' else U2, 2)
    E, nX = Gm.frame(D[0], cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
    for ph in ((0.0, 0.0), (0.7, -1.9)):
        P = K.pi_E(D[0], D[1], E, XX.ravel(), *ph)
        print(tag, ph, {k: '%.2e' % np.abs(P[k]).max() for k in ('13','14','23','24','12','34')},
              ' sum|pi|^2 (mixing):', np.round(sum(np.sum(P[k]**2, axis=(1,2)) for k in ('13','14','23','24'))[:4], 6))
