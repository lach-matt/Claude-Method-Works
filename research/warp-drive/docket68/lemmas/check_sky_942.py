#!/usr/bin/env python3
"""check_sky_942.py -- the second reader of SKY-942 and LENGTH-942 (item 942).  Own code (numpy, scipy, mpmath).
check_sky_942.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.
  k01 Einstein's law in eight for a growing sky over four sheets, in whole fractions   k02 the room for short walls
  is one
  depth's room times the walls' part   k03 how far the four ways multiplied miss it     k04 the face of a hole counts the
  same room   k05 two rooms with matter   k06 a real hole's own edge against our sky's whole miss   k07 the pull close by
  k08 the sum of rest, with a hole in the bulk   k09 what rest asks of our sky, and how far off it is   k10 how little
  matter would do   k11 pull and walls tell l, if told exactly enough   k12 the stretch moves the pull in grains
  k13 the light field's length and its width   k14 the trip's floors, the light and the large end put in
  k15 the joint sum, drawn at random by PRE-942.txt   k16 the same without the harsher sum for light
  k17 PRE-942.txt is unchanged   k18 every set of up to three words, my own count   k19 the record's lines I lean on
  k20 a second plane in the bulk: the stretch leaves all that is told in ratios; its distance in walls gives l
"""
import hashlib
import itertools
import math
import os
import random
import re
import subprocess
import sys
import tempfile
from fractions import Fraction as F

sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import mpmath as mpm  # noqa: E402
from mpmath import mp, mpf  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.special import jv, kve, yv  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11
LP = math.sqrt(HB * G / C ** 3)
HBC = HB * C
MPC = 3.0856775814913673e22
H0 = 68.17e3 / MPC                                   # READ 2503.14738, table V
OM, OR = 0.3027, 9.1e-5
OL = 1 - OM - OR
ELL = (0.667e-9, 10.607e-6)
MUT = ""
mp.dps = 60


def m(k):
    return MUT == k


def near(x, y, t=.02):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def find(name):
    """a file of the pages under check, wherever they lie by now"""
    here = [os.path.join(HERE, "..", name), os.path.join(HERE, name)]
    return next((p for p in here if os.path.exists(p)), None)


def read(name):
    p = find(name)
    return open(p, encoding="utf-8").read() if p else ""


# ------------------------------------------------------------------------------------------------ the sky and the room
def law_in_eight(k, H2, y):
    """bend of Om^-2 [f^2 q + dy^2], q any sky with bend 3 H^2 q, by the rule for a stretched shape, no steps: the two
    numbers (along the sky, along the hidden ways) that Einstein's law wants equal to -7 (sum k^2 - H^2)"""
    e = H2 / 4
    s = sum(a * a for a in y)
    f, O = 1 - e * s, 1 + sum(a * b for a, b in zip(k, y)) + e * s
    if m("k01"):
        O -= e * s
    df, dO = [-2 * e * a for a in y], [a + 2 * e * b for a, b in zip(k, y)]
    g2, n2, x = sum(a * a for a in df), sum(a * a for a in dO), sum(a * b for a, b in zip(df, dO))
    box = 8 * e + 4 * x / f
    sky = (3 * H2 + 8 * e * f - 3 * g2) / f ** 2 + 6 * x / (f * O) + box / O - 7 * n2 / O ** 2
    hid = 8 * e / f + 12 * e / O + box / O - 7 * n2 / O ** 2
    return sky * O ** 2, hid * O ** 2


def k01():
    """Einstein's law in eight, a growing sky over four sheets, 40 spots in whole fractions: exact, whatever the sky
    holds, for only its own bend 3 H^2 is used"""
    rnd = random.Random(942)
    for _ in range(40):
        k = [F(rnd.randint(1, 40), rnd.randint(1, 9)) for _ in range(4)]
        y = [F(rnd.randint(0, 20), 50) for _ in range(4)]
        H2 = F(rnd.randint(1, 30), 17)
        want = -7 * (sum(a * a for a in k) - H2)
        if law_in_eight(k, H2, y) != (want, want):
            return False
    return True


