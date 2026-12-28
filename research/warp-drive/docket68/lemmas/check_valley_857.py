#!/usr/bin/env python3
"""check_valley_857.py -- second reader of VALLEY-857 (item 857, 1): what sits in the valleys?   Own code, own roads.

Shapes that change along one way only are done by one short formula (kasner), not by a tensor package.  k1 to k13:
exact    : k1 the price of a floor, any number of ways; one more way may close and pay it.  k2 two free floors with clocks
           that RUN: the record's LEAK-767 shape, and a flat-sky one with the bulk's constant (6 and 8 dimensions).  k3 a
           face on the floor and flat skies: planes at rest owe, planes on the move don't.  k4 a plain ball of weight makes
           a free low place of the clocks too.  k5 the face is the floor at one instant only.  k6 the bond 3 pi^2/32.
           k8 a bare sheet through the hole's middle holds nothing at first order.  k12 the whole: 1/cosh.
computed : k7 the hole between two planes, with and without lines (against ONEHOLE-834, READ).  k9 the lead: where the hole
           comes to rest.  k10 the table by the offset's sign.  k11 the dome, by dark energy and by 769's holder.
           k13 the regions, counted by feeling the ground round each one.
READ     : ell 0.667 nm, 10.607 um; c 8.5e-18, 2.1e-16 m; s c^3/E 1.3e-9, 2.0e-12; holds of ONEHOLE-834, 1 (a); k = 1 (GAP-769)
assumed  : thin planes, Einstein's law, planes light beside the hole; the lines' law of 676, sqrt(R^4 + P^2)

python3 check_valley_857.py [--selftest | --mutants]        no argument: the numbers of CHECK-VALLEY-857.md
"""
import itertools
import math
import sys
from functools import lru_cache

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator

PI, CL, G = math.pi, 299792458.0, 6.6743e-11
ELL, HOLE, SR = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (1.3e-9, 2.0e-12)
HL = 67.4e3 / 3.0857e22 * math.sqrt(0.685) / CL                        # one over our sky's reach, 1/m
M = ""


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def zero(e):
    return sp.simplify(sp.together(e)) == 0


# ---- one-way shapes: ds^2 = -N^2 dt^2 + B^2 dq^2 + sum of n_i flat or round ways of size a_i ------------------------------
def kasner(q, B, N, ways):
    """ways: [(size, how many, 1 if round else 0)].  Returns R^t_t, R^q_q, [R^i_i]"""
    d = lambda f: sp.diff(f, q) / B
    all_ = [(N, 1)] + [(a, n) for a, n, _ in ways]
    vol = sp.Mul(*[a ** n for a, n in all_])
    up = lambda a, n, rnd: -d(vol * d(a) / a) / vol + (n - 1) * rnd / a ** 2
    Rq = -sum(n * d(d(a)) / a for a, n in all_)
    return up(N, 1, 0), Rq, [up(a, n, k) for a, n, k in ways]


def k1():
    """weight + push along the way = R_qq - R_tt.  Two kinds of size: r (three ways) and one more way b"""
    l = sp.symbols("l", positive=True)
    r, N, b = (sp.Function(s)(l) for s in "rNb")
    ok = True
    for rnd in (0, 1):
        t, q, _ = kasner(l, sp.Integer(1), N, [(r, 3, rnd)])
        ok &= zero(q - t + 3 * N / r * sp.diff(sp.diff(r, l) / N, l))             # so r'/N may only fall
    t, q, _ = kasner(l, sp.Integer(1), N, [(r, 3, 0), (b, 1, 0)])
    more = sp.diff(sp.diff(b, l) / N, l) * N / b if M != "one_way_only" else 0
    return ok and zero(q - t + 3 * N / r * sp.diff(sp.diff(r, l) / N, l) + more)


