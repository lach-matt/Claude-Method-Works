#!/usr/bin/env python3
"""MIDHOLD-994: what holds the one hole midway between the two planes, for plain light and for any fading of light, and
what if nobody makes a magnetic charge (owed since item 971).  Own code; numpy, scipy, sympy.  Page: MIDHOLD-994.md.

Units as in onehole_834.py: hole's radius c = 1, light speed 1 (a beat is 1), s = half a plane's push = 1.  R: size of
the ball, y = sqrt(R^2 - 1), T latitude, x = R cos T.  P: lines in c^2, field b = P/x^2; D: planes' distance, in c.
A law of fading is u(b): what an area of plane with lines b on it weighs, over the bare plane; weak: 1 + b^2/2.
    plain 1 + b^2/2;  old (676's, dropped at 971) sqrt(1 + b^2);  folded: plain to b = sqrt 2, then sqrt 2 b
Pull along the lines u, across them u - b u'.  A plane that answers its lines at least cost has u concave in b^2.
exact:    h04 (near planes, weak lines), h05's bounds, h09's fold law, h11's "never shuts", h14's stream
computed: h01 to h03, h06 to h08, h10 to h13, h15            estimate: h13's start, h14's sizes, h16
READ:     834's tables (h01), 839's (h15); 8.5 lanes' write 0.22 to 0.43 us; 0.23 to 0.46 ms (CHECK-EDGE-850); ell
          0.667 nm, 10.607 um with c = 8.5e-18, 2.1e-16 m
assumed:  Einstein's law in the bulk; thin planes, held at their distance far off; one light a plane
Closed here: how shares are found or read; coupled sides; what sends the stream to one side; quiet faces.
Run: --selftest, --mutants, --words; no argument: the first two.
"""
import math
import os
import re
import sys
import time
from functools import lru_cache

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq

PI, S2 = math.pi, math.sqrt(2)
CL, GN, HB, QE, MU0, EPS0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI, 8.8541878e-12
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
EA = [PI**2 * e / c for c, e in SIZE]                               # the hole's weight in s c^3
MASS = [3 * PI * CL**2 * c * c / (8 * GN * e) for c, e in SIZE]
PUSH = [3 * CL**4 / (8 * PI * GN * e * e) for _, e in SIZE]         # half a plane's push, J/m^3
WRITE = ((0.22e-6, 0.43e-6), (0.23e-3, 0.46e-3))                    # seconds (READ)


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.0e"):
    return "; ".join(f % x for x in v)


class Law:
    def __init__(self, name, u, bu):                                # u(b) and b u'(b)
        self.name, self.u, self.bu = name, u, bu


OLD = Law("old", lambda b: np.sqrt(1 + b * b), lambda b: b * b / np.sqrt(1 + b * b))
PLAIN = Law("plain", lambda b: 1 + b * b / 2, lambda b: b * b)
FOLDED = Law("folded", lambda b: np.where(b < S2, 1 + b * b / 2, S2 * b), lambda b: np.where(b < S2, b * b, S2 * b))
BARE = Law("bare", lambda b: 1 + 0 * b, lambda b: 0 * b)


def early(a):
    return Law("early%g" % a, lambda b: 1 + a * (np.sqrt(1 + b * b / a) - 1), lambda b: b * b / np.sqrt(1 + b * b / a))


def worst(q):
    """of all laws that grow by at least q at b = 1 the one with the least u and u' everywhere"""
    return Law("worst%g" % q, lambda b: np.where(b < 1, 1 + q * b * b / 2, 1 + q / 2 + q * (b - 1)),
               lambda b: q * np.where(b < 1, b * b, b))


def drawn_law(rng, knots=8):
    """any law that is concave in b^2 and convex in b: d ln u'/d ln b = 1 - m, m between 0 and 1, drawn at random"""
    ls, m = np.sort(rng.uniform(-5, 2.5, knots)), rng.uniform(0, 1, knots + 1) * rng.integers(0, 2, knots + 1)
    s = np.linspace(-12, 14, 4001)
    mm, b = m[np.searchsorted(ls, s)], np.exp(s / 2)
    up = b * np.exp(-np.concatenate([[0], np.cumsum((mm[1:] + mm[:-1]) / 4 * np.diff(s))]))
    u = 1 + b[0] ** 2 / 2 + np.concatenate([[0], np.cumsum((up[1:] + up[:-1]) / 2 * np.diff(b))])
    return Law("drawn", lambda x: np.interp(x, b, u), lambda x: x * np.interp(x, b, up))


# ------------------------------------------------------------------------------------------------- still sheets, any law
def sheets(T0, P, law, far=1e3, n=320, path=False):
    """for sheets that meet the face at latitudes T0: height far off and their pull on the hole (s c^2), the pull summed
    from the face outward in the flat drawing; path: the shapes too"""
    T0, P = np.broadcast_arrays(np.asarray(T0, float), np.asarray(P, float))

    def ratio(T, R):
        b = P / (R * np.cos(T)) ** 2
        u = law.u(b)
        return 2 * (1 - law.bu(b) / u), u
    e = 1e-3
    k0, u0 = ratio(T0, 1.0)
    a = -k0 * np.tan(T0) / 4
    T, W, F = T0 + a * e * e, 2 * a * e, 2 * e * np.sin(T0) * np.cos(T0) ** 2 * u0 * (1 - k0 * e / 2)
    t = np.linspace(math.log(e), math.log(far), n + 1)
    h = t[1] - t[0]

    def rhs(t, T, W):
        y = math.exp(t)
        R2 = 1 + y * y
        R = math.sqrt(R2)
        rho = (R + y) / 2
        k, u = ratio(T, R)
        g, tt = 1 + R2 * W * W, np.tan(T)
        dW = y * W**3 - g * (g * k * tt / R2 + (1 / y + y / R2 + k * (y / R2 - tt * W)) * W)
        dF = np.sin(T) * (R * np.cos(T)) ** 2 * u / (2 * rho**2 * R) * (1 - k * y / R) * np.sqrt(g)
        return y * W, y * dW, y * dF
    shape = [(e, T, W)]
    with np.errstate(all="ignore"):
        for i in range(n):
            a1 = rhs(t[i], T, W)
            a2 = rhs(t[i] + h / 2, T + h / 2 * a1[0], W + h / 2 * a1[1])
            a3 = rhs(t[i] + h / 2, T + h / 2 * a2[0], W + h / 2 * a2[1])
            a4 = rhs(t[i] + h, T + h * a3[0], W + h * a3[1])
            T, W, F = (v + h / 6 * (p + 2 * q + 2 * r + s) for v, p, q, r, s in zip((T, W, F), a1, a2, a3, a4))
            if path:
                shape.append((math.exp(t[i + 1]), T, W))
        q = (math.sqrt(1 + far * far) + far) / 2                     # flat drawing
        x, z = q * np.cos(T), q * np.sin(T)
        f = F - z / (2 * q)                                          # the rest of the sum, beyond far
        out = z + f / x + z / (4 * x * x), 4 * PI * f
    return (*out, shape) if path else out


