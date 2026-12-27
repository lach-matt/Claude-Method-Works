#!/usr/bin/env python3
"""open_shared_784.py -- item 784, lot SHARED: what two planes that lie close share, and how free the far end is.

Page: OPEN-SHARED-784.md.  Own code; H5 runs the record's own ring solver (magnetic_weight.Loop), read only.
Units: hbar = c = 1 in the lattice; a = r_h the throat's radius.  Pairs: smallest and largest l.
  computed: H1 (bits that quiet space shares across a gap, for one plain field), H5 (what holds lines on thinner planes)
  estimate: H2, H3, H4 (the record's gaps; gravity's five kinds counted as five plain fields; planes that let the bulk's
            waves by; two nats of the sum for one shared pair of nats, the most there can be)
  estimate: H10 (their matter near us), H12 (a slanted tube)
  exact:    H6 (a stack of like planes that stands still), H7 (who can be reached), H8 (whole steps), H9 (clocks),
            H11 (where weaker and stronger gravities lie; light planes, a still and empty bulk)
  read:     l, r_h, N = 2.5e28 (the record); gaps 3.71, 5.5, 8.4 throats (LACK-769, WIDTH-781, CHECK-GAP-769);
            5.54e-3 (2409.01406 p. 20, in OPEN-SHARING-761) and 1.31e-3 (0905.2562 p. 35, in PULL-775);
            energy of empty space between mirrors, 1.3 hbar c/gap for each shared bit (PULL-775, P6);
            a write asks for 79 to 88 against a line's snapping (OPEN-CHARGES-761); gravity tested to 5e-5 m;
            no more than 4e-9 Earths of other stuff round the Earth (0808.0899, in LACK-769).
  recalled: that this holds out to the Moon's path; the dark matter's 0.4 GeV a cubic centimetre near the Sun.  (H10)
  assumed:  (H1 to H4) the bulk between and beside the planes is in one quiet state, and isn't bent over the gap.
CLOSED and not touched: how a share is found, sorted, told apart or read; any use of shared sides to open a way.
Run: python3 open_shared_784.py [--selftest | --mutants]
"""
import functools
import glob
import math
import os
import subprocess
import sys

import numpy as np

sys.dont_write_bytecode = True
MUT = os.environ.get("SHARED_MUT", "")
PI, HB, C, G = math.pi, 1.054571817e-34, 2.99792458e8, 6.67430e-11
ELL, A = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
N, KINDS = 2.5e28, 5
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = [HERE]      # where the ring solver stands


def pair(f, s="%.1e"):
    return " / ".join(s % f(i) for i in (0, 1))


# ------------------------------------------------------------------ H1: bits across a gap
def entropy(X, P, at):
    nu = np.sqrt(np.abs(np.linalg.eigvals(X[np.ix_(at, at)] @ P[np.ix_(at, at)]).real)).clip(0.5)
    e = (nu - 0.5)[nu > 0.5 + 1e-13]
    return float(((nu + 0.5) * np.log(nu + 0.5)).sum() - (e * np.log(e)).sum())


def mutual(D, m, L):
    """one line of trembling points, rest mass m a step: what the L points left of a gap of D share with the L right"""
    q = 2 * PI * (np.arange(1 << 15) + 0.5) / (1 << 15)
    w = np.sqrt(m * m + 4 * np.sin(q / 2) ** 2)
    n = 2 * L + D
    r = np.arange(n)
    x, p = (np.array([(np.cos(q * k) * v).mean() / 2 for k in r]) for v in (1 / w, w))
    ij = np.abs(r[:, None] - r[None, :])
    X, P = x[ij], p[ij]
    left, right = r[:L], r[L + D:]
    return entropy(X, P, left) + entropy(X, P, right) - entropy(X, P, np.r_[left, right])


