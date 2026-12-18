"""WP-AX: containment and widths from val/pts_s*.jsonl (FLOAT points against the computed cell enclosures)"""
import json, sys, math, glob
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpax/val/'
rows = []
for f in sorted(glob.glob(S + 'pts_s*.jsonl')):
    rows += [json.loads(l) for l in open(f)]
KEYS = ['Maleph', 'A_1_0', 'A_2_0', 'A_2_1', 'A_3_0', 'A_3_1', 'A_3_2', 'M_0', 'M_1', 'M_2', 'H_0', 'H_1', 'FD_0', 'FD_1', 'FD_2', 'FY_0', 'FY_1', 'FY_2']
print('points', len(rows), 'all contained', all(r['contained'] for r in rows), 'worst ratio', min(r['worst'] for r in rows))
bad = [(r['tag'], r['corner'], k) for r in rows for k, v in r['ratio'].items() if v < 1]
print('not contained:', bad[:20])
# widths: ratio upper / true at the first point of each cell (shared point in the chains)
print('%-12s' % 'cell' + ''.join('%9s' % k for k in KEYS))
seen = set()
for r in rows:
    if r['tag'] in seen:
        continue
    seen.add(r['tag'])
    print('%-12s' % r['tag'] + ''.join('%9.3g' % r['ratio'].get(k, float('nan')) for k in KEYS))
# largest off-diagonal enclosure / true, and enclosure / RouteA-at-point
print()
for r in rows:
    if r['corner'] != 0:
        continue
    off = ['A_1_0', 'A_2_0', 'A_2_1', 'A_3_0', 'A_3_1', 'A_3_2']
    print('%-12s off-diag enc/true max %.3g  min %.3g   Maleph enc/true %.3g' % (r['tag'], max(r['ratio'][k] for k in off), min(r['ratio'][k] for k in off), r['ratio']['Maleph']))