def family(Ps, law, top=1.3, n=140):
    """for each P: heights, pulls, fields at the edge, latitudes, as far as the height grows with the latitude"""
    T = np.linspace(0, top, n)
    Z, G = sheets(T[None, :], np.asarray(Ps, float)[:, None], law)
    out = []
    for P, z, F in zip(Ps, Z, G):
        good = np.isfinite(z) & np.isfinite(F)
        j = n if good.all() else int(np.argmin(good))
        d = np.nonzero(~(np.diff(z[:j]) > 0))[0]
        j = d[0] + 1 if len(d) else j
        out.append((z[:j], F[:j], P / np.cos(T[:j]) ** 2, T[:j]))
    return out


def hold(c, D):
    """force back to the middle for a unit of shift, s c; nan if no still sheet reaches the hole"""
    return float(2 * CubicSpline(c[0], c[1])(D / 2, 1)) if D / 2 < c[0][-1] else math.nan


def at(c, D, i=2):
    return float(np.interp(D / 2, c[0], c[i])) if D / 2 < c[0][-1] else math.nan


def edge(P, D, law):
    c = family([P], law, 1.35, 160)[0]
    T = float(np.interp(D / 2, c[0], c[3]))
    return brentq(lambda t: float(sheets(np.array([t]), P, law)[0][0]) - D / 2, T - 0.03, T + 0.03, xtol=1e-7)


DIST = (0.5, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0)


def least(law, Ps):
    """least lines that hold, at each distance; nan if more than the last of Ps"""
    fam, out = family(Ps, law), []
    for D in DIST:
        v = np.array([hold(c, D) for c in fam])
        v = np.where(np.isfinite(v), v, -99)
        j = np.nonzero(v <= 0)[0]
        if len(j) and j[-1] == len(Ps) - 1:
            out.append(math.nan)
        elif len(j) == 0:
            out.append(Ps[0])
        else:
            j = j[-1]
            out.append(float(Ps[j] - (Ps[j + 1] - Ps[j]) * v[j] / (v[j + 1] - v[j])))
    return out


# --------------------------------------------------------------------------- dents: second change of the energy, any law
@lru_cache(maxsize=2)
def forms(flip=False):
    """second order of area x u(b) for a dent f Y of the latitude and a shift a Y of the lines, a form in f, f', a, a'"""
    e, R, T, W, P, f, fy, a, ay, Y, Yt, L = sp.symbols("e R T W P f fy a ay Y Yt L")
    u0, u1, u2 = sp.symbols("u0 u1 u2")
    b, S = sp.symbols("b S", positive=True)                          # S: area form squared, before the dent
    X, dy, dq = R * sp.cos(T + e * f * Y), W + e * fy * Y, e * f * Yt
    h = (1 + R**2 * dy**2, R**2 * dy * dq, X**2 + R**2 * dq**2)
    B = (P + e * L * a * Y, e * ay * Yt)                             # no line ends on the plane
    d, q = (h[0] * h[2] - h[1] ** 2) * X**2, h[0] * B[0] ** 2 + 2 * h[1] * B[0] * B[1] + h[2] * B[1] ** 2
    d1, d2, q1, q2 = (x for v in (d, q) for x in (sp.diff(v, e).subs(e, 0), sp.diff(v, e, 2).subs(e, 0) / 2))
    r1, r2 = d1 / S, d2 / S
    v1, v2 = u1 / (2 * b), (u2 - u1 / b) / (4 * b * b) * (-1 if flip else 1)
    s1, s2 = q1 / S - b * b * r1, q2 / S - q1 / S * r1 - b * b * r2 + b * b * r1**2
    sec = sp.expand(sp.sqrt(S) * ((r2 / 2 - r1**2 / 8) * u0 + r1 / 2 * v1 * s1 + v1 * s2 + v2 * s1**2 / 2))
    out, poly = {}, sp.Poly(sec, f, fy, a, ay)
    for p, k in ((f, f), (fy, fy), (a, a), (ay, ay), (f, fy), (f, a), (fy, a), (f, ay), (fy, ay), (a, ay)):
        c = sp.expand(poly.coeff_monomial(p * k))
        out[str(p), str(k)] = sp.lambdify((R, T, W, P, L, b, S, u0, u1, u2), c.coeff(Y, 2) + c.coeff(Yt, 2) * L, "numpy")
    return out


def parts(T0, P, law, l, y, flip=False):
    """the form's parts on the cells of y, and the inertia of f"""
    sh = sheets(np.array([T0]), P, law, far=y[-1] * 1.05, n=1200, path=True)[2]
    yy, TT, WW = (np.array([float(np.ravel(q[i])[0]) for q in sh]) for i in range(3))
    m, d = (y[1:] + y[:-1]) / 2, np.diff(y)
    T, W = np.interp(m, yy, TT), np.where(m < yy[0], WW[0] * m / yy[0], np.interp(m, yy, WW))
    R = np.sqrt(1 + m * m)
    X = R * np.cos(T)
    b, g, N, e = P / X**2, 1 + R * R * W * W, m / R, 1e-4
    up = lambda v: law.bu(v) / v
    us = law.u(b), up(b), (up(b * (1 + e)) - up(b * (1 - e))) / (2 * e * b)
    c = {k: np.broadcast_to(v(R, T, W, P, l * (l + 1), b, g * X**4, *us), m.shape) * N * d
         for k, v in forms(flip).items()}
    return c, d, us[0] * X**2 * R * R / np.sqrt(g) / N * d


