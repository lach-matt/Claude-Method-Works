#!/usr/bin/env python3
"""share_873.py -- what does the sharing do to the way? (item 873, question 1)          Page: SHARE-873.md

Own code; nothing of the record's scripts is imported.  Units in the sums: hbar = c = k = 1, r = 1, bits in nats.
r: radius of the README's hole; E: its weight; N = 2.5e28 bits; S0 = N ln 2.  Pairs: smallest; largest ell.
w: part of the N bits.  phi: part of N that a carrier of weight E holds within r.  D: dimensions, time among them.
exact:    s1, s3 (given s2), s7 (the shape), s8, s9 (on the room), s10 (on the lanes' law), s12, s13
computed: s2 (many waves; walls left out: 1 in 1e5), s4 (round, still, at full weight), s6
estimate: s5's cut, s6's bulk gas as a fluid, s11
READ:     r^3 = 3.67e-71 m^2 N ell (STATEMENT-829); lines on one plane and kinds a line (EDGE-850, CHECK-EDGE-850);
          kappa = 1.31e-3 (SHARING-833); r = 1.52e9 least lengths (SHARING-833); 3.2; 0.12 N a tesla (ONEHOLE-834)
recalled: 0.4925 for still light (1981), the law of the quickest change, pockets (2007), the leap's price (1994)
assumed:  Einstein's law in the bulk; that a face's room is shared bits (READ, for another kind of bulk)
Closed here: how shares are found or told apart; coupled sides; reading at n; quiet light.
Run: --selftest | --mutants | --tsv (writes SHARE-873.tsv beside itself) | no argument: selftest and mutants
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import gamma, zeta

PI, LN2 = math.pi, math.log(2)
HB, CL, GN = 1.054571817e-34, 299792458.0, 6.6743e-11
N = 2.5e28
S0 = N * LN2
ELL = (0.667e-9, 10.607e-6)
RH = [(3.67e-71 * N * l) ** (1 / 3) for l in ELL]
EJ = [3 * PI * r * r * CL**4 / (8 * GN * l) for r, l in zip(RH, ELL)]
CLK = [r / CL for r in RH]
KAPPA, LEAST = 1.31e-3, 1.52e9
LINES = ((1.9e9, 9.6e8), (7.6e7, 3.8e7))
KINDS = (8, 5)                                             # lanes a line that get off near the hole (ten; six far off)
ER = 3 * S0 / (4 * PI)                                     # E r/(hbar c) of the five-dimensional hole
ROWS = []


def near(x, y, tol=1e-9):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def row(what, small, large, unit, label):
    ROWS.append((what, small, large, unit, label))


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


def sphere(n):
    return 2 * PI ** ((n + 1) / 2) / gamma((n + 1) / 2)


# --------------------------------------------------------------------------------------------------- what carries bits
def warm(D):
    """energy density of one kind of swing at heat 1, in D dimensions"""
    d = D - 1
    return d * gamma((d + 1) / 2) / PI ** ((d + 1) / 2) * zeta(d + 1)


def waves(E, g, D, R=1.0):
    """most nats in free waves of energy E within R; their heat"""
    d = D - 1
    V = sphere(d - 1) / d * R**d
    T = (E / (V * g * warm(D))) ** (1 / D)
    return D / d * E / T, T


SWINGS = {4: 2, 5: 5, 6: 9, 7: 14, 8: 20}                  # gravity's waves; light has 2 on our plane


def hole_er(D):
    """E r of a hole in D dimensions whose face has room for S0 nats"""
    return (D - 2) * S0 / (4 * PI)


def phi(D, g=None, hole=None):
    """part of N that waves of weight E hold within r"""
    return waves(hole_er(hole or D), g or SWINGS[D], D)[0] / S0


PL, PB = phi(4, 2, 5), phi(5)                              # light on our plane; the bulk's waves


def s1(mut=False):
    """the README's hole: sizes, weight, and that E r is 3/(4 pi) of the nats"""
    k = 3 if not mut else 2
    ok = all(near(e * r / (HB * CL), k * S0 / (4 * PI), 2e-3) for e, r in zip(EJ, RH))
    ok = ok and near(RH[0], 8.5e-18, 0.01) and near(RH[1], 2.1e-16, 0.02)
    row("radius r of the README's hole", RH[0], RH[1], "m", "READ")
    row("its weight E", EJ[0], EJ[1], "J", "exact on the size")
    row("a clock, r over light's speed", CLK[0], CLK[1], "s", "exact")
    return ok, "r %s m; E %s J; a clock %s s" % (two(RH, "%.2e"), two(EJ, "%.2e"), two(CLK, "%.2e"))


