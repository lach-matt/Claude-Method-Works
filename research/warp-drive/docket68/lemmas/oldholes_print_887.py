#!/usr/bin/env python3
"""Sums that test printed claims on old small holes (item 887, print).  Stdlib only.
Run: oldholes_print_887.py [--selftest | --mutants].  Checks p1..p10 return (ok, line);
mut=True is a broken copy."""
import math
import sys

G, C, HB, EV = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
YEAR, SUN, PI = 3.15576e7, 1.98841e30, math.pi
ELL = (0.667e-9, 10.607e-6)                 # smallest; largest l, m
MPL = 1.2209e19                             # GeV
GEVM = 1.973269804e-16                      # hbar c, GeV m
GEVG = 1.78266192e-24                       # g for a GeV
FOOT = (6e15, 4e13)                         # HALO-854, h17: foot of the window, g


def near(a, b, tol):
    return abs(a / b - 1) < tol


def feed(w, first_law=False):
    """2605.30446, eq. 5.16: how much a small round hole of five dimensions drinks of a fluid with p = w rho"""
    f = (1 + w) ** ((1 + 3 * w) / (2 * w)) / (2 * math.sqrt(w))
    return f / (1 + w) if first_law else f


def power(mut=False):
    """growth M ~ t^p while the sky is smaller than l.  From H = 1/(4t) = (8 pi G5/6) rho and r^2 = 8 G5 M/(3 pi)"""
    rho_t = 3 / (16 * PI)                   # G5 rho t
    r2 = 8 / (3 * PI)                       # r^2/(G5 M)
    return 4 * PI * feed(1 / 3, mut) * r2 * rho_t


def p1(mut=False):
    """the law of growth in the first heat, made afresh"""
    p = power(mut)
    old = 2 / PI
    return near(p, 64 / (9 * math.sqrt(3) * PI), 1e-9) and near(p - old, 0.67, 0.01), \
        "a hole smaller than l grows as t^%.3f (print 64/(9 sqrt3 pi) = %.3f); with the old law of 2002 t^%.3f; the " \
        "sky's reach grows as t, its square, which is the hole's weight at a fixed share, as t^2" \
        % (p, 64 / (9 * math.sqrt(3) * PI), old)


def mother(final_g, ell, share=0.05, mut=False):
    """weight at birth (g), times grown, birth in units of t_c = l/4c, for a hole that weighs final_g at t_c"""
    p = power()
    if mut:
        p = 2 / PI
    full = 3 * PI * C**2 * ell / (8 * G) * share**2 * 1e3      # g, a hole born at t_c with r = share/H
    x = (final_g / full) ** (1 / (2 - p))
    return full * x**2, x**-p, x


def p2(mut=False):
    """how light the mothers are.  Tested on the paper's own case: 1e-11 g grows to 1e11 g at M5 = 1e6 TeV"""
    ell = (MPL**2 / (1e9) ** 3) * GEVM      # l = M4^2/M5^3
    born, grown, x = mother(1.9e11, ell, mut=mut)
    ok = near(math.log10(born), -11, 0.06) and near(math.log10(x ** (-0.327)), 5.5, 0.12)
    ours = [mother(f, e) for f, e in zip(FOOT, ELL)]
    top = [3 * PI * C**2 * e / (8 * G) * 1e3 for e in ELL]
    return ok, "their case, l = %.0f um: born %.0e g, grown %.0e times (print: 1e-11 g to 1e11 g). Ours, to reach the " \
        "foot of the window %.0e; %.0e g: born %.1e; %.1e g, grown %.0e; %.0e times. Largest that is born smaller " \
        "than l: %.0e; %.0e g" % (ell * 1e6, born, grown, *FOOT, ours[0][0], ours[1][0], ours[0][1], ours[1][1], *top)


def p3(mut=False):
    """three light hands from holes that ruled the young sky (plain gravity): extra heat in kinds of neutrino"""
    weigh = {0: 1.82, 0.5: 1.0, 1: 0.41, 2: 0.05}              # share of a hot hole's glow for each way to be (Page)
    seen = 4 * weigh[0] + 90 * weigh[0.5] + 24 * weigh[1]      # all we know, above the weak force's heat
    hands = (2 if mut else 6) * weigh[0.5]
    grav = 2 * weigh[2]
    def kinds(part, g=106.75):
        return part / seen * (8 / 7 * (11 / 4) ** (4 / 3) / 2) * g * (3.909 / g) ** (4 / 3)
    three, one, gr = kinds(hands), kinds(hands / 3), kinds(grav)
    late = kinds(hands, 61.75)
    return 0.14 < three < 0.18 and gr < 0.005 and late > three, \
        "three hands %.2f kinds, one %.3f, gravity's quanta %.4f; later, at g = 62, %.2f (print 0.2 to 0.37 " \
        "for 1e7 to 1e9 g). The most is 0.107: the holes may have held at most %.2f of the sky's energy at their end" \
        % (three, one, gr, late, 0.107 / three)


