"""face-point table from the dg runs: per level, per family n, per case: kind, K_rec^r/(k K_rec) at q, k1 share of the bracket,
bracket share of the integrand, fall of the root at q (log10), at the point holding sup C_1(W) and at the operative point."""
import json
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
def cell(f):
    ks = [k for k in ('U', 'D', 'J') if k in f]
    return '; '.join('%s %.3f / %.2f / %.2f / %+.3f' % (k, f[k]['KRR_over_KS'], f[k]['k1_share_of_bracket'], f[k]['bracket_share_of_integrand'], f[k]['fall_root']) for k in ks)
for N in (6, 4):
    for where in ('face', 'at_op'):
        print('L%d %s' % (N, where))
        for n in (['1', '7', '49', '343'] if N == 6 else ['1', '7']):
            row = []
            for s, u in CASES:
                J = json.load(open('levelV_s%d_%d_%s_tdg.json' % (s, N, u)))['%.2f' % float(u)]; v = J['rule']['1|-']
                f = J['patt'][str(N)]['%g' % v[10]]['dg18']['fam'][n][where]
                row.append(cell(f))
            print('  n %s | %s' % (n, ' | '.join(row)))
    for pt in ('face_C1u',):
        row = []
        for s, u in CASES:
            J = json.load(open('levelV_s%d_%d_%s_tdg.json' % (s, N, u)))['%.2f' % float(u)]; v = J['rule']['1|-']
            row.append(cell(J['patt'][str(N)]['%g' % v[10]]['dg18']['pts']['op'][pt]))
        print('  C1u at op | %s' % ' | '.join(row))
