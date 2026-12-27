#!/usr/bin/env python3
"""core_792.py -- gravity itself at the tube's exact centre, black and white at once (item 792).  Page: CORE-792.md.

Own code from the laws; nothing of the record's scripts is imported.  Units: a = 1, s = 1 half a plane's push; a hole
of radius c weighs mu = (c/a)^2 E; E = pi^2 s a^2 l.  Numbers in pairs: smallest and largest l.  P = lines, b = P/a^2.
  exact:    C1, C2, C3, C12's sewing (sympy); C6 (first order in mu); the law in C5, C8 (thin light sheets, one hole).
  computed: C4, C5, C7 (hold and steadiness of the neck), C8 (one hole that both planes go through), C9 (light),
            C12 (a value round a hole).
  estimate: C7's times, C10, C11.
  READ:     gaps 2.62, 3.71, 4.73; dead pulls' missing hold 15 to 0.01; 22 and 18 (WEIGHT-784 W15); light 76, 99, 92 in
            100 (LACK-769); lines for a cold mouth 1.4e17, 3.6e18 (TENSION-SUMS-750); a hole's life 7.9e27 m^2 clocks;
            lines snap from b = 1.4 or 1.5 on (OPEN-CHARGES-761, CHECK-769); shortest writes 1e-6 and 6e-4 s.
  assumed:  Einstein's law in the bulk, 676's law on thin planes, the planes' own bend left out (a/l).
Run: python3 core_792.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu
from scipy.special import spherical_jn, spherical_yn

PI = math.pi
LA = (0.667e-9 / 8.5e-18, 10.607e-6 / 2.1e-16)                       # l/a at the two ends
WR = (1e-6 * 299792458 / 8.5e-18, 6e-4 * 299792458 / 2.1e-16)        # shortest writes, clocks


# ------------------------------------------------------------------ a light sheet with lines round, or through, a hole
def grad(r, z, k, p):
    """ln of W = N psi sqrt(psi^4 r^4 + p^2): N the hole's clock, psi its ruler, k = c^2/4"""
    q = r * r + z * z
    u = k / q
    S = (1 + u) ** 4 * r**4 + p * p
    d = -1 / (1 - u) + 2 * (1 + u) ** 3 * r**4 / S
    return -2 * r * u / q * d + 2 * (1 + u) ** 4 * r**3 / S, -2 * z * u / q * d


def ray(t, y, k, p):
    gr, gz = grad(y[0], y[1], k, p)
    c, s = math.cos(y[2]), math.sin(y[2])
    return [c, s, c * gz - s * gr]


def run(y0, k, p, R):
    far = lambda t, y, *a: y[0] - R
    far.terminal = True
    return solve_ivp(ray, (0, 30 * R), y0, args=(k, p), rtol=1e-9, atol=1e-11, events=far)


def tube(c, b, R=300.0):
    """the still tube of waist 1 round a hole of radius c: rest gap, far draw/(4 pi s), shape"""
    so = run([(1 + math.sqrt(1 - c * c)) / 2, 0, PI / 2], c * c / 4, b, R)
    r, z, f = so.y[:, -1]
    q = r * r * math.tan(f)
    return float(2 * (z + q / r)), float(q), so


def gap(a, P, C):
    return a * tube(C / a, P / a**2)[0]


def pierce(T0, p, R=300.0):
    """a plane that goes through a hole of radius 1 at latitude T0, square to its face: height far off, draw 4 pi q"""
    w = lambda T: 0.5 * math.log((math.cos(T)) ** 4 + p * p)
    x, d = 1e-3, 1e-5
    T2 = (w(T0 + d) - w(T0 - d)) / (2 * d)
    T, h, Tp = T0 + T2 * x * x, 0.5 + x, 2 * T2 * x
    c, s = math.cos(T), math.sin(T)
    so = run([h * c, h * s, math.atan2(s + h * c * Tp, c - h * s * Tp)], 0.25, p, R)
    r, z, f = so.y[:, -1]
    q = r * r * math.tan(f)
    return float(z + q / r), float(4 * PI * q)


