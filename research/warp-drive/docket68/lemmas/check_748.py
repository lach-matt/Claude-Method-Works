#!/usr/bin/env python3
"""check_748.py -- a skeptic's own sums on COLD-748.md, ZENO-748.md and TWO-FACES-747.md.

Read from the record: E = 4.14e27 hbar c/r_h, N = 2.5e28 bits, r_h = 1.52e9 l5, writes of 3.7e25 to 9.3e28 clocks, 64
e-folds as the end of a way out.  Assumed: five dimensions, Einstein's equations, round mouths held by lines of force in
the bulk: f = 1 - M/R^2 + Q^2/R^4.  M is the weight in E, Q the lines, r^2 the face.  Units: r_h = hbar = c = 1.
  A1  The first law at a face, exact: dM = (k r) d(r^2) + (2Q/r^2) dQ.  The first term is what falls in, as light
      meets it.
  A2  A holder that "keeps step": M + W = 2 Q'.  What brings the new lines has to bring W below nought.  Exact.
  A3  If it doesn't, a mouth fed W at the pull k has to grow by d(r^2) = W/k.  At the pull a write allows: how much?
  A4  Charge or spin that goes along: free at one mouth, dear at the other.  The two bills add up to the plain energies.
  A5  Nothing changes and the README keeps coming: when is the way out spoilt?
  A6  Rests between the quanta: how soon would the mouth have to be cold again each time?
  A7  Light let in from close to the face weighs less.  The least weight for N bits in a write, by the number of lanes.
  A8  A mouth below its cold weight has no face, and light passes in some clocks.  How far below does ours have to start?
  A9  One bundle through both, with another G there: size and room of the other mouth.
  B1  How many bits it takes to write down a number as large as 4e47 or 2e54.
  B2  Cells of space and time in the room between two cold faces, over a write, and of space at one moment.
  B3  The pace: who has to find out what came in needs 1e20 clocks.  Who goes one for one needs no more than the quanta.
  C1  Halves: the width left and the way left by a ruler.
Usage: python3 -B check_748.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import sympy as sp

E, N, Q5 = 4.14e27, 2.5e28, 1.52034e9
WRITES = (3.7e25, 9.3e28)
MUT = None


def a1():
    M, Q, s, R = sp.symbols("M Q s R", positive=True)               # s = r^2
    m = s + Q**2 / s                                                # the weight of a mouth with face s and lines Q
    f = 1 - M / R**2 + Q**2 / R**4
    k = (sp.diff(f, R) / 2).subs(M, m).subs(R, sp.sqrt(s))
    phi = 2 * Q / s if MUT != "phi" else Q / s
    ok = sp.simplify(sp.diff(m, s) - k * sp.sqrt(s)) == 0 and sp.simplify(sp.diff(m, Q) - phi) == 0
    cold = sp.solve(k, Q)
    return ok and cold == [s], "dM = (k r) d(r^2) + (2Q/r^2) dQ; cold at Q = r^2, M = 2Q"


def a2():
    Q, W = sp.symbols("Q W", positive=True)
    dQ = W / 2 if MUT != "free" else W                              # 2 (Q + dQ) = 2 Q + W
    brought = (2 * Q + W) - 2 * Q - W                               # energy, far off, that comes with the lines: none
    meets = sp.simplify(brought - 2 * dQ)                           # less the work against the lines, 2 for each
    return sp.simplify(meets + W) == 0, "with the new lines there falls in %s: just the debt of 183 again" % meets


def a3():
    out = []
    for T in WRITES:
        k = 64 / T if MUT != "warm" else 1.0
        out.append(math.sqrt(1 / k))                                # W = E, r^2 grows by W/k
    return min(out) > 1e11, "the mouth's radius would grow %.0e to %.0e times" % tuple(out)


def a4():
    e1, e2, q, p1, p2 = sp.symbols("e1 e2 q p1 p2", positive=True)
    ours = e1 - q * p1
    theirs = e2 + q * p2 if MUT != "samesign" else e2 - q * p2      # lines that run in here come out there
    free = sp.solve(ours, q)[0]
    at_n = sp.simplify(theirs.subs(q, free))
    like = sp.simplify((ours + theirs).subs(p2, p1))
    ok = like == e1 + e2 and bool(at_n.subs({e1: 1, e2: sp.Rational(1, 1000), p1: 5, p2: sp.Rational(1, 7)}) > 0)
    return ok and all(c > 0 for c in sp.Poly(sp.expand(at_n * p1), e1, e2).coeffs() if c.is_number), (
        "free at ours leaves %s at theirs; like gravity: the two add up to %s" % (at_n, like))


def a5():
    out = []
    for T in WRITES:
        for c in (2, 1):                                            # k = c sqrt(share): lines, strings
            n = 2000
            goal = 64
            lo, hi = 0.0, T
            for _ in range(200):
                t = 0.5 * (lo + hi)
                k = [c * math.sqrt((i + .5) / n * t / T) if MUT != "one" else c * math.sqrt(1 / E) for i in range(n)]
                lo, hi = (t, hi) if sum(k) * t / n < goal else (lo, t)
            out.append(lo)
    return 3e9 < min(out) and max(out) < 2e11, "spoilt after " + ", ".join("%.0e" % t for t in out) + " clocks"


def a6():
    quanta = E / 0.65 / (13 if MUT != "few" else 1e25)
    k = math.sqrt(1 / quanta)
    tau = 64 / (quanta * k)
    return tau < 1e-10, "%.0e quanta, k %.0e each: cold again within %.0e clocks each time" % (quanta, k, tau)


def a7():
    lanes = Q5**3 if MUT != "lanes" else 1e60
    e = [3 / math.pi * (N * math.log(2))**2 / (T * n) / E for T in WRITES for n in (15800 if T < 1e26 else 1, lanes)]
    return min(e) > 1e-40, "least weight over E: " + ", ".join("%.0e" % q for q in e) + "; allowed 1e-48 to 1e-55"


def a8():
    out = []
    for M in (1.0, 1.9, 2 - 1e-6):
        n, a, b = 400000, 0.6, 3.0
        g = lambda R: 1 / (1 - M / R**2 + 1 / R**4)
        out.append(sum(g(a + (b - a) * (i + .5) / n) for i in range(n)) * (b - a) / n)
    least = [1 - M * M / 4 for M in (1.0, 1.9, 2 - 1e-6 if MUT != "face" else 2.5)]
    ok = min(least) > 0 and out[0] < 5 and out[2] > 100
    return ok, "least f %.2f, %.2f, %.0e: through in %.1f, %.1f, %.0f clocks; to take in E it starts at half its cold " \
        "weight" % (*least, *out)


def a9():
    out = {}
    for g in (0.5, 2.0):
        r = g if MUT != "sameG" else 1.0                            # F = 3 pi r/(4 G) is one number
        out[g] = (r, r**3 / g)
    ok = abs(out[2.0][1] - 4) < 1e-12 and abs(out[0.5][1] - .25) < 1e-12
    return ok, "G there twice ours: mouth %.0f times as wide, room %.0f times" % out[2.0]


def b1():
    n = [(T / 60)**2 for T in WRITES]
    bits = [math.log2(q) if MUT != "each" else q for q in n]
    return max(bits) < 200, "steps %.0e, %.0e: %.0f and %.0f bits" % (*n, *bits)


def b2():
    q5, res = Q5**5, []
    for w in (0.6, 0.96):
        b, n = math.sqrt(1 - w * w), 20000
        xs = ((i + .5) / n * 2 * b - b for i in range(n))
        vol = 2 * math.pi**2 * sum((x * x + w * w)**1.5 for x in xs) * 2 * b / n
        y = w * w - 1                                               # the middle of the cold bounce
        f = abs(y**3 / ((1 + y) * (1 + y * y)))
        for T in WRITES:
            long_ = T if MUT != "ball" else math.pi / vol * math.pi**2 / 2
            res.append((w, T, vol * long_ * q5, 2 * math.pi**2 * w**3 * math.sqrt(f) * long_ * Q5**4))
    ok = all(c > 1e60 and s > 1e60 for _, _, c, s in res)
    glow = [4 * math.pi**2 * kt * q5 for kt in (1, 60)]
    return ok, "cells over a write " + ", ".join("%.0e" % c for _, _, c, _ in res) + "; at one moment " + ", ".join(
        "%.0e" % s for *_, s in res) + "; a pair with a pull %.0e to %.0e" % tuple(glow)


def b3():
    find = [T * T / 4096 / E for T in WRITES]
    quanta = [E / 0.65 / (13 if T < 1e26 else 1) for T in WRITES]
    room = N if MUT != "noroom" else 1e20
    return min(find) > 1e18 and max(quanta) < room, (
        "to find out: %.0e, %.0e clocks; one for one: %.0e, %.0e pieces against %.1e bits of room" % (
            *find, *quanta, N))


def c1():
    s = 1 / Q5
    ruler = math.sqrt(2 * s + s * s) if MUT != "width" else s
    n = math.log2(1 / (s * s / 2))
    return ruler * Q5 > 1e4 and abs(n - 62) < 0.5, "width l5 after %.1f halves, %.0f l5 still left by a ruler; l5 by " \
        "a ruler after %.0f" % (math.log2(Q5), ruler * Q5, n)


CHECKS = [("A1", a1), ("A2", a2), ("A3", a3), ("A4", a4), ("A5", a5), ("A6", a6), ("A7", a7), ("A8", a8), ("A9", a9),
          ("B1", b1), ("B2", b2), ("B3", b3), ("C1", c1)]
MUTS = [("phi", "A1"), ("free", "A2"), ("warm", "A3"), ("samesign", "A4"), ("one", "A5"), ("few", "A6"), ("lanes", "A7"),
        ("face", "A8"), ("sameG", "A9"), ("each", "B1"), ("ball", "B2"), ("noroom", "B3"), ("width", "C1")]


def run():
    good = True
    for n, fn in CHECKS:
        ok, say = fn()
        good &= bool(ok)
        print("%-4s %s  %s" % ("ok" if ok else "FAIL", n, say))
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    good = run()
    if a.mutants:
        for MUT, n in MUTS:
            r = dict(CHECKS)[n]()
            print("%s  mutant %s at %s" % ("caught" if not r[0] else "MISSED", MUT, n))
            good &= not r[0]
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