def k2():
    """free floors with clocks that run: nothing below nought, a narrowest place, N not nought"""
    r = sp.symbols("r", positive=True)
    f = 1 - 1 / r                                                                  # LEAK-767: planes at y = 0 and 2 pi
    t, q, w = kasner(r, 1 / sp.sqrt(f), sp.Integer(1), [(r, 2, 1), (sp.sqrt(f), 1, 0)])
    ok = all(zero(e) for e in [t, q] + w)
    grow = lambda size, B: sp.simplify(sp.diff(size, r) / B)                       # d size / d ruler
    ok &= sp.limit(grow(r, 1 / sp.sqrt(f)), r, 1) == 0 and sp.diff(f / 2, r).subs(r, 1) > 0   # r'' > 0: a narrowest place
    close = sp.limit(grow(sp.sqrt(f), 1 / sp.sqrt(f)), r, 1)
    ok &= 2 * PI / float(close) / 2 == 2 * PI                                      # half way round: the record's 2 pi a
    for D in (6, 8):                                                               # flat sky, the bulk's constant, one closed way
        f = 1 - r ** -(D - 1)
        size, B = r, 1 / (r * sp.sqrt(f))
        t, q, w = kasner(r, B, r, [(size, D - 3, 0), (r * sp.sqrt(f), 1, 0)])
        ok &= all(zero(e + (D - 1)) for e in [t, q] + w)                           # the empty bulk, one constant
        ok &= (r.subs(r, 1) == 1) == (M != "clocks_stop")                          # clocks run on the floor
        ok &= sp.limit(grow(size, B), r, 1) == 0 and sp.diff(r * r * f / 2, r).subs(r, 1) > 0
        # a sheet all round it at r = R: push = (2/kappa)(K - trace): weight + push along us 0, round the ring above nought
        Kt, Kc = 1 / (r * B), sp.diff(sp.log(r * sp.sqrt(f)), r) / B
        ok &= float((Kc - Kt).subs(r, 3)) > 0 and float(((D - 3) * Kt + Kc).subs(r, 3)) > 0
    return ok


def k3():
    """a face on the floor, flat skies.  N r^3 (ln N/r)' only grows outward, and starts above nought at the face; a plane's
    own weight + push is minus twice (ln N/r)' there: planes at rest owe.  Planes on the move fit, with C/a^4"""
    l = sp.symbols("l", positive=True)
    r, N = sp.Function("r")(l), sp.Function("N")(l)
    t, _, w = kasner(l, sp.Integer(1), N, [(r, 3, 0)])
    flow = sp.diff(N * r ** 3 * sp.diff(sp.log(N / r), l), l) / (N * r ** 3)
    ok = zero(w[0] - t - flow)
    x = sp.symbols("x", positive=True)                                             # x = (face/plane)^4
    Kx, Kt = sp.sqrt(1 - x), (1 + x) / sp.sqrt(1 - x)                              # toward the plane, r^2 - m/r^2
    weight, push = 6 * Kx / 2, -(4 * Kx + 2 * Kt) / 2                              # 8 pi G5 = 1, both sides alike: units 1/ell
    owed = sp.simplify((weight + push) * 2 / 6)                                    # over a flat sky's push
    ok &= zero(owed + sp.Rational(2, 3) * x / sp.sqrt(1 - x)) != (M == "rest_is_free")
    R = sp.symbols("R", positive=True)                                             # on the move: (R')^2 + f = R^2 (1 + w)^2
    v2 = R ** 2 - (R ** 2 - 1 / R ** 2)
    ok &= zero(v2 / R ** 2 - R ** -4)                                              # H^2 = C/a^4, push just the flat fit
    # closed skies may stand: f = 1 + r^2 - m/r^2, a plain push asks N'/N = r'/r: r^2 = 2 m; and that is a hilltop
    m = sp.symbols("m", positive=True)
    f = 1 + R ** 2 - m / R ** 2
    ok &= sp.solve(sp.numer(sp.together(sp.diff(f, R) / 2 - f / R)), R) == [sp.sqrt(2) * sp.sqrt(m)]
    s2 = (f / R ** 2).subs(R, sp.sqrt(2 * m))
    return ok and sp.simplify(sp.diff(R ** 2 * s2 - f, R, 2).subs(R, sp.sqrt(2 * m))) > 0      # (R')^2 lowest there: it runs off


