#!/usr/bin/env python3
"""ONEHOLE-834: one hole of the bulk that both planes run into: is it steady, what happens when it is let go, and which
way does its energy go (items 828, 830 to 834).  Own code; numpy, scipy.  Page: ONEHOLE-834.md.

Units: hole's radius c = 1 when it weighs E, light speed 1 (a clock is 1), s = half a plane's push = 1.  R: size of the
ball, y = sqrt(R^2 - 1) ruler height over the face, T latitude.  x = R cos T: radius of the plane's own ball there.
Lines: 676's law, energy sqrt(x^4 + P^2) a length and solid angle; field b = P/x^2; P in c^2.  D: planes' distance, in c.
exact:    o1's and o2's law (thin light planes, one hole), o8's tube law, o14 (mirror), o15's antipodes
computed: o1 to o5 (still sheets, second change of energy, dents, kicks), o8 to o12 (sheets followed in time, round only)
estimate: o6, o7, o13, o15
READ:     c = 8.5e-18, 2.1e-16 m; ell = 0.667 nm, 10.607 um; write 4e19, 9e20 clocks; lines for b = 1 on a ball of c
          1.4e9, 5.4e7 (RING-828); a hole on one plane lives 7.9e27 m^2 clocks (WEIGHT-784); 4e27 grains of 1.03/c; 769's
          field 230 TeV, 0.121 TeV and its wave 5e-14, 3e-11 m at 4.2 (GAP-769); dark energy 0.5 (ell/D)^2 against 0.0022
          (OPEN-FIELDS-784); lines last a write up to b = 1.4, some clocks to 2.9, one clock to 4 (WIDTH-781)
assumed:  Einstein's law in the bulk; planes far off stay put; E itself doesn't push the planes as it goes; lines tear so
          that b stays under 2.9; what joins the planes in the middle at the stroke (each case is named)
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest, --mutants, or no argument for both.
"""
import math
import os
import sys
import time
from functools import lru_cache

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

PI = math.pi
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
EA = [PI**2 * e / c for c, e in SIZE]                               # E in s c^3
GN, CL, HB = 6.6743e-11, 299792458.0, 1.054571817e-34
MASS = [3 * PI * CL**2 * c * c / (8 * GN * e) for c, e in SIZE]      # 3 pi c^2/(8 G5), G5 = G ell
EJ = [m * CL**2 for m in MASS]
WRITE, LINES, TEAR = (4e19, 9e20), (1.4e9, 5.4e7), 2.9


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.0e"):
    return "; ".join(f % x for x in v)


# --------------------------------------------------------------------------------------------- the still sheet, outside
def bend(y, u, P):
    T, W = u
    R2, x4 = 1 + y * y, ((1 + y * y) * math.cos(T) ** 2) ** 2
    g, k, tt = 1 + R2 * W * W, 2 * x4 / (x4 + P * P), math.tan(T)
    A = 1 / y + y / R2 + k * (y / R2 - tt * W)
    return [W, y * W**3 - g * (g * k * tt / R2 + A * W)]


@lru_cache(maxsize=4000)
def still(T0, P, far=300.0):
    """height far off, the plane's pull on the hole, and the shape, for a sheet that meets the face at latitude T0"""
    x4, e = math.cos(T0) ** 4, 1e-3
    a = -x4 / (x4 + P * P) * math.tan(T0) / 2
    so = solve_ivp(bend, (e, far), [T0 + a * e * e, 2 * a * e], args=(P,), rtol=1e-10, atol=1e-13, dense_output=True,
                   method="DOP853")
    (T, W), R = so.y[:, -1], math.sqrt(1 + far * far)
    q = (R + far) / 2                                                # flat drawing, there one over distance is exact
    x, z = q * math.cos(T), q * math.sin(T)
    sl = (q / R * math.sin(T) + x * W) / (q / R * math.cos(T) - z * W)
    return z + x * sl, 4 * PI * x * x * sl, so.sol


@lru_cache(maxsize=4000)
def edge(P, D):
    """latitude of the edge for planes D apart, the shape that starts at the face's middle circle"""
    a = b = 0.02
    while 2 * still(b, P)[0] < D:
        a, b = b, b + 0.12
        if b > 1.5:
            raise ValueError("no still sheet")
    return brentq(lambda t: 2 * still(t, P)[0] - D, a, b, xtol=1e-7)


def deep(P, T, d=2e-3):
    """force that sends the hole back to the middle, for a unit along the depth"""
    a, b = still(T + d, P), still(T - d, P)
    return 2 * (a[1] - b[1]) / (a[0] - b[0])


def inside(T0, P, rc):
    """the same still law carried on inside the face, where R is a moment and no place"""
    x4 = math.cos(T0) ** 4
    a = -x4 / (x4 + P * P) * math.tan(T0) / 2

    def law(R, u):
        T, W = u
        A, Ap, x4 = R * R - 1, 2 * R, (R * math.cos(T)) ** 4
        g, k, tt = 1 + A * W * W, 2 * x4 / (x4 + P * P), math.tan(T)
        return [W, (-k * tt * g - W * (Ap + A * k * (1 / R - tt * W)) + A * W**3 * Ap / 2 / g) * g / A]
    R0 = 1 - 1e-3
    return solve_ivp(law, (R0, rc), [T0 + a * (R0 * R0 - 1), 2 * a * R0], rtol=1e-9, atol=1e-11, dense_output=True).sol


# ------------------------------------------------------------------------------- dents: second change of the energy
def quads(y, T, W, P, l, flip=1.0):
    """energy and inertia, second order, of a shift f in latitude and a shift a of the lines, both times one pattern"""
    L, R2 = l * (l + 1), 1 + y * y
    s, c, N = np.sin(T), np.cos(T), y / np.sqrt(R2)
    x4, g = (R2 * c * c) ** 2, 1 + R2 * W * W
    m2 = x4 + P * P
    w = N / (2 * m2**1.5 * np.sqrt(g))
    return (w * R2**2 * c * c * (L * m2 + (P * P * (6 * s * s - 2 * c * c) + 2 * x4 * (s * s - c * c)) * g * flip),
            w / g * R2 * m2**2, w * L * L * R2**2 * g * c**4, w * L * R2 * m2 * c * c,
            -4 * w * R2**3 * W * m2 * s * c**3, 4 * w * L * P * R2**2 * g * s * c**3, 2 * w * L * P * R2 * W * m2,
            w / N**2 * R2 * m2**2, w / N**2 * L * R2 * m2 * g * c * c)


