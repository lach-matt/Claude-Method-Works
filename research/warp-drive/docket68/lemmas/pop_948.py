#!/usr/bin/env python3
"""POP-948: what may lie around us, over all values a universe may have (item 948).  Own code; nothing imported from the
record.  The rulers, ranges and ways of spreading were fixed in PRE-948.txt (sha256 c204aea3...) before any run.
exact:    p01, p02, p03, p05's law, p06, p07's law, p13, p15, p16
computed: p04, p05, p07 to p12, p14, p17 to p20
READ (record): l = 0.667 nm; 10.607 um; walls 1.5 to 6 l5 (SIGMA-638 by CELLS-872); 7.45 kinds, 0.107 (MANY-941);
          matter 5.36 all, 0.10 to 0.26 if it cools (CHECK-WEIGHT-853 by HOWMUCH-943); push off by 8e-72; 2e-63, foot at
          82; 73 l (BULKMAP-845); dark energy off 1e10; 2e2 times by a plane one l off, leaks not turned
          (CHECK-MANY-941); edges of
          gravity (EDGES-845); r (SHARE-873); bump 14 of the tight atom (MANY-941); stars from 1e-5 (EDGES-845)
Each sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --json FILE | --lint PAGE | --lean FILE | --quotes PAGE
"""
import csv
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gammaln

HERE = os.path.dirname(os.path.abspath(__file__))
C, HB, LP, G = 299792458.0, 1.054571817e-34, 1.616255e-35, 6.6743e-11
ELL, WALL, RR = (0.667e-9, 10.607e-6), (1.5, 6.0), (8.49e-18, 2.135e-16)
KINDS, MOST = 3.044 + (8 / 7) * (11 / 4) ** (4 / 3), 0.107        # a sky like ours, in kinds; the most that hides
DARK, COOLS = 5.36, (0.10, 0.26)
MISS, FOOT = (8e-72, 2e-63), (82.0, 73.0)                          # how far our own push is over its fit
# dark energy spoiled by a plane one l off, leaks not turned
BILL = (1e10, 2e2)
EDGE = ((-71.0, 16.0), (-62.4, 19.0))                              # powers of ten in gravity, smallest; largest l
T0, AGE, ALPHA = 2.7255, 13.8e9, 1 / 137.036
SHARE = MOST / KINDS                                               # 1/69.6: all others' warmth over ours at most
PAIR = lambda q, f="%.2g": "; ".join(f % x for x in q)
GAMMA = 0.5772156649015329


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------------------------------------ one universe, any values
def here(own, R, power=2):
    """what weighs own (a metre of its own, over ours) weighs here"""
    return own * R ** power


def p01(bad=False):
    """R^2 for all that weighs: a grain by its rest weight, a grain of light, a push; counted two ways"""
    out = []
    for R in (1e-6, .12, .5, 3.):
        n = 1 / math.sqrt(R)                                       # its Planck length read here is sqrt R of ours, its
        room = n ** 3 if not bad else 1.0                          # metre (its atoms' width) 1/sqrt R of ours
        for own in (1.0, 7.0):
            grain = own * math.sqrt(R) / room                      # any energy of its own counts sqrt R here
            out.append(near(grain, here(own, R)))
    law = here(2.0, .12) + here(-2.0, .12) == 0                    # a push has a sign, and keeps it
    return all(out) and law, dict(most_twin=math.sqrt(SHARE), warm=SHARE ** .25)


def deep(R):
    """how many reaches down gravity is R of ours"""
    return .5 * math.log(1 / R)


def allowed(R, T=1.0, F=1.0, miss=None, kinds=1.0, cools=True, i=1, turned=False):
    """may one universe with these values lie beside us for good, by weight?  (the first law it breaks, or 'yes')"""
    if here(kinds * T ** 4, R) > SHARE * (1 + 1e-9):
        return "warmth"
    if here(F, R) > (COOLS[1] if cools else DARK):
        return "matter"
    if miss is not None and here(abs(miss), R) > MISS[i]:
        return "push"
    if not turned and R < 1 and BILL[i] * (R * math.exp(2)) ** 2 > 1:
        return "unrest"
    return "yes"


