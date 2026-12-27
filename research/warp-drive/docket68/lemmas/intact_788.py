#!/usr/bin/env python3
"""intact_788.py -- item 788, "the README must complete the journey intact".  The page is INTACT-788.md.

Units: a = r_h = 1, hbar = c = 1, a clock = a/c; a pull counts in half pushes s x a^2.  Pairs: smallest, largest l.
  exact:    J1 (what is kept when a wave is split in two and joined again), J4 (counts on two small codes), J3's limits
            for lost light, J2's wave that is nought in the middle, J13's turn, J10's law of the window, J15 (many
            grains, each lost by itself).
  computed: J2 (a field that is one number run through the neck of LACK-769, own code), J3 (bits past the hill, with
            just E), J8, J9 (the README aimed aside; the width moved), J11, J12 (debts counted again from LOGIC.json).
  estimate: J5 (light on light), J6 (someone who sends), J7 (kicks, blur), J10's rest mass, J14 (strays, air).
  read:     r_h 8.49e-18, 2.135e-16 m; N = 2.5e28 bits, E = 3 N ln2/(4 pi); 1.4e9, 5.4e7 lines at b = 1; 6.94e28 lanes x
            clocks for E (CHECK-772, F3); turned far out 1e-5, 3e-4 (F5); the neck's rim, 10.98 (b - 1)^3 s a^3
            (CHECK-769, K3); B* l = 4.26e18 T m for half a pair (OPEN-FIELDS-784, T1); 3.7e-35 m^2 for light to
            hadrons (OPEN-LIGHT-761); the street's 1.07 and 0.98 of its length for a colour 10 in 100 less
            and more (CHECK-776, 1).
  recalled: the limits 1 - p, 1 - 2p for light that is lost, and 0.1893, 1/4 for light that is spoilt (their extracts
            were seen in a search, the papers weren't opened); pairs made by light on light; air.
  assumed:  what is hit, hits blindly; the README's carrier meets light as light does; a sky like ours over there.
Nothing here says how anything is read at position n.
Run: python3 intact_788.py [--selftest | --mutants]      (each under a minute; numpy, scipy)
"""
import itertools
import json
import math
import os
import re
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.special import spherical_jn, spherical_yn

REC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PI, C, HC, KB = math.pi, 2.99792458e8, 3.16152677e-26, 1.380649e-23
GEV, H = 1.602177e-10, 6.62607015e-34
NLN = 2.5e28 * math.log(2)
E0 = 3 / (4 * PI) * NLN                                                          # E in hbar c/r_h
RH, ELL = (8.49e-18, 2.135e-16), (0.667e-9, 10.607e-6)
UNIT, CLK = [HC / r / GEV for r in RH], [r / C for r in RH]                      # GeV; seconds
SA3 = [E0 * r / l / PI ** 2 for r, l in zip(RH, ELL)]                            # half push x a^3, in 1/a
LINES, LANE, K1, SHORT, LONG = (1.4e9, 5.4e7), 6.94e28, 1.03, 3.7e25, 9.3e28
MUT = None


# ---- a field that is one number, through the neck ---------------------------------------------------------------------
def halves(w, b, l=0, far=80.0):
    """what comes back, for the wave that is alike on both sheets and for the one that turns its sign at the waist"""
    def rhs(t, y):
        r = 1 + t * t
        d = 2 * math.sqrt((r ** 4 + b * b) / ((r + 1) * (r * r + 1)))
        q = d * (2 * r * r * (1 + b * b) / (r ** 4 + b * b) ** 2 + l * (l + 1) / r ** 2 - w * w)
        return [d * y[1], q * y[0], d * y[3], q * y[2]]
    y = solve_ivp(rhs, (0, math.sqrt(far - 1)), [1, 0, 0, 1], rtol=1e-8, atol=1e-10).y[:, -1]
    z = w * far
    j, n, dj, dn = (f(l, z, d) for d in (False, True) for f in (spherical_jn, spherical_yn))
    o, do = z * (j + 1j * n), w * ((j + 1j * n) + z * (dj + 1j * dn))
    return [(o.conjugate() * dp - p * do.conjugate()) / (p * do - o * dp) for p, dp in ((y[0], y[1]), (y[2], y[3]))]


