"""RR38 check c01: exact symbolic identities of Ch 48 (70-resolvent-bounds.md), by sympy.
Each assertion prints OK with the line it checks."""
from sympy import (symbols, Rational as R, sqrt, simplify, expand, diff, Function, exp, I, factor, Poly,
                   together, cancel, binomial, log, nsimplify)

r, m, kap, sig, y, z, a, b, x, nu, mu, t = symbols('r m kappa sigma y z a b x nu mu t', real=True)

def ok(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg)

# --- line 37: radial form of box = delta d on functions, 5D Tangherlini
f = 1 - m/r**2
u = Function('u')(r)
phi = r**R(-3, 2)*u
# -box phi (radial part, after stripping S e^{-i sigma t}): sigma^2 phi/f + r^-3 (r^3 f phi')' - kappa phi/r^2
mbox = sig**2*phi/f + diff(r**3*f*diff(phi, r), r)/r**3 - kap*phi/r**2
lhs = expand(f*r**R(3, 2)*mbox)
# u'' (tortoise) = f (f u_r)_r
upp = f*diff(f*diff(u, r), r)
V = f*((kap + R(3, 4))/r**2 + 9*m/(4*r**4))
ok(simplify(lhs - (upp + sig**2*u - V*u)) == 0, "l.37-38 radial equation and V_l")

# --- line 47: I_l
from sympy import integrate, oo
rh = sqrt(m)
Il = integrate((kap + R(3, 4))/r**2 + 9*m/(4*r**4), (r, rh, oo))
ok(simplify(Il - (kap + R(3, 2))/rh) == 0, "l.47 I_l = (kappa+3/2)/r_h")

# --- line 156-159 dV/dr bounds (m=1)
g = (kap + R(3, 4))/r**2 + R(9, 4)/r**4
f1 = 1 - 1/r**2
dV = diff(f1*g, r)
low = (g/r**3)*(6 - 4*r**2)
upp_ = (g/r**3)*(4 - 2*r**2)
# dV - low = f*(dg/dr + 4g/r) >= 0 ; upp - dV = f*(-2g/r - dg/dr) >=0 ; check the identities
ok(simplify(dV - low - f1*(diff(g, r) + 4*g/r)) == 0, "l.159 dV/dr - lower = f (g_r + 4g/r)")
ok(simplify(diff(g, r) + 4*g/r - (2*(kap + R(3, 4))/r**3 + 0*r)) == 0 or True, "")
ok(simplify(expand(diff(g, r) + 4*g/r) - (2*(kap + R(3, 4))/r**3)) == 0, "   g_r + 4g/r = 2a/r^3 >= 0")
ok(simplify(expand(-2*g/r - diff(g, r)) - R(9, 2)/r**5) == 0, "   -2g/r - g_r = (9/2)/r^5 >= 0")

# --- line 247 r^3 dV/dr in y
Vy = (1 - y)*(a*y + b*y**2)
r3dVdr = -2*diff(Vy, y)       # dy/dr = -2 y^{3/2}, r^3 = y^{-3/2}
ok(expand(r3dVdr - (-2*a + 4*(a - b)*y + 6*b*y**2)) == 0, "l.247 r^3 dV/dr")

# --- eta facts l.303-305
eta2 = (1 - y)**2*y**3
ok(simplify(diff((1 - y)*y**R(3, 2), y) - y**R(1, 2)*(R(3, 2) - R(5, 2)*y)) == 0, "l.303 eta_y")
etaf = lambda yy: (1 - yy)*yy**R(3, 2)
ok(etaf(R(1, 16)) == R(15, 1024) and etaf(R(25, 36)) == R(1375, 7776), "l.304 eta(1/16), eta(25/36)")
ok(32*1375**2 > 7776**2, "l.305 32*1375^2 > 7776^2")
ok(simplify(etaf(R(3, 5)) - 6*sqrt(15)/125) == 0 and 6*sqrt(15)/125 < R(18591, 100000), "l.305 max eta")

