#!/usr/bin/env python3
"""edges_845.py -- items 845 to 851: the chart of all universes that the bulk can hold, its axes, its two edges, the
stable region between them, and in what way each place is stable.

Kept: one gravity for the bulk (G8) and one constant (K8 = kap^2, the sum of the four sheets' bends squared).
Units: our reach ell = 1 or the universe's own reach = 1, as named.  g: gravity over ours.  n: a universe's reach over
its own Planck length.  h: how far its push is over (+) or under (-) the fit, as a part of the fit.  t: the lightest
wall's push over the least.  s: how alike a plane's two sides are (gentler bend over steeper).  A beat is a universe's
own Planck time; by item 814 it is one for all.

exact    : e1 gravity = (15/2) G8 x the four bends; its most, and the least n.  e2 a jump's exponent is pi F n^2.
           e3 no jump from t = 1 on.  e6 a push under the fit: pi L/c.  e8 the depth: as many beats at every depth, the
           foot.  e9 the least gravity under a sky that grows.  e10 the ways to weaker gravity.  e11 the two sides.
           e16 a filling.
computed : e4 how the exponent goes with g.  e5 steps of the walls.  e7 a sky that grows, in four dimensions.
           e12 kinds of lines.  e13 the light field comes to rest.  e14 the strong end.  e17 the chart.  e18 the marks.
           e19 the chart read as the map: a universe at each place (851).  e20 how wide the band of the fit is.
estimate : e15 the middle (stars), from recalled numbers.
READ     : SIGMA-638 (a = 1.5 to 6 l5), LAW-729, CHECK-FLUX-839 (one condition on four pushes; like sides),
           CHECK-SLOPE-839 (when the summit goes our sky falls in), LIGHTLAW-665 (a wave (1 - cos)/2, rest at nought),
           PRIOR-ART (alpha_G/alpha under 1e-34), LIT-839 (2.5 to 40 times ours), TABLES-689 with CHECK-PLANCK-803.
recalled : the sky's numbers; the smallest star burns 1e13 years, the Sun 1e10; the heaviest clumps are 1e8 K hot.
assumed  : thin walls; Einstein's law down to the grain, where it is at its limit.  No Cauchy horizon is used anywhere.

python3 edges_845.py [--selftest | --mutants | --tsv]      no argument: the tables of EDGES-845.md
"""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

LP, C, HBAR = 1.616255e-35, 2.99792458e8, 1.054571817e-34
TP = LP / C
YEAR = 3.15576e7
ELLS = (0.667e-9, 10.607e-6)
WALLS = (1.5, 6.0)                                      # a wall's reach in l5, READ SIGMA-638
AGE, H0, DARK = 13.8e9 * YEAR, 67.4e3 / 3.0857e22, 0.685
LH = C / (H0 * math.sqrt(DARK))                         # the radius of our sky once only dark energy is left
O4 = 8 * math.pi ** 2 / 3
LN10 = math.log(10)
MUT = ""


def mut(name):
    return MUT == name


# ---- the bulk's constants, and one universe --------------------------------------------------------------------------
def l5(ell):
    return (LP ** 2 * ell) ** (1 / 3)


def bulk(ell, m):
    """l8, kap and our n, for our reach ell and like walls of reach m l5."""
    a = m * l5(ell)
    l8 = ((2 / 15) * a ** 3 * l5(ell) ** 3) ** (1 / 6)
    return l8, math.sqrt(1 / ell ** 2 + 3 / a ** 2), ell / LP


def gravity(p):
    """G/(G8) of a universe from its four bends (1/m each)."""
    return (15 / 2 if not mut("room_wrong") else 15 / 4) * p[0] * p[1] * p[2] * p[3]


def reach_count(p, l8):
    """n = reach over own Planck length, for bends p (p[0] is the plane's own)."""
    return math.sqrt((2 / 15) / (p[0] * p[1] * p[2] * p[3])) / p[0] / l8 ** 3


def family(y, r):
    """Like walls pushing y times as hard as ours, one constant: gravity over ours; r = ell/a of ours."""
    q2 = 1 + 3 * r * r * (1 - y * y)
    return y ** 3 * math.sqrt(q2) if q2 >= 0 else None


def hair(g, r):
    """How much harder (+) each wall pushes, as a part, for gravity g < about 1e10 of ours."""
    return (1 - g * g) / (6 * r * r)


# ---- a jump ----------------------------------------------------------------------------------------------------------
def cap(q, r):
    """integral of 4 r^2 sqrt(1 + q^2 r^2) dr from 0"""
    z = q * r
    if z < 1e-2:
        return r ** 3 * (4 / 3 + 2 * z * z / 5 - z ** 4 / 14)
    return (z * (1 + 2 * z * z) * math.sqrt(1 + z * z) - math.asinh(z)) / (2 * q ** 3)


def jump(x, t):
    """From a bulk of bend 1 to one of bend x, wall at t of the least push: F with B = pi F n^2, and the bubble's
    radius in reaches.  None: no bubble."""
    s = t * (x - 1)
    if t >= 1 and not mut("always_jumps"):
        return None
    inv = ((x - 1) ** 2 - s * s) * ((x + 1) ** 2 - s * s) / (4 * s * s)
    rho = 1 / math.sqrt(abs(inv)) if inv else math.inf
    if t < 0.02 or t > 0.9:                             # the closed form loses digits there
        f = lambda r: 4 * r ** 3 * (s - (x * x - 1) * r / (math.hypot(1, x * r) + math.hypot(1, r)))
        return quad(f, 0, rho, epsrel=1e-12, limit=200)[0], rho
    return s * rho ** 4 - cap(x, rho) + cap(1, rho), rho


def flat_jump(t):
    """The same from a bulk with no bend to one of bend 1: B = pi F~ n^2 with n the deeper one's."""
    inv = (1 - t * t) ** 2 / (4 * t * t)
    rho = 1 / math.sqrt(inv)
    return t * rho ** 4 - cap(1, rho) + (4 * rho ** 3 / 3 if not mut("flat_is_bent") else cap(0.5, rho)), rho


def exponent(n, x=1.5, t=0.5):
    f = jump(x, t)
    return None if f is None else math.pi * f[0] * n ** (2 if not mut("n_once") else 1)


def log_life(n, x=1.5, t=0.5):
    """log10 of the life in own beats, for one place a bubble wide."""
    f, rho = jump(x, t)
    return math.pi * f * n * n / LN10 + math.log10(rho * n)


# ---- a push that doesn't fit -----------------------------------------------------------------------------------------
def sky(h):
    """(growth x reach / c)^2 for a push (1 + h) times the fit."""
    return 2 * h + h * h if not mut("miss_once") else h


