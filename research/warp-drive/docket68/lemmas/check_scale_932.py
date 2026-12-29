#!/usr/bin/env python3
"""check_scale_932.py -- second reader of SCALE-932 and ONELENGTH-935 (items 932 to 937).  Own code, stdlib only.
python3 check_scale_932.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.
Units: kappa = 1 in the shapes, l8 = 1 in the grain's counts, l_P = 1 for ours.  y: the hidden ways as drawn flat;
the depth
factor there is 1/L(y), L = 1 + sum k_i |y_i|; gravity's room is the sum of L^-6 over the four ways.  x: a wall's
reach in l5.
"""
import csv
import math
import os
import random
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
ELLS, XS, LN2, PI = (0.667e-9, 10.607e-6), (1.5, 6.0), math.log(2), math.pi
MUT = ""


def m(s):
    return MUT == s


def near(a, b, t=1e-6):
    return abs(a / b - 1) <= t


# ------------------------------------------------------------------ shapes
def unit(rnd):
    v = [abs(rnd.gauss(0, 1)) + 1e-12 for _ in range(4)]
    q = math.sqrt(sum(t * t for t in v))
    return [t / q for t in v]


def room(ks):
    """gravity's room of four straight sheets, both sides of each: 2/(15 k1 k2 k3 k4)"""
    return 2 / 15 / math.prod(ks)


def pixel_grav(ks):
    """gravity over the pixel's, kappa = 1"""
    return 16 * math.prod(ks)


def own_count(ks, longest=True):
    """a reach over the own Planck length, times k^3: longest reach, or sheet 0's"""
    return math.sqrt(room(ks)) / (min(ks) if longest else ks[0])


def wall(k):
    """a wall's reach in l5 for our own (long) universe, k = kappa x grain"""
    return 3 / k ** 2 / 7.5 ** (1 / 3)


def kk(x):
    return math.sqrt(3 / (x * 7.5 ** (1 / 3)))


def ours(l, x):
    l5 = (LP * LP * l) ** (1 / 3)
    kap = math.sqrt(1 / l ** 2 + 3 / (x * l5) ** 2)
    N, D = l * kap / 2, l / l5
    return dict(N=N, D=D, top=(kap / 2) ** 4 * l * (x * l5) ** 3, pix=2 / kap, k=kk(x))


# ------------------------------------------------------------------ checks
def k01():
    """the room of 638's shape by plain summing: 2/15 of the four reaches multiplied, unlike walls too"""
    rnd, ks, t = random.Random(1), (0.31, 0.7, 0.2, 0.9), 0.0
    n = 200000
    for _ in range(n):                                              # s = sum k y ; shares of a simplex times a radius
        u = rnd.random()
        s = u / (1 - u)
        t += s ** 3 / 6 / (1 + s) ** 6 / (1 - u) ** 2
    got = 16 * t / n / math.prod(ks)
    return near(got, room(ks) * (1 if not m("k01") else 2), 0.02)


def k02():
    """the longest of the four reaches is never under a pixel, and strength, room and own count are all best just
    there"""
    rnd, lo, g, c = random.Random(2), 9e9, 0, 9e9
    for _ in range(60000):
        ks = unit(rnd)
        lo, g = min(lo, 1 / (min(ks) if not m("k02") else ks[0]) / 2), max(g, pixel_grav(ks))
        c = min(c, own_count(ks))
    alike = own_count([0.5] * 4)
    return lo >= 1 - 1e-9 and g <= 1 + 1e-12 and c >= alike * (1 - 1e-9) and near(alike, 2.921, 1e-3)


def k03():
    """0.71 pixels is our plane's own reach where a wall's is the longer: 1.22 pixels"""
    w = math.sqrt((1 - 0.5) / 3)
    ks = [math.sqrt(0.5), w, w, w]
    return near(own_count(ks, False), 2.354, 1e-3) and near(1 / (2 * min(ks) if not m("k03") else 2 * max(ks)),
        1.2247, 1e-3)


