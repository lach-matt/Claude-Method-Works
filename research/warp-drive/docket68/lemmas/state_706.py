#!/usr/bin/env python3
"""state_706.py -- item 706: a liquid's arrangement is state in 4D and motion in 8D; what that asks of the read.

M, 706: "is the way a body's water lies at one instant part of its last state - yes in 4D; AND is it motion? - yes in
8D."  A skeptic tried to break the first version of this and changed S1, S3, S5, S6 and S7; S8 is new since.

  S0 (read) M's words 706, 438, 146, 147, 136 (4); and reader.py's B2: "the read must finish before any label of the
     object changes", "or the object cooled until B2 holds" (D1).  With 438, "yes in 4D" puts the arrangement in the
     README: 2.5e28 bits (body_bits.py, water_code.py).
  S1 (computed, exact) The two answers don't clash.  What a thing is in 8D is motion outside our plane (635, 643, 685,
     686: M's).  Where it lies along our plane and that motion commute, so both can be sharp at once.  Motion along our
     plane doesn't commute with it.  That one is what 147 leaves out.
  S3 (computed on figures READ; estimate) B2's rule, met so far only by copper.  In a warm body some 2.45e27 hydrogen
     bonds each change partner once in 1.6 to 3.3e-12 s, and cross the line that says "bonded" once in 0.23e-12 s.  So
     the first label anywhere changes within 1e-40 to 1.3e-39 s.  At the energy the record commits, one atom's record
     takes 2.5e-17 s (C2, H), more than 1e22 times as long.  More energy is quicker, but to meet both takes more than
     1e15 trips' worth.
  S4 (computed; assumed law, to a factor of 10) Quantum mechanics is kinder at very short times: a change then goes as
     (t/tau_Z)^2, tau_Z = hbar over the bond's spread of energy.  With 0.2 eV the read may last 7e-29 s.  That still asks
     6e22 J, a hundred thousand times the trip at the largest l.
  S5 (computed; estimate) Cooling, the record's own way out, reads another body.  Its water freezes to ice, or to glass
     if anyone could cool 70 kg fast enough, and neither lies as the warm water lay.  Nor is it exact: the time one bond
     must hold is 2,000 years, not surely so at 77 K, and some groups of atoms go on tunnelling however cold it is.
  S6 (computed; a reading, H-READ-SETTLES) What is left: the last state is what the read finds.  All the places are read
     at once, each to one value.  Places all commute, so the result is one whole arrangement, and the bonds are worked
     out from it by one fixed rule (136 (5)).  Bonds read each by themselves could disagree.  Each part is read at its
     own last moment, and what the original does after is no part of it (136 (4)).  In 2.5e-17 s at least 1 bond in
     130,000 is caught changing.  Those get their value from the read, by chance.  So two reads of one body would
     differ, and N is known only after the read (B1 has that order already).
  S7 (computed, exact) No shared instant is needed for that.  A sweep faster than light is one instant to somebody moving
     past, so no part hears of another's read first.  Light crosses 1.7 m in 5.7 ns, in which each bond changes partner
     some 2,000 to 4,000 times.  The body's own instant (170) and the cosmic one (97) are up to 7e-12 s apart in it.
  S8 (computed; estimate) What the read does to the original.  To place each atom takes something as fine as one.
     A photon of 1 A turned back kicks a hydrogen with 0.33 eV.  For the body's hydrogens that is 2e8 J at the least, as
     much as turns it to steam, and 1e13 J if every atom takes its photon up.  So the original very likely does
     not come through.  The 1.7e11 J of C5 is another thing: it has to be there while the device records, not be spent.

READ (STATE-706.md gives the sources): 1.6 to 3.3e-12 s and 0.23e-12 s (simulations at 300 K; experiment 1.2 to 3e-12);
3.5 bonds each, counted at both ends; 100 s at 126 K; 22.4 and 34 kJ/mol; the short-time law.
ASSUMED: 1.40e27 waters (BITS-702.md); 0.2 eV; that the slopes hold far below where they were measured; 370 km/s, the
Sun against the cosmic background, and the steam figure (standard, not read here); one photon for each atom.
python3 state_706.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
HBAR, C, EV, R = 1.054571817e-34, 299792458.0, 1.602176634e-19, 8.314462618
WATERS, ENDS = 1.40e27, 3.5                          # BITS-702.md; READ
LASTING, BRIEF = (1.6e-12, 3.3e-12), 0.23e-12        # s: a change of partner; every crossing of the line (READ)
TAU_H = 2.5e-17                                      # s, reader.py C2: one hydrogen atom's own record
N, SPREAD, HEIGHT = 2.5e28, 0.2, 1.7                 # bits; eV, about a hydrogen bond; m
TG, TAU_G, SLOPES = 126.0, 100.0, (22.4, 34.0)       # K, s, kJ/mol: water's glass (READ)
TRIP = 6.1e17                                        # J, the opening at the largest l (trip_702.py)
STEAM = 70 * 2.6e6                                   # J, a body's weight of water from 37 C to steam
ATOMS, HYDROGENS, PHOTON, MP = 6.7e27, 4.2e27, 12.398e3, 938.272e6      # body_bits B1, stock.HUMAN; eV; eV
SUN = 3.7e5                                          # m/s
YEAR = 3.156e7
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    rd = " ".join(open(os.path.join(HERE, "reader.py"), encoding="utf-8").read().split())
    return ("yes in 4D; AND is it motion? - yes in 8D." in item(706) and "only contains the last state" in item(438)
            and "no tolerance at all" in item(146) and "is the copy's motion part of the README? - No" in item(147)
            and "irrelevant to the warp process" in item(136)
            and "So the read must finish before any label of the object changes" in rd
            and "or the object cooled until B2 holds" in rd)


def clash(sites=6):
    """S1: |site> along our plane and |k> outside, on two factors; and |k> along our plane, on the same factor"""
    x = np.kron(np.diag(np.arange(sites, dtype=float)), np.eye(4))
    f = np.exp(2j * np.pi * np.outer(np.arange(sites), np.arange(sites)) / sites) / math.sqrt(sites)
    along = np.kron(f.conj().T @ np.diag(np.arange(sites, dtype=float)) @ f, np.eye(4))
    outside = np.kron(np.eye(sites), np.diag([-16.0, -1.0, 1.0, 16.0]))
    if MUT.get("one space"):                                          # the mutant: motion along our plane instead
        outside = along
    c = lambda a, b: float(np.abs(a @ b - b @ a).max())
    return c(x, outside), c(x, along)


def places(steps=2000):
    """S6: two waters reach for one hydrogen that hops between them.  Read its place once, or read each bond by itself"""
    rng = np.random.default_rng(706)
    p = rng.random(steps) < 0.5
    a, b = p, ~p                                                      # one place, both bonds worked out from it
    if MUT.get("each bond"):                                          # the mutant: each bond read by itself
        b = rng.random(steps) < 0.5
    return int(np.sum(a == b))                                        # held by both at once, or by neither


def rate(tau):
    bonds = WATERS * ENDS / 2
    if MUT.get("one bond"):                                           # the mutant: a body with one bond in it
        bonds = 1.0
    return bonds, tau / bonds


def present(t):
    """reader.py C5: pi hbar N/(2 T), the energy that has to be there while N records are made in T"""
    return math.pi * HBAR * N / (2 * t)


def glass(temp, act):
    """S5: one bond's time below the glass transition, carried down by an activation energy in kJ/mol"""
    return TAU_G * math.exp(act * 1e3 / R * (1 / temp - 1 / TG))


