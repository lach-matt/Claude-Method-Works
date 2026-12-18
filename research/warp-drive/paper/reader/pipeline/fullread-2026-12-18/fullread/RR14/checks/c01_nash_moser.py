#!/usr/bin/env python3
"""RR14 check 1: exponent bookkeeping of the Nash-Moser theorem (thm:ii-g-2-1).

Symbolic in d (sympy) and enumerated with exact rationals.  Run: python3 c01_nash_moser.py
"""
from fractions import Fraction as F
import math
import sympy as sp

d = sp.symbols('d', positive=True, integer=True)
kappa = sp.Rational(3, 2)
alpha = 8 * d + 2
beta = 4 * d + 2
N = 21 * d + 6

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

# eq:ii-g-2-5
check('N_NM = 5d + beta + kappa*alpha + 1', sp.simplify(5 * d + beta + kappa * alpha + 1 - N) == 0)
check('4d - 2 alpha = -kappa alpha - 1', sp.simplify(4 * d - 2 * alpha - (-kappa * alpha - 1)) == 0)
check('beta + 2d + 1 = kappa beta', sp.simplify(beta + 2 * d + 1 - kappa * beta) == 0)
check('alpha - 2d = 6d + 2', sp.simplify(alpha - 2 * d - (6 * d + 2)) == 0)
check('5d - N + beta = -12d - 4 = -kappa alpha - 1',
      sp.simplify(5 * d - N + beta - (-12 * d - 4)) == 0 and sp.simplify(-kappa * alpha - 1 - (-12 * d - 4)) == 0)
check('N - 2d >= d and N - d >= d (orders used in the tame bounds)', all(21 * k + 6 - 2 * k >= k for k in range(1, 200)))
# the regularity quoted from [Hin24a]
check('16d^2 + 43d + 24 >= 21d + 6 for d >= 1', all(16 * k * k + 43 * k + 24 >= 21 * k + 6 for k in range(1, 1000)))

# Bernoulli: kappa^j >= 1 + j/2, exact
k32 = F(3, 2)
check('kappa^j >= 1 + j/2, j <= 400', all(k32 ** j >= 1 + F(j, 2) for j in range(401)))

# eq:ii-g-2-6: sum_j theta_j^-gamma <= 2 theta_0^-gamma when theta_0^(gamma/2) >= 2 (mpmath, high precision)
import mpmath as mp
mp.mp.dps = 50
def geo(theta0, gamma, J=80):
    return mp.fsum(mp.power(theta0, -gamma * mp.power(mp.mpf(3) / 2, j)) for j in range(J))
cases = [(mp.mpf(16), mp.mpf('0.5')), (mp.mpf(2), mp.mpf(2)), (mp.mpf(4), mp.mpf(1)), (mp.mpf(1000), mp.mpf('0.2'))]
good = True
for th0, g in cases:
    if mp.power(th0, g / 2) >= 2:
        good = good and geo(th0, g) <= 2 * mp.power(th0, -g)
check('eq:ii-g-2-6 numerically on sample (theta_0, gamma)', good)

# supports: theta_0 >= 16 eta_0^-2 gives theta_0^-1/2 <= eta_0/4 and 2 theta_0^-1/2 <= eta_0/2
check('theta_0 = 16/eta_0^2 gives theta_0^(-1/2) = eta_0/4',
      all(sp.sqrt(16 / sp.Rational(e) ** 2) ** -1 == sp.Rational(e) / 4 for e in ['1', '1/2', '1/7', '3/5']))

# higher norms: prod_{i<j} theta_i^{2d} = theta_0^{2d (kappa^j - 1)/(kappa - 1)} <= theta_j^{4d}
check('sum_{i<j} kappa^i = (kappa^j - 1)/(kappa - 1) and 2(kappa^j - 1)/(kappa-1) <= 4 kappa^j',
      all(sum(k32 ** i for i in range(j)) == (k32 ** j - 1) / (k32 - 1) and 2 * (k32 ** j - 1) / (k32 - 1) <= 4 * k32 ** j
          for j in range(60)))
# L_M finite: (2A)^j / 2^(kappa^j) -> 0
A = 10 ** 6
vals = [j * math.log(2 * A) - (1.5 ** j) * math.log(2) for j in range(1, 200)]
check('(2A)^j theta_j^-1 bounded (A = 1e6, log scale, eventually decreasing)', vals[-1] < vals[0] and max(vals) < 1e4)

# convergence: k > 3d, mu = (3d+1)/(k-3d), M = max(N, 3k-6d): mu(M-k) >= 6d+2, mu(k-3d) - 6d - 2 = -3d-1
good = True
for dd in range(1, 25):
    for kk in range(3 * dd + 1, 3 * dd + 300):
        mu = F(3 * dd + 1, kk - 3 * dd)
        M = max(21 * dd + 6, 3 * kk - 6 * dd)
        good = good and mu * (M - kk) >= 6 * dd + 2 and mu * (kk - 3 * dd) - (6 * dd + 2) == -(3 * dd + 1)
        good = good and mu * (kk - M) + 6 * dd + 1 <= -1
check('convergence exponents for d < 25, 3d < k < 3d + 300', good)

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
