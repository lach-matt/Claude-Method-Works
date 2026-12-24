#!/usr/bin/env python3
"""three_tables.py -- items 689 and 690: three periodic tables, x(n), y(n) and z(n), and what makes each stable.

M, 689: "Let us call our universe and its periodic table position x(n). Build the periodic table that is elements
121-240 and define the energy conditions that make it stable ... position y(n)." M, 690: "position z(n), build a
universe/periodic table that mimics our 1-120, BUT every atom in that universe contains twice as many neutrons".

The nucleus is a drop: B = av A - as A^(2/3) - q ac Z(Z-1)/A^(1/3) - k aa (N-Z)^2/(A(1 + b A^(-1/3))) + pairing, its
six numbers fitted here to the 2484 measured masses of AME2020 from A = 16 on. q is light's strength over ours, k the
cost of an excess of neutrons over ours.

  T1 (computed) The drop on our own table. It is right to 2.8 MeV. By it the last element that keeps ten billion
     years, by alpha decay, is 90, thorium, as it is in nature.
  T2 (computed) y(n): what weaker light does. An element counts as lasting if some beta-stable nucleus of it resists
     splitting as well as lead-208 does and has no alpha decay shorter than ten billion years. At our light's strength
     none of 121 to 240 lasts. At 0.55 the first 20 do, at 0.43 the first 56, and at 0.31 all 120. Splitting decides
     it. Alpha decay asks only for 0.6 and the electrons for 0.7 (READ, 2202.04228: Z below 168 over the strength).
  T3 (computed, local exchange; the walk of tools/lowdin_walk.py carried from 121 to 240 at 0.3 of our light) y(n)'s
     shells fill as the plain rule says, 5g 6f 7d 8p 9s 6g 7f 8d 9p 10s 6h, but for 8 elements where two shells
     cross. At our own strength they would not (READ, 2301.01740). Drawn Janet's way y(n) is not closed: 240 falls 20
     places into a row of 72, and 30 cells are missing. As the second half of a table of two halves it is closed, E =
     0.
  T4 (read, AME2020; computed) z(n): the light half is here already. Double the neutrons of the commonest isotope of
     every element to calcium: 18 of the 20 nuclei are in the mass table, and each holds together there. Hydrogen-1
     has no neutron to double: z(1) is x(1).
  T5 (computed) z(n): what it asks. Beta decay has to be off. The neutrons do not leak out of the light ones, and in
     the heavy ones not if an excess of neutrons costs 0.77 of what it does here. Nothing else: every one of the 120
     splits less easily than lead, and none has alpha decay.
  T6 (computed) The other way for z(n) kills hydrogen. A neutron lighter by some 21 MeV would settle most of the light
     ones against beta decay without touching the weak force; no one amount does for all; and beyond 0.78 MeV
     hydrogen-1 itself turns into a neutron.
  T7 (computed, tools/cypher.py) The three positions as an index: (which half, neutrons doubled) = (0,0), (1,0),
     (0,1). E = 1. It asks for a fourth, (1,1): elements 121 to 240 with twice the neutrons. Its last element is as
     firm as lead at a light of 0.48, and y's only at 0.31.
  T8 (computed, exact) Both maps are one to one: n to 120 + n, and (Z, N) to (Z, 2N) on all 289 natural isotopes.
  T9 (computed, the same field) How far x(n) and y(n) mimic each other. Far out every level is hydrogen's, shifted.
     For orbits of number 5 and more the shifts of n and 120 + n agree to 0.08 in all 120 pairs. For s, p, d and f
     they agree no better than chance.

WHAT THIS IS NOT. A drop has no shells, so single elements may do better or worse. Splitting is judged by the drop's
ratio alone. The strong force's own law is not changed, only two of the drop's numbers. Nobody has made an element
past 118.

python3 three_tables.py [--selftest | --mutants]
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import janet_120 as ja  # noqa: E402

MUT = {}
WORDS = {689: ("Build the periodic table that is elements 121-240", "two subindexes of a larger index"),
         690: ("every atom in that universe contains twice as many neutrons",)}
HYD, NEU, ALPHA = 7.28897106, 8.0713181, 28.2957                    # MeV: AME2020's hydrogen and neutron; helium-4 bound
E2, HBARC, AMU = 1.4399645, 197.32698, 931.494


def table():
    """AME2020: (Z, N) -> (mass excess in MeV, measured or estimated); and the natural isotopes with their shares"""
    ex, iso = {}, {}
    with open(os.path.join(ROOT, "extracted", "archives", "restore-point-2-13", "captures", "AME2020-TableI.tsv"),
              encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                z, n, _, sym, m, _, kind = line.rstrip("\n").split("\t")[:7]
                ex[(int(z), int(n))] = (float(m) / 1000, kind.strip())
    with open(os.path.join(ROOT, "tables", "ciaaw", "ISOTOPIC-COMPOSITIONS.tsv"), encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t") for line in f if not line.startswith("#")][1:]
    for r in rows:
        iso.setdefault(int(r[0]), []).append((float(r[3] or r[7] or 0), int(r[2])))
    return ex, iso


class Drop:
    def __init__(self, ex):
        keys = [k for k, v in ex.items() if v[1] == "M" and sum(k) >= 16]
        z, n = np.array(keys, float).T
        b = np.array([k[0] * HYD + k[1] * NEU - ex[k][0] for k in keys])
        fit = least_squares(lambda p: self.bind(z, n, p=p) - b, [15.7, 17.8, 0.7, 25, 1.4, 11])
        self.p, self.rms, self.count = fit.x, float(np.sqrt((fit.fun ** 2).mean())), len(keys)

    def bind(self, z, n, q=1.0, k=1.0, p=None):
        p = self.p if p is None else p
        a = z + n
        pair = (np.mod(z, 2) == 0) * 1.0 + (np.mod(n, 2) == 0) - 1
        return (p[0] * a - p[1] * a ** (2 / 3) - q * p[2] * z * (z - 1) / a ** (1 / 3)
                - k * p[3] * (n - z) ** 2 / a / (1 + p[4] * a ** (-1 / 3)) + p[5] * pair / np.sqrt(a))

    def steady(self, z, q=1.0, k=1.0):
        """the neutron numbers at which element z cannot change into a neighbour of its own mass number"""
        n = np.arange(int(0.8 * z), int(2.5 * z) + 6, dtype=float)

        def mass(d):
            return d * (HYD - NEU + (1 - q)) - self.bind(z + d, n - d, q, k)      # light's part of neutron less proton
        return n[(mass(0) <= mass(1)) & (mass(0) <= mass(-1))]

    def split(self, z, n, q=1.0):
        """how near to splitting: light's push over twice the skin's hold"""
        return q * self.p[2] * z * z / (2 * self.p[1] * (z + n))

    def alpha(self, z, n, q=1.0, k=1.0):
        return ALPHA + 0.75 * (1 - q) + self.bind(z - 2, n - 2, q, k) - self.bind(z, n, q, k)

    def life(self, z, n, q=1.0, k=1.0):
        """log10 of the alpha half-life in seconds, by the Gamow factor; 999 if it has none"""
        e, a = float(self.alpha(z, n, q, k)), z + n
        if e <= 0:
            return 999.0
        r, turn = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 2 * (z - 2) * E2 * q / e
        if turn <= r:
            return -22.0
        mu, x = 4 * (a - 4) / a * AMU, r / turn
        g = math.sqrt(2 * mu * e) / HBARC * turn * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
        return math.log10(math.log(2) * 2 * r / (math.sqrt(2 * e / mu) * 2.998e23)) + 2 * g / math.log(10)

    def lasts(self, z, q=1.0, lead=True):
        bar = self.split(82, 126)
        return any(self.life(z, n, q) > 17.5 and (not lead or self.split(z, n, q) <= bar) for n in self.steady(z, q))


def ours(iso, drop, ex):
    """one N for each of our elements: its commonest isotope; and for those with none, the middle of its steady ones"""
    out = {z: max(v)[1] - z for z, v in iso.items()}
    for z in range(1, 121):
        if z not in out:
            s = drop.steady(z)
            out[z] = int(s[len(s) // 2])
    return out


def compute():
    ex, iso = table()
    d = Drop(ex)
    n0 = ours(iso, d, ex)
    o = {"words": all(w in " ".join(el._item(i).split()) for i, ws in WORDS.items() for w in ws),
         "rms": (d.rms, d.count), "last": [z for z in range(60, 121) if d.lasts(z, lead=False)]}
    light = (1.0, 0.6, 0.55, 0.5, 0.43, 0.4, 0.31)
    o["y"] = {q: [z - 120 for z in range(121, 241) if d.lasts(z, q)] for q in light}
    lo, hi = 0.3, 1.0
    for _ in range(12):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if all(d.lasts(z, mid, lead=False) for z in range(230, 241)) else (lo, mid)
    o["alpha only"] = lo
    with open(os.path.join(HERE, "data", "tables_689.json"), encoding="utf-8") as f:
        o["walk"] = json.load(f)
    order = ja.filling(12)
    o["rule"] = ["%d%s" % (n, "spdfghi"[l]) for _, l, n in order][120:240]
    o["E"] = ja.defect(ja.drawn(240, order)[120:])
    two = {(h, c) for h in (0, 1) for c in range(120)}
    o["halves"] = all((max(a[0], b[0]), max(a[1], b[1])) in two for a in two for b in two)
    o["z light"] = zlight(ex, iso)
    mult = 1 if MUT.get("not_doubled") else 2
    cost = {}
    for z in range(21, 121):
        n, a, b = mult * n0[z], 0.0, 1.6
        for _ in range(24):
            m = (a + b) / 2
            f = [float(d.bind(z, n - j, k=m)) for j in (0, 1, 2)]
            a, b = (m, b) if f[0] > f[1] and f[0] > f[2] else (a, m)
        cost[z] = a
    o["cost"], o["least"] = cost, min(cost.values())
    o["z split"] = max(float(d.split(z, mult * n0[z])) for z in range(2, 121)), float(d.split(82, 126))
    o["z alpha"] = max(float(d.alpha(z, mult * n0[z], k=min(1.0, cost.get(z, 1.0)))) for z in range(21, 121))
    pairs = [(z, a - z) for z, v in iso.items() for _, a in v]
    o["map"] = (len(pairs), len({(z, 2 * n) for z, n in pairs}))
    o["cypher"] = positions()
    lv = o["walk"]["shifts"]
    off = np.array([lv["y at 0.3"], lv["x"]]).round(4)
    off = np.abs((off[0] - off[1] + 0.5) % 1 - 0.5)
    o["mimic"] = off.max(0), np.median(off, 0)
    fourth = 0.2
    while True:
        s = d.steady(240, 0.31)
        if d.split(240, 2 * float(s[len(s) // 2]), fourth + 0.01) > d.split(82, 126):
            break
        fourth += 0.01
    o["fourth"] = fourth
    return o


def zlight(ex, iso):
    """T4, T6: to calcium, the nucleus with twice the neutrons: is it in the table, is it held; and its beta energies"""
    got, win = [], []
    for z in range(1, 21):
        n = 2 * (max(iso[z])[1] - z)
        if (z, n) not in ex:
            continue
        m = ex[(z, n)][0]
        held = n == 0 or (ex[(z, n - 1)][0] + NEU > m and ex[(z, n - 2)][0] + 2 * NEU > m)
        got.append((z, held))
        if n and (z - 1, n + 1) in ex:
            win.append((m - ex[(z + 1, n - 1)][0], ex[(z - 1, n + 1)][0] - m))
    return got, win


def positions():
    spec = importlib.util.spec_from_file_location("cypher_tt", os.path.join(ROOT, "tools", "cypher.py"))
    c = importlib.util.module_from_spec(spec)
    sys.modules["cypher_tt"] = c
    spec.loader.exec_module(c)
    cells = [(0, 0), (1, 0), (0, 1)]
    full = c.op_order(c.Index("positions", ["which half", "neutrons doubled"], cells), {})[0]
    return len(full) - 3, ja.defect(cells), sorted(set(map(tuple, full)) - set(cells))


def checks(o):
    r = [("T0", "read", "M's words 689 and 690", o["words"])]
    r.append(("T1", "computed", "the drop is right to %.2f MeV on %d masses; the last element that lasts by it: %d" % (
        *o["rms"], max(o["last"])), o["rms"][0] < 3 and o["rms"][1] == 2484 and max(o["last"]) == 90))
    y = o["y"]
    r.append(("T2", "computed", "how many of y's 120 last: %s; alpha decay alone allows light to %.2f" % (
        ", ".join("%d at %.2f" % (len(v), q) for q, v in y.items()), o["alpha only"]),
        len(y[1.0]) == 0 and set(range(1, 21)) <= set(y[0.55]) and set(range(1, 57)) <= set(y[0.43])
        and len(y[0.31]) == 120 and 0.5 < o["alpha only"] < 0.7))
    got = [e for _, e in o["walk"]["y at 0.3"]]
    off = sum(a != b for a, b in zip(got, o["rule"]))
    first = []
    for e in got:
        if e not in first:
            first.append(e)
    r.append(("T3", "computed", "y's shells begin in the order %s; %d of 120 places differ from the plain rule; missing "
              "cells drawn Janet's way %d, as a second half none: %s" % (" ".join(first), off, o["E"], o["halves"]),
              len(got) == 120 and off <= 24 and o["E"] == 30 and o["halves"]
              and {e: got.count(e) for e in ("5g", "6f", "7d", "8p", "6g")} == {"5g": 18, "6f": 14, "7d": 10, "8p": 6,
                                                                                 "6g": 18}))
    light, win = o["z light"]
    lo, hi = max(a for a, _ in win), min(b for _, b in win)
    r.append(("T4", "read; computed", "of the first 20 elements %d have their double-neutron nucleus in the mass table, "
              "and %d are held" % (len(light), sum(h for _, h in light)), len(light) == 18 and all(h for _, h in light)))
    r.append(("T5", "computed", "an excess of neutrons may cost at most %.2f of ours (at %d); the easiest to "
              "split stands "
              "at %.2f, lead at %.2f; the most alpha energy %.1f MeV" % (
                  o["least"], min(o["cost"], key=o["cost"].get), *o["z split"], o["z alpha"]),
              0.7 < o["least"] < 0.85 and o["z split"][0] < o["z split"][1] and o["z alpha"] < 0))
    best = max(sum(a <= x / 10 <= b for a, b in win) for x in range(300))
    r.append(("T6", "computed", "each light one that can be tested wants a neutron lighter by at least %.1f to "
              "%.1f MeV; "
              "one amount does for %d of %d (all would need %.1f and at most %.1f); hydrogen turns at 0.78" % (
                  min(a for a, _ in win), lo, best, len(win), lo, hi), min(a for a, _ in win) > 0.78))
    e, e2, ask = o["cypher"]
    r.append(("T7", "computed", "the three positions: E = %d (counted here: %d), asking for %s; its last element is as "
              "firm as lead to a light of %.2f" % (e, e2, ask[0], o["fourth"]), e == e2 == 1 and o["fourth"] > 0.4))
    r.append(("T8", "computed, exact", "%d natural isotopes, %d different ones with their neutrons doubled" % o["map"],
              o["map"][0] == o["map"][1] == 289))
    top, mid = o["mimic"]
    r.append(("T9", "computed", "how far apart the level shifts of n and 120 + n are, for s p d f g h i: middle "
              "%s; most %s"
              % (" ".join("%.2f" % v for v in mid), " ".join("%.2f" % v for v in top)),
              max(top[5:]) < 0.08 and min(mid[:4]) > 0.15))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """not_doubled: z's heavy nuclei given our own neutrons"""
    MUT["not_doubled"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] not_doubled: %s" % ("caught" if "T5" in bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % ("T5" in bad))
    return "T5" in bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
