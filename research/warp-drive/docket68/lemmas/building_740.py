#!/usr/bin/env python3
"""building_740.py -- item 740: the tension is the entanglement building; the corridor is a superposition that collapses.

M, 740: "That tension that forms between planes is the entanglement building, as it builds the corridor through the bulk
forms, it is a superposition of position 1 and position n, and the superposition collapses once the README witnesses
itself in position n".  The page is HOLDING-738.md, sections 2 and 5.

Units: the mouth's radius 1, a clock its light time.  N is the room of the mouth, S the bits shared through the throat.
  B1 (exact, on a READ link) THE THROAT GROWS WITH THE SHARING.  The still bridge's room is what the two sides share
     (Van Raamsdonk 2010): a^3 = S/N.  Half the README's width comes with an eighth of the bits, 0.79 with half.
  B2 (exact) IT STOPS AT THE README'S SIZE.  N bits can't share more than N with anything, so a never passes 1.
  B3 (exact mean, Page 1993) FULL IS FULL.  A hole of n bits in a mix with k more than n partners falls short of full
     sharing by 2^-(k+1) nats.  One size to 1 part in 10^48, which 735 asked, takes 64 spare bits.
  B4 (computed, from 735's table) TODAY'S BOUNCE CAN'T BE THERE WHILE IT GROWS.  If today's bounce stood from the start,
     its throat as wide as the sharing so far, it would lose all of E while the throat is narrow.  Under a tenth of E is
     lost only if it is there from 2 percent of the sharing on (the shortest write) or from 38 (the longest).  735's
     table is for that throat, a moment that light runs through, and not for the still bridge that sharing makes.  So
     this says nothing for or against a far side in superposition.
  B5 (exact, two places) HERE OR THERE.  A README that goes over whole is cos q here + sin q there.  What passes from
     here to there builds, is greatest at half and half, and fades: sin 2q.  So does the sharing of the two places, one
     bit at the most.
  B6 (exact) THE WITNESS.  If something takes a record of where it is, it is there with the chance sin^2 q.  Looked at n
     times on the way, it is still here with the chance cos^(2n)(pi/2n): looked at often, it never goes.
ASSUMED: B1's link, READ for one kind of bulk, holds in ours.  B4: the sharing grows evenly in time.
What this does not claim: that sharing pulls, or how anything is told at position n.
Run: python3 building_740.py [--selftest | --mutants]                                                  (a second; numpy)
"""
import math
import sys

import numpy as np

N = 2.5e28; WRITE = (4e25, 9e28)                                                    # a body's bits; its write, clocks
LOST = {4.3e-5: 5e7, .2: 3e23, .5: 8e26, .75: 9e28, .9: 1e31, .99: 3e37}            # WORMHOLE-LASTS-735.md, first column


def width(s, mut=False):
    return s ** (1 / 3 if not mut else 1 / 2)


def b1(mut=False):
    # the room of a sphere in five dimensions goes with its radius cubed
    a = [width(s, mut) for s in (1 / 8, .5, 1)]
    room = [2 * math.pi ** 2 * q ** 3 for q in (1, 2)]
    return abs(a[0] - .5) < 1e-12 and abs(a[2] - 1) < 1e-12 and abs(room[1] / room[0] - 8) < 1e-12, \
        "throat %.2f, %.2f, %.2f of the mouth at 1/8, 1/2 and all of the bits" % tuple(a)


def shared(psi):
    s = np.linalg.svd(psi, compute_uv=False) ** 2; s = s[s > 1e-15]
    return float(-(s * np.log(s)).sum())


def b2(mut=False):
    rng = np.random.default_rng(2); top = []
    for m in (2, 4, 8, 64, 512):                                                    # a hole of 3 bits with ever more
        psi = rng.normal(size=(8, m)) + 1j * rng.normal(size=(8, m))
        top.append(shared(psi / np.linalg.norm(psi)))
    cap = math.log(8) if not mut else math.log(4)
    return max(top) <= cap + 1e-12 and top[-1] > .98 * cap, "3 bits share %.2f, %.2f, %.2f, %.2f, %.2f of 3" % tuple(
        t / math.log(2) for t in top)