def k4():
    """a plain ball in five dimensions, even weight, clocks 2 sqrt(1 - k R^2) - sqrt(1 - k r^2)"""
    r = sp.symbols("r", positive=True)
    k, edge = sp.Rational(1, 2), 1                                                  # k R^2 = 1/2 of at most 3/4
    B = 1 / sp.sqrt(1 - k * r ** 2)
    N = 2 * sp.sqrt(1 - k * edge ** 2) - (1 / B if M != "no_weight" else 1)
    t, q, w = kasner(r, B, N, [(r, 3, 1)])
    tr = t + q + 3 * w[0]
    rho, pq, pw = (-(t - tr / 2), q - tr / 2, w[0] - tr / 2)
    at = lambda e, v: float(e.subs(r, v))
    ok = zero(pq - pw) and all(at(rho, v) > 0 and at(pq, v) >= -1e-12 for v in (0.1, 0.5, 0.99, 1))
    return ok and at(N, 1e-9) > 0.4 and at(sp.diff(N, r), 0.5) > 0 and abs(at(sp.diff(N, r), 1e-9)) < 1e-6


def k5():
    """slices from plane to plane on which both planes' clocks run on: least size under the face; at last 0.84 of it"""
    r = sp.symbols("r", positive=True)
    room = r ** 6 * (1 / r ** 2 - r ** 2)                                           # inside, (r^3 pace)^2
    late = [float(v) for v in sp.solve(sp.diff(room, r), r) if v.is_real and v > 0]
    lim = max(late)
    if M == "stays_the_face":
        lim = 1.0
    ok = near(lim, 2 ** -0.25, 1e-9)
    # half the still time gone by on a slice of flow e: grows without end as the least size nears lim, nought at the face
    def gone(low):
        e2 = low ** 6 * (low ** -2 - low ** 2)
        g = lambda v: v * v - v ** -2
        u = lambda p: 1 / (g(p) * math.sqrt(max(1 + g(p) * p ** 6 / e2, 1e-300)))
        a = quad(lambda s: 2 * s * u(low + s * s), 0, math.sqrt(1 - low - 1e-4), limit=200)[0]
        b = quad(lambda s: s and u(1 + 1e-4 + s), 0, 60, limit=400)[0]
        return abs(a + b)
    t = [gone(v) for v in (0.99, 0.9, 0.85, 0.842)]
    return ok and t[0] < t[1] < t[2] < t[3]


def k6():
    """a small hole and a thin plane at height 1: second order = straight part + what the plane gains by giving way"""
    straight = -PI ** 2 / 16
    give = quad(lambda u: ((math.atan(u) - u / (1 + u * u)) / u) ** 2, 0, np.inf)[0]
    both = straight - 2 * PI / 16 * give
    want = -3 * PI ** 2 / 32 if M != "stiff_plane" else straight
    ok = near(give, PI / 4, 1e-8) and near(both, want, 1e-8)
    hold = lambda d: -32 * 3 * PI ** 2 / 32 / d ** 3                                # midway between two half planes, s c
    ok &= near(hold(4.2), -0.4, 0.01) and near(hold(2.0), -3.7, 0.01)
    return ok and near(1 / math.sqrt(-hold(4.2) * SR[0]), 4.4e4, 0.02) and near(1 / math.sqrt(-hold(2.0) * SR[1]), 3.7e5, 0.03)


# ---- a still plane that runs into the hole (radius 1), pole angle th at its face, P lines -----------------------------------
@lru_cache(maxsize=None)
def sheet(th0, P, far=400.0):
    """height far off, and what its far bend B/R says of the force: 4 pi s B"""
    g = lambda r, t: math.sqrt((r * math.sin(t)) ** 4 + P * P)
    gt = lambda r, t: 2 * r ** 4 * math.sin(t) ** 3 * math.cos(t) / g(r, t)

    def rhs(r, v):
        t, p = v
        f = 1 - r ** -2
        q = min(max(p / (g(r, t) * math.sqrt(f) * r), -1 + 1e-12), 1 - 1e-12)
        s = math.sqrt(1 - q * q)
        return [q / (s * math.sqrt(f) * r), gt(r, t) / s]

    e, t1 = 1e-6, gt(1, th0) / (2 * g(1, th0))
    stop = lambda r, v: v[0] - 0.02
    stop.terminal = True
    s = solve_ivp(rhs, (1 + e, far), [th0 + t1 * e, g(1, th0) * (1 - (1 + e) ** -2) * t1], rtol=1e-9, atol=1e-12,
                  events=stop, dense_output=True)
    if s.status:
        return None
    r = np.array([far / 2, far])
    t = s.sol(r)[0]
    y, R = r * np.cos(t), r * np.sin(t)
    B = (y[0] - y[1]) / (1 / R[0] - 1 / R[1])
    return float(y[1] - B / R[1]), float(B)


