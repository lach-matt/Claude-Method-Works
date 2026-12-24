#!/usr/bin/env python3
"""eight_positions.py -- items 691 and 692: positions a(n), b(n), c(n), d(n) and e(n), beside x(n), y(n), z(n).

M, 691: "The next positions to build are position a(n) - elements 1-120 where every atom contains twice as many
electrons, position b(n) - elements 241-360, position c(n) elements -120 - -1, position d(n) - elements 1-120 where
the primordial gravity field value is half of what ours is." M, 692: "Also position e(n) - elements 1-240 in one
universe".

  P1 (read; computed) a(n) with our electron's charge. An atom of Z protons and 2Z electrons is charged -Z. Lieb's
     bound, fewer than 2Z + 1, just lets it be; Nam's, below 1.22 Z + 3 Z^(1/3), forbids it from element 8 on; and no
     atom has been found to hold two electrons too many. That leaves element 1, the hydrogen ion H-, which is real.
  P2 (computed, exact) a(n) with an electron of half the charge. Then every atom is neutral, and it is one we know:
     element n of a(n) is element 2n with light a quarter as strong. Every term agrees, the pull, the push between
     electrons and the push between nuclei, so its molecules are those of 2n too, 4 times the size and 16 times as
     weakly bound.
  P3 (computed) What that leaves out. a(n) has the even elements only. Hydrogen is a noble gas there, helium's. Of a
     body's atoms 64 in 100 have an odd number and no partner in a(n) by their electrons.
  P4 (computed) b(n) lasts, all 120, with light 0.20 of ours. In a universe with that light 1 to 240 last as well.
  P5 (computed, local exchange, at 0.2 of our light) b(n)'s shells: 6h 7g 8f 9d 10p 11s 7h 8g 9f 10d 11p, in the plain
     rule's order, 6 places of 120 aside. It is the first stretch of 120 with no new kind of orbit in it. The next
     would come at 365. Drawn Janet's way its last row stops 4 short of 364, and 24 cells are missing.
  P6 (computed, exact) c(n): the sign alone. Every rule of the drop, and every energy condition, reads the same with
     the charges turned, so what lasts here lasts there. (That it is so in nature is measured to 2 parts in 10^12.)
  P7 (computed, exact) d(n): half of G is a bulk with l twice ours. G = G5/l (656). With the bulk's own gravity the
     same, 1/l halves. That is k_R = k_L/2, the ratio that row B6 has carried for position 2 since item 200.
  P8 (computed, exact) And the small hole does not notice. Its size and its energy go by the bulk's gravity alone, so
     for one README they are the same on both sides. A large hole is smaller by the root of 2 and costs the root of 2
     more.
  P8b (computed, 660's program) If it were the other leak that is halved, the separate field's, 2.58 to 1.29, the dark
     energy would turn round and be some 2000 times as large. Such a universe falls back in on itself in under a
     billion years. So d(n) is G's.
  P9 (computed, tools/cypher.py) The eight as an index of (first, last, neutrons, electrons, gravity), first and last
     in steps of 120 along the line of elements, so that c(n) is the stretch below nought. The stretches alone are
     closed. With the other three it is open, and what it asks for is the same changes made together.
  P10 (computed, exact) By the Method's measure: what each can share with ours for an atom of a body, on average.
  P11 (computed) Which of our own 120 last: with our light, up to 90. All 120 need it at 0.65. So a(n), c(n) and d(n),
     as x(n), are whole tables only with weaker light.

  P12 (computed) e(n): one amount, light at 0.31, holds elements 1 to 240 together. It is y(n)'s own amount, and
     nothing that keeps y(n) lets go of 1 to 120. So by 687 y(n) and e(n) are one cell: e(n) is the larger index, and
     x(n)'s names and y(n)'s are its two halves. Atoms there are 3.2 times our size and bound a tenth as firmly.

WHAT THIS IS NOT. The drop has no shells. P2 is for slow electrons and still nuclei. That a half-charged electron is
allowed by a consistent theory is READ (hep-ph/9209259), and it strains against what neutrinos do (2504.20044).

python3 eight_positions.py [--selftest | --mutants]
"""
import importlib.util
import json
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import bits_shared as bs  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_si as es  # noqa: E402
import janet_120 as ja  # noqa: E402
import ell_ourplane as op  # noqa: E402
import measure  # noqa: E402
import three_tables as tt  # noqa: E402

MUT = {}
WORDS = ("elements 1-120 where every atom contains twice as many electrons", "elements 241-360", "elements -120 - -1",
         "elements 1-120 where the primordial gravity field value is half of what ours is")