def over(w, b=1.25, l=0):
    s = halves(w, b, l)
    return abs(s[0] - s[1]) ** 2 / 4


GRID, _T = np.r_[np.linspace(0.05, 2.0, 40), 2.4], None


def tee(w):
    """share over at b = 1.25, drawn through 41 colours; as w^2 below the first, all above the last"""
    global _T
    if _T is None:
        _T = PchipInterpolator(GRID, [min(over(v), 1.0) for v in GRID])
    w = np.asarray(w, float)
    t = np.where(w < GRID[0], _T(GRID[0]) * (w / GRID[0]) ** 2, _T(np.clip(w, GRID[0], GRID[-1])))
    return np.where(w > GRID[-1], 1.0, t)


def j1():
    """R1 on the neck: 'over' and 'home' are two halves of one whole.  Keep both, or lose one"""
    t = tee(K1).item()
    U = np.array([[math.sqrt(t), 1j * math.sqrt(1 - t)], [1j * math.sqrt(1 - t), math.sqrt(t)]])
    rng = np.random.default_rng(788)
    v = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    out = U @ v
    if MUT == "J1":
        out[1] = 0                                                               # what came home is thrown away
    back = np.abs(U.conj().T @ out - v).max()
    n, goes = E0 / K1, []
    for left in (1e-2, 1e-9 / n):
        goes.append(math.ceil(math.log(left) / math.log(1 - t)))
    A = [1 - t, (1 - t) ** 2, (1 - t) ** 3]
    ok = back < 1e-14 and abs(t - 0.826) < 0.004 and goes == [3, 49]
    return ok, "joined again, what went over and what came home give the start back to %.0e; %.0f in 100 stay behind " \
        "after one go, %.1f after two, %.2f after three; after %d goes not one grain of %.0e is " \
        "left, but for a chance " \
        "of 1e-9" % (back, *(100 * x for x in A), goes[1], n)


def j2():
    r = [over(K1, b) for b in (1.0, 1.25, 1.4)]
    blue = over(1.5 * K1, 1.25)
    s = halves(K1, 1.25)
    if MUT == "J2":
        s = [s[0], s[0] * 0.5]
    forced = 1 - abs(s[1]) ** 2                                                  # nought at the waist by force
    w = np.linspace(0.8, 1.3, 200)
    t = tee(w)
    red = [(w * t).sum() / t.sum(), (w * (1 - t)).sum() / (1 - t).sum()]
    ok = abs(r[0] - 0.737) < 0.005 and abs(r[1] - 0.826) < 0.004 and abs(r[2] - 0.879) < 0.004 and blue > 0.99
    ok = ok and abs(forced) < 1e-5 and red[0] > red[1] and over(K1, 1.25, 1) < 0.02
    return ok, "one-number field over at the README's colour %.0f, %.0f, %.0f in 100 (b = 1, 1.25, 1.4), %.1f half as " \
        "blue again, %.1f with one lobe; a wave that has to be nought at the waist: %.0e; sent " \
        "evenly from 0.8 to 1.3, " \
        "what goes over has a mean colour of %.2f, what comes home %.2f" % (
            *(100 * v for v in r), 100 * blue, 100 * over(K1, 1.25, 1), abs(forced), *red)


# ---- bits past the hill -----------------------------------------------------------------------------------------------
W = np.r_[np.linspace(0.002, 2.4, 500), np.linspace(2.42, 32, 500)]


def g(n):
    return (n + 1) * np.log1p(n) - n * np.log(np.maximum(n, 1e-300))


