#!/usr/bin/env python3
"""charges_in.py -- item 697: how the magnetic charges get into the hole, and what has to squeeze the lines for it.

At 679 a body's hole needed 1.5e8 steps of magnetic charge within a clock or two, so one squeezed bundle of lines had to
make the charges, part them and press them in, all at the hole.  At 684 the need fell to some 25,000 (17,000 to 93,000
by our plane's own part of gravity), with 1e11 of the hole's clocks to do it in.  So the three jobs come apart, and what
goes into the hole is charges.  They bring their lines with them: the hole's gravity and the charges' own speed do the
squeezing, and nothing else has to.

  I1 (computed, exact) What it takes to bring in the next one.  Outside a five-dimensional hole on our plane a charge at
     rest at x = r/r_h has the energy sqrt(1 - 1/x^2) + q/x, over its rest energy, where q = P/(4 alpha M r_h/hbar c) is
     how hard the P charges inside push it back, over how hard the hole's gravity pulls at its edge.  The top of that
     hill is sqrt(1 + q^2), at x^2 = 1 + 1/q^2.  A charge sent in with more than that goes in.  I1a finds the hill
     in print for an ordinary hole by the same search, and I1b finds ours by orbits.
  I2 (computed) The bill for a body: one after the other, and all together as one shell, where each feels half the push
     and needs sqrt(1 + q^2/4).
  I3 (computed) How wide the target is: r_h/(2q) for the first ones, sent slowly; 2 r_h for all, sent fast.
  I4 (estimate) From how far the hole's own gravity can fetch the first charge, at rest, before the hole slips off our
     plane.  A fall from r takes r^2/(c r_h) (computed, exact far out).
  I7 (estimate) A large README's hole holds itself, so its charges can go in at leisure: it needs them as it shrinks.
     With all of them in, its heat runs out along their lines and it lasts about a day.
  I8 (estimate) The example's one charge: what stands in the way of the hole's own heat throwing it out again.
  I5 (computed) Ordinary magnets give these energies: 20.5 GeV for each tesla and metre.
  I6 (computed, exact; and one worked pulse) Light can't do the squeezing.  Over all of space and time a free pulse of
     light is as much electric as magnetic: the integral of E^2 - c^2 B^2 is nothing.  So a pulse that somewhere is
     magnetic enough to tear out magnetic charges is somewhere electric, and that part breaks into electrons first.

AGENT: a check in this session that had not seen these results found the same hill, bill and targets, the shell of I2 and
the r^2 of I4, where the board had half of it.  It also found that a charge's pull on itself comes to nothing here.

WHAT THIS IS NOT.  The charges in the hole are too few to change its shape.  The example README's one charge is as wide
as its hole, so I4 and I8 are a guide there and no more.  I4 stands on 684's A4 and A5, which take our plane as thin.
How the pairs are made, and how the aim is taken, are not worked here.

[Item 823: at an ell below the largest, the part of our plane taken here as ell^(1/3) is the same at every ell, by
659's law: own_part_823.py has the figures.  At the largest ell nothing changes.]

python3 charges_in.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import alike_sides as al  # noqa: E402
import ell_leak as el  # noqa: E402

MUT = {}
ALPHA, HB, C, EV, BODY = al.ALPHA, al.HB, al.C, al.EV, al.hc.BODY
M = al.WEIGH * EV                                                 # J, one charge (677)
STEP = 2 * math.pi * HB / EV                                      # Wb, one step
MU0 = 4e-7 * math.pi
EXAMPLE = 2.74e15
NEEDS = (17000, 25000, 93000)                                     # 684 A5
BEST_SPOT = 4e-8                                                  # m, the narrowest beam of particles so far
BREAKS = 4.41e9                                                   # T, light this strong tears out electrons


def push(p, rh):
    """q: the push of p charges on the next one at the hole's edge, over the pull of the hole's gravity there"""
    return p * HB * C / (4 * ALPHA * M * rh)


def hill(q, n=400001, power=2):
    """I1: the top of the hill, by search and by the closed form, and where it is.  power 1 is an ordinary hole, whose
    hill is in print: q + 1/(4q) from q = 1/2 up (Al Zahrani and Al-Jama 2024, READ, 2407.12314, their eq. 35)"""
    x = 1 + np.geomspace(1e-9, 1e7, n)
    red = 1.0 if MUT.get("no_gravity") else np.sqrt(1 - 1 / x ** power)
    e = red + q / x
    i = int(np.argmax(e))
    if power == 1:
        return float(e[i]), q + 1 / (4 * q)
    return float(e[i]), math.sqrt(1 + q * q), float(x[i]), math.sqrt(1 + 1 / q ** 2)


def goes_in(q, energy, b=0.0, x=200.0):
    """I1b: a charge sent in from x at this energy, over its rest energy, and aimed b beside the middle: is it in?"""
    ang2 = b * b * (energy ** 2 - 1)
    p = -math.sqrt(((energy - q / x) ** 2 / (1 - 1 / x ** 2) - 1 - ang2 / x ** 2) / (1 - 1 / x ** 2))

    def turn(x, p):
        f, df, e = 1 - 1 / x ** 2, 2 / x ** 3, energy - q / x
        return f * p, ((2 * e * q / x ** 2 * f - e * e * df) / f ** 2 - df * p * p + 2 * ang2 / x ** 3) / 2
    while True:
        h = 0.004 * x / max(abs(turn(x, p)[0]), 0.05) * (1 if x > 1.02 else (x - 1) + 1e-4)
        a = turn(x, p)
        k = turn(x + h / 2 * a[0], p + h / 2 * a[1])
        c = turn(x + h / 2 * k[0], p + h / 2 * k[1])
        d = turn(x + h * c[0], p + h * c[1])
        x += h / 6 * (a[0] + 2 * k[0] + 2 * c[0] + d[0])
        p += h / 6 * (a[1] + 2 * k[1] + 2 * c[1] + d[1])
        if x < 1.003 or p > 0:
            return x < 1.003


def target(q, energy):
    """I3: how far beside the middle a charge may be aimed and still go in, in r_h"""
    x = 1 + np.geomspace(1e-7, 1e7, 200001)
    e = energy - q / x
    room = np.where(e > 0, (e * e / (1 - 1 / x ** 2) - 1) * x * x, -1).min()
    return math.sqrt(room / (energy ** 2 - 1)) if room > 0 else 0.0


def widest(q):
    """I3: the widest target over the speed, slow charges only (up to four times the least energy)"""
    top = math.sqrt(1 + q * q) - 1
    return max(target(q, 1 + top * k) for k in np.linspace(1.01, 4, 120))


def bill(p, rh):
    """I2: the last one's energy above rest (J), the energy above rest of all (J), the rest energy of all (J), the energy
    of the lines they bring, as they stand outside the hole (J), and each one's above rest if all go as one shell (J)"""
    q = push(p, rh)
    held = p * p * HB * C / (8 * ALPHA * rh)                       # the squeezed lines outside the hole
    whole = (q * math.sqrt(1 + q * q) + math.asinh(q)) / 2 / q * p * M       # the integral of sqrt(1 + q^2)
    return (math.sqrt(1 + q * q) - 1) * M, whole - p * M, p * M, held, (math.sqrt(1 + q * q / 4) - 1) * M