def k04():
    """one pull on all sixteen sides forces right angles: any leaning pair of sheets gives two pulls"""
    rnd, worst = random.Random(4), 9e9
    for _ in range(400):
        ns = []
        for _ in range(4):
            v = [rnd.gauss(0, 1) for _ in range(4)]
            q = math.sqrt(sum(t * t for t in v))
            ns.append([t / q for t in v])
        lean = max(abs(sum(a * b for a, b in zip(ns[i], ns[j]))) for i in range(4) for j in range(i))
        pulls = []
        for e in range(8):
            sg = [1] + [1 if e >> i & 1 else -1 for i in range(3)]
            v = [sum(s * n[c] for s, n in zip(sg, ns)) for c in range(4)]
            pulls.append(sum(t * t for t in v))
        spread = max(pulls) - min(pulls)
        worst = min(worst, spread / lean)
    return worst > (0.5 if not m("k04") else 50)


def k05():
    """a sky that grows, but is wide enough for its longest reach: that reach is at least 0.87 pixels"""
    rnd, lo = random.Random(5), 9e9
    for _ in range(60000):
        ks = unit(rnd)
        h = min(ks) * rnd.random() if not m("k05") else 3 * min(ks)
        scale = math.sqrt(1 + h * h / (1 - h * h)) if h < 1 else 1   # sum k^2 = 1 + H^2, H = h x scale
        lo = min(lo, 1 / (min(ks) * scale) / 2)
    b = 1 / math.sqrt(3)
    return lo >= b * 1.5 - 1e-9 and near(math.sqrt(3) / 2, b * 1.5) and near(4 * b * b, 1 + b * b)


def cell24():
    v = [[s if i == j else 0 for j in range(4)] for i in range(4) for s in (1, -1)]
    return v + [[(1 if e >> i & 1 else -1) / 2 for i in range(4)] for e in range(16)]


def k06():
    """bent sheets that end on each other: 24 sides of one pull give a universe 0.71 pixels wide, 1.33 times as strong"""
    vs, rnd, t, lo = cell24(), random.Random(6), 0.0, 9e9
    n = 30000
    for _ in range(n):
        u = [rnd.gauss(0, 1) for _ in range(4)]
        q = math.sqrt(sum(a * a for a in u))
        s = max(sum(a * b for a, b in zip(u, v)) for v in (vs if not m("k06") else vs[8:])) / q
        lo, t = min(lo, s), t + s ** -4
    r24 = 2 * PI ** 2 * t / n / 20
    mid = max(sum(a * b for a, b in zip((1 / math.sqrt(2), 1 / math.sqrt(2), 0, 0), v)) for v in vs)
    return near(mid, math.sqrt(0.5)) and lo >= mid - 1e-9 and near(32 / 15 / r24, 1.333, 0.01) \
        and near(32 / 15 / (2 * PI ** 2 / 20), 2.1615, 1e-4)


def k07():
    """the three rulers for ours: N, D and gravity; D = 1.73 to 6.93 N; D over the strongest there is, 2.7 to 10.7"""
    ok = True
    for l, w in zip(ELLS, ((6.9e16, 1.72e16, 1.19e17, 4.48e16, 1.12e16), (4.36e19, 1.09e19, 7.55e19, 2.83e19, 7.08e18))):
        a, b = ours(l, 1.5), ours(l, 6.0)
        ok &= all(near(p, q, 0.01) for p, q in zip((a["N"], b["N"], a["D"], a["top"], b["top"]), w))
        ok &= near(a["D"] / a["N"], 1.732, 1e-3) and near(b["D"] / b["N"], 6.928, 1e-3)
        ok &= near(a["D"] / a["top"], 2.667, 1e-3) and near(b["D"] / b["top"], 10.667, 1e-3)
        ok &= near(a["top"] / a["N"], 0.6495 if not m("k07") else 1, 1e-3)
    return ok


