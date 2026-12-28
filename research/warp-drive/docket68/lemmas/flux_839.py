#!/usr/bin/env python3
"""flux_839.py -- item 839 with 840, helper B: does magnetism steer gravity's leak, and how long do such universes last?

One gravity for the bulk (G8, or G5 where the walls stay) and one constant for it are kept.  A universe's G is the bulk's
gravity over the room its wave fills.  Units in the sums: our reach ell = 1 or our closed room R = 1, as named.

exact    : X1 the shape of 638: bend 1/ell^2 + 3/a^2, room (2/15) a^3 ell.  X2 the depth's own law, 6 A'^2 = 6/ell^2 +
           k5 (push across the depth), and the still shape with a field that slopes across it.  X4 G against that slope,
           either sign.  X5 a filling.  X6 a closed round room with n lines, by two roads.  X7 the walls' push with one
           constant for the bulk: a strongest G at a = ell.  X8 659 with 729: G and light's strength both go as the
           number of steps.  X9 a plane full of tangled field: how long it pulls harder.  X11 a push that doesn't match.
           X17 print's closed spheres (LIT-839, 3) by the same road.
computed : X3 the rule of sign on made-up fields.  X10 the next step up.  X12 the bubble of 729's walls, its chance.
estimate : X13 lives by a jump; X14 our own safety; X15 flickers; X16 match and growth of our own sky.
READ     : LAW-729 (law, L6, ceiling 9), SIGMA-638 (a = 1.5 to 6 l5), HBAR-803 (d), CHECK-MAP-815.
recalled : Parke's closed form for a bubble in four dimensions (the check in X12); breathing wave of a round room, 8.
assumed  : thin walls; one arrangement at rest; the sky's numbers H0 = 67.4 km/s/Mpc, dark share 0.685, age 13.8e9 yr.

python3 flux_839.py [--selftest | --mutants]      no argument: the tables of FLUX-839.md
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

LP, C, HBAR, G = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 6.6743e-11
MU0, YEAR = 1.25663706e-6, 3.15576e7
ELLS = (0.667e-9, 10.607e-6)
AGE, H0, DARK = 13.8e9 * YEAR, 67.4e3 / 3.0857e22, 0.685
O4 = 8 * math.pi ** 2 / 3                               # the unit sphere's face in five dimensions
MUT = ""


def mut(name):
    return MUT == name


# ---- the depth and one wall: a field that slopes across it ------------------------------------------------------------
def room(s, d=4, w=2):
    """What is left of gravity's room when the slope's push at the plane is s^2 times the bulk's own pull (d = 4 and
    w = 2: the depth; d = 7, w = 5: one wall of the eight)."""
    if s == 0:
        return 1.0
    y0 = math.asinh(1 / abs(s)) / d
    e = w / d if not mut("wave_weight") else 1.0
    val = quad(lambda y: (math.sinh(d * (y0 - y)) / math.sinh(d * y0)) ** e if y < y0 else 0.0, 0, y0, limit=200)[0]
    return w * val


def g_slope(s, d=4, w=2):
    return 1 / room(s, d, w)


def g_filling(x):
    """x: how much deeper the filling makes the bulk, in units of its own depth; -1 empties it."""
    return math.sqrt(1 + x) if not mut("filling_sign") else math.sqrt(1 - x)


# ---- a closed round room with n lines (three hidden directions, five others) ------------------------------------------
KC = -2.0 / 21                                          # leaves the depth all but flat at n = N, R = 1


def ricci_road(R, K, p=3, D=8, q=3):
    """From Einstein's law in D: energy of the lines (k|F|^2) and the depth's bend 1/ell^2; K > 0 is inward."""
    legs = 1 - 0.5 - (p - D / 2) / (D - 2)              # share of k|F|^2 along a line's legs
    rest = -0.5 - (p - D / 2) / (D - 2)                 # and off them
    if mut("wrong_share"):
        rest = -0.5
    phi = ((q - 1) / R ** 2 + (D - 1) * K) / legs
    return phi, ((D - 1) * K - rest * phi) / 4


def pot(x, K, cn2):
    """The second road: the room's size as a field in five dimensions, R = e^x (R = 1 the unit)."""
    return -6 * math.exp(-4 * x) - 42 * K * math.exp(-2 * x) + cn2 * math.exp(-8 * x)