def reach(bits):
    """I4: the time an unheld hole stays (s, 684 A4) and how far off a charge at rest still falls in: r^2 = r_h c t"""
    rh = al.hole(bits)["rh"]
    t = al.drift(bits, al.OWN["strength one"]) * rh / C
    return rh, t, math.sqrt(rh * C * t)


def drop(x0, n=200001):
    """I4: the time a charge takes from rest at x0 to 1.01, with nothing in the hole, over x0^2 (in r_h/c)"""
    a = np.linspace(math.pi / 2, math.asin(1.01 / x0), n)         # x = x0 sin a takes the slow start away
    x = x0 * np.sin(a[1:-1])
    f, e2 = 1 - 1 / x ** 2, 1 - 1 / x0 ** 2
    step = math.sqrt(e2) / (f * np.sqrt(e2 - f)) * x0 * np.cos(a[1:-1])
    return float(np.trapezoid(step, -a[1:-1])) / x0 ** 2


def kept(ell, bits=EXAMPLE):
    """I8: what one charge has to climb to leave the hole again, over the hole's heat, and what the write asks for.  Its
    weight goes as 1/sqrt(l) (677).  Taken as a point"""
    h = al.hole(bits, ell)
    m = M * math.sqrt(al.ELL / ell)
    return (1 - HB * C / (8 * ALPHA * m * h["rh"])) * m / h["heat"], math.log(0.15 * h["write"])


def lasts(bits, p):
    """I7: how long (s) a hole with p charges lasts if its heat runs out along their lines, one kind of light particle on
    each step: pi T^2/(12 hbar) apiece"""
    h = al.hole(bits)
    return 1.5 * math.log(2) * bits * h["heat"] / (p * math.pi * h["heat"] ** 2 / (12 * HB))


