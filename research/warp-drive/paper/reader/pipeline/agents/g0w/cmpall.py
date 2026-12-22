"""python3 cmpall.py TAG REFTAG REFDIR [N...]: every numeric leaf of TAG's record (the u* block) against the reference's at the same
path; prints, per level and case, the number of common leaves, the largest absolute difference and where, the paths only in one
(top-level keys), and the rule key 1|- difference (computed)."""
import json, os, sys, math
tag, rt, rd = sys.argv[1], sys.argv[2], sys.argv[3]
NS = [int(a) for a in sys.argv[4:]] or [6, 4]
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
def leaves(x, p=()):
    if isinstance(x, bool): return
    if isinstance(x, (int, float)): yield p, float(x)
    elif isinstance(x, (list, tuple)):
        for i, y in enumerate(x): yield from leaves(y, p + (i,))
    elif isinstance(x, dict):
        for k in x: yield from leaves(x[k], p + (k,))
for N in NS:
    for s, u, nm in CASES:
        fa = 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag); fb = os.path.join(rd, 'levelV_s%d_%d_%s%s.json' % (s, N, u, rt))
        if not (os.path.exists(fa) and os.path.exists(fb)): continue
        A = json.load(open(fa))['%.2f' % float(u)]; B = json.load(open(fb))['%.2f' % float(u)]
        la = dict(leaves(A)); lb = dict(leaves(B))
        com = [k for k in la if k in lb]
        dm, kw, nd = 0.0, None, 0
        for k in com:
            a, b = la[k], lb[k]
            if math.isnan(a) and math.isnan(b): continue
            d = abs(a - b) if not (math.isinf(a) or math.isinf(b)) else (0.0 if a == b else float('inf'))
            if d > 0: nd += 1
            if d > dm: dm, kw = d, k
        onlyA = sorted(set(k[0] for k in la) - set(k[0] for k in lb)); onlyB = sorted(set(k[0] for k in lb) - set(k[0] for k in la))
        print('L%d %-7s %d common leaves, %d differ, largest %.3g at %s; top keys only here %s, only in ref %s; target %.4f / %.4f' % (
            N, nm, len(com), nd, dm, kw[:4] if kw else '-', onlyA, onlyB, A['rule']['1|-'][0], B['rule']['1|-'][0]))
