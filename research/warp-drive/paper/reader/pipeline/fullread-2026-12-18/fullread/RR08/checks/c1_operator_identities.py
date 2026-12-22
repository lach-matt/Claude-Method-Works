#!/usr/bin/env python3
"""RR08 check 1: the operator identities of Ch 14 (file 23-s04-compactified.md), redone exactly.

Noncommutative algebra in sympy, exact Gaussian-integer matrices for the pairing identities, and
concrete differential operators on R^2 for the commutator expansions. Every assertion is exact.

  (1) eq:ii-a1-4-1        C = i(L*X - XL) = i[L_R, X] + L_I X + X L_I  (any X), and
                          <Cw, w> = 2 Im <A L w, A w> for X = A*A; fails for X = A^2 (as the text says).
  (2) prop:ii-a1-5-3      <(L_I A*A + A*A L_I)w, w> = 2Re<A L_I w, A w> = 2Re<L_I A w, A w> + 2Re<A*[A, L_I]w, w>.
  (3) lem:ii-a1-4-1       A[L, Phi] = Op(a)(Phi0(I - Phi))L - Op(a)(Phi0 L(I - Phi))  with A = Op(a)Phi0.
  (4) prop:ii-a1-2-4 (e)  B1 T B2 = sum_{j<J} (B1(I-Y)T_j B2 + B1 T_j Y B2) + B1 T_J B2,  T_j = ad_Y^j T.
  (5) eq:ii-a-9-4, 9-5    [X1...XN, P] expansions, N = 1..5.
  (6) prop:ii-a-9-1       [aP, V] = a[P, V] - (Va)P  for a function a, vector field V, operator P.
  (7) prop:ii-a-9-8       ad_{V_S}(l A) = sum_{S' in S} (V_{S'} l)(ad_{V_{S minus S'}} A),  |S| = 1, 2, 3.
  (8) prop:ii-a-9-9       L V^alpha u = V^alpha L u - sum_{S nonempty} (ad_{V_S} L) V^{alpha minus S} u  (eq 9-4 form).
"""
import itertools
import random
import sympy as sp

random.seed(20261218)
ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


# ---------------------------------------------------------------- (1) eq:ii-a1-4-1, noncommutative
LR, LI, A, As, X = sp.symbols("L_R L_I A A_s X", commutative=False)
L = LR + sp.I * LI
Lst = LR - sp.I * LI          # L* with L_R, L_I formally self-adjoint
lhs = sp.I * (Lst * X - X * L)
rhs = sp.I * (LR * X - X * LR) + LI * X + X * LI
check("(1a) i(L*X - XL) = i[L_R,X] + L_I X + X L_I for any X", sp.expand(lhs - rhs) == 0)


def rmat(n, m=None, herm=False):
    m = n if m is None else m
    M = sp.Matrix(n, m, lambda i, j: random.randint(-5, 5) + sp.I * random.randint(-5, 5))
    if herm:
        M = (M + M.H) / 2
    return M


def ip(u, v):  # <u, v> = v^H u
    return sp.expand((v.H * u)[0, 0])


for trial in range(5):
    n = 4
    Lm, Am, w = rmat(n), rmat(n), rmat(n, 1)
    C = sp.I * (Lm.H * Am.H * Am - Am.H * Am * Lm)
    z = ip(Am * Lm * w, Am * w)
    check(f"(1b) <Cw,w> = 2 Im<ALw,Aw>, trial {trial}", sp.simplify(ip(C * w, w) - 2 * sp.im(z)) == 0)
# with A^2 in place of A*A the pairing identity is false (the text's remark)
Lm, Am, w = rmat(4), rmat(4), rmat(4, 1)
C2 = sp.I * (Lm.H * Am * Am - Am * Am * Lm)
z = ip(Am * Lm * w, Am * w)
check("(1c) with A^2 in place of A*A the identity fails on a sample", sp.simplify(ip(C2 * w, w) - 2 * sp.im(z)) != 0)

# ---------------------------------------------------------------- (2) the L_I terms of prop:ii-a1-5-3
for trial in range(5):
    n = 4
    LIm, Am, w = rmat(n, herm=True), rmat(n), rmat(n, 1)
    t0 = ip((LIm * Am.H * Am + Am.H * Am * LIm) * w, w)
    t1 = 2 * sp.re(ip(Am * LIm * w, Am * w))
    t2 = 2 * sp.re(ip(LIm * Am * w, Am * w)) + 2 * sp.re(ip(Am.H * (Am * LIm - LIm * Am) * w, w))
    check(f"(2) L_I identity chain, trial {trial}", sp.simplify(t0 - t1) == 0 and sp.simplify(t1 - t2) == 0)

# ---------------------------------------------------------------- (3) Step 0 of lem:ii-a1-4-1
Opa, Phi0, Phi, Lop = sp.symbols("Opa Phi0 Phi Lop", commutative=False)
I_ = sp.Integer(1)
lhs = Opa * Phi0 * (Lop * Phi - Phi * Lop)
rhs = Opa * (Phi0 * (I_ - Phi)) * Lop - Opa * (Phi0 * Lop * (I_ - Phi))
check("(3) A[L,Phi] = Op(a)(Phi0(I-Phi))L - Op(a)(Phi0 L(I-Phi))", sp.expand(lhs - rhs) == 0)
# the same with T_t inserted (Step 1)
Tt = sp.Symbol("T_t", commutative=False)
lhs = Opa * Phi0 * Tt * (Lop * Phi - Phi * Lop)
rhs = Opa * (Phi0 * Tt * (I_ - Phi)) * Lop - Opa * (Phi0 * Tt * Lop * (I_ - Phi))
check("(3b) with T_t: Op(a)Phi0 T_t[L,Phi] = Op(a)(Phi0 T_t(I-Phi))L - Op(a)(Phi0 T_t L(I-Phi))",
      sp.expand(lhs - rhs) == 0)