def asks(bits, ell=al.ELL, back=0.42):
    """I7: how many charges a README's hole needs, with the bulk's own bend counted (684's A5 and A10 put together): the
    bend holds by back r_h/l a radian, our plane's thickness pushes off, and the charges have to make up what is left"""
    h, rc = al.hole(bits, ell), al.OWN["strength one"] * (ell / al.ELL) ** (1 / 3)
    warm = math.sqrt(0.27 / math.pi * math.log(0.15 * h["write"]) * h["heat"] / (h["sigma"] * h["rh"] ** 3))
    e = max(0.0, (warm - back * h["rh"] / ell - 2 / 15 * rc * ell / h["rh"] ** 2) / 0.79)
    return math.sqrt(2 * e * h["sigma"] / (al.hc.EPS * C ** 2)) * 4 * math.pi * h["rh"] ** 2 / STEP


def large(ell=al.ELL):
    """I7: the least README that needs none, and the most that one needs as it shrinks from there, and at what size"""
    bits = 10 ** np.arange(28, 34, 0.01)
    need = np.array([asks(n, ell) for n in bits])
    i = int(np.argmax(need))
    return float(bits[np.nonzero(need)[0][-1] + 1]), float(need[i]), float(bits[i])


def light(size=20.0, n=900):
    """I6: a pulse of light with its magnetism at the middle, A = curl (z (g(t-r) - g(t+r))/r), g a bell curve one wide:
    the electric and the magnetic part over all of space and time, and the highest E^2 - c^2 B^2 over the highest
    c^2 B^2 - E^2, as fields"""
    r, t = (np.arange(n) + 0.5) * size / n, np.linspace(-size, size, 2 * n + 1)
    tt, rr = np.meshgrid(t, r, indexing="ij")
    g = (lambda x: np.exp(-x * x), lambda x: -2 * x * np.exp(-x * x), lambda x: (4 * x * x - 2) * np.exp(-x * x))
    u, v = tt - rr, tt + rr
    d0, s1, d1, s2, d2 = g[0](u) - g[0](v), g[1](u) + g[1](v), g[1](u) - g[1](v), g[2](u) + g[2](v), g[2](u) - g[2](v)
    a = s1 / rr + d0 / rr ** 2                                    # A_phi over sin
    e = -(s2 / rr + d1 / rr ** 2) * (0.0 if MUT.get("still") else 1.0)
    br, bt = 2 * a / rr, -(a / rr - (d2 / rr + 2 * s1 / rr ** 2 + 2 * d0 / rr ** 3))
    w = rr ** 2
    electric, magnetic = float((e ** 2 * 2 / 3 * w).sum()), float(((br ** 2 / 3 + bt ** 2 * 2 / 3) * w).sum())
    return electric / magnetic - 1, math.sqrt(max(float((e ** 2 - bt ** 2).max()), 0) / float((br ** 2).max()))


def compute(live=True):
    text = " ".join(el._item(697).split())
    rh = al.hole(BODY)["rh"]
    q = push(25000, rh)
    o = {"words": '"Yes"' in text, "hill": [hill(k) for k in (0.05, 1.07, 4.0)],
         "print": [hill(k, power=1) for k in (0.6, 1.0, 3.0)], "rh": rh, "q": q, "light": light()}
    if live:
        o["orbits"] = [goes_in(k, 1 + (math.sqrt(1 + k * k) - 1) * s) for k in (0.1, 1.07, 4.0) for s in (0.999, 1.001)]
        o["beside"] = [goes_in(0.1, 1 + 2 * (math.sqrt(1.01) - 1), b) for b in (5.05, 5.15)]
        o["bill"] = {p: bill(p, rh) for p in NEEDS}
        o["target"] = {k: (widest(k), 1 / (2 * k)) for k in (1e-3, 1e-2, 0.05)}
        o["fast"] = [target(k, 1e3) for k in (1e-3, 1.07, 4.0)]
        o["large"] = {ell: large(ell) for ell in (al.ELL, 1e-6, 5e-8)}
        o["late"] = {n: (push(o["large"][al.ELL][1], al.hole(n)["rh"]), al.hole(n)["rh"]) for n in (1e32, 1e33, 1e34)}
        o["kept"] = {ell: kept(ell) for ell in (al.ELL, 8.24e-6, 1e-6)}
        o["lasts"] = lasts(o["large"][al.ELL][0], o["large"][al.ELL][1])
        o["drop"] = drop(300.0)
        o["reach"] = {"body": reach(BODY), "example": reach(EXAMPLE)}
    return o


