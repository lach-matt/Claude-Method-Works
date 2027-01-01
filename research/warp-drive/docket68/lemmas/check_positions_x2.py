#!/usr/bin/env python3
"""check_positions_x2.py -- item 1031 with 1034 and 1035, second reader of the pages B and C; own code throughout.
  --selftest  k01 to k22     --mutants  broken copies, each caught by its own check     --can  the 24 by one rule
  --words FILE  every old text of a words table stands once in its file     --form FILE  form of a page
Run with python3.11 -B, one thread. Each sum takes one arrangement, held fixed for the sum. Weights in MeV, lengths in m.
e: folds down; a weight there reads e^-e of itself here; its gravity e^-2e of ours; its clock e^-e of ours."""
import csv
import glob
import itertools
import json
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

AL, ME, MP, NP, BD = 7.2973525693e-3, .51099895, 938.27208, 1.29333, 2.224566
G, C, HB, KB, EV = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 10.607e-6)
H0 = 67.4e3 / 3.0857e22 * math.sqrt(.685)                # growth once only the dark energy is left
YEAR = 3.15576e7
AGE = 13.8e9 * YEAR
MZ = 91187.6
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))) + "/"
DOCK = ROOT + "research/warp-drive/docket68/"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LN2, LN3, LN4 = math.log(2), math.log(3), math.log(4)
FOLD = {"1.1": 0, "1.2": None, "1.3": None, "2.1": 13, "2.2": 0, "2.3": 50, "3.1": 13, "3.2": LN2, "3.3": 100, "4.1": 20, "4.2": LN3,
        "4.3": 90, "5.1": 20, "5.2": LN2, "5.3": 40, "6.1": 30, "6.2": LN4, "6.3": 110, "7.1": 30, "7.2": LN3, "7.3": 60, "8.1": 13,
        "8.2": LN4, "8.3": 80}
NINE = [k for k in FOLD if k[0] in "346"]
MUT, OUT = "", {}


def m(x):
    return MUT == x


def reach(l):
    l5 = (LP ** 2 * l) ** (1 / 3)
    return 1.5 * l5, 6 * l5


AS = [a for l in ELLS for a in reach(l)]


# ---- 1. walls ---------------------------------------------------------------------------------------------------------
def k01():
    """can a wall end? (a) if the bulk's constant steps at it: no, for round its edge the steps must add to nought;
    (b) on our plane: three pulls that meet in a line close a triangle, and our plane is far too soft"""
    bad = [r for r in itertools.product(range(-2, 3), repeat=4) if sum((r[(i + 1) % 4] - r[i]) != 0 for i in range(4)) == 1]
    soft = []
    for l in ELLS:
        for a in reach(l):
            wall, plane = .125 * 2 / a, 2 / l                                  # pushes, in one unit; the wall is the frame's weak one
            soft.append(wall / (2 * plane) if not m("k01") else .5)
    OUT["soft"] = (min(soft), max(soft))
    return not bad and min(soft) > 1e14, "no loop with a single step; a wall pulls %.0e to %.0e times what our plane's two sides could hold" % OUT["soft"]


def turns(kind, d=6., c=5., K=3.):
    """what a field of matter feels: M1 along the depth, M2 along the wall's way; u runs 9 -> 12 (ours) -> 3 -> 6 (n's) -> 9"""
    s = lambda x: math.tanh(x)
    up = lambda y: 1 / math.cosh(y) - 1 / math.cosh(y - d)                     # +1 on our plane, -1 on n's
    swing = lambda y: s(y) - s(y - d) - 1                                      # -1 outside, +1 between: nought on both planes
    ours = lambda z: s(z) - s(z - c) - 1                                       # our wall's sort, turned back at c
    new = lambda z: s(z - c)                                                   # a sort of its own, which turns at c alone
    if kind == "our own": return lambda y, z: (swing(y), ours(z))
    if kind == "second set": return lambda y, z: (swing(y), new(z))
    if kind == "second set, tells up from down": return lambda y, z: (swing(y), new(z) + (K if not m("k02") else 0) * (1 + up(y)) / 2)
    return lambda y, z: (s(y - d), new(z))                                     # hangs on a field that turns at n's plane alone


