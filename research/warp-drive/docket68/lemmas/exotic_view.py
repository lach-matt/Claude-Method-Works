#!/usr/bin/env python3
"""exotic_view.py -- item 683: what exotic matter looks like in and from the bulk, and what sets two corridors apart.

Gravity's lines leave our plane near anything small.  Someone who can see only the plane counts fewer lines the further
out they stand, and by ordinary gravity that can only mean something with less than no weight in between.  That is exotic
matter as our plane reads it (X1, X2).  In the bulk there is nothing there: the space is empty and bent (X3).  It is M's
212, "Z's reflection creating the appearance", and it is published (READ: hep-th/0003061, gr-qc/0212112).  The more
outside directions gravity can leave by, the more exotic the reading, and with none there is no exotic matter at all.
The reading around a README's hole is of the wrong sort to hold a passage open (X4).  And a beam of
light is squeezed from the outside directions by just as much as our plane reads it spread (X8): M's coin (117) and pair
(183), exactly.

The theorem's corridor is one passage with two destinations: position 2 in a second universe (454), or within ours (the
register's "within one universe" rows), where nothing yet says at what place.  The magnetic corridor (445) is another
object, set aside by M at 446 and not the theorem's (494).  X5 to X7 are its figures beside ours.

WHAT THIS IS NOT.  X1 to X4 take our plane to cut the hole through its middle, and leave out the plane's own weight.  The
eight-dimensional line holds only nearer than the walls' reach a, far inside any hole here.

python3 exotic_view.py [--selftest | --mutants]
"""
import math
import os
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import matter_in as mi  # noqa: E402

MUT = {}
hc, mm, wh = mi.hc, mi.mm, mi.wh
C, G = hc.C, mi.G
WORDS = ("surprising that it addresses a corridor in our universe", "1 or 2 separate corridors? What sets them apart?",
         "what does exotic matter actually look like in/from our current 8D bulk?")
r, a = sp.symbols("r a", positive=True)


def reading(n):
    """X1: a hole of radius a whose pull falls as (a/r)^n, read on our plane by four-dimensional gravity: weight,
    push along r and push sideways, times 8 pi G/c^4, from f = 1 - (a/r)^n and Einstein's equations for
    -f dt^2 + dr^2/f + r^2"""
    n = 1 if MUT.get("no leak") else n
    f = 1 - (a / r) ** n
    rho = sp.simplify((1 - f - r * sp.diff(f, r)) / r ** 2)
    along = sp.simplify((r * sp.diff(f, r) - 1 + f) / r ** 2)
    side = sp.simplify(sp.diff(f, r, 2) / 2 + sp.diff(f, r) / r)
    return rho, along, side


def total(n):
    """X2: all the weight our plane reads outside the hole, in a c^2/G"""
    return sp.integrate(reading(n)[0] * r ** 2 / 2, (r, a, sp.oo)) / a


def empty(dims):
    """X3: the hole in this many dimensions is a solution with nothing in it: Einstein's two empty-space conditions"""
    n = dims - 3
    f = 1 - (a / r) ** n
    return (sp.simplify(sp.diff(f, r, 2) + (dims - 2) * sp.diff(f, r) / r),
            sp.simplify((dims - 3) * (1 - f) - r * sp.diff(f, r)))


def coin(n):
    """X8: M's coin (117, 183): along a light ray, what our plane reads (weight and push), and the bulk's own squeeze on
    it from the outside directions, for a ray going outward and one going round.  From the hole's curvature:
    R(t,n,t,n) = f'/2r, R(r,n,r,n) = -f'/2r, R(w,n,w,n) = (1 - f)/r^2, with n - 1 outside directions"""
    f = 1 - (a / r) ** n
    rho, along, side = reading(n)
    t, w = sp.diff(f, r) / (2 * r), (1 - f) / r ** 2
    out = 1 if MUT.get("no leak") else n - 1
    return [(sp.simplify(rho + along), sp.simplify(out * (t - t))),
            (sp.simplify(rho + side), sp.simplify(out * (t + w)))]


def body():
    """X2: a body's hole: what it weighs, what our plane reads just outside it, the negative weight round it, the
    exotic matter a throat as wide would need (kg), and how far out the reading comes right, in ell"""
    h = hc.hole(hc.BODY)
    near = h["rh"] * C ** 2 / (2 * G)
    return h["m"], near, near - h["m"], wh.throat_mass(h["rh"]), h["rh"] ** 2 * C ** 2 / (2 * G * h["m"]) / hc.TOP


