#!/usr/bin/env python3
"""Validate H with T5 formed (not given), on the instrumented evaluator's per-row inputs.

S/wph/ev/levelM_wph.py is levelM_dz.py (md5 38c26247) with one added statement (rfd['wph'] = ..., after line 2593) that
reads out, for every recorded row, the inputs the evaluator's chain (levelM_dz.py 2566-2586) used: lSF, lSM, lsupW,
conv_s, cvr, Rrho, rMr, R0, rM0, eMc, lrs, les (natural logs where named l...), and s1, eta0, r, sp, cr, t1, t2.
It changes no computed value. This script
  (1) checks that the instrumented run's rows equal COMB27's _XSC rows field for field (fields 0-28 and rfd less 'wph');
  (2) builds WPH/1 cases with T5 'form': R_0 = R0, r_M0 = rM0, s_eta0 = exp(les)/4 (so s1/L_eta = s1/exp(les)),
      C_f = conv_s, C_rho_eps = cvr, c_epsM = eMc, R_rho = Rrho, r_Mrho = rMr, s_rho = exp(lrs)/4, S_F = exp(lSF),
      S_M = exp(lSM), W = exp(lsupW); every input FLOAT;
  (3) runs H and compares every record field it now forms independently (eta0 included), the rule row, the
      same-floor row and the pins, against the record and P-APPC2's printed pins.
Usage: validate_t5.py   (writes cases/<tag>_form_cr<c>.json and validate_t5_out.json)
"""
import json, math, os, sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h, conv, validate

W = os.path.dirname(os.path.abspath(__file__))
l10 = h.l10


def row_case_form(key, v, cr):
    q = conv.row_case(key, v, cr)
    w = v[29]['wph']
    assert (w['s1'], w['r'], w['sp'], w['t1'], w['t2']) == (v[13], v[8], v[11], v[6], v[7]) and abs(w['cr'] - cr) < 1e-15
    del q['eta0']
    q.update(T5='form', S_F=math.exp(w['lSF']), S_M=math.exp(w['lSM']), W=math.exp(w['lsupW']), C_f=w['conv_s'],
             C_rho_eps=w['cvr'], c_epsM=w['eMc'], R_rho=w['Rrho'], r_Mrho=w['rMr'], s_rho=math.exp(w['lrs']) / 4,
             R_0=w['R0'], r_M0=w['rM0'], s_eta0=math.exp(w['les']) / 4)
    q['record']['wph'] = w
    return q


def strip(v):
    return [x if not isinstance(x, (dict, list)) else None for x in v[:28]], v[28], {k: x for k, x in v[29].items() if k != 'wph'}


