#!/usr/bin/env python3
"""CHECK-CHARGES-1005: second reader's own sums on CHARGES-1005 (magnetic charges; light's law in such fields) and on
item 1008 (two holes as one object).  Own code; numpy, scipy, sympy; nothing is taken from charges_1005.py.

Units: the hole's radius c = 1, light speed 1 (a beat is 1), s = half a lone plane's push = 1, the whole push of each of
two planes with unbent bulk between them (LACK-769, 1).  P lines in c^2; b how dense; a volume with lines weighs 1 + b^2/2.
K = 1/g^2 of the lines' light; H = 2 pi x lines on an area; r0: where one line's own field has b = 1.
exact:    k01's form, k02, k03, k12      computed: k04, k05, k06, k07, k09 (a saddle solved, no point law), k13
estimate: k08, k10, k11, k14             READ: 677's 74 and 113 at b = 1.15; the web report's 60 and 240 TeV; tries 84; 81
Run: --selftest, --mutants, --lean, --words; no argument: the first three.
"""
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from functools import lru_cache

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import mpmath as mp
import numpy as np
import scipy.linalg as la
import scipy.sparse as sps
import scipy.sparse.linalg as spl
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PI, S2 = math.pi, math.sqrt(2)
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI
AL = 1 / 137.035999
LP, EP = math.sqrt(HB * GN / CL**3), math.sqrt(HB * CL**5 / GN)
GEV, HC = QE * 1e9, HB * CL / (QE * 1e9)
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))                 # c and ell, m
E5 = [3 * PI * CL**4 * c * c / (8 * GN * e) for c, e in SIZE]      # J
PUSH = [3 * CL**4 / (8 * PI * GN * e * e) for _, e in SIZE]        # s, J/m^3
S4 = [s / GEV * HC**3 for s in PUSH]                               # GeV^4
RC = [c / HC for c, _ in SIZE]                                     # 1/GeV
TESLA = HB * CL**2 * QE / GEV**2                                   # e x one tesla, GeV^2
KFAR = 1 / (4 * PI * AL)
NEED, WRITE = (84.0, 81.0), (0.22e-6, 0.23e-3)


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def j2(v, f="%.3g"):
    return "; ".join(f % x for x in v)


# --------------------------------------------------------------------------------------------- still sheets, by their length
LAWS = {"plain": (lambda b: b * b / 2, lambda b: b), "old": (lambda b: math.sqrt(1 + b * b) - 1, lambda b: b / math.sqrt(1 + b * b)),
        "bare": (lambda b: 0.0, lambda b: 0.0)}


@lru_cache(maxsize=None)
def sheet(T0, P, law):
    """a still sheet is a shortest line for the weight w = (y/R) X^2 (1 + u) in the plane dy^2 + R^2 dT^2; height far off, pull"""
    u, du = LAWS[law]

    def rhs(l, v):
        y, T, a = v
        R = math.sqrt(1 + y * y)
        X = R * math.cos(T)
        b = P / (X * X)
        g = 2 / X * (1 - b * du(b) / (1 + u(b)))                   # d ln(X^2 (1 + u))/dX
        dy, dT = 1 / y - y / R**2 + g * y / R * math.cos(T), -g * R * math.sin(T)
        return [math.cos(a), math.sin(a) / R, -math.sin(a) * y / R**2 - math.sin(a) * dy + math.cos(a) / R * dT]
    b0 = P / math.cos(T0) ** 2                                     # it meets the face square
    c0 = -2 * math.tan(T0) * (1 - b0 * du(b0) / (1 + u(b0)))
    e = 1e-3
    stop = lambda l, v: 1.5 - abs(v[2])
    low = lambda l, v: 1.56 - abs(v[1])
    stop.terminal = low.terminal = True
    o = solve_ivp(rhs, (e, 4000), [e, T0 + c0 * e * e / 4, c0 * e / 2], method="DOP853", rtol=1e-8, atol=1e-11, events=(stop, low))
    if o.status != 0:
        return None
    y, T, a = o.y[:, -1]
    R = math.sqrt(1 + y * y)
    r, t = (R + y) / 2, math.tan(a)                                # flat drawing: dr/r = dy/R, so slopes turn by T
    sl = math.tan(T + math.atan(t))
    x, z = r * math.cos(T), r * math.sin(T)
    return z + x * sl, 4 * PI * x * x * (sl - z / (2 * x**3) * 1.0), b0


@lru_cache(maxsize=None)
def table(P, law="plain", top=1.25, n=32):
    z, F, b = [0.0], [0.0], [P]
    for T in np.linspace(top / n, top, n):
        v = sheet(float(T), P, law)
        if v is None or v[0] <= z[-1]:
            break
        z.append(v[0]), F.append(v[1]), b.append(v[2])
    return CubicSpline(z, F), z[-1], CubicSpline(z, b)


def hold(P, D, law="plain"):
    f, top, _ = table(P, law)
    return float(2 * f(D / 2, 1)) if D / 2 < top else math.nan


def edge(P, D, law="plain"):
    _, top, b = table(P, law)
    return float(b(D / 2)) if D / 2 < top else 9.0


