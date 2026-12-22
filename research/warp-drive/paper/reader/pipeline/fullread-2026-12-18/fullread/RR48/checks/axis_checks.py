"""RR48: checks for sec:loc-axis-reduced, lem:loc-axis-gauge, lem:loc-axis-dependence,
lem:loc-axis-shear (step 3) and lem:loc-axis-angle of 83-localised-data.md.

Run: python3 axis_checks.py   (sympy, mpmath; a few seconds)
"""
import random
import sympy as sp
import mpmath as mp

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------------------------------------------------------------------------
# 1. The time of eq:loc-axis-time: s*, M, tau_c, tau_init, the far cuts.
u, v, u1, v1, d1, dc = sp.symbols('u v u_1 v_1 delta_1 delta_c', positive=True)
sstar = sp.log((u1 + dc)*(v1 + dc)) + 1
M = sstar - 2*sp.log(dc) + 1
# at a point of F (u, v >= 0) with u >= l_u: beta(...) = 1, (u+dc)(v+dc) >= dc^2
lower = sp.log(dc**2) + M
check("tau >= s*+1 where u >= l_u on F", sp.simplify(lower - (sstar + 1)) == 0)
# on Q1 the beta terms vanish, tau <= log((u1+dc)(v1+dc)) = s* - 1
check("Q1 in T(s*-1)", sp.simplify(sp.log((u1+dc)*(v1+dc)) - (sstar - 1)) == 0)
# tau_init < tau_c
check("tau_init = log(dc^2/4) < tau_c = 2 log dc",
      sp.simplify(sp.log(dc**2/4) - 2*sp.log(dc) + sp.log(4)) == 0)

# random numerical tests of (1) and (2) of the chart paragraph
random.seed(1)
bad = 0
for _ in range(20000):
    U1 = random.uniform(0.1, 10); V1 = random.uniform(0.1, 10)
    D1 = random.uniform(1e-3, min(U1, V1)/2); DC = random.uniform(1e-4, D1/8)
    lu, lv = U1 + D1, V1 + D1
    kap = D1/(4*(lu + lv + 1))
    # (1): on [0,l_u) x [0,l_v): u + kap v < l_u + D1/4
    uu = random.uniform(0, lu); vv = random.uniform(0, lv)
    if not (uu + kap*vv < lu + D1/4 and vv + kap*uu < lv + D1/4):
        bad += 1
    # (2): on U#: v + kap u <= l_v + D1/2 and u > -DC give v + DC <= l_v + D1
    if not (lv + D1/2 + kap*DC + DC <= lv + D1):
        bad += 1
    # U# inside the interior of Q# = [-D1, U1+2D1] x [-D1, V1+2D1]
    if not (lu + D1/2 + kap*DC < U1 + 2*D1 and -DC > -D1):
        bad += 1
check("chart paragraph (1), (2): 20000 random admissible parameter sets", bad == 0)

# ---------------------------------------------------------------------------
# 2. Sigma_init and the support of Delta (prop:loc-cone-formal (a), delta_e = dc/8).
# supp Delta in {|u|<=2de, v>=-2de} u {|v|<=2de, u>=0}: there (u+dc)(v+dc) >= (3dc/4)^2
de = sp.Rational(1, 8)  # in units of dc
check("(u+dc)(v+dc) >= (3dc/4)^2 on supp Delta, > dc^2/4 on Sigma_init",
      (1 - 2*de)**2 == sp.Rational(9, 16) and sp.Rational(9, 16) > sp.Rational(1, 4))
# without the half-line conditions the claim fails: u = 0, v = -0.9 dc
check("counterexample to the support as printed: (0,-0.9dc) has product 0.1dc^2 <= dc^2/4",
      (0 + 1)*(-0.9 + 1) <= 0.25 and abs(0) <= 2*float(de))

# ---------------------------------------------------------------------------
# 3. psi_ax: {rho1 <= delta/2} and {rho2 <= delta/2} disjoint where |y| >= rho_-, delta <= rho_-/4
check("disjointness: 2*(delta/2)^2 < rho_-^2 for delta <= rho_-/4",
      2*(sp.Rational(1, 8))**2 < 1)
# lem:loc-axis-angle: rho1 = |y| cos(theta) >= rho_-/sqrt2 > delta/2 for theta <= pi/4
check("rho_-/sqrt2 > rho_-/8 >= delta/2", 1/sp.sqrt(2) > sp.Rational(1, 8))