def falls(T0, P, law, l, far=40.0, n=130, flip=False):
    """in how many ways does a dent of l lobes lower the energy, the plane far off held"""
    y = np.sinh(np.linspace(0, math.asinh(2 * far), n + 1)) / 2
    c, d, _ = parts(T0, P, law, l, y, flip)
    M, i = np.zeros((2 * n + 2, 2 * n + 2)), np.arange(n)
    half, dif = (np.full(n, 0.5),) * 2, (-1 / d, 1 / d)
    at_ = {"f": (0, half), "fy": (0, dif), "a": (n + 1, half), "ay": (n + 1, dif)}
    for (p, q), v in c.items():
        (o1, A), (o2, B) = at_[p], at_[q]
        for j in (0, 1):
            for k in (0, 1):
                np.add.at(M, (o1 + i + j, o2 + i + k), v * A[j] * B[k])
                np.add.at(M, (o2 + i + k, o1 + i + j), v * A[j] * B[k])
    keep = np.arange(n) if l == 0 else np.delete(np.arange(2 * n + 2), n)
    A = M[np.ix_(keep, keep)]
    s = 1 / np.sqrt(np.abs(np.diag(A)) + 1e-300)
    return int((np.linalg.eigvalsh(A * s[:, None] * s) < -1e-12).sum())


def round_dent(P, D, law, inner=-14.0, end=15.0, dx=0.1):
    """a round dent left to itself: its height near the face, over three beats at a time"""
    x = np.arange(inner, 45, dx)
    q = np.array([brentq(lambda q: 1 + math.exp(q) + (q - math.log(2 + math.exp(q))) / 2 - v, -80, 10) for v in x])
    y = np.sqrt(np.exp(q) * (np.exp(q) + 2))
    c, d, mk = parts(edge(P, D, law), P, law, 0, y)
    a, k, w, n = c["f", "f"] / 4, c["fy", "fy"] / d / d, c["f", "fy"] / d / 2, len(x)
    M, dia = np.zeros(n), np.zeros(n)
    M[:-1] += mk / 2
    M[1:] += mk / 2
    dia[:-1] += 2 * (a + k - w)
    dia[1:] += 2 * (a + k + w)
    off, u = 2 * (a - k), np.exp(-(((x - 2) / 0.7) ** 2))

    def acc(u):
        f = -dia * u
        f[:-1] -= off * u[1:]
        f[1:] -= off * u[:-1]
        f /= M
        f[-1] = 0
        return f
    v, rec, dt, j, A = 0 * u, [], dx / 2, np.argmin(abs(x - 1.5)), acc(u)
    for _ in range(int(end / dt)):
        v += dt / 2 * A
        u = u + dt * v
        A = acc(u)
        v += dt / 2 * A
        rec.append(abs(u[j]))
    k = int(3 / dt)
    return [max(rec[i * k:(i + 1) * k]) for i in range(int(end / 3))]


# ------------------------------------------------------------------------------------------ the empty tube, E gone at once
class Tube:
    """a sheet of light-like lines and push as a string that weighs L(x) a length, in flat room, its own mirror at the
    middle between the planes"""

    def __init__(self, X, L, h=0.04, a=3.0):
        self.X, self.L, self.h, self.a, self.t, self.q = X, L, h, a, 0.0, 0 * X[0]
        self.lay()

    def d(self, X):
        D = np.empty_like(X)
        D[:, 1:-1], D[:, -1] = (X[:, 2:] - X[:, :-2]) / 2, X[:, -1] - X[:, -2]
        D[0, 0], D[1, 0] = 0, X[1, 1]
        return D

    def lay(self):
        X = self.X
        l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(X)))])
        S = math.asinh(l[-1] / self.a)
        v = np.sinh(np.linspace(0, S, int(S * self.a / self.h) + 1)) * self.a
        v[-1] = l[-1]
        ll = np.concatenate([-l[2:0:-1], l])

        def f(A, o):
            return PchipInterpolator(ll, np.concatenate([o * A[2:0:-1], A]))(v)
        self.X, self.q = np.stack([f(X[0], 1), f(X[1], -1)]), f(self.q, 1)
        self.X[1, 0] = 0
        D = self.d(self.X)
        self.p = self.q * self.L(self.X[0])[0] * np.stack([-D[1], D[0]])
        self.p[:, -1] = 0

    def rates(self, X, p):
        D, (L, Lx) = self.d(X), self.L(X[0])
        D2 = (D * D).sum(0)
        e = np.sqrt(L * L * D2 + (p * p).sum(0))
        V, E, r = p / e, np.diff(X), (p[:, 1:] + p[:, :-1]) / 2
        Lh = self.L((X[0, 1:] + X[0, :-1]) / 2)[0]
        J, G = Lh * Lh * E / np.sqrt(Lh * Lh * (E * E).sum(0) + (r * r).sum(0)), np.zeros_like(X)
        G[:, 1:-1], G[0, 0] = J[:, 1:] - J[:, :-1], 2 * J[0, 0]
        G[0] -= L * Lx * D2 / e
        V[1, 0], G[1, 0], V[:, -1], G[:, -1] = 0, 0, 0, 0
        return V, G

    def go(self, k=4):
        dt = 0.3 * self.h
        for _ in range(k):
            X, p = self.X, self.p
            a = self.rates(X, p)
            b = self.rates(X + dt / 2 * a[0], p + dt / 2 * a[1])
            c = self.rates(X + dt / 2 * b[0], p + dt / 2 * b[1])
            d = self.rates(X + dt * c[0], p + dt * c[1])
            self.X = X + dt / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
            self.p = p + dt / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
            self.t += dt
            for A in (self.X, self.p):
                A[:, 2:-2] -= 0.02 * (A[:, 4:] - 4 * A[:, 3:-1] + 6 * A[:, 2:-2] - 4 * A[:, 1:-3] + A[:, :-4])
        D = self.d(self.X)
        self.q = (self.p[1] * D[0] - self.p[0] * D[1]) / ((D * D).sum(0) * self.L(self.X[0])[0])
        self.lay()

    def energy(self):
        D, r = np.diff(self.X), (self.p[:, 1:] + self.p[:, :-1]) / 2
        L = self.L((self.X[0, 1:] + self.X[0, :-1]) / 2)[0]
        return np.sqrt(L * L * (D * D).sum(0) + (r * r).sum(0)).sum()


def string(law, P):
    def L(x):
        b = P / (x * x)
        u = law.u(b)
        return x * x * u, 2 * x * (u - law.bu(b))
    return L


