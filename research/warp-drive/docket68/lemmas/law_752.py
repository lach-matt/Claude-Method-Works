#!/usr/bin/env python3
"""law_752.py -- item 752: is gravity in the bulk exactly Einstein's?

M, 752: "work out whether bulk gravity is exactly Einstein's".  The page is LAW-752.md.  Own code; the longer sums are
law_sums_752.py.  Row B8 has it that the one other term a law of bend alone can have in five dimensions, Gauss and
Bonnet's, is nought on M's 328 (one light cone for every front).

Units: r_h = c = hbar = 1; l5 is the bulk's least length, r_h = 1.5e9 l5; f is the clocks' rate squared.
  L1 (estimate, the usual counting) WHAT NOTHING SWITCHES OFF.  Quantum corrections at the mouth: (l5/r_h)^2 for the
     first term that could be there, (l5/r_h)^3 for one loop of gravity itself.  Against what a cold mouth stands.
  L2 (exact) GAUSS AND BONNET'S TERM GIVES NO COLD MOUTH IN EMPTY SPACE.  The hole of that law has the pull
     r^2/(r^2 + 4 a): never nought, and small only when a is far larger than the mouth: 10^18 times its natural size
     for a third of an empty hole's pull, and 10^20 for a thousandth.
  L3 (exact) A LAW CAN KEEP ONE LIGHT CONE AND NOT BE EINSTEIN'S, with one more field in it.  Stretch Einstein's shape by
     a field, g = F(field) x g_E: every ray is the same ray.  But a ray that only ever closes in g_E may close and open
     again in g.  So 328 alone doesn't force Einstein's law.  It does if gravity is bend and nothing else.
"""
import argparse
import sys

import sympy as sp

MUT = None
RATIO = 1.5e9
STANDS = (3.0e-48, 8.5e-54, 4.7e-55)                                 # share of its weight a cold mouth stands (750)


def l1():
    two, loop = RATIO**-2, RATIO**-3
    if MUT == "none":
        two = loop = 0.
    ok = 1e-19 < two < 1e-18 and 1e-28 < loop < 1e-27 and loop / STANDS[0] > 1e19
    return ok, "at the mouth %.0e and %.0e of the bend; a cold mouth stands %.0e to %.0e of its weight" % (
        two, loop, STANDS[0], STANDS[2])


def l2():
    r, m, a = sp.symbols("r m a", positive=True)
    f = 1 + r**2 / (4 * a) * (1 - sp.sqrt(1 + 16 * a * m / r**4))    # static, round, empty; a = Gauss and Bonnet's
    #  field equation, first integral: r^2 (1 - f) + 2 a (1 - f)^2 = 2 m
    first = sp.simplify(sp.expand(r**2 * (1 - f) + 2 * a * (1 - f)**2 - 2 * m))
    plain = sp.simplify(sp.limit(f, a, 0) - (1 - 2 * m / r**2))
    face = sp.solve(sp.Eq(r**2 + 2 * a, 2 * m), m)[0]                # f = 0
    # pull k = f'/2, with the face at r; from the first integral differentiated at f = 0
    fp = sp.symbols("fp")
    k = sp.solve(sp.diff(r**2, r) - (r**2 + 4 * a) * fp, fp)[0] / 2 * r
    want = r**2 / (r**2 + 4 * a)
    if MUT == "cold":
        want = (r**2 - 4 * a) / r**2
    direct = sp.simplify(sp.diff(f, r).subs(m, face) / 2 * r - want)
    num = [abs(direct.subs({r: 1, a: v}).evalf()) for v in (sp.Rational(1, 10), sp.Rational(3, 2), 40)]
    ok = first == 0 and plain == 0 and sp.simplify(k - want) == 0 and max(num) < 1e-9
    need = 0.25 * (1 / 1e-3 - 1) * RATIO**2                          # for a pull of a thousandth, in l5^2
    return ok and need > 1e20, ("pull r^2/(r^2 + 4a), nought for no a; a thousandth of an empty hole's asks "
                                "a = %.0e l5^2" % need)


def l3():
    x, s = sp.symbols("x s", real=True)
    t = sp.symbols("t", real=True)
    A, B, F = (sp.Function(n, positive=True)(x) for n in "ABF")
    # rays: ds^2 = 0 is untouched by F
    dt = sp.symbols("dt")
    gE = -A * dt**2 + B
    rays = sp.simplify(sp.solve(gE, dt)[0] - sp.solve(sp.expand(F * gE), dt)[0]) == 0
    # a shape where spheres only ever shrink along the ray, stretched by a field: they shrink and grow again
    RE = sp.exp(-x)                                                  # closes for ever
    stretch = sp.cosh(x) * sp.exp(x)                                 # square root of F
    if MUT == "stiff":
        stretch = sp.Integer(1)
    R = sp.simplify(RE * stretch)
    shut = sp.diff(RE, x)
    turns = sp.diff(R, x).subs(x, -1) < 0 and sp.diff(R, x).subs(x, 1) > 0
    ok = rays and shut.subs(x, 0) < 0 and shut.subs(x, 5) < 0 and bool(turns)
    return ok, "the rays stay; spheres that only shrink in Einstein's shape shrink and grow again in the stretched one"


CHECKS = [("L1", l1), ("L2", l2), ("L3", l3)]
MUTANTS = [("none", "L1"), ("cold", "L2"), ("stiff", "L3")]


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