# ------------------------------------------------------------------------------------------ crowds
def grid(s, p, K=9):
    """sum of (depth factor)^p over an even grid, s reaches a step, four ways, us left out: the factor is 1 over
    1 + the sum of (e^(steps s) - 1), one term for each way (Q2, CHECK-NEXT-948.md)"""
    e = np.exp(s * np.abs(np.arange(-K, K + 1))) - 1
    two = (e[:, None] + e[None, :]).ravel()
    return float(((1 + two[:, None] + two[None, :]) ** -float(p)).sum()) - 1


def p02(bad=False):
    """A: twins by their own measure, evenly down the depth, both sides, four ways: the sums end; the step; who
    carries"""
    pw = 4 if not bad else 0
    row = lambda d, n=4000: sum(math.exp(-pw * d * k) for k in range(1, n))
    q1 = SHARE / (1 + SHARE)
    one = -math.log(q1) / 4
    two = -math.log((SHARE / 2) / (1 + SHARE / 2)) / 4
    # Q2: in the shape the four ways add, they don't multiply
    four = brentq(lambda s: grid(s, 4) - SHARE, 1, 3)
    q4 = math.exp(-4 * four)
    first = 8 * q4 / SHARE
    ok = near(row(one), SHARE, 1e-6) and near(2 * row(two), SHARE, 1e-6) and near(grid(four, pw), SHARE, 1e-6)
    ok &= 1.05 < one < 1.08 and 1.65 < four < 1.68 and .71 < first < .74
    return ok, dict(one=one, two=two, four=four, R1=math.exp(-2 * one), R4=math.exp(-2 * four), eight=first,
                    lead=1 - q1, w1=math.exp(-4 * one), atoms=SHARE / DARK,
                    fuller=DARK / SHARE, helium=.246 / (.013 * MOST))


def p03(bad=False):
    """B: one heat for all, as warm as the next read from here: the sum has no end"""
    n = lambda tau: SHARE / tau ** (4 if not bad else -4)
    ok = near(n(.346), 1, .01) and near(n(.0346), 1e4, .01) and 1e7 < n(.0061) < 1.2e7
    return ok, dict(tenth=n(.1), z=n(.0061), million=(SHARE / 1e6) ** .25)


def dickman(lam, L):
    """chance that a random crowd, lam a reach in all, of like ones, weighs under L < 1 of one of them at our place"""
    th = lam / 4
    return math.exp(-GAMMA * th - gammaln(1 + th)) * L ** th


def throw(rng, lam, runs, logT, zmax=12.0):
    """random places down the depth: the weights R^2 T^4, one row a run (nought where no universe)"""
    n = rng.poisson(lam * zmax, runs)
    m = max(1, n.max())
    z = rng.random((runs, m)) * zmax
    w = np.exp(4 * (logT(rng, (runs, m)) - z))
    w[np.arange(m)[None, :] >= n[:, None]] = 0
    return w


def p04(bad=False):
    """C: at random down the depth: the chance to fit, by law and by throws; own warmth spread by powers of ten"""
    rng = np.random.default_rng(948)
    L = SHARE if not bad else 5 * SHARE
    same = lambda g, s: np.zeros(s)
    out, ok = {}, True
    for lam in (2.0, .5, 1 / 3):
        got = (throw(rng, lam, 60000, same).sum(1) < L).mean()
        ok &= abs(got - dickman(lam, SHARE)) < .008
        out["fit%.2g" % lam] = dickman(lam, SHARE)
    for s in (.5, 1.0, 2.0):                                       # a bell in powers of ten, middle ours
        w = throw(rng, 2.0, 20000, lambda g, sh: g.normal(0, s * math.log(10), sh), 12 + 12 * s)
        out["bell%g" % s] = (w.sum(1) < SHARE).mean()
    half = .5
    lo, hi = 1e-3, 4.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dickman(mid, SHARE) > half else (lo, mid)
    out["even_odds"] = 1 / lo
    return ok, out


