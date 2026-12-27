#!/usr/bin/env python3
"""check_gap_769.py -- second reading of GAP-769.md and OPEN-NUMERICS-761.md.  Page: CHECK-GAP-769.md.

Own code from the laws; nothing of the read scripts is imported.  Units: kappa = l = 1 with weight, so half a lone
plane's push is 3 and the need 6; for necks half a push = 1, energies over 4 pi, lines F = b a^2; for ripples a = 1.
  exact:    G1 (the sum of squares), G3, G4's convex sector, G11, G12 (count), G13's constant.
  computed: G1 (rates), G2, G5, G8, G9, G10, G13.     estimate: G6, G7.
  read:     l, r_h, a write in clocks, the rates and numbers of the two pages, the data of O115 (the record's).
  recalled: the Hubble rate, 2.2e-18 a second.
  assumed:  Einstein's law; thin sheets; Born and Infeld's lines; in G8 a pull or push that stays at its place.
The one-lobed ripple below 8 degrees and the two-lobed below 2 were run with 33 digits in C (w/ripp.c); the results
stand in FINE and are compared here with double runs where those reach.
Run: python3 check_gap_769.py [--selftest | --mutants]
"""
import collections
import csv
import glob
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eig
from scipy.optimize import brentq

PI, GN, C = math.pi, 6.6743e-11, 299792458.0
ELL, A0, TW = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), ((1e-6, 26.0), (6e-4, 6.5e4))
FINE = {2: {10: 4.95992e-6, 3: 1.424492e-10, 2: 5.01875e-12, 1: 1.79302e-14, .5: 6.74259e-17, .25: 2.61487e-19},
        1: {10: 6.75671e-7, 8: 1.37457e-7, 6: 1.60555e-8, 4: 6.7006e-10, 3: 6.27517e-11, 2: 2.18909e-12,
            1: 5.6444e-15, .5: 1.27543e-17}}
CSV = os.path.join("drive", "The Method Materials", "COORDINATES-2_13.csv")


def store():
    """the spectra table, looked for upward from this file and from the working directory, then under /home"""
    for top in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        while top != os.path.dirname(top):
            if os.path.exists(os.path.join(top, CSV)): return os.path.join(top, CSV)
            top = os.path.dirname(top)
    return glob.glob(os.path.join("/home/*/*", CSV))[0]


# ------------------------------------------------------------ G1, G2: the gap's shake with weight
def cheb(n, half):
    t = np.cos(PI * np.arange(n + 1) / n); c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** np.arange(n + 1)
    x = np.tile(t, (n + 1, 1)).T
    d = np.outer(c, 1 / c) / (x - x.T + np.eye(n + 1)); d -= np.diag(d.sum(1))
    return (t + 1) * half / 2, d * 2 / half


def g1(mut=False):
    """turned field: (pQ')' - (2/3) f'^2 p Q + w2 e^(-2A) p Q = 0, p = e^(-2A)/f'^2, Q = e^(2A) P;
    at a sheet of push T: p Q' = -e^(-2A) Q/T"""
    seen = []
    for D, k, page in ((.1, 1, 1.273), (.02, 1, 1.048), (.005, 1, 1.012), (.02, .1, 1.023), (.02, 10, 1.384)):
        w = math.sqrt(16.0 * k); y, d = cheb(22, D / 2); co = np.cos(w * y); e2 = np.sqrt(co)
        f1 = math.sqrt(12.0 * k) / co; p = 1 / e2 / f1 ** 2; T = 3 * (1 - w / 4 * math.tan(w * D / 2))
        sq = 2 / 3 * f1 ** 2 * p * (-1 if mut else 1)
        low = []
        for even in (1, 0):
            a = -d @ np.diag(p) @ d + np.diag(sq); m = np.diag(p / e2)
            a[0] = p[0] * d[0]; a[0, 0] += 1 / e2[0] / T; m[0] = 0
            a[-1] = d[-1] if even else np.eye(23)[-1]; m[-1] = 0
            v = eig(a, m)[0]; v = v[np.isfinite(v)]; v = v[abs(v) < 1e6 / D]; low.append(v[np.argmin(v.real)])
        seen.append((low[0].real / (8 * k / D), page, low[1].real))
    ok = all(abs(a - b) < 2e-3 and c > 0 for a, b, c in seen)
    return ok, ("turned field, all shakes at once: %s of 8k/(lD), none else below it. w2 times a positive sum = "
                "sum of p Q'^2 + (2/3) f'^2 p Q^2 + (sheet) Q^2/T: never below nought, for any law of one field whose "
                "slope isn't nought between the sheets" % ", ".join("%.3f" % s[0] for s in seen))


