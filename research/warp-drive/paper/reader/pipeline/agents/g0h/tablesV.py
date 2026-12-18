import sys, math
from sumV import load, sel, best, CASES, fmt
PREV = {4: dict(f=[-30.2, -28.5, -36.9, -33.4], rho=[-32.4, -30.9, -39.6, -36.9], src='G0g'),
        6: dict(f=[-37.2, -34.6, -46.6, -41.2], rho=[-46.1, -42.7, -56.6, -49.4], src='G0f E (b)')}
kap = sys.argv[1] if len(sys.argv) > 1 else None
for N in (4, 6):
    print('=== level %d (against %s)%s' % (N, PREV[N]['src'], '' if kap is None else '  kappa = %s' % kap))
    for i, (seed, us) in enumerate(CASES):
        R, X = load(seed, kap=kap)
        xs = sel(R, us, N, gk='-')
        if not xs: continue
        b = best(xs)
        near = [d for d in xs if d['f'] >= b['f'] - 0.05]
        br = best(near, 'rho')
        caps = X[us]['caps']
        def what(d):
            cap = min(d['t1'] * caps['c1coef'], d['t2'] * caps['c2coef'])
            s1 = d['s1']
            src = 'cap s_(theta,v)' if abs(s1 - cap) / s1 < 1e-6 else ('c_* kappa/2' if abs(s1 - caps['cstar_kap_half']) / s1 < 1e-6 else ('s_flat/2' if abs(s1 - d['sb'] / 2) / s1 < 1e-6 else '1/(4 k3)'))
            return '%s binds by %.1f; s1 = %.1e (%s)' % ('s_*' if d['gap'] > 0 else 'closing', abs(d['gap']), s1, src)
        print('s%d %s: best f %.1f (prev %.1f, %+.1f) rho %.1f eta0 %.1f Mw %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g eta %.2f | %s' % (
            seed, us, b['f'], PREV[N]['f'][i], b['f'] - PREV[N]['f'][i], b['rho'], b['eta0'], b['Mw'], b['th'], b['t1'], b['t2'], b['r'], b['mu'], b['sb'], b['eta'], what(b)))
        print('      best rho among f-optimal rows: f %.1f rho %.1f (prev rho %.1f, %+.1f) eta0 %.1f | th %g t1 %.4g t2 %g r %g mu %g sb %g' % (
            br['f'], br['rho'], PREV[N]['rho'][i], br['rho'] - PREV[N]['rho'][i], br['eta0'], br['th'], br['t1'], br['t2'], br['r'], br['mu'], br['sb']))
        nw = sel(R, us, N, gk='nw')
        if nw:
            bn = best(nw)
            same = [d for d in xs if abs(d['mu'] - bn['mu']) < 1e-15]
            print('      hyp nw (word count dropped): f %.1f (close %.1f), Mw %.1f; at that mu proved f %.1f' % (bn['f'], bn['fclose'], bn['Mw'], best(same)['f'] if same else float('nan')))
