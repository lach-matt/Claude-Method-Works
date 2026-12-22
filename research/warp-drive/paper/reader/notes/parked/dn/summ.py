import json, sys
for fn in sys.argv[1:]:
    r = json.load(open(fn))
    print('==', fn, 'R_S %.4f Om2_S %.5f R_max %.3f Om2_min %.4f beta_max %.4f eps_s %.4g nu(u,v,th) %.3g %.3g %.3g Gs %.3g Gsp %.3g' % (
        r['R_S'], r['Omega2_S'], r['R_max_B'], r['Omega2_min_B'], r['beta_max'], r['eps_s'], r['nu_u'], r['nu_v'], r['nu_theta'], r['Gam_s'], r['Gam_s_prime']))
    for f in ('out', 'in'):
        x = r[f]
        print('  %s T %.3f M1 %.3g b_min %.4f b_inf %.4f Jinv %.4f L_axis %.4f rows34 %.4f N_check %s' % (f, x['T'], x['M1'], x['b_min'], x['b_inf'], x['Jhat_inv'], x['L_axis_lam1'], x['L_rows34_lam1'], x['N_check']))
        for k in ('at_lam1', 'at_lam_best'):
            print('   ', k, ' '.join('%s=%.3g' % (a, b) for a, b in x[k].items()))
    for k in ('lam1_const', 'lam_best_const', 'lam1_int', 'lam_best_int'):
        print('  ', k, ' '.join('%s=%.3g' % (a, b) for a, b in r[k].items()))
