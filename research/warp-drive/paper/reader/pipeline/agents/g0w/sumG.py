"""G0w summaries (from G0v's sumV.py; reference G0v's headline g0v/_vFKC_w5): python3 sumG.py TAG [TAG ...] [-N 4|6] [-ref TAG REFDIR]
Per case: target and its gain on G0u's main (g0u/_u), f, rho, what binds, mu, x, s1, the pair, sb, theta, split, S_F and its
e_o / e_i parts, the lead of s_*'s theta-weighted supremum at the optimum (pair, x), and the one-family records at the optimum's mu."""
import json, os, sys, math
G0U = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v'
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
OFF = math.log10(8 * math.sqrt(2))
ENT = {4: ('C_P0', 'C_1', 'k_rec'), 6: ('C_P0', 'C_1', 'M^(2)')}
BY = {0: 'eps', 1: 'r', 2: 's_*'}
args = sys.argv[1:]
NS = [4, 6]
if '-N' in args:
    i = args.index('-N'); NS = [int(args[i + 1])]; del args[i:i + 2]
ref = ('_vFKC_w5', G0U)
if '-ref' in args:
    i = args.index('-ref'); ref = (args[i + 1], args[i + 2]); del args[i:i + 3]
def load(seed, N, us, tg, d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tg))
    return json.load(open(fn))['%.2f' % float(us)] if os.path.exists(fn) else None
def lead(J, v, N):
    P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {})
    ss = P.get('ssup', {}).get('%g|%g' % (v[6], v[7]), {}).get('%g' % v[22])
    if not ss: return '-'
    e = ss[2:]; o = sorted(range(3), key=lambda i: -e[i])
    return '%s by %.3f over %s (%s %.3f below it)' % (ENT[min(N, 6)][o[0]], e[o[0]] - e[o[1]], ENT[min(N, 6)][o[1]], ENT[min(N, 6)][o[2]], e[o[1]] - e[o[2]])
for N in NS:
    for tg in args:
        print('== L%d %s (gain on %s)' % (N, tg, ref[0]))
        for s, u, nm in CASES:
            J = load(s, N, u, os.path.basename(tg), os.path.dirname(tg) or '.')
            if J is None:
                print('  %-7s missing' % nm); continue
            v = J['rule']['1|-']; R = load(s, N, u, ref[0], ref[1]); rv = R['rule']['1|-'] if R else None
            rf = v[29] if isinstance(v[29], dict) else {}
            sfo = rf.get('SFoi'); sfs = (' (o %.2f i %.2f)' % tuple(sfo)) if sfo else ''
            gap = v[12]
            print('  %-7s %.3f (%s) f %.3f rho %.3f [rho by %s] | %s %.2f | mu %g x %g s1 %.3g t1 %.3g t2 %g sb %g th %g sp %g [%s] | S_F %.2f%s' % (
                nm, v[0], ('%+.3f' % (v[0] - rv[0])) if rv else '-', v[1], v[2], BY[v[3]], 's_* binds, closing' if gap > 0 else 'closing binds, s_*', abs(gap),
                v[10], v[22], v[13], v[6], v[7], v[9], v[5], v[11], rf.get('route', '?'), v[23] - OFF, sfs))
            print('            lead: %s' % lead(J, v, N))
            print('            caps: s1 %.3g = min(s0/2 [sb/2 %.3g, 1/(4 k3) %.3g], c*k/2 %.3g, s_theta %.3g); k3 %.4g; x %.4g -> grid %g' % (v[13], rf.get('sbh', float('nan')), rf.get('k3h', float('nan')), rf.get('cK', float('nan')), rf.get('capv', float('nan')), rf.get('k3', float('nan')), v[21], v[22]))
            of = J.get('onef', {}).get(str(N), {}).get('%g' % v[10])
            if of:
                op = of['one_over_pc']
                print('            one family at mu: L frac %s; cand %s; one/per-constant sup: %s; C1r %+.3f C10 %+.3f' % (
                    ' '.join('%s:%.2f' % kv for kv in of['L_frac'].items() if kv[1] > 0), ' '.join('%.2f' % z for z in of['c_frac']),
                    ' '.join('%s %+.3f' % kv for kv in op.items()), of['C1r_over_pc'], of['C10_over_pc']))
            rr = J.get('rf', {}).get(str(N), {}).get('%g' % v[10])
            if rr and rr.get('one0'):
                o0 = rr['one0']
                print('            zeroth family (t %g): one/per-constant sup f %+.3f h %+.3f C_P0 %+.3f; C00 %+.3f; cand %s; L0 %s' % (rr['t'], o0['f_sup'], o0['h_sup'], o0['cp0_sup'], o0['C00_sup'], ' '.join('%.2f' % z for z in o0['csel']), ' '.join('%s:%.2f' % kv for kv in o0.get('L0frac', {}).items())))
            nr = J.get('nrule')
            if nr: print('            n rule w %g: dominated %.3f, n q %s' % (nr['w'], nr['dom_frac'], ' '.join('%.3g' % z for z in (nr['n_q'] or []))))
