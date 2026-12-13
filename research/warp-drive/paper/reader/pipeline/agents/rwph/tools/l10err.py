#!/usr/bin/env python3
"""R-WPH: error of validate.py's float l10 (h.l10) against Decimal at 60 digits, over every row and every logged field.
Usage: l10err.py WPHDIR"""
import json, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 60
sys.path.insert(0, sys.argv[1])
import h
L10 = Decimal(10).ln()
def ref(fr): return (Decimal(fr.numerator).ln() - Decimal(fr.denominator).ln()) / L10
mx = (0, None); mx12 = (0, None)
for fn in sorted(os.listdir(os.path.join(sys.argv[1], 'cases'))):
    if 'form' in fn: continue
    raw = json.load(open(os.path.join(sys.argv[1], 'cases', fn))); raw['rule_over'] = 'all'; raw['allow_cr'] = True
    case = h.load_case(raw); out = h.run_case(case)
    for c in out['rows']:
        for nm, q in (('f', c['f'].lo), ('rho', c['rho'].lo), ('rt1', c['rt'][0].lo), ('rt2', c['rt'][1].lo), ('rt3', c['rt'][2].lo)):
            e = abs(float(Decimal(h.l10(q)) - ref(q))); mx = max(mx, (e, fn, nm))
        e12 = abs(float(Decimal(h.l10(c['eps_cl'].lo) - h.l10(c['eps_s'].lo)) - (ref(c['eps_cl'].lo) - ref(c['eps_s'].lo))))
        mx12 = max(mx12, (e12, fn))
print('largest error of h.l10 on f, rho, rt1-3:', mx)
print('largest error of the f12 difference:', mx12)
