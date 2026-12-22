import time, numpy as np
import cells as CL, tmk as TK, tier2 as T2, tier2g as TG
TK.set_order(3)
bg = CL.Background(1)
tg = CL.snap(np.array([-0.97, -0.1, 0.71])); sg = CL.snap(np.array([-0.99, 0.2, 0.999])); xg = CL.snap(np.array([-0.999, -0.5, 0.1, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
t0=time.time(); A = T2.cell_bounds(bg, boxes); t1=time.time(); B = TG.cell_bounds_all(bg, boxes); t2=time.time()
print('times', t1-t0, t2-t1)
print('zfr tri', A['zfr'][0][:8]); print('zfr g  ', B['zfr'][0][:8]); print('zfr lo ', B['zfr'][1][:8]); print('zfr lo A', A['zfr'][1][:8])
print('zfrK', B['zfrK'][0][:8], 'zfrK_lo', B['zfrK_lo'][0][:8]); print('ok', B['lamM0_ok'][0].mean(), B['lamM0_ok'][1].mean())
print('DZmax A', A['DZmax'][0][:8]); print('DZmax G', B['DZmax'][0][:8])
print('sumK2', B['sumK2'][0][:4], B['sumK2'][1][:4])
