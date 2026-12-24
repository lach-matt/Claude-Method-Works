#!/usr/bin/env python3
"""same_schedule.py -- item 725: how long the README takes to come out of the bounce, on QB's own inside.

M, 725: work out the build as part of the crossing, the way M had it at 106, "and we should also work anything else open
or unexplained regarding the QB along side".  The page is CROSSING-725.md.

QB's inside is a 3-sphere times a line z, and every place along z is like every other (BOUNCE-PROOF.md L1).  What falls
in at our time v goes down at its own place on that line.  A clock is r_h/c, and r_h = 1 below.
  F1 (exact) Light that goes in at our time v comes out at position n's time u = v, up to one shift for all of it.  With
     dr* = dr/f it runs on v = z + r* before the bounce, and u = z - r*' after it, and r*(0) = 0.
  F2 (exact) No law that delays each part by itself, the same all along z, can bring them closer together in time: when
     a part comes out is when it went in plus a delay whose odds don't hang on when.  So the spreads add.  (Not covered:
     parts that wait inside for one shared event.  In QB nothing lingers past a few clocks: F4.)
  F3 (exact) The last part can't call the first one back.  What goes in at v2 reaches only u >= v2 at position n.
  F4 (computed, on a round bounce) Waves do the same.  Two pulses sent s apart come out s apart to roundoff, also with a
     law that pulls the wave on itself; the first is out before the second can touch it; and what lingers falls off fast.
     Only the part that runs to this face is followed.  A wave as long as the hole is wide splits, and |b|^2/(1 + 2|b|^2)
     of what comes out runs to the other one: 13 to 36 in 100 on this bounce, up to 47 by r1_exact's |b|^2 of 7.7.
  F5 (exact) "Held whole through the write" and "coming out while it goes in" are the same event, sliced two ways.  Every
     pair u_c < v_c has a slice of space that leaves our universe at v_c and enters position n's at u_c; what went in
     between u_c and v_c is inside on it.
  F6 (computed) A body's write against how long position n's face stays white in empty space: 24 to 27 powers of ten.
  F7 (computed) Light crosses the copy's 0.9 m billions of times and more in the write; in the inside's own 2 clocks it
     gets nowhere near across it.
  F8 (estimate, the kind way) What else could spoil the face meanwhile: how many quanta of an empty sky (2.7 K), or of
     air, fall on it over a whole write.  So for a face in cold empty space only its own glow is in the way.
  F9 (exact) By which face.  A white hole has two, alike in every measure.  What crosses keeps its way along z (z only
     ever falls here), so it leaves by the one c4_residue R13 found at 310, in the order it came.  By the other one, the
     record's until then, z would have to turn round inside; the order is reversed and the length the same.
What this does not claim: that anything keeps position n's face white so long; or what is so if the inside isn't QB's.
Run: python3 same_schedule.py   |   --selftest   |   --mutants      (a few seconds; numpy)
"""
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bulk_way as bw  # noqa: E402

# a body's write by light, in seconds: the smallest l; the largest with 15,500 charges; the largest without (STATE-706)
WRITES = ((0, 600.0, 840.0), (1, 26.0, 210.0), (1, 13 * 3600.0, 18 * 3600.0))
STEP = 0.02


def star(r):
    """r* of the five-dimensional hole, r_h = 1: dr*/dr = 1/(1 - 1/r^2), and r*(0) = 0"""
    return r + 0.5 * math.log(abs((1 - r) / (1 + r)))


def ray(v, stops=100000):
    """follow light in along z from outside our horizon to outside position n's: the time u it comes out at"""
    # inside, before: dz/dr = -1/f going down; after: dz/dr = 1/f going up; f = 1 - 1/r^2 < 0; r = 1 - e^-x
    x = np.linspace(1e-12, 14, stops); m = (x[1:] + x[:-1]) / 2; r = -np.expm1(-m)
    half = float(np.sum(np.diff(x) * np.exp(-m) / (1 / r ** 2 - 1)))              # the integral of dr/|f| over one side
    z = v - star(-math.expm1(-14))                                               # where it is just inside our horizon
    return z - half - half - star(-math.expm1(-14))


