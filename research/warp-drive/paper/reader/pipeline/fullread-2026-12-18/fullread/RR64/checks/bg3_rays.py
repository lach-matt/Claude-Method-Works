"""Recompute sec:tab-bg-ray-defects (S-hat_min, Psi-tilde range, J/K/L bounds, s_m, D_m) and
sec:tab-bg-ray-chain (initial errors, Delta, H, gamma, eps chain) from the printed coefficients.
Ball arithmetic (python-flint arb, 256 bits); Chebyshev products done coefficientwise."""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import numpy as np
import flint
from flint import arb
from bgcommon import *
flint.ctx.prec = 256
def A(x):
    if isinstance(x, Fr): return arb(x.numerator) / x.denominator
    return arb(x)
def up(x):  # float upper bound of |x|
    return float(abs(x).upper()) if hasattr(abs(x), "upper") else float(abs(x))
def U(x): return float(x.upper())
def L(x): return float(x.lower())
segs = rhat_segments()
C = ray_coeffs()                      # C[j][k], Fractions
Cm = np.array([[A(C[j][k]) for k in range(13)] for j in range(25)], dtype=object)
probs = []

def cheb_mul1(a, b):
    n = len(a) + len(b) - 1
    r = np.array([arb(0)] * n, dtype=object)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            p = ai * bj / 2
            r[i + j] += p; r[abs(i - j)] += p
    return r
def cheb_mul2(Am, Bm):
    m1, n1 = Am.shape; m2, n2 = Bm.shape
    R = np.empty((m1 + m2 - 1, n1 + n2 - 1), dtype=object)
    R[:] = arb(0)
    for i in range(m1):
        for k in range(n1):
            a = Am[i, k]
            if a == 0: continue
            q = Bm * (a / 4)
            for (si, sk) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                for j in range(m2):
                    ii = i + j if si == 1 else abs(i - j)
                    for l in range(n2):
                        kk = k + l if sk == 1 else abs(k - l)
                        R[ii, kk] += q[j, l]
    return R
def cheb_mul2_fast(Am, Bm):
    # same as cheb_mul2 but vectorised over Bm rows/cols with index arrays
    m1, n1 = Am.shape; m2, n2 = Bm.shape
    R = np.empty((m1 + m2 - 1, n1 + n2 - 1), dtype=object); R[:] = arb(0)
    J = np.arange(m2); Lx = np.arange(n2)
    for i in range(m1):
        for k in range(n1):
            a = Am[i, k]
            q = Bm * (a / 4)
            for ii in (i + J, np.abs(i - J)):
                for kk in (k + Lx, np.abs(k - Lx)):
                    np.add.at(R, (ii[:, None], kk[None, :]), q)
    return R
