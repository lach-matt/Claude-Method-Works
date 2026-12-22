"""PHI-F: stage-1 cost and bound of the deep words, Taylor models (deep=None) against Ball (deep=n0), one cell.
usage: bench1.py kmax n0 [seed]"""
import sys, os, time, json, resource, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL, C3, TK, BJet
kmax = int(sys.argv[1]); n0 = int(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2
bg = CL.Background(seed)
cell = {2: [[0.9375, 1.0], [-1.0, -0.9375], [-0.25, -0.1875]], 1: [[0.9375, 1.0], [0.14241666, 0.20491666], [-0.25, -0.1875]]}[seed]
cells = np.array([cell])
TK.set_order(3)
F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, kmax)
Sd = PH.Side(F, Ut, Xt, kmax, 'A')
def cpu():
    r = resource.getrusage(resource.RUSAGE_SELF); return r.ru_utime + r.ru_stime
res = {}
for dp in (n0, None):
    c0 = cpu(); t0 = time.time(); tm = {}
    S1 = PH.stage1(Sd, kmax, tm, lin=True, deep=dp)
    res[dp] = S1
    print('deep', dp, 'stage1 cpu %.1f s wall %.1f s' % (cpu() - c0, time.time() - t0), {k: round(v, 1) for k, v in tm.items()}, flush=True)
a, b = res[n0], res[None]
for k in range(kmax + 1):
    ba = np.abs(a['Lmid'][k]) + a['Lrad'][k] + np.abs(a['Llin'][k]).sum(axis=0)
    bb = np.abs(b['Lmid'][k]) + b['Lrad'][k] + np.abs(b['Llin'][k]).sum(axis=0)
    nz = bb > 1e-300
    r = ba[nz] / bb[nz]
    # does the Ball contain the TM model's range?  |mid_a - mid_b| + spread_b <= rad_a
    sp = b['Lrad'][k] + np.abs(b['Llin'][k]).sum(axis=0)
    cont = np.abs(a['Lmid'][k] - b['Lmid'][k]) + sp <= a['Lrad'][k] + np.abs(a['Llin'][k]).sum(axis=0) + 1e-12 * bb
    print('k %d: bound ratio Ball/TM: min %.4g median %.4g max %.4g; TM range inside Ball %.4f; max bound TM %.4g Ball %.4g'
          % (k, r.min(), np.median(r), r.max(), cont.mean(), bb.max(), ba.max()), flush=True)
print('maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