def s2(mut=False):
    """how much free waves of weight E hold within r"""
    dens = quad(lambda k: k**3 / math.expm1(k), 0, 80)[0] / PI**2                  # light, two swings, heat 1
    d5 = 5 * quad(lambda k: k**4 / math.expm1(k), 0, 80)[0] * sphere(3) / (2 * PI) ** 4
    g = 2 if not mut else 2e8
    p = phi(4, g, 5)
    ok = near(dens, 2 * warm(4), 1e-8) and near(d5, 5 * warm(5), 1e-8) and 1 / 2.1e7 < p < 1 / 1.9e7
    f = {D: phi(D) for D in (5, 6, 7, 8)}
    ok = ok and 1.2e-6 < f[5] < 1.5e-6 and 1.5e-4 < f[8] < 3e-4
    low = [w ** (4 / 3) / PL ** (4 / 3) for w in (PL, 1e-3, 1)]                    # least energy for w N within r, in E
    kinds = brentq(lambda x: phi(5, 10**x) - 0.99, 1, 40)
    bear = phi(5, LEAST**3)
    row("light of weight E within r holds, of N", PL, PL, "part", "computed")
    row("the bulk's waves, five dimensions", PB, PB, "part", "computed")
    row("the bulk's waves, eight dimensions, own hole", f[8], f[8], "part", "computed")
    row("least energy of light for all N within r", low[2], low[2], "E", "computed")
    row("the same, the bulk's waves", PB ** (-5 / 4), PB ** (-5 / 4), "E", "computed")
    row("light: ball that holds all N for just E", low[2] * RH[0], low[2] * RH[1], "m", "computed")
    row("light: all N within one metre", low[2] * EJ[0] * RH[0], low[2] * EJ[1] * RH[1], "J", "computed")
    return ok, "light 1 in %.2g, needs %.1e E at r or %.1e r at E; bulk's waves in 5, 6, 7, 8 dimensions 1 in %s, " \
        "need %.1e E.  All N as light within a metre: %.1e J.  With as many kinds as gravity bears, %.0e: %.2f of N; " \
        "all of N takes 10^%.1f" % (1 / PL, low[2], low[2], ", ".join("%.2g" % (1 / v) for v in f.values()),
                                   PB ** (-5 / 4), low[2] * EJ[0] * RH[0], LEAST**3, bear, kinds)


def shut(w, p, D=4):
    """squeezed from outside, light with w N nats shuts itself in at this radius: its energy there, how full that is"""
    a = D / (D - 1)
    R = max((w / p) ** (a / 3), 1e-300)                    # gas (w/p)^a/R = hole R^2, five-dimensional hole
    return R, R * R, w / R**3


def s3(mut=False):
    """where a face first comes, squeezed from a wide place: the board's 1,700 r, and what it costs"""
    ok, out = True, []
    for w in (1, 0.1, 1e-3, PL, 1e-12, 1e-20, 1 / S0):
        R, e, full = shut(w, PL)
        x = brentq(lambda q: math.log(waves(math.exp(2 * q) * ER, 2, 4, math.exp(q))[0] / (w * S0)), -60, 30)
        ok = ok and near(math.exp(x), R, 1e-6)
        ok = ok and near(full, PL ** (4 / 3) * w ** (-1 / 3) if not mut else PL, 1e-9)
        out.append((w, R, e, full))
    ok = ok and 1700 < out[0][1] < 1800
    b = shut(1, PB, 5)
    for w, R, e, full in out[:3]:
        row("light with %g N shared, squeezed: a face first at" % w, R, R, "r", "computed")
        row("  it weighs then", e, e, "E", "computed")
        row("  of its room is full", full, full, "part", "computed")
    size = out[-1][1] * LEAST
    push = [out[0][1] * e / r for e, r in zip(EJ, RH)]
    row("  the push it takes at the end, all N", push[0], push[1], "N", "computed")
    return ok, "w: radius, weight, how full: " + "; ".join("%.1g: %.2g r, %.1e E, %.1e" % o for o in out) + \
        ".  The last is %.1f least lengths.  Bulk's waves, w = 1: %.0f r, %.1e E, %.1e" % (size, *b)