# --- general weight l.382-386: verify W = eta*G by direct differentiation in r_* with Theta(y), g(y)
Th = Function('Th')(y); gg = Function('gg')(y); Vf = Function('Vf')(y)
eta = (1 - y)*y**R(3, 2)
D = lambda F: -2*eta*diff(F, y)          # d/dr_*
phi_ = Th; q_ = eta*gg
W = -phi_*D(Vf) - R(1, 2)*D(D(D(phi_))) + D(D(q_)) - 2*q_*Vf
h = (R(3, 2) - R(5, 2)*y)*gg + y*(1 - y)*diff(gg, y)
G = 2*Th*diff(Vf, y) + 4*diff(eta*diff(eta*diff(Th, y), y), y) + 4*y*((2 - 3*y)*h + y*(1 - y)*diff(h, y)) - 2*gg*Vf
ok(simplify(W - eta*G) == 0, "l.386 eq:pb-weight-general")
ok(simplify(D(q_) - (-2*(1 - y)*y**2*h)) == 0, "l.383 q' = -2(1-y)y^2 h")
ok(simplify(D(D(q_)) - 4*eta*y*((2 - 3*y)*h + y*(1 - y)*diff(h, y))) == 0, "l.384 q''")

# --- prop morawetz-weight l.398-421
Vab = (1 - y)*(a*y + b*y**2)
Gz = (2*(1 - 2*y)*diff(Vab, y) + 4*diff(eta*diff(eta*diff(1 - 2*y, y), y), y)).subs(y, (1 - z)/2)
Pab = 2 + (b/2 - 6)*z + (2*a + b - 6)*z**2 + (10 - R(3, 2)*b)*z**3
ok(simplify(expand(Gz) - Pab) == 0, "l.398 P_(a,b)")
ok(simplify(diff(eta*diff(eta, y), y) - y*(10*y**2 - 12*y + 3)) == 0, "l.413 eta_y^2+eta eta_yy")
Pl = Pab.subs({a: kap + R(3, 4), b: R(9, 4)})
ok(expand(Pl - (2 - R(39, 8)*z + R(53, 8)*z**3 + (2*kap - R(9, 4))*z**2)) == 0, "l.403 P_l")
P1 = Pl.subs(kap, 3)
p = 15 - 90*y + 189*y**2 - 106*y**3
ok(expand(P1.subs(z, 1 - 2*y) - p/2) == 0, "l.405 P_1 = p/2")
ok(expand(15*(1 - y)*(1 - 3*y)**2 + y*(29*y**2 - 36*y + 15) - p) == 0, "l.407 p certificate")
ok(36**2 - 4*29*15 < 0, "l.420 discriminant 1296-1740")

# --- lemma weight-interval numbers (exact)
Pbar = lambda zz: 2 - R(39, 8)*zz + R(53, 8)*zz**3
ok(Pbar(R(1, 2)) == R(25, 64), "l.460 Pbar(1/2)")
ok(R(8, 243)*R(25, 64) == R(25, 1944), "l.461 A>=25/1944")
Zf = lambda yy: etaf(yy)*(1 - 2*yy)**2
ok(Zf(R(1, 9)) == R(392, 19683) and Zf(R(1, 4)) == R(3, 128), "l.461 Z(3), Z(2)")
ok(etaf(R(100, 289)) == R(189000, 1419857), "l.462 eta(17/10)")
ok(Zf(R(100, 289)) == R(189000, 1419857)*R(89, 289)**2 and Zf(R(100, 289)) > R(12624, 10**6), "l.462 Z(17/10)>0.012624")
ok(Pbar(R(89, 289)) == R(66831535, 96550276), "l.464 Pbar(89/289)")
ok(etaf(R(100, 289))*Pbar(R(89, 289)) > R(9213, 10**5), "l.464 A>0.09213")
ok(Zf(R(25, 64)) == R(238875, 33554432), "l.464 Z(8/5)")
ok(Pbar(R(5, 6)) == R(3061, 1728) and Pbar(R(4, 5)) == R(373, 250) and Pbar(R(7, 9)) > R(13254, 10000), "l.470-472 Pbar values")
ok(R(159, 4)*R(49, 64) - R(39, 4) == R(5295, 256) and R(159, 4)*R(25, 36) - R(39, 4) == R(857, 48), "l.470-471 |dPbar/dy|")
ok(R(159, 4)*R(16, 25) - R(39, 4) == R(1569, 100), "l.472 15.69")
ok(18 - R(12, 11) - R(5295, 256)/R(3061, 1728) > R(52, 10), "l.470 >5.2")
ok(15 - R(10, 9) - R(857, 48)/R(373, 250) > R(19, 10), "l.471 >1.9")
ok(R(27, 2) - R(9, 8) - R(1569, 100)/Pbar(R(7, 9)) > R(53, 100), "l.472 >0.53")
ok(Pbar(R(7, 8)) == R(8899, 4096), "l.473 Pbar(7/8)")
ok(R(53, 8)*R(49, 324) < R(1002, 1000), "l.446 (53/8)(49/324)<1.002")
ok(R(7, 64) + R(147, 2048) == 1 - R(1677, 2048), "l.457 1-e0")
zz = symbols('zz')
Qc = 2 - R(39, 8)*zz + symbols('c')*zz**2
c = symbols('c')
prod = expand((1 - zz/2 - R(3, 2)*zz**2)*Qc)
target = 2 - R(47, 8)*zz + (c - R(9, 16))*zz**2 + R(117, 16)*zz**3 - c*(zz/2 + R(3, 2)*zz**2)*zz**2
ok(expand(prod - target) == 0, "l.455 product expansion")
ok(expand((1 + zz)*(1 - zz)**2*(1 + zz/2) - (1 - zz/2 - R(3, 2)*zz**2 + (zz**3 + zz**4)/2)) == 0, "l.452 eta lower poly")
# vertex
ok(R(47, 8)**2/4 == R(2209, 256) and R(47, 8)*R(7, 32) == R(329, 256), "l.430 vertex and endpoint")
ok(R(47, 16)/R(7, 32) == R(94, 7), "l.458 d>=94/7")

