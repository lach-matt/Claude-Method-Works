#!/usr/bin/env python3
"""check_center_784.py -- second reading of CENTER-784.md and of OPEN-HOLDER-784.md's worked parts (item 784).
The page: CHECK-CENTER-784.md.  Own derivations and code; nothing of the read pages or of the record is imported.

Units: the throat's radius a = 1, half a push s = 1, c = 1; a clock = a/c.  b: the lines' field in the throat; a round
sheet at radius r pulls with 4 pi T, T = sqrt(r^4 + b^2) (676's law).  Holds in s a, pulls in s a^2.  Pairs: small,
large l.  Shakes: u, the sheet's shift square to itself; x, the lines' stream (a patch loses l(l+1) x of its lines).
The second change of area x sqrt(1 + field^2) was worked out afresh by computer algebra (determinant of metric + field
for a sheet shifted by u); it is typed in at Neck.H.  Grid: parabolas, three points a cell.
  exact:    K1, K6's reason, K11's count of lines, K14.
  computed: K2 to K8, K10, K13, K15 (thin sheets, flat bulk, weights at first order).
  estimate: K6's stiffness, K9, K10's lines, K11's amounts, K12.
  read:     radii, l, 1.4e9 or 5.4e7 lines at b = 1, zones of 4,900 and 38 a, 2.7e20 T, and SN, what holds a line
            against snapping (the record's own numbers, as in check_width_781.py).
  assumed:  the same as the pages: what is pressed flat parts off whole; weights are kept at their distance by something
            else, unless the ball is stiff; 676's law counts all kinds of light as one.
Run: python3 check_center_784.py [--selftest | --mutants]        (each under a minute; numpy, scipy)
"""

import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq

np.seterr(all="ignore")
PI, AL = math.pi, 1 / 137.036
A0, NL = (8.5e-18, 2.1e-16), (1.4e9, 5.4e7)
LA = [0.667e-9 / A0[0], 10.607e-6 / A0[1]]  # l/a; E = pi^2 LA s a^3
SB = np.log([1, 1.1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5, 7, 10])
SN = np.log([135.18, 118.4, 99.04, 76.63, 61.52, 51, 37.32, 29.06, 19.73, 14.74, 9.59, 6.2])
G3, W3 = np.array([-math.sqrt(0.6), 0, math.sqrt(0.6)]), np.array([5, 8, 5]) / 9
SH = np.array([[g * (g - 1) / 2, 1 - g * g, g * (g + 1) / 2] for g in G3])
DS = np.array([[g - 0.5, -2 * g, g + 0.5] for g in G3])
I3 = np.linalg.inv(np.vander(G3, 3, increasing=True))
CX, CW = np.polynomial.legendre.leggauss(40)
LEG = [np.polynomial.legendre.Legendre.basis(l) for l in range(41)]
WIDE, FAR = (3.16, 0.84), (4.2, 1.1)


def bell(q):
    return lambda r: np.exp(-(((r - q[0]) / q[1]) ** 2) / 2)


def shell(p, q):
    return lambda r: np.where((r > p) & (r < q), np.sin(PI * (r - p) / (q - p)) ** 2, 0.0)


