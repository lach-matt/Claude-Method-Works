"""RIG-FAST: cProfile of bnbfull's level 0 (cells.cell_jets_tmk_tp + rnew.rnorm_bounds) on the 8 x 16 x 16 grid of D_A."""
import sys, os, time, cProfile, pstats, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cells as CL, rnew as RN, tmk as TK
TK.set_order(3); bg = CL.Background(1)
NT, NS, NX = (int(a) for a in sys.argv[1:4]) if len(sys.argv) > 3 else (8, 16, 16)
def ivals(lo, hi, n):
    p = CL.snap(np.linspace(lo, hi, n + 1)); p[0], p[-1] = lo, hi
    return [(float(p[i]), float(p[i + 1])) for i in range(n)]
tI, sI, xI = ivals(-1.0, -0.0234375, NT), ivals(-1.0, 1.0, NS), ivals(-1.0, 1.0, NX)
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)          # warm caches
up, lo = RN.rnorm_bounds(F, Xt, Ut)
n = NT * NS * NX
pr = cProfile.Profile(); pr.enable()
c0 = time.process_time(); F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2); c1 = time.process_time()
pr.disable(); st = pstats.Stats(pr); st.sort_stats('tottime').print_stats(12)
pr = cProfile.Profile(); pr.enable()
c2 = time.process_time(); up, lo = RN.rnorm_bounds(F, Xt, Ut); c3 = time.process_time()
pr.disable(); st = pstats.Stats(pr); st.sort_stats('tottime').print_stats(16)
print('profiled: jets %.2f ms/cell, formula %.2f ms/cell' % (1e3 * (c1 - c0) / n, 1e3 * (c3 - c2) / n))