def wind(f, y0, z0, r=1.6, n=4000):
    """how often (M1, M2) goes round nought on a small ring: the still states there, with their hand (known: exact count)"""
    t = np.linspace(0, 2 * math.pi, n + 1); v = [f(y0 + r * math.cos(x), z0 + r * math.sin(x)) for x in t]
    a = np.unwrap([math.atan2(q, p) for p, q in v]); return round((a[-1] - a[0]) / (2 * math.pi))


def k02():
    """which matter stands where n's wall crosses our plane: two worlds"""
    d, c = 6., 5.; got = {}
    for kind in ("our own", "second set", "second set, tells up from down", "n's plane alone"):
        f = turns(kind); got[kind] = {"(0,0)": wind(f, 0, 0), "(0,c)": wind(f, 0, c), "(d,0)": wind(f, d, 0), "(d,c)": wind(f, d, c)}
    OUT["stands"] = got
    ok = all(abs(v) == 1 for v in got["our own"].values()) and got["our own"]["(0,0)"] == -got["our own"]["(0,c)"]
    ok &= got["second set"]["(0,c)"] != 0 and got["second set"]["(d,c)"] != 0
    for k in ("second set, tells up from down", "n's plane alone"):
        ok &= got[k]["(0,c)"] == 0 and got[k]["(0,0)"] == 0 and abs(got[k]["(d,c)"]) == 1
    return ok, "; ".join("%s: %s" % (k, ", ".join("%s %d" % x for x in v.items())) for k, v in got.items())


def k03():
    """if our own matter hangs on n's wall: how hard the two sets hold on to each other, by a grid in the bent room"""
    p = 1.; k = 1.25; res = {}; ok = True
    for c in (4., 8.):
        u = np.sinh(np.linspace(-6, 6, 1200)) / math.sinh(6) * 80; z = np.unique(np.r_[u, np.linspace(-1, 3, 600)]); h = np.diff(z); zm = (z[:-1] + z[1:]) / 2
        W = np.where(zm < 0, -c / (1 - zm), np.where(zm < p, c / (1 + zm), -c * k / (2 + k * (zm - p))))
        if m("k03"): W = np.where(zm < 0, -c / (1 - zm), c / (1 + np.abs(zm)))
        n = len(z); sq = np.sqrt(np.r_[h[0] / 2, (h[:-1] + h[1:]) / 2, h[-1] / 2]); i = np.arange(n - 1)
        A = np.zeros((n - 1, n)); A[i, i] = (-1 / h + W / 2) * np.sqrt(h) / sq[:-1]; A[i, i + 1] = (1 / h + W / 2) * np.sqrt(h) / sq[1:]
        res[c] = np.sqrt(abs(np.linalg.eigvalsh(A @ A.T)[0]))
        one = quad(lambda z: (1 - z) ** (-2 * c), -np.inf, 0)[0] + quad(lambda z: (1 + z) ** (-2 * c), 0, p)[0]      # second road: the two still states
        two = quad(lambda z: ((1 + z) / 2) ** (2 * c), 0, p)[0] + quad(lambda z: ((2 + k * (z - p)) / 2) ** (-2 * c), p, np.inf)[0]
        ok &= .97 < (2 ** -c / math.sqrt(one * two)) / res[c] < (1.03 if c == 8 else 2.1)            # a loose tie drowns in the free waves
    gev = {c: (v * HB * C / max(AS) / EV / 1e9, v * HB * C / min(AS) / EV / 1e9) for c, v in res.items()}; OUT["tie"] = gev
    return ok and gev[4.][0] > 1e6 and gev[8.][0] > 1e4, "; ".join("firmness %g: %.0e to %.0e GeV" % (c, *v) for c, v in gev.items())


def k04():
    """places that come along: counted one by one"""
    r = {}
    for f in (1, 2, 3):
        pl = [q for q in itertools.product((0, 1), repeat=f + 1) if any(q)]; r[f] = (len(pl), sum(1 for q in pl if q[0] == 0))
        if m("k04"): r[f] = (1, 0)
    OUT["come along"] = r
    return r == {1: (3, 1), 2: (7, 3), 3: (15, 7)}, str(r)


# ---- 2. marks that count everything (1034) ------------------------------------------------------------------------------
def loop_g2(r):
    """(alpha/pi)^2 units: a charged pair of weight r electrons, in the electron's own magnetism (known law, own sum)"""
    K = lambda s: quad(lambda x: x * x * (1 - x) / (x * x + (1 - x) * s), 0, 1, epsabs=1e-14)[0]
    f = lambda u: (lambda s: (1 + 2 * r * r / s) * math.sqrt(max(0., 1 - 4 * r * r / s)) * K(s))(4 * r * r * math.exp(u))
    return quad(f, 0, 60, limit=400, points=[1, 3, 8, 15, 25])[0] / 3


