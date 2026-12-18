"""RR21 check: the zero energy pairings at infinity (sec iii-f4-2, lem iii-f4-3-1,
prop np-10-34-iv, lem iii-f4-4-1 (2)), exactly with sympy.

Minkowski space R^(1+4), coordinates (t, x1..x4), metric diag(-1,1,1,1,1).
D Ric(W)_mn = 1/2 (d^r d_m W_nr + d^r d_n W_mr - box W_mn - d_m d_n tr W).

Checks:
 1. eq s15-p0p1 for a generic stationary w (P_0 w = DRic(w), P_1 w = DRic(t w) - t DRic(w)).
 2. the divergence forms (a), (b), (c) of <P_j w, Gk>.
 3. the sphere moments on S^3_R, by explicit integration in hyperspherical angles.
 4. the representatives: P_0 u = 0 (mass, angular momenta, centre of mass pair) and
    P_1 h + P_0 hb = 0 for the boost pair; the Kerr-Schild / static difference is delta*(-2 r^-1 dt).
 5. the flux values 3 pi^2 mdot, 2 pi^2 m <Adot,A'>_F, (3 pi^2/2) m q.c, and the zeros.
 6. prop np-10-34-iv (a)-(d) and the bracket identity used in lem iii-f4-4-1 (2).
Run: python3 flux_pairings.py   (prints PASS lines; any failure raises AssertionError)
"""
import itertools
import random
import sympy as sp

t = sp.Symbol('t', real=True)
X = sp.symbols('x1:5', real=True)
C = (t,) + X
eta = sp.diag(-1, 1, 1, 1, 1)
r = sp.sqrt(sum(xi**2 for xi in X))


def d(f, mu):
    return sp.diff(f, C[mu])


def tr(W):
    return sum(eta[m, m] * W[m, m] for m in range(5))


def dric(W):
    trW = tr(W)
    R = sp.zeros(5, 5)
    for m in range(5):
        for n in range(m, 5):
            s = 0
            for rr in range(5):
                s += eta[rr, rr] * (d(d(W[n, rr], rr), m) + d(d(W[m, rr], rr), n) - d(d(W[m, n], rr), rr))
            s -= d(d(trW, m), n)
            R[m, n] = R[n, m] = sp.Rational(1, 2) * s
    return R


def simp(e):
    return sp.simplify(sp.together(e))


def is_zero_matrix(M):
    return all(simp(M[i, j]) == 0 for i in range(M.rows) for j in range(M.cols))


def lap(f):
    return sum(sp.diff(f, xi, 2) for xi in X)


def pair(T, K):
    """<T, K> = T_mn K^mn with indices raised by eta."""
    return sum(eta[m, m] * eta[n, n] * T[m, n] * K[m, n] for m in range(5) for n in range(5))


# ---------------------------------------------------------------- 1. eq s15-p0p1
w = sp.zeros(5, 5)
for m in range(5):
    for n in range(m, 5):
        w[m, n] = w[n, m] = sp.Function('w%d%d' % (m, n))(*X)
P0 = dric(w)
P1 = (dric(t * w) - t * P0).applyfunc(sp.expand)
I4 = range(1, 5)
trw = tr(w)
wkk = sum(w[k, k] for k in I4)
assert simp(P0[0, 0] - (-sp.Rational(1, 2) * lap(w[0, 0]))) == 0
for i in I4:
    rhs = sp.Rational(1, 2) * (sum(sp.diff(w[0, j], X[i - 1], X[j - 1]) for j in I4) - lap(w[0, i]))
    assert simp(P0[0, i] - rhs) == 0
rhs = sum(sp.diff(w[i, j], X[i - 1], X[j - 1]) for i in I4 for j in I4) - lap(trw)
assert simp(tr(P0) - rhs) == 0
assert simp(P1[0, 0] - sum(sp.diff(w[0, j], X[j - 1]) for j in I4)) == 0
for i in I4:
    rhs = sp.Rational(1, 2) * (sum(sp.diff(w[i, j], X[j - 1]) for j in I4) - sp.diff(wkk, X[i - 1]))
    assert simp(P1[0, i] - rhs) == 0
assert simp(tr(P1) - (-2 * sum(sp.diff(w[0, j], X[j - 1]) for j in I4))) == 0
print('PASS eq s15-p0p1: the six formulas for P_0 w, P_1 w (generic stationary w)')

