#!/usr/bin/env python3
"""Second reader's sums on RING-828.md (what holds the ring, what rests the planes).  Page: CHECK-RING-828.md.
Own code; numpy, scipy, sympy; nothing imported from ring_828.py or the record's scripts.

Units: c = 1 (radius of a hole that weighs E), light speed 1, s = half a plane's push = 1; E = pi^2 ell/c in s c^3.
Flat drawing (r along our space, z the depth), u = 1/(4(r^2 + z^2)): the hole's clock N = (1-u)/(1+u), its ruler 1+u.
The sheet carries 676's lines: energy sqrt(area radius^4 + Q^2) for each length and solid angle; b = Q/(area radius)^2.
exact:    k1's law, k2, k3's law (weak pull, flat planes), k4's law, k5
computed: k1's soft stuff, k3 in time, k6 to k11 (thin light sheet, hole still; k6, k7, k11 round, in time, the hole
          just gone, sheet and ring keep their place in the flat drawing or in the area's own measure)
estimate: k12, k13
READ:     lines snap from b = 1.4 to 1.5 in a write, 2.9 at once (OPEN-CHARGES-761, WIDTH-781); a pole 51,700; 410 TeV;
          a hole at a plane lives 7.9e27 clocks (WEIGHT-784); writes 4e19; 9e20 clocks as charge, 2e28; 9e28 as light;
          half push 3 c^4/(8 pi G ell^2); lines for b = 1 in a waist of c: 1.4e9; 5.4e7; the dark energy's 0.0022
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest, --mutants, or no argument for both.
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

PI = math.pi
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
EA = [PI**2 * e / c for c, e in SIZE]                                # E in s c^3
SEEN = ((1.531, 1.4, 150.0), (1.6, 1.25, 100.0), (1.72, 1.25, 60.0))  # 823's rings: waist, b, packing in s


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------------------ still sheets
def load(area, ring):
    return ring[0] * np.sin(PI * np.clip((area - ring[1]) / (ring[2] - ring[1]), 0, 1)) ** 2


def shape(r0, b, ring=None, far=100.0, lean=0.0, face=None):
    """tube of waist r0, its start turned off the hole's level by lean; or face = (Q, latitude): a plane off the face"""
    Q = b * r0 * r0 if face is None else face[0]

    def rhs(s, y):
        r, z, a = y
        q = r * r + z * z
        u = 1 / (4 * q)
        ar, nr, nz = (1 + u) * r, -math.sin(a), math.cos(a)
        du = -2 * u / q * (r * nr + z * nz)
        w, dN = math.sqrt(ar**4 + Q * Q), -2 * du / (1 - u * u)
        k = dN + du / (1 + u) + 2 * ar**4 / w**2 * (du / (1 + u) + nr / r)
        if ring and s > 0.3 and ring[1] < ar < ring[2]:
            k += load(ar, ring) * ar * ar / w * dN
        return [math.cos(a), math.sin(a), k]

    if face is None:
        R = (r0 + math.sqrt(r0 * r0 - 1)) / 2
        y0 = [R * math.cos(lean), R * math.sin(lean), PI / 2 + lean]
    else:                                                            # square to the face, first bend from the law there
        th, d, x = face[1], 1e-5, 1e-3
        w = lambda t: 0.5 * math.log(math.cos(t) ** 4 + Q * Q)
        g = (w(th + d) - w(th - d)) / d
        t, h = th + g * x * x, 0.5 + x
        c, s, tp = math.cos(t), math.sin(t), 2 * g * x
        y0 = [h * c, h * s, math.atan2(s + h * c * tp, c - h * s * tp)]
    end = lambda s, y: y[0] - far
    end.terminal = True
    so = solve_ivp(rhs, (0, 30 * far), y0, rtol=1e-9, atol=1e-11, events=end, dense_output=True, method="DOP853",
                   max_step=0.3 if ring else np.inf)
    so.bend, so.Q = lambda s: np.array([rhs(x, so.sol(x))[2] for x in s]), Q
    return so


def ends(so):
    """height far off, and the plane's pull on the middle over 4 pi s; z/(2r) is what the hole adds beyond the end"""
    r, z, a = so.y[:, -1]
    q = r * r * math.tan(a) - z / (2 * r)
    return float(z + q / r), float(q)


