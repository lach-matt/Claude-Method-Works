"""RIG-AUD2: rhat.py:84-85 forms |R^| <= sqrt(sum of 625 squares) * (1 + 1e-14) + 1e-300.  Under E1 (a sum errs by at
most gamma_n sum|terms| in ANY order), the float sum of m = 625 terms can fall short of the exact sum by about 624 U
relative, i.e. 312 U = 3.5e-14 after the square root, and 1e-14 is 45 U.  Demonstration: a_up = (1, 1e-8 x 624);
the exact sum of the squares is checked in rationals against the square of the returned bound.  Orders: numpy's own
(pairwise, as rhat runs it), BLAS's dot, and left to right (an order E1 admits; numpy itself adds left to right along a
non-contiguous reduction axis, which is how R-RIG-AUD1's M1 arose).  For the lower bound a_lo = (1, sqrt(1.01 U) x 624),
whose left-to-right sum rounds UP at every step.
Old formula and the RIG-AUD2 formula.  Usage: python3 t_rhat.py"""
from fractions import Fraction as Fr
import numpy as np, math, functools
U = 2.0 ** -53; m = 625
a_up = np.array([1.0] + [1e-8] * (m - 1))
sq = a_up ** 2
exact = sum(Fr(float(x)) ** 2 for x in a_up)                 # exact sum of the squares of the floats a_up
orders = {'numpy pairwise (as run)': float(sq.sum()),
          'left to right': functools.reduce(lambda s, x: s + x, sq.tolist(), 0.0),
          'BLAS dot (a_up . a_up)': float(np.dot(a_up, a_up))}
def old(s): return math.sqrt(s) * (1 + 1e-14) + 1e-300
def new(s): return math.sqrt(s * (1 + 2 * (m + 2) * U) + 1e-300) * (1 + 4 * U) + 1e-300
bad = 0
for name, s in orders.items():
    for fname, f in (('old (1 + 1e-14)', old), ('RIG-AUD2', new)):
        b = f(s)
        ok = Fr(b) ** 2 >= exact
        short = float((exact - Fr(b) ** 2) / exact) / 2      # relative shortfall of the bound on |R^| (half the squared)
        bad += (not ok) and fname == 'RIG-AUD2'
        print('%-26s float sum - exact %+.3e (rel)   %-16s bound %s |R^|: %s by %.2e relative'
              % (name, float((Fr(s) - exact) / exact), fname, 'encloses' if ok else 'MISSES', 'clear' if ok else 'short',
                 abs(short)))
# the lower bound: a sum that comes out HIGH must not raise lo above the exact |R^| (a sum of nonnegative terms rounds
# high by at most gamma_m too): a_lo = (1, sqrt(1.01 U) x 624), each square about 1.01 U, so 1 + 1.01 U rounds to 1 + 2U
a_lo = np.array([1.0] + [math.sqrt(1.01 * U)] * (m - 1)); sql = a_lo ** 2
exact = sum(Fr(float(x)) ** 2 for x in a_lo)
orders = {'numpy pairwise (as run)': float(sql.sum()),
          'left to right': functools.reduce(lambda s, x: s + x, sql.tolist(), 0.0),
          'BLAS dot (a_lo . a_lo)': float(np.dot(a_lo, a_lo))}
for name, s in orders.items():
    lo_old = math.sqrt(s) * (1 - 1e-14)
    lo_new = math.sqrt(max(s * (1 - 2 * (m + 2) * U) - 1e-300, 0.0)) * (1 - 4 * U)
    bad += Fr(lo_new) ** 2 > exact
    print('%-26s float sum - exact %+.3e (rel)   lower: old %s, RIG-AUD2 %s'
          % (name, float((Fr(s) - exact) / exact), 'sound' if Fr(lo_old) ** 2 <= exact else
             'ABOVE |R^| by %.2e relative' % (float((Fr(lo_old) ** 2 - exact) / exact) / 2),
             'sound' if Fr(lo_new) ** 2 <= exact else 'ABOVE |R^|'))
raise SystemExit(1 if bad else 0)
