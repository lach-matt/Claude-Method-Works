#!/usr/bin/env python3
"""R2-F second reading of RR05 (Ch 12): independent checks of m1, m2 (and its consequence in Ch 48), m3, n1.
Exact arithmetic (sympy rationals / algebraic numbers); every check prints PASS/FAIL; exit 1 on a failure.
Run: python3 -I r2f_rr05.py"""
import sys, random
import sympy as sp

fails = 0
def check(name, ok):
    global fails
    ok = bool(ok)
    print(("PASS " if ok else "FAIL ") + name)
    fails += (not ok)

# ---------- m1: |z0 + i nu| <= 2 iff nu <= sqrt3 (z0 = +-1) ----------
nu = sp.symbols('nu', nonnegative=True)
check("m1: 1 + nu^2 <= 4 on [0, oo) is exactly [0, sqrt3]",
      sp.solveset(1 + nu**2 - 4 <= 0, nu, sp.Interval(0, sp.oo)) == sp.Interval(0, sp.sqrt(3)))

# ---------- m2: the case split in the proof of Thm (3) ----------
# case 1: 0 <= Im s < nu'|s|; h = 1/|Re s|, z = h s, Im z = Im s/|Re s|, |z| = |s|/|Re s|.
# With t := Im s/|s| in [0, nu'), Im z = t/sqrt(1-t^2) and |z| = 1/sqrt(1-t^2), increasing in t.
t, nup = sp.symbols('t nup', positive=True)
imz = t / sp.sqrt(1 - t**2); absz = 1 / sp.sqrt(1 - t**2)
check("m2: d/dt Im z > 0 and d/dt |z| > 0 on (0,1) (so the sup over case 1 is the value at t = nu')",
      sp.simplify(sp.diff(imz, t) - (1 - t**2)**sp.Rational(-3, 2)) == 0
      and sp.simplify(sp.diff(absz, t) - t * (1 - t**2)**sp.Rational(-3, 2)) == 0)
# sup Im z <= 2 nu'  <=>  sqrt(1-nu'^2) >= 1/2  <=>  nu' <= sqrt3/2 ; sup |z| <= 2 the same
check("m2: nu'/sqrt(1-nu'^2) <= 2 nu' on (0,1) exactly for nu' <= sqrt3/2",
      sp.solveset(sp.sqrt(1 - nup**2) - sp.Rational(1, 2) >= 0, nup, sp.Interval.open(0, 1))
      == sp.Interval.Lopen(0, sp.sqrt(3) / 2))
# the referee's exact counterexample, and its scaling to any |s| >= C0
s = sp.sqrt(1164) + 94 * sp.I
check("m2: |s|^2 = 10000 exactly", sp.expand(sp.re(s)**2 + sp.im(s)**2) == 10000)
check("m2: Im s = 94 < (19/20)|s| = 95 (case 'Otherwise' applies)", sp.Rational(94) < sp.Rational(19, 20) * 100)
z = s / sp.re(s)
check("m2: Im z = 94/sqrt1164 > 2 nu' = 19/10 (exact: 94^2 > (19/10)^2 1164)",
      sp.Rational(94)**2 > sp.Rational(19, 10)**2 * 1164 and sp.im(z) > sp.Rational(19, 10))
check("m2: |z|^2 = 10000/1164 > 4, and Im z > sqrt3 (outside the family under m1)",
      sp.Rational(10000, 1164) > 4 and sp.Rational(94)**2 > 3 * 1164)
lam = sp.symbols('lam', positive=True)
check("m2: the counterexample is invariant under s -> lam s (so it exists with |s| >= C0 for any C0)",
      sp.simplify((lam * s) / sp.re(lam * s) - z) == 0)
# every nu' in (sqrt3/2, 1) fails: take t in (sqrt3/2, nu'); then |z| = 1/sqrt(1-t^2) > 2 (exact samples)
ok = True
for k in range(1, 50):
    v = sp.sqrt(3) / 2 + (1 - sp.sqrt(3) / 2) * sp.Rational(k, 50)          # nu' in (sqrt3/2, 1)
    tt = sp.sqrt(3) / 2 + (v - sp.sqrt(3) / 2) / 2                         # t in (sqrt3/2, nu')
    ok &= bool(tt < v) and bool(sp.simplify(1 - tt**2) < sp.Rational(1, 4))
