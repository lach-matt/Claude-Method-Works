"""RR12 check 03: the thresholds T of (R1)-(R4) in lem:ii-f-3-3, the orders k = o - (m - e)/2,
kappa-tilde at F_I and F_K, adjoint orders, and the weight bookkeeping of eq:ii-f-3-3. sympy, exact."""
import sympy as sp
ok = True
def check(name, expr):
    global ok
    e = sp.simplify(expr)
    good = all(v == 0 for v in e) if isinstance(e, sp.MatrixBase) else (e == 0)
    ok &= bool(good)
    print(("PASS " if good else "FAIL ") + name + ("" if good else f"  residual={e}"))

gI, ap, b, y, h, S, pin, nu1, thin, Sbar = sp.symbols('gamma_I alpha_p b y h S p_in nu_1 theta_in Sbar', real=True)
gcf = -(ap + 2)
gp = ap + sp.Rational(5, 2)
# orders (s; a, c, l; b) as tuples
def sub(u, v): return tuple(sp.simplify(p - q) for p, q in zip(u, v))
def add(u, v): return tuple(sp.simplify(p + q) for p, q in zip(u, v))
def sc(k, u): return tuple(sp.simplify(k*p) for p in u)
s_ = sp.symbols('s')
o = (s_, 2*gI, gcf, gcf, b)
e = (1, 0, 0, 0, 1); e1 = (1, 0, 0, 0, 0); m = (2, -2, 2, 0, 0)
k = sub(o, sc(sp.Rational(1, 2), sub(m, e)))
print("  k =", k)
check("k = (s - 1/2; a + 1, c - 1, l; b + 1/2)", sp.Matrix(k) - sp.Matrix((s_ - sp.Rational(1, 2), 2*gI + 1, gcf - 1, gcf, b + sp.Rational(1, 2))))
# kappa at F_I: k_0f = a + 1 = 2 gamma_I + 1 ; at F_K: k_tf - b_k = l - b - 1/2 = gamma_cf - b - 1/2
kI = k[1]; kK = k[3] - k[4]
check("kappa F_I = 2 gamma_I + 1", kI - (2*gI + 1))
check("kappa F_K = gamma_cf - b - 1/2", kK - (gcf - b - sp.Rational(1, 2)))
# Y_o = H^(o - m + e - e_1): (s'-2; 2gI+2, gcf-2, gcf; b+1)
Y = add(sub(o, m), sub(e, e1))
check("Y_o orders", sp.Matrix(Y) - sp.Matrix((s_ - 2, 2*gI + 2, gcf - 2, gcf, b + 1)))
# adjoint order o* = -o + m - e + e_1 is minus Y_o
ostar = add(sc(-1, o), sub(m, sub(e, e1)))
check("o* = -Y_o", sp.Matrix(ostar) + sp.Matrix(Y))
# varpi^-1 p_1 values (eq3-7, eq3-8 at the radial points) and thresholds, sigma = eps = +1
T = lambda kap, beta, p1: 2*kap*beta - 2*p1
p1_FI = lambda xi: (sp.Rational(5, 2) + S)*xi - (4 + 2*S)        # eq3-7, S = Re S_0
p1_FK = lambda xi: -(pin/2 + 4)*xi - (4 + 2*S)                    # eq3-8 at eta = 0
check("(R1) p1 at xi=2 is 1", p1_FI(2) - 1)
T1 = T(kI, 1, p1_FI(2) - (y/h)*2)
check("(R1) T = 4(gamma_I + y/h)", T1 - 4*(gI + y/h))
T1b = T(kI, 1, p1_FI(2) - nu1*2)
check("(R1) second case T = 4(gamma_I + nu_1)", T1b - 4*(gI + nu1))
for gv in [sp.Rational(-3), sp.Rational(-1, 2), 0, sp.Rational(1, 3), 2]:
    n1v = 1 + sp.Max(0, -gv)
    assert gv + n1v >= 1
print("PASS (R1) gamma_I + nu_1 >= 1 for nu_1 = 1 + max(0, -gamma_I) (sampled)")
T2 = T(kI, -1, -(4 + 2*S))
check("(R2) T = 6 - 4 gamma_I + 4 Re S_0", T2 - (6 - 4*gI + 4*S))
T3 = T(kK, -2, p1_FK(-2))
check("(R3) p1 = 4 + p_in - 2 Re S_0", p1_FK(-2) - (4 + pin - 2*S))
check("(R3) T = 4(b + alpha_+) + 2 - 2(p_in - 2 Re S_0)", T3 - (4*(b + ap) + 2 - 2*(pin - 2*S)))
T4 = T(kK, 2, -(4 + 2*S))
check("(R4) T = -4(b + alpha_+) - 2 + 4 Re S_0", T4 - (-4*(b + ap) - 2 + 4*S))
# positivity conditions reduce to eq:ii-f-1-17 and eq:ii-f-3-1
check("(R3) T>0 <=> b + a_+ > (-1 + theta_in)/2 when p_in - 2ReS = theta_in",
      sp.solve(sp.Eq(T3.subs(pin, thin + 2*S), 0), b)[0] - (-(ap) + (-1 + thin)/2))
check("(R4) T=0 at b + a_+ = -1/2 + Re S", sp.solve(sp.Eq(T4, 0), b)[0] - (-ap - sp.Rational(1, 2) + S))
check("(R2) T=0 at gamma_I = 3/2 + Re S", sp.solve(sp.Eq(T2, 0), gI)[0] - (sp.Rational(3, 2) + S))
# the [Hin26c] 3+1 comparison of (R3): -4b + 4gcf - 2 + 2(3 + theta_in) with gcf = -(a_+ + 3/2), the sign-reversed total
gcf3 = -(ap + sp.Rational(3, 2))
tot3 = -4*b + 4*gcf3 - 2 + 2*(3 + thin)
check("3+1 total of (R3) is minus (4(b+a)+2-2 theta_in)", tot3 + (4*(b + ap) + 2 - 2*thin))
# the gamma relations: gamma_I = alpha_I + 2 -> first condition alpha_I < -1/2 + Sbar
aI = sp.symbols('alpha_I')
check("gamma_I < 3/2 + Sbar <=> alpha_I < -1/2 + Sbar", (aI + 2 - sp.Rational(3, 2)) - (aI + sp.Rational(1, 2)))
print("ALL PASS" if ok else "SOME FAIL")
