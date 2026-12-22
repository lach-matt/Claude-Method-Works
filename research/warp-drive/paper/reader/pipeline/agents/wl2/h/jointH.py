#!/usr/bin/env python3
"""W-L2: the joint run. WPH's H (R-WPH's fix: h.py f9c4165b, conv.py da36e584, copied unchanged) at (1, D_A) or (2, D_A)
on one record row (c_r = 1), with the row's W replaced by a proved W (log10, the evaluator's normalisation, the one
lsupW is in), as wnorm.py's variant (c) runs it: the row alone, at its own split and again with the evaluator's fifteen
splits swept (SPL, chainH2.sh), the printed pins as provisional pins, A1 at the targets. Every input but W is the
record's (FLOAT), read by conv.row_case. With W = null the record's own W is used (the check that H reproduces the row).

Element (2,1)'s margin (PREFLIGHT 525-534, read): log10 rho_21 - log10 B3, rho_21 = 10^pin_rho_t / (2 G^rho_21) with
P-RES2's factor 2 max_J G^rho_21 = 10^2.187 (the same at (1, D_A) and (2, D_A), PREFLIGHT 233, 560) and the expected
B3 = 1.2e-24 (estimated there): margin = pin_rho_t - 2.187 - log10(1.2e-24) = pin_rho_t + 21.734. R-PHI-C's allowance
subtracts up to 0.27 more.

usage: jointH.py SPEC.json OUT.json
SPEC: list of {"name", "record" (path), "row" (rule_th key), "W" (log10 W or null), "pins" ([rho_t, f] provisional or
null), "elements" (bool, default true: report the (2,1) margin), "table" (default "rule_th"; "rule_thx" for the
keys "c_r|-|theta|c_r|x" levelM_wl2.py keeps under WL2_XROWS)}"""
import copy, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import h, conv

SPL = [0.999, 0.99, 0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001]   # chainH2.sh SPL (COMB27's)
G21, B3 = 2.187, 1.2e-24
LN = math.log(10)


def margin(pin):
    return pin - G21 - math.log10(B3)


def lg(iv):
    return math.log10(float(iv.lo)) if iv.lo > 0 else float('-inf')


def one(spec):
    d = json.load(open(spec['record']))
    k0 = list(d)[0]
    v = d[k0][spec.get('table', 'rule_th')][spec['row']]     # 'rule_thx' (W-L2's WL2_XROWS: the best row per x) for a row at another x
    assert abs(float(spec['row'].split('|')[0]) - 1.0) < 1e-12, 'c_r = 1 rows only'
    row = conv.row_case(spec['row'], v, 1.0)
    rec_lW = math.log10(row['W'])
    if spec.get('W') is not None:
        row['W'] = 10 ** float(spec['W'])
    base = dict(schema='WPH/1', case=dict(tag=spec['name'], u_star=k0, c_r=1.0), default_label='FLOAT', T5='given',
                allow_cr=False, pick='rule', source='%s %s' % (os.path.basename(spec['record']), spec['row']), rows=[row])
    res = dict(name=spec['name'], record=spec['record'], row=spec['row'], record_log10W=rec_lW,
               log10W=math.log10(row['W']), delta_W=math.log10(row['W']) - rec_lW,
               record_f=v[1], record_rho=v[2], record_pin_rho_t=math.floor(100 * (v[2] - 1) + 1e-9) / 100,
               record_field12=v[12], theta=v[5], x=v[22], s1=v[13], sp=v[11])
    for sweep in (False, True):
        raw = copy.deepcopy(base)
        if sweep:
            raw['sweep'] = {'sp': SPL}
        if spec.get('pins'):
            raw['provisional'] = {'pin_rho_t': spec['pins'][0], 'pin_f': spec['pins'][1]}
        case = h.load_case(raw)
        case['rule_over'] = 'all'
        out = h.run_case(case)
        # WPH's F1 (validate.py 82-96): a row whose s1 fails (5/8) s1 K3/(1 - s1) <= x_z exactly gets s1 lowered to
        # h.s1_choice(..., 12), C_rho_eps kept at the larger s1's value
        f1 = []
        for k, row_ in enumerate(case['rows']):
            if out['rows'][k]['chk_s1_x'][0]:
                continue
            q = dict(row_['q'])
            s1n = min(q['s1'].lo, h.s1_choice(q['x_z'].lo, q['K3'].hi, q['s_flat'].lo, q['cK'].lo, q['s_theta'].lo, 12))
            f1.append(float((s1n - q['s1'].lo) / q['s1'].lo))
            q['s1'] = h.I(s1n, s1n, 'CHOICE')
            case['rows'][k] = dict(row_, q=q)
        if f1:
            out = h.run_case(case)
        rp = h.report(case, out)
        c = out['rows'][out['rule']]
        t = rp['targets']
        r_ = dict(picked=rp['picked_row'], pin_rho_t=float(t['pin_rho_t']), pin_f=float(t['pin_f']),
                  f=lg(c['f']), rho=lg(c['rho']), by_eps=c['by_eps'], by_rho=c['by_rho'],
                  log10_epscl_over_epss=lg(c['eps_cl']) - lg(c['eps_s']),
                  admissible=bool(out['admissible'][out['rule']]), A1_at_targets=t['hypotheses_at_targets'],
                  label=t['label'], label_numbers=t['label_numbers'],
                  F1_rows=len(f1), F1_ds1_rel_max=(min(f1) if f1 else 0.0))
        if spec.get('pins'):
            pv = t['provisional']
            r_['provisional'] = {k_: dict(met=bool(x_['met']), slack=x_['slack_decades']) for k_, x_ in pv.items()}
        if spec.get('elements', True):
            r_['margin21'] = margin(r_['pin_rho_t'])
            r_['margin21_allow'] = margin(r_['pin_rho_t']) - 0.27
        res['swept' if sweep else 'own_split'] = r_
    return res


def main(sp, op):
    S = json.load(open(sp))
    out = []
    for s in S:
        r = one(s)
        out.append(r)
        for k in ('own_split', 'swept'):
            x = r[k]
            print('%-34s %-9s W %.6f (record %.6f, %+.4f) | %s: pins (%.2f, %.2f) f %.4f rho %.4f by %s/%d eps_cl/eps_* %+.4f adm %s F1 %d'
                  ' | (2,1) margin %.3f, after 0.27 %.3f%s' % (
                      r['name'], k, r['log10W'], r['record_log10W'], r['delta_W'], x['picked'], x['pin_rho_t'], x['pin_f'],
                      x['f'], x['rho'], x['by_eps'], x['by_rho'], x["log10_epscl_over_epss"], x["admissible"], x["F1_rows"],
                      x.get('margin21', float('nan')), x.get('margin21_allow', float('nan')),
                      (' | provisional %s' % {k_: ('met' if v_['met'] else 'missed', round(v_['slack'], 4)) for k_, v_ in x['provisional'].items()})
                      if 'provisional' in x else ''), flush=True)
        print('%-34s record: f %.5f rho %.5f pin_rho_t %.2f field12 %+.4f' % (r['name'], r['record_f'], r['record_rho'],
                                                                             r['record_pin_rho_t'], r['record_field12']), flush=True)
    json.dump(out, open(op, 'w'), indent=1, default=str)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