def one_depth(H, k=1):
    """the room of one depth, summed; the closed form"""
    f = lambda y: (1 - (H * y / 2) ** 2) ** 2 / (1 + k * y + (H * y / 2) ** 2) ** 3
    K2 = k * k - H * H
    d = mpm.atanh(mpm.sqrt(K2) / k) / mpm.sqrt(K2)
    return 2 * mpm.quad(f, [0, 1, 4, 15, 2 / H]), (k - H * H * d) / K2, d


def k02():
    """three short walls summed first: 8 x the sum over them of (A + S k w)^-6 = 8 A^-3/(60 k^3); what is left is one
    depth.  The walls' sum tried by plain points, the depth's against the closed form"""
    A, kw = 1.7, (2.0, 3.0, 5.0)
    x, w = np.polynomial.legendre.leggauss(60)
    t, wt = (x + 1) / 2, w / 2                                       # w_i = t/(1-t)/k_i
    s = t / (1 - t)
    j = wt / (1 - t) ** 2
    S = s[:, None, None] + s[None, :, None] + s[None, None, :]
    v = np.sum(j[:, None, None] * j[None, :, None] * j[None, None, :] / (A + S) ** 6) / np.prod(kw)
    ok = near(v, 1 / (60 * A ** (3 if not m("k02") else 2) * np.prod(kw)), 1e-6)
    a, b, _ = one_depth(mpf("0.07"))
    return ok and abs(a - b) < 1e-20 and near(16 / 60, 2 * 2 / 15, 1e-12)


def miss(l, exact=True):
    x = mpf(H0) * mpm.sqrt(mpf(OL)) * mpf(l) / mpf(C)
    K2 = 1 - x * x
    if exact:
        mp.dps = 160
        x = mpf(H0) * mpm.sqrt(mpf(OL)) * mpf(l) / mpf(C)
        K2 = 1 - x * x
        d = mpm.atanh(mpm.sqrt(K2)) / mpm.sqrt(K2)
        v = 1 - (1 - x * x * d) / K2
        mp.dps = 60
        return float(v), float(d)
    return float(x * x * (mpm.log(2 / x) - (1 if not m("k03") else 0))), None


def k03():
    """1.4e-69; 3.0e-61, the foot 82.2; 72.5 l down: 55 nm; 0.77 mm"""
    v = [miss(l) for l in ELL]
    w = [miss(l, False)[0] for l in ELL]
    return (near(v[0][0], 1.37e-69, .01) and near(v[1][0], 3.05e-61, .01) and near(v[0][1], 82.2, .001)
            and near(v[1][1], 72.5, .001) and all(near(a[0], b, 1e-6) for a, b in zip(v, w))
            and near(v[0][1] * ELL[0], 5.5e-8, .01) and near(v[1][1] * ELL[1], 7.7e-4, .01))


def k04():
    """the face of a hole drawn through the whole depth: two of its ways by f/Om, the hidden ones by 1/Om, summed: the
    sky's own face times the room.  And one warmth at every spot, for clock and width go by one factor"""
    H = mpf("0.2")
    f, O = (lambda y: 1 - (H * y / 2) ** 2), (lambda y: 1 + y + (H * y / 2) ** 2)
    up = 1 if not m("k04") else 2
    face = 2 * mpm.quad(lambda y: (f(y) / O(y)) ** 2 * (1 / O(y)) ** up, [0, 1, 4, 2 / H])
    return abs(face - one_depth(H)[1]) < 1e-20


def crit():
    return 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G)


def push(l):
    return 3 * C ** 4 / (4 * math.pi * G * l * l)


