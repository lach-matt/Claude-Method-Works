#!/usr/bin/env python3
"""bulkway_lit.py -- item 722: the arithmetic behind BULKWAY-LITERATURE-722.md. Everything it prints is 'by us'.

READ, from the pages named in BULKWAY-LITERATURE-722.md:
  shortcuts: a ray in the bulk obeys (dR/dlam)^2 = E^2 - P^2 f/R^2 (gr-qc/0103070, eq. 10), f/R^2 = 1/l^2 - m/R^4 + q/R^6
    (its eq. 3; the charge from hep-th/0012143); lead (l/lambda)^2/2 (its eq. 21 and p. 8); a plane moving at b round a
    circle gives signals the speed gamma (2206.13590, eq. 6); dc/c <= 7e-16 (its eq. 39);
  power of a hole by dimension, in units hbar c^2/r_h^2 (hep-th/0512116, eq. 6.4, Table I; kinds 4, 90, 24; Table IV);
  entropy rate at large D (S. Hod, PLB 2015, eq. 15); one qubit a time R (Giddings); t_min = S R (Dvali); waves down to
    a length L: (R/L)^(D-1) of them (1211.7070); matter between sheets g = (m^2/M_B) exp(-m d) (1810.08820, eq. 1).
TAKEN from the record: N = 2.5e28 bits, l from 0.667 nm to 10.607 um, l5^3 = l lP^2, r_h, E = 3 pi r_h^2 c^4/(8 G l), the
  white face's 66 clocks, 272 s and 7.8 h for a hole that glows away, the farthest part 0.9 m, 70 litres.
STANDARD, from memory: a black string in five dimensions is Schwarzschild x a line, E = r c^4 L/(2 G5),
  S = pi r^2 L/l5^3; a flat plane's tension 3 c^4/(4 pi G l^2).
Runs with --selftest; --mutant 1..5 must fail.
"""
import math
import sys

HB, C, G, LP = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.616255e-35
BITS, FAR, BODY = 2.5e28, 0.9, 0.070
S = BITS * math.log(2)
ELLS = {"0.667 nm": 0.667e-9, "10.607 um": 10.607e-6}
P4 = dict(scalar=2.9e-4, fermion=1.6e-4, gauge=6.7e-5, graviton=1.5e-5)          # eq. 6.4, r_h = 1
TAB = {5: (8.94, 14.2, 27.1, 103), 8: (222, 352, 1020, 2e4), 11: (1220, 1830, 5740, 8e5)}      # Table I
KINDS = (4, 90, 24, 1)
SHARE = {5: 0.6, 8: 4.2, 11: 25.1}                                              # Table IV, gravitons, per cent


def hole(ell):
    l5 = (ell * LP ** 2) ** (1 / 3)
    rh = (2 * S / math.pi ** 2) ** (1 / 3) * l5
    return dict(ell=ell, l5=l5, rh=rh, clock=rh / C, E=3 * math.pi * rh ** 2 * C ** 4 / (8 * G * ell))


def power(d, mut=0):
    """The hole's power by channel, units hbar c^2/r_h^2, and the bulk gravitons' share."""
    p = [k * a * b for k, a, b in zip(KINDS, P4.values(), TAB[d])]
    if mut == 1: p[3] *= 5                                                       # five helicities counted twice
    return sum(p), p[3], p[3] / sum(p)


def comes_back(m, q, mut=0):
    """Plane still at R = 1, like sides, bulk R < 1, l = 1. Does a ray that dips under it turn round before a horizon?"""
    def v(r): return 1 - (m if mut != 5 else -m) / r ** 4 + q / r ** 6             # f/R^2
    e2, r = v(1.0) + 1e-3, 1.0                                                     # leaves at a small angle
    while r > 1e-3:
        r -= 1e-4
        if v(r) <= 0: return False                                                 # a horizon: gone for good
        if v(r) >= e2: return True                                                 # turned
    return False


def string(h, mut=0):
    """A horizon drawn out over L = 0.9 m: at the hole's energy, how thick, how many bits; and the energy to hold all."""
    f = 2 if mut != 2 else 200
    thin = h["E"] * f * G * h["ell"] / (C ** 4 * FAR)                            # G5 = G l
    bits = math.pi * thin ** 2 * FAR / h["l5"] ** 3 / S
    thick = math.sqrt(S * h["l5"] ** 3 / (math.pi * FAR))
    return thin, bits, thick * C ** 4 * FAR / (2 * G * h["ell"]) / h["E"], thick


def hod(mut=0):
    """From how many directions of space on does the bulk glow bring S nats out in 2 r_h/c (eq. 15)?"""
    d = 5.0
    while 16 * math.pi / math.e * (d / (4 * math.pi)) ** (d + (2 if mut != 3 else 20)) < S: d += 0.01
    return d


def fine(h, d):
    """All the bits as single quanta of length L, (r_h/L)^(d-1) = N: the energy they take over E, hbar c/L each."""
    return BITS * BITS ** (1 / (d - 1)) * HB * C / h["rh"] / h["E"]


def tension(ell): return 3 * C ** 4 / (4 * math.pi * G * ell ** 2)


