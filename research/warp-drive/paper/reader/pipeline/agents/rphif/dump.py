"""R-PHI-F: dump the full per-word, per-cell output of gphi_cells (adopted signature only: no deep / s2batch argument)
for three batches, to compare the adopted copy with PHI-F's code under the old settings bitwise.
usage: dump.py CODEDIR OUT.npz"""
import sys, os, numpy as np
sys.path.insert(0, os.path.abspath(sys.argv[1]))
import phic as PH
from phic import CL
out = {}
eps = 2.0 ** -24
# A: the selftest's three thin cells at FIX_NODE, mu = 1, k <= 3 (chart A), p as gres takes it
bg1 = CL.Background(1)
t, s_, xs = PH.FIX_NODE
pt = PH.p_tables_x(bg1, t, s_, xs, 3)
cells = np.array([[[t - eps, t + eps], [s_ - eps, s_ + eps], [x - eps, x + eps]] for x in xs])
r, _ = PH.gphi_cells(bg1, cells, PH.LAY['A']['h'][1], PH.HV[1], 1.0, 3, 0, K=3, ptab={k: v[:, None] for k, v in pt.items()},
                     method='tm', nb=4)
for k in r:
    for f in ('GJ', 'Gmax', 'Gw'):
        out['A_%d_%s' % (k, f)] = np.asarray(r[k][f])
print('A done', [float(r[k]['Gmax'].max()) for k in r], flush=True)
# B and C: seed 2, S2(0,1) (chart B), the two default tiles d00, d04 of PHI-F's site b2; B at mu = 1, C at the case mu 3e-6
bg2 = CL.Background(2)
c0 = (-0.4913167357444763, 0.4375, 0.5); h = (2 ** -5, 2 ** -4, 2 ** -4)
def tile(a, b, c):
    lo = [c0[0] + 2 * h[0] * a, c0[1] + 2 * h[1] * b, c0[2] + 2 * h[2] * c]
    return [[lo[d], lo[d] + 2 * h[d]] for d in range(3)]
cellsB = np.array([tile(0, 0, 0), tile(1, 0, 0)])
for lab, mu in (('B', 1.0), ('C', 3e-6)):
    r, _ = PH.gphi_cells(bg2, cellsB, PH.LAY['S2']['h'][0], PH.HV[1], mu, 3, 0, K=3, method='tm', nb=4)
    for k in r:
        for f in ('GJ', 'Gmax', 'Gw'):
            out['%s_%d_%s' % (lab, k, f)] = np.asarray(r[k][f])
    print(lab, 'done', [float(r[k]['Gmax'].max()) for k in r], [float(r[k]['Gw'].max()) for k in r], flush=True)
np.savez(sys.argv[2], **out)