def closed(nu):
    """R, 1/ell^2 and the breathing wave's mass^2 at nu = n/N lines, ours at nu = 1 with ell endless beside R."""
    f = lambda R: 3 * R ** 4 - R ** 6 - 2 * nu ** (2 if not mut("lines_once") else 1)
    R = brentq(f, 1e-6, math.sqrt(2))
    return R, (1 / R ** 2 - 1) / 4, 8 / R ** 2 + 42 * KC


def closed_ratio(nu, ell_over_R):
    R, b, _ = closed(nu)
    return ell_over_R * math.sqrt(b) / R ** 3


def sphere(b, q):
    """Four open directions and a closed q-sphere with q-index lines, the sky flat at b = 1 (print's shapes; LIT-839, 3).
    b: the field over the flat one's.  Returns G, the lines, (H R0/c)^2, each over or by the flat universe's."""
    D = 4 + q
    legs, rest = 0.5 - (q - D / 2) / (D - 2), -0.5 - (q - D / 2) / (D - 2)
    phi0 = (D - 1) / -rest                               # K = -1; (d - 1) h = (D - 1) K - rest phi, h the inward bend
    inv = lambda f: ((D - 1) + legs * f) / (q - 1)       # 1/R^2
    phi = b * b * phi0
    ratio = inv(phi) / inv(phi0)                         # (R0/R)^2
    lines = b * ratio ** (-q / 2) if not mut("field_is_count") else b
    return ratio ** (q / 2), lines, ((D - 1) + rest * phi) / 3 / inv(phi0)


def wide_room(ell, floor=7.1e3):
    """The widest closed round three-room that colliders allow (floor in GeV, READ in BULK-635), and the grain then."""
    gev = 1.973270e-16                                  # metre times GeV
    mp2 = (2.435e18) ** 2
    R = (mp2 / (floor ** 6 * ell / gev * 2 * math.pi ** 2)) ** (1 / 3) * gev
    return R, gev / floor


# ---- the walls' push, one constant for the bulk -----------------------------------------------------------------------
def walls(y, r):
    """G over ours when each wall pushes y times as hard as ours; r = ell/a of ours.  None: no still universe."""
    q2 = 1 + 3 * r * r * (1 - y * y)
    if q2 < 0:
        return None
    return (y ** 3 if not mut("wall_power") else y) * math.sqrt(q2)


def strongest(r):
    K = 3 * r * r + 1
    return math.sqrt(K / 4) / r, (K / 4) ** 2 / r ** 3


# ---- the bubble -------------------------------------------------------------------------------------------------------
def bubble(qa, qb, tau, D=5):
    """A round bubble of bend qa in a bulk of bend qb, wall push tau in units (D-2)/k; returns radius and k B/(D-2)/face.
    B = face * integral (D-1) r^(D-2) [tau - sqrt(1/r^2+qa^2) + sqrt(1/r^2+qb^2)] dr (k = 8 pi G_D)."""
    if mut("no_weight"):
        f = lambda r: tau - r * (qa * qa - qb * qb) / 2
    else:
        f = lambda r: tau - (qa * qa - qb * qb) * r / (math.hypot(1, qa * r) + math.hypot(1, qb * r))
    if not mut("no_weight") and tau >= qa - qb:
        return None
    hi = 1e-25
    while f(hi) > 0:
        hi *= 1.5
        if hi > 1e30:
            return None
    rho = brentq(f, hi / 1.5, hi, xtol=1e-16 * hi, rtol=1e-14)
    val = quad(lambda r: (D - 1) * r ** (D - 2) * f(r), 0, rho, epsrel=1e-11)[0]
    return rho, val


def grains(ell):
    """ell^3/(k5 hbar c) with our own G: how much room there is for a bubble, in the bulk's grains."""
    return ell ** 2 / (8 * math.pi * LP ** 2)


def exponent(ell, g=1.0, x=1.5, t=0.5):
    """B for a jump from gravity g (ours = 1) to x g, wall at t of the least push; G5 kept."""
    rho, v = bubble(x, 1.0, t * (x - 1))
    return 3 * O4 * grains(ell) / (g ** 3 if not mut("g_power") else g) * v, rho * ell / g


