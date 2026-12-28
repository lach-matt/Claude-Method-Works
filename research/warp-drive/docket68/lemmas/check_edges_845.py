#!/usr/bin/env python3
"""check_edges_845.py -- second reader of EDGES-845.md (items 845 to 851). Own code; nothing is taken from edges_845.py.

Units: a universe's reach = 1 where not said; n: its reach over its own Planck length; g: its gravity over ours; t: a
wall's push over the least that stops the jump in question; h: its push over the fit, less one; m: a wall's reach in l5.
Q: a bulk's bend times its own grain l5, the five-dimensional bend that all states can be compared by; n = Q^(-3/2).

exact    : k1 gravity where sheets cross, any sheets.  k3 three rules for a jump against g.  k7 like steps, deeper is
           safer (by machine over a grid).  k10 a sky above nought: a bubble for any push.  k11 stuff in a falling sky.
           k12 the band.  k14 endless planes with one constant; two at the top.  k15 counts.
computed : k2 the exponent, by a second road.  k4 the gravity at which a jump takes our age.  k5 the strongest.
           k6 ladders of one constant: what our age allows, and what that wall does to stronger ones.  k8 a wall that
           ends the strongest.  k13 magnetism's own amounts.
estimate : k9 the unrest at the strong end.
READ     : a = 1.5 to 6 l5 (SIGMA-638: a range, the record fixes no value); push and foot from BULKMAP-815; 410, 347 TeV
           from WEIGHT-677's note of 778; MAPAUDIT-845's table (if it is there).
recalled : the sky's H0, dark share, age; which of the first 90 elements last ten billion years.
assumed  : thin walls, five directions for jumps, flat skies unless said.  No Cauchy horizon anywhere.

python3 check_edges_845.py [--selftest | --mutants | --draw]      no argument: the numbers of CHECK-EDGES-845.md
"""
import itertools
import math
import os
import random
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

HB, C, G = 1.054571817e-34, 2.99792458e8, 6.6743e-11
LP = math.sqrt(HB * G / C ** 3)
TP, YEAR = LP / C, 3.15576e7
AGE, HL = 13.8e9 * YEAR, 67.4e3 / 3.0857e22 * math.sqrt(0.685)
SKY = C / HL
ELL, WALL = (0.667e-9, 10.607e-6), (1.5, 6.0)
ALPHA = 1 / 137.036
BAD = ""


def bad(name):
    return BAD == name


def l5(e):
    return (LP * LP * e) ** (1 / 3)


# ---- jumps -----------------------------------------------------------------------------------------------------------
def bubble(q0, q1, w):
    """From a bulk of bend q0 down to q1 through a wall of push w (in bends): F with exponent pi F, and the radius."""
    if w >= q1 - q0 and not bad("no_least"):
        return math.inf, math.inf
    r = 2 * w / math.sqrt(abs(((q1 - q0) ** 2 - w * w) * ((q1 + q0) ** 2 - w * w)))

    def push(u):                                        # what the wall costs less what the depth gives, at radius u
        return 4 * u ** 3 * (w - (q1 * q1 - q0 * q0) * u / (math.hypot(1, q1 * u) + math.hypot(1, q0 * u)))
    return r * quad(lambda v: push(v * r), 0, 1, epsabs=0, epsrel=1e-8, limit=200)[0], r


def F(x, t):
    return bubble(1.0, x, t * (x - 1))[0]


def tries(e, rho):
    """The log of places and turns in a sky like ours and as old, for bubbles of size rho."""
    return math.log(SKY ** 3 * C * AGE / rho ** 4)


# ---- 1: the strong edge ----------------------------------------------------------------------------------------------
def crossing(V, many=200000):
    """G/(G8 kap^4) where rooms that fall away along V (each of length 1) meet: 20 over the integral of h^-4."""
    rng = np.random.default_rng(845)
    u = rng.normal(size=(many, 4))
    u /= np.linalg.norm(u, axis=1)[:, None]
    h = np.max(u @ np.asarray(V, float).T, axis=1)
    return 20 / (2 * math.pi ** 2 * np.mean(h ** -4.0))


