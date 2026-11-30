"""python3 mk3.py TAG LEVELS VARIANT [VARIANT ...] > queue: one job per case at each level of LEVELS (e.g. 64 or 4), on the three-value mu grid
around the optimum mu of TAG (the main grid's neighbours; at an end of the grid, the two inner values)."""
import json, sys
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
GR = [1e-4, 3e-5, 1e-5, 3e-6, 1e-6, 3e-7]
tag, lv, vs = sys.argv[1], [int(c) for c in sys.argv[2]], sys.argv[3:]
for V in vs:
    for N in lv:
        for s, u in CASES:
            m = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]['rule']['1|-'][10]
            i = min(range(6), key=lambda k: abs(GR[k] / m - 1)); i = min(max(i, 1), 4)
            print('%d %d %s %s %s' % (s, N, u, V, ','.join('%g' % g for g in GR[i - 1:i + 2])))
