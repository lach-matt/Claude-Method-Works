#!/usr/bin/env python3
"""matter_in.py -- items 680, 681 and 682: what matter is here, whether it can cross, and what magnetism replaces.

Matter is anything with rest mass: anything that can stand still.  The README has none.  It is information carried as
energy (386), and the register's SOURCEs asks for E(N) with "no rest mass" (D1).  At 679 the board had a billionth of the
README fall in as matter that conducts.  That goes against SOURCEs and against M's 386 and 491, and by M's 418 it would
have become README, which crosses.  The corridor's own rows hold for every causal path, matter's as well as light's (D1,
D2), so they would not have stopped a loose particle.

M's rule rests on the earlier work, relativity against wormholes (681).  For an object to go through as matter the
passage has to be as wide as the object and be held open, and relativity asks exotic matter for that: nine Earth masses
for one metre (wormhole.py; aperture.py; D7).  Information needs none of it, so what crosses is information (30, 35, 87).
That stands for any traveller.  No hole the record allows is wide enough to take a person as matter (D8).

Does magnetism now stand where exotic matter stood (682)?  In part.  A magnetic field comes exactly to the line that only
exotic matter crosses, and never over it (D9).  In the corridor Maldacena and Milekhin found, which the record worked at
445, magnetism carries all but a few ten-millionths of the load, and the quantum energy of ordinary fields the rest
(D10).  Our own passage needs neither: it crosses on the quantum bounce, and magnetism only keeps the hole on our plane
(D11).  The write has the first question over again: most of the glow that carries it has rest mass (D12).

At a body's hole no matter fits whole: a proton is two and a half times as wide (D3).  The magnetic charges of 674-679 do
have rest mass, so by the same test they are matter; together they are 6e-15 of the hole's energy (D4), and M's principle
of 679 keeps them on our side's account (charge_origin C1).  Light alone cannot squeeze the lines: it would turn into
electrons first (D5).  A conductor can, from outside, if it keeps beyond the hole's reach (D6).

WHAT THIS IS NOT.  D2 is the classical interior; the bounce is QB's.  D5 takes the plain formula for pairs in a steady
electric field, as strong as the magnetic one: an estimate of size, not a run.  D6 does not say what the conductor does
once the lines are cut.

python3 matter_in.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import charge_origin as co  # noqa: E402
import ell_leak as el  # noqa: E402
import magnetic_rows as mr  # noqa: E402
import mmp_corridor as mm  # noqa: E402
import warptheorem as wt  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import wormhole as wh  # noqa: E402

MUT = {}
hc = mr.hc
HB, C, EV = hc.HB, hc.C, hc.EV
WORDS = ("Define what is matter here",
         "The README is currently massless/matterless, only information about the matter/mass",
         "is there now an implication that mass/matter can traverse in the same manner as the current README?")
EARLIER = ((30, "Information only"), (35, "We assumed 1 meter, but that was for moving matter instead of information"),
           (87, "no mass traverses"), (681, "my rule was based on our earlier works in relativity vs wormholes"))
EARTH, G = 5.9722e24, 6.6743e-11                                  # kg; SI
PROTON, ATOM = 0.8409e-15, 5.29e-11                               # m: the proton's charge radius, hydrogen's Bohr radius
SCHWINGER = 4.414e9                                               # T: 1.32e16 V/cm over c (READ, arXiv:1004.5398)


def row(name):
    """D1: a register row's own words"""
    return next(str(r) for r in wt.LEMMAS_NOW if r[1].split()[0] == name)


def across(e, mass=1.0):
    """D2: what a clock on the path (mass 1) or its light parameter (mass 0) adds up to from our face to the bounce and
    on to position 2's, in r_h, for a radial fall with energy e: dr/dtau = -sqrt(e^2 + mass (1/r^2 - 1))"""
    m = mass if not MUT.get("light only") else 0.0
    if e == 0 and m == 0:
        return math.inf
    return 2 * quad(lambda r: 1 / math.sqrt(e * e + m * (1 / r ** 2 - 1)), 0, 1)[0]


def fits(width):
    """D3: the README (bits) whose hole is this wide, and what that hole weighs (kg)"""
    lo, hi = 10.0, 1e90
    for _ in range(400):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if hc.hole(mid)["rh"] < width else (lo, mid)
    return lo, hc.hole(lo)["m"]