def corners():
    cube = [np.array(c) / 2 for c in itertools.product((-1, 1), repeat=4)]
    return cube, cube + [s * v for v in np.eye(4) for s in (1, -1)]


def k1():
    cube, more = corners()
    four, many = crossing(cube), crossing(more)
    top = 20 / (2 * math.pi ** 2) if not bad("four_is_most") else 15 / 32       # h can't pass 1 in any direction
    return abs(four / (15 / 32) - 1) < 0.01 and abs(many / four - 4 / 3) < 0.01 and many < top and abs(
        top * 32 / 15 - 2.16) < 0.002


def k2():
    ok = True
    for x in (1.2, 1.5, 3.0):                           # light walls: Coleman's flat law in five directions
        for t in (1e-3, 1e-4):
            w, e = t * (x - 1), x * x - 1
            flat = 16 * w ** 5 / (5 * e ** 4) * (1 if not bad("coleman_four") else 27 / 32)
            ok &= abs(bubble(1, x, w)[0] / flat - 1) < 2e-3
    lo, hi = (math.pi * F(1.5, 0.5) * (e / LP) ** 2 for e in ELL)
    return ok and abs(lo / 1.04e49 - 1) < 0.01 and abs(hi / 2.64e57 - 1) < 0.01


def own_wall(g, t=0.5):
    """Exponent over n0^2: each universe drops to one half again as strong by a wall at t of its own least."""
    return math.pi * F(1.5, t) / g ** (3 if not bad("square_law") else 2)


def one_wall(g, t=0.5):
    """The same drop, by one and the same wall for all, t of OUR least."""
    return math.pi * F(1.5, (t / g) if not bad("wall_follows") else t) / g ** 3


def steps(k, N, t=0.5):
    """729: from k steps to k + 1, we have N."""
    return math.pi * F((k + 1) / k, t) * (N / k) ** 3


def k3():
    ok = abs(own_wall(0.5) / own_wall(1) - 8) < 1e-9
    ok &= math.isinf(one_wall(0.5)) and math.isinf(one_wall(0.1)) and math.isfinite(one_wall(0.51))
    ok &= abs(math.log10(one_wall(1e3) / one_wall(1e4)) - 8) < 0.01
    ok &= abs(steps(5, 10) / steps(10, 10) - 13.3) < 0.05 and abs(steps(1, 10) / steps(10, 10) - 2501) < 3
    return ok and abs(math.log2(steps(500, 1000) / steps(1000, 1000)) - 4) < 0.01


def age_marks(e):
    n2 = (e / LP) ** 2
    own = brentq(lambda v: own_wall(10 ** v) * n2 - 470, 1, 25)
    one = brentq(lambda v: one_wall(10 ** v) * n2 - 470, 1, 15)
    whole = math.log10((steps(400, 1) * 400 ** 4 * 8 * n2 / 470) ** 0.25 / 2)
    return 10 ** own, 10 ** one, 10 ** whole


def k4():
    a, b = age_marks(ELL[0]), age_marks(ELL[1])
    good = 2e15 < a[0] < 4e15 and 1e18 < b[0] < 3e18 and 4e5 < a[1] < 8e5 and 4e6 < b[1] < 9e6
    return good and 4e11 < a[2] < 6e11 and 5e13 < b[2] < 7e13


def strongest(m, t=0.5):
    """n, exponent, bubble in reaches, life in beats, the grain's own light time in beats, the least n."""
    kl = math.sqrt(3) * (2 / 15 if not bad("no_room") else 1) ** (1 / 6) / math.sqrt(m)
    n = 8 / math.sqrt(7.5) / kl ** 3
    f, r = bubble(1, 2 / math.sqrt(3), t * (2 / math.sqrt(3) - 1))
    B = math.pi * f * n * n
    return dict(kl=kl, n=n, B=B, r=r, log=math.log10(r * n) + B / math.log(10), grain=kl * n / 2, grains=2 * r / kl)