def stroke(P, D, law, join="edge", fall=0.0, end=12.0):
    """E gone at once; the two planes joined straight ('edge') or along the old face ('face'), at rest or falling in"""
    T0 = edge(P, D, law)
    sh = sheets(np.array([T0]), P, law, far=(end + 4) * 1.02, n=1200, path=True)[2]
    y, T = np.array([q[0] for q in sh]), np.array([float(np.ravel(q[1])[0]) for q in sh])
    R, v, x0, z0 = np.sqrt(1 + y * y), np.linspace(0, 1, 300)[:-1], math.cos(T0), math.sin(T0)
    mid = np.stack([np.cos(v * T0), np.sin(v * T0)]) if join == "face" else np.stack([x0 + 0 * v, z0 * v])
    C = np.concatenate([mid, np.stack([R * np.cos(T), R * np.sin(T)])], 1)
    l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C)))])
    w = np.sinh(np.linspace(0, math.asinh(l[-1] / 2), 1200)) * 2
    C = np.stack([np.interp(w, l, C[0]), np.interp(w, l, C[1])])
    for _ in range(40):                                              # round the corner off over some hundredths
        C[:, 1:-1] = (C[:, :-2] + 2 * C[:, 1:-1] + C[:, 2:]) / 4
    C[1, 0] = 0
    s = Tube(C, string(law, P))
    if fall:
        g = fall * np.sqrt(np.clip(1 - s.X[1] / z0, 0, 1)) * (s.X[0] < 1.05)
        s.q = g / np.sqrt(1 - g * g)
        s.lay()
    E0, top = s.energy(), 0.0
    while s.t < end:
        s.go()
        x = s.X[0].min()
        top = max(top, P / x**2)
        if not x > 0.1 or x > 3:
            break
    return "opens" if x > 3 else "shuts" if not x > 0.1 else "stands", s.t, top, abs(s.energy() / E0 - 1)


def gap(b, law):
    """planes' distance over the root of the lines at which an empty tube stands, lines b at its waist"""
    L0 = float(law.u(b))
    f = lambda v: 2 * v / math.sqrt(((1 + v * v) ** 2 * float(law.u(b / (1 + v * v) ** 2)) / L0) ** 2 - 1)
    return 2 * (quad(f, 0, 1, limit=200)[0] + quad(f, 1, np.inf, limit=200)[0]) / math.sqrt(b)


# ------------------------------------------------------------------------------------------------------------- the checks
def h01(mut=False):
    """the solver gives back 834's table with the old law; two roads for the pull; the pull is the slope of the energy"""
    want = {0.6: (2.5, 1.8, 0.7, 0.2, 0.7), 0.7: (3.4, 2.8, 2.1, 1.6, 1.8), 0.85: (4.7, 4.4, 3.8, 3.5),
            1.0: (6.1, 5.8, 5.4, 5.1), 1.2: (7.7, 7.5, 7.2), 1.35: (8.9, 8.7)}
    law = OLD if not mut else Law("x", OLD.u, lambda b: 0.8 * OLD.bu(b))
    fam, off = family(list(want), law), []
    for (P, row), c in zip(want.items(), fam):
        off += [abs(hold(c, D) - w) for D, w in zip((0.5, 0.8, 1.2, 1.6, 2.0), row)]
    T, P = np.array([0.5, 0.52]), 0.7
    z, F, sh = sheets(T, P, PLAIN, path=True, n=2000)
    y, A, W = np.array([q[0] for q in sh]), np.array([q[1] for q in sh]), np.array([q[2] for q in sh])
    i, R = -1, math.sqrt(1 + y[-1] ** 2)
    q = (R + y[i]) / 2
    sl = (q / R * np.sin(A[i]) + q * np.cos(A[i]) * W[i]) / (q / R * np.cos(A[i]) - q * np.sin(A[i]) * W[i])
    slope = 4 * PI * ((q * np.cos(A[i])) ** 2 * sl - q * np.sin(A[i]) / (2 * q))
    # Hamilton and Jacobi: energy inside a fixed width, its change over the change of height there, is the force there
    E, Z, G, Xc, r, t = [], [], [], 20.0, np.sqrt(1 + y * y), np.log(y)
    for j in (0, 1):
        x, X = (r + y) / 2 * np.cos(A[:, j]), r * np.cos(A[:, j])
        e = CubicSpline(t, y * y / r * X**2 * PLAIN.u(P / X**2) * np.sqrt(1 + (r * W[:, j]) ** 2)).antiderivative()
        end = brentq(lambda v: CubicSpline(t, x)(v) - Xc, 2, 5, xtol=1e-13)
        E.append(float(e(end))), Z.append(float(CubicSpline(t, (r + y) / 2 * np.sin(A[:, j]))(end)))
        G.append(F[j] / 4 / PI + Z[-1] / (2 * Xc))
    hj = (E[1] - E[0]) / (Z[1] - Z[0]) / (sum(G) / 2)
    return max(off) < 0.13 and abs(slope / F - 1).max() < 1e-3 and abs(hj - 1) < 0.003, \
        "834's 24 holds come back within %.2f; the pull by its slope far off and by the sum agree to %.0e; energy's " \
        "slope over the pull %.4f" % (max(off), abs(slope / F - 1).max(), hj)


def h02(mut=False):
    """plain light: the hold, s c, and the crowding at the edge"""
    Ps = (0.35, 0.5, 0.6, 0.7, 0.85, 1.0, 1.2, 1.35)
    law = PLAIN if not mut else OLD
    fam = family(Ps, law)
    tab = {P: [(hold(c, D), at(c, D), math.degrees(at(c, D, 3))) for D in (0.5, 0.8, 1.2, 1.6, 2.0)]
           for P, c in zip(Ps, fam)}
    ok = near(tab[0.7][2][0], 3.36, 0.01) and near(tab[1.0][4][0], 8.10, 0.01) and near(tab[1.35][0][0], 10.85, 0.01)
    ok &= all(v[0] > 0 for P in Ps[2:] for v in tab[P])
    swing = [2 * PI * math.sqrt(e / k) for e in EA for k in (11, 1)]
    return ok, "; ".join("P %.2f: %s" % (P, ", ".join("%.1f (%.2f, %.0f deg)" % v for v in r)) for P, r in tab.items()) \
        + ".  One swing at 11 and at 1 s c: %s beats" % two(swing)


