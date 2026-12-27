#!/usr/bin/env python3
"""core_pieces_792.py -- the closed piece that the opening leaves in the tube's middle (item 792).  CORE-PIECES-792.md.

Own code; the neck's shape is taken from core_792.py beside it.  Units: a = c = 1, s = 1 half a plane's push; a weight m
in E is m pi^2 l/a in s a^3; a clock is a/c.  Pairs: smallest and largest l.
  exact:    P2 (a flat fold; how the lines' energy goes with size), P3 (a fall under a 1/r^2 height).
  computed: P1's sheet, P5, P6.      estimate: P3's use for the piece, P4, P6's centring.
  READ:     the spot 0.7 a, 4.8e-4 and 1.9e-5 E pressing on each plane (OPEN-HOLDER-784 H6); poles 1.4 to 2.0e9, 5.4 to
            7.6e7, of 454 and 410 TeV (WEIGHT-677); a hole's life 7.9e27 m^2 clocks; writes; e-folds 970, 4800, 510,
            2600 (CHECK-CENTER-784 K11); loose rings miss 0.40 s a at 4.2 a (CENTER-784).
  recalled: in five dimensions 6 in 1,000 of a small hole's glow is gravity's own.
  assumed:  what is pressed flat parts off whole and round.
Run: python3 core_pieces_792.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp
from scipy.integrate import quad

import core_792 as co

PI, LA = math.pi, co.LA
R0, B = 0.7, 1.25
PRESS = (2 * 4.8e-4, 2 * 1.9e-5)                                     # both planes' pressing weight, E
SHORT, LONG = co.WR, (2.2e28, 9.3e28)                                # clocks


def sheet(R, P, law=676):
    """energy of two flat round pieces, radius R, P lines from poles spread evenly on each"""
    f = (lambda r: math.sqrt(1 + (P * r / R**3) ** 2)) if law == 676 else (lambda r: 1 + (P * r / R**3) ** 2 / 2)
    return 2 * 4 * PI * quad(lambda r: r * r * f(r), 0, R)[0]


def p1(mut=False):
    e = sheet(R0, B)
    bare = [e / (PI**2 * v) for v in LA]
    unit = (4.14e27 * 23.2, 4.14e27 * 0.92)                          # E in GeV
    poles = [2 * n * m / u for n, m, u in zip((1.7e9, 6.5e7), (4.54e5, 4.10e5), unit)]
    size = [[math.sqrt(v) for v in w] for w in (PRESS if not mut else (1, 1), bare)]
    ok = all(b < 1e-4 * p for b, p in zip(bare, PRESS)) and max(poles) < 1e-4 * bare[0]
    ok = ok and 0.02 < size[0][0] < 0.04
    return ok, (
        "1e-3, 4e-5 E is what pressed, %.1e, %.1e; the sheets with their lines weigh %.1f s a^3 = %.0e, %.0e E, the "
        "poles %.0e, %.0e. As holes: %.3f, %.4f a with the weight, %.0e, %.0e a without"
        % (*PRESS, e, *bare, *poles, *size[0], *size[1])
    )


def p2(mut=False):
    """nothing in the bare piece stops it"""
    law = 676 if not mut else 0
    x = np.geomspace(1e-3, 1, 60)
    E = np.array([sheet(R0 * v, B, law) for v in x])
    plain = np.array([sheet(R0 * v, B, 0) for v in x])
    ball = (2 * sheet(R0, 0) / 2 / (2 * PI**2)) ** (1 / 3)           # a round piece of the same sheet
    t = ball * quad(lambda u: 1 / math.sqrt(1 - u**6), 0, 1)[0]
    ok = bool(np.all(np.diff(E) > 0)) and not np.all(np.diff(plain) > 0)
    return ok, (
        "flat, its fold runs in at light's pace: %.1f clocks; round, %.2f. By 676's law the energy only falls as it "
        "shrinks (as the size, when small), so lines don't stop it; the plain law would, at %.2f a"
        % (R0, t, R0 * x[plain.argmin()])
    )


def p3(mut=False):
    """with the weight in it"""
    r0, m, t = sp.symbols("r0 m t", positive=True)
    r = sp.sqrt(r0**2 - m * t**2 / r0**2)
    law = sp.simplify(sp.diff(r, t, 2) + m / r ** (3 if not mut else 2)) == 0
    fall = [R0**2 / math.sqrt(m) for m in PRESS]
    pace = [math.sqrt(m) / R0 for m in PRESS]
    F = (sheet(R0 * 1.001, B) - sheet(R0 * 0.999, B)) / (0.002 * R0)
    pull = [math.sqrt(2 * m * PI**2 * v * R0 / F) for m, v in zip(PRESS, LA)]
    return law and 10 < fall[0] < 20 and all(f < p for f, p in zip(fall, pull)), (
        "its own weight draws it in within %.0f, %.0f clocks (half as hard on a shell: %.0f, %.0f), its sheet alone "
        "in %.0f, %.0f. Circling goes with the same power, so it falls all the way if it is slower sideways than %.3f, "
        "%.4f of light; it must shrink %.0f, %.0f times to be a hole"
        % (*fall, *(f * math.sqrt(2) for f in fall), *pull, *pace, *(R0 / math.sqrt(m) for m in PRESS))
    )


def p4(mut=False):
    """the glow"""
    life = [7.9e27 * m * m * (1 if not mut else 1e6) for m in PRESS]
    q = [v / w for v, w in zip(life, SHORT)]
    u = [v / w for v, w in zip(life, LONG)]
    k = 1 / 0.006
    ok = q[0] > 1 > q[1] and max(u) * k < 1e-3
    return ok, (
        "glowing as on a plane it lasts %.0e, %.0e clocks: %.0f, %.3f shortest writes, %.0e, %.0e long ones. Off the "
        "planes only gravity's waves carry it off, some %.0f times slower: %.0e, %.0f shortest; %.0e, %.0e long"
        % (*life, *q, *u, k, *(v * k for v in q), *(v * k for v in u))
    )


def neck(p, q, D, n=1500):
    L = co.fit(B, co.Load("dead", p, q), D)
    X, h, r, z, Q = co.back(B, L, n)
    w = r * r * L.n(r)[0] * 2 * X * h
    k = w > 0
    return r[k], z[k], w[k] / w[k].sum(), L.A


def p5(mut=False):
    """how fast it slips off, by the ring's draw"""
    out = []
    for (p, q, D), m in (((2.0, 6.4, 5.6), (3.5e-3, 1.4e-4)), ((1.05, 2.5, 4.45), (7.3e-4, 2.9e-5))):
        r, z, w, _ = neck(p, q, D)
        y = 1 / (r * r + z * z)
        side = 2 * float((w * (y**2 - 4 / 3 * r * r * y**3)).sum())
        way = 2 * float((w * (y**2 - 4 * z * z * y**3 * (1 if not mut else 0))).sum())
        out.append((side, way, *(1 / math.sqrt(abs(min(side, way)) * v) for v in m)))
    ok = all(abs(3 * a + b) < 1e-9 for a, b, *_ in out) and out[0][0] < 0 < out[0][1] and out[1][1] < 0 < out[1][0]
    n = [math.log(R0 / math.sqrt(m)) * v for m, v in zip(PRESS, out[0][2:])]
    return ok and 0.6 < out[0][2] / 970 < 1.6 and 0.4 < out[1][2] / 510 < 1.6, (
        "ring at 4.2 a: sideways, e-fold %.0f, %.0f clocks; ring at 1.7 a: along the depth, %.0f, %.0f (READ 970, "
        "4800; 510, 2600). From its own width off the middle to the tube's wall: %.0f, %.0f"
        % (*out[0][2:], *out[1][2:], *n)
    )


