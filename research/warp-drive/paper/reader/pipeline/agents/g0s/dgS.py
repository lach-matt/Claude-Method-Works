"""the level-6 diagnostic runs (_sdg): python3 dgS.py -- at the optimum (mu, pair, x) of each case, M_n^(m) against k_1 M_p^(m)
at the named points, s = k_1/(k_sharp K_rec), the coupling share, C_1^k against K_rec C_1^l, the parts of k_rec^n."""
import json, os
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
NM = ['C_P0', 'C_1', 'entry']
for s, u, nm in CASES:
    fn = 'levelV_s%d_6_%s_sdg.json' % (s, u)
    if not os.path.exists(fn): print(nm, 'missing'); continue
    J = json.load(open(fn))['%.2f' % float(u)]; v = J['rule']['1|-']
    P = J['patt']['6']['%g' % v[10]]
    if 'dg17' not in P: print(nm, 'no dg17', P.get('dg17_err')); continue
    dg = P['dg17']
    print('%s: target %.3f at mu %g pair %s x %g' % (nm, v[0], dg['mu'], dg['pair'], dg['x']))
    for m_ in ('m2', 'm1'):
        q = dg[m_]
        print('  %s: weighted sup M_n/k1M_p %+.3f | at new w-sup %+.3f, at old w-sup %+.3f | s new %.4f old %.4f (k1core/KK %.4f) | coupling %.4f (old %.4f) | parts %s | C1k/KC1l %.3f (w-sup %+.3f) omega %.3f [%.3f] K_rec %.3f | C1l/M_p %+.3f | M_p^(2) C1 share %.3f | w-entries C_P0 %.3f C_1 %.3f M_n %.3f kM_p %.3f' % (
            m_, q['Mn_over_kMp_wsup'], q['Mn_over_kMp_at_new'], q['Mn_over_kMp_at_old'], q['s_at_new'], q['s_at_old'], q['k1core_over_KSKr_at_new'], q['coup_share_at_new'], q['coup_share_wsup_old'],
            ' '.join('%s %.3f' % kv for kv in q['parts_share'].items()), q['C1k_over_KC1l_at'], q['C1k_over_KC1l_wsup'], q['omega_at'], q['wgrid_at'], q['Krec_at'], q['C1l_over_Mp'], q['MpC2_share_at'], *q['w_entries']))
    for pn, p in dg.get('points', {}).items():
        print('  %-12s M_n^(1)/k1M_p^(1) %+.3f  M_n^(2)/k1M_p^(2) %+.3f | s1 %.4f s2 %.4f | cpl1 %.4f cpl2 %.4f | C1l/M_p^(2) %+.3f C1l/M_p^(1) %+.3f M_p1/M_p2 %+.3f | C1k/KC1l %.3f | lead old %s/%s new %s/%s | h %s | C1/M_n2 %+.3f C_P0/M_n2 %+.3f' % (
            pn, p['r1'], p['r2'], p['s1'], p['s2'], p['cpl1'], p['cpl2'], p['C1l_over_Mp2'], p['C1l_over_Mp1'], p['Mp1_over_Mp2'], p['C1k_over_KC1l'],
            NM[p['lead_old1']], NM[p['lead_old2']], NM[p['lead_new1']], NM[p['lead_new2']], p['h'], p['C1_over_Mn2'], p['CP0_over_Mn2']))
