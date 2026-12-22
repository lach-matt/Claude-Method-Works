"""RIG-COND task 1: conditioning of |R^| on cells, closed form (rnew) against the coordinate form (rhat), order-K
Taylor models.  Cells of half-width 2^-e centred at random locations of the chart box of the case (t up to t(u*)^,
sigma and x over [-1, 1], cells touching x = +-1 included), plus the float argmax location.  For each cell: the
enclosure [lo, up] (proved, given tmk/ball's rounding model) and float |R^| at the 27 points of a 3^3 grid of the cell
(corners included) for containment and for the range actually spanned.
usage: t_cond.py SEED DOM K NLOC e1 e2 ... [--old]"""
import sys, time, json, math, numpy as np
sys.path.insert(0, '../g0')
import sources as S0
import cells as CL, cells3 as C3, rnew as RN, tmk as TK, ball as BL
args = [a for a in sys.argv[1:] if not a.startswith('--')]
OLD = '--old' in sys.argv
SEED, DOM, Kk, NLOC = int(args[0]), args[1], int(args[2]), int(args[3])
EXPS = [int(e) for e in args[4:]]
TK.set_order(Kk)
bg = CL.Background(SEED)
Z = np.load(CL.APP[SEED]); Cd = {k: Z[k] for k in Z.files}
def t_of_u_upper(us):
    w = BL.asball(-(us + 1.0)) / CL.CHART.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
t_end = t_of_u_upper(-2.0) if DOM == 'A' else 1.0
box = np.array([[-1.0, t_end], [-1.0, 1.0], [-1.0, 1.0]])
rng = np.random.default_rng(1000 * SEED + (1 if DOM == 'A' else 2))
loc = np.column_stack([rng.uniform(box[i, 0], box[i, 1], NLOC) for i in range(3)])
ARG = {(1, 'A'): (-2.0, 0.5 + 1.5 * (1 - 0.087 / 1.5), -0.99999), (2, 'A'): (-2.0, None, 0.866), (1, 'S'): (-1.1, None, 0.99999), (2, 'S'): (-1.1, None, 0.99999)}
VOL = np.prod(box[:, 1] - box[:, 0])
res = {'seed': SEED, 'dom': DOM, 'K': Kk, 'nloc': NLOC, 't_end': t_end, 'box_volume': VOL, 'levels': []}
def mkcells(h):
    cs = np.zeros((NLOC, 3, 2))
    for i in range(3):
        c = CL.snap(loc[:, i])
        lo = np.maximum(np.minimum(c - h, box[i, 1] - 2 * h), box[i, 0])
        cs[:, i, 0] = lo; cs[:, i, 1] = lo + 2 * h
    return cs
for e in EXPS:
    h = 2.0 ** -e
    cs = mkcells(h)
    T0 = time.time()
    try:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_list(bg, cs, 2)
        tj = time.time() - T0
        up, lo = RN.rnorm_bounds(F, Xt, Ut)
    except AssertionError as ex:
        print('h 2^-%d: closed form fails: %s' % (e, ex), flush=True); continue
    tt = time.time() - T0
    # float samples: 3^3 grid per cell
    fmin = np.full(NLOC, np.inf); fmax = np.zeros(NLOC); fmid = np.zeros(NLOC); bad = 0
    for j in range(NLOC):
        tg = np.linspace(cs[j, 0, 0], cs[j, 0, 1], 3); sg = np.linspace(cs[j, 1, 0], cs[j, 1, 1], 3); xg = np.linspace(cs[j, 2, 0], cs[j, 2, 1], 3)
        Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
        f = RN.rnorm_float(Ff, X, U)
        fmin[j] = f.min(); fmax[j] = f.max(); fmid[j] = f[1, 1, 1]
        bad += int(((f > up[j] * (1 + 1e-12)) | (f < lo[j] * (1 - 1e-12))).sum())
    wid = up - lo
    crit = wid <= np.maximum(0.05 * up, 0.02)
    rec = dict(e=e, h=h, contain_violations=bad, t_jets_s=tj, t_total_s=tt, ms_per_cell=1e3 * tt / NLOC,
               relw_median=float(np.median(wid / fmid)), relw_p90=float(np.quantile(wid / fmid, 0.9)), relw_max=float(np.max(wid / fmid)),
               absw_median=float(np.median(wid)), absw_max=float(wid.max()),
               crit_pass=float(crit.mean()), over_median=float(np.median(wid / np.maximum(fmax - fmin, 1e-300))),
               true_relrange_median=float(np.median((fmax - fmin) / fmid)), fmax_max=float(fmax.max()), up_max=float(up.max()),
               axis_cells=int(((cs[:, 2, 0] == -1) | (cs[:, 2, 1] == 1)).sum()),
               axis_crit_pass=float(crit[(cs[:, 2, 0] == -1) | (cs[:, 2, 1] == 1)].mean()) if ((cs[:, 2, 0] == -1) | (cs[:, 2, 1] == 1)).any() else None,
               pass_mask=crit.astype(int).tolist())
    if OLD:
        import rhat as RH
        try:
            T1 = time.time()
            ok = (cs[:, 2, 0] > -1) & (cs[:, 2, 1] < 1)
            F2, (U2, V2, X2) = C3.cell_jets_tmk_list(bg, cs[ok], 2)
            u2, l2 = RH.rnorm(F2, X2, U2, chunk=NLOC)
            w2 = u2 - l2
            rec.update(old_relw_median=float(np.median(w2 / fmid[ok])), old_relw_max=float(np.max(w2 / fmid[ok])),
                       old_crit_pass=float((w2 <= np.maximum(0.05 * u2, 0.02)).mean()), old_ncells=int(ok.sum()), old_t_s=time.time() - T1)
        except AssertionError as ex:
            rec.update(old_fail=str(ex))
    res['levels'].append(rec)
    print('K=%d h=2^-%d: contain-viol %d | rel width med %.3g p90 %.3g max %.3g | abs med %.3g max %.3g | crit pass %.3f (axis %s) | over/true range %.2f | true rel range %.3g | %.1f ms/cell%s'
          % (Kk, e, bad, rec['relw_median'], rec['relw_p90'], rec['relw_max'], rec['absw_median'], rec['absw_max'], rec['crit_pass'],
             '%.2f' % rec['axis_crit_pass'] if rec['axis_crit_pass'] is not None else '-', rec['over_median'], rec['true_relrange_median'], rec['ms_per_cell'],
             ('' if not OLD else ' || old: ' + ('fail ' + rec['old_fail'] if 'old_fail' in rec else 'rel med %.3g max %.3g crit %.3f (%d cells)' % (rec['old_relw_median'], rec['old_relw_max'], rec['old_crit_pass'], rec['old_ncells'])))), flush=True)
json.dump(res, open('cond_s%d_%s_K%d.json' % (SEED, DOM, Kk), 'w'))
