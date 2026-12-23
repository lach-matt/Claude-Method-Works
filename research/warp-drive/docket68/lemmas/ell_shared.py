#!/usr/bin/env python3
"""ell_shared.py -- item 671.  M: "Yes, 276 is about the README's passage only, recheck the rows. The corridor its self
can be two-way...think of the gravity like the tide coming in and out, similar to a breathing pattern."  What one gravity
shared by our bulk and position 2's does to the junction, the figures and the offset, and the test of M's tide.
Worked in the conversation (computed, sympy + numpy + scipy; READ where marked; deduced where marked); 2026-12-23.
It takes the place of the one-way junction of p2_assume.py Q2 (item 323), which rested on the board's reading (a) of 276.
The rows themselves are in ROWS-671.md.

  S0 (read) M's words 671.
  S1 (computed, exact) The background does not change.  Israel's junction for one plane between two bulks (p2_assume Q1)
     is flat at the same total push as before, three quarters of ours, with our side carrying all of ours and position
     2's side half (tau_share T4's 2 : 1).  What changes is the answer to anything added: our side takes 2/3 of it and
     position 2's 4/3, where the one-way reading gave our side the whole of ours and none of position 2's.
  S2 (computed, exact) The numbers.  G5 = (3/2) G l, which the C4 verifier had already named "over both sides" (310).
     Our own push is c^4/(2 pi G l^2), 2/3 of the register's; with position 2's -1/4 the pair's is 3/(8 pi G l^2), half
     of the register's.  Item 670 called the pair's "our plane's push": corrected here.
  S3 (computed) The window.  l5^3 = (3/2) l_P^2 l.  The Higgs floor fixes l5, so l_H is 0.445 nm (was 0.667) with the
     same hole and the same energy.  The top is 6.124 um, and l5 there is below the old top's.  So every small-end figure
     that goes by l5 stays inside the range it was proved over.  Casimir's tie, 7.43 um, now lies above the top.
  S4 (computed, exact) The offset.  Only the two planes' offsets together are fixed, by our expansion: 5.25e-10 J/m^3.
     Item 322's half, 2.625e-10 for position 2's, is no longer derived.
  S5 (computed) M's tide.  As the light field turns from rest to its top, at a swing of 0.2, the energy of our three
     copies rises by 0.490 and that of position 2's three falls by 0.488 (in hbar c/(16 pi^2 l^4), with ln(l/t) = 33.7;
     the part that goes as l/t is some 1e13 times larger and cancels exactly).  What is left, 0.003, is the dark energy.
  S6 (computed, exact) In on one, out on another.  A wall's two copies, one on each side of our plane, always add up to
     twice the mean.  So do each side's three walls, to three times it.  Each side balances by itself up to the second
     power of the swing.  The third needs both sides, which is why gravity has to pass.
  S7 (computed) Gravity's own waves in the bulk.  A wave that meets our plane is part passed and part returned, and the
     two add up to all of it.  Waves much shorter than l pass, much longer ones return; half passes at wave number 1.3/l.
  S8 (computed) The pace.  One breath of the light field about its rest takes about 90 billion years times its reach in
     Planck units, if the top is not far above the dark energy.  So our universe is inside its first.
  S9 (computed; READ; deduced) What else shared gravity means.  Matter on position 2's plane pulls on us, and cannot be
     seen.  Dark matter is that by definition.  So position 2's matter can be at most the dark matter, 2.0e-10 J/m^3 on
     average, 5.4 times our ordinary matter.  Whether it can be the dark matter is not shown.  The idea is published:
     Arkani-Hamed, Dimopoulos, Dvali and Kaloper, hep-ph/9911386, abstract, READ: "Nearby matter on other folds can be
     detected gravitationally as dark matter".  It asks one thing of the early universe, their section 3.1, READ: the
     other sheet's matter was colder than ours ("T_R << T_L"), or the light nuclei would not have come out as they did.
  S10 (computed, exact; deduced) One gravity is one strength.  Our universe and the one on the other side of our plane
     share G and the Planck length, which 656 allows ("Some universe may share this value").  A position 2 with a G of
     its own (226, 330) keeps it: only G m^2/(hbar c) can be felt, so a G twice ours with our masses and our G with
     masses 1.41 times ours are one physics (g -> g G2/G turns one action into the other).  Its particles are heavier,
     as we would weigh them.

python3 ell_shared.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.optimize import brentq, fsolve
from scipy.special import hankel1, hankel2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_inside as ei  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_si as es  # noqa: E402

MUT, CACHE = {}, {}
HB, C, G = 1.054571817e-34, 2.99792458e8, 6.67430e-11
RHO, H0 = 5.25e-10, 67.4e3 / 3.0857e22                       # J/m^3 (201); Planck 2018
OM_C, OM_B = 0.120 / 0.674 ** 2, 0.0224 / 0.674 ** 2          # Planck 2018, standard
WORDS = ("Yes, 276 is about the README's passage only, recheck the rows.", "it leaves on another")
# ell_inside's inside of our plane (N4), banked; S5 checks it against that instrument's own demands
PASS = 0.0456586
FIT = ([-0.020650, -0.017790, -0.075802, 0.144852, -0.169623, -0.176604, -0.368951, 0.156062],
       [0.000633, -0.000704, -0.003349, 0.145007, -0.035577, -0.058401, -0.114977, 0.015854])


def junction():
    """S1, S2, S4: Israel's sum with the two Gauss equations, as at p2_assume Q1"""
    k1, k2, s, r, g5, g, ell = sp.symbols("k1 k2 S r G5 G l", positive=True)     # r = kappa^2/6
    side = (k1 ** 2 - k2 ** 2) / (4 * r ** 2 * s)
    h2 = r ** 2 * s ** 2 - (k1 ** 2 + k2 ** 2) / 2 + (k1 ** 2 - k2 ** 2) ** 2 / (16 * r ** 2 * s ** 2)
    if MUT.get("one_way"):
        h2 = (r * s + k1 / 4) ** 2 - k1 ** 2                     # the mutant: our side carries ours alone (323)
    rest = (k1 + k2) / (2 * r)
    two = {k2: k1 / 2}
    share = [sp.simplify((x.subs(s, rest) * r / k1).subs(two)) for x in (s + side, s - side)]
    answer = [sp.simplify(sp.diff(x, s).subs(s, rest).subs(two)) for x in (s + side, s - side)]
    slope = sp.diff(h2, s).subs(s, rest).subs(two).subs(r, 8 * sp.pi * g5 / 6).subs(k1, 1 / ell)
    five = sp.solve(sp.Eq(slope, 8 * sp.pi * g / 3), g5)[0]
    ours = 6 / (8 * sp.pi * five * ell) / (3 / (4 * sp.pi * g * ell ** 2))
    return sp.simplify(h2.subs(s, rest).subs(two)), share, answer, sp.simplify(five / g / ell), sp.simplify(ours)


