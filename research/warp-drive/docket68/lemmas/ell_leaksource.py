#!/usr/bin/env python3
"""ell_leaksource.py -- item 651 (M: "The leak is pinned, not explained - should be simple enough to calculate as most
of that work exists in the primordial gravity field works").  What the leak of 650 is, what can set it, and its value.
Worked in the conversation (computed, stdlib + scipy + sympy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Built on ell_gravleak.py (650), t5_gravity_first.py (627) and ell_many.py (642).
Sources, READ: [PSW] the primordial scalar wave paper, 3 pages; [CCR] the collaboration's canonical-constants
reconstruction; [KT] hep-th/0202037; [DGKN] Dvali, Gabadadze, Kolanovic, Nitti, hep-th/0106058; [V] Visser,
gr-qc/0204062; [S] Srednicki, hep-th/9303048.

  L0 (read) M's words 651, verbatim.
  L1 (computed, exact) What the leak is.  1 + 2q = l5^3/(l_P^2 l): the leak is our own Planck length, measured in the
     bulk's two lengths.  The primordial work has it already: 587's Planck length, the "first variable constant which
     is invariant in any particular universes".  Cells of one bulk share l5, l, c and hbar; each has its own l_P and G.
     c = (G hbar/l_P^2)^(1/3) = (G5 hbar/l5^3)^(1/3) for every leak (T5).  The balanced push is the same for every
     cell, 3c^4/(4 pi G5 l).  With no leak our Planck length would be 4.0 times longer.
  L2 (computed; READ) What it is not: a product of matter.  Fields on a plane induce gravity there [KT, DGKN], 1/G =
     N/(12 pi a^2) for a pixel a, N the count of fields [V], 1 for the Standard Model.  At the bulk's pixel l5 that is
     1e22 times too little; at our own Planck pixel, 35 times (10 with a lattice's pixel, [S]).  650 said loops on our
     plane should set it; that is withdrawn.  It agrees with 587: gravity first, mass its product.
  L3 (READ; computed) The primordial constants alone cannot give the number.  G, hbar and l_P make no pure number, the
     matrix of their dimensions having determinant -3 [CCR].  It takes the bulk's lengths as well.
  L4 (computed) What sets the number.  Gravity's own vacuum energy, with the leak in it, is zero at one leak: 7.40
     (7.35 to 7.46) at l = 8.24 um, 7.34 to 7.62 over the whole window.  No measured dark energy enters.  Its limit for
     a very long bulk is 6.7036, the root of 32 + 192q + 384q^2 + 240q^3 - 45q^4.
  L5 (computed) Ours sits just above it.  The measured dark energy is that excess: 0.0011 at 8.24 um, 2.5e-7 at 1 um.
  L6 (deduced; computed) Why ours is so near.  Below the balance a cell's offset is negative and it does not hold its
     gravity (639); far above, space empties before a galaxy forms (642, 643).  At 8.24 um, 90 % of observers would
     find a leak between 0.0007 and 0.13 above the balance, and so gravity within 1.6 % of ours.  642's working
     explanation of the offset then explains the leak too.
  L7 (computed) An even spread of leaks gives an even spread of offsets there, to 2 %, which is what 642 assumed.
  L8 (computed; READ) It holds still.  Loops at the bulk's pixel shift the leak by 1 part in 1e22, and the particle
     masses' changes shift G by 1e-34 of itself [V].  So a cell keeps its number.
  L9 (deduced) What is left.  The two numbers of 201 are now l, the bulk's, and the leak, ours.  l is still open.  L4
     to L7 stand on the walls' own quantum energy, the next item, and on the vacuum energy of matter on our plane,
     which is the same kind of question.

python3 ell_leaksource.py [--selftest | --mutants]
"""
import math
import os
import sys

import sympy as sp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ell_gravleak as eg  # noqa: E402

MUT, CURVE = {}, []
WORDS = ("Yes, adopt the leak and recheck every row, but we need to complete its explanations first.",
         "The 8D shape you adopted at 638 - yes",
         "The walls' own quantum energy - no assumptions, we will move on to this next",
         "The leak is pinned, not explained - should be simple enough to calculate as most of that work exists in the "
         "primordial gravity field works")