def k08():
    """unlike walls: a longest reach of N pixels leaves gravity between 2/N^3 and 1.54/N of the pixel's; 5, 1, 1
    gives 5/27"""
    rnd, ok = random.Random(8), True
    for N in (1.0, 1.7, 5.0, 40.0):
        p = 1 / (2 * N)
        top = 16 * p * ((1 - p * p) / 3) ** 1.5
        low = 16 * p ** 3 * math.sqrt(1 - 3 * p * p) * (1 if not m("k08") else 3)
        for _ in range(4000):
            f = [rnd.random() ** 3 for _ in range(3)]
            q = [p * p + (1 - 4 * p * p) * t / sum(f) for t in f]
            g = 16 * p * math.sqrt(math.prod(q))
            ok &= low * (1 - 1e-9) <= g <= top * (1 + 1e-9)
    far = 1 / 2e6
    return ok and near(16 * far ** 3 * 1e18, 2, 1e-6) and 25 + 1 + 1 == 27 and near(5 / 27, 0.185, 0.002)


def k09():
    """one length for two unlike universes of one pull: only from k = 1.33 on; at k = 1.43 they are 1.40 and 0.81
    grains"""
    c = 3 / 7.5 ** (2 / 3)

    def roots(k):
        d = k ** 4 - 4 * c
        return [] if d < 0 else [math.sqrt((k * k + s * math.sqrt(d)) / (2 * c)) for s in (1, -1)]
    a, b = roots(1.4295)
    for p in (a, b):                                                # put back: own Planck length of a reach p
        w = math.sqrt((1.4295 ** 2 - 1 / p ** 2) / 3)
        if not near(math.sqrt(7.5 * w ** 3 / p), p, 1e-6):
            return False
    least = (4 * c) ** 0.25 if not m("k09") else c
    return roots(1.0) == [] and near(least, 1.330, 1e-3) and near(a, 1.400, 2e-3) and near(b, 0.807, 2e-3)


def k10():
    """one length can slide: the walls' reach times it is held, gravity goes as its square"""
    p, a = 2.0, 3.0
    q = p * 1.01
    b = p * a / (q if not m("k10") else p)
    return near(p ** 3 * a ** 3, q ** 3 * b ** 3) and near((q / p) ** 2, 1.0201)


def k11():
    """at one length (D = 1) our law ends at the walls, 1.5 to 6 times farther; l is the longest from D = x on, k =
    1.8 to 15"""
    ks = [x ** 1.5 for x in XS]
    return near(ks[0], 1.837, 1e-3) and near(ks[1], 14.70, 1e-3) and ((6.0 / (6 ** (2 / 3))) > 1) == (not m("k11"))


def chances():
    rnd = random.Random(11)
    n, own1, own2, l2, tops = 150000, 0, 0, 0, [0] * 60
    for _ in range(n):
        t = [rnd.gammavariate(1.5 if not m("k12") else 0.5, 1) for _ in range(4)]
        q = sum(t)
        o, lg = 0.5 / math.sqrt(t[0] / q), 0.5 / math.sqrt(min(t) / q)
        own1, own2, l2 = own1 + (o < 1), own2 + (o < 2), l2 + (lg < 2)
        i = int(math.log(lg) * 20)
        if i < 60:
            tops[i] += 1
    i = max(range(1, 59), key=lambda j: tops[j - 1] + tops[j] + tops[j + 1])
    return own1 / n, own2 / n, l2 / n, math.exp((i + 0.5) / 20)


def k12():
    """852's lowest wave: 44 in 100 lie where our plane out-pushes a pixel's; by the longest reach 62 under 2, best
    at 1.5"""
    a, b, c, d = chances()
    return near(a, 0.436, 0.02) and near(b, 0.894, 0.01) and near(c, 0.617, 0.02) and 1.4 < d < 1.65


def box(ks, n=14):
    """the true chance in a box one grain wide round the plane, plain summing"""
    x = [(i + 0.5) / n / 2 for i in range(n)]
    s = sum((1 + ks[0] * a + ks[1] * b + ks[2] * c + ks[3] * d) ** -6 for a in x for b in x for c in x for d in x)
    return s * (0.5 / n) ** 4 * 120 * math.prod(ks)


