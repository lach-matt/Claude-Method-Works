# Numerical observation only: roots of P_l = det(h N_l(iota)) (prop:np-10-12 (ii)) near 2,
# at v = 1/2, e = 1/102400, for several h; checks the root that tends to 2 as h -> 0.
import sympy as sp, mpmath as mp
mp.mp.dps = 60
i, h, k = sp.symbols('iota h kappa')
v = sp.Rational(1,2); e = sp.Rational(1,102400)
def P(l):
    kap = l*(l+2)
    M = sp.Matrix([
      [h*(kap - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*kap],
      [2*e*(i+1), h*(kap+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*kap*(h+v)],
      [-2*e, -2*(e*v+h), h*(kap-1-i**2+2*i) - 2*v*(i-3)]])
    return sp.expand(M.det())
for l in [1,2,3,5,10]:
    Pl = P(l)
    for hv in [sp.Rational(1,10**6), sp.Rational(1,10**8), sp.Rational(1,10**10), sp.Rational(1,10**12)]:
        poly = sp.Poly(Pl.subs(h, hv), i)
        cs = [mp.mpf(sp.Rational(c).p)/mp.mpf(sp.Rational(c).q) for c in poly.all_coeffs()]
        rts = mp.polyroots(cs, maxsteps=500, extraprec=400)
        near = sorted([r for r in rts if abs(r-2) < 1.5], key=lambda r: mp.re(r))
        print(l, float(hv), [ (mp.nstr(mp.re(r)-2,8), mp.nstr(mp.im(r),3)) for r in near], ' (root-2)/h:', [mp.nstr((mp.re(r)-2)/hv,6) for r in near if abs(r-2)<1e-2])
