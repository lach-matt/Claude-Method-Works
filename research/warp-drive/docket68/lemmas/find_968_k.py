#!/usr/bin/env python3
"""find_968_K.py -- item 968, list K: matter, counts and nuclei. Own code; nothing is imported from the record.

Checks c01 to c22. Exact ones use fractions; the nuclear ones fit the 2020 mass table (AME2020, Table I) with three
drops. Numbers marked READ were typed in from the opened papers named beside them. Every check has a broken copy.

python3 find_968_K.py [--selftest | --mutants | --words]
"""
import glob
import itertools
import math
import os
import re
import subprocess
import sys
from fractions import Fraction as F
from functools import lru_cache

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
AME = ROOT + "/extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"
ISO = ROOT + "/tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv"
LEAN = "/root/sci/bin/lean/lean"
MUT = False
OUT = {}                                                     # numbers that the page prints


# ---------------------------------------------------------------- one family, all as left-turning fields
FIELDS = [("quark pair", 3, 2, F(1, 6), F(1, 3), 0), ("up, turned", 3, 1, F(-2, 3), F(-1, 3), 0),
          ("down, turned", 3, 1, F(1, 3), F(-1, 3), 0), ("light pair", 1, 2, F(-1, 2), F(0), 1),
          ("electron, turned", 1, 1, F(1), F(0), -1), ("hand, turned", 1, 1, F(0), F(0), -1)]


def sums(x, hand):
    """the six sums of a light that takes hold of x(heavies, lights), for one family"""
    s = dict.fromkeys(("colour", "weak", "YYx", "Yxx", "xxx", "gravity"), F(0))
    for name, col, weak, y, b, l in FIELDS:
        if name.startswith("hand") and not hand:
            continue
        q, m = F(x(b, l)), col * weak
        s["colour"] += weak * q / 2 if col == 3 else 0
        s["weak"] += F(col) * q / 2 if weak == 2 else 0
        s["YYx"] += m * y * y * q
        s["Yxx"] += m * y * q * q
        s["xxx"] += m * q ** 3
        s["gravity"] += m * q
    return s


def c01():
    """L042: which sums have to close"""
    count = lambda b, l: b - l if not MUT else b + l
    w, n = sums(count, True), sums(count, False)
    ok = not any(w.values()) and [k for k, v in n.items() if v] == ["xxx", "gravity"] and 3 * n["gravity"] == -3
    return ok, "with the hand all six sums are nought; without it only the cube and gravity's, by %s a family" % n["xxx"]


def c02():
    """L040: gravity's own twist breaks the count, in sixes, where there is no hand"""
    turns = 16 // 8                                           # a closed smooth twist has a signature of 16 at the least
    kinds = 3 if not MUT else 0                               # left-turning kinds without a partner
    step = kinds * turns
    left = 3 * sums(lambda b, l: b - l, False)["gravity"]
    return step == 6 and abs(left) * turns == 6, "a least twist of gravity makes or ends %d of the count" % step


