"""prices: python3 prS.py TAG N -- per case the target, its gain on the main run, the optimum's mu, x, s_1^v, the pair, which
cap holds s_1^v, what binds, and the lead of s_*'s theta-weighted supremum after the scaling."""
import json, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
tag, N = sys.argv[1], int(sys.argv[2])
EN = ['C_P0', 'C_1', 'entry']
for s, u, nm in CASES:
    try:
        v = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]
    except FileNotFoundError:
        print(nm, 'missing'); continue
    P = v['patt'][str(N)]; v = v['rule']['1|-']
    m = json.load(open('levelV_s%d_%d_%s_s.json' % (s, N, u)))['%.2f' % float(u)]['rule']['1|-']
    rf = v[29]; caps = {'k3': rf['k3h'], 'sflat': rf['sbh'], 'cK': rf['cK'], 'theta': rf['capv']}
    held = min(caps, key=caps.get)
    ss = P['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]]
    print('%s %s: %.3f (%+.3f on main) | mu %g x %g (main %g) s1 %.3g (main %.3g, x%.2f) held by %s | t1 %.3g t2 %g sb %g | %s %.2f | rho %.2f | s_* sup led by %s by %.3f (entries %s)' % (
        nm, tag, v[0], v[0] - m[0], v[10], v[22], m[22], v[13], m[13], v[13] / m[13], held, v[6], v[7], v[9], 's_* binds, closing' if v[12] > 0 else 'closing binds, s_*', abs(v[12]), v[2],
        EN[ss[0]], ss[1], ' '.join('%.3f' % z for z in ss[2:])))
