#!/usr/bin/env python3
"""janet_120.py -- item 688: why Janet's table ends at 120 elements, and what starts at 121.

M, 688: "Incidently, also look at why Janet claimed 120 elements and not more".

Janet's rows are the values of n + l, read left to right from the greatest l to s.

  N1 (computed, exact) The count.  His eight rows hold 2, 2, 8, 8, 18, 18, 32 and 32: 120, four pairs of equal rows.
  N2 (computed, exact) What is special about 120.  A new kind of orbit starts at elements 1 (s), 5 (p), 21 (d), 57 (f)
     and 121 (g), each time the one after a pair of rows is done.  So the ends 4, 20, 56 and 120 are the places where the
     kinds so far are used up in pairs.  They are C(2k + 2, 3), every other one of the numbers of balls in a three-sided
     pyramid.  120 is the last element that four kinds need.  One more needs a fifth, and there was none.
  N3 (computed, exact) The rule itself does not end.  It runs on to 170, 220, 292 and 364.
  N4 (computed, The Method's operator) Closure does not single out 120.  With the place in the row counted from the left,
     E is 2 at 118, 1 at 119, 0 at 120, then 31 at 121 and 30 at 122.  But it is 0 at every finished row, 88 and 170 as
     well; and counted from the right-hand edge it is 0 everywhere.  Drawn his way, the table is done at 120 and opens
     again at 121.
  N5 (computed from the walk table, Hartree-Fock) What a new kind does at its turn.  Before it, its first orbit stands
     outside at hydrogen's own level.  3d is there to 19, and in at 21, its turn.  4f is there to 57, its turn, and in at
     58.  5g is there to 124, three past its turn, when it is started outside (687 has where the inside wins).
  N6 (computed, exact) Why a new kind looks like hydrogen.  Its first orbit has no node and no orbit of its own kind
     beneath it, as 1s has none: n - l - 1 = 0 for 1s, 2p, 3d, 4f and 5g.
  N7 (READ, Janet, November 1928, p. 26; computed, exact) His own reason.  He numbered the turns of his helix, one for
     each n and l.  The first turn of each kind has the number 1, 3, 7 and 13: "prime numbers taken two by two", every
     other prime with 1 counted.  The next kind would open at turn 21, where every other prime would give 19, and 21 is
     not prime.  That is "perhaps one of the reasons" why "our Table" has to stop after turn 20.  The numbers are
     k^2 - k + 1.  They go on 21, 31, 43, and the last two are prime again.  So the rule fails once, at just the turn
     where g begins, and that is a fact about numbers and not about atoms.

So 119 to 122 stand at the seam: two end the fourth pair of rows, and two begin a fifth kind that is due inside and still
stands outside, as hydrogen's.

WHAT THIS IS NOT.  No element past 118 has been made.  N5's rows past 120 are Hartree-Fock with the spin's part averaged
out, and the field is not fully settled.  Janet's own reasons are in JANET-688.md, at their sources.

python3 janet_120.py [--selftest | --mutants]
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
WORDS = ("look at why Janet claimed 120 elements and not more",)
KIND = "spdfghi"


def filling(rows=12):
    """(n + l, l, n) for each element in turn: rows by n + l, and in a row from the greatest l down"""
    out = []
    for t in range(1, rows + 1):
        kinds = range((t - 1) // 2, -1, -1)
        for l in (reversed(kinds) if MUT.get("backwards") else kinds):
            out += [(t, l, t - l)] * (2 * (2 * l + 1))
    return out


def defect(cells):
    """E: what the least table closed under the lesser and the greater of each coordinate adds"""
    full = set(cells)
    while True:
        new = {(min(a[0], b[0]), min(a[1], b[1])) for a in full for b in full}
        new |= {(max(a[0], b[0]), max(a[1], b[1])) for a in full for b in full}
        if new <= full:
            return len(full) - len(set(cells))
        full |= new


def drawn(z, order, right=False):
    """the first z elements at (row, place in the row), counted from the left as filled, or from the right-hand edge"""
    seen, out = {}, []
    for t, l, n in order[:z]:
        seen[t] = seen.get(t, 0) + 1
        out.append((t, 2 * ((t + 1) // 2) ** 2 + 1 - seen[t] if right else seen[t]))
    return out


def turns(kinds=7):
    """N7: the number of the first turn of each kind, one turn for each (n, l) in Janet's order"""
    first, k = {}, 0
    for t in range(1, 2 * kinds + 1):
        for l in range((t - 1) // 2, -1, -1):
            k += 1
            first.setdefault(l, k)
    got = [first[l] for l in range(kinds)]
    return got, [all(v % d for d in range(2, int(v ** 0.5) + 1)) for v in got]


def outside():
    """N5: the first orbit of each kind, element by element: from the walk table, and past 120 from its own field"""
    level = {}
    with open(os.path.join(ROOT, "LOWDIN-WALK.tsv"), encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["field"] == "hf" and row["c"] != "inf":
                for part in row["spectrum"].split(";"):
                    name, e = part.split(":")
                    level.setdefault(name, {})[int(row["Z"])] = float(e)
    with open(os.path.join(HERE, "data", "orbit_hf_687.json"), encoding="utf-8") as f:
        for z, e in json.load(f)["5g"].items():
            level["5g"][int(z)] = e
    out = {}
    for name in ("3d", "4f", "5g"):
        h = -0.5 / int(name[0]) ** 2
        near = [z for z, e in sorted(level[name].items()) if abs(e / h - 1) < 0.08]
        inside = [z for z, e in sorted(level[name].items()) if e / h > 3]
        out[name] = (max(near), min(inside) if inside else None, level[name])
    return out


def compute():
    order = filling()
    rows = [sum(1 for x in order if x[0] == t) for t in range(1, 13)]
    first = {}
    for z, (t, l, n) in enumerate(order, 1):
        first.setdefault(l, (z, n))
    return {"words": all(w in " ".join(el._item(688).split()) for w in WORDS), "rows": rows, "first": first,
            "left": {z: defect(drawn(z, order)) for z in (88, 118, 119, 120, 121, 122, 170)},
            "turns": turns(),
            "right": {z: defect(drawn(z, order, True)) for z in (103, 118, 121, 122)}, "outside": outside()}


def checks(o):
    r = [("N0", "read", "M's words 688", o["words"])]
    rows, first = o["rows"], o["first"]
    r.append(("N1", "computed, exact", "rows %s: %d" % (rows[:8], sum(rows[:8])),
              rows[:8] == [2, 2, 8, 8, 18, 18, 32, 32] and sum(rows[:8]) == 120))
    ends = [first[l][0] - 1 for l in range(1, 5)]
    r.append(("N2", "computed, exact", "new kinds start at %s; the ends before them %s, C(2k + 2, 3) %s" % (
        ", ".join("%d (%s)" % (first[l][0], KIND[l]) for l in range(5)), ends,
        [math.comb(2 * k + 2, 3) for k in range(1, 5)]),
        ends == [4, 20, 56, 120] == [math.comb(2 * k + 2, 3) for k in range(1, 5)]))
    more = [sum(rows[:k]) for k in range(9, 13)]
    r.append(("N3", "computed, exact", "the same rule goes on to %s" % more, more == [170, 220, 292, 364]))
    r.append(("N4", "computed", "E from the left: %s; from the right: %s" % (
        ", ".join("%d at %d" % (e, z) for z, e in o["left"].items()),
        ", ".join("%d at %d" % (e, z) for z, e in o["right"].items())),
        list(o["left"].values()) == [0, 2, 1, 0, 31, 30, 0] and not any(o["right"].values())))
    out = o["outside"]
    turn = {"3d": first[2][0], "4f": first[3][0], "5g": first[4][0]}
    r.append(("N5", "computed", "; ".join("%s: hydrogen's to %d, its turn %d, in at %s" % (
        k, v[0], turn[k], v[1] or "none yet") for k, v in out.items()),
        [v[0] - turn[k] for k, v in out.items()][:2] == [-2, 0] and out["5g"][0] == 124
        and out["3d"][1] == 21 and out["4f"][1] == 58 and (out["5g"][1] is None or out["5g"][1] > 124)))
    r.append(("N6", "computed, exact", "nodes of the first of each kind: %s" % [first[l][1] - l - 1 for l in range(5)],
              all(first[l][1] == l + 1 for l in range(5))))
    got, prime = o["turns"]
    every_other = [1] + [v for v in range(2, 60) if all(v % d for d in range(2, v))]
    r.append(("N7", "READ; computed, exact", "the first turn of each kind: %s; every other prime from 1: %s; prime or "
              "1: %s" % (got, every_other[::2][:5], prime),
              got == [k * k - k + 1 for k in range(1, 8)] and got[:4] == every_other[::2][:4]
              and got[4] != every_other[8] and prime == [True] * 4 + [False, True, True]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """backwards: each row filled from s up, as Janet's is not"""
    MUT["backwards"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] backwards: %s" % ("caught" if "N2" in bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % ("N2" in bad))
    return "N2" in bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