def book(beta, kind):
    """(energy sent, energy over, nats) a clock on one track, for the best light at a given heat.  Unsettled and sent
    again: half of g(sent) + g(over) - g(home), what a way can do if what misses stays with the sender; kind is then
    how much of the price is laid on what is sent, the rest on what goes over"""
    t = np.minimum(tee(W), 1 - 1e-15)
    if kind == "settled":
        m = 1 / np.expm1(np.minimum(beta * W / t, 600))
        n, s = m / t, g(m)
    elif kind != "unsettled":
        r, lo, hi = 1 - t, np.full_like(W, -60.0), np.full_like(W, 40.0)
        lg = lambda L: np.log1p(np.exp(-L))
        for _ in range(60):
            m = (lo + hi) / 2
            up = lg(m) + t * lg(m + np.log(t)) - r * lg(m + np.log(r)) > 2 * beta * W * (kind + (1 - kind) * t)
            lo, hi = np.where(up, m, lo), np.where(up, hi, m)
        n = np.where(lo > -59, np.exp(lo), 0)
        s = (g(n) + g(t * n) - g(r * n)) / 2
    else:                                                                        # one go, nothing sent again
        n = np.zeros_like(W)
        for i in np.nonzero(t > 0.5)[0]:
            x, r = t[i], 1 - t[i]
            f = lambda L: x * np.log1p(np.exp(-L) / x) - r * np.log1p(np.exp(-L) / r) - beta * W[i]
            if f(-40.0) > 0:
                n[i] = math.exp(brentq(f, -40, 40)) if f(40.0) < 0 else 0
        s = g(t * n) - g((1 - t) * n)
    return [np.trapezoid(q, W) / (2 * PI) for q in (n * W, n * W * t, s)]


def clocks(kind, which):
    f = lambda z: (lambda r: r[which] / r[2] - E0 / NLN)(book(math.exp(z), kind))
    r = book(math.exp(brentq(f, math.log(1.8), math.log(6), xtol=1e-5)), kind)
    return NLN / r[2], r[0] / r[1]


def j3():
    free = 3 * NLN ** 2 / (PI * E0)                                              # no hill: S^2 = pi W T/3
    b = brentq(lambda z: book(math.exp(z), "settled")[0] * LONG - E0, 0, 1.5)
    part = book(math.exp(b), "settled")[2] * LONG / NLN
    (one, _), (quiet, _), (more, x1), (again, x2), (hard, x3) = (clocks(*q) for q in (
        ("settled", 0), ("unsettled", 0), ("settled", 1), (1.0, 1), (0.1, 1)))
    if MUT == "J3":
        one, quiet = quiet, one
    ok = abs(part - 0.52) < 0.01 and abs(free / 6.93e28 - 1) < 0.01 and free < hard < more < again < one < quiet

    def say(v):
        return "%.1e (%.0f h, %.0f d)" % (v, v * CLK[0] / 3600, v * CLK[1] / 86400)
    return ok, "bits past the hill in the longest write %.0f in 100 (LACK-769: 52); all of them with just E on one " \
        "track: no hill %.1e clocks; one go: settled %s, unsettled %s; what comes home sent again, E over: settled %s " \
        "with %.1f E sent in all, unsettled %s with %.1f, %s with %.1f" % (
            100 * part, free, say(one), say(quiet), say(more), x1, say(again), x2, say(hard), x3)


# ---- codes ------------------------------------------------------------------------------------------------------------
PAULI = {"I": np.eye(2), "X": np.array([[0, 1], [1, 0]]), "Y": np.array([[0, -1j], [1j, 0]]), "Z": np.diag([1, -1])}


def op(word):
    m = np.eye(1)
    for c in word:
        m = np.kron(m, PAULI[c])
    return m


