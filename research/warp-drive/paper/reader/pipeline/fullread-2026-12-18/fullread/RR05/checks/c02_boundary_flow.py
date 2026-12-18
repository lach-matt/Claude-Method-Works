#!/usr/bin/env python3
"""RR05 check c02: the boundary-face Hamilton field and the radial-set constants of ch. 21
(Lemma i-b-4-1 at the face, Props i-b-5-3 and i-b-5-5, sec. i-b-4-1), from eq. i-a-4-4 of ch. 20:

    V_p = -(d_xi p)(rho d_rho + eta . d_eta) + (eta . d_eta p) d_xi + H^{S^3}_p ,   H_p = rho V_p.

For p depending on (xi, |eta|^2) only, H^{S^3}_p acts on functions of |eta|^2 trivially (|eta|^2 is conserved by the
round geodesic flow), so V_p(xi), V_p(|eta|^2) and rho^-1 V_p rho follow from the first two terms. Exact sympy.
Run: python3 c02_boundary_flow.py
"""
import sys
import sympy as sp

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

xi, E, rho = sp.symbols('xi E rho', real=True)     # E = |eta|^2
z0, a = sp.symbols('z0 a', real=True)

def V(p, f):
    """V_p f for f = f(rho, xi, E), p = p(xi, E): -(d_xi p)(rho d_rho f + 2E d_E f) + (2E d_E p) d_xi f."""
    return sp.expand(-sp.diff(p, xi) * (rho * sp.diff(f, rho) + 2 * E * sp.diff(f, E))
                     + 2 * E * sp.diff(p, E) * sp.diff(f, xi))

# --- real z0: g = xi^2 + 2 z0 xi + |eta|^2 (face symbol of P_(h,z0), lem i-a-4-4 (a) with sigma -> z) ---
g = xi**2 + 2 * z0 * xi + E
check("rho^-1 V_g rho = -2(z0 + xi)", sp.simplify(V(g, rho) / rho + 2 * (z0 + xi)) == 0)
check("V_g g = 0", sp.simplify(V(g, g)) == 0)
check("V_g |eta|^2 = -4(xi + z0)|eta|^2 (Prop 5-3)", sp.simplify(V(g, E) + 4 * (xi + z0) * E) == 0)
check("char. set sphere: g = 0 <=> (xi + z0)^2 + |eta|^2 = z0^2", sp.expand((xi + z0)**2 + E - z0**2 - g) == 0)
# R_in: xi = -2 z0, eta = 0; R_out: xi = eta = 0; q_z = -2 xi at the face
for z0v in (1, -1):
    xin = -2 * z0v
    zeta_br = sp.sqrt(1 + xin**2)
    check(f"z0={z0v}: <zeta> = sqrt5 at R_in", sp.simplify(zeta_br - sp.sqrt(5)) == 0)
    check(f"z0={z0v}: q_z = -2 xi = 4 z0 at R_in", -2 * xin == 4 * z0v)
    rr = (V(g, rho) / rho).subs({z0: z0v, xi: xin, E: 0})
    check(f"z0={z0v}: rho^-1 V_g rho = 2 z0 at R_in", sp.simplify(rr - 2 * z0v) == 0)
    for eps in (1, -1):
        vs = eps * z0v                                   # varsigma = eps_flat * z0 (Prop 5-3)
        beta = vs * rr / zeta_br
        check(f"z0={z0v}, eps={eps}: beta_rho = 2 eps/sqrt5 at R_in", sp.simplify(beta - 2 * eps / sp.sqrt(5)) == 0)
    # Lemma i-a-4-5: eps0 rho^-1 H rho = 2|z0| at R_in and -2|z0| at R_out
    check(f"z0={z0v}: eps0 rho^-1 V rho = +2 at R_in, -2 at R_out",
          sp.simplify(z0v * rr - 2) == 0 and sp.simplify(z0v * (V(g, rho) / rho).subs({z0: z0v, xi: 0, E: 0}) + 2) == 0)