class Neck:
    """a still neck; g: where the pull sits; answer: weights on both sheets that draw each other by 1/distance^2"""

    def __init__(s, b, g, D0=None, answer=False, ne=60, R=300.0):
        s.b, s.R, s.ne, s.N, s.answer = b, R, ne, 2 * ne + 1, answer
        X = math.sqrt(R - 1)
        s.e = e = X * np.sinh(3.4 * np.linspace(0, 1, ne + 1)) / math.sinh(3.4)
        s.hx = hx = np.diff(e) / 2
        s.x = (((e[1:] + e[:-1]) / 2)[:, None] + hx[:, None] * G3).ravel()
        s.r = 1 + s.x**2
        s.wx = (hx[:, None] * W3).ravel()
        s.dr = 2 * s.x * s.wx
        s.T = np.sqrt(s.r**4 + b * b)
        s.g, s.gr = g(s.r), (g(s.r + 1e-5) - g(s.r - 1e-5)) / 2e-5
        s.w = s.g * s.dr
        s.P = 0.0
        s.f = s.fz = s.fr = 0 * s.r
        s.z = 1.5 * np.log(s.r) + 0.1
        if D0 is None:
            s.shape()
            return
        for _ in range(300 if answer else 1):
            q = s.g
            if answer:
                s.D = s.z[:, None] + s.z[None]
                q = -s.g * (s.kern(0, 1) @ s.w)
            hi = 1.0
            while s.gap(hi * q) < D0:
                hi *= 1.5
            lo = 0.0
            for _ in range(42):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if s.gap(m * q) < D0 else (lo, m)
            s.P, s.f, old = lo, lo * q, s.z
            s.shape()
            if not answer or abs(s.z - old).max() < 1e-7:
                break
            s.z = (s.z + old) / 2
        s.fr = s.P * s.gr
        if answer:
            s.fz = -s.P * s.g * (s.kern(0, 2) @ s.w)
            r, t = s.r[:, None], s.r[None]
            A = r * r + t * t + s.D**2
            k = sum(w / 2 * 8 * s.D * (r - t * c) / (A - 2 * r * t * c) ** 3 for c, w in zip(CX, CW))
            s.fr = -s.P * (s.gr * (s.kern(0, 1) @ s.w) + s.g * (k @ s.w))
        s.F = 4 * PI * (s.f * s.dr).sum()
        s.M2 = 8 * PI * s.P * s.w.sum() ** 2

    def kern(s, l, d):
        """part of l lobes of 1/distance^2 (d = 0) and its slopes in the gap"""
        A = s.r[:, None] ** 2 + s.r[None] ** 2 + s.D**2
        B = 2 * s.r[:, None] * s.r[None]
        o = 0
        for c, w in zip(CX, CW):
            q = 1 / (A - B * c)
            v = q if d == 0 else -2 * s.D * q * q if d == 1 else 8 * s.D**2 * q**3 - 2 * q * q
            o = o + w / 2 * LEG[l](c) * v
        return o

    def run(s, y):
        c, h = y.reshape(-1, 3) @ I3.T, s.hx[:, None]
        p = lambda t: h * (c[:, [0]] * (t + 1) + c[:, [1]] * (t * t - 1) / 2 + c[:, [2]] * (t**3 + 1) / 3)
        a = p(np.array([1.0]))[:, 0]
        return (np.r_[0, np.cumsum(a)[:-1]][:, None] + p(G3)).ravel(), a.sum()

    def rise(s, f):
        c, t = s.run(f * 2 * s.x)
        c0 = math.sqrt(1 + s.b**2)
        c, t = c + c0, t + c0
        d = s.T**2 - c * c
        if (d <= 0).any():
            return c, d, None, 1e9
        z, zz = s.run(c / np.sqrt(d) * 2 * s.x)
        return c, d, z, 2 * (zz + t / s.R)

    def gap(s, f):
        return s.rise(f)[3]

    def shape(s):
        c, d, s.z, s.D0 = s.rise(s.f)
        s.S, s.cs = c / s.T, np.sqrt(d) / s.T
        s.ds = s.dr / s.cs
        s.k1 = (s.f - s.S * 2 * s.r**3 / s.T) / s.T
        n = len(s.r)
        I = np.arange(n)
        e, g = I // 3, I % 3
        s.V, s.d = np.zeros((2, n, s.N))
        for j in range(3):
            s.V[I, 2 * e + j] = SH[g, j]
            s.d[I, 2 * e + j] = DS[g, j] / s.hx[e] * s.wx / s.ds
        s.R1 = 1 + np.interp(np.arange(s.N) / 2, np.arange(s.ne + 1), s.e) ** 2

    def H(s, l, odd=False):
        """energy = q H q/2, q = (u, x), for each unit of the shape's square, a sheet"""
        L, b, r, T, S, k1, N, V, d = l * (l + 1.0), s.b, s.r, s.T, s.S, s.k1, s.N, s.V, s.d
        uu = 4 * r**3 * k1 * S / T + 2 * r * r * S * S * (r**4 + 3 * b * b) / T**3 + L * r * r / T
        uu = uu - (k1 * s.f + S * s.fr - s.cs * s.fz)
        ux = L * b * (2 * r**3 * S / T**3 - k1 / T)
        q = lambda X, Y, k: X.T @ ((k * s.ds)[:, None] * Y)
        A = np.zeros((2 * N, 2 * N))
        A[:N, :N] = q(V, V, uu) + q(d, d, T)
        A[N - 1, N - 1] += s.R * (l + 1)
        if l:
            A[:N, N:] = q(V, V, ux)
            A[N:, :N] = A[:N, N:].T
            A[N:, N:] = q(V, V, L * L * r**4 / T**3) + q(d, d, L * r * r / T)
        if s.answer:
            G = (s.g * s.ds)[:, None] * V
            A[:N, :N] -= (-1 if odd else 1) * s.P * G.T @ s.kern(l, 2) @ G
        return A

    def at(s, r):
        return int(np.argmin(abs(s.R1 - r)))

    def span(s, q, k=1.2):
        return [i for i in range(s.N) if abs(s.R1[i] - q[0]) < k * q[1]]

    def keep(s, l, tied=(), odd=False):
        t, z = set(tied), (0,) if odd else ()
        return [i for i in range(s.N) if i not in z] + [
            s.N + i for i in range(s.N - 1) if l and i not in t and i not in z
        ]

    def side(s, tied=(), A=None):
        """hold against moving the neck off the middle, both sheets"""
        A = s.H(1) if A is None else A
        k = s.keep(1, tied)
        v = np.zeros(len(k))
        v[0] = 1
        return 8 * PI / 3 / float(np.linalg.solve(A[np.ix_(k, k)], v)[0])

    def low(s, l, tied=(), A=None, odd=False):
        A = s.H(l, odd) if A is None else A
        N = s.N
        M = np.zeros_like(A)
        V = s.V
        M[:N, :N] = V.T @ ((s.T * s.ds)[:, None] * V)
        M[N:, N:] = V.T @ ((max(l * (l + 1), 1) * s.ds * s.r**2 / s.T)[:, None] * V)
        k = np.ix_(*[s.keep(l, tied, odd)] * 2)
        return float(eigh(A[k], M[k], eigvals_only=True, subset_by_index=[0, 0])[0])


def least(f, lo, hi, n=15):
    for _ in range(n):
        m = math.sqrt(lo * hi)
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    return hi


def loose(s, l, share=1.0):
    """each weight goes along with its own line; with the draw of weights on one sheet"""
    N, L, r, t = s.N, l * (l + 1.0), s.r[:, None], s.r[None]
    G, M, U = np.zeros((3, len(s.r), 2 * N))
    G[:, :N] = (s.g * s.ds)[:, None] * s.V
    U[:, :N] = s.V
    M[:, N:] = (-L / s.b * s.w)[:, None] * s.V
    A = r * r + t * t + (s.z[:, None] - s.z[None]) ** 2 + np.diag((s.ds * math.exp(-1.5)) ** 2)
    y, w = CX, CW
    own = 0
    for a, q in zip((y + 1) / 2, w / 2):
        own = own + q * 4 * a**3 * LEG[l](1 - 2 * a**4) / (A - 2 * r * t * (1 - 2 * a**4))
    B = -s.P * M.T @ (s.kern(l, 0) + own) @ M
    f = s.f / np.maximum(s.g, 1e-300) / s.cs
    X = -M.T @ (f[:, None] * U) + s.P * M.T @ s.kern(l, 1) @ G
    return s.H(l) + share * (B + X + X.T)