# ------------------------------------------------------------------ the neck under a pull; hold against a move sideways
class Load:
    """a shell p to q on each plane.  kind 'dead': keeps place and strength.  'core': weights drawn by a body at the
    exact centre, energy -A n/(2 rho^2) each; A = pi^2 (l/a) m mu"""

    def __init__(s, kind, p, q, A=1.0):
        s.kind, s.p, s.q, s.A, s.N = kind, p, q, A, 2 * PI * (q - p)

    def n(s, r):
        k = PI / (s.q - s.p)
        on = (r > s.p) & (r < s.q)
        g = on * np.sin(k * (r - s.p)) ** 2 / r**2
        return g / s.N, (on * k * np.sin(2 * k * (r - s.p)) / r**2 - 2 * g / r) / s.N

    def pull(s, r, z):
        if not s.p < r < s.q:
            return 0.0
        f = s.A / s.N * math.sin(PI * (r - s.p) / (s.q - s.p)) ** 2 / r**2
        return f if s.kind == "dead" else f * z / (r * r + z * z) ** 2


def back(b, L, n, R=200.0):
    """fixed steps in x, r = 1 + x^2, at cell middles; d = flux - its value at the waist"""
    h, Q0 = math.sqrt(R - 1) / n, math.sqrt(1 + b * b)

    def f(x, z, d):
        r = 1 + x * x
        F = L.pull(r, z)
        g = ((r + 1) * (r * r + 1) - (d / (x * x) if x > 1e-6 else F) * (2 * Q0 + d)) / r**4
        return 2 * (Q0 + d) / (r * r * math.sqrt(max(g, 1e-12))), r * r * F * 2 * x

    z = d = x = 0.0
    Z, D = [], []
    for i in range(n):
        e = h if i else h / 2
        k1 = f(x, z, d)
        k2 = f(x + e / 2, z + e / 2 * k1[0], d + e / 2 * k1[1])
        k3 = f(x + e / 2, z + e / 2 * k2[0], d + e / 2 * k2[1])
        k4 = f(x + e, z + e * k3[0], d + e * k3[1])
        z += e / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        d += e / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        x += e
        Z.append(z)
        D.append(d)
    X = (np.arange(n) + 0.5) * h
    return X, h, 1 + X * X, np.array(Z), Q0 + np.array(D)


def rest(b, L, n=1200):
    X, h, r, z, Q = back(b, L, n)
    return 1e3 if np.any(Q * Q - b * b >= r**4) else 2 * (z[-1] + Q[-1] / r[-1])


def fit(b, L, D):
    def f(A):
        L.A = A
        return rest(b, L) - D

    hi = 1.0
    while f(hi) < 0:
        hi *= 1.6
    L.A = brentq(f, 0, hi, rtol=1e-8)
    return L


