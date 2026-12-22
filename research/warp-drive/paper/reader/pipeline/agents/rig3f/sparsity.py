"""count structural nonzeros and einsum terms in rnorm's tensors (float values at one point; exact zeros)"""
import sys, numpy as np, itertools
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
Z = np.load('../g0/appC2_R528_264_40_48.npz'); Cd = {k: Z[k] for k in Z.files}
import cells as CL
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, np.array([-0.05]), np.array([-0.04]), np.array([0.86]), 2)
gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
G, dG, ddG = D
Gi = np.linalg.inv(G)
Gi[np.abs(Gi) < 1e-13 * np.abs(Gi).max()] = 0
low = 0.5 * (np.einsum('pmsn->psmn', dG) + np.einsum('pnsm->psmn', dG) - dG)
Gam = np.einsum('prs,psmn->prmn', Gi, low)
dlow = 0.5 * (np.einsum('pcmsn->pcsmn', ddG) + np.einsum('pcnsm->pcsmn', ddG) - ddG)
t1 = np.einsum('pcbd,pde->pcbe', dG, Gi)
dGi = -np.einsum('pab,pcbe->pcae', Gi, t1)
dGam = np.einsum('pcrs,psmn->pcrmn', dGi, low) + np.einsum('prs,pcsmn->pcrmn', Gi, dlow)
Rup = (np.einsum('pmrns->prsmn', dGam) - np.einsum('pnrms->prsmn', dGam) + np.einsum('prml,plns->prsmn', Gam, Gam) - np.einsum('prnl,plms->prsmn', Gam, Gam))
Rdn = np.einsum('par,prbcd->pabcd', G, Rup)
c = 0.5 * (1 - 1 / U.ravel() ** 2)
E, nX = GE.frame(G, c, b.val.ravel(), E2W.val.ravel())
def nzc(x): return int((x != 0).sum())
def terms(spec, a, b):
    A, B = spec.split('->')[0].split(','); o = spec.split('->')[1]
    # count pairs of nonzero entries contributing
    ma = (a[0] != 0); mb = (b[0] != 0)
    letters = sorted(set(A + B))
    return int(np.einsum(spec.replace('p', '').replace('->' + o.replace('p', ''), '->'), ma.astype(float), mb.astype(float)))
Rf = Rdn
specs = [('prs,psmn->prmn', Gi, low), ('pcbd,pde->pcbe', dG, Gi), ('pab,pcbe->pcae', Gi, t1), ('pcrs,psmn->pcrmn', dGi, low),
         ('prs,pcsmn->pcrmn', Gi, dlow), ('prml,plns->prsmn', Gam, Gam), ('prnl,plms->prsmn', Gam, Gam), ('par,prbcd->pabcd', G, Rup)]
for nm, x in (('G', G), ('dG', dG), ('ddG', ddG), ('Gi', Gi), ('low', low), ('Gam', Gam), ('dlow', dlow), ('dGi', dGi), ('dGam', dGam), ('Rup', Rup), ('Rdn', Rdn), ('E', E)):
    print('%-5s nonzero %4d of %4d' % (nm, nzc(x[0]), x[0].size))
tot_d = tot_s = 0
for spec, a, b_ in specs:
    o = spec.split('->')[1]; A, B = spec.split('->')[0].split(',')
    dense = 1
    for ch in set(A + B): dense *= 5
    t = terms(spec, a, b_)
    tot_d += dense; tot_s += t
    print('%-20s dense terms %5d  sparse terms %5d' % (spec, dense, t))
R = Rdn
for k in range(4):
    sp = ['pabcd,pAa->pAbcd', 'pAbcd,pBb->pABcd', 'pABcd,pCc->pABCd', 'pABCd,pDd->pABCD'][k]
    t = terms(sp, R, E); print('%-20s dense terms %5d  sparse terms %5d' % (sp, 3125, t)); tot_d += 3125; tot_s += t
    R = np.einsum(sp, R, E)
print('Rf nonzero', nzc(R[0]), 'total terms dense', tot_d, 'sparse', tot_s)
