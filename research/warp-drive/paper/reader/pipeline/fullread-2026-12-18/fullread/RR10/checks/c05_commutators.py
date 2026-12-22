#!/usr/bin/env python3
"""RR10 check 05: algebra of the commuted systems (b-regularity half of the unit).

Exact (sympy) checks of:
 (1) (F2): [X_1...X_q, P] = sum over nonempty position sets S of (ad_{X_S} P) X^{[q]-S},
     ad_{X_S} = [X_{s_1},[X_{s_2},...[X_{s_m},P]]] with s_1 < ... < s_m (outermost = smallest
     position, as used in the proof of the commuted-system lemma), q = 1..4, noncommutative.
 (2) The remark after the commuted-system lemma: at the horizon, with only Q_11 surviving and
     sigma(-Q_11) = i a (a real), the Hermitian part of the coupling of eq ii-d1-2-2 on the two
     components (1,2,...,2), (2,1,2,...,2) is a * [[1,1/2],[1/2,0]], det -a^2/4; with the
     primed coupling (commuting letters) it is diag(j_alpha) * a.  k = 2, 3, 4.
 (3) Sum_{a<b} (y_a d_b - y_b d_a)^2 = |y|^2 Lap - (y.d)^2 - 2 y.d in R^4 (generic polynomial),
     and the R^n version with (n-2).
 (4) (rho X)^2 = rho^2 X^2 - rho^2 X when X rho = -rho (X = t d_t, rho = 1/t).
 (5) The 2L commutator bookkeeping near I+: [2 p1 V1, X] = -2 (X p1) V1 and
     [2 x^2 Delta, X] = -2 (X x^2) Delta for X = V1, V2 (V1 x^2 = V2 x^2 = 2 x^2).
Run: python3 c05_commutators.py   (prints ALL PASS)
"""
import itertools
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---- (1) (F2) ---------------------------------------------------------------
def comm(A, B):
    return sp.expand(A * B - B * A)

for q in range(1, 5):
    Xs = sp.symbols('X1:%d' % (q + 1), commutative=False)
    P = sp.Symbol('P', commutative=False)
    prod = sp.Integer(1)
    for X in Xs:
        prod = prod * X
    lhs = comm(prod, P)
    rhs = 0
    for m in range(1, q + 1):
        for S in itertools.combinations(range(q), m):
            ad = P
            for s in reversed(S):          # innermost = largest position
                ad = comm(Xs[s], ad)
            rest = sp.Integer(1)
            for i in range(q):
                if i not in S:
                    rest = rest * Xs[i]
            rhs += ad * rest
    check("(F2) q=%d" % q, sp.expand(lhs - rhs) == 0)

# sign used in the commuted-system lemma: L X^a u = X^a f - [X^a, L] u
X1, X2, L, u = sp.symbols('X1 X2 L u', commutative=False)
check("L X^a = X^a L - [X^a, L]", sp.expand(L * X1 * X2 - (X1 * X2 * L - comm(X1 * X2, L))) == 0)

# ---- (2) horizon coupling ----------------------------------------------------
a = sp.Symbol('a', real=True)
for k in (2, 3, 4):
    words = list(itertools.product((1, 2), repeat=k))   # letters 1 = d_r, 2 = t d_t (J omitted)
    idx = {w: n for n, w in enumerate(words)}
    N = len(words)
    M = sp.zeros(N, N)       # unprimed eq ii-d1-2-2: (L^k w)_al -= sum_i Q_{al_i 1} w_{1.(al\i)}
    Mp = sp.zeros(N, N)      # primed: letters commute, al[i->1]
    for al in words:
        for i in range(k):
            if al[i] == 1:   # only Q_11 survives at the horizon radial set
                rest = al[:i] + al[i + 1:]
                M[idx[al], idx[(1,) + rest]] += 1
                Mp[idx[al], idx[al[:i] + (1,) + al[i + 1:]]] += 1
    # operator L^k - L (x) Id = (-Q_11) (x) M, sigma(-Q_11) = i a ; sigma(Im T) = (T - T^*)/(2i)
    T = sp.I * a * M
    H = sp.simplify((T - T.H) / (2 * sp.I))
    Tp = sp.I * a * Mp
    Hp = sp.simplify((Tp - Tp.H) / (2 * sp.I))
    c1 = (1,) + (2,) * (k - 1)
    c2 = (2, 1) + (2,) * (k - 2)
    blk = sp.Matrix([[H[idx[c1], idx[c1]], H[idx[c1], idx[c2]]],
                     [H[idx[c2], idx[c1]], H[idx[c2], idx[c2]]]])
    check("horizon k=%d 2x2 block = a[[1,1/2],[1/2,0]]" % k,
          sp.simplify(blk - a * sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), 0]])) == sp.zeros(2, 2))
    check("horizon k=%d block det = -a^2/4" % k, sp.simplify(blk.det() + a**2 / 4) == 0)
    diag = sp.diag(*[a * sum(1 for x in w if x == 1) for w in words])
    check("horizon k=%d primed coupling = diag(j_alpha) a" % k, sp.simplify(Hp - diag) == sp.zeros(N, N))