@lru_cache(maxsize=None)
def law(P):
    ys, bs = [], []
    for t in np.linspace(PI / 2, 0.25, 36):
        u = sheet(float(t), P)
        if u is None or (ys and u[0] <= ys[-1]):
            break
        ys.append(u[0])
        bs.append(u[1])
    return PchipInterpolator(np.r_[-np.array(ys[:0:-1]), ys], np.r_[-np.array(bs[:0:-1]), bs]), ys[-1]


def hold(P, D, push=1.0):
    return -8 * PI * push * float(law(P)[0].derivative()(D / 2))


def k7():
    """ONEHOLE-834, 1 (a): P 0.6: 2.5 1.8 0.7 0.2; P 0.7: 3.4 2.8 2.1 1.6 (READ).  Few lines: it tips, as when free"""
    book = {(0.6, 0.5): 2.5, (0.6, 0.8): 1.8, (0.6, 1.2): 0.7, (0.6, 1.6): 0.2,
            (0.7, 0.5): 3.4, (0.7, 0.8): 2.8, (0.7, 1.2): 2.1, (0.7, 1.6): 1.6}
    sign = 1 if M != "lines_tip" else -1
    ok = all(abs(sign * hold(*k) - v) < 0.12 for k, v in book.items())
    return ok and hold(0.4, 1.2) < -2 and hold(0.4, 1.6) < -2 and hold(0.5, 1.6) < 0


def k8():
    """near the middle the bare sheet is r cos(th) = y all the way in, exactly: no far bend, no force"""
    r = sp.symbols("r", positive=True)
    lean = 1 / r if M != "it_presses" else 1 / r ** 2
    f = 1 - r ** -2
    ok = zero(sp.diff(r ** 4 * f * sp.diff(lean, r), r) + 2 * r ** 2 * lean)
    y, b = sheet(PI / 2 - 0.05, 0.0)
    return ok and near(b / y ** 3, 4 / 15, 0.01) and near(8 * PI * 4 / 15, 6.7, 0.01)


def rest(P, D):
    """the lead: a layer of push -2s midway, so each plane has 2s.  Where does the hole come to rest?  None: nowhere"""
    B, top = law(P)
    B0, top0 = law(0.0)
    F = lambda d: -8 * PI * float(B(D / 2 - d) - B(D / 2 + d)) - 8 * PI * float(B0(d) if M != "a_spring" else d)
    if hold(P, D, 2.0) + (8 * PI if M == "a_spring" else 0) > 0:
        return 0.0
    ds = np.linspace(0.01, min(top0, top - D / 2), 150)
    v = [F(d) for d in ds]
    got = [ds[i] for i in range(len(v) - 1) if v[i] > 0 >= v[i + 1]]
    return round(float(got[0]), 2) if got else None


def k9():
    B0, top0 = law(0.0)
    most = 8 * PI * float(B0(top0))
    ok = 0.64 < top0 < 0.69 and 4.0 < most < 4.6                                    # on the hole at most 4.3, never 9.9
    return ok and rest(0.5, 1.2) not in (0.0, None) and rest(0.5, 1.2) > 0.3 and rest(0.3, 1.6) > 0.6 \
        and rest(0.7, 1.2) == 0.0


