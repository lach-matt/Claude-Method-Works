#!/usr/bin/env python3
"""open_holder_784.py -- sums for the lot HOLDER of item 784.  The page: OPEN-HOLDER-784.md.  Own code; nothing of the
record is imported.

Units: the tube's radius a = r_h = 1, half a plane's push = 1, c = 1; a clock = a/c.  Lines F = b (676's law), so a
round sheet pulls with W = sqrt(r^4 + F^2) at radius r (over 4 pi).  A pull counts in half pushes x a^2.  Pairs: small,
large l.
  exact:    H1 (no pull inside, no slope inside), H7's densest field, H8's law, H12.
  computed: H1 to H6 (thin round sheets, flat bulk between, no weight of their own, round only, no line snaps), H9, H10.
  estimate: H8's amounts, H10's lengths, H11.
  read:     radii, l, lines (LACK-769), zone without rest mass 4,900 and 38 a (ONEWAY-772), 2.7e20 T (CHECK-776), the
            dielectric law alpha/(3 pi) B/4.4e9 T (CHECK-RETURN-776), reach of the gap's shake (GAP-769), 10 eV strays
            (CHECK-772, F7).
  assumed:  the ring's pull keeps its place and strength; what is pressed flat goes off as one piece with its poles and
            with the hand that pressed it; 676's law counts all kinds of light together (H10).
Motion: marks that ride square to the sheet; e = W |x'|/sqrt(1 - v^2);
(e v)_t = (W^2 x'/e)' - 2 r^3 |x'|^2/e (outward) + pull.
Run: python3 open_holder_784.py [--selftest | --mutants]      (each under a minute; numpy, scipy)
"""

import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

np.seterr(all="ignore")
PI, AL, HC = math.pi, 1 / 137.036, 197.327  # HC in MeV fm
ELL, RAD, LINES = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (1.4e9, 5.4e7)  # m, m, lines at b = 1
CLOCK = [a / 2.998e8 for a in RAD]
G17, G24, G30 = (1.2, 2.2), (1.5, 4.0), (2.0, 4.3)  # rings: from, to (nought outside)


def share(r, g):
    x = np.clip((r - g[0]) / (g[1] - g[0]), 0, 1)
    return x - np.sin(2 * PI * x) / 2 / PI


def bump(r, g):
    x = (r - g[0]) / (g[1] - g[0])
    return np.where((x > 0) & (x < 1), (1 - np.cos(2 * PI * x)) / (g[1] - g[0]), 0.0)


def span(c, W2, r0=0.0, n=8000, U=12.0):
    """gap at rest of two like sheets that start touching at r0; c(r): the pull inside r, over 4 pi; and z(r)"""
    u = (np.arange(n) + 0.5) * U / n
    r = r0 + u * u
    k = c(r)
    d = W2(r) - k * k
    if (d <= 0).any():
        return np.inf, r, None
    z = np.cumsum(k / np.sqrt(d) * 2 * u) * U / n
    return 2 * (z[-1] + k[-1] / (U * U + r0)), r, z


def root(f, D, hi, n=50):
    lo = 0.0
    for _ in range(n):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < D else (lo, m)
    return lo


def neck(b, P, g, a=1.0, U=60.0, n=20000):
    """gap at rest of a still neck of throat a with b lines and a ring of pull P"""
    u = (np.arange(n) + 0.5) * U / n
    r = a * (1 + u * u)
    c = math.sqrt(a**4 + b * b) + P * (share(r, g) - share(np.array(a), g))
    d = r**4 + b * b - c * c
    return 2 * ((c / np.sqrt(d) * 2 * u * a).sum() * U / n + c[-1] / r[-1]) if (d > 0).all() else 1e9


def ring(b, D, g):
    hi = 1.0
    while neck(b, hi, g) < D:
        hi += 1
    return root(lambda P: neck(b, P, g), D, hi)


def hand(b, D, R0, P, g):
    top = math.sqrt(R0**4 + b * b) * (1 - 1e-9)
    f = lambda H: span(lambda r: H + P * share(r, g), lambda r: r**4 + b * b, R0)[0]
    return root(f, D, top) if f(top) > D else None