def solid(s, mu, q, H=None, lam=None):
    """a solid ball on each sheet from q[0] to q[1], stiffness mu; its middle kept in place, free to tip"""
    n, N, V, d = len(s.r), s.N, s.V, s.d
    Z = np.zeros((n, N))
    lam = mu if lam is None else lam
    on = np.repeat((s.r[1::3] > q[0]) & (s.r[1::3] < q[1]), 3) * 1.0
    w = s.r**2 * s.ds * on
    A = np.zeros((4 * N + 1,) * 2)
    A[: 2 * N, : 2 * N] = s.H(1) if H is None else H
    K = lambda k, X: k[:, None] * X
    row = lambda u=Z, e=Z, z=Z: np.hstack([u, Z, e, z])
    r = s.r
    a, t = row(K(s.k1, V), d), row(K(s.S / r, V), K(s.cs / r, V), -K(1 / r, V))
    Q = lambda X, k: k * X.T @ (w[:, None] * X)
    sl = row(Z, K(1 / r, V), d - K(s.cs / r, V))
    A[: 4 * N, : 4 * N] += Q(a, 2 * mu) + Q(t, 4 * mu) + Q(sl, 2 * mu) + Q(a + 2 * t, lam)
    v = (row(K(s.S, V), K(s.cs, V), 2 * V) * w[:, None]).sum(0) / w.sum()
    A[4 * N, : 4 * N] = A[: 4 * N, 4 * N] = 1e3 * v
    nd = sorted({2 * i + j for i in range(s.ne) if on[3 * i] for j in range(3)})
    k = s.keep(1) + [2 * N + i for i in nd] + [3 * N + i for i in nd] + [4 * N]
    e = np.zeros(len(k))
    e[0] = 1
    return 8 * PI / 3 / float(np.linalg.solve(A[np.ix_(k, k)], e)[0])


# ------------------------------------------------------------------------------------------------ centring
def k1(mut=False):
    """force on the ball's wall by the lines' own stress, a pole d off the middle, lines through each patch kept"""
    x, w = np.polynomial.legendre.leggauss(200)
    out = []
    sn = np.sqrt(1 - x * x)
    for d in (0.05, 0.3, 0.6):  # along the wall: sum d^l (2l+1)/l sin P_l'; square to it: 1
        Bt = sum(d**l * (1 if mut else (2 * l + 1) / l) * sn * LEG[l].deriv()(x) for l in range(1, 41))
        F = -2 * PI * (w * (Bt * sn + x * Bt**2 / 2)).sum()
        out.append(-F / (4 * PI * sum((l + 1) * d ** (2 * l - 1) for l in range(1, 200))))
    # 676's law: energy <= lines x way, so the rise to the wall is at most 4 pi b (4/3 - 1) R
    mean = [float((w / 2 * np.sqrt(1 + d * d - 2 * d * x)).sum()) for d in (0, 1)]
    good = all(abs(q - 1) < 2e-3 for q in out) and abs(mean[1] - 4 / 3) < 1e-3
    say = (
        "force on the wall over 4 pi b^2 sum (l+1) d^(2l-1)/R^(2l+1): %s; so 8 pi b^2/R^3 a plane. By 676's law the"
        " climb ends: at most 4 pi b R x %.2f to the wall" % (", ".join("%.4f" % q for q in out), mean[1] - mean[0])
    )
    return good, say


def k2(mut=False):
    s = Neck(1.25, bell(WIDE), ne=110)
    t = []
    for R in (1.5, 2, 3, 4, 6, 8):
        i = s.at(R)
        t.append((s.side((i,) if not mut else ()) * (s.R1[i] / R) ** 3, 16 * PI * 1.5625 / R**3))
    ok = abs(s.D0 - 2.62206 * math.sqrt(2.5625)) < 1e-3 and s.side() < 1e-4 and abs(t[-1][0] / t[-1][1] - 1) < 0.03
    good = ok and 0.55 < t[1][0] / t[1][1] < 0.65
    say = "no pull: moving it costs %.0e. Lines frozen at R = 1.5, 2, 3, 4, 6, 8: %s; of 16 pi b^2/R^3 that is %s" % (
        s.side(),
        ", ".join("%.2g" % a for a, _ in t),
        ", ".join("%.2f" % (a / c) for a, c in t),
    )
    return good, say


def k3(mut=False):
    out = []
    for q in ((1.2, 2.2), (1.5, 4), (2, 4.3), (3, 5), (4, 8)):
        s = Neck(1.25, shell(*q), 8.4, ne=110)
        m = ((q[0] + q[1]) / 2, (q[1] - q[0]) / 2)
        out.append((s.side(), s.side((s.at(m[0]),) if not mut else ()), s.side(s.span(m, 1.0))))
    ok = abs(out[0][0] + 15) < 0.6 and out[0][1] < 0 < out[0][2] and all(o[0] < 0 < o[1] < o[2] for o in out[1:])
    good = ok
    say = "gap 8.4, pulls that keep their strength: no tie, thin tie, tied all through: " + "; ".join(
        "%.2g, %.2g, %.2g" % o for o in out
    )
    return good, say


def edge(b, q, ne=40):
    lo, hi = 2.622 * math.sqrt(1 + b * b) + 0.1, 9.0
    for _ in range(8):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if Neck(b, bell(q), m, True, ne=ne).low(0) > 0 else (lo, m)
    return lo


