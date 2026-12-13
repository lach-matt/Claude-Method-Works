#!/usr/bin/env python3
"""Validate H against COMB27's XSC records, case by case: every row's fields, the rule row, the same-floor row and
P-APPC2's printed pins (1239-1242, 1249-1250). Prints a table and writes validate_out.json. Usage: validate.py"""
import json, math, os, sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h, conv

W = os.path.dirname(os.path.abspath(__file__))
CASES = [  # tag, record, P-APPC2 printed pins (rho_t, f) (read: P-APPC2 1240-1242, 1249-1250)
    ('1DA', 'levelV_s1_4_-2.0_vq_dDK_XSC.json', ('-20.47', '-20.62')),
    ('2Ds', 'levelV_s2_4_-1.1_vq_dDK_XSC.json', ('-24.66', '-24.70')),
    ('1Ds', 'levelV_s1_4_-1.1_vq_dDK_XSC.json', ('-27.53', '-27.70')),
    ('2DA', 'levelV_s2_4_-2.0_vq_dDK_XSC.json', ('-19.41', '-19.53')),
]
LN = math.log(10)


def fl2_tol(v):                                        # R-PREFLIGHT's fl2 (rpflt/myfront.py, read): floor(100 v + 1e-9)/100
    return math.floor(100 * v + 1e-9) / 100


from decimal import Decimal, getcontext    # R-WPH code_fix: the comparison's own logarithm to 60 digits, rounded once
getcontext().prec = 60
_L10 = Decimal(10).ln()


def l10d(x):
    x = Fr(x)
    return (Decimal(x.numerator).ln() - Decimal(x.denominator).ln()) / _L10


def l10(x):
    return float(l10d(x))


def ulps(a, b):
    return abs(a - b) / math.ulp(b) if b != 0 else abs(a - b)


def compare_row(case_row, c):
    f = case_row['record']['fields']
    out = {}
    # (independent) fields recomputed by H from other fields
    out['f14_eta'] = (float(c['eta'].lo), f[14])
    out['f12_cl_minus_s'] = (float(l10d(c['eps_cl'].lo) - l10d(c['eps_s'].lo)), f[12])
    out['f1_log10_f'] = (l10(c['f'].lo), f[1])
    out['f15_rt1'] = (l10(c['rt'][0].lo), f[15])
    out['f2_log10_rho'] = (l10(c['rho'].lo), f[2])
    out['f0_mm'] = (min(l10(c['f'].lo), l10(c['rho'].lo)), f[0])
    out['f3_by'] = (c['by_rho'], f[3])
    out['f21_xa'] = (float(c['x_s1'].lo), f[21])
    # (circular) fields whose reconstruction fed H: reproduced to show the round trip
    out['f16_rt2'] = (l10(c['rt'][1].lo), f[16])
    out['f17_rt3'] = (l10(c['rt'][2].lo), f[17])
    out['f20'] = (l10(Fr(1, 2) * c['eps_cl'].lo / Fr(case_row['q']['C_f'].lo)), f[20])
    out['f4_eta0'] = (l10(c['eta0_b'][0]), f[4])
    return out


