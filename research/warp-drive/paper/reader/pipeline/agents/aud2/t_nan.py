"""RIG-AUD2: the non-finite guard of TMK.upper/lower/abslo (tmk.py:275-289) and Ball's bounds (ball.py:82-98).
An overflowing product (c0 = -1e155 * 1e155 = -inf) keeps a finite radius, because the radius is formed as
S_a (r_b + 2 (pmax + 1) U S_b), which does not overflow; then upper() = -inf + 2U * inf = nan, which the guard
(isnan(s) on s = c0 + spread, not on the returned expression) lets through.  The same for Ball, which has no guard.
Usage: python3 t_nan.py CODEDIR"""
import sys, os
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, CODE)
import numpy as np, warnings
warnings.simplefilter('ignore')
import tmk as TK, ball as BL
TK.set_order(2); KC = TK.kc()
# n entries so that _cmul takes its large path (npair * n > CMUL_SMALL, sequential multiply-adds per coefficient); on
# the small path the 0/1 matrix product SM @ (pair products) spreads 0 * inf = nan into every coefficient, which
# spread() maps to inf, and the guard then holds
n = TK.CMUL_SMALL // TK._F[2].npair + 1
ac = np.zeros((KC, n)); ac[0] = -1e155; ac[1] = 1.0
bc = np.zeros((KC, n)); bc[0] = 1e155; bc[1] = 1.0
p = TK.TMK(ac, np.zeros(n)) * TK.TMK(bc, np.zeros(n))
q = TK.TMK(-ac, np.zeros(n)) * TK.TMK(bc, np.zeros(n))
print('%s TMK  product (n = %d, large path) c0 %s, radius %s, spread %s'
      % (os.path.basename(CODE), n, p.c[0, 0], p.rad[0], p.spread()[0]))
print('%s TMK  upper() of the -inf product %s ; lower() of the +inf product %s ; abslo() %s %s'
      % (os.path.basename(CODE), p.upper()[0], q.lower()[0], p.abslo()[0], q.abslo()[0]))
b = BL.Ball(np.array([-1e155]), np.array([0.0])) * BL.Ball(np.array([1e155]), np.array([0.0]))
c = BL.Ball(np.array([1e155]), np.array([0.0])) * BL.Ball(np.array([1e155]), np.array([0.0]))
print('%s Ball product mid %s rad %s: upper() %s ; lower() of the +inf product %s ; abslo() %s ; absup() %s'
      % (os.path.basename(CODE), b.mid[0], b.rad[0], b.upper()[0], c.lower()[0], b.abslo()[0], b.absup()[0]))
bad = [v for v in (p.upper()[0], q.lower()[0], p.abslo()[0], q.abslo()[0], b.upper()[0], c.lower()[0], b.abslo()[0])
       if np.isnan(v)]
print('%s nan bounds returned: %d of 7' % (os.path.basename(CODE), len(bad)))
# what a nan does downstream: the pilot aggregates with Python's max (bnb_demo.py:33), which keeps the first argument
# unless a later one compares greater, so a nan that is not first is dropped and one that is first poisons the result
print('python max(3.9, nan, 4.0) =', max(3.9, float('nan'), 4.0), '; max(nan, 3.9) =', max(float('nan'), 3.9),
      '; max(3.9, nan) =', max(3.9, float('nan')))
