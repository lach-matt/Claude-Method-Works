#!/usr/bin/env python3
"""open_body_784.py -- item 784, the lot "body": what the neck asks of the charges, of the aim and of the light.

Units: r_h = c = hbar = 1 unless said; pairs are the mouths at l = 0.667 nm and 10.607 um ("small", "large").
COMPUTED here:
  P1  (exact) a still field without loose charges sends no net line through a neck and dies on the far side.  The part
      that turns once round (a magnet set beside the mouth) has at the waist at most half its outside strength.  Shape
      r^2 = 1 + x^2, plain law; the count holds for any shape and any law (flux doesn't change along the neck)
  P2  the neck's lines, from its field b and the half push of LACK-769; what pressing the charges into one spot costs
      each, over its own rest energy; how long a way a 10 T magnet would need for that
  P3  the field that tears that many pairs out of nothing in a spot of the mouth's size: for the hole in 3 clocks, for
      the neck, which can wait, in a year; the highest cosmic ray against the 820 TeV of a pair (the rates are
      open_charges_761.py's own, imported and never copied)
  P4  (exact) a charge on a mouth's lines: its lowest waves, one for each line, meet no wall; the next meets one of
      root(n) waves.  A beam that passes b waves off the middle is in the lowest with a chance exp(-b^2/n)
  P5  the spot that lines ask of a beam, beside the spot that light asks and what is reached and planned
  P6  the hold of the README's light on a mouth that weighs nothing (a cut and joined flat throat stands in for the neck:
      assumed), against its own kicks; how far the neck strays in a write.  Spring, kicks, drag: open_light_761.py and
      mouth_light.py, imported
  P7  magnets on the neck: the push of the Earth's field on its lines against its weight
  P8  what the bits alone would cost on the neck's lines if they go over more slowly (electrons, rest mass counted)
  P9  the record's shares of E for the neck, in joules, kilowatt hours, kilograms
READ from the record: N, E (702, 706); b = 1 to 1.4, the bill 44 to 85 half pushes x a^3 (LACK-769); the pole, 410 and
51,700 TeV (CHECK-778); a light spot 7.3 r_h wide, lens 0.59 nm, beams 41 nm and 2 nm (OPEN-LIGHT-761, section 4).
RECALLED: the highest cosmic ray, 3.2e20 +- 0.9e20 eV; the Earth's field, 5e-5 T.
Not touched (closed here): reading or finding a share, coupled sides, quiet faces, how anything is read at position n.
Run: python3 open_body_784.py [--selftest | --mutants]        (each under a minute)
"""
import math
import os
import sys

sys.dont_write_bytecode = True
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.integrate import quad, solve_ivp  # noqa: E402
from scipy.linalg import expm  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

HC, CC, WB, MU0, TEV = 3.16152677e-26, 299792458.0, 4.135667696e-15, 4e-7 * math.pi, 1.602176634e-7
C4G = 1.21029e44                                                      # c^4/G, newtons
ELL = {"small": 0.667e-9, "large": 10.607e-6}
RH = {"small": 8.49e-18, "large": 2.135e-16}
POLE = {"small": 51700.0, "large": 410.0}                             # TeV
E0, NLN = 4.137e27, 2.5e28 * math.log(2)
MUT = None


def lemmas():
    """the record's folder of scripts, looked for from here and from the working folder upward"""
    for start in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        d = start
        while True:
            for sub in ("", "lemmas", os.path.join("research", "warp-drive", "docket68", "lemmas")):
                if os.path.exists(os.path.join(d, sub, "open_charges_761.py")):
                    return os.path.join(d, sub)
            if os.path.dirname(d) == d:
                break
            d = os.path.dirname(d)
    raise SystemExit("the record's lemmas aren't found from here")


def record(name):
    if lemmas() not in sys.path:
        sys.path.insert(0, lemmas())
    return __import__(name)


def half_push(k):
    return 3 * C4G / (8 * math.pi * ELL[k] ** 2)                       # J/m^3


def lines(k, b):
    """b = 1: the field's plain energy B^2/2mu0 is half the half push"""
    return b * math.sqrt(MU0 * half_push(k)) * 4 * math.pi * RH[k] ** 2 / WB


