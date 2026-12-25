#!/usr/bin/env python3
"""two_gravities.py -- item 729: the board's own checks on the new law and on what entangles two unlike gravities.

exact    : T1 a law in which the push's number q is held by a four-index field, L = -f^2 u'^2/2 - q^2 V0(u) + q F5: the
              plane is flat for every q, q can't change by itself, and nothing blows up where V0 = 0.  Solved away, the
              same field gives F5^2/(4 V0), which does blow up there: that was 728's trouble.
           T2 a round wall between two holes in bulks of unlike ell and one G5, behind both horizons.  The faces are
              equal in area, and so in bits, exactly when the wall sits midway; the masses then differ by
              r^4 (1/ell^2 - 1/ell_n^2).
computed : T2 its figures for a body's hole and a position n with twice our ell.
           T3 how fast a pull entangles the matter of two cells that touch, for two layouts, against the small-spread
              formula, which is 6 to 10 times too fast when the spread is as wide as the distance.
           T4 what a hole of the bulk could hold beforehand where a body is, against the README's N.
           T5 the bits our own gravity alone would give a hole of the same energy, against N; and what the bound
              wave gets of the waves sent out at the hole's heat (an estimate).
           T6 the paired shape for two alike sides costs half the hole's entropy, so plain hot space outweighs it (exact,
              r_h far smaller than ell).
assumed  : thin round walls; free waves; for T4 a hole of the bulk and 0.3 of one more kind of neutrino's worth of dark
           radiation; the record's r_h = 1.52e9 l5 and N = 2.50e28 bits.

python3 two_gravities.py [--selftest | --mutants]
"""
import math
import sys

import sympy as sp

HB, GN, CC, LP2 = 1.0545718e-34, 6.6743e-11, 2.99792458e8, 2.6121e-70
ELLS, RH = (0.667e-9, 10.607e-6), 1.52e9


def t1(first_order=True, power=2):
    u = sp.symbols("u", real=True)
    k, f, c, q, F = sp.symbols("k f c q F", positive=True)
    p0 = f ** 2 * c * sp.sin(u)
    v0 = sp.diff(p0, u) ** 2 / (2 * f ** 2) - 2 * k / 3 * p0 ** 2
    v = q ** power * v0
    up, ap = q * sp.diff(p0, u) / f ** 2, -k * q * p0 / 3
    eqs = [f ** 2 * (sp.diff(up, u) * up + 4 * ap * up) - sp.diff(v, u), sp.diff(ap, u) * up + k * f ** 2 * up ** 2 / 3,
           6 * ap ** 2 - k * (f ** 2 * up ** 2 / 2 - v)]
    flat = all(sp.simplify(e) == 0 for e in eqs)
    turn = sp.atan(sp.sqrt(3 / (4 * k * f ** 2)))
    zero = sp.simplify(v0.subs(u, turn)) == 0
    held = sp.diff(v, q) if first_order else F ** 2 / (4 * v0)
    at = sp.simplify(sp.denom(sp.together(held)).subs(u, turn))
    return flat and zero and at != 0, "flat for every q: %s; at V0 = 0 the field's strength is %s" % (
        flat, "finite" if at != 0 else "endless")


def t2(equal="area"):
    R, r, a, b = sp.symbols("R r a b", positive=True)       # a = 1/ell, b = 1/ell_n, a > b
    m1 = r ** 2 + a ** 2 * r ** 4
    m2 = r ** 2 + b ** 2 * r ** 4 if equal == "area" else m1
    f1, f2, kap = 1 + a ** 2 * R ** 2 - m1 / R ** 2, 1 + b ** 2 * R ** 2 - m2 / R ** 2, a - b
    s1 = sp.simplify((f1 - f2) / (2 * kap * R) + kap * R / 2)                   # +-sqrt(f1 + R'^2)
    s2 = sp.simplify(kap * R / 2 - (f1 - f2) / (2 * kap * R))
    mid = [sp.factor(sp.simplify(x.subs(R, r))) for x in (s1, s2)]
    ok = sp.simplify(mid[0] - r * (a - b) / 2) == 0 and sp.simplify(mid[1] - r * (a - b) / 2) == 0
    out = []
    for ell in ELLS:
        x = RH * (LP2 * ell) ** (1 / 3) / ell
        out += [0.75 * x ** 2, 1.5 * 0.25 * x ** 2 * bits_of_hole()]            # mass gap; most the faces can differ
    ok = ok and 1.1e-16 < out[0] < 1.3e-16 and 1.4e12 < out[1] < 1.6e12 and 3.5e6 < out[3] < 4.1e6
    return bool(ok), "midway both signs agree: %s; mass gap %.2e to %.2e; faces differ by at most %.1e to %.1e bits" % (
        ok, out[0], out[2], out[1], out[3])