EIGHT = {"x": (0, 1, 0, 0, 0), "y": (1, 2, 0, 0, 0), "z": (0, 1, 1, 0, 0), "a": (0, 1, 0, 1, 0), "b": (2, 3, 0, 0, 0),
         "c": (-1, 0, 0, 0, 0), "d": (0, 1, 0, 0, -1), "e": (0, 2, 0, 0, 0)}


def scaled(z, w, charge=Fr(1, 2)):
    """P2: the strengths in a pair of atoms of nuclear charge z and w with electrons of -charge: pull on an
    electron, push
    between electrons, push between nuclei; and the same for ordinary elements 2z, 2w at light charge^2 as strong"""
    if MUT.get("whole"):
        charge = Fr(1)
    here = (z * charge, charge ** 2, Fr(z * w))
    k = charge ** 2
    there = (2 * z * k, k, 2 * z * 2 * w * k)
    return here, there


def lasting(d, zs, q):
    return [z for z in zs if d.lasts(z, q)]


def whole_from(d, zs, lo=0.1, hi=1.0):
    """the strongest light, in steps of 0.005, at which every one of zs lasts"""
    q = hi
    while q > lo and not all(d.lasts(z, q) for z in zs):
        q -= 0.005
    return round(q, 3)


def corridor(n=es.N_EX, ell=8.24e-6):
    """P7, P8: l and G on the other side; the small hole there and here; the large hole's size and energy ratios"""
    g = Fr(1, 2)                                                   # G there over G here
    bulk = Fr(1, 2) if MUT.get("weak bulk") else Fr(1)             # the bulk's own gravity there over here
    far = bulk / g                                                 # l there over l here, from G = G5/l
    here = es.small(ell, n)
    size = float(g * far) ** (1 / 3)                               # r_h goes as l5, and l5^3 as G l
    return {"l": far, "bend": 1 / far, "rh": (here["rh"], here["rh"] * size),
            "E": (here["E"], here["E"] * size ** 2 / float(g * far)), "large": (math.sqrt(g), 1 / math.sqrt(g))}


def index():
    """P9: E of the eight, by R and as a sublattice; of their stretches alone; and what the program asks for"""
    spec = importlib.util.spec_from_file_location("cypher_ep", os.path.join(ROOT, "tools", "cypher.py"))
    c = importlib.util.module_from_spec(spec)
    sys.modules["cypher_ep"] = c
    spec.loader.exec_module(c)

    def ask(cells, names):
        ix = c.Index("positions", names, sorted(cells))
        lat = {tuple(ix.decode[i][v] for i, v in enumerate(t)) for t in c.op_algebra(ix, {})[0]}
        return len(c.op_order(ix, {})[0]) - len(cells), sorted(lat - set(cells))
    names = ["first", "last", "neutrons", "electrons", "gravity"]
    return ask(set(EIGHT.values()), names), ask({v[:2] for v in EIGHT.values()}, names[:2])


def share():
    """P10: bits an average atom of a body can share, by log2 d(x, y), with each position"""
    counts, _ = measure.atom_counts()
    _, iso = tt.table()
    tot = sum(counts.values())
    known = [(v / tot, bs.SYM[e]) for e, v in counts.items() if e in bs.SYM]
    lg = math.log2
    odd = sum(v for v, z in known if z % 2)
    return {"y": lg(121), "b": lg(241), "z": sum(v * lg(max(iso[z])[1] - z + 1) for v, z in known),
            "a": sum(v * lg(z + 1) for v, z in known), "c": sum(v * lg(2 * z + 1) for v, z in known), "d": 0.0}, odd


def compute():
    ex, iso = tt.table()
    d = tt.Drop(ex)
    o = {"words": all(w in " ".join(el._item(691).split()) for w in WORDS)
         and "elements 1-240 in one universe" in " ".join(el._item(692).split())}
    o["ions"] = [z for z in range(1, 121) if z == 1 or 2 * z < 1.22 * z + 3 * z ** (1 / 3)]
    o["lieb"] = all(2 * z < 2 * z + 1 for z in range(1, 121))
    o["scaled"] = all(scaled(z, w)[0] == scaled(z, w)[1] for z in range(1, 121) for w in range(1, 121))
    o["b"] = whole_from(d, range(241, 361)), len(lasting(d, range(3, 241), 0.2))
    o["own"] = whole_from(d, range(3, 121)), max(z for z in range(3, 121) if d.lasts(z, lead=False))
    o["e"] = whole_from(d, range(121, 241)), len(lasting(d, range(3, 241), 0.31))
    with open(os.path.join(HERE, "data", "positions_691.json"), encoding="utf-8") as f:
        o["walk"] = [e for z, e in json.load(f)["b at 0.2"] if 241 <= z <= 360]
    order = ja.filling(14)
    o["rule"] = ["%d%s" % (n, "spdfghi"[l]) for _, l, n in order][240:360]
    o["new"] = [z for z, (_, l, n) in enumerate(order, 1) if n == l + 1 and "spdfghi"[l] not in
                {"spdfghi"[m] for _, m, _ in order[:z - 1]}]
    o["E b"] = ja.defect(ja.drawn(360, order)[240:])
    o["sign"] = max(abs((-z) * (-w) - z * w) for z in range(1, 121) for w in range(1, 121))
    o["corridor"], o["index"] = corridor(), index()
    dark = op.energy()
    o["leak"] = [float(dark(b, -2.7333944, 32.0)) for b in (2.5827, 2.5827 / 2)]        # 32: ln of l over the plane's t
    o["share"], o["odd"] = share()
    return o