# ---------------------------------------------------------------- 2. (a), (b), (c)
def sym(a, b):
    """a (x)_s b = 1/2 (a (x) b + b (x) a) for covectors given as 5-lists."""
    M = sp.zeros(5, 5)
    for m in range(5):
        for n in range(5):
            M[m, n] = sp.Rational(1, 2) * (a[m] * b[n] + b[m] * a[n])
    return M


def G(K):
    return K - sp.Rational(1, 2) * eta * tr(K)


dt = [1, 0, 0, 0, 0]
# (a)
k_a = sym(dt, [-1, 0, 0, 0, 0])
assert tr(k_a) == 1
lhs = pair(P0, G(k_a))
rhs = sp.Rational(1, 2) * sum(sp.diff(sp.diff(wkk, X[i - 1]) - sum(sp.diff(w[i, j], X[j - 1]) for j in I4), X[i - 1])
                              for i in I4)
assert simp(lhs - rhs) == 0
assert simp(pair(P1, G(k_a))) == 0
# (b)
q = sp.symbols('q1:5', real=True)
k_b = sym(dt, [0] + list(q))
assert tr(k_b) == 0
lhs = pair(P0, k_b)
rhs = -sp.Rational(1, 2) * sum(q[i - 1] * sp.diff(sp.diff(w[0, j], X[i - 1]) - sp.diff(w[0, i], X[j - 1]), X[j - 1])
                               for i in I4 for j in I4)
assert simp(lhs - rhs) == 0
lhs = pair(P1, k_b)
rhs = -sp.Rational(1, 2) * sum(q[i - 1] * sp.diff(w[i, j] - (wkk if i == j else 0), X[j - 1]) for i in I4 for j in I4)
assert simp(lhs - rhs) == 0
# (c) generic antisymmetric A'
ap = sp.symbols('ap12 ap13 ap14 ap23 ap24 ap34', real=True)


def so4(vals):
    A = sp.zeros(4, 4)
    for (i, j), v in zip(itertools.combinations(range(4), 2), vals):
        A[i, j] = v
        A[j, i] = -v
    return A


Ap = so4(ap)
xv = sp.Matrix(X)
V = Ap * xv
k_c = sym(dt, [0] + list(V))
assert simp(tr(k_c)) == 0
lhs = pair(P0, k_c)
F = [[sp.diff(w[0, j], X[i - 1]) - sp.diff(w[0, i], X[j - 1]) for j in I4] for i in I4]
rhs = sum(sp.diff(-sp.Rational(1, 2) * sum(V[i] * F[i][j] for i in range(4))
                  + sum(Ap[j, l] * w[0, l + 1] for l in range(4)), X[j]) for j in range(4))
assert simp(lhs - rhs) == 0
print('PASS (a), (b), (c): <P_0 w, Gk> and <P_1 w, Gk> in the stated divergence forms')

# ---------------------------------------------------------------- 3. sphere moments
R = sp.Symbol('R', positive=True)
psi, th, ph = sp.symbols('psi theta phi', real=True)
emb = [R * sp.cos(psi), R * sp.sin(psi) * sp.cos(th), R * sp.sin(psi) * sp.sin(th) * sp.cos(ph),
       R * sp.sin(psi) * sp.sin(th) * sp.sin(ph)]
dS = R**3 * sp.sin(psi)**2 * sp.sin(th)


def sphere_int(f):
    g = f.subs(dict(zip(X, emb)), simultaneous=True)
    g = sp.simplify(g.subs(sp.sqrt(sum(e**2 for e in emb)), R))
    g = g * dS
    return sp.simplify(sp.integrate(sp.integrate(sp.integrate(sp.expand(g), (ph, 0, 2 * sp.pi)), (th, 0, sp.pi)),
                                    (psi, 0, sp.pi)))


assert sphere_int(sp.Integer(1)) == 2 * sp.pi**2 * R**3
for i in range(4):
    for j in range(4):
        assert simp(sphere_int(X[i] * X[j]) - (sp.pi**2 / 2 * R**5 if i == j else 0)) == 0
print('PASS sphere moments: area 2 pi^2 R^3, second moments (pi^2/2) R^5 delta_ij')

# ---------------------------------------------------------------- 4. representatives
m, mdot = sp.symbols('m mdot', positive=True)
drr = [0] + [xi / r for xi in X]
# Kerr-Schild minus static = delta*(-2 r^-1 dt)
KS = sym([1] + [xi / r for xi in X], [1] + [xi / r for xi in X]) / r**2
ST = (sym(dt, dt) + sym(drr, drr)) / r**2


