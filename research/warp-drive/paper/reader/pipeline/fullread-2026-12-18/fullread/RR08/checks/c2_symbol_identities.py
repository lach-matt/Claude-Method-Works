#!/usr/bin/env python3
"""RR08 check 2: the symbol computations of Ch 14 (file 23-s04-compactified.md), redone in sympy.

  (1) eq:ii-a1-2-1    V(rho^(-2k) phi_eps^2) = rho^(-2k) phi_eps^2 (-2(k - kappa theta_eps) rho^-1 V rho - 2 (V k) log rho).
  (2) lem:ii-a1-2-3   rho d_rho tau_t = K t rho^-1 (1 + t rho^-1)^-1 tau_t; and 1 - (1+x)^(-K) <= min(1, Kx) <= K x^delta.
  (3) lem:ii-a1-2-5   the integrals int_0^oo s^(-+1/2) (s + a)^(-k-1) ds = C_k a^(-+1/2 - k), k = 1..5;
                      the counterexample: d_x^2 (c + A f(x A^nu))^(1/2) at x = 0 equals c^(-1/2) A^(1 + 2 nu) for f = y^2;
                      and its tau-derivative stays bounded through y f'(y).
  (4) prop:ii-a1-5-3  H_f(a^2) along the flow (H_f z = 1, H_f psi_y = 0) with Q_eps as printed;
                      mu H_f(a^2) = -b^2 - b_e^2 + e^2 where chi_inf = 1 and Q~ = Q; a = z b exactly; mu rho^(-2k) = rho^(-2s);
                      b_0^(-1) = rho^s e^(C_z z) Q~^(-1/2) on U'; d_z(chi_s^2) = (2/delta)(-psi psi')(-z/delta);
                      the rescaling (2^(-1/2) b, 2^(1/2) z) keeps a = z b and turns -(1/2)|Bw|^2 into -|B'w|^2;
                      the absorption 4 C_I (C_L^2 + 1)/C_z <= 1/2 leaves -(1/2)|Bw|^2.
"""
import sympy as sp
from fractions import Fraction

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


# ------------------------------------------------------------------ (1) eq:ii-a1-2-1
t = sp.symbols("t", real=True)
eps, kap = sp.symbols("epsilon kappa", positive=True)
rho = sp.Function("rho", positive=True)(t)
k = sp.Function("k", real=True)(t)
phi = (1 + eps / rho) ** (-kap)
theta = (eps / rho) / (1 + eps / rho)
lhs = sp.diff(rho ** (-2 * k) * phi ** 2, t)
rhs = rho ** (-2 * k) * phi ** 2 * (-2 * (k - kap * theta) * sp.diff(rho, t) / rho - 2 * sp.diff(k, t) * sp.log(rho))
check("(1) eq:ii-a1-2-1", sp.simplify(sp.expand(lhs / (rho ** (-2 * k) * phi ** 2)) - sp.expand(rhs / (rho ** (-2 * k) * phi ** 2))) == 0)

# ------------------------------------------------------------------ (2) lem:ii-a1-2-3
r, tt, K = sp.symbols("r t K", positive=True)
tau = (1 + tt / r) ** (-K)
check("(2a) rho d_rho tau_t = K t rho^-1 (1 + t rho^-1)^-1 tau_t",
      sp.simplify(r * sp.diff(tau, r) - K * tt / r / (1 + tt / r) * tau) == 0)
# 1 - (1+x)^-K <= min(1, Kx) <= K x^delta on an exact grid (x > 0, K >= 1 integer, delta in (0,1])
bad = 0
for Ki in range(1, 7):
    for num in range(1, 400):
        xq = Fraction(num, 40)                     # x in (0, 10)
        one_minus = 1 - 1 / (1 + xq) ** Ki         # exact
        m = min(Fraction(1), Ki * xq)
        if not (0 <= one_minus <= m):
            bad += 1
        for dl in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
            # m <= K x^delta  <=>  (m/K)^(1/delta) <= x ; delta = p/q: (m/K)^q <= x^p
            p, q = dl.numerator, dl.denominator
            if not ((m / Ki) ** q <= xq ** p):
                bad += 1
check("(2b) 1-(1+x)^-K <= min(1,Kx) <= K x^delta on the exact grid", bad == 0)