def window():
    ell_h, top, g = es.readings()[0]["H"], 10.607e-6, 1.5
    lp2 = HB * G / C ** 3
    five = [(lp2 * x) ** (1 / 3) for x in (ell_h, top, g * top / math.sqrt(3))]
    return ell_h / g, top / math.sqrt(3), five, es.small(ell_h), es.small(g * top / math.sqrt(3)), es.readings()[0]["D"]


def one(side, x, mu):
    v, lg = ei.thin([ei.RAD[side]], x, mu)
    return v + sum(q * (x / ei.S0) ** p * mu ** r for q, (p, r) in zip(FIT[side], ei.MON)), lg


def tide(a=0.2):
    """S5: the energy of each side's three copies, at rest and at the light field's top"""
    big, plane = math.log(1 / 2.38e-15), ei.Plane(PASS, FIT, 6)
    b, mu = fsolve(lambda x: list(plane.energy(0.0, x[0], a, x[1])), (1.32, 0.62), xtol=1e-10)
    out = []
    for th in (0.0, math.pi / 3):
        for side in (0, 1):
            s = -1 if side and not MUT.get("in_step") else 1
            e = [one(side, b + s * a * math.cos(th + 2 * math.pi * i / 3), mu) for i in range(3)]
            out.append(sum(v + big * lg for v, lg in e))
    return b, mu, out[2] - out[0], out[3] - out[1]


def sums():
    """S6: the copies' sums, exactly, for any turn"""
    b, a, t = sp.symbols("b a t", real=True)
    ours = [b + a * sp.cos(t + 2 * sp.pi * i / 3) for i in range(3)]
    theirs = [2 * b - x for x in ours]
    side = [sp.diff(sp.expand_trig(sp.expand(sum((x - b) ** n for x in ours))), t).rewrite(sp.exp) for n in (1, 2, 3)]
    both = sum((x - b) ** 3 for x in ours + theirs)
    return [sp.simplify(sp.expand(x)) == 0 for x in side] + [sp.simplify(sp.expand_trig(both)) == 0]


def cross(m, l1=1.0, l2=2.0):
    """S7: the part of a bulk gravitational wave of wave number m that passes our plane, and the part returned"""
    def f(h, x):
        return np.sqrt(x) * h(2, m * x)

    def d(h, x):
        e = 1e-6 * x
        return (f(h, x + e) - f(h, x - e)) / (2 * e)
    a = np.array([[f(hankel1, l1), -f(hankel1, l2)],
                  [d(hankel1, l1), d(hankel1, l2) + 1.5 * (1 / l1 + 1 / l2) * f(hankel1, l2)]], complex)
    r, t = np.linalg.solve(a, -np.array([f(hankel2, l1), d(hankel2, l1)], complex))
    return abs(t) ** 2, abs(r) ** 2