def hold(b, L, n=2500, flip=1.0):
    """hold of the tube if ring and body keep their places; the body's own (tube answering); draw on each plane"""
    X, h, r, z, Q = back(b, L, n)
    J, q = 2 * X * h, r * r + z * z
    g, dg = (L.A * v for v in L.n(r))
    if L.kind == "dead":
        Fz, Fzz, Frz = g, 0 * g, dg
    else:
        Fz, Fzz, Frz = g * z / q**2, g * (q - 4 * z * z) / q**3, dg * z / q**2 - 4 * g * r * z / q**3
    S = np.sqrt(Q * Q - b * b)
    Qr = r * r * Fz
    Sr, u, zs, cs = Q * Qr / S, np.sqrt(1 - S * S / r**4), Q / r**2, b / r**2
    ds, us = J / u, -Q * Qr / r**4 + 2 * S * S / r**5
    # two ways to move: square to the sheet, and across the (depth, lines) turn; with their slopes along the sheet
    N1 = (-S / r**2, u * Q / S, u * b / S)
    M1 = (
        u * (-Sr / r**2 + 2 * S / r**3),
        us * Q / S + u * u * (Qr / S - Q * Sr / S**2),
        us * b / S - u * u * b * Sr / S**2,
    )
    N2, M2 = (0 * r, b / S, Q / S), (0 * r, -u * b * Sr / S**2, u * (Qr / S - Q * Sr / S**2))
    H = np.zeros((6, 6, n))                                         # second change of the area, one lobe, over the ball
    put = {
        (0, 0): 4 - 2 * u * u, (0, 1): 2 * r * u, (0, 2): -2 * u * zs, (0, 3): 2 * r * zs, (0, 4): 2 * cs * u,
        (0, 5): -2 * r * cs, (1, 1): r * r * (1 - u * u), (1, 3): -r * r * u * zs, (1, 5): r * r * cs * u,
        (2, 2): 2 * (u * u - cs * cs), (2, 4): 2 * cs * zs, (3, 3): r * r * (1 - zs * zs), (3, 5): r * r * cs * zs,
        (4, 4): -2 * (u * u + zs * zs), (5, 5): -r * r * (1 + cs * cs),
    }
    for (i, j), v in put.items():
        H[i, j] = H[j, i] = v / 3
    Gz, Gzz, Grz = r * r * Fz, r * r * Fzz, 2 * r * Fz + r * r * Frz * flip
    for (i, j), v in {(0, 2): Grz * u, (2, 2): Gzz * u, (1, 2): Gz, (0, 0): -Grz * zs}.items():
        H[i, j] += v / 3
        if i != j:
            H[j, i] += v / 3
    B, I, N = np.zeros((4, 6, n)), np.arange(n), n + 1
    for m, (Nv, Mv) in enumerate(((N1, M1), (N2, M2))):
        for e, sg in enumerate((-1, 1)):
            for k in range(3):
                B[2 * m + e, 2 * k], B[2 * m + e, 2 * k + 1] = Nv[k] / 2, Mv[k] / 2 + sg * Nv[k] / ds
    K = np.einsum("ain,ijn,bjn,n->abn", B, H, B, ds)
    idx = [I, I + 1, I + N, I + 1 + N]
    M = csc_matrix(
        (K.reshape(-1), (np.concatenate([idx[i] for i in range(4) for _ in range(4)]), np.concatenate(idx * 4))),
        shape=(2 * N, 2 * N),
    )
    free = np.setdiff1d(np.arange(2 * N), [0, N, 2 * N - 1])
    if b == 0:
        free = free[free < N]
    lu, e = splu(M[free][:, free]), np.zeros(2 * N)
    e[0] = -1.0
    e[free] = lu.solve(-(M @ e)[free])
    own = 0.0
    if L.kind == "core":                                             # the body moved sideways instead of the tube
        Vr, Vrr, Vrz, Vzz = r / q**2, (q - 4 * r * r) / q**3, -4 * r * z / q**3, (q - 4 * z * z) / q**3
        G, Gr, Gv = r * r * g * Vr, 2 * r * g * Vr + r * r * (dg * Vr + g * Vrr), r * r * g * Vrz
        src = np.zeros(2 * N)
        for i in range(4):
            np.add.at(src, idx[i], -((Gr * B[i, 0] + Gv * B[i, 2]) * u + G * B[i, 1]) / 3 * ds)
        own = 8 * PI * (-(r * r * g * Vzz * J).sum() / 3 - src[free] @ lu.solve(src[free]))
    return 8 * PI * float(e @ (M @ e)), float(own), 4 * PI * float((r * r * Fz * J).sum())


def round_slope(b, L, D, h=2e-3):
    """how the rest gap answers to the waist, lines and load fixed: under nought is steady in the round"""
    fit(b, L, D)
    d = 2 if L.kind == "dead" else 5
    g = lambda a: a * rest(b / a**2, Load(L.kind, L.p / a, L.q / a, L.A / a**d), 2000)
    return (g(1 + h) - g(1 - h)) / (2 * h)


# ------------------------------------------------------------------ the checks
def c1(mut=False):
    """the meeting sphere of an everlasting hole's two faces"""
    r, c = sp.symbols("r c", positive=True)
    m = sp.symbols("m", positive=True)                               # m = c^2/4 over the distance squared, from flat
    pace, turned = (1 - m) / (1 + m), (1 / m if not mut else 2 / m)  # to the far side and back: m -> 1/m
    odd = sp.simplify(pace + pace.subs(m, turned))
    f = 1 - c**2 / r**2
    along, across = (sp.simplify(v.subs(r, c)) for v in (-sp.diff(f, r, 2) / 2, -sp.diff(f, r) / (2 * r)))
    B = sp.Matrix([[sp.cosh(sp.I * sp.pi), sp.sinh(sp.I * sp.pi)], [sp.sinh(sp.I * sp.pi), sp.cosh(sp.I * sp.pi)]])
    rp, rm = sp.symbols("r_p r_m", positive=True)
    g = (1 - rp / r) * (1 - rm / r)
    a4, x4 = sp.factor((-sp.diff(g, r, 2) / 2).subs(r, rp)), sp.factor((-sp.diff(g, r) / (2 * r)).subs(r, rp))
    way = [2 * math.atanh(math.sqrt((3 - 1) / (3 - m))) for m in (1 - 1e-6, 1 - 1e-12)]
    ok = odd == 0 and along == 3 / c**2 and across == -1 / c**2 and B == -sp.eye(2)
    ok = ok and sp.simplify(a4 - (rp - 2 * rm) / rp**3) == 0 and sp.simplify(x4 + (rp - rm) / (2 * rp**3)) == 0
    return ok and way[1] - way[0] > 10, (
        "at the meeting sphere the clock's pace is nought and turns its sign (odd); bend: +3/c^2 along, -1/c^2 across, "
        "three times, in all 0; the map to the far side is a half turn. With magnetic charge (four dimensions) it lies "
        "at r+: along (r+ - 2r-)/r+^3, across -(r+ - r-)/(2 r+^3). The way there from 3 r+ grows without end as it "
        "gets cold: + %.1f for each 1e-6" % (way[1] - way[0])
    )