def ratio(r0, b, ring=None, far=None):
    so = shape(r0, b, ring, far or 150 * r0)
    return 2 * ends(so)[0] / math.sqrt(so.Q)


# ------------------------------------------------------------------ second change of the energy, from the energy itself
def energy(base, v, Q):
    """for each length and solid angle: N sqrt(det h + h_ij B^i B^j); v = shift, its slope along, across, lines"""
    (r, z, a, k), (f, fs, g, be, ga) = base, v
    tr, tz, nr, nz = np.cos(a), np.sin(a), -np.sin(a), np.cos(a)
    R, Z, Rs, Zs = r + f * nr, z + f * nz, tr + fs * nr - f * k * tr, tz + fs * nz - f * k * tz
    u = 1 / (4 * (R * R + Z * Z))
    p = (1 + u) ** 2
    ss, st, tt, pp = p * (Rs**2 + Zs**2), p * g * (Rs * nr + Zs * nz), p * (R * R + g * g), p * R * R
    B = Q + be
    return (1 - u) / (1 + u) * np.sqrt((ss * tt - st**2) * pp + ss * B * B + 2 * st * B * ga + tt * ga**2)


class Sheet:
    """halves = [(shape, ring), ...]: one half (mirror, or a plane off the face), or the lower and the upper one"""

    def __init__(self, halves, n=250, h0=0.6):
        P = []
        for so, ring in halves:
            g = h0 * np.sinh(np.linspace(0, math.asinh(so.t[-1] / h0), n + 1))
            g[-1] = so.t[-1]
            m = (g[1:] + g[:-1]) / 2
            r, z, a = so.sol(m)
            ar = r * (1 + 1 / (4 * (r * r + z * z)))
            mu = load(ar, ring) * ar**3 / r * (m > 0.3) if ring else 0 * r
            P.append([g, r, z, a, so.bend(m), mu])
        if len(P) == 2:                                              # the lower half, seen from the other end
            d, p = P
            d = [-d[0][:0:-1], d[1][::-1], -d[2][::-1], PI - d[3][::-1], d[4][::-1], d[5][::-1]]
            P = [[np.concatenate(v) for v in zip(d, p)]]
        g, *base, self.mu = P[0]
        self.Q, self.g, self.h, self.whole = halves[0][0].Q, g, np.diff(g), len(halves) == 2
        r, z, a, _ = base
        away, w, tiny = np.hypot(r, z) - 0.4999, np.sqrt(r**4 + self.Q**2), 1e-30
        self.narrow = float((r * (1 + 1 / (4 * (r * r + z * z)))).min())
        step, self.H = [1e-4 * x for x in (away, 1 + 0 * r, r, w, w)], np.zeros((5, 5, len(r)))
        for i in range(5):
            for j in range(5):
                o = []
                for s in (1, -1):
                    v = [0j * r for _ in range(5)]
                    v[i] = v[i] + 1j * tiny
                    v[j] = v[j] + s * step[j]
                    o.append(energy(base, v, self.Q).imag / tiny)
                self.H[i, j] = (o[0] - o[1]) / 2 / step[j]
        clock = lambda t: 1 - 2 / (4 * ((r - t * np.sin(a)) ** 2 + (z + t * np.cos(a)) ** 2) + 1)
        e = 1e-3 * away
        self.H[0, 0] += self.mu * (clock(e) + clock(-e) - 2 * clock(0)) / e**2     # the ring, kept in its place

    def form(self, l):
        N, h, L, H = len(self.g), self.h, l * (l + 1), self.H
        A, i = np.zeros((2 * N, 2 * N)), np.arange(N - 1)
        op = {"v": (0.5 + 0 * h, 0.5 + 0 * h), "s": (-1 / h, 1 / h)}
        for group, k in (([(0, 0, "v", 1), (1, 0, "s", 1), (3, 1, "v", L)], 1), ([(2, 0, "v", 1), (4, 1, "s", 1)], L)):
            for p, o1, k1, c1 in group:
                for q, o2, k2, c2 in group:
                    for x in (0, 1):
                        for y in (0, 1):
                            at = (o1 * N + i + x, o2 * N + i + y)
                            np.add.at(A, at, k * c1 * c2 * h * H[p, q] * op[k1][x] * op[k2][y])
        return A if l else A[:N, :N]

    def falls(self, l):
        """how many ways of falling with l lobes, planes held far off"""
        A, N = self.form(l), len(self.g)
        keep = np.ones(len(A), bool)
        keep[N - 1], keep[0] = False, not self.whole
        keep[-1] = False
        A = A[keep][:, keep]
        d = np.sqrt(np.abs(np.diag(A))) + 1e-30
        return int((np.linalg.eigvalsh(A / d[:, None] / d) < -1e-12).sum())

    def deep(self, free=False):
        """force that sends the hole back for a unit along the depth, s c; free: one plane off the face, both counted"""
        A, N = self.form(0), len(self.g)
        x, i = np.zeros(N), np.arange(0 if free else 1, N - 1)
        x[-1], x[0] = 1, -1 if self.whole else 0
        x[i] = 0
        x[i] = np.linalg.solve(A[np.ix_(i, i)], -(A @ x)[i])
        return (4 if self.whole else 8) * PI * float(x @ A @ x)

    def side(self):
        """force that sends the hole back for a unit sideways, s c: the waist shifted by one, all else as it likes"""
        A, N = self.form(1), len(self.g)
        x, i = np.zeros(2 * N), np.ones(2 * N, bool)
        x[0], i[[0, N - 1, 2 * N - 1]] = 1, False
        x[i] = np.linalg.solve(A[i][:, i], -(A @ x)[i])
        return 8 * PI / 3 * float(x @ A @ x)

    def weight(self):
        return 4 * PI * float((self.mu * self.h).sum())


