"""compare the chunk outputs of two test runs of the same cell box by box (by the box's coordinates): bitwise equal?"""
import sys, glob, os, json
import numpy as np


def load(run, tier, plan):
    P = np.load(os.path.join(run, 'L00', plan))
    out = {}
    for f in sorted(glob.glob(os.path.join(run, 'L00', 'out', tier, 'c*.npz'))):
        Z = np.load(f)
        for j, i in enumerate(Z['ids']):
            key = tuple(np.asarray(P['box'][i], float).ravel()) + tuple(np.asarray(P['elem'][i]).ravel())
            out[key] = {k: float(Z[k][j]) for k in Z.files if k not in ('ids', 'meta')}
    return out


a, b = sys.argv[1], sys.argv[2]
res = {}
for tier, plan in (('fine', 'plan.npz'), ('cM_c6', 'coarse_c6.npz'), ('cF_c6', 'coarse_c6.npz')):
    A, B = load(a, tier, plan), load(b, tier, plan)
    common = sorted(set(A) & set(B))
    neq = []
    for k in common:
        for q in A[k]:
            x, y = A[k][q], B[k].get(q)
            if not (x == y or (np.isnan(x) and np.isnan(y))):
                neq.append((q, x, y))
    mr = max([abs(x - y) / max(abs(x), 1e-300) for q, x, y in neq if np.isfinite(x) and np.isfinite(y)] or [0.0])
    res[tier] = dict(boxes_a=len(A), boxes_b=len(B), common=len(common), values=sum(len(A[k]) for k in common),
                     unequal=len(neq), max_rel_diff=mr)
print(json.dumps(res, indent=1))
