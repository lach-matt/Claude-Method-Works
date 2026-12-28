#!/usr/bin/env python3
"""WALK-B1-828 (item 828): the numbers at the joints of the chain, walked backward, in one shape only: our plane as a tube
round one hole of the bulk that weighs E (769, 789, 792, 823).  Own code, plain arithmetic; stdlib only.

READ (pairs: smallest and largest ell):
  c = r_h of a hole of weight E: 8.5e-18, 2.1e-16 m; E = 1.5e19, 6.1e17 J (the map; BUILD-720)
  the wide tube: waist 1.531, 1.6, 1.72 c with lines b = 1.4, 1.25, 1.25; planes then rest 9.7, 8.8, 8.5 c apart with a
    ring of 5e-5 to 9e-5; 8e-8 to 1e-7 E; off sideways e-fold in 9 to 15 clocks (CHECK-TURN-823, c6, c9; its code)
  the opening of 784: a spot 0.7 widths wide, no hole; ring that holds 7.3e-4; 2.9e-5 E (OPEN-HOLDER-784, 1);
    a tube without a hole stands and shuts at rest gaps of 5.3 to 5.95 widths (CENTER-784, 3)
  lines 1.4e9; 5.4e7 x b for a tube one r_h wide (LACK-769, 2)
  a hole's life 7.9e27 clocks at c = r_h, glowing on one plane; about 150 times that off the planes, a recalled share
    (CORE-PIECES-792, 2: 3e4 against 200)
  writes: charge on the lines 1e-6; 6e-4 to 9e-4 s (ONEWAY-772, 2); light 10 min; 18.4 h (CASE-795, COMPARE-800);
    light past the hill in one go 35 h; 36 days (INTACT-788, 3)
  a centring hole works from 0.07; 0.013 to 0.25 widths (CORE-792, 4.2)
assumed: the hole keeps its radius while the tube stands; the count of lines goes as b x width^2 (exact at one push)
computed: J1 to J8.  Run: --selftest, --mutants
"""
import sys

LIGHT = 299792458.0
C = (8.5e-18, 2.1e-16)
E = (1.5e19, 6.1e17)
WIDE = ((1.531, 1.4), (1.6, 1.25), (1.72, 1.25))
REST = (9.68, 8.83, 8.53)                                      # c, with the ring; the record's own code, run by us
LONE = (6.22, 6.13, 6.69)                                      # c, without it
WINDOW = {1.25: (5.3, 5.95), 1.4: (5.6, 6.8)}                  # widths, ring at 4.2 widths (CENTER-784, 3)
MUT = set()


def j1():
    """the planes pressed over 0.7 widths with the hole already there: how wide a rim is left outside its face"""
    spot = 0.7 if "bare_spot" not in MUT else 0.45
    rim = [spot * w - 1 for w, _ in WIDE]                 # in c; the hole's radius is 1
    fill = [1 / w for w, _ in WIDE]
    return (0.05 < min(rim) and max(rim) < 0.22 and 0.57 < min(fill) and max(fill) < 0.66,
            "hole fills %.2f to %.2f of the waist; the spot reaches only %.2f to %.2f c past its face"
            % (min(fill), max(fill), min(rim), max(rim)))


def j2():
    """the rest gap with a near ring, counted in the tube's own widths, beside the windows of a tube without a hole"""
    g = [gap / (w if "in_c" not in MUT else 1) for (w, _), gap in zip(WIDE, REST)]
    lone = [gap / w for (w, _), gap in zip(WIDE, LONE)]
    fits = [WINDOW[b][0] <= x <= WINDOW[b][1] for (_, b), x in zip(WIDE, g)]
    return fits == [True, True, False] and 4.9 < g[2] < 5.3 and 3.8 < min(lone) and max(lone) < 4.1, (
        "planes rest %.1f, %.1f, %.1f widths apart: the first two shut by themselves once let go, the third may stay "
        "open.  Without a ring %.1f to %.1f" % (*g, min(lone), max(lone)))


def j3():
    """how many lines the wide tube takes"""
    p = 1 if "by_width" in MUT else 2
    n = [[n0 * b * w**p for w, b in WIDE] for n0 in (1.4e9, 5.4e7)]
    ok = 4.4e9 < min(n[0]) and max(n[0]) < 5.3e9 and 1.7e8 < min(n[1]) and max(n[1]) < 2.1e8
    return ok, "%.1e to %.1e; %.1e to %.1e lines on each plane" % (min(n[0]), max(n[0]), min(n[1]), max(n[1]))


