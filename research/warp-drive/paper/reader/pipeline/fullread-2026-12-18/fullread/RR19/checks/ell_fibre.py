#!/usr/bin/env python3
"""RR19 check: the factor 1 + iC L_h* rho^-2 of eq:iv5-2-1 is not elliptic at fibre infinity.

Its principal symbol as a first-order operator is 1 + iC rho^-2 l(zeta), with
l(zeta) w = 2(<c,zeta> w + <zeta,w> c - e <w,c> zeta)   (<.,.> = G, the dual metric).
At fibre infinity the homogeneous part i C rho^-2 l(zeta) must be invertible for every zeta != 0
for ellipticity in the order-1 class. We exhibit zeta != 0 with l(zeta) of rank 2 on 1-forms in
dimension 4 + 1 (kernel of dimension 3), and check that l(zeta) is B-self-adjoint with real
eigenvalues, so that 1 + iC l(zeta) is invertible at every finite zeta (what the proofs use).
Exact arithmetic (sympy).
"""
import sympy as sp

D = 5
e = sp.Rational(1, 102400)
G = sp.diag(-1, 1, 1, 1, 1)          # dual Minkowski metric on covectors, signature (-,+,+,+,+)


def ip(a, b):
    return (a.T * G * b)[0, 0]


def ell(c, z):
    # matrix of w -> 2(<c,z> w + <z,w> c - e <w,c> z) in the standard basis of covectors
    M = sp.zeros(D, D)
    for k in range(D):
        w = sp.zeros(D, 1)
        w[k] = 1
        M[:, k] = 2 * (ip(c, z) * w + ip(z, w) * c - e * ip(w, c) * z)
    return M


def Bmat(c):
    # B = g^-1 - (1+e) G(c)^-1 c# (x) c#, as a bilinear form on covectors
    Gc = ip(c, c)
    return G - (1 + e) / Gc * (G * c) * (G * c).T


ok = True
# a past timelike c (generic, not along the axes) and a covector orthogonal to it
c = sp.Matrix([-3, 1, 0, 0, 0]) / 2            # G(c) = -9/4 + 1/4 = -2 < 0
assert ip(c, c) < 0
B = Bmat(c)
# B positive definite
evB = [sp.nsimplify(v) for v in B.eigenvals()]
print("B eigenvalues:", B.eigenvals())
ok &= all(sp.N(v) > 0 for v in B.eigenvals())

# zeta with <c,zeta> = 0, zeta != 0 (spacelike)
z = sp.Matrix([1, 3, 0, 0, 0])                 # <c,z> = (-1)(-3/2)(1) + (1)(1/2)(3) = 3/2 + 3/2? recompute below
# solve for a genuinely orthogonal one
a = sp.symbols('a')
z = sp.Matrix([a, 1, 1, 0, 0])
asol = sp.solve(ip(c, z), a)[0]
z = z.subs(a, asol)
print("zeta =", list(z), " <c,zeta> =", ip(c, z), " G(zeta) =", ip(z, z))
L = ell(c, z)
r = L.rank()
print("rank l(zeta) =", r, " (dimension 5; kernel dimension", D - r, ")")
ok &= (r == 2)

# B-self-adjointness: B L = (B L)^T  (B(Lw, w') = B(w, Lw'))
BL = (L.T * B)
print("B-self-adjoint:", sp.simplify(BL - BL.T) == sp.zeros(D, D))
ok &= sp.simplify(BL - BL.T) == sp.zeros(D, D)

# eigenvalues of l(zeta): real; generic zeta too
zg = sp.Matrix([sp.Rational(1, 3), sp.Rational(2, 5), -1, sp.Rational(1, 7), 2])
Lg = ell(c, zg)
evs = Lg.eigenvals()
print("eigenvalues of l(generic zeta):", {sp.nsimplify(sp.N(k, 30)): v for k, v in evs.items()})
ok &= all(abs(sp.im(sp.N(k, 30))) < 1e-25 for k in evs)
BLg = Lg.T * B
ok &= sp.simplify(BLg - BLg.T) == sp.zeros(D, D)
# 1 + i C l(zeta) invertible at finite zeta: det != 0 since eigenvalues real
Csym = sp.Integer(7)
det = (sp.eye(D) + sp.I * Csym * Lg).det()
print("det(1 + i C l(generic zeta)) =", sp.N(det, 15))
ok &= sp.N(sp.Abs(det)) > 0
# and at the orthogonal zeta: 1 + iC l(zeta) invertible, but i C l(zeta) singular
det0 = (sp.eye(D) + sp.I * Csym * L).det()
print("det(1 + iC l(zeta_perp)) =", sp.simplify(det0), "; det(l(zeta_perp)) =", L.det())
ok &= sp.simplify(det0) != 0 and L.det() == 0
# scaling: |(1 + i C t l(zeta_perp))^-1| does not decay like 1/t (kernel vectors are fixed)
t = sp.symbols('t', positive=True)
kv = L.nullspace()[0]
print("kernel vector w:", list(kv), "; (1 + i C t l) w = w for all t:",
      sp.simplify((sp.eye(D) + sp.I * Csym * t * L) * kv - kv) == sp.zeros(D, 1))
print("ALL OK" if ok else "FAIL")