def k13():
    """a box one grain wide: the pixel 0.9 to 5 in 100, ours 3 to 7 times less than 852's too; no box ever passes one"""
    r = []
    for x in XS:
        k = kk(x)
        far = [1e-9] + [k / math.sqrt(3)] * 3
        r.append((15 / 32 * k ** 4, box([k / 2] * 4), 120 * math.prod(far) / 16 / box(far)))
    past = 15 / 32 * 1.43 ** 4, box([1.43 / 2] * 4)
    return near(r[0][1], 0.0518, 0.01) and near(r[1][1], 0.0085, 0.01) and near(r[0][2], 7.0, 0.02) \
        and near(r[1][2], 3.04, 0.02) and past[0] > 1.9 and past[1] < (0.12 if not m("k13") else 0.05)


def bitways():
    """(k, walls in l5, own Planck length in grains) for one count on a pixel's face, twelve ways"""
    out = []
    for f in (1, 4, PI, 4 * PI):                                    # a square a pixel wide; two wide; a disc; a ball
        for s in (LN2, 1.0, 2 * LN2):                               # one bit; one unit; two bits
            k = (64 / 7.5 * f / (4 * s)) ** (1 / 6)
            out.append((k, wall(k), math.sqrt(15 / 32) * k * k))
    return out


def k14():
    """one bit on a pixel: twelve honest counts ask walls of 0.45 to 1.33 l5, all under the 1.5 we took; 0.996 is luck"""
    w = bitways()
    walls = [q[1] for q in w]
    own = [q[2] for q in w]
    return near(w[0][0], 1.206, 1e-3) and near(w[0][1], 1.053, 2e-3) and near(w[0][2], 0.996, 1e-3) and len(w) == 12 \
        and near(min(walls), 0.454, 0.01) and near(max(walls), 1.327,
            0.01) and max(walls) < (1.5 if not m("k14") else 1.2) \
        and near(min(own), 0.79, 0.01) and near(max(own), 2.31, 0.01)


def register():
    """the register's own table: row -> what it rests on; and FLOOR-898's ends"""
    with open(D68 + "/FLOOR-898.tsv", encoding="utf-8") as f:
        end = {r["row"]: r["end"] for r in csv.DictReader(f, delimiter="\t")}
    dep = {}
    for line in open(D68 + "/WARPTHEOREM.md", encoding="utf-8"):
        q = re.match(r"^\| [A-Z] \| (\S+) ", line)
        if q and q.group(1) in end and q.group(1) not in dep:
            dep[q.group(1)] = set(line.strip().strip("|").split(" | ")[3].split())
    return end, dep


def lean_on(root, dep, through):
    got, more = {root}, True
    while more:
        new = {r for r, d in dep.items() if d & got and through(r)} - got
        got, more = got | new, bool(new)
    return got - {root}


def k15():
    """eight rows of the large end lean on MB for themselves; the ninth, SETTLEa, only through its small half"""
    end, dep = register()
    big = {r for r in end if end[r] != "small end"}
    eight = lean_on("MB", dep, (lambda r: r in big) if not m("k15") else (lambda r: True)) & big
    nine = lean_on("MB", dep, lambda r: True) & big
    return len(end) == len(dep) == 99 and eight == set("CLOSE E1u I3 B3 B4d E1x E2u E2x".split()) \
        and nine - eight == {"SETTLEa"} and len(big) == 71


def k16():
    """MB's stretch: from ten of our plane's thicknesses to a tenth of l asks 4.7e-31 m; marks of three 3.8e-33; the
    least
    README is 39,600 Planck lengths wide, past the middle's 20 l up to l = 1,980 Planck lengths"""
    # thickness = t1 root(l), l_P = 1, 660 at strength one
    t1 = (8 * PI / 3) ** 0.25
    r = [(q * t1) ** 2 * LP for q in (100, 9)]
    least = math.sqrt(7.12e9 * LN2 / PI)
    weak = (0.1 ** -0.25) ** 2                                      # thickness as strength^-1/4
    return near(r[0], 4.7e-31, 0.01) and near(r[1], 3.8e-33, 0.01) and near(least, 39635, 1e-3) \
        and near(least / 20, 1982, 1e-3) and near(weak, 3.16, 0.01) and least / 20 > (100 if not m("k16") else 1e4)


