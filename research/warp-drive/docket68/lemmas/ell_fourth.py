#!/usr/bin/env python3
"""ell_fourth.py -- item 663.  M: "Yes, look for a cause for the step. All of this suggests yet another field".  A fourth
field, beside gravity, the separate field and the heavy field, tested as the cause of the dark energy.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Built on ell_thick.py (657), ell_ourplane.py (660), ell_step.py (662),
ell_second.py (640) and ell_many.py (642).  Sources, READ: [BP] Bousso and Polchinski, hep-th/0004134; [DL] Duff and
Liu, hep-th/0010171, abstract; [KMT] Kim, Mota and Tamosiunas, 2607.28918v3, abstract; [HSC] 2611.34650v1, abstract.

  U0 (read) M's words 663.
  U1 (computed, exact) One formula for every plain field.  A field with no number of its own feels our plane only through
     its weight w: 3 for gravity and a massless scalar, 1 for light in the bulk, 0 for a field that ignores size, +-2c
     for matter of spin 1/2 with bulk mass c/l.  In 657's terms b = (3 - w)/2 and M^2 = (w + 1)^2/4 - 4, and its
     dependence on the witness is -w (w - 2)(w^2 - 2w - 12)/128.
  U2 (computed) An ordinary fourth field is no cause.  Whatever joins the balance is balanced: the separate field's two
     numbers move, and again nothing is left over.  Done for ten additions, from one massless scalar to twenty; the leak
     then lies between 2.10 and 3.47.  The weight-0 field gives exactly nothing on a plane with real thickness.
     [Corrects what 8.24 um rests on: 648's single crossing field gives 31/2560 on a plane with no thickness, and
     nothing on ours, since 660.  8.24 um stays as an example only.]
  U3 (computed at 659; deduced) A fourth field is needed all the same.  Each of the three fields has one law for the
     whole bulk.  The heavy field's law allows one plane, with one push; since 660 the separate field's leak is a number
     in that same bulk law, no longer the plane's own.  So with three fields every universe in our bulk would be alike.
     M ruled at 650 that each has its own number.  Something has to differ from one universe to the next.
  U4 (READ; deduced) The kind that does both is 639's field with four indices.  It is constant all through a universe, it
     "has no local dynamics but contributes a positive energy density" [BP], and its value changes only at an edge
     between universes, in whole steps.  Nothing in it depends on the witness, on l or on our plane, so the balance does
     not touch it.
  U5 (computed; READ) Its size.  640's form, n^2 pi hbar c/V, now stands alone, because the rest cancels.  With one step
     the outside share V is 117 um each way for any l, 11 to 176,000 l.  Universes then have 0, 1, 4, 9 ... times our
     dark energy.  [BP]'s single field fails, since it has a large leftover to cancel; ours has none if the balance is
     exact.  If the neighbour in the depth is free to move, the share is at least 162 l deep (640), so 52 um in the other
     three directions at 8.24 um.  An edge heavier than (2.4 meV)^3 keeps us from slipping to zero in our age.
  U6 (computed) Our offset is then an ordinary one.  With 642's count and every step equally likely above zero, 35
     percent of observers find one step (25 for smaller galaxies), against 7.5 (3.5) when offsets are spread evenly.  If
     universes with no step count as well, 20 percent find one step (17) and 43 percent none (32).
  U7 (computed; READ) The other kind is a field slowly rolling, lighter than our expansion rate, 1.4e-33 eV.  It would
     change with time.  DESI's w0 = -0.838 would be a slope of 1.05 in Planck units.  In 2026 that signal is called
     "fragile and specification-dependent" [KMT]; another set finds 2.4 sigma for it [HSC].  So a constant stands, and
     this is the test between the two.
  U8 (computed; READ) The four-index field has waves in the bulk, though not in four dimensions.  In five dimensions
     they are those of one massless scalar [DL], and they join the balance: the leak moves from 2.594 to 2.669.  In 8D
     there are more, and they are not worked out.
  U9 (deduced) What it leaves.  The cause has a kind but not yet a size: the step is traded for the share V, which
     nothing sets.  And the dark energy no longer says anything about l.  Recorded, not proposed: a field of weight 2
     needs no balancing and would leave c4 = 0.0275, l = 10.1 um; no known field has that weight.  No register row
     changes.

python3 ell_fourth.py [--selftest | --mutants]
"""
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_heavy as eh  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_many as em  # noqa: E402
import ell_ourplane as eo  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("look for a cause for the step", "All of this suggests yet another field")
HC, RHO, HUBBLE = 3.16152677e-26, 5.25e-10, 1.37e26          # J m, J/m^3, m
EV = 1.973269804e-7                                          # eV m
# what is added to the balance: (how many parts, weight); matter counts with a minus sign
ADD = {"one massless scalar": [(1, 3)], "the same, odd across our plane": [(1, -3)], "light in the bulk": [(3, 1)],
       "a field that ignores size": [(1, 0)], "matter, bulk mass 1/2l": [(-4, 1)], "matter, bulk mass 1/l": [(-4, 2)],
       "matter, bulk mass 3/2l": [(-4, 3)], "three massless scalars": [(3, 3)], "ten massless scalars": [(10, 3)],
       "twenty massless scalars": [(20, 3)]}


