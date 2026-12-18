"""RR44 checks, part 2: high-precision numerics (mpmath) and exact checks (sympy, fractions).

Run: python3 c2_numeric.py     (about a minute)
"""
import random
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

mp.mp.dps = 40
ok = lambda name: print("OK ", name)

A1, A2 = mp.mpf(1) / 2, mp.mpf(1) / 3


# ------------------------------------------------ orbit-space distance to the ellipse rho1^2/A1^2 + rho2^2/A2^2 = 1
def nearest(p1, p2):
    """parameter t of the nearest point (A1 cos t, A2 sin t), 0 < t < pi/2, for p1, p2 > 0 outside."""
    f = lambda t: (p1 - A1 * mp.cos(t)) * (-A1 * mp.sin(t)) + (p2 - A2 * mp.sin(t)) * (A2 * mp.cos(t))
    t0 = mp.atan2(p2 * A1, p1 * A2)
    return mp.findroot(f, t0)


def D(p1, p2):
    t = nearest(p1, p2)
    return mp.sqrt((p1 - A1 * mp.cos(t))**2 + (p2 - A2 * mp.sin(t))**2)


# ------------------------------------------------ 1. separation limit 5/31 at d = 3/2, high precision
d = mp.mpf(3) / 2
for t in [mp.mpf('1e-4'), mp.mpf('1e-6'), mp.mpf('1e-8')]:
    y = (A1 * mp.cos(t), A2 * mp.sin(t))
    n = (A2 * mp.cos(t), A1 * mp.sin(t))
    nn = mp.sqrt(n[0]**2 + n[1]**2)
    n = (n[0] / nn, n[1] / nn)
    p = (y[0] + d * n[0], y[1] + d * n[1])
    theta = mp.atan2(p[1], p[0])
    beta = mp.atan2(n[1], n[0]) - theta
    assert abs(D(*p) - d) < mp.mpf('1e-30')          # the level set d_E = 3/2
    ratio = beta / theta
    assert abs(ratio - mp.mpf(5) / 31) < 10 * t**2, ratio
ok("separation: beta/theta -> 5/31 on d_E = 3/2 (t = 1e-4, 1e-6, 1e-8; error O(t^2))")

# ------------------------------------------------ 2. ellipse phase (b), (c): grad d_E = n(pi(x)), 0<beta<pi/2, d_theta d_E = +- r sin beta
random.seed(3)
for _ in range(30):
    th = mp.mpf(random.uniform(0.05, 1.5))
    r = mp.mpf(random.uniform(0.6, 4.0))
    p1, p2 = r * mp.cos(th), r * mp.sin(th)
    if (p1 / A1)**2 + (p2 / A2)**2 <= 1:
        continue
    t = nearest(p1, p2)
    n = (A2 * mp.cos(t), A1 * mp.sin(t))
    nn = mp.sqrt(n[0]**2 + n[1]**2)
    n = (n[0] / nn, n[1] / nn)
    g1 = mp.diff(lambda a: D(a, p2), p1)
    g2 = mp.diff(lambda b: D(p1, b), p2)
    assert abs(g1 - n[0]) < mp.mpf('1e-25') and abs(g2 - n[1]) < mp.mpf('1e-25')
    beta = mp.acos(n[0] * mp.cos(th) + n[1] * mp.sin(th))
    assert 0 < beta < mp.pi / 2
    dth = mp.diff(lambda a: D(r * mp.cos(a), r * mp.sin(a)), th)
    assert abs(abs(dth) - r * mp.sin(beta)) < mp.mpf('1e-25')
ok("ellipse phase (b),(c): grad d_E = n(pi(x)), 0 < beta < pi/2, d_theta d_E = +- r sin beta (30 points)")