def deltastar(om):
    M = sp.zeros(5, 5)
    for a in range(5):
        for b in range(5):
            M[a, b] = sp.Rational(1, 2) * (d(om[b], a) + d(om[a], b))
    return M


assert is_zero_matrix(KS - ST - deltastar([-2 / r, 0, 0, 0, 0]))
# mass representative
u_m = mdot * ST
assert is_zero_matrix(dric(u_m))
# angular momentum representative 2 m r^-4 (dt + dr) (x)_s V(Adot)
ad = sp.symbols('ad12 ad13 ad14 ad23 ad24 ad34', real=True)
Ad = so4(ad)
Vd = Ad * xv
u_a = 2 * m / r**4 * sym([1] + [xi / r for xi in X], [0] + list(Vd))
assert is_zero_matrix(dric(u_a))
for i in range(4):
    assert simp(u_a[0, i + 1] - m / r**4 * Vd[i]) == 0
# centre of mass pair from the boost X = t c.d_x + (c.x) d_t applied to M = m r^-2 (dt^2 + dr^2)
c = sp.symbols('c1:5', real=True)
Mt = m * ST
Xvec = [sum(ci * xi for ci, xi in zip(c, X))] + [t * ci for ci in c]


def lie(Xv, T):
    L = sp.zeros(5, 5)
    for a in range(5):
        for b in range(5):
            s = sum(Xv[e] * d(T[a, b], e) for e in range(5))
            s += sum(T[e, b] * d(Xv[e], a) + T[a, e] * d(Xv[e], b) for e in range(5))
            L[a, b] = s
    return L


half_lie = (lie(Xvec, Mt) / 2).applyfunc(sp.expand)
h = half_lie.applyfunc(lambda e: sp.expand(e).coeff(t, 1))
hb = half_lie.applyfunc(lambda e: sp.expand(e).coeff(t, 0))
assert all(simp(half_lie[a, b] - t * h[a, b] - hb[a, b]) == 0 for a in range(5) for b in range(5))
cx = sum(ci * xi for ci, xi in zip(c, X))
for i in range(4):
    for j in range(4):
        hij = m / 2 * (c[i] * X[j] + X[i] * c[j]) / r**4 - 2 * m * cx * X[i] * X[j] / r**6
        assert simp(h[i + 1, j + 1] - hij) == 0
        assert simp(hb[i + 1, j + 1]) == 0
    assert simp(hb[0, i + 1] - m / 2 * (X[i] * cx / r**4 + c[i] / r**2)) == 0
assert simp(sum(h[k, k] for k in I4) + m * cx / r**4) == 0
P0h = dric(h)
P1h = (dric(t * h) - t * dric(h)).applyfunc(sp.expand)
assert is_zero_matrix(P0h)
assert is_zero_matrix(P1h + dric(hb))
print('PASS representatives: KS - static = delta*(-2 r^-1 dt); P_0 u = 0 (mass, rotation);'
      ' boost pair h, hb as printed with P_0 h = 0 = P_1 h + P_0 hb')

# ---------------------------------------------------------------- 5. fluxes
n = [xi / r for xi in X]


def flux_a(u):
    ukk = sum(u[k, k] for k in I4)
    integrand = sum((sp.diff(ukk, X[i - 1]) - sum(sp.diff(u[i, j], X[j - 1]) for j in I4)) * n[i - 1] for i in I4)
    return -sp.Rational(1, 2) * sphere_int(simp(integrand))


def flux_b_R1(u, qq):
    integrand = sum(qq[i - 1] * (sp.diff(u[0, j], X[i - 1]) - sp.diff(u[0, i], X[j - 1])) * n[j - 1]
                    for i in I4 for j in I4)
    return sp.Rational(1, 2) * sphere_int(simp(integrand))


def flux_b_R2(hh, hhb, qq):
    hkk = sum(hh[k, k] for k in I4)
    integrand = sum(qq[i - 1] * (hh[i, j] - (hkk if i == j else 0) + sp.diff(hhb[0, j], X[i - 1])
                                 - sp.diff(hhb[0, i], X[j - 1])) * n[j - 1] for i in I4 for j in I4)
    return sp.Rational(1, 2) * sphere_int(simp(integrand))