def share(n_bits=hc.BODY):
    """D4: the charges a hole needs at the least: their rest energy (J), over the hole's own, over what each is given,
    and in bits of the README"""
    h, n = hc.hole(n_bits), mr.charge(0.2, n_bits)
    rest, whole = n * co.WEIGH * EV, h["m"] * C ** 2
    return rest, rest / whole, co.WEIGH * EV / co.bill(n_bits)["push"], rest / whole * n_bits


def light(part=1.0):
    """D5: a field of light this part as strong as the lines need, over a hole's width and clock: how far it is above the
    strength at which light breaks into electrons and positrons, and the energy those pairs would take, over the
    light's"""
    b = part * co.bill()["tesla"]
    rh, pull = hc.hole(hc.BODY)["rh"], b * C * EV / (HB * C)       # e E in 1/m^2 with E = c B
    pairs = pull ** 2 / (4 * math.pi ** 3) * rh ** 4
    return b / SCHWINGER, pairs * 2 * b * C * rh * EV / (b * b / (2 * co.MU0) * rh ** 3)


def outside(width):
    """D6: a bundle this many r_h across its half, still at b = 4: its flux (Wb), the squeeze (J), and that over the
    README's energy"""
    b = co.bill()
    return b["flux"] * width ** 2, b["squeeze"] * width ** 3, b["squeeze"] * width ** 3 / b["readme"]


def throat(width=1.0):
    """D7: the earlier work's price of a throat this wide, held open for an object: exotic matter (kg), in Earth masses,
    and over what a body's README weighs as a hole"""
    m = wh.throat_mass(width)
    return m, m / EARTH, m / hc.hole(hc.BODY)["m"]


def person(length=2.0, pull=98.0):
    """D8: the four-dimensional hole at whose face a body this long is pulled apart by ten times our own gravity, c^2
    L/r^2 (m, and in suns); and the widest hole the record allows, an Earth mass's (370)"""
    r = C * math.sqrt(length / pull)
    return r, r * C ** 2 / (2 * G * 1.98841e30), 2 * G * EARTH / C ** 2


def line(b):
    """D9: a magnetic field of this strength on our plane by its own law (676), L = -sqrt(1 + b^2) sigma: what it weighs,
    plus its push along the lines and across them, in sigma.  Below zero is exotic"""
    lag = lambda x: -math.sqrt(1 + x * x)                          # noqa: E731
    h = 1e-5
    rho, along = -lag(b), lag(b)
    across_ = lag(b) - b * (lag(b + h) - lag(b - h)) / (2 * h)
    return rho + along, rho + across_


def load():
    """D10: Maldacena and Milekhin's corridor (445): the negative energy it needs over what its mouths weigh, at the
    widest hole the record allows and at their own case for a person; and a plain wormhole's exotic matter over a hole
    as wide"""
    out = []
    for q in (mm.point(mm.R_EARTH_CAP, mm.ell()), mm.mm_case()):
        out.append(2 * q["Eb_kg"] / q["Me"])                      # at the balance the negative part is twice the binding
    return out[0], out[1], wh.throat_mass(1.0) / (C ** 2 / (2 * G)), mm.mm_case()["Me"] / 1.98841e30


def glow(n_bits=hc.BODY):
    """D12: the heat of a hole this size (MeV) and the share of our plane's glow at that heat, by energy, that is
    carried by light alone; the rest is electrons, muons, pions and neutrinos"""
    t = hc.hole(n_bits)["heat"] / EV / 1e6

    def part(m, dof, sign):
        return dof * quad(lambda x: x * x * math.hypot(x, m / t) / (math.exp(min(math.hypot(x, m / t), 700)) + sign),
                          0, 60)[0]
    lit = part(0, 2, -1)
    rest = part(0.511, 4, 1) + part(105.66, 4, 1) + part(139.57, 2, -1) + part(134.98, 1, -1) + part(0, 6, 1)
    return t, lit / (lit + rest)


def compute():
    text = " ".join(el._item(680).split())
    s, o = row("SOURCEs"), row("O1cs")
    door = "no rest mass" in s and "our plane\\'s matter does not travel" in s
    return {"words": all(w in text for w in WORDS), "door": door,
            "path": "every causal geodesic" in o and "timelike geodesics" in open(
                os.path.join(HERE, "o1c_oneway.py"), encoding="utf-8").read(),
            "rest": across(0), "slow": across(1), "fast": across(1e4), "light": across(1.0, 0.0),
            "wide": PROTON / hc.hole(hc.BODY)["rh"], "proton": fits(PROTON), "atom": fits(ATOM), "share": share(),
            "beam": light(), "weak": light(1e-6), "out": outside(3.0), "throat": throat(), "person": person(),
            "line": {b: line(b) for b in (0.1, 1.0, 4.0, 10.0)}, "load": load(), "glow": glow(),
            "grip": co.bill()["held"] / co.bill()["readme"],
            "rule": all(w in " ".join(el._item(n).split()) for n, w in EARLIER)}