def compute():
    o = {"words": words(), "clash": clash(), "whole": places()}
    o["bonds"] = bonds = rate(1.0)[0]
    o["span"] = [rate(x)[1] for x in (BRIEF, LASTING[1])]
    tz = HBAR / (SPREAD * EV)
    o["zeno"] = (tz, tz / math.sqrt(bonds))
    o["cost"] = {"warm": present(o["span"][1]), "zeno": present(o["zeno"][1]), "record": present(TAU_H)}
    o["cold"] = [glass(77.0, a) / YEAR for a in SLOPES]
    o["hold"] = TAU_H * bonds / YEAR
    o["caught"] = [bonds * TAU_H / x for x in (BRIEF, LASTING[1])]
    o["cross"] = [HEIGHT / C] + [HEIGHT / C / x for x in reversed(LASTING)] + [SUN * HEIGHT / C ** 2]
    kick = (2 * PHOTON) ** 2 / (2 * MP)
    o["kick"] = (kick, kick * EV * HYDROGENS, ATOMS * PHOTON * EV)
    return o


def frame(u):
    """S7: the speed (in c) of the observer for whom a sweep at u (in c, above 1) is one instant, checked by a boost"""
    v = 1 / u
    g = 1 / math.sqrt(1 - v * v)
    return v, g * (HEIGHT / u - v * HEIGHT)                            # t' of the far end, the near end at 0


