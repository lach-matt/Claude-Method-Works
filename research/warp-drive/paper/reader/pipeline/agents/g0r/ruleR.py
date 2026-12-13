"""tables for G0r: python3 ruleR.py TAG [REFTAG [REFDIR]]   (default REFTAG _q in ../g0p, G0q's main grid)
Per case: max min(f, rho) (best route), its change against REFTAG, route (s) and route (r) apart (level 6), what binds, the
S_F split, and at the optimal mu: which entry leads C_P^v, the falls of C_S^f and C_S^h, y0^h and its cost, M_p's split."""
import json, os, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
OFF = math.log10(8 * math.sqrt(2))
tag = sys.argv[1] if len(sys.argv) > 1 else '_r'
ref = sys.argv[2] if len(sys.argv) > 2 else '_q'
refdir = sys.argv[3] if len(sys.argv) > 3 else '../g0p'
BY = {0: 'eps', 1: 'r', 2: 's_*'}
def line(v):
    mm, f, rho, by = v[:4]; gap = v[12]
    rf = v[29] if len(v) > 29 and isinstance(v[29], dict) else {}
    s = '%.3f [%s] f %.3f rho %.3f (rho by %s) | %s %.2f | th %g t1 %.3g t2 %g r %g sb %g mu %g sp %g s1 %.3g eta0 %.2f x %g | S_F %.2f' % (
        mm, rf.get('route', '?'), f, rho, BY[by], 's_* binds' if gap > 0 else 'closing binds', abs(gap), v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[13], v[4], v[22], v[23] - OFF)
    if v[28]:
        s += ' [lin %.2f prod %.2f KKlead %.2f]' % tuple(v[28])
    if 'Rf' in rf:
        s += ' | log r_rho^f %.2f (budget r/2 %.2f), log Rf %.2f vs R_rho %.2f, log mu^-1 C_P0^0 eta0/(0.1 s1) %.2f, eta0/s1 %.2f' % (
            rf['rrf'], math.log10(v[8] / 2), rf['Rf'], rf['Rrho'], rf['c00'], v[4] - math.log10(v[13]))
    return s
for N in (4, 6):
    for seed, us, name in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tag)
        if not os.path.exists(fn): continue
        J = json.load(open(fn))['%.2f' % float(us)]
        R = J['rule']; v = R['1|-']
        fb = os.path.join(refdir, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, ref))
        rv = json.load(open(fb))['%.2f' % float(us)]['rule']['1|-'] if os.path.exists(fb) else None
        print('L%d %s: %.3f (ref %s, %s)' % (N, name, v[0], '%.3f' % rv[0] if rv else '-', '%+.3f' % (v[0] - rv[0]) if rv else '-'))
        print('   best   ', line(v))
        if N >= 6:
            for k in ('1|-s', '1|-r'):
                if k in R: print('   %-7s' % k, line(R[k]))
        for k in ('0.1|-', '0.1|-s', '0.1|-r'):
            if k in R and (N >= 6 or k == '0.1|-'): print('   %-7s %.3f (%+.3f) [%s]' % (k, R[k][0], R[k][0] - v[0], R[k][29].get('route') if isinstance(R[k][29], dict) else '?'))
        P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {})
        lf = P.get('lead_frac'); rf = P.get('rf', {})
        print('   C_P lead (C_P0 / C_1 / third) %s; log sup C_P/sup C_P0 %s, /sup g1C_S^l %s' % (
            '/'.join('%.2f' % x for x in lf) if lf else '-', '%+.3f' % P['CP_over_2CS'] if 'CP_over_2CS' in P else '-', '%+.3f' % P['CP_over_gCSl'] if 'CP_over_gCSl' in P else '-'))
        if rf:
            print('   C_S^f %+.3f (med %+.3f), C_S^h %+.3f (med %+.3f), C_P0/g1C_S^l %+.3f; y0^h mu^2 = %g, cost %.3f (%+.3f); h leads C_P0 on %.2f; pt fall f %s h %s; X/X\' %s' % (
                rf['CSf_over_CSl'], rf['CSf_over_CSl_med'], rf['CSh_over_CSl'], rf['CSh_over_CSl_med'], rf['CP0_over_gCSl'], rf['t'], rf['rho'], math.log10(rf['rho']), rf['hlead_frac'],
                '/'.join('%.2f' % x for x in rf.get('pt_fall_f', [])), '/'.join('%.2f' % x for x in rf.get('pt_fall_h', [])), '/'.join('%.2f' % x for x in rf.get('XoXp', []))))
            if 'uf_cost_max' in rf:
                print('   one u_0: cost to C_S^f max %.3f med %.3f, to C_S^h max %.3f med %.3f; u_0 med %.3g (old %.3g)' % (
                    rf['uf_cost_max'], rf['uf_cost_med'], rf['uh_cost_max'], rf['uh_cost_med'], rf['u0_med'], rf['u0_old_med']))
        for nm in ('Mp2_split', 'Mp1_split'):
            if nm in P:
                m = P[nm]
                print('   %s: C_1 share at sup %.3f (med %.3f), C_S share %.3f; log sup C_1 part/sup M %+.3f, C_S part %+.3f; k1 M over C_P0 %+.2f, over C_1 %+.2f' % (
                    nm, m['C1share_at_sup'], m['C1share_med'], m['CSshare_at_sup'], m['C1_over_M_sup'], m['CS_over_M_sup'], m['kM_over_CP0'], m['kM_over_C1']))