def one_sided(r0, b, ring, span, far=60.0, n=200):
    """a ring on our plane alone; the start leans until the hole is pulled neither way"""
    off = lambda t: ends(shape(r0, b, ring, far, t))[1] - ends(shape(r0, b, None, far, -t))[1]
    t = brentq(off, *span, xtol=1e-6)
    up, low = shape(r0, b, ring, far, t), shape(r0, b, None, far, -t)
    return Sheet([(low, None), (up, ring)], n), ends(up)[0], ends(low)[0]


# --------------------------------------------------------------------------------------- the sheet in time, hole gone
def grid(X, n, h0):
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(X)))])
    g = h0 * np.sinh(np.linspace(0, math.asinh(s[-1] / h0), n + 1))
    g[-1] = s[-1]
    return s, g


def half(d):
    h = np.zeros(len(d) + 1)
    h[1:] += d / 2
    h[:-1] += d / 2
    return h


def follow(X, Q, mu, end, wide=2.5, n=100, h0=1.0, thin=1.0):
    """flat bulk, start at rest; energy = sum of sqrt((lines and wall, and ring)^2 + push^2); ring fast to its bit"""
    if mu is None:
        s, g = grid(X, n, h0)
        X = np.stack([np.interp(g, s, X[0]), np.interp(g, s, X[1])])
    P, t, top, k, m0 = np.zeros_like(X), 0.0, X[0, 0], 0, 0.0 if mu is None else mu

    def rate(X, P):
        D = np.diff(X)
        L, x = np.hypot(*D), (X[0, 1:] + X[0, :-1]) / 2
        T = np.sqrt(x**4 + Q * Q)
        m = half(T * L) + m0
        e = np.sqrt(m * m + (P * P).sum(0))
        w = (m / e)[1:] / 2 + (m / e)[:-1] / 2
        F, a, b = np.zeros_like(X), w * T / L * D, w * x**3 / T * L * thin
        F[:, :-1] += a
        F[:, 1:] -= a
        F[0, :-1] -= b
        F[0, 1:] -= b
        V = P / e
        V[1, 0] = F[1, 0] = 0
        V[:, -1] = F[:, -1] = 0
        return V, F, e

    E0 = rate(X, P)[2].sum()
    while t < end:
        dt = 0.4 * np.hypot(*np.diff(X)).min()
        a = rate(X, P)
        b = rate(X + dt / 2 * a[0], P + dt / 2 * a[1])
        c = rate(X + dt / 2 * b[0], P + dt / 2 * b[1])
        d = rate(X + dt * c[0], P + dt * c[1])
        X = X + dt / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        P = P + dt / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
        q = np.concatenate([[[0.0], [1.0]], X[:, 2:] - X[:, :-2], X[:, -1:] - X[:, -2:-1]], 1)
        P, t, k = P - (P * q).sum(0) / (q * q).sum(0) * q, t + dt, k + 1
        gone = "shuts" if Q / X[0, 0] ** 2 > 2.9 else "opens" if X[0, 0] > wide * top else ""
        if gone:
            return gone, t, rate(X, P)[2].sum() / E0
        if mu is None and k % 5 == 0:                                # no ring: marks may be laid afresh
            p = P / half(np.hypot(*np.diff(X)))
            s, g = grid(X, n, h0)
            X = np.stack([np.interp(g, s, X[0]), np.interp(g, s, X[1])])
            X[1, 0] = 0
            P = np.stack([np.interp(g, s, p[0]), np.interp(g, s, p[1])]) * half(np.hypot(*np.diff(X)))
    return "stands", t, rate(X, P)[2].sum() / E0