def needed(ell_in, rho):
    """The least B with which nothing has happened yet in all our sky since the start."""
    sky = (C / H0) ** 3 * C * AGE * ell_in
    return math.log(sky / rho ** 5) if not mut("place_size") else math.log(sky)


def least_wall(ell, x=1.5):
    f = lambda lt: (lambda b: math.log(max(b[0], 1e-9) / needed(ell, b[1])))(exponent(ell, 1.0, x, 10 ** lt))
    return 10 ** brentq(f, -14, -3)


def g_age(ell):
    f = lambda lg: (lambda b: b[0] - needed(ell / 10 ** lg, b[1]))(exponent(ell, 10 ** lg))
    return 10 ** brentq(f, 10, 22)


def l5(ell):
    return (LP ** 2 * ell) ** (1 / 3)


# ---- a push that doesn't match ----------------------------------------------------------------------------------------
def fall(g, ell):
    """Longest life, start to end, of a universe with gravity g > 1 whose push stayed ours."""
    d = g * g - 1 if g - 1 > 1e-8 else 2 * (g - 1)
    return (math.pi if not mut("fall_time") else 1.0) * ell / C / math.sqrt(d)


def match_for(T, ell):
    return 0.5 * (math.pi * ell / (C * T)) ** 2


def tangled(f, ell):
    """How long a sky full of tangled field pulls harder than Newton by the part f (push of the plane matched)."""
    return ell / ((4 if not mut("field_stays") else 1) * C) * (math.sqrt(1 + 1 / f) - 1)


def wall_steps(r, up=1.5):
    """Whole steps one wall must have if its next one down is to give no more than `up` times our gravity."""
    return 2 * r * (r if not mut("fine_steps") else 1) / (up * up - 1)


def growth():
    """Our sky's e-fold time by its dark energy alone, in years."""
    return 1 / (H0 * math.sqrt(DARK if not mut("no_dark") else 1.0)) / YEAR


# ---- the checks -------------------------------------------------------------------------------------------------------
def x1():
    z, w1, w2, w3, l, a, s = sp.symbols("z w1 w2 w3 l a s", positive=True)
    Om = 1 + z / l + (w1 + w2 + w3) / (a if not mut("one_wall_less") else a * sp.sqrt(2))
    om, X = -sp.log(Om), (z, w1, w2, w3)
    grad = [sp.diff(om, v) for v in X]
    lap, sq = sum(sp.diff(om, v, 2) for v in X), sum(g ** 2 for g in grad)
    K = 1 / l ** 2 + 3 / a ** 2
    want = -7 * K / Om ** 2                             # R_MN = -7 K g_MN
    diag = [sp.simplify(-(lap + 6 * sq) - want)]
    diag += [sp.simplify(-6 * (sp.diff(om, v, 2) - g ** 2) - (lap + 6 * sq) - want) for v, g in zip(X, grad)]
    off = [sp.simplify(sp.diff(om, u, v) - sp.diff(om, u) * sp.diff(om, v))
           for i, u in enumerate(X) for v in X[:i]]
    vol = 16 * sp.integrate(s ** 3 / 6 * (1 + s) ** -6, (s, 0, sp.oo))
    return not any(diag) and not any(off) and vol == sp.Rational(2, 15)


def x2():
    y, y0, k = sp.symbols("y y0 k", positive=True)
    A = sp.log(sp.sinh(4 * (y0 - y)) / sp.sinh(4 * y0)) / 4
    s2 = 1 / sp.sinh(4 * y0) ** 2
    kin = 12 * s2 * sp.exp(-8 * A) / 2                  # k5 times half the slope squared
    zz = 6 * sp.diff(A, y) ** 2 - 6 - kin
    second = sp.diff(A, y, 2) + 2 * kin / (3 if not mut("second_law") else 6)
    push = -sp.diff(A, y).subs(y, 0) ** 2 + 1 + s2
    # the depth's law by hand from the metric e^(2A) flat + dy^2: G_yy = 6 A'^2, checked by its Ricci parts
    f = sp.Function("f")(y)
    Rtt = -(f.diff(y, 2) + 4 * f.diff(y) ** 2)
    Ryy = -4 * (f.diff(y, 2) + f.diff(y) ** 2)
    law = sp.simplify(Ryy - (4 * Rtt + Ryy) / 2 - 6 * f.diff(y) ** 2)
    pts = [(0.1, 0.7), (0.3, 0.5), (0.02, 1.3)]
    ok = all(abs(float(e.subs({y: a, y0: b}))) < 1e-9 * (1 + abs(float(kin.subs({y: a, y0: b}))))
             for e in (zz, second, push) for a, b in pts)
    return ok and law == 0