def k17():
    """a flash could show it nearly one: a hole of the plain law at a tenth of Planck's warmth leaves l under 1.9 of
    them"""
    r = 1 / (4 * PI * (0.1 if not m("k17") else 0.001))
    ten_tev = HB * C / (4 * PI * 1e13 * EV) / 0.42
    return near(r / 0.42, 1.895, 0.01) and near(ten_tev, 3.7e-21, 0.02)


def k18():
    """the walls bend 7 to 112 times over the bulk's Planck scale round every universe of it, ours like the pixel"""
    v = [112 * kk(x) ** 4 for x in (6.0, 1.53)]
    r = [[ours(l, x)["k"] for l in ELLS] for x in XS]
    return near(v[0], 7.31, 0.01) and near(v[1], 112.4, 0.01) and all(p[0] == p[1] for p in r) and (2 * 8 * 7 == 112) \
        and v[0] / 0.01 > (700 if not m("k18") else 1e6)


def k19():
    """within one l of depth lie 86 in 100 of our gravity's wave, within 0.35 l half of it"""
    n, tot, one, half = 200000, 0.0, 0.0, 0.0
    for i in range(n):
        s = (i + 0.5) / n * 20
        w = math.exp(-(2 if not m("k19") else 1) * s)
        tot, one, half = tot + w, one + w * (s < 1), half + w * (s < 0.3466)
    return near(one / tot, 0.8647, 1e-3) and near(half / tot, 0.5, 1e-3)


def k20():
    """a body's README at one length: 810 tonnes, 1.2e-21 m, 13 TeV; our push misses its fit by 5e-123"""
    n = 2.5e28
    M = math.sqrt(HB * C / G) * math.sqrt(n * LN2 / (4 * PI))
    r = 2 * G * M / C ** 2
    T = HB * C / (4 * PI * r) / EV / 1e12
    mis = 5.25e-10 / (3 * C ** 7 / (4 * PI * HB * G ** 2))
    return near(M, 8.08e5 if not m("k20") else 1.6e6, 0.01) and near(r, 1.2e-21, 0.01) and near(T, 13.1,
        0.01) and near(mis, 4.75e-123, 0.01)


