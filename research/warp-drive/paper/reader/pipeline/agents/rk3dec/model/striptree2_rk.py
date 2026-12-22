import sys; sys.dont_write_bytecode = True
# K3-DEC: striptree.py with the 03:36 probe applied (ESTIMATED).  xprobe.py's PROVED lower ends on u_b(v) (provisional
# background) never pass L and are not peaked at x = 0: the strip's true sup T is about 2,450-3,070 and the interior true
# values are capped at L.  So T is swept over 2,500 and 3,100, every interior/beside true value is min(level-0 value / r0, L),
# c over 4, 8, 16, 32, 64, r0 over 1.3 and 2.0 (L0/1791's overestimate measured at about 2.3 on the probe).  Writes striptree2.json.
# K3-DEC: a model of the tree 'thr' grows under the blend-strip rows, and of what a retol pass costs on top (ESTIMATED).
# Start: the level-0 leaves as read (census.npz).  Unread level-0 leaves ((2,1) side 1, (2,2)) are taken equal to (2,1)'s
# read side 0 ones, hot and non-hot alike (stated assumption; (2,1) side 1's read rows run at 0.97-0.98 of side 0's).
# Children: a refined cell has 8.  At level 1 a strip-row cell has 4 children over the strip (sigma-upper half) and 4 beside
# it; from level 2 on, all 8 children of a strip cell overlap the strip (strip width 0.075 against sigma widths 0.085, 0.043..).
# Child k3 (the model):  child = T + (parent - T) * w / c   for strip children (T: true sup of k3 in the strip),
#                        child = Tn + (parent - Tn) * w / c for an interior or beside cell (Tn = its level-0 value / r0),
# with w over a parent's children (1, 0.8, 0.6, 0.45, 0.35, 0.3, 0.25, 0.2) for the spread of a maximum over sub-boxes.
# A beside child at level 1 starts at its level-0 neighbour's value (the sigma row next to the strip row, same t and x).
# Swept: c (contraction of the excess per level) 4, 8, 16; T 2,000, 5,000, 15,000; r0 (level-0 overestimate of interior
# cells near the seam) 1.3 (WP-D 4.1's 1.47 on 1.6x wider provisional cells; p1A's 4,849-5,254 at L's point) and 1.8.
# 'thr' refines while k3 >= 21,332.03 to maxlev 5; then retol TOL refines every leaf above (1+TOL) L, maxlev 8; 'x' = the
# pass does not end (some leaf's true value is above (1+TOL) L, maxlev 8 is reached, or the pass passes 300,000 cells).
import json, itertools, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
Z = np.load(S + '/rk3dec/model/census_rk.npz')
k3 = Z['k3']; e = Z['elem']; b = Z['box']; lev0 = Z['lev'] == 0; THR = 21332.0333; L = 3791.25
t0 = np.round(b[:, 0, 0], 6); s0 = np.round(b[:, 1, 0], 6); x0 = np.round(b[:, 2, 0], 6); side = b[:, 2, 0] >= 0
idx = {(tuple(e[i]), t0[i], s0[i], x0[i]): i for i in range(len(k3))}
def neighbour(i):
    el = tuple(e[i]); me = (e[:, 0] == el[0]) & (e[:, 1] == el[1]) & lev0
    us = np.unique(s0[me]); r = int(np.searchsorted(us, s0[i])); r2 = r - 1 if r == len(us) - 1 else r + 1
    j = idx.get((el, t0[i], us[r2], x0[i])); return k3[j] if j is not None else np.nan
hot = lev0 & (k3 >= THR)
cells = []        # (k3, kind, neighbour value)
for i in np.where(lev0)[0]:
    cells.append((k3[i], 'strip' if hot[i] else 'interior', neighbour(i) if hot[i] else k3[i]))