def x3():
    rng = np.random.default_rng(839)
    y = np.linspace(0, 30, 60001)
    dy = y[1] - y[0]
    base = None
    good = True
    for k in range(40):
        c, m, w = rng.uniform(0.05, 0.9), rng.uniform(0, 3), rng.uniform(0.2, 2)
        shape = c * np.exp(-((y - m) / w) ** 2)
        for sign in (0, 1, -1):
            ap = np.sqrt(1 + (sign if not mut("sign_rule") else -sign) * shape)
            A = -np.concatenate(([0], np.cumsum((ap[1:] + ap[:-1]) / 2) * dy))
            e = np.exp(2 * A)
            V = 2 * ((e[1:] + e[:-1]) / 2).sum() * dy
            if sign == 0:
                base = V
            else:
                g = base / V
                good &= (g > 1) == (sign > 0)
    return good and abs(base - 1) < 1e-6


def x4():
    small, big = 1e-6, 1e4
    slope = (g_slope(small) - 1) / math.sqrt(small / 2)
    kappa = -sp.gamma(sp.Rational(-1, 4)) * sp.gamma(sp.Rational(3, 2)) / sp.gamma(sp.Rational(5, 4)) / 4
    ups = [g_slope(s) for s in (0, 0.01, 0.1, 0.3, 1, 3, 10)]
    one = [g_slope(s, 7, 5) for s in (0, 0.01, 0.1, 0.3, 1, 3, 10)]
    rises = all(b > a for a, b in zip(ups, ups[1:])) and all(b > a for a, b in zip(one, one[1:]))
    return (abs(slope - float(kappa)) < 2e-3 and abs(g_slope(big) / (3 * big) - 1) < 1e-3 and rises
            and g_slope(-0.3) == g_slope(0.3))


def x5():
    return (abs(g_filling(3) - 2) < 1e-12 and abs(g_filling(-0.75) - 0.5) < 1e-12 and g_filling(-1) == 0)


def x6():
    # lines with p legs in the hidden directions add (p - 1)/6 of k|F|^2 to the inward pull, never take from it
    ok = all(abs(-0.5 - (p - 4) / 6 + (p - 1) / 6) < 1e-12 for p in (1, 2, 3, 4))
    for K in (0.3, 0.0, KC, -0.02):
        phi, b = ricci_road(1.0, K)
        h = 1e-4
        d1 = (pot(h, K, phi) - pot(-h, K, phi)) / (2 * h)
        d2 = (pot(h, K, phi) - 2 * pot(0, K, phi) + pot(-h, K, phi)) / h ** 2
        ok &= abs(d1) < 1e-4 and abs(pot(0, K, phi) + 12 * b) < 1e-9
        ok &= abs(d2 / 12 - (8 + 42 * K)) < 1e-4
    ok &= abs((8 + 0) / (4 * ricci_road(1.0, 0.0)[1]) * 4 - 32) < 1e-9           # known: 8 (8 - 4)
    R, b, m2 = closed(1.0)
    ok &= abs(R - 1) < 1e-9 and abs(b) < 1e-9 and abs(m2 - 4) < 1e-9
    gs = [closed_ratio(nu, 1.0) for nu in (0.999, 0.9, 0.5, 0.1)]
    ok &= all(q > p for p, q in zip(gs, gs[1:])) and closed(1.1)[1] < 0
    N = 1e6
    return ok and abs(closed(1 - 1 / N)[1] * 3 * N - 1) < 1e-4


def x7():
    ok = True
    for r in (50.0, 1e4):
        y, top = strongest(r)
        m = minimize_scalar(lambda v: -walls(v, r), bounds=(0.3, 0.999), method="bounded", options={"xatol": 1e-10})
        ok &= abs(m.x - y) < 1e-4 and abs(-m.fun / top - 1) < 1e-8
        ok &= abs(top / (9 * r / 16) - 1) < 1e-2 and walls(1 + 1 / r ** 2, r) is None
        ok &= abs(walls(math.sqrt(1 - 1 / r ** 2), r) - 2) < 1e-2
        q, p = math.sqrt(1 + 3 * r * r * (1 - y * y)), r * y
        ok &= abs(q / p - 1) < 1e-9
    deep = minimize_scalar(lambda v: -(v ** 2) * (1 - v ** 2), bounds=(0.1, 0.99), method="bounded").x
    return ok and abs(deep ** 2 - 0.5) < 1e-4


