"""RR10 check 3: Lemma ii-d-3-4 (the subprincipal symbol at Scri^+) and the coordinates of [[sec:ii-d1-3]].
Exact, sympy. Formal adjoints are computed for the density of the lemma by L^* g = mu^-1 sum (-d)^a (c_a mu g).
Run: python3 c03_scri.py   (exits 1 on failure)
"""
import sys, itertools
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

rp, xI, ts, r = sp.symbols('rho_p x_I t_s r', positive=True)
# t_* = 1/rho_+, r = 1/(rho_+ x_I^2)
T = 1 / rp; R = 1 / (rp * xI ** 2)
J = sp.Matrix([[sp.diff(T, rp), sp.diff(T, xI)], [sp.diff(R, rp), sp.diff(R, xI)]]).det()
check("|dt_* ^ dr| = 2 rho^-3 x^-3 |drho ^ dx|", sp.simplify(sp.Abs(J) - 2 * rp ** -3 * xI ** -3) == 0)
for n, dens in ((4, 2 * rp ** -5 * xI ** -8), (3, 2 * rp ** -4 * xI ** -6)):
    mu_log = R ** (n - 1) * sp.Abs(J) * rp * xI      # density relative to |drho/rho dx/x|
    check(f"{n}+1: r^{n-1}|dt_* dr| = {dens} |drho/rho dx/x|", sp.simplify(mu_log - dens) == 0)
# x_I = (t_*/r)^(1/2), rho_+ = 1/t_*: V_1 = 2 t_* d_t* (fixed r), V_2 = -2 r d_r (fixed t_*)
F = sp.Function('F')
fx = F(1 / ts, sp.sqrt(ts / r))                       # a function of (rho_+, x_I) written in (t_*, r)
a, b = sp.symbols('a b', positive=True)
sub = {ts: 1 / a, r: 1 / (a * b ** 2)}
lhs1 = (2 * ts * sp.diff(fx, ts)).subs(sub)
lhs2 = (-2 * r * sp.diff(fx, r)).subs(sub)
g = F(a, b)
rhs1 = b * sp.diff(g, b) - 2 * a * sp.diff(g, a)
rhs2 = b * sp.diff(g, b)
check("V_1 = x d_x - 2 rho d_rho = 2 t_* d_t*", sp.simplify(sp.simplify(lhs1) - rhs1) == 0)
check("V_2 = x d_x = -2 r d_r", sp.simplify(sp.simplify(lhs2) - rhs2) == 0)

# ---- operators in (rho, x) as dicts {(i, j): coeff} for coeff * d_rho^i d_x^j; coordinate density mu
rho, x = sp.symbols('rho x', positive=True)
u = sp.Function('u')(rho, x)
def as_op(fun, order=2):
    e = sp.expand(fun(u))
    op = {}
    for i in range(order, -1, -1):
        for j in range(order - i, -1, -1):
            d = sp.diff(u, rho, i, x, j) if (i or j) else u
            c = sp.simplify(e.coeff(d))
            if c != 0:
                op[(i, j)] = c
                e = sp.expand(e - c * d)
    assert sp.simplify(e) == 0, e
    return op
def apply(op, v):
    return sp.expand(sum(c * (sp.diff(v, rho, i, x, j) if (i or j) else v) for (i, j), c in op.items()))
def adjoint(op, mu):
    def act(v):
        tot = 0
        for (i, j), c in op.items():
            w_ = c * mu * v
            if i or j:
                w_ = sp.diff(w_, rho, i, x, j)
            tot += (-1) ** (i + j) * w_
        return sp.expand(sp.simplify(tot / mu))
    return as_op(act)
def same(op1, op2):
    keys = set(op1) | set(op2)
    return all(sp.simplify(op1.get(k, 0) - op2.get(k, 0)) == 0 for k in keys)

