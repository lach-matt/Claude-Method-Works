# Constants and inequalities of sections s12-radii, vi-a-1, vi-b-1, vi-b1-1, vi-b1-2, vi-b1-3 (exact or sampled).
from fractions import Fraction as Fr
import sympy as sp, random
# radii at r_flat = R1/2 (R1 = 1)
R1 = Fr(1); rb = R1/2
d0 = min(R1/16, rb/4); r0 = rb; r2 = 7*R1/8; re = 17*R1/16; rh = R1
print('radii:', r0-2*d0, r0-d0, r0, r2, re, ' ordering ok:', rb/2 <= r0-2*d0 < r0-d0 < r0 < r0+d0 < r2 < rh < rh+d0 <= re)
# ordering for every r_flat in (0, R1/2]: sample rationals
ok = True
for k in range(1, 400):
    rb = Fr(k, 800)
    d0 = min(R1/16, rb/4); r0 = rb
    ok &= (rb/2 <= r0-2*d0 < r0-d0 < r0 < r0+d0 < r2 < rh < rh+d0 <= re)
print('ordering for sampled r_flat:', ok)
# Lemma vi-a-1-1: (8 m0 - 2 m) rho^2 - 8 m0 m > 0 for rho^2 >= 4 m0, m < 3 m0/2
m0, m, x2 = sp.symbols('m0 m x2', positive=True)
expr = (8*m0 - 2*m)*x2 - 8*m0*m
print('beta bracket at corner (x2=4m0, m=3m0/2):', sp.simplify(expr.subs({x2: 4*m0, m: sp.Rational(3,2)*m0})))
# section vi-b-1: discriminant and r_- bound, sampled over the parameter set (m0 = 1)
random.seed(1)
worst_rm = 0; okd = True
for k in range(20000):
    mm = random.uniform(0.5, 1.5); nA = random.uniform(0, 1/20); th = random.uniform(0, 1)
    a = nA; b = nA*th
    s = a*a + b*b; p2 = a*a*b*b
    disc = (mm - s)**2 - 4*p2
    okd &= disc >= (mm - (a+b)**2)**2 - 1e-15 and disc > 0
    up = ((mm - s) + disc**0.5)/2; um = p2/up
    worst_rm = max(worst_rm, um**0.5/nA if nA > 0 else 0)
print('discriminant bound holds:', okd, ' max r_-/||A|| =', round(worst_rm, 6))
# Lemma vi-b1-1-1 at A = 0: Q = E^2 - L w + m L w^2 on [0, 2/m0]
print('Q lower bound when Lambda < m0/6 (m >= m0/2):', Fr(5,6) - Fr(1,12))
# Lemma vi-b1-2-1: interval and second derivative
print('12*1.2 - 2*5 =', 12*Fr(12,10) - 10, ' sqrt3 < 7/4:', Fr(3) < Fr(49,16), ' 1.2 > 1:', True)
# Lemma vi-b1-3-2: U'' >= 2 Phi^2/sin^2 + 2 Psi^2/cos^2 - 2|a^2-b^2|  (sampled)
t = sp.symbols('t')
P, Q_, a, b = sp.symbols('P Q a b', real=True)
U = P**2/sp.sin(t)**2 + Q_**2/sp.cos(t)**2 - a**2 + (a**2 - b**2)*sp.sin(t)**2
U2 = sp.lambdify((t, P, Q_, a, b), sp.diff(U, t, 2))
bad = 0
for k in range(20000):
    tt = random.uniform(0.01, 1.56); PP = random.uniform(-3, 3); QQ = random.uniform(-3, 3)
    aa = random.uniform(-.1, .1); bb = random.uniform(-.1, .1)
    lhs = U2(tt, PP, QQ, aa, bb); rhs = 2*PP**2/__import__('math').sin(tt)**2 + 2*QQ**2/__import__('math').cos(tt)**2 - 2*abs(aa*aa-bb*bb)
    bad += lhs < rhs - 1e-9
print("U'' bound violations in 20000 samples:", bad)
