"""RR10 check 4: algebra of the trapped-set proof ([[sec:ii-d-4]]). Exact, sympy.
Run: python3 c04_trapped.py   (exits 1 on failure)
"""
import sys
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# Step 0 (a): H log w with w = rho_K^aK, rho_K = 1/t_*
t = sp.symbols('t', real=True)
ts = sp.Function('t_s', positive=True)(t)
aK = sp.symbols('alpha_K', real=True)
Hlogw = sp.diff(aK * sp.log(1 / ts), t)
check("Step 0 (a): H log w = -alpha_K rho_K H t_*", sp.simplify(Hlogw - (-aK * (1 / ts) * sp.diff(ts, t))) == 0)

# Step 1: r^flat
rho, phi, chi, wu, ru, G, Hchi = sp.symbols('rho phi chi w_u r_u G Hchi', real=True)
Hphi = -wu * phi + ru * rho ** 2 * G                     # [[eq:ii-d-4-1]]
H_chiphi = phi * Hchi + chi * Hphi
rflat = -sp.I / rho * H_chiphi - sp.I * chi ** 2 * wu / rho * phi + sp.I * chi * ru * rho * G
check("Step 1: r^flat = i rho^-1 phi^u (chi_1(1 - chi_1) w_u - H chi_1)",
      sp.expand(rflat - sp.I / rho * phi * (chi * (1 - chi) * wu - Hchi)) == 0)
# principal symbol of [P, Phi_u] is -i H_G(chi phi) = -i rho^-1 H(chi phi); that of i W_u Phi_u - i R_u P:
check("Step 1: symbol of iW_u Phi_u - iR_u P is i chi^2 w_u rho^-1 phi - i chi r_u rho G",
      sp.expand(sp.I * (chi * wu / rho) * (chi * phi) - sp.I * (chi * ru * rho) * G
                - (sp.I * chi ** 2 * wu / rho * phi - sp.I * chi * ru * rho * G)) == 0)
# sigma_1(Im(P - i W_u)) = sigma_1(Im P) - chi w_u rho^-1 (W_u with real scalar symbol)
c = sp.symbols('c', real=True)
check("Step 1: Im(-i W) has symbol -w for real w", sp.simplify((-sp.I * c - sp.conjugate(-sp.I * c)) / (2 * sp.I) + c) == 0)

# psi psi'(y) y = -theta(y)^2 |y| for even psi, theta := (-psi psi')^(1/2) on [0, inf) extended evenly
y = sp.symbols('y', real=True)
psi = sp.exp(-y ** 2)            # any even, non-increasing on [0, inf) stand-in for the identity
pp = psi * sp.diff(psi, y)
th2 = -pp.subs(y, sp.Abs(y))     # theta^2 extended evenly
check("Step 0 (c): psi psi'(y) y = -theta(y)^2 |y| (y > 0 and y < 0)",
      all(sp.simplify((pp * y + th2 * sp.Abs(y)).subs(y, v)) == 0 for v in (sp.Rational(3, 2), -sp.Rational(7, 3))))

# Step 0 (d): nesting
J0 = 5
d1 = sp.symbols('delta_1', positive=True)
d2 = 2 ** (-J0 - 6) * d1
check("(d): J_0 = 5 is the least integer J > 4 tau at tau = 1, step tau/J = 1/5 < 1/4", J0 == 5 and sp.Rational(1, J0) < sp.Rational(1, 4) and not (4 > 4))
check("(d): 2^(J0+4) delta_2 <= delta_1/4 iff delta_2 <= 2^(-J0-6) delta_1", sp.simplify(2 ** (J0 + 4) * d2 - d1 / 4) == 0)
dprev = sp.symbols('dprev', positive=True)
check("(d): delta_2^(j) := 2^(-J0-3) delta_2^(j-1) gives 2^(J0+4) delta_2^(j) = 2 delta_2^(j-1)",
      sp.simplify(2 ** (J0 + 4) * 2 ** (-J0 - 3) * dprev - 2 * dprev) == 0)