def known(stab, n):
    """how many bits of sharing with the README are over when m of the n pieces are over (2 for each unit it holds)"""
    P = np.eye(2 ** n, dtype=complex)
    for w in stab:
        P = P @ (np.eye(2 ** n) + op(w)) / 2
    v, u = np.linalg.eigh(P)
    B = u[:, v > 0.5]
    k = B.shape[1]
    psi = (B / math.sqrt(k)).reshape([2] * n + [k])                              # the pieces, and what the README is

    def ent(keep):
        rest = [i for i in range(n + 1) if i not in keep]
        m = np.transpose(psi, list(keep) + rest).reshape(int(np.prod([psi.shape[i] for i in keep] or [1])), -1)
        p = np.linalg.svd(m, compute_uv=False) ** 2
        p = p[p > 1e-14]
        return float(-(p * np.log2(p)).sum())
    out = []
    for m in range(n + 1):
        q = {round(ent([n]) + ent(s) - ent(list(s) + [n]), 6) for s in itertools.combinations(range(n), m)}
        out.append(q.pop() if len(q) == 1 else tuple(sorted(q)))
    return out


def ent2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def j4():
    five = known(["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"] if MUT != "J4" else ["ZZIII", "IZZII", "IIZZI", "IIIZZ"], 5)
    four = known(["XXXX", "ZZZZ"], 4)
    gone = {p: (1 / (1 - p), 1 / (1 - 2 * p) if p < 0.5 else math.inf) for p in (1e-4, 8e-3, 0.01, 0.17, 0.4)}
    spoilt = {p: (1 / (1 - ent2(p / 2)), 1 / (1 - ent2(3 * p / 4) - 3 * p / 4 * math.log2(3)))
              for p in (1e-4, 8e-3, 0.17)}
    edge = brentq(lambda q: 1 - ent2(q) - q * math.log2(3), 0.1, 0.3) * 4 / 3
    ok = five == [0, 0, 0, 2, 2, 2] and four == [0, 0, 2, 4, 4] and 0.25 < edge < 1 / 3
    return ok, "five pieces for one unit: over there after 0 to 5 pieces %s; four for two: %s.  Light needed, " \
        "settled/unsettled, if lost: %s; if spoilt unseen: %s; ends at 1/2 lost, or between %.2f and 0.33 spoilt" % (
            five, four, "; ".join("%g: %.4f/%.4f" % (p, *v) for p, v in gone.items()),
            "; ".join("%g: %.4f/%.4f" % (p, *v) for p, v in spoilt.items()), edge)


# ---- light on light, and someone who sends ----------------------------------------------------------------------------
def thick(b=1.25):
    """the sum of (a/r)^2 along the whole neck"""
    return 2 * quad(lambda t: 2 / (1 + t * t) ** 2 * math.sqrt(
        ((1 + t * t) ** 4 + b * b) / ((2 + t * t) * ((1 + t * t) ** 2 + 1))), 0, 200)[0]


def sigma(i, w):
    s = 2 * (w * UNIT[i]) ** 2                                                   # two grains at a mean angle, GeV^2
    pair = sum(4 * PI / 137.036 ** 2 / s * max(math.log(s / m ** 2) - 1, 0) for m in (0.511e-3, 0.1057, 1.777))
    return (pair * 3.894e-32 + 3.7e-35) / RH[i] ** 2


def hits(i, K=1.0, T=None):
    """share of the README's grains hit, for a stream of K x E in heat light that lasts T clocks"""
    w = 2.7 * K / PI
    T = T or 1e29 / K ** 3
    return K * E0 / w / T * sigma(i, w) * thick() / (4 * PI) * (1 if MUT != "J5" else 1e-3)


def j5():
    r = [hits(i) for i in (0, 1)]
    K = (1e29 / SHORT) ** (1 / 3)
    s = [hits(i, K) for i in (0, 1)]
    ok = 3e-3 < r[0] < 2e-2 and 5e-5 < r[1] < 4e-4 and s[0] > 0.5 and s[1] < 0.1
    return ok, "just E in light, hit: %.0e, %.0e (the record: 8e-3, 1e-4); the shortest write takes %.0f E of light, " \
        "and then %.1f, %.2f" % (*r, K, *s)