def main():
    res, lines, allok = {}, [], True
    for tag, recn, printed in validate.CASES:
        fx = os.path.join(W, 'rec', recn)
        fw = os.path.join(W, recn.replace('_XSC', '_WPH'))
        if not os.path.exists(fw):
            lines.append('%s: no instrumented record (%s)' % (tag, os.path.basename(fw)))
            allok = False
            continue
        DX = json.load(open(fx)); DX = DX[list(DX)[0]]
        DW = json.load(open(fw)); kw = list(DW)[0]; DW = DW[kw]
        # (1) identical rows
        same = sorted(DX['rule_th']) == sorted(DW['rule_th']) and all(strip(DX['rule_th'][k]) == strip(DW['rule_th'][k]) for k in DX['rule_th'])
        same_rule = all(strip(DX['rule'][k]) == strip(DW['rule'][k]) for k in DX['rule'])
        res[tag] = dict(rows_identical=same, rule_identical=same_rule)
        lines.append('%s: instrumented rows identical to _XSC record: rule_th %s, rule %s' % (tag, same, same_rule))
        allok = allok and same and same_rule
        for cr in (1.0, 0.1):
            rows = [row_case_form(k, v, cr) for k, v in DW['rule_th'].items() if abs(float(k.split('|')[0]) - cr) < 1e-12]
            raw = dict(schema='WPH/1', case=dict(tag=tag, u_star=kw, c_r=cr), default_label='FLOAT', T5='form',
                       allow_cr=(cr != 1.0), pick='rule',
                       source='instrumented evaluator S/wph/ev/levelM_wph.py, rows with c_r = %g (read; every input FLOAT)' % cr, rows=rows)
            fn = os.path.join(W, 'cases', '%s_form_cr%g.json' % (tag, cr))
            json.dump(raw, open(fn, 'w'), indent=1)
            case = h.load_case(json.load(open(fn)))
            case['rule_over'] = 'all'                     # the evaluator's rule (h.py's default is the admissible rows)
            out = h.run_case(case)
            worst, rng = {}, {}
            for row, c in zip(raw['rows'], out['rows']):
                f = row['record']['fields']; w = row['record']['wph']
                ev_terms = [0.5 * w['s1'], (w['r'] / 2) / (w['R0'] + w['rM0']), w['s1'] / math.exp(w['les'])]
                t = c['eta0_terms']
                cmp_ = {
                    'f4_eta0': (l10(c['eta0'].lo), f[4]),
                    'eta0_by': (min(range(3), key=lambda k: t[k].lo), min(range(3), key=lambda k: ev_terms[k])),
                    'f19_eMc_eta0': (l10(Fr(row['c_epsM']) * c['eta0_b'][0]), f[19]),
                    'f15_rt1': (l10(c['rt'][0].lo), f[15]), 'f16_rt2': (l10(c['rt'][1].lo), f[16]), 'f17_rt3': (l10(c['rt'][2].lo), f[17]),
                    'f20': (l10(Fr(1, 2) * c['eps_cl'].lo / Fr(row['C_f'])), f[20]),
                    'f12_cl_minus_s': (l10(c['eps_cl'].lo) - l10(c['eps_s'].lo), f[12]),
                    'f1_log10_f': (l10(c['f'].lo), f[1]), 'f2_log10_rho': (l10(c['rho'].lo), f[2]),
                    'f0_mm': (min(l10(c['f'].lo), l10(c['rho'].lo)), f[0]), 'f3_by': (c['by_rho'], f[3]),
                    'f14_eta': (float(c['eta'].lo), f[14]), 'f21_xa': (float(c['x_s1'].lo), f[21]),
                }
                for k, (a, b) in cmp_.items():
                    d_ = (0 if a == b else 1) if k in ('f3_by', 'eta0_by') else abs(a - b)
                    if k not in ('f3_by', 'eta0_by'):
                        lo_, hi_ = rng.get(k, (a - b, a - b))
                        rng[k] = (min(lo_, a - b), max(hi_, a - b))
                    if k not in worst or d_ > worst[k][0]:
                        worst[k] = (d_, row['id'], a, b)
            kr, ks = out['rule'], out['same_floor']
            rr, sr = raw['rows'][kr], raw['rows'][ks]
            recrule = DX['rule']['%g|-' % cr]
            pf = validate.fl2_tol(recrule[1] - 1)
            cand = [(v[2], k) for k, v in DX['rule_th'].items() if abs(float(k.split('|')[0]) - cr) < 1e-12 and validate.fl2_tol(v[1] - 1) == pf]
            best = None
            for rho_, k in cand:
                if best is None or rho_ > best[0]:
                    best = (rho_, k)
            rec_sf = DX['rule_th'][best[1]]
            cr_, cs_ = out['rows'][kr], out['rows'][ks]
            pins_rule = ('%.2f' % float(cr_['pin_rho']), '%.2f' % float(cr_['pin_f']))
            pins_sf = ('%.2f' % float(cs_['pin_rho']), '%.2f' % float(cs_['pin_f']))
            rec_pins_rule = ('%.2f' % validate.fl2_tol(recrule[2] - 1), '%.2f' % validate.fl2_tol(recrule[1] - 1))
            rec_pins_sf = ('%.2f' % validate.fl2_tol(rec_sf[2] - 1), '%.2f' % validate.fl2_tol(rec_sf[1] - 1))
            ok = (rr['record']['fields'][5] == recrule[5] and rec_sf[5] == sr['record']['fields'][5]
                  and pins_rule == rec_pins_rule and pins_sf == rec_pins_sf and worst['f3_by'][0] == 0 and worst['eta0_by'][0] == 0)
            if cr == 1.0:
                ok = ok and (pins_rule == printed or pins_sf == printed)
            allok = allok and ok
            res[tag]['cr%g' % cr] = dict(worst=worst, signed_range=rng, rule=rr['id'], same_floor=sr['id'], pins_rule=pins_rule, pins_sf=pins_sf,
                                         rec_pins_rule=rec_pins_rule, rec_pins_sf=rec_pins_sf,
                                         eta0_by_rule=min(range(3), key=lambda k: cr_['eta0_terms'][k].lo),
                                         A1_rule_bounds=cr_['A1_bound']['hold'], A1_rule_targets=cr_['A1_target']['hold'],
                                         A1_sf_targets=cs_['A1_target']['hold'], A1_rule_target_label=cr_['A1_target'].get('label'),
                                         A1_rule_target_closing=str(float(cr_['A1_target']['closing'].hi)) if 'closing' in cr_['A1_target'] else None,
                                         A1_rule_target_sstar_over_s1=float(cr_['A1_target']['s_star'].hi / case['rows'][kr]['q']['s1'].lo) if 's_star' in cr_['A1_target'] else None)
            lines.append('%s c_r=%g: rule %s (record th %s) pins %s rec %s | same-floor %s (record th %s) pins %s rec %s | printed %s | eta0 by term %d | %s'
                         % (tag, cr, rr['id'], recrule[5], pins_rule, rec_pins_rule, sr['id'], rec_sf[5], pins_sf, rec_pins_sf,
                            printed if cr == 1.0 else '-', res[tag]['cr%g' % cr]['eta0_by_rule'] + 1, 'OK' if ok else 'DIFF'))
            for k, (d_, rid, a, b) in sorted(worst.items()):
                lines.append('    %-16s max |H - record| %.3g  (row %s: H %r record %r)%s' % (k, d_, rid, a, b,
                             '  H - record in [%.3g, %.3g]' % rng[k] if k in rng else ''))
            lines.append('    A1 rule row at bounds %s; at targets %s (closing 4AB <= %s, s_*/s1 <= %.4g)'
                         % (cr_['A1_bound']['hold'], cr_['A1_target']['hold'], res[tag]['cr%g' % cr]['A1_rule_target_closing'],
                            res[tag]['cr%g' % cr]['A1_rule_target_sstar_over_s1'] or float('nan')))
    print('\n'.join(lines))
    json.dump(res, open(os.path.join(W, 'validate_t5_out.json'), 'w'), indent=1, default=str)
    print('ALL OK' if allok else 'DIFFERENCES OR MISSING (see above)')
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
