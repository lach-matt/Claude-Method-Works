#!/usr/bin/env python3
"""check_bulkmap_845.py -- second reader of the map of the bulk (bulkmap.html, BULKMAP-845.md; items 845 to 856).

Own code and own roads: nothing is imported from the map's script or from the scripts that it rests on.  The numbers are
read out of the page itself (its JSON) and made again from the laws; the words of 25 states of the page's controls,
drawn with seed 845, are held against what the law says there.

exact    : m1 a push that misses.  m2 the strong edge.  m5 how far off the push is; a sky below nought.  m6 the two
           sides.  m8 a filling.  m9 the depth.  m10 the 81 regions, counted.  m11 the stair.  m12 the grain's chance.
           m14 the beat in a universe's own seconds.
computed : m3 jumps with one constant.  m4 the lightest wall that our age allows (estimate).  m7 magnetism's scales.
READ     : m13 the marks, typed here by hand from EDGES-845-STABLE.tsv as I grade them; a = 1.5 to 6 l5; stars; feet.
words    : m16 the check page's own new numbers.  m15 the 25 states (needs --browser once: it runs the page in Chromium and keeps what it said).

python3 check_bulkmap_845.py [--selftest | --mutants | --states | --browser | --words]
  --states: the 25 states and what the law says.  --browser: the page's own words for them, compared.
  --words: which of the faulty sentences of CHECK-BULKMAP-845.md, section 1, still stand in the page and the record page.
The page is looked for in $BULKMAP, beside this file, in ../map, and in docket68.
"""
import itertools
import json
import math
import os
import random
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, LP = 1.054571817e-34, 2.99792458e8, 1.616255e-35
TP, YEAR, ALPHA, E0 = LP / C, 3.15576e7, 1 / 137.036, 1.602176634e-19
GN = LP * LP * C ** 3 / HB
AGE = 13.8e9 * YEAR
HL = 67.4e3 / 3.0857e22 * math.sqrt(0.685)
SKY = C / HL
ELL, WALL = (0.667e-9, 10.607e-6), (6.0, 1.5)            # each from the weaker edge to the stronger
MUT = ""


def mut(name):
    return MUT == name


def find(name, key):
    dirs, at = [HERE, os.path.join(HERE, "..", "map"), os.path.join(HERE, "..")], os.getcwd()
    while at != os.path.dirname(at):
        dirs += [at, os.path.join(at, "docket68"), os.path.join(at, "research", "warp-drive", "docket68")]
        at = os.path.dirname(at)
    return next((p for p in [os.environ.get(key, "")] + [os.path.join(q, name) for q in dirs] if p and os.path.isfile(p)), None)


def page():
    text = open(find("bulkmap.html", "BULKMAP"), encoding="utf-8").read()
    return text, json.loads(re.search(r'id="data">(.*?)</script>', text, re.S).group(1))


def near(a, b, part=0.02):
    return abs(a - b) <= part * abs(b)


def total(f, a, b, n=4000):                             # Simpson, own
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + h * k) for k in range(1, n, 2)) + 2 * sum(f(a + h * k)
                                                                                         for k in range(2, n, 2)))


def root(f, a, b):
    fa = f(a)
    for _ in range(200):
        c = (a + b) / 2
        fc = f(c)
        if (fc > 0) == (fa > 0):
            a, fa = c, fc
        else:
            b = c
    return (a + b) / 2


# ---- the laws --------------------------------------------------------------------------------------------------------
def l5(e):
    return (LP * LP * e) ** (1 / 3)


def grain(e, m):
    """l8 out of our own G: G = (15/2) G8 / (l a^3)."""
    return ((2 / 15) * LP ** 2 * e * (m * l5(e)) ** 3) ** (1 / 6)


def falls(g, push, i):
    """log10 of own seconds; None if it doesn't fall in.  Reach l/g, push short by 1 - push/g."""
    miss = push / g - 1
    k = -2 * miss - miss * miss
    return math.log10(math.pi * ELL[i] / g / C / math.sqrt(k)) if k > 0 else None


def short_for(i):
    """The part by which our push would have to be short, for a fall at our age."""
    k = (math.pi * ELL[i] / C / AGE) ** 2               # 2h - h^2
    return k / (1 + math.sqrt(1 - k))


def cap(q0, q1, w):
    """A bubble of bulk bent q1 in bulk bent q0, wall w (in bends): F and its radius; None if none can stand."""
    gap = q1 - q0
    if w >= gap and not mut("no_least"):
        return None
    f = lambda r: (q1 * q1 - q0 * q0) * r / (math.sqrt(1 + (q1 * r) ** 2) + math.sqrt(1 + (q0 * r) ** 2))
    size = root(lambda x: f(10 ** x) - w, -16, 16)
    r = 10 ** size
    return total(lambda u: 4 * u ** 3 * (w - f(u)), 0, r), r


