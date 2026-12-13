"""python3 cmpineq.py TAG REFTAG [REFDIR]: the containment as inequalities: at every (mu, pair, x) of both records, the three
entries of s_*'s theta-weighted supremum (C_P0, C_1, the entry; log10, before the factor 1/(1 - x)) in TAG against REF:
the largest rise (must be <= 0) and the largest fall; and the targets (must not fall) (computed)."""
import json, os, sys
tag, rt = sys.argv[1], sys.argv[2]; rd = sys.argv[3] if len(sys.argv) > 3 else '.'
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
for N in (6, 4):
    for s, u, nm in CASES:
        fa = 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag); fb = os.path.join(rd, 'levelV_s%d_%d_%s%s.json' % (s, N, u, rt))
        if not (os.path.exists(fa) and os.path.exists(fb)): continue
        A = json.load(open(fa))['%.2f' % float(u)]; B = json.load(open(fb))['%.2f' % float(u)]
        rise = [-9.0] * 3; fall = [9.0] * 3; n = 0
        for mu, P in A['patt'][str(N)].items():
            Q = B['patt'][str(N)].get(mu)
            if not Q or 'ssup' not in P or 'ssup' not in Q: continue
            for pr, X in P['ssup'].items():
                for x, e in X.items():
                    f = Q['ssup'].get(pr, {}).get(x)
                    if not f: continue
                    n += 1
                    for i in range(3):
                        d = e[2 + i] - f[2 + i]; rise[i] = max(rise[i], d); fall[i] = min(fall[i], d)
        print('L%d %-7s %d points: largest rise C_P0 %+.2g C_1 %+.2g entry %+.2g; largest fall %+.3f %+.3f %+.3f; target %+.3f' % (
            N, nm, n, rise[0], rise[1], rise[2], fall[0], fall[1], fall[2], A['rule']['1|-'][0] - B['rule']['1|-'][0]))
