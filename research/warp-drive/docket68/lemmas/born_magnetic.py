#!/usr/bin/env python3
"""born_magnetic.py -- item 675.  M: "Yes, work out whether a mouth could be born with magnetism,  and if it is i would
suggest we look for a primordial magnetic field as well for the bulk".  Whether a corridor's mouth can be born with
magnetic flux through it, and whether the bulk can hold a magnetic field that lets it.
Worked in the conversation (computed, sympy + numpy; READ where marked; deduced where marked); 2026-12-23.  Built on
hold_charge.py (674), magnetic_chain.py (463) and ell_heavy.py (659).  AGENT: worked out again by an agent in this
session that had not seen these results, and that corrected B2 and B6; a second one looked up the sources.  c = 1.

  B0 (read) M's words 675.
  B1 (read) The record had the first half: magnetic_chain K4 (463) and field_open F2 (494).  Flux through a closed
     surface never changes, so no classical process gives a mouth any; a field can make a pair out of nothing, both in
     one universe.  674 left this open and should have cited it.
  B2 (computed; AGENT) Born as a pair.  The charges on our plane must still add to nothing, so the partner is in our
     universe too, though each may lead elsewhere.  Pulled apart from touching, two of a body's mouths take Mc^2/8,
     2e17 J: at that size gravity is the bulk's.  (A first figure, 1e8 J, took our own G and was wrong.)  Their birth
     in a field as strong as the hole's own goes as e^-(3e38).
  B3 (computed, exact; AGENT) Light kept to our plane by its strength.  Take light as a field of the bulk whose
     strength D falls away from our plane (READ, Ohta and Sakai, 1004.4078).  A field that is alike at every depth
     solves it for any bend of the bulk, with two unlike sides, and in the 8D bulk of 638 too.  So light on our plane
     is ordinary light, with one speed and one unit of charge.  A magnetic charge is a line that runs through our
     plane, from our bulk into position 2's.
  B4 (computed, exact) All of its energy sits where light does.  And D can follow cos^2 of the heavy field's angle,
     the one wave that field's own energy has (659): it is sech^2(y/t), gone where the heavy field has settled.  No
     new number.
  B5 (computed; READ; AGENT) Light then has heavy waves of its own, from hbar/(c t) up, and charges on our plane feel
     k t^2 beside 1/q^2, k = 1/2.  The colliders' limit on that asks for a heavy field above about 3 TeV; at strength
     one it is 9.8.  (k moves with where in our plane the charges sit.)
  B6 (estimate; AGENT) A magnetic charge weighs hbar c/(8 alpha a), a its core: 168 TeV for a = t.  Below about 350 to
     530 TeV a body's hole would tear pairs out and lose its charge, so a must be t/2 to t/3.
  B7 (computed) A body's 1.4 to 3.2e8 of them weigh next to nothing, 1e4 J, and take 3e7 to 2e8 J to press together.
     They must be of one kind: chance leaves about 300.
  B8 (computed; READ) A start hotter than about 10 TeV could have made far too many, by nine powers of ten or more
     against IceCube's limit; one to a horizon, the least there can be, leaves 4e-31.
  What keeps light in is read as magnetic charge that has condensed in the bulk: Dvali, Nielsen and Tetradis,
  0710.5051, "the bulk condensate that repels the flux lines must be of the magnetic type".  It is alike everywhere,
  so 328 stands.  Magnetic lines running through the bulk would pick out a direction, and 328 would not stand.

What this does not show: that magnetic charge condenses in five dimensions or eight (argued, not proved, in the
sources); the core's size; how such charges are made, sorted or pressed together; the magnetism at position 2's end.
python3 born_magnetic.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import hold_charge as hc  # noqa: E402
import magnetic_chain as mc  # noqa: E402

MUT = {}
HB, C, G, EV, TOP = hc.HB, hc.C, hc.G, hc.EV, hc.TOP
HC = HB * C / EV                                               # eV m
ALPHA = hc.ALPHA
STRENGTH = 9.8e12                                              # eV, the heavy field at strength one (659, 671)
THICK = HC / STRENGTH                                          # m, our plane's thickness then
M_W, Y_MAX = 80.4e9, 3.5e-4                                    # eV; READ: CMS-PAS-EXO-25-001, |Y| at 95 %
WORDS = ("work out whether a mouth could be born with magnetism",
         "i would suggest we look for a primordial magnetic field as well for the bulk")
T, R, TH, PH, Y = sp.symbols("t r theta phi y", positive=True)


def solves(outside=1):
    """B3, B4: a field that is the same all through the outside directions solves -(1/4) Int sqrt(g) D F^2 for any bend
    of the bulk (two unlike sides included) and any strength D; and where its energy sits.  outside = 1: the depth
    alone; 4: the depth and one direction across each wall, the 8D bulk of 638"""
    z = sp.symbols("y z1 z2 z3", positive=True)[:outside]
    x = (T, R, TH, PH) + tuple(z)
    a, d = sp.Function("A")(*z), sp.Function("D")(*z)
    side = [sp.exp(2 * sp.Function("H%d" % i)(*z)) for i in range(outside)] if outside > 1 else [sp.Integer(1)]
    n, q = sp.Symbol("n"), sp.Symbol("q")
    if MUT.get("tilt"):
        n = n * sp.Function("w")(z[0])
    b, size = sp.exp(2 * a), 4 + outside
    g = [-b, b, b * R ** 2, b * R ** 2 * sp.sin(TH) ** 2] + side
    root = sp.sqrt(sp.prod(side)) * sp.exp(4 * a) * R ** 2 * sp.sin(TH)
    out = []
    for i, j, v in ((2, 3, n * sp.sin(TH) / 2), (1, 0, q / R ** 2)):       # a magnetic charge, an electric charge
        f = sp.zeros(size)
        f[i, j], f[j, i] = v, -v
        eqs = [sp.simplify(sum(sp.diff(root * d * f[k, m] / g[k] / g[m], x[k]) for k in range(size)))
               for m in range(size)]
        closed = [sp.simplify(sp.diff(f[k, m], x[w]) + sp.diff(f[m, w], x[k]) + sp.diff(f[w, k], x[m]))
                  for k in range(size) for m in range(k) for w in range(m)]
        energy = sp.simplify(root * d * f[i, j] ** 2 / g[i] / g[j] / 2 / sp.sin(TH) / sp.sqrt(sp.prod(side)))
        out.append((all(e == 0 for e in eqs), all(e == 0 for e in closed), energy))
    return out


def profile():
    """B4: the heavy field turns as sin u = tanh(y/t) (659), and its own energy has one wave, cos^2 u: that is sech^2"""
    s = sp.Symbol("s", positive=True)
    wave = sp.simplify((1 - sp.tanh(s) ** 2 - sp.sech(s) ** 2).rewrite(sp.exp))
    whole = sp.integrate(sp.diff(sp.tanh(s), s), (s, 0, sp.oo))            # half of Int sech^2
    return wave, 2 * whole


def heavy_light():
    """B5: light's own heavy waves on that profile start at hbar/(c t); two charges on our plane feel them as k t^2
    beside 1/q^2.  k from the exact f' = -(1 - tanh)/(2 sech^2) of one charge's field, the massless part taken out.  The
    colliders' number for that is Y = k (m_W t)^2"""
    s = np.linspace(0, 30, 300001)
    h = s / 2 + (1 - np.exp(-2 * s)) / 4                      # Int ds/(1 + tanh s)
    k = np.trapezoid(h / np.cosh(s) ** 2, s)
    return k, k * (M_W / STRENGTH) ** 2, M_W * math.sqrt(k / Y_MAX)


