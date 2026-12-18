"""WP-CPF2 (C): what an interior cell's value buys its children through the meet, measured on stored sidecars.
For every child cell with a parent and every quantity: does the parent bind (Q_parent < Q_raw), and the ratio
Q_raw / Q_parent (> 1 when the parent binds).  usage: meetstat.py OUT.json RUN:NAME [RUN:NAME ...]"""
import sys, os, json, glob
import numpy as np
out = sys.argv[1]
res = {}
for spec in sys.argv[2:]:
    run, name = spec.rsplit(':', 1)
    S = {}
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.npz'))):
        sc = f[:-4] + '.' + name + '.npz'
        if not os.path.exists(sc):
            continue
        L = int(os.path.basename(os.path.dirname(f))[1:])
        Z = np.load(f); E = np.load(sc)
        qs = [k for k in E.files if k.startswith(('F_', 'FD_', 'FY_')) and not k.endswith('_raw')]
        for i, cid in enumerate(Z['id']):
            S[(L, int(cid))] = dict(parent=int(Z['parent'][i]), plev=int(Z['plev'][i]) if 'plev' in Z.files else L - 1,
                                    v={q: (float(E[q + '_raw'][i]), float(E[q][i])) for q in qs})
    tot = 0; bind = 0; worst = {}; ratios = []
    per_q = {}
    for (L, cid), d in S.items():
        if d['parent'] < 0:
            continue
        pk = (d['plev'], d['parent'])
        if pk not in S:
            continue
        for q, (raw, val) in d['v'].items():
            pq = S[pk]['v'][q][1]
            if not np.isfinite(raw) and not np.isfinite(pq):
                continue
            tot += 1
            r = raw / pq if np.isfinite(pq) and pq > 0 else 0.0
            ratios.append(r)
            per_q.setdefault(q, []).append(r)
            if pq < raw:
                bind += 1
                worst[q] = max(worst.get(q, 0.0), r)
    res[spec] = dict(cells=len(S), children=sum(1 for d in S.values() if d['parent'] >= 0), pairs=tot, parent_binds=bind,
                     ratio_raw_over_parent=dict(min=float(min(ratios)) if ratios else None, median=float(np.median(ratios)) if ratios else None,
                                                max=float(max(ratios)) if ratios else None),
                     per_quantity_max_ratio={q: float(max(v)) for q, v in sorted(per_q.items())}, worst_binding=worst)
    print(spec, json.dumps(res[spec]))
json.dump(res, open(out, 'w'), indent=1)
