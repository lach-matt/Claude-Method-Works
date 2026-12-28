#!/usr/bin/env python3
"""CHECK-ONEHOLE-834: second reader of ONEHOLE-834 (one hole, both planes run into it: steady? let go?).  Own code, own
road; nothing of onehole_834.py is imported.  Page: CHECK-ONEHOLE-834.md.  numpy, scipy.

Units: hole's radius c = 1 when it weighs E, light speed 1 (a clock is 1), s = half a plane's push = 1.  R size, T
latitude, x = R cos T.  A plane costs mu = sqrt(x^4 + P^2) a length and solid angle (676's lines, P in c^2; crowding
b = P/x^2).
e: energy a length and solid angle of what runs out along a plane at light's speed (E's own stream).  D planes' distance.
exact:    k2's laws (thin plane + stream at light's speed: waves run at 1 and (e - mu)/(e + mu); share left after a
          bend by an angle: 1/(cos^2(half) + (e/mu) sin^2(half))), k10's hand, k11's sums on READ numbers
computed: k1, k4 to k9, k12, k13          estimate: k3, k14
READ:     c = 8.5e-18, 2.1e-16 m; ell 0.667 nm, 10.607 um; write 4e19, 9e20 clocks; lines 1.4e9, 5.4e7 for b = 1; a
          hole's life 7.9e27 m^2 clocks; a glow quantum 0.43 hbar a clock; E = 4.1e27 hbar a clock; crowding that lasts T
          clocks: 2.14, 1.94 (2e9, 2e12), 1.60, 1.55 (a write), 2.9 some clocks (record's rule, ONEWAY-775 c5, run)
assumed:  Einstein's law in the bulk; planes far off stay put; after the stroke the space is flat; light leaves from the
          face's edge; a round hole's weight stands in for E's own while it goes; lines tear so that b stays under 2.9
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest, --mutants, or no argument for both."""
import math
import os
import sys
import time
import warnings
from functools import lru_cache

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial import legendre as Le
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq

warnings.filterwarnings("ignore")
PI = math.pi
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
EA = [PI**2 * v / c for c, v in SIZE]                                # E in s c^3
CL, WRITE, LINES = 299792458.0, (4e19, 9e20), (1.4e9, 5.4e7)
near = lambda a, b, t: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
two = lambda v, f="%.0e": "; ".join(f % q for q in v)


# ------------------------------------------------------------------------------ still planes, with a stream on them
@lru_cache(maxsize=9000)
def still(T0, P, e=0.0, far=400.0, dense=False):
    """still plane started where nothing runs back inward: mu F = e (the face if e = 0); F = 1 - 1/R^2.
    From W = mu S - e (S - 1)/F, S^2 = 1 + F R^2 T'^2.  Gives height and pull far off, latitude at the face"""
    mu = lambda x: math.sqrt(x**4 + P * P)
    Rs = 1.0 if e == 0 else brentq(lambda R: mu(R * math.cos(T0)) * (1 - 1 / R**2) - e, 1.0, 1e4)
    x, F = Rs * math.cos(T0), 1 - 1 / Rs**2
    m, push = mu(x), -2 * x**3 * Rs * math.sin(T0) / mu(x)
    a, b = 2 * m / Rs**3 + F * 2 * x**3 / m * math.cos(T0), F * 2 * x**3 / m * Rs * math.sin(T0)
    qa, qb = b * Rs**2 + F * Rs**2 * push, -a * Rs**2
    t = 2 * push / (-qb + math.sqrt(qb * qb - 4 * qa * push))
    dA = math.sqrt(1 + F * Rs**2 * t * t) * push

    def law(R, u):
        T, A = u
        F, x = 1 - 1 / R**2, R * math.cos(T)
        m = mu(x)
        G = m * F - e
        tp = math.copysign(1, G) * A / (R * math.sqrt(max(G * G * R * R - A * A * F, 1e-300)))
        return [tp, -2 * x**3 * R * math.sin(T) / m * math.sqrt(1 + F * R * R * tp * tp)]
    d = 1e-4 * Rs
    so = solve_ivp(law, (Rs + d, far), [T0 + t * d, dA * d], rtol=1e-9, atol=1e-12, method="DOP853", dense_output=dense)
    face = T0
    if e:
        d = 1e-4 * (Rs - 1)
        face = solve_ivp(law, (Rs - d, 1.0), [T0 - t * d, -dA * d], rtol=1e-9, atol=1e-12, method="DOP853").y[0, -1]
    (T, A), R = so.y[:, -1], so.t[-1]
    tp, w = law(R, (T, A))[0], math.sqrt(R * R - 1)
    q, qp = (R + w) / 2, (1 + R / w) / 2                             # flat drawing, there one over distance is exact
    x, z = q * math.cos(T), q * math.sin(T)
    sl = (qp * math.sin(T) + q * math.cos(T) * tp) / (qp * math.cos(T) - q * math.sin(T) * tp)
    return z + x * sl, 4 * PI * x * x * sl, face, so.sol, t


@lru_cache(maxsize=500)
def edge(P, D, e=0.0):
    return brentq(lambda t: 2 * still(t, P, e)[0] - D, 0.02, 0.95, xtol=1e-7)


