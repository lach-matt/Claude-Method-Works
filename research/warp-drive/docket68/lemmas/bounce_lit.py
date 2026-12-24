#!/usr/bin/env python3
"""bounce_lit.py -- item 725, the literature page's own arithmetic ("by us" on BOUNCE-LITERATURE-725.md).

The papers are READ on the page; nothing here is.  This script takes the published rules quoted there and puts the
record's hole into them.  Labels: exact, computed, estimate, assumed.

  L1 (exact) Near r = 0 the round hole's inside in D dimensions is Kasner: the tube's direction -(D-3)/(D-1), each
     direction of the sphere 2/(D-1).  Both Kasner sums are 1.
  L2 (exact) The published wall rule, w(a;bc) = 1 + p_a - p_b - p_c (Damour, Henneaux and Nicolai, READ through
     2611.33287's c_abc = 2 b_a + b_e): a departure from round grows if w < 0, its share as (time left)^(2w).  A twist
     of the tube has w = -2/(D-1) in every D: -1/2 in five.  Squashing the sphere has w > 0 and dies.
  L3 (computed) The best a Kasner state can do is w <= 0 for D <= 10 and w > 0 at D = 11 (READ: chaotic for D <= 10).
  L4 (exact) The published collision rule (2611.33287 eq. 7) takes the round hole's (-1/2, 1/2, 1/2, 1/2) to
     (0, 1, 0, 0): flat space's exponents, that is, a horizon.  A twist that wins ends the tube in an inner horizon.
  L5 (exact) The published loop rule k -> 2/d - k (1711.10943; d = 3 there, carried to d by us) takes it to
     (1, 0, 0, 0), and not to a white hole's.  QB's time reversal keeps the four exponents.
  L6 (computed; estimate in what the hole's twist is) From the horizon to the record's bounce the twist's share grows by
     r_h / (1.456 l5), about 1e9.  So a twist of 3e-5 at the horizon wins before the bounce.  The record's settled hole
     (settle_asym A3: (a/r_h)^2/2 = 2.9e-15) is 400 times below it.
  L7 (exact, but for the count) Light inside goes round the sphere by arcsin(r/r_h): a quarter turn in all, and
     r_min/r_h after the bounce's radius is reached.  Counted in balls of light's reach, the bounce is some 1e13
     patches round the sphere (estimate).
  L8 (exact) The widest long slice in five dimensions is at r^2 = 2/3 r_h^2.  Its length is 0.707 c for each second the
     hole is fed, its room (4 pi^2/(3 sqrt 3)) r_h^3 c v.
  L9 (exact, for an unchanging hole of QB's kind) Nothing in the metric depends on z, and z is the outside's time on
     both ends: light that goes in a time d later comes out d later, in the same order.  Computed on the regular metric
     dr^2/f, r -> sqrt(r^2 + b^2).
  L10 (exact on QB's formula) x_b is proportional to (Lambda's spread) x (the tube's length in the cell): one quantum
     state for a tube A times longer puts the bounce at A times the curvature, if the spread is left alone.
  L11 (exact) QB's least radius (L6 of BOUNCE-PROOF) doesn't contain the mass: it is there for no hole at all.
  L12 (computed) Stanford and Yang's chance for an old hole to turn white, (t/2 pi)^2 e^(-2S)/2, for S = N ln 2.

Run: python3 bounce_lit.py | --selftest | --mutants
"""
import math
import sys
from fractions import Fraction as F

import numpy as np

N, LN2 = 2.5e28, math.log(2)
C = 2.998e8
SMALL = dict(rh=8.5e-18, write=600.0, name="l = 0.667 nm")
LARGE = dict(rh=2.1e-16, write=18 * 3600.0, name="l = 10.607 um")
SPIN = math.sqrt(2 * 2.9e-15)                                         # settle_asym, 548
MUT = None


def kasner(D):
    a, b = F(-(D - 3), D - 1), F(2, D - 1)
    if MUT == "kasner":
        b = F(1, D - 1)
    return [a] + [b] * (D - 2)


def wall(p, a, b, c):
    return 1 + p[a] - p[b] - p[c] if MUT != "wall" else 1 + p[a] + p[b] - p[c]


def best(D, seed=0):
    """largest value over the Kasner sphere of the worst wall 1 + p1 - p_(d-1) - p_d; random start, then climbing"""
    d, rng = D - 1, np.random.default_rng(seed)

    def onto(v):                                                      # to the sphere sum p = sum p^2 = 1
        v = v - v.mean()
        return 1 / d + v / np.linalg.norm(v) * math.sqrt(1 - 1 / d)

    def worst(p):
        q = np.sort(p)
        return 1 + q[0] - q[-1] - q[-2]
    top = -9.0
    for _ in range(24):
        p = onto(rng.normal(size=d)); w, step = worst(p), 0.3
        while step > 1e-7:
            trial = [onto(p + step * rng.normal(size=d)) for _ in range(24)]
            vals = [worst(t) for t in trial]; i = int(np.argmax(vals))
            if vals[i] > w:
                p, w = trial[i], vals[i]
            else:
                step *= 0.6
        top = max(top, w)
    return top


