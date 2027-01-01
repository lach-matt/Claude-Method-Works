#!/usr/bin/env python3
"""CHECK-MIDHOLD-994: second reader's own sums on what holds the one hole midway between the two planes.
Own code (numpy, scipy, sympy); nothing is taken from midhold_994.py or onehole_834.py.  Page: CHECK-MIDHOLD-994.md.

Units: hole's radius c = 1, light speed 1 (a beat is 1), s = half a plane's push = 1.  y = sqrt(R^2 - 1); T latitude;
x = R cos T; P lines in c^2; b = P/x^2; D the planes' distance.  A sheet with lines weighs 1 + u(b) an area; plain light
u = b^2/2.  Still sheet by Hamilton's two equations: p = y R x^2 (1 + u) T'/S, p' = -y S sin T d/dx[x^2 (1 + u)].
exact:    k02, k03, k10's stream and pull, k12      computed: k01, k04, k05, k08, k09, k11, k13, k14
estimate: k06's hypercharge and limit, k07's start, k10's sizes
READ:     834's and the page's tables; write 0.22 us; 0.23 ms (CHECK-EDGE-850); Born-Infeld scale over 100 GeV
          (arXiv 1703.08450, abstract); the electroweak change near 1e20 T (2206.14008, abstract)
assumed:  Einstein's law in the bulk, thin round sheets held far off.
Closed here: how shares are found or read; coupled sides; what sends the stream to one side; quiet faces.
Run: --selftest, --mutants, --words; no argument: the first two.
"""
import math
import os
import re
import sys
import time
from fractions import Fraction
from functools import lru_cache

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PI, S2 = math.pi, math.sqrt(2)
CL, GN, HB, QE, MU0, EPS0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI, 8.8541878e-12
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))                   # c and ell, m
WEIGHT = [PI**2 * e / c for c, e in SIZE]                            # E in s c^3
PUSH = [3 * CL**4 / (8 * PI * GN * e * e) for _, e in SIZE]          # s, J/m^3


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


class Law:
    def __init__(self, u, du):
        self.u, self.du = u, du


PLAIN = Law(lambda b: b * b / 2, lambda b: b)
OLD = Law(lambda b: math.sqrt(1 + b * b) - 1, lambda b: b / math.sqrt(1 + b * b))
BARE = Law(lambda b: 0.0, lambda b: 0.0)


def worst(q):
    return Law(lambda b: q * b * b / 2 if b < 1 else q / 2 + q * (b - 1), lambda b: q * b if b < 1 else q)


def mu(x, P, L):
    return x * x * (1 + L.u(P / x**2))


def dmu(x, P, L):
    b = P / x**2
    return 2 * x * (1 + L.u(b) - b * L.du(b))


# ------------------------------------------------------------------------------------------------------- a still sheet
@lru_cache(maxsize=20000)
def sheet(T0, P, L=PLAIN, far=200.0, shape=False):
    """height far off and pull on the hole (s c^2) of the sheet that meets the face square at latitude T0"""
    e, x0 = 1e-3, math.cos(T0)
    a = -math.tan(T0) * x0 * dmu(x0, P, L) / mu(x0, P, L) / 4

    def f(y, v):
        T, p = v
        R = math.sqrt(1 + y * y)
        x = R * math.cos(T)
        q = p / (y * R * mu(x, P, L))
        if abs(R * q) >= 1 or x <= 0:
            return [0.0, 0.0]
        S = 1 / math.sqrt(1 - R * R * q * q)
        return [q * S, -y * S * math.sin(T) * dmu(x, P, L)]

    def turns(y, v):
        R = math.sqrt(1 + y * y)
        return 0.9999 - abs(v[1] / (y * mu(R * math.cos(v[0]), P, L)))

    def axis(y, v):
        return 1.56 - abs(v[0])
    turns.terminal = axis.terminal = True
    so = solve_ivp(f, (e, far), [T0 + a * e * e, 2 * a * e * e * mu(x0, P, L)], rtol=1e-8, atol=1e-10, method="DOP853",
                   events=(turns, axis), t_eval=None if shape else [far / 2, far], dense_output=shape)
    if shape:
        return so.sol
    if so.status != 0:
        return None
    o = []
    for y, (T, p) in zip(so.t, so.y.T):
        R = math.sqrt(1 + y * y)
        x, z, q = R * math.cos(T), R * math.sin(T), p / (y * R * mu(R * math.cos(T), P, L))
        W = q / math.sqrt(1 - R * R * q * q)
        sl = (y / R * math.sin(T) + x * W) / (y / R * math.cos(T) - z * W)
        o.append((x * x * sl, z + x * sl, x))
    (f1, z1, x1), (f2, z2, x2) = o                                   # the far end taken to no end
    return (z2 * x2**2 - z1 * x1**2) / (x2**2 - x1**2), 4 * PI * (f2 * x2 - f1 * x1) / (x2 - x1)


