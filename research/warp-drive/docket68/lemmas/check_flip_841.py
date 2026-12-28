#!/usr/bin/env python3
"""check_flip_841.py: the second reader's sums on FLIP-841.md (item 841).  Beside CHECK-FLIP-841.md.

Own code, own road; nothing of the record's scripts is imported.  Units: c = the hole's radius = 1, light 1, hbar 1, so a
clock is 1; 8 pi G5 = 1 where a skin is weighed.  "Own" is by a clock at rest on the skin, "ours" by a clock far off.
  exact:    k1 a thin skin between two outsides, with the bits' law of CHECK-BOTH-797.md (weight -z tanh(z/T), push
            T ln 2cosh(z/T) for each bit); k2; k3 near any still face of the empty bulk; k4 one bit; k7; k9 (on the
            room law); k10 charge without rest mass; k11
  computed: k6 (round, entropy kept)
  estimate: k14, the jitter
  READ:     N = 2.5e28 bits; 4.1e27 quanta; one least length up = pace 6.6e-10 (NEAR-793); lines 9.6e8 to 1.9e9; 3.8e7 to
            7.6e7 (COMPARE-800 and its check); ten; six kinds (CHECK-INSTANT-830, 4); lean e-fold 2e18 clocks, 10 borne
            (SKIN-797 and its check); 5e-6 of the order out in 66 clocks (BUILD-720); clocks 2.8e-26; 7.0e-25 s
  by hand:  k12, the second reader's own judgement of the rows; k13 looks quotations up, and says nothing on their sense
Closed here: how shares are found, told apart or read; coupled sides; states of light that keep a face quiet.
Run: python3 check_flip_841.py [--selftest | --mutants]
"""
import csv
import glob
import math
import os
import random
import re
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

PI, LN2 = math.pi, math.log(2)
HERE = os.path.dirname(os.path.abspath(__file__))
N, QUANTA, PACE = 2.5e28, 4.1e27, 6.6e-10
CLOCK = (2.8e-26, 7.0e-25)
LINES = ((1.9e9, 9.6e8), (7.6e7, 3.8e7))
KINDS = (10, 6)
ROOM = 4 * PI / LN2                                     # bits on a patch of area 1, both faces (2 pi nats each)


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def lc(x):
    return x + math.log1p(math.exp(-2 * x))


def asked(f, size, r, h=1e-6):
    """what a thin skin at r has to weigh and push, from the bend on both sides; size(r) = the sphere's three radii"""
    d = lambda F: (F(r + h * r) - F(r - h * r)) / (2 * h * r)
    s = math.sqrt(f(r))
    along = [s * d(lambda u: math.log(R(u))) for R in size]
    clock = d(f) / (2 * s)
    k = sum(along)
    return -2 * k, 2 * (clock + k - along[0])           # weight; push along the first of the three


def hole(r):
    return 1 - 1 / r**2


BALL = (lambda r: r,) * 3


def fit(x):
    """skin of bits whose passing is x times their heat: pace g, size R, heat T (own)"""
    ratio = lc(x) / (x * math.tanh(x))
    g = 1 / math.sqrt(1 + 3 * (ratio - 2 / 3))
    R = 1 / math.sqrt((1 - g) * (1 + g))
    return g, R, 6 * g / R / (ROOM * x * math.tanh(x))


def k1(mut=False):
    """the law itself, by the bend: weight and push asked; on a ray 4 E at every height, on a scale 4 pace^2"""
    ok, rays = True, []
    for x in (.03, .3, 1.5, 6.):
        g, R, T = fit(x)
        w, p = asked(hole, BALL, R)
        if mut:
            w /= 2                                      # one side only
        ok &= near(-ROOM * x * T * math.tanh(x), w, 1e-5) and near(ROOM * T * lc(x), p, 1e-5)
        area, E = 2 * PI**2 * R**3, 3 * PI**2           # E = 3 pi/(8 G5)
        rays.append(w / g * area / E / R**2)
    ok &= all(near(r, -4, 1e-5) for r in rays)
    x = PACE * math.sqrt(3 * LN2)
    g, R, T = fit(x)
    ok &= near(g, PACE, 1e-6) and near(T * g, 1 / (2 * PI), 1e-6)
    return ok, "weight and push fit at once; %.3f E (R/c)^2 on a ray at every height; one least length up the passing " \
               "is %.2e of the heat, the heat just the hole's" % (rays[0], x)


