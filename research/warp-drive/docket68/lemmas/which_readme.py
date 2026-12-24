#!/usr/bin/env python3
"""which_readme.py -- item 715: which of the three READMEs it is, exactly.

M, 715: "for a body, shall I work the README in superposition as the one with only its loose parts left open, and keep
the every-moment one beside it? - yes, but the math will ultimately tell is which of the 3 it actually is exactly"

THE TEST.  No test at position n, not even one made with the original's full record in hand, can tell the copy from the
original.  That is, the copy follows the same law, given what the original was.  X is the thing at the read, Y the thing
a time T later, by its own motion.  A README can pass it exactly in two ways and no third: the copy starts just where the
original stopped, or it is made as the original would be by then.

  X0 (read) M's words 715, 131, 146, 148.
  X9 (computed, exact, for a law without memory in continuous time) Starting where the original stopped takes the settled
     README and nothing smaller.  No two ways to lie ever come to have the same future.  So a copy that starts otherwise
     differs for ever, by less and less.
  X1 (proved below, three lines) As the original would be by then: no exact README is shorter than I(X;Y),
     the bits the later thing still holds about the earlier one.  Whatever the two ends share beforehand.
  X2 (computed, exact; READ) And one that is only some 90 bits longer on average exists, if the two ends share chance
     beforehand, up to some 2e25 bits of it for a body, and both know the odds of every body and its law of motion.
     The recipe is worked here on small cases in whole fractions.  The law comes out exactly, with nothing rounded.
  X2b (computed, exact) With nothing shared beforehand there is a plain recipe that is exact too, given the parts that
     are stated anyway: with the odds d that the loose parts, taken together, still remember, state them; else say
     nothing, and let position n's warmth draw them from what all pasts have in common.
  X3 (computed, exact) One formula holds all three READMEs.  Count I between the original and the thing a time later,
     with superposition counted in.  At once it is 2 bits for each yes-or-no: the superposition itself, moved over.  Once
     neighbours have told the ways apart it is 1: settled.  Once the part has moved it is 0: left open.  The three
     READMEs are three steps of one stair.
  X4 (computed; estimate) The trip's own time picks the step.  For a body the steps end near 1e-13 and 2e-12 s, and
     the quickest write of a settled README takes 26 s, 1e13 times longer.  So it is the third.
  X5 (computed on stays_put.py's guesses) How large it is, with no line drawn anywhere: each part counts for what it
     still holds at arrival.  4.4 to 7.6e25 bits, at 0.05 to 5 s, the size and the time settled by one another.
  X5b (computed, exact as a bound; the same guesses) With nothing at all shared beforehand the README has to name what
     makes the earlier and the later thing independent of one another (Wyner; READ).  For parts that stay or are drawn
     anew that is: which stayed, and as what.  At most 4.4 to 9.2e25 bits.
  X6 (computed, exact) Between the two exact ways lies a third that is not exact: start the copy with its loose parts
     drawn at random.  It comes to the original's law as exp(-s/memory) and never gets there.
  X6b (computed on stays_put.py's guesses) How large that one is, if the difference is to be under one bit in all from s
     on: 2.6e28 bits up to 1e-11 s, 6e27 at 3e-10, 4e26 at 7e-8, 1.5e26 at 0.03 s, 4.4e25 from some minutes on.  And the
     water's slow patterns, warmth and crowding that even out, last longer than single bonds.  Not in the table.
  X7 (computed; estimate) The answer turns with the thing.  A thing that doesn't change: the third is the settled one,
     bit for bit.  A warm thing under some 3e17 to 4e18 bits, 0.08 to 0.19 mm across, can arrive before its water has
     moved, and then it is the settled one too.
  X8 (computed, exact) The law is one law for the whole body.  Parts that go in step in the original go in step in the
     copy, and what was on its way is in it, as far as it still bears on anything by then.

X1's PROOF.  Let W be all that the ends share beforehand, independent of X, and M the README.  Y is made from M and W.
So I(X;Y) <= I(X;M,W) = I(X;W) + I(X;M|W) = I(X;M|W) <= H(M).  The first step is the data-processing inequality.

READ: X2's bound (WHICH-715.md).  ASSUMED: the original left to itself in the same surroundings as the copy; a memory
that fades at one rate for each part (X5); stays_put.py's table, which is mostly guesses; X3's times (readme_level.py).
python3 which_readme.py [--selftest | --mutants]
"""
import math
import os
import re
import sys
from fractions import Fraction as F

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import open_readme as op  # noqa: E402
import stays_put as sp  # noqa: E402