def flux_c(u, A_):
    VV = A_ * xv
    Fu = [[sp.diff(u[0, j + 1], X[i]) - sp.diff(u[0, i + 1], X[j]) for j in range(4)] for i in range(4)]
    integrand = sum((sp.Rational(1, 2) * VV[i] * Fu[i][j]) * n[j] for i in range(4) for j in range(4))
    integrand -= sum(A_[j, l] * u[0, l + 1] * n[j] for j in range(4) for l in range(4))
    return sphere_int(simp(integrand))


def frob(A_, B_):
    return -sp.Rational(1, 2) * (A_ * B_).trace()


# (1) mass
val = flux_a(u_m)
assert simp(val - 3 * sp.pi**2 * mdot) == 0, val
assert simp(flux_b_R1(u_m, q)) == 0
# (2) angular momenta: against v1 (excess 0) with A' generic, Adot generic
val = flux_c(u_a, Ap)
assert simp(val - 2 * sp.pi**2 * m * frob(Ad, Ap)) == 0, val
# (3) centres of mass: against s0 (a) and s1 (b)
hb_ij_only = sp.zeros(5, 5)
for i in I4:
    for j in I4:
        hb_ij_only[i, j] = hb[i, j]
val = -sp.Rational(1, 2) * sphere_int(simp(sum((sp.diff(sum(hb[k, k] for k in I4), X[i - 1])
                                                - sum(sp.diff(hb[i, j], X[j - 1]) for j in I4)) * n[i - 1]
                                               for i in I4)))
assert simp(val) == 0
val = flux_b_R2(h, hb, q)
assert simp(val - sp.Rational(3, 2) * sp.pi**2 * m * sum(qi * ci for qi, ci in zip(q, c))) == 0, val
# the intermediate integrand printed in (3)
qx = sum(qi * xi for qi, xi in zip(q, X))
hkk = sum(h[k, k] for k in I4)
integ = sum(q[i - 1] * (h[i, j] - (hkk if i == j else 0) + sp.diff(hb[0, j], X[i - 1]) - sp.diff(hb[0, i], X[j - 1]))
            * n[j - 1] for i in I4 for j in I4)
printed = (2 * m * sum(qi * ci for qi, ci in zip(q, c)) / r**2 - 2 * m * cx * qx / r**4) / r
assert simp(integ - printed) == 0
print('PASS fluxes: R_1(mass, s0) = 3 pi^2 mdot, R_1(mass, s1) = 0; R_1(rotation, v1) = 2 pi^2 m <Adot,A\'>_F;'
      ' R_2(centre, s0) = 0, R_2(centre, s1) = (3 pi^2/2) m q.c, integrand as printed')
# (4) block determinant
blocks = sp.diag(3 * sp.pi**2, *([sp.Rational(3, 2) * sp.pi**2 * m] * 4), *([2 * sp.pi**2 * m] * 6))
U = sp.Matrix(11, 11, lambda i, j: sp.Symbol('u%d_%d' % (i, j)) if j > i else 0)
assert simp((blocks + U).det() - 3 * sp.pi**2 * (sp.Rational(3, 2) * sp.pi**2 * m)**4 * (2 * sp.pi**2 * m)**6) == 0
print('PASS (4): block triangular determinant 3 pi^2 ((3 pi^2/2) m)^4 (2 pi^2 m)^6')
# E_ij orthonormal for <,>_F
E = []
for (i, j) in itertools.combinations(range(4), 2):
    M_ = sp.zeros(4, 4)
    M_[i, j] = 1
    M_[j, i] = -1
    E.append(M_)
assert all(frob(E[a], E[b]) == (1 if a == b else 0) for a in range(6) for b in range(6))

# ---------------------------------------------------------------- 6. prop np-10-34-iv and lem iii-f4-4-1 (2)
a_ = sp.symbols('a12 a13 a14 a23 a24 a34', real=True)
b_ = sp.symbols('b12 b13 b14 b23 b24 b34', real=True)
A = so4(a_)
B = so4(b_)


def hA(AA):
    wA = [sum(X[i] * AA[i, j] for i in range(4)) for j in range(4)]  # w_A = x . A dx
    return m / r**4 * 2 * sym(dt, [0] + wA)  # dt (x) w + w (x) dt = 2 dt (x)_s w


Rfield = [0] + list(B * xv)
assert is_zero_matrix(lie(Rfield, hA(A)) - hA(A * B - B * A))
print('PASS prop np-10-34-iv (a): L_R h_A = h_[A,B]')
random.seed(21)


def rnd_so4():
    return so4([sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(6)])


