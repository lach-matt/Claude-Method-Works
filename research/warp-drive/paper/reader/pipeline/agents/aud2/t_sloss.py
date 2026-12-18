"""RIG-AUD2: how much the degree sums lose with the batch size (BLAS picks gemv / gemm kernels by shape).  For t_aud1mul's
layouts replicated over n entries, the computed S = sum_d A_d (A_d = DSEL @ |c|, the product's own sums, tmk.py:210,
350) against the exact sum, in units of U relative.  Usage: python3 t_sloss.py CODEDIR"""
import sys, os
from fractions import Fraction as Fr
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, CODE)
import numpy as np
import tmk as TK, t_aud1mul as T1
U = 2.0 ** -53
print('loss of S = sum_d A_d against the exact sum, in U (relative), worst over the n entries')
print('K  layout ' + ''.join('%10s' % ('n=%d' % n) for n in (1, 2, 10, 100, 1000, 20000)))
for K in (2, 3, 4):
    TK.set_order(K)
    for lay in T1.LAYOUTS:
        cb1 = T1.layout(TK, K, lay)[:, :1]; ex = sum(Fr(float(z)) for z in cb1[:, 0])
        row = []
        for n in (1, 2, 10, 100, 1000, 20000):
            t = TK.TMK(np.tile(cb1, (1, n)), np.zeros(n))
            Sd = t._ad().sum(axis=0)
            row.append(max(float((ex - Fr(float(s))) / ex) / U for s in Sd))
        print('%d  %-5s ' % (K, lay) + ''.join('%10.2f' % v for v in row))