def k05():
    """one depth, matter x pushes, print's exact shape: the rooms of pulls and of motion part by 3 x ln(2/x):
    1.8e-69; 4.0e-61"""
    ok = True
    for x in (mpf(10) ** -10, mpf(10) ** -20):
        q, p = 1 + x, 1 - 2 * x
        yh = mpm.log(2 / x + 1) / 2
        a, n = (lambda y: mpm.cosh(y) - q * mpm.sinh(y)), (lambda y: mpm.cosh(y) - p * mpm.sinh(y))
        pts = [0, 1, 3, yh / 2, yh - 3, yh]
        d = (2 * mpm.quad(lambda y: a(y) * n(y), pts) - 2 * mpm.quad(lambda y: a(y) ** 3 / n(y), pts)) / x
        ok &= abs(d / mpm.log(2 / x) - (3 if not m("k05") else 2)) < .4
    z = [OM * crit() / push(l) for l in ELL]
    r = [3 * t * math.log(2 / t) for t in z]
    return ok and near(r[0], 1.8e-69) and near(r[1], 4.0e-61)


def k06():
    """a real hole of three Suns: off by some (l/width)^2 at its own edge, 6e-27; 1e-18, 4e42 times our sky's miss"""
    w = 2 * G * 3 * 1.989e30 / C ** 2
    e = [(l / w) ** (2 if not m("k06") else 1) for l in ELL]
    q = [a / miss(l)[0] for a, l in zip(e, ELL)]
    return near(e[0], 5.7e-27, .02) and near(e[1], 1.4e-18, .03) and all(3e42 < t < 6e42 for t in q)


def pull(l, r):
    """gravity's pull at r over its far law, one depth, both sides alike"""
    x = r / l
    f = lambda s: (1 + s * x) * math.exp(-s * x) * 8 / (3 * math.pi ** 2) / (s * (jv(1, s) ** 2 + yv(1, s) ** 2))
    top = 60 / x + 1
    cut = (1e-12, .01 * top, .05 * top, .2 * top, top)
    return sum(quad(f, a, b, limit=400)[0] for a, b in zip(cut, cut[1:])) * (1 if not m("k07") else 2)


def k07():
    """at 25 um: 19 in 100 harder at the roof, 15 at 9.0 um, 11 to 19 over 7.5 to 10.7; at 5 cm the law's 3e-8"""
    v = [pull(l, 25e-6) for l in (10.607e-6, 9.0e-6, 7.5e-6, 10.7e-6)]
    return (near(v[0], .191) and near(v[1], .149) and near(v[2], .113) and near(v[3], .193)
            and near(pull(1e-5, 1e-2), 2e-6, .001) and near(2 / 3 * (ELL[1] / .05) ** 2, 3e-8, .01))


# ------------------------------------------------------------------------------------------------ the law of rest
def k08():
    """a bulk of five with a hole in it, held fixed, our plane at R0, its sky bent by b: weight + push told by the
    turn at the plane, and the sum of clock x ruler to the hole's edge.  2 b x sum = clock ruler^3 (weight + push) x
    strength + 2 x the edge's own pull x ruler^3: the edge asks for more bend, never less"""
    rnd = random.Random(8)
    for _ in range(200):
        b, L2, mu, R0 = rnd.choice((-1, 0, 1)), rnd.uniform(.3, 3), rnd.uniform(.1, 4), rnd.uniform(3, 6)
        f = lambda R: b + R * R / L2 - mu / R ** 2
        Rh = math.sqrt((-b + math.sqrt(b * b + 4 * mu / L2)) * L2 / 2)
        df = lambda R: 2 * R / L2 + 2 * mu / R ** 3
        weight = -2 * (R0 ** 3 * df(R0) / 2 - f(R0) * R0 ** 2)               # clock x ruler^3 x (w + p) x strength
        room = 2 * quad(lambda R: R, Rh, R0)[0]                              # clock x ruler over both depths
        edge = 2 * df(Rh) / 2 * Rh ** 3 * (1 if not m("k08") else 0)
        if not near(weight + edge, 2 * b * room, 1e-7) and abs(weight + edge - 2 * b * room) > 1e-7:
            return False
        if b <= 0 and weight > 0:
            return False
    return True