def j6():
    need = [0.5 / (2 * hits(i)) for i in (0, 1)]                                 # head on: twice the mean angle's
    e = [n * E0 * HC / r for n, r in zip(need, RH)]
    rim = [10.98 * 0.25 ** 3 * v * HC / r for v, r in zip(SA3, RH)]              # CHECK-769, K3, at b = 1.25
    if MUT == "J6":
        rim = [v * 1e12 for v in rim]
    ok = 5 < need[0] < 100 and 500 < need[1] < 5e3 and 2e9 < rim[0] < 5e9 and 1e5 < rim[1] < 4e5
    return ok, "to hit half of the README one has to send %.0f, %.0f E at it (%.0e, %.0e J) within the write; to push " \
        "the neck open for good %.0e, %.0e J in a few clocks" % (*need, *e, *rim)


# ---- the mouth's own trembling and swinging ---------------------------------------------------------------------------
def neck(b=1.25):
    x = quad(lambda t: 2 / math.sqrt((2 + t * t) * (1 + (1 + t * t) ** 2)), 0, 2e4)[0]       # half a bare gap, 1.311 a
    return 8 * PI * x / 3 * (1 + 3 * b * b)


def j7():
    M, n = [neck() * v for v in SA3], E0 / K1
    blur = [math.sqrt(1 / (2 * m * 0.3)) for m in M]
    seen = [(K1 * 3 * x) ** 2 for x in blur]
    heat = [n * K1 ** 2 / m for m in M]                                          # n kicks that have nothing to do with
    hold = [h / 1e-2 / s for h, s in zip(heat, SA3)]                             # each other; kept within a tenth of a
    if MUT == "J7":
        hold = [h * 1e9 for h in hold]
    swing = [h / 0.01 / s for h, s in zip(heat, SA3)]                            # (swing/a)^2 with a hold of 0.01 s a
    ok = max(blur) < 5e-9 and 1e-10 < hold[0] < 1e-9 and 3e-5 < hold[1] < 3e-4
    return ok, "own blur %.0e, %.0e a, that spoils %.0e, %.0e of the grains; the kicks' heat keeps the mouth within a " \
        "tenth of a only with a hold of %.0e, %.0e s a or more; with 0.01 s a it swings %.0e, %.0e " \
        "a and %.0e, %.0e of " \
        "the light misses" % (*blur, *seen, *hold, *(math.sqrt(v) for v in swing), *(K1 ** 2 * v / 3 for v in swing))


def j8():
    """aimed a distance d aside, a round wave has only j0(kd)^2 of itself round the mouth"""
    d = (0.01, 0.1, 0.5, 1.0)
    miss = [1 - spherical_jn(0, K1 * x) ** 2 for x in d]
    end = brentq(lambda x: tee(K1).item() * spherical_jn(0, K1 * x) ** 2 - 0.5, 0.1, 3)
    if MUT == "J8":
        end = 10 * end
    ok = abs(miss[1] / (0.103 ** 2 / 3) - 1) < 0.01 and 0.5 < end < 2
    lanes = [math.sqrt(1.25 * n) * 0.1 / K1 for n in LINES]
    return ok, "aside by %s a: %s of the light misses; a one-way code ends at %.1f a.  On the lines " \
        "a beam may be aside " \
        "by %.0e, %.0e a for 1 in 100" % (
            ", ".join("%g" % x for x in d), ", ".join("%.1e" % x for x in miss), end, *lanes)


def j9():
    """the width moves by x: how much more comes home, and how far the wave falls out of step"""
    x = 0.01
    s = [halves(K1 * v, 1.25) for v in (1 - x, 1 + x)]
    t = [(q[0] - q[1]) / 2 for q in s]
    dT = (abs(t[1]) ** 2 - abs(t[0]) ** 2) / 2
    ph = abs(np.angle(t[1] / t[0])) / 2
    if MUT == "J9":
        ph *= 30
    late = []
    for w in (0.6, K1, 2.0):
        q = [halves(w * (1 + v), 1.25) for v in (-0.01, 0.01)]
        late.append(float(np.angle((q[1][0] - q[1][1]) / (q[0][0] - q[0][1])) / (0.02 * w)))
    ok = 3e-3 < dT < 2e-2 and 0.005 < ph < 0.1 and max(late) - min(late) < 5
    return ok, "width off by 1 in 100: %.1e more or less gets over, and the wave is out of step by " \
        "%.3f, so %.0e of the " \
        "grains are spoilt if nobody allows for it; colours 0.6, 1.03, 2 come %.1f, %.1f, %.1f clocks later than " \
        "through no neck" % (dT, ph, ph ** 2, *late)