def mats(T0, P, l, y=None, far=60.0, n=200, flip=1.0):
    y = np.sinh(np.linspace(0, math.asinh(2 * far), n + 1)) / 2 if y is None else y
    n, so = len(y) - 1, still(T0, P, y[-1])[2]
    m, d, N = (y[1:] + y[:-1]) / 2, np.diff(y), n + 1
    T, W = so(np.maximum(m, 1e-3))
    ff, f1, aa, a1, fg, fa, x, mf, ma = (v * d for v in quads(m, T, np.where(m < 1e-3, W * m / 1e-3, W), P, l, flip))
    K, M, i = np.zeros((2 * N, 2 * N)), np.zeros(2 * N), np.arange(n)
    v, D = (np.full(n, 0.5),) * 2, (-1 / d, 1 / d)
    for o, q, c, A, B in ((0, 0, ff, v, v), (0, 0, f1, D, D), (0, 0, fg, v, D), (N, N, aa, v, v), (N, N, a1, D, D),
                          (0, N, fa, v, v), (0, N, x, D, v), (0, N, x, v, D)):
        for j in (0, 1):
            for k in (0, 1):
                np.add.at(K, (o + i + j, q + i + k), c * A[j] * B[k])
                np.add.at(K, (q + i + k, o + i + j), c * A[j] * B[k])
    for j in (0, 1):
        np.add.at(M, i + j, mf)
        np.add.at(M, N + i + j, ma)
    return K, M


def falls(T0, P, l):
    """in how many ways does a dent of l lobes lower the energy, plane far off held"""
    K = mats(T0, P, l)[0]
    n = len(K) // 2
    keep = np.arange(n - 1) if l == 0 else np.delete(np.arange(2 * n), n - 1)
    A = K[np.ix_(keep, keep)]
    d = 1 / np.sqrt(np.abs(np.diag(A)))
    A = A * d[:, None] * d
    try:
        np.linalg.cholesky(A)
        return 0
    except np.linalg.LinAlgError:
        return int((np.linalg.eigvalsh(A) < 0).sum())


def ringing(T0, P, l, inner=-14.0, end=15.0, dx=0.1):
    """a dent of l lobes left to itself: its height near the face, over three clocks at a time"""
    x = np.arange(inner, 45, dx)
    q = np.array([brentq(lambda q: 1 + math.exp(q) + (q - math.log(2 + math.exp(q))) / 2 - v, -80, 10) for v in x])
    y = np.sqrt(np.exp(q) * (np.exp(q) + 2))
    K, M = mats(T0, P, l, y)
    n = len(x)
    if l == 0:
        K, M = K[:n, :n], M[:n]
    i = np.argsort(np.tile(np.arange(n), 2 if l else 1), kind="stable")
    band = [(k, np.diagonal(K[np.ix_(i, i)], k)) for k in range(-3, 4)]
    pos, u = np.argsort(i), np.concatenate([np.exp(-(((x - 2) / 0.7) ** 2)), 0 * x])[: len(M)][i]
    M, hold, v, rec, dt = M[i], pos[n - 1], 0 * u, [], dx / 2

    def pull(u):
        f = np.zeros_like(u)
        for k, c in band:
            if k >= 0:
                f[: len(c)] -= c * u[k:]
            else:
                f[-k:] -= c * u[: len(c)]
        f /= M
        f[hold] = 0
        return f
    a, j = pull(u), pos[np.argmin(abs(x - 1.5))]
    for k in range(int(end / dt)):
        v += dt / 2 * a
        u = u + dt * v
        a = pull(u)
        v += dt / 2 * a
        rec.append(abs(u[j]))
    k = int(3 / dt)
    return [max(rec[i * k:(i + 1) * k]) for i in range(int(end / 3))]


# ------------------------------------------------------------------------------------------------- the sheet in time
def flat(u):
    return 0 * u, 0 * u


