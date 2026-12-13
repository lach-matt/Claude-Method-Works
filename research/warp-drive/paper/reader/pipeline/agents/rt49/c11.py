from sympy import *
from base import *
x,ep=symbols('x epsilon0')
Q=2*i**2-(3*x+10)*i+x**2+(5+3*ep)*x+12
U=(2+x-i)*Q
R1=ep*(5*i**3-9*i**2*x+i*x**2-20*i**2+15*i*x-x**2+5*i-3*x+30)-5*i**4+8*i**3*x-3*i**2*x**2+33*i**3-32*i**2*x+6*i*x**2-71*i**2+33*i*x-2*x**2+45*i+x+10
R2=ep*(6*i**4-2*i**3*x-19*i**3+4*i**2*x+6*i**2-i*x+21*i-x-10)-4*i**5+3*i**4*x+25*i**4-12*i**3*x-49*i**3+12*i**2*x+21*i**2+21*i-3*x-6
R3=i*(i-2)*(i-1)**2*(i+1)*(ep+3-i)
lhs=expand(P.subs({e:ep*h}).subs(k,x/h))
rhs=expand(U+h*(R1+h*R2+h**2*R3))
print('split identity', simplify(lhs-rhs)==0)
import numpy as np
I_=np.linspace(2.1,2.95,8501); X=np.linspace(0,0.0185,186)
II,XX=np.meshgrid(I_,X)
def mx(ex):
    f=lambdify((i,x),ex,'numpy'); return float(np.max(np.abs(f(II,XX)+0*II)))
R1e=R1.coeff(ep); R10=expand(R1-ep*R1e); R2e=R2.coeff(ep); R20=expand(R2-ep*R2e); R3e=expand(R3).coeff(ep); R30=expand(expand(R3)-ep*R3e)
for n,exq in [('R1e',R1e),('R10',R10),('R2e',R2e),('R20',R20),('R3e',R3e),('R30',R30)]:
    print(n, mx(exq))
f=lambdify(i,-5*i**3+23*i**2-25*i-5,'numpy'); print('cubic1',f(I_).min(),f(I_).max())
f=lambdify(i,8*i**3-32*i**2+33*i+1,'numpy'); print('cubic2',f(I_).min(),f(I_).max())
f=lambdify(i,(i-2)*(3-i)*(i+1),'numpy'); print('(i-2)(3-i)(i+1)',f(I_).min(),f(I_).max())
f=lambdify(i,9*i**2-15*i+3,'numpy'); print('9i2..',f(I_).min(),f(I_).max())
# majorant sums at iota=59/20, x=0.0185
def maj(ex):
    pp=Poly(expand(ex),i,x); return sum(abs(c)*Rational(59,20)**m[0]*Rational(185,10000)**m[1] for m,c in pp.terms())
for n,exq in [('R2e',R2e),('R20',R20),('R3e',R3e),('R30',R30)]:
    print('majorant',n,N(maj(exq),8))
print('factored R3e at 59/20', N(Rational(59,20)*Rational(19,20)*Rational(39,20)**2*Rational(79,20),8))
ee=1/102400; hh=1e-6
print('hW bound', 5.1*ee+7.1*hh+1070*ee*hh+4310*hh**2+43*ee*hh**2+38*hh**3)
# actual sup |hW| on J for h in (0,1e-6], x<=0.0185
W=R1+h*R2+h**2*R3
hW=expand(h*W.subs(ep,e/h))
fW=lambdify((i,x,h),hW.subs(e,E0),'numpy')
print('actual max |hW|', max(float(np.max(np.abs(fW(II,XX,hv)))) for hv in [1e-12,1e-9,1e-7,1e-6]))
