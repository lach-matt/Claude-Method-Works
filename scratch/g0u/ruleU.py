"""tables for G0u: python3 ruleU.py TAG [N] [REFTAG [REFDIR]]   (default TAG _u, both levels; ref G0t's _t in ../g0t)
Per case: max min(f, rho) and its change against the reference, f and rho apart, what binds, the caps of s_1^v, the S_F split,
the lead of s_*'s theta-weighted supremum at the optimum (pair, x) and its margin, and the P-GRD18 records at the optimum's x
(the fall of the entry against its upsilon = 1 form, the chosen upsilon, K_sharp^u / (k_sharp K_rec), ...)."""
import json, os, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
OFF = math.log10(8 * math.sqrt(2))
tag = sys.argv[1] if len(sys.argv) > 1 else '_u'
NS = [int(sys.argv[2])] if len(sys.argv) > 2 and sys.argv[2] != '-' else [4, 6]
RT = sys.argv[3] if len(sys.argv) > 3 else '_t'; RD = sys.argv[4] if len(sys.argv) > 4 else '../g0t'
BY = {0: 'eps', 1: 'r', 2: 's_*'}
ENT = {4: ('C_P0', 'C_1', 'k_rec'), 6: ('C_P0', 'C_1', 'M^(2)')}
def load(seed, N, us, tg, d='.'):
    fn = os.path.join(d, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tg))
    return json.load(open(fn))['%.2f' % float(us)] if os.path.exists(fn) else None
def line(v):
    mm, f, rho, by = v[:4]; gap = v[12]; rf = v[29] if isinstance(v[29], dict) else {}
    s = '%.3f [%s] f %.3f rho %.3f (rho by %s) | %s %.2f | th %g t1 %.3g t2 %g r %g sb %g mu %g sp %g s1 %.3g eta0 %.2f x %g y-s %g | S_F %.2f' % (
        mm, rf.get('route', '?'), f, rho, BY[by], 's_* binds, closing' if gap > 0 else 'closing binds, s_*', abs(gap), v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[13], v[4], v[22], v[25], v[23] - OFF)
    if v[28]:
        s += ' [lin %.2f prod %.2f KKlead %.2f]' % tuple(v[28])
    if 'capv' in rf:
        cp = {'s0/2 (k3)': rf['k3h'], 's_flat/2': rf['sbh'], 'c*kap/2': rf['cK'], 'theta cap': rf['capv']}
        s += '\n            s1 caps: ' + ', '.join('%s %.3g (x%.2f)' % (k_, v_, v_ / v[13]) for k_, v_ in cp.items()) + '; k3 %.4g, x_a %.4g' % (rf['k3'], v[21])
    s += '\n            rho bounds: eps %.2f, r %.2f, s_* %.2f' % (v[15], v[16], v[17])
    return s
