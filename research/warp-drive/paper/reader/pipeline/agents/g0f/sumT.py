import json, glob, math, sys
def load(seed):
    R, K = {}, {}
    for fn in sorted(glob.glob('levelT_s%d_*.json' % seed)):
        J = json.load(open(fn))
        for us, rw in J.items():
            for N, out in rw.items():
                if N == 'kappa': K[us] = out; continue
                if N == 'levels': continue
                for k, d in out.items():
                    R[(us, int(N), k)] = d
    return R, K
def best(R, us, N, pref, key='logf'):
    xs = [(k, d) for (u, n, k), d in R.items() if u == us and n == N and k.startswith(pref)]
    if not xs: return None
    if key == 'logMw': return min(xs, key=lambda kd: kd[1]['logMw'])
    return max(xs, key=lambda kd: kd[1][key])
CASES = [(1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')]
VAR = ['M|a|-|', 'M|b|-|', 'E|a|-|', 'E|b|-|', 'E|a|nw|', 'E|b|nw|', 'E|a|pt|', 'E|b|pt|', 'E|a|c96|', 'E|b|c96|', 'E|a|pt+c96|', 'E|b|pt+c96|']
if __name__ == '__main__':
    for N in (4, 6):
        print('=== level', N)
        for seed, us in CASES:
            R, K = load(seed)
            if best(R, us, N, 'G0b|') is None: continue
            print('-- seed %d u* %s' % (seed, us))
            for v in VAR:
                kd = best(R, us, N, v)
                if kd is None: continue
                k, d = kd
                print('  %-12s Mw %5.1f (SF %.1f SM %s) f %6.1f [close %6.1f] rho %6.1f eta %6.1f s1 %.1e k3 %.1e mu %g sb %g [%s %+.1f]' % (
                    v, d['logMw'], d['logSF'], '%.1f' % d['logSM'] if d['logSM'] is not None else '-', d['logf'], d['logf_close'], d['logrho'], d['logeta'],
                    d['s1'], d['k3'], d['mu'], d['sb'], d['bind'], d['gap']))
            kd = best(R, us, N, 'G0b|'); print('  G0b-type    Mw %.1f f %.1f mu %g' % (kd[1]['logMw'], kd[1]['logf'], kd[1]['mu']))
