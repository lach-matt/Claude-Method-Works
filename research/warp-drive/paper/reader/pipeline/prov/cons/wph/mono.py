"""WP-PROV, H: is every target H prints still valid when each constant is replaced by the end H takes (upper for 'up',
lower for 'low')?  Two questions, answered on R-WPH's own case files with R-WPH's own h.py (f9c4165b, imported, not
copied, nothing written):
  (1) monotone: is each printed target no larger than the target H would print at smaller (truer) constants?
  (2) admissible: is a target formed at the ends still admissible (A1 at the targets holds) at the smaller constants?
For each row, each 'up' constant is scaled down by a factor (the 'true' value; the case value plays the upper end) and
the chain and A1 are rerun.  Also measured: the fix that makes rho monotone without lower ends (eta0 in rho's first
term replaced by its constant-free cap s1 * eta0_s1).
usage: mono.py CASE.json [CASE.json ...]"""
import sys, json, copy
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwph/code_fix/wph')
import h as H

UP = [n for n, v in H.QUANT.items() if v[0] == 'up']


def scaled(row, name, fac):
    r = copy.deepcopy(row)
    x = r['q'][name]
    r['q'][name] = H.I(x.lo * fac, x.hi * fac, x.lab)
    return r


def l10(q):
    import math
    return math.log10(q.numerator) - math.log10(q.denominator)


def admissible_at(row_true, pol, c):
    """A1 at the printed targets c (formed at the ends) with the row's (truer) constants"""
    a = H.aggregate(row_true, pol, c['f_t'], c['rho_t'], c['eta0_b'][0], c['delta_b'])
    h_ = a['hold']
    return len(h_) == 7 and all(h_.values())


def main():
    out = []
    for fn in sys.argv[1:]:
        case = H.load_case(json.load(open(fn)))
        pol = case['policy']
        for row in case['rows']:
            if row['T5'] != 'form':
                continue
            base = H._row_result(row, pol, case['allow_cr'])
            for name in UP:
                for fac in (Fr(1, 2), Fr(1, 10)):
                    rt = scaled(row, name, fac)                 # the 'true' constants: the case value is their upper end
                    try:
                        tr = H._row_result(rt, pol, case['allow_cr'])
                    except ValueError:
                        continue
                    for tk in ('f_t', 'rho_t'):
                        if base[tk] > tr[tk]:                   # printed (at the end) larger than at the truer value
                            out.append(dict(case=fn.split('/')[-1], row=row['id'], const=name, factor=str(fac), target=tk,
                                            at_end=float(base[tk]), at_true=float(tr[tk]), dec=l10(base[tk] / tr[tk]),
                                            pin_end=str(base['pin_rho' if tk == 'rho_t' else 'pin_f']),
                                            pin_true=str(tr['pin_rho' if tk == 'rho_t' else 'pin_f']),
                                            by_rho_end=base['by_rho'], by_rho_true=tr['by_rho'],
                                            eta0_end=float(base['eta0_b'][0]), eta0_true=float(tr['eta0_b'][0]),
                                            admissible_at_end=H.admissible(base), admissible_at_true=admissible_at(rt, pol, base)))
                    if base['eta0_b'][0] > tr['eta0_b'][0]:
                        out.append(dict(case=fn.split('/')[-1], row=row['id'], const=name, factor=str(fac), target='eta0_b',
                                        at_end=float(base['eta0_b'][0]), at_true=float(tr['eta0_b'][0])))
    for o in out:
        print(json.dumps(o))
    print('violations of monotonicity: %d (%s)' % (len(out), sorted({(o['const'], o['target']) for o in out})))
    print('admissible at the end but not at the truer constants: %d' % sum(1 for o in out if o.get('admissible_at_end') and not o.get('admissible_at_true')))
    # the fix: rho's first term with eta0 at its cap s1 * eta0_s1 (>= every eta0 H can form)
    for fn in sys.argv[1:2]:
        case = H.load_case(json.load(open(fn))); pol = case['policy']
        for row in case['rows'][:7]:
            c = H._row_result(row, pol, case['allow_cr']); q = row['q']
            E = Fr(c['eps_bar_b'][0])
            cap = q['s1'].hi * pol['eta0_s1']
            rt1_fix = (1 - q['sp'].lo) * E / (q['c_r'].hi * q['C_rho_eps'].hi + q['c_epsM'].hi * cap)
            rho_fix = min(rt1_fix, c['rt'][1].lo, c['rt'][2].lo)
            print(json.dumps(dict(row=row['id'], by_rho=c['by_rho'], rho_b=float(c['rho_b'][0]), rho_fix=float(rho_fix),
                                  cost_dec=l10(Fr(c['rho_b'][0]) / rho_fix), pin_rho=str(c['pin_rho']),
                                  pin_rho_fix=str(Fr(H.floor_100log10(H.round_down_dec(rho_fix) / pol['divisor']), 100)))))


if __name__ == '__main__':
    main()