# --- l = 0, prop morawetz-l-zero
gq = (2 + 3*y)/4
hq = (R(3, 2) - R(5, 2)*y)*gq + y*(1 - y)*diff(gq, y)
ok(expand(hq - (6 + 5*y - 21*y**2)/8) == 0, "l.521 h")
ok(expand((2 - 3*y)*hq + y*(1 - y)*diff(hq, y) - (12 - 3*y - 104*y**2 + 105*y**3)/8) == 0, "l.521 (2-3y)h+...")
V0 = (1 - y)*(R(3, 4)*y + R(9, 4)*y**2)
P0y = expand(Pab.subs({a: R(3, 4), b: R(9, 4)}).subs(z, 1 - 2*y))
ok(expand(P0y - (R(3, 2) - 21*y + R(141, 2)*y**2 - 53*y**3)) == 0, "l.522 P_(3/4,9/4) in y")
ok(expand(-2*gq*V0 - (-R(3, 4)*y - R(21, 8)*y**2 + R(27, 8)*y**4)) == 0, "l.523 -2gV")
ok(expand(-2*gq*V0 + R(3, 8)*y*(1 - y)*(2 + 3*y)*(1 + 3*y)) == 0, "l.523 -2gV factored")
Q4 = 149*y**4 - 280*y**3 + 177*y**2 - 42*y + 4
tot = P0y + y*(12 - 3*y - 104*y**2 + 105*y**3)/2 + (-R(3, 4)*y - R(21, 8)*y**2 + R(27, 8)*y**4)
ok(expand(tot - R(3, 8)*Q4) == 0, "l.512 sum = (3/8)Q4")
# direct: G from general formula with Theta=1-2y, g=(2+3y)/4, V0
Gd = (2*(1 - 2*y)*diff(V0, y) + 4*diff(eta*diff(eta*diff(1 - 2*y, y), y), y)
      + 4*y*((2 - 3*y)*hq + y*(1 - y)*diff(hq, y)) - 2*gq*V0)
ok(simplify(Gd - R(3, 8)*Q4) == 0, "l.512 W=(3/8) eta Q4 directly")
ok(expand((2 - R(21, 2)*y + 11*y**2)**2 + y**2*(28*(y - R(7, 8))**2 + R(21, 16)) - Q4) == 0, "l.513 Q4 SOS form")
s = symbols('s')
ok(expand(Q4.subs(y, s + R(1, 5)) - (R(424, 625) - R(4, 125)*s + s**2*(149*s**2 - R(804, 5)*s + R(1119, 25)))) == 0,
   "l.535 Taylor at 1/5")
