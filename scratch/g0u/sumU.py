"""G0u summary: python3 sumU.py  -- the targets of every variant against G0t (../g0t _t) and against the G0u main run (computed)."""
import json, os, math
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
def get(seed, N, us, tag, key='1|-', d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag))
    if not os.path.exists(fn): return None
    return json.load(open(fn))['%.2f' % float(us)]['rule'].get(key)
VAR = [('_u', '1|-', 'G0u main (P-GRD19, both routes, weights rebalanced)'), ('_u', '1|-s', 'main, route (s) only'), ('_u', '1|-r', 'main, route (r) only'),
       ('_uchk', '1|-', 'check: routes off, G0t weights (exact path)'), ('_uchkg', '1|-', 'check: routes off, G0t weights (general path)'),
       ('_uhalf', '1|-', 'both routes, half of G0t weights (containment)'), ('_urt2', '1|-', 'both routes, 2^-1/2 G0t weights'),
       ('_uoff', '1|-', 'routes off, weights rebalanced (u_1 with index r)'), ('_uoffn', '1|-', 'routes off, rebalanced, u_1 bracket as G0t'),
       ('_uA', '1|-', 'route A alone (transport), rebalanced'), ('_uB', '1|-', 'route B alone (densities), rebalanced'),
       ('_uA1', '1|-', 'route A, first order only'), ('_uA0', '1|-', 'route A, zeroth order only'),
       ('_uB1', '1|-', 'route B, first order only'), ('_uB0', '1|-', 'route B, zeroth order only'),
       ('_uc1k', '1|-', 'C_1^(u,a)(Gamma B) / 2'), ('_uc1e', '1|-', 'C_1 (one word) / 2'), ('_uc1kc1e', '1|-', 'both / 2'), ('_ucp0', '1|-', 'C_P^0 / 2'),
       ('_uallh', '1|-', 'C_1^u, C_1, C_P^0 / 2'), ('_usf', '1|-', 'S_F / 2 (closing)'), ('_uc1ksf', '1|-', 'C_1^u / 2 and S_F / 2'),
       ('_ukapm', '1|-', 'per-leaf condition (median ratio)'), ('_ukapx', '1|-', 'per-leaf condition (largest ratio)')]
for N in (4, 6):
    print('=== level %d ===' % N)
    ref = [get(s, N, u, '_t', d='../g0t') for s, u in CASES]
    main = [get(s, N, u, '_u') for s, u in CASES]
    print('%-52s %s' % ('G0t', '  '.join('%8.3f' % r[0] if r else '    -   ' for r in ref)))
    for tag, key, name in VAR:
        vs = [get(s, N, u, tag, key) for s, u in CASES]
        if not any(vs): continue
        cells = []
        for v, r, m in zip(vs, ref, main):
            if v is None: cells.append('    -                ')
            else: cells.append('%8.3f (%+.3f/%+.3f)' % (v[0], v[0] - r[0] if r else float('nan'), v[0] - m[0] if m else float('nan')))
        print('%-52s %s' % (name, '  '.join(cells)))
    print('  (cells: target (against G0t / against G0u main))')
