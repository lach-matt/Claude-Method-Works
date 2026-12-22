#!/usr/bin/env python3
"""Check the numbers of lem:civp-large-rectangle and the band of eq:civp-large-band, in exact rationals
and arb balls (python-flint)."""
from fractions import Fraction as Fr
from flint import arb, ctx
import mpmath as mp

ctx.prec = 200
mp.mp.dps = 50

ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name)
    ok = ok and cond

# K = int_{-1}^{1} exp(1 - 1/(1-w^2)) dw  (orientation only; the bound used is lem:margins-bump-table (a))
K = mp.quad(lambda w: mp.e**(1 - 1/(1 - w*w)), [-1, 0, 1])
print('K (mpmath) =', mp.nstr(K, 15))
Kmax = Fr(12069048544, 10**10) + Fr(5, 10**5)        # |K - 1.2069048544| <= 5e-5
check('K bound from bump table <= 1.2069549', Kmax <= Fr(12069549, 10**7))
check('K (mpmath) within bump-table bound', abs(K - mp.mpf('1.2069048544')) <= mp.mpf('5e-5'))
# int A = 3.6 * (1.5/2) * K = 2.7 K ; int B = 1.7 * 0.75 * K = 1.275 K
check('2.7 * 1.2069549 <= 3.25878', Fr(27, 10)*Fr(12069549, 10**7) <= Fr(325878, 10**5))
check('1.275 * 1.2069549 <= 1.53887', Fr(1275, 1000)*Fr(12069549, 10**7) <= Fr(153887, 10**5))
# R(7.2,0) >= 1.519357 => R^2 >= 2.308
check('1.519357^2 >= 2.308', Fr(1519357, 10**6)**2 >= Fr(2308, 1000))
# lambda >= 0.529533 and e^{2 sigma} >= 1/2 => R_v >= 0.264766
check('0.529533/2 >= 0.264766', Fr(529533, 10**6)/2 >= Fr(264766, 10**6))
check('1.519357 + 3*0.264766 >= 2.3136', Fr(1519357, 10**6) + 3*Fr(264766, 10**6) >= Fr(23136, 10**4))
lam = Fr(529533, 10**6) - Fr(2)*Fr(325878, 10**5)/(3*Fr(23136, 10**4)**2)
print('lambda lower bound =', float(lam))
check('lambda >= 0.1236', lam >= Fr(1236, 10**4))
# C_in added density: (25/2.308)*7.2/3 <= 25.997, and 25.997/26 < 1
c_in = Fr(25)/Fr(2308, 1000)*Fr(72, 10)/3
print('C_in coefficient =', float(c_in))
check('(25/2.308)*7.2/3 <= 25.997', c_in <= Fr(25997, 1000))
check('25.997 * (1/26) < 1', Fr(25997, 1000)/26 < 1)
# shell: 0.5 * 76 * 3.25878 / 125 < 0.991
sh = Fr(1, 2)*76*Fr(325878, 10**5)/125
print('shell I bound =', float(sh))
check('shell I < 0.991', sh < Fr(991, 1000))
# packet: 2.25 * 1.53887 / (1.519357 * 2.308) < 0.988
pk = Fr(225, 100)*Fr(153887, 10**5)/(Fr(1519357, 10**6)*Fr(2308, 1000))
print('packet I bound =', float(pk))
check('packet I < 0.988', pk < Fr(988, 1000))
# (4.5/3) * 1.5 = 2.25
check('(4.5/3)*1.5 == 2.25', Fr(45, 10)/3*Fr(15, 10) == Fr(225, 100))
# eq:civp-large-band: J0 in [eta0, pi/2 - eta0] for random bands (exact in units where pi/2 = 1)
import random
random.seed(1)
good = True
for _ in range(10000):
    a = Fr(random.randint(1, 999), 1000)
    b = Fr(random.randint(1, 999), 1000)
    if not a < b:
        continue
    e0 = min(a, 1 - b)/3
    good &= (a - 2*e0 >= e0) and (b + 2*e0 <= 1 - e0)
    # also [a - e0, b + e0] in [2 e0, 1 - 2 e0], used in thm:civp-large
    good &= (a - e0 >= 2*e0) and (b + e0 <= 1 - 2*e0)
    # eta0 <= pi/8 (in units pi/2 = 1: eta0 <= 1/4)
    good &= e0 <= Fr(1, 4)
check('band inclusions (10^4 random bands)', good)
# thm:civp-large step 3: c1*s1 <= eta0/2 symbolically
import sympy as sp
p1, q1, v1, u1, e0, b1 = sp.symbols('p1 q1 v1 u1 eta0 beta1', positive=True)
t = 2*q1**2*v1/e0
c1 = p1 + t
s1 = e0**2/(2*p1*e0 + 4*q1**2*v1)
check('c1*s1 == eta0/2 (strip along C_out)', sp.simplify(c1*s1 - e0/2) == 0)
check('c2 == eta0/(2 v1)', sp.simplify(q1**2/t - e0/(2*v1)) == 0)
t2 = e0/(4*u1)
c2b = q1**2/t2
s2 = e0**2/(8*q1**2*u1)
check('c1 u1 == eta0/2 (strip along C_in)', sp.simplify((e0/(4*u1) + t2)*u1 - e0/2) == 0)
check('c2*s2 == eta0/2 (strip along C_in)', sp.simplify(c2b*s2 - e0/2) == 0)
check('beta1 * eta0/(4 u1 beta1) == eta0/(4 u1)', sp.simplify(b1*e0/(4*u1*b1) - e0/(4*u1)) == 0)
print('ALL OK' if ok else 'SOME CHECK FAILED')