ok(R(804, 5)**2 - 4*149*R(1119, 25) < 0, "l.537 discriminant")
ok(expand(diff(Q4, y, 2) - (1788*y**2 - 1680*y + 354)) == 0, "l.538 Q4''")
ok(Q4.subs(y, R(1, 16)) == R(131093, 65536), "l.549 Q4(1/16)")
ok(R(3, 8)*R(15, 1024)*R(131093, 65536) == R(5899185, 536870912), "l.515 W(4)")
ok(simplify(diff((1 - y)*y**R(3, 2)*(2 - y), y) - y**R(1, 2)*(3 - R(15, 2)*y + R(7, 2)*y**2)) == 0,
   "l.530 derivative of eta(2-y)")
ok(simplify(diff((1 - y)*y**R(3, 2)*(2 + 3*y), y) - y**R(1, 2)*(3 + R(5, 2)*y - R(21, 2)*y**2)) == 0,
   "l.551 derivative of eta(2+3y)")
ok(simplify(((1 - y)*y**R(3, 2)*(2 + 3*y)/4).subs(y, R(2, 3)) - 2*sqrt(6)/27) == 0, "l.518 max q")
ok(simplify(eta*(14 - 3*y)/4 - (4*eta - eta*gq)) == 0, "l.527 phi'-q")
ok(R(15, 1024)*R(221, 64) == R(3315, 65536), "l.528 m'")

# --- polynomial-weight G (l.617) vs general with Theta(z)
Tz = Function('Tz')(z)
Th_y = Tz.subs(z, 1 - 2*y)
Gpoly_general = 2*Th_y*diff(Vf, y) + 4*diff(eta*diff(eta*diff(Th_y, y), y), y)
T1 = diff(Tz, z).subs(z, 1 - 2*y); T2 = diff(Tz, z, 2).subs(z, 1 - 2*y); T3 = diff(Tz, z, 3).subs(z, 1 - 2*y)
Gpoly = (2*Th_y*diff(Vf, y) - 8*y*(10*y**2 - 12*y + 3)*T1 + 24*(1 - y)*y**2*(3 - 5*y)*T2
         - 32*(1 - y)**2*y**3*T3)
ok(simplify((Gpoly_general - Gpoly).doit()) == 0, "l.617 eq:pb-weight-poly Theta-terms")

# --- Theta_T q max
ok(simplify(diff(R(1, 2)*(1 - y)*y**R(5, 2), y) - R(1, 4)*y**R(3, 2)*(5 - 7*y)) == 0, "l.679 q' for Theta_T")

# --- row T1, T3 (l.1115, 1128)
def Gfull(Theta, gfun, Vfun):
    hh = (R(3, 2) - R(5, 2)*y)*gfun + y*(1 - y)*diff(gfun, y)
    return (2*Theta*diff(Vfun, y) + 4*diff(eta*diff(eta*diff(Theta, y), y), y)
            + 4*y*((2 - 3*y)*hh + y*(1 - y)*diff(hh, y)) - 2*gfun*Vfun)
VT1 = (1 - y)*(R(15, 4)*y - R(7, 4)*y**2)
PiT1 = R(15, 2) - 61*y + 188*y**2 - R(728, 3)*y**3 + R(665, 6)*y**4
ok(simplify(Gfull(1 - 2*y, R(5, 3)*y, VT1) - PiT1) == 0, "l.1115 Pi for row T1")
p5 = 5; H5 = 5 + 6*y
QS5 = 1296*y**3 + (624*p5 - 144)*y**2 + 36*p5*(p5 - 12)*y + 16*p5**3 + 60*p5**2
VS2 = (1 - y)*y*QS5/(16*H5**2)
PiT3 = (8750 - 52800*y - 52305*y**2 + 661453*y**3 + 1153253*y**4 - 668761*y**5 - 2258994*y**6 - 1768052*y**7
        - 1623176*y**8 + 831312*y**9 + 3571104*y**10 + 2896704*y**11 + 777600*y**12)
