#!/usr/bin/env python3
"""bits_shared.py -- items 689 and 690: how many bits x(n) shares with y(n) and z(n), and whether they are all there at
the bounce.

M, 689: "Yes, the entanglement is itself the map, but we're going to strengthen it by determining how many bits are
already shared, and whether they are all there at the bounce."

The hole is n quantum bits. At the start it shares s of them with position n, our partner there. A README of plain
bits falls in, one on each carrier, and is stirred into the hole, which shines out as much as it takes in. At the end
the hole opens on the other side. Counted exactly, on random circuits (686's simulator).

  S1 (computed) One for one. If the carriers are plain matter, as many README bits come out as were shared beforehand.
     Nothing shared, nothing arrives. So a README of N bits asks for N, and no less. The count falls short by about
     one bit in all, whatever the size.
  S2 (computed) If the carriers themselves are shared with position n, as the ruled map has it, for it joins our whole
     cell to theirs, all N arrive even with a hole that began with nothing. If the hole is shared as well there is
     room for two bits on each carrier (Bennett and Wiesner's superdense coding).
  S3 (computed) If the carriers are entangled with something that stays here, nothing arrives.
  S4 (computed) Where it is at the bounce. All of it is over there, in what came through together with the partners
     that were there already, and in neither alone. Our glow holds none of it, and nobody here could read it off
     shared carriers before they fell. A hole that began full is still shared full when it opens.
  S5 (computed) If part of the hole does not come through, plain carriers lose more than that part. Shared ones keep
     more.
  S6 (computed) The tables' part, joined one to one. 120 against 120 share log2 120 = 6.91 bits for each atom, and
     naming a body's elements takes 1.42 of them. The other 14.79 bits of 16.21 say where the atom is (item 108's
     count), and no periodic table holds those. They have to be shared through the places.
  S7 (computed, exact) By the Method's own measure, log2 d(x,y), which counts how far two cells differ. y(n) is 120
     places from x(n): 6.92 bits for every atom. z(n) differs by its extra neutrons only: log2(N + 1), so 3.17 for
     oxygen, 2.81 for carbon and 0 for hydrogen, which has no neutron to double. Over a body's atoms, 1.16.

WHAT THIS IS NOT. That the entanglement is the map is M's (689), and that what falls in is shared with position n is
M's (100, 140). What is computed is what follows for the count. The stirring stands for the hole's own mixing.

python3 bits_shared.py [--selftest | --mutants]
"""
import math
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import ell_leak as el  # noqa: E402
import measure  # noqa: E402
import three_tables as tt  # noqa: E402
from entangle_cells import Clifford  # noqa: E402

MUT = {}
WORDS = ("determining how many bits are already shared, and whether they are all there at the bounce",
         "the entanglement is itself the map")
SYM = {"H": 1, "C": 6, "N": 7, "O": 8, "F": 9, "Na": 11, "Mg": 12, "Si": 14, "P": 15, "S": 16, "Cl": 17, "K": 19,
       "Ca": 20, "Fe": 26, "Cu": 29, "Zn": 30, "Se": 34, "Br": 35, "Rb": 37, "Sr": 38, "I": 53, "Ba": 56, "Pb": 82}


def trip(n, s, kind, bits, seed, through=1.0):
    """n: the hole's quantum bits; s: how many it shares with position n at the start; kind: what the README rides on;
    bits: the README's.  Back: README bits over there; in what came through alone; in our glow; read here before it
    falls; and what came through and its partners share at the end"""
    rng, at = random.Random(seed), [0]

    def new(m):
        at[0] += m
        return list(range(at[0] - m, at[0]))
    partner, hole, into, other = new(n), new(n), new(n), new(n)
    book, lost = new(bits), new(bits)
    c = Clifford(at[0])
    for i in range(s):
        c.bell(partner[i], hole[i])
    if kind != "plain":                                   # 'shared': with position n; 'here': with something here
        for i in range(n):
            c.bell(other[i], into[i])
    for k in range(bits):                                          # a plain bit: on record, and its copy out of reach
        q = into[k % n]
        c.h(book[k])
        c.cx(book[k], lost[k])
        if k >= n:                                                 # the second bit on a carrier turns its sign
            c.h(q)
        c.cx(book[k], q)
        if k >= n:
            c.h(q)

    def known(part):
        return c.entropy(book) + c.entropy(part) - c.entropy(book + part) if book else 0
    before, glow = known(into), []
    for q in into:
        hole.append(q)
        if not MUT.get("still"):
            c.stir(hole, rng)
        glow.append(hole.pop(rng.randrange(len(hole))))
    hole = hole[:round(through * n)]
    there = partner + (other if kind == "shared" else [])
    both = (c.entropy(hole) + c.entropy(there) - c.entropy(hole + there)) / 2
    return known(hole + there), known(hole), known(glow), before, both


def mean(*a, tries=8, **k):
    return [float(v) for v in np.mean([trip(*a, seed=100 + t, **k) for t in range(tries)], 0)]


