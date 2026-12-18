"""sec:tab-bg-seed partial-derivative bounds, sec:tab-bg-slice-iii, and sec:tab-bg-region-three-end,
in ball arithmetic (python-flint arb) with sympy-built expressions."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import math
import flint
from flint import arb
import sympy as sp
import bg4_seed as B   # reuses Phi_series, vhat, ser (runs bg4 checks on import)
from bgcommon import *
flint.ctx.prec = 200
def A(x):
    if isinstance(x, Fr): return arb(x.numerator) / x.denominator
    return arb(x)
def iv(lo, hi):
    lo, hi = A(lo), A(hi)
    return arb((lo + hi) / 2, ((hi - lo) / 2).upper()) if True else None
def hull(x, y):
    lo = min(float(x.lower()), float(y.lower())); hi = max(float(x.upper()), float(y.upper()))
    return lo, hi
r, P0, P1, P2, P3, P4, mu = sp.symbols("r P0 P1 P2 P3 P4 mu")
f1 = 1 - sp.Rational(3, 2) / r**2
a = f1 / 2
Psi0 = sp.log(P1) + sp.log(f1) - sp.log(1 - mu / P0**2)
def D(e):
    return sp.diff(e, r) + sp.diff(e, P0) * P1 + sp.diff(e, P1) * P2 + sp.diff(e, P2) * P3 + sp.diff(e, P3) * P4
Psi1 = a * D(Psi0)
Psi2 = a * D(Psi1)
mods = [{"log": lambda x: x.log(), "exp": lambda x: x.exp(), "sqrt": lambda x: x.sqrt()}]
args = (r, P0, P1, P2, P3, mu)
partials = []
for Pk in (Psi0, Psi1, Psi2):
    row = [sp.lambdify(args, sp.diff(Pk, v), modules=mods) for v in (P0, P1, P2, P3, mu)]
    partials.append(row)
fPsi = [sp.lambdify(args, Pk, modules=mods) for Pk in (Psi0, Psi1, Psi2)]
eps = [A(Fr("8.69e-7")), A(Fr("1.68e-6")), A(Fr("6.10e-6")), A(Fr("3.65e-5"))]
mu3box = iv(Fr("0.82211255682735") - Fr("4.08e-7"), Fr("0.82211255682735") + Fr("4.08e-7"))
def phibox(lo, hi):
    ball = iv(lo, hi)
    s = B.Phi_series(B.ser(ball)).coeffs()
    return [arb(s[j] * math.factorial(j)).union if False else s[j] * math.factorial(j) for j in range(4)], ball
def widen(x, e):
    return arb(x.mid(), (x.rad() + e).upper())
# --- partial derivative bounds over the seed intervals
rows, nxt = table_rows(section("sec:tab-bg-seed"))
rows2, _ = table_rows(nxt)
sup = [[0.0] * 5 for _ in range(3)]
NSUB = 40
for r2 in rows2:
    ra, rb = [Fr(x) for x in r2[0].strip("[]").split(",")]
    for p in range(NSUB):
        lo = ra + (rb - ra) * p / NSUB; hi = ra + (rb - ra) * (p + 1) / NSUB
        ph, ball = phibox(lo, hi)
        X = [widen(ph[j], eps[j]) for j in range(4)]
        for k in range(3):
            for v in range(5):
                val = abs(arb(partials[k][v](ball, X[0], X[1], X[2], X[3], mu3box)))
                sup[k][v] = max(sup[k][v], float(val.upper()))
probs = []
for k, r_ in enumerate(rows):
    pv = [float(num(x)) for x in r_[1:6]]
    print(r_[0], "computed sup:", ["%.4g" % x for x in sup[k]], "printed:", r_[1:6])
    for v in range(5):
        if sup[k][v] > pv[v] * (1 + 1e-9): probs.append(("partial", k, v, sup[k][v], pv[v]))
# --- slice in region III
t1, nxt = table_rows(section("sec:tab-bg-slice-iii"))
t2, _ = table_rows(nxt)
mu3 = iv(Fr("0.82211214"), Fr("0.82211297"))
for ra_, rb_ in zip(t1, t2):
    ra, rb = [Fr(x) for x in ra_[0].strip("[]").split(",")]
    # R range
    Ta = B.vh(str(ra)) + arb("0.68"); Tb = B.vh(str(rb)) + arb("0.68")
    pR = [Fr(x) for x in ra_[1].strip("[]").split(",")]
    okR = float(pR[0]) <= float(Ta.lower()) and float(pR[1]) >= float(Tb.upper()) and float(Ta.lower()) - float(pR[0]) < 2e-6 and float(pR[1]) - float(Tb.upper()) < 2e-6
    # psi, psi' enclosures by subdivision (the table's rows are one box each)
    lo0 = hi0 = lo1 = hi1 = None
    for p in range(NSUB):
        lo = ra + (rb - ra) * p / NSUB; hi = ra + (rb - ra) * (p + 1) / NSUB
        ph, ball = phibox(lo, hi)
        X = [widen(ph[j], eps[j]) for j in range(4)]
        p0 = fPsi[0](ball, X[0], X[1], X[2], X[3], mu3); p1 = fPsi[1](ball, X[0], X[1], X[2], X[3], mu3)
        lo0 = min(lo0, float(p0.lower())) if lo0 is not None else float(p0.lower()); hi0 = max(hi0, float(p0.upper())) if hi0 is not None else float(p0.upper())
        lo1 = min(lo1, float(p1.lower())) if lo1 is not None else float(p1.lower()); hi1 = max(hi1, float(p1.upper())) if hi1 is not None else float(p1.upper())
    pps = [float(num(x)) for x in ra_[2].strip("[]").split(",")]
    pp1 = [float(num(x)) for x in ra_[3].strip("[]").split(",")]
    okpsi = pps[0] <= lo0 and pps[1] >= hi0 and pp1[0] <= lo1 and pp1[1] >= hi1
    # second table from the printed first-table enclosures
    R = iv(pR[0], pR[1]); ps = iv(Fr(ra_[2].strip("[]").split(",")[0].replace("\u2212", "-")), Fr(ra_[2].strip("[]").split(",")[1].replace("\u2212", "-")))
    p1 = iv(Fr(ra_[3].strip("[]").split(",")[0]), Fr(ra_[3].strip("[]").split(",")[1]))
    q = ps.exp(); f = 1 - mu3 / R**2
    qf = q * f
    Nk = (mu3 * q / R**3) * (qf - 3) - p1
    kk = 3 * Nk * (1 - qf) / (q * R * (2 - qf) ** 2)
    pqf = [float(num(x)) for x in rb_[1].strip("[]").split(",")]
    pN = [float(num(x)) for x in rb_[2].strip("[]").split(",")]
    pk = float(num(rb_[3]))
    okq = pqf[0] <= float(qf.lower()) + 1e-12 and pqf[1] >= float(qf.upper()) - 1e-12
    okN = pN[0] <= float(Nk.lower()) + 1e-12 and pN[1] >= float(Nk.upper()) - 1e-12
    okk = pk >= float(kk.upper()) - 1e-12
    print(ra_[0], "R[%.6f,%.6f] psi[%.4f,%.4f] psi'[%.5f,%.5f] qf[%.4g,%.4g] N[%.4g,%.4g] kK<=%.4g" % (
        float(Ta.lower()), float(Tb.upper()), lo0, hi0, lo1, hi1, float(qf.lower()), float(qf.upper()), float(Nk.lower()), float(Nk.upper()), float(kk.upper())),
        "OK" if okR and okpsi and okq and okN and okk else ("CHECK", okR, okpsi, okq, okN, okk))
    if not (okR and okpsi and okq and okN and okk): probs.append(("slice3", ra_[0], okR, okpsi, okq, okN, okk))
# The end-of-region-III table is checked in bg6_r3end_iv.py with endpoint interval arithmetic (the rule of
# lem:bg-tools (d)); arb balls overestimate products by the radius products and are not used for it.
print("PROBLEMS:", probs)