def asked(om=OM, ol=OL):
    """the round bend (as a share of the whole) a sky with these amounts needs to halt at one size, the least of all"""
    a = (om / (2 * ol)) ** (1 / 3)
    return om / a + ol * a * a, a


def k09():
    """a halt asks 0.76, at 0.60 of today's size, and that is Einstein's own balance, so for ever asks the same; 0.45
    goes with dark energy of 0.15, 4.6 times less than ours.  Measured at most 0.0011 (two errors), 0.0018 by ACT's own
    105 Gpc: 690; 430 times too little (410; 260 with 0.45); 2018's 0.0030: 252"""
    k, a = asked()
    bal = 1.5 * OM / a                                                       # 4 pi G weight at that size, a^2 taken out
    act = (C / H0 / MPC / 105e3) ** 2
    ok = near(k, .755, .003) and near(a, .601, .002) and near(bal, k, 1e-9) and near(OM / a ** 3, 2 * OL, 1e-9)
    ok &= near(OL / (OM / 2), 4.6, .01) and near(act, .00175, .01) and near(k / .0011, 687, .005)
    ok &= near(k / act, 431, .01) and near(1.5 * OM / .0011, 413, .01) and near(1.5 * OM / act, 259, .01)
    return ok and near(k / (.0030 if not m("k09") else .0011), 252, .01)


def k10():
    """with our dark energy and a bend of 0.0018 at most, matter could halt only if it were 9,000 times less"""
    f = (.0018 / asked()[0]) ** 1.5
    return near(asked(OM * f)[0], .0018, .001) and near(1 / f, 8600 if not m("k10") else 420, .03)


# ------------------------------------------------------------------------------------------------ can l be told?
def told(K, s):
    """l from two plain numbers of the bulk, its pull in grains K and a wall's reach in grains s, and our l_P:
    1/l^2 = K - 3/s^2 (in grains), l_P^2 l s^3 = 7.5 (in grains)"""
    left = K - 3 / s ** 2
    if left <= 0:
        return None
    l = 1 / mpm.sqrt(left)
    return l * mpf(LP) * mpm.sqrt(l * s ** 3 / mpf("7.5"))


def k11():
    """at the roof what is left is 1 in 2e39 or so: with 45 digits both numbers give l back, with 33 they don't"""
    l, a5 = mpf(ELL[1]), mpf(3)
    a = a5 * (mpf(LP) ** 2 * l) ** (mpf(1) / 3)
    g = (mpf(LP) ** 2 * l * a ** 3 / mpf("7.5")) ** (mpf(1) / 6)
    K, s = (1 / l ** 2 + 3 / a ** 2) * g ** 2, a / g
    back = told(K, s)
    rough = lambda n: told(mpf(mpm.nstr(K, n)), mpf(mpm.nstr(s, n)))
    a, b = rough(45), rough(33 if not m("k11") else 50)
    return abs(back / l - 1) < 1e-15 and near(float(a), ELL[1], .001) and (b is None or not near(float(b), ELL[1], .5))


def k12():
    """the stretch by 2 changes the bulk's pull in grains by 15/16 of our plane's share: 5e-35 to 8e-34; 1e-40 to
    2e-39.  Small, not nought"""
    out = []
    for l in ELL:
        for w in (1.53, 6.0):
            l_, a = mpf(l), mpf(w) * (mpf(LP) ** 2 * mpf(l)) ** (mpf(1) / 3)
            K = lambda t: (1 / (t ** 3 * l_) ** 2 + 3 / (t * a) ** 2) * t ** 2
            share = (1 / l_ ** 2) / (1 / l_ ** 2 + 3 / a ** 2)
            d = (K(mpf(1)) - K(mpf(2))) / K(mpf(1))
            out.append(float(share))
            if abs(d / share - (mpf(15) / 16 if not m("k12") else 0)) > 1e-12:
                return False
    return near(out[0], 5.5e-35) and near(out[1], 8.5e-34, .03) and near(out[2], 1.4e-40, .03) and near(
        out[3], 2.1e-39, .03)


