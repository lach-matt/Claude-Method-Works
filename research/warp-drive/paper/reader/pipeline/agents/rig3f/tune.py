"""rnorm CPU per cell for chunk / TCHUNK_ELEMS settings on a pilot sub-block; usage: tune.py K NT NS NX"""
import sys, os, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, HERE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK, ball as BL
Kk = int(sys.argv[1]); NT, NS, NX = map(int, sys.argv[2:5])
TK.set_order(Kk)
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7
s0 = float(CL.snap(-0.043619990348815918)); x0 = float(CL.snap(0.8660249710083008))
def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI = grid(t_end - 2 ** -4, t_end, H0)[:NT]; sI = grid(s0 - 2 ** -4, s0 + 2 ** -4, H0)[:NS]; xI = grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)[:NX]
c0 = time.process_time()
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
print('jets %.3f ms/cell' % (1e3 * (time.process_time() - c0) / Ut.c[0].size), flush=True)
RH.rnorm(F, Xt, Ut, chunk=64)
for ch in (32, 64, 128, 256):
    for te in (15, 16, 17, 18):
        TK.TCHUNK_ELEMS = 1 << te
        best = 1e9
        for rep in range(2):
            c0 = time.process_time(); up, lw = RH.rnorm(F, Xt, Ut, chunk=ch); best = min(best, time.process_time() - c0)
        print('chunk %4d tchunk 2^%d: rnorm %.3f ms/cell  (sup in [%.6f, %.6f])' % (ch, te, 1e3 * best / up.size, lw.max(), up.max()), flush=True)
