#!/usr/bin/env python3
"""whole_charge.py -- items 709 and 710: magnetism in whole charges, and one pole that tells both.

M, 709: "magnetism only moves in whole charges - this is the key".  M, 710: "Every bond is dictated by a charge thus can
state every other pole in the chain. So to observe one pole is to observe both".

  W0 (read) M's words 709, 710, 146, 432 and 679.
  W1 (computed, exact) A whole magnetic charge that passes a whole electric charge Z at a distance b pushes it
     sideways by Z hbar/b, and turns it about its own track by Z hbar, a whole number at any distance. How fast or how
     heavy it is doesn't matter (Dirac: e g = h).
  W2 (computed) The key in 709. A whole number can be read exactly with an instrument that isn't exact. Count charge
     in cells of 0.5 A, 5.6e29 of them for a body. If each reading is off by less than 0.04 of a unit as a rule, not
     one of them all rounds to the wrong whole number. A place, or any number that can take every value, can never be
     read so. That is how 146's "no tolerance" can be met by a real record.
  W3 (computed, exact for one bare charge) The count can't leak. The electric lines through the walls of a cell say
     how much charge is inside. When a charge crosses from one cell to the next during a record, the two shares always
     add up to it. For whole atoms that needs more: the reading has to tell nuclei from electrons, since a neutral
     atom sends no lines out, and neighbouring cells have to be compared. This is for a field in place, not for
     charges sent through.
  W4 (computed; estimate) Charges sent through a body. One for each square Angstrom of it is 3e19 of them, at rest 0.3
     % of the trip at the largest l and 2 % at the smallest. Each loses 1 part in 1,400 on the way, so no atom is in
     another's shade. Pass for pass they leave a fortieth of light's heat, and that still ends the body.
  W5 (computed; estimate) To lag behind light by no more than a thousandth of a bond's life over 25 cm takes 460 times
     their rest energy: 1.5 trips a pass at the largest l. That is a choice and not a need: a sheet faster than every
     atom meets each once. What is lost by being slower is that light from atoms already struck runs ahead.
  W6 (computed on models) One pole tells the other, in part. Each water has two hydrogens. If bonds go unread, that
     restores some of them. Passes until no hydrogen of the body is left in doubt: 64 with no rule; 10 in perfect ice,
     where each water gives two bonds and takes two; about 31 in warm water, if the oxygens alone say who is bonded to
     whom; 44 with water's own ions counted; and 64 again if the hydrogen itself is what says so.
  W7 (computed on a model) The code of 702 uses the rule already. A bond's direction costs it 0.4 bits on ice's
     network, not 1. The least is 0.29, so at least three bonds in ten have to be read.
  W8 (computed) The charges are the lamp and not the film. To hold the README themselves they'd have to be 3e27 left
     standing, 3e5 trips' worth. What would carry the answer out of the middle of a body is open.

READ: the electrons' density at rest fixes every nucleus, its place and its kind (Hohenberg and Kohn's theorem, in later
accounts); a charge's loss in water, about 13 GeV a cm at 100 times its rest energy (a review, by search).
ASSUMED: 675 to 677's magnetic charges, 454 TeV at the largest l and as 1/sqrt(l) below it, which are theorized (row
MB); a body 25 cm deep and 0.28 m^2 across; noise shaped like a bell in W2; 0.37 unmet in one pass, taken over from light
and not worked for charges; in W6 warm water's model, with 1 to 5 bonds for 1, 10, 37, 46 and 6 in 100, and 1.8e-9 of
each ion.  Two skeptics' corrections are in (BULKSCAN-708.md, section 6).
python3 whole_charge.py [--selftest | --mutants]
"""
import math
import os
import random
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import body_bits as bb  # noqa: E402
import body_now as bn  # noqa: E402

HBAR, HP, C, E, ME = 1.054571817e-34, 6.62607015e-34, 299792458.0, 1.602176634e-19, 9.1093837e-31
E0 = 8.8541878128e-12
A, DEPTH, ACROSS = 1e-10, 0.25, 0.28
WATERS, HYDROGENS, N = 1.40e27, 4.2e27, 2.5e28
CHARGE = 454e12 * E                                      # J at the largest l (677)
LOSS = 13e9 * E / 1e-2                                   # J/m in water (READ)
LIGHT_HEAT = 4e15                                        # J, a flash that misses no hydrogen (scan_707.py)
BOND = 2e-12
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("magnetism only moves in whole charges - this is the key" in item(709)
            and "So to observe one pole is to observe both" in item(710) and "no tolerance at all" in item(146)
            and "in the form of a binary interaction" in item(432)
            and "opposite charge must also be present" in item(679))