def g2(mut=False):
    """w2 = (2/3) U'' at the still gap (each sheet weighs 3, so a pair moves as 3/2)"""
    def rate(D, m, u, k):
        v2 = 12 * (1 + k) * math.cosh(m * D / 2) ** 2 / m ** 2; t2 = 12 * k * math.sinh(u * D / 2) ** 2 / u ** 2
        th, ct = math.tanh(m * D / 2), 1 / math.tanh(u * D / 2)
        U = lambda x: -6 * x + m * v2 * math.tanh(m * x / 2) + u * t2 * (1 / math.tanh(u * x / 2) if not mut else 0)
        h = D * 1e-3
        return ((U(D + h) - 2 * U(D) + U(D - h)) / h ** 2 * 2 / 3, (U(D + h) - U(D - h)) / 2 / h,
                -4 * (1 + k) * m * th + 4 * k * u * ct)
    a, b = rate(.02, 50, 50, 1), rate(.02, 50, 50, .2)
    edge = brentq(lambda k: rate(.02, 50, 50, k)[0], .05, 3) if a[0] * rate(.02, 50, 50, .05)[0] < 0 else 0
    ok = a[0] > 0 > b[0] and abs(a[1]) < 1e-3 and abs(a[0] / a[2] - 1) < 1e-2 and abs(edge - .2715) < 1e-3
    return ok, ("alike field alone: -4 m tanh(mD/2)/l, a hilltop; with a turned one steady from k = %.3f at equal "
                "masses 1/D (page: 0.27)" % edge)


# ------------------------------------------------------------ G3, G4: a sheet and its turned self
def g3(mut=False):
    """empty space between a sheet and its turned self: energy ~ -(spin sign) sum eta^m/m^5 / D^4"""
    s = lambda eta: sum(eta ** m / m ** 5 for m in range(1, 60))
    val = {}
    for name, sign, eta in (("one number, nought on both", 1, 1), ("one number, slope nought on both", 1, 1),
                            ("a spinning kind: the sheet stops one hand, the turned sheet the other", -1, -1),
                            ("a value that turns its sign", 1, -1)):
        val[name] = -sign * s(eta if not mut else -eta)
    near = [v for n, v in val.items() if "turns its sign" not in n]
    # E = c/D^4: c < 0 pulls and curves down
    return all(v < 0 for v in near) and val["a value that turns its sign"] > 0, (
        "all three kinds pull a sheet and its turned self together, ever more weakly: %s; a value turned: %.3f. The "
        "neck (sphere times line) has no ring in it, so no field can come back turned round it without an edge" % (
            ", ".join("%.3f" % v for v in near), val["a value that turns its sign"]))


def g4(mut=False):
    """an angle held at one value on both sheets: all turns together, and the part with one whole turn between"""
    I = 1.0; n = 0 if mut else 1
    turn = lambda j, D: (2 * PI * j) ** 2 * I / 2 / D
    lnz = lambda D: -.5 * math.log(D) + math.log(sum(math.exp(-turn(j, D)) for j in range(-9, 10)))
    one = lambda D: turn(n, D)
    curv = lambda f, D, h=1e-2: (f(D + h) - 2 * f(D) + f(D - h)) / h ** 2
    at = (1., 2., 5., 9.); low = max(curv(lambda D: -lnz(D), D) for D in at); up = min(curv(one, D) for D in at)
    # its edge: T = (turn)^2/(4 pi) ln, turn^2 = 12 k D^2; it must beat the strip's push (2k + 1) 6 D a/2
    need = lambda k, r: (2 * k + 1) * 3 * r / 3.71 / (12 * k / 4 / PI)
    return low < 0 < up, ("lowest state of all: curves down (%.2g), a hilltop. One whole turn between: curves up "
                          "(%.2g), it holds a sheet from its own turned self. Its edge stays if ln(gap/core) is over "
                          "%.1f to %.1f (k = 1)" % (low, up, need(1, 1.), need(1, 2.85)))


# ------------------------------------------------------------ necks: Born and Infeld's lines, exact shapes
def parts(r, rp, zp, F, L):
    """second change of sqrt(det g + g_ij b^i b^j) for shifts (u, w) of (r, z) and B of the lines, each times one lobe"""
    v = np.eye(6); u, w, B, up, wp, Bp = v
    q = lambda a, b: (np.outer(a, b) + np.outer(b, a)) / 2
    s0 = rp * rp + zp * zp; s1 = 2 * (rp * up + zp * wp); s2 = q(up, up) + q(wp, wp)
    t1 = rp * u + zp * w                                                            # g_s1 = G t1 at first order
    a1, a2 = 2 * r * u, q(u, u); lean = L * (q(u, u) + q(w, w))                     # g22 = r^2 + a1 + a2; g11: + lean
    det0 = s0 * r ** 4
    d1 = s1 * r ** 4 + s0 * 2 * r * r * a1
    d2 = (s2 * r ** 4 + q(s1, a1) * 2 * r * r + s0 * (2 * r * r * a2 + q(a1, a1) + r * r * lean) - L * q(t1, t1) * r * r)
    b1 = s1 * F * F + 2 * s0 * F * B
    b2 = s2 * F * F + 2 * F * q(s1, B) + s0 * q(B, B) + 2 * F * q(t1, Bp) + r * r * q(Bp, Bp) / max(L, 1e-30)
    X0, X1, X2 = det0 + s0 * F * F, d1 + b1, d2 + b2
    S = math.sqrt(X0)
    return X2 / 2 / S - q(X1, X1) / 8 / S ** 3


