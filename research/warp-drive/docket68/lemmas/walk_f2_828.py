#!/usr/bin/env python3
"""WALK-F2-828 (item 828): the register's 99 rows in the order they rest on one another, set beside the tube round
the hole.

Reads the record's register (warptheorem.py, imported and never run) and the map's stations; holds
WALK-F2-828.tsv against itself; checks the numbers at the joints.  Writes nothing in the repository.
computed: R1 to R4 (counts over the register), J1 to J7 (one-line sums on figures READ from the record)
READ:     lines 1.4e9; 5.4e7 a plane at b = 1 and r_h wide (LACK-769, 2), times 1.14 (OPEN-HOLDER-784, 2); waists 1.53,
          1.60, 1.72 at b 1.4, 1.25, 1.25 (check_turn_823); plane 3e-23 to 1e-19 and 4e-21 to 1e-19 m thick (MEET-742);
          a body's hole lasts 4.5 min; 3 h on our plane (map, 735), 0.7 in 100 of its glow being the bulk's (E1us);
          shortest writes 1e-6; 6e-4 s (FACE-793); pressed spot 0.7 of the width (OPEN-HOLDER-784, 1)
judged:   the verdicts in walk_rows_828.py, one reader's; another may move a few
Run: --selftest, --mutants, or no argument to compare the table and print the counts.  Under 1 s.
"""
import json
import math
import os
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(1, REC)
import walk_rows_828                                                    # noqa: E402
import warptheorem as w                                           # noqa: E402

C, G = 299792458.0, 6.6743e-11
ELL = (0.667e-9, 10.607e-6)
N_EX, N_BODY = 2742570311524972, 2.5e28
R_EX = (4.06417e-22, 1.02198e-20)
NAMES = {0: "Definitions", 1: "Demand", 2: "Supply", 3: "Source", 4: "Formation", 5: "Address", 6: "Holding",
         7: "Crossing", 8: "Information route", 9: "Arrival"}
REG = {n.split()[0]: (c, n, s) for c, n, s, _ in w.LEMMAS_NOW}
RESTS = {k: v.split() for k, v in w.RESTS_ON_NOW.items()}
ROWS = walk_rows_828.rows()
ST = {r["key"]: int(r["st"][0]) for r in ROWS}


def level(k):
    return 1 + max(level(x) for x in RESTS[k]) if RESTS.get(k) else 0


def r_h(N):
    return [r * (N / N_EX) ** (1 / 3) for r in R_EX]


def energy(N):
    return [3 * math.pi * C**4 * r * r / (8 * G * l) for r, l in zip(r_h(N), ELL)]


def lines(N, waist, b):
    return [n1 * 1.14 * b * waist**2 * (N / N_BODY) ** (2 / 3) for n1 in (1.4e9, 5.4e7)]


def sums(m=None):
    d = {}
    d["J1 lines, body, wide collar"] = [lines(N_BODY, *x) for x in ((1.531, 1.4), (1.6, 1.25), (1.72, 1.25))]
    d["J1 lines, body, tube at r_h"] = [lines(N_BODY, 1, b) for b in (1.0, 1.4)]
    d["J2 lines, example README, at r_h; collar"] = [lines(N_EX, 1, 1.25), lines(N_EX, 1.6, 1.25)]
    d["J3 plane's thickness over the example's r_h"] = [[t / r for t in ts] for ts, r in
                                                        zip(((3e-23, 1e-19), (4e-21, 1e-19)), R_EX)]
    d["J3 r_h at the statement's least N, m"] = r_h(7.12e9)
    d["J4 pressed spot over the hole's radius"] = [(0.7 if m != "J4" else 0.5) * x for x in (1.531, 1.72)]
    d["J4 hole over the waist"] = [1 / 1.72, 1 / 1.531]
    E = energy(N_BODY)
    d["J5 E, J; twice"] = [E, [2 * e for e in E]]
    d["J5 ring a plane, kg"] = [[f * E[0] / C**2 for f in (5e-5, 9e-5)], [1e-7 * E[1] / C**2]]
    d["J6 the hole off the planes lasts, h"] = [t / (0.007 if m != "J6" else 0.7) / 3600 for t in (270.0, 10800.0)]
    clock = [r / C for r in r_h(N_BODY)]
    d["J7 shortest writes in clocks"] = [t / c for t, c in zip((1e-6, 6e-4), clock)]
    d["J7 the rows' shortest write, 10 min and 26 s, in clocks"] = [t / c for t, c in zip((600.0, 26.0), clock)]
    return d


