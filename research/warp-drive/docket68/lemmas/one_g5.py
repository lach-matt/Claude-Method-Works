#!/usr/bin/env python3
"""one_g5.py -- item 702 (work on what is open): has every cell of the bulk the same bulk gravity, G5?

The map's list had it open at 700: "It is carried and not derived."  The record had called it a reading of the board's
and "not a result" (p2_gravity.py).  It held two side by side: one G5 for all (H-ONE-G5, item 186), and one for each
universe (H-G5-PER-UNIVERSE, the board's reading of 226).

  G0 (read) M's words: 212, one bulk with our universe a cell of it; 226, a position's own values; 656, the leak and
     the strength of gravity are the same constant; 638, the shape with three walls.
  G1 (computed, exact) The curvature side of Einstein's law has no source of its own: its divergence is nothing for any
     metric (checked on a five-dimensional metric whose three functions depend on time and depth in any way).
  G2 (computed, exact) So if the law were G_ab = 8 pi G(x) T_ab with energy conserved, then T_ab d^a G = 0.  The bulk's
     vacuum energy alone is -rho g_ab, which has no direction in which it vanishes.  So in one connected bulk that
     obeys Einstein's law its gravity is one number.  A wall's own energy makes the same demand inside it.  (If the vacuum
     energy is counted on the curvature side, an empty stretch makes no demand by itself.  But then a G that varies
     bends the bulk by its own slope, and the law is no longer Einstein's.)
  G3 (computed, exact) In the shape of 638 that number is the eight-dimensional one, G8.  A cell's G5 is what is left
     after its three walls: with reaches a1, a2, a3 it is G8/((2/15) a1 a2 a3).  And the bulk bends inward by one
     constant everywhere (641, ell_pull T2): 1/l^2 + 1/a1^2 + 1/a2^2 + 1/a3^2 is the same for every cell.  So:
     - a cell whose three walls are alike, as ours are, has our G5, but for one part in 10^37 or less;
     - a cell whose walls are unlike has a weaker one.  None in our bulk has a stronger one.
  G4 (computed, exact) Of the twelve universes the record worked, nine have a G5 of their own, and in all nine it is
     stronger than ours (bulk5_index).  They can't be cells of our bulk with the numbers they have.  M's eight positions
     all have ours.
  G5 (computed, exact) What follows for a cell with alike walls: G_n l_n = G l.  Its bend goes exactly as its gravity,
     k_n/k = G_n/G, so B6's words hold with G5_n/G5 = 1, and M's 656 holds from cell to cell.
  G6 (computed, exact) And a small hole's two faces are then alike, whatever G is there.  Its size, energy and clock go
     by N, hbar, c and G5 alone, the same at both ends (hbar and c shared, 225 A).  What differs is only of order
     (r_h/l_n)^2.  With unlike walls the far face is smaller, by the cube root of G5_n/G5.  A large hole's faces go by G
     and l, and do differ.

  So "a bounce between two unlike worlds" is not needed at the small end for any cell of our bulk with alike walls, and
not for d(n) alone (691).  A body's hole is a small one.

GIVEN UP.  The board's reading H-G5-PER-UNIVERSE, for cells of our bulk with alike walls.  M's 226, 227 and 330 don't ask
for it: they give position 2 its own G, tension, offset and Planck length, and it has all of them with l_n = l G/G_n.

ASSUMED.  638's shape, and that our three walls are alike (637, 667).  If gravity's strength were itself a field, the law
would have one more force in it, and row B8 says that it is Einstein's.  A bulk with no connection to ours could have its
own; by 212 there is none.

python3 one_g5.py [--selftest | --mutants]
"""
import math
import os
import random
import re
import sys
from fractions import Fraction as Fr

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bulk5_index as b5  # noqa: E402

