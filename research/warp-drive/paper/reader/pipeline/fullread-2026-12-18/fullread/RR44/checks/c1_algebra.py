"""RR44 checks, part 1: exact algebra (sympy) for Chapter 51, lines 1-1291 of the class-system chapter.

Each block prints OK or raises AssertionError.  Run: python3 c1_algebra.py
"""
import itertools
import random

import sympy as sp

ok = lambda name: print("OK ", name)

# ---------------------------------------------------------------- 1. lem:class-phase-axis
a, b, mu, r = sp.symbols('alpha beta mu r', real=True)
m = mu / r**2
# g0^{-1} = eta^{-1} - m L0 (x) L0, L0(tau)=1, L0(r)=-1 ; covector a dtau + b dr
Q = -a**2 + b**2 - m * (a * 1 + b * (-1))**2
assert sp.simplify(Q - (b - a) * ((1 - m) * b + (1 + m) * a)) == 0
ok("phase-axis: g0^{-1}(a dtau+b dr, same) factorisation")


def ginv(c1, c2):
    """g0^{-1} on (tau, r) covectors given as (a, b)."""
    return -c1[0] * c2[0] + c1[1] * c2[1] - m * (c1[0] - c1[1]) * (c2[0] - c2[1])


dtau = (1, 0)
dv = (1, 1)
out = (1 - m, -(1 + m))
assert sp.simplify(ginv(out, out)) == 0 and sp.simplify(ginv(dv, dv)) == 0
assert sp.simplify(ginv(dtau, dv) + 1) == 0
assert sp.simplify(ginv(dtau, out) - (-1 - m)) == 0
assert sp.simplify(ginv(dtau, dtau) - (-1 - m)) == 0
ok("line 131-133: g0^{-1}(dtau,dv)=-1, g0^{-1}(dtau,out)=-1-mu/r^2, dtau timelike")

# ---------------------------------------------------------------- 2. prop:class-separation (a)
a1, a2, d, t = sp.symbols('alpha1 alpha2 d t', positive=True)
N = sp.sqrt(a2**2 * sp.cos(t)**2 + a1**2 * sp.sin(t)**2)
px = a1 * sp.cos(t) + d * a2 * sp.cos(t) / N
py = a2 * sp.sin(t) + d * a1 * sp.sin(t) / N
theta = sp.atan(py / px)
ray = sp.atan(a1 / a2 * sp.tan(t))
beta = ray - theta
lim = sp.limit(beta / theta, t, 0)
assert sp.simplify(lim - (a1**2 - a2**2) / (a2**2 + d * a1)) == 0
val = lim.subs({a1: sp.Rational(1, 2), a2: sp.Rational(1, 3), d: sp.Rational(3, 2)})
assert val == sp.Rational(5, 31), val
assert (sp.Rational(1, 4) - sp.Rational(1, 9)) == sp.Rational(5, 36)
assert (sp.Rational(1, 9) + sp.Rational(3, 2) * sp.Rational(1, 2)) == sp.Rational(31, 36)
ok("separation (a): beta/theta -> (a1^2-a2^2)/(a2^2+d a1); 5/31 at (1/2,1/3,3/2)")
# leading coefficients of theta and beta in t
st = sp.series(theta, t, 0, 3).removeO()
assert sp.simplify(st.coeff(t, 1) - (a2**2 + d * a1) / (a2 * (a1 + d))) == 0
sb = sp.series(beta, t, 0, 2).removeO()
assert sp.simplify(sb.coeff(t, 1) - (a1**2 - a2**2) / (a2 * (a1 + d))) == 0
ok("separation (a): theta = t (a2^2+d a1)/(a2(a1+d)) + ..., beta = t (a1^2-a2^2)/(a2(a1+d)) + ...")

# ---------------------------------------------------------------- 3. lem:class-speeds
E, f, x = sp.symbols('E f x', real=True)
q = E * (1 + x) * (E * f * (1 + x) - 2 * x)
gYY = -E**2 * f * (1 + x)**2 + 2 * E * (1 + x) * x  # + R^2 |Omega dot|^2
assert sp.expand(-gYY - q) == 0
roots = sp.solve(sp.Eq(q, 0), x)
assert set(sp.simplify(rr) for rr in roots) == {-1, sp.simplify(E * f / (2 - E * f))}
assert sp.expand(sp.Poly(q, x).LC() - E * (E * f - 2)) == 0
xs = -(1 - E * f) / (2 - E * f)
assert sp.simplify(sp.diff(q, x).subs(x, xs)) == 0
assert sp.simplify(1 + xs - 1 / (2 - E * f)) == 0
assert sp.simplify(q.subs(x, xs) - E / (2 - E * f)) == 0
assert sp.simplify((E**2 * f + 2 * E * (1 - E * f)) / (2 - E * f)**2 - E / (2 - E * f)) == 0
assert sp.simplify(1 - E / (2 - E * f) - (2 - E * (1 + f)) / (2 - E * f)) == 0
ok("class-speeds: quadratic, roots, maximum E/(2-Ef), the identity of line 355")
# the two-dust chart: g0 = -e^{2psi} f dvhat^2 + 2 e^psi dvhat dR + R^2 dOmega^2, dvhat(Y) = 1 + x
gchart = -E**2 * f * (1 + x)**2 + 2 * E * (1 + x) * x
assert sp.expand(gchart - gYY) == 0
# numeric scan: E in (0,1], f <= 1 (any sign) : bounds hold
random.seed(1)
for _ in range(20000):
    Ev = random.uniform(1e-6, 1)
    fv = random.uniform(-50, 1)
    top = Ev * fv / (2 - Ev * fv)
    assert top <= 1 + 1e-15 and (fv >= 0 or top < 0)
    assert Ev / (2 - Ev * fv) <= 1 + 1e-15