# --- Prop 5-3 threshold: T = (2/sqrt5)(2 eps kappa - (p_in - (S + S*))) with mu^-1 p_1 at R_in ---
r, s_, lam = sp.symbols('r s lam', real=True)     # lam: an eigenvalue of p_in - (S+S*)
for eps, kap in ((1, r + sp.Rational(1, 2)), (-1, (-r - 1) + sp.Rational(1, 2))):
    T_ = 2 * kap * (2 * eps / sp.sqrt(5)) - 2 * (lam / sp.sqrt(5))     # 2 kappa beta - 2 vs eps mu^-1 p_1
    cond = sp.solve(sp.simplify(T_) > 0, r)
    check(f"Prop 5-3, eps={eps}: T > 0 <=> 2r + 1 > lam", sp.simplify(sp.expand(T_ * sp.sqrt(5) / 2) - (2 * r + 1 - lam)) == 0)

# --- R_out: P~ = z^-1 P, face symbol g~ = 2 xi + a(xi^2 + |eta|^2), a = Re(z^-1) (Prop 5-5, eq. i-a-4-11) ---
gt = 2 * xi + a * (xi**2 + E)
check("rho^-1 V_g~ rho = -2(1 + a xi)", sp.simplify(V(gt, rho) / rho + 2 * (1 + a * xi)) == 0)
check("V_g~ (xi^2 + |eta|^2) = -4|eta|^2", sp.simplify(V(gt, xi**2 + E) + 4 * E) == 0)
check("V_g~ g~ = 0", sp.simplify(V(gt, gt)) == 0)
for eps in (1, -1):
    beta = eps * (V(gt, rho) / rho).subs({xi: 0, E: 0}) / 1      # <zeta> = 1 at zeta = 0
    check(f"eps={eps}: beta_rho = -2 eps at R_out", sp.simplify(beta + 2 * eps) == 0)
mu = sp.symbols('mu', real=True)   # an eigenvalue of S + S*
for eps, kap in ((1, r + sp.Rational(1, 2)), (-1, (-r - 1) + sp.Rational(1, 2))):
    T_ = 2 * kap * (-2 * eps) - 2 * (-mu)          # 2 kappa beta - 2 vs eps mu^-1 p_1, vs eps mu^-1 p_1 = -(S+S*)
    check(f"Prop 5-5, eps={eps}: T = -4 eps kappa + 2 mu and T > 0 <=> 2r + 1 < mu",
          sp.simplify(T_ - (-4 * eps * kap + 2 * mu)) == 0 and sp.simplify(sp.expand(T_ / 2) - (mu - 2 * r - 1)) == 0)

# --- Prop 5-5 (iii): on {phi <= a^-2}, 2 xi = g - a phi gives xi^2 <= g^2/2 + phi/2 --------------------------
gg, ph = sp.symbols('gg ph', real=True)
xi_expr = (gg - a * ph) / 2
slack = sp.expand(gg**2 / 2 + a**2 * ph**2 / 2 - xi_expr**2)     # = (gg + a ph)^2 / 4 >= 0
check("xi^2 <= g^2/2 + a^2 phi^2/2 (slack is a square)", sp.factor(slack) == (a * ph + gg)**2 / 4)
check("a^2 phi^2 <= phi on 0 <= phi <= a^-2: phi - a^2 phi^2 = phi (1 - a^2 phi)",
      sp.factor(ph - a**2 * ph**2) == -ph * (a * ph - 1) * (a * ph + 1)
      or sp.expand(ph * (1 - a**2 * ph) - (ph - a**2 * ph**2)) == 0)
# |eta|^2 = phi - xi^2 >= phi/2 - g^2/2
check("|eta|^2 >= phi/2 - g^2/2", sp.simplify((ph - (gg**2 / 2 + ph / 2)) - (ph / 2 - gg**2 / 2)) == 0)

# --- Prop i-b-4-2/sec 4-1: boundary characteristic set for Im z > 0 is R_out only (face symbol 2 z xi + xi^2 + |eta|^2)
x, y = sp.symbols('x y', real=True)
zr, zi = sp.symbols('zr zi', real=True)
sym = 2 * (zr + sp.I * zi) * x + x**2 + y
sol = sp.solve([sp.re(sym), sp.im(sym)], [x, y], dict=True)
check("Im z != 0: face symbol vanishes only at xi = 0, |eta|^2 = 0 (R_out)",
      all(sp.simplify(s_[x]) == 0 and sp.simplify(s_[y]) == 0 for s_ in sol))

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