def shape(r0, slant, b, P, g, S=18.0, h=0.03, m=10, z0=0.0):
    ds = h / m
    y = np.array([r0, z0, slant])
    out = np.empty((int(S / ds) + 2, 2))

    def f(y):
        W = math.sqrt(y[0] ** 4 + b * b)
        return np.array(
            [
                math.cos(y[2]),
                math.sin(y[2]),
                (P * float(bump(np.array(y[0]), g)) - 2 * y[0] ** 3 / W * math.sin(y[2])) / W,
            ]
        )

    for i in range(len(out)):
        out[i] = y[:2]
        y = y + ds * f(y + ds / 2 * f(y))
    return out[::m].T


def run(X, b, P, g, T=14.0, h=0.03, kick=0.0):
    """half a neck, let go at rest; mark 0 is the waist (mirror).  P: a number or a law in time.  Gives (time, waist)"""
    pull = P if callable(P) else (lambda t: P)
    d = np.gradient(X, h, axis=1)
    e = np.sqrt((X[0] ** 4 + b * b) * (d**2).sum(0))
    p = 0 * X
    dt, t, out = 0.35 * h, 0.0, []
    if kick:  # so much energy, outward, at the edge
        w = np.exp(-((np.arange(X.shape[1]) * h / 0.15) ** 2) / 2)
        w *= kick / ((w.sum() - w[0] / 2) * h)
        p[0] = np.sqrt((e + w) ** 2 - e**2)
        e = e + w

    def push(X, e, t):
        Y = np.concatenate([[[X[0, 1]], [-X[1, 1]]], X], axis=1)
        E = np.concatenate([[e[1]], e])
        A, d = 0 * X, 0 * X
        f = (((Y[0, 1:] + Y[0, :-1]) / 2) ** 4 + b * b) / (E[1:] + E[:-1]) * 2 * np.diff(Y, axis=1) / h
        A[:, :-1] = np.diff(f, axis=1) / h
        d[:, :-1] = (Y[:, 2:] - Y[:, :-2]) / 2 / h
        n = pull(t) * bump(X[0], g) * np.array([d[1], -d[0]])
        A[0] -= 2 * X[0] ** 3 * (d**2).sum(0) / e
        A += n
        A[:, -1] = 0
        A[1, 0] = 0
        return A, n

    A, n = push(X, e, 0.0)
    for _ in range(int(T / dt)):
        p = p + dt / 2 * A
        V = p / e
        V = V / np.maximum(1, np.sqrt((V**2).sum(0)) / 0.9999)
        X = X + dt * V
        e = np.maximum(e + dt * (n * V).sum(0), 1e-9)
        t += dt
        A, n = push(X, e, t)
        p = p + dt / 2 * A
        out.append((t, X[0, 0]))
        if X[0, 0] < 0.05 or X[0, 0] > 4 or not np.isfinite(X[0, 0]):
            break
    return np.array(out)


def h1(mut=False):
    """a ring that pulls only outside r1 lays the two planes flat on each other out to r1, all at once"""
    out = []
    for g in (G17, G24):
        for D in (5.3, 5.7, 8.4):
            f = lambda P: span(lambda r: P * share(r, g if not mut else (0.3, g[1])), lambda r: r**4 + 1.5625)[0]
            P = root(f, D, 40)
            _, r, z = span(lambda r: P * share(r, g if not mut else (0.3, g[1])), lambda r: r**4 + 1.5625)
            out.append((4 * PI * P, float(np.interp(g[0], r, z))))
    ok = all(v[1] < 1e-3 for v in out) and abs(out[0][0] - 47.7) < 0.3 and abs(out[1][0] - 49.6) < 0.3
    return (
        ok,
        "a ring that is nought inside 1.2 lays the planes flat on each other out to 1.2 (exact; rise there %.0e). It "
        "takes %.0f, %.0f, %.0f half pushes x a^2 at gaps of 5.3, 5.7, 8.4; a ring from 1.5 to 4 %.0f, %.0f, %.0f"
        % (max(v[1] for v in out), *(v[0] for v in out)),
    )


def h2(mut=False):
    """the motion's own test: a still neck stays; a neck joined at a point swings to 1.08 (CHECK-WIDTH-781, K11)"""
    b = 1.25
    P = ring(b, 5.3, G17)
    s = run(shape(1, PI / 2, b, P, G17), b, P if not mut else 1.3 * P, G17, T=10)
    D = 2 * 1.31102878 * math.sqrt(1 + b * b)
    c = hand(b, D, 1e-3, 0, G17)
    ds = 0.003
    r = z = 0.0
    q = np.empty((6002, 2))
    for i in range(len(q)):
        q[i] = (math.hypot(r, 0.08), z)
        a = math.asin(c / math.sqrt(r**4 + b * b))
        r += ds * math.cos(a)
        z += ds * math.sin(a)
    o = run(q[::10].T, b, 0.0, G17, T=16)
    ok = abs(s[:, 1] - 1).max() < 0.005 and abs(o[:, 1].max() - 1.08) < 0.01 and abs(o[-1, 1] - 1) < 0.015
    return (
        ok,
        "a still neck keeps its waist to %.0e; joined at a point it swings to %.2f (record 1.08) and settles at %.2f"
        % (abs(s[:, 1] - 1).max(), o[:, 1].max(), o[-1, 1]),
    )


