#!/usr/bin/env python3
"""leads_702.py -- item 702, the work plan: small sums behind the briefs of OPEN-702.md.  Nothing here is a result of
the record; each line is a first look, for a helper to break.

Read from the record (imported by path, never copied): alike_sides.py (684: the charges a small hole needs), and with
it the example, the body's 1.088e29 bits, the window's top 10.607 um and sigma.  Read off its pages and typed here:
the write of a body, 39,786 s, and of the lowest l, 1,582 s (trip_timeline P3); the strength-one mass 9.8 TeV (673);
the particles' part 0.060 n l5^2/t with n = 97 (near_zero Y4, AGENT); the thickness's part, -15 Planck lengths (673).

  E1 (computed) How the trip of a body scales with its count of bits N: the hole as N^(1/3), the energy as N^(2/3),
     the write as N^(4/3).  M's 438 carries geometry as labels, not places, so N is not item 108's 1.088e29.  The
     range tried, 9.5e27 (a bare list of the elements, A3-measure.md, first count) to 3e28, is ASSUMED, not counted.
  E2 (estimate) The known particles' part of our plane's gravity, two ways: as recorded, with everything counted down
     to the bulk's smallest length l5 (a piece that goes as 1/l5 and depends on how it is cut), and with only the
     piece that does not depend on the cut, l5^3/t^2 in place of l5^2/t.  ASSUMED: the same coefficient for both.
  E3 (computed on 684's own function) The charges a body needs for each of these, either sign.
  E4 (estimate) How far a body's hole is knocked along our plane by its own glow and by what is fed in: random kicks of
     about 3.5 kT/c each, half of E out and half in over one write.  ASSUMED: no drag, all kicks independent, no aim
     errors.  Along our plane nothing holds it.
  E5 (computed, exact) A field on a line whose strength goes as tanh^2(y/t), zero in the middle of our plane: at rest
     its only solution of finite energy is a constant, on each side by itself.  So such a field is cut in two at our
     plane, and the cut brings no length of its own.
  E6 (computed) Two-way trips.  If every corridor between two universes joins their clocks by one and the same rising
     rule, a return always comes after the start; with a rule of its own for each corridor it need not.
  E7 (computed) The 8D side of "one G5": G5 = G8/((2/15) a1 a2 a3) (637), so two cells of one 8D bulk have one G5 only
     if their walls reach as far.  They do, if each cell has three like walls: the shared pull fixes 3/a^2 + 1/l^2
     (669, alike_sides A9), so a_n differs from a by some a^2/l^2 only.  With unlike walls G5 could differ.
  E8 (computed) The build's energy at the small end: a body's E against its chemistry and its worst nuclear case.

python3 leads_702.py [--selftest | --mutants]
"""
import math
import os
import random
import sys

sys.dont_write_bytecode = True
LEM = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, LEM)
import alike_sides as al  # noqa: E402
import sympy as sp  # noqa: E402

HB, C, G, KEV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
BODY, TOP = 1.088e29, 1.0607e-5
WRITE_TOP, WRITE_LOW = 39786.0, 1582.0
MUT = {}


def hole(n):
    rh = al.hole(n)["rh"]
    l53 = G * HB / C ** 3 * TOP
    energy = 3 * math.pi * HB * C * rh ** 2 / (8 * l53)
    return rh, energy, HB * C / (2 * math.pi * rh)


def scale(n):
    x = n / BODY
    p = 1.0 if MUT.get("linear") else 4 / 3
    return x ** (1 / 3), x ** (2 / 3), x ** p


def parts():
    l5 = (G * HB / C ** 3 * TOP) ** (1 / 3)
    t = HB * C / (9.8e12 * KEV)
    lp = math.sqrt(HB * G / C ** 3)
    return {"thick": -15 * lp, "cut": 0.060 * 97 * l5 ** 2 / t, "free": 0.060 * 97 * l5 ** 3 / t ** 2, "l5": l5, "t": t}


def wander(n, write):
    rh, energy, heat = hole(n)
    kick = 3.5 * heat / C
    count = energy / (3 * heat)                                      # half out, half in
    speed = math.sqrt(count) * kick / (energy / C ** 2)
    if MUT.get("one_way"):
        speed = count * kick / (energy / C ** 2)
    lost = (math.sqrt(3) * rh * math.sqrt(write) / speed) ** (2 / 3)
    return {"mass": energy / C ** 2, "speed": speed, "far": speed * write / math.sqrt(3), "rh": rh, "lost": lost}


def edge():
    y, t, c1, c2 = sp.symbols("y t c1 c2", positive=True)
    z = sp.tanh(y / t) ** (0 if MUT.get("plain") else 2)
    slope = c2 / z
    flux_ok = sp.simplify(sp.diff(z * slope, y)) == 0
    # the energy of the second solution near the middle: the integral of z*slope^2 = c2^2/z
    near = sp.limit(y ** 2 / z / t ** 2, y, 0) if not MUT.get("plain") else 0
    return flux_ok, near == 1                                        # c2^2/z ~ c2^2 t^2/y^2: not integrable at 0


