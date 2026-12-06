"""|R^| on the 27 test cells of t_tm.py as order-K Taylor models: widths against the float value and max |R|.
usage: t_tmk.py K [exponents...]"""
import sys, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL, rhat as RH, tmk as TK
Kk = int(sys.argv[1]); TK.set_order(Kk)
EXPS = [int(e) for e in sys.argv[2:]] or [4, 5, 6, 7, 8]
bg = CL.Background(1)
Z = np.load(CL.APP[1]); Cd = {k: Z[k] for k in Z.files}
tg = np.array([-0.9, -0.5, -0.0234]); sg = np.array([-1.0, 0.0, 1.0]); xg = np.array([-0.9, 0.1, 0.95])
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); c = 0.5 * (1 - 1 / U.ravel() ** 2)
E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel()); nf = np.sqrt((GE.to_frame4(Rdn, E) ** 2).reshape(len(c), -1).sum(axis=1)).reshape(3, 3, 3)
for e in EXPS:
    h = 2.0 ** -e
    def I(cs, lo_lim=-1.0, hi_lim=1.0):
        out = []
        for a in CL.snap(cs):
            lo, hi = a - h, a + h
            if hi > hi_lim: lo, hi = hi_lim - 2 * h, hi_lim
            if lo < lo_lim: lo, hi = lo_lim, lo_lim + 2 * h
            out.append((float(lo), float(hi)))
        return out
    tI, sI, xI = I(tg), I(sg), I(xg, -0.984375, 0.984375)
    # the float points must lie in the cells
    t0 = time.time()
    try:
        F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
        up, lw = RH.rnorm(F, Xt, Ut, chunk=27)
    except AssertionError as ex:
        print('K=%d hw 2^-%d: fails (%s)' % (Kk, e, ex), flush=True); continue
    dt = time.time() - t0
    ok = np.all((up >= nf) & (lw <= nf))
    print('K=%d hw 2^-%d: %.2fs contains %s  (up-lo)/float med %.4f max %.4f  (up-lo)/max|R| max %.4f' % (Kk, e, dt, ok, np.median((up - lw) / nf), np.max((up - lw) / nf), np.max(up - lw) / nf.max()), flush=True)
