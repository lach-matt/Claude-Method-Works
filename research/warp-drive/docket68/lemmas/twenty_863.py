#!/usr/bin/env python3
"""twenty_863.py -- item 863: the twenty gaps at a change of orbit, in the table of every position built so far.

M, 863: "Twenty of its 36 gaps sit exactly where the kind of orbit changes. - do any of these correlate to the periodic
tables we built for the different positions of potential position n(s)"

Every table is drawn by one rule (n + l, then n): s | [h g f] | d | p, helium in the last column. A gap is an empty cell
with filled cells on both sides of it in its row. It stands at a step if those two hold different kinds of orbit.

  w1 ours: 36 gaps, 20 at a step, 2d (row 2) and 3d (row 3), between elements 4 and 5, 12 and 13 (exact)
  w2 x, z, d, e: the same twenty, cell for cell; c the same twenty with left and right, up and down turned (exact)
  w3 a: the same twenty and more, since only every other cell is filled (exact)
  w4 y and b: none of the twenty, and on the 18-column chart no gap at all (exact)
  w5 elements 4 to 13 alone give the twenty; without them they are not whole (exact)
  w6 why: a neutral atom's pulls over its pushes hang on the number of electrons alone, whatever the two charges (exact)
  w7 the walk table: the first 20 electrons go in alike at our light and with light's speed endless (READ, 2 fields)
  w8 measured (NIST listings held here): boron (row 2) and sodium (row 3) have 3d as their lowest d
  w9 the wide chart: each kind l leaves 4 (l - 1)(2 l + 1) gaps at steps: d 20, f 56, g 108, h 176; y alone 22, b none
  w10 the g column: empty in our rows 2 to 7; its first two rows hold y's 121 to 138 and 171 to 188 (exact)
  w11 the seams: 120 | 121 is a step, s to g; 240 | 241 and -1 | 1 are none (exact)
  w12 one to one (n to 120 + n, 240 + n): the steps at 4 and 12 land inside g; steps meet no more often than by chance
  w13 with w ways to spin in place of two the twenty would be 10 w (exact)
  w15 our biggest step is 3 (s to f, 56 | 57); 120 | 121 is the first of 4; 220 | 221 of 5 (exact)
  w14 the h column: y's own 22 gaps are filled by 221 to 240 and by b's first two, 241 and 242 (exact)
python3 twenty_863.py [--selftest | --mutants]
"""
import csv
import os
import re
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("REPO863") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
MUT = {}
KIND = "spdfghi"


def fill(last, ways=2):
    """(n, l, seat) of elements 1 to last, by the plain rule."""
    out, s = [], 1
    while len(out) < last:
        shells = [(n, s - n) for n in range(1, s + 1) if 0 <= s - n < n]
        if MUT.get("rule"):
            shells = [(s, l) for l in range(s)]
        for n, l in shells:
            out += [(n, l, k) for k in range(1, ways * (2 * l + 1) + 1)]
        s += 1
    return out[:last]


def cell(place, kinds, ways=2):
    n, l, k = place
    if l not in kinds:
        return None
    order = [0] + sorted((q for q in kinds if q), reverse=True)
    off = sum(ways * (2 * q + 1) for q in order[: order.index(l)])
    width = sum(ways * (2 * q + 1) for q in kinds)
    if (n, l, k) == (1, 0, ways) and not MUT.get("helium"):
        return 1, width
    return n + max(0, l - 1), off + k


def chart(numbers, kinds, ways=2):
    f = fill(max(numbers), ways)
    out = {}
    for z in numbers:
        c = cell(f[z - 1], kinds, ways)
        if c:
            out[c] = (z, f[z - 1])
    return out


def gaps(t):
    """empty cells with filled ones on both sides in the row -> (element left, element right, is it a step?)"""
    out = {}
    for p in {c[0] for c in t}:
        row = sorted(g for r, g in t if r == p)
        for a, b in zip(row, row[1:]):
            for g in range(a + 1, b):
                l, r = t[p, a], t[p, b]
                out[p, g] = (l[0], r[0], l[1][1] != r[1][1])
    return out


at_step = lambda t: {c for c, v in gaps(t).items() if v[2]}
POS = {
    "x": range(1, 121), "z": range(1, 121), "d": range(1, 121), "e": range(1, 241), "a": range(2, 241, 2),
    "y": range(121, 241), "b": range(241, 361),
}
WALL, WIDE = (0, 1, 2), {"x": (0, 1, 2, 3), "e": (0, 1, 2, 3, 4, 5), "y": (0, 1, 2, 3, 4, 5), "b": (0, 1, 2, 3, 4, 5)}


def by_kind(t, kinds, ways=2):
    """gaps at steps, counted by the kind whose column they stand in"""
    order = [0] + sorted((q for q in kinds if q), reverse=True)
    col, g = {}, 0
    for q in order:
        for _ in range(ways * (2 * q + 1)):
            g += 1
            col[g] = q
    out = {}
    for _, g in at_step(t):
        out[KIND[col[g]]] = out.get(KIND[col[g]], 0) + 1
    return out