def x8():
    """659 at n steps: u' = n c cos u; light's 1/strength is the integral of cos^2 u, gravity's bend goes as n."""
    out = []
    for n in (1.0, 2.0, 9.0):
        T = quad(lambda y: 1 / math.cosh(min(n * y, 300)) ** 2, -40 / n, 40 / n)[0]
        bend = quad(lambda y: n * n / math.cosh(min(n * y, 300)) ** 2, 0, 40 / n)[0]          # A' far off, from A''
        out.append((1 / T if not mut("light_other_way") else T, bend))
    return all(abs(a / out[0][0] - g / out[0][1]) < 1e-6 for a, g in out)


def x9():
    f, ell = 0.3, C                                      # ell/c = 1 s
    x_end = 2 * f
    rhs = lambda t, x: [-4 * x[0] * math.sqrt(2 * x[0] + x[0] ** 2)]
    big = 1e4
    hit = lambda t, x: x[0] - x_end
    hit.terminal = True
    s = solve_ivp(rhs, (0, 50), [big], events=hit, rtol=1e-10, atol=1e-12)
    want = tangled(f, ell)
    return abs(s.t_events[0][0] - want) < 1e-3 * want


def x10():
    N = 10
    r = 2.0e16
    jump = math.sqrt(1 + r * r * (1 - (1 - 1 / N) ** 2)) * (1 - 1 / N)            # one wall, one step down
    r1 = 2.0e3
    need = wall_steps(r1)
    q = math.sqrt(1 + r1 * r1 * (1 - (1 - 1 / need) ** 2)) * (1 - 1 / need)
    return jump > 1e15 and closed_ratio(1 - 1 / N, r) > 1e15 and abs(q - 1.5) < 1e-6


def x11():
    """The plane's own rule in a bulk of bend 1/ell': sqrt(H^2 + 1/ell'^2) = its push; open sky, a = L sin(t/L)."""
    g = 1.5
    L = 1 / math.sqrt(g * g - 1)
    rhs = lambda t, v: [v[1], -v[0] / L ** 2]
    end = lambda t, v: v[0]
    end.terminal, end.direction = True, -1
    s = solve_ivp(rhs, (0, 20), [1e-9, 1.0], events=end, rtol=1e-10, atol=1e-13)
    constraint = np.max(np.abs(s.y[1] ** 2 + s.y[0] ** 2 / L ** 2 - 1))
    ok = abs(s.t_events[0][0] - fall(g, C)) < 1e-6 and constraint < 1e-6
    return ok and all(abs(math.pi * e / C / math.sqrt(2 * match_for(AGE, e)) / AGE - 1) < 1e-9 for e in ELLS)


def x12():
    ok = True
    # four dimensions, flat outside: Parke's form B = 27 pi^2 S^4/(2 e^3) / (1 - (rho0/2L)^2)^2, with 8 pi G = 1
    for eps, S in ((0.3, 0.1), (3.0, 0.7)):
        qa = math.sqrt(eps / 3)
        b = bubble(qa, 0.0, S / 2, D=4)
        rho0 = 3 * S / eps
        want = 27 * math.pi ** 2 * S ** 4 / (2 * eps ** 3) / (1 - (rho0 * qa / 2) ** 2) ** 2
        ok &= abs(2 * 2 * math.pi ** 2 * b[1] / want - 1) < 1e-6
    # five dimensions, light wall: the plain form 4^4 O4 S^5/(5 e^4) with e = 6 (qa^2 - qb^2), S = 3 tau
    qa, qb, tau = 1.5, 1.0, 0.5e-3
    b = bubble(qa, qb, tau)
    S, e = 3 * tau, 6 * (qa ** 2 - qb ** 2)
    ok &= abs(3 * b[1] / (4 ** 4 * S ** 5 / (5 * e ** 4)) - 1) < 2e-3
    # 729's own radius rule, and none at the least push, none upward
    rho = bubble(1.5, 1.0, 0.25)[0]
    rule = (0.25 - 0.0625) * (6.25 - 0.0625) / (4 * 0.0625)
    ok &= abs(1 / rho ** 2 - rule) < 1e-9
    ok &= bubble(1.5, 1.0, 0.5) is None and bubble(1.0, 1.5, 0.1) is None
    return ok