def k10():
    foot = [math.asinh(1 / (HL * e)) for e in ELL]
    nxt = [2 * math.acosh(1 / (HL * e)) for e in ELL]
    ok = near(foot[0], 82, 0.01) and near(foot[1], 73, 0.01) and near(nxt[0], 164, 0.01) and near(nxt[1], 145, 0.01)
    # own road: the depth law a'^2 = a^2 + off stepped as a'' = a, and the step across a plane against 2 (flat)
    d = 1.3
    push = 2 * math.sinh(d / 2) / math.cosh(d / 2) / 2
    ok &= near(push, math.tanh(d / 2) if M != "full_push" else 1, 1e-12)
    small = [q * c / e / 2 for c, e in zip(HOLE, ELL) for q in (1.2, 8.4)]
    ok &= all(near(a, b, 0.06) for a, b in zip(small, (7.6e-9, 5.4e-8, 1.2e-11, 8.3e-11)))
    ok &= near(PI * ELL[0] / CL, 7e-18, 0.01) and near(PI * ELL[1] / CL, 1.1e-13, 0.02)
    # a falling sky with our matter, all its life: a'^2 = 0.315/a - 0.685 a^2, in 1e9 years
    top = (0.315 / 0.685) ** (1 / 3)
    half = quad(lambda s: 2 * s / math.sqrt(0.315 / (top - s * s) - 0.685 * (top - s * s) ** 2), 1e-9, math.sqrt(top))[0]
    return ok and near(2 * half * 3.0857e22 / 67.4e3 / 3.1557e16, 37, 0.02)


def dome(D, ell):
    """by dark energy alone; by 769's holder that stands k = 1 need over nought in the strip"""
    return (HL * D) ** 2 / 8, (D / ell) ** 2 / 2


def k11():
    y, v0 = sp.symbols("y v0", positive=True)                                       # kappa = 1: stretch^4 = cos(w y)
    w = sp.sqrt(sp.Rational(8, 3) * v0)
    A = sp.log(sp.cos(w * y)) / 4
    slope2 = -3 * sp.diff(A, y, 2)                                                  # the field's slope squared
    ok = zero(sp.simplify((6 * sp.diff(A, y) ** 2 - (slope2 / 2 - v0)).rewrite(sp.tan)))
    need = 6                                                                        # over kappa ell^2
    height = float((-sp.diff(A, y, 2).subs(y, 0) / 8).subs(v0, need))               # x (D/ell)^2
    ok &= near(height, 0.5, 1e-12)
    a, b = dome(1.6 * HOLE[0], ELL[0])
    c, d = dome(1.6 * HOLE[1], ELL[1])
    ratio = (b / a, d / c) if M != "dark_energy_wins" else (a / b, c / d)
    return ok and near(ratio[0], 2.5e71, 0.1) and near(ratio[1], 1e63, 0.1)


def k12():
    ok = True
    for d in (0.35, 1.15, 2.3):
        two = 2 * math.exp(-d) / (1 + math.exp(-2 * d))
        ok &= near(two, 1 / math.cosh(d if M != "half_way" else d / 2), 1e-12)
        ours = 2 * math.exp(-3 * d) / (1 + math.exp(-6 * d))                         # by our metre: cubed
        ok &= near(ours, 1 / math.cosh(3 * d), 1e-12)
    return ok


def feel(slopes):
    """tops, level tops, passes by lowest ways, pits, slopes: each region felt from its own middle with random small steps.
    slopes: for each hidden way the slope of 1/factor in each room, left to right"""
    rng = np.random.default_rng(8572)
    out = {"n": 0, "top": 0, "level": 0, "pass": [0] * 5, "pit": 0, "slope": 0}
    lines = []
    for k in slopes:
        knots = np.arange(len(k) - 1, dtype=float)
        mids = list(knots) + [-0.5] + list(knots + 0.5)
        val = lambda v, k=k, m=knots: k[0] * (v - m[0]) + sum((k[i + 1] - k[i]) * max(0.0, v - m[i]) for i in range(len(m)))
        lines.append((mids, val))
    eps = 0.01
    probes = []
    for mids, val in lines:
        probes.append([[val(m + e) - val(m) for e in (-eps, eps)] for m in mids])
    steps = rng.uniform(-1, 1, (300, len(slopes)))
    for where in itertools.product(*[range(len(p)) for p in probes]):
        lr = np.array([probes[i][j] for i, j in enumerate(where)])
        out["n"] += 1
        if np.any((lr.min(axis=1) < -1e-12) & (lr.max(axis=1) > 1e-12)):             # up one side, down the other: a slope
            out["slope"] += 1
            continue
        rise = np.where(steps < 0, -steps * lr[:, 0], steps * lr[:, 1]).sum(axis=1)
        low = int(np.sum(lr.max(axis=1) < -1e-12))                                  # 1/factor falls both ways: a lowest way
        if np.any(np.abs(lr).max(axis=1) < 1e-12) and not low:                      # one way runs level: the strip
            out["level"] += 1
        elif np.all(rise > 1e-12):
            out["top"] += 1
        elif np.all(rise < -1e-12):
            out["pit"] += 1
        else:
            out["pass"][low] += 1
    return out


