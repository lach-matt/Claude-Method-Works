"""python3 dumpX.py N TAG[@rule_mode] ...: one compact line per case and tag (computed): target, gain on G0w (_vH_w5) and
on the first tag, f, rho, rho by, s_* or closing and the distance, lead, mu, x level, x^z, s1, the term binding s1, pair,
sb, theta, split, route, log10 S_F."""
import json, os, sys, math
SP = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CASES = [(1, '-2.0', 's1DA'), (2, '-2.0', 's2DA'), (1, '-1.1', 's1D*'), (2, '-1.1', 's2D*')]
OFF = math.log10(8 * math.sqrt(2)); BY = {0: 'eps', 1: 'r', 2: 's*'}
ENT = {4: ('CP0', 'C1', 'krec'), 6: ('CP0', 'C1', 'M2')}
N = int(sys.argv[1]); tags = sys.argv[2:]
def load(s, u, tg):
    d, t = os.path.dirname(tg) or '.', os.path.basename(tg)
    t, _, rk = t.partition('@')
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (s, N, u, t))
    if not os.path.exists(fn): return None
    J = json.load(open(fn))['%.2f' % float(u)]
    if rk:
        if rk not in J: return None
        J = dict(J); J['rule'] = J[rk]
    return J
def bind(v):
    rf = v[29]; s1 = v[13]
    for n, t in (('sb', rf.get('sbv')), ('cK', rf.get('cK')), ('cap', rf.get('capv')), ('sb/2', rf.get('sbh')), ('1/4k3', rf.get('k3h'))):
        if t is not None and abs(s1 / t - 1) < 1e-9: return n
    return 'x'
for s, u, nm in CASES:
    G = load(s, u, SP + '/g0w/_vH_w5'); g = G['rule']['1|-'][0]
    F = load(s, u, tags[0]); f0 = F['rule']['1|-'][0] if F else None
    for tg in tags:
        J = load(s, u, tg)
        if J is None: print('%s %-22s -' % (nm, tg)); continue
        v = J['rule']['1|-']
        P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {}).get('ssup', {}).get('%g|%g' % (v[6], v[7]), {}).get('%g' % v[22])
        ld = '-'
        if P:
            e = P[2:]; o = sorted(range(3), key=lambda i: -e[i]); ld = '%s>%s %.3f (3rd %.3f)' % (ENT[N][o[0]], ENT[N][o[1]], e[o[0]] - e[o[1]], e[o[1]] - e[o[2]])
        print('%s %-22s %.3f (%+.3f; %s) f %.3f r %.3f [%s] %s %.2f | %s | mu %g xl %g xz %.4f s1 %.4g [%s] t %.3g/%g sb %g th %g sp %g %s SF %.2f' % (
            nm, tg, v[0], v[0] - g, ('%+.3f' % (v[0] - f0)) if f0 is not None else '-', v[1], v[2], BY[v[3]], 's*' if v[12] > 0 else 'CL', abs(v[12]),
            ld, v[10], v[22], v[21], v[13], bind(v), v[6], v[7], v[9], v[5], v[11], v[29].get('route'), v[23] - OFF))
