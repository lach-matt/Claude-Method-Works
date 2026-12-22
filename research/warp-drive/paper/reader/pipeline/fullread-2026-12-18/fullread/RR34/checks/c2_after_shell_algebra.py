#!/usr/bin/env python3
"""RR34 check 2 (sympy, exact): algebra of 61-after-shell.md.

(a) eq:after-shell-f / eq:after-shell-hessian: T_m(r) = sqrt(m) log((r+sqrt m)/(r-sqrt m)) for r >= 3R1, so
    f' = -T' = 2m/(r^2-m) = 2m r^-2 + 2m^2 r^-4 + O(r^-6), and tr Hess f = f'' + 3f'/r = 2m r^-3 + O(r^-5) (R^4).
    The momentum flux of Hess f: (Hess f - (Lap f) delta) xhat = -3 (f'/r) xhat.
    For W antisymmetric, (Wx).Hess f.xhat = 0.
(b) prop:after-shell-outside (b): with phi = r + Xi r^{1-a} cos log r, the trace of
    (phi'^2-1) xhat xhat + (phi^2/r^2-1)(delta - xhat xhat) is
    2 Xi r^-a ((4-a) cos log r - sin log r) + Xi^2 (zeta'^2 + 3 zeta^2/r^2), and
    (4-a) cos t - sin t = A_a cos(t + phi_a), A_a = sqrt((4-a)^2+1), phi_a = arctan(1/(4-a)).
(c) The flux of the Kerr-Schild Tangherlini data (c_E of prop:v-2-3, quoted in sec:after-shell-gluing):
    h_ij = m x_i x_j r^-4 in R^4 gives d_j h_ij - d_i tr h = 3 m x_i r^-4, so the e0 flux over S_rho is 6 pi^2 m.
(d) det D q~ = c_E (a11 a22)^4 c_J^6 = 6pi^2 (6pi^2 m)^8 (4pi^2 m)^6 with c_E = 6pi^2, a11 = a22 = -6pi^2 m,
    c_J = -4pi^2 m; and the box radii: sqrt(5), sqrt(15) from 5 resp. 15 components.
"""
import sympy as sp

r, m, a, Xi, tt = sp.symbols('r m a Xi t', positive=True)

# (a)
T = sp.sqrt(m) * sp.log((r + sp.sqrt(m)) / (r - sp.sqrt(m)))
fp = sp.simplify(-sp.diff(T, r))
assert sp.simplify(fp - 2 * m / (r**2 - m)) == 0
ser = sp.series(fp, r, sp.oo, 7).removeO()
assert sp.simplify(ser - (2 * m / r**2 + 2 * m**2 / r**4 + 2 * m**3 / r**6)) == 0
trH = sp.diff(fp, r) + 3 * fp / r
ser2 = sp.series(trH, r, sp.oo, 6).removeO()
print("tr Hess f series:", sp.simplify(ser2))
assert sp.simplify(sp.expand(ser2) - (2 * m / r**3 - 2 * m**2 / r**5)) == 0
assert sp.limit((trH - 2 * m / r**3) * r**5, r, sp.oo).is_finite
# Hess f = f'' xx + (f'/r)(delta - xx); its action on xhat is f'' xhat; Lap f = f'' + 3 f'/r
fpp = sp.diff(fp, r)
assert sp.simplify((fpp - (fpp + 3 * fp / r)) - (-3 * fp / r)) == 0
print("(a) f', tr Hess f = 2m r^-3 + O(r^-5), momentum flux -3(f'/r) xhat: OK")

# (b)
zeta = r**(1 - a) * sp.cos(sp.log(r))
phi = r + Xi * zeta
phip = sp.diff(phi, r)
tr = (phip**2 - 1) + 3 * (phi**2 / r**2 - 1)
target = 2 * Xi * r**(-a) * ((4 - a) * sp.cos(sp.log(r)) - sp.sin(sp.log(r))) \
    + Xi**2 * (sp.diff(zeta, r)**2 + 3 * zeta**2 / r**2)
assert sp.simplify(sp.expand(tr - target)) == 0
assert sp.simplify(sp.diff(zeta, r) - r**(-a) * ((1 - a) * sp.cos(sp.log(r)) - sp.sin(sp.log(r)))) == 0
Aa = sp.sqrt((4 - a)**2 + 1)
pha = sp.atan(1 / (4 - a))
for aval in (sp.Rational(3, 2) + sp.Rational(1, 100), 2, sp.Rational(5, 2), 3, sp.Rational(7, 2), sp.Rational(39, 10)):
    e = ((4 - a) * sp.cos(tt) - sp.sin(tt) - Aa * sp.cos(tt + pha)).subs(a, aval)
    assert sp.simplify(sp.expand_trig(e)) == 0
print("(b) trace expansion and A_a cos(t + phi_a): OK")

# (c)
x = sp.symbols('x1:5', real=True)
R2 = sum(xi**2 for xi in x)
h = [[m * x[i] * x[j] / R2**2 for j in range(4)] for i in range(4)]
trh = sum(h[i][i] for i in range(4))
for i in range(4):
    v = sum(sp.diff(h[i][j], x[j]) for j in range(4)) - sp.diff(trh, x[i])
    assert sp.simplify(v - 3 * m * x[i] / R2**2) == 0
# flux integrand on S_rho: 3 m rho^-3, area 2 pi^2 rho^3
rho = sp.symbols('rho', positive=True)
assert sp.simplify(3 * m / rho**3 * 2 * sp.pi**2 * rho**3 - 6 * sp.pi**2 * m) == 0
print("(c) e0 flux of Tangherlini data = 6 pi^2 m: OK")

# (d)
cE, a11, a22, cJ = 6 * sp.pi**2, -6 * sp.pi**2 * m, -6 * sp.pi**2 * m, -4 * sp.pi**2 * m
det = cE * (a11 * a22)**4 * cJ**6
assert sp.simplify(det - 6 * sp.pi**2 * (6 * sp.pi**2 * m)**8 * (4 * sp.pi**2 * m)**6) == 0
print("(d) det D q~: OK")
print("ALL OK")