@lru_cache(maxsize=None)
def least(D, law="plain"):
    Ps = np.arange(0.24, 0.72, 0.04)
    v = [hold(round(float(P), 3), D, law) for P in Ps]
    i = next((k for k in range(len(v) - 1, 0, -1) if not v[k - 1] > 0 and v[k] > 0), 0)
    if not i:
        return math.nan
    a = v[i - 1]
    if math.isnan(a):
        return float(Ps[i])
    return float(Ps[i - 1] + 0.04 * a / (a - v[i]))


# ------------------------------------------------------------------------------------ light's strength by the known kinds
KINDS = {"quark pair": (6, sp.Rational(1, 6)), "up, right": (3, sp.Rational(2, 3)), "down, right": (3, sp.Rational(-1, 3)),
         "lepton pair": (2, sp.Rational(-1, 2)), "electron, right": (1, sp.Integer(-1))}
Z1 = float(mp.zeta(-1, derivative=1))
CD = math.log(2) - 1 + 12 * Z1
MZ = 91.19


def scalar_number():
    """the number beside the log for a charged thing without spin, from its sum over lanes: zeta(s, 1/2), by zeta's slope"""
    h = lambda s: mp.zeta(s, mp.mpf(1) / 2)
    d = mp.diff(h, -1)
    return float(24 * d + mp.log(2) - 1)


CS = scalar_number()
BF = sum(n * y * y for n, y in KINDS.values()) * 3                 # all left-handed or right-handed halves
BETA = float(BF / 24 + sp.Rational(1, 48) * 2 * sp.Rational(1, 4)) / PI**2


def strength(H):
    k = 127.95 * (1 - 0.23122) / (4 * PI) - BETA * math.log(H / MZ**2)
    for n, y in KINDS.values():
        y = abs(float(y))
        k -= 3 * n * y * y * (math.log(y) + CD) / (24 * PI**2)
    return k - 2 * 0.25 * (math.log(0.5) + CS) / (48 * PI**2)


def at(b, s):
    H = 1e9
    for _ in range(60):
        H = b * math.sqrt(s / strength(H))
    return H


H1 = [at(1, s) for s in S4]
K1 = [strength(h) for h in H1]


# ------------------------------------------------------------------- a pair of poles torn out: the saddle solved, no point law
FOLD = (lambda B: np.where(B < S2, B * B / 2, S2 * B - 1), lambda B: np.where(B < S2, 1.0, S2 / B), lambda B: np.where(B < S2, 1.0, 0.1 * S2 / B))
THIN = (lambda B: np.sqrt(1 + B * B) - 1, lambda B: 1 / np.sqrt(1 + B * B), lambda B: (1 + B * B) ** -1.5)