def k2(mut=False):
    """the pace that pays is one and the same all the way in: once in 7 to 9.5 clocks of the place's own"""
    own, ours = [], []
    for x in np.geomspace(1e-9, 15, 120):
        g, R, T = fit(x)
        own.append((PI / 2) / (x * T))
        ours.append(own[-1] if mut else own[-1] / g)
    hair = (PI / 2) / (math.sqrt(3 * LN2) / (2 * PI))
    far = hair / PACE
    ok = near(min(own), 6.844, 1e-3) and near(max(own), 9.49, 2e-3) and 13.3 < min(ours) < 13.5 and 1e10 < far < 1.1e10
    return ok, "own clocks for one passing %.2f to %.2f; ours never under %.1f, and %.2e one least length up = %.1e; " \
               "%.1e s" % (min(own), max(own), min(ours), far, far * CLOCK[0], far * CLOCK[1])


def k3(mut=False):
    """near any still face of the empty bulk the pace goes by the face's own bend: hole, and a string of a hole"""
    out = []
    string = (lambda r: r, lambda r: r, lambda r: 1.0)
    for f, size, bend, pull in ((hole, BALL, 6., 1.), (lambda r: 1 - 1 / r, string, 2., .5)):
        r = 1 + 1e-6
        w, p = asked(f, size, r, 1e-8)
        g = math.sqrt(f(r))
        T = pull / (2 * PI * g)
        z = math.sqrt(-w * T / ROOM)                    # weight of bits = -(room) z^2/T for a small passing
        law = math.sqrt(bend * LN2 / 2) / (2 * PI) * (2 if mut else 1)
        out.append(z / law)
    ok = all(near(o, 1, 1e-3) for o in out)
    return ok, "passing there = sqrt(bend of the face x ln 2/2)/2 pi, no word of the height or the pull: hole %.4f, " \
               "string %.4f of it.  Two thin planes change it by some 1e-9" % tuple(out)


def turnbit(v, z, eps, dt):
    """one bit's three shares (lean, side, colour) under -z(lean) - eps(colour), one step"""
    B = np.array([-2 * z, 0, -2 * eps])
    b = np.linalg.norm(B)
    if b == 0:
        return v
    n, a = B / b, b * dt
    return v * math.cos(a) + np.cross(n, v) * math.sin(a) + n * (n @ v) * (1 - math.cos(a))


def k4(mut=False):
    """a bit that surely passes weighs nought all the way, at any pace; one that leans pays, and swings less"""
    rng = np.random.default_rng(4)
    worst = swing = 0
    for lean in (0., .3, .8, 1.):
        v = np.array([lean, 0, math.sqrt(1 - lean**2)])
        lo, start = 9., v[0]
        for _ in range(4000):
            z = rng.uniform(.2, 1.8)
            v = turnbit(v, z, .4 if mut else 0, .002)
            worst = max(worst, abs(v[0] - start))
            lo = min(lo, v[2])
        swing = max(swing, abs(lo + math.sqrt(1 - lean**2)))
    x = PACE * math.sqrt(3 * LN2)
    left = N * x**2 / 4
    ok = worst < 1e-9 and swing < 1e-4 and 5e9 < left < 7e9
    return ok, "lean kept to %.0e whatever the pace; black goes wholly white only with lean 0, weight 0; with the " \
               "lean that pays one least length up, %.0e bits stay behind" % (worst, left)


def k5(mut=False):
    """in 13 to 64 of our clocks at the paying pace nothing goes over; at the stroke's own pace a lean by hand"""
    z = math.sqrt(3 * LN2) / (2 * PI) * (1 if mut else PACE)
    over = [math.sin(z * t)**2 for t in (3, 44, 64)]
    lean = [12 * LN2 / (4 * PI**2) * PACE**2 * t for t in (44, 64)]
    warm = [math.tanh(PI**2 / t) for t in (44, 64)]
    way = 3 + .5 * math.log(2 / 4) - (1 + .5 * math.log(PACE**2 / 4))
    ok = over[2] < 1e-15 and 3e-18 < lean[0] < 5e-18 and warm[0] / lean[0] > 1e16 and 23 < way < 24
    return ok, "chance over in 3, 44, 64 clocks %.0e %.0e %.0e; at the stroke's pace the lean has to be %.0e to %.0e, " \
               "heat gives %.2f to %.2f; from there out to 3c %.1f clocks" % (*over, *lean, *warm, way)


