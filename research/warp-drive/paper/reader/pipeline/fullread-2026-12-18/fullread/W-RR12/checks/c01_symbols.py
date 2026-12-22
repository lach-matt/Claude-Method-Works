"""W-RR12 check 01: the symbol identities the repair of RR12-M1 uses (sympy 1.14, exact).

(1) For z = 1 + iy, with t := Re(1/z) and l := Im z/|z|^2 = y/(1 + y^2):
      t - 1 = -y l,   Re G_z = G_1,   Re(z^-1 G_z) = G_1 - y l sigma(A),   Re(z * z^-1 G_z) = G_1,
    near F_K (G_z = 2 z xi + (1 + 2R) xi^2 + |eta|^2) and near F_I (G_z = x^2(-z xi + 1/2 xi^2 + |eta|^2 + 1/4 x^2 xi^2)).
(2) The fibre differential of G_1 vanishes only where G_1 < 0, so p-hat = G_1/w_m defines Sigma_1 at finite
    frequencies over sf: in both charts, and for a general linear form plus a positive definite quadratic form
    (critical value -v.Q^-1.v).  Negative control: with an indefinite Q the critical point can lie on {q = 0}.
(3) Adjoint: Re(conj(lam) conj(g)) = Re(lam g), and sigma H(-b - 1) = H b for sigma = -1.
"""
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


y, R, x = sp.symbols('y R x_I', real=True)
xi, e1, e2, e3 = sp.symbols('xi eta1 eta2 eta3', real=True)
eta2 = e1**2 + e2**2 + e3**2
z = 1 + sp.I*y
t = sp.re(1/z)
ell = sp.im(z)/sp.Abs(z)**2
check("t - 1 = -y l", sp.simplify(t - 1 + y*ell) == 0)
check("l = y/(1 + y^2)", sp.simplify(ell - y/(1 + y**2)) == 0)

charts = {
    'F_K': (lambda zz: 2*zz*xi + (1 + 2*R)*xi**2 + eta2, (1 + 2*R)*xi**2 + eta2),
    'F_I': (lambda zz: x**2*(-zz*xi + sp.Rational(1, 2)*xi**2 + eta2 + sp.Rational(1, 4)*x**2*xi**2),
            x**2*(sp.Rational(1, 2)*xi**2 + eta2 + sp.Rational(1, 4)*x**2*xi**2)),
}
for name, (G, sA) in charts.items():
    G1 = G(1)
    Gz = sp.expand(G(z))
    check(f"{name}: G_z = z G' + sigma(A) (affine in z)", sp.simplify(Gz - (z*(G(1) - sA) + sA)) == 0)
    check(f"{name}: Re G_z = G_1 for Re z = 1", sp.simplify(sp.re(Gz) - G1) == 0)
    check(f"{name}: Re(z^-1 G_z) = G_1 - y l sigma(A)",
          sp.simplify(sp.re(sp.expand(Gz/z)) - (G1 - y*ell*sA)) == 0)
    check(f"{name}: Re(z * (z^-1 G_z)) = G_1  (lambda_z = z)", sp.simplify(sp.re(sp.expand(z*(Gz/z))) - G1) == 0)
    check(f"{name}: Im(z^-1 G_z) = -l sigma(A)  (the l of (R2))",
          sp.simplify(sp.im(sp.expand(Gz/z)) + ell*sA) == 0)

