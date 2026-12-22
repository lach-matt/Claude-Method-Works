"""W-NS04 c03: on Char(L), H = rho^(-1) H_(l_inf); everywhere H = rho^(-1) H_(l_inf) - m l_inf rho^(-2) H_rho.

A (sympy, exact, generic functions and symbolic m on T*R^2): Leibniz gives the identity for the Hamilton fields
  applied to an arbitrary test function.
B (numeric, a concrete symbol l = xi1^2 - c(x)^2 xi2^2, m = 2, rho = |xi|^(-1)): the field induced on S*R^2 in the
  coordinates (x1, x2, theta) has coefficients bounded by C(|d l_inf| + |l_inf|), checked at 2000 random points.
C (control): at a radial point (l = x1*xi1 at x1 = 0, xi = (1, 0)) the induced field vanishes while d l_inf != 0:
  H != 0 implies d l_inf != 0 on Char, not conversely.
"""
import sympy as sp, random, math

res = []
def chk(name, cond):
    res.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

x1, x2, p1, p2, m = sp.symbols('x1 x2 xi1 xi2 m', real=True)
X = (x1, x2); P = (p1, p2)
l = sp.Function('l')(x1, x2, p1, p2)
rho = sp.Function('rho')(x1, x2, p1, p2)
phi = sp.Function('phi')(x1, x2, p1, p2)
def H(a, b):  # H_a b = {a, b}
    return sum(sp.diff(a, P[i]) * sp.diff(b, X[i]) - sp.diff(a, X[i]) * sp.diff(b, P[i]) for i in range(2))
linf = rho ** m * l
lhs = rho ** (m - 1) * H(l, phi)
rhs = rho ** (-1) * H(linf, phi) - m * linf * rho ** (-2) * H(rho, phi)
chk('A1 H = rho^-1 H_(l_inf) - m l_inf rho^-2 H_rho (generic l, rho, m)', sp.simplify(sp.expand(lhs - rhs)) == 0)
chk('A2 on Char (l = 0): H = rho^-1 H_(l_inf)', sp.simplify((lhs - rho ** (-1) * H(linf, phi)).subs(l, 0)) == 0)
rhs_bad = rho ** (-1) * H(linf, phi) + m * linf * rho ** (-2) * H(rho, phi)
chk('A3 control: the opposite sign of the correction term fails', sp.simplify(sp.expand(lhs - rhs_bad)) != 0)

# B: concrete symbol, numeric bound on S*
c = lambda a, b: 1 + 0.3 * math.sin(a) * math.cos(2 * b)
dc1 = lambda a, b: 0.3 * math.cos(a) * math.cos(2 * b)
dc2 = lambda a, b: -0.6 * math.sin(a) * math.sin(2 * b)
def field_on_sphere(a, b, th):
    # point (x, xi) with |xi| = 1, xi = (cos th, sin th); m = 2, rho = 1/|xi|, H = rho^(m-1) H_l = H_l at |xi| = 1
    q1, q2 = math.cos(th), math.sin(th)
    cc = c(a, b)
    dl_dxi = (2 * q1, -2 * cc ** 2 * q2)
    dl_dx = (-2 * cc * dc1(a, b) * q2 ** 2, -2 * cc * dc2(a, b) * q2 ** 2)
    xdot = dl_dxi
    xidot = (-dl_dx[0], -dl_dx[1])
    thdot = -q2 * xidot[0] + q1 * xidot[1]   # angular part of xidot at |xi| = 1
    return xdot[0], xdot[1], thdot
def linf_and_d(a, b, th):
    q1, q2 = math.cos(th), math.sin(th); cc = c(a, b)
    L = q1 ** 2 - cc ** 2 * q2 ** 2
    dLa = -2 * cc * dc1(a, b) * q2 ** 2; dLb = -2 * cc * dc2(a, b) * q2 ** 2
    dLth = -2 * q1 * q2 - 2 * cc ** 2 * q2 * q1
    return L, math.sqrt(dLa ** 2 + dLb ** 2 + dLth ** 2)
random.seed(7)
worst = 0.0
for _ in range(2000):
    a, b, th = random.uniform(-3, 3), random.uniform(-3, 3), random.uniform(0, 2 * math.pi)
    v = field_on_sphere(a, b, th); L, dL = linf_and_d(a, b, th)
    worst = max(worst, math.sqrt(sum(t * t for t in v)) / (dL + abs(L)))
print('   worst ratio |H| / (|d l_inf| + |l_inf|) =', round(worst, 4))
chk('B1 |H| <= C(|d l_inf| + |l_inf|) on S* with C = 10 (2000 random points)', worst < 10)

# C: radial point control
# l = x1*xi1 (m = 1, rho = 1/|xi|): at x1 = 0, xi = (1, 0)
xdot = (0.0, 0.0)                  # d l/d xi = (x1, 0) = 0
xidot = (-1.0, 0.0)                # -d l/d x = (-xi1, 0): radial
thdot = -0.0 * xidot[0] + 1.0 * xidot[1]
dlinf_dx1 = 1.0                    # l_inf = x1*xi1/|xi|: d/dx1 = xi1/|xi| = 1
chk('C1 control: radial point, induced field 0 on S* though d l_inf = 1 there', xdot == (0.0, 0.0) and thdot == 0.0
    and dlinf_dx1 != 0)
n_fail = sum(1 for _, ok in res if not ok)
print(f'{len(res) - n_fail} PASS, {n_fail} FAIL')
raise SystemExit(1 if n_fail else 0)
