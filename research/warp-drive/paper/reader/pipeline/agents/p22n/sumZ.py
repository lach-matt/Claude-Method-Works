"""Print the targets and gains of P-GRD22's runs (computed) against G0v's headline (_vFKC_w5 in ../g0v)."""
import json, os
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
def rec(s, N, u, tag, d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag))
    if not os.path.exists(fn): return None
    return json.load(open(fn))['%.2f' % float(u)]
for N in (6, 4):
    for tag in ('_vZ_w5', '_vZ3_w5', '_vZ_w5u', '_vZz_w5', '_vZz3_w5', '_vZ23_w5', '_vFKC_w5', '_vZ_w5g'):
        row = []
        for s, u in CASES:
            J = rec(s, N, u, tag); m = rec(s, N, u, '_vFKC_w5', '../g0v')
            if J is None or m is None: row.append('-'); continue
            v = J['rule']['1|-']; w = m['rule']['1|-']
            row.append('%.3f (%+.3f; mu %g x %g th %g sb %g sp %g; close %.2f)' % (v[0], v[0] - w[0], v[10], v[22], v[5], v[9], v[11], v[12]))
        print('L%d %-9s ' % (N, tag) + ' | '.join(row))
    for s, u in CASES:
        J = rec(s, N, u, '_vZ3_w5')
        if J and 'p22' in J:
            p = J['p22'][str(N)]; v = J['rule']['1|-']; mu = '%g' % v[10]
            print('  R at opt', N, s, u, mu, round(p['R22'][mu], 5), round(p.get('R22Q', {}).get(mu, 0), 5))
