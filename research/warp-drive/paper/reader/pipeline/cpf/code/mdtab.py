"""markdown tables from val.py outputs (FLOAT): per quantity and level, the excess of the upper end over the largest float
value at the points inside the cell (median and max over the centres), the containment count, and k(target) per x
(precan's rule: log-linear between levels, slope -1 beyond the finest).  usage: mdtab.py TARGET% LABEL VAL.json [...]"""
import sys, json, math
import numpy as np
tgt = float(sys.argv[1]) / 100; label = sys.argv[2]
rows = []; nchk = 0; npts = 0; bad = 0
for fn in sys.argv[3:]:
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
            nchk += 1; npts += len(vals); bad += U[i] < max(vals)
            rows.append(dict(seed=R['seed'], c=c, k=k, q=q, e=U[i] / max(vals) - 1))
def kneed(d):
    ks = sorted(d); e = [max(d[k], 1e-12) for k in ks]
    if e[0] <= tgt:
        return ks[0]
    for a, b, ea, eb in zip(ks, ks[1:], e, e[1:]):
        if eb <= tgt:
            return a + (b - a) * (math.log(ea) - math.log(tgt)) / (math.log(ea) - math.log(tgt) + math.log(tgt) - math.log(eb))
    return ks[-1] + math.log2(e[-1] / tgt)
qs = [q for q in ['F_0_p', 'F_0_m', 'F_0_par', 'F_0_0', 'FD_0', 'F_1_p', 'F_1_m', 'F_1_par', 'F_1_0', 'FD_1',
                  'F_2_p', 'F_2_m', 'F_2_par', 'F_2_0', 'FD_2'] if any(r['q'] == q for r in rows)]
ks = sorted(set(r['k'] for r in rows))
print('**%s** — containment: %d upper ends, %d point checks, %d failures.\n' % (label, nchk, npts, bad))
print('| quantity | ' + ' | '.join('2^-%d med / max' % k for k in ks) + ' | k(%.3g %%) worst | at x |' % (100 * tgt))
print('|---|' + '---|' * len(ks) + '---|---|')
for q in qs:
    cells = {}
    for r in rows:
        if r['q'] == q:
            cells.setdefault((r['seed'], r['c']), {})[r['k']] = r['e']
    cols = []
    for k in ks:
        e = np.array([d[k] for d in cells.values() if k in d])
        cols.append('%.3g / %.3g %%' % (100 * np.median(e), 100 * e.max()))
    kk = sorted(((kneed(d), key) for key, d in cells.items()), reverse=True)
    print('| `%s` | %s | %.2f | %s |' % (q, ' | '.join(cols), kk[0][0], '%.4g' % kk[0][1][1][2]))
xs = sorted(set(r['c'][2] for r in rows))
print('\nk(%.3g %%) by x (worst over the (t, s) centres):\n' % (100 * tgt))
print('| quantity | ' + ' | '.join('x = %.4g' % x for x in xs) + ' |')
print('|---|' + '---|' * len(xs))
for q in qs:
    cells = {}
    for r in rows:
        if r['q'] == q:
            cells.setdefault((r['seed'], r['c']), {})[r['k']] = r['e']
    byx = {x: max(kneed(d) for key, d in cells.items() if key[1][2] == x) for x in xs}
    print('| `%s` | %s |' % (q, ' | '.join('%.2f' % byx[x] for x in xs)))
