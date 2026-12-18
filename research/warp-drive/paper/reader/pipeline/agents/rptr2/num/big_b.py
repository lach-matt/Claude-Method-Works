from polys import *
from fractions import Fraction as Fr
E = Fr(1, 102400)
def bound(xb, b, rho):
    wb = Fr(3)*xb/(2*b*b); hb = E*wb
    ab = (Fr(3)*xb + 10)/4
    R = ab + b + rho
    tot = sum(maj(Aj[k], {x: xb, w: wb}) * (b + rho)**k for k in range(5))
    tot += hb*maj(F2, {i: R, x: xb, w: wb}) + hb*hb*maj(F3, {i: R, w: wb})
    return tot
for xb, rho, b1 in [(20, Fr(1,20), 2481), (70, Fr(1,5), 4642)]:
    for b in [56, b1]:
        v = E*bound(Fr(xb), Fr(b), rho)/Fr(b)**2
        print('xbar', xb, 'b', b, 'e*Phi =', float(v))
    print(' 2rho(1-rho/56)(2-rho/56) =', float(2*rho*(1-rho/56)*(2-rho/56)))
# convexity check: Phi(b) = bound/b^2 as a function of b: check numerically on a grid that it is <= max of endpoints
import math
for xb, rho, b1 in [(20, Fr(1,20), 2481), (70, Fr(1,5), 4642)]:
    mx = 0
    for k in range(0, 401):
        b = 56 + (b1-56)*Fr(k,400)
        v = float(E*bound(Fr(xb), b, rho)/b**2)
        mx = max(mx, v)
    print('grid max e*Phi', xb, mx)
# b_max
from mpmath import mp, mpf, sqrt
hm = mpf('4.76e-11'); e = mpf(1)/102400
print('sqrt(30e/hm)=', sqrt(30*e/hm), ' sqrt(105e/hm)=', sqrt(105*e/hm), ' sqrt(1.5e/hm)=', sqrt(1.5*e/hm))
