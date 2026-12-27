#!/usr/bin/env python3
"""oneway_775.py -- item 775, what could make an open corridor one way.  The page is ONEWAY-775.md.  Own code.

Units: hbar = c = 1, the neck's still waist = r_h = 1, a clock r_h/c; pushes in half a lone plane's, T.
  exact:    A1 A2 A3 (counts of charges), A4's difference, B1, C2.
  computed: A4's sizes, C1, C3, C4, C5, C6 (thin round sheets with their lines, 676's law, weight left out).
  estimate: A5, A6, B2, C7.
  read:     the record: lines of the neck 1.4e9 or 5.4e7 at b = 1 and its weight 5.7e-8 or 8.8e-11 E (LACK-769), lanes
            x clocks 6.94e28 for E with all its bits (CHECK-772, F3), a pole 57,000 or 454 TeV, l; in print |g| < 1.1e-25
            for B - L without rest mass (2507.02723, p. 1).
  recalled: the known kinds' charges; |g| under some 3e-4 for B - L between 1 and 10 GeV.
  stored:   SNAP, what holds a line against snapping with half a push, got here by running the record's own solver
            (magnetic_weight.Loop(20), ratio x 2^(1/4)); it gives CHECK-769's 135, 99, 77.
  assumed:  the pull is a ring that presses each sheet toward the other; two walls that meet at waist nought part;
            lines go evenly along the neck when poles are torn out; B - L's sheet law is 676's.
How C moves: with s the energy along the sheet, X = (r, z) obeys X_tt = d/ds(W^2 X_s) - W grad W X_s^2, W^2 = r^4 + F^2,
F the lines; X_t . X_s = 0 and X_t^2 + W^2 X_s^2 = 1 stay true, and are watched.
Run: python3 oneway_775.py [--selftest | --mutants]      (under a minute each; numpy, scipy)
"""
import itertools
import math
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

PI, AL, E0, NT = math.pi, 1 / 137.036, 4.14e27, 6.94e28
A, ELL, GEV = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6), (23.2, .94)
CL = tuple(a / 2.998e8 for a in A)
N1, BILL, POLE, FIRST = (1.4e9, 5.4e7), (5.7e-8, 8.8e-11), (5.7e7, 4.54e5), (1.1e6, 9e3)
JOULE = tuple(E0 * g * 1.602e-10 for g in GEV)
SB = np.array([1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3., 4., 5., 7., 10.])
SNAP = np.array([135.18, 118.4, 99.04, 76.63, 61.52, 51., 37.32, 29.06, 19.73, 14.74, 9.59, 6.2])

# ------------------------------------------------------------------ A: lanes home through the bulk
# left-handed kinds of one family: name, colours, weak halves, hypercharge, B - L
KIND = [("Q", 3, (Fr(1, 2), Fr(-1, 2)), Fr(1, 6), Fr(1, 3)), ("u^c", -3, (0,), Fr(-2, 3), Fr(-1, 3)),
        ("d^c", -3, (0,), Fr(1, 3), Fr(-1, 3)), ("L", 1, (Fr(1, 2), Fr(-1, 2)), Fr(-1, 2), Fr(-1)),
        ("e^c", 1, (0,), Fr(1), Fr(1))]


def lanes(y, w, col, x, fam=3):
    """lanes one way and the other for a line with y of hypercharge, w of weak, col of colour, x of B - L"""
    go = back = Fr(0); whole = True
    for _, c, ws, hy, bl in KIND:
        for k, h in itertools.product(range(abs(c)), ws):
            m = y * hy + w * h + x * bl + (0 if abs(c) == 1 else (1 if c > 0 else -1) * col[k])
            whole &= Fr(m).denominator == 1
            go, back = go + max(m, 0), back + max(-m, 0)
    return fam * go, fam * back, whole


