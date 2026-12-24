#!/usr/bin/env python3
"""bulk_scan.py -- item 708: would a scanner made of gravity and magnetism do the job?

M, 708: "If gravity and magnetism are the fields that leak in an out of any universe from the 8D bulk, would not a
scanner that utilizes those field do the job?"  The job is SCAN-707.md's: place every atom of a warm body on one surface,
within 2.5e-17 s, and at the most within a thousandth of the time a bond lasts (2e-15 s), so that few change meanwhile.

  B0 (read) M's words 708, 676 and 671.
  B1 (computed, exact) Where the bulk is the right place to stand. Every atom of a body on our plane is as near to the
     bulk as every other, and none is in another's way. Along our plane 1 quantum of light in 100 comes through 25 cm.
  B2 (computed; estimate) Gravity is too weak. Something has to differ by pi hbar/2 of action between an atom here and
     an atom one place on. To do that in 2.5e-17 s a mass 1 A off has to weigh 1e5 kg at the largest l, for each atom.
     As much mass as the room can hold without closing into a hole takes 9e-11 s for a hydrogen, 40 times a bond's
     life, and 2e-12 s with the mass as near as a hydrogen's own smear, 0.17 A.
  B3 (computed on standard figures) Magnetism, by the nuclei: what a hospital scanner does, harmlessly. At 3 T one
     record takes 2e-9 s, a thousand times a bond's life, if the field could be there at one atom and gone at the
     next. To take 2e-15 s asks 3e6 T.
  B4 (computed on standard figures; estimate) Magnetism, by the electrons (diamagnetism, 679). It grows as the square
     of the field. At 2.5e5 T a water molecule's record takes 2.5e-17 s. That is where a field starts to undo atoms.
     Over a body's room it is 2e15 J, 0.3 % of the trip. This is a floor: less can't make a record, and this much
     need not. As a real wave for that long it meets 1 water molecule in 8,000.
  B5 (computed, exact) But on our plane a field that tells places 1 A apart either falls off within 1 A of what makes
     it, or is a wave of 12 keV: light. Light is half magnetism. So this scanner is 707's.
  B6 (computed on the record's model; estimate) The magnetism of the bulk stands beside every atom, and is too stiff.
     It comes onto our plane in whole charges, about 454 TeV each (677), or as waves of about 10 TeV and up (675).
     One charge parked beside each water molecule costs 2e5 trips or more. Charges sent through do far better:
     whole_charge.py (709). A wave of 10 TeV is 2e-20 m wide, and meets next to nothing in an atom. Left alone the
     field does feel each atom, by some 1e-18 of the atom's own electricity, and only within our plane's thickness.
  B7 (read) What gravity is used for: it carries N to the emitter, since light can't enter the bulk (674).

ASSUMED: the record's model of the bulk's magnetic field (675 to 677), which is theorized (row MB); a body of 0.07 m^3 in
a room 0.5 m in radius; water's magnetism -1.3e-5 cm^3 a mole, the proton's moment, 2.35e5 T (standard, not read here);
gravity in five dimensions within l.  python3 bulk_scan.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import body_now as bn  # noqa: E402

HBAR, C, EV, G, MU0, KB = 1.054571817e-34, 299792458.0, 1.602176634e-19, 6.6743e-11, 1.25663706e-6, 1.380649e-23
E0, HP = 8.8541878128e-12, 6.62607015e-34
QUICK, FEW, BOND = 2.5e-17, 2e-15, 2e-12                 # s: one record; a thousandth of a bond's life; a bond's life
ATOMS, WATERS, N = 6.7e27, 1.40e27, 2.5e28
A, ROOM, VOLUME = 1e-10, 0.5, 0.07                       # m, m, m^3
MH, MUP = 1.6735e-27, 1.41060680e-26                     # kg; J/T
CHI = 1.3e-5 * 4 * math.pi * 1e-6 / 6.02214076e23        # m^3 a molecule: water's magnetism
UNDO = 2.35e5                                            # T, one atomic unit of field
CHARGE, WAVE = 454e12 * EV, 9.8e12 * EV                  # J (677; 659, 675)
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("would not a scanner that utilizes those field do the job?" in item(708)
            and "filled with the magnetic field" in item(676) and "gravity like the tide" in item(671))


def act(t):
    """J: how much the two places have to differ by for a full record in t"""
    return math.pi * HBAR / (2 * t)


def gravity(ell, t):
    """kg: a mass 1 A off that tells a hydrogen here from one 1 A further on, in t; c^2 r_h^2/(2 r^2) within l"""
    h = bn.hole(N, ell)                                   # r_h^2 goes as the mass
    per = h["rh"] ** 2 / h["kg"]
    differ = MH * C ** 2 * per / 2 * (1 / A ** 2 - 1 / (2 * A) ** 2)
    if MUT.get("strong"):                                 # the mutant: gravity nearly as strong as electricity
        differ = EV ** 2 / (4 * math.pi * E0 * A) / 2 / 1e-3
    return act(t) / differ


def compute():
    o = {"words": words()}
    top, low = bn.tr.TOP, bn.tr.LOW
    o["mass"] = [gravity(e, QUICK) for e in (top, low)]
    each = ROOM * C ** 2 / (2 * G) / ATOMS
    o["each"], o["slow"] = each, [QUICK * m / each for m in o["mass"]]
    o["spin"] = (math.pi * HBAR / (4 * MUP * 3.0), math.pi * HBAR / (4 * MUP * FEW))
    b = math.sqrt(act(QUICK) * 2 * MU0 / CHI)
    o["electrons"] = (b, b / UNDO, b ** 2 / (2 * MU0) * VOLUME)
    o["trip"] = [bn.hole(N, e)["kg"] * C ** 2 for e in (top, low)]
    o["light"] = (HP * C / A / EV, math.exp(-2 * math.pi * 10))
    o["one"] = HP / EV / (4 * math.pi * A ** 2)            # T, one Dirac charge at 1 A
    weigh = [CHARGE, CHARGE * math.sqrt(top / low)]        # the weight goes as 1/sqrt(l) (677)
    o["charges"] = [w * WATERS / t for w, t in zip(weigh, o["trip"])]
    o["flash"] = (o["electrons"][0] ** 2 / MU0 * C * QUICK / (HP * C / A)) * 6.65e-29 * 10
    size = HBAR * C / WAVE
    o["wave"] = (size, (A / size) ** 2 * ATOMS * WAVE)
    feel = 0.5 * (2 * math.pi / A * size) ** 2             # 675 B5: k t^2 beside 1/q^2, k = 1/2
    o["feel"] = (feel, act(1.0) / (27.2 * EV * feel))
    return o


def checks(o):
    r = [("B0", "read", "M's words", o["words"])]
    r.append(("B1", "computed", "along our plane %.0f quantum in 100 comes through 25 cm; from the bulk nothing is in "
              "the way" % (100 * math.exp(-25 / 5.86)), math.exp(-25 / 5.86) < 0.02))
    r.append(("B2", "estimate", "for one record in 2.5e-17 s a mass of %.0e to %.0e kg beside each hydrogen; with all "
              "the mass the room can hold, %.2f kg each, it takes %.0e to %.0e s, %.0f bonds' lives at the least" % (
                  *o["mass"], o["each"], *o["slow"], o["slow"][0] / BOND), min(o["slow"]) > 10 * BOND))
    r.append(("B3", "computed", "by the nuclei: %.0e s at 3 T, %.0f bonds' lives; %.0e T for 2e-15 s" % (
        o["spin"][0], o["spin"][0] / BOND, o["spin"][1]), o["spin"][0] > 500 * BOND and o["spin"][1] > 10 * UNDO))
    r.append(("B4", "estimate", "by the electrons: %.1e T, %.1f of what undoes atoms; %.0e J over a body's room, %.1e "
              "of the trip; as a wave for one record's time it meets 1 water in %.0f" % (
                  *o["electrons"], o["electrons"][2] / o["trip"][0], 1 / o["flash"]),
              0.5 < o["electrons"][1] < 2 and o["electrons"][2] < 0.01 * o["trip"][0]))
    r.append(("B5", "computed, exact", "a wave that tells 1 A has %.1f keV; a field at rest with that pattern is down "
              "to %.0e 10 A from what makes it" % (o["light"][0] / 1e3, o["light"][1]), o["light"][1] < 1e-20))
    r.append(("B6", "estimate", "one charge gives %.0e T at 1 A; one parked beside each water molecule costs %.0e to "
              "%.0e trips; a wave of 10 TeV is %.0e m wide, and to cover every atom takes %.0e J; left alone it "
              "feels an atom by %.0e of its electricity, a record in %.0f s" % (
                  o["one"], *o["charges"], *o["wave"],
                  *o["feel"]),
              min(o["charges"]) > 1e5 and o["wave"][1] > 1e10 * o["trip"][1]))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    MUT["strong"] = True
    bad = not selftest(True)
    MUT.clear()
    print("mutant strong (gravity as strong as electricity) %s" % ("caught" if bad else "MISSED"))
    print("%d/1 caught" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
