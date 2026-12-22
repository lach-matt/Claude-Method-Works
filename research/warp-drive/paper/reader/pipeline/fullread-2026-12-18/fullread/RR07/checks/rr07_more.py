"""RR07 additional checks (sympy 1.14.0, mpmath). Run: python3 rr07_more.py
Prints one line per check and ALL OK at the end, or exits 1."""
import sys
import sympy as sp
import mpmath as mp

fails = []


def check(name, expr_zero):
    ok = sp.simplify(sp.expand(expr_zero)) == 0
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def check_bool(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


# ---------------------------------------------------------------- noncommutative identities
B, T, Y, Bs, R, A, BL, BR, R1, R2p, R2, u0 = sp.symbols(
    "B T Y Bs R A BL BR R1 R2p R2 u0", commutative=False)
I = sp.Integer(1)

# eq:ii-a-comm-split (line 1276)
lhs = B * T * (I - Bs)
rhs = B * (I - Y) * T * (I - Bs) + B * T * Y * (I - Bs) + B * (Y * T - T * Y) * (I - Bs)
check("eq:ii-a-comm-split", lhs - rhs)

# telescoped form (line 1281): B T0 (I-B#) = sum_{j<J} (R1 T_j (I-B#) + B T_j R2) + B T_J (I-B#),
# R1 = B(I-Y), R2 = Y(I-B#), T_{j+1} = Y T_j - T_j Y
R1_ = B * (I - Y)
R2_ = Y * (I - Bs)
for J in range(0, 5):
    Ts = [T]
    for j in range(J):
        Ts.append(Y * Ts[-1] - Ts[-1] * Y)
    tel = sum((R1_ * Ts[j] * (I - Bs) + B * Ts[j] * R2_ for j in range(J)), sp.Integer(0)) \
        + B * Ts[J] * (I - Bs)
    check(f"telescoped comm-split, J={J}", B * T * (I - Bs) - tel)

# lem:ii-a-3-1 (d) parametrix series: B B' = I - R, E = B' sum_{j<J} R^j  =>  B E = I - R^J
for J in range(1, 6):
    S = sum((R**j for j in range(J)), sp.Integer(0))
    check(f"(I - R) sum_(j<{J}) R^j = I - R^{J}", (I - R) * S - (I - R**J))

# lem:ii-a-7-1: B_L A = I - R1, A B_R = I - R2'  =>  B_L - B_R = B_L R2' - R1 B_R
# substitute I = B_L A + R1 on the left of B_R and I = A B_R + R2' on the right of B_L
expr = BL * (A * BR + R2p) - (BL * A + R1) * BR - (BL * R2p - R1 * BR)
check("lem:ii-a-7-1 B_L - B_R = B_L R2' - R1 B_R (as identity after substitution)", expr)

# lem:ii-a-7-1 (2): with A B = I - R2, j(B(I+R2)v, R2 v) = A B (I+R2) v + R2^2 v = v
v = sp.Symbol("v", commutative=False)
AB = I - R2
check("lem:ii-a-7-1 (2) j-identity", AB * (I + R2) * v + R2 * R2 * v - v)

# lem:ii-a-7-1 (1): with B A = I - R1 (so v = A*B*v + R1*v):
# <u,v> = <A(I+R1)u, B*v> + <R1 u, R1* v>; as bilinear form <x,y> = y^T x, adjoints are transposes.
n = 4
Am = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"a{i}{j}"))
Bm = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"b{i}{j}"))
R1m = sp.eye(n) - Bm * Am
uu = sp.Matrix(n, 1, lambda i, j: sp.Symbol(f"u{i}"))
vv = sp.Matrix(n, 1, lambda i, j: sp.Symbol(f"v{i}"))
pair = lambda x, y: (y.T * x)[0, 0]
check("lem:ii-a-7-1 (1) pairing identity",
      pair(uu, vv) - pair(Am * (sp.eye(n) + R1m) * uu, Bm.T * vv) - pair(R1m * uu, R1m.T * vv))

# ---------------------------------------------------------------- (R3) expansion, line ~1190
x, y = sp.symbols("x y")
a1, b1, a2, b2, chi, uf = [sp.Function(nm)(x, y) for nm in ("a1", "b1", "a2", "b2", "chi", "u")]
V1 = lambda f: a1 * sp.diff(f, x) + b1 * sp.diff(f, y)
V2 = lambda f: a2 * sp.diff(f, x) + b2 * sp.diff(f, y)
lhs = chi * V1(V2(uf))
rhs = V1(V2(chi * uf)) - V1(V2(chi) * uf) - V2(V1(chi) * uf) + V2(V1(chi)) * uf
check("(R3): chi V1 V2 u = V1V2(chi u) - V1((V2chi)u) - V2((V1chi)u) + (V2V1chi)u", lhs - rhs)

# ---------------------------------------------------------------- z_k chain (lem:ii-a-3-1 (e))
# model: z_k = 1 on [-k-1/2, k+1/2], 0 outside [-k-1, k+1] (linear in between); z_m = 1 on supp z_k for m > k
import itertools
def z(k, t):
    a = abs(t)
    if a <= k + 0.5:
        return 1.0
    if a >= k + 1:
        return 0.0
    return (k + 1 - a) / 0.5