def k13():
    """665's law by its six leaks multiplied out: height .034, l 10.7 at the top, 9.0 a quarter turn out; with the heavy
    field's own waves (8.9 to 12.7, READ INSIDE-702, 2) 7.5 to 10.7"""
    a, nu = 1.37, math.sqrt(4 - 2.90)

    def g(x):
        big = a + x * kve(abs(nu - 1), x) / kve(nu, x)
        p = lambda t: sum(math.log(big + a * math.cos(t + math.pi * j / 3)) for j in range(6))
        return x ** 3 * (p(0) - p(math.pi / 6))
    d = abs(sum(quad(g, p, q, limit=200)[0] for p, q in ((1e-6, .3), (.3, 2), (2, 10), (10, 60))))
    v = [((HBC / 5.25e-10) * d * h / (16 * math.pi ** 2)) ** .25 * 1e6 for h in (1, .5 if not m("k13") else .25)]
    return near(d, .034, .02) and near(v[0], 10.7, .01) and near(v[1], 9.0, .01) and near(
        v[1] / v[0] * 8.9, 7.5, .01) and near(v[1] / v[0] * 12.7, 10.7, .01)


BODY = 2.5e28


def k14():
    """a body's hole is a tenth of l wide at 3.0e-20 m; ten times l wide under 1.2e-22 m, 8e5 kg; its light, a tenth lost
    at 1e-18 to 2e-16 m, sets the higher floor: 10.7 to 13 powers of ten to the roof, not 14.5"""
    ln2 = math.log(2)
    small = lambda l: (2 * BODY * ln2 / math.pi ** 2) ** (1 / 3) * (LP * LP * l) ** (1 / 3)
    wide = LP * math.sqrt(BODY * ln2 / math.pi)
    lo = LP * math.sqrt(2 * BODY * ln2 / math.pi ** 2) * 10 ** 1.5
    ok = near(small(lo), lo / 10, 1e-9) and near(lo, 3.0e-20, .02) and near(wide / 10, 1.2e-22, .02)
    kg = wide * C ** 2 / 2 / G
    p = [math.log10(ELL[1] / t) for t in (lo, 1e-18, 2e-16 if not m("k14") else 1e-18)]
    # own estimate of the light: how many others within a femtometre, each pair 370 nb over a face of 1 fm^2 x pi
    pair = 3.7e-35 / (math.pi * 1e-30)
    at = lambda l: .2 * 1e-15 / small(l) * pair
    tenth = 1e-18 * (at(1e-18) / .1) ** 3
    return ok and near(kg, 8.1e5, .03) and near(p[0], 14.5, .01) and near(p[1], 13.0, .01) and near(
        p[2], 10.7, .01) and 1e-19 < tenth < 1e-15


# ------------------------------------------------------------------------------------------------ the joint sum
LO, HI = math.log10(22.4 * LP), -4.0


def spread(rng, kind, lo, hi):
    u, w = rng.random(lo.size), math.log(10) * (hi - lo)
    if kind == "a":
        return lo + u * (hi - lo)
    if kind == "b":
        return lo - .75 / math.log(10) * np.log1p(u * np.expm1(-4 / 3 * w))
    return hi + np.log10(u + (1 - u) * np.exp(-w))