def a1(mut=False):
    third = (Fr(1, 3), Fr(1, 3), Fr(-2, 3)); none = (0, 0, 0); worst = 0
    for y, w, c in itertools.product(range(-6, 7), range(-3, 4), range(-3, 4)):
        g, b, _ = lanes(y, w, tuple(c * t for t in third), 0); worst = max(worst, abs(g - b))
    light = lanes(1, 1, third, 0)                                                # a line that every known kind allows
    least = lanes(0, 0, tuple(-t for t in third), 1); plain = lanes(0, 0, none, 3)
    also = lanes(1, 1, none, 1) if not mut else lanes(1, 1, none, 0)            # both on one line: colour drops out
    ok = worst == 0 and least == (9, 12, True) and plain[1] - plain[0] == 9 and light[2] and light[0] == light[1]
    ok = ok and also[1] - also[0] == 3
    return ok, "637 kinds of line made of the known forces: over less back is 0 each time (light's least: %s " \
        "and %s). A " \
        "line of B - L with colour in it: %s one way, %s the other, rest 3. Without colour 9. The rest is the " \
        "same 3 " \
        "with light's line beside it" % (*light[:2], least[1], least[0])


def a2(mut=False):
    """a force of any charges that lets the known rest masses be: u^c = -Q - H, d^c = -Q + H, e^c = H - L"""
    rng = [Fr(k, 6) for k in range(-12, 13)]; quark = 0; home = []
    for q, l, h in itertools.product(rng, rng, rng):
        if not (q or l or h):
            continue
        ch = [(6, q), (3, -q - h), (3, -q + h), (2, l), (1, h - l if not mut else abs(h - l) + 1)]
        quark = max(quark, abs(sum(n * c for n, c in ch[:3])))
        up, dn = sum(n * c for n, c in ch if c > 0), -sum(n * c for n, c in ch if c < 0)
        if not mut and up - dn != l + h:
            return False, "count"
        home.append((min(up, dn) / max(up, dn), q, l, h))
    low = min(home)
    return quark == 0 and low[0] == Fr(1, 2), "15,624 forces that let the known rest masses be: quarks always leave " \
        "nought, leptons leave L + H a family, just the missing hand of the neutrino. None is without lanes " \
        "home: at " \
        "best %s back for one over (Q, L, H = %s, %s, %s)" % low[:4]


def a3(mut=False):
    s = lambda f: 3 * sum(abs(c) * len(ws) * f(hy, bl) for _, c, ws, hy, bl in KIND)
    cube, grav, yy, y1 = s(lambda y, x: x ** 3), s(lambda y, x: x), s(lambda y, x: x * y * y), s(lambda y, x: x * x * y)
    weak = 3 * sum(abs(c) * bl for _, c, ws, _, bl in KIND if len(ws) == 2)
    col = 3 * sum(len(ws) * bl for _, c, ws, _, bl in KIND if abs(c) == 3)
    own = s(lambda y, x: y ** 3), s(lambda y, x: y)
    ok = (cube, grav) == (-3, -3) and yy == y1 == weak == col == own[0] == own[1] == 0
    if mut:
        ok = ok and (cube + 1) == -3                                            # one hand put back on the plane
    return ok, "what the bulk has to carry for B - L: %s (cube) and %s (gravity); with light's charge, the weak " \
        "and the " \
        "strong force: 0, 0, 0, 0. So it is a whole number, 3, one for each right-handed neutrino that isn't on our " \
        "plane, and it leaves light alone. Light's own sums: 0 and 0" % (cube, grav)


def star(a, b, n):
    """two stretches one after the other; ways over: N, ways back: M; S = [[t, r2], [r1, t2]] blocks"""
    # t over, q: back from right, r: from left
    (t1, q1, r1, u1), (t2, q2, r2, u2) = a, b
    i = np.linalg.inv(np.eye(q1.shape[0]) - q1 @ r2); j = np.linalg.inv(np.eye(r2.shape[0]) - r2 @ q1)
    return t2 @ i @ t1, q2 + t2 @ i @ q1 @ u2, r1 + u1 @ j @ r2 @ t1, u1 @ j @ u2