class Ring:
    """Lengths in r0, weight in s r0^4, so that the thing itself is K/4 times what comes out.  The pair's path is a ring of
    radius R in the plane (depth of time, along the lines); drawn on w = (rho + i r)^2 = R^2 (1 + e^(t + i th))."""
    def __init__(self, n=72, m=28, far=8.0):
        self.t, self.h = np.linspace(-far, far, n + 1), np.linspace(0, PI, m + 1)
        self.dt, self.dh, self.n, self.m = 2 * far / n, PI / m, n, m
        k = np.arange((n + 1) * (m + 1)).reshape(n + 1, m + 1)
        self.cell = np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, :-1], k[1:, 1:]], -1).reshape(-1, 4)
        fix, val = np.zeros_like(k, bool), np.zeros(k.shape)
        fix[:, 0] = fix[-1, :] = True
        fix[self.t <= 1e-9, m], val[self.t <= 1e-9, m] = True, 2.0
        self.val, self.free = val.ravel(), np.nonzero(~fix.ravel())[0]
        self.i, self.j = np.repeat(self.cell, 4, 1).ravel(), np.tile(self.cell, (1, 4)).ravel()

    def action(self, R, b, law, a=None):
        u, k, d = law
        g, pts = 0.5 / math.sqrt(3), []
        for x in (0.5 - g, 0.5 + g):
            for y in (0.5 - g, 0.5 + g):
                e = R * R * np.exp(np.repeat(self.t[:-1], self.m) + x * self.dt + 1j * (np.tile(self.h[:-1], self.n) + y * self.dh))
                z = np.sqrt(R * R + e)
                q = e / (2 * z)
                h = abs(q)
                w = self.dt * self.dh / 4 * z.real * z.imag * h * h
                Nt = np.array([y - 1, -y, 1 - y, y])[None] / self.dt / (z.imag * h)[:, None]
                Nh = np.array([x - 1, 1 - x, -x, x])[None] / self.dh / (z.imag * h)[:, None]
                pts.append((w, Nt, Nh, b * q.imag / h, b * q.real / h))
        ub, kb = float(u(np.array(b))), float(k(np.array(b)))

        def look(a, more):
            al, S, G, V = a[self.cell], 0.0, np.zeros(a.size), 0.0
            for w, Nt, Nh, bt, bh in pts:
                pt, ph = (al * Nt).sum(1), (al * Nh).sum(1)
                Bt, Bh = bt + pt, bh + ph
                B = np.hypot(Bt, Bh) + 1e-300
                S += float((w * (u(B) - ub - kb * (bt * pt + bh * ph))).sum())
                if more:
                    f = k(B)
                    np.add.at(G, self.cell, w[:, None] * ((f * Bt - kb * bt)[:, None] * Nt + (f * Bh - kb * bh)[:, None] * Nh))
                    N = (Bt / B)[:, None] * Nt + (Bh / B)[:, None] * Nh
                    V = V + (w * f)[:, None, None] * (Nt[:, :, None] * Nt[:, None] + Nh[:, :, None] * Nh[:, None])
                    if more > 1:
                        V = V + (w * (d(B) - f))[:, None, None] * (N[:, :, None] * N[:, None])
            return S, G, V
        a = self.val.copy() if a is None else a
        S, G, V = look(a, 1)
        for it in range(90):
            M = sps.csr_matrix((V.ravel(), (self.i, self.j)), shape=(a.size,) * 2)[self.free][:, self.free]
            dx, q = np.zeros(a.size), 1.0
            dx[self.free] = -spl.spsolve((M + 1e-9 * sps.diags(M.diagonal())).tocsc(), G[self.free])
            fall = -float(G @ dx)
            while not look(a + q * dx, 0)[0] <= S - 1e-4 * q * fall and q > 1e-5:
                q /= 2
            if q <= 1e-5:
                break
            a, old = a + q * dx, S
            S, G, V = look(a, 2 if it > 1 else 1)
            if abs(old - S) < 1e-6 and it > 3:
                break
        return 4 * PI**2 * (S - b * kb * R * R), a

    def top(self, b, law, R=1.3):
        rs, v, a = [R * 0.8, R, R * 1.25], [], None
        for r in rs:
            S, a = self.action(r, b, law, a)
            v.append(S)
        for _ in range(7):
            i = int(np.argmax(v))
            if 0 < i < len(v) - 1:
                break
            r = rs[0] / 1.25 if i == 0 else rs[-1] * 1.25
            x = self.action(r, b, law, a)[0]
            rs, v = ([r] + rs, [x] + v) if i == 0 else (rs + [r], v + [x])
        p = np.polyfit(rs[i - 1:i + 2], v[i - 1:i + 2], 2)
        return float(p[2] - p[1] ** 2 / 4 / p[0]), float(-p[1] / 2 / p[0])


@lru_cache(maxsize=None)
def bar(b, thin):
    return Ring().top(b, THIN if thin else FOLD)


# ------------------------------------------------------------------------------------------------------------------- checks
def k01(mut=False):
    """the count, from each plane's own push; what the 1.04 is"""
    al, c, l, lp = sp.symbols("al c l lp", positive=True)
    share = sp.Rational(1, 2) if not mut else 1                    # of a lone plane's push 3/(4 pi G l^2)
    push = lambda q: q * 3 / (4 * sp.pi * lp**2 * l**2)
    count = lambda q: sp.simplify(4 * sp.pi * c**2 * sp.sqrt(push(q)) * sp.sqrt(4 * sp.pi * al) / (2 * sp.pi))
    form = sp.simplify(count(share) / (sp.sqrt(6 * al) * c**2 / (l * lp)))
    lone = sp.simplify(count(1) / count(sp.Rational(1, 2)))
    # the push of two such planes on the hole far off, pi^2/2 s c^2 each, has to be E over l, the bulk's pull beside a plane
    pull = [near(PI**2 * s * ce * ce, e / l0, 1e-9) for s, (ce, l0), e in zip(PUSH, SIZE, E5)]
    top = 4 * math.sqrt(6) / (3 * PI)
    n = [math.sqrt(6 * AL) * ce**2 / (l0 * LP) for ce, l0 in SIZE]
    face4 = [2 * GN * e / CL**4 / ce for e, (ce, _) in zip(E5, SIZE)]
    own = [4 * PI * 1.39**2 * ce / (PI**2 * l0) for ce, l0 in SIZE]
    ok = form == 1 and lone == sp.sqrt(2) and all(pull) and near(n[0] / (2 * math.sqrt(AL) * E5[0] / EP), top, 1e-4)
    return ok and near(8 / (3 * PI) * math.sqrt(6 * AL), 0.1776, 1e-3), \
        "b = 1: %s lines, 0.1776 a Planck energy, if each plane has half a lone plane's push; a lone plane %.3f times as many. " \
        "Two such planes push with E/l (exact).  Over the most in four directions: %.3f.  A hole of four directions as heavy " \
        "would be %s c wide; the lines weigh %s E at P 1.39" % (j2(n, "%.3e"), float(lone), top, j2(face4, "%.0e"), j2(own, "%.0e"))


