#!/usr/bin/env python3
"""ell_ourplane.py -- items 660 and 661.  M rules: "Yes, our plane is made by this field" (the heavy field of 659), and
asks: "And what is the "separate field" now?"  The ruling carried through: the two fields written as one law, the
separate field defined, the numbers now fixed, and all 95 rows read against it.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Built on ell_heavy.py (659), ell_thick.py (657) and ell_separate.py (654).

  P0 (read) M's words 660 and 661.
  P1 (computed, exact) One law for both.  With u the heavy field's angle (tanh(y/t) = sin u on our plane), the separate
     field chi has the mass^2
         m^2 = (B/(l t)) cos^2 u + (M^2/l^2) sin^2 u,
     which is 657's field, with the leak spread as the bend and the mass made by the bending.  So the separate field is a
     second field of spin 0 that feels the first, through the one wave of the first's own law.  Its leak B is how firmly
     our plane pushes it away; M^2 is what it has everywhere else.
  P2 (computed) Its numbers. At l = 8.24 um the leak is 2.5827 and M^2 = -2.7334/l^2, a mass of 0.040 eV taken as a
     size. On our plane its mass^2 is positive, a mass of 0.8 MeV if the heavy field's strength is one. It is stable
     (M^2 above -4, B above 0.87), so it is zero everywhere, and what it gives us is its quantum energy: the dark
     energy. 654's two demands fix the point where nothing is left over, 2.5938 and -2.7362. We sit 0.011 from it, and
     that step is the dark energy, measured and not derived. Its spin is the board's choice of 649, not M's word.
  P3 (computed, exact) The heavy field beside position 2. Position 2's bulk has twice our l (B6), so its plane counts
     as -sigma/4 beside ours, and no field makes a negative push (B5b W6). But the two planes are one surface (275),
     and its push is 3 sigma/4. A field does make that, exactly, with two waves in its law instead of one.
  P4 (computed, exact; the record) The rows. No row is contradicted. 21 do not touch our plane's inside, 32 see it
     from far off, 36 are the small end's, 4 count position 2's plane (P3), and 2 gain by it (B5b, B6'). A smooth
     plane bends space less than the sharp one at every point, ln cosh x <= x, so the corrections the rows allow for a
     plane cover it.
  P5 (computed, exact; READ) The small end's hole stays on our plane. A plane made by a field runs through a hole that
     is not extremal, and is pushed off one that is (Emparan, Gregory and Santos, hep-th/0012100, in four dimensions).
     Ours is not (O2). In five dimensions the field at the hole's edge is pi/4 of what it would be without the hole.
  P6 (computed) Each universe's own leak (650). For universes with our M^2 and l, the offset is zero at a leak 0.001
     below ours, positive up to a leak of 2.79, and never more than about 50 times ours. [654, with a sharp plane,
     reached 115 times.]
  P7 (deduced) What is left. For any l in the window the second leak is 2.56 to 2.59. So the two numbers left are
     201's two, the first leak 1/l and the size of the dark energy. The heavy field's strength is a third. Neither
     leak depends on it: it sets only that field's mass.

python3 ell_ourplane.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import sys
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_heavy as eh  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
RULED, ASKED = "Yes, our plane is made by this field", 'And what is the "separate field" now?'
ELL, HC = eh.ELL, 1.973269804e-7                             # m, eV m
ROWS = {
    "untouched": "H3 Z3a Z3q Z3c Z3d B5pu B5px B8 I1 I2 E3 R0 R1 R2 R3 R4 R5 R6 RECON ENCODE QB",
    "far off": "H2tx O1b O1c O3 O3g Z1q Z1t Z2r Z3b B1 B2 B2t B3 B4a B4d B7 I3 E1u E2u E1x E2x E4r M1 M1P2x FAR WRITE "
               "ARRIVAL GMID SETTLE CLOSE FACE2 SOURCE",
    "small end": "G1 G2 G3 H1 H2 H2tu H2txs O1a O1bs O1cs O2 O3s O3gs Z1ts Z2rs Z3bs B2ts B3s B4ds I3s E1us E2us E1xs "
                 "E2xs E4rs M1s M1P2xs FARs WRITEs ARRIVALs G0s SETTLEs SETTLEa CLOSEs FACE2s SOURCEs",
    "position 2's plane": "B5a B5cs B5c B6",
    "gain": "B5b B6'"}


def one_law():
    """P1: the separate field's wave equation on the heavy field's plane, against 657's"""
    y, t, ell, b, m2, p = sp.symbols("y t ell b m2 p", positive=True)
    s = y / t
    a = -t / ell * sp.log(sp.cosh(s))
    sin2, cos2 = sp.tanh(s) ** 2, 1 / sp.cosh(s) ** 2
    mass = b / (ell * t) * cos2 + m2 / ell ** 2 * sin2
    # chi = e^(-2a) f:  f'' = [p^2 e^(-2a) + mass + 4 a'^2 + 2 a''] f, in units of t
    mine = t ** 2 * (p ** 2 * sp.exp(-2 * a) + mass + 4 * sp.diff(a, y) ** 2 + 2 * sp.diff(a, y, 2))
    e, x = t / ell, p * t
    g, g1 = sp.tanh(s), 1 / sp.cosh(s) ** 2
    theirs = x ** 2 * sp.cosh(s) ** (2 * e) + e * (b - 2) * g1 + e ** 2 * (m2 + 4) * g ** 2
    waves = sp.simplify(sp.exp(-2 * a) - sp.cosh(s) ** (2 * e))          # the part with p^2
    rest = sp.simplify((mine - theirs).subs(p, 0).rewrite(sp.exp))       # the part without it
    return waves, rest


