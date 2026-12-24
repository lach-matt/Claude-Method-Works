#!/usr/bin/env python3
"""mouth_lit.py -- arithmetic that goes with MOUTH-LITERATURE-720.md (item 720, the literature part).

COMPUTED: (A) how many times too large the published order-of-size formula for the wander is, against the same walk
with a real rate and real kicks, for a plain 4D hole; (B) the walk for the record's body holes, and how far off a
source may stand before its light arrives too late; (C) how fast a feed's own drag slows the hole, against the write;
(D) the share of the glow, before decays, by kind; (E) the magnetic field that carries a hole's weight.
READ: rates and powers of a 4D hole at 1 GeV (Crane-Westmoreland 0908.1803 Table 2 and Eq. 4; Ukwatta et al. 1510.04372
Eqs. 9, 16, 17); x ~ t^1.5/M^2.5 (Nomura et al. 1210.6348 Eq. 10; Taylor-Starkman 2201.08948 Eq. 16); few hundred tesla
for a 100 kg extremal magnetic hole (Maldacena 2004.06084 footnote 6).
ASSUMED: kicks independent; a typical quantum of 3.5 kT (the record's) or 5 kT (4D, spin 1/2 by power); the record's
own mass, heat, power and write time (SEEN-702.md section 2, leads_702.py E4); 25,000 charges.

python3 mouth_lit.py [--selftest | --mutants]
"""
import math
import sys

HB, C, G, KEV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
GEV = 1e9 * KEV
MP, LP, TP = math.sqrt(HB * C / G), math.sqrt(HB * G / C ** 3), math.sqrt(HB * G / C ** 5)
CHARGE_FORCE = 2 * math.pi * HB / KEV / (4e-7 * math.pi)      # newtons per tesla on one unit magnetic charge
MUT = {}


def walk(mass, kick, rate, t):
    """rms distance in space after a time t: kicks random in direction, position = double sum."""
    power = 1.0 if MUT.get("no_drift") else 3.0
    return kick / mass * math.sqrt(rate * t ** power / 3)


def lost(mass, kick, rate, size):
    return (3 * (size * mass / kick) ** 2 / rate) ** (1 / 3)


def published(mass, t):
    return LP * (MP / mass) ** 2.5 * (t / TP) ** 1.5


def plain(mass):
    """A 4D hole near 1 GeV: heat, power, typical quantum, rate."""
    kt = HB * C ** 3 / (8 * math.pi * G * mass)
    power = 6.6e17 / mass ** 2 * C ** 2                       # READ: alpha(1 GeV) of 1510.04372 Eq. 17
    quantum = 5 * kt
    return kt, power, quantum, power / quantum


def shares(kt):
    """Share of the power by kind before decays; kt in GeV; weights from Eq. 4 of 0908.1803, split by me."""
    e = lambda m: math.exp(-m / kt)  # noqa: E731
    parts = {"neutrinos": 6 * 0.147, "photons": 2 * 0.060, "gravitons": 0.014,
             "e, mu, tau": 0.569 * (1 + e(0.0234) + e(0.394)),
             "quarks, gluons": 0.963 * e(0.10) + 0.569 * (6 * e(0.066) + 3 * (e(0.11) + e(0.413) + e(1.17) + e(38)))}
    tot = sum(parts.values())
    return tot, {k: v / tot for k, v in parts.items()}


def body():
    """The record's two ends: mass kg, kT GeV, power W, write s."""
    return {"top (10.6 um)": (18.2, 0.090, 2.1e13, 39786.0), "bottom (0.667 nm)": (459.0, 2.27, 1.3e16, 1582.0)}


def rows():
    r = []
    m = 1.058e10
    kt, power, quantum, rate = plain(m)
    t = 1e5
    real, pub = walk(m, quantum / C, rate, t), published(m, t)
    r.append(("A", 1e14 < power < 2e15 and 30 < pub / real < 1000,
              "4D hole of %.2e kg: kT %.2f GeV, %.1e W, %.1e quanta/s; after %.0e s the walk is %.1e m, the published "
              "size formula gives %.1e m, %.0f times more" % (m, kt / GEV, power, rate, t, real, pub, pub / real)))
    for name, (mass, heat, watt, write) in body().items():
        q = 3.5 * heat * GEV
        n = watt / q
        size = HB * C / (2 * math.pi * heat * GEV)
        far, off = walk(mass, q / C, n, write), lost(mass, q / C, n, size)
        r.append(("B", 1e-4 < far < 0.1 and 1e-7 < off < 1e-4,
                  "%s: size %.1e m; the write's walk %.1e m; off by its size after %.1e s, so the source stands within "
                  "%.1e m; wave of a typical quantum %.0f sizes" % (name, size, far, off, C * off / 2,
                                                                    2 * math.pi * HB * C / q / size)))
        drag = mass * C ** 2 / watt
        r.append(("C", drag > write, "%s: the feed's drag needs %.1e s, the write lasts %.1e s" % (name, drag, write)))
        weight = mass * 9.81
        r.append(("E", weight / (25000 * CHARGE_FORCE) > 1e5,
                  "%s: 25,000 magnetic charges carry its weight in %.1e tesla; one-sided share of the feed that does "
                  "it: 1 in %.0f" % (name, weight / (25000 * CHARGE_FORCE), watt / C / weight)))
    q, mass = 1e9, None
    mass = q * math.sqrt(math.pi) / math.sqrt(4 * math.pi / 137.036) * MP
    b = mass * 9.81 / (q * CHARGE_FORCE)
    r.append(("E0", 100 < b < 1000, "Maldacena's own case, 1e9 charges, %.0f kg: %.0f tesla (he says a few hundred)"
              % (mass, b)))
    for heat in (0.1, 0.3, 1.0, 2.27, 4.0):
        f, s = shares(heat)
        r.append(("D", abs(sum(s.values()) - 1) < 1e-12 and 3 < f < 14, "kT %.2f GeV, f = %.1f: " % (heat, f)
                  + "; ".join("%s %.1f%%" % (k, 100 * v) for k, v in s.items())))
    return r


def main():
    if "--mutants" in sys.argv:
        MUT["no_drift"] = True
        bad = [x[0] for x in rows() if not x[1]]
        print("mutant no_drift (a walk in place, not in speed) fails:", sorted(set(bad)))
        sys.exit(0 if bad else 1)
    out = rows()
    for name, ok, text in out:
        print("%-3s %s  %s" % (name, "ok " if ok else "BAD", text))
    if "--selftest" in sys.argv:
        f = shares(1.57)[0]
        ok = all(x[1] for x in out) and abs(f - 10.5) < 0.2    # READ: Table 2 of 0908.1803 prints 10.5 at 1.57 GeV
        print("selftest", "passed" if ok else "FAILED", "(f at 1.57 GeV = %.2f, printed 10.5)" % f)
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