def checks(o):
    r = [("S0", "read", "M's words, and the read's two rules in the record", o["words"])]
    out, along = o["clash"]
    r.append(("S1", "computed, exact", "place here and motion outside commute (%.0e); place here and motion along our "
              "plane don't (%.1f)" % (out, along), out < 1e-12 and along > 0.1))
    a, b = o["span"]
    r.append(("S3", "estimate", "%.3g bonds; the first changes within %.1e to %.1e s; one atom's record takes %.1e s, "
              "%.0e to %.0e times as long; to meet both, %.0e J, %.0e trips" % (
                  o["bonds"], a, b, TAU_H, TAU_H / b, TAU_H / a, o["cost"]["warm"], o["cost"]["warm"] / TRIP),
              9e-41 < a < 1e-40 and 1.3e-39 < b < 1.4e-39 and TAU_H / b > 1e22 and o["cost"]["warm"] > 1e15 * TRIP))
    r.append(("S4", "computed; assumed law", "at its kindest the read may last %.1e s (tau_Z %.1e s), with %.0e J or "
              "more, %.0e times the trip" % (o["zeno"][1], o["zeno"][0], o["cost"]["zeno"], o["cost"]["zeno"] / TRIP),
              5e-29 < o["zeno"][1] < 8e-29 and o["cost"]["zeno"] > 1e4 * TRIP))
    r.append(("S5", "estimate", "cooled, one bond must hold %.0f years; water's glass at 77 K gives %.1f to %.0f by the "
              "two slopes read" % (o["hold"], *o["cold"]),
              1e3 < o["hold"] < 3e3 and o["cold"][0] < o["hold"] < 3 * o["cold"][1]))
    r.append(("S6", "computed", "places read once: %d of 2000 with a hydrogen held twice or not at all; in %.1e s "
              "%.0e to %.0e bonds caught changing, at the least 1 in %.0f" % (
                  o["whole"], TAU_H, o["caught"][1], o["caught"][0], o["bonds"] / o["caught"][1]),
              o["whole"] == 0 and 1e22 < o["caught"][1] < o["caught"][0] < 1e24))
    v, t = frame(1.25)
    r.append(("S7", "computed, exact", "a sweep at 1.25 c is one instant to someone at %.2f c (%.0e s); light crosses "
              "in %.1e s, %.0f to %.0f changes of each bond; the two instants of 97 and 170 are up to %.0e s apart" % (
                  v, t, *o["cross"]), abs(t) < 1e-15 and 1.5e3 < o["cross"][1] < o["cross"][2] < 4e3))
    k = o["kick"]
    r.append(("S8", "estimate", "a photon turned back gives a hydrogen %.2f eV: %.1e J for them all, %.1f times what "
              "makes steam of the body, and %.0e J if every atom takes one up; %.1e J has to be there while the device "
              "records"
              % (k[0], k[1], k[1] / STEAM, k[2], o["cost"]["record"]), 1 < k[1] / STEAM < 2 and k[2] > 1e4 * STEAM))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    got = 0
    all_ = (("one space", "the motion put along our plane, where it doesn't commute with the place"),
            ("one bond", "a body with a single bond in it"),
            ("each bond", "every bond read by itself, not worked out from one read of the places"))
    for m, what in all_:
        MUT.clear(); MUT[m] = True
        bad = not selftest(True)
        got += bad
        print("mutant %-9s %s (%s)" % (m, "caught" if bad else "MISSED", what))
    MUT.clear()
    print("%d/%d caught" % (got, len(all_)))
    return got == len(all_)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
