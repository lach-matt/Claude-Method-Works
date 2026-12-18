"""R-P-GRD24 reader: the Comparison's figures read from the run records (read only)."""
import json, os, math
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
P = G + '/p24n'; B = G + '/p23n'; S0 = G + '/g0w'
def ld(fn, u):
    return json.load(open(fn))['%.2f' % float(u)]
for N in (6, 4):
    for s, u in ((1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')):
        J = ld('%s/levelV_s%d_%d_%s_vq_dDK_w5s.json' % (P, s, N, u), u)
        Bf = '%s/levelV_s%d_%d_%s_vq_d_w5s.json' % (B, s, N, u)
        Bj = ld(Bf, u) if os.path.exists(Bf) else None
        v = J['rule']['1|-']; m = Bj['rule']['1|-'] if Bj else None
        sd = J['sd'][str(N)]; krr = J['krr'][str(N)]
        print('N%d s%d %s target %.3f' % (N, s, u, v[0]), 'base %.3f gain %+.3f' % (m[0], v[0] - m[0]) if m else 'base -',
              'clos %.3f (base %.3f)' % (v[12], m[12]) if m else '', 'mu', v[10], 'th', v[5], 'x', v[22], 's1 %.4g' % v[13],
              '(base %.4g)' % m[13] if m else '', 'HMAX %.4g' % krr['HMAX'], 's1<=HMAX', v[13] <= krr['HMAX'],
              'sb', v[9], 'split', v[11], 'pair', v[6], v[7])
        print('    sel max', round(sd['glob']['max_new_over_old'], 4), 'root', round(math.sqrt(sd['glob']['max_new_over_old']), 4),
              'ncalls', sd['glob']['ncalls'], 'kg/k1', [round(a, 3) for a in sd['geo']['kg_over_k1']], 'RR', sd['geo']['RR'])
        mu = '%g' % v[10]
        rec = sd['rec'].get(mu)
        if rec:
            q = rec['l10_new_over_old']
            print('    rec mu', mu, 'x', rec['x'], 'l10 root new/old min/med/max %.3f %.3f %.3f' % (q[0], q[2], q[4]),
                  'frac_new', rec['frac_new'], 'shares med lead %.2f lD %.2f lJ %.2f' % (rec['lead'][2], rec['lD'][2], rec['lJ'][2]))
        else:
            print('    rec keys', list(sd['rec'].keys()))
