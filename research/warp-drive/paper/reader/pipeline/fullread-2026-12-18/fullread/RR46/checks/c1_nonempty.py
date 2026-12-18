#!/usr/bin/env python3
"""RR46 check 1: the numbers of the explicit Tangherlini family (eq:vlasov-witness) and of
prop:vlasov-nonempty, 82-vlasov.md lines 1699-1790.

Tools: sympy (exact symbolic identities), python-flint arb (rigorous interval bounds for every
decimal inequality), mpmath (orientation: a grid of the mixed derivative d beta0 / d alpha and a few
rays integrated numerically).  Run: python3 c1_nonempty.py   (exit 1 on any failure)
"""
import sys
import sympy as sp
import flint
from flint import arb
import mpmath as mp

flint.ctx.prec = 200
fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


def A(s):
    return arb(s)


# ---------- exact symbolic identities ----------
r, k, s = sp.symbols('r k s', positive=True)
f = 1 - 1/r**2
m = 1/r**2
w = sp.sqrt(1 - f*k**2/r**2)
# eikonal: u_t = -1, u_r = w/f, u_theta = k ; g3 = -f dt^2 + dr^2/f + r^2 dth^2
eik = -1/f + f*(w/f)**2 + k**2/r**2
ok("eikonal identity -u_t^2/f + f u_r^2 + u_th^2/r^2 = 0", sp.simplify(eik) == 0)
# kappa' = m/f equals d/dr (r* - r) with r*' = 1/f
ok("kappa' = m/f = 1/f - 1", sp.simplify(m/f - (1/f - 1)) == 0)
# d tau/dt = 1 + kappa' dr/dt with dr/dt = w f  ->  1 + m w
ok("dtau/dt = 1 + m w", sp.simplify(1 + (m/f)*(w*f) - (1 + m*w)) == 0)
# derivative of f k^2 / r^2
d = sp.diff(f*k**2/r**2, r)
ok("d/dr (f k^2/r^2) = 2k^2(2-r^2)/r^5", sp.simplify(d - 2*k**2*(2 - r**2)/r**5) == 0)
# f/r^2 maximum 1/4 at r^2 = 2
g = (r**2 - 1)/r**4
crit = sp.solve(sp.diff(g, r), r)
ok("f/r^2 has its only critical point r = sqrt2 with value 1/4",
   crit == [sp.sqrt(2)] and sp.simplify(g.subs(r, sp.sqrt(2)) - sp.Rational(1, 4)) == 0)
# T(r,k) and its k-derivative
T = k*f*sp.sqrt(1 + m)/(r*(m + w))
dT = sp.diff(T, k)
claimed = (f*sp.sqrt(1 + m)/r)*((m + w) + f*k**2/(r**2*w))/(m + w)**2
# sympy does not close this radical identity by simplify; check it with w as an independent symbol
# subject to w^2 = 1 - f k^2/r^2 (so dw/dk = -f k/(r^2 w)), then also at sample points
W = sp.symbols('W', positive=True)
Tw = k*f*sp.sqrt(1 + m)/(r*(m + W))
dTw = sp.diff(Tw, k) + sp.diff(Tw, W)*(-f*k/(r**2*W))
clw = (f*sp.sqrt(1 + m)/r)*((m + W) + f*k**2/(r**2*W))/(m + W)**2
ok("d_k T formula (chain rule with d_k w = -f k/(r^2 w))", sp.simplify(dTw - clw) == 0)
ok("d_k w = -f k/(r^2 w)", sp.simplify(sp.diff(w, k) + f*k/(r**2*w)) == 0)
pts = [(sp.Rational(264, 100) + sp.Rational(i, 17), sp.Rational(j, 7) - 1) for i in range(5) for j in range(1, 12)]
ok("d_k T formula at 55 sample points (40 digits)",
   all(abs(sp.N((dT - claimed).subs({r: a, k: b}), 40)) < 1e-35 for a, b in pts))
# lower bound f/(r(1+m)) = (r^2-1)/(r(r^2+1))
ok("f/(r(1+m)) = (r^2-1)/(r(r^2+1))", sp.simplify(f/(r*(1 + m)) - (r**2 - 1)/(r*(r**2 + 1))) == 0)
h = (r**2 - 1)/(r*(r**2 + 1))
num = sp.factor(sp.numer(sp.together(sp.diff(h, r))))
ok("h' has numerator -r^4 + 4 r^2 + 1 (up to sign convention)",
   sp.expand(num - (-r**4 + 4*r**2 + 1)) == 0 or sp.expand(num + (-r**4 + 4*r**2 + 1)) == 0)
ok("h' < 0 for r^2 > 2 + sqrt5 (root of -r^4+4r^2+1)",
   sp.simplify((-r**4 + 4*r**2 + 1).subs(r**2, 2 + sp.sqrt(5))) == 0)
# mean curvature of spheres in gamma = (1 + 1/r^2) dr^2 + r^2 dOmega^2
H = 3/(r*sp.sqrt(1 + 1/r**2))
ok("mean curvature 3/(r^2+1)^(1/2)", sp.simplify(H - 3/sp.sqrt(r**2 + 1)) == 0)