# ---- (3) rotation fields and the Laplacian --------------------------------
def rot_identity(n):
    y = sp.symbols('y1:%d' % (n + 1), real=True)
    # generic polynomial of degree 3 with symbolic coefficients
    mons = [sp.Mul(*c) for d in range(0, 4) for c in itertools.combinations_with_replacement(y, d)]
    cs = sp.symbols('c0:%d' % len(mons))
    f = sum(c * m for c, m in zip(cs, mons))
    def Om(a_, b_, g):
        return y[a_] * sp.diff(g, y[b_]) - y[b_] * sp.diff(g, y[a_])
    lhs = sum(Om(i, j, Om(i, j, f)) for i in range(n) for j in range(i + 1, n))
    E = lambda g: sum(y[i] * sp.diff(g, y[i]) for i in range(n))
    lap = sum(sp.diff(f, y[i], 2) for i in range(n))
    r2 = sum(yi**2 for yi in y)
    rhs = r2 * lap - E(E(f)) - (n - 2) * E(f)
    return sp.expand(lhs - rhs) == 0

check("sum Omega_ab^2 = |y|^2 Lap - (y.d)^2 - 2 y.d in R^4", rot_identity(4))
check("same identity with (n-2) in R^3", rot_identity(3))

# ---- (4) (rho X)^2 ------------------------------------------------------------
t = sp.Symbol('t', positive=True)
g = sp.Function('g')
X = lambda h: t * sp.diff(h, t)
rho = 1 / t
check("X rho = -rho", sp.simplify(X(rho) + rho) == 0)
lhs = rho * X(rho * X(g(t)))
rhs = rho**2 * X(X(g(t))) - rho**2 * X(g(t))
check("(rho X)^2 = rho^2 X^2 - rho^2 X", sp.simplify(lhs - rhs) == 0)
check("rho t d_t = d_t", sp.simplify(rho * X(g(t)) - sp.diff(g(t), t)) == 0)

# ---- (5) bookkeeping of [2L, X] near I+ ---------------------------------------
x, r_ = sp.symbols('x rho_p', positive=True)
w1 = sp.Symbol('w1')
F = sp.Function('F')(x, r_)
p1 = sp.Function('p1')(r_)        # independent of x_I
V1 = lambda h: x * sp.diff(h, x) - 2 * r_ * sp.diff(h, r_)
V2 = lambda h: x * sp.diff(h, x)
for nm, V in (("V1", V1), ("V2", V2)):
    # [2 p1 V1, V] F = 2 p1 V1 V F - V(2 p1 V1 F) ; should be -2 (V p1) V1 F
    c = 2 * p1 * V1(V(F)) - V(2 * p1 * V1(F))
    check("[2 p1 V1, %s] = -2 (%s p1) V1" % (nm, nm), sp.simplify(c + 2 * V(p1) * V1(F)) == 0)
    # multiplication by x^2 against V: [x^2, V] = -(V x^2) and V x^2 = 2 x^2
    c2 = x**2 * V(F) - V(x**2 * F)
    check("[x^2, %s] = -(%s x^2), %s x^2 = 2x^2" % (nm, nm, nm),
          sp.simplify(c2 + V(x**2) * F) == 0 and sp.simplify(V(x**2) - 2 * x**2) == 0)
check("V2 p1 = 0 (p1 independent of x_I)", sp.simplify(V2(p1)) == 0)
check("[V1, V2] = 0", sp.simplify(V1(V2(F)) - V2(V1(F))) == 0)

print("ALL PASS" if ok else "SOME FAILED")
raise SystemExit(0 if ok else 1)
