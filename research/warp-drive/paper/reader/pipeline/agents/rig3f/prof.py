"""RIG-FAST: CPU time per cell of |R^| (rhat.rnorm over cells.cell_jets_tmk_tp) on a block of the pilot box of
bnb_demo_s2.json (seed 2, (2, D_A)), cells of width 2^-7, as bnb_demo.py does it.
usage: prof.py CODEDIR K NT NS NX [chunk] [profile]
CODEDIR is rig2 (old) or rig3f (new); the block is the first NT x NS x NX cells of the pilot box.
Writes prof_<tag>_K<K>_<NT>x<NS>x<NX>.npz with up, lo, the cell intervals and the CPU times."""
import sys, os, time, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.abspath(os.path.join(HERE, '..', sys.argv[1]))
sys.path.insert(0, os.path.join(HERE, '..', 'g0'))
sys.path.insert(0, CODE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK, ball as BL
Kk = int(sys.argv[2]); NT, NS, NX = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
CHUNK = int(sys.argv[6]) if len(sys.argv) > 6 else 512
PROF = len(sys.argv) > 7 and sys.argv[7] == 'profile'
TK.set_order(Kk)
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7
s0 = float(CL.snap(-0.043619990348815918)); x0 = float(CL.snap(0.8660249710083008))
def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI = grid(t_end - 2 ** -4, t_end, H0)[:NT]; sI = grid(s0 - 2 ** -4, s0 + 2 ** -4, H0)[:NS]; xI = grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)[:NX]
ncell = len(tI) * len(sI) * len(xI)
if PROF:
    import cProfile, pstats
    pr = cProfile.Profile(); pr.enable()
c0 = time.process_time(); w0 = time.time()
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
c1 = time.process_time(); w1 = time.time()
up, lw = RH.rnorm(F, Xt, Ut, chunk=CHUNK)
c2 = time.process_time(); w2 = time.time()
if PROF:
    pr.disable()
tag = os.path.basename(CODE)
print('%s K=%d block %dx%dx%d (%d cells): CPU jets %.2fs rnorm %.2fs = %.2f ms/cell (wall %.2f ms/cell); sup in [%.6f, %.6f]; rel width med %.4f'
      % (tag, Kk, len(tI), len(sI), len(xI), ncell, c1 - c0, c2 - c1, 1e3 * (c2 - c0) / ncell, 1e3 * (w2 - w0) / ncell,
         lw.max(), up.max(), np.median((up - lw) / up)), flush=True)
np.savez(os.path.join(HERE, 'prof_%s_K%d_%dx%dx%d.npz' % (tag, Kk, len(tI), len(sI), len(xI))), up=up, lo=lw,
         tI=np.array(tI), sI=np.array(sI), xI=np.array(xI), cpu_jets=c1 - c0, cpu_rnorm=c2 - c1, wall=w2 - w0)
if PROF:
    st = pstats.Stats(pr); st.sort_stats('tottime').print_stats(25)