def energy():
    """c4 on our plane for any leak and mass, and how it runs with the plane's thickness"""
    if "poly" not in CACHE:
        mat = np.array([[b ** i * m ** j for i, j in et.MON] for b, m in et.PTS])
        CACHE["poly"] = np.linalg.solve(mat, et.smooth(et.PTS, "kink", 1.0, True))
        CACHE["zero"] = et.sharp(0, 0.)
    c = CACHE["poly"]
    grav = 5 * (CACHE["zero"] + c[et.MON.index((0, 0))])

    def c4(b, m2, big=0.0):
        own = sum(q * b ** i * m2 ** j for q, (i, j) in zip(c, et.MON))
        return grav + et.sharp(b, m2) + own - (135 / 128 + et.run(b, m2)) * big
    return c4


def separate():
    """P2, P6"""
    c4 = energy()
    b = brentq(lambda x: c4(x, et.tie(x)) - et.DARK, 2.2, 3.0)
    m2 = et.tie(b)
    even = brentq(lambda x: c4(x, et.tie(x)), 2.2, 3.0)       # nothing left over
    ends = [brentq(lambda x: c4(x, et.tie(x)) - y, 2.2, 3.0) for y in (et.TOP, 0.0)]
    nu = math.sqrt(4 + m2)
    one = eh.push4(ELL) * 0.5 ** 0.25 * 1e12                 # eV, the heavy field at strength one
    inside = [math.sqrt(b * m * HC / ELL) for m in (eh.UED * 1e12, one, eh.push4(ELL) * (eh.LOOP / 2) ** 0.25 * 1e12)]
    ripple = max((2 - b - nu) * kve(nu, x) - x * kve(abs(nu - 1), x) for x in np.logspace(-3, 4, 300))
    span = []
    for m in (eh.UED * 1e12, one, eh.push4(ELL) * (eh.LOOP / 2) ** 0.25 * 1e12):
        big = math.log(ELL * m / HC)
        zero = brentq(lambda x: c4(x, m2, big), b - 0.05, b + 0.05)
        top = minimize_scalar(lambda x: -c4(x, m2, big), bounds=(b, b + 0.3), method="bounded").x
        span.append((b - zero, brentq(lambda x: c4(x, m2, big), top, b + 0.6), top, c4(top, m2, big) / et.DARK))
    return b, m2, nu, math.sqrt(-m2) * HC / ELL, inside, ripple, span, (even, et.tie(even), ends)


def beside():
    """P3: one surface between a bulk of radius l and one of radius r l, made by a field: exact"""
    y, t, k, ell, u = sp.symbols("y t k ell u", positive=True)
    r = 2
    mean, diff = (1 / ell + 1 / (r * ell)) / 2, (1 / ell - 1 / (r * ell)) / 2
    a1 = -mean * sp.tanh(y / t) - diff
    f2 = 3 * mean * t / k
    p1 = sp.sqrt(f2) / (t * sp.cosh(y / t))
    w = 6 / k * (mean * sp.sin(u) + diff)                    # a superpotential: a' = -(k/6) W
    v = sp.diff(w, u) ** 2 / (8 * f2) - k / 6 * w ** 2
    at = {sp.cos(u): 1 / sp.cosh(y / t), sp.sin(u): sp.tanh(y / t)}
    left = [sp.diff(p1, y) + 4 * a1 * p1 - sp.diff(v, u).subs(at) / sp.sqrt(f2), sp.diff(a1, y) + k / 3 * p1 ** 2,
            6 * a1 ** 2 - k * (p1 ** 2 / 2 - v.subs(at))]
    push = sp.integrate(f2 / t ** 2 / sp.cosh(y / t) ** 2, (y, 0, sp.oo)) * 2
    waves = sp.expand(v - v.subs(u, -u))                      # the odd part: a second wave
    sides = [sp.simplify(sp.limit(a1.rewrite(sp.exp), y, z)) for z in (sp.oo, -sp.oo)]
    return [sp.simplify(z.rewrite(sp.exp)) for z in left], sp.simplify(push / (6 / (k * ell))), sp.simplify(waves), sides


