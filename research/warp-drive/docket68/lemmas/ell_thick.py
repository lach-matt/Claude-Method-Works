#!/usr/bin/env python3
"""ell_thick.py -- item 657 (M: "Yes, I accept two leaks, now test the plane's thickness").  The sharp plane of 649 to
654 replaced by a smooth one, and the leak worked out again.
Worked in the conversation (computed, stdlib + numpy + scipy; READ where marked; deduced where marked; not verified by
a separate session); 2026-12-23.  Built on ell_separate.py (654), whose R6 left this open.

  The plane: the bulk's slope is g(y/t)/l, with g odd, going from 0 at the middle to 1 outside.  t is the thickness.
  g = tanh is the kink, a plane made by a scalar field (READ: Gremm, hep-th/9912060, eqs. 2.7 to 2.10).
  Gravity has five parts; the field has mass^2 M^2/l^2 and a leak b/l spread over the plane as u(y/t).  Each part's
  energy is the sum over waves of ln(its bend at the middle).  Expanded in t/l, the first three orders are uniform on
  the plane and are balanced (653's law).  The fourth is of the size of the dark energy: that is what is worked out.

  T0 (read) M's word 657.
  T1 (computed) Controls.  A field tuned to feel no bending must give zero for any smooth plane, and does.  The fourth
     order agrees with a direct solution at finite thickness.
  T2 (computed) The thickness itself drops out, when the field's mass comes with the bulk's bending and so vanishes at
     the middle.  With the field's mass the same all the way through, one term is left, -M^4/8 per e-fold of thickness.
  T3 (computed) The inside does matter.  Three shapes of plane, five spreads of leak, two rules for the mass, 30 cases:
     the two demands of 654 still meet in 27, at a leak from 2.03 to 2.77 (654's sharp plane: 2.48).  The other three
     are one shape with a hollow middle: there the energy stays above what the window allows.  At the sharp plane's leak
     the energy is -7.8 to 0.7, not the 65 that 654 feared.
  T4 (computed) With the mass the same all the way through, a leak exists however thick the plane is; as the plane
     thickens it goes to 1.98, the lowest leak the relation allows.
  T5 (computed) G moves by 2 s0 t/l, so nothing seen can tell: at 1e-19 m, one part in 1e13 or less.
  T6 (deduced) So the leak exists, but its size needs the plane's inside, which the theorem does not have yet.  The
     relation between mass and leak does not depend on it.  No register row changes.
  [Item 658, two corrections (ell_maker.py).  The register does hold one smooth plane, B5b's wall (b5b_wall.py, 441),
  and it is the kink; it shows that such a plane can exist, not that ours is one.  And the search here stopped at a leak
  of 3.4: over 649's whole range 21 forms allow a second leak, up to 6.04, and the same three still have none.]

python3 ell_thick.py [--selftest | --mutants]
"""
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import erf, gamma, kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

warnings.filterwarnings("ignore")
MUT = {}
WORDS = ("I accept two leaks", "test the plane's thickness")
DARK, TOP = 0.0121, 0.0332                                  # 16 pi^2 rho l^4 / hbar c at 8.24 um and at 10.607 um


def lcosh(s):
    return np.logaddexp(s, -s) - math.log(2)


# slope g, its integral G, its derivative g', and s0 with G -> s - s0 far out
SHAPES = {
    "kink": (np.tanh, lcosh, lambda s: 1 / np.cosh(s) ** 2, math.log(2)),
    "gauss": (erf, lambda s: s * erf(s) + (np.exp(-s * s) - 1) / math.sqrt(math.pi),
              lambda s: 2 / math.sqrt(math.pi) * np.exp(-s * s), 1 / math.sqrt(math.pi)),
    "hollow": (lambda s: np.tanh(s) ** 3, lambda s: lcosh(s) - np.tanh(s) ** 2 / 2,
               lambda s: 3 * np.tanh(s) ** 2 / np.cosh(s) ** 2, math.log(2) + 0.5),
    "wide": (lambda s: np.tanh(s / 1.5), lambda s: 1.5 * lcosh(s / 1.5), lambda s: 1 / 1.5 / np.cosh(s / 1.5) ** 2,
             1.5 * math.log(2))}
SPREADS = (1 / 3, 0.5, 1.0, 2.0, 3.0)                        # how much narrower the leak is than the bend
MON = [(i, j) for j in range(3) for i in range(5 - 2 * j)]   # the fourth order is a polynomial in b and M^2
PTS = [(0, 0.), (1, -1.), (2, -2.), (3, -3.), (4, 0.), (1, 2.), (2, 1.), (-1, -3.), (3, 1.5)]