def shear(s, tied):
    """hold of the two balls against being moved opposite ways, neck and sheets free to follow (for each a of each)"""
    N = s.N
    S = np.interp(s.R1, s.r, Neck(s.b, bell(WIDE), ne=s.ne).S)
    S[0] = 1
    cross, one = np.zeros(2 * N), 0.0
    for c, q in zip(CX, CW):
        r, t = s.r[:, None], s.r[None]
        Q = r * r + t * t - 2 * r * t * c
        K = 1 / (Q + s.D**2)
        one += q / 6 * float(s.w @ (8 * Q * K**3 - 6 * K**2) @ s.w)
        cross[:N] -= s.V.T @ (s.g * s.ds * (((r - t * c) / 3 * 8 * s.D * K**3) @ s.w * q / 2))
    H, g = 8 * PI / 3 * s.H(1, True), -16 * PI * s.P * cross
    k = s.keep(1, tied, True)
    v = np.zeros(2 * N)
    v[0], v[N] = -1, s.b
    x = v.copy()
    x[k] = np.linalg.solve(H[np.ix_(k, k)], -(H @ v + g)[k])
    return x @ H @ x + 2 * g @ x - 16 * PI * s.P * one


def k4(mut=False):
    e = [edge(1.25, q) for q in (WIDE, FAR)]
    rows, ok = [], abs(e[0] - 5.33) < 0.03 and abs(e[1] - 5.95) < 0.04
    for q, D in ((WIDE, 5.3), (FAR, 5.6)):
        s = Neck(1.25, bell(q), D, True)
        A = s.H(1)
        t = s.span(q) if not mut else ()
        h = s.side(A=A), s.side((s.at(q[0]),), A), s.side(t, A)
        m = [math.sqrt(s.M2 / L) / PI for L in LA]
        grow = min(s.low(l, t, odd=o) for l in range(1, 6) for o in (False, True))
        y = shear(s, t)
        ok = ok and h[0] < 0 < h[1] and grow > 0 and y > 5
        rows.append(
            "ring %.1f, gap %.1f: pull %.0f, %.1e; %.1e E, hold %.2f, %.2f, %.1f; 1 to 5 lobes, both planes alike or"
            " opposite: none grows; balls moved opposite ways: held with %.0f" % (q[0], D, s.F, *m, *h, y)
        )
    good = ok
    say = "stands in the round up to %.2f, %.2f. " % tuple(e) + "; ".join(rows)
    return good, say


def k5(mut=False):
    out = []
    for q, D in ((WIDE, 5.3), (FAR, 5.6)):
        s = Neck(1.25, bell(q), D, True, ne=50)
        hi, lo = 1.0, 1e-3
        for _ in range(9):
            m = math.sqrt(lo * hi)
            lo, hi = (m, hi) if s.low(2, (), loose(s, 2, m)) > 0 else (lo, m)
        out.append(([s.low(l, (), loose(s, l) if not mut else s.H(l)) for l in range(1, 6)], 1 / lo))
    good = all(max(o[0][1:]) < 0 and o[1] > 7 for o in out)
    say = (
        "loose weights, each tied to its own line: clump with 1 to 5 lobes (rate^2 of the grid's worst %.0f, %.0f);"
        " with two lobes their draw is %.0f, %.0f times too strong"
        % (min(out[0][0]), min(out[1][0]), out[0][1], out[1][1])
    )
    return good, say


def k6(mut=False):
    rows, ok = [], True
    for q, D in ((WIDE, 5.3), (FAR, 5.6)):
        s = Neck(1.25, bell(q), D, True)
        H = s.H(1)
        v = []
        for k in (1.2, 2.0):
            box = (max(1.02, q[0] - k * q[1]), q[0] + k * q[1])
            v += [least(lambda m: solid(s, m, box, H), 0.05, 500, 12), solid(s, 1e4 if not mut else 1e-4, box, H)]
        ok = ok and 12 < v[0] < 40 and 0.6 < v[2] < 4 and min(v[1], v[3]) > 0.5
        rows.append(v)
    dead = [
        least(lambda m: solid(s, m, p), 1e-2, 1e2, 11)
        for p, s in (((1.5, 4), Neck(1.25, shell(1.5, 4), 5.3)), ((3, 5), Neck(1.25, shell(3, 5), 8.4)))
    ]
    fluid = solid(Neck(1.25, shell(2, 4.3), 8.4), 1e-6, (2, 4.3), lam=1e5)
    good = ok and dead[0] < 0.3 and 3 < dead[1] < 6 and fluid < 0
    say = (
        "least stiffness, weights at 3.2 and 4.2: %.0f, %.0f s, reaching in %.1f, %.1f; hardly giving, free to tip:"
        " hold %.1f, %.1f (%.1f, %.1f); pulls that keep their strength %.2f to %.1f s; a fluid %.2f"
        % (rows[0][0], rows[1][0], rows[0][2], rows[1][2], rows[0][1], rows[1][1], rows[0][3], rows[1][3], *dead, fluid)
    )
    return good, say


class Stiff:
    """two balls that keep their own shape and may come nearer to each other or part; the neck follows"""

    def __init__(s, b, D, q):
        s.b, s.D, (s.r1, s.r2) = b, D, q
        n = s.n = Neck(b, shell(*q), D, True, ne=80)
        t, w = CX, CW
        s.r = (q[1] + q[0]) / 2 + (q[1] - q[0]) / 2 * t
        m = shell(*q)(s.r) * w
        s.m = m / m.sum()
        s.Z = np.interp(s.r, n.r, n.z)
        s.z1, s.z2 = np.interp(q, n.r, n.z)
        s.u = (np.arange(1500) + 0.5) / 1500
        s.one = s.need(1.0)

    def need(s, a):
        """weights' strength that balances a throat a, lines and rest gap kept"""
        c2, B = a**4 + s.b**2, s.b**2
        U = math.sqrt(s.r1 - a)
        y = s.u * U
        r = a + y * y
        dz = float((math.sqrt(c2) / np.sqrt(r**4 + B - c2) * 2 * y).sum() * U / 1500) - s.z1
        D = s.Z[:, None] + s.Z[None] + 2 * dz
        A, C = s.r[:, None] ** 2 + s.r[None] ** 2 + D * D, 2 * s.r[:, None] * s.r[None]
        draw = s.m @ (D / (A * A - C * C)) @ s.m
        r = s.r2 / s.u
        out = lambda c: float((c / np.sqrt(r**4 + B - c * c) * r * r).sum() / 1500 / s.r2)
        c = brentq(lambda c: out(c) + s.z2 + dz - s.D / 2, 0, math.sqrt(s.r2**4 + B) * (1 - 1e-9))
        return 4 * PI * (c - math.sqrt(c2)) / draw

    def stray(s, snap=1.4):
        v = [0.0]
        for a in np.arange(1.02, s.r1 - 0.02, 0.02):
            try:
                v.append(math.sqrt(s.need(a) / s.one) - 1)
            except ValueError:
                break
        return max(v), 1 - math.sqrt(s.need(math.sqrt(s.b / snap)) / s.one)