MUT = {}
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
WORDS = ("Our universe is a cell in the bulk index", "Its own values", "both, they are the same", "adopt this shape")
HBAR, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11
BODY, EXAMPLE = 1.088e29, 2742570311524972
EIGHT = {"x(n)": (1, 1), "y(n)": (1, 1), "z(n)": (1, 1), "a(n)": (1, 1), "b(n)": (1, 1), "c(n)": (1, 1),
         "d(n)": (Fr(1, 2), 1), "e(n)": (1, 1)}                   # G and G5 there over ours (691, 692)


def words():
    with open(RULINGS, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", f.read())
    return [w for w in WORDS if w not in text]


def curvature():
    """G1: the divergence of the Einstein tensor of ds2 = -a(t,y)^2 dt2 + b(t,y)^2 dx2 + n(t,y)^2 dy2"""
    t, x1, x2, x3, y = q = sp.symbols("t x1 x2 x3 y")
    a, b, n = (sp.Function(s)(t, y) for s in "abn")
    g = sp.diag(-a ** 2, b ** 2, b ** 2, b ** 2, n ** 2)
    gi = g.inv()
    rng = range(5)
    gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], q[k]) + sp.diff(g[l, k], q[j]) - sp.diff(g[j, k], q[l])) for l in rng) / 2
             for k in rng] for j in rng] for i in rng]
    ric = sp.zeros(5)
    for j in rng:
        for k in rng:
            ric[j, k] = sum(sp.diff(gam[i][j][k], q[i]) - sp.diff(gam[i][j][i], q[k]) + sum(
                gam[i][i][m] * gam[m][j][k] - gam[i][k][m] * gam[m][j][i] for m in rng) for i in rng)
    ein = ric if MUT.get("ricci") else ric - g * sum(gi[i, i] * ric[i, i] for i in rng) / 2
    mix = gi * ein
    out = []
    for k in (0, 4):
        out.append(sum(sp.diff(mix[i, k], q[i]) for i in rng) + sum(
            gam[i][i][m] * mix[m, k] - gam[m][i][k] * mix[i, m] for i in rng for m in rng))
    pt = {a: sp.Rational(3, 2) + sp.sin(t) * y ** 2 + t * y, b: 2 + t ** 2 * y - y ** 3 / 3, n: 3 + t * y - sp.cos(y)}
    vals = [sp.N(e.subs(pt).doit().subs({t: sp.Rational(1, 3), y: sp.Rational(2, 5)}), 30) for e in out]
    return max(abs(v) for v in vals)


def constant():
    """G2: the directions d^a G allowed by T_ab d^a G = 0, for the vacuum energy, for a wall's, and for dust (a wall's
    push across it is nothing at one depth at most, its middle, so the number is one there too)"""
    rho, s = sp.symbols("rho s", positive=True)
    g = sp.diag(-1, 1, 1, 1, 1)
    wall = sp.diag(rho + s, -rho - s, -rho - s, -rho - s, s - rho)            # a field with a slope across, at a height
    return len((-rho * g).nullspace()), len(wall.nullspace()), len(sp.diag(rho, 0, 0, 0, 0).nullspace())


def walls(tries=4000, seed=702):
    """G3: gravity's weight over three walls of unlike reach, and the strongest G5 among cells with one inward bend"""
    w1, w2, w3, a1, a2, a3 = sp.symbols("w1 w2 w3 a1 a2 a3", positive=True)
    f = 1 + w1 / a1 + w2 / a2 + w3 / a3
    inner = sp.integrate(f ** -6, (w1, 0, sp.oo), conds="none")
    inner = sp.integrate(sp.simplify(inner), (w2, 0, sp.oo), conds="none")
    weight = sp.simplify(8 * sp.integrate(sp.simplify(inner), (w3, 0, sp.oo), conds="none"))
    rng, best = random.Random(seed), 0.0
    for _ in range(tries):
        q = [rng.random() for _ in range(3)]
        tot = sum(q) if not MUT.get("free") else 1.0
        reach = [math.sqrt(tot / (3 * v)) if v else float("inf") for v in q]  # 1/a^2 shares; ours are 1, 1, 1
        best = max(best, 1 / math.prod(reach))
    return sp.simplify(weight - sp.Rational(2, 15) * a1 * a2 * a3) == 0, best


