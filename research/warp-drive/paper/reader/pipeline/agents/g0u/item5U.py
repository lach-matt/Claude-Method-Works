"""item 5: f (weighted, orders <= N) and rho (unweighted, orders <= N-1) apart at the max-min optimum, with its parameters;
rho's three bounds (eps / r / s_*) and f's two (closing / s_*). python3 item5U.py [TAG]"""
import json, sys
CASES = [(1, '-2.0', '(1, D_A)'), (2, '-1.1', '(2, D*)'), (1, '-1.1', '(1, D*)'), (2, '-2.0', '(2, D_A)')]
tag = sys.argv[1] if len(sys.argv) > 1 else '_u'
for N in (4, 6):
    for s, u, nm in CASES:
        v = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]['rule']['1|-']
        f, r = v[1], v[2]; gap = v[12]
        print('L%d %s: f %.3f rho %.3f stricter %s by %.2f | 1/10: f %.2f rho %.2f | mu %g x %g s1 %.3g t1 %.3g t2 %g sb %g th %g r %g split %g eta0 1e%.2f route %s y-s %g | f by %s (other %.2f away) | rho bounds eps %.2f r %.2f s* %.2f' % (
            N, nm, f, r, 'f' if f < r else 'rho', abs(f - r), f - 1, r - 1, v[10], v[22], v[13], v[6], v[7], v[9], v[5], v[8], v[11], v[4], v[29].get('route'), v[25],
            's_*' if gap > 0 else 'closing', abs(gap), v[15], v[16], v[17]))