def ratio(z, charge_p, charge_e):
    """neutral atom of z protons: number of electrons, and nucleus's pull on one over one other's push on it"""
    n = Fr(z) * charge_p / charge_e
    return n, (Fr(z) * charge_p * charge_e) / (charge_e**2) + (1 if MUT.get("ratio") else 0)


def walk():
    d = {}
    with open(os.path.join(ROOT, "LOWDIN-WALK.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            d.setdefault((r["field"], r["c"]), {})[int(r["Z"])] = r["entrant"]
    return d


def lowest_d(name):
    with open(os.path.join(ROOT, "tables", "nist-levels", name + "I_levels.csv"), encoding="utf-8") as f:
        rows = list(csv.reader(line for line in f if not line.startswith(("#", "Conf"))))
    ds = [(float(r[4]), int(m.group(1))) for r in rows if r[4] and (m := re.search(r"(?:^|\.)(\d+)d$", r[0]))]
    return min(ds)[1], min(n for _, n in ds)


def steps(lo, hi):
    f = fill(hi + 1)
    return {z - lo + 1 for z in range(lo, hi) if f[z - 1][1] != f[z][1]}


def compute():
    o = {"wall": {p: chart(r, WALL) for p, r in POS.items()}}
    o["ours"] = at_step(o["wall"]["x"])
    o["n"] = {p: (len(gaps(t)), len(at_step(t)), len(at_step(t) & o["ours"])) for p, t in o["wall"].items()}
    g = gaps(o["wall"]["x"])
    o["bounds"] = sorted({g[c][:2] for c in o["ours"]})
    turned = {(-p, 19 - q): v for (p, q), v in o["wall"]["x"].items()}
    if MUT.get("turn"):
        turned = {(-p, 18 - q if q > 4 else 19 - q): v for (p, q), v in o["wall"]["x"].items()}
    o["c"] = {(-p, 19 - q) for p, q in at_step(turned)}
    first, last = MUT.get("start", 4), 13
    o["alone"] = at_step(chart(range(first, last + 1), WALL)) == o["ours"]
    cut = ((5, 120), (4, 12), (13, 120), (5, 12))
    o["less"] = [len(at_step(chart(range(a, b + 1), WALL)) & o["ours"]) for a, b in cut]
    o["ratio"] = all(ratio(z, Fr(1), q)[0] == ratio(z, Fr(1), q)[1] for z in range(1, 121) for q in (Fr(1), Fr(1, 2)))
    w = walk()
    o["walk"] = len(w), len({tuple(v[z] for z in range(2, 21)) for v in w.values()})
    o["d"] = {k: lowest_d(k) for k in ("B", "Na")}
    o["wide"] = {p: by_kind(chart(POS[p], k), k) for p, k in WIDE.items()}
    ew = chart(POS["e"], WIDE["e"])
    col = [(v[0], c[0]) for c, v in ew.items() if v[1][1] == 4]
    o["g"] = sorted(z for z, _ in col), sorted({p for _, p in col})
    o["h"] = [z for z, (_, l, _) in enumerate(fill(292), 1) if l == 5]
    ga = gaps(o["wall"]["a"])
    o["a edge"] = sorted({tuple(v // 2 for v in ga.get(c, (0, 0))[:2]) for c in o["ours"]})
    f = fill(361)
    o["seams"] = f[119][:2], f[120][:2], f[239][:2], f[240][:2]
    sx, sy, sb = steps(1, 120), steps(121, 240), steps(241, 360)
    o["steps"] = len(sx), len(sy), len(sb), sorted(sx & sy), sorted(sx & sb)
    o["land"] = [f[z + s - 1][1] for s in (120, 240) for z in (4, 5, 12, 13)]
    jump = [(z, abs(f[z][1] - f[z - 1][1])) for z in range(1, 360)]
    o["jump"] = max(j for z, j in jump if z < 120), min(z for z, j in jump if j == 4), min(z for z, j in jump if j == 5)
    o["ways"] = [len(at_step(chart(range(1, len(fill_to_p(w)) + 1), WALL, w))) for w in (1, 2, 3)]
    return o


def fill_to_p(ways):
    """enough elements to finish row 4, for any number of ways to spin"""
    return [p for p in fill(400, ways)[: ways * 18]]


def checks(o):
    n = o["n"]
    two = {(p, g) for p in (2, 3) for g in range(3, 13)}
    return [
        ("w1 ours: 36 gaps, 20 at a step, rows 2 and 3 under d, between 4 and 5, 12 and 13",
         n["x"] == (36, 20, 20) and o["ours"] == two and o["bounds"] == [(4, 5), (12, 13)]),
        ("w2 z, d, e the same twenty; c the same twenty turned over",
         all(n[p] == (36, 20, 20) for p in "zde") and o["c"] == o["ours"]),
        ("w3 a holds the same twenty, and more gaps besides", n["a"][2] == 20 and n["a"][0] > 36 and n["a"][1] > 20),
        ("w4 y and b: no gap at all on the 18-column chart", n["y"] == (0, 0, 0) and n["b"] == (0, 0, 0)),
        ("w5 elements 4 to 13 alone give the twenty; without 4, or without 13, half; without both none",
         o["alone"] and o["less"] == [10, 10, 0, 0]),
        ("w6 pull over push is the number of electrons, for our electron and one of half the charge", o["ratio"]),
        ("w7 four walks (two fields, two speeds of light): one order for the first 20", o["walk"] == (4, 1)),
        ("w8 measured: boron and sodium have 3d as their lowest d; no 2d", set(o["d"].values()) == {(3, 3)}),
        ("w9 wide: x d 20 f 56; e also g 108 h 176; y h 22; b none",
         o["wide"] == {"x": {"d": 20, "f": 56}, "e": {"d": 20, "f": 56, "g": 108, "h": 176}, "y": {"h": 22}, "b": {}}
         and all(o["wide"]["e"][KIND[l]] == 4 * (l - 1) * (2 * l + 1) for l in (2, 3, 4, 5))),
        ("w10 the g column to 240 holds 121 to 138 and 171 to 188, rows 8 and 9",
         o["g"] == (list(range(121, 139)) + list(range(171, 189)), [8, 9])),
        ("w14 the h column to 292 holds 221 to 242: y's last twenty and b's first two; a's edges are its 2, 3 and 6, 7",
         o["h"] == list(range(221, 243)) and o["a edge"] == [(2, 3), (6, 7)]),
        ("w11 seams: 8s | 5g at 120, 6h | 6h at 240", o["seams"] == ((8, 0), (5, 4), (6, 5), (6, 5))),
        ("w12 one to one the four places land in g, g, g, g and g, g, g, g; steps 18, 10, 10, common 2 and 1",
         o["land"] == [4] * 8 and o["steps"][:3] == (18, 10, 10) and o["steps"][3:] == ([18, 48], [20])),
        ("w15 the biggest step in ours is 3; the first of 4 is at 120, the first of 5 at 220", o["jump"] == (3, 120, 220)),
        ("w13 1, 2, 3 ways to spin: 10, 20, 30", o["ways"] == [10, 20, 30]),
    ]


def report():
    o = compute()
    for k in ("n", "bounds", "less", "walk", "d", "wide", "g", "h", "a edge", "seams", "steps", "land", "ways"):
        print(k, o[k])
    ok = True
    for name, good in checks(o):
        ok &= good
        print("PASS" if good else "FAIL", name)
    return ok


MUTANTS = [{"rule": 1}, {"helium": 1}, {"ratio": 1}, {"turn": 1}, {"start": 5}]


def patched():
    """broken copies made by swapping one piece of the program for a wrong one"""
    g = globals()
    keep = {k: g[k] for k in ("walk", "lowest_d", "at_step", "steps", "POS", "by_kind")}
    w = keep["walk"]()
    bad = {k: dict(v) for k, v in w.items()}
    bad["hf", "inf"][19] = "3d"
    yield "walk", lambda: g.update(walk=lambda: bad)
    yield "2d in boron", lambda: g.update(lowest_d=lambda n: (2, 2) if n == "B" else (3, 3))
    yield "every gap a step", lambda: g.update(at_step=lambda t: set(gaps(t)))
    yield "y starts at 119", lambda: g.update(POS={**keep["POS"], "y": range(119, 241)})
    yield "b starts at 169", lambda: g.update(POS={**keep["POS"], "b": range(169, 361)})
    yield "a by 5n", lambda: g.update(POS={**keep["POS"], "a": range(5, 601, 5)})
    yield "steps one off", lambda: g.update(steps=lambda lo, hi: {z + (lo > 1) for z in keep["steps"](lo, hi)})
    less = lambda t, k: {a: b for a, b in keep["by_kind"](t, k).items() if a != "g"}
    yield "g left out", lambda: g.update(by_kind=less)
    yield "reset", lambda: g.update(keep)


def mutants():
    caught = total = 0
    for m in MUTANTS:
        MUT.clear(), MUT.update(m)
        try:
            bad = not all(g for _, g in checks(compute()))
        except (ValueError, IndexError) as e:
            bad, m = False, f"{m}: broke with {e!r}"
        MUT.clear()
        caught, total = caught + bad, total + 1
        print("caught" if bad else "MISSED", m)
    g = globals()
    keep = {k: g[k] for k in ("walk", "lowest_d", "at_step", "steps", "POS", "by_kind")}
    for name, do in list(patched())[:-1]:
        g.update(keep)
        do()
        try:
            bad = not all(ok for _, ok in checks(compute()))
        except (ValueError, IndexError) as e:
            bad, name = False, f"{name}: broke with {e!r}"
        caught, total = caught + bad, total + 1
        print("caught" if bad else "MISSED", name)
    g.update(keep)
    print(f"{caught}/{total}")
    return caught == total


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else report()) else 1)
