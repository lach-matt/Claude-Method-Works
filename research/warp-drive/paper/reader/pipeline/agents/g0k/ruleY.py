import json, os, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
PREV = {4: {'s1 D_A': -29.01, 's2 D_A': -27.31, 's1 D*': -35.75, 's2 D*': -32.57}, 6: {'s1 D_A': -41.50, 's2 D_A': -37.65, 's1 D*': -50.32, 's2 D*': -43.80}}
BY = {0: 'eps budget', 1: 'r budget', 2: 's_* term'}
tag = sys.argv[1] if len(sys.argv) > 1 else '_y'
for N in (4, 6):
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag)
        if not os.path.exists(fn): continue
        R = json.load(open(fn))['%.2f' % float(us)]['rule']
        v = R['1|-']
        mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1, eta, rt1, rt2, rt3, lcoef, leme, fclose, xa, xl, MF, SM = v
        print('L%d %s: max min %.2f (G0j %.2f, %+.2f) f %.2f rho %.2f (%s) eta0 %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g split %g | %s %.1f s1 %.1e k3s1 x=%.3g (level %g) | log M_F %.1f S_M %s' % (
            N, name, mm, PREV[N][name], mm - PREV[N][name], f, rho, BY[by], eta0, th, t1, t2, r, mu, sb, sp, 's_* binds' if gap > 0 else 'closing binds', abs(gap), s1, xa, xl, MF, '%.1f' % SM if SM is not None else '-'))
        for k in ('0.1|-', '1|nw', '1|c9'):
            if k in R:
                w = R[k]; print('     %-6s: %.2f (%+.2f) th %g t2 %g mu %g sb %g split %g %s %.1f x %.3g' % (k, w[0], w[0] - mm, w[5], w[7], w[10], w[9], w[11], 's_*' if w[12] > 0 else 'closing', abs(w[12]), w[21]))
