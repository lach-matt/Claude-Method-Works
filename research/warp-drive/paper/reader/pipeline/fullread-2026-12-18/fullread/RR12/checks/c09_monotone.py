"""RR12 check 09 (finding M1): monotonicity of an order b along the field of P-tilde over sf for z = 1 + iy.
At hbar = 0 (rho' = 0) eq:ii-f-3-11 gives, for p_t := 2 xi + t((1 + 2R) xi^2 + |eta|^2), t = Re(1/z) = 1/(1 + y^2),
    H_t = (d_xi p_t)(R d_R - eta d_eta) - (V p_t) d_xi + H^S_(p_t),   V = R d_R - eta d_eta,
which at t = 1 is eq:ii-f-3-12 and on o_sf = {xi = eta = 0} is 2R d_R for every t.
A smooth b near o_sf over R in [1/2, 2] (no radial set there) with H_1 b <= 0 on a whole neighbourhood of o_sf
can have H_t b > 0 at points arbitrarily close to o_sf for t < 1: monotonicity for z = 1 does not give it for P-tilde.
One flat angular variable w stands in for S^3; b does not depend on w, so H^S contributes nothing.
sympy exact, plus a sampled sign check in exact rationals."""
import sympy as sp
from fractions import Fraction as Fr
import itertools
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

R, xi, eta, t, c, e1, e2 = sp.symbols('R xi eta t c epsilon epsilon2', real=True)
p = 2*xi + t*((1 + 2*R)*xi**2 + eta**2)
def H(q, pp):
    Vp = R*sp.diff(pp, R) - eta*sp.diff(pp, eta)
    return sp.expand(sp.diff(pp, xi)*(R*sp.diff(q, R) - eta*sp.diff(q, eta)) - Vp*sp.diff(q, xi))
# t = 1 reproduces eq:ii-f-3-12 on a test function
f = sp.Function('f')(R, xi, eta)
H312 = (2*(1 + 2*R)*xi + 2)*(R*sp.diff(f, R) - eta*sp.diff(f, eta)) + 2*(eta**2 - R*xi**2)*sp.diff(f, xi)
check("t = 1: field equals eq:ii-f-3-12 (S^3 part aside)", sp.simplify(H(f, p.subs(t, 1)) - sp.expand(H312)) == 0)
# on o_sf the field is 2R d_R for every t
Hf = H(f, p)
check("on o_sf the field is 2R d_R for every t",
      sp.simplify(Hf.subs({xi: 0, eta: 0}).doit() - 2*R*sp.diff(f, R).subs({xi: 0, eta: 0})) == 0)
b = c*xi + (c - e1)*R*xi**2 + sp.Rational(1, 4)*(2*c + e2)*eta**2
Hb = H(b, p)
quad = sp.expand(sum(term for term in Hb.as_ordered_terms()
                     if sp.Poly(term, xi, eta).total_degree() == 2))
check("quadratic part of H_t b = 2R(c(1-t) - e1) xi^2 - (2c(1-t) + e2) eta^2",
      sp.simplify(quad - (2*R*(c*(1 - t) - e1)*xi**2 - (2*c*(1 - t) + e2)*eta**2)) == 0)
check("no constant or linear part (b = 0 to first order on o_sf, H_t b = 0 there)",
      all(sp.Poly(term, xi, eta).total_degree() >= 2 for term in Hb.as_ordered_terms()))
vals = {c: 1, e1: Fr(1, 100), e2: Fr(1, 100)}
Hb_num = sp.lambdify((R, xi, eta, t), Hb.subs({c: 1, e1: sp.Rational(1, 100), e2: sp.Rational(1, 100)}), 'sympy')
# H_1 b <= 0 on the neighbourhood |xi|, |eta| <= 1/200, R in [1/2, 2] (sampled exactly), with equality only on o_sf
grid = [Fr(k, 2000) for k in range(-10, 11)]
Rs = [Fr(1, 2), Fr(3, 4), Fr(1), Fr(3, 2), Fr(2)]
worst = max(Hb_num(sp.Rational(r.numerator, r.denominator), sp.Rational(a.numerator, a.denominator),
                   sp.Rational(bb.numerator, bb.denominator), 1)
            for r, a, bb in itertools.product(Rs, grid, grid) if (a, bb) != (0, 0))
print("  max of H_1 b over the sampled punctured neighbourhood:", worst, "=", float(worst))
check("H_1 b < 0 off o_sf on the sampled neighbourhood", worst < 0)
# for t = 9/10 (y = 1/3), H_t b > 0 at eta = 0, R = 1, small xi of either sign
for xv in (sp.Rational(1, 100), sp.Rational(1, 1000), sp.Rational(-1, 1000)):
    v = Hb_num(1, xv, 0, sp.Rational(9, 10))
    print(f"  t = 9/10, R = 1, eta = 0, xi = {xv}: H_t b = {v} = {float(v):.3e}")
    check(f"H_t b > 0 at xi = {xv}", v > 0)
# z = 1 + i/3: Re(1/z) = 9/10
z = 1 + sp.I/3
check("Re(1/z) = 9/10 for z = 1 + i/3", sp.re(1/z) == sp.Rational(9, 10))
# these points are off the characteristic set of p_t (on it, near o_sf, xi ~ -t eta^2/2 and H_t b < 0)
check("points (R, xi, 0) with 0 < |xi| small are off Sigma_t: p_t != 0",
      p.subs({R: 1, xi: sp.Rational(1, 1000), eta: 0, t: sp.Rational(9, 10)}) != 0)
xs = sp.solve(sp.Eq(p.subs({R: 1, t: sp.Rational(9, 10), eta: sp.Rational(1, 100)}), 0), xi)
xs0 = [s for s in xs if abs(s) < sp.Rational(1, 10)][0]
v = Hb_num(1, xs0, sp.Rational(1, 100), sp.Rational(9, 10))
print(f"  on Sigma_t near o_sf (eta = 1/100, xi = {sp.N(xs0, 6)}): H_t b = {sp.N(v, 6)}")
check("on Sigma_t near o_sf H_t b < 0", v < 0)
# the positive part is O(p_t^2) there: 2R(c(1-t)-e1) xi^2 with xi = p_t/2 + O(xi^2) at eta = 0
check("at eta = 0 the quadratic positive part equals (c(1-t)-e1) R p_t^2 / 2 to leading order",
      sp.simplify(sp.limit(2*R*(c*(1 - t) - e1)*xi**2 / (p.subs(eta, 0))**2, xi, 0)
                  - R*(c*(1 - t) - e1)/2) == 0)
print("ALL PASS" if ok else "SOME FAIL")