@functools.lru_cache(None)
def kappas():
    """sum over the motion along the planes: shared nats = kappa x (area or volume)/gap^2 or gap^3"""
    out = []
    for D in (4, 6, 9):
        u = np.array([0.1, 0.25, 0.5, 0.8, 1.2, 1.7, 2.3, 3.0, 3.8])
        I = np.array([mutual(D, v / D, 7 * D) for v in u])
        co = np.polyfit(u, np.log(I), 5)
        g = np.linspace(0.005, 9, 1800)
        top = g > 3.8
        lg = np.polyval(co, g)
        lg[top] = np.polyval(co, 3.8) + np.polyval(np.polyder(co), 3.8) * (g[top] - 3.8)
        f, h = np.exp(lg), g[1] - g[0]
        out.append(((g * f).sum() * h / (2 * PI), (g * g * f).sum() * h / (2 * PI**2)))
    x = np.array([1 / 4, 1 / 6, 1 / 9])
    return [float(np.polyval(np.polyfit(x, [o[j] for o in out], 2), 0)) for j in (0, 1)]


def h1():
    k3, k4 = kappas()
    if MUT == "h1":
        k4 *= 2
    return abs(k3 / 5.54e-3 - 1) < 0.08 and abs(k4 / 1.31e-3 - 1) < 0.08, (
        "shared nats for one plain field: %.2e x area/gap^2 in three directions (READ 5.54e-3), %.2e x volume/gap^3 "
        "in four (READ 1.31e-3)" % (k3, k4))


# ------------------------------------------------------------------ H2 to H4: the neck's planes
def patch(gap, i, kinds=KINDS):
    """radius, m, of the ball on the two planes within which they share N pairs; a pair takes two nats x ln 2 at least"""
    V = 2 * N * math.log(2) * (gap * A[i]) ** (3 if MUT != "h2" else 2) / (1.31e-3 * kinds)
    return (3 * V / (4 * PI)) ** (1 / 3)


def h2():
    r = {g: [patch(g, i) for i in (0, 1)] for g in (3.71, 5.5, 8.4)}
    one = [patch(8.4, i, 1) for i in (0, 1)]
    body = [1.31e-3 * KINDS * 0.07 / (5.5 * A[i]) ** 3 / (2 * math.log(2)) / N for i in (0, 1)]
    clocks = [r[5.5][i] / A[i] for i in (0, 1)]
    ok = 2e-7 < r[3.71][0] < 1e-6 and 5e-6 < r[5.5][1] < 3e-5 and one[1] < 5e-5 and min(body) > 1e10 \
        and 5e9 < clocks[0] < 3e11
    return ok, "N shared pairs lie within %s; with one kind of field at 8.4 throats %s m. Under a body's own 0.07 m3 " \
        "%s N. The patch is %s throats wide" % (
            ", ".join("%s m at %s throats" % (pair(lambda i: v[i]), g) for g, v in r.items()),
            pair(lambda i: one[i]), pair(lambda i: body[i]), pair(lambda i: clocks[i]))


def h3():
    near = 1.31e-3 * KINDS * (4 * PI / 3 * 3.2**3 - (4 * PI / 3 if MUT != "h3" else -1e6)) / 3.8**3 / (2 * math.log(2))
    grow = (8.4 / 3.8) ** 3, (5.5 / 4.2) ** 3
    return near < 0.05, "round the throat itself, out to 3.2 of its radii: %.3f of one pair. Drawing the planes from " \
        "8.4 to 3.8 throats makes them share %.0f times more, from 5.5 to 4.2 %.1f times" % (near, *grow)


def h4():
    def E(i):
        return 3 * PI * A[i] ** 2 * C**4 / (8 * G * ELL[i])
    each = [E(i) / N * A[i] / (HB * C) for i in (0, 1)]                   # the README's own bit, in hbar c/a
    cost = {g: 1.3 / g / each[0] * (1 if MUT != "h4" else 100) for g in (3.71, 5.5, 8.4)}
    return abs(each[0] / each[1] - 1) < 0.1 and 0.1 < each[0] < 0.25 and 0.5 < cost[8.4] < cost[3.71] < 3, \
        "a bit of the README weighs %.2f hbar c/a; at 1.3 hbar c/gap a pair, N pairs weigh %s" % (
            each[0], ", ".join("%.1f E at %s throats" % (v, g) for g, v in cost.items()))


