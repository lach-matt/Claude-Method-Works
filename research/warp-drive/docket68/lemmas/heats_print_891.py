#!/usr/bin/env python3
"""Sums behind HEATS-PRINT-891.md (item 891, print).  Stdlib only.
Run: heats_print_891.py [--selftest | --mutants].  Checks e1..e14 return (ok, line);
mut=True is a broken copy.  Inputs marked READ are printed in the paper named."""
import math
import sys

G, C, SUN = 6.6743e-8, 2.99792458e10, 1.98841e33           # cgs
MP, SIGT = 1.67262192e-24, 6.6524587e-25
YEAR, MPC, T0 = 3.15576e7, 3.0856776e24, 2.7255
AR = 7.565733e-15                                          # erg/cm3/K4
RHO_CMB = AR * T0**4                                       # erg/cm3, the oldest light today
KIND = 7 / 8 * (4 / 11) ** (4 / 3)                         # one kind of neutrino over the light, 0.2271
STD = 3.044
H0, OM, OR = 67.4, 0.315, 9.2e-5


def near(a, b, tol):
    return abs(a / b - 1) < tol


def upper(x):
    """share of a bell curve above x"""
    return 0.5 * math.erfc(x / math.sqrt(2))


def inv_upper(p):
    lo, hi = -8.0, 8.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if upper(mid) > p else (lo, mid)
    return (lo + hi) / 2


def age(z, n=20000):
    """years since the start at z"""
    a1, s = 1 / (1 + z), 0.0
    for i in range(n):
        a = a1 * (i + 0.5) / n
        s += 1 / math.sqrt(OM / a + OR / a**2 + (1 - OM - OR) * a**2)
    return s * a1 / n / (H0 * 1e5 / MPC) / YEAR


def limit(m):
    """glow at which light pushes as hard as weight pulls, erg/s, for m suns"""
    return 4 * math.pi * G * m * SUN * MP * C / SIGT


def eats(lum, eff=0.1):
    """suns a year that the hole gains"""
    return (1 - eff) / eff * lum / C**2 / SUN * YEAR


def light_today(rho, eff=0.1, z=6.0):
    """erg/cm3 today from rho suns a cubic Mpc of growth, sent out at z"""
    return rho * SUN * C**2 * eff / (1 - eff) / MPC**3 / (1 + z)


def e1(mut=False):
    """the count of kinds: how far each value lies from 3.044"""
    vals = [("2603.22391 oldest light, three telescopes", 2.81, 0.12),
            ("2503.14454 two of them and galaxies", 2.86, 0.13),
            ("2603.13226 helium and deuterium only", 2.976, 0.093), ("2603.13226 all", 2.990, 0.070),
            ("2609.12065 another hand, all", 3.065, 0.077), ("2506.24050 low helium", 2.54, 0.20)]
    ref = 3.0 if mut else STD
    pulls = [(v - ref) / s for _, v, s in vals]
    ok = near(pulls[0], -1.95, 0.01) and near(pulls[3], -0.77, 0.02) and sum(p < 0 for p in pulls) == 5
    return ok, "pulls from 3.044: " + "; ".join("%s %+.1f" % (n[0], p) for n, p in zip(vals, pulls))


def e2(mut=False):
    """print's 0.107 made afresh; the room it leaves for 889's 0.04 to 0.107"""
    m, s = 2.990, 0.070
    base = 1.0 if mut else upper((STD - m) / s)            # only values over 3.044 are asked
    top = m + s * inv_upper(0.05 * base) - STD
    share = (upper((STD + 0.04 - m) / s) - upper((STD + 0.107 - m) / s)) / upper((STD - m) / s)
    m2, s2 = 2.81, 0.12
    top2 = m2 + s2 * inv_upper(0.05 * upper((STD - m2) / s2)) - STD
    return near(top, 0.107, 0.02) and 0.3 < share < 0.4, \
        "at most %.3f kinds (print 0.107); from the oldest light alone %.2f; 0.04 to 0.107 holds %.0f in 100 of the " \
        "room; one that measures to 0.045 sees 0.107 at %.1f sd and 0.04 at %.1f" \
        % (top, top2, 100 * share, 0.107 / 0.045, 0.04 / 0.045)


