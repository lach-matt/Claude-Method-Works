"""S-APP (computed): the best layout per case with the compressions stacked (all with the phi allocation and
absolute-precision rounding): V1 = overlapping elements used on |t|, |sigma| <= 0.9 (interior derivative growth;
the overlap's volume overhead 1/0.9^2 = 1.23 applied to entries and digits); V2 = V1 + seed subtraction
(F = F_seed + (v - 1/2)^4 G, amplitudes of R and W x 0.03 and x 0.2, seedsub.py); V3 = V2 with the expected
(independent rounding) rule instead of the worst case.  usage: variants.py case layout"""
import sys, json
import model as M
from cases import CASES
case, lay = sys.argv[1], sys.argv[2]
f0, mu, umax, L3, run, pre = CASES[case]
rj = '%s%s_%s.json' % (pre, lay, '-1.1' if umax == -1.1 else '-2')
OV = 1 / 0.9 ** 2
out = {}
for tag, mode, amp, rule, targets in (('V1', 'interior', {}, 'cons', (f0, 1e-15, 1e-20, 1e-25, 1e-30)),
                                      ('V2', 'interior', {'R': 0.03, 'W': 0.2}, 'cons', (f0, 1e-15, 1e-20, 1e-25, 1e-30)),
                                      ('V3', 'interior', {'R': 0.03, 'W': 0.2}, 'rms', (f0,))):
    M.WMODE['mode'] = mode; M.AMP.clear(); M.AMP.update(amp)
    r = M.run(rj, mu, umax, 'meas', rule, True, targets=targets, L3=L3, runfile=run)
    for f, d in r.items():
        n, dg = d['entries'] * OV, d['digits'] * OV
        key = '%s %s %s f=%.1e' % (case, lay, tag, f)
        out[key] = dict(entries=n, digits=dg, maxdeg=d['maxdeg'])
        print('%-28s entries %9.0f digits %11.0f (%.1f/entry) maxdeg %s pages %6.0f (79x121x0.86) %6.0f (46x119x0.86)'
              % (key, n, dg, dg / n, d['maxdeg'], (dg + 1.5 * n) / (79 * 121 * 0.86), (dg + 1.5 * n) / (46 * 119 * 0.86)), flush=True)
json.dump(out, open('var_%s_%s.json' % (case, lay), 'w'), indent=1)
