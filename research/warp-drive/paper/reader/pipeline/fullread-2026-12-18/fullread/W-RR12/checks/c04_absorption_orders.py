"""W-RR12 check 04: the absorption step and the order bookkeeping of the repaired proof of prop:ii-f-2-5
(sympy exact; orders as exact vectors (s; a, c, l; b) with b symbolic).

(A) Absorption of the term l r_z, r_z vanishing on o_sf, by case (B), pointwise at the symbol level (rho = rho_sf,
    L = log(1/rho), s = |zeta|, |r| <= C s, sigma(A) >= c s^2; the absorbing symbol is l sigma(A)/rho per unit of
    l w_(2o) phi^2, the term 2 l r L):  sup_s (C s L - (c/2) s^2/rho) = C^2 rho L^2/(2c), and rho L^2 -> 0.
    Negative control: r(o_sf) = r0 != 0 leaves r0 L, unbounded as rho -> 0.
    Matrix Cauchy-Schwarz: 2|x.M y| <= x.M x + y.M y for M >= 0; negative control: fails for M indefinite.
(B) The bounded terms: rho log(1/rho) <= 1/e on (0, 1] (the terms 2 C_f rho_sf L and, as h <= 2 rho_sf, 2 l r_z L with
    |l| <= C h).
(C) Orders: w_(m-e) w_k^2 = w_(2o); the pairing for T; the classes of T, T_r, F_B and R_D, sf parts over a compact
    subset of the interior at finite frequencies; R_D lies below 2o - e/2 exactly when eps <= 1/4.
"""
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


# (A)
C, c, rho, L, s, r0 = sp.symbols('C c rho L s r0', positive=True)
expr = C*s*L - c/2*s**2/rho
smax = sp.solve(sp.diff(expr, s), s)
check("(A) one critical point s = C L rho / c", smax == [C*L*rho/c])
check("(A) sup_s (C s L - (c/2) s^2/rho) = C^2 rho L^2/(2c)", sp.simplify(expr.subs(s, smax[0]) - C**2*rho*L**2/(2*c)) == 0)
check("(A) it is a maximum (second derivative -c/rho < 0)", sp.simplify(sp.diff(expr, s, 2) + c/rho) == 0)
check("(A) rho log(1/rho)^2 -> 0 as rho -> 0+", sp.limit(rho*sp.log(1/rho)**2, rho, 0, '+') == 0)
check("(A) negative control: at s = 0 a term r0 L with r0 != 0 is unbounded (r0 log(1/rho) -> oo)",
      sp.limit(r0*sp.log(1/rho), rho, 0, '+') == sp.oo)
x1, x2, y1, y2 = sp.symbols('x1 x2 y1 y2', real=True)
m11, m22 = sp.symbols('m11 m22', positive=True)
m12 = sp.Symbol('m12', real=True)
M = sp.Matrix([[m11, m12], [m12, m22]])
X = sp.Matrix([x1, x2])
Y = sp.Matrix([y1, y2])
lhs = (X.T*M*X + Y.T*M*Y)[0] - 2*(X.T*M*Y)[0]
check("(A) x.Mx + y.My - 2 x.My = (x - y).M(x - y) (>= 0 for M >= 0)",
      sp.simplify(lhs - ((X - Y).T*M*(X - Y))[0]) == 0)
Mn = sp.diag(1, -1)
Xn, Yn = sp.Matrix([0, 1]), sp.Matrix([0, -1])
val = (Xn.T*Mn*Xn + Yn.T*Mn*Yn)[0] - 2*abs((Xn.T*Mn*Yn)[0])
check("(A) negative control: for M = diag(1, -1) the inequality fails (x.Mx + y.My - 2|x.My| = -4)", val == -4)

# (B)
fr = rho*sp.log(1/rho)
crit = sp.solve(sp.diff(fr, rho), rho)
check("(B) max of rho log(1/rho) on (0, 1] is 1/e at rho = 1/e",
      crit == [sp.exp(-1)] and sp.simplify(fr.subs(rho, crit[0]) - sp.exp(-1)) == 0
      and sp.limit(fr, rho, 0, '+') == 0)

# (C) order vectors (s; a, c, l; b)
bb, eps = sp.symbols('b epsilon', real=True)
V = lambda *v: sp.Matrix(v)
o = V(sp.Symbol('s_o'), sp.Symbol('a'), sp.Symbol('c_w'), sp.Symbol('l'), bb)
e = V(1, 0, 0, 0, 1)
e1 = V(1, 0, 0, 0, 0)
m = V(2, -2, 2, 0, 0)
k = o - (m - e)/2
check("(C) sf part of k is b + 1/2", sp.simplify(k[4] - (bb + sp.Rational(1, 2))) == 0)
check("(C) (m - e) + 2k = 2o, i.e. w_(m-e) w_k^2 = w_(2o)", sp.simplify((m - e) + 2*k - 2*o) == sp.zeros(5, 1))
q_ord = 2*o - m + eps*e
check("(C) Op(q)* maps H^(o-(1-eps)e) to H^(-o+m-e)",
      sp.simplify((o - (1 - eps)*e) - q_ord - (-o + m - e)) == sp.zeros(5, 1))
check("(C) H^(-o+m-e) is dual to H^(o-m+e), the space of ||G P u|| in eq:ii-f-2-5",
      sp.simplify((-o + m - e) + (o - m + e)) == sp.zeros(5, 1))
check("(C) o - (1 - eps)e <= o - e/2 exactly when eps <= 1/2",
      sp.solve(sp.Le((o - (1 - eps)*e)[4], (o - e/2)[4]), eps) == (eps <= sp.Rational(1, 2)))
check("(C) T = Re(Op(q) lam P) lies in Psi^(2o + eps e), the class of C = 2k + m - e + eps e",
      sp.simplify(q_ord + m - (2*k + m - e + eps*e)) == sp.zeros(5, 1))
F_B = 2*k + m
check("(C) the absorbing term F_B = 2 l A-check A A-check lies in Psi^(2o + e) (sf part 2b + 1)",
      sp.simplify(F_B - (2*o + e)) == sp.zeros(5, 1))
# at finite frequencies over a compact subset of the interior only the sf part matters; there m has sf part 0
D_sf = -1 + eps                       # d_j = w_(m-e) c_j log(1/rho): w_(m-e) ~ rho_sf
RD_sf = 2*k[4] + 2*D_sf               # A-check* D* M D A-check, M of order 0 there
check("(C) sf part of R_D = 2b - 1 + 2 eps", sp.simplify(RD_sf - (2*bb - 1 + 2*eps)) == 0)
check("(C) R_D below 2o - e/2 (a remainder of prop:ii-f-2-3) exactly when eps <= 1/4",
      sp.solve(sp.Le(RD_sf, 2*bb - sp.Rational(1, 2)), eps) == (eps <= sp.Rational(1, 4)))
Tr_sf = (2*o)[4] + eps                # 2 l w_(2o) phi^2 r L
check("(C) T_r has sf part 2b + eps: the order of C, one below F_B", sp.simplify(F_B[4] - Tr_sf - (1 - eps)) == 0)
check("(C) sf part of m - e is -1, so w_(m-e) ~ rho_sf there", (m - e)[4] == -1)
check("(C) negative control: with eps = 1/2 the remainder R_D (2b) is not below 2o - e/2",
      not ((2*bb - 1 + 2*sp.Rational(1, 2)) <= 2*bb - sp.Rational(1, 2)))
print("ALL PASS" if ok else "SOME FAIL")