def fall_beats(n, h):
    return math.pi * n / math.sqrt(-sky(h))


# ---- the checks ------------------------------------------------------------------------------------------------------
def e1():
    s = sp.symbols("s", positive=True)
    room = 16 * sp.integrate(s ** 3 / 6 * (1 + s) ** -6, (s, 0, sp.oo))         # 16 rooms, reaches taken out
    ok = room == sp.Rational(2, 15)
    x = sp.symbols("x1:5", positive=True)
    p = sp.symbols("p1:5", positive=True)
    Om = 1 + sum(a * b for a, b in zip(p, x))
    om = -sp.log(Om)
    lap = sum(sp.diff(om, v, 2) for v in x)
    sq = sum(sp.diff(om, v) ** 2 for v in x)
    K = sum(b ** 2 for b in p)
    ok &= sp.simplify(-(lap + 6 * sq) + 7 * K / Om ** 2) == 0                    # along us: R = -7 K8 g, any reaches
    ok &= all(sp.simplify(-6 * (sp.diff(om, u, v) - sp.diff(om, u) * sp.diff(om, v))) == 0
              for u in x for v in x if u != v)
    rng = np.random.default_rng(845)
    q = np.abs(rng.normal(size=(200000, 4)))
    q /= np.linalg.norm(q, axis=1)[:, None]
    prod = q.prod(axis=1)
    ok &= prod.max() <= 1 / 16 and prod.max() > 0.0615
    ncount = (1 / (prod * q[:, 0] ** 2)).min()                                    # n^2 up to a constant
    least = 1 / (math.sqrt(0.5) ** 3 * math.sqrt(1 / 6) ** 3)
    ok &= ncount >= least * 0.99999 and ncount < least * 1.03
    for ell in ELLS:
        for m in WALLS:
            l8, kap, n = bulk(ell, m)
            a = m * l5(ell)
            us = (1 / ell, 1 / a, 1 / a, 1 / a)
            ok &= abs(gravity(us) * l8 ** 6 / LP ** 2 - 1) < 1e-9                  # it gives back our Planck area
            ok &= abs(reach_count(us, l8) / n - 1) < 1e-9
            ok &= abs(gravity([kap / 2] * 4) * l8 ** 6 / LP ** 2 / (9 * ell / (16 * a)) - 1) < 1e-6
    return bool(ok)


def e2():
    ok = abs(3 * O4 / (8 * math.pi) - math.pi) < 1e-12
    # a direct sum in metres: B = face x integral (3/k) 4 r^3 [...] with k = 8 pi l5^3 (hbar = c = 1)
    ell = ELLS[0]
    for x, t in ((1.5, 0.5), (1.1, 0.8), (3.0, 0.3)):
        s = t * (x - 1)
        f = lambda r: 4 * r ** 3 * (s - math.sqrt(1 / r ** 2 + x ** 2) + math.sqrt(1 / r ** 2 + 1))
        rho = jump(x, t)[1]
        ok &= abs(f(rho)) < 1e-9 * 4 * rho ** 3 * s
        val = O4 * 3 / (8 * math.pi * (l5(ell) / ell) ** 3) * quad(f, 0, rho, epsrel=1e-11)[0]
        ok &= abs(exponent(ell / LP, x, t) / val - 1) < 1e-6
    lo, hi = (exponent(e / LP) for e in ELLS)
    return ok and abs(lo / 1.04e49 - 1) < 0.01 and abs(hi / 2.64e57 - 1) < 0.01


def e3():
    ok = jump(1.5, 1.0) is None and jump(1.5, 1.7) is None and jump(1.5, 0.999999) is not None
    for x in (1.1, 1.5, 4.0):
        for d in (1e-3, 1e-5):
            ok &= abs(jump(x, 1 - d)[0] * 4 * x * x * d / (x - 1) - 1) < 40 * d ** 0.5
    fs = [jump(1.5, t)[0] for t in (0.1, 0.3, 0.6, 0.9, 0.99, 0.9999)]
    return ok and all(b > a for a, b in zip(fs, fs[1:]))


def step_exponent(k, N, n_us, t=0.5):
    """729: k steps to k + 1, ours N; one wall for all steps, at t of the least."""
    return math.pi * jump((k + 1) / k, t)[0] * (n_us * (N / k) ** 1.5) ** 2


def e4():
    n = 1e25
    ok = abs(exponent(n * 2 ** 1.5) / exponent(n) - 8) < 1e-9                      # half the gravity, n^2 as 1/g^3
    N = 200
    bs = [step_exponent(k, N, 1.0) for k in range(1, N + 1)]
    ok &= all(b < a for a, b in zip(bs, bs[1:]))                                   # fewer steps, longer, down to one
    slope = math.log(bs[99] / bs[199]) / math.log(2)
    return ok and abs(slope - (4 if not mut("fourth_power") else 3)) < 0.05


def frame_depth(y):
    """Bend over grain in the common frame of five dimensions, over its unit; like walls, ours at y = 1, ell/a large."""
    return y * math.sqrt(max(0.0, 1 - y * y))


def e5():
    y = np.linspace(0.01, 0.9999, 20001)
    d = np.array([frame_depth(v) for v in y])
    ok = abs(y[d.argmax()] - math.sqrt(0.5)) < 1e-3
    strong = math.sqrt(3) / 2
    ok &= abs(frame_depth(strong) - math.sqrt(3) / 4) < 1e-12
    # what is left to go deeper from the strongest, and gravity at the deepest over the strongest
    ok &= abs(d.max() / frame_depth(strong) - 2 / math.sqrt(3)) < 1e-6
    ok &= abs((0.5 ** 1.5 * math.sqrt(0.5)) / (strong ** 3 * 0.5) - 0.7698) < 1e-4
    lim = flat_jump(0.5)[0]  # from ever weaker gravity to one deep state
    vals = [jump(1 / q, 0.5)[0] / q ** 3 for q in (1e-1, 1e-2, 1e-3)]
    ok &= abs(vals[-1] / lim - 1) < 1e-2 and vals[0] < 2 * lim                     # the exponent stops growing
    st = [frame_depth(v - 0.01) - frame_depth(v) for v in (0.9999, 0.95, 0.85, 0.75)]
    return ok and all(b < a for a, b in zip(st, st[1:]))  # a like step deepens most next to ours


