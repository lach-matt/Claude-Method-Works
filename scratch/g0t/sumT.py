"""G0t summary: python3 sumT.py  -- the targets of every variant against G0s (../g0s _s) and against the G0t main run (computed)."""
import json, os, math
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
def get(seed, N, us, tag, key='1|-', d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag))
    if not os.path.exists(fn): return None
    return json.load(open(fn))['%.2f' % float(us)]['rule'].get(key)
VAR = [('_t', '1|-', 'G0t main (P-GRD18, both sites, upsilon per point)'), ('_t', '1|-s', 'main, route (s) only'), ('_t', '1|-r', 'main, route (r) only'),
       ('_tchk', '1|-', 'check: upsilon = 1, faces k_sharp K_rec (opt. mu)'), ('_tchkf', '1|-', 'check, full mu grid'),
       ('_tface', '1|-', 'switch 1 alone (faces K_rec^r)'), ('_tsplit', '1|-', 'switch 2 alone (the split at p)'), ('_tcap', '1|-', 'L4: upsilon only where k_G^u <= k k_G'),
       ('_tc1k', '1|-', 'C_1^u(Gamma B) / 2'), ('_tks', '1|-', 'the k-factors at p / 2'), ('_tc1e', '1|-', 'C_1 (one word) / 2'), ('_tcss', '1|-', 'C_S^f, C_S^h / 2'), ('_tcp0', '1|-', 'C_P^0 / 2 wherever it enters'),
       ('_tc1kc1e', '1|-', 'C_1^u / 2 and C_1 / 2'), ('_tc1kcp0', '1|-', 'C_1^u / 2 and C_P^0 / 2'), ('_tallh', '1|-', 'C_1^u, C_1, C_P^0 / 2'),
       ('_tu1r', '1|-', 'u_1 re-formed from the brackets with index r'),
       ('_t', '0.1|-', 'main, eps rho coeff x 0.1')]
for N in (4, 6):
    print('=== level %d ===' % N)
    ref = [get(s, N, u, '_s', d='../g0s') for s, u in CASES]
    main = [get(s, N, u, '_t') for s, u in CASES]
    print('%-50s %s' % ('G0s', '  '.join('%8.3f' % r[0] if r else '    -   ' for r in ref)))
    for tag, key, name in VAR:
        vs = [get(s, N, u, tag, key) for s, u in CASES]
        if not any(vs): continue
        cells = []
        for v, r, m in zip(vs, ref, main):
            if v is None: cells.append('    -                ')
            else: cells.append('%8.3f (%+.3f/%+.3f)' % (v[0], v[0] - r[0] if r else float('nan'), v[0] - m[0] if m else float('nan')))
        print('%-50s %s' % (name, '  '.join(cells)))
    print('  (cells: target (against G0s / against G0t main))')
