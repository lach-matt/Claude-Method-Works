"""Recompute the middle rows of sec:tab-bg-nprime-defects: r, M, tail (60 Taylor terms of
R''+B/(3R^2) at the centre), rest, delta. mpmath at 60 digits; series by the rules of lem:bg-tools (e),(f)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import mpmath as mp
from bgcommon import *
mp.mp.dps = 60
N = 62
f = lambda x: mp.mpf(x.numerator) / x.denominator
segs = rhat_segments()
rows, _ = table_rows(section("sec:tab-bg-nprime-defects"))
probs = []
def mul(p, q):
    return [mp.fsum(p[k] * q[n - k] for k in range(n + 1)) for n in range(N)]
def div(p, q):
    r = []
    for n in range(N):
        r.append((p[n] - mp.fsum(q[k] * r[n - k] for k in range(1, n + 1))) / q[0])
    return r
for (a, b, d, q), row in zip(segs[1:11], rows[1:11]):
    c = (a + b) / 2; h = f((b - a) / 2); c_ = f(c)
    r = mp.mpf(4) / 5 * min(c_ - mp.mpf("5.7"), mp.mpf("7.2") - c_)
    # R-hat series in t
    Rt = [f(q[n]) / h ** n if n < len(q) else mp.mpf(0) for n in range(N + 2)]
    R2 = [(n + 2) * (n + 1) * Rt[n + 2] for n in range(N)]
    Rt = Rt[:N]
    # beta(w0 + s) = exp(sum g_n s^n)
    w0 = (c_ - mp.mpf("6.45")) / mp.mpf("0.75")
    g = [1 - 1 / (1 - w0 ** 2)] + [-(mp.mpf(1) / 2) * ((1 - w0) ** (-n - 1) + (-1) ** n * (1 + w0) ** (-n - 1)) for n in range(1, N)]
    e = [mp.e ** g[0]]
    for n in range(1, N):
        e.append(mp.fsum(k * g[k] * e[n - k] for k in range(1, n + 1)) / n)
    B = [mp.mpf("1.7") * e[n] / mp.mpf("0.75") ** n for n in range(N)]
    R2sq = mul(Rt, Rt)
    Q = div(B, [3 * x for x in R2sq])
    dl = [R2[n] + Q[n] for n in range(N)]
    tail = mp.fsum(abs(dl[n]) * h ** n for n in range(60))
    # M on the disc
    rh = r / h
    Rpp = mp.fsum(n * (n - 1) * abs(f(q[n])) * rh ** (n - 2) for n in range(2, len(q))) / h ** 2
    Rlow = f(q[0]) - mp.fsum(abs(f(q[n])) * rh ** n for n in range(1, len(q)))
    rho = r / mp.mpf("0.75")
    Bd = mp.mpf("1.7") * mp.e ** (1 - (1 / (1 - w0 + rho) + 1 / (1 + w0 + rho)) / 2)
    M = Rpp + Bd / (3 * Rlow ** 2)
    rest = M * (h / r) ** 60 / (1 - h / r)
    pr, pM, pt, ps, pd = [num(x) for x in row[1:6]]
    ok = (f(pr) == r or abs(f(pr) - r) < mp.mpf(10) ** -40) and f(pM) >= M and f(pM) <= M * mp.mpf("1.02") \
         and f(pt) >= tail and f(pt) <= tail * mp.mpf("1.02") and f(ps) >= rest and f(ps) <= rest * mp.mpf("1.1") \
         and f(pd) >= tail + rest
    print(row[0], "r=%s M=%.4g tail=%.4g rest=%.3g delta=%.4g  printed %s %s %s %s %s %s" % (mp.nstr(r, 4), M, tail, rest, tail + rest, *row[1:6], "OK" if ok else "CHECK"))
    if not ok: probs.append(row[0])
print("PROBLEMS:", probs)
