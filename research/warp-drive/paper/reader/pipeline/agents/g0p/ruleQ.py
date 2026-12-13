"""tables for G0q: python3 ruleQ.py TAG [REFTAG]   (REFTAG default _l, G0p's main grid)
Per case: max min(f, rho), its change against REFTAG, what binds, the S_F split (linear part f.C_P against the products f2.K^D,
each its own supremum, log10), the share of points where g1 C_S k_A leads K (KKlead), and at the optimal mu which entry leads
C_P (g1 C_S, C_1, the recursion / M_p term) with log10 sup C_P / sup g1 C_S."""
import json, os, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
OFF = math.log10(8 * math.sqrt(2))
tag = sys.argv[1] if len(sys.argv) > 1 else '_q'
ref = sys.argv[2] if len(sys.argv) > 2 else '_l'
for N in (4, 6):
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag)
        if not os.path.exists(fn): continue
        J = json.load(open(fn))['%.2f' % float(us)]
        v = J['rule']['1|-']
        mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1 = v[:14]
        MF, SM = v[23], v[24]
        fb = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, ref)
        rv = json.load(open(fb))['%.2f' % float(us)]['rule']['1|-'][0] if os.path.exists(fb) else float('nan')
        sp_ = v[28] if len(v) > 28 and v[28] is not None else None
        P = J.get('patt', {}).get(str(N), {}).get('%g' % mu, {})
        lf = P.get('lead_frac'); c2 = P.get('CP_over_2CS')
        print('L%d %s: %.2f (ref %.2f, %+.2f) f %.2f rho %.2f | %s %.2f | th %g t2 %g mu %g sb %g split %g s1 %.2e | S_F %.2f S_M %s%s | C_P lead %s sup C_P/g1C_S %s' % (
            N, name, mm, rv, mm - rv, f, rho, 's_* binds' if gap > 0 else 'closing binds', abs(gap), th, t2, mu, sb, sp, s1, MF - OFF,
            '%.2f' % SM if SM is not None else '-',
            (' [lin %.2f prod %.2f, KKlead %.2f]' % tuple(sp_)) if sp_ else '',
            ('/'.join('%.2f' % x for x in lf)) if lf else '-', ('%+.3f' % c2) if c2 is not None else '-'))
        if '0.1|-' in J['rule']:
            w = J['rule']['0.1|-']; print('     rho x 0.1: %.2f (%+.2f) %s %.2f' % (w[0], w[0] - mm, 's_*' if w[12] > 0 else 'closing', abs(w[12])))
