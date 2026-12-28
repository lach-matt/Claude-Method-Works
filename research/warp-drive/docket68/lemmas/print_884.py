#!/usr/bin/env python3
"""Sums that test what outside art says of the neutrino's other hand (item 884, print).

p1 to p11. Run plain for the numbers, --selftest for the checks, --mutants for the broken copies.
Pairs: smallest; largest l (0.667 nm; 10.607 um). Units: eV, GeV, s as named. Estimates are called so in the page.
"""
import math
import sys
from fractions import Fraction as F

import mpmath as mp

MUT = None
HBC = 1.97327e-7            # eV m
HBAR = 6.58212e-16          # eV s
ELL = (0.667e-9, 10.607e-6)
MP = 2.4353e18              # GeV, reduced
MN = 0.93957                # GeV
V = 174.1                   # GeV
GF = 1.16638e-5             # GeV^-2
M3, M2 = 0.0503, 0.00866    # eV, normal order, first nought
GYR = 3.156e16              # s


def mut(name):
    return MUT == name


def halve(f, lo, hi, n=80):
    """f false at lo, true at hi; by halves of the logarithm"""
    for _ in range(n):
        mid = math.sqrt(lo * hi)
        lo, hi = (lo, mid) if f(mid) else (mid, hi)
    return hi


def solve(rows):
    n = len(rows)
    a = [r[:] for r in rows]
    for i in range(n):
        p = next(r for r in range(i, n) if a[r][i] != 0)
        a[i], a[p] = a[p], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for r in range(n):
            if r != i and a[r][i] != 0:
                a[r] = [x - a[r][i] * y for x, y in zip(a[r], a[i])]
    return [r[-1] for r in a]


def p1():
    """the hot rule with the hands left out: q, u, d, l, e, h potentials; 3 families, 1 doublet; exact"""
    z, o = F(0), F(1)
    g = 3
    # charge: hypercharge nought over all; hot rule 9q + 3l = 0; ties: h = u - q = q - d = l - e
    rows = [[o, z, z, F(1, 3), z, z, z],                               # q = -l/3
            [o, -o, z, z, z, o, z], [o, z, -o, z, z, -o, z], [z, z, z, o, -o, -o, z],
            # per family: q 6*1/6, u 3*2/3, d 3*-1/3, l 2*-1/2, e -1; h 2 states of 1/2, each counting twice
            [F(g), F(2 * g), F(-g), F(-g), F(-g), F(2), z],
            [z, z, z, o, z, z, o]]                                     # l = 1 sets the size
    q, u, d, l, e, h = solve(rows)
    b = g * (2 * q + u + d)
    lep = g * (2 * l + e)
    ratio = b / (b - lep)
    if mut("p1"):
        ratio = F(1, 3)
    hands = 1 / ratio                       # hands over for each heavy, the whole count nought
    seen = 1 - hands
    nb = 2.5e-7                             # heavies in 1 cm^3 today
    sea = 6 * 56 * 10.75 / 106.75           # three full seas, both signs, in 1 cm^3
    ok = ratio == F(28, 79) and hands == F(79, 28) and seen == F(-51, 28)
    return ok, ("heavies are %s of the hands' surplus; for each heavy %.2f hands over, seen lights %.2f; "
                "%.0e a cm^3; of three full seas (%.0f a cm^3) one in %.0e"
                % (ratio, hands, float(seen), nb * float(hands), sea, sea / (nb * float(hands))))


def p2():
    one = (10.75 / 106.75) ** (4 / 3)
    if mut("p2"):
        one *= 2
    cap = 0.107
    ok = abs(one - 0.047) < 0.0005 and 2 * one < cap < 3 * one
    return ok, ("a full sea of one hand %.3f kinds, three %.3f, against 0.107: two pass, three don't; three lie %.1f sd "
                "above 2.990 +- 0.070; they pass only if let go above g = %.0f"
                % (one, 3 * one, (3.044 + 3 * one - 2.990) / 0.070, 10.75 * (3 / cap) ** 0.75))


def m5(ell):
    return (MP ** 2 * (HBC * 1e-9) / ell) ** (1 / 3)      # GeV, one side counted as in the record


