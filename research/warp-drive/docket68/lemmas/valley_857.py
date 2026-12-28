#!/usr/bin/env python3
"""valley_857.py -- what sits in the valleys between two summits of the bulk? (item 857, 1)

Own code.  c = 1 and lengths in our reach l, or in the README's hole radius ("c" on the page), as named.
a: the depth factor (1 at our place).  N: how fast clocks run.  Off: the sky's offset (H^2; under nought: falls in).
s: half our plane's push, 3c^4/(8 pi G5 l).  Miss: a plane's push less the push that fits.

exact    : v1 null energy across the depth for growing, flat and falling skies.  v2 between two like planes: a dome, a
           level or a valley, by the sign of the offset; a field's slope only makes domes.  v3 the price of a valley.
           v4 a narrowest place with clocks running owes, one with a hole's face at the bottom doesn't.  v5 what makes a
           top of the clocks and what a low place.  v6 one over the depth factor never bends down (eight ways).
           v7 tops, passes, pits and slopes of four maps.  v8 their sum.  v9 a plane's energy goes as miss x a^4.
           v10 a loose thing in an unbent strip: no pull at first order, a hilltop midway at second, 3 pi^2/32.
           v11 what a full slope pulls with; how far a hole draws loose things.  v13 the whole: valleys for nothing.
           v15 what has no rest mass feels no slope; gravity's own wave is held in the plane's pit.  v17 one constant:
           the sign of the offset says what lies past a universe: an end, an endless slope, or a valley and a next hill.
computed : v12 a warm face: gravity's wave piles up there.  v14 the amounts.  v16 the foot, times, the dome's height.
assumed  : thin planes; one arrangement at rest, but for v13; README of 2.5e28 bits (READ, BULK-805).
READ     : ell 0.667 nm, 10.607 um; planes 1.2 to 8.4 radii apart (BULKMAP-815); jumps 1e49, 3e57 (EDGES-845).

python3 valley_857.py [--selftest | --mutants]        no argument: the numbers of VALLEY-857.md
"""
import itertools
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_bvp

G, C, HB = 6.6743e-11, 2.99792458e8, 1.054571817e-34
LP2 = HB * G / C ** 3
LH = C / (67.4e3 / 3.0857e22 * math.sqrt(0.685))
ELL = (0.667e-9, 10.607e-6)
BITS = 2.5e28
M = ""


def mut(name):
    return M == name