# ---- cut short; whole at a stroke -------------------------------------------------------------------------------------
def j10():
    n = 7e27
    light, line = [n / LONG * 7] * 2, [n / (LANE / q) * 7 for q in LINES]
    K = 10
    win = [(1 - 1 / K) / 2, (1 + 1 / K) / 2] if MUT != "J10" else [0.1, 0.9]
    T = [LANE / q * c for q, c in zip(LINES, CLK)]
    turned = [1e-5 * K * K, 3e-4 * K * K]
    most = [math.sqrt(0.1 / 1e-5), math.sqrt(0.1 / 3e-4)]                        # a tenth turned back
    ok = win[1] - win[0] < 0.11 and max(turned) < 0.05 and max(line) / n < 1e-15
    return ok, "caught in the tube if it shuts at once: %.1f grains of light's long write, %.0e, %.0e on the lines, " \
        "%.0e of the README at most.  Bits spread %d times over: nothing of it there up to %.2f of " \
        "the light, all from " \
        "%.2f on; on the lines %.0e, %.0e s in place of %.0e, %.0e, and %.0e, %.0e turn back far out; the most is " \
        "%.0f, %.0f times" % (light[0], *line, max(line) / n, K, *win, *(t * K * K for t in T), *T, *turned, *most)


# ---- the light hand-over; the turned sign -----------------------------------------------------------------------------
def j11():
    left = [math.sin(PI / 2 * (1 - 1 / v)) ** 2 if MUT != "J11" else 0.6 for v in (1.07, 0.98)]
    odd = []                                                                     # two alike lights out of step by q ties
    for q in (0.1, 1.0, 2.0):
        z = math.sqrt(1 + q * q)
        odd.append(math.sin(PI / 2 * z) ** 2 / z ** 2)
    ok = max(left) < 0.02 and odd[0] > 0.98 and odd[2] < 0.5
    return ok, "a street cut for one colour leaves %.1e, %.1e behind for a colour a tenth redder, " \
        "bluer; sheets out of " \
        "step by 0.1, 1, 2 ties hand over %.2f, %.2f, %.2f" % (*left, *odd)


def j13():
    al = 1 / 137.036
    turn = math.atan(al * (PI if MUT != "J13" else 200 * PI) / (2 * PI))         # a half turn of the angle, light's law
    other, home = math.sin(turn) ** 2, math.sin(turn) ** 2            # a thin sheet gives off alike both ways
    ok = other < 2e-5
    return ok, "an angle that shifts by half a turn at the waist turns light's swing by %.2f degrees, %.1e into the " \
        "other swing, at every colour alike; %.0e comes home" % (math.degrees(turn), other, home)


# ---- strays -----------------------------------------------------------------------------------------------------------
def j14():
    T = 10 * 1.602177e-19
    lam = H / math.sqrt(2 * PI * 9.109e-31 * T)
    rate = [5e6 * lam ** 3 / 2 * T / H * n for n in LINES]                       # wind between the planets, a lane each
    long_ = [r * LONG * c for r, c in zip(rate, CLK)]
    lines = [r * LANE / n * c for r, n, c in zip(rate, LINES, CLK)]
    warm = [1.5202e15 * 300 ** 3 * PI * r * r * 0.27 * LONG * c for r, c in zip(RH, CLK)]    # handed on by a loose mouth
    r_c = [r * math.sqrt(1.25 * 4.26e18 / l / 2.35e5) for r, l in zip(RH, ELL)]  # here the lines beat an atom's own pull
    air = [2.9e27 * 4 * PI * x * x * LONG * c / 7e27 for x, c in zip(r_c, CLK)]
    if MUT == "J14":
        air = [v * 1e9 for v in air]
    ok = max(long_) < 1e7 and max(lines) < 1e-2 and max(warm) < 1e-3 and max(air) < 1e-4
    gam = 9 / 7 * 37.0 / 1.2e-3 / 100
    return ok, "stray electrons in the longest write by light: %.0e, %.0e; in the write on the " \
        "lines %.0e, %.0e; grains " \
        "of a room's warmth %.0e, %.0e; atoms of air that come within %.0e, %.0e m, for each grain " \
        "of the README: %.0e, " \
        "%.0e.  Hard light goes %.0f m in air, %.2f m in rock" % (
            *long_, *lines, *warm, *r_c, *air, gam, 9 / 7 * 26.5 / 2.65 / 100)


