import sys, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '.')
import tmk as TK
U = 2.0 ** -53
for K in (2, 3, 4):
    TK.set_order(K); f = TK._ft(K); kc = f.KC
    DST = f.DST
    for lay in ('top', 'all', 'aud1'):
        cb = np.zeros((kc, 2))
        if lay == 'top':
            cb[DST[K]] = 1.0; cb[DST[K] + 1:DST[K + 1]] = 0.99 * U
        elif lay == 'all':
            for d in range(K + 1):
                cb[DST[d]] = 1.0; cb[DST[d] + 1:DST[d + 1]] = 0.99 * U
        else:
            cb[0] = 1.0; cb[1:] = U
        Aa = (f.DSEL @ np.abs(cb).reshape(kc, -1))
        Sb = Aa.sum(axis=0)[0]
        ex = sum(Fr(float(z)) for z in np.abs(cb[:, 0]))
        A = 1.0
        a = TK.TMK(np.zeros((kc, 2)), np.full(2, A)); b = TK.TMK(cb, np.full(2, U))
        p = a * b; q = b * a
        need = Fr(A) * (ex + Fr(U))
        print(K, lay, 'Sb short by %.2f U rel' % (float((ex - Fr(float(Sb))) / ex) / U),
              'mul radius margin %.1f U / %.1f U' % (float((Fr(float(p.rad[0])) - need) / need) / U, float((Fr(float(q.rad[0])) - need) / need) / U),
              'r before rup short by %.2f U' % (float((need - Fr(A) * (Fr(float(Sb)) + Fr(U))) / need) / U))
