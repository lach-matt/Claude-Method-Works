"""cell-width loss: one cell split into nt x ns x nx subcells; max over subcells of the cover. usage: t6.py nt ns nx nb"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
nt, ns, nx, nb = (int(a) for a in sys.argv[1:5])
c = np.load('out/cells_v1.npz')['cells'][0]
tg = np.linspace(c[0][0], c[0][1], nt + 1); sg = np.linspace(c[1][0], c[1][1], ns + 1); xg = np.linspace(c[2][0], c[2][1], nx + 1)
cells = np.array([[[tg[a], tg[a + 1]], [sg[b], sg[b + 1]], [xg[d], xg[d + 1]]] for a in range(nt) for b in range(ns) for d in range(nx)])
bg = CL.Background(1)
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY['A']['h'][1], PH.HV[1], 1.0, 3, 0, K=3, method='cover', nb=nb)
el = time.time() - T0
print('split %d %d %d nb %d: %.1f s for %d cells' % (nt, ns, nx, nb, el, len(cells)), tm['sideA'])
for k in range(4):
    print(k, 'Gmax %.5g  Gw %.5g   per subcell Gmax %s' % (out[k]['Gmax'].max(), out[k]['Gw'].max(), np.array2string(out[k]['Gmax'], precision=4)))