@lru_cache(maxsize=4000)
def table(P, L=PLAIN, top=1.3, n=24, cap=None):
    """pull against height for one count of lines, as far as the height grows (and the crowding stays under cap)"""
    if cap:
        top = math.acos(math.sqrt(P / cap)) if P < cap else 0.01
    z, F = [0.0], [0.0]
    for T in np.linspace(top / n, top, n):
        r = sheet(float(T), P, L)
        if r is None or r[0] <= z[-1]:
            break
        z.append(r[0]), F.append(r[1])
    return CubicSpline(z, F), z[-1]


def edge(D, P, L=PLAIN):
    a = 1e-4
    while True:
        r = sheet(a + 0.05, P, L)
        if r is None or a > 1.5:
            return None
        if r[0] >= D / 2:
            return brentq(lambda t: sheet(t, P, L)[0] - D / 2, a, a + 0.05, xtol=1e-9)
        a += 0.05


def hold(D, P, L=PLAIN, d=1e-3):
    T = edge(D, P, L)
    if T is None:
        return math.nan
    a, b = sheet(T + d, P, L), sheet(T - d, P, L)
    return 2 * (a[1] - b[1]) / (a[0] - b[0])


def closed(z0):
    """a plane that has come off the hole and closed for itself, its tip at z0 (flat drawing): height far off, pull"""
    def f(s, v):
        X, Z, a = v
        r = math.hypot(X, Z)
        g = 1 / (2 * r**3) / (1 - 1 / (4 * r * r)) - 1 / r**3 / (1 + 1 / (4 * r * r))
        return [math.cos(a), math.sin(a), -math.sin(a) * (g * X / r + 2 / X) + math.cos(a) * g * Z / r]
    k = (1 / (2 * z0**3) / (1 - 1 / (4 * z0 * z0)) - 1 / z0**3 / (1 + 1 / (4 * z0 * z0))) / 3
    so, o = solve_ivp(f, (1e-4, 300), [1e-4, z0, k * 1e-4], rtol=1e-9, atol=1e-11, method="DOP853", t_eval=[150, 300]), []
    for X, Z, a in so.y.T:
        x = X * (1 + 1 / (4 * (X * X + Z * Z)))
        o.append((x * x * math.tan(a), Z + X * math.tan(a), X))
    (f1, z1, x1), (f2, z2, x2) = o
    return (z2 * x2**2 - z1 * x1**2) / (x2**2 - x1**2), 4 * PI * (f2 * x2 - f1 * x1) / (x2 - x1)


# ------------------------------------------------------------------------------------------------------- dents, own form
@lru_cache(maxsize=1)
def form():
    """second order in a dent f Y of the latitude and a shift a Y of the lines, plain light: coefficients of f, f', a, a'"""
    y, T, W, P, f, g, a, h, L, e, Y, G = sp.symbols("y T W P f g a h L e Y G")
    R2 = 1 + y**2
    Ty, T1, By, B1, x2 = W + e * g * Y, e * f * G, P + e * a * Y, e * h * G / L, R2 * sp.cos(T + e * f * Y) ** 2
    S = x2 * sp.sqrt(1 + R2 * Ty**2 + R2 * T1**2 / x2)
    E = y / sp.sqrt(R2) * (S + (By**2 + x2 * B1**2 + R2 * (Ty * By + T1 * B1) ** 2) / (2 * S))
    Q = sp.diff(E, e, 2).subs(e, 0) / 2
    Q, v = Q.subs({G: 0, Y: 1}) + L * Q.subs({Y: 0, G: 1}), (f, g, a, h)
    return [[sp.lambdify((y, T, W, P, L), sp.diff(Q, p, q), "numpy") for q in v] for p in v]


