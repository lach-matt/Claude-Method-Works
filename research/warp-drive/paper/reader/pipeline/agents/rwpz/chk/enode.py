"""WP-Z: the fixed cpl.py's lower ends of the diagonals of E_o, E_i (Eo_3 = 2 Omega^2 zb, Ei_3 = 2 Omega^2 z) on cells
of half-width 2^-16 about nodes of WPE's dumps, against the dump's own values (Eo4[:, 3], Ei4[:, 3]: the float evaluator's,
which WPE-K Lemma 8 widens).  A lower end must lie at or below the value at the node and, on so small a cell, within a
few 1e-4 of it.  New weights: must hold at every node.  Old weights (negative control): at nodes where the approximant's R
is below R_s the old lower end of Eo_3 lies above the evaluator's value, i.e. it is not a lower end of the evaluator's
quantity.  Nodes: per case the 4 where the old and new zb differ most, and 4 more at random, x of either sign."""
import sys, os, json
import numpy as np
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CODE = os.path.join(S_, 'rwpz', 'run', 'code')
sys.path.insert(0, CODE)
import cpl, tmk as TK, cells as CL
sys.path.insert(0, os.path.join(S_, 'rwpz', 'run', 'ref', 'mex', 'g0'))
import sources as SR
TK.set_order(3)
def nodes(n): return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
def gauss(n): return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
APP = {1: 'appC_R528_264_40_48.npz', 2: 'appC2_R528_264_40_48.npz'}
K = 16; G24 = 2.0 ** -24
rng = np.random.default_rng(12)
out = {}; ok_new = True; neg = True
for seed, ust, mu in ((1, -2.0, '1e-05'), (2, -2.0, '3e-05'), (1, -1.1, '1e-06'), (2, -1.1, '3e-06')):
    case = '%d%s' % (seed, 'A' if ust < -1.5 else 'S')
    Z = np.load(os.path.join(S_, 'wpe', 'ev', 'wpe_s%d_4_%s_%s.npz' % (seed, ('%.1f' % ust), mu)))
    tn, sn, xn = nodes(48), nodes(37), gauss(15)
    C = np.load(os.path.join(CODE, 'g0', APP[seed])); ch = SR.Chart(-10.0, -1.1, 0.5, 3.5)
    F, U, V, X = SR.approx_from_cheb({k: C[k] for k in C.files}, ch, tn, sn, xn, 1)
    u = U[:, 0, 0]; iu = np.nonzero(u <= ust + 1e-9)[0]
    sh = (len(iu), len(sn), len(xn))
    Ra = F['R'].val[iu]; Rs = SR.seed(U[iu], V[iu], X[iu], 1)['R'].val
    e_o = cpl.case_par(case)[3]
    dzb = np.abs((Ra / Rs) ** (-e_o) - 1).ravel()
    pick = list(np.argsort(dzb)[::-1][:4]) + list(rng.choice(dzb.size, 4, replace=False))
    bg = CL.Background(seed)
    rows = []
    for n in pick:
        i, j, l = np.unravel_index(n, sh)
        c = np.round(np.array([tn[iu[i]], sn[j], xn[l]]) / G24) * G24
        bx = np.array([[[ci - 2.0 ** -K, ci + 2.0 ** -K] for ci in c]])
        r = {}
        for w in ('seed', 'approx'):
            cpl.WEIGHTS = w
            q = cpl.cell_quantities(bg, bx, [case], N=4, want=('B',))
            r[w] = {k_: float(q['%s_%s' % (k_, case)][0]) for k_ in ('Eo_3', 'Ei_3', 'B_3_3')}
        cpl.WEIGHTS = 'seed'
        eo, ei = float(Z['Eo4'][n, 3]), float(Z['Ei4'][n, 3])
        row = dict(node=[float(v) for v in c], R_over_Rs=float((Ra / Rs).ravel()[n]), Eo_dump=eo, Ei_dump=ei,
                   new=r['seed'], old=r['approx'],
                   new_ok=bool(r['seed']['Eo_3'] <= eo and r['seed']['Ei_3'] <= ei),
                   new_gap=[1 - r['seed']['Eo_3'] / eo, 1 - r['seed']['Ei_3'] / ei],
                   old_gap=[1 - r['approx']['Eo_3'] / eo, 1 - r['approx']['Ei_3'] / ei],
                   old_above=bool(r['approx']['Eo_3'] > eo or r['approx']['Ei_3'] > ei),
                   B33_new_over_old=r['seed']['B_3_3'] / r['approx']['B_3_3'] - 1)
        rows.append(row); ok_new &= row['new_ok']
        print('%s x=%+.3f R/Rs %.5f | Eo_3 lower: new gap %+.2e old gap %+.2e | Ei_3: new %+.2e old %+.2e | old above the evaluator: %s | B_3_3 new/old-1 %+.3e'
              % (case, c[2], row['R_over_Rs'], row['new_gap'][0], row['old_gap'][0], row['new_gap'][1], row['old_gap'][1],
                 row['old_above'], row['B33_new_over_old']), flush=True)
    out[case] = rows
    neg &= any(r_['old_above'] for r_ in rows) or case == '2A'
print('NEW LOWER ENDS HOLD THE EVALUATOR AT EVERY NODE', ok_new, '| OLD ONES ABOVE IT SOMEWHERE (1A, 1S, 2S)', neg)
json.dump(out, open(os.path.join(S_, 'rwpz', 'chk', 'enode.json'), 'w'), indent=1)