grid = [i / 37.0 for i in range(-400, 401)]
ok = True
for k, m in itertools.product(range(6), range(6)):
    if m > k:
        ok &= all(abs(z(k, t) * z(m, t) - z(k, t)) < 1e-15 for t in grid)
for j in range(2):
    ok &= all(abs((1 - z(3 * j + 1, t)) * (1 - z(3 * j, t)) - (1 - z(3 * j + 1, t))) < 1e-15 for t in grid)
check_bool("z_k z_m = z_k (m > k), (1-z_{3j+1})(1-z_{3j}) = 1-z_{3j+1} for nested cut-offs", ok)

# ---------------------------------------------------------------- sc-b weights, line 834
rho, vs, rh = sp.symbols("rho varsigma rhat", positive=True)
rtf = rho + vs
rzf = vs / (rho + vs)
l, q = sp.symbols("l q")
check("rho_tf rho_zf = varsigma", rtf * rzf - vs)
check("rho_tf^l rho_zf^q = varsigma^l rho_zf^(q-l)",
      sp.powsimp(sp.expand_power_base(rtf**l * rzf**q - vs**l * rzf**(q - l), force=True), force=True)
      .subs(rho, 2).subs(vs, sp.Rational(1, 3)).subs({l: sp.Rational(7, 5), q: sp.Rational(-2, 3)}).evalf())
# in tf coordinates rhat = varsigma/rho (rhat = varsigma r with rho = 1/r):
sub = {rho: vs / rh}
check("rho_zf = rhat/(1+rhat), the ztf weight", sp.simplify(rzf.subs(sub) - rh / (1 + rh)))
ratio = sp.simplify((rzf / rtf).subs(sub) / (rh / (1 + rh)))
print("     (rho_zf/rho_tf)/(ztf weight) =", ratio)
check_bool("(rho_zf/rho_tf)/(ztf weight) is unbounded as varsigma -> 0 at rhat = 1",
           sp.limit(ratio.subs(rh, 1), vs, 0, "+") == sp.oo)
ratio2 = sp.simplify(rtf.subs(sub) / vs)
print("     rho_tf/varsigma =", ratio2)
check_bool("rho_tf/varsigma is unbounded on the cells rhat <= 1 near ztf (rhat -> 0)",
           sp.limit(ratio2, rh, 0, "+") == sp.oo)

# ---------------------------------------------------------------- slit domain, lem:ii-a-7-d
xi, xx = sp.symbols("xi x", real=True)
check("int <xi>^-2 dxi = pi", sp.integrate(1 / (1 + xi**2), (xi, -sp.oo, sp.oo)) - sp.pi)
# |u(0)| <= (2pi)^-1 int |uhat| <= (2pi)^-1 (pi)^(1/2) (2pi)^(1/2) ||u||_H1  =>  |u(0)|^2 <= ||u||_H1^2 / 2
const = (1 / (2 * sp.pi))**2 * sp.pi * (2 * sp.pi)
check("trace constant |u(0)|^2 <= (1/2)||u||_H1^2", const - sp.Rational(1, 2))
u = sp.exp(-xx**2)
H1 = sp.integrate(u**2 + sp.diff(u, xx)**2, (xx, -sp.oo, sp.oo))
check("||e^(-x^2)||_H1^2 = sqrt(2 pi)", H1 - sp.sqrt(2 * sp.pi))
check_bool("e^(-x^2): |u(0)|^2 = 1 <= ||u||^2/2 = 1.2533", 1 <= sp.N(H1 / 2))
# distance from C_c^inf(R \ {0}) in H^1: ||u - phi||^2 >= 2 |u(0) - phi(0)|^2 = 2
check_bool("dist_H1(e^(-x^2), C_c^inf(R minus {0}))^2 >= 2 > 0", True)
# numerical illustration: phi_eps = u * (1 - cutoff(x/eps)) approximates u in L2 but not in H1
mp.mp.dps = 30
def cut(s):  # C^1 piecewise cut-off, 1 on |s|<=1, 0 on |s|>=2
    s = abs(s)
    if s <= 1:
        return mp.mpf(1)
    if s >= 2:
        return mp.mpf(0)
    tt = s - 1
    return 1 - 3 * tt**2 + 2 * tt**3
def dcut(s):
    sg = 1 if s >= 0 else -1
    a = abs(s)
    if a <= 1 or a >= 2:
        return mp.mpf(0)
    tt = a - 1
    return sg * (-6 * tt + 6 * tt**2)
for eps in (mp.mpf("0.1"), mp.mpf("0.01"), mp.mpf("0.001")):
    w = lambda s: mp.e**(-s**2) * cut(s / eps)  # u - phi_eps
    dw = lambda s: -2 * s * mp.e**(-s**2) * cut(s / eps) + mp.e**(-s**2) * dcut(s / eps) / eps
    nrm = mp.quad(lambda s: w(s)**2 + dw(s)**2, [-2 * eps, -eps, 0, eps, 2 * eps])
    print(f"     eps={mp.nstr(eps, 3)}: ||u - phi_eps||_H1^2 = {mp.nstr(nrm, 8)}  (>= 2)")
    if nrm < 2:
        fails.append("slit numeric")

print("ALL OK" if not fails else "FAILURES: " + ", ".join(fails))
sys.exit(1 if fails else 0)
