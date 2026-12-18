"""RR23 check: prop:np-10-64 items (1)-(8) of 36-s17-null-infinity.md.
Run: python3 np1064.py   (sympy; a few minutes)
"""
import sympy as sp
import random

x0, x1 = sp.symbols('x0 x1', real=True)
n = sp.symbols('n', positive=True)
half = sp.Rational(1, 2)

# ---------------- (1) r^k box r^-k on functions of (x0, x1), and the tortoise coordinate
v = sp.Function('v')(x0, x1)
r = (x0 - x1) / 2
k = (n - 1) / 2
dens = r**(n - 1)                       # |eta|^(1/2) up to a factor constant in (x0, x1)
box = lambda u: -(1 / dens) * (sp.diff(dens * (-2) * sp.diff(u, x1), x0) + sp.diff(dens * (-2) * sp.diff(u, x0), x1))
lhs = r**k * box(r**(-k) * v)
rhs = 4 * sp.diff(v, x0, x1) + (n - 1) * (n - 3) / 4 / r**2 * v
assert sp.simplify(sp.expand(lhs - rhs)) == 0
print("(1) r^k box r^-k = 4 d0 d1 + (n-1)(n-3)/4 r^-2 : OK (symbolic n)")
m, rr = sp.symbols('m r', positive=True)
rstar = rr + sp.sqrt(m) / 2 * sp.log((rr - sp.sqrt(m)) / (rr + sp.sqrt(m)))
assert sp.simplify(sp.diff(rstar, rr) - 1 / (1 - m / rr**2)) == 0
ser = sp.series(rstar - rr, rr, sp.oo, 9).removeO()
want = -sum(m**(j + 1) * rr**(-(2 * j + 1)) / (2 * j + 1) for j in range(4))
assert sp.simplify(sp.expand(ser - want)) == 0
print("(1) dr*/dr = 1/f and eq:s17-rstar through r^-7 : OK")

# ---------------- (2) the b-density
p0, pI = sp.symbols('rho0 rhoI', positive=True)
R = 1 / (p0 * pI); T = R - 1 / p0
J = sp.Matrix([[sp.diff(T, p0), sp.diff(T, pI)], [sp.diff(R, p0), sp.diff(R, pI)]]).det()
assert sp.simplify(J + p0**-3 * pI**-2) == 0
for nn in (3, 4):
    # |d eta| = r^(n-1)|dt dr dgs| ; |dt dr| = |J| |drho0 drhoI| = |J| rho0 rhoI |(drho0/rho0)(drhoI/rhoI)|
    fac = R**(nn - 1) * (-J) * p0 * pI
    assert sp.simplify(fac * p0**(nn + 1) * pI**nn - 1) == 0
    assert sp.simplify(pI * (p0 * pI)**(-(2 + sp.Rational(nn - 1, 2))) * p0**(nn + 1) * pI**nn
                       - (p0 * pI)**sp.Rational(nn - 1, 2)) == 0
print("(2) rho0^(n+1) rhoI^n |d eta| = b-density, symmetry weight rho^k : OK")

