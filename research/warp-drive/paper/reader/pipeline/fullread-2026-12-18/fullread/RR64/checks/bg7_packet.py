"""sec:tab-bg-slice-packet: the rho-ranges (direct evaluation of Psi-tilde and T), the columns R, mu,
l_v, B, J, K, and the second table (qf, N_kappa, kappa K bound) from the printed first-table columns
by endpoint interval arithmetic (mpmath.iv), with the true range on the box by a corner/grid search."""
import sys, itertools
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import mpmath as mp
from mpmath import iv
import flint
from flint import arb
from bgcommon import *
import bg4_seed as B
mp.mp.dps = 40; iv.dps = 40; flint.ctx.prec = 200
def A(x):
    if isinstance(x, Fr): return arb(x.numerator) / x.denominator
    return arb(x)
segs = rhat_segments(); C = ray_coeffs()
# S-hat at segment starts
S = Fr("2.067575"); Sst = []
for a, b, d, q in segs:
    Sst.append(S); h = (b - a) / 2
    S -= (h / 2) * sum(2 * qn / (n + 1) for n, qn in enumerate(q) if n % 2 == 0)
def seg_of(u, left=True):
    for i, (a, b, d, q) in enumerate(segs):
        if (a <= u < b) if left else (a < u <= b): return i
    return len(segs) - 1 if not left else 0
def mu_l(u, left=True):
    i = seg_of(u, left); a, b, d, q = segs[i]; c = (a + b) / 2; h = (b - a) / 2; x = (u - c) / h
    R = sum(qn * x**n for n, qn in enumerate(q)); Rp = sum(n * qn * x**(n - 1) for n, qn in enumerate(q) if n) / h
    Sint = lambda s: sum(qn * s**(n + 1) / (n + 1) for n, qn in enumerate(q))
    Sv = Sst[i] - (h / 2) * (Sint(x) - Sint(Fr(-1)))
    return R * R + 4 * Rp * Sv, 2 * Sv / (R * R)
def Psit(u, rho):
    x = A((u - Fr("6.45")) / Fr("0.75")); y = (A(rho) - arb("2.88")) / arb("0.56")
    Tx = [arb(1), x]; Ty = [arb(1), y]
    for j in range(2, 25): Tx.append(2 * x * Tx[-1] - Tx[-2])
    for k in range(2, 13): Ty.append(2 * y * Ty[-1] - Ty[-2])
    return sum((A(C[j][k]) * Tx[j] * Ty[k] for j in range(25) for k in range(13)), arb(0))
def JK(ub, rb):  # rigorous enclosure of J~, K~ on a ball box by Chebyshev evaluation at balls
    x = (ub - arb("6.45")) / arb("0.75")
    Tx = [arb(1), x]
    for j in range(2, 25): Tx.append(2 * x * Tx[-1] - Tx[-2])
    ck = [sum((A(C[j][k]) * Tx[j] for j in range(25)), arb(0)) for k in range(13)]
    s = B.Phi_series.__globals__  # unused
    rho = flint.arb_series([rb, 1], prec=4)
    y = (rho - arb("2.88")) / arb("0.56")
    T0, T1 = flint.arb_series([arb(1)], prec=4), y
    tot = T0 * ck[0] + T1 * ck[1]
    for k in range(2, 13):
        T0, T1 = T1, 2 * y * T1 - T0
        tot += T1 * ck[k]
    cf = tot.coeffs()
    return cf[1], 2 * cf[2]
def cheb_restrict(n, alpha, beta):
    """M[j][i]: T_j(alpha + beta s) = sum_i M[j][i] T_i(s), j < n (exact rationals)"""
    T = [[Fr(1)] + [Fr(0)] * (n - 1), [alpha, beta] + [Fr(0)] * (n - 2)]
    def mul_x(v):
        r = [Fr(0)] * n
        for i in range(n - 1):
            if v[i] == 0: continue
            r[i] += alpha * v[i]
            if i == 0: r[1] += beta * v[0]
            else:
                r[i + 1] += beta * v[i] / 2; r[i - 1] += beta * v[i] / 2
        return r
    for j in range(1, n - 1):
        x = mul_x(T[j]); T.append([2 * x[i] - T[j - 1][i] for i in range(n)])
    return T
