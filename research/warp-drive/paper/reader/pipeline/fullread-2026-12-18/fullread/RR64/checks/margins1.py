"""sec:table-bump, sec:table-seed-profile/-cells and sec:table-shell: full recomputation.
mpmath at 40 digits; endpoint interval arithmetic (mpmath.iv) for columns (a), (b) of the seed cells,
evaluated in the written form of eq:margins-gamma-form as prop:margins-seed prescribes."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import mpmath as mp
from mpmath import iv
from bgcommon import *
mp.mp.dps = 40; iv.dps = 40
probs = []
def rnd(x, d):  # round half away to d decimals, as Fraction
    return Fr(int(mp.nint(x * 10**d)), 10**d)
def beta(y):
    y = mp.mpf(y)
    if abs(y) >= 1: return mp.mpf(0)
    return mp.e ** (1 - 1 / (1 - y * y))
def dbeta(y):
    y = mp.mpf(y)
    if abs(y) >= 1: return mp.mpf(0)
    z = 1 / (1 - y * y); return -2 * y * z * z * beta(y)
def d2beta(y):
    y = mp.mpf(y)
    if abs(y) >= 1: return mp.mpf(0)
    z = 1 / (1 - y * y); return 2 * z * z * (2 * z * z - 6 * z + 3) * beta(y)
# ---- bump table
rows, _ = table_rows(section("sec:table-bump"))
d = mp.mpf(1) / 20
Ct = mp.mpf(0); Dt = mp.mpf(0)
for j, r in enumerate(rows):
    y = -1 + j * d
    if j > 0:
        y0 = -1 + (j - 1) * d
        Cn = Ct + (d / 2) * (beta(y0) + beta(y)) - (d**2 / 12) * (dbeta(y) - dbeta(y0))
        Dt = Dt + (d / 2) * (Ct + Cn) - (d**2 / 12) * (beta(y) - beta(y0))
        Ct = Cn
    pv = [num(x) for x in r[2:6]]
    calc = [rnd(beta(y), 10), rnd(dbeta(y), 10), rnd(Ct, 10), rnd(Dt, 10)]
    if int(r[0]) != j or num(r[1]) != Fr(-1) + Fr(j, 20) or pv != calc:
        probs.append(("bump", j, [str(x) for x in pv], [float(x) for x in calc]))
    if j == 40: K = Ct
print("bump table rows:", len(rows), "C~_40 = %s" % mp.nstr(K, 12), " true K =", mp.nstr(mp.quad(beta, [-1, 0, 1]), 12))
# exact C, D at y_j vs table (lem:margins-bump-table (a))
mx = [0, 0]
for j in range(41):
    y = -1 + j * d
    Cy = mp.quad(beta, [-1, y]) if j else 0
    Dy = mp.quad(lambda s: (y - s) * beta(s), [-1, y]) if j else 0
    mx[0] = max(mx[0], abs(Cy - mp.mpf(num(rows[j][4]).numerator) / num(rows[j][4]).denominator))
    mx[1] = max(mx[1], abs(Dy - mp.mpf(num(rows[j][5]).numerator) / num(rows[j][5]).denominator))
print("max |C(y_j)-C~_j| = %.3g (<=5e-5), max |D(y_j)-D~_j| = %.3g (<=1e-4)" % (mx[0], mx[1]))
# prop:margins-bend (b) numbers
Kt = num(rows[40][4])
for j, R in ((21, Fr("4.415")), (22, Fr("4.43")), (23, Fr("4.445"))):
    v = Fr(1, 100) * (Fr(9, 100) * num(rows[j][5]) - Fr(54, 305) * Kt * (R - Fr(151, 40)))
    print("bend value at", R, "= %.10f" % float(v))
# ---- seed profile and cells
c = [mp.mpf(x) for x in ["-0.25734075580969945", "0.11720807953605501", "-0.032306921548756716",
                         "0.005975740440748802", "-0.0006828865263100425", "0.000036266230280898565"]]
def ps(v, k=0):
    cc = list(c)
    for _ in range(k): cc = [n * cc[n] for n in range(1, len(cc))]
    return sum(cc[n] * v**n for n in range(len(cc)))
mus = mp.mpf("0.8221111759474543")
rows, _ = table_rows(section("sec:table-seed-cells"))
assert len(rows) == 32
prev = mp.mpf("0.70")
def gamma_iv(R, psi, p1, p2, mu):
    q = iv.exp(psi); u = 1 - q; m = mu / R**2; W = q * (1 - m)
    n0 = m**3 - 2 * m * (2 * m**2 - m + 1) * u + (2 * m + 1) * (3 * m**2 - 5 * m + 4) * u**2 - 4 * m * (m - 1)**2 * u**3 + (m - 1)**3 * u**4
    A0 = 4 * R**3 * n0 / (q * (2 - W) * (1 - W)**2)
    A1 = 2 * R**4 * (m * (5 - m) - (1 - m) * (7 + m) * u) / ((2 - W) * (1 - W)**2)
    A2 = 2 * R**5 * (1 - m) * (1 + 2 * W) / ((2 - W) * (1 - W)**2)
    A3 = 2 * R**5 * (1 - m) / ((2 - W) * (1 - W))
    return A0 + A1 * p1 + A2 * p1**2 + A3 * p2, W
amin = bmin = 10
for r in rows:
    Ra, Rb = mp.mpf(r[0]), mp.mpf(r[1])
    if Ra != prev: probs.append(("cells-cover", r[0]))
    prev = Rb
    va, vb = Ra - mp.mpf("0.68"), Rb - mp.mpf("0.68")
    calc = [rnd(ps(va), 7), rnd(ps(vb), 7), rnd(ps(vb, 1), 7), rnd(ps(va, 1), 7), rnd(ps(va, 2), 7), rnd(ps(vb, 2), 7)]
    pv = [num(x) for x in r[2:8]]
    if pv != calc: probs.append(("cells-values", r[0], [str(x) for x in pv], [str(x) for x in calc]))
    f = lambda x: mp.mpf(x.numerator) / x.denominator
    e = mp.mpf("5e-8")
    R = iv.mpf([Ra, Rb])
    PS = [iv.mpf([f(pv[0]) - e, f(pv[1]) + e]), iv.mpf([f(pv[2]) - e, f(pv[3]) + e]), iv.mpf([f(pv[4]) - e, f(pv[5]) + e])]
    ga, Wa = gamma_iv(R, PS[0], PS[1], PS[2], iv.mpf(mus))
    W = [mp.mpf("1e-3"), mp.mpf("1e-3"), mp.mpf("3e-2")]
    PSb = [iv.mpf([x.a - w, x.b + w]) for x, w in zip(PS, W)]
    gb, Wb = gamma_iv(R, PSb[0], PSb[1], PSb[2], iv.mpf([mus - mp.mpf("1e-4"), mus + mp.mpf("1e-4")]))
    fa = mp.floor(mp.mpf(ga.a) * 1000) / 1000; fb = mp.floor(mp.mpf(gb.a) * 1000) / 1000
    pa, pb = mp.mpf(r[8]), mp.mpf(r[9])
    ok = pa <= mp.mpf(ga.a) and pb <= mp.mpf(gb.a) and mp.mpf(Wb.b) < 1
    tag = "" if (pa == fa and pb == fb) else " (rule gives %s, %s)" % (mp.nstr(fa, 4), mp.nstr(fb, 4))
    if not ok: probs.append(("cells-gamma", r[0], float(ga.a), float(gb.a)))
    if tag: print("cell", r[0], r[1], "printed", r[8], r[9], tag, "lower ends %.5f %.5f" % (float(ga.a), float(gb.a)))
    amin = min(amin, pa); bmin = min(bmin, pb)
print("seed cells: least (a) = %s, least (b) = %s" % (amin, bmin))
# lem:margins-profile-monotone numbers
disc = (24 * c[4])**2 - 4 * (60 * c[5]) * (6 * c[3])
print("profile: (24c4)^2 = %.5g, 4(60c5)(6c3) = %.5g, psi''(1.181) = %.7f, psi'(1.181) = %.7f" % ((24 * c[4])**2, 4 * 60 * c[5] * 6 * c[3], ps(mp.mpf("1.181"), 2), ps(mp.mpf("1.181"), 1)))
# ---- shell table
rows, _ = table_rows(section("sec:table-shell"))
assert len(rows) == 121
h = Fr(1, 80)
def A_(v, k):
    v = mp.mpf(v.numerator) / v.denominator if isinstance(v, Fr) else mp.mpf(v)
    y = (4 * v - 15) / 3
    return mp.mpf("3.6") * [beta, dbeta, d2beta][k](y) * (mp.mpf(4) / 3)**k
sq = mp.sqrt(mp.mpf(3) / 2)
vh0 = 3 + sq * mp.log((mp.mpf(13) / 2 - sq) * (5 + sq) / ((mp.mpf(13) / 2 + sq) * (5 - sq)))
print("vhat_0 = %.10f" % vh0, "F(13/2)-F(5) =", mp.nstr(2 * (mp.mpf(13) / 2) - 10 + sq * (mp.log((6.5 - sq) / (6.5 + sq)) - mp.log((5 - sq) / (5 + sq))), 12))
S = [[] for _ in range(4)]
R_, P_, M_, V_ = [], [], [], []
for k, r in enumerate(rows):
    v = Fr(3) + k * h
    if num(r[1]) != v: probs.append(("shell-v", k))
    calc = [rnd(A_(v, 0), 9), rnd(A_(v, 1), 8), rnd(A_(v, 2), 6)]
    pv = [num(x) for x in r[2:5]]
    if pv != calc: probs.append(("shell-A", k, [str(x) for x in pv], [str(x) for x in calc]))
    R_.append(mp.mpf(r[5])); P_.append(mp.mpf(r[6])); M_.append(mp.mpf(r[7])); V_.append(mp.mpf(r[8]))
if rnd(vh0, 8) != Fr(rows[0][8]): probs.append(("vhat0", str(vh0)))
hh = mp.mpf(1) / 80
res = [[], [], [], []]
for k in range(120):
    vk = 3 + k * hh
    a0, a1 = A_(vk, 0), A_(vk + hh, 0); d0, d1 = A_(vk, 1), A_(vk + hh, 1)
    At0 = (hh / 2) * (a0 + a1) - (hh**2 / 12) * (d1 - d0)
    At1 = (hh**2 / 2) * a1 - (hh**2 / 12) * (a1 - a0 + hh * d1)
    fN = lambda i: 1 - M_[i] / R_[i]**2
    w = lambda i: fN(i) / (3 * P_[i]); g = lambda i: 2 * P_[i] / fN(i)
    res[0].append(R_[k + 1] - (R_[k] + (hh / 2) * (P_[k] + P_[k + 1])))
    res[1].append(P_[k + 1] - (P_[k] - (mp.mpf(1) / 3) * (At0 / R_[k]**2 + (1 / R_[k + 1]**2 - 1 / R_[k]**2) * At1 / hh)))
    res[2].append(M_[k + 1] - (M_[k] + w(k) * At0 + (w(k + 1) - w(k)) * At1 / hh))
    res[3].append(V_[k + 1] - (V_[k] + (hh / 2) * (g(k) + g(k + 1))))
for i, nm in enumerate("R P mu vhat".split()):
    mxr = max(abs(x) for x in res[i]); sm = sum(abs(x) for x in res[i])
    print("scheme line %-5s max|r| = %.3g  sum|r| = %.3g" % (nm, mxr, sm))
    if mxr > mp.mpf("1e-8") or sm > mp.mpf("5e-7"): probs.append(("scheme", nm, float(mxr), float(sm)))
# reference integration of the ODE (mpmath odefun) to compare with the rows
f = lambda v, Y: [Y[1], -A_(v, 0) / (3 * Y[0]**2), A_(v, 0) * (1 - Y[2] / Y[0]**2) / (3 * Y[1]), 2 * Y[1] / (1 - Y[2] / Y[0]**2)]
mp.mp.dps = 20
sol = mp.odefun(f, 3, [mp.mpf(13) / 2, mp.mpf(1) / 2, mp.mpf(3) / 2, vh0])
err = [0, 0, 0, 0]
for k in range(0, 121, 4):
    Y = sol(3 + k * hh)
    for i, X in enumerate((R_, P_, M_, V_)): err[i] = max(err[i], abs(Y[i] - X[k]))
print("ODE solution vs rows (every 4th row): max |dR| %.2g |dP| %.2g |dmu| %.2g |dvhat| %.2g (claimed 4e-6, 6e-7, 1e-5, 4e-6)" % tuple(err))
mp.mp.dps = 40
print("PROBLEMS:", len(probs))
for p in probs: print(p)
# lem:margins-shell-data (c): sum_k (|A0~_k| + 2|A1~_k|/h) <= 6.52 "from the table"
tot = mp.mpf(0)
for k in range(120):
    vk = 3 + k * hh
    a0, a1 = A_(vk, 0), A_(vk + hh, 0); d0, d1 = A_(vk, 1), A_(vk + hh, 1)
    At0 = (hh / 2) * (a0 + a1) - (hh**2 / 12) * (d1 - d0)
    At1 = (hh**2 / 2) * a1 - (hh**2 / 12) * (a1 - a0 + hh * d1)
    tot += abs(At0) + 2 * abs(At1) / hh
print("sum (|A0~|+2|A1~|/h) = %.5f (<= 6.52)" % tot)
print("mu_120 + 1e-5 = %.8f, P_120 - 6e-7 = %.8f, R_120 + 4e-6 = %.8f, vhat_120 - 4e-6 = %.8f" % (M_[120] + mp.mpf("1e-5"), P_[120] - mp.mpf("6e-7"), R_[120] + mp.mpf("4e-6"), V_[120] - mp.mpf("4e-6")))