def k5():
    a, b = strongest(1.5), strongest(6)
    ok = abs(10 ** a["log"] - 1.56) < 0.02 and abs(10 ** b["log"] - 68.8) < 0.5
    ok &= a["B"] < 0.03 and b["B"] < 1.8 and a["r"] * a["n"] > 0.95 * 10 ** a["log"]        # nearly all is the bubble
    ok &= 1.4 < a["grain"] < 1.5 and 5.6 < b["grain"] < 5.8 and 1 < a["grains"] < 1.2 and 2 < b["grains"] < 2.3
    ok &= strongest(1.5, 0.99)["log"] > 28 and strongest(6, 0.99)["log"] > 1700
    ok &= math.isinf(strongest(6, 1.0)["log"])
    m = brentq(lambda v: strongest(v)["grain"] - 1, 0.5, 3)                                   # beat = the grain's time
    return ok and abs(strongest(m)["n"] - 1.66) < 0.02


# ---- 1: one constant, walls that step: what our own age says ---------------------------------------------------------
def bend(y, m):
    """Q of a flat universe whose three walls push y times as hard as ours, one constant; l/a large."""
    return math.sqrt(3) / m * y * math.sqrt(max(0.0, 1 - y * y))


def ladder(e, m, M, thin=0):
    """Walls of M steps. The wall that has just spared us our age, then each stronger universe's own exponent for the
    next step by the same wall. thin = 2: the wall's push counted with the room that it fills there."""
    Q = [(LP / e) ** (2 / 3)] + [bend(1 - k / M, m) for k in range(1, int(M * (1 - math.sqrt(0.5))) + 1)]
    need = tries(e, 0.3 * l5(e) / Q[1])
    t = brentq(lambda v: math.pi * bubble(Q[0], Q[1], v * Q[1])[0] - need, 1e-5, 1 - 1e-6)
    w = t * Q[1] if not bad("each_its_wall") else None
    rows = []
    for k in list(range(1, min(len(Q) - 1, 25))) + [int(M * (1 - math.sqrt(0.75)))]:
        if 1 <= k < len(Q) - 1 and Q[k + 1] > Q[k]:
            wk = (w if w else 0.02 * (Q[k + 1] - Q[k])) * (1 - k / M) ** thin
            rows.append((k, wk / (Q[k + 1] - Q[k]), math.pi * bubble(Q[k], Q[k + 1], wk)[0]))
    return t, need, rows


def k6():
    ok = True
    for e in ELL:
        for m in WALL:
            for M in (10, 100, 10 ** 4, 10 ** 6):
                for thin in (0, 2):
                    t, need, rows = ladder(e, m, M, thin)
                    ok &= all(b > need * 0.999 for _, _, b in rows) and rows[-1][1] > 1       # none at the strongest
    return ok


def k7():
    """Equal energy freed a step, one wall: the deeper the start the larger the exponent."""
    ok = True
    for w in (0.05, 0.2, 0.4, 0.8):
        last = 0
        for q in (0.0, 0.2, 0.5, 1.0, 2.0, 5.0):
            q1 = math.sqrt(q * q + 1) if not bad("steps_grow") else 2 * q + 1
            f = bubble(max(q, 1e-9), q1, w)[0]
            ok &= f >= last * (1 - 1e-9)
            last = f
    half, more, twice, nine = (fine(g) for g in (0.5, 1.5, 2, 9))
    return ok and abs(half - 0.81) < 0.01 and abs(more - 1.54) < 0.01 and abs(twice - 3.95) < 0.02 and math.isinf(nine)


def fine(g, t=0.5):
    """One constant, walls in steps so fine that ours goes to half again as strong: the exponent at g over ours."""
    return bubble(g, math.sqrt(g * g + 1.25), t / 2)[0] / bubble(1, 1.5, t / 2)[0]