def let_go(r0, b, ring, end, n=90, far=30.0, area=False, thin=1.0):
    so = shape(r0, b, ring, far)
    g = 0.5 * np.sinh(np.linspace(0, math.asinh(so.t[-1] / 0.5), n + 1))
    g[-1] = so.t[-1]
    r, z = so.sol(g)[:2]
    z[0] = 0
    f = 1 + 1 / (4 * (r * r + z * z))
    mu = load(f * r, ring) * (f * r) ** 2 * f * half(np.diff(g)) * (g > 0.3) if ring else 0 * r
    return follow(np.stack([r, z]) * (f if area else 1), so.Q, mu, end, thin=thin)


# -------------------------------------------------------------------------------------------------------- the checks
def k1(mut=False):
    """at rest: the four holds add up to nought if nothing gives way, to less if something does, to more if tied"""
    r, c, l = sp.symbols("r c l", positive=True)
    f = 1 - c**2 / r**2 + r**2 / l**2
    p = 3 if not mut else 2
    lap = sp.simplify(sp.sqrt(f) / r**p * sp.diff(r**p * sp.sqrt(f) * sp.diff(sp.sqrt(f), r), r) / sp.sqrt(f))
    rng, frozen, soft = np.random.default_rng(3), [], []
    for _ in range(12):                                              # stuff at rest, bound by any steady forces
        X = rng.normal(size=(12, 4)) * 1.5
        X += 2.5 * X / np.linalg.norm(X, axis=1)[:, None]
        q = (X * X).sum(1)
        S = [np.eye(4) / a**2 - 4 * np.outer(x, x) / a**3 for x, a in zip(X, q)]
        G = rng.normal(size=(48, 48))
        K, C = G @ G.T + 2 * np.eye(48), -np.concatenate(S)
        A = K + sl_blocks(S)
        frozen.append(abs(np.trace(sum(S))) / abs(np.array(S)).sum())
        soft.append(np.trace(sum(S) - C.T @ np.linalg.solve(A, C)))
    n = rng.normal(size=(6, 4))
    n /= np.linalg.norm(n, axis=1)[:, None]
    tied = np.trace(sum(np.eye(4) - np.outer(x, x) for x in n))      # six lines that pull at the hole itself
    ok = sp.simplify(lap - 4 / l**2) == 0 and max(frozen) < 1e-12 and max(soft) < 0 < tied
    return ok, "clock's own law round a hole: sum = 4/ell^2 exactly, that is %s s c in all; frozen stuff %.0e; soft " \
        "stuff %.1e or less; lines that end on the hole %+.0f" % (
            two([4 * PI**2 * PI**2 / e for e in EA]), max(frozen), max(soft), tied)


def sl_blocks(S):
    A = np.zeros((4 * len(S), 4 * len(S)))
    for i, s in enumerate(S):
        A[4 * i:4 * i + 4, 4 * i:4 * i + 4] = s
    return A


