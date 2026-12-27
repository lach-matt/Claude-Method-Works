#!/usr/bin/env python3
"""weight_784.py -- what the weight round the throat could be, what holds it off, how long, and how it is taken away.

Page: WEIGHT-784.md; table: WEIGHT-784.tsv.  Own code from the laws; nothing of the record's scripts is imported.
Units: a = c = hbar = 1; s = 1 half a plane's push; a weight in E is A = pi^2 l/a times s a^3; a clock is a/c.
Numbers in pairs are for the smallest and the largest l.  A "ring" is a hollow ball of weight round the throat.
  exact:    W2 (a still ring's press is density x draw x radius/2), W3 (the most lines can hold, on 676's law),
            W4 (levels beside a pole), W5 (capture under a 1/R^2 draw), W10, W11, W12, W15 (first order).
  computed: W1, W2's amounts, W6, W7 (cloud of one kind of quantum; every shake with a few lobes), W13, W14.
  estimate: W5's rates, W8, W9, W10's amounts.
  read:     l, r_h (record); a hole's life 7.9e27 m^2 clocks (WRITE-702, LINKS-781 L11); a hole sheds poles until its
            edge field is 1.0 to 1.3 (WEIGHT-677); lines snap at b = 2.9 within clocks (WIDTH-781); the shortest writes.
  recalled: how dense known stuff is; the break-up time of a stretched hole (10 to 20 of its widths).
  assumed:  thin planes, Einstein's law to second order in the weights, 676's law for the lines, round shapes (W14).
Run: python3 weight_784.py [--selftest | --mutants]

NOTE (CHECK-WEIGHT-784.md, 0.1 and 0.2): W14's runs with the ring sent outward need a finer step in time; with it the tube
runs open when the ring leaves level, and snaps when it is thrown along the plane's slope.  Its run let down slowly ends
with the weights on the narrowest place.
"""

import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import erfinv, gamma, hyp2f1

PI, GN, C, HB, EV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
E1 = math.sqrt(4 * PI / 137.036)  # light's charge
U = []
for _l, _a, _w in ((0.667e-9, 8.5e-18, 1e-6), (10.607e-6, 2.1e-16, 6e-4)):
    _s = 3 * C**4 / (8 * PI * GN * _l * _l)
    _u = dict(l=_l, a=_a, L=_l / _a, A=PI**2 * _l / _a, si=_s, s=_s * _a**4 / HB / C, gev=HB * C / _a / EV / 1e9)
    _u.update(e=_u["A"] * _u["s"], J=_u["A"] * _s * _a**3, write=_w * C / _a, clock=_a / C)
    U.append(_u)
WIDE, NEAR, FAR = (3.16, 0.84), (1.7, 0.5), (4.2, 1.1)


def two(v, f="%.1e"):
    return " / ".join(f % x for x in v)


# ------------------------------------------------------------ the neck under two rings of weight
class Grid:
    """r = 1 + x^2: the still neck is smooth in x"""

    def __init__(s, n=240, R=60.0, flat=False):
        s.n, s.R = n, R
        p = 1.5
        top = R ** (1 / p) if flat else math.sqrt(R - 1)
        s.h = top / n
        s.x = (np.arange(n) + 0.5) * s.h
        s.r = s.x**p if flat else 1 + s.x**2
        s.dr = (p * s.x ** (p - 1) if flat else 2 * s.x) * s.h


def shape(G, b, load, D0, thin=0.0):
    """height of the still sheet under a downward load, share by share; the size that closes the rest gap D0"""
    T, c1 = np.sqrt(G.r**4 + b * b), math.sqrt(1 + b * b)
    cum = np.cumsum(load) - load / 2

    def go(F):
        c, t = c1 + F / (4 * PI) * cum, T - F * thin
        q = t * t - c * c
        if (q <= 0).any() or (t <= 0).any():
            return 1e9, None, None
        dz = c / np.sqrt(q) * G.dr
        return 2 * (dz.sum() + (c1 + F / (4 * PI) * load.sum()) / G.R), np.cumsum(dz) - dz / 2, np.hypot(G.dr, dz)

    if go(0.0)[0] > D0:
        raise ValueError("no pull needed")
    hi = 0.5
    while go(hi)[0] < D0:
        hi *= 1.4
    F = brentq(lambda f: go(f)[0] - D0, 0, hi, xtol=1e-10)
    return (F,) + go(F)[1:]


def kernels(r, z, ds):
    """mean of 1/R^2 over two round shells: own plane, other plane; and the downward draw of all on each"""
    a, b = r[:, None], r[None]
    P, M, h, H2 = (a + b) ** 2, (a - b) ** 2, z[:, None] - z[None], z[:, None] + z[None]
    d = M + h * h
    np.fill_diagonal(d, 1.0)
    ld = np.log(d)
    np.fill_diagonal(ld, 2 * (np.log(ds) - 1.5))
    own = (np.log(P + h * h) - ld) / (4 * a * b)
    oth = np.log((P + H2**2) / (M + H2**2)) / (4 * a * b)
    up = h * (1 / d - 1 / (P + h * h))
    np.fill_diagonal(up, 0.0)
    down = (H2 * (1 / (M + H2**2) - 1 / (P + H2**2)) + up) / (4 * a * b)
    return own, oth, down


def bell(G, spot, cut=1.2):
    g = np.exp(-(((G.r - spot[0]) / spot[1]) ** 2) / 2) * G.dr
    if cut:
        g = g * (0.5 + 0.5 * np.tanh((G.r - cut) / 0.05))
    return g / g.sum()


_W = {}