def p05(bad=False):
    """C (iii): the sum ends if the mean of the logarithm has a value, even where the mean own warmth has none.
    Tries: what lies past 300 reaches against all before it.  Control: a tail so long that even the logarithm's mean
    has no value"""
    rng = np.random.default_rng(5)
    runs, far, end = 300, 300.0, 30000.0
    def past(logT):
        hit = 0
        for _ in range(runs):
            n = rng.poisson(2 * end)
            z = np.sort(rng.random(n)) * end
            w = 4 * (logT(n) - z)
            a, b = w[z < far], w[z >= far]
            hit += b.max() > a.max() - math.log(1e6)               # does one beyond reach a millionth of the near ones?
        return hit / runs
    wild = past(lambda n: -np.log(rng.random(n)) / (.2 if not bad else .001))      # chance over T: T^-0.2, no mean
    ctrl = past(lambda n: rng.random(n) ** (-1 / .8))              # log T itself without a mean
    return wild == 0 and ctrl > .3, dict(wild=wild, control=ctrl)


def p06(bad=False):
    """the hidden room, grain by grain: all places' R add up to (grain/own Planck length)^2, and that is why our
    gravity is
    weak.  How many kinds of field may a crowd add?"""
    out, ok = [], True
    num = quad(lambda s: s ** 3 / 6 * (1 + s) ** (-6 if not bad else -5.5), 0, np.inf)[0] * 16      # over all four ways
    for i in (0, 1):
        for m in WALL:
            l5 = (LP ** 2 * ELL[i]) ** (1 / 3)
            a = m * l5
            g = (2 / 15 * a ** 3 * l5 ** 3) ** (1 / 6)
            tot = num * ELL[i] * a ** 3 / g ** 4                   # own grains, each counted by its R = (depth factor)^2
            ok &= near(tot, (g / LP) ** 2, 1e-6)
            crowd = 107 * ELL[i] / g                               # a universe of 107 kinds in each grain of the depth
            out.append((tot, tot / 107, crowd / tot, ELL[i] / g, a / g))
    rows = list(zip(*out))
    row = 107 * grid(p02()[1]["four"], 2)
    return ok, dict(all=(min(rows[0][:2]), max(rows[0][:2]), min(rows[0][2:]), max(rows[0][2:])),
                    copies=(min(rows[1][:2]), max(rows[1][:2]), min(rows[1][2:]), max(rows[1][2:])),
                    over=(min(rows[2][:2]), max(rows[2][:2]), min(rows[2][2:]), max(rows[2][2:])), grains=rows[3],
                    wall=rows[4], row=row)


def p07(bad=False):
    """the push's gate: a push that misses its fit by a part h leaves h of our whole push; R^2 h has to be under ours"""
    f = lambda h, i: math.sqrt(MISS[i] / h) if not bad else MISS[i] / h
    R = [f(1.0, i) for i in (0, 1)]
    d = [deep(x) for x in R]
    ok = near(here(1.0, R[0]), MISS[0], 1e-9) and near(here(1.0, R[1]), MISS[1],
        1e-9) and 40 < d[0] < 41 and 35 < d[1] < 37
    ok &= all(d[i] < FOOT[i] for i in (0, 1))
    hair = [MISS[i] * math.exp(4) for i in (0, 1)]                 # how well it must fit one reach down
    return ok, dict(R=R, deep=d, part=[d[i] / FOOT[i] for i in (0, 1)], one_reach=hair)


def p08(bad=False):
    """a further plane, like ours or not, whose leaks aren't turned to ours: how deep it must lie for our dark energy"""
    d = [1 + math.log(b) / (4 if not bad else 1) for b in BILL]
    R = [math.exp(-2 * x) for x in d]
    ok = 6.7 < d[0] < 6.8 and 2.3 < d[1] < 2.4 and all(near(BILL[i] * (R[i] * math.exp(2)) ** 2, 1) for i in (0, 1))
    return ok, dict(deep=d, R=R, twin=[x * x for x in R])