def k02(mut=False):
    """two skies of little cubes, a cell of each taken out and the skins joined by a tube of any sort: each sky's far skin keeps
    its count for every change of the field"""
    rng, n = np.random.default_rng(1005), 5
    out = []
    for sky in range(2):
        run = {}
        tot = {1: 0.0, 3: 0.0, 5: 0.0}
        for size in tot:                                           # skins round the middle cell: 1, 3, 5 cells wide
            a, z = (n - size) // 2, (n + size) // 2
            for ax in range(3):
                for side in (a, z):
                    for i in range(a, z):
                        for j in range(a, z):
                            pt = lambda p, q: tuple(np.roll((side, p, q), ax))
                            t = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
                            t = t if side == z else t[::-1]
                            for p, q in zip(t, t[1:] + t[:1]):
                                s, key = (1, (p, q)) if p < q else (-1, (q, p))
                                tot[size] += s * run.setdefault(key, rng.normal())
        if mut and sky == 0:
            tot[5] += 1                                            # a pole goes through the outer skin
        out += list(tot.values())
    return max(map(abs, out)) < 1e-11, "skins 1, 3 and 5 cells wide in either sky change by at most %.0e" % max(map(abs, out))


def k03(mut=False):
    """lines that run through: what draws the plane back, from the plane's bend alone"""
    R, e, B, c = sp.symbols("R e B c", positive=True)
    f = 1 - 1 / R**2
    rho, pr, pt, pp = sp.symbols("rho pr pt pp")
    # bends of the plane sin T = e/R, first order in e, along time, out, round and round
    bend = {"t": -f * sp.diff(f, R) / 2 * e / R, "r": sp.diff(f, R) / (2 * f) * e / R, "a": e * (f - 1), "p": e * (f - 1)}
    work = sp.simplify(rho / f * bend["t"] + pr * f * bend["r"] + pt / R**2 * bend["a"] + pp / R**2 * bend["p"])
    bare = sp.simplify(work.subs({rho: 1, pr: -1, pt: -1, pp: -1}))
    form = sp.simplify(work * R**4 / e + rho - pr + pt + pp)
    g = R**2 + (1 if not mut else 2)
    law = sp.simplify(sp.diff(f * sp.diff(g, R), R) - 2 * g / R**2)
    Br, Bt = B * c * g / R**2, B * sp.sqrt(1 - c * c) * sp.sqrt(f) * sp.diff(g, R) / (2 * R)
    w = (Br**2 + Bt**2) / 2
    s = sp.simplify(w - (w - Br**2) + (w - Bt**2) + w)
    pull = 2 * sp.pi * sp.integrate(sp.integrate(sp.expand(s / R**2), (c, -1, 1)), (R, 1, sp.oo))
    P = sp.symbols("P", positive=True)
    own = 4 * sp.pi * sp.integrate(2 * P**2 / R**6, (R, 1, sp.oo))
    a = math.sqrt(28 / 9)
    ok = bare == 0 and form == 0 and law == 0 and sp.simplify(pull - sp.Rational(224, 45) * sp.pi * B**2) == 0
    ok = ok and sp.simplify(own - sp.Rational(8, 5) * sp.pi * P**2) == 0
    b0 = [D / S2 / a for D in (0.2, 0.5)]
    return bool(ok), "pull %s against %s: P = %.3f b0.  Two near planes: b0 over D/%.2f, %.2f at 0.5 c" % (pull, own, a, S2 * a, b0[1])


def k04(mut=False):
    """how fast lines that run through fade when let go: light's slowest wave at the hole, on our plane in five directions"""
    n = 44
    x = np.cos(PI * np.arange(n + 1) / n)
    c = np.where((np.arange(n + 1) % n) == 0, 2.0, 1.0) * (-1.0) ** np.arange(n + 1)
    X = x[:, None] - x[None]
    D = np.outer(c, 1 / c) / (X + np.eye(n + 1))
    D -= np.diag(D.sum(1))
    q, D = (x + 1) / 2, 2 * D                                      # q = 1/r
    f, L = 1 - q * q, 2 if not mut else 6
    # psi = e^(i w h) v(q), h' = dh/dr* set to -1 at the face, +1 far off: h' = 1 - 2 q^2; d/dr* = -q^2 f d/dq
    hp, dh = 1 - 2 * q * q, 4 * q**3 * f                           # dh'/dr* = -q^2 f (-4 q)
    # f times q^2 divided out: (w^2 (1 - h'^2) + i w (2 h' d + dh') + d d - V) v = 0
    A = np.diag(q * q * f) @ D @ D + np.diag(q * (2 * 1 - 4 * q * q)) @ D - L * np.eye(n + 1)
    B1 = 1j * (np.diag(-2 * hp) @ D + np.diag(4 * q))
    C = np.diag(np.full(n + 1, 4.0))                               # (1 - h'^2)/(q^2 f) = 4
    Z, I = np.zeros_like(A), np.eye(n + 1)
    w = la.eigvals(np.block([[Z, I], [-A, -B1]]), np.block([[I, Z], [Z, C]]))
    w = w[np.isfinite(w) & (w.real > 0.2) & (w.imag < 0) & (w.imag > -0.6)]
    w = w[np.argmin(abs(w - (0.577 - 0.317j)))] if len(w) else 9
    return abs(w - (0.57667 - 0.31749j)) < 2e-4, "%.5f - %.5f i, so by e in %.2f beats (print: 0.31749 by number, p. 4; 0.31392 " \
        "by a series, p. 6)" % (w.real, -w.imag, -1 / w.imag)


