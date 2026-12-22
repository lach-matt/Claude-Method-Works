"""writes jobsB.txt: the level-6 diagnostic runs at each main optimum (mu, pair, x), then the level-6 prices C_1^k / 2 and
k_sharp / 2, and level 4's kind-1 price. Exact floats (repr) so the run's pair and x match the grid."""
import json
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
L = []
for s, u in CASES:
    v = json.load(open('levelV_s%d_6_%s_s.json' % (s, u)))['%.2f' % float(u)]['rule']['1|-']
    L.append('%d 6 %s dg %r %r,%r,%r' % (s, u, v[10], v[6], v[7], v[22]))
for var in ('c1k', 'ks'):
    L += ['%d 6 %s %s' % (s, u, var) for s, u in CASES]
L += ['%d 4 %s k1w' % (s, u) for s, u in CASES]
open('jobsB.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