def k8():
    """The wall that is half the least from the strongest to the deepest, set beside us."""
    out = []
    for m in WALL:
        w = 0.5 * (bend(math.sqrt(0.5), m) - bend(math.sqrt(0.75), m))
        down = bend(1 - (math.sqrt(0.75) - math.sqrt(0.5)), m) if not bad("other_way") else 1e-3
        f, r = bubble(1e-9, down, w)
        out.append((w / down, math.pi * f, r))          # r in our l5
    heavy = [0.5 * (bend(math.sqrt(0.5), m) - bend(math.sqrt(0.75), m)) / (0.25 * (LP / e) ** (2 / 3))
             for e in ELL for m in WALL]                # half the least there over half the least here, 1.5 deeper
    good = 4e15 < heavy[1] < 5e15 and 1.8e16 < heavy[0] < 1.9e16 and 2.8e18 < heavy[3] < 3e18 and heavy[2] < 1.3e19
    return good and all(t < 0.08 and b < 0.02 and r < 1.3 for t, b, r in out), out + heavy


def k9():
    """N waves, each with hbar c/(16 pi^2 reach^4) of unrest, unbalanced: the miss, and the fall in beats."""
    rows = {}
    for m in WALL:
        n = strongest(m)["n"]
        for N in (1, 20):
            grow2 = 8 * math.pi / 3 * N / (16 * math.pi ** 2) / n ** 2                         # (H reach/c)^2
            rows[m, N] = (grow2 / 2, math.pi * n / math.sqrt(grow2) * (1 if not bad("no_n") else n))
    ok = 20 < rows[1.5, 20][1] < 30 and 100 < rows[1.5, 1][1] < 120 and 1500 < rows[6, 20][1] < 1650
    return ok and 0.05 < rows[1.5, 20][0] < 0.08, rows


# ---- 2 and 5: for ever, and the band ---------------------------------------------------------------------------------
def k10():
    ok = True
    for Vb in (1e-3, 0.1):                              # 8 pi G = 1; from Vb to Va through any push S
        for Va in (-0.5, 0.0, 2 * Vb):
            for S in (1e-2, 1.0, 1e3):
                inv = (Vb if not bad("flat_sky") else 0) / 3 + ((Vb - Va) / (3 * S) - S / 4) ** 2
                r = 1 / math.sqrt(inv)
                a, b = (math.sqrt(max(0.0, 1 / r ** 2 - V / 3)) for V in (Va, Vb if not bad("flat_sky") else 0))
                ok &= min(abs(i * a - j * b - S / 2) for i in (1, -1) for j in (1, -1)) < 1e-6 * (S + 1)
    flat = lambda S: 0.5 / (3 * S) - S / 4              # from nought to -0.5: a bubble only if this is above nought
    edge = 2 * math.sqrt(0.5 / 3)
    held = [math.pi * (e / LP) ** 2 / (2 * h) for e, h in ((x, 0.5 * (x / SKY) ** 2) for x in ELL)]
    return ok and flat(0.99 * edge) > 0 > flat(1.01 * edge) and all(3.2e122 < v < 3.4e122 for v in held) and (
        not bad("flat_sky"))


def falling(p):
    """From start to end of a sky below nought with stuff that thins as size^-p, in 1/H; an empty one: pi."""
    # size^p goes as sin^2(p H t/2): checked against the motion itself
    H2 = lambda a: a ** -p - 1
    s = solve_ivp(lambda u, v: [v[1], -v[0] - (p - 2) / 2 * v[0] ** (1 - p)], (0, 4), [1.0, 0.0], rtol=1e-10,
                  atol=1e-12, events=[lambda u, v: v[0] - 0.02])
    s.t_events[0].sort()
    rest = quad(lambda a: 1 / (a * math.sqrt(H2(a))), 0, 0.02)[0]
    return 2 * (s.t_events[0][0] + rest)


def k11():
    light, dust = falling(4), falling(3)
    ours = dust / HL / YEAR / 1e9
    return abs(light / (math.pi / 2) - 1) < 1e-3 and abs(dust / (2 * math.pi / 3) - 1) < 1e-3 and (
        36 < ours < 37.5 if not bad("empty_sky") else 54 < ours < 56)


def push_of(H2, k1, k2):
    return math.sqrt(k1 * k1 + H2) + math.sqrt(k2 * k2 + H2)