def k2(mut=False):
    """free runners on flat planes: energy as 1/height^2, so -3/(distance)^4 along the depth, nought sideways"""
    h, w, L = sp.symbols("h w L", positive=True)
    e = -1 / (2 * (w + h**2)) + L**2 / (2 * w)
    w0 = L * h**2 / (1 - L) if not mut else sp.Rational(3, 2)
    E = sp.simplify(e.subs(w, w0))
    law = sp.simplify(sp.diff(E, h, 2) * (w0 + h**2) ** 2)
    return law == -3 and sp.simplify(E * h**2).free_symbols == {L}, "energy %s; hold x distance^4 = %s" % (E, law)


def runners(v, axis, R=2.2, h=1.0, M=200.0, T=2000.0, dt=0.25, still=False, k=8):
    """beads that run both ways on stiff hoops (three planes, both sheets) and a heavy free hole, in time"""
    I, C = np.eye(3), []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        C += [(I[a], I[b], z, s) for z in (h, -h) for s in (1, -1)]
    A, B, z, s = (np.repeat(np.array([c[i] for c in C]), k, 0) for i in range(4))
    f = np.tile(2 * PI * np.arange(k) / k, len(C))
    w, X, V, x = 0 * f if still else s * v / R, np.zeros(4), np.zeros(4), []
    X[axis] = 1e-3

    def push(f, X):
        c, u = np.cos(f)[:, None], np.sin(f)[:, None]
        d = np.concatenate([R * (c * A + u * B), z[:, None]], 1) - X
        g = -d / (d * d).sum(1)[:, None] ** 2
        return 0 * f if still else (g[:, :3] * (c * B - u * A)).sum(1) / R, -g.sum(0) / (M * len(f))

    a, b = push(f, X)
    for _ in range(int(T / dt)):
        w, V = w + dt / 2 * a, V + dt / 2 * b
        f, X = f + dt * w, X + dt * V
        a, b = push(f, X)
        w, V = w + dt / 2 * a, V + dt / 2 * b
        x.append(X[axis])
        if abs(X[axis]) > 0.03:
            break
    x = np.array(x)
    n = np.where(np.diff(np.sign(x)))[0] * dt
    return abs(x).max(), (n[-1] - n[0]) / (len(n) - 1) if len(n) > 1 else 0.0


def k3(mut=False):
    """a way round both: beads that run on stiff hoops hold the hole in all four directions"""
    R, h = 2.2, 1.0
    q = R * R + h * h
    deep = (R * R - 3 * h * h) / q**3
    side = lambda v: -deep / 3 + R * R / (3 * q**4 * v * v)
    top, free = R / math.sqrt(q * (R * R - 3 * h * h)), R / q
    v = 0.25
    a, b = runners(v, 0, still=mut), runners(v, 3, still=mut)
    fast, rest = runners(1.0, 0), runners(v, 0, still=True)
    law = [PI / math.sqrt(k / 200) for k in (side(v), deep)]
    ok = a[0] < 2e-3 and b[0] < 2e-3 and abs(a[1] / law[0] - 1) < 0.06 and abs(b[1] / law[1] - 1) < 0.02
    return ok and fast[0] > 0.02 and rest[0] > 0.02, "at speed %.2f it swings back, half a swing %.0f sideways, %.0f " \
        "along the depth (law %.0f, %.0f); over %.2f (free circles: %.2f) or at rest it runs off" % (
            v, a[1], b[1], *law, top, free)


def k4(mut=False):
    """M's field of 649 between two planes: 6 (bend)^2 = 6 + slope^2/2 - mass^2 value^2/2, lengths in ell"""
    rng, least, far = np.random.default_rng(5), 9.0, 0.0
    for _ in range(40):
        m2 = rng.uniform(-3.3, -0.1) if not mut else 7.0
        u, D = [rng.uniform(-1.5, 1.5), rng.uniform(-3, 3)], rng.uniform(1e-3, 1.0)
        bend = lambda y: math.sqrt(max(0.0, 1 + y[1] ** 2 / 12 - m2 * y[0] ** 2 / 12))
        so = solve_ivp(lambda t, y: [y[1], m2 * y[0] + 4 * bend(y) * y[1]], (0, D), u, rtol=1e-8)
        least = min(least, min(bend(y) for y in so.y.T))
    turned = [6 + 0.5 * p * p for p in np.linspace(0, 9, 50)]         # +v, -v: the value is nought half-way, any mass
    for e in (-0.75, -0.99):
        far = max(far, (math.sqrt(1 - 2 * e * 0.24 / 6) - 1) / 2)     # value on its run beyond the second plane
    return least >= 1 and min(turned) >= 6 and far < 0.02, "the strip bends by %.3f of a lone bulk's bend or more, " \
        "always the same way, so two like half planes can't stand; the second plane may push at most %.3f of a lone " \
        "one's at a weight of 0.24" % (least, far)