def x13():
    lo, hi = exponent(ELLS[0])[0], exponent(ELLS[1])[0]
    r9 = exponent(ELLS[0], 9)[0] / lo
    top = [life_top(e, m)[0] for e in ELLS for m in (1.5, 6)]
    return 5e48 < lo < 2e49 and 1e57 < hi < 5e57 and abs(r9 * 729 - 1) < 1e-9 and max(top) < 10


def life_top(ell, m):
    """At the strongest of X7: a' = ell' = 2/sqrt(K8), walls of m l5; G5 there is ours times (a/a')^3."""
    a = m * l5(ell)
    a2 = 2 / math.sqrt(1 / ell ** 2 + 3 / a ** 2)
    room3 = (a2 / l5(ell)) ** 3 * (a2 / a) ** 3
    rho, v = bubble(1.5, 1.0, 0.25)
    B = 3 * O4 * room3 / (8 * math.pi) * v
    return B, rho * a2 / C * math.exp(B), a2


def x14():
    """Against a second road: for a light wall B = O4 4^4 S^5/(5 e^4 hbar c), set equal to the log of our sky's count."""
    ok = True
    for ell in ELLS:
        S1 = 3 * 0.5                                    # the least push for 1 -> 1.5, in 1/(k ell)
        e4 = (6 * 1.25) ** 4
        B1 = O4 * 256 * S1 ** 5 / (5 * e4) * grains(ell)
        t = 1e-9
        for _ in range(60):
            rho = 4 * S1 * t / 7.5 * ell
            sky = 3 * math.log(C / H0) + math.log(C * AGE * ell) - 5 * math.log(rho)
            t = (sky / B1) ** 0.2
        ok &= abs(least_wall(ell) / t - 1) < 1e-3
    return ok and least_wall(ELLS[0]) > least_wall(ELLS[1])


def room_jump(ell, m, N, t):
    """Ours in a closed round room of R = m l5 with N lines, one line lost, wall at t of the least push: B, radius."""
    R = m * l5(ell)
    q = math.sqrt(closed(1 - 1 / N)[1]) / R
    b = bubble(1.0, 1e-12, t)
    return 3 * O4 * (1 / (q * l5(ell))) ** 3 / (8 * math.pi) * b[1], b[0] / q


def room_wall(ell, m, N):
    def f(t):
        B, rho = room_jump(ell, m, N, t)
        return math.log(B / needed(ell, rho))
    return brentq(f, 1e-3, 1 - 1e-6)


def x15():
    s = [sigma(e) for e in ELLS]
    r = [flicker(e)[0] for e in ELLS]
    return abs(s[0] / 6.5e61 - 1) < 0.02 and abs(s[1] / 2.6e53 - 1) < 0.02 and 1e-22 < r[0] < 3e-22 and r[1] < 5e-20


def sigma(ell):
    return 3 * C ** 4 / (4 * math.pi * G * ell ** 2 if not mut("sigma_form") else 4 * math.pi * G * ell)


def flicker(ell, N=2):
    """A bubble whose wall is one least step, sigma/(2N): the size at which hbar no longer bars it, and its time."""
    r = (HBAR * C / (sigma(ell) / (2 * N))) ** 0.25
    return r, r / C


def x16():
    t = growth()
    m = [0.5 * (H0 * math.sqrt(DARK) * e / C) ** 2 for e in ELLS]
    return 17.0e9 < t < 18e9 and abs(m[0] / 8.1e-72 - 1) < 0.02 and abs(m[1] / 2.05e-63 - 1) < 0.02


