"""R-PHI-F: cells per element at the eight widths from element_grid / element_cells / side_of of PHI-F's code, and the
number of batches gphi_element forms (per chart side, ceil(cells/batch)) at batch 12 and 15."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'new'))
import phic as PH
W = [('d0', (2 ** -5, 2 ** -4, 2 ** -4)), ('t4', (2 ** -4, 2 ** -4, 2 ** -4)), ('s3', (2 ** -5, 2 ** -3, 2 ** -4)),
     ('x3', (2 ** -5, 2 ** -4, 2 ** -3)), ('sx3', (2 ** -5, 2 ** -3, 2 ** -3)), ('t4s3', (2 ** -4, 2 ** -3, 2 ** -4)),
     ('t4x3', (2 ** -4, 2 ** -4, 2 ** -3)), ('t4sx3', (2 ** -4, 2 ** -3, 2 ** -3))]
ELEM = {1: [('A', i, j) for i in range(2) for j in range(2)] + [('S1', i, j) for i in range(3) for j in range(2)],
        2: [('A', i, j) for i in range(2) for j in range(2)] + [('S2', i, j) for i in range(2) for j in range(2)]}
for name, w in W:
    tot = [0, 0]; nb = {12: 0, 15: 0}; grids = {}
    for seed, els in ELEM.items():
        for (lay, i, j) in els:
            g = PH.element_grid(lay, i, j, *w)
            cells = PH.element_cells(lay, i, j, *g)
            n = len(cells); assert n == g[0] * g[1] * 2 * g[2]
            sides = PH.side_of(cells)
            for b in nb:
                nb[b] += sum(math.ceil(int(np.sum(sides == s)) / b) for s in ('A', 'B'))
            tot[seed - 1] += n
            grids.setdefault(lay, set()).add(tuple(g))
    print('%-6s seed1 %d seed2 %d total %d  batches@12 %d @15 %d  grids %s' % (name, tot[0], tot[1], sum(tot), nb[12], nb[15],
          {k: sorted(v) for k, v in grids.items()}), flush=True)
# use boxes per layout (t and sigma extents), to see why every element of a layout has the same grid
for lay in ('A', 'S1', 'S2'):
    print(lay, 'use', PH.LAY[lay]['use'], 'VBOX', PH.VBOX if hasattr(PH, 'VBOX') else None)
