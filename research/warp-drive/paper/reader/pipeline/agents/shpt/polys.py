# Symbolic damping polynomials P(iota; kappa, h) and C(iota; h) at (v, e) = (1/2, 1/102400).
import sympy as sp, pickle
i, kap, h = sp.symbols('iota kappa h')
e = sp.Rational(1,102400); v = sp.Rational(1,2)
M = sp.Matrix([[h*(kap - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*kap],
               [2*e*(i+1), h*(kap+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*kap*(h+v)],
               [-2*e, -2*(e*v+h), h*(kap-1-i**2+2*i) - 2*v*(i-3)]])
P = sp.Poly(sp.expand(M.det()), i)
C = -h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1+v**2) - 8*v**2)*i + 6*h*v + 4*e*(1+v**2) + 16*v**2
Cp = sp.Poly(sp.expand(C), i)
# coefficient of iota^k as polynomial in (kappa, h)
Pc = [sp.Poly(c, kap, h) for c in P.all_coeffs()]   # highest degree first
Cc = [sp.Poly(c, h) for c in Cp.all_coeffs()]
pickle.dump({'P': [ (p.as_dict()) for p in Pc], 'C': [c.as_dict() for c in Cc]}, open('polys.pkl','wb'))
# check against the paper at h = 1e-6
hv = sp.Rational(1,10**6)
for k, c in enumerate(P.all_coeffs()):
    print(6-k, sp.expand(64*10**18*c.subs(h, hv)))
print('C', [sp.expand(102400*10**12*c.subs(h,hv)) for c in Cp.all_coeffs()])
print('P390', [64*10**18*c.subs({h:hv, kap:390*392}) for c in P.all_coeffs()])
