#!/usr/bin/env python3
"""CHARGES-1005: can the magnetic charges that the one hole's hold needs (MIDHOLD-994) be calculated or derived, and what
does known law say of light in such fields (item 1005, 2).  Own code; numpy, scipy, sympy.  Page: CHARGES-1005.md.

Units: hole's radius c = 1, light speed 1 (a beat is 1), s = half a plane's push = 1, as in midhold_994.py.  P: lines in
c^2; b: how dense they are, u = 1 + b^2/2 for plain light; N1: charges for b = 1 on a ball of c.
Light's strength: a volume with H weighs H^2 K/2, H = 2 pi x lines on an area (exact, no scale in it), K = 1/g^2.
exact:    c01, c02, c03, c13, the closed form in c11
computed: c04, c05, c07 (one loop), c08, c09, c10, c12          estimate: c06, c11's use, c14 to c16
READ:     one pole's weight and the tries of a write only to compare (WEIGHT-677, OPEN-CHARGES-761); masses and strengths
          at the Z's weight (measured); 0.576508 - 0.313923 i (hep-th/0512257, p. 6)
Run: --selftest, --mutants, --lean (Charges1005.lean and its false copies), --words; no argument: the first three.
"""
import csv
import glob
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from functools import lru_cache

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PI = math.pi
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI
AL, LP, EPL = 1 / 137.035999, math.sqrt(HB * GN / CL**3), math.sqrt(HB * CL**5 / GN)
GEV = QE * 1e9
HBC = HB * CL / GEV                                                 # m GeV
TES = QE * CL**2 * HB * CL / GEV**2 / CL                            # e x one tesla, GeV^2
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
S = [3 * CL**4 / (8 * PI * GN * e * e) for _, e in SIZE]            # half a plane's push, J/m^3
SG = [s / GEV * HBC**3 for s in S]                                  # the same, GeV^4
RC = [c / HBC for c, _ in SIZE]                                     # the hole's radius, 1/GeV
E = [3 * PI * CL**4 * c * c / (8 * GN * e) for c, e in SIZE]        # J
WRITE = ((0.22e-6, 0.43e-6), (0.23e-3, 0.46e-3))                    # seconds (READ, CHECK-EDGE-850)
LINE = 2 * PI * HB / QE                                             # one line, Wb
N1 = [4 * PI * c * c * math.sqrt(MU0 * s) / LINE for (c, _), s in zip(SIZE, S)]
MZ, MW, MH, VEV = 91.19, 80.38, 125.2, 246.2


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------- light's law from the known kinds, one loop
def loop_half(x):
    """x coth x - 1 - x^2/3, over x^3"""
    return -x / 45 + 2 * x**3 / 945 if x < 0.02 else ((x / math.tanh(x) if x < 300 else x) - 1 - x * x / 3) / x**3


def loop_none(x):
    """x / sinh x - 1 + x^2/6, over x^3"""
    return 7 * x / 360 - 31 * x**3 / 15120 if x < 0.02 else ((x / math.sinh(x) if x < 300 else 0) - 1 + x * x / 6) / x**3


def loop(a, spin=0.5):
    """what one charged kind adds to a volume's weight, over (qH)^2; a = weight^2/(qH); strength told at its own weight"""
    f = loop_half if spin else loop_none
    v = quad(lambda t: f(math.exp(t)) * math.exp(2 * t / 2 - a * math.exp(t)), -12, math.log(60 / a) + 2, limit=400)[0]
    return v / (8 * PI**2) if spin else -v / (16 * PI**2)


@lru_cache(maxsize=None)
def consts():
    """the numbers beside the logarithm for a kind with no weight, spin half and none"""
    a = 1e-9
    return -loop(a) * 24 * PI**2 + math.log(a), -loop(a, 0) * 96 * PI**2 + math.log(a)


WEYL = [(6, 1 / 6), (3, 2 / 3), (3, 1 / 3), (2, 1 / 2), (1, 1.0)] * 3        # how many, hypercharge
HIGGS = [(2, 1 / 2)]
BETA = sum(n * y * y for n, y in WEYL) / 2 / (12 * PI**2) + sum(n * y * y for n, y in HIGGS) / (48 * PI**2)
K_Z = 127.95 * (1 - 0.23122) / (4 * PI)                             # 1/g^2 of hypercharge at the Z's weight (measured)
K_FAR = 1 / (4 * PI * AL)                                           # 1/e^2 of our light far off


def K(H):
    """1/g^2 of the lines at H (GeV^2), all known kinds, no order of the weak force"""
    cd, cs = consts()
    k = K_Z - BETA * math.log(H / MZ**2)
    k -= sum(n * y * y * (math.log(y) + cd) for n, y in WEYL) / (24 * PI**2)
    return k - sum(n * y * y * (math.log(y) + cs) for n, y in HIGGS) / (48 * PI**2)


def at_b(b, s):
    """H at which the lines weigh b^2/2 of s, and K there"""
    H = b * math.sqrt(s / 7.5)
    for _ in range(40):
        H = b * math.sqrt(s / K(H))
    return H, K(H)


