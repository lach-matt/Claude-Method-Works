#!/usr/bin/env python3
"""x17_place.py -- item 699: does our work touch the X17 hypothesis?

X17 is a particle that one laboratory in Debrecen reports from the pairs of electrons and positrons that some excited
nuclei send out.  It would weigh about 17 MeV, have no charge, and carry a fifth force.

  X0 (read) M's words 699.
  X1 (computed) Its reach, hbar c over its mass, beside our window for l (0.667 nm to 10.607 um).
  X2 (computed) Our own fields at every l in the window: none weighs between some 500 eV and 1.9 TeV.
  X3 (computed, from the particle index of DOCKET 27) Its cell.  With spin 1 it falls in the cell that the photon and
     the Z already share; with spin 0, in the Higgs' cell.  Neither cell is empty, so the index does not ask for it, and
     nothing in the index forbids it.
  X4 (computed; READ) What a life of 4.9 ps means, if it has spin 1 and decays into electrons alone: a coupling to
     electrons of 5.7e-5 of the electron's charge.  tau = 3 hbar/(alpha eps^2 m), the electron's own mass left out.
     FASER excludes 2e-8 to 3e-4 for the simplest fifth force, and leaves 6e-4 to 1.5e-3, a hundred times shorter.

READ: FASER (2611.03904, sections 2, 6 and 7).  READ (abstracts): the life, 4.9 +- 1.2 ps (2612.11335); MEG II, no
signal (2411.07994); PADME, about 2 standard deviations at 16.90 MeV (2505.24797).

python3 x17_place.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
FUND = os.path.join(HERE, "..", "..", "fundamental.py")
MUT = {}
HBC, HB, ALPHA, M = 197.3269804, 6.582119569e-22, 1 / 137.035999, 16.9    # MeV fm, MeV s, and MeV
WINDOW = (0.667e-9, 10.607e-6)                                    # m (556, 624)
HEAVY = (1.9e12, 5800e12)                                         # eV, 659: the lowest at any l, and the highest
SEPARATE = 0.04 / (0.1973269804 / 8.24)                           # 664: 0.04 eV at 8.24 um, in hbar c/l
FASER, LEFT = (2e-8, 3e-4), (6e-4, 1.5e-3)                        # couplings excluded, and still open
MONOPOLE = 454e12                                                 # eV, one magnetic charge (677)


def cells():
    """the fundamental particles by (2J, charge in thirds, colour, generation), read by the index's own program"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(FUND)))
    spec = importlib.util.spec_from_file_location("fundamental", FUND)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = {}
    for name, _, *key in mod.rows():
        out.setdefault(tuple(key), []).append(name)
    return out


def compute():
    with open(RULINGS, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", f.read())
    ladder = [(HBC * 1e-9 / ell, SEPARATE * HBC * 1e-9 / ell) for ell in WINDOW]    # eV: hbar c/l, the separate field
    c, spin = cells(), 1 if MUT.get("half") else 2
    return {"words": '"Does our work touch on the x17 fifth force hypothesis?"' in text,
            "reach": HBC / M * 1e-15, "ladder": ladder, "vector": sorted(c.get((spin, 0, 1, 0), [])),
            "scalar": sorted(c.get((0, 0, 1, 0), [])),
            "eps": [math.sqrt(3 * HB / (ALPHA * M * t * 1e-12)) for t in (
                (0.02,) * 3 if MUT.get("short") else (4.9, 6.1, 3.7))]}


def checks(o):
    r = [("X0", "read", "M's words 699", o["words"])]
    r.append(("X1", "computed", "its reach is %.1e m, and l is %.0e to %.0e times as long" % (
        o["reach"], WINDOW[0] / o["reach"], WINDOW[1] / o["reach"]), 1.1e-14 < o["reach"] < 1.2e-14
              and WINDOW[0] / o["reach"] > 5e4))
    top = max(q for pair in o["ladder"] for q in pair)
    r.append(("X2", "computed", "our fields: hbar c/l is %.2g to %.0f eV, the separate field up to %.0f eV, the heavy "
              "one from %.1e eV, a magnetic charge %.2e eV; X17 at %.2e eV is among none" % (
                  o["ladder"][1][0], o["ladder"][0][0], top, HEAVY[0], MONOPOLE, M * 1e6),
              top < 1e3 < M * 1e6 / 1e4 and M * 1e6 * 1e4 < HEAVY[0] < MONOPOLE))
    r.append(("X3", "computed", "its cell with spin 1: %s; with spin 0: %s" % (o["vector"], o["scalar"]),
              o["vector"] == ["Z0", "gamma"] and o["scalar"] == ["H0"]))
    lives = [3 * HB / (ALPHA * M * q ** 2) * 1e12 for q in LEFT]
    r.append(("X4", "computed; READ", "4.9 (3.7 to 6.1) ps is a coupling of %.1e (%.1e to %.1e), excluded from %.0e to "
              "%.0e; what is left open lives %.3f to %.3f ps" % (*o["eps"], *FASER, lives[1], lives[0]),
              all(FASER[0] < q < FASER[1] for q in o["eps"]) and lives[0] < 0.05))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """half: X17 taken with spin 1/2, which no carrier of a force has; its cell is then not the photon's; short: a life
    of 0.02 ps, which FASER leaves open"""
    caught = 0
    for m, tag in (("half", "X3"), ("short", "X4")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
