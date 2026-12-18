"""sumH.py N TAG... : target, gain on G0w H, optimum and caps per case (computed, from the records)"""
import json, os, sys, math
N = int(sys.argv[1]); TAGS = sys.argv[2:]
H = {6: [-27.544, -25.312, -36.473, -31.904], 4: [-20.749, -19.566, -27.812, -24.632]}
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
for tag in TAGS:
    for i, (s, u) in enumerate(CASES):
        f = 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag)
        if not os.path.exists(f): continue
        r = json.load(open(f))['%.2f' % float(u)]['rule']['1|-']
        cap = r[-1]
        print('%-10s s%d %s: %.3f (%+.3f) f %.2f rho %.2f by %d | s1 %.3g x %.3g(%.3g) pair %.4g/%.4g sb %g mu %g th %g sp %g gap %.2f | k3 %.0f k3h %.3g sbh %.3g capv %.3g cK %.3g route %s' % (
            tag, s, u, r[0], r[0] - H[N][i], r[1], r[2], r[3], r[13], r[22], r[21], r[6], r[7], r[9], r[10], r[5], r[11], r[12],
            cap.get('k3', 0), cap.get('k3h', 0), cap.get('sbh', 0), cap.get('capv', 0), cap.get('cK', 0), cap.get('route')))
