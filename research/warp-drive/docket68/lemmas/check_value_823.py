#!/usr/bin/env python3
"""check_value_823.py -- item 823, with M's 827: the second reader's sums on VALUE-823.  Page: CHECK-VALUE-823.md.
Own code, own road; nothing of value_823.py or of the record's scripts is imported.
  read:     K1 (M's words, from the rulings file)
  exact:    K3 (the free unrest and the value), K10 (value, depth, gravity one fact; what locks do), K12 (the 96 ways)
  computed: K2 (654's balance; control: INSIDE-702's table), K4 (the weight), K5 (the swing that was left out, thin
            plane), K6 (the seventh), K7 (a seventh with a mass of its own), K8 (where the bulk's face comes to lie),
            K9 (own gravity with weight), K11 (the match), K13 (the seventh's unrest between two planes), K16 (hump)
  estimate: K14 (table; charges), K15 (the weight that hides the gap's wave, by DEPTH-823's law)
  assumed:  638's shape at rest, spin 0, six copies that end on our plane, leaks alike in the flat chart
How the balance is done: waves as short as our plane is thick are solved for complex thicknesses t on a small circle,
and the fourth power of t is read off by Cauchy's sum; longer waves by Bessel functions, or by their own equation.
Units: l = 1; M2 mass^2; eps = -2 + sqrt(4 + M2); b leak; u = 8 pi G5 v^2; energies hbar c/(16 pi^2 l^4).
Run: python3 check_value_823.py [--selftest | --mutants | --time]
"""

import itertools
import math
import os
import sys
import time
import warnings

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, fsolve
from scipy.special import hankel1, ive, kve

warnings.filterwarnings("ignore")
PI = math.pi
G, C, HB, EV = 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
HC, LP, DARK = HB * C, math.sqrt(HB * G / C**3), 5.25e-10
SMALL, LARGE, XD = 0.667e-9, 10.607e-6, 2**-0.5
RULINGS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "M-RULINGS-2026-10-03.md")
MEMO = {}


def gl(cuts, n):
    a, w = np.polynomial.legendre.leggauss(n)
    z = list(zip(cuts, cuts[1:]))
    return (
        np.concatenate([(q - p) / 2 * a + (q + p) / 2 for p, q in z]),
        np.concatenate([(q - p) / 2 * w for p, q in z]),
    )


eps = lambda m: -2 + math.sqrt(4 + m)
ell_um = lambda D: 88.1 * (D / (16 * PI**2)) ** 0.25
# ------------------------------------------------------------ waves inside our plane: the fourth power of its thickness
NC = 16
KI, WI = gl((0.02, 0.1, 0.3, 1, 2.5, 5), 8)
XT = np.linspace(5, 14, 18)
KA = np.concatenate([KI, XT])
KL, WL = gl((0, 0.02, 0.1, 0.3, 1), 12)
KH, WH = gl((1, 2, 4, 8, 16, 30), 12)
KK = np.concatenate([KL, KH, [30.0]])
KB, WB = gl((0, 0.01, 0.05, 0.2, 0.6, 1.5, 4, 10, 30, 100, 400, 1500), 20)