# ------------------------------------------------------------------ (3) lem:ii-a1-2-5
s, a = sp.symbols("s a", positive=True)
for kk in range(1, 6):
    for sign in (-1, 1):
        I = sp.integrate(s ** sp.Rational(sign, 2) * (s + a) ** (-kk - 1), (s, 0, sp.oo))
        ratio = sp.simplify(I / a ** (sp.Rational(sign, 2) - kk))
        check(f"(3a) int s^({sign}/2)(s+a)^(-{kk}-1) = C a^({sign}/2-{kk}), C = {ratio}",
              ratio.free_symbols == set() and ratio > 0)
xv, c, A, nu = sp.symbols("x c A nu", positive=True)
Q = c + A * (xv * A ** nu) ** 2          # f(y) = y^2 near 0
d2 = sp.diff(sp.sqrt(Q), xv, 2).subs(xv, 0)
check("(3b) d_x^2 Q^(1/2) at x = 0 is c^(-1/2) A^(1+2nu)", sp.simplify(d2 - c ** sp.Rational(-1, 2) * A ** (1 + 2 * nu)) == 0)
# tau-derivative of lambda = A f(x A^nu), A = A(tau): A' f + nu A' (y f'(y)), y = x A^nu  -> bounded when f, y f' are
Af = sp.Function("A")(t)
fF = sp.Function("f")
lam = Af * fF(xv * Af ** nu)
yv = xv * Af ** nu
expr = sp.diff(lam, t) - (sp.diff(Af, t) * fF(yv) + nu * sp.diff(Af, t) * yv * sp.Subs(sp.diff(fF(sp.Symbol('w')), sp.Symbol('w')), sp.Symbol('w'), yv).doit())
check("(3c) d_tau(A f(x A^nu)) = A' f(y) + nu A' y f'(y)", sp.simplify(expr.doit()) == 0)

# ------------------------------------------------------------------ (4) prop:ii-a1-5-3, along the flow of H_f
# parametrize an integral curve of H_f by t: z = z0 + t, y fixed (H_f psi_y = 0); rho, k, chi_s, chi_e functions.
z0, Cz, m = sp.symbols("z0 C_z m", real=True)
zt = z0 + t
psiy = sp.Symbol("psi_y", positive=True)
chis = sp.Function("chi_s")(zt)
chie = sp.Function("chi_e")(zt)
kk = sp.Function("k", real=True)(t)
th = (eps / rho) / (1 + eps / rho)
acheck = rho ** (-kk) * phi * sp.exp(-Cz * zt) * chis * chie * psiy        # chi_inf = 1
Hf_a2 = sp.diff(acheck ** 2, t)
k_eps = kk - kap * th
Qeps = 2 * Cz + 2 * k_eps * sp.diff(rho, t) / rho + 2 * sp.diff(kk, t) * sp.log(rho)
dz = lambda g: sp.diff(g, t)            # d/dz along the curve (z = z0 + t)
printed = rho ** (-2 * kk) * phi ** 2 * psiy ** 2 * sp.exp(-2 * Cz * zt) * (
    -chis ** 2 * chie ** 2 * Qeps + chie ** 2 * dz(chis ** 2) + chis ** 2 * dz(chie ** 2))
check("(4a) H_f(a^2) as printed, with Q_eps and k_eps = k - kappa theta_eps", sp.simplify(sp.expand(Hf_a2 - printed)) == 0)