def joule(k):
    return E0 * HC / RH[k]


def p1():
    x = sp.symbols("x", real=True)
    f = (1 + x * (sp.atan(x) + sp.pi / 2)) / sp.pi
    law = sp.simplify(sp.diff((1 + x ** 2) * sp.diff(f, x), x) - (2 if MUT != "p1" else 3) * f) == 0
    far = sp.limit(f / x, x, sp.oo), sp.limit(f, x, -sp.oo)
    waist = float(sp.diff(f, x).subs(x, 0)), float(f.subs(x, 0))
    # numbers for turning numbers 1 to 4: the field's energy that gets to the far side's x = -3, over that at x = 3
    die = []
    for l in (1, 2, 3, 4):
        s = solve_ivp(lambda t, y: [y[1], (l * (l + 1) * y[0] - 2 * t * y[1]) / (1 + t * t)], (-40, 3),
                      [40.0 ** -(l + 1), (l + 1) * 40.0 ** -(l + 2)], rtol=1e-9, atol=1e-30, dense_output=True)
        die.append(abs(s.sol(-3.0)[0] / s.sol(3.0)[0]))
    ok = law and far == (1, 0) and waist[0] == 0.5 and waist[1] < 0.32 and max(die) < 0.05
    return ok, "a magnet's field at the waist: %.2f along, %.2f across of what it is outside; far side over near side " \
        "at 3 radii: %s" % (*waist, ", ".join("%.0e" % d for d in die))


def p2():
    out, ok = [], True
    shape = quad(lambda r: math.sqrt(1 + r ** -4.0) * r * r - r * r, 0, 1)[0] + \
        quad(lambda r: r * r * (math.sqrt(1 + r ** -4.0) - 1), 1, np.inf)[0]
    for k in ELL:
        s, row = half_push(k) * RH[k] ** 3, []
        for b in (1.0, 1.4):
            n = lines(k, b)
            each = 4 * math.pi * s * shape * b ** (1.5 if MUT != "p2" else 0) / n / (POLE[k] * TEV)
            row.append((n, each, each * POLE[k] * TEV * MU0 / (10 * WB)))
        out.append("%s: %.1e to %.1e lines, each charge %.1e to %.1e times its rest energy, %.1e to %.1e m at 10 T" % (
            k, row[0][0], row[1][0], row[0][1], row[1][1], row[0][2], row[1][2]))
        lo, hi = {"small": (1.35e9, 2.1e9), "large": (5.3e7, 8.1e7)}[k]
        ok = ok and lo < row[0][0] < row[1][0] < hi and row[1][1] / row[0][1] > 1.1
        ok = ok and 12 < 4 * math.pi * shape < 16
    return ok, "; ".join(out) + "; pressing: %.1f b^1.5 half pushes x a^3 a plane" % (4 * math.pi * shape)


def p3():
    oc = record("open_charges_761")
    S, out = oc.barrier(), {}
    for tag, k, count, span in (("hole, large, 3 clocks", "large", 15800, 3 * RH["large"]),
                                ("neck, large, a year", "large", 5.6e7, 9.5e15),
                                ("neck, small, a year", "small", 1.4e9, 9.5e15)):
        room = 4 * math.pi * RH[k] ** 3
        s = oc.sc(k); top = math.sqrt(MU0 * s["sig"] * HC)
        b = brentq(lambda b: S(b) - oc.tries(b, s, 1, 1, 10 * count, room, span), .41, 9.9)
        out[tag] = (b * top, s["sig"] * HC * (math.sqrt(1 + b * b) - 1) * room)
    v = list(out.values())
    ray = [math.sqrt(2 * .938272e9 * e) / 1e12 for e in (3.2e20, 4.1e20)]
    pair = 2 * (POLE["large"] if MUT != "p3" else 454)
    ask = (pair * 1e12) ** 2 / (2 * .938272e9)
    ok = 1.5e24 < v[0][0] < 1.9e24 and v[1][0] < v[0][0] and v[2][0] > 1e27
    ok = ok and ray[0] < pair < ray[1] and 3.5e20 < ask < 3.7e20
    return ok, "; ".join("%s %.1e T, %.0e J" % (t, *q) for t, q in out.items()) + "; a pair, %.0f TeV, asks a cosmic " \
        "ray of %.1e eV; the highest seen gives %.0f, at the top of its error %.0f" % (pair, ask, *ray)