def j15():
    n = 7e27
    out = []
    for p in (8e-3, 1e-4, 3e-4):
        m = 1e-12 if MUT != "J15" else 1e-15
        out.append(n * m * m / (2 * p * (1 - p)))                                # nats: Chernoff's law for many grains
    alone = -n * math.log10(8e-3)
    ok = min(out) > 1e5 and alone > 1e27
    return ok, "with one part in 1e12 of spare light over the least, the chance that too much is " \
        "lost is under e^-%.0e, " \
        "e^-%.0e, e^-%.0e (8e-3, 1e-4, 3e-4 lost); it is never nought: that all is lost has 1 in 10^%.1e" % (*out, alone)


# ---- the open list ----------------------------------------------------------------------------------------------------
def j12():
    d = json.load(open(os.path.join(REC, "throat-laws-2026-12-27", "LOGIC.json"), encoding="utf-8"))["shapes"]
    off, own, whole = {"D70", "D71", "D72", "D73", "D74", "D79", "D92"}, {"D61"}, {"D84"}
    if MUT == "J12":
        off = set()

    def count(drop):
        return {k: min(sum(x not in drop for x in b["fails"] + b["finds"] + b["not_worked"]) for b in v["bills"])
                for k, v in d.items()}
    a, b, c = count(set()), count(off), count(off | own)
    one = sum(any("D72" in q["finds"] for q in v["bills"]) for v in d.values())
    txt = " ".join(open(os.path.join(REC, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read().split())
    said = ["the README must complete the journey intact", "no tolerance at all", "All together, one whole",
            "There is ever only one true complete reconstruction", "it is still only every part of the one README"]
    words = all(re.sub(r"\s+", " ", w) in txt for w in said)
    n, f, u = "neck, 676's lines", "one-face bridge", "bubble, lines"
    ok = (a[n], a[f], a[u]) == (14, 11, 13) and (b[n], b[f], b[u]) == (11, 10, 11) and one == 8 and words
    return ok, "M's words stand in the rulings; a bar against the way back was owed by %d shapes.  Debts of neck, " \
        "bridge, lined bubble: %d, %d, %d; without the bars %d, %d, %d; with 785 (1) as well %d, %d, %d; all: %s" % (
            one, a[n], a[f], a[u], b[n], b[f], b[u], c[n], c[f], c[u], sorted(b.values()))


CHECKS = {"J%d" % i: f for i, f in enumerate(
    (j1, j2, j3, j4, j5, j6, j7, j8, j9, j10, j11, j12, j13, j14, j15), 1)}


def main():
    global MUT
    if "--mutants" in sys.argv:
        bad = 0
        for k, f in CHECKS.items():
            MUT = k
            try:
                ok = f()[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                ok = False
            bad += ok
            print("%-4s %s" % (k, "MISSED" if ok else "caught"))
        print("%d of %d mutants caught" % (len(CHECKS) - bad, len(CHECKS)))
        return bad
    bad = 0
    for k, f in CHECKS.items():
        ok, line = f()
        bad += not ok
        print("%-4s %s %s" % (k, "ok  " if ok else "FAIL", line))
    print("%d of %d checks hold" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