def k6(mut=False):
    """does the place outlive its own passing?  round, slow, no heat in or out"""
    folds = []
    for x in (.02, .22, PI / 2, 8.):
        g, R, T = fit(x)
        z, s0 = x * T, lc(x) - x * math.tanh(x)

        def V(q):
            a, b = 1e-14, 400.
            if mut:
                y = x
            else:
                for _ in range(200):
                    m = (a + b) / 2
                    a, b = (m, b) if lc(m) - m * math.tanh(m) > s0 * q**-3 else (a, m)
                y = (a + b) / 2
            return 1 - 1 / (R * q)**2 - (ROOM * z * math.tanh(y) * R * q / 6)**2
        h = 2e-3 * min(1, 30 * g * g)
        c2 = -(V(1 + h) - 2 * V(1) + V(1 - h)) / (h * R)**2 / 2
        folds.append(math.sqrt(max(c2, 0)) * (PI / 2) / z)
    ok = all(8 < f < 10 for f in folds)
    return ok, "e-folds off its place while each bit passes once: %.1f, %.1f, %.1f, %.1f (hair, 44 clocks, heat's own " \
               "rate, coin)" % tuple(folds)


def k7(mut=False):
    """'once in 2.4 clocks on the face itself': that is 4 E on a scale, and a scale asks for it at 1.41 c only"""
    E = 1.5 * LN2 * N / (2 * PI)
    plain = N * (PI / 2) / (4 * E)
    scale = lambda g: 4 * g * g / (1 - g * g)           # E, skin at pace g
    g = math.sqrt(.5) * (.9 if mut else 1)
    R = 1 / math.sqrt(1 - g * g)
    one = plain * R**3
    ok = near(plain, 2.373, 1e-3) and near(scale(g), 4) and near(one, 6.71, 2e-3) and scale(1e-6) < 1e-11
    return ok, "%.2f clocks for N bits; a scale reads %.2f E at pace %.3f, %.0e at pace 1e-6; at 1.41 c once in %.1f " \
               "clocks, %.1f with both faces' bits" % (plain, scale(g), g, scale(1e-6), one, 2 * one)


def k8(mut=False):
    """where '1 in 1e14' comes from, and what spare bits make of it"""
    all_ = [math.sqrt(n) * PI / 2 for n in (QUANTA, N)]
    miss = 2 / PI * math.sqrt(1e-4)                     # one in 1e4 left behind
    lost = math.cos(PI / 2 * (1 + (2 * miss if mut else miss)))**2
    price = 1.0013**(2 / 3) - 1
    ok = 9e13 < all_[0] < 1.1e14 and near(lost, 1e-4, 1e-3) and price < 1e-3
    return ok, "for not one quantum (bit) left: 1 in %.1e (%.1e); for 1 in 1e4 left: 1 in %.0f, spare bits 1.0013 " \
               "times (READ), %.0e E more" % (*all_, 1 / miss, price)


def k9(mut=False):
    """the order's leaving on the hole's own lines, and what room it needs meanwhile"""
    t = [[4 * N * LN2 / n / (1 if mut else k) for n in e] for e, k in zip(LINES, KINDS)]
    sec = [[x * s for x in e] for e, s in zip(t, CLOCK)]
    lean = [[x / 2e18 for x in e] for e in t]
    gap = [e[0] / (6.844 / PACE) for e in t]
    part = 5e-6
    energy = 1 - (1 - part)**(2 / 3)
    half = 1 - .5**(2 / 3)
    ok = 3.6e18 < t[0][0] < 3.7e18 and lean[0][1] < 10 < lean[1][0] and energy < 4e-6 and near(half, .37, .01)
    return ok, "clocks %.1e to %.1e; %.1e to %.1e; s %.1e to %.1e; %.1e to %.1e; e-folds of 797's lean %.1f to %.1f; " \
               "%.0f to %.0f (10 borne); over the paying stroke %.0e; %.0e times; with 5e-6 of the order out at most " \
               "%.1e of E may be, with half of it %.2f" % (*t[0], *t[1], *sec[0], *sec[1], *lean[0], *lean[1], *gap,
                                                           energy, half)