def a4(mut=False):
    """a neck with 12 lanes over, 9 back, that mix (rest mass, dirt): N + M in and out at each stretch"""
    rng = np.random.default_rng(3); N, M = (12, 9) if not mut else (12, 12); out = []

    def bit(e):
        H = rng.normal(size=(N + M,) * 2) + 1j * rng.normal(size=(N + M,) * 2); w, v = np.linalg.eigh(H + H.conj().T)
        U = v @ np.diag(np.exp(1j * e * w)) @ v.conj().T                        # in: N from left, M from right
        return U[:N, :N], U[:N, N:], U[N:, :N], U[N:, N:]
    T = bit(.05)
    for k in range(1, 1201):
        if k in (1, 100, 400, 1200):
            out.append(((abs(T[0]) ** 2).sum(), (abs(T[3]) ** 2).sum()))
        T = star(T, bit(.05), N)
    ok = all(abs(o - b - 3) < 1e-6 for o, b in out) and out[-1][1] < .05 and out[-1][0] > 2.99
    m = np.linalg.svd(rng.normal(size=(9, 12)))[1]                              # rest mass pairs lanes: rank at most 9
    return ok and len(m) == 9, "12 lanes over and 9 back that mix on the way: over %s, back %s. Over less back " \
        "stays 3 " \
        "exactly. Rest mass can pair 9 with 9, so 3 lanes stay without any, whatever acts on the plane" % (
            ", ".join("%.2f" % o[0] for o in out), ", ".join("%.2g" % o[1] for o in out))


def a5(mut=False):
    e = math.sqrt(4 * PI * AL); one = [e / n for n in N1]                       # g at which one line holds the neck
    far = [o / 1.1e-25 for o in one]; g = 3e-4; n = [N * g / e for N in N1]
    t = [NT / (3 * k) * c for k, c in zip(n, CL)]; t1 = [NT / 3 * c for c in CL]
    wt = [PI / o ** 2 / (b * E0) for o, b in zip(one, BILL)]                    # one line's own weight over the neck's
    if mut:
        far = [o / 1e-4 for o in one]
    top = [math.sqrt(E0 / (k * 2 * k / (2 * .6))) * G for k, G in zip(n, GEV)]  # strings out to where carriers let go
    off = [k / 1.2 * a for k, a in zip(n, A)]
    hold = (e / g) ** 2                             # what holds a line goes as 1/strength^2 on 676's law
    ok = min(far) > 1e14 and 1e5 < hold < 1e7 and 1e6 < n[0] < 2e6 and .1 < wt[0] < 10 and .1 < wt[1] < 10
    return ok, "a line of a weaker force weighs more, pi/g^2 units: one alone fills the neck's bill at g = %.0e and " \
        "%.0e, %.0e and %.0e times over what is allowed without rest mass. At g = 3e-4: %.1e and %.1e lines, 3 " \
        "lanes " \
        "each, E in %.1e and %.1e s; with one line %.0f min and %.1f h. The carriers let go some %.0e, %.0e m " \
        "out; the " \
        "bulk's lines out to there weigh less than E if each pulls under (%.0e, %.0e GeV)^2. Such a "\
        "line is held %.0e times as well as light's against snapping" % (
            *one, *far, *n, *t, t1[0] / 60, t1[1] / 3600, *off, *top, hold)


def a6(mut=False):
    out = []
    for N, c in zip(N1, CL):
        g = 3e-4; n = N * g / math.sqrt(4 * PI * AL); v = 2 * 1.31103 * g * g / (4 * PI) * 2 / 2     # 2.622 alpha_x
        leak = 3 * n * v / (2 * PI) * (1 if not mut else 0)                     # charge that the bulk takes, a clock
        come = 7.3e27 / (NT / (3 * n)); Q = math.sqrt(come / 2 / leak) if leak else math.inf
        out.append((v, leak, Q, Q * v, 3 * n * (Q * v) ** 2 / (4 * PI) * NT / (3 * n) / E0))
    ok = all(o[3] < .01 and o[4] < 1e-6 for o in out)
    return ok, "left to chance the count of charges over is off by %.0e and %.0e, no more, for the bulk takes " \
        "the rest " \
        "away at %.0e and %.0e a clock; the pull back is %.0e and %.0e units against a carrier's 0.57, and it costs " \
        "%.0e and %.0e E" % tuple(o[k] for k in (2, 1, 3, 4) for o in out)


