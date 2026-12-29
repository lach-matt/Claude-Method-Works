#!/usr/bin/env python3
"""check_near_938.py -- second reader of NEAR-938, STATE-938, MATCH-938 (item 938) and of the answer under item 940.
Page: CHECK-NEAR-938.md.  Own code (numpy, scipy); nothing of the pages' scripts is imported.  k01 to k04 and k09 were
summed by hand before theirs were opened; this code was written after part of NEAR's had been read.
exact:    k01 (the push), k02's times, k05 (which harmonics are left), k07's node, k13 (counts)
computed: k03, k04, k06, k07, k08, k09, k11
estimate: k10, k12, k14
READ:     mean leaks and mass^2 of a lone plane (CHECK-OPEN1-784, from 702); the leaving 0.15 to 0.35 us; ms (EDGE-850);
          reach 2.01 r (834); heavy field from 1.9 TeV on (659); light as cos^2 of the angle (675); the double plane
          (GAP-769, 4);
          0.107 kinds (853); mirror helium law (hep-ph/0008105, eq. 21, 22, p. 9, 10); 5.36 (1807.06209, by WEIGHT-853)
assumed:  thin planes; Einstein's law in the bulk; for k08 that the heavy field runs a circle (889) with a second
wave (769, 4)
Closed here: how a side finds, sorts or reads its partner; procedures that couple two sides.
Run: --selftest, --mutants, --words (old words stand once; the page's form and numbers), or nothing for all three.
"""
import math
import os
import re
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import kve

PI, G, C, HB, EV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
HC, HERE = HB * C, os.path.dirname(os.path.abspath(__file__))
ELL, R = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
L = [e / r for e, r in zip(ELL, R)]
CLK = [r / C for r in R]
S = [3 * C**4 / (8 * PI * G * e * e) for e in ELL]                      # half a plane's push, J/m^3
NEED = [2 * s / e for s, e in zip(S, ELL)]
# our dark energy, J/m^3; widest gap of one hole, r
DARK, TOP = 5.25e-10, 2.01
# the heavy field's thickness at its least mass, m
THICK = HC / (1.9e12 * EV)
N = {}


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def put(key, v, f="%.0e"):
    v = v if isinstance(v, (list, tuple)) else [v]
    N[key] = "; ".join((f % x).replace("e-0", "e-").replace("e+0", "e").replace("e+", "e") for x in v)
    return N[key]


# ------------------------------------------------------------------------------------------------ the push and the times
def k01(mut=False):
    """a half plane beside a thin strip: bends in units of 1/l, a (along time) and h (three of space), on both faces.
    Junction: each bend jumps by 1 (half a push); like bulk on both faces: the mean of a + 3 h is nought; strip's h =
    0"""
    # unknowns a_in, a_out, h_out
    M = np.array([[1, -1, 0], [0, 0, -1], [0.5, 0.5, 1.5]], float)
    a_in, a_out, h_out = np.linalg.solve(M, [1, 1 if not mut else 2, 0])
    acc = [a_in * C * C / e for e in ELL]
    fall = [[a_in / 2 * n * n / v for v in L] for n in (44, 64)]
    tenth = [math.sqrt(0.2 * r / a) for r, a in zip(R, acc)]
    put("acc", acc, "%.1e"), put("tenth", tenth), put("f44", fall[0]), put("f64", fall[1])
    return near(a_in, 2, 1e-12) and near(a_out, 1, 1e-12) and near(h_out, -1, 1e-12), (
        "a half plane flies off with %.3f c^2/l, %s m/s^2; a tenth of r in %s s; in 44 to 64 clocks %s to %s r.  "
        "STATE's 3e-5; "
        "4e-8 is half of the last: it took one c^2/l" % (a_in, N["acc"], N["tenth"], N["f44"], N["f64"]))


