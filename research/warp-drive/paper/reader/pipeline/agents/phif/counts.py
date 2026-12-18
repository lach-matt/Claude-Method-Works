"""PHI-F task 2/4: cells per element (element_grid at each candidate width), all 14 elements of both seeds."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from cost import W, ELEM
names = list(W)
print('| element | ' + ' | '.join(n.split()[0] for n in names) + ' |')
print('|---|' + '---|' * len(names))
tot = {n: [0, 0] for n in names}
for seed, els in ELEM.items():
    for (lay, i, j) in els:
        row = []
        for n in names:
            g = PH.element_grid(lay, i, j, *W[n]); c = g[0] * g[1] * 2 * g[2]
            tot[n][seed - 1] += c; row.append('%d (%dx%dx%d)' % (c, g[0], g[1], 2 * g[2]))
        print('| seed %d %s(%d,%d) | %s |' % (seed, lay, i, j, ' | '.join(row)))
for s in (0, 1):
    print('| seed %d total | %s |' % (s + 1, ' | '.join('%d' % tot[n][s] for n in names)))
print('| both seeds | %s |' % ' | '.join('%d (x%.2f)' % (sum(tot[n]), 30528 / sum(tot[n])) for n in names))
