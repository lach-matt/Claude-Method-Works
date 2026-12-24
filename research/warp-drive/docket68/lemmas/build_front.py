#!/usr/bin/env python3
"""build_front.py -- item 720: what sets each part of a body going at position n, and can it keep step with the read?

A README is released at position n. By 719 the copy goes on from the read, so it has to be set going along the very front
in space and time that the read ran along. Two jobs are kept apart here: WHEN each part goes, and WHAT it is told.

READ from the record: N = 2.5e28 bits (706, 719), l from 0.667 nm to 10.607 um, the hole's law (H, G3: N ln2 = A/4 of the
  bulk), the release whole in at most 2 r_h/c (432 (2), face2_release V2), 320e-21 s for O to H (716), 2e-12 s for a bond
  of water, 2.45e27 bonds and 6.7117e27 atoms (706, LOOSE), the most states a flow holds (source_capacity S1, 424).
M, 719: "position n determines the final state of the body upon realization in position n".
STANDARD, not looked up: constants; water's radiation length 36.08 cm; its plasma energy 21.4 eV; 5 eV a bond; the dark
  energy at 0.69 of 8.53e-27 kg/m3.
ASSUMED: a round body of 70 litres round the mouth, but 0.9 m for the farthest part; position n's dark energy is ours;
  the release goes out as massless quanta; those come from within the hole's capture width, 2 r_h (five dimensions).
COMPUTED: everything in checks().
Run: python3 build_front.py   |   --selftest   |   --mutants   |   --table
"""
import math
import random
import sys
from fractions import Fraction as F

C, HBAR, G, EV, KB = 299792458.0, 1.054571817e-34, 6.6743e-11, 1.602176634e-19, 1.380649e-23
N, ATOMS, KG = 2.5e28, 6.7117e27, 70.0
ENDS = (("smallest", 0.667e-9), ("largest", 10.607e-6))
STEP, BOND, BONDS = 320e-21, 2e-12, 2.45e27          # O to H by light; a bond of water holds; bonds in a body
FAR, OH = 0.9, 0.96e-10                              # the farthest part; O to H
R = (3 * 0.070 / (4 * math.pi)) ** (1 / 3)           # a ball of 70 litres
ROOM = (0.070 / ATOMS) ** (1 / 3)                    # the room of one atom, side
MFP = 9 / 7 * 0.3608                                 # how far hard light goes in water before it makes a pair
DARK = 0.69 * 8.53e-27 * C ** 2                      # J/m3
BITS_Q = 3.6016 / math.log(2)                        # bits a quantum of warm light can hold at the most, on average
MUT = set()


def hole(ell):
    """The record's hole for N bits. Mass from the five-dimensional law, heat from its size."""
    l5 = (HBAR * G / C ** 3 * ell) ** (1 / 3)
    rh = (2 * N * math.log(2) / math.pi ** 2) ** (1 / 3) * l5
    energy = 3 * math.pi * rh ** 2 * C ** 4 / (8 * G * ell)
    return {"rh": rh, "E": energy, "kT": HBAR * C / (2 * math.pi * rh), "span": 2 * rh / C}


def holds(energy, volume, kinds=2):
    """The most bits free massless quanta of `kinds` can hold (source_capacity S1)."""
    return 4 / 3 * (math.pi ** 2 * kinds / 30 * volume) ** 0.25 * (energy / (HBAR * C)) ** 0.75 / math.log(2)


def flow(h, span, kinds):
    """The same for what leaves a hole's capture width, 2 r_h, within `span` seconds."""
    return holds(h["E"], math.pi * (2 * h["rh"]) ** 2 * C * span, kinds)


def least(h, kinds):
    """The least time for all N bits to leave so, at the energy the hole has: the count goes as the time to 1/4."""
    return h["span"] * (N / flow(h, h["span"], kinds)) ** 4


def lag(energy_ev, way=FAR):
    """How much later than light in the void a quantum of that energy is, after `way` of water."""
    return (21.4 / energy_ev) ** 2 / 2 * way / C