# ---------------- (3) the commutator of L0 with W = w^2 V
s0, sI = sp.symbols('s0 sI', real=True)
a0, aI, c, lam, q = sp.symbols('alpha0 alphaI c lambda q', real=True)
u = sp.Function('u')(s0, sI)
D0 = lambda F: sp.diff(F, s0); DI = lambda F: sp.diff(F, sI)
L0 = lambda F: -2 * DI(D0(F) - DI(F)) + sp.exp(sI) * (lam + q) * F    # angular operator -> eigenvalue
w2 = sp.exp(-2 * a0 * s0 - 2 * aI * sI)
Vf = lambda F: D0(F) - (1 + c) * DI(F)
Wf = lambda F: w2 * Vf(F)
divW = sp.simplify(Vf(w2))                                              # constant-coefficient V
assert sp.simplify(divW / w2 - (-2 * a0 + 2 * (1 + c) * aI)) == 0
Cu = sp.expand((L0(Wf(u)) - Wf(L0(u)) - divW * L0(u)) / w2)
coef = lambda d: sp.simplify(Cu.coeff(d))
c00 = coef(sp.Derivative(u, (s0, 2))); c01 = coef(sp.Derivative(u, s0, sI)); c11 = coef(sp.Derivative(u, (sI, 2)))
assert sp.simplify(c00 - 4 * aI) == 0 and sp.simplify(c01 + 8 * aI) == 0
assert sp.simplify(c11 - (4 * aI - 4 * c * (a0 - aI))) == 0
xi0, xiI = sp.symbols('xi0 xiI', real=True)
symb = -(c00 * xi0**2 + c01 * xi0 * xiI + c11 * xiI**2)
assert sp.simplify(symb - (-4 * aI * (xi0 - xiI)**2 + 4 * c * (a0 - aI) * xiI**2)) == 0
# the zeroth-order (in D) part and the angular coefficient
u0 = sp.Symbol('U0')
Cconst = sp.simplify(Cu.subs({sp.Derivative(u, (s0, 2)): 0, sp.Derivative(u, s0, sI): 0,
                              sp.Derivative(u, (sI, 2)): 0, sp.Derivative(u, s0): 0,
                              sp.Derivative(u, sI): 0}).subs(u, u0) / u0)
ang = 1 + 2 * (a0 - aI) + c * (1 - 2 * aI)
assert sp.simplify(Cconst - ang * sp.exp(sI) * (lam + q)) == 0
print("(3) second-order part, eq:s17-energy-form and the angular coefficient : OK")
# side check: L0 is the model at I+ of L = 2 rhoI rho^-(2+k) P' rho^k with P' = (1/2) box (principal part)
for nn in (3, 4):
    kk = sp.Rational(nn - 1, 2); qn = sp.Rational((nn - 1) * (nn - 3), 4)
    # Minkowski: rho0 = -1/x1, rhoI = -x1/r, r = (x0-x1)/2; express via s0 = log rho0, sI = log rhoI
    X1 = -sp.exp(-s0); Rr = -X1 * sp.exp(-sI); X0 = X1 + 2 * Rr
    Jm = sp.Matrix([[sp.diff(X0, s0), sp.diff(X0, sI)], [sp.diff(X1, s0), sp.diff(X1, sI)]])
    Ji = sp.simplify(Jm.inv())    # rows: d s0/d(x0,x1), d sI/d(x0,x1)
    d0 = lambda F: Ji[0, 0] * sp.diff(F, s0) + Ji[1, 0] * sp.diff(F, sI)
    d1 = lambda F: Ji[0, 1] * sp.diff(F, s0) + Ji[1, 1] * sp.diff(F, sI)
    boxk = lambda F: 4 * d0(d1(F)) + (lam + qn) / Rr**2 * F       # r^k box r^-k by (1)
    Lm = sp.expand(sp.simplify(sp.exp(sI) * Rr**2 * boxk(u)))       # 2 rhoI r^(2+k) (1/2) r^-k box r^-k ...
    model = sp.expand(-2 * DI(D0(u) - DI(u)) + sp.exp(sI) * (lam + qn) * u)
    print(f"    n={nn}: L - L0 =", sp.simplify(Lm - model))
print("    (the difference carries the factor rhoI = e^sI)")

