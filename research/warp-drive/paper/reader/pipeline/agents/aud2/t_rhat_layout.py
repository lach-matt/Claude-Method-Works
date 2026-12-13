"""RIG-AUD2: the memory layout of a_up = Rf.absup().reshape(n, -1) in rhat.rnorm as the pilot runs it (bnb_demo.py's
box, a 2 x 2 x 2 corner of its level-0 grid, chunk 8 and chunk 128-like n), and which summation numpy then uses.
Usage: python3 t_rhat_layout.py CODEDIR"""
import sys, os, math
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.join(CODE, '..', 'g0')); sys.path.insert(0, CODE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK, ball as BL
TK.set_order(3)
rec = []
orig = TK.TMK.absup
def absup(self):
    r = orig(self); rec.append((self.c.shape, self.c.strides, r.shape, r.strides)); return r
TK.TMK.absup = absup
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7; s0 = CL.snap(0.0); x0 = CL.snap(0.0)
for nn in (2, 4):
    tI = [(t_end - (i + 1) * H0, t_end - i * H0) for i in range(nn)]
    sI = [(s0 + i * H0, s0 + (i + 1) * H0) for i in range(nn)]; xI = [(x0 + i * H0, x0 + (i + 1) * H0) for i in range(nn)]
    F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
    rec.clear()
    up, lw = RH.rnorm(F, Xt, Ut, chunk=128)
    cs, cst, rs, rst = rec[-1]
    a = np.empty(rs); a = np.lib.stride_tricks.as_strided(np.zeros(1), rs, rst) if False else None
    n = rs[0]
    # rebuild an array of that layout to see how reshape(n, -1) comes out
    base = np.zeros(int(np.prod(rs)))
    order = np.argsort(rst)[::-1]                     # axes from slowest to fastest
    arr = np.moveaxis(base.reshape([rs[i] for i in order]), list(range(len(rs))), list(order))
    assert arr.shape == rs
    r2 = arr.reshape(n, -1)
    print('n = %3d: Rf.c shape %s strides %s; absup() strides %s; a_up = reshape(n, -1): strides %s, C-contiguous %s, '
          'F-contiguous %s, view %s' % (n, cs, cst, rst, r2.strides, r2.flags.c_contiguous, r2.flags.f_contiguous,
                                        np.shares_memory(r2, arr)))
