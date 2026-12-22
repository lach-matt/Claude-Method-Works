import sys, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL, rhat as RH
bg = CL.Background(1)
Z = np.load(CL.APP[1]); Cd = {k: Z[k] for k in Z.files}
tg = np.array([-0.9, -0.5, -0.0234]); sg = np.array([-1.0, 0.0, 1.0]); xg = np.array([-0.9, 0.1, 0.95])
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); c = 0.5 * (1 - 1 / U.ravel() ** 2)
E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel()); nf = np.sqrt((GE.to_frame4(Rdn, E) ** 2).reshape(len(c), -1).sum(axis=1))
T3, S3, X3 = np.meshgrid(tg, sg, xg, indexing='ij')
P = np.stack([T3.ravel(), S3.ravel(), X3.ravel()], 1)
for hw in (1e-2, 3e-3, 1e-3, 3e-4):
    h = CL.snap(hw)
    lo = CL.snap(P - h); hi = CL.snap(P + h)
    lo[:, 0] = np.minimum(lo[:, 0], CL.snap(P[:, 0])); hi[:, 1] = np.minimum(hi[:, 1], 1.0); lo[:, 1] = np.maximum(lo[:, 1], -1.0)
    # keep endpoints such that centre/halfwidth are exact
    cells = np.stack([lo, hi], 2)
    t0 = time.time()
    F, (Ut, Vt, Xt) = CL.cell_jets_tm(bg, cells, 2)
    up, lw = RH.rnorm(F, Xt, Ut)
    ok = np.all((up >= nf) & (lw <= nf))
    print('TM cells hw %g: %.2fs contains %s  (up-lo)/float med %.4f max %.4f   (up-lo)/max|R| max %.4f' % (hw, time.time() - t0, ok, np.median((up - lw) / nf), np.max((up - lw) / nf), np.max(up - lw) / nf.max()))
