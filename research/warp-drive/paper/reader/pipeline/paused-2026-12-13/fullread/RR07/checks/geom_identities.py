"""RR07 checks: coordinate identities of Chapter 14 (23-s04-compactified.md), lines 1-430.

Each check prints OK or FAIL.  Pure sympy, exact.
"""
import sympy as sp

ok_all = True


def check(name, expr):
    global ok_all
    e = sp.simplify(expr)
    good = (e == 0)
    ok_all &= good
    print(("OK  " if good else "FAIL"), name, "" if good else e)


t, r, ts = sp.symbols('t r t_s', positive=True)

# eq:ii-a-defining (line 91) and relations of line 93, with t_* = t - r
xI = sp.sqrt(ts / (ts + r))
rp = (ts + r) / (ts * r)
rK = r / (ts + r)
check("rho_+ rho_K = 1/t_*", rp * rK - 1 / ts)
check("x_I^2 rho_+ = 1/r", xI**2 * rp - 1 / r)
check("x_I^2 rho_+ rho_K = 1/(t_*+r)", xI**2 * rp * rK - 1 / (ts + r))
# line 1377 and line 14: x_I^8 rho_+^5 rho_K = 1/(t_* r^4)
check("x_I^8 rho_+^5 rho_K = 1/(t_* r^4)", xI**8 * rp**5 * rK - 1 / (ts * r**4))
check("dim 3+1: x_I^6 rho_+^4 rho_K = 1/(t_* r^3)", xI**6 * rp**4 * rK - 1 / (ts * r**3))

# Spanning sets, line 115-118: vector fields act on functions of (t, r)
f = sp.Function('f')


def apply_tr(a, b, F):
    """vector field a d_t + b d_r applied to F(t,r)"""
    return a * sp.diff(F, t) + b * sp.diff(F, r)


# chart near K+ cap iota+: rho_+ = 1/r, rho_K = r/t
P, K = sp.symbols('P K', positive=True)
g = sp.Function('g')
F = g(1 / r, r / t)  # function of (rho_+, rho_K)
dP = sp.Subs(sp.Derivative(g(P, K), P), (P, K), (1 / r, r / t)).doit()
dK = sp.Subs(sp.Derivative(g(P, K), K), (P, K), (1 / r, r / t)).doit()
# -rho_+ d_{rho_+} = t d_t + r d_r
check("-rho_+ d_rho_+ = t d_t + r d_r (K+ iota+)",
      apply_tr(t, r, F) - (-(1 / r) * dP))
check("-rho_K d_rho_K = t d_t (K+ iota+)", apply_tr(t, 0, F) - (-(r / t) * dK))
# line 130: r d_t = -rho_K^2 d_rho_K, r d_r = rho_K d_rho_K - rho_+ d_rho_+
check("r d_t = -rho_K^2 d_rho_K", apply_tr(r, 0, F) - (-(r / t)**2 * dK))
check("r d_r = rho_K d_K - rho_+ d_P", apply_tr(0, r, F) - ((r / t) * dK - (1 / r) * dP))

# chart near I+_1 cap iota+_1: rho_+ = 1/(t-r), rho_I = (t-r)/r
F2 = g(1 / (t - r), (t - r) / r)
dP2 = sp.Subs(sp.Derivative(g(P, K), P), (P, K), (1 / (t - r), (t - r) / r)).doit()
dI2 = sp.Subs(sp.Derivative(g(P, K), K), (P, K), (1 / (t - r), (t - r) / r)).doit()
check("-rho_+ d_rho_+ = t d_t + r d_r (I+ iota+)", apply_tr(t, r, F2) - (-(1 / (t - r)) * dP2))
check("rho_I d_I - rho_+ d_+ = (t-r) d_t", apply_tr(t - r, 0, F2)
      - (((t - r) / r) * dI2 - (1 / (t - r)) * dP2))
check("-rho_I d_rho_I = r(d_t + d_r)", apply_tr(r, r, F2) - (-((t - r) / r) * dI2))

# commutators line 131, 152, 174
def comm(V, W):
    """[V,W] for V=(a,b), W=(c,d) as a d_t + b d_r"""
    a, b = V
    c, d = W
    return (apply_tr(a, b, c) - apply_tr(c, d, a), apply_tr(a, b, d) - apply_tr(c, d, b))


c1 = comm((0, r), (r, 0))
check("[r d_r, r d_t] = r d_t (t-comp)", c1[0] - r)
check("[r d_r, r d_t] = r d_t (r-comp)", c1[1])
c2 = comm((t, 0), (r, 0))
check("[t d_t, r d_t] = -r d_t", c2[0] + r)
c3 = comm((t, 0), (0, r))
check("[t d_t, r d_r] = 0", c3[0] + c3[1])

# line 179: t_* d_{t_*} at fixed r equals (1 - r/t) t d_t near K+ (t>0)
check("t_* d_t_* = (1 - r/t) t d_t", (t - r) - (1 - r / t) * t)
# near K-: t<0, rho_K = r/|t| = -r/t ; t_* d_t_* = (t - r) d_t = (1 + rho_K) t d_t
tn = sp.symbols('tn', negative=True)
rhoKm = r / (-tn)
check("near K-: t_* d_t_* = (1 + rho_K) t d_t (so (1 - rho_K) is K+ only)", (tn - r) - (1 + rhoKm) * tn)