def p3():
    """a heavy hand that breaks the count: m = y^2 v^2 / M5, so y tells l"""
    y = [math.sqrt(M3 * 1e-9 * m5(e)) / V for e in ELL]
    if mut("p3"):
        y = [a ** 2 for a in y]
    read = [2e-3 * (HBC / e) ** (1 / 6) for e in ELL]      # 2609.10668, eq. 52, foot, with 1/R read as 1/l
    slope = math.log(y[0] / y[1]) / math.log(ELL[1] / ELL[0])
    ok = abs(slope - 1 / 6) < 1e-9 and all(0.5 < a / b < 1.5 for a, b in zip(y, read))
    return ok, ("M5 %.2g; %.2g GeV; tie for 0.05 eV %.1e; %.1e (print's own rule %.1e; %.1e); l goes as 1/tie^6; "
                "over the whole window the tie moves by %.1f"
                % (*[m5(e) for e in ELL], *y, *read, y[0] / y[1]))


def strength(g):
    return 2 * g * g * MP ** 2 / MN ** 2                   # of gravity, neutron on neutron


def p4():
    cap = strength(1.07e-25)
    if mut("p4"):
        cap *= 100
    g4 = [1 / math.sqrt(m5(e) * e / (HBC * 1e-9)) for e in ELL]
    nat = [strength(g) for g in g4]
    floor = [(m * 1e-9 / MN) ** 2 for m in (M3, M2, 1e-3)]
    ok = abs(cap / 1.57e-13 - 1) < 0.03 and 1e20 < nat[0] < 1e21 and 1e-21 < floor[0] < 1e-20
    return ok, ("limit 1.07e-25 is %.2g of gravity; natural in the bulk g = %.1e; %.1e, so %.0e; %.0e of gravity, too "
                "strong by %.0e; %.0e; floor if gravity has to be weakest: %.1e, %.1e, %.1e of gravity for a lightest "
                "charge of 0.05, 0.009, 0.001 eV; between floor and limit %.0e"
                % (cap, *g4, *nat, *[n / cap for n in nat], *floor, cap / floor[0]))


def life(m, ell, a):
    """seconds at rest till a neutrino of weight m (eV) is off into the endless depth; hand's rest energy (a+1/2)/l"""
    x = mp.mpf(m * ell / HBC)
    h2 = mp.besselj(a, x) ** 2 + mp.bessely(a, x) ** 2
    if mut("p5"):
        h2 = mp.sqrt(h2)
    return float(mp.pi * a * h2 * HBAR / m)


def life_direct(m, ell, a):
    """the same from the pole itself: p^2 = s p H_{a+1}(p l)/H_a(p l)"""
    x = mp.mpf(m * ell / HBC)
    r = mp.hankel1(a + 1, x) / mp.hankel1(a, x)
    return float(HBAR / m / abs(mp.im(r) / mp.re(r)))


def share(m2, ell, a):
    return m2 * (ell / HBC) ** 2 / (4 * a * (a - 1))       # of the state, out in the depth


STAR = 0.303 * 7.5e-5 + 0.0222 * 2.53e-3                    # eV^2, electron's kind
CAP = (0.5e-5) ** 2 / 2                                     # READ in the record: hep-ph/0209063, p. 19


