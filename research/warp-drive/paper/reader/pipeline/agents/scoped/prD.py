"""SCOPE-D printer: python3 prD.py N TAG [TAG ...] [-base TAG DIR]
Per case: the target and its gain on G0w's headline (g0w/_vH_w5 by default), f / rho, what binds, the lead of s_*'s theta-weighted
supremum at the optimum (pair, x), the optimum where it differs from the base, and the SD record (computed)."""
import json, sys, os, math
G0W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0w'
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
args = sys.argv[1:]; N = int(args.pop(0)); base = ('_vH_w5', G0W)
if '-base' in args:
    i = args.index('-base'); base = (args[i + 1], args[i + 2]); del args[i:i + 3]
EN = {4: ['C_P0', 'C_1', 'k_rec'], 6: ['C_P0', 'C_1', 'entry']}[N]
def load(d, s, u, tag):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag))
    return json.load(open(fn))['%.2f' % float(u)] if os.path.exists(fn) else None
def ent(J, v):
    ss = J['patt'][str(N)]['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]]
    return ss[2:]
for tag in args:
    print('== L%d %s (gain on %s)' % (N, tag, base[0]))
    for s, u, nm in CASES:
        J = load('.', s, u, tag); B = load(base[1], s, u, base[0])
        if J is None or B is None:
            print('  %-7s -' % nm); continue
        v = J['rule']['1|-']; m = B['rule']['1|-']
        mus = sorted(float(k) for k in J['rf'][str(N)].keys()); end = '*' if v[10] in (mus[0], mus[-1]) else ''
        e = ent(J, v); o = sorted(range(3), key=lambda i: -e[i])
        eb = ent(B, m)
        par = (v[10], v[22], v[6], v[7], v[9], v[5], v[11]); parb = (m[10], m[22], m[6], m[7], m[9], m[5], m[11])
        diff = '' if par == parb else ' | opt mu %g%s x %g t1 %.3g t2 %g sb %g th %g sp %g' % (v[10], end, v[22], v[6], v[7], v[9], v[5], v[11])
        rf = v[29] if isinstance(v[29], dict) else {}
        print('  %-7s %.3f (%+.3f) f %.2f rho %.2f | %s %.2f | %s leads by %.3f over %s, %s %.3f below | s1 %.3g [sb/2 %.3g, 1/(4k3) %.3g, s_th %.3g]%s' % (
            nm, v[0], v[0] - m[0], v[1], v[2], 's_* binds, closing' if v[12] > 0 else 'closing binds, s_*', abs(v[12]),
            EN[o[0]], e[o[0]] - e[o[1]], EN[o[1]], EN[o[2]], e[o[1]] - e[o[2]], v[13], rf.get('sbh', float('nan')), rf.get('k3h', float('nan')),
            rf.get('capv', float('nan')), diff))
        print('            entries (log10) %s; base %s' % (' '.join('%s %.3f' % (EN[i], e[i]) for i in range(3)), ' '.join('%s %.3f' % (EN[i], eb[i]) for i in range(3))))
        sd = J.get('sd', {}).get(str(N))
        if sd and sd.get('rec'):
            r = sd['rec'].get('%g' % v[10]) or list(sd['rec'].values())[0]
            print('            sd at mu %g: new/old (log10 of the Y root) q %s; frac new %.3f; parts lead %s lD %s lJ %s; old lead %s' % (
                v[10], ' '.join('%.3f' % z for z in r['l10_new_over_old']), r['frac_new'], ' '.join('%.2f' % z for z in r['lead'][::2]),
                ' '.join('%.3f' % z for z in r['lD'][::2]), ' '.join('%.2f' % z for z in r['lJ'][::2]), ' '.join('%.2f' % z for z in r['old_lead'][::2])))