def h03(mut=False):
    """least lines that hold, most lines before the plane ripples, at each distance"""
    a, b = least(PLAIN if not mut else early(0.5), np.linspace(0.2, 0.62, 29)), least(OLD, np.linspace(0.25, 0.7, 29))
    Ps = np.linspace(0.85, 1.41, 29)
    v = [[at(c, D) for D in DIST] for c in family(Ps, PLAIN)]
    most = [float(np.interp(S2, [r[i] for r in v], Ps)) for i in range(len(DIST))]
    far = max(2 * float(np.interp(S2, c[2], c[0])) for c in family(np.linspace(0.3, 0.7, 9), PLAIN))
    ok = near(max(a), 0.507, 0.01) and near(a[-1], 0.29, 0.02) and near(most[-1], 1.023, 0.01)
    ok &= all(x < y for x, y in zip(a, b)) and near(far, 2.50, 0.01)
    return ok, "at D %s: least, plain %s; old law %s; most, plain %s.  Planes at most %.2f c apart under b = 1.41" % (
        ", ".join("%.1f" % d for d in DIST), *(", ".join("%.2f" % x for x in q) for q in (a, b, most)), far)


def h04(mut=False):
    """near planes, weak lines, any law: hold = (16 pi/5)(P^2 - D^2/2), exact to first order"""
    R = sp.symbols("R", positive=True)
    four = sp.integrate(1 / (3 * R**2) - (R**2 - 1) / (2 * R**4) - (R**2 - 1) ** 2 / (8 * R**6), (R, 1, sp.oo))
    lines = sp.integrate(1 / R**4 + (R**2 - 1) / (2 * R**6), (R, 1, sp.oo)) / 2
    # energy over 4 pi: lines P^2 z^2 + four z^4, z = D/2; hold = 2 d2E/dz2
    z, P = sp.symbols("z P")
    form = sp.expand(2 * sp.diff(4 * sp.pi * (lines * P**2 * z**2 + four * z**4), z, 2))
    D = 2 * z
    same = sp.simplify(form - sp.Rational(16, 5) * sp.pi * (P**2 - D**2 / (2 if not mut else 3))) == 0
    num = []
    for law in (PLAIN, OLD, early(0.3)):
        d, c = 0.06, family([0.08], law, 0.06, 40)[0]
        num.append(hold(c, d) / (16 * PI / 5 * (0.08**2 - d * d / 2)))
    return same and four == sp.Rational(-1, 15) and lines == sp.Rational(1, 5) and max(abs(v - 1) for v in num) < 0.02, \
        "parts %s and %s; least lines = distance/sqrt 2.  Three laws, lines 0.08, distance 0.06, over the formula: %s" % (
            lines, four, ", ".join("%.3f" % v for v in num))


def h05(mut=False):
    """a plane that answers at least cost: u <= 1 + b^2/2, b u' <= b^2, pull across >= 1 - b^2/2; and for one and the same
    shape plain light pulls the hole hardest"""
    rng, b, ok, low = np.random.default_rng(3), np.linspace(0.01, 4, 400), True, 9.0
    for _ in range(300):
        law = drawn_law(rng)
        u, bu = law.u(b), law.bu(b)
        if mut:
            u, bu = 1 + b * b / 2 + b**4 / 9, b * b + 4 * b**4 / 9
        ok &= (u <= 1 + b * b / 2 + 1e-4).all() and (bu <= b * b + 1e-4).all() and (u - bu >= 1 - b * b / 2 - 2e-4).all()
        first = b[u - bu <= 1e-9]
        low = min(low, first[0] if len(first) else 9.0)
    # a made-up plane with an inside of its own, one number q that eats the lines: least cost over q
    q = np.linspace(-6, 6, 4001)[:, None]
    u = (1 + 0.3 * q * q + 0.1 * q**4 + b * b / 2 / (1 + q + 0.5 * q * q)).min(0)
    ok &= bool((np.diff(np.diff(u) / np.diff(b * b)) < 1e-6).all())
    # the pull of one shape sums u - 2 (u - b u') N, N the pace of clocks, 0 to 1: plain light less any law, at both ends
    for _ in range(100):
        law = drawn_law(rng)
        du, dv = b * b / 2 - (law.u(b) - 1), b * b - law.bu(b)
        ok &= (du > -1e-4).all() and (2 * dv - du > -2e-4).all()
    worst_case = min(float((b * b / 2 - (law.u(b) - 1)).min()) for law in (PLAIN, OLD, early(0.2)))
    return ok and worst_case > -1e-12, \
        "300 laws drawn: none weighs more, grows faster, or lets go across the lines sooner than plain light (b = " \
        "1.414); a plane with an inside of its own obeys too (concave in b^2)"


def h06(mut=False):
    """laws drawn at random: none holds better than plain light at the same lines and distance"""
    rng, Ps, top, n = np.random.default_rng(8), (0.3, 0.5, 0.7, 0.9, 1.1, 1.3), -9.0, 0
    ref, worse = family(Ps, PLAIN), 0.0
    for j in range(14):
        law = drawn_law(rng)
        if mut:
            law = Law("x", lambda b: 1 + b * b / 2 + b**4 / 9, lambda b: b * b + 4 * b**4 / 9)
        for c, r in zip(family(Ps, law), ref):
            for D in np.arange(0.2, 2.3, 0.15):
                if at(r, D) < S2 and math.isfinite(hold(c, D)):
                    n += 1
                    top, worse = max(top, hold(c, D) - hold(r, D)), min(worse, hold(c, D) - hold(r, D))
    return top < 0.02, "%d comparisons, 14 laws: over plain light by at most %.3f s c, under it by up to %.0f" % (
        n, top, -worse)


def h07(mut=False):
    """how many lines if light does fade: by what share q the lines still grow at b = 1; no end for laws that fade early"""
    rows = {q: least(worst(q if not mut else 1 - q), np.linspace(0.2, t, 29)) for q, t in ((0.8, 0.8), (0.5, 1.3), (0.3, 2.3))}
    far = [least(early(a), np.linspace(0.2, t, 41))[3] * math.sqrt(a) for a, t in ((0.1, 1.6), (0.01, 5.0))]
    ok = near(max(rows[0.8]), 0.565, 0.03) and near(rows[0.5][-1], 1.0, 0.03) and near(far[0], far[1], 0.15)
    return ok, "least lines at D %s: %s.  Laws that fade from b^2 = a on ask for %.2f, %.2f over root a at D 1.2" % (
        ", ".join("%.1f" % d for d in DIST), "; ".join("q %.1f: %s" % (q, ", ".join("%.2f" % v for v in r))
                                                     for q, r in rows.items()), *far)


