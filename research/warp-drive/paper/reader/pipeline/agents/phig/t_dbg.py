import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import TK, BJ, BJet, qball
TK.set_order(3)
s0 = np.array([0.05, 0.3, 0.5, 0.9]); hw = 0.02
sT = TK.var(s0, hw, 0)
sj = BJet.var(0, sT, 3)
rho, lo, hi = sT._hull3(); print(lo, hi)
s = sj
den = (s * (s * (-1.0) + 1.0)); print('den hull', den.c[0]._hull())
r = den.recip(); print('recip hull', r.c[0]._hull())
g = (s * (-2.0) + 1.0) * r; print('g hull', g.c[0]._hull())
