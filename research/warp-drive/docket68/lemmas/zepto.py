#!/usr/bin/env python3
"""zepto.py -- item 716: the zeptosecond, 1e-21 s, and the open questions about clocks and time.

M, 716: "And because we still have open questions about clocks and time, lets look at the zeptosecond and see how that
unit can help answer those questions."

  Z0 (read) M's words 716, 612, 97 and 146.
  Z1 (computed) The zeptosecond parts the work in two.  What a README names has its own rhythm, and none is quicker than
     about 3 zs (the innermost electrons of uranium, 18 for a whole turn; hydrogen's 24,000).  What the mouth does is
     quicker than 0.001 zs.
  Z2 (computed, exact) "One instant" for a read has a meaning that isn't picked.  Two atoms are on one surface that no
     signal runs along if they are read, records and all, within the time light takes from one to the other: 320 zs for
     an oxygen and its hydrogen, the nearest two in a body, and 247 for the two of a hydrogen molecule.  That is enough
     for 707's lemma to hold for a real record.  Under 709's rule for whole numbers less may do.
  Z2b (estimate) How far down it can go.  A look that ticks once in t needs h/4t (Margolus and Levitin, READ).  Near 1 zs
     that is the energy that makes an electron and its opposite, so their number in all isn't fixed.  For nuclei, where
     it would take one apart, 0.09 to 0.5 zs.  But already at 76,000 zs it is what strips hydrogen of its electron.  So
     every read this quick ends the original.
  Z2c (computed) The bill: h/t for each of 6.7e27 atoms has to be there, 1.4e13 J at 320 zs and 4e15 at 1.
  Z3 (computed) SCAN-707.md's record of 2.5e-17 s is 25,000 zs, some 80 times too long for that.  Light of 1 MeV beats
     once in 4 zs, and light of 13 keV in 320.
  Z4 (computed) What still moves in that time: a hydrogen goes 2e-15 m in 320 zs, a ten-thousandth of its own smear.  Of
     the body's bonds of water 1 in 10^7 changes.
  Z5 (computed, exact; standard) Each height has its own time.  In the Earth's pull two pixels one above the other part
     by g l/c^2: 1.2 zs in each second at the largest l, 0.00007 at the smallest.  A clock true to 1 zs in a second
     tells heights 9 micrometres apart, which is inside the window for l.
  Z6 (computed) But no clock finds l that way.  What l adds to a small mass's pull changes a clock by 1e-32 at the most.
  Z7 (computed) How many ticks a body's moments need.  As a whole it can't be told from itself sooner than 3e-28 s, or
     0.0000003 zs (Mandelstam and Tamm's bound, with the spread of its heat taken as the spread of its state).  So a
     second of it holds 3e27 moments at the most, 91 bits.
  Z8 (computed) The three steps of 715 in this unit: told apart after 4e5 to 1e8 zs, moved after 2e9.  A read in the
     window is quicker than both.  It finds a hydrogen before its neighbours have settled where it is.

READ (ZEPTO-716.md): light's 247 zs across hydrogen's molecule is computed from its size; what was measured in 2020 is a
shift in a pattern that fits it.  ASSUMED or standard: the innermost electron's time as hydrogen's over Z^2; a body's
heat 3.5 kJ/kg/K; 0.15 eV for a hydrogen; O-H 0.96 A.
python3 zepto.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
ZS = 1e-21
C, HP, HBAR, E, KB, G = 299792458.0, 6.62607015e-34, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 6.6743e-11
ME, AU = 0.51099895e6 * E, 2.4188843e-17                 # an electron's rest energy, J; hydrogen's own time, s
HH, OH = 0.741e-10, 0.958e-10                            # m
ELL = (0.667e-9, 10.607e-6)
MOUTH = (1.0e-18, 2.1348597775238649e-16)                # m, the open README's smallest and the settled one's largest
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{1,3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("lets look at the zeptosecond" in item(716) and "every witness cell carries it own time" in item(612)
            and "yes. But the \"clock\" is relative to each observer" in item(97) and "no tolerance at all" in item(146))


def apart(dx, dt):
    """Z2: two reads dx and dt apart: can a signal run from the one to the other? (interval squared, over dx squared)"""
    return 1 - (C * dt / dx) ** 2


def seen_by(dx, dt, v):
    """the time between the two reads for someone who moves by at v (over c)"""
    return (dt - v * dx / C) / math.sqrt(1 - v * v)


def pixel(l, g=9.80665):
    """Z5: how much faster the upper of two places l apart runs, exactly for a place held in the Earth's pull"""
    r, rs = 6.371e6, 2 * G * 5.9722e24 / C ** 2
    slow = lambda x: math.sqrt(1 - rs / x)
    return rs * l / (r * (r + l)) / (slow(r) * (slow(r + l) + slow(r)))


def small_mass(l, rho=19300.0):
    """Z6: what l adds to a gold ball's slowing of a clock at its face, at the ball's best size: 2 l^2/3r^2 of G m/r c^2,
    counted no nearer than r = l, where the law stops"""
    r = l
    return (2 / 3) * (4 / 3) * math.pi * r * r * rho * G / C ** 2


