"""R-PHI-F addendum check: cells and batches per layout (A both seeds, S1, S2) at d0 and t4, batch 12 and 15,
from element_grid / element_cells / side_of of PHI-F's code (batches per element and chart side)."""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'new'))
import phic as PH
W = {'d0': (2 ** -5, 2 ** -4, 2 ** -4), 't4': (2 ** -4, 2 ** -4, 2 ** -4)}
ELEM = [(1, 'A', i, j) for i in range(2) for j in range(2)] + [(1, 'S1', i, j) for i in range(3) for j in range(2)] + \
       [(2, 'A', i, j) for i in range(2) for j in range(2)] + [(2, 'S2', i, j) for i in range(2) for j in range(2)]
out = {}
for name, w in W.items():
    for (seed, lay, i, j) in ELEM:
        g = PH.element_grid(lay, i, j, *w); cells = PH.element_cells(lay, i, j, *g); sides = PH.side_of(cells)
        r = out.setdefault(name, {}).setdefault(lay, {'cells': 0, 'b12': 0, 'b15': 0, 'elements': 0})
        r['cells'] += len(cells); r['elements'] += 1
        for b in (12, 15):
            r['b%d' % b] += sum(math.ceil(int(np.sum(sides == s)) / b) for s in ('A', 'B'))
print(json.dumps(out))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'A0_counts3.json'), 'w'), indent=1)
