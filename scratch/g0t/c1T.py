"""the fall of the first-order constants C_1(W) by switch 1 (K_rec^r at the face points): python3 c1T.py [TAG]
log10 sup C_1(W) (over all points) in TAG (default the main run _t) against the check run _tchk (faces k_sharp K_rec), at the
check's mu and at the x of the grid; and the fall of the entry C_1 of s_*'s theta-weighted supremum at the optimum."""
import json, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
tg = sys.argv[1] if len(sys.argv) > 1 else '_t'
for N in (6, 4):
    for s, u, nm in CASES:
        try:
            J = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tg)))['%.2f' % float(u)]
            K = json.load(open('levelV_s%d_%d_%s_tchk.json' % (s, N, u)))['%.2f' % float(u)]
        except FileNotFoundError:
            print('L%d %s missing' % (N, nm)); continue
        a, b = J['c1sup'][str(N)], K['c1sup'][str(N)]
        mu = K['rule']['1|-'][10]; xo = J['rule']['1|-'][22]
        rows = {}
        for k_, v_ in b.items():
            m_, x_, n_ = k_.split('|')
            if float(m_) != mu or k_ not in a: continue
            rows.setdefault(x_, {})[n_] = a[k_] - v_
        print('L%d %s (mu %g; optimum x %g):' % (N, nm, mu, xo), ' | '.join('x %s: %s' % (x_, ' '.join('n%s %+.3f' % (n_, d_) for n_, d_ in sorted(r_.items(), key=lambda t: int(t[0]))))
                                                                         for x_, r_ in sorted(rows.items(), key=lambda t: float(t[0]))))
