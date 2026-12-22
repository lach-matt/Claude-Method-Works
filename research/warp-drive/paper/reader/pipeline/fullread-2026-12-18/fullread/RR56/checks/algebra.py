#!/usr/bin/env python3
"""RR56: exact symbolic checks (sympy) of identities used in lines 2001-3649 of 87-ten-l5.md,
and the two small examples behind findings n1 and n2.   Run:  python3 algebra.py
"""
import random
import sympy as sp

x, A, B, phi, f, lam, u, v = sp.symbols('x A B phi f lambda u v', real=True)
FAIL = []


def check(name, expr):
    ok = sp.simplify(expr) == 0
    print(('ok  ' if ok else 'BAD ') + name)
    if not ok:
        FAIL.append(name)


# --- lem:tl5-xt-rx -------------------------------------------------------------------------
H = (1 + x)**2 * A**2 - (1 - x**2) * A * B + (1 - x)**2 * B**2          # eq:cone-w
p = (x**2 - 1) / (1 + x**2)
q = 2 * x / (1 + x**2)
check("w = (4/9)(A^2+B^2+AB p+(A^2-B^2) q)", sp.Rational(4, 9) * H / (1 + x**2)
      - sp.Rational(4, 9) * (A**2 + B**2 + A * B * p + (A**2 - B**2) * q))
check("p' = 4x/(1+x^2)^2", sp.diff(p, x) - 4 * x / (1 + x**2)**2)
check("q' = 2(1-x^2)/(1+x^2)^2", sp.diff(q, x) - 2 * (1 - x**2) / (1 + x**2)**2)
check("p'^2+q'^2 = 4/(1+x^2)^2", sp.diff(p, x)**2 + sp.diff(q, x)**2 - 4 / (1 + x**2)**2)
check("(A^2+B^2)^2 - A^2B^2 - (A^2-B^2)^2 = 3A^2B^2 >= 0",
      (A**2 + B**2)**2 - A**2 * B**2 - (A**2 - B**2)**2 - 3 * A**2 * B**2)

# --- lem:tl5-xt-k1 -------------------------------------------------------------------------
h = sp.sqrt(2 / (1 + x**2))
hp = sp.diff(h, x)
check("h' = -sqrt2 x (1+x^2)^(-3/2)", hp + sp.sqrt(2) * x * (1 + x**2)**sp.Rational(-3, 2))
crit = sp.solve(sp.diff(x * (1 + x**2)**sp.Rational(-3, 2), x), x)
mx = max(abs(sp.sqrt(2) * c * (1 + c**2)**sp.Rational(-3, 2)) for c in crit)
check("max_[-1,1] |h'| = (2/3)^(3/2)", mx - sp.Rational(2, 3)**sp.Rational(3, 2))
check("h ((1+x)^2+(1-x)^2)^(1/2) = 2", h * sp.sqrt((1 + x)**2 + (1 - x)**2) - 2)
check("|h'| ((1+x)^2+(1-x)^2)^(1/2) = 2|x|/(1+x^2) (x>0)",
      (-hp * sp.sqrt((1 + x)**2 + (1 - x)**2) - 2 * x / (1 + x**2)).subs(x, sp.Rational(3, 7)))
m, n, mx_, nx_ = sp.symbols('m n m_x n_x', real=True)
P = (2 * (1 + x) * m - (1 - x) * n) / 3
Q = (2 * (1 - x) * n - (1 + x) * m) / 3
check("2P+Q = (1+x)m", 2 * P + Q - (1 + x) * m)
check("P+2Q = (1-x)n", P + 2 * Q - (1 - x) * n)
mf, nf = sp.Function('m')(x), sp.Function('n')(x)
Pf = (2 * (1 + x) * mf - (1 - x) * nf) / 3
check("P_x = (2m+n+2(1+x)m_x-(1-x)n_x)/3",
      sp.diff(Pf, x) - (2 * mf + nf + 2 * (1 + x) * sp.diff(mf, x) - (1 - x) * sp.diff(nf, x)) / 3)
check("P(x=1) = (4/3) m", P.subs(x, 1) - sp.Rational(4, 3) * m)
check("P+Q = ((1+x)m+(1-x)n)/3", P + Q - ((1 + x) * m + (1 - x) * n) / 3)

# --- prop:tl5-xt-seed, rem:tl5-beyond: env ---------------------------------------------------
env = sp.sin(sp.pi * (v - sp.Rational(1, 2)) / 3)**4
d4_left = sp.diff(env, v, 4).subs(v, sp.Rational(1, 2))
check("env'''' jump at v=1/2 is 4!(pi/3)^4 = 8pi^4/27", d4_left - 8 * sp.pi**4 / 27)
check("env', env'', env''' vanish at v=1/2",
      sum(sp.Abs(sp.diff(env, v, k).subs(v, sp.Rational(1, 2))) for k in (1, 2, 3)))
check("env(9/4) = sin^4(7pi/12) = (7+4sqrt3)/16",
      sp.nsimplify(sp.expand_trig(env.subs(v, sp.Rational(9, 4)))) - (7 + 4 * sp.sqrt(3)) / 16)