@lru_cache(maxsize=60)
def reach(b, e=0.0):
    """planes' greatest distance on a hole of radius 1 whose lines are crowded to b at the edge"""
    best = 0
    for T in np.linspace(0.78, 0.96, 10):
        P = b * math.cos(T) ** 2
        for _ in range(4 if e else 0):
            P = b * math.cos(still(T, P, e)[2]) ** 2
        best = max(best, 2 * still(T, P, e)[0])
    return best


# --------------------------------------------------------------------- a plane in time, flat space, with a stream on it
class Plane:
    """normal shift w, curve (x, z), stream q a node.  mirror: the first node is the tube's middle; else it is held"""

    def __init__(self, x, z, mu2, ds=0.02, light=None, mirror=True, calm=0.03, even=False):
        self.x, self.z, self.w, self.q, self.t = x, z, 0 * x, 0 * x, 0.0
        self.mu2, self.ds, self.mirror, self.calm, self.even = mu2, ds, mirror, calm, even
        self.lay(True)
        if light is not None:
            self.q = light(self.arc()) * np.hypot(self.d(self.x, 0), self.d(self.z, 1))

    def arc(self):
        return np.concatenate([[0], np.cumsum(np.hypot(np.diff(self.x), np.diff(self.z)))])

    def ext(self, a, odd):
        s = -1.0 if odd else 1.0
        head = [s * a[2], s * a[1]] if self.mirror else [3 * a[0] - 2 * a[1], 2 * a[0] - a[1]]
        return np.concatenate([head, a, [2 * a[-1] - a[-2], 3 * a[-1] - 2 * a[-2]]])

    def d(self, a, odd):
        b = self.ext(a, odd)
        return (b[:-4] - 8 * b[1:-3] + 8 * b[3:-1] - b[4:]) / 12

    def lay(self, first=False):
        L = self.arc()
        S = math.asinh(L[-1] / 6)
        u = np.linspace(0, L[-1], int(L[-1] / self.ds) + 1) if self.even else 6 * np.sinh(
            np.linspace(0, 1, int(S * 6 / self.ds) + 1) * S)
        u[-1] = L[-1]
        f = (lambda v: np.interp(u, L, v)) if first else (lambda v: CubicSpline(L, v)(u))
        cut = lambda y: np.concatenate([[y[0]], (y[1:] + y[:-1]) / 2, [y[-1]]])
        run = PchipInterpolator(cut(L), np.concatenate([[0], np.cumsum(self.q)]))
        self.x, self.z, self.w = f(self.x), f(self.z), f(self.w)
        self.q = np.maximum(np.diff(run(cut(u))), 0)
        if self.mirror:
            self.z[0] = 0

    def rate(self, x, z, w, q):
        xs, zs = self.d(x, 0), self.d(z, 1)
        g, bx, bz = np.hypot(xs, zs), self.ext(x, 0), self.ext(z, 1)
        dd = lambda b: (-b[:-4] + 16 * b[1:-3] - 30 * b[2:-2] + 16 * b[3:-1] - b[4:]) / 12
        k, nx, nz = (xs * dd(bz) - zs * dd(bx)) / g**3, -zs / g, xs / g
        m2, dm2 = self.mu2(x)
        m, ga, ws, e = np.sqrt(m2), 1 / np.sqrt(1 - w * w), self.d(w, 0) / g, q / g
        W = (m * ga * k - ga * dm2 / (2 * m) * nx - e * (2 * ga * ws + k)) / (m * ga**3 + e * ga**2)
        bend, v = ga * W + 2 * ws + k / ga, 1 / (ga * g)
        dq, r = np.diff(q), np.zeros_like(q)
        ab = dq[:-1] * dq[1:]
        r[1:-1] = np.where(ab > 0, 2 * ab / np.where(ab > 0, dq[:-1] + dq[1:], 1), 0)
        fl = np.concatenate([[0], (q + r / 2) * v])
        fl[1:-1] = (q + r / 2)[:-1] * (v[1:] + v[:-1]) / 2
        X, Z = w * nx, w * nz
        if self.mirror:
            Z[0] = 0
        else:
            X[:9] = Z[:9] = W[:9] = 0
        X[-1] = Z[-1] = W[-1] = 0
        return X, Z, W, q * ga * w * bend - np.diff(fl)

    def go(self, n=3, c=0.3):
        for _ in range(n):
            y, h = (self.x, self.z, self.w, self.q), c * float(np.hypot(np.diff(self.x), np.diff(self.z)).min())
            add = lambda k, h: [a + h * b for a, b in zip(y, k)]
            k1 = self.rate(*y)
            k2 = self.rate(*add(k1, h / 2))
            k3 = self.rate(*add(k2, h / 2))
            k4 = self.rate(*add(k3, h))
            y = [a + h / 6 * (p + 2 * q + 2 * r + t) for a, p, q, r, t in zip(y, k1, k2, k3, k4)]
            for i, odd in ((0, 0), (1, 1), (2, 0)):
                b = self.ext(y[i], odd)
                y[i] = y[i] - self.calm * (b[:-4] - 4 * b[1:-3] + 6 * b[2:-2] - 4 * b[3:-1] + b[4:])
            self.x, self.z, self.w, self.q = y[0], y[1], np.clip(y[2], -0.99999, 0.99999), np.maximum(y[3], 0)
            if self.mirror:
                self.z[0] = 0
            self.t += h
        self.lay()

    def energy(self):
        ds, mid = np.hypot(np.diff(self.x), np.diff(self.z)), lambda a: (a[1:] + a[:-1]) / 2
        return float((np.sqrt(self.mu2(mid(self.x))[0] / (1 - mid(self.w) ** 2)) * ds).sum()), float(self.q.sum())


