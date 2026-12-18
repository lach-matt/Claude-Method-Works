import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import TK, BJ, BJet, qball, Fr
TK.set_order(3)
case = PB.Case(PB.HERE + '/tB2/case.txt', PB.HERE + '/tB2.cfg', '1A')
E = case.el[(1, 1)]
cells = np.array([[[0.8 - 2**-6, 0.8 + 2**-6], [0, 2**-5], [-0.25, -0.125]], [[0.0, 2**-5], [0, 2**-5], [-0.25, -0.125]]])
t, s, x = PB.C3.cell_vars(cells)
XI = t * qball(E['h']) + qball(E['m'])
Ut = XI.sinh() * qball(PB.A_Q) + (-1.0)
print('XI hull', XI._hull()); print('Ut hull', Ut._hull(), 'rad', Ut.rad, 'spread', Ut.spread())
uj = BJet.var(0, Ut, 3)
w = (uj + 1.0) * (-500.0)
print('w hull', w.c[0]._hull(), w.c[0].rad)
q = (w * w + 1.0).sqrt(); print('sqrt hull', q.c[0]._hull(), q.c[0].rad)
l = (w + q); print('w+q', l.c[0]._hull(), l.c[0].rad)
xij = -(l.log()); print('xij', xij.c[0]._hull(), xij.c[0].rad)