def ring(b, D0, spot, n=240):
    key = (b, D0, spot, n)
    if key in _W:
        return _W[key]
    G = Grid(n)
    g = bell(G, spot)
    load, z = g.copy(), None
    for _ in range(300):
        F, z1, ds = shape(G, b, load / load.sum(), D0)
        z = z1 if z is None else (z + z1) / 2
        own, oth, down = kernels(G.r, z, ds)
        new = g * (down @ g)
        if abs(new / new.sum() - load / load.sum()).max() < 1e-9:
            break
        load = new
    k = float(load.sum())
    slope = lambda K: float((g * G.r * np.gradient(-K @ g / 2, G.x) / (2 * G.x)).sum())
    vo, vx = slope(own), slope(oth)  # pace^2 of a ring that bears itself, for each E of weight
    dens = float((g / (4 * PI * G.r**2 * ds)).max())
    K = F / k  # A m^2
    out = dict(F=F, K=K, m=[math.sqrt(K / u["A"]) for u in U], z=z, G=G, vo=vo, vx=vx, press=K * dens * (vo + vx) / 2)
    out.update(pack=[m * u["A"] * dens for m, u in zip(out["m"], U)], v=[math.sqrt(m * (vo + vx)) for m in out["m"]])
    _W[key] = out
    return out


def w1(mut=False):
    far, near = ring(1.25, 8.4, WIDE), ring(1.25, 8.4, NEAR)
    rec = (4.2e-3, 1.7e-4, 1.6e-3, 6.4e-5)
    off = [x / y - 1 for x, y in zip(far["m"] + near["m"], rec if not mut else [2 * q for q in rec])]
    ok = max(abs(q) for q in off) < 0.12
    return ok, (
        "weight on each plane at a rest gap of 8.4: %s E at 3.16 a, %s at 1.7 (the record's to %.0f in 100, "
        "though here "
        "each plane's own weights lift and press each other too)"
        % (two(far["m"]), two(near["m"]), 100 * max(abs(q) for q in off))
    )


