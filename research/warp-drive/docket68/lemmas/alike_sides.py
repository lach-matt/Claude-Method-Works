#!/usr/bin/env python3
"""alike_sides.py -- item 684: the same bulk on both sides of our plane, and how little then holds a hole on it.

At 670 the other side of our plane was position 2's bulk, bent half as hard as ours, and at 671 that lopsidedness pulled
every small hole off our plane.  M, 684: position 2, or at least position n, need not share our surface or our gravity.
On the board's reading the other side is the same bulk again (638's shape, 667's first row; 212, "the bulk is
everything").  Then the pull is exactly nothing (A1).  A hole at the middle of our plane is balanced, and not held: the
plane pushes it on by (4/15) of the cube of how far it has moved (A2), and our plane's thickness (673) pushes it on by
more, so a body's hole is off in 1e10 to 1e11 of its clocks (A4).  But a little magnetic charge makes a well there,
(12 pi/5) e^2 sigma r_h^3 deep (A3).  A body needs some 2e4 steps of it where the lopsided plane asked for 1.5e8; up to
2.5e6 if the known particles' part is as bad as it can be, and none if that part has the other sign (A5).  A bundle of
a magnet's lines presses in 1.3e8 (679), and a hole takes in about 2e4 by itself (A6).  [Item 697: it
takes one by itself, and the next always needs a push, charges_in.py.]  The bulk's own bend can hold a
hole with nothing added: from 4e31 bits up at the largest ell, and a body's if ell is below 50 nm or so, unless the
particles' part is bad (A10, a long extrapolation).  The example README goes from just short to level at the board's
8.24 um, and holds at any smaller ell (A8).  [Item 887: the bend's hold in A10 is pi/8 r_h/l, not 0.42: BEND-887.md.]
 [Item 823: A10 lets our plane's part shrink as ell^(1/3); by 659's law
it doesn't.  Read 27 nm for 50, and 6 with 706's count of a body: own_part_823.py.]

AGENT: a check in this session that had not seen these results found the same nothing for the pull, 4/15, 12 pi/5, the
same push from the thickness and 1.9e4 steps.  Two more found A10 while reading the register's rows.

Where position n then is (A9, exact).  In one still bulk whose walls all push outward, the stretch of space is one over
the largest of a set of straight-line functions.  That is a convex function, and a convex function has one lowest place.
Only there is gravity held.  So two universes that each hold their own gravity cannot be in one still stretch of bulk,
at any distance; 641's neighbour is in ours, and it shares our gravity.  274 (f_slab F4, F5) had it for planes that face
each other, and named the two homes that are left: beyond a horizon, or in a bulk of its own.

The rows (A11, deduced; AGENT).  With the same bulk on both sides and position n elsewhere, 83 of the register's 95 rows
stand, 10 need an argument the record does not have and 2 do not hold as worded: ROWS-684.md, data/alike_sides.json.

WHAT THIS IS NOT.  A3 to A7 take our plane as thin.  The well is about as wide as our plane is thick, so its depth is
good to a factor of a few and not better.  A10 carries 671's solver from 0.36 l down to 1e-10 l on one straight line.
That the other side is the same bulk again is a reading, and M's to rule.  Figures here are for G5 = G l, l = 10.607 um.

python3 alike_sides.py [--selftest | --mutants]
"""
import json
import itertools
import math
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import ell_pull as ep  # noqa: E402
import magnetic_rows as mr  # noqa: E402
import magnetic_weight as mw  # noqa: E402

MUT = {}
hc = mr.hc
ALPHA, HB, C, EV = hc.ALPHA, hc.HB, hc.C, hc.EV
WORDS = ("Yes, our own corridor, leave the magnetic one set aside.",
         "position 2 shares our surface and our gravity - i don't think so, or at least position n shouldn't have to "
         "share either.")
WEIGH = 454e12                                                    # eV, one step (677)
G = 6.6743e-11
SIZES = (1e20, 1e23, hc.BODY, 1e36)
ELL = 1.0607e-5
L_P = math.sqrt(HB * G / C ** 3)
OWN = {"none": 0.0, "strength one": -15 * L_P, "the most of its range": -400 * L_P, "the particles', at worst": -5e-30}


def pull(ratio):
    """A1: the pull off our plane between bulks of l and ratio l, in 4 pi sigma r_h^2 (671 H2)"""
    if MUT.get("lopsided"):
        ratio = 2.0
    return math.pi / 8 * (1 - 1 / ratio) / (1 + 1 / ratio)