check("m2: for 49 values nu' in (sqrt3/2,1) some s of case 1 gives |z| > 2", ok)

# ---------- Ch 48, lem:rb-absorption (c) with nu' <= sqrt3/2 ----------
# C0 := h1^-1 (1-nu'^2)^(-1/2); case 1: h = 1/|Re s| < (1-nu'^2)^(-1/2)/|s| <= h1; the chain must hold at z = h s,
# which lies in z0 + i[0, 2 nu'] (inside |z| <= 2) iff nu' <= sqrt3/2; and the factor (1-nu'^2)^(-(1-d)/2) <= 2.
random.seed(5)
okA = okB = True
for _ in range(400):
    v = sp.Rational(random.randint(1, 866), 1000)                 # nu' in (0, 0.866] < sqrt3/2
    h1 = sp.Rational(random.randint(1, 100), 1000)
    C0 = 1 / (h1 * sp.sqrt(1 - v**2))
    R = C0 * (1 + sp.Rational(random.randint(0, 300), 100))       # |s| >= C0
    tt = v * sp.Rational(random.randint(0, 999), 1000)            # Im s/|s| < nu'
    ims, res = tt * R, R * sp.sqrt(1 - tt**2)
    h = 1 / res
    zim = ims / res
    okA &= bool(h < h1) and bool(zim <= 2 * v) and bool(1 + zim**2 <= 4)
    for d in (0, sp.Rational(1, 3), 1):
        okB &= bool((1 - v**2)**(-(1 - d) / 2) <= 2)
check("Ch 48 (c), 400 exact samples with nu' <= 0.866: h < h1, z in z0 + i[0, 2nu'], |z| <= 2", okA)
check("Ch 48 (c): with nu' <= sqrt3/2 the factor (1-nu'^2)^(-(1-delta)/2) <= 2 and C0 <= 2/h1", okB)
v = sp.Rational(19, 20); h1 = sp.Rational(1, 10)
C0 = 1 / (h1 * sp.sqrt(1 - v**2))
R = 2 * C0; tt = sp.Rational(94, 100)
zim = tt / sp.sqrt(1 - tt**2)
check("Ch 48 (c) as printed, nu' = 19/20: some |s| >= C0 in case 1 has Im z > sqrt3 and > 2 nu'",
      bool(R >= C0) and bool(tt < v) and bool(zim**2 > 3) and bool(zim > 2 * v))

# ---------- m3: Prop 6-7 consequence ----------
gm, gp, e, eta, ep = sp.symbols('gm gp e eta ep', real=True)
def dG(x, gm_, gp_):
    return sp.Min(1, sp.Max((gp_ - x) / (gp_ - gm_), 0))
# identity on [beta, beta'] with beta = gm + e, beta' = gp + e (any e > 0)
ok = True
random.seed(7)
for _ in range(300):
    a = sp.Rational(-random.randint(1, 50), 10); b = a + sp.Rational(random.randint(1, 50), 10)   # gm < gp
    ee = sp.Rational(random.randint(1, 120), 10)                                                    # any e > 0
    be, bp = a + ee, b + ee
    x = be + (bp - be) * sp.Rational(random.randint(0, 100), 100)
    ok &= ((bp - x) / (bp - be) == dG(x - ee, a, b))
check("m3: (beta'-eta)/(beta'-beta) = delta_Gamma(eta - eps) on [beta, beta'] for every eps > 0 (300 exact samples)", ok)
# the proof of Prop 6-7 uses beta > gm and beta' > gp only: with beta >= gp the estimate (6-11) is still derived.
# Show the hypothesis beta < gp fails exactly for eps >= gp - gm:
# the hypothesis beta < gp of Prop 6-7 fails for beta = gm + eps exactly when eps >= gp - gm (exact samples)
ok = True
for _ in range(200):
    a = sp.Rational(-random.randint(1, 50), 10); b = a + sp.Rational(random.randint(1, 50), 10)
    ee = sp.Rational(random.randint(1, 120), 10)
    ok &= ((a + ee < b) == (ee < b - a))