def order4(cases, kap, u=0.0, e=0.9, S=14.0, n=700):
    """cases: (b, M2) or None for gravity; the fourth coefficient of ln(even) and ln(odd) for each wave"""
    kap = np.asarray(kap)
    rad = np.minimum(0.04, 0.15 * kap)
    ph = np.exp(2j * PI * (np.arange(NC // 2) + 0.5) / NC)
    t = (rad[:, None] * ph[None, :]).ravel()
    k = np.repeat(kap, len(ph))
    r = e * u / 6 / (1 + e * u / 6)
    h = S / (2 * n)
    x = np.arange(2 * n + 1) * h
    if u == 0:
        sg = np.repeat(x[:, None], len(t), 1) + 0j
        L = np.repeat((x + np.log1p(np.exp(-2 * x)) - math.log(2))[:, None], len(t), 1) + 0j
    else:
        sg = np.zeros((2 * n + 1, len(t)), complex)
        L = sg.copy()
        y = np.zeros((2, len(t)), complex)
        f = lambda y: np.array([(1 - r) + r * np.exp(2 * e * t * y[1]), np.tanh(y[0])])
        for i in range(2 * n):
            a = f(y)
            b = f(y + h / 2 * a)
            c = f(y + h / 2 * b)
            d = f(y + h * c)
            y = y + h / 6 * (a + 2 * b + 2 * c + d)
            sg[i + 1], L[i + 1] = y
    grow = r * np.exp(2 * e * t * L)
    rho = 1 - r + grow
    T = np.tanh(sg)
    g = 1 - T * T
    a = np.exp(-t * ((1 - r) * L + r * np.expm1(2 * e * t * L) / (2 * e * t)))
    base = 3.75 * (t * T * rho) ** 2 - 1.5 * t * (g * rho**2 + T * 2 * e * t * T * grow)

    def part(c, inner):
        if c is None:
            return 0
        b, m = c
        if inner:
            return t * t * T * T * (m if u == 0 else e * e - 4 * e * rho) + t * g * (b if u == 0 else b - e + e * rho)
        return m

    P = np.array([a**2 * (base + part(c, True)) for c in cases])
    yS = t * L[-1]

    def q(y):
        z = r * np.exp(2 * e * y)
        w = 1 - r + z
        o = 3.75 * w * w - 3 * e * z
        return np.array([o + (0 if c is None else c[1] if u == 0 else e * e - 4 * e * w) for c in cases]), w

    af = lambda y: np.exp(-((1 - r) * y + r * np.expm1(2 * e * y) / (2 * e)))
    U = lambda y: af(y) ** 2 * q(y)[0]
    s = 1e-3
    aS, U0 = af(yS), U(yS)
    v = [U(yS + j * s) for j in (-2, -1, 1, 2)]
    d1 = (v[0] - 8 * v[1] + 8 * v[2] - v[3]) / (12 * s)
    d2 = (-v[0] + 16 * v[1] - 30 * U0 + 16 * v[2] - v[3]) / (12 * s * s)
    Uz, Uzz = aS * d1, aS * (aS * d2 - aS * q(yS)[1] * d1)
    I1 = I2 = 0
    for p, w in zip(*np.polynomial.legendre.leggauss(12)):
        y = yS * (p + 1) / 2
        qq, aa = q(y)[0], af(y)
        I1, I2 = I1 - w / 2 * yS * aa * qq, I2 - w / 2 * yS * aa**3 * qq**2
    W = k + t**2 * U0 / (2 * k) + t**3 * Uz / (4 * k**2) + t**4 * (Uzz - U0**2) / (8 * k**3)
    N = (
        t * I1 / (2 * k)
        - t**2 * U0 / (4 * k**2)
        - t**3 * (Uz + I2) / (8 * k**3)
        - t**4 * (Uzz - 2 * U0**2) / (16 * k**4)
    )
    H = 2 * h
    f = lambda i, W: ((W * W - k * k - P[:, i]) / a[i], -(W - k) / a[i])
    for i in range(2 * n, 0, -2):
        A = f(i, W)
        B = f(i - 1, W - H / 2 * A[0])
        D = f(i - 1, W - H / 2 * B[0])
        E = f(i - 2, W - H * D[0])
        W, N = (W - H / 6 * (A[0] + 2 * B[0] + 2 * D[0] + E[0]), N - H / 6 * (A[1] + 2 * B[1] + 2 * D[1] + E[1]))
    pick = lambda z: 2 * (z.reshape(len(cases), len(kap), -1) * ph**-4).real.sum(-1) / NC / rad**4
    return pick(np.log(W / k) + N), pick(N)


def logser(x):
    ln, p = np.zeros(5), np.eye(5)[0]
    for j in range(1, 5):
        p = np.convolve(p, x)[:5]
        ln += (-1) ** (j + 1) * p / j
    return ln[1:]


def cser(nu):
    m, s = 4 * nu * nu, [1.0]
    for j in range(1, 5):
        s.append(s[-1] * (m - (2 * j - 1) ** 2) / (8 * j))
    return logser(np.array([0] + s[1:]))


def wser(nu, b):
    c = nu * nu - 0.25
    return logser(np.array([0, b - 1.5, c / 2, -c / 2, (6 * c - c * c) / 8]))


def fin(o4, c4):
    y = KA**3 * o4
    n = len(KI)
    pw = [2, 0, -2, -4, -6]
    a = np.array([(XT / 5) ** float(p) for p in pw]).T
    c = np.linalg.lstsq(a, y[..., n:].T, rcond=None)[0]
    c4 = np.asarray(c4)[..., None]
    return (
        (WI * (y[..., :n] - np.where(KI < 1, c4 / KI, 0))).sum(-1)
        - sum(5 * c[i] / (p + 1) for i, p in enumerate(pw))
        + (y[..., 0] - c4[..., 0] / KI[0]) * 0.02
    )


def fthin(l, c):
    m = len(KL)
    cut = lambda k: sum(c[i] * k ** -(i + 1.0) for i in range(4))
    return (
        (WL * KL**3 * l[:m]).sum()
        + (WH * KH**3 * (l[m:-1] - cut(KH))).sum()
        + (l[-1] - cut(30.0)) * 30.0**4
        - c[0] / 3
        - c[1] / 2
        - c[2]
    )


lnh = lambda nu, k: np.log(np.sqrt(2 * k / PI) * kve(nu, k))
fall = lambda nu, k: k * kve(abs(nu - 1), k) / kve(nu, k) + nu - 0.5
MON = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (1, 1), (2, 1), (0, 2)]


def polys():
    if "p" not in MEMO:
        pts = [(b, m) for b in (-1.0, 0.4, 1.8, 3.2, 4.6) for m in (-3.6, -1.5, 1.5)]
        E, O = order4([None] + pts, KA)
        nb = [(2.0, 0.0)] + [(math.sqrt(4 + m), b) for b, m in pts]
        a = np.array([[b**i * m**j for i, j in MON] for b, m in pts])
        FE = fin(E, [(wser(n, b) + cser(n))[3] for n, b in nb])
        FO = fin(O, [cser(n)[3] for n, _ in nb])
        MEMO["p"] = FE[0], FO[0], *(np.linalg.lstsq(a, F[1:], rcond=None)[0] for F in (FE, FO))
    return MEMO["p"]


def one(b, m, odd=False):
    nu = math.sqrt(4 + m)
    c = cser(nu) + (0 if odd else wser(nu, b))
    p = polys()[3 if odd else 2]
    l = lnh(nu, KK) + (0 if odd else np.log((fall(nu, KK) + b - 1.5) / KK))
    return np.array([fthin(l, c) + sum(q * b**i * m**j for q, (i, j) in zip(p, MON)), c[3]])


def gravity():
    p, c0 = polys(), cser(2.0)
    c = c0 + wser(2.0, 0.0)
    return (
        np.array([fthin(lnh(2.0, KK) + np.log((fall(2.0, KK) - 1.5) / KK), c) + p[0], c[3]]),
        np.array([fthin(lnh(2.0, KK), c0) + p[1], c0[3]]),
    )


def total(b, m, A, seventh=None, sides=2):
    e, o = gravity()
    s = 6 * (e + o if sides == 2 else e) + sum(one(b + A * math.cos(PI * k / 3), m) for k in range(6))
    if seventh:
        b7, m7 = seventh(b, m)
        s = s + one(b7, m7) + one(b7, m7, True)
    return s


def rest(A, seventh=None, seeds=(), sides=2):
    """654's two demands: nothing left over, the same for every witness.  A None: the swing's end"""
    top = lambda p: (1 - 1e-9) * (p[0] + eps(p[1])) if A is None else A

    def f(p):
        bad = p[1] < -3.99 or p[0] + eps(p[1]) < top(p) or top(p) <= 0
        return np.array([9.0, 9.0]) if bad else total(p[0], p[1], top(p), seventh, sides)

    for s0 in list(seeds) + [(2.33, -2.95), (2.64, -2.98), (3.2, -2.7), (3.5, -2.5), (3.564, -2.447)]:
        s, _, ok, _ = fsolve(f, s0, xtol=1e-10, full_output=True)
        if ok == 1 and max(map(abs, f(s))) < 1e-6:
            return float(s[0]), float(s[1]), float(top(s))


def height(b, m, A):
    X = np.maximum((fall(math.sqrt(4 + m), KB) - 1.5 + b) / A, 1)
    return float((WB * KB**3 * np.log1p(2 / (np.cosh(6 * np.arccosh(X)) - 1))).sum())


same = lambda b, m: (b, m)
# -------------------------------------------------------------- long waves in the run with the value's weight


class Run:
    def __init__(s, e, u):
        s.e, s.r = e, e * u / 6 / (1 + e * u / 6)
        s.al = lambda y: (1 - s.r) * y + s.r * np.expm1(np.minimum(2 * e * y, 600)) / (2 * e)

    def q(s, y, kind):
        e, x = s.e, s.r * np.exp(np.minimum(2 * s.e * y, 600))
        R, R1, R2 = 1 - s.r + x, 2 * e * x, 4 * e * e * x
        if kind != "mix":
            return 3.75 * R * R - 1.5 * R1 + (0 if kind == "gravity" else e * e - 4 * e * R)
        g = 1.5 * R + R1 / R - e
        return g * g + 1.5 * R1 + R2 / R - (R1 / R) ** 2 - R * g  # gravity and value as one

    def solve(s, kind, ks=KK, n=1500):
        Y = np.linspace(0, 40, 400001)
        h, a = Y[1], np.exp(-np.minimum(s.al(Y), 700))
        Q = np.nan_to_num(s.q(Y, kind))
        tail = lambda f: np.append(np.cumsum(((f[1:] + f[:-1]) / 2 * h)[::-1])[::-1], 0)
        T1, T2 = tail(np.where(a > 1e-200, a * Q, 0)), tail(np.where(a > 1e-100, a**3 * Q * Q, 0))
        U = a * a * Q
        Uz = a * np.gradient(U, h, edge_order=2)
        Uzz = a * np.gradient(Uz, h, edge_order=2)
        k = ks
        i = np.minimum((np.interp(np.log(np.maximum(50 / k, 1)), s.al(Y), Y) / h).astype(int), len(Y) - 1)
        W = k + U[i] / 2 / k + Uz[i] / 4 / k**2 + (Uzz[i] - U[i] ** 2) / 8 / k**3
        N = T1[i] / 2 / k - U[i] / 4 / k**2 - (Uz[i] + T2[i]) / 8 / k**3 - (Uzz[i] - 2 * U[i] ** 2) / 16 / k**4
        y = Y[i]
        H = y / n

        def f(y, W):
            b = np.exp(-s.al(y))
            return (W * W - k * k) / b - b * s.q(y, kind), -(W - k) / b

        for _ in range(n):
            A = f(y, W)
            B = f(y - H / 2, W - H / 2 * A[0])
            D = f(y - H / 2, W - H / 2 * B[0])
            E = f(y - H, W - H * D[0])
            W, N, y = (
                W - H / 6 * (A[0] + 2 * B[0] + 2 * D[0] + E[0]),
                N - H / 6 * (A[1] + 2 * B[1] + 2 * D[1] + E[1]),
                y - H,
            )
        return (
            W,
            N,
            np.array([T1[0] / 2, -U[0] / 4, -(Uz[0] + T2[0]) / 8, -(Uzz[0] - 2 * U[0] ** 2) / 16]),
            np.array([U[0] / 2, Uz[0] / 4, (Uzz[0] - U[0] ** 2) / 8]),
        )


def weighed(A, b, m, u):
    e = -eps(m)
    run = Run(e, u)
    lv = [(b + A, 1), (b + A / 2, 2), (b - A / 2, 2), (b - A, 1)]
    E, O = order4([None] + [(x, m) for x, _ in lv], KA, u, e)
    Wg, Ng, cg, wg = run.solve("gravity")
    c = cg + logser(np.array([0, -1.5, *wg]))
    s = 6 * np.array(
        [
            fthin(np.log((Wg - 1.5) / KK) + Ng, c) + fin(E[:1], [c[3]])[0] + fthin(Ng, cg) + fin(O[:1], [cg[3]])[0],
            c[3] + cg[3],
        ]
    )
    Wp, Np, cp, wp = run.solve("copy")
    for i, (x, n) in enumerate(lv):
        c = cp + logser(np.array([0, x - 1.5, *wp]))
        s = s + n * np.array([fthin(np.log((Wp + x - 1.5) / KK) + Np, c) + fin(E[i + 1 : i + 2], [c[3]])[0], c[3]])
    return s


def jac(A, b, m, h=1e-4):
    return np.array(
        [(total(b + h, m, A) - total(b - h, m, A)) / 2 / h, (total(b, m + h, A) - total(b, m - h, A)) / 2 / h]
    ).T


def mixed(b, m, u, flat=False):
    """the one swing along the value: a copy that ignores gravity, and the true one, thin plane.  The true one's edge
    rule is (b + eps)(F' + 2 bend F) = k^2 F for gravity's own part F (from the plane's junction)"""
    e = -eps(m)
    be = b - e
    run = Run(e, u)
    W, N, c, w = run.solve("copy")
    c = c + logser(np.array([0, b - 1.5, *w]))
    P = np.log((W + b - 1.5) / KK) + N
    W, N, d, w = run.solve("mix")
    X = np.log(1 + be * (W + 1.5 - e) / (KK**2 if not flat else KK * (KK + 1))) + N
    d = d + logser(np.array([0, be, be * (1.5 - e), be * w[0], be * w[1]]))
    return np.abs(P - X).max(), np.array([fthin(X, d) - fthin(P, c), d[3] - c[3]])


def ktot(b0, b1, e, x):
    n = 2 * (2 + e)
    k = n * x**n / (1 - x**n)
    return 1 / (1 / b0 + 1 / k + 1 / (b1 * x**n))


need = lambda l, k, x=XD, s=2 / 3: (l / 5e-5) ** 2 * 3 * s * x * x / (1 - s * x * x / 2) / k


# ------------------------------------------------------------------------------------------------ checks
def k1(mut=False):
    """M never ruled that the field rests at nought; and what M did say"""
    t = open(RULINGS, encoding="utf-8").read().split("\n")
    at = {}
    for i, l in enumerate(t):
        n = l.split(". **")[0]
        if ". **" in l and n.isdigit():
            at.setdefault(int(n), i)
    o = sorted(at.values()) + [len(t)]
    item = lambda n: " ".join(" ".join(t[at[n] : o[o.index(at[n]) + 1]]).split())
    said = {
        649: "a separate field that lives in the bulk alongside gravity",
        650: "It's our universe's own number, each",
        654: "set gravity's own leak to zero",
        656: "both, they are the same",
        667: "we need to derive it",
        673: "gravity can never be 0, only near zero",
        691: "value is half of what ours is",
        785: "in whatever strength",
        827: "the question is why the values differ, and we have answered that",
    }
    if mut:
        said[660] = "zero everywhere"  # wrong: M said yes to a nought
    ok = all(v in item(n) for n, v in said.items())
    bad = []
    for n in range(649, 703):  # does a question or answer hold it?
        s = item(n)
        for w in ("zero everywhere", "simply zero", "rests at", "at nought", "field is zero", "field at zero"):
            if w in s:
                bad.append((n, w))
    return (
        ok and not bad,
        (
            "M's words are where the page has them; in items 649 to 702 no question and no answer has the "
            "separate field at nought; 654's yes is to 'set gravity's own leak to zero'"
        ),
    )


def k2(mut=False):
    want = {
        0.2: (3.51, -2.51, 4.2e-8),
        0.5: (3.24, -2.74, 1.4e-5),
        1.0: (2.64, -2.98, 0.0022),
        1.3: (2.38, -2.92, 0.020),
    }
    e, o = gravity()
    got = {A: rest(A, sides=1 if mut else 2) for A in want}
    ok = all(got.values())
    ok = ok and all(
        abs(got[A][0] - w[0]) < 0.01 and abs(got[A][1] - w[1]) < 0.015 and abs(height(*got[A]) / w[2] - 1) < 0.05
        for A, w in want.items()
    )
    q = rest(None, sides=1 if mut else 2)
    L = ell_um(height(*q)) if q else 0
    ok &= abs(L - 10.66) < 0.05
    return (
        ok,
        "gravity's two kinds %.3f, %.3f (702: 0.316, -0.791); leak, mass^2 at swings 0.2, 0.5, 1, 1.3: %s; the end "
        "at %.2f, l %.2f um"
        % (e[0], o[0], "; ".join("%.2f, %.2f" % got[A][:2] if got[A] else "none" for A in want), q[2] if q else 0, L),
    )


def k3(mut=False):
    import sympy as sp

    f, v, th, b, A, e = sp.symbols("f v theta b A eps")
    lk = b + A * sp.cos(th)
    s = lk * (f - (v if not mut else 0)) ** 2 / 2 - e * v * f + e * f**2 / 2
    at = {f: v}
    H = [sp.simplify(sp.diff(s, p, q).subs(at)) for p, q in ((f, f), (f, th), (th, th))]
    return (
        v not in H[0].free_symbols and H[1] == 0 and H[2] == 0,
        "the plane's part at the fit: its bend is %s, no v in it; the light field's pull on the value and its own are "
        "nought.  So a free unrest can't know v (exact, no weight)"
        % H[0],
    )


def k4(mut=False):
    o = {}
    for A, u in ((1.0, 0.3), (0.02, 0.3)):
        b, m, _ = rest(A)
        J = jac(A, b, m)
        z = weighed(A, b, m, 0.0)
        o[A] = -np.linalg.solve(J if not mut else J.T, (weighed(A, b, m, u) - z) / u), z
    s = o[1.0][0]
    ok = abs(s[0] + 0.48) < 0.02 and abs(s[1] + 0.24) < 0.02 and abs(o[1.0][1][0]) < 0.06
    return (
        ok,
        "weight u moves the mean leak and mass^2 by %+.2f u, %+.2f u at a swing of 1 (as the page has it), but by "
        "%+.2f u, %+.2f u at the small swings of extreme ultraviolet" % (*s, *o[0.02][0]),
    )


def k5(mut=False):
    b, m, _ = rest(1.0)
    same0 = mixed(b, m, 0.0, mut)[0]
    J = jac(1.0, b, m)
    d = -np.linalg.solve(J, mixed(b, m, 0.3, mut)[1] / 0.3)
    b2, m2, _ = rest(0.02)
    d2 = -np.linalg.solve(jac(0.02, b2, m2), mixed(b2, m2, 0.3, mut)[1] / 0.3)
    MEMO["mix"] = d
    ok = same0 < 1e-8 and 0.1 < d[0] < 0.25 and 0.2 < d[1] < 0.4
    return (
        ok,
        "the swing along the value, tied to gravity, in our plane's thin limit: at u = 0 the same as a plain copy to"
        " %.0e; with weight it moves the leak by %+.2f u and mass^2 by %+.2f u more (small swing: %+.2f, %+.2f). So"
        " with it the shift is some -0.3 u and +0.05 u: one of 18, and as large as all the rest" % (same0, *d, *d2),
    )


def k6(mut=False):
    q = rest(None, same if not mut else (lambda b, m: (5.0, m)))
    one7 = rest(1.0, same)
    if not q:
        return False, ""
    ends = {}
    for A in (0.001, 1.0):
        last = rest(A, lambda b, m: (3.0, m))[:2]
        for b7 in np.arange(3.1, 4.3, 0.1):
            r = rest(A, lambda b, m: (b7, m), [last])
            if not r:
                break
            last = r[:2]
        ends[A] = b7 - 0.1
    ls = [ell_um(height(*rest(None, lambda b, m, v=v: (v, m)))) for v in (1.0, 2.0, 3.0)]
    A3 = brentq(lambda A: rest(A, same)[1] + 3, 0.9, 1.05, xtol=1e-3)
    ok = abs(ell_um(height(*q)) - 10.3) < 0.05 and abs(ends[1.0] - 3.6) < 0.11
    return (
        ok,
        "with a seventh at the mean leak: %.2f, %.2f at swing 1; l up to %.1f um; its leak 1, 2, 3: %.1f, %.1f, %.1f;"
        " last leak with a balance %.1f at swing 1, %.1f at next to none; mass^2 -3 at a swing of %.2f"
        % (*one7[:2], ell_um(height(*q)), *ls, ends[1.0], ends[0.001], A3),
    )


def k7(mut=False):
    """a seventh whose mass^2 is its own and above nought: its value fades downward"""

    def got(m7, leaks):
        o = []
        for b7 in leaks:
            g = one(b7, m7) + one(b7, m7, True)
            f = lambda p: (
                total(p[0], p[1], 1.0) + g if p[1] > -3.99 and p[0] + eps(p[1]) >= 1 else np.array([99.0, 99.0])
            )
            for s in ((2.79, -3.19), (2.6, -3.6), (2.4, -3.3)):
                x, _, ok, _ = fsolve(f, s, xtol=1e-9, full_output=True)
                if ok == 1 and max(abs(f(x))) < 1e-6:
                    o.append((round(float(b7), 2), float(x[0]), float(x[1])))
                    break
        return o

    a = got(5.0 if not mut else 12.0, (-0.8, -0.45, -0.1))
    z = got(12.0, np.arange(-1.9, 5, 0.6))
    MEMO["own"] = a
    ok = len(a) == 3 and not z
    return (
        ok,
        "a seventh of mass^2 5/l^2 (eps = 1: value over ours = own Planck length over ours, fading downward): balance"
        " at swing 1 for its leak from about -0.9 to 0, e.g. %s. With mass^2 12, where value = gravity one for one,"
        " none found" % (", ".join("%.2f: %.2f, %.2f" % q for q in a[1:2])),
    )


def foot(fh, u, e, grow=True):
    """from the bulk's face up to our plane: depth, ln(our sky's rate), slope of the value over eps x value"""
    j = 1 if grow else 0
    w = lambda f: 1 + j * e * f * f / 6
    KV = lambda f: j * e * e * f * f / 2 - 6 * w(f) ** 2
    KVf = lambda f: j * (e * e * f - 4 * e * f * w(f))
    s0 = 1e-3 / w(fh)
    v = -KV(fh) / 6
    y0 = [fh + KVf(fh) * s0 * s0 / 10, KVf(fh) * s0 / 5, math.log(s0) + v * s0**2 / 6]

    def r(s, y):
        H = math.sqrt(max(math.exp(-2 * y[2]) + y[1] ** 2 / 12 - KV(y[0]) / 6, 0))
        return [y[1], KVf(y[0]) - 4 * H * y[1], H]

    stop = lambda s, y: y[0] - math.sqrt(u)
    stop.terminal = True
    q = solve_ivp(r, (s0, 400), y0, method="LSODA", rtol=1e-10, atol=1e-13, events=stop)
    y = q.y_events[0][0]
    return float(q.t_events[0][0]), -float(y[2]), -float(y[1]) / e / float(y[0])


def k8(mut=False):
    e, o = -eps(rest(1.0)[1]), []
    for l, u in ((SMALL, 9.4e-10), (LARGE, 0.24)):
        lnH = math.log(l * 2.184e-18 * math.sqrt(0.685) / C)
        g = lambda x: foot(math.exp(x), u, e)[1] - lnH
        x = brentq(g, math.log(1.5 * math.sqrt(u)), math.log(60.0), xtol=1e-9)
        d = foot(math.exp(x), u, e)
        o.append((math.log(2) - lnH, d[0], 1 + e * math.exp(2 * x) / 6, d[0] * l, d[2], l / (LP**2 * l) ** (1 / 3)))
    ok = abs(o[0][0] - 82) < 0.5 and abs(o[1][0] - 73) < 0.7 and all(abs(q[4] - 1) < 1e-9 for q in o)
    ok &= (o[0][1] < 20 if not mut else o[0][1] > 80) and o[0][2] < 200
    return (
        ok,
        "with dark energy the empty bulk's face lies %.0f; %.0f l down; with a value that grows downward it comes up"
        " to %.0f; %.1f l (%.1e; %.1e m), and there the bend is %.0f; %.0f times ours, the grain's %.0e; %.0e. The run"
        " at our plane is untouched"
        % (o[0][0], o[1][0], o[0][1], o[1][1], o[0][3], o[1][3], o[0][2], o[1][2], o[0][5], o[1][5]),
    )


def k9(mut=False):
    e = -eps(rest(1.0)[1])
    o = []
    for u in (1e-9, 0.24, 0.4):
        lnx = lambda y: -(y + u / 12 * math.expm1(2 * e * y)) / (1 + e * u / 6)
        y = brentq(lambda y: lnx(y) - math.log(XD), 0, 1)
        v = math.exp(e * y)
        o.append((v, v ** (-2 / e), y))
    I = lambda u: quad(lambda y: math.exp(-2 * y - u / 6 * math.expm1(2 * e * y)), 0, 6)[0]
    s = [(1 + e * u / 6) / 2 / I(u) for u in (0.1, 0.24)]
    ok = abs(o[0][1] - 0.5) < 1e-6 and (o[1][1] / 0.5 - 1 > 0.01 if not mut else o[1][1] == 0.5)
    return (
        ok,
        "where own gravity is a half the value is %.3f, %.3f, %.3f of ours for u = 0, 0.24, 0.4, and the power law"
        " alone would read %.3f, %.3f, %.3f: exact for no weight only. 201's number: %.2f times at u = 0.1, %.2f at"
        " 0.24" % (*(q[0] for q in o), *(q[1] for q in o), *s),
    )


def k10(mut=False):
    """one still arrangement: energy against depth of a plane that reads the run, and of one that has a lock"""
    b, m, _ = rest(1.0, same)
    e = eps(m)
    lock = b + e
    k = lambda x, b1: ktot(lock, b1, e, x) if b1 else 0.0
    reads = 0.0 if not mut else 0.65
    E = lambda x, v, b1: 0.5 * (v * x**-e - 1) ** 2 * k(x, b1)
    flat = max(abs(E(x, 1.2, reads)) for x in (0.3, 0.5, 0.7, 0.9))
    held = E(XD, XD**e * 1.1, b - 3 - e)
    slide = [((l * x) ** e / l**e) / x**e for l, x in ((0.3, 0.7), (0.05, 0.5))]  # all slid along: ratios stay
    ok = flat == 0 and held > 0 and all(abs(q - 1) < 1e-12 for q in slide)
    return (
        ok,
        "a plane with no lock of its own reads value/ours = stretch^eps wherever it lies, own gravity = stretch^2, and"
        " its energy is flat (exact); slide all along and only the ratios stay. A miss of a tenth costs %.4f v^2 if"
        " both planes have a lock; with none on either the field has a wave of its own that weighs nothing" % held,
    )


def k11(mut=False):
    b, m, _ = rest(1.0)
    e = eps(m)
    be = b + e
    th = np.linspace(0, 2 * PI, 721)
    o = []
    spread = lambda n: np.ptp([sum(0.5 / (be + math.cos(t + 2 * PI * k / n)) for k in range(n)) for t in th])
    for l, u in ((SMALL, 5.3e-10), (LARGE, 0.133)):
        s = 3 * C**4 / (4 * PI * G * l * l)
        o.append([math.sqrt(DARK / (u * s / 6 * e * e * spread(n))) for n in (6, 1)])
    ok = 2e-30 < o[0][0] < 3.2e-30 and (o[0][1] < o[0][0] / 5) != mut
    return (
        ok,
        "the match for a value on all six: %.1e; %.1e; on one of the six alone: %.1e; %.1e, for then the light field"
        " feels the miss in its first wave. The heavy field's ripples, 8e-4, miss by %.0e"
        % (o[0][0], o[1][0], o[0][1], o[1][1], 8e-4 / o[0][0]),
    )


def k12(mut=False):
    """667's 96 ways on places (0 at our place, 1 or -1 to one side, 9 passing through) and on the six leaks' angle"""
    ways = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=4)]
    act = lambda w, q: (
        (q[0] * w[1][0] if abs(q[0]) == 1 else q[0]),
        *(q[1 + w[0][i]] * w[1][1 + i] if abs(q[1 + w[0][i]]) == 1 else q[1 + w[0][i]] for i in range(3)),
    )
    left, sizes = set(itertools.product((0, 1, -1, 9), repeat=4)), {}
    while left:
        q = next(iter(left))
        orb = {act(w, q) for w in ways}
        left -= orb
        sizes.setdefault(len(orb), []).append(q)
    kinds = sum(map(len, sizes.values()))
    alone = sizes[1]
    turns = [120, 180, 60] if not mut else [120]  # wall to wall; side to side with the sign turned
    waves = [n for n in range(1, 13) if all(abs(math.cos(math.radians(n * t)) - 1) < 1e-9 for t in turns)]
    ok = (len(ways), kinds, len(alone)) == (96, 30, 4) and (9, 9, 9, 9) in alone and waves[0] == 6
    return (
        ok,
        "%d ways, %d kinds of place; %d kinds are a place by itself, and one of these passes through everything: a"
        " field of the whole bulk. Its leak may feel the light field's angle only in waves %s: up to the fifth it"
        " can't swing (exact)" % (len(ways), kinds, len(alone), waves),
    )