def k02(mut=False):
    """who must be at the hole, how long; how long two halves that nothing holds stay there"""
    rest = [math.sqrt((TOP - 1.2) * v / 2) for v in L]                  # from rest, 1.2 r apart
    touch = [math.sqrt(TOP * v / 2) for v in L]                         # from touching
    best = [2 * t for t in touch]                                       # thrown at each other, turning at the hole
    # a half plane by itself falls in: pi/(3 sqrt 3) l/c
    lone = [PI / 27**0.5 * v for v in L]
    leave = [(0.15e-6 / CLK[0], 0.15e-3 / CLK[1]), (0.35e-6 / CLK[0], 0.35e-3 / CLK[1])]
    write = [0.31e-6 / CLK[0], 0.33e-3 / CLK[1]]
    if mut:
        leave = [(64, 64), (64, 64)]
    short = [a / b for a, b in zip(leave[0], best)]
    put("rest", rest, "%.1e"), put("touch", touch), put("best", best, "%.1e"), put("lone", lone), put("leave", leave[0])
    put("leave2", leave[1]), put("short", short), put("write", write)
    quick = [44**2 / v for v in L]                                      # as light, 3 to 44 clocks
    put("quick", quick)
    return min(short) > 1e14 and max(quick) < 1e-4, (
        "let alone two halves stay at the hole %s clocks from 1.2 r, %s from touching, %s at the very most; one by "
        "itself "
        "lasts %s.  The leaving takes %s to %s: %s times too long.  As light, in 44 clocks, they move %s r" % tuple(
            N[k] for k in ("rest", "touch", "best", "lone", "leave", "leave2", "short", "quick")))


# ------------------------------------------------------------------------------------------------ the dark energy
MEAN = ((0.02, 0.2, 0.5, 0.8, 1.0, 1.2, 1.3), (3.56, 3.51, 3.24, 2.85, 2.64, 2.46, 2.38), (-2.5, -2.51, -2.74, -2.95,
    -2.98, -2.95, -2.92))
UNIT = [HC / (16 * PI**2 * e**4) for e in ELL]


def lone(A, b=None):
    """a lone plane's height in hbar c/(16 pi^2 l^4): six copies, three a face"""
    b, m2 = (b if b else float(np.interp(A, MEAN[0], MEAN[1]))), float(np.interp(A, MEAN[0], MEAN[2]))
    nu = math.sqrt(4 + m2)

    def f(w):
        p = math.exp(w)
        x = A / ((p * kve(abs(nu - 1), p) / kve(nu, p) + nu - 2 if p < 300 else p - 1.5) + b)
        y = x**3 / 4 / (1 - 0.75 * x * x)
        return -p**4 * math.log1p(-y * y)
    return quad(f, math.log(1e-4), math.log(3e3), limit=400, epsabs=0, epsrel=1e-7)[0]


def like(A, m):
    """end less end of a wave, for like leaks: three copies shut in; times (l/gap)^2"""
    v = lambda t: sum((m + A * math.cos(t + 2 * PI * j / 3)) ** 2 * math.log(m + A * math.cos(t + 2 * PI * j / 3))
        for j in range(3))
    return abs(v(0) - v(PI))


def k03(mut=False):
    fit = brentq(lambda A: lone(A) * UNIT[0] - DARK, 1e-3, 1e-2)
    out = {}
    for g in (1.6, 8.4):
        w = [(e / g / r) ** 2 for e, r in zip(ELL, R)]
        own = like(fit, 3.56 - 1.5) * w[0] * UNIT[0]
        out[g] = own / DARK if not mut else like(1.0, 1.14) * w[0] / lone(1.0), like(1.0, 1.14) * w[1] / lone(1.0), own
    old = like(1.0, 1.14) * (ELL[0] / 1.6 / R[0]) ** 2 / lone(1.0)
    k03.own, k03.fit = out[1.6][2], fit
    put("bill16", out[1.6][:2]), put("bill84", out[8.4][:2]), put("old", old), put("fit", fit, "%.3f")
    return out[1.6][0] > 1e25 and near(out[1.6][1], 2.3e23, 0.05), (
        "with the swing that gives the dark energy we see at the smallest l, %.4f, a like plane 1.6 r off is %s times "
        "too much, "
        "at 8.4 r %s (second figures at a swing of one, over a lone plane's).  The %s of 834 is that second kind of "
        "figure "
        "too: MATCH is right, and NEAR has to follow" % (fit, N["bill16"], N["bill84"], N["old"]))


