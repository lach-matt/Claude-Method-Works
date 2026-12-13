"""k-symmetric versus antisymmetric part of the curvature coupling operators on V (computed): if most of the coupling is
k-symmetric it can be moved into a modified (indefinite, zeroth-order) energy, leaving nabla_X Rcal and the antisymmetric
part in the bulk (see G0.md section 4)."""
import numpy as np, sys
from jets import Jet
import sources as S, geom as Gm, lemmaF as LF, evalapp as EA
for tag in ('seed', 'appD'):
    Z = np.load('appC_R528_264_40_48.npz'); ch = S.Chart(-10., -1.1, .5, 3.5)
    F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(25), EA.nodes(21), EA.gauss(9), 2)
    if tag == 'seed':
        F = S.seed(U, V, X, 2)
    Xj = Jet.var(2, X, 2); gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2); D = Gm.deriv_arrays(gj, 2, 2)
    cj = LF.c_jet(U, 2)
    Gi, Gam, Rdn, dGam = Gm.riemann(D[0], D[1], D[2])
    E, nX = Gm.frame(D[0], cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
    Rf = Gm.to_frame4(Rdn, E); eta = np.diag(Gm.ETA); Ricf = np.einsum('pCACB,C->pAB', Rf, eta)
    Rcal, Cs = Gm.sym_ops(Rf, Ricf)
    M = Rcal[:, Gm.VIDX][:, :, Gm.VIDX]
    Ms = 0.5 * (M + np.swapaxes(M, 1, 2)); Ma = 0.5 * (M - np.swapaxes(M, 1, 2))
    nM, nS, nA = Gm.opnorm(M), Gm.opnorm(Ms), Gm.opnorm(Ma)
    i = np.argmax(nM)
    print('%s: max ||Rcal|_V|| %.3f; at that point ||sym|| %.3f ||antisym|| %.3f; max over points of ||antisym||/||Rcal|| %.3f, median %.3f'
          % (tag, nM.max(), nS[i], nA[i], (nA / nM).max(), np.median(nA / nM)))