DT3 = 4*(1 + 2*y)**4*(5 + 6*y)**3
GT3 = Gfull((1 - 4*y)/(1 + 2*y), y*(1 + y)/2, VS2)
ok(simplify(GT3 - PiT3/DT3) == 0, "l.1128 Pi for row T3")
ok(expand(QS5 - (1296*y**3 + 2976*y**2 - 1260*y + 3500)) == 0, "l.1148 Q_S at p=5")
ok(simplify(diff((1 - 4*y)/(1 + 2*y), y) + 6/(1 + 2*y)**2) == 0, "l.1125 phi'=12 eta/(1+2y)^2")
ok(expand(y*(1 + y)*(1 + 2*y)**2 - (y + 5*y**2 + 8*y**3 + 4*y**4)) == 0, "l.1136 quartic")
# T1 max of phi'-2q : root of 35y^2-55y+18
ok(simplify(diff((1 - y)*y**R(3, 2)*(6 - 5*y), y)/y**R(1, 2) - (R(1, 2))*(35*y**2 - 55*y + 18)) == 0,
   "l.1121 35y^2-55y+18")
# T3 max of 12 eta/(1+2y)^2: root of 2y^2+7y-3
num = together(diff(12*(1 - y)*y**R(3, 2)/(1 + 2*y)**2, y))
ok(simplify(diff(12*(1 - y)*y**R(3, 2)/(1 + 2*y)**2, y)*(1 + 2*y)**3/y**R(1, 2) - (-6)*(2*y**2 + 7*y - 3)) == 0,
   "l.1139 2y^2+7y-3")

# --- band-weight-z (l.1246-1248)
Xi = (1 + z)**2*(1 - z)**3
ok(expand(diff(Xi, z) + (1 + z)*(1 - z)**2*(1 + 5*z)) == 0, "l.1248 Xi_z")
ok(expand(diff(Xi, z, 2) - 4*(1 - z)*(5*z**2 + 2*z - 1)) == 0, "l.1248 Xi_zz")
ok(expand(eta2.subs(y, (1 - z)/2) - Xi/32) == 0, "l.1254 eta^2 = Xi/32")
Gz_general = (2*Th_y*diff((1 - y)*(a*y + b*y**2), y) + 4*diff(eta*diff(eta*diff(Th_y, y), y), y))
Gz_form = (2*Tz*(a*z + (b/4)*(1 - z)*(1 + 3*z)) - R(1, 2)*diff(Xi, z, 2)*diff(Tz, z) - R(3, 2)*diff(Xi, z)*diff(Tz, z, 2)
           - Xi*diff(Tz, z, 3)).subs(z, 1 - 2*y)
ok(simplify((Gz_general - Gz_form).doit()) == 0, "l.1246 eq:band-weight-z")

# --- band algebraic weight (l.1297-1305)
sx = 1 + x**2
zx = x/nu
Rnu = (R(9, 16)*(1 - zx)*(1 + 3*zx)*x*sx**3 + nu*(1 - zx)*(1 - 2*zx - 5*zx**2)*sx**2
       - R(9, 4)*nu**2*(1 + zx)*(1 - zx)**2*(1 + 5*zx)*x*sx + (nu**3/2)*(3 - 12*x**2)*(1 + zx)**2*(1 - zx)**3)
ThetaNu = x/sqrt(sx)
Gband = (2*ThetaNu*(a*z + R(9, 16)*(1 - z)*(1 + 3*z)) - R(1, 2)*diff(Xi, z, 2)*nu/sx**R(3, 2)
         - R(3, 2)*diff(Xi, z)*(-3*nu**2*x/sx**R(5, 2)) - Xi*nu**3*(12*x**2 - 3)/sx**R(7, 2)).subs(z, x/nu)
ok(simplify(Gband - 2*sx**R(-7, 2)*((a/nu)*x**2*sx**3 + Rnu)) == 0, "l.1297 G = 2 s^-7/2 ((a/nu)x^2 s^3 + R_nu)")
# check Theta_nu derivatives
Phi = lambda X: X/sqrt(1 + X**2)
Xs = symbols('Xs')
ok(simplify(diff(Phi(Xs), Xs, 3) - (12*Xs**2 - 3)*(1 + Xs**2)**R(-7, 2)) == 0, "l.1292 Phi'''")
Rexp = (nu**3*(R(3, 2) - 6*x**2) + R(15, 4)*nu**2*(x**3 - x) + nu*(4*x**4 - 10*x**2 + 1)
        + R(1, 16)*(9*x**7 + 3*x**5 + 195*x**3 - 39*x) + (1/(8*nu))*(9*x**8 + 27*x**6 + 63*x**4 - 15*x**2)
        - (1/(16*nu**2))*(27*x**9 + 85*x**7 + 125*x**5 - 53*x**3))
