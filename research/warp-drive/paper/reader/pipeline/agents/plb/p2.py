from sympy import *
h,xi,e,k,w,iota,v = symbols('h xi e kappa w iota v')
# f_j from eq:s14-f-two
f0 = h*k*(k-3)*(3*e-(1-e)*h+(k+1)*h**2)
f1 = -3*e*(k+5) - h*(k+3+21*e*k-9*e) - h**2*((4-e)*k**2-(1-9*e)*k+3-6*e) - 6*h**3*(k**2-1)
f2 = 2+10*e + h*(5*k+7-9*e*k+36*e) + h**2*(16*k+7-8*e*k+17*e) - h**3*(3*k**2-12*k-11)
f3 = -2+5*e - h*(7-29*e) + h**2*(8*k-9-2*e*k+17*e) + 12*h**3*k
f4 = -h*(5-6*e) - h**2*(15-7*e) + h**3*(3*k-10)
f5 = -h**2*(4-e) - 6*h**3
f6 = -h**3
fs=[f0,f1,f2,f3,f4,f5,f6]
Pw = sum(f*w**j for j,f in enumerate(fs))
# direct determinant from eq:s14-nl at v=1/2
vv=Rational(1,2)
M = Matrix([[h*(k-iota**2+2*iota)-2*vv*(iota-2), 2*(iota-2), 2*k],
            [2*e*(iota+1), h*(k+3-iota**2+2*iota)+2*e*vv*(iota+1)-4*vv*(iota-2), -2*k*(h+vv)],
            [-2*e, -2*(e*vv+h), h*(k-1-iota**2+2*iota)-2*vv*(iota-3)]])
D = expand(M.det())
print("f_j agree with det:", expand(D.subs(iota,2+w)-Pw)==0)
P2 = expand(Pw.subs(k,8).subs(w,h*xi))
poly = Poly(P2, h)
pj = {m[0]:factor(c) for m,c in zip(poly.monoms(), poly.coeffs())}
for j in sorted(pj): print(j, expand(pj[j]))
# P-LB's p_j
plb = {1: -3*e*(13*xi-40),
 2: (2+10*e)*xi**2-(11+159*e)*xi-40*(1-e),
 3: (5*e-2)*xi**3+(47-36*e)*xi**2-(251+2*e)*xi+360,
 4: xi*((29*e-7)*xi**2+(135-47*e)*xi-378),
 5: xi**2*((6*e-5)*xi**2+(e+55)*xi-85),
 6: xi**3*((7*e-15)*xi+96),
 7: xi**4*((e-4)*xi+14),
 8: -6*xi**5, 9: -xi**6}
ok=True
for j in range(0,12):
    a = expand(pj.get(j,0)); b = expand(plb.get(j,0))
    if expand(a-b)!=0: ok=False; print("MISMATCH", j, a, b)
print("p_j match:", ok)
# f0, f1 at kappa=8
print(factor(f0.subs(k,8)), expand(f1.subs(k,8)), expand(f2.subs(k,8).subs(h,0)))
