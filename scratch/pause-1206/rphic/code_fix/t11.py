"""the shared-jets path: gphi_cells fed the letters' order-5 (and order-4) jets vs its own order-3 jets, cell v1c0, mu 1, k <= 3"""
import sys, os, time, resource, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL, C3, TK
bg = CL.Background(1)
c = np.load('out/cells_v1.npz')['cells'][0:1]
TK.set_order(3)
res = {}
for N in (3, 4, 5):
    t0 = time.time(); J = C3.cell_jets_tmk_shared(bg, c, N); tj = time.time() - t0
    t0 = time.time()
    out, tm = PH.gphi_cells(bg, c, PH.LAY['A']['h'][1], PH.HV[1], 1.0, 3, 0, K=3, method='tm', nb=4, jets=J)
    res[N] = out
    print('jets order %d: %.1f s; G^Phi from them %.1f s' % (N, tj, time.time() - t0),
          ['%.6g/%.6g' % (out[k]['Gmax'][0], out[k]['Gw'][0]) for k in range(4)], flush=True)
for N in (4, 5):
    d = max(float(np.max(np.abs(res[N][k]['GJ'] - res[3][k]['GJ']) / np.maximum(res[3][k]['GJ'], 1e-300))) for k in range(1, 4))
    print('order %d vs 3: largest relative difference over the words %.2e' % (N, d))
ru = resource.getrusage(resource.RUSAGE_SELF); print('CPU s %.1f' % (ru.ru_utime + ru.ru_stime))
