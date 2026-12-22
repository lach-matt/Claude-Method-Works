import sympy as sp
from fractions import Fraction as Fr
import flint
flint.ctx.prec=200
arb=flint.arb
i,h,e,k,x,eta,s=sp.symbols('iota h e kappa x eta s')
E1=(5*i**3-20*i**2+5*i+30)+x*(-9*i**2+15*i-3)+x**2*(i-1)+eta*(-5*i**4+33*i**3-71*i**2+45*i+10)+eta*x*(8*i**3-32*i**2+33*i+1)+eta*x**2*(-3*i**2+6*i-2)
E2=6*i**4-19*i**3+6*i**2+21*i-10+x*(-2*i**3+4*i**2-i-1)+eta*(-4*i**5+25*i**4-49*i**3+21*i**2+21*i-6)+eta*x*(3*i**4-12*i**3+12*i**2-3)
E3=-i*(i-2)*(i-1)**2*(i+1)*(eta*i-3*eta-1)
F=sp.expand(E1+h*E2+h**2*E3)
E0=Fr(1,102400); ETA0=Fr(1024,10000); H0=Fr(1,10**6)
def terms(expr,vars):
    p=sp.Poly(sp.expand(expr),*vars)
    return [(m,Fr(int(sp.numer(c)),int(sp.denom(c)))) for m,c in p.terms()]
def majfun(expr,vars):
    T=[(m,abs(c)) for m,c in terms(expr,vars)]
    def f(*vals):
        tot=arb(0)
        for m,c in T:
            t=arb(c.numerator)/c.denominator
            for v,pw in zip(vals,m):
                if pw: t*=(v if isinstance(v,arb) else A(v))**pw
            tot+=t
        return tot
    return f
def A(q):  # Fraction or str -> arb
    if isinstance(q,Fr): return arb(q.numerator)/q.denominator
    return arb(q)
# majorants in (|iota|, x, eta, h)
E1bar=majfun(E1,(i,x,eta)); E2bar=majfun(E2,(i,x,eta)); E3bar=majfun(E3,(i,eta))
Fbar=majfun(F,(i,x,eta,h))
Fi=sp.diff(F,i); Fibar=majfun(Fi,(i,x,eta,h))
Fx=sp.diff(F,x); Fxbar=majfun(Fx,(i,x,eta,h))
Fe=sp.expand(sp.diff(E1,eta)+e*E2+h*sp.diff(E2,eta)+2*e*h*E3+h**2*sp.diff(E3,eta))
Febar=majfun(Fe,(i,x,eta,h,e))
G=sp.expand(-sp.expand(F.subs(i,2+x))/x)
Gbar=majfun(G,(x,eta,h))
alpha=[sp.expand(c) for c in reversed(sp.Poly(sp.expand(E1.subs(i,(10+3*x)/4+s)),s).all_coeffs())]
alphabar=[majfun(c,(x,eta)) for c in alpha]
