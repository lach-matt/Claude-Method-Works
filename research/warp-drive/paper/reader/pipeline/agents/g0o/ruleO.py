"""tables for G0o: python3 ruleO.py TAG [REFTAG] -- REFTAG a G0n tag, or 'g0n' for G0m's main values.
S_F is printed as log10 S_F itself (the record's entry 23 carries + log10(8 sqrt2), which is removed here)."""
import json, os, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
G0L = {4: {'s1 D_A': -24.812, 's2 D_A': -23.478, 's1 D*': -31.647, 's2 D*': -28.661}, 6: {'s1 D_A': -35.841, 's2 D_A': -32.485, 's1 D*': -44.793, 's2 D*': -38.689}}   # G0n (level 4), G0m (level 6)
BY = {0: 'eps budget', 1: 'r budget', 2: 's_* term'}
OFF = math.log10(8 * math.sqrt(2))
tag = sys.argv[1] if len(sys.argv) > 1 else '_p'
ref = sys.argv[2] if len(sys.argv) > 2 else 'g0n'
for N in (4, 6):
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag)
        if not os.path.exists(fn): continue
        J = json.load(open(fn))['%.2f' % float(us)]
        R = J['rule']; v = R['1|-']
        mm, f, rho, by, eta0, th, t1, t2, r, sb, mu, sp, gap, s1, eta, rt1, rt2, rt3, lcoef, leme, fclose, xa, xl, MF, SM = v[:25]
        s_, lq, lt = (v[25], v[26], v[27]) if len(v) > 25 else (0, 0, 0)
        if ref == 'g0n':
            rv = G0L[N][name]
        else:
            fb = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, ref)
            rv = json.load(open(fb))['%.2f' % float(us)]['rule']['1|-'][0] if os.path.exists(fb) else float('nan')
        print('L%d %s: max min %.2f (ref %.2f, %+.2f) f %.2f rho %.2f (%s; rt %.2f %.2f %.2f) eta0 %.1f | th %g t1 %.3g t2 %g r %g mu %g sb %g split %g | %s %.2f s1 %.2e x^z %.3g | s %g log q %.2f log t %.2f | log S_F %.2f S_M %s' % (
            N, name, mm, rv, mm - rv, f, rho, BY[by], rt1, rt2, rt3, eta0, th, t1, t2, r, mu, sb, sp, 's_* binds' if gap > 0 else 'closing binds', abs(gap), s1, xa,
            s_, lq, lt, MF - OFF, '%.2f' % SM if SM is not None else '-'))
        for k in ('0.1|-', '1|nw', '1|c9'):
            if k in R:
                w = R[k]; print('     %-6s: %.2f (%+.2f) f %.2f rho %.2f th %g t2 %g mu %g s %s %s %.2f' % (k, w[0], w[0] - mm, w[1], w[2], w[5], w[7], w[10], w[25] if len(w) > 25 else '-', 's_*' if w[12] > 0 else 'closing', abs(w[12])))
        if len(sys.argv) > 3:
            for k, w in sorted(J['rule_th'].items()):
                if k.startswith('1|-|'):
                    print('     th|s %-12s %.2f f %.2f rho %.2f gap %+.2f S_F %.2f S_M %s t2 %g mu %g' % (k[4:], w[0], w[1], w[2], w[12], w[23] - OFF, '%.2f' % w[24] if w[24] is not None else '-', w[7], w[10]))
            P = J.get('patt', {}).get(str(N), {})
            for m, d in sorted(P.items(), key=lambda t: -float(t[0])):
                print('     patt mu %s: ' % m + ' '.join('%s=%s' % (k_, ('%.3g' % v_) if isinstance(v_, float) else v_) for k_, v_ in d.items() if k_ not in ('q', 'FR')))
