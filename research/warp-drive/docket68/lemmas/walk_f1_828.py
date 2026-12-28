#!/usr/bin/env python3
"""walk_f1_828.py -- numbers at the joints of WALK-F1-828.md (item 828): the tube round the hole, walked from
position 1 on.

It works no new law. J2 to J6 run the functions of the record's own second reader (lemmas/check_turn_823.py: a light
thin plane with 676's lines round a still hole of the bulk) at places where the pages had not run them.
Units: c = radius of a hole that weighs E, light speed 1, s = half a plane's push.  Pairs: smallest; largest ell.
exact:     J1's ratios, J2's least distance of an empty tube
computed:  J2 to J6 (thin plane, ring that keeps its place, planes held far away)
estimate:  J7, J8, J9
READ:      lines of a README-wide tube 1.6e9 b; 6.2e7 b (LACK-769, OPEN-HOLDER-784); c, ell; bits 2.5e28 (702, 706); E;
           times as light (WIDTH-781); a time on the lines to check mine by (ONEWAY-772); stray law 0.8 c t/sqrt(n)
           (CHECK-OPEN2-784, 0.2);
           lives 4.5 min; 3 h, some 150 times longer off the planes (map; CORE-PIECES-792, P4: a recalled share)
assumed:   Einstein's law in the bulk; both signs of charge in balance; no rest mass on the lines
Closed here: how shares are found, sorted or read; coupled sides.
Run: --selftest, --mutants, or nothing for both.
"""
import math
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.environ.get("DOCKET68", os.path.dirname(HERE))
for p in (HERE, os.path.join(HERE, "lemmas"), os.path.join(TREE, "lemmas")):
    if os.path.exists(os.path.join(p, "check_turn_823.py")):
        sys.path.insert(0, p)
        break
import check_turn_823 as rec                                                      # noqa: E402

WIDE = rec.WIDE                                                    # waist in c, lines b: those that stand in the round
RING = (150, 100, 60)  # its ring weights, 1.5 to 4 waists out
HBAR, LIGHT = 1.054571817e-34, 299792458.0
C = (8.5e-18, 2.1e-16)                                                            # m
E = (1.5e19, 6.1e17)                                                              # J
BITS = 2.5e28
PER_B = (1.6e9, 6.2e7)                                                            # lines of a tube 1 c wide, for b = 1


def far(r0, b, m=0.0, hole=True, at=None):
    """distance of the planes far off; ring m between 1.5 and 4 times `at`"""
    at = at or r0
    return float(rec.gap(r0, b, hole, 80.0, (m, 1.5 * at, 4 * at) if m else None))


def j1(mut=False):
    """a wider tube takes more lines, so more poles on both planes"""
    q = [b * r0 ** (2 if not mut else 1) for r0, b in WIDE]
    more = [r0**2 for r0, _ in WIDE]
    n = [[k * x for x in q] for k in PER_B]
    ok = 3.1 < min(q) and max(q) < 3.8 and 5e9 < n[0][0] < 6e9 and 1.9e8 < n[1][0] < 2.4e8
    return ok, "waists 1.53, 1.6, 1.72 c take %.1f, %.1f, %.1f times the lines of a README-wide tube at the same b: " \
        "%.1e to %.1e; %.1e to %.1e poles on each plane" % (*more, min(n[0]), max(n[0]), min(n[1]), max(n[1]))


def j2(mut=False):
    """the tube that 784 opens is empty: with these lines and this distance it has no still shape"""
    rows = []
    for r0, b in WIDE:
        q = b * r0 * r0
        least = 2.6220576 * math.sqrt((2 if not mut else 1) * q)              # least of 2.622 sqrt(a^2 + Q^2/a^2)
        rows.append((float(rec.gap(r0, b)), least))
    a = 1.3
    same = abs(float(rec.gap(a, 1.1, False)) / (2.6220576 * a * math.sqrt(1 + 1.21)) - 1) < 1e-4
    return same and all(d < l for d, l in rows), "planes' distance with the hole of E in it, no ring; least distance " \
        "of an empty tube with as many lines: " + "; ".join("%.2f, %.2f c" % r for r in rows)


def j3(mut=False):
    """the ring is let go: at the distance where the ringed one rests nothing stands from 1.01 to 2.2 c"""
    from scipy.optimize import brentq
    out, ok = [], True
    for (r0, b), m in zip(WIDE, RING):
        q, d = b * r0 * r0, far(r0, b, m)
        xs = [1.01, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0, 2.2]
        near = [far(x, q / x / x, m if mut else 0.0, at=r0) for x in xs]
        ok = ok and max(near) < d
        hill = brentq(lambda x: far(x, q / x / x) - d, 2.5, 4.5, xtol=1e-3)
        ok = ok and 3.0 < hill < 3.8
        out.append("%.2f c against %.2f at the most (one shape more at %.1f c)" % (d, max(near), hill))
    return ok, "planes rest %s that a tube with a waist of 1.01 to 2.2 c can span without its ring; so it is drawn " \
        "thin and onto the hole, its lines there at b = %.1f to %.1f (they begin to snap at 2.9 to 4)" % (
            "; ".join(out), min(b * r * r for r, b in WIDE), max(b * r * r for r, b in WIDE))


def j4(mut=False):
    """how light the ring may be, the planes' distance and the lines kept"""
    from scipy.optimize import brentq
    out, ok = [], True
    for (r0, b), m in zip(WIDE, RING):
        q, d = b * r0 * r0, far(r0, b, m)
        f = lambda x, k: far(x, q / x / x, k * m, at=r0) - d
        k = 0.9 if not mut else 1.1
        x = brentq(lambda z: f(z, k), 1.36, 1.9, xtol=1e-3)
        g = rec.Shake(x, q / x / x, n=300, ring=(k * m, 1.5 * r0, 4 * r0)).grow(1)
        ok = ok and g > 0.02
        out.append("%.2f c, %.2f a clock" % (x, g))
    return ok, "a ring a tenth lighter: waist, and how fast it slides off sideways again: " + "; ".join(out)


