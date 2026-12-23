#!/usr/bin/env python3
"""ell_oneconstant.py -- item 656 (M: "varying planck length is not the same as each universe has a different distinct
planck length. Some universe may share this value"; and of the leak and G: "both, they are the same").  Whether the leak
and the strength of gravity can be one constant.
Worked in the conversation (computed, stdlib + scipy + sympy; deduced where marked; not verified by a separate session);
2026-12-23.  Built on ell_leak.py (649), ell_onecone.py (653), ell_separate.py (654); the record's 200, 201, 641.

  S0 (read) M's words 656, verbatim.
  S1 (computed, exact) For gravity they are the same, and the theorem has it already.  Gravity's wave that we feel has
     the share 1/l of itself at our plane, for each unit of depth.  So G = G5 x (1/l): the strength of our gravity is how
     much of the bulk's leaks in.  From the same number come the Planck length, l_P^2 = l5^3/l, and the push, sigma = 3
     c^4/(4 pi G5 l).  Nothing is added to the plane, so the light cone of 328 is kept (653 N1 with no term of its own).
  S2 (the record; computed) 587 has no gap.  In 641's chain 1/l^2 is the shared pull less the pushes of a universe's own
     walls.  So l, and the Planck length with it, can vary; universes with the same walls share one value.
  S3 (computed) M's 650 then holds in this form: gravity in the bulk is massive as a whole, 2.6e21 kg in one pixel at
     8.24 um, and sparse up close, 6e-41 of its Planck energy in one smallest cell.
  S4 (computed; deduced) Can the separate field's leak be that number too?  Only if the field has one mass everywhere.
     The law then ties its leak to l, universe by universe, and everything follows from one number.  l is 1.64 of the
     field's wavelengths hbar/(m c), as 606 has it ("it also defines the wavelength").  At 8.24 um, 90 % of observers
     would find gravity between ours and 11 % stronger.
  S5 (computed; the record) That fails at position 2.  Its bulk has l twice ours (B6), and there the field's mass^2 would
     be -10.8/l^2, under the floor of -4.  The field would run away in any bulk with l over 1.22 of ours.
  S6 (deduced) So there are two leaks and two numbers, and they are 201's: gravity's, 1/l, which is G and sigma; and the
     separate field's, 2.48, which is the dark-energy offset.
  S7 (deduced) A correction to 655.  "It doesn't create the strength of gravity" is right of the separate field and wrong
     of what leaks as gravity.  No register row changes.

python3 ell_oneconstant.py [--selftest | --mutants]
"""
import math
import os
import sys

import sympy as sp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ell_leak as el  # noqa: E402
import ell_onecone as eo  # noqa: E402

MUT, CACHE = {}, {}
WORDS = ("but varying planck length is not the same as each universe has a different distinct planck length. Some "
         "universe may share this value.", "both, they are the same.")
G, C, LP, ELL = 6.6743e-11, 2.99792458e8, 1.616255e-35, 8.24e-6
GRID = (2.02, 2.1, 2.2, 2.3, 2.4, 2.44, 2.48, 2.5, 2.52)


def compute():
    o = {"words": [w in el._item(656) for w in WORDS]}
    y, l, g5, hb, c = sp.symbols("y l G5 hbar c", positive=True)
    weight = sp.exp(-(2 if not MUT.get("flat_weight") else 3) * y / l)     # gravity's own wave, squared, along the depth
    here = 1 / (2 * sp.integrate(weight, (y, 0, sp.oo)))
    g4 = g5 * here
    o["same"] = (sp.simplify(here - 1 / l), sp.simplify(hb * g4 / c ** 3 - (hb * g5 / c ** 3) / l),
                 sp.simplify(3 * c ** 4 / (4 * sp.pi * g4 * l ** 2) - 3 * c ** 4 / (4 * sp.pi * g5) * here))
    o["cone"] = sp.simplify(eo.symbol()[0])
    k8, a = sp.symbols("K8 a", positive=True)
    k5 = k8 - 3 / a ** 2                                          # 641's chain: the pull less three walls' pushes
    o["vary"] = sp.diff(1 / sp.sqrt(k5), a)
    l5 = (LP ** 2 * ELL) ** (1 / 3)
    o["whole"] = (3 * C ** 2 * ELL / (4 * math.pi * G), 3 / (4 * math.pi) * (l5 / ELL) ** 2)
    if "c4" not in CACHE:
        hs = el.heat()
        coef = {k: sp.lambdify((el.M2, el.B), hs[k]) for k in hs if k <= el.HALF}
        tab, grav = el.table(list(GRID)), el._load("ell_fermion").G_CONST
        CACHE["c4"] = CubicSpline(GRID, [grav + el.scalar(el.tie(b), b, tab[:, i], coef) for i, b in enumerate(GRID)])
    c4 = CACHE["c4"]
    dark = 16 * math.pi ** 2 * (ELL * 1e6 / el.L_DE) ** 4
    b0 = brentq(lambda b: float(c4(b)) - dark, 2.44, 2.52)
    m2 = el.tie(b0)

    def offset(r):                                                # another universe, l = r x ours, one mass, the law
        want = m2 * r * r
        return float(c4(brentq(lambda b: el.tie(b) - want, 2.05, 2.52))) / r ** 4 / dark
    none = brentq(lambda b: float(c4(b)), 2.44, 2.52)
    o["wave"] = math.sqrt(-el.tie(none))
    o["ours"], o["mass"] = (b0, m2), math.sqrt(-m2) / ELL * 1.973269804e-7
    o["zero"] = math.sqrt(el.tie(none) / m2)
    o["strip"] = [brentq(lambda r, t=t: offset(r) - t, 0.895, o["zero"] - 1e-7) for t in (0.6, 115)]
    ratio = 2 if not MUT.get("same_bulk") else 1                  # B6: k_R = k_L/2, so position 2's l is twice ours
    o["second"], o["limit"] = m2 * ratio ** 2, 2 / math.sqrt(-m2)
    return o


def checks(o):
    r = [("S0", "read", "M's words 656 verbatim", all(o["words"]))]
    r.append(("S1", "computed, exact", "gravity's share at our plane is 1/l to %s; l_P^2 = l5^3/l to %s; the push from "
              "the same number to %s; the light cone kept: %s" % (*o["same"], o["cone"] == 0), o["same"] == (0, 0, 0)
              and o["cone"] == 0))
    r.append(("S2", "the record; computed", "l moves with a universe's own walls: dl/da = %s" % o["vary"],
              o["vary"] != 0))
    r.append(("S3", "computed", "one pixel: %.1e kg; one smallest cell: %.0e of its Planck energy" % o["whole"],
              2.6e21 < o["whole"][0] < 2.7e21 and 5e-41 < o["whole"][1] < 7e-41))
    s = o["strip"]
    r.append(("S4", "computed", "one mass everywhere, %.4f eV at 8.24 um: l is %.4f of the field's wavelengths when "
              "nothing is left over; observers' l from %.4f down to %.3f of ours, so gravity up to %.0f %% stronger" % (
                  o["mass"], o["wave"], *s, 100 * (1 / s[1] - 1)), abs(o["wave"] - 1.6416) < 1e-3 and s[0] > 1
              and 0.89 < s[1] < 0.91 and 1 < o["zero"] < 1.001))
    r.append(("S5", "computed; the record", "position 2's bulk: mass^2 l^2 = %.2f against the floor of -4; the field is "
              "stable only for l under %.3f of ours" % (o["second"], o["limit"]), o["second"] < -4
              and 1.21 < o["limit"] < 1.23))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("flat_weight", "same_bulk"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-12s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
