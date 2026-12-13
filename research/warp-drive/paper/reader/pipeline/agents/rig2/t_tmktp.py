"""throughput of order-K Taylor models of |R^| on a tensor-product block of n^3 cells (mid-domain); usage: t_tmktp.py K n e"""
import sys, time, numpy as np
sys.path.insert(0, '../g0')
import cells as CL, rhat as RH, tmk as TK
Kk, n, e = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); TK.set_order(Kk)
bg = CL.Background(1)
hw = 2.0 ** -e
I = lambda c0: [(float(CL.snap(c0) + (2 * i) * hw), float(CL.snap(c0) + (2 * i + 2) * hw)) for i in range(n)]
t0 = time.time()
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, I(-0.6), I(-0.3), I(0.2), 2)
t1 = time.time()
up, lw = RH.rnorm(F, Xt, Ut, chunk=512)
t2 = time.time()
print('K=%d TP %d cells hw 2^-%d: jets %.2fs, rnorm %.2fs, %.2f ms/cell; (up-lo)/up med %.3g max %.3g; max up %.4g' % (Kk, n ** 3, e, t1 - t0, t2 - t1, 1e3 * (t2 - t0) / n ** 3, np.median((up - lw) / up), np.max((up - lw) / up), up.max()))
