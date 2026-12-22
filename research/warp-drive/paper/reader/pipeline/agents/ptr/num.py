import sympy as sp, mpmath as mp
exec(open('poly.py').read())
mp.mp.dps=50
Pcoef=sp.Poly(P,i)
cf=[sp.lambdify((k,h,e),c,'mpmath') for c in Pcoef.all_coeffs()]
E0=mp.mpf(1)/102400
def roots(l,hh):
    kap=l*(l+2)
    c=[f(kap,hh,E0) for f in cf]
    return sorted(mp.polyroots(c,maxsteps=400,extraprec=400),key=lambda z:(mp.re(z)))
