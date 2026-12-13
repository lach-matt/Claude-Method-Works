#!/usr/bin/env python3
"""Format validate_out.json and validate_t5_out.json as the Markdown tables of WPH.md section 4 (no computation)."""
import json, os, sys

W = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(W, 'validate_out.json')))
T = json.load(open(os.path.join(W, 'validate_t5_out.json'))) if os.path.exists(os.path.join(W, 'validate_t5_out.json')) else {}
NAME = {'1DA': '(1, D_A)', '2Ds': '(2, D*)', '1Ds': '(1, D*)', '2DA': '(2, D_A)'}
FIELDS = [('f1_log10_f', 'f1 log₁₀ f'), ('f2_log10_rho', 'f2 log₁₀ ϱ'), ('f0_mm', 'f0 min'), ('f15_rt1', 'f15 rt1'),
          ('f12_cl_minus_s', 'f12 log₁₀(ε_cl/ε_*)'), ('f14_eta', 'f14 η'), ('f21_xa', 'f21 xa'),
          ('f16_rt2', 'f16 rt2 (round trip)'), ('f17_rt3', 'f17 rt3 (round trip)'), ('f20', 'f20 (round trip)'),
          ('f4_eta0', 'f4 η₀ (round trip)')]
FT5 = [('f4_eta0', 'f4 η₀ (formed)'), ('f19_eMc_eta0', 'f19 log₁₀ c_εMη₀'), ('f16_rt2', 'f16 rt2'), ('f17_rt3', 'f17 rt3'),
       ('f15_rt1', 'f15 rt1'), ('f20', 'f20'), ('f12_cl_minus_s', 'f12'), ('f1_log10_f', 'f1 log₁₀ f'),
       ('f2_log10_rho', 'f2 log₁₀ ϱ'), ('f0_mm', 'f0'), ('f14_eta', 'f14 η'), ('f21_xa', 'f21 xa')]


def e(x):
    return '0' if x == 0 else '%+.1e' % x


def rng(r):
    return '[%s, %s]' % (e(r[0]), e(r[1]))


def pins(p):
    return '%s / %s' % (p[0], p[1])


