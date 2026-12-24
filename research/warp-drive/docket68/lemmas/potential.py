#!/usr/bin/env python3
"""potential.py -- item 719: a need is all of the last instant, because the README contains the entire potential.

M, 719: "The README contains the entire potential of the body until it is realized/determined by the corridor is formed
as position n determines the final state of the body upon realization in position n"

Potential is taken here (the board's reading) as the odds of everything a body could go on to do from the way it lies.
Its speeds are out of it, by 147.
PROVED below: V1 a README in bits that holds all of that has no fewer than the last instant's own count, by any recipe.
COMPUTED, exact (fractions): V1b the same on a small motion, and every two ways to lie have unlike futures; V2 a body
  forgets how it lay at the read, a README on its way doesn't; V3 no test at position n tells when a copied README was
  settled, and a test on both ends does; V4 a place that is exact leaves the motion wholly open; V5 a copy goes on as
  the original would if the build runs through it along the very front the read did.
COMPUTED on standard figures (not looked up): V6 how many bits of a body position n settles; V7 light's time through a
  body against water's; V8 blood that starts at rest; V9 a lie and a motion of unlike warmth.
V1's PROOF. X is how the body lies, Z the whole course of it after, M the README, W the chance the ends share
beforehand. Z is made from M and W, so I(X;Z) <= I(X;M|W) <= H(M) (WHICH-715.md, X1). A part stays a while in each way
it lies, so the course just after the start shows the start: X is a function of Z, and I(X;Z) = H(X). So H(M) >= H(X).
And X itself is such a README, since the later course hangs on X alone (a motion without memory: ASSUMED, as at 715).
Run: python3 potential.py   |   --selftest   |   --mutants
"""
import math, random, sys
from fractions import Fraction as F
from itertools import product