def smooth(x, z, n, L=None):
    l = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(z)))])
    u = np.linspace(0, l[-1], n) if L is None else L * np.sinh(np.linspace(0, math.asinh(l[-1] / L), n))
    x, z = np.interp(u, l, x), np.interp(u, l, z)
    for _ in range(50):
        for a in (x, z):
            a[1:-1] = (a[:-2] + 2 * a[1:-1] + a[2:]) / 4
    return x, z


def swept(P, x0, z0, slope, end=25.0, ds=0.02, tear=2.9):
    """a stroke with E far heavier than the plane: light leaves the edge (x0, z0) at a slope and lays the plane
    behind it, at rest and straight; the middle is a whole tube at rest.  Opens or shuts?"""
    th, s0, box = math.radians(slope), 0.15, [P]
    v, u = np.linspace(0, 1, 100)[:-1], np.linspace(0, s0, 30)
    x, z = smooth(np.r_[x0 + 0 * v, x0 + u * math.cos(th)], np.r_[z0 * v, z0 + u * math.sin(th)], 200)
    p = Plane(x, z, lambda x: (x**4 + box[0] ** 2, 4 * x**3), ds, calm=0.02)
    while p.t < end and 0.12 < p.x[0] < 4:
        p.go(2)
        for a, b in (("x", x0 + (s0 + p.t) * math.cos(th)), ("z", z0 + (s0 + p.t) * math.sin(th)), ("w", 0), ("q", 0)):
            setattr(p, a, np.append(getattr(p, a), b))
        p.lay()
        box[0] = min(box[0], tear * p.x[0] ** 2)
    return "opens" if p.x[0] >= 4 else "shuts" if p.x[0] <= 0.12 else "hangs", p.t


def critical(P, T0, lo=8.0, hi=28.0, n=4, ds=0.02):
    for _ in range(n):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if swept(P, math.cos(T0), math.sin(T0), m, ds=ds)[0] != "opens" else (m, hi)
    return (lo + hi) / 2


def leaves(P, T0):
    """slope far off of light that leaves the face along the still plane (straight line of the bulk round the hole)"""
    L = still(T0, P)[4]
    return math.degrees(T0 + quad(lambda u: L / math.sqrt(1 - L * L * u * u * (1 - u * u)), 0, 1)[0])


# ------------------------------------------------------------------- a plane on a hole whose weight fades, T(t, R)
class Fading:
    """ds2 = flat + m/R^2 (dt + way dR)^2; way 1: a black face, weight m(t + R); way -1: a white one, m(t - R)"""

    def __init__(self, P, D, m, way, Rin, Rout=26.0, n=560):
        T0, u = edge(P, D), np.linspace(0, 1, n)
        self.P, self.m, self.way, self.t, self.h = P, m, way, 0.0, u[1]
        k = (Rout - Rin) / math.sinh(5)
        self.R, self.Ru = Rin + k * np.sinh(5 * u), k * 5 * np.cosh(5 * u)
        a, m0 = still(T0, P)[4], math.sqrt(math.cos(T0) ** 4 + P * P)

        def law(r, v):                                               # the still plane on through the face
            F, x = 1 - 1 / r**2, r * math.cos(v[0])
            mm = x**4 + P * P
            tp = v[1] / (F * r * math.sqrt(max(mm * r * r - v[1] ** 2 / F, 1e-300)))
            return [tp, -2 * x**3 * r * math.sin(v[0]) / math.sqrt(mm) * math.sqrt(max(1 + F * r * r * tp * tp, 0))]
        self.T, d = np.full(n, T0), -2 * math.cos(T0) ** 3 * math.sin(T0) / m0
        for s, end in ((1, Rout), (-1, Rin)):
            so = solve_ivp(law, (1 + s * 1e-4, end), [T0 + s * a * 1e-4, s * d * 1e-4], rtol=1e-8, atol=1e-11,
                           dense_output=True).sol
            i = self.R >= 1.0001 if s > 0 else self.R <= 0.9999
            self.T[i] = so(self.R[i])[0]
        H, b = self.H(0), self.d(self.T)
        Y = -way * H * b
        self.p = self.mu(self.T) * self.R**2 * Y / np.sqrt(1 + self.R**2 * (b * b - Y * Y) / (1 + H))

    def H(self, t):
        return self.m(t + self.way * self.R) / self.R**2

    def mu(self, T):
        return np.sqrt((self.R * np.cos(T)) ** 4 + self.P**2)

    def d(self, f):
        g = np.gradient(f, self.h, edge_order=2)
        g[2:-2] = (f[:-4] - 8 * f[1:-3] + 8 * f[3:-1] - f[4:]) / (12 * self.h)
        return g / self.Ru

    def rate(self, T, p, t):
        R, H, b, m = self.R, self.H(t), self.d(T), self.mu(T)
        k = R**2 / (1 + H)
        Y = p * np.sqrt((1 + k * b * b) / (m**2 * R**4 + p**2 * k))
        sD = np.sqrt(1 + k * (b * b - Y * Y))
        a = (Y + self.way * H * b) / (1 + H)
        f = self.d(m * R**2 * (self.way * H * a + (1 - H) * b) / sD) + sD * 2 * (R * np.cos(T)) ** 3 * R * np.sin(T) / m
        a[-1] = f[-1] = 0
        if self.way < 0:
            a[0] = f[0] = 0                                          # what comes out of the middle is given
        return a, f

    def go(self, calm=0.01):
        h, T, p, t = 0.4 * (self.R[1] - self.R[0]), self.T, self.p, self.t
        k = [self.rate(T, p, t)]
        for q in (h / 2, h / 2, h):
            k.append(self.rate(T + q * k[-1][0], p + q * k[-1][1], t + q))
        self.T, self.p = (u + h / 6 * (k[0][i] + 2 * k[1][i] + 2 * k[2][i] + k[3][i]) for i, u in enumerate((T, p)))
        for f in (self.T, self.p):
            f[2:-2] -= calm * (f[:-4] - 4 * f[1:-3] + 6 * f[2:-2] - 4 * f[3:-1] + f[4:])
        self.t += h

    def face(self):
        g = 1 - self.H(self.t)
        i = np.where((g[1:] > 0) & (g[:-1] <= 0))[0][-1]
        f = -g[i] / (g[i + 1] - g[i])
        return self.R[i] + f * (self.R[i + 1] - self.R[i]), self.T[i] + f * (self.T[i + 1] - self.T[i])