def main():
    out = []
    for cr in ('cr1', 'cr0.1'):
        out.append('\n#### Rows, pins and margins, c_r = %s\n' % ('1 (the text\'s form)' if cr == 'cr1' else '0.1 (the evaluator\'s hypothetical)'))
        out.append('| case | rule row, H / record | pins ϱ_t / f, H | record | printed | same-floor row, H / record | pins, H | record | margins (rule f, ϱ; same-floor f, ϱ) |')
        out.append('|---|---|---|---|---|---|---|---|---|')
        for tag, v in V.items():
            w = v[cr]
            out.append('| %s | %s / θ %s | %s | %s | %s | %s / θ %s | %s | %s | %s |' % (
                NAME[tag], w['rule_row'], w['rule_record_theta'], pins(w['pins_rule']), pins(w['rec_pins_rule']),
                pins(w['printed']) if w['printed'] else '–', w['same_floor_row'], w['same_floor_record_theta'],
                pins(w['pins_same_floor']), pins(w['rec_pins_same_floor']), ', '.join('%.4f' % m for m in w['pin_margins'])))
        out.append('\n| case | A1 at the rule row: bounds | targets | 4AB ≤ (bounds; targets) | 𝔰_*/𝔰₁ ≤ (bounds; targets) | ε̄ set by | ϱ term |')
        out.append('|---|---|---|---|---|---|---|')
        for tag, v in V.items():
            w = v[cr]
            hb = [k for k, x in w['A1_rule_bounds'].items() if not x]
            ht = [k for k, x in w['A1_rule_targets'].items() if not x]
            c4 = w.get('closing_4AB_hi_rule', {})
            ss = w.get('sstar_over_s1_hi_rule', {})
            out.append('| %s | %s | %s | %s | %s | %s | %s |' % (
                NAME[tag], 'all hold' if not hb else 'fails ' + ', '.join(hb), 'all hold' if not ht else 'fails ' + ', '.join(ht),
                '%.4f; %.4f' % (c4['bounds'], c4['targets']) if c4 else '–', '%.4f; %.4f' % (ss['bounds'], ss['targets']) if ss else '–',
                w.get('by_eps_rule', '–'), ('rt%d%s' % (w['by_rho_rule'] + 1, '' if w['by_rho_sure_rule'] else ' (not certain)')) if 'by_rho_rule' in w else '–'))
        out.append('\n| case | evaluator\'s rule | admissible rule, pins | rows failing the 𝔵 condition (excess of (5/8)𝔰₁K₃/(1 − 𝔰₁) over 𝔵^z) | after lowering 𝔰₁: rule, pins, same-floor; all admissible; largest Δlog₁₀ of f, ϱ |')
        out.append('|---|---|---|---|---|')
        for tag, v in V.items():
            w = v[cr]
            a = w['admissibility']
            bad = ['%s (%+.1e)' % (r, x) for r, ok, x in w['s1_x_all'] if not ok]
            dmax = max([max(abs(z['dlog10_f']), abs(z['dlog10_rho'])) for z in a['s1_repaired']] or [0])
            xok = all(z['x_ok'] for z in a['s1_repaired'])
            out.append('| %s | %s | %s, %s | %s | %s, %s, %s; %s; %.1e%s |' % (
                NAME[tag], w['rule_row'], a['rule_admissible'], pins(a['pins_rule_admissible']), ', '.join(bad) or 'none',
                a['rule_after_repair'], pins(a['pins_after_repair']), a['same_floor_after_repair'],
                'yes' if a['all_admissible_after_repair'] else 'no', dmax, '' if xok else ' (𝔵 condition still fails)'))
        out.append('\n#### Signed differences H − record, c_r = %s (decades for logarithms; over the seven rows of each case)\n' % cr[2:])
        out.append('| field | ' + ' | '.join(NAME[t] for t in V) + ' |')
        out.append('|---|' + '---|' * len(V))
        for k, lab in FIELDS:
            cells = []
            for tag, v in V.items():
                r = v[cr]['signed_range'].get(k)
                cells.append(rng(r) if r else ('binding term equal on every row' if k == 'f3_by' else '–'))
            out.append('| %s | %s |' % (lab, ' | '.join(cells)))
        out.append('| f3 binding term of ϱ | ' + ' | '.join('%d mismatches' % v[cr]['worst']['f3_by'][0] for v in V.values()) + ' |')
    if T:
        out.append('\n#### T5 formed (instrumented records)\n')
        out.append('| case | rows identical to the _XSC record | c_r | rule row, H / record | pins, H / record | same-floor, H / record | pins, H / record | η₀ term binding at the rule row | A1 at the rule row (bounds; targets) |')
        out.append('|---|---|---|---|---|---|---|---|---|')
        for tag, v in T.items():
            for cr in ('cr1', 'cr0.1'):
                if cr not in v:
                    continue
                w = v[cr]
                rec_rule = V[tag][cr]['rule_record_theta']
                hb = [k for k, x in w['A1_rule_bounds'].items() if not x]
                ht = [k for k, x in w['A1_rule_targets'].items() if not x]
                out.append('| %s | %s | %s | %s / θ %s | %s / %s | %s / θ %s | %s / %s | %s | %s; %s |' % (
                    NAME[tag], 'yes' if v['rows_identical'] and v['rule_identical'] else 'NO', cr[2:], w['rule'], rec_rule,
                    pins(w['pins_rule']), pins(w['rec_pins_rule']), w['same_floor'], V[tag][cr]['same_floor_record_theta'],
                    pins(w['pins_sf']), pins(w['rec_pins_sf']),
                    ['𝔰₁/2', '(r/2)/(R₀ + r_M0)', '𝔰₁/L_η'][w['eta0_by_rule']],
                    'all hold' if not hb else 'fails ' + ', '.join(hb), 'all hold' if not ht else 'fails ' + ', '.join(ht)))
        out.append('\n| field | ' + ' | '.join('%s c_r %s' % (NAME[t], cr[2:]) for t in T for cr in ('cr1', 'cr0.1') if cr in T[t]) + ' |')
        out.append('|---|' + '---|' * sum(1 for t in T for cr in ('cr1', 'cr0.1') if cr in T[t]))
        for k, lab in FT5:
            cells = []
            for t in T:
                for cr in ('cr1', 'cr0.1'):
                    if cr in T[t]:
                        r = T[t][cr].get('signed_range', {}).get(k)
                        cells.append(rng(r) if r else '%.1e (abs.)' % T[t][cr]['worst'][k][0])
            out.append('| %s | %s |' % (lab, ' | '.join(cells)))
        cells = []
        for t in T:
            for cr in ('cr1', 'cr0.1'):
                if cr in T[t]:
                    cells.append('%d, %d' % (T[t][cr]['worst']['f3_by'][0], T[t][cr]['worst']['eta0_by'][0]))
        out.append('| mismatches of the binding term of ϱ, of η₀ | %s |' % ' | '.join(cells))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