def x17():
    """The closed spheres of print, by my own road; and the round room of x6 where the bulk bends inward or not."""
    ok = True
    for q, law, sky in ((2, lambda b: (1 + 3 * b * b) / 4, lambda g: (1 - g) / 9),
                        (4, lambda b: ((1 + b * b) / 2) ** 2, lambda g: 1 - math.sqrt(g))):
        for b in (0.7, 1.0, 1.5):
            g, n, h2 = sphere(b, q)
            ok &= abs(g - law(b)) < 1e-12 and abs(h2 - sky(g)) < 1e-12
    b2 = [brentq(lambda b: sphere(b, q)[0] - 2, 1, 3) for q in (2, 4)]
    ok &= abs(b2[0] - 1.5275) < 1e-4 and abs(sphere(b2[0], 2)[1] - 0.7638) < 1e-4
    ok &= abs(sphere(b2[1], 4)[1] - 0.676) < 1e-3
    most = max(sphere(b, 2)[1] for b in np.linspace(0.3, 1, 2001))
    ok &= abs(most - 2 / math.sqrt(3)) < 1e-5
    # fewer lines, stronger field, more gravity, all at once
    ok &= all(sphere(b + 0.1, q)[1] < sphere(b, q)[1] and sphere(b + 0.1, q)[0] > sphere(b, q)[0]
              for q in (2, 4) for b in (1.0, 1.4, 2.0))

    def power(K):                                       # G against the lines, for the round room with a depth
        def point(R):
            phi, bend = ricci_road(R, K)
            return math.log(math.sqrt(phi) * R ** 3), math.log(math.sqrt(bend) / R ** 3)
        a, b = point(1.0), point(1.001)
        return (b[1] - a[1]) / (b[0] - a[0])
    return ok and abs(power(0.0) + 2) < 1e-3 and abs(power(1e6) + 1) < 1e-3 and -2 < power(0.1) < -1


CHECKS = [(n, globals()[n]) for n in ["x%d" % i for i in range(1, 18)]]
SAYS = {
    "x1": "638's shape: bend 1/ell^2 + 3/a^2 everywhere off the sheets, room (2/15) a^3 ell",
    "x2": "the depth's law and the shape with a sloping field solve Einstein's equations",
    "x3": "push across the depth raises G, pull across it lowers it: 80 made-up fields",
    "x4": "a slope of either sign raises G, in the depth and along a wall; ends 1 + 1.198 (s/2)^(1/2) and 3 s",
    "x5": "a filling that binds raises G as a root, one that weighs lowers it to nought",
    "x6": "closed room: two roads agree; more lines, wider room, less G; none held past N; steady when shaken",
    "x7": "walls with one constant: strongest G 9/16 ell/a at a = ell, none above ours, twice ours one hair below",
    "x8": "by one number, light's strength and G go up together",
    "x9": "a plane full of field pulls harder only for about ell/c",
    "x10": "next step up: half again at the most by 729; 1e15 and more by whole lines or walls",
    "x11": "a push that stays behind: the sky lives pi L/c, then falls in",
    "x12": "the bubble: Parke's form, the plain form, 729's radius; none up, none at the least push",
    "x13": "the exponent, its cube law, and next to nothing left of it at the strongest",
    "x14": "the lightest wall that our sky's age allows",
    "x15": "our push; the size and time of a flicker",
    "x16": "our own match and growth",
    "x17": "print's closed spheres by my own road: fewer lines, stronger field, more gravity, a sky that falls in",
}
MUTANTS = {
    "one_wall_less": "x1", "second_law": "x2", "sign_rule": "x3", "wave_weight": "x4", "filling_sign": "x5",
    "wrong_share": "x6", "lines_once": "x6", "wall_power": "x7", "light_other_way": "x8", "field_stays": "x9",
    "fine_steps": "x10", "fall_time": "x11", "no_weight": "x12", "g_power": "x13", "place_size": "x14",
    "sigma_form": "x15", "no_dark": "x16",
    "field_is_count": "x17",
}


def selftest():
    bad = 0
    for n, f in CHECKS:
        ok = bool(f())
        bad += not ok
        print(("ok   " if ok else "FAIL ") + n + ": " + SAYS[n])
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    global MUT
    miss = 0
    if not all(f() for _, f in CHECKS):
        print("a check fails unbroken")
        return 1
    for name, chk in MUTANTS.items():
        MUT = name
        try:
            caught = not globals()[chk]()
        except (ValueError, ZeroDivisionError, TypeError, OverflowError):
            caught = True
        MUT = ""
        miss += not caught
        print(("caught " if caught else "MISSED ") + name + " by " + chk)
    print("%d of %d broken copies caught" % (len(MUTANTS) - miss, len(MUTANTS)))
    return miss


