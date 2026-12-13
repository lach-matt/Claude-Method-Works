from fractions import Fraction as F
import mpmath as mp


def Lam(g, e):
    return (1 + 2*g*g)*(4*e*e/(2 - e)**2 + 8*g*g*e*e)


g = e = F(1, 100)
L = Lam(g, e)
print('Lambda(1/100,1/100) =', L, float(L))
print('check < 1.0111e-4:', L < F(10111, 10**8), ' > 1.0110e-4:', L > F(10110, 10**8))
# pieces
print('1+2g^2 =', 1 + 2*g*g, ' 4e^2/(2-e)^2 =', 4*e*e/(2 - e)**2, ' 8g^2e^2 =', 8*g*g*e*e)
print('sum =', 4*e*e/(2 - e)**2 + 8*g*g*e*e)
# box
print('box corner Lambda(1/4,1/2) =', Lam(F(1, 4), F(1, 2)), float(Lam(F(1, 4), F(1, 2))))
print('bound (9/8)(4/9+1/8) =', F(9, 8)*(F(4, 9) + F(1, 8)))
# monotonicity in e on [0,1): d/de [4e^2/(2-e)^2] = 16e/(2-e)^3 >= 0
# z at box corner
print('z max on box =', 4*F(1, 2)*F(1, 16))
# lambda decay exponent at point
print('lambda = g(1-e) =', g*(1 - e))
# the largest gamma with e = 1/100 and Lambda<1 and z<=1/2
mp.mp.dps = 30
f = lambda gg: (1 + 2*gg**2)*(4*mp.mpf('0.0001')/mp.mpf('1.99')**2 + 8*gg**2*mp.mpf('0.0001')) - 1
print('gamma with Lambda=1 at e=1/100 ~', mp.findroot(f, 30))
print('gamma with z=1/2 at e=1/100 ~', mp.sqrt(mp.mpf(1)/(8*mp.mpf('0.01'))))
