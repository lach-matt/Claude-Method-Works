"""G^rho on one element domain through gphi_element (the per-element interface), mu = 1, k <= 3.
usage: t10.py seed lay i j nt ns nxh [batch]"""
import sys, os, json, time, resource, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
seed = int(sys.argv[1]); lay = sys.argv[2]; i, j = int(sys.argv[3]), int(sys.argv[4]); grid = tuple(int(a) for a in sys.argv[5:8])
batch = int(sys.argv[8]) if len(sys.argv) > 8 else 12
bg = CL.Background(seed)
r = PH.gphi_element(bg, lay, i, j, 1.0, 3, grid=grid, nb=4, batch=batch, method='tm', log=sys.stdout)

out = dict(seed=seed, lay=lay, el=[i, j], grid=grid, Grho=r['Grho'], time=r['time'],
           k={k: dict(Gmax=r[k]['Gmax'], Garg=r[k]['Garg'], Gw=r[k]['Gw']) for k in range(4)},
           percell={k: r['percell'][k].tolist() for k in range(4)}, cells=r['cells'].tolist(),
           timing=r['timing'], maxrss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
fn = 'out/el_s%d_%s%d%d_%d_%d_%d.json' % (seed, lay, i, j, *grid)
json.dump(out, open(fn, 'w'), indent=1, default=float)
ru = resource.getrusage(resource.RUSAGE_SELF); print('CPU s %.1f' % (ru.ru_utime + ru.ru_stime))
print('G^rho %.6g  (log10 2G^rho %.4f)  time %.0f s, %d cells, maxrss %.0f MB' % (r['Grho'], np.log10(2 * r['Grho']), r['time'], len(r['cells']), out['maxrss']))
for k in range(4):
    print(k, 'Gmax %.5g arg %d Gw %.5g' % (r[k]['Gmax'], r[k]['Garg'], r[k]['Gw']))