def h3(mut=False):
    """press the middles, with the ring that is to hold the neck already on and never changed"""
    b, rows, end = 1.25, [], []
    for D in (4.6, 5.3, 5.7):
        P = ring(b, D, G17)
        for R0 in (0.3, 0.6, 0.8, 0.9):
            H = hand(b, D, R0, P, G17)
            o = run(shape(R0, math.asin(H / math.sqrt(R0**4 + b * b)), b, P, G17), b, P if not mut else 2 * P, G17)
            rows.append((D, R0, 4 * PI * H, o[np.argmax(o[:, 1] > 0.95), 0]))
            end.append((o[:, 1].max(), o[-1, 1]))
    for bb, g, D in ((1.11, G30, 5.3), (1.4, G17, 5.3), (1.4, G24, 5.7), (1.11, G17, 5.7)):
        P = ring(bb, D, g)
        H = hand(bb, D, 0.7, P, g)
        o = run(shape(0.7, math.asin(H / math.sqrt(0.7**4 + bb * bb)), bb, P, g), bb, P if not mut else 2 * P, g)
        end.append((o[:, 1].max(), o[-1, 1]))
    ok = all(0.93 < e[1] < 1.03 and e[0] < 1.08 for e in end) and all(13 < r[2] < 20 for r in rows)
    return (
        ok,
        "a hand on the middle, %.1f, %.1f, %.1f, %.1f for a spot 0.3, 0.6, 0.8, 0.9 wide (gap 5.3), and the ring as it"
        " is to stay (%.0f). The neck starts as wide as the spot, is at 0.95 after %.1f, %.1f, %.1f clocks from 0.6,"
        " 0.8, 0.9, and stays: ends at %.2f to %.2f, never over %.2f, in all 16 (b 1.11 to 1.4, gaps 4.6 to 5.7, three"
        " rings)"
        % (
            *(r[2] for r in rows[4:8]),
            4 * PI * ring(b, 5.3, G17),
            *(r[3] for r in rows[5:8]),
            min(e[1] for e in end),
            max(e[1] for e in end),
            max(e[0] for e in end),
        ),
    )


def floors(b, R0):
    return quad(lambda r: math.sqrt(r**4 + (b * (r / R0) ** 3) ** 2), 0, R0)[0]


def h4(mut=False):
    """and if all the energy of the two pressed pieces, lines included, kicks the edge outward?"""
    out = []
    for b, g, D in ((1.25, G17, 5.3), (1.25, G17, 5.7), (1.11, G17, 5.3), (1.4, G24, 5.3)):
        P = ring(b, D, g)
        for R0 in (0.6, 0.7, 0.8):
            H = hand(b, D, R0, P, g)
            k = floors(b, R0) * (1 if not mut else 3)
            o = run(shape(R0, math.asin(H / math.sqrt(R0**4 + b * b)), b, P, g), b, P, g, T=12, kick=k)
            out.append((b, D, R0, o[-1, 1]))
    good = [o for o in out if o[2] < 0.75]
    wide = [o[3] for o in out if o[2] > 0.75]
    return all(0.9 < o[3] < 1.05 for o in good) and max(wide) > 1.5 and min(
        wide
    ) < 1.05, (
        "with the whole energy of the two pieces as a kick the neck still settles from 0.6 and 0.7 (%.2f to "
        "%.2f); from 0.8 it ends at %.2f, %.2f, %.2f, %.2f: some run open"
    ) % (
        min(o[3] for o in good),
        max(o[3] for o in good),
        *wide,
    )