# ------------------------------------------------------------------ H5 to H7: how many planes, and which can be reached
def h5():
    sys.path.insert(0, next(d for d in REPO if os.path.exists(os.path.join(d, "magnetic_weight.py"))))
    import magnetic_weight as mw
    loop, a = mw.Loop(20), mw.ratio(1.0)
    b = (1.0, 1.05, 1.11, 1.25, 1.4, 1.6)
    t = {n: [float(loop.barrier(x, a * n ** (0.25 if MUT != "h5" else -1))[0]) for x in b] for n in (2, 3, 10, 1e10)}
    last = {n: float(np.interp(-79, [-v for v in t[n]], b)) for n in t}
    ok = abs(t[2][0] / 135.2 - 1) < 0.02 and last[1e10] > 1.04 and last[3] < last[2] + 1e-9 and t[1e10][0] > 88
    return ok, "with 1/n of a lone plane's push each, what holds a line at b = 1: " + ", ".join(
        "%.0f (n = %g; lines last a write up to b = %.2f)" % (t[n][0], n, last[n]) for n in t)


def h6():
    """still, flat: at each plane the bend drops by its push; a stack of n like planes, bend +1 above and -1 below"""
    out = []
    for n in range(1, 8):
        s = [1 - 2 / n * j for j in range(n + 1)]
        out.append(abs(s[-1] + 1) < 1e-12 and (n % 2 == 1 or min(abs(v) for v in s[1:-1]) < 1e-12))
    s3 = [1 - 2 / 3 * j for j in range(4)]
    fit = [5e-5 / (3.71 * A[i]) for i in (0, 1)]
    if MUT == "h6":
        s3[1] = 0
    return all(out) and abs(s3[1] - 1 / 3) < 1e-12 and fit[1] > 1e10, \
        "n like planes stand still with 1/n of the push each, the bulk between bent by 1 - 2j/n: nought in the middle " \
        "for an even n, a third for three. Gravity's tests leave room for %s of them" % pair(lambda i: fit[i], "%.0e")


def h7():
    """a tube is one unbroken wall; whatever runs from plane 0 to plane 2 meets plane 1 an odd number of times"""
    rng, odd = np.random.default_rng(7), 0
    for _ in range(400):
        z = np.cumsum(rng.normal(size=300))
        z = (z - z[0]) - (z[-1] - z[0]) * np.linspace(0, 1, 300) + np.linspace(0.0, 2.0, 300)
        s = np.sign(z - (1.0 if MUT != "h7" else 2.5))
        odd += int((np.diff(s) != 0).sum() % 2 == 1)
    n = 9
    reach = {j: [k for k in range(n) if abs(k - j) == 1] for j in range(n)}
    return odd == 400 and max(len(v) for v in reach.values()) == 2 and len(reach[0]) == 1, \
        "%d of 400 unbroken ways from one plane to the next but one cross the one between, an odd number of times. " \
        "So a neck reaches only the next plane on each side: two at most, one if ours is the outermost or half of a " \
        "pair" % odd


# ------------------------------------------------------------------ H8, H9
def h8():
    """whole steps with a start of 0 or 1/2 (761): our push goes from cell -m to +m; a pair needs a cell with number 0"""
    can = {}
    for start in (0, 0.5):
        for k in range(1, 7):                        # a lone plane of k steps
            if (k / 2 - start) % 1 == 0:
                can[k] = start == 0 or MUT == "h8"   # number nought is there only if the start is nought
    return can == {1: False, 2: True, 3: False, 4: True, 5: False, 6: True}, \
        "a cell of number nought lies between two like halves only if a lone plane's push is an even number of " \
        "steps: " + str(dict(sorted(can.items())))