class Moving:
    """a sheet as a string of energy mu = sqrt(x^4 + P^2) in ds2 = flat + H (dt - way n.dx)^2, H = m(t - way R)/R^2:
    way -1: a hole things fall into; way +1: a hole whose weight runs off outward.  Start: 'mirror' at the middle between
    the planes, 'axis' for a plane closed for itself, 'cut' inside a face"""

    def __init__(self, X, P, m=flat, way=1, start="mirror", h0=0.04, sign=1.0):
        self.P, self.m, self.way, self.kind, self.h0, self.sign, self.t = P, m, way, start, h0, sign, 0.0
        self.X, self.p = X, 0 * X
        self.nodes()
        self.p = self.rest()

    def weight(self, X):
        R = np.sqrt((X * X).sum(0))
        m, dm = self.m(self.t_ - self.way * R)
        return R, X / R, m / R**2, -2 * m / R**3 - self.way * dm / R**2

    def slope(self, A, odd):
        D = np.empty_like(A)
        D[:, 1:-1], D[:, -1] = (A[:, 2:] - A[:, :-2]) / 2, A[:, -1] - A[:, -2]
        if self.kind == "mirror":
            D[0, 0], D[1, 0] = 0, A[1, 1]
        elif self.kind == "axis":
            D[0, 0], D[1, 0] = (A[0, 1] + odd * A[0, 0]) / 2, (A[1, 1] - odd * A[1, 0]) / 2
        else:
            D[:, 0] = -1.5 * A[:, 0] + 2 * A[:, 1] - 0.5 * A[:, 2]
        return D

    def rest(self):
        """momentum of a sheet that keeps its place in this clock"""
        self.t_ = self.t
        R, n, H, _ = self.weight(self.X)
        D = self.slope(self.X, 1)
        L = np.sqrt((D * D).sum(0))
        M, g = np.stack([-D[1], D[0]]) / L, H / (1 + H)
        nm, a2 = (n * M).sum(0), 1 - g * (n * M).sum(0) ** 2
        w = -self.way * g * nm
        S = (self.X[0] ** 4 + self.P**2) * (L * L + H * (n * D).sum(0) ** 2)
        return w * np.sqrt(S / (a2 * np.maximum(a2 / (1 + H) - w * w, 1e-9))) * M

    def push(self, X, p, t):
        self.t_ = t
        R, n, H, HR = self.weight(X)
        D, P = self.slope(X, 1), self.P
        mu2, g, al = X[0] ** 4 + P**2, H / (1 + H), 1 / np.sqrt(1 + H)
        nd, q = (n * D).sum(0), (n * p).sum(0)
        L2 = (D * D).sum(0)
        S = L2 + H * nd**2
        e = np.sqrt(mu2 * S + (p * p).sum(0) - g * q * q)
        V = al * (p - g * q * n) / e + self.way * g * n
        Y, E, r = (X[:, 1:] + X[:, :-1]) / 2, X[:, 1:] - X[:, :-1], (p[:, 1:] + p[:, :-1]) / 2
        Q = (P[1:] + P[:-1]) / 2 if np.ndim(P) else P
        _, nh, Hh, _ = self.weight(Y)
        ne, m2 = (nh * E).sum(0), Y[0] ** 4 + Q**2
        eh = np.sqrt(m2 * ((E * E).sum(0) + Hh * ne**2) + (r * r).sum(0) - Hh / (1 + Hh) * (nh * r).sum(0) ** 2)
        J = m2 / np.sqrt(1 + Hh) * (E + Hh * ne * nh) / eh
        F = np.zeros_like(X)
        F[:, 1:-1] = J[:, 1:] - J[:, :-1]
        if self.kind == "mirror":
            F[0, 0] = 2 * J[0, 0]
        elif self.kind == "axis":
            F[:, 0] = J[:, 0]
        else:
            F[:, 0] = 2 * F[:, 1] - F[:, 2]
        dg, dal = HR / (1 + H) ** 2, -HR / 2 / (1 + H) ** 1.5
        turn = lambda A, An: (A - An * n) / R
        G = dal * n * e + self.way * (dg * n * q + g * turn(p, q))
        G = G + al / (2 * e) * (mu2 * (HR * n * nd**2 + 2 * H * nd * turn(D, nd)) - dg * n * q * q
                                - 2 * g * q * turn(p, q))
        G[0] += self.sign * al / (2 * e) * 4 * X[0] ** 3 * S
        F = F - G
        k = -(V * D).sum(0) / L2                                     # nodes stay put along the sheet
        V, dl = V + k * D, self.slope(k * p, 1)
        if self.kind == "mirror":
            V[1, 0], F[1, 0], dl[0, 0], dl[1, 0] = 0, 0, 0, 0
        F = F + dl
        V[:, -1], F[:, -1] = 0, 0
        return V, F

    def nodes(self):
        """lay the nodes anew, evenly near the middle, wider far off"""
        X, a = self.X, 4.0
        D = self.slope(X, 1)
        L = np.sqrt((D * D).sum(0))
        q = (self.p[1] * D[0] - self.p[0] * D[1]) / L / L / np.sqrt(X[0] ** 4 + self.P**2)
        l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(X)))]) + (X[0, 0] if self.kind == "axis" else 0)
        off, S = (0.5 if self.kind == "axis" else 0), math.asinh(l[-1] / a)
        n = int(S * a / self.h0)
        u = np.sinh((np.arange(n + 1) + off) / (n + off) * S) * a
        u[-1] = l[-1]

        def f(v, odd):
            if self.kind == "axis":
                return PchipInterpolator(np.concatenate([-l[1::-1], l]), np.concatenate([odd * v[1::-1], v]))(u)
            return PchipInterpolator(l, v)(u)
        self.X, end = np.stack([f(X[0], -1), f(X[1], 1)]), X[:, -1]
        self.X[:, -1] = end
        if np.ndim(self.P):
            self.P = np.maximum(f(self.P, 1), 0)
        if self.kind == "mirror":
            self.X[1, 0] = 0
        D = self.slope(self.X, 1)
        self.p = f(q, 1) * np.sqrt(self.X[0] ** 4 + self.P**2) * np.stack([-D[1], D[0]])
        self.p[:, -1] = 0
        if self.kind == "mirror":
            self.p[1, 0] = 0

    def go(self, k=4):
        for _ in range(k):
            X, p, t, d = self.X, self.p, self.t, 0.35 * self.h0
            a = self.push(X, p, t)
            b = self.push(X + d / 2 * a[0], p + d / 2 * a[1], t + d / 2)
            c = self.push(X + d / 2 * b[0], p + d / 2 * b[1], t + d / 2)
            e = self.push(X + d * c[0], p + d * c[1], t + d)
            self.X = X + d / 6 * (a[0] + 2 * b[0] + 2 * c[0] + e[0])
            self.p = p + d / 6 * (a[1] + 2 * b[1] + 2 * c[1] + e[1])
            for A in (self.X, self.p):
                A[:, 2:-2] -= 0.02 * (A[:, 4:] - 4 * A[:, 3:-1] + 6 * A[:, 2:-2] - 4 * A[:, 1:-3] + A[:, :-4])
            self.t += d
        self.nodes()

    def energy(self):
        D, r = np.diff(self.X), (self.p[:, 1:] + self.p[:, :-1]) / 2
        return np.sqrt((((self.X[0, 1:] + self.X[0, :-1]) / 2) ** 4 + self.P**2) * (D * D).sum(0) + (r * r).sum(0)).sum()

    def face(self):
        """where the sheet meets the face now: weight left, latitude, radius of the edge"""
        R = np.hypot(*self.X)
        g = R * R - self.m(self.t + R)[0]
        i = np.where((g[1:] > 0) & (g[:-1] <= 0))[0]
        if len(i) == 0:
            return None
        i, X = i[-1], self.X
        x, z = X[:, i] - g[i] / (g[i + 1] - g[i]) * (X[:, i + 1] - X[:, i])
        return x * x + z * z, math.degrees(math.atan2(z, x)), x