def off(e, degrees):
    """A2: our plane's pull back on a hole moved this many degrees off its middle, with a field of e sigma at r_h"""
    return mr.meets(90 - degrees, e)[0] - pull(1.0)


def well(e):
    """A3: how deep the well is, in sigma r_h^3"""
    rows, work, best = [(0.0, -pull(1.0))], 0.0, 0.0
    for d in np.linspace(0, min(1.6 * math.degrees(math.sqrt(3 * e)), 74), 26)[1:]:
        c, y = mr.meets(90 - d, e)[:2]
        work += 4 * math.pi * (y - rows[-1][0]) * (c - pull(1.0) + rows[-1][1]) / 2
        rows.append((y, c - pull(1.0)))
        best = max(best, work)
        if rows[-1][1] < 0 and work < best:
            break
    return best


def hole(n_bits, ell=ELL):
    """a README's hole with the same bulk on both sides: radius, sigma, heat (J), the write in its clocks"""
    rh = (2 * n_bits * math.log(2) / math.pi ** 2 * HB * G / C ** 3 * ell) ** (1 / 3)
    return {"rh": rh, "sigma": 3 * C ** 4 / (4 * math.pi * G * ell ** 2), "heat": HB * C / (2 * math.pi * rh),
            "write": hc.WRITE * n_bits}


def steps(e, n_bits):
    """how many steps of magnetic charge, h/e of flux each, give a field of e sigma at r_h"""
    h = hole(n_bits)
    field = math.sqrt(2 * e * h["sigma"] / (hc.EPS * C ** 2))
    return field * 4 * math.pi * h["rh"] ** 2 / (2 * math.pi * HB / EV)


def own(rc, n_bits, ell=ELL):
    """how hard our plane's own part of gravity, a length r_c, holds a hole that has moved by a small angle, in
    4 pi sigma r_h^2 for each radian: (2/15) r_c l/r_h^2, 672's lower limit read backwards.  For a plane with a mean
    square thickness w^2 it is -(4/5)(w/r_h)^2, as if e were less by (w/r_h)^2 (AGENT)"""
    return 2 / 15 * rc * ell / hole(n_bits)["rh"] ** 2


def drift(n_bits, rc):
    """A4: the clocks an unheld hole stays.  Moved by x, it is pushed on by k(own x), k = (8/pi) r_h/l: it runs away
    from the size of one quantum's kick.  With no own part: its own heat's kicks, 1.6 a clock, add up at random"""
    h = hole(n_bits)
    if rc < 0:
        grow = math.sqrt(8 / math.pi * h["rh"] / ELL * -own(rc, n_bits))
        return math.log(1.5 * math.log(2) * n_bits / 5) / grow
    return (1.5 / math.sqrt(1.6) * 1.5 * math.log(2) * n_bits) ** (2 / 3)


def least(n_bits, rc=0.0, depth=2.4 * math.pi):
    """A5, A6: the steps whose well, beside our plane's own part, outlasts the write; the steps pressed in by a field of
    0.2 sigma, 679's bundle; the steps a hole takes in by itself, 4 alpha M r_h/(hbar c); half the well's width (m)"""
    h = hole(n_bits)
    warm = math.sqrt(math.log(0.15 * h["write"]) * h["heat"] / (depth * h["sigma"] * h["rh"] ** 3))
    e = warm - own(rc, n_bits) / 0.79
    takes = 4 * ALPHA * WEIGH * EV * h["rh"] / (HB * C)
    return steps(e, n_bits), steps(0.2, n_bits), takes, math.sqrt(3 * warm) * h["rh"]


def even(n_bits, count):
    """A7: how unlike the two sides may be before this many steps no longer hold it"""
    e = 0.2 * (count / steps(0.2, n_bits)) ** 2 - least_e(n_bits)
    return 2 / (3 * math.sqrt(3)) * (0.8 * e) ** 1.5 / math.sqrt(0.266) * 8 / math.pi if e > 0 else 0.0


def least_e(n_bits):
    return -own(OWN["strength one"], n_bits) / 0.79


def alone(rc, n_bits, ell=ELL, back=0.42):
    """A10: does our plane hold this README's hole with nothing added?  The bulk's bend pulls it back by back r_h/l a
    radian (671's solver at like sides, 0.28 to 0.64 l: 0.35 to 0.7), our plane's own part pushes it on, and what is
    left has to outlast the hole's heat.  Returns the well over what the write asks"""
    h = hole(n_bits, ell)
    hold = back * h["rh"] / ell + 2 / 15 * rc * ell / h["rh"] ** 2
    deep = math.pi * hold ** 2 / 0.27 * h["sigma"] * h["rh"] ** 3
    return math.copysign(deep, hold) / h["heat"] / math.log(0.15 * h["write"])