def tables():
    P = print
    P("slope s, G/ours (depth), G/ours (one wall), our push over ours:")
    for s in (0.01, 0.1, 0.3, 1, 3, 10):
        P("  %6g %8.3f %8.3f %8.3f   edge at %.2f ell" % (s, g_slope(s), g_slope(s, 7, 5), math.sqrt(1 + s * s),
                                                    math.asinh(1 / s) / 4))
    for e in ELLS:
        P("ell %.4g: bulk's own depth |V| %.3g J/m^4; l5 %.3g; sigma %.3g" % (
            e, 6 * C ** 4 / (8 * math.pi * G * e ** 3), l5(e), sigma(e)))
        for m in (1.5, 6):
            a = m * l5(e)
            r = e / a
            y, top = strongest(r)
            P("  a = %.1f l5 = %.2e: ell/a %.2e; strongest %.2e at push %.4f; twice at 1 - %.1e; as ours again at %.1e"
              % (m, a, r, top, y, 0.5 / r ** 2, (1 / (math.sqrt(3) * r)) ** (1 / 3)))
            P("    walls 0.99: %.2e, 0.5: %.2e, 0.1: %.2e, deepest: %.2e" % tuple(
                walls(v, r) for v in (0.99, 0.5, 0.1, math.sqrt(0.5))))
            for N in (10, 100):
                R, b, _ = closed(1 - 1 / N)
                P("    closed room R = a, N = %d: one less x %.2e, half x %.2e, one line left x %.2e; one more: "
                  "flies apart in %.1e s" % (N, closed_ratio(1 - 1 / N, r), closed_ratio(0.5, r), closed_ratio(1 / N, r),
                                 a / C / math.sqrt(-closed(1 + 1 / N)[1])))
                P("      one less, push left behind: %.1e s; jump B, half the least %.3g; wall for our age %.3f" % (
                    math.pi * a / C / math.sqrt(b), room_jump(e, m, N, 0.5)[0], room_wall(e, m, N)))
                P("      wall steps %d, one wall one step down: x %.2e" % (
                    N, math.sqrt(1 + r * r * (1 - (1 - 1 / N) ** 2)) * (1 - 1 / N)))
            P("    steps a wall needs for a next one at 1.5: %.1e; kinds of ten-step lines %.0f" % (
                wall_steps(r), math.log10(wall_steps(r))))
            B, T, a2 = life_top(e, m)
            P("    at the strongest: reach %.1e m, B %.2g, life %.1e s; push left behind %.1e s" % (
                a2, B, T, math.pi * a2 / C))
        R, l8 = wide_room(e)
        P("  widest closed round room by colliders %.1e m (grain %.1e); a gentle next line asks %.1e m" % (
            R, l8, math.sqrt(e * l8)))
        for g in (1, 1.5, 9, 1e3, 1e6, 1e12, 1e15):
            B, rho = exponent(e, g)
            P("  g %7g: B %.2e; push left behind %s s; matched sky e-fold %.3g yr" % (
                g, B, "%.1e" % fall(g, e) if g > 1 else "-", growth() / g))
        g1 = g_age(e)
        P("  as short as our age at g = %.1e (B %.0f); one place alone lasts a second at B = %.0f" % (
            g1, exponent(e, g1)[0], math.log(C * g1 / e)))
        P("  match for our age %.1e, for a second %.1e; ours is matched to %.1e" % (
            match_for(AGE, e), match_for(1, e), 0.5 * (H0 * math.sqrt(DARK) * e / C) ** 2))
        P("  lightest wall for our age %.2e of the least; flicker %.1e m, %.1e s" % ((least_wall(e),) + flicker(e)))
        for f in (0.01, 1):
            P("  tangled field, pull more by %g: B field %.1e T, for %.1e s" % (
                f, math.sqrt(2 * MU0 * 2 * f * sigma(e)), tangled(f, e)))
        for t in (0.1, 0.5, 0.9, 0.99):
            P("  wall %.2f of the least: B %.2e (to 1.5), %.2e (to 1.1)" % (t, exponent(e, 1, 1.5, t)[0],
                                                                       exponent(e, 1, 1.1, t)[0]))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    if "--mutants" in sys.argv:
        sys.exit(1 if mutants() else 0)
    tables()