def h9():
    d = [3.71 * A[i] / ELL[i] for i in (0, 1)]
    bend = (0.0 if MUT != "h9" else 0.1, 1 / 3)       # of the bulk's own, between two planes and among three
    rate = [[b * v for v in d] for b in bend]
    return max(rate[0]) == 0 and rate[1][0] < 1e-7, "two like planes run by one clock exactly; the middle and the " \
        "outer one of three differ by %s, %s s in a day" % (
            pair(lambda i: rate[1][i]), pair(lambda i: rate[1][i] * 86400))


def h10():
    """what a body's 70 kg takes of their matter, if it lies beside ours: as thin as weight lets it be round the Earth"""
    most = 4e-9 * 5.972e24 / (4 * PI / 3 * 3.844e8 ** (3 if MUT != "h10" else 2))      # READ 4e-9 Earths; Moon's path
    halo = 0.4 * 1.783e-27 * 1e6                                                       # 0.4 GeV a cubic centimetre
    ball = [(3 * 70 / (4 * PI * d)) ** (1 / 3) for d in (most, halo)]
    return 1e3 < ball[0] < 2e4 and 1e7 < ball[1] < 1e8, "their matter round the Earth is at most %.0e kg/m3 on the " \
        "mean, so 70 kg of it fills a ball of %.0f km; spread as thin as the dark matter, one of %.0f km" % (
            most, ball[0] / 1e3, ball[1] / 1e3)


def h11():
    """785 (1) on the record's law (LACK-769, 1): strength at a plane = G5 x stretch^2/(sum of stretch^2).  Planes that
    push outward (> 0) in a still bulk: the stretch has one top, so one strongest gravity.  Alike sides put it at ours"""
    rng, one = np.random.default_rng(11), 0
    for _ in range(3000):
        n = int(rng.integers(2, 7))
        push = rng.uniform(0.05, 1, n) * (1 if MUT != "h11" else rng.choice([-1, 1], n))
        slope = rng.uniform(0.1, 0.9) * abs(push.sum()) - np.concatenate([[0], np.cumsum(push)])  # up, then down
        tops = [j for j in range(n) if slope[j] > 0 > slope[j + 1]]
        h = np.concatenate([[0], np.cumsum(slope[1:-1] * rng.uniform(0.05, 2, n - 1))])   # log of the stretch at each
        one += len(tops) == 1 and h.max() - h[tops[0]] < 1e-12
    half = math.log(2) / 2
    return one == 3000 and abs(math.exp(-2 * half) - 0.5) < 1e-12, "%d of 3000 stacks have one strongest place. A " \
        "light plane at depth y has e^(-2y/l) of our strength: half our gravity lies %.2f l away, %s m" % (
            one, half, pair(lambda i: half * ELL[i]))


def h12():
    """how far to the side a slanted tube could reach for all of E: its wall costs (push + lines) x 4 pi a^2 a metre"""
    b, bill, inE = 1.0, 43.9, (5.7e-8, 8.8e-11)                          # LACK-769 and CHECK-769: 10.98 (1 + 3 b^2)
    perlen = 4 * PI * (math.sqrt(1 + b * b) if MUT != "h12" else 1e-3)
    d = [bill / inE[i] / perlen * A[i] for i in (0, 1)]
    return 1e-10 < d[0] < 1e-9 and 1e-6 < d[1] < 1e-5, "all of E pays for a tube that comes out %s m to the side" % (
        pair(lambda i: d[i]))


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12]


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for f in CHECKS:
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "--only", f.__name__],
                               env=dict(os.environ, SHARED_MUT=f.__name__), capture_output=True, text=True)
            hit = r.returncode != 0 and "FAIL" in r.stdout
            bad += not hit
            print("mutant %s: %s" % (f.__name__, "caught" if hit else "NOT CAUGHT " + r.stderr[-200:]))
        return bad
    todo = [f for f in CHECKS if "--only" not in sys.argv or f.__name__ == sys.argv[-1]]
    bad = 0
    for f in todo:
        ok, text = f()
        bad += not ok
        print("%s %s: %s" % ("ok  " if ok else "FAIL", f.__name__.upper(), text))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
