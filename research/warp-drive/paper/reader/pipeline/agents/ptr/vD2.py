exec(open('base.py').read())
b=sp.symbols('b',positive=True)
e0=sp.Rational(1,102400); et0=sp.Rational(1024,10000)
X=sp.Integer(70)
etab=sp.Rational(105)/b**2   # eta <= 1.5x/b^2 <= 105/b^2
hb=e0*etab
def majpoly(expr,vars,vals):
    T=terms(expr,vars); out=0
    for m,c in T:
        t=abs(c)
        for v,pw in zip(vals,m): t*=v**pw
        out+=t
    return sp.expand(out)
B=sp.Rational(11,10)*b
Npart=sum(majpoly(alpha[j],(x,eta),(X,etab))*B**j for j in range(5))
Rr=sp.Rational(21,10)*b
Npart+=hb*majpoly(E2,(i,x,eta),(Rr,X,etab))+hb**2*majpoly(E3,(i,eta),(Rr,etab))
Npart=sp.expand(Npart)
# collect powers of b
P=sp.Poly(sp.expand(Npart*b**10),b)
C=0
for (k,),c in P.terms():
    kk=k-10
    assert kk<=3, kk
    C+=c*sp.Integer(56)**(kk-3)
print('C=',float(C),' e*C=',float(e0*C),' need < 0.342')
