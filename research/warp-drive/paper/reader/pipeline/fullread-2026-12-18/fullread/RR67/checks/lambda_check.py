"""Recompute Theta_n^(a), and the constants Lambda^F_gamma of lem:tl5-centre exactly from the printed coefficients,
and compare with the printed constants (sec:tab-d-constants).  Saves the exact derivative sums for later use.
Usage: python3 lambda_check.py work/tables.pkl work/lambda.pkl"""
import sys, pickle, time
import numpy as np
from fractions import Fraction
sys.path.insert(0, __import__('os').path.dirname(__file__))
from cheb import *

T = pickle.load(open(sys.argv[1], 'rb'))
# Theta values of lem:tl5-rounding
for n in N:
    print('Theta_%d^(a), a=0..2:' % n, [theta(n, a) for a in range(3)])
# T_n^(a)(1) product formula vs 1^(a)
for n in N:
    for a in range(4):
        prod = Fraction(1)
        for r in range(a): prod *= Fraction(n * n - r * r, 2 * r + 1)
        # T_n^(a)(1) via derivative coefficients of e_n
        e = np.array([0] * (n + 1), dtype=object); e[n] = 1
        D = dmat(n)
        for _ in range(a): e = D.dot(e)
        assert sum(e) == prod, (n, a)
print('T_n^(a)(1) product formula agrees with the derivative map for n = 24, 30, 15, a <= 3')

eps0 = Fraction(5, 10 ** 19)
gams = multi_indices(2, 7)
assert len(gams) == 116
out = {}
mism = []
t0 = time.time()
for kind in (1, 2):
    for F in 'RmnWs':
        C = T['coef'][(kind, F)]
        ders = all_derivs(C, 7)
        sums = {g: int(np.abs(ders[g]).sum()) for g in ders}
        out[(kind, F)] = sums
        printed = T['const_s'][(kind, F)]
        for idx, g in enumerate(gams):
            th = theta(N[0], g[0]) * theta(N[1], g[1]) * theta(N[2], g[2])
            val = (Fraction(sums[g], 10 ** 18) + eps0 * th) / gfact(g)
            m, e = round_up_4(val)
            ms = '%d.%03de%d' % (m // 1000, m % 1000, e)
            if ms != printed[idx]:
                mism.append((kind, F, g, ms, printed[idx], float(val)))
        print(kind, F, 'done', round(time.time() - t0, 1), 's', flush=True)
print('Lambda mismatches:', len(mism))
for x in mism[:40]: print(x)
pickle.dump(out, open(sys.argv[2], 'wb'))
