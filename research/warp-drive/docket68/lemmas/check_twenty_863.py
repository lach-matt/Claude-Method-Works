#!/usr/bin/env python3
"""check_twenty_863.py -- second reader of TWENTY-863.md: own code, nothing taken from twenty_863.py.

M, 863: "Twenty of its 36 gaps sit exactly where the kind of orbit changes. - do any of these correlate to the periodic
tables we built for the different positions of potential position n(s)"

An element's shell comes from sorting (n + l, n); its row is found by walking along the table and starting a new row at
every s but helium's, its column from the seat. Two measures: a GAP lies between two filled cells of a row; MISSING is
the Method's E (every pair of cells brings its lower and its upper corner; tools/cypher.py's R beside it).

 c1 gaps, at a step: x z d e c 36, 20; a 74, 34; y b 0, 0; and c by the other hand is the same twenty turned half round
 c2 a drawn in its own nine columns: 10 gaps, all at a step; it has none of row 1's sixteen (it has no element 1)
 c3 all 36 there <=> it holds 1, 2, 4, 5, 12, 13: x z d e c; that is 691's list of who can take a person, with none over
 c4 missing: ours 36 to 118 but 52 to 120; the 16 more are y's 153 to 168; y misses 18 = 119, 120 and b's 275 to 290;
    b misses 4 = 219, 220 and 361, 362; a 26, in rows 1 to 3 half of ours: 18 for 36
 c5 the same with the computed orders (0.3, 0.2 of our light) in place of the plain rule: c1 stands; y misses 19
 c6 the same with our measured gains (the walk table's column): elements 1 to 20 as the plain rule
 c7 does light's strength turn the order? ours, our light against light endlessly fast: rows 1 to 3 no, further down yes
 c8 pull over push is the number of electrons (exact), a(n) both ways it is mended (half charge; proton of two steps)
 c9 how fast the inmost electron is: Z times light: y, e 240, b 360, a's 120 are as our 73, 71, 60; ours goes to 120
 c10 19 electrons (measured defects held here): K I and Ca II take 4s, Sc III and Ti IV take 3d
 c11 so filled by shells alone (atoms short of two electrons or more, up to 28) row 3 has no gap; 26 are left of 36
 c12 4s under 3d in every element 11 to 18 (index); in boron 3d lies under 4s; sodium's 3d is seen, 818 to 819 nm
 c13 4 (l - 1)(2 l + 1); ours, y, b in line: 18-wide blank in rows 2 to 7; y 22; b none of h, but 26 of the next (row 11)
 c14 g's columns: after y's 36 b fills them too (243 to 260, 315 to 332); jumps 1 2 3 4 5 at 4, 20, 56, 120, 220
 c15 in the computed order y's in-line chart has 43 blanks and not 22 (its last row is mixed)
 c16 a pull with a flat floor and a steep wall (a box) puts the first d under the second s: 5.763 against 6.283 (exact)
python3 check_twenty_863.py [--selftest | --mutants]
"""
import csv
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("REPO863") or os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
LEM = os.path.join(ROOT, "research", "warp-drive", "docket68", "lemmas", "data")
MUT = {}
K = "spdfghi"


def plain(last):
    shells = sorted(((n, l) for n in range(1, 15) for l in range(min(n, 7))), key=lambda s: (s[0] + s[1], s[0]))
    if MUT.get("n first"):
        shells = sorted(shells)
    out = [s for s in shells for _ in range(4 * s[1] + 2)]
    return out[:last]


def read_order(name, key, first):
    with open(os.path.join(LEM, name), encoding="utf-8") as f:
        w = {z: (int(e[:-1]), K.index(e[-1])) for z, e in json.load(f)[key]}
    o = plain(first - 1)
    return o + [w[z] for z in range(first, max(w) + 1)]


