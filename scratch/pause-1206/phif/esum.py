"""PHI-F: one table over several t1w outputs (ordinary sites or the special ones).  usage: esum.py OUT.json ...
Per site, at k = kmax (and the worst over k >= 1): min / r4 on each default tile (range), and the loss of each wide cell
under min: wide / max of the default tiles it covers, for Gmax and Gw; min's per-cell picks (cells that took rinv4)."""
import sys, json, numpy as np
COVER = {'t4': [(0, 0, 0), (1, 0, 0)], 's3': [(0, 0, 0), (0, 1, 0)], 'x3': [(0, 0, 0), (0, 0, 1)],
         'sx3': [(0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)], 't4sx3': [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]}
tile = lambda a, b, c: 'd0%d' % (4 * a + 2 * b + c)
agg = {}
print('%-18s %4s | %-23s | %s' % ('site', 'k', 'min/r4 on d0 tiles Gmax;Gw', ' '.join('%-13s' % w for w in COVER)))
for p in sys.argv[1:]:
    d = json.load(open(p)); K = d['kmax']; R = d['runs']
    name = p.split('/')[-1].replace('.json', '').replace('t1_', '')
    mn = R.get('min', {}).get('rows', {}); r4 = R.get('r4', {}).get('rows', {})
    picks = [sum(v.get('irho_rinv4_cells', 0) for v in b['timing'].values() if isinstance(v, dict)) for b in R.get('min', {}).get('batches', [])]
    for k in range(1, K + 1):
        rat = [(mn[t]['Gmax'][k] / r4[t]['Gmax'][k], mn[t]['Gw'][k] / r4[t]['Gw'][k]) for t in mn if t.startswith('d0') and t in r4
               and 'Gmax' in mn[t] and 'Gmax' in r4[t]]
        s = '%.4f-%.4f;%.4f-%.4f' % (min(r[0] for r in rat), max(r[0] for r in rat), min(r[1] for r in rat), max(r[1] for r in rat)) if rat else '-'
        cols = []
        for w, cov in COVER.items():
            if w in mn and 'Gmax' in mn[w] and all(tile(*t) in mn and 'Gmax' in mn[tile(*t)] for t in cov):
                gm = max(mn[tile(*t)]['Gmax'][k] for t in cov); gw = max(mn[tile(*t)]['Gw'][k] for t in cov)
                a, b = mn[w]['Gmax'][k] / gm, mn[w]['Gw'][k] / gw
                cols.append('%.3f;%.3f' % (a, b)); agg.setdefault((w, k), []).append((a, b, name))
            else:
                cols.append('-')
        if rat:
            agg.setdefault(('m/r4', k), []).extend([(r[0], r[1], name) for r in rat])
        print('%-18s %4d | %-23s | %s' % (name, k, s, ' '.join('%-13s' % c for c in cols)))
    pk = [sum(x) if isinstance(x, list) else x for x in picks]
    print('%-18s picks (cells taking rinv4 / cells): %s' % ('', ', '.join('%s/%d' % (a, len(b['labels'])) for a, b in zip(pk, R.get('min', {}).get('batches', [])))))
print('--- over all files: range (min, max) and the file of the max')
for (w, k), v in sorted(agg.items(), key=lambda x: (x[0][1], x[0][0])):
    a = np.array([x[0] for x in v]); b = np.array([x[1] for x in v])
    print('  k%d %-6s Gmax %.4f..%.4f (max at %s)  Gw %.4f..%.4f (max at %s)  n=%d' % (k, w, a.min(), a.max(), v[int(a.argmax())][2],
                                                                              b.min(), b.max(), v[int(b.argmax())][2], len(v)))