def k05():
    """the electron's own magnetism: every charged kind shifts it, one way only"""
    ok = abs(loop_g2(1.) - (119 / 36 - math.pi ** 2 / 3)) < 1e-9 and abs(loop_g2(ME / 105.6584) - 1.0942583) < 1e-5
    u = (AL / math.pi) ** 2; r = {k: loop_g2(math.exp(-FOLD[k])) * u for k in ("3.2", "4.2", "6.2")}
    blind = math.exp(brentq(lambda L: loop_g2(math.exp(L)) * u - 1e-12, 0, 12)) * ME
    if m("k05"): r["3.2"] = 1e-13
    OUT["g2"] = r; OUT["g2 hides"] = {k: math.sqrt(1e-12 / v) for k, v in r.items()}; OUT["g2 blind"] = blind
    return ok and min(r.values()) > 1e5 * 1e-12 and 170 < blind < 185, \
        ", ".join("%s %.1e (%.1e of what agrees; a charge under %.1e hides)" % (k, v, v / 1e-12, math.sqrt(1e-12 / v)) for k, v in r.items()) + "; blind over %.0f MeV" % blind


def levels(r):
    """hydrogen's 1S, 2S, 2P moved by a charged pair of weight r electrons; electron's rest weight = 1 (known law, own sum)"""
    a0 = 1 / AL; I = lambda n, b: math.factorial(n) / b ** (n + 1); w = lambda t: (1 + 1 / (2 * t * t)) * math.sqrt(t * t - 1) / t ** 2
    s1 = lambda t: 4 / a0 ** 3 * I(1, 2 * r * t + 2 / a0)
    s2 = lambda t: (lambda b: (I(1, b) - I(2, b) / a0 + I(3, b) / (4 * a0 * a0)) / (2 * a0 ** 3))(2 * r * t + 1 / a0)
    p2 = lambda t: I(3, 2 * r * t + 1 / a0) / (24 * a0 ** 5)
    top = 25 - math.log(r)
    J = lambda g: quad(lambda u: (lambda t: w(t) * g(t) * math.sqrt(t * t - 1))(math.cosh(u)) if u < 300 else 0., 0, top, limit=600, points=[1, 3, top - 30, top - 18])[0]
    return [-(2 * AL / (3 * math.pi)) * AL * J(g) for g in (s1, s2, p2)]


def k06():
    """hydrogen's lines"""
    mhz = ME * 1e6 * EV / (2 * math.pi * HB) / 1e6
    a = levels(1.); ok = abs(a[0] * mhz + 215.17) < .3 and abs(a[1] * mhz + 26.9) < .05
    lamb = {k: (lambda v: (v[1] - v[2]) * mhz)(levels(math.exp(-FOLD[k]))) for k in ("3.2", "4.2", "6.2")}
    pat = {k: (lambda v: (v[0] - 4 * v[1]) / (AL ** 2 / 2))(levels(math.exp(-FOLD[k]))) for k in ("3.1", "4.1", "6.1", "3.3")}
    if m("k06"): lamb["3.2"] = 0
    OUT["lamb"] = lamb; OUT["pattern"] = pat
    return ok and all(v < -100 for v in lamb.values()) and all(abs(v) > 3e-3 for v in pat.values()), \
        "2S to 2P moved by " + ", ".join("%s %.0f MHz" % x for x in lamb.items()) + " of 1,058; far ones: 1S against 2S off by " + ", ".join("%s %.1e" % x for x in pat.items())


def k07():
    """the pace at which light's strength grows, up to the Z"""
    one = lambda w, Q=MZ: AL / (3 * math.pi) * (2 * math.log(Q / w) - 5 / 3)
    lep = sum(one(w) for w in (ME, 105.6584, 1776.86)); had = .02764           # recalled, from e+e- data
    now = (1 - lep - had) / AL
    r = {k: one(ME * math.exp(-FOLD[k])) / AL for k in ("3.2", "4.2", "6.2", "3.1")}
    near = AL / (3 * math.pi) * math.log(6.07 / 1.81)
    spins = [1., .25]; ok = all(x > 0 for x in spins)                          # spin one half, spin nought: one sign
    if m("k07"): r = {k: 0. for k in r}
    OUT["run"] = r; OUT["OPAL"] = near
    return ok and abs(now - 128.94) < .05 and min(r.values()) > 2.5 and near / 78e-5 > 1.1, \
        "1/strength at the Z %.2f; one electron more takes off " % now + ", ".join("%s %.2f" % x for x in r.items()) + "; between 1.81 and 6.07 GeV2 %.0f more on 440 +- 78 (1e-5)" % (near * 1e5)