def dents(T0, P, l, n=150, far=50.0, sign=1.0):
    """ways in which a dent of l lobes (l > 0) lowers the energy, the plane far off held"""
    yy = np.sinh(np.linspace(0, math.asinh(4 * far), n + 1)) / 4
    m, d = (yy[1:] + yy[:-1]) / 2, np.diff(yy)
    T, p = sheet(T0, P, PLAIN, far * 1.01, True)(np.maximum(m, 1e-3))
    R = np.sqrt(1 + m * m)
    q = np.where(m < 1e-3, 0, p / (m * R * ((R * np.cos(T)) ** 2 + P * P / 2 / (R * np.cos(T)) ** 2)))
    W, K, i, half = q / np.sqrt(1 - R * R * q * q), np.zeros((2 * n + 2, 2 * n + 2)), np.arange(n), np.full(n, 0.5)
    part = ((0, half, half), (0, -1 / d, 1 / d), (n + 1, half, half), (n + 1, -1 / d, 1 / d))
    for j in range(4):
        for k in range(4):
            c = np.broadcast_to(form()[j][k](m, T, W, P * (1 if sign > 0 else 1.9), l * (l + 1)), m.shape) * d
            for A in (0, 1):
                for B in (0, 1):
                    np.add.at(K, (part[j][0] + i + A, part[k][0] + i + B), c * part[j][1 + A] * part[k][1 + B])
    K = np.delete(np.delete((K + K.T) / 2, n, 0), n, 1)
    s = 1 / np.sqrt(np.abs(np.diag(K)))
    return int((np.linalg.eigvalsh(K * s[:, None] * s) < -1e-10).sum())


# ------------------------------------------------------------------------------------------------------------ the checks
def k01(mut=False):
    """834's table by the old law, and the page's by plain light"""
    o = {(0.5, 0.6): 2.5, (1.2, 0.7): 2.1, (1.6, 1.0): 5.1, (2.0, 0.7): 1.8}
    p = {(0.5, 0.35): 0.3, (0.8, 0.5): 0.9, (1.2, 0.7): 3.4, (1.6, 1.0): 7.7, (2.0, 0.5): 2.3, (1.2, 0.35): -3.6,
         (0.5, 1.35): 10.9}
    a = max(abs(hold(*k, OLD if not mut else PLAIN) - v) for k, v in o.items())
    b = max(abs(hold(*k) - v) for k, v in p.items())
    return a < 0.1 and b < 0.06, "off by at most %.2f (834; 0.04 is its far end) and %.2f (the page)" % (a, b)


def k02(mut=False):
    """any law, any count of lines: nearby planes hold.  Energy of a small shift z is z^2/2 times 4 pi times the least of
    the integral of m f h'^2 + 2 b u' h^2/R^2, h = 1 far off: a sum of squares"""
    out = []
    for L, P in ((PLAIN, 1.0), (OLD, 1.3), (worst(0.3), 0.8)):
        def f(R, v):
            b = P / R**2
            return [v[1] / (R * R * (1 + L.u(b)) * (1 - 1 / R**2)), 2 * b * L.du(b) * (1 if not mut else -1) * v[0] / R**2]
        e = 1e-6
        k = 2 * P * L.du(P)
        so = solve_ivp(f, (1 + e, 4000), [1 + k * e / 2 / (1 + L.u(P)), k * e], rtol=1e-9, atol=1e-12)
        out.append((8 * PI * so.y[1, -1] / so.y[0, -1], hold(0.01, P, L, 1e-3)))
    return all(a > 0 and near(a, b, 3e-3) for a, b in out), "by the squares and by the sheets: " + ", ".join(
        "%.3f, %.3f" % v for v in out)