def release():
    out = {}
    for tag, ell in ENDS:
        h = hole(ell)
        q = N / BITS_Q                                        # quanta, if they are warm light that holds N bits with E
        eq = h["E"] / q
        reach = eq / (HBAR * C) * 2 * h["rh"]                 # the largest turn such a quantum brings from the mouth
        aim = HBAR * C / (2 * h["rh"]) * R / ROOM             # what one needs to be aimed at one atom at the rim
        if "beam" in MUT: aim = eq
        a, b = 1e-4, R
        for _ in range(200):                                  # from where on a shell of light has room for what is left
            m = (a + b) / 2
            fits = holds(h["E"], 4 * math.pi * m * m * h["span"] * C) >= N * (1 - (m / R) ** 3)
            a, b = (a, m) if fits else (m, b)
        h.update(quanta=q, each=eq, reach=reach, aim=aim, share={k: flow(h, h["span"], k) / N for k in (2, 106.75)},
                 least={k: least(h, k) for k in (2, 106.75)}, from_=b, bill=aim * ATOMS / h["E"])
        out[tag] = h
    return out


def passing(h, r):
    """What comes by for one atom at distance r: bits for all further out, quanta, joules, and quanta that hit it."""
    left = 1 - (r / R) ** 3
    patch = ROOM ** 2 / (4 * math.pi * r * r)
    return {"bits": N * left * patch, "quanta": h["quanta"] * patch, "J": h["E"] * patch,
            "hits": h["quanta"] * patch * ROOM / MFP}


# ---- a small world: cells in a row, neighbours meet turn by turn, a signal goes one cell a step at the most
CELLS, STEPS, MID = 12, 40, 5


def meet(a, b, u):
    return ((b, a), (a, a ^ b), (a ^ b, b), (0, b), (a, 1), (a & b, a | b))[int(u * 6)]


def cone(slope, start=11):
    return [start + slope * max(MID - x, x - MID - 1, 0) for x in range(CELLS)]


def course(read, build, runs=400):
    """Each cell of the original is read at its time on the front `read`, while it runs on untouched. The copy's cells
    are set going on the front `build`. A meeting needs both cells going. How often are the two alike two steps after
    the last cell was set going? (Later they grow alike by themselves, since the small world forgets.)"""
    rng, end = random.Random(720), max(max(read), max(build)) + 2
    same = 0
    for _ in range(runs):
        u = {(t, x): rng.random() for t in range(STEPS) for x in range(CELLS)}
        whole, seen = [rng.randrange(2) for _ in range(CELLS)], [0] * CELLS
        for t in range(end):
            for x in range(CELLS):
                if read[x] == t: seen[x] = whole[x]
            for x in range(t % 2, CELLS - 1, 2): whole[x], whole[x + 1] = meet(whole[x], whole[x + 1], u[t, x])
        copy = list(seen)
        for t in range(end):
            for x in range(t % 2, CELLS - 1, 2):
                if t >= max(build[x], build[x + 1]):
                    copy[x], copy[x + 1] = meet(copy[x], copy[x + 1], u[t, x])
        same += copy == whole
    return same, runs


def boost(t, x):
    """Somebody passes at 3/5 of light."""
    g, v = F(5, 4), F(3, 5)
    return g * (t - v * x), g * (x - v * t)