def h08(mut=False):
    """dents, 0 to 60 lobes, plain light"""
    old = [falls(edge(0.7, 2.0, OLD), 0.7, OLD, l, flip=mut) for l in range(4)]
    bad = [falls(math.radians(70), 0.03, OLD, l, flip=mut) for l in range(3)]
    # the form against a direct sum over the ball, for a law that is neither
    law, t, wt = early(0.3), *np.polynomial.legendre.leggauss(40)
    R, T0, W, P, f, fy, a, ay = 1.3, 0.6, -0.2, 0.9, 0.7, -0.4, 0.5, 0.3
    Y, Yt = math.sqrt(5) * (3 * t * t - 1) / 2, -math.sqrt(5) * 3 * t * np.sqrt(1 - t * t)

    def dens(e):
        X, dy, dq = R * np.cos(T0 + e * f * Y), W + e * fy * Y, e * f * Yt
        h, B = (1 + R * R * dy**2, R * R * dy * dq, X**2 + R * R * dq**2), (P + 6 * e * a * Y, e * ay * Yt)
        det = (h[0] * h[2] - h[1] ** 2) * X**2
        return float((wt / 2 * np.sqrt(det) * law.u(np.sqrt((h[0] * B[0] ** 2 + 2 * h[1] * B[0] * B[1] + h[2] * B[1] ** 2)
                                                            / det))).sum())
    X0, v, e = R * math.cos(T0), dict(f=f, fy=fy, a=a, ay=ay), 1e-3
    b0, up = P / X0**2, lambda q: law.bu(q) / q
    us = law.u(b0), up(b0), (up(b0 + e) - up(b0 - e)) / 2 / e
    form = sum(float(g(R, T0, W, P, 6, b0, (1 + R * R * W * W) * X0**4, *us)) * v[p] * v[q]
               for (p, q), g in forms(mut).items())
    direct = (dens(e) + dens(-e) - 2 * dens(0)) / 2 / e / e
    shapes, lobes = ((0.35, 0.5), (0.5, 1.6), (0.35, 2.0), (1.0, 2.0), (1.28, 1.2), (1.38, 0.5)), (0, 1, 2, 3, 5, 60)
    n, b = [], []
    for P, D in shapes:
        T = edge(P, D, PLAIN)
        b.append(P / math.cos(T) ** 2)
        n.append(sum(falls(T, P, PLAIN, l, flip=mut) for l in lobes))
    T = edge(1.41, 2.0, PLAIN)
    over = [falls(T, 1.41, PLAIN, l, flip=mut) for l in lobes]
    return near(form, direct, 1e-5) and not any(old) and bad == [1, 0, 0] and not any(n) and over[:5] == [0] * 5 and over[-1] > 2, \
        "form %.5f, direct sum %.5f.  Old law: %s, and %s with few lines and a high edge, as 834 has it.  Plain light, edges at b %s: ways of " \
        "falling %s.  At b %.2f: %s" % (form, direct, old, bad, ", ".join("%.2f" % v for v in b), n, 1.41 / math.cos(T) ** 2, over)


def h09(mut=False):
    """over b = sqrt 2 a plain plane would rather fold: least weight sqrt 2 b; the hold then"""
    lam, out = np.linspace(1, 6, 50001), []
    for b in (1.0, 1.5, 2.5, 5.0):
        out.append(float((lam * PLAIN.u(b / lam if not mut else b * lam)).min()) / float(FOLDED.u(b)))
    fam, rows = family((1.2, 1.35), FOLDED), []
    for c in fam:
        rows.append([hold(c, D) for D in (1.2, 1.6, 2.0)])
    b = 1.6
    grow = math.sqrt((b * b / 2 - 1) / (1 + b * b / 2))             # of light's speed, for short ripples
    return max(abs(v - 1) for v in out) < 1e-4 and near(rows[1][2], 10.93, 0.01), \
        "least over folded areas = sqrt 2 b to %.0e.  Folded, the hold at 1.2, 1.6, 2.0 c: P 1.2: %s; 1.35: %s.  At b 1.6 " \
        "a ripple c/10 long grows e-fold in %.2f beats" % (max(abs(v - 1) for v in out),
                                                           *(", ".join("%.1f" % v for v in r) for r in rows),
                                                           0.1 / 2 / PI / grow)


def h10(mut=False):
    """a round dent with plain light dies"""
    left = []
    for P, D in ((1.0, 1.6), (0.5, 2.0), (0.35, 2.0), (1.02, 2.0), (0.5, 0.5)):
        r = round_dent(P, D, PLAIN, -14.0 if not mut else -1.0)     # broken: the face throws it back
        left.append(r[-1] / r[0])
    return max(left) < 0.05, "left after 12 to 15 beats: %s" % ", ".join("%.3f" % v for v in left)


def h11(mut=False):
    """E gone at one stroke: empty tubes, which stand; with plain light and whole lines none can shut"""
    law = PLAIN if not mut else FOLDED
    bs = np.linspace(0.5, 1.3, 33)
    g = [min(gap(b, w) for b in bs) for w in (OLD, PLAIN)]
    runs = [(P, D, stroke(P, D, law)) for P, D in ((0.5, 2.0), (0.7, 2.0), (1.0, 1.6), (1.2, 1.2), (1.3, 0.8))]
    hard = [(0.3, 2.2, j, f, stroke(0.3, 2.2, law, j, f)) for j, f in (("face", 0), ("edge", 0), ("edge", 0.9))]
    hard.append((0.5, 2.0, "edge", 0.9, stroke(0.5, 2.0, law, "edge", 0.9)))
    soft = [stroke(0.3, 2.2, FOLDED, "face")[0], stroke(0.5, 2.0, FOLDED, "edge", 0.9)[0],
            stroke(0.7, 2.0, FOLDED, "edge", 0.9)[0]]
    drift = max([r[2][3] for r in runs] + [r[4][3] for r in hard[1:]])
    # a waist x0 costs at least P^2/(2 (x0 + s)^2) a length, in all P^2/x0 for both halves: no end as x0 goes to nought
    s, x0 = sp.symbols("s x0", positive=True)
    cost = sp.integrate(1 / (2 * (x0 + s) ** 2), (s, 0, sp.oo))
    ok = near(g[0], 3.708, 1e-3) and near(g[1], 3.933, 2e-3) and all(r[2][0] == "opens" for r in runs)
    ok &= soft == ["shuts", "shuts", "opens"]
    return ok and all(r[4][0] != "shuts" for r in hard) and drift < 3e-3 and sp.simplify(cost - 1 / (2 * x0)) == 0, \
        "an empty tube stands from %.2f roots of the lines on (old law %.2f).  At rest: %s.  Few lines and far planes, or " \
        "falling in at 0.9 of light's speed: %s; energy kept to %.0e.  If the plane may fold: %s" % (
            g[1], g[0], ", ".join("P %.1f, D %.1f %s by %.1f" % (P, D, r[0], r[1]) for P, D, r in runs),
            ", ".join("P %.1f, D %.1f %s %s (b to %.0f)" % (P, D, j if not f else "falling", r[0], r[2])
                      for P, D, j, f, r in hard), drift, ", ".join(soft))