def run(b, m2):
    return (16 * m2 ** 2 - 64 * m2 * b * b + 128 * m2 * b + 24 * m2 + 32 * b ** 4 - 192 * b ** 3 + 192 * b * b
            + 48 * b + 27) / 128


def bends(x, m2):
    """The sharp plane's bend, order by order in t/l: P[n] as {power of z: coefficient}."""
    zero, p = np.zeros_like(x), [{0: x}]
    for n in range(1, 5):
        d = {n: x * x * 2 ** n / math.factorial(n)}
        if n == 2:
            d[0] = d.get(0, zero) + m2 + 4
        for i in range(1, n):
            for a, ca in p[i].items():
                for c, cc in p[n - i].items():
                    d[a + c] = d.get(a + c, zero) - ca * cc
        v = {}
        for j in range(n + 3):
            for k, c in d.items():
                v[k] = v.get(k, zero) + c * (1 / (2 * x)) ** (j + 1)
            d = {k - 1: k * c for k, c in d.items() if k > 0}
            if not d:
                break
        p.append(v)
    return p


def at(p, z):
    return sum(c * z ** k for k, c in p.items())


def log4(c):
    a, b, c3, d = c
    return d - (a * c3 + b * b / 2) + a * a * b - a ** 4 / 4


def fourth(x, b, m2, shape, spread, soft, h=0.0025, far=13.0):
    """x^3 times the fourth order in t/l of ln(smooth plane / sharp plane), at wave number x/t.  soft: the field's mass
    goes as the bending squared.  A shape may carry a fifth entry, the leak's own spread, where it is not the bend's."""
    g, big, dg, s0 = SHAPES[shape][:4]
    leak = SHAPES[shape][4] if len(SHAPES[shape]) > 4 else dg
    p = bends(x, m2)
    far = far / min(spread, 1)
    n = int(round(far / h))
    h = far / n
    two = 2 if not MUT.get("bend") else 1.9

    def f(s, d):
        z = s - s0
        k = [at(p[i], z) for i in range(1, 4)]
        gs, g1, g2 = float(big(s)), float(g(s)), float(dg(s))
        dq = [x * x * 2 ** m / math.factorial(m) * (gs ** m - z ** m) for m in range(1, 5)]
        dq[0] = dq[0] + b * spread * float(leak(spread * s)) - two * g2
        dq[1] = dq[1] + (4 + (m2 if soft else 0)) * (g1 * g1 - 1)
        a, c, e = d[0], d[1], d[2]
        return np.array([2 * x * a - dq[0], 2 * x * c + 2 * k[0] * a + a * a - dq[1],
                         2 * x * e + 2 * (k[0] * c + k[1] * a + a * c) - dq[2],
                         2 * x * d[3] + 2 * (k[0] * e + k[2] * a + a * e) + 2 * k[1] * c + c * c - dq[3], d[3]])
    d = np.zeros((5,) + x.shape)
    for i in range(n):
        s = far - i * h
        k1 = f(s, d)
        k2 = f(s - h / 2, d - h / 2 * k1)
        k3 = f(s - h / 2, d - h / 2 * k2)
        d = d - h / 6 * (k1 + 2 * k2 + 2 * k3 + f(s - h, d - h * k3))
    v0 = [(at(p[m], -s0) + d[m - 1]) / x for m in range(1, 5)]
    t = [at(p[m], 0.0) / x for m in range(1, 5)]
    t[0] = t[0] + (b - 2) / x
    inner = -sum(c * (-s0) ** (k + 1) / (k + 1) for k, c in p[4].items())
    return x ** 3 * (log4(v0) - log4(t) - d[4] + inner)


def smooth(pairs, shape, spread=1.0, soft=True, x0=6.0, x1=15.0, nt=9):
    """The finite part over all waves: powers dropped, the log kept at the plane's own thickness."""
    q, w = [], []
    for lo, hi, n in ((0, 1, 10), (1, x0, 16)):
        a, c = np.polynomial.legendre.leggauss(n)
        q, w = np.concatenate([q, (hi - lo) / 2 * a + (hi + lo) / 2]), np.concatenate([w, (hi - lo) / 2 * c])
    xf = np.linspace(x0, x1, 28)
    xs = np.tile(np.concatenate([q, xf]), (len(pairs), 1))
    bs, ms = (np.array([p[i] for p in pairs], float)[:, None] * np.ones_like(xs) for i in (0, 1))
    val, out = fourth(xs, bs, ms, shape, spread, soft), []
    for (b, m2), v in zip(pairs, val):
        log = run(b, m2) - (0 if soft else m2 * m2 / 8)
        pw = [4, 2, 0] + [-k for k in range(2, nt - 1)]
        a = np.array([xf ** (p - 4.0) for p in pw]).T
        size = abs(a).max(axis=0)
        c = np.linalg.lstsq(a / size, (v[26:] - log / xf) / xf ** 4, rcond=None)[0] / size
        out.append((w * v[:26]).sum() - log * math.log(x0) - sum(k * x0 ** (p + 1) / (p + 1) for k, p in zip(c, pw)))
    return out