def checks():
    o, c = release(), []
    lo, hi = o["smallest"], o["largest"]
    gev = lambda j: j / EV / 1e9

    def add(tag, text, ok): c.append((tag, text, bool(ok)))
    add("B0 computed", "the record's hole comes back: %.2e and %.2e m, %.2e and %.2e J, kT %.2f and %.3f GeV" % (
        lo["rh"], hi["rh"], lo["E"], hi["E"], gev(lo["kT"]), gev(hi["kT"])),
        abs(lo["rh"] / 8.49e-18 - 1) < .01 and abs(hi["rh"] / 2.13e-16 - 1) < .01 and abs(hi["E"] / 6.1e17 - 1) < .02
        and abs(lo["E"] / 1.5e19 - 1) < .03)
    spans = [min(h["span"], 1e9) if "whole" not in MUT else h["least"][2] for h in (lo, hi)]
    add("B1 computed", "released within 2 r_h/c, %.1e and %.1e s, it is %.0f and %.0f times sharper than 320e-21 s, and "
        "the far part is %.1e s away" % (*spans, STEP / spans[0], STEP / spans[1], FAR / C),
        all(s < STEP / 1e5 for s in spans))
    add("B2 computed", "the shell is %.1e and %.1e m thick; %.1e quanta, %.2f an atom, of %.1f and %.2f GeV with %.1f "
        "bits each; %.1f bits an atom" % (spans[0] * C, spans[1] * C, lo["quanta"], lo["quanta"] / ATOMS,
                                         gev(lo["each"]), gev(hi["each"]), BITS_Q, N / ATOMS),
        .5 < lo["quanta"] / ATOMS < 1)
    late = FAR / C * (0.511e-3 / gev(hi["each"])) ** 2 / 2
    add("B3 computed", "an electron of the same energy comes %.0e s late (largest l), light of 100 keV %.0e s; from "
        "%.1f MeV on light is within 320e-21" % (late, lag(1e5), 21.4 * math.sqrt(FAR / C / 2 / STEP) / 1e6),
        lag(gev(hi["each"]) * 1e9) < STEP / 1e3 < STEP < lag(1e5))
    way = 2 * STEP * C * (13e3 / 21.4) ** 2
    add("B3b estimate", "light of 13 keV that a read sends out falls a whole step behind the front within %.0e m" % way,
        1e-5 < way < 1e-3)
    add("B4 exact", "two events on a light cone from one point stay on it for whoever passes; two at one instant don't "
        "stay at one", all(boost(abs(x), x)[0] == abs(boost(abs(x), x)[1]) for x in (F(-7), F(2), F(9)))
        and boost(F(0), F(2))[0] != boost(F(0), F(9))[0])
    one, flat, slow = cone(1), cone(0), cone(3)
    pair = (slow, slow) if "slow" in MUT else (flat, one) if "flat" in MUT else (one, one)
    r = {"cone, cone": course(*pair), "flat, flat": course(flat, flat), "flat, cone": course(flat, one),
         "slow, slow": course(slow, slow)}
    add("B5 exact, small world", "read and built on light's cone the copy ends as the original in %d of %d; on one "
        "instant %d; read at one instant, built on the cone %d; both on a front slower than signals %d" % (
            *r["cone, cone"], r["flat, flat"][0], r["flat, cone"][0], r["slow, slow"][0]),
        r["cone, cone"][0] == r["flat, flat"][0] == 400 and r["flat, cone"][0] < 200 and r["slow, slow"][0] < 200)
    nats = N * math.log(2)                                    # the same count with four ways to go, five kinds of wave
    warm = (3 / (4 * math.pi) * nats / (24 * 1.036928 / (8 * math.pi ** 2) * 5 * 4 * math.pi / 3 * 8 * 2)) ** 0.2
    waves = 1.25 * 3 / (4 * math.pi) / warm
    add("B6 computed", "in 2 r_h/c what leaves the mouth can bring at most %.0e of the bits as light, %.0e as every "
        "known kind, %.0e as the bulk's own gravity waves; for all "
        "of them it needs %.0f to %.0f s (smallest l), %.0f to %.0f s (largest)" % (
            hi["share"][2], hi["share"][106.75], waves, lo["least"][106.75], lo["least"][2],
            hi["least"][106.75], hi["least"][2]), hi["share"][106.75] < 1e-6 and lo["least"][106.75] > 1e10 * STEP)
    add("B7 computed", "such a quantum brings a turn of at most %.1f, some %d patches of sky for %.0e atoms at the rim; "
        "to be aimed at one atom it needs %.0e to %.0e GeV, %.0e times all there is" % (
            hi["reach"], (int(hi["reach"]) + 1) ** 2, 4 * math.pi * R * R / ROOM ** 2, gev(hi["aim"]), gev(lo["aim"]),
            hi["bill"]), hi["bill"] > 1e6 and lo["bill"] > 1e6)
    layers, tot = 2000, 0.0
    for i in range(layers):
        x = (i + .5) / layers
        tot += ATOMS * 3 * x * x / layers * (N / ATOMS)       # its atoms, 3.7 bits each
    add("B8 computed", "layer by layer the bits taken add up to %.4f of N; a shell of light has room for the rest only "
        "from %.1f cm (largest l) and %.1f cm (smallest) on" % (tot / N, 100 * hi["from_"], 100 * lo["from_"]),
        abs(tot / N - 1) < 2e-3 and .005 < hi["from_"] < R)
    p1, pr = passing(hi, .01), passing(hi, R)
    add("B9 estimate", "largest l, by one atom at 1 cm: %.0e bits, %.0e quanta, %.0f J, %.0f of them hit it; at the rim "
        "%.0e quanta, %.2f J, %.2f hit it. Its own quantum is met with a chance of %.0e, and %.0f in 100 meet something "
        "on the way" % (p1["bits"], p1["quanta"], p1["J"], p1["hits"], pr["quanta"], pr["J"], pr["hits"], ROOM / MFP,
                        100 * (1 - math.exp(-R / MFP))), p1["hits"] > 1 and ROOM / MFP < 1e-8)
    stays = (1 - math.exp(-R / MFP)) * 2 * R / 2 * 100 * 2e6      # two tracks, half the way, 2 MeV a cm
    add("B9b estimate", "so each quantum leaves some %.0f MeV in the body: %.0f MeV an atom, %.0e J, whatever the "
        "stock's density: %.0e times a bond" % (
            stays / 1e6, stays * hi["quanta"] / ATOMS / 1e6, stays * EV * hi["quanta"],
                                        stays * hi["quanta"] / ATOMS / 5), stays * hi["quanta"] / ATOMS > 1e6)
    per = [h["E"] / ATOMS / EV for h in (lo, hi)]
    may = 1.0 * 3500 * KG
    add("B10 computed", "E is %.1e and %.1e eV an atom, %.0e times a bond at the least, %.2f to %.1f of its rest "
        "energy; one degree of warmth is %.0e to %.0e of E, 5 Gy %.0e to %.0e" % (
            *per, per[1] / 5, hi["E"] / (KG * C * C), lo["E"] / (KG * C * C), may / lo["E"], may / hi["E"],
            5 * KG / lo["E"], 5 * KG / hi["E"]), per[1] > 1e7 * 5)
    v = [h["E"] / DARK for h in (hi, lo)]
    rad = [(3 * x / 4 / math.pi) ** (1 / 3) for x in v]
    fold = [math.pi * 2 * G * h["E"] / C ** 4 for h in (hi, lo)]
    add("B11 computed", "at the dark energy's density, %.1e J/m3, E is %.1e to %.1e m3, a ball of %.1e to %.1e km "
        "radius. By Einstein's law E standing in a ball of 1 m makes %.0e to %.0e m3 more room. The body's own room is "
        "0.07 m3, and to push air out of it takes %.0e J" % (DARK, *v, rad[0] / 1e3, rad[1] / 1e3, *fold, 101325 * .07),
        1e26 < v[0] < v[1] < 1e30 and fold[1] < 1e-20)
    clock = 2 * math.pi * HBAR / 4 / STEP
    add("B12 computed", "if each part waits for a set moment: clocks true to %.0e over the time light takes, %.1f keV "
        "each, %.0e J in all, %.0e of E" % (STEP / (FAR / C), clock / EV / 1e3, clock * ATOMS, clock * ATOMS / hi["E"]),
        clock * ATOMS < 1e-4 * hi["E"])
    add("B13 computed", "an atom that had to be brought even %.2f A within 320e-21 s would go at %.2f of light" % (
        OH * 1e10, OH / STEP / C), OH / STEP / C > .99)
    slip = [BONDS * h["span"] / BOND for h in (lo, hi)]
    add("B14 estimate", "a slip of the release's own width from part to part changes the course of %.0e to %.0e bonds "
        "of %.1e; the read's 320e-21 s, %.0e" % (*slip, BONDS, BONDS * STEP / BOND), slip[1] < BONDS * STEP / BOND / 1e5)
    light = 0.31
    add("B15 computed", "where light is %.2f as strong the front crosses the copy in %.2f of its own time, and the read "
        "has to sweep at %.1f times light to match; for stronger light than ours it would have to go slower than "
        "light" % (
            light, light, 1 / light), 1 / light > 1)
    same_e = hi["E"] / (KG * C * C)
    add("B16 computed", "E is the copy's own rest energy at l = %.0f nm only" % (ENDS[1][1] * same_e ** 3 * 1e9),
        ENDS[0][1] < ENDS[1][1] * same_e ** 3 < ENDS[1][1])
    return c


def table():
    o = release()
    for tag, h in o.items():
        print(tag, "l:", {k: v for k, v in h.items()})
        for r in (.001, .01, .05, .1, .2, R * .999):
            print("  r %.3f m " % r, {k: "%.1e" % v for k, v in passing(h, r).items()})


def main():
    if "--table" in sys.argv: return table()
    if "--mutants" in sys.argv:
        ms = [("slow", "read and built on a front slower than signals"),
              ("flat", "read at one instant, built on the cone"),
              ("whole", "the release takes the time its bits need as light"),
              ("beam", "quanta from the mouth can be aimed at no cost")]
        n = 0
        for m, why in ms:
            MUT.add(m); bad = [t.split()[0] for t, _, ok in checks() if not ok]; MUT.clear(); n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, s, ok in r: print("  [%s] %s: %s" % ("ok" if ok else "FAIL", t, s))
    print("selftest: %d/%d" % (sum(x[2] for x in r), len(r))); sys.exit(not all(x[2] for x in r))


if __name__ == "__main__":
    main()