def fade(P, D, Tf, way, tear=2.9, stop=0.0):
    """E gone over Tf clocks and nothing of it on the planes: does the plane come off, with how much E left?"""
    at, Rin = (1.5, 0.17) if way > 0 else (-0.5, 0.3)
    s = Fading(P, D, lambda v: 1 - 0.97 * np.clip((v - at) / Tf, 0, 1), way, Rin)
    first, top = None, 0
    while s.t < Tf + 0.5:
        s.go(0.01 if way > 0 else 0.02)
        r, T = s.face()
        b = s.P / (r * math.cos(T)) ** 2
        top = max(top, math.degrees(T))
        if b > tear:
            first, s.P = first or r * r, s.P * tear / b
        if r * math.cos(T) < 0.065 or math.degrees(T) > 78 or r * r < stop:
            return ("off" if math.degrees(T) > 60 else "on"), r * r, first or 0, top, s.P / P
    return "on", r * r, first or 0, top, s.P / P


def shut_plane(Rp, far=400.0):
    """a plane closed for itself over the hole's pole, no lines: height far off and pull on the hole"""
    q0 = (Rp + math.sqrt(Rp * Rp - 1)) / 2

    def dW(q):
        a = 1 / (4 * q * q)
        return 2 * a / q / (1 - a) - 4 * a / q / (1 + a)

    def law(s, u):
        x, z, ph = u
        q = math.hypot(x, z)
        return [math.cos(ph), math.sin(ph), -2 * math.sin(ph) / x + dW(q) * (z * math.cos(ph) - x * math.sin(ph)) / q]
    x, z, ph = solve_ivp(law, (1e-4, far), [1e-4, q0, dW(q0) / 3 * 1e-4], rtol=1e-9, atol=1e-12).y[:, -1]
    return z + x * math.tan(ph), 4 * PI * x * x * math.tan(ph)