def draw(order, want, kinds="spd", step=1):
    """{(row, column): (element, kind)}; a shell's row is that of the s before it: d a row late, f two, and so on"""
    left, at = {}, 0
    for k in "s" + "".join(sorted((c for c in kinds if c != "s"), key="hgfdpi".index if "i" not in kinds else
                                  "ihgfdp".index)):
        left[K.index(k)], at = at, at + 4 * K.index(k) + 2
    seen, out = {}, {}
    for z, (n, l) in enumerate(order, 1):
        seat = seen[n, l] = seen.get((n, l), 0) + 1
        if l not in left or z not in want:
            continue
        row = n + (l - 1 if l > 1 else 0)
        col = at if z == 2 and not MUT.get("helium by lithium's side") else left[l] + seat
        out[row, col] = (z, l)
    if step > 1:
        cols = {c: i for i, c in enumerate(range(step, at + 1, step), 1)}
        out = {(r, cols[c]): v for (r, c), v in out.items()}
    return out


def holes(t):
    out = {}
    for r in {r for r, _ in t}:
        cs = sorted(c for q, c in t if q == r)
        for c in range(cs[0], cs[-1]):
            if (r, c) not in t:
                a, b = max(x for x in cs if x < c), min(x for x in cs if x > c)
                out[r, c] = t[r, a][1] != t[r, b][1]
    return out


def missing(t):
    s = set(t)
    while True:
        rows = {}
        for r, c in s:
            rows.setdefault(r, set()).add(c)
        new = set()
        for r, a in rows.items():
            for q, b in rows.items():
                if q > r:
                    new |= {(r, c) for c in b if c < max(a)} | {(q, c) for c in a if c > min(b)}
        if new <= s:
            return s - set(t)
        s |= new


