# Misc. numbers of the chapter's first 1845 lines: the point, Lambda_tf, the rounds bound, the lower bound on the proved
# set, delta-cap, lem:ec-lb-gauge on a grid of z in (0, 1/2] (arb balls), lem:fwd-orders thresholds.
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 300

eU = gU = Fr(1, 100)
print('z =', 4*eU*gU**2, ' lambda_sharp =', Fr(3, 2) + (1 - eU)*gU, '=', Fr(15099, 10000))
sC = (1 - Fr(1, 102400))*(1 - Fr(1, 2))*10**6
print('s_C =', sC, float(sC))
Lt = Fr(5001, 5000)*(Fr(4, 39601) + Fr(1, 12500000))
print('Lambda_tf =', Lt, Lt == Fr(250248044601, 2475062500000000), float(Lt), Lt < Fr(10111, 10**8))

# prop:ec-rounds
dh = Fr(146214, 10**15)
db = Fr(194137057, 10**16)
print('5dh+db =', float(5*dh + db), '< 2.1e-8', 5*dh + db < Fr(21, 10**9))
print('dh^2 =', float(dh*dh), '< 2.13786e-20', dh*dh < Fr(213786, 10**25))
print('4.6775*2.13786 =', 4.6775*2.13786, ' 10(1-2.1e-8) =', 10*(1 - 2.1e-8))
R = (1 - 5*dh - db)/(dh*dh)
print('R lower =', float(R), '> 4.6775e19', R > Fr(46775, 10**4)*10**19)
print('3R =', float(3*R), ' 21*1.403e20 =', 21*1.403e20)
print('132*dh =', float(132*dh))
# delta-cap
x = Fr(24, 1000)
print('binomial partial', float(1 + 19*x + 171*x**2 + 969*x**3), ' 100/64 =', 100/64)
print('1.024^19 exact', float(Fr(1024, 1000)**19))
print('2^196 > 10^59:', 2**196 > 10**59, ' 59/196 =', 59/196)
print('(59/196)*32*1.403e20 =', float(Fr(59, 196)*32*Fr(1403, 1000)*10**20))
# thm:ec-lb-proved numbers
print('27360/1088 =', 27360/1088)
print('3*27360^2 =', 3*27360**2, ' *(1-2e-5) =', 3*27360**2*(1 - 2e-5))
print('3*(13/40)^2 =', 3*(13/40)**2, ' *(1-2e-5) =', 3*(13/40)**2*(1 - 2e-5))
print('21*2.24566e9 =', 21*2.24566e9, ' 21*0.31686 =', 21*0.31686, ' 2.24566e9/16 =', 2.24566e9/16)
print('472/49*2.24566e9 =', 472/49*2.24566e9, ' 472/49*0.31686 =', 472/49*0.31686, ' 59*32/196 =', Fr(59*32, 196))
print('240e-6/13 =', 240e-6/13)
z0 = Fr(4, 10**6)
g = z0/27360 + z0**2/1088
print('g(4e-6) =', float(g), '< 1.46214e-10', g < dh, ' 3(1-2e-5)/g^2 =', float(3*(1 - Fr(2, 10**5))/g**2))
print('h for 0.3168 gC^2 > 1.42556e38:', (0.3168/1.42556e38)**0.5, ' h for > 1.4032e20:', (0.3168/1.4032e20)**0.5)
print('13/(40 g(4e-6)) as gamma_C switch:', float(40/(13*g)), ' h =', float(13*g/40))
# lem:ec-lb-gauge on a grid
def d1(l, z):
    u = l + 1
    w = (arb(u*u) + z + z*z/4).sqrt() - u
    return ((arb((2*u + 1)**2) + 2*z + 4*w).sqrt() - (2*u + 1))/2
def d2(l, z):
    u = l + 1
    w = (arb(u*u) + z + z*z/4).sqrt() - u
    return ((arb((2*u - 1)**2) + 2*z - 4*w).sqrt() - (2*u - 1))/2
ok = True
import itertools
zs = [arb(1)/2**k for k in range(1, 60)] + [arb(k)/1000 for k in range(1, 501, 7)]
for z in zs:
    a, b = d2(7, z), d1(8, z)
    c1 = (a >= 7*z/240 - z*z/960 - 49*z*z/864000) and (a <= 7*z/240)
    c2 = (b > 5*z/171 - z*z/21600) and (b <= 5*z/171 + z*z/1368)
    c3 = (b - a > z/13680 - z*z/21600) and (b - a <= z/13680 + z*z/544)
    c4 = (b - a)/2 <= z/27360 + z*z/1088
    if not (c1 and c2 and c3 and c4):
        ok = False; print('fails at z =', z.str(5), c1, c2, c3, c4)
print('lem:ec-lb-gauge (b)-(d) on grid:', ok)
print('30031*544 =', 30031*544, ' c =', Fr(1, 1368) + Fr(1, 960) + Fr(49, 864000), '=', Fr(30031, 16416000))
print('6561*21600 =', 6561*21600, ' 64*2222316 =', 64*2222316, ' 4*81*19^3 =', 4*81*19**3)
# rem:ec-lb-ind threshold
print('(40/13)*6.309e-9 =', 40/13*6.309e-9, '  (40/13)*6.31e-9 =', 40/13*6.31e-9)
# lem:fwd-orders
print('43/4 =', 43/4, ' 61/8 =', 61/8, ' -85/8+1 =', -85/8 + 1, '= -77/8 =', -77/8)
