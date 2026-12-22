"""Numbers of Chapters 2 and 3 checked with exact rationals and arb balls (python-flint)."""
from fractions import Fraction as Fr
import flint
from flint import arb, arb_series
flint.ctx.prec = 200

ok = True
# Ch 2 (i): q0^8 = 72 mu0^2 l5^4 = 9/1250; 1250/9 > (13/4)^4
q08 = Fr(72) * Fr(1, 10)**4
print('q0^8 =', q08, q08 == Fr(9, 1250))
ok &= q08 == Fr(9, 1250)
ok &= Fr(1250, 9) > Fr(13, 4)**4
print('(13/4)^4 =', Fr(13, 4)**4, '< 1250/9 =', Fr(1250, 9))
# mu_end
mu_end = 1 + Fr(2, 9)*Fr(105, 128)
print('mu_end =', mu_end); ok &= mu_end == Fr(227, 192)
qe8 = 72*mu_end**2*Fr(1, 10)**4
print('q_end^8 =', qe8, float(qe8)); ok &= qe8 == Fr(51529, 5120000)
ok &= qe8 < Fr(5628, 10000)**8
print('0.5628^8 =', float(Fr(5628, 10000)**8))
eps_out_ub = (3 + mu_end/Fr(134372, 10000)**2)/5
print('eps_out upper bound =', float(eps_out_ub), eps_out_ub < Fr(6013096, 10**7))
ok &= eps_out_ub < Fr(6013096, 10**7)
# Ch 2 (iii): s0 brackets
def lhs(x):
    return (24*(1 - x*x)/(227*x))**4
for xs, want in (('0.030768559', True), ('0.030768560', False)):
    x = Fr(xs)
    L = lhs(x)
    print(xs, float(L), 'greater than 1250/9:', L > Fr(1250, 9))
    ok &= (L > Fr(1250, 9)) == want
mstar = arb(227)/48*arb(Fr(1250, 9).numerator)/arb(9)
mstar = arb(227)/48*(arb(1250)/9)**(arb(1)/4)
s0 = (mstar**2 + 1).sqrt() - mstar
print('s0 =', s0)
# Ch 2 lem:domain (ii) exact: tau_end >= V - q_end, b(tau0) >= 14 - q_end with V = 9/2, tau0 = -2
# Ch 3: int_0^3 sin^8(pi t/3) dt = 105/128
import mpmath as mp
mp.mp.dps = 50
I8 = mp.quad(lambda t: mp.sin(mp.pi*t/3)**8, [0, 3])
print('int sin^8 =', I8, ' 105/128 =', mp.mpf(105)/128)
ok &= abs(I8 - mp.mpf(105)/128) < mp.mpf(10)**-40
# fourth derivative jump of sin^4(pi(v-1/2)/3) at v = 1/2: 24 (pi/3)^4 = 8 pi^4/27
j = 24*(mp.pi/3)**4
print('jump', j, 8*mp.pi**4/27)
# envelope constant c: c^2 * (3/2) int_{-1}^{1} beta(y)^2 dy = 105/128
def beta2(y):
    return mp.cos(mp.pi*y/2)**24*mp.exp(-2*y**2/(1 - y**2))
J = mp.quad(beta2, [-1, -0.5, 0, 0.5, 1])
c = mp.sqrt(mp.mpf(105)/128/(mp.mpf(3)/2*J))
print('c =', c, ' in (1.3240867, 1.3240879):', mp.mpf('1.3240867') < c < mp.mpf('1.3240879'))
ok &= mp.mpf('1.3240867') < c < mp.mpf('1.3240879')
# Ch 5 ramp: slope of L and windows
ok &= Fr(-2, Fr(13, 20) - Fr(7, 20)) == Fr(-20, 3)
ok &= Fr(1, 3) + Fr(1, 120) <= Fr(7, 20) and Fr(2, 3) - Fr(1, 120) >= Fr(13, 20)
# Ch 5 shift map: lambda1/(1+delta0) <= 1/20 for all delta0 > 0 (min(1,d)/(10(1+d)) <= 1/20)
import random
for _ in range(1000):
    d = Fr(random.randint(1, 10**6), random.randint(1, 10**6))
    ok &= min(Fr(1), d)/(10*(1 + d)) <= Fr(1, 20)
# Ch 3: K bound from D_NM
D_NM = 142555436217695100271475851685218689090
K = 22*D_NM + 349
print('22 D_NM + 349 =', K, ' < 3.13622e39:', K < 313622*10**34)
ok &= K < 313622*10**34
ok &= D_NM < 142556*10**33
# Ch 3: gamma_C <= 2.1e10 <=> h >= 4.7619e-11 >= h_m = 4.76e-11
ok &= Fr(1, 21*10**9) >= Fr(476, 10**13)
print('ALL OK' if ok else 'FAILURE')