def k04(mut=False):
    """the light field's turn in one write: slope 3 V/2 over its reach squared, one Planck unit"""
    reach2 = C**4 / (8 * PI * G)
    turn = lambda V, T: 0.75 * V * (C * T) ** 2 / reach2
    one = [like(1.0, 1.14) * (e / 1.6 / r) ** 2 * u for e, r, u in zip(ELL, R, UNIT)]
    if not mut:
        own = turn(k03.own, 0.5e-6)
    else:
        own = turn(one[0], 0.5e-6)
    big, wrong = turn(one[1], 0.5e-3), turn(one[0], 0.4e-6)
    put("turn", [own, big]), put("turn1", wrong)
    return near(own, 5.9e-23, 0.05) and near(big, 2.7e-20, 0.05), (
        "in 0.5 us; ms the light field turns by %s of a radian, as MATCH has it; NEAR's 1e-15 comes with a swing of one "
        "(%s by this sum), 1e7 times too much at the smallest l" % (N["turn"], N["turn1"]))


def ripple(outer, strip, D, m=1.3):
    """V over a turn of the light field; copies z_k: outer = [(plane, swing)], strip = (swing ours, swing theirs) or
    None"""
    q, w = np.polynomial.legendre.leggauss(60)
    q, w = (q + 1) * 10 / D / 2, w * 10 / D / 2
    th = 2 * PI * np.arange(24) / 24
    V = np.zeros(24)
    for i, t in enumerate(th):
        for j in range(3):
            z = math.cos(t + 2 * PI * j / 3)
            v = sum(np.log((q + m + s * z) / (q + m)) for s in outer)
            if strip:
                a, b = m + strip[0] * z, m + strip[1] * z
                n = -np.expm1(-2 * q * D)
                v = v + np.log(((q + a) * (q + b) - (q - a) * (q - b) * (1 - n)) / ((q + m) ** 2 - (q - m) ** 2 * (1
                    - n)))
            V[i] += float((w * q**3 * v).sum())
    F = np.abs(np.fft.rfft(V)) / 24
    return F[3], F[6]


def k05(mut=False):
    """MATCH's law and no gap: which harmonics of a turn are left.  Outer copies swing against the shut-in ones"""
    A = 0.6
    alike = ripple((A, A), (-A, -A), 0.05)
    turned = ripple((A, -A), (-A, A), 0.05)
    slope = ripple((0.4, -0.4), (-A, A), 0.05)                          # our own two sides unlike (847)
    # one plane, no strip: the swings of all sets on it add up on each face
    one = lambda s: ripple((s, -s), None, 0.05)
    none, two = one(A - A if not mut else 2 * A), one(2 * 0.05)
    grow = lone(2 * k03.fit, 3.56) / lone(k03.fit, 3.56)
    put("two_sets", grow, "%.0f")
    ok = alike[0] > 1e3 * max(turned[0],
        1e-15) and slope[0] < 1e-9 * alike[0] and none[0] == none[1] == 0 and two[0] < 1e-9
    return ok, ("like leaks leave three waves a turn (%.0e), turned ones %.0e, also if our own sides are unlike.  On "
                "ONE plane two "
                "sets never leave three; two alike give %s times our dark energy at the same swing, two turned none "
                "at all" % (
                    alike[0], turned[0], N["two_sets"]))