def cheb_d(cf, scale):
    n = len(cf) - 1; d = [Fr(0)] * (n + 2)
    for k in range(n, 0, -1): d[k - 1] = d[k + 1] + 2 * k * cf[k]
    d[0] /= 2
    return [x * scale for x in d[:n]]
def JK_box(ua, ub, rlo, rhi):
    """Chebyshev enclosures (c00 -+ sum of the other |c|) of J~ and K~ on [ua,ub] x [rlo,rhi]"""
    Mu = cheb_restrict(25, ((ua + ub) / 2 - Fr("6.45")) / Fr("0.75"), ((ub - ua) / 2) / Fr("0.75"))
    Mr = cheb_restrict(13, ((rlo + rhi) / 2 - Fr("2.88")) / Fr("0.56"), ((rhi - rlo) / 2) / Fr("0.56"))
    # coefficients in (s, t) on the box
    D = [[sum(C[j][k] * Mu[j][i] for j in range(25)) for k in range(13)] for i in range(25)]
    D = [[sum(D[i][k] * Mr[k][l] for k in range(13)) for l in range(13)] for i in range(25)]
    sc = 1 / ((rhi - rlo) / 2)
    Jc = [cheb_d(row, sc) for row in D]; Kc = [cheb_d(row, sc) for row in Jc]
    out = []
    for M in (Jc, Kc):
        c00 = M[0][0]; s = sum(abs(x) for row in M for x in row) - abs(c00)
        out.append((c00 - s, c00 + s))
    return out
