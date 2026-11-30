"""prices: python3 prU.py TAG N [BASE] -- per case the target, its gain on BASE (default the G0u main run _u), the optimum's mu, x, s_1^v,
the pair, what binds, the lead of s_*'s theta-weighted supremum (entries C_P0, C_1, the leading entry) and the margins (computed)."""
import json, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
tag, N = sys.argv[1], int(sys.argv[2]); base = sys.argv[3] if len(sys.argv) > 3 else '_u'
EN = ['C_P0', 'C_1', 'entry']
for s, u, nm in CASES:
    try:
        J = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]
        m = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, base)))['%.2f' % float(u)]['rule']['1|-']
    except FileNotFoundError:
        print(nm, 'missing'); continue
    P = J['patt'][str(N)]; v = J['rule']['1|-']
    ss = P['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]]
    e = ss[2:]; o = sorted(range(3), key=lambda i: -e[i])
    print('%s %s: %.3f (%+.3f on %s) | mu %g (base %g) x %g (%g) s1 %.3g t1 %.3g t2 %g sb %g th %g | %s %.2f | f %.3f rho %.3f | s_* sup led by %s by %.3f, then %s by %.3f more (entries %s)' % (
        nm, tag, v[0], v[0] - m[0], base, v[10], m[10], v[22], m[22], v[13], v[6], v[7], v[9], v[5], 's_* binds, closing' if v[12] > 0 else 'closing binds, s_*', abs(v[12]), v[1], v[2],
        EN[o[0]], e[o[0]] - e[o[1]], EN[o[1]], e[o[1]] - e[o[2]], ' '.join('%.3f' % z for z in e)))