def drawn(T0, P, far, middle=None):
    """points of the still sheet from the face out, with a middle part put before it"""
    so, R = still(T0, P, far * 1.2)[2], 1 + 3 * np.sinh(np.linspace(0, math.asinh((far - 1) / 3), 1500))
    T = so(np.maximum(np.sqrt(np.maximum(R * R - 1, 0)), 1e-3))[0]
    X = np.stack([R * np.cos(T), R * np.sin(T)])
    if middle is None:
        return X
    C = np.concatenate([middle, X], 1)
    l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C)))])
    u = np.sinh(np.linspace(0, math.asinh(l[-1] / 2), 1200)) * 2     # round the corner off over some hundredths
    C = np.stack([np.interp(u, l, C[0]), np.interp(u, l, C[1])])
    for _ in range(40):
        C[:, 1:-1] = (C[:, :-2] + 2 * C[:, 1:-1] + C[:, 2:]) / 4
    return C


def let_go(P, D, join="edge", shell=0.0, speed=0.0, tear=True, end=12.0, h0=0.04, T0=None):
    """E gone at one stroke, the planes joined by a tube: 'face' along the old face, 'edge' straight, or a share of that
    width.  shell: E runs off as a round shell of light so thick; else it is gone everywhere at once"""
    T0 = T0 or edge(P, D)
    x0, z0, v = math.cos(T0), math.sin(T0), np.linspace(0, 1, 300)[:-1]
    w = x0 if join == "edge" else x0 * join if join != "face" else 0
    mid = np.stack([np.cos(v * T0), np.sin(v * T0)]) if join == "face" else np.stack([w + (x0 - w) * v * v, z0 * v])

    def m(u):
        q = np.clip((-1 - u) / shell, 0, 1)
        return q * q * (3 - 2 * q), -6 * q * (1 - q) / shell
    X = drawn(T0, P, end + 4, mid)
    X[1, 0] = 0
    s = Moving(X, P, m if shell else flat, 1, "mirror", h0)
    if speed:
        S = s.slope(s.X, 1)
        L = np.sqrt((S * S).sum(0))
        q = speed * np.sqrt(np.clip(1 - s.X[1] / z0, 0, 1)) * (s.X[0] < 1.05)
        s.p = np.sqrt(s.X[0] ** 4 + P * P) * q / np.sqrt(1 - q * q) * np.stack([-S[1], S[0]])
        s.p[1, 0] = 0
    E0, top, old = s.energy(), 0, (0, 0)
    while s.t < end:
        s.go()
        x = s.X[0].min()
        top = max(top, s.P / x**2)
        if tear and s.P / x**2 > TEAR:
            s.P = TEAR * x * x
        pace, old = (x - old[1]) / (s.t - old[0]), (s.t, x)
        if not x > 0.12 or x > 3:
            break
    return ("opens" if x > 3 else "shuts" if x < 0.12 else "stands"), s.t, top, pace, s.energy() / E0 - 1, s.P / P


def fade(P, D, Tf, tear=TEAR, h0=0.03, last=0.03, rc=0.16):
    """E let go over Tf clocks; the sheet outside and a little inside the shrinking face"""
    T0 = edge(P, D)
    r = np.linspace(rc, 0.998, 300)
    T = inside(T0, P, rc)(r)[0]
    s = Moving(np.concatenate([np.stack([r * np.cos(T), r * np.sin(T)]), drawn(T0, P, 22.0)], 1), P, way=-1, start="cut",
               h0=h0)

    def m(v):
        w = np.clip((v - 1.5) / Tf, 0, 1)
        return 1 - (1 - last) * w, -(1 - last) / Tf * ((w > 0) & (w < 1))
    s.m = m
    s.p, first, seen = s.rest(), None, []
    while s.t < Tf + 0.5:
        s.go(1)
        f = s.face()
        if f is None or not np.isfinite(f[2]):
            break
        got = f
        seen.append((f[0], s.P / f[2] ** 2))
        if s.P / f[2] ** 2 > tear:
            first, s.P = first or f[0], tear * f[2] ** 2
        if f[2] < 0.065 or f[1] > 78:
            return "off", s.t, got[0], got[1], s.P / P, first, seen
    return "on", s.t, got[0], got[1], s.P / P, first, seen


def kick(P, T0, deg, end, h0=0.04, count=None):
    """the edge moved by some degrees, and where it is afterwards"""
    r, X = np.linspace(0.75, 0.998, 200), drawn(T0, P, end + 6)
    R, T = np.concatenate([r, np.hypot(*X)]), np.concatenate([inside(T0, P, 0.75)(r)[0], np.arctan2(X[1], X[0])])
    T = T + math.radians(deg) * np.exp(-np.maximum(R - 1, 0) / 0.7)
    s = Moving(np.stack([R * np.cos(T), R * np.sin(T)]), count or P, lambda v: (np.ones_like(v), 0 * v), -1, "cut", h0)
    rec = []
    while s.t < end:
        s.go()
        rec.append((s.t, s.face()[1] - math.degrees(T0)))
    return np.array(rec)


def alone(P, D, shape, spread=True, end=8.0, sign=1.0):
    """each plane closed for itself, by a 'flat' skin or a 'finger' down to the middle; its lines end on poles spread
    over the spot and tied to it, or all in one point"""
    T0 = edge(P, D)
    x0, z0, r = math.cos(T0), math.sin(T0), (np.arange(300) + 0.5) / 300
    z = 0 * r + z0 if shape == "flat" else 0.05 + (z0 - 0.05) * np.sqrt((r * r + 0.03) / 1.03)
    X = drawn(T0, P, end + 5, np.stack([x0 * r, z]))
    s = Moving(X, np.minimum(P, 1.4 * X[0] ** 2) if spread else P, start="axis", sign=sign)
    low = 9.0
    while s.t < end:
        s.go()
        low = min(low, s.X[1].min())
        if not np.isfinite(low) or low < -1:
            break
    return low, float(abs(s.X[1][s.X[0] < 4] - D / 2).max())