def push(v, b=A, z=1):
    """W1: the electric field of a magnetic charge h/e running past at v, times Z e, added up over the pass"""
    g = HP / E
    if MUT.get("half"):                                   # the mutant: half a charge
        g /= 2
    gam = 1 / math.sqrt(1 - v ** 2)
    x = np.sinh(np.linspace(-25, 25, 200001)) * b / gam   # places along the track, close together near the charge
    f = z * E * g * v * C * gam * b / (4 * math.pi * (gam ** 2 * x ** 2 + b ** 2) ** 1.5)
    dt = np.diff(x) / (v * C)
    return float(((f[1:] + f[:-1]) / 2 * dt).sum())


def through(q, lo, hi):
    """W2: the lines of a unit charge at q through the walls of a box, over the whole: 1 inside, 0 outside"""
    tot = 0.0
    for ax in range(3):
        o = [i for i in range(3) if i != ax]
        for side, wall in ((-1, lo[ax]), (1, hi[ax])):
            d = (wall - q[ax]) * side
            s = 0.0
            for i, u in ((-1, lo[o[0]] - q[o[0]]), (1, hi[o[0]] - q[o[0]])):
                for j, w in ((-1, lo[o[1]] - q[o[1]]), (1, hi[o[1]] - q[o[1]])):
                    s += i * j * math.atan2(u * w, d * math.sqrt(u * u + w * w + d * d)) if d > 0 else (
                        -i * j * math.atan2(u * w, -d * math.sqrt(u * u + w * w + d * d)))
            tot += s * (0.99 if MUT.get("leak") and ax == 0 else 1)
    return tot / (4 * math.pi)


def walls():
    """a charge that crosses the wall between two cells during one record: each cell's reading, averaged over it"""
    a, b = [], []
    for k in range(400):
        q = (-0.05 + 0.13 * (k + 0.5) / 400, 0.4, 0.3)
        a.append(through(q, (-1, 0, 0), (0, 1, 1)))
        b.append(through(q, (0, 0, 0), (1, 1, 1)))
    a, b = np.array(a), np.array(b)
    return float(np.abs(a - a.round()).max()), float(a.mean()), float(b.mean()), float(np.abs(a + b - 1).max())


def noise(cells):
    """W2: how far off a reading may be, as a rule (one sigma of a bell curve), so that no cell rounds wrong"""
    s = 0.2
    while math.erfc(0.5 / s / math.sqrt(2)) * cells > 1:
        s -= 0.0005
    return s


def warm(rng, L=4, broken=0.17, extra=0.062, share=0.15):
    """W6: warm water on the model: bonds broken, their hydrogens left loose, and some full waters given a fifth bond"""
    n, pairs = bb.diamond(L)
    e = bb.orient(n, bb.switch(n, pairs, share, rng), rng)
    keep = [x for x in e if rng.random() >= broken]
    give, nb, old = [0] * n, [set() for _ in range(n)], [set() for _ in range(n)]
    for a, b in e:
        old[a].add(b); old[b].add(a)
    for a, b in keep:
        give[a] += 1; nb[a].add(b); nb[b].add(a)
    made = tries = 0
    while made < extra * n and tries < 200 * n:
        tries += 1
        v = rng.randrange(n)
        if len(nb[v]) != 4:
            continue
        c = [x for u in old[v] for x in old[u] if x != v and x not in nb[v] and give[x] < 2 and len(nb[x]) < 4]
        if c:
            x = rng.choice(c)
            keep.append((x, v)); give[x] += 1; nb[x].add(v); nb[v].add(x); made += 1
    return n, keep, [2 - g for g in give]


def doubts(nets, top=5):
    """W6: sets of unread hydrogens that leave a doubt when each water has two and the oxygens say who is bonded: a run
    of bonds that ends at a water with a loose hydrogen.  By how many hydrogens they hold, for each water"""
    c, tot = {}, 0
    for n, e, loose in nets:
        tot += n
        out = [[] for _ in range(n)]
        for a, b in e:
            out[a].append(b)
        for v in range(n):
            runs = [(v,)]
            for k in range(1, top):
                runs = [q + (u,) for q in runs for u in out[q[-1]] if u not in q]
                c[k + 1] = c.get(k + 1, 0) + sum(loose[q[-1]] for q in runs)
    return {k: x / tot for k, x in c.items()}


def rings(rng, share, L=4, top=8):
    """W5: closed rings of bonds that all point one way round, by length, for each molecule"""
    n, pairs = bb.diamond(L)
    out = [[] for _ in range(n)]
    for a, b in bb.orient(n, bb.switch(n, pairs, share, rng) if share else pairs, rng):
        out[a].append(b)
    found = {k: 0 for k in range(3, top + 1)}
    for v in range(n):
        paths = [(v,)]
        for k in range(1, top + 1):
            nxt = []
            for q in paths:
                for u in out[q[-1]]:
                    if u == v and k >= 3:
                        found[k] += 1
                    elif u > v and u not in q:
                        nxt.append(q + (u,))
            paths = nxt
    return {k: x / n for k, x in found.items()}


def passes(ring):
    """how many passes until fewer than one ring in the body is unread all the way round; a pass misses e^-1"""
    m = 1.0
    while WATERS * sum(x * math.exp(-m * k) for k, x in ring.items()) > 1:
        m += 0.1
    return m


