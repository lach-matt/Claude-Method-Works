import sympy as sp
exec(open('poly.py').read())
R,X,ETA,H=sp.symbols('R X ETA H',positive=True)
eta0=sp.Rational(1024,10000); h0=sp.Rational(1,10**6); E0=sp.Rational(1,102400)
def majorant(expr, ivar=i, Rv=R):
    p=sp.Poly(sp.expand(expr), ivar, x, eta, h)
    out=0
    for (a,b,c,d),co in p.terms():
        out+=abs(co)*Rv**a*X**b*ETA**c*H**d
    return sp.expand(out)
F=sp.expand(E1+h*E2+h**2*E3)
Fbar=majorant(F)
Fi=sp.diff(F,i); Fibar=majorant(Fi)
Fx=sp.diff(F,x); Fxbar=majorant(Fx)
# F~_eta = dE1/deta + e E2 + h dE2/deta + 2 e h E3 + h^2 dE3/deta
Fe=sp.expand(sp.diff(E1,eta)+e*E2+h*sp.diff(E2,eta)+2*e*h*E3+h**2*sp.diff(E3,eta))
Febar=majorant(Fe.subs(e,E0))