def family():
    """U1: a field whose action carries the factor e^(w a) in the bulk's own depth, against 657's field"""
    y, t, ell, w = sp.symbols("y t ell w", positive=True)
    a = -t / ell * sp.log(sp.cosh(y / t))
    a1, a2 = sp.diff(a, y), sp.diff(a, y, 2)
    b, m2 = (3 - w) / 2, (w + 1) ** 2 / 4 - 4

    def well(k):
        return k / 2 * (a2 + a1 ** 2) + k ** 2 / 4 * a1 ** 2     # (k/2)A'' + (k/2)^2 A'^2 in the flat depth, over e^(2a)
    mass = b / (ell * t) / sp.cosh(y / t) ** 2 + m2 / ell ** 2 * sp.tanh(y / t) ** 2
    same = sp.simplify((well(w) - well(sp.Integer(3)) - mass).rewrite(sp.exp))
    run = (16 * m2 ** 2 - 64 * m2 * b * b + 128 * m2 * b + 24 * m2 + 32 * b ** 4 - 192 * b ** 3 + 192 * b * b + 48 * b
           + 27) / sp.Integer(128)
    return same, sp.expand(run + w * (w - 2) * (w * w - 2 * w - 12) / 128), run.subs(w, 3)


def weight(w):
    return (3 - w) / 2, (w + 1) ** 2 / 4 - 4


def part(b, m2):
    """c4 of one part on our plane, and its dependence on the witness"""
    c = CACHE["poly"]
    return et.sharp(b, m2) + sum(q * b ** i * m2 ** j for q, (i, j) in zip(c, et.MON)), et.run(b, m2)


def setup():
    eo.energy()
    CACHE["poly"] = eo.CACHE["poly"]


def balance(name):
    """U2: the separate field's two numbers when more is added: same for every witness, and nothing left over"""
    if "poly" not in CACHE:
        setup()
    grav = part(0, 0.0)
    add = [sum(n * part(*weight(w))[i] for n, w in ADD.get(name, [])) for i in (0, 1)]
    want = 5 * grav[1] + (0 if MUT.get("deaf") else add[1])

    def mass(b, s):
        p = 128 * b - 64 * b * b + 24
        d = p * p - 64 * (32 * b ** 4 - 192 * b ** 3 + 192 * b * b + 48 * b + 27 + 128 * want)
        return (-p + s * math.sqrt(d)) / 32 if d >= 0 else None

    def left(b, s):
        m2 = mass(b, s)
        if m2 is None or m2 <= -4 or b <= 2 - math.sqrt(4 + m2) + 1e-9:
            return None                                      # not stable
        return 5 * grav[0] + add[0] + part(b, m2)[0]
    found = []
    for s in (-1, 1):
        old = None
        for b in np.linspace(1.5, 4.5, 121):
            v = left(b, s)
            if v is not None and old and old[1] * v < 0:
                r = brentq(lambda x: left(x, s), old[0], b)
                found.append((r, mass(r, s)))
            old = (b, v) if v is not None else None
    r = min(found)
    total = 5 * grav[1] + add[1] + et.run(*r)
    return name, add, r, abs(total), abs(left(r[0], -1) if left(r[0], -1) is not None else left(r[0], 1))


def share():
    """U5"""
    v = math.pi * HC / RHO
    side = v ** 0.25
    deep = 162 * eh.ELL
    rho = RHO / 1.602176634e-19 * EV ** 3                    # eV^4
    age = 4 * math.log(HUBBLE / EV * rho ** 0.25)            # the exponent a decay slower than our age needs
    edge = (2 * age * rho ** 3 / (27 * math.pi ** 2)) ** (1 / 12)
    return {"side": side, "wide": [side / x for x in (eh.TOP, eh.BOTTOM)], "narrow": (v / deep) ** (1 / 3), "edge": edge}


def ladder():
    """U6: 642's observers, with offsets n^2 times ours in place of an even spread"""
    ol = 1 - em.OM
    x = ol / em.OM
    grow = 2.5 * em.OM / (em.OM ** (4 / 7) - ol + (1 + em.OM / 2) * (1 + ol / 70))
    norm, dens = em.S8 / em.spread(8, em.ball), 2.775e11 * em.H0 ** 2 * em.OM
    out = {}
    for mass in (1e12, 1e11):
        s3 = (norm * em.spread((3 * mass / (4 * math.pi * dens)) ** (1 / 3) * em.H0, em.ball) / grow) ** 3

        def more(r, s3=s3):
            return em.above(0.5 * (729 / 500 * x * r) ** (2 / 3) / s3 ** (2 / 3))
        seen = [(more(n * n - 1e-3) - more(n * n + 1e-3)) / 2e-3 for n in range(1, 31)]
        zero = (more(1e-6) - more(2e-3)) / 2e-3
        both = sum(seen) + zero
        out[mass] = (seen[0] / sum(seen), 1 - more(1.0), seen[0] / both, zero / both)
    return out