def two_values(d):
    """the best of the states with n equal exponents and d - n equal ones (exact roots)"""
    top = -9.0
    for n in range(1, d):
        m = d - n
        for s in (1, -1):
            a = (1 + s * math.sqrt(m * (d - 1) / n)) / d
            b = (1 - n * a) / m
            q = sorted([a] * n + [b] * m)
            top = max(top, 1 + q[0] - q[-1] - q[-2])
    return top


def collide(p):
    """2611.33287, eq. (7)"""
    p0, p1, p2, p3 = p
    k = 1 / (1 + 2 * p0 + p1)
    return [k * (-p0 - p1), k * p1, k * (p2 + 2 * p0 + p1), k * (p3 + 2 * p0 + p1)]


def rh_l5():
    return (2 * N * LN2 / math.pi ** 2) ** (1 / 3)                    # N ln2 = A / 4 l5^3


def growth():
    left = 72 ** 0.25 / 2                                             # the record's place, in l5
    g = rh_l5() / left
    if MUT == "growth":
        g = 1 / g
    rmin = 72 ** 0.125 / math.sqrt(rh_l5())                           # over r_h
    return dict(rh=rh_l5(), left=left, g=g, twist=g ** -0.5, spin=SPIN, share=SPIN ** 2 * g, rmin=rmin,
                inner=SPIN / rmin, folds=math.log(g) / 4)


def inner_horizon(a):
    """equal-spin Myers-Perry in five dimensions, r_h -> 1: (r^2 + a^2)^2 = mu r^2; size of the sphere at each root"""
    m = 1 + a * a                                                     # sqrt(mu), so that the outer root is r = 1
    disc = math.sqrt(m * m - 4 * a * a)
    return [math.sqrt(r * r + a * a) for r in ((m - disc) / 2, (m + disc) / 2)]


def patches():
    r = growth()["rmin"]
    ang = math.asin(r)
    reach = r * ang * rh_l5()                                         # in l5
    around = 2 * math.pi ** 2 * (r * rh_l5()) ** 3 / (4 * math.pi / 3 * reach ** 3)
    return dict(angle=ang, reach=reach, around=around)


def widest():
    r = np.linspace(0.01, 0.999, 200001)
    y = r ** 3 * np.sqrt(1 / r ** 2 - 1)
    i = int(np.argmax(y))
    return r[i] ** 2, y[i], math.sqrt(1 / r[i] ** 2 - 1)


def through(delay, b=0.05, shift=0.0):
    """radial light through -f dt^2 + dr^2/f, f = 1 - 1/(r^2 + b^2) (a two-horizon inside, r from + to -): the outside
    time at which it is at r = -R, for entry at time v at r = +R; the poles at the horizons are taken out in closed
    form (principal value), the same for every ray"""
    R, h = 4.0, math.sqrt(1 - b * b)
    x = np.linspace(-R, R, 400001)
    f = 1 - 1 / (x * x + b * b)
    slope = 2 * h / (h * h + b * b) ** 2
    reg = np.where(np.abs(np.abs(x) - h) > 1e-9, 1 / f - (1 / (x - h) - 1 / (x + h)) / slope, 0.0)
    bad = np.abs(np.abs(x) - h) < 2e-4
    reg[bad] = np.interp(x[bad], x[~bad], reg[~bad])
    pv = (math.log((R - h) / (R + h)) - math.log((R + h) / (R - h))) / slope
    path = float(np.sum((reg[1:] + reg[:-1]) / 2) * (x[1] - x[0])) + pv
    if MUT == "shift":
        shift = 0.3
    return delay * (1 + shift) + path


def least(sigma, mass, k=300.0, Lam=0.0):
    """<Y>(0) of BOUNCE-PROOF L6; the mass is an argument only to show that it isn't used"""
    y = math.sqrt(2 / 3) * math.sqrt(k) * math.gamma(0.75) / (math.sqrt(math.pi) * math.sqrt(sigma))
    return y * (1 + mass) if MUT == "mass" else y


