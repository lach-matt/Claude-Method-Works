"""block structure of pi^T and pi^E (computed), frame components: orbit = {0,1}, leaf = {2,3,4}"""
import numpy as np, sys
from jets import Jet
import sources as S, geom as Gm, lemmaF as LF, killing as K, evalapp as EA
Z = np.load(sys.argv[1] if len(sys.argv) > 1 else 'appC_R528_264_40_48.npz'); ch = S.Chart(-10., -1.1, .5, 3.5)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(33), EA.nodes(25), EA.gauss(13), 2)
Xj = Jet.var(2, X, 2); gj, bj, E2Wj = Gm.metric_jets(F, Xj, 2); D = Gm.deriv_arrays(gj, 2, 1)
cj = LF.c_jet(U, 2)
E, nX = Gm.frame(D[0], cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
P = K.pi_E(D[0], D[1], E, X.ravel(), 0.0, 0.0)
o, l = [0, 1], [2, 3, 4]
def blocks(p):
    oo = np.sum(p[:, o][:, :, o] ** 2, axis=(1, 2)); ll = np.sum(p[:, l][:, :, l] ** 2, axis=(1, 2)); ol = 2 * np.sum(p[:, o][:, :, l] ** 2, axis=(1, 2))
    return oo, ol, ll
tot = [0, 0, 0]
for k in ('13', '14', '23', '24'):
    b = blocks(P[k]); tot = [t + bb for t, bb in zip(tot, b)]
tot = [np.sqrt(t) for t in tot]; full = np.sqrt(sum(t ** 2 for t in tot))
i = np.argmax(full)
print('pi^E (sum over the four): max |.| = %.3f at u=%.3f v=%.3f x=%.3f; blocks there: orbit-orbit %.3f, orbit-leaf %.3f, leaf-leaf %.3f'
      % (full[i], U.ravel()[i], V.ravel()[i], X.ravel()[i], tot[0][i], tot[1][i], tot[2][i]))
print('   medians: total %.3f oo %.3f ol %.3f ll %.3f; 90%%: total %.3f ol %.3f ll %.3f' % (np.median(full), np.median(tot[0]), np.median(tot[1]), np.median(tot[2]),
      np.quantile(full, .9), np.quantile(tot[1], .9), np.quantile(tot[2], .9)))
# pi^T
geo = LF.pointwise(F, U, V, X, N=2, full=False)
# recompute pi^T frame components
Gi, Gam, low = Gm.christoffel(D[0], D[1])
Xv = np.zeros((len(nX), 5)); Xv[:, 0] = cj.val.ravel(); Xv[:, 1] = 1; Xv[:, 2] = (cj * bj).val.ravel()
dX = np.zeros((len(nX), 5, 5))
for kk in range(3):
    dX[:, kk, 0] = cj.d(kk).val.ravel(); dX[:, kk, 2] = (cj * bj).d(kk).val.ravel()
nab = dX + np.einsum('prmc,pc->pmr', Gam, Xv); nd = np.einsum('pmr,prs->pms', nab, D[0]); pT = Gm.to_frame2(nd + np.swapaxes(nd, 1, 2), E)
b = [np.sqrt(t) for t in blocks(pT)]; fT = np.sqrt(sum(t ** 2 for t in b)); i = np.argmax(fT)
print('pi^T: max %.3f at u=%.3f v=%.3f x=%.3f; blocks: oo %.3f ol %.3f ll %.3f; medians total %.3f' % (fT[i], U.ravel()[i], V.ravel()[i], X.ravel()[i], b[0][i], b[1][i], b[2][i], np.median(fT)))
# the shift: frame size of b e^zeta and of the twist d_v b e^zeta
print('max |b| e^zeta = %.3f; max |s| = %.3f' % ((np.abs(bj.val) * np.sqrt(D[0][:, 2, 2]).reshape(U.shape)).max(), np.abs(F['s'].val).max()))
