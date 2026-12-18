#!/usr/bin/env python3
"""WP-DN1: from b6.py's output for one case, thm:tl5-xt (c)'s hypotheses and (9.1), the bounds of lem:tl5-xt-gauge (c),
eta_H of LEMMAS D6 (fixed, k-norm), and the obligation u+ < -1 (R-S-DATA m4). All arithmetic in arb; the inputs are
grid maxima (computed), so every result is labelled computed (grid) unless stated.

(9.1) [eq:tl5-xt-condition-general]:  2 eps0 + 4.996 (v* - 1/2) e^{K1bar (v* - 1/2)} eps1 < kappa_m = 1/100,  v* = 7/2.
Usage: assemble.py --b6 FILE.json --ustar -2 [--cover] --out FILE.json
"""
import argparse, json, hashlib, sys
from flint import arb, ctx

ctx.prec = 128


def A(s):
    return arb(s.split('+/-')[0].strip('[ ]')) if isinstance(s, str) else arb(s)


def upper(s):
    """upper end of an arb printed as '[m +/- r]' or a plain number"""
    if isinstance(s, (list, tuple)):
        s = s[0]
    if '+/-' in s:
        m, r = s.strip('[]').split('+/-')
        return arb(m.strip()) + arb(r.strip())
    return arb(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--b6', required=True)
    ap.add_argument('--ustar', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    d = json.load(open(a.b6))
    mx = d['max']
    eps0, eps1, K1 = upper(mx['eps0']), upper(mx['eps1']), upper(mx['K1f'])
    K1d = upper(mx['K1d'])
    Y1c, dinv, xic = upper(mx['e2WUps']), upper(mx['dinv']), upper(mx['xi_prime'])
    Xi1p = upper(mx['Xi1p']) if 'Xi1p' in mx else None
    Tdir = upper(mx['T_lhs_direct']) if 'T_lhs_direct' in mx else None
    # cover estimate: the largest relative step between the maxima at adjacent x-nodes (estimated, not proved)
    px = sorted(d['per_x'], key=lambda r: r['x'])
    cover = {}
    for k in ('eps0', 'eps1', 'K1f'):
        vals = [upper(r[k]) for r in px]
        rel = arb(0)
        for i in range(len(vals) - 1):
            hi_, lo_ = max(vals[i], vals[i + 1]), min(vals[i], vals[i + 1])
            if lo_ > 0:
                rel = max(rel, (hi_ - lo_) / hi_)
        cover[k] = rel
    kap = arb(1) / 100
    vs = arb(7) / 2 - arb(1) / 2
    f = lambda r: 1 - 1 / (r * r)
    rs, re = arb('10.2475603901'), arb('11.7350863591')
    ep2, em2 = f(re) / (2 * f(arb(10))), f(rs) / (2 * f(arb(10)))
    c10 = (1 - arb(1) / 100) / 2

    def margin(e0, e1, k1):
        lhs = 2 * e0 + arb('4.996') * vs * (k1 * vs).exp() * e1
        return lhs, kap - lhs
    lhs, mar = margin(eps0, eps1, K1)
    covf = lambda k: 1 + 2 * cover[k]
    lhs_c, mar_c = margin(eps0 * covf('eps0'), eps1 * covf('eps1'), K1 * covf('K1f'))
    Y1b = arb(3) / 2 * (1 + 2 * eps0) * (arb(5).sqrt() + 2 * eps0) * ep2 * eps1
    xi1 = Y1b * vs * (K1 * vs).exp()
    # xi1 by its definition in thm:tl5-wg-data with the computed Y1 and K1bar
    xi1d = Y1c * vs * (K1 * vs).exp()
    # e^{-2W} Om-hat <= (1 - eps0)^{-1/2} / e-  (lem:tl5-xt-gauge (c): (1 - eps0) Om-hat^2 <= e^{2W})
    fac = arb(2).sqrt() / ((1 - eps0).sqrt() * em2.sqrt())
    T_c = 2 * eps0 + fac * xi1            # the left side of (T) on N1 as in the proof of thm:tl5-xt (c)
    T_d = dinv + fac * xi1d               # the same with |g_N^-1 - ghat^-1| and xi1 computed
    minOm = upper(d['minOm']) if 'minOm' in d else None
    # eta_H (LEMMAS D6 fixed, R-S-DATA M3): 2 eps0/c(-10) + sqrt2 e^{-2W} Om-hat xi1 (k-norm)
    eH = 2 * eps0 / c10 + fac * xi1
    eH_c = 2 * eps0 / c10 + fac * xi1d
    ustar = arb(a.ustar)
    out = {
        'input': {'b6': a.b6, 'b6_md5': hashlib.md5(open(a.b6, 'rb').read()).hexdigest(), 'meta': d['meta']},
        'eps0': eps0.str(6, radius=False), 'eps1': eps1.str(6, radius=False), 'K1bar': K1.str(8, radius=False),
        'K1_definition_check': K1d.str(8, radius=False),
        'hyp_eps0_le_quarter': bool(eps0 < arb(1) / 4), 'hyp_K1_le_0.11': bool(K1 < arb('0.11')),
        '(9.1)_lhs': lhs.str(6, radius=False), '(9.1)_margin': mar.str(6, radius=False),
        '(9.1)_holds': bool(mar > 0), '(9.1)_ratio_kappa_over_lhs': (kap / lhs).str(4, radius=False),
        'simplified_2eps0+20.9eps1': (2 * eps0 + arb('20.9') * eps1).str(6, radius=False),
        'cover_rel_steps': {k: v.str(3, radius=False) for k, v in cover.items()},
        '(9.1)_lhs_with_cover_estimate': lhs_c.str(6, radius=False), '(9.1)_holds_with_cover': bool(mar_c > 0),
        'Y1_computed': Y1c.str(6, radius=False), 'Y1_bound_lem_gauge_c': Y1b.str(6, radius=False),
        'Y1_computed_le_bound': bool(Y1c < Y1b),
        'xi1_bound': xi1.str(6, radius=False), 'xi_prime_computed_max': xic.str(6, radius=False),
        'xi_computed_le_bound': bool(xic < xi1),
        'dinv_computed_max': dinv.str(6, radius=False), 'dinv_le_2eps0': bool(dinv <= 2 * eps0),
        'T_lhs_direct_computed': Tdir.str(6, radius=False) if Tdir is not None else None,
        'xi1_definition_with_computed_Y1': xi1d.str(6, radius=False),
        'T_lhs_thm_c_route': T_c.str(6, radius=False), 'T_lhs_computed_xi1': T_d.str(6, radius=False),
        'X_condition_xi1_lt_sqrt2_minOm': bool(xi1 < arb(2).sqrt() * em2.sqrt() / (1 + eps0).sqrt()),
        'minOm_computed': minOm.str(10, radius=False) if minOm is not None else None,
        'eta_H_bound_(c)_route': eH.str(6, radius=False), 'eta_H_with_computed_Y1': eH_c.str(6, radius=False),
        'Xi1_proxy_|Dhat_e3(g-ghat)|': Xi1p.str(6, radius=False) if Xi1p is not None else None,
        'u+_obligation': 'u+ in (u*, -1) = (%s, -1): nonempty, PROVED (u* < -1)' % a.ustar if ustar < -1
                         else 'FAILS: u* >= -1',
        'constants': {'e+^2': ep2.str(10), 'e-^2': em2.str(10), 'c(-10)': c10.str(6)},
    }
    json.dump(out, open(a.out, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