def p09(bad=False):
    """D: thrown evenly in powers of ten over the whole box: which part of it may lie here, by four rulers; how many
    throws until a law is broken"""
    rng = np.random.default_rng(9)
    n = 400000
    def part(r, t, f, h, i):
        K = 2 * r + 4 * t < math.log10(SHARE)
        M = 2 * r + f < math.log10(DARK)
        P = 2 * r + h < math.log10(MISS[i])
        return K, M, P, K & M & P
    out = {}
    for i in (0, 1):
        for name, top in (("edge", EDGE[i][1]), ("we_top", 0.0)):
            r = rng.uniform(EDGE[i][0], top, n)
            q = part(r, rng.uniform(-30, 31.7, n), rng.uniform(-79, 124, n), rng.uniform(-124, 0, n), i)
            out[name, i] = [x.mean() for x in q]
        r = np.log10(rng.random(n))                                # by gravity's chance R is even from 0 to 1
        own = [rng.uniform(-3, 3, n) for _ in range(2)]
        q = part(r, own[0], own[1], np.full(n, -200.0), i)
        out["chance, push fits", i] = [x.mean() for x in q]
        q = part(r, own[0], own[1], rng.uniform(-3, 0, n), i)
        out["chance, any push", i] = [x.mean() for x in q]
    p = out["edge", 0][3]
    tries = math.log(.5) / math.log(p)
    even = SHARE ** .5 * 10 ** (-2 * 31.7) if not bad else 1.0     # even steps in T to Planck's heat: next to nothing
    return .1 < p < .9 and even < 1e-60 and out["chance, any push", 0][3] == 0, dict(out=out, tries=tries, even=even)


def p10(bad=False):
    """who carries the weight: the crowd's effective number, (sum)^2 / sum of squares"""
    eff = lambda w: (w.sum(1) ** 2 / np.maximum((w ** 2).sum(1), 1e-300))
    rng = np.random.default_rng(10)
    out = {}
    for name, lam, s in (("one a reach a side", 2, 0), ("ten", 20, 0), ("ten, own values over powers of ten", 20, 1)):
        w = throw(rng, lam, 4000, lambda g, sh: g.normal(0, s * math.log(10), sh) if s else np.zeros(sh), 8 + 12 * s)
        w = w[w.sum(1) > 0]
        out[name] = float(np.median(eff(w if not bad else np.ones_like(w))))
        out[name + ", first"] = float(np.median(w.max(1) / w.sum(1)))
    q = math.exp(-4 * p02()[1]["one"])
    out["row"] = (1 + q) / (1 - q)
    even = lambda n: 2 / n                                         # like ones evenly on one side: (1+q)/(1-q) = n
    out["step for a thousand"] = even(1000) / 4 * 1.0
    return out["one a reach a side"] < 2.5 and out["ten, own values over powers of ten"] < 3, out


def p11(bad=False):
    """E, F, G: one in each grain of the depth; one of each kind of 872; a list that fades"""
    g = [x for x in p06()[1]["grains"]]
    E = [(SHARE / (n / 4 * 2)) ** .25 for n in g]                  # sum of R^2 over grains on both sides: l/(2 grains)
    F = [(SHARE / n) ** .25 for n in (3970, 1275370)]
    part = lambda p, n: sum(k ** (-4 * p) for k in range(1, n))
    grow = part(.25, 100000) / part(.25, 1000), part(.30 if not bad else .2, 100000) / part(.30 if not bad else .2, 1000)
    ok = grow[0] > 1.5 and grow[1] < 1.2 and .04 < F[0] < .05 and near((SHARE * 6 / math.pi ** 2) ** .25, .305, .01)
    return ok, dict(E=(min(E[:2]), max(E[:2]), min(E[2:]), max(E[2:])), F=F, grow=grow)


