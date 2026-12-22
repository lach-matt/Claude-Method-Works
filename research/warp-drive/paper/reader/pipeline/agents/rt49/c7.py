from sympy import *
from base import *
# C polynomial at v=1/2
vv=Rational(1,2)
C=-h**2*i**3+h*(2*h+2*e*vv-6*vv)*i**2+(3*h**2+2*e*h*vv+12*h*vv+4*e*(1+vv**2)-8*vv**2)*i+6*h*vv+4*e*(1+vv**2)+16*vv**2
C=expand(C)
# check P0 = -(i-2)C from matrix upper-left 2x2 at kappa=0
M=Pmat(i,0,h,e)[:2,:2]
print('P0 check', expand(M.det()+(i-2)*C)==0)
for y,claim in [(1,2+10*e+6*h+2*e*h+4*h**2),(3,-2+20*e-6*h+12*e*h),(4,-4+25*e-21*h+20*e*h-20*h**2),(5,-6+30*e-42*h+30*e*h-60*h**2)]:
    print('C(%d)'%y, expand(C.subs(i,y)-claim))
CH=C.subs({e:E0,h:H0})
for y in [-3*10**6,-Rational(3,2)*10**6,-10**6,-100,2,2+Rational(294,10**8),Rational(5,2)]:
    print(y, N(CH.subs(i,y),12))
# C real roots
print([N(r,12) for r in Poly(CH,i).real_roots()])
# p_v
pv=expand(-h*i**2+(2*h-2*vv)*i+h*k+6*vv)
print('pv', expand(pv-(h*(k+2*i-i**2)+3-i)))