def k03(mut=False):
    """near planes, weak lines: E/4pi = P^2 z^2/5 - z^4/15, by whole numbers; then hold = (16 pi/5)(P^2 - D^2/2)"""
    lines = (Fraction(3, 2) / 3 - Fraction(1, 2) / 5) / 2
    # sheet sin T = z/R: R^2 [1 - z^2/R^2]^(1/2) ([1 - z^2/R^4]^(1/2) - 1), less the disc it loses
    four = Fraction(1, 4) / 3 - Fraction(1, 8) / 5 - Fraction(1, 3) * Fraction(3, 8)
    two = -Fraction(1, 2) + Fraction(1, 3) * Fraction(3, 2)
    D, P = 0.05, 0.05 if not mut else 0.07
    v = hold(D, 0.05, PLAIN, 2e-4) / (16 * PI / 5 * (P * P - D * D / 2))
    return lines == Fraction(1, 5) and four == Fraction(-1, 15) and two == 0 and near(v, 1, 0.01), \
        "parts %s, %s, %s; solver over the formula %.4f" % (lines, two, four, v)


def k04(mut=False):
    """least lines that hold, most lines under b = sqrt 2"""
    L, lo, hi = PLAIN if not mut else OLD, [], []
    for D, a, b in ((0.5, 0.28, 0.35), (1.0, 0.44, 0.54), (1.5, 0.45, 0.62), (2.0, 0.28, 0.33)):
        lo.append(brentq(lambda P: hold(D, P, L), a, b, xtol=1e-3) if not mut or D < 1.2 else 0.6)
        hi.append(brentq(lambda P: P / math.cos(edge(D, P)) ** 2 - S2, 0.9, 1.41, xtol=1e-3))
    return all(near(a, b, 0.015) for a, b in zip(lo + hi, (0.314, 0.480, 0.496, 0.290, 1.394, 1.329, 1.214, 1.023))), \
        "at 0.5, 1, 1.5, 2 c: least %s; most %s" % tuple(", ".join("%.3f" % v for v in w) for w in (lo, hi))


def k05(mut=False):
    """dents under plain light, 1 to 60 lobes"""
    out = []
    for D, P in ((0.5, 0.32), (1.0, 1.33), (1.5, 0.5), (2.0, 0.30), (2.0, 1.02)):
        T = edge(D, P)
        out.append([dents(T, P, l, sign=-1 if mut else 1) for l in (1, 2, 3, 5, 14, 60)])
    T = edge(1.0, 1.6)
    over = dents(T, 1.6, 60)
    return not any(map(any, out)) and over > 0, "ways of falling %s; at b %.2f, 60 lobes: %d" % (
        out, 1.6 / math.cos(T) ** 2, over)


def k06(mut=False):
    """from lines to charges, tesla and TeV; what known light makes of it"""
    B = [math.sqrt(MU0 * s) for s in PUSH]
    unit = [4 * PI * c * c * b / (2 * PI * HB / QE) for b, (c, _) in zip(B, SIZE)]
    tev = [math.sqrt(HB * CL**2 * QE * b) / QE / 1e12 for b in B]
    f = 2 if mut else 1
    n = (0.290 * unit[1] * f, 1.394 * unit[0] * f)
    weigh = [(127.95 * (1 - 0.2312) - 41 / (12 * PI) * math.log(t * 1e3 / 91.19)) / 137.036 for t in tev]
    known = (n[0] / math.sqrt(weigh[1]), n[1] / math.sqrt(weigh[0]))
    gev4 = (1e9 * QE) ** 4 / (HB * CL) ** 3
    scale = [(s / gev4) ** 0.25 / 1e3 for s in PUSH]
    late = [0.3 * (t / 0.1) ** 2 * u for t, u in zip(scale, unit)]
    ok = near(B[0], 6.4e27, 0.01) and near(B[1], 4.0e23, 0.01) and near(n[0], 1.56e7, 0.005) and near(n[1], 1.95e9, 0.01)
    ok &= near(known[0], 1.9e7, 0.03) and near(known[1], 2.4e9, 0.02) and near(scale[1], 8.9, 0.01)
    return ok, "b = 1: %.1e; %.1e T, %.0f; %.1f TeV.  Charges %.2g to %.2g; lines weigh %.2f; %.2f of plain ones there, so " \
        "%.2g to %.2g.  Push's own scale %.0f; %.1f TeV.  Fading from 0.1 TeV on would ask %.0e; %.0e" % (
            *B, *tev, *n, *weigh, *known, *scale, *late)


