import json, glob, sys, math
from summS import load
def best(R, us, N, pref, key='logf'):
    xs = [(k, d) for (u, n, k), d in R.items() if u == us and n == N and k.startswith(pref)]
    if not xs: return None
    return max(xs, key=lambda kd: kd[1][key] if key != 'logMw' else -kd[1][key])
if __name__ == '__main__':
    for N in (4, 6):
        for seed, us in ((1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')):
            R = load(seed)
            print('== N=%d seed %d u* %s' % (N, seed, us))
            for pref in ('nat|', 'natint|'):
                for crit in ('logf', 'logMw'):
                    kd = best(R, us, N, pref, crit)
                    if kd is None: continue
                    k, d = kd
                    print('  %-7s best-%-5s %-26s Mw %.1f (SF %.1f SM %s) f %.1f [close %.1f] rho %.1f eta %.1f s1 %.1e mu %g F2 %.2f [%s] k3 %.1e lsupC %.1f' % (
                        pref, crit, k, d['logMw'], d['logSF'], ('%.1f' % d['logSM']) if d['logSM'] is not None else '-', d['logf'], d['logf_close'], d['logrho'], d['logeta'], d['s1'], d['mu'], d['L'], d['bind'], d['k3'], d['lsupC']))
            kd = best(R, us, N, 'G0b|'); k, d = kd
            print('  G0b-type best-f  Mw %.1f f %.1f mu %g' % (d['logMw'], d['logf'], d['mu']))
            kd = best(R, us, N, 'G0b|', 'logMw'); k, d = kd
            print('  G0b-type best-Mw Mw %.1f f %.1f mu %g' % (d['logMw'], d['logf'], d['mu']))
