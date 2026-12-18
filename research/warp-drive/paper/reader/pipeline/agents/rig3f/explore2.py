import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, HERE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK
TK.set_order(3)
bg = CL.Background(2)
pts = [[-0.05, -0.0478, -0.0421875], [-0.04, -0.039, -0.0321875], [0.87, 0.8705, 0.8778125]]
c0 = time.process_time()
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, [(p, p) for p in pts[0]], [(p, p) for p in pts[1]], [(p, p) for p in pts[2]], 2)
up, lo = RH.rnorm(F, Xt, Ut, chunk=128)
print('27 points: %.3f s CPU' % (time.process_time() - c0))
print('max |c[1:]| of jets', max(float(np.abs(F[k].c.c[1:]).max()) for k in F), 'rad R jets max', float(F['R'].c.rad.max()))
print('up-lo', (up - lo).ravel()[:5], 'rel', ((up - lo) / up).max())