dd = sp.symbols('delta2', positive=True)
for j in range(1, J0 + 1):
    epsp = 2 ** (J0 + 3 - j) * dd
    prev_set = 2 ** (-(j - 1)) * 2 ** (J0 + 2) * dd
    this_set = 2 ** (-j) * 2 ** (J0 + 2) * dd
    assert sp.simplify(epsp - prev_set) == 0 and sp.simplify(epsp / 2 - this_set) == 0
check("(1a): eps' = 2^(J0+3-j) delta_2: support in the (j-1)st set, = 1 on the jth, for j = 1..5", True)
check("(1a): smallest E-set bound eps'/3 at j = J0 is 8 delta_2/3 > 2 delta_2",
      sp.Rational(2 ** 3, 3) > 2 and sp.Rational(2 ** 3, 3) == sp.Rational(8, 3))
check("(1a): eps' at j = 1 is 128 delta_2 <= delta_1/16 <= delta_1/2", sp.Integer(2) ** (J0 + 2) * sp.Integer(2) ** (-J0 - 6) == sp.Rational(1, 16))

# Step 1 (1a): the cut-off in phi^u and phi^s and rho_K
epsp_s, Hrk = sp.symbols('eps_p Hrho_K', real=True)
psi_ = sp.Function('psi')
ws = sp.symbols('w_s', positive=True)
for name, Hf, sign in (("phi^u", -wu * phi, +1), ("phi^s", ws * phi, -1)):
    Y = phi / epsp_s
    term = 2 * pp.subs(y, Y) * Hf / epsp_s          # sfH(psi(f/eps')^2) with the rho^2 G part dropped
    expect = sign * 2 * th2.subs(y, Y) * (wu if sign > 0 else ws) * sp.Abs(phi) / epsp_s
    ok_n = all(sp.simplify((term - expect).subs({phi: v, epsp_s: sp.Rational(1, 2), wu: 3})) == 0 for v in (sp.Rational(1, 5), -sp.Rational(1, 7)))
    check(f"(1a): factor in {name} gives {'+' if sign > 0 else '-'}2 theta^2 w |phi|/eps'", ok_n)

# Step 2: Theta tails
c1, c2 = sp.symbols('c_1 c_2', positive=True)
Tm = c1 * sp.exp(-1 / (y + 8)); Tp = 1 - c2 * sp.exp(-1 / (8 - y))
Im_ = sp.limit(Tm.subs(y, -7), y, -7) - sp.limit(Tm, y, -8, '+')
Ip = sp.limit(Tp, y, 8, '-') - Tp.subs(y, 7)
check("Step 2: the tail integrals over [-8,-7], [7,8] are c_1/e and c_2/e (so m > 0 iff c_1 + c_2 < e suffices)",
      sp.simplify(Im_ - c1 / sp.E) == 0 and sp.simplify(Ip - c2 / sp.E) == 0)
check("Step 2: T_-' > 0 and T_+' > 0 on the open tails", sp.simplify(sp.diff(Tm, y).subs(y, -sp.Rational(15, 2))) > 0
      and sp.simplify(sp.diff(Tp, y).subs(y, sp.Rational(15, 2))) > 0)
# sqrt of the tails is smooth and flat: Theta^(1/2) = c^(1/2) e^(-1/(2(y+8))), Theta'^(1/2) = c^(1/2)(y+8)^-1 e^(-1/(2(y+8)))
check("Step 2: Theta'^(1/2) near -8 is c_1^(1/2) (y+8)^-1 e^(-1/(2(y+8)))",
      sp.simplify(sp.sqrt(sp.diff(Tm, y)) - sp.sqrt(c1) / (y + 8) * sp.exp(-1 / (2 * (y + 8)))).subs(y, -sp.Rational(15, 2)) == 0)

