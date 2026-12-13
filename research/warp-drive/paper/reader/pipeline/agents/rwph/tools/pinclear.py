#!/usr/bin/env python3
"""R-WPH: clearance of every pin above its grid point, 100*log10(bound/10) - floor, in decades (Decimal, 60 digits),
over every row of each validation case (as validate.py runs them: rule over all rows). Usage: pinclear.py WPHDIR"""
import json, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 60
sys.path.insert(0, sys.argv[1])
import h
L10 = Decimal(10).ln()
def l10(fr):
    return (Decimal(fr.numerator).ln() - Decimal(fr.denominator).ln()) / L10
worst_all, worst_pick = None, None
for fn in sorted(os.listdir(os.path.join(sys.argv[1], 'cases'))):
    if 'form' in fn: continue
    raw = json.load(open(os.path.join(sys.argv[1], 'cases', fn)))
    raw['rule_over'] = 'all'; raw['allow_cr'] = True
    case = h.load_case(raw); out = h.run_case(case)
    for k, c in enumerate(out['rows']):
        for nm, b, pin in (('f', c['f'].lo, c['pin_f']), ('rho', c['rho'].lo, c['pin_rho'])):
            cl = l10(b / 10) - Decimal(pin.numerator) / Decimal(pin.denominator)
            assert cl >= 0, (fn, k, nm)
            t = (float(cl), fn, case['rows'][k]['id'], nm)
            worst_all = t if worst_all is None or t < worst_all else worst_all
            if k in (out['rule'], out['same_floor']):
                worst_pick = t if worst_pick is None or t < worst_pick else worst_pick
print('least clearance over every row:', worst_all)
print('least clearance over rule and same-floor rows:', worst_pick)
