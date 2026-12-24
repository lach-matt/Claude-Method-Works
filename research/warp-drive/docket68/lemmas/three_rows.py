#!/usr/bin/env python3
"""three_rows.py -- item 700: new wording for rows B4a, B5a and B6 (and one phrase of B7), drafted for M to rule on, and
what each draft rests on.

The three don't hold as worded since 684 and 686 (ROWS-684.md).  Each spoke of position 2's plane lying on ours, or of a
stretch of bulk joining the two.  M, 684: position n needn't share our surface or our gravity.  M, 686: what joins the
positions is entanglement.  M, 693: the other end is whatever we choose to entangle to.

  B4a: "the global bulk's shape: each position's bulk, both sides of its plane, has one end; two positions in one
     universe are joined through their one bulk with no horizons until the opening"
  B5a: "positivity on each plane: our plane's stress, and that of any position n's plane that holds its own gravity, each
     meets B5'a's condition by itself"
  B6: "k's ratio fixed by the work: between alike sides, k_n/k = (G_n/G)/(G5_n/G5); one half for d(n), with our G5"
  B7: "formation: before the opening the positions are joined with no horizons: through the bulk within one universe, by
     entanglement between universes (686, 689)"

  W1 (computed, exact) B5a.  A plane whose sides bend by k1 and k2 and shrink away from it carries the push
     3(k1 + k2)/kappa^2, above nothing for any k1, k2 > 0, whoever else has a plane somewhere.  A ray that crosses it
     gathers (push + rho) k_y^2 + (rho + p) k_space^2, B5'a's own form for one plane alone.  The matter's half of the
     condition is B5pu's, B5px's and pointwise.py's, unchanged.
  W2 (computed, exact) "That holds its own gravity" is needed.  A plane holds gravity by itself when the bulk's volume
     weighed by its warp is finite, which asks both sides to shrink away from it.  If one side grows the volume is
     endless, and the push, 3(k2 - k1)/kappa^2, can have either sign.
  W3 (computed, exact) B6.  From that volume 1/G = (1/G5)(1/k1 + 1/k2)/2, so between alike sides k = G/G5, and the row's
     ratio follows.  With unlike sides at position n it fails (sides k and k/2 give G_n/G = 2/3), so "between alike
     sides" is needed.  The record's twelve universes were built by the same relation (bulk5_index), so that they fit it
     is a check of the reading and no more; k_n/k is 1/2 for none of them, and one G5 for all would miss nine.  Of M's
     eight, as 691 built them, d(n) alone has it.
  W4 (computed, exact) B4a, one end.  A still slice of a two-sided bulk is all of space with one more direction, its
     sides joined along the plane.  Outside a ball that is one piece; with the plane taken out it is two.
  W5 (computed, exact) B4a and B7 say "no horizons" of the join, as M's 282 does, and not of the bulk.  With dark energy
     a bulk has a horizon of its own: the warp sinh((y0 - y)/l) ends 0.77 mm from our plane at the largest l.
  W6 (computed, exact) In one still bulk no two universes each keep their own gravity (684, A9), so the old B4a can't
     hold between universes.

AGENT: a sceptic in this session refuted the first drafts (one G5 for every cell, "no horizons" of the whole bulk, "one
way"), and then this file's first controls for W2 and W4 and its reading of W3.  All of it was checked and mended.

WHAT THIS IS NOT.  The register is not changed; words and statuses are M's.  That what joins two universes is
entanglement is M's ruling (686, 689) and possible (686's method equation).  It isn't derived.  A position's own G5 is
the board's reading of 226 (H-G5-PER-UNIVERSE), and M's 656 fits one G5 for all.  W4 is for a still bulk; with dark
energy what holds is the same statement, that all outside a ball round the hole is one piece.

python3 three_rows.py [--selftest | --mutants]
"""
import itertools
import math
import os
import re
import sys
from fractions import Fraction as Fr

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import alike_sides as al  # noqa: E402
import bulk5_index as b5  # noqa: E402

MUT = {}
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
WORDS = ("Yes, and its time for a full map update section by section", "The other end of our corridor is whatever we "
         "chose to entangle to", "Once: k_R = k_L/2", "or at least position n shouldn't have to share either",
         "two separate positions connected by/reached through a dimension")
EIGHT = dict({n + "(n)": (Fr(1), Fr(1)) for n in "xyzabce"}, **{"d(n)": (Fr(1, 2), Fr(1))})  # 691: G, and G5 = ours


def built():
    """W3: the record's twelve universes; for each, how far (in powers of 2) l there is from what the row's words give
    out of its G and G5, and k_n/k itself"""
    out = {}
    for name, (_law, g, s) in b5.TWELVE.items():
        e = b5.exps_gs(g, s)
        words_give = e["G"] - (0 if MUT.get("one_g5") else e["G5"])           # log2 of (G_n/G)/(G5_n/G5)
        out[name] = (words_give + e["ell2"] / 2, -e["ell2"] / 2, e["G"] + e["ell2"] / 2)
    return out


