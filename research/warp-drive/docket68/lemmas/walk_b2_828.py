#!/usr/bin/env python3
"""walk_b2_828.py: the few numbers that WALK-B2-828 needs at the joints between steps (item 828, walk B2).

COMPUTED here: J1 to J7.  READ from the record (docket68): E and r_h of a body's README (chainmap, the trip); ring, waist
and rest gap of the tube round the hole (CHECK-TURN-823, 2; TURN-823, 0.2); the pressed spot and the gaps it was run at
(OPEN-HOLDER-784, 1); a small hole's life on a plane, 7.9e27 clocks x (radius)^4 (CORE-792, lemmas/core_792.py); times of
a write (chainmap; INTACT-788, 2); 70 kg of theirs in a ball of 6 km (OPEN-SHARED-784, 2).
RECALLED: what stops hard light (1e3 kg/m2, generous) and neutrinos of 1 GeV (1e-42 m2 a nucleon); heat of a hole in five
dimensions, 1/(2 pi r); its catch for short waves, a ball of radius 2 r.  Pairs: smallest; largest l.
Use: --selftest (one line a check), --mutants (a wrong version of each check, all must fail).
"""
import math
import sys

C, HBAR, PI = 2.99792458e8, 1.054571817e-34, math.pi
E = (1.5e19, 6.1e17)             # J, READ
RH = (8.5e-18, 2.1e-16)          # m, READ
RING = ((5e-5, 9e-5), (1e-7, 1e-7))   # of E on each plane, READ
WAIST = (1.53, 1.72)             # in the hole's radii, READ
REST = (8.5, 9.7)                # planes' gap with the ring, in the hole's radii, READ
SHORT = (4e19, 9e20)             # clocks, shortest write (charge on the lines), READ
LONG = (2.2e28, 9.1e28)          # clocks, write with light, READ
ZETA5 = 1.0369277551


def near(a, b, t=0.1):
    return abs(a - b) <= t * abs(b)


def j1(mut=False):
    """the ring lies across the README's road: how thick is it, against what stops light and neutrinos"""
    col = [w[0] * e / C**2 / (4 * PI * (2.75 * 1.6 * r)**2) for w, e, r in zip(RING, E, RH)]
    stop, nu = 1e3, 1.67e-27 / 1e-42
    if mut:
        col = [c * 1e-30 for c in col]
    return min(col) / stop > 1e18 and min(col) / nu > 1e6, \
        "ring %.0e; %.0e kg/m2: %.0e; %.0e times what stops hard light, %.0e; %.0e times what stops neutrinos" % (
            *col, *(c / stop for c in col), *(c / nu for c in col))


def j2(mut=False):
    """the same ring as twelve small holes: how long they last, against the shortest write"""
    out = []
    for w, s in zip(RING, SHORT):
        r2 = w[1] / 12 if not mut else 1.0
        out.append(7.9e27 * r2**2 / s)
    return max(out) < 0.05, "twelve holes on a plane last %.0e; %.0e of the shortest write" % tuple(out)


def j3(mut=False):
    """the hole of E off both planes: its glow into the bulk alone (gravity's five ways), counted at the most"""
    t = 1 / (2 * PI) if not mut else 1 / (4 * PI)
    dens = 5 * (2 * PI**2 / (2 * PI)**4) * 24 * ZETA5 * t**5
    p = (4 * PI / 3) * 2**3 * dens                               # hbar c^2 / r^2
    life = [e * r / (2 * p * HBAR * C) for e, r in zip(E, RH)]     # clocks
    lost = [1 - math.sqrt(max(0.0, 1 - x / life[0])) for x in LONG]
    ok = near(p, 5.4e-3) and life[0] > 3 * LONG[1] and near(lost[0], 0.03, 0.2) and near(lost[1], 0.13, 0.2)
    return ok, "it lasts %.1e; %.1e clocks at the least; in a write with light it loses at most %.0f to %.0f in 100" % (
        *life, 100 * lost[0], 100 * lost[1])


def j4(mut=False):
    """the hole against the spot that has to be pressed for the opening (both in the tube's width)"""
    size = [1 / w for w in reversed(WAIST)] if not mut else [0.1, 0.2]
    return size[0] > 0.7 * 0.8 and size[1] < 0.7, \
        "the hole is %.2f to %.2f of the tube's width; the spot to be pressed is 0.7" % tuple(size)


def j5(mut=False):
    """the rest gap with the hole, in waists, against the gaps at which the opening was run"""
    g = [a / b for a, b in zip(REST, WAIST)] if not mut else list(REST)
    return all(4.6 <= x <= 5.7 for x in g), "rest gap %.2f to %.2f waists; the opening was run at 4.6 to 5.7" % tuple(g)


def j6(mut=False):
    """gathering 70 kg from a ball of 6 km while the README lands"""
    ts = {"lines, smallest": 1.1e-6, "lines, largest": 6e-4, "light, 10 min": 600.0, "light, 13 h": 46800.0}
    v = {k: 6000 / t for k, t in ts.items()}
    if mut:
        v = {k: 1.0 for k in v}
    kin = 0.5 * 70 * v["light, 10 min"]**2
    return v["lines, smallest"] > C and v["lines, largest"] < C / 10 and kin < 1e4, \
        "speeds asked: %.0e, %.0e, %.0e, %.0e m/s; %.1f kJ in ten minutes" % (*v.values(), kin / 1e3)


def j7(mut=False):
    """how much energy is under way: hole and README, against one E"""
    light = 1 + 1 + 2 * RING[0][1]
    lines = [1 + x for x in ((1e-3, 0.7) if not mut else (1, 1))]     # README as charge on lines in 1 ms, READ
    slow = [1 + x for x in (2e-5, 2e-3)]                               # in 1 s, READ
    return near(light, 2, 0.01) and max(slow) < 1.01 and lines[0] < 1.01, \
        "README as light: %.4f E in all; as charge on lines %.3f; %.1f E in 1 ms, %.5f; %.3f E in 1 s" % (
            light, *lines, *slow)


ALL = (j1, j2, j3, j4, j5, j6, j7)

if __name__ == "__main__":
    mutants = "--mutants" in sys.argv
    good = 0
    for f in ALL:
        ok, line = f(mutants)
        good += (not ok) if mutants else ok
        print(("caught " if not ok else "MISSED ") + f.__name__ if mutants else
              ("ok   " if ok else "FAIL ") + f.__name__ + ": " + line)
    print("%d of %d" % (good, len(ALL)))
    sys.exit(good != len(ALL))
