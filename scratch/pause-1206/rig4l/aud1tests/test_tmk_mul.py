"""RIG-AUD1 demonstration: tmk.TMK.__mul__ is not outward at K = 3 or K = 4.

S() and Adeg() are float sums of KC coefficients over axis 0 (numpy adds the rows one after another), so they can fall
short of the exact sum by (KC - 1) U relative; __mul__ uses them unrounded and _up(r, pmax + 12) does not cover it.
Instance: a = a pure radius A (every coefficient 0), b = 1 + sum of KC-1 coefficients equal to U, radius U.  The
function f = A * (b_poly(delta) + U) is a member of a*b; at delta = (1,1,1) it equals A (1 + KC U).  The product has
zero polynomial part, so it contains f only if its radius is >= A (1 + KC U).  Checked in exact rationals."""
import sys, os
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', sys.argv[1] if len(sys.argv) > 1 else 'orig'))
import tmk as TK
from ball import U
for K in (3, 4):
    TK.set_order(K); kc = TK.kc(); pmax = TK._tables(K)[5]
    worst = None
    for A in [1.0, 1.0 + 2 * U] + [1.0 + 2 * U * k for k in (3, 7, 11, 2**40 + 5, 2**46 + 1, 2**47 - 3, 2**48 - 1, 3 * 2**47 + 1)]:
        a = TK.TMK(np.zeros((kc, 2)), np.full(2, A))
        cb = np.zeros((kc, 2)); cb[0] = 1.0; cb[1:] = U
        b = TK.TMK(cb, np.full(2, U))
        p = a * b
        assert not np.any(p.c)                                   # zero polynomial part
        need = Fr(A) * (sum(Fr(float(z)) for z in cb[:, 0]) + Fr(U))   # f(1,1,1) = A (b_poly(1,1,1) + U)
        have = Fr(float(p.rad[0]))
        rel = float((need - have) / need)
        if worst is None or rel > worst[0]: worst = (rel, A, float(have), float(need))
    print('K=%d (KC=%d, pmax=%d): b.S() computed %r (exact %s); worst instance A=%r: radius %.17g, |f(1,1,1)| = %.17g, '
          'short by %.3g relative (%.2f U) -> %s' % (K, kc, pmax, float(b.S()[0]), '1 + %d U' % (kc - 1), worst[1], worst[2],
          worst[3], worst[0], worst[0] / U, 'CONTAINMENT FAILS' if worst[0] > 0 else 'contained'))