def rolling():
    """U7: Scherrer and Sen's form for a field just starting to roll"""
    ol = 1 - 0.3153
    f = (1 / math.sqrt(ol) - 0.5 * (1 / ol - 1) * math.log((1 + math.sqrt(ol)) / (1 - math.sqrt(ol)))) ** 2
    return EV / HUBBLE, math.sqrt(3 * (1 - 0.838) / f)


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    setup()
    text = el._item(663)
    o = {"words": all(w in text for w in WORDS), "family": family(), "share": share(), "roll": rolling()}
    o["none"] = part(*weight(0))[0]
    o["two"] = part(*weight(2))
    o["law"] = (eh.settle(0.0)[1], eh.settle(0.01)[1])
    names = ["nothing"] + list(ADD)
    if MUT:
        o["add"] = [balance(n) for n in names[:3]]
        o["ladder"] = CACHE["o"]["ladder"] if "o" in CACHE else ladder()
    else:
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            job = pool.map_async(balance, names, chunksize=1)
            o["ladder"] = ladder()
            o["add"] = job.get()
        CACHE["o"] = o
    return o


def checks(o):
    r = [("U0", "read", "M's words 663", o["words"])]
    same, run, grav = o["family"]
    r.append(("U1", "computed", "the weight's equation less 657's: %s; its dependence on the witness less the formula: "
              "%s; gravity's part %s" % (same, run, grav), same == 0 and run == 0 and grav == sp.Rational(27, 128)))
    add = o["add"]
    r.append(("U2", "computed", "; ".join("%s: %.3f, %.3f" % (n, *q) for n, _, q, _, _ in add) + "; left over at most "
              "%.0e. A field that ignores size gives %.0e" % (max(x[4] for x in add), o["none"]),
              all(x[3] < 1e-9 and x[4] < 1e-6 for x in add) and abs(add[0][2][0] - 2.5938) < 1e-3
              and all(2.09 < x[2][0] < 3.48 for x in add) and abs(o["none"]) < 1e-4))
    r.append(("U3", "computed at 659; deduced", "the heavy field settles at pi/2 = %.4f under its own law, and at %.2f "
              "with one constant off by 1 percent" % o["law"],
              abs(o["law"][0] - math.pi / 2) < 1e-2 and abs(o["law"][1] - math.pi / 2) > 0.04))
    s = o["share"]
    r.append(("U5", "computed", "the share is %.1f um each way, %.1f to %.0f l; %.0f um in three directions if it is "
              "162 l deep; an edge above (%.1f meV)^3 outlasts our age" % (
                  s["side"] * 1e6, *s["wide"], s["narrow"] * 1e6, s["edge"] * 1e3),
              abs(s["side"] - 117.28e-6) < 1e-7 and 11 < s["wide"][0] < 11.1 and 51e-6 < s["narrow"] < 53e-6
              and 2.3e-3 < s["edge"] < 2.5e-3))
    q = o["ladder"]
    r.append(("U6", "computed", "observers with one step: %.0f and %.0f percent; with an even spread, as small as ours: "
              "%.1f and %.1f; counting none as well: one %.0f and %.0f, none %.0f and %.0f" % tuple(
                  100 * q[m][i] for i in range(4) for m in (1e12, 1e11)),
              0.34 < q[1e12][0] < 0.37 and 0.24 < q[1e11][0] < 0.27 and 0.07 < q[1e12][1] < 0.08))
    r.append(("U7", "computed", "a rolling field is lighter than %.1e eV; DESI's w0 needs a slope of %.2f" % o["roll"],
              1.3e-33 < o["roll"][0] < 1.6e-33 and 1.0 < o["roll"][1] < 1.1))
    r.append(("U8", "computed", "with the four-index field's waves the balance is at %.3f, %.3f" % add[1][2],
              abs(add[1][2][0] - 2.6685) < 1e-3))
    c, run2 = o["two"]
    r.append(("U9", "computed", "weight 2: dependence %.0e, c4 %.4f, l = %.1f um" % (
        run2, c, eh.ELL * 1e6 * (c / et.DARK) ** 0.25), abs(run2) < 1e-12 and abs(c - 0.0275) < 1e-3))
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
    want, caught = {"deaf": "U2"}, 0
    for m in want:
        MUT.clear()
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        caught += want[m] in bad
        print("  mutant %-8s %s" % (m, "caught by " + ", ".join(bad) if want[m] in bad else "MISSED " + str(bad)))
    MUT.clear()
    global RHO
    keep, RHO = RHO, RHO * 2
    o = {**CACHE["o"], "share": share()}
    RHO = keep
    bad = [x[0] for x in checks(o) if not x[3]]
    caught += bad == ["U5"]
    print("  mutant %-8s %s" % ("doubled", "caught by " + ", ".join(bad) if bad == ["U5"] else "MISSED " + str(bad)))
    print("%d/%d caught" % (caught, len(want) + 1))
    return caught == len(want) + 1


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