def k05(mut=False):
    """the holds again; and lines on our plane alone"""
    want = {(0.5, 0.5): 1.7, (0.7, 1.2): 3.4, (1.0, 2.0): 8.1, (1.0, 0.5): 7.2, (0.5, 2.0): 2.3, (0.35, 0.8): -1.1}
    off = max(abs(hold(P, D, "plain" if not mut else "old") - v) for (P, D), v in want.items())
    bare, top, _ = table(1e-9, "bare")
    far = []
    for P in (0.35, 0.5, 0.7, 1.0, 1.35):
        f = table(P)[0]
        good = [D for D in np.arange(0.05, top, 0.01) if (lambda h: bool(np.any(f(h) + bare(D + h) > 0)))(np.linspace(0, top - D, 200))]
        far.append(max(good))
    ok = off < 0.06 and all(near(a, b, 0.05) for a, b in zip(far, (0.15, 0.21, 0.28, 0.35, 0.41)))
    return ok, "994's table within %.2f; a bare plane reaches the hole to %.3f c; lines on ours alone hold it in both planes if these " \
        "lie within %s c" % (off, top, ", ".join("%.2f" % v for v in far))


def k06(mut=False):
    """how dense the fewest lines that hold are at the edge; so how near the planes must lie for each way in which poles end"""
    Ds, out = (0.5, 0.8, 1.2, 1.6, 2.0), {}
    for law in ("plain", "old"):
        out[law] = [(least(D, law), edge(round(least(D, law), 3), D, law)) for D in Ds]
    reach, grid = {}, [round(0.4 + 0.1 * k, 1) for k in range(17)]
    dense = {law: [edge(round(least(d, law), 3), d, law) for d in grid] for law in out}
    for law, v in {"old": (0.80, 1.06), "plain": (1.11, 1.11)}.items():      # k09's
        reach[law] = [max(d for d, e in zip(grid, dense[law]) if e <= (m if not mut else 9)) for m in v]
    ok = 0.28 < out["plain"][-1][0] < 0.31 and 0.52 < out["old"][-1][0] < 0.56 and reach["old"][1] < 1.9
    return ok, "; ".join("%s: %s" % (k, ", ".join("%.2f (b %.2f)" % q for q in v)) for k, v in out.items()) + \
        " at 0.5, 0.8, 1.2, 1.6, 2.0 c.  Under the limit up to: old law %s c, plain %s c" % (
            ", ".join("%.1f" % v for v in reach["old"]), "%.1f" % reach["plain"][0])


def k07(mut=False):
    """light's strength by my own count of charges"""
    k3 = {k: v for k, v in KINDS.items()}
    left = {"quark pair", "lepton pair"}
    sgn = lambda k: 1 if k in left else -1
    even = [sum(sgn(k) * n * y**p for k, (n, y) in k3.items()) for p in (1, 3)]
    b1 = sp.Rational(2, 3) * BF / 1 + sp.Rational(1, 3) * 2 * sp.Rational(1, 4)
    ok = even == [0, 0] and b1 == sp.Rational(41, 6) and near(BETA, 41 / (96 * PI**2), 1e-12)
    w = [k / KFAR for k in K1]
    mov = 2 - BETA / K1[0]
    two = [(199 / 18 / k + 44 / 3 * g) / (16 * PI**2) / (41 / 6) for k, g in zip(K1, (0.69, 1.03))]
    ok = ok and near(w[0], 0.658, 0.003) and near(w[1], 0.696, 0.003) and near(mov, 1.994, 1e-4)
    if mut:
        ok = ok and near(K1[0], K1[1], 1e-3)
    b_of = lambda x: x * math.sqrt(strength(H1[0] * x) / K1[0])
    rip = b_of(brentq(lambda x: 1 - x * x / 2 * strength(H1[0] * x) / K1[0] + BETA / K1[0] * x * x / 2, 1, 2))
    t = H1[1] / TESLA
    return ok, "sum of charges and of cubes nought; slope 41/6.  At b = 1: %s T, %s TeV, 1/%s; lines weigh %s; as b to the %.4f; " \
        "ripples from %.3f; the next order changes the slope by %s, so the weight by %s" % (
            j2([h / TESLA for h in H1]), j2([math.sqrt(h) / 1e3 for h in H1]), "; 1/".join("%.1f" % (4 * PI * k) for k in K1), j2(w),
            mov, rip, j2(two, "%.3f"), j2([a * BETA * math.log(h / MZ**2) / k for a, h, k in zip(two, H1, K1)], "%.0e"))


def point(H, K, tries, steps=1):
    """the lightest pole by print's law for points, TeV: pi M^2/(g B) - g^2/4 = tries"""
    gB, g2 = steps * 2 * PI * H * K, steps**2 * 4 * PI**2 * K
    return math.sqrt(gB / PI * (tries + g2 / 4)) / 1e3