def pair(nu, h0, h1, x):
    """unrest between two planes; psi' = h0 psi on ours, psi' = -h1 psi/z on theirs"""
    z1 = 1 / x
    k, w = gl((0, 0.02, 0.1, 0.3, 1, 2, 4, 8, 16, 30, 60), 24)
    f = {
        "K": (lambda z: kve(nu, k * z), lambda z: -k * kve(abs(nu - 1), k * z) - nu / z * kve(nu, k * z)),
        "I": (lambda z: ive(nu, k * z), lambda z: k * ive(nu - 1, k * z) - nu / z * ive(nu, k * z)),
    }
    B = lambda j, z, h: f[j][1](z) + (h + 0.5) / z * f[j][0](z)
    a = B("I", 1, -h0) * B("K", z1, h1) / B("K", 1, -h0) / B("I", z1, h1) * np.exp(-2 * k * (z1 - 1))
    return float((w * k**3 * np.log(1 - a)).sum())


def k13(mut=False):
    big = 1e9
    light = [3 * pair(1.0, a, b, XD) for a, b in ((-0.5, 0.5), (big, big), (-0.5, big), (big, 0.5))]
    b, m, _ = rest(1.0, same)
    E = pair(2 + eps(m), b - 1.5, b - 1.5 if not mut else big, XD)
    J = HC / 16 / PI**2
    ok = all(abs(p - q) < 1 for p, q in zip(light, (-41, -37, 46, 29))) and -5.5 < E < -4.3
    return (
        ok,
        "control, light at d(n): %s (DEPTH-823: -41, -37, +46, +29). The seventh between ours and d(n): %.1f, a pull, "
        "%.0e; %.0e J/m^3, the same at every turn of the light field"
        % (", ".join("%.0f" % q for q in light), E, E * J / SMALL**4, E * J / LARGE**4),
    )