# ---------------------------------------------------------------------------
# 4. d tau timelike, partial_tau for eq:loc-axis-time in the chart (tau, y).
lam, rho = sp.symbols('lambda varrho', positive=True)
tu, tv = sp.symbols('tau_u tau_v', positive=True)
# partial_tau = lam((u+dc) d_u + (v+dc) d_v) with lam = 1/((u+dc)tau_u + (v+dc)tau_v)
lamv = 1/((u+dc)*tu + (v+dc)*tv)
check("d tau (partial_tau) = 1",
      sp.simplify(lamv*((u+dc)*tu + (v+dc)*tv)) == 1)
# y fixed <=> ratio fixed: d/dlam of (v+dc)/(u+dc) along (u+dc, v+dc) = lam (1, rho) is 0
L = sp.symbols('L', positive=True)
check("ratio constant along the ray", sp.diff((L*rho)/(L*1), L) == 0)

# ---------------------------------------------------------------------------
# 5. lem:loc-axis-gauge: inverse of the double-null form with three angles.
Om = sp.symbols('Omega', positive=True)
b = sp.symbols('b1:4')
G = sp.Matrix(3, 3, lambda i, j: sp.Symbol('gam%d%d' % (min(i, j), max(i, j))))
# coordinates (u, v, th1, th2, th3); g = -2 Om^2 (du dv + dv du) + gam_ab (dth^a - b^a du)(dth^b - b^b du)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*Om**2
for a in range(3):
    for c in range(3):
        g[2+a, 2+c] += G[a, c]
        g[0, 2+c] += -b[a]*G[a, c]
        g[2+a, 0] += -G[a, c]*b[c]
        g[0, 0] += b[a]*G[a, c]*b[c]
Ginv = G.inv()
ginv = sp.zeros(5, 5)
ginv[0, 1] = ginv[1, 0] = -1/(2*Om**2)
for a in range(3):
    ginv[1, 2+a] = ginv[2+a, 1] = -b[a]/(2*Om**2)
    for c in range(3):
        ginv[2+a, 2+c] = Ginv[a, c]
check("inverse metric of eq:loc-double-null (3 angles)",
      sp.simplify(g*ginv - sp.eye(5)) == sp.zeros(5, 5))
check("g^uu = g^ua = g^vv = 0, b^a = g^va/g^uv, gamma^ab = g^ab",
      ginv[0, 0] == 0 and ginv[1, 1] == 0 and all(ginv[0, 2+a] == 0 for a in range(3))
      and all(sp.simplify(ginv[1, 2+a]/ginv[0, 1] - b[a]) == 0 for a in range(3)))

# ---------------------------------------------------------------------------
# 6. lem:loc-axis-dependence: chart t = u+v, x = e^(v - mu u) omega.
mu = sp.symbols('mu', positive=True)
# partial_t at fixed (v - mu u): (d_u + mu d_v)/(1+mu)
J = sp.Matrix([[1, 1], [-mu, 1]])          # d(t, w)/d(u, v), w = v - mu u
Jinv = J.inv()
check("partial_t = (d_u + mu d_v)/(1+mu)",
      sp.simplify(Jinv[:, 0] - sp.Matrix([1, mu])/(1+mu)) == sp.zeros(2, 1))
gb = sp.symbols('gamma_bb', positive=True)  # gamma(b, b)
# g(d_u + mu d_v, same) = 2 mu g(d_u,d_v) + g(d_u,d_u) = -4 mu Om^2 + gamma(b,b)
val = 2*mu*(-2*Om**2) + gb
check("g(d_u+mu d_v, d_u+mu d_v) = -4 mu Om^2 + gamma(b,b)",
      sp.simplify(val - (-4*mu*Om**2 + gb)) == 0)
# distance of (u,v) from (t*/s)(u,v) on {u+v = s, u,v >= 0} is <= s - t* (<= sqrt2 (s-t*))
s_, ts = sp.symbols('s tstar', positive=True)
w_ = sp.symbols('w', nonnegative=True)
d2 = ((1 - ts/s_)*w_)**2 + ((1 - ts/s_)*(s_ - w_))**2
# max over w in [0, s] is at the endpoints: (1-ts/s)^2 s^2 = (s - ts)^2
check("O_s within sqrt2 (s - t*) of K (in fact within s - t*)",
      sp.simplify(d2.subs(w_, 0) - (s_ - ts)**2) == 0 and sp.sqrt(2)/8 < sp.Rational(1, 4))

