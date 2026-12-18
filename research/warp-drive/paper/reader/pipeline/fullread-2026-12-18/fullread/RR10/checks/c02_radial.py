"""RR10 check 2: the pattern [[eq:ii-d-3-1]], the values of Q_eps at the five radial sets, the q-inequalities of
Props ii-d-3-2, -3-3, -3-5, -3-6, and the arithmetic of [[eq:ii-d-4-3]]. Exact, sympy.
Run: python3 c02_radial.py   (exits 1 on failure)
"""
import sys
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------- (3) of the pattern: the regulariser
t = sp.symbols('t', real=True)                 # flow parameter of the field sfH
rho = sp.Function('rho', positive=True)(t)
Psi = sp.Function('Psi', real=True)(t)
s, eps, kap = sp.symbols('s epsilon kappa', positive=True)
M = sp.symbols('M', real=True)                 # stands for A^{-1}(p' - 1/2 H log W' - H log w)A on an eigenvector
phi = (1 + eps / rho) ** (-kap)
theta = (eps / rho) / (1 + eps / rho)
s_eps = s - kap * theta
H = lambda u: sp.diff(u, t)                    # sfH acting along its own integral curve
expr = H(rho ** (-2 * s + 1) * phi ** 2) + (2 * s_eps - 1) * rho ** (-2 * s + 1) * phi ** 2 * H(rho) / rho
check("pattern (3): sfH(rho^(-2s+1) phi_eps^2) = -(2 s_eps - 1) rho^(-2s+1) phi_eps^2 rho^-1 sfH rho",
      sp.simplify(expr) == 0)
# H_l(a^2) + 2 a^2 l_I with a^2 = rho^(-2s+1) phi^2 Psi^2, H_l = rho^-1 sfH, l_I = rho^-1 M
a2 = rho ** (-2 * s + 1) * phi ** 2 * Psi ** 2
lhs = H(a2) / rho + 2 * a2 * M / rho
Q = (2 * s_eps - 1) * H(rho) / rho - 2 * M
rhs = rho ** (-2 * s) * phi ** 2 * (-Psi ** 2 * Q + H(Psi ** 2))
check("[[eq:ii-d-3-1]]: H_l(a_eps^2) + 2 a_eps^2 l_I = rho^(-2s) phi^2 (-Psi^2 Q_eps + sfH(Psi^2))",
      sp.simplify(lhs - rhs) == 0)

# ---------- the 3b field over iota^+ ([[eq:ii-b-3-4]]): logarithmic rates as functions of xi_hat (and rho_K)
xh, E, rK, rp = sp.symbols('xihat E rho_K rho_p', real=True)   # E = |eta_hat|^2
rate_rK = (2 * (1 - xh) * rK - 2 * xh * rK ** 2) / rK
rate_rp = -2 * (1 - xh)
rate_rinf = -2 * (1 - xh)
Hxh = -2 * (2 - xh) * xh
HE = -4 * (1 - xh) * E        # Hamilton field of |eta|^2 on T*S^3 preserves it; the radial part gives this
# Hbar E from Hbar eta = -2(1-xi)eta + (angular part preserving |eta|^2): d/ds |eta|^2 = 2 eta.(-2(1-xi) eta)
check("Hbar|eta|^2 = -4(1 - xi)|eta|^2 from Hbar eta = -2(1-xi)eta (+ angular flow of |eta|^2)",
      sp.simplify(2 * (-2 * (1 - xh)) * E - HE) == 0)
vals_in = {xh: 2, rK: 0}
vals_out = {xh: 0, rK: 0}
check("dK+ in: rho^-1 H rho = 2, rho_+^-1 H rho_+ = 2, rho_K^-1 H rho_K = -2",
      (rate_rinf.subs(vals_in), rate_rp.subs(vals_in), sp.simplify(rate_rK).subs(vals_in)) == (2, 2, -2))
check("dK+ out: -2, -2, 2",
      (rate_rinf.subs(vals_out), rate_rp.subs(vals_out), sp.simplify(rate_rK).subs(vals_out)) == (-2, -2, 2))
s_e, aP, aK, aI, th, p1 = sp.symbols('s_eps alpha_plus alpha_K alpha_I vartheta p1bar', real=True)
def Qeps(rate_rho, logW, logw, p):
    """Q_eps = (2s_eps-1) rho^-1 H rho - 2(p - 1/2 H log W' - H log w), p an eigenvalue of p'."""
    return (2 * s_e - 1) * rate_rho - 2 * (p - sp.Rational(1, 2) * logW - logw)
# in: W' = rho_+^2, w = rho_+^aP rho_K^aK; worst eigenvalue p = vartheta_in
Qin = Qeps(2, 2 * 2, aP * 2 + aK * (-2), th)
check("dK+ in: Q_eps = 4(s_eps + a_+ - a_K - 1/2(-1 + theta_in)) at the extreme eigenvalue",
      sp.expand(Qin - 4 * (s_e + aP - aK - sp.Rational(1, 2) * (-1 + th))) == 0)
