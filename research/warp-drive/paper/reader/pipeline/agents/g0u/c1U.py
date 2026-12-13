"""the falls of the one-word and family first-order constants: python3 c1U.py [TAG [REF]] -- log10 sup C_1(W) (over all points) in TAG
(default _u) against REF (default the check _uchk = G0t), at the mu of TAG's optimum (and every common mu) and the x of the record."""
import json, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
tg = sys.argv[1] if len(sys.argv) > 1 else '_u'; rf = sys.argv[2] if len(sys.argv) > 2 else '_uchk'
for N in (6, 4):
    for s, u, nm in CASES:
        try:
            J = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tg)))['%.2f' % float(u)]
            K = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, rf)))['%.2f' % float(u)]
        except FileNotFoundError:
            print('L%d %s missing' % (N, nm)); continue
        a, b = J['c1sup'][str(N)], K['c1sup'][str(N)]
        mu = J['rule']['1|-'][10]; xo = J['rule']['1|-'][22]; muk = K['rule']['1|-'][10]; xk = K['rule']['1|-'][22]
        for mm in sorted(set([mu, muk])):
            rows = {}
            for k_, v_ in b.items():
                m_, x_, n_ = k_.split('|')
                if float(m_) != mm or k_ not in a: continue
                rows.setdefault(x_, {})[n_] = a[k_] - v_
            print('L%d %s (mu %g; optimum x %g, ref optimum mu %g x %g):' % (N, nm, mm, xo, muk, xk), ' | '.join('x %s: %s' % (x_, ' '.join('n%s %+.3f' % (n_, d_) for n_, d_ in sorted(r_.items(), key=lambda t: int(t[0]))))
                                                                         for x_, r_ in sorted(rows.items(), key=lambda t: float(t[0]))))