# --------------------------------------------------------------------------------------------------------- dents
def dents(P, T0, l, n=110, far=40.0):
    """ways in which a dent of l lobes lowers the energy; its second change taken by differences from the whole energy"""
    y = np.sinh(np.linspace(0, math.asinh(4 * far), n + 1)) / 4
    m, dy = (y[1:] + y[:-1]) / 2, np.diff(y)
    R, so = np.sqrt(1 + m * m), still(T0, P, 0.0, 60.0, True)[3]
    r = np.maximum(R, 1.0003)
    T, W = so(r)[0][:, None], ((so(r + 1e-5)[0] - so(r - 1e-5)[0]) / 2e-5 * m / R)[:, None]
    t, wt = Le.leggauss(l + 8)
    c = np.zeros(l + 1)
    c[l] = math.sqrt(2 * l + 1)
    Y, Yt, L = Le.legval(t, c), -np.sqrt(1 - t * t) * Le.legval(t, Le.legder(c)) if l else 0 * t, l * (l + 1)
    R = R[:, None]

    def E(v):
        f, fy, a, ay = v
        X, q, k = R * np.cos(T + f * Y), W + fy * Y, f * Yt
        g11, g12, g22, B1, B2 = 1 + (R * q) ** 2, R * R * q * k, X * X + (R * k) ** 2, P + L * a * Y, ay * Yt
        return (np.sqrt((g11 * g22 - g12**2) * X * X + g11 * B1**2 + 2 * g12 * B1 * B2 + g22 * B2**2) * wt).sum(1) / 2
    h = 2e-3 * np.diag([1, 1, 1 / max(1, L), 1 / max(1, l)])
    E0, K, A = E(np.zeros(4)), np.zeros((n, 4, 4)), np.zeros((2 * n + 2, 2 * n + 2))
    for i in range(4):
        K[:, i, i] = (E(h[i]) + E(-h[i]) - 2 * E0) / h[i, i] ** 2
        for j in range(i):
            K[:, i, j] = K[:, j, i] = (E(h[i] + h[j]) + E(-h[i] - h[j]) - E(h[i] - h[j]) - E(h[j] - h[i])) / (
                4 * h[i, i] * h[j, j])
    K = K * (m / R[:, 0] * dy)[:, None, None]
    for k in range(n):
        B = np.array([[.5, .5, 0, 0], [-1 / dy[k], 1 / dy[k], 0, 0], [0, 0, .5, .5], [0, 0, -1 / dy[k], 1 / dy[k]]])
        i = [k, k + 1, n + 1 + k, n + 2 + k]
        A[np.ix_(i, i)] += B.T @ K[k] @ B
    keep = np.arange(n) if l == 0 else np.delete(np.arange(2 * n + 2), n)
    A = A[np.ix_(keep, keep)]
    d = 1 / np.sqrt(np.abs(np.diag(A)))
    try:
        np.linalg.cholesky(A * d * d[:, None])
        return 0
    except np.linalg.LinAlgError:
        return 1


# --------------------------------------------------------------------------------------------------------- checks
def k1(mut=False):
    """still planes: the page's hold in depth, greatest distance, draw"""
    rows = []
    for P, D, page in ((0.6, 0.5, 2.5), (0.6, 1.6, 0.2), (0.7, 1.6, 1.6), (0.85, 1.6, 3.5), (1.0, 1.2, 5.4),
                       (1.35, 0.8, 8.7)):
        T = edge(P, D)
        a, b = still(T + 1e-3, P), still(T - 1e-3, P)
        rows.append((2 * (a[1] - b[1]) / (a[0] - b[0]) * (1 if not mut else 2), page))
    ok = all(abs(a - b) < 0.06 for a, b in rows) and near(reach(1.4), 2.01, 0.004)
    return ok, "hold in depth %s (page %s); planes at most %.3f c apart at crowding 1.4" % (
        ", ".join("%.2f" % a for a, _ in rows), ", ".join("%.1f" % b for _, b in rows), reach(1.4))


def bent(r, deg, ds=0.03, end=14.0):
    """a stream of r times the plane's push meets a bend by an angle; the plane's push is even here"""
    th, L = math.radians(deg), np.linspace(0, 28, 5000)
    a = th * (1 - np.tanh((L - 8) / 0.3)) / 2
    c = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(L))])
    lump = lambda L: r * np.where((L > 3) & (L < 6), np.clip((L - 3) / .2, 0, 1) * np.clip((6 - L) / .2, 0, 1), 0)
    p = Plane(c(np.cos(a)), c(np.sin(a)), lambda x: (1 + 0 * x, 0 * x), ds, lump, False, even=True)
    E0 = p.energy()
    while p.t < end:
        p.go(4)
    E = p.energy()
    return E[1] / E0[1], (sum(E) - sum(E0)) / E0[1]


def pace(r, ds=0.03):
    """a small dent on a straight plane that bears an even stream of r times its push: how fast its inner part runs"""
    L = np.linspace(0, 40, 6000)
    p = Plane(L, 0.02 * np.exp(-((L - 20) / 0.5) ** 2), lambda x: (1 + 0 * x, 0 * x), ds, lambda L: r + 0 * L, False,
              even=True)
    while p.t < 9:
        p.go(4)
    i = np.where(np.abs(p.z) > 0.25 * np.abs(p.z).max())[0]
    grp = p.x[i][p.x[i] < p.x[i][-1] - 3]
    return ((grp.min() + grp.max()) / 2 - 20) / p.t


def k2(mut=False):
    """the stream's two laws, against own runs in time"""
    half = lambda d: math.sin(math.radians(d / 2)) ** 2
    law = lambda r, d: 1 / (1 - half(d) + (2 if mut else 1) * r * half(d))
    rows = [(r, d, *bent(r, d), law(r, d)) for r, d in ((3.0, 40), (1.0, 40), (3.0, 20))]
    v = [(r, pace(r), (r - 1) / (r + 1)) for r in (0.5, 3.0)]
    ok = all(near(a, q, 0.03) and abs(er) < 0.02 for _, _, a, er, q in rows) and all(abs(a - b) < 0.05 for _, a, b in v)
    return ok, "stream over push, bend, share of the stream left (run; law): %s.  Inner part of a " \
        "dent runs at (run; law, " \
        "outward above nought): %s" % ("; ".join("%.0f, %d deg, %.3f, %.3f" % (r, d, a, q) for r, d, a, _, q in rows),
                                       "; ".join("%.1f: %.2f, %.2f" % q for q in v))