def k07(mut=False):
    """the fall without lines, from the least start quanta allow, to half a radius"""
    K = [hold(D, 1e-9, BARE) for D in (0.5, 1.0, 1.2)]
    t, x = [], []
    for E, s, (c, _), w in zip(WEIGHT, PUSH, SIZE, (0.22e-6, 0.23e-3)):
        m = E * s * c**3 / CL**2
        for k in (K[0], K[2]):
            r = math.sqrt(-k / E)
            start = math.sqrt(HB / (2 * m * r * CL / c)) / c
            t.append(math.log((0.5 if not mut else 5e9) / start) / r)
        x.append(w * CL / c / t[-2])
    ok = near(K[0], -1.348, 0.005) and near(K[1], -7.354, 0.005) and near(t[1], 1.9e5, 0.05) and near(t[2], 1.5e7, 0.05)
    return ok and min(x) > 1e13, "hold of bare planes %s; %s beats; a write is %.1e; %.1e times as long" % (
        ", ".join("%.1f" % k for k in K), ", ".join("%.1e" % v for v in t), *x)


def k08(mut=False):
    """where a hole goes that isn't held: bare planes push it at every height, so it doesn't stop at one"""
    sg = -1 if mut else 1
    f, top = table(1e-9, BARE)
    z = np.linspace(0.02, top, 60)
    push = [closed(v) for v in (0.8, 0.9, 1.0, 1.2, 1.5, 2.0, 3.0, 6.0)]
    far = closed(10.0)[1]
    shove = CubicSpline(*zip(*push))
    alone = []                                                       # one plane with lines, the other closed beyond
    for D in (0.5, 2.0):
        best = -9.0
        for P in (0.7, 0.9, 1.0, 1.1, 1.2, 1.3):
            g, zm = table(P, cap=S2)
            h = np.linspace(0, zm, 200)
            best = max(best, float((g(h) + sg * shove(np.maximum(D + h, push[0][0]))).max()))
        alone.append(best)
    rest = []
    for P, D in ((0.2, 0.5), (0.3, 1.0), (0.4, 1.0)):                # fewer lines than the least
        g, zm = table(P)
        h = np.linspace(D - zm if zm < D else -0.9 * zm + 0 * D, D / 2 - 1e-6, 3000)
        h = h[(np.abs(h) < zm) & (D - h < zm)]
        net = -np.sign(h) * g(np.abs(h)) + g(D - h)
        j = np.nonzero((net[:-1] > 0) & (net[1:] <= 0))[0]
        rest.append(round(float(h[j[0]]), 2) if len(j) else None)
    ok = bool((sg * f(z) < 0).all()) and near(far, -PI**2 / 2, 0.01) and max(alone) < 0
    return ok and rest[:2] == [None, None] and near(rest[2], -0.15, 0.1), \
        "a bare plane's pull is under nought up to its reach, %.2f c (%.2f); closed planes push with %.1f to %.1f, far off " \
        "pi^2/2.  Lines 0.2 at 0.5 c, 0.3 and 0.4 at 1 c: rests at %s over our plane.  One plane alone, the other closed: " \
        "short by %.1f to %.1f" % (top, float(f(top)), -push[0][1], -push[-1][1], rest, -alone[0], -alone[1])


def k09(mut=False):
    """how alike a plane's two sides must be: pi^2 (1 - t)/(1 + t) against the most the planes draw back"""
    out = []
    for D in (0.5, 1.0, 1.6, 2.0):
        m = 0.0
        for P in (0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1):
            g, zm = table(P, cap=S2 if not mut else 1.0)
            if zm > D / 2:
                h = np.linspace(0, zm - D / 2, 400)
                n = g(D / 2 + h) - np.sign(D / 2 - h) * g(np.abs(D / 2 - h))
                m = max(m, float(n.max()))
        out.append((1 - m / PI**2) / (1 + m / PI**2))
    return all(near(a, b, 0.01) for a, b in zip(out, (0.271, 0.435, 0.659, 0.81))), "%s at 0.5, 1, 1.6, 2 c" % ", ".join(
        "%.3f" % v for v in out)


