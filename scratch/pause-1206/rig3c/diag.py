"""where does the cancellation in |R^| come from? (float, diagnostic)"""
import sys, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL
np.set_printoptions(precision=3, linewidth=160)
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
Z = np.load(CL.APP[seed]); Cd = {k: Z[k] for k in Z.files}
tg = np.array([-0.9, -0.5, -0.0234, 0.5, 0.95]); sg = np.array([-1.0, 0.0, 1.0]); xg = np.array([-0.9, 0.1, 0.95])
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
for k in 'RmnWs':
    print(k, 'val range', Ff[k].c[0].min(), Ff[k].c[0].max(), ' |d_u| max', np.abs(Ff[k].c[3]).max(), '|d_v| max', np.abs(Ff[k].c[2]).max(), '|d_x| max', np.abs(Ff[k].c[1]).max())
gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
G, dG, ddG = D
Gi, Gam, low = GE.christoffel(G, dG)
dlow = 0.5 * (np.einsum('pcmsn->pcsmn', ddG) + np.einsum('pcnsm->pcsmn', ddG) - ddG)
dGi = -np.einsum('pab,pcbd,pde->pcae', Gi, dG, Gi)
dGam = np.einsum('pcrs,psmn->pcrmn', dGi, low) + np.einsum('prs,pcsmn->pcrmn', Gi, dlow)
A1 = np.einsum('pmrns->prsmn', dGam) - np.einsum('pnrms->prsmn', dGam)
A2 = np.einsum('prml,plns->prsmn', Gam, Gam) - np.einsum('prnl,plms->prsmn', Gam, Gam)
c = 0.5 * (1 - 1 / U.ravel() ** 2)
E, nX = GE.frame(G, c, b.val.ravel(), E2W.val.ravel())
def fn(Rup):
    Rdn = np.einsum('par,prbcd->pabcd', G, Rup)
    Rf = GE.to_frame4(Rdn, E)
    return np.sqrt((Rf ** 2).reshape(len(c), -1).sum(axis=1)), Rf
tot, Rf = fn(A1 + A2); n1, R1 = fn(A1); n2, R2 = fn(A2)
# cancellation per component: (|A1|+|A2|)/|tot| in the frame
R1f = R1; R2f = R2
canc = np.sqrt(((np.abs(R1f) + np.abs(R2f)) ** 2).reshape(len(c), -1).sum(1)) / tot
uu = U.ravel(); xx = X.ravel()
for i in range(len(c)):
    print('u %7.3f v %5.2f x %5.2f  |R^| %.4f  |dGam part| %.3e |GamGam part| %.3e  canc %.1f' % (uu[i], V.ravel()[i], xx[i], tot[i], n1[i], n2[i], canc[i]))
