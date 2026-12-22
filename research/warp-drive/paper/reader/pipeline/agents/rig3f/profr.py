"""profile rnorm alone on a pilot sub-block; usage: profr.py CODEDIR K NT NS NX chunk"""
import sys, os, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', sys.argv[1])))
import numpy as np, cProfile, pstats
import cells as CL, rhat as RH, tmk as TK, ball as BL
Kk = int(sys.argv[2]); NT, NS, NX = map(int, sys.argv[3:6]); CH = int(sys.argv[6])
TK.set_order(Kk)
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7
s0 = float(CL.snap(-0.043619990348815918)); x0 = float(CL.snap(0.8660249710083008))
def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI = grid(t_end - 2 ** -4, t_end, H0)[:NT]; sI = grid(s0 - 2 ** -4, s0 + 2 ** -4, H0)[:NS]; xI = grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)[:NX]
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
RH.rnorm(F, Xt, Ut, chunk=CH)   # warm caches (plans)
pr = cProfile.Profile(); c0 = time.process_time(); pr.enable()
up, lw = RH.rnorm(F, Xt, Ut, chunk=CH)
pr.disable(); c1 = time.process_time()
print('rnorm CPU %.3f s for %d cells = %.3f ms/cell' % (c1 - c0, up.size, 1e3 * (c1 - c0) / up.size))
pstats.Stats(pr).sort_stats('tottime').print_stats(22)