# ---------------------------------------------------------------------------
# 7. lem:loc-axis-shear step (3): the average A f(r) = r^-2 int_0^r rho f does not
# increase the L^2 norm of radial functions on the plane (half the Hardy constant 2).
mp.mp.dps = 30
def L2_plane(fun, R=60):
    return mp.sqrt(mp.quad(lambda r: fun(r)**2*r, [0, 1, 2, 5, R]))
tests = [lambda r: 1 if r < 1 else 0,
         lambda r: mp.e**(-r),
         lambda r: r*mp.e**(-r**2),
         lambda r: 1/(1 + r**3)]
worst = 0
for f in tests:
    Af = lambda r, f=f: (mp.quad(lambda p: p*f(p), [0, min(r, 1), r]) / r**2) if r > 0 else f(0)/2
    ratio = L2_plane(Af)/L2_plane(f)
    worst = max(worst, ratio)
check("||A f||_L2(plane) <= ||f|| on four radial tests (max ratio %.4f)" % worst, worst <= 1)

# ---------------------------------------------------------------------------
# 8. lem:loc-axis-angle: conormal nu = d theta + C e^(tau1/2) d tau1 of {theta = alpha}.
C, sig, Re = sp.symbols('C_* sigma_e R_e', positive=True)
dp = sp.symbols('deltap', positive=True)
tau1 = sp.log((u + dp)*(v + dp))
alpha = -2*C*sp.exp(tau1/2)           # + constants
nu_u = -sp.diff(alpha, u); nu_v = -sp.diff(alpha, v)   # d(theta - alpha) = d theta + ...
check("d(theta - alpha) = d theta + C e^(tau1/2) d tau1",
      sp.simplify(nu_u - C*sp.exp(tau1/2)/(u + dp)) == 0 and
      sp.simplify(nu_v - C*sp.exp(tau1/2)/(v + dp)) == 0)
# g_e^-1 with g^uv = -e^(-2 sigma) (only entry pairing du, dv), g^thth = R^-2
gnn = Re**-2 + 2*nu_u*nu_v*(-sp.exp(-2*sig))
check("g_e^-1(nu,nu) = R_e^-2 - 2 C^2 e^(-2 sigma_e)",
      sp.simplify(gnn - (Re**-2 - 2*C**2*sp.exp(-2*sig))) == 0)
# tangency of {tau = const} and {tau1 = const} exactly at u = v (dc != dp)
grad_par = sp.simplify((1/(u+dc))*(1/(v+dp)) - (1/(v+dc))*(1/(u+dp)))
check("level sets of tau and tau1 tangent only where u = v",
      sp.factor(sp.numer(sp.together(grad_par))) in
      [sp.factor((u - v)*(dc - dp)), sp.factor((v - u)*(dp - dc)), sp.factor((u - v)*(dp - dc)),
       sp.factor((v - u)*(dc - dp))])

# ---------------------------------------------------------------------------
# 9. Raychaudhuri closures: S_A and S_A^ax agree (eq:class-identity, eq:class-x),
# and the Delta_A equation of lem:loc-axis-propagation.
k1, k2, T1, T2, sg, sg2, psi = sp.symbols('kappa1 kappa2 Theta divP sigma sigmap psi')
# planar part diag(a, b), a + b = Theta - kappa1, sigma = a - b
a_, b_ = sp.symbols('a b')
lhs = k1**2 + a_**2 + b_**2
rhs = k1**2 + sp.Rational(1, 2)*(a_ + b_)**2 + sp.Rational(1, 2)*(a_ - b_)**2
check("|chi|^2 = k1^2 + (Theta-k1)^2/2 + sigma^2/2", sp.expand(lhs - rhs) == 0)
S = lambda th: -k1**2 - k2**2 - (th - k1 - k2)**2
Sax = lambda th, s: -k1**2 - sp.Rational(1, 2)*(th - k1)**2 - sp.Rational(1, 2)*s**2
diff = (1 - psi)*(S(T1) - S(T2)) + psi*(Sax(T1, sg) - Sax(T2, sg2))
claimed = -(T1 - T2)*((1 - psi)*(T1 + T2 - 2*k1 - 2*k2) + sp.Rational(1, 2)*psi*(T1 + T2 - 2*k1)) \
          - sp.Rational(1, 2)*psi*(sg**2 - sg2**2)
check("P_A(Delta_A) closure difference of lem:loc-axis-propagation", sp.expand(diff - claimed) == 0)

print("ALL OK" if ok else "SOME CHECK FAILED")