def gap(a, F, T):
    top2 = a ** 4 + F * F - (a * T) ** 2
    g = lambda q: 2 * a * q / math.sqrt((a * (1 + q * q)) ** 4 + F * F - top2)
    return 2 * math.sqrt(top2) * (quad(g, 0, 1, limit=200)[0] + quad(g, 1, np.inf, limit=200)[0])


def edged(a, F, T, l, even, smax=60, n=90):
    """lowest number of the second change for a neck with an edge of pull T round its throat"""
    L = l * (l + 1.0); W = math.sqrt(a ** 4 + F * F); s = np.sinh(np.linspace(0, np.arcsinh(smax), n + 1))
    f = lambda x, y: [math.sin(y[2]), math.cos(y[2]), math.cos(y[2]) * 2 * y[0] ** 3 / (y[0] ** 4 + F * F)]
    sol = solve_ivp(f, (0, smax), [a, 0, math.asin(a * T / W)], rtol=1e-10, atol=1e-11, dense_output=True).sol
    N = n + 1; A = np.zeros((2 * N + 1, 2 * N + 1)); M = A.copy()
    for i in range(n):
        h = s[i + 1] - s[i]
        for g in (-.5773502691896257, .5773502691896257):
            x = s[i] + h * (1 + g) / 2; r, _, p = sol(x); sn, cs = math.sin(p), math.cos(p)
            dp = cs * 2 * r ** 3 / (r ** 4 + F * F); N1, N2 = (1 - g) / 2, (1 + g) / 2; j = (x / a) ** 2
            X, dX = np.array([N1, N2, 0, 0, 0]), np.array([-1 / h, 1 / h, 0, 0, 0])
            B, dB = np.array([0, 0, N1, N2, 0]), np.array([0, 0, -1 / h, 1 / h, 0])
            end = np.array([0, 0, 0, 0, 1.]) * (j < 1); t, dt = (1 - j) ** 2 * end, -4 * x / a / a * (1 - j) * end
            R = np.array([-cs * X + sn * t, sn * X + cs * t, B, -cs * dX + dp * sn * X + sn * dt + dp * cs * t,
                          sn * dX + dp * cs * X + cs * dt - dp * sn * t, dB])
            k = np.array([i, i + 1, N + i, N + i + 1, 2 * N])
            A[np.ix_(k, k)] += R.T @ parts(r, sn, cs, F, L) @ R * h / 2
            M[np.ix_(k, k)] += ((np.outer(X, X) + np.outer(t, t)) * r * r + np.outer(B, B) / r ** 2) * h / 2
    p = sol(0.)[2]; sn, cs = math.sin(p), math.cos(p); U = np.zeros(2 * N + 1); V = U.copy()
    U[0], U[-1], V[0], V[-1] = -cs, sn, sn, cs
    A += T / 2 * ((1 + L / 2) * np.outer(U, U) + L / 2 * np.outer(V, V))
    drop = {N - 1, 2 * N - 1} | (set() if even else {N}) | (set(range(N, 2 * N)) if l == 0 else set())
    keep = [i for i in range(2 * N + 1) if i not in drop]; con = (V if even else U)[keep]
    Z = np.linalg.svd(con[None])[2][1:].T
    A, M = [Z.T @ q[np.ix_(keep, keep)] @ Z for q in (A, M)]
    ch = np.linalg.inv(np.linalg.cholesky((M + M.T) / 2)); return np.linalg.eigvalsh(ch @ (A + A.T) @ ch.T / 2)[0]


def g5(mut=False):
    rows = []
    for T in (0., .1, .3, .5, 1.2):
        a = brentq(lambda a: gap(a + 1e-3, 1., T) - gap(a - 1e-3, 1., T), .7, 1.1)
        rows.append((T / a, 1 / a ** 2, gap(a, 1., T) / a))
    page = ((0, 1, 3.71), (.10, 1.04, 3.63), (.31, 1.09, 3.42), (.53, 1.13, 3.14))
    ok = all(abs(x - y) < .008 for r, q in zip(rows, page) for x, y in zip(r, q))
    b = 1.25 if not mut else .9
    low = [edged(1., b, .5, l, e) for l in range(5) for e in (1, 0)]
    out = edged(1., 1.05, .5, 0, 1)
    return ok and min(low) > -2e-4 and out < -1e-3, (
        "edge pulls %s of the wall: steady from b = %s, gap %s. With the edge, tube, lines and edge shaken together, up "
        "to 4 lobes and up or down: lowest %.0e, none grows at b = 1.25; at b = 1.05 a round one does (%.0e)" % (
            ", ".join("%.2f" % r[0] for r in rows), ", ".join("%.2f" % r[1] for r in rows),
            ", ".join("%.2f" % r[2] for r in rows), min(low), out))


