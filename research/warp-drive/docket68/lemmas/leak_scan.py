#!/usr/bin/env python3
"""leak_scan.py -- item 712: reading a body with the magnetism that is already in our universe.

M, 712: "we do need to, we just need to harness and manipulate what is already available to us from the leak of the
magnetic field from the bulk into out universe"

  L0 (read) M's words 712; and FIELD-PROOF P5: ordinary light and magnetism are the bulk's own field, where it is
     alive. So what leaks into our universe is the magnetism and light we have. (The board's reading. At 675 to 677 the
     bulk's magnetism comes onto our plane as whole charges.)
  L1 (computed, exact) No magnetic charge is needed for whole steps. What 709 counts in its cells is electric charge,
     and that comes in whole steps already. A magnetic charge near light's speed pushes 68.5 times as hard as an
     electron and leaves 4,700 times as much on its way. The whole-number turn of 709 no electron gives.
  L2 (computed; the bound is exact, the times and widths are chosen wide) What carries the answer out has to be enough
     of it. One messenger can't bring out more bits than it has states to be in: 214 for a magnetic charge, 148 for an
     electron at 1 GeV, 118 for light at 1 MeV. So the settled README takes 1.2e26 magnetic charges at the least, and
     44 passes of BULKSCAN-708.md have 1.2e21. That many charges are 14,000 trips' worth at the largest l. So the
     charges themselves can't bring the answer out. What they knock loose isn't ruled out by this count.
  L2b (computed; READ) Light at 1 MeV is enough of it. And 30 in 100 come out of 25 cm having met just one atom, which
     is near the most any messenger can do (1/e). At 100 keV it is 6. Electrons and magnetic charges meet millions on
     their way, and tell of all of them at once. That light can do it is not shown: enough is not the same as done.
     A pass that meets each hydrogen once on the near side leaves 1.6e15 J in a body, 0.3 % of the trip at the largest
     l and 4 MeV in every water molecule. It thins on the way: 0.47 of that on average, 0.17 on the far side. So
     BULKSCAN-708.md's 31 to 44 passes become 66 to 260, and 18 to 70 % of the trip.
  L3 (computed) Magnetism at rest reads the average over the motion. A hydrogen's own magnet turns at a rate that
     differs a little from one arrangement to the next. The water changes some 1e7 times while that difference shows
     once. So it sees one line, at the average, and can't tell the arrangements apart. That is what 711's open README
     says, though the body itself is at one position at each moment.
  L4 (computed) It does no harm. Turning every hydrogen's magnet over once at 10 T takes 1.2 kJ at the most, 0.005
     degrees. The radio waves warm it more (not worked).
  L5 (computed; estimate) But it is coarse. Water wanders while it is read. With the steepest field people have been
     in (0.5 T/m) it can be placed to 9 millionths of a metre, and to 0.3 with a slope 20,000 times steeper.
  L6 (computed; estimate) And long waves carry little. Radio comes out of the middle of a body, at some 1e13 to 4e13
     bits a second at the most. The board's example README, 2.7e15 bits, takes minutes. The open README of a body,
     4e25, takes ten thousand years or more, the settled one ten million.

READ (OPENREADME-711.md gives the sources): that the average is what is measured.  Standard, not read here: 5 parts in a
million between arrangements, water's wandering at 37 C, tissue's heat; light in water is from NIST's tables, and what a
hydrogen scatters at 1 MeV, 0.211 b, from Hubbell (READ).  ASSUMED: 1e9 Hz, 1e3 separate channels, 10
to 40 bits for each and hertz; in L2 a body 0.28 m^2 across and a window of 1e-9 s, both wide (the bits go as their
logarithm).
python3 leak_scan.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import whole_charge as wc  # noqa: E402

ALPHA, E, KB = 7.2973525693e-3, 1.602176634e-19, 1.380649e-23
ATOMS, HYDROGENS, DEPTH = 6.7e27, 4.2e27, 0.25
MUP, GAMMA = 1.41060680e-26, 2.6752218744e8              # J/T; rad/s/T
BOND, WANDER = 2e-12, 3.0e-9                             # s; m^2/s, water at 37 C
HP, C = 6.62607015e-34, 299792458.0
MU_EN, HYDROGEN = 3.103e-3, 0.211e-28                    # m^2/kg, water at 1 MeV; m^2 (READ)
READMES = {"the example": 2742570311524972, "open, a body": 4.1e25, "settled, a body": 2.5e28}
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = " ".join(re.search(r"^712\. .*?(?=^\d{3}\. |\Z)", t, re.M | re.S).group(0).split())
    f = " ".join(open(os.path.join(HERE, "FIELD-PROOF.md"), encoding="utf-8").read().split())
    return ("harness and manipulate what is already available to us from the leak of the magnetic field" in item
            and "it is ordinary light with one speed" in f)


def most_bits(joules, across=0.28, window=1e-9):
    """L2: the bits one messenger can bring out: the logarithm of the states it can leave in, given its energy"""
    if MUT.get("free"):                                  # the mutant: a messenger that carries what it likes
        return 1e9
    k = joules / (HP * C)
    return math.log2(2 * math.pi * k ** 2 * across * window * joules / HP)


def once(length):
    """L2: of messengers sent through DEPTH, the share that come out having met just one atom"""
    t = DEPTH / length
    return t * math.exp(-t), t


def line(rate, differ):
    """L3: a magnet that turns at one of two rates, differ apart, and swaps between them at rate: where the slowest line
    to fade sits (0 is the average, 0.5 either one) and how wide it is, both in units of differ"""
    m = np.array([[1j * differ / 2 - rate, rate], [rate, -1j * differ / 2 - rate]])
    w = np.linalg.eigvals(m)
    k = max(w, key=lambda x: x.real)
    return abs(k.imag) / differ, -k.real / differ


def compute():
    o = {"words": words()}
    ratio = 1 / (2 * ALPHA)
    n = ratio ** 2
    o["swap"] = (ratio, n, n * 1e9 * E / wc.CHARGE, n * wc.ACROSS / wc.A ** 2)
    o["once"] = {k: once(v) for k, v in (("1 MeV", 0.141), ("100 keV", 0.0586), ("12 keV", 0.0035))}
    o["bits"] = [most_bits(x) for x in (10 * wc.CHARGE, 1e9 * E, 1e6 * E)]
    o["few"] = [READMES["settled, a body"] / x for x in o["bits"]] + [44 * wc.ACROSS / wc.A ** 2]
    o["trips"] = o["few"][0] * wc.CHARGE / (wc.bn.hole(2.5e28, wc.bn.tr.TOP)["kg"] * C ** 2)
    beam = 1 / HYDROGEN
    dose = beam * 1e6 * E * MU_EN * 70
    whole = wc.bn.hole(2.5e28, wc.bn.tr.TOP)["kg"] * C ** 2
    share = dose / whole
    t = o["once"]["1 MeV"][1]
    mean, far = (1 - math.exp(-t)) / t, math.exp(-t)
    need = [31 / mean, 44 / mean, 31 / far, 44 / far]
    o["pass"] = (beam, dose, share, dose / 70 * 0.018 / 6.02214e23 / E / 1e6, beam * wc.ACROSS * o["once"]["1 MeV"][0])
    o["need"] = (mean, far, *need, need[0] * share, need[3] * share)
    o["meets"] = wc.LOSS * DEPTH / E / 50 / n              # an electron's losses in 25 cm, 50 eV at a time
    differ = 5e-6 * GAMMA * 10.0
    rate = 1.0 if MUT.get("slow") else 1 / BOND            # the mutant: an arrangement that changes once a second
    o["line"] = (*line(rate, differ), rate / differ, line(1.0, differ)[0])
    flip = 2 * MUP * 10.0
    o["heat"] = (flip * HYDROGENS, flip * HYDROGENS / (70 * 3500), flip / (KB * 310))
    fine = lambda g: (6 * WANDER * 2 * math.pi / (GAMMA * g)) ** (1 / 3)
    o["fine"] = [fine(g) for g in (0.5, 1e4)]
    o["out"] = {k: (v / 4e13, v / 1e13) for k, v in READMES.items()}
    return o


def checks(o):
    r = [("L0", "read", "M's words, and that light and magnetism here are the bulk's field", o["words"])]
    s = o["swap"]
    r.append(("L1", "computed, exact", "a magnetic charge pushes %.1f times as hard as an electron near light's speed: "
              "%.0f electrons for one; at 1 GeV each, %.3f of its cost; %.0e of them for a pass" % s, 4600 < s[1] < 4750
              and s[2] < 0.02))
    b, f = o["bits"], o["few"]
    r.append(("L2", "computed", "bits one can bring out at most: %.0f, %.0f, %.0f (magnetic charge, electron, light); "
              "so the settled README takes %.1e, %.1e, %.1e; 44 passes of charges have %.1e; enough is %.0f trips' worth"
              % (*b, *f, o["trips"]), f[0] / f[3] > 1e4 and b[0] < 250))
    q, p = o["once"], o["pass"]
    r.append(("L2b", "computed", "light at 1 MeV: %.1e a square metre, %.1e J left in a body, %.4f of the trip, %.1f "
              "MeV in each water; %.0e a pass come out having met just one" % p,
              0.002 < p[2] < 0.004 and p[4] * b[2] > READMES["settled, a body"]))
    r.append(("L2b", "computed", "it thins to %.2f on average and %.2f on the far side, so 31 to 44 passes become %.0f "
              "to %.0f, or %.0f to %.0f; %.2f to %.2f of the trip" % o["need"],
              60 < o["need"][2] and o["need"][5] < 270))
    r.append(("L2b", "computed", "come out of 25 cm having met just one atom: " + ", ".join(
        "%.0f in 100 at %s" % (100 * v[0], k) for k, v in q.items()) + "; an electron meets %.0e" % o["meets"],
              q["1 MeV"][0] > 0.28 and q["100 keV"][0] < 0.08 and o["meets"] > 1e5))
    v = o["line"]
    r.append(("L3", "computed", "one line, %.0e from the average and %.0e wide, after %.0e changes of the water; if it "
              "changed once a second there would be two, %.2f either side" % v,
              v[0] < 1e-6 and v[1] < 1e-6 and v[2] > 1e6 and v[3] > 0.49))
    r.append(("L4", "computed", "all turned over once at 10 T: %.0f J, %.4f degrees; one turn is %.0e of the heat's own "
              "energy" % o["heat"], o["heat"][1] < 0.01))
    r.append(("L5", "estimate", "water placed to %.0e m at 0.5 T/m and %.0e m at 10,000" % tuple(o["fine"]),
              5e-6 < o["fine"][0] < 2e-5 and o["fine"][1] > 1e-7))
    r.append(("L6", "estimate", "by radio at 1e13 to 4e13 bits a second: " + "; ".join(
        "%s %.0e to %.0e s" % (k, *x) for k, x in o["out"].items()),
              o["out"]["the example"][1] < 1000 and o["out"]["open, a body"][0] > 1e11))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    what, n = {"slow": "an arrangement that changes once a second", "free": "a messenger that carries what it likes"}, 0
    for k, v in what.items():
        MUT[k] = True
        bad = not selftest(True)
        MUT.clear()
        n += bad
        print("mutant %s (%s) %s" % (k, v, "caught" if bad else "MISSED"))
    print("%d/%d caught" % (n, len(what)))
    return n == len(what)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