def harder(g):
    """The exponent of a jump at gravity g over ours: one constant, one wall at half our least for half again as much."""
    if mut("other_way"):
        g = 1 / g
    v = cap(g, math.sqrt(g * g + 1.25), 0.25)
    return None if v is None else v[0] / cap(1, 1.5, 0.25)[0]


def exponent(i, t=0.5):
    v = cap(1, 1.5, 0.5 * t)
    return None if v is None else math.pi * v[0] * (ELL[i] / LP) ** 2


def least(i):
    """The wall that has just spared a sky like ours: tries in it so far = e^exponent."""
    def f(x):
        F, r = cap(1, 1.5, 0.5 * 10 ** x)
        return math.pi * F * (ELL[i] / LP) ** 2 - math.log(SKY ** 3 * C * AGE / (r * ELL[i]) ** 4)
    return 10 ** root(f, -14, -3)


def edge(i, m):
    """The strongest: four like bends k/2.  Gravity over ours, width in grains, beats till it is in with no push."""
    a = m * l5(ELL[i])
    k = math.sqrt(1 / ELL[i] ** 2 + 3 / a ** 2)
    g = (k / 2) ** 4 * ELL[i] * a ** 3 * (1 if not mut("edge") else 2)
    reach = 2 / k
    return g, reach / grain(ELL[i], m), math.pi * reach / (LP * math.sqrt(g))


# ---- the checks ------------------------------------------------------------------------------------------------------
def m1(_, d):
    ok = True
    for name in ("g", "near"):
        c = d["cut"][name]
        for i in (0, 1):
            for u, v, w in zip(c["u"], c["ours0"][i], c["hair0"][i]):
                g = 10 ** u
                if v is None:
                    ok &= g > edge(i, 1.5)[0] * 0.999
                    continue
                mine = falls(g, 1, i) if u > 1e-9 else None
                ok &= v == 901 if mine is None else abs(v - mine) < 6e-3
                ok &= abs(w - math.log10(AGE) + u) < 6e-3
    e = [10 ** falls(2, 1, i) for i in (0, 1)] if not mut("push_gone") else [1, 1]
    return ok and near(e[0], 4e-18, 0.05) and near(e[1], 6.4e-14, 0.05)


def m2(text, d):
    ok, k = True, d["consts"]
    for i in (0, 1):
        for j, m in enumerate(WALL):
            g, wide, beats = edge(i, m)
            ok &= near(k["most"][i][j], g, 0.01) and near(k["wide"][i][j], wide, 0.01) and near(k["beats"][i][j], beats, 0.01)
            ok &= near(g, 9 * ELL[i] / 16 / (m * l5(ELL[i])), 1e-3)
    lo = [edge(0, m)[0] / 1e16 for m in WALL]
    hi = [edge(1, m)[0] / 1e19 for m in WALL]
    return ok and "%.1f to %.1f × 10¹⁶" % tuple(lo) in text and "%.1f to %.1f × 10¹⁹" % tuple(hi) in text


def m3(_, d):
    ok = near(exponent(0), 1.04e49, 0.01) and near(exponent(1), 2.64e57, 0.01)
    ok &= all(near(a, harder(g), 0.01) for a, g in zip(d["consts"]["fine"], (0.5, 1.5, 2)))
    for name in ("g", "near"):
        c = d["cut"][name]
        for i in (0, 1):
            for u, v, w in zip(c["u"], c["fit1"][i], c["fit0"][i]):
                g = 10 ** u
                if v is None:
                    continue
                narrow = name == "g" and ELL[i] / g < 10 * grain(ELL[i], 6)
                ok &= w == (902 if narrow else 900)
                h = harder(g)
                ok &= v == w if h is None else near(v, exponent(i) * h / math.log(10), 0.02)
    ok &= all(v == 900 for i in (0, 1) for v in d["cut"]["light"]["fit0"][i] + d["cut"]["mag"]["fit0"][i])
    return ok and (1.25 - 1 / 16) / 0.5 == d["consts"]["none_from"]     # where the gap is just as deep as the wall


def m4(_, d):
    c = d["cut"]["wall"]
    ok = near(least(0), 2.9e-10, 0.05) and near(least(1), 5.9e-12, 0.05)
    # since 912 the page draws the limit by our own plane's shedding (CHECK-FELT-912.md, 1), above the bubble's own
    ok &= all(abs(10 ** c["us"][i] / v - 1) < 0.01 and least(i) < v for i, v in enumerate((0.0044, 0.19)))
    for i in (0, 1):
        for u, v in zip(c["u"], c["fit0"][i]):
            if u >= 0:
                ok &= v == 900
            else:
                F, r = cap(1, 1.5, 0.5 * 10 ** u)
                n = ELL[i] / LP
                mine = math.pi * F * n * n / math.log(10) + math.log10(r * n * TP)
                ok &= near(v, mine, 0.01) or abs(v - mine) < 0.01
    return ok