def wall(eta, soft=0.4):
    """what a round wave meets inside: (B^(3/2))''/B^(3/2) with B^2 = r^2 + soft^2, eta = r* before and -r* after"""
    r = 1 - np.logspace(-14, 0, 100001)[::-1]; r = np.clip(r, 0, 1 - 1e-14)
    rs = r + 0.5 * np.log((1 - r) / (1 + r))
    b = np.sqrt(np.interp(-np.abs(eta), rs[::-1], r[::-1]) ** 2 + soft ** 2) ** 1.5
    s = int(0.1 / STEP); k = np.exp(-0.5 * (np.arange(-5 * s, 5 * s + 1) / s) ** 2); k /= k.sum()
    b = np.convolve(np.pad(b, 5 * s, mode="edge"), k, "valid")
    return np.gradient(np.gradient(b, STEP), STEP) / b


def send(times, pull=0.0, mut=None):
    """pulses that go in at the given times; what comes out at position n: the times and the strength there.  The step
    in time equals the step in place, so nothing in it can outrun light"""
    eta = np.arange(-14, 14 + STEP / 2, STEP); nz = int(80 / STEP); z = (np.arange(nz) - nz / 2) * STEP
    w = wall(eta)
    def f(x):
        return sum(np.exp(-((x - v) / 0.25) ** 2 / 2) * np.cos(6 * (x - v)) for v in times)
    a, b = f(z + eta[0]), f(z + eta[1])
    along = 1 + 0.02 * z if mut == "uneven" else 1.0                 # an inside that isn't alike along z
    for n in range(1, len(eta) - 1):
        up, down = np.roll(b, 1), np.roll(b, -1); m = (up + down) / 2
        a, b = b, up + down - a - STEP ** 2 * (w[n] * along * m + pull * m ** 3 * math.exp(-2 * abs(eta[n])))
        if mut == "calls" and abs(eta[n]) < STEP / 2:                # something that hears all of the line at once
            b = b * (1 + 0.5 * math.tanh(float(np.sum(b ** 2)) * STEP))
    dt, m = (b - a) / STEP, (a + b) / 2
    out = (dt + (np.roll(m, -1) - np.roll(m, 1)) / (2 * STEP)) / 2     # the part that runs to position n
    return z + eta[-1] - STEP / 2, out


def mean(x, y):
    return float((x * y * y).sum() / (y * y).sum())


def spread(n=200000, mut=None):
    """parts that go in evenly over a write of 1000 clocks, each with a delay of its own; the spread in and out"""
    rng = np.random.default_rng(725)
    into = rng.uniform(0, 1000, n)
    delay = rng.gamma(2.0, 3.0, n) if mut != "knows" else 1000 - into + rng.gamma(2.0, 3.0, n)
    return float(into.std()), float(delay.std()), float((into + delay).std())


def sliced(u_c, v_c):
    """a slice from our universe at v_c to position n's at u_c: p = z + eta falls from v_c to u_c while q = eta - z
    grows, and ds^2 = -dp dq > 0.  How much of the line it needs p to fall over, and whether it is space all along"""
    s = np.linspace(-15, 15, 3001)
    p = u_c + (v_c - u_c) / (1 + np.exp(s)); q = s * max(1.0, v_c - u_c)
    return bool(np.all(-np.diff(p) * np.diff(q) > 0)), float(p[0]), float(p[-1])