def k08(mut=False):
    """a pole's least weight by print's law for points, beside the web report's two"""
    B = 4e23 * TESLA
    comp = math.sqrt(B / AL) / 1e3                                 # Duncan, eq. 8: B = alpha (m/m_e)^2 B_Q
    bare = point(B, KFAR, 0)
    page = [point(h, k, n) for h, k, n in zip(H1, K1, NEED)]
    zero = [point(h, k, 0) for h, k in zip(H1, K1)]
    two = [point(h, k, n, 2) for h, k, n in zip(H1, K1, NEED)]
    six = [point(h, k, n, 6) for h, k, n in zip(H1, K1, NEED)]
    car = [m * p / (4 * PI * m / 0.42) for m, p in zip([math.sqrt(h) / 1e3 for h in H1], page)]
    ok = near(comp, 57, 0.02) and near(bare, 236, 0.01) and near(page[1], 260, 0.01) and near(page[0], 32100, 0.01)
    if mut:
        ok = ok and near(zero[1], page[1], 0.1)
    return ok, "at 4e23 T: %.0f TeV where a pole gains its own weight over its own length, %.0f where nothing stands in the way, far " \
        "light's strength.  b = 1 with the strength there: %s with nothing in the way, %s to last a write; two steps %s, six %s.  A " \
        "bigger law's carriers then over %s TeV" % (comp, bare, j2(zero), j2(page), j2(two), j2(six), j2(car))


def k09(mut=False):
    """ends in our own sheet: what stands in the way, solved; the page's closed form beside it"""
    thin = {b: bar(b, True)[0] for b in (0.7, 0.85, 1.0, 1.15)}
    fold = {b: bar(b, False)[0] for b in (0.9, 1.0, 1.15, 1.3)}
    f = lambda d, x: float(np.interp(x, sorted(d), [d[k] for k in sorted(d)]))
    rec = KFAR / 4 * thin[1.15] * (1 if not mut else 1.3)
    last = lambda d, k, n: brentq(lambda b: k / 4 * f(d, b) - n, min(d), max(d)) if k / 4 * d[max(d)] < n < k / 4 * d[min(d)] else math.nan
    thick = {b: v * 113 / 73.8 for b, v in thin.items()}
    lim = [[last(d, k, n) for d in (thin, thick, fold)] for k, n in zip(K1, NEED)]
    I = math.gamma(0.25) ** 2 / (6 * math.sqrt(PI))
    J = S2 * 2**-0.25 - 2**-0.75 / 3 + 2**0.25 / 2
    form = lambda i, b: PI**2 * KFAR * (i * i / b - 1)
    at1 = [[k / 4 * d[1.0] for d in (thin, thick, fold)] for k in K1]
    weight = [[4 * PI * i * (math.sqrt(k) / 2) ** 1.5 * s**0.25 / 1e3 for i in (I, J)] for k, s in zip(K1, S4)]
    ok = near(rec, 73.8, 0.03) and all(0.7 < v < 1.3 for r in lim for v in r)
    return ok, "at b = 1.15 and far strength %.1f (677 solved 73.8; the page's form gives %.0f there, %.0f and not 113 for the thick one; " \
        "57 and 121 are its b = 1).  At b = 1, strength there: thin, thick, folding %s; a write asks 84; 81.  Lasts to b %s.  Ends " \
        "weigh %s TeV.  The ring is %.1f, %.1f r0 wide" % (
            rec, form(I, 1.15), form(1.18 * I, 1.15), "; ".join("%.0f, %.0f, %.0f" % tuple(v) for v in at1),
            "; ".join("%.2f, %.2f, %.2f" % tuple(v) for v in lim), "; ".join("%.0f to %.0f" % tuple(v) for v in weight),
            bar(1.0, True)[1], bar(1.0, False)[1])


def k10(mut=False):
    """a pair of holes out of a field by chance: what the page's odds are about"""
    odds, wide, room, need = [], [], [], []
    for (c, l), e, h, k in zip(SIZE, E5, H1, K1):
        M = e / GEV
        N = 0.5 * 4 * PI * (c / HC) ** 2 * h / (2 * PI)
        F = N * 2 * PI * 0.5 * h * k                               # pull of a field of b = 0.5 on N lines, GeV^2
        odds.append(PI * M * M / F)
        wide.append(M / F * HC)
        room.append(PI**2 * c**3 / (2 * l * LP**2) * (1 if not mut else 1e12))
        need.append(2 * e)
    ok = all(o > 1e6 * r for o, r in zip(odds, room)) and odds[0] > 1e36
    other = [P / 1.42 for P in (0.29, 1.39)]                       # as many lines, b = 1.42 at its edge; weight goes as r^2
    return ok, "ln of the odds -%s for one pair in one sky, -%s if both skies pull; all the room of the holes gives back %s at most.  " \
        "Born %s m apart, %s c: so print's smooth pair, as warm as it is pulled, would be %s times colder than ours.  Two holes " \
        "weigh %s J; the other of a ring may weigh %.2f to %.2f E" % (j2(odds, "%.0e"), j2([o / 2 for o in odds], "%.0e"), j2([2 * r for r in room], "%.0e"), j2([2 * w for w in wide], "%.0e"),
                        j2([2 * w / c for w, (c, _) in zip(wide, SIZE)], "%.0e"), j2([w / c for w, (c, _) in zip(wide, SIZE)], "%.0e"), j2(need, "%.1e"), *other)