def e6():
    n, ok = 1.0, True
    for h in (-0.3, -0.01):
        L = 1 / math.sqrt(-(2 * h + h * h))
        rhs = lambda u, v: [v[1], -v[0] / L ** 2]
        end = lambda u, v: v[0]
        end.terminal, end.direction = True, -1
        s = solve_ivp(rhs, (0, 1e3), [1e-9, 1.0], events=end, rtol=1e-10, atol=1e-13)
        ok &= abs(s.t_events[0][0] / fall_beats(n, h) - 1) < 1e-6
    L = 1 / math.sqrt(0.0201)
    s = solve_ivp(lambda u, v: [v[1], v[0] / L ** 2], (0, 20 * L), [1e-9, 1.0], rtol=1e-10)
    ok &= s.y[1].min() > 0                                                        # never turns round
    # how the time goes with g: same part missing 1/g; same energy left over 1/sqrt(g); 665's law, energy as 1/reach^4
    time = lambda g, rho: 1 / math.sqrt(g * rho)
    ok &= abs((time(0.25, 0.25) / time(1, 1)) - 4) < 1e-12                         # h g^2 = g rho, rho = g
    ok &= abs(time(0.25, 1) - 2) < 1e-12 and abs(time(0.5, 0.5 ** 4) - 2 ** 2.5) < 1e-12
    ours = 0.5 * (ELLS[0] / LH) ** 2, 0.5 * (ELLS[1] / LH) ** 2
    return ok and abs(sky(1e-6) / 2.000001e-6 - 1) < 1e-9 and 7e-72 < ours[0] < 9e-72 and 2.0e-63 < ours[1] < 2.1e-63


def four(Vb, Va, S):
    """Thin wall in four dimensions (8 pi G = 1), from Vb to Va, push S: exponent, or None if no bubble."""
    k = (Vb - Va) / (3 * S) - S / 4
    inv = Vb / 3 + k * k
    if inv <= 0 or (Vb <= 0 and k <= 0):
        return None
    r2 = 1 / inv
    ka = (Vb - Va) / (3 * S) + S / 4
    part = lambda V, sg: (sg * (max(0.0, 1 - V * r2 / 3)) ** 1.5 - 1) / V if abs(V) > 1e-9 else -r2 / 2
    sg = 1 if k > 0 or mut("one_cap") else -1
    sa = 1 if ka > 0 else -1
    return 2 * math.pi ** 2 * r2 ** 1.5 * S + 12 * math.pi ** 2 * (part(Va, sa) - part(Vb, sg))


def e7():
    ok = True
    for Vb in (0.3, 0.03):
        whole = 24 * math.pi ** 2 / Vb
        for Va in (-0.5, 0.0, 0.5 * Vb, 2 * Vb, 5 * Vb):                          # the last two: up
            for S in (0.01, 0.1, 0.5, 2.0, 20.0):
                b = four(Vb, Va, S)
                ok &= b is not None and 0 < b <= whole * (1 + 1e-9)
        up, down = four(Vb, 3 * Vb, 0.1), four(3 * Vb, Vb, 0.1)
        ok &= abs((up - down) / (whole - whole / 3) - 1) < 1e-6                    # both ways, by the skies' areas
        ok &= four(Vb, -0.5, 200.0) > 0.9 * whole
    least = 2 * math.sqrt(0.5 / 3)                                               # flat to V = -0.5: the least push
    return ok and four(0.0, -0.5, 0.99 * least) is not None and four(0.0, -0.5, 1.01 * least) is None


def depth_foot(ell):
    return math.asinh(LH / ell)


def e8():
    ok = True
    for y0 in (3.0, 8.0):
        A = lambda y: math.sinh(y0 - y) / math.sinh(y0)
        H = 1 / math.sinh(y0)
        for y in (0.0, 0.5, 2.0, 2.9):
            dA = -math.cosh(y0 - y) / math.sinh(y0)
            ok &= abs(dA ** 2 - A(y) ** 2 - H ** 2) < 1e-12                       # the bulk's law, sky growing at H
            own_sky, own_beat = A(y) / H, A(y) * 1e-9
            if mut("beat_by_atoms"):
                own_beat = 1e-9
            ok &= abs(own_sky / own_beat / (1e9 / H) - 1) < 1e-9                   # as many beats at every depth
    return ok and 81 < depth_foot(ELLS[0]) < 83 and 72 < depth_foot(ELLS[1]) < 74


def dress(hl):
    """Room of gravity's wave under a sky that grows at H, over the flat one's; hl = H x reach/c."""
    y0 = math.asinh(1 / hl)
    return (math.sinh(2 * y0) / 2 - y0) / math.sinh(y0) ** 2


def e9():
    ok = abs(dress(1e-6) - 1) < 1e-4
    for hl in (0.3, 1.0, 5.0):
        y0 = math.asinh(1 / hl)
        num = 2 * quad(lambda y: (math.sinh(y0 - y) / math.sinh(y0)) ** 2, 0, y0)[0]
        ok &= abs(num - dress(hl)) < 1e-9
    ok &= abs(dress(1e3) * 1e3 - (2 / 3 if not mut("floor_factor") else 1.0)) < 1e-3   # no bend left: room = 2c/3H
    return ok and abs(sky(math.sqrt(2) - 1) - 1) < 1e-12                          # sky as small as the reach


def e10():
    ok = True
    for r in (50.0, 1e3):
        top = math.sqrt(1 + 1 / (3 * r * r))
        ok &= family(top * (1 - 1e-13), r) < 2e-3 and family(top * (1 + 1e-9), r) is None
        for g in (0.9, 0.5, 0.1):
            y = 1 + hair(g, r) * (1 if not mut("hair_sign") else -1)
            ok &= abs(family(y, r) - g) < 3e-2 * (50 / r + 0.02) + 2e-3
        far = (1 / (math.sqrt(3) * r)) ** (1 / 3)
        ok &= abs(family(far, r) - 1) < 0.05
    return ok and family(1e-6, 1e3) < 1e-14


def sides(s):
    """Gravity of a plane that is its own summit over the like-sided one with the steeper bend on both sides."""
    return 2 * s / (1 + s) if not mut("sides_sum") else (1 + s) / 2


def room_two(s, D, k0=1.0):
    """Gravity's room for a plane of bends 1 (outside) and s (towards a neighbour D off, bend k0 beyond it)."""
    near = D if abs(s) < 1e-9 else (1 - math.exp(-2 * s * D)) / (2 * s)
    return 0.5 + near + math.exp(-2 * s * D) / (2 * k0)


def kept(s, D, k0=1.0):
    """What is left of its gravity when the neighbour goes and the bend between stays."""
    return 0.0 if s <= 0 else room_two(s, D, k0) / (0.5 + 1 / (2 * s))


