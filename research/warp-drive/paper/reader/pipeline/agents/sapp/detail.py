"""S-APP (computed): per element and field quanta 10^-p, entries and degrees for V2 at a case's target."""
import sys, math
import model as M
from cases import CASES
case, lay = sys.argv[1], sys.argv[2]
f0, mu, umax, L3, run, pre = CASES[case]
rj = '%s%s_%s.json' % (pre, lay, '-1.1' if umax == -1.1 else '-2')
M.WMODE['mode'] = 'interior'; M.AMP.update({'R': 0.03, 'W': 0.2})
r = M.run(rj, mu, umax, 'meas', 'cons', True, targets=(f0,), L3=L3, runfile=run, verbose=True)
for f, d in r.items():
    for u, v, n, dg in d['per']:
        print('element u[%6.2f,%6.2f] v[%.2f,%.2f]: entries %8.0f digits %9.0f (x 1.23 overlap: %8.0f, %9.0f)' % (u[0], u[1], v[0], v[1], n, dg, n / 0.81, dg / 0.81))
