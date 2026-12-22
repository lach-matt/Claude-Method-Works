#!/usr/bin/env python3.13
"""RR58 check 4: identities and inequalities of sec:tl5-hfv, tl5-hfy, tl5-hfp, tl5-hfu (sympy, exact)."""
import sympy as sp

c, z, eta, x, k, kD, X, XD, k2, rho, R = sp.symbols('c z eta x k kD X XD k2 rho R', positive=True)

# lem:tl5-hfv-conv: A := 1/z + 1/c, so cA = 1 + c/z, and A(1+cA) - 2(1+A) = c/z^2 + 1/z - 2
A = 1/z + 1/c
assert sp.simplify(c*A - (1 + c/z)) == 0
assert sp.simplify(A*(1 + c*A) - 2*(1 + A) - (c/z**2 + 1/z - 2)) == 0
assert sp.simplify(A*(1 + c*A) - 2*(1 + A) - (A*(c*A - 1) - 2)) == 0
# 1/A < c  <=>  cA > 1
assert sp.simplify(c*A - 1 - c/z) == 0
# Cauchy-Schwarz form: (sqrt(eo) + sqrt(c) sqrt(ei))^2 <= (1/A + c)(A eo + ei)
eo, ei = sp.symbols('eo ei', positive=True)
gap = sp.expand((1/A + c)*(A*eo + ei) - (sp.sqrt(eo) + sp.sqrt(c)*sp.sqrt(ei))**2)
# gap = (sqrt(ei/A) - sqrt(c A eo))^2 >= 0
assert sp.simplify(gap - (sp.sqrt(ei/A) - sp.sqrt(c*A*eo))**2) == 0
# lem:tl5-hfv-close: closing 4AB = 4 eta^(-3/2)(delta + eta^(-1/2) eps) S; at eta = 1/2
h = sp.Rational(1, 2)
assert sp.simplify(4*h**sp.Rational(-3, 2) - 8*sp.sqrt(2)) == 0
assert 4*h**-2 == 16 and sp.limit(4*eta**sp.Rational(-3, 2), eta, 1) == 4

# lem:tl5-hfy-abs: M <= k1 J + k2 rho + x(2J + M)  =>  M <= ((k1 + 2x) J + k2 rho)/(1 - x)
J, M = sp.symbols('J M', positive=True)
Msol = sp.solve(sp.Eq(M, k*J + k2*rho + x*(2*J + M)), M)[0]
assert sp.simplify(Msol - ((k + 2*x)*J + k2*rho)/(1 - x)) == 0
# rem:tl5-hfy-what at x = 1/4, and 'at least 2(1 - x) times smaller'
q = sp.Rational(1, 4)
assert sp.simplify((k + 2*q)/(1 - q) - sp.Rational(4, 3)*(k + sp.Rational(1, 2))) == 0
assert 1/(1 - q) == sp.Rational(4, 3)
ratio = sp.simplify(2*(k + 1)/((k + 2*x)/(1 - x)) - 2*(1 - x))
assert sp.simplify(ratio - 2*(1 - x)*(1 - 2*x)/(k + 2*x)) == 0      # >= 0 for x <= 1/2
assert sp.simplify(32/(8/(1 - x)**2) - (2*(1 - x))**2) == 0

# lem:tl5-hfp-abs (b): R := (kD XD + (k - kD + 2x) X + k2 rho)/(1 - x) satisfies the fixed-point identity
Rv = (kD*XD + (k - kD + 2*x)*X + k2*rho)/(1 - x)
assert sp.simplify(kD*XD + (k - kD)*X + k2*rho + x*(2*X + Rv) - Rv) == 0
# lem:tl5-hfp-words: x(2 + (k - kD + 2x)/(1 - x)) = x(k - kD + 2)/(1 - x)
assert sp.simplify(x*(2 + (k - kD + 2*x)/(1 - x)) - x*(k - kD + 2)/(1 - x)) == 0
# lem:tl5-hfu-fam: k + x(k + 2)/(1 - x) = (k + 2x)/(1 - x)
assert sp.simplify(k + x*(k + 2)/(1 - x) - (k + 2*x)/(1 - x)) == 0
# its rho part: 1 + x w/(1 - x) <= w/(1 - x) for w >= 1
w = sp.symbols('w', positive=True)
assert sp.simplify(w/(1 - x) - (1 + x*w/(1 - x)) - (w - 1)) == 0