# ------------------------------------------------------------------------------------------ what is in it
def split(alpha, m, M=1.0):
    """km/s from which a meeting of two like atoms can tear one: light over ours, light grain over heavy one"""
    return alpha * ALPHA * math.sqrt(2 * m / (1 + m) ** 2) * C / 1e3


def bump(alpha, m, M=1.0):
    """cm^2 a gram, scaled from the record's 14 for light 3 times ours, both grains a proton's weight; M: the heavy
    grain over our proton"""
    width = lambda a, mm, big: 1 / (a * mm / (1 + mm) * big)
    return 14 * (width(alpha, m, M) / width(3, 1, 1)) ** 2 * 2 / ((1 + m) * M)


def p12(bad=False):
    """atoms that could be all of the unseen matter: whole at 3,000 km/s, bump under 0.13 to 0.63"""
    ok = near(split(1, 1 / 1836.15), 72.1, .01) and near(split(3, 1), 4640, .01) and near(split(.305, 1 / 1836.15),
        22, .02)
    need = [(14 / x) ** (1 / (3 if not bad else 2)) for x in (.63, .13)]            # both grains that much heavier
    ok &= near(bump(3, 1, need[0]), .63, 1e-6) and near(bump(3, 1, need[1]), .13, 1e-6) and 4.7 < need[1] < 4.8
    rng = np.random.default_rng(12)
    al, m = 10 ** rng.uniform(-3, math.log10(9), 200000), 10 ** rng.uniform(-6, 0, 200000)
    v = al * ALPHA * np.sqrt(2 * m) / (1 + m) * C / 1e3
    return ok, dict(need=need, torn200=float((v < 200).mean()), torn3000=float((v < 3000).mean()))


def p13(bad=False):
    """dead stars: 1.4/R Suns times (our proton over theirs)^2; twins in an even row make a ladder, equal steps in powers
    of ten; R^3 as many of them as ours"""
    M = lambda R, m=1.0: 1.4 / R / m ** 2
    x = p02()[1]
    step = math.exp(2 * x["one"])
    rung = [M(step ** -k) for k in (1, 2, 3, 4)]
    ratio = {round(rung[k + 1] / rung[k], 9) for k in range(3)}
    # atoms here R^1.5 as thick, R^1.5 fewer stars from them
    many = lambda R: R ** (3 if not bad else 1)
    ok = len(ratio) == 1 and near(rung[0], 1.4 * step) and near(many(.12) * M(.12) / 1.4, .12 ** 2, 1e-9)
    ok &= near(M(1, 2.0), M(4.0))                                  # a heavier proton looks like a stronger gravity
    return ok, dict(rung=rung, step=step, many=[many(step ** -k) for k in (1, 2)])


def p14(bad=False):
    """one step or twenty: how much smoother small things are if a share of the matter clumps only later, all at one
    time or each world at its own; matter era, small sizes"""
    grow = lambda s: (-1 + math.sqrt(1 + 24 * (1 - s))) / 4
    def drop(shares, whens):
        left, a, d = sum(shares), 1.0, 1.0
        for s, w in sorted(zip(shares, whens), key=lambda q: q[1]):
            d *= (w / a) ** (grow(left) - 1)
            d *= (1 - left) / (1 - left + s)                       # what joins brings no ripple of its own
            left, a = left - s, w
        return d * d
    X, n = .04, 20
    one = drop([X], [3.0])
    many = drop([X / n] * n, [3.0 * 10 ** (2 * (k / (n - 1) - .5) * .4) for k in range(n)])
    big = drop([X / n], [3.0])
    ok = near(one, many, .02 if not bad else 1e-6) and one < .92 and big > .99
    return ok, dict(one=one, many=many, each=big)


