"""python3 entY.py N TAG: at the headline's optimum (mu, pair, x of g0v _vFKC_w5), the entries of s_*'s theta-weighted
supremum (log10) in TAG's record against the headline's, and the falls (computed)."""
import json, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
N = int(sys.argv[1]); tag = sys.argv[2]
EN = {4: ['C_P0', 'C_1', 'k_rec'], 6: ['C_P0', 'C_1', 'entry']}[N]
for s, u, nm in CASES:
    try:
        H = json.load(open('../g0v/levelV_s%d_%d_%s_vFKC_w5.json' % (s, N, u)))['%.2f' % float(u)]
        J = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]
    except FileNotFoundError:
        print(nm, '-'); continue
    v = H['rule']['1|-']; key = ('%g' % v[10], '%g|%g' % (v[6], v[7]), '%g' % v[22])
    try:
        eh = H['patt'][str(N)][key[0]]['ssup'][key[1]][key[2]][2:]; ej = J['patt'][str(N)][key[0]]['ssup'][key[1]][key[2]][2:]
    except KeyError:
        print(nm, 'no key', key); continue
    print('%-7s at %s: ' % (nm, key) + '; '.join('%s %.3f -> %.3f (%+.3f)' % (EN[i], eh[i], ej[i], ej[i] - eh[i]) for i in range(3)))