def h5(mut=False):
    """the ring alone lays them flat, then: kept, cut to what holds, or off and on again"""
    b, out, de, h = 1.25, [], 0.05, 0.025
    for D in (5.3, 5.7):
        P = root(lambda P: span(lambda r: P * share(r, G17), lambda r: r**4 + b * b)[0], D, 40)
        Ph = ring(b, D, G17)
        tail = shape(1.1 + de, 0.0, b, P, G17, h=h, z0=de)
        s = np.arange(0, PI / 2 * de, h)
        X = np.concatenate([np.array([1.1 + de * (1 - np.cos(s / de)), de * np.sin(s / de)]), tail], axis=1)
        for law in (Ph, (lambda t, q=Ph: 0.0 if t < (2 if not mut else 0) else q)):
            out.append(run(X, b, law, G17, T=16, h=h)[-1, 1])
    ok = out[0] > 1.5 and out[2] > 1.5 and all(0.8 < v < 1.1 for v in (out[1], out[3]))
    return (
        ok,
        "by the ring alone: cut to what holds as they touch, the tube is thrown open (%.1f, %.1f throats after 16"
        " clocks at 5.3, 5.7); taken off for 2 clocks and put on again it stands (%.2f, %.2f)"
        % (out[0], out[2], out[1], out[3]),
    )


def balls(d, R, n=24):
    """draw of two even balls of radius R, d apart across the strip, for two units of weight (1/d^3 for points)"""
    x, w = np.polynomial.legendre.leggauss(n)
    x = (x + 1) / 2
    q = 1.5 * x * x * w
    r = R * x
    A = d * d + r[:, None] ** 2 + r**2
    return float((np.outer(q, q) / (A * A - 4 * np.outer(r, r) ** 2)).sum() * d)


def h6(mut=False):
    """weight on both planes, by the bulk's gravity: E m^2 a^2/D^3 = pi^2 (l/a) m^2/D^3 half pushes x a^2"""
    b, mid, out, hold = 1.25, [], [], []
    for D in (4.6, 5.3, 5.7):
        P = ring(b, D, G17)
        R0 = 0.7
        c = lambda H: (lambda r: H * np.minimum(1, (r / R0) ** 3) + P * share(r, G17))
        W2 = lambda r: r**4 + (b * np.minimum(1, (r / R0) ** 3)) ** 2
        top = root(lambda H: span(c(H), W2)[0], D, 3)
        mid.append(
            max(4 * PI * H / balls(max(D - span(c(H), W2)[0], 1e-3), R0) for H in np.linspace(0.02, 1, 40) * top)
        )
        law = lambda d: 1 / d / (d * d + 4 * 1.7**2)
        q = lambda P: span(lambda r: P * share(r, G17), lambda r: r**4 + b * b)
        T = root(lambda P: q(P)[0], D, 40)
        v = []
        for x in np.linspace(0.02, 0.9999, 60) * T:
            G, r, z = q(x)
            v.append(4 * PI * x / law(D - G + 2 * np.interp(1.7, r, z)))
        out.append(max(v))
        r0 = 1.0
        _, r, z = span(lambda r: math.sqrt(1 + b * b) * (1 - 1e-9) + P * share(r, G17), lambda r: r**4 + b * b, r0)
        hold.append(4 * PI * P / law(2 * np.interp(1.7, r, z)))
    m = lambda w, i: math.sqrt(w / (PI**2 * ELL[i] / RAD[i])) * (1 if not mut else 3)
    v = [[m(w, i) for w in k for i in (0, 1)] for k in (mid, hold, out)]
    ok = 4e-4 < v[0][2] < 5.2e-4 and 1.6e-5 < v[0][3] < 2.1e-5 and all(o > 1.8 * h for o, h in zip(v[2], v[1]))
    return (
        ok,
        "in the middle %.1e; %.1e E on each plane bring the middles together by themselves (gap 5.3; %.1e and %.1e at"
        " 4.6 and 5.7, small). The ring that holds: %.1e; %.1e. A ring that opens too: %.1e; %.1e"
        % (v[0][2], v[0][3], v[0][0], v[0][4], v[1][2], v[1][3], v[2][2], v[2][3]),
    )


def h7(mut=False):
    """poles spread evenly over the pressed spot: the densest field, against all of them in one point"""
    b, out = 1.25, []
    for R0 in (0.6, 0.7, 0.8, 0.9):
        r = np.linspace(0.01, 3, 3000)
        F = b * np.minimum(1, (r / R0) ** 3) if not mut else b + 0 * r
        out.append((F / r**2).max())
    return all(abs(v - b / R**2) < 0.02 for v, R in zip(out, (0.6, 0.7, 0.8, 0.9))), (
        "poles spread over the spot: the lines are never denser than b/R^2 = %.1f, %.1f, %.1f, %.1f for spots of 0.6 to"
        " 0.9 (exact); it was above 100 for a bundle in one point"
        % tuple(out)
    )


