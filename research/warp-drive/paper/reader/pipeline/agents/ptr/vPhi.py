exec(open('base.py').read())
import math
bb_=sp.symbols('b',positive=True)
E0s=sp.Rational(1,102400); HM=sp.Rational(476,10**13)
def maj_sym(expr,vars):  # nonneg-coefficient majorant as sympy expr in symbols R,X,W,Hh
    p=sp.Poly(sp.expand(expr),*vars)
    return p
Rr,Xx,Ww,Hh=sp.symbols('R X W Hh',positive=True)
def majpoly(expr,vars,newvars):
    p=sp.Poly(sp.expand(expr),*vars); out=0
    for m,c in p.terms():
        t=abs(c)
        for v,pw in zip(newvars,m): t*=v**pw
        out+=t
    return sp.expand(out)
E2m=majpoly(E2,(i,x,eta),(Rr,Xx,Ww)); E3m=majpoly(E3,(i,eta),(Rr,Ww))
alm=[majpoly(c,(x,eta),(Xx,Ww)) for c in alpha]
def Phi(xb,rho):
    W=sp.Rational(3,2)*xb/bb_**2; H=E0s*W
    a=(10+3*xb)/sp.Integer(4)
    S=sum(alm[j].subs({Xx:xb,Ww:W})*(bb_+rho)**j for j in range(5))
    Rad=a+bb_+rho
    N=S+H*E2m.subs({Rr:Rad,Xx:xb,Ww:W})+H**2*E3m.subs({Rr:Rad,Ww:W})
    return sp.expand(N/bb_**2)
def check(xb,rho):
    ph=Phi(xb,rho)
    # confirm nonneg coefficients in b and max power 1
    pw=sp.Poly(sp.expand(ph*bb_**20),bb_)
    assert all(c>=0 for c in pw.coeffs())
    deg=pw.degree()-20
    B=sp.sqrt(sp.Rational(3,2)*xb*E0s/HM)
    Bq=sp.Rational(math.ceil(float(B)*1000+1),1000)
    v56=E0s*ph.subs(bb_,56); vB=E0s*ph.subs(bb_,Bq)
    rhs=2*rho*(1-rho/56)*(2-rho/56)
    return deg,float(Bq),float(v56),float(vB),float(rhs)
for xb,rho in [(sp.Rational(2048,100000),sp.Rational(1,20)),(sp.Rational(1,2),sp.Rational(1,20)),(sp.Integer(5),sp.Rational(1,20)),(sp.Integer(20),sp.Rational(1,20)),(sp.Integer(45),sp.Rational(1,5)),(sp.Integer(70),sp.Rational(1,5))]:
    print(float(xb),float(rho),check(xb,rho))
print('--- at round endpoints')
for xb,rho,Bq in [(sp.Integer(20),sp.Rational(1,20),2481),(sp.Integer(70),sp.Rational(1,5),4642)]:
    ph=Phi(xb,rho)
    print(float(xb),float(E0s*ph.subs(bb_,56)),float(E0s*ph.subs(bb_,Bq)),float(2*rho*(1-rho/56)*(2-rho/56)), float(sp.sqrt(sp.Rational(3,2)*xb*E0s/HM)))