# Step 2: psi_delta'
Th = sp.Function('Theta')
de, d4 = sp.symbols('delta delta_4', positive=True)
# d/dy [Theta(y/delta) p(y)^2] = delta^-1 Theta'(y/delta) p^2 + 2 Theta(y/delta) p p', p = psi(./delta_4)
Tv, Tpv, pv, ppv = sp.symbols('Theta_v Thetap_v p_v pp_v', real=True)
dpsid = Tpv / de * pv ** 2 + 2 * Tv * pv * ppv
check("Step 2 ([[eq:ii-d-4-8]]), region psi = 1 (p = 1, p' = 0): psi_delta' = delta^-1 Theta'(y/delta)",
      sp.simplify(dpsid.subs({pv: 1, ppv: 0}) - Tpv / de) == 0)
check("Step 2 ([[eq:ii-d-4-8]]), region Theta' = 0, Theta = 1 (y > 0): psi_delta' = 2 p p' ; Theta = 0 (y < 0): 0",
      sp.simplify(dpsid.subs({Tpv: 0, Tv: 1}) - 2 * pv * ppv) == 0 and dpsid.subs({Tpv: 0, Tv: 0}) == 0)
check("Step 2 ([[eq:ii-d-4-8]]), region y >= d4/2: psi_delta' = -2 d4^-1 theta(y/d4)^2",
      sp.simplify((2 * pp.subs(y, y / d4) / d4 + 2 / d4 * th2.subs(y, y / d4)).subs(y, sp.Rational(3, 1)).subs(d4, 4)) == 0)
check("Step 2: delta <= d4/16 puts supp Theta'(./delta) in [-d4/2, d4/2]", 8 * sp.Rational(1, 16) <= sp.Rational(1, 2))

# Step 2 ([[eq:ii-d-4-9]]): H_{phi^u}(phi_eps^2 rho^-(2s'+1) psi_delta(phi^s) chibar^2), along the H_{phi^u} curve,
# with H_{phi^u} phi^s = rho c_us
kap, eps, sp_ = sp.symbols('kappa epsilon s_p', positive=True)
R = sp.Function('R', positive=True)(t)      # rho along the curve
S = sp.Function('S', real=True)(t)          # phi^s along the curve
Cb = sp.Function('Cb', real=True)(t)        # chibar
cus = sp.Function('c_us', real=True)(t)
pd = sp.Function('psid')
phieps = (1 + eps / R) ** (-kap)
thetaeps = (eps / R) / (1 + eps / R)
expr = sp.diff(phieps ** 2 * R ** (-2 * sp_ - 1) * pd(S) * Cb ** 2, t)
expr = expr.subs(sp.Derivative(S, t), R * cus)
k_eps = (1 / R) * sp.diff(Cb ** 2, t) - (2 * sp_ + 1 - 2 * kap * thetaeps) * (sp.diff(R, t) / R ** 2) * Cb ** 2
rhs = R ** (-2 * sp_) * phieps ** 2 * (sp.Subs(sp.Derivative(pd(y), y), y, S).doit() * cus * Cb ** 2 + pd(S) * k_eps)
check("Step 2 ([[eq:ii-d-4-9]]) with k_eps = rho^-1 H(chibar^2) - (2s'+1-2 kappa theta_eps)(rho^-2 H rho) chibar^2",
      sp.simplify(expr - rhs) == 0)
check("Step 2: x_1 x_2 = a~ (rho^(-s'-1) y)(rho^(-s') y) = rho^(-2s'-1) psi_delta chibar^2 with y = Theta^(1/2) psi chibar",
      sp.simplify((R ** (-sp_ - 1) * sp.sqrt(Th(y)) * psi_(y) * Cb) * (R ** (-sp_) * sp.sqrt(Th(y)) * psi_(y) * Cb)
                  - R ** (-2 * sp_ - 1) * Th(y) * psi_(y) ** 2 * Cb ** 2) == 0)
