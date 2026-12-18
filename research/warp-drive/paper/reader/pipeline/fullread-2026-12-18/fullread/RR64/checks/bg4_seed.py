"""prop:bg-seed, prop:bg-region-three-end (a) and sec:tab-bg-seed: point evaluations, the Taylor and
rest columns (Taylor coefficients of e~_k by ball power series, python-flint arb_series), the totals,
Delta_k, and the partial-derivative bounds (sympy derivatives evaluated in ball arithmetic on a finer
subdivision of each interval)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import flint
from flint import arb, arb_series
import sympy as sp
from bgcommon import *
flint.ctx.prec = 200
NS = 14
def A(x):
    if isinstance(x, Fr): return arb(x.numerator) / x.denominator
    return arb(x)
probs = []
C = ray_coeffs()
Ck = [A(sum(C[j][k] for j in range(25))) for k in range(13)]
# exact mu3~ (from the R-hat data)
segs = rhat_segments()
S = Fr("2.067575")
for a, b, d, q in segs:
    h = (b - a) / 2
    S -= (h / 2) * sum(2 * qn / (n + 1) for n, qn in enumerate(q) if n % 2 == 0)
a, b, d, q = segs[-1]; h = (b - a) / 2
Ru2 = sum(q); Rpu2 = q[1] / h
mu3t = A(Ru2 ** 2 + 4 * Rpu2 * S)
mus = A(Fr("0.8221111759474543"))
print("|mu3~ - mu_s| =", (mu3t - mus).str(6))
c = [Fr(x) for x in ["-0.25734075580969945", "0.11720807953605501", "-0.032306921548756716",
                    "0.005975740440748802", "-0.0006828865263100425", "0.000036266230280898565"]]
sq = arb(Fr(3, 2).numerator / arb(2)).sqrt() if False else (arb(3) / 2).sqrt()

def ser(x0, n=NS):
    return arb_series([x0, 1], prec=n)
def const(v, n=NS):
    return arb_series([v], prec=n)
def Phi_series(rho):
    y = (rho - const(arb("2.88"))) / arb("0.56")
    T0, T1 = const(arb(1)), y
    s = T0 * Ck[0] + T1 * Ck[1]
    for k in range(2, 13):
        T0, T1 = T1, 2 * y * T1 - T0
        s += T1 * Ck[k]
    return s
def F(rho):
    return 2 * rho + sq * ((rho - sq) / (rho + sq)).log()
F2321 = None
def vhat(rho):
    global F2321
    if F2321 is None:
        F2321 = (2 * arb("2.321") + sq * ((arb("2.321") - sq) / (arb("2.321") + sq)).log())
    return F(rho) - F2321
def poly_ser(coef, x):
    s = const(arb(0))
    for cc in reversed(coef):
        s = s * x + A(cc)
    return s
def deriv_coef(coef, k):
    for _ in range(k):
        coef = [n * coef[n] for n in range(1, len(coef))]
    return coef
def etilde(rho0):
    rho = ser(rho0)
    Ph = Phi_series(rho)
    Ph1 = Ph.derivative()
    f1 = 1 - 3 / (2 * rho * rho)
    aa = f1 / 2
    f3 = 1 - mu3t / (Ph * Ph)
    # truncate lengths consistently
    Psi0 = Ph1.log() + f1.log() - f3.log()
    Psi1 = aa * Psi0.derivative()
    Psi2 = aa * Psi1.derivative()
    v = vhat(rho)
    out = []
    for k, Pk in enumerate((Psi0, Psi1, Psi2)):
        out.append(poly_ser(deriv_coef(c, k), v) - Pk)
    return out
def pointval(rho0):
    return [e.coeffs()[0] for e in etilde(arb(rho0))]
# --- point claims
def vh(x): return vhat(ser(arb(x))).coeffs()[0]
def Phi(x): return Phi_series(ser(arb(x))).coeffs()[0]
e0 = arb("8.69e-7")
for x, claim in (("2.77362", "g>=1.89e-5"), ("2.77364", "g<=-1.27e-5"), ("2.773631", ">=1.3949e-6"), ("2.7736325", "<=-1.1149e-6")):
    g = Phi(x) - vh(x) - arb("0.68")
    print("rho=%s Phi~-vhat-0.68 = %s  (-eps0: %s, +eps0: %s) claim %s" % (x, g.str(8), (g - e0).str(6), (g + e0).str(6), claim))
for x in ("2.77362", "2.77364", "2.773631", "2.7736325", "2.7734", "2.7735", "2.3282"):
    print("vhat(%s)+0.68 = %s ; vhat = %s" % (x, (vh(x) + arb("0.68")).str(10), vh(x).str(10)))
# Phi~ derivatives at rho_m
s = Phi_series(ser(arb("2.77355"))).coeffs()
import math
print("Phi~^(j)(2.77355):", [(s[j] * math.factorial(j)).str(12) for j in range(4)])
print("printed: 1.8613729013 0.8111250646 0.2026504300 -0.2475621243")
# sup|Phi~''''| by Chebyshev sum of 4th derivative coefficients
def cheb_deriv(cf, scale):
    n = len(cf) - 1; d = [arb(0)] * (n + 2)
    for k in range(n, 0, -1):
        d[k - 1] = d[k + 1] + 2 * k * cf[k]
    d[0] = d[0] / 2
    return [x * scale for x in d[:n]]
cf = Ck
for _ in range(4): cf = cheb_deriv(cf, 1 / arb("0.56"))
print("Chebyshev sum of Phi~'''' =", sum((abs(x) for x in cf), arb(0)).str(8), "(printed <= 0.3182)")
# --- the seed table
rows, nxt = table_rows(section("sec:tab-bg-seed"))
rows2, _ = table_rows(nxt)
eps = [arb("8.69e-7"), arb("1.68e-6"), arb("6.10e-6"), arb("3.65e-5")]
Dk = []
for r in rows:
    pv = [float(num(x)) for x in r[1:7]]
    D = sum(pv[j] * float(eps[j].mid()) for j in range(4)) + pv[4] * 4.07e-7
    Dk.append(D)
    print(r[0], "Delta_k = %.4g printed %s" % (D, r[6]))
    if not (pv[5] >= D and pv[5] <= D * 1.01): probs.append(("Delta", r[0]))
for r in rows2:
    ra, rb = [Fr(x) for x in r[0].strip("[]").split(",")]
    m = (ra + rb) / 2; hh = (rb - ra) / 2
    es = etilde(A(m))
    tay = [sum((abs(e.coeffs()[n]) * A(hh) ** n for n in range(6)), arb(0)) for e in es]
    # rest: c_6 on twenty parts
    rest = [arb(0)] * 3
    for p in range(20):
        lo = ra + (rb - ra) * p / 20; hi = ra + (rb - ra) * (p + 1) / 20
        ball = arb(A((lo + hi) / 2).mid(), float((hi - lo) / 2) * 1.0000001)
        ee = etilde(ball)
        for k in range(3):
            v = abs(ee[k].coeffs()[6]) * A(hh) ** 6
            if v.upper() > rest[k].upper(): rest[k] = arb(v.upper())
    pt = [float(num(x)) for x in r[1:4]]; ptot = [float(num(x)) for x in r[4:7]]
    out = []
    for k in range(3):
        T = float(tay[k].upper()); R = float(rest[k].upper())
        tot_need = pt[k] + 2e-10 + Dk[k]
        ok = pt[k] >= T and pt[k] <= T * 1.001 + 1e-12 and R <= 2e-10 and ptot[k] >= tot_need * (1 - 1e-12) and ptot[k] <= tot_need * 1.002
        out.append("k%d T=%.4g rest=%.2g need=%.4g %s" % (k, T, R, tot_need, "ok" if ok else "CHECK"))
        if not ok: probs.append(("seed", r[0], k, T, R, tot_need, pt[k], ptot[k]))
    print(r[0], "; ".join(out))
# sampled |e_k| (not a bound, a consistency check that the totals are not too small)
mx = [0, 0, 0]
for i in range(0, 4454):
    x = Fr("2.3282") + Fr(i, 10000)
    if x > Fr("2.7735"): break
    v = pointval(A(x))
    for k in range(3): mx[k] = max(mx[k], abs(float(v[k].mid())))
print("sampled max |e~_k| (step 1e-4):", mx)
print("PROBLEMS:", probs)