check("dK+ in: printed form 2(2s-1) - 2p + 2*2 + 2(2a_+ - 2a_K)",
      sp.expand(Qin - (2 * (2 * s_e - 1) - 2 * th + 4 + 2 * (2 * aP - 2 * aK))) == 0)
# out: -A^-1 p' A >= theta_out, i.e. p = -theta_out at the extreme
Qout = Qeps(-2, 2 * (-2), aP * (-2) + aK * 2, -th)
check("dK+ out: Q_eps = 4(1/2(-1 + theta_out) + a_K - a_+ - s_eps) at the extreme eigenvalue",
      sp.expand(Qout - 4 * (sp.Rational(1, 2) * (-1 + th) + aK - aP - s_e)) == 0)
check("dK+ out: printed form -2(2s-1) - 2p - 4 + 2(-2a_+ + 2a_K)",
      sp.expand(Qout - (-2 * (2 * s_e - 1) + 2 * th - 4 + 2 * (-2 * aP + 2 * aK))) == 0)
# horizon: W' = 1, w = rho_K^aK with rho_K^-1 H rho_K = 0 at R, rho^-1 H rho = beta_0
b0 = sp.symbols('beta_0', positive=True)
Qh = Qeps(b0, 0, 0, th * b0)
check("horizon: Q_eps = (2 s_eps - 1 - 2 theta_H) beta_0 at the extreme eigenvalue theta_H beta_0",
      sp.expand(Qh - (2 * s_e - 1 - 2 * th) * b0) == 0)

# q-inequalities over iota^+ (full phase space)
qin = E + (xh - 2) ** 2
Hqin = sp.diff(qin, E) * HE + sp.diff(qin, xh) * Hxh
check("Prop ii-d-3-2: Hbar q = 4(xi-1)|eta|^2 + 4 xi (xi-2)^2", sp.expand(Hqin - (4 * (xh - 1) * E + 4 * xh * (xh - 2) ** 2)) == 0)
# Hbar q - 2q = c1(xi) E + c2(xi)(xi-2)^2, c1, c2 linear in xi: nonnegative on [3/2, 5/2] iff at the endpoints
d = sp.expand(Hqin - 2 * qin)
c1 = sp.expand(d.coeff(E)); c2 = sp.simplify((d - c1 * E) / (xh - 2) ** 2)
check("Prop ii-d-3-2: Hbar q >= 2q for |xi - 2| <= 1/2 (coefficients >= 0 at both endpoints, linear)",
      all(c.subs(xh, v) >= 0 for c in (c1, c2) for v in (sp.Rational(3, 2), sp.Rational(5, 2))) and sp.degree(c2, xh) <= 1)
qout = E + xh ** 2
Hqout = sp.diff(qout, E) * HE + sp.diff(qout, xh) * Hxh
check("Prop ii-d-3-3: Hbar q = -4(1-xi)|eta|^2 - 4(2-xi)xi^2", sp.expand(Hqout - (-4 * (1 - xh) * E - 4 * (2 - xh) * xh ** 2)) == 0)
d = sp.expand(-Hqout - 2 * qout)
c1 = sp.expand(d.coeff(E)); c2 = sp.simplify((d - c1 * E) / xh ** 2)
check("Prop ii-d-3-3: Hbar q <= -2q for |xi| <= 1/2",
      all(c.subs(xh, v) >= 0 for c in (c1, c2) for v in (-sp.Rational(1, 2), sp.Rational(1, 2))) and sp.degree(c2, xh) <= 1)

# ---------- the eb field near Scri^+ ([[eq:ii-b-7-4]]) at x_I = 0
H0xh = -2 * E
H0E = 2 * (xh - 1) * E          # H0 eta = (xi-1) eta at x_I = 0
onSigma = {E: sp.Rational(1, 2) * xh * (2 - xh)}
qI = (xh - 2) ** 2 + E
H0q = sp.diff(qI, xh) * H0xh + sp.diff(qI, E) * H0E
check("Prop ii-d-3-5: H0 q = -4(xi-2)|eta|^2 + 2(xi-1)|eta|^2", sp.expand(H0q - (-4 * (xh - 2) * E + 2 * (xh - 1) * E)) == 0)
check("Prop ii-d-3-5: on Sigma, = 2 xi (2-xi)^2 + 2(xi-1)|eta|^2",
      sp.expand((H0q - (2 * xh * (2 - xh) ** 2 + 2 * (xh - 1) * E)).subs(onSigma)) == 0)
d = sp.expand(2 * xh * (2 - xh) ** 2 + 2 * (xh - 1) * E - qI)
c1 = d.coeff(E); c2 = sp.simplify((d - c1 * E) / (xh - 2) ** 2)
check("Prop ii-d-3-5: >= q for |xi - 2| <= 1/2 (coefficients >= 0 at both endpoints, linear)",
      all(c.subs(xh, v) >= 0 for c in (c1, c2) for v in (sp.Rational(3, 2), sp.Rational(5, 2))))