def body(l, bits=2.5e28, law=True, part=0.18, back=0.42):
    """push, heavy field (TeV), hole, E, charges.  law: r_c = kappa^2 sigma <y^2> with 659's mass; else as l^(1/3)"""
    s = 3 * C**4 / (4 * PI * G * l * l)
    M = (s / 2 * HC**3) ** 0.25
    r = (2 * bits * math.log(2) / PI**2 * LP**2 * l) ** (1 / 3)
    rc = PI**2 / 2 * (HC / M) ** 2 / l if law else 15 * LP * (l / LARGE) ** (1 / 3)
    warm = math.sqrt(0.27 / PI * math.log(0.15 * 0.315 * bits) * HC / (2 * PI * r) / (s * r**3))
    f = max(0.0, (warm - back * r / l + 2 / 15 * rc * (1 + part) * l / r**2) / 0.79)
    n = math.sqrt(2 * f * s * 4e-7 * PI) * 4 * PI * r * r / (2 * PI * HB / EV)
    return s, M / EV / 1e12, r, 3 * PI * C**4 * r * r / (8 * G * l), n, rc / LP


def k14(mut=False):
    ls = (SMALL, 1e-8, 1.21e-7, LARGE)
    a = [body(l, law=not mut) for l in ls]
    z = [body(l, law=False)[4] for l in ls]
    ex = [body(l, 2742570311524972) for l in ls]
    sw = [
        brentq(lambda A: ell_um(height(*rest(A))) - l * 1e6, 0.5 * g, 2 * g, xtol=1e-4)
        for l, g in zip(ls, (0.003, 0.02, 0.1))
    ]
    fl = [max(l for l in np.geomspace(1e-10, 1e-7, 600) if body(l, law=k)[4] == 0) for k in (True, False)]
    ok = a[1][4] > 2e4 and abs(a[3][4] / 15800 - 1) < 0.05 and abs(a[0][5] - a[3][5]) < 1e-6
    return (
        ok,
        "push %s; heavy field %s TeV; example's hole %s m, E %s J; a body's hole %s m; swing %s. Charges by the"
        " record's rule %s; by 659's own law, in which our plane's part is the same %.0f Planck lengths at every l:"
        " %s; none below %.1f nm, not %.0f"
        % (
            *(
                ", ".join(f % q[i] for q in o)
                for o, i, f in ((a, 0, "%.1e"), (a, 1, "%.0f"), (ex, 2, "%.1e"), (ex, 3, "%.1e"), (a, 2, "%.1e"))
            ),
            ", ".join("%.4f" % q for q in sw),
            ", ".join("%.0f" % q for q in z),
            a[0][5],
            ", ".join("%.0f" % q[4] for q in a),
            fl[0] * 1e9,
            fl[1] * 1e9,
        ),
    )