# ---------------- (4) the matrix of eq:s17-hin23a-a, its blocks, eigenvalues and eq:s17-duality
C_, U_ = sp.symbols('C U')
def hin_matrix(nn, gc, gu):
    N = nn + 1
    g = sp.zeros(N); g[0, 1] = g[1, 0] = -half
    for a in range(2, N): g[a, a] = 1
    gi = g.inv()
    tr = lambda h: sum(gi[i, j] * h[i, j] for i in range(N) for j in range(N))
    sym = lambda a, b: sp.Matrix(N, N, lambda i, j: half * (a[i] * b[j] + a[j] * b[i]))
    pair = lambda a, b: sum(gi[i, j] * a[i] * b[j] for i in range(N) for j in range(N))
    dx1 = [0, 1] + [0] * (N - 2)
    cc = [half, half] + [0] * (N - 2)                    # c = dt
    eta_inv = lambda a: [sum(gi[i, j] * a[j] for j in range(N)) for i in range(N)]
    G = lambda h: h - half * g * tr(h)
    iota = lambda X, h: [sum(X[i] * h[i, j] for i in range(N)) for j in range(N)]
    def A(Um):
        GU = G(Um)
        w = [-x for x in iota(eta_inv(dx1), GU)]          # delta_1 GU = -iota_{eta^-1 dx1} GU
        beta = [gu * (2 * b - cj * tr(GU)) for b, cj in zip(iota(eta_inv(cc), GU), cc)]
        return gc * (2 * sym(cc, w) - g * pair(cc, w)) + sym(dx1, beta)
    return N, g, gi, A, G
def slots(S, N, nn):
    trp = sum(S[a, a] for a in range(2, N))
    return [S[0, 0], S[0, 1], S[0, 2], S[1, 1], S[1, 2], trp / (nn - 1), S[2, 2] - trp / (nn - 1)]
def basis(kk, N):
    h = sp.zeros(N)
    if kk == 0: h[0, 0] = 1
    if kk == 1: h[0, 1] = h[1, 0] = 1
    if kk == 2: h[0, 2] = h[2, 0] = 1
    if kk == 3: h[1, 1] = 1
    if kk == 4: h[1, 2] = h[2, 1] = 1
    if kk == 5:
        for a in range(2, N): h[a, a] = 1
    if kk == 6: h[2, 2] = 1; h[3, 3] = -1
    return h
printed = {
    3: sp.Matrix([[2*C_, 0, 0, 0, 0, 0, 0], [-U_, -U_, 0, 0, 0, 0, 0], [0, 0, C_, 0, 0, 0, 0],
                  [0, -2*U_, 0, -2*U_, 0, C_, 0], [0, 0, C_-U_, 0, -U_, 0, 0], [2*C_, 0, 0, 0, 0, C_, 0],
                  [0]*7]),
    4: sp.Matrix([[2*C_, 0, 0, 0, 0, 0, 0], [-U_, -3*U_/2, 0, 0, 0, 3*U_/8, 0], [0, 0, C_, 0, 0, 0, 0],
                  [0, -3*U_, 0, -2*U_, 0, 3*C_/2+3*U_/4, 0], [0, 0, C_-U_, 0, -U_, 0, 0],
                  [2*C_, 0, 0, 0, 0, 3*C_/2, 0], [0]*7])}
for nn in (3, 4):
    N, g, gi, A, G = hin_matrix(nn, C_, U_)
    M = sp.zeros(7)
    for kk in range(7):
        out = slots(A(basis(kk, N)), N, nn)
        for i in range(7): M[i, kk] = sp.simplify(out[i])
    assert sp.simplify(M - printed[nn]) == sp.zeros(7), (nn, M)
    order = [0, 1, 2, 4, 5]          # pi_CU = (00, 01, 0a, 1a, tr)
    sub = M.extract(order, order)
    print(f"(4) n={nn}: matrix as printed; eigenvalues on pi_CU:", sub.eigenvals(), " tf:", M[6, 6], " 11:", M[3, 3])
    # duality on the full fibre of symmetric tensors, inner product <U,V> = g^ik g^jl U_ij V_kl
    idx = [(i, j) for i in range(N) for j in range(i, N)]
    def vec(S): return sp.Matrix([S[i, j] for (i, j) in idx])
    def mat(x):
        S = sp.zeros(N)
        for val, (i, j) in zip(x, idx): S[i, j] = S[j, i] = val
        return S
    E = [mat([1 if t == s else 0 for t in range(len(idx))]) for s in range(len(idx))]
    ip = lambda P, Q: sum(gi[i, kq] * gi[j, l] * P[i, j] * Q[kq, l] for i in range(N) for j in range(N)
                          for kq in range(N) for l in range(N))
    Gram = sp.Matrix(len(idx), len(idx), lambda a, b: ip(E[a], E[b]))
    Amat = sp.Matrix.hstack(*[vec(A(e)) for e in E])
    Gm = sp.Matrix.hstack(*[vec(G(e)) for e in E])
    Astar = Gram.inv() * Amat.T * Gram
    _, _, _, Asw, _ = hin_matrix(nn, U_, C_)
    Aswm = sp.Matrix.hstack(*[vec(Asw(e)) for e in E])
    assert sp.simplify(Gm.inv() * Astar * Gm + Aswm) == sp.zeros(len(idx))
    Ginv_claim = sp.Matrix.hstack(*[vec(e - sp.Rational(1, nn - 1) * g * sum(gi[i, j] * e[i, j]
                                    for i in range(N) for j in range(N))) for e in E])
    assert sp.simplify(Gm.inv() - Ginv_claim) == sp.zeros(len(idx))
    print(f"    n={nn}: G^-1 A^* G = -A(swapped) and G^-1 = I - eta tr/(n-1) : OK; G^-1 == G:",
          sp.simplify(Gm.inv() - Gm) == sp.zeros(len(idx)))