def c2(mut=False):
    """what is still there depends on X^2 - T^2 alone, so it reads alike at X and -X; an arrow's parts turn"""
    T, X, th = sp.symbols("T X theta", real=True)
    F = sp.Function("F")
    s = X**2 - T**2 if not mut else X - T
    drag = sp.simplify(X * sp.diff(F(s), T) + T * sp.diff(F(s), X))
    alike = sp.simplify(F(s).subs({T: 0}) - F(s).subs({T: 0}).subs(X, -X)) == 0
    J = sp.diag(-1, -1, 1, 1)                                        # the half turn on (T, X, and the ball)
    signs = [1, (J * sp.Matrix([1, 0, 0, 0]))[0], (J * sp.diag(1, 1, 1, 1) * J)[0, 0]]
    lines = J[2, 2] * J[3, 3]                                        # lines through the ball: the part on the ball
    out = J[1, 1]                                                    # 'outward' is +X here, -X there
    ok = drag == 0 and alike and signs == [1, -1, 1] and lines == 1 and out == -1
    return ok, (
        "a still number (any law): f(X^2 - T^2), alike on both sides, so +v never goes to -v there. Turn: the still "
        "clock, 'outward', and with it the lines' pole. Don't: numbers, weights, sizes, the lines' own run"
    )


def c3(mut=False):
    """foreign lines at a charged hole (four dimensions, weak outer field B along the axis)"""
    r, p, m = sp.symbols("r r_p r_m", positive=True)
    f = (1 - p / r) * (1 - m / r)
    u = r**2 - (p * m if not mut else p * p)
    left = sp.simplify(sp.diff(f * sp.diff(u, r), r) - 2 * u / r**2)
    share = sp.simplify(u.subs(r, p) / p**2 - (1 - m / p))
    pull = sp.simplify(sp.diff(f, r).subs(r, p) / 2 * 2 * p - (1 - m / p))
    g = sp.symbols("g", positive=True)
    five = sp.solve(4 * g * (g + 1) - 2, g)[0]                       # f = (1 - c^2/r^2)^2 on a plane through the hole
    ok = left == 0 and share == 0 and pull == 0 and sp.simplify(five - (sp.sqrt(3) - 1) / 2) == 0
    warm = [1 / (1.27 * v) * 1.25 for v in LA]
    return ok, (
        "the lines' height is B (r^2 - r+ r-)/2 sin^2: the share let in is 1 - r-/r+ = 2 k r+, exactly the pull; cold: "
        "none. On a plane through a cold hole of the bulk it dies as (distance)^%.3f. Its own lines are kept, cold or "
        "warm. A hole with the tube's lines is %.0e, %.0e of cold: it lets all in" % (float(five), *warm)
    )


def c4(mut=False):
    """the tube without a body, and the body's push at first order by two roads"""
    g = [tube(0, b)[0] for b in (0, 1, 1.25, 1.5)]
    out, mu = [], 1e-3
    for P in (1.25, 1.4):
        D0, C = gap(1, P, 0), math.sqrt(mu)
        a = brentq(lambda a: gap(a, P, C) - D0, 0.97, 1.02) if not mut else 1.0
        out.append(4 * PI * (tube(C / a, P / a**2)[1] * a * a - tube(0, P)[1]) / mu)
    x = (np.arange(400000) + 0.5) * 1e-3
    flat = lambda h: PI * (float((x * x / (x * x + h * h) - 1).sum()) * 1e-3 - h * (PI / 2 - math.atan(400 / h)))
    far = -(flat(2.001) - flat(1.999)) / 2e-3
    ok = max(abs(p - q) for p, q in zip(g, (2.622, 3.708, 4.197, 4.727))) < 2e-3 and abs(far - PI**2 / 2) < 0.01
    return ok and abs(out[0] + 21.9) < 0.4 and abs(out[1] + 17.6) < 0.4, (
        "rest gaps %.2f %.2f %.2f %.2f (READ 2.62 3.71 4.73). A body at the centre pushes a flat plane with %.2f mu "
        "(pi^2/2), the planes of a tube with %.1f, %.1f mu s a^2 (b 1.25, 1.4; WEIGHT-784: 22, 18)"
        % (*g, far, -out[0], -out[1])
    )