def k21():
    """kinds: 2.7e51; 6.8e59 sets on each side of our plane, twice that on both (SLIDE-934 has 5e51; 1.4e60)"""
    v = [PI / 2 * (l / LP) ** 2 for l in ELLS]
    f = 2 if not m("k21") else 1
    return near(v[0], 2.7e51, 0.02) and near(v[1], 6.8e59, 0.01) and near(f * v[0], 5.4e51, 0.02) and near(f * v[1],
        1.35e60, 0.01)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21]


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f())
        bad += not ok
        print(("ok   " if ok else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split()))
    print("%d of %d checks pass" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    global MUT
    left = []
    for f in CHECKS:
        MUT = f.__name__
        try:
            ok = bool(f())
        except Exception:
            ok = False
        if ok:
            left.append(MUT)
    MUT = ""
    print("%d of %d broken copies caught" % (len(CHECKS) - len(left), len(CHECKS)), left or "")
    return len(left)


# ------------------------------------------------------------------ the page
def words():
    t = open(HERE + "/../CHECK-SCALE-932.md", encoding="utf-8").read()
    flat, bad = " ".join(t.replace("*", "").split()), 0
    a, b, c, d = chances()
    w = bitways()
    N = [ours(l, x)["N"] for l in ELLS for x in (6.0, 1.5)]
    top = [ours(l, x)["top"] for l in ELLS for x in (6.0, 1.5)]
    e = lambda v: ("%.1e" % v).replace("e+", "e")
    say = ["%s to %s; at most %s to %s" % tuple(e(v) for v in N), "%s to %s; %s to %s" % tuple(e(v) for v in top),
           "%.0f in 100 of that chance" % (100 * a), "%.0f in 100 lie under 2 pixels" % (100 * c),
           "%.2f to %.2f l5" % (min(q[1] for q in w), max(q[1] for q in w)),
           "%.2f to %.1f grains" % (min(q[2] for q in w), max(q[2] for q in w)), "0.87 pixels", "0.71 pixels",
           "4.7e-31 m", "3.8e-33 m", "39,600", "1.7 to 6.9", "2.7 to 10.7", "k = 1.33", "1.4 and 0.8 grains",
               "86 in 100",
           "1.9 Planck lengths", "7 to 112 times", "2/N³", "k = 1.8 to 15", "3 to 7 times"]
    for s in say:
        if s not in flat:
            bad += 1
            print("NOT on the page:", s)
    print("%d of %d numbers stand on the page as computed" % (len(say) - bad, len(say)))
    n = 0
    for row in t.split("\n"):
        q = re.match(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", row)
        if not q or q.group(1).startswith("M-RULINGS"):
            continue
        src = " ".join(open(HERE + "/../" + q.group(1), encoding="utf-8").read().split())
        for old, new in re.findall(r"«(.*?)» → «(.*?)»", q.group(2)):
            n += 1
            old = " ".join(old.replace("¦", "|").split())
            if src.count(old) > 1:
                bad += 1
                print("quote stands %d times in %s: %s" % (src.count(old), q.group(1), old[:90]))
    lines = t.rstrip("\n").split("\n")
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith("|")]
    last = t.strip().split("**For M, in plain words.**")
    rest = re.findall(r"bulk (?:is|lies|stays) (?:at rest|still|static|quiet|motionless|undisturbed)", t)
    print("%d changes, quotes checked; %d lines; too long: %s; words for M: %d" % (n, len(lines), long or "none",
                                                                                 len(last[-1].split())))
    return bad + len(long) + (len(lines) > 175) + (len(last) != 2) + (len(last[-1].split()) > 150) + len(rest)


LEAN = "/root/sci/bin/lean/lean"
BROKEN = [("    4*p ≤ S := by omega", "    5*p ≤ S := by omega"), ("(h : 4*p = S) :", "(h : 3*p = S) :"),
          ("(wide : H2 ≤ p) : 3*p ≤ S", "(wide : H2 ≤ 2*p) : 3*p ≤ S"),
          ("d34 = 0 ∧ P = S := by omega", "d34 = 0 ∧ P = 2*S := by omega"),
          ("4096 * (p*p * (p*q*(r*s))) ≤ S*S", "4097 * (p*p * (p*q*(r*s))) ≤ S*S"),
          ("p*p*(p + x + y + z) ≤ (p+x)", "2*(p*p*(p + x + y + z)) ≤ (p+x)"), ("(3*6 = 18 ∧ 18*1 = 18)", "(3*6 = 18 ∧ "
              "17*1 = 18)"),
          ("(h : p*a = q*b)", "(h : p*b = q*a)"), ("(same : A*l = B*m)", "(same : A*l ≤ B*m)")]


def lean():
    src = open(HERE + "/CheckScale932.lean", encoding="utf-8").read()

    def go(txt):
        with tempfile.TemporaryDirectory() as d:
            open(d + "/T.lean", "w", encoding="utf-8").write(txt)
            r = subprocess.run([LEAN, d + "/T.lean"], capture_output=True, text=True, timeout=50)
            return r.returncode == 0 and "sorry" not in r.stdout
    ok = go(src)
    print("CheckScale932.lean:", "passes" if ok else "FAILS")
    left = [q[0] for q in BROKEN if q[0] not in src or go(src.replace(q[0], q[1], 1))]
    print("%d of %d broken copies refused" % (len(BROKEN) - len(left), len(BROKEN)), left or "")
    return (not ok) + len(left)


if __name__ == "__main__":
    f = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}.get((sys.argv + [""])[1])
    if f:
        sys.exit(1 if f() else 0)
    for l in ELLS:
        for x in XS:
            print(l, x, {q: "%.3g" % v for q, v in ours(l, x).items()})
    print("chances (own under 1, own under 2, longest under 2, longest best at):", chances())
    for q in bitways():
        print("one count on a pixel's face: k %.3f, walls %.3f l5, own Planck length %.3f grains" % q)