def p4(mut=False):
    """can what is swallowed be the missing half, if the holes are also the dark matter?"""
    per_heavy = 2.82                                            # count over, for each heavy (PRINT-884, p1)
    dark = (1 if mut else 5.36) * 0.938                         # GeV of dark matter for each heavy
    need = per_heavy / dark                                     # units for each GeV of hole
    heat = 1 / need / 3.15                                      # GeV: one unit costs at least 3.15 kT
    heat1 = dark / 3.15                                         # if only the heavies' own count is asked
    q17 = need * 1e17 / GEVG
    # a light of strength g: a hole bursts its bounds when g Q > M / (sqrt2 M_red)
    top = 1 / (need * math.sqrt(2) * MPL / math.sqrt(8 * PI))
    return near(need, 0.561, 0.01) and near(heat, 0.57, 0.02) and near(top, 5.2e-19, 0.03), \
        "each GeV of hole must hold %.2f units (1e17 g: %.0e). So it must be eaten below %.2f GeV of heat (%.1f if " \
        "only the heavies' own count is asked), some %.0e s after the start or later. The hole bears it if the " \
        "light is weaker than %.1e; the limit is 1e-24" \
        % (need, q17, heat, heat1, 2.42e-6 / math.sqrt(61.75) / heat**2, top)


def p5(mut=False):
    """hold by the mirror: 1409.0884's 2^(1/3) - 1 is the law of area alone"""
    whole = 1.0
    half = (whole / 2) ** (1 / 1.5 if not mut else 1 / 2.0)     # area ~ M^(3/2) in five dimensions
    gain = 2 * half - whole
    return near(gain, 2 ** (1 / 3) - 1, 1e-9), "a hole that is its own mirror image is %.3f of its weight better off " \
        "than two apart (print 2^(1/3) - 1); 833's 0.26 is the same number" % gain


def slip(mass_g, m5, kappa=0.06):
    """2407.21031, eq. 30, n = 1: time to slip off a plane that doesn't hold, s"""
    return (mass_g / GEVG / m5) ** 1.5 / (kappa * m5) * HB / (EV * 1e9)


def p6(mut=False):
    """'almost immediately': the printed time for a hole's own glow to kick it off a plane"""
    their = slip(1e15, 1e10) / YEAR
    m5 = [(MPL**2 / (e / GEVM)) ** (1 / (3 if not mut else 2)) for e in ELL]
    ours = [slip(f, m) / YEAR for f, m in zip(FOOT, m5)]
    return 300 < their < 700 and 1e9 < m5[1] < 1e10 and all(100 < o < 2000 for o in ours), \
        "theirs, 1e15 g: %.0f years. Ours at the window's foot: %.0f; %.0f years (bulk's own scale %.1e; %.1e GeV)" \
        % (their, *ours, *m5)


def p7(mut=False):
    """how long the way into a bubble's universe stays open: 2 G M/c^3, 1512.01819"""
    t = [(2 if not mut else 2e3) * G * m * SUN / C**3 for m in (1e6, 1e8)]
    small = 2 * G * 1e14 / C**3
    return 9 < t[0] < 11 and 900 < t[1] < 1100, \
        "red dots of 1e6 to 1e8 suns: %.0f to %.0f s; a plain hole of 1e17 g: %.0e s" % (*t, small)


def p8(mut=False):
    """what still lives: print's 1e9 g at 1 um carried to our l (life ~ l M^2)"""
    m = [1e9 * (1e-6 / e) ** (0.5 if not mut else -0.5) for e in ELL]
    return 3e10 < m[0] < 5e10 and 2e8 < m[1] < 4e8, "still here if over %.0e; %.0e g at birth of the cool sky" % tuple(m)


def p9(mut=False):
    """units: the reviews' suns in grams"""
    g = [s * SUN * (1e3 if not mut else 1) for s in (1e-17, 1e-10, 1.35e-9)]
    return near(g[2], 2.7e24, 0.02), "window 1e-17 to 1e-10 suns = %.0e to %.0e g; Roman's best at %.1e g" % tuple(g)


def p10(mut=False):
    """the big meal of p1, p2 is eaten in a sky smaller than l: is it cool enough to hold the half (p4)?"""
    need = 2.82 / (5.36 * 0.938)
    out = []
    for e in ELL:
        t = e / 4 / C * (1 if not mut else 1e12)
        heat = math.sqrt(2.42e-6 / math.sqrt(106.75) / t)       # GeV, at the end of the meal; hotter before
        out.append((heat, need * 3.15 * heat))
    return all(short > 1e3 for _, short in out), "the meal ends at %.0e; %.0e GeV: a GeV of it brings %.0e; %.0e " \
        "times too few units" % (out[0][0], out[1][0], out[0][1], out[1][1])


CHECKS = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10]


def main(argv):
    if "--mutants" in argv:
        bad = [f.__name__ for f in CHECKS if f(True)[0]]
        print("mutants caught %d/%d" % (len(CHECKS) - len(bad), len(CHECKS)), "missed: " + ", ".join(bad) if bad else "")
        return 1 if bad else 0
    fail = 0
    for f in CHECKS:
        ok, line = f()
        fail += not ok
        print("%s %s: %s" % ("ok  " if ok else "FAIL", f.__name__, line))
    print("%d/%d" % (len(CHECKS) - fail, len(CHECKS)))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