# ------------------------------------------------------------ G6, G7: amounts
def g6(mut=False):
    out = []
    for l, a in zip(ELL, A0):
        D = 3.71 * a; k = 1.0
        skin = 12 * math.sqrt(k * (1 + k)) * D / l / 3 * (1 if not mut else l / a)  # 2v sqrt(12(1 + k)), v from D
        least = (2 * k + 1) * D / l                                                 # edge against the strip, r = a
        need = 2 * 3 * C ** 4 / (8 * PI * GN * l * l) / l * D
        out.append((skin, least, need, 1 / math.sqrt(8 * PI * GN * need / 3 / C ** 2)))
    ok = all(o[0] < 1e-5 for o in out) and abs(out[0][1] / 1.4e-7 - 1) < .05
    return ok, ("a field at +v on our plane rests at +v in all the bulk above and -v below, so a skin spans the hole of "
                "the tube: %.0e / %.0e of half a push; the edge must pull over %.1e / %.1e. A charge per m^3 on both "
                "sheets would push them apart: %.0e / %.0e J/m^3, and our sky would run off in %.0e / %.0e s" % (
                    out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3]))


def g7(mut=False):
    """two planes with a whole push each"""
    out = []
    for l, a, tw in zip(ELL, A0, TW):
        sig = 3 * C ** 4 / (4 * PI * GN * l * l); E = 3 * PI * a * a * C ** 4 / (8 * GN * l); sky = C / 2.2e-18
        cut = lambda S: l * math.sqrt(math.expm1(S / l))                            # two horospheres S apart cut here
        half = lambda S: l * math.expm1(S / 2 / l) if not mut else S / 2            # light's way to half-way, x c
        S = brentq(lambda q: math.log(cut(q * l) / sky), 5, 400) * l
        out.append(dict(S=S / l, cut=cut(3.71 * a), same=half(S) / cut(S), blue=math.exp(S / 2 / l),
                        finger=4 * PI * sig * a * a * l / E, shut=[math.log(t * C / a) / 2 for t in tw],
                        wait=[t * C / l for t in tw], odd=sig / 2, tot=sig / 2 * 4 * PI / 3 * a ** 3 / E,
                        part=math.sqrt(l * 3.71 * a) / a, bi=2 / math.sqrt(1 + 1.4 ** 2)))
    p, q = out
    ok = abs(p["S"] - 163) < 1 and abs(q["S"] - 143) < 1 and all(abs(o["same"] - 1) < 1e-6 for o in out)
    ok = ok and abs(p["finger"] - 8 / PI) < 1e-9 and all(max(o["shut"]) < o["S"] / 2 for o in out)
    two = lambda k, s="%.1e": " / ".join(s % o[k] for o in out)
    return ok, ("they cut each other %s m from the near place at 3.71 a, and part in %s clocks; to miss each other over "
                "our sky they are %s l apart, light needs the sky's age to half-way (to 1e-6), and is %s times bluer "
                "there. A finger costs %.2f E; the README's own weight shuts it below %.0f to %.0f / %.0f to %.0f l; "
                "its wall lacks %.2f push/a. l/c is %.0e / %.0e times shorter than the least write. Odd matter %s J/m^3 "
                "a ray, some %s E in all" % (two("cut"), two("part", "%.0e"), two("S", "%.0f"), two("blue", "%.0e"),
                                           p["finger"], *p["shut"], *q["shut"], p["bi"], p["wait"][0], q["wait"][0],
                                           two("odd"), two("tot", "%.0e")))


