"""S-APP (computed): sensitivity of the best combination (V2) to slower asymptotic decay, ln rho -> 0.7 ln rho in all
three directions, at the case's target.  usage: slow.py case layout"""
import sys
import model as M
from cases import CASES
case, lay = sys.argv[1], sys.argv[2]
f0, mu, umax, L3, run, pre = CASES[case]
rj = '%s%s_%s.json' % (pre, lay, '-1.1' if umax == -1.1 else '-2')
M.WMODE['mode'] = 'interior'; M.AMP.update({'R': 0.03, 'W': 0.2})
r = M.run(rj, mu, umax, 'slow', 'cons', True, targets=(f0,), L3=L3, runfile=run)
OV = 1 / 0.81
for f, d in r.items():
    n, dg = d['entries'] * OV, d['digits'] * OV
    print('%s %s V2-slow f=%.1e entries %.0f digits %.0f pages %.0f (79x121x0.86) maxdeg %s' % (case, lay, f, n, dg, (dg + 1.5 * n) / (79 * 121 * 0.86), d['maxdeg']))