def e11():
    ok = True
    for s in (1.0, 0.5, 0.1):
        num = quad(lambda y: math.exp(-2 * y), 0, 40)[0] + quad(lambda y: math.exp(-2 * s * y), 0, 40 / s, limit=200)[0]
        ok &= abs(1 / num - sides(s)) < 1e-6                                       # like-sided room = 1
    rng = np.random.default_rng(847)
    y = np.linspace(0, 60, 30001)
    dy = y[1] - y[0]
    for _ in range(60):  # whatever lies beyond, nothing below nought
        s = rng.uniform(0.05, 1)
        bend = np.full_like(y, s)
        for _ in range(rng.integers(1, 5)):
            step = rng.uniform(0, 2) * (1 if not mut("below_nought") else -0.5)
            bend[y > rng.uniform(0, 10)] += step
        A = -np.concatenate(([0], np.cumsum((bend[1:] + bend[:-1]) / 2) * dy))
        f = np.exp(np.minimum(2 * A, 50))
        ok &= ((f[1:] + f[:-1]) / 2).sum() * dy <= 1 / (2 * s) + 1e-3
    ok &= abs(room_two(1e-7, 1.0) - room_two(-1e-7, 1.0)) < 1e-6                   # smooth through the border
    ks = [kept(s, 1.0) for s in (0.01, 0.1, 0.5, 1.0)]
    return ok and kept(-0.1, 1) == 0 and ks[0] < 0.05 and ks[-1] > 0.9 and all(q > p for p, q in zip(ks, ks[1:]))


def side_floor(ell, top=ELLS[1]):
    """The least s that tests of Newton's law allow, if the far pull may be no louder than like sides at `top`."""
    if 4 * ell ** 2 <= top ** 2:
        return 0.0
    P = (4 * ell ** 2 - top ** 2) / 3                                            # product of the two reaches, sum 2 ell
    d = math.sqrt(max(0.0, ell ** 2 - P))
    return (ell - d) / (ell + d)


def nearest(J, M, rng):
    """J kinds of lines, 0..M-1 of each, pushes at random: the nearest miss to a fit, median of trials."""
    out = []
    for _ in range(41):
        q = rng.uniform(0.5, 1.5, J)
        tot = np.zeros(1)
        for i in range(J if not mut("one_kind") else 1):
            tot = (tot[:, None] + q[i] * np.arange(M)[None, :] ** 2).ravel()
        goal = rng.uniform(0.3, 0.7) * q.sum() * (M - 1) ** 2
        out.append(np.abs(tot - goal).min() / goal)
    return float(np.median(out))


def kinds_needed(w, M):
    return math.log(1 / w) / math.log(M)


def e12():
    rng = np.random.default_rng(12)
    miss = [nearest(J, 10, rng) for J in (1, 2, 3, 4, 5)]
    drop = (math.log10(miss[0]) - math.log10(miss[4])) / 4
    return 0.8 < drop < 1.25 and all(b < a for a, b in zip(miss, miss[1:]))


def rolling(theta0, V0=2.055, rho0=0.945, T=150.0):
    """665's light field on our plane: V as (1 - cos) with its floor at nought; 8 pi G = 1, growth about 1 today."""
    floor = 0.0 if not mut("floor_above") else 0.5
    amp = V0 / (1 - math.cos(theta0))

    def grow(a, th, w):
        return math.sqrt((rho0 / a ** 3 + 0.5 * w * w + amp * (1 - math.cos(th)) + floor) / 3)

    def rhs(u, v):
        H = grow(*v)
        return [v[0] * H, v[2], -3 * H * v[2] - amp * math.sin(v[1])]
    s = solve_ivp(rhs, (0, T), [1.0, theta0, 0.0], rtol=1e-7, atol=1e-9)
    return grow(*s.y[:, -1]) * T


def e13():
    return all(abs(rolling(th) - 2 / 3) < 0.08 for th in (0.8, 1.5, 2.4))


def strong_end(ell, m, t=0.5):
    """At the strongest gravity: g, n, life in beats and seconds with a jump as deep as is left; then the deepest."""
    l8, kap, n_us = bulk(ell, m)
    top = [kap / 2] * 4 if not mut("top_like_ours") else [kap / math.sqrt(10)] + [kap * math.sqrt(0.3)] * 3
    g = gravity(top) * l8 ** 6 / LP ** 2
    n = reach_count(top, l8)
    F, rho = jump(2 / math.sqrt(3), t)
    lb = math.log10(rho * n) + math.pi * F * n * n / LN10
    beats = 10 ** min(lb, 300)
    pd = [kap / math.sqrt(2)] + [kap / math.sqrt(6)] * 3
    return dict(g=g, n=n, beats=beats, lb=lb, sec=beats * TP * math.sqrt(g), reach=2 / kap, kl=kap * l8,
                g_deep=gravity(pd) * l8 ** 6 / LP ** 2, n_deep=reach_count(pd, l8), l8=l8, r=ell / (m * l5(ell)))


def one_beat(t=0.5, x=2 / math.sqrt(3)):
    F, rho = jump(x, t)
    return brentq(lambda n: math.log(rho * n) + math.pi * F * n * n, 0.05, 50)


def grain_edge(l8):
    """Gravity over ours where a universe with four like reaches is as wide as its own Planck length."""
    return (15 / 2) ** (1 / 3) * l8 ** 2 / LP ** 2


def e14():
    ok = True
    for ell in ELLS:
        for m in WALLS:
            d = strong_end(ell, m)
            ok &= abs(d["n"] * d["kl"] ** 3 * math.sqrt(7.5) / 8 - 1) < 1e-9
            ok &= abs(d["n_deep"] * d["kl"] ** 3 / math.sqrt(2 / 15 * 12 ** 1.5) - 1) < 1e-9
            ok &= d["n_deep"] < d["n"] and abs(d["g_deep"] / d["g"] - 0.7698) < 1e-4
            ok &= d["g"] < grain_edge(d["l8"]) and 1 < d["beats"] < 100
            R = (15 / 2) ** (1 / 6) * d["l8"]                                      # reach = own Planck length
            ok &= abs(reach_count([1 / R] * 4, d["l8"]) - 1) < 1e-9
    return ok and 1.5 < one_beat() < 2.2


def g_age(ell, t=0.5, x=1.5):
    """The gravity at which a wall of t of the least cuts life down to our age, anywhere in a sky as old as ours."""
    F, rho = jump(x, t)

    def f(lg):
        g = 10 ** lg
        n = ell / LP * g ** -1.5
        return math.pi * F * n * n - math.log((C / H0) ** 3 * C * AGE * (ell / g)) + 5 * math.log(rho * ell / g)
    lg = brentq(f, 8, 24)
    return 10 ** lg, ell / LP * 10 ** (-1.5 * lg)