def compute():
    o = {"words": words(), "push": [push(v) / (HBAR / A) for v in (0.1, 0.5, 0.99)]}
    o["eight"] = push(0.5, z=8) / (HBAR / A)
    o["electron"] = (HBAR / A) ** 2 / (2 * ME) / E
    o["walls"] = walls()
    trips = [bn.hole(N, x)["kg"] * C ** 2 for x in (bn.tr.TOP, bn.tr.LOW)]
    weight = [CHARGE, CHARGE * math.sqrt(bn.tr.TOP / bn.tr.LOW)]
    n = ACROSS / A ** 2
    o["sheet"] = (n, [n * w / t for w, t in zip(weight, trips)], LOSS * DEPTH / weight[0], n * LOSS * DEPTH)
    gam = math.sqrt(DEPTH / (2 * C * BOND / 1000))
    o["lag"] = (gam, [gam * x for x in o["sheet"][1]])
    rng = random.Random(710)
    d = doubts([warm(rng) for _ in range(12)])
    ions = 2 * 3.5 * 1.8e-9
    o["passes"] = (math.log(HYDROGENS), passes(rings(rng, 0.0)), passes(d), passes({**d, 1: ions}))
    o["noise"] = noise(0.07 / (0.5e-10) ** 3 * (1e6 if MUT.get("fine") else 1))
    ice = bb.networks()["ice"]
    o["direction"] = ice["spent"]["direction"] / ice["bonds"]
    cells = 0.07 / (0.5e-10) ** 3
    k = 1e27
    for _ in range(60):
        k = N / math.log2(math.e * cells / k)
    o["film"] = (k, k * weight[0] / trips[0])
    return o


def checks(o):
    r = [("W0", "read", "M's words", o["words"])]
    r.append(("W1", "computed, exact", "the push of one whole charge, in hbar/b: %s at 0.1, 0.5 and 0.99 of light; past "
              "Z = 8, %.4f; an electron 1 A off gets %.1f eV" % (
                  ", ".join("%.4f" % x for x in o["push"]), o["eight"], o["electron"]),
              all(abs(x - 1) < 1e-3 for x in o["push"]) and abs(o["eight"] - 8) < 1e-2))
    w = o["walls"]
    r.append(("W2", "computed", "a reading may be off by %.3f of a unit as a rule, and all 5.6e29 cells still round to "
              "the right whole number" % o["noise"], 0.042 < o["noise"] < 0.045))
    r.append(("W3", "computed, exact", "a cell's walls read a whole number to %.0e; a bare charge that crosses during a "
              "record reads %.2f and %.2f, always 1 together to %.0e" % w,
              w[0] < 1e-9 and w[3] < 1e-9 and 0.3 < w[1] < 0.5))
    s, q = o["sheet"], o["passes"]
    like = LIGHT_HEAT / q[0] / s[3]
    r.append(("W4", "estimate", "one a square A: %.0e charges, %.1f %% of the trip at the largest l, %.0f %% at the "
              "smallest; each loses 1 part in %.0f; %.0e J left in the body, 1/%.0f of light's for a pass" % (
                  s[0], 100 * s[1][0], 100 * s[1][1], 1 / s[2], s[3], like),
              s[1][0] < 0.01 and s[1][1] < 0.05 and s[2] < 1e-3 and 30 < like < 60))
    r.append(("W5", "estimate", "to lag by 2e-15 s in 25 cm: %.0f times the rest energy, %.1f trips a pass at the "
              "largest l, %.0f at the smallest" % (o["lag"][0], *o["lag"][1]),
              400 < o["lag"][0] < 500 and o["lag"][1][0] > 1))
    r.append(("W6", "computed on models", "passes until none is in doubt: %.0f with no rule, %.0f in ice, %.0f in warm "
              "water, %.0f with its ions; at rest %.0f to %.0f %% of the trip at the largest l" % (
                  *q, 100 * q[2] * s[1][0], 100 * q[3] * s[1][0]), q[1] < 12 and 28 < q[2] < 34 and 40 < q[3] < 48))
    r.append(("W7", "computed on a model", "the code spends %.2f bits on a bond's direction" % o["direction"],
              0.29 < o["direction"] < 0.5))
    r.append(("W8", "computed", "to hold the README themselves: %.0e charges, %.0e trips" % o["film"],
              o["film"][1] > 1e4))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    all_ = (("half", "half a magnetic charge"), ("fine", "cells a million times as many"),
            ("leak", "a wall that lets lines slip"))
    got = 0
    for m, what in all_:
        MUT.clear(); MUT[m] = True
        bad = not selftest(True)
        got += bad
        print("mutant %-5s %s (%s)" % (m, "caught" if bad else "MISSED", what))
    MUT.clear()
    print("%d/%d caught" % (got, len(all_)))
    return got == len(all_)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