# ------------------------------------------------------------------------------------------ odd worlds, the trip
WORLDS = [  # name, R, own warmth (ours 1), how full (ours 1), miss of the push, cools?, kinds of light grain over ours
    ("the lukewarm sky", 1e-6, 300 / T0, 1.0, None, True, 1.0),
    ("the endless sea", 1e-16, 300 / T0, 1000 / 4.19e-28, None, True, 1.0),
    ("the sky still on fire", 2e-8, 5800 / T0, 1.0, None, True, 1.0),
    ("dust that never meets", 1e-3, .5, 5.3e6, None, False, 1.0),
    ("nothing but holes", 1e-3, .5, 5.3e6, None, False, 1.0),
    ("closed air", 1e-3, .5, 5.3e6, None, False, 1.0),
    ("the strong, bare one", 1e6, 3e-4, 5e-12, None, False, 1.0),
    ("the misfit, far down", 2e-36, 1.0, 1.0, 1.0, True, 1.0),
]
FAILS = [("a twin beside us", 1.0, 1.0, 1.0, None, True, 1.0, "warmth"), ("cold and full", 1.0, .3, 1.0, None, True,
    1.0, "matter"),
         ("a misfit one reach down", .13, .3, .1, 1.0, True, 1.0, "push"), ("a cold stranger near", .5, .3, .1, None,
             True, 1.0, "unrest")]


def p15(bad=False):
    """odd worlds pass every law of weight at either end of l; four plain ones fail, each by its own law"""
    ok = True
    for name, R, T, F, miss, cools, kinds in WORLDS:
        for i in (0, 1):
            ok &= allowed(R, T, F, miss, kinds, cools, i, turned=(R > 1e-6 and i == 0)) == "yes"
    for name, R, T, F, miss, cools, kinds, why in FAILS:
        ok &= allowed(R if not bad else R * 1e-9, T, F, miss, kinds, cools) == why
    info = {w[0]: dict(depth=deep(w[1]) if w[1] < 1 else None, age=math.sqrt(w[1]) * AGE, warm=here(w[2] ** 4,
        w[1]) * KINDS,
                       matter=here(w[3], w[1]), K=w[2] * T0) for w in WORLDS}
    lim = (SHARE ** .25 * T0 / 300) ** 2
    return ok, dict(info=info, lukewarm=lim, moon=1.4 * 1.989e30 / 1e6 / 7.35e22,
        sea=math.sqrt(COOLS[0] / (1000 / 4.19e-28)),
                    life=1e10 / 1e6 ** 1.5)


def p16(bad=False):
    """for any own values there is a depth from which it may lie here; and an endless row of ever warmer, ever
    fuller, each
    unlike the last, fits"""
    ok, tot, mat = True, 0.0, 0.0
    for k in range(1, 60):
        T, F = 10.0 ** k, 10.0 ** (4 * k)                          # each ten times as warm, 1e4 as full as the last
        R = 1e-2 * 10.0 ** (-(2.5 if not bad else 1.5) * k)
        tot, mat = tot + here(T ** 4, R), mat + here(F, R)
        ok &= allowed(R, T, F, turned=True) == "yes"
    return ok and tot < SHARE and mat < COOLS[0], dict(warm=tot * KINDS, matter=mat,
        deepest=deep(1e-2 * 10.0 ** (-2.5 * 59)))


def under(s, far=1e5 ** .5):
    """places s reaches apart along the three walls whose depth factor is over 1/far (Q2: the ways add)"""
    k = int(math.log(far) / s) + 1
    e = np.exp(s * np.abs(np.arange(-k, k + 1))) - 1
    two = np.sort((e[:, None] + e[None, :]).ravel())
    return int(sum(np.searchsorted(two, far - 1 - x, side="right") for x in e)) - 1