def limits(rc=-15 * L_P, worst=-5e-30):
    """A10: the least README held with nothing added at the largest l, with our plane's part at strength one and with
    the particles' at worst; and the largest l at which a body's hole is (r_c at strength one goes as l^(1/3))"""
    bits = [10 ** next(x for x in np.arange(29, 40, 0.01) if alone(v, 10 ** x) > 1) for v in (rc, worst)]
    ells = np.geomspace(ELL, 6.67e-10, 2000)
    small = next(x for x in ells if alone(rc * (x / ELL) ** (1 / 3), hc.BODY, x) > 1)
    return bits, small, alone(worst, hc.BODY, 6.67e-10)


def example(ell, bits=2.74e15):
    """A8: the example's hole in r0 and the unit of energy over its heat, for G5 = G ell"""
    rh = (2 * bits * math.log(2) / math.pi ** 2 * HB * G / C ** 3 * ell) ** (1 / 3)
    sigma = 3 * C ** 4 / (4 * math.pi * G * ell ** 2)
    r0 = math.sqrt(math.sqrt(math.pi / ALPHA) / (4 * math.pi * math.sqrt(sigma / (HB * C))))
    return rh / r0, 4 * math.pi * sigma * r0 ** 3 * 2 * math.pi * rh / (HB * C)


def held(ell, n=36, nz=16):
    a, (rh, unit) = mw.ratio(), example(ell)
    e = [mw.near(a, rh, 1, d, n, nz) + math.pi / 24 * rh * rh * d - pull(1.0) * rh * rh * d
         for d in (0.0, 1.3, 1.45)]
    return (max(e[1:]) - e[0]) * unit


def homes(tries=4000, a=0.3, ell=1.0):
    """A9: our cell at 0 and a second full cell with its own l, anywhere, in one still bulk: how often each of them is
    a lowest place of the whole, that is, holds its own gravity.  The mutant lets the wall between them pull inward."""
    rng, k8, both = random.Random(684), 1 / ell ** 2 + 3 / a ** 2, 0
    ours = [(s[0] / ell, s[1] / a, s[2] / a, s[3] / a) for s in itertools.product((1, -1), repeat=4)]
    for _ in range(tries):
        l2 = 10 ** rng.uniform(-0.4, 1.5)
        a2 = math.sqrt(3 / (k8 - 1 / l2 ** 2))
        there, c2 = [rng.uniform(-3, 3) for _ in range(4)], rng.uniform(-10, 30)
        at_there = 1 + max(sum(p * y for p, y in zip(s, there)) for s in ours)
        at_ours = c2 + abs(there[0]) / l2 + sum(abs(y) for y in there[1:]) / a2
        both += (1 < at_ours and c2 < at_there) if MUT.get("inward_wall") else (1 > at_ours and c2 > at_there)
    return both, [ep.neighbour(d)[2:] for d in (0.2, 1.0, 5.0)]


def compute(live=True):
    text = " ".join(el._item(684).split())
    with open(os.path.join(HERE, "data", "alike_sides.json"), encoding="utf-8") as f:
        saved = json.load(f)
    o = {"words": all(w in text for w in WORDS), "pull": (pull(2.0), pull(1.0)), "saved": saved["example"],
         "rows": saved["rows"],
         "well": {e: well(e) for e in (0.003, 0.01, 0.03)},
         "cube": [off(0.0, d) / math.radians(d) ** 3 for d in (4.0, 6.0, 10.0)],
         "back": [off(e, 1.0) / math.radians(1.0) / e for e in (0.01, 0.03)], "homes": homes()}
    if live:
        o.update({"drift": [drift(hc.BODY, OWN[k]) for k in ("strength one", "none")],
                  "body": {k: least(hc.BODY, v) for k, v in OWN.items()},
                  "least": {n: least(n, OWN["strength one"]) for n in SIZES}, "alone": limits(),
                  "register": mr.register(), "was": mr.before(),
                  "even": {s: even(hc.BODY, s) for s in (3e4, 1e6, 1.3e8)}, "held": held(8.24e-6)})
    return o


