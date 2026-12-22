"""R-W-RR12 check 02: the gap (item 1) and the s01 gap (item 5), by examples of the reader's own.

Model at sf near F_K (field from check 01, eta in R^3, |eta|^2 =: e2; orders depend on (R, xi, e2) only):
    H_t R = (2t(1 + 2R)xi + 2)R,  H_t xi = 2t(e2 - R xi^2),  H_t e2 = -2(2t(1 + 2R)xi + 2)e2,
    phat := 2 xi + (1 + 2R)xi^2 + e2  (t = 1: the defining function of Sigma_1; H_1 phat = 0),
    z = 1 + iy:  t = Re(1/z) = 1/(1 + y^2),  l = y/(1 + y^2),  t - 1 = -y l.

(A) P at z = 1.  Any order b0 with H_1 b0 <= 0 near o_sf, and b_k := b0 + k R phat, k > 0.  H_1(R phat) vanishes on
    Sigma_1, so b_k meets every admissibility condition b0 meets; but H_1 b_k > 0 at points off Sigma_1 arbitrarily
    near o_sf, so the old hypothesis of prop:ii-f-2-5 fails on every neighbourhood.  The repaired condition holds
    exactly: H_1 b_k - g phat = H_1 b0 with g = 2kR(1 + (1 + 2R)xi).
    Example b0 = xi + (4/5)R xi^2 + (3/5)e2 (strictly decreasing to second order near o_sf, on and off Sigma_1).
(B) Ptilde at z = 1 + i (t = 1/2, l = 1/2; l is not O(h)).  The same b0: H_t b0 has R xi^2-coefficient 8/5 - 2t > 0,
    so H_t b0 > 0 near o_sf off and on {eta = 0}: the old hypothesis fails for Ptilde although b0 is strictly
    monotone for P.  Repaired: H_t b0 = H_1 b0 + l r with r = -y H_A b0 vanishing on o_sf, a combination of the
    fibre-linear functions xi, eta_a with polynomial coefficients (form (B), Mtilde diagonal positive).
(C) s01 (boundary face of the scattering phase space), g_s := 2 s xi + xi^2 + e2, field (eq:i-a-4-5, at rho = 0)
    H xi = 2 e2,  H e2 = -4(s + xi)e2 (from -2(s + xi) eta.d_eta),  H g_s = 0.
    (C1) The order of lem:i-a-7-1: H(xi^2 + e2) = -4 s e2, and H(Theta(xi)) = 2 Theta' e2, so the order is monotone on
         the whole region {chi_c = 1}, a neighbourhood of Sigma (not only on Sigma).
    (C2) Any (O2) order r0 and r_k := r0 + k xi g_s: H r_k = H r0 + 2k e2 g_s, = H r0 on Sigma, > 0 nearby off Sigma for
         k large: (O2) holds, the "near gamma" hypothesis of prop:i-a-5-2 (d) fails.
    (C3) d g_s != 0 on Sigma: the fibre gradient (2(s + xi), 2 eta) vanishes only at xi = -s, eta = 0, g_s = -s^2.
Negative controls: (A) -b0 fails on Sigma_1; (C) Hadamard needs dp != 0: f = xi - a, p = (xi - a)^2 has f <= 0 on
{p = 0} but f <= g p fails for every bounded g; (B) at t = 1 the R xi^2-coefficient is negative.
Exact rational arithmetic (sympy 1.14, python3 3.13).
"""
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


R, xi, e2, t, y, k, s, a = sp.symbols('R xi e2 t y k s a', real=True)


def H(f, tt):
    c = 2*tt*(1 + 2*R)*xi + 2
    return sp.expand(c*R*sp.diff(f, R) + 2*tt*(e2 - R*xi**2)*sp.diff(f, xi) - 2*c*e2*sp.diff(f, e2))


phat = 2*xi + (1 + 2*R)*xi**2 + e2
check("H_1 phat = 0", sp.simplify(H(phat, 1)) == 0)

# ---- (A)
b0 = xi + sp.Rational(4, 5)*R*xi**2 + sp.Rational(3, 5)*e2
Hb0 = H(b0, 1)
quad = sp.Poly(Hb0, xi, e2)
check("(A) H_1 b0 = -(2/5)R xi^2 - (2/5)e2 + higher order",
      sp.expand(sum(c*xi**m[0]*e2**m[1] for m, c in quad.terms() if m[0] + 2*m[1] == 2)
                + sp.Rational(2, 5)*R*xi**2 + sp.Rational(2, 5)*e2) == 0
      and all(m[0] + 2*m[1] >= 2 for m, c in quad.terms()))
# numerically on a box near o_sf (on and off Sigma_1): H_1 b0 <= 0
import itertools
pts = [(sp.Rational(Ri, 4), sp.Rational(xj, 400), sp.Rational(ek, 400**2))
       for Ri, xj, ek in itertools.product([2, 3, 4, 6, 8], range(-20, 21, 4), [0, 1, 25, 100, 400])]
check("(A) H_1 b0 <= 0 on a box |xi| <= 1/20, |eta| <= 1/20, R in [1/2, 2]",
      all(Hb0.subs({R: r, xi: x, e2: e}) <= 0 for r, x, e in pts))
bk = b0 + k*R*phat
g = 2*k*R*(1 + (1 + 2*R)*xi)
check("(A) H_1 b_k - g phat = H_1 b0 (repaired condition holds with this g)", sp.expand(H(bk, 1) - g*phat - Hb0) == 0)
on_sigma = {e2: -2*xi - (1 + 2*R)*xi**2}
check("(A) H_1 b_k = H_1 b0 on Sigma_1 (b_k as admissible as b0)",
      sp.expand(H(bk, 1).subs(on_sigma) - Hb0.subs(on_sigma)) == 0)