# ------------------------------------------------------------------------------------------------------- the checks
SHAPES = ((0.7, 2.0), (0.85, 1.6), (1.0, 1.6), (1.0, 1.2), (1.2, 1.2), (1.35, 0.8))


def o1(mut=False):
    """the still sheet by one road stays still by the other; 792's numbers"""
    T0, P = edge(1.0, 1.6), 1.0
    r = kick(P, T0, 0.0, 10.0, count=1.0 if not mut else 1.15)
    top = [(p, *still(math.acos(math.sqrt(p / 1.4)), p)[:2]) for p in (0.5, 0.6, 0.8, 1.0, 1.2)]
    D, F = max(2 * q[1] for q in top), [q[2] for q in top[1:]]
    ok = abs(r[:, 1]).max() < 0.1 and near(D, 2.01, 0.01) and near(min(F), 0.7, 0.03) and near(max(F), 2.37, 0.02)
    return ok, "left to itself for 10 clocks the edge moves by %.3f degrees; planes at most %.2f c apart with " \
        "field 1.4 " \
        "at the face, the planes draw with %.1f to %.1f s c^2 (792: 2.01; 0.7 to 2.4)" % (
            abs(r[:, 1]).max(), D, min(F), max(F))


def o2(mut=False):
    """hold along the depth, at full weight and full bend"""
    rows = {}
    for P in (0.6, 0.7, 0.85, 1.0, 1.2, 1.35):
        for D in (0.5, 0.8, 1.2, 1.6, 2.0):
            T = edge(P if not mut else 0.3, D)
            if P / math.cos(T) ** 2 < 1.46:
                rows[P, D] = deep(P if not mut else 0.3, T)
    least = [brentq(lambda P: deep(P, edge(P, D)), 0.45, 0.7, xtol=2e-3) for D in (1.0, 1.2, 1.6, 1.8, 2.0)]
    swing = [2 * PI * math.sqrt(e / 3.0) for e in EA]
    ok = min(rows.values()) > 0 and near(max(least), 0.59, 0.01) and near(least[-1], 0.539, 0.01)
    t = "; ".join("P %.2f: %s" % (p, ", " \
        "".join("%.1f" % rows[p, d] for d in (0.5, 0.8, 1.2, 1.6, 2.0) if (p, d) in rows))
                  for p in (0.6, 0.7, 0.85, 1.0, 1.2, 1.35))
    return ok, "hold, s c, at D 0.5, 0.8, 1.2, 1.6, 2.0 (as far as the field at the face stays under 1.45): %s. " \
        "Least " \
        "lines at D 1.0, 1.2, 1.6, 1.8, 2.0: %s c^2.  One swing: %s clocks" % (
            t, ", ".join("%.2f" % v for v in least), two(swing))


def o3(mut=False):
    """dents of 0 to 5 lobes: the second change of the energy, against a direct sum, and its sign"""
    y, T, W, P, l = 0.8, 0.6, -0.2, 0.9, 2
    t, wt = np.polynomial.legendre.leggauss(40)
    Y, Yt = math.sqrt(5) * (3 * t * t - 1) / 2, -math.sqrt(5) * 3 * t * np.sqrt(1 - t * t)
    R, f, fy, a, ay = math.sqrt(1 + y * y), 0.7, -0.4, 0.5, 0.3

    def dens(e):                                                     # sqrt(det of the sheet + lines), over the ball
        X, dy, dq = R * np.cos(T + e * f * Y), W + e * fy * Y, e * f * Yt
        h = np.array([[1 + R * R * dy**2, R * R * dy * dq], [R * R * dy * dq, X**2 + R * R * dq**2]])
        B = np.array([P + e * 6 * a * Y, e * ay * Yt])               # along the sheet, and across; no line ends
        det = (h[0, 0] * h[1, 1] - h[0, 1] ** 2) * X**2
        full = det + h[0, 0] * B[0] ** 2 + 2 * h[0, 1] * B[0] * B[1] + h[1, 1] * B[1] ** 2
        return y / R * float((wt / 2 * np.sqrt(full)).sum())
    k = quads(y, T, W, P, l, 1.0 if not mut else -1.0)
    form = float(np.dot(k[:7], (f * f, fy**2, a * a, ay**2, f * fy, f * a, fy * a + f * ay)))
    e = 1e-3
    direct = (dens(e) + dens(-e) - 2 * dens(0)) / e / e / 2
    n = [sum(falls(edge(P, D), P, l) for l in range(6)) for P, D in SHAPES + ((0.6, 1.9), (1.35, 0.5))]
    bad = [falls(math.radians(70), 0.03, l) for l in range(4)]
    return near(form, direct, 1e-5) and not any(n) and bad == [1, 0, 0, 0], \
        "form %.6f, direct sum %.6f.  Ways of falling, 0 to 5 lobes, eight shapes: %s.  Few lines (0.03) and a high " \
        "edge (70 degrees): %s, the round one" % (form, direct, n, bad)


def o4(mut=False):
    """how fast a dent dies"""
    out = [ringing(edge(1.0, 1.6), 1.0, l, -14.0 if not mut else -1.0) for l in range(6)]
    left = [r[-1] / r[0] for r in out]
    return max(left) < 0.1 and all(r[-1] < r[1] for r in out) and left[2] < 0.08, \
        "height left after 12 to 15 clocks, for 0 to 5 lobes: %s; the face swallows them" % ", " \
        "".join("%.3f" % v for v in left)


def o5(mut=False):
    """the edge on the face: moved, does it come back?"""
    rows = [kick(P, edge(P, D), d, 12.0) for P, D, d in ((1.0, 1.6, 8.0), (0.6, 1.9, -8.0), (1.2, 1.2, 8.0))]
    out = kick(0.03, math.radians(70), 1.0, 25.0)
    if mut:
        rows[0] = out
    ok = all(abs(r[-1, 1]) < 0.3 for r in rows) and out[-1, 1] > 5
    turn = [float(r[np.argmax(np.sign(r[:, 1]) != np.sign(r[0, 1])), 0]) for r in rows[:3]]
    return ok, "moved by 8 degrees it is back after %s clocks, swings over by %.1f and is still (%.2f) after " \
        "12.  With few " \
        "lines and a high edge 1 degree grows to %.0f" % (
            ", ".join("%.1f" % v for v in turn), max(abs(r[r[:, 0] > 3][:, 1]).max() for r in rows),
            max(abs(r[-1, 1]) for r in rows), out[-1, 1])


