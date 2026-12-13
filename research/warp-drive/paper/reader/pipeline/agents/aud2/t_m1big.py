"""RIG-AUD2: R-RIG-AUD1's M1 instance at large batch sizes, so that the degree sums A_d = DSEL @ |c| run through other
BLAS kernels / blockings and the coefficient product takes _cmul's large (sequential) path (npair * n > CMUL_SMALL).
Same instance as t_aud1mul.py (a = pure radius A, b = nonnegative layout, radius U; the product's polynomial part is 0,
so its radius must be >= A (sum_q c_q + U), exact rationals).  The layout is replicated over n entries; the smallest
radius over the entries is compared exactly.  Usage: python3 t_m1big.py CODEDIR"""
import sys, os
from fractions import Fraction as Fr
import numpy as np
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, CODE)
import tmk as TK
import t_aud1mul as T1
U = 2.0 ** -53
bad = 0
for K in (1, 2, 3, 4):
    for lay in T1.LAYOUTS:
        TK.set_order(K)
        cb1 = T1.layout(TK, K, lay)[:, :1]
        kc = cb1.shape[0]
        ex = sum(Fr(float(z)) for z in cb1[:, 0])
        for n in (1, 10, 1000, 20000):
            cb = np.tile(cb1, (1, n))
            worst = -float('inf')
            for A in T1.AS:
                a = TK.TMK(np.zeros((kc, n)), np.full(n, A))
                b = TK.TMK(cb.copy(), np.full(n, U))
                need = Fr(A) * (ex + Fr(U))
                for p in (a * b, b * a):
                    assert not np.any(p.c)
                    rmin = Fr(float(p.rad.min()))
                    rel = float((need - rmin) / need) / U
                    worst = max(worst, rel)
            path = 'large' if TK._F[K].npair * n > TK.CMUL_SMALL else 'small'
            bad += worst > 0
            print('K=%d %-4s n=%-6d _cmul %-5s worst %s by %6.2f U -> %s' % (K, lay, n, path, 'short' if worst > 0 else 'clear',
                  abs(worst), 'CONTAINMENT FAILS' if worst > 0 else 'contained'), flush=True)
sys.exit(1 if bad else 0)