def near(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def readme(ell):
    """the README's hole at one ell: radius, energy, half push, clock"""
    r = (2 * BITS * math.log(2) * LP2 * ell / math.pi ** 2) ** (1 / 3)
    return r, 3 * math.pi * C ** 4 * r * r / (8 * G * ell), 3 * C ** 4 / (8 * math.pi * G * ell ** 2), r / C


# ---- shapes: Einstein's tensor by hand of sympy ---------------------------------------------------------------------
def ricci(g, x):
    n, gi = len(x), g.inv()
    gam = [[[sum(gi[i, m] * (sp.diff(g[m, j], x[k]) + sp.diff(g[m, k], x[j]) - sp.diff(g[j, k], x[m]))
                 for m in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    return sp.Matrix(n, n, lambda j, k: sum(
        sp.diff(gam[i][j][k], x[i]) - sp.diff(gam[i][j][i], x[k])
        + sum(gam[i][i][m] * gam[m][j][k] - gam[i][k][m] * gam[m][j][i] for m in range(n)) for i in range(n)))


def v1():
    """weight + push across the depth = -3 (A'' + offset/a^2) c^4/(8 pi G5): growing, flat, falling skies"""
    t, x, y, z, w, H = sp.symbols("t x y z w H", positive=True)
    a = sp.Function("a")(w)
    up = sp.exp(2 * H * t)
    ok = True
    for sky, off in ((sp.diag(-1, up, up, up), H ** 2),
                     (sp.diag(-sp.exp(2 * H * x), 1, sp.exp(2 * H * x), sp.exp(2 * H * x)), -H ** 2),
                     (sp.diag(-1, 1, 1, 1), 0)):
        g = sp.diag(a ** 2 * sky, 1)
        R = ricci(g, (t, x, y, z, w))
        got = R[4, 4] + R[0, 0] / (-g[0, 0])                                # along a ray down the depth
        want = -3 * (sp.diff(sp.log(a), w, 2) + (off if not mut("no_offset") else 0) / a ** 2)
        ok &= sp.simplify(got - want) == 0
    return ok


def strip(off, d, n=4001):
    """an evenly filled strip, run outward from its middle: a at the planes over a at the middle"""
    # even filling: a'^2 = K a^2 + off, a'(0) = 0, so K = -off and a'' = -off a with a(0) = 1
    y = np.linspace(0, d / 2, n)
    a, da = 1.0, 0.0
    h = y[1]
    for _ in range(n - 1):
        f = lambda u: -off * u
        k1, l1 = da, f(a)
        k2_, l2 = da + h / 2 * l1, f(a + h / 2 * k1)
        k3, l3 = da + h / 2 * l2, f(a + h / 2 * k2_)
        k4, l4 = da + h * l3, f(a + h * k3)
        a, da = a + h / 6 * (k1 + 2 * k2_ + 2 * k3 + k4), da + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
    return a


def v2():
    """between two like planes: skies that grow, a dome; flat, level; that fall in, a valley.  Fields make domes only"""
    d = 0.4
    up, flat, down = strip(1.0, d), strip(0.0, d), strip(-1.0, d)
    ok = near(up, math.cos(d / 2), 1e-9) and flat == 1.0 and near(down, math.cosh(d / 2), 1e-9)
    ok &= (up < 1 < down) != mut("signs_turned")                          # middle highest; middle lowest
    ok &= near(1 - up, d * d / 8, 1e-2)
    # any mirror-like strip with nothing below nought: A'' <= -off e^(-2A), so for off > 0 the middle is the top
    phi = np.tanh(np.linspace(-3, 3, 2001))                               # v -> -v: nought midway; A'' = -phi'^2/3
    dA = -np.cumsum(np.gradient(phi) ** 2)
    A = np.cumsum(dA - dA[1000])
    ok &= abs(phi[1000]) < 1e-12 and int(np.argmax(A)) in (999, 1000, 1001)
    return ok


def price(k1, k2, ell):
    """null energy a valley asks, for each m^3 of our three ways: slopes k1 down and k2 up (in 1/ell); J/m^3"""
    return -3 * (k1 + k2) / ell * C ** 4 / (8 * math.pi * G * ell)


def v3():
    ok = True
    for ell in ELL:
        r, E, s, clock = readme(ell)
        full = price(1, 1, ell) * (1 if not mut("half_price") else 0.5)
        ok &= near(full, -2 * s)                                          # just minus our plane's push
        ok &= near(price(0.01, 0.01, ell), -0.02 * s)
        ok &= near(-full * 4 * math.pi / 3 * r ** 3 / E, 8 * math.pi / 3 * s * r ** 3 / E)
    return ok and near(price(1, 1, ELL[0]), -6.5e61, 0.02) and near(price(1, 1, ELL[1]), -2.6e53, 0.02)


def v4():
    """still and round (or layered), five dimensions: weight + push along the way = -3 (r''/r - r'N'/(rN))"""
    t, l, x1, x2, x3, m = sp.symbols("t l x1 x2 x3 m", positive=True)
    r, N = sp.Function("r")(l), sp.Function("N")(l)
    ok = True
    for ball in (sp.diag(1, sp.sin(x1) ** 2, sp.sin(x1) ** 2 * sp.sin(x2) ** 2), sp.eye(3)):
        g = sp.diag(-N ** 2, 1, r ** 2 * ball)
        R = ricci(g, (t, l, x1, x2, x3))
        got = R[0, 0] / N ** 2 + R[1, 1]
        want = -3 * (sp.diff(r, l, 2) / r - sp.diff(r, l) * sp.diff(N, l) / (r * N))
        ok &= sp.simplify(got - want) == 0
    # a hole, f = 1 - m/r^2 + r^2 (round) or r^2 - m/r^2 (layered): r'' = f'/2, N = sqrt f: the bracket is nought
    R_ = sp.symbols("R", positive=True)
    for f in (1 - m / R_ ** 2 + R_ ** 2, R_ ** 2 - m / R_ ** 2):
        root = sp.sqrt(f)
        r2 = sp.diff(f, R_) / 2
        n1 = sp.diff(root, R_) * root
        inside = sp.simplify(r2 / R_ - root * n1 / (R_ * root))
        ok &= inside == 0
        face = [q for q in sp.solve(sp.numer(sp.together(f.subs(m, 1))), R_) if q.is_real and q > 0][0]
        ok &= float(r2.subs(m, 1).subs(R_, face)) > 0                     # and at its face the way is narrowest
    neck = lambda pace: sp.limit(want.subs(N, pace).subs(r, sp.cosh(l)).doit(), l, 0)      # a narrowest place at l = 0
    owes = neck(sp.Integer(1) if not mut("bare_is_free") else sp.sinh(l))                  # clocks that run
    return ok and owes == -3 and neck(sp.sinh(l)) == 0                                     # clocks that stop there


def v5():
    """D^2 N = (8 pi G5/3)(2 weight + pushes) N: weight, heat and the bulk's constant make lows, a push makes a top"""
    src = lambda rho, ps: 2 * rho + sum(ps)
    const = src(-1, [1] * 4)
    heat = src(1, [0.25] * 4)
    weight = src(1, [0] * 4)
    sheet = src(1, [-1] * 3 + [0]) if not mut("push_is_weight") else src(1, [0] * 4)
    grow = src(1, [-1] * 4)                                               # an evenly filled offset above nought
    ok = const > 0 and heat > 0 and weight > 0 and sheet == -1 and grow < 0
    # tried on a shape: N = a = e^(-|y|): D^2 N = N'' + 3 N' a'/a = 4 N off the plane, and a step of -2 on it
    y = sp.symbols("y", positive=True)
    N = sp.exp(-y)
    return ok and sp.simplify((sp.diff(N, y, 2) + 3 * sp.diff(N, y) * sp.diff(N, y) / N) / N) == 4


def v6():
    """a = 1/U in every way at once: null energy along a hidden way = (D-2) U''/U.  Under nought where U bends down"""
    t, x, z1, z2 = sp.symbols("t x z1 z2", real=True)
    U = 1 + sp.Rational(1, 3) * z1 ** 2 + sp.Rational(1, 5) * z2 ** 2 + sp.Rational(1, 7) * z1 * z2 + z1 / 4
    X = (t, x, sp.symbols("x2"), z1, z2, sp.symbols("z3"))
    g = sp.diag(-1, 1, 1, 1, 1, 1) / U ** 2
    R = ricci(g, X)
    at = {z1: sp.Rational(1, 2), z2: sp.Rational(1, 3)}
    got = (R[0, 0] + R[3, 3]).subs(at)
    dims = 6 if not mut("wrong_count") else 5
    ok = sp.nsimplify(got - ((dims - 2) * sp.diff(U, z1, 2) / U).subs(at)) == 0
    # so U is convex: no pass and no pit of a = 1/U; tried on straight sheets that all push outward
    rng = np.random.default_rng(857)
    for _ in range(200):
        k = rng.uniform(0.1, 3, 4)
        p, q = rng.normal(size=(2, 4))
        u = lambda v: 1 + float(np.sum(k * np.abs(v)))
        ok &= u((p + q) / 2) <= (u(p) + u(q)) / 2 + 1e-12
    return ok


# ---- maps -------------------------------------------------------------------------------------------------------------
def way(slopes):
    """one hidden way: the slopes of U from left to right (sheets between them); a mark for every region on it"""
    out = []
    for i, k in enumerate(slopes):
        out.append("slope" if k else "level")
        if i + 1 < len(slopes):
            left, right = k, slopes[i + 1]
            top = left <= 0 <= right and left != right                    # U lowest, so the depth factor highest
            low = left >= 0 >= right and left != right
            out.append("top" if top else "low" if low else "slope")
    return out


def survey(ways, ends=True):
    """tops, level tops, passes by how many ways are lowest, pits, slopes"""
    n = {"regions": 0, "top": 0, "level": 0, "pass": [0, 0, 0, 0, 0], "pit": 0, "slope": 0}
    for reg in itertools.product(*ways):
        n["regions"] += 1
        lows = reg.count("low")
        if "slope" in reg:
            n["slope"] += 1
        elif lows == len(reg):
            n["pit"] += 1
        elif lows:
            n["pass"][lows] += 1
        elif "level" in reg:
            n["level"] += 1
        else:
            n["top"] += 1
    return n


WALL = [-1, 1]
MAPS = {"one plane, three walls (81)": [WALL] * 4,
        "two like planes, unbent strip (135)": [[-1, 0, 1]] + [WALL] * 3,
        "a stronger plane beside ours (135)": [[-1, 0.4, 1]] + [WALL] * 3,
        "two like planes, a push below nought between (189)": [[-1, 1, -1, 1]] + [WALL] * 3}


def endless():
    """one step of a row without end in every way: outward sheet, slope, inward sheet, slope"""
    return survey([["top", "slope", "low", "slope"]] * 4)


def v7():
    r = {k: survey([way(w) for w in v]) for k, v in MAPS.items()}
    a, b, c, d = r.values()
    ok = (a["regions"], a["top"], a["slope"], a["pit"], sum(a["pass"])) == (81, 1, 80, 0, 0)
    ok &= (b["regions"], b["top"], b["level"], b["pit"], sum(b["pass"])) == (135, 2, 1, 0, 0)
    ok &= (c["regions"], c["top"], c["pit"], sum(c["pass"])) == (135, 1, 0, 0)
    ok &= (d["regions"], d["top"], d["pass"][1], sum(d["pass"]), d["pit"]) == (189, 2, 1, 1, 0)
    e = endless()
    want = (256, 1, [0, 4, 6, 4, 0], 1, 240) if not mut("pits_only") else (256, 1, [0, 0, 0, 0, 0], 15, 240)
    return ok and (e["regions"], e["top"], e["pass"], e["pit"], e["slope"]) == want


def v8():
    """tops - passes(1) + passes(2) - passes(3) + pits: 1 inside a foot all round, 0 in an endless row (Morse)"""
    alt = lambda q: q["top"] - q["pass"][1] + q["pass"][2] - q["pass"][3] + q["pit"]
    one, two, hi, val = (survey([way(w) for w in v]) for v in MAPS.values())
    ok = alt(one) == 1 and alt(hi) == 1 and alt(val) == 1 and alt(endless()) == 0
    # n tops in one arrangement ask for n - 1 passes at least, and for no pit
    for n in (2, 3, 5):
        q = survey([way([-1, 1] * n)] + [way(WALL)] * 3)
        ok &= q["top"] == n and q["pass"][1] == (n - 1 if not mut("no_pass") else 0) and q["pit"] == 0
    return ok


def v9():
    """a plane that slides in a bulk at rest: the energy that we see it by, from the step across it, goes as miss a^4"""
    k1, k2, ok = 0.4, 1.0, True
    fit = k2 - k1                                                          # push x 8 pi G5/3
    vals = []
    for miss in (1e-7, -1e-7):
        for x in (1.0, 0.7, 0.3):
            f = lambda q: math.sqrt(k2 ** 2) - math.sqrt(k1 ** 2 - q / x ** 4) - (fit + miss)
            lo, hi = -0.1 * x ** 4, 0.1 * x ** 4                          # q: the bulk's heat term on our side
            for _ in range(200):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
            vals.append(mid / (2 * k1 * miss * x ** (4 if not mut("goes_as_two") else 2)))
    ok &= all(near(v, 1, 1e-4) for v in vals)
    a = np.linspace(0.05, 1, 50)                                           # chance, clocks, loose things: one order
    return ok and all(np.all(np.diff(q) > 0) for q in (a, a ** 2, a ** 3))


def plane_energy(y, mu, X=300.0):
    """a thin plane of unit push, free to give, at height y over a small hole (r_h^2 = mu): energy/4 pi less the flat
    empty plane's and less the first order"""
    F = lambda q: (1 - mu / 4 / q) * (1 + mu / 4 / q) ** 2                 # q = distance^2; clocks x lengths^3
    dF = lambda q: (mu / 4 / q ** 2) * (1 + mu / 4 / q) ** 2 - 2 * (1 - mu / 4 / q) * (1 + mu / 4 / q) * mu / 4 / q ** 2

    def rhs(u, v):                                                         # x = e^u; v = w, p = x^2 F w'/sqrt
        x = np.exp(u)
        q = x * x + (y + v[0]) ** 2
        g = v[1] / (x * x * F(q))
        g = np.clip(g, -0.9, 0.9)
        dw = g / np.sqrt(1 - g * g)
        return np.array([x * dw, x * x * x * dF(q) * 2 * (y + v[0]) * np.sqrt(1 + dw * dw)])

    bc = lambda a, b: np.array([a[1], b[0] + b[1] / X])                    # smooth at the middle; dies as 1/x
    u = np.linspace(math.log(1e-3 * y), math.log(X), 1500)
    sol = solve_bvp(rhs, bc, u, np.zeros((2, u.size)), tol=1e-9, max_nodes=60000)

    s, h = np.linspace(u[0], u[-1], 40001, retstep=True)
    x = np.exp(s)
    w, p = sol.sol(s)
    q = x * x + (y + w) ** 2
    g = p / (x * x * F(q))
    d = x ** 3 * (F(q) / np.sqrt(1 - g * g) - 1 - mu / 4 / (x * x + y * y))
    return h / 3 * float(d[0] + d[-1] + 4 * d[1:-1:2].sum() + 2 * d[2:-1:2].sum())


def v10():
    """each sheet pulls a small hole with -(3 pi^2/32) push mu^2/y; the first-order pushes of two like sheets cancel"""
    want = -3 * math.pi ** 2 / 32 / (4 * math.pi)
    got = [plane_energy(1.0, mu) / mu ** 2 for mu in (0.1, 0.05)]
    ok = near(2 * got[1] - got[0], want if not mut("hollow") else -want, 0.002)
    f1 = lambda y: math.pi ** 2 / 2 * math.copysign(1, y)                  # first order: away from each sheet, alike
    ok &= all(near(f1(y) + f1(y - 2.0) + 1, 1) for y in (0.3, 1.0, 1.7))
    E2 = lambda y, d: want * (1 / y + 1 / (d - y))
    h = 1e-3
    return ok and (E2(1 + h, 2) + E2(1 - h, 2) - 2 * E2(1, 2)) < 0


def midway(d, ell):
    """unheld, midway between two like sheets d radii apart: the hold in s c, and how many clocks an e-fold takes"""
    r, E, s, clock = readme(ell)
    k = 32 * 3 * math.pi ** 2 / 32 / d ** 3
    return -k, 1 / math.sqrt(k * s * r ** 3 / E)


def v11():
    ok = True
    for ell in ELL:
        r, E, s, clock = readme(ell)
        ok &= near(E / ell / (s * r * r), math.pi ** 2)                    # a full slope pulls with pi^2 s c^2
        out = (r * r * ell) ** (1 / 3)                                     # where the hole's pull and the slope balance
        pull = r * r / out ** 3 - (1 if not mut("half_slope") else 0.5) / ell
        ok &= abs(pull) < 1e-9 / ell
    return ok


def v12():
    """gravity's wave counts a^3/N on the way: at a warm face endless, as the logarithm; at a cold end it dies"""
    f = lambda r: r * r - (0 if mut("cold_face") else r ** -2)
    warm = [quad(lambda s: (1 + math.exp(s)) ** 3 / f(1 + math.exp(s)) * math.exp(s), math.log(e), 0)[0]
            for e in (1e-3, 1e-5, 1e-7)]
    cold = [quad(lambda r: r ** 3 / r ** 2, e, 1)[0] for e in (1e-3, 1e-5)]
    return near(warm[2] - warm[1], warm[1] - warm[0], 1e-2) and warm[1] - warm[0] > 1 and near(*cold, 1e-5)


def v13():
    """many arrangements at once, each with its one top elsewhere, counted alike: valleys of 1/cosh d that owe nothing"""
    a2 = lambda y: math.exp(-2 * abs(y))
    ok = True
    for d in (0.35, 1.15, 2.3):
        two = 2 * a2(d / 2) / (a2(0) + a2(d))
        row = sum(a2((n + 0.5) * d) for n in range(-400, 400)) / sum(a2(n * d) for n in range(-400, 401))
        want = 1 / math.cosh(d) if not mut("deeper") else 1 / math.cosh(d) ** 2
        ok &= near(two, want, 1e-9) and near(row, want, 1e-6)
    even = [sum(a2(y - n * 1e-3) for n in range(-20000, 20001)) for y in (0.0, 0.0005, 0.37)]
    return ok and near(even[0], even[1], 1e-5) and near(even[0], even[2], 1e-5)


def v14():
    ok = True
    for ell, r0, sr in zip(ELL, (8.5e-18, 2.1e-16), (1.3e-9, 2.0e-12)):
        r, E, s, clock = readme(ell)
        ok &= near(r, r0, 0.02) and near(s * r ** 3 / E, sr, 0.03)        # the record's own pairs
        nats = 4 * math.pi / 3 * E * r / (HB * C)
        ok &= near(nats, BITS * (math.log(2) if not mut("bits_are_nats") else 1), 1e-6)
    return ok


def v15():
    """straight in the flat marks: what has no rest mass keeps its depth; at rest a thing is pushed down.  Gravity's wave
    sees a pit at the plane and a hill on either side"""
    z, k = sp.symbols("z k", positive=True)
    a = 1 / (1 + k * z)
    hill = sp.simplify(sp.diff(a ** sp.Rational(3, 2), z, 2) / a ** sp.Rational(3, 2))
    step = 2 * sp.diff(a ** sp.Rational(3, 2), z).subs(z, 0)              # the kink at the plane
    ok = sp.simplify(hill - 15 * k ** 2 / (4 * (1 + k * z) ** 2)) == 0
    ok &= (sp.simplify(step + 3 * k) == 0) != mut("a_hill_there")
    t, m, v = sp.symbols("t m v", positive=True)                          # a thing that runs along us at speed v
    q, dq = sp.symbols("q dq")
    L = -m / (1 + k * q) * sp.sqrt(1 - v ** 2 - dq ** 2)
    speedup = sp.simplify((sp.diff(L, q) / sp.diff(L, dq, 2)).subs(dq, 0))   # d(dq)/dt where it starts level
    ok &= sp.simplify(speedup - k * (1 - v ** 2) / (1 + k * q)) == 0    # away from the plane; at light's speed nought
    return ok


def v16():
    foot = [math.asinh(LH / e) for e in ELL]
    ok = near(foot[0], 82, 0.01) and near(foot[1], 73, 0.01)
    ok &= near(foot[0] * ELL[0], 55e-9, 0.02) and near(foot[1] * ELL[1], 0.77e-3, 0.02)
    dome = [(d * readme(e)[0] / LH) ** 2 / (8 if not mut("flat_dome") else 8e9) for e in ELL for d in (1.2, 8.4)]
    return ok and near(dome[0], 4.7e-88, 0.02) and near(dome[3], 1.46e-83, 0.02)


def v17():
    """one constant (reach 1), nothing else: a'^2 = a^2 + off.  Growing skies: an end.  Flat: an endless slope.  Falling:
    a floor and the next hill; two like planes at rest only so, each with tanh(d/2) of the push that fits a flat sky"""
    def run(off, far=60.0, n=60000):
        a, da, h, low = 1.0, -math.sqrt(1 + off), far / n, 1.0
        for i in range(n):                                                # a'' = a
            a, da = a * math.cosh(h) + da * math.sinh(h), a * math.sinh(h) + da * math.cosh(h)
            low = min(low, a)
            if a <= 0:
                return "end", (i + 1) * h, 0.0
            if da >= 0:
                return "floor", (i + 1) * h, low
        return "slope", far, low
    e = 1e-6
    end, flat, floor = run(e), run(0.0, 12.0, 12000), run(-e)
    ok = end[0] == "end" and near(end[1], math.asinh(1 / math.sqrt(e)), 1e-3)
    ok &= flat[0] == "slope" and near(flat[2], math.exp(-12), 1e-3)
    ok &= floor[0] == ("floor" if not mut("no_next_hill") else "end")
    ok &= near(floor[1], math.acosh(1 / math.sqrt(e)), 1e-3) and near(floor[2], math.sqrt(e), 1e-3)
    d = 2 * floor[1]
    return ok and near(math.sqrt(1 - e), math.tanh(d / 2), 1e-6)          # the step across each plane, over the fit's


CHECKS = [v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17]
MUTANTS = {"no_offset": v1, "signs_turned": v2, "half_price": v3, "bare_is_free": v4, "push_is_weight": v5,
           "wrong_count": v6, "pits_only": v7, "no_pass": v8, "goes_as_two": v9, "hollow": v10, "half_slope": v11,
           "cold_face": v12, "deeper": v13, "bits_are_nats": v14, "a_hill_there": v15, "flat_dome": v16,
           "no_next_hill": v17}


def report():
    for name, w in MAPS.items():
        print("%-52s" % name, survey([way(q) for q in w]))
    print("%-52s" % "a row without end, for each universe", endless())
    for ell in ELL:
        r, E, s, clock = readme(ell)
        print("\nell %.4g m: hole %.3g m, E %.3g J, half push %.3g J/m^3, clock %.2g s" % (ell, r, E, s, clock))
        print("  a valley as steep as our two sides: %.2g J/m^3; under one README's width %.2g E"
              % (price(1, 1, ell), -price(1, 1, ell) * 4 * math.pi / 3 * r ** 3 / E))
        for deep in (0.01, 0.5):
            print("  a valley %.2g deep over 8.4 radii asks slopes of %.2g/ell" % (deep, deep * 2 / 8.4 / r * ell))
        print("  the dome between like planes in our growing sky: %.1g to %.1g"
              % tuple((d * r / LH) ** 2 / 8 for d in (1.2, 8.4)))
        for d in (2.0, 4.2, 8.4):
            k, n = midway(d, ell)
            print("  unheld midway, planes %.1f radii apart: hold %.2g s c, e-fold in %.2g clocks = %.2g s"
                  % (d, k, n, n * clock))
        out = (r * r * ell) ** (1 / 3)
        print("  outside, loose things fall to the hole within %.2g m = %.3g radii; full slope pulls %.3g s c^2"
              % (out, out / r, E / ell / s / r ** 2))
        print("  a thing let go falls for %.2g s of its own; foot %.3g ell = %.2g m" % (
            math.pi / 2 * ell / C, math.asinh(LH / ell), math.asinh(LH / ell) * ell))
        print("  a fallen thing's stretch after 13.8e9 years: %.1f ell down" % math.log(4.35e17 * C / ell))
        d = 2 * math.acosh(LH / ell)
        print("  falling skies, offset as large as ours: next universe %.4g ell = %.2g m off, floor's gravity %.1g; "
              "one swing %.2g s of its own" % (d, d * ell, (ell / LH) ** 2, 2 * math.pi * ell / C))
        print("  the same with planes 1.2 to 8.4 radii apart: each pushes %.1g to %.1g of ours"
              % tuple(math.tanh(q * r / ell / 2) for q in (1.2, 8.4)))
        print("  the hole's own bits, nats: %.2g" % (4 * math.pi / 3 * E * r / (HB * C)))
    print("\nthe whole: valley over tops at 0.35, 1.15, 2.3 ell: %.2f %.2f %.2f"
          % tuple(1 / math.cosh(d) for d in (0.35, 1.15, 2.3)))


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
            print("%-16s %-4s %s" % (name, f.__name__, "caught" if caught else "NOT CAUGHT"))
        sys.exit(left > 0)
    report()


if __name__ == "__main__":
    main()