def worked():
    """G4: the record's twelve: how many, how many with a G5 other than ours, how many of those have a stronger one"""
    own = [b5.exps_gs(g, s)["G5"] for _n, (_l, g, s) in b5.TWELVE.items()]
    return len(own), sum(e != 0 for e in own), sum(e > 0 for e in own), [n for n, v in EIGHT.items() if v[1] != 1]


def face(bits, g5):
    """a small hole that holds `bits`: radius and energy (C2, G1)"""
    r = (2 * bits * math.log(2) * g5 * HBAR / C ** 3 / math.pi ** 2) ** (1 / 3)
    return r, 3 * math.pi * C ** 4 * r * r / (8 * g5)


def faces(ell=10.607e-6, ratio=0.5):
    """G6: position n's face over ours where G is `ratio` of ours: size, energy, and what is left out"""
    g5 = G * ell
    g5n = g5 * (ratio ** 0.5 if MUT.get("own") else 1)
    small = {}
    for name, bits in (("body", BODY), ("example", EXAMPLE)):
        ours, theirs = face(bits, g5), face(bits, g5n)
        small[name] = (theirs[0] / ours[0], theirs[1] / ours[1], (ours[0] / (ell / ratio)) ** 2)
    reach = 6 * (g5 * HBAR / C ** 3) ** (1 / 3)
    return small, 1 / math.sqrt(ratio), (reach / 0.667e-9) ** 2


def compute():
    k, gn, g5 = sp.symbols("k G_n G5", positive=True)
    return {"words": words(), "curv": curvature(), "null": constant(), "walls": walls(), "worked": worked(),
            "bend": sp.simplify((gn / g5) / (sp.Symbol("G", positive=True) / g5)), "faces": faces()}


def checks(o):
    r = [("G0", "read", "M's words 212, 226, 638 and 656: %d missing" % len(o["words"]), not o["words"])]
    r.append(("G1", "computed, exact", "the divergence of the curvature side, at a general point: %.0e" % o["curv"],
              o["curv"] < 1e-20))
    r.append(("G2", "computed, exact", "directions in which gravity's strength may vary: %d beside vacuum energy, %d "
              "inside a wall, %d in still dust alone" % o["null"], o["null"][:2] == (0, 0) and o["null"][2] == 4))
    exact, best = o["walls"]
    small, large, off = o["faces"]
    r.append(("G3", "computed, exact", "the weight over three walls is (2/15) a1 a2 a3: %s; the strongest G5 among 4000 "
              "cells of one bulk is %.3f of ours; alike walls leave at most %.0e" % (exact, best, off),
              exact and 0.9 < best <= 1 + 1e-12 and off < 1e-20))
    n, own, more, eight = o["worked"]
    r.append(("G4", "computed, exact", "%d of the record's %d worked universes have a G5 of their own, %d of them "
              "stronger than ours; of the eight positions, %d" % (own, n, more, len(eight)),
              (n, own, more, eight) == (12, 9, 9, [])))
    r.append(("G5", "computed, exact", "with our G5 the bend goes as %s" % o["bend"], str(o["bend"]) == "G_n/G"))
    r.append(("G6", "computed, exact", "with half our G there, a body's far face is %.6f of ours in size and %.6f in "
              "energy (left out: %.0e); a large hole's is %.3f" % (small["body"] + (large,)),
              all(abs(v[0] - 1) < 1e-12 and abs(v[1] - 1) < 1e-12 and v[2] < 1e-15 for v in small.values())))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """ricci: the wrong curvature on the left of the law; free: cells whose inward bend is not one constant; own:
    position n with a G5 of its own"""
    caught = 0
    for m, tag in (("ricci", "G1"), ("free", "G3"), ("own", "G6")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
