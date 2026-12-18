"""RIG-AUD2: numpy's order for (a ** 2).sum(axis=1) when a (n, 625) is F-contiguous, as a_up is in rhat.rnorm (measured by
t_rhat_layout.py: strides (8, 8n)).  Adversarial row (1, 1e-8 x 624) and (1, sqrt(1.01 U) x 624) in every entry;
compares numpy's sum with the left-to-right sum and with the pairwise sum of a C-contiguous copy, then evaluates
rhat's old bound (1 +- 1e-14) against the exact sum in rationals.  Usage: python3 t_rhat_order.py"""
import numpy as np, math, functools
from fractions import Fraction as Fr
U = 2.0 ** -53; m = 625
for label, x in (('upper, tiny = 1e-8', 1e-8), ('lower, tiny = sqrt(1.01U)', math.sqrt(1.01 * U))):
    row = np.array([1.0] + [x] * (m - 1))
    for n in (8, 128):
        aF = np.asfortranarray(np.tile(row, (n, 1)))
        assert aF.flags.f_contiguous and aF.strides == (8, 8 * n)
        sF = (aF ** 2).sum(axis=1)
        sC = (np.ascontiguousarray(aF) ** 2).sum(axis=1)
        l2r = functools.reduce(lambda s, v: s + v, (row ** 2).tolist(), 0.0)
        exact = sum(Fr(float(v)) ** 2 for v in row)
        up = math.sqrt(sF[0]) * (1 + 1e-14) + 1e-300; lo = math.sqrt(sF[0]) * (1 - 1e-14)
        print('%-26s n = %3d: F-layout sum == left-to-right %s; C-layout sum == pairwise-like %s; '
              'old upper %s, old lower %s'
              % (label, n, bool(np.all(sF == l2r)), bool(sC[0] != l2r),
                 'encloses' if Fr(up) ** 2 >= exact else 'MISSES by %.2e' % (float((exact - Fr(up) ** 2) / exact) / 2),
                 'sound' if Fr(lo) ** 2 <= exact else 'ABOVE by %.2e' % (float((Fr(lo) ** 2 - exact) / exact) / 2)))