def shaken(etot, clocks, deg):
    """share of E that is lost to shaking: each layer turns flat where 2 mu a clock has eaten what runs ahead of it"""
    a = (np.arange(400) + 0.5) / 400 * etot
    r = etot / clocks / (1.5 * a) ** (2 / 3)
    s2 = math.sin(math.radians(deg / 2)) ** 2
    return 1 - float((1 / (1 + r * s2 / (1 - s2))).mean())


def k3(mut=False):
    """what E's own push does, by how fast it goes"""
    half = [q / (8 * PI) for q in EA]
    push = math.sqrt(math.cos(edge(1.0, 1.6)) ** 4 + 1)
    over = [[h / T / push for h in half] for T in (3, 44)]
    lost = [[[shaken(h, T, d) for h in half] for T in (3, 44)] for d in (19, 31)]
    far = [(1.5 * h) ** (1 / 3 if not mut else 1 / 2) for h in half]
    calm = [brentq(lambda T: shaken(h, T, 31) - 0.01, 10, 1e7) for h in half]
    even = [h / push for h in half]
    ok = near(far[0], 358, 0.02) and near(far[1], 3100, 0.02)
    ok = ok and near(even[0], 2.5e7, 0.05) and near(even[1], 1.6e10, 0.05)
    return ok, "half of E on each plane is %s times its push at the edge if it goes in 3 clocks, %s " \
        "in 44.  It runs straight " \
        "for %s c and takes the plane along.  Lost to shaking, of all E: slope 19, 3 clocks %s, 44 " \
        "clocks %s; slope 31: %s, " \
        "%s.  Under 1 in 100 from %s clocks on.  Stream = push at the edge: %s clocks" % (
            two(over[0]), two(over[1]), two(far, "%.0f"), *(two(q, "%.2f") for w in lost for q in w), two(calm),
            two(even))


def k4(mut=False):
    """a stroke with E's push in it: a tube at rest, lines whole; light leaves the edge at a slope"""
    rows = []
    for P, D in ((0.7, 2.0), (1.0, 1.6), (1.2, 1.2), (1.35, 0.8)):
        T0 = edge(P, D)
        c, up = critical(P, T0, ds=0.03 if D > 1 else 0.02), (leaves(P, T0), math.degrees(T0))
        r = [swept(P, math.cos(T0), math.sin(T0), q if not mut else 8.0, ds=0.03 if D > 1 else 0.02)[0] for q in up]
        rows.append((P, D, c, *up, *r))
    ok = [q[5:] for q in rows] == [("shuts",) * 2] * 2 + [("opens",) * 2] * 2
    return ok, "P, D: opens under a slope of; light leaves along the plane at, from the middle at: " + "; ".join(
        "%.2f, %.1f: %.0f; %.0f, %.0f: %s, %s" % q for q in rows)


def k5(mut=False):
    """the same with a stream of finite weight on the plane, not laid by hand"""
    out, P, x0, z0 = [], 1.0, 0.854, 0.520
    for e in (0.0, 300.0 if not mut else 0.0):
        v, L, th = np.linspace(0, 1, 100)[:-1], np.linspace(0, 16, 4000), math.radians(20)
        a = th * (1 - np.tanh((L - 1.6) / 0.15)) / 2
        c = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(L))])
        x, z = smooth(np.r_[x0 + 0 * v, x0 + c(np.cos(a))], np.r_[z0 * v, z0 + c(np.sin(a))], 1500, 2.0)
        lump = lambda L: e * 2 * np.sin(PI * np.clip(L - z0 - 0.2, 0, 1)) ** 2
        p = Plane(x, z, lambda x: (x**4 + P * P, 4 * x**3), 0.02, lump, calm=0.04)
        while p.t < 9 and 0.12 < p.x[0] < 4:
            p.go()
        out.append(("opens" if p.x[0] >= 4 else "shuts" if p.x[0] <= 0.12 else "hangs", p.t))
    return [q[0] for q in out] == ["opens", "shuts"], "P 1, slope 20: without a stream %s after " \
        "%.1f clocks; with 300 a solid " \
        "angle (E has 3e7; 2e10) %s after %.1f" % (*out[0], *out[1])


def k6(mut=False):
    """E pours from the middle through a white face: the last bit, a small tube, lines at 2.9, on cones of latitude T"""
    row = []
    for D in (2.0, 1.6, 1.2, 0.8):
        for P in {2.0: (0.7,), 1.6: (0.7, 1.0), 1.2: (0.7, 1.0, 1.2), 0.8: (1.0, 1.35)}[D]:
            T = edge(P, D)
            b = 2.9 * math.cos(T) ** 2
            q = swept(b, math.cos(T), math.sin(T), math.degrees(T) * (0.5 if mut else 1), end=30, ds=0.03)[0]
            row.append((D, P, math.degrees(T), P / b, q))
    ok = all(q[4] == "shuts" for q in row if q[0] >= 1.6) and row[-1][4] == "opens"
    return ok, "D, P, latitude of the edge, E left when lines begin to tear, end: " + "; ".join(
        "%.1f, %.2f, %.0f, %.2f, %s" % q for q in row)