def o6(mut=False):
    """sideways: free; what moves it, and how soft a hold would do"""
    hbar = [4e27 * 1.03 / m for m in (1.0, 1.0)]                     # E in hbar a clock
    t = [w * c / CL for w, (c, _) in zip(WRITE, SIZE)]
    fall = [9.81 * q * q / 2 / c for q, (c, _) in zip(t, SIZE)]
    lost = [w / 7.9e27 for w in WRITE]                               # on two planes E lives half of 7.9e27 clocks
    n = [f * h / 0.43 for f, h in zip(lost, hbar)]                   # grains of its own glow, 0.43 hbar a clock each
    kickv = [(math.sqrt(k) if not mut else k) * 0.43 / h for k, h in zip(n, hbar)]
    off = [v * w / math.sqrt(3) for v, w in zip(kickv, WRITE)]
    own = [math.sqrt(4e27) * 1.03 / h * w / math.sqrt(3) for h, w in zip(hbar, WRITE)]     # the README's own grains
    soft = [e * (v / 0.141) ** 2 for e, v in zip(EA, kickv)]
    one = [e / w / 0.1 for e, w in zip(EA, WRITE)]
    flux = [0.7 * k * 4.135667696e-15 for k in LINES]
    grip = [f / (4e-7 * PI) for f in flux]                           # newton a tesla
    bear = [m * 9.81 / g for m, g in zip(MASS, grip)]
    shell = [(8 * PI * 0.49 / k) ** (1 / 3) * c for k, (c, _) in zip(soft, SIZE)]
    ok = near(off[0], 17, 0.1) and near(off[1], 1.7e3, 0.1) and near(one[0], 2e-10, 0.1) and near(one[1], 5.5e-9, 0.05)
    ok = ok and near(own[0] * 8.5e-18, 2.7e-12, 0.3)
    return ok and near(MASS[0], 172, 0.02) and near(MASS[1], 6.8, 0.04), \
        "weighs %s kg.  In the shortest write (%s s): let fall, off by %s c; by the kicks of its own glow, %s " \
        "c, by the README's " \
        "own 4e27 grains if they come in evenly from all round, %s c.  To stay " \
        "within 0.1 c: %s s c against the glow, %s if all of E's push came from one side.  Even lines on our " \
        "plane pull its " \
        "pole with %s N a tesla; %s T bear its weight.  Frozen lines round it give the first at %s m" % (
            two(MASS, "%.1f"), two(t), two(fall), two(off, "%.2g"), two(own), two(soft), two(one),
            two(grip, "%.2f"), two(bear, "%.0f"), two(shell))


def o7(mut=False):
    """769's field at 1.2 to 2.0 c"""
    V0 = ((3.9e12) ** 5, (11.8e9) ** 5)                              # its height for one need, eV^5 (READ)
    size = lambda D: [(D * c / 1.973269804e-7 * math.sqrt(2 * v) / 2) ** (2 / 3 if not mut else 1 / 2)
                      for v, (c, _) in zip(V0, SIZE)]
    at, read = size(4.2), (230e12, 121e9)
    ok = all(near(a, r, 0.12) for a, r in zip(at, read))
    dark = lambda D: [0.5 * (e / D / c) ** 2 / 0.0022 for c, e in SIZE]
    wave = [w * math.sqrt(1.6 / 4.2) for w in (5e-14, 3e-11)]
    dimple = [still(edge(1.0, 1.6), 1.0)[1] / (4 * PI) * 2 * c / w for w, (c, _) in zip(wave, SIZE)]
    return ok, "size of its value at 4.2 c %s TeV (READ 230; 0.121), at 1.2 c %s, at 2 c %s; its wave reaches " \
        "%s m at 1.6; " \
        "the hole's draw changes the distance far off by %s c; dark energy's height %s times ours at 1.6 c (%s " \
        "at 4.2)" % (
            two([v / 1e12 for v in at], "%.3g"), two([v / 1e12 for v in size(1.2)], "%.2g"),
            two([v / 1e12 for v in size(2.0)], "%.2g"), two(wave), two(dimple), two(dark(1.6)), two(dark(4.2)))


def o8(mut=False):
    """empty tubes: which gap over the root of the lines lets one stand; what one hole's shapes have"""
    gap = lambda b: 4 * quad(lambda u: u * math.sqrt(1 + (b * b if not mut else b)) / math.sqrt((1 + u * u) ** 4 - 1), 0,
                             np.inf)[0] / math.sqrt(b)
    least = min(gap(b) for b in np.linspace(0.7, 1.4, 71))
    ours = []
    for b in (1.4, 2.0, 2.9):
        P = brentq(lambda P: deep(P, math.acos(math.sqrt(P / b))), 0.25, 0.8, xtol=1e-4)
        ours.append((P, 2 * still(math.acos(math.sqrt(P / b)), P)[0] / math.sqrt(P)))
    asks = [np.interp(v, [q[1] for q in ours] + [5.24], [1.4, 2.0, 2.9, 4.0]) for v in (least, gap(2.9))]
    ok = near(least, 3.71, 0.002) and near(gap(2.9), 4.72, 0.002) and near(ours[0][1], 2.74, 0.01) and ours[2][1] < 4.72
    return ok, "a tube stands from %.2f up; at %.2f its lines are at 2.9.  One hole, held midway, at most %.2f, " \
        "%.2f, %.2f " \
        "with fields to 1.4, 2.0, 2.9 at its face: for a tube that stands %.1f, for one that shuts %.1f, all " \
        "the write " \
        "long" % (least, gap(2.9), *(q[1] for q in ours), *asks)