def costs():
    lo, hi = hc.width()
    b, m = hc.hole(hc.BODY), hc.magnetic()
    mc2 = b["m"] * C ** 2
    # from touching, 2 r_h apart: at this size gravity is the bulk's, M c^2 r_h^2/(2 (2 r_h)^2); then the flux's pull
    apart = [mc2 / 8 + x * x * G * b["m"] ** 2 / (2 * b["rh"]) for x in (lo, hi)]
    rate = []
    for flux, field in zip(m["flux"], hc.electric()["tesla"]):
        push = flux / (4e-7 * math.pi) * field                 # N, on a mouth in a field as strong as its own
        rate.append(math.pi * b["m"] ** 2 * C ** 3 / (HB * push))
    step = HC / (8 * ALPHA)                                    # eV m: a monopole's field outside a core a holds step/a
    return {"apart": apart, "share": [x / mc2 for x in apart], "rate": rate, "bits": 2 * hc.BODY * math.log(2),
            "light": step / THICK, "need": m["heavy"], "core": [step / x / THICK for x in m["heavy"]],
            "n": m["n"], "all": [x * y * EV for x, y in zip(m["n"], m["heavy"])], "squeeze": m["energy"], "mc2": mc2,
            "chance": math.sqrt(2e15 * b["rh"] / (HC / (4 * ALPHA)))}


