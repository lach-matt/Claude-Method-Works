import json, glob, math, sys
def load(seed, tag=''):
    R, X = {}, {}
    for fn in sorted(glob.glob('levelQ_s%d_*.json' % seed)):
        J = json.load(open(fn))
        for us, rw in J.items():
            X[us] = {k: v for k, v in rw.items() if k in ('kappa', 'faceratios')}
            for N, out in rw.items():
                if N in ('kappa', 'faceratios', 'levels'): continue
                for k, d in out.items():
                    R[(us, k)] = d
    return R, X
def rows(R, us, pref):
    return [(k, d) for (u, k), d in R.items() if u == us and k.startswith(pref)]
def best(R, us, pref, key='logf'):
    xs = rows(R, us, pref)
    if not xs: return None
    return max(xs, key=lambda kd: kd[1][key])
def pareto(xs):
    xs = sorted(xs, key=lambda kd: -kd[1]['logf'])
    out, br = [], -1e9
    for k, d in xs:
        if d['logrho'] > br + 1e-9:
            out.append((k, d)); br = d['logrho']
    return out
CASES = [(1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')]
def fmt(k, d):
    return '%-26s Mw %5.1f (SF %.1f SM %.1f) f %6.1f [close %6.1f] rho %6.1f eta %6.1f s1 %.1e k3 %.1e mu %g [%s %+.1f] rho_by %d eta_by %d' % (
        k, d['logMw'], d['logSF'], d['logSM'], d['logf'], d['logf_close'], d['logrho'], d['logeta'], d['s1'], d['k3'], d['mu'], d['bind'], d['gap'], d['rho_by'], d['eta_by'])
if __name__ == '__main__':
    for seed, us in CASES:
        R, X = load(seed)
        if best(R, us, 'q|-|') is None: continue
        print('== seed %d u* %s  faceratios %s' % (seed, us, {k: round(v, 2) for k, v in X[us].get('faceratios', {}).items()}))
        ths = sorted(set(d['th'] for k, d in rows(R, us, 'q|-|')))
        for th in ths:
            kd = best(R, us, 'q|-|%g|' % th); print('  th=%-5g ' % th + fmt(*kd))
        for h in ('k2', 'm', 'Om', 'all3', '602', 'nw', 'pt'):
            kd = best(R, us, 'q|%s|' % h)
            if kd: print('  hyp %-5s ' % h + fmt(*kd))
        g = best(R, us, 'G0b|'); print('  G0b-type Mw %.1f f %.1f mu %g' % (g[1]['logMw'], g[1]['logf'], g[1]['mu']))