def k15(mut=False):
    o = []
    for A, ls in ((1.0, (SMALL, LARGE)), (0.02, (1e-8, 1.21e-7))):
        b, m, _ = rest(A)
        e = eps(m)
        k = e * e * ktot(b + e, b - 3 - e, e, XD)
        o.append((k, [need(l, k) for l in ls], 3 + e))
    side = lambda b7, e, x=XD: ktot(b7 + e, 1e30, e, x) + (b7 - 3 - e) * x ** (4 + 2 * e)  # below nought: runs off
    fade = side(-0.45, 1.0)
    u = 0.1 if not mut else 1.0
    top = 1e6 * LARGE * math.sqrt(u / o[0][1][1])
    ok = abs(o[0][1][1] - 0.24) < 0.01 and 6 < top < 7.5 and o[0][2] > 2 and fade < 0 < side(2.66, -1.0)
    return (
        ok,
        "the seventh's weight that hides the gap's wave: %.0e; %.2f, and at 10; 121 nm %.0e; %.0e; a weight of 0.1 at"
        " most: l under %.1f um. Its lock on their plane is there only for a leak over %.2f (swing 1), %.2f (small)."
        " One of mass^2 5/l^2 with a like leak there runs off (%.2f)"
        % (*o[0][1], *o[1][1], top, o[0][2], o[1][2], fade),
    )


