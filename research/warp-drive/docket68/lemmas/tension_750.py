#!/usr/bin/env python3
"""tension_750.py -- item 750: where the tension comes from; nothing lost, nothing gained; light, matter, information.

M, 750: "Continue, and work out where the tension comes from"; "in a one way corridor, nothing from position n should
be lost, and we should gain nothing other than quantum field information that adjusts for the potential absence of the
geometry leaving our spacetime"; and how light passes a black mouth, and a wormhole that no matter can.  The page is
TENSION-750.md, and for T4 LIGHT-750.md.  Own code; the rule at a face is cold_748.py C1.

Units: hbar = c = 1; r the mouth's radius; five dimensions.  E(r) = 3 pi r^2/(8 G5), S(r) = 2 pi^2 r^3/(4 G5), the heat
of an empty mouth T0 = 1/(2 pi r).
  T1 (exact) THE BUDGET.  At a still round face, heat times the room gained along the way, and the pull of what runs
     through, add up to the same sum always:  T dS/dx + F = dE/dr = 2 E/r.  An empty mouth pays all of it with its heat.
     A cold one has no heat and has to be paid by what runs through.
  T2 (exact) FOR EACH SHARED BIT.  F r = 3 T0 S r = (3/2 pi) S: 0.477 hbar c/r^2 for each nat, 0.331 for each bit.
  T3 (exact, a likeness) An entangled pair of opposite charges joined by a string in strongly coupled matter has the
     entropy sqrt(q)/3 and the string's pull sqrt(q)/(2 pi L^2) (recalled): the same 3/(2 pi).  For one string more
     through our mouth the area law gives three times the entropy, and so 1/(2 pi).  The likeness is in the sum only.
  T4 (exact) THE BOOKS OF EACH UNIVERSE.  A quantum W goes from outside our mouth into it, and out of theirs.  What each
     universe weighs from far off stays: it is the mouth's weight that shifts.  With a debt made here and sent along,
     W stays here outside, both mouths keep their weight, and what comes out there weighs nought on balance.
     (With ordinary light that is no light at all: light_750.py, L1.)
"""
import argparse
import math
import sys

import sympy as sp

MUT = None


def t1():
    G, x, k, rho = sp.symbols("G x k rho", positive=True)
    R = sp.Function("R", positive=True)(x)
    S = 2 * sp.pi**2 * R**3 / (4 * G)
    heat = k / (2 * sp.pi) * sp.diff(S, x)
    pull = rho * 2 * sp.pi**2 * R**3
    if MUT == "heat":
        heat = 2 * heat
    # the rule at a face (cold_748 C1): k R R' = 1 - (8 pi G/3) rho R^2
    k_ = (1 - 8 * sp.pi * G * rho * R**2 / 3) / (R * sp.diff(R, x))
    r = sp.symbols("r", positive=True)
    dE = sp.diff(3 * sp.pi * r**2 / (8 * G), r).subs(r, R)
    left = sp.simplify((heat + pull).subs(k, k_) - dE)
    return left == 0, "heat x room gained + pull = dE/dr = 2 E/r at every still round face, warm or cold"


def t2():
    G, r = sp.symbols("G r", positive=True)
    E = 3 * sp.pi * r**2 / (8 * G)
    S = 2 * sp.pi**2 * r**3 / (4 * G)
    F = 2 * E / r
    T0 = 1 / (2 * sp.pi * r) if MUT != "warm" else 1 / (sp.pi * r)
    ok = sp.simplify(F - T0 * sp.diff(S, r)) == 0
    each = sp.simplify(F * r**2 / S)
    return ok and each == 3 / (2 * sp.pi), "for each nat %s = %.3f, for each bit %.3f hbar c/r^2" % (
        each, float(each), float(each) * math.log(2))


def t3():
    G, F, q = sp.symbols("G F q", positive=True)
    r = 4 * G * F / (3 * sp.pi)                                     # the size a cold mouth has for the pull F
    S = sp.simplify(2 * sp.pi**2 * r**3 / (4 * G))
    mean, edge = sp.simplify(F * r**2 / S), sp.simplify(r**2 / sp.diff(S, F))
    if MUT == "edge":
        edge = mean
    pair = (sp.sqrt(q) / (2 * sp.pi)) / (sp.sqrt(q) / 3)
    ok = sp.simplify(mean - pair) == 0 and sp.simplify(edge - 1 / (2 * sp.pi)) == 0
    return ok, "pull over entropy: the whole mouth %s, the pair %s, one string more %s" % (mean, sp.simplify(pair), edge)


def t4():
    M1, M2, W = sp.symbols("M1 M2 W", positive=True)
    # (light outside, debt's other half left outside, mouth) for each universe, before and after
    plain = {"ours": ((W, 0, M1), (0, 0, M1 + W)), "theirs": ((0, 0, M2), (W, 0, M2 - W))}
    #  the debt -W is made here: as much is left behind; +W and -W go in, and come out there
    paired = {"ours": ((W, 0, M1), (0, W if MUT != "free" else 0, M1)), "theirs": ((0, 0, M2), (W - W, 0, M2))}
    same = lambda d: all(sp.simplify(sum(a) - sum(b)) == 0 for a, b in d.values())
    shift = [sp.simplify(d["ours"][1][2] - d["ours"][0][2]) for d in (plain, paired)]
    return same(plain) and same(paired) and shift == [W, 0], (
        "each universe's weight from far off stays in both; our mouth gains %s with plain light, %s with the debt" % (
            shift[0], shift[1]))


CHECKS = [("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4)]
MUTANTS = [("heat", "T1"), ("warm", "T2"), ("edge", "T3"), ("free", "T4")]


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