for N in NS:
    for seed, us, name in CASES:
        J = load(seed, N, us, tag)
        if J is None: continue
        R = J['rule']; v = R['1|-']
        Jr = load(seed, N, us, RT, RD); rv = Jr['rule']['1|-'] if Jr else None
        print('L%d %s: %.3f (ref %s %s, %s)' % (N, name, v[0], RT, '%.3f' % rv[0] if rv else '-', '%+.3f' % (v[0] - rv[0]) if rv else '-'))
        print('   best   ', line(v))
        if rv: print('   ref    ', line(rv).split('\n')[0])
        if N >= 6:
            for k in ('1|-s', '1|-r'):
                if k in R: print('   %-7s %.3f [%s]' % (k, R[k][0], R[k][29].get('route')))
        P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {})
        ss = P.get('ssup', {}).get('%g|%g' % (v[6], v[7]), {}).get('%g' % v[22])
        if ss:
            print('   s_* weighted sup at the optimum (pair, x): led by %s by %.3f dec; log10 entries %s' % (ENT[min(N, 6)][ss[0]], ss[1], ' '.join('%.3f' % z for z in ss[2:])))
        if rv:
            Pr = Jr.get('patt', {}).get(str(N), {}).get('%g' % rv[10], {})
            ssr = Pr.get('ssup', {}).get('%g|%g' % (rv[6], rv[7]), {}).get('%g' % rv[22])
            if ssr: print('   ref s_* weighted sup: led by %s by %.3f; entries %s' % (ENT[min(N, 6)][ssr[0]], ssr[1], ' '.join('%.3f' % z for z in ssr[2:])))
            if ss and ssr and abs(v[22] - rv[22]) < 1e-12 and v[6] == rv[6] and v[7] == rv[7] and v[10] == rv[10]:
                print('   same (mu, pair, x): fall of the weighted sup entries %s' % ' '.join('%+.3f' % (a - b) for a, b in zip(ss[2:], ssr[2:])))
        n18 = P.get('n18', {}).get('%g' % v[22])
        if n18:
            print('   n18 at x %g: entry/its upsilon=1 form: sup %+.3f med %+.3f max ratio %.4f (at its sup %.4f) | ups med %.3g at sup %.3g; at the grid ends %.3f/%.3f, =1 %.3f | at sup: K^u/kK %.3f kG^u/kkG %.3f om %.3f (om1 %.3f) K_rec^r/kK %.3f T leads %s (|T|^-1 %.3f lam^-1/2 %.3f) | cap frac %.3f%s' % (
                v[22], n18['ent_over_k_sup'], n18['ent_over_k_med'], n18['ent_over_k_max'], n18['ent_over_k_at_ksup'], n18['ups_med'], n18['ups_at_sup'], n18['ups_lo_frac'], n18['ups_hi_frac'],
                n18['ups_one_frac'], n18['K_over_KS_at_sup'], n18['kG_over_KSkG_at_sup'], n18['om_at_sup'], n18['om1_at_sup'], n18['KRR_over_KS_at_sup'], n18['T_leads_at_sup'],
                n18['Tinv_at_sup'], n18['lmh_at_sup'], n18['cap_frac'],
                (' | rho part/k: sup %+.3f max %.3f; eta0 part/k sup %+.3f' % (n18['rho_over_k_sup'], n18['rho_over_k_max'], n18['zero_over_k_sup'])) if 'rho_over_k_sup' in n18 else ''))
        rf = J.get('rf', {}).get(str(N), {}).get('%g' % v[10])
        if rf and 'a_CP0_sup' in rf:
            print('   zeroth order at mu %g (t %g, G0t t %g): sup falls C_S^f %+.3f C_S^h %+.3f C_P0 %+.3f (C_P0 at G0t\'s sup point %+.3f) | pointwise C_P0 min/med/max %+.3f/%+.3f/%+.3f | h leads %.2f (G0t %.2f) | u0 new/old med %.3f | first way pointwise fall q0/q50/q100 %+.3f/%+.3f/%+.3f' % (
                v[10], rf['t'], rf['a_tO'], rf['a_CSf_sup'], rf['a_CSh_sup'], rf['a_CP0_sup'], rf['a_CP0_at_oldsup'], rf['a_CP0_pt'][0], rf['a_CP0_pt'][2], rf['a_CP0_pt'][4],
                rf['a_hlead_frac'], rf['a_hlead_frac_old'], rf['a_uratio_med'], rf['a_fw_fall'][0], rf['a_fw_fall'][2], rf['a_fw_fall'][4]))
        un = J.get('u1n', {}).get(str(N), {}).get('%g' % v[10])
        if un: print('   u_1 at x_D: med %.4g min %.4g max %.4g; new/G0t med %.3f; at the floor 1/2 %.3f' % (un['med'], un['min'], un['max'], un['ratio_med'], un['floor_frac']))
        kr = J.get('krr', {}).get(str(N))
        if kr: print('   K_rec^r/(k_sharp K_rec) over all points: med %.3f min %.3f max %.3f; T leads at %.3f of the points; HMAX %.3g' % (kr['med'], kr['min'], kr['max'], kr['T_frac'], kr['HMAX']))
        for k_ in ('n18_err', 'n18_err2', 'ssup_err', 'dg18_err', 'n17_err'):
            if k_ in P: print('   ', k_, P[k_])