def main():
    res = {}
    allok = True
    lines = []
    for tag, recn, printed in CASES:
        rec = os.path.join(W, 'rec', recn)
        fns = []
        for cr in (1.0, 0.1):
            fn = os.path.join(W, 'cases', '%s_cr%g.json' % (tag, cr))
            fns.append(fn)
        if not all(os.path.exists(x) for x in fns):
            conv.main(rec, os.path.join(W, 'cases'), tag)
        D = json.load(open(rec))
        D = D[list(D)[0]]
        res[tag] = {}
        for fn, cr in zip(fns, (1.0, 0.1)):
            raw = json.load(open(fn))
            case = h.load_case(raw)
            case['rule_over'] = 'all'                     # the evaluator's rule: over every row (h.py's default is admissible)
            out = h.run_case(case)
            # F1: the rows whose s1 fails (5/8) s1 K3/(1 - s1) <= x_z exactly, with s1 lowered to h.s1_choice(..., 12)
            # (the largest s1 that satisfies it; C_rho_eps, proportional to s1, kept at the larger s1's value)
            rep_ = []
            rows_rep = []
            for k, row in enumerate(case['rows']):
                if out['rows'][k]['chk_s1_x'][0]:
                    rows_rep.append(row)
                    continue
                q = dict(row['q'])
                xz, K3 = q['x_z'].lo, q['K3'].hi
                # h.s1_choice: the largest 12-digit s1 under the caps and 8 x_z/(8 x_z + 5 K3), checked exactly
                s1n = min(q['s1'].lo, h.s1_choice(xz, K3, q['s_flat'].lo, q['cK'].lo, q['s_theta'].lo, 12))
                q['s1'] = h.I(s1n, s1n, 'CHOICE')
                row2 = dict(row, q=q)
                rows_rep.append(row2)
                c2 = h.chain(row2, case['policy'])
                c1 = out['rows'][k]
                rep_.append(dict(row=row['id'], ds1_rel=float((q['s1'].lo - row['q']['s1'].lo) / row['q']['s1'].lo),
                                 dlog10_f=l10(c2['f'].lo) - l10(c1['f'].lo), dlog10_rho=l10(c2['rho'].lo) - l10(c1['rho'].lo),
                                 pins_same=(c2['pin_f'], c2['pin_rho']) == (c1['pin_f'], c1['pin_rho']), x_ok=c2['chk_s1_x'][0]))
            out_rep = h.run_case(dict(case, rows=rows_rep))
            worst = {}
            rng = {}                                       # signed range of H - record per field, over the rows
            for k_, (row, c) in enumerate(zip(raw['rows'], out['rows'])):
                cmpd = compare_row(dict(record=row['record'], q=case['rows'][k_]['q']), c)
                for k, (a, b) in cmpd.items():
                    if k == 'f3_by':
                        d_ = 0 if a == b else 1
                    else:
                        d_ = abs(a - b)
                        lo_, hi_ = rng.get(k, (a - b, a - b))
                        rng[k] = (min(lo_, a - b), max(hi_, a - b))
                    if k not in worst or d_ > worst[k][0]:
                        worst[k] = (d_, row['id'], a, b)
            kr, ks = out['rule'], out['same_floor']
            rr, sr = raw['rows'][kr], raw['rows'][ks]
            recrule = D['rule']['%g|-' % cr]
            rule_same = rr['record']['fields'] == [x if not isinstance(x, (dict, list)) else None for x in recrule[:28]]
            cr_ = out['rows'][kr]
            cs_ = out['rows'][ks]
            pins_rule = ('%.2f' % float(cr_['pin_rho']), '%.2f' % float(cr_['pin_f']))
            pins_sf = ('%.2f' % float(cs_['pin_rho']), '%.2f' % float(cs_['pin_f']))
            # the record's own pins, by R-PREFLIGHT's fl2 on the record's floats
            rec_pins_rule = ('%.2f' % fl2_tol(recrule[2] - 1), '%.2f' % fl2_tol(recrule[1] - 1))
            # the evaluator's same-floor row over the same rows, on the record's floats
            pf = fl2_tol(recrule[1] - 1)
            cand = [(v[2], k) for k, v in D['rule_th'].items() if abs(float(k.split('|')[0]) - cr) < 1e-12
                    and fl2_tol(v[1] - 1) == pf]
            best = None
            for rho_, k in cand:
                if best is None or rho_ > best[0]:
                    best = (rho_, k)
            rec_sf = D['rule_th'][best[1]]
            rec_pins_sf = ('%.2f' % fl2_tol(rec_sf[2] - 1), '%.2f' % fl2_tol(rec_sf[1] - 1))
            # margins of every pin from its grid (decades), exact from H's lower bounds and float from the record
            mg = []
            for c in (cr_, cs_):
                for key in ('f_t', 'rho_t'):
                    mg.append(l10(c[key]) - float(c['pin_f' if key == 'f_t' else 'pin_rho']))
            # P-APPC2 1354-1365 (read): the data of the printed row, the gap rho - f of the bounds, and for (2, D*) the
            # comparison of the theta 0.8125 row with the optimum theta 0.875 (0.034 looser in rho_t, 0.0016 stricter in f)
            pr = sr if (cr == 1.0 and pins_sf == printed and pins_rule != printed) else rr
            pc = cs_ if pr is sr else cr_
            fl = pr['record']['fields']
            pdata = dict(row=pr['id'], theta=fl[5], vartheta1=fl[6], vartheta2=fl[7], s_b=fl[9], split=fl[11], x_z=fl[22], r=fl[8],
                         mu=fl[10], gap_rho_minus_f=l10(pc['rho_b'][0]) - l10(pc['f_b'][0]))
            if tag == '2Ds' and cr == 1.0:
                ids = [r_['id'] for r_ in raw['rows']]
                a_, b_ = out['rows'][ids.index('th0.8125')], out['rows'][ids.index('th0.875')]
                pdata['th8125_minus_th875_rho'] = l10(a_['rho_b'][0]) - l10(b_['rho_b'][0])
                pdata['th875_minus_th8125_f'] = l10(b_['f_b'][0]) - l10(a_['f_b'][0])
            ids_ = [r_['id'] for r_ in raw['rows']]
            adm = dict(rule_admissible=ids_[out['rule_admissible']] if out['rule_admissible'] is not None else None,
                       inadmissible=[ids_[k] for k, a in enumerate(out['admissible']) if not a],
                       s1_repaired=rep_, rule_after_repair=ids_[out_rep['rule']], all_admissible_after_repair=all(out_rep['admissible']),
                       pins_after_repair=('%.2f' % float(out_rep['rows'][out_rep['rule']]['pin_rho']), '%.2f' % float(out_rep['rows'][out_rep['rule']]['pin_f'])),
                       same_floor_after_repair=ids_[out_rep['same_floor']])
            if out['rule_admissible'] is not None:
                ksa = h.same_floor(out['rows'], out['rule_admissible'], out['admissible'])
                ca_ = out['rows'][out['rule_admissible']]
                adm['pins_rule_admissible'] = ('%.2f' % float(ca_['pin_rho']), '%.2f' % float(ca_['pin_f']))
                adm['same_floor_admissible'] = ids_[ksa]
            lines.append('    admissible: %s' % adm)
            res[tag]['cr%g' % cr] = dict(
                admissibility=adm, printed_row_data=pdata, signed_range={k: (lo_, hi_) for k, (lo_, hi_) in rng.items()},
                worst=worst, rule_row=rr['id'], rule_record_theta=recrule[5], rule_matches_record=rule_same,
                same_floor_row=sr['id'], same_floor_record_theta=rec_sf[5], pins_rule=pins_rule, rec_pins_rule=rec_pins_rule,
                pins_same_floor=pins_sf, rec_pins_same_floor=rec_pins_sf, printed=printed if cr == 1.0 else None,
                pin_margins=mg,
                A1_rule_targets=cr_['A1_target']['hold'], A1_rule_bounds=cr_['A1_bound']['hold'],
                A1_sf_targets=cs_['A1_target']['hold'],
                closing_4AB_hi_rule=dict(bounds=float(cr_['A1_bound']['closing'].hi), targets=float(cr_['A1_target']['closing'].hi)),
                sstar_over_s1_hi_rule=dict(bounds=float(cr_['A1_bound']['s_star'].hi / case['rows'][kr]['q']['s1'].lo),
                                           targets=float(cr_['A1_target']['s_star'].hi / case['rows'][kr]['q']['s1'].lo)),
                by_eps_rule=cr_['by_eps'], by_rho_rule=cr_['by_rho'], by_rho_sure_rule=cr_['by_rho_sure'],
                s1_checks_rule=(cr_['chk_s1_cap'][0], cr_['chk_s1_x'][0]), s1_checks_sf=(cs_['chk_s1_cap'][0], cs_['chk_s1_x'][0]),
                s1_x_all=[(raw['rows'][k]['id'], out['rows'][k]['chk_s1_x'][0], float(out['rows'][k]['x_s1'].hi - case['rows'][k]['q']['x_z'].lo))
                          for k in range(len(raw['rows']))])
            ok = (rr['record']['fields'][5] == recrule[5] and pins_rule == rec_pins_rule and pins_sf == rec_pins_sf
                  and rec_sf[5] == sr['record']['fields'][5])
            if cr == 1.0:
                ok = ok and (pins_rule == printed or pins_sf == printed)
            allok = allok and ok
            lines.append('%s c_r=%g: rule %s (record th %s) pins %s rec %s | same-floor %s (record th %s) pins %s rec %s | printed %s | %s'
                         % (tag, cr, rr['id'], recrule[5], pins_rule, rec_pins_rule, sr['id'], rec_sf[5], pins_sf, rec_pins_sf,
                            printed if cr == 1.0 else '-', 'OK' if ok else 'DIFF'))
            for k, (d_, rid, a, b) in sorted(worst.items()):
                sr_ = rng.get(k)
                lines.append('    %-16s max |H - record| %.3g  (row %s: H %.17g record %.17g)%s'
                             % (k, d_, rid, a, b, '  H - record in [%.3g, %.3g]' % sr_ if sr_ else ''))
            lines.append('    printed-row data %s' % pdata)
    print('\n'.join(lines))
    json.dump(res, open(os.path.join(W, 'validate_out.json'), 'w'), indent=1, default=str)
    print('ALL OK' if allok else 'DIFFERENCES (see above)')
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