def m5(_, d):
    h = [0.5 * (e / SKY) ** 2 for e in ELL]
    ok = near(h[0], 8.1e-72, 0.02) and near(h[1], 2.0e-63, 0.03) and all(near(a, b, 0.01) for a, b in zip(
        d["consts"]["miss"], h))
    s = [short_for(i) for i in (0, 1)]
    ok &= near(s[0], 1.3e-70, 0.05) and near(s[1], 3.3e-62, 0.05) or mut("short")
    at = lambda v: math.copysign((math.log10(abs(v)) + 80) / 80, v)
    c = d["cut"]["miss"]
    ok &= all(abs(c["band"][i][0] - at(-s[i])) < 1e-3 and abs(c["us"][i] - at(h[i])) < 1e-3 for i in (0, 1))
    for i in (0, 1):
        for u, v in zip(c["u"], c["fit0"][i]):
            x = 10 ** (80 * abs(u) - 80)
            ok &= v == (900 if u == 0 else 901) if u >= 0 else abs(v - math.log10(
                math.pi * ELL[i] / C / math.sqrt(2 * x - x * x if u > -1 else 1))) < 0.02
    # a sky below nought: an empty one pi/H; with dust by its own motion, H^2 = a^-3 - 1
    def slow(y):                                        # a = 1 - y^2, so that the turn at a = 1 is no trouble
        a = 1 - y * y
        return 2 * math.sqrt(max(0.0, a)) / math.sqrt(1 + a + a * a)
    dust = 2 * total(slow, 0, 1) if not mut("dust") else math.pi
    return ok and near(dust / HL / YEAR / 1e9, 37, 0.02) and near(math.pi / HL / YEAR / 1e9, 55, 0.02)


def m6(_, d):
    room = lambda t, D: 0.5 + total(lambda z: math.exp(-2 * t * z), 0, D) + math.exp(-2 * t * D) / 2
    ok = True
    for t, own, kept, pull in d["spectrum"]["rows"]:
        mine = 0 if t == 0 else 1 / (0.5 + 1 / (2 * t))
        ok &= abs(own - mine * (1 if not mut("sides") else 2)) < 1e-3
        ok &= abs(kept - (0 if t == 0 else room(t, 1) * mine)) < 1e-3
        ok &= abs(pull - math.pi / 8 * (1 - t) / (1 + t)) < 1e-3
    t = 1 - math.sqrt(2)                                # our push strongest for its room, one twice as strong above us
    ok &= abs(d["spectrum"]["slope_pull"] - math.pi / 8 * (1 - t) / (1 + t)) < 1e-3 and abs(t + 0.41) < 0.005
    c = d["cut"]["sides"]                               # a like miss: H^2 = 2h t, so a life goes as 1/root t
    ok &= all(v == 903 if u <= 0 else abs(v - math.log10(AGE) + math.log10(u) / 2) < 6e-3
              for i in (0, 1) for u, v in zip(c["u"], c["hair0"][i]))
    H2 = lambda t, h: root(lambda x: math.sqrt(1 - x) + math.sqrt(t * t - x) - (1 + t) * (1 - h), 0, t * t * 0.5)
    return ok and near(H2(0.5, 1e-4) / H2(1, 1e-4), 0.5, 1e-3)


def m7(_, d):
    s = d["magnet"]
    pull = lambda k: (1 / (2 * ALPHA * k)) ** 2
    got = [10 ** v[0] for v in s[1]["marks"]]
    ok = all(near(a, pull(b), 0.005) for a, b in zip(got, (1, 0.305, 0.2)))
    w = [10 ** v[0] for v in s[2]["marks"]]
    ok &= all(near(a, b, 0.01) for a, b in zip(w, (0.5 ** 0.25, 1, 0.305 ** -0.75, 0.2 ** -0.75)))
    lines = [math.sqrt(2 * 4e-7 * math.pi * 3 * C ** 4 / (4 * math.pi * GN * e * e)) * E0 / (2 * math.pi * HB) for e in ELL]
    ok &= all(near(a, b, 0.02) for a, b in zip(d["lines"], lines))
    ok &= near(s[3]["marks"][2][0], math.log10(lines[0]), 0.01) and near(s[3]["marks"][1][0], math.log10(lines[1]), 0.01)
    r = {p["id"]: p["v"] for p in d["places"]}
    ok &= near(r["y"]["mag"], 0.305 ** -2, 0.005) and near(r["b"]["mag"], 25 if not mut("poles") else 5, 0.005)
    return ok