for _ in range(20):
    Xm, Ym, Zm = rnd_so4(), rnd_so4(), rnd_so4()
    br = lambda P, Q: P * Q - Q * P
    assert frob(br(Xm, Ym), Zm) == -frob(Ym, br(Xm, Zm))
    # lem iii-f4-4-1 (2): -1/2 * 2 pi^2 m <[A, A_V], A_V'> = pi^2 m <A_V, [A, A_V']>
    assert -frob(br(Xm, Ym), Zm) == frob(Ym, br(Xm, Zm))
    # (c) antisymmetry of B(V,V') = <[A_V, A_b], A_V'>
    assert frob(br(Ym, Xm), Zm) == -frob(br(Zm, Xm), Ym)
print('PASS prop np-10-34-iv (b), antisymmetry in (c), and the bracket step of lem iii-f4-4-1 (2)')


def Eij(i, j):
    M_ = sp.zeros(4, 4)
    M_[i - 1, j - 1] = 1
    M_[j - 1, i - 1] = -1
    return M_


br = lambda P, Q: P * Q - Q * P
assert br(Eij(1, 2), Eij(1, 3)) == -Eij(2, 3) and br(Eij(1, 2), Eij(1, 4)) == -Eij(2, 4)
assert br(Eij(1, 2), Eij(2, 3)) == Eij(1, 3) and br(Eij(1, 2), Eij(2, 4)) == Eij(1, 4)
assert br(Eij(1, 2), Eij(1, 2)) == sp.zeros(4, 4) and br(Eij(1, 2), Eij(3, 4)) == sp.zeros(4, 4)
assert br(Eij(1, 3), Eij(2, 3)) == -Eij(1, 2) and br(Eij(1, 3), Eij(1, 4)) == -Eij(3, 4)
# rank of ad_E12 is 4; union of images of ad_E12, ad_E13 spans so(4)
basis = [Eij(i, j) for (i, j) in [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]]


def vec(M_):
    return [M_[i, j] for (i, j) in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]]


ad12 = sp.Matrix([vec(br(Eij(1, 2), Bm)) for Bm in basis]).T
ad13 = sp.Matrix([vec(br(Eij(1, 3), Bm)) for Bm in basis]).T
assert ad12.rank() == 4 and ad13.rank() == 4 and ad12.row_join(ad13).rank() == 6
print('PASS prop np-10-34-iv (c): brackets, rank 4 at E_12, images of ad_E12 and ad_E13 span so(4)')
# (d) so(3)
a3 = sp.Matrix(sp.symbols('p1:4', real=True))
b3 = sp.Matrix(sp.symbols('s1:4', real=True))
c3 = sp.Matrix(sp.symbols('u1:4', real=True))


def hat(a):
    return sp.Matrix(3, 3, lambda i, j: -sum(sp.LeviCivita(i, j, k) * a[k] for k in range(3)))


v3 = sp.Matrix(sp.symbols('v1:4', real=True))
assert sp.simplify(hat(a3) * v3 - a3.cross(v3)) == sp.zeros(3, 1)
f3 = lambda P, Q: -sp.Rational(1, 2) * (P * Q).trace()
assert sp.expand(f3(hat(a3), hat(b3)) - a3.dot(b3)) == 0
assert sp.expand(f3(br(hat(a3), hat(b3)), hat(c3)) - a3.cross(b3).dot(c3)) == 0
print('PASS prop np-10-34-iv (d): <a^, b^>_F = a.b and the triple product')
# rem s15-window arithmetic
for alpha in [sp.Rational(k, 100) for k in range(101, 201)]:
    ls = [l for l in range(2, 10) if alpha + l <= 4]
    assert ls == [2]
    assert sp.floor(2 - alpha) == 0
print('PASS rem s15-window: for alpha in (1, 2] only l = 2 enters, with no companions')
# Kerr comparison of the remark after lem iii-f4-3-1: 5D Myers-Perry M = 3 pi m/8, J = pi m a/4 (G = 1)
M5 = 3 * sp.pi * m / 8
assert sp.simplify(3 * sp.pi**2 - 8 * sp.pi * sp.diff(M5, m)) == 0
assert sp.simplify(2 * sp.pi**2 * m - 8 * sp.pi * (sp.pi * m / 4)) == 0
assert sp.simplify(sp.Rational(3, 2) * sp.pi**2 * m - 4 * sp.pi * M5) == 0
print('PASS 4+1 values are 8 pi Mdot, 8 pi Jdot and 4 pi M (q.c) with M = 3 pi m/8, J = pi m a/4')