def h12(mut=False):
    """E let go slowly: the hole shrinks to the share m, its lines stay: when do they crowd to b = sqrt 2?"""
    out = []
    for P, D in ((0.5, 2.0), (0.7, 1.6), (0.5, 1.6), (0.6, 1.2), (1.0, 1.2), (0.5, 0.5)):
        ms = np.linspace(0.25, 1, 40)
        b = []
        for m, c in zip(ms, family(P / ms if not mut else P * ms, PLAIN)):
            v = at(c, D / math.sqrt(m))
            b.append(v if math.isfinite(v) else 9.0)
        out.append((P, D, float(np.interp(-S2, [-v for v in b], ms))))
    return near(out[0][2], 0.69, 0.03) and near(out[-1][2], 0.37, 0.04), "share of E left when the plane begins to " \
        "ripple: " + ", ".join("P %.1f, D %.1f: %.2f" % v for v in out)


def h13(mut=False):
    """no lines at all: the planes throw the hole off to one of them; how fast"""
    c = family([0.0], BARE, 1.3, 260)[0]
    K = {D: hold(c, D) * (1 if not mut else -1) for D in (0.5, 0.8, 1.0, 1.2)}
    top = 2 * c[0][-1]
    beat = [q[0] / CL for q in SIZE]
    fold, fall = [], []
    for e, m, t, (r, _) in zip(EA, MASS, beat, SIZE):
        for D in (0.5, 1.2):
            w = math.sqrt(abs(K[D]) / e)
            start = math.sqrt(HB / (2 * m * w / t)) / r              # the least spread quanta allow
            fold.append(1 / w), fall.append(math.log(0.5 / start) / w)
    write = [v / t for w, t in zip(WRITE, beat) for v in w]
    short = [write[0] / fall[0], write[2] / fall[2]]
    ok = all(v < 0 for v in K.values()) and near(top, 1.333, 0.01) and 1e5 < fall[1] < 1e6 and short[0] > 1e12
    return ok, "bare planes reach the hole up to %.2f c apart; hold %s.  E-fold %s beats; set as exactly as quanta allow " \
        "it lies on one plane after %s beats.  A write: %s beats, %s times as long.  In 49 beats a shift grows by %.1e; " \
        "%.1e" % (top, ", ".join("%.1f at %.1f" % (v, D) for D, v in K.items()), two(fold), two(fall), two(write, "%.1e"),
                 two(short), 49 / fold[1], 49 / fold[3])


def h14(mut=False):
    """what else might hold it, against the 1 to 16 s c of the fall"""
    R = sp.symbols("R", positive=True)
    y = sp.sqrt(R**2 - 1)
    d = lambda f: sp.diff(f, R) * y / R                              # d/dy
    T = 1 / R if not mut else 1 / R**2                               # a straight plane past the middle, small shift
    stream = sp.simplify(-d(d(T)) + d(T) / y - 3 * y / R**2 * d(T))
    plane = sp.simplify(d(d(T)) + (1 / y + 3 * y / R**2) * d(T) + 2 * T / R**2)
    beat = [q[0] / CL for q in SIZE]
    r = [1.47 * e / (2 * w[0] / t * 4 * PI * 0.7) for e, w, t in zip(EA, WRITE, beat)]     # stream and glow, over push
    strip = [10 * 2 * c / e for c, e in SIZE]                        # 769's field, one need high, ten times over
    bulk = [4 * a * (c / e) ** 2 for a, (c, e) in zip(EA, SIZE)]
    bits = [7 * 0.1**2 / 2 / e for e in EA]                          # rise of energy that would do, over E
    ratio = (4 * PI * math.sqrt(EPS0) / QE) / (4 * PI * math.sqrt(MU0) / (2 * PI * HB / QE))
    shove = [math.sqrt(3) * x / (w[0] / t) / math.sqrt(1 / e)        # glow's kicks (READ: 2e4; 7e5 c sideways, free)
             for x, w, t, e in zip((2e4, 7e5), WRITE, beat, EA)]
    snap = [math.sqrt(HB * CL / (QE * math.sqrt(p / EPS0))) / c for p, (c, _) in zip(PUSH, SIZE)]
    return stream == 0 and plane == 0 and max(r) < 1e-9 and near(ratio, 68.5, 1e-3) and max(snap) < 1e-3, \
        "a stream along the planes: nought to first order (%s); its size %s of the push.  769's field at most %s s c; the " \
        "bulk's bend %s.  Shared bits: their energy must rise by %s E for a shift of 0.1 c.  Electric lines: %.1f times as " \
        "many charges, and pairs torn out on a length of %s c.  Kicks in depth, lines at 1 s c: %s c" % (stream, two(r), two(strip), two(bulk), two(bits), ratio,
                                                                 two(snap), two(shove))


def draw(c, h):
    return np.sign(h) * np.interp(abs(h), c[0], c[1])


def capped(Ps, law, cap):
    out = []
    for z, F, b, _ in family(Ps, law, 1.35, 120):
        end = min(float(z[-1]), float(np.interp(cap, b, z)))         # where the edge's crowding reaches the cap
        h = np.linspace(0, end, 120)
        out.append((h, CubicSpline(z, F)(h)))
    return out