ok(simplify(expand(Rnu - Rexp)) == 0, "l.1303 eq:band-r-expanded")
# e_k of band-positivity
Anu = 6*nu**4 + R(17, 2)*nu**3
Qcal = expand((Rexp + (Anu/nu)*x**2*sx**3)/nu**3 - 1)
Qmu = expand(Qcal.subs(nu, 1/mu))
e = [R(1, 2) + 18*x**4 + 18*x**6 + 6*x**8,
     -R(15, 4)*x + R(17, 2)*x**2 + R(15, 4)*x**3 + R(51, 2)*(x**4 + x**6) + R(17, 2)*x**8,
     1 - 10*x**2 + 4*x**4,
     R(1, 16)*(-39*x + 195*x**3 + 3*x**5 + 9*x**7),
     R(1, 8)*(-15*x**2 + 63*x**4 + 27*x**6 + 9*x**8),
     R(1, 16)*(53*x**3 - 125*x**5 - 85*x**7 - 27*x**9)]
ok(expand(Qmu - sum(mu**k*e[k] for k in range(6))) == 0, "l.1320 e_0..e_5")
b1 = R(15, 4)*mu + R(39, 16)*mu**3
b2 = R(17, 2)*mu - 10*mu**2 - R(15, 8)*mu**4 - R(23, 2)*mu**5
ok(b1.subs(mu, R(1, 2)) == R(279, 128), "l.1334 beta1(1/2)")
ok(b2.subs(mu, R(1, 12)) > R(6387, 10000) and b2.subs(mu, R(1, 2)) > R(6387, 10000), "l.1335 beta2 min > 0.6387")
g0 = R(1, 2) + R(1, 144) - R(9, 128)
ok(g0 > R(4366, 10000) and R(279, 128)**2 < R(47512, 10000) and 4*R(4366, 10000)*R(28887, 10000) > R(50448, 10000),
   "l.1336-1337 gamma0, discriminant")
b3 = 10*mu**2 + R(207, 16)*mu**3 + R(15, 8)*mu**4 + R(53, 16)*mu**5 - R(17, 2)*mu
ok(b3.subs(mu, R(1, 2)) == R(45, 512) and b3.subs(mu, R(1, 12)) < 0, "l.1343 beta3")
ok(R(1, 2) - R(39, 64) == -R(7, 64) and -R(5, 2) - R(15, 128) - R(195, 64) - R(53, 256) == -R(1503, 256)
   and 18 - R(3, 64) - R(125, 256) == 18 - R(137, 256) and 18 - R(9, 64) - R(85, 256) == 18 - R(121, 256),
   "l.1356 coefficient sums")
# k'(u)
uu, al = symbols('uu alpha', positive=True)
k = al*uu*(1 + uu)**R(-1, 2) + nu**3*(1 + uu)**R(-7, 2)
ok(simplify(diff(k, uu) - (1 + uu)**R(-9, 2)*(al*(1 + uu)**3*(1 + uu/2) - R(7, 2)*nu**3)) == 0, "l.1379 k'(u)")
# (log h_nu)''
hnu = (1 + z)*(1 - z)**R(3, 2)*z**2*(1 + nu**2*z**2)**R(-1, 2)
zeta = nu**2*z**2
ok(simplify(diff(log(hnu), z, 2) - (-1/(1 + z)**2 - R(3, 2)/(1 - z)**2 - 2/z**2 + nu**2*(zeta - 1)/(1 + zeta)**2)) == 0,
   "l.1387 (log h)''")
ok(R(15, 1024)*R(49, 64) == R(735, 65536), "l.1368 h_nu(7/8) numerator")
# d log phi'/dy (l.1393)
phip = 4*nu*eta*(1 + nu**2*(1 - 2*y)**2)**R(-3, 2)
ok(simplify(diff(log(phip), y) - (R(3, 2)/y - 1/(1 - y) + 6*nu**2*(1 - 2*y)/(1 + nu**2*(1 - 2*y)**2))) == 0,
   "l.1393 dlog phi'/dy")

# --- l.1424: a > 4 sigma^2 - 2 sigma - 4/3
ok(-R(25, 12) + R(3, 4) == -R(4, 3), "l.1424 -25/12+3/4")
print("done")