def e3(mut=False):
    """light against weight, z over 5: what share must come out as light so that the sum closes"""
    rho5 = 2.8e3                                           # READ 2402.14706, weight of the holes at z 5
    out = []
    for name, eaten, cut in (("2024, wide", 6.6e4, 1), ("2024, others", 3.0e4, 1), ("2025, a tenth", 6.6e4, 0.1),
                             ("2025, a fiftieth", 6.6e4, 0.02)):
        r = eaten * cut / rho5                             # at a tenth as light: eaten over weight
        eff = 1 / (1 + (10 if mut else 9) / r)
        out.append((name, r, eff))
    ok = near(out[1][2], 0.543, 0.01) and out[0][2] > 0.42 and out[2][2] < 0.42 and out[3][1] < 1
    return ok, "; ".join("%s: %.1f times the weight, closes at %.2f" % o for o in out) + \
        " (0.42 is the most a thin disc gives)"


def e4(mut=False):
    """why the old count was too high: two rulers for the whole glow"""
    lines, blue = 130 / 19, 9 / 5.4                        # READ 2611.26483, app. D
    if mut:
        lines = 130 / 40
    dust = 10 ** (0.4 * 2)                                 # same paper: a disc dimmed by 2 magnitudes
    cold = 7e45 / 1.1e45                                   # READ 2509.05434, 5.1: the most cold dust may hide
    return near(lines, 6.8, 0.02) and near(blue * dust, 10.5, 0.01), \
        "whole glow from the red line: 130 or 19 times it, %.1f; from the yellow light: 9 or 5.4 times it, %.1f; " \
        "with 2 magnitudes of dust taken off %.1f, so the old count would be back; cold dust may hide up to %.1f " \
        "times what is seen" \
        % (lines, blue, blue * dust, cold)


def e5(mut=False):
    """a light hole that shines so much: how long before it weighs twice as much"""
    gain = eats(1e44, 0.2 if mut else 0.1)
    t = 1e5 / gain
    a, b = gain * 20e6 / 1e5, gain * 46e6 / 1e5
    lam = 1e44 / limit(1e5)
    return near(t, 6.3e6, 0.03), \
        "1e44 erg/s from 1e5 suns (%.0f limits): eats %.3f suns a year, its own weight in %.1f million years; in " \
        "20 to 46 million years %.0f to %.0f times its weight" % (lam, gain, t / 1e6, a, b)


def e6(mut=False):
    """the brightest against the heaviest star that can stand (1e5 to 1e6 suns, READ 2609.09274)"""
    top = limit(1e6)
    r = 1.1e45 / top                                       # READ 2509.05434
    if mut:
        r = 1.1e45 / limit(1e5)
    return near(r, 8.7, 0.03), \
        "limit of 1e6 suns %.2e erg/s; the brightest well measured, 1.1e45, is %.1f times that" % (top, r)


def dots(mut=False):
    z = 0.0 if mut else 6.0
    cases = (("2024", 6.6e4), ("2025, a tenth", 6.6e3), ("2025, a fiftieth", 1.3e3),
             ("2026", 4.8e-7 * (age(5) - age(9.5))))
    return [(n, r, light_today(r, z=z) / RHO_CMB) for n, r in cases]


def e7(mut=False):
    """all the dots' light against the oldest light: as kinds, and as a bend of its colours if all became heat"""
    rows = dots(mut)
    ok = near(rows[0][2], 1.5e-4, 0.05) and rows[1][2] / 4 < 5.2e-6 < rows[0][2] / 4
    return ok, "; ".join("%s: %.0f suns a cubic Mpc, %.1e of the oldest light, %.0e kinds, y at most %.1e" %
                         (n, r, f, f / KIND, f / 4) for n, r, f in rows) + " (limit 5.2e-6)"


def e8(mut=False):
    """all holes that ever fed: 5e5 suns a cubic Mpc (recalled), sent out at z 2"""
    f = light_today(5e5, z=2) / RHO_CMB
    if mut:
        f /= 1e2
    return 1e-3 < f < 1e-2, \
        "all holes ever: %.1e of the oldest light, %.3f kinds' worth, billions of years too late" % (f, f / KIND)


def e9(mut=False):
    """when: the heat of the first second, the oldest light, the dots"""
    t_dot, t_cmb = age(10.4), age(1090)
    if mut:
        t_cmb *= 10
    return near(t_cmb, 3.7e5, 0.05) and near(t_dot, 4.6e8, 0.06), \
        "oldest light at %.2e years, first dot (z 10.4) at %.2e, z 7 at %.2e: %.0f times later" \
        % (t_cmb, t_dot, age(7), t_dot / t_cmb)


