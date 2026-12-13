"""G0x prices (base $PRBASE, default _vhd_w5 here): python3 prG.py N TAG [TAG ...] -- per case the gain on the headline (_vFKC_w5), the optimum's mu (and '*' at the grid end),
x, s1, the pair, sb, theta, split, what binds, and the lead of s_*'s theta-weighted supremum (computed)."""
import json, sys, os
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
N = int(sys.argv[1]); base = os.environ.get('PRBASE', '_vhd_w5')
EN = {4: ['C_P0', 'C_1', 'k_rec'], 6: ['C_P0', 'C_1', 'entry']}[N]
for tag in sys.argv[2:]:
    out = []
    for s, u, nm in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag)
        if not os.path.exists(fn): out.append('%s -' % nm); continue
        J = json.load(open(fn))['%.2f' % float(u)]; v = J['rule']['1|-']
        m = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, base)))['%.2f' % float(u)]['rule']['1|-']
        mus = sorted(float(k) for k in J['rf'][str(N)].keys()); end = '*' if v[10] in (mus[0], mus[-1]) else ''
        ss = J['patt'][str(N)]['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]]
        e = ss[2:]; o = sorted(range(3), key=lambda i: -e[i])
        diff = [] if (v[10], v[22], v[6], v[7], v[9], v[5], v[11]) == (m[10], m[22], m[6], m[7], m[9], m[5], m[11]) else ['mu %g%s x %g t1 %.3g t2 %g sb %g th %g sp %g' % (v[10], end, v[22], v[6], v[7], v[9], v[5], v[11])]
        out.append('%s %+.3f [%s; %s %.2f; %s leads by %.3f over %s, %s %.3f below%s]' % (nm, v[0] - m[0], 'f' if v[1] <= v[2] else 'rho', 's_* binds, closing' if v[12] > 0 else 'closing binds, s_*', abs(v[12]),
                   EN[o[0]], e[o[0]] - e[o[1]], EN[o[1]], EN[o[2]], e[o[1]] - e[o[2]], ('; ' + diff[0]) if diff else ''))
    print('L%d %-10s ' % (N, tag) + '\n                '.join(out))
