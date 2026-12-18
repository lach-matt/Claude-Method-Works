exec(open('base.py').read())
import math
y=sp.symbols('y')
e=A(E0)
def U_(v,d=4):
    f=float(v.upper()); p=math.floor(math.log10(abs(f)))-d+1; return math.ceil(f/10**p)*10**p
def D_(v,d=4):
    f=float(v.lower()); p=math.floor(math.log10(abs(f)))-d+1; return math.floor(f/10**p)*10**p
xs=Fr(1536,100000)
# |F(a)| = |alpha0| + h-part
a0=majfun(alpha[0],(x,eta))(xs,ETA0)
Ra=(10+3*A(xs))/4
hp=A(H0)*E2bar(Ra,xs,ETA0)+A(H0)**2*E3bar(Ra,ETA0)
print('S: |alpha0|<=',U_(a0),' h-part<=',U_(hp),' Ra=',Ra.mid().str(6))
# F(3-y/2): E1 part
E13=sp.expand(E1.subs(i,3-y/2).subs(x,eta*y))
print('E1(3-y/2)=',sp.collect(E13,[y]))
T=terms(E13,(y,eta))
cy=arb(0); ceta=arb(0)
for (a,b),co in T:
    if a==0: ceta+=A(abs(co))*A(ETA0)**(b-1)
    else: cy+=A(abs(co))*A(Fr(15,100))**(a-1)*A(ETA0)**b
print('S: |E1(3-y/2)| <= eta*',ceta.mid().str(5),' + y*',U_(cy))
hp3=A(H0)*E2bar(3,xs,ETA0)+A(H0)**2*E3bar(3,ETA0)
print('S: h-part at 3 <=',U_(hp3))
# F(2+y)/y E1-part and h-part separately
F2y=sp.expand(sp.cancel(E1.subs(i,2+y).subs(x,eta*y)/y))
print('E1(2+y)/y=',sp.collect(F2y,[eta]))
T=terms(F2y,(y,eta)); pos=arb(0)
for (a,b),co in T:
    if co>0: pos+=A(co)*A(Fr(15,100))**a*A(ETA0)**b
print('pos part of E1(2+y)/y <=',U_(pos))
E2y=sp.expand(sp.cancel((E2+h*E3).subs(i,2+y).subs(x,eta*y)/y))
print('(E2+hE3)(2+y)/y majorant <=',U_(majfun(E2y,(y,eta,h))(Fr(15,100),ETA0,H0)))
# B1 numbers
print('Gbar(1/2)=',U_(Gbar(Fr(1,2),ETA0,H0)),' Fibar(11/4,1/2)=',U_(Fibar(Fr(11,4),Fr(1,2),ETA0,H0)))
# B2 table rounding
r=Fr(1,100)
pieces=[Fr(0),Fr(1,2),Fr(5),Fr(20),Fr(40),Fr(55),Fr(70)]
for a_,b_ in zip(pieces[:-1],pieces[1:]):
    G_=Gbar(b_,ETA0,H0); Fi_=Fibar(2+b_+r,b_,ETA0,H0)
    L=e*(A(b_)*G_+A(r)*Fi_)
    m=max(A(Fr(40392,100000)),A(Fr(26296875,10**6))*A(a_))
    Rr=A(r)*(m-A(max(abs(a_-2),abs(b_-2)))*A(r)-2*A(r)**2)
    print('B2',float(a_),float(b_),'Gbar<=',U_(G_),'Fibar<=',U_(Fi_),'LHS<=',U_(L),'RHS>=',D_(Rr))
# E: K
