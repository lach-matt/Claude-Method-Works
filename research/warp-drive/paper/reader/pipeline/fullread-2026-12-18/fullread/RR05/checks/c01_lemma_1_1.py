#!/usr/bin/env python3
"""RR05 check c01: algebra of Lemma i-b-1-1 (b), (c), (d) and eq. i-b-1-3 (ch. 21, lines 57-106).

Exact computation with sympy (rational matrices, symbolic h and z = a + i b).
Run: python3 c01_lemma_1_1.py   (prints PASS lines; exits 1 on a failure)
"""
import random
import sys
import sympy as sp

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

# --- (c): G(-z dt + zeta) = G0 + z tau1 + z^2 g00 (line 46), z = a + i b --------------------------
a, b = sp.symbols('a b', real=True)
G0, tau1, g00 = sp.symbols('G0 tau1 g00', real=True)
z = a + sp.I * b
Gz = G0 + z * tau1 + z**2 * g00
G_Rez = G0 + a * tau1 + a**2 * g00
q_z = -tau1 - 2 * a * g00
check("(c) Re G_z = G_(Re z) - (Im z)^2 g00", sp.simplify(sp.re(sp.expand(Gz)) - (G_Rez - b**2 * g00)) == 0)
check("(c) Im G_z = -(Im z) q_z", sp.simplify(sp.im(sp.expand(Gz)) - (-b * q_z)) == 0)

# q_z = 2 g^-1(-(Re z) dt + zeta, dt): with g^-1(dt,dt) = g00 and g^-1(zeta,dt) = -tau1/2 (tau1 := -2 g^-1(dt,zeta))
check("(b) q_z = 2 g^-1(-(Re z)dt + zeta, dt)", sp.simplify(2 * (-a * g00 + (-tau1 / 2)) - q_z) == 0)

# --- (d): numerical sampling on random Lorentzian inverse metrics with dt timelike -------------------
# If Re G_z = 0 (z = a + ib, b > 0) then nu := -a dt + zeta is timelike, and Im G_z = -2 b g^-1(nu, dt) != 0.
random.seed(1)
import itertools
ok_d = True
n_d = 0
for trial in range(300):
    # inverse metric diag(-1, 1, 1, 1) conjugated by a random matrix with dt kept timelike
    M = sp.Matrix(4, 4, lambda i, j: sp.Rational(random.randint(-3, 3), 7) + (1 if i == j else 0))
    if M.det() == 0:
        continue
    ginv = M * sp.diag(-1, 1, 1, 1) * M.T
    dt = sp.Matrix([1, 0, 0, 0])
    if (dt.T * ginv * dt)[0] >= 0:
        continue  # want g00 < 0 (dt timelike)
    zeta = sp.Matrix([0] + [sp.Rational(random.randint(-9, 9), 5) for _ in range(3)])
    bb = sp.Rational(random.randint(1, 9), 4)
    # choose a with Re G_z = 0 if possible: Re G_z = G(-a dt + zeta) - b^2 g00 is quadratic in a
    A = sp.symbols('A', real=True)
    nu = -A * dt + zeta
    ReG = sp.expand((nu.T * ginv * nu)[0] - bb**2 * (dt.T * ginv * dt)[0])
    for root in sp.solve(ReG, A):
        if not root.is_real:
            continue
        nuv = nu.subs(A, root)
        Gnu = sp.nsimplify((nuv.T * ginv * nuv)[0])
        ImG = -2 * bb * (nuv.T * ginv * dt)[0]
        n_d += 1
        if not (Gnu < 0 and sp.N(ImG) != 0):
            ok_d = False
check("(d) Re G_z = 0, Im z > 0 => nu timelike and Im G_z != 0 (%d roots tested)" % n_d, ok_d and n_d > 20)

# --- (b): Im_h(cA) = (Re c) Im_h A + (Im c) Re_h A, and eq. i-b-1-3, with an h-adjoint A* = H^-1 A^dagger H ---
def rnd_mat(n, cplx=True):
    return sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(-5, 5), random.randint(1, 4))
                     + (sp.I * sp.Rational(random.randint(-5, 5), random.randint(1, 4)) if cplx else 0))

n = 3
B = rnd_mat(n)
H = B.H * B + sp.eye(n)            # positive definite Hermitian fibre inner product
Hinv = H.inv()
def adj(X):
    return Hinv * X.H * H
def Re_h(X):
    return (X + adj(X)) / 2
def Im_h(X):
    return (X - adj(X)) / (2 * sp.I)

A_ = rnd_mat(n)
c = sp.Rational(3, 2) - sp.Rational(5, 7) * sp.I
check("(b) Im_h(cA) = Re c Im_h A + Im c Re_h A",
      sp.simplify(Im_h(c * A_) - (sp.re(c) * Im_h(A_) + sp.im(c) * Re_h(A_))) == sp.zeros(n))

h = sp.symbols('h', positive=True)
aa, bb = sp.Rational(4, 5), sp.Rational(1, 3)
zz = aa + sp.I * bb
P0, T = rnd_mat(n), rnd_mat(n)
g = sp.Rational(-2, 3)              # g00 real scalar, g00 Id is h-self-adjoint
P = h**2 * P0 + h * zz * T + zz**2 * g * sp.eye(n)
lhs = Im_h(P) / h
P1 = h * Im_h(P0) + aa * Im_h(T)
Q = -h * Re_h(T) - 2 * aa * g * sp.eye(n)
rhs = P1 - (bb / h) * Q
check("eq. i-b-1-3: h^-1 Im_h P = P_1(z) - (Im z/h) Q", sp.simplify(lhs - rhs) == sp.zeros(n))

# Lemma 6-0 (c), line 1231: change of h^-1 Im P from z0 to z0 + i b is h^-1 Op(Im G_z) plus (Im z) times the
# order-0 part of Re_h T. Model: hT = tau1*Id + h*T0 (scalar principal part, matrix order-0 part).
T0 = rnd_mat(n)
t1 = sp.Rational(7, 3)
Tm = (t1 * sp.eye(n) + h * T0) / h
Pz = lambda zv: h**2 * P0 + h * zv * Tm + zv**2 * g * sp.eye(n)
z0 = 1
change = sp.simplify(Im_h(Pz(z0 + sp.I * bb)) / h - Im_h(Pz(z0)) / h)
ImGz_scalar = (bb * (t1 + 2 * z0 * g)) / h      # h^-1 Im G_z with q_z = -tau1 - 2 z0 g00
extra = sp.simplify(change - ImGz_scalar * sp.eye(n))
check("Lemma 6-0 (c): change = h^-1 Im G_z Id + (Im z) Re_h(T0)   [the extra term is a matrix, O(Im z)]",
      sp.simplify(extra - bb * Re_h(T0)) == sp.zeros(n))
is_scalar = sp.simplify(extra - extra[0, 0] * sp.eye(n)) == sp.zeros(n)
print("INFO extra term is a multiple of Id:", is_scalar, "(expected False for a generic order-0 part)")

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