def p5():
    """Sun, star, and the life that would hide the relic neutrinos' weight (0.01 to 1 Gyr)"""
    sun = halve(lambda a: life(M2, ELL[1], a) / M2 > 1.04e-3, 0.6, 40)
    star = [halve(lambda a, e=e: share(STAR, e, a) < CAP, 1.0001, 1e6) for e in ELL]
    same = max(abs(life(M3, ELL[0], a) / life_direct(M3, ELL[0], a) - 1) for a in (1.0, 3.0, 4.8))
    old = life(M3, ELL[0], star[0]) / GYR
    want = [[halve(lambda a, e=e, t=t: life(M3, e, a) > t * GYR, 0.6, 200) for t in (0.01, 1)] for e in ELL]
    miss = [[share(STAR, e, a) / CAP for a in w] for e, w in zip(ELL, want)]
    ev = lambda a, e: (a + 0.5) * HBC / e                   # noqa: E731
    ok = (same < 1e-3 and abs(ev(sun, ELL[1]) / 0.09 - 1) < 0.1 and 1200 < ev(star[1], ELL[1]) < 1300
          and old > 1e6 and 1.5 < miss[0][1] < 4)
    return ok, ("Sun, largest l: rest energy over %.2f eV; star: over %.2f; %.2f keV; so held, the heaviest neutrino "
                "stays %.0e Gyr at the smallest l; to be gone in 0.01 to 1 Gyr the hand has %.2f to %.2f keV; %.2f to "
                "%.2f eV, which puts %.1f to %.1f; %.0e times too much into the star's loss"
                % (ev(sun, ELL[1]), ev(star[0], ELL[0]) / 1e3, ev(star[1], ELL[1]) / 1e3, old,
                   ev(want[0][0], ELL[0]) / 1e3, ev(want[0][1], ELL[0]) / 1e3, ev(want[1][0], ELL[1]),
                   ev(want[1][1], ELL[1]), miss[0][0], miss[0][1], miss[1][1]))


def gstar(t):
    return 10.75 if t < 0.1 else 61.75 if t < 1 else 86.25 if t < 80 else 106.75


def poured(theta2, top, steps=400):
    """kinds of extra heat that our plane pours into the depth, by the rate of 2610.15209 (eqs. 7, 9, 21); estimate"""
    lo, s = 1e-3, 0.0
    dl = math.log(top / lo) / steps
    for i in range(steps):
        t = lo * math.exp((i + 0.5) * dl)
        mc = math.sqrt(2 * 3 * t * 10e-9 * 3 * t * t ** 4)  # GeV: lighter modes are shut by the heat
        s += 9 * theta2(mc, t) * GF ** 2 * MP * t ** 3 / math.sqrt(gstar(t)) * dl * (10.75 / gstar(t)) ** (4 / 3)
    return s


def p6():
    """the scare of the bulk's neutrinos, for a hand that keeps the count and one that breaks it, in an endless depth"""
    big = 1.3e-6                                            # GeV, the hand's rest energy
    sum2 = (M3 ** 2 + M2 ** 2) * 1e-18

    def kept(mc, t):                                        # (2/pi) k^2/(k^2+M^2)^2 per state, times m^2/2M
        tail = lambda k: (math.atan2(big, k) / big + k / (k * k + big * big)) / 2      # noqa: E731
        return sum2 / (2 * big) * 2 / math.pi * max(0.0, tail(mc) - tail(max(t, mc)))

    def broken(mc, t):                                      # m_nu/M in all, (2/pi) m_nu/(k^2+M^2)
        a = lambda k: math.atan2(k, big) / big              # noqa: E731
        return (M3 + M2) * 1e-9 * 2 / math.pi * max(0.0, a(max(t, mc)) - a(mc))

    whole = sum2 / (2 * big) * 2 / math.pi * (math.pi / 2 / big) / 2
    k, b = poured(kept, 100.0), poured(broken, 100.0)
    if mut("p6"):
        k *= 1e4
    ok = abs(whole / (sum2 / (4 * big ** 2)) - 1) < 1e-9 and 1e-6 < k < 1e-2 and b > 0.107
    return ok, ("hand of 1.3 keV, start of 100 GeV: count kept %.0e kinds, count broken %.0e (over 0.107: too much)"
                % (k, b))


def p7():
    """does the depth drink up our matter's count while the hot rule runs? rate against swelling, estimate"""
    ratio = lambda big: (M3 * 1e-9) ** 2 * MP / (math.pi * big * V ** 2)                # noqa: E731
    edge = (M3 * 1e-9) ** 2 * MP / (math.pi * V ** 2) * 1e9                             # eV
    if mut("p7"):
        edge *= 1e4
    loose = [1.5 * HBC / e for e in ELL]
    r = [ratio(b * 1e-9) for b in loose]
    ok = 30 < edge < 200 and ratio(1.3e-6) < 0.1 and r[0] < 1 < r[1]
    return ok, ("rate over swelling: hand of 1.3 keV %.2f at any heat; safe from %.0f eV up; as loose as gravity %.2f; "
                "%.0e" % (ratio(1.3e-6), edge, *r))