def checks(o):
    r = [("I0", "read", "M's word 697", o["words"])]
    r.append(("I1", "computed, exact", "the top of the hill, by search and by sqrt(1 + q^2): " + "; ".join(
        "%.6f and %.6f at x %.3f" % h[:3] for h in o["hill"]),
              all(abs(h[0] - h[1]) < 1e-6 and abs(h[2] / h[3] - 1) < 1e-2 for h in o["hill"])))
    r.append(("I1a", "computed; READ", "the same search round an ordinary hole, and the formula in print: " + "; ".join(
        "%.6f and %.6f" % h for h in o["print"]), all(abs(a - b) < 1e-6 for a, b in o["print"])))
    flat, mag = o["light"]
    r.append(("I6", "computed, exact, for one worked pulse", "light over all of space and time: electric "
              "over magnetic is 1 to %.0e; "
              "where it is most electric that part is %.2f of the most magnetic, %.0e times what tears out "
              "electrons when the other is 2.8e24 T" % (abs(flat), mag, mag * 2.8e24 / BREAKS),
              abs(flat) < 1e-4 and mag > 0.3))
    if "bill" not in o:
        return r
    r.append(("I1b", "computed, numerical", "orbits at 0.999 and 1.001 of that height, for q = 0.1, 1.07, 4: %s; aimed "
              "5.05 and 5.15 r_h beside at q = 0.1: %s" % (o["orbits"], o["beside"]),
              o["orbits"] == [False, True] * 3 and o["beside"] == [True, False]))
    b = o["bill"]
    r.append(("I2", "computed", "a body's hole, %.2e m: " % o["rh"] + "; ".join(
        "%d charges, the last at %.0f TeV above rest, all of them %.2f J above rest and %.1f J at rest, their "
        "lines %.1f J; as one shell %.0f TeV each" % (
            p, v[0] / EV / 1e12, v[1], v[2], v[3], v[4] / EV / 1e12) for p, v in b.items()),
              100 < b[17000][0] / EV / 1e12 < 120 and 200 < b[25000][0] / EV / 1e12 < 220 and b[25000][1] < 0.5
              and 60 < b[25000][4] / EV / 1e12 < 61))
    t = o["target"]
    r.append(("I3", "computed", "aimed beside the middle, in r_h: " + "; ".join(
        "%.1f at q %g (1/2q is %.1f)" % (v[0], k, v[1]) for k, v in t.items()) + "; sent fast, " + ", ".join(
            "%.3f" % v for v in o["fast"]), all(abs(v[0] / v[1] - 1) < 0.02 for v in t.values())
              and all(abs(v - 2) < 0.01 for v in o["fast"])))
    f = o["reach"]
    r.append(("I4", "estimate", "; ".join("%s: hole %.1e m, stays %.0e s, fetches from %.1e m, %.0e hole-widths" % (
        k, *v, v[2] / v[0]) for k, v in f.items()) + "; a fall from 300 r_h takes %.3f of r^2/(c r_h)" % o["drop"],
              1e-10 < f["body"][2] < 1.5e-10 and 1e-16 < f["example"][2] < 3e-16 and abs(o["drop"] - 1) < 0.02))
    k = o["kept"]
    r.append(("I8", "estimate", "the example's one charge, what stands against its leaving by heat, over what the write "
              "asks: " + "; ".join("%.0f against %.1f at l %.2e m" % (v[0], v[1], e) for e, v in k.items()),
              all(v[0] > v[1] for v in k.values())))
    big, kg = o["large"], 70 / BODY
    r.append(("I7", "estimate", "held with none from " + "; ".join(
        "%.1e bits (%.2g kg), then %.1e at the most as it shrinks, at l %.2e m" % (v[0], v[0] * kg, v[1], k)
        for k, v in big.items()) + ". Those can go in before, at least energies of " + ", ".join(
            "%.0f TeV at %.0e bits" % ((math.sqrt(1 + v[0] ** 2) - 1) * M / EV / 1e12, k) for k, v in o["late"].items())
              + "; with all of them in it lasts %.0f hours" % (o["lasts"] / 3600),
              4e31 < big[al.ELL][0] < 5e31 and 0.9e5 < big[al.ELL][1] < 1.2e5 and big[5e-8][0] < 1.3 * BODY
              and abs(asks(BODY) / 25000 - 1) < 0.02))
    gain = STEP / MU0 / EV                                        # eV for each tesla and metre
    last = b[25000][0] / EV
    r.append(("I5", "computed", "one tesla over one metre gives a charge %.1f GeV; the last of 25,000 asks for %.0f "
              "tesla-metres; the best beam is %.0e times wider than the target" % (
                  gain / 1e9, last / gain, BEST_SPOT / (4 * o["rh"])),
              20 < gain / 1e9 < 21 and 9e3 < last / gain < 1.1e4))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """no_gravity: the hole's pull left out, so the hill is higher; still: a pulse with its electric part taken away"""
    caught = 0
    for m, tag in (("no_gravity", "I1"), ("still", "I6")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
