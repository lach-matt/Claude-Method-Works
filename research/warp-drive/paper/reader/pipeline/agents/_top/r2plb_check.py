import sympy as sp
from fractions import Fraction as F
h,e,xi,w,k=sp.symbols('h e xi w kappa')
f=[k*h*(k-3)*(3*e-(1-e)*h+(k+1)*h**2),
 -3*e*(k+5)-h*(k+3+21*e*k-9*e)-h**2*((4-e)*k**2-(1-9*e)*k+3-6*e)-6*h**3*(k**2-1),
 2+10*e+h*(5*k+7-9*e*k+36*e)+h**2*(16*k+7-8*e*k+17*e)-h**3*(3*k**2-12*k-11),
 -2+5*e-h*(7-29*e)+h**2*(8*k-9-2*e*k+17*e)+12*h**3*k,
 -h*(5-6*e)-h**2*(15-7*e)+h**3*(3*k-10),
 -h**2*(4-e)-6*h**3,
 -h**3]
P=sp.expand(sum(f[j]*(h*xi)**j for j in range(7)).subs(k,8))
p={1:-3*e*(13*xi-40),2:(2+10*e)*xi**2-(11+159*e)*xi-40*(1-e),
 3:(5*e-2)*xi**3+(47-36*e)*xi**2-(251+2*e)*xi+360,
 4:xi*((29*e-7)*xi**2+(135-47*e)*xi-378),
 5:xi**2*((6*e-5)*xi**2+(e+55)*xi-85),
 6:xi**3*((7*e-15)*xi+96),7:xi**4*((e-4)*xi+14),8:-6*xi**5,9:-xi**6}
Q=sp.Poly(P,h)
for j in range(0,10):
    c=sp.expand(Q.coeff_monomial(h**j))
    print(j, sp.simplify(c-sp.expand(p.get(j,0)))==0)
# majorants: coefficient max modulus over e in [0,1e-5], power at xi=40/13
X=sp.Rational(40,13)
def maj(pj):
    pe=sp.Poly(sp.expand(pj),xi)
    tot=0
    for (deg,),c in pe.terms():
        c=sp.Poly(c,e) if c.has(e) else None
        cc=sp.expand(pe.coeff_monomial(xi**deg))
        v=max(abs(cc.subs(e,0)),abs(cc.subs(e,sp.Rational(1,100000))))  # linear in e: max at endpoints
        tot+=v*X**deg
    return tot
bounds={3:1636,4:2646,5:2856,6:4142,7:2359,8:1655,9:849}
for j in range(3,10):
    m=maj(p[j]); print('p%d'%j, float(m), m<bounds[j])
# tail
tail=sum(sp.Rational(bounds[j])*sp.Rational(1,10**6)**(j-2) for j in range(3,10))
print('tail', float(tail), tail<sp.Rational(17,10000))
ee=sp.Rational(1,102400)
p2=lambda x: (2+10*ee)*x**2-(11+159*ee)*x-40*(1-ee)
print('p2(40/13)', p2(X), float(p2(X)), sp.simplify(p2(X)+(9280+59920*ee)/169)==0)
print('p2(38/13)', float(p2(sp.Rational(38,13))), sp.simplify(p2(sp.Rational(38,13))+(9306+57346*ee)/169)==0)
print('p2prime min', float((4+20*ee)*sp.Rational(38,13)-11-159*ee), float(sp.Rational(152,13)-11-159*ee))
print('6e6 e', 6*10**6*ee, sp.Rational(1875,32))
print('margin', float(sp.Rational(1875,32)-sp.Rational(5507,100)-sp.Rational(17,10000)))
print('xi- >= 38/13 for h<=1e-6:', float(X*(1-sp.Rational(5,10**2)*1)), '(1-5e4*1e-6)=0.95 -> ', float(X*sp.Rational(95,100)), float(sp.Rational(38,13)))
