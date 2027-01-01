#!/usr/bin/env python3
"""near_zero.py -- item 673.  M: "At 654 you set gravity's own part on our plane to zero. - true, but we need to revisit
this as gravity can never be 0, only near zero...it can appear to be zero because of scaling".  Whether gravity's own
part on our plane can be zero, how near zero it is, and what follows for 654, 328 and the holder of 672.
Worked in the conversation (computed, sympy + numpy; READ where marked; deduced where marked); 2026-12-23.  Built on
hold_reflect.py (672), ell_onecone.py (653) and ell_heavy.py (659).  AGENT: checked by an agent in this session, from
questions without the answers.  Units c = 1 in the formulas.

  Y0 (read) M's words 673.
  Y1 (READ; computed, exact; AGENT) Never zero, the moving part.  A wave of gravity that meets our plane is taken up by
     the plane's particles with probability P = c (l5/x)^3, x its length over 2 pi, l5 the bulk's smallest length and c
     = (N0 + 3 N1/2 + 12 N1)/120, a count in which every kind adds.  Gubser and Klebanov, hep-th/9708005 (23), have it
     as c kappa^2 w^3/(8 pi), and say that the link "holds in general".  Light alone gives c = 0.1, so P is above zero
     at every length.  The known particles give 283/120.
  Y2 (computed) It looks like zero because of scaling: a cube of the length.  P is 2e-28 at the size of a body's hole,
     2e-59 at l and 6e-75 for a metre.  At l5 it reaches a half, the most any plane can take.
  Y3 (computed, exact; READ; AGENT) Never zero, the steady part.  Our plane is made by the heavy field (660) and has a
     thickness t.  Bend it into a bubble of radius a and its energy is 2 pi^2 sigma (a^3 + 3 a <y^2>), <y^2> the mean
     square depth of its energy.  A plane with a gravity term r_c of its own costs 2 pi^2 (sigma a^3 - 3 r_c a/kappa^2).
     So r_c = -kappa^2 sigma <y^2>.  It is zero only for a plane with no thickness, and it is never positive while the
     plane's energy is nowhere negative.  Carter and Gregory, hep-th/9410095, have the same for their wall.  (For the
     plane's bending, which is what a hole feels.  For waves the plane's own gravity makes it a third of this.)
  Y4 (computed) How near zero. For the heavy field <y^2> = pi^2 t^2/12 and r_c = -3.7 t^2/l [1042: 671's unlike sides; with like ones -4.9 t^2/l]. At strength one that is
     -2.4e-34 m, 15 Planck lengths: 2e-9 of l5 and 4e-29 of l. Over the heavy field's whole range, 0.6 to 400 Planck
     lengths. 650's leak was 15 l. The particles add a share of their own, 0.060 n l5^2/t on a plane with thickness
     (AGENT), whose sign is not known. With all of them counted one way, n = 97, it is 5e-30 m at strength one: 4e-5
     of l5, 8e-25 of l. So near zero stands whichever way it goes.
  Y5 (deduced; AGENT) The one light cone holds exactly. Our plane is then a scalar field in Einstein's gravity, and
     every front of both keeps the light cone at every point, as 328 has it. 653's ripple that outruns light belongs
     to a term laid by hand on a plane with no thickness; r_c here is only what the thickness looks like from far
     away. So 654's exact zero is not needed for 328, and 653's two contradicted rows and forty lost ones all stand.
  Y6 (computed; AGENT) A correction to 672.  The holder found there needs r_c = +0.52 kappa^2 sigma r_h^2 or more, that
     is <y^2> below -0.52 r_h^2: negative energy in our plane's skin.  Our plane has none and pushes the hole off.
  Y7 (computed; READ; AGENT) And no plane like that could be trusted. Where it holds a hole of radius r_h, a closed
     bubble of the same plane with radius up to 1.25 r_h has negative energy, so empty space would fill with them.
     Gregory, Kaloper, Myers and Padilla, 0707.2666: "the complete theory would admit negative energy states and the
     empty space would no longer be a stable vacuum". No barrier stops such bubbles while they are wider than the
     plane is thick, so a plane that could hold a hole wider than itself is ruled out (AGENT).
  Y8 (computed) What is left of 671's pull. Our plane's own push off is 6e-9 of it for a body's hole, so 671's times
     for the fall stand as they were. The particles' share, all of it counted as a pull, is still 1,600 to 42,000
     times too weak.
  So M's ruling holds, in both parts, and 654 is amended from zero to near zero at no cost to 328.  What does not
  survive is the board's own holder of 672.

What this does not show: the size and sign of the particles' share of the steady part; what holds a small hole.
python3 near_zero.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.602176634e-19
L_P = math.sqrt(HB * G / C ** 3)
TOP = 6.124e-6                                                     # 671 S3
BODY = 1.088e29                                                    # bits, a 70 kg body
HOLD = 0.5238                                                      # 672 K2: the least r_c/(kappa^2 sigma r_h^2)
TEV = (1.9, 9.8, 50.9)                                             # 659's range at the new top, strength one between
WORDS = ("true, but we need to revisit this as gravity can never be 0, only near zero",
         "it can appear to be zero because of scaling")
KINDS = {"scalar": (4, 1), "weyl": (45, 3), "vector": (12, 12)}    # the known particles; each one's weight in 120 c


def takes_up():
    """Y1: the plane's particles' answer, (c/(32 pi^2)) Int C ln(-box) C, in the junction for a wave going straight
    through: sqrt(g) R = -(dh)^2/4 and C^2 = (box h)^2/2 there, so the slope's jump is a h with a = (k2 c/(8 pi^2))
    p^4 ln p^2.  At p^2 = -w^2 the logarithm is pi out of step; first_order() gives what is lost, that part over w"""
    w, k2, c, l5 = sp.symbols("w k2 c l5", positive=True)
    lost = (-1 if MUT.get("sign") else 1) * k2 * c / (8 * sp.pi ** 2) * w ** 4 * sp.pi / w
    return sp.simplify(lost - c * k2 * w ** 3 / (8 * sp.pi)), sp.simplify(
        lost.subs(k2, 8 * sp.pi * l5 ** 3) / (c * (l5 * w) ** 3))


def first_order():
    """Y1: what a junction with a = x + i y loses, at first order, over w"""
    w, e = sp.symbols("w e", positive=True)
    x, y = sp.symbols("x y", real=True)
    t = 1 / (1 - e * (x + sp.I * y) / (2 * sp.I * w))
    f = 1 - t * sp.conjugate(t) - (t - 1) * sp.conjugate(t - 1)
    return sp.simplify(sp.diff(f, e).subs(e, 0) * w)               # -y: only the part out of step is lost


def count():
    return sum(n * k for n, k in KINDS.values()) / 120, 12 / 120   # all the known particles; light alone


def smallest(ell):
    return (1.5 * L_P ** 2 * ell) ** (1 / 3)


def width(n, ell):
    return (4 * math.log(2) * n / (2 * math.pi ** 2)) ** (1 / 3) * smallest(ell)


def bubble():
    """Y3: a bent plane's energy for any profile, against a thin plane's with r_c; the term in a gives r_c"""
    a, s, k2, m1, m2, m3, r = sp.symbols("a sigma k2 m1 m2 m3 r_c", real=True)
    y = sp.Symbol("y", real=True)
    full = sp.expand((a + y) ** 3)                                 # over the energy, whose mean depth is taken as nought
    full = s * sum(full.coeff(y, n) * m for n, m in ((0, 1), (1, m1), (2, m2), (3, m3))).subs({m1: 0, m3: 0})
    thin = s * a ** 3 - 3 * r * a / k2                             # R4 = 6/a^2 on a sphere's world
    return sp.solve(sp.Eq(full.expand().coeff(a, 1), thin.coeff(a, 1)), r)[0] / (k2 * s * m2)


def depth(power):
    """<y^2>/t^2 for an energy that goes as sech^power(y/t), by sum; the sum of a bubble of radius 5 t beside it"""
    x = np.linspace(-40, 40, 200001)
    e = np.cosh(x) ** -float(power)
    if MUT.get("skin"):
        e = e - 1.2 * np.cosh(x / 3) ** -2.0 / 3 * np.sum(e) / np.sum(np.cosh(x / 3) ** -2.0 / 3) * 0.5
    return np.sum(x * x * e) / np.sum(e), np.sum((5 + x) ** 3 * e) / np.sum(e)


def compute():
    text = " ".join(el._item(673).split())
    l5, body = smallest(TOP), width(BODY, TOP)
    c, light = count()
    share = {k: c * (l5 / v) ** 3 for k, v in (("l5", l5), ("a body's hole", body), ("l", TOP), ("a metre", 1.0))}
    y = share["l5"]
    heavy, wall = depth(2), depth(4)
    thick = [HB * C / (m * 1e12 * EV) for m in TEV]
    own = [-4.5 * heavy[0] * t * t / TOP for t in thick]           # kappa^2 sigma = 9/(2 l) at 671
    return {"words": all(w in text for w in WORDS), "takes": takes_up(), "first": first_order(), "c": (c, light),
            "share": share, "most": y / (1 + y / 2) ** 2, "law": bubble(), "heavy": heavy, "wall": wall,
            "thick": thick, "own": own, "l5": l5, "skin": -HOLD, "bubble": math.sqrt(3 * HOLD),
            "loops": [0.060 * 97 * l5 ** 2 / t for t in thick], "need": 4.5 * HOLD * body ** 2 / TOP,
            "push": [heavy[0] * (t / body) ** 2 / HOLD for t in thick], "shift": abs(own[1]) / (1.5 * TOP)}


def checks(o):
    r = [("Y0", "read", "M's words 673", o["words"])]
    zero, unit = o["takes"]
    r.append(("Y1", "READ; computed, exact", "what the junction loses (%s, for a = x + i y) gives Gubser and Klebanov's "
              "c kappa^2 w^3/(8 pi) (difference %s) = %s c (l5 w)^3; c = %.4f, light alone %.1f" % (
                  o["first"], zero, unit, *o["c"]),
              zero == 0 and unit == 1 and str(o["first"]) == "-y" and abs(o["c"][0] - 283 / 120) < 1e-12
              and o["c"][1] == 0.1))
    v = list(o["share"].values())
    r.append(("Y2", "computed", "taken up: %s; at l5, in full, %.2f" % (
        ", ".join("%.1g at %s" % (x, k) for k, x in list(o["share"].items())[1:]), o["most"]),
              all(a > b > 0 for a, b in zip(v, v[1:])) and 0.45 < o["most"] <= 0.5 and 1e-28 < v[1] < 2e-28
              and 5e-75 < v[3] < 6e-75))
    (h, h5), (w, w5) = o["heavy"], o["wall"]
    r.append(("Y3", "computed, exact", "r_c = (%s) kappa^2 sigma <y^2>; a bubble of 5 t costs %.4f and %.4f t^3, %.4f "
              "and %.4f by the law; Carter and Gregory's wall: <y^2>/2 = %.5f t^2, their (pi^2 - 6)/24 = %.5f" % (
                  o["law"], h5, w5, 125 + 15 * h, 125 + 15 * w, w / 2, (math.pi ** 2 - 6) / 24),
              o["law"] == -1 and abs(h5 - 125 - 15 * h) < 1e-6 and abs(w5 - 125 - 15 * w) < 1e-6
              and abs(w / 2 - (math.pi ** 2 - 6) / 24) < 1e-7 and h > 0))
    r.append(("Y4", "computed", "the heavy field: <y^2> = %.4f t^2 (pi^2/12); at %.1f, %.1f and %.1f TeV r_c is %s m, "
              "%s Planck lengths; at strength one %.0e of l5, %.0e of l" % (
                  h, *TEV, ", ".join("%.1e" % x for x in o["own"]), ", ".join("%.1f" % (-x / L_P) for x in o["own"]),
                  -o["own"][1] / o["l5"], -o["own"][1] / TOP),
              abs(h - math.pi ** 2 / 12) < 1e-8 and all(x < 0 for x in o["own"]) and 14 < -o["own"][1] / L_P < 16))
    r.append(("Y5", "computed", "G and B6''s relation move by %.0e" % o["shift"], o["shift"] < 1e-28))
    r.append(("Y6", "computed", "672's holder asks for <y^2> below %.2f r_h^2; our plane's is above zero" % o["skin"],
              o["skin"] < 0 < h))
    r.append(("Y7", "computed", "with it, bubbles of up to %.2f r_h cost less than nothing" % o["bubble"],
              abs(o["bubble"] - 1.2536) < 1e-3))
    r.append(("Y8", "computed", "our plane's push off is %s of 672's least hold, for a body's hole" % ", ".join(
        "%.0e" % x for x in o["push"]), all(0 < x < 1e-6 for x in o["push"])))
    q = o["loops"]
    r.append(("Y8", "estimate", "the particles' share, all counted one way: %s m, %.0e of l5 and %.0e of l at strength "
              "one; a body's hole needs %.1e m, %s times more" % (
                  ", ".join("%.0e" % x for x in q), q[1] / o["l5"], q[1] / TOP, o["need"],
                  ", ".join("%.0f" % (o["need"] / x) for x in q)),
              all(o["need"] / x > 1000 for x in q) and q[1] < 1e-4 * o["l5"]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    caught = 0
    for name, tag in (("sign", "Y1"), ("weights", "Y1"), ("skin", "Y6")):
        MUT[name] = True                                           # skin: a plane with negative energy on its outside
        keep = dict(KINDS)
        if name == "weights":
            KINDS["vector"] = (12, -4)                             # the count of 651, where light takes away
        bad = [x[0] for x in checks(compute()) if not x[3]]
        KINDS.update(keep)
        MUT.clear()
        caught += tag in bad
        print("  mutant %-8s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/3 caught" % caught)
    return caught == 3


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
