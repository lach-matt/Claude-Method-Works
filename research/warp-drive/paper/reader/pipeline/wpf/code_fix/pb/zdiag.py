"""RIG-S3: what sets frak z's upper bound on a grid of cells (T, K12, K34 exact norms against the triangle bound of K13-K24)"""
import sys, numpy as np, cells as CL, tmk as TK, face as FC, tier2 as T2
SEED, DOM = int(sys.argv[1]), sys.argv[2]
TK.set_order(3); bg = CL.Background(SEED); dom = FC.Domain(DOM)
t0, t1 = dom.t_range(); bx = FC.grid_boxes(t0, t1, 32, 16, 8); may, _ = dom.flags(bx); bx = bx[may]
B = T2.cell_bounds(bg, bx)
r = B['zfr'][0] / B['zfr3'][0]; lo = B['zfr'][1] / B['zfr'][0]
q = lambda a: ' '.join('%.3f' % v for v in np.quantile(a, [0, 0.1, 0.5, 0.9, 1]))
print('cells %d; zfr upper / (T,K12,K34 part) quantiles %s; zfr lower/upper %s; zfr upper %s' % (len(bx), q(r), q(lo), q(B['zfr'][0])))
