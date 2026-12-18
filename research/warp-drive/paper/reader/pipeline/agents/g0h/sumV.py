import json, glob, sys
F = ['f', 'rho', 'eta0', 'Mw', 'SF', 'SM', 's1', 'k3', 'gap', 'fclose', 'L', 'eta']
def load(seed, pat='levelV_s%d_*.json', kap=None):
    R, X = {}, {}
    fns = sorted(glob.glob(pat % seed))
    fns = [f for f in fns if ('_k' in f) == (kap is not None) and (kap is None or f.endswith('_k%s.json' % kap))]
    for fn in fns:
        J = json.load(open(fn))
        for us, rw in J.items():
            X.setdefault(us, {}).update({k: v for k, v in rw.items() if k in ('kappa', 'caps')})
            for N, out in rw.items():
                if N in ('kappa', 'caps', 'levels', 'faceratios', 'rule', 'rule_th'): continue
                for k, v in out.items():
                    gk, th, t1, t2, r, sb, mu = k.split('|')
                    d = dict(zip(F, v)); d.update(gk=gk, th=float(th), t1=float(t1), t2=float(t2), r=float(r), sb=float(sb), mu=float(mu), N=int(N))
                    R[(us, int(N), k)] = d
    return R, X
def sel(R, us, N, **kw):
    out = []
    for (u, n, k), d in R.items():
        if u != us or n != N: continue
        if all(abs(d[a] - b) < 1e-12 if isinstance(b, float) else d[a] == b for a, b in kw.items()):
            out.append(d)
    return out
def best(xs, key='f'):
    return max(xs, key=lambda d: d[key]) if xs else None
CASES = [(1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')]
def fmt(d):
    return 'f %6.1f [close %6.1f] rho %6.1f eta0 %6.1f Mw %5.1f (SF %.1f SM %s) s1 %.1e k3 %.1e gap %+.1f | th %g t1 %.3g t2 %.3g r %g sb %g mu %g eta %.2f L %.1f' % (
        d['f'], d['fclose'], d['rho'], d['eta0'], d['Mw'], d['SF'], '%.1f' % d['SM'] if d['SM'] is not None else '-', d['s1'], d['k3'], d['gap'], d['th'], d['t1'], d['t2'], d['r'], d['sb'], d['mu'], d['eta'], d['L'])
if __name__ == '__main__':
    for N in (4, 6):
        print('=== level', N)
        for seed, us in CASES:
            R, X = load(seed)
            xs = sel(R, us, N, gk='-')
            if not xs: continue
            print('-- seed %d u* %s  caps %s' % (seed, us, {k: v for k, v in X[us].get('caps', {}).items() if k != 'pairs'}))
            print('  BEST      ' + fmt(best(xs)))
            for t2 in sorted(set(d['t2'] for d in xs)):
                print('  t2=%-6g ' % t2 + fmt(best([d for d in xs if d['t2'] == t2])))
            for th in sorted(set(d['th'] for d in xs)):
                print('  th=%-6g ' % th + fmt(best([d for d in xs if d['th'] == th])))
            for r in sorted(set(d['r'] for d in xs)):
                print('  r=%-7g ' % r + fmt(best([d for d in xs if d['r'] == r])))
            nw = sel(R, us, N, gk='nw')
            if nw: print('  hyp nw    ' + fmt(best(nw)))
