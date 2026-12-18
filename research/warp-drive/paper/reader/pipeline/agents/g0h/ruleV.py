import json, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
G0G = {'s1 D_A': -32.4, 's2 D_A': -30.8, 's1 D*': -39.4, 's2 D*': -36.6}
BEST_F = {'s1 D_A': -29.5, 's2 D_A': -27.7, 's1 D*': -36.0, 's2 D*': -32.6}
BY = {0: 'eps budget', 1: 'r budget', 2: 's_* term'}
for seed, us, name in CASES:
    J = json.load(open('levelV_s%d_4_%s_rule.json' % (seed, us)))
    row = J['%.2f' % float(us)]
    R, RT = row['rule'], row['rule_th']
    print('== %s (G0g max-min %.1f; G0h best f %.1f)' % (name, G0G[name], BEST_F[name]))
    for cr in ('1', '0.1', '0.01', '0.001'):
        v = R['%s|-' % cr]
        mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1, eta = v
        print('  conv_r x %-5s: max min(f,rho) %.2f  f %.2f rho %.2f (set by %s) eta0 %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g split(f) %g | gap %+.1f s1 %.1e eta %.2f' % (
            cr, mm, f, rho, BY[by], eta0, th, t1, t2, r, mu, sb, sp, gap, s1, eta))
    # half split only (G0h convention) at cr = 1
    hs = [v for k, v in RT.items() if k.startswith('1|-|') and abs(float(k.split('|')[3]) - 0.5) < 1e-12]
    v = max(hs, key=lambda x: x[0])
    print('  half split, conv_r x 1: max min %.2f f %.2f rho %.2f th %g t2 %g mu %g' % (v[0], v[1], v[2], v[5], v[7], v[10]))
