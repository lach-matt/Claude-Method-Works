"""Second reader, RR52: (1) negative controls for the referee's identity checks; (2) the principal-part term
of the order-m mean forcing named in RR52-m1; (3) the stage cost count of lem:layer-flat (b)."""
import sympy as sp

# (1) prop:eq-horizon (c): the referee's identity, and two mutated versions that must fail
mu, rq = sp.symbols('mu r_q', positive=True)
dh = sp.sqrt(mu) - rq
thp = lambda R: 3 * (R**2 - mu) / (R * (R**2 + mu))
def resid(fac):
    return sp.simplify(-thp(rq) - 3 * dh / mu - 3 * dh**2 * fac / (mu * rq * (mu + rq**2)))
print("identity residual:", resid(mu + sp.sqrt(mu) * rq + rq**2))
print("mutant 1 residual is nonzero:", resid(mu + rq**2) != 0)
print("mutant 2 residual is nonzero:", resid(mu + 2 * sp.sqrt(mu) * rq + rq**2) != 0)
# strictness used in RR52-n1: |theta+_0| / (c_theta |r - sqrt mu|) > 1 for r != sqrt mu, r <= R, mu <= M
r, R, M = sp.symbols('r R M', positive=True)
ratio = (r + sp.sqrt(mu)) / r * (R**2 + M) / (r**2 + mu)
print("n1 ratio at r=1, mu=4, R=3, M=5:", ratio.subs({r: 1, mu: 4, R: 3, M: 5}),
      " at r=R=2, mu=M=1:", ratio.subs({r: 2, R: 2, mu: 1, M: 1}))

# (2) the term of the order-3 principal part linear in d^2 m2 (toy: 2 variables, symmetric 2x2 metrics)
x, y, lam = sp.symbols('x y lambda')
X = [x, y]
def symfun(name):
    a, b, c = [sp.Function(name + s)(x, y) for s in ('11', '12', '22')]
    return sp.Matrix([[a, b], [b, c]])
g0 = sp.Matrix([[0, 1], [1, sp.Function('f')(x, y)]])     # g0^{vv} = 0 analogue
m1, m2 = symfun('a'), symfun('b')
gbar = g0 + lam * m1 + lam**2 * m2
ginv = sp.simplify(g0.inv())
# Neumann series to order lambda^1: gbar^{-1} = g0^{-1} - lam g0^{-1} m1 g0^{-1} + O(lam^2)
ginv_ser = ginv - lam * ginv * m1 * ginv
P = lambda c, d: -sp.Rational(1, 2) * sum(ginv_ser[a, b] * sp.diff(gbar[c, d], X[a], X[b]) for a in range(2) for b in range(2))
m1up = ginv * m1 * ginv
ok = True
for c in range(2):
    for d in range(2):
        coef3 = sp.expand(P(c, d)).coeff(lam, 3)
        want = sp.Rational(1, 2) * sum(m1up[a, b] * sp.diff(m2[c, d], X[a], X[b]) for a in range(2) for b in range(2))
        ok &= sp.simplify(coef3 - sp.expand(want)) == 0
print("order lambda^3 principal part = +1/2 m1^{ab} d_a d_b m2 (exactly, in this truncation):", ok)

# (3) cost count: costs of lem:layer-flat for the inputs of the stage-m mean forcing, at order i
def cost_mean(j, order): return order + 2 * j + 1            # (b): m_j, phi_j
def cost_osc(j, order): return order + 2 * j - 2             # (a): g^_j, theta-derivatives counted
for m in range(2, 8):
    for i in range(0, 5):
        worst_mean = max(cost_mean(j, i + 2) for j in range(1, m))          # two derivatives on m_j, j < m
        worst_phase = max(cost_mean(j, i + 2) for j in range(1, m))         # second derivatives of phi_j, j < m
        worst_osc = max(cost_osc(l, i + 2) for l in range(1, m + 1))        # g^_l, l <= m, two derivatives
        That = cost_osc(m + 1, i + 1)                                       # d_theta g^_(m+1) at order i
        assert max(worst_mean, worst_phase) == i + 2 * m + 1
        assert worst_osc == i + 2 * m and That == i + 2 * m + 1
        # the conclusion: data at order i + 1 of stage m cost (i + 1) + 2m; forcing i + 2m + 1
        assert max(i + 1 + 2 * m, i + 2 * m + 1) == cost_mean(m, i)
print("cost count: forcing of the stage-m mean equation costs i + 2m + 1 (not i + 2m), the bound of (b) unchanged")