def checks(o):
    r = [("P0", "read", "M's words 691 and 692", o["words"])]
    r.append(("P1", "read; computed", "elements that 2Z electrons are not forbidden to by Nam's bound: %s; by Lieb's: "
              "all 120, %s" % (o["ions"], o["lieb"]), o["ions"] == list(range(1, 8)) and o["lieb"]))
    r.append(("P2", "computed, exact", "with an electron of half the charge element n is element 2n at a quarter of our "
              "light, in all three terms and all 14400 pairs: %s" % o["scaled"], o["scaled"]))
    r.append(("P3", "computed", "a body's atoms with an odd number: %.0f in 100"
              % (100 * o["odd"]), 0.6 < o["odd"] < 0.67))
    r.append(("P4", "computed", "b(n) lasts, all 120, from light %.3f down; at 0.2, %d of elements 3 to 240 last"
              % o["b"],
              0.19 < o["b"][0] < 0.22 and o["b"][1] == 238))
    w, first = o["walk"], []
    for e in w:
        if e not in first:
            first.append(e)
    off = sum(a != b for a, b in zip(w, o["rule"]))
    r.append(("P5", "computed", "b(n)'s shells begin in the order %s; %d of 120 places differ from the plain rule; new "
              "kinds of orbit begin at %s; missing cells drawn Janet's way: %d"
              % (" ".join(first), off, o["new"], o["E b"]),
              len(w) == 120 and off <= 12 and not [z for z in o["new"] if 241 <= z <= 360] and o["E b"] == 24))
    r.append(("P6", "computed, exact", "with both charges turned the push between two nuclei changes by %g" % o["sign"],
              o["sign"] == 0))
    c = o["corridor"]
    r.append(("P7", "computed, exact", "half of G: l is %s times ours, 1/l is %s of ours" % (c["l"], c["bend"]),
              (c["l"], c["bend"]) == (2, Fr(1, 2))))
    r.append(("P8", "computed, exact", "the small hole at the example README: %.3g m and %.3g J here, %.3g m and %.3g J "
              "there; a large one %.3f times the size and %.3f times the energy" % (
                  c["rh"][0], c["E"][0], c["rh"][1], c["E"][1], *c["large"]),
              abs(c["rh"][1] / c["rh"][0] - 1) < 1e-12 and abs(c["E"][1] / c["E"][0] - 1) < 1e-12))
    r.append(("P8b", "computed", "the separate field's leak halved: dark energy from %.3f to %.1f hbar c/16 pi^2 l^4"
              % tuple(
        o["leak"]), 0 < o["leak"][0] < 0.05 and o["leak"][1] < -10))
    (er, more), (es_, few) = o["index"]
    r.append(("P9", "computed", "the eight: E = %d by R, %d as a sublattice; their stretches alone: %d and "
              "%d; asked for "
              "first: %s" % (er, len(more), es_, len(few), more[:3]), len(more) > 0 and not few))
    s = o["share"]
    r.append(("P10", "computed, exact", "bits for a body's average atom: %s" % ", ".join("%s %.2f"
              % v for v in s.items()),
              s["d"] == 0 < s["z"] < s["a"] < s["c"] < s["y"] < s["b"]))
    r.append(("P11", "computed", "all of our own 120 last from light %.3f down; at our light the last is %d" % o["own"],
              0.6 < o["own"][0] < 0.7 and o["own"][1] == 90))
    r.append(("P12", "computed", "121 to 240 last from light %.3f down; at 0.31, %d of the 238 elements from "
              "3 to 240 do; "
              "atoms %.1f times our size, bound %.3f as firmly" % (*o["e"][:2], 1 / 0.31, 0.31 ** 2),
              0.3 < o["e"][0] < 0.33 and o["e"][1] == 238))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """whole: a(n)'s electron given our own charge.  weak bulk: d(n)'s gravity halved in the bulk and not by its bend"""
    caught = 0
    for name, tag in (("whole", "P2"), ("weak bulk", "P7")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