def k13():
    wall = [-1.0, 1.0]
    got = [feel([w] + [wall] * 3) for w in ([-1, 1], [-1, 0, 1], [-1, 0.4, 1], [-1, 1, -1, 1])]
    ok = [(g["n"], g["top"], g["level"], sum(g["pass"]), g["pit"], g["slope"]) for g in got] == \
        [(81, 1, 0, 0, 0, 80), (135, 2, 1, 0, 0, 132), (135, 1, 0, 0, 0, 134), (189, 2, 0, 1, 0, 186)]
    g = feel([[-1, 1, -1, 1, -1, 1]] + [wall] * 3)                                   # three tops in a row: two passes, no pit
    ok &= (g["top"], g["pass"][1], g["pit"]) == ((3, 2, 0) if M != "a_pit_too" else (3, 2, 1))
    two = feel([[-1, 1, -1, 1]] * 4)                                                 # a block 2 x 2 x 2 x 2: tops 16, one pit
    return ok and two["top"] == 16 and two["pass"][1:4] == [32, 24, 8] and two["pit"] == 1


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]
MUTANTS = {"one_way_only": k1, "clocks_stop": k2, "rest_is_free": k3, "no_weight": k4, "stays_the_face": k5,
           "stiff_plane": k6, "lines_tip": k7, "it_presses": k8, "a_spring": k9, "full_push": k10,
           "dark_energy_wins": k11, "half_way": k12, "a_pit_too": k13}


def report():
    print("holds, s c, planes of half a push, by lines P and distance D:")
    for P in (0.3, 0.4, 0.5, 0.6, 0.7):
        print("  P %.1f " % P, ["%.2f" % hold(P, D) for D in (0.5, 0.8, 1.2, 1.6)])
    print("the lead, planes of a whole push, layer of -2s midway: the hole rests off the middle by (c; None: nowhere)")
    for P in (0.3, 0.4, 0.5, 0.6, 0.7):
        print("  P %.1f " % P, [rest(P, D) for D in (0.5, 0.8, 1.2, 1.6)])
    B0, top0 = law(0.0)
    print("the layer alone, force in s c^2 at shifts:", {d: round(8 * PI * float(B0(d)), 2) for d in (0.05, 0.1, 0.2, 0.4, 0.6)},
          "and it holds on to the hole up to %.2f c, with %.1f" % (top0, 8 * PI * float(B0(top0))))
    for c, e in zip(HOLE, ELL):
        for q in (1.2, 1.6, 8.4):
            print("  dome at %.1f c: dark energy %.1e, 769's holder (k = 1) %.1e" % ((q,) + dome(q * c, e)))
    heat = 0.17 * 0.2271 * 5.44e-5
    for e in ELL:
        x = heat * (67.4e3 / 3.0857e22 / CL * e) ** 2
        print("  heat of 0.17 kinds: %.1e of our dark energy; face %.3g m down; a plane at rest beside it owes %.0e of its push"
              % (heat / 0.685, e * (0.25 * math.log(1 / x) + math.log(2) / 2), 2 * x / 3))
    nats = 2.5e28 * math.log(2)
    print("  e^-X for a neck from nothing: energy x size %.1e, its room for bits %.1e" % (nats * 3 / (4 * PI), nats))
    print("  valleys of the whole by our metre: ", ["%.3f" % (1 / math.cosh(3 * d)) for d in (0.35, 1.15, 2.3)])


def main():
    global M
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        res = [(f.__name__, bool(f())) for f in CHECKS]
        for n, r in res:
            print("%-4s %s" % (n, "ok" if r else "FAIL"))
        sys.exit(not all(r for _, r in res))
    if arg == "--mutants":
        left = 0
        for name, f in MUTANTS.items():
            M = name
            try:
                caught = not f()
            except Exception as err:
                caught = False
                print(name, "error", err)
            M = ""
            left += not caught
            print("%-17s %-4s %s" % (name, f.__name__, "caught" if caught else "NOT CAUGHT"))
        sys.exit(left > 0)
    report()


if __name__ == "__main__":
    main()