def graph():
    e = [(k, x) for k, v in RESTS.items() for x in v]
    used = {x for _, x in e}
    alone = [k for k in REG if k not in used and k not in RESTS]
    return e, alone, Counter((ST[a], ST[b]) for a, b in e)


def table():
    head = ("order station row_or_step end register_says rests_on speaks_of what_comes_in what_goes_out law_or_basis "
            "how_sure page on_the_tube_round_the_hole why what_it_would_need question").split()
    out, n = ["\t".join(head)], 0
    nr = walk_rows_828.norow()
    for s in range(10):
        for r in sorted((r for r in ROWS if int(r["st"][0]) == s), key=lambda r: ("L" in r["st"], level(r["key"]))):
            n += 1
            c, name, stat = REG[r["key"]]
            basis = re.sub(r"\s+", " ", str(w.CURRENT_BASIS[r["key"]]))
            basis = basis if len(basis) < 230 else basis[:227] + "..."
            page = "WARPTHEOREM.md, row %s" % r["key"]
            out.append("\t".join([str(n), "%d %s" % (s, NAMES[s]), name if len(name) < 260 else name[:257] + "...",
                                  "large" if "L" in r["st"] else "small or both", stat, " ".join(RESTS.get(r["key"], []))
                                  or "-", r["speaks"], r["inn"], r["out"], basis, stat, page, r["verdict"], r["why"],
                                  r["needs"], r["q"]]))
        for r in (r for r in nr if int(r["st"]) == s):
            n += 1
            out.append("\t".join([str(n), "%d %s" % (s, NAMES[s]), "NO ROW: " + r["step"], "small", "no row", "-",
                                  "the tube round the hole", r["inn"], r["out"], r["law"], r["sure"], r["page"],
                                  "NO ROW",
                                  "no row in the register says it", "a row", r["q"]]))
    return out