def round_shake(s, mu, q):
    """lowest number of the round shake with a solid of stiffness mu from q[0] to q[1] on both sheets"""
    n, N, V, d, r = len(s.r), s.N, s.V, s.d, s.r
    on = np.repeat((r[1::3] > q[0]) & (r[1::3] < q[1]), 3) * 1.0
    w = r**2 * s.ds * on
    A, M = np.zeros((2, 2 * N, 2 * N))
    A[:N, :N] = s.H(0)[:N, :N]
    way = np.hstack([s.k1[:, None] * V, d])
    rnd = np.hstack([(s.S / r)[:, None] * V, (s.cs / r)[:, None] * V])
    for X, k in ((way, 2 * mu), (rnd, 4 * mu), (way + 2 * rnd, mu)):
        A += k * X.T @ (w[:, None] * X)
    M[:N, :N] = M[N:, N:] = V.T @ ((s.T * s.ds)[:, None] * V)
    k = list(range(N)) + sorted({N + 2 * i + j for i in range(s.ne) if on[3 * i] for j in range(3)})
    return float(eigh(A[np.ix_(k, k)], M[np.ix_(k, k)], eigvals_only=True, subset_by_index=[0, 0])[0])


def k7(mut=False):
    """how far the weight may be off, and how far apart the planes may rest"""
    b, D, q = 1.25, 5.6, (2.0, 6.4)
    ask = lambda x: math.sqrt(Neck(b / x**2, shell(q[0] / x, q[1] / x), D / x, True, ne=44).M2 * x**5)
    one = ask(1.0)
    up = max(ask(x) for x in (1.01, 1.02, 1.03, 1.04)) / one - 1
    dn = 1 - ask(math.sqrt(b / 1.4)) / one
    S = [Stiff(b, D, p) for p in (q, (3.0, 5.4))]
    st = [s.stray() for s in S]
    far = Stiff(b, 7.0, q)
    if mut:
        st = [(up, dn)] * 2
    slope = far.need(1.01) / far.one - 1
    wide = Neck(b, shell(*q), 7.0, True, ne=80)
    bare, mu = wide.low(0), least(lambda m: round_shake(wide, m, q), 0.5, 500, 10)
    ok = (
        abs(S[0].one / S[0].n.M2 - 1) < 2e-3
        and 0 < up < 2e-3
        and 0.005 < dn < 0.01
        and st[0][0] > 0.06
        and st[1][0] > 0.012
    )
    good = ok and st[1][1] > 0.018 and slope > 0 > bare and 15 < mu < 80
    say = (
        "gap 5.6, weights from 2 to 6.4 a: %.1f in 1,000 too much, %.1f too little. Balls that keep their shape: %.0f"
        " and %.0f in 1,000; a narrow one (3 to 5.4) %.0f and %.0f. At a rest gap of 7 loose ones run off (%.1e), stiff"
        " ones stand, from a stiffness of %.0f s on" % (1e3 * up, 1e3 * dn, *(1e3 * v for w in st for v in w), bare, mu)
    )
    return good, say


# ------------------------------------------------------------------------------------------------ opening
class Pull:
    def __init__(s, g):
        s.r = np.linspace(0, 40, 80001)
        v = g(s.r)
        s.tot = v.sum() * 5e-4
        s.c = np.cumsum(v) * 5e-4 / s.tot
        s.g = g

    def share(s, r):
        return np.interp(r, s.r, s.c)

    def bump(s, r):
        return s.g(r) / s.tot


def rise(c0, P, pl, b, R0):
    u = (np.arange(4000) + 0.5) * 9 / 4000
    r = R0 + u * u
    c = c0 + P * (pl.share(r) - pl.share(R0))
    d = r**4 + b * b - c * c
    return 2 * float((c / np.sqrt(d) * 2 * u).sum() * 9 / 4000 + c[-1] / r[-1]) if (d > 0).all() else 1e9


def half(f, D, hi):
    lo = 0.0
    for _ in range(42):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < D else (lo, m)
    return lo


def ring(b, D, pl):
    return half(lambda P: rise(math.sqrt(1 + b * b) * (1 - 1e-10), P, pl, b, 1.0), D, 60.0)


def hand(b, D, P, pl, R0):
    return half(lambda H: rise(H, P, pl, b, R0), D, math.sqrt(R0**4 + b * b) * (1 - 1e-9))


def parted(b, H, P, pl, R0, h=0.05, S=13.0, m=10):
    """the shape from the parted edge out, by even steps of its own length"""
    ds, r, z, out = h / m, R0, 0.0, []
    T = lambda r: math.sqrt(r**4 + b * b)
    p = math.asin(min(1, H / T(R0)))
    g = lambda r, p: (P * float(pl.bump(r)) - 2 * r**3 / T(r) * math.sin(p)) / T(r)
    for i in range(int(S / ds) + 1):
        if i % m == 0:
            out.append((r, z))
        pm, rm = p + ds / 2 * g(r, p), r + ds / 2 * math.cos(p)
        r, z, p = r + ds * math.cos(pm), z + ds * math.sin(pm), p + ds * g(rm, pm)
    return np.array(out).T