def c5(mut=False):
    """a bigger body, gap and lines kept: the waist draws in on it"""
    P, D0, rows = 1.25, tube(0, 1.25)[0], []
    for C in (0.1, 0.2, 0.3, 0.4):
        a = brentq(lambda a: gap(a, P if not mut else 0.8, C) - D0, 0.8, 1.0 if not mut else 3.0)
        rows.append((C, a, P / a**2))
    top = lambda C: max((gap(a, P, C), a) for a in np.linspace(0.62, 0.8, 19))
    end = brentq(lambda C: top(C)[0] - D0, 0.45, 0.56, xtol=1e-3) if not mut else 0
    edge = math.sqrt(1 - (end / top(end)[1]) ** 2) if end else 1
    snap = [brentq(lambda C: gap(math.sqrt(p / 1.4), p, C) - tube(0, p)[0], 0.02, 0.5) for p in (1.05, 1.11, 1.25)]
    ok = rows[0][1] < 1 and all(rows[i][2] < rows[i + 1][2] for i in range(3)) and 0.5 < end < 0.54
    return ok and 0.25 < min(snap) and max(snap) < 0.36, (
        "body of %s: waist %s, lines b %s (gap 4.2). No tube round it past %.2f, and there clocks at the waist still "
        "run at %.2f. b = 1.4, where lines are about to snap, at %s for tubes that began at b = 1.05, 1.11, 1.25"
        % (*(", ".join("%.2f" % q[i] for q in rows) for i in (0, 1, 2)), end, edge, ", ".join("%.2f" % v for v in snap))
    )


def c6(mut=False):
    """first order: the tube's hold on a body at its centre, sideways and along the way through"""
    out = []
    for b in (0, 1, 1.11, 1.25, 1.4):
        so = tube(0, b, 3000.0)[2]
        S = np.concatenate([np.linspace(0, 30, 30001), np.geomspace(30.001, so.t[-1], 8001)])
        r, z = np.interp(S, so.t, so.y[0]), np.interp(S, so.t, so.y[1])
        so = solve_ivp(ray, (0, S[-1]), [1, 0, PI / 2], args=(0, b), rtol=1e-10, atol=1e-12, t_eval=S)
        r, z = so.y[:2]
        T, q = np.sqrt(r**4 + b * b), r * r + z * z
        w = T * (2 * r**4 / T**2 - 1)
        I = lambda v: 2 * PI * float(np.trapezoid(v * w, so.t))
        out.append((I(-2 / q**2 + 8 * r * r / 3 / q**3), I(-2 / q**2 + 8 * z * z / q**3 * (1 if not mut else 0.5))))
    ok = all(abs(3 * p + q) < 1e-3 * abs(q) + 1e-4 for p, q in out) and out[3][0] > 0 > out[4][0]
    t = [math.sqrt(PI**2 * v / abs(out[3][1])) for v in LA]
    return ok, (
        "hold, s a for each mu, sideways / along: %s at b 0, 1, 1.11, 1.25, 1.4; three times the one and the other "
        "make nought: never held all ways. Loose, at 1.25 it is off along the way e-fold in %.0e, %.0e clocks, "
        "whatever its size" % ("; ".join("%.2f / %.2f" % v for v in out), *t)
    )