# ------------------------------------------------------------------------------------------------ no gap: lines and
# light
def draw(P):
    """a hole set off our whole plane by a little: a ripple e(x) of the plane round the hole, lines P; force back, s
    r^2 a radius"""
    q, f = (lambda x: x**4 + P * P), (lambda x: 1 - 1 / x**2)
    e1, x0, far = -1 / q(1.0), 1 + 1e-6, 4000.0
    u = solve_ivp(lambda x, u: [u[1] / (math.sqrt(q(x)) * f(x) * x * x), -2 * x**4 / math.sqrt(q(x)) * u[0]], (x0, far),
                  [1 + e1 * 1e-6, math.sqrt(q(x0)) * f(x0) * x0 * x0 * e1], rtol=1e-10, atol=1e-14).y[:, -1]
    slope = u[1] / (math.sqrt(q(far)) * f(far) * far * far)
    B = -(u[0] + far * slope) * far * far
    return -8 * PI * B / (far * u[0] - B / far)


def k06(mut=False):
    h = [draw(P) for P in (0.7, 1.0, 1.35, 0.1)]
    # one light: in at a ring and out at the same ring
    net = draw(0.7 - 0.7 if not mut else 0.7 + 0.7)
    left = [0.7 / b for b in (1.4, 2.1, 2.9)]                           # E goes as r^2, the lines' crowding as P/r^2
    put("hold", h[:3], "%.1f"), put("tear", [left[1], left[0]], "%.1f")
    return near(h[0], 3.7, 0.02) and near(h[2], 8.9, 0.02) and abs(net) < 1e-3, (
        "on one plane, two lights: %s s c^2 for lines 0.7, 1.0, 1.35 (NEAR's 4 to 9 and STATE's 2.9 to 8.9 stand), "
        "0.1 gives %.2f. "
        "One light only: in and out at one ring leave no line, and no hold (%.0e).  As the hole empties, 0.7 of lines "
        "start to "
        "tear with %s of E inside" % (N["hold"], h[3], net, N["tear"]))


def second(f, D, n):
    """the second lowest wave of light held with weight f(y): (f A')' = -m^2 f A"""
    y = np.linspace(-D / 2 - 14, D / 2 + 14, n)
    d = y[1] - y[0]
    w, m = f(y), f((y[1:] + y[:-1]) / 2)
    return max(eigh_tridiagonal((np.r_[0, m] + np.r_[m, 0]) / d / d / w, -m / d / d / np.sqrt(w[1:] * w[:-1]),
        select="i",
                                select_range=(1, 1))[0][0], 0)


def k07(mut=False):
    """675's light on two planes: strength as cos^2 of the angle.  A plane that turns back: cos u stays over nought
    between
    them; one that turns on: it passes nought"""
    s = lambda y: 1 / np.cosh(y)
    back = lambda D: (lambda y: (s(y - D / 2) + s(y + D / 2)) ** 2)
    on = lambda D: (lambda y: (s(y - D / 2) - s(y + D / 2)) ** 2 + 1e-300)
    m = [math.sqrt(second(back(D), D, 30001)) * math.exp(D / 2) for D in (8, 12)]
    # what a wave has to get over between two planes 12 t apart
    way = lambda f, d: 2 * quad(lambda y: 1 / f(y), d, 6, limit=400)[0]
    turn = on if not mut else back
    node = [way(turn(12), d) * d for d in (1e-2, 1e-3, 1e-4)]                   # one over the distance: endless
    whole = [way(back(12), d) for d in (1e-3, 1e-5)]
    c = 1 / m[1]
    gaps = [2 * THICK * math.log(reach / c / THICK) for reach in (1e11, 1e26)]
    put("t_need", [g / THICK for g in gaps], "%.0f"), put("gap_need", gaps, "%.1e")
    put("gap_r", [gaps[0] / R[0], gaps[1] / R[0]], "%.1f"), put("gap_R", [gaps[0] / R[1], gaps[1] / R[1]], "%.2f")
    ok = near(m[0], m[1], 0.02) and near(m[1], math.sqrt(8), 0.02) and near(node[0], node[2], 0.02) and near(whole[0],
        whole[1], 1e-3)
    return ok, (
        "one plane has one light (the even wave; exact).  A plane that turns back, x(n)'s: the two lights part only "
        "below %.2f t "
        "e^(gap/2t); to keep two out to the Sun's field, or to the sky's edge, takes %s thicknesses, %s m: %s r at "
        "the smallest l, "
        "%s at the largest.  One that turns on, c(n)'s: the strength is nought half-way, so the way across is endless "
        "(as one over "
        "the distance left out), two lights at every gap" % (c, N["t_need"], N["gap_need"], N["gap_r"], N["gap_R"]))