def star(D, mut=False):
    """still light of its own weight, round, in D dimensions: the most of a hole's weight that it can have"""
    n = D - 2

    def law(x, u):                                         # x = ln R; m = 1 - f; q = 8 pi G p R^2
        m, q = u
        slope = (q / n + (n - 1) * m / 2) / (1 - m) if not mut else (n - 1) * m / 2
        return [2 * (D - 1) * q / n - (n - 1) * m, q * (2 - D * slope)]
    q0 = 1e-8
    so = solve_ivp(law, (0, 25), [2 * (D - 1) * q0 / n / (D - 1), q0], rtol=1e-9, atol=1e-14, max_step=0.05)
    return float(so.y[0].max())


def s4(mut=False):
    """light at rest caves in before it weighs what a hole does"""
    a, b = star(4, mut), star(5, mut)
    ok = near(a, 0.4925, 2e-3) and 0.4 / 1.65 < b < 0.3                            # 8/33: the value it settles at, exact
    late = shut(1, PL)[0] * b ** (-1 / 3)
    row("still light caves in at, of a hole's weight", b, b, "part", "computed, five dimensions")
    return ok, "still light holds up to %.4f of a hole's weight in four dimensions, %.3f in five.  So a slow squeeze " \
        "ends %.2f times wider, at %.0f r" % (a, b, b ** (-1 / 3), late)


def s5(mut=False):
    """the other carriers: lanes on lines, matter at rest, empty space's own unrest"""
    lane = []
    for (hi, lo), k in zip(LINES, KINDS):
        for x in (hi, lo):
            L = 2.0                                        # through the hole's width, one way
            lane.append(math.sqrt(PI * x * k * L * ER / 3) / S0)
    T = 3.3
    n1, L = 5.0, 2.0
    ok = near((n1 * PI * T * L / 6) ** 2, n1 * PI * L * (n1 * PI * T * T * L / 12) / 3 * (1 if not mut else 2))
    kf = (9 * PI / 2) ** (1 / 3)
    ball = quad(lambda x: 3 * x**3, 0, 1)[0]                                        # mean energy over the top's: 3/4
    ok = ok and near(ball, 0.75, 1e-9)
    squeeze = 0.75 * kf * N ** (4 / 3) / ER                                         # one bit a grain, shut into r
    mass = lambda m: [N * m * CL**2 / e for e in EJ]
    h, rb, el = mass(1.6735e-27), mass(1.4432e-25), mass(9.109e-31)
    cut = (5 * KAPPA * 2 * PI**2 / S0) ** (1 / 3) * LEAST                           # five kinds, counted to this length
    gap1 = 5 * KAPPA * 4 * PI / 3
    ok = ok and 0.1 < cut < 1
    row("charge on the lines, weight E within r, of N", lane[0], lane[2], "part", "exact on free lanes")
    row("one bit a hydrogen atom, far apart, at rest", h[0], h[1], "E", "exact")
    row("one bit a rubidium atom, far apart, at rest", rb[0], rb[1], "E", "exact")
    row("one bit an electron, far apart, at rest", el[0], el[1], "E", "exact")
    row("one bit a grain, all shut into r, at least", squeeze, squeeze, "E", "exact, free grains")
    row("empty space's own sharing across a sphere r is N if counted to", cut, cut, "least lengths", "estimate")
    return ok, "lanes %s of N.  Far apart, one bit each: hydrogen %s E, rubidium %s E, electrons %s E.  Shut into r: " \
        "%.0e E.  Empty space across a face: energy nought, N if counted down to %.2f least lengths; between planes " \
        "r apart, over the throat: %.3f nats" % (", ".join("%.0e" % v for v in lane), two(h, "%.2f"), two(rb, "%.0f"),
                                                two(el), squeeze, cut, gap1)


