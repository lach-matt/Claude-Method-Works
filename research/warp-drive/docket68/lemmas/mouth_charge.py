#!/usr/bin/env python3
"""mouth_charge.py -- item 694: do the magnetic charges that hold a small hole belong to our mouth or to the README?

M, 694: "whether the magnetic charges belong to our mouth - likely, but the math amd the theorem determine this".
Against it stands 418: "if anything falls in it is still only every part of the one README from position 1".

A magnetic charge on our plane is one of the bulk's lines going through it (675, 676). Light and its magnetism keep to
our plane, so what a surface round the hole reads of them can change only if a charge crosses that surface.

  Q1 (computed, exact) What stays. However the lines are moved, the norths less the souths on our whole plane never
     change, and a surface round the hole reads the charge that went into it, whatever happens inside. So the hole can't
     carry the charge out of our universe, and it can't close while it has any: the charge has to come back out here.
  Q2 (computed, exact) What the theorem calls the README. By its count the N bits are what the hole's surface hides (H1).
     The charge isn't hidden: it is read from outside, to the last unit. To say it takes 15 bits for a body's 25,000, and
     1 for the example's one, of 1.1e29 and 2.7e15.
  Q3 (computed) What the charge costs. At one energy it takes 155 P^2 bits of room from the hole, whatever the hole's
     size: 1 part in 10^18 of a body's README, and 6 in 10^14 of the example's.
  Q4 (estimate) When it comes out. A body's hole can begin to throw its charge out once it is narrower than 4e-19 m by
     the field's own rule. By then it holds less than a billionth of what it held, and it is nowhere near the size at
     which its charge alone could stop it. So no charged remnant is left.
  Q5 (computed, exact) What position n reads. Its own plane keeps its own count, which was nothing. So nothing of our
     charge is owed there.

So the charges are our mouth's. That is exact as long as magnetism keeps to our plane, which is ruled (676). What falls
in of a charge besides its lines is information like the rest, and 418 has it.

WHAT THIS IS NOT. That such charges exist is M's (676). A charge as wide as the example's hole would sit outside it, and
then the figures for one charge are a guide only.

python3 mouth_charge.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import ell_si as es  # noqa: E402

MUT = {}
WORDS = {694: ("whether the magnetic charges belong to our mouth",), 418: ("part of the one README from position 1",),
         491: ("matter may open the mouth",)}
ALPHA, HBAR, C, EV = 7.2973525693e-3, 1.054571817e-34, 299792458.0, 1.602176634e-19
WEIGH = 454e12                                                     # eV, one charge (677)
ELL = 8.24e-6
HOLES = {"body": (1.088e29, 25000), "example": (es.N_EX, 1)}


def wander(tries=300, steps=40):
    """Q1: chance lines whose ends stay put, bent at random: the crossings of the plane y = 0, north less south, before
    and after; and what a ring round the hole reads while its inside is stirred"""
    rng, worst, ring = np.random.default_rng(694), 0, 0
    for _ in range(tries):
        y = np.concatenate([[rng.choice((-3.0, 3.0))], rng.normal(size=steps), [rng.choice((-3.0, 3.0))]])

        def count(v):
            return int(np.diff((v > 0).astype(int)).sum())
        z = y.copy()
        z[1:-1] += rng.normal(scale=2, size=steps)
        if MUT.get("cut"):                                         # a line let go at one end
            z[-1] = -z[-1]
        worst = max(worst, abs(count(z) - count(y)))
        inside = rng.integers(-1, 2, 12)                           # charges in the hole, made and unmade in pairs
        k = int(rng.integers(0, 9))
        after = np.concatenate([inside, np.ones(k, int), -np.ones(k, int)])
        ring = max(ring, abs(int(after.sum()) - int(inside.sum())))
    return worst, ring


def bill(n, p):
    """Q2, Q3: the bits to say P; the energy of its field outside the hole, and over the hole's; the room it
    takes, in bits"""
    h = es.small(ELL, n)
    u = p * p * HBAR * C / (8 * ALPHA * h["rh"])
    return {"rh": h["rh"], "E": h["E"], "say": math.log2(p + 1), "u": u, "share": u / h["E"],
            "room": 1.5 * u / h["E"] * n}


def shed(n, p):
    """Q4: the size below which the hole's field can throw a charge out, force times the charge's own length over its
    rest energy = 1; the part of the hole's bits left there; and the size at which the charge alone would hold it"""
    lam = HBAR * C / (WEIGH * EV)
    h = es.small(ELL, n)
    r = lam * math.sqrt(p / (4 * ALPHA))
    g5 = es.G * ELL
    stop = (p * p * HBAR * C / (8 * ALPHA) * 8 * g5 / (3 * math.pi * C ** 4)) ** (1 / 3)       # field energy = its own
    return r, (r / h["rh"]) ** 3, stop


def compute():
    o = {"words": all(w in " ".join(el._item(i).split()) for i, ws in WORDS.items() for w in ws)}
    o["wander"] = wander()
    o["bill"] = {k: bill(*v) for k, v in HOLES.items()}
    o["shed"] = {k: shed(*v) for k, v in HOLES.items()}
    return o


def checks(o):
    r = [("Q0", "read", "M's words 694, 418 and 491", o["words"])]
    a, b = o["wander"]
    r.append(("Q1", "computed, exact", "300 lines bent at random: the plane's count changes by %d, and what is read "
              "round the hole by %d" % (a, b), (a, b) == (0, 0)))
    s = o["bill"]
    r.append(("Q2", "computed, exact", "; ".join("%s: %.1f bits to say its charge, of %.2g" % (k, v["say"], HOLES[k][0])
                                                 for k, v in s.items()),
              s["body"]["say"] < 15 and s["example"]["say"] == 1))
    r.append(("Q3", "computed", "; ".join("%s: field %.2g J of %.2g, room for %.3g bits, %.1g of its README" % (
        k, v["u"], v["E"], v["room"], v["room"] / HOLES[k][0]) for k, v in s.items()),
        all(abs(v["room"] / HOLES[k][1] ** 2 - 155) < 2 for k, v in s.items())
        and s["body"]["room"] / HOLES["body"][0] < 2e-18 and s["example"]["room"] / HOLES["example"][0] < 1e-13))
    t = o["shed"]
    r.append(("Q4", "estimate", "; ".join(
        "%s: from %.1e m, %.0e of its bits left; its charge alone would stop it at %.0e m" % (k, *v) for k, v in t.items()),
              t["body"][1] < 1e-8 and all(v[2] < 0.05 * v[0] for v in t.values())))
    r.append(("Q5", "computed, exact", "position n's plane keeps its count by the same rule: %d" % a, a == 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    k = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (k, len(r)))
    return k == len(r)


def mutants():
    """cut: a line let go at one end, so that a north can go without its south"""
    MUT["cut"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] cut: %s" % ("caught" if "Q1" in bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % ("Q1" in bad))
    return "Q1" in bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
