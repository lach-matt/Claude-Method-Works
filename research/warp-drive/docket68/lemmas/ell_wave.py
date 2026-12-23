#!/usr/bin/env python3
"""ell_wave.py -- item 643 (M: "offset could be a constant of for each cell, but because motion is mass within the bulk,
the offset acts as a wave or field moving between the push and pull").  What moves when a cell sits between the bulk's
pull and its own push, and whether the offset moves with it.
Worked in the conversation (computed, stdlib + sympy + scipy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Sources, READ: [GS] Garriga and Sasaki, hep-th/9912118; [GT] Garriga and Tanaka,
hep-th/9911055; Planck 2018's N_eff through ell_bulkmass.py; DESI DR2 through b1_matter.py.

  W0 (read) M's words 643, verbatim.
  W1 (READ; computed, exact) The offset is a constant for each cell, and one thing rides on it.  With an empty bulk our
     expansion obeys H^2 = (push^2 - pull^2) + C/a^4 + matter.  The first part never changes.  C is mass within the bulk:
     it "arises from the mass of a spherical object inside the bulk" and "dilutes like radiation" [GS].
  W2 (computed, exact) Nudged off its balance, a cell settles back without swinging.  The departure falls as 1/a^4, 55
     times for each e-fold of expansion.  So the offset does not oscillate between push and pull.
  W3 (READ; computed) That moving part is far too small to be seen in the dark energy.  Planck's limit on extra radiation
     leaves it at most 7e-6 of the offset today and 3e-5 at redshift 0.4, where DESI's preferred curves sit 7 to 19 % up.
  W4 (computed) A wave in the bulk cannot pass for the offset.  To look constant, a wave has to be slower than the
     expansion: for w below -0.9 its mass must be under 0.65 H.  The bulk's waves are massless or at least 1.5 H (639),
     and from 1.5 H up they swing and thin out as matter does.  The margin that holds gravity to a cell also keeps the
     constant and the waves apart.
  W5 (READ; computed) There is a field between the push and the pull, and our gravity needs it.  Our plane bends where
     matter is, by G M l/(3 r c^2): 5e-12 m at the Sun's edge, 1.7e-15 m at the Earth's surface, for l = 7.43 um.  That
     bending turns the wrong 1/3 in five-dimensional gravity into Einstein's 1/2 [GT].  It follows matter and does not
     travel on its own.
  W6 (deduced) With motion as mass (635), a wave standing in the outside directions is a mass to us and gathers like
     matter.  So M's bulk motion belongs with the dark matter of 635, not with the dark energy.
  W7 (deduced) For the offset itself to move, a push or the pull would have to change, and that takes a field that sets
     them.  B8 has none.  If DESI's change is confirmed, that field, or a drifting share (640), is what to look for.  No
     register row rests on W0-W6, and none changes.

python3 ell_wave.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import re
import sys

import sympy as sp
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ("Yes, I accept habitability in that limited role.", "offset could be a constant of for each cell, but because "
         "motion is mass within the bulk, the offset acts as a wave or field moving between the push and pull")
G, C, ELL = 6.6743e-11, 2.99792458e8, 7.428e-6


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def settle():
    """The equation of a small departure from the constant rate, C eliminated, and its rates in units of H."""
    t, h, e, lam = sp.symbols("t h e lam")
    eps = sp.Function("eps")
    a = sp.exp(h * t) * (1 + e * eps(t))
    rate = sp.diff(a, t) / a
    power = 6 if MUT.get("wrong_power") else 4                # H^2 = h^2 + C/a^power
    eq = sp.diff(rate, t) + sp.Rational(power, 2) * (rate ** 2 - h ** 2)
    lin = sp.simplify(sp.diff(eq, e).subs(e, 0))
    poly = sp.simplify(lin.subs(eps(t), sp.exp(lam * h * t)).doit() / sp.exp(lam * h * t) / h ** 2)
    return sorted(sp.solve(sp.expand(poly), lam))


def slowest(m):
    """The slowest falling rate of a wave of mass m H in an expanding cell, and the w it shows."""
    lam = -1.5 + (math.sqrt(2.25 - m * m) if m < 1.5 else 0.0)
    return lam, -1 - 2 * lam / 3


def followed(m, span=40.0):
    """w of the same wave followed numerically: the energy's fall between two long windows."""
    def rhs(_, y):
        return [y[1], -3 * y[1] - m * m * y[0]]
    n = 40000
    s = solve_ivp(rhs, (0, span), [1, 0], t_eval=[span * i / n for i in range(n + 1)], rtol=1e-10, atol=1e-40)
    en = [(v * v + m * m * x * x) * math.exp(3 * (t if m > 1.5 else 0)) for t, x, v in zip(s.t, *s.y)]
    half = n // 2
    one, two = sum(en[n // 4:half]) / (half - n // 4), sum(en[3 * n // 4:]) / (n - 3 * n // 4 + 1)
    fall = (math.log(two) - math.log(one)) / (span / 2)
    return -1 - (fall - (3 if m > 1.5 else 0)) / 3


def dark(a, w0, wa):
    return a ** (-3 * (1 + w0 + wa)) * math.exp(3 * wa * (a - 1))


def compute():
    o = {"words": [w in _item(643) for w in WORDS], "rates": settle()}
    o["per"] = math.exp(-float(min(o["rates"])))
    spec = importlib.util.spec_from_file_location("e643_b6", os.path.join(HERE, "ell_bulkmass.py"))
    src = open(spec.origin, encoding="utf-8").read()
    o["neff"] = "N_eff = 2.99 +- 0.17" in src
    extra = max(abs(2.99 + s * 2 * 0.17 - 3.046) for s in (1, -1))
    photons = 2.473e-5 / 0.6736 ** 2
    o["rides"] = extra * 7 / 8 * (4 / 11) ** (4 / 3) * photons / 0.6847
    fits = ((-0.838, -0.62), (-0.667, -1.09), (-0.752, -0.86))
    b1 = " ".join(open(os.path.join(HERE, "b1_matter.py"), encoding="utf-8").read().split())
    o["desi"] = all("%.3f +- " % w in b1 for w, _ in fits)
    o["peak"] = [max((dark(1 / (1 + z / 1000), *f) - 1, z / 1000) for z in range(1, 1500)) for f in fits]
    o["limit"] = math.sqrt(2.25 - (1.5 - 0.15) ** 2)          # w = -0.9
    o["waves"] = [slowest(m)[1] for m in (0.3, 1.5, 3.0, 10.0)]
    o["check"] = [followed(m) for m in (0.3, 3.0, 10.0)]
    third = 6 if MUT.get("half_bend") else 3
    o["bend"] = [G * m * ELL / (third * r * C ** 2) for m, r in ((1.989e30, 6.957e8), (5.972e24, 6.371e6))]
    return o


def checks(o):
    r = [("W0", "read", "M's words 643 verbatim", all(o["words"]))]
    r.append(("W1", "read", "the constant and C/a^4, as [GS] has them; the departure's rates in H: %s" % o["rates"],
              o["rates"] == [-4, 0]))
    r.append(("W2", "computed", "a departure falls %.0f times per e-fold, with no swing" % o["per"],
              54 < o["per"] < 56 and all(x.is_real for x in o["rates"])))
    lo, hi = min(p[0] for p in o["peak"]), max(p[0] for p in o["peak"])
    r.append(("W3", "computed", "riding part at most %.1e today, %.1e at z = 0.4; DESI's curves up %.0f to %.0f %% at "
              "z = %.2f to %.2f" % (o["rides"], o["rides"] * 1.4 ** 4, 100 * lo, 100 * hi, min(p[1] for p in o["peak"]),
                                max(p[1] for p in o["peak"])),
              o["neff"] and o["desi"] and 6e-6 < o["rides"] < 8e-6 and 0.06 < lo < 0.08 and 0.18 < hi < 0.2))
    w, c = o["waves"], o["check"]
    r.append(("W4", "computed", "w = -0.9 needs a mass under %.2f H; at 0.3, 1.5, 3 and 10 H, w = %.2f, %.2f, %.2f, "
              "%.2f; followed at 0.3, 3, 10: %.2f, %.2f, %.2f" % (o["limit"], *w, *c),
              0.64 < o["limit"] < 0.66 and w[0] < -0.97 and w[1] == w[2] == w[3] == 0
              and abs(c[0] - w[0]) < 5e-3 and abs(c[1]) < 2e-2 and abs(c[2]) < 2e-2))
    r.append(("W5", "computed", "our plane bends by %.1e m at the Sun's edge and %.1e m at the Earth's surface"
              % tuple(o["bend"]), 5.2e-12 < o["bend"][0] < 5.3e-12 and 1.7e-15 < o["bend"][1] < 1.75e-15))
    r.append(("W6", "deduced", "a standing bulk wave shows w = %.0f, as matter does" % w[3], w[3] == 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("wrong_power", "half_bend"), 0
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