def h8(mut=False):
    """what a lone charge must bring for its own electric lines, once empty space's charges answer along the lines"""
    out = []
    for a, n in zip(RAD, LINES):
        B = 1.25 * n * 4.135667e-15 / (4 * PI * a * a)
        k = AL / (3 * PI) * B / 4.414e9 * (1 if not mut else 0)
        bare = 1.3110288 * AL * HC / (a * 1e15)
        real = (
            AL
            * HC
            / (a * 1e15)
            * (
                quad(lambda x: 1 / (x * x + k), 1, np.inf, limit=400)[0]
                if k < 1e3
                else (PI / 2 - math.atan(1 / math.sqrt(k))) / math.sqrt(k)
            )
        )
        lanes = 2 * PI / n * HC / (a * 1e15)
        out.append((bare, real * 1e6, lanes * 1e6, B))
    s, l = out
    ok = abs(s[0] - 0.22e3) < 6 and abs(l[0] - 9) < 0.3 and 3 < s[1] < 15 and 15 < l[1] < 70 and max(s[2], l[2]) < 200
    return (
        ok,
        "a lone charge: bare %.0f; %.1f MeV (the record). With the known charges' answer, 1 + alpha B/(3 pi 4.4e9 T),"
        " %.0f; %.0f eV; by the lanes' own resistance %.0f; %.0f eV over the clocks it takes (fields %.0e; %.0e T)"
        % (s[0], l[0], s[1], l[1], s[2], l[2], s[3], l[3]),
    )


def over(k, rc, turn):
    """Dirac on one line: rest mass 1 far out, sqrt(1 - (rc/x)^2) from rc on, nought inside.
    turn: the other sign over there"""
    E, X = math.sqrt(1 + k * k), max(60 * rc, 30.0)
    m = lambda x: (math.sqrt(1 - (rc / x) ** 2) if abs(x) > rc else 0.0) * (-1 if turn and x < 0 else 1)
    q = math.sqrt(E * E - m(X) ** 2)
    y = np.array([1, (E - q) / m(X)], complex)
    n1 = 1 - y[1].real ** 2
    f = lambda x, y: [1j * (E * y[0] - m(x) * y[1]), -1j * (E * y[1] - m(x) * y[0])]
    for p in ((X, rc), (rc, 0.0), (0.0, -rc), (-rc, -X)):
        y = solve_ivp(f, p, y, rtol=1e-8, atol=1e-10).y[:, -1]
    s = (E - q) / m(-X)
    return n1 * (1 - s * s) / abs(y[0] - s * y[1]) ** 2


def h9(mut=False):
    """slow charges turn round where their rest mass goes; and if it came back with the other sign"""
    out = []
    for a, z in zip(RAD, (4900.0, 38.0)):
        rc = z * a / 3.8616e-13
        k10 = math.sqrt((1 + 10 / 510999.0) ** 2 - 1)
        half = [brentq(lambda k: over(k, rc, t) - 0.5, 0.003, 3, xtol=1e-3) for t in (False, True)]
        out.append((*(h / math.sqrt(1 + h * h) for h in half), over(k10, rc, mut), over(k10, rc, True)))
    s, l = out
    ok = (
        0.28 < s[0] < 0.34
        and 0.055 < l[0] < 0.075
        and 0.6 < s[1] < 0.72
        and 0.65 < l[1] < 0.75
        and s[2] < 1e-3 < 5e-3 < l[2] < 2e-2
    )
    return (
        ok,
        "an electron slower than %.2f; %.2f of light mostly turns round where its rest mass goes; of strays at 10 eV"
        " %.0e; %.0e get over. If the rest mass came back with the other sign: slower than %.2f; %.2f, and %.0e; %.0e"
        % (s[0], l[0], s[2], l[2], s[1], l[1], s[3], l[3]),
    )


