"""G0q round-15 additions: python3 q15.py [TAG]  (default _r, the P-GRD15 optimum; C_P^0 = max(g1 C_S^h, C_S^f) in place of g1 C_S)
1. at the optimal mu, x = 0.05: which entry leads C_P^v (g1 C_S, C_1, k_rec^p), shares of face points, log10 sup ratios;
2. at the point holding sup k_rec^p: |T|^-1, lam_M^(-1/2), K_rec (the code's max of the two), the four terms of k_rec^p,
   and over the face points the share where |T|^-1 >= lam_M^(-1/2) and the log10 ratio of the two."""
import json, sys, math
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
tag = sys.argv[1] if len(sys.argv) > 1 else '_r'
for seed, us, name in CASES:
    fn = 'levelV_s%d_4_%s%s.json' % (seed, us, tag)
    try:
        J = json.load(open(fn))['%.2f' % float(us)]
    except FileNotFoundError:
        print(name, 'missing'); continue
    v = J['rule']['1|-']; mu = v[10]
    d = J['patt']['4']['%g' % mu]
    lf = d['lead_frac']
    print('%s (mm %.2f, mu %g): lead C_P0/C1/krec %.0f%%/%.0f%%/%.0f%% | log sup C_P/C_P0 %+.3f, krec/C_P0 %+.3f, C1/C_P0 %+.3f; krec/g1C_S^l %+.3f, C_P/g1C_S^l %+.3f' % (
        name, v[0], mu, 100 * lf[0], 100 * lf[1], 100 * lf[2], d['CP_over_2CS'], d['C1_over_2CS'] + d['krec_over_C1'], d['C1_over_2CS'], d['krec_over_gCSl'], d['CP_over_gCSl']))
    k = d.get('krec_sup')
    if k is None:
        print('   no sup-point diagnostic:', d.get('krec_sup_err')); continue
    tot = k['tC1'] + k['tz1'] + k['tz2'] + k['tRS']
    print('   at sup krec: |T|^-1 %.4g  lam_M^-1/2 %.4g  K_rec %.4g (%s)  k_sharp %.4g | K_rec^2 parts T %.4g rot %.4g' % (
        k['Tinv'], k['lamM_mh'], k['Krec'], 'T' if k['Tinv'] >= k['lamM_mh'] else 'rotations', k['KS'], k['Tinv'] ** 2, k['lamM_mh'] ** 2))
    print('   krec %.4g = C1-term %.1f%% + z1 %.1f%% + z2 %.1f%% + RS %.1f%% (sum %.4g) | C1^G/sqrt7 %.4g C1 %.4g C_P0 %.4g there; sup C_P0 %.4g, sup C1 %.4g' % (
        k['krec'], 100 * k['tC1'] / tot, 100 * k['tz1'] / tot, 100 * k['tz2'] / tot, 100 * k['tRS'] / tot, tot, k['C1k'], k['C1'], k['gCS'], k['gCS_sup'], k['C1_sup']))
    print('   over the points: |T|^-1 >= lam_M^-1/2 on %.0f%%; log10(|T|^-1 / lam_M^-1/2) median %+.2f, range %+.2f..%+.2f; K_rec median %.3g, max %.3g' % (
        100 * d['Krec_T_share'], d['Krec_T_over_rot_med'], d['Krec_T_over_rot_minmax'][0], d['Krec_T_over_rot_minmax'][1], d['Krec_med'], d['Krec_max']))
    # deduced bracket: a weighted family bound (|T|^-2 C_T^2 + lam_M^-1 sum_ab C_ab^2)^(1/2) against K_rec (sum_Z C_Z^2)^(1/2),
    # at the sup point: equal shares of the seven fields, and the floor (T carries none of the family norm)
    a_, b_ = k['Tinv'], k['lamM_mh']; K_ = max(a_, b_)
    req = math.sqrt((a_ ** 2 + 6 * b_ ** 2) / 7) / K_; rmin = min(a_, b_) / K_
    print('   weighted family bound / K_rec x family norm at the sup point: equal shares %.3f (%+.2f decades), floor %.3f (%+.2f); on k_rec^p (C1-term share %.1f%%): %+.2f, %+.2f' % (
        req, math.log10(req), rmin, math.log10(rmin), 100 * k['tC1'] / tot,
        math.log10((k['tC1'] * req + tot - k['tC1']) / tot), math.log10((k['tC1'] * rmin + tot - k['tC1']) / tot)))