# ------------------------------------------------------------ G8: two half planes drawn together at the neck
class Pair:
    """layers at rest h0 apart, a neck with lines F = 1, a ring of pull (q > 0) or push (q < 0) at r0; energies / 4 pi"""
    def __init__(s, h0, r0, wd, n=84, far=300.):
        s.h0, s.r0, s.wd, s.n, s.q = h0, r0, wd, n, 0.
        g = lambda x: (np.cosh(6 * x) - 1) / (math.cosh(6) - 1) * far
        x = np.linspace(0, 1, n + 1); s.gn, s.gm = g(x), g((x[1:] + x[:-1]) / 2)

    def ring(s, r):
        u = (r - s.r0) / s.wd; e = np.exp(-u * u / 2) / math.sqrt(2 * PI) / s.wd
        dr = np.diff(r); m = np.r_[dr[0], dr[:-1] + dr[1:], dr[-1]] / 2
        return m * e, -m * u / s.wd * e, m * (u * u - 1) / s.wd ** 2 * e

    def energy(s, p):
        """value and slope; p = (throat, heights at the other nodes); flat sheets without a neck count as nought"""
        a, z = p[0], np.r_[0, p[1:]]; r, rm = a + s.gn, a + s.gm; dr, dz = np.diff(r), np.diff(z)
        W, S = np.sqrt(rm ** 4 + 1), np.hypot(dr, dz); w, w1, _ = s.ring(r); end = p[-1] - s.h0 / 2
        e = 2 * ((W * S - rm ** 2 * dr).sum() - a ** 3 / 3) + r[-1] * end ** 2 + 2 * s.q * (w * z).sum()
        f = W * dz / S; g = np.zeros(s.n + 1); g[1:] += f; g[:-1] -= f; g = 2 * g + 2 * s.q * w
        g[0] = 2 * ((2 * rm ** 3 / W * S - 2 * rm * dr).sum() - a * a) + end ** 2 + 2 * s.q * (w1 * z).sum()
        g[-1] += 2 * r[-1] * end
        return e, g

    def bend(s, p):
        H = np.empty((len(p), len(p)))
        for i in range(len(p)):
            d = 1e-5 * max(.1, p[i]); u = p.copy(); u[i] += d; v = p.copy(); v[i] -= d
            H[i] = (s.energy(u)[1] - s.energy(v)[1]) / 2 / d
        return (H + H.T) / 2

    def still(s, p, steps=40):
        for _ in range(steps):
            g = s.energy(p)[1]; dp = -np.linalg.solve(s.bend(p), g)
            dp *= min(1., .3 / np.max(np.abs(dp) / p)); p = p + dp
            if np.max(np.abs(dp) / p) < 1e-10:
                return p, True
        return p, False

    def lobes(s, p, l):
        """second change for l lobes, the ring kept where it is: throat, heights and lines free"""
        n, L = s.n, l * (l + 1.); a, z = p[0], np.r_[0, p[1:]]; r, rm = a + s.gn, a + s.gm
        dr, dz = np.diff(r), np.diff(z)
        A = np.zeros((2 * n + 1, 2 * n + 1))
        for i in range(n):
            R = np.zeros((6, 2 * n + 1)); h = dr[i]; R[0, 0] = 1; R[1, i + 1] = .5; R[4, i + 1] = 1 / h
            if i:
                R[1, i] = .5; R[4, i] = -1 / h
            R[2, n + 1 + i] = .5; R[5, n + 1 + i] = -1 / h
            if i < n - 1:
                R[2, n + 2 + i] = .5; R[5, n + 2 + i] = 1 / h
            k = np.where(np.abs(R).sum(0) > 0)[0]; R = R[:, k]
            A[np.ix_(k, k)] += 2 * h * R.T @ parts(rm[i], 1., dz[i] / h, 1., L) @ R
        A[n, n] += r[-1] * (l + 1); A[0, 0] -= 2 * r[-1] ** 3 / math.sqrt(r[-1] ** 4 + 1); w, w1, w2 = s.ring(r)
        A[0, 0] += s.q * (w2 * z).sum(); A[0, 1:n + 1] += s.q * w1[1:]; A[1:n + 1, 0] += s.q * w1[1:]
        return np.linalg.eigvalsh((A + A.T) / 2)[0]


def g8(mut=False):
    b = Pair(8., 3., .8); a0 = 2.622 / 8; r = a0 + b.gn[1:]; q, dq = 0., .8
    p, ok = b.still(np.r_[a0, 4. * np.sqrt(1 - a0 / r)])
    while dq > .02:
        b.q = q + dq; t, good = b.still(p)
        if good and t[0] > p[0] and np.linalg.eigvalsh(b.bend(t))[0] > 0: p, q = t, b.q
        else: dq /= 2
    b.q = q; a = p[0]; z = np.r_[0, p[1:]]; low = [b.lobes(p, l) for l in (1, 2, 3)]
    # the other way: layers that rest close and are pushed apart at the neck
    c = Pair(.3, 3., .8); c.q = -6.5; r = .52 + c.gn[1:]
    t, good = c.still(np.r_[.52, .15 + 1.83 * np.sqrt(1 - (.52 / r) ** 2) * (1 + (r / 3) ** 4) ** -.25])
    side = c.lobes(t, 1)
    if mut:
        low = [side]
    cost = 4 * PI * (b.energy(p)[0] - 2 * q * (b.ring(a + b.gn)[0] * z).sum()) / a ** 3
    ok = ok and good and min(low) > -1e-5 and side < -5e-4 and 1 / a ** 2 < 1.4
    return ok, ("half planes at rest %.1f a apart, drawn together by a ring of pull %.1f a out: %.1f a apart there; "
                "neck steady down to b = %.2f, round and with 1 to 3 lobes (lowest %.0e). Pull %.0f half push x a^2; "
                "shape %.0f half push x a^3. The other way, resting close and pushed apart at the neck: the neck "
                "slides off to one side (%.0e)" % (8 / a, 3 / a, 2 * np.interp(3., a + b.gn, z) / a, 1 / a ** 2,
                                        min(low), 4 * PI * q / a ** 2, cost, side))