def k10(mut=False):
    """the other holders: 769's field, the bulk, the stream, electric lines; and what the lines themselves weigh"""
    strip = [-4 * PI**2 * c / e for c, e in SIZE]                     # stretch^4 = cos(wy), w^2 = 16/ell^2, for k = 1
    R, z = sp.symbols("R z", positive=True)
    ray = sp.simplify(sp.diff(z / R if not mut else z / R**2, R) + z / R**2)      # a light ray past the middle: T = z/R
    still = sp.simplify(sp.diff((R**4 - R**2) * sp.diff(1 / R, R), R) + 2 * R**2 / R)
    q = math.sqrt(EPS0) / QE / (math.sqrt(MU0) / (2 * PI * HB / QE))
    own = [4 * PI * 1.394**2 / e for e in WEIGHT]                     # two planes, 2 pi P^2 each
    return ray == 0 and still == 0 and near(q, 68.5, 1e-3) and near(strip[0], -5e-7, 0.02) and max(own) < 1e-7, \
        "769's field at one need: %.0e; %.0e s c, a push.  Stream on a bare plane: nought.  Electric: %.1f times as many. " \
        "The lines weigh %.0e; %.0e E" % (*strip, q, *own)


def k11(mut=False):
    """laws that fade: the page's worst law, and my own drawn ones"""
    want, out = {(0.8, 1.2): 0.56, (0.5, 1.2): 0.71, (0.8, 2.0): 0.56, (0.5, 2.0): 1.0}, {}
    for (q, D), w in want.items():
        L, v, Ps = worst(q if not mut else q / 2), [], (w * 0.95, w, w * 1.05)
        for P in Ps:
            g, zm = table(P, L)
            v.append(float(2 * g(D / 2, 1)) if D / 2 < zm else -9.0)
        out[q, D] = float(np.interp(0, v, Ps))
    rng, low = np.random.default_rng(994), 9.0
    lb = np.linspace(-5, 3, 600)
    for _ in range(5):                                               # u' goes as b^n, n from 0 to 1, u'(1) = 0.5
        n = rng.uniform(0, 1, 5)[np.searchsorted(np.sort(rng.uniform(-2.5, 1.5, 4)), lb)]
        l = np.concatenate([[0], np.cumsum((n[1:] + n[:-1]) / 2 * np.diff(lb))])
        up, b = np.exp(np.minimum(l - np.interp(0, lb, l) + math.log(0.5), lb)), np.exp(lb)
        u = b[0] * up[0] / 2 + np.concatenate([[0], np.cumsum((up[1:] + up[:-1]) / 2 * np.diff(b))])
        L = Law(lambda x, u=u: float(np.interp(math.log(x), lb, u)) if x > b[0] else x * x / 2,
                lambda x, up=up: float(np.interp(math.log(x), lb, up)) if x > b[0] else x)
        for D, P in ((1.2, 0.72), (2.0, 1.02)):
            g, zm = table(P, L, 1.2, 14)
            if D / 2 < zm:
                low = min(low, float(2 * g(D / 2, 1)))
    return all(near(out[k], w, 0.02) for k, w in want.items()) and low > 0, "least lines %s; five drawn laws with the " \
        "worst one's lines hold with %.1f or more" % (", ".join("%.2f" % v for v in out.values()), low)


def k12(mut=False):
    """a second ground for 'no law weighs more than plain light': ripples of light across the lines run at b u''/u' of
    light's speed squared, and that is at most 1 just when u is concave in b^2"""
    b, n, q = sp.symbols("b n q", positive=True)
    u = sp.Function("u")
    gap = sp.simplify(sp.diff(sp.diff(u(b), b) / (2 * b), b) - sp.diff(u(b), b) / (2 * b * b) * (
        b * sp.diff(u(b), b, 2) / sp.diff(u(b), b) - 1))
    fast = lambda w: max(float((b * sp.diff(w, b, 2) / sp.diff(w, b)).subs(b, v)) for v in (0.3, 1.0, 2.0))
    a, c, d = fast(b**2 / 2), fast(sp.sqrt(1 + b**2)), fast(b**2 / 2 + b**4 / (9 if not mut else -900))
    return gap == 0 and a == 1 and c < 1 and d > 1, "plain %.0f, old %.2f, one that weighs more %.2f" % (a, c, d)