def T_(rho): return B.vh(str(rho)) + arb("0.68")
e0, e1, e2 = arb("8.69e-7"), arb("1.68e-6"), arb("6.10e-6")
t1, nxt = table_rows(section("sec:tab-bg-slice-packet"))
t2, _ = table_rows(nxt)
probs = []
for r1, r2 in zip(t1, t2):
    ua, ub = [Fr(x) for x in r1[0].strip("[]").split(",")]
    rlo, rhi = [Fr(x) for x in r1[1].strip("[]").split(",")]
    c1 = Psit(ua, rhi) + e0 - T_(rhi)       # must be < 0
    c2 = Psit(ub, rlo) - e0 - T_(rlo)       # must be > 0
    okr = (c1 < 0) and (c2 > 0)
    if ua == Fr("5.7"): okr = (c2 > 0) and rhi >= Fr("3.43718007")  # at u1 rho_hi >= R_* is used instead
    if ub == Fr("7.2"): okr = okr and rlo <= Fr("2.77362")
    Rlo, Rhi = T_(rlo), T_(rhi)
    pR = [float(x) for x in r1[2].strip("[]").split(",")]
    okR = pR[0] <= float(Rlo.lower()) and pR[1] >= float(Rhi.upper()) and float(Rlo.lower()) - pR[0] < 2e-4 and pR[1] - float(Rhi.upper()) < 2e-4
    mua, la = mu_l(ua, left=True); mub, lb = mu_l(ub, left=False)
    pmu = [float(x) for x in r1[3].strip("[]").split(",")]; pl = [float(x) for x in r1[4].strip("[]").split(",")]
    okmu = pmu[0] <= float(mub) - 4.2e-7 and pmu[1] >= float(mua) + 4.2e-7
    okl = pl[0] <= float(lb) - 5e-8 and pl[1] >= float(la) + 5e-8
    Ba, Bb = Bfun(mp.mpf(float(ua))), Bfun(mp.mpf(float(ub)))
    Bl, Bh = min(Ba, Bb), (mp.mpf("1.7") if ua <= Fr("6.45") <= ub else max(Ba, Bb))
    pB = [float(num(x)) for x in r1[5].strip("[]").split(",")]
    okB = pB[0] <= Bl and pB[1] >= Bh
    # J, K: Chebyshev enclosures on the box, widened by eps1, eps2
    (Jl_, Jh_), (Kl_, Kh_) = JK_box(ua, ub, rlo, rhi)
    Jl = float(Jl_) - 1.68e-6; Jh = float(Jh_) + 1.68e-6; Kl = float(Kl_) - 6.10e-6; Kh = float(Kh_) + 6.10e-6
    Jh = min(Jh, 1.0)
    pJ = [float(num(x)) for x in r2[1].strip("[]").split(",")]; pK = [float(num(x)) for x in r2[2].strip("[]").split(",")]
    okJ = pJ[0] <= Jl and pJ[1] >= Jh
    okK = pK[0] <= Kl and pK[1] >= Kh
    # second table by the enclosure rule from printed columns
    def ivp(s):
        lo, hi = [str(num(x)) for x in s.strip("[]").split(",")]
        return iv.mpf([mp.mpf(Fr(lo).numerator) / Fr(lo).denominator, mp.mpf(Fr(hi).numerator) / Fr(hi).denominator])
    rho = iv.mpf([mp.mpf(rlo.numerator) / rlo.denominator, mp.mpf(rhi.numerator) / rhi.denominator])
    R, mu, lv, Bv, J, K = [ivp(x) for x in r1[2:6]] + [ivp(r2[1]), ivp(r2[2])]
    J = iv.mpf([J.a, min(J.b, 1)])
    def ev(rho, R, mu, lv, Bv, J, K):
        f1 = 1 - mp.mpf(3) / (2 * rho**2) if not isinstance(rho, iv.mpf) else 1 - 3 / (2 * rho**2)
        a = f1 / 2; a1 = 3 / (2 * rho**3)
        qf = 2 * a * J
        f = 1 - mu / R**2
        q = qf / f
        N = -(mu * q / R**3) * (2 - qf) - a * K / J - a1 + Bv * lv**2 * (2 - qf)**2 / (3 * R**2 * f**2)
        kk = 3 * N * (1 - qf) / (q * R * (2 - qf)**2)
        return qf, N, kk
    qf, N, kk = ev(rho, R, mu, lv, Bv, J, K)
    X = [rho, R, mu, lv, Bv, J, K]
    vals = [ev(*p) for p in itertools.product(*[[mp.mpf(x.a), mp.mpf(x.b)] for x in X])]
    tq = (min(v[0] for v in vals), max(v[0] for v in vals)); tN = (min(v[1] for v in vals), max(v[1] for v in vals)); tk = max(v[2] for v in vals)
    pq = [float(num(x)) for x in r2[3].strip("[]").split(",")]; pN = [float(num(x)) for x in r2[4].strip("[]").split(",")]; pk = float(num(r2[5]))
    okq_rule = pq[0] <= float(qf.a) and pq[1] >= float(qf.b)
    okN_rule = pN[0] <= float(N.a) and pN[1] >= float(N.b)
    okk_rule = pk >= float(kk.b)
    okq_true = pq[0] <= tq[0] and pq[1] >= tq[1]; okN_true = pN[0] <= tN[0] and pN[1] >= tN[1]; okk_true = pk >= tk
    flags = dict(rho=okr, R=okR, mu=okmu, lv=okl, B=okB, J=okJ, K=okK, qf=okq_rule, N=okN_rule, kK=okk_rule)
    bad = [k for k, v in flags.items() if not v]
    print(r1[0], "J[%.4f,%.4f] K[%.4g,%.4g] mu[%.5f,%.5f] lv[%.4f,%.4f] | rule qf[%.4f,%.4f] N[%.4g,%.4g] kK<=%.4g | corners kK<=%.4g" % (
        Jl, Jh, Kl, Kh, float(mub), float(mua), float(lb), float(la), float(qf.a), float(qf.b), float(N.a), float(N.b), float(kk.b), float(tk)),
        "OK" if not bad else ("CHECK", bad, "true-range ok:", okq_true, okN_true, okk_true))
    if bad: probs.append((r1[0], bad, okq_true, okN_true, okk_true))
print("PROBLEMS:", probs)