def p17(bad=False):
    """the trip: which R can one hole of the README's width reach, down the depth and along a wall; how many places"""
    dep = [1 - math.exp(-2 * 2 * RR[i] / ELL[i]) for i in (0, 1)]
    wall, places = [], []
    for i in (0, 1):
        for m in WALL:
            l5 = (LP ** 2 * ELL[i]) ** (1 / 3)
            a = m * l5
            g = (2 / 15 * a ** 3 * l5 ** 3) ** (1 / 6)
            wall.append(2 * RR[i] / a)
            places.append(under(g / a))                            # one in each grain, until stars end, R = 1e-5 (Q2)
    ok = 4e-8 < dep[0] < 6e-8 and 7e-11 < dep[1] < 9e-11 and min(wall) > 1e6 and min(places) > (100 if not bad else 1e9)
    star = [SHARE ** .25 / math.sqrt(R) for R in (.12, .01, 1e-5)]
    # skies with stars that fit at once (SEEN-945, a draft)
    seats = [COOLS[k] / w for k in (0, 1) for w in (.04, .015)]
    return ok, dict(depth=dep, wall=(min(wall), max(wall)), places=places, clear=[under(1.6), under(.8)], seats=seats,
        warmest=star, own_age=[math.sqrt(R) * 13.8 for R in
                                                                                                 (.12, .01, 1e-5)])


EIGHT = {"x(n)": 1.0, "c(n)": 1.0, "a(n)": 1.0, "z(n)": 1.0, "d(n)": .5, "y(n)": .31, "e(n)": .31, "b(n)": .20}


def p18(bad=False):
    """the eight on gravity's ruler: how much of what lies below us they span"""
    span = -math.log10(min(EIGHT.values()))
    part = [span / -EDGE[i][0] for i in (0, 1)]
    return span < (1 if not bad else .1) and max(part) < .02, dict(span=span, part=part)


def table():
    with open(os.path.join(HERE, "..", "POP-948-RULERS.tsv"), encoding="utf-8") as f:
        return [r for r in csv.reader(f, delimiter="\t") if r and not r[0].startswith("#")][1:]


def p19(bad=False):
    """872's 37 rulers: which of them reach us, and how"""
    rows = table()
    c = {}
    for r in rows:
        c[r[2]] = c.get(r[2], 0) + int(r[1])
    want = 37 if not bad else 36
    return sum(c.values()) == want and set(c) == {"weighs", "shapes", "place", "tied", "silent", "bulk", "README"}, c


def p20(bad=False):
    """a limit on the sum is one on each; a limit on each is none on the sum; signs: pushes may cancel, warmth can't"""
    each = [SHARE * .9] * 5
    ok = all(w <= SHARE for w in each) and sum(each) > SHARE
    signs = np.random.default_rng(20).choice([-1, 1] if not bad else [1, 1], (4000, 400))
    root = float(np.sqrt((signs.sum(1) ** 2).mean()))
    return ok and near(root, 20, .05), dict(root=root)


CHECKS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20]


def show(x):
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (k, show(v)) for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple)):
        return "(" + ", ".join(show(v) for v in x) + ")"
    return "%.4g" % x if isinstance(x, float) else str(x)


def words():
    for f in CHECKS:
        print(f.__name__, "|", " ".join(f.__doc__.split())[:90], "\n    ", show(f()[1]))


def selftest():
    good = True
    for f in CHECKS:
        t = time.time()
        ok = bool(f()[0])
        good &= ok
        print("%s %s %.1f s" % (f.__name__, "ok" if ok else "FAILS", time.time() - t))
    print("%d checks, %s" % (len(CHECKS), "all pass" if good else "NOT all pass"))
    return good


