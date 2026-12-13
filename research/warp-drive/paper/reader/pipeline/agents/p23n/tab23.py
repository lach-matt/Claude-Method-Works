"""tab23.py N TAG : one line per case: target (gain), s1, x, sb, pair, mu, closing gap, lead, which cap binds (computed)"""
import json, os, sys, math, subprocess
N = int(sys.argv[1]); tag = sys.argv[2]
H = {6: [-27.544, -25.312, -36.473, -31.904], 4: [-20.749, -19.566, -27.812, -24.632]}
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
ENT = {4: ('C_P0', 'C_1', 'k_rec'), 6: ('C_P0', 'C_1', 'M2')}
for i, (s, u, nm) in enumerate(CASES):
    f = 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag)
    if not os.path.exists(f): print(nm, 'missing'); continue
    J = json.load(open(f))['%.2f' % float(u)]; r = J['rule']['1|-']; cap = r[-1]
    P = J.get('patt', {}).get(str(N), {}).get('%g' % r[10], {})
    ss = P.get('ssup', {}).get('%g|%g' % (r[6], r[7]), {}).get('%g' % r[22])
    ld = '-'
    if ss:
        e = ss[2:]; o = sorted(range(3), key=lambda k: -e[k]); ld = '%s by %.3f over %s' % (ENT[N][o[0]], e[o[0]] - e[o[1]], ENT[N][o[1]])
    s1 = r[13]; caps = {'sb': r[9] if 'P23SB' else r[9] / 2, 'capv': cap['capv'], 'cK': cap['cK']}
    which = min(caps, key=caps.get) if abs(min(caps.values()) - s1) / s1 < 1e-6 else 'x (free)'
    print('%s: %.3f (%+.3f) f %.2f rho %.2f by %s | s1 %.3g [%s] x %.3g grid %.3g | sb %g pair %.4g/%.4g mu %g th %g sp %g | closing %.2f | lead %s | k3 %.0f capv %.3g' % (
        nm, r[0], r[0] - H[N][i], r[1], r[2], {0: 'eps', 1: 'r', 2: 's_*'}[r[3]], s1, which, r[21], r[22], r[9], r[6], r[7], r[10], r[5], r[11], r[12], ld, cap['k3'], cap['capv']))