Xx = lambda v: x * sp.diff(v, x)
Xr = lambda v: rho * sp.diff(v, rho)
X1 = lambda v: Xx(v) - 2 * Xr(v)
X2 = Xx
W = x ** 2 * rho ** 2
mu4 = 2 * rho ** -6 * x ** -9          # 2 rho^-5 x^-8 |drho/rho dx/x| as a coordinate density
mu3 = 2 * rho ** -5 * x ** -7
check("(x d_x)^* = -x d_x + 8", same(adjoint(as_op(Xx, 1), mu4), as_op(lambda v: -Xx(v) + 8 * v, 1)))
check("(rho d_rho)^* = -rho d_rho + 5", same(adjoint(as_op(Xr, 1), mu4), as_op(lambda v: -Xr(v) + 5 * v, 1)))
check("X_1^* = -X_1 - 2", same(adjoint(as_op(X1, 1), mu4), as_op(lambda v: -X1(v) - 2 * v, 1)))
check("(X_2 - 3)^* = -(X_2 - 5)", same(adjoint(as_op(lambda v: X2(v) - 3 * v, 1), mu4), as_op(lambda v: -(X2(v) - 5 * v), 1)))
check("X_2 W = W (X_2 + 2)", sp.simplify(X2(W * u) - W * (X2(u) + 2 * u)) == 0)
check("X_1 W = W (X_1 - 2)", sp.simplify(X1(W * u) - W * (X1(u) - 2 * u)) == 0)
Ps = as_op(lambda v: sp.Rational(1, 2) * W * (-(X2(X1(v)) - 3 * X1(v))))
check("4+1: P_s = 1/2 W (-(X_2 - 3) X_1) is symmetric for 2 rho^-5 x^-8 |drho/rho dx/x|", same(adjoint(Ps, mu4), Ps))
check("4+1 control: the same operator with 2 in place of 3 is not symmetric",
      not same(adjoint(as_op(lambda v: sp.Rational(1, 2) * W * (-(X2(X1(v)) - 2 * X1(v)))), mu4),
               as_op(lambda v: sp.Rational(1, 2) * W * (-(X2(X1(v)) - 2 * X1(v))))))
Ps3 = as_op(lambda v: sp.Rational(1, 2) * W * (X2(X1(v)) - 2 * X1(v)))   # 1/2 x^2 rho^2 (x d_x - 2)(x d_x - 2 rho d_rho)
check("3+1: 1/2 x^2 rho^2 (x d_x - 2)(x d_x - 2 rho d_rho) is symmetric for 2 rho^-4 x^-6 |drho/rho dx/x|",
      same(adjoint(Ps3, mu3), Ps3))
# x^2-weighted angular part: (W x^2 Delta)^* = Delta x^2 W since Delta acts on omega only and is symmetric: trivial.

# ---- (ii): sigma_1(Im_h(W p_1 X_1)) = W Re_h(p_1)(xi - 2 sigma) with matrices, h of Gram matrix G
Gm = sp.Matrix([[2, 1 + sp.I], [1 - sp.I, 3]])        # positive definite Hermitian
p1 = sp.Matrix([[1 + 2 * sp.I, 3], [-1, sp.I]])
xi, sg = sp.symbols('xi sigma', real=True)
sym = lambda c: sp.I * (xi - 2 * sg) * c                 # sigma(X_1) = i(xi - 2 sigma); X_1^* has symbol -i(xi - 2 sigma)
Wv = sp.symbols('Wv', positive=True)
s_op = Wv * sym(p1)                                      # principal (first-order) symbol of W p_1 X_1
s_adj = Gm.inv() * (Wv * (-sp.I) * (xi - 2 * sg) * p1.H) * Gm   # of (W p_1 X_1)^(*h) = G^-1 X_1^* p_1^* W G
Imh = (s_op - s_adj) / (2 * sp.I)
Reh = (p1 + Gm.inv() * p1.H * Gm) / 2
check("(ii) sigma_1(Im_h(W p_1 X_1)) = W Re_h(p_1)(xi - 2 sigma)", sp.simplify(Imh - Wv * Reh * (xi - 2 * sg)) == sp.zeros(2))
# (i): Im_h P_s = -G^-1 [P_s, G] / (2i), with sigma([P_s, G]) = -i H_p G  =>  sigma_1 = 1/2 G^-1 H_p G
HpG = sp.Matrix(2, 2, lambda i, j: sp.Symbol(f'h{i}{j}'))
check("(i) sigma_1(Im_h P_s) = 1/2 G^-1 H_p G", sp.simplify(-(Gm.inv() * (-sp.I) * HpG) / (2 * sp.I) - Gm.inv() * HpG / 2) == sp.zeros(2))
# multiply by rho W^-1 = (sigma W)^-1: rho (xi - 2 sigma) = xi_hat - 2
check("rho (xi_eb - 2 sigma_eb) = xi_hat - 2 with rho = 1/sigma", sp.simplify((xi - 2 * sg) / sg - (xi / sg - 2)) == 0)
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