KB = [at_b(1, s)[1] for s in SG]
HB1 = [at_b(1, s)[0] for s in SG]
MORE = [math.sqrt(K_FAR / k) for k in KB]                           # more lines than by far light's law
STEP = BETA / sum(KB) * 2                                           # how slowly the strength drifts, per e-fold of H


# ------------------------------------------------------------------------------------ still sheets round the hole, own form
T = np.linspace(0, 1.3, 261)
PLAIN = (lambda b: 1 + b * b / 2, lambda b: b * b)
KNOWN = (lambda b: 1 + b * b / 2 * (1 - STEP * np.log(b + 1e-300)),
         lambda b: b * b * (1 - STEP * np.log(b + 1e-300)) - STEP * b * b / 2)
OLD = (lambda b: np.sqrt(1 + b * b), lambda b: b * b / np.sqrt(1 + b * b))


def sheets(P, law, far=2000.0, n=700):
    """sheets that leave the face at the latitudes T, by their momentum p = X^2 u y w/sqrt(1 + w^2), w = R dT/dy"""
    u, bu = law
    e = 1e-3
    b = P / np.cos(T) ** 2
    A, p = T + 0.0, -np.cos(T) * np.sin(T) * (u(b) - bu(b)) * e * e
    t = np.linspace(math.log(e), math.log(far), n + 1)
    h = t[1] - t[0]

    def rhs(t, A, p):
        y = math.exp(t)
        R = math.sqrt(1 + y * y)
        X = R * np.cos(A)
        b = P / X**2
        U = u(b)
        q = p / (X * X * U * y)
        g = 1 / np.sqrt(1 - q * q)
        return y * q * g / R, -2 * X * np.sin(A) * (U - bu(b)) * g * y * y
    with np.errstate(all="ignore"):
        for i in range(n):
            a = rhs(t[i], A, p)
            c = rhs(t[i] + h / 2, A + h / 2 * a[0], p + h / 2 * a[1])
            d = rhs(t[i] + h / 2, A + h / 2 * c[0], p + h / 2 * c[1])
            f = rhs(t[i] + h, A + h * d[0], p + h * d[1])
            A = A + h / 6 * (a[0] + 2 * c[0] + 2 * d[0] + f[0])
            p = p + h / 6 * (a[1] + 2 * c[1] + 2 * d[1] + f[1])
        R = math.sqrt(1 + far * far)
        X = R * np.cos(A)
        q = p / (X * X * u(P / X**2) * far)
        W = q / np.sqrt(1 - q * q) / R
        r = (R + far) / 2
        x, z = r * np.cos(A), r * np.sin(A)
        m = (r / R * np.sin(A) + x * W) / (r / R * np.cos(A) - z * W)
        a = x * x * m - z / (2 * x)
        return z + a / x + z / (4 * x * x), 4 * PI * a


@lru_cache(maxsize=None)
def family(P, law=PLAIN):
    """height far off, pull (s c^2) and the lines at the edge, as far as the height grows with the latitude"""
    z, F = sheets(P, law)
    ok = np.isfinite(z) & np.isfinite(F)
    j = len(T) if ok.all() else int(np.argmin(ok))
    d = np.nonzero(~(np.diff(z[:j]) > 0))[0]
    j = d[0] + 1 if len(d) else j
    return z[:j], F[:j], P / np.cos(T[:j]) ** 2


def hold(P, D, law=PLAIN):
    z, F, _ = family(P, law)
    return float(2 * CubicSpline(z, F)(D / 2, 1)) if D / 2 < z[-1] else math.nan


def crowd(P, D, law=PLAIN):
    z, _, b = family(P, law)
    return float(np.interp(D / 2, z, b))


# ------------------------------------------------------------------------------------------------------------------- checks
def c01(mut=False):
    """the count: three ways, one number"""
    a = [math.sqrt(6 * AL) * c * c / (e * LP) for c, e in SIZE]
    b = [8 / (3 * PI) * math.sqrt((6 if not mut else 4) * AL) * x / EPL for x in E]
    top = [2 * math.sqrt(AL) * x / EPL for x in E]                  # lines of a hole of four directions at its limit
    ok = all(near(x, y, 1e-4) and near(x, z, 1e-4) for x, y, z in zip(N1, a, b))
    ok &= near(N1[0] / top[0], 4 * math.sqrt(6) / (3 * PI), 1e-4) and near(4 * math.sqrt(6) / (3 * PI), 1.0396, 1e-4)
    return ok, "N1 = %s by the flux, sqrt(6 al) c^2/(l lP) and 0.1776 E/E_Planck; over the limit of a hole in four " \
        "directions %.4f; E %s J; field at b = 1 %s T; one line %.3e Wb" % (
            two(N1, "%.3e"), N1[0] / top[0], two(E, "%.3e"), two([math.sqrt(MU0 * s) for s in S]), LINE)