PLANCK_587 = "is the first variable constant which is invariant in any particular universes"
ELLS = (eg.BOTTOM, 1e-6, 8.24e-6, eg.TOP, 30e-6, 40e-6)
WALLS = ((1, 3), (0.1, 6), (10, 1.5))                             # 638's k and a/l5: the middle, and the two ends
FIELDS = {"scalar": 4, "weyl": 45, "vector": 12}                  # the Standard Model, no right-handed neutrinos
K1 = {"scalar": sp.Rational(1, 6), "weyl": sp.Rational(1, 6), "vector": sp.Rational(-2, 3)}   # [V] table 1, with Str


def g_of(q):
    return 1.0 if MUT.get("no_share") else 1 + 2 * q


def exact():
    """L1 and L3, symbolically."""
    G, hb, c, l, q = sp.symbols("G hbar c l q", positive=True)
    lp2, g5 = G * hb / c ** 3, G * l * (1 + 2 * q)
    l53 = g5 * hb / c ** 3
    G2, q2 = sp.symbols("G2 q2", positive=True)
    other = sp.solve(G2 * l * (1 + 2 * q2) - g5, G2)[0]           # another cell of the same bulk
    push = 3 * c ** 4 / (4 * sp.pi * G * l ** 2 * (1 + 2 * q))
    push2 = 3 * c ** 4 / (4 * sp.pi * other * l ** 2 * (1 + 2 * q2))
    dims = sp.Matrix([[-1, 1, 0], [3, 2, 1], [-2, -1, 0]])        # M, L, T of G, hbar, l_P
    return (sp.simplify(l53 / (lp2 * l) - (1 + 2 * q)), sp.simplify(G * hb / lp2 - c ** 3),
            sp.simplify(g5 * hb / l53 - c ** 3), sp.simplify(push - push2), dims.det())


def count(extra=0):
    """The induced-gravity count in minimal scalars: 6 str k1."""
    k = dict(K1)
    if MUT.get("vector_sign"):
        k["vector"] = -k["vector"]
    return 6 * (sum(FIELDS[f] * k[f] for f in FIELDS) + extra * k["weyl"])


def compute():
    o = {"words": [w in eg.el._item(651) for w in WORDS] + [PLANCK_587 in eg.el._item(587)], "exact": exact(),
         "count": (count(), count(3))}
    hs = eg.heat()
    coef = {k: sp.lambdify(eg.S, hs[k]) for k in hs if k <= eg.HALF}
    q = sp.symbols("q")
    poly = sp.Poly(32 + 192 * q + 384 * q ** 2 + 240 * q ** 3 - 45 * q ** 4, q)
    o["limit"] = [float(r) for r in poly.nroots(n=20) if abs(sp.im(r)) < 1e-15 and sp.re(r) > 0]
    qs = [6.70359, *eg.GRID]
    if not CURVE:                                                 # no mutant touches it, so it is worked once
        CURVE.append(CubicSpline(qs, eg.energies(qs, coef)))
    curve = CURVE[0]
    if MUT.get("run_sign"):
        eg.MUT["run_sign"] = True

    def c4(q, ell, k, n):
        l5 = (eg.LP ** 2 * ell * g_of(q)) ** (1 / 3)
        return 5 * (float(curve(q)) + eg.running(q) * math.log(k * ell / (n * l5)))
    o["zero"] = {e: [brentq(lambda q: c4(q, e, k, n), 6.704, 10.9) for k, n in WALLS] for e in ELLS}
    o["far"] = brentq(lambda q: float(curve(q)) + eg.running(q) * 1e7, 6.7035, 7)
    dark = {e: 16 * math.pi ** 2 * (e / eg.L_DE) ** 4 for e in ELLS}
    o["excess"] = {e: [brentq(lambda q: c4(q, e, k, n) - dark[e], 6.704, 10.9) - z if dark[e] > 1e-4 else
                       dark[e] / ((c4(z + 1e-4, e, k, n) - c4(z - 1e-4, e, k, n)) / 2e-4)
                       for (k, n), z in zip(WALLS, o["zero"][e])] for e in ELLS}
    e, z = 8.24e-6, o["zero"][8.24e-6][0]
    o["strip"] = [brentq(lambda q: c4(q, e, 1, 3) - m * dark[e], 6.704, 10.9) - z for m in (0.6, 115)]
    o["even"] = c4(z + o["strip"][1], e, 1, 3) / (o["strip"][1] * (c4(z + 1e-4, e, 1, 3) - c4(z - 1e-4, e, 1, 3))
                                                 / 2e-4) - 1
    o["below"] = c4(z - 0.1, e, 1, 3)
    f, l5 = 1 - 1 / g_of(z), (eg.LP ** 2 * e * g_of(z)) ** (1 / 3)
    o["share"], o["l5"], o["noleak"] = f, l5, math.sqrt(g_of(z))
    o["need"] = (12 * math.pi * f * (l5 / eg.LP) ** 2, 12 * math.pi * f, math.pi * f / 0.30)
    o["shift"] = float(o["count"][0]) / (12 * math.pi) * (eg.LP / l5) ** 2
    o["gravity"] = [2 * d / g_of(z) for d in (o["strip"][1],)]
    return o


