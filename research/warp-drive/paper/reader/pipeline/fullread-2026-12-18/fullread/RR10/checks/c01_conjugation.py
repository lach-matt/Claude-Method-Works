"""RR10 check 1: Lemma ii-d-1-1 (conjugated operator), exact algebra with sympy.
(b) matrix part: for any invertible A and G := A^{-*} A^{-1}, M^{*h} := G^{-1} M^* G is the h-adjoint of M for
    h(v, v') = <A^{-1} v, A^{-1} v'>, and Im(A^{-1} M A) = A^{-1} (Im_h M) A exactly.
(b) symbol part, 1-D model: L' = D^2 (D = -i d/dx), w(x) > 0 real: sigma_1(Im(w^{-1} L' w)) = -H_l log w, l = xi^2.
(c) sigma_1(Im(f P)) = f sigma_1(Im P) + 1/2 H_G f for P = D^2 + a(x) D (a complex), f real.
Run: python3 c01_conjugation.py   (exits 1 on failure)
"""
import random, sys
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---- matrix part, exact Gaussian rationals
random.seed(1)
def rmat(n):
    return sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(-5, 5), random.randint(1, 4))
                     + sp.I * sp.Rational(random.randint(-5, 5), random.randint(1, 4)))
for n in (2, 3):
    A = rmat(n) + 3 * sp.eye(n)
    assert A.det() != 0
    Ai = A.inv()
    G = Ai.H * Ai                      # Gram matrix of h(v,v') = <A^{-1}v, A^{-1}v'>
    M = rmat(n)
    Mh = G.inv() * M.H * G             # claimed h-adjoint
    v = sp.Matrix([sp.Rational(random.randint(-3, 3)) + sp.I * random.randint(-3, 3) for _ in range(n)])
    vp = sp.Matrix([sp.Rational(random.randint(-3, 3)) + sp.I * random.randint(-3, 3) for _ in range(n)])
    h = lambda a, b: (b.H * G * a)[0]  # h(a,b) = <A^{-1}a, A^{-1}b>, linear in a
    check(f"n={n}: h(Mv,v') = h(v, M^(*h) v')", sp.expand(h(M * v, vp) - h(v, Mh * vp)) == 0)
    ImhM = (M - Mh) / (2 * sp.I)
    lhs = (Ai * M * A - (Ai * M * A).H) / (2 * sp.I)
    check(f"n={n}: Im(A^-1 M A) = A^-1 Im_h(M) A", (lhs - Ai * ImhM * A).expand() == sp.zeros(n))
    check(f"n={n}: A^-1 M^(*h) A = (A^-1 M A)^*", (Ai * Mh * A - (Ai * M * A).H).expand() == sp.zeros(n))

# ---- 1-D operator models. A differential operator is a dict {k: coeff(x)} meaning sum coeff * D^k, D = -i d/dx.
x, xi = sp.symbols('x xi', real=True)
f = sp.Function('f')(x)
def apply(op, u):
    out = 0
    for k, c in op.items():
        t = u
        for _ in range(k):
            t = -sp.I * sp.diff(t, x)
        out += c * t
    return sp.expand(out)
def normal_form(expr_fun, order=3):
    """Recover the coefficients {k: c_k} of an operator from its action on f (left-normal form, sum c_k D^k)."""
    e = sp.expand(expr_fun(f))
    op = {}
    for k in range(order, -1, -1):
        dk = sp.diff(f, x, k)
        ck = sp.simplify(e.coeff(dk))
        op[k] = sp.simplify(ck / (-sp.I) ** k)
        e = sp.expand(e - ck * dk)
    assert sp.simplify(e) == 0
    return op
def adjoint(op):
    # (c D^k)^* = D^k conj(c): act on u as D^k(conj(c) u)
    def act(u):
        out = 0
        for k, c in op.items():
            t = sp.conjugate(c) * u
            for _ in range(k):
                t = -sp.I * sp.diff(t, x)
            out += t
        return sp.expand(out)
    return normal_form(act)
def symbol1(op):  # principal-and-subprincipal coefficient: the D^1 coefficient gives the first-order symbol c_1 xi
    return op.get(1, 0) * xi

cs = sp.symbols('c0:4', real=True)
g = sum(c * x**k for k, c in enumerate(cs))  # g = log w, w = e^g > 0; a real cubic: g, g', g'' independent at each x
w = sp.exp(g)
Lp = {2: sp.Integer(1)}
conj = normal_form(lambda u: apply(Lp, w * u) / w)
conjA = adjoint(conj)
# Im = (M - M^*)/(2i); compare first-order (D^1) coefficients only (principal part cancels, order 0 ignored)
imcoef = sp.simplify((conj[1] - conjA[1]) / (2 * sp.I))
Hl_logw = 2 * xi * sp.diff(g, x)   # H_l = 2 xi d/dx for l = xi^2
check("(b) sigma_1(Im(w^-1 D^2 w)) = -H_l log w", sp.simplify(imcoef * xi + Hl_logw) == 0)

ar = sp.symbols('ar0:3', real=True); ai = sp.symbols('ai0:3', real=True)
a = sum((ar[k] + sp.I * ai[k]) * x**k for k in range(3))   # complex first-order coefficient
fs = sp.symbols('f0:3', real=True)
F = sum(c * x**k for k, c in enumerate(fs))
P = {2: sp.Integer(1), 1: a}
PA = adjoint(P)
ImP1 = sp.simplify((P[1] - PA[1]) / (2 * sp.I))
fP = {2: F, 1: F * a}
fPA = adjoint(fP)
ImfP1 = sp.simplify((fP[1] - fPA[1]) / (2 * sp.I))
HG_f = 2 * xi * sp.diff(F, x)
check("(c) sigma_1(Im(fP)) = f sigma_1(Im P) + 1/2 H_G f",
      sp.simplify(ImfP1 * xi - (F * ImP1 * xi + HG_f / 2)) == 0)
# (c) second identity: 1/2 H_G (W^-1) = -1/2 W^-1 H_G log W, and H_l' log W = W^-1 H_G log W on functions of x
Wf = sp.Function('W', positive=True)(x)
check("(c) 1/2 H_G W^-1 = -1/2 W^-1 H_G log W",
      sp.simplify(sp.Rational(1, 2) * 2 * xi * sp.diff(1 / Wf, x) + sp.Rational(1, 2) / Wf * 2 * xi * sp.diff(sp.log(Wf), x)) == 0)
# H_{l'} with l' = W^-1 xi^2: dl'/dxi * d/dx - dl'/dx * d/dxi; on a function of x only the first term acts
lp = xi ** 2 / Wf
Hlp = lambda u: sp.diff(lp, xi) * sp.diff(u, x) - sp.diff(lp, x) * sp.diff(u, xi)
check("(c) H_l' log W' = W'^-1 H_G log W'", sp.simplify(Hlp(sp.log(Wf)) - (1 / Wf) * 2 * xi * sp.diff(sp.log(Wf), x)) == 0)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
