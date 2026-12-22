"""RIG-S2: how wide are first-order-TM enclosures of |R^| across the domain?  Random cells, three sizes; widths against
RIG-S1's exact max (Lam^R_0) and the float value at the centre.  usage: t_tmscan.py SEED DOM(A|S) NCENT"""
import sys, time, json, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, geom as GE, jets as J0
import cells as CL, rhat as RH, ball as BL
SEED = int(sys.argv[1]); DOM = sys.argv[2]; NC = int(sys.argv[3])
LR0 = {('1', 'A'): 3.673, ('1', 'S'): 17.77}.get((sys.argv[1], DOM))
bg = CL.Background(SEED)
Z = np.load(CL.APP[SEED]); Cd = {k: Z[k] for k in Z.files}
def t_of_u_upper(us):
    w = BL.asball(-(us + 1.0)) / CL.CHART.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper())
t_end = t_of_u_upper(-2.0) if DOM == 'A' else 1.0
rng = np.random.default_rng(7)
P = np.stack([rng.uniform(-1, t_end, NC), rng.uniform(-1, 1, NC), rng.uniform(-0.97, 0.97, NC)], 1)
def fnorm(P):
    out = np.zeros(len(P))
    for i, (t, s, x) in enumerate(P):
        Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, np.array([t]), np.array([s]), np.array([x]), 2)
        gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
        Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); c = 0.5 * (1 - 1 / U.ravel() ** 2)
        E, nX = GE.frame(D[0], c, b.val.ravel(), E2W.val.ravel())
        out[i] = np.sqrt((GE.to_frame4(Rdn, E) ** 2).sum())
    return out
res = {}
for e in (7, 8, 9):
    hw = 2.0 ** -e
    C = CL.snap(P)
    C[:, 0] = np.clip(C[:, 0], -1 + hw, t_end - hw); C[:, 1] = np.clip(C[:, 1], -1 + hw, 1 - hw)
    C = CL.snap(C)
    cells = np.stack([C - hw, C + hw], 2)
    fc = fnorm(C)
    t0 = time.time()
    F, (Ut, Vt, Xt) = CL.cell_jets_tm(bg, cells, 2)
    up, lw = RH.rnorm(F, Xt, Ut)
    dt = time.time() - t0
    ok = bool(np.all((up >= fc) & (lw <= fc)))
    over = (up - fc) / LR0
    q = lambda a: [float(np.quantile(a, p)) for p in (0.5, 0.9, 0.99, 1.0)]
    res[e] = dict(hw=hw, contains=ok, s_per_cell=dt / NC, over_vs_LR0_q50_90_99_max=q(over), up_vs_LR0_q=q(up / LR0),
                  frac_up_le_LR0=float(np.mean(up <= LR0)), frac_up_le_1p1LR0=float(np.mean(up <= 1.1 * LR0)),
                  fc_max_over_LR0=float(fc.max() / LR0))
    print('hw 2^-%d: contains %s, %.3f s/cell; (up - f(c))/LR0 q50 %.3g q90 %.3g q99 %.3g max %.3g; frac up <= LR0 %.3f, <= 1.1 LR0 %.3f; max f(c)/LR0 %.3f'
          % (e, ok, dt / NC, *res[e]['over_vs_LR0_q50_90_99_max'], res[e]['frac_up_le_LR0'], res[e]['frac_up_le_1p1LR0'], res[e]['fc_max_over_LR0']), flush=True)
json.dump(res, open('tmscan_s%d_%s.json' % (SEED, DOM), 'w'), indent=1)