# ------------------------------------------------ 3. prop:class-structure (c), (d) in flat space for w = tau + d_E
# P = eta^{-1} dw ; for functions of x, P(f) = grad d_E . grad f.  Off the axes, e^{psi_i} = rho_i, kappa_i = D_i / rho_i,
# Theta = Box w = Laplacian of d_E on R^4 = D_11 + D_22 + D_1/rho1 + D_2/rho2, Ric = 0, R = 0.
def Theta(p1, p2):
    return (mp.diff(lambda a: D(a, p2), p1, 2) + mp.diff(lambda b: D(p1, b), p2, 2)
            + mp.diff(lambda a: D(a, p2), p1) / p1 + mp.diff(lambda b: D(p1, b), p2) / p2)


mp.mp.dps = 30
for (p1, p2) in [(mp.mpf('0.9'), mp.mpf('0.7')), (mp.mpf('1.3'), mp.mpf('0.2')), (mp.mpf('0.3'), mp.mpf('1.1'))]:
    D1 = mp.diff(lambda a: D(a, p2), p1)
    D2 = mp.diff(lambda b: D(p1, b), p2)
    k1, k2 = D1 / p1, D2 / p2
    Th = Theta(p1, p2)
    PTh = D1 * mp.diff(lambda a: Theta(a, p2), p1) + D2 * mp.diff(lambda b: Theta(p1, b), p2)
    rhs = -(Th - k1 - k2)**2 - k1**2 - k2**2
    assert abs(PTh - rhs) < mp.mpf('1e-12'), (PTh, rhs)
    for i, k in ((1, k1), (2, k2)):
        kf = (lambda a, b: mp.diff(lambda c: D(c, b), a) / a) if i == 1 else (lambda a, b: mp.diff(lambda c: D(a, c), b) / b)
        Pk = D1 * mp.diff(lambda a: kf(a, p2), p1) + D2 * mp.diff(lambda b: kf(p1, b), p2)
        assert abs(Pk + k**2) < mp.mpf('1e-12'), (Pk, -k**2)
ok("class-structure (c) Raychaudhuri and (d) torus Riccati hold for tau + d_E in flat space (3 points)")
mp.mp.dps = 40

# ------------------------------------------------ 4. Step 9 boundary form
g00, nu0, u0 = sp.symbols('g00 nu0 u0', real=True)
g0c = sp.Matrix(sp.symbols('g01:4', real=True))
nuc = sp.Matrix(sp.symbols('nu1:4', real=True))
ub = sp.Matrix(sp.symbols('u1:4', real=True))
G = sp.Matrix(3, 3, lambda i, j: sp.Symbol('h%d%d' % (min(i, j), max(i, j)), real=True))
Q = (-(g00 * nu0 + 2 * (g0c.T * nuc)[0]) * u0**2 + nu0 * (ub.T * G * ub)[0] - 2 * u0 * (nuc.T * G * ub)[0])
ustar = u0 * nuc / nu0
Qmin = sp.simplify(Q.subs(dict(zip(ub, ustar))))
ginv_nunu = g00 * nu0**2 + 2 * nu0 * (g0c.T * nuc)[0] + (nuc.T * G * nuc)[0]
assert sp.simplify(Qmin + u0**2 * ginv_nunu / nu0) == 0
# Q - Qmin = nu0 (u - u*)^T G (u - u*)
diff = ub - ustar
assert sp.simplify(Q - Qmin - nu0 * (diff.T * G * diff)[0]) == 0
ok("Step 9: form = nu0 (u-u*)^T g (u-u*) - u0^2 g^{-1}(nu,nu)/nu0, so >= 0 iff nu0 >= 0 and g^{-1}(nu,nu) <= 0")