def k12():
    near = lambda s: s if not bad("never_wider") else 1.0
    wide = lambda s, H2: push_of(H2, near(s), 1.0) / push_of(0, near(s), 1.0) - 1
    ok = abs(wide(0.1, 1e-8) / wide(1.0, 1e-8) - 10) < 1e-3
    ok &= abs(wide(1e-9, 1e-8) / 1e-4 - 1) < 1e-3                                            # at s = 0 the root of it
    free = lambda s: (push_of(1e-8, s, 1.0) - push_of(0, s, 1.0)) * 2 * s / (1 + s)          # times gravity: alike
    ok &= abs(free(0.1) / free(1.0) - 1) < 1e-3
    T = lambda g, power: 0.5 * (1 / g / g ** power) ** 2                                     # reach 1/g; beats sqrt(g)
    ok &= abs(T(0.1, 0) / T(1, 0) - 100) < 1e-6 and abs(T(0.1, 0.5) / T(1, 0.5) - 1000) < 1e-6
    return ok


# ---- 4: magnetism's own amounts --------------------------------------------------------------------------------------
def pole(push, light=1.0):
    """Weight in TeV of the least pole on a plane without thickness that gives way at its own push (J/m3)."""
    q2 = HB * C / (4 * ALPHA * (light if not bad("weak_pole") else 1)) / (4 * math.pi * push)
    shape = quad(lambda x: math.sqrt(x ** 4 + 1) - x * x, 0, 1)[0] + quad(
        lambda v: 1 / (math.sqrt(1 + v ** 4) + 1), 0, 1)[0]
    return 4 * math.pi * push * q2 ** 0.75 * shape / 1.602176634e-19 / 1e12


def our_push(e):
    return 3 * C ** 4 / (4 * math.pi * G * e * e)


def k13():
    big = our_push(ELL[1])
    ok = abs(pole(big) / 347 - 1) < 0.01 and abs(pole(our_push(ELL[0])) / (51700 * 347 / 410) - 1) < 0.02
    ok &= abs(pole(big * 16) / pole(big) - 2) < 1e-6
    ok &= abs(pole(big, 0.2) / pole(big) - 0.2 ** -0.75) < 1e-6
    pull = lambda L: (1 / (2 * ALPHA * L)) ** 2
    ok &= abs(pull(1) - 4695) < 1 and abs(pull(0.305) - 50467) < 60 and abs(pull(0.2) - 117368) < 60
    field = [math.sqrt(2 * 4e-7 * math.pi * our_push(e)) for e in ELL]
    return ok and 1.2e28 < field[0] < 1.4e28 and 7e23 < field[1] < 9e23


# ---- 7 and 8: places, planes, counts ---------------------------------------------------------------------------------
def k14():
    rng = np.random.default_rng(123)
    planes = 300
    b = np.sort(rng.uniform(0.05, 0.99, planes))                                             # bends down the depth
    a = np.sqrt((1 - b * b) / 3)                                                             # one constant: kap = 1
    z = np.concatenate(([0], np.cumsum(rng.uniform(0.2, 2, planes - 1))))
    c = 1 + np.concatenate(([0], np.cumsum(-(b[1:] - b[:-1]) * z[1:])))
    form = lambda d, s: c + b * d + a * s
    hit = {int(np.argmax(form(0.5 * (z[i] + (z[i + 1] if i + 1 < planes else z[i] + 1)), 0.0))) for i in range(planes)}
    lean = (a[:-1] - a[1:]) / (b[1:] - b[:-1])
    ok = len(hit) == planes and np.all(a[1:] < a[:-1]) and np.all(lean > 0) and np.all(np.diff(lean) > 0)
    ok &= np.allclose(b * b + 3 * a * a, 1)
    # as strong as the top: a depth factor with nothing below nought is a valley in d; its floor has two ends at most
    slopes = np.concatenate((np.sort(rng.uniform(-1, 0, 20)), [0.0], np.sort(rng.uniform(0, 1, 20))))
    if bad("sheets_pull"):                                                                   # some sheets push inward
        slopes[20:24] = 0.0, 0.5, -0.5, 0.0
    height = np.concatenate(([0], np.cumsum(slopes[1:-1])))                                  # planes one apart
    ok &= np.sum(height < height.min() + 1e-12) == 2
    grains = [e * math.asinh(SKY / e) / l5(e) for e in ELL]
    return bool(ok) and 0.9e19 < grains[0] < 1.1e19 and 5e21 < grains[1] < 6e21