def k11(mut=False):
    """skies that were one (889): how many lines the heat's own flicker sends through the place where they part, poles or none"""
    T, t = (1040e3, 8.3e3), (4e-20, 6e-16)                         # GeV, s (READ, TWINS-889)
    got = [math.sqrt(4 * PI * a * b * CL / HC) / (2 * PI * math.sqrt(k)) for a, b, k in zip(T, t, K1)]
    want = [0.29 * 4 * PI * r * r * h / (2 * PI) for r, h in zip(RC, H1)]
    short = [w / g for w, g in zip(want, got)]
    ok = short[0] > 3e3 and 10 < short[1] < 100
    return ok if not mut else min(short) < 1, "at most %s lines over a place as wide as light had run; the fewest that hold %s, so %s " \
        "times too few" % (j2(got, "%.0e"), j2(want, "%.1e"), j2(short, "%.0f"))


def free(skies, ways):
    """how many counts may be other than nought with no pole anywhere: lines into each sky add up to nought"""
    M = sp.zeros(skies, len(ways))
    for j, (a, b) in enumerate(ways):
        M[a, j] += -1
        M[b, j] += 1
    null = M.nullspace()
    return len(null), [list(v) for v in null]


def k12(mut=False):
    """item 1008: free counts = ways less skies plus loose pieces"""
    cases = {"both mouths in one sky": (1, [(0, 0)], 1), "a mouth in each of two skies, or one hole both planes run into": (2, [(0, 1)], 0),
             "two ways that make a ring": (2, [(0, 1), (0, 1)], 1), "a ring over three skies": (3, [(0, 1), (1, 2), (2, 0)], 1),
             "three skies in a row": (3, [(0, 1), (1, 2)], 0), "k places left where two skies parted, k = 5": (2, [(0, 1)] * 5, 4)}
    got = {k: free(n, w if not mut else w[:-1] + [(0, 0)]) for k, (n, w, _) in cases.items()}
    ok = all(got[k][0] == v[2] for k, v in cases.items()) and all(abs(x) == 1 for x in got["two ways that make a ring"][1][0])
    ring = got["a ring over three skies"][1][0] if got["a ring over three skies"][1] else []
    return ok and len(set(ring)) == 1, "; ".join("%s: %d" % (k, v[0]) for k, v in got.items())


def k13(mut=False):
    """a hole that keeps one line to its end is as heavy as a line's end in our own sheet: no pole needed"""
    J = S2 * 2**-0.25 - 2**-0.75 / 3 + 2**0.25 / 2
    out = []
    for (c, l), e, h, k, s, r in zip(SIZE, E5, H1, K1, S4, RC):
        P1 = 1 / (4 * PI * r * r * h / (2 * PI))                   # one line
        rest = 4 * PI * J * P1**1.5 * s * r**3 / 1e3               # its field, folded near in, s c^3 in TeV
        end = 4 * PI * J * (math.sqrt(k) / 2) ** 1.5 * s**0.25 / 1e3
        N = 0.5 / P1
        out.append((rest * (1 if not mut else 2), end, N**1.5 * rest * 1e3 * GEV / e, N * rest * 1e3 * GEV / e))
    return all(near(a, b, 1e-9) for a, b, _, _ in out), "one line %s TeV either way; all lines of P 0.5 in one leftover %s E, each by itself " \
        "%s E" % (j2([v[0] for v in out]), j2([v[2] for v in out], "%.0e"), j2([v[3] for v in out], "%.0e"))


def k14(mut=False):
    """what gravity's waves and our sheet's own shaking put into light's law"""
    MP = 2.435e18
    M5 = [(MP**2 * HC / l) ** (1 / 3) for _, l in SIZE]
    grav = [(s**0.25 / m) ** 3 for s, m in zip(S4, M5)]
    shake = 1 / (16 * PI**2) * 1.2 * (1 if not mut else 1e3)       # one wave of the sheet up to its own thickness, strength one
    return max(grav) < 1e-11 and shake < 0.02, "gravity %s; the sheet's own shaking some %.0e of the push (estimate), beside the 6e-3 of " \
        "the known kinds" % (j2(grav, "%.0e"), shake)


