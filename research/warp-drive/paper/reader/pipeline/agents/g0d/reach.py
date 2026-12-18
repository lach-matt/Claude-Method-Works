import json, glob, math
from summ import best
def rows_all(seed, N):
    out = {}
    for fn in glob.glob('levelG_s%d_%d_*.json' % (seed, N)):
        if '-2.00_-1.10' in fn:
            continue
        for us, row in json.load(open(fn)).items():
            if str(N) in row:
                out.setdefault(us, {}).update(row[str(N)])
    return out
for N in (4, 6):
    for seed in (1, 2):
        R = rows_all(seed, N)
        t = 'graded' if N == 4 else 'none'
        print('== N=%d seed %d' % (N, seed))
        for us in sorted(R, key=float):
            rows = R[us]
            qs = [best(rows, 'Q|%g|%s|' % (sb, t)) for sb in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12)]
            q = min([x for x in qs if x], key=lambda kv: -kv[1]['logf'])[1]
            q2s = [best(rows, 'Q2|%g|%s|' % (sb, t)) for sb in (1e-4, 1e-6, 1e-8)]
            q2 = min([x for x in q2s if x], key=lambda kv: -kv[1]['logf'])[1]
            g = best(rows, 'G0b|')[1]
            print('  u* %6s | sharpened Mw %.1f f %.1f rho %.1f eta %.1f (mu %g) | per-factor lever Mw %.1f f %.1f | G0b-type mu^-3/2 Mw %.1f f %.1f' % (
                us, q['logMw'], q['logf'], q['logrho'], q['logeta'], q['mu'], q2['logMw'], q2['logf'], g['logMw'], g['logf']))