# ---------- rigorous decimal inequalities (arb) ----------
ok("9 sin^2 0.7 < 3.74 < 4", (9*A('0.7').sin()**2 < A('3.74')) and A('3.74') < 4)
ok("3 sin 0.6 < 1.7", 3*A('0.6').sin() < A('1.7'))
ok("2.89/6.9696 < 0.42", A('2.89')/A('6.9696') < A('0.42'))
ok("6.9696 = 2.64^2", A('2.64')**2 == A('6.9696') or abs(A('2.64')**2 - A('6.9696')) < A('1e-40'))
ok("w > sqrt(0.58) > 0.76", A('0.58').sqrt() > A('0.76'))
ok("f >= 1 - 1/6.9696 > 0.856", 1 - 1/A('6.9696') > A('0.856'))
ok("m <= 1/6.9696 < 0.1435", 1/A('6.9696') < A('0.1435'))
ok("0.856*0.76/1.1435 > 0.56", A('0.856')*A('0.76')/A('1.1435') > A('0.56'))
hmin = (A('3.36')**2 - 1)/(A('3.36')*(A('3.36')**2 + 1))
print("   h(3.36) =", hmin.str(10))
ok("h(3.36) > 0.249 (tight)", hmin > A('0.249'))
ok("2.64^2 > 2 + sqrt5 (interval lies where h decreases)", A('2.64')**2 > 2 + A(5).sqrt())
ok("sqrt(1.1435) <= 1.0694", A('1.1435').sqrt() < A('1.0694'))
ok("m > 1/3.36^2 > 0.0885", 1/A('3.36')**2 > A('0.0885'))
Tb = A('1.7')*A('1.0694')/(A('2.64')*(A('0.0885') + A('0.76')))
print("   |T| bound =", Tb.str(10))
ok("1.7*1.0694/(2.64*0.8485) < 0.82", Tb < A('0.82'))
ok("1/(1 + 0.82^2) > 0.59", 1/(1 + A('0.82')**2) > A('0.59'))
ok("3 cos 0.6 > 2.47", 3*A('0.6').cos() > A('2.47'))
ok("0.59*0.249*2.47 > 0.36", A('0.59')*A('0.249')*A('2.47') > A('0.36'))
ok("6.36/2.56 < 2.49", A('6.36')/A('2.56') < A('2.49'))
ok("2.64 + 0.56*2.49 = 4.0344", abs(A('2.64') + A('0.56')*A('2.49') - A('4.0344')) < A('1e-40'))
I = A('1.7')/A('0.56')*(1/A('2.64') - 1/A('4.0344'))
print("   drift bound =", I.str(10))
ok("(1.7/0.56)(1/2.64 - 1/4.0344) < 0.3975 (tight)", I < A('0.3975'))
ok("pi/4 - 0.18 - 0.3975 > 0.2078", arb.pi()/4 - A('0.18') - A('0.3975') > A('0.2078'))
ok("2.64 sin 0.2078 > 0.54", A('2.64')*A('0.2078').sin() > A('0.54'))
ok("b(tau) = 9 - 2 tau: V + 1 - tau + (tau_end - tau) with V=5, tau_end=3", 5 + 1 + 3 == 9)
ok("b - a >= 3 - 4/5 = 11/5", sp.Rational(3) - sp.Rational(4, 5) == sp.Rational(11, 5))
ok("1 - 1/a^2 = -9/16 at a = 4/5", 1 - 1/sp.Rational(4, 5)**2 == sp.Rational(-9, 16))
ok("21 - 2i > (9 - i) + 3/2 for i <= 9; 20 > 9 + 3/2",
   all(21 - 2*i > (9 - i) + 1.5 for i in range(1, 10)) and 20 > 10.5)
# the tubes stay in |theta - pi/4| <= 0.18 + 0.3975 = 0.5775 < 0.6 (used for the repair of RR46-m1)
ok("0.18 + 0.3975 < 0.6 and pi/4 - 0.6 > 0.1", A('0.5775') < A('0.6') and arb.pi()/4 - A('0.6') > A('0.1'))

# ---------- orientation (mpmath): grid of d beta0/d alpha and rays ----------
mp.mp.dps = 30


def beta0(rr, al):
    kk = 3*mp.sin(al)
    ff = 1 - 1/rr**2
    mm = 1/rr**2
    ww = mp.sqrt(1 - ff*kk**2/rr**2)
    return mp.atan(kk*ff*mp.sqrt(1 + mm)/(rr*(mm + ww)))


mins = mp.inf
for i in range(13):
    rr = mp.mpf('2.64') + mp.mpf('0.72')*i/12
    for j in range(25):
        al = mp.mpf('-0.6') + mp.mpf('1.2')*j/24
        dv = mp.diff(lambda a: beta0(rr, a), al)
        mins = min(mins, dv)
print("   grid min of d beta0/d alpha over r in [2.64,3.36], |alpha| <= 0.6:", mp.nstr(mins, 6))
ok("grid min of d beta0/d alpha >= 0.36", mins >= mp.mpf('0.36'))


def rhs(t, y, al):
    rr = y[0]
    kk = 3*mp.sin(al)
    ff = 1 - 1/rr**2
    mm = 1/rr**2
    ww = mp.sqrt(1 - ff*kk**2/rr**2)
    return [ff*ww/(1 + mm*ww), ff*kk/(rr**2*(1 + mm*ww))]


worst = 0
for r0 in ('2.64', '3.0', '3.36'):
    for al in ('-0.6', '0', '0.6'):
        sol = mp.odefun(lambda t, y: rhs(t, y, mp.mpf(al)), 0, [mp.mpf(r0), mp.pi/4])
        tau = mp.mpf(0)
        while True:
            tau += mp.mpf('0.05')
            rr, th = sol(tau)
            if rr > 9 - 2*tau:
                break
            worst = max(worst, abs(th - mp.pi/4))
            assert rr >= mp.mpf('2.64') + mp.mpf('0.56')*tau - mp.mpf('1e-20')
print("   largest |theta - theta0| on sampled rays while in Omega:", mp.nstr(worst, 6))
ok("sampled rays drift < 0.3975", worst < mp.mpf('0.3975'))

print("\nfailures:", fails if fails else "none")
sys.exit(1 if fails else 0)
