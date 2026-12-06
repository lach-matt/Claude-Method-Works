import json, math, sys
o = json.load(open(sys.argv[1])); key = sys.argv[2] if len(sys.argv) > 2 else 'tau|50'
E, Ep, B = o['E'], o['Erepro'], o['B'][key]
print('case', o['dump'].split('/')[-1][:40], key, 'sig_check', o['sig_check'], 'rates_nonneg', o['rates_nonneg'], 'cells', B['cells'], 'n_circ', B['n_circ'],
      't_rw %.0f t_rM %.0f t_S %.0f' % (B['t_rw'], B['t_rM'], B['t_S']))
lg = math.log10
rows = [('Rrho', 'Rrho', '𝔯_w, coefficient of ϱ'), ('R0', 'R0', '𝔯_w, coefficient of η₀'), ('rMr', 'rMr', '𝔯_M, coefficient of ϱ'),
        ('rM0', 'rM0', '𝔯_M, coefficient of η₀'), ('eMc', 'eMc', 'ε_M/(ϱη₀)'), ('conv_s', 'conv_s', '𝒮[s_N[2R̂ic]], weight 1 (evaluator)'),
        ('conv_s', 'conv_s_w', '𝒮[s_N[2R̂ic]], e^(−φ) (text)'), ('conv_r', 'conv_r', '𝒮[ϱ part], weight 1'), ('conv_r', 'conv_r_w', '𝒮[ϱ part], e^(−φ) (text)')]
print('| leaf | E (log10) | E′−E | B(K)−E |')
for e, b, nm in rows:
    print('| %s | %.4f | %+.4f | %+.4f |' % (nm, lg(E[e]), lg(Ep[e]) - lg(E[e]), lg(B[b]) - lg(E[e])))
rho, eta0, r = o['rho'], o['eta0'], o['r']
print('rw at record: text (sup of the sum) %.6g, split %.6g, log10 ratio %+.4f' % (B['rw_text_at_record'], B['rw_split_at_record'], lg(B['rw_text_at_record'] / B['rw_split_at_record'])))
print('evaluator split at record: %.6g  -> B split / E split %+.4f' % (rho * E['Rrho'] + eta0 * E['R0'], lg(B['rw_split_at_record'] / (rho * E['Rrho'] + eta0 * E['R0']))))
print('r budget: r/2 = %.3g; rho side B %.4g (E %.4g); eta side B %.4g (E %.4g)' % (r / 2, B['r_rho_side'], rho * (E['Rrho'] + E['rMr']), B['r_eta_side'], eta0 * (E['R0'] + E['rM0'])))
print('epsM at record: B %.4g E %.4g' % (B['epsM'], rho * eta0 * E['eMc']))