# ---------------- (5) the part of R_11 quadratic in chi'
def ricci11(coords, gmat):
    N = len(coords)
    gi = sp.simplify(gmat.inv())
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(gmat[d, b], coords[cidx]) + sp.diff(gmat[d, cidx], coords[b])
            - sp.diff(gmat[b, cidx], coords[d])) for d in range(N)) / 2) for cidx in range(N)] for b in range(N)]
           for a in range(N)]
    i = j = 1
    R = sum(sp.diff(Gam[a][i][j], coords[a]) for a in range(N)) - sum(sp.diff(Gam[a][i][a], coords[j]) for a in range(N))
    R += sum(Gam[a][a][b] * Gam[b][i][j] for a in range(N) for b in range(N))
    R -= sum(Gam[a][j][b] * Gam[b][i][a] for a in range(N) for b in range(N))
    return R
eps = sp.Symbol('epsilon')
chi = sp.Function('chi')(x1)
for nn in (3, 4):
    kk = sp.Rational(nn - 1, 2)
    th = sp.symbols(f'th1:{nn}', real=True)
    coords = [x0, x1] + list(th)
    gs = [1]; prod = 1
    for a in range(1, nn - 1):
        prod = prod * sp.sin(th[a - 1])**2; gs.append(prod)
    Tt = [1, -gs[1]] + [0] * (nn - 3)
    gm = sp.zeros(nn + 1); gm[0, 1] = gm[1, 0] = -half
    for a in range(nn - 1):
        gm[2 + a, 2 + a] = r**2 * (gs[a] + eps * r**(-kk) * chi * Tt[a])
    R11 = ricci11(coords, gm)
    R2 = sp.diff(R11, eps, 2).subs(eps, 0) / 2
    c0, c1, c2 = sp.symbols('c0 c1 c2')
    R2 = sp.expand(sp.simplify(R2.subs(sp.Derivative(chi, (x1, 2)), c2).subs(sp.Derivative(chi, x1), c1).subs(chi, c0)))
    quad = sp.simplify(sp.Poly(R2, c0, c1, c2).coeff_monomial(c1**2))
    print(f"(5) n={nn}: coefficient of chi'^2 in R_11 =", sp.simplify(quad * r**(2 * kk)), "* r^(-2k)")

