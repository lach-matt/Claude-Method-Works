"""python3 mkU.py TAG DIR VARIANT [VARIANT ...] > queue: one dg job per case and level at the optimum (mu, pair, x) of TAG in DIR (exact floats)."""
import json, sys, os
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
tag, d, vs = sys.argv[1], sys.argv[2], sys.argv[3:]
for V in vs:
    for N in (6, 4):
        for s, u in CASES:
            v = json.load(open(os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag))))['%.2f' % float(u)]['rule']['1|-']
            print('%d %d %s %s %r %r,%r,%r' % (s, N, u, V, v[10], v[6], v[7], v[22]))