def k5(mut=False):
    """an empty still tube: planes' distance over the root of the lines"""
    I = quad(lambda t: 2 / math.sqrt((2 + t * t) * (1 + (1 + t * t) ** 2)), 0, np.inf)[0]
    law = lambda b: 2 * I * math.sqrt(b + (1 / b if not mut else 0))
    v = [law(b) for b in (1.0, 1.4, 1.5, 2.9)]
    own = [2 * ends(shape(60.0, b, None, 6000.0))[0] / 60 / math.sqrt(b) for b in (1.0, 2.9)]
    ok = abs(v[0] - 3.708) < 2e-3 and abs(v[3] - 4.723) < 2e-3
    ok = ok and max(abs(a / b - 1) for a, b in zip(own, v[::3])) < 1e-3
    return ok and min(law(b) for b in np.linspace(0.3, 3, 50)) >= v[0], "least %.3f; %.2f to %.2f where lines last a " \
        "write (b 1.4 to 1.5); %.3f at b = 2.9; from still tubes round a small hole %.3f, %.3f" % (*v, *own)


def k6(mut=False):
    """E let go at one stroke, with a ring: 823's shut, the light one of section 1 opens"""
    t = 1.0 if not mut else -1.0
    a = [let_go(r, b, (A, 1.5 * r, 4 * r), 90.0, thin=t)[:2] for r, b, A in SEEN]
    x = let_go(1.6, 1.25, (100.0, 2.4, 6.4), 90.0, area=True, thin=t)[:2]
    light = let_go(2.5, 1.1, (1.2, 3.75, 10.0), 120.0, thin=t)[:2]
    g = ratio(2.5, 1.1, (1.2, 3.75, 10.0), 300.0)
    rows = []
    for A in (50.0, 60.0):                                           # nearer rings, 1.2 to 3 waists
        ring = (A, 1.8372, 4.593)
        k = Sheet([(shape(1.531, 1.25, ring, 150.0), ring)], 200, 2.0)
        rows.append((ratio(1.531, 1.25, ring, 150.0), let_go(1.531, 1.25, ring, 90.0, thin=t)[0], k.weight(),
                     not any(k.falls(l) for l in range(5)) and k.deep() > 0))
    ok = all(w == "shuts" and 40 < s < 60 for w, s in a + [x]) and light[0] == "opens" and g < 3.70
    ok = ok and [v[1] for v in rows] == ["stands", "shuts"] and all(v[3] for v in rows)
    return ok, "823's rings: %s clocks (%.0f by the area's own measure).  The lightest ring, 3e-6 E: distance over " \
        "root %.2f, it %s, %.0f clocks.  At 1.53 c, kept rings that hold: %s" % (
            ", ".join("%.0f" % s for _, s in a), x[1], g, *light,
            "; ".join("%s E, %.2f, %s" % (two([v[2] / e for e in EA]), *v[:2]) for v in rows))


def k7(mut=False):
    """without a ring: when is there a still empty tube left?"""
    lines = (1.4, 1.35, 1.25, 1.1) if not mut else (1.0,)
    r = {b: brentq(lambda r: ratio(r, b) - 3.7082, 2.0, 11.0, xtol=1e-3) for b in lines}
    a, b = let_go(2.6, 1.1, None, 60.0), let_go(4.0, 1.4, None, 100.0, far=45.0)
    return a[0] == "opens" and b[0] == "stands" and 2.5 < r[1.4] < 2.7, "from a waist of %s c on (b = 1.4, 1.35, " \
        "1.25, 1.1).  In time: 2.6 c at 1.1 %s, 4 c at 1.4 %s" % (", ".join("%.1f" % v for v in r.values()), a[0], b[0])


