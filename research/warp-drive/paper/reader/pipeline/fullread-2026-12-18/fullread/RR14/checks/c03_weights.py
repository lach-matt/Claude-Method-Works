#!/usr/bin/env python3
"""RR14 check 3: the weights of sec:ii-g-5-1 and sec:ii-g-5-2 (c), exact rationals.

Run: python3 c03_weights.py
"""
from fractions import Fraction as F

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

grid = [F(i, 40) for i in range(-80, 81)]

# 4+1: alpha_I < -1/2, alpha_+ < alpha_I - 1/2, alpha_+ + 2 in (0, 2); alpha_I = -1/2 - eI, alpha_+ = -1 - eP
good = True
for eI in grid:
    for eP in grid:
        aI, aP = -F(1, 2) - eI, -1 - eP
        cond_paper = aI < -F(1, 2) and aP < aI - F(1, 2) and 0 < aP + 2 < 2
        good = good and (cond_paper == (0 < eI < eP < 1))
check('eq:ii-g-5-1: conditions <=> 0 < eps_I < eps_+ < 1', good)

# 3+1: same with the gap (-3/2, -1/2) for alpha_+
good = True
for eI in grid:
    for eP in grid:
        aI, aP = -F(1, 2) - eI, -1 - eP
        cond = aI < -F(1, 2) and aP < aI - F(1, 2) and -F(3, 2) < aP < -F(1, 2)
        good = good and (cond == (0 < eI < eP < F(1, 2)))
check('3+1 analogue: 0 < eps_I < eps_+ < 1/2', good)

# b-weights: b_I = alpha_I + 2 = 3/2 - eps_I, b_+ = alpha_+ + 5/2 = 3/2 - eps_+
check('b_I = 3/2 - eps_I and b_+ = 3/2 - eps_+',
      all((-F(1, 2) - e) + 2 == F(3, 2) - e and (-1 - e) + F(5, 2) == F(3, 2) - e for e in grid))
# beta_+ < beta_I with beta = 1 - eps  <=>  eps_+ > eps_I
check('beta_+ < beta_I <=> eps_+ > eps_I', all(((1 - b) < (1 - a)) == (b > a) for a in grid for b in grid))
# (p-1)(1-eps_I) >= 1 and (p-1)(1-eps_+) >= 2 for p >= 4, eps_I < eps_+ <= 1/3
good = True
for p in range(4, 30):
    for eP in [F(i, 300) for i in range(1, 101)]:
        for eI in [F(i, 300) for i in range(0, int(eP * 300))]:
            good = good and (p - 1) * (1 - eI) >= 1 and (p - 1) * (1 - eP) >= 2
check('(12.23) conditions hold for p >= 4 and eps_I < eps_+ <= 1/3', good)
# at rho_I ~ t_*/r, rho_I^(3/2 - eps) ~ r^(-3/2 + eps)
check('decay exponent at scri: 3/2 - eps_I in (1/2, 3/2)', all(F(1, 2) < F(3, 2) - e < F(3, 2) for e in grid if 0 < e < 1))

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