# (2) critical points of G_1 in the fibre
GK = 2*xi + (1 + 2*R)*xi**2 + eta2
crit = sp.solve([sp.diff(GK, v) for v in (xi, e1, e2, e3)], [xi, e1, e2, e3], dict=True)
check("F_K: one fibre-critical point", len(crit) == 1)
cv = sp.simplify(GK.subs(crit[0]))
print("  F_K critical value:", cv)
check("F_K: critical value -1/(1 + 2R) < 0 for R >= 0", sp.simplify(cv + 1/(1 + 2*R)) == 0)
GI = -xi + sp.Rational(1, 2)*xi**2 + eta2 + sp.Rational(1, 4)*x**2*xi**2      # G_1 / x_I^2
crit = sp.solve([sp.diff(GI, v) for v in (xi, e1, e2, e3)], [xi, e1, e2, e3], dict=True)
check("F_I: one fibre-critical point", len(crit) == 1)
cv = sp.simplify(GI.subs(crit[0]))
print("  F_I critical value of G_1/x_I^2:", cv)
check("F_I: critical value -1/(2 + x_I^2) < 0", sp.simplify(cv + 1/(2 + x**2)) == 0)
check("o_sf lies in Sigma_1 and d_xi G_1 = 2 there (F_K), -x_I^2 (F_I)",
      GK.subs({xi: 0, e1: 0, e2: 0, e3: 0}) == 0
      and sp.diff(GK, xi).subs({xi: 0, e1: 0, e2: 0, e3: 0}) == 2
      and sp.diff(x**2*GI, xi).subs({xi: 0, e1: 0, e2: 0, e3: 0}) == -x**2)
# general statement: q = 2 v.zeta + zeta^T Q zeta, Q > 0 (2 x 2 symbolic), critical value = -v^T Q^-1 v < 0
a, b, c, v1, v2, s1, s2 = sp.symbols('a b c v1 v2 s1 s2', real=True)
Q = sp.Matrix([[a, b], [b, c]])
vv = sp.Matrix([v1, v2])
ss = sp.Matrix([s1, s2])
q = (2*vv.T*ss + ss.T*Q*ss)[0]
sol = sp.solve([sp.diff(q, s1), sp.diff(q, s2)], [s1, s2], dict=True)[0]
crit_val = sp.simplify(q.subs(sol))
check("general: critical value = -v^T Q^-1 v", sp.simplify(crit_val + (vv.T*Q.inv()*vv)[0]) == 0)
# with Q > 0 (a > 0, ac - b^2 > 0) and v != 0 this is < 0: v^T Q^-1 v = (c v1^2 - 2b v1 v2 + a v2^2)/(ac - b^2)
num = sp.expand((vv.T*Q.adjugate()*vv)[0])
check("v^T adj(Q) v = c v1^2 - 2 b v1 v2 + a v2^2 (positive definite when Q is)",
      sp.simplify(num - (c*v1**2 - 2*b*v1*v2 + a*v2**2)) == 0)
# negative control: Q indefinite, v in a null direction of Q^-1: the critical point lies on {q = 0}
Qn = sp.diag(1, -1)
vn = sp.Matrix([1, 1])
qn = (2*vn.T*ss + ss.T*Qn*ss)[0]
soln = sp.solve([sp.diff(qn, s1), sp.diff(qn, s2)], [s1, s2], dict=True)[0]
val_n = qn.subs(soln)
print("  negative control (indefinite Q): critical value", val_n)
check("negative control: with Q indefinite, Sigma = {q = 0} can be singular (critical value 0)", val_n == 0)

# (3) adjoint bookkeeping
lr, li, gr, gi, Hb = sp.symbols('lr li gr gi Hb', real=True)
lam = lr + sp.I*li
g = gr + sp.I*gi
check("Re(conj(lam) conj(g)) = Re(lam g)", sp.simplify(sp.re(sp.conjugate(lam)*sp.conjugate(g)) - sp.re(lam*g)) == 0)
# H is a derivation, so H(-b - 1) = -H b; with sigma = -1, sigma H(-b - 1) = H b
bb = sp.Function('b')(R, xi)
Hop = lambda f: sp.diff(f, R) + 3*sp.diff(f, xi)          # any vector field
check("sigma H(-b - 1) = H b for sigma = -1", sp.simplify(-Hop(-bb - 1) - Hop(bb)) == 0)

print("ALL PASS" if ok else "SOME FAIL")
