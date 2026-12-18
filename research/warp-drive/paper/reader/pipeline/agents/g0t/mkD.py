"""writes jobsD.txt: the diagnostic runs at each main optimum (mu, pair, x), both levels (exact floats, repr)."""
import json, sys
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
tag = sys.argv[1] if len(sys.argv) > 1 else '_t'
L = []
for N in (6, 4):
    for s, u in CASES:
        v = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]['rule']['1|-']
        L.append('%d %d %s dg %r %r,%r,%r' % (s, N, u, v[10], v[6], v[7], v[22]))
open('jobsD.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