check("m3: beta = gm + eps < gp fails exactly for eps >= gp - gm (200 exact samples)", ok)
# alternative repair: the proof needs only gm < beta < beta' and beta' > gp; with beta := gm + eps' (eps' small) and
# beta' := gp + eps, the exponent (beta'-eta)/(beta'-beta) is at most delta_Gamma(eta - eps) on [gm+eps, gp+eps]
ok = True
for _ in range(300):
    a = sp.Rational(-random.randint(1, 50), 10); b = a + sp.Rational(random.randint(1, 50), 10)
    ee = (b - a) * sp.Rational(random.randint(100, 400), 100)          # eps >= gp - gm
    e1 = (b - a) * sp.Rational(random.randint(1, 99), 100)             # eps' in (0, gp - gm)
    be, bp = a + e1, b + ee
    x = a + ee + (b - a) * sp.Rational(random.randint(0, 100), 100)    # eta in [gm+eps, gp+eps]
    ok &= (be <= x <= bp) and (0 <= (bp - x) / (bp - be) <= dG(x - ee, a, b))
check("m3: for eps >= gp-gm, (6-11) with beta = gm+eps', beta' = gp+eps gives exponent <= delta_Gamma(eta-eps)", ok)
# monotonicity: delta_Gamma non-increasing, so the bound for eps implies the bound for every larger eps
ok = True
for _ in range(300):
    a = sp.Rational(-random.randint(1, 50), 10); b = a + sp.Rational(random.randint(1, 50), 10)
    x1 = sp.Rational(random.randint(-200, 200), 10); x2 = x1 + sp.Rational(random.randint(0, 100), 10)
    ok &= (dG(x2, a, b) <= dG(x1, a, b))
check("m3: delta_Gamma non-increasing (300 exact samples)", ok)

# ---------- n1: Lemma 6-0 (c), the change of h^-1 Im_h P from z0 to z0 + i b ----------
# finite-dimensional model: fibre inner product H (Hermitian positive), A^* := H^-1 A^dagger H;
# hT = tau1 Id + h T0 (tau1 real scalar: the principal part; T0 arbitrary), P(z) = h^2 P0 + h z T + z^2 g00 Id.
n = 3
def rnd(): return sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(-9, 9), 7) + sp.I * sp.Rational(random.randint(-9, 9), 5))
random.seed(11)
B = rnd(); H = B.H * B + sp.eye(n)
star = lambda A: H.inv() * A.H * H
Re_h = lambda A: (A + star(A)) / 2
Im_h = lambda A: (A - star(A)) / (2 * sp.I)
h, b, tau1, g00 = sp.Rational(1, 7), sp.Rational(2, 9), sp.Rational(-5, 3), sp.Rational(-4, 11)
P0, T0 = rnd(), rnd()
T = (tau1 * sp.eye(n) + h * T0) / h
for z0 in (1, -1):
    P = lambda zz: h**2 * P0 + h * zz * T + zz**2 * g00 * sp.eye(n)
    change = (Im_h(P(z0 + sp.I * b)) - Im_h(P(z0))) / h
    ImG = sp.im(sp.expand((z0 + sp.I * b) * tau1 + (z0 + sp.I * b)**2 * g00))     # Im G_z (scalar)
    extra = sp.simplify(change - ImG / h * sp.eye(n))
    check("n1 z0=%+d: change = h^-1 Im G_z Id + (Im z)(Re_h T - h^-1 tau1) exactly" % z0,
          sp.simplify(extra - b * (Re_h(T) - tau1 / h * sp.eye(n))) == sp.zeros(n))
    check("n1 z0=%+d: the extra term is not a multiple of Id for this T0" % z0,
          sp.simplify(extra - extra[0, 0] * sp.eye(n)) != sp.zeros(n))

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