def j5(mut=False):
    """light over the wide one by the lines' own law (the pages have it for the narrow one, which falls in a clock)"""
    rows = [[rec.light(r0, b, om, plain=mut) for om in (0.85, 1.03, 1.2)] for r0, b in WIDE]
    first = [[100 * x[0] for x in r] for r in rows]
    other = [(100 * r[1][1], 100 * r[1][2]) for r in rows]
    ok = all(x[1] > 99 and 92 < x[0] < 96 for x in first) and all(25 < a < 36 and 60 < b < 72 for a, b in other)
    return ok, "in 100 at the first go, colours 0.85, 1.03, 1.2, electric side along the lines: %s; other swing " \
        "at 1.03, as light + as shakes of the plane: %s" % ("; ".join("%.0f, %.0f, %.0f" % tuple(x) for x in first),
                                                "; ".join("%.0f + %.0f" % x for x in other))


def j6(mut=False):
    """one distance of the planes for all READMEs? the hole goes with the README, the distance doesn't"""
    got = []
    for m in (100, 3000):
        ring = (m if not mut else 100, 1.5 * 1.6, 4 * 1.6)
        s = rec.Shake(1.6, 1.25, n=300, ring=ring)
        w = 4 * math.pi * float((s.wt * s.A["m"]).sum())
        got.append((far(1.6, 1.25, ring[0]), w / (math.pi**2 * rec.LA[0]), w / (math.pi**2 * rec.LA[1]),
                    max(s.grow(l) for l in range(4))))
    ratio = (got[1][0] / got[0][0]) ** 3
    return ratio > 3 and max(g[3] for g in got) == 0, "rings of %.0e; %.0e up to %.0e; %.0e E on each plane hold it " \
        "with planes %.1f to %.1f c apart: one distance serves READMEs within %.1f times in bits" % (
            got[0][1], got[0][2], got[1][1], got[1][2], got[0][0], got[1][0], ratio)


def just_e(i, share=1.0):
    """seconds in which all bits run over on the collar's lines with `share` of E, rest mass left out"""
    n = PER_B[i] * 3.2
    return 3 * HBAR * (BITS * math.log(2)) ** 2 / (math.pi * n) / (share * E[i])


def j7(mut=False):
    """the write against what holds; and the mouth's stray with the hole's weight on it"""
    lines, clock = [just_e(0), just_e(1)], [c / LIGHT for c in C]
    n = [t / k for t, k in zip(lines, clock)]
    quanta = [e / (1.03 * HBAR * LIGHT / c) for e, c in zip(E, C)]
    stray = [0.8 * LIGHT * t / math.sqrt(q if not mut else q * q) / (1.6 * c) for t, q, c in zip(lines, quanta, C)]
    ok = n[0] > 1e19 and n[1] > 2e20 and stray[0] > 1e5
    return ok, "shortest write %.0e; %.0e s, %.0e; %.0e clocks, where the slide takes 9 to 15 and a ring let go 19; " \
        "quanta %.0e; %.0e; the mouth strays %.0e; %.0e waists in it, for the law doesn't ask what the mouth weighs" % (
            *lines, *n, *quanta, *stray)


def j8(mut=False):
    """how little energy the README's own stream may have on the lines (rest mass left out)"""
    out = []
    was = just_e(0) * 3.2 * PER_B[0] / 2.1e9  # ONEWAY-772: 0.94e-6 s with 2.1e9 lines
    for k, e in zip(PER_B, E):
        n = k * 3.2 * (1 if not mut else 1e-9)
        wt = 3 * HBAR * (BITS * math.log(2)) ** 2 / (math.pi * n)                # energy times time, all lanes alike
        out.append((wt / e, wt / 1e-3 / e, wt / 1.0 / e))
    ok = out[0][0] < 1e-6 and out[1][1] < 1 and abs(was / 0.94e-6 - 1) < 0.05
    return ok, "all bits with just E in %.0e; %.0e s; in a millisecond with %.0e; %.0e E; in a second %.0e; %.0e " \
        "E (more, for rest mass has to be paid far out)" % tuple(x for i in range(3) for x in (out[0][i], out[1][i]))


def j9(mut=False):
    """what the hole loses while the README runs by, off the planes"""
    life = [150 * t for t in ((4.5 * 60, 3 * 3600.0) if not mut else (1e-9, 1e-9))]
    light, lines = (33 * 60.0, 13 * 3600.0), (just_e(0), just_e(1))
    a, b = [100 * t / l for t, l in zip(light, life)], [t / l for t, l in zip(lines, life)]
    return max(a) < 10 and max(b) < 1e-6, "of its weight: README as light on one track %.0f; %.0f in 100 (some half " \
        "of it in width), on the lines %.0e; %.0e" % (*a, *b)


CHECKS = [j1, j2, j3, j4, j5, j6, j7, j8, j9]


def main():
    want = sys.argv[1:] or ["--selftest", "--mutants"]
    bad = 0
    if "--selftest" in want:
        for f in CHECKS:
            t = time.time()
            ok, say = f()
            bad += not ok
            print("%s  %-4s %4.1fs %s: %s" % (f.__name__, "ok" if ok else "BAD", time.time() - t, f.__doc__, say))
    if "--mutants" in want:
        for f in CHECKS:
            try:
                ok = f(True)[0]
            except Exception:
                ok = False
            bad += ok
            print("%s wrong version: %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
    print("all good" if not bad else "%d BAD" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