for d in [sp.Rational(1, 10**3), sp.Rational(1, 10**5)]:
    v = H(bk, 1).subs({R: 1, xi: d, e2: 0, k: 1})
    check("(A) old hypothesis fails: H_1 b_1 > 0 at R = 1, xi = %s, eta = 0 (value %.3e)" % (d, float(v)), v > 0)
check("(A) negative control: -b0 is increasing on Sigma_1 near o_sf",
      (-Hb0).subs(on_sigma).subs({R: 1, xi: -sp.Rational(1, 100)}) > 0)

# ---- (B)
Ht = H(b0, t)
c_xi2 = sp.Poly(Ht, xi, e2).coeff_monomial(xi**2)
check("(B) coefficient of xi^2 in H_t b0 is (8/5 - 2t)R", sp.simplify(c_xi2 - (sp.Rational(8, 5) - 2*t)*R) == 0)
tz = sp.re(1/(1 + sp.I*y)).subs(y, 1)
lz = sp.Rational(1, 2)
check("(B) z = 1 + i: t = 1/2, l = 1/2 (not O(h))", tz == sp.Rational(1, 2))
v = H(b0, tz).subs({R: 1, xi: sp.Rational(1, 10**3), e2: 0})
check("(B) old hypothesis fails for Ptilde at z = 1 + i: H_t b0 > 0 (value %.3e)" % float(v), v > 0)
check("(B) negative control: at t = 1 the same coefficient is negative", c_xi2.subs({t: 1, R: 1}) < 0)
HA = sp.cancel((H(b0, t) - H(b0, 1))/(t - 1))
r = sp.expand(-1*HA)  # y = 1
check("(B) H_A b0 is free of t, and H_t b0 = H_1 b0 + l r with r = -y H_A b0 (t - 1 = -y l)", t not in HA.free_symbols and
      sp.expand(H(b0, tz) - H(b0, 1) - lz*r) == 0)
check("(B) r vanishes on o_sf", r.subs({xi: 0, e2: 0}) == 0)
# r as a combination of fibre-linear functions: every monomial has a factor xi or e2 (= sum eta_a * eta_a)
q_xi, rem = sp.div(sp.Poly(r, xi, e2), sp.Poly(xi, xi, e2))
q_e, rem2 = sp.div(rem, sp.Poly(e2, xi, e2))
check("(B) r = c_xi xi + sum_a (c_e eta_a) eta_a with polynomial c's (form (B) after dividing by Mtilde_jj > 0)",
      rem2.is_zero)

# ---- (C) s01
def Hs(f):
    return sp.expand(2*e2*sp.diff(f, xi) - 4*(s + xi)*e2*sp.diff(f, e2))


gs = 2*s*xi + xi**2 + e2
check("(C) H g_s = 0", Hs(gs) == 0)
check("(C1) H(xi^2 + e2) = -4 s e2 on the whole face (not only on Sigma)", sp.expand(Hs(xi**2 + e2) + 4*s*e2) == 0)
Th = sp.Function('Theta')
check("(C1) H Theta(xi) = 2 Theta'(xi) e2 on the whole face", sp.simplify(Hs(Th(xi)) - 2*sp.diff(Th(xi), xi)*e2) == 0)
r0 = sp.Function('r0')(xi, e2)
rk = r0 + k*xi*gs
check("(C2) H r_k - H r0 = 2k e2 g_s (vanishes on Sigma, sign of g_s off it)",
      sp.simplify(Hs(rk) - Hs(r0) - 2*k*e2*gs) == 0)
# concrete: r0 = -xi (eps0 = sgn s = 1: eps0 H r0 = -2 e2 <= 0 everywhere), s = 1, k = 200, a point off Sigma at
# distance 1/100 in g: xi = -1/2, |eta|^2 = 3/4 + 1/100 (Sigma has |eta|^2 = 3/4 there)
pt = {s: 1, xi: -sp.Rational(1, 2), e2: sp.Rational(3, 4) + sp.Rational(1, 100)}
val = Hs(-xi + 200*xi*gs).subs(pt)
check("(C2) (O2) order r_200 = -xi + 200 xi g_1 has H r_200 > 0 at xi = -1/2, |eta|^2 = 3/4 + 1/100 (g_1 = 1/100, "
      "value %s)" % val, val > 0 and gs.subs(pt) == sp.Rational(1, 100))
check("(C2) and H r_200 <= 0 on Sigma (|eta|^2 = -xi(xi + 2))",
      all(Hs(-xi + 200*xi*gs).subs({s: 1}).subs({e2: -x*(x + 2), xi: x}) <= 0
          for x in [sp.Rational(-j, 10) for j in range(0, 21)]))
check("(C3) the fibre gradient (2(s + xi), 2 eta) vanishes only at xi = -s, eta = 0, where g_s = -s^2",
      sp.expand(gs.subs({xi: -s, e2: 0}) + s**2) == 0)
# negative control for Hadamard: p with dp = 0 on {p = 0}
f, p = xi - a, (xi - a)**2
check("(C) negative control: f = xi - a <= 0 on {p = 0} but f / p is unbounded near it (no smooth g with f <= g p)",
      sp.limit(f/p, xi, a, '+') == sp.oo)

print("ALL PASS" if ok else "SOME FAIL")
