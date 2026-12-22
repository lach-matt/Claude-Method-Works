"""r0 = F_(0,0)/(P3 + P0) and rpar, rm by v-bin, all cases (FLOAT): usage stubv.py LOG..."""
import sys, json, numpy as np
bins = [(0.49, 0.51), (0.51, 0.6), (0.6, 0.8), (0.8, 1.2), (1.2, 2.0), (2.0, 3.0), (3.0, 3.6)]
print('| case | ' + ' | '.join('v ∈ [%.2f, %.2f)' % b for b in bins) + ' |')
for fn in sys.argv[1:]:
    d = json.loads([l for l in open(fn) if l.startswith('{')][0]); rows = d['rows']
    v = np.array([r['v'] for r in rows])
    cells = []
    for lo, hi in bins:
        s = (v >= lo) & (v < hi)
        if not s.any():
            cells.append('–'); continue
        r0 = np.array([r['r0'] for r in rows])[s]; ro = np.array([max(r['rm'], r['rpar'], r['rp']) for r in rows])[s]
        cells.append('%.4f / %.3f (%d)' % (r0.max(), ro.max(), s.sum()))
    print('| %s | ' % fn.split('stub_')[1][:-4] + ' | '.join(cells) + ' |')