def stars():
    """The middle, by the simplest scaling laws and recalled numbers."""
    aG = (1.67262e-27) ** 2 * 6.6743e-11 / (HBAR * C)
    burn = lambda g, al: al ** (2 if not mut("light_no_star") else 0) / g
    return dict(adams=1e-34 / (aG * 137.036),                                     # g over light's strength, at most
                small_star=1e13 / 1e9, sun=1e10 / 1e9,                             # still burns a billion years
                cool=(1e4 / 1e8, 1e3 / 1e8),  # hottest clump cools by atoms; molecules
                tied=burn(0.5, 0.5))


def e15():
    s = stars()
    M = lambda g: g ** -1.5                                                       # the smallest star's weight
    lum = lambda g: g ** 4 * M(g) ** 3                                            # light given off, one kind of gas
    ok = abs(M(0.5) / lum(0.5) - 2) < 1e-12                                       # burns as 1/g, light held
    return ok and 100 < s["adams"] < 150 and abs(s["tied"] - 0.5) < 1e-12


def e16():
    """A filling that adds x of the depth's own bend: gravity (1 + x)^(1/2), n as (1 + x)^(-3/4)."""
    ok = True
    for x in (-0.75, 3.0):
        n = math.sqrt(1 + x) ** (-1.5 if not mut("filling_n") else -1)
        ok &= abs(n - (1 + x) ** -0.75) < 1e-12
    r = 1e3                                                                       # and it moves the strong end: kap^4
    K = lambda add: ((1 / r ** 2 + 3 + add) / 4) ** 2
    return ok and abs(K(3 + 1 / r ** 2) / K(0) - 4) < 1e-9


def e17():
    P = points()
    names = [p["name"] for p in P]
    order = sorted([p for p in P if p["set_by"].startswith("a jump, 1.5 deeper")], key=lambda p: p["g"][0])
    ok = len(P) >= 18 and len(set(names)) == len(names) and len(order) >= 8
    down = all(b["log_s"][0] < a["log_s"][0] and b["log_s"][1] < a["log_s"][1] for a, b in zip(order, order[1:]))
    us = next(p for p in P if p["name"].startswith("ours, sides alike"))
    return ok and down and us["g"] == (1.0, 1.0) and abs(us["log_s"][0] / 4.5e48 - 1) < 0.05


# ---- in what way is it stable? (848) ---------------------------------------------------------------------------------
WAYS = ["shape", "sky", "own_gravity", "no_jump", "push_by_a_law", "matter", "light", "magnetism", "depth"]
# name; where the sums can test a mark: s, sign of the miss, anything deeper (else -); then the marks, as in WAYS
MARK_TEXT = """
ours as adopted, x(n); 1 1 1; yes; no: flies apart slowly; yes, if sides are alike (705, E2); if; no: a match; 82 of the first 90 (E2); if; if; -
weaker, push fits (d(n) with its own bend); 1 0 1; yes; yes; yes; if (E2); if; as ours, stars to 1e-5; if; if; -
by depth (d(n) beside us); -1 1 1; ?; no: as ours; no: leans on us; as ours; if; as ours; if; if; no: must be held
stronger, push fits; 1 0 1; yes; yes; yes; if (E2); if; as ours, stars to 40 or 120; if; if; -
push left behind; 1 -1 1; ?; no: falls in, or flies apart; no: none that reaches far; if; no; no; ?; ?; -
the strongest; 1 0 1; law at its limit; yes; yes; if (E2); if; ?; ?; ?; -
the deepest; 1 0 0; law at its limit; yes; yes; yes, any wall; if; ?; ?; ?; -
own summit, sides unlike; 0.5 0 1; ?; yes; yes; if; if; as ours; if; if; -
on a slope; -0.41 0 1; ?; yes, if both pushes fit; no; if; if; as ours; if; if; no: the way must be held
a cell of 729's law; 1 0 1; yes; yes; yes; if; yes, but the constant steps; light goes along; if; if; -
a closed room with lines (print); -; breathing yes, lumps in part; no, but by a match; yes; if; size yes; ?; ?; yes; -
y(n), e(n); -; yes; if; if; if; if; yes, to 240; if: no carrier known; if; beside us: must be held
b(n); -; yes; if; if; if; if; yes, to 360; if: no carrier known; if; beside us: must be held
z(n); -; yes; if; if; if; if; yes, all 120, no weak force; if; if; beside us: must be held
a(n); -; yes; if; if; if; if; to 90, no hydrogen; if: no carrier known; if; beside us: must be held
c(n); -; yes; if; if; if; if; as ours, measured; if; if; beside us: must be held
"""
MARKS = {}
for _line in MARK_TEXT.strip().splitlines():
    _c = [v.strip() for v in _line.split(";")]
    _t = None if _c[1] == "-" else tuple(float(v) for v in _c[1].split())
    MARKS[_c[0]] = (_t, "|".join(_c[2:]))


def e18():
    ok = True
    for test, marks in MARKS.values():
        m = dict(zip(WAYS, marks.split("|")))
        ok &= len(marks.split("|")) == len(WAYS)
        if test is None:
            continue
        s, miss, deeper = test
        grav = kept(s, 1.0) > 0 and miss >= 0 if not mut("slope_owns") else True
        ok &= m["own_gravity"].startswith("yes") == grav
        ok &= m["sky"].startswith("no") == (miss != 0)
        ok &= m["no_jump"].startswith("yes") == (not deeper)
    return ok


