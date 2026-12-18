#!/usr/bin/env python3
"""RR34 check 1 (sympy, exact): the SU(2) identification and the Hopf identities of
prop:after-shell-classes (61-after-shell.md, lines 42-79), and the identity r^2 d_i = x_i r d_r + sum_j x_j Omega_ji
of eq:after-shell-gain (line 410).

(a) With (z1, z2) -> matrix whose COLUMNS are (z1, -conj z2), (z2, conj z1), right multiplication by
    diag(e^{it}, e^{-it}) gives (e^{it} z1, e^{-it} z2): the anti-diagonal action, not the diagonal one.
    With the pairs as ROWS (first column (z1, z2)) it gives (e^{it} z1, e^{it} z2): the diagonal action.
(b) For the rows identification, sigma_k := -i tr(tau_k g^{-1} dg) (so g^{-1}dg = (i/2) sum sigma_k tau_k):
    (1/4) sum sigma_k^2 = round metric, (1/4) sigma3^2 = eta^2, (1/4)(sigma1^2+sigma2^2) = dth^2 + c^2 s^2 (dphi1-dphi2)^2,
    and the dphi1 dphi2 coefficient of (1/4)(e^{2B}(s1^2+s2^2) + e^{-4B} s3^2) is 2 c^2 s^2 (e^{-4B} - e^{2B}).
(c) r^2 d_i = x_i r d_r + sum_j x_j Omega_ji with Omega_ji = x^j d_i - x^i d_j, in R^4.
"""
import sympy as sp

th, p1, p2, t, B = sp.symbols('theta phi1 phi2 t B', real=True)
c, s = sp.cos(th), sp.sin(th)
z1 = c * sp.exp(sp.I * p1)
z2 = s * sp.exp(sp.I * p2)
cj = sp.conjugate
D = sp.diag(sp.exp(sp.I * t), sp.exp(-sp.I * t))

# (a) columns vs rows
Mcol = sp.Matrix([[z1, z2], [-cj(z2), cj(z1)]])      # columns (z1, -conj z2), (z2, conj z1)
Mrow = sp.Matrix([[z1, -cj(z2)], [z2, cj(z1)]])      # rows (z1, -conj z2), (z2, conj z1)
for name, M in (('columns', Mcol), ('rows', Mrow)):
    assert sp.simplify(M.det() - 1) == 0
    N = sp.simplify(M * D)
    if name == 'columns':
        nz1, nz2 = N[0, 0], N[0, 1]
    else:
        nz1, nz2 = N[0, 0], N[1, 0]
    r1 = sp.simplify(nz1 / z1)
    r2 = sp.simplify(nz2 / z2)
    print(f"{name:8s}: right mult. by diag(e^it, e^-it) sends (z1, z2) -> ({r1}*z1, {r2}*z2)")
r1c = sp.simplify((Mcol * D)[0, 1] / z2)
assert sp.simplify(r1c - sp.exp(-sp.I * t)) == 0, "columns version: z2 -> e^{-it} z2 (anti-diagonal)"
assert sp.simplify((Mrow * D)[1, 0] / z2 - sp.exp(sp.I * t)) == 0, "rows version: diagonal"

# (b) Maurer-Cartan forms for the rows identification
coords = (th, p1, p2)
tau = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
g = Mrow
ginv = sp.simplify(g.inv())
sig = []  # sig[k][a] = component of sigma_k on d(coords[a])
for k in range(3):
    row = []
    for a in coords:
        val = sp.simplify(sp.expand(-sp.I * (tau[k] * ginv * g.diff(a)).trace()))
        val = sp.simplify(val.rewrite(sp.cos))
        assert sp.simplify(sp.im(sp.expand_complex(val))) == 0
        row.append(sp.simplify(sp.re(sp.expand_complex(val))))
    sig.append(row)
print("sigma_k components on (dtheta, dphi1, dphi2):")
for k in range(3):
    print("  sigma", k + 1, ":", sig[k])

def quad(forms, weights):
    Q = sp.zeros(3, 3)
    for f, w in zip(forms, weights):
        v = sp.Matrix(f)
        Q += w * v * v.T
    return sp.simplify(Q)

round_ = sp.diag(1, c**2, s**2)
assert sp.simplify(quad(sig, [sp.Rational(1, 4)] * 3) - round_) == sp.zeros(3, 3)
eta = sp.Matrix([0, c**2, s**2])
assert sp.simplify(quad([sig[2]], [sp.Rational(1, 4)]) - eta * eta.T) == sp.zeros(3, 3)
dd = sp.Matrix([0, 1, -1])
rhs = sp.diag(1, 0, 0) + c**2 * s**2 * dd * dd.T
assert sp.simplify(quad(sig[:2], [sp.Rational(1, 4)] * 2) - rhs) == sp.zeros(3, 3)
Q = quad(sig, [sp.exp(2 * B) / 4, sp.exp(2 * B) / 4, sp.exp(-4 * B) / 4])
coef = sp.simplify(2 * Q[1, 2])   # coefficient of dphi1 dphi2 in the quadratic form
assert sp.simplify(coef - 2 * c**2 * s**2 * (sp.exp(-4 * B) - sp.exp(2 * B))) == 0
# sigma3 is dual to the generator d_phi1 + d_phi2 of the diagonal action (up to the factor 2)
print("sigma3(d_phi1 + d_phi2) =", sp.simplify(sig[2][1] + sig[2][2]))
print("(b) Hopf identities and the squash coefficient: OK")

# (c) r^2 d_i = x_i r d_r + sum_j x_j Omega_ji, Omega_ji = x^j d_i - x^i d_j
x = sp.symbols('x1:5', real=True)
F = sp.Function('F')(*x)
r2 = sum(xi**2 for xi in x)
for i in range(4):
    lhs = r2 * sp.diff(F, x[i])
    rdr = sum(xj * sp.diff(F, xj) for xj in x)
    om = sum(x[j] * (x[j] * sp.diff(F, x[i]) - x[i] * sp.diff(F, x[j])) for j in range(4))
    assert sp.simplify(lhs - (x[i] * rdr + om)) == 0
print("(c) r^2 d_i = x_i r d_r + sum_j x_j Omega_ji: OK")
print("ALL OK")
