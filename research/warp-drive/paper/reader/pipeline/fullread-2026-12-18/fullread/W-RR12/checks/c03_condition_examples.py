"""W-RR12 check 03: the old hypothesis of prop:ii-f-2-5 fails for admissible orders, the repaired condition holds
(sympy exact; sampled signs in exact arithmetic, algebraic numbers decided by sympy).

Model chart as in c02 (eta one-dimensional; b independent of the angle, so H^S adds nothing), field H(q; p) of
eq:ii-f-3-11, p_t = 2 xi + t sigma(A), sigma(A) = (1 + 2R) xi^2 + eta^2, over R in [1/2, 2] (no radial set).
b is the order of the referee's c09: b = c xi + (c - e1) R xi^2 + (2c + e2) eta^2 / 4, c = 1, e1 = e2 = 1/100.

Issue 1 (P, z = 1): b' := b + K R p_1 has H_1 b' = H_1 b on Sigma_1 (so b' is as admissible as b there) but
  H_1 b' > 0 at points off Sigma_1 arbitrarily near o_sf; the repaired condition holds with g = K R d_xi p_1, r = 0.
  The general construction: f := H_1 b', pi the retraction along xi onto Sigma_1, f o pi <= 0, g := (f - f o pi)/p_1
  extends across Sigma_1, and f = f o pi + g p_1 <= g p_1.
Issue 2 (P-tilde, z = 1 + i/3, t = 9/10): H_t b > 0 off Sigma_t near o_sf (c09), while H_t b = H_1 b + l r with
  H_1 b <= 0 near o_sf and r = -y H(b; sigma(A)) vanishing on o_sf: the repaired condition with lambda = z, g = 0.
Negative control: b'' := -b has H_1 b'' > 0 at points of Sigma_1, where p_1 = 0, so no g gives H_1 b'' <= g p_1 there.
"""
import sympy as sp
import itertools

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


R, xi, eta, t, y = sp.symbols('R xi eta t y', real=True)
sA = (1 + 2*R)*xi**2 + eta**2
p = lambda tt: 2*xi + tt*sA


def H(q, pp):
    Vp = R*sp.diff(pp, R) - eta*sp.diff(pp, eta)
    return sp.expand(sp.diff(pp, xi)*(R*sp.diff(q, R) - eta*sp.diff(q, eta)) - Vp*sp.diff(q, xi))


Q = sp.Rational
b = xi + (1 - Q(1, 100))*R*xi**2 + Q(1, 4)*(2 + Q(1, 100))*eta**2
H1b = H(b, p(1))
grid = [Q(k, 2000) for k in range(-10, 11)]
Rs = [Q(1, 2), Q(3, 4), Q(1), Q(3, 2), Q(2)]
pts = [(r_, a, c) for r_, a, c in itertools.product(Rs, grid, grid) if (a, c) != (0, 0)]
worst = max(H1b.subs({R: r_, xi: a, eta: c}) for r_, a, c in pts)
check("H_1 b < 0 on the sampled punctured neighbourhood of o_sf (as in c09)", worst < 0)

# ---- issue 1
K = 10
bp = b + K*R*p(1)
H1bp = H(bp, p(1))
check("H_1(R p_1) = p_1 d_xi p_1 R (H_1 p_1 = 0)", sp.simplify(H(R*p(1), p(1)) - p(1)*sp.diff(p(1), xi)*R) == 0)
check("H_1 p_1 = 0 (the field preserves its symbol)", sp.simplify(H(p(1), p(1))) == 0)
pt = {R: 1, xi: Q(1, 1000), eta: 0}
v = H1bp.subs(pt)
print(f"  issue 1: at R = 1, xi = 1/1000, eta = 0 (off Sigma_1): H_1 b' = {v} = {float(v):.4e}, p_1 = {p(1).subs(pt)}")
check("issue 1: H_1 b' > 0 off Sigma_1 near o_sf (old hypothesis fails for P at z = 1)", v > 0)
# on Sigma_1 near o_sf: H_1 b' = H_1 b <= 0; sample Sigma_1 by solving p_1 = 0 for the root near xi = 0
xs = (-1 + sp.sqrt(1 - (1 + 2*R)*eta**2))/(1 + 2*R)
check("xi_Sigma(R, eta) solves p_1 = 0", sp.simplify(p(1).subs(xi, xs)) == 0)
f = H1bp
f_on = sp.simplify(f.subs(xi, xs))
etas = [Q(k, 1000) for k in range(-10, 11) if k != 0]
vals = [f_on.subs({R: r_, eta: e}) for r_ in Rs for e in etas]
check("issue 1: f o pi = H_1 b' on Sigma_1 is < 0 at all sampled points (exact algebraic)",
      all(sp.N(v_, 30) < 0 for v_ in vals))