def words():
    with open(RULINGS, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", f.read())
    return [w for w in WORDS if w not in text]


def plane(first=1):
    """W1, W2: Israel's law for a flat plane at y = 0 between sides whose scale goes as exp(-k |y|), the first side's
    growing instead if first is -1, and what a crossing ray gathers"""
    k1, k2, kap, rho, p, ky, ks = sp.symbols("k1 k2 kappa rho p k_y k_s", positive=True)
    h = sp.diag(-1, 1, 1, 1)
    jump = h * (-k2 - first * k1)                                 # K_ab = d_y g_ab / 2, above less below
    trace = sum(h[i, i] * jump[i, i] for i in range(4))
    stress = -(jump - trace * h) / kap ** 2                       # [K] - [K] h = -kappa^2 S
    ray = sp.Matrix([sp.sqrt(ky ** 2 + ks ** 2), ks, 0, 0])       # a null ray of the bulk, seen along the plane
    matter = sp.diag(rho, p, p, p)
    got = (ray.T * (stress + matter) * ray)[0]
    push = sp.factor(stress[0, 0])
    return push, sp.simplify(got - ((push + rho) * ky ** 2 + (rho + p) * ks ** 2)), (k1, k2, kap)


def gravity():
    """W2, W3: G of a plane between bends k1 and k2, from the bulk's volume weighed by the warp; None if it is endless"""
    k1, k2, g5, y, top = sp.symbols("k1 k2 G5 y Y", positive=True)
    vol = sum(sp.integrate(sp.exp(-2 * k * y), (y, 0, sp.oo)) for k in (k1, k2))
    grows = sp.limit(sp.integrate(sp.exp(2 * k1 * y), (y, 0, top)), top, sp.oo)
    return sp.simplify(g5 / vol), grows, (k1, k2, g5)


def ends(no_plane=False, half=4, ball=2):
    """W4: how many pieces of a still slice lie far out, on a grid with three directions along the
    plane and one across"""
    far = {q for q in itertools.product(range(-half, half + 1), repeat=4) if max(map(abs, q)) >= ball}
    if no_plane or MUT.get("cut"):
        far = {q for q in far if q[3] != 0}                       # the two sides not joined along the plane
    n = 0
    while far:
        n, todo = n + 1, [far.pop()]
        while todo:
            q = todo.pop()
            for i, step in itertools.product(range(4), (1, -1)):
                r = q[:i] + (q[i] + step,) + q[i + 1:]
                if r in far:
                    far.discard(r)
                    todo.append(r)
    return n


def horizon(ell=al.ELL, hubble=67.4e3 / 3.0857e22 * math.sqrt(0.685)):
    """W5: how far off our plane the warp of a bulk beside an expanding plane ends, H l sinh(y0/l) = 1 in units of c"""
    return ell * math.asinh(al.C / (hubble * ell))


def compute(live=True):
    push, rest, _ = plane(-1 if MUT.get("outer") else 1)
    g, grows, (k1, k2, g5) = gravity()
    alike = sp.simplify(g.subs(k2, k1) / g5)                      # G/G5 between alike sides, which is k
    rec = built()
    return {"words": words(), "push": push, "rest": rest, "grown": plane(-1)[0], "endless": grows, "g": g,
            "alike": alike == k1, "miss": [n for n, v in rec.items() if v[0]], "twelve": len(rec),
            "half": [n for n, v in rec.items() if v[1] == -1], "one": [n for n, v in rec.items() if v[2]],
            "eight": [n for n, (gn, g5n) in EIGHT.items() if gn / g5n == Fr(1, 2)],
            "unlike": sp.simplify((g / g.subs(k2, k1)).subs(k2, k1 / 2)), "ends": (ends(), ends(True)),
            "horizon": horizon(), "homes": al.homes()[0] if live else 0}


def checks(o):
    r = [("W0", "read", "M's words 152, 200, 684, 693 and 700: %d missing" % len(o["words"]), not o["words"])]
    r.append(("W1", "computed, exact", "a plane's push is %s, and a ray gathers there B5'a's own form plus %s"
              % (o["push"], o["rest"]), o["push"].is_positive and o["rest"] == 0))
    r.append(("W2", "computed, exact", "with one side that grows the push is %s, either sign, and the weighed volume %s"
              % (o["grown"], o["endless"]), o["grown"].is_positive is None and o["endless"] == sp.oo))
    r.append(("W3", "computed, exact", "G = %s; the words miss %d of the record's %d universes, one G5 for all would "
              "miss %d; k_n/k is 1/2 for %d of them and for %s of the eight; sides k and k/2 give G_n/G = %s" % (
                  o["g"], len(o["miss"]), o["twelve"], len(o["one"]), len(o["half"]), o["eight"], o["unlike"]),
              o["alike"] and not o["miss"] and o["twelve"] == 12 and len(o["one"]) > 0 and not o["half"]
              and o["eight"] == ["d(n)"] and o["unlike"] == sp.Rational(2, 3)))
    r.append(("W4", "computed, exact", "far out, a two-sided bulk is %d piece, and %d without the plane" % o["ends"],
              o["ends"] == (1, 2)))
    r.append(("W5", "computed", "a bulk beside our expanding plane has a horizon of its own %.2f mm off" % (
        1e3 * o["horizon"]), 7e-4 < o["horizon"] < 8e-4))
    r.append(("W6", "computed, exact", "two universes that each keep their own gravity in one still bulk: %d of 4000 "
              "tried" % o["homes"], o["homes"] == 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """outer: the plane's sides grow away from it; one_g5: one G5 for every position, as the first draft had; cut: the
    bulk's two sides not joined along the plane"""
    caught = 0
    for m, tag in (("outer", "W1"), ("one_g5", "W3"), ("cut", "W4")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