def o9(mut=False):
    """E gone at one stroke, the planes joined by a whole tube at rest"""
    u = np.linspace(0, 1, 4001) * 3.2
    h = (u[1:] + u[:-1]) / 2
    z = np.concatenate([[0], np.cumsum(2 * h / np.sqrt((1 + h**2) ** 4 - 1) * np.diff(u))])
    s = Moving(np.stack([(1 + u * u) * 1.0, z]), 1e-9, h0=0.04)
    s.X[0] *= 1 + 1e-3 * np.exp(-(s.X[1] / 0.5) ** 2)
    rec = []
    while s.t < 4:
        s.go(2)
        rec.append((s.t, math.log(abs(s.X[0, 0] - 1))))
    g = np.diff(np.interp([3, 3.8], *np.array(rec).T))[0] / 0.8
    rows = [let_go(P, D, "edge") for P, D in SHAPES] + [let_go(P, D, 0.8, shell=0.4) for P, D in SHAPES[:4]]
    if mut:
        rows.append(let_go(0.27, None, "edge", T0=math.acos(math.sqrt(0.27 / 4.0))))
    ok = near(g, 1.143, 0.03) and all(r[0] == "opens" and abs(r[4]) < 3e-3 for r in rows)
    return ok, "bare tube grows by %.2f a clock (record 1.14); energy kept to %.0e.  All ten starts %s: three " \
        "radii wide " \
        "after %.1f to %.1f clocks, then at %.2f to %.2f of light's speed; gone everywhere at once or as a " \
        "shell, alike" % (
            g, max(abs(r[4]) for r in rows), rows[0][0], min(r[1] for r in rows), max(r[1] for r in rows),
            min(r[3] for r in rows), max(r[3] for r in rows))


def o10(mut=False):
    """the same with the middle along the old face, or falling in"""
    tear = not mut
    corner = [(P, D, let_go(P, D, "face", tear=tear))
              for P, D in ((0.6, 1.8), (0.6, 2.0), (0.65, 2.0), (0.8, 2.0), (0.8, 1.6))]
    fall = []
    for P, D in ((0.7, 2.0), (1.0, 1.6), (1.2, 1.2)):
        T0, lo, hi = edge(P, D), 0.0, 0.99
        for _ in range(4):
            m = (lo + hi) / 2
            lo, hi = (lo, m) if let_go(P, D, "edge", speed=m, T0=T0, tear=tear)[0] == "shuts" else (m, hi)
        fall.append(hi)
    ok = near(fall[0], 0.34, 0.15) and near(fall[1], 0.8, 0.1)
    ok = ok and [c[2][0] for c in corner] == ["shuts"] * 3 + ["opens"] * 2
    return ok, "tube along the old face: %s.  Straight tube whose middle falls in: shuts from %.2f, %.2f, %.2f " \
        "of light's " \
        "speed on (P, D: 0.7, 2.0; 1.0, 1.6; 1.2, 1.2)" % (
            "; ".join("P %.2f, D %.1f %s after %.1f" % (P, D, r[0], r[1]) for P, D, r in corner), *fall)


def o11(mut=False):
    """E let go over some clocks: the lines crowd at the face and tear, and the planes come off"""
    tear = TEAR if not mut else 1e9
    rows = [(P, D, Tf, fade(P, D, Tf, tear)) for P, D, Tf in ((0.7, 2.0, 4.0), (0.7, 2.0, 10.0), (1.0, 1.6, 10.0),
                                                             (1.2, 1.2, 10.0), (1.2, 1.2, 20.0), (0.7, 2.0, 40.0))]
    wide = [max(2 * still(math.acos(math.sqrt(p / b)), p)[0] for p in np.linspace(0.3, 1.3, 21))
            for b in (1.4, 2.0, 2.9)]
    crowd = [float(np.interp(-0.64, *zip(*((-m, b) for m, b in r[3][6])))) for r in rows]
    ok = [r[3][0] for r in rows] == ["on", "off", "off", "on", "off", "off"] and all(0.42 < r[3][5] < 0.52 for r in rows)
    slow = "; ".join(", ".join("%.2f" % (D / w) ** 2 for D in (2.0, 1.6, 1.2, 0.8, 0.5)) for w in wide)
    return ok and max(crowd) < 2.6 and near(wide[0], 2.01, 0.01), "; ".join(
        "P %.1f, D %.1f, over %g clocks: %s, %.2f E left, edge at %.0f, lines left %.2f, field 2.9 from %.2f E on"
        % (*r[:3], *(r[3][i] for i in (0, 2, 3, 4)), r[3][5] or 0) for r in rows) + ".  Field at 0.64 E: " + ", ".join(
            "%.1f" % c for c in crowd) + ".  Very slowly: no still sheet reaches a hole of less than so much E, " \
            "D 2.0, 1.6, " \
        "1.2, 0.8, 0.5, with fields to 1.4; 2.0; 2.9: " + slow


def o12(mut=False):
    """inside the face the lines are broken by the known law; then each plane closes for itself"""
    out, sg = [], 1.0 if not mut else -1.0
    for P, D in ((0.7, 2.0), (1.0, 1.6), (1.2, 1.2)):
        r = np.linspace(0.998, 0.4, 300)
        x = r * np.cos(inside(edge(P, D), P, 0.4)(r)[0])
        R = float(np.interp(TEAR, P / x**2, r))
        out.append((R, math.sqrt(1 - R * R)))
    ends = [alone(P, D, k, sign=sg) for P, D, k in ((0.7, 2.0, "flat"), (0.7, 2.0, "finger"), (1.0, 1.6, "flat"),
                                                    (1.2, 1.2, "flat"))]
    point = [alone(P, D, "finger", False, sign=sg)[0] for P, D in ((0.7, 2.0), (1.0, 1.6), (1.2, 1.2))]
    ok = all(0.68 < R < 0.78 for R, _ in out) and all(low > 0.05 and off < 0.02 for low, off in ends)
    return ok and point[0] > 0 > point[2], \
        "inside, the field passes 2.9 at a size of %s c, at most %.2f clocks after the face.  Closed for " \
        "itself, poles " \
        "spread over the spot: flat again within %.3f c after 8 clocks, never nearer to the middle than %.2f c. " \
        " All poles " \
        "in one point: the tip swings on, and comes to %s c over the middle (D 2.0, 1.6, 1.2): under nought the " \
        "two meet" % (
            ", ".join("%.2f" % R for R, _ in out), max(t for _, t in out), max(o for _, o in ends),
            min(q[0] for q in ends),
            ", ".join("%.2f" % v for v in point))