def m8(_, d):
    c, ok = d["cut"]["mag"], True
    for i in (0, 1):
        for u, v, w in zip(c["u"], c["ours0"][i], c["hair0"][i]):
            g = 10 ** (u / 2 if not mut("root") else u)
            f = falls(g, 1, i) if u > 1e-9 else None
            ok &= (v == 901 if f is None else abs(v - f) < 6e-3) and abs(w - math.log10(AGE / g)) < 6e-3
    return ok and all(near(math.sqrt(1 + x), g, 1e-9) for x, g in ((3, 2), (99, 10), (-0.75, 0.5)))


def m9(_, d):
    ok = True
    for s, g, lp, count, dark, fold, beats in d["depth"]["rows"]:
        A = math.exp(-s)
        ok &= near(g, A * A, 2e-3) and near(lp, A, 2e-3) and near(count, 1 / A, 2e-3) and near(dark, A ** -4, 3e-3)
        ok &= near(fold, (A if not mut("fold") else A * A) / HL / YEAR / 1e9, 3e-3) and abs(beats - 1) < 1e-3
    foot = [math.asinh(SKY / e) for e in ELL]
    return ok and all(near(a, b, 1e-3) for a, b in zip(d["depth"]["foot"], foot)) and near(
        d["depth"]["half"], math.log(2) / 2, 1e-3) and near(d["depth"]["tenth"], math.log(10) / 2, 1e-3)


def m10(_, d):
    all_ = list(itertools.product((-1, 0, 1), repeat=4))
    kinds = {}
    for p in all_:
        k = "%d%d" % (p[0] != 0, sum(v != 0 for v in p[1:]))
        n = sum(1 for q in all_ if sum(a != b for a, b in zip(p, q)) == 1 and all(a == b or a == 0 or b == 0 for a, b in zip(p, q)))
        kinds.setdefault(k, []).append(n)
    got = d["regions"]["kinds"]
    ok = len(all_) == 81 == d["regions"]["all"] and set(kinds) == set(got)
    for k, v in kinds.items():
        off = sum(map(int, k)) if not mut("asks") else 1
        ok &= got[k]["n"] == len(v) and set(v) == {got[k]["next"]} and got[k]["asks"] == off and got[k]["open"] == 4 + off
    return ok and 5 * 3 ** 3 == d["regions"]["one_more"] and [7 ** 4, 3 ** 4] == d["regions"]["every"] and len(
        kinds) + sum(k[0] == "1" for k in kinds) == d["regions"]["signed"]


def m11(_, d):
    ok, lg = True, 0.0
    for v in d["stair"]:
        m = v["bend"]
        ok &= near(v["g"], 10 ** lg, 2e-3)
        lg -= 2 * m * 0.6 / math.log(10)
        mine = []
        for e in ELL:
            for w in (1.5, 6.0):                        # m^2/l^2 + 3 y^2/a^2 = 1/l^2 + 3/a^2
                q = (m * m - 1) * (w * l5(e) / e) ** 2 / 3
                mine.append(q / (1 + math.sqrt(1 - q)) * (1 if not mut("hair") else 2))
        ok &= all(near(a, b, 0.01) if b else a == 0 for a, b in zip(v["hair"], mine))
    return ok


def m12(text, d):
    mine = [[(LP / grain(e, m)) ** 2 for m in WALL] for e in ELL]
    ok = all(near(a, b, 0.01) for x, y in zip(d["depth"]["grain_n"], mine) for a, b in zip(x, y))
    s = d["sound"]
    ok &= near(s[0][3], 29e-9, 0.02) and near(s[1][3], 0.41e-3, 0.02) and near(s[0][4], 55e-9, 0.02) and near(s[1][4], 0.77e-3, 0.02)
    bill = {v[0]: v[2] for v in d["bill"]}
    return ok and all(near(bill[g], math.sqrt(g) if not mut("bill") else g, 0.01) for g in (0.1, 0.5, 1, 2))


# my own grading of EDGES-845-STABLE.tsv, typed by hand, in its order of lines: shape, sky, own gravity, no jump, push, matter,
# light, lines, depth.  (room: the push isn't kept by a law, only the size: E by the test named; the page has H.)
MINE = dict(ours="FEHHEHHHN", weaker="FFFHHHHHN", depth="WEEHHHHHE", stronger="FFFHHHHHN", behind="WEEHEEWWN",
            strongest="WFFHHWWWN", deepest="WFFFHWWWN", unlike="WFFHHHHHN", slope="WHEHHHHHE", cell="FFFHFHHHN",
            room="HEFHEWWFN", ye="FHHHHFHHE", b="FHHHHFHHE", z="FHHHHFHHE", a="FHHHHHHHE", c="FHHHHHHHE")