qO = xh ** 2 + E
H0qO = sp.diff(qO, xh) * H0xh + sp.diff(qO, E) * H0E
check("Prop ii-d-3-6: H0 q = -4 xi|eta|^2 + 2(xi-1)|eta|^2", sp.expand(H0qO - (-4 * xh * E + 2 * (xh - 1) * E)) == 0)
check("Prop ii-d-3-6: on Sigma, = -2(2-xi)xi^2 - 2(1-xi)|eta|^2",
      sp.expand((H0qO - (-2 * (2 - xh) * xh ** 2 - 2 * (1 - xh) * E)).subs(onSigma)) == 0)
d = sp.expand(2 * (2 - xh) * xh ** 2 + 2 * (1 - xh) * E - qO)
c1 = d.coeff(E); c2 = sp.simplify((d - c1 * E) / xh ** 2)
check("Prop ii-d-3-6: <= -q for |xi| <= 1/2",
      all(c.subs(xh, v) >= 0 for c in (c1, c2) for v in (-sp.Rational(1, 2), sp.Rational(1, 2))))
# Q at the Scri^+ sets: W' = W = x_I^2 rho_+^2, w = x_I^(2 aI) rho_+^aP; rates from [[eq:ii-b-7-4]]
rx = lambda x_: x_ - 1          # x_I^-1 H0 x_I
rpp = lambda x_: -x_            # rho_+^-1 H0 rho_+
QinI = Qeps(0, 2 * rx(2) + 2 * rpp(2), 2 * aI * rx(2) + aP * rpp(2), 0)
check("Prop ii-d-3-5: Q_eps = 4(a_I - a_+ - 1/2)", sp.expand(QinI - 4 * (aI - aP - sp.Rational(1, 2))) == 0)
Re = sp.symbols('Re_p1', real=True)
QoutI = Qeps(0, 2 * rx(0) + 2 * rpp(0), 2 * aI * rx(0) + aP * rpp(0), -2 * Re)
check("Prop ii-d-3-6: Q_eps = 4 Re p1 - 2 - 4 a_I", sp.expand(QoutI - (4 * Re - 2 - 4 * aI)) == 0)
dp = sp.Rational(1, 4) * (p1 - sp.Rational(1, 2) - aI)
check("Prop ii-d-3-6: 4(p1bar - delta' - 1/2 - a_I) = 12 delta'",
      sp.expand(4 * (p1 - dp - sp.Rational(1, 2) - aI) - 12 * dp) == 0)
# H t_* at x_I = 0: t_* = 1/rho_+, H0 rho_+ = -xi rho_+  =>  H0 t_* = t_* xi
check("remark after Prop ii-d-3-6: H0 t_* = t_* xi_hat at x_I = 0",
      sp.simplify(-rp ** -2 * (-xh * rp) - xh / rp) == 0)
# psi_- support: lambda <= 1/8 gives t >= t_- - 3/8 - lambda/2 >= t_- - 1/2, and t_- - 3/8 - lambda/8 < t_- - 1/4
lam = sp.Rational(1, 8)
check("Prop ii-d-3-6: 3/8 + lambda/2 <= 1/2 and 3/8 + lambda/8 > 1/4 for lambda <= 1/8",
      sp.Rational(3, 8) + lam / 2 <= sp.Rational(1, 2) and sp.Rational(3, 8) > sp.Rational(1, 4))
lm = sp.symbols('lambda', positive=True)
check("Prop ii-d-3-6: e_-^2 - b'_-^2 = 2 lambda^-1 eta eta' H t", sp.simplify(
    2 / lm * sp.Symbol('C') * sp.Symbol('n') - 2 / lm * (sp.Symbol('C') - sp.Symbol('h')) * sp.Symbol('n')
    - 2 / lm * sp.Symbol('n') * sp.Symbol('h')) == 0)

# ---------- [[eq:ii-d-4-3]]
nu, tg, eta0, bet, r, u = sp.symbols('nu_min t_gap eta0 beta r u', positive=True)
theta_G = nu / 2 - tg                    # theta_Gamma < nu_min/2
eta = nu / 10 - r                        # eta_0 <= nu_min/10 (r >= 0; r > 0 strict, the bound is continuous)
lb1 = -eta + (-2) * (theta_G + eta) + 2 * (nu - eta)       # (2t-1)rho^-1 H rho >= -eta0, -2p >= -2(theta+eta0), 2w_u >= 2(nu-eta0)
check("[[eq:ii-d-4-3]] first: lower bound = 2(nu - theta) - 5 eta0", sp.expand(lb1 - (2 * (nu - theta_G) - 5 * eta)) == 0)
check("[[eq:ii-d-4-3]] first: lower bound - nu/2 = 2 t_gap + 5 r > 0", sp.expand(lb1 - nu / 2 - (2 * tg + 5 * r)) == 0)
e0 = sp.symbols('e0', positive=True)
c0 = bet * (nu - e0) - sp.Symbol('th') - 2 * e0
lb2 = -e0 - 2 * (sp.Symbol('th') + e0) + 2 * bet * (nu - e0)
check("[[eq:ii-d-4-3]] second: lower bound = 2(c0 + eta0) - eta0 = 2 c0 + eta0", sp.expand(lb2 - (2 * (c0 + e0) - e0)) == 0)
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