def c7(mut=False):
    """a body at the centre that draws light weights on the two planes"""
    dead = [hold(1.25, fit(1.25, Load("dead", *v), 8.4), flip=1.0)[0] for v in ((1.2, 2.2), (2, 4.3), (3, 5))]
    free = hold(1.25, Load("dead", 2, 4.3, 0.0))[0]
    beside = [hold(1.25, fit(1.25, Load("dead", *v), D))[0] for v in ((1.5, 4), (3, 5), (4, 8)) for D in (5.3, 8.4)]
    rows = []
    for v in ((1.5, 4), (3, 5), (4, 8)):
        for D in (5.3, 8.4):
            L = Load("core", *v)
            fit(1.25, L, D)
            h = hold(1.25, L, flip=1.0 if not mut else 0.0)
            rows.append((v, D, *h, L.A, round_slope(1.25, Load("core", *v), D)))
    near = round_slope(1.25, Load("core", 1.2, 2.2), 8.4)
    mu = 0.09
    m = [rows[2][5] / PI**2 / v / mu for v in LA]
    off = [math.sqrt(mu * PI**2 * v / -rows[2][3]) for v in LA]
    fall = solve_ivp(lambda t, y: [y[1], -mu * y[0] / (y[0] ** 2 + 4.4) ** 2], (0, 1e4), [4.0, 0.0], rtol=1e-8,
                     events=_hit).t_events[0][0]
    ok = max(abs(p / q - 1) for p, q in zip(dead, (-15.25, -0.343, -0.0904))) < 0.02 and abs(free) < 1e-3
    ok = ok and rows[0][2] < 0 < min(q[2] for q in rows[2:]) and max(q[6] for q in rows[2:]) < 0 < near
    return ok and max(q[3] for q in rows) < 0, (
        "dead pulls miss %s at 8.4 (READ 15, 0.34, 0.09). Ring drawn by a body that keeps its place: "
        % ", ".join("%.3g" % -v for v in dead)
        + "; ".join("%g to %g a, gap %.1f: draw %.0f, hold %+.3f (dead %+.3f), body %+.1f, round %+.1f"
                    % (*q[0], q[1], q[4], q[2], w, q[3], q[6]) for q, w in zip(rows, beside))
        + ". (1.2 to 2.2 a: round %+.1f.) Mu 0.09, ring at 3 to 5 a, 5.3: %.1e, %.1e E on each plane; they fall in "
        "after %.0f clocks; the body is off e-fold in %.0e, %.0e" % (near, *m, fall, *off)
    )


def _hit(t, y):
    return y[0] - 1.0


_hit.terminal = True


def c8(mut=False):
    """one hole that both planes go through"""
    bare = [pierce(math.radians(v), 0.0) for v in (15, 45, 80)]
    rows = []
    for p in (0.6, 0.8, 1.0, 1.2):
        T = math.acos(math.sqrt(p / (1.4 if not mut else 60.0)))     # the lines' field at the face kept under 1.4
        F = [pierce(v * T, p)[1] for v in (0.25, 0.5, 0.75, 1)]
        rows.append((p, 2 * pierce(T, p)[0], F[-1], all(np.diff(F) > 0)))
    ok = max(v[1] for v in bare) < 0 and all(q[3] and q[2] > 0 for q in rows) and max(q[1] for q in rows) < 2.05
    w = (4.2 / max(q[1] for q in rows)) ** 2
    return ok, (
        "without lines it pushes each plane off, %.2f to %.2f s c^2; with P = %s c^2 ending on it (edge field to 1.4) "
        "it draws, %s s c^2, more the farther, so it stays midway; planes at most %s c apart. At 4.2 a it weighs %.1f "
        "E or more" % (-bare[0][1], -bare[2][1], *(", ".join("%.1f" % q[i] for q in rows) for i in (0, 2, 1)), w)
    )


def light(c, b, w=1.03):
    """light with its electric side along the lines, one lobe, 676's law, past a body of radius c: share over, pace"""
    so, k = tube(c, b)[2], c * c / 4
    S = np.linspace(0, math.sqrt(so.t[-1]), 30001) ** 2
    r, z = CubicSpline(so.t, so.y[0])(S), CubicSpline(so.t, so.y[1])(S)
    u = k / (r * r + z * z)
    N, A = (1 - u) / (1 + u), (1 + u) * r
    x = np.concatenate([[0], np.cumsum(((1 + u) / N)[1:] / 2 * np.diff(S) + ((1 + u) / N)[:-1] / 2 * np.diff(S))])
    late = float(np.interp(100, A, x)) - math.sqrt(1e4)
    n = 16001
    X = np.linspace(0, 60, n)
    h, A, N = X[1], CubicSpline(x[::10], A[::10])(X), CubicSpline(x[::10], N[::10])(X)
    g = (1 + b * b / A**4) ** 0.25
    e = np.r_[g[1], g, 2 * g[-1] - g[-2]]
    V = 2 * N**2 * A**2 / (A**4 + b * b) + (e[2:] - 2 * e[1:-1] + e[:-2]) / h**2 / g
    f, ph = 1 + h * h / 12 * (w * w - V), []
    X0 = X[-1] - math.sqrt(2 / V[-1])
    fr = [[w * (X[i] - X0) * fn(1, w * (X[i] - X0)) for fn in (spherical_jn, spherical_yn)] for i in (n - 201, n - 1)]
    for odd in (0, 1):
        y = [0.0, h] if odd else [1.0, (12 - 10 * f[0]) / (2 * f[1])]
        for i in range(1, n - 1):
            y.append(((12 - 10 * f[i]) * y[i] - f[i - 1] * y[i - 1]) / f[i + 1])
        al, be = np.linalg.solve(np.array(fr), [y[n - 201], y[-1]])
        ph.append(math.atan2(-be, al))
    return math.sin(ph[0] - ph[1]) ** 2, float(N[0]), late