def o13(mut=False):
    """what is left of each plane's magnetic charges"""
    unit = [j / e for j, e in zip(EJ, EA)]                           # s c^3 in J
    core = quad(lambda x: math.sqrt(x**4 + 1) - x * x, 0, 60)[0] + 0.5 / 60
    P = 0.7
    n = [P * k for k in LINES]
    field = [4 * PI * core * P ** (1.5 if not mut else 1.0) * u for u in unit]
    direct = quad(lambda x: math.sqrt(x**4 + P * P) - x * x, 0, 60)[0] + P * P / 120
    pole = [k * t * 1.602176634e-7 for k, t in zip(n, (51700, 410))]
    ok = near(field[0], 4 * PI * direct * unit[0], 1e-6) and near(unit[0], 2e10, 0.02)
    return ok, "P 0.7: %s lines, so as many poles of one sign on our plane, of the other on theirs; their field " \
        "%s J a side, " \
        "%s E, their rest energy %s J" % (
            two(n, "%.1e"), two(field, "%.1e"), two([f / j for f, j in zip(field, EJ)]), two(pole))


def o14(mut=False):
    """a thing that is its own mirror gives half to each side: as a mean, exactly; one time, anything"""
    rng = np.random.default_rng(3)
    n = 30
    S = np.eye(2 * n)[np.r_[n:2 * n, 0:n]]                           # swaps our side and theirs
    H = rng.normal(size=(2 * n, 2 * n))
    H = H + H.T
    H = (H + S @ H @ S) / 2 + (np.diag(np.r_[np.zeros(n), np.ones(n)]) * 5 if mut else 0)
    e, U = np.linalg.eigh(H)
    v = np.r_[rng.normal(size=n), np.zeros(n)]
    v = (v + S @ v) / np.linalg.norm(v + S @ v)
    side = np.diag(np.r_[-np.ones(n), np.ones(n)])                   # +1 all at n, -1 all at ours
    w = U @ (np.exp(-1j * 7.3 * e) * (U.T @ v))
    mean, square = (float((w.conj() @ A @ w).real) for A in (side, side @ side))
    c = np.array([1, 1]) / math.sqrt(2)                              # 'all to n' and 'all to ours' at once
    # a magnet's lines in a mirror across them: B turns as a turning does: along the mirror's normal it stays
    M = np.diag([1, 1, -1])
    B = np.linalg.det(M) * M @ np.array([0, 0, 1.0])
    hand = np.linalg.det(M)
    T = 0.61
    anti = -np.array([math.cos(T), 0, 0, math.sin(T)])
    ok = abs(mean) < 1e-12 and near(square, 1, 1e-12) and abs(c @ np.diag([1, -1]) @ c) < 1e-12
    ok = ok and B[2] == 1 and hand == -1
    return ok and near(anti[3], -math.sin(T), 1e-12), \
        "any law that is its own mirror, any time: mean to n less mean to us %.0e.  But 'all to n' and 'all to " \
        "us' at once " \
        "has the same mean, nought.  The lines' direction through the middle is its own mirror; a hand (%.0f) " \
        "and a pole's " \
        "sign aren't.  The point opposite our edge (%.2f up) lies on theirs " \
        "(%.2f)" % (abs(mean), hand, math.sin(T), anti[3])


def o15(mut=False):
    """E as one-handed charge on the lines, all to n: how long at the least; and what the two sides read"""
    P, b, whole = 0.7, 1.4, 4e27 * 1.03                              # E in hbar a clock
    top = [math.sqrt(k * b) for k in LINES]                          # colour where the next level opens: sqrt(2 e B)
    lane = [w * w / (4 * PI) if not mut else w / (4 * PI) for w in top]
    clocks = [whole / (12 * k * P * q) for k, q in zip(LINES, lane)]
    x = np.linspace(0, top[0], 200001)
    direct = float(((x[1:] + x[:-1]) / 2 * np.diff(x)).sum() / (2 * PI))
    share = [t / w for t, w in zip(clocks, WRITE)]
    read = [2 * 1.6 * c / e for c, e in SIZE]
    part = 1.6 / math.sqrt(P), 3.71 * math.sqrt(P)
    ok = near(lane[0], direct, 1e-6) and 1e9 < clocks[0] < 1e10
    return ok, "at the least %s clocks, %s s, %s of the write (12 lanes a line, filled to where the lines stop " \
        "steering).  " \
        "The tube must stand that long: planes %.1f c apart, not 1.6 (P 0.7).  A far scale reads E from both " \
        "planes alike " \
        "to %s, wherever it goes.  E is %s times what one plane's push bears in a clock" % (
            two(clocks), two([t * c / CL for t, (c, _) in zip(clocks, SIZE)]), two(share), part[1],
                                     two(read), two(EA))


CHECKS = [(f.__name__, f) for f in (o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11, o12, o13, o14, o15)]


def run(mut):
    bad, t0 = 0, time.time()
    for name, f in CHECKS:
        t1 = time.time()
        try:
            ok, note = f(mut)
        except Exception as x:                                       # a crash is no pass, and for a broken copy no catch
            ok, note = mut, "crashed: %r" % x
        good = bool(ok) != mut
        bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if good else "BAD")
        print("%-4s%s (%.1f s) %s" % (name, word, time.time() - t1, "" if mut and good else note), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "broken copies caught" if mut else "checks pass",
                                   time.time() - t0))
    return bad


if __name__ == "__main__":
    both = not {"--selftest", "--mutants"} & set(sys.argv)
    n = run(False) if both or "--selftest" in sys.argv else 0
    n += run(True) if both or "--mutants" in sys.argv else 0
    sys.exit(1 if n else 0)