def b3(mut=False):
    rng = np.random.default_rng(3); ok = True
    for n, k in ((4, 0), (4, 2), (5, 3)):
        d, D = 2 ** n, 2 ** (n + k); got = []
        for _ in range(60):
            psi = rng.normal(size=(d, D)) + 1j * rng.normal(size=(d, D))
            got.append(shared(psi / np.linalg.norm(psi)))
        short = math.log(d) - np.mean(got); law = d / (2 * D) if not mut else d / D
        ok = ok and abs(short / law - 1) < .08
    want = 3 * N * math.log(2) * 1e-48                                              # a^3 = S/N: three times 1 - a
    spare = math.ceil(-math.log2(want) - 1)
    return ok and spare == 64, "short by 2^-(k+1); 1 part in 1e48 takes %d spare bits of %.1e" % (spare, N)


def life(a):
    """clocks in which what is stirred takes E, between 735's figures"""
    return np.exp(np.interp(np.log(a), np.log(list(LOST)), np.log(list(LOST.values()))))


def b4(mut=False):
    out = []
    for T in WRITE:
        a = np.linspace(4.3e-5, 1, 200001); mid = (a[1:] + a[:-1]) / 2
        step = 3 * mid ** 2 * np.diff(a) * T / life(mid)
        rest = np.cumsum(step[::-1])[::-1]                                          # lost from this width on
        i = np.argmax(rest < (.1 if not mut else 1e30)); out.append((rest[0], mid[i], mid[i] ** 3))
    ok = out[0][0] > 1e3 and .2 < out[0][1] < .35 and .65 < out[1][1] < .8
    return ok, "E lost %.0e and %.0e times over; under a tenth only from %.0f and %.0f percent of the sharing on" % (
        out[0][0], out[1][0], 100 * out[0][2], 100 * out[1][2])


def b5(mut=False):
    q = np.linspace(0, math.pi / 2, 1001); p = np.sin(q) ** 2; flow = np.gradient(p, q)
    want = np.sin(2 * q) if not mut else np.sin(q)
    with np.errstate(divide="ignore", invalid="ignore"):
        h = -np.nan_to_num(p * np.log2(p)) - np.nan_to_num((1 - p) * np.log2(1 - p))
    ok = np.allclose(flow[1:-1], want[1:-1], atol=1e-4) and abs(h.max() - 1) < 1e-6
    ok = ok and abs(q[h.argmax()] - math.pi / 4) < 1e-3 and abs(h[0]) + abs(h[-1]) < 1e-9
    return bool(ok), "what passes over: 0, most at half and half, 0; the two places share 1 bit there"


def b6(mut=False):
    v = [math.cos(math.pi / (2 * n)) ** (2 * n) for n in (2, 10, 1000)]
    # each look finds it still here with cos^2 of the step; found so every time, it is still here at the end
    u = np.array([1.0, 0.0]); n = 10; c, s = math.cos(math.pi / 20), math.sin(math.pi / 20)
    r = np.diag([1.0, 0.0])
    for _ in range(n):
        r = np.array([[c, -s], [s, c]]) @ r @ np.array([[c, s], [-s, c]])
        r = np.diag(np.diag(r)) if not mut else r
    first = c ** (2 * n)
    return v[2] > .99 and r[0, 0] >= first - 1e-12 and r[1, 1] < .75, "looked at 2, 10, 1000 times it is found still " \
        "here each time with chance %.2f, %.2f, %.3f" % tuple(v)


CHECKS = [("B%d" % i, fn) for i, fn in enumerate((b1, b2, b3, b4, b5, b6), 1)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
