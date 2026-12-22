"""RIG-FAST rerun of RIG-S2's pilot (rig2/bnb_demo.py) with the rig3f code: branch and bound for sup |R^| over a box of
D_A around the float maximum of (2, D_A) (off the axes), order-3 Taylor models.  Same box, same cells, same logic as
rig2/bnb_demo.py; the differences are the code directory (rig3f), the rnorm chunk (128 instead of 512, measured faster),
CPU time (process_time) recorded beside wall time, and the output name.
Box: t in [t(-2)^ - 2^-4, t(-2)^] (t(-2) rounded up to the 2^-24 grid), s in s0 +- 2^-4, x in x0 +- 2^-4.  Lower bound
of the sup: max over cells of the lower bound on the cell; upper bound: max of the upper bounds.  Cells whose upper
bound exceeds the lower bound by more than TOL are bisected in all three directions.
usage: bnb_demo.py SEED s0 x0 [TOL] [LEVELS] [OUT]"""
import sys, os, time, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, HERE)
import cells as CL, rhat as RH, tmk as TK, ball as BL
TK.set_order(3)
SEED = int(sys.argv[1]); s0 = float(sys.argv[2]); x0 = float(sys.argv[3])
TOL = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
LEV = int(sys.argv[5]) if len(sys.argv) > 5 else 2
OUT = sys.argv[6] if len(sys.argv) > 6 else 'bnb_demo_s%d_fast.json' % SEED
bg = CL.Background(SEED)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7                                   # level-0 cell width
s0 = CL.snap(s0); x0 = CL.snap(x0)
def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI = grid(t_end - 2 ** -4, t_end, H0); sI = grid(s0 - 2 ** -4, s0 + 2 ** -4, H0); xI = grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)
T0 = time.time(); C0 = time.process_time()
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
up, lw = RH.rnorm(F, Xt, Ut, chunk=128)
cells = [((tI[i], sI[j], xI[k]), up[i, j, k], lw[i, j, k]) for i in range(len(tI)) for j in range(len(sI)) for k in range(len(xI))]
log = {'seed': SEED, 'code': 'rig3f', 'box': [[tI[0][0], tI[-1][1]], [sI[0][0], sI[-1][1]], [xI[0][0], xI[-1][1]]],
       't_end': t_end, 'tol': TOL, 'levels': []}
for lev in range(LEV + 1):
    L = max(c[2] for c in cells); Ub = max(c[1] for c in cells)
    hot = [c for c in cells if c[1] > L * (1 + TOL)]
    rec = dict(level=lev, cells=len(cells), lower=L, upper=Ub, hot=len(hot), time_s=time.time() - T0,
               cpu_s=time.process_time() - C0)
    log['levels'].append(rec)
    print('level %d: %d cells, sup |R^| in [%.5f, %.5f] (rel gap %.3g), %d cells above lower*(1+%g); CPU %.1fs, wall %.0fs'
          % (lev, len(cells), L, Ub, Ub / L - 1, len(hot), TOL, rec['cpu_s'], rec['time_s']), flush=True)
    if lev == LEV or not hot:
        break
    keep = [c for c in cells if c[1] <= L * (1 + TOL)]
    new = []
    for (ti, si, xi_), _, _ in hot[:400]:
        half = lambda I: [(I[0], 0.5 * (I[0] + I[1])), (0.5 * (I[0] + I[1]), I[1])]
        a, b, c_ = half(ti), half(si), half(xi_)
        Fc, (U2, V2, X2) = CL.cell_jets_tmk_tp(bg, a, b, c_, 2)
        u2, l2 = RH.rnorm(Fc, X2, U2, chunk=8)
        new += [((a[i], b[j], c_[k]), u2[i, j, k], l2[i, j, k]) for i in range(2) for j in range(2) for k in range(2)]
    cells = keep + new + hot[400:]
json.dump(log, open(os.path.join(HERE, OUT), 'w'), indent=1)