# ------------------------------------------------------------------------------------------------ the holder that 769
# laid aside
def k08(mut=False):
    """heavy field on a circle, V = V0 cos^2 u + d (1 + sin u)/2: rests at -90 and 270 degrees (the bulk) and, d
    higher, at 90 (the
    strip).  Ours is the turn through 0, c(n)'s the turn through 180.  At rest d is the need plus the field's own push"""
    gap, rate = [], []
    for e, s, need in zip(ELL, S, NEED):
        eps = need / (s / 4 / THICK)                                    # d - need = one need
        x = 2 * quad(lambda w: 1 / math.sqrt(math.sin(eps**0.5 * math.sinh(w)) ** 2 + eps * (1 + math.cos(eps**0.5
            * math.sinh(w))) / 2)
                     * eps**0.5 * math.cosh(w), 0, math.asinh(PI / 2 / eps**0.5), limit=400)[0]
        gap.append(x * THICK if not mut else x * THICK * 40)
        assert near(x, math.log(2 * e / THICK), 1e-3)
        rate.append(eps)
    put("gap", gap, "%.1e"), put("gap_in_r", [g / r for g, r in zip(gap, R)], "%.2g"), put("second", rate, "%.0e")
    put("gap_t", [g / THICK for g in gap], "%.0f")
    wave = [math.sqrt(THICK * e) / 2 for e in ELL]                      # rate^2 = 4 (push/its reach)/(need x l)
    put("wave", wave), put("left", [(g / r / TOP) ** 2 for g, r in zip(gap, R)])
    put("grown", [(g / r / TOP) ** 3 for g, r in zip(gap, R)])
    # MATCH's rule: push x 1/reach over pull x 1/reach
    M, m, P = 1 / THICK, 0.0, 1.0
    ok = all(g / r < TOP for g, r in zip(gap, R)) and M * P > m * (1 + P) and max(wave) < 39e-6
    return ok, ("with a second wave %s as high as the first the two turns rest %s thicknesses apart, %s m, %s r: "
                "inside the one "
                "hole's reach.  Steady by MATCH's own rule; the gap's wave reaches %s m, hidden.  Left behind %s E; "
                "both planes are "
                "in a growing hole from %s of the bits on" % (N["second"], N["gap_t"], N["gap"], N["gap_in_r"],
                    N["wave"], N["left"],
                                                              N["grown"]))


# ------------------------------------------------------------------------------------------------ item 940: what a
# sky in our plane weighs
def helium(x4):
    """mass share of helium at four over eq. 21, 22: x4 = the other sky's heat over this one's"""
    k = 1 + x4
    return 2 * math.exp(-200 / 886.7 / k**0.5) / (1 + math.exp(1.29 / 0.8 / k ** (1 / 6)))


def k09(mut=False):
    nu = 7 / 8 * (4 / 11) ** (4 / 3)
    kinds = 1 / nu + 3.044                                              # light and three neutrinos, in kinds
    if mut:
        kinds = 2.86
    young = 10.75 / 1.75
    warm = (0.107 / kinds) ** 0.25
    down = [(v / 2.86) ** 0.25 for v in (0.016, 0.107)]
    stay = [(v / kinds) ** 0.25 for v in (0.016, 0.107)]
    he = helium(1) / helium(0) * 0.245
    put("kinds", kinds, "%.2f"), put("young", young, "%.2f"), put("warm", warm, "%.2f"), put("kelvin", warm * 2.7255,
        "%.2f")
    many = [(0.107 / kinds / n) ** 0.25 for n in (8, 1000)]
    put("many", many, "%.2f"), put("down", down, "%.2f"), put("stay", stay, "%.2f"), put("he_twin", he, "%.2f")
    return near(kinds, 7.45, 1e-3) and near(warm, 0.346, 0.01) and near(down[1], 0.44, 0.01), (
        "a sky as warm as ours weighs %s kinds today, %s when helium was made; under 0.107 it must have under %s of "
        "our warmth, %s K. "
        "SORTING's 0.27 to 0.44 (%s) is for one that goes down the depth, 2.86 kinds; one that stays: %s.  Of 8 or "
        "1,000 neighbours each %s. "
        "Helium with a twin: %s" % (N["kinds"], N["young"], N["warm"], N["kelvin"], N["down"], N["stay"], N["many"],
            N["he_twin"]))


