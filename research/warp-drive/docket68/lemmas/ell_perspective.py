#!/usr/bin/env python3
"""ell_perspective.py -- item 637 (M: "I think its a question of relativity perspective, they appear small to us").
Three directions with no end that appear small to us, because gravity is held beside us, as the theorem's depth
direction already does.  Worked in the conversation (computed, stdlib + sympy; READ where marked; deduced where marked;
not verified by a separate session); 2026-12-23.

Source, read at source on 2026-12-23: Arkani-Hamed, Dimopoulos, Dvali, Kaloper, "Infinitely Large New Dimensions",
hep-th/9907209 [ADDK2]: n walls crossing in AdS_(4+n) hold gravity at the crossing; "L acts as an effective radius of
compactification", though the directions are infinite; no "very light moduli fields"; closer than L gravity is
higher-dimensional.  Their walls are alike; "different tensions" is left as an obvious generalisation, and is
what is computed here.

  P0 (read) M's words 611 and 637, verbatim.
  P1 (computed) The depth already does this.  On our side its length has no end, but gravity's weight along it adds up to
     l/2: to us it is as if it stopped.
  P2 (computed, exact) The same for three more.  g = f^-2 (flat), f = 1 + z/l + (|w1| + |w2| + |w3|)/a, solves 8D
     gravity with one cosmological constant, R_MN = -7 (1/l^2 + 3/a^2) g_MN, and three walls at w_i = 0.  Each wall
     bends space by
     the same amount in all its directions, 1/a, so an even tension suffices.
  P3 (computed, exact) What is left is the theorem's bulk.  Where the three walls cross, the geometry is AdS5 of radius
     l.  Gravity's weight over the three directions adds up to (2/15) a^3 at every depth, with the 5D weight f^-3 left
     exactly.  So the three appear as one fixed small size, about a/2, though each has no end.  This is what item 635
     found gravity could not do without help: the walls are the help.
  P4 (deduced) It fits 611.  All four outside directions are large to the witness, 4+4.  To us the depth appears about l
     long and the other three about a, 5+3.
  P5 (computed; READ) Its limits.  Directions without an end leave power-law traces, at most (a/r)^3 at distance r
     [ADDK2], where a closed thin direction would leave none.  At a = 6 l5 that is 2e-7 at the small-end hole (1000 l5)
     but order one for the record's shortest waves (6 l5).  Keeping those to 2 % needs a = 1.5 l5, where the 8D
     curvature radius is down to the 8D Planck length and classical gravity is at its edge.
  P6 (deduced) What changes elsewhere.  The bulk's masses are continuous from zero here, so item 635's "0 or 1e9 GeV"
     holds only for closed thin directions.  Items 632 to 635 computed closed or round ones; sigma is not recomputed.
  P7 (deduced) It is not the shrinking of a moving length.  That would need us to rush along the three directions, and it
     is mutual: each would see the other short.  Here nothing moves; what differs is where the observer sits.
  P8 (deduced) Named, not proved: M-APPEAR-SMALL; three walls beside our plane, which no row has; their tensions tuned as
     our plane's is.  No register row changes.

python3 ell_perspective.py [--selftest | --mutants]
"""
import os
import re
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
RULINGS = os.path.join(os.path.dirname(HERE), "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ((611, "relative to me as a 4D object it is 5+3"), (637, "they appear small to us"))


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def einstein(f, xs):
    """The one number R_MN/g_MN for g = f^-2 (flat), or None when it is not one constant number."""
    n = len(xs)
    u = -sp.log(f)
    du = [sp.diff(u, x) for x in xs]
    trace = sum(sp.diff(u, x, 2) for x in xs) + (n - 2) * sum(d * d for d in du)
    val = None
    for i in range(n):
        for j in range(i, n):
            r = sp.simplify(f ** 2 * (-(n - 2) * (sp.diff(u, xs[i], xs[j]) - du[i] * du[j]) - (trace if i == j else 0)))
            if i != j:
                if r != 0:
                    return None
            elif val is None:
                val = r
            elif sp.simplify(r - val) != 0:
                return None
    return val if val is not None and not val.free_symbols & set(xs) else None


def compute():
    o = {}
    xs = sp.symbols("x0:4 z w1:4", positive=True)
    ell, a, y, s, f0 = sp.symbols("ell a y s f0", positive=True)
    o["depth"] = (sp.integrate(1 / (1 + y / ell), (y, 0, sp.oo)), sp.integrate((1 + y / ell) ** -3, (y, 0, sp.oo)))
    f = 1 + xs[4] / ell + sum(xs[5:]) / a
    if MUT.get("quadratic_profile"):
        f = 1 + xs[4] / ell + sum(w ** 2 for w in xs[5:]) / a ** 2
    k = einstein(f, xs)
    o["einstein"] = None if k is None else sp.simplify(k + 7 * (1 / ell ** 2 + 3 / a ** 2))
    o["wall"] = sp.simplify(sp.diff(f, xs[5]))                # -f d(ln W)/dw, the same in every direction of the wall
    power = 5 if MUT.get("wrong_weight") else 6               # sqrt(g) g^xx = f^-(D-2)
    w = 8 * sp.integrate(s ** 2 / 2 * (f0 + s / a) ** -power, (s, 0, sp.oo))
    o["weight"] = sp.simplify(w * f0 ** 3)
    o["cross"] = einstein(f.subs({v: 0 for v in xs[5:]}), xs[:5])

    def at(r):                                                # a = r l5
        l8 = (2 * r ** 3 / 15) ** (1 / 6)
        return {"l8": l8, "curv": r / 3 ** 0.5 / l8, "wave": (r / 6) ** 3, "hole": (r / 1000) ** 3}
    o["six"], o["tight"] = at(6.0), at(1.53)
    o["ell"], o["a"] = ell, a
    return o


def checks(o):
    ell, a = o["ell"], o["a"]
    r = [("P0", "read", "M's words 611 and 637 verbatim", all(x in _item(n) for n, x in WORDS))]
    r.append(("P1", "computed", "the depth: length %s, gravity's weight %s" % o["depth"],
              o["depth"] == (sp.oo, ell / 2)))
    r.append(("P2", "computed", "R_MN + 7 (1/l^2 + 3/a^2) g_MN = %s; each wall's curvature %s in all its directions" % (
        o["einstein"], o["wall"]), o["einstein"] == 0 and o["wall"] == 1 / a))
    r.append(("P3", "computed", "weight over the three = %s at every depth; at the crossing R_MN = %s g_MN" % (
        o["weight"], o["cross"]), sp.simplify(o["weight"] - 2 * a ** 3 / 15) == 0 and o["cross"] is not None
        and sp.simplify(o["cross"] + 4 / ell ** 2) == 0))
    r.append(("P4", "deduced", "four large directions to the witness; to us one about l and three about a", True))
    s, t = o["six"], o["tight"]
    r.append(("P5", "computed", "a = 6 l5: l8 = %.2f l5, curvature radius %.2f l8, trace %.0e at the hole, %.2f at 6 l5 "
              "waves; a = 1.53 l5: %.2f l8, %.3f" % (s["l8"], s["curv"], s["hole"], s["wave"], t["curv"], t["wave"]),
              abs(s["curv"] - 1.98) < 0.01 and s["hole"] < 3e-7 and s["wave"] == 1 and abs(t["curv"] - 1) < 0.01
              and t["wave"] < 0.02))
    r.append(("P6", "deduced", "bulk masses continuous from zero here; sigma not recomputed", True))
    r.append(("P7", "deduced", "not the contraction of a moving length", True))
    r.append(("P8", "deduced", "M-APPEAR-SMALL a named reading under 441; no register row changes", True))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("quadratic_profile", "wrong_weight"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-18s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