def ways():
    """X5: the magnetic corridor, at the record's widest hole and at the size for a person: the furthest apart its
    mouths can stand (m), the way through as seen from outside (m), and the traveller's own clock (s)"""
    out = []
    for q, wide in ((mm.point(mm.R_EARTH_CAP, mm.ell()), mm.R_EARTH_CAP), (mm.mm_case(), 0.05 * mm.C)):
        out.append((q["l"], math.pi * q["l"], math.pi * wide / C, q["Tmax"]))
    return out


def compute():
    text = " ".join(el._item(683).split())
    h = hc.hole(hc.BODY)
    return {"words": all(w in text for w in WORDS), "read": {n: reading(n) for n in (1, 2, 5)},
            "total": {n: total(n) for n in (2, 5)}, "empty": [empty(d) for d in (5, 8)],
            "coin": {n: coin(n) for n in (2, 5)}, "body": body(), "ways": ways(),
            "ours": (2 * h["rh"], 2 * h["rh"] / C)}


def checks(o):
    q = [("X0", "read", "M's words 683", o["words"])]
    one, two, five = (o["read"][n] for n in (1, 2, 5))
    unit = {n: [sp.simplify(v * r ** (n + 2) / a ** n) for v in o["read"][n]] for n in (1, 2, 5)}
    q.append(("X1", "computed, exact", "what our plane reads round a hole, weight, push along and push sideways: with "
              "no outside direction %s; with one %s; with four %s, in (a/r)^n/r^2" % (unit[1], unit[2], unit[5]),
              all(v == 0 for v in one) and unit[2] == [-1, 1, -1] and unit[5] == [-4, 4, -10]))
    m, near, neg, throat, right = o["body"]
    q.append(("X2", "computed, exact; numbers", "outside the hole that comes to %s and %s of a c^2/G; a body's hole "
              "weighs %.0f kg, reads as %.1e kg close by, and is wrapped in %.1e kg below nothing; the reading comes "
              "right past %.2f ell" % (o["total"][2], o["total"][5], m, near, neg, right),
              all(v == -sp.Rational(1, 2) for v in o["total"].values()) and near > 1e9 * m and 0.5 < right < 1))
    q.append(("X3", "computed, exact", "in five dimensions and in eight the same hole has nothing round it: %s"
              % o["empty"],
              all(v == 0 for e in o["empty"] for v in e)))
    q.append(("X4", "computed, exact", "weight and push along the way through add to %s and %s, not less: the reading "
              "is %.0f times what a throat as wide needs, and of the wrong sort; sideways they add to %s and %s" % (
                  sp.simplify(two[0] + two[1]), sp.simplify(five[0] + five[1]), neg / throat,
                  sp.simplify((two[0] + two[2]) * r ** 4 / a ** 2), sp.simplify((five[0] + five[2]) * r ** 7 / a ** 5)),
              two[0] + two[1] == 0 and sp.simplify(five[0] + five[1]) == 0 and unit[2][0] + unit[2][2] == -2))
    w, p = o["ways"]
    q.append(("X5", "computed on READ relations", "the magnetic corridor at %.2g mm: mouths up to %.3g m apart, %.3g m "
              "through as seen outside; for a person: up to %.2g light years apart, %.2g years as seen outside, %.2f s "
              "by their own clock" % (1e3 * mm.R_EARTH_CAP, w[0], w[1], p[0] / 9.4607e15, p[1] / C / 3.156e7, p[2]),
              all(v[1] > v[0] for v in (w, p)) and p[2] < 1))
    q.append(("X6", "computed on READ relations", "it stays open below %.0e K, and above that it is two separate holes"
              % w[3], w[3] < 1e-3))
    q.append(("X7", "computed", "the passage to position 2 is %.0e m and %.0e s across, for a body" % o["ours"],
              o["ours"][0] < 1e-15))
    both = [sp.simplify(u + v) for n in (2, 5) for u, v in o["coin"][n]]
    q.append(("X8", "computed, exact", "along a light ray, outward or round the hole, what our plane reads and the "
              "squeeze from the outside directions add to %s, with one outside direction and with four" % both,
              all(v == 0 for v in both)))
    return q


def selftest():
    q = checks(compute())
    for tag, status, text, ok in q:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in q if x[3])
    print("selftest: %d/%d" % (n, len(q)))
    return n == len(q)


def mutants():
    """gravity that never leaves our plane: then nothing exotic may be read"""
    MUT["no leak"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] no leak: %s" % ("caught" if bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % bool(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