def mutants():
    caught = 0
    for f in CHECKS:
        try:
            ok = bool(f(True)[0])
        except (ValueError, ZeroDivisionError, FloatingPointError, OverflowError):
            ok = False
        caught += not ok
        print("%s broken: %s" % (f.__name__, "caught" if not ok else "NOT CAUGHT"))
    print("%d of %d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


def picture(path):
    """data for a picture: gravity across, own warmth or fullness up; the two limits; the eight; odd worlds; a thrown
    crowd"""
    rng = np.random.default_rng(948)
    r = -np.linspace(0, 20, 41)
    crowd = []
    for _ in range(700):
        a, t, f = rng.uniform(-20, 0), rng.uniform(-4, 8), rng.uniform(-10, 34)
        why = allowed(10 ** a, 10 ** t, 10 ** f, cools=bool(rng.random() < .5), turned=True)
        crowd.append([round(a, 2), round(t, 2), round(f, 2), {"yes": 1, "warmth": 2, "matter": 3}[why]])
    d = dict(item=948, note="powers of ten; ours is 0, 0, 0; read by each universe's own measure; crowd: 1 fits, 2 "
                            "too warm, 3 too full",
             axes=["gravity over ours", "own warmth over ours", "own fullness over ours"],
             warmth_limit=[[round(x, 2), round((math.log10(SHARE) - 2 * x) / 4, 3)] for x in r],
             matter_limit_cooling=[[round(x, 2), round(math.log10(COOLS[1]) - 2 * x, 3)] for x in r],
             matter_limit_cold=[[round(x, 2), round(math.log10(DARK) - 2 * x, 3)] for x in r],
             eight=[dict(name=k, r=round(math.log10(v), 3), t=0, f=0, fits=allowed(v, turned=True) == "yes") for k,
                 v in EIGHT.items()],
             odd=[dict(name=w[0], r=round(math.log10(w[1]), 2), t=round(math.log10(w[2]), 2),
                 f=round(math.log10(w[3]), 2))
                  for w in WORLDS], depth_in_reaches=[[round(x, 2), round(-x * math.log(10) / 2, 2)] for x in r],
             row_of_twins=[round(-2 * p02()[1]["one"] * k / math.log(10), 3) for k in range(1, 11)], crowd=crowd)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, separators=(",", ":"))
    print(os.path.getsize(path), "bytes;", sum(c[3] == 1 for c in crowd), "of", len(crowd), "fit")
    return os.path.getsize(path) < 60000


BROKEN = []


def lean(path):
    import subprocess
    import tempfile
    exe, text = "/root/sci/bin/lean/lean", open(path, encoding="utf-8").read()
    broken = [tuple(x.split(" ==> ")) for x in open(os.path.join(HERE, "pop_948_broken.txt"),
        encoding="utf-8").read().split("\n") if x]
    run = lambda f: subprocess.run([exe, f], capture_output=True, timeout=50).returncode == 0
    good, refused = run(path) and "sorry" not in text and "axiom " not in text, 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(broken):
            assert text.count(a) == 1, a
            f = os.path.join(d, "B%d.lean" % i)
            open(f, "w", encoding="utf-8").write(text.replace(a, b))
            refused += not run(f)
    print("Lean: %s; %d of %d broken copies refused" % ("passes" if good else "FAILS", refused, len(broken)))
    return good and refused == len(broken)


def lint(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    while lines and not lines[-1]:
        lines.pop()
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.lstrip().startswith("|")]
    text = "\n".join(lines)
    n = len(text[text.rfind("**For M, in plain words.**"):].split()) - 5
    print("%d lines; too long: %s; For M: %d words" % (len(lines), long, n))
    return len(lines) <= 130 and not long and n <= 150


def quotes(path):
    """each old wording in 'Words to change' stands once in its page"""
    import re
    dock, ok = os.path.join(HERE, ".."), True
    mended = open(os.path.join(dock, "CHECK-NEXT-948.md"), encoding="utf-8").read()
    for s in open(path, encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\*", s)
        if not m:
            continue
        page = " ".join(open(os.path.join(dock, m.group(1)), encoding="utf-8").read().split())
        for old in re.findall(r"«([^»]+)» →", s):
            n = page.count(" ".join(old.split()))
            ok &= n == 1 or old in mended                          # carried in, or mended by the second reader
            print(m.group(1), n, old[:70])
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    pick = {"--json": picture, "--lint": lint, "--lean": lean, "--quotes": quotes}
    for k, f in pick.items():
        if k in a:
            sys.exit(not f(a[a.index(k) + 1]))
    if "--words" in a:
        words()
    elif "--mutants" in a:
        sys.exit(not mutants())
    else:
        sys.exit(not selftest())