# symbols b, b_e, e, z with Q~ = Q on the supports, chi_inf = 1
mu = sp.Symbol("mu", positive=True)
Qt = sp.Symbol("Qt", positive=True)
Dchis2 = sp.Symbol("Dchis2", nonnegative=True)       # d_z(chi_s^2) >= 0
mDchie2 = sp.Symbol("mDchie2", nonnegative=True)     # -d_z(chi_e^2) >= 0
R0, ph, ez, cs, ce = sp.symbols("R0 ph ez cs ce", positive=True)   # rho^-k, phi, e^(-C_z z), chi_s, chi_e
b = sp.sqrt(mu) * R0 * ph * psiy * ez * cs * ce * sp.sqrt(Qt)
be = sp.sqrt(mu) * R0 * ph * psiy * ez * cs * sp.sqrt(mDchie2)
e_ = sp.sqrt(mu) * R0 * ph * psiy * ez * ce * sp.sqrt(Dchis2)
zz = 1 / (sp.sqrt(mu) * sp.sqrt(Qt))
acheck_s = R0 * ph * ez * cs * ce * psiy
Hf_s = R0 ** 2 * ph ** 2 * psiy ** 2 * ez ** 2 * (-cs ** 2 * ce ** 2 * Qt + ce ** 2 * Dchis2 + cs ** 2 * (-mDchie2))
check("(4b) mu H_f(a^2) = -b^2 - b_e^2 + e^2", sp.simplify(mu * Hf_s - (-b ** 2 - be ** 2 + e_ ** 2)) == 0)
check("(4c) a = z b exactly", sp.simplify(zz * b - acheck_s) == 0)
# mu = rho^(-(m-1)) (s H_l = mu H_f, H = rho^(m-1) H_l), k = s - (m-1)/2  =>  mu rho^(-2k) = rho^(-2s)
rr, sS = sp.symbols("rr sS", positive=True)
muv = rr ** (-(m - 1))
kv = sS - (m - 1) / 2
check("(4d) mu rho^(-2k) = rho^(-2s)", sp.simplify(muv * rr ** (-2 * kv) - rr ** (-2 * sS)) == 0)
# b_0^(-1) on U' (phi = psi_y = chi_s = chi_e = 1): rho^s e^(C_z z) Q~^(-1/2)
zs = sp.Symbol("zs", real=True)
b0 = sp.sqrt(muv) * rr ** (-kv) * sp.exp(-Cz * zs) * sp.sqrt(Qt)
check("(4e) b_0^(-1) = rho^s e^(C_z z) Q~^(-1/2) on U'", sp.simplify(1 / b0 - rr ** sS * sp.exp(Cz * zs) / sp.sqrt(Qt)) == 0)
# d_z(chi_s^2) with chi_s(z) = psi(-z/delta) for z <= 0
dl = sp.Symbol("delta", positive=True)
psi = sp.Function("psi")
zz2 = sp.Symbol("z", real=True)
lhs = sp.diff(psi(-zz2 / dl) ** 2, zz2)
w = sp.Symbol("w")
rhs = (2 / dl) * (-psi(w) * sp.diff(psi(w), w)).subs(w, -zz2 / dl)
check("(4f) d_z(chi_s^2) = (2/delta)(-psi psi')(-z/delta)", sp.simplify(lhs - rhs.doit()) == 0)
lhs = sp.diff(psi((zz2 - sp.Symbol('T')) / dl) ** 2, zz2)
rhs = (2 / dl) * (psi(w) * sp.diff(psi(w), w)).subs(w, (zz2 - sp.Symbol('T')) / dl)
check("(4g) -d_z(chi_e^2) = (2/delta)(-psi psi')((z-T)/delta) >= 0 as psi' <= 0 on [0, oo)",
      sp.simplify(lhs - rhs.doit()) == 0)
# rescaling and absorption
B2, E2, W2, CI, CL, CzS = sp.symbols("B2 E2 W2 C_I C_L C_zS", positive=True)
check("(4h) (2^(1/2) z)(2^(-1/2) b) = z b", sp.simplify((sp.sqrt(2) * zz) * (b / sp.sqrt(2)) - zz * b) == 0)
check("(4i) -(1/2)|Bw|^2 = -|2^(-1/2)Bw|^2", sp.simplify(-sp.Rational(1, 2) * B2 - (-(1 / sp.sqrt(2)) ** 2 * B2)) == 0)
# with 2 C_I * |A w|^2 and |A w|^2 <= 2 (C_L^2+1)/C_z |Bw|^2 + ..., C_z chosen so that 4 C_I (C_L^2+1)/C_z = 1/2:
Czv = 8 * CI * (CL ** 2 + 1)
coeffB = -1 + 2 * CI * (2 * (CL ** 2 + 1) / Czv)
check("(4j) the absorption leaves the coefficient -1/2 of |Bw|^2", sp.simplify(coeffB + sp.Rational(1, 2)) == 0)

print("ALL PASS" if ok else "SOME FAILED")
