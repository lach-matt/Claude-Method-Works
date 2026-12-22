"""RIG-FAST: CPU time of bnb_demo.py's refinement step (each hot cell bisected in all three directions, its 8 children
enclosed by one cell_jets_tmk_tp call on 2 x 2 x 2 intervals and rnorm(chunk=8)) on NP parents of the pilot box, K = 3.
usage: refine_bench.py CODEDIR NP      (CODEDIR rig2 or rig3f); also reports peak RSS"""
import sys, os, time, math, resource
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.abspath(os.path.join(HERE, '..', sys.argv[1]))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, CODE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK, ball as BL
assert os.path.dirname(os.path.abspath(TK.__file__)) == CODE
TK.set_order(3)
NP = int(sys.argv[2])
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7
s0 = float(CL.snap(-0.043619990348815918)); x0 = float(CL.snap(0.8660249710083008))
def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI = grid(t_end - 2 ** -4, t_end, H0); sI = grid(s0 - 2 ** -4, s0 + 2 ** -4, H0); xI = grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)
rng = np.random.default_rng(11)
par = [(tI[rng.integers(len(tI))], sI[rng.integers(len(sI))], xI[rng.integers(len(xI))]) for _ in range(NP)]
half = lambda I: [(I[0], 0.5 * (I[0] + I[1])), (0.5 * (I[0] + I[1]), I[1])]
res = []
c0 = time.process_time(); w0 = time.time()
for ti, si, xi_ in par:
    a, b, c_ = half(ti), half(si), half(xi_)
    Fc, (U2, V2, X2) = CL.cell_jets_tmk_tp(bg, a, b, c_, 2)
    u2, l2 = RH.rnorm(Fc, X2, U2, chunk=8)
    res.append((u2.max(), l2.max()))
cpu = time.process_time() - c0
print('%s refinement: %d parents, %d children: CPU %.2fs = %.2f ms/child (%.1f ms/parent), wall %.2f ms/child; peak RSS %.0f MB; max up %.6f'
      % (os.path.basename(CODE), NP, 8 * NP, cpu, 1e3 * cpu / (8 * NP), 1e3 * cpu / NP, 1e3 * (time.time() - w0) / (8 * NP),
         resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, max(r[0] for r in res)))