# ------------------------------------------------------------ G9, G10: the thick holder's ripples
def mats(a0, a1, a2, r0, r1, r2, ro, s, L):
    """the linear law for (S, F, b, b'), from R_mn and a three-form's law; the metric's changes, each times one lobe and
    e^(st): 2N on the clock, S between t and x, -2(N + F) along x, 2F on the sphere; the dust runs free; the laws for
    t-angle, tx, x-angle and xx give N, S', F', N'"""
    al, rr, q = a1 / a0, r1 / r0, 1 / r0 ** 6
    M = np.array([[s - ro / s, .5, 0, 0], [-3 * s * rr, 0, -3 * s, -ro / s], [-rr - 2 * al, 0, -2, -1],
                  [-L / r0 ** 2 + 2 * a2 / a0 - 8 * q + 3 * r2 / r0 + 6 * rr * rr + 9 * rr * al - ro / 3, 0,
                   3 * al + 6 * rr, 3 * rr]], complex)
    K = np.array([[rr / 2 + al / 2, -s, -6 * s / r0 ** 4, 0],
                  [L / 2 / r0 ** 2 + 4 * q - a2 / a0 - 3 * al * rr - ro / 3, 3 * al * s - 6 * s * rr, 0, 0],
                  [-s / 2 / a0 ** 2, -2 * rr - al, 0, -6 / r0 ** 4],
                  [3 * s * rr / a0 ** 2, 4 * ro / 3 - 2 * L / r0 ** 2 + a2 / a0 - 16 * q + 6 * r2 / r0 + 12 * rr * rr
                   + 9 * rr * al - 3 * s * s / a0 ** 2, -6 * L * q, 0]], complex)
    v = -np.linalg.solve(M, K)
    return np.array([v[1], v[2], [0, 0, 0, 1], [0, 4 / r0 ** 2, L / r0 ** 2 + s * s / a0 ** 2, rr - al]], complex)


def outside(r, ct):
    m = 2 * ct; f = 1 - m / r ** 2 + 1 / r ** 4; f1 = 2 * m / r ** 3 - 4 / r ** 5; f2 = -6 * m / r ** 4 + 20 / r ** 6
    k, w = 1 / math.sqrt(1 - ct * ct), np.sqrt(f)
    return k * w, k * f1 / 2, k * w * f2 / 2, r, w, f1 / 2, 0.


def dust(r, w, mut):
    return 1., 0., 0., r, w, 2 / r ** 5, (-6 if not mut else 6) / r ** 6


def ripple(th, l, sg, mut=False, tol=1e-10, bent=0.):
    """nought where a ripple grows as e^(sg t): from far out along a turned path, where leaving waves die away"""
    ct, st, L, rb = math.cos(th), math.sin(th), l * (l + 2.), math.cos(th) ** -.5
    d = np.exp(-.92j * np.angle(sg)); R = 45 / abs(sg) / st + 20
    fo = lambda x, y: (mats(*outside(rb + x * d, ct), sg, L) @ y.reshape(4, 2) * d
                       / np.sqrt(1 - 2 * ct / (rb + x * d) ** 2 + 1 / (rb + x * d) ** 4)).ravel()
    e, v = np.linalg.eig(np.array([fo(R, np.eye(4)[:, [i, i]].ravel()).reshape(4, 2)[:, 0] for i in range(4)]).T)
    y = solve_ivp(fo, (R, 0), v[:, np.argsort(e.real)[:2]].ravel(), rtol=tol, atol=1e-30, method="DOP853").y[:, -1]
    y = np.linalg.qr(y.reshape(4, 2))[0]; xb = quad(lambda p: .5 * math.cos(p) ** -1.5, 0, th)[0]

    def fi(q, z):
        dx = xb * (1 - 1j * bent * PI * math.cos(PI * q)); r, w = z[0], z[1]
        return np.r_[w * dx, 2 / r ** 5 * dx, (mats(*dust(r, w, mut), sg, L) @ z[2:].reshape(4, 2) * dx).ravel()]
    y = solve_ivp(fi, (1, 0), np.r_[rb + 0j, math.sqrt(1 - rb ** -4), y.ravel()], rtol=tol, atol=1e-14,
                  method="DOP853").y[2:, -1].reshape(4, 2)
    return y[0, 0] * y[3, 1] - y[0, 1] * y[3, 0]


def root(th, l, z, **kw):
    f, y, g = ripple(th, l, z, **kw), z + 1e-4, None
    for _ in range(14):
        g = ripple(th, l, y, **kw); d = -g * (y - z) / (g - f); d *= min(1, .05 / abs(d)); z, f, y = y, g, y + d
        if abs(d) < 1e-13 + 1e-9 * (kw.get("tol", 1e-10) > 1e-11): break
    return y