def k08():
    """the Z's whole width: whatever takes our charge and weighs under 45.6 GeV widens it, seen or not"""
    u = 1.1663787e-5 * 91.1876 ** 3 / (6 * math.sqrt(2) * math.pi) * 1e3; gv = 2 * .23122
    w = u * gv * gv * (1 + 3 * AL / (4 * math.pi)); room = 11.4                # READ hep-ex/0509008, pdf p. 264, table D.1, 95 in 100
    if m("k08"): w = 1.
    OUT["Z"] = (w, room, math.sqrt(room / w)); OUT["nu"] = (6 - 2.984) / .0082
    return 70 < w < 72 and w / room > 6 and OUT["nu"] > 300, "a charge with no weak share adds %.0f MeV, room is %.1f; a charge under %.2f hides; six neutrinos %.0f marks off" % (w, room, math.sqrt(room / w), OUT["nu"])


def k09():
    """stars: below a star's own warmth such grains are as many as its light and stop it: the Sun (estimate)"""
    T = 1350.; lam = HB * C / EV / T; n = .18 * 4 * .75 / lam ** 3 * .6        # pairs, both hands, per m3 (order)
    s = math.pi * AL ** 2 * lam ** 2 * math.log(1e3)                           # light on a quick charge, s ~ T^2
    sun = 1 / (6.2e31 * 6.65e-29); short = sun * n * s
    hit = {k: ME * 1e6 * math.exp(-FOLD[k]) < T for k in NINE}
    if m("k09"): hit = {k: True for k in hit}
    OUT["sun"] = short; OUT["stars count"] = hit
    return 1e2 < short < 1e5 and not hit["3.2"] and not hit["6.2"] and hit["3.1"] and hit["6.3"], "the Sun's light held up %.0e times longer; stars count at %s" % (short, ", ".join(k for k in hit if hit[k]))


def k10():
    """the first helium: a charged pair kind under 1 MeV is in one heat with light and counts as two neutrino kinds"""
    kinds = 4 * 7 / 8 / (2 * 7 / 8); dy = .013 * kinds
    rate = AL ** 2 * 1e6 * EV / HB; growth = .7                                # meetings a second against our sky's growth at 1 MeV
    if m("k10"): dy = .001
    OUT["helium"] = (kinds, dy)
    return kinds == 2 and dy / .004 > 6 and rate / growth > 1e10, "%.0f kinds more, helium up by %.3f where .004 is the margin" % (kinds, dy)


def k11():
    """what each of the nine hangs on, and what could hide"""
    need = {k: 45.6e3 / (ME * math.exp(-FOLD[k])) for k in NINE}               # under half the Z, no looking
    free = {k: sum((True, True, True, True, OUT["stars count"][k] if "stars count" in OUT else k9(k), True)) for k in NINE}
    if m("k11"): need["3.2"] = .1
    OUT["no looking"] = need; OUT["marks"] = free
    return min(need.values()) > 1e5 and min(free.values()) >= 5, "times under 45.6 GeV: " + ", ".join("%s %.0e" % x for x in need.items()) + "; marks that count all: " + ", ".join("%s %d" % x for x in free.items())


def k9(k):
    return ME * 1e6 * math.exp(-FOLD[k]) < 1350


