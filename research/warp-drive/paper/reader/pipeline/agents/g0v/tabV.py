"""python3 tabV.py N BASE TAG [TAG ...]: one line per tag: target (gain on G0u's main) and (gain on BASE) per case, the optimum's mu, and
markers: '*' the optimum mu at an end of the run's mu grid, '!' a target below G0u's (computed). A tag may be DIR/TAG."""
import json, os, sys
G0U = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0u'
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
N = int(sys.argv[1]); base = sys.argv[2]; tags = sys.argv[3:]
def load(s, u, tg):
    d, t = (os.path.dirname(tg) or '.'), os.path.basename(tg)
    if t == '_u': d = G0U
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (s, N, u, t))
    if not os.path.exists(fn): return None
    J = json.load(open(fn))['%.2f' % float(u)]
    mus = sorted(float(k) for k in J.get('rf', {}).get(str(N), {}).keys())
    return J['rule']['1|-'], mus
print('L%d  (s1 D_A / s2 D_A / s1 D* / s2 D*): target (on G0u; on %s) mu' % (N, base))
for tg in tags:
    cells = []
    for s, u in CASES:
        a = load(s, u, tg); g = load(s, u, '_u'); b = load(s, u, base)
        if a is None: cells.append('-'); continue
        v, mus = a; m = v[10]
        end = '*' if mus and (abs(m - mus[0]) < 1e-15 or abs(m - mus[-1]) < 1e-15) else ''
        cells.append('%.3f (%+.3f; %s) %g%s' % (v[0], v[0] - g[0][0], ('%+.3f' % (v[0] - b[0][0])) if b else '-', m, end))
    print('%-12s ' % tg + ' | '.join(cells))
