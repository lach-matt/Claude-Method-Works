"""RIG-AUD2: on the pilot's own 2,048 cells (bnb_demo.py 2 -0.043619990348815918 0.8660249710083008, rig3f code), the
sums rhat.rnorm forms at lines 84-85, held against the exact sums of the squares in rationals: is the old (1 +- 1e-14)
bound contained on this data, and by how much?  Usage: python3 t_pilot_sums.py CODEDIR"""
import sys, os, math
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.join(CODE, '..', 'g0')); sys.path.insert(0, CODE)
import numpy as np
from fractions import Fraction as Fr
import cells as CL, rhat as RH, tmk as TK, ball as BL
TK.set_order(3)
st = {'up': [], 'lo': []}
oa, ol = TK.TMK.absup, TK.TMK.abslo
def absup(self):
    r = oa(self); st['up'].append(r.reshape(r.shape[0], -1)); return r
def abslo(self):
    r = ol(self); st['lo'].append(r.reshape(r.shape[0], -1)); return r
TK.TMK.absup = absup; TK.TMK.abslo = abslo
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7
s0 = CL.snap(-0.043619990348815918); x0 = CL.snap(0.8660249710083008)
def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI = grid(t_end - 2 ** -4, t_end, H0); sI = grid(s0 - 2 ** -4, s0 + 2 ** -4, H0); xI = grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
up, lw = RH.rnorm(F, Xt, Ut, chunk=128)
A_up = np.concatenate(st['up']); A_lo = np.concatenate(st['lo'])
print('cells', A_up.shape[0], 'terms per cell', A_up.shape[1], '; F-contiguous blocks:', all(a.flags.f_contiguous for a in st['up']))
U = 2.0 ** -53
worst_u = worst_l = -1e9; wu = wl = None; err_rel = []
for i in range(A_up.shape[0]):
    su = sum(Fr(float(v)) ** 2 for v in A_up[i] if v)
    sl = sum(Fr(float(v)) ** 2 for v in A_lo[i] if v)
    fu = Fr(float(up.reshape(-1)[i])) ** 2; fl = Fr(float(lw.reshape(-1)[i])) ** 2
    mu = float((fu - su) / su) / 2                                 # relative margin of the returned upper bound
    ml = float((sl - fl) / sl) / 2 if sl else 1.0                  # relative margin of the returned lower bound
    # relative error of the float sum as numpy formed it (the F-layout, left-to-right)
    sF = float((A_up[i] ** 2).sum()); err_rel.append(float((Fr(sF) - su) / su))
    if -mu > worst_u: worst_u, wu = -mu, i
    if -ml > worst_l: worst_l, wl = -ml, i
er = np.array(err_rel)
print('float sum of squares vs exact, relative: min %.3e  max %.3e  (in U: %.1f .. %.1f)' % (er.min(), er.max(), er.min() / U, er.max() / U))
print('smallest margin of the returned upper bound: %.3e relative (cell %d)  [negative = not contained]' % (-worst_u, wu))
print('smallest margin of the returned lower bound: %.3e relative (cell %d)' % (-worst_l, wl))
print('cell with the max upper bound: %d, its margin %.3e' % (int(np.argmax(up)), float(((Fr(float(up.reshape(-1)[int(np.argmax(up))])) ** 2 - sum(Fr(float(v)) ** 2 for v in A_up[int(np.argmax(up))] if v)) / sum(Fr(float(v)) ** 2 for v in A_up[int(np.argmax(up))] if v))) / 2))
