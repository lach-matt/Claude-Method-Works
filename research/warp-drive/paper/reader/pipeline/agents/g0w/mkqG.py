"""python3 mkqG.py TAG LEVELS VARIANT[:K=V,K=V...] ... > queue: one job per case at each level of LEVELS (e.g. 46 or 4), on the
three-value mu grid around the optimum mu of TAG's record (at an end of the full grid, the end and its two neighbours); options
after ':' are passed as env to runG.sh (default G0V_NWD=0.5; give G0V_SUF). A variant may be restricted to cases with @1A2A1S2S."""
import json, sys
CASES = [(1, '-2.0', '1A'), (2, '-2.0', '2A'), (1, '-1.1', '1S'), (2, '-1.1', '2S')]
GR = [1e-4, 3e-5, 1e-5, 3e-6, 1e-6, 3e-7]
tag, lv, vs = sys.argv[1], [int(c) for c in sys.argv[2]], sys.argv[3:]
for V in vs:
    V, _, only = V.partition('@')
    var, _, opt = V.partition(':')
    env = ' '.join(['G0V_NWD=0.5'] + (opt.split(',') if opt else []))
    for N in lv:
        for s, u, nm in CASES:
            if only and nm not in only: continue
            m = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]['rule']['1|-'][10]
            i = min(range(6), key=lambda k: abs(GR[k] / m - 1)); i = min(max(i, 1), 4)
            print('%d %d %s %s %s %s' % (s, N, u, var, ','.join('%g' % g for g in GR[i - 1:i + 2]), env))