def p4():
    exact = True
    for n in (3, 8, 41, 1000):                                        # Dirac: wall^2 = (j + 1/2)^2 - (n/2)^2
        j = (n - 1) / 2
        wall = [(j + i + .5) ** 2 - n * n / 4 for i in (0, 1)]
        exact = exact and wall == [0, n + 1] and 2 * j + 1 == n
    N = 90; a = np.diag(np.sqrt(np.arange(1, N)), 1); miss = 0
    for n, off in ((40, 3.0), (40, 6.0), (900, 30.0)):                # the turning part: Px, Py with [Px, Py] = i n/2
        al = off / math.sqrt(n)
        v = expm(al * (a.T - a))[:, 0]
        mean = n / 2 * (v @ (a.T @ a + a @ a.T) @ v) - n / 2          # L^2 less the least there is
        law = math.exp(-off ** 2 / (n if MUT != "p4" else 2 * n))
        miss = max(miss, abs(v[0] ** 2 - law), abs(mean / off ** 2 - 1))
    return exact and miss < 1e-6, "n waves without a wall, the next with one of root(n + 1); chance exp(-b^2/n), " \
        "to %.0e" % miss


def p5():
    out, ok = [], True
    for k in ELL:
        n = lines(k, 1.0), lines(k, 1.4)
        beam = [math.sqrt(m) / .6 * RH[k] for m in n]                 # quanta of 0.6 units (ONEWAY-772)
        if MUT == "p5":
            beam = [RH[k] / .6] * 2
        light = 7.3 * RH[k]
        out.append("%s: beam %.1e to %.1e m, light %.1e m, so %.0f to %.0f times wider; reached 41 nm is %.0e times too "
                   "wide, planned 2 nm %.0f times, a lens for light %.0e times" % (
                       k, *beam, light, beam[0] / light, beam[1] / light, 41e-9 / beam[1], 2e-9 / beam[1],
                       .59e-9 / light))
        ok = ok and 1e3 < beam[0] / light < 1.1e4
    return ok, "; ".join(out)


def p6():
    ol = record("open_light_761"); ml = ol.record(); T = .325; out = {}
    w = np.linspace(.08, 5.2, 60)
    for tag, shape in (("coin", (1.0, 1.96, 1.96, 1.0)), ("neck", (1.0, 0., 0., 0.))):
        S, G, _ = ol.coin(*shape, w, 9)
        if MUT == "p6":
            S = S.conj()
        n = ml.fill(w, G, T, .1); old = ml.TH; ml.TH = T; q = ml.spring(w, S, n); ml.TH = old
        d, P = ol.well(ml, w, S, n, 4), ol.flow(w, G, T, .1)
        heat, clocks = q["D"] / 2 / q["z"], E0 / P[0]
        out[tag] = d / heat, P[2], math.sqrt(2 * heat * clocks / q["z"]), clocks
    c, k = out["coin"], out["neck"]
    ok = .07 < c[0] < .11 and .005 < k[0] < .05 and k[1] < .1
    return ok, "hold over jostle: coin %.2f (the record: 0.09), neck %.3f; one quantum in %.0f clocks; strays %.1e " \
        "r_h, %.0e or %.1f m, in %.1e clocks" % (
            c[0], k[0], 1 / k[1], k[2], k[2] * RH["small"], k[2] * RH["large"], k[3])