def c9(mut=False):
    """the README's colour past the body"""
    free = [light(0, b if not mut else b / 2)[0] for b in (1, 1.25, 1.5)]
    rows = [(c, *light(c, 1.25)) for c in (0.1, 0.3, 0.5, 0.9)]
    zero = light(0, 1.25)[2]
    ok = max(abs(p - q) for p, q in zip(free, (0.76, 0.99, 0.92))) < 0.01 and rows[1][1] > 0.99
    return ok, (
        "no body: %.2f %.2f %.2f over (READ 76, 99, 92 in 100). Body of %s: over %s; clocks at the waist run at %s; "
        "later by %s clocks from side to side; every colour comes back"
        % (*free, ", ".join("%.1f" % q[0] for q in rows), ", ".join("%.3f" % q[1] for q in rows),
           ", ".join("%.3f" % q[2] for q in rows), ", ".join("%.2f" % (2 * (q[3] - zero)) for q in rows))
    )


def c10(mut=False):
    """amounts: what the tube's own lines could keep cold; the body's weight and life"""
    tube_l, need = ((1.4e9, 2.0e9), (5.4e7, 7.6e7)), (1.4e17, 3.6e18)
    read = [[q / n for q in t] for t, n in zip(tube_l, need)]        # 676's law far over its limit: lines go as c
    mine = [1.25 / (PI / 2 * v) for v in LA] if not mut else [1.25 / v**0.5 for v in LA]
    size = [q[1] * 1.5e9 for q in read]
    bill = [math.sqrt(60 / (PI**2 * v)) for v in LA]
    life = [7.9e27 * 0.3**4 / w for w in WR]
    ok = all(0.5 < m / q[1] < 2 for m, q in zip(mine, read)) and size[1] < 1 < size[0] < 40
    return ok, (
        "the tube's own lines keep cold a hole of %.0e, %.0e a at most (my sum %.0e, %.0e), %.0f or %.2f smallest "
        "lengths. A body as light as the tube is %.0e, %.0e a wide; one of 0.3 a weighs 0.09 E and lasts %.0e, %.2f "
        "shortest writes if it glows on one plane" % (read[0][1], read[1][1], *mine, *size, *bill, *life)
    )


def c11(mut=False):
    """the hold that diamagnetism gives: the ring's weight as one cold hole that shuns the tube's lines"""
    out = []
    for m, R in ((2.3e-3, 3.2), (1.6e-3, 1.7)):
        U = PI * m**1.5 * 1.25**2 / R**4 * (1 if not mut else 1e6)   # a ball that lets no line in: pi c^3 B^2
        out.append(4 * U / R**2)
    return max(out) < 1e-3 * 0.01 * 100, (
        "a cold hole of the ring's weight at 3.2 or 1.7 a holds the tube with %.0e, %.0e s a; missing are 0.01 to 15. "
        "A cold hole that sits in the waist goes along with the tube: nought (exact)" % tuple(out)
    )