def c03():
    """L042: new uncharged kinds"""
    one = [x for x in (F(i, 6) for i in range(-60, 61)) if x == 3 and x ** 3 == 3]
    two = 9 - 4 * F(8, 3)                                     # x + y = 3, xy = 8/3: the number under the root
    three = []
    for a in range(-80, 81):
        for b in range(a, 81):
            c = 3 - a - b
            if c >= b and a ** 3 + b ** 3 + c ** 3 == (3 if not MUT else 9):
                three.append((a, b, c))
    # in sixths: (3 - x)(3 - y)(3 - z) = 8 with the three adding up to 6
    sixths = set()
    for a in [d for d in range(1, 1729) if 1728 % d == 0]:
        for b in [d for d in range(1, 1729) if 1728 % d == 0]:
            if 1728 % (a * b) == 0:
                for s in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
                    v = (s[0] * a, s[1] * b, s[2] * 1728 // (a * b))
                    if sum(v) == 36:
                        sixths.add(tuple(sorted(3 - F(i, 6) for i in v)))
    good = all(sum(v) == 3 and sum(i ** 3 for i in v) == 3 for v in sixths)
    OUT["sixths"] = len(sixths)
    return (not one and two < 0 and sorted(three) == [(-5, 4, 4), (1, 1, 1)] and good and len(sixths) == 4
            and [v for v in sixths if 1 in v] == [(1, 1,
                1)]), "one or two never; three in whole steps %s; in sixths %d" % (
        sorted(three), len(sixths))


def further(n, top):
    """n further whole kinds that add up to 1, and their cubes too, none nought, no two undoing each other"""
    r = []
    for c in itertools.combinations_with_replacement(range(-top, top + 1), n - 1):
        w = 1 - sum(c)
        v = c + (w,)
        if c[-1] <= w <= top and 0 not in v and sum(i ** 3 for i in v) == (1 if not MUT else -5):
            if not any(-i in v for i in v):
                r.append(v)
    return r


def c04():
    """L042: two hands are there, for two of our neutrinos weigh. What may the others be?"""
    three, four = further(3, 60), further(4, 20)
    return three == [] and (-9, -5, 7,
        8) in four, "beside two hands: up to three more, only a third hand and pairs that " \
        "undo each other; with four more the first other way is %s" % (four[-1:],)


def c05():
    """L042: what the depth can pay by its own twist: pairs (cube, gravity) that differ by sixes; like sides pay twice"""
    steps = {(q ** 3, q) for q in range(-9, 10)}
    whole = lambda a, b: (a - b) % 6 == 0
    fits = all(whole(*s) for s in steps) and whole(3, 3)
    like = any(whole(a, b) and (2 * a, 2 * b) == ((3, 3) if not MUT else (4, 4))
               for a in range(-9, 10) for b in range(-9, 10))
    even = any(whole(a, b) and (2 * a, 2 * b) == (2, 2) for a in range(-3, 4) for b in range(-3, 4))
    return fits and not like and even, "three can be paid in whole steps, but not by two like sides; two families could"


def c06():
    """L138: a count left over in steps of n; matter's own steps are even, for spin"""
    bars = [n for n in range(1, 13) if 2 % n != 0]
    least = {n: math.lcm(2, n) for n in range(1, 13)}
    if MUT:
        bars = [n for n in bars if n < 5]
    return bars == list(range(3, 13)) and (least[3], least[4], least[5]) == (6, 4, 10), \
        "steps of 3 and up all bar the decay; by 3, 4, 5 matter changes by %d, %d, %d" % (least[3], least[4], least[5])


ETA = 6.1e-10                                                 # heavies for each grain of old light (recalled)


def c07():
    """L040: the neutrinos' surplus as measured. READ 2610.39579, eqs. 2, 15, 17"""
    each = lambda x: 4 / 11 * (math.pi ** 2 * x + x ** 3) / (12 * 1.2020569)
    a, da = 3 * each(0.017), 3 * each(0.011)
    b, db = 3 * each(0.0033), 3 * each(0.0054)
    if MUT:
        a = 0.0
    OUT.update({"over": a, "over err": da, "in heavies": a / ETA, "in heavies err": da / ETA, "strict": b / ETA})
    return 1.4 < a / da < 1.7 and 1.5e7 < a / ETA < 2.5e7, "neutrinos over: %.4f +- %.4f a grain, %.1e +- %.1e " \
        "times our " \
        "heavies (%.1f sd); with no other extra heat %.0e +- %.0e" % (a, da, a / ETA, da / ETA, a / da, b / ETA,
            db / ETA)


def c08():
    """L040: what known law breaks. READ 1404.3565, p. 1, 4: rate over T^4 8.0e-7, stops at 131.7 GeV"""
    t = 160.0
    grow = 1.66 * math.sqrt(106.75) * t * t / 1.2209e19
    r = 39 / 4 * (8.0e-7 if not MUT else 8.0e-27) * t / grow
    OUT["hot"] = r
    return r > 1e9, "at 160 GeV heavies and lights are each undone %.0e times in one growth of the sky" % r


def c09():
    """L042: READ 2507.02723, eq. 24: strength under 1.1e-25; against gravity between two heavies"""
    g = 6.67430e-11 * 1.66053907e-27 ** 2 / (1.054571817e-34 * 299792458)
    r = (1.1e-25 if not MUT else 1.1e-24) ** 2 / (4 * math.pi) / g
    ge = math.log(2) * 13.8e9 / 1.9e26                        # READ 2505.10440: germanium
    OUT.update({"push": r, "ge": ge})
    return 1.5e-13 < r < 1.75e-13, "%.1e of gravity; of germanium at most %.0e has gone since the start" % (r, ge)


def c10():
    """L040: a kept count against a sky that swells"""
    thin = math.exp(-3 * 60)
    back = math.log(1 / ETA) / (4 if not MUT else 1)
    OUT.update({"thin": thin, "back": back})
    return 1e-79 < thin < 1e-77 and 5 < back < 6, "60 folds thin it to %.0e; a kept count allows some %.1f folds" % (
        thin, back)


# ---------------------------------------------------------------- a(n)
def closes(a, hands, b=F(0)):
    """do light's four sums come to nought with charge = ours + a per family of lights + b per heavy?"""
    s = [F(0)] * 4
    for g in range(3):
        for name, col, weak, y, hv, l in FIELDS:
            if name.startswith("hand") and not hands[g]:
                continue
            q, m = y + b * hv + a[g] * l, col * weak
            s[0] += col * q if weak == 2 else 0
            s[1] += m * q ** 3
            s[2] += m * q
            s[3] += weak * q if col == 3 else 0
    return not any(s)


def c11():
    """L141: every way the sums close with an electron of -1/2, by who has a second hand"""
    grid = [F(i, 4) for i in range(-24, 25)]
    r = {}
    for h in itertools.product((0, 1), repeat=3):
        r[h] = [(m, t) for m in grid for t in grid if closes((F(1, 2) if not MUT else F(0), m, t), h)]
    hf = F(1, 2)
    ok = (sorted(r[0, 0, 0]) == [(-hf, 0), (0, -hf)] and r[1, 0, 1] == [(0, -hf)] and r[1, 1, 0] == [(-hf, 0)]
          and r[1, 0, 0] == [] == r[0, 1, 1] and all(m + t == -hf for m, t in r[1, 1, 1]) and len(r[1, 1, 1]) == 47)
    OUT["row"] = len(r[1, 1, 1])
    return ok, "no hands 2 ways; electron's and tau's hand 1, tau -1/2; all three hands %d on a grid of quarters, " \
        "always adding up to -1/2" % len(r[1, 1, 1])


def marked(q):
    """the sign that charge, spin and heavies make: 2Q + F + B, modulo 2; a piece has F = 1"""
    return (2 * q + 1) % 2 != 0 if not MUT else q != F(-1, 2)


def c12():
    """L044, L140: which pieces of charge q, k to a core, leave a half and are kept by known law alone?"""
    rows = {}
    for d in range(-48, 0):
        q = F(d, 12)
        for k in range(1, 5):
            if (2 * k * q) % 2 == 1:
                rows.setdefault(k, []).append((q, marked(q)))
    one = [q for q, m in rows[1] if m]
    two = [q for q, m in rows[2] if m and q > -1]
    # by brute force: two of -1/4 into anything plain: electrons, neutrinos of the first family, light, opposites
    plain = [(F(-1, 2), 1), (F(1, 2), 1)]
    hit = 0
    for n in range(0, 9):
        for c in itertools.combinations_with_replacement(plain, n):
            hit += sum(x[0] for x in c) == F(-1, 2) and n % 2 == 0
    single = sum(sum(x[0] for x in c) == F(-3, 2) and n % 2 == 1 for n in range(0, 6)
                 for c in itertools.combinations_with_replacement(plain, n))
    return one == [] and two == [F(-3, 4), F(-1, 4)] and hit == 0 and single > 0, \
        "one piece: never kept by known law alone; two: %s; ways out for two quarters %d" % (
            ", ".join(map(str, two)), hit)


# ---------------------------------------------------------------- nuclei
HYD, NEU, ALPHA = 7.28897106, 8.0713181, 28.2957              # MeV
E2, HBARC, AMU = 1.4399645, 197.32698, 931.494
YEAR = 3.15576e7


@lru_cache(None)
def table():
    ex = {}
    for line in open(AME, encoding="utf-8"):
        if line[0] != "#":
            z, n, _, _, m, _, kind = line.rstrip("\n").split("\t")[:7]
            ex[int(z), int(n)] = (float(m) / 1000, kind.strip())
    return ex


def pair(z, n):
    return (np.mod(z, 2) == 0) * 1.0 + (np.mod(n, 2) == 0) - 1


def drop_a(p, z, n, q=1.0, k=1.0):                            # the record's form
    a = z + n
    return (p[0] * a - p[1] * a ** (2 / 3) - q * p[2] * z * (z - 1) / a ** (1 / 3)
            - k * p[3] * (n - z) ** 2 / a / (1 + p[4] * a ** (-1 / 3)) + p[5] * pair(z, n) / np.sqrt(a))


def drop_b(p, z, n, q=1.0, k=1.0):                            # the plainest
    a = z + n
    return (p[0] * a - p[1] * a ** (2 / 3) - q * p[2] * z * (z - 1) / a ** (1 / 3) - k * p[3] * (n - z) ** 2 / a
            + p[4] * pair(z, n) / np.sqrt(a))


def drop_c(p, z, n, q=1.0, k=1.0):                            # READ 1311.1956, eq. 1, its form, fitted anew
    a = z + n
    i = (n - z) / a
    return (p[0] * (1 - k * p[1] * i * i) * a - p[2] * (1 - k * p[3] * i * i) * a ** (2 / 3)
            - p[4] * (1 + k * p[5] * i * i) * a ** (1 / 3) - q * p[6] * z * z / a ** (1 / 3) + q * p[7] * z * z / a
            + p[8] * np.exp(-4.2 * abs(i)) + p[9] * pair(z, n) / np.sqrt(a))


@lru_cache(None)
def fits():
    ex = table()
    keys = [k for k, v in ex.items() if v[1] == "M" and sum(k) >= 16]
    z, n = np.array(keys, float).T
    b = np.array([k[0] * HYD + k[1] * NEU - ex[k][0] for k in keys])
    r = {}
    for name, f, p0 in (("record's", drop_a, [15.7, 17.8, 0.7, 25, 1.4, 11]), ("plainest", drop_b, [15.7, 17.8, 0.7,
        23, 11]),
                        ("print's", drop_c, [15.5, 1.86, 17, 2.29, 3.9, 2.4, 0.71, 0.92, 10, 11])):
        s = least_squares(lambda p, f=f: f(p, z, n) - b, p0)
        r[name] = (f, s.x, float(np.sqrt((s.fun ** 2).mean())), len(keys))
    return r


def bind(w, z, n, q=1.0, k=1.0):
    f, p = fits()[w][:2]
    return f(p, z, n, q, k)


def firm(w, z, n, q=1.0):
    """light's push over twice the skin's hold"""
    p, a = fits()[w][1], z + n
    skin = p[2] * (1 - p[3] * ((n - z) / a) ** 2) if w == "print's" else p[1]
    return q * (p[6] if w == "print's" else p[2]) * z * z / a / (2 * skin)


def steady(w, z, q):
    n = np.arange(int(0.8 * z), int(2.5 * z) + 6, dtype=float)

    def m(d):
        return d * (HYD - NEU - (1 - q)) - bind(w, z + d, n - d, q)
    return n[(m(0) <= m(1)) & (m(0) <= m(-1))]


def alpha_life(w, z, n, q=1.0):
    """log10 of years"""
    e, a = float(ALPHA + 0.75 * (1 - q) + bind(w, z - 2, n - 2, q) - bind(w, z, n, q)), z + n
    if e <= 0:
        return 999.0
    r, turn = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 2 * (z - 2) * E2 * q / e
    if turn <= r:
        return -22.0
    mu, x = 4 * (a - 4) / a * AMU, r / turn
    g = math.sqrt(2 * mu * e) / HBARC * turn * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
    return math.log10(math.log(2) * 2 * r / (math.sqrt(2 * e / mu) * 2.998e23) / YEAR) + 2 * g / math.log(10)


def lasts(w, z, q, bar):
    return any(firm(w, z, n, q) <= bar and alpha_life(w, z, n, q) > 10 for n in steady(w, z, q))


# READ 1908.11458, table 1 (alpha); 1302.7117, table 1 (splitting, there in seconds)
ALPHA_LIVES = {"bismuth 209": 2.04e19, "thorium 232": 1.40e10}
SPLIT_LIVES = {(92, 238): 2.6e23, (94, 240): 1.5e18, (96, 248): 1.3e14, (92, 232): 2.5e21, (92, 234): 4.7e23, (92,
    236): 7.8e23,
               (98, 250): 5.2e11, (100, 252): 4.0e9, (100, 254): 1.9e7, (100, 256): 1.0e4}


def c13():
    """L027: the rule, held against measured lives"""
    r, last = {}, {}
    for w in fits():
        lead = firm(w, 82, 126) if not MUT else firm(w, 92, 146)
        r[w] = [firm(w, z, a - z) / lead for z, a in ((83, 209), (90, 232), (92, 238), (94, 240))]
        last[w] = max(z for z in range(60, 121) if lasts(w, z, 1.0, lead))
    pu = SPLIT_LIVES[94, 240] / YEAR
    OUT.update({"last": last["record's"], "firm": r["record's"], "pu": pu, "firm c": r["print's"]})
    ok = (set(last.values()) == {82} and all(min(v) > 1 for v in r.values()) and min(ALPHA_LIVES.values()) > 1e10
          and pu > 1e10 and SPLIT_LIVES[96, 248] / YEAR < 1e10)
    return ok, "by the rule our own table ends at %d; bismuth, thorium, uranium, plutonium 240 stand at %s of lead's " \
        "push over hold, and live 2.0e19, 1.4e10, 4.5e9 years; plutonium splits after %.1e" % (
            last["record's"], ", ".join("%.2f" % v for v in r["record's"]), pu)


def c14():
    """L027: how strong light may be, by lead's bar, by plutonium's, by alpha decay alone, by three drops"""
    r = {}
    for top in (120, 240, 360):
        for j, name in enumerate(("lead", "plutonium", "alpha")):
            v = []
            for w in fits():
                bar = (firm(w, 82, 126), firm(w, 94, 146), 9.0)[j]
                lo, hi = 0.05, 1.2
                for _ in range(11):
                    q = (lo + hi) / 2
                    lo, hi = (q, hi) if all(lasts(w, z, q, bar) for z in range(top - 3, top + 1)) else (lo, q)
                v.append(lo)
            r[top, name] = (min(v), max(v))
    if MUT:
        r[240, "lead"] = r[240, "plutonium"]
    OUT["light"] = r
    ok = (0.30 < r[240, "lead"][0] < 0.31 and 0.33 < r[240, "lead"][1] < 0.35 and 0.35 <= r[240, "plutonium"][0] < 0.36
          and 0.39 < r[240, "plutonium"][1] < 0.40 and r[240, "alpha"][0] > 0.55 and r[360, "lead"][0] < 0.21)
    return ok, "; ".join("%d by %s %.2f to %.2f" % (t, n, *v) for (t, n), v in r.items())


def c15():
    """L027: what shells change. READ 1311.1956, eqs. 1, 4, 5: log life = -4 Z + 371.2 - 7.5 shell (MeV)"""
    ex = table()

    def shell(z, n):
        a = z + n
        i = (n - z) / a
        return ex[z, n][0] - (7.289034 * z + 8.071431 * n - 0.00001433 * z ** 2.39 - 15.4920 * (1 - 1.8601 * i * i) * a
                              + 16.9707 * (1 - 2.2938 * i * i) * a ** (2 / 3) + 3.8602 * (1 + 2.3764 * i * i)
                                  * a ** (1 / 3)
                              + 0.70978 * z * z / a ** (1 / 3) - 0.9181 * z * z / a - 10 * math.exp(-4.2 * abs(i)))
    k = 7.5 if not MUT else 0.0
    off = [math.log10(t / YEAR) - (-4 * z + 371.2 - k * shell(z, a - z)) for (z, a), t in SPLIT_LIVES.items()]
    rms = math.sqrt(sum(v * v for v in off) / len(off))
    bare = 10 ** (371.2 - 4 * 92)
    per = 7.5 / 4                                             # elements that one MeV of shell is worth
    f = [0.70978 * z * z / a / 2 / 16.9707 / (1 - 2.2938 * ((a - 2 * z) / a) ** 2) for z, a in ((92, 238), (98, 250))]
    one = (f[1] / f[0] - 1) / 6 * per                         # in parts of light's strength
    OUT.update({"rms": rms, "bare": bare, "per": per, "one": one, "lead shell": shell(82, 126)})
    return rms < 2.5 and 0.015 < one < 0.025, "ten measured lives to %.1f powers of ten; uranium without its 1.5 " \
        "MeV of " \
        "shell %.0e years; one MeV is worth %.1f elements, %.0f in 100 of light's strength; lead's shell %.0f MeV" % (
            rms, bare, per, 100 * one, shell(82, 126))


def c16():
    """L067: twice the neutrons, by three drops"""
    iso = {}
    for line in [x.rstrip("\n").split("\t") for x in open(ISO, encoding="utf-8") if x[0] != "#"][1:]:
        iso.setdefault(int(line[0]), []).append((float(line[3] or line[7] or 0), int(line[2])))
    ours = {z: max(v)[1] - z for z, v in iso.items()}
    for z in range(1, 121):
        if z not in ours:
            s = steady("record's", z, 1.0)
            ours[z] = int(s[len(s) // 2])
    r = {}
    for w in fits():
        z, n = np.meshgrid(np.arange(8, 121.0), np.arange(4, 400.0), indexing="ij")
        b = bind(w, z, n)
        held = ((n >= 0.6 * z) & (n <= 2.75 * z + 3) & (b > bind(w, z, n - 1)) & (b > bind(w, z, n - 2))
                & (b > bind(w, z - 1, n)) & (b > bind(w, z - 2, n)))
        good = sum(zz * zz / (zz + nn) <= 92 ** 2 / 238 and alpha_life(w, zz, nn) > 10
                   for zz, nn in zip(z[held], n[held]))
        cost = {}
        for y in range(21, 121):
            m, lo, hi = 2 * ours[y], 0.0, 2.0
            for _ in range(20):
                k = (lo + hi) / 2
                g = [float(bind(w, float(y), float(m - j), 1.0, k)) for j in (0, 1, 2)]
                lo, hi = (k, hi) if g[0] > g[1] and g[0] > g[2] else (lo, k)
            cost[y] = lo
        q = max(NEU - HYD - float(bind(w, float(y), 2.0 * ours[y]) - bind(w, float(y + 1), 2.0 * ours[y] - 1))
                for y in range(8, 121))
        r[w] = (fits()[w][2], int(held[:112].sum()), int(good), min(cost.values()), q)
    if MUT:
        r["plainest"] = (9, 1, 1, 0.1, 90)
    v = list(zip(*r.values()))
    OUT["drops"] = v
    ok = (max(v[0]) < 3.5 and min(v[2]) > 4400 and max(v[2]) < 5400 and 0.74 < min(v[3]) and max(v[3]) < 0.84
          and 31 < min(v[4]) and max(v[4]) < 33.5 and min(v[1]) > 7708 - 2 * 534)
    return ok, "fits to %.1f to %.1f MeV; bound to element 119: %d to %d (READ 2001.05924: 7708 +- 534); lasting " \
        "%d to " \
        "%d; spare neutrons at %.2f to %.2f of our cost; the dearest decay %.1f to %.1f MeV" % (
            min(v[0]), max(v[0]), min(v[1]), max(v[1]), min(v[2]), max(v[2]), min(v[3]), max(v[3]), min(v[4]), max(v[4]))


# ---------------------------------------------------------------- heat, and the light ones
FITS = [("all, 2603.13226", 2.990, 0.070), ("another hand, 2610.39579", 3.058, 0.075), ("oldest light, 2612.35388",
    2.81, 0.12),
        ("ACT and Planck, 2503.14454", 2.86, 0.13), ("with first elements, the same", 2.89, 0.11),
        ("no first elements, 2610.39579", 3.21, 0.18), ("neutrinos may be over, 2610.39579", 3.27, 0.16)]


def most(mu, s):
    """95 in 100, extra heat at nought or above"""
    cdf = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
    d, lo, hi = mu - 3.044, 0.0, 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (cdf((m - d) / s) - cdf(-d / s)) / (1 - cdf(-d / s)) < 0.95 else (lo, m)
    return lo


def c17():
    """L045: the limit from every fit that I opened, all by one rule; READ limits are 0.107, 0.088 to 0.120, 0.286 to
    0.407"""
    r = {n: most(m if not MUT else m + 1, s) for n, m, s in FITS}
    first = r["all, 2603.13226"]
    warm = {k: (v / 7.45) ** 0.25 for k, v in r.items()}
    OUT.update({"heat": r, "warm": (min(warm.values()), max(warm.values()))})
    ok = abs(first - 0.107) < 0.002 and max(r.values()) < 0.51 and max(r.values()) < 2.86
    return ok, "%s; as warm as %.2f to %.2f of us" % ("; ".join("%s %.3f" % v for v in r.items()), *OUT["warm"])


def c18():
    """L149: one thickness for all forces, light at 0.31 or 0.20: the strong force's own scale"""
    over = 1 / 0.118 + 23 / (6 * math.pi) * math.log(173 / 91.19) + 21 / (6 * math.pi) * math.log(1e4 / 173)
    r = [math.exp(-(1 / q - 1 if not MUT else 0) * over * 6 * math.pi / 21) for q in (0.31, 0.20)]
    OUT["strong"] = r
    return r[0] < 1e-10 and r[1] < 1e-19, "falls to %.0e; %.0e of ours: no nuclei as ours" % tuple(r)


def c19():
    """L043: a wave of width w round one spot; the pull thins as 1/w^(d-1) with d open directions"""
    w = np.logspace(-6, 6, 4001)
    floor = {}
    for d in (3, 4, 5, 6):
        e = 1 / w ** 2 - 4 / w ** (d - 2)
        floor[d] = int(np.argmin(e)) not in (0, 4000) and e.min() > -1e6
    if MUT:
        floor[6] = True
    return floor == {3: True, 4: False, 5: False, 6: False}, "only three open directions have a lowest place: %s" % floor


def c20():
    """L041: how many hands of matter a plane holds by the field that makes it"""
    hands = lambda a, b: (np.sign(b) - np.sign(a)) / 2
    one, two = hands(1, 1), hands(-1, 1 if not MUT else -1)
    return one == 0 and two == 1, "one place of rest: none; two of unlike sign: one"


def c21():
    """L155: any tie is 1.5e-9 to some power; a name for the tie, no law"""
    base = 1.5e-9 if not MUT else 1.5e-8                      # the broken copy reads the power off another number
    ok = all(abs((1.5e-9) ** (math.log(t) / math.log(base)) / t - 1) < 1e-9 for t in (1.0, 3e-6, 2e-13, 0.7))
    return ok, "every tie has its own power, whatever sets it"


BROKEN = [("a third hand", "(1 - a - b) * (1 - a - b) * (1 - a - b)\n", "(1 - a - b) * (1 - a - b) * (2 - a - b)\n"),
          ("sides", "k + k ≠ 3", "k + k ≠ 4"), ("steps", "(h : 3 ≤ n)", "(h : 2 ≤ n)"),
          ("who pays", "t = -1 := by omega", "t = 1 := by omega"),
          ("quarters", "hk : k = 1 ∨ k = 2", "hk : k = 1 ∨ k = 4"), ("holes", "(∀ i, i ≤ k → f i < k)", "(∀ i, i ≤ k "
              "→ f i ≤ k)")]


def c22():
    """Lean"""
    path = os.path.join(HERE, "Find968K.lean")
    text = open(path, encoding="utf-8").read()
    run = lambda p: subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
    good = run(path)
    refused = 0
    import tempfile
    for name, a, b in BROKEN:
        assert text.count(a) == 1, name
        p = os.path.join(tempfile.gettempdir(), "Broken968K.lean")
        open(p, "w", encoding="utf-8").write(text.replace(a, b if not MUT else a))
        refused += run(p).returncode != 0
    n = len(re.findall(r"^theorem ", text, re.M))
    OUT["lean"] = (n, refused)
    return good.returncode == 0 and "sorry" not in good.stdout and refused == len(BROKEN), \
        "%d theorems stand; %d of %d broken ones refused" % (n, refused, len(BROKEN))


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22]


def words():
    """the page's own numbers against what is computed here"""
    page = open(os.path.join(os.path.dirname(HERE), "FIND-968-K.md"), encoding="utf-8").read()
    flat = re.sub(r"\s+", " ", page)
    o, bad = OUT, 0
    li, he, dr = o["light"], o["heat"], o["drops"]
    want = [
        "%.3f ± %.3f" % (o["over"], o["over err"]), "2.1e7 ± 1.3e7" if round(o["in heavies"] / 1e6) == 21
        and round(o["in heavies err"] / 1e6) == 13 else "?", "%.0e times" % o["hot"], "%.1e of gravity" % o["push"],
        "%.0e of all germanium" % o["ge"], "%.0e" % o["thin"], "%.1f folds" % o["back"],
        "table ends at %d" % o["last"], "1.02, 1.08, 1.10 and 1.14" if ["%.2f" % v for v in o["firm"]] ==
        ["1.02", "1.08", "1.10", "1.14"] else "?", "%.1e years" % o["pu"],
        "%.2f to %.2f by lead" % li[240, "lead"], "%.2f to %.2f by plutonium" % li[240, "plutonium"],
        "%.2f to %.2f by alpha" % li[240, "alpha"], "%.2f to %.2f; %.2f to %.2f; %.2f to %.2f" % (
            *li[360, "lead"], *li[360, "plutonium"], *li[360, "alpha"]),
        "%.2f to %.2f; %.2f to %.2f; %.2f to %.2f" % (*li[120, "lead"], *li[120, "plutonium"], *li[120, "alpha"]),
        "%.1f powers of ten" % o["rms"], "%.0e years" % o["bare"], "%.1f elements" % o["per"],
        "%.0f in 100 of light" % (100 * o["one"]), "{:,} to {:,}".format(min(dr[2]), max(dr[2])),
        "{:,} to {:,}".format(min(dr[1]), max(dr[1])), "%.2f to %.2f of our cost" % (min(dr[3]), max(dr[3])),
        "%.1f to %.1f MeV" % (min(dr[4]), max(dr[4])), "%.2f to %.2f of our warmth" % o["warm"],
        "%.2f to %.2f kinds" % (min(he.values()), max(he.values())), "%.0e; %.0e" % tuple(o["strong"]),
        "%d theorems" % o["lean"][0], "%d broken" % o["lean"][1]]
    for w in want:
        w = w.replace("e+0", "e").replace("e+", "e").replace("e-0", "e-")
        hit = w in flat
        bad += not hit
        print("%s  %s" % ("ok  " if hit else "MISSING", w))
    lines = page.split("\n")
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith("|")]
    plain = [x for x in lines[:-1] if not x.startswith("|")]
    print("lines", len(lines) - 1, "of them no table", len(plain), "too long", long)
    end = flat.split("**For M, in plain words.**")[-1]
    print("words for M", len(end.split()))
    return bad == 0 and not long and len(plain) <= 110 and len(end.split()) <= 180


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught = 0
        for c in CHECKS:
            MUT = True
            ok, said = c()
            caught += not ok
            print("%s %s  %s" % (c.__name__, "caught" if not ok else "NOT CAUGHT", said[:110]))
        print("%d of %d broken copies caught" % (caught, len(CHECKS)))
        return caught == len(CHECKS)
    good = 0
    for c in CHECKS:
        ok, said = c()
        good += ok
        if "--words" not in sys.argv:
            print("%s %s  %s" % (c.__name__, "ok  " if ok else "FAIL", said))
    print("%d of %d checks pass" % (good, len(CHECKS)))
    return good == len(CHECKS) and ("--words" not in sys.argv or words())


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
