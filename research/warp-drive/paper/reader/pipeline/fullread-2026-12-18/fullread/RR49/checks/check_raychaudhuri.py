"""RR49 check of eq:civp-axes-raychaudhuri.

Part 1 (symbolic, two angles): for g = -2W(du dv + dv du) + gam(. - b du, . - b du) with all
functions generic in (u, v, x, y), the full Ricci component
    Ric_vv = -d_v tr chi + d_v ln W * tr chi - |chi|^2 ,   chi := 1/2 d_v gam,
traces and norms in gam (W = Omega^2, so d_v ln W = 2 d_v ln Omega).  This identity holds in
any dimension of the sections; Part 2 uses it with three.

Part 2 (exact rationals, three angles): along one generator take gam(v) a random positive
3x3 polynomial matrix, gam0 = I (a point of the round sphere in normal coordinates suffices,
only det gam0 enters), ytil := (det gam / det gam0)^(1/6) = (mu_gam/mu_gam0)^(1/3),
gamhat := ytil^-2 gam (so det gamhat = det gam0), and checks
    -d_v trchi + 2 d_v lnOm trchi - |chi|^2  ==  -3 ( ytil'' - 2 d_v lnOm ytil' + 1/3 * 1/4 |d_v gamhat|^2 ytil ) / ytil
so Ric_vv = q_in is exactly eq:civp-axes-raychaudhuri.
Run: python3 check_raychaudhuri.py
"""
import itertools
import random
import sympy as sp

u, v, x, y = X = sp.symbols('u v x y')
W = sp.Function('W')(*X)
b1, b2 = sp.Function('b1')(*X), sp.Function('b2')(*X)
g11, g12, g22 = (sp.Function(n)(*X) for n in ('g11', 'g12', 'g22'))
gam = sp.Matrix([[g11, g12], [g12, g22]])
b = sp.Matrix([b1, b2])
g = sp.zeros(4, 4)
g[0, 1] = g[1, 0] = -2 * W
bl = gam * b
g[0, 0] = (b.T * gam * b)[0]
for A in range(2):
    g[0, 2 + A] = g[2 + A, 0] = -bl[A]
    for B in range(2):
        g[2 + A, 2 + B] = gam[A, B]
gami = gam.inv()
gi = sp.zeros(4, 4)
gi[0, 1] = gi[1, 0] = -1 / (2 * W)
for A in range(2):
    gi[1, 2 + A] = gi[2 + A, 1] = -b[A] / (2 * W)
    for B in range(2):
        gi[2 + A, 2 + B] = gami[A, B]
n = 4
Gam = [[[sp.S(0)] * n for _ in range(n)] for _ in range(n)]
for l, m, k in itertools.product(range(n), repeat=3):
    Gam[l][m][k] = sum(gi[l, r] * (sp.diff(g[r, m], X[k]) + sp.diff(g[r, k], X[m])
                                    - sp.diff(g[m, k], X[r])) for r in range(n)) / 2
m = k = 1
Ric_vv = (sum(sp.diff(Gam[l][m][k], X[l]) for l in range(n)) - sum(sp.diff(Gam[l][l][m], X[k]) for l in range(n))
          + sum(Gam[l][l][s] * Gam[s][m][k] for l in range(n) for s in range(n))
          - sum(Gam[l][k][s] * Gam[s][l][m] for l in range(n) for s in range(n)))
chi = gam.diff(v) / 2
trchi = (gami * chi).trace()
normchi = (gami * chi * gami * chi).trace()
claim = -sp.diff(trchi, v) + sp.diff(sp.log(W), v) * trchi - normchi
# compare at random rational values of the jets (exact): substitute derivatives by random numbers
random.seed(4931)
d = sp.expand((Ric_vv - claim).doit())
derivs = sorted(d.atoms(sp.Derivative), key=lambda e: -len(e.variables))
vals = {dd: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for dd in derivs}
base = {W: sp.Rational(3, 2), b1: sp.Rational(1, 3), b2: sp.Rational(-2, 5),
        g11: 2, g12: sp.Rational(1, 3), g22: sp.Rational(5, 4)}
for trial in range(3):
    vals = {dd: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for dd in derivs}
    val = d.subs(vals).subs(base)
    assert sp.simplify(val) == 0, val
print('Part 1: Ric_vv = -d_v trchi + d_v ln(Omega^2) trchi - |chi|^2 (3 random exact jets): OK')

# Part 2
t = sp.Symbol('t')
random.seed(17)


def rpoly():
    return sum(sp.Rational(random.randint(-5, 5), random.randint(1, 4)) * t**i for i in range(1, 4))


Mv = sp.Matrix(3, 3, lambda i, j: 0)
for i in range(3):
    for j in range(i, 3):
        Mv[i, j] = Mv[j, i] = rpoly()
gam3 = sp.eye(3) * 3 + Mv  # positive definite near t = 0
lnOm = rpoly()
t0 = sp.Rational(1, 7)
ytil = gam3.det() ** sp.Rational(1, 6)
gamhat = gam3 / ytil**2
gi3 = gam3.inv()
chi3 = gam3.diff(t) / 2
trchi3 = (gi3 * chi3).trace()
lhs = -sp.diff(trchi3, t) + 2 * sp.diff(lnOm, t) * trchi3 - (gi3 * chi3 * gi3 * chi3).trace()
ghi = gamhat.inv()
dgh = gamhat.diff(t)
normdgh = (ghi * dgh * ghi * dgh).trace()
rhs = -3 * (sp.diff(ytil, t, 2) - 2 * sp.diff(lnOm, t) * sp.diff(ytil, t)
            + sp.Rational(1, 3) * sp.Rational(1, 4) * normdgh * ytil) / ytil
for tt in (t0, sp.Rational(-1, 5), sp.Rational(1, 11)):
    diff = sp.N((lhs - rhs).subs(t, tt), 40)
    assert abs(diff) < sp.Float('1e-30'), diff
    assert abs(sp.N(gamhat.det().subs(t, tt), 40) - 1) < 1e-30
print('Part 2: Ric_vv = q_in  <=>  eq:civp-axes-raychaudhuri (n = 3, 40-digit check at 3 points): OK')
# the constant 1/12 of eq:loc-axis-cone: (1/3)(1/4) = 1/12
assert sp.Rational(1, 3) * sp.Rational(1, 4) == sp.Rational(1, 12)
print('ALL OK')