def j4():
    """does the hole outlast the write, by what the README is written in"""
    clock = [c / LIGHT for c in C]
    near = [7.9e27 * t for t in clock]
    off = [x * (150 if "no_share" not in MUT else 1) for x in near]
    charge, light, hill = (1e-6, 9e-4), (600.0, 18.4 * 3600), (35 * 3600.0, 36 * 86400.0)
    ok = (all(n / w > 1e6 for n, w in zip(near, charge)) and all(n < w for n, w in zip(near, light))
          and all(o > w for o, w in zip(off, light)) and all(o < w for o, w in zip(off, hill)))
    return ok, ("life at a plane %.0f s; %.1f h, off the planes %.0f h; %.0f days; charge needs 1e-6; 9e-4 s, light "
                "10 min; 18 h, light past the hill 35 h; 36 days"
                % (near[0], near[1] / 3600, off[0] / 3600, off[1] / 86400))


def j5():
    """how long the README is once it is out"""
    v = LIGHT if "slow" not in MUT else LIGHT / 100
    q = [v * 1e-6, v * 9e-4, v * 600, v * 18.4 * 3600]
    return 290 < q[0] < 310 and 2.6e5 < q[1] < 2.8e5 and 1.7e11 < q[2] < 2e11 and 1.9e13 < q[3] < 2.1e13, \
        "charge %.0f m; %.0f km; light %.1e; %.1e m" % (q[0], q[1] / 1e3, q[2], q[3])


def j6():
    """what the hole weighs, beside what centring asks of it, and the bill of both"""
    ask = [(0.07**2, 0.25**2), (0.013**2, 0.25**2)]
    two = [e * (2 if "one_e" not in MUT else 1) for e in E]
    ok = ask[0][0] > 4e-3 and ask[1][0] > 1.6e-4 and ask[0][1] < 0.07
    ok = ok and 2.9e19 < two[0] < 3.1e19 and 1.2e18 < two[1] < 1.3e18
    return ok, "centring asks %.1e to %.2f; %.1e to %.2f E, and not 1 E.  Hole and README: %.1e; %.1e J" % (
        *ask[0], *ask[1], *two)


def j7():
    """how often the slide would e-fold in one write, by both writes"""
    w = [1e-6 * LIGHT / C[0], 6e-4 * LIGHT / C[1], 600 * LIGHT / C[0], 18.4 * 3600 * LIGHT / C[1]]
    if "one_write" in MUT:
        w[2:] = w[:2]
    ok = 3e19 < w[0] < 4e19 and 8e20 < w[1] < 9e20 and w[2] / w[0] > 1e8 and w[3] / w[1] > 1e7
    return ok, "a write is %.0e; %.0e clocks as charge, %.0e; %.0e as light; a slide e-folds in 9 to 15" % tuple(w)


def j8():
    """the pace of clocks on the wide waist: one track without rest mass keeps its colour, and is bluer only there"""
    r = [(1 - (1 / w) ** (2 if "four_dim" not in MUT else 1)) ** 0.5 for w, _ in WIDE]
    return 0.755 < min(r) < 0.76 and 0.81 < max(r) < 0.816, (
        "clocks there run at %.2f to %.2f, so %.2f to %.2f times as blue" % (min(r), max(r), 1 / max(r), 1 / min(r)))


CHECKS = [(j1, "bare_spot"), (j2, "in_c"), (j3, "by_width"), (j4, "no_share"), (j5, "slow"), (j6, "one_e"),
          (j7, "one_write"), (j8, "four_dim")]


def main():
    args = sys.argv[1:] or ["--selftest", "--mutants"]
    bad = 0
    if "--selftest" in args:
        for f, _ in CHECKS:
            ok, say = f()
            bad += not ok
            print("J%s %s %s: %s" % (f.__name__[1], "ok " if ok else "BAD", f.__doc__, say))
    if "--mutants" in args:
        for f, m in CHECKS:
            MUT.add(m)
            ok, _ = f()
            MUT.clear()
            bad += ok
            print("mutant %-10s %s" % (m, "MISSED" if ok else "caught"))
    print("all good" if not bad else "%d wrong" % bad)
    return bad != 0


if __name__ == "__main__":
    sys.exit(main())