def joint(kind, f=1.0, trip=False, harsh=True, n=150000, seed=942):
    """PRE-942.txt read afresh and drawn at random: every if by its chance, then l inside what is left"""
    rng = np.random.default_rng(seed)
    p = lambda x: min(.9, x * f)
    on = lambda c: rng.random(n) < c
    lo, hi = np.full(n, LO), np.full(n, HI)

    def cap(who, c, s):
        nonlocal hi
        hi = np.where(who, np.minimum(hi, np.log10(c) + s * rng.normal(size=n)), hi)

    def bed(who, c, s):
        nonlocal lo
        lo = np.where(who, np.maximum(lo, np.log10(c) + s * rng.normal(size=n)), lo)
    cap(on(p(.03)), .6e-9, .2)
    bed(on(p(.02)), np.where(on(.5), .74e-9, .15e-9), .1)
    dep, u = on(p(.10)), rng.random(n)
    cap(dep, np.select([u < .6, u < .85], [.05e-9, 4e-9], 45e-9), .35)
    one = on(p(.10))
    cap(one, .5e-6, .45)
    cap(on(p(.01)), .4e-6, .7)
    if trip:
        lo = np.maximum(lo, math.log10(3.0e-20))
        if harsh:
            bed(on(.25), 5e-11, .3)
        cap(on(.3), .9e-9, .36)
    u = rng.random(n)
    light, step = u < p(.05), (u >= p(.05)) & (u < p(.05) + p(.003))
    hum, uv = on(p(.005)), on(p(.01))
    if m("k15"):
        light &= False
        dep |= True
    s = 10 ** (rng.random(n) - 1)
    knee = (1.5 / 10.7) ** (1 / 1.95)
    mark = np.where(light, np.log10(np.where(s > knee, 10.7e-6 * s ** 1.95, 1.5e-6 * (s / knee) ** 1.5)), np.nan)
    bad = dep & (one | step | hum)
    for who, x, y in ((step, 12e-9, 26e-9), (hum, 2e-9, 43e-9), (uv, 10e-9, 121e-9)):
        x, y = math.log10(x), math.log10(y)
        two = who & ~np.isnan(mark)
        bad |= two & ~((mark > x) & (mark < y))
        mark = np.where(who & ~two, x + rng.random(n) * (y - x), mark)
    has = ~np.isnan(mark)
    bad |= (lo >= hi) | (has & ((mark < lo) | (mark > hi)))
    seen = lambda y: rng.random(n) < np.exp(-.5 * (10 ** y / 10.6e-6) ** 4)
    y, done = np.where(has, mark, 0.), has & seen(mark)
    top = np.maximum(hi, lo + 1e-9)
    for _ in range(60):
        z = spread(rng, kind, lo, top)
        w = ~done & ~has & seen(z)
        y, done = np.where(w, z, y), done | w
    y = y[done & ~bad]
    return [10 ** t for t in np.quantile(y, (.16, .5, .84))] + [100 * np.mean(y > math.log10(5e-6))]


def pow_(x, y, t=.35):
    return abs(math.log10(x / y)) < t


def k15():
    """my draws give the page's middles: 4e-19, 6e-34, 4e-6 m; three times the chances or a third move a's by 2 powers;
    over 5 um: 1.5, 0.6, 42 in 100"""
    a, b, c = (joint(k) for k in "abc")
    x, y = joint("a", 3)[1], joint("a", 1 / 3)[1]
    return (pow_(a[1], 3.8e-19) and pow_(b[1], 6.3e-34) and pow_(c[1], 3.9e-6, .1) and 1.2 < math.log10(x / y) < 2.6
            and abs(a[3] - 1.5) < .4 and abs(b[3] - .6) < .3 and abs(c[3] - 42) < 3)


def k16():
    """the trip's column: with the harsher sum for light a's middle is 2e-11 m; without it, as the page's own section 2
    has it, 1e-13; b's 7e-20 goes to 5e-20, c stays"""
    a, b = joint("a", trip=True), joint("a", trip=True, harsh=m("k16"))
    c, d = joint("b", trip=True, harsh=False), joint("c", trip=True, harsh=False)
    return (pow_(a[1], 2.1e-11, .5) and pow_(b[1], 1.4e-13) and pow_(b[0], 4.0e-18) and pow_(b[2], 1.2e-8)
            and pow_(c[1], 5.2e-20, .1) and pow_(c[2], 1.6e-19, .3) and pow_(d[1], 1.3e-6, .15))


