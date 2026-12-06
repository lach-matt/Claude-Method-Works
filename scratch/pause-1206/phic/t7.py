"""method 'tm' (first-order models) on thin cells at the argmax node and on cell v1c0 (with x splits).
usage: t7.py which nb [nx]   which = thin | cell"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
which, nb = sys.argv[1], int(sys.argv[2]); nx = int(sys.argv[3]) if len(sys.argv) > 3 else 1
method = os.environ.get('METHOD', 'tm')
bg = CL.Background(1)
if which == 'thin':
    t, s = -0.18798625, 0.17333335; eps = 2.0 ** -24
    cells = np.array([[[t - eps, t + eps], [s - eps, s + eps], [x - eps, x + eps]] for x in (-0.25, -0.1875, -0.125)])
else:
    c = np.load('out/cells_v1.npz')['cells'][0]
    xg = np.linspace(c[2][0], c[2][1], nx + 1)
    cells = np.array([[c[0], c[1], [xg[d], xg[d + 1]]] for d in range(nx)])
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY['A']['h'][1], PH.HV[1], 1.0, 3, 0, K=3, method=method, nb=nb)
print('%s %s nb %d nx %d: %.1f s for %d cells' % (method, which, nb, nx, time.time() - T0, len(cells)), tm['sideA'], flush=True)
for k in range(4):
    print(k, 'Gmax', np.array2string(out[k]['Gmax'], precision=5), 'Gw', np.array2string(out[k]['Gw'], precision=5), 'arg', out[k]['Garg'])