def p8():
    """three hands' shares of the count: sums of the charges and of their cubes must both be -3 (exact)"""
    found = {}
    for d in range(1, 9):
        for a in range(-40 * d, 40 * d + 1):
            for b in range(a, 40 * d + 1):
                c = -3 * d - a - b
                if c >= b and a ** 3 + b ** 3 + c ** 3 == -3 * d ** 3:
                    found.setdefault(tuple(sorted((F(a, d), F(b, d), F(c, d)))), d)
    whole = sorted(k for k in found if all(x.denominator == 1 for x in k))
    half = sorted(k for k, d in found.items() if d == 2)
    if mut("p8"):
        whole = whole[:1]
    ok = whole == [(F(-4), F(-4), F(5)), (F(-1), F(-1), F(-1))] and not half
    other = [k for k in found if k not in whole]
    return ok, ("in whole steps up to 40: %s; in halves none; in finer steps (to eighths) %d more, first %s"
                % ([tuple(map(str, k)) for k in whole], len(other), tuple(map(str, other[0])) if other else "none"))


def p9():
    """a(n): our charge and half of (electron's kind less tau's); a hand has its partner's charge, else no weight"""
    kinds = {"electron": 1, "muon": 0, "tau": -1}
    ch = {k: (F(-1) + F(n, 2), F(n, 2)) for k, n in kinds.items()}
    if mut("p9"):
        ch["electron"] = (F(-1), F(0))
    free = [k for k, (_, nu) in ch.items() if nu == 0]
    ok = ch["electron"] == (F(-1, 2), F(1, 2)) and ch["tau"][1] == F(-1, 2) and free == ["muon"]
    return ok, "there: electron %s, its neutrino and hand %s; tau %s, its %s; uncharged hand: only %s's" % (
        *ch["electron"], *ch["tau"], ", ".join(free))


def p10():
    """units over for each 1e10 grains of old light, as in MISSING-882: heavies 6, neutrons 0.7"""
    hot = 6.0 * 79 / 28
    per = math.pi ** 2 / (12 * 1.2020569) * 4 / 11          # neutrinos over a grain, for each unit of xi and kind
    most = 3 * per * (0.006 + 0.011) * 1e10                 # 2606.28135, table 3, 95%
    if mut("p10"):
        most *= 1e3
    ok = abs(hot - 16.93) < 0.05 and abs(per - 0.249) < 0.001 and 1e8 < most < 2e8
    return ok, ("the hands' share if made at home by the hot rule: -%.1f units; seen neutrinos may be over by %.1e "
                "units, %.0e times the 0.7 asked for, %.0e times 16.9" % (hot, most, most / 0.7, most / hot))


def p11():
    """the fermions of 633 (rest energy in 1/l, with their own l in um) beside the star's mark for our hand"""
    w = [abs(m) * HBC / (e * 1e-6) for m, e in ((1.6726, 21.5), (-0.6726, 25.1), (1.9577, 29.0), (-0.9577, 29.2))]
    if mut("p11"):
        w = [x * 1e5 for x in w]
    ok = max(w) < 0.02 and 1260 / max(w) > 5e4
    return ok, "633's fermions weigh %.1f to %.1f meV; our hand has to be %.0e times heavier at least" % (
        min(w) * 1e3, max(w) * 1e3, 1260 / max(w))


CHECKS = [("p%d" % i, globals()["p%d" % i]) for i in range(1, 12)]


def run():
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("[%s] %s %s" % ("ok" if ok else "FAIL", name, text))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    hit = 0
    for name, f in CHECKS:
        MUT = name
        try:
            ok = f()[0]
        except Exception:
            ok = False
        MUT = None
        hit += not ok
        print("  %s %s" % (name, "caught" if not ok else "MISSED"))
    print("mutants: %d/%d caught" % (hit, len(CHECKS)))
    return hit == len(CHECKS)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if run() else 1)