def pure(mut=False):
    """a mere change of coordinates must solve the law (one lobe), outside and in the dust"""
    s, worst, h = .3 + 1.1j, 0., 1e-5
    for bg, r in ((lambda r: outside(r, math.cos(.9)), 1.7), (lambda r: dust(r, math.sqrt(1 - r ** -4), mut), 1.2)):
        def vec(r, T, U):
            q = bg(r); w = q[4]
            return np.array([-s * (2 * r * w * T + 2 * r * r * U - 2 * r * r * T * q[1] / q[0]), -T - r * w * U, T, U])
        q = bg(r); w = q[4]; T, U = .7, .3; V = s * s * T / q[0] ** 2 - q[1] / q[0] * U - 3 * w / r * U - T / r ** 2
        d = (vec(r + h * w, T + h * U, U + h * V) - vec(r - h * w, T - h * U, U - h * V)) / 2 / h
        worst = max(worst, abs(d - mats(*q, s, 3.) @ vec(r, T, U)).max())
    return worst


def g9(mut=False):
    deg = math.radians
    got = [root(deg(d), l, z, mut=mut) for d, l, z in (
        (80, 3, .25 + 1.8j), (89, 3, .25 + 1.8j), (80, 2, .03 + 1.17j), (89, 2, .03 + 1.17j),
        (30, 2, .1 + 1.1j), (25, 2, .06 + 1.15j), (40, 2, .054 + .97j))]
    got.append(root(deg(30), 2, .016 + 1.605j, mut=mut, bent=.25))
    want = (.2536, .2536, .0307, .0307, .1040, .0631, .0544, .0158)
    ok = pure(mut) < 1e-8 and all(abs(g.real - w) < 2e-4 for g, w in zip(got, want))
    return ok, ("own law, tested by a mere change of coordinates (%.0e). 3 lobes at 80, 89 deg: %.4f %+.4fi, %.4f. 2 "
                "lobes: %.4f, %.4f. A faster two-lobed one that the page's table leaves out, at 40, 30, 25 deg: %.4f, "
                "%.4f, %.4f (page 0.017, 0.016, 0.009; mine for that one at 30: %.4f)" % (
                    pure(mut), got[0].real, got[0].imag, got[1].real, got[2].real, got[3].real, got[6].real,
                    got[4].real, got[5].real, got[7].real))


def g10(mut=False):
    deg = math.radians; pw = lambda t, a, b: math.log(t[a] / t[b]) / math.log(math.sin(deg(a)) / math.sin(deg(b)))
    two = {3: 0., 2: 0.}
    for d, w in ((3, 1.993597), (2, 1.99712)):
        two[d] = root(deg(d), 2, FINE[2][d] + 1j * w, bent=.25, tol=1e-12, mut=mut).real
    ok = all(abs(two[d] / FINE[2][d] - 1) < .03 for d in two)
    p2 = [pw(FINE[2], a, b) for a, b in ((10, 3), (3, 2), (2, 1), (1, .5), (.5, .25))]
    p1 = [pw(FINE[1], a, b) for a, b in ((10, 8), (4, 3), (3, 2), (2, 1), (1, .5))]
    c2, c1 = FINE[2][.25] / deg(.25) ** 8, FINE[1][.5] / deg(.5) ** 9
    lim = [(1 / (2.0 * w)) ** (1 / 9) for w in (4e25, 9e28)]
    ok = ok and abs(p2[-1] - 8) < .05 and p1[-1] > 8.7 and abs(c2 - 2) < .05
    return ok, ("two lobes: the power falls %s; law %.2f th^8, not 33 th^9. One lobe: it climbs %s; near %.0f th^9 or "
                "less than th^7 says. At a write's width two lobes decide: gates open by %.1e or %.1e; dust %.1e, %.1e "
                "E; matched to %.1e, %.1e E. Double runs at 3 and 2 deg: %.3e, %.3e" % (
                    ", ".join("%.2f" % x for x in p2), c2, ", ".join("%.2f" % x for x in p1), c1, *lim,
                    *[-4 * x for x in lim], *[x * x for x in lim], two[3], two[2]))