def k17():
    """PRE-942.txt is the file whose hash the page gives"""
    p = find("PRE-942.txt")
    want = "74e57ac7e997174b70860336f5672a1cda990f1488bd826ca5b9b05db48132f1"
    return hashlib.sha256(open(p, "rb").read()).hexdigest() == (want if not m("k17") else want[::-1])


def k18():
    """13 words; four open numbers: wall in grains (w), strength (g), swing (D), turn (h).  What each word says; l
    follows
    from g with the step (g, l), from D with h, or is said outright"""
    says = [{"w"}, {"w"}, {"g"}, {"D"}, {"h"}, {"h"}] + [{"l"}] * 6 + [{"step"}]
    rule = [{"step", "g"}, {"D", "h"}] + ([] if not m("k18") else [{"w", "g"}])
    n, hit = 0, []
    for r in (1, 2, 3):
        for s in itertools.combinations(range(13), r):
            n += 1
            have = set().union(*(says[i] for i in s))
            if ("l" in have or any(q <= have for q in rule)) and not any(set(h) <= set(s) for h in hit):
                hit.append(s)
    return n == 377 and len(hit) == 9 and sum(len(h) == 1 for h in hit) == 6


LINES = (("INSIDE-702.md", "anywhere from 8.9 to 12.7"), ("ELL-QUANTUM-912.md", "1/ℓ² = K₈ − 3/a²: what is left"),
         ("FLOOR-898.tsv", "3.6e-34 to 1.2e-22"), ("CHECK-REST-921.md", "1.00; 0.77; 257"))


def k19():
    """the record's own lines: 8.9 to 12.7; l as the bulk's pull less its walls; WRITE and ARRIVAL at the large end for
    a body, l from 3.6e-34 to 1.2e-22 m"""
    ok = True
    for name, words in LINES:
        ok &= words in " ".join(read(name).replace("*", "").split())
    rows = [r.split("\t") for r in read("FLOOR-898.tsv").splitlines()]
    big = {r[0]: r for r in rows if r[0] in ("WRITE", "ARRIVAL")}
    return ok and all(r[3] == ("large end" if not m("k19") else "small end") and "3.6e-34 to 1.2e-22" in r for r in
                      big.values()) and len(big) == 2