def hold(y):
    return np.exp(np.interp(np.log(np.maximum(y, 1)), SB, SN) - 1.2 * np.log(np.maximum(y, 10) / 10))


def lose(r, ds, F, b, n, k=1.0):
    """share of the lines gone in a clock: pairs of poles torn out, each takes one line (n lines at b = 1)"""
    y = F / r**2
    g = (n / 4 / AL) ** 2 * y * y / (1 + y * y) / (8 * PI**3) * np.exp(-k * hold(y)) * (y > 1)
    return float((4 * PI * r * r * g * ds).sum() / (n * b))


def go(X, b, P, pl, T, h=0.05, kick=0.0, fix=None):
    """own motion: energy = sum sqrt(p^2 + T(r)^2 |x'|^2) + pull x height; mark 0 on the mirror; fix: from there outward
    the sheet stays put.  Gives (time, waist), share of lines lost, and how well the energy is kept"""
    X = X.copy()
    N = X.shape[1]
    p = 0 * X
    m, free = np.ones(N), np.ones(N)
    m[0] = m[-1] = 0.5
    free[-1] = 0
    if fix:
        free[X[0] >= fix] = 0

    def load(X, p):
        d = np.diff(X, axis=1) / h
        q = (d * d).sum(0)
        q = np.r_[q[0], (q[1:] + q[:-1]) / 2, q[-1]]
        W = X[0] ** 4 + b * b
        return d, q, W, np.sqrt((p * p).sum(0) + W * q)

    def hub(X):
        r, z, d = (X[0, 1:] + X[0, :-1]) / 2, (X[1, 1:] + X[1, :-1]) / 2, np.diff(X[0])
        return r, z, d, P * pl.bump(r)

    def push(X, p):
        d, q, W, e = load(X, p)
        a = m * W / e
        c = np.r_[a[0], a[1:-1] / 2]
        f = d * (c + np.r_[a[1:-1] / 2, a[-1]])
        F = np.zeros_like(X)
        F[:, :-1] += f / h
        F[:, 1:] -= f / h
        F[0] -= m * 2 * X[0] ** 3 * q / e
        r, z, w, G = hub(X)
        s = P * (pl.bump(r + 1e-3) - pl.bump(r - 1e-3)) / 2e-3 * z * w / 2
        F[0, 1:] -= (G * z + s) / h
        F[0, :-1] -= (s - G * z) / h
        F[1, 1:] -= G * w / 2 / h
        F[1, :-1] -= G * w / 2 / h
        F /= m
        F[1, 0] = 0
        return p / e * free, F * free

    def all_(X, p):
        r, z, w, G = hub(X)
        return h * (m * load(X, p)[3]).sum() + (G * z * w).sum()

    if kick:
        w = np.exp(-((np.arange(N) * h / 0.15) ** 2) / 2)
        w *= kick / ((w * m).sum() * h)
        e = load(X, p)[3]
        p[0] = np.sqrt((e + w) ** 2 - e * e)
    dt, t, out, lost, E0 = 0.3 * h, 0.0, [], np.zeros(2), all_(X, p)
    for i in range(int(T / dt)):
        a, f = push(X, p)
        a2, f2 = push(X + dt / 2 * a, p + dt / 2 * f)
        a3, f3 = push(X + dt / 2 * a2, p + dt / 2 * f2)
        a4, f4 = push(X + dt * a3, p + dt * f3)
        X = X + dt / 6 * (a + 2 * a2 + 2 * a3 + a4)
        t += dt
        p = p + dt / 6 * (f + 2 * f2 + 2 * f3 + f4)
        out.append((t, X[0, 0]))
        if i % 5 == 0:
            r = (X[0, 1:] + X[0, :-1]) / 2
            ds = np.sqrt((np.diff(X, axis=1) ** 2).sum(0))
            v = (a**2).sum(0)
            ds = 2 * ds * np.sqrt(np.maximum(1 - (v[1:] + v[:-1]) / 2, 0))
            lost += [5 * dt * lose(r, ds, b, b, n) for n in NL]
        if not 0.05 < X[0, 0] < 2.6:
            break
    return np.array(out), lost, all_(X, p) / E0 - 1


def pieces(b, R0):
    r = (np.arange(2000) + 0.5) * R0 / 2000
    return float(np.hypot(r * r, b * (r / R0) ** 3).sum() * R0 / 2000)


def cosine(p, q):
    return lambda r: np.where((r > p) & (r < q), 1 - np.cos(2 * PI * (r - p) / (q - p)), 0.0)


def k8(mut=False):
    b, D, rows = 1.25, 5.3, []
    pl = Pull(cosine(1.2, 2.2))
    P = ring(b, D, pl)
    still = go(parted(b, math.sqrt(1 + b * b), P, pl, 1.0), b, P if not mut else 1.5 * P, pl, 8.0)
    for R0, k in ((0.6, 0), (0.7, 0), (0.9, 0), (0.7, 1), (0.9, 1)):
        H = hand(b, D, P, pl, R0)
        o, l, E = go(parted(b, H, P, pl, R0), b, P if not mut else 1.5 * P, pl, 13.0, kick=k * pieces(b, R0))
        rows.append((R0, 4 * PI * H, o[:, 1].max(), o[-1, 1], *l, E))
    ok = abs(still[0][:, 1] - 1).max() < 5e-3 and all(abs(r[3] - 1) < 0.02 and r[2] < 1.05 for r in rows[:3])
    ok = ok and rows[3][2] < 1.2 and rows[4][2] > 1.5 and rows[0][4] < 0.02 and max(abs(r[-1]) for r in rows[:4]) < 1e-3
    good = ok
    say = (
        "ring %.0f; hand %.1f, %.1f, %.1f for spots 0.6, 0.7, 0.9: ends at %.2f, %.2f, %.2f, never over %.2f; lines"
        " lost at most %.0e; %.0e, from 0.7 %.0e. With all the pieces' energy as a kick: from 0.7 at most %.2f, from"
        " 0.9 it runs open (%.1f)"
        % (
            4 * PI * P,
            *(r[1] for r in rows[:3]),
            *(r[3] for r in rows[:3]),
            max(r[2] for r in rows[:3]),
            rows[0][4],
            rows[0][5],
            rows[1][4],
            rows[3][2],
            rows[4][2],
        )
    )
    return good, say


