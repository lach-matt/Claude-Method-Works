"""python3 cmpdiff.py TAG REFTAG REFDIR N SEED USTAR: the differing numeric leaves of TAG's record against the reference's,
grouped by their first two path keys, and for rule keys the mu of each side's record (computed)."""
import json, sys, math, collections
tag, rt, rd, N, s, u = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
def leaves(x, p=()):
    if isinstance(x, bool): return
    if isinstance(x, (int, float)): yield p, float(x)
    elif isinstance(x, (list, tuple)):
        for i, y in enumerate(x): yield from leaves(y, p + (i,))
    elif isinstance(x, dict):
        for k in x: yield from leaves(x[k], p + (k,))
A = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]
B = json.load(open('%s/levelV_s%d_%d_%s%s.json' % (rd, s, N, u, rt)))['%.2f' % float(u)]
la, lb = dict(leaves(A)), dict(leaves(B))
g = collections.Counter(); mus = {}
for k in la:
    if k in lb and not (la[k] == lb[k] or (math.isnan(la[k]) and math.isnan(lb[k]))):
        g[k[:2]] += 1
        if k[0].startswith('rule'): mus[k[:2]] = (A[k[0]][k[1]][10], B[k[0]][k[1]][10])
for k, n in sorted(g.items(), key=str):
    print(k, n, ('mu here %g, ref %g' % mus[k]) if k in mus else '')
