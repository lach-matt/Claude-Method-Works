from sympy import *
from base import *
import numpy as np
ss=np.linspace(1.4,4.3,290001)
def mx(expr):
    f=lambdify(s,expr,'numpy'); v=f(ss); 
    return float(np.max(np.abs(v))), float(ss[np.argmax(np.abs(v))])
fac={'14-6s':14-6*s,'2(s-2)(3s-8)':2*(s-2)*(3*s-8),'2|s-3|(s-2)^2':2*(s-3)*(s-2)**2,
'12s-14':12*s-14,'5(3s2-8s+1)':5*(3*s**2-8*s+1),'5(s-3)(s-2)(s+1)':5*(s-3)*(s-2)*(s+1),
'25s2-78s+49':25*s**2-78*s+49,'20s3..':20*s**3-99*s**2+142*s-45,'(s-2)(5s3..)':(s-2)*(5*s**3-23*s**2+25*s+5)}
for n,ex in fac.items(): print(n, mx(ex))
print('2(s-2)(3s-8) at 7/5:', 2*(Rational(7,5)-2)*(3*Rational(7,5)-8))
# the higher-order factors (eh, h^2, h^3 parts)
hi={'c2 3(9s2-14s+1)':3*(9*s**2-14*s+1),'c2 2(16s3..)':2*(16*s**3-59*s**2+57*s-11),'c2 2(4s3..)':2*(4*s**3-7*s**2+s+1),'c2 4(3s4..)':4*(3*s**4-12*s**3+12*s**2-2),
'c1 3(s-1)(8s2..)':3*(s-1)*(8*s**2-11*s-7),'c1 (20s4..)':20*s**4-100*s**3+147*s**2-42*s-21,'c1 (s-1)(5s3..)':(s-1)*(5*s**3-7*s**2-4*s+2),'c1 2(s-1)(3s4..)':2*(s-1)*(3*s**4-12*s**3+8*s**2+8*s-3),
'c0 (s-2)(s+1)(2s-1)(3s-5)':(s-2)*(s+1)*(2*s-1)*(3*s-5),'c0 (s-2)(4s4..)':(s-2)*(4*s**4-17*s**3+15*s**2+9*s-3),'c0 s(s-2)(s-1)^2(s+1)':s*(s-2)*(s-1)**2*(s+1),'c0 s(s-3)(s-2)(s-1)^2(s+1)':s*(s-3)*(s-2)*(s-1)**2*(s+1)}
for n,ex in hi.items(): print(n, mx(ex))
# exact sup of |c_j| over s in [1.4,4.3], h in (0,1e-6], e=E0
import itertools
for name,cc in []: pass
c3=-2*(1+h*s)*(1-2*h+2*h*s)*(1-e-4*h+2*h*s)
c2=14-6*s+e*(12*s-14)-h*(25*s**2-78*s+49)+3*e*h*(9*s**2-14*s+1)-2*h**2*(16*s**3-59*s**2+57*s-11)+2*e*h**2*(4*s**3-7*s**2+s+1)-4*h**3*(3*s**4-12*s**3+12*s**2-2)
c1=-2*(s-2)*(3*s-8)+5*e*(3*s**2-8*s+1)-h*(20*s**3-99*s**2+142*s-45)+3*e*h*(s-1)*(8*s**2-11*s-7)-h**2*(20*s**4-100*s**3+147*s**2-42*s-21)+e*h**2*(s-1)*(5*s**3-7*s**2-4*s+2)-2*h**3*(s-1)*(3*s**4-12*s**3+8*s**2+8*s-3)
c0=-2*(s-3)*(s-2)**2+5*e*(s-3)*(s-2)*(s+1)-h*(s-2)*(5*s**3-23*s**2+25*s+5)+e*h*(s-2)*(s+1)*(2*s-1)*(3*s-5)-h**2*(s-2)*(4*s**4-17*s**3+15*s**2+9*s-3)+e*h**2*s*(s-2)*(s-1)**2*(s+1)-h**3*s*(s-3)*(s-2)*(s-1)**2*(s+1)
for nm,cc in [('c3',c3),('c2',c2),('c1',c1),('c0',c0)]:
    vals=[]
    for hv in [1e-12,1e-9,1e-6]:
        f=lambdify(s,cc.subs({e:E0,h:hv}),'numpy'); vals.append((float(np.min(np.abs(f(ss)))),float(np.max(np.abs(f(ss))))))
    print(nm,vals)
# g(7.6)
K_=7.6; print('g(7.6)',1.9999*K_**3-11.8006*K_**2-22.5415*K_-13.755, 'gp', 5.9997*K_**2-23.6012*K_-22.5415)
# l<=6 perturbation sum
from c1coef import a
tot=0
for j in range(7):
    d=expand(a[j]-a[j].subs(h,0))
    for t in Add.make_args(d):
        tot+=abs(t.subs({k:48,h:H0}))*Rational(113,10)**j
print('pert sum', N(tot,8))
print('(2-14e)*1.7^2*0.7', N((2-14*E0)*Rational(17,10)**2*Rational(7,10),8))
