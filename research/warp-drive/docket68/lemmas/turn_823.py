#!/usr/bin/env python3
"""TURN-823: what turns the light at the meeting place (item 823).  Own code; numpy, scipy, sympy.

Units: the hole's radius c = 1, light speed 1, a clock is 1; f = 1 - 1/r^2 in five dimensions; gate q = sqrt f, the pace
of clocks at a place; E = 3 pi c^2/(8 G5) the README's weight; k = l(l + 2) for l lobes on the three-sphere.
exact:    T1 to T4, T9, T10, T14, T15 (done by numbers or by sympy)
computed: T5, T6, T16 (a still sheet with 676's lines round the hole, its round shakes, light on it), T11 (lumps of
          a skin round a middle:
          the linear law, derived afresh from Ricci's tensor by sympy and integrated here), T12
estimate: T7, T8 (fields alike at every size), T13
READ:     c = 1.52e9 l5; c = 8.5e-18 or 2.1e-16 m; ell = 0.667 nm or 10.607 um; the walls reach 1.5 to 6 l5
          (LAW-SUMS-752); lines in the throat 1.4e9 to 2.1e9 or 5.4e7 to 8.1e7, the README's 15,800 (LACK-769);
          turn rate sqrt3 b/ell (MOVED-776); lines snap from b = 1.4 or 1.5 on (CHECK-769)
recalled: the even ball's law in T10
assumed:  Einstein's law in the bulk; still, round shapes but for T2; thin skins; the hole's lines weigh nothing
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or no argument (both).
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import beta, gamma, zeta

PI = math.pi
CL5 = 1.52e9
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def ball(n):
    """area of the unit sphere of n directions"""
    return 2 * PI ** ((n + 1) / 2) / gamma((n + 1) / 2)


# ------------------------------------------------------------------------------------------- the law, and its floor
def t1(mut=False):
    """the floor: a round bundle whose sphere has a least size"""
    out, soft = [], []
    for D in (4, 5, 8):
        n = D - 2
        E = n * ball(n) / (16 * PI)                                                  # weight of a hole of radius 1
        for w in (1e-3, 0.5):                                                        # r' runs from -1 to 1 within w
            r = lambda x: 1 + w * math.log(math.cosh(x / w)) if abs(x) < 300 * w else 1 + abs(x) - w * math.log(2)
            r2 = lambda x: 1 / w / math.cosh(x / w) ** 2 if abs(x) < 300 * w else 0.0
            S = quad(lambda x: n * r2(x) * r(x) ** ((n - 1) if not mut else n - 2) / r(x) ** (0 if not mut else 1)
                     * ball(n) / (8 * PI), -30 * w, 30 * w, points=[0], limit=300)[0] / E
            (out if w < 0.1 else soft).append(S)
    ok = all(near(x, 4, 2e-2) for x in out) and all(x > 4.0 for x in soft)
    half = 4 * 0.5                                                                   # cold: r^2 = half at one weight
    return ok, "owed on the rays: %.3f, %.3f, %.3f E in 4, 5, 8 dimensions if sharp, %.2f, %.2f, %.2f if rounded " \
        "over half a radius; so 4 E x (width/c)^(D - 3) at the least; lines that make it cold: %.0f E at one weight" \
        % (*out, *soft, half)


def t2(mut=False):
    """a turn that moves"""
    ok, rows = True, []
    for r0, v in ((1.5, 0.0), (1.5, 0.6), (1.5, -0.6), (1.02, -3.0)):
        h = 1e-6
        star = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
        tick = lambda r: math.sqrt(1 - 1 / r**2 + v * v) / (1 - 1 / r**2)            # far time for own time
        far = quad(lambda x: tick(r0 + v * x), 0, h)[0]
        din, dout = far + star(r0 + v * h) - star(r0), far - star(r0 + v * h) + star(r0)
        B = din / dout                                                               # colour out over colour in
        g = math.sqrt(1 - 1 / r0**2 + v * v)
        law = (g + v) / (g - v) if not mut else (g - v) / (g + v)
        ok = ok and near(B, law, 1e-4)
        rows.append("%.3f: %.2f E" % (B, 2 * (1 + B)))
    return ok, "colour out over colour in, B, and the bill 2 E (1 + B): " + ", ".join(rows) + ".  Half at the " \
        "least, and only if all colour is lost"


def t3(mut=False):
    """what gives light nought, and what a narrower thing asks"""
    r, p, v, a = sp.symbols("rho p v a", real=True)
    T = sp.diag(r, p, p, p, p, p, p, p)                                              # eight dimensions
    g = 1 / sp.sqrt(1 - v**2)
    L = sp.eye(8)
    L[0, 0] = L[1, 1] = g
    L[0, 1] = L[1, 0] = g * v
    d = sp.simplify((L * T * L.T - T))
    s = sp.solve([sp.simplify(d[0, 0]), sp.simplify(d[0, 1])], [p], dict=True)[0][p]
    ray = sp.Matrix([1, sp.cos(a), sp.sin(a)] + [0] * 5)
    light = sp.simplify((ray.T * T.subs(p, s if not mut else -s) * ray)[0])
    b = sp.symbols("b", positive=True)                                               # a line's field along direction 1
    F = sp.diag(b**2 / 2, -b**2 / 2, b**2 / 2)
    line = sp.simplify((ray[:3, :].T * F * ray[:3, :])[0] - b**2 * sp.sin(a) ** 2)
    bills = [4 * 15800 / n for n in (2.1e9, 1.4e9, 8.1e7, 5.4e7)]
    ok = sp.simplify(s + r) == 0 and light == 0 and line == 0 and 2e-5 < bills[0] < bills[3] < 2e-3
    return ok, "alike at every speed means push = -weight, and light meets %s of it on any ray; lines: b^2 sin^2 of " \
        "the angle, nought along them, else above.  A throat just wide enough for 15,800 lines: %.0e to %.0e E " \
        "(small), %.0e to %.0e E (large)" % (light, *bills)


def t4(mut=False):
    """a plain room behind a slow skin does what the sewing does"""
    rng = np.random.default_rng(3)
    worst = {}
    for q in (0.25, 1e-2, 1e-4):
        r0 = 1 / math.sqrt(1 - q * q)
        w = 0.0
        for _ in range(200):
            P = rng.normal(size=4)
            P /= np.linalg.norm(P)
            t = rng.normal(size=4)
            t -= (t @ P) * P
            t /= np.linalg.norm(t)
            b = rng.uniform(0, 1.0)                                                  # slant: turn over colour, in c
            u = -math.sqrt(1 - (b * q / r0) ** 2) * P + b * q / r0 * t               # inside: colour 1/q times as blue
            s = -2 * r0 * (u @ P)
            X = (r0 * P + s * u) / r0
            J = (lambda y: -y) if not mut else (lambda y: y)
            miss = math.acos(max(-1, min(1, X @ J(P))))
            turnin, turnout = np.outer(P, b * t) - np.outer(b * t, P), None
            ex = u - (u @ X) * X                                                     # the slant it leaves with
            turnout = (np.outer(X, ex) - np.outer(ex, X)) * r0 / q
            w = max(w, miss / (2 * math.asin(b * q / r0) + 1e-15) - 1, np.abs(turnin - turnout).max())
        worst[q] = w
    ok = max(worst.values()) < 1e-3
    return ok, "a ray of slant b comes out at the opposite point but for 2 arcsin(q b/r), with the turn it had; the " \
        "sewing sends it to that point with that turn (worst slip of the law %.0e)" % max(worst.values())


# ---------------------------------------------------------------------------- our plane as a collar round the hole
def run(r0, Q, hole, far, rtol=1e-9):
    """a still sheet with lines (676's law), from its waist at r0 on the middle out to far; energy N sqrt(w^4 + Q^2)"""
    f = (lambda r: 1 - 1 / r**2) if hole else (lambda r: 1.0)
    d = (lambda r: 1 / r**3) if hole else (lambda r: 0.0)

    def rhs(s, y):
        r, x, al = y
        F = max(f(r), 1e-300)
        w = r * math.sin(x)
        g = 2 * w**3 / (w**4 + Q * Q)
        gr, gx = math.sqrt(F) * (d(r) / F + g * math.sin(x)), g * math.cos(x)
        return [math.sqrt(F) * math.cos(al), -math.sin(al) / r,
                -gr * math.sin(al) - gx * math.cos(al) - math.sqrt(F) * math.sin(al) / r]

    ev = lambda s, y: y[0] - far
    ev.terminal = True
    return solve_ivp(rhs, [0, 50 * far], [r0, PI / 2, PI / 2], events=[ev], rtol=rtol, atol=1e-12, method="LSODA")


def gap(r0, b, hole=True, far=400.0):
    y = run(r0, b * r0 * r0, hole, far).y
    z = y[0] * np.cos(y[1])
    return 2 * (z[-1] + (z[-1] - z[-2]) / (y[0][-1] - y[0][-2]) * y[0][-1])


def t5(mut=False):
    """the collar's shape, gap and time"""
    ok = near(gap(1.0, 1.0, False), 2.6220576 * math.sqrt(2), 1e-3)                  # LACK-769's tube, no hole
    size = lambda q: 1 / math.sqrt(1 - q * q)
    small = [gap(size(q), 0.0) / (2 * q * math.log(4 / q)) for q in (1e-2, 1e-3)]
    ok = ok and all(near(x, 1 if not mut else 2, 0.01) for x in small)
    rows = []
    for b, D in ((1.0, 1.2), (1.25, 1.2), (1.4, 1.2), (1.0, 2.0), (1.25, 2.0), (1.4, 2.0)):
        q = brentq(lambda q: gap(size(q), b, far=200.0) - D, 0.03, 0.5, xtol=1e-4)
        so = run(size(q), b * size(q) ** 2, True, 3.0)
        T = 2 * np.trapezoid(1 / np.sqrt(1 - 1 / so.y[0] ** 2), so.t)
        rows.append("%.2f, %.1f: %.2f, %.4f, %.1f" % (b, D, q, size(q), T))
    q = 1 / CL5
    lie = lambda D, a: 2 * math.sqrt(2.96) * a * quad(lambda y: 2 * y / math.sqrt((1 + y * y) ** 4 - 1), 1e-9,
                                                      math.sqrt(math.sqrt(1 - D * D / 4) / a - 1))[0]
    most = brentq(lambda D: max(lie(D, a) for a in np.linspace(0.2, 0.95, 60) * math.sqrt(1 - D * D / 4)) - D, 0.8, 1.5)
    ok = ok and 1.1 < most < 1.2
    return ok, "lines b, planes' gap: pace at the waist, waist, clocks from 3c to 3c: " + "; ".join(rows) + \
        ".  Close in the gap is 2 q ln(4/q), so a waist one least length off asks planes %.0e c apart.  " \
        "In a plain room a tube takes planes under %.2f c apart (b = 1.4)" % (2 * q * math.log(4 / q), most)


def bent(hole):
    r, x, Q = sp.symbols("r x Q", positive=True)
    f = 1 - 1 / r**2 if hole else sp.Integer(1)
    s = sp.sqrt(f)
    L = sp.log(s) + sp.log((r * sp.sin(x)) ** 4 + Q**2) / 2
    lap = s / r * sp.diff(r * s * sp.diff(L, r), r) + sp.diff(L, x, 2) / r**2
    return sp.lambdify((r, x, Q), -lap - sp.diff(f, r) / 2 / r, "math")


BENT = {}


def slide(r0, b, hole=True, mut=False):
    """round shakes, the lines answering: the fastest growth, by far clocks"""
    if hole not in BENT:
        BENT[hole] = bent(hole)
    Q = b * r0 * r0
    so = run(r0, Q, hole, 60.0, 1e-10)
    R, X = CubicSpline(so.t, so.y[0]), CubicSpline(so.t, so.y[1])

    def nodes(g2):
        def rhs(s, y):
            r, x = float(R(s)), float(X(s))
            n = math.sqrt(1 - 1 / r**2) if hole else 1.0
            e = math.sqrt((r * math.sin(x)) ** 4 + Q * Q)
            F = n * e
            return [y[1] * F, (-BENT[hole](r, x, Q) / F**2 * (1 if not mut else 0.5) + g2 / (n**4 * e * e)) * y[0] * F]
        y = solve_ivp(rhs, [0, so.t[-1]], [1.0, 0.0], rtol=1e-7, atol=1e-10, method="LSODA").y[0]
        return np.sum(y[1:] * y[:-1] < 0)

    lo, hi = 1e-6, 100.0
    if nodes(lo) == 0:
        return 0.0
    for _ in range(26):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if nodes(m) else (lo, m)
    return math.sqrt(lo)


def t6(mut=False):
    """does the collar stand?"""
    flat = 1 / slide(1.0, 0.0, False, mut)                                           # the bare tube: 0.875 (record)
    a = [slide(r0, b) for r0, b in ((1.0055, 1.25), (1.035, 1.25), (1.45, 1.5), (1.52, 1.5), (1.6, 1.25), (1.72, 1.25))]
    ok = near(flat, 0.875, 2e-3) and near(a[0], 0.97, 0.01) and a[2] > 0 and a[3] == 0 and a[4] > 0 and a[5] == 0
    return ok, "bare tube off e-fold in %.3f clocks, as the record has it; the collar at 1.0055 c and 1.035 c grows " \
        "by %.2f, %.2f a clock; b = 1.5: %.3f at 1.45 c, %.0f at 1.52 c; b = 1.25: %.3f at 1.6 c, %.0f at 1.72 c" \
        % (flat, *a)


# --------------------------------------------------------------------------------------- empty space's own unrest
def squeezed(D):
    """weight + push across, for one swing between two mirrors one length apart"""
    return D * gamma(D / 2) * zeta(D) / (4 * PI) ** (D / 2)


def t7(mut=False):
    """the unrest squeezed between two faces"""
    ok = near(squeezed(4) / 4, PI**2 / 1440, 1e-9)
    need = lambda D: 2 * (D - 2) / (8 * PI)                                          # x 1/(G c) on each ray
    at = lambda D, kinds: (kinds * squeezed(D) * (1 if not mut else 1e-9) / need(D) * CL5) ** (1 / (D - 1))
    five, eight = at(5, 5), at(8, 20)
    ok = ok and 100 < five < 200 and 10 < eight < 20
    return ok, "below nought, and all of light's 4 E if the layer is %.0f l5 thick (five dimensions, 5 swings) or " \
        "%.0f l8 (eight, 20 swings); the walls reach 1.5 to 6 l5, so the first is the one that counts" % (five, eight)


def t8(mut=False):
    """what empty space answers to a turn of the clocks, dimension by dimension"""
    def answer(d):                                                                   # energy (kappa/2) sum |p|^d |n|^2
        return -gamma(-d / 2) * beta(d / 2 + 1, d / 2 + 1) / (4 * PI) ** (d / 2) * (d - 2) / (d - 1)
    x, s = sp.symbols("x s")
    n = sp.exp(-x**2)                                                                # law: whole ray = (d - 4) x energy
    r1 = lambda q: sp.diff(q, x, 4)                                                  # any even local answer: d = 4
    e = sp.integrate(n * r1(n), (x, -sp.oo, sp.oo)) / 2
    whole = -3 * e + sp.integrate(x * sp.diff(n, x) * r1(n), (x, -sp.oo, sp.oo))
    d4 = sp.simplify(whole / e)
    ok = near(answer(2 + 1e-7) * 12 * PI, -1, 1e-5) and d4 == 0
    whole = {d: (d - 4) * answer(d) for d in (3, 5, 7)}
    h = 1e-6                                                                         # eight: kappa8 x ln(p^2/grain^2)
    k8 = (answer(8 - 2 * h) - answer(8 + 2 * h)) / 2 * h                             # the pole's weight
    log8 = -k8 * 4 * (1 if not mut else -1)
    ok = ok and whole[3] > 0 and whole[5] > 0 and whole[7] < 0 and log8 > 0
    return ok, "whole ray, times the turn's size: %+.1e, %+.1e, %+.1e in 3, 5, 7 dimensions; in 8 %+.1e x " \
        "ln(p^2/g^2), g the law's own free number: below nought for waves longer than the grain if g is the grain" \
        % (whole[3], whole[5], whole[7], log8)


def t9(mut=False):
    """nobody pays the clocks with what pays the light"""
    q = 1e-4
    r = 1 / math.sqrt(1 - q * q)
    en, pu = -2 * 3 * q / r / (8 * PI), 2 * (1 / (q * r**3) + 2 * q / r) / (8 * PI)
    ratio = pu / -en * 3 * q * q                                                     # push over weight below nought
    ok = near(ratio, 1 if not mut else 3, 1e-3)
    p, w, a = sp.symbols("p w a")
    side = sp.solve(-w + a + 3 * p, p)[0]                                            # trace nought: (w - along)/3
    ok = ok and sp.simplify(side - (w - a) / 3) == 0
    return ok, "the clocks ask a push 1/(3 q^2) times the weight that light asks: %.0e at one least length, %.0e at " \
        "760; what has no trace pushes no harder than it weighs" % (CL5**2 / 3, (CL5 / 760) ** 2 / 3)


# --------------------------------------------------------------------------------------------- a room with a middle
def skin(q, share, D=5):
    """radius, inner slope, weight, push of a skin (x 8 pi G) round a middle that holds this share of all the weight"""
    n, m = D - 2, D - 3
    r = (1 - q * q) ** (-1 / m)
    h = share * (1 - q * q) / r**2
    s = math.sqrt(1 - h * r * r)
    lapse = m * (1 - q * q) / (2 * q) + h * r * r / s                                # slopes of the clocks, out and in
    return r, s, n * (s - q) / r, (lapse - (n - 1) * (s - q)) / r, h


def t10(mut=False):
    """empty and filled: what the skin weighs and pushes"""
    ok = True
    for D in (4, 5, 8):
        for q in (0.4, 0.05):
            r, s, w, p, h = skin(q, 0.0, D)
            ok = ok and near(p / w, (D - 3) * (1 - q) / (2 * (D - 2) * q), 1e-9)
    gate = [(D - 3) / (3 * D - 7) for D in (4, 5, 8)]                                # push = weight there
    ok = ok and all(near(skin(g, 0.0, D)[3] / skin(g, 0.0, D)[2], 1, 1e-9) for g, D in zip(gate, (4, 5, 8)))
    q = 1e-3
    r, s, w, p, h = skin(q, 1.0)
    fill = 6 * h / (8 * PI) * PI**2 / 2 * r**4 / (3 * PI / 8)                        # the filling's weight, in E
    both = p / (8 * PI) * 4 * PI * q * r                                             # over both faces' heat x bits
    one = skin(q, 0.0)[3] / (8 * PI) * 4 * PI * q * r
    ok = ok and abs(w) < 1e-9 and near(fill, 1 if not mut else 2, 1e-5) and near(both, 1, 1e-5) and near(one, 0.5, 5e-3)
    y = [2 / ((D - 1) / (D - 3) + 1) for D in (4, 5)]                                # even ball: push = weight midway
    return ok, "plain middle: push/weight = (1 - q)/(3 q), equal at pace %.2f (4 dimensions: %.2f, 8: %.2f), %.2f of " \
        "both faces' heat x bits.  Filled with what is alike at every speed: skin weighs %.0e, pushes %.4f of both, " \
        "filling %.4f E, 1 in %.0e of the bulk's own.  An even clear ball does it at pace %.2f, radius %.2f c" % (
            gate[1], gate[0], gate[2], one, abs(w), both, fill, 4 * PI / 3 * CL5**2, y[1], 1 / math.sqrt(1 - y[1] ** 2))


def flow(r, s, k, m, h):
    """d/dr of (H1, H2, K), one harmonic of the three-sphere, growth s; f = 1 - m/r^2 - h r^2, H0 = H2 + K"""
    P = r * r - m - h * r**4
    return np.array([[(3 * h * r**4 - m - r * r) / (r * P), r * r * s / P, 2 * r * r * s / P],
                     [(k * P + 3 * r**4 * s * s) / (3 * r * r * s * P), 2 * (h * r**4 - m) / (r * P), 0.0],
                     [k / (3 * r * r * s), 1 / r, (2 * m - r * r) / (r * P)]])


def tie(r, s, k, m, h):
    P = r * r - m - h * r**4
    last = -h * k * r**4 + 12 * h * m * r * r - k * m + k * r * r + 3 * r**4 * s * s - 3 * r * r
    return np.array([(-h * k * r**4 + k * m + 3 * r**4 * s * s) / (r * s), k * r * r + 6 * m - 3 * r * r,
                     -r * r * last / P])


def half(s, k, m, h, r, out):
    """the lump on one side: for one unit of it, and for one unit of the skin's own shift outward, the change of
    (size, clocks, bend in time, bend along the skin)"""
    a = max(r + (6 if s > 0.5 else 0) + (40 if s > 0.5 else 80) / s, 12.0) if out else 1e-3
    if not out and h == 0:
        a = max(a, r - 60 / s)
    w, V = np.linalg.eig(flow(a, s, k, m, h))
    c = tie(a, s, k, m, h)
    V = np.real(V)
    fits = lambda u: abs(c @ u) < 1e-3 * abs(c) @ abs(u)
    good = [(np.real(w[i]) * (-1 if out else 1), i) for i in range(3) if fits(V[:, i])]
    v = V[:, max(good)[1]] if good else np.array([0.0, c[2], -c[1]])

    def rhs(x, y):
        d = flow(x, s, k, m, h) @ y
        return d - (y @ d) / (y @ y) * y
    v = solve_ivp(rhs, [a, r], v / np.linalg.norm(v), rtol=1e-7, atol=1e-11, method="LSODA").y[:, -1]
    v = v * (1 if v[1] + v[2] > 0 else -1)
    d = flow(r, s, k, m, h) @ v
    f, f1, f2 = 1 - m / r**2 - h * r * r, 2 * m / r**3 - 2 * h * r, -6 * m / r**4 - 2 * h
    q = math.sqrt(f)
    one = [v[2], -v[1] - v[2], (s * v[0] - f * (d[1] + d[2]) / 2 - f1 * v[1] / 4) / q, q * (d[2] - v[1] / r) / 2]
    return np.array(one), np.array([2 * q / r, f1 / q, f2 / 2 - f1**2 / (4 * f) + s * s / f, f1 / (2 * r) - f / r**2
                                    + k / (3 * r * r)])


def grows(l, q, share, w, lo=0.03, hi=60.0, n=24, middle=True, mut=False):
    """rates of growth by far clocks: size, clocks and the skin's law (push gained = w x weight gained) must all fit"""
    k, r = l * (l + 2), skin(q, 0.0)[0]
    h = share * (1 - q * q) / r**2 if middle else 0.0
    qi = math.sqrt(1 - h * r * r)

    def det(S):
        a, x = half(S, k, 1.0, 0.0, r, True)
        b, y = half(S / q * qi, k, 0.0, h, r, False) if middle else (a * [1, 1, -1, -1], x * [-1, -1, 1, 1])
        J = x - y
        law = lambda c: c[2] + (2 + 3 * w * (1 if not mut else 0.5)) * c[3]
        M = np.array([[a[0], -b[0], J[0]], [a[1], -b[1], J[1]], [law(a), -law(b), law(J)]])
        M = M / abs(M).max(axis=0)
        return np.linalg.det(M / abs(M).max(axis=1)[:, None])
    g = np.geomspace(lo, hi, n)
    y = [det(S) for S in g]
    return [brentq(det, a, b, xtol=1e-5) for a, b, u, v in zip(g, g[1:], y, y[1:]) if u * v < 0]


def round2(q, share, w):
    """round shaking of a skin round a middle: growth squared, by far clocks; w = push gained for weight gained"""
    r, s, e, p, h = skin(q, share)
    e, p = e / 3, p / 3                                                              # slopes: root(f + v^2), in and out
    bend = lambda f, f1, f2: f2 / (2 * math.sqrt(f)) - f1 * f1 / (4 * f**1.5)
    F2 = bend(s * s, -2 * h * r, -2 * h) - bend(q * q, 2 / r**3, -6 / r**4)
    return q * q * (-3 * (e + p) / r * (1 - 3 * (1 + w)) - F2) / (1 / s - 1 / q)


def t11(mut=False):
    """does the skin round a middle stand?"""
    q = 0.05
    seam = grows(2, q, 0, 0.05 / q**2, 0.3, 2, 8, False, mut)[0] ** 2                # two outsides: the record's
    ok = near(seam, 1 - 0.05 * 11, 0.01)                                             # law 1 - w q^2 (l^2 + 2l + 3)
    rows = []
    for q1, l in ((0.25, 9), (0.25, 40), (0.5, 40)):
        ps = (1 - q1) / (3 * q1)
        law = q1 * math.sqrt(l * (l + 2) * ps) * math.sqrt(1 - q1 * q1)
        got = max(grows(l, q1, 0.0, 1.0, law / 2, law * 2, 8))
        rows.append(got / law)
        ok = ok and near(got, law, 0.03)
    slow = grows(2, 0.25, 0.0, 1.0, 0.05, 5, 12)[0]
    fine = {W: [x for x in grows(2, q, 0.9999999, W / q**2, 0.05, 30, 12)] for W in (0.1, 0.2, 0.8, 1.0)}
    ok = ok and fine[0.1] and not fine[0.2] and not fine[0.8] and fine[1.0]
    edge = [round2(q, z, 0.5 / q**2) for z in (0.9995, 1.0005)]                      # a hair over, a hair under nought
    snap = max(grows(2, q, 0.9995, 0.5 / q**2, 0.3, 60, 14))
    crit = brentq(lambda W: round2(1e-3, 0.0, W / 1e-6), 0.01, 2)
    ok = ok and edge[0] < 0 < edge[1] and snap > 3 and near(crit, 1 / 3, 1e-2)
    return bool(ok), "a skin that pushes and weighs buckles: growth^2 = k x push/weight/r^2 by its own clock (%.3f, " \
        "%.3f, %.3f of it at 9, 40, 40 lobes), 2 lobes %.2f a clock at pace 1/4.  Weight just nought, 2 lobes: %s; " \
        "so between w q^2 = 1/8 and 8/9 no lump grows.  Half in 1,000 of E more on the skin: buckles at %.1f a " \
        "clock; less than nought by as much: off in the round at %.1f a clock" % (*rows, slow, ", ".join(
            "%.1f: %s" % (W, "%.2f" % x[0] if x else "none") for W, x in fine.items()), snap, math.sqrt(edge[1]))


def t12(mut=False):
    """how long it takes, from 3c to 3c, and where a slanting ray comes out"""
    star = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
    rows = []
    for q in (0.25, 1e-2, 1 / CL5):
        d = q * q / (1 + math.sqrt(1 - q * q)) / math.sqrt(1 - q * q)                # r - 1, without loss of figures
        out = 2 * (star(3.0) - (1 + d + 0.5 * math.log(d / (2 + d))))
        full = 2 * math.log((1 + math.sqrt(1 - q * q)) / q) / (1 - q * q)
        rows.append((q, out, out + 2 * (1 + d) / q, out + full))
    seam = 2 * star(3.0) + 2 * math.log(2 / rows[2][0]) - 2 + (0 if not mut else 5)
    ok = near(seam, rows[2][1], 1e-3)
    b, r0 = 0.7, 1 / math.sqrt(1 - 1e-8)                                             # filled: a ray of slant b
    low = b / math.sqrt(1 + b * b)                                                   # how near the middle it comes
    slow = lambda r: math.sqrt(max(1 + b * b - b * b / r**2, 1e-300))
    step = lambda y: 2 * b * y / ((low + y * y) ** 2 * slow(low + y * y))
    swept = 2 * quad(step, 1e-7, math.sqrt(r0 - low), limit=200)[0]
    ok = ok and near(PI - swept, 2 * math.atan(b), 1e-3)
    return ok, "pace: sewn seam, plain room, filled room: " + "; ".join("%.1e: %.1f, %.3g, %.1f" % x for x in rows) + \
        " clocks.  The filled one sends a slanting ray 2 arctan(b) beside the opposite point"


# --------------------------------------------------------------------------------------- hand it over; turn it in time
def t13(mut=False):
    """our light as gravity's wave, at this place"""
    share = [(math.sqrt(3) * 1.4 * 3 * c / ell) ** (2 if not mut else 1) for c, ell in SIZE]
    ok = 1e-15 < share[0] < 1e-13 and 1e-21 < share[1] < 1e-19
    return ok, "of light that runs 3 c in the strongest lines %.0e or %.0e becomes gravity's wave; the colour " \
        "stays, so for all of it 1.05 ell/b of street is asked, %.0e or %.0e c" % (
            *share, *(1.05 * e / 1.4 / c for c, e in SIZE))


def t14(mut=False):
    """a sudden change of the medium everywhere at once"""
    z1, z2, w1, w2 = sp.symbols("z1 z2 w1 w2", positive=True)
    # one wave number; D and B carried over; quanta = energy/colour, x = z2/z1
    F, B = sp.symbols("F B")
    s = sp.solve([F + B - 1, (F - B) / z2 - 1 / z1], [F, B], dict=True)[0] if not mut else {F: 1, B: 0}
    x = sp.symbols("x", positive=True)
    nf, nb = [sp.simplify((s[y] ** 2 * z1 / z2).subs(z2, x * z1)) for y in (F, B)]
    ok = sp.simplify(nf - nb - 1) == 0 and nb != 0
    back = lambda v: float(nb.subs(x, v)) if not mut else 0.0
    lines = [back(1 + b * b) for b in (1.0, 1.4, 1.5)]                               # 676's law: x = 1 + b^2
    full = 3 + 2 * math.sqrt(2)
    ok = ok and near(back(full), 1, 1e-9) and near(lines[1], 0.3245, 1e-3)
    place = [math.exp(-2 * PI * w) for w in (0.85, 1.03, 1.2)]
    return bool(ok), "quanta on minus quanta back = 1, so back is always under half of all, and each one turned " \
        "makes a second one run on: 2 quanta of work each.  Lines laid at a stroke, b = 1, 1.4, 1.5: %.3f, %.3f, " \
        "%.3f back for each that came; one for one at x = %.2f, b = %.2f.  By the still clock %.2f, %.2f, %.2f %%" % (
            *lines, full, math.sqrt(full - 1), *(100 * p for p in place))


def t15(mut=False):
    """for a proof at the place: the bend stays small, and the sphere never gets to nought"""
    r, m, h = sp.symbols("r m h", positive=True)
    f = 1 - m / r**2 - h * r**2
    K = sp.simplify(sp.diff(f, r, 2) ** 2 + 6 * (sp.diff(f, r) / r) ** 2 + 12 * ((1 - f) / r**2) ** 2)
    out, fill = K.subs({m: 1, h: 0, r: 1}), sp.simplify(K.subs(m, 0))
    ok = out == (72 if not mut else 40) and sp.simplify(fill - 40 * h**2) == 0
    return ok, "bend squared %s/c^4 at the face, %s h^2 in a filled middle, nought in a plain one: a bend of 4e-18 " \
        "of the bulk's limit; so QB's own rule for r = 0 has nothing to act on" % (out, fill / h**2)


def over(r0, b, w, hole=True):
    """share of light of one lobe, colour w, that gets over the collar at the first go (Maxwell's law on the plane)"""
    so = run(r0, b * r0 * r0, hole, 80.0, 1e-10)
    S, X = CubicSpline(so.t, so.y[0]), CubicSpline(so.t, so.y[1])
    turn = []
    for start in ([1.0, 0.0], [0.0, 1.0]):                                           # the even and the odd wave
        def rhs(s, y):
            r = float(S(s))
            n = math.sqrt(1 - 1 / r**2) if hole else 1.0
            return [y[1] / n, (2 * n * n / (r * math.sin(float(X(s)))) ** 2 - w * w) * y[0] / n]
        y = solve_ivp(rhs, [0, so.t[-1]], start, rtol=1e-8, atol=1e-10).y[:, -1]
        z = w * so.y[0][-1] * math.sin(so.y[1][-1])
        j, n1 = math.sin(z) / z - math.cos(z), -math.cos(z) / z - math.sin(z)
        dj, dn = math.cos(z) / z - math.sin(z) / z**2 + math.sin(z), math.sin(z) / z + math.cos(z) / z**2 - math.cos(z)
        a = np.linalg.solve([[j, n1], [w * dj, w * dn]], y)
        turn.append(math.atan2(a[1], a[0]))
    return math.sin(turn[0] - turn[1]) ** 2


def t16(mut=False):
    """light of ours over the collar"""
    flat = over(1.0, 1.0, 1.03, False)                                               # the record's tube, plain law: 11
    a = [over(r0, 1.25, w) for r0 in (1.0058, 1.0254) for w in (0.85, 1.03, 1.2)]
    far = over(1.55, 1.4, 1.03)
    ok = near(flat, 0.11 if not mut else 0.5, 0.12) and min(a) > 0.5 and a[1] > 0.9 and a[4] > 0.95 and far > 0.99
    return ok, "in 100, at the first go, colours 0.85, 1.03, 1.2: %.0f, %.0f, %.0f with planes 1.2 c apart, %.0f, " \
        "%.0f, %.0f with 2 c; %.1f at a waist of 1.55 c; %.0f without a hole (the record: 11)" % (
            *(100 * x for x in a), 100 * far, 100 * flat)


CHECKS = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16]


def main():
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    bad = 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            ok, txt = c()
            bad += not ok
            print("T%-2d %s %4.1fs %s: %s" % (i, "ok  " if ok else "FAIL", time.time() - t, c.__doc__, txt), flush=True)
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, KeyError):
                caught = True
            bad += not caught
            print("M%-2d %s %4.1fs" % (i, "caught" if caught else "NOT CAUGHT", time.time() - t), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