def e10(mut=False):
    """the radio excess: today's against what cosmic dawn allows, and against the flash of the seeds"""
    ex = lambda mhz: 201 * (mhz / 150) ** (-2.62)          # READ 2509.11846, eq. 3
    z = 15
    here = ex(1420.4 / (1 + z)) * (1 + z)                  # if all of it was there at z 15
    room = 47 - T0 * (1 + z)                               # READ 2508.13761
    flash = 2.9 / 26 / ex(1400 / 26)                       # READ 2506.18490: 2.9 K at 1.4 GHz, z 25
    if mut:
        room = 47
    return near(room, 3.39, 0.02) and room / here < 1e-3 and flash < 1e-3, \
        "at z 15 the whole excess would be %.0f K, allowed %.1f K: %.0e of it; the seeds' flash makes %.0e of it; " \
        "at 1.42 GHz today %.2f of the oldest light" % (here, room, room / here, flash, ex(1420.4) / T0)


def e11(mut=False):
    """warmth of the oldest light at two distant clouds"""
    a, b = T0 * 1.89, T0 * 1.68
    if mut:
        a = T0 * 1.89**0.9
    pa, pb = (5.13 - a) / 0.06, (4.50 - b) / 0.17
    return abs(pa) < 1 and abs(pb) < 1, \
        "z 0.89: %.2f K foreseen, 5.13+-0.06 (%+.1f sd); z 0.68: %.2f, 4.50+-0.17 (%+.1f)" % (a, pa, b, pb)


def e12(mut=False):
    """deuterium asks for faster growth, 8.7 in 100, while it burns: in kinds"""
    whole = 1 + STD * KIND
    k = (1.087**2 - 1) * whole / KIND
    if mut:
        k = 0.087 * whole / KIND
    return near(k, 1.35, 0.02), "8.7+-3.7 in 100 faster = %.2f kinds for that moment, %.1f sd; steady kinds spoil " \
        "the helium (extract)" % (k, 0.087 / 0.037)


def e13(mut=False):
    """a dark change that makes the holes: 0.008 of all heat set free at 2 to 0.2 MeV, no more growth of its share"""
    g_early, g_late = 10.75 / 2, 1 + STD * KIND
    early = 0.008 * g_early / (7 / 8)                      # electrons still there; kinds of neutrino as warm as light
    late = 0.008 * g_late / KIND
    if mut:
        late = 0.08 * g_late / KIND
    paper = 0.008 * 4.40
    cap = 0.01 * 0.107 / 0.3                               # if 0.01 stands for their 0.3
    return near(early, 0.049, 0.02) and near(late, 0.060, 0.02) and early < 0.107, \
        "0.008 set free: at least %.3f (their eq. 2), %.3f to %.3f kinds (mine); if their 0.01 means 0.3 kinds, 0.107 " \
        "asks for under %.4f" % (paper, early, late, cap)


def e14(mut=False):
    """too few kinds is what extra heat in the light itself looks like"""
    x = STD / 2.81 - 1                                     # READ 2603.22391: 2.81+-0.12
    warm = (1 + x) ** 0.25 - 1
    late = 4.7e-5 / (14 if mut else 1.4)                   # READ 2604.01304, 2611.12861: |mu| < 4.7e-5; 1.4 recalled
    hole = [1e10 * (t / 407) ** (1 / 3) for t in (0.05, 100)]     # g; 407 s for 1e10 g, plain gravity, recalled
    return near(x, 0.083, 0.02) and near(warm, 0.0202, 0.02) and near(late, 3.36e-5, 0.02), \
        "2.81 for 3.044: the light has %.1f in 100 more energy, is %.1f in 100 warmer; after two months no more than " \
        "%.0e of it may be added; old holes that end 0.05 to 100 s after the start weigh %.0e to %.0e g" \
        % (100 * x, 100 * warm, late, hole[0], hole[1])


CHECKS = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14]


def main(argv):
    if "--mutants" in argv:
        caught = sum(not f(True)[0] for f in CHECKS)
        for f in CHECKS:
            print("%-4s %s" % (f.__name__, "caught" if not f(True)[0] else "MISSED"))
        print("%d of %d broken copies caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for f in CHECKS:
        ok, line = f()
        good += ok
        print("%-4s %-4s %s" % (f.__name__, "ok" if ok else "FAIL", line))
    print("%d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
