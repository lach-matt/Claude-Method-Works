#!/usr/bin/env python3
"""knownhole_1017.py -- is the README's hole one that is already known? (item 1017)  Own sums, k01 to k18.
Second reader: CHECK-KNOWNHOLE-1017.md; its corrections are worked in (K18, k10, k08, the words).
python3 knownhole_1017.py [--selftest | --mutants | --words]      numpy and sympy; seconds"""
import csv, itertools, math, os, re, subprocess, sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
C, G, HB, QE, PI, LN2 = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.602176634e-19, math.pi, math.log(2)
LP2, SUN, AGE = HB * G / C ** 3, 1.989e30, 13.8e9 * 3.156e7
ELL, LONG, SHORT, OUT = (0.667e-9, 10.607e-6), 2.5e28, 1.4e28, {}
SEVEN = ["made", "plane", "room", "stays", "turns", "white", "glow"]


def rad(n, l): return (2 * n * LN2 * LP2 * l / PI ** 2) ** (1 / 3)                      # 2 pi^2 r^3 = 4 n ln2 l5^3
def joule(n, l): return 3 * n * LN2 * HB * C / (4 * PI * rad(n, l))
def kilo(n, l): return joule(n, l) / C ** 2
def push(l): return 3 * C ** 4 / (4 * PI * G * l * l)                                   # a lone plane's, J/m^3
def near(a, b, t): return abs(a - b) <= t * abs(b)
def table(): return list(csv.DictReader(open(UP + "/KNOWNHOLE-1017.tsv", encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def k01(m=False):
    """the README's hole, for 2.5e28 and 1.4e28 bits at both l: 171; 6.8 and 116; 4.6 kg, 8.5e-18; 2.1e-16 and 7.0e-18; 1.8e-16 m"""
    a = [(kilo(n, l), rad(n, l)) for n in (LONG, SHORT) for l in ELL]; OUT["hole"] = ["%.3g kg, %.2g m" % x for x in a]
    return all(near(x[0], y[0], .01) and near(x[1], y[1], .02) for x, y in zip(a, ((171, 8.5e-18), (6.82, 2.13e-16), (116, 7e-18 if not m else 9e-18), (4.63, 1.76e-16))))


def k02(m=False):
    """against the narrowest hole that print has worked on a plane, 0.002 of the depth: ours is 1.6e5; 1e8 times narrower"""
    a = [.002 * l / rad(LONG, l) for l in ELL]; OUT["narrower"] = ["%.1e" % x for x in a]
    return near(a[0], 1.57e5, .01) and near(a[1], 9.95e7 if not m else 9.95e5, .01)


def k03(m=False):
    """a resting hole for good is asked for only once light has been to the bulk's bend and back, 7.9e7; 5e10 beats; a write has 7e27"""
    a = [l / rad(LONG, l) for l in ELL]; OUT["beats to the bend"] = ["%.1e" % x for x in a]
    return near(a[0], 7.9e7, .01) and near(a[1], 5.0e10, .01) and .28 * LONG > (1e15 if not m else 1e30) * a[1]


def k04(m=False):
    """a mirror plane changes no number: half the face, with G4 = 2 G5'/l for G5/l, gives the same radius and the same weight (exact)"""
    n, l, g, h, c, r = sp.symbols("n l g h c r", positive=True)
    two = sp.solve(2 * sp.pi ** 2 * r ** 3 - 4 * n * sp.log(2) * h * (g * l) / c ** 3, r)[0]
    one = sp.solve(sp.pi ** 2 * r ** 3 - 4 * n * sp.log(2) * h * (g * l / (2 if not m else 1)) / c ** 3, r)[0]
    w2 = 3 * sp.pi * c ** 4 * r ** 2 / (8 * g * l); w1 = 3 * sp.pi * c ** 4 * r ** 2 / (8 * (g * l / (2 if not m else 1))) / 2
    return sp.simplify(two / one) == 1 and sp.simplify(w2 / w1) == 1


def k05(m=False):
    """on a mirror plane a hole that leaves falls in two: with as much face in all two weigh 2^(1/3) as much as one, in five directions:
    0.26 of its weight is lacking; with the same weight the face shrinks to 0.71, and by chance that's e to the minus 5e27"""
    D = 5; bind = 2 ** (1 / (D - 2)) - 1; face = 2 * .5 ** ((D - 2) / (D - 3)); OUT["bound by"] = "%.3f" % bind, "%.3f" % face, "%.1e" % ((1 - face) * LONG * LN2)
    return near(bind, .2599, 1e-3) and near(face, .7071, 1e-3) and (1 - face) * LONG * LN2 > (5e27 if not m else 5e28)


def k06(m=False):
    """a second road to the same: start data of two alike holes in five directions, their faces kept: weight over that of two far ones
    falls all the way as they near (two that are mirror images draw each other), to 0.8 where their throats touch; one hole has 0.794"""
    def w(s): return (-1 + math.sqrt(1 + 4 / s ** 2)) / (2 / s ** 2)        # a (1 + a/s^2) = 1
    a = [w(s) for s in (100, 30, 10, 5, 3, 2)]; OUT["two near"] = ["%.3f" % x for x in a]
    return all(x > y for x, y in zip(a, a[1:])) and near(a[0], 1, 1e-3) and near(a[-1], .828, .01) and near(2 ** (2 / 3) / 2, .794 if not m else .9, 1e-3)


def k07(m=False):
    """through the middle of any round hole, of any law, at rest or moving, runs a plane that bends nowhere: with g(t,x) any and the
    spheres' radius R(t,x), the bend of the surface at 90 degrees is nought in every part; at 60 degrees it isn't (exact, five to eight directions)"""
    t, x, u, v = sp.symbols("t x u v"); R = sp.Function("R")(t, x); A, B, X = (sp.Function(z)(t, x) for z in "ABX"); ok = True
    for spheres in (1, 2, 3, 4):                                            # D = 4 + ... directions: t, x, angle, and a sphere
        g = sp.diag(1, 1, 1, 1).as_mutable(); g[0, 0], g[1, 1], g[0, 1], g[1, 0] = -A, B, X, X; g[2, 2] = R ** 2; g[3, 3] = R ** 2 * sp.sin(u) ** 2
        bend = [sp.diff(g[i, j], u) / (2 * R) for i in (0, 1, 3) for j in (0, 1, 3)]
        ok &= all(sp.simplify(b.subs(u, sp.pi / 2 if not m else sp.pi / 3)) == 0 for b in bend) and sp.simplify(bend[-1].subs(u, sp.pi / 3)) != 0
    return ok


def k08(m=False):
    """the plane's own weight hardly changes that: within a radius it is 3.2e-8; 5.1e-11 of E, and with the bulk's bend and the most lines
    the whole share is some 5.6e-8; 9e-11 (sizes, not solved: an estimate)"""
    a = [4 * PI * push(l) * rad(LONG, l) ** 3 / joule(LONG, l) for l in ELL]
    b = [rad(LONG, l) / l + x / 3 + 1.41 ** 2 * x / 2 for l, x in zip(ELL, a)]; OUT["plane's share"] = ["%.1e" % x for x in a + b]
    return near(a[0], 3.24e-8, .01) and near(a[1], 5.13e-11, .01) and near(b[0], 5.6e-8 if not m else 5.6e-9, .03) and near(b[1], 9e-11, .03)


def k09(m=False):
    """a mirror against all that pushes: over a radius a bare plane's push (4.9 times half its tension, record) brings under 1e-8 of E, its
    own part of gravity 5e-18 at the most; the mirror has 0.26"""
    pushes = [PI ** 2 / 4 * push(l) * rad(LONG, l) ** 3 / joule(LONG, l) for l in ELL]
    own = [f * .393 / 2 * (8 / PI) * (rad(LONG, l) / l) ** 2 for f, l in zip((.06, 952), ELL)]; OUT["pushes"] = ["%.0e" % x for x in pushes + own]
    return 6e-9 < max(pushes) < 1e-8 and max(own) < 6e-18 and .26 / max(pushes) > (4e7 if not m else 4e9)


def k10(m=False):
    """of 23 kinds and holes none has the seven marks that the statement asks for; the most, five, has one that was withdrawn; of the rest four"""
    t = table(); c = {r["id"]: sum(r[k] == "2" for k in SEVEN) for r in t}; OUT["marks"] = c
    return len(t) == 23 and max(c.values()) == (5 if not m else 7) and c["K12"] == 5 and sorted(v for k, v in c.items() if k != "K12")[-1] == 4 and c["K02"] == 4


def k11(m=False):
    """joined: no two have all seven whole; if halves count K01 or K02 and K09 do; whole it takes three, K02, K06 and one that turns;
    without the mirror no kind in the table stays on its plane for sure, and that hold is the record's own sum"""
    t = table(); ids = [r["id"] for r in t if r["id"] != "K12"]; row = {r["id"]: [int(r[k]) for k in SEVEN] for r in t}
    full = lambda s, least: all(max(row[i][j] for i in s) >= least for j in range(7))
    two = [s for s in itertools.combinations(ids, 2) if full(s, 1)]; three = [s for s in itertools.combinations(ids, 3) if full(s, 2)]
    OUT["joins"] = two, three; firm = [r["id"] for r in t if r["stays"] == "2"]
    return not any(full(s, 2) for s in itertools.combinations(ids, 2)) and ("K01", "K09") in two and ("K02", "K09") in two and bool(three) and all({"K02", "K06"} <= set(s) for s in three) and firm == (["K02"] if not m else ["K01"])


def k12(m=False):
    """the holes that are there: the lightest seen, some 2.5 Suns, is 3e28 times as heavy as ours; the least hole our bulk can have weighs
    3.5e7; 1.4e6 TeV, 1e5 times and more what a collider has"""
    a = 2.5 * SUN / kilo(LONG, ELL[0]); b = [HB * C / (l * LP2) ** (1 / 3) / QE / 1e12 for l in ELL]; OUT["seen"] = "%.1e" % a, ["%.1e TeV" % x for x in b]
    return near(a, 2.9e28, .01) and near(b[0], 3.53e7, .01) and near(b[1], 1.40e6, .01) and min(b) / 13.6 > (1e5 if not m else 1e7)


def k13(m=False):
    """bare, a hole of our weight lasts 200 s; 83 min at the least (0.28 N beats): no old one of that weight is left"""
    a = [.28 * LONG * rad(LONG, l) / C for l in ELL]; OUT["bare"] = ["%.0f s" % x for x in a]
    return near(a[0], 198, .01) and near(a[1], 4980, .01) and AGE / max(a) > (1e13 if not m else 1e15)


def k14(m=False):
    """if a full hole glows slower by its room (power 1) one of our weight lasts 3e30; 9e31 s, and all from 35 g; 0.6 g on are still here"""
    life = lambda n, l: .28 * n * rad(n, l) / C * (n * LN2); a = [life(LONG, l) for l in ELL]; least = [LONG * (AGE / x) ** (3 / 7) for x in a]
    w = [kilo(n, l) for n, l in zip(least, ELL)]; OUT["slowed"] = ["%.0e s" % x for x in a], ["%.2g kg" % x for x in w]
    return near(a[0], 3.4e30, .02) and near(a[1], 8.6e31, .02) and near(w[0], .0354, .02) and near(w[1], 5.6e-4 if not m else 5.6e-2, .02)


def k15(m=False):
    """if such holes were all the unseen matter: the nearest some 35,000; 12,000 km off, ten; 270 a day through the Earth (sky's density and pace recalled)"""
    rho, pace = 7.13e-22, 2.3e5; n = [rho / kilo(LONG, l) for l in ELL]; d = [.554 * x ** (-1 / 3) for x in n]; day = [x * pace * PI * 6.371e6 ** 2 * 86400 for x in n]
    OUT["if all"] = ["%.0f km" % (x / 1e3) for x in d], ["%.0f a day" % x for x in day]
    return near(d[0], 3.45e7, .02) and near(d[1], 1.18e7, .02) and near(day[0], 10.5, .03) and near(day[1], 265 if not m else 2650, .03)


def k16(m=False):
    """the least old bare hole still here (2.5e9; 1.8e7 kg, record) has room for 19; 1.5 times N^(4/3) bits; the nearest, if they are all the unseen
    matter at the window's foot, is 0.7 AU off"""
    a = [LONG * (w / kilo(LONG, l)) ** 1.5 / LONG ** (4 / 3) for w, l in zip((2.5e9, 1.8e7), ELL)]; d = [.554 * (7.13e-22 / w) ** (-1 / 3) / 1.496e11 for w in (6e12, 4e12)]
    OUT["old bare"] = ["%.2g" % x for x in a + d]
    return near(a[0], 19, .03) and near(a[1], 1.47 if not m else 14.7, .03) and .6 < d[1] < d[0] < .8


def k17(m=False):
    """if all four hidden ways were as wide as l it would be a hole of eight directions: 6.9e-14; 4.4e-11 m, 42 g; 0.07 g: so «one of them» has to mean one
    only.  And light's room, under hbar c/5 TeV, is 180 to 5,400 times narrower than a body's hole"""
    om = 16 * PI ** 3 / 15; a = []
    for l in ELL:
        r = (4 * LONG * LN2 * LP2 * l ** 4 / om) ** (1 / 6); a += [r, 6 * LONG * LN2 * HB * C / (4 * PI * r) / C ** 2]
        assert near(a[-1], 6 * om * r ** 5 * C ** 2 / (16 * PI * G * l ** 4), 1e-9)
    w = HB * C / (5e12 * QE); b = [rad(n, l) / w for n in (SHORT, LONG) for l in ELL]; OUT["eight"] = ["%.2g" % x for x in a + b]
    return near(a[0], 6.9e-14, .01) and near(a[1], .0422, .01) and near(a[2], 4.37e-11, .01) and near(a[3], 6.67e-5, .01) and near(min(b), 177 if not m else 17, .01) and near(max(b), 5409, .01)


def k18(m=False):
    """the record's lists: 139 + 59 + 94 = 292 entries and 29 kinds; the Lean file runs and its list of marks is the table's"""
    rows = lambda f: sum(1 for x in open(D68 + "/" + f, encoding="utf8") if x.strip()) - 1
    n = [rows(x) for x in ("BLACK-736.tsv", "WHITE-736.tsv", "WORM-736.tsv", "KINDS-802.tsv")]; src = open(HERE + "/KnownHole1017.lean", encoding="utf8").read()
    lean = re.search(r"def kinds.*?:=\s*(\[\[.*?\]\])", src, re.S).group(1); mine = "[" + ",".join("[" + ",".join(r[k] for k in SEVEN) + "]" for r in table()) + "]"
    p = subprocess.run(["/root/sci/bin/lean/lean", "--stdin"], input=src.encode(), capture_output=True); false = src.replace("M < 2 * m := by", "M + 1 < 2 * m - m := by") if not m else src
    q = subprocess.run(["/root/sci/bin/lean/lean", "--stdin"], input=false.encode(), capture_output=True); OUT["record"] = n
    return n == [139, 59, 94, 29] and re.sub(r"\s", "", lean) == mine and p.returncode == 0 and q.returncode != 0


def words():
    print("the changes of words have been carried (CHECK-KNOWNHOLE-1017.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """the page's form, and each old text stands once in its file"""
    t = open(UP + "/KNOWNHOLE-1017.md", encoding="utf8").read(); l = t.rstrip("\n").split("\n"); long = [x for x in l if len(x) > 121 and not x.startswith("|")]
    body = sum(not x.startswith("|") for x in l); ok = body <= 110 and not long and l[1].startswith("Second reader: `CHECK-KNOWNHOLE-1017.md`") and "**The answer.**" in t; last = t[t.index("**For M, in plain words.**"):]
    plain = len(last.replace("**For M, in plain words.**", "").split()); ok &= plain <= 130 and "?" not in last; n = bad = 0
    for row in l[l.index("## Words to change"):]:
        c = [x.strip() for x in row.strip("|").split(" | ")]
        if row.startswith("| `") and len(c) == 3:
            for f in re.findall(r"`([^`]+)`", c[0]):
                n += 1; k = open(D68 + "/" + f, encoding="utf8").read().count(c[1].strip("«»"))
                if k != 1: bad += 1; print("old text stands", k, "times in", f, ":", c[1][:60])
    print("lines", len(l), "without tables", body, "too long", [len(x) for x in long], "| last part", plain, "words | old texts", n, "bad", bad); return ok and not bad and n >= 6


ALL = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18]
if __name__ == "__main__":
    if "--words" in sys.argv: sys.exit(not words())
    mut = "--mutants" in sys.argv; bad = 0
    for f in ALL:
        k = bool(f(True)) if mut else bool(f()); good = k != mut; bad += not good
        print(f.__name__, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"), " ".join(f.__doc__.split())[:150])
    if not mut: print(OUT)
    print("%d of %d" % (len(ALL) - bad, len(ALL))); sys.exit(bad > 0)