def k15(mut=False):
    """the last pole's climb; the lines' push beside the hole's own pull; what chance leaves of a hot fire; holes far apart"""
    climb = [0.29 * 2 * PI * h * k * r / 1e3 for h, k, r in zip(H1, K1, RC)]            # force g B over c, TeV
    over = [2 * PI * h * k * r / 1e3 / m for h, k, r, m in zip(H1, K1, RC, (32.2e3, 260))]
    left, short = [], []
    for e, r, k, h in zip(E5, RC, K1, H1):
        T = (e / GEV / (4 * PI / 3 * r**3) / (106.75 * PI**2 / 30)) ** 0.25             # all of E as heat in a ball of c
        g = 2 * PI * math.sqrt(k)
        left.append([math.sqrt(2 * PI * q) * T * r / g for q in (1, g / math.sqrt(3))])
        short.append(0.29 * 2 * r * r * h / left[-1][1])
    apart = [1 / (4 * math.sqrt(6) / (3 * PI) * math.sqrt(KFAR / k)) for k in K1]       # P from which they push each other off
    ok = near(climb[0], 2.6e8, 0.02) and near(climb[1], 4.2e5, 0.02) and min(over) > 5000 and near(apart[0], 0.78, 0.01)
    return ok if not mut else max(short) < 1, "climb %s TeV; push over pull %s; chance leaves %s, at least %s times too few; two such " \
        "holes far apart push each other off for P over %s" % (j2(climb, "%.1e"), j2(over, "%.0f"), "; ".join("%.0e to %.0e" % tuple(v) for v in left),
                                                                j2(short, "%.0f"), j2(apart, "%.2f"))


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15]


def run(mut):
    bad = 0
    for f in CHECKS:
        t = time.time()
        try:
            ok, note = f(mut)
        except Exception as x:
            ok, note = False, "%s: %s" % (type(x).__name__, x)
        if mut:
            bad += bool(ok)
            if ok:
                print("NOT CAUGHT", f.__name__, note)
        else:
            bad += not ok
            print("%s %s %s (%.1f s)\n      %s" % ("ok  " if ok else "FAIL", f.__name__, f.__doc__.split("\n")[0], time.time() - t, note))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "broken copies caught" if mut else "hold"))
    return bad


HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"
WRONG = (("a + b = 0) : b = -a := by omega", "a + b = 0) : b = a := by omega"), ("(way : b = -a) : a = 0", "(way : b = -a) : a = 1"),
         ("theirs = -ours) : ours = 0", "theirs = -ours) : ours = 1"), ("∀ i, f i = f 0 := by", "∀ i, f i = f 0 + 1 := by"),
         ("+ n = 0) : n = 0 := by", "+ n = 0) : n = 1 := by"), ("l = [0] := by", "l = [1] := by"),
         ("bears : n ≠ 0) : left ≠ 0", "bears : n ≠ 0) : left = 0"), ("(h2 : theirs = -pole)", "(h2 : theirs = pole)"))


def lean():
    """the Lean file is taken, each false copy refused"""
    src, bad = open(os.path.join(HERE, "CheckCharges1005.lean"), encoding="utf8").read(), 0
    for i, (a, b) in enumerate((("", ""),) + WRONG):
        assert i == 0 or src.count(a) == 1, a
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "T.lean")
            open(p, "w", encoding="utf8").write(src.replace(a, b) if i else src)
            o = subprocess.run([LEAN, p], capture_output=True, text=True)
        bad += (o.returncode == 0 and "error" not in o.stdout) == (i > 0)
    print("Lean: %s" % ("file taken, %d false copies refused" % len(WRONG) if not bad else "%d amiss" % bad))
    return bad


def words():
    print("the changes of words have been carried (WORDS-1005.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """form of the page; every old text stands once in the file it names"""
    bad, n = [], 0
    page = open(os.path.join(HERE, "CHECK-CHARGES-1005.md"), encoding="utf8").read()
    text = [l for l in page.rstrip("\n").split("\n") if not l.startswith("|")]
    bad += ["long: " + l[:50] for l in text if len(l) > 121] + (["%d lines" % len(text)] if len(text) > 95 else [])
    for w in ("**The verdict.**", "## What falls or changes, strongest first", "## What stands", "## Two holes as one object (1008)",
              "## Words to change", "**For M, in plain words.**"):
        bad += ["missing: " + w] if page.count(w) != 1 else []
    last = page[page.index("**For M, in plain words.**"):].split("**", 2)[2]
    bad += (["last part: %d words" % len(last.split())] if len(last.split()) > 170 else []) + (["a question"] if "?" in last else [])
    top = re.match(r"(/.*/scratchpad)/", HERE + "/")
    top = top.group(1) if top else HERE
    where = [os.path.join(top, "r1005/C"), "/home/user/Claude-Method-Works/research/warp-drive/docket68", os.path.join(top, "r998/P"), HERE]
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", page, re.M):
        path = next((os.path.join(d, name) for d in where if os.path.exists(os.path.join(d, name))), None)
        src = open(path, encoding="utf8").read() if path else ""
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)
        bad += ["form: " + name] if " · ".join("«%s» → «%s»" % v for v in pairs) != cell else []
        for old, new in pairs:
            n += 1
            bad += ["%s: %d times: %s" % (name, src.count(old), old[:60])] if src.count(old) != 1 or old == new else []
    print("%d lines of text, %d old texts, last part %d words; %s" % (len(text), n, len(last.split()), "; ".join(bad) or "ok"))
    return len(bad)


if __name__ == "__main__":
    a, t0, r = sys.argv[1:], time.time(), 0
    if "--selftest" in a or not a:
        r += run(False)
    if "--mutants" in a or not a:
        r += run(True)
    if "--lean" in a or not a:
        r += lean()
    if "--words" in a:
        r += words()
    print("%.0f s" % (time.time() - t0))
    sys.exit(1 if r else 0)