def lane(hand, charge, field, n=30):
    """which way the lowest state of one hand of charge runs along the line: slope of its energy, by a matrix"""
    s = 1 if charge * field > 0 else -1
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    up, dn = np.array([[0, 1], [0, 0]]), np.array([[0, 0], [1, 0]])
    ladder = a if s > 0 else a.T                        # Pi_x + i Pi_y lowers for one sign and raises for the other
    level = np.kron(np.arange(n), np.ones(2))

    def low(k):
        H = hand * (np.kron(np.eye(n), np.diag([k, -k])) + math.sqrt(2) * (np.kron(ladder.T, up) + np.kron(ladder, dn)))
        w, v = np.linalg.eigh(H)
        i = max((j for j in range(2 * n) if abs(abs(w[j]) - abs(k)) < 1e-9), key=lambda j: -(v[:, j]**2 @ level))
        return w[i]
    return round((low(.3) - low(.2)) / .1)


def k10(mut=False):
    """charge in one hand has one way along a line: in at ours, out at n's; to come out at ours it needs the other"""
    ours, theirs = -1, +1                               # field against 'outward': in here, out there
    if mut:
        theirs = -1
    right = [lane(+1, q, b) for q, b in ((+1, ours), (+1, theirs))]
    anti = [lane(-1, -1, b) for b in (ours, theirs)]    # its opposite: other charge, other hand
    left = [lane(-1, +1, b) for b in (ours, theirs)]
    ok = right == [-1, 1] and anti == right and left == [1, -1]
    film = lane(+1, +1, -ours)                          # film alone: lines turn, hand stays
    both = lane(-1, +1, ours)                           # film and every charge's sign: lines stay, the hand turns
    ok &= film == both == 1
    return ok, "one hand, either charge: outward %+d at ours, %+d at n's; the other hand %+d, %+d.  Out at ours: with " \
               "the lines turned, or in the other hand" % (*right, *left)


def k11(mut=False):
    """colour and lines are two things: the lines' weight and pull go by their square, their count can't change"""
    rng = np.random.default_rng(11)
    off = 0
    for _ in range(100):
        F = rng.normal(size=(5, 5))
        F = F - F.T
        eta = np.diag([-1., 1, 1, 1, 1])
        S = lambda A: A @ eta @ A.T - eta * np.sum((eta @ A @ eta) * A) / 4
        G = F.copy()
        G[0] *= -1                                      # film: the draw's part keeps, the lines' part turns, or both
        G[:, 0] *= -1
        T1, T2 = S(F), S(G if mut else -F)
        off = max(off, np.abs(T1 - T2).max())
    ok = off < 1e-12
    return ok, "weight, push and pull of the lines are the same with every line turned (off %.0e): a face may be " \
               "black or white with the lines as they are" % off


MINE = {14: "no", 17: "no", 22: "yes", 25: "yes", 27: "part", 29: "no", 34: "no", 37: "no", 38: "no", 39: "no"}
MORE = {5: "no", 6: "no", 12: "part"}


def table():
    for p in (os.path.join(HERE, "FLIP-841.tsv"), os.path.join(HERE, "..", "FLIP-841.tsv"),
              *glob.glob("/home/*/*/research/warp-drive/docket68/FLIP-841.tsv")):
        if os.path.exists(p):
            return {int(r["nr"]): r for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}
    return None


def k12(mut=False):
    """ten rows drawn by lot and judged; the tally by the page's own rule"""
    rows = table()
    if rows is None:
        return True, "SKIPPED: the page's table isn't here"
    # the page has since taken over these five judgements; its first ones are put back here, to test the difference
    first = {5: "yes", 6: "yes", 12: "no", 17: "part", 22: "part"}
    rows = {n: dict(r, owed_here=first.get(n, r["owed_here"])) for n, r in rows.items()}
    drawn = sorted(random.Random(841).sample(range(1, 40), 10))
    differ = [n for n in drawn if rows[n]["owed_here"] != MINE[n]]
    new = {n: r["owed_here"] for n, r in rows.items()}
    new.update({n: MINE[n] for n in drawn})
    new.update({} if mut else MORE)
    tally = [sum(v == k for v in new.values()) for k in ("no", "part", "yes")]
    full = [n for n, v in new.items() if v == "yes"]
    ok = drawn == sorted(MINE) and differ == [17, 22] and tally == [25, 9, 5]
    return ok, "drawn %s; I differ at %s; with 5, 6, 12 put right too: none %d, part %d, in full %d (%s)" % (
        " ".join(map(str, drawn)), differ, *tally, " ".join(map(str, full)))


