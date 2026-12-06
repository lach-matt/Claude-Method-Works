"""RIG-COND task 1: cancellation factor sqrt(sum_k mult c^w (sum_terms |term|)^2) / |R^| at diagnostic points, for the
coordinate form (geom: dGam and GamGam groups), the frame form (cartan: e(Gam), GamGam, C Gam) and the closed form
(symR: the monomials of each component's numerator).  Floating point (diagnostic)."""
import sys, pickle, numpy as np, sympy as sp
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL, rnew as RN, cartan as CA, rfrm, bjet as BJ
from ball import Ball
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
Z = np.load(CL.APP[seed]); Cd = {k: Z[k] for k in Z.files}
tg = np.array([-0.9, -0.5, -0.0234, 0.5, 0.95]); sg = np.array([-1.0, 0.0, 1.0]); xg = np.array([-0.9, 0.1, 0.95, 0.999])
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
npt = U.size; uu = U.ravel(); c = 0.5 * (1 - 1 / uu ** 2)
# coordinate form
gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
G, dG, ddG = D
Gi, Gam, low = GE.christoffel(G, dG)
dlow = 0.5 * (np.einsum('pcmsn->pcsmn', ddG) + np.einsum('pcnsm->pcsmn', ddG) - ddG)
dGi = -np.einsum('pab,pcbd,pde->pcae', Gi, dG, Gi)
dGam = np.einsum('pcrs,psmn->pcrmn', dGi, low) + np.einsum('prs,pcsmn->pcrmn', Gi, dlow)
A1 = np.einsum('pmrns->prsmn', dGam) - np.einsum('pnrms->prsmn', dGam)
A2 = np.einsum('prml,plns->prsmn', Gam, Gam) - np.einsum('prnl,plms->prsmn', Gam, Gam)
E, nX = GE.frame(G, c, b.val.ravel(), E2W.val.ravel())
f4 = lambda T: GE.to_frame4(np.einsum('par,prbcd->pabcd', G, T), E)
R1, R2 = f4(A1), f4(A2)
ref = np.sqrt(((R1 + R2) ** 2).reshape(npt, -1).sum(1))
canc_coord = np.sqrt(((np.abs(R1) + np.abs(R2)) ** 2).reshape(npt, -1).sum(1)) / ref
# closed form
new = RN.rnorm_float(Ff, X, U).ravel()
Dd = pickle.load(open('symR.pkl', 'rb'))
SY = Dd['syms']; JA = Dd['JA']
J = RN.jetdict(Ff, RN.ArFloat)
syms = []; vals = []
for (k, a), sy in SY.items():
    nm = str(sy); syms.append(sy); vals.append(J[nm].ravel())
m0, n0, W0, x0 = J['m0'].ravel(), J['n0'].ravel(), J['W0'].ravel(), X.ravel()
P0 = (2 * (1 + x0) * m0 - (1 - x0) * n0) / 3; Q0 = (2 * (1 - x0) * n0 - (1 + x0) * m0) / 3
syms += [Dd['ew'], Dd['ep'], Dd['eq'], Dd['x']]; vals += [np.exp(W0), np.exp(P0), np.exp(Q0), x0]
tot2 = np.zeros(npt); abs2 = np.zeros(npt)
for (key, e), (w, o, mult) in zip(Dd['comps'].items(), RN.INFO):
    num, den = sp.fraction(sp.together(e))
    terms = sp.Add.make_args(sp.expand(num))
    f = sp.lambdify(syms, [t / den for t in terms], 'numpy')
    tv = np.array([np.broadcast_to(np.asarray(z, float), (npt,)) for z in f(*vals)])
    fac = mult * c ** w * ((1 - x0 ** 2) if o else 1.0)
    tot2 += fac * tv.sum(0) ** 2; abs2 += fac * np.abs(tv).sum(0) ** 2
canc_sym = np.sqrt(abs2 / tot2)
# frame form (off the axes): thin balls
Fb = {k: BJ.BJet(Ball(Ff[k].c.reshape(Ff[k].c.shape[0], npt)), 2) for k in Ff}
Xb = BJ.BJet.var(2, Ball(X.ravel()), 2)
out = CA.run(Fb, Xb, RN.ArRig.K(1, 3))
tc = np.zeros(npt); ac = np.zeros(npt)
for (tot, gs), (w, o, mult) in zip(out, RN.INFO):
    tv = tot.c[0].mid if tot is not None else np.zeros(npt)
    av = sum(np.abs(g.c[0].mid) for g in gs if g is not None) if any(g is not None for g in gs) else np.zeros(npt)
    fac = mult * c ** w
    tc += fac * tv ** 2; ac += fac * av ** 2
car = np.sqrt(tc)
canc_frame = np.sqrt(ac) / car
print('max rel diff closed/coord %.2e, frame/coord %.2e' % (np.max(np.abs(new - ref) / ref), np.max(np.abs(car - ref) / ref)))
print('%7s %5s %6s %9s | %8s %8s %8s' % ('u', 'v', 'x', '|R^|', 'coord', 'frame', 'closed'))
for i in range(npt):
    print('%7.3f %5.2f %6.3f %9.4f | %8.1f %8.1f %8.1f' % (uu[i], V.ravel()[i], X.ravel()[i], ref[i], canc_coord[i], canc_frame[i], canc_sym[i]))
for nm, cc in (('coord', canc_coord), ('frame', canc_frame), ('closed', canc_sym)):
    print('%-6s cancellation: median %.1f, max %.1f; median over |R^| > 0.1: %.1f' % (nm, np.median(cc), cc.max(), np.median(cc[ref > 0.1])))
