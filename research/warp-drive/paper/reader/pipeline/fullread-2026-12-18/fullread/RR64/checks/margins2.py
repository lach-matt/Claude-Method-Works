"""sec:table-sigma0 and sec:table-sigma-bent: full recomputation of every column from the shell table
and the bump (mpmath, 40 digits; the bend by quadrature of the bump), and the cell claims of
thm:margins-hyperbolic."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import mpmath as mp
from bgcommon import *
mp.mp.dps = 40
probs = []
F = lambda x: mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.mpf(x)
def rnd(x, d): return Fr(int(mp.nint(x * 10**d)), 10**d)
def rup(x, d): return Fr(int(mp.ceil(x * 10**d - mp.mpf("1e-30"))), 10**d)
def rdn(x, d): return Fr(int(mp.floor(x * 10**d + mp.mpf("1e-30"))), 10**d)
def beta(y):
    y = mp.mpf(y)
    if abs(y) >= 1: return mp.mpf(0)
    return mp.e ** (1 - 1 / (1 - y * y))
def d2beta(y):
    y = mp.mpf(y)
    if abs(y) >= 1: return mp.mpf(0)
    z = 1 / (1 - y * y); return 2 * z * z * (2 * z * z - 6 * z + 3) * beta(y)
K = mp.quad(beta, [-1, 0, 1])
def Cb(y):
    y = mp.mpf(y)
    if y <= -1: return mp.mpf(0)
    if y >= 1: return K
    return mp.quad(beta, [-1, y])
def Db(y):
    y = mp.mpf(y)
    if y <= -1: return mp.mpf(0)
    if y >= 1: return y * K
    return mp.quad(lambda s: (y - s) * beta(s), [-1, y])
l1, l2 = mp.mpf(432) / 671, mp.mpf(50) / 183
LOBES = [(mp.mpf(22) / 5, mp.mpf(3) / 10, mp.mpf(1)), (mp.mpf(151) / 40, mp.mpf(11) / 40, -l1), (mp.mpf(53) / 10, mp.mpf(9) / 20, -l2)]
def phi(R, k):
    s = mp.mpf(0)
    for c, h, e in LOBES:
        y = (R - c) / h
        s += [e * h * h * Db(y), e * h * Cb(y), e * beta(y), None, e * d2beta(y) / h**2][k]
    return s / 100
shell, _ = table_rows(section("sec:table-shell"))
A = [num(r[2]) for r in shell]; A1 = [num(r[3]) for r in shell]; A2 = [num(r[4]) for r in shell]
Rk = [mp.mpf(r[5]) for r in shell]; Pk = [mp.mpf(r[6]) for r in shell]; Mk = [mp.mpf(r[7]) for r in shell]; Vk = [mp.mpf(r[8]) for r in shell]
s0, _ = table_rows(section("sec:table-sigma0"))
assert len(s0) == 121
w = [(1 - Mk[k] / Rk[k]**2) / (3 * Pk[k]) for k in range(121)]
a = [mp.mpf(3) / 2 * F(A[k]) * w[k]**2 for k in range(121)]
rho = [Vk[k] + mp.mpf("0.68") for k in range(121)]
N = [-2 * Mk[k] / rho[k]**3 - Mk[k]**2 / rho[k]**5 + a[k] / (2 * rho[k]**2) for k in range(121)]
S0, S1, S2c = [], [], []
special2 = {6: mp.mpf("6.4") * mp.mpf("21.093"), 113: mp.mpf("6.4") * mp.mpf("21.093"), 23: mp.mpf("6.4") * mp.mpf("4.181"), 96: mp.mpf("6.4") * mp.mpf("4.181")}
signs = {}
for k in range(121):
    r = s0[k]
    calc = [rnd(rho[k], 7), rnd(a[k], 6), rnd(N[k], 8)]
    pv = [num(x) for x in r[1:4]]
    # R0_k: v-hat_k + 0.68 has eight decimals, so a last digit 5 is a tie; accept either rounding
    okR0 = abs(F(pv[0]) - rho[k]) <= mp.mpf("5e-8") + mp.mpf("1e-30")
    if int(r[0]) != k or not okR0 or pv[1:] != calc[1:]: probs.append(("sigma0", k, r[1:4], [str(x) for x in calc]))
    if pv[0] != calc[0]: print("R0 tie at k=%d: printed %s, v-hat_k + 0.68 = %s" % (k, r[1], mp.nstr(rho[k], 10)))
    if k == 120: break
    s0v = max(F(A[k]), F(A[k + 1])) + mp.mpf("5e-10")
    s1v = max(abs(F(A1[k])), abs(F(A1[k + 1]))) + mp.mpf("5e-9")
    if k in (14, 105): s1v = mp.mpf("4.8") * mp.mpf("2.17036")
    s2v = special2.get(k, max(abs(F(A2[k])), abs(F(A2[k + 1]))))
    S0.append(s0v); S1.append(s1v)
    pS2 = num(r[4])
    if pS2 != rup(s2v, 1): probs.append(("S2", k, r[4], float(s2v)))
    M = mp.mpf("0.024") * F(pS2) + mp.mpf("0.059") * s1v + mp.mpf("0.072") * s0v + mp.mpf("0.0013") * s0v**2 + mp.mpf("0.17")
    if num(r[5]) != rup(M, 2): probs.append(("M", k, r[5], float(M)))
    Mp = F(num(r[5]))
    hi = max(F(pv[2]), F(num(s0[k + 1][3]))) + mp.mpf("5e-6") + Mp / 51200
    lo = min(F(pv[2]), F(num(s0[k + 1][3]))) - mp.mpf("5e-6") - Mp / 51200
    sg = "−" if hi < 0 else ("+" if lo > 0 else "0")
    signs[k] = sg
    if r[6] != sg: probs.append(("sign", k, r[6], sg))
    if sg == "−" and num(r[7]) != rup(hi, 6): probs.append(("bound", k, r[7], float(hi)))
    if sg == "+" and num(r[7]) != rdn(lo, 6): probs.append(("bound", k, r[7], float(lo)))
    if sg == "0" and r[7] not in ("", "—"): print("cell", k, "sign 0, bound printed", r[7], "max %.6g min %.6g" % (hi, lo))
neg = [k for k in signs if signs[k] == "−"]; pos = [k for k in signs if signs[k] == "+"]; zer = [k for k in signs if signs[k] == "0"]
print("sigma0: zero cells", zer, "; positive", pos[0], "-", pos[-1], len(pos), "; negative count", len(neg))
# check claims about cells 35, 36, 54
for k in (35, 36, 54):
    print("cell %d: N_k=%s N_k+1=%s R0_k=%s dR0=%.7f M=%s" % (k, s0[k][3], s0[k + 1][3], s0[k][1], float(num(s0[k + 1][1]) - num(s0[k][1])), s0[k][5]))
def lin(x0, x1, s): return (1 - s) * x0 + s * x1
n = lambda k: F(num(s0[k][3])); R0 = lambda k: F(num(s0[k][1])); Mm = lambda k: F(num(s0[k][5]))
e = mp.mpf("5e-6")
print("cell35 N<= %.4g  R0(0.762)>= %.7f" % (max(n(35), lin(n(35), n(36), mp.mpf("0.762"))) + e + Mm(35) / 51200, R0(35) + mp.mpf("0.762") * (R0(36) - R0(35)) - mp.mpf("4.5e-6")))
print("cell36 N>= %.4g  R0(0.323)<= %.7f" % (min(lin(n(36), n(37), mp.mpf("0.323")), n(37)) - e - Mm(36) / 51200, R0(36) + mp.mpf("0.323") * (R0(37) - R0(36)) + mp.mpf("4.5e-6")))
print("cell54a N>= %.4g  R0(0.156)>= %.7f" % (min(n(54), lin(n(54), n(55), mp.mpf("0.156"))) - e - Mm(54) / 51200, R0(54) + mp.mpf("0.156") * (R0(55) - R0(54)) - mp.mpf("4.5e-6")))
print("cell54b N<= %.4g  R0(0.556)<= %.7f" % (max(lin(n(54), n(55), mp.mpf("0.556")), n(55)) + e + Mm(54) / 51200, R0(54) + mp.mpf("0.556") * (R0(55) - R0(54)) + mp.mpf("4.5e-6")))
# ---- bent slice
bt, _ = table_rows(section("sec:table-sigma-bent"))
assert len(bt) == 121
Rp = [mp.mpf(r[1]) for r in bt]
ph = [[phi(Rp[k], j) for j in range(3)] for k in range(121)]
Xi = []
for k in range(121):
    r = bt[k]
    calc = [rnd(ph[k][0], 7), rnd(ph[k][1], 6), rnd(ph[k][2], 7)]
    pv = [num(x) for x in r[2:5]]
    if pv != calc: probs.append(("bend-phi", k, r[2:5], [str(x) for x in calc]))
    resid = Rp[k] + F(pv[0]) - F(num(s0[k][1]))
    if abs(resid) > mp.mpf("1e-7") + mp.mpf("1e-30"): probs.append(("bend-R", k, float(resid)))
    mu = Mk[k]; md = mp.mpf(3) / 2 * F(A[k]) * w[k]**2
    V1 = 1 + ph[k][1]; V2 = ph[k][2]; R = Rp[k]; f = 1 - mu / R**2
    X = V2 + (mu / R**3) * V1**2 * (3 - f * V1) - md * V1**3 / (2 * R**2)
    Xi.append(X)
    if num(r[5]) != rnd(X, 7): probs.append(("Xi", k, r[5], float(X)))
worst = -1
for k in range(120):
    r = bt[k]
    lo_, hi_ = Rp[k] - mp.mpf("5.3e-6"), Rp[k + 1] + mp.mpf("5.3e-6")
    # sup |phi''''| on [lo_, hi_]: dense sampling plus interior extremal points of beta'' (lem:margins-bump (c))
    sup = mp.mpf(0)
    for c, h, e_ in LOBES:
        ya, yb = (lo_ - c) / h, (hi_ - c) / h
        if yb <= -1 or ya >= 1: continue
        ya, yb = max(ya, -1), min(yb, 1)
        pts = [ya + (yb - ya) * t / 400 for t in range(401)]
        vals = [abs(e_ * d2beta(y)) / h**2 / 100 for y in pts]
        # interior extrema of beta'': y=0 (|.|=2), +-y2, +-y3 with the lemma's bounds
        for yext, bnd in ((0, 2), (mp.sqrt(1 - 1 / mp.mpf("1.5945")), mp.mpf("4.181")), (mp.sqrt(1 - 1 / mp.mpf("5.0315")), mp.mpf("21.093"))):
            for s_ in (1, -1):
                if ya <= s_ * yext <= yb: vals.append(abs(e_) * bnd / h**2 / 100)
        sup = max(sup, max(vals))
    pF4 = num(r[6])
    if F(pF4) < sup or F(pF4) > sup + mp.mpf("0.0011"): probs.append(("Phi4", k, r[6], float(sup)))
    Mp = mp.mpf("1.21") * F(pF4) + mp.mpf("0.024") * F(num(s0[k][4])) + mp.mpf("0.061") * S1[k] + mp.mpf("0.075") * S0[k] + mp.mpf("0.0013") * S0[k]**2 + mp.mpf("0.23")
    if num(r[7]) != rup(Mp, 2): probs.append(("M'", k, r[7], float(Mp)))
    # c_k
    Vk_ = [1 + F(num(bt[k][3])), 1 + F(num(bt[k + 1][3]))]
    Vlo, Vhi = min(Vk_) - mp.mpf("2e-4"), max(Vk_) + mp.mpf("2e-4")
    flo = 1 - (Mk[k + 1] + mp.mpf("1e-5")) / lo_**2; fhi = 1 - (Mk[k] - mp.mpf("1e-5")) / hi_**2
    cval = 3 * (1 - fhi * Vhi) / (hi_ * Vhi**2 * (2 - flo * Vlo)**2)
    if num(r[8]) != rdn(cval, 5): probs.append(("c_k", k, r[8], float(cval)))
    L = min(F(num(r[5])), F(num(bt[k + 1][5]))) - mp.mpf("5e-6") - F(num(r[7])) / 51200
    b = -F(num(r[8])) * L
    if num(r[9]) != rup(b, 7): probs.append(("bent-bound", k, r[9], float(b)))
    worst = max(worst, F(num(r[9])))
print("bent: largest bound = %s" % mp.nstr(worst, 6))
print("PROBLEMS:", len(probs))
for p in probs: print(p)
