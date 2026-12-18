"""G0r summary: python3 sumR.py  -- the targets of every variant against G0q and against the P-GRD15 main run (computed)."""
import json, os, math
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
def get(seed, N, us, tag, key='1|-', d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag))
    if not os.path.exists(fn): return None
    R = json.load(open(fn))['%.2f' % float(us)]['rule']
    return R.get(key)
VAR = [('_r', '1|-', 'P-GRD15 main (best route)'), ('_r', '1|-s', 'main, route (s) only'), ('_r', '1|-r', 'main, route (r) only'),
       ('_rzo', '1|-', 'C_S^f and y0^h both off (route alone at L6)'), ('_rnof', '1|-', 'C_S^f off'), ('_rnoh', '1|-', 'y0^h = y0'),
       ('_rnoh', '1|-s', 'y0^h = y0, route (s)'), ('_rnof', '1|-s', 'C_S^f off, route (s)'),
       ('_r', '0.1|-', 'main, eps rho coeff x 0.1'), ('_r', '0.1|-s', 'main route (s), rho x 0.1'),
       ('_rkrc', '1|-', 'k_rec C_1 term / 2'), ('_rk16', '1|-', 'round 16 constants (P-GRD16)'),
       ('_rmpc1', '1|-', 'M_p C_1 part / 2'), ('_rmpcs', '1|-', 'M_p C_S part / 2')]
for N in (4, 6):
    print('=== level %d ===' % N)
    ref = [get(s, N, u, '_q', d='../g0p') for s, u in CASES]
    main = [get(s, N, u, '_r') for s, u in CASES]
    print('%-46s %s' % ('G0q', '  '.join('%8.3f' % r[0] if r else '    -   ' for r in ref)))
    for tag, key, name in VAR:
        vs = [get(s, N, u, tag, key) for s, u in CASES]
        if not any(vs): continue
        cells = []
        for v, r, m in zip(vs, ref, main):
            if v is None: cells.append('    -                ')
            else: cells.append('%8.3f (%+.3f/%+.3f)' % (v[0], v[0] - r[0] if r else float('nan'), v[0] - m[0] if m else float('nan')))
        print('%-46s %s' % (name, '  '.join(cells)))
    print('  (cells: target (against G0q / against P-GRD15 main))')