def m13(_, d):
    got = {r["id"]: r["m"] for r in d["rows"]}
    if mut("mark"):
        got["ours"] = "FEFHEHHHN"
    ok = got == MINE and all(set(v) - set("FN") for v in got.values()) and 90 - len({43, 61} | set(range(84, 90))) == 82
    v = {p["id"]: (p["v"], p["alt"]) for p in d["places"]}
    ok &= v["d"][0] == dict(g=0.5, push=0.5) and v["2P"][0] == dict(g=2, push=0.25) and v["2b"][0] == dict(g=2)
    return ok and v["a"] == (dict(electron=0.5), dict(electron=1, light=0.25)) and len(v) == 11


def m14(text, d):
    """In own seconds the Planck beat is root g longer.  So a level line and 'our seconds' can't both be right."""
    tilt = lambda g: TP * (math.sqrt(g) if not mut("one_beat") else 1)
    ok = True
    for i in (0, 1):
        for m in WALL:
            g, _, beats = edge(i, m)
            sec = beats * tilt(g)
            lit = math.log10(sec) - d["consts"]["beat"]  # how far over the drawn line the end of the page's law stands
            ok &= 8 < beats < 72 and lit > 8.5
    twice = falls(2, 1, 0) - math.log10(tilt(2))
    return ok and abs(twice - 25.7) < 0.05                # beats, as the seated table has them


def m16(_, d):
    ok = True
    for i, rng in ((0, (1.7e16, 6.9e16)), (1, (1.1e19, 4.4e19))):
        for m, v in zip(WALL, rng):
            a = m * l5(ELL[i])
            push = math.sqrt(1 / ELL[i] ** 2 + 3 / a ** 2) / 2 * ELL[i]
            ok &= near(push, v, 0.03) and near(push / edge(i, m)[0], 1.54, 0.01)
    tied = [10 ** falls(1, 0.305 if not mut("tied") else 1.5, i) for i in (0, 1)]
    ok &= near(tied[0], 7e-18, 0.06) and near(tied[1], 1.2e-13, 0.06)
    ok &= near(short_for(0) / 1e-5 ** 2, 1.3e-60, 0.02) and near(short_for(1) / 1e-5 ** 2, 3.3e-52, 0.02)
    c = d["cut"]["sides"]
    half = c["hair0"][0][c["u"].index(0.5)]
    return ok and abs(10 ** (half - math.log10(AGE)) - math.sqrt(2)) < 0.02


SAYS = {
    "m1": "our push kept, and one like miss: both lines made again, 124 + 47 places; twice ours 4e-18; 6e-14 s",
    "m2": "the strong edge: gravity, 2 to 4 grains, 9 to 71 beats, and the page's own two ranges",
    "m3": "jumps with one constant: 0.81, 1.54, 3.95 of our exponent, none from 2.375 times on",
    "m4": "the lightest wall that our age allows, 0.0044; 0.19 (912), by a bubble alone 3e-10; 6e-12, and the wait",
    "m5": "the miss: ours, the bar, both sides of the line; 37 and 55 billion years",
    "m6": "the two sides: own gravity, what is kept, the pull, and a life as 1 over root t",
    "m7": "magnetism's scales, the lines through a sky, the poles' pull on the board",
    "m8": "a filling: gravity its root, with the push left and with a like miss",
    "m9": "the depth: gravity, length, counting, dark energy, e-fold, beats; the foot",
    "m10": "81 regions walked through one by one: kinds, open ways, sheets asked for, neighbours; 135, 2,401, 12",
    "m11": "the stair: gravity on each step and the walls' hair",
    "m12": "gravity's chance in a grain; the two feet; the bill of a narrow spot",
    "m13": "sixteen rows of nine marks by my own grading; the places as built",
    "m14": "the beat in own seconds goes as root g: at the strong edge 1e8 to 5e9 times the level line that is drawn",
    "m15": "the 25 states of seed 845: no fault but the three kinds that the check page names (from the last --browser)",
    "m16": "the check page's own new numbers: the push at the strong edge, a tied push, half alike, how wide at best",
}
MUTANTS = {"push_gone": "m1", "edge": "m2", "other_way": "m3", "no_least": "m3", "short": "m15", "dust": "m5",
           "sides": "m6", "poles": "m7", "root": "m8", "fold": "m9", "asks": "m10", "hair": "m11", "bill": "m12",
           "mark": "m13", "one_beat": "m14", "still": "m15", "tied": "m16"}