# ------------------------------------------------------------ G11 to G13
def g11(mut=False):
    """the still holder; a layer moved; the lean of a two-way passage"""
    import sympy as sp
    x, r, a = sp.symbols("x r a", positive=True); f = sp.Function("f")(x); c = a ** 4
    G = [3 * (1 - f.diff(x) ** 2) / f ** 2 - 3 * f.diff(x, 2) / f, -3 * (1 - f.diff(x) ** 2) / f ** 2,
         -(1 - f.diff(x) ** 2) / f ** 2 + 2 * f.diff(x, 2) / f]
    on = lambda e: sp.simplify(e.subs(f.diff(x, 2), 2 * c / f ** 5).subs(f.diff(x), sp.sqrt(1 - c / f ** 4)).subs(f, r))
    lines = 3 * c / r ** 6
    left = [on(G[0]) - lines + (6 if not mut else 5) * c / r ** 6, on(G[1]) + lines, on(G[2]) - lines]
    m, y = sp.symbols("m y", positive=True); pull = -m / y ** 3 + 2 * c / y ** 5
    back = sp.simplify(sp.diff(pull, y).subs(y, r).subs(m, 2 * c / r ** 2) + 4 * a ** 4 / r ** 6)
    th, e = sp.symbols("th e", positive=True)                                    # both send j: d(lean)/dj = 1/s2 - 1/s1
    lean = sp.diff(1 / sp.sin(th - e / 2) - 1 / sp.sin(th + e / 2), e).subs(e, 0) - sp.cos(th) / sp.sin(th) ** 2
    ok = all(sp.simplify(q) == 0 for q in left) and back == 0 and sp.simplify(lean) == 0
    return ok, ("dust -6a^4/r^6 with lines c = a^4 stands still (left over: %s); a moved layer is drawn back at "
                "2a^2/r^3; th1 + th2 is kept, and a lean grows by e per sin^2 th/cos th x a^2 E each way" % left)


def g12(mut=False):
    """O118: my own filling of the shells (n + l, then n) and the channel equation; the store is only read"""
    fill = {}
    for N in range(121):
        left, own = N, collections.Counter()
        for n, l in sorted(((n, l) for n in range(1, 12) for l in range(n)), key=lambda q: (sum(q), q[0])):
            if left <= 0: break
            own[l] += 1; left -= 4 * l + 2
        fill[N] = own

    def shift(Z, c, l):
        N = Z - c + 1; p = fill[N - 1][l]; g = N ** .4942 * math.log(c + 1) / c
        if p: return .3772 * p ** (.8297 - .09 * math.log(N)) * g
        z0 = {1: 5, 2: 21, 3: 57}.get(l, 1e9)
        return .5415 * min(1, max(0, .5 + (Z - z0) / 8)) * (N - 1) / N * g * (1 if not mut else 1.1)
    t = collections.Counter(); off = 0.
    for q in csv.DictReader(open(store(), encoding="utf-8")):
        if q["grade"] == "computed":
            Z, c, l = int(q["Z"]), int(q["charge"]), int(q["l"]); v = shift(Z, c, l)
            if Z < 119: t["old"] += 1; off = max(off, abs(v - float(q["delta"])))
            else: t["shift" if v else ("nought, g on" if l > 3 else "nought, one electron")] += 1
    ok = off < 5.1e-6 and t["old"] == 100041 and t["shift"] == 1744 and t["nought, g on"] == 1752
    return ok, "O118: %s, worst %.0e; 119: %s" % (dict(t), off, [round(shift(119, 1, l), 2) for l in range(4)])


def g13(mut=False):
    """O115: dm/dv = (1/6)<C'_ij C'_ij> in five dimensions; with stretches p, q, -(p + q) that is 4/3 (p^2 + pq + q^2)"""
    k = 8 / (3 * PI) * 2 * PI ** 2 / (32 * PI) * 8                          # m = 8GM/3pi, 2 pi^2 r^3, 1/32 pi G, 4 x 2
    lam = (64 * PI ** 2 / 3) ** (1 / 3) / math.sqrt(801.7); x, wx = np.polynomial.legendre.leggauss(20)
    v, wv = np.polynomial.legendre.leggauss(400); v, wv = 2 + 1.5 * v, 1.5 * wv; al, o = PI * (v - .5) / 3, PI / 3
    e0, e1 = np.sin(al) ** 4, 4 * np.sin(al) ** 3 * np.cos(al) * o
    h = np.sqrt(2 / (1 + x * x)); s = 1 if not mut else -1
    f = np.outer(lam * e1 * np.sin(v / lam) + e0 * np.cos(v / lam), h)
    g = np.outer(lam * e1 * np.cos(v / lam) - e0 * np.sin(v / lam), h)
    p, q = ((1 + x) * g - (1 - x) / 2 * f) / 3, ((1 - x) * f - (1 + x) / 2 * g) / 3
    m = 1 + k * wv @ (p * p + s * p * q + q * q) @ wx / 2
    return abs(k - 4 / 3) < 1e-12 and abs(m - 1.20246) < 1e-5, "O115: constant %.4f (own), the weight %.5f" % (k, m)


CHECKS = [("G%d" % (i + 1), f) for i, f in enumerate((g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13))]


def main(argv):
    t0, bad = time.time(), 0
    if "--mutants" not in argv:
        for n, f in CHECKS:
            ok, note = f(); bad += not ok; print("%-4s%s %s" % (n, "ok " if ok else "BAD", note), flush=True)
        print("checks: %d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    if "--mutants" in argv:
        for n, f in CHECKS:
            try: caught = not f(True)[0]
            except (np.linalg.LinAlgError, ValueError, FloatingPointError) as e: caught = False; print("crash", n, e)
            bad += not caught; print("mutant %-4s%s" % (n, "caught" if caught else "MISSED"), flush=True)
        print("mutants: %d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
