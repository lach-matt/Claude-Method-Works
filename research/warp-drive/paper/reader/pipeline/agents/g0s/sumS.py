"""G0s summary: python3 sumS.py  -- the targets of every variant against G0r and against the G0s main run (computed).
G0r reference: L6 g0r/_r (P-GRD15), L4 g0r/_rk16 (D_A) and _rk16f (D*) (round 16, the last level-4 theorem)."""
import json, os, math
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
def get(seed, N, us, tag, key='1|-', d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag))
    if not os.path.exists(fn): return None
    return json.load(open(fn))['%.2f' % float(us)]['rule'].get(key)
def g0r(seed, N, us):
    if N == 6: return get(seed, 6, us, '_r', d='../g0r')
    return (get(seed, 4, us, '_rk16f', d='../g0r') if us == '-1.1' else None) or get(seed, 4, us, '_rk16', d='../g0r')
VAR = [('_s', '1|-', 'G0s main (P-GRD17 at L6; round 16 at L4)'), ('_s', '1|-s', 'main, route (s) only'), ('_s', '1|-r', 'main, route (r) only'),
       ('_soff', '1|-', 'P-GRD17 off (optimal mu only)'),
       ('_sc1k', '1|-', 'C_1^k(Gamma B) / 2 in k_rec^n'), ('_sks', '1|-', 'k_sharp / 2 in k_rec^n'),
       ('_sk3', '1|-', 's_1^v x 2 through k_3 / 2 (caps kept)'), ('_sk3c', '1|-', 'lever C: k_3^z in the threshold (caps kept)'), ('_sk3sb', '1|-', 'lever C, s_flat grid raised (D_A only)'),
       ('_ss1m', '1|-', 's_1^v x 2 after the caps'), ('_sc1e', '1|-', 'C_1 (one word) / 2'), ('_sk1w', '1|-', 'L4: kind 1 takes omega'),
       ('_sc1kc1e', '1|-', 'C_1^k / 2 and C_1 / 2'), ('_s', '0.1|-', 'main, eps rho coeff x 0.1')]
for N in (4, 6):
    print('=== level %d ===' % N)
    ref = [g0r(s, N, u) for s, u in CASES]
    main = [get(s, N, u, '_s') for s, u in CASES]
    print('%-46s %s' % ('G0r', '  '.join('%8.3f' % r[0] if r else '    -   ' for r in ref)))
    for tag, key, name in VAR:
        vs = [get(s, N, u, tag, key) for s, u in CASES]
        if not any(vs): continue
        cells = []
        for v, r, m in zip(vs, ref, main):
            if v is None: cells.append('    -                ')
            else: cells.append('%8.3f (%+.3f/%+.3f)' % (v[0], v[0] - r[0] if r else float('nan'), v[0] - m[0] if m else float('nan')))
        print('%-46s %s' % (name, '  '.join(cells)))
    print('  (cells: target (against G0r / against G0s main))')