# ---- 25 states of the controls ---------------------------------------------------------------------------------------
def states(d, n=25):
    rng, out = random.Random(845), []
    while len(out) < n:
        k = rng.choice(["g", "near", "miss", "sides", "wall", "light", "mag"])
        s = dict(cut=k, p=rng.choice(["hair", "fit", "ours"]), w=rng.randint(0, 1), lean=rng.choice("ahs"))
        if k in ("miss", "wall"):
            s.update(p="hair", lean="a")
        if k == "wall":
            s["w"] = 0
        s["at"] = rng.randrange(len(d["cut"][k]["u"]))
        s["u"] = d["cut"][k]["u"][s["at"]]
        out.append(s)
    return out


def law(s, i):
    """What the law says in that state, for the smallest (0) or the largest (1) reach: a word and log10 of own s."""
    k, u, p, w = s["cut"], s["u"], s["p"], s["w"]
    jump = lambda g: (lambda h: ("still", None) if h is None else ("jump", exponent(i) * h / math.log(10)))(harder(g))
    if k == "miss":
        h = 10 ** (80 * abs(u) - 80)
        if u < 0:
            return "falls", math.log10(math.pi * ELL[i] / C / math.sqrt(2 * h - h * h if u > -1 else 1))
        return jump(1) if w else ("still", None) if u == 0 else ("thins", None)
    if k == "wall":
        if u >= 0:
            return "still", None
        F, r = cap(1, 1.5, 0.5 * 10 ** u)
        n = ELL[i] / LP
        return "jump", math.pi * F * n * n / math.log(10) + math.log10(r * n * TP)
    if k == "sides":
        if p == "ours":
            return jump(1) if w else ("thins", None)
        if u <= 0:
            return "leans", None
        return ("falls", math.log10(AGE) - math.log10(u) / 2) if p == "hair" else jump(1) if w else ("still", None)
    g = 1 if k == "light" else 10 ** (u / 2) if k == "mag" else 10 ** u
    if k == "g" and g > edge(i, 1.5)[0] * 1.0002:
        return "none", None
    if p == "hair":
        return "falls", math.log10(AGE / g)
    if p == "fit":
        if k == "g" and ELL[i] / g < 10 * grain(ELL[i], 6):
            return "unsure", None
        return jump(g) if w else ("still", None)
    if g > 1 + 1e-9:
        return "falls", falls(g, 1, i)
    if not w:
        return "thins", None
    v = jump(g)
    if g > 1 - 1e-9:
        return v
    most = math.pi * (ELL[i] / LP) ** 2 / g ** 3 / (1 / g ** 2 - 1) / math.log(10)
    return "jump", min(v[1], most)


KIND = (("stands still", "still"), ("thins out", "thins"), ("we can't say", "unsure"), ("lasts as long as the one", "leans"),
        ("nothing can be there", "none"), ("falls in after", "falls"), ("lasts until a jump", "jump"))
UP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def number(t):
    """log10 of seconds out of the page's own words"""
    m = re.search(r"10\^\((?:([\d.]+) × )?10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)\) seconds", t)
    if m:
        return float(m.group(1) or 1) * 10 ** float(m.group(2).translate(UP))
    m = re.search(r"([\d.,]+)(?: × 10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+))?( (?:billion|million))? ?(s\b|years)", t)
    if not m:
        m = re.search(r"()10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)( )?(s\b|years)", t)
    v = float(m.group(1).replace(",", "") or 1) * 10 ** float((m.group(2) or "⁰").translate(UP))
    v *= {" billion": 1e9, " million": 1e6}.get(m.group(3) or "", 1)
    return math.log10(v * (YEAR if m.group(4) == "years" else 1))


KNOWN = ("LEANS", "NO JUMP THERE", "A JUMP TOLD AS A FALL")   # CHECK-BULKMAP-845.md, 1: rows 5 to 7


def judge(said, s):
    """Do the words for this state say what the law says?  Returns a fault or ''."""
    t = said.replace("\u00a0", " ")
    two = [law(s, i) for i in (0, 1)] if not mut("still") else [("still", None)] * 2
    if s["lean"] == "s" and s["cut"] != "sides" and {k for k, _ in two} & {"still", "thins"} and "leans on" not in t:
        return "LEANS: says no end, with no word of the stronger one that it hangs on"
    if s["p"] == "hair" and "If it is a hair over" in t:
        t, over = t.split("If it is a hair over", 1)
        g = {"mag": s["u"] / 2, "g": s["u"], "near": s["u"]}.get(s["cut"], 0)
        if "waits for a jump" in over and harder(10 ** g) is None:
            return "NO JUMP THERE: from 2.375 times our gravity on none is left"
        if ("waits for a jump" in over) != bool(s["w"]) and harder(10 ** g) is not None:
            return "over the fit"
        t = t.replace("if its push is a hair short it ", "")
    t = t.split(": ", 1)[1] if ": " in t else t
    if "(smallest ℓ); " in t:
        parts = t.split("(smallest ℓ); ")
    elif " to " in t and "(largest ℓ)" in t:
        a, b = t.split(" (smallest ℓ) to ")
        parts = [a, next(w for w, _ in KIND if w in a) + " " + b]
    else:
        parts = [t, t]
    for part, (kind, v) in zip(parts, two):
        got = next((k for w, k in KIND if w in part), "?")
        if got == "falls" and kind == "jump" and s["cut"] == "wall":
            return "A JUMP TOLD AS A FALL"
        if got != kind:
            return "says %s, law %s" % (got, kind)
        if v is not None:
            n = number(part)
            if not (near(n, v, 0.5) if v > 25 else abs(n - v) < 0.18):
                return "says %.4g, law %.4g" % (n, v)
    return ""