def sharp(b, m2, cut=60.0):
    """The sharp plane's finite part, with its waves cut at 1/l and their powers dropped."""
    nu = math.sqrt(4 + m2)

    def tail(n):
        c = [1.0]
        for k in range(1, 6):
            c.append(c[-1] * (4 * n * n - (2 * k - 1) ** 2) / (8 * k))
        return np.array(c)
    s = tail(nu - 1)
    s[1:] += (nu - 2 + b) * tail(nu)[:-1]
    a = [0.0] * 6
    for n in range(1, 6):
        a[n] = s[n] - sum(k * a[k] * s[n - k] for k in range(1, n)) / n

    def ln(x):
        return math.log(math.sqrt(2 / math.pi / x) * (x * kve(nu - 1, x) + (nu - 2 + b) * kve(nu, x)))
    low = quad(lambda x: x ** 3 * ln(x), 0, 1, epsabs=1e-11)[0]
    high = quad(lambda x: x ** 3 * (ln(x) - sum(a[n] / x ** n for n in range(1, 5))), 1, cut, epsabs=1e-9, limit=200)[0]
    return low + high + a[5] / cut - sum(a[n] / (4 - n) for n in range(1, 4))


def tie(b, high=False):
    return el.tie(b, high) + (0.1 if MUT.get("tie") else 0)


def direct(x, b, m2, shape="kink", orders=10):
    """The same fourth order, from full solutions at finite thickness."""
    g, big, dg, s0 = SHAPES[shape]
    nu, es, rows = math.sqrt(4 + m2), np.linspace(0.03, 0.27, 13), []
    for e in es:
        def ln_k(z):
            y = x / e * math.exp(e * z)
            return math.log(kve(nu, y)) - y

        def bend(z):
            y = x / e * math.exp(e * z)
            return e * (y * kve(nu - 1, y) / kve(nu, y) + nu)
        far = 14.0
        s = solve_ivp(lambda s, v: [v[0] ** 2 - x * x * math.exp(2 * e * float(big(s))) - e * (b - 2) * float(dg(s))
                                    - e * e * (m2 + 4 * float(g(s)) ** 2), v[0]], (far, 0), [bend(far - s0), 0],
                      method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1]
        rows.append(math.log(s[0]) - math.log(bend(0) + e * (b - 2)) - s[1] - (ln_k(0) - ln_k(far - s0)) - x * s0)
    u = es / es[-1]
    c = np.linalg.lstsq(np.array([u ** k for k in range(1, orders + 1)]).T, np.array(rows), rcond=None)[0]
    return x ** 3 * c[3] / es[-1] ** 4


B0 = brentq(lambda b: (24 + 128 * b - 64 * b * b) ** 2 - 64 * (32 * b ** 4 - 192 * b ** 3 + 192 * b * b + 48 * b + 162),
            1.9, 2.1)
LINE = np.linspace(-1.2, 1.0, 111)                           # both halves of the tie: below 0 the lower mass^2


def point(u):
    b = B0 + u * u + 1e-9
    return b, tie(b, u > 0)


def case(a):
    shape, spread, soft, flat = a
    mat = np.array([[b ** i * m ** j for i, j in MON] for b, m in PTS])
    c = np.linalg.solve(mat, smooth(PTS, shape, spread, soft)) if not MUT.get("sharp") else np.zeros(9)

    def add(b, m):
        return sum(k * b ** i * m ** j for k, (i, j) in zip(c, MON))

    def total(u, lam=0.0):
        b, m = point(u)
        return 5 * (flat[0] + add(0, 0)) + sharp(b, m) + add(b, m) - (0 if soft else m * m / 8 * lam)
    vals = np.array([flat[1][i] + add(*point(u)) for i, u in enumerate(LINE)]) + 5 * (flat[0] + add(0, 0))
    masses = np.array([point(u)[1] for u in LINE])

    def meets(lam=0.0):
        v = vals - DARK - (0 if soft else masses ** 2 / 8 * lam)
        return [tuple(point(brentq(lambda u: total(u, lam) - DARK, LINE[i], LINE[i + 1], xtol=1e-6)))
                for i in range(len(v) - 1) if v[i] * v[i + 1] < 0]
    track = [min(meets(lam)) for lam in (0, 3, 10, 30)] if not soft else []
    ours = total(-math.sqrt(2.4821 - B0))                      # the energy at the leak the sharp plane gave us
    return shape, spread, soft, sorted(meets()), float(vals.min()), float(vals[LINE > 0].min()), track, float(ours)