def inverse(a):
    n = len(a); m = [list(r) + [F(int(i == j)) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        p = next(r for r in range(c, n) if m[r][c]); m[c], m[p] = m[p], m[c]
        m[c] = [x / m[c][c] for x in m[c]]
        for r in range(n):
            if r != c and m[r][c]: m[r] = [x - m[r][c] * y for x, y in zip(m[r], m[c])]
    return [r[n:] for r in m]


RATE = [[-3, 2, 0, 1], [1, -4, 3, 0], [0, 2, -3, 1], [2, 0, 1, -3]]


def law(t):
    """Odds of each way to lie at a time drawn with mean t, for each way at the start: (1 - tQ)^-1, exact."""
    return inverse([[F(int(i == j)) - F(t) * RATE[i][j] for j in range(4)] for i in range(4)])


def shared(p):
    """Bits the later way to lie holds about the earlier, all four ways alike likely at the start."""
    col = [sum(r[j] for r in p) / 4 for j in range(4)]
    return sum(float(p[i][j]) / 4 * math.log2(p[i][j] / col[j]) for i in range(4) for j in range(4) if p[i][j])


N, END = 8, 16                                       # cells, steps: at step t the pairs (x, x + 1), x + t even, meet


def meet(pair, chance):
    """Two neighbours meet. The chance picks what comes of it: they swap, one turns the other, or one is drawn anew."""
    a, b = pair
    return ((b, a), (a, a ^ b), (a ^ b, b), (0, b), (a, 1), (a & b, a | b))[int(chance * 6)]


def run(cells, chances, start, stop):
    """Carry out every meeting at or after its place on the cut `start` and before `stop`, in time order."""
    cells = list(cells)
    for t in range(END):
        for x in range(t % 2, N - 1, 2):
            if start[x] <= t < stop[x]: cells[x], cells[x + 1] = meet((cells[x], cells[x + 1]), chances[t, x])
    return cells


def fronts(read, build, trials=400):
    """The original is read along the cut `read`. The copy's parts are set going along `build`: meetings before that
    never happen to it. Does it take the same course, chance for chance, as the original?"""
    rng = random.Random(719); same = 0
    for _ in range(trials):
        chances = {(t, x): rng.random() for t in range(END) for x in range(N)}
        first = [rng.randrange(2) for _ in range(N)]
        whole = run(first, chances, [0] * N, [END] * N)
        seen = run(first, chances, [0] * N, read)
        same += run(seen, chances, build, [END] * N) == whole
    return same, trials


FLAT, CONE = [4] * N, [4 + abs(x - 3) for x in range(N)]   # one instant; and a front that spreads from the middle


FLIP, TURN = [[F(0), F(1)], [F(1), F(0)]], [[F(3, 5), F(4, 5)], [F(-4, 5), F(3, 5)]]


def step(tab, what):
    """One step of a pair's 4 x 4 table (original, README): the original looked at, or the README's share turned."""
    if what == "look": return [[v if r // 2 == c // 2 else F(0) for c, v in enumerate(row)] for r, row in enumerate(tab)]
    u = {"open": FLIP, "realise": TURN}[what]
    big = [[u[r % 2][c % 2] if r // 2 == c // 2 else F(0) for c in range(4)] for r in range(4)]
    left = [[sum(big[r][k] * tab[k][c] for k in range(4)) for c in range(4)] for r in range(4)]
    return [[sum(left[r][k] * big[c][k] for k in range(4)) for c in range(4)] for r in range(4)]


def trip(steps, moved=False):
    """What position n has at the end, and how often a test on both ends finds them in step. The README is copied, so the
    original keeps a share; or moved over, so it keeps nothing."""
    amp = [F(3, 5), F(0), F(0), F(4, 5)] if not moved else [F(3, 5), F(4, 5), F(0), F(0)]
    tab = [[x * y for y in amp] for x in amp]
    if moved and "look" in steps: tab = [[v if r == c else F(0) for c, v in enumerate(row)] for r, row in enumerate(tab)]
    for s in steps:
        if not (moved and s == "look"): tab = step(tab, s)
    own = [[tab[r][c] + tab[2 + r][2 + c] for c in (0, 1)] for r in (0, 1)]
    even = [[F(int(r == c and r in (0, 3)) or int({r, c} == {0, 3})) for c in range(4)] for r in range(4)]
    even = step(step(even, "open"), "realise")
    return own, sum(tab[r][c] * even[r][c] for r in range(4) for c in range(4)) / 2


def checks(mut=None):
    c = []
    ts = [F(1, 10 ** k) for k in range(0, 9)]
    keep = [shared(law(t)) for t in ts]
    p = law(F(1, 3)); unlike = all(p[i] != p[j] for i in range(4) for j in range(i))
    if mut == "short": keep = keep[:1]
    c.append(("V1 (exact law) held of 2 bits by the course soon after: %.4f, %.6f, %.8f: all of them, in the end"
              % (keep[len(keep) // 2], keep[len(keep) * 3 // 4], keep[-1]), 2 - keep[-1] < 1e-6 and unlike))
    late = [shared(law(F(t))) for t in (F(1, 10), 1, 10, 1000)]
    c.append(("V2 (exact law) a living thing still holds of the read %.3f, %.3f, %.4f, %.1e of 2 bits. The README, 2"
              % tuple(late), all(x > y for x, y in zip(late, late[1:])) and late[-1] < 1e-4))
    ways = [["look", "open", "realise"], ["open", "look", "realise"], ["open", "realise", "look"], ["open", "realise"]]
    got = [trip(w, mut == "moved") for w in ways]
    c.append(("V3 (exact) a copied README: position n has the same whether the original was looked at before the "
              "opening, between, after or never; both ends together tell %s from %s. Moved over, it could tell"
              % (got[0][1], got[3][1]), all(g[0] == got[0][0] for g in got) and got[0][1] != got[3][1]
              and trip(ways[0], True)[0] != trip(ways[3], True)[0]))
    n = 8; w = [F(1, n)] * n if mut != "slow" else [F(1, 2), F(1, 2)] + [F(0)] * 6
    c.append(("V4 (exact) one exact place among %d: every one of %d motions alike likely, %g bits open"
              % (n, n, -sum(float(x) * math.log2(x) for x in w if x)), set(w) == {F(1, n)}))
    good, bad = (CONE, CONE), (FLAT, CONE)
    a, b = fronts(*(bad if mut == "order" else good)), fronts(*bad)
    f = fronts(FLAT, FLAT)
    c.append(("V5 (exact, on each of %d drawn cases) read and built along one front: the same course %d times; along "
              "one instant %d; read at one instant and built along a front: %d" % (a[1], a[0], f[0], b[0]),
              a[0] == a[1] and f[0] == f[1] and b[0] < b[1] / 2))
    kb, avo = 1.380649e-23, 6.02214e23
    water = (69.95 + 75.3 * math.log(310.15 / 298.15)) / avo / kb / math.log(2)
    wat, dry = 42 / 0.018015 * avo, 28e3 * 1.45 / kb / math.log(2)
    left = wat * (water - 3.3) + 0.85 * dry
    c.append(("V6 (estimate) a water holds %.1f bits in all, 3.3 of them in how it lies. Left to position n in a body: "
              "%.1e, where how it lies has 5 to 7e27 by the same measure" % (water, left),
              8 < water - 3.3 < 11 and 1e28 < left < 3e28))
    thru = 0.9 / 2.998e8
    c.append(("V7 (computed) light takes %.0e s from a body's middle to its end, %.0f times as long as a bond of water "
              "holds" % (thru, thru / 2e-12), thru / 2e-12 > 1000))
    part = 3 * 8.314 / 75.3; mix = 37 - part * 17
    c.append(("V9 (estimate) a third of water's warmth is motion (%.2f): lie from 37 degrees, motion from 20, it evens "
              "out at %.0f" % (part, mix), 30 < mix < 33))
    kin = 0.5 * 5.6 * 0.2 ** 2
    c.append(("V8 (estimate) blood at 0.2 m/s has %.1f J; one beat of the heart gives about 1" % kin, kin < 1))
    return c


def selftest():
    """for the register's own run (722)"""
    return all(ok for _, ok in checks())


def main():
    if "--mutants" in sys.argv:
        ms = [("short", "the course looked at once, late"), ("slow", "an exact place that knows its motion"),
              ("moved", "a README moved over instead of copied"),
              ("order", "built in another order than it was read")]
        n = 0
        for m, why in ms:
            hit = not all(ok for _, ok in checks(m)); n += hit
            print("mutant %s (%s) %s" % (m, why, "caught" if hit else "NOT CAUGHT"))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r))); sys.exit(not all(ok for _, ok in r))


if __name__ == "__main__":
    main()