ok("class-speeds: E f/(2-E f) <= 1, negative for f<0, E/(2-E f) <= 1 on 20000 samples")

# ---------------------------------------------------------------- 4. sum over rotation fields (cor:class-kato-sphere)
n = 3
X = sp.symbols('X0:%d' % (n + 1))
xx = sp.symbols('x0:%d' % (n + 1))


def W(a_, b_):
    v = [0] * (n + 1)
    v[b_] += xx[a_]
    v[a_] -= xx[b_]
    return v


S = [0] * (n + 1)
for a_, b_ in itertools.combinations(range(n + 1), 2):
    w = W(a_, b_)
    c = sum(X[i] * w[i] for i in range(n + 1))
    S = [S[i] + c * w[i] for i in range(n + 1)]
r2 = sum(xi**2 for xi in xx)
xX = sum(xx[i] * X[i] for i in range(n + 1))
for i in range(n + 1):
    assert sp.expand(S[i] - (r2 * X[i] - xX * xx[i])) == 0
ok("sum_{a<b} <X,W_ab> W_ab = |x|^2 X - <x,X> x (n=3)")
# partial_j = xhat_j d_r - |x|^{-2} sum_b x_b W_jb, with W_jb = x_j d_b - x_b d_j for all j,b
F = sp.Function('F')(*xx)
rr = sp.sqrt(r2)
dr = sum(xx[i] / rr * sp.diff(F, xx[i]) for i in range(n + 1))
for j in range(n + 1):
    Wsum = sum(xx[b_] * (xx[j] * sp.diff(F, xx[b_]) - xx[b_] * sp.diff(F, xx[j])) for b_ in range(n + 1))
    expr = xx[j] / rr * dr - Wsum / r2 - sp.diff(F, xx[j])
    assert sp.simplify(expr) == 0
ok("partial_j = xhat_j partial_r - |x|^-2 sum_b x_b W_jb")

# ---------------------------------------------------------------- 5. extension beyond b (space-time norms)
for Nn in range(1, 6):
    c = sp.symbols('c1:%d' % (Nn + 1))
    eqs = [sum(c[l - 1] * sp.Rational(-1, l)**i for l in range(1, Nn + 1)) - 1 for i in range(Nn)]
    sol = sp.solve(eqs, c, dict=True)[0]
    tt, bb = sp.symbols('t b')
    u = sp.Function('u')
    Eu = sum(sol[c[l - 1]] * u(bb - (tt - bb) / l) for l in range(1, Nn + 1))
    for j in range(Nn):
        dj = sp.diff(Eu, tt, j).subs(tt, bb).doit()
        # every term is c_l (-1/l)^j u^{(j)}(b): the sign (-1)^j is needed for the match
        assert sp.simplify(dj - sp.diff(u(tt), tt, j).subs(tt, bb)) == 0
    # sum |c_l| >= 1
    assert sum(abs(sol[ci]) for ci in c) >= 1
ok("E_b: derivatives match at b with factors (-1/l)^j (N=1..5); C_E >= 1")
# the derivative of one term is (-1/l)^j u^(j), not l^(-j) u^(j)
tt, bb, l = sp.symbols('t b l', positive=True)
u = sp.Function('u')
term = u(bb - (tt - bb) / l)
d2 = sp.diff(term, tt, 1)
print("    d/dt u(b-(t-b)/l) =", d2, " (sign -1/l, so the j-th derivative carries (-1/l)^j)")

# ---------------------------------------------------------------- 6. lem:class-mixed-product (a): exponents
al, be, dd = sp.symbols('alpha beta d', positive=True)
lam = ((al + be) / dd - sp.Rational(1, 2)) / 2
ip = sp.Rational(1, 2) - al / dd + lam
iq = sp.Rational(1, 2) - be / dd + lam
assert sp.simplify(ip + iq - sp.Rational(1, 2)) == 0
assert sp.simplify(ip - (sp.Rational(1, 4) + (be - al) / (2 * dd))) == 0
random.seed(2)
for _ in range(20000):
    dv_ = random.randint(1, 9)
    A_ = random.uniform(0, dv_ / 2)
    B_ = random.uniform(0, dv_ / 2)
    if A_ + B_ <= dv_ / 2:
        continue
    l_ = ((A_ + B_) / dv_ - 0.5) / 2
    p_ = 0.5 - A_ / dv_ + l_
    q_ = 0.5 - B_ / dv_ + l_
    assert 0 < p_ <= 0.5 and 0 < q_ <= 0.5 and l_ > 0
    assert A_ - dv_ / 2 >= -dv_ * p_ - 1e-12 and B_ - dv_ / 2 >= -dv_ * q_ - 1e-12
ok("mixed product: 1/p+1/q=1/2, 0<1/p,1/q<=1/2, embedding condition alpha-d/2 >= -d/p")