def bits_of_hole():
    return 2 * math.pi ** 2 * RH ** 3 / (4 * math.log(2))


def t3(small=False):
    out = []
    for ell in ELLS:
        g5, d = GN * ell, ell
        kk = 4 * g5 / (3 * math.pi)                          # V = -kk m^2/d^2, closer than ell
        side = 2 * (1 / d ** 2 - 1 / (2 * d ** 2))           # each spread by d, across the line that joins them
        line = 1 / d ** 2 + 1 / (3 * d) ** 2 - 2 / (2 * d) ** 2
        x = 6 / d ** 2 if small else side
        out += [math.sqrt(HB / (kk * x)), line / side, 6 / d ** 2 / side]
    ok = (abs(out[1] - 0.6111) < 1e-3 and abs(out[2] - 6) < 1e-9 and 4.8e-17 < out[0] < 5.2e-17
          and 6e-15 < out[3] < 6.5e-15)
    return ok, "mass that shares one radian a second at d = ell: %.1e to %.1e kg; in a line %.2f of that rate" % (
        out[0], out[3], out[1])


def t4(neutrinos=0.3):
    rho = neutrinos * 7 / 8 * (4 / 11) ** (4 / 3) * 4.17e-14  # J/m^3, against light's
    out = []
    for ell in ELLS:
        x = 8 * math.pi * GN / (3 * CC ** 4) * rho * ell ** 2
        out.append(0.07 * x ** 0.75 / (4 * LP2 * ell * math.log(2)))
    short = [bits_of_hole() / o for o in out]
    # [item 730] that count is the heat's, and holds only in places larger than its waves.  In a ball the size of a body
    # it is energy times size: 8 pi^2/15 x energy density x R^4 / (hbar c) (birth_hole.py H8, common_middle.py M10)
    ball = 8 * math.pi ** 2 / 15 * rho * (3 * 0.07 / (4 * math.pi)) ** (4 / 3) / (HB * CC * math.log(2))
    return 1e20 < out[0] < 2e20 and 1.4e22 < out[1] < 2e22 and min(short) > 1e6 and 1e9 < ball < 1e11, \
        "in a body's volume, counted as heat: %.1e to %.1e bits, short of N = %.2e by %.0e to %.0e.  Since 730: that " \
        "count isn't allowed there, and energy times size gives %.1e" % (*out, bits_of_hole(), *short, ball)


def t5(power=1):
    out = []
    for ell in ELLS:
        x = RH * (LP2 * ell) ** (1 / 3) / ell
        out += [9 * math.pi / 8 * x ** power, 17.2 * x ** power]
    return 4e-8 < out[0] < 5e-8 and 3e-10 < out[3] < 4e-10, \
        "our own gravity alone: %.0e of N, or %.0e of the waves sent out (smallest ell); %.0e, %.0e (largest)" % (
            tuple(out))


def t6(dim=3):
    r, g = sp.symbols("r g", positive=True)                 # a hole with a three-dimensional face, five dimensions
    m, s, b = dim * sp.pi * r ** 2 / (8 * g), 2 * sp.pi ** 2 * r ** 3 / (4 * g), 2 * sp.pi * r
    first = sp.simplify(sp.diff(s, r) - b * sp.diff(m, r)) == 0
    cost, steady = sp.simplify((b * m - s) / s), sp.simplify(sp.diff(m, r) / sp.diff(1 / b, r)).is_positive
    ok = first and cost == sp.Rational(1, 2) and not steady
    return ok, "its cost is %s of the entropy, above nought; steady: %s" % (cost, bool(steady))


CHECKS = [("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4), ("T5", t5), ("T6", t6)]


def selftest():
    good = True
    for name, fn in CHECKS:
        ok, text = fn()
        good = good and bool(ok)
        print("%s %s  %s" % ("ok  " if ok else "FAIL", name, text))
    print("selftest: %s" % ("6 of 6" if good else "FAILED"))
    return good


def mutants():
    caught = [not t1(first_order=False)[0],                 # the field solved away: endless at V0 = 0
              not t1(power=1)[0],                           # the law in q and not its square: not flat
              not t2(equal="mass")[0],                      # equal masses: the wall isn't midway
              not t3(small=True)[0],                        # the small-spread formula used at full spread
              not t4(neutrinos=3000000.0)[0],               # far more dark radiation than the sky allows
              not t6(dim=2)[0]]                             # a mass that breaks the first law
    print("mutants caught: %d of %d" % (sum(caught), len(caught)))
    return all(caught)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