def checks(m=None):
    d, (e, alone, by) = sums(m), graph()
    v = Counter(r["verdict"] for r in ROWS)
    page = os.path.join(REC, "WALK-F2-828.md")
    text = open(page, encoding="utf-8").read() if os.path.exists(page) else ""
    st = json.load(open(os.path.join(HERE, "walk_stations_828.json")))
    onmap = {k: [int(n) for n, (_, rr) in st.items() if k in rr] for k in REG}
    near = lambda a, b, t=0.06: abs(a - b) <= t * abs(b)
    lap = 99 if m != "R1" else 98
    yield "R1 every row once, none left out", len(ROWS) == lap and {r["key"] for r in ROWS} == set(REG)
    yield "R2 each row at a station the map gives it, or among the six definitions", all(
        ST[k] in onmap[k] or (ST[k] == 0 and REG[k][2] == "DEFINITION") for k in REG) and sum(
        ST[k] == 0 for k in REG) == (6 if m != "R2" else 5)
    yield "R3 126 rests; none into or out of Source; 35 rows stand alone", (len(e), len(alone)) == (
        126, 35 if m != "R3" else 30) and not any(3 in p for p in by)
    yield "R4 Arrival rests on Crossing alone; nothing rests on Arrival or Route", {b for a, b in by if a == 9} == {7} \
        and not any(b in (8, 9) for _, b in by) and m != "R4"
    j1 = d["J1 lines, body, wide collar"]
    yield "J1 5.1 to 5.9e9, or 2.0 to 2.3e8 lines for the wide collar", near(min(x[0] for x in j1), 5.1e9, .02) and near(
        max(x[0] for x in j1), 5.9e9, .02) and near(min(x[1] for x in j1), 2.0e8 if m != "J1" else 7e7) and near(
        max(x[1] for x in j1), 2.3e8)
    j2 = d["J2 lines, example README, at r_h; collar"]
    yield "J2 the example README: 4 or 5 lines, or a sixth of one; collar 12, or half a line", near(
        j2[0][0], 4.6) and near(j2[0][1], .18 if m != "J2" else 1) and near(j2[1][0], 11.7) and near(j2[1][1], .45)
    j3 = d["J3 plane's thickness over the example's r_h"]
    yield "J3 our plane is 0.07 to 250, or 0.4 to 10 times as thick as that hole", near(j3[0][0], .074) and near(
        j3[0][1], 246) and near(j3[1][0], .39) and near(j3[1][1], 9.8 if m != "J3" else 1)
    j4 = d["J4 pressed spot over the hole's radius"]
    yield "J4 the pressed spot is 1.07 to 1.20 of the hole's radius, the hole in the way", near(j4[0], 1.07, .01) and \
        near(j4[1], 1.20, .01)
    e5 = d["J5 E, J; twice"]
    yield "J5 E 1.5e19 or 6.1e17 J, ring 9 to 15 g or 0.7 mg", near(e5[0][0], 1.54e19) and near(e5[0][1], 6.1e17) and \
        near(d["J5 ring a plane, kg"][0][0], 8.6e-3) and near(d["J5 ring a plane, kg"][0][1], 15.4e-3) and \
        near(d["J5 ring a plane, kg"][1][0], 6.8e-7 if m != "J5" else 1e-3)
    yield "J6 off the planes a hole of E lasts 11 h; 18 days", near(d["J6 the hole off the planes lasts, h"][0], 10.7) \
        and near(d["J6 the hole off the planes lasts, h"][1] / 24, 17.9)
    a, b = d["J7 shortest writes in clocks"], d["J7 the rows' shortest write, 10 min and 26 s, in clocks"]
    yield "J7 shortest writes: tube 4e19; 9e20 clocks, rows 2e28; 4e25", near(a[0], 3.5e19) and near(a[1], 8.4e20) and \
        near(b[0], 2.1e28) and near(b[1], 3.7e25 if m != "J7" else 1e20)
    said = re.search(r"TRUE (\d+), WORD (\d+), HOLE (\d+), SILENT (\d+), ANEW (\d+)", text)
    yield "P1 the page's five counts are the table's", bool(said) and [int(x) for x in said.groups()] == [
        v[k] + (m == "P1") for k in ("TRUE", "WORD", "HOLE", "SILENT", "ANEW")]
    L = text.split("\n")
    yield "P2 the page: 130 lines of 121 at most", 0 < len(L) - 1 <= 130 and max(map(len, L)) <= (121 if m != "P2"
                                                                                                    else 60)


def main():
    if "--selftest" in sys.argv:
        r = list(checks())
        for n, ok in r:
            print("[%s] %s" % ("ok" if ok else "FAIL", n))
        sys.exit(not all(ok for _, ok in r))
    if "--mutants" in sys.argv:
        names = [n.split()[0] for n, _ in checks()]
        got = {k: not dict((n.split()[0], ok) for n, ok in checks(k))[k] for k in names}
        print("%d of %d wrong versions caught" % (sum(got.values()), len(got)), [k for k in got if not got[k]])
        sys.exit(not all(got.values()))
    t = table()
    assert open(os.path.join(REC, "WALK-F2-828.tsv"), encoding="utf-8").read() == "\n".join(t) + "\n"
    print(len(t) - 1, "lines in WALK-F2-828.tsv")
    order = ("TRUE", "WORD", "HOLE", "SILENT", "ANEW")
    print("all", [Counter(r["verdict"] for r in ROWS)[k] for k in order])
    for tag, f in (("small or both", lambda r: "L" not in r["st"]), ("large", lambda r: "L" in r["st"])):
        c = Counter(r["verdict"] for r in ROWS if f(r))
        print(tag, sum(c.values()), [c[k] for k in order])
    for s in range(10):
        c = Counter(r["verdict"] for r in ROWS if int(r["st"][0]) == s)
        print(s, NAMES[s], [c[k] for k in order], "no row:", sum(int(r["st"]) == s for r in walk_rows_828.norow()))
    print("questions", sorted(Counter(r["q"] for r in ROWS).items()))
    e, alone, by = graph()
    print("rests", len(e), "alone", len(alone), "by station", sorted(by.items()))
    for k, x in sums().items():
        print(k, x)


if __name__ == "__main__":
    main()
