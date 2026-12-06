"""RIG-COND task 2: the closed form at and near the axes x = +-1.
(1) floating point: the closed form at x = +-1 and at x = +-(1 - 10^-k), against the coordinate form (geom) at
    x = +-(1 - 10^-k), at the float maxima of |R^| (face u = u*) and at other (t, sigma);
(2) the closed form's rigorous point value at x = +-1 (thin balls from the background's exact point jets, cells.cell_jets);
(3) order-K Taylor-model enclosures on cells with x = +-1 in their closure (x-interval [1 - 2h, 1] or [-1, -1 + 2h]):
    containment of the float closed form at the 3 x-values {axis, axis -+ 1e-6, the far end} times a 3 x 3 (t, sigma)
    grid, and of geom at x = +-0.999999; widths.
usage: t_axis.py SEED DOM K"""
import sys, math, json, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL, cells3 as C3, rnew as RN, tmk as TK, ball as BL
SEED, DOM, Kk = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
TK.set_order(Kk)
bg = CL.Background(SEED)
Z = np.load(CL.APP[SEED]); Cd = {k: Z[k] for k in Z.files}
ch = CL.CHART
ustar = -2.0 if DOM == 'A' else -1.1
def t_of_u(u): return (np.arcsinh((u + 1) / ch.a) - ch.xa) / ch.h - 1
def s_of_v(v): return (2 * v - ch.va - ch.vb) / (ch.vb - ch.va)
tstar = min(float(t_of_u(ustar)), 1.0)
def geom_val(tg, sg, xg):
    Ff, U, V, X = S0.approx_from_cheb(Cd, ch, tg, sg, xg, 2)
    gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
    Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); c = 0.5 * (1 - 1 / U.ravel() ** 2)
    E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel())
    return np.sqrt((GE.to_frame4(Rdn, E) ** 2).reshape(len(c), -1).sum(axis=1)).reshape(U.shape)
def new_val(tg, sg, xg):
    Ff, U, V, X = S0.approx_from_cheb(Cd, ch, tg, sg, xg, 2)
    return RN.rnorm_float(Ff, X, U)
# float sigma of the maximum on the face u = u* at each axis
sg = np.linspace(-1, 1, 401)
rep = {'seed': SEED, 'dom': DOM, 'K': Kk, 'limits': [], 'cells': []}
for xa in (-1.0, 1.0):
    f = new_val(np.array([tstar]), sg, np.array([xa])).ravel()
    s0 = float(sg[np.argmax(f)])
    for (tt, ss, lab) in ((tstar, s0, 'face u*, argmax over sigma'), (-0.5, 0.0, 'mid'), (-0.9, -1.0, 'corner')):
        tt, ss = float(CL.snap(tt)), float(CL.snap(ss))     # on the 2^-24 grid: the float and the proved value at the same point
        if tt > tstar: tt -= CL.SNAP                         # inside the domain (u <= u*)
        ks = np.arange(1, 9)
        xs = xa * (1 - 10.0 ** -ks)
        g = geom_val(np.array([tt]), np.array([ss]), xs).ravel()
        nv = new_val(np.array([tt]), np.array([ss]), np.append(xs, xa)).ravel()
        # rigorous point value at the axis (exact background point jets)
        tp, sp_ = float(CL.snap(tt)), float(CL.snap(ss))
        Fp, (Up, Vp, Xp) = CL.cell_jets(bg, [(tp, tp)], [(sp_, sp_)], [(xa, xa)], 2, point=True)
        Sp, _ = RN.rsq(Fp, Xp, Up, RN.ArRig)
        lo, hi = math.sqrt(max(float(Sp.lower().ravel()[0]), 0)), math.sqrt(float(Sp.upper().ravel()[0]))
        rec = dict(x_axis=xa, t=tt, s=ss, where=lab, closed_at_axis=float(nv[-1]), axis_ball=[lo, hi],
                   rel_diff_geom_vs_closed=[float(abs(g[i] - nv[i]) / nv[i]) for i in range(len(ks))],
                   rel_diff_closed_x_vs_axis=[float(abs(nv[i] - nv[-1]) / nv[-1]) for i in range(len(ks))])
        rep['limits'].append(rec)
        print('x=%+d %-28s t %.5f s %+.4f: closed(axis) %.10f, proved [%.10f, %.10f]' % (xa, lab, tt, ss, nv[-1], lo, hi))
        print('   1-|x| = 1e-1..1e-8: |geom - closed|/closed  ' + ' '.join('%.1e' % r for r in rec['rel_diff_geom_vs_closed']))
        print('                       |closed(x) - closed(axis)|/.. ' + ' '.join('%.1e' % r for r in rec['rel_diff_closed_x_vs_axis']), flush=True)
# (3) cells touching the axes
for xa in (-1.0, 1.0):
    for e in (4, 5, 6, 7, 8):
        h = 2.0 ** -e
        rng = np.random.default_rng(7 + e)
        nc = 24
        tc = np.append(rng.uniform(-1 + h, tstar - h, nc - 1), tstar - h)
        sc = np.append(rng.uniform(-1 + h, 1 - h, nc - 1), 0.0)
        cs = np.zeros((nc, 3, 2))
        cs[:, 0, 0] = CL.snap(tc) - h; cs[:, 0, 1] = CL.snap(tc) + h
        cs[:, 1, 0] = CL.snap(sc) - h; cs[:, 1, 1] = CL.snap(sc) + h
        cs[:, 2, 0] = -1.0 if xa < 0 else 1.0 - 2 * h; cs[:, 2, 1] = -1.0 + 2 * h if xa < 0 else 1.0
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_list(bg, cs, 2)
        up, lo = RN.rnorm_bounds(F, Xt, Ut)
        bad = 0; badg = 0; wr = []
        xs_n = np.array([xa, xa * (1 - 1e-6), cs[0, 2, 1] if xa < 0 else cs[0, 2, 0]])
        for j in range(nc):
            tg = np.linspace(cs[j, 0, 0], cs[j, 0, 1], 3); sg2 = np.linspace(cs[j, 1, 0], cs[j, 1, 1], 3)
            f = new_val(tg, sg2, xs_n)
            gq = geom_val(tg, sg2, xs_n[1:2])
            bad += int(((f > up[j]) | (f < lo[j])).sum())
            badg += int(((gq > up[j] * (1 + 1e-6)) | (gq < lo[j] * (1 - 1e-6))).sum())
            wr.append((up[j] - lo[j]) / f.max())
        crit = (up - lo) <= np.maximum(0.05 * up, 0.02)
        rep['cells'].append(dict(x_axis=xa, e=e, n=nc, violations=bad, geom_violations=badg, relw_median=float(np.median(wr)), relw_max=float(np.max(wr)), crit_pass=float(crit.mean())))
        print('axis %+d cells hw 2^-%d (K=%d): %d cells, containment violations %d (geom at 1e-6 from the axis, tol 1e-6: %d), rel width median %.3g max %.3g, crit pass %.2f'
              % (xa, e, Kk, nc, bad, badg, np.median(wr), np.max(wr), crit.mean()), flush=True)
json.dump(rep, open('axis_s%d_%s_K%d.json' % (SEED, DOM, Kk), 'w'), indent=1)
