#!/usr/bin/env python3
"""two_faces_747.py -- item 747: does the one face only look like one, and is it two?

M, 747: "The one face seems to be what we are look for, but im thinking it only looks like one face when it is in fact
two faces".  The page is TWO-FACES-747.md.

Units: the mouth's radius 1, a clock its light time, c = 1.  Along the corridor R^2 = x^2 + w^2, w the throat, and
b = sqrt(1 - w^2).  The plain family (738, 742): f = 1 - 1/R^2.  Two faces at x = -b and b for w < 1, one at w = 1.
  F1 (exact) THE ROOM BETWEEN THEM DOESN'T CLOSE.  By the clock of one who drifts from the one face to the other the
     time is 2 E(b), E the complete elliptic integral.  It is 2 clocks for a narrow throat and pi for one that is all
     but as wide as the mouth.  It is longest just where the two look like one.
  F2 (exact) IT IS THERE ONLY FOR ONE WHO DRIFTS.  Whoever falls in with the energy e (over its rest energy) is through
     in 2 atan(b/e) clocks or less, near w = 1: hardly any time.  Light notices nothing at all.
  F3 (computed) WHEN THEY LOOK LIKE ONE.  The throat is narrower than the mouth by 1 - w.  Two things can show each other
     nothing below l5 (551, 745), l5 = 6.7e-10 mouths.  So from b = 3.7e-5 down no one can tell the widths apart.
  F4 (exact, a fixed throat) THE README OPENS THEM.  Light of the share D of E in it moves the faces to
     x^2 = (1+D)^2 - 1 on this shape's own rule (R_h = 1 + D/2 for small D): the pull is sqrt(D) for small D.  One
     quantum of light, D = 2.4e-28, gives 1.6e-14.  A write asks for less than 1e-25 to 1e-29.
  F5 (exact, 744's logic with one law read again) TWO KNOTS OPEN.  "A throat as wide as the mouth leaves no inside" is
     so at w = 1 and nowhere else.  With it read so, the wide throat stands beside an inside and a turn.  Four knots
     are left of six, and all five readings can stand with an inside and a turn.
  F6 (exact) THE TURN IS STILL THERE, AND SLIGHT.  Between the faces light's spheres shrink and grow again.  Their rate
     goes from -b to b, of -1 to 1 for the whole way.  The rest of the turn lies outside the faces.
  F7 (exact) COLD ONES.  The cold bounce, f = y^3/((1+y)(1+y^2)), y = R^2 - 1, has two faces for every w < 1 with no pull
     at either, and its curve goes over into one with a single face as w goes to 1.  The one who drifts never gets from
     face to face in a finite time there, the light does.
  F8 (exact) THE ROOM IS LONG THE OTHER WAY.  Inside, t runs along the corridor, without end.  So a write of any length
     is all inside at one moment of the room, for every w < 1.  At w = 1 there is no such moment.
Not covered: what the bulk's quantum law makes of a depth below l5.  What keeps two such faces cold isn't known.
"""
import argparse
import json
import math
import os
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
LAWS = os.path.join(HERE, "..", "cypher-laws-2026-12-25")
sys.path.insert(0, LAWS)
import consistent as K                                                                                   # noqa: E402

MUT = None
FIVE = {"C06", "C13", "C17", "C25", "C27"}


def quad(g, a, b, n=4000):
    h = (b - a) / n
    return h * sum(g(a + (i + 0.5) * h) for i in range(n))


def room(w):
    """the longest time from face to face, x = b sin q"""
    b = math.sqrt(1 - w * w)
    if MUT == "closes":
        return quad(lambda q: b * math.sqrt(1 - (b * math.cos(q)) ** 2), -math.pi / 2, math.pi / 2)
    return quad(lambda q: math.sqrt((b * math.sin(q)) ** 2 + w * w), -math.pi / 2, math.pi / 2)


def ell(b):
    """the complete elliptic integral E(b) by its own series of means"""
    a, g, s, p = 1.0, math.sqrt(1 - b * b), 0.0, 1.0
    c = b
    s = c * c / 2
    while abs(c) > 1e-15:
        a, g, c = (a + g) / 2, math.sqrt(a * g), (a - g) / 2
        s += p * c * c
        p *= 2
    return math.pi / (2 * a) * (1 - s)


def f1():
    ws = (0.01, 0.3, 0.6, 0.95, 0.999, 1 - 1e-9)
    t = [room(w) for w in ws]
    want = [2 * ell(math.sqrt(1 - w * w)) for w in ws]
    ok = all(abs(x - y) < 1e-5 for x, y in zip(t, want)) and all(x < y for x, y in zip(t, t[1:]))
    return ok and abs(t[0] - 2) < 2e-3 and abs(t[-1] - math.pi) < 1e-5, "throat: clocks  " + ", ".join(
        "%g: %.3f" % i for i in zip(ws, t))


def f2():
    out, ok = [], True
    b = 1e-3
    w = math.sqrt(1 - b * b)
    for r in (0.0, 0.1, 1.0, 10.0):
        e = r * b if MUT != "slow" else 0.0
        g = lambda q: b * math.cos(q) / math.sqrt(e * e + b * b * math.cos(q) ** 2 / (w * w + (b * math.sin(q)) ** 2))
        t = quad(g, -math.pi / 2, math.pi / 2)
        want = math.pi if r == 0 else 2 * math.atan(1 / r)
        ok = ok and abs(t - want) < 2e-3
        out.append("e = %g b: %.3f" % (r, t))
    return ok, "; ".join(out)