def cypher_r(t):
    spec = importlib.util.spec_from_file_location("cy863", os.path.join(ROOT, "tools", "cypher.py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules["cy863"] = m
    spec.loader.exec_module(m)
    return len(m.op_order(m.Index("t", ["row", "column"], sorted(t)), {})[0]) - len(t)


def two(t):
    h = holes(t)
    return len(h), sum(h.values())


SPAN = {"x": (1, 120, 1), "z": (1, 120, 1), "d": (1, 120, 1), "e": (1, 240, 1), "a": (2, 240, 2), "y": (121, 240, 1),
        "b": (241, 360, 1)}
RECEIVE = {"x", "z", "d", "e", "c"}  # 691, 7: our README makes a body there (c: every number turned)


def index_rows():
    with open(os.path.join(ROOT, "drive", "The Method Materials", "COORDINATES-2_13.csv"), encoding="utf-8") as f:
        return {(int(r["Z"]), int(r["charge"]), int(r["l"]), int(r["mult"])): (float(r["delta"]), r["grade"])
                for r in csv.DictReader(f) if int(r["Z"]) <= 22 and int(r["l"]) in (0, 2)}


def depth(ix, z, q, l, mult):
    d, how = ix[z, q, l, mult]
    if MUT.get("no defect") and l == 0:
        d = 0.0
    return q * q / ((4 if l == 0 else 3) - d) ** 2, how


def nist(name):
    out = {}
    with open(os.path.join(ROOT, "tables", "nist-levels", name), encoding="utf-8") as f:
        for r in csv.reader(f):
            if len(r) > 4 and r[4].replace(".", "").isdigit():
                out.setdefault(r[0].split(".")[-1], float(r[4]))
    return out


def compute():
    o, rule = {}, plain(370)
    span = dict(SPAN, y=(MUT.get("y from", 121), 240, 1))
    tab = {p: draw(rule, set(range(a, b + 1, s))) for p, (a, b, s) in span.items()}
    turn = {(9 - r if not MUT.get("mirror only") else r, 19 - c): (-z, l) for (r, c), (z, l) in tab["x"].items()}
    tab["c"] = turn
    o["two"] = {p: two(t) for p, t in tab.items()}
    st = {p: {k for k, v in holes(t).items() if v} for p, t in tab.items()}
    o["same"] = all(st[p] == st["x"] for p in "zde") and st["x"] <= st["a"] and not (st["y"] | st["b"])
    o["turned"] = st["c"] == {(9 - r, 19 - c) for r, c in st["x"]}
    a9 = draw(rule, set(range(2, 241, 2)), step=2)
    o["a9"], o["a row 1"] = two(a9), sum(r == 1 for r, _ in holes(tab["a"]))
    all36 = holes(tab["x"])
    back = {p: holes(t) for p, t in tab.items()}
    back["c"] = {(9 - r, 19 - c): v for (r, c), v in back["c"].items()}
    o["all 36"] = {p for p, h in back.items() if set(all36) <= set(h)}
    o["twenty"] = {p for p, h in back.items() if st["x"] <= set(h)}
    full = {k: z for k, (z, _) in draw(rule, set(range(1, 371))).items()}
    o["never"] = not set(all36) & set(full)
    x118 = draw(rule, set(range(1, 119)))
    o["miss"] = {p: len(missing(t)) for p, t in tab.items()}, len(missing(x118)), len(missing(a9))
    o["R"] = {p: cypher_r(tab[p]) for p in "xeybc"}, cypher_r(x118), cypher_r(a9)
    o["rows 1-3"] = sum(r < 4 for r, _ in missing(a9)), sum(r < 4 for r, _ in missing(tab["x"]))
    o["whose"] = {p: sorted(full[c] for c in missing(tab[p]) if c in full) for p in "xyb"}
    yo, bo = read_order("tables_689.json", "y at 0.3", 121), read_order("positions_691.json", "b at 0.2", 221)
    o["off"] = (sum(a != b for a, b in zip(yo, rule)), sum(a != b for a, b in zip(bo[240:], rule[240:])))
    ty, tb = draw(yo, set(range(121, 241))), draw(bo, set(range(241, 361)))
    o["computed"] = two(ty), two(tb), two(draw(yo, set(range(1, 241)))), len(missing(ty)), len(missing(tb))
    with open(os.path.join(ROOT, "LOWDIN-WALK.tsv"), encoding="utf-8") as f:
        w = list(csv.DictReader(f, delimiter="\t"))
    gain = {int(r["Z"]): r["observed_gain"] for r in w}
    o["measured"] = [z for z in range(2, 21) if gain[z] != "%d%s" % (rule[z - 1][0], K[rule[z - 1][1]])]
    ent = {(r["field"], r["c"] == "inf", int(r["Z"])): r["entrant"] for r in w}
    o["light"] = {f: [z for z in range(2, 121) if ent.get((f, True, z)) != ent.get((f, False, z))] for f in ("lx", "hf")}
    # pull over push for (protons' charge, electron's charge, light): number of electrons N = Z p / e
    o["ratio"] = all((z * p * e * g) / (e * e * g) == z * p / e for z in range(1, 121)
                     for p, e, g in ((1, 1, 1), (2, 1, 0.25), (1, 0.5, 1)))
    o["speed"] = [round(v) for v in (240 * 0.305, 360 * 0.1965, 240 * 0.25)]
    ix = index_rows()
    ion = {}
    for z, q in ((19, 1), (20, 2), (21, 3), (22, 4)):
        (s, a), (d, b) = depth(ix, z, q, 0, 2), depth(ix, z, q, 2, 2)
        ion[z] = "4s" if s > d else "3d", a == b == "measured", round(100 * (d / s - 1), 1)
    o["ion"] = ion
    shells = [(n, l) for n in range(1, 5) for l in range(n) for _ in range(4 * l + 2)][:28]
    t = {}
    for z, (n, l) in enumerate(shells, 1):
        seat = shells[:z].count((n, l))
        t[n, 18 if z == 2 else {0: 0, 2: 2, 1: 12}[l] + seat] = (z, l)
    h = holes(t)
    o["shells"] = [sum(v for (r, _), v in h.items() if r == k) for k in (1, 2, 3)] + [len(h)]
    low = [(z, depth(ix, z, 1, 0, m)[0] > depth(ix, z, 1, 2, m)[0]) for (z, q, l, m) in ix
           if q == 1 and l == 0 and 11 <= z <= 18]
    o["row 3"] = {z for z, _ in low} == set(range(11, 19)) and all(v for _, v in low)
    b, na = nist("BI_levels.csv"), nist("NaI_levels.csv")
    o["nist"] = b["3d"] < b["4s"], na["3d"] > na["4s"], round(1e7 / (na["3d"] - na["3p"]) / 1.00028)
    wide = "spdfgh"
    lines = {p: draw(rule, set(range(*(SPAN[p][0], SPAN[p][1] + 1))), wide) for p in "xeyb"}

    def by(t, kinds):
        edge, at, res = [], 0, {}
        for k in "s" + "".join(c for c in "ihgfdp" if c in kinds):
            edge += [k] * (4 * K.index(k) + 2)
        for (r, c), v in holes(t).items():
            if v:
                res.setdefault(edge[c - 1], []).append(r)
        return {k: (len(v), min(v), max(v)) for k, v in res.items()}

    o["wide"] = {p: by(t, wide) for p, t in lines.items()}
    o["b next"] = by(draw(rule, set(range(241, 361)), wide + "i"), wide + "i")
    o["g in b"] = [z for z in range(241, 361) if rule[z - 1][1] == 4]
    jump, seen = [], 0
    for z in range(1, 360):
        j = rule[z][1] - rule[z - 1][1]
        if j > seen:
            jump, seen = jump + [(z, j)], j
    o["jump"] = jump
    o["wide y computed"] = two(draw(yo, set(range(121, 241)), wide)), two(lines["y"])
    f = lambda x: (3 - x * x) * math.sin(x) - 3 * x * math.cos(x)  # nought where the d wave has its first nought
    lo, hi = 5.0, 6.2
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    o["box"] = round(lo, 3), round(2 * math.pi, 3)
    return o


def checks(o):
    m, m118, ma9 = o["miss"]
    r, r118, ra9 = o["R"]
    return [
        ("c1 the page's counts, and the same twenty", o["same"] and o["turned"]
         and o["two"] == {**dict.fromkeys("xzdec", (36, 20)), "a": (74, 34), "y": (0, 0), "b": (0, 0)}),
        ("c2 a in its own nine columns 10, all at a step; none in row 1", o["a9"] == (10, 10) and o["a row 1"] == 0),
        ("c3 all 36 where a person can be built, and nowhere else; the twenty in a as well",
         o["all 36"] == RECEIVE and o["twenty"] == RECEIVE | {"a"}),
        ("c4 missing (E): 36 at 118, 52 at 120, e 52, y 18, b 4; R agrees; no element ever lands in the 36",
         (m["x"], m["e"], m["y"], m["b"], m["c"], m118) == (52, 52, 18, 4, 52, 36) and o["never"]
         and all(r[p] == m[p] for p in r) and r118 == m118 and ra9 == ma9),
        ("c4 whose they are: y's 153 to 168; our 119, 120 and b's 275 to 290; y's 219, 220 and 361, 362",
         o["whose"] == {"x": list(range(153, 169)), "y": [119, 120, *range(275, 291)], "b": [219, 220, 361, 362]}),
        ("c4 a: 26; in rows 1 to 3 half of ours, 18 for 36", ma9 == 26 and o["rows 1-3"] == (18, 36)),
        ("c5 the computed orders (8 and 6 places off) leave 0 and 0, e 36 and 20", o["off"] == (8, 6)
         and o["computed"][:3] == ((0, 0), (0, 0), (36, 20)) and o["computed"][3:] == (19, 4)),
        ("c6 the measured gains to 20 are the plain rule's", o["measured"] == []),
        ("c7 light's strength turns the order in ours, but not to 20",
         all(v and min(v) > 20 for v in o["light"].values())),
        ("c8 pull over push = number of electrons, both ways to mend a(n)", o["ratio"]),
        ("c9 fastest electrons as in our 73, 71, 60", o["speed"] == [73, 71, 60]),
        ("c10 19 electrons, measured: 4s, 4s, 3d, 3d", [v[0] for v in o["ion"].values()] == ["4s", "4s", "3d", "3d"]
         and all(v[1] for v in o["ion"].values())),
        ("c11 filled by shells: at a step row 2 ten, row 3 none; 26 gaps in place of 36", o["shells"] == [0, 10, 0, 26]),
        ("c12 4s under 3d for all of 11 to 18; boron the other way; sodium's 3d shines at 818 nm", o["row 3"]
         and o["nist"] == (True, True, 818)),
        ("c13 in line: ours d 20 f 56 and g in rows 2 to 7; y 22 in row 9; b none, but 26 of the next kind in row 11",
         o["wide"]["x"] == {"d": (20, 2, 3), "f": (56, 2, 5)} | ({"g": (108, 2, 7)} if "g" in o["wide"]["x"] else {})
         | ({"h": o["wide"]["x"]["h"]} if "h" in o["wide"]["x"] else {}) and o["wide"]["y"] == {"h": (22, 9, 9)}
         and o["wide"]["b"] == {} and o["b next"] == {"i": (26, 11, 11)}
         and all(o["wide"]["e"][K[l]][0] == 4 * (l - 1) * (2 * l + 1) for l in (2, 3, 4, 5))),
        ("c14 b fills g's columns too; each new kind jumps one further",
         o["g in b"] == [*range(243, 261), *range(315, 333)]
         and o["jump"] == [(4, 1), (20, 2), (56, 3), (120, 4), (220, 5)]),
        ("c15 in the computed order y's in-line chart isn't 22", o["wide y computed"][1] == (22, 22)
         and o["wide y computed"][0] == (43, 43)),
        ("c16 in a box the first d comes before the second s", o["box"] == (5.763, 6.283)),
    ]


def report():
    o = compute()
    for k, v in o.items():
        print(k, v)
    good = checks(o)
    for name, ok in good:
        print("ok  " if ok else "FAIL", name)
    print("selftest: %d/%d" % (sum(ok for _, ok in good), len(good)))
    return all(ok for _, ok in good)


MUTANTS = [{"n first": 1}, {"helium by lithium's side": 1}, {"y from": 119}, {"mirror only": 1}, {"no defect": 1}]


def mutants():
    g, caught, total = globals(), 0, 0

    def one(name, **swap):
        nonlocal caught, total
        keep = {k: g[k] for k in swap}
        g.update(swap)
        try:
            bad = [n.split()[0] for n, ok in checks(compute()) if not ok]
        except (KeyError, ValueError, IndexError) as e:
            bad = []
            name += " (broke: %r)" % e
        g.update(keep)
        caught, total = caught + bool(bad), total + 1
        print("caught" if bad else "MISSED", name, " ".join(sorted(set(bad))))
    for m in MUTANTS:
        one(str(m), MUT=m)
    one("a can be lived in", RECEIVE=RECEIVE | {"a"})
    one("every gap a step", holes=lambda t, f=holes: {k: True for k in f(t)})
    one("lower corners only", missing=lambda t, f=missing: {c for c in f(t) if c[0] < 8})
    one("a by threes", SPAN={**SPAN, "a": (3, 240, 3)})
    one("b from 277", SPAN={**SPAN, "b": (277, 360, 1)})
    one("the plain rule for the computed one", read_order=lambda *a: plain(360))
    one("two levels swapped", nist=lambda n, f=nist: {**f(n), "3d": 1.0, "4s": 2.0, "3p": 0.0})
    print("%d/%d" % (caught, total))
    return caught == total


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else report()) else 1)
