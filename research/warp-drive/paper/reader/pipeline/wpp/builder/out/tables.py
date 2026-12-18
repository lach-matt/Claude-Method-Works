"""WPP: markdown tables for the report's section 4.3 from the validation JSONs (reads only)."""
import json, sys

CASES = [('(1, D_A)', 'val_s1_-2.0.json'), ('(2, D_A)', 'val_s2_-2.0.json'),
         ('(1, D*)', 'val_s1_-1.1.json'), ('(2, D*)', 'val_s2_-1.1.json')]
D = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpp/out/'
V = []
for nm, f in CASES:
    try:
        V.append((nm, json.load(open(D + f))))
    except FileNotFoundError:
        pass
e = lambda x: '%.2e' % x
print('| case | points | R22 | R22Q | G1X | 𝔤₁ (text) | 𝔵^ψ = x·R22 | 𝔵^ψ at choice | 𝔵^ψ_q = x·R22Q |')
print('|---|---|---|---|---|---|---|---|---|')
for nm, d in V:
    s, r = d['scalars'], d['R22_rec']
    x = r['x_psi_eval'] / s['R22']
    print('| %s | %d | %.6f | %.5f | %.4g | %.6g | %.3e | %.3e | %.4f |' % (nm, d['shape'][0], s['R22'], s['R22Q'], s['G1X'], s['g1_text'],
          r['x_psi_eval'], r['x_psi_at_choice'], x * s['R22Q']))
print()
print('| case | quantities | contained | agree | worst signed rel. diff. (quantity: min, max) | largest rel. width | suprema inside | `KD = KDn_` | 𝔞_o recheck |')
print('|---|---|---|---|---|---|---|---|---|')
for nm, d in V:
    s = d['summary_E']; w = s['worst']
    print('| %s | %d | %d | %s | %s: %+.2e, %+.2e | %s | %s | %s | %g |' % (nm, s['quantities'], s['contained_all'], 'all' if s['all_agree'] else s['not_agreeing'],
          w[0], w[1], w[2], e(s['max_width']), s['sup_all_in'], d['KD_is_KDn'], d['ao_check']))
print()
keys = [k[2:] for k in V[0][1]['mode_T']]
print('Mode T: largest signed rel. difference (evaluator above = +) / supremum in decades')
print('| quantity | ' + ' | '.join(nm for nm, _ in V) + ' |')
print('|---|' + '---|' * len(V))
for k in keys:
    row = []
    for nm, d in V:
        v = d['mode_T']['T:' + k]
        big = max(abs(v['rel_min']), abs(v['rel_max']))
        sd = v['sup_dec']
        row.append(('%+.3f %%' % (100 * v['rel_max']) if big > 1e-12 else '0 (<1e-12)') + ' / ' + ('%+.5f' % sd if abs(sd) > 1e-12 else '0'))
    print('| %s | ' % k + ' | '.join(row) + ' |')
print()
keys = [k[2:] for k in V[0][1]['mode_R']]
print('Mode R: signed rel. difference range / supremum in decades')
print('| quantity | ' + ' | '.join(nm for nm, _ in V) + ' |')
print('|---|' + '---|' * len(V))
for k in keys:
    row = []
    for nm, d in V:
        v = d['mode_R'].get('R:' + k)
        if v is None:
            row.append('—'); continue
        sd = v['sup_dec']
        row.append('[%+.2e, %+.2e] / %s' % (v['rel_min'], v['rel_max'], '%+.5f' % sd if abs(sd) > 1e-12 else '0'))
    print('| %s | ' % k + ' | '.join(row) + ' |')
print()
print('| case | fx bound (dec) | sP0 (E) | sPp (E) | Pp (E) | P (E) | P1 cpu (E) s | products cpu (E) s |')
print('|---|---|---|---|---|---|---|---|')
for nm, d in V:
    p = d['P3_sup']
    f = lambda t: '(%.4g, %s, %.4g)' % (t[0], '0' if t[1] < 1e-200 else '%.5g' % t[1], t[2])
    print('| %s | %.5f | %s | %s | %s | %s | %.2f | %.3f |' % (nm, d['fx_bound_dec'], f(p['sP0']['E']), f(p['sPp']['E']), f(p['Pp']['E']), f(p['P']['E']),
          d['cpu']['E']['P1'], d['cpu']['E']['products']))
print()
print('T vs E on P3:')
for nm, d in V:
    p = d['P3_sup']
    print(nm, {k: [round(a / b, 6) if b > 1e-200 else None for a, b in zip(p[k]['T'], p[k]['E'])] for k in p})