QUOTES = [
    (106, "upon the corridor closing the bits are then held only at the horizon of position 2"),
    (136, "the bits are absorbed by position 2, and rebuild is likely instantaneous"),
    (148, "matter at position 2 can rearrange to accommodate the README"),
    (764, "so that the README lands and sticks at position n"),
    (785, "I would image that what ever the rest energy of the geometric object"),
    (101, "I suspect that a corridor can be made under the same conditions used to make one larger"),
    (773, "just the direction of the corridor is different"),
    (832, "an instant for/at the sign flip"),
    (432, "the energy is there at the opening. It is the README itself."),
]


def k13(mut=False):
    """M's words that CHECK-FLIP-841.md leans on, each in its own item"""
    p = glob.glob("/home/*/*/research/warp-drive/docket68/M-RULINGS-2026-10-03.md") + glob.glob(
        os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md"))
    if not p:
        return True, "SKIPPED: the rulings aren't here"
    t = open(p[0], encoding="utf-8").read().split("\n")
    at = [(int(m.group(1)), i) for i, l in enumerate(t) for m in [re.match(r"(\d{1,3})\. +\*\*", l)] if m]
    text = {}
    for k, (n, i) in enumerate(at):
        text[n] = re.sub(r"\s+", " ", " ".join(t[i:at[k + 1][1] if k + 1 < len(at) else len(t)]))
    bad = [n for n, q in QUOTES if q not in text.get(n + (1 if mut else 0), "")]
    return not bad, "all %d stand in their items" % len(QUOTES) if not bad else "not found: %s" % bad


def k14(mut=False):
    """which place goes with which stroke, and from which height on it outlives its own passing (estimate)"""
    heavy = 1.5 * LN2 * N / (2 * PI)                    # E in units of h/2pi over a clock
    out, spare = [], []
    for t in (44., 64.):
        a, b = 1e-3, 1.
        for _ in range(200):
            m = math.sqrt(a * b)
            g, R, T = fit(m)
            a, b = (m, b) if (PI / 2) / (m * T * g) > t else (a, m)
        g, R, T = fit(a)
        stay = (1 - math.sqrt(1 - math.tanh(a)**2)) / 2
        jitter = 1 / math.sqrt(2 * 1.2 * 4 * g * heavy)
        out.append((R, g, 1 / stay))
        spare.append(math.log(g / jitter))
    room = lambda g: math.log(g * math.sqrt(2 * 1.2 * 4 * g * heavy))
    least = min(g for g in np.geomspace(1e-10, .1, 400) if room(g) > 8.7)
    if mut:
        least = PACE
    ok = 1.012 < out[0][0] < 1.013 and 1.005 < out[1][0] < 1.006 and spare[0] > 20 and 5e-8 < least < 3e-7
    ok &= room(PACE) < 2
    return ok, "44 clocks at %.4f c (pace %.2f, one bit in %.0f stays), 64 at %.4f c (%.2f, one in %.0f); jitter " \
               "leaves %.0f e-folds there, %.1f one least length up; 9 are enough from pace %.0e on, %.0f least " \
               "lengths" % (*out[0], *out[1], spare[1], room(PACE), least, least / PACE)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def main():
    t0, name = time.time(), lambda f: f.__name__.upper()
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            try:
                bad = not f(True)[0]
            except Exception:                           # a broken copy may break the sum itself
                bad = True
            caught += bad
            print("%-4s %s" % (name(f), "caught" if bad else "NOT CAUGHT"))
        print("%d of %d broken copies caught, %.1f s" % (caught, len(CHECKS), time.time() - t0))
        return 0 if caught == len(CHECKS) else 1
    good = True
    for f in CHECKS:
        ok, msg = f()
        good &= bool(ok)
        print("%-4s %s %s" % (name(f), "ok  " if ok else "FAIL", msg))
    print("%s, %.1f s" % ("all good" if good else "FAILED", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
