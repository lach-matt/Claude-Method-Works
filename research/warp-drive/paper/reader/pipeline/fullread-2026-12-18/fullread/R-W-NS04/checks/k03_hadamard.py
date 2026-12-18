"""k03: the retraction and Hadamard split of the second form on a curved model. Exact (sympy), in polar coordinates.
On R^2 \\ 0, p = (R cos th, R sin th): ell_inf = (R^2 - 1)/2, Char = unit circle, |d ell_inf| = R, and
V = grad ell_inf / |grad ell_inf|^2 = (1/R) d_R. F = -R^2 cos^2 th + (R^2 - 1)(3 + R sin th) is <= 0 on Char and
> 0 at points arbitrarily near it: the second form holds and the first fails."""
import sympy as sp
R, th, s, w = sp.symbols('R theta s w', positive=True)
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
ell = (R**2 - 1)/2
V = lambda f: sp.diff(f, R)/R
F = -R**2*sp.cos(th)**2 + (R**2 - 1)*(3 + R*sp.sin(th))
ok('H1 V ell_inf = 1', sp.simplify(V(ell) - 1) == 0)
Rs = sp.sqrt(1 + (1 - s)*(R**2 - 1))               # radius of c(s) = exp(-s ell_inf(p) V) p, same angle
# the flow of V moves R by dR/dt = 1/R; along c, dR/ds = -ell_inf(p) * (1/R)
ok('H2 c solves dR/ds = -ell_inf(p) / R(s), R(0) = R', sp.simplify(sp.diff(Rs, s) + ell/Rs) == 0 and sp.simplify(Rs.subs(s, 0) - R) == 0)
ok('H3 ell_inf(c(s)) = (1 - s) ell_inf(p)', sp.simplify(ell.subs(R, Rs) - (1 - s)*ell) == 0)
ok('H4 the end point c(1) lies in Char (radius 1)', sp.simplify(Rs.subs(s, 1) - 1) == 0)
fm = sp.simplify(F.subs(R, 1))
ok('H5 f_- = F(c(1)) = -cos^2 th <= 0', sp.simplify(fm + sp.cos(th)**2) == 0)
ok('H6 d/ds F(c(s)) = -ell_inf(p) (VF)(c(s))', sp.simplify(sp.diff(F.subs(R, Rs), s) + ell*V(F).subs(R, Rs)) == 0)
# gt = int_0^1 (VF)(c(s)) ds, by the substitution w = R(s)^2 (dw = -(R^2 - 1) ds), (1/r) dF/dr dw = 2 dF
integrand = sp.expand(V(F).subs(R, sp.sqrt(w)))
gt = sp.simplify(sp.integrate(integrand, (w, 1, R**2))/(R**2 - 1))
ok('H7 F = f_- + gt ell_inf exactly, gt = int_0^1 (VF)(c(s)) ds', sp.simplify(sp.expand(F - (fm + gt*ell))) == 0)
ok('H8 gt is smooth across Char: a polynomial in R, sin th, cos th', sp.simplify(gt).is_polynomial(R))
gt_num = sp.Integral(V(F).subs(R, Rs), (s, 0, 1))
pt = {R: sp.Rational(11, 10), th: sp.Rational(7, 10)}
ok('H9 direct quadrature in s agrees with gt at a sample point (30 digits)',
   abs(sp.N(gt_num.subs(pt), 40) - sp.N(gt.subs(pt), 40)) < sp.Float('1e-30'))
e = sp.symbols('e', positive=True)
ok('H10 F <= 0 on Char: F = -cos^2 th at R = 1', sp.simplify(F.subs(R, 1) + sp.cos(th)**2) == 0)
ok('H11 F > 0 at th = pi/2, R = 1 + e, arbitrarily near Char: the first form fails',
   sp.expand(F.subs({th: sp.pi/2, R: 1 + e})).is_positive is True)
# negative controls
Rw = sp.sqrt(1 + (1 + s)*(R**2 - 1))               # wrong direction exp(+s ell V)
p0 = {R: sp.Rational(6, 5), th: sp.pi/2}
ok('N1 control: the wrong direction ends off Char, ell_inf = 2 ell_inf(p) != 0',
   sp.simplify(ell.subs(R, Rw).subs(s, 1) - 2*ell) == 0 and ell.subs(p0) != 0)
ok('N2 control: and there F > 0, so the f_- it gives is not <= 0', sp.N(F.subs(R, Rw.subs(s, 1)).subs(p0), 30) > 0)
ok('N3 control: F/ell_inf alone is unbounded near Char where F < 0 (the cut-off psi_ell is needed)',
   sp.limit((F/ell).subs({th: 0, R: 1 + e}), e, 0, '+') == -sp.oo)
ok('N4 control: dropping f_- breaks the split', sp.simplify(sp.expand(F - gt*ell)) != 0)
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