def k7(mut=False):
    """E gone over some clocks and nothing of it on the planes: a black face as on the page, and a white one"""
    tear = 2.9 if not mut else 1e9
    b = [fade(P, D, Tf, 1, tear) for P, D, Tf in ((0.7, 2.0, 10.0), (1.0, 1.6, 10.0))]
    w = [fade(P, D, Tf, -1, tear, stop=0.2) for P, D, Tf in ((0.7, 2.0, 10.0), (1.0, 1.6, 10.0))]
    ok = [q[0] for q in b + w] == ["off", "off", "on", "on"] and near(b[0][1], 0.18, 0.1) and near(b[1][1], 0.10, 0.15)
    ok = ok and all(0.42 < q[2] < 0.52 for q in b)
    return ok, "black: %s.  White, till 0.2 E is left: %s" % tuple("; ".join(
        "%s at %.2f E, lines tear from %.2f E on, edge up to %.0f, lines left %.2f" % q for q in v) for v in (b, w))


def k8(mut=False):
    """let go slowly: how much of E is in the hole when a plane comes off"""
    B = (1.4, 1.6, 1.94, 2.14, 2.9)
    row = [[(D / reach(b if not mut else 1.4)) ** 2 for D in (2.0, 1.6, 1.2, 0.8, 0.5)] for b in B]
    ok = near(row[0][1], 0.63, 0.02) and near(row[4][1], 0.26, 0.03) and near(row[4][0], 0.40, 0.03)
    first = [1.0 / b / math.cos(edge(1.0, 1.6)) ** 2 for b in B[1:]]
    return ok, "E left at D 2.0, 1.6, 1.2, 0.8, 0.5, for lines that hold to: " + "; ".join(
        "%.2f: %s" % (b, ", ".join("%.2f" % q for q in r)) for b, r in zip(B, row)) + \
        ".  First line tears (P 1, D 1.6) at %s E" % ", ".join("%.2f" % q for q in first)


def k9(mut=False):
    """whose plane comes off first: the hole is thrown on the other one and stays"""
    b, D = 1.6, 1.6
    T = 0.9
    P = b * math.cos(T) ** 2
    pull = [still(t, P)[1] for t in (0.05, 0.2, 0.4, 0.6, 0.8, T)]
    shut = [shut_plane(r) for r in (1.01, 1.2, 1.4, 2.0, 6.0)]
    hs, fs = zip(*sorted(shut)[1:]) if shut[0][0] > shut[1][0] else zip(*shut)
    tt, pp = zip(*[(still(t, P)[0], still(t, P)[1]) for t in np.linspace(0.02, T, 12)])
    r = math.sqrt((D / 2 / still(T, P)[0]) ** 2)                     # hole's radius when the first plane comes off

    def law(t, u):
        h = u[0]                                                     # height of the plane that holds, in c
        f = np.interp(h / r, tt, pp) * r * r - np.interp((D - h) / r, hs, fs) * r * r * (1 if not mut else -1)
        return [u[1], -f]
    so = solve_ivp(law, (0, 30), [D / 2 * 0.999, 0.0], events=lambda t, u: u[0], rtol=1e-8, max_step=0.05)
    hit = so.t_events[0][0] if len(so.t_events[0]) else float("nan")
    t = [hit * math.sqrt(q * r * r) for q in EA]
    ok = min(pull) > 0 and max(f for _, f in shut) < -2.5 and hit == hit
    return ok, "the plane that holds draws it with %.2f to %.2f s c^2 (hole of one c), at every " \
        "height; a plane that has shut " \
        "pushes it off with %.1f to %.1f.  On the other plane after %s clocks" % (
            min(pull), max(pull), min(-f for _, f in shut), max(-f for _, f in shut), two(t))