def selftest(mut=0):
    ok = True

    def chk(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print(("ok   " if cond else "FAIL ") + name)
    a, b = hole(ELLS["0.667 nm"]), hole(ELLS["10.607 um"])
    chk("r_h and E as in the brief", abs(a["rh"] / 8.5e-18 - 1) < .01 and abs(b["rh"] / 2.1e-16 - 1) < .02
        and abs(a["E"] / 1.5e19 - 1) < .05 and abs(b["E"] / 6.1e17 - 1) < .03)
    chk("Tables I and eq. 6.4 give back Table IV's graviton share at D = 5, 8, 11",
        all(abs(100 * power(d, mut)[2] / SHARE[d] - 1) < .12 for d in SHARE))
    t = a["E"] / (2 * power(5)[0] * HB * C ** 2 / a["rh"] ** 2)
    chk("the same power empties the hole in the record's 272 s, to a third", 0.66 < t / 272 < 1.34)
    chk("still plane: no ray comes back from an empty bulk, or from one with a hole of positive mass",
        not comes_back(0, 0, mut) and not comes_back(.1, 0, mut) and not comes_back(.5, .1, mut))
    chk("it does if the mass is negative, or a charge outweighs it (q > 2m/3)",
        comes_back(-.1, 0, mut) and comes_back(0, .1, mut) and comes_back(.1, .1, mut))
    s = string(a, mut)
    chk("string at E: share of bits is (9 pi/8) r_h/L", abs(s[1] / (9 * math.pi / 8 * a["rh"] / FAR) - 1) < 1e-3)
    chk("string at E is thinner than l5, so it is no horizon", s[0] < a["l5"])
    chk("string with all bits costs (4/3 pi)(pi/2)^(1/2)(L/r_h)^(1/2)",
        abs(s[2] / (4 / (3 * math.pi) * math.sqrt(math.pi / 2 * FAR / a["rh"])) - 1) < 1e-3)
    chk("two mirror halves hold 0.707 of the bits", abs(2 * 0.5 ** (1.5 if mut != 4 else 1) - math.sqrt(.5)) < 1e-12)
    d = hod(mut)
    need = math.sqrt(2 * math.pi * S / (d - 1))
    have = math.sqrt(8 * math.pi / math.e) * (d / 4 / math.pi) ** ((d + 1) / 2)
    chk("eqs. 15 and 17 agree on the number of directions, to a third", abs(have / need - 1) < .34)
    chk("free quanta in five dimensions: N^(-1/5) is the record's 2 in a million", 1.5e-6 < BITS ** -.2 < 2.5e-6)
    return ok


def report():
    print("lead over 0.9 m if gravity's waves gain 7e-16: %.1e s; the plane's speed at most %.1e c"
          % (FAR / C * 7e-16, math.sqrt(2 * 7e-16)))
    lam = C / math.sqrt(G * 1000)
    print("lead by a body's own weight at the largest l: %.0e of the way" % ((ELLS["10.607 um"] / lam) ** 2 / 2))
    for d in TAB:
        p = power(d)
        print("D = %d: power %.3g, bulk gravitons %.3g (%.1f per cent)" % (d, p[0], p[1], 100 * p[2]))
    print("directions of space before one bulk wave kind brings all out in 2 r_h/c: %.0f" % hod())
    for d in (4, 5, 8, 11):
        print("free quanta at the hole's energy and size, D = %d: about N^(-1/D) = %.0e of the bits"
              % (d, BITS ** (-1 / d)))
    for k, ell in ELLS.items():
        h = hole(ell)
        w = HB * C ** 2 / h["rh"] ** 2
        th, bi, co, tk = string(h)
        print("\n%s: r_h %.2e m, clock %.2e s, E %.2e J" % (k, h["rh"], h["clock"], h["E"]))
        print("  hole glows away: all kinds %.0f s; bulk gravitons alone %.1e s"
              % (h["E"] / 2 / power(5)[0] / w, h["E"] / 2 / power(5)[1] / w))
        print("  one qubit a clock: %.2e s; S R: %.2e s; 66 clocks: %.1e s"
              % (BITS * h["clock"], S * h["clock"], 66 * h["clock"]))
        print("  light goes in 66 clocks %.1e m; to 0.9 m it needs %.1e clocks" % (66 * h["rh"], FAR / h["rh"]))
        print("  horizon over 0.9 m at E: %.1e m thick (l5 %.1e), %.0e of the bits" % (th, h["l5"], bi))
        print("  the same with all the bits: %.1e m thick, %.1e E" % (tk, co))
        print("  finer waves, all at once: D = 4 %.0e E, D = 5 %.0e E, D = 8 %.0e E"
              % tuple(fine(h, d) for d in (4, 5, 8)))
        print("  a plane's tension %.1e J/m3; over 70 litres %.1e J" % (tension(ell), tension(ell) * BODY))
    print("\nmatter between sheets: exp(-m d) falls to 1/e at %.2f fm (0.34 GeV quark), %.0f fm (electron)"
          % (0.19733 / 0.34, 197.33 / 0.511))


if __name__ == "__main__":
    m = int(sys.argv[sys.argv.index("--mutant") + 1]) if "--mutant" in sys.argv else 0
    if "--selftest" in sys.argv or m:
        sys.exit(0 if selftest(m) else 1)
    report()
