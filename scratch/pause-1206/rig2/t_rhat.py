import sys, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0, lemmaF as LF
import cells as CL, ball as BL, rhat as RH
bg = CL.Background(1)
Z = np.load(CL.APP[1]); Cd = {k: Z[k] for k in Z.files}
tg = np.array([-0.9, -0.5, -0.0234]); sg = np.array([-1.0, 0.0, 1.0]); xg = np.array([-0.9, 0.1, 0.95])
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
Xj = J0.Jet.var(2, X, 2)
gj, b, E2W = GE.metric_jets(Ff, Xj, 2)
D = GE.deriv_arrays(gj, 2, 2)
Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2])
c = 0.5 * (1 - 1 / U.ravel() ** 2)
E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel())
Rf = GE.to_frame4(Rdn, E)
nf = np.sqrt((Rf ** 2).reshape(len(c), -1).sum(axis=1))
t0 = time.time()
Fp, (Ug, Vg, Xg) = CL.cell_jets(bg, [(t, t) for t in tg], [(s, s) for s in sg], [(x, x) for x in xg], 2, point=True)
up, lo = RH.rnorm(Fp, Xg, Ug)
print('point: %.2fs' % (time.time() - t0)); print(' float', nf.round(6)); print(' up/lo rel', ((up.ravel() - nf) / nf).max(), ((nf - lo.ravel()) / nf).max())
for hw in (1e-2, 3e-3, 1e-3):
    t0 = time.time()
    Fc, (Ug, Vg, Xg) = CL.cell_jets(bg, [(t - hw, min(t + hw, -0.0234)) for t in tg], [(max(s - hw, -1), min(s + hw, 1)) for s in sg], [(max(x - hw, -0.9995), min(x + hw, 0.9995)) for x in xg], 2)
    up, lo = RH.rnorm(Fc, Xg, Ug)
    print('cells hw %g: %.2fs  contains %s  rel width (up-lo)/float: med %.3f max %.3f' % (hw, time.time() - t0, bool(np.all((up.ravel() >= nf) & (lo.ravel() <= nf))), np.median((up.ravel() - lo.ravel()) / nf), np.max((up.ravel() - lo.ravel()) / nf)))