# ---------------------------------------------------------------- (4) prop:ii-a1-2-4 (e)
B1, B2, Y, T = sp.symbols("B1 B2 Y T", commutative=False)


def ad(Yo, Z):
    return sp.expand(Yo * Z - Z * Yo)


for J in range(1, 5):
    Tj = [T]
    for _ in range(J):
        Tj.append(ad(Y, Tj[-1]))
    rhs = sum(B1 * (I_ - Y) * Tj[j] * B2 + B1 * Tj[j] * Y * B2 for j in range(J)) + B1 * Tj[J] * B2
    check(f"(4) disjoint-microsupport splitting, J = {J}", sp.expand(B1 * T * B2 - rhs) == 0)

# ---------------------------------------------------------------- (5) eq:ii-a-9-4 and eq:ii-a-9-5
P = sp.Symbol("P", commutative=False)
for N in range(1, 6):
    Xs = sp.symbols(f"X1:{N + 1}", commutative=False)
    prod = sp.Mul(*Xs)
    comm = sp.expand(prod * P - P * prod)
    s94 = 0
    s95 = 0
    for q in range(1, N + 1):
        for S in itertools.combinations(range(N), q):
            rest = sp.Mul(*[Xs[j] for j in range(N) if j not in S])
            inner = P
            for i in reversed(S):          # ad_{X_{i1}} ... ad_{X_{iq}} P : X_{iq} innermost
                inner = ad(Xs[i], inner)
            s94 += inner * rest
            inner2 = P
            for i in S:                    # ad_{X_{iq}} ... ad_{X_{i1}} P : X_{i1} innermost
                inner2 = ad(Xs[i], inner2)
            s95 += (-1) ** (q - 1) * rest * inner2
    check(f"(5) eq:ii-a-9-4 at N = {N}", sp.expand(comm - s94) == 0)
    check(f"(5) eq:ii-a-9-5 at N = {N}", sp.expand(comm - s95) == 0)

# ---------------------------------------------------------------- (6)-(8) concrete operators on R^2
x, y = sp.symbols("x y")
f = sp.Function("f")(x, y)
lfun = sp.Function("l")(x, y)
afun = sp.Function("a")(x, y)

# vector fields (derivations) with polynomial coefficients, not commuting with each other
Vs = [lambda g: sp.diff(g, x),
      lambda g: x * sp.diff(g, y),
      lambda g: (1 + x ** 2) * sp.diff(g, x) + y * sp.diff(g, y)]


def Aop(g):  # a fixed second-order operator with variable coefficients
    return sp.diff(g, x, 2) + x * y * sp.diff(g, x, y) + (1 + y ** 2) * sp.diff(g, y) + x * g


def compose(*ops):
    def h(g):
        for o in reversed(ops):
            g = o(g)
        return g
    return h


def adop(V, Op_):
    return lambda g: V(Op_(g)) - Op_(V(g))


# (6) [aP, V] = a[P, V] - (Va)P
for V in Vs:
    lhs = afun * Aop(V(f)) - V(afun * Aop(f))
    rhs = afun * (Aop(V(f)) - V(Aop(f))) - V(afun) * Aop(f)
    check("(6) [aP,V] = a[P,V] - (Va)P", sp.expand(lhs - rhs) == 0)

# (7) iterated commutator with a coefficient: ad_{V_S}(l A) = sum_{S'} (V_{S'} l)(ad_{V_{S\S'}} A)
lA = lambda g: lfun * Aop(g)
for r in range(1, 4):
    for S in itertools.permutations(range(3), r):
        op = lA
        for i in reversed(S):
            op = adop(Vs[i], op)
        lhs = sp.expand(op(f))
        rhs = 0
        for mask in itertools.product([0, 1], repeat=r):
            Sp = [S[k] for k in range(r) if mask[k]]
            Sc = [S[k] for k in range(r) if not mask[k]]
            coef = lfun
            for i in reversed(Sp):
                coef = Vs[i](coef)
            op2 = Aop
            for i in reversed(Sc):
                op2 = adop(Vs[i], op2)
            rhs += coef * op2(f)
        check(f"(7) ad_V_S(lA) expansion, S = {S}", sp.expand(lhs - sp.expand(rhs)) == 0)

# (8) the form used in prop:ii-a-9-8 and prop:ii-a-9-9 (eq 9-11): L V^J u = V^J L u - sum (ad_{V_S}L) V^{J\S} u
for J in [(0, 1), (2, 0, 1), (1, 2, 2)]:
    VJ = compose(*[Vs[i] for i in J])
    lhs = sp.expand(lA(VJ(f)))
    rhs = sp.expand(VJ(lA(f)))
    for q in range(1, len(J) + 1):
        for Sidx in itertools.combinations(range(len(J)), q):
            op = lA
            for k in reversed(Sidx):
                op = adop(Vs[J[k]], op)
            rest = [Vs[J[k]] for k in range(len(J)) if k not in Sidx]
            rhs -= sp.expand(op(compose(*rest)(f)) if rest else op(f))
    check(f"(8) eq:ii-a-9-11 for the word {J}", sp.expand(lhs - rhs) == 0)

print("ALL PASS" if ok else "SOME FAILED")
