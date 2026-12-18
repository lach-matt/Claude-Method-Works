exec(open('base.py').read())
X=sp.symbols('X')
R=51
# build exact quadratic in X: E1bar(51,X)+h0*E2bar(51,X)+h0^2*E3bar(51)
def majpoly(expr,vars,vals):
    T=terms(expr,vars); out=0
    for m,c in T:
        t=abs(c)
        for v,pw in zip(vals,m): t*=v**pw
        out+=t
    return sp.expand(out)
Rv=sp.Integer(51); et0=sp.Rational(1024,10000); h0=sp.Rational(1,10**6)
L=majpoly(E1,(i,x,eta),(Rv,X,et0))+h0*majpoly(E2,(i,x,eta),(Rv,X,et0))+h0**2*majpoly(E3,(i,eta),(Rv,et0))
L=sp.Poly(sp.expand(L),X)
c=[sp.nsimplify(cc) for cc in reversed(L.all_coeffs())]
print('c0,c1,c2 =',[float(cc) for cc in c])
K=c[0]/4900+c[1]/70+c[2]
print('K=',float(K),' eK=',float(K/102400),' needed < ',0.6/306.25*70)