def relic(hot=1e13):
    """B8: monopoles left by a start as hot as our plane can bear (eV), one to a horizon, the least there can be; per
    cm^2, second and steradian, at light's speed"""
    planck, kinds, today = 1.22089e28, 106.75, 2891.0          # eV; the known kinds; entropy per cm^3 now
    rate = 1.66 * math.sqrt(kinds) * hot ** 2 / planck
    entropy = 2 * math.pi ** 2 / 45 * kinds * hot ** 3
    return rate ** 3 / entropy * today * C * 100 / (4 * math.pi)


def compute():
    text = " ".join(el._item(675).split())
    return {"words": all(w in text for w in WORDS), "record": mc.ROWS["B7"][1], "solves": solves(), "eight": solves(4),
            "wave": profile(),
            "heavy": heavy_light(), "costs": costs(), "relic": relic()}


def checks(o):
    c = o["costs"]
    r = [("B0", "read", "M's words 675", o["words"]),
         ("B1", "read", "the record at 463: %s" % o["record"],
          "no classical process can give it" in o["record"] and "both mouths in one universe" in o["record"])]
    r.append(("B2", "computed", "pulling a born pair apart takes %.1e J, %.3f of one mouth's energy; its birth in a "
              "field as strong as its own goes as e^-%.0e at best, and the pair's bits give back e^%.1e" % (
                  c["apart"][1], c["share"][1], min(c["rate"]), c["bits"]),
              all(abs(x - 0.125) < 1e-6 for x in c["share"]) and min(c["rate"]) > 1e6 * c["bits"]))
    (m1, m2, me), (e1, e2, _) = o["solves"]
    n, d = sp.Symbol("n"), sp.Function("D")(Y)
    r.append(("B3", "computed, exact", "a magnetic charge's field, alike through the depth, solves the law for any bend "
              "and any strength D; so does an electric one; and in the 8D bulk", all(
                  x[0] and x[1] for x in o["solves"] + o["eight"])))
    r.append(("B4", "computed, exact", "its energy at each depth is %s: it sits where light does; the heavy field's "
              "wave less sech^2: %s, Int = %s t" % (me, *o["wave"]),
              sp.simplify(me - n ** 2 * d / (8 * R ** 2)) == 0 and o["wave"] == (0, 2)))
    k, y, least = o["heavy"]
    r.append(("B5", "computed; READ", "light's own heavy waves start at %.1f TeV at strength one; they add t^2 x %.4f, "
              "so Y = %.1e against %.1e measured; the heavy field must weigh over %.1f TeV" % (
                  STRENGTH / 1e12, k, y, Y_MAX, least / 1e12),
              abs(k - 0.5) < 1e-6 and y < Y_MAX / 5 and 2.9 < least / 1e12 < 3.2))
    r.append(("B6", "estimate", "a monopole weighs %.0f TeV or more; 674 needs %.0f to %.0f, a core %.2f to %.2f of our "
              "plane's thickness" % (c["light"] / 1e12, *(x / 1e12 for x in c["need"]), *c["core"]),
              160 < c["light"] / 1e12 < 175 and all(0.3 < x < 0.6 for x in c["core"])))
    r.append(("B7", "computed", "a body's %.1e to %.1e of them hold %.1e to %.1e J, %.0e of its energy at most, and "
              "%.0e to %.0e J to press together; by chance a hot hole would have about %.0f" % (
                  *c["n"], *c["all"], c["all"][1] / c["mc2"], *c["squeeze"], c["chance"]),
              c["all"][1] < 1e-12 * c["mc2"] and 100 < c["chance"] < 1000))
    r.append(("B8", "computed", "left from a start at 10 TeV, one to a horizon: %.0e a cm^2, second and steradian" % (
        o["relic"]), 1e-32 < o["relic"] < 1e-29))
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
    for name, tag in (("tilt", "B3"),):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-8s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/1 caught" % caught)
    return caught == 1


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
