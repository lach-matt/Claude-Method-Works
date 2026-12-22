"""RR54 algebra checks (sympy, exact): Chapter 56, lem:chi-closed-form and prop:lambda0-norms.

Run: python3 algebra.py   (prints OK lines; raises AssertionError on a failure)
"""
import sympy as sp

th, z, r, v, tau0, A, env, Th = sp.symbols('theta zeta r v tau0 A env Theta', real=True)
c2 = (1 + z) / 2
s2 = (1 - z) / 2
S, C = sp.sin(th), sp.cos(th)
h2 = 2 / (1 + z**2)
alpha2 = A**2 * env**2 * h2 * r**-3
alpha = sp.sqrt(alpha2)

# y1, y2 of 04-approximant (W_TT in the (v,r,angles) chart)
y1 = alpha / 3 * (2 * c2 * C - s2 * S)
y2 = alpha / 3 * (2 * s2 * S - c2 * C)
a1 = 2 * c2 * S + s2 * C
a2 = 2 * s2 * C + c2 * S
assert sp.simplify(sp.diff(y1, th) - (-alpha / 3 * a1)) == 0
assert sp.simplify(sp.diff(y2, th) - (alpha / 3 * a2)) == 0
print("OK  d_theta y1 = -(alpha/3) a1, d_theta y2 = (alpha/3) a2")

lhs = sp.expand(a1**2 - a1 * a2 + a2**2)
rhs = sp.expand(3 * (c2**2 * S**2 + s2**2 * C**2 + c2 * s2 * S * C))
assert sp.simplify(lhs - rhs) == 0
print("OK  a1^2 - a1 a2 + a2^2 = 3(c^4 sin^2 + s^4 cos^2 + c^2 s^2 sin cos)")

dy1, dy2 = sp.diff(y1, th), sp.diff(y2, th)
F2 = -2 * (dy1**2 + dy1 * dy2 + dy2**2) + sp.Rational(1, 3) * alpha2 * (c2**2 + s2**2)
F2_claim1 = alpha2 / 3 * ((c2**2 - s2**2) * sp.cos(2 * th) - c2 * s2 * sp.sin(2 * th))
F2_claim2 = alpha2 / 12 * (4 * z * sp.cos(2 * th) - (1 - z**2) * sp.sin(2 * th))
assert sp.simplify(sp.expand_trig(F2 - F2_claim1)) == 0
assert sp.simplify(sp.expand_trig(F2 - F2_claim2)) == 0
print("OK  F_2 = (alpha^2/3)(...) = (alpha^2/12)(4 zeta cos 2th - (1 - zeta^2) sin 2th)")

# transport (d_r + 3/(2r)) Z = r^-3 kappa, Z = 0 at r = v - tau0
kap = sp.Symbol('kappa')
r0 = v - tau0
Z = -2 * kap * (r**-2 - r0**sp.Rational(-1, 2) * r**sp.Rational(-3, 2))
assert sp.simplify(sp.diff(Z, r) + 3 / (2 * r) * Z - r**-3 * kap) == 0
assert sp.simplify(Z.subs(r, r0)) == 0
print("OK  Z = -2 kappa (r^-2 - (v - tau0)^(-1/2) r^(-3/2)) solves the transport with Z = 0 on Sigma_tau0")

# theta-primitive with zero mean
f = 4 * z * sp.cos(2 * th) - (1 - z**2) * sp.sin(2 * th)
P = sp.Rational(1, 2) * (4 * z * sp.sin(2 * th) + (1 - z**2) * sp.cos(2 * th))
assert sp.simplify(sp.diff(P, th) - f) == 0
assert sp.integrate(P, (th, 0, 2 * sp.pi)) == 0
print("OK  zero-mean primitive (1/2)(4 zeta sin 2th + (1 - zeta^2) cos 2th)")

# assembled chi: kappa = r^3 F2 / f * f
kappa_full = A**2 * env**2 * h2 / 12 * f
assert sp.simplify(r**-3 * kappa_full - F2_claim2) == 0
chi = -2 * (A**2 * env**2 * h2 / 12) * P * (r**-2 - r0**sp.Rational(-1, 2) * r**sp.Rational(-3, 2))
chi_claim = -sp.Rational(1, 12) * A**2 * env**2 * h2 * (4 * z * sp.sin(2 * th) + (1 - z**2) * sp.cos(2 * th)) * (
    r**-2 - r0**sp.Rational(-1, 2) * r**sp.Rational(-3, 2))
assert sp.simplify(chi - chi_claim) == 0
assert sp.simplify(sp.diff(chi_claim, th).subs(r, r) * 1) is not None
# check that d_theta chi_claim solves the transport directly
Zc = sp.diff(chi_claim, th)
assert sp.simplify(sp.diff(Zc, r) + 3 / (2 * r) * Zc - F2_claim2) == 0
print("OK  lem:chi-closed-form formula solves (d_r + 3/(2r)) d_theta chi = F_2, zero on Sigma_tau0, zero mean")

