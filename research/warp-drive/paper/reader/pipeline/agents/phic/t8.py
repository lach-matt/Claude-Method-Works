"""k = 4 at the case mu on cell v1c0 (one cell), method tm. usage: t8.py nb mu"""
import sys, os, json, time, resource, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
nb = int(sys.argv[1]); mu = float(sys.argv[2])
bg = CL.Background(1)
c = np.load('out/cells_v1.npz')['cells'][0:1]
T0 = time.time()
out, tm = PH.gphi_cells(bg, c, PH.LAY['A']['h'][1], PH.HV[1], mu, 4, 0, K=3, method='tm', nb=nb)
print('tm k4 mu %g nb %d: %.1f s' % (mu, nb, time.time() - T0), tm['sideA'], 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, flush=True)
for k in range(5):
    print(k, 'Gmax %.5g Gw %.5g arg %d' % (out[k]['Gmax'][0], out[k]['Gw'][0], out[k]['Garg'][0]))