# ----------------------------------------------------------------------------------------------- the pocket: full first
def pocket(w=1.0, mut=False):
    """the bulk's waves with w N nats and weight E inside r, every sphere a hair from being a face: that hair"""
    c5 = 5 * warm(5)
    dens = lambda R: 3 * S0 / (4 * PI**3 * R * R)                                   # Einstein's law, 1 - f constant
    nats = quad(lambda R: 1.25 * (c5 * dens(R) ** 4) ** 0.2 * 2 * PI**2 * R**3, 0, 1)[0]
    weight = quad(lambda R: dens(R) * 2 * PI**2 * R**3, 0, 1)[0]
    root = nats / (w * S0)                                                          # root of f: rulers are 1/root longer
    fall = root * (4 / 5 if not mut else 1 / root)                          # R'' = -(1 + 1/4)/R; a face at R'^2 = f
    return root, fall, weight


def s6(mut=False):
    """M's own order by known law: all N shared within r at E, no face yet; then a face at every depth at once"""
    root, fall, weight = pocket(1.0, mut)
    p = 0.25
    so = solve_ivp(lambda t, u: [u[1], -(1 + p) / u[0]], (0, 3 * root), [1.0, 0.0], rtol=1e-12, atol=1e-18,
                   events=lambda t, u: u[1] ** 2 - root**2)
    t = so.t_events[0][0]
    far = [pocket(1.0)[0], pocket(0.1)[0], pocket(1e-3)[0]]
    ok = near(weight, ER, 1e-9) and near(t, fall, 1e-3) and near(far[1], 10 * far[0]) and 1e-7 < root < 1e-5
    force = [1.25 * e / r / root**2 for e, r in zip(EJ, RH)]
    row("pocket: root of what every sphere lacks to a face", root, root, "-", "estimate, bulk's waves as a fluid")
    row("  a face at every depth after", fall * CLK[0], fall * CLK[1], "s", "estimate")
    row("  its light's own energy, by scales inside", 1 / root, 1 / root, "E", "estimate")
    row("  force that would keep it still while it's filled", force[0], force[1], "N", "estimate")
    return ok, "weight from afar 1.000 E, all N inside r, no face; each step outward is %.1e steps long; own energy " \
        "%.1e E, all but one E given back by its weight.  A face at every depth after %.1e clocks, %s s; the film " \
        "backwards has a white one as long before.  With 0.001 N the steps are %.0e long.  To hold it still: %s N" % (
            1 / root, 1 / root, fall, two([fall * c for c in CLK]), 1 / far[2], two(force))


# ---------------------------------------------------------------------------------- inside: what the shared part does
def s7(mut=False):
    """inside a hole of E with w N shared: narrowest place, depth, what the far side weighs (Einstein, moment of rest)"""
    ok, out = True, []
    for w in (0, 1e-3, 1 / 8, 0.5, 1 / math.sqrt(2), 0.9, 1):
        a = w ** (1 / 3)
        for rs in (1.0, 1.3):                                                       # where the unshared stuff rests
            num = quad(lambda x: 2 * (a + x * x) / math.sqrt((a + x * x) ** 2 - a * a) * x if x else math.sqrt(2 * a),
                       0, math.sqrt(rs - a))[0] if rs > a else 0.0
            ok = ok and near(num + 1, math.sqrt(rs**2 - a * a) + 1, 1e-6)
        depth = math.sqrt(1 - a * a)
        stuff = 2 * depth                                                           # its energy by scales beside it
        back = a * a + stuff * depth - stuff**2 / 4                                 # its weight from afar, both added
        ok = ok and near(back, 1 if not mut else a, 1e-9)
        out.append((w, a, depth, a * a, stuff))
        if w in (0, 1 / 8, 0.5, 1):
            row("%g N shared: narrowest place inside" % w, a * RH[0], a * RH[1], "m", "READ rule; exact shape")
            row("  its depth behind our face, at least", depth * RH[0], depth * RH[1], "m", "exact")
            row("  what the side beyond weighs, if only it is shared", a * a, a * a, "E", "exact")
    return ok, "w: width, depth (r), far side's weight, the unshared stuff's own energy (E): " + "; ".join(
        "%.3g: %.2f, %.2f, %.2f, %.2f" % o for o in out)