def rows():
    spec = importlib.util.spec_from_file_location("e660_wt", os.path.join(os.path.dirname(HERE), "warptheorem.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ids = [r[1].split()[0] for r in mod.LEMMAS_NOW]
    mine = {k: v.split() for k, v in ROWS.items()}
    flat = sorted(x for v in mine.values() for x in v)
    x = np.linspace(0, 40, 4001)
    less = bool(np.all((np.logaddexp(x, -x) - math.log(2)) * (1.05 if MUT.get("bend") else 1) <= x + 1e-15))
    return sorted(ids) == flat, len(ids), {k: len(v) for k, v in mine.items()}, less


def through():
    """P5: the field's core solution around a five-dimensional hole, edge value over the flat one"""
    s = solve_ivp(lambda r, z: [z[1], (3 * z[0] / r ** 2 - (3 / r - 1 / r ** 3) * z[1]) / (1 - 1 / r ** 2)],
                  (1 + 1e-6, 400), [1 + 1.5e-6, 1.5], rtol=1e-11, atol=1e-13).y[:, -1]
    return 1 / s[1]


def compute():
    if "o" not in CACHE or MUT:
        CACHE["o"] = {"words": RULED in el._item(660) and ASKED in el._item(661), "law": one_law(), "sep": separate(),
                      "pair": beside(), "rows": rows(), "hole": through()}
    return CACHE["o"]


def checks(o):
    r = [("P0", "read", "M's words 660 and 661", o["words"])]
    r.append(("P1", "computed", "the separate field's equation on the heavy field's plane less 657's: %s and %s"
              % o["law"],
              o["law"] == (0, 0)))
    b, m2, nu, size, inside, ripple, span, (even, mass, ends) = o["sep"]
    r.append(("P2", "computed", "leak %.4f, mass^2 %.4f/l^2, %.3f eV; on our plane %.2f MeV at strength one, %.2f to "
              "%.1f over the heavy field's range; stable: %.2f above -4, leak %.2f above the edge; its force falls as "
              "1/r^%.2f; nothing is left over at %.4f and %.4f; %.3f to %.3f over the window" % (
                  b, m2, size, inside[1] / 1e6, inside[0] / 1e6, inside[2] / 1e6, m2 + 4, b - 2 + nu, 3 + 2 * nu, even,
                  mass, *ends), abs(even - 2.5938) < 1e-3 and
              abs(b - 2.5827) < 1e-3 and abs(m2 + 2.7334) < 1e-3 and ripple < 0 and 0.7e6 < inside[1] < 0.9e6))
    left, share, wave, sides = o["pair"]
    r.append(("P3", "computed", "the one surface: equations left %s; its push %s of ours; the second wave %s; the "
              "sides' slopes %s" % (left, share, wave, sides),
              left == [0, 0, 0] and share == sp.Rational(3, 4) and wave != 0))
    whole, n, count, less = o["rows"]
    r.append(("P4", "computed; the record", "%d rows, each in one class: %s; a smooth plane never bends more than a "
              "sharp one: %s" % (n, count, less), whole and n == 95 and less))
    r.append(("P5", "computed; READ", "the field at the hole's edge is %.5f of the flat value, pi/4 = %.5f" % (
        o["hole"], math.pi / 4), abs(o["hole"] - math.pi / 4) < 1e-4))
    r.append(("P6", "computed", "with our bulk's M^2 and l a universe's offset is zero %.4f to %.4f below our leak, "
              "positive up to a leak of %.2f to %.2f, and largest at %.2f, %.0f to %.0f times ours" % (
                  min(x[0] for x in span), max(x[0] for x in span), min(x[1] for x in span), max(x[1] for x in span),
                  span[1][2], min(x[3] for x in span), max(x[3] for x in span)),
              all(0 < x[0] < 2e-3 and 2.7 < x[1] < 2.9 and 40 < x[3] < 60 for x in span)))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    want, caught = {"bend": "P4"}, 0
    for m in want:
        MUT.clear()
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        caught += want[m] in bad
        print("  mutant %-8s %s" % (m, "caught by " + ", ".join(bad) if want[m] in bad else "MISSED " + str(bad)))
    MUT.clear()
    keep = ROWS["far off"]
    ROWS["far off"] = keep.replace("GMID ", "")
    CACHE.pop("o")
    bad = [x[0] for x in checks(compute()) if not x[3]]
    caught += "P4" in bad
    print("  mutant %-8s %s" % ("dropped", "caught by " + ", ".join(bad) if "P4" in bad else "MISSED " + str(bad)))
    ROWS["far off"] = keep
    print("%d/%d caught" % (caught, len(want) + 1))
    return caught == len(want) + 1


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