def k9(mut=False):
    """before the parting: lines that spread from poles on a spot R0 wide, against the time a weight needs to press"""
    r = np.linspace(0.02, 5, 3000)
    out = {}
    for b, R0, k in ((1.25, 0.6, 1), (1.25, 0.7, 1), (1.4, 0.7, 1), (1.25, 0.7, 0.5), (1.25, 0.9, 0.5)):
        F = b * np.minimum(1, (r / R0) ** 3)
        out[b, R0, k] = [0.1 / lose(r, r[1] - r[0], F, b, n, k) for n in NL]
    press = [math.sqrt(2 * 1.3 * m * PI**2 * L / 16) * (1 if not mut else 1e-4) for m, L in zip((4.8e-4, 1.9e-5), LA)]
    v = out[1.25, 0.6, 1]
    ok = v[0] < press[0] and v[1] < press[1] and out[1.25, 0.7, 1][0] > 1e4 and out[1.25, 0.7, 0.5][1] < 1
    good = ok
    say = (
        "a tenth of the lines is gone after %.0f; %.0f clocks on a spot 0.6 (b = 1.25), %.0e; %.0e on 0.7, %.0e; %.0e"
        " at b = 1.4. If lines hold half as well: %.0e; %.0e on 0.7, %.0e; %.0e on 0.9. A weight of 4.8e-4; 1.9e-5 E"
        " takes %.0f; %.0f clocks to press" % (*(x for q in out.values() for x in q), *press)
    )
    return good, say


def k10(mut=False):
    """weights round the throat weigh 4e4 times the neck: their sheet can't follow in a few clocks"""
    b, D = 1.25, 5.6
    pl = Pull(bell(FAR))
    P = ring(b, D, pl)
    H = hand(b, D, P, pl, 0.7)
    X = parted(b, H, P, pl, 0.7)
    out = []
    for k in (0, 0.25, 0.5):
        o, l, _ = go(X, b, P, pl, 26.0, kick=k * pieces(b, 0.7), fix=2.6 if not mut else None)
        v = o[o[:, 0] > 8, 1]
        out.append((o[:, 1].max(), v.min(), *l))
    M = 3.5e-3 * PI**2 * LA[0], 1.4e-4 * PI**2 * LA[1]
    ok = 0.65 < out[0][1] < 0.85 and out[0][0] < 1.12 and out[2][2] > 1 > out[1][2]
    good = ok
    say = (
        "ring at 4.2, %.0e; %.0e a sheet, its swing %.0f; %.0f clocks: the tube stands but goes on swinging, %.2f to"
        " %.2f; with a quarter of the pieces' energy as a kick %.2f to %.2f, lines lost %.0e; with half %.2f to %.2f,"
        " all lines gone"
        % (
            *M,
            *(2 * PI * math.sqrt(m / 50) for m in M),
            out[0][1],
            out[0][0],
            out[1][1],
            out[1][0],
            out[1][2],
            out[2][1],
            out[2][0],
        )
    )
    return good, say


def k11(mut=False):
    """whose lines run through the tube, and where the piece goes"""
    R0, share = 0.7, []
    for out in (0.0, 0.2):  # so much of the poles lies outside the spot
        q = {1: 1.0, 2: -1.0}
        inside = {i: v * (1 - out) for i, v in q.items()}
        piece = inside[1] + (inside[2] if not mut else 0)
        share.append((piece, inside[1]))
    ok, rows = all(abs(p) < 1e-12 for p, _ in share) and share[0][1] == 1 and share[1][1] == 0.8, []
    for q, D, mr in ((FAR, 5.6, (3.5e-3, 1.4e-4)), ((1.7, 0.4), 4.45, (7.3e-4, 2.9e-5))):
        s = Neck(1.25, bell(q), D, True, ne=50)
        w = s.w / s.w.sum()
        y = 1 / (s.r**2 + s.z**2)
        way, up = (w * (8 * s.r**2 * y**3 - 6 * y * y)).sum() / 3, (w * (8 * s.z**2 * y**3 - 2 * y * y)).sum()
        for m, a, L in zip((4.8e-4, 1.9e-5), mr, LA):
            k = PI**2 * L / 2 * 2 * m * 2 * a
            K = -k * way, -k * up
            rows.append((*K, math.sqrt(2 * m * PI**2 * L / -min(K))))
        ok = ok and abs(3 * way + up) < 1e-9
    good = ok and rows[0][0] < 0 < rows[0][1] and rows[2][1] < 0 < rows[2][0]
    say = (
        "the closed piece keeps as many poles of each kind (sum %.0f), and the lines outside its rim join: all of them"
        " go through the tube, 0.8 if a fifth of the poles lay outside. The piece: drawn to the side by a ring at 4.2"
        " (%.1f), along the depth by one at 1.7 (%.1f); e-fold %.0f; %.0f and %.0f; %.0f clocks"
        % (share[0][0], rows[0][0], rows[2][1], rows[0][2], rows[1][2], rows[2][2], rows[3][2])
    )
    return good, say


