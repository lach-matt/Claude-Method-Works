"""cover on given cells vs gres5 floats at the cells' nodes. usage: t4.py cells.npz gres.json seed lay i j nb kmax [mu] [K]"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
cells = np.load(sys.argv[1])['cells']; G = json.load(open(sys.argv[2])); seed = int(sys.argv[3]); lay = sys.argv[4]
i, j = int(sys.argv[5]), int(sys.argv[6]); nb = int(sys.argv[7]); kmax = int(sys.argv[8])
mu = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0; K = int(sys.argv[10]) if len(sys.argv) > 10 else 3
sel = [int(a) for a in os.environ.get('CELLS', ','.join(str(c) for c in range(len(cells)))).split(',')]
bg = CL.Background(seed)
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells[sel], PH.LAY[lay]['h'][i], PH.HV[j], mu, kmax, 0, K=K, method='cover', nb=nb)
el = time.time() - T0
print('time %.1f s for %d cells' % (el, len(sel)), tm, flush=True)
rows = []
for n, ic in enumerate(sel):
    g = G[ic]
    for k in range(kmax + 1):
        fm = g.get('%g|v5_Gmax' % mu); fw = g.get('%g|v5_Gw' % mu); f4m = g.get('%g|v4_Gmax' % mu); f4w = g.get('%g|v4_Gw' % mu)
        fm = fm[k] if fm and fm[k] > -1e300 else float('nan'); fw = fw[k] if fw and fw[k] > -1e300 else float('nan')
        f4m = f4m[k] if f4m else float('nan'); f4w = f4w[k] if f4w else float('nan')
        r = dict(cell=ic, k=k, Gmax=float(out[k]['Gmax'][n]), arg=int(out[k]['Garg'][n]), Gw=float(out[k]['Gw'][n]),
                 v5max=fm, v5w=fw, v4max=f4m, v4w=f4w)
        rows.append(r)
        print('cell %d k %d  cover Gmax %.5g (arg %d) Gw %.5g | v5 %.5g %.5g | v4 %.5g %.5g | ratio v5 %.3f %.3f  v4 %.3f %.3f' % (
            ic, k, r['Gmax'], r['arg'], r['Gw'], fm, fw, f4m, f4w, r['Gmax'] / fm, r['Gw'] / fw, r['Gmax'] / f4m, r['Gw'] / f4w), flush=True)
json.dump(dict(rows=rows, time=el, tm=tm, ncell=len(sel)), open(os.environ.get('T4OUT', 'out/t4.json'), 'w'), indent=1)
