# K3-DEC: the K3 census by element and region, from census.npz (tools/census.py over the copied complete chunks).
# Reads only S/k3dec/census.npz; writes S/k3dec/region.json and prints the tables the report quotes.
# Leaves "that may meet D^kappa" = leaf & may_1A.  Hot = k3 >= 21,332.0333 (the run's rule 'thr', wpd.is_hot).
# Region: side (x <= 0 is side 0, x >= 0 side 1), t row (0..4 by the box's lower t end), sigma row (0..8), within the element.
import json, sys, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
Z = np.load(S + '/k3dec/census.npz')
L = 3791.25; THR = 21332.0333
TOLS = [('1.08L', 1.08 * L), ('1.25L', 1.25 * L), ('1.5L', 1.5 * L), ('1.8L', 1.8 * L), ('2L', 2 * L), ('thr', THR)]
k3 = Z['k3']; leaf = Z['leaf'].astype(bool); may = Z['may'].astype(bool); el = Z['elem']; box = Z['box']; cpu = Z['cpu']; lev = Z['lev']
sel = leaf & may
hot = k3 >= THR
out = {'L': L, 'thr': THR, 'cells': int(len(k3)), 'leaves_may': int(sel.sum()), 'elements': {}}
def rows(m):
    # t row and sigma row indices within the element (by rank of the lower ends among the element's level-0 cells)
    t0 = np.round(box[:, 0, 0], 6); s0 = np.round(box[:, 1, 0], 6)
    tr = np.full(len(k3), -1); sr = np.full(len(k3), -1)
    for e in {tuple(x) for x in el}:
        me = (el[:, 0] == e[0]) & (el[:, 1] == e[1]) & (lev == 0)
        ut = np.unique(t0[me]); us = np.unique(s0[me])
        mm = (el[:, 0] == e[0]) & (el[:, 1] == e[1])
        tr[mm] = np.searchsorted(ut, t0[mm], side='right') - 1; sr[mm] = np.searchsorted(us, s0[mm], side='right') - 1
    return tr, sr
tr, sr = rows(None)
side = (box[:, 2, 0] >= 0).astype(int)
for e in sorted({tuple(x) for x in el}):
    me = (el[:, 0] == e[0]) & (el[:, 1] == e[1]) & sel
    nh = me & ~hot
    q = np.quantile(k3[nh], [0, 0.5, 0.9, 0.99, 1]) if nh.any() else []
    i = np.where(nh)[0][np.argmax(k3[nh])] if nh.any() else None
    rec = dict(leaves=int(me.sum()), hot=int((me & hot).sum()), hot_max=float(k3[me & hot].max()) if (me & hot).any() else None,
               nonhot_q=[float(x) for x in q], sides_read=sorted(set(int(s) for s in side[me])),
               argmax=dict(lev=int(lev[i]), id=int(Z['id'][i]), chunk=int(Z['chunk'][i]), side=int(side[i]), trow=int(tr[i]), srow=int(sr[i]),
                           u=[float(x) for x in Z['u'][i]], v=[float(x) for x in Z['v'][i]], k3=float(k3[i])) if i is not None else None,
               cpu_mean=float(cpu[me].mean()), tol={})
    for nm, T in TOLS:
        m = nh & (k3 > T) if nm != 'thr' else me & hot
        rec['tol'][nm] = dict(n=int(m.sum()), cpu_s=float(cpu[m].sum()),
                              where=sorted({(int(side[j]), int(tr[j]), int(sr[j])) for j in np.where(m)[0]}),
                              u=[float(Z['u'][m][:, 0].min()), float(Z['u'][m][:, 1].max())] if m.any() else None,
                              v=[float(Z['v'][m][:, 0].min()), float(Z['v'][m][:, 1].max())] if m.any() else None)
    # max non-hot k3 by side x t row, and (for the element with the largest values) by sigma row
    grid = {}
    for s_ in (0, 1):
        for t_ in range(5):
            m = nh & (side == s_) & (tr == t_)
            if m.any():
                grid['%d|%d' % (s_, t_)] = [float(k3[m & (sr == r_)].max()) if (m & (sr == r_)).any() else None for r_ in range(9)]
    rec['grid_side_trow_by_srow'] = grid
    out['elements']['%d,%d' % e] = rec
json.dump(out, open(S + '/k3dec/region.json', 'w'), indent=1)
print('leaves with may: %d of %d cells' % (out['leaves_may'], out['cells']))
for e, r in out['elements'].items():
    print('\n(%s): leaves %d, hot %d (max %s), sides read %s, mean CPU %.1f s/cell' % (e, r['leaves'], r['hot'],
          '%.4g' % r['hot_max'] if r['hot_max'] else '-', r['sides_read'], r['cpu_mean']))
    print('  non-hot k3 min/median/p90/p99/max: ' + ' / '.join('%.1f' % x for x in r['nonhot_q']))
    a = r['argmax']; print('  max at L%d id %d chunk %d side %d trow %d srow %d u [%.3f, %.3f] v [%.3f, %.3f]: %.2f' % (
        a['lev'], a['id'], a['chunk'], a['side'], a['trow'], a['srow'], a['u'][0], a['u'][1], a['v'][0], a['v'][1], a['k3']))
    for nm, t in r['tol'].items():
        print('  > %-5s n %4d CPU %8.0f s  rows (side,t,sigma) %s' % (nm, t['n'], t['cpu_s'], t['where'] if len(t['where']) <= 12 else '%d blocks' % len(t['where'])))
    for g, v in r['grid_side_trow_by_srow'].items():
        print('  side|trow %s: %s' % (g, ' '.join('%7.0f' % x if x is not None else '    hot' for x in v)))