def reach():
    """E7: how far G5 of a cell with l_n = 2 l is from ours, with one shared 8D pull; the first step and, for a wide
    wall, exactly; and G5 with one wall reaching twice as far, the pull kept"""
    first = lambda a, l, ln: a * a / 2 * (1 / l ** 2 - 1 / ln ** 2)      # noqa: E731
    exact = (1 + 0.01 / 3 * (1 - 0.25)) ** 1.5 - 1
    second = math.sqrt(2 / (3 - 0.25))
    near = first(6 * parts()["l5"], TOP, 2 * TOP)
    if MUT.get("free_walls"):
        near = 1.0
    return near, (exact, first(0.1, 1.0, 2.0)), 1 / (2 * second * second)


def loops(tries=4000):
    rng, same, own = random.Random(702), 0, 0
    for _ in range(tries):
        rate, shift = rng.uniform(0.2, 5), rng.uniform(-10, 10)
        start, wait = rng.uniform(0, 10), rng.uniform(0, 3)
        there = rate * start + shift
        back = (there + rate * wait - shift) / rate
        same += back < start
        shift2 = rng.uniform(-10, 10)
        own += (there + rate * wait - shift2) / rate < start
    if MUT.get("own_rule"):
        same = own
    return same, own


def report():
    r = []
    rows = {n: scale(n) for n in (9.5e27, 2e28, 3e28)}
    r.append(("E1", rows[2e28][2] < 0.12 and abs(rows[2e28][1] - 0.323) < 0.01,
              "against 1.088e29 bits: " + "; ".join("%.1e bits: hole x %.2f, energy x %.2f, write x %.3f (%.1f h at the "
                                                    "top, %.1f min at the lowest l)" % (
                                                        n, *s, s[2] * WRITE_TOP / 3600, s[2] * WRITE_LOW / 60)
                                                    for n, s in rows.items())))
    p = parts()
    r.append(("E2", p["free"] < abs(p["thick"]) / 3 and p["cut"] > 1e4 * abs(p["thick"]),
              "thickness's part %.1e m; particles' part as recorded %.1e m; without the piece that depends on the cut "
              "%.1e m, %.2f of the thickness's; l5/t = %.0e" % (p["thick"], p["cut"], p["free"],
                                                               p["free"] / abs(p["thick"]), p["l5"] / p["t"])))
    need = {k: al.least(BODY, v)[0] for k, v in (("thickness alone", p["thick"]), ("and particles against", p["thick"] -
            p["free"]), ("and particles for", p["thick"] + p["free"]), ("as recorded, against", p["thick"] - p["cut"]))}
    small = {n: al.least(n, p["thick"])[0] for n in (9.5e27, 2e28, 3e28)}
    r.append(("E3", abs(need["thickness alone"] / 25000 - 1) < 0.1 and need["and particles against"] < 30000,
              "charges a body needs: " + "; ".join("%s %.2g" % x for x in need.items())
              + ".  At fewer bits, thickness alone: " + "; ".join("%.1e: %.2g" % x for x in small.items())))
    w = {s: wander(BODY, s) for s in (WRITE_TOP, 40.0, 4.0)}
    r.append(("E4", 1e-3 < w[WRITE_TOP]["far"] < 1 and w[WRITE_TOP]["far"] > 1e10 * w[WRITE_TOP]["rh"],
              "a hole of %.0f kg and %.1e m gets to %.1e m/s; " % (w[4.0]["mass"], w[4.0]["rh"], w[4.0]["speed"])
              + "; ".join("in %.0f s it is %.0e m away, and one radius off after %.0e s" % (s, x["far"], x["lost"])
                          for s, x in w.items())))
    flux, cut = edge()
    r.append(("E5", flux and cut, "strength tanh^2(y/t): the second solution's energy blows up as 1/y^2 at the middle, "
              "so only a constant is left on each side"))
    same, own = loops()
    r.append(("E6", same == 0 and own > 0, "one rule for all corridors: %d of 4000 returns come before the start; a "
              "rule for each: %d" % (same, own)))
    near, small, unlike = reach()
    r.append(("E7", near < 1e-30 and abs(small[0] - small[1]) < 1e-4 and abs(unlike - 0.6875) < 1e-3,
              "three like walls: our G5 and that of a cell with twice our l differ by %.0e (a = 6 l5); at a = l/10, "
              "%.5f exactly and %.5f by the first step.  One wall reaching twice as far: G5 x %.3f" % (
                  near, *small, unlike)))
    _, energy, _ = hole(BODY)
    worst = 70 / 1.66053906660e-27 * 8.8e6 * KEV
    text = ("a body's E at the top %.2e J: %.0e times its chemistry's 1.19e10 J, %.0f times its worst nuclear case, "
            "%.1e J.  At 2e28 bits still %.0f times")
    r.append(("E8", energy / worst > 20,
              text % (energy, energy / 1.1947e10, energy / worst, worst, hole(2e28)[1] / worst)))
    return r


def main():
    if "--mutants" in sys.argv:
        caught = 0
        for m, tag in (("linear", "E1"), ("one_way", "E4"), ("plain", "E5"), ("own_rule", "E6"), ("free_walls", "E7")):
            MUT.clear()
            MUT[m] = True
            bad = [x[0] for x in report() if not x[1]]
            print(m, "fails", bad, "CAUGHT" if tag in bad else "MISSED")
            caught += tag in bad
        print("mutants %d/5" % caught)
        return 0 if caught == 5 else 1
    rows = report()
    for tag, ok, text in rows:
        print(tag, "ok " if ok else "BAD", text)
    good = sum(x[1] for x in rows)
    print("selftest %d/%d" % (good, len(rows)))
    return 0 if good == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
