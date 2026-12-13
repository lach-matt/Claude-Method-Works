# K3-DEC: child/parent contraction of k3 once p1A writes level 1 or deeper (run after copychunks.py and census.py).
# For every cell of a level >= 1 in census.npz: its own k3 (k3 of its raw letters, before the min with the parent), the
# parent's stored k3, the ratio, and whether the child lies in the blend strip v in [1.9625, 2.0375] (production's seam
# blend, s1A.cfg) or beside it.  Per element and per kind (strip / beside / interior): the number of parents, children,
# the median and largest own/parent ratio, the largest child k3 per parent against the parent, and how many children stay
# above 21,332.03 (hot) and above (1+TOL) L for TOL 0.08, 0.25, 0.5, 0.8.  Writes contraction.json.  With level 0 only it
# says so and exits 0.  Every own k3 is an upper end PROVED about p1A's background (k3b over the stored raw letters);
# ratios are computed.
import sys, json, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/wpdp'); sys.dont_write_bytecode = True
import wpd
Z = np.load(sys.argv[1] if len(sys.argv) > 1 else S + '/k3dec/census.npz')   # argv[1]: another census (the selftest)
lev = Z['lev']; ids = Z['id']; par = Z['parent']; plev = Z['plev']; k3 = Z['k3']; e = Z['elem']; v = Z['v']; raw = Z['raw']
QN = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
if lev.max() < 1:
    print('level 0 only in the copy: no child/parent pair to measure (rerun after p1A writes level 1)'); sys.exit(0)
own = wpd.k3_case('1A', {q: raw[:, i] for i, q in enumerate(QN)})[0]
key = {(int(lev[i]), int(ids[i])): i for i in range(len(ids))}
L = 3791.25; THR = 21332.0333; SL, SH = 1.9625, 2.0375
def kind(i):
    if v[i, 1] > SL and v[i, 0] < SH: return 'strip'
    if v[i, 1] > SL - 0.2 and v[i, 0] < SH + 0.2: return 'beside'
    return 'interior'
rows = {}
for i in np.where(lev >= 1)[0]:
    j = key.get((int(plev[i]), int(par[i])))
    if j is None: continue
    g = ('%d,%d' % tuple(e[i]), int(lev[i]), kind(i))
    r = rows.setdefault(g, dict(parents=set(), ratio=[], child=[], best={}))
    r['parents'].add(j); r['ratio'].append(own[i] / k3[j]); r['child'].append(own[i])
    r['best'][j] = max(r['best'].get(j, 0.0), own[i])
out = {}
print('elem lev kind     | parents children | own/parent median max | max child / parent (median over parents) | hot | >1.08L >1.25L >1.5L >1.8L')
for g in sorted(rows):
    r = rows[g]; ra = np.array(r['ratio']); ch = np.array(r['child'])
    bp = np.array([r['best'][j] / k3[j] for j in r['best']])
    o = dict(parents=len(r['parents']), children=len(ch), ratio_median=float(np.median(ra)), ratio_max=float(ra.max()),
             maxchild_over_parent_median=float(np.median(bp)), hot=int((ch >= THR).sum()),
             above={t: int((ch > (1 + float(t)) * L).sum()) for t in ('0.08', '0.25', '0.5', '0.8')}, max_child=float(ch.max()))
    out['%s|%d|%s' % g] = o
    print('%-4s %d %-8s | %7d %8d | %8.3f %8.3f | %8.3f | %5d | %s  (max child %.4g)' % (g[0], g[1], g[2], o['parents'], o['children'],
          o['ratio_median'], o['ratio_max'], o['maxchild_over_parent_median'], o['hot'],
          ' '.join('%6d' % o['above'][t] for t in ('0.08', '0.25', '0.5', '0.8')), o['max_child']))
json.dump(out, open(S + '/k3dec/contraction%s.json' % ('_test' if len(sys.argv) > 1 else ''), 'w'), indent=1)