def k10(mut=False):
    """a sky cold enough: mostly helium; how full"""
    y = [helium((1 / x) ** 4 if not mut else x**4) for x in (0.346, 0.16)]
    dark = 5.36
    fell, best = [dark * v for v in (0.02, 0.05)], [dark * v for v in (0.04, 0.08)]
    put("he_cold", y, "%.1f"), put("full", fell, "%.1f"), put("full2", best, "%.1f")
    return y[0] > 0.5 and y[1] > y[0], ("at 0.35 and 0.16 of our warmth their first gas is %s helium by weight; as "
                                        "full as %s of our atoms if "
                                        "it fell together as ours did, %s at best" % (N["he_cold"], N["full"],
                                            N["full2"]))


def k11(mut=False):
    """touching isn't resting: the bulk's push is there at every gap over nought; what a cling as wide as the field
    has to bear"""
    F = lambda D, e, s: 2 * s / e if D > 0 else 0
    even = [F(1e-30, e, s) / F(1e-20, e, s) for e, s in zip(ELL, S)]
    cling = [n * THICK / s for n, s in zip(NEED, S)]
    put("cling", cling)
    return all(near(v, 1 if not mut else 2, 1e-12) for v in even) and max(cling) < 1e-8, (
        "two halves laid on each other are pushed apart as hard as at any gap; a cling of a thickness's reach needs "
        "%s s" % N["cling"])


def k12(mut=False):
    """788's other places on our own plane: a step along a wall"""
    a, half = (9e-27, 8e-25), 0.35 if not mut else 3.5e9
    step = [half * v for v in a]
    put("step", step), put("step_r", [s / r for s, r in zip(step, (R[0], R[1]))])
    strong = math.exp(-2 * 0.3466)
    return max(s / r for s, r in zip(step, R)) < 1e-7 and near(strong, 0.5, 1e-3), (
        "half our gravity lies %s m off along a wall of our own plane, %s r: one hole covers both.  So 'our depth, so "
        "our gravity' "
        "holds at our own place only" % (N["step"], N["step_r"]))


def k13(mut=False):
    """STATE's table counted again, with 740 and 873 strained for (C)"""
    t = os.path.join(HERE, "..", "STATE-938.tsv")
    rows = [l.split("\t") for l in open(t).read().split("\n") if re.match(r"T\d\d\t", l)]
    c = [r[5] for r in rows]
    was = [c.count(k) for k in ("kept", "strained", "broken")]
    now = ["strained" if r[1] in (("740", "873") if not mut else ("740",)) else r[5] for r in rows]
    new = [now.count(k) for k in ("kept", "strained", "broken")]
    f = [[r[6] for r in rows].count(k) for k in ("kept", "strained", "broken")]
    N["C_was"], N["C_now"], N["F_now"] = ("%d, %d, %d" % tuple(v) for v in (was, new, f))
    return was == [14, 4, 0] and new == [12, 6, 0] and f == [12, 5,
        1], "(C) had %s, has %s; (F) has %s" % (N["C_was"], N["C_now"], N["F_now"])


def k14(mut=False):
    """'only then' and the weight: what a sky as warm as ours adds to our sky's growth if it is there for a write only"""
    H, share = 2.2e-18, 9.2e-5
    grow = [share * H * t / 2 for t in (0.5e-6, 0.5e-3)]
    if mut:
        grow = [share * H * 4.3e17 / 2] * 2
    put("grow", grow)
    return max(grow) < 1e-20, "there for a write only, it would change our sky's size by %s of itself: nothing" % N[
        "grow"]


