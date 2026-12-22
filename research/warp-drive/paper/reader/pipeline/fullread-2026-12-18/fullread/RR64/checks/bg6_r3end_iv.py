"""sec:tab-bg-region-three-end, rows after the first four: (1) the enclosure rule of lem:bg-tools (d)
(endpoint interval arithmetic, mpmath.iv at 50 digits) applied to the printed rows above, in the
written forms; (2) the true range of each row's expression over the box of the printed rows it uses
(corner/grid search with mpmath, the expressions being monotone or nearly so on these tiny boxes)."""
import sys, itertools
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import mpmath as mp
from mpmath import iv
from bgcommon import *
mp.mp.dps = 50; iv.dps = 50
rows3, _ = table_rows(section("sec:tab-bg-region-three-end"))
T = {}
for q_, e_ in rows3:
    lo, hi = [x.replace("\u2212", "-") for x in e_.strip("[]").split(",")]
    T[q_] = (mp.mpf(lo), mp.mpf(hi))
def I(k): return iv.mpf([T[k][0], T[k][1]])
rho = iv.mpf(["2.7734", "2.7737"]); R = iv.mpf(["1.861", "1.861441"]); mu3 = iv.mpf(["0.82211214", "0.82211297"])
# expressions as functions of named inputs; each evaluated (a) with iv, (b) true range on the box by grid
EX = {
 "a": (lambda f1: f1 / 2, ["f1"]),
 "f3(Φ)": (lambda P, mu: 1 - mu / P**2, ["Φ", "mu3"]),
 "h3(Φ)": (lambda P, mu: 1 / (P**3 - mu * P), ["Φ", "mu3"]),
 "h3′(Φ)": (lambda P, mu, h3: -(3 * P**2 - mu) * h3**2, ["Φ", "mu3", "h3(Φ)"]),
 "ψ_III": (lambda P1, f1, f3: (iv.log if isinstance(P1, iv.mpf) else mp.log)(P1) + (iv.log if isinstance(P1, iv.mpf) else mp.log)(f1) - (iv.log if isinstance(P1, iv.mpf) else mp.log)(f3), ["Φ′", "f1", "f3(Φ)"]),
 "ψ_III′": (lambda a, P1, P2, a1, mu, h3: a * P2 / P1 + a1 - 2 * mu * a * P1 * h3, ["a", "Φ′", "Φ″", "a′", "mu3", "h3(Φ)"]),
 "ψ_III″": (lambda a, a1, a2, P1, P2, P3, mu, h3, h3p: a * (a1 * P2 / P1 + a * (P3 / P1 - (P2 / P1)**2) + a2 - 2 * mu * (a1 * P1 * h3 + a * P2 * h3 + a * P1**2 * h3p)),
            ["a", "a′", "a″", "Φ′", "Φ″", "Φ‴", "mu3", "h3(Φ)", "h3′(Φ)"]),
 "q": (lambda p: (iv.exp if isinstance(p, iv.mpf) else mp.exp)(p), ["ψ_III"]),
 "𝔲": (lambda q: 1 - q, ["q"]),
 "m": (lambda mu, R: mu / R**2, ["mu3", "R"]),
 "W": (lambda q, m: q * (1 - m), ["q", "m"]),
 "n0": (lambda m, u: m**3 - 2 * m * (2 * m**2 - m + 1) * u + (2 * m + 1) * (3 * m**2 - 5 * m + 4) * u**2 - 4 * m * (m - 1)**2 * u**3 + (m - 1)**3 * u**4, ["m", "𝔲"]),
 "(2 − W)(1 − W)²": (lambda W: (2 - W) * (1 - W)**2, ["W"]),
 "A0": (lambda R, n0, q, d: 4 * R**3 * n0 / (q * d), ["R", "n0", "q", "(2 − W)(1 − W)²"]),
 "A1": (lambda R, m, u, d: 2 * R**4 * (m * (5 - m) - (1 - m) * (7 + m) * u) / d, ["R", "m", "𝔲", "(2 − W)(1 − W)²"]),
 "A2": (lambda R, m, W, d: 2 * R**5 * (1 - m) * (1 + 2 * W) / d, ["R", "m", "W", "(2 − W)(1 − W)²"]),
 "A3": (lambda R, m, W: 2 * R**5 * (1 - m) / ((2 - W) * (1 - W)), ["R", "m", "W"]),
 "Γ/E²": (lambda A0, A1, A2, A3, p1, p2: A0 + A1 * p1 + A2 * p1**2 + A3 * p2, ["A0", "A1", "A2", "A3", "ψ_III′", "ψ_III″"]),
}
def box(k):
    if k == "mu3": return mu3
    if k == "R": return R
    return I(k)
def ends(x): return [mp.mpf(x.a), mp.mpf(x.b)]
for k, (fn, deps) in EX.items():
    X = [box(d) for d in deps]
    v = fn(*X)
    # true range on the box: grid of 5 points per variable (corners included), up to 6 variables; else corners only
    pts = [ends(x) if len(deps) > 4 else [mp.mpf(x.a) + (mp.mpf(x.b) - mp.mpf(x.a)) * t / 4 for t in range(5)] for x in X]
    vals = [fn(*p) for p in itertools.product(*pts)]
    tlo, thi = min(vals), max(vals)
    plo, phi = T[k]
    rule_ok = plo <= mp.mpf(v.a) and phi >= mp.mpf(v.b)
    true_ok = plo <= tlo and phi >= thi
    print("%-17s printed [%s, %s] rule [%s, %s] range~[%s, %s] rule:%s range:%s" % (k, mp.nstr(plo, 10), mp.nstr(phi, 10), mp.nstr(v.a, 10), mp.nstr(v.b, 10), mp.nstr(tlo, 10), mp.nstr(thi, 10), "ok" if rule_ok else "WIDER", "ok" if true_ok else "FAIL"))
