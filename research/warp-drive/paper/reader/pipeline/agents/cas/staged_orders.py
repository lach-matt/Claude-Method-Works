# orders of vanishing of the data on N at the ends of [1/2, 7/2]
import sympy as sp
r, x, lam, t = sp.symbols('r x lambda t', positive=True)
S = sp.Function('S')(r)      # sigma as a function of r, simple zero at r_s
Th = sp.Function('Th')(r)    # theta(r)
phi = lam/2*r**sp.Rational(-3,2)*S**4
A = sp.diff(phi*sp.cos(Th), r); B = sp.diff(phi*sp.sin(Th), r)
H = (1+x)**2*A**2 - (1-x**2)*A*B + (1-x)**2*B**2
# H / S^6 should be polynomial in S, S', Th' etc (no negative powers)
q = sp.simplify(sp.expand(H/S**6))
print('H/S^6 has S in denominator:', sp.denom(sp.together(q)).has(S))
# now concrete check at r_s: model S(r) = (r-rs)*c + ..., check w = O(t^6) exactly by series of a concrete instance
rs = sp.Symbol('rs', positive=True)
Sc = sp.sin(sp.pi*( (r-rs) + (r-rs)**2/7 )/3)   # simple zero at rs
Thc = r/lam + sp.log(r)
Hc = H.subs({S: Sc, Th: Thc}).doit()
ser = sp.series(Hc.subs(r, rs+t).subs({lam:1, x:sp.Rational(1,3), rs:sp.Rational(41,4)}), t, 0, 8).removeO()
print('lowest power of t in H near r_s:', min(sp.Poly(sp.expand(ser), t).monoms())[0])
# R: R'' = -w R, R(rs)=rs, R'(rs)=1, w = O(t^6) -> R - r = O(t^8): check via Picard on a series
w = sp.expand(sp.Rational(4,9)/(1+sp.Rational(1,9))*ser)
Rt = rs + t
for _ in range(3):
    Rt = rs + t - sp.integrate(sp.integrate(sp.series(w*Rt.subs(rs, sp.Rational(41,4)), t, 0, 12).removeO(), (t, 0, t)), (t, 0, t))
Rt = sp.expand(Rt.subs(rs, sp.Rational(41,4)))
print('lowest power of t in R - r:', min(m[0] for m in sp.Poly(sp.expand(Rt - sp.Rational(41,4) - t), t).monoms()))