def k13(mut=False):
    """the empty tube stands from 3.93 roots of the lines on"""
    def gap(b, L):
        m = lambda x: mu(x, b, L) / mu(1.0, b, L)
        f = lambda v: 2 * v / math.sqrt(m(1 + v * v) ** 2 - 1)
        return 2 * (quad(f, 0, 1)[0] + quad(f, 1, np.inf)[0]) / math.sqrt(b)
    g = [min(gap(b, L) for b in np.linspace(0.6, 1.2, 31)) for L in ((PLAIN, OLD) if not mut else (OLD, PLAIN))]
    return near(g[0], 3.933, 1e-3) and near(g[1], 3.708, 1e-3), "%.3f; old law %.3f" % tuple(g)


def k14(mut=False):
    """planes of unlike push, 1 c apart: the weaker may have 0.15 of the stronger's"""
    low = 1.0
    for P in (0.45, 0.5, 0.55):
        for lam in (0.13, 0.14, 0.15, 0.16, 0.18):
            P2 = P / math.sqrt(lam) if not mut else P
            if P2 > 1.38:
                continue
            (f, a), (g, b) = table(P, cap=S2), table(round(P2, 4), cap=S2)
            h = np.linspace(0.25, 0.75, 400)
            h = h[(h < a) & (1 - h < b)]
            if len(h) > 3:
                net = f(h) - lam * g(1 - h)
                if ((net[:-1] <= 0) & (net[1:] > 0)).any():
                    low = min(low, lam)
    return 0.13 < low < 0.17, "least push of the weaker %.2f" % low


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14]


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
        print("%-4s%s (%.1f s) %s" % (f.__name__, ("caught" if good else "MISSED") if mut else ("ok" if good else "BAD"),
                                      time.time() - t1, "" if mut and good else note), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "broken copies caught" if mut else "checks pass",
                                   time.time() - t0))
    return bad


def words():
    print("the changes of words have been carried (WORDS-994M.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """my page's form; every old text stands once in its file"""
    here = os.path.dirname(os.path.abspath(__file__))
    there = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
    page = open(os.path.join(here, "CHECK-MIDHOLD-994.md"), encoding="utf-8").read()
    L, bad = page.rstrip("\n").split("\n"), []
    text = [v for v in L if not v.startswith("|")]
    bad += ["%d lines" % len(text)] if len(text) > 60 else []
    bad += ["line %d has %d" % (i + 1, len(v)) for i, v in enumerate(L) if not v.startswith("|") and len(v) > 121]
    bad += ["no " + w for w in ("**The verdict.**", "What falls or changes, strongest first", "What stands",
                                "Words to change", "**For M, in plain words.**") if w not in page]
    last, n = page.split("**For M, in plain words.**")[-1], 0
    if "?" in last or len(last.split()) > 110:
        bad.append("for M")
    for row in (v for v in L if v.startswith("| `")):
        name = re.match(r"\| `([^`]+)`", row).group(1)
        base = os.path.join(here, "..", "H") if name == "MIDHOLD-994.md" else there
        body = open(os.path.join(base, name), encoding="utf-8").read()
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", row)
        for old, new in pairs:
            n += 1
            old = old.replace("⏎", "\n")
            if body.count(old) != 1 or old == new:
                bad.append("%s: %d times: %s" % (name, body.count(old), old[:60]))
        if row.count("«") != 2 * len(pairs) or not pairs:
            bad.append("marks: " + row[:60])
    print("%d lines without tables, %d texts tried, %d words for M: %s" % (
        len(text), n, len(last.split()), "; ".join(bad) if bad else "all good"))
    return len(bad)


if __name__ == "__main__":
    arg = set(sys.argv[1:])
    if "--words" in arg:
        sys.exit(1 if words() else 0)
    both = not {"--selftest", "--mutants"} & arg
    n = run(False) if both or "--selftest" in arg else 0
    n += run(True) if both or "--mutants" in arg else 0
    sys.exit(1 if n else 0)