def k12(mut=False):
    """a lone charge in the throat: the field spread out and answered along the lines; and by the lanes' own
    screening"""
    out = []
    for a, n in zip(A0, NL):
        hc = 1.97327e-7 / a
        n = n * 1.25
        B = n * 4.135667e-15 / (4 * PI * a * a)
        k = AL * B / (3 * PI * 4.414e9)
        u = (np.arange(200000) + 0.5) / 200000 * PI / 2  # x = sqrt(k) tan u
        x = math.sqrt(k) * np.tan(u)
        soft = AL * hc * float(((x > 1) * PI / 2 / 200000 / math.sqrt(k)).sum())
        m = math.sqrt(AL * n / PI)
        point = AL * hc / (4 * m)
        wave = 2 * PI * hc / n  # screening rate x a; point; a long
        out.append((1.311029 * AL * hc, soft if not mut else 1.311 * AL * hc, wave, point))
    s, l = out
    ok = 2.1e8 < s[0] < 2.3e8 and 8.5e6 < l[0] < 9.5e6 and 5 < s[1] < 10 and 25 < l[1] < 50
    good = ok and 60 < s[2] < 160 and 1e4 < s[3] < 5e4 and 2e3 < l[3] < 1e4
    say = (
        "bare %.0f; %.1f MeV; answered along the lines %.0f; %.0f eV; as a wave as long as the tube is wide %.0f; %.0f"
        " eV; pinned to a point %.0f; %.1f keV"
        % (s[0] / 1e6, l[0] / 1e6, s[1], l[1], s[2], l[2], s[3] / 1e3, l[3] / 1e3)
    )
    return good, say


def over(k, rc):
    """share of electrons (momentum k in rest masses) that get over a stretch where the rest mass is nought within rc"""
    E, X = math.sqrt(1 + k * k), max(40 / k, 40 * rc)
    g = np.geomspace(rc, X, 1500)
    x = np.sqrt(g[1:] * g[:-1])
    M, m, d = np.eye(2, dtype=complex), np.sqrt(1 - (rc / x) ** 2), np.diff(g)

    def step(M, m, d):
        q = np.sqrt(complex(E * E - m * m))
        G = np.array([[1j * E, -1j * m], [1j * m, -1j * E]])
        return (np.eye(2) * np.cos(q * d) + G * (np.sin(q * d) / q if abs(q) > 1e-12 else d)) @ M

    for a, b in zip(m[::-1], d[::-1]):
        M = step(M, a, b)
    M = step(M, 0.0, 2 * rc)
    for a, b in zip(m, d):
        M = step(M, a, b)
    f = math.sqrt(1 - (rc / X) ** 2)
    q = math.sqrt(E * E - f * f)
    s = (E - q) / f
    W = np.array([[1, s], [s, 1]])
    S = np.linalg.solve(W, M @ W)
    return 1 / abs(S[1, 1]) ** 2


def k13(mut=False):
    out = []
    for a, z in zip(A0, (4900.0, 38.0)):
        rc = z * a / 3.8616e-13 * (1 if not mut else 3)
        lo, hi = 0.01, 2.0
        for _ in range(10):
            m = math.sqrt(lo * hi)
            lo, hi = (lo, m) if over(m, rc) > 0.5 else (m, hi)
        out.append(
            (hi / math.hypot(1, hi), PI * rc / math.hypot(1, PI * rc), over(math.sqrt((1 + 10 / 510999) ** 2 - 1), rc))
        )
    s, l = out
    ok = (
        0.28 < s[0] < 0.34
        and 0.05 < l[0] < 0.075
        and abs(s[0] / s[1] - 1) < 0.1
        and s[2] < 1e-3
        and 0.005 < l[2] < 0.015
    )
    good = ok
    say = (
        "half turn round at %.2f; %.2f of light (by hand, pi x zone: %.2f; %.2f); of 10 eV strays %.0e; %.0e get over"
        % (s[0], l[0], s[1], l[1], s[2], l[2])
    )
    return good, say


def k14(mut=False):
    """a face between lines beyond 2.7e20 T and the outside: two kinds inside, ours alone runs outside"""
    s2 = 0.2312 if not mut else 0.0
    v, z = np.array([math.sqrt(1 - s2), math.sqrt(s2)]), np.array([-math.sqrt(s2), math.sqrt(1 - s2)])
    into = v[0] ** 2
    wave = np.array([1.0, 0])
    out = (wave @ v) ** 2
    back = float((-(wave @ z) * z) @ (-(wave @ z) * z))
    w = [1.03 * 197.327e-18 / a for a in A0]
    more = 1 / v[0]
    good = abs(into * out - 0.591) < 0.002 and abs(out + back - 1) < 1e-12 and max(w) < 91 and abs(more - 1.14) < 0.003
    say = (
        "in %.2f, out %.2f, thrown back at the way out %.2f (its colour, %.0f; %.1f GeV, is under the 91 the other kind"
        " weighs), so %.2f; lines x %.2f" % (into, out, back, *w, into * out, more)
    )
    return good, say


def k15(mut=False):
    """M's 792: the tube's lines frozen in a body at its middle, against lines frozen outside"""
    f = Neck(1.25, bell(FAR))
    s = Neck(1.25, bell(FAR), 5.6, True)
    A = s.H(1)
    mid = f.side((0,) if not mut else ()), s.side((0,), A)
    free = s.side(A=A)
    good = mid[0] > 8 and mid[1] > 8 and free < 0
    say = (
        "lines frozen in a body at the waist that stays put: %.0f with no pull, %.0f with weights outside. If it goes"
        " along with the tube: %.2f, as with none" % (*mid, free)
    )
    return good, say


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for i, c in enumerate(CHECKS, 1):
        t = time.time()
        try:
            ok, say = c(mut)
        except Exception as x:
            ok, say = False, "broke: %r" % x
        good = ok != mut
        bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if ok else "FAIL")
        print("K%-2d %s (%.1f s)%s" % (i, word, time.time() - t, "" if mut and good else "  " + say), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "pass", time.time() - t0))
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