def checks(o):
    r = [("L0", "read", "M's words 651, and 587's variable Planck length, verbatim", all(o["words"]))]
    x = o["exact"]
    r.append(("L1", "computed, exact", "1 + 2q = l5^3/(l_P^2 l) off by %s; c^3 on the plane off by %s and in the bulk "
              "by %s; two cells' balanced pushes apart by %s; with no leak l_P would be %.2f times longer" % (*x[:4],
              o["noleak"]), x[:4] == (0, 0, 0, 0) and 3.9 < o["noleak"] < 4.05))
    n = o["need"]
    r.append(("L2", "computed", "our own share %.4f; the Standard Model counts %s (%s with three more neutrinos); "
              "needed %.1e at the bulk's pixel (l5 = %.2e m), %.1f at our Planck pixel, %.1f with a lattice's" % (
              o["share"],
              *o["count"], n[0], o["l5"], n[1], n[2]), o["count"] == (1, 4) and 1e22 < n[0] < 2e22
              and 35 < n[1] < 35.6 and 9.6 < n[2] < 10))
    r.append(("L3", "computed", "dimensions of G, hbar, l_P: determinant %s" % x[4], x[4] == -3))
    z, w = o["zero"], [q for v in o["zero"].values() for q in v]
    m = z[8.24e-6]
    r.append(("L4", "computed", "the leak at which gravity's own energy is zero: %.3f (%.2f to %.2f) at 8.24 um; %.2f "
              "to %.2f over the window; its limit %.4f, the root %.4f" % (m[0], min(m), max(m), min(w), max(w), o["far"],
              o["limit"][0]), 7.34 < min(m) and max(m) < 7.47 and 7.33 < min(w) and max(w) < 7.63
              and len(o["limit"]) == 1 and abs(o["far"] - o["limit"][0]) < 1e-4))
    r.append(("L5", "computed", "ours above it by %s" % "; ".join("%.3g um: %.1e" % (e * 1e6, v[0]) for e, v in
              o["excess"].items()), 1e-3 < o["excess"][8.24e-6][0] < 1.2e-3 and o["excess"][eg.BOTTOM][0] < 1e-18
              and 0.6 < o["excess"][40e-6][0] < 0.7))
    s = o["strip"]
    r.append(("L6", "computed", "90 %% of observers: %.4f to %.3f above the balance, their gravity within %.1f %%; 0.1 "
              "below it c4 = %.2f" % (*s, 100 * o["gravity"][0], o["below"]), 6e-4 < s[0] < 7e-4 and 0.12 < s[1] < 0.13
              and o["below"] < -1 and o["gravity"][0] < 0.017))
    r.append(("L7", "computed", "the offset departs from a straight line in the leak by %.1f %% over that range" % (
        100 * o["even"]), abs(o["even"]) < 0.02))
    r.append(("L8", "computed", "matter's loops at the bulk's pixel shift our share by %.0e" % o["shift"],
              o["shift"] < 1e-22))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("no_share", "vector_sign", "run_sign"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-12s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
        eg.MUT.clear()
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