def h15(mut=False):
    """unlike sides: a steady pull of the bulk, pi^2 (1 - t)/(1 + t); unlike push, one count of lines; unlike lines"""
    Ps = np.linspace(0.02, 1.38, 120)
    tab, rows = {"old": capped(Ps, OLD, 1.4), "plain": capped(Ps, PLAIN if not mut else OLD, S2)}, {}
    for name, fam in tab.items():
        best = []
        for D in (0.5, 1.0, 1.6, 2.0):
            m = 0.0
            for c in fam:
                if c[0][-1] > D / 2:
                    sh = np.linspace(0, c[0][-1] - D / 2, 300)
                    B = draw(c, D / 2 + sh) - draw(c, D / 2 - sh)
                    j = np.nonzero(np.diff(B) <= 0)[0]
                    m = max(m, float(B[j[0]] if len(j) else B[-1]))
            best.append((1 - m / PI**2) / (1 + m / PI**2))
        rows[name] = best

    def lowest(D, push):
        low = 1.0
        for i in range(6, 120, 4):
            for lam in np.linspace(1, 0.04, 97):
                P2 = Ps[i] / math.sqrt(lam) if push else Ps[i] * lam
                if P2 > Ps[-1] or P2 < Ps[0]:
                    break
                a, b = tab["plain"][i], tab["plain"][int(round((P2 - Ps[0]) / (Ps[1] - Ps[0])))]
                h = np.linspace(D / 4, 3 * D / 4, 240)              # the hole between the planes, in the middle half
                h = h[(h <= a[0][-1]) & (D - h <= b[0][-1])]
                if len(h) > 2 and lam < low:
                    net = draw(a, h) - (lam if push else 1) * draw(b, D - h)
                    if ((net[:-1] <= 0) & (net[1:] > 0)).any():
                        low = lam
        return low
    push, lines = [lowest(D, True) for D in (0.5, 1.0, 1.6, 2.0)], [lowest(D, False) for D in (0.5, 1.0, 1.6, 2.0)]
    ok = all(near(a, b, 0.03) for a, b in zip(rows["old"], (0.48, 0.67, 0.91)))
    ok &= all(near(a, b, 0.03) for a, b in zip(rows["plain"], (0.27, 0.43, 0.64, 0.80)))
    return ok, "t at least, D 0.5, 1.0, 1.6, 2.0: old law %s (839: 0.48, 0.67, 0.91); plain %s.  One plane's push over the " \
        "other's, the hole still in the middle half: at least %s; its lines %s" % (
            *(", ".join("%.2f" % v for v in rows[k]) for k in ("old", "plain")), ", ".join("%.2f" % v for v in push),
            ", ".join("%.2f" % v for v in lines))


def h16(mut=False):
    """the count of charges: the unit asks for the least charge and the push only"""
    unit = [4 * PI * c * c * math.sqrt(MU0 * p) / (2 * PI * HB / QE) for p, (c, _) in zip(PUSH, SIZE)]
    a, most = (0.290, 0.505), (1.394, 1.023)
    n = [u * v for u in unit for v in (a[0], a[1], most[1], most[0])]
    tev = [math.sqrt(HB * CL * CL * QE * math.sqrt(MU0 * p)) / QE / 1e12 for p in PUSH]
    # at such fields a line is hypercharge's: 1/alpha_Y at the field's own scale, over 137
    alpha = [(127.95 * (1 - 0.2312) - 41 / (12 * PI) * math.log(t * 1e3 / 91.19)) / 137.036 for t in tev]
    more = [1 / math.sqrt(v) for v in alpha]
    # pole pairs, both as points: rest energy^2 over pull; cores of the old law and of the folded one
    core = quad(lambda x: math.sqrt(x**4 + 1) - x * x, 0, 60)[0] + 0.5 / 60
    x = 2**-0.25
    fold = quad(lambda v: S2 - v * v, 0, x)[0] + quad(lambda v: 0.5 / v**2, x, np.inf)[0]
    bar = [(fold / core) ** 2 * (b / math.sqrt(1 + b * b)) / b for b in (0.6, 1.0, 1.4)]
    if mut:
        unit = [u * 2 for u in unit]
    ok = near(unit[0], 1.4e9, 0.01) and near(unit[1], 5.4e7, 0.01) and near(fold, 8 / 3 * x**3, 1e-9)
    return ok, "lines for b = 1: %s.  Least and most, over 0.5 to 2.0 c: %s; for all those distances at once %s.  Field %s " \
        "TeV, so %s times as many.  What stands before a pair, plain over old, at b 0.6, 1.0, 1.4: %s" % (
            two(unit, "%.3g"), two((n[0], n[3], n[4], n[7]), "%.2g"), two((n[1], n[2], n[5], n[6]), "%.2g"),
            two(tev, "%.0f"), two(more, "%.2f"), ", ".join("%.2f" % v for v in bar))


CHECKS = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14, h15, h16]


def run(mut):
    bad, t0 = 0, time.time()
    for f in CHECKS:
        t1 = time.time()
        try:
            ok, note = f(mut)
        except Exception as x:                                       # a crash is no pass, and for a broken copy no catch
            ok, note = mut, "crashed: %r" % x
        good = bool(ok) != mut
        bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if good else "BAD")
        print("%-4s%s (%.1f s) %s" % (f.__name__, word, time.time() - t1, "" if mut and good else note), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "broken copies caught" if mut else "checks pass",
                                   time.time() - t0))
    return bad


def words():
    print("the changes of words have been carried (WORDS-994M.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """the page's form, and every old text of 'Words to change' standing once in its file"""
    here = os.path.dirname(os.path.abspath(__file__))
    there = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
    page = open(os.path.join(here, "MIDHOLD-994.md"), encoding="utf-8").read()
    L, bad = page.rstrip("\n").split("\n"), []
    text = [l for l in L if not l.startswith("|")]
    if len(text) > 90:
        bad.append("%d lines" % len(text))
    bad += ["line %d has %d" % (i + 1, len(l)) for i, l in enumerate(L) if not l.startswith("|") and len(l) > 121]
    if "No second reader yet." not in "\n".join(L[1:3]) or not [l for l in L[2:] if l.strip()][0:8]:
        bad.append("head")
    last = page.split("**For M, in plain words.**")[-1]
    if "?" in last or len(last.split()) > 120:
        bad.append("for M: %d words" % len(last.split()))
    n = 0
    for row in (l for l in L if l.startswith("| `")):
        name = re.match(r"\| `([^`]+)`", row).group(1)
        body = open(os.path.join(there, name), encoding="utf-8").read()
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", row):
            n += 1
            old = old.replace("⏎", "\n")
            if body.count(old) != 1:
                bad.append("%s: %d times: %s" % (name, body.count(old), old[:60]))
            if old == new:
                bad.append("no change: " + old[:60])
        if row.count("«") != 2 * len(re.findall(r"«[^«»]*» → «[^«»]*»", row)):
            bad.append("marks: " + row[:60])
    print("%d lines without tables, %d texts tried, %d words for M: %s" % (
        len(text), n, len(last.split()), "; ".join(bad) if bad else "all good"))
    return len(bad)


if __name__ == "__main__":
    a = set(sys.argv[1:])
    if "--words" in a:
        sys.exit(1 if words() else 0)
    both = not {"--selftest", "--mutants"} & a
    n = run(False) if both or "--selftest" in a else 0
    n += run(True) if both or "--mutants" in a else 0
    sys.exit(1 if n else 0)