GONE = {43, 61, 84, 85, 86, 87, 88, 89}


def tally():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "MAPAUDIT-845.tsv")
    if not os.path.exists(path):
        return None
    rows = [v.rstrip("\n").split("\t") for v in open(path, encoding="utf-8")][1:]
    return [r for r in rows if r[1] == "claim"]


def k15():
    kinds, signed = {}, set()
    for s in itertools.product((-1, 0, 1), repeat=4):
        key = (s[0] == 0, sum(v == 0 for v in s[1:]))
        kinds[key] = kinds.get(key, 0) + 1
        signed.add((s[0], tuple(sorted(s[1:] if not bad("no_sign") else map(abs, s[1:])))))
    ok = sum(kinds.values()) == 81 and len(kinds) == 8 and len(signed) == 30
    ok &= sorted(kinds.values()) == [1, 2, 6, 8, 12, 12, 16, 24] and 2 ** 5 - 1 == 31
    ok &= 90 - len(GONE) == 82
    rows = tally()
    if rows is not None:
        n = {}
        for r in rows:
            n[r[5]] = n.get(r[5], 0) + 1
        ok &= len(rows) == 209 and n == {"stands": 110, "stands if": 65, "has to change": 27, "falls": 7}
    return ok


CHECKS = [("k%d" % i, globals()["k%d" % i]) for i in range(1, 16)]
SAYS = {
    "k1": "15/32 for four sheets at right angles; 4/3 of it with twelve; 64/3 pi^2 = 2.16 of it is the most for any",
    "k2": "the jump's exponent agrees with the flat law for light walls, and with 1.04e49; 2.64e57",
    "k3": "own wall 1/g^3; whole steps 1/g^4 (half ours: 13.3, not 14); one wall for all: none at g up to t, else 1/g^8",
    "k4": "a jump takes our age at 3e15; 2e18, or 6e5; 7e6 with one wall for all",
    "k5": "the strongest's 1.6 to 69 beats is the bubble's own width; beat = the grain's time at n = 1.66",
    "k6": "one constant, walls that step: a wall that spared us our age spares every stronger one longer",
    "k7": "one constant: like steps, one wall: half ours 0.81 of our exponent, twice ours 4 times, nine times none",
    "k8": "the wall that would end the strongest would have ended us at once",
    "k9": "the unrest at the strong end moves the fit, and ends it in some 25 to 1,600 beats if nothing balances it",
    "k10": "a sky above nought has a bubble for any push; a flat one has a least push; what our edge holds",
    "k11": "light or lines halve a falling sky's life, dust takes a third; ours with the sign turned: 37 billion years",
    "k12": "the band: 1/g^2 in seconds, 1/g^3 in beats; 1/s with unlike sides, all of it by weaker gravity",
    "k13": "a pole's weight, its pull, and the field whose lines weigh as much as our push",
    "k14": "300 planes with one constant, never touching; two at the most are as strong as the top; grains to the foot",
    "k15": "8, 30, 31, 81; 82 of the first 90 elements last; the audit's own tally",
}
MUTANTS = {"four_is_most": "k1", "coleman_four": "k2", "wall_follows": "k3", "square_law": "k4", "no_room": "k5",
           "each_its_wall": "k6", "steps_grow": "k7", "other_way": "k8", "no_n": "k9", "flat_sky": "k10",
           "empty_sky": "k11", "never_wider": "k12", "weak_pole": "k13", "sheets_pull": "k14", "no_sign": "k15",
           "no_least": "k3"}


def run(f):
    v = f()
    return bool(v[0] if isinstance(v, tuple) else v)


def selftest():
    miss = 0
    for name, f in CHECKS:
        ok = run(f)
        miss += not ok
        print(("ok   " if ok else "FAIL ") + name + ": " + SAYS[name])
    print("%d of %d" % (len(CHECKS) - miss, len(CHECKS)))
    return miss