def c12(mut=False):
    """what lets a still face and opposite values stand together: opposite points of the face sewn, the value's sign
    turned on the way (Rindler's rule, as in POPLAWSKI-774, for a law that is its own mirror under value -> -value)"""
    T, X, t, z = sp.symbols("T X theta z", real=True)
    F = sp.Function("F")
    odd = lambda w, v: (F(w, v) - F(w, -v)) / 2                      # still, odd in height: +v above, -v below
    here = odd(X**2 - T**2, z)
    back_ = here.subs({T: -T, X: -X, z: -z}, simultaneous=True) * (-1 if not mut else 1)
    same = sp.simplify(here - back_) == 0
    n = sp.Matrix([sp.cos(t), sp.sin(t)])                            # where our plane meets the face: out, and up
    far = -n
    side = sp.simplify(far[1] + n[1]) == 0 and sp.simplify((far - n).dot(far - n)) == 4
    # the still value round the hole, solved: x = ln(distance from flat / that of the face), latitude 0 to 90
    nx, nt, L, dl = 60, 30, 2.5, 0.5
    x, th = np.linspace(0, L, nx + 1), np.linspace(0, PI / 2, nt + 1)
    hx, ht = x[1], th[1]
    xq, tq = x.copy(), th.copy()                                     # rims: taken a quarter cell in
    xq[0], xq[-1], tq[0], tq[-1] = hx / 4, L - hx / 4, ht / 4, PI / 2 - ht / 4
    R = lambda x: 0.5 * np.exp(x)
    pace = lambda x: np.tanh(x)                                      # (1 - e^-2x)/(1 + e^-2x)
    psi = lambda x: 1 + np.exp(-2 * x)
    P = lambda x, q: pace(x) * psi(x) ** 2 * R(x) ** 2 * np.cos(q) ** 2
    W = lambda x, q: pace(x) * psi(x) ** 4 * R(x) ** 4 * np.cos(q) ** 2
    ix = lambda i, j: i * (nt + 1) + j
    I, Jt = np.meshgrid(np.arange(nx + 1), np.arange(nt + 1), indexing="ij")
    v = np.tanh(R(x)[:, None] * np.sin(th)[None] / dl)
    rows, cols, val = [], [], []
    wx, wt = np.r_[0.5, np.ones(nx - 1), 0.5], np.r_[0.5, np.ones(nt - 1), 0.5]
    for a, b, w in (
        (ix(I[:-1], Jt[:-1]), ix(I[1:], Jt[1:]), P((x[1:] + x[:-1])[:, None] / 2, tq[None]) * wt[None] * ht / hx),
        (ix(I[:, :-1], Jt[:, :-1]), ix(I[:, 1:], Jt[:, 1:]),
         P(xq[:, None], (th[1:] + th[:-1])[None] / 2) * wx[:, None] * hx / ht),
    ):
        a, b, w = a.ravel(), b.ravel(), w.ravel()
        rows += [a, b, a, b]
        cols += [a, b, b, a]
        val += [w, w, -w, -w]
    m = (nx + 1) * (nt + 1)
    K = csc_matrix((np.concatenate(val), (np.concatenate(rows), np.concatenate(cols))), shape=(m, m))
    cell = np.zeros((nx + 1, nt + 1))                                # weight of the law's height, in cell quarters
    for i, q in ((0, 0.25), (1, -0.25)):
        for j, p in ((0, 0.25), (1, -0.25)):
            A = W((x[:-1] + hx * (0.25 + 0.5 * i))[:, None], (th[:-1] + ht * (0.25 + 0.5 * j))[None])
            cell[i:nx + i, j:nt + j] += A * hx * ht / 4
    cell = cell.ravel()
    fix = np.zeros((nx + 1, nt + 1), bool)
    fix[:, 0] = fix[-1] = True
    free, u = np.where(~fix.ravel())[0], v.ravel().copy()
    for _ in range(40):
        g = K @ u - 2 * cell * u * (1 - u * u) / dl**2
        A = K + csc_matrix((2 * cell * (3 * u * u - 1) / dl**2, (range(m), range(m))), shape=(m, m))
        d = splu(A[free][:, free].tocsc()).solve(-g[free])
        u[free] += d
        if abs(d).max() < 1e-10:
            break
    f = u.reshape(nx + 1, nt + 1)
    ok = same and side and abs(d).max() < 1e-10 and 0 < f[0, nt // 2] < f[0, -1] < 1
    return ok, (
        "sewn so, the value fits on itself, smooth and still, with no point left in place; our plane comes out turned "
        "over, below the middle. Solved round a hole (it heals over c/2): on the face %.2f v at 30, %.2f at 45, %.2f "
        "at 90 degrees up, nought on the middle circle, minus that below" % (f[0, nt // 3], f[0, nt // 2], f[0, -1])
    )


CHECKS = [("C%d" % (i + 1), f) for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12))]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for name, f in CHECKS:
        try:
            ok, note = f(mut)
        except Exception as x:                                       # a crash is no catch
            ok, note = mut, "crashed: %r" % x
        good = (not ok) if mut else ok
        bad += not good
        print("%-4s%s %s" % (name, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"),
                             "" if mut and good else note), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
