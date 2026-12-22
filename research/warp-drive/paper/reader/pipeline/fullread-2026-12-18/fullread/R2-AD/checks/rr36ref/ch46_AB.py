# Chapter 46, prop:np-10-2 (iv) (b): delta W** = 0 and box W** = r^-3 dv for W** = (v/2)W* + A dv + B dr.
# Reduces both to ODE identities in r for A, B of eq:np-10-2 and evaluates them exactly and at sample points.
import sympy as sp
r, rh = sp.symbols('r r_h', positive=True)
m0 = rh**2
f = 1 - m0/r**2
A = (rh**2 + 2*r**2*sp.log((r + rh)/r))/(4*rh*r**2)
Nn = r**2*rh - 3*r*rh**2 + 2*rh**3 + 2*r**3*sp.log(r) + 2*(rh**3 - r**3)*sp.log(r + rh) - 2*rh**3*sp.log(rh)
B = Nn/(4*r*rh*(r**2 - rh**2))
# For Y = a dv + b dr (functions of v, r):  δY = -d_v b - r^-3 d_r(r^3 (a + f b)).
# W*: a = r^-2, b = -1/(r(r+r_h)), a + f b = r_h r^-3.
res_delta = sp.Rational(1, 2)/(r*(r + rh)) - sp.diff(r**3*(A + f*B), r)/r**3
print('delta W** residual, simplified:', sp.simplify(sp.expand_log(res_delta, force=True)))
for val in [(2, 1), (3, 1), (sp.Rational(7, 2), sp.Rational(3, 2))]:
    print('  at (r, r_h) =', val, ':', sp.N(res_delta.subs({r: val[0], rh: val[1]}), 30))
# claimed identity r^3 (A + f B) = ? ; print its derivative against r^2/(2(r + r_h))
print('d/dr[r^3(A+fB)] - r^2/(2(r+r_h)) at sample:',
      [sp.N((sp.diff(r**3*(A + f*B), r) - r**2/(2*(r + rh))).subs({r: x, rh: 1}), 25) for x in (2, 3, 5)])