# ---- the chart read as the map (851) ---------------------------------------------------------------------------------
def kinds():
    """BULKMAP-815's 81 regions by the sheets that hold them: (our plane?, how many walls), how many, sheets a universe
    there still lacks."""
    count = {}
    for i in range(81):
        side = [(i // 3 ** k) % 3 - 1 for k in range(4)]          # 0: on the sheet; -1, 1: off it
        key = (side[0] == 0, sum(v == 0 for v in side[1:]))
        count[key] = count.get(key, 0) + 1
    return [(k, count[k], 4 - k[0] - k[1]) for k in sorted(count, key=lambda k: (-(k[0] + k[1]), k[0]))]


def at_depth(x):
    """A universe where the depth factor has shrunk by x: gravity, Planck length = light by the shared beat, its e-fold
    in own seconds over ours, its dark energy per own m3 over ours, life in beats over ours."""
    own_growth = 1 / x
    g = x * x
    return dict(g=g, length=x, efold=x, dark=own_growth ** 2 / g if not mut("dark_by_our_metre") else own_growth ** 2,
                beats=(LH * x / C) / (TP * x) / ((LH / C) / TP))


def e19():
    ks = kinds()
    ok = [k[1] for k in ks] == [1, 6, 2, 12, 12, 24, 8, 16] or sorted(k[1] for k in ks) == [1, 2, 6, 8, 12, 12, 16, 24]
    ok &= sum(k[1] for k in ks) == 81 and all(k[2] >= 1 for k in ks if k[1] > 1)
    y0 = 8.0  # from the shape itself: a sky that grows at H = 1/sinh y0
    for y in (0.35, 1.15, 3.0):
        x = math.sinh(y0 - y) / math.sinh(y0)
        H, own = 1 / math.sinh(y0), 1 / math.sinh(y0 - y)
        d = at_depth(x)
        ok &= abs(own ** 2 / x ** 2 / H ** 2 / d["dark"] - 1) < 1e-9 and abs(d["efold"] - H / own) < 1e-9
        ok &= abs(d["beats"] - 1) < 1e-9 and abs(d["dark"] * d["g"] ** 2 - 1) < 1e-9
    return ok


def band(g, ell, T=AGE):
    """How far under and over the fit a push may be, as a part of it, if a universe is to last T and hold together."""
    x = (ell / g if not mut("band_alike") else ell) / (C * T)
    return -(1 - math.sqrt(max(0.0, 1 - (math.pi * x) ** 2))), math.sqrt(1 + x * x) - 1


def e20():
    ok = True
    for ell in ELLS:
        lo, hi = band(3e-30, ell)                                 # big enough to be told from nought here
        n = ell / LP * 3e-30 ** -1.5
        ok &= abs(fall_beats(n, lo) * TP * math.sqrt(3e-30) / AGE - 1) < 1e-3 if lo > -1 else True
        a, b = band(1e-25, ell)[1], band(1e-26, ell)[1]
        ok &= a == 0 or abs(b / a / 100 - 1) < 0.05                # ten times weaker, a hundred times wider
        g1 = math.pi * ell / (C * AGE)                            # from here down no push at all lasts our age
        ok &= band(0.999 * g1, ell)[0] == -1.0 and band(2 * g1, ell)[0] > -0.2
    return ok


# ---- the chart's points ----------------------------------------------------------------------------------------------
AXES = ["push_over_ours", "miss_h", "walls_push_less_1", "sides_s", "which_side", "depth_in_reaches", "light_strength",
        "pole_strength", "planck_length", "light_by_shared_beat", "filling_x", "steps_of_N", "light_field_angle",
        "wall_t",
        "leans_on_R", "heat_and_field_at_the_start", "own_sky"]


def points():
    out = []
    n0 = [e / LP for e in ELLS]
    rs = [[e / (m * l5(e)) for m in WALLS] for e in ELLS]

    def add(name, g, log_s, set_by, sure, n=None, **ax):
        g = g if isinstance(g, tuple) else (g, g)
        if n is None:
            n = tuple(a * b ** -1.5 if b > 0 else math.inf for a, b in zip(n0, g))
        logb = tuple(s if math.isinf(s) or b == 0 else s - math.log10(TP * math.sqrt(b)) for s, b in zip(log_s, g))
        base = dict(push_over_ours="g", miss_h="0 (fits)", walls_push_less_1="%.1e to %.1e; %.1e to %.1e" % tuple(
            hair(g[i], rs[i][j]) for i in (0, 1) for j in (0, 1)) if g[0] < 1e10 else "-0.134", sides_s="1",
            which_side="either", depth_in_reaches="0", light_strength="1 (free) or g (729)", pole_strength="1/light's",
            planck_length="g^(1/2)", light_by_shared_beat="g^(1/2)", filling_x="0", steps_of_N="g N",
            light_field_angle="0",
            wall_t="0.5", leans_on_R="none", heat_and_field_at_the_start="any; thins", own_sky="flat")
        assert set(ax) <= set(base)
        base.update(ax)
        out.append(dict(name=name, g=g, n=n, log_s=log_s, log_b=logb, set_by=set_by, sure=sure, ax=base))

    inf = (math.inf, math.inf)
    power = -1.5 if not mut("chart_upside") else 1.5
    J = lambda g: tuple(log_life(a * g ** power) + math.log10(TP * math.sqrt(g)) for a in n0)
    BY = "a jump, 1.5 deeper, wall half its own least"
    OURS = "+8.1e-72; +2.0e-63"
    add("gravity nought: the weak edge, never reached", 0.0, inf, "nothing bends, nothing jumps",
        "exact; an edge, no place")
    gf = tuple((e / LH) ** 2 for e in ELLS)
    add("weakest whose reach still fits in its sky (our dark energy per m3)", gf,
        tuple(log_life(a * b ** -1.5) + math.log10(TP * math.sqrt(b)) for a, b in zip(n0, gf)), BY, "estimate",
        miss_h="0.41", own_sky="grows")
    add("a hundred-thousandth: the last clumps that cool into stars", 1e-5, J(1e-5), BY, "estimate")
    add("one step left of ten (729)", 0.1, J(0.1), BY, "estimate; N isn't known")
    add("half ours, d(n), a bend of its own", 0.5, J(0.5), BY, "estimate")
    add("half ours, our push kept", 0.5, inf, "flies apart, an e-fold in 2.6e-18; 4.1e-14 s; no end",
        "exact",
        push_over_ours="1", miss_h="+1", own_sky="grows")
    add("half ours, by depth (815)", 0.5, tuple(v + 0.5 * math.log10(0.5) for v in J(1.0)),
        "our own bulk's jump: as many beats as we have, 0.71 of the seconds", "exact in the ratio", n=tuple(n0),
        depth_in_reaches="0.35", walls_push_less_1="0", light_strength="1", steps_of_N="any",
        push_over_ours="set by its place")
    add("ours, sides alike, wall half the least", 1.0, J(1.0), BY, "estimate", miss_h=OURS,
        light_field_angle="not at rest",
        own_sky="grows, an e-fold in 17.5 billion years")
    add("our gravity, push fits, no wall under the least", 1.0, inf, "nothing ends it", "exact, thin walls",
        wall_t="1 or more")
    add("ours if our dark energy never fades, no light wall", 1.0, (math.pi * (LH / LP) ** 2 / LN10,) * 2,
        "at most what its own sky's edge holds (print)", "recalled", miss_h=OURS, wall_t="1 or more",
        own_sky="grows for ever")
    add("ours with the dark energy's sign turned", 1.0, (math.log10(math.pi * LH / C),) * 2,
        "falls in, pi x sky/c for an empty sky; with our matter 37 billion years in all (E2)",
        "exact",
        miss_h="-8.1e-72; -2.0e-63", own_sky="falls in")
    add("sides unlike by two, own summit", 2 / 3, tuple(log_life(a) + math.log10(TP * math.sqrt(2 / 3)) for a in n0),
        "a jump on the steeper side; keeps its gravity if a neighbour goes", "exact region, life an estimate",
        n=tuple(n0),
        sides_s="0.5", walls_push_less_1="unlike beyond, or a filling")
    add("on the slope of one twice as strong, when that one goes", 1.0, (math.log10(1.8e-18), math.log10(2.8e-14)),
        "our whole sky falls in", "READ, CHECK-SLOPE-839", sides_s="-0.41", leans_on_R="2")
    add("half again ours, next step up from two (729)", 1.5, J(1.5), BY, "estimate")
    add("twice ours, our push kept", 2.0, tuple(math.log10(math.pi * e / C / math.sqrt(3)) for e in ELLS),
        "falls in", "exact",
        push_over_ours="1", miss_h="-0.5", own_sky="falls in")
    add("nine times: 729's ceiling", 9.0, J(9.0), BY, "estimate; ceiling READ")
    add("120 times: the last with stars and chemistry (print)", 120.0, J(120.0), BY, "estimate; bound READ")
    add("as short-lived as our sky is old", tuple(g_age(e)[0] for e in ELLS), (math.log10(AGE),) * 2, BY, "estimate")
    for m in WALLS:
        S = [strong_end(e, m) for e in ELLS]
        strong = dict(light_strength="1 (729 stops at 9)", steps_of_N="-")
        add("the strongest, walls of %g l5" % m, tuple(s["g"] for s in S), tuple(math.log10(s["sec"]) for s in S),
            "E2: not known; %.1f beats if a jump, as deep as is left, past a wall at half its own least" % S[0]["beats"],
            "g exact; life a guess, law past its reach",
            n=tuple(s["n"] for s in S),
            push_over_ours="as hard as a wall", **strong)
        add("the deepest, walls of %g l5" % m, tuple(s["g_deep"] for s in S), inf,
            "nothing deeper to jump to; %.1f of its own Planck lengths wide" % S[0]["n_deep"],
            "exact for like, thin walls; law at its limit", n=tuple(s["n_deep"] for s in S),
            push_over_ours="1.7 x a wall", walls_push_less_1="-0.293", **strong)
    return out


def tsv(folder):
    f = lambda v: "for ever" if math.isinf(v) else "%.3g" % v
    k = lambda v: "endless" if math.isinf(v) else "%.3g" % v
    with open(os.path.join(folder, "EDGES-845.tsv"), "w", encoding="utf-8") as fh:
        head = ["name", "g_small", "g_large", "log10_life_s_small", "log10_life_s_large", "log10_life_beats_small",
                "log10_life_beats_large", "what_sets_it", "how_sure", "n_small", "n_large"] + AXES
        fh.write("\t".join(head) + "\n")
        for p in points():
            row = [p["name"], "%.3g" % p["g"][0], "%.3g" % p["g"][1], f(p["log_s"][0]), f(p["log_s"][1]),
                f(p["log_b"][0]),
                   f(p["log_b"][1]), p["set_by"], p["sure"], k(p["n"][0]), k(p["n"][1])] + [p["ax"][a] for a in AXES]
            fh.write("\t".join(row) + "\n")
    with open(os.path.join(folder, "EDGES-845-STABLE.tsv"), "w", encoding="utf-8") as fh:
        fh.write("\t".join(["place"] + WAYS) + "\n")
        for name, (_, marks) in MARKS.items():
            fh.write("\t".join([name] + marks.split("|")) + "\n")


CHECKS = [("e%d" % i, globals()["e%d" % i]) for i in range(1, 21)]
SAYS = {
    "e1": "gravity is 15/2 G8 times the four bends; most with all four alike; least n; our G comes back",
    "e2": "a jump's exponent is pi F n^2, by a direct sum",
    "e3": "no jump from the least push on; the exponent grows as 1/(1 - t) before it",
    "e4": "half the gravity, 8 times the exponent; by one wall and whole steps the fourth power; longest at one step",
    "e5": "walls that step: deepest at 0.77 of the strongest; the weak end's exponent stops growing",
    "e6": "a push under the fit falls in after pi L/c, one over it never turns; three laws against g; our own miss",
    "e7": "four dimensions, thin walls: a sky that grows can always jump, at most by its own edge's area; both ways",
    "e8": "every depth has as many beats; the foot at 82 and 73 reaches",
    "e9": "a growing sky keeps gravity's room finite; sky as small as the reach at 1.41 times the fit",
    "e10": "walls a hair stronger: gravity from ours down to nought; walls far weaker: nought again",
    "e11": "sides: 2s/(1+s); whatever lies beyond, the room stays under 1/2k; smooth through the border",
    "e12": "each kind of lines brings the nearest miss down some ten times (ten steps each)",
    "e13": "a light field with its floor at nought comes to rest on the for-ever line from any start",
    "e14": "the strong end: n, beats, and the edge where reach = own Planck length",
    "e15": "the middle: print's bound, stars' burning",
    "e16": "a filling moves gravity, n and the strong end",
    "e17": "the chart: along the jump cut weaker lasts longer; ours in it",
    "e18": "the marks for sky, own gravity and jump agree with the sums",
    "e19": "81 regions in 8 kinds, sheets a universe there lacks; by depth: dark energy as 1/g^2, beats as ours",
    "e20": "the band of pushes that last a given time widens as 1/g^2, and takes in every push at the weak end",
}
MUTANTS = {
    "room_wrong": "e1", "n_once": "e2", "always_jumps": "e3", "fourth_power": "e4", "flat_is_bent": "e5",
    "miss_once": "e6", "one_cap": "e7", "beat_by_atoms": "e8", "floor_factor": "e9", "hair_sign": "e10",
    "sides_sum": "e11", "below_nought": "e11", "one_kind": "e12", "floor_above": "e13", "top_like_ours": "e14",
    "light_no_star": "e15", "filling_n": "e16", "chart_upside": "e17", "slope_owns": "e18",
    "dark_by_our_metre": "e19",
    "band_alike": "e20",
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
    clean = {n: bool(f()) for n, f in CHECKS}
    miss = 0
    for name, chk in MUTANTS.items():
        MUT = name
        try:
            caught = not globals()[chk]()
        except (ValueError, ZeroDivisionError, TypeError, OverflowError):
            caught = True
        MUT = ""
        caught = caught and clean[chk]
        miss += not caught
        print(("caught " if caught else "MISSED ") + name + " by " + chk)
    print("%d of %d broken copies caught" % (len(MUTANTS) - miss, len(MUTANTS)))
    return miss


def tables():
    P = print
    for ell in ELLS:
        P("ell %.4g: l5 %.3g, n %.3g (log %.1f), B %.3g, our miss %.2g, foot %.1f reaches" % (
            ell, l5(ell), ell / LP, math.log10(ell / LP), exponent(ell / LP), 0.5 * (ell / LH) ** 2, depth_foot(ell)))
        for m in WALLS:
            d = strong_end(ell, m)
            P("  a = %g l5: l8 %.3g kap l8 %.4f; ell/a %.3g; hair to nought %.2g" % (m, d["l8"], d["kl"], d["r"],
                                                                               hair(0, d["r"])))
            P("    strongest g %.3g (log %.2f) n %.3g beats %.3g = %.2g s; reach %.2g m" % (
                d["g"], math.log10(d["g"]), d["n"], d["beats"], d["sec"], d["reach"]))
            P("      log10 beats with the wall at 0.1, 0.9, 0.99 of the least: %.3g %.3g %.3g" % tuple(
                strong_end(ell, m, t)["lb"] for t in (0.1, 0.9, 0.99)))
            P("    deepest g %.3g n %.3g; no push at all: in after %.2g beats; reach = own Planck length at g %.3g" % (
                d["g_deep"], d["n_deep"], math.pi * d["n"], grain_edge(d["l8"])))
            far = (1 / (math.sqrt(3) * d["r"])) ** (1 / 3)
            P("    walls far weaker: ours again at y %.2g, wall reach there %.2g m, n there %.3g" % (
                far, m * l5(ell) / far, reach_count((d["kl"] / d["l8"], *(3 * [far / (m * l5(ell))])), d["l8"])))
            for M in (10, 100):
                y = 1 - 1 / M
                Q = math.sqrt(3) * frame_depth(y) / m
                P("      walls of %d steps: one down x %.2g; weak end's exponent at half the least %.3g" % (
                    M, family(y, d["r"]), math.pi * flat_jump(0.5)[0] / Q ** 3))
        P("  as short as our age: g %.2g at n %.0f" % g_age(ell) + "; wall 0.1: g %.2g at n %.0f" % g_age(ell, 0.1)
          + "; wall 0.9: g %.2g at n %.0f" % g_age(ell, 0.9))
        P("  band for our age: h from -%.2g to +%.2g; we %.2g" % (0.5 * (math.pi * ell / C / AGE) ** 2,
                                                           0.5 * (ell / C / AGE) ** 2, 0.5 * (ell / LH) ** 2))
        P("  weakest: reach = sky at our dark energy per m3 g %.2g; at our growth g %.2g; no bend left, floor %.2g" % (
            (ell / LH) ** 2, ell / LH, 1.5 * ell / LH))
        P("  weakest by depth: one grain over the foot g %.1g" % (l5(ell) / LH) ** 2)
        P("  729, ten steps: log10 life (beats) at 1, 2, 5, 9, 10 steps: " + ", ".join(
            "%.2g" % (step_exponent(k, 10, ell / LP) / LN10) for k in (1, 2, 5, 9, 10)))
        P("  sides: least s the balance allows at this ell: %.2f" % side_floor(ell))
    for ell in ELLS:
        w = lambda g: 0.5 * (1 + math.pi ** 2) * (ell / g / C / AGE) ** 2
        P("band of the fit for our age: ours %.1e, at 1e-5 %.1e, at 100 %.1e; every push from g = %.1e down" % (
            w(1), w(1e-5), w(100), math.pi * ell / (C * AGE)))
    P("sides at 8.24 um: %.2f; free up to %.2f um" % (side_floor(8.24e-6), ELLS[1] / 2 * 1e6))
    P("one beat at n = %.2f (wall half the least), %.2f (0.1), %.2f (0.9)" % (one_beat(), one_beat(0.1), one_beat(0.9)))
    P("F(1.5, 0.5) = %.4g; what our sky's edge holds: %.3g nats" % (jump(1.5, 0.5)[0], math.pi * (LH / LP) ** 2))
    P("kinds of lines, ten steps each, to fit for our age: %.0f; %.0f; hundred steps: %.0f; %.0f" % tuple(
        kinds_needed(0.5 * (e / C / AGE) ** 2 * (1 + math.pi ** 2), M) for M in (10, 100) for e in ELLS))
    P("s: gravity over like sides; with a neighbour one reach off: gravity, share kept when it goes")
    for s in (1, 0.5, 0.2, 0.1, 0.01, 0, -0.2, -0.41):
        P("  %5g  %5.2f  %5.2f  %5.2f" % (s, sides(s) if s > 0 else 0, 1 / room_two(s, 1.0), kept(s, 1.0)))
    for (plane, walls), many, lacks in kinds():
        P("  held by %s %d walls: %d regions, lacks %d sheets" % (
            "our plane and" if plane else "no plane,", walls, many, lacks))
    for g in (1, 0.5, 0.1, 0.01, 1e-4):
        d = at_depth(math.sqrt(g))
        P("  depth g %g: %.2f reaches down; length %.2f; e-fold %.3g yr; dark energy x %.3g; beats x %.2f" % (
            g, -0.5 * math.log(g), d["length"], d["efold"] * LH / C / YEAR, d["dark"], d["beats"]))
    for ell, t0 in zip(ELLS, (4e-18, 7e-14)):
        P("  a push that misses goes one reach in %.0e s down the depth, %.1e to %.1e s along a wall" % (
            t0, t0 * WALLS[0] * l5(ell) / ell, t0 * WALLS[1] * l5(ell) / ell))
    P("stars: " + repr(stars()))
    P("light field: growth x time late (2/3 at rest), from 0.8, 1.5, 2.4: " + ", ".join(
        "%.3f" % rolling(v) for v in (0.8, 1.5, 2.4)))
    P("our age %.3g beats (log %.1f); e-fold %.3g yr; crunch with the sign turned %.3g yr" % (
        AGE / TP, math.log10(AGE / TP), LH / C / YEAR, math.pi * LH / C / YEAR))
    P("e-fold at a half and a tenth, over ours: like energy %.3g %.3g; law 665 %.3g %.3g" % (
        2 ** 0.5, 10 ** 0.5, 2 ** 2.5, 10 ** 2.5))
    P("log10 of our n over the least n, of sky over own Planck length: %.1f %.1f; %.1f" % (
        math.log10(ELLS[0] / LP / strong_end(ELLS[0], 6)["n_deep"]),
        math.log10(ELLS[1] / LP / strong_end(ELLS[1], 6)["n_deep"]), math.log10(LH / LP)))
    for p in points():
        P("%-70s g %.2g; %.2g  log s %.3g; %.3g  log b %.3g; %.3g" % (p["name"], *p["g"], *p["log_s"], *p["log_b"]))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    if "--mutants" in sys.argv:
        sys.exit(1 if mutants() else 0)
    if "--tsv" in sys.argv:
        tsv(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        sys.exit(0)
    tables()