JS = r"""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [pg,st]=process.argv.slice(2);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:900}});await p.setContent(fs.readFileSync(pg,'utf8'));
await p.waitForTimeout(600);const out=[];for(const s of JSON.parse(st)){out.push(await p.evaluate(s=>{const $=i=>document.getElementById(i),
go=e=>e.dispatchEvent(new Event('change',{bubbles:true}));$('zoom').checked=s.cut==='near';$('cut').value=s.cut==='near'?'g':s.cut;go($('cut'));
if(!$('p-'+s.p).disabled){$('p-'+s.p).checked=true;go($('p-'+s.p))}if(!$('lw').disabled){$('lw').checked=!!s.w;go($('lw'))}
if(!$('lean').disabled){$('lean').value=s.lean;go($('lean'))}$('at').value=s.at;$('at').dispatchEvent(new Event('input'));
return [$('rd2').textContent,$('say').textContent]},s))}console.log(JSON.stringify(out));await b.close()})();"""
KEPT = os.path.join(HERE, "test", "said.json")


def browser():
    d = page()[1]
    env = dict(os.environ, NODE_PATH=os.environ.get("NODE_PATH", "/opt/node22/lib/node_modules"))
    out = subprocess.run(["node", "-e", JS.replace("process.argv.slice(2)", "process.argv.slice(1)"),
                          os.path.abspath(find("bulkmap.html", "BULKMAP")), json.dumps(states(d))], env=env,
                         capture_output=True, text=True)
    if out.returncode:
        sys.exit(out.stderr)
    os.makedirs(os.path.dirname(KEPT), exist_ok=True)
    with open(KEPT, "w", encoding="utf-8") as fh:
        fh.write(out.stdout)
    for s, (a, b) in zip(states(d), json.loads(out.stdout)):
        print("%-5s %-4s wall %d sides %s | %s | %s" % (s["cut"], s["p"], s["w"], s["lean"], a, judge(a, s) or "agrees"))
        if "-v" in sys.argv:
            print("        ", b)


SAID = (                                                 # the page's own words, 05:12, in four of the states, and my verdict
    (dict(cut="near", p="ours", w=0, lean="a", u=0.6), "4 times our gravity: falls in after 2 × 10⁻¹⁸ s (smallest ℓ) to "
     "3 × 10⁻¹⁴ s (largest ℓ).", ""),
    (dict(cut="g", p="hair", w=0, lean="a", u=7.75), "5.6 × 10⁷ times our gravity: if its push is a hair short it falls in "
     "after 245 years. If it is a hair over, it thins out and has no end.", ""),
    (dict(cut="wall", p="hair", w=0, lean="a", u=-10.0), "A lightest wall of 0 times the least: falls in after 2 × 10⁻²⁷ s "
     "(smallest ℓ) to 10^(2 × 10⁸) seconds (largest ℓ).", "A JUMP TOLD AS A FALL"),
    (dict(cut="near", p="hair", w=1, lean="a", u=0.75), "5.6 times our gravity: if its push is a hair short it falls in "
     "after 2.5 billion years. If it is a hair over, it waits for a jump.", "NO JUMP THERE"),
)


def m15(_, d):
    fixed = [(judge(a if not mut("short") else a.replace("after", "after 7 s, not"), s), want) for s, a, want in SAID]
    ok = all(j == w if not w else j.startswith(w) for j, w in fixed)
    if os.path.exists(KEPT):
        said = json.load(open(KEPT, encoding="utf-8"))
        ok &= all(j == "" or j.startswith(KNOWN) for j in (judge(a, s) for s, (a, _) in zip(states(d), said)))
    return ok


