#!/usr/bin/env python3
"""table_746.py -- item 746: the five readings and the cold bounce stay on the table.  What does keeping each one ask?

M, 746: "the five readings and the cold bounce are still on the table. We're so close to defining what our corridor is
and I don't want to rule anything out yet."  The page is ON-THE-TABLE-746.md.

T1 to T4 use item 744's logic (cypher-laws-2026-12-25/consistent.py): a law is "if its needs, then what it gives", the
trip is taken as given, M's rulings are wishes, and four common assumptions are named.  Here the assumptions are let go
one by one and in groups, and each way out is asked what it keeps.  As sure as those laws and readings are.
  T1  With the four assumptions no way out keeps all five readings.
  T2  All five can stand together if two assumptions go (the bulk's law is local; the light climbs a hill at position n)
      and with them the inside, its turn and the mouth's fixed size.  That is the one face.
  T3  If all of M's other rulings are kept and the four assumptions too, all five readings go.  That is the cold bounce.
  T4  In between: without those two assumptions a bounce with a narrow throat keeps three of the five.
T5 to T7 draw each object as a stream (HORIZON-GLOW-745.md): f along the corridor, R^2 = x^2 + w^2, y = R^2 - 1, the
mouth's radius 1, v = sqrt(1 - f) against light's speed.
  T5 (exact) The pull at each mouth: sqrt(1 - w^2) for today's bounce, nought for the other three.
  T6 (computed) The stream in the middle, at w = 0.6: 1.67, 1.23, 0.68; the one face 1.
  T7 (exact) Far off all four pull alike: f = 1 - 1/R^2 + smaller.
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

FIVE = ("C06", "C13", "C17", "C25", "C27")
MUT = None
X, W = sp.symbols("x w", positive=True)
Y = X**2 + W**2 - 1


def shapes():
    s = {"today's bounce": 1 - 1 / (X**2 + W**2), "cold bounce": Y**3 / ((1 + Y) * (1 + Y**2)),
         "cold room": Y**2 / (1 + Y + Y**2), "one face": (1 - 1 / (X**2 + W**2)).subs(W, 1)}
    if MUT == "warm":
        s["cold bounce"] = Y / (1 + Y)
    if MUT == "light":
        s["cold room"] = Y**2 / (1 + 2 * Y + Y**2)
    return s


def ways(off=()):
    read = lambda n: json.load(open(os.path.join(LAWS, n), encoding="utf-8"))
    laws, conds = read("laws.json"), read("conditions.json")
    if MUT == "nolaw":
        laws = [x for x in laws if x["id"] != "L31"]                  # "a throat as wide as the mouth leaves no inside"
    v, hard, wish = K.build(laws, conds, usual=[u for u in K.USUAL if u not in off])
    clash, give = K.groups(v, hard, wish)
    name = {c["id"]: c["short"] for c in conds}
    return clash, give, name


def say(g, name):
    return ", ".join(name[i] for i in g)


def t1():
    clash, give, name = ways()
    keep = [g for g in give if not set(g) & set(FIVE)]
    off = ("C122",) if MUT == "hill" else ()
    if off:
        keep = [g for g in ways(off)[1] if not set(g) & set(FIVE)]
    return len(clash) == 6 and len(give) == 8 and not keep, "%d knots, %d ways out, %d that keep all five" % (
        len(clash), len(give), len(keep))


def t2():
    _, give, name = ways(("C03", "C122"))
    keep = [g for g in give if not set(g) & set(FIVE)]
    one = {"there is an inside", "the size stays", "the inside turns"}
    ok = len(keep) == 1 and {name[i] for i in keep[0]} == one
    # neither assumption alone is enough without a price more
    hill = [g for g in ways(("C122",))[1] if not set(g) & set(FIVE)]
    law = [g for g in ways(("C03",))[1] if not set(g) & set(FIVE)]
    ok = ok and not law and len(hill) == 1 and "one light cone" in {name[i] for i in hill[0]}
    return ok, "goes with all five kept: " + "; ".join(say(g, name) for g in keep)


def t3():
    _, give, name = ways()
    only = [g for g in give if set(g) <= set(FIVE)]
    return len(only) == 1 and set(only[0]) == set(FIVE), "goes when M's other rulings all stay: " + "; ".join(
        say(g, name) for g in only)


def t4():
    _, give, name = ways(("C03", "C122"))
    only = [g for g in give if set(g) <= set(FIVE)]
    ok = len(only) == 1 and set(only[0]) == {"C13", "C25"}
    return ok, "goes from the five: " + "; ".join(say(g, name) for g in only)


def t5():
    out, ok = {}, True
    for n, f in shapes().items():
        face = sp.S(0) if n == "one face" else sp.sqrt(1 - W**2)
        out[n] = sp.simplify((sp.diff(f, X) / 2).subs(X, face))
    ok = sp.simplify(out["today's bounce"] - sp.sqrt(1 - W**2)) == 0
    ok = ok and all(out[n] == 0 for n in ("cold bounce", "cold room", "one face"))
    return ok, "; ".join("%s: %s" % i for i in out.items())


def t6():
    out = {}
    for n, f in shapes().items():
        out[n] = float(sp.sqrt(1 - f.subs({X: 0, W: sp.Rational(3, 5)})))
    ok = all(abs(out[n] - q) < 0.006 for n, q in (("today's bounce", 1.667), ("cold bounce", 1.231),
                                                  ("cold room", 0.684), ("one face", 1.0)))
    return ok, "; ".join("%s: %.2f" % i for i in out.items())


def t7():
    ok = True
    for f in shapes().values():
        ok = ok and sp.limit((1 - f) * X**2, X, sp.oo) == 1
    return ok, "(1 - f) R^2 goes to 1 for all four"


def profile(name, w, xs):
    """the stream along the corridor, for the drawing"""
    f = sp.lambdify(X, shapes()[name].subs(W, w), "math")
    return [math.sqrt(max(0.0, 1 - f(x))) for x in xs]


CHECKS = [("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4), ("T5", t5), ("T6", t6), ("T7", t7)]
MUTANTS = [("hill", "T1"), ("nolaw", "T2"), ("nolaw", "T3"), ("nolaw", "T4"), ("warm", "T5"), ("warm", "T6"),
           ("light", "T7")]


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