def checks(o):
    r = [("A0", "read", "M's words 684", o["words"])]
    r.append(("A1", "computed, exact", "the pull off our plane is %.4f with position 2's bulk on the other side, and %g "
              "with the same bulk on both" % o["pull"], abs(o["pull"][0] - math.pi / 24) < 1e-12 and o["pull"][1] == 0))
    r.append(("A2", "computed", "off its middle by an angle d, our plane pushes a bare hole on by %s d^3, and a field "
              "of e sigma pulls it back by %s e d" % (", ".join("%.3f" % -c for c in o["cube"]),
                                                 ", ".join("%.2f" % b for b in o["back"])),
              all(abs(-c / (4 / 15) - 1) < 0.02 for c in o["cube"]) and all(abs(b / 0.8 - 1) < 0.03 for b in o["back"])))
    d = {e: v / e ** 2 for e, v in o["well"].items()}
    r.append(("A3", "computed, numerical", "the well is %s e^2 sigma r_h^3 deep at e = %s" % (
        ", ".join("%.2f" % v for v in d.values()), ", ".join("%g" % e for e in d)),
              abs(d[0.003] / (2.4 * math.pi) - 1) < 0.03 and all(7 < v < 8.5 for v in d.values())))
    both, near = o["homes"]
    r.append(("A9", "computed, exact", "two universes that each hold their own gravity, in one still bulk: %d of 4000 "
              "tries; 641's neighbour is not a lowest place (%s against our 1)" % (
                  both, ", ".join("%.3g" % t for _, t in near)), both == 0 and all(t > u for u, t in near)))
    if "least" not in o:
        return r
    r.append(("A4", "estimate", "with no charge a body's hole is off our plane in %.0e of its clocks, or %.0e if our "
              "plane had no part of its own; its write takes 3e28" % tuple(o["drift"]),
              1e10 < o["drift"][0] < 1e12 and 1e18 < o["drift"][1] < 1e21))
    b = o["body"]
    r.append(("A5", "estimate", "a body needs this many steps of magnetic charge, by our plane's own part: " + "; ".join(
        "%s, %.1e" % (k, v[0]) for k, v in b.items()) + "; the well is %.0e m to each side" % b["none"][3],
              1e4 < b["none"][0] < b["strength one"][0] < 3e4 and b["the particles', at worst"][0] < b["none"][1] / 20))
    q = o["least"]
    r.append(("A6", "estimate", "needed, pressed in by 679's field, taken in by itself: " + "; ".join(
        "%.1e, %.1e, %.1e at %.0e bits" % (v[:3] + (n,)) for n, v in q.items()),
              all(v[1] > v[0] > v[2] > v[0] / 5 for v in q.values())))
    r.append(("A7", "estimate", "how unlike the two sides may be: " + ", ".join(
        "1 part in %.0e with %.0e steps" % (1 / v, k) for k, v in o["even"].items()), 0 < o["even"][3e4] < 1e-11))
    bits, small, worst = o["alone"]
    r.append(("A10", "estimate", "with nothing added our plane holds a README's hole from %.0e bits up (%.0e with the "
              "particles' part at its worst), and a body's at any l below %.0f nm (not with the worst: %.2g at 0.667 nm)"
              % (bits[0], bits[1], small * 1e9, worst), 1e31 < bits[0] < 1e32 < bits[1] < 1e37 and 2e-8 < small < 2e-7))
    rows = o["rows"]
    fail, owed = [[x["row"] for x in rows if x["now"].startswith(w)] for w in ("does not", "needs")]
    r.append(("A11", "deduced; AGENT", "%d rows, in the register's order: %d stand, %d need an argument, %d do " \
        "not hold as "
              "worded (%s)" % (len(rows), len(rows) - len(fail) - len(owed), len(owed), len(fail), ", ".join(fail)),
              [x["row"] for x in rows] == o["register"] and all(x["at671"] == o["was"][x["row"]] for x in rows)
              and (len(fail), len(owed)) == (2, 10)))
    s = {x["ell"]: x for x in o["saved"]}
    r.append(("A8", "computed, numerical", "the example README, held against asked: " + "; ".join(
        "%.2f um, %.1f against %.1f" % (1e6 * k, x["held"], x["asks"]) for k, x in s.items())
              + "; live on a coarser grid at 8.24 um, %.1f" % o["held"],
              s[1.0607e-5]["held"] < 32.4 and s[7.4e-6]["held"] > 33 and abs(o["held"] - s[8.24e-6]["held"]) < 1.5))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """the lopsided plane put back: there is a pull again; and a wall that pulls inward: then two universes fit"""
    caught = 0
    for m in ("lopsided", "inward_wall"):
        MUT[m] = True
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
        MUT.clear()
        caught += bool(bad)
        print("  [%s] %s: %s" % ("caught" if bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
