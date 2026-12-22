"""G0x summaries: python3 sumX.py TAG[@rule_mode] [TAG ...] [-N 4|6] [-ref TAG REFDIR] [-w TAG WDIR]
Per case: target, its gain on G0w's headline (g0w/_vH_w5) and on the writer's (p23n/_vq_d_w5s), f, rho, what binds, the lead
of s_*'s theta-weighted supremum at the optimum, and s1 with the term that binds it: s_flat (P23SB: the cap s_flat itself),
c_* kappa/2, s_(theta,Theta) (the run's cap capv), or none of them (s1 = x/(0.625 k3 + x) at the optimum's x level, i.e. the
optimum is interior in s1 at that level, or at the grid's top x level). Also the containment check of a cz record (computed)."""
import json, os, sys, math
SP = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
OFF = math.log10(8 * math.sqrt(2))
ENT = {4: ('C_P0', 'C_1', 'k_rec'), 6: ('C_P0', 'C_1', 'M^(2)')}
BY = {0: 'eps', 1: 'r', 2: 's_*'}
args = sys.argv[1:]
NS = [6, 4]
if '-N' in args:
    i = args.index('-N'); NS = [int(args[i + 1])]; del args[i:i + 2]
ref = ('_vH_w5', SP + '/g0w')
if '-ref' in args:
    i = args.index('-ref'); ref = (args[i + 1], args[i + 2]); del args[i:i + 3]
wr = ('_vq_d_w5s', SP + '/p23n')
if '-w' in args:
    i = args.index('-w'); wr = (args[i + 1], args[i + 2]); del args[i:i + 3]
def load(seed, N, us, tg, d='.'):
    tg, _, rk = tg.partition('@')                       # TAG@rule_v: the record's further rule mode in place of its rule
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tg))
    if not os.path.exists(fn): return None
    J = json.load(open(fn))['%.2f' % float(us)]
    if rk:
        if rk not in J: return None
        J = dict(J); J['rule'] = J[rk]
    return J
def lead(J, v, N):
    P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {})
    ss = P.get('ssup', {}).get('%g|%g' % (v[6], v[7]), {}).get('%g' % v[22])
    if not ss: return '-'
    e = ss[2:]; o = sorted(range(3), key=lambda i: -e[i])
    return '%s by %.3f over %s (%s %.3f below it)' % (ENT[N][o[0]], e[o[0]] - e[o[1]], ENT[N][o[1]], ENT[N][o[2]], e[o[1]] - e[o[2]])
def s1bind(v, free=True):
    rf = v[29] if isinstance(v[29], dict) else {}
    s1 = v[13]; sb = rf.get('sbv', 2 * rf.get('sbh', float('nan'))); cK = rf.get('cK'); cv = rf.get('capv')
    terms = [('s_flat', sb), ('c*k/2', cK), ('s_(th,Th)', cv), ('s_flat/2', rf.get('sbh')), ('1/(4 sup k3)', rf.get('k3h'))]
    hit = [n for n, t in terms if t is not None and abs(s1 / t - 1) < 1e-9]
    return (hit[0] if hit else 'x level'), terms, rf
def mus(J, N):
    return sorted(float(k) for k in J.get('rf', {}).get(str(N), {}).keys())
for N in NS:
    for tg in args:
        print('== L%d %s (gain on %s; on the writer %s)' % (N, tg, ref[0], wr[0]))
        for s, u, nm in CASES:
            J = load(s, N, u, os.path.basename(tg), os.path.dirname(tg) or '.')
            if J is None:
                print('  %-7s missing' % nm); continue
            v = J['rule']['1|-']; R = load(s, N, u, ref[0], ref[1]); rv = R['rule']['1|-'] if R else None
            W = load(s, N, u, wr[0], wr[1]); wv = W['rule']['1|-'] if W else None
            rf = v[29] if isinstance(v[29], dict) else {}
            gap = v[12]; ms = mus(J, N); end = '*' if len(ms) > 1 and v[10] in (ms[0], ms[-1]) else ''
            print('  %-7s %.3f (%s; writer %s) f %.3f rho %.3f [rho by %s] | %s %.2f | mu %g%s x %g (x^z %.4f) s1 %.4g t1 %.3g t2 %g sb %g th %g sp %g [%s] | S_F %.2f' % (
                nm, v[0], ('%+.3f' % (v[0] - rv[0])) if rv else '-', ('%.3f, mine %+.3f' % (wv[0], v[0] - wv[0])) if wv else '-', v[1], v[2], BY[v[3]],
                's_* binds, closing' if gap > 0 else 'closing binds, s_*', abs(gap), v[10], end, v[22], v[21], v[13], v[6], v[7], v[9], v[5], v[11], rf.get('route', '?'), v[23] - OFF))
            print('            lead: %s' % lead(J, v, N))
            b, terms, _ = s1bind(v)
            print('            s1 %.4g bound by %s; %s; k3 %.5g; s1 at x 0.99: %.4g; capvn %s' % (
                v[13], b, '; '.join('%s %.4g' % (n, t) for n, t in terms if t is not None), rf.get('k3', float('nan')),
                0.99 / (0.625 * rf.get('k3', float('nan')) + 0.99), ('%.4g' % rf['capvn']) if 'capvn' in rf else '-'))
            if 'capvn' in rf:
                xa = v[13] * rf['k3'] * 0.625 / (1 - v[13])
                ok = v[13] <= min(rf['sbv'], rf['cK'], rf['capvn']) * (1 + 1e-12) and xa < 1
                print('            admissible in def:tl5-hftheta-constants: %s (s1 %.4g <= min(s_flat %.3g, c*k/2 %.4g, s_(th,Th) new %.4g); x^z %.4f < 1)' % (
                    ok, v[13], rf['sbv'], rf['cK'], rf['capvn'], xa))
