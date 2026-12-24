#!/usr/bin/env python3
"""body_now.py -- item 706: every figure of a 70 kg person's trip, at the count that 706 settles, 2.5e28 bits.

M, 706: a liquid's arrangement at one instant is part of the last state "in 4D".  So body_bits.py's second count stands:
structure, and what lies against what.  The pages from 627 to 701 used 1.088e29 (item 108's grid of 0.1 A).  Nothing is
worked out anew here.  Each figure comes from the instrument that gave the old one, called with the new count.

  N0 (imported) At the old count, with the known particles in (702), these give 25,300 charges, 215 TeV, 0.3 J, 18 kg.
     The pages have 24,700, 206 TeV, 0.3 J (684, 697, without the particles) and 19 kg (683).
  N1 (computed) The hole: its size, weight and heat at both ends of the window for l.
  N2 (computed; estimate) The magnetic charges at the largest l, with the known particles in (particle_part), what each
     has to climb, and how long an unheld hole stays.  The range beside it is all our plane's part of gravity could be:
     nothing, up to the heavy field as weak as it can be.
  N3 (computed) How the same hole reads on our plane alone, as exotic_view has it: right again at 4/(3 pi) l, the same
     for any count, and there it is a rough figure.
  N4 (estimate, to a factor of 3) How near is deadly: energy_bill's doses, for all that the write with light sends
     through (trip_702) and the closing after it.  At the smallest l the mean particle has 1.8 GeV and the dose table
     stops at 1 GeV, so those distances are low if anything.
  N5 (computed) What an ordinary-matter force would have to be (force_alike).  "Long reach" is 1e8 m, where the record's
     table of tests ends.

ASSUMED: what those instruments assume.  python3 body_now.py [--selftest | --mutants]
"""
import math
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import charges_in as ci  # noqa: E402
import energy_bill as eb  # noqa: E402
import force_alike as fa  # noqa: E402
import particle_part as pp  # noqa: E402
import trip_702 as tr  # noqa: E402

al, C, G = ci.al, 299792458.0, 6.6743e-11
OLD, NEW = 1.088e29, 2.5e28
EV = 1.602176634e-19
MUT = {}


def hole(bits, ell):
    h = fa.hole(bits, ell)
    kt = 1.054571817e-34 * C / (2 * math.pi * h["rh"])
    return {"rh": h["rh"], "kg": h["m"], "MeV": kt / EV / 1e6, "clock": h["clock"], "near": h["rh"] * C ** 2 / (2 * G),
            "right": h["rh"] ** 2 * C ** 2 / (2 * G * h["m"]) / ell}


def charges(bits):
    thick = al.OWN["strength one"]
    lo, mid, hi = (pp.charges(bits, thick * (1 + d)) for d in (-0.1, 0.103, 0.3))
    h = al.hole(bits)
    last, push, rest, lines, shell = ci.bill(mid, h["rh"])
    rh, stay, far = ci.reach(bits)
    wide = [al.least(bits, al.OWN[k])[0] for k in ("none", "the most of its range")]
    return {"n": (lo, mid, hi), "wide": wide, "last": last / EV / 1e12, "push": push, "rest": rest, "lines": lines,
            "shell": shell / EV / 1e12, "stay": stay, "Wb": mid * 4.135667696e-15, "target": 4 * h["rh"]}


def near(bits):
    """N4: the distances for a person without shielding, by the energy that comes out in all"""
    t = tr.trip(bits)
    rec, b, _ = eb.record()
    out = {}
    for tag, end in (("low", "ell_H"), ("top", "top")):
        w = t[tag]
        r = dict(rec[("body", end)], E=w["E"], rh=w["rh"], kT=1.054571817e-34 * C / (2 * math.pi * w["rh"]))
        k = eb.one(r, b, "parton" if tag == "low" else "hadron")["k"]
        through = [w["through"]] if tag == "low" else [w["through"], t["lines through"][1]]
        total = [w["E"] * (1 + x) for x in through]
        out[tag] = {"E": w["E"], "total": total, "light": w["light"],
                    "dead": [(eb.d_dose(x, k, 5.0) / 1e3, eb.d_dose(x, k, 2.5) / 1e3) for x in total],
                    "sick": [eb.d_dose(x, k, 0.7) / 1e3 for x in total],
                    "moon": [x * k / (4 * math.pi * 3.844e8 ** 2) for x in total]}
    out["lines"] = t["lines"]
    return out


