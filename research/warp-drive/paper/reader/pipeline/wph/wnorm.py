#!/usr/bin/env python3
"""What-if on COMB27's records (computed, every input FLOAT): how far the pins move if W is taken in another
normalisation than the evaluator's.

(a) W/qm_: the evaluator's lsupW is LSUP[xl] + ln qm_ (levelM_dz.py 2557), qm_ = YQ's max(q2, q3) (830-835) for the
    row's s_ (record field 26 = log10 qm_). WPF's interim report (notes/reports/WPF.md, md5 3aeb1e5c, lines 61, 134-135,
    552) leaves qm_ out of W; its revision (958e18bf, sec. 4.1a) withdraws that and keeps qm_ in W. This run divides W by qm_ and keeps S_F, S_M (which carry their own qm_, 2542) as they are.
(b) (1, D_A) only: W x 10^0.0499, WPF's measured excess of the text's W over the node maximum (WPF.md 62-66), applied
    in the evaluator's normalisation, to every row (WPF measured it at the rule row's leaf only).
(c) (1, D_A), the rule row th0.6875 alone (the leaf WPF measured, s1 = 1.16365e-4): W x 10^0.0499 (stub letters, text
    phi) and W x 10^0.6314 (WPF's W with PORT-B's proved letter-free parts, 11.928498 against the record's 11.297089,
    WPF.md md5 958e18bf, sec. 4.1a, line 616), both in the evaluator's normalisation, which WPF's report now uses.
Each variant is run on the record's seven rule_th rows (c_r = 1) at the row's own split, and again with every row swept
over the evaluator's fifteen splits (r, s_b, vartheta, x held at the row's; T5 given, so eta0 is the record's).
The per-theta optimum over s_b, vartheta2, r and x is not redone, so a pin here is the best of those rows, not the
evaluator's re-optimised pin. Writes wnorm_out.json; prints a table.
"""
import copy, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h, validate
W_ = os.path.dirname(os.path.abspath(__file__))
SPL = [0.999, 0.99, 0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001]   # chainH2.sh SPL (COMB27's)


def run(raw, over):
    case = h.load_case(raw)
    case['rule_over'] = over
    out = h.run_case(case)
    rep = []
    for key in ('rule', 'same_floor'):
        k = out[key]
        c = out['rows'][k]
        rep.append(dict(row=case['rows'][k]['id'], pin_rho='%.2f' % float(c['pin_rho']), pin_f='%.2f' % float(c['pin_f']),
                        by_eps=c['by_eps'], by_rho=c['by_rho'], admissible=out['admissible'][k]))
    return rep


def main():
    res = {}
    for tag, recn, printed in validate.CASES:
        base = json.load(open(os.path.join(W_, 'cases', '%s_cr1.json' % tag)))
        variants = [('evaluator W', 1.0)]
        qm = [10 ** r_['record']['fields'][26] for r_ in base['rows']]
        variants.append(('W/qm_', None))
        if tag == '1DA':
            variants.append(('W x 10^0.0499', 10 ** 0.0499))
        res[tag] = {}
        for name, fac in variants:
            for sweep in (False, True):
                raw = copy.deepcopy(base)
                for k, r_ in enumerate(raw['rows']):
                    f_ = (1 / qm[k]) if fac is None else fac
                    r_['W'] = r_['W'] * f_
                if sweep:
                    raw['sweep'] = {'sp': SPL}
                out = {over: run(raw, over) for over in ('all', 'admissible')}
                res[tag]['%s%s' % (name, ' (splits swept)' if sweep else '')] = out
                ru = out['all'][0]
                print('%-4s %-28s rule(all) %-22s pins (%s, %s) by %s/%d | same-floor %-22s (%s, %s) | rule(adm) %s (%s, %s)'
                      % (tag, name + (' sweep' if sweep else ''), ru['row'], ru['pin_rho'], ru['pin_f'], ru['by_eps'], ru['by_rho'],
                         out['all'][1]['row'], out['all'][1]['pin_rho'], out['all'][1]['pin_f'],
                         out['admissible'][0]['row'], out['admissible'][0]['pin_rho'], out['admissible'][0]['pin_f']))
        if tag == '1DA':
            for name, fac in (('rule row only, W x 10^0.0499', 10 ** 0.0499), ('rule row only, W x 10^0.6314', 10 ** 0.6314)):
                for sweep in (False, True):
                    raw = copy.deepcopy(base)
                    raw['rows'] = [r_ for r_ in raw['rows'] if r_['id'] == 'th0.6875']
                    raw['rows'][0]['W'] = raw['rows'][0]['W'] * fac
                    if sweep:
                        raw['sweep'] = {'sp': SPL}
                    out = {'all': run(raw, 'all')}
                    # the printed pins (P-APPC2 1239-1242) as provisional pins: are they still met, and by how much
                    raw['provisional'] = {'pin_rho_t': -20.47, 'pin_f': -20.62}
                    case = h.load_case(raw)
                    case['rule_over'] = 'all'
                    rp = h.report(case, h.run_case(case))
                    pv = rp['targets']['provisional']
                    out['printed_pins_met'] = pv
                    out['A1_at_targets'] = rp['targets']['hypotheses_at_targets']
                    res[tag]['%s%s' % (name, ' (splits swept)' if sweep else '')] = out
                    ru = out['all'][0]
                    print('%-4s %-36s row %-22s pins (%s, %s) by %s/%d admissible %s | printed pins met: rho_t %s (slack %+.4f) f %s (slack %+.4f) | A1 at targets all hold %s'
                          % (tag, name + (' sweep' if sweep else ''), ru['row'], ru['pin_rho'], ru['pin_f'], ru['by_eps'],
                             ru['by_rho'], ru['admissible'], pv['pin_rho_t']['met'], pv['pin_rho_t']['slack_decades'],
                             pv['pin_f']['met'], pv['pin_f']['slack_decades'], all(out['A1_at_targets'].values())))
        res[tag]['log10_qm'] = sorted(set(r_['record']['fields'][26] for r_ in base['rows']))
        res[tag]['field12_log10_epscl_over_epss'] = {r_['id']: r_['record']['fields'][12] for r_ in base['rows']}
        print('%-4s log10 qm_ %s; log10(eps_cl/eps_*) per row %s' % (tag, res[tag]['log10_qm'],
              ', '.join('%s %.3f' % kv for kv in res[tag]['field12_log10_epscl_over_epss'].items())))
    json.dump(res, open(os.path.join(W_, 'wnorm_out.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