def checks(o):
    r = [("D0", "read", "M's words 680", o["words"])]
    r.append(("D1", "read in the register", "SOURCEs lets in energy with no rest mass and says our plane's matter does "
              "not travel; O1cs holds for every causal path, matter's too", o["door"] and o["path"]))
    r.append(("D2", "computed, exact at rest", "from our face to position 2's a clock that falls from rest at our "
              "face reads %.3f r_h/c, one that fell from far off %.3f, one at 10^4 its rest energy %.1e; light's own "
              "measure is %.3f r_h: all of them get across" % (o["rest"], o["slow"], o["fast"], o["light"]),
              abs(o["rest"] - 2) < 1e-6 and abs(o["slow"] - 1) < 1e-6 and o["fast"] < 1e-3
              and abs(o["light"] - 2) < 1e-9))
    r.append(("D3", "computed", "a proton is %.1f times as wide as a body's hole; a hole as wide as a proton needs %.1e "
              "bits, and one as wide as an atom %.1e" % (o["wide"], o["proton"][0], o["atom"][0]),
              o["wide"] > 2 and o["proton"][0] > 10 * hc.BODY and o["atom"][0] > 1e40))
    s = o["share"]
    r.append(("D4", "computed", "the magnetic charges a body's hole needs have a rest energy of %.1e J, %.0e of the "
              "hole's, %.0e of what each is given, and %.0e bits' worth" % s, s[1] < 1e-14 and s[2] < 1e-3))
    b, w = o["beam"], o["weak"]
    r.append(("D5", "estimate; READ 1004.5398", "light as strong as the lines need is %.0e times what breaks it into "
              "electrons and positrons, which would take %.0e times its energy; a millionth as strong, still %.0e and "
              "%.1f"
              % (*b, *w), b[0] > 1e14 and b[1] > 1e5 and w[1] > 1))
    r.append(("D6", "computed", "kept beyond the 2 r_h from which light is caught, at 3 r_h, a conductor has to hold "
              "%.1e Wb and spend %.0e J, %.0e of the README's energy" % o["out"], 1e-9 < o["out"][2] < 1e-8))
    t = o["throat"]
    r.append(("D7", "read; computed", "the rule's ground: for an object, a throat one metre wide takes %.2e kg of "
              "exotic matter, %.1f Earths and %.0e times what a body's README weighs; for information, none" % t,
              o["rule"] and 8 < t[1] < 10))
    p = o["person"]
    r.append(("D8", "estimate", "to go through as matter without being pulled apart a person needs a hole %.1e m in "
              "radius, %.0f suns; the widest the record allows is %.1e m" % p, p[0] > 1e6 * p[2]))
    r.append(("D9", "computed, exact", "a magnetic field's weight and push add to %s along its lines and %s across them, "
              "at b = 0.1, 1, 4 and 10: never below zero" % (
                  ", ".join("%.0f" % v[0] for v in o["line"].values()),
                  ", ".join("%.3g" % v[1] for v in o["line"].values())),
              all(v[0] == 0 and v[1] > 0 for v in o["line"].values())))
    a = o["load"]
    r.append(("D10", "computed on READ relations", "in the magnetic corridor the negative energy is %.1e of what a "
              "mouth weighs at the record's widest hole, and %.0e at the size for a person, whose mouths are %.0f suns; "
              "a plain wormhole's exotic matter is %.2f of a hole as wide" % (a[0], a[1], a[3], a[2]),
              a[0] < 1e-6 and a[1] < 1e-20 and a[2] > 0.05))
    r.append(("D11", "computed", "the field that holds a body's hole is %.0e of its energy: a grip, not a prop"
              % o["grip"], o["grip"] < 1e-9))
    r.append(("D12", "computed", "a body's hole is at %.0f MeV, where light is %.2f of our plane's glow; the rest has "
              "rest mass" % o["glow"], 0.05 < o["glow"][1] < 0.3))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """a corridor that only light can cross: the count over matter's paths must then fail"""
    MUT["light only"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] light only: %s" % ("caught" if bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % bool(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
