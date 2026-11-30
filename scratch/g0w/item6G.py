"""item 6: f (weighted, orders <= N) and rho (unweighted, orders <= N-1) apart at the max-min optimum of TAG, with its parameters,
rho's three bounds (eps / r / s_*), f's two (closing / s_*), upsilon at the operative point, and the split trade (deduced from the
rule's formulas at the optimum's other parameters: f + log10(sp'/sp), rho = min(rho_eps + log10((1-sp')/(1-sp)), rho_r, rho_s)).
python3 item6V.py TAG"""
import json, sys, math
CASES = [(1, '-2.0', '(1, D_A)'), (2, '-1.1', '(2, D*)'), (1, '-1.1', '(1, D*)'), (2, '-2.0', '(2, D_A)')]
tag = sys.argv[1]
for N in (4, 6):
    for s, u, nm in CASES:
        J = json.load(open('levelV_s%d_%d_%s%s.json' % (s, N, u, tag)))['%.2f' % float(u)]
        v = J['rule']['1|-']
        f, r = v[1], v[2]; gap = v[12]
        n18 = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {}).get('n18', {}).get('%g' % v[22], {})
        print('L%d %s: f %.3f rho %.3f stricter %s by %.2f | 1/10: f %.2f rho %.2f | mu %g x %g s1 %.3g t1 %.3g t2 %g sb %g th %g r %g split %g eta0 1e%.2f route %s y-s %g | ups op %.3g med %.3g | f by %s (other %.2f away) | rho bounds eps %.2f r %.2f s* %.2f' % (
            N, nm, f, r, 'f' if f < r else 'rho', abs(f - r), f - 1, r - 1, v[10], v[22], v[13], v[6], v[7], v[9], v[5], v[8], v[11], v[4], v[29].get('route'), v[25],
            n18.get('ups_at_sup', float('nan')), n18.get('ups_med', float('nan')), 's_*' if gap > 0 else 'closing', abs(gap), v[15], v[16], v[17]))
        sp = v[11]
        row = []
        for sp2 in (0.999, 0.99, 0.95, 0.9, 0.8, 0.7, 0.5):
            f2 = f + math.log10(sp2 / sp); r2 = min(v[15] + math.log10((1 - sp2) / (1 - sp)), v[16], v[17])
            row.append('%g: %.2f; %.2f' % (sp2, f2, r2))
        print('      split trade (deduced) sp: f; rho -> ' + ' | '.join(row))