def k8(mut=False):
    """holds of E in a tube, no ring: 3 x sideways + depth under nought; and the lightest ring on both planes, kept"""
    rows, most = {}, -9.0
    for b, r in ((1.4, 1.531), (1.25, 1.72), (1.3, 2.6), (1.1, 2.6), (1.35, 4.1), (1.1, 7.0), (1.35, 7.0), (1.4, 7.0)):
        v = []
        for far in (60, 120):                                        # finer marks and a farther end, both drawn out
            k, j = (Sheet([(shape(r, b, None, far * r), None)], n, 1.5 * r) for n in (120, 240))
            v.append(np.array([(4 * j.side() - k.side()) / 3, (4 * j.deep() - k.deep()) / 3]))
        rows[b, r] = s, d = (2 * v[1] - v[0]) * (1 if not mut else [-1, 1])
        most = max(most, (3 * s + d) * r**3)
    ring = (1.2, 3.75, 10.0)
    k = Sheet([(shape(2.5, 1.1, ring, 400.0), ring)], 400)
    f = [k.falls(l) for l in range(5)]
    ok = most < 0 and not any(s > 0 and d > 0 for s, d in rows.values()) and not any(f) and k.deep() > 0
    return ok, "sideways, depth, s c: %s; the sum is under %.0f/waist^3.  Ring of %s E: ways of falling %s, " \
        "depth %+.2f" % (
        "; ".join("%.1f c, b %.2f: %+.2f, %+.2f" % (r, b, *v) for (b, r), v in rows.items()), most,
        two([k.weight() / e for e in EA]), f, k.deep())


def k9(mut=False):
    """a ring on our plane alone: the page's snaps its lines; a nearer one doesn't"""
    ring = (30.0, 3.0, 8.0) if not mut else (5.0, 2.4, 6.0)
    p, up, low = one_sided(2.0, *((1.25, ring, (-0.53, -0.4)) if not mut else (1.0, ring, (-0.42, -0.2))))
    flat = [ends(shape(2.0, 1.25, (30.0, 3.0, 8.0), f, -0.48))[1] for f in (30.0, 1000.0)]
    k, a, b = one_sided(2.0, 1.0, (5.0, 2.4, 6.0), (-0.42, -0.2))
    lines, f = [x.Q / x.narrow**2 for x in (p, k)], [k.falls(l) for l in range(5)]
    ok = lines[0] > 2.9 and lines[1] < 1.4 and not any(f) and k.deep() > 0 and abs(flat[0] / flat[1] - 1) < 1e-3
    return ok, "page's: the hole %.1f c from ours, %.1f from theirs, narrowest %.2f c, lines at b = %.1f there: " \
        "snapped.  Ring at 2.4 to 6 c, waist 2 c, b = 1, %s E: %.1f and %.1f c, lines at most %.2f, falls %s, depth " \
        "%+.1f s c" % (
            up, low, p.narrow, lines[0], two([k.weight() / e for e in EA]), a, b, lines[1], f, k.deep())


def k10(mut=False):
    """one hole that both planes run into: dents, and its hold midway"""
    rows, ok = [], True
    for Q in (0.6, 0.8, 1.0, 1.2):
        top = math.acos(math.sqrt(Q / 1.4))
        for part in (0.4, 1.0):
            so = shape(1, 1, None, 300.0, face=(Q, part * top))
            k = Sheet([(so, None)], 250, 0.1)
            if mut:
                k.H[0, 0] -= 8 * np.exp(-k.g[1:])
            f, h = [k.falls(l) for l in range(6)], k.deep(free=True)
            ok = ok and not any(f) and h > 0 and ends(so)[0] < 1.01
            rows.append("%.1f c %+.1f" % (2 * ends(so)[0], h))
    txt = "planes' distance and hold along the depth, s c: %s; no way of falling with 0 to 5 lobes"
    return ok, txt % "; ".join(rows)