# ------------------------------------------------ 5. Step 10: (E - 1/2 tr E g)(n#, .) = 1/2 g^{-1}(n,n) Y for E = sym(n x Y)
dim = 5
Gm = sp.Matrix(dim, dim, lambda i, j: sp.Symbol('G%d%d' % (min(i, j), max(i, j)), real=True))
Gi = sp.Matrix(dim, dim, lambda i, j: sp.Symbol('I%d%d' % (min(i, j), max(i, j)), real=True))  # stands for g^{-1}
nv = sp.Matrix(sp.symbols('n0:%d' % dim))
Yv = sp.Matrix(sp.symbols('Y0:%d' % dim))
Ein = (nv * Yv.T + Yv * nv.T) / 2
trE = sum(Gi[a, b] * Ein[a, b] for a in range(dim) for b in range(dim))
nsharp = Gi * nv
# use g g^{-1} = 1 by evaluating on a random metric
random.seed(4)
Mn = sp.Matrix(dim, dim, lambda i, j: sp.Rational(random.randint(-5, 5), 7))
Gnum = Mn + Mn.T + sp.diag(*([-20] + [20] * (dim - 1)))
Ginum = Gnum.inv()
sub = {Gm[i, j]: Gnum[i, j] for i in range(dim) for j in range(dim)}
sub.update({Gi[i, j]: Ginum[i, j] for i in range(dim) for j in range(dim)})
lhs = ((Ein - trE * Gm / 2) * nsharp).subs(sub)
rhs = ((nv.T * Gi * nv)[0] * Yv / 2).subs(sub)
assert sp.simplify(lhs - rhs) == sp.zeros(dim, 1)
ok("Step 10: (E - (1/2) tr E g)(n#, .) = (1/2) g^{-1}(n,n) Y, exact on a random Lorentzian metric")

# ------------------------------------------------ 6. memory (b): the identity for f_z
Au, As, du, dus, Fu, Fs, R = sp.symbols('A_u A_s Du Dus F_u F_s R', commutative=False)
# equations: A(u) Du = F(u),  A(u_*) Du_* = F(u_*) + R ; f_z := F(u) - F(u_*) - R - (A(u) - A(u_*)) Du_*
fz = Fu - Fs - R - (Au - As) * dus
Adz = Au * du - Au * dus                      # A(u) d z
Adz_used = Fu - Au * dus                      # first equation
fz_used = (Fu - (As * dus - R) - R - (Au - As) * dus)   # second equation used for F_s
assert sp.expand(fz_used - Adz_used) == 0     # f_z = A(u) dz
assert sp.expand((fz_used + R) - Adz_used) == R   # f_z + R differs from A(u) dz by R
ok("memory (b): f_z = A^mu(u) d_mu z exactly; 'f_z + R = A^mu(u) d_mu z' is off by R")

# ------------------------------------------------ 7. memory (d): the factor (2 + |Pi|) B
def total(B, P, m, rho, Bt):
    """bound for [[u^(n+1) - u_*]] in (d) with eta = 1/(4 Bt) and the largest T* <= m with Bt X <= rho/4 (exact)."""
    B, P, m, rho, Bt = (sp.nsimplify(v) for v in (B, P, m, rho, Bt))
    eta = 1 / (4 * Bt)
    X = rho / (4 * Bt)
    T = (-m + sp.sqrt(m**2 + 4 * X**2)) / 2          # T (T + m) = X^2
    if (T - m).is_positive:
        T = m
    X = sp.sqrt(T * (T + m))
    return sp.nsimplify(2 * eta * rho) + (1 + (1 + T) * P) * B * (eta * rho + X), T


B, P, m, rho = 1, 1, 100, 1000
tot, T = total(B, P, m, rho, (2 + P) * B)
assert (tot - rho).is_positive, tot
print("    with Bt = (2+|Pi|)B: T* = %.3f, bound = %.1f > rho = %d" % (float(T), float(tot), rho))
for B in (1, 3):
    for P in (Fr(1, 10), 1, 10):
        for m in (Fr(1, 10), 1, 100):
            for rho in (Fr(1, 100), 1, 1000):
                tot, T = total(B, P, m, rho, (2 + (1 + m) * P) * B)
                assert not (tot - sp.nsimplify(rho)).is_positive, (B, P, m, rho, tot)
ok("memory (d): (2+|Pi|)B fails for B=1, |Pi|=1, m=100, rho=1000; (2+(1+m)|Pi|)B holds on a 54-point grid")
