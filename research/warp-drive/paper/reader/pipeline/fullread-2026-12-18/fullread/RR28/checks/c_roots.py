# Check of the computations in the lemma "Roots from box^C below 2" (chapter 33, file 41).
# Uses the matrix hN_l(iota) of eq:s14-nl and C(iota) of eq:s14-c0 at v = 1/2, exact rationals.
import sympy as sp
i, h, e, k = sp.symbols('iota h e kappa')
v = sp.Rational(1, 2)
M = sp.Matrix([
    [h*(k - i**2 + 2*i) - 2*v*(i - 2), 2*(i - 2), 2*k],
    [2*e*(i + 1), h*(k + 3 - i**2 + 2*i) + 2*e*v*(i + 1) - 4*v*(i - 2), -2*k*(h + v)],
    [-2*e, -2*(e*v + h), h*(k - 1 - i**2 + 2*i) - 2*v*(i - 3)]])
P = sp.expand(M.det())
C = -h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1 + v**2) - 8*v**2)*i \
    + 6*h*v + 4*e*(1 + v**2) + 16*v**2
M0 = M[:2, :2].subs(k, 0)
print("P_0 = -(i-2)C :", sp.simplify(M0.det() + (i - 2)*C) == 0)
print("C(2) - 3(h+2h^2+5e+2eh) =", sp.expand(C.subs(i, 2) - 3*(h + 2*h**2 + 5*e + 2*e*h)))
print("C(3) - (-2+20e-6h+12eh) =", sp.expand(C.subs(i, 3) - (-2 + 20*e - 6*h + 12*e*h)))
P1 = P.subs(k, 3)
print("P_1(2) =", sp.expand(P1.subs(i, 2)))
P13 = sp.expand(P1.subs(i, 3))
P152 = sp.expand(P1.subs(i, sp.Rational(5, 2)))
print("P_1(3) - stated =", sp.expand(P13 - (-9*e + (4 - 10*e)*h + 15*h**2)))
stated = sp.Rational(1, 4) - 71*e/8 + (sp.Rational(21, 16) - 83*e/4)*h - (sp.Rational(55, 16) + 189*e/32)*h**2 \
    - 945*h**3/64
print("P_1(5/2) - stated =", sp.expand(P152 - stated))
Pt = sp.cancel(P1/(i - 2))
f1 = -3*e*(k + 5) - h*(k + 3 + 21*e*k - 9*e) - h**2*((4 - e)*k**2 - (1 - 9*e)*k + 3 - 6*e) - 6*h**3*(k**2 - 1)
print("Ptilde(2) - f1(kappa=3) =", sp.expand(Pt.subs(i, 2) - f1.subs(k, 3)))
E = sp.Rational(1, 102400)
H = sp.Rational(1, 10**6)
# inequalities, h in (0, 1e-6]: check the bounds used
print("9e =", sp.N(9*E), " 9e > 8.7e-5:", 9*E > sp.Rational(87, 10**6), " 4h+15h^2 at h=1e-6:", sp.N(4*H + 15*H**2))
print("1/4-71e/8 =", sp.N(sp.Rational(1, 4) - 71*E/8), "> 0.24:", sp.Rational(1, 4) - 71*E/8 > sp.Rational(24, 100))
print("21/16-83e/4 > 0:", sp.Rational(21, 16) - 83*E/4 > 0)
print("(55/16+189e/32)h^2+945h^3/64 at h=1e-6:", sp.N((sp.Rational(55, 16) + 189*E/32)*H**2 + 945*H**3/64))
print("20e+12eh < 1:", 20*E + 12*E*H < 1)
# interval checks over h in (0,1e-6] via monotone bounds: P_1(3) <= -9e + 4h + 15h^2 (as -10eh<0)
hh = sp.symbols('hh', positive=True)
print("max over h of P_1(3) bound:", sp.N((-9*E + 4*H + 15*H**2)))
# sign checks at a few h
for hv in [sp.Rational(1, 10**12), sp.Rational(1, 10**9), H]:
    vals = [sp.N(P1.subs({e: E, h: hv, i: x})) for x in [2, sp.Rational(5, 2), 3]]
    pt = [sp.N(Pt.subs({e: E, h: hv, i: x})) for x in [2, sp.Rational(5, 2), 3]]
    c23 = [sp.N(C.subs({e: E, h: hv, i: x})) for x in [2, 3]]
    print("h=", hv, " P1(2,5/2,3)=", vals, " Ptilde=", pt, " C(2),C(3)=", c23)
# real roots of P1 above 2 at h=1e-6, and of C
for hv in [H, sp.Rational(1, 10**8)]:
    pr = sp.Poly(P1.subs({e: E, h: hv}), i).nroots(n=30, maxsteps=200)
    print("roots P_1 at h=", hv, [r for r in pr if abs(sp.im(r)) < 1e-20 and sp.re(r) > 1.9])
    cr = sp.Poly(C.subs({e: E, h: hv}), i).nroots(n=30, maxsteps=200)
    print("roots C at h=", hv, [r for r in cr if abs(sp.im(r)) < 1e-20])
    P2 = sp.Poly(P.subs({k: 8, e: E, h: hv}), i).nroots(n=30, maxsteps=200)
    print("roots P_2 near 2:", [r for r in P2 if abs(r - 2) < 0.1], " 40h/13 =", sp.N(40*hv/13))