def compute():
    n = OLD if MUT.get("old") else NEW
    return {"new": {e: hole(n, x) for e, x in (("low", tr.LOW), ("top", tr.TOP))}, "old": hole(OLD, tr.TOP),
            "q": charges(n), "q old": charges(OLD), "near": near(n), "near old": near(OLD),
            "force": fa.needs(n, al.ELL)[1], "force old": fa.needs(OLD, al.ELL)[1], "bits": n,
            "reach": fa.window(fa.chart(n, al.ELL)), "far": fa.allowed(1e9)[0]}


def checks(o):
    a, b, q, p, d, w = o["new"]["low"], o["new"]["top"], o["q"], o["q old"], o["near"], o["near old"]
    r = [("N0", "imported", "at the old count: %.0f charges, the last at %.0f TeV, %.2f J for all; %.1f kg; the force "
          "%.1e of gravity" % (p["n"][1], p["last"], p["push"], o["old"]["kg"], o["force old"]),
          2.4e4 < p["n"][0] < p["n"][2] < 2.7e4 and 195 < p["last"] < 220 and 0.25 < p["push"] < 0.35
          and 17 < o["old"]["kg"] < 20 and 2.5e-8 < o["force old"] < 3.5e-8)]
    r.append(("N1", "computed", "r_h %.2e to %.2e m, %.1f to %.0f kg, heat %.0f MeV to %.1f GeV" % (
        a["rh"], b["rh"], b["kg"], a["kg"], b["MeV"], a["MeV"] / 1e3),
        6 < b["kg"] < 8 and 160 < a["kg"] < 185 and 140 < b["MeV"] < 160))
    r.append(("N2", "estimate", "%.0f charges (%.0f to %.0f; %.0f to %.0f at the ends of its range); the last at %.0f "
              "TeV, or %.0f each as one shell; push %.2f J, rest %.1f J, lines %.2f J; %.1e Wb; an unheld hole stays %.1e s; the target %.1e m"
              % (q["n"][1], q["n"][0], q["n"][2], *q["wide"], q["last"], q["shell"], q["push"], q["rest"], q["lines"],
                 q["Wb"], q["stay"], q["target"]), 1.4e4 < q["n"][0] < q["n"][2] < 1.65e4 and 0.15 < q["push"] < 0.22))
    r.append(("N3", "computed", "just outside it our plane reads %.1e kg, right again at %.2f l" % (
        b["near"], b["right"]),
              1.3e11 < b["near"] < 1.6e11))
    show = lambda v: "; ".join("%.2g J out in all, half die within %.0f to %.0f km, sickness from %.0f km, %.1f mSv "
                               "at the Moon" % (v["total"][i], *v["dead"][i], v["sick"][i], 1e3 * v["moon"][i])
                               for i in range(len(v["total"])))
    r.append(("N4", "estimate", "smallest l: " + show(d["low"]), 4e3 < d["low"]["dead"][0][0] < 8e3))
    r.append(("N4", "estimate", "largest l, plain and with its charges: " + show(d["top"]),
              d["top"]["sick"][1] > 1.5 * d["top"]["sick"][0]))
    r.append(("N4", "control", "the old count the same way: smallest l: " + show(w["low"]),
              1.3 < w["low"]["sick"][0] / d["low"]["sick"][0] < 1.9))
    r.append(("N5", "computed", "a new force would have to be %.1e of gravity; the tests allow that for a reach of "
              "%.1e to %.0f m; from 1e8 m on they leave it %.0f times too weak" % (
                  o["force"], *o["reach"], o["force"] / o["far"]), 5e-8 < o["force"] < 1.2e-7 and o["reach"][1] < 2000))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    MUT["old"] = True
    bad = not selftest(True)
    MUT.clear()
    print("mutant old (the older count put back) %s" % ("caught" if bad else "MISSED"))
    print("%d/1 caught" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