def k16(mut=False):
    m, o = np.linspace(0.02, 40, 40000), {}
    for A in (0.001, 1.0):
        b, m2, _ = rest(A)
        nu = 2 + eps(m2) if not mut else 2.0
        I = np.abs(np.imag(1 / (m * hankel1(nu - 1, m) / hankel1(nu, m) + nu - 2 + (b if not mut else 0))))
        i = I.argmax()
        hh = m[I > I[i] / 2]
        o[A] = 2 * PI / m[i], hh[-1] / hh[0]
    ok = abs(o[0.001][0] - 1.74) < 0.03 and abs(o[1.0][0] - 2.9) < 0.1
    return (
        ok,
        "the field answers best on our plane at waves of %.2f l (no swing) and %.1f l (swing 1), a hump %.0f-fold"
        " wide: no line" % (o[0.001][0], o[1.0][0], o[1.0][1]),
    )


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16]


def main(arg):
    bad, mut = 0, arg == "--mutants"
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg = f(mut=mut)
        except Exception as x:  # noqa: BLE001
            ok, msg = False, "%s: %s" % (type(x).__name__, x)
        if mut:
            print("%-4s wrong version %s" % (f.__name__.upper(), "NOT caught" if ok else "caught"))
            bad += bool(ok)
        else:
            print("%-4s %s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", msg))
            bad += not ok
        if arg == "--time":
            print("     %.1f s" % (time.time() - t))
        sys.stdout.flush()
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "hold"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "--selftest"))