def checks(mut=None):
    c = []
    ins = (0.0, 1.0, 7.5, 40.0)
    outs = [ray(v) for v in ins]
    if mut == "mirror":                                             # as if all came out together
        outs = [outs[-1]] * 4
    gap = max(abs((o - outs[0]) - (v - ins[0])) for o, v in zip(outs, ins))
    c.append(("F1 light in at 0, 1, 7.5 and 40 clocks comes out at %s: the same gaps to %.0e, the shift %.0e" % (
        ", ".join("%.2f" % o for o in outs), gap, outs[0]), gap < 1e-9 and abs(outs[0]) < 1e-3))
    a, d, o = spread(mut=mut)
    c.append(("F2 parts spread over %.0f clocks (one standard deviation), with delays of %.1f, come out over %.0f" % (
        a, d, o), o >= a and abs(o ** 2 - a ** 2 - d ** 2) < 0.01 * a ** 2))
    worst, touch, late = 0.0, 0.0, 0.0
    for pull in (0.0, 5.0):
        x, one = send([-20.0], pull, mut); _, two = send([0.0], pull, mut); _, both = send([-20.0, 0.0], pull, mut)
        worst = max(worst, abs(mean(x, two) - mean(x, one) - 20))
        early = x < -4
        touch = max(touch, float(abs(both - one)[early].max() / abs(one).max()))
        late = max(late, float((one[x > -16] ** 2).sum() / (one ** 2).sum()))
    c.append(("F3 with and without the second, the first comes out the same until the second could have reached it, to "
              "%.0e" % touch, touch < 1e-9))
    c.append(("F4 pulses sent 20 clocks apart come out 20 apart, to %.0e; past 4 clocks late, %.0e of the wave" % (
        worst, late), worst < 1e-9 and late < 1e-4))
    pairs = [sliced(u, v) for u, v in ((-1.0, 1001.0), (499.0, 500.0), (0.0, 700.0))]
    if mut == "slice":
        pairs.append(sliced(10.0, 0.0))
    c.append(("F5 slices of space with all of a 1000-clock README inside, with one clock of it, and with 700", all(
        p[0] for p in pairs)))
    holes = [bw.hole(e) for e in bw.ELLS]
    rows = []
    for i, lo, hi in WRITES:
        clock = holes[i][1] / bw.C
        if mut == "short":
            lo, hi = 2 * clock, 4 * clock
        rows.append((lo / clock / bw.CLOCKS[i], hi / clock / bw.CLOCKS[i], bw.N * bw.CLOCKS[i] * clock / lo))
    c.append(("F6 a body's write is %s times as long as position n's face stays white; the bits out by then, if they "
              "come evenly: %s" % ("; ".join("%.1e to %.1e" % r[:2] for r in rows),
                                      ", ".join("%.0e" % r[2] for r in rows)),
              min(r[0] for r in rows) > 1e23 and max(r[1] for r in rows) < 1e28))
    cross = [bw.C * lo / bw.L for _, lo, _ in WRITES]
    small = [2 * h[1] / bw.L for h in holes]
    c.append(("F7 light crosses the copy %.0e to %.0e times in a write; in the inside's 2 clocks it does %.0e to %.0e "
              "of the way" % (min(cross), max(cross), small[0], small[1]), min(cross) > 1e9 and max(small) < 1e-14))
    sky, air = 4.1e8 * bw.C / 4, 2.5e25 * 460 / 4                        # quanta of light, molecules, on 1 m^2 in 1 s
    if mut == "hot":
        sky *= (1e10 / 2.7) ** 3
    hit = [(4 * math.pi * holes[i][1] ** 2 * hi * f) for f in (sky, air) for i, _, hi in WRITES]
    c.append(("F8 quanta that hit the face in a whole write: %s from an empty sky, %s in air" % (
        ", ".join("%.0e" % h for h in hit[:3]), ", ".join("%.0e" % h for h in hit[3:])), max(hit[:3]) < 1e-5))
    v = np.array(ins); same = np.array([ray(x) for x in v]); turned = np.sort(-same)     # V' = -V0: u' = -v (312)
    if mut == "turn":
        turned = turned / 2
    c.append(("F9 by either face the last is out %.1f clocks after the first, as it went in; by the second, last in is "
              "first out" % (turned[-1] - turned[0]), abs(np.ptp(turned) - np.ptp(v)) < 1e-9
              and abs(np.ptp(same) - np.ptp(v)) < 1e-9))
    return c


MUTANTS = {"mirror": "F1", "knows": "F2", "calls": "F3", "uneven": "F4", "slice": "F5", "short": "F6",
           "hot": "F8", "turn": "F9"}


def main():
    if "--mutants" in sys.argv:
        ok = 0
        for m, want in MUTANTS.items():
            hit = [t.split()[0] for t, good in checks(m) if not good]
            print("mutant %-7s caught by %s" % (m, ", ".join(hit) or "nothing")); ok += want in hit
        print("%d/%d mutants caught" % (ok, len(MUTANTS))); return 0 if ok == len(MUTANTS) else 1
    cs = checks()
    for t, good in cs:
        print(("ok    " if good else "FAIL  ") + t)
    print("same_schedule: %d/%d" % (sum(g for _, g in cs), len(cs)))
    return 0 if all(g for _, g in cs) else 1


def selftest():
    return all(g for _, g in checks())


if __name__ == "__main__":
    sys.exit(main())