def compute(spreads=SPREADS):
    text = el._item(657)
    o = {"words": all(w in text for w in WORDS)}
    names = ("kink", "gauss", "hollow")
    o["zero"] = max(abs(smooth([(1.5, -3.75)], s)[0]) for s in names)
    x = np.array([[1.5]])
    o["direct"] = (float(fourth(x, 2.5 + 0 * x, -2.7 + 0 * x, "kink", 1.0, False)[0, 0]), direct(1.5, 2.5, -2.7))
    two = [(0, 0.), (2.5, tie(2.5))]
    o["thick"] = []
    for soft in (True, False):
        a, b = smooth(two, "kink", soft=soft), smooth(two, "wide", soft=soft)
        o["thick"].append(5 * (b[0] - a[0]) + b[1] - a[1])
    o["kappa"] = -tie(2.5) ** 2 / 8 * math.log(1.5)
    flat = (sharp(0, 0.), [sharp(*point(u)) for u in LINE])
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        o["cases"] = pool.map(case, [(s, r, m, flat) for m in (True, False) for s in names for r in spreads])
    e = 1e-4
    o["g"] = (e * math.sqrt(math.pi) * gamma(e) / gamma(e + 0.5) - 1) / e, 2 * math.log(2)
    o["small"] = max(2 * SHAPES[s][3] for s in names) * 1e-19 / 8.24e-6
    return o


def checks(o):
    r = [("T0", "read", "M's word 657", o["words"])]
    r.append(("T1", "computed", "the control field's energy: 0 to within %.0e, three shapes; fourth order %.5f against "
              "%.5f solved directly" % (o["zero"], *o["direct"]), o["zero"] < 1e-3
              and abs(o["direct"][0] - o["direct"][1]) < 1.5e-3))
    a, b = o["thick"]
    r.append(("T2", "computed", "a plane 1.5 times as thick changes the energy by %.4f with the mass from the bending; "
              "by %.4f with the mass the same throughout, against %.4f" % (a, b, o["kappa"]),
              abs(a) < 2e-3 and abs(b - o["kappa"]) < 2e-3))
    c = o["cases"]
    first = [x[3][0][0] for x in c if x[3]]
    miss = [x for x in c if not x[3]]
    r.append(("T3", "computed", "%d of %d cases have a leak, from %.2f to %.2f; none on the tie's upper half, which "
              "stays above %.1f; %d fail, all hollow, energy never under %.3f, so l at least %.1f um; at the sharp "
              "plane's leak the energy is %.1f to %.1f" % (
                  len(first), len(c), min(first), max(first), min(x[5] for x in c), len(miss),
                  min([x[4] for x in miss] or [0]), min([el.ell(x[4]) or 0 for x in miss] or [0]),
                  min(x[7] for x in c), max(x[7] for x in c)),
              len(first) == 27 and len(c) == 30 and 2.0 < min(first) < 2.06 and 2.75 < max(first) < 2.79
              and all(x[0] == "hollow" and x[2] and x[4] > TOP for x in miss) and min(x[5] for x in c) > 1))
    k = [x[6] for x in c if x[6]]
    ends = [t[-1] for t in k]
    r.append(("T4", "computed", "mass the same throughout, plane e^30 thicker than the bulk's cut: a leak in all %d, "
              "from %.2f to %.2f, mass^2 %.2f to %.2f" % (len(k), min(e[0] for e in ends), max(e[0] for e in ends),
                                                         min(e[1] for e in ends), max(e[1] for e in ends)),
              len(k) == 15 and all(len(t) == 4 for t in k)))
    r.append(("T5", "computed", "G moves by %.4f t/l for the kink, exactly 2 ln 2 = %.4f; at 1e-19 m by at most %.0e" % (
        *o["g"], o["small"]), abs(o["g"][0] - o["g"][1]) < 1e-3 and o["small"] < 1e-13))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("bend", "tie", "sharp"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute((1.0,))) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        want = {"bend": "T1", "tie": "T2", "sharp": "T3"}[m]
        caught += want in bad
        print("  mutant %-6s %s" % (m, "caught by " + ", ".join(bad) if want in bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--cases" in sys.argv:
        for row in compute()["cases"]:
            print(row[0], "%.2f" % row[1], "soft" if row[2] else "same", ["%.4f %.4f" % x for x in row[3]],
                  "least %.3f" % row[4], "ours %.2f" % row[7], ["%.3f %.3f" % x for x in row[6]])
        sys.exit(0)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
