from sympy import *
i, h, e, k, w = symbols('iota h e kappa w')
v = Rational(1, 2)
M = Matrix([
    [h*(k - i**2 + 2*i) - 2*v*(i - 2), 2*(i - 2), 2*k],
    [2*e*(i + 1), h*(k + 3 - i**2 + 2*i) + 2*e*v*(i + 1) - 4*v*(i - 2), -2*k*(h + v)],
    [-2*e, -2*(e*v + h), h*(k - 1 - i**2 + 2*i) - 2*v*(i - 3)],
])
P = expand(M.det())
M0 = M[:2, :2].subs(k, 0)
P0 = expand(M0.det())
C = -h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1 + v**2) - 8*v**2)*i \
    + 6*h*v + 4*e*(1 + v**2) + 16*v**2
print("P0 + (i-2)C =", simplify(P0 + (i - 2)*C))
print("C(2) =", factor(expand(C.subs(i, 2))))
print("C(3) =", expand(C.subs(i, 3)))
# f-two check
f0 = h*k*(k - 3)*(3*e - (1 - e)*h + (k + 1)*h**2)
f1 = -3*e*(k + 5) - h*(k + 3 + 21*e*k - 9*e) - h**2*((4 - e)*k**2 - (1 - 9*e)*k + 3 - 6*e) - 6*h**3*(k**2 - 1)
f2 = 2 + 10*e + h*(5*k + 7 - 9*e*k + 36*e) + h**2*(16*k + 7 - 8*e*k + 17*e) - h**3*(3*k**2 - 12*k - 11)
f3 = -2 + 5*e - h*(7 - 29*e) + h**2*(8*k - 9 - 2*e*k + 17*e) + 12*h**3*k
f4 = -h*(5 - 6*e) - h**2*(15 - 7*e) + h**3*(3*k - 10)
f5 = -h**2*(4 - e) - 6*h**3
f6 = -h**3
Pf = f0 + f1*w + f2*w**2 + f3*w**3 + f4*w**4 + f5*w**5 + f6*w**6
print("f-two vs det:", expand(P.subs(i, 2 + w) - Pf))
P1 = expand(P.subs(k, 3))
print("P1(2) =", P1.subs(i, 2))
P1t = cancel(P1/(i - 2))
print("P1t(2) =", expand(P1t.subs(i, 2)), " f1 at k=3:", expand(f1.subs(k, 3)))
print("P1(3) =", expand(P1.subs(i, 3)))
print("P1(5/2) =", expand(P1.subs(i, Rational(5, 2))))
P3 = expand(P.subs(k, 15))
print("P3(2) =", factor(expand(P3.subs(i, 2))))
q = expand(P3.subs(i, 2 + 10*h))
print("P3(2+10h) =", collect(q, h))
P2 = expand(P.subs(k, 8))
print("P2(2) =", factor(expand(P2.subs(i, 2))))
ev = Rational(1, 102400)
# numeric checks at h in a range
for hv in [Rational(1, 10**6), Rational(1, 10**7), Rational(1, 10**9), Rational(1, 10**12)]:
    sub = {e: ev, h: hv}
    print(hv, "C2", N(C.subs(i, 2).subs(sub)), "C3", N(C.subs(i, 3).subs(sub)),
          "P1(3)", N(P1.subs(i, 3).subs(sub)), "P1(5/2)", N(P1.subs(i, Rational(5, 2)).subs(sub)),
          "P1t(2)", N(P1t.subs(i, 2).subs(sub)))
    rC = [N(r, 15) for r in Poly(C.subs(sub), i).nroots(n=30)]
    rP1 = [N(r, 15) for r in Poly(P1t.subs(sub), i).nroots(n=30)]
    print("  roots C:", rC)
    print("  roots P1t:", rP1)
