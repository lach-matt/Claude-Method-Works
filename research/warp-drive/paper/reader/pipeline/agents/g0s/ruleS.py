"""tables for G0s: python3 ruleS.py TAG [N]   (default TAG _s, both levels)
Per case: max min(f, rho) and its change against G0r (L6: g0r _r; L4: g0r _rk16, _rk16f for D*), f and rho apart, what binds,
the caps of s_1^v, the S_F split, and at the optimum: which entry leads C_P^v and s_*'s theta-weighted supremum (margin),
and the round-17 diagnostics (M_n against k_1 M_p, the coupling share, C_1^k against K_rec C_1^l, h or f leading)."""
import json, os, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
OFF = math.log10(8 * math.sqrt(2))
tag = sys.argv[1] if len(sys.argv) > 1 else '_s'
NS = [int(sys.argv[2])] if len(sys.argv) > 2 else [4, 6]
BY = {0: 'eps', 1: 'r', 2: 's_*'}
ENT = {4: ('C_P0', 'C_1', 'k_rec^k'), 6: ('C_P0', 'C_1', 'entry')}
def ref(seed, N, us):
    cand = [('../g0r', '_r')] if N == 6 else ([('../g0r', '_rk16f'), ('../g0r', '_rk16')] if us == '-1.1' else [('../g0r', '_rk16')])
    for d_, t_ in cand:
        fn = os.path.join(d_, 'levelV_s%d_%d_%s%s.json' % (seed, N, us, t_))
        if os.path.exists(fn):
            return json.load(open(fn))['%.2f' % float(us)]['rule']['1|-'], t_
    return None, None
def load(seed, N, us, tg):
    fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tg)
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
    return s
for N in NS:
    for seed, us, name in CASES:
        J = load(seed, N, us, tag)
        if J is None: continue
        R = J['rule']; v = R['1|-']
        rv, rt = ref(seed, N, us)
        print('L%d %s: %.3f (G0r%s %s, %s)' % (N, name, v[0], rt or '', '%.3f' % rv[0] if rv else '-', '%+.3f' % (v[0] - rv[0]) if rv else '-'))
        print('   best   ', line(v))
        if N >= 6:
            for k in ('1|-s', '1|-r'):
                if k in R: print('   %-7s %.3f [%s]' % (k, R[k][0], R[k][29].get('route')))
        P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {})
        lf = P.get('lead_frac')
        if lf: print('   C_P^v lead at x_D (%s): %s' % ('/'.join(ENT[min(N, 6)]), '/'.join('%.2f' % x for x in lf)))
        ss = P.get('ssup', {}).get('%g|%g' % (v[6], v[7]), {}).get('%g' % v[22])
        if ss:
            print('   s_* weighted sup at the optimum (pair, x): led by %s by %.3f dec; log10 entries %s' % (ENT[min(N, 6)][ss[0]], ss[1], ' '.join('%.3f' % z for z in ss[2:])))
        n17 = P.get('n17', {}).get('%g' % v[22])
        if n17:
            for m_ in ('m1', 'm2'):
                q = n17.get(m_)
                if q: print('   n17 %s: log sup M_n/sup k1 M_p %+.3f (median %+.3f, max ratio %.3f), krn/(k1core M_p) max %.3f, coupling share at sup %.4f' % (
                    m_, q['Mn_over_kMp_sup'], q['Mn_over_kMp_med'], q['Mn_over_kMp_max'], q['krn_over_k1core_Mp_max'], q['coup_share_at_sup']))
            print('   n17: log sup C_1^k/sup K C_1^l %+.3f (median ratio %+.3f); h leads k_rec^n on %.2f' % (n17['C1k_over_KC1l_sup'], n17['C1k_over_KC1l_med'], n17['h_lead_frac']))
        dg = P.get('dg17')
        if dg:
            print('   dg17 at mu %g pair %s x %g:' % (dg['mu'], dg['pair'], dg['x']))
            for m_ in ('m2', 'm1'):
                q = dg[m_]
                print('     %s: weighted sup M_n/k1M_p %+.3f; at new sup %+.3f, at old sup %+.3f, unweighted %+.3f; s at new %.4f (old %.4f), k1core/KK %.4f; coupling %.4f (old %.4f)' % (
                    m_, q['Mn_over_kMp_wsup'], q['Mn_over_kMp_at_new'], q['Mn_over_kMp_at_old'], q['Mn_over_kMp_usup'], q['s_at_new'], q['s_at_old'], q['k1core_over_KSKr_at_new'],
                    q['coup_share_at_new'], q['coup_share_wsup_old']))
                print('        parts %s (sum check %.4f), h leads %s; C1k/KC1l at %.3f (weighted sup %+.3f), omega %.3f grid %.3f, K_rec %.3f k_G %.3f; log C1l/M_p %+.3f; M_p^(2) C1 share %.3f; lead %d; w-entries %s; z1k %.3g z2k %.3g' % (
                    ' '.join('%s %.3f' % kv for kv in q['parts_share'].items()), q['parts_sum_check'], q['h_leads_at_sup'], q['C1k_over_KC1l_at'], q['C1k_over_KC1l_wsup'],
                    q['omega_at'], q['wgrid_at'], q['Krec_at'], q['kG_at'], q['C1l_over_Mp'], q['MpC2_share_at'], q['lead_total'], ' '.join('%.3f' % z for z in q['w_entries']), q['z1k_at'], q['z2k_at']))
        for k_ in ('n17_err', 'ssup_err', 'dg17_err'):
            if k_ in P: print('   ', k_, P[k_])