def k20():
    """another universe (944): a plane at depth d with a reach of its own, over the same walls.  Rooms summed
    plainly; the
    stretch (walls, grain s; l, its l, d by s^3) leaves our gravity, theirs over ours and d/l as they were.  With d
    told in
    walls' reaches and in l's, l over a wall's reach is told: that isn't blind"""
    def two(l, l2, d, a, g):
        w = lambda y: 1 + y / l if y < d else 1 + d / l + (y - d) / l2
        far = 1e7 * (l + l2 + d)
        one = quad(lambda y: w(y) ** -3, 0, d)[0] + quad(lambda u: w(math.exp(u)) ** -3 * math.exp(u), math.log(d),
                                                        math.log(far), limit=300)[0]
        room = 2 * 8 * a ** 3 / 60 * one                                     # both sides, the walls summed (k02)
        here = g ** 6 / room
        return here, here * w(d) ** -2, d / l                                # l_P^2 here; there, by its own metre
    base, s = (1.0, .6, .35, .01, .02), 3.0
    c = s ** (3 if not m("k20") else 1)
    x, y = two(*base), two(base[0] * c, base[1] * c, base[2] * c, base[3] * s, base[4] * s)
    ok = all(near(p, q, 1e-6) for p, q in zip(x, y))
    walls = (base[2] / base[3], base[2] * c / (base[3] * s))                 # d in walls: moves by s^2, so it tells
    return ok and near(walls[1] / walls[0], s * s, 1e-9)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f())
        bad += not ok
        d = " ".join(f.__doc__.split())
        print("%-4s %s  %s" % ("ok" if ok else "BAD", f.__name__, d))
    print("%d of %d checks pass" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    global MUT
    missed = []
    for f in CHECKS:
        MUT = f.__name__
        try:
            if f():
                missed.append(MUT)
        except Exception:                                                    # a broken copy may also fall over
            pass
        MUT = ""
    print("%d broken copies, %d caught; missed: %s" % (len(CHECKS), len(CHECKS) - len(missed), missed or "none"))
    return len(missed)


# ------------------------------------------------------------------------------------------------ the page
FORBID = (r"bulk at rest\b(?! can)", r"still bulk", r"\bstatic\b", r"motionless", r"undisturbed", r"[Nn]obody has "
    r"tested")


def words():
    page = read("CHECK-SKY-942.md")
    lines = page.splitlines()
    long_ = [i + 1 for i, t in enumerate(lines) if len(t) > 121 and not t.startswith("|")]
    last = page[page.index("**For M, in plain words.**"):].split()
    bad = [p for p in FORBID if re.search(p, page)]
    miss_, n = [], 0
    flat = lambda t: " ".join(re.sub(r"\n> ?", "\n", t).split())
    done = 0
    for row in lines:
        t = re.match(r"\| \*\*In `([^`]+)`:\*\* \|(.*)\|$", row)
        if not t:
            continue
        body = flat(read(t.group(1)))
        for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", t.group(2)):
            n += 1
            old, new = old.replace("¦", "|"), new.replace("¦", "|")
            if old.startswith("No second reader yet"):
                new = "Second reader: `CHECK-SKY-942.md`"
            k = body.count(flat(old))
            if k != 1 and flat(new) in body:
                done += 1
            elif k != 1:
                miss_.append((t.group(1), k, old[:70]))
    print("%d lines; too long: %s; words for M: %d; forbidden: %s" % (len(lines), long_ or "none", len(last) - 5, bad))
    print("%d changes, %d already in, not standing just once: %s" % (n, done, miss_ or "none"))
    return len(long_) + len(bad) + len(miss_) + (len(lines) > 100) + (len(last) - 5 > 150)


def lean():
    src = open(find("CheckSky942.lean"), encoding="utf-8").read()
    broken = (("= 28 * (1 - u) := by grind\n\n/-- (2)", "= 28 * (1 + u) := by grind\n\n/-- (2)"),
              ("8 * ((1 - u) * (1 + m + u))\n", "9 * ((1 - u) * (1 + m + u))\n"),
              ("(two : K = o' + 3 * w)", "(two : K = o' + 2 * w)"), ("(ht : 1 < t)", "(ht : 1 ≤ t)"),
              ("(K + d) - 3 * w = o + d", "(K + d) - 3 * w = o"), ("(edge : 0 ≤ E) (hR : 0 < R)", "(hR : 0 < R)"),
              ("(notround : b ≤ 0) ", ""), ("(never : ∀ t, ¬ Rest t)", "(never : ∀ t, Rest t → True)"),
              ("(o * o * (o * o * (o * o)))) := by", "(o * o * (o * o))) := by"),
              ("n * (s * s * s * d) = m * (s * s * s * l)", "n * (s * d) = m * (s * s * s * l)"),
              ("n * (k * a) = m * l", "n * (k * a) = m * a"))
    exe = "/root/sci/bin/lean/lean"
    if not os.path.exists(exe):
        print("no Lean here")
        return 0
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate((("", ""),) + broken):
            if i:
                assert src.count(a) == 1, a
            p = os.path.join(d, "T.lean")
            open(p, "w", encoding="utf-8").write(src.replace(a, b) if i else src)
            r = subprocess.run([exe, p], capture_output=True, text=True, timeout=50).returncode
            bad += (r != 0) if i == 0 else (r == 0)
            if (r != 0) if i == 0 else (r == 0):
                print("wrong:", i, a)
    print("Lean: the file passes, %d broken copies refused" % len(broken) if not bad else "Lean: %d wrong" % bad)
    return bad


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(min(1, {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}[arg]()))
