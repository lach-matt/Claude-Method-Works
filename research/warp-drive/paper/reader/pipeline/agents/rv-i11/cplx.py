import sympy as sp, mpmath as mp
mp.mp.dps=50
i,k,h,e,v=sp.symbols('iota kappa h e v')
M = sp.Matrix([
 [h*(k - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*k],
 [2*e*(i+1), h*(k+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*k*(h+v)],
 [-2*e, -2*(e*v+h), h*(k-1-i**2+2*i) - 2*v*(i-3)]])
P = sp.Poly(sp.expand(M.det().subs({v:sp.Rational(1,2), e:sp.Rational(1,102400)})), i)
cs = [sp.lambdify((h,k), c) for c in P.all_coeffs()]
for hv in [sp.Rational(37,10**8), sp.Rational(1,10**8), sp.Rational(1,10**10)]:
    # pick l with h*kappa ~ 0.3
    l = int(sp.sqrt(sp.Rational(3,10)/hv)); K = l*(l+2)
    co = [mp.mpf(sp.Rational(c(hv, K))) if False else mp.mpf(sp.N(sp.sympify(P.all_coeffs()[j]).subs({h:hv,k:K}),60)) for j,c in enumerate(cs)]
    rs = [r for r in mp.polyroots(co, maxsteps=500, extraprec=400) if mp.re(r) > 1.9]
    print("h=",float(hv),"l=",l,"x=",float(hv*K),[mp.nstr(r,12) for r in rs])