def k10(mut=False):
    """which way: charge on a line runs by sign times hand; all to one plane shoves the hole; who comes off first"""
    n, k = 24, 0.3
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    s = [np.array(q, complex) for q in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    run = {}
    for hand in (1, -1):
        for q in (1, -1):
            px, py = (a + a.T), -1j * q * (a - a.T)
            H = lambda k: hand * (np.kron(px, s[0]) + np.kron(py, s[1]) + k * np.kron(np.eye(n), s[2]))
            e, U = np.linalg.eigh(H(k))
            low = (abs(U) ** 2).reshape(n, 2, -1).sum(1)[:3].sum(0)  # share in the three lowest rings
            i = min((j for j in range(2 * n) if low[j] > 0.5), key=lambda j: abs(e[j]))
            run[hand, q] = float((U[:, i].conj() @ (H(k + .5) - H(k - .5)) @ U[:, i]).real)
    ok = all(near(v, h * q, 1e-9) for (h, q), v in run.items())
    out = []
    for e in (0.03, 0.1):
        gap = lambda t: (lambda n: still(brentq(lambda u: still(u, 1.0)[0] - 1.6 + n[0], 0.02, 0.95), 1.0)[1] - n[1])(
            still(t, 1.0, e))
        t = brentq(gap, 0.45, 0.75, xtol=1e-6)
        out.append((e, still(t, 1.0, e)[0] - 0.8, [q / (4 * PI * e) for q in EA]))
    lack = [reach(1.6, e if not mut else 0.0) / reach(1.6) - 1 for e in (0.03, 0.1)]
    ok = ok and all(q[1] > 0 for q in out) and lack[1] < -0.02 and lack[0] < 0
    return ok, "way along the line (hand, sign): %s.  All of E on n's plane in %s clocks shoves the " \
        "hole %.3f c toward ours, " \
        "in %s %.2f c; n's plane then reaches %.1f, %.1f in 100 less far, so it comes off first" % (
            "; ".join("%+d %+d: %+.0f" % (*k, v) for k, v in run.items()), two(out[0][2]), out[0][1],
            two(out[1][2]), out[1][1],
            -100 * lack[0], -100 * lack[1])


def k11(mut=False):
    """sideways: its own glow, how quick a hold must answer, what lies near"""
    e, out = 4.1e27, []
    for (c, v), w, A, k in zip(SIZE, WRITE, EA, LINES):
        n = w / 7.9e27 * e / 0.43
        kick = (math.sqrt(n) if not mut else n) * 0.43 / e
        om, clock, mass = kick / 0.1 / math.sqrt(2), c / CL, 3 * PI * CL**2 * c * c / (8 * 6.6743e-11 * v)
        out.append((kick * w / math.sqrt(3), kick * w / math.sqrt(3) * c, 1 / om * clock, mass * (om / clock) ** 2,
                    0.7 * k * 4.135667696e-15 / (4e-7 * PI), 9.81 * (w * clock) ** 2 / 2, kick))
    off, m, answer, spring, grip, fall, v = zip(*out)
    ok = near(off[0], 17, 0.1) and near(off[1], 1800, 0.1)
    return ok, "glow: %s c, that is %s m, at %s of light's speed; let fall: %s m.  A hold to 0.1 c " \
        "must answer in %s s, " \
        "a spring of %s N/m; a magnet grips with %s N a tesla, so it would ask %s T a metre" % (
            two(off, "%.2g"), two(m, "%.1e"), two(v), two(fall), two(answer), two(spring), two(grip, "%.2f"),
            two([a / b for a, b in zip(spring, grip)]))


def k12(mut=False):
    """dents of 0 to 30 lobes, and just before a plane comes off"""
    shapes = [(P, edge(P, D)) for P, D in ((0.7, 2.0), (1.0, 1.6), (1.2, 1.2), (1.35, 0.5))]
    shapes += [(2.9 * math.cos(0.9) ** 2, 0.9), (1.6 * math.cos(0.9) ** 2, 0.9)] + ([(0.03, 1.22)] if mut else [])
    n = [sum(dents(P, T, l) for l in (0, 1, 2, 3, 4, 5, 8, 14, 30)) for P, T in shapes]
    few = [dents(0.03, 1.22, l) for l in range(4)]
    return not any(n) and few == [1, 0, 0, 0], "ways of falling, 0 to 5, 8, 14, 30 lobes: %s (the " \
        "last two: just before a plane " \
        "comes off); next to no lines, 0 to 3 lobes: %s" % (n, few)


def k13(mut=False):
    """inside a known hole: where the lines pass 2.9, and how long after the face"""
    out = []
    for P, D in ((0.7, 2.0), (1.0, 1.6), (1.2, 1.2)):
        s = Fading(P if not mut else P / 3, D if not mut else 1.0, lambda v: 1 + 0 * v, 1, 0.3, 5.0, 400)
        i = s.R < 1
        R = float(np.interp(2.9, (s.P / (s.R * np.cos(s.T)) ** 2)[i][::-1], s.R[i][::-1]))
        out.append((R, math.sqrt(1 - R * R)))
    return all(0.69 < R < 0.77 for R, _ in out), "at a size of %s c, at most %.2f clocks in" % (
        ", ".join("%.2f" % r for r, _ in out), max(t for _, t in out))


def k14(mut=False):
    """if EDGE-850 holds: black, the hole glows itself away along its own lines in 8 to 16e18; 3.4 to 6.8e20 clocks"""
    gone = ((8e18, 16e18), (3.4e20, 6.8e20))
    fed = [[w / g for g in q] for w, q in zip(WRITE, gone)]
    drift = [17 * math.sqrt(0.5 * 7.9e27 / WRITE[0]) * gone[0][1] / WRITE[0], 1800 * math.sqrt(
        0.5 * 7.9e27 / WRITE[1]) * gone[1][1] / WRITE[1]]
    tear, off = 1 / (1.6 if not mut else 1.2) / math.cos(edge(1.0, 1.6)) ** 2, (1.6 / reach(1.6)) ** 2
    ok = near(tear, 0.86, 0.02) and near(off, 0.55, 0.05) and 2 < fed[0][1] < fed[0][0] < 6
    return ok, "a shortest write wants E %s; %s times over; first line tears at %.2f E, a plane " \
        "comes off at %.2f E (P 1, D " \
        "1.6); its kicks drive it %s c" % (*("%.1f to %.1f" % (q[1], q[0]) for q in fed), tear, off, two(drift))


CHECKS = [(f.__name__, f) for f in (k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14)]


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