def p6(mut=False):
    """what so small a body does for the ring"""
    r, z, w, F = neck(3, 5, 5.3)
    D = z[:, None] + z[None]
    Bq = D * D + r[:, None] ** 2 + r[None] ** 2
    ring = float((w[:, None] * w[None] * D / (Bq**2 - 4 * np.outer(r, r) ** 2)).sum())
    mid = float((w * z / (r * r + z * z) ** 2).sum())
    out = []
    for v, m in zip(LA, PRESS if not mut else (0, 0)):
        k = F / PI**2 / v
        m0 = math.sqrt(k / ring)
        x = (-m * mid + math.sqrt((m * mid) ** 2 + 4 * ring * k)) / 2 / ring
        part = 0.030 / (0.030 + 0.40)                                # so much of the draw may be ring on ring
        mc = math.sqrt(part) * m0
        out.append((m0, x, x / m0, x * m * mid / k, (1 - part) * k / mid / mc))
    ok = all(0.5 < q[2] < 0.95 and q[4] > 3 * m for q, m in zip(out, PRESS))
    s, l = out
    return ok, (
        "ring at 3 to 5 a, gap 5.3, draw %.0f: alone %.1e, %.1e E on each plane, with the body %.1e, %.1e, %.2f of it; "
        "the body does %.2f of the draw. The mix centres only from a body of %.0e, %.0e E on. Its own push: %.2f s a^2"
        % (F, s[0], l[0], s[1], l[1], s[2], s[3], s[4], l[4], 21.9 * PRESS[0])
    )


CHECKS = [("P%d" % (i + 1), f) for i, f in enumerate((p1, p2, p3, p4, p5, p6))]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for name, f in CHECKS:
        try:
            ok, note = f(mut)
        except Exception as x:                                       # a crash is no catch
            ok, note = mut, "crashed: %r" % x
        good = (not ok) if mut else ok
        bad += not good
        print("%-4s%s %s" % (name, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"),
                             "" if mut and good else note), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