# ------------------------------------------------------------------ B: the bulk as a third door
def b1(mut=False):
    rng = np.random.default_rng(5); worst = tie = 0; top = []
    for N, K in ((6, 0), (6, 1), (6, 3), (6, 6), (4, 9)):
        best = 0
        for _ in range(60):
            n = 2 * N + K; H = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); S = np.linalg.qr(H)[0]
            P = abs(S) ** 2; o, b = P[N:2 * N, :N].sum(), P[:N, N:2 * N].sum(); best = max(best, abs(o - b))
            ring = P[:N, 2 * N:].sum() - P[2 * N:, :N].sum(); worst = max(worst, abs(o - b - ring))
            Q = abs(S @ (S.T if not mut else np.eye(n))) ** 2
            tie = max(tie, abs(Q[N:2 * N, :N].sum() - Q[:N, N:2 * N].sum()))   # time's mirror
        top.append(best <= K + 1e-9)
    # the perfect ring: 1 to 2, 2 to 3, 3 to 1
    N = 5; R = np.zeros((3 * N, 3 * N))
    for k in range(N):
        R[N + k, k] = R[2 * N + k, N + k] = R[k, 2 * N + k] = 1
    perfect = np.allclose(R @ R.T, np.eye(3 * N)) and R[N:2 * N, :N].sum() == N and R[:N, N:2 * N].sum() == 0
    return worst < 1e-10 and tie < 1e-10 and all(top) and perfect, "three doors, nothing lost: over less back = " \
        "what " \
        "comes to us from the bulk less what goes there (to %.0e), so it is at most the number of the bulk's " \
        "open lanes. " \
        "With time's mirror whole, over = back at any number (%.0e). A perfect ring exists" % (worst, tie)


def b2(mut=False):
    q = [1.03 * g for g in GEV]; shut = [f / x for f, x in zip(FIRST, q)]
    leak = [3.71 * a / l for a, l in zip(A, ELL)]
    nu = [(5e-11 / x) ** 2 for x in q]; gr = [l / a for l, a in zip(ELL, A)]
    if mut:
        shut = [1 / s for s in shut]
    return min(shut) > 1e3 and max(leak) < 1e-7, "light and charge would need %.0e and %.0e times a quantum's " \
        "energy to " \
        "leave our plane: 0 open lanes, against 9 a line. Shakes of the plane go into the bulk by some %.0e, %.0e a " \
        "crossing, neutrinos by some %.0e, %.0e. Gravity's waves of this size aren't held at all: %.0e, %.0e clocks" % (
            *shut, *leak, *nu, *gr)