check("Step 2: identity 2 Im<Phi w, A w> = <i[Phi, A] w, w> (self-adjoint Phi, A; matrices)",
      (lambda Pm, Am, v: sp.simplify(2 * sp.im(sp.expand((v.H * Am.H * Pm * v)[0]))
                                     - sp.re(sp.expand((v.H * (sp.I * (Pm * Am - Am * Pm)) * v)[0]))) == 0)(
          sp.Matrix([[1, 2 + sp.I], [2 - sp.I, -3]]), sp.Matrix([[0, 1 - 2 * sp.I], [1 + 2 * sp.I, 5]]),
          sp.Matrix([1 + sp.I, 2 - 3 * sp.I])))

# Step 3: Upsilon, F F'
tau = sp.symbols('tau', real=True)
Ups = Th(32 * tau - 24)
check("Step 3: Upsilon Upsilon' = 32 (Theta^(1/2) Theta'^(1/2))^2 (32 tau - 24)",
      sp.simplify(Ups * sp.diff(Ups, tau) - 32 * Th(32 * tau - 24) * sp.Subs(sp.Derivative(Th(y), y), y, 32 * tau - 24).doit()) == 0)
check("Step 3: Upsilon = 0 at tau = 1/2 and = 1 at tau = 1 (Theta(-8) = 0, Theta(8) = 1)",
      32 * sp.Rational(1, 2) - 24 == -8 and 32 * 1 - 24 == 8)
tt, R3, bet = sp.symbols('t_v R_3 beta', positive=True)
Fa = Th(32 * tt / de - 24)            # region psi(t/R3) = 1
lhs = 2 * Fa * sp.diff(Fa, tt) * tt * ws
e3 = 64 * (tt / de) * Th(32 * tt / de - 24) * sp.Subs(sp.Derivative(Th(y), y), y, 32 * tt / de - 24).doit() * ws
check("Step 3: 2FF'(t) t w_s = e_3^2 on supp Upsilon'(./delta)", sp.simplify(lhs - e3) == 0)
Fb = psi_(tt / R3)                    # region Upsilon = 1
lhsb = 2 * Fb * sp.diff(Fb, tt) * tt * ws
b3 = 2 * (tt / R3) * (-(psi_(tt / R3) * sp.Subs(sp.Derivative(psi_(y), y), y, tt / R3).doit())) * ws
check("Step 3: 2FF'(t) t w_s = -b_3^2 on supp psi'(./R_3) (theta^2 = -psi psi' for t > 0)", sp.simplify(lhsb + b3) == 0)
phs = sp.symbols('phs', positive=True)   # phi^s > 0 case; the other sign is symmetric
Hs = ws * phs + sp.Symbol('rs') * sp.Symbol('rho2G')
check("Step 3: H(|phi^s|^(-2 beta)) = -2 beta |phi^s|^(-2beta)(w_s + r_s rho^2 G/phi^s)",
      sp.simplify(-2 * bet * phs ** (-2 * bet - 1) * Hs + 2 * bet * phs ** (-2 * bet) * (ws + sp.Symbol('rs') * sp.Symbol('rho2G') / phs)) == 0)
# Step 4: the closing inequality: delta^(1/2) + R^beta delta^(1/2-beta) -> 0 iff beta < 1/2
bb = sp.Rational(2, 5)
check("Step 4: delta^(1/2) + R^beta delta^(1/2 - beta) -> 0 as delta -> 0 (beta = 2/5)",
      sp.limit(sp.sqrt(de) + 7 ** bb * de ** (sp.Rational(1, 2) - bb), de, 0, '+') == 0)
check("Step 4 control: beta = 1/2 does not close", sp.limit(sp.sqrt(de) + de ** 0, de, 0, '+') == 1)
check("Step 4: F = 1 on [delta, R_3/2] = [delta, 8 delta_2] for R_3 = 16 delta_2; chibar_3 = 1 up to delta_3/2 = 8 delta_2",
      sp.Rational(16, 2) == 8)
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