def f3():
    l5 = 1 / 1.5e9
    if MUT == "nofloor":
        l5 = 0.0
    b = math.sqrt(1 - (1 - l5) ** 2)
    return 3.6e-5 < b < 3.8e-5, "1 - w below %.1e: pull below %.1e" % (l5, b)


def f4():
    D, x = sp.symbols("D x", positive=True)
    # the shape with more in it: f = 1 - (1 + D)/R^2 with E ~ r_h^2, throat 1
    m = 1 + D if MUT != "weightless" else sp.S(1)
    f = 1 - m / (x**2 + 1)
    face = sp.sqrt(m - 1)
    pull = sp.simplify((sp.diff(f, x) / 2).subs(x, face)) if m != 1 else sp.S(0)
    lead = sp.limit(pull / sp.sqrt(D), D, 0)
    one = float(pull.subs(D, sp.Float("2.4e-28"))) if m != 1 else 0.0
    return lead == 1 and abs(one / 1.55e-14 - 1) < 0.02, "pull %s; one quantum %.1e" % (pull, one)


def f5():
    read = lambda n: json.load(open(os.path.join(LAWS, n), encoding="utf-8"))
    laws, conds = read("laws.json"), read("conditions.json")
    name = {c["id"]: c["short"] for c in conds}
    if MUT != "asitwas":
        laws = [x for x in laws if x["id"] != "L31"]
    out = []
    for off in ((), ("C03", "C122")):
        v, hard, wish = K.build(laws, conds, usual=[u for u in K.USUAL if u not in off])
        clash, give = K.groups(v, hard, wish)
        out.append((clash, give))
    c0, g0 = out[0]
    c1, g1 = out[1]
    keep = [g for g in g1 if not set(g) & FIVE]
    ok = len(c0) == 4 and len(c1) == 1 and len(keep) == 1 and [name[i] for i in keep[0]] == ["the size stays"]
    held = {"throat as wide as the mouth", "there is an inside", "the inside turns"}
    ok = ok and not any(name[i] in held for g in g0 for i in g)
    return ok, "%d knots of 6; without a local law and the hill at n %d; what then goes with all five kept: %s" % (
        len(c0), len(c1), "; ".join(", ".join(name[i] for i in g) for g in keep))


def f6():
    x, b = sp.symbols("x b", positive=True)
    R = sp.sqrt(x**2 + 1 - b**2)
    rate = sp.simplify(sp.diff(R, x).subs(x, b))
    if MUT == "allin":
        rate = rate / b
    far = sp.limit(sp.diff(R, x), x, sp.oo)
    return sp.simplify(rate - b) == 0 and far == 1, "rate at the faces -b, b; far off -1, 1"


def f7():
    x, w = sp.symbols("x w", positive=True)
    y = x**2 + w**2 - 1
    p = 3 if MUT != "warm" else 1
    f = y**p / ((1 + y) * (1 + y**2))
    face = sp.sqrt(1 - w**2)
    pull = sp.simplify((sp.diff(f, x) / 2).subs(x, face))
    inside = f.subs({x: 0, w: sp.Rational(3, 5)}) < 0
    one = sp.simplify(f.subs(w, 1) - x**(2 * p) / ((1 + x**2) * (1 + x**4))) == 0
    # the drifting one's time near a face goes as the integral of s^(-3/2): no end
    s = sp.symbols("s", positive=True)
    lead = sp.limit(-f.subs(x, face - s) / s**3, s, 0)
    ok = pull == 0 and bool(inside) and one and lead.is_finite and lead != 0
    return ok, "pull %s; f near a face goes as s^3" % pull


def f8():
    x, w = sp.symbols("x w", positive=True)
    f = 1 - 1 / (x**2 + w**2)
    if MUT == "shut":
        f = f**2
    mid = sp.simplify(f.subs(x, 0))                                 # the metric along t there is -f: a length if f < 0
    ok = all(mid.subs(w, q) < 0 for q in (sp.Rational(1, 10), sp.Rational(9, 10), 1 - sp.Rational(1, 10**50)))
    ok = ok and mid.subs(w, 1) == 0
    long = sp.sqrt(-mid)
    return bool(ok), "a write of T clocks lies at the room's middle moment, T %s long; at w = 1 that moment is a face" % (
        long)


CHECKS = [("F1", f1), ("F2", f2), ("F3", f3), ("F4", f4), ("F5", f5), ("F6", f6), ("F7", f7), ("F8", f8)]
MUTANTS = [("closes", "F1"), ("slow", "F2"), ("nofloor", "F3"), ("weightless", "F4"), ("asitwas", "F5"),
           ("allin", "F6"), ("warm", "F7"), ("shut", "F8")]


def run():
    good = True
    for k, fn in CHECKS:
        r = fn()
        good = good and bool(r[0])
        print("%s %s  %s" % ("ok  " if r[0] else "FAIL", k, r[1]))
    return good


def mutants():
    global MUT
    fns, good = dict(CHECKS), True
    for m, k in MUTANTS:
        MUT = m
        r = fns[k]()
        MUT = None
        print("%s mutant %s at %s" % ("caught" if not r[0] else "MISSED", m, k))
        good = good and not r[0]
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    sys.exit(0 if (mutants() if a.mutants else run()) else 1)
