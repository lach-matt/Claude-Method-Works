from sympy import *
import pickle
from mpmath import mp, mpf, findroot
mp.dps=50
k,h=symbols('kappa h')
d=Poly(pickle.load(open('discfull.pkl','rb')),k,h)
# factor out h^6
dd=Poly(expand(d.as_expr()/h**6),k,h)
print('h^6 divides', all(m[1]>=0 for m,c in dd.terms()), dd.degree(h), dd.degree(k))
D2=dd
# sign: at h=1e-6 compare with 𝔇
from parse import D as DD
Dp=sum(DD[j]*k**j for j in range(10))
r=simplify(D2.as_expr().subs(h,Rational(1,10**6))/Dp)
print('ratio at 1e-6', r, r>0)
h1=Rational(5,10**11)
# kappa_1 at h1: positive roots of D2(kappa,h1)
p1=Poly(D2.as_expr().subs(h,h1),k)
print([N(x,15) for x in p1.real_roots() if x>0])
# largest point: kappa = 4959862*4959864, root in h near 1e-6
kap=4959862*4959864
ph=Poly(D2.as_expr().subs(k,kap),h)
rts=[x for x in ph.real_roots() if x>Rational(9,10**7) and x<Rational(1,10**6)]
print([N(x,15) for x in rts])
# also check next l = 4959863 gives root... and l=4959861 none in (.,1e-6)
for L in [4959861,4959863]:
    kap=L*(L+2); ph=Poly(D2.as_expr().subs(k,kap),h)
    print(L,[N(x,15) for x in ph.real_roots() if x>Rational(99,10**8) and x<=Rational(1,10**6)])