TOLD, MOVED = 4e-15, 2e-12                               # s: a water's two places told apart; its bond changed
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{1,3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("the math will ultimately tell is which of the 3 it actually is exactly" in item(715)
            and "in its most simplistically exact binary code form" in item(131) and "no tolerance at all" in item(146)
            and "governed entirely by laws of position 2" in item(148))


def H(p):
    p = np.asarray(p, float)
    p = p[p > 1e-300]
    return float(-(p * np.log2(p)).sum())


def info(joint):
    return H(joint.sum(0)) + H(joint.sum(1)) - H(joint.ravel())


def recipe(px, law, steps=400):
    """X2: both ends hold the same endless list of draws from Y's own law; the README is the place of one of them.  The
    sender takes the i-th draw with just such odds that the law comes out.  In whole fractions.  Gives what is still
    missing from the law after so many places, the mean of log2(place), and I"""
    ny = len(law[0])
    q = [sum(px[x] * law[x][y] for x in range(len(px))) for y in range(ny)]
    worst, bits = F(0), 0.0
    for x, p in enumerate(px):
        got, left = [F(0)] * ny, F(1)
        for i in range(1, steps + 1):
            due = [law[x][y] - (0 if MUT.get("forgets") else got[y]) for y in range(ny)]     # the mutant forgets
            take = [min(due[y], left * q[y]) for y in range(ny)]
            got = [got[y] + take[y] for y in range(ny)]
            bits += float(p * sum(take)) * math.log2(i)
            left = 1 - sum(got)
            if left == 0:
                break
        worst = max(worst, max(abs(got[y] - law[x][y]) for y in range(ny)))
    joint = np.array([[float(px[x] * law[x][y]) for y in range(ny)] for x in range(len(px))])
    return worst, bits, info(joint)


def cases():
    """X2's small cases: a part that stays, one that is gone, one between, two that go together"""
    e = F(1, 8)
    stay = [[F(1), F(0)], [F(0), F(1)]]
    gone = [[F(1, 2)] * 2] * 2
    half = [[1 - e, e], [e, 1 - e]]
    both = [[F(3, 4), F(1, 8), F(1, 8), F(0)], [F(0), F(3, 4), F(1, 8), F(1, 8)], [F(1, 8), F(0), F(3, 4), F(1, 8)],
            [F(1, 8), F(1, 8), F(0), F(3, 4)]]
    return {"stays": recipe([F(1, 2)] * 2, stay), "gone": recipe([F(1, 2)] * 2, gone),
            "between": recipe([F(3, 4), F(1, 4)], half), "two together": recipe([F(1, 4)] * 4, both)}


def stair(t, told=TOLD, moved=MOVED):
    """X3: bits between a yes-or-no part at the read and the same a time t later, superposition counted in"""
    same = (1 + math.exp(-2 * t / moved)) / 2
    c = min(math.exp(-t / told) * math.exp(-t / moved), same)
    return 2 - H([same / 2 + c / 2, same / 2 - c / 2, (1 - same) / 2, (1 - same) / 2])


def holds(tau, lo, hi, small, n=40):
    """X5: the share of its bits a part still holds after tau, its times spread evenly in log from lo to hi.  A part goes
    on as it was, or is drawn anew.  small: a part of one bit; not small: of many bits, where the share is the odds"""
    out = 0.0
    for i in range(n):
        s = math.exp(-tau / math.exp(math.log(lo) + (i + 0.5) / n * math.log(hi / lo)))
        if small == "nothing shared":                    # one bit each: which stayed, and as what
            out += min(1.0, s + H([s, 1 - s]))
        elif not small:
            out += s
        else:
            p = (1 - s) / 2
            out += s * s / (2 * math.log(2)) if s < 1e-3 else 1 - H([p, 1 - p])
    return out / n


def body(tau, small):
    return sum(p[2] * holds(tau, p[3], p[4], small) for p in sp.PARTS)


def meet(write, at_bits, small):
    """X5: the time and the size that go together: what is still held at t takes just t to write"""
    lo, hi = -9.0, 6.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if write * (body(10 ** m, small) / at_bits) ** (4 / 3) > 10 ** m else (lo, m)
    return 10 ** lo, body(10 ** lo, small)


def later():
    """X6: a copy that starts with its loose part drawn at random, against the original, after s: how far apart, and the
    rate at which that falls over the law's own slowest"""
    g, move = chain()
    n = len(g)
    slow = -np.sort(np.linalg.eigvalsh(g))[-2]
    far = [np.abs(move(s)[0] - 1 / n).sum() / 2 for s in (2.0, 4.0)]
    return far, math.log(far[0] / far[1]) / 2 / slow


def chain(n=6, seed=715):
    rng = np.random.default_rng(seed)
    r = rng.random((n, n))
    r = r + r.T
    np.fill_diagonal(r, 0)
    g = r - np.diag(r.sum(1))
    w, v = np.linalg.eigh(g)
    return g, lambda s: (v * np.exp(w * s)) @ v.T


def common(s):
    """X2b: the law after s split into what all pasts have in common, and the rest.  Its odds, and the split's error"""
    k = chain()[1](s)
    q = k.min(0)
    d = 1 - q.sum()
    rest = (k - q) / d
    return d, np.abs((q + d * rest) - k).max(), rest.min()


def futures(s):
    """X9: are any two futures the same after s?  The determinant, against exp(s x trace)"""
    g, move = chain()
    return np.linalg.slogdet(move(s))[1] / (s * np.trace(g))


def step(cells=3):
    """X8: cells that beat together: each step of the beat they all turn over, or, seldom, all stay.  Made from the one
    law for all, and made cell by cell from each one's own"""
    ways = 2 ** cells
    move = np.zeros((ways, ways))
    for x in range(ways):
        move[x, ways - 1 - x] += 0.9
        move[x, x] += 0.1
    law = np.linalg.matrix_power(move, 5)[0]             # all start alike
    bit = lambda y, c: y >> c & 1
    own = [sum(law[y] for y in range(ways) if bit(y, c)) for c in range(cells)]
    alone = np.array([np.prod([own[c] if bit(y, c) else 1 - own[c] for c in range(cells)]) for y in range(ways)])
    if MUT.get("alone"):                                 # the mutant: each cell drawn by itself
        law = alone
    return law[0] + law[-1], alone[0] + alone[-1]


def compute():
    o = {"words": words(), "cases": cases(), "stair": [stair(x) for x in (1e-18, 3e-14, 1e-9)]}
    o["later"], o["step"] = later(), step()
    o["split"] = [common(s) for s in (0.1, 1.0, 3.0)]
    o["apart"] = [futures(s) for s in (0.1, 1.0, 3.0)]
    o["odds"] = math.log10(2.5e28) - 0.05 / 5e-12 / math.log(10)
    many = math.log(op.SETTLED)
    o["from"] = [(s, sp.N(s / many)) for s in (1e-11, 3.3e-10, 6.5e-8, 0.03, 210.0)]
    s, b = op.trip(op.SETTLED), op.trip(4.1e25)
    o["quickest"] = s["lines"][0]
    w = [*b["light"][0], *b["lines"], *b["light"][1]]
    o["meet"] = [meet(x, 4.1e25, k) for x in w for k in (True, False)]
    o["alone"] = [meet(x, 4.1e25, "nothing shared") for x in w]
    o["cell"] = [op.SETTLED * (MOVED / x) ** 0.75 for x in (*s["light"][0], *s["lines"])]
    return o


def checks(o):
    r = [("X0", "read", "M's words", o["words"])]
    c = o["cases"]
    r.append(("X2", "computed, exact", "the law comes out, short by: " + "; ".join(
        "%s %.0e (%.2f bits for the place, I = %.2f)" % (k, float(v[0]), v[1], v[2]) for k, v in c.items()),
              all(v[0] < F(1, 10 ** 15) and v[1] < v[2] + 1.5 for v in c.values())))
    v = o["apart"]
    r.append(("X9", "computed, exact", "no two futures alike: the determinant over what it should be, less 1: %.0e at "
              "the most" % max(abs(x - 1) for x in v), max(abs(x - 1) for x in v) < 1e-9))
    v = o["split"]
    r.append(("X2b", "computed, exact", "the plain recipe is right to %.0e; it has to state the past with odds %.2f, "
              "%.2f, %.0e after 0.1, 1 and 3 changes; for a body's bulk water after 0.05 s, 10^%.1e" % (
                  max(x[1] for x in v), *(x[0] for x in v), o["odds"]),
              all(x[1] < 1e-14 and x[2] > -1e-15 for x in v) and v[2][0] < 0.01 and o["odds"] < -4e9))
    a = o["stair"]
    r.append(("X3", "computed, exact", "bits for each yes-or-no: %.3f at once, %.3f when told apart, %.3f when "
              "moved" % tuple(a),
              a[0] > 1.99 and 0.8 < a[1] < 1.01 and a[2] < 1e-6))
    r.append(("X4", "estimate", "the quickest write of a settled README: %.0f s, %.0e times a bond's life" % (
        o["quickest"], o["quickest"] / MOVED), o["quickest"] / MOVED > 1e12))
    m = o["meet"]
    r.append(("X5", "estimate", "size and time that go together: %.1e to %.1e bits, %.2g to %.2g s" % (
        min(x[1] for x in m), max(x[1] for x in m), min(x[0] for x in m), max(x[0] for x in m)),
              all(3e25 < x[1] < 1e26 for x in m)))
    m = o["alone"]
    r.append(("X5b", "estimate", "the same with nothing shared beforehand: %.1e to %.1e bits at the most, %.2g to "
              "%.2g s" % (
        min(x[1] for x in m), max(x[1] for x in m), min(x[0] for x in m), max(x[0] for x in m)),
              all(3e25 < x[1] < 1.5e26 for x in m)))
    far, rate = o["later"]
    r.append(("X6", "computed, exact", "started at random it is off by %.0e and %.0e after 2 and 4 changes, falling at "
              "%.3f of the law's own slowest rate, and never nought" % (*far, rate),
              0 < far[1] < far[0] and abs(rate - 1) < 0.02))
    v = o["from"]
    r.append(("X6b", "estimate", "under one bit in all, from when on: " + ", ".join("%.0e s, %.1e bits" % x for x in v),
              v[0][1] > 2.4e28 and v[1][1] < 1e28 and v[2][1] < 1e27 and v[4][1] < 5e25))
    r.append(("X7", "estimate", "written before its water moves: up to %.0e to %.0e bits" % (
        min(o["cell"]), max(o["cell"])),
              1e16 < min(o["cell"]) and max(o["cell"]) < 1e19))
    j, own = o["step"]
    r.append(("X8", "computed, exact", "cells that beat together are in step with odds %.2f by the one law, %.2f if "
              "each were drawn alone" % (j, own), abs(j - 1) < 1e-12 and own < 0.99))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    what, n = {"forgets": "the sender forgets what it has given", "alone": "each cell drawn by itself"}, 0
    for k, v in what.items():
        MUT[k] = True
        bad = not selftest(True)
        MUT.clear()
        n += bad
        print("mutant %s (%s) %s" % (k, v, "caught" if bad else "MISSED"))
    print("%d/%d caught" % (n, len(what)))
    return n == len(what)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