def k11(mut=False):
    """the one hole let go, the planes joined where its face was: what the tube does"""
    out = []
    for Q in (0.6, 0.8, 1.0, 1.2):
        so = shape(1, 1, None, 30.0, face=(Q, math.acos(math.sqrt(Q / 1.4))))
        r, z = so.sol(np.linspace(0, so.t[-1], 20000))[:2]
        X = np.stack([r, z]) * (1 + 1 / (4 * (r * r + z * z)))
        gap = 2 * ends(shape(1, 1, None, 300.0, face=(Q, math.acos(math.sqrt(Q / 1.4)))))[0]
        for cut in (1.0, 1.5):
            Y = X[:, np.argmax(X[0] >= cut * X[0, 0]):]
            Y = np.concatenate([np.stack([np.full(300, Y[0, 0]), np.linspace(0, Y[1, 0], 300, endpoint=False)]), Y], 1)
            s, g = grid(Y, 1500, 5.0)
            Y, w = np.stack([np.interp(g, s, Y[0]), np.interp(g, s, Y[1])]), 0.25 * Y[0, 0]
            A, B = (np.exp(-((g[:, None] + t * g) / w) ** 2 / 2) * np.gradient(g) for t in (-1, 1))
            n = (A + B).sum(1)                                       # the corner made round
            Y = np.stack([(A + B) @ Y[0] / n, (A - B) @ Y[1] / n])
            Y[1, 0] = 0
            out.append((gap / math.sqrt(Q), *follow(Y, Q if not mut else 9 * Q, None, 40.0, 6.0, 110)))
    ok = all(w == "opens" and abs(e - 1) < 2e-3 for _, w, _, e in out) and max(g for g, *_ in out) < 3.7
    g, t = [v[0] for v in out], [v[2] for v in out]
    return ok, "distance over root of lines %.1f to %.1f; eight starts, all: %s, six times as wide after %.0f to %.0f " \
        "clocks" % (min(g), max(g), out[0][1], min(t), max(t))


def k12(mut=False):
    """one line through both planes: the poles' signs, and the price"""
    one = (1, 1) if not mut else (1, -1)                             # the line runs up through both sheets
    joined = (one[0], -one[1])                                       # a tube turns the second sheet over
    Q, a = 1.25 * 1.2**2, 0.7 * 1.2                                  # the poles spread evenly in the pressed spot
    W = 4 * PI * (quad(lambda r: r * r * (math.sqrt(1 + (Q * r / a**3) ** 2) - 1), 0, a)[0]
                  + quad(lambda r: math.sqrt(r**4 + Q * Q) - r * r, a, np.inf)[0])
    s = [3 * 299792458.0**4 / (8 * PI * 6.6743e-11 * e * e) * c**3 for c, e in SIZE]     # s c^3 in J
    pole = [Q * n * t * 1.602176634e-7 / (j * x) for n, t, j, x in zip((1.4e9, 5.4e7), (51700, 410), s, EA)]
    pack = [W / x for x in EA]
    ok = one == (1, 1) and sum(joined) == 0 and all(p > 1e3 * q for p, q in zip(pack, pole))
    return ok, "alike by one way up, opposite on a joined sheet; piercing %s E, holding them together in the spot " \
        "%s E, on each plane" % (two(pole), two(pack))


def k13(mut=False):
    """what else the one hole owes"""
    dark = [[0.5 * (e / c / d) ** 2 / 0.0022 for c, e in SIZE] for d in (1.2, 2.0)]
    left = [7.9e27 / t for t in ((2e28, 9e28) if not mut else (2e20, 9e20))]
    return max(left) < 1 and min(dark[1]) > 1e17, "dark energy %s to %s times ours at 2.0 to 1.2 c; glows away in %s " \
        "of a write as light, %s of one as charge; E is %s times s c^3, about the most that a plane can guide at " \
        "once" % (two(dark[1]), two(dark[0]), two(left, "%.2f"), two([7.9e27 / t for t in (4e19, 9e20)], "%.0e"),
                  two(EA))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]


def main():
    arg, bad = sys.argv[1:] or ["--selftest", "--mutants"], 0
    if "--selftest" in arg:
        for c in CHECKS:
            t = time.time()
            ok, txt = c()
            bad += not ok
            print("%-3s %s %4.1fs %s: %s" % (c.__name__, "ok  " if ok else "FAIL", time.time() - t, c.__doc__, txt),
                  flush=True)
    if "--mutants" in arg:
        for c in CHECKS:
            t = time.time()
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, FloatingPointError):
                caught = True
            bad += not caught
            print("%-3s %s %4.1fs" % (c.__name__, "caught" if caught else "NOT CAUGHT", time.time() - t), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