def mutants():
    global BAD
    clean = {n: run(f) for n, f in CHECKS}
    miss = 0
    for name, chk in MUTANTS.items():
        BAD = name
        try:
            caught = not run(globals()[chk])
        except (ValueError, ZeroDivisionError, OverflowError, TypeError):
            caught = True
        BAD = ""
        miss += not (caught and clean[chk])
        print(("caught " if caught and clean[chk] else "MISSED ") + name + " by " + chk)
    print("%d of %d broken copies caught" % (len(MUTANTS) - miss, len(MUTANTS)))
    return miss


def numbers():
    P = print
    cube, more = corners()
    P("G/(G8 kap^4): four sheets %.4f, twelve %.4f, any at most %.4f" % (
        crossing(cube), crossing(more), 10 / math.pi ** 2))
    for m in WALL:
        for t in (0.1, 0.5, 0.9, 0.99):
            d = strongest(m, t)
            P("strongest, a = %g l5, t %.2f: n %.3g, exponent %.3g, bubble %.2f reaches = %.2f grains, beats 10^%.2f, "
              "the grain's time %.2f beats" % (m, t, d["n"], d["B"], d["r"], d["grains"], d["log"], d["grain"]))
        P("   no push at all: in after %.1f beats; a face as wide as the reach holds %.0f bits" % (
            math.pi * strongest(m)["n"], math.pi * strongest(m)["n"] ** 2 / math.log(2)))
    for e in ELL:
        P("l %.3g: gravity at which a jump takes our age: own wall %.1e; one wall for all %.1e; 729, two steps %.1e" % (
            (e,) + age_marks(e)))
        P("   one wall at half our least, exponents: " + ", ".join("g %g: %.1e" % (g, one_wall(g) * (e / LP) ** 2)
                                                                  for g in (0.5, 0.7, 1, 1.5, 9, 120)))
        for m in WALL:
            for M in (10, 100, 10 ** 4, 10 ** 6):
                t, need, rows = ladder(e, m, M)
                P("   a %g l5, %d steps: we stand if t is %.3f or more; next ones' exponents over ours: %s; at the "
                  "strongest t is %.1f" % (m, M, t, ", ".join("%.3g" % (b / need) for _, _, b in rows[:3]), rows[-1][1]))
    P("the wall that would end the strongest, beside us: t, exponent, bubble in l5: " + repr(k8()[1]))
    P("one constant, fine steps, wall half our least: exponents over ours: " + ", ".join(
        "g %g: %.2f" % (g, fine(g)) for g in (0.01, 0.1, 0.5, 1, 1.5, 2, 9)))
    P("unrest at the strong end (a, waves): miss, fall in beats: " + repr(k9()[1]))
    P("sign turned, with our dust: %.1f billion years; empty %.1f" % tuple(
        v / HL / YEAR / 1e9 for v in (falling(3), math.pi)))
    for e in ELL:
        P("poles, thin plane, l %.3g: ours %.0f TeV; half g %.0f; light 0.305 %.0f, 0.2 %.0f; twice g %.0f" % (
            e, pole(our_push(e)), pole(our_push(e) / 2), pole(our_push(e), 0.305), pole(our_push(e), 0.2),
            pole(our_push(e) * 2)))
        P("   lines that weigh as much as our push: %.1e T = %.1e lines/m2" % (
            math.sqrt(8e-7 * math.pi * our_push(e)), math.sqrt(8e-7 * math.pi * our_push(e)) * 2 * 1.602176634e-19 / (
                4 * math.pi * HB)))
        P("   band for our age at s = 0: %.1e; grains from here to the foot %.1e" % (
            e / (C * AGE), e * math.asinh(SKY / e) / l5(e)))


def draw():
    rows = tally()
    for i in sorted(random.Random(845).sample(range(len(rows)), 25)):
        print("|".join(rows[i][j] for j in (0, 3, 4, 5, 8)))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    if "--mutants" in sys.argv:
        sys.exit(1 if mutants() else 0)
    draw() if "--draw" in sys.argv else numbers()
