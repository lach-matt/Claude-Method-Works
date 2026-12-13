import json, glob, math, sys
def load(seed, N):
    out = {}
    for fn in glob.glob('levelG_s%d_%d_*.json' % (seed, N)):
        for us, row in json.load(open(fn)).items():
            if str(N) in row:
                out.setdefault(us, {}).update(row[str(N)])
    return out
def best(rows, prefix):
    xs = [(k, v) for k, v in rows.items() if k.startswith(prefix)]
    if not xs:
        return None
    return min(xs, key=lambda kv: -kv[1]['logf'])
def table(seed, N, us):
    rows = load(seed, N).get(us)
    if rows is None:
        return None
    res = {}
    trip = ['graded', 'ungraded'] if N == 4 else ['none']
    for t in trip:
        res['g|' + t] = best(rows, 'g|0.125|' + t + '|')
        cands = [best(rows, 'Q|%g|%s|' % (sb, t)) for sb in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12)]
        cands = [x for x in cands if x is not None]
        res['Q|' + t] = min(cands, key=lambda kv: -kv[1]['logf'])
        c2 = [best(rows, 'Q2|%g|%s|' % (sb, t)) for sb in (1e-4, 1e-6, 1e-8)]
        res['Q2|' + t] = min([x for x in c2 if x is not None], key=lambda kv: -kv[1]['logf'])
    res['G0b'] = best(rows, 'G0b|')
    return res
if __name__ == '__main__':
    for N in (4, 6):
        for seed, us in ((1, '-2.00'), (2, '-2.00'), (1, '-1.10'), (2, '-1.10')):
            T = table(seed, N, us)
            if T is None:
                continue
            print('== N=%d seed %d u* %s' % (N, seed, us))
            for k, kv in T.items():
                if kv is None: continue
                key, d = kv
                if k == 'G0b':
                    print('   %-12s Mw %.1f f %.1f mu %g' % (k, d['logMw'], d['logf'], d['mu']))
                else:
                    print('   %-12s %-26s Mw %.1f (SF %.1f SM %s) f %.1f rho %.1f eta %.1f s1* %.1e mu %g F2 %.2f [%s] | gNg %.1e kg %.1e CP %.1e C1g %.1e k1P %.1e cN %.1e' % (
                        k, key, d['logMw'], d['logSF'], ('%.1f' % d['logSM']) if d['logSM'] is not None else '-', d['logf'], d['logrho'], d['logeta'], d['s1'], d['mu'], d['L'], d['bind'],
                        d['mx']['gNg'], d['mx']['kg'], d['mx']['CP'], d['mx']['C1g'], d['mx']['k1P'], d['mx']['cN']))