# Edge-b, lines 188-198: rho_+ = 1/t_*, x_I = (t_*/r)^(1/2)
rp_, x_ = sp.symbols('rho_p x_I', positive=True)
ts_e = 1 / rp_
r_e = 1 / (rp_ * x_**2)
# Jacobian d(t_*, r)/d(rho_+, x_I)
J = sp.Matrix([[sp.diff(ts_e, rp_), sp.diff(ts_e, x_)], [sp.diff(r_e, rp_), sp.diff(r_e, x_)]])
# dt_* = -rho_+^{-1} drho_+/rho_+
check("dt_* coefficient of drho_+", J[0, 0] - (-1 / rp_ * 1 / rp_))
check("dt_* coefficient of dx_I", J[0, 1])
check("dr coeff drho_+", J[1, 0] - (-1 / rp_ / x_**2 / rp_))
check("dr coeff dx_I", J[1, 1] - (-1 / rp_ / x_**2 * 2 / x_))
# vector fields: inverse Jacobian gives d_{t_*}, d_r in (rho_+, x_I) components
Jinv = J.inv()  # rows: (d rho_+, d x_I) per (dt_*, dr)
# d_{t_*} = Jinv[:,0] . (d_rho, d_x)
check("d_t_* rho-comp = rho_+*(-rho_+)", Jinv[0, 0] - rp_ * (-rp_))
check("d_t_* x-comp = rho_+ (1/2) x_I", Jinv[1, 0] - rp_ * sp.Rational(1, 2) * x_)
check("d_r rho-comp = 0", Jinv[0, 1])
check("d_r x-comp = -(1/2) rho_+ x_I^2 * x_I", Jinv[1, 1] - (-sp.Rational(1, 2) * rp_ * x_**2 * x_))

# metric (line 195): gbar = -dt_*^2 - 2 dt_* dr + r^2 g_S, in basis (A=drho/rho, B=dx/x)
# dt_* = a1 A + a2 B, dr = b1 A + b2 B
a1, a2 = -1 / rp_, 0
b1, b2 = -1 / (rp_ * x_**2), -2 / (rp_ * x_**2)
G = sp.Matrix([[-a1 * a1 - (a1 * b1 + b1 * a1), -a1 * a2 - (a1 * b2 + a2 * b1)],
               [0, -a2 * a2 - (a2 * b2 + b2 * a2)]])
G[1, 0] = G[0, 1]
# claimed: 2 x^-2 rho^-2 ( -(A) (x)_s [(1 + x^2/2) A + 2 B] ) ; symmetric product A(x)_s C = (A C + C A)/2
pref = 2 / (x_**2 * rp_**2)
Gc = pref * sp.Matrix([[-(1 + x_**2 / 2), -1], [-1, 0]])
check("gbar (A,A)", G[0, 0] - Gc[0, 0])
check("gbar (A,B)", G[0, 1] - Gc[0, 1])
check("gbar (B,B)", G[1, 1] - Gc[1, 1])
# angular: r^2 = rho^-2 x^-4 ; claimed pref * 1/(2 x^2) * g_S
check("gbar angular", r_e**2 - pref / (2 * x_**2))
check("eb block nondegenerate (det = -1)", sp.Matrix([[-(1 + x_**2 / 2), -1], [-1, 0]]).det() + 1)

# Lemma ii-a-2-5 (lines 215-216): x_I dx0, x_I^-1 dx1 with dx0 = dt_* + 2 dr, dx1 = dt_*
x0A = x_ * (a1 + 2 * b1)
x0B = x_ * (a2 + 2 * b2)
check("x_I dx0 A-coeff", x0A - (-(1 / rp_) / x_ * (2 + x_**2)))
check("x_I dx0 B-coeff", x0B - (-(1 / rp_) / x_ * 4))
check("x_I^-1 dx1 A-coeff", a1 / x_ - (-(1 / rp_) / x_))
check("x_I^-1 dx1 B-coeff", a2 / x_)
check("r dw = rho^-1 x^-1 * x^-1 dw", r_e - (1 / rp_) / x_ * (1 / x_))
check("x_I^-1 dt_* , x_I dr span: x_I dr A", x_ * b1 - (-(1 / rp_) / x_))
check("x_I dr B", x_ * b2 - (-(1 / rp_) / x_ * 2))

# Slicing (line 280-283)
check("r/(t-r) = (r/t)/(1-r/t)", r / (t - r) - (r / t) / (1 - r / t))
rho0 = 1 / (r - t + 2)
rhoI = (r - t + 2) / r
check("t=0 iff rho_I(1-2rho_0)=1: identity rho_I(1-2rho_0) = 1 - t/r", rhoI * (1 - 2 * rho0) - (1 - t / r))

# line 306: R = r/t_*, tau = 1/t_*: r d_{t_*} = -R(R d_R + tau d_tau), r d_r = R d_R (in (t_*, r))
R_, T_ = sp.symbols('R T', positive=True)
h = sp.Function('h')
H = h(r / ts, 1 / ts)
hR = sp.Subs(sp.Derivative(h(R_, T_), R_), (R_, T_), (r / ts, 1 / ts)).doit()
hT = sp.Subs(sp.Derivative(h(R_, T_), T_), (R_, T_), (r / ts, 1 / ts)).doit()
check("r d_t* = -R(R d_R + tau d_tau)", r * sp.diff(H, ts) - (-(r / ts) * ((r / ts) * hR + (1 / ts) * hT)))
check("r d_r = R d_R", r * sp.diff(H, r) - (r / ts) * hR)
# lemma ii-a-2-11 proof: tau/(1/v) = 1/r with v = t_*/r
check("tau v = 1/r", (1 / ts) * (ts / r) - 1 / r)
# lemma ii-a-2-11: 1/v = r/t_* = (r/t)(1-r/t)^-1 with t = t_*+r
check("1/v = (r/t)/(1-r/t)", r / ts - (r / (ts + r)) / (1 - r / (ts + r)))

print("ALL OK" if ok_all else "SOME FAILED")