def rescale():
    """S10: gravity's action and a particle's, under g = (G2/G) h in four dimensions"""
    g, g2, m = sp.symbols("G G2 m", positive=True)
    f = sp.sqrt(g2 / g)                                      # lengths: sqrt(g) R goes as f^2, a particle's m ds as f
    return sp.simplify(f ** 2 / g2 - 1 / g) == 0, sp.simplify(g * (m * f) ** 2 - g2 * m ** 2) == 0


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    text = " ".join(el._item(671).split())
    crit = 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G)
    pace = 2 * math.pi / (math.sqrt(1.5 * RHO / crit) * H0) / 3.15576e16
    o = {"words": all(w in text for w in WORDS), "junction": junction(), "window": window(), "tide": tide(),
         "sums": sums(), "cross": [cross(m) for m in (0.1, 1.0, 10.0)],
         "half": brentq(lambda m: cross(m)[0] - 0.5, 0.5, 5),
         "pace": pace, "dark": (OM_C * crit, OM_C / OM_B), "rescale": rescale()}
    if not MUT:
        CACHE["o"] = o
    return o


def checks(o):
    r = [("S0", "read", "M's words 671", o["words"])]
    flat, share, answer, five, ours = o["junction"]
    r.append(("S1", "computed, exact", "flat at the pair's push: H^2 = %s; the sides carry %s of ours; of what is added "
              "they take %s" % (flat, share, answer),
              flat == 0 and share == [1, sp.Rational(1, 2)] and answer == [sp.Rational(2, 3), sp.Rational(4, 3)]))
    r.append(("S2", "computed, exact", "G5 = %s G l; our push %s of the register's, the pair's %s" % (
        five, ours, ours * 3 / 4),
              five == sp.Rational(3, 2) and ours == sp.Rational(2, 3)))
    lo, top, l5, a, z, tie = o["window"]
    r.append(("S3", "computed", "l from %.3f nm to %.3f um; l5 %.3e to %.3e m (was to %.3e); r_h %.3e, %.3e m; "
              "E %.3e, %.3e J; Casimir's tie %.2f um" % (
                  lo * 1e9, top * 1e6, l5[0], l5[2], l5[1], a["rh"], z["rh"], a["E"], z["E"], tie * 1e6),
              abs(lo * 1e9 - 0.445) < 1e-3 and abs(top * 1e6 - 6.124) < 1e-3 and l5[2] < l5[1] and tie > top))
    slope = o["junction"][2]
    r.append(("S4", "computed, exact", "either plane's offset weighs the same: our side takes %s of each, so our "
              "expansion fixes the sum, %.3g J/m^3" % (slope[0], RHO), slope[0] == sp.Rational(2, 3)))
    b, mu, up, down = o["tide"]
    r.append(("S5", "computed", "mean leak %.3f, M^2 %.3f; our side %+.4f, position 2's %+.4f, left %.4f" % (
        b, mu - 3.75, up, down, up + down), abs(up - 0.490) < 3e-3 and abs(up + down - 0.0026) < 2e-4))
    r.append(("S6", "computed, exact", "one side's three copies do not move in the first, second, third power: %s; both "
              "sides' third does not: %s" % (o["sums"][:3], o["sums"][3]), o["sums"] == [True, True, False, True]))
    t = o["cross"]
    r.append(("S7", "computed", "passed and returned at 0.1, 1 and 10 over l: %s; half passes at %.2f/l" % (
        ", ".join("%.4f %.4f" % x for x in t), o["half"]),
        all(abs(sum(x) - 1) < 1e-6 for x in t) and t[0][0] < 0.01 and t[2][0] > 0.95 and 1.2 < o["half"] < 1.6))
    r.append(("S8", "computed", "one breath at a reach of one Planck unit: %.0f billion years" % o["pace"],
              80 < o["pace"] < 100))
    r.append(("S9", "computed", "the dark matter %.2e J/m^3, %.1f times ordinary matter" % o["dark"],
              abs(o["dark"][0] - 2.03e-10) < 2e-12 and 5.2 < o["dark"][1] < 5.5))
    r.append(("S10", "computed, exact", "a G of its own and our G with its own masses are one action, one G m^2: %s" % (
        o["rescale"],), o["rescale"] == (True, True)))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    compute()
    caught = 0
    for name, tag in (("one_way", "S2"), ("in_step", "S5")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-7s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/2 caught" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