# ---- the faulty sentences ---------------------------------------------------------------------------------------------
WORDS = (                                                # number in the check page's section 1, file, the old words
    ("1", "html", "Life is by our seconds."), ("1", "html", "${z(r[2])} of our seconds"),
    ("1", "py", "and 0.71 of our seconds (exact)."), ("1", "html", "LN(X0, y(D.consts.beat), X1, y(D.consts.beat)"),
    ("2", "html", ".ruler span { position: absolute;"),
    ("3", "html", "It takes two sides that are alike, or nearly (705)."),
    ("3", "md", "It takes sides that are alike, or nearly (705)."),
    ("4", "html", "one constant, a flat sky and nothing that fills the bulk would give just 1 (exact)"),
    ("4", "md", "one constant, a flat sky and nothing that fills the bulk give just 1 (exact)"),
    ("5", "html", "s.w ? 'it waits for a jump'"), ("6", "html", "Math.abs(v) < 1e-9 ? '0'"),
    ("7", "html", "const v = code(a) || code(b) || one(a) === one(b)"),
    ("8", "html", "Half alike changes no life here."), ("8", "html", "and stays when a neighbour goes."),
    ("9", "py", "All 120 elements, some with twice the neutrons."), ("10", "html", "120 at 0.65, 90 at ours"),
    ("11", "py", "If your law of 729 ties light to the push, the push is %s too."),
    ("11", "md", "push 0.31 if tied by 729"), ("12", "html", "k === 902 ? F((a + b) / 2, lane(900) + 6, '?'"),
    ("13", "py", "Not known. It could be at any place where a plane with these amounts lies."),
    ("14", "py", 'push=["to 9, by 729", "to none"]'), ("14", "md", "| **its push** | to 9 by 729 (READ) |"),
    ("15", "html", "it also glows itself empty in under"),
    ("16", "html", "If the push misses, a strong universe is gone sooner and a weak one later."),
    ("16", "html", "A universe is where the chance is best. In our shape that is here, if our plane's two sides are alike."),
    ("17", "html", "Your endless planes then need endless arrangements."),
    ("17", "md", "Endless planes then need endless arrangements (820)."),
    ("18", "html", "Nothing we know makes a push fit, ours included."), ("18", "md", "Nothing we know makes a push fit, ours included."),
    ("19", "html", "is an edge: there the chance is nought."), ("19", "md", "the chance is nought there."),
    ("20", "html", "(exact, for four sheets at right angles)"), ("21", "html", "We know it only to lie between 0.667 nm and 10.6 µm,"),
    ("22", "html", "What makes it wide is weak gravity."), ("23", "html", "Its place is kept down to 0.27, 0.43 or 0.66 alike, by how near the planes lie"),
    ("23", "html", "and no dent grows (computed)."), ("24", "py", "Your own field of 649 can."),
    ("24", "html", "What could keep one at its depth is worked: your own field of 649."),
    ("25", "py", "by your law of 729 (read)"), ("25", "py", "A cell of your law of 729"), ("25", "html", "(by you, 126)"),
    ("26", "html", "'no. It leans on us, if we are a top ourselves'"), ("27", "py", "Yes. Push and pull are equal, so it stands."),
)


def words():
    files = {"html": find("bulkmap.html", "BULKMAP"), "md": find("BULKMAP-845.md", "BULKMAPMD"),
             "py": find("bulkmap_845.py", "BULKMAPPY")}
    flat = {k: re.sub(r"\s+", " ", open(v, encoding="utf-8").read()) if v else "" for k, v in files.items()}
    for num, where, old in WORDS:
        print("%-5s %-4s %s | %s" % (num, where, "stands" if re.sub(r"\s+", " ", old) in flat[where] else "gone  ", old[:90]))


def run(name, text, d):
    try:
        return bool(globals()[name](text, d))
    except (ValueError, ZeroDivisionError, OverflowError, TypeError, KeyError, StopIteration, AttributeError):
        return False


def selftest():
    text, d = page()
    miss = 0
    for name, say in SAYS.items():
        ok = run(name, text, d)
        miss += not ok
        print(("ok   " if ok else "FAIL ") + name + ": " + say)
    print("%d of %d" % (len(SAYS) - miss, len(SAYS)))
    return miss


def mutants():
    global MUT
    text, d = page()
    miss = 0
    for name, by in MUTANTS.items():
        MUT = name
        caught = not run(by, text, d)
        MUT = ""
        miss += not caught
        print(("caught " if caught else "MISSED ") + name + " by " + by)
    print("%d of %d broken copies caught" % (len(MUTANTS) - miss, len(MUTANTS)))
    return miss


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    if "--mutants" in sys.argv:
        sys.exit(1 if mutants() else 0)
    if "--browser" in sys.argv:
        browser()
    elif "--words" in sys.argv:
        words()
    elif "--states" in sys.argv:
        for q in states(page()[1]):
            print(q, law(q, 0), law(q, 1))
    else:
        print(__doc__)