def body():
    """S6, S7: a 70 kg body by item 108's count: bits for an atom's element and its place; and by the Method's measure"""
    ob = measure.object_bits()
    atoms, whole = ob["atoms"], max(g["bits"] for g in ob["grid"].values()) / ob["atoms"]
    counts, _ = measure.atom_counts()
    ex, iso = tt.table()
    extra = {e: (0 if e not in SYM else max(iso[SYM[e]])[1] - SYM[e]) for e in counts}
    total = sum(counts.values())
    known = sum(v for e, v in counts.items() if e in SYM) / total
    z = sum(v * math.log2(extra[e] + 1) for e, v in counts.items()) / total
    return {"atoms": atoms, "element": ob["species_bits_per_atom"], "whole": whole, "z": z, "known": known,
            "one": {e: math.log2(extra[e] + 1) for e in ("H", "C", "O")}, "hydrogen": counts["H"] / total}


def compute(n=8):
    o = {"words": all(w in " ".join(el._item(689).split()) for w in WORDS), "n": n}
    o["plain"] = [mean(n, s, "plain", n) for s in range(n + 1)]
    o["shared"] = {(s, k): mean(n, s, "shared", k) for s in (0, n) for k in (n, 2 * n)}
    o["short"] = [(m, m - mean(m, m, "plain", m)[0], m - mean(m, 0, "shared", m)[0]) for m in (4, 8, 16)]
    o["end"] = mean(n, n, "shared", 0)[4]
    o["here"] = mean(n, n, "here", n)
    o["part"] = {(kind, p): mean(n, n, kind, n, through=p)[0] for kind in ("plain", "shared") for p in (0.5, 0.75)}
    o["body"] = body()
    return o


def checks(o):
    n, p, sh = o["n"], o["plain"], o["shared"]
    r = [("S0", "read", "M's words 689", o["words"])]
    r.append(("S1", "computed", "README bits over there, of %d, for 0 to %d shared beforehand: %s" % (
        n, n, ", ".join("%.1f" % v[0] for v in p)),
        all(abs(v[0] - s) <= 1.3 for s, v in enumerate(p)) and all(b[0] >= a[0] - 0.4 for a, b in zip(p, p[1:]))
        and all(max(a, b) < 2 for _, a, b in o["short"])))
    r.append(("S2", "computed", "shared carriers: %.1f of %d from a hole that began with nothing, %.1f of %d "
              "from one that "
              "began full; short of the whole at sizes %s by %s" % (
                  sh[(0, n)][0], n, sh[(n, 2 * n)][0], 2 * n, ", ".join("%d" % v[0] for v in o["short"]),
                  ", ".join("%.1f" % v[2] for v in o["short"])),
              n - sh[(0, n)][0] < 2 and 2 * n - sh[(n, 2 * n)][0] < 2))
    r.append(("S3", "computed", "carriers entangled with something here: %.1f of %d" % (o["here"][0], n),
              o["here"][0] < 0.12 * n))
    v = sh[(n, n)]
    r.append(("S4", "computed", "shared carriers, full hole: %.1f of %d over there; %.1f in what came through "
              "alone, %.1f "
              "in our glow, %.1f read here before; with no README the hole shares %.1f of %d when it opens" % (
                  v[0], n, v[1], v[2], v[3], o["end"], n),
              v[0] > 0.95 * n and v[1] < 0.5 and v[2] < 0.5 and v[3] < 0.5 and o["end"] > 0.95 * n))
    q = o["part"]
    r.append(("S5", "computed", "with half, or three quarters, of the hole through: plain %.1f and %.1f, shared "
              "%.1f and "
              "%.1f of %d" % (q[("plain", 0.5)], q[("plain", 0.75)], q[("shared", 0.5)], q[("shared", 0.75)], n),
              q[("plain", 0.5)] < n / 2 < q[("shared", 0.5)] and q[("plain", 0.75)] < 0.75 * n < q[("shared", 0.75)]))
    b = o["body"]
    r.append(("S6", "computed", "120 against 120 one to one: %.3f bits; a body's atom needs %.3f for its "
              "element and %.2f "
              "for its place" % (math.log2(120), b["element"], b["whole"] - b["element"]),
              abs(b["element"] - 1.4168) < 1e-3 and abs(b["whole"] - 16.21) < 0.01 and math.log2(120) > b["element"]))
    r.append(("S7", "computed, exact", "by the Method's measure: y %.2f for every atom; z %.2f for oxygen, %.2f "
              "for carbon, "
              "%.0f for hydrogen (%.0f %% of the atoms), %.2f over the body" % (
                  math.log2(121), b["one"]["O"], b["one"]["C"], b["one"]["H"], 100 * b["hydrogen"], b["z"]),
              b["one"]["H"] == 0 and abs(b["z"] - 1.16) < 0.01 and b["known"] > 0.9999))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """still: a hole that does not mix"""
    MUT["still"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] still: %s" % ("caught" if bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % bool(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