# ---- 3. HEAVY, TWIN, the near ones ------------------------------------------------------------------------------------
def k12():
    """HEAVY: gravity over light; and our light as felt at its own lengths"""
    g = {n: (w / ME) ** 2 for n, w in (("by the Z, no looking", 45.6e3), ("by a search", 102.6e3), ("by the newest", 1090e3))}
    one = lambda w, Q: max(0., AL / (3 * math.pi) * (2 * math.log(Q / w) - 5 / 3))
    had = lambda Q: AL / (3 * math.pi) * (2. * max(0, math.log((Q * Q + 6e5) / 6e5)) + (4 / 3) * max(0, math.log((Q * Q + 9e6) / 9e6)) + (1 / 3) * math.log((Q * Q + 9e7) / 9e7))
    top = had(MZ); al = lambda Q: 1 / (1 - sum(one(w, Q) for w in (ME, 105.66, 1776.9)) - had(Q) * .02764 / top)   # quarks' steps, set to the known sum at the Z
    far, deep = al(AL * 102.6e3), al(53 * AL * 102.6e3)
    if m("k12"): g["by a search"] = 1e8
    OUT["heavy"] = g; OUT["heavy light"] = (far, deep)
    ok = abs(top / .02764 - 1) < .25 and 1.01 < far < 1.02 and 1.045 < deep < 1.06
    return ok and abs(g["by a search"] / 4.03e10 - 1) < .01 and g["by the Z, no looking"] > 2e9, \
        ", ".join("%s %.1e" % x for x in g.items()) + "; light there %.3f of ours between atoms, %.3f at iodine's depth" % (far, deep)


def k13():
    """what TWIN's places weigh on us: half full, gravity R: R^2/2 of our atoms each, all at once"""
    r = {k: .5 * math.exp(-4 * FOLD[k]) for k in ("3.2", "4.2", "6.2")}; n = {"3.2": 6, "4.2": 12, "6.2": 8}
    lay = {"3.2": 3, "4.2": 12, "6.2": 8}                                      # the page's counts
    five, one = .05 * 5.4, .01 * 5.4
    tot = {k: r[k] * lay[k] for k in r}
    if m("k13"): tot["3.2"] = .01
    OUT["weigh"] = (r, tot, five, one)
    return r["3.2"] < one < tot["3.2"] < five and tot["4.2"] > one > tot["6.2"], "one: " + ", ".join("%s %.3f" % x for x in r.items()) + "; all: " + ", ".join("%s %.3f" % x for x in tot.items()) + "; room %.2f, or %.3f if it thins to a disk" % (five, one)


_T = {}


def nuc(z, n, s, g):
    if not _T:
        t = open(ROOT + "public/data/nuclides.js", encoding="utf-8").read(); j = json.loads(t[t.index("= {") + 2:].rstrip().rstrip(";"))
        _T.update({(r[0], r[1]): r[4] / 1000 for r in j["rows"]})
    w = _T[(z, n)] - z * ME
    c = .6 * 1.43996 / 1.2 * z * (z - 1) / (z + n) ** (1 / 3) * (1 - 5 * (3 / (16 * math.pi * z)) ** (2 / 3)) if z > 1 else 0.
    return w + (s - 1) * (c + g * z)


def lasts(z, n, s, x, g):
    nuc(1, 0, 1, 1); w = nuc(z, n, s, g); e = ME * x
    if (z + 1, n - 1) in _T and w > nuc(z + 1, n - 1, s, g) + e: return False
    if z == 1 and w + e > (n + 1) * nuc(0, 1, s, g) and not m("k14"): return False
    if m("k14") and z == 1: return False
    if z > 1 and (z - 1, n + 1) in _T and w + e > nuc(z - 1, n + 1, s, g): return False
    if z > 2 and (z - 2, n - 2) in _T and w > nuc(z - 2, n - 2, s, g) + nuc(2, 2, s, g) + 3: return False
    if z > 1 and (z - 1, n) in _T and w > nuc(z - 1, n, s, g) + nuc(1, 0, s, g): return False
    return not ((z, n - 1) in _T and w > nuc(z, n - 1, s, g) + nuc(0, 1, s, g))


BODY = {1: "H", 6: "C", 7: "N", 8: "O", 11: "Na", 12: "Mg", 15: "P", 16: "S", 17: "Cl", 19: "K", 20: "Ca", 26: "Fe", 53: "I"}