def cheb_from_power1(p):
    # power series in s -> Chebyshev series (s^n = 2^(1-n) sum' C(n,k) T_(n-2k))
    n = len(p)
    r = [arb(0)] * n
    from math import comb
    for m, c in enumerate(p):
        for k in range(m // 2 + 1):
            w = comb(m, k)
            if m - 2 * k == 0: w = arb(w) / 2
            r[m - 2 * k] += c * arb(w) * arb(2) ** (1 - m) if m else c
    return np.array(r, dtype=object)
def cheb_deriv1(c, scale):
    n = len(c) - 1
    if n == 0: return np.array([arb(0)], dtype=object)
    d = [arb(0)] * (n + 1)
    for k in range(n, 0, -1):
        d[k - 1] = (d[k + 1] if k + 1 <= n else arb(0)) + 2 * k * c[k]
    d[0] = d[0] / 2
    return np.array(d[:n], dtype=object) * scale
def deriv_y(M, scale):
    return np.array([cheb_deriv1(M[i], scale) for i in range(M.shape[0])], dtype=object)
def deriv_s(M, scale):
    return np.array([cheb_deriv1(M[:, k], scale) for k in range(M.shape[1])], dtype=object).T
def ssum(M): 
    s = arb(0)
    for x in np.ravel(M): s += abs(x)
    return s
def range_(M):
    c00 = M.flat[0]; s = ssum(M) - abs(c00)
    return c00 - s, c00 + s

# Phi-tilde column sums
Ck = [sum(C[j][k] for j in range(25)) for k in range(13)]
print("C_k =", [float(x) for x in Ck])

# u-transform: T_j(alpha + beta s) in Chebyshev basis of s
def u_transform(alpha, beta):
    T = [np.array([arb(1)] + [arb(0)] * 24, dtype=object)]
    x = np.array([arb(0)] * 25, dtype=object); x[0] = alpha; x[1] = beta
    T.append(x.copy())
    def mul_x(v):
        r = np.array([arb(0)] * 25, dtype=object)
        for i in range(24):
            if v[i] == 0: continue
            r[i] += alpha * v[i]
            if i == 0: r[1] += beta * v[0]
            else:
                r[i + 1] += beta * v[i] / 2; r[i - 1] += beta * v[i] / 2
        return r
    for j in range(1, 24):
        T.append(2 * mul_x(T[j]) - T[j - 1])
    return np.array(T, dtype=object)   # T[j][i]

rd1, _ = table_rows(section("sec:tab-bg-ray-defects"))
i2 = _
rd2, _ = table_rows(i2)
rc1, i3 = table_rows(section("sec:tab-bg-ray-chain"))
rc2, _ = table_rows(i3)
chain, _ = table_rows(section("sec:tab-bg-nprime-chain"))

# S-hat polynomials
Sa = Fr("2.067575")
results = []
t0 = time.time()
yscale = arb(1) / arb("0.56")
for idx, ((a, b, d, q), r1, r2) in enumerate(zip(segs, rd1, rd2)):
    c = (a + b) / 2; h = (b - a) / 2
    alpha = A((c - Fr("6.45")) / Fr("0.75")); beta = A(h / Fr("0.75"))
    T = u_transform(alpha, beta)
    Psi = np.empty((25, 13), dtype=object)
    for i in range(25):
        for k in range(13):
            s_ = arb(0)
            for j in range(25):
                if T[j][i] != 0: s_ += Cm[j, k] * T[j][i]
            Psi[i, k] = s_
    J = deriv_y(Psi, yscale); K = deriv_y(J, yscale); Lm = deriv_y(K, yscale)
    pmin, pmax = range_(Psi)
    Jb, Kb, Lb = ssum(J), ssum(K), ssum(Lm)
    # 1-D data in s (power basis exact, then Chebyshev)
    qf = [Fr(x) for x in q]
    Rp = [n * qf[n] / h for n in range(1, len(qf))]
    Sint = [Fr(0)] + [qf[n] / (n + 1) for n in range(len(qf))]   # integral in s from 0
    Sm1 = sum(Sint[n] * (-1) ** n for n in range(len(Sint)))
    Spow = [-(h / 2) * x for x in Sint]; Spow[0] += Sa + (h / 2) * Sm1
    Send = sum(Spow)
    Rc = cheb_from_power1([A(x) for x in qf]); Rpc = cheb_from_power1([A(x) for x in Rp] or [arb(0)])
    Sc = cheb_from_power1([A(x) for x in Spow])
    R2 = cheb_mul1(Rc, Rc)
    mu = cheb_mul1(Rc, Rc); RpS = cheb_mul1(Rpc, Sc) * 4
    n = max(len(mu), len(RpS)); mut = np.array([arb(0)] * n, dtype=object)
    mut[:len(mu)] += mu; mut[:len(RpS)] += RpS
    dPsi = deriv_s(Psi, arb(1) / A(h))
    Psi2 = cheb_mul2_fast(Psi, Psi)
    t1 = cheb_mul2_fast(Psi2, dPsi)
    S4 = (Sc * 4).reshape(-1, 1)
    t1 = cheb_mul2_fast(S4, t1)
    R2m = cheb_mul1(R2, mut).reshape(-1, 1)
    t2 = cheb_mul2_fast(R2.reshape(-1, 1), Psi2)
    Pm = np.empty((max(t1.shape[0], R2m.shape[0], t2.shape[0]), max(t1.shape[1], t2.shape[1])), dtype=object); Pm[:] = arb(0)
    Pm[:t1.shape[0], :t1.shape[1]] += t1
    Pm[:R2m.shape[0], :1] -= R2m
    Pm[:t2.shape[0], :t2.shape[1]] += t2
    sm = [ssum(Pm)]
    D = Pm
    for m in range(3):
        D = deriv_y(D, yscale); sm.append(ssum(D))
    # compare with printed
    pS = Fr(r1[1]); plo, phi = [Fr(x) for x in r1[2].strip("[]").split(",")]
    pJ, pK, pL = [num(x) for x in r1[3:6]]
    ps = [num(x) for x in r2[1:5]]; pD = [num(x) for x in r2[5:9]]
    chk = []
    chk.append(("Smin", pS <= Send and Send - pS < Fr(1, 10**7) * 2, float(Send)))
    chk.append(("Psimin", float(plo) <= L(pmin) and L(pmin) - float(plo) < 2e-5, L(pmin)))
    chk.append(("Psimax", float(phi) >= U(pmax) and float(phi) - U(pmax) < 2e-5, U(pmax)))
    for nm, pv, v in (("J", pJ, Jb), ("K", pK, Kb), ("L", pL, Lb)):
        chk.append((nm, float(pv) >= U(v) and float(pv) <= U(v) * 1.02, U(v)))
    for m in range(4):
        chk.append(("s%d" % m, float(ps[m]) >= U(sm[m]) and float(ps[m]) <= U(sm[m]) * 1.02, U(sm[m])))
    # D_m from printed s_m (eq:bg-ray-defects) and from unrounded
    def Dm(s, Smin, X, Jb, Kb, Lb):
        g = [X ** -2, 2 * Jb * X ** -3, 6 * Jb ** 2 * X ** -4 + 2 * Kb * X ** -3,
             24 * Jb ** 3 * X ** -5 + 18 * Jb * Kb * X ** -4 + 2 * Lb * X ** -3]
        from math import comb
        return [sum(comb(m, j) * (s[m - j] / (4 * Smin)) * g[j] for j in range(m + 1)) for m in range(4)]
    Dp = Dm([float(x) for x in ps], float(pS), float(plo), float(pJ), float(pK), float(pL))
    Du = Dm([U(x) for x in sm], float(pS), float(plo), float(pJ), float(pK), float(pL))
    for m in range(4):
        chk.append(("D%d" % m, float(pD[m]) >= Du[m] and float(pD[m]) <= Dp[m] * 1.02, (Du[m], Dp[m])))
    bad = [x for x in chk if not x[1]]
    print(r1[0], "t=%.0fs" % (time.time() - t0), "Psi[%.6f,%.6f] J%.4g K%.4g L%.4g s %s D %s" % (L(pmin), U(pmax), U(Jb), U(Kb), U(Lb), ["%.3g" % U(x) for x in sm], ["%.3g" % x for x in Du]), "OK" if not bad else bad)
    if bad: probs.append((r1[0], bad))
    results.append(dict(Smin=pS, Psimin=plo, J=pJ, K=pK, L=pL, D=pD))
    Sa = Send
    if idx == 0:
        # initial errors at u = 5.7 (s = -1): Psi(5.7, rho) - rho etc
        v = np.array([sum(Psi[i, k] * (-1) ** i for i in range(25)) for k in range(13)], dtype=object)
        v0 = v.copy(); v0[0] -= arb("2.88"); v0[1] -= arb("0.56")
        dv = cheb_deriv1(v, yscale); dv0 = dv.copy(); dv0[0] -= 1
        ddv = cheb_deriv1(dv, yscale); dddv = cheb_deriv1(ddv, yscale)
        init = [U(sum((abs(x) for x in w), arb(0))) for w in (v0, dv0, ddv, dddv)]
        print("initial errors at u1:", ["%.3g" % x for x in init], "(printed 1.6e-13, 6.1e-12, 4.5e-10, 2.2e-8)")
        INIT = init
print("PROBLEMS (defects):", probs)

# ---- chain table
import math
eps = [1.6e-13, 6.1e-12, 4.5e-10, 2.2e-8]
for k in range(4):
    if INIT[k] > eps[k]: probs.append(("init", k, INIT[k]))
cprobs = []
for idx, ((a, b, d, q), r, ra, rb, ch) in enumerate(zip(segs, results, rc1, rc2, chain)):
    Rmax = float(Fr(ch[1].strip("[]").split(",")[1])); E0, E1, I = [float(num(x)) for x in ch[5:8]]
    Rpm = float(Fr(ra[1]))
    Rb = Rmax + E0; Rpb = Rpm + E1; Sl = float(r["Smin"]) - I / 2; X = float(r["Psimin"]) - 1e-5
    D1 = (2 * Rb ** 3 / Sl + 4 * Rpb * Rb) * E0 + 2 * Rb ** 2 * E1 + (Rb ** 4 / (2 * Sl ** 2)) * I / 2
    D2 = (Rb / Sl) * E0 + (Rb ** 2 / (2 * Sl ** 2)) * I / 2
    pD1, pD2 = float(num(ra[2])), float(num(ra[3]))
    H = [c * 1.5 / (0.529533 * X ** (m + 2)) for m, c in ((2, 3), (3, 12), (4, 60))]
    pH = [float(num(x)) for x in ra[4:7]]
    # gammas from printed Delta (later rows use printed values; own-row unrounded)
    g = [D1 / (2 * X ** 2) + D2 / 2, D1 / X ** 3, 3 * D1 / X ** 4, 12 * D1 / X ** 5]
    pg = [float(num(x)) for x in rb[1:5]]; pe = [float(num(x)) for x in rb[5:9]]
    Jb, Kb, Lb = float(r["J"]), float(r["K"]), float(r["L"]); Dd = [float(x) for x in r["D"]]
    t = float(b - a)
    H2, H3, H4 = pH
    e0 = eps[0] + t * (g[0] + Dd[0])
    e1 = eps[1] + t * (H2 * e0 * Jb + g[1] * Jb + Dd[1])
    e2 = eps[2] + t * ((H2 * e0 + g[1]) * Kb + H2 * e1 * (2 * Jb + e1) + (H3 * e0 + g[2]) * Jb ** 2 + Dd[2])
    e3 = eps[3] + t * ((H2 * e0 + g[1]) * Lb + 3 * (H2 * (e1 * Kb + Jb * e2 + e1 * e2) + (H3 * e0 + g[2]) * Jb * Kb)
                       + H3 * e1 * (3 * Jb ** 2 + 3 * Jb * e1 + e1 ** 2) + (H4 * e0 + g[3]) * Jb ** 3 + Dd[3])
    vals = [("D1", D1, pD1), ("D2", D2, pD2)] + [("H%d" % (m + 2), H[m], pH[m]) for m in range(3)] + \
           [("g%d" % m, g[m], pg[m]) for m in range(4)] + [("e%d" % m, e, pe[m]) for m, e in enumerate((e0, e1, e2, e3))]
    bad = [(nm, v, p) for nm, v, p in vals if not (p >= v * (1 - 1e-12) and p <= v * 1.03)]
    print(ra[0], " ".join("%s=%.4g" % (nm, v) for nm, v, p in vals), "OK" if not bad else bad)
    if bad: cprobs.append((ra[0], bad))
    eps = pe
print("PROBLEMS (chain):", cprobs)
print("PROBLEMS (all):", probs)
