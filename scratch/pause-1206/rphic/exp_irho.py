"""R-PHI-C, F3: phic (code_fix) on the t12 cells of A(1,0) and the builder's A(0,0) cell, thin / iso5 / iso4, mu 1, k <= 3,
nb 4, with rho^-1 formed as the code does (recip of R^4) or as sqrt72 (R^-1)^4 (env PHIC_IRHO=rinv4).
usage: [PHIC_IRHO=rinv4] exp_irho.py out.json"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code_fix'))
import phic as PH
from phic import CL
bg = CL.Background(1)
g24 = 2.0 ** -24
sets = {'A10': ('A', 1, 0, (-0.20346307754516602, -1.0, -0.25), (-1, 1, 1)),
        'A00': ('A', 0, 0, (-0.91692, -0.5625, 0.5), (1, 1, 1))}
out = {}
for nm, (lay, i, j, c0, dr) in sets.items():
    hw = {'thin': g24, 'iso5': 2.0 ** -5, 'iso4': 2.0 ** -4}
    cells = np.array([[sorted([c0[d], c0[d] + dr[d] * 2 * h]) for d in range(3)] for h in hw.values()])
    T0 = time.time()
    r, tm = PH.gphi_cells(bg, cells, PH.LAY[lay]['h'][i], PH.HV[j], 1.0, 3, 0, K=3, method='tm', nb=4)
    out[nm] = {w: [float(r[k]['Gmax'][a]) for k in range(4)] for a, w in enumerate(hw)}
    print(nm, os.environ.get('PHIC_IRHO', 'code'), '%.0f s' % (time.time() - T0),
          '; '.join('%s %s' % (w, ' '.join('%.4g' % g for g in out[nm][w])) for w in hw),
          '| ratio to thin iso5', ['%.3g' % (out[nm]['iso5'][k] / out[nm]['thin'][k]) for k in range(4)],
          'iso4', ['%.3g' % (out[nm]['iso4'][k] / out[nm]['thin'][k]) for k in range(4)], flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