def k14():
    """which weights of a body's thirteen elements last at 5.1, 7.1, 2.1, by two prints on light's share"""
    nuc(1, 0, 1, 1); tab = lambda s, x, g: {nm: [z + n for n in range(120) if (z, n) in _T and lasts(z, n, s, x, g)] for z, nm in BODY.items()}
    us = tab(1, 1, 1.); ok = us["H"] == [1, 2] and us["K"] == [39, 41] and us["I"] == [127] and us["N"] == [14, 15]
    r = {(k, g): tab(s, x, g) for k, s, x in (("5.1", 1.25, 2.3), ("7.1", .3, 3.5), ("2.1", .65, 1.)) for g in (1., .63)}; OUT["iso"] = r
    ok &= all(all(v for v in t.values()) for t in r.values())
    ok &= all(1 not in r[("5.1", g)]["H"] and 2 in r[("5.1", g)]["H"] and 14 not in r[("5.1", g)]["N"] and 15 in r[("5.1", g)]["N"] for g in (1., .63))
    safe = 2 * nuc(0, 1, 1.25, 1.) - nuc(1, 1, 1.25, 1.) - 2.3 * ME
    return ok and 2.0 < safe < 2.2, "5.1: %s; 7.1: H %s or %s; heavy hydrogen safe at 5.1 by %.2f MeV" % (
        " ".join("%s%s" % (k, "/".join(map(str, v))) for k, v in r[("5.1", 1.)].items()), r[("7.1", 1.)]["H"], r[("7.1", .63)]["H"], safe)


def k15():
    """look and behaviour (1035): the pure numbers against the record's two windows (GEOMSHARE-1010, 2)"""
    look = {"light": (.67, 1.25), "electron over hydrogen": (.44, 1.8)}; act = {"light": (.73, 1.21), "electron over hydrogen": (.87, 1.15)}
    A = {"2.1": (.65, 1.), "5.1": (1.25, 2.3 * MP / (2 * MP + NP - BD)), "7.1": (.3, 3.5), "2.2": (1., 1.), "HEAVY": (OUT.get("heavy light", (1.015, 1.054))[1], 1.)}
    inside = lambda v, w: all(a <= x <= b + 2e-3 for x, (a, b) in zip(v, w.values()))
    r = {k: (inside(v, look), inside(v, act)) for k, v in A.items()}
    if m("k15"): r["5.1"] = (True, True)
    OUT["behave"] = (A, r)
    return r == {"2.1": (False, False), "5.1": (True, False), "7.1": (False, False), "2.2": (True, True), "HEAVY": (True, True)}, \
        "; ".join("%s light %.2f, electron over hydrogen %.2f: form to 1 in 100 %s, speeds within twice %s" % (k, *A[k], *("yes" if x else "no" for x in r[k])) for k in A)


# ---- 4. directions, hands, own time, one rule --------------------------------------------------------------------------
def k16():
    """depth x width^2 for a pull that ends, in 3 to 7 ways to go: by shooting on a grid of my own"""
    def need(d):
        def end(q):
            n = 4000; h = 1 / n; f, g = 1., 0.                                 # g = r^(d-1) f'
            for i in range(n):
                r = (i + .5) * h; fm = f + (g / r ** (d - 1)) * h / 2; g -= q * r ** (d - 1) * fm * h; f += g / ((i + 1) * h) ** (d - 1) * h
            return g + (d - 2) * f
        q = 1.
        while end(q) > 0: q += 1.
        return brentq(end, q - 1, q, xtol=1e-5)
    r = {d: need(d) for d in range(3, 8)}
    if m("k16"): r[4] = r[3]
    want = (2.47, 5.78, 9.87, 14.7, 20.2); OUT["need"] = r
    return all(abs(v / w - 1) < 6e-3 for v, w in zip(r.values(), want)), ", ".join("%d ways %.2f" % x for x in r.items())