# ---------------- (7) the bilinear parts in the frozen model
def P_model(N, kappa):
    g = sp.zeros(N); g[0, 1] = g[1, 0] = -half
    for a in range(2, N): g[a, a] = 1
    g = g + kappa
    gi = g.inv()
    X = [x0, x1] + list(sp.symbols(f'y2:{N}'))
    Gl = lambda d, i, j: half * (sp.diff(g[d, j], X[i]) + sp.diff(g[d, i], X[j]) - sp.diff(g[i, j], X[d]))
    Gam = [[[sum(gi[a, d] * Gl(d, i, j) for d in range(N)) for j in range(N)] for i in range(N)] for a in range(N)]
    Ric = sp.zeros(N)
    for i in range(N):
        for j in range(N):
            Ric[i, j] = (sum(sp.diff(Gam[a][i][j], X[a]) for a in range(N)) - sum(sp.diff(Gam[a][i][a], X[j]) for a in range(N))
                         + sum(Gam[a][a][b] * Gam[b][i][j] for a in range(N) for b in range(N))
                         - sum(Gam[a][j][b] * Gam[b][i][a] for a in range(N) for b in range(N)))
    Ups = [sum(g[mm, qq] * gi[a, b] * Gam[qq][a][b] for qq in range(N) for a in range(N) for b in range(N)) for mm in range(N)]
    dU = sp.Matrix(N, N, lambda i, j: half * (sp.diff(Ups[j], X[i]) + sp.diff(Ups[i], X[j])))
    return Ric - dU
s = sp.Symbol('s')
f = sp.Function('f')(x1); z = sp.Function('zeta')(x1)
bil = lambda E: sp.simplify(sp.diff(E, eps, s).subs({eps: 0, s: 0}))
for N in (4, 5):
    K = sp.zeros(N); K[0, 0] = s * f; K[2, 2] = eps * chi; K[3, 3] = -eps * chi
    P = P_model(N, K)
    a = bil(P[2, 2]); b = bil(P[3, 3])
    assert sp.simplify(a - 2 * (sp.diff(f, x1) * sp.diff(chi, x1) + f * sp.diff(chi, x1, 2))) == 0 and sp.simplify(a + b) == 0
    K = sp.zeros(N); K[2, 2] = eps * chi + s * f; K[3, 3] = -eps * chi - s * f
    P = P_model(N, K)
    assert sp.simplify(bil(P[1, 1]) + sp.diff(chi, x1) * sp.diff(f, x1)) == 0
    K = sp.zeros(N); K[0, 0] = s * f; K[1, 1] = eps * z
    P = P_model(N, K)
    assert sp.simplify(bil(P[1, 1]) - 2 * f * sp.diff(z, x1, 2)) == 0
    print(f"(7) model with {N - 2} angular directions: bilinear parts 2(f'chi'+f chi'')T, -chi'f', 2 f zeta'' : OK")

# ---------------- (8) the Tangherlini tortoise b-coordinates
X0, X1, rs = sp.symbols('X0 X1 r', real=True)
mm = sp.Symbol('m', positive=True)
F = 1 - mm / rs**2
gi = sp.Matrix([[0, -2 / F], [-2 / F, 0]])   # inverse metric in (x0, x1)
# r as a function of (x0, x1): dr = (F/2)(dx0 - dx1)
drdx = sp.Matrix([F / 2, -F / 2])
rhoI_grad = sp.Matrix([X1 / rs**2 * drdx[0], -1 / rs + X1 / rs**2 * drdx[1]])   # d(-x1/r)
val = sp.simplify((rs * rhoI_grad).T * gi * (rs * rhoI_grad))[0]
assert sp.simplify(val - (2 * X1 / rs) * (1 + X1 * F / (2 * rs))) == 0
random.seed(1)
worst = -1e9
for _ in range(20000):
    mv = 10 ** random.uniform(-6, 3)
    xb = min(3 ** 0.5 / 2, 1 / (2 * mv ** 0.25))
    xI = random.uniform(1e-9, xb * (1 - 1e-12)); p0v = random.uniform(1e-9, 2 * (1 - 1e-12))
    rv = 1 / (p0v * xI**2); Fv = 1 - mv / rv**2; x1v = -xI**2 * rv
    assert rv > 2 * mv ** 0.5 and Fv > 0.75
    worst = max(worst, (2 * x1v / rv) * (1 + x1v * Fv / (2 * rv)))
print("(8) eq:s17-hin23a-38 OK; sampled sup of the form on the region:", worst, "(< 0)")
