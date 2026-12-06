"""RIG-S2: build the initial covering's enclosures for one seed and domain, cache them, and check that every enclosure
contains RIG-S1's floating values at the nodes it covers (the node sets RIG-S1 evaluated: rig/dA2, rig/dense2 for D_A,
rig/dS15 for D*; axes at +-(1 - EPS), the row u = -2).  usage: validate.py SEED DOM(A|S) [KCH] [NJ]"""
import sys, os, time, json, numpy as np
sys.path.insert(0, '../g0')
import sources as S0
import cells as CL, ball as BL, bjet as BJ

SEED = int(sys.argv[1]); DOM = sys.argv[2]
KCH = int(sys.argv[3]) if len(sys.argv) > 3 else 2          # chart-derivative order cached
NJ = int(sys.argv[4]) if len(sys.argv) > 4 else 2           # (u, v, x) jet order validated
# t of u* (upper bound, so that the covering reaches u*)
def t_of_u_upper(us):
    w = BL.asball(-(us + 1.0)) / CL.CHART.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper())
if DOM == 'A':
    t_end = t_of_u_upper(-2.0); nT = 48; NODES = ['dA2', 'dense2']
else:
    t_end = 1.0; nT = 64; NODES = ['dS15']
nS, nX = 36, 16
tI = CL.lobatto_cells(-1.0, t_end, nT); sI = CL.lobatto_cells(-1.0, 1.0, nS); xI = CL.lobatto_cells(-1.0, 1.0, nX)
bg = CL.Background(SEED)
idx = BJ.basis(KCH)[0]
T0 = time.time()
ench = {}
for k in CL.FIELDS:
    for a in idx:
        ench[(k, a)] = bg.enclose(k, a, tI, sI, xI)
tch = time.time() - T0
print('[%d%s] chart derivatives |a| <= %d on %d cells: %.1fs' % (SEED, DOM, KCH, nT * nS * nX, tch), flush=True)
T1 = time.time()
Fc, (Ug, Vg, Xg) = CL.cell_jets(bg, tI, sI, xI, NJ, pre=ench)
tj = time.time() - T1
print('[%d%s] (u,v,x) jets N=%d: %.1fs' % (SEED, DOM, NJ, tj), flush=True)
os.makedirs('cache', exist_ok=True)
out = dict(tb=np.array([a for a, b in tI] + [tI[-1][1]]), sb=np.array([a for a, b in sI] + [sI[-1][1]]),
           xb=np.array([a for a, b in xI] + [xI[-1][1]]), alphas=np.array(idx), seed=SEED, kch=KCH, nj=NJ,
           chart=np.array([CL.CHART.a, CL.CHART.xa, CL.CHART.h, CL.CHART.va, CL.CHART.vb]))
for k in CL.FIELDS:
    out['%s_ch_mid' % k] = np.stack([ench[(k, a)].mid for a in idx]); out['%s_ch_rad' % k] = np.stack([ench[(k, a)].rad for a in idx])
    out['%s_j_mid' % k] = Fc[k].c.mid; out['%s_j_rad' % k] = Fc[k].c.rad
np.savez_compressed('cache/cells_s%d_%s.npz' % (SEED, DOM), **out)
Zc = np.load(CL.APP[SEED]); Cd = {k: Zc[k] for k in Zc.files}
rep = {'seed': SEED, 'dom': DOM, 'cells': nT * nS * nX, 't_end': t_end, 'time_chart_s': tch, 'time_jets_s': tj, 'nodes': {}}
for nd in NODES:
    g = np.load('../rig/%s/grid.npz' % nd); tg, sg, xg = g['tg'], g['sg'], g['xg']
    tg = tg[tg <= t_end]
    it = np.clip(np.searchsorted(out['tb'], tg, 'right') - 1, 0, nT - 1)
    is_ = np.clip(np.searchsorted(out['sb'], sg, 'right') - 1, 0, nS - 1)
    ix = np.clip(np.searchsorted(out['xb'], xg, 'right') - 1, 0, nX - 1)
    sel = np.ix_(it, is_, ix)
    D = S0.cheb_derivs(Cd['R'], tg, sg, xg, 0)                # warm
    res = {'n': int(len(tg) * len(sg) * len(xg)), 'x_extreme': float(np.abs(xg).max()), 'u_max': float(CL.CHART.u_of_t(tg.max()))}
    bad_ch = 0; wch = []
    for k in CL.FIELDS:
        D = S0.cheb_derivs(Cd[k], tg, sg, xg, KCH)
        for a in idx:
            b = ench[(k, a)]
            m, r = b.mid[sel], b.rad[sel]
            bad_ch += int((np.abs(D[a] - m) > r * (1 + 1e-15) + 1e-300).sum())
            wch.append(float(np.median(r / np.maximum(np.abs(D[a]), 1e-12))))
    Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, NJ)
    bad_j = 0; wj = {}
    for k in CL.FIELDS:
        m, r = Fc[k].c.mid[(slice(None),) + sel], Fc[k].c.rad[(slice(None),) + sel]
        f = Ff[k].c
        bad_j += int((np.abs(f - m) > r * (1 + 1e-15) + 1e-300).sum())
        wj[k] = [float(np.median(r[i] / np.maximum(np.abs(f[i]), 1e-12))) for i in range(len(BJ.basis(NJ)[0]))]
    res.update(chart_violations=bad_ch, chart_median_relwidth_median=float(np.median(wch)), chart_median_relwidth_max=float(np.max(wch)),
               jet_violations=bad_j, jet_median_relwidth=wj)
    rep['nodes'][nd] = res
    print('[%d%s] %s: %d nodes (|x| <= %.7f, u <= %.6f): chart violations %d, jet violations %d; median rel. width chart %.2e (max over a %.2e)'
          % (SEED, DOM, nd, res['n'], res['x_extreme'], res['u_max'], bad_ch, bad_j, res['chart_median_relwidth_median'], res['chart_median_relwidth_max']), flush=True)
    print('   jet median rel widths R:', ['%.1e' % w for w in wj['R']], flush=True)
json.dump(rep, open('validate_s%d_%s.json' % (SEED, DOM), 'w'), indent=1)