# ------------------------------------------------------------------ C: it shuts behind the README.  F = 1 at the start
class Neck:
    """upper sheet (or both, whole=True) of a still neck of waist a held by a ring of pull q at 3a, width 0.8a"""
    def __init__(o, a, q, smax=42., h=.02, hmax=.08, n=N1[0], snap=True, whole=False, ring=3., wide=.8):
        o.a, o.q, o.r0, o.wd, o.F, o.n, o.snap, o.h, o.t, o.lost = a, q, ring * a, wide * a, 1., n, snap, h, 0., 0.
        s = [0.]; d = h
        while s[-1] < smax:
            s.append(s[-1] + d); d = min(d * 1.03, hmax)

        def f(_, y):
            W = math.sqrt(y[0] ** 4 + 1); return [math.sin(y[2]), math.cos(y[2]), (
                2 * y[0] ** 3 / W * math.cos(y[2]) - q * float(o.ring(y[0]))) / W]
        r, z, p = solve_ivp(f, (0, s[-1]), [a, 0, 0], t_eval=s, rtol=1e-10, atol=1e-11, max_step=.2).y
        o.rest = 2 * (z[-1] + math.sqrt(r[-1] ** 4 + 1) * math.cos(p[-1]) / r[-1]); o.near = 2 * np.interp(o.r0, r, z)
        o.x = np.array([r, z])
        if whole:
            o.x = np.concatenate([o.x[:, :0:-1] * np.array([[1], [-1]]), o.x], 1)
        o.pin = None if whole else 0; o.half = 1 if whole else 2
        o.v = np.zeros_like(o.x); o.k = o.W() * np.hypot(*np.diff(o.x))

    def ring(o, r): return np.exp(-((r - o.r0) / o.wd) ** 2 / 2) / math.sqrt(2 * PI) / o.wd
    def mid(o): return (o.x[0, 1:] + o.x[0, :-1]) / 2
    def W(o): return np.sqrt(o.mid() ** 4 + o.F ** 2)
    def mass(o): return (np.r_[o.k, 0] + np.r_[0, o.k]) / 2

    def pull(o, q):
        d = np.diff(o.x); w = o.ring(o.mid())
        w = w * (q if np.isscalar(q) else np.where(np.arange(len(w)) < len(w) // 2, *q))
        return np.array([w * d[1], -w * d[0]])

    def kick(o, h, q):
        d = np.diff(o.x); t = o.W() ** 2 * d / o.k; f = np.zeros_like(o.x); f[:, :-1] += t; f[:, 1:] -= t
        g = o.mid() ** 3 * (d ** 2).sum(0) / o.k; f[0, :-1] -= g; f[0, 1:] -= g
        if np.any(q):
            p = o.pull(q) / 2; f[:, :-1] += p; f[:, 1:] += p
        o.v += h * f / o.mass(); o.v[:, -1] = 0
        if o.pin == 0:
            o.v[1, 0] = 0
        else:
            o.v[:, 0] = 0

    def going(o):
        """share of the lines torn out a unit of time: (g B)^2/(8 pi^3) exp(-S) a volume, each pair takes one line"""
        r = np.abs(o.mid()); near = r < 3; r = np.maximum(r, 1e-3); b = o.F / r ** 2
        S = np.exp(np.interp(np.log(b), np.log(SB), np.log(SNAP))) * np.minimum(1, 10 / b)
        rate = (o.n / 4 / AL) ** 2 * b * b / (1 + b * b) / (8 * PI ** 3) * np.exp(-S)
        return o.half * (4 * PI * r * r * np.hypot(*np.diff(o.x)) * rate * near).sum() / o.n / o.F

    def step(o, dt, q=0.):
        o.kick(dt / 2, q); o.x += dt * o.v; m0 = o.mass()
        if np.any(q):
            o.k = o.k + dt * (o.pull(q) * (o.v[:, 1:] + o.v[:, :-1]) / 2).sum(0)
        if o.snap and o.F > 0:
            F1 = o.F * math.exp(-min(o.going() * dt, 50)); F1 = F1 if F1 > 1e-6 else 0.
            k1 = np.sqrt(np.maximum(o.k ** 2 + (F1 * F1 - o.F ** 2) * (np.diff(o.x) ** 2).sum(0), 1e-300))
            o.lost += o.half * (o.k - k1).sum(); o.k, o.F = k1, F1
        o.v *= m0 / o.mass(); o.t += dt; o.kick(dt / 2, q)

    def miss(o):
        v = (o.v[:, 1:] + o.v[:, :-1]) / 2
        return abs((v ** 2).sum(0) + o.W() ** 2 * (np.diff(o.x) ** 2).sum(0) / o.k ** 2 - 1).max()


def follow(o, fade=0., tmax=60., keep=False, pull=None, stop=.03):
    """until the waist is shut (or tmax): times in waists; what is torn when; the speeds of light, link by link"""
    got = {}; H = []; out = "stands"; opened = 0; bad = 0
    q = pull or (lambda t: o.q * max(0., 1 - t / fade) if fade else 0.)
    while o.t < tmax * o.a:
        c = o.W() / o.k; dt = min(.4 * o.h, .7 / c.max())                       # links grow or shrink in light's time
        if keep:
            H.append((c, o.x[0] / o.a, dt))
        o.step(dt, q(o.t / o.a)); w = o.x[0].min() / o.a; opened = max(opened, w)
        for m in (.9, .1):
            if o.F < m and m not in got:
                got[m] = (o.t / o.a, o.F / (w * o.a) ** 2); bad = max(bad, o.miss())
        if w < stop:
            out = "shuts"; break
        if w > 12:
            out = "opens"; break
    return dict(end=out, t=o.t / o.a, z=float(o.x[1, o.x[0].argmin()]) / o.a, got=got, H=H, top=opened, bad=bad,
                v=float(o.v[0, o.x[0].argmin()]))


def last(run, start=2.65):
    """the last light that gets to the waist: where it is when the pull ends, and when it left 3 radii; and when light
    that is at `start` when the pull ends gets to the waist and to 3 radii on the far side"""
    H, a = run["H"], run["a"]; j = 0.; t = run["t"]; left = None
    for sp, r, dt in reversed(H):
        j += sp[min(int(j), len(sp) - 1)] * dt; t -= dt / a; at = np.interp(j, np.arange(len(r)), r)
        if left is None and at >= 3:
            left = t
    j = np.interp(start, H[0][1], np.arange(len(H[0][1]))); go = -1; mid = far = None; t = 0
    for sp, r, dt in H:
        i = min(max(int(j if go > 0 else j - 1e-9), 0), len(sp) - 1); j += go * sp[i] * dt; t += dt / a
        if go < 0 and j <= 0:
            go, j, mid = 1, -j, t
        if go > 0 and np.interp(j, np.arange(len(r)), r) >= 3:
            far = t; break
    return at, left, mid, far


# b = 1.11, 8.7 at rest, 3.8 at the ring
BASE = (.95, 5.45)


def c1(mut=False):
    """own still shapes: the bare bill law; and how far the pull may stray while the neck stands with its lines"""
    def bill(a):
        W0 = math.sqrt(a ** 4 + (1 if not mut else .5)); u = np.linspace(1e-3, 1, 200001) ** 2 * 30; r = a + u * u
        W = np.sqrt(r ** 4 + 1); e = (W * W / np.sqrt(W * W - W0 * W0) - r * r) * 2 * u
        return 8 * PI * (((e[1:] + e[:-1]) / 2 * np.diff(u)).sum() - a ** 3 / 3 + W0 ** 2 / 2 / r[-1]) / a ** 3

    def need(b, gap=7.98):
        return brentq(lambda q: Neck(b ** -.5, q, smax=60, h=.2, hmax=.5, ring=2.85 * b ** .5, wide=.76 * b ** .5).rest
                      - gap, 3.5, 6, xtol=1e-6)
    p = {b: need(b) for b in (1., 1.03, 1.11, 1.25, 1.4)}; top = max(p.values())
    ok = abs(bill(1.) - 43.92) < .05 and abs(bill(.95) - 10.98 * (1 + 3 / .95 ** 4)) < .06
    ok = ok and p[1.] < top > p[1.11] > p[1.4]
    return ok and .015 < 1 - p[1.4] / top < .025, "bill %.2f at b = 1 (10.98 x 4). Rest gap 8.4 waists: the " \
        "pull is %s " \
        "at b = %s. Over %.3f nothing stands, and under b = 1.4's lines snap within a write: the pull has to keep " \
        "to 1 in %.0f for the whole write" % (bill(1.), ", ".join("%.3f" % v for v in p.values()), ", ".join(
            "%g" % b for b in p), top, 1 / (1 - p[1.4] / top))


def c2(mut=False):
    """at a held gap 2.622 d the still neck has F = b d^2/(1 + b^2): fewer lines, stronger field; and the bare hill"""
    d = 3.04; F = lambda b: b * d * d / (1 + b * b)
    bs = np.linspace(1.001, 60, 5000) if not mut else np.linspace(.1, 60, 50)
    falls = bool((np.diff(F(bs)) < 0).all()); hill = max(1 / math.sqrt(1 + b * b) for b in (1., 1.2, 1.4))
    a = brentq(lambda a: a * a + 1 / a ** 2 - d * d, .01, 1)
    return falls and hill < 1 and abs(1 / a ** 2 - 9.15) < .1, "each line lost makes the field of the others " \
        "stronger, " \
        "for every b over 1: once lines go, all go. A neck that has lost its lines is %.2f of the bare hill's " \
        "width or " \
        "less: it shuts and never opens. With no snapping at all 8.4 waists apart leaves a still neck of %.2f " \
        "waist, b " \
        "%.1f, as open for the lanes as before" % (hill, a / .95, 1 / a ** 2)


def c3(mut=False):
    """the pull ends at once"""
    o = Neck(*BASE, snap=not mut); held = Neck(*BASE)
    while held.t < 15:
        held.step(.4 * held.h, held.q)
    runs = [follow(o), follow(Neck(*BASE, h=.01, hmax=.04)), follow(Neck(*BASE, n=N1[1]))]
    free = Neck(*BASE, snap=False); e0 = free.k.sum(); follow(free, tmax=12, stop=-9); r = runs[0]
    ok = all(x["end"] == "shuts" for x in runs) and abs(r["t"] - runs[1]["t"]) < .02
    ok = ok and abs(held.x[0, 0] / .95 - 1) < .01
    return ok and r["bad"] < .01 and 3.1 < r["t"] < 3.4, "held: stands (waist %.3f after 16 clocks). Let go: a " \
        "tenth of " \
        "the lines is gone after %.2f clocks at b = %.1f, nine tenths after %.2f, shut after %.2f (half the " \
        "step: %.2f; " \
        "large mouth: %.2f, b = %.1f). Watch kept to %.0e. If no line ever snapped: waist %.2f after 12 clocks, " \
        "ringing" % (held.x[0, 0] / .95, *r["got"][.9], r["got"][.1][0], r["t"], runs[1]["t"], runs[2]["t"],
                     runs[2]["got"][.9][1], r["bad"], free.x[0, 0] / .95)


def c4(mut=False):
    """who still gets through, for several necks: (waist, pull, ring)"""
    rows = []
    for a, q, ring, wide in ((*BASE, 3., .8), (.95, 3., 3., .8), (.9, 5., 3., .8),
                             (.85, 4.5, 3., .8), (.9, 10., 3., .8),
                             (.95, 9., 5., 1.2)):
        o = Neck(a, q if not mut else .5, ring=ring, wide=wide); r = follow(o, keep=True); r["a"] = a; rows.append((
            1 / a ** 2, o.rest / a, ring, r["t"], last(r)[0], r["end"]))
    at = [x[4] for x in rows]
    ok = all(x[5] == "shuts" for x in rows) and 2.5 < at[0] < 2.8 and all(x[4] < x[2] + .35 for x in rows)
    return ok, "b, gap at rest, ring, shut after, and how near the middle light must be when the pull ends to get " \
        "through, either way: " + "; ".join("%.2f, %.1f, %g, %.2f, %.2f" % x[:5] for x in rows)


def c5(mut=False):
    """slow fades, begun when the README's last part is 2.65 radii from the middle; and small gaps at rest"""
    rows = []
    for T in (0, 1, 3, 10, 20, 30):
        r = follow(Neck(*BASE, smax=50 + T), fade=T * BASE[0], keep=True, tmax=60 + T, pull=(
            lambda t, T=T: BASE[1] * max(0., 1 - t / T) if T else 0.)); r["a"] = BASE[0]
        _, left, mid, far = last(r, 2.6); rows.append((T, r["t"], left, mid, far))
    slow = [(T, float(np.exp(np.interp(-math.log(25 + math.log(T)), -np.log(SNAP), np.log(SB)))))
            for T in (1e3, 1e10, 5e22)]
    gaps = []
    for q in (.5, 1., 1.25, 2.):
        o = Neck(.95, q * (1 if not mut else 3), smax=60); r = follow(o, tmax=30)
        gaps.append((o.rest / .95, r["end"], r["t"]))
    ok = [g[1] for g in gaps] == ["stands", "stands", "shuts", "shuts"] and rows[0][1] < rows[3][1] < rows[5][1]
    late = [x for x in rows if x[4] and x[2] is not None and x[2] > x[4]]
    fmt = lambda x: "-" if x is None else "%.1f" % x
    return ok, "fade, shut, the last light back leaves 3 radii at, README's last part at the middle, and at 3 " \
        "radii over " \
        "there: " + "; ".join("%d, %.1f, %s, %s, %s" % (x[0], x[1], fmt(x[2]), fmt(x[3]), fmt(x[4])) for x in rows) + \
        ". Something sent after the README's end gets back only for fades of %s. Lines snap at b = %s for fades " \
        "of 1e3, " \
        "1e10, 5e22 clocks. Gap at rest: " % (", ".join("%d" % x[0] for x in late) or "none", ", ".join(
            "%.1f" % s[1] for s in slow)) + "; ".join("%.1f %s (%.1f)" % g for g in gaps)


def c6(mut=False):
    """one sheet lets go and the other later; and a pull a little too strong"""
    q = BASE[1]
    one = [follow(Neck(*BASE, whole=True), pull=lambda t, L=L: (0., q if t < L else 0.)) for L in (1, 4, 99)]
    by = (.97, 1.001, 1.003, 1.03) if not mut else (.97, .98, .99, 1.)
    strong = [follow(Neck(*BASE, smax=90), pull=lambda t, s=s: q * s, tmax=60) for s in by]
    ends = [x["end"] for x in strong]
    return all(x["end"] == "shuts" for x in one) and ends == ["stands", "stands", "opens", "opens"], "one sheet " \
        "let go, " \
        "the other 1, 4 clocks later or never: shut after %s. Pull times 0.97, 1.001, 1.003, 1.03, kept on: %s " \
        "(at %.0f " \
        "and %.0f clocks the waist is 12 times as wide, at %.2f and %.2f of light's speed)" % (
            ", ".join("%.2f" % x["t"] for x in one), ", ".join(ends),
                                                        strong[2]["t"], strong[3]["t"], strong[2]["v"], strong[3]["v"])


def c7(mut=False):
    """amounts: a unit of push x waist^3 is BILL/43.92 E"""
    a, q = BASE; o = Neck(a, q, smax=200, h=.01, hmax=.05); r = o.mid(); ds = np.hypot(*np.diff(o.x))
    c = o.W()[-1] * np.diff(o.x)[1, -1] / ds[-1]
    e = 8 * PI * ((o.W() * ds - r * r * np.diff(o.x)[0]).sum() - a ** 3 / 3 + c * c / 2 / o.x[0, -1]) / a ** 3
    s = Neck(a, q); follow(s); lines = 4 * PI * s.lost / a ** 3
    whole = [e / 43.92 * b for b in BILL]; gone = [lines / 43.92 * b for b in BILL]
    J = [w * j for w, j in zip(whole, JOULE)]
    each = [g * E0 * G / n for g, G, n in zip(gone, GEV, N1)]
    poles = [4 * n * p / (E0 * G) for n, p, G in zip(N1, POLE, GEV)]
    T = [3 * 2.998e8 ** 4 / (8 * PI * 6.6743e-11 * l * l) for l in ELL]
    N = [4 * PI * q / a ** 2 * t * x * x for t, x in zip(T, A)]
    tw = [(NT / n if not mut else 7) * k for n, k in zip(N1, CL)]; push = [j / t / 2.998e8 for j, t in zip(JOULE, tw)]
    miss = [x / y for x, y in zip(N, push)]
    ok = 270 < e < 300 and 3e-7 < whole[0] < 5e-7 and min(miss) > 1e10 and lines < e
    return ok, "neck and dimples weigh %.0f push x a^3, %.1e and %.1e E, %.0e and %.0e J; of that %.0f with the " \
        "lines " \
        "(%.0e, %.0e E): %.0e and %.0e GeV for each line torn, poles' rest mass %.0e, %.0e E. The pull: %.0e " \
        "and %.0e N; " \
        "the README's own stream pushes with %.0e and %.0e N, %.0e and %.0e times too little" % (
            e, *whole, *J, lines, *gone, *each, *poles, *N, *push, *miss)


CHECKS = [(f.__name__.upper(), f) for f in (a1, a2, a3, a4, a5, a6, b1, b2, c1, c2, c3, c4, c5, c6, c7)]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in ("", "--selftest", "--mutants"):
        print(__doc__); return 2
    good = 0
    for name, fn in CHECKS:
        try:
            ok, msg = fn(mode == "--mutants")
        except Exception as err:                                                # in --mutants a crash is a catch
            ok, msg = False, repr(err)
        hit = not ok if mode == "--mutants" else bool(ok); good += hit
        word = ("caught" if hit else "MISSED") if mode == "--mutants" else ("ok" if ok else "BAD")
        print("%-3s %-6s %s" % (name, word, "" if mode == "--mutants" else msg), flush=True)
    print("%d/%d" % (good, len(CHECKS))); return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