def h10(mut=False):
    """light in lines beyond 2.7e20 T: ours is 0.77 of the kind the lines are made of, 0.23 of the weak force's third"""
    s2 = 0.2312
    c2 = 1 - s2 if not mut else 1.0
    more = 1 / math.sqrt(c2)

    def slow(L, bc2=0.02, M2=2.0):  # share in the slowed kind after a ramp L (1/k)
        PB = np.array([[1, 0], [0, 0]], complex)
        v = np.array([math.sqrt(1 - s2), math.sqrt(s2)])
        z = np.array([-v[1], v[0]])
        PZ = np.outer(z, z)
        H = lambda x: -bc2 * (x / L) ** 2 / 2 * PB + max(0.0, 1 - x / L) * M2 / 2 * PZ
        y = solve_ivp(lambda x, y: -1j * H(x) @ y, (0, 1.5 * L), v.astype(complex), rtol=1e-7, atol=1e-9).y[:, -1]
        return abs(y[0]) ** 2

    quick, mid = slow(3.0), slow(6e4)
    need = []
    for a, n in zip(RAD, LINES):
        w = 1.03 * HC / (a * 1e15) / 1e3
        bc = 2.7e20 / (n * 4.135667e-15 / (4 * PI * a * a))
        need.append((91.19 / w) ** 2 / bc**4 / (1.03 / a))
    ok = (
        1.13 < more < 1.15
        and abs(quick - 0.769) < 0.01
        and mid > 0.85
        and abs(c2 * c2 - 0.591) < 0.002
        and need[1] > 0.1
    )
    return (
        ok,
        "the same count of lines makes a field %.2f as strong, so it takes %.2f times as many. Of our light %.2f goes"
        " into the kind that lines slow, and %.2f of what went in comes out as ours in one go. Easing the lines in"
        " doesn't help: it would take some %.0e; %.0f m (model: %.2f quick, %.2f very slow)"
        % (math.sqrt(c2), more, c2, c2 * c2, *need, quick, mid),
    )


def h11(mut=False):
    """two tubes beside each other: the dimples draw with 1 + b^2, like lines push with b^2, opposite ones draw"""
    b = 1.25
    M = 8 * PI * 1.3110288 / 3 * (1 + 3 * b * b)
    fall = lambda k, s: PI / 2 * math.sqrt(M / 2 / (2 * k)) * s**1.5
    near = fall(8 * PI * (1 if not mut else 1 + 2 * b * b), 3.3)
    far = [fall(8 * PI * b * b, 1e-3 / a) * t for a, t in zip(RAD, CLOCK)]
    edge = brentq(lambda x: (1 + x) * math.exp(-x) - b * b / (1 + b * b), 0.1, 5)
    return 6 < near < 9 and max(
        far
    ) < 1e-4 and 1.2 < edge < 1.5, (
        "touching ones run together in %.0f clocks (record 8). With the gap's shake held to 5e-14; 3e-11 m, "
        "like lines drive tubes apart beyond %.1f of that; a tube with its lines turned is drawn in from 1 mm "
        "in %.0e; %.0e s, if nothing holds it"
    ) % (
        near,
        edge,
        *far,
    )


def h12(mut=False):
    """room of the throat, the two ends' gravity, and the way round"""
    room = (4 * PI / 3) / (2 * PI**2)
    dG = [2 * 4 * a / l for a, l in zip(RAD, ELL)]
    b = 1.25
    c = math.sqrt(1 + b * b)
    worst = 9.0
    for R in (1.0001, 1.5, 3, 10, 100):
        s = (
            2
            * quad(
                lambda u: 2 * u * math.sqrt(((1 + u * u) ** 4 + b * b) / ((1 + u * u) ** 4 + b * b - c * c)),
                1e-9,
                math.sqrt(R - 1),
            )[0]
        )
        z = 2 * quad(lambda u: 2 * u * c / math.sqrt((1 + u * u) ** 4 + b * b - c * c), 1e-9, math.sqrt(R - 1))[0]
        worst = min(worst, s / math.hypot(z, 0 if not mut else 2.1 * R))
    return abs(room - 0.212) < 0.001 and worst >= 1 - 1e-6 and dG[
        0
    ] < 1.1e-7, (
        "a throat of the neck has %.2f of the room that counts N bits, and the bulk goes round it. The two "
        "ends' gravity is alike to %.0e; %.0e. Straight across the bulk is never longer than along the tube "
        "(least ratio %.3f)"
    ) % (
        room,
        *dG,
        worst,
    )


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12]


def main(argv):
    mut, t0, bad = "--mutants" in argv, time.time(), 0
    for f in CHECKS:
        try:
            ok, text = f(mut)
        except Exception as x:  # a mutant may break the sum outright
            ok, text = False, "broke: %r" % x
        good = ok if not mut else not ok
        bad += not good
        print(
            "%-4s %s  %s"
            % (
                f.__name__.upper(),
                ("PASS" if ok else "FAIL") if not mut else ("caught" if good else "MISSED"),
                text if not mut else "",
            )
        )
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "pass", time.time() - t0))
    return bad > 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
