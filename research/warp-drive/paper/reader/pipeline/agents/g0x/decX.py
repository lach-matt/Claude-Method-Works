"""python3 decX.py: the decomposition (computed targets; differences deduced): per level and case, the target and its gain on
G0w's headline for A_v (P-GRD22 on the widened grids), A (t: the thresholds, changes 1 and 4), D_v (f: the least factors),
D (t f), B_v (r f), B (t r f, the headline); then the differences: t on top of f (D - D_v), on top of r f (B - B_v);
f on top of t (D - A); r on top of t f (B - D), on top of f (B_v - D_v); and with the x level, s1 and its binding term."""
import json, os
SP = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
ROWS = [('A_v', '_vA_w5m', 'rule_v'), ('t (A)', '_vA_w5m', 'rule'), ('f (D_v)', '_vD_w5m', 'rule_v'),
        ('t f (D)', '_vD_w5m', 'rule'), ('r f (B_v)', '_vB_w5m', 'rule_v'), ('t r f (B)', '_vB_w5m', 'rule')]
def get(s, N, u, tag, rk, d=SP + '/g0x'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag))
    if not os.path.exists(fn): return None
    J = json.load(open(fn))['%.2f' % float(u)]
    return J.get(rk, {}).get('1|-')
def bind(v):
    rf = v[29]; s1 = v[13]
    for n, t in (('sb', rf.get('sbv')), ('cK', rf.get('cK')), ('cap', rf.get('capv')), ('sb/2', rf.get('sbh')), ('1/4k3', rf.get('k3h'))):
        if t is not None and abs(s1 / t - 1) < 1e-9: return n
    return 'x'
for N in (6, 4):
    print('== L%d' % N)
    for s, u, nm in CASES:
        g = get(s, N, u, '_vH_w5', 'rule', SP + '/g0w')[0]
        T = {}
        for lab, tag, rk in ROWS:
            v = get(s, N, u, tag, rk); T[lab] = v[0] if v else None
            print('  %-7s %-10s %s' % (nm, lab, ('%.3f (%+.3f) x %g s1 %.4g [%s] t %.3g/%g sb %g' % (v[0], v[0] - g, v[22], v[13], bind(v), v[6], v[7], v[9])) if v else '-'))
        d = lambda a, b: ('%+.3f' % (T[a] - T[b])) if T[a] is not None and T[b] is not None else '-'
        print('  %-7s t|f %s  t|rf %s  f|t %s  r|tf %s  r|f %s  f alone %s  t alone %s  A_v-G0w %s' % (
            nm, d('t f (D)', 'f (D_v)'), d('t r f (B)', 'r f (B_v)'), d('t f (D)', 't (A)'), d('t r f (B)', 't f (D)'),
            d('r f (B_v)', 'f (D_v)'), d('f (D_v)', 'A_v'), d('t (A)', 'A_v'), ('%+.3f' % (T['A_v'] - g)) if T['A_v'] is not None else '-'))