CHECKS = [(n, f) for n, f in sorted(globals().items()) if re.fullmatch(r"k\d\d", n)]


def run(mut, quiet=False):
    good, t0 = 0, time.time()
    k03(False), k01(False)
    for n, f in CHECKS:
        t = time.time()
        try:
            ok, say = f(mut)
        except AssertionError:
            ok, say = False, "a sum inside failed"
        hit = bool(ok) != mut
        good += hit
        if not quiet:
            print(n, ("caught" if hit else "MISSED") if mut else ("ok" if hit else "BAD"),
                "(%.1f s)" % (time.time() - t), "" if mut else say)
    if not quiet:
        print("%d of %d %s, %.0f s" % (good, len(CHECKS), "broken copies caught" if mut else "checks pass",
            time.time() - t0))
    return good == len(CHECKS)


def words():
    """old words stand once in their pages; the page's form; numbers that the page takes from here"""
    run(False, True)
    page = open(os.path.join(HERE, "..", "CHECK-NEAR-938.md")).read()
    flat, bad, n, new = (lambda s: re.sub(r"\s+", " ", s)), [], 0, {}
    for row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", page, re.M):
        text = flat(open(os.path.join(HERE, "..", row[0])).read())
        for old, neu in re.findall(r"«(.*?)» → «(.*?)»", row[1]):
            n += 1
            old = old.replace("\\|", "|")
            if text.count(flat(old)) > 1:
                bad.append((row[0], text.count(flat(old)), old[:60]))
            new.setdefault(row[0], text)
            new[row[0]] = new[row[0]].replace(flat(old), neu.replace("\\|", "|"))
    lines = page.split("\n")
    long = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    form = lambda t: len(re.sub(r"[*`]", "", t.split("**For M, in plain words.**")[-1]).split())
    print("%d pairs of old and new, not standing once: %s" % (n, bad))
    print("lines %d, too long %s, For M %d words" % (len(lines) - (lines[-1] == ""), long, form(page)))
    for k, t in new.items():
        if "For M, in plain words.**" in t and k.endswith("938.md"):
            print("  with the new words", k, "For M has", form(t), "words")
    said = {"old": "5e17", "warm": "0.35 of our warmth", "leave": "5e18; 2e20 clocks and more", "f44": "2e-5; 4e-8 to "
        "5e-5; 8e-8", "f64": "under 5e-5; 8e-8 r",
            "t_need": "140 to 210", "gap_r": "1.7 to 2.6", "gap_R": "0.07 to 0.10", "down": "0.27 to 0.44",
                "he_cold": "6 to 8 parts in 10",
            "full": "0.1 to 0.3", "full2": "0.4 at best", "grow": "5e-26", "many": "0.21 for each of eight, 0.06",
                "hold": "3.7; 6.2; 8.9 s c²",
            "gap_t": "23; 33 t", "gap_in_r": "0.28; 0.016 r", "kelvin": "0.94 K", "he_twin": "0.30, not",
                "C_now": "12, 6, 0", "lone": "5e7; 3e10"}
    text, miss = flat(page), []
    for k, v in N.items():
        if said.get(k, v) not in text:
            miss.append((k, v))
    print("numbers from here: %d, on the page %d; only in the script: %s" % (len(N), len(N) - len(miss), miss))
    lost = [k for k in said if said[k] not in text]
    print("said on the page and not found:", lost)
    bad += lost
    return not bad and not long and len(lines) <= 175 and form(page) <= 150


if __name__ == "__main__":
    a, ok = sys.argv[1:], True
    if not a or "--selftest" in a:
        ok &= run(False)
    if not a or "--mutants" in a:
        ok &= run(True)
    if not a or "--words" in a:
        ok &= words()
    sys.exit(0 if ok else 1)
