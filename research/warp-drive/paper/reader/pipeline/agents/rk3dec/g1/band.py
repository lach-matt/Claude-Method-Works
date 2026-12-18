# R-K3-DEC: which level-0 store cells meet WP-G1's twelve top stub rectangles (diag_store.json 3f4896ac), and their letters.
# WP-PROV2's store provider takes, per (rectangle, x piece), the max of each upper letter over every leaf meeting it
# (storeprov.py enclose_parts).  Reads K3-DEC's census.npz (0941c0d5: per cell u, v, box, elem, k3, let) read only.
# usage: band.py CENSUS.npz DIAG.json OUT.json
import sys, json, numpy as np
sys.dont_write_bytecode = True
Z = np.load(sys.argv[1]); D = json.load(open(sys.argv[2]))
QN = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
THR = 21332.0333
u = Z['u']; v = Z['v']; b = Z['box']; e = Z['elem']; k3 = Z['k3']; let = Z['let']; lev = Z['lev']
srow = {}
for el in set(map(tuple, e)):
    m = (e[:, 0] == el[0]) & (e[:, 1] == el[1])
    us = np.unique(np.round(b[m, 1, 0], 9)); srow[el] = us
out = []
print('u range', float(u.min()), float(u.max()), 'v range', float(v.min()), float(v.max()), 'cells', len(k3), 'levels', sorted(set(lev.tolist())))
for tc in D['top_cells']:
    u0, u1, v0, v1 = tc['box']; x0, x1 = tc['x_piece']
    m = (u[:, 0] < u1) & (u[:, 1] > u0) & (v[:, 0] < v1) & (v[:, 1] > v0) & (b[:, 2, 0] < x1) & (b[:, 2, 1] > x0)
    rows = []
    for i in np.where(m)[0]:
        el = tuple(int(q) for q in e[i]); sr = int(np.searchsorted(srow[el], round(b[i, 1, 0], 9)))
        ov = min(v[i, 1], v1) - max(v[i, 0], v0)
        rows.append(dict(id=int(Z['id'][i]), lev=int(lev[i]), elem=el, srow=sr, hot=bool(k3[i] >= THR), k3=float(k3[i]), v=[float(v[i, 0]), float(v[i, 1])],
                         u=[float(u[i, 0]), float(u[i, 1])], x=[float(b[i, 2, 0]), float(b[i, 2, 1])], v_overlap=float(ov),
                         log10_let={QN[q]: round(float(np.log10(let[i, q])), 3) for q in range(7) if let[i, q] > 0}))
    hot = [r for r in rows if r['hot']]; cold = [r for r in rows if not r['hot']]
    gap = {}
    if hot and cold:
        for q in ('L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3'):
            gap[q] = round(max(r['log10_let'].get(q, -99) for r in hot) - max(r['log10_let'].get(q, -99) for r in cold), 3)
    out.append(dict(stub_box=tc['box'], x_piece=tc['x_piece'], store_over_stub=tc['letters_log10_store_over_stub_at_piece'],
                    cells=rows, n_hot=len(hot), n_cold=len(cold), log10_hot_max_over_cold_max=gap))
    print('stub u [%.3f, %.3f] v [%.5f, %.5f] x [%g, %g]: %d cells (%d hot)' % (u0, u1, v0, v1, x0, x1, len(rows), len(hot)))
    for r in rows:
        print('   L%d/%d %s srow %d %s k3 %.6g v [%.5f, %.5f] overlap %.5f  log10 L3 %s LR3 %s L1 %s' % (r['lev'], r['id'], r['elem'], r['srow'],
              'HOT ' if r['hot'] else 'cold', r['k3'], r['v'][0], r['v'][1], r['v_overlap'], r['log10_let'].get('L3'),
              r['log10_let'].get('LR3'), r['log10_let'].get('L1')))
    print('   hot max over cold max (decades):', gap, '  WP-G1 store over stub:', tc['letters_log10_store_over_stub_at_piece'])
json.dump(out, open(sys.argv[3], 'w'), indent=1)