def checks():
    out = []
    ok = all(sum(kasner(D)) == 1 and sum(x * x for x in kasner(D)) == 1 for D in range(4, 13))
    out.append(("L1", ok, "Kasner sums 1 and 1 for D = 4 to 12; five: %s" % [str(x) for x in kasner(5)]))
    p = kasner(5)
    tw = [wall(kasner(D), 0, 1, 2) for D in range(4, 13)]
    ok = tw == [F(-2, D - 1) for D in range(4, 13)] and wall(p, 1, 2, 3) == F(1, 2) and wall(p, 1, 0, 2) == F(3, 2)
    out.append(("L2", ok, "twist w = %s in five (grows), squash w = %s (dies)" % (tw[1], wall(p, 1, 2, 3))))
    b = {D: best(D) for D in range(5, 12)}
    ok = all(b[D] < 1e-6 for D in range(5, 11)) and two_values(10) > 0.01 and two_values(9) < 1e-9
    out.append(("L3", ok, "best worst-wall: " + ", ".join("D=%d %.4f" % (D, b[D]) for D in b)
                + "; two-value family D=10 %.4f, D=11 %.4f" % (two_values(9), two_values(10))))
    q = collide(p)
    ok = q == [0, 1, 0, 0] and sum(collide([F(-1, 3), 0, F(2, 3), F(2, 3)])) == 1
    out.append(("L4", ok, "(-1/2, 1/2, 1/2, 1/2) -> %s" % [str(x) for x in q]))
    lo = [F(2, 4) - x for x in p]
    ok = lo == [1, 0, 0, 0] and [F(2, 3) - x for x in kasner(4)] == [1, 0, 0]
    out.append(("L5", ok, "loop rule: -> %s; four dimensions -> [1, 0, 0]" % [str(x) for x in lo]))
    g = growth()
    r1, r2 = inner_horizon(SPIN)
    ok = (1.4e9 < g["rh"] < 1.6e9 and 9e8 < g["g"] < 1.2e9 and 2.8e-5 < g["twist"] < 3.4e-5 and g["share"] < 1e-4
          and abs(r1 / SPIN - 1) < 1e-3 and r1 < 0.01 * g["rmin"])
    out.append(("L6", ok, "r_h = %.3g l5; growth %.3g; twist that wins %.2g; the record's spin %.2g, its share at the "
                "bounce %.1g; an inner horizon would be %.2g of the least radius; %.1f e-folds in mean size"
                % (g["rh"], g["g"], g["twist"], g["spin"], g["share"], r1 / g["rmin"], g["folds"])))
    s = patches()
    rr = np.linspace(0, 0.99, 200001); y = 1 / np.sqrt(1 - rr ** 2)           # d(angle)/dr = 1/(r sqrt(mu/r^2 - 1))
    turn = float(np.sum((y[1:] + y[:-1]) / 2) * (rr[1] - rr[0]))
    ok = abs(s["reach"] / 72 ** 0.25 - 1) < 1e-3 and 1e13 < s["around"] < 1e14 and abs(turn - math.asin(0.99)) < 1e-6
    out.append(("L7", ok, "light's reach at the bounce %.2f l5, %.2g rad; patches round the sphere %.1g (estimate)"
                % (s["reach"], s["angle"], s["around"])))
    r2_, y, stretch = widest()
    ok = abs(r2_ - 2 / 3) < 1e-4 and abs(y - 2 / (3 * math.sqrt(3))) < 1e-8 and abs(stretch - math.sqrt(0.5)) < 1e-4
    tube = [(e["name"], stretch * C * e["write"], stretch * C * e["write"] / e["rh"]) for e in (SMALL, LARGE)]
    out.append(("L8", ok, "r^2 = %.4f r_h^2; tube: " % r2_
                + "; ".join("%s: %.2g m, %.2g r_h" % t for t in tube)))
    t0, t1 = through(0.0), through(7.5)
    out.append(("L9", abs(t1 - t0 - 7.5) < 1e-9, "in 7.5 later, out %.6f later" % (t1 - t0)))
    s1, s2 = least(1e-3, 0), least(1e-3 * 1e6, 0)
    ok = abs((s1 / s2) ** 2 / 1e6 - 1) < 1e-9
    cells = [e["write"] / (e["rh"] / C) for e in (SMALL, LARGE)]
    out.append(("L10", ok, "a million times the length, a million times the curvature x (as 1/Y^2); the fed tube is "
                "%.1g and %.1g clocks long" % tuple(cells)))
    ok = least(0.01, 0.0) == least(0.01, 5.0) > 0
    out.append(("L11", ok, "least radius the same with no mass at all"))
    lg = [2 * math.log10(e["write"] * C / e["rh"] / (2 * math.pi)) - math.log10(2) - 2 * N * LN2 / math.log(10)
          for e in (SMALL, LARGE)]
    out.append(("L12", lg[0] < -1e28, "log10 of the chance: %.3g and %.3g" % tuple(lg)))
    return out


MUTANTS = {"kasner": "a sphere that shrinks at another pace", "wall": "a sign turned in the wall rule",
           "growth": "a twist that fades", "shift": "an inside that changes along the tube",
           "mass": "a least radius that knows the mass"}


def main():
    global MUT
    if "--mutants" in sys.argv:
        bad = 0
        for m, what in MUTANTS.items():
            MUT = m
            failed = [n for n, ok, _ in checks() if not ok]
            print("%-8s %-45s caught by %s" % (m, what, ", ".join(failed) or "NOTHING"))
            bad += not failed
        MUT = None
        print("mutants caught: %d of %d" % (len(MUTANTS) - bad, len(MUTANTS)))
        return bad
    res = checks()
    for n, ok, line in res:
        print("%-4s %s  %s" % (n, "ok  " if ok else "FAIL", line))
    good = sum(ok for _, ok, _ in res)
    print("%d of %d" % (good, len(res)))
    return 0 if good == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
