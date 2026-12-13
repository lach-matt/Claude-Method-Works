"""analysis of val.py output: containment (every float value at a point inside a cell <= the cell's upper end), excess
of the upper end over the centre value and over the largest sampled value inside the cell, per level; lemma (c) at
the points.  usage: valan.py VAL.json [VAL2.json ...]   (prints a JSON summary and a table)"""
import sys, json, math
import numpy as np
rows = []; bad = []; lemc = []
for fn in sys.argv[1:]:
    R = json.load(open(fn))
    seed = R['seed']
    cen = []
    for c in R['cells']:
        if tuple(c['c']) not in cen:
            cen.append(tuple(c['c']))
    fl = R['float']
    for i, cell in enumerate(R['cells']):
        c = tuple(cell['c']); k = cell['k']; ic = cen.index(c)
        inside = [f for f in fl if f['owner'][0] == ic and (f['owner'][1] is None or f['owner'][1] >= k)]
        centre = [f for f in inside if f['owner'][1] is None][0]['vals']
        for q, U in R['tmk'].items():
            U = U[i]
            if q not in centre:
                continue
            vals = [f['vals'][q] for f in inside if q in f['vals']]
            mx = max(vals)
            ok = U >= mx
            if not ok:
                bad.append(dict(file=fn, seed=seed, c=c, k=k, q=q, U=U, max=mx))
            rows.append(dict(seed=seed, t=c[0], s=c[1], x=c[2], k=k, q=q, U=U, centre=centre[q], max=mx, n=len(vals),
                             exc_c=U / centre[q] - 1, exc_m=U / mx - 1))
    for f in fl:
        v = f['vals']
        for m in range(4):
            if 'FD_%d' % m in v:
                lemc.append(max(v['F_%d_p' % m] / (v['FD_%d' % m] / math.sqrt(2)), v['F_%d_m' % m] / (v['FD_%d' % m] / math.sqrt(2)),
                                v['F_%d_par' % m] / v['FD_%d' % m]))
print(json.dumps(dict(ncheck=len(rows), npoints_checks=sum(r['n'] for r in rows), fail=bad, lemc_max=max(lemc) if lemc else None)))
qs = sorted(set(r['q'] for r in rows), key=lambda s: (s[-3:] if False else s))
for q in qs:
    for k in sorted(set(r['k'] for r in rows)):
        sel = [r for r in rows if r['q'] == q and r['k'] == k]
        if not sel:
            continue
        ec = np.array([r['exc_c'] for r in sel]); em = np.array([r['exc_m'] for r in sel])
        print('%-8s 2^-%-2d n=%3d  excess vs centre: median %.4f%% max %.4f%%   vs sampled max: median %.4f%% max %.4f%% min %.4f%%' % (
            q, k, len(sel), 100 * np.median(ec), 100 * ec.max(), 100 * np.median(em), 100 * em.max(), 100 * em.min()))
