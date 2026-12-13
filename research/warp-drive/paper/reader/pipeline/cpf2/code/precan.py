"""precision from val.py output: per quantity and centre, the excess of the upper end over the largest sampled float
value inside the cell (FLOAT) at each level k, and the k at which it meets a target, by log-linear interpolation in k
between measured levels (extrapolated at slope -1 per level, the observed linear-in-h law, beyond the finest).
usage: precan.py TARGET_PERCENT VAL.json [...]   (prints per quantity: worst over centres, and the per-x table)"""
import sys, json, math
import numpy as np
tgt = float(sys.argv[1]) / 100
rows = {}
for fn in sys.argv[2:]:
    R = json.load(open(fn))
    cen = []
    for c in R['cells']:
        if tuple(c['c']) not in cen:
            cen.append(tuple(c['c']))
    for i, cell in enumerate(R['cells']):
        c = tuple(cell['c']); k = cell['k']; ic = cen.index(c)
        inside = [f for f in R['float'] if f['owner'][0] == ic and (f['owner'][1] is None or f['owner'][1] >= k)]
        for q, U in R['tmk'].items():
            vals = [f['vals'][q] for f in inside if q in f['vals']]
            if not vals:
                continue
            rows.setdefault((q, R['seed'], c), {})[k] = U[i] / max(vals) - 1
def kneed(d):
    ks = sorted(d)
    e = [max(d[k], 1e-12) for k in ks]
    if e[0] <= tgt:
        return ks[0]
    for a, b, ea, eb in zip(ks, ks[1:], e, e[1:]):
        if eb <= tgt:
            return a + (b - a) * (math.log(ea) - math.log(tgt)) / (math.log(ea) - math.log(eb))
    return ks[-1] + math.log2(e[-1] / tgt)
out = {}
for (q, seed, c), d in rows.items():
    out.setdefault(q, []).append((kneed(d), seed, c, d))
for q in sorted(out):
    L = sorted(out[q], key=lambda r: -r[0])
    kn, seed, c, d = L[0]
    print('%-8s k(%.3f%%) worst %.2f at seed %d (t,s,x)=(%.4f,%.4f,%.4f); excess there %s' % (
        q, 100 * tgt, kn, seed, c[0], c[1], c[2], ' / '.join('2^-%d %.3f%%' % (k, 100 * v) for k, v in sorted(d.items()))))
    print('         by x: ' + '  '.join('x=%.3f:%.2f' % (r[2][2], r[0]) for r in sorted(L, key=lambda r: (r[1], r[2]))))
