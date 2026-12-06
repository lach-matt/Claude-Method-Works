"""k = 4 at the case mu, a batch of 4 cells (v1c0 split in NCELL along x), method tm nb 4: batch timing per cell, memory, and
the split cells' maximum against the one-cell result (t8b_4.log) and gres v4 at v1c0's 27 nodes (gres_v1.json)."""
import sys, os, json, time, resource, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
mu = 1e-5
bg = CL.Background(1)
c = np.load('out/cells_v1.npz')['cells'][0]
NCELL = int(sys.argv[1]) if len(sys.argv) > 1 else 2
xs = np.linspace(c[2][0], c[2][1], NCELL + 1)
cells = np.array([[c[0], c[1], [xs[a], xs[a + 1]]] for a in range(NCELL)])
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY['A']['h'][1], PH.HV[1], mu, 4, 0, K=3, method='tm', nb=4)
el = time.time() - T0
ru = resource.getrusage(resource.RUSAGE_SELF)
print('CPU s %.1f' % (ru.ru_utime + ru.ru_stime))
print('tm k4 mu %g nb 4, %d cells: %.1f s' % (mu, len(cells), el), tm, 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, flush=True)
G = json.load(open('out/gres_v1.json'))[0]
res = dict(time=el, tm=tm, maxrss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, cells=cells.tolist(), k={})
for k in range(5):
    v4m = G['1e-05|v4_Gmax'][k]; v4w = G['1e-05|v4_Gw'][k]
    gm = out[k]['Gmax']; gw = out[k]['Gw']
    res['k'][k] = dict(Gmax=gm.tolist(), Gw=gw.tolist(), v4max=v4m, v4w=v4w)
    print(k, 'per cell Gmax', np.round(gm, 4), 'Gw', np.round(gw, 4), '| max %.5g %.5g | gres v4 %.5g %.5g | ratio %.3f %.3f' % (
        gm.max(), gw.max(), v4m, v4w, gm.max() / v4m, gw.max() / v4w), flush=True)
json.dump(res, open('out/t9.json', 'w'), indent=1)