def w2(mut=False):
    """press along the plane, by the ring's own balance; checked on a shell whose pieces circle"""
    rows = []
    for b, spot in ((1.25, NEAR), (1.25, WIDE), (1.25, FAR), (1.4, NEAR), (1.4, WIDE), (1.4, FAR)):
        for D0 in (8.4, 6.0, 5.6, 5.3, 5.0, 4.6):
            q = ring(b, D0, spot)
            rows.append((b, spot[0], D0, q["press"] * (1 if not mut else 30), q["pack"], q["m"], q["v"], q["F"]))
    G, rng = 1.0, np.random.default_rng(1)  # one shell, many circling pieces: stress = density v^2/2 each way
    n = rng.normal(size=(200000, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    t = np.cross(n, rng.normal(size=n.shape))
    t /= np.linalg.norm(t, axis=1)[:, None]
    e1 = np.cross(n, [0.0, 0.0, 1.0])
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    half = float(((t * e1).sum(1) ** 2).mean()) * G
    at = {(b, r, D): (p, k, m, v) for b, r, D, p, k, m, v, F in rows}
    edge = lambda b, spot: brentq(lambda D: ring(b, D, spot, 160)["press"] - 1, 4.65, 8.4, xtol=0.02)
    one = [edge(b, spot) for b in (1.25, 1.4) for spot in (NEAR, WIDE)]
    ok = abs(half - 0.5) < 5e-3 and 1.5 < at[1.25, 3.16, 8.4][0] < 2.5 and at[1.4, 3.16, 5.6][0] < 1
    ok = ok and min(p[1][0] for p in at.values()) > 500
    t = "; ".join(
        "b %.2f, ring %.2f, gap %.1f: %s E, press %.2f, packing %s" % (b, r, D, two(m), p, two(k, "%.0e"))
        for b, r, D, p, k, m, v, F in rows
        if b == 1.4 or D in (8.4, 5.6)
    )
    return ok, (
        "whatever bears a still ring, it presses along the plane with density x draw x radius/2 = density x pace^2/2 "
        "(circling pieces: %.3f), the same at both ends of l. %s. Under one push s below rest gaps of %s (b "
        "1.25: 1.7, "
        "3.16 a; b 1.4 the same). Pace %s of light at 8.4, %s at 5.6 (3.16 a)"
        % (half, t, ", ".join("%.1f" % q for q in one), two(at[1.25, 3.16, 8.4][3], "%.4f"),
           two(at[1.4, 3.16, 5.6][3], "%.4f"))
    )


def w3(mut=False):
    """the most the neck's own lines can hold up: stuff that throws lines out packs them into tubes, and a line then
    costs b/sqrt(1 + b^2) under one whatever the stuff; the press is (lines there) x (that - what they cost anyway)"""
    push = lambda q: 1 - 1 / math.sqrt(1 + q * q)
    best = 0.0
    for q in (0.3, 1.0, 1.4, 3.0, 30.0):  # tube of field q in stuff whose press just closes it: cost of a line
        cost = (math.sqrt(1 + q * q) - 1) / q + push(q) / q
        best = max(best, abs(cost - q / math.sqrt(1 + q * q)))
    most = lambda b, r, top=1.0: (b / r**2) * (top - (b / r**2) / math.hypot(1, b / r**2)) * (1 if not mut else 40)
    snap = 1.4 / math.hypot(1, 1.4)
    rows, win = [], []
    for b in (1.25, 1.4):
        for spot in (NEAR, WIDE, FAR):
            q = ring(b, 8.4, spot)
            rows.append((b, spot[0], q["press"], most(b, spot[0]), most(b, spot[0], snap)))
            lo = 2.622 * math.sqrt(1 + b * b) + 0.02
            f = lambda D: ring(b, D, spot, 160)["press"] - most(b, spot[0])
            win.append(8.4 if f(8.4) < 0 else brentq(f, lo, 8.4, xtol=0.01) if f(lo) < 0 else lo)
    ok = best < 1e-12 and all(r[2] > 5 * r[3] for r in rows) and max(win) < 5.0
    return ok, (
        "press asked at 8.4 against the most the neck's lines bear (all of it; before lines snap at 1.4): "
        + "; ".join("b %.2f, %.2f a: %.1f against %.2f, %.2f" % r for r in rows)
        + ". Enough only below rest gaps of "
        + ", ".join("%.2f" % x for x in win)
    )


def w4(mut=False):
    """a charge beside a pole of q half-steps: lowest level by the equation on a ball, and what rest energy hovers"""
    q, n = 6.0, 4000
    th = (np.arange(n) + 0.5) * PI / n
    h = PI / n
    sn, mid = np.sin(th), np.sin(np.arange(1, n) * h)
    lev = []
    for m in (6.0, 5.0, 0.0):
        V = ((m + q * np.cos(th)) / sn) ** 2
        d = V.copy()
        d[:-1] += mid / sn[:-1] / h**2
        d[1:] += mid / sn[1:] / h**2
        o = -mid / np.sqrt(sn[:-1] * sn[1:]) / h**2
        lev.append(eigh_tridiagonal(d, o, select="i", select_range=(0, 1))[0])
    low = max(abs(x[0] / q - 1) for x in lev)
    out = []
    for D0 in (8.4, 5.6, 4.75):
        r = ring(1.4, D0, WIDE)
        for i, u in enumerate(U):
            Q = E1 * 1.4 * math.sqrt(u["s"]) * (1 if not mut else 1e6)
            M0 = math.sqrt(Q) / WIDE[0] / r["v"][i]
            out.append((M0 * u["gev"] / 1e3, r["m"][i] * u["e"] / M0, 2 * Q))
    Q = E1 * 1.4 * math.sqrt(U[0]["s"])
    drop = 1 / (E1**2 / (4 * PI) * math.sqrt(2 * Q) / WIDE[0])  # a free charge falls to its lowest level, clocks
    load = out[0][1] * E1 / (4 * PI * WIDE[0] ** 2) / math.sqrt(U[0]["s"])
    ok = low < 1e-3 and 1e3 < out[0][0] < 1e5 and 100 < out[1][0] < 1e4 and drop < 1 and load > 1e5
    return ok, (
        "lowest rest-energy^2 beside a pole: q/r^2, off by %.0e (spin nought); spin 1/2: nought. In balance "
        "at 3.16 a "
        "hangs a charge of spin nought of %s TeV at a rest gap of 8.4, %s at 5.6, %s at 4.75; %s of them on "
        "%s tracks. "
        "Higher levels fall in %.0e clocks. All of one sign, their own field would be %.0e of the plane's"
        % (low, two([o[0] for o in out[:2]], "%.0f"), two([o[0] for o in out[2:4]], "%.0f"),
           two([o[0] for o in out[4:]], "%.0f"), two([o[1] for o in out[:2]]), two([o[2] for o in out[:2]]), drop, load)
    )


def w5(mut=False):
    """loose pieces that circle: two that pass within sqrt(2 mu)/pace fall onto each other; the count drops out"""
    g, v = 0.02, 0.1  # energy -g/R^2, reduced weight one
    bc = math.sqrt(2 * g) / v
    hit = []
    for f in (0.97, 1.03):
        y0 = [60 * bc, f * bc, -v, 0.0]
        fun = lambda t, y: [y[2], y[3], *(-2 * g * np.array(y[:2]) / (y[0] ** 2 + y[1] ** 2) ** 2)]
        stop = lambda t, y: math.hypot(y[0], y[1]) - 0.02 * bc
        stop.terminal = True
        s = solve_ivp(fun, (0, 150 * bc / v), y0, events=stop, rtol=1e-9, atol=1e-12)
        hit.append(len(s.t_events[0]) > 0)
    rows = []
    for D0 in (8.4, 5.6):
        r = ring(1.4, D0, WIDE)
        for i, u in enumerate(U):
            m, w = r["m"][i], r["v"][i]
            V = m * u["A"] / r["pack"][i]
            soon = V * w / (math.sqrt(2) * PI * m)
            c = 59.2 * m * u["e"] / (V * w**3)  # crowding x M0^4, one kind
            M0 = (c / 3) ** 0.25
            slow = PI**2 / 2 * M0**3 / (2 * u["e"]) * (1 + c / M0**4)  # against the sum above, quanta of best M0
            rows.append((soon, soon / slow * (1 if not mut else 1e20), M0 * u["gev"], u["write"]))
    kick = [r["m"][i] * u["A"] * PI * 12 * WIDE[0] ** 2 / 2 / (r["F"] * r["v"][i]) ** 2 for i, u in enumerate(U)]
    ok = hit == [True, False] and all(100 < q[0] < 1e4 for q in rows) and all(q[1] < 1e-6 * q[3] for q in rows)
    return ok, (
        "capture at the rule's edge: 0.97 in, 1.03 out: %s. Circling pieces fall onto each other after %s "
        "clocks at 8.4, "
        "%s at 5.6, into however many the weight is cut; quanta so light that they pass as waves, at the "
        "very best %s "
        "(of %s GeV). Shortest writes %s. By stirring the planes they last %s clocks x their count"
        % (hit, two([q[0] for q in rows[:2]], "%.0f"), two([q[0] for q in rows[2:]], "%.0f"),
           two([max(rows[i][1], rows[i + 2][1]) for i in (0, 1)], "%.0e"), two([q[2] for q in rows[:2]], "%.0e"),
           two([q[3] for q in rows[:2]], "%.0e"), two(kick, "%.0e"))
    )


def w6(mut=False):
    """like charges as what holds holes off: how much a hole can keep, how hard that pushes, is it steady"""
    out = []
    for D0 in (8.4, 5.6):
        r = ring(1.4, D0, WIDE)
        for i, u in enumerate(U):
            m = r["m"][i]
            q = 1.3 * m * (1 if not mut else 1e6)  # all holes together: the edge field 1.3 on area r_hole^2 = m
            asked = m * u["A"] * r["v"][i] ** 2 / WIDE[0]
            out.append(asked / (4 * PI * q * (1.4 + q / 2) / WIDE[0] ** 2))
    n = []
    r = ring(1.4, 5.6, WIDE)
    for x in (1.7, 3.16, 4.2):
        zz = lambda y: float(np.interp(y, r["G"].r, r["z"]))
        W = lambda y: (math.log(1 + 4 / 0.27**2) + math.log(1 + y * y / zz(y) ** 2)) / (16 * y * y)
        f = lambda y: (W(y * 1.02) - W(y / 1.02)) / y
        n.append(-(math.log(-f(x * 1.05)) - math.log(-f(x / 1.05))) / (2 * math.log(1.05)))
    ok = min(out) > 1e3 and all(2 < q < 3.3 for q in n)
    return ok, (
        "a hole keeps poles only up to an edge field of 1.3 (677), so like poles push its ring out %s times "
        "too weakly at "
        "8.4, %s at 5.6. The draw inward goes as 1/r^%.1f, ^%.1f, ^%.1f at 1.7, 3.16, 4.2 a: steeper than "
        "like charges' "
        "1/r^2, so where they balance is a hilltop; circling and lowest levels go as 1/r^3"
        % (two(out[:2], "%.0e"), two(out[2:], "%.0e"), *n)
    )


# ------------------------------------------------------------ a cloud of one kind of quantum, one turn each
def legendre_q(L, x):
    x = np.maximum(x, 1 + 1e-13)
    out, near = np.empty_like(x), x < 1.4
    y = x[near]
    p, q = 0.5 * np.log((y + 1) / (y - 1)), None
    if L:
        q = y * p - 1
        for k in range(1, L):
            p, q = q, ((2 * k + 1) * y * q - k * p) / (k + 1)
    out[near] = q if L else p
    y = x[~near]
    out[~near] = (
        math.sqrt(PI) * gamma(L + 1) / gamma(L + 1.5) / (2 * y) ** (L + 1)
        * hyp2f1((L + 1) / 2, (L + 2) / 2, L + 1.5, 1 / y**2)
    )
    return out


def three_j(a, b, c):
    """(a b c; 0 0 0)^2 = half the integral of three Legendre polynomials"""
    x, w = np.polynomial.legendre.leggauss(30)
    P = lambda n: np.polynomial.legendre.legval(x, [0] * n + [1])
    return float((w * P(a) * P(b) * P(c)).sum() / 2)


def motion(G, ds, l, V, sign=1):
    f = ((G.r[1:] + G.r[:-1]) / 2) ** 2 / (ds[1:] + ds[:-1])
    w = G.r * np.sqrt(ds)
    d = np.zeros(G.n)
    d[:-1] += f
    d[1:] += f
    d[-1] += G.r[-1] ** 2 / ds[-1]
    d[0] += 1 / ds[0] if sign < 0 else 0
    return d / w**2 + l * (l + 1) / (2 * G.r**2) + V, -f / (w[1:] * w[:-1])


def settle(G, ds, own, oth, l, g, S):
    """lowest state with l turns in the cloud's own draw S = m M0^2; steps after Anderson"""
    X, R = [], []
    for _ in range(3000):
        e, y = eigh_tridiagonal(*motion(G, ds, l, -S * (own + oth) @ g / 2), select="i", select_range=(0, 0))
        f = y[:, 0] ** 2 - g
        if abs(f).sum() < 1e-9:
            break
        X, R = (X + [g.copy()])[-8:], (R + [f])[-8:]
        if len(X) > 1:
            dR = np.array([R[-1] - q for q in R[:-1]]).T
            dX = np.array([X[-1] - q for q in X[:-1]]).T
            c = np.linalg.lstsq(dR, f, rcond=1e-10)[0]
            g = g + 0.4 * f - (dX + 0.4 * dR) @ c
        else:
            g = g + 0.4 * f
        g = np.maximum(g, 0)
        g /= g.sum()
    return e[0], np.abs(y[:, 0]), abs(f).sum()


def shakes(G, ds, l, S, e, y, V, own, Ko, Kx, L, both=1, even=1):
    """fastest growth (x M0) of shakes with L lobes, all 2l + 1 kinds alike filled; the planes held still"""
    ls = [p for p in range(abs(l - L), l + L + 1) if (l + L + p) % 2 == 0]
    n = G.n
    A = np.zeros((n * len(ls),) * 2)
    B = A.copy()
    k = [(2 * l + 1) * (2 * p + 1) / (4 * PI) * three_j(l, p, L) for p in ls]
    for i, p in enumerate(ls):
        d, o = motion(G, ds, p, V, even)
        q = slice(i * n, (i + 1) * n)
        A[q, q] = np.diag(d - e) + np.diag(o, 1) + np.diag(o, -1)
        B[q, q] += A[q, q]
        for j in range(len(ls)):
            t = -S * 2 * PI / (2 * l + 1) * math.sqrt(k[i] * k[j]) * y[:, None] * (Ko + both * Kx) * y[None]
            B[q, slice(j * n, (j + 1) * n)] += t
    return float(np.abs(np.sqrt(np.linalg.eigvals(A @ B).astype(complex)).imag).max())


def flat_cloud(l, S, L, D=None, n=150, R=30.0, r0=3.0, both=1):
    """between two flat planes D apart (five-dimensional draw), or in ordinary gravity (D None)"""
    G = Grid(n, R, True)
    r, a, b = G.r, G.r[:, None], G.r[None]
    if D is None:
        own = 1 / np.maximum(a, b)
        oth = 0 * own
        Ko, Kx = 2 / (2 * L + 1) * np.minimum(a, b) ** L / np.maximum(a, b) ** (L + 1), 0 * own
    else:
        own, oth, _ = kernels(r, np.full(n, D / 2), G.dr)
        Ko, Kx = lobes(r, np.full(n, D / 2), own, L)
    g = bell(G, (r0, 0.4 * r0), 0)
    e, y, err = settle(G, G.dr, own, oth, l, g, S)
    V = -S * (own + oth) @ y**2 / 2
    return shakes(G, G.dr, l, S, e, y, V, own, Ko, Kx, L, both) / abs(e), float((y * y * r).sum()), err, e


def lobes(r, z, own, L):
    a, b = r[:, None], r[None]
    q = legendre_q(L, 1 + ((a - b) ** 2 + (z[:, None] - z[None]) ** 2) / (2 * a * b) + 1e-13)
    np.fill_diagonal(q, 2 * r * r * np.diag(own) - sum(1 / k for k in range(1, L + 1)))
    return q / (a * b), legendre_q(L, 1 + ((a - b) ** 2 + (z[:, None] + z[None]) ** 2) / (2 * a * b)) / (a * b)


def neck_cloud(b, D0, l, S, n=200, R=40.0):
    """the cloud on the neck that it holds itself"""
    G = Grid(n, R)
    g = bell(G, WIDE, 0)
    F, z, ds = shape(G, b, g, D0)
    for _ in range(80):
        own, oth, down = kernels(G.r, z, ds)
        e, y, err = settle(G, ds, own, oth, l, g, S)
        g = y * y
        load = g * (down @ g)
        k = float(load.sum())
        at = np.cumsum(ds) - ds / 2
        psi = y / (G.r * np.sqrt(ds))
        slope = np.gradient(np.r_[psi[0], psi], np.r_[-at[0], at])[1:]
        F, z1, ds1 = shape(G, b, load / k, D0, 0.5 * G.r**2 * slope**2 / (4 * PI * S) / k)
        if z1 is None:
            return None
        far = abs(z1 - z).max()
        z, ds = 0.4 * z + 0.6 * z1, 0.4 * ds + 0.6 * ds1
        if far < 1e-6:
            break
    own, oth, _ = kernels(G.r, z, ds)
    V = -S * (own + oth) @ g / 2
    Ko, Kx = lobes(G.r, z, own, 1)
    grow = shakes(G, ds, l, S, e, y, V, own, Ko, Kx, 1)
    m = [math.sqrt(F / k / u["A"]) for u in U]
    M0 = [math.sqrt(S / x) for x in m]
    dens = float((g / (4 * PI * G.r**2 * ds)).max())
    return dict(m=m, M0=M0, r=float((g * G.r).sum()), waist=float(g[G.r < 1.2].sum()), far=far, err=err,
                fold=[x / max(grow, 1e-12) for x in M0], pack=[x * u["A"] * dens for x, u in zip(m, U)])


def w7(mut=False):
    one, two_ = flat_cloud(1, 2.0, 2, R=60.0, r0=6.0), flat_cloud(2, 4.0, 2, R=80.0, r0=9.0)
    five, back = flat_cloud(1, 6.5 if not mut else 0.5, 1, D=2.0), flat_cloud(0, 2.0, 1, D=2.0)
    fine = flat_cloud(1, 6.5, 1, D=2.0, n=230)
    q, low = neck_cloud(1.4, 5.5, 1, 6.8), neck_cloud(1.4, 5.0, 0, 1.8, R=30.0)
    ok = one[0] < 1e-3 and 0.01 < two_[0] < 0.03 and back[0] < 1e-3
    ok = ok and 0.1 < five[0] < 0.16 and abs(five[0] / fine[0] - 1) < 0.1 and q["far"] < 1e-5 and max(q["fold"]) < 1e5
    ok = ok and min(low["fold"]) > 1e9 and low["far"] < 1e-5
    return ok, (
        "shakes of a hollow cloud, growth over its hold: ordinary gravity, one turn %.0e, two turns %.3f "
        "(as in print: "
        "only none and one stand). In five dimensions one turn grows too, %.2f (finer %.2f), sideways; no "
        "turn stands "
        "(%.0e). On the neck at a rest gap of 5.5, b 1.4: %s E on each plane, quanta of %s GeV, %.1f a out, "
        "%.0e of it at "
        "the waist, packing %s, off e-fold in %s clocks. "
        "With no turn, at 5.0: %s E, %s GeV, %.1f a out on the mean, %.0e at the waist; it stands"
        % (one[0], two_[0], five[0], fine[0], back[0], two(q["m"]),
           two([x * u["gev"] for x, u in zip(q["M0"], U)], "%.0f"),
           q["r"], q["waist"], two(q["pack"], "%.0e"), two(q["fold"], "%.0f"), two(low["m"]),
           two([x * u["gev"] for x, u in zip(low["M0"], U)], "%.0f"), low["r"], low["waist"])
    )


def w8(mut=False):
    rows = []
    for D0 in (8.4, 5.6):
        r = ring(1.4, D0, WIDE)
        for i, u in enumerate(U):
            m = r["m"][i]
            life = 7.9e27 * m * m * (1 if not mut else 1e-9)
            w = life / u["write"]
            rows.append((math.sqrt(m), math.sqrt(m / 12), w, w / 144, m * u["J"] / C**2))
    ok = rows[0][2] > 100 and rows[1][2] < 1 and rows[0][3] > 1
    return ok, (
        "small holes, one / twelve on a plane, 8.4: %s a wide, %s; the one lasts %s shortest writes, twelve "
        "%s; 5.6: %s "
        "and %s. The weight is %s kg at 8.4"
        % (two([q[0] for q in rows[:2]], "%.3f"), two([q[1] for q in rows[:2]], "%.4f"), two([q[2] for q in rows[:2]]),
           two([q[3] for q in rows[:2]]), two([q[2] for q in rows[2:]]), two([q[3] for q in rows[2:]]),
           two([q[4] for q in rows[:2]]))
    )


def w9(mut=False):
    """what is no matter: lines' own energy, and lumps of the planes' field: packed no tighter than about s"""
    top = math.hypot(1, 1.4) - 1  # lines about to snap
    rows = []
    for D0 in (8.4, 5.6):
        r = ring(1.4, D0, WIDE)
        rows += [(top / p, (top / p) ** 2, (1 / p) ** 2 * (1 if not mut else 1e12)) for p in r["pack"]]
    ok = all(q[1] < 1e-5 and q[2] < 1e-5 for q in rows)
    return ok, (
        "lines packed to b = 1.4 weigh %.2f s: %s of the weight at 8.4, %s at 5.6, and as the pull goes as "
        "the square, %s "
        "and %s of the pull; lumps at one s: %s and %s"
        % (top, *(two([q[j] for q in rows[i : i + 2]], "%.0e") for j in (0, 1) for i in (0, 2)),
           two([q[2] for q in rows[:2]], "%.0e"), two([q[2] for q in rows[2:]], "%.0e"))
    )


def w10(mut=False):
    """light, and the bulk's own waves: no matter, twice the draw; held by lines, or streaming by and made up anew"""
    out = []
    for D0 in (8.4, 5.6):
        r = ring(1.4, D0, WIDE)
        for i, (u, held) in enumerate(zip(U, (1e-7, 2e-10))):
            m = r["m"][i] / math.sqrt(2)
            by = m * u["write"] / (2 * WIDE[0]) * (1 if not mut else 0)
            out.append(((held / m) ** 2, r["pack"][i] / math.sqrt(2) / 2, by))
    fall = [ring(1.4, 5.6, WIDE)["m"][i] * u["write"] / t for i, (u, t) in enumerate(zip(U, (230, 1160)))]
    ok = max(q[0] for q in out) < 1e-8 and min(q[1] for q in out) > 1e3 and min(q[2] for q in out) > 1e10
    return ok, (
        "light needs %s of the weight. What lines hold gives %s of the pull at 8.4, %s at 5.6; circling "
        "light presses with "
        "%s s; streaming by it takes %s E a write (weights that fall by: %s)"
        % ("0.71", two([q[0] for q in out[:2]], "%.0e"), two([q[0] for q in out[2:]], "%.0e"),
           two([q[1] for q in out[2:]], "%.0e"), two([q[2] for q in out[2:]], "%.0e"), two(fall, "%.0e"))
    )


def w11(mut=False):
    """a hole drawn out from plane to plane: it pulls with weight/(2 length), and breaks if longer than 3.6 widths"""
    out = []
    for D0 in (8.4, 5.6):
        r = ring(1.4, D0, WIDE)
        D = 2 * float(np.interp(WIDE[0], r["G"].r, r["z"]))
        for u in U:
            M = 2 * D * r["F"] / u["A"]  # in E, all of it
            wide = 2 * (3 * PI / 8) * M / D  # its half-width in a: 2 G5 M/D, G5 = 3 pi/8 for E = a = 1
            out.append((M, wide * (1 if not mut else 1e9), 15 * wide, D))
    hold = (D / 3.6) * D / (2 * 3 * PI / 8)
    ok = all(q[1] < 1e-5 for q in out) and hold > 1
    return ok, (
        "a stretched hole asks for %s E at 8.4, %s at 5.6, 1e3 to 1e5 times less than weights; it is %s a "
        "wide and falls "
        "into beads in some %s clocks. One that doesn't break would weigh %.1f E"
        % (two([q[0] for q in out[:2]]), two([q[0] for q in out[2:]]), two([q[1] for q in out[2:]], "%.0e"),
           two([q[2] for q in out[2:]], "%.0e"), hold)
    )


def w12(mut=False):
    """position n's own mass as the weight on its side"""
    rows, need, both, holes = [], [], [], []
    r = ring(1.4, 5.6, WIDE)
    k = r["F"] / r["K"]
    for i, u in enumerate(U):
        V = 4 * PI / 3 * (3 * u["a"]) ** 3
        rows.append([rho * V * C**2 / u["J"] * (1 if not mut else 1e30) for rho in (1e-20, 1.2, 5.5e3, 1e18)])
        push = PI**2 / 2
        ours = lambda m2: (r["F"] + push * m2) / (u["A"] * k * m2 - push)
        floor = push / (u["A"] * k)
        need.append((floor, brentq(lambda m2: ours(m2) - 1, 1.01 * floor, 1)))
        both.append(ours(r["m"][i] / 10) / r["m"][i])
        old = math.sqrt(4.35e17 / u["clock"] / 7.9e27)  # a hole as old as the sky, in E
        holes.append((old, math.sqrt(old), old * u["J"] / C**2))
    lop = lambda q: (q * q * r["vo"] + r["vx"]) / (r["vo"] + r["vx"])
    top = brentq(lambda q: r["press"] * lop(q) - 1, 1, 50)
    ok = max(q[3] for q in rows) < 1e-15 * min(q[0] for q in need) * 1e3 and abs(both[0] - 10) < 0.1 and 1 < top < 5
    return ok, (
        "position n's own, within 3 a, thin gas, air, rock, densest matter: %s; %s E. Under %s E there no "
        "weight on ours "
        "is enough; with ours one whole E, theirs must be %s. A tenth of its share there asks %.1f times "
        "ours. Lopsided by "
        "more than %.1f to 1 ours presses with over one s. A hole of theirs as old as the sky: %s E, %s a wide, %s kg"
        % (", ".join("%.0e" % q for q in rows[0]), ", ".join("%.0e" % q for q in rows[1]), two([q[0] for q in need]),
           two([q[1] for q in need]), both[0], top, *(two([h[j] for h in holes], "%.0e") for j in (0, 1, 2)))
    )


def w13(mut=False):
    """the least packing, with the ring anywhere and no more than one E on a plane"""
    rows = []
    for r0 in (3.16, 6.0, 12.0, 24.0):
        G = Grid(320, 60.0 * max(1, r0 / 6))
        g = bell(G, (r0, r0 / 4))
        load, z = g, None
        for _ in range(200):
            F, z1, ds = shape(G, 1.4, load / load.sum(), 5.6 if not mut else 5.6)
            z = z1 if z is None else (z + z1) / 2
            _, _, down = kernels(G.r, z, ds)
            new = g * (down @ g)
            if abs(new / new.sum() - load / load.sum()).max() < 1e-8:
                break
            load = new
        K, dens = F / float(load.sum()), float((g / (4 * PI * G.r**2 * ds)).max())
        rows.append((r0, [math.sqrt(K / u["A"]) for u in U], [math.sqrt(K * u["A"]) * dens for u in U]))
    pw = math.log(rows[-1][1][0] / rows[-2][1][0]) / math.log(2)
    pk = math.log(rows[-1][2][0] / rows[-2][2][0]) / math.log(2)
    least = [q * (1 / m) ** (pk / pw) for q, m in zip(rows[-1][2], rows[-1][1])]
    if mut:
        least = [q * 1e-3 for q in least]
    known = [q * u["si"] / 9e34 for q, u in zip(least, U)]
    ok = min(least) > 5 and pk < -1
    return ok, (
        "rest gap 5.6: "
        + "; ".join("ring at %.0f a: %s E, packing %s" % (r0, two(m), two(k, "%.0e")) for r0, m, k in rows)
        + ". With all of E on each plane the packing is still %s s, %s times a neutron star's middle"
        % (two(least, "%.0f"), two(known, "%.0e"))
    )


LOG = None  # a list here keeps the run: time, waist, tube's middle, height of the waist, nearest ring
# ------------------------------------------------------------ in time: a moving sheet, and rings that slide on it
_xg, _wg = np.polynomial.legendre.leggauss(24)


def rise(c, ra, rb, b, first=False):
    if rb is None:
        r = 2 * ra / (_xg + 1)
        return float((_wg / 2 / ra * c * r * r / np.sqrt(r**4 + b * b - c * c)).sum())
    if first:
        X = math.sqrt(rb - ra)
        x = (_xg + 1) / 2 * X
        return float((_wg * X * x * c / np.sqrt((ra + x * x) ** 4 + b * b - c * c)).sum())
    r = ra + (_xg + 1) / 2 * (rb - ra)
    return float((_wg / 2 * (rb - ra) * c / np.sqrt(r**4 + b * b - c * c)).sum())


def draw(R, Z, mu, K, w):
    """gravity on rings of share mu, both planes alike: outward and upward parts"""
    a, b = R[:, None], R[None]
    P, M = (a + b) ** 2, (a - b) ** 2
    out, up = np.zeros(len(R)), np.zeros(len(R))
    for sg in (-1, 1):
        h = Z[:, None] + sg * Z[None]
        h2 = h * h + (w * w * a * b / 10 if sg < 0 else 0)
        p, d = P + h2, M + h2
        W = np.log(p / d) / (4 * a * b)
        out += K / 2 * mu * (((2 * (a + b) / p - 2 * (a - b) / d) / (4 * a * b) - W / a) @ mu)
        up += K / 2 * mu * ((2 * h * (1 / p - 1 / d) / (4 * a * b)) @ mu)
    return out, up


def go(b, D0, A, spot=WIDE, nr=5, vout=0.0, cut=None, tmax=400.0, N=90, dt=0.025, snap=2.9, far=14.0, hold=0.0):
    """start from the still neck; let the rings go (or bear a part of them, send them outward, or let the pull fade over
    cut clocks)"""
    q = (np.arange(nr) + 0.5) / nr
    R = spot[0] + spot[1] * math.sqrt(2) * erfinv(2 * q - 1)
    w, mu, Z = 0.8 * spot[1] / spot[0], np.full(nr, 1 / nr), 1.3 * np.log(R + 0.1)
    for _ in range(300):
        up = draw(R, Z, mu, 1.0, w)[1]

        def climb(K):
            c, z, ra, zz = math.hypot(1, b), 0.0, 1.0, []
            for k in range(nr):
                z += rise(c, ra, R[k], b, k == 0)
                zz.append(z)
                c, ra = c - K * up[k] / (4 * PI), R[k]
                if not z == z or c >= math.sqrt(ra**4 + b * b):
                    return 1e9, None
            return 2 * (z + rise(c, ra, None, b)), np.array(zz)

        hi = 1.0
        while climb(hi)[0] < D0:
            hi *= 1.5
        K = brentq(lambda x: climb(x)[0] - D0, 0, hi, xtol=1e-10)
        new = climb(K)[1]
        if abs(new - Z).max() < 1e-10:
            break
        Z = (Z + new) / 2
    M = math.sqrt(K / A) * A / (4 * PI) * mu
    up = draw(R, Z, mu, K, w)[1]
    cs = np.r_[math.hypot(1, b), math.hypot(1, b) - np.cumsum(up) / (4 * PI)]
    x = np.linspace(0, math.sqrt(far - 1), 6000)
    r = 1 + x * x
    c = cs[np.searchsorted(R, r)]
    zp = np.r_[math.hypot(1, b), c[1:] / np.sqrt(np.maximum(r[1:] ** 4 + b * b - c[1:] ** 2, 1e-12)) * 2 * x[1:]]
    z = np.r_[0, np.cumsum((zp[1:] + zp[:-1]) / 2 * np.diff(x))]
    s = np.r_[0, np.cumsum(np.hypot(np.diff(r), np.diff(z)))]
    at = np.linspace(0, 1, N + 1) ** 1.25 * s[-1]
    X = np.c_[np.interp(at, s, r), np.interp(at, s, z)]
    d, mid = np.diff(X, axis=0), (X[1:] + X[:-1]) / 2
    e = np.sqrt(mid[:, 0] ** 4 + b * b) * np.hypot(d[:, 0], d[:, 1])  # each link's energy: kept but for the rings
    V, P, Q = np.zeros_like(X), np.zeros_like(X), np.c_[R, Z]
    W = np.c_[np.full(nr, vout), np.zeros(nr)]
    rub = np.where(X[:, 0] > 8, 0.3 * (X[:, 0] - 8) / (far - 8), 0.0)
    a, t = 1.0, 0.0
    for _ in range(int(tmax / dt)):
        d, mid = np.diff(X, axis=0), (X[1:] + X[:-1]) / 2
        L2 = (d * d).sum(1) + 1e-300
        f = ((mid[:, 0] ** 4 + b * b) / e)[:, None] * d
        gr = L2 / e * mid[:, 0] ** 3
        F = np.zeros_like(X)
        F[:-1] += f
        F[1:] -= f
        F[:-1, 0] -= gr
        F[1:, 0] -= gr
        if cut is not None:
            left = max(0.0, 1 - t / cut)
            for k in range(nr if left else 0):
                i = int(np.argmin(abs(X[:, 0] - R[k]) + (X[:, 1] < 0.3) * 9))
                F[i, 1] += up[k] * left**2 / (4 * PI)
        else:
            H = np.c_[draw(Q[:, 0], Q[:, 1], mu, K, w)] / (4 * PI)
            H = H.reshape(2, nr).T if H.shape != (nr, 2) else H
            for k in range(nr):  # each ring rests on the sheet and slides along it
                u = np.clip(((Q[k] - X[:-1]) * d).sum(1) / L2, 0, 1)
                foot = X[:-1] + u[:, None] * d
                j = int(((Q[k] - foot) ** 2).sum(1).argmin())
                fo = 400.0 * (Q[k] - foot[j])
                F[j] += (1 - u[j]) * fo
                F[j + 1] += u[j] * fo
                H[k] -= fo
                e[j] += dt * float(fo @ ((1 - u[j]) * V[j] + u[j] * V[j + 1]))
            H[:, 0] *= 1 - hold
            W += dt * H / M[:, None]
            Q = Q + dt * W
        F[0] *= 2
        P += dt * F - dt * rub[:, None] * P
        P[-1] = 0
        P[0, 1] = 0
        en = np.zeros(N + 1)
        en[:-1] += e / 2
        en[1:] += e / 2
        en[0] *= 2
        V = P / en[:, None]
        sp = np.hypot(V[:, 0], V[:, 1])
        if sp.max() > 0.999:
            V[sp > 0.999] *= (0.999 / sp[sp > 0.999])[:, None]
        X = X + dt * V
        t += dt
        a = float(X[:, 0].min())
        if LOG is not None:
            LOG.append((t, a, float(X[0, 0]), float(X[X[:, 0].argmin(), 1]), float(Q[0, 0]), float(Q[0, 1])))
        if b / a**2 > snap:
            return "lines snap", t, a, Q
        if a > 2.5:
            return "runs open", t, a, Q
    return "stands", t, a, Q


def w14(mut=False):
    A = U[0]["A"] * (1 if not mut else 1e-4)
    still = go(1.4, 5.5, A, tmax=60, hold=1.0)
    drop = go(1.4, 5.5, A)
    deep = go(1.25, 8.4, A)
    off = [go(1.4, D, A, cut=x, tmax=60) for D in (8.4, 5.5) for x in (0.01, 5.0)]
    away = [go(1.4, 5.5, A, vout=v, tmax=100) for v in (0.03, 0.1, 0.3)]
    global LOG
    LOG = []
    go(1.4, 5.5, A, hold=0.98, tmax=1500, N=60, dt=0.035)
    wide, LOG = max(q[1] for q in LOG), None
    low = min(q[3][:, 1].min() for q in (drop, deep))
    ok = still[0] == "stands" and abs(still[2] - 1) < 0.02 and drop[0] == deep[0] == "lines snap"
    ok = ok and 200 < drop[1] < 260 and 140 < deep[1] < 175 and low > 1.3
    ok = ok and all(q[0] == "lines snap" for q in off + away)
    ok = ok and off[0][1] < 5 and wide > 1.4
    return ok, (
        "held, the neck stands (waist %.3f after 60 clocks). Let go, it doesn't run open: the waist thins "
        "and its lines "
        "snap after %.0f clocks at 5.5, %.0f at 8.4 (large l: 5 times that), the nearest ring then %.2f a "
        "out and %.2f a "
        "above the middle. Let down slowly, 98 in 100 of it borne, it goes the other way: the waist widens "
        "to %.1f and meets "
        "the ring. Pull off at once, or over 5 clocks: %s at 8.4, %s at 5.5. Sent outward at 0.03, 0.1, 0.3 of "
        "light's speed: %s clocks"
        % (still[2], drop[1], deep[1], min(drop[3][:, 0].min(), deep[3][:, 0].min()), low, wide,
           two([q[1] for q in off[:2]], "%.1f"), two([q[1] for q in off[2:]], "%.1f"),
           ", ".join("%.0f" % q[1] for q in away))
    )


def w15(mut=False):
    """a body at the tube's exact centre, first order: a sheet's energy there changes by M/(4 R^2) x (2 r^4/T^2 - 1) of
    itself (push and lines, clocks and lengths), T^2 = r^4 + b^2; R the distance.  What it does to the rest gap"""

    def extra(D0, b):  # both sheets, the still neck of that rest gap with b^2 lines, less what doesn't hang on the gap
        q = (D0 / 2.6220576) ** 2
        a = math.sqrt((q - math.sqrt(q * q - 4 * b * b)) / 2)
        top = 400.0
        x = np.linspace(0, math.sqrt(top - a), 40001)
        r = a + x * x
        T2, c2 = r**4 + b * b, a**4 + b * b
        root = np.sqrt((r + a) * (r * r + a * a))  # sqrt(r^4 - a^4) = x root
        z = np.r_[0, np.cumsum((1 / root[1:] + 1 / root[:-1]) * np.diff(x))] * math.sqrt(c2)
        w = T2 / root * (2 * r**4 / T2 - 1) / (r * r + z * z) * 2  # T sqrt(1 + z'^2) dr = T^2/sqrt(r^4 - a^4) dr
        h = D0 / 2
        both = 2 * PI * float(((w[1:] + w[:-1]) / 2 * np.diff(x)).sum()) - 2 * PI * (top - a) - 2 * PI * a
        return both - 2 * PI * h * (PI / 2 - math.atan(top / h))

    out = []
    for b in (1.05, 1.25, 1.4):
        D = 2.6220576 * math.sqrt(1 + b * b)
        out.append(-(extra(D + 1e-3, b) - extra(D - 1e-3, b)) / 2e-3 * (1 if not mut else -1))
    r = (np.arange(400000) + 0.5) * 1e-3  # two flat planes 4 a apart, by the same rule
    flat = lambda h: 2 * PI * (float((r * r / (r * r + h * h) - 1).sum()) * 1e-3 - h * (PI / 2 - math.atan(400 / h)))
    far = -(flat(2.001) - flat(1.999)) / 4e-3
    ok = all(q > 0 for q in out) and abs(far / (PI**2 / 2) - 1) < 1e-3
    return ok, (
        "a body of one E at the exact centre pushes the planes apart, by %.1f, %.1f, %.1f s a^2 at b 1.05, 1.25, 1.4 "
        "(flat planes %.2f, the record's 4.93). To pull like the ring at 5.6 a it would have to weigh %.1f "
        "E below nought"
        % (*out, far, ring(1.4, 5.6, WIDE)["F"] / out[2])
    )


ALL = (w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15)
CHECKS = [("W%d" % (i + 1), f) for i, f in enumerate(ALL)]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for name, f in CHECKS:
        t1 = time.time()
        if mut:
            try:
                ok = f(True)[0]
            except Exception as x:  # a crash is no catch
                ok = True
                print("   ", name, "crashed:", x)
            print(name, "mutant", "NOT CAUGHT" if ok else "caught")
            bad += bool(ok)
        else:
            ok, text = f()
            print(name, "ok  " if ok else "FAIL", text, "[%.0f s]" % (time.time() - t1), flush=True)
            bad += not ok
    print("%s, %.0f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