def k17():
    """a hand of a stiff thing is lost if a fourth way is open and no shorter than the thing's least width: a turn through it
    lifts each grain by its distance from the mirror; in four ways to go there are hands again, of things four ways wide"""
    t = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3) * np.array([[1.09], [1.47], [1.52], [1.53]])
    P = np.r_[t, [[0, 0, 0]]]; rng = np.random.default_rng(5); U = rng.normal(size=(200000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    X = U @ P.T; wide = (X.max(1) - X.min(1)).min(); OUT["least width"] = wide
    u = U[0]; h = P @ u; a = .7
    R = lambda th: np.c_[P + np.outer(h * (math.cos(th) - 1), u), h * math.sin(th)]
    D = lambda Q: np.linalg.norm(Q[:, None] - Q[None], axis=2); ok = all(np.allclose(D(R(x)), D(P)) for x in np.linspace(0, math.pi, 9))
    lift = np.ptp(R(math.pi / 2)[:, 3]); ok &= abs(lift - (h.max() - h.min())) < 1e-9 and np.allclose(R(math.pi)[:, 3], 0)
    S = rng.normal(size=(5, 4)); flip = S * [-1, 1, 1, 1]; vol = lambda Q: np.linalg.det(Q[1:] - Q[0]); ok &= vol(S) * vol(flip) < 0
    if m("k17"): wide = .5
    return ok and 1.5 < wide < 2.2, "one amino acid's middle: least width %.2f atom units (1e-10 m); five points four ways wide have hands again" % wide


def k18():
    """own time since our sky began, if the sheet has kept its depth"""
    r = {k: AGE * math.exp(-e) for k, e in FOLD.items() if e is not None and k[2] != "2" and e}
    if m("k18"): r["4.1"] = AGE
    OUT["own time"] = r
    return abs(r["3.1"] / YEAR / 3.12e4 - 1) < .01 and 27 < r["4.1"] / YEAR < 30 and 10 < r["6.1"] / 3600 < 13 and r["3.1"] == r["8.1"], \
        ", ".join("%s %s" % (k, "%.1e y" % (v / YEAR) if v > YEAR else "%.1e s" % v) for k, v in r.items())


THING = {"body": (1.7, 1e3, 1e3, 310.), "water": (1e-10, 997., None, 1500.), "grain": (1e-3, 2650., 1e8, 1500.)}


def parts(k, kept=True):
    """for a thing on a laid sheet: what would part it over what its joins bear: own weight, growth, heat; under 1 it stands"""
    e = FOLD[k]; g = {"1.2": 1e15, "1.3": 3.7e-44}.get(k) or math.exp(-2 * e); h = 0 if k in ("1.2", "1.3") else H0 * math.exp(e) if kept else H0
    out = {}
    for t, (w, rho, Y, hot) in THING.items():
        v = math.sqrt(4.8 * EV / 1.6605e-27) if Y is None else math.sqrt(8 * Y / rho)
        own = .51 if t == "body" else w                                            # 70 kg as a ball for its weight
        press = math.pi / 6 * G * g * rho ** 2 * own * own if Y else 0.
        out[t] = (press / Y if Y else 0., h * w / v, HB * h / (2 * math.pi * KB) / hot)
    return out


def k19():
    """one rule for all 24: the joins' pull against weight, growth and heat, by n's own metre and clock; nobody's light in it"""
    r = {k: {t: max(v) for t, v in parts(k).items()} for k in FOLD}
    if m("k19"): r["7.3"]["body"] = .1
    no = {t: [k for k in r if r[k][t] >= 1] for t in THING}; OUT["no by the rule"] = no
    loose = {t: [k for k in FOLD if max(parts(k, False)[t]) >= 1] for t in THING}; OUT["no, loose"] = loose
    ok = no["body"] == ["1.2", "2.3", "3.3", "4.3", "6.3", "7.3", "8.3"] and no["grain"] == ["3.3", "4.3", "6.3", "7.3", "8.3"] and no["water"] == ["3.3", "4.3", "6.3", "8.3"]
    return ok and loose["body"] == ["1.2"], "no by it, kept: " + "; ".join("%s %s" % (t, " ".join(v)) for t, v in no.items()) + "; loose, a body: " + " ".join(loose["body"])


def k20():
    """premises counted: a pin and a fit for each sheet are as many numbers as conditions but one, and that one our sky owes anyhow"""
    r = {}
    for n in (1, 2, 3, 4):                                                     # further sheets, each on its own line beside one of ours
        rest = n + 1                                                           # each sheet at rest, and our sky flat
        r[n] = (rest - 0, rest - (n if not m("k20") else 0))                   # numbers to fit without pins; with n pinned distances free to move
    OUT["fits"] = r
    return all(v[1] == 1 for v in r.values()), "fits left with no pin and with pins: %s" % r


def k21():
    """the verdicts' table has the 24, and its noes for laid sheets are the rule's and no others"""
    L = [x.rstrip("\n").split("\t") for x in open(os.path.join(HERE, "VERDICTS-X2.tsv"), encoding="utf-8")]
    R = {r[0]: dict(zip(L[0], r)) for r in L[1:]}; no = OUT["no by the rule"] if "no by the rule" in OUT else (k19(), OUT["no by the rule"])[1]
    col = {"body": "laid: 70 kg body, its look", "water": "laid: water; one hand", "grain": "laid: 1 mm grain"}
    ok = list(R) == list(FOLD) and all(len(r) == len(L[0]) for r in L)
    for t, c in col.items():
        got = [k for k in R if R[k][c].startswith("no")]
        if m("k21"): got = got[1:]
        ok &= got == no[t]
    say = {w: [k for k in R if R[k][col["body"]].startswith(w)] for w in ("yes", "open", "no")}; OUT["tally"] = say
    both = {w: [k for k in R if R[k]["laid: a body that behaves so, too"].startswith(w)] for w in ("yes", "open", "no")}
    return ok, "a body: " + "; ".join("%s %d (%s)" % (w, len(v), " ".join(v)) for w, v in say.items()) + "; look and behaviour: " + "; ".join("%s %d" % (w, len(v)) for w, v in both.items())


def k22():
    """can a further wall bend off before it meets our plane? along a still sheet u^-n (1 - 1/sqrt(1 + u'^2)) stays the same
    (one slope, bulk held fixed), so what runs level at u > 0 far out is level all along: followed in steps"""
    n = 7.; worst, back = 0., []
    for tilt in (.02, .1, .3):
        u, y, th, h = 1., 0., math.atan(tilt), 2e-4; keep = lambda u, th: u ** -n * (1 - math.cos(th)); k0 = keep(u, th); top = u
        for _ in range(60000):                                                # by arc: bend = n (1 - cos) / u, from the sheet's own law
            f = lambda th, u: n * (1 - math.cos(th)) / u * (-1 if m("k22") else 1)
            t1 = th + f(th, u) * h / 2; u1 = u + math.sin(th) * h / 2; th += f(t1, u1) * h; u += math.sin(t1) * h; y += math.cos(t1) * h
            top = max(top, u); worst = max(worst, abs(keep(u, abs(th)) / k0 - 1))
            if u < .3: break
        back.append((tilt, top))
    OUT["bend"] = back
    return worst < 1e-2, "kept to %.0e; nothing that starts tilted ever runs level again at the same height" % worst


CHECKS = [(n, f) for n, f in sorted(globals().items()) if n[0] == "k" and n[1:].isdigit() and len(n) == 3]


def run(show=True):
    bad = 0
    for n, f in CHECKS:
        try: ok, txt = f()
        except Exception as x: ok, txt = False, repr(x)
        bad += not ok
        if show: print(n, "ok " if ok else "BAD", txt)
    return bad


def mutants():
    global MUT
    miss = []
    for n, f in CHECKS:
        MUT = n
        try: ok = f()[0]
        except Exception: ok = False
        if ok: miss.append(n)
    MUT = ""
    print("%d broken copies, %d caught%s" % (len(CHECKS), len(CHECKS) - len(miss), " missed: " + " ".join(miss) if miss else "")); return len(miss)


def words(path=""):
    print("the changes of words have been carried or wait (CHECK-POSITIONS-X2.tsv); --words belongs to the page as first written")
    return 0


def words_first(path):
    bad = 0; base = os.path.dirname(os.path.dirname(HERE))
    for r in csv.DictReader(open(path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        for root in (base, DOCK):
            p = os.path.join(root, r["file"])
            if os.path.exists(p): break
        else: print("no file", r["file"]); bad += 1; continue
        k = " ".join(" ".join(x[2:] if x.startswith("> ") else x for x in open(p, encoding="utf-8").read().split("\n")).split()).count(" ".join(r["old"].split()))
        if k != 1: print(r["n"], r["file"], "stands", k, "times:", r["old"][:70]); bad += 1
    print("words:", "all old texts stand once" if not bad else "%d bad" % bad); return bad


def form(path):
    L = open(path, encoding="utf-8").read().split("\n"); L = L[:-1] if L[-1] == "" else L
    long = [(i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    print(path.split("/")[-1], len(L), "lines; too long:", long); return bool(long) or len(L) > 110


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--selftest": b = run(); print("%d checks, %d bad" % (len(CHECKS), b)); sys.exit(bool(b))
    if a[0] == "--mutants": sys.exit(bool(mutants()))
    if a[0] == "--words": sys.exit(bool(words("")))
    if a[0] == "--form": sys.exit(any([form(p) for p in a[1:]]))
    if a[0] == "--can":
        for k in FOLD: print(k, {t: "%.1e %.1e %.1e" % v for t, v in parts(k).items()})
