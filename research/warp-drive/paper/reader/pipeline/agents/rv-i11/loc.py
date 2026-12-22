import sympy as sp
i, k, h, e, v = sp.symbols('iota kappa h e v')
M = sp.Matrix([
 [h*(k - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*k],
 [2*e*(i+1), h*(k+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*k*(h+v)],
 [-2*e, -2*(e*v+h), h*(k-1-i**2+2*i) - 2*v*(i-3)]])
P = sp.expand(M.det().subs(v, sp.Rational(1,2)))
E = sp.Rational(1,102400)
C = (-h**2*i**3 + h*(2*h+e-3)*i**2 + (3*h**2+e*h+6*h+5*e-2)*i + 3*h + 5*e + 4)
print("C(2) =", sp.factor(sp.expand(C.subs(i,2))), "; C(3) =", sp.expand(C.subs(i,3)))
P1 = P.subs(k,3)
print("P1(3) =", sp.expand(P1.subs(i,3)))
print("P1(5/2) =", sp.expand(P1.subs(i,sp.Rational(5,2))))
P3 = P.subs(k,15)
print("P3(2) =", sp.factor(sp.expand(P3.subs(i,2))))
P3b = sp.expand(P3.subs(i, 2+10*h))
print("P3(2+10h) =", sp.collect(P3b, h))
# numeric roots at h=1e-6 and 1e-9
for hv in [sp.Rational(1,10**6), sp.Rational(1,10**9)]:
    print("h=",hv)
    Cn = sp.Poly(C.subs({e:E,h:hv}), i); print(" C roots:", [sp.N(r,15) for r in Cn.nroots(n=30)])
    for l in [1,2,3]:
        Pl = sp.Poly(P.subs({e:E,h:hv,k:l*(l+2)}), i)
        print(" l=",l, [sp.N(r,15) for r in Pl.nroots(n=40, maxsteps=200) if sp.re(r) > 1.9])