g = sp.simplify((f - f.subs(xi, xs))/p(1))
gK = K*R*sp.diff(p(1), xi)
gb = sp.cancel(sp.expand((H1b - H1b.subs(xi, xs))/p(1)))
# g extends across Sigma_1: f - f o pi vanishes on {p_1 = 0}; check the limit at a sample point is finite
lim = sp.limit(g.subs({R: 1, eta: Q(1, 100)}), xi, xs.subs({R: 1, eta: Q(1, 100)}))
check("issue 1: g := (f - f o pi)/p_1 has a finite limit on Sigma_1 (sample)", lim.is_finite)
check("issue 1: f = f o pi + g p_1 identically", sp.simplify(f - (f.subs(xi, xs) + g*p(1))) == 0)
check("issue 1: the part K R p_1 d_xi p_1 of f is g p_1 with g = K R d_xi p_1 (smooth)",
      sp.simplify(H1bp - H1b - gK*p(1)) == 0)

# ---- issue 2
yv = Q(1, 3)
zz = 1 + sp.I*yv
tv = sp.re(1/zz)
lv = sp.im(zz)/sp.Abs(zz)**2
check("z = 1 + i/3: t = 9/10, l = 3/10", tv == Q(9, 10) and lv == Q(3, 10))
Htb = H(b, p(tv))
r = sp.expand(-yv*H(b, sA))
check("issue 2: H_t b = H_1 b + l r with r = -y H(b; sigma(A))", sp.simplify(Htb - (H1b + lv*r)) == 0)
for xv in (Q(1, 1000), Q(-1, 1000)):
    val = Htb.subs({R: 1, xi: xv, eta: 0})
    print(f"  issue 2: R = 1, eta = 0, xi = {xv}: H_t b = {val} = {float(val):.3e}")
    check(f"issue 2: H_t b > 0 at xi = {xv} (old hypothesis fails for P-tilde)", val > 0)
check("issue 2: r = 0 on o_sf", r.subs({xi: 0, eta: 0}) == 0)
A_ = sp.cancel(sp.expand((r - r.subs(xi, 0))/xi))
B_ = sp.cancel(sp.expand(r.subs(xi, 0)/eta))
check("issue 2: r = c_1 (1 + 2R) xi + c_2 eta with c_1 = A/(1 + 2R), c_2 = B polynomial",
      sp.simplify(r - ((A_/(1 + 2*R))*(1 + 2*R)*xi + B_*eta)) == 0 and sp.Poly(A_, xi, eta) and sp.Poly(B_, xi, eta))
check("issue 2: Re(z w^-1 z^-1 G_z) = p-hat (lambda_z = z) is the defining function of Sigma_1",
      sp.simplify(sp.re(sp.expand(zz*((2*zz*xi + sA)/zz))) - p(1)) == 0)

# ---- negative control
bn = -b
H1bn = H(bn, p(1))
on = sp.simplify(H1bn.subs(xi, xs))
v1 = on.subs({R: 1, eta: Q(1, 100)})
print(f"  negative control: on Sigma_1 at R = 1, eta = 1/100: H_1(-b) = {sp.N(v1, 8)}")
check("negative control: H_1(-b) > 0 at a point of Sigma_1, where p_1 = 0: no g gives H_1(-b) <= g p_1 there",
      sp.N(v1, 30) > 0 and sp.simplify(p(1).subs(xi, xs).subs({R: 1, eta: Q(1, 100)})) == 0)
print("ALL PASS" if ok else "SOME FAIL")