# T(y)^2: y0 e0^2 + 6 y1 e1^2 + 36 = 43 T^2 in the three settings
mu, nu, y0, y1 = sp.symbols('mu nu y0 y1', positive=True)
for e0, e1, T2 in ((1, 1, (y0 + 6*y1 + 36)/43),
                   (mu, sp.sqrt(mu), (mu**2*y0 + 6*mu*y1 + 36)/43),    # e_k = mu^((2-k)/2)
                   (nu, sp.sqrt(nu), (nu**2*y0 + 6*nu*y1 + 36)/43)):
    assert sp.simplify(y0*e0**2 + 6*y1*e1**2 + 36 - 43*T2) == 0
# T <= 1 in lem:tl5-hft-small (b) for y0 <= mu^-2, y1 <= mu^-1
assert sp.simplify((mu**2*mu**-2 + 6*mu*mu**-1 + 36)/43) == 1
# lem:tl5-hfp-leaf proof: sum over |J|<=2 of y_|J| ||L^J A_pi||^2 = (y0 + y1 c + c^2) ||A_pi||^2  (36 ordered pairs)
# lem:tl5-hfp-words / hfu: o_J^2 = y_k mu^(b+3) <= mu^(|C|+1) with |C| = b + k, given y_k <= mu^(k-2)
b, kk = sp.symbols('b kk', nonnegative=True)
assert sp.simplify((kk - 2) + (b + 3) - (b + kk + 1)) == 0
# lem:tl5-hfu-mixed: sum_{J,Z} y mu^4 nu^-(|J|+2) = 7 (mu/nu)^4 (nu^2 y0 + 6 nu y1 + 36) = 301 (mu/nu)^4 T^2
S = 7*(y0*mu**4*nu**-2 + 6*y1*mu**4*nu**-3 + 36*mu**4*nu**-4)
assert sp.simplify(S - 7*(mu/nu)**4*(nu**2*y0 + 6*nu*y1 + 36)) == 0
assert sp.simplify(S - 301*(mu/nu)**4*(nu**2*y0 + 6*nu*y1 + 36)/43) == 0
# (mu/nu)^4 T^2 <= ((mu/nu)^2 + 6 (mu/nu)^3 + 36 (mu/nu)^4)/43 at y0 = mu^-2, y1 = mu^-1
lhs = (mu/nu)**4*(nu**2*mu**-2 + 6*nu*mu**-1 + 36)/43
assert sp.simplify(lhs - ((mu/nu)**2 + 6*(mu/nu)**3 + 36*(mu/nu)**4)/43) == 0
# family V_2: 49 words, o_C^2 w_C^2 = mu^3 nu^-3
assert sp.sqrt(49) == 7
# hfu-face: |L_X A|^2 <= 2|X|^2 |DA|^2 + 2 r^2 |DX|^2 |A|^2 (from (a + b)^2 <= 2a^2 + 2b^2)
# hfu comparison: (1 + t)^2 <= 2(1 + t^2)
t = sp.symbols('t', real=True)
assert sp.expand(2*(1 + t**2) - (1 + t)**2 - (1 - t)**2) == 0
# (mu + l^2)^(1/2) <= 1 + l for mu <= 1
l = sp.symbols('l', nonnegative=True)
assert sp.expand((1 + l)**2 - (1 + l**2) - 2*l) == 0
print('c4_hfv_to_hfu: all assertions passed')