def p7():
    out, ok = [], True
    for k in ELL:
        row = []
        for b, bill in ((1.0, 44.), (1.4, 76.)):
            mass = bill * half_push(k) * RH[k] ** 3 / CC ** 2
            row.append((mass, lines(k, b) * WB * 5e-5 / MU0 / (mass * 9.81)))
        far = (lines(k, 1.4) * WB) ** 2 / (4 * math.pi * MU0)          # pull of the loose ones, N m^2
        out.append("%s: neck %.1e to %.1e kg, the Earth's field pushes with %.1f to %.1f times its weight; the loose "
                   "charges 1 m off draw it with %.0e N" % (k, row[0][0], row[1][0], row[1][1], row[0][1], far))
        ok = ok and row[1][1] > (1 if MUT != "p7" else 1e6)
    curl = sum((3 * x * y - (x == y)) for x, y in ((0, 0), (0, 0), (1, 1)))   # three springs of a still outside field
    return ok and curl == 0, "; ".join(out) + "; the three springs of a still outside field add up to %d" % curl


def p8():
    out, ok = [], True
    for k in ELL:
        unit, n = HC / RH[k], lines(k, 1.2)
        m = .51099895e6 * 1.602176634e-19 / unit
        top = math.pi / 3
        first = NLN ** 2 / (top * E0 * n)                              # clocks for just E, no rest mass
        row = []
        for sec in (1e-3, 1., 3600.):
            t = sec * CC / RH[k]

            def rate(T, what):
                hi = m + 60 * T
                f = lambda e: 1 / (math.exp((e - m) / T + m / T) + 1)
                if what == "e":
                    g = lambda e: 2 * e * f(e)
                else:
                    g = lambda e: -2 * (f(e) * math.log(f(e)) + (1 - f(e)) * math.log1p(-f(e)))
                return quad(g, m, hi, limit=200)[0] / (2 * math.pi) * n * t
            if rate(E0 * 2 / NLN, "s") < NLN:
                continue
            miss = lambda y: math.log(rate(math.exp(y), "s") / NLN)
            T = math.exp(brentq(miss, math.log(m / 80), math.log(E0 / NLN * 4)))
            W = rate(T, "e")
            row.append("%g s: %.0e E, %.0e J, heat %.2g MeV" % (sec, W / E0, W * unit, T * unit / 1.602176634e-13))
            ok = ok and W < E0 * (1 if MUT != "p8" else 1e-9)
        out.append("%s: just E in %.1e s; %s" % (k, first * RH[k] / CC, "; ".join(row)))
    return ok, " | ".join(out)


def p9():
    """the record's shares of E as amounts: the bill with the pull's own share (WIDTH-781), what the end lets go
    (ONEWAY-775, up to twice with the pull's share), the weight on each plane that would pull (HOLDER-760, 781)"""
    share = {"small": ((1.4e-7, 1.7e-7), (1.4e-7, 7.4e-7), (1.6e-3, 4.2e-3)),
             "large": ((2.2e-10, 2.6e-10), (2.2e-10, 1.2e-9), (6e-5, 1.7e-4))}
    out, ok = [], True
    for k, (bill, end, weigh) in share.items():
        e = joule(k if MUT != "p9" else "small")
        out.append("%s: E %.2e J, %.1f kg; bill %.1e to %.1e J, %.2g to %.2g kWh; end %.2g to %.2g kg of explosive; "
                   "weights %.2g to %.2g kg a plane" % (k, e, e / CC ** 2, *(x * e for x in bill),
                                                       *(x * e / 3.6e6 for x in bill), *(x * e / 4.184e6 for x in end),
                                                       *(x * e / CC ** 2 for x in weigh)))
        ok = ok and {"small": 170, "large": 6.7}[k] < e / CC ** 2 < {"small": 173, "large": 6.9}[k]
    return ok, "; ".join(out)


CHECKS = [("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("P6", p6), ("P7", p7), ("P8", p8), ("P9", p9)]


def main():
    global MUT
    good = 0
    for name, f in CHECKS:
        if "--mutants" in sys.argv:
            MUT = f.__name__
            try:
                ok, text = f(); caught = not ok
            except Exception as err:
                caught, text = False, "crashed: %r" % err
            good += caught
            print("%s mutant %s" % (name, "caught" if caught else "NOT CAUGHT: " + text))
        else:
            ok, text = f(); good += ok
            print("%s %s  %s" % (name, "ok  " if ok else "FAIL", text))
    print("%d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