def c02(mut=False):
    """a closed skin keeps its lines, whatever goes on inside: the sides of its tiles cancel in pairs"""
    rnd = random.Random(5)
    n = 6
    tiles = []                                                      # a cube's skin, each face n x n, turned outward
    for ax in range(3):
        for side in (0, n):
            for i in range(n):
                for j in range(n):
                    def pt(a, b):
                        q = [0, 0, 0]
                        q[ax], q[(ax + 1) % 3], q[(ax + 2) % 3] = side, a, b
                        return tuple(q)
                    t = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
                    tiles.append(t if side else t[::-1])
    el, tot, one = {}, 0.0, 0.0
    for k, t in enumerate(tiles if not mut else tiles[1:]):
        v = 0.0
        for p, q in zip(t, t[1:] + t[:1]):
            key, sg = ((p, q), 1) if p < q else ((q, p), -1)
            v += sg * el.setdefault(key, rnd.gauss(0, 1))
        tot, one = tot + v, max(one, abs(v))
    return abs(tot) < 1e-12 * len(tiles) and one > 1, \
        "%d tiles: each changes by up to %.1f, all together by %.0e" % (len(tiles), one, tot)


def c03(mut=False):
    """lines that run through on one plane, in on one side and out on the other: no net count, and they hold"""
    r, th, B, d = sp.symbols("r theta B d", positive=True)
    f, g = 1 - 1 / r ** (2 if not mut else 1), r**2 + 1
    left = sp.simplify(sp.diff(f * sp.diff(g, r), r) - 2 * g / r**2)
    Br = B * sp.cos(th) * g / r**2
    Bt = -B * sp.sin(th) * sp.sqrt(f) * sp.diff(g, r) / (2 * r)
    net = sp.integrate(Br * sp.sin(th), (th, 0, sp.pi))
    rho = (Br**2 + Bt**2) / 2
    put = sp.simplify(rho - (rho - Br**2) + (rho - Bt**2) + rho)    # weight less push out plus both pushes sideways
    pull = 2 * sp.pi * sp.integrate(sp.integrate(sp.expand(sp.simplify(put)) / r**2, (r, 1, sp.oo)) * sp.sin(th), (th, 0, sp.pi))
    P = sp.symbols("P", positive=True)
    rad = 4 * sp.pi * sp.integrate(2 * (P / r**2) ** 2 / r**2, (r, 1, sp.oo))
    draw = (Br / (B * sp.cos(th))).subs(r, 1)
    ok = left == 0 and net == 0 and draw == 2 and sp.simplify(put - 2 * Br**2) == 0
    ok = ok and sp.simplify(pull - sp.Rational(224, 45) * sp.pi * B**2) == 0 and sp.simplify(rad - sp.Rational(8, 5) * sp.pi * P**2) == 0
    small = family(0.2)
    own = float(CubicSpline(small[0], small[1])(0, 1))
    return bool(ok) and near(own, 8 * PI / 5 * 0.2**2, 0.02), \
        "shape r^2 + 1 solves it, rest %s; net %s; drawn in %s-fold; pull %s, a charged hole's %s: P = %.3f B; the sheet " \
        "solver gives the charged hole's too, %.4f to %.4f" % (left, net, draw, pull, rad, math.sqrt(28 / 9), own, 8 * PI / 125)


