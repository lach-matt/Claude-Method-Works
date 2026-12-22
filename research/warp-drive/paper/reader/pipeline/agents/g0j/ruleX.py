import json, os, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
PREV = {4: {'s1 D_A': -29.16, 's2 D_A': -27.46, 's1 D*': -35.90, 's2 D*': -32.72}, 6: {'s1 D_A': -41.65, 's2 D_A': -37.81, 's1 D*': -50.47, 's2 D*': -43.95}}
BY = {0: 'eps budget', 1: 'r budget', 2: 's_* term'}
tag = sys.argv[1] if len(sys.argv) > 1 else '_x'
for N in (4, 6):
    print('=== level', N)
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag)
        if not os.path.exists(fn): continue
        row = json.load(open(fn))['%.2f' % float(us)]
        R = row['rule']
        v = R['1|-']
        mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1, eta, rt1, rt2, rt3, lcoef, leme, fclose = v
        print('-- %s: max min %.2f (G0i %.2f, %+.2f)  f %.2f rho %.2f (rho set by %s) eta0 %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g split %g | %s %.1f s1 %.1e eta %.2f f_close %.2f' % (
            name, mm, PREV[N][name], mm - PREV[N][name], f, rho, BY[by], eta0, th, t1, t2, r, mu, sb, sp, 's_* binds' if gap > 0 else 'closing binds', abs(gap), s1, eta, fclose))
        for k in ('0.1|-', '1|nw', '1|c9'):
            if k in R:
                w = R[k]; print('     %-6s: %.2f (%+.2f) f %.2f rho %.2f th %g t2 %g mu %g split %g %s %.1f' % (k, w[0], w[0] - mm, w[1], w[2], w[5], w[7], w[10], w[11], 's_*' if w[12] > 0 else 'closing', abs(w[12])))
        xa = row.get('xatt', {}).get('%d' % N, {}).get('%g' % mu)
        if xa:
            print('     C1x/C1nat: max %.2f median %.2f | C1x/CS %.2f (C1nat/CS %.2f) | at the C1 sup: k1 share %.3f (pure 2sqrt43(k1+1) %.3f), varpi\' %.1e (max %.1e), log k2 %.2f (1/z share %.2f), |dg| %.2f, k1mu %.1f, sqrt bracket %.2f, sqrt k2 %.2f' % (
                xa['ratio_max'], xa['ratio_med'], xa['C1x_over_CS'], xa['C1n_over_CS'], xa['share_k'], xa['share_k0'], xa['wp'], xa['wp_max'], xa['k2'], xa['k2_z_share'], xa['dgam'], xa['k1'], xa['br_sqrt'], xa['k2_sqrt']))