def compute():
    o = {"words": words()}
    o["named"] = {n: AU / z ** 2 / ZS for n, z in (("hydrogen", 1), ("oxygen", 8), ("iodine", 53), ("uranium", 92))}
    o["mouth"] = [r / C / ZS for r in MOUTH]
    top = [d / C / ZS for d in (OH, HH)]
    bottom = HP / (4 * 2 * ME) / ZS                      # h/4E at the energy that makes an electron and its opposite
    late = top[0] * (30 if MUT.get("late") else 0.9)     # the mutant: neighbours read 30 times too far apart in time
    both = [seen_by(OH, late * ZS, v) for v in (-0.99, 0.99)]
    o["window"] = (*top, bottom, apart(OH, late * ZS), both[0] * both[1])
    o["tick"] = HP / (4 * ZS) / E / 1e6
    o["other"] = [HP / (4 * x * E) / ZS for x in (13.6, 543.0, 2.22e6, 12.13e6)]
    o["bill"] = [HP / x * 6.7e27 for x in (top[0] * ZS, ZS)]
    beat = lambda ev: HP / (ev * E) / ZS
    o["light"] = (2.5e-17 / ZS, beat(1e6), HP / (top[0] * ZS) / E / 1e3)
    v = math.sqrt(2 * 0.15 * E * C ** 2 / (938.272e6 * E))
    o["moves"] = (v * top[0] * ZS, v * top[0] * ZS / 0.17e-10, top[0] * ZS / 2e-12)
    o["pixel"] = [pixel(x) / ZS for x in ELL] + [ZS * C ** 2 / 9.80665]
    o["small"] = small_mass(ELL[1])
    spread = 310 * math.sqrt(KB * 70 * 3500)
    o["told"] = math.pi * HBAR / (2 * spread)
    o["ticks"] = math.log2(1 / o["told"])
    o["steps"] = [x / ZS for x in (4e-16, 1e-13, 2e-12)]
    return o


def checks(o):
    r = [("Z0", "read", "M's words", o["words"])]
    n, m = o["named"], o["mouth"]
    r.append(("Z1", "computed", "zs: innermost electrons " + ", ".join("%s %.3g" % x for x in n.items())
              + "; the mouth's clock %.1e to %.1e" % tuple(m), min(n.values()) > 2.5 and max(m) < 1e-3))
    w = o["window"]
    r.append(("Z2", "computed, exact", "%.0f zs (O to H), %.0f (H to H); read %s then, and whoever moves by can find "
              "either first: %s" % (w[0], w[1], "apart" if w[3] > 0 else "in turn", w[4] < 0),
              319 < w[0] < 321 and 246 < w[1] < 248 and w[3] > 0 and w[4] < 0))
    v = o["other"]
    r.append(("Z2b", "estimate", "a tick of 1 zs needs %.2f MeV, and an electron with its opposite %.2f zs; hydrogen "
              "stripped %.0f, oxygen's inner shell %.0f, heavy hydrogen's nucleus apart %.2f, oxygen's %.2f" % (
                  o["tick"], w[2], *v), 1.0 < w[2] < 1.02 and v[0] > w[0] and v[3] < 0.1))
    r.append(("Z2c", "computed", "the bill: %.1e J at 320 zs, %.1e at 1" % tuple(o["bill"]), o["bill"][0] < 2e13))
    a = o["light"]
    r.append(("Z3", "computed", "707's record %.0f zs; light of 1 MeV beats once in %.1f; %.0f keV once in 320" % a,
              a[0] / w[0] > 70 and w[2] < a[1] < w[0]))
    v = o["moves"]
    r.append(("Z4", "computed", "in 320 zs a hydrogen goes %.1e m, %.0e of its smear; %.0e of the water's "
              "bonds change" % v,
              v[1] < 1e-3 and v[2] < 1e-6))
    p = o["pixel"]
    r.append(("Z5", "computed, exact", "two pixels part by %.1e to %.2f zs a second; 1 zs a second is %.1e m of "
              "height" % tuple(p),
              abs(p[1] - 1.157) < 0.01 and ELL[0] < p[2] < ELL[1]))
    r.append(("Z6", "computed", "what l adds to a gold ball's pull on a clock: %.0e" % o["small"], o["small"] < 1e-31))
    r.append(("Z7", "computed", "a body told from itself after %.1e s, so %.0f bits of moments a second" % (
        o["told"], o["ticks"]),
              90 < o["ticks"] < 93))
    r.append(("Z8", "computed", "zs: told apart after %.0e to %.0e, moved after %.0e" % tuple(o["steps"]),
              o["steps"][0] > 1000 * w[0]))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    MUT["late"] = True
    bad = not selftest(True)
    MUT.clear()
    print("mutant late (neighbours read 30 times too far apart in time) %s" % ("caught" if bad else "MISSED"))
    print("%d/1 caught" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