s21 = [cells[j] for j, i in enumerate(np.where(lev0)[0]) if tuple(e[i]) == (2, 1) and not side[i]]
# each element filled to its 720 level-0 cells with (2,1) side x <= 0's leaves (unread cells; refreshed census of 03:43)
for el in ((1, 1), (1, 2), (2, 1), (2, 2)):
    nel = int(((e[:, 0] == el[0]) & (e[:, 1] == el[1]) & lev0).sum())
    cells += [s21[q % len(s21)] for q in range(720 - nel)]
W = [1, 0.8, 0.6, 0.45, 0.35, 0.3, 0.25, 0.2]
BUDGET = 300000    # cells per pass; past it the pass is reported as '>3e5' (after the 02:21 incident: never materialise an unbounded tree)
PERLEV = {}
def grow(T, c, r0, start, thr, maxlev):
    leaves = []; added = 0; todo = list(start); PERLEV.clear()
    while todo:
        k, kind, tv, lv = todo.pop()          # tv: the cell's true value (interior/beside) or its level-0 neighbour (strip, level 0)
        if k < thr or lv >= maxlev:
            leaves.append((k, kind, tv, lv)); continue
        if added >= BUDGET:
            return None, added
        added += 8; PERLEV[lv] = PERLEV.get(lv, 0) + 1
        if kind == 'strip':
            ws = W[:4] if lv == 0 else W
            for w in ws: todo.append((T + (k - T) * w / c, 'strip', tv, lv + 1))
            if lv == 0:
                for w in W[:4]: todo.append((tv * (0.85 + 0.15 * w), 'beside', min(tv * (0.85 + 0.15 * w) / r0, L), lv + 1))
        else:
            Tn = tv if lv > 0 else min(k / r0, L)
            for w in W: todo.append((Tn + (k - Tn) * w / c, kind, Tn, lv + 1))
    return leaves, added
res = []
print('model of thr and retol over %d level-0 leaves (%d read)' % (len(cells), int(lev0.sum())))
TOLS = (4.0, 2.0, 1.0, 0.8, 0.25, 0.08)
print('T      c   r0  | thr: cells added  leaves  max leaf k3       leaves >1.8L >1.25L >1.08L | retol %s: cells added (x = no end)' % ' / '.join(map(str, TOLS)))
for T, c, r0 in itertools.product((2500, 3100), (4, 8, 16, 32, 64), (1.3, 2.0)):
    start = [(k, kind, nb, 0) for (k, kind, nb) in cells]
    lv, add = grow(T, c, r0, start, THR, 5); thr_pl = dict(PERLEV)
    if lv is None:
        print('%-6d %-3d %-3.1f | thr: more than %d cells (budget)' % (T, c, r0, BUDGET)); res.append(dict(T=T, c=c, r0=r0, thr_cells='>budget')); continue
    ks = np.array([q[0] for q in lv]); complete = bool((ks < THR).all())
    row = dict(T=T, c=c, r0=r0, thr_cells=add, thr_leaves=len(lv), thr_complete=complete, thr_max=float(ks.max()),
               above={str(t): int((ks > (1 + t) * L).sum()) for t in (0.8, 0.25, 0.08)}, retol={},
               thr_refined_per_level=thr_pl, retol_refined_per_level={})
    for tol in TOLS:
        st = [q for q in lv if q[0] > (1 + tol) * L]
        lv2, add2 = grow(T, c, r0, st, (1 + tol) * L, 8); row['retol_refined_per_level'][str(tol)] = dict(PERLEV)
        row['retol'][str(tol)] = None if (lv2 is None or any(q[0] > (1 + tol) * L for q in lv2)) else add2
    res.append(row)
    f = lambda v: 'x' if v is None else '%d' % v
    print('%-6d %-3d %-3.1f | %6d %7d %10.0f %-14s %7d %6d %6d | %s' % (T, c, r0, add, len(lv), ks.max(), '' if complete else '(not complete)',
          row['above']['0.8'], row['above']['0.25'], row['above']['0.08'], ' / '.join(f(row['retol'][str(t)]) for t in TOLS)))
json.dump(dict(level0_cells=len(cells), read=int(lev0.sum()), rows=res), open(S + '/rk3dec/model/striptree2_rk.json', 'w'), indent=1)