def s8(mut=False):
    """both planes on one hole: how much its two halves can share"""
    q = 8
    v = np.zeros((2,) * q)
    for bits in np.ndindex(*(2,) * (q // 2)):                                       # four full pairs in a room of eight
        v[tuple(bits) + tuple(bits)] = 1
    v = v.reshape(2 ** (q // 2), -1) / np.linalg.norm(v)
    s = np.linalg.svd(v, compute_uv=False) ** 2
    across = float(-(s * np.log2(s)).sum())
    rng = np.random.default_rng(8)
    worst = 0.0
    for _ in range(50):
        m = rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16))
        p = np.linalg.svd(m / np.linalg.norm(m), compute_uv=False) ** 2
        worst = max(worst, float(-(p * np.log2(p)).sum()))
    room = 2 if not mut else 1
    wide, dear = room ** (1 / 3), room ** (2 / 3)
    ok = near(across, q / 2) and worst <= q / 2 and near(wide, 1.26, 1e-3) and near(dear, 1.587, 1e-3)
    row("one hole of E: most that its two halves share", 0.5, 0.5, "N", "exact, on the room")
    row("one hole whose halves share all N: radius", wide * RH[0], wide * RH[1], "m", "exact, on the room")
    row("  its weight", dear * EJ[0], dear * EJ[1], "J", "exact, on the room")
    return ok, "four pairs in a room of eight: across the middle %.0f, with outside 0; so at most N/2.  All N across " \
        "the middle: %.2f r, %.2f E.  Two holes with N each and two outsides: 2 E" % (across, wide, dear)


def s9(mut=False):
    """what of the hold is the sharing's: from which w on, and how much"""
    f = lambda x: x ** (2 / 3) + (1 - x) ** (2 / 3)
    half = f(0.5) ** -1.5
    part = {w: brentq(lambda x: w ** (2 / 3) * f(x) - 1, 1e-15, 0.5) for w in (0.75, 0.9, 0.99)}
    e = 2 / 3 if not mut else 1.0
    h = 1e-6
    pull = ((1 + h) ** (3 * e) - (1 - h) ** (3 * e)) / (2 * h)                      # E goes as size squared
    ok = near(half, 1 / math.sqrt(2)) and near(pull, 2, 1e-6) and part[0.75] > part[0.9] > part[0.99]
    split = [(f(0.5) - 1) * x for x in EJ]
    press = [2 * a / b for a, b in zip(EJ, RH)]
    row("the sharing forbids halves from w =", half, half, "N", "exact, on the room")
    row("all shared: price of parting into halves", split[0], split[1], "J", "exact, on the room")
    row("all shared: inward press that the count bears", press[0], press[1], "N", "exact, on the room")
    row("  sideways; between planes; along the edge at n", 0, 0, "N", "exact")
    row("  known law shuts a white edge after, shared or not", 44 * CLK[0], 48 * CLK[1], "s", "READ")
    for w in (0.25, 0.5, 0.75):
        row("%g N shared: may still shrink by" % w, (1 - w ** (2 / 3)) * EJ[0], (1 - w ** (2 / 3)) * EJ[1], "J",
            "exact, on the room")
    return ok, "halves barred from w = %.4f; the largest part that may still come off: %s; price of halves at w = 1 " \
        "%s J; press borne only at w = 1: %s N" % (half, ", ".join("%g: %.2g" % p for p in part.items()), two(split),
                                                two(press))


# --------------------------------------------------------------------------------------------------- the trip in time
def s10(mut=False):
    """the lanes' law: fill at fixed size, or grow full all along; empty full all along (S0 over lanes, in clocks)"""
    th = lambda x: 1 / (2 * PI * x ** (1 / 3))                                 # heat of a hole that has room for x N
    bits, joule = lambda T: PI * T / 6, lambda T: PI * T * T / 12                   # for each lane and clock
    e = 3 / (4 * PI)                                                                # E for each nat of S0
    out_planes = 2 if not mut else 1
    a = math.sqrt(2) * th(1)                                                        # stream that replaces the glow
    write = 1 / bits(a)
    feed, glow = joule(a) * write / e, out_planes * joule(th(1)) * write / e
    b = 1 + math.sqrt(3)                                                            # heat of a stream that keeps it full
    grow = solve_ivp(lambda x, u: [1 / bits(b * th(x)), joule(b * th(x)) / bits(b * th(x)),
                                   2 * joule(th(x)) / bits(b * th(x))], (1e-12, 1), [0, 0, 0], rtol=1e-10, atol=1e-14)
    tg, eg, gg = grow.y[:, -1]
    n = lambda x: 2 / 3 * e * x ** (-1 / 3)                                         # price of one more nat of room
    leave = solve_ivp(lambda x, u: [1 / (PI * th(x) / 3)], (1e-12, 1), [0], rtol=1e-10, atol=1e-14,
                      dense_output=True)                              # a stream twice as warm: energy = T_H a nat
    tl = leave.y[0, -1]
    own = PI / 12 * 4 * th(1) ** 2 / (PI * 2 * th(1) / 6)                           # energy a nat in that stream
    curve = max(abs(leave.sol(x)[0] / tl - x ** (4 / 3)) for x in (0.1, 0.4, 0.8))
    ok = near(write, math.sqrt(72)) and near(feed, glow) and near(feed, 0.4714, 1e-3) and near(tl, 4.5, 1e-6)
    ok = ok and near(tg, 4.5 * 2 / b, 1e-6) and near(eg / e, b / 2, 1e-6) and near(eg / e - gg / e, 1, 1e-6)
    ok = ok and near(own, th(1)) and near(n(1), th(1)) and curve < 1e-6
    sec = lambda k: [[k * S0 / (x * q) * c for x in p] for p, q, c in zip(LINES, KINDS, CLK)]
    for name, k in (("write at fixed size", write), ("write that grows from nought", tg), ("leaving", tl)):
        v = sec(k)
        row(name + ", quickest line count", v[0][0], v[1][0], "s", "exact on the lanes' law")
        row(name + ", half as many lines", v[0][1], v[1][1], "s", "exact on the lanes' law")
    row("write at fixed size: comes in and glows out beside E", feed, glow, "E", "exact on the lanes' law")
    row("write that grows: all that comes in", eg / e, eg / e, "E", "exact on the lanes' law")
    show = lambda k: "; ".join("%.2g to %.2g" % tuple(p) for p in sec(k))
    return ok, "fixed size %.3f S0/lanes, %s s, %.3f E in and out, %.2f N of glow; growing full all along %.3f, %s s, " \
        "%.3f E in, %.3f out, %.2f N of glow; leaving %.3f, %s s, and shared part = (1 - t)^(3/4)" % (
            write, show(write), feed, 2 * math.sqrt(0.5), tg, show(tg), eg / e, gg / e, 2 / b, tl, show(tl))


def s11(mut=False):
    """the leap: sharing, way and full size at one go, out of a strong pull; and the least time to share N bits"""
    force = [PI * e * e / (HB * CL * S0) for e in EJ]
    in_er = [f * r / e for f, r, e in zip(force, RH, EJ)]
    turn = PI / 4 if not mut else PI
    quick = [turn * HB * N / e / c for e, c in zip(EJ, CLK)]                        # all pairs at once, E among them
    second = turn * HB * N
    ok = near(in_er[0], 0.75, 5e-3) and near(in_er[1], 0.75, 5e-3) and 4 < quick[0] < 5.5
    tesla = [f / k for f, k in zip(force, (3.2, 0.12))]
    row("the leap: pull at which it isn't rare", force[0], force[1], "N", "estimate")
    row("  as a field along the poles", tesla[0], tesla[1], "T", "estimate")
    row("  what the pull has to pay, both holes", 2 * EJ[0], 2 * EJ[1], "J", "exact")
    row("least time to share N bits, with E at hand", quick[0] * CLK[0], quick[1] * CLK[1], "s", "estimate")
    row("energy at work to share N bits in a second", second, second, "J", "estimate")
    return ok, "pull %s N = %.2f E/r, %s T, over %.1f r; pays 2 E.  Least time to share N with E: %.1f clocks; in one " \
        "second %.0e J at work" % (two(force), in_er[0], two(tesla), 2 / in_er[0], quick[0], second)


# -------------------------------------------------------------------------------------- here and there at once (860)
def h2(p):
    return 0.0 if p in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def s12(mut=False):
    """two states of one energy: how much sharing is in 'here or there', and what makes 'there' all but sure"""
    v = lambda p: np.array([[0, math.sqrt(p)], [math.sqrt(1 - p), 0]])              # one thing: there, or here
    ok, out = True, []
    for p in (0.5, 0.9, 0.99, 0.999, 1 - 1e-6):
        s = np.linalg.svd(v(p), compute_uv=False) ** 2
        bits = float(-(s[s > 0] * np.log2(s[s > 0])).sum())
        ok = ok and near(bits, h2(p) if not mut else p, 1e-6)
        out.append((p, bits))
        row("'n is here' with chance %g: shared by here-or-there" % p, bits, bits, "bit", "exact")
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    one = [np.eye(2), x, z, x @ z]
    kets = [np.kron(a, b).reshape(-1) / 2 for a in one for b in one]                # two pairs, each fully shared
    gram = np.abs(np.array(kets) @ np.array(kets).T)
    ok = ok and np.allclose(gram, np.eye(16)) and max(b for _, b in out) <= 1 + 1e-12
    row("fully shared states of N pairs: log10 of their number", 2 * N * math.log10(2), 2 * N * math.log10(2), "-",
        "exact")
    return ok, "one thing here or there shares " + ", ".join("%.2g bit at %g" % (b, p) for p, b in out) + ".  Fully " \
        "shared ways for N pairs: 4^N, 10^%.1e; if all are open alike, 'not here' is left with one part in that" % (
            2 * N * math.log10(2))


def s13(mut=False):
    """the two joints, in the simplest logic: what holds, what is open"""
    def verdict(expr, known, things):
        import itertools
        names = [t for t in things if t in expr]
        got = {eval(expr, {}, {**known, **dict(zip(names, v))}) for v in itertools.product((False, True),
                                                                                         repeat=len(names))}
        return "holds" if got == {True} else "clash" if got == {False} else "open"
    ask = ("entangler", "reaches_both", "sharing_used", "room_is_shared", "sharing_opens")
    before = {"shared": 1, "in_hole": 0, "same": True, "into": True, "both_halves_in": False}
    full = {**before, "in_hole": 1 if not mut else 0}
    got = [verdict("entangler and reaches_both", before, ask), verdict("shared == 1 and sharing_used", before, ask),
           verdict("shared == 1", before, ask), verdict("in_hole == 1", before, ask),
           verdict("in_hole == 1 and room_is_shared", full, ask),
           verdict("not (into and both_halves_in) or 2*in_hole <= 1", full, ask),
           verdict("not (into and both_halves_in) or 2*in_hole <= 1", {**full, "both_halves_in": True}, ask)]
    ok = got == ["open", "open", "holds", "clash", "open", "holds", "clash"]
    return ok, "S01.N3 %s; S06.N8 as it stands %s; its first half %s; 'all N within r when it opens' would %s; " \
        "'full at the flip, and room is shared bits' %s; one hole on both planes %s, but if both halves lie in it %s" % (
            tuple(got))


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]


def run(mut):
    bad = 0
    for i, c in enumerate(CHECKS, 1):
        t = time.time()
        try:
            ok, said = c(mut)
        except (ValueError, ZeroDivisionError, OverflowError) as err:
            ok, said = False, "stops: %s" % err
        good = ok != mut
        bad += not good
        print("s%-2d %s  %s%s" % (i, "ok  " if good else "FAIL", "wrong copy caught" if mut and good else
                                  "wrong copy NOT caught" if mut else c.__doc__ + ": " + said,
                                  "" if mut else "  (%.1f s)" % (time.time() - t)))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "wrong copies caught" if mut else "hold"))
    return bad


def tsv():
    ROWS.clear()
    for c in CHECKS:
        c()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "SHARE-873.tsv")
    with open(path, "w", encoding="utf-8") as f:
        f.write("what\tsmallest l\tlargest l\tunit\thow sure\n")
        for a, b, c, d, e in ROWS:
            f.write("%s\t%.4g\t%.4g\t%s\t%s\n" % (a.strip(), b, c, d, e))
    print("%d rows" % len(ROWS))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = ([lambda: run(False)] if "--selftest" in a or not a else []) + (
        [lambda: run(True)] if "--mutants" in a or not a else []) + ([tsv] if "--tsv" in a else [])
    sys.exit(1 if sum(f() for f in todo) else 0)