check("env(2) = 1", env.subs(v, 2) - 1)

# --- lem:tl5-continuation: the quadratic ------------------------------------------------------
a_, b_, y = sp.symbols('A B y', positive=True)
qq = b_ * y**2 - y + a_
check("q(2A) = A(4AB-1)", qq.subs(y, 2 * a_) - a_ * (4 * a_ * b_ - 1))
check("q(1/(2B)) = (4AB-1)/(4B)", qq.subs(y, 1 / (2 * b_)) - (4 * a_ * b_ - 1) / (4 * b_))

# --- lem:tl5-dn-family (d): the covector -------------------------------------------------------
pp, qv, aa, bb = sp.symbols('p q a b', real=True)
om = sp.Matrix([pp * bb - qv * aa, -bb, aa])
check("(pb-qa,-b,a) kills X'=(1,p,q)", (om.T * sp.Matrix([1, pp, qv]))[0])
check("(pb-qa,-b,a) kills J=(0,a,b)", (om.T * sp.Matrix([0, aa, bb]))[0])
check("(pb-qa,-b,a) = -b (a_t, 1, a_z), a_t=-p+qa/b, a_z=-a/b",
      sp.simplify(om + bb * sp.Matrix([-pp + qv * aa / bb, 1, -aa / bb])).norm())

# --- rem:tl5-constants: Chebyshev product ------------------------------------------------------
t = sp.symbols('t')
ok = all(sp.expand(sp.chebyshevt(j, t) * sp.chebyshevt(k, t)
                   - (sp.chebyshevt(j + k, t) + sp.chebyshevt(abs(j - k), t)) / 2) == 0
         for j in range(7) for k in range(7))
print(('ok  ' if ok else 'BAD ') + "T_j T_k = (T_(j+k) + T_|j-k|)/2, j,k < 7")

# --- lem:tl5-wg-domains (b): the two constants ---------------------------------------------------
kap = sp.symbols('kappa', positive=True)
check("-k + k(1+1/16)/2 = -15k/32", -kap + kap * (1 + sp.Rational(1, 16)) / 2 + sp.Rational(15, 32) * kap)
print(('ok  ' if -1 + sp.Rational(1, 4) * sp.Rational(17, 16) < 0 else 'BAD ') + "-(1) + (1/4)(17/16) < 0")

# --- n1: lem:tl5-wg-cauchy (i): sign of dt(Z) for Z := -G^-1(dt)/G^-1(dt,dt) -------------------
Gs = sp.Matrix(5, 5, lambda i, j: sp.Symbol(f'g{min(i, j)}{max(i, j)}'))
Ginv = sp.Symbol('Ginv')  # only the contraction matters: dt(G^-1(dt)) = G^-1(dt, dt) by definition
random.seed(1)
G = sp.diag(-2, 1, 1, 1, 1) + sp.Matrix(5, 5, lambda i, j: sp.Rational(random.randint(-2, 2), 10) if i <= j else 0)
G = (G + G.T) / 2
Gi = G.inv()
dt = sp.Matrix([1, 0, 0, 0, 0])            # t the first coordinate; dt timelike for this G
gtt = (dt.T * Gi * dt)[0]
Z = -(Gi * dt) / gtt
print(f"n1: example G^-1(dt,dt) = {gtt} < 0;  dt(Z) for Z := -G^-1(dt)/G^-1(dt,dt) is {Z[0]}"
      f";  without the minus sign it is {(Gi * dt / gtt)[0]}; G(Z,Z) = {sp.nsimplify((Z.T * G * Z)[0])}")

# --- n2: lem:tl5-wg-nullfn: hypotheses do not make d_v future directed ----------------------------
# G = du dv + dv du + dy^2 on (u, v, y); time orientation: T = d_u - d_v future directed (G(T,T) = -2).
G3 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
T = sp.Matrix([1, -1, 0])
dv_vec = sp.Matrix([0, 1, 0])
print(f"n2: G(T,T) = {(T.T * G3 * T)[0]}, G(d_v,d_v) = {(dv_vec.T * G3 * dv_vec)[0]}, "
      f"G(d_v, T) = {(dv_vec.T * G3 * T)[0]} > 0, so d_v is past directed")
# N1 = {u = -10}: tangent span(d_v, d_y); kernel of G there is d_v.
print("n2: G on span(d_v,d_y) =", (sp.Matrix([[0, 1, 0], [0, 0, 1]]) * G3 * sp.Matrix([[0, 0], [1, 0], [0, 1]])).tolist())
bad = 0
for _ in range(20000):
    V = sp.Matrix([random.uniform(-3, 3) for _ in range(3)])
    VV = (V.T * G3 * V)[0]
    if VV <= 0 and (V.T * G3 * T)[0] < 0:   # future directed causal
        if V[0] < -1e-12:                    # du(V) = V^u
            bad += 1
print(f"n2: du(V) >= 0 for every sampled future directed causal V: {bad == 0}")

print()
print("FAILURES:", FAIL if FAIL else "none")
