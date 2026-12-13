import json, os
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
PREV = {4: {'s1 D_A': (-31.34, -29.5), 's2 D_A': (-29.92, -27.7), 's1 D*': (-38.63, -36.0), 's2 D*': (-35.93, -32.6)},
        6: {'s1 D_A': (None, -36.8), 's2 D_A': (None, -34.4), 's1 D*': (None, -45.9), 's2 D*': (None, -40.9)}}
BY = {0: 'eps budget', 1: 'r budget', 2: 's_* term'}
for N in (4, 6):
    print('=== level', N)
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s_w.json' % (seed, N, us)
        if not os.path.exists(fn): continue
        row = json.load(open(fn))['%.2f' % float(us)]
        R, RT = row['rule'], row['rule_th']
        pm, pf = PREV[N][name]
        print('-- %s (P-GRD5: max-min %s, best f %.1f)' % (name, '%.2f' % pm if pm is not None else '-', pf))
        for cr in ('1', '0.1', '0.01'):
            v = R.get('%s|-' % cr)
            if v is None: continue
            mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1, eta, rt1, rt2, rt3, lcoef, leme, fclose = v
            print('  rho coef x %-5s: max min %.2f  f %.2f rho %.2f (set by %s; eps %.1f, r %.1f, s_* %.1f) eta0 %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g split %g | %s %+.1f s1 %.1e eta %.2f | log coef %.1f, log eMc eta0 %.1f, f_close %.2f' % (
                cr, mm, f, rho, BY[by], rt1, rt2, rt3, eta0, th, t1, t2, r, mu, sb, sp, 's_* binds' if gap > 0 else 'closing binds', abs(gap), s1, eta, lcoef, leme, fclose))
        # best per theta at cr = 1
        ths = sorted(set(float(k.split('|')[2]) for k in RT if k.startswith('1|-|')))
        line = []
        for th in ths:
            vs = [v for k, v in RT.items() if k.startswith('1|-|%g|' % th)]
            v = max(vs, key=lambda x: x[0]); line.append('th %g: %.2f (f %.1f rho %.1f)' % (th, v[0], v[1], v[2]))
        print('  per theta:', '; '.join(line))
