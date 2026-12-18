"""the per-element interface (gphi_element with cells=) on one (t, sigma) cell of an element times all of x in [-1, 1]
(2/hx/2 cells, the poles x = -1 and x = 1 included), mu = 1, k <= 3: the x-profile of G^Phi and the batch cost.
usage: t13.py seed lay i j U v ht hs hx out.json"""
import sys, os, json, time, math, resource, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
import vcell as VC
seed = int(sys.argv[1]); lay = sys.argv[2]; i, j = int(sys.argv[3]), int(sys.argv[4])
U, v, ht, hs, hx = (float(a) for a in sys.argv[5:10]); outp = sys.argv[10]
bg = CL.Background(seed)
c = VC.make_cell(dict(lay=lay, i=i, j=j, U=U, v=v, hw=[ht, hs], x=[0, 0]))
nx = int(round(1 / hx))
xg = np.linspace(-1, 1, nx + 1)
cells = np.array([[c[0], c[1], [xg[a], xg[a + 1]]] for a in range(nx)])
r = PH.gphi_element(bg, lay, i, j, 1.0, 3, nb=4, batch=12, method='tm', log=sys.stdout, cells=cells)
ru = resource.getrusage(resource.RUSAGE_SELF)
print('CPU s %.1f, wall %.0f s, %d cells, maxrss %.0f MB' % (ru.ru_utime + ru.ru_stime, r['time'], len(cells), ru.ru_maxrss / 1024))
print('G^rho over these cells %.6g' % r['Grho'], ' per k Gmax', ['%.5g' % r[k]['Gmax'] for k in range(4)], 'Garg', [r[k]['Garg'] for k in range(4)])
for a in range(len(cells)):
    print('x [%6.3f, %6.3f]  ' % tuple(cells[a][2]) + '  '.join('k%d %9.4g' % (k, r['percell'][k][a, 0]) for k in range(4)))
json.dump(dict(cells=cells.tolist(), Grho=r['Grho'], percell={k: r['percell'][k].tolist() for k in range(4)}, time=r['time'],
               cpu=ru.ru_utime + ru.ru_stime, timing=r['timing']), open(outp, 'w'), indent=1, default=float)