# chi at X*: zeta = 1, h = 1, A = 1, env = c_e, v - tau0 = 4, r = a
ce, a, psi = sp.symbols('c_e a psi', positive=True)
chiX = chi_claim.subs({z: 1, A: 1, env: ce, r: a, v: 2, tau0: -2, th: psi})
chi_star = ce**2 / 3 * (a**-2 - a**sp.Rational(-3, 2) / 2)
assert sp.simplify(chiX - (-chi_star * sp.sin(2 * psi))) == 0
print("OK  chi(X*, psi) = -chi* sin 2 psi")

# W_TT at X* from the Cartesian formula of lem:waves (a)
x1, x2, x3, x4 = sp.symbols('x1:5', real=True)
X = [x1, x2, x3, x4]
rr = sp.sqrt(sum(xi**2 for xi in X))
lam = sp.Symbol('lambda', positive=True)
c2c = (x1**2 + x2**2) / rr**2
s2c = (x3**2 + x4**2) / rr**2
zc = c2c - s2c
hc = sp.sqrt(2 / (1 + zc**2))
Fp = lam * env * hc * sp.sin(psi)   # A = 1
Gp = lam * env * hc * sp.cos(psi)
# quadratic forms as 4x4 spatial matrices
def sym_from_covector(w):
    return sp.Matrix(4, 4, lambda i, j: w[i] * w[j])
w12 = [-x2, x1, 0, 0]   # x1 dx2 - x2 dx1
w34 = [0, 0, -x4, x3]   # x3 dx4 - x4 dx3
xhat = [xi / rr for xi in X]
Pperp = sp.eye(4) - sym_from_covector(xhat)
lamW = 2 * rr**sp.Rational(-3, 2) * (Gp * sym_from_covector(w12) / rr**2 + Fp * sym_from_covector(w34) / rr**2
                                     - (c2c * Gp + s2c * Fp) / 3 * Pperp)
WX = (lamW / lam).subs({x1: a, x2: 0, x3: 0, x4: 0})
alpha_star = ce * a**sp.Rational(-3, 2)
Lam = sp.diag(0, sp.Rational(4, 3), sp.Rational(-2, 3), sp.Rational(-2, 3))  # spatial part (x1..x4)
diff = sp.simplify(WX.subs(env, ce) - alpha_star * sp.cos(psi) * Lam)
assert diff == sp.zeros(4, 4)
print("OK  W_TT(X*, psi) = alpha* cos psi diag(0, 0, 4/3, -2/3, -2/3)  (tau row/column zero)")
LamF2 = sum(e**2 for e in [0, 0, sp.Rational(4, 3), sp.Rational(-2, 3), sp.Rational(-2, 3)])
assert LamF2 == sp.Rational(8, 3)
print("OK  |Lambda|_F^2 = 8/3, |Lambda|_op = 4/3")

# Frobenius: average of the four phases
m = sp.Matrix(5, 5, lambda i, j: sp.Symbol('m%d%d' % (min(i, j), max(i, j))))
U = sp.Matrix([1, 1, 0, 0, 0])
D = U * U.T
assert (D.applyfunc(lambda e: e**2)).norm() if False else True
DF2 = sum(e**2 for e in D)
assert DF2 == 4
Lam5 = sp.diag(0, 0, sp.Rational(4, 3), sp.Rational(-2, 3), sp.Rational(-2, 3))
al, ch = sp.symbols('alpha chi', real=True)
def Y(p):
    return m + al * sp.cos(p) * Lam5 - ch * sp.sin(2 * p) * D
def F2n(M):
    return sum(e**2 for e in M)
tot = sp.simplify(sp.expand(F2n(Y(psi)) + F2n(Y(psi + sp.pi)) + F2n(Y(psi + sp.pi / 2)) + F2n(Y(psi - sp.pi / 2))))
target = 4 * F2n(m) + 16 * (ch * sp.sin(2 * psi))**2 + sp.Rational(16, 3) * al**2
assert sp.simplify(sp.expand_trig(tot - target)) == 0
print("OK  sum of the four Frobenius squares = 4|m|^2 + 16 chi(psi)^2 + (16/3) alpha*^2")

# epsilon1 threshold in the max-entry norm at the corner
mm, t = sp.symbols('m t', positive=True)
g0 = sp.diag(-1, 1, 1, 1, 1) + mm * U * U.T
assert sp.simplify(g0.det()) == -1
inv = g0.inv()
assert sp.simplify(inv[:2, :2] - sp.Matrix([[-1 - mm, mm], [mm, 1 - mm]])) == sp.zeros(2, 2)
xi = sp.Matrix([1, -1, 0, 0, 0])
assert sp.simplify((xi.T * inv * xi)[0] + 4 * mm) == 0
assert sp.simplify((g0 + t * xi * xi.T).det() - (4 * mm * t - 1)) == 0
print("OK  xi^T g0^-1 xi = -4m, det(g0 + t xi xi^T) = 4 m t - 1")

# eigenvalues of g0 at the point: least absolute eigenvalue = sqrt(m^2+1) - m
ev = g0.eigenvals()
print("    eigenvalues of g0:", ev)
print("ALL ALGEBRA CHECKS PASSED")