def c04(mut=False):
    """a field with no source at a place is no stronger there than on the rim; how near its coil must sit"""
    rng = np.random.default_rng(3)
    v = rng.normal(size=(4000, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    worst = 9.0
    for _ in range(60):
        b0, A = rng.normal(size=3), rng.normal(size=(3, 3))
        A = A + A.T
        A -= np.eye(3) * np.trace(A) / 3
        q = rng.normal(size=3)
        x, y, z = v.T                                               # slope of a x(x^2 - 3 y^2) + b z(...) + c xyz
        C = np.stack([q[0] * 3 * (x * x - y * y) + q[1] * -6 * x * z + q[2] * y * z,
                      q[0] * -6 * x * y + q[1] * 0 * y + q[2] * x * z, q[1] * 3 * (z * z - x * x) + q[2] * x * y], 1)
        F = b0 + v @ A + C
        if mut:
            F = F * 0.2
        worst = min(worst, (F**2).sum(1).max() / (b0**2).sum())
    R = [[(3 * PI * e / (2 * b * b * c)) ** (1 / 3) for b in (0.16, 0.7)] for c, e in SIZE]
    return worst >= 1, "60 fields: greatest on the rim over the middle %.2f or more; the field alone outweighs E if its " \
        "coil is farther than %s c, %s m (b0 0.16; 0.7)" % (worst, "; ".join("%.0f, %.0f" % tuple(x) for x in R),
        "; ".join("%.0e, %.0e" % tuple(x * c for x in q) for q, (c, _) in zip(R, SIZE)))


def c05(mut=False):
    """let go, lines that only run through leave the hole in a few beats"""
    dx, L = 0.05, 2 if not mut else 6
    x = np.arange(-60, 90, dx)
    q = np.exp([brentq(lambda w: 1 + math.exp(w) + 0.5 * (w - math.log(2 + math.exp(w))) - v, -130, 6) for v in x])
    V = q * (2 + q) / (1 + q) ** 2 * L / (1 + q) ** 2               # (1 - 1/r^2) L/r^2, r = 1 + q
    u = np.exp(-((x - 4) / 1.0) ** 2)
    old, dt, rec = u.copy(), 0.04, []
    i = int(np.argmin(abs(x - 6)))
    for k in range(int(40 / dt)):
        new = np.zeros_like(u)
        new[1:-1] = 2 * u[1:-1] - old[1:-1] + (dt / dx) ** 2 * (u[2:] - 2 * u[1:-1] + u[:-2]) - dt * dt * V[1:-1] * u[1:-1]
        old, u = u, new
        rec.append(u[i])
    rec = np.array(rec)
    t = np.arange(len(rec)) * dt
    top = [k for k in range(1, len(rec) - 1) if abs(rec[k]) > abs(rec[k - 1]) and abs(rec[k]) >= abs(rec[k + 1]) and 14 < t[k] < 34]
    fade = -np.polyfit(t[top], np.log(np.abs(rec[top])), 1)[0]
    return near(fade, 0.313923, 0.02), "own run: they fade by e in %.2f beats (rate %.4f; READ 0.3139)" % (1 / fade, fade)


def c06(mut=False):
    """two holes that hold each other's lines: chance of such a pair out of a field, and how far apart they must be"""
    out, far, k = [], [], []
    for (c, e), x, s, kk, n, w in zip(SIZE, E, SG, KB, N1, WRITE):
        P = 0.5
        lines = P * 4 * PI * (c / HBC) ** 2 * at_b(1, s)[0] / (2 * PI)
        out.append(PI * (x / GEV) ** (2 if not mut else 1) / (lines * 2 * PI * P * math.sqrt(s * kk)))
        k.append((lines / (2 * math.sqrt(AL) * x / EPL)) ** 2)      # over the lines at the limit
        far.append((w[1] ** 2 * 8 / PI**2 * GN * 2 * x / CL**2 * (1 + k[-1])) ** (1 / 3))
    pull = [k[j] * (P / 0.5) ** 2 for j, P in ((1, 0.29), (0, 1.39))]
    return all(v > 1e36 for v in out) and pull[0] < 0.2 and pull[1] < 4, "from %.2f to %.2f for 0.29 to 1.39; " % tuple(
        pull) + "odds e^-(%s); pull of the lines over gravity's far off %s at P 0.5; apart by %s m or more for a write" % (
        two(out, "%.0e"), two(k, "%.2f"), two(far))


def c07(mut=False):
    """light's law at b = 1 and 1.41 by all known kinds: strength, pace, bend, where the plane would ripple"""
    cd, cs = consts()
    z1 = -0.1654211437004509
    txt, ok = [], near(cd, math.log(2) - 1 + 12 * z1, 1e-4) and near(BETA, 41 / (96 * PI**2), 1e-12)
    ripple = 1.4142 * (1 + (STEP if not mut else 4 * STEP) / 2)     # by hand: u - b u' = 1 - (1 - step) b^2/2
    for s, more in zip(SG, MORE):
        H, k = at_b(1, s)
        V = lambda h: h * h * K(h) / 2 / s
        hs = np.geomspace(H / 100, 20 * H, 2001)
        v = np.array([V(h) for h in hs])
        d1 = np.gradient(v, hs)
        d2 = np.gradient(d1, hs)[5:-5]
        d1q = np.gradient(d1 / (2 * hs), hs)[5:-5]
        rip = brentq(lambda h: 1 + V(h) - h * (V(h * 1.0001) - V(h * 0.9999)) / (2e-4 * h), H, 3 * H)
        ok &= d2.min() > 0 and d1q.max() < 0
        ok &= near(math.sqrt(2 * V(rip)), ripple, 0.0005)
        txt.append("H %.3g GeV^2 (%.3g TeV)^2, %.2e T of far light; K %.3f, 1/137 is 1/%.1f there; weight over far light's "
                   "law %.3f, lines x %.3f; pace 2 - %.5f; ripples at b %.4f, lines x %.4f of plain's" % (
                       H, math.sqrt(H) / 1e3, H / TES, k, 4 * PI * k, k / K_FAR, more, BETA / k, math.sqrt(2 * V(rip)),
                       rip / (math.sqrt(2) * H)))
    top = 1 / math.sqrt(K_Z - BETA * math.log((173.34 / MZ) ** 2))
    ok &= near(top, 0.35830, 0.003)                                 # READ 1307.3536, eq. 59
    txt.append("strength at the top's weight %.4f (READ 0.3583); counts: 16 million to 2.0 billion become %.2g to %.2g" % (top, 0.29 * N1[1] * MORE[1], 1.39 * N1[0] * MORE[0]))
    return ok, "; ".join(txt)


def c08(mut=False):
    """the weak force's thresholds, and how far out our field passes them; known kinds that could grow"""
    b1, b2 = MW**2 / TES, (MH if not mut else MW) ** 2 / TES
    far = [[math.sqrt(h / m**2) for m in (MH, MW)] for h in HB1]
    higgs = [(h / 2 - MH**2 / 2) for h in HB1]                      # lowest Higgs wave, its weight squared
    vac = [MH**2 * VEV**2 / 8 / s for s in SG]
    ok = near(b1, 1.1e20, 0.02) and near(b2, 2.65e20, 0.02) and min(higgs) > 0 and max(vac) < 1e-7
    sea = [(math.sqrt(h) * math.exp(-2 * PI / (11 * a))) ** 4 / s for h, s, a in zip(HB1, SG, (0.055, 0.082))]
    ok &= max(sea) < 1e-11
    return ok, "W's grow from %.2e to %.2e T; ours is %s times the upper; that lies %s c out, the lower %s c; the Higgs's " \
        "lowest wave weighs %s TeV there; the order gone costs %s of s; the strong force under %s" % (
            b1, b2, two([h / MH**2 for h in HB1]), two([f[0] for f in far], "%.0f"), two([f[1] for f in far], "%.0f"),
            two([math.sqrt(v) / 1e3 for v in higgs], "%.3g"), two(vac, "%.0e"), two(sea, "%.0e"))


def c09(mut=False):
    """the hold, by own code: 994's table for plain light, and by the known kinds' law"""
    want = {(0.5, 0.5): 1.7, (0.7, 1.2): 3.4, (1.0, 2.0): 8.1, (1.0, 0.5): 7.2, (0.5, 2.0): 2.3, (0.35, 0.8): -1.1}
    off = max(abs(hold(P, D, PLAIN if not mut else OLD) - w) for (P, D), w in want.items())
    d = max(abs(hold(P, D, KNOWN) - hold(P, D)) for P, D in want)
    least = []
    for D in (0.5, 1.2, 2.0):
        g = lambda P, law: hold(P, D, law)
        least.append([brentq(lambda P: g(P, law), 0.24, 0.65, xtol=1e-3) for law in (PLAIN, KNOWN)])
    return off < 0.06 and d < 0.02, "994's holds come back within %.2f; the known kinds' law moves one by %.3f at most; " \
        "least lines at 0.5, 1.2, 2.0 c: %s" % (off, d, "; ".join("%.3f, %.3f" % tuple(v) for v in least))


def c10(mut=False):
    """what unknown kinds could do: charged ones by number, one by its weight; neutral ones tied to light's strength"""
    need = [0.4 * k * 12 * PI**2 for k in KB]                       # spin half, whole charge: lines at 0.8 of plain's pace
    lost = [0.3 * 2 * k * 12 * PI**2 * (1 if not mut else 0.1) for k in KB]
    one = {a: -2 * loop(a * a) / min(KB) for a in (0.01, 0.1, 1, 3)}
    light = [-2 * loop(MZ**2 / h) / k for h, k in zip(HB1, KB)]     # lighter ones are in the measured strength already
    BN = [math.sqrt(s) for s in SG]
    ok = min(need) > 300 and min(lost) > 400 and max(one.values()) < 0.02 and max(light) < 0.02
    tie = [b * rc for b, rc in zip(BN, RC)]
    return ok, "further kinds of whole charge, spin 0.5, until lines grow at 0.8 of plain's pace: %s; one such kind takes " \
        "off %s of the weight if it weighs 0.01, 0.1, 1, 3 of sqrt H, at most %s; a field with no charge counts if its weight times " \
        "its scale is under %s GeV^2, (%s TeV)^2, or, lighter than %s GeV, its scale under %s GeV" % (
            two(need, "%.0f"), ", ".join("%.0e" % v for v in one.values()), two(light), two(BN, "%.1e"),
            two([math.sqrt(b) / 1e3 for b in BN], "%.3g"), two([1 / r for r in RC], "%.2g"), two(tie, "%.0e"))


FOLD = math.sqrt(2) * 2**-0.25 - 2**-0.75 / 3 + 2**0.25 / 2         # the sum over a pole's field, plain light that folds
THIN = math.gamma(0.25) ** 2 / (6 * math.sqrt(PI))                  # the same by the old law


def tries(i, b, X, t):
    """ln of how many tries the field at the edge has in the time t (s), one step of charge"""
    gB = 2 * PI * b * math.sqrt(SG[i] * KB[i])
    return math.log(gB**2 / (8 * PI**3) * 4 * PI * RC[i] ** 3 / (2 * X) * t * GEV / HB)


def least_weight(i, b, t):
    """the lightest pole that lets the lines last, TeV: out of nothing it costs X - pi^2 K"""
    X = 160.0
    for _ in range(50):
        X = tries(i, b, X, t) + PI**2 * KB[i]
    return math.sqrt(2 * b * math.sqrt(SG[i] * KB[i]) * X) / 1e3, X - PI**2 * KB[i]


def own_weight(i, form):
    """a line that ends in our own sheet, TeV"""
    return 4 * PI * form * (math.sqrt(KB[i]) / 2) ** 1.5 * SG[i] ** 0.25 / 1e3


def c11(mut=False):
    """poles as things: the lightest that lets lines last; a line's end in our own sheet weighs just about that"""
    fold = quad(lambda x: math.sqrt(2) - x * x, 0, 2**-0.25)[0] + quad(lambda x: 1 / (2 * x * x), 2**-0.25, np.inf)[0]
    thin = quad(lambda x: math.sqrt(x**4 + 1) - x * x, 0, 1)[0] + quad(lambda x: 1 / (math.sqrt(1 + x**4) + 1), 0, 1)[0]
    txt, ok = [], near(fold, FOLD, 1e-7) and near(thin, THIN, 1e-6)
    for i in (0, 1):
        t = WRITE[i][0]
        w = [least_weight(i, b, t) for b in (0.6, 1, 1.41)]
        m = [own_weight(i, f) for f in (THIN, 1.18 * THIN, FOLD)]
        need = w[1][1]
        top = []
        for f, M in zip((THIN, 1.18 * THIN, FOLD), m):
            a = PI**2 * KB[i] * ((f * f if not mut else f) - 1)      # closed form at b = 1
            X = (M * 1e3) ** 2 / (2 * math.sqrt(SG[i] * KB[i]))
            ok &= near(a, X - PI**2 * KB[i], 1e-9)
            top.append(f * f / (1 + need / (PI**2 * KB[i])))
        txt.append("lightest that lasts a write at b 0.6, 1, 1.41: %s TeV (tries %.0f); over 44 beats at b 1: %.3g; own "
                   "sheet %s TeV, lasts a write to b %s" % (
                       ", ".join("%.3g" % v[0] for v in w), need, least_weight(i, 1, 44 * SIZE[i][0] / CL)[0],
                       ", ".join("%.3g" % v for v in m), ", ".join("%.2f" % v for v in top)))
    far = [PI**2 * K_FAR * (f * f - 1) for f in (THIN, 1.18 * THIN)]
    txt.append("with far light's strength the same form gives %.0f, %.0f where 677 solved 74, 113 (READ)" % tuple(far))
    return ok, "; ".join(txt)


def c12(mut=False):
    """lines on our plane alone: how near the other plane must lie for the one hole to rest with both in it"""
    z0, F0, _ = family(0.0)
    bare = CubicSpline(z0, F0)
    sg = 1 if not mut else -1

    def rests(P, D):
        z, F, _ = family(P)
        mine, h = CubicSpline(z, F), np.linspace(0, z0[-1] - D - 1e-6, 300)
        v = mine(h) + sg * bare(D + h)
        i = np.nonzero((v[:-1] < 0) & (v[1:] >= 0))[0]
        return (float(h[i[0]]) if len(i) else math.nan)
    top, at = [], []
    for P in (0.35, 0.5, 0.7, 1.0, 1.35):
        Ds = np.arange(0.05, 0.64, 0.01)
        good = [D for D in Ds if not math.isnan(rests(P, D))]
        top.append(max(good) if good else math.nan)
        at.append(rests(P, top[-1]) if good else math.nan)
    return z0[-1] > 0.66 and 0.15 < top[1] < 0.3 and top[-1] < 0.5, \
        "a bare plane reaches the hole to %.3f c; with lines on ours alone, P 0.35, 0.5, 0.7, 1.0, 1.35, the other may lie " \
        "%s c off; the hole then sits %s c beyond ours" % (z0[-1], ", ".join("%.2f" % v for v in top), ", ".join("%.2f" % v for v in at))


def c13(mut=False):
    """a hole's own field only takes lines from it; a bundle that runs through leaves at most half its b as P"""
    ok = all(abs(n - 1) < abs(n) for n in range(1, 200)) and all(abs(n + (1 if mut else -1)) <= n for n in range(1, 200))
    P = [b / 2 for b in (0.6, 1.0)]                                 # 2 pi b0 c^2 lines drawn in over 4 pi P c^2
    b0 = [0.29 / math.sqrt(28 / 9), math.sqrt(0.5)]                 # as much hold as the least P; 1.41 at the poles of the face
    run = [[b / 2 * n * m for b in b0] for n, m in zip(N1, MORE)]
    return ok, "a torn pair leaves n - 1 on the hole; all lines of a bundle b0 = 0.6, 1.0 cut on one side alone: P = " \
        "%.2f, %.2f; the edge has b = 1.2, 2.0 then; to hold without being cut, b0 %.2f to %.2f, %s lines run through" % (
            P[0], P[1], b0[0], b0[1], "; ".join("%.1e to %.1e" % tuple(v) for v in run))


def c14(mut=False):
    """the README's own light as it closes in: its field, and what it leaves on the hole by chance"""
    bf = [math.sqrt(3 * PI * e / (4 * c)) for c, e in SIZE]
    ent = [PI**2 * c**3 / (2 * e * LP**2) for c, e in SIZE]
    most = [b * n for b, n in zip(bf, N1)]
    form = [math.sqrt((9 if not mut else 8) * AL * s / PI) for s in ent]
    heat = [(b * b * s / (PI**2 * 106.75 / 30)) ** 0.25 for b, s in zip(bf, SG)]
    ch = []
    for i in (0, 1):
        k = K(heat[i] ** 2)
        g = 2 * PI * math.sqrt(k)
        ch.append([math.sqrt(2 * PI * q) * heat[i] * RC[i] / g for q in (1, g / math.sqrt(3))])
    need = [0.29 * n * m for n, m in zip(N1, MORE)]
    ok = all(near(a, b, 1e-4) for a, b in zip(most, form)) and all(c[1] < n for c, n in zip(ch, need))
    bits = [[x / math.log(2) * (q / n) ** 2.4 for q in c] for x, c, n in zip(ent, ch, need)]    # room^(1/4) against room^(2/3)
    return ok, "b %s, %s T, %s s in weight; lines through a half %s = 0.1446 sqrt(room); heat %s TeV, plane's own scale %s; " \
        "left by chance %s; least needed %s, so short %s times; enough for a README under %s bits; b = 1 at %s c" % (
            two(bf), two([b * math.sqrt(MU0 * s) for b, s in zip(bf, S)]), two([b * b for b in bf]), two(most),
            two([h / 1e3 for h in heat], "%.2g"), two([(2 * s) ** 0.25 / 1e3 for s in SG], "%.3g"),
            "; ".join("%.1e to %.1e" % tuple(c) for c in ch), two(need),
            "; ".join("%.0f to %.0f" % (n / c[1], n / c[0]) for c, n in zip(ch, need)),
            "; ".join("%.0e to %.0e" % tuple(b) for b in bits), two([math.sqrt(PI * e / (4 * c)) for c, e in SIZE], "%.0f"))


def c15(mut=False):
    """what the lines and the poles weigh beside E; the magnet that holds as many lines"""
    out = []
    for i, P in ((1, 0.29), (0, 1.39)):
        n = P * N1[i] * MORE[i]
        c, e = SIZE[i]
        out.append("%.2g lines: %.1e Wb, a tesla over %.2f mm; poles %.1e E; their field %.1e E" % (
            n, n * LINE, 2e3 * math.sqrt(n * LINE / PI), n * own_weight(i, FOLD) * 1e3 * GEV / E[i], 2 * P * P / PI * c / e))
    push = [0.29 * 2 * PI * math.sqrt(s * k) * c for s, k, c in zip(SG, KB, RC)]                # the last one's climb, GeV
    out.append("the last of the fewest climbs %s TeV, ten tesla over %s km" % (two([v / 1e3 for v in push]),
                                                                            two([v / 20.5 / 10 / 1e3 for v in push])))
    w = [8 * 0.6**2 / PI * c / e for c, e in SIZE]
    return near(PI ** (2 if not mut else 1) * SIZE[0][1] * S[0] * SIZE[0][0] ** 2, E[0], 1e-6), \
        "; ".join(out) + "; a bundle of b0 = 0.6, 4 c wide and long: %s E" % two(w)


def c16(mut=False):
    """a hole whose lines have no ends can't go below the size at which they reach the plane's limit"""
    left = [P / (1.418 if not mut else 1) for P in (0.29, 0.5, 0.7)]
    Ps, most = np.arange(0.24, 1.4, 0.04), []
    for D in (0.5, 1.2, 1.6, 2.0):
        v = np.array([crowd(P, D) if D / 2 < family(P)[0][-1] else 9 for P in Ps])
        k = int(np.argmin(v))
        most.append([float(np.interp(b, v[k:], Ps[k:])) if b >= v[k] else math.nan for b in (1.02, 1.20)])
    n = [0.29 * N1[1] * MORE[1], most[0][1] * N1[0] * MORE[0]]
    rest = []
    for c, e in SIZE:                                               # E x^2 and the lines round it, plain till they fold
        P, k = 0.5, c / (PI**2 * e)
        def W(x):
            m = max(x, math.sqrt(P / math.sqrt(2)))
            return x * x + k * 4 * PI * (P * P / (2 * m) + math.sqrt(2) * P * (m - x) - (m**3 - x**3) / 3 * (m > x))
        rest.append(min(W(x) for x in np.geomspace(1e-14, 1, 3000)))
    ok = all(near(v, 4 * FOLD * P**1.5 * c / (PI * e), 1e-3) for v, (c, e) in zip(rest, SIZE))
    ok &= near(left[0], 0.2045, 0.01) and most[0][0] < most[0][1] and math.isnan(most[3][0])
    return ok, "the lines reach the plane's limit when %s of E is left, at P 0.29, 0.5, 0.7; if the plane folds then, lines " \
        "without ends keep %s of E for good at P 0.5; most lines with b at the edge under " \
        "1.02, 1.20, at 0.5; 1.2; 1.6; 2.0 c: P %s; least to most charges %s" % (
            ", ".join("%.2f" % v for v in left), two(rest), "; ".join("%.2f, %.2f" % tuple(v) for v in most), two(n, "%.2g"))


def c17(mut=False):
    """a bigger law's charged carriers: heavier than the root of H, or the lines tear by themselves"""
    m = [math.sqrt(h) / 1e3 for h in HB1]
    Hs = [h * 1.41 for h in HB1]
    ok = all((1e3 * x) ** 2 - h * (1 if not mut else 0.5) >= -1e-6 * h for x, h in zip(m, HB1)) and \
        all(abs((1e3 * x) ** 2 - h * (1 if not mut else 0.5)) < 1e-6 * h for x, h in zip(m, HB1))
    mass = [4 * PI * x / 0.42 for x in m]
    light = [math.sqrt(sum(n * y**3 for n, y in WEYL) / 2 / (2 * PI**2) * h / k) / 1e3 for h, k in zip(HB1, KB)]
    return ok, "carriers over %s TeV at b = 1, %s at 1.41; their pole then over %s TeV (coupling squared 0.42); light with " \
        "its electric side along the lines weighs %s TeV there" % (two(m, "%.3g"), two([math.sqrt(h) / 1e3 for h in Hs], "%.3g"),
                                                               two(mass, "%.2g"), two(light, "%.2g"))


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17]
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = (glob.glob("/home/user/*/research/warp-drive/docket68") + [HERE])[0]


def selftest():
    bad = 0
    for f in CHECKS:
        t = time.time()
        ok, txt = f()
        bad += not ok
        print("%s %s %s (%.1f s)\n      %s" % ("ok  " if ok else "FAIL", f.__name__, f.__doc__, time.time() - t, txt))
    print("%d of %d hold" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    left = []
    for f in CHECKS:
        try:
            ok = f(mut=True)[0]
        except Exception:
            ok = False
        if ok:
            left.append(f.__name__)
    print("broken copies caught: %d of %d%s" % (len(CHECKS) - len(left), len(CHECKS), "; not caught: " + ", ".join(left) if left else ""))
    return len(left)


LEAN = "/root/sci/bin/lean/lean"
WRONG = (("(sides.map (fun s => - run s)).sum = 0", "(sides.map (fun s => run s)).sum = 0"),
         ("(no_poles : poles = 0) : hole = 0", "(no_poles : poles = 1) : hole = 0"),
         ("ours_b = - n ∧", "ours_b = n ∧"), ("n1 = n2 ↔ between = 0", "n1 = n2 ↔ between = 1"),
         ("(x : Int) (hx : x ∈ l) (h : x ≠ 0) :", "(x : Int) (hx : x ∈ l) (h : True) :"),
         ("(d + j - h - l) = 0", "(d + j - h + l) = 0"), ("poles = - hole := by", "poles = hole := by"),
         ("n - 1 < n := by", "n + 1 < n := by"))


def lean():
    """the Lean file is taken, each false copy refused"""
    src, bad = open(os.path.join(HERE, "Charges1005.lean"), encoding="utf8").read(), 0
    for i, (a, b) in enumerate((("", ""),) + WRONG):
        assert i == 0 or src.count(a) == 1, a
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "T.lean")
            open(p, "w", encoding="utf8").write(src.replace(a, b) if i else src)
            run = subprocess.run([LEAN, p], capture_output=True, text=True)
        good = run.returncode == 0 and "error" not in run.stdout
        bad += good == (i > 0)
    print("Lean: file taken, %d false copies refused" % len(WRONG) if not bad else "Lean: %d amiss" % bad)
    return bad


def words():
    print("the changes of words have been carried (WORDS-1005.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """form of the page and the table; old words stand once in the files they name"""
    bad = []
    page = open(os.path.join(HERE, "CHARGES-1005.md"), encoding="utf8").read()
    lines = page.rstrip("\n").split("\n")
    text = [l for l in lines if not l.startswith("|")]
    bad += ["too long: " + l[:60] for l in text if len(l) > 121]
    bad += ["%d lines of text" % len(text)] if len(text) > 100 else []
    for w in ("No second reader yet.", "**The answer.**", "## What goes against it, strongest first", "## What it does for the rows", "## Words to change"):
        bad += ["missing: " + w] if page.count(w) != 1 else []
    last = page[page.index("**For M, in plain words.**"):].split("**", 2)[2]
    bad += ["last part: %d words" % len(last.split())] if len(last.split()) > 130 else []
    bad += ["a question in the last part"] if "?" in last else []
    where = [HERE, D68, "/tmp/claude-0/s/274122499401/scratchpad/r998h/H", "/tmp/claude-0/s/274122499401/scratchpad/r998/P"]
    n = 0
    for row in page[page.index("## Words to change"):].split("\n"):
        m = re.match(r"\| `([^`]+)`", row)
        if not m:
            continue
        path = next((os.path.join(d, m.group(1)) for d in where if os.path.exists(os.path.join(d, m.group(1)))), None)
        src = open(path, encoding="utf8").read() if path else ""
        flat = " ".join(src.split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", row):
            n += 1
            k = max(src.count(old), flat.count(old))
            bad += ["%s: %d times: %s" % (m.group(1), k, old[:70])] if k != 1 else []
            bad += ["no change: " + old[:60]] if old == new else []
    rows = list(csv.reader(open(os.path.join(HERE, "CHARGES-1005.tsv"), encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    bad += ["table row %d has %d cells" % (i, len(r)) for i, r in enumerate(rows) if len(r) != len(rows[0])]
    print("text lines %d, old words checked %d, table rows %d, last part %d words; %s" % (
        len(text), n, len(rows) - 1, len(last.split()), "ok" if not bad else "; ".join(bad)))
    return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    t0 = time.time()
    r = 0
    if "--words" in a:
        r += words()
    if "--lean" in a or not a:
        r += lean()
    if "--selftest" in a or not a:
        r += selftest()
    if "--mutants" in a or not a:
        r += mutants()
    print("%.0f s" % (time.time() - t0))
    sys.exit(1 if r else 0)
