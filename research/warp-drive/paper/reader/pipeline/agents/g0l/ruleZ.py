import json, os, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
PREV = {4: {'s1 D_A': -28.50, 's2 D_A': -26.88, 's1 D*': -35.34, 's2 D*': -32.07}, 6: {'s1 D_A': -40.55, 's2 D_A': -36.75, 's1 D*': -49.37, 's2 D*': -43.01}}
BY = {0: 'eps budget', 1: 'r budget', 2: 's_* term'}
tag = sys.argv[1] if len(sys.argv) > 1 else '_z'
base = sys.argv[2] if len(sys.argv) > 2 else None
for N in (4, 6):
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag)
        if not os.path.exists(fn): continue
        J = json.load(open(fn))['%.2f' % float(us)]
        R = J['rule']
        v = R['1|-']
        mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1, eta, rt1, rt2, rt3, lcoef, leme, fclose, xa, xl, MF, SM = v
        ref = PREV[N][name]
        if base:
            fb = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, base)
            if os.path.exists(fb):
                ref = json.load(open(fb))['%.2f' % float(us)]['rule']['1|-'][0]
        print('L%d %s: max min %.2f (ref %.2f, %+.2f) f %.2f rho %.2f (%s; rt %.2f %.2f %.2f) eta0 %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g split %g | %s %.2f s1 %.2e x^z=%.3g (level %g) | log S_F %.2f S_M %s' % (
            N, name, mm, ref, mm - ref, f, rho, BY[by], rt1, rt2, rt3, eta0, th, t1, t2, r, mu, sb, sp, 's_* binds' if gap > 0 else 'closing binds', abs(gap), s1, xa, xl, MF,
            '%.2f' % SM if SM is not None else '-'))
        for k in ('0.1|-', '1|nw', '1|c9'):
            if k in R:
                w = R[k]; print('     %-6s: %.2f (%+.2f) f %.2f rho %.2f th %g t2 %g mu %g sb %g split %g %s %.2f x %.3g' % (k, w[0], w[0] - mm, w[1], w[2], w[5], w[7], w[10], w[9], w[11], 's_*' if w[12] > 0 else 'closing', abs(w[12]), w[21]))
        Z = J.get('zatt', {}).get(str(N))
        if Z and len(sys.argv) > 3:
            for m, d in sorted(Z.items(), key=lambda t: -float(t[0])):
                print('     zatt mu %s: ' % m + ' '.join('%s=%s' % (k_, ('%.3g' % v_) if isinstance(v_, float) else v_) for k_, v_ in d.items()))
