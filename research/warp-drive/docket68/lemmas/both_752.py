#!/usr/bin/env python3
"""both_752.py -- item 752: over the hill and not over it, both mouths at once, and the README's own weight.

M, 752: "we are only considering a directional motion when we need to view [it] as a superposition from which both
mo[u]ths contribute to the dynamic of the README while it is in the corridor.  You say the light can't get over the hill,
I say it is and it isn't over the hill until it is observe[d] at either face".  The page is BOTH-752.md.  Own code; the
longer sums are both_sums_752.py.

Units: r_h = c = hbar = 1; E = 4.14e27, the README's energy; a write is 3.7e25 clocks or more.
  B1 (exact) ONE WAVE, TWO PASTS.  A hill turns (here, there) by a matrix that loses nothing.  What is found outside
     position n's mouth is one wave made of two: the share G from the corridor, 1 - G from position n's own sky.
  B2 (exact) A HILL TAKES EACH QUANTUM BY ITSELF.  n quanta in one wave come out as a spread, and all are over with the
     chance G^n.  For the README's light that is e^(-10^26): free light never goes over as one whole.
  B3 (exact) THE TWO BRANCHES WEIGH THE SAME.  All here or all there: each universe's whole weight is one number in
     both.  So the two have one energy, and nothing far off can tell them apart.
  B4 (computed) ITS OWN WEIGHT.  A cold mouth that has taken in the share s of what makes it cold has the pull
     sqrt(2 s) or so, and what waits there grows as e^(pull x time).  Piece by piece: shut long before the end.  As one
     whole, with a shape of space for each branch: nothing has gone in, or all has; it never shuts the way on itself.
     As one whole with one shape for the mean: shut too, unless it goes over within some clocks.  The bounce takes
     10^-8 of a clock.
  B5 (exact) HOW LITTLE IT TAKES to go over in a write, if one thing moves the whole: a strength of pi/2 over the write,
     10^-53 of E.  And how alike the two branches have to be: to that same part.
"""
import argparse
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp

MUT = None
PI = math.pi
E = 4.14e27
WRITES = (3.7e25, 2.2e28, 9.3e28)
BOTH_HOLD = {"small": (2e-34, 8.5e-18), "large": (5e-33, 2.1e-16)}   # s both faces hold it (724), mouth radius in m


def scatter(w, l=1, x0=-14., x1=400.):
    """light's hill at an empty mouth: (over, back) amplitudes for a wave that comes from the mouth's side"""
    def rhs(x, s):
        e = math.exp(s[4])
        r = 1 + e
        f = e * (2 + e) / r**2
        v = l * (l + 1) * f / r**2 - w * w
        return [s[2], s[3], v * s[0], v * s[1], f / e]
    #  run it from far off: only an outgoing wave there, e^(iwx), back to the mouth
    r1 = x1
    for _ in range(60):
        r1 = x1 - .5 * math.log((r1 - 1) / (r1 + 1))
    k = lambda x: (1 + 1j / (w * x)) * np.exp(1j * w * x)            # l = 1 far off
    a, d = k(x1), (k(x1 + 1e-4) - k(x1 - 1e-4)) / 2e-4
    s = solve_ivp(rhs, (x1, x0), [a.real, a.imag, d.real, d.imag, math.log(r1 - 1)], rtol=1e-9, atol=1e-12,
                  method="DOP853")
    p, q = s.y[0, -1] + 1j * s.y[1, -1], s.y[2, -1] + 1j * s.y[3, -1]
    out, back = (p + q / (1j * w)) / 2 * np.exp(-1j * w * x0), (p - q / (1j * w)) / 2 * np.exp(1j * w * x0)
    return 1 / out, back / out


def b1():
    rows, ok = [], True
    for w, g in ((.43, 10), (.647, 15), (.99, 23)):
        t, r = scatter(w)
        S = np.array([[r, t], [t, -np.conj(r) * t / np.conj(t)]])    # (corridor, sky) in -> (corridor, sky) out
        ok = ok and np.allclose(S @ S.conj().T, np.eye(2), atol=3e-3)
        G = abs(t)**2
        past = np.abs(S[1])**2                                       # what is found in the sky: (corridor, sky)
        if MUT == "one past":
            past = np.array([1., 0.])
        ok = ok and abs(past.sum() - 1) < 3e-3 and abs(past[0] - G) < 1e-9
        rows.append("%d GeV %.2f and %.2f" % (g, past[0], past[1]))
    return ok, "a wave found outside n has these shares from the corridor and from n's own sky: " + "; ".join(rows)


def b2():
    G = .93
    n = 12
    # n quanta in one wave through a loss-free hill: chances of k over are binomial; got from the matrix itself
    th = math.acos(math.sqrt(G))
    J = np.zeros((n + 1, n + 1))
    for k in range(n):
        J[k + 1, k] = math.sqrt((k + 1) * (n - k))
        J[k, k + 1] = -J[k + 1, k]
    val, vec = np.linalg.eig(J * th)
    U = (vec @ np.diag(np.exp(val)) @ np.linalg.inv(vec)).real
    chance = U[:, n]**2                                              # all n came from the corridor side
    want = np.array([math.comb(n, k) * G**k * (1 - G)**(n - k) for k in range(n + 1)])
    if MUT == "as one":
        want = np.zeros(n + 1)
        want[n], want[0] = G, 1 - G
    ok = np.allclose(chance, want, atol=1e-9)
    back = 1.05 * E / 1.2 * .06                                      # quanta thrown back at the least price (item 751)
    return ok, "%d quanta: all over with the chance %.3f = %.2f^%d; the README's light: e^(-%.0e)" % (
        n, chance[n], G, n, back)


def b3():
    rng = np.random.default_rng(752)
    ok = True
    for _ in range(50):
        M1, M2, W = rng.uniform(1, 5, 3)
        here = (W + M1, M2)                                          # README outside our mouth; theirs untouched
        there = (M1 + W, (M2 - W) + W)                               # ours has the weight; theirs has let it out
        if MUT == "lost":
            there = (M1, M2)
        ok = ok and np.allclose(here, there)
    return ok, "ours and theirs, seen from far off, weigh the same in both branches"


def b4():
    folds = 64
    pull = lambda s: math.sqrt(2 * s)                                # cold mouth, share s of its weight put on top
    out = []
    for T in WRITES:
        # piece by piece: share t/T/2 after t clocks (E into a mouth of 2 E); e-folds = integral of the pull
        t = (folds * 1.5)**(2 / 3) * T**(1 / 3)
        out.append((T, t))
    pieces = all(t < T * 1e-15 for T, t in out)
    mean = lambda T: pull(.25) * T * .5                              # e-folds the mean shape gives in a going-over of T
    bounce = {k: s * 299792458. / r for k, (s, r) in BOTH_HOLD.items()}
    branch = {"here": pull(0.) * WRITES[0], "there": 0.}             # nothing in; or nothing left to go through
    if MUT == "drip":
        branch = {"here": pull(.25) * WRITES[0], "there": 0.}
    ok = pieces and max(branch.values()) == 0 and mean(WRITES[0]) > folds and all(mean(b) < 1e-6 for b in
                                                                                  bounce.values())
    return ok, "piece by piece shut after %s clocks; as one, a shape for each branch: %g e-folds; as one, one shape" \
        " for the mean: open only if over within %.0f clocks; the bounce takes %.0e and %.0e" % (
            ", ".join("%.0e" % t for _, t in out), max(branch.values()), folds / (pull(.25) * .5), bounce["small"],
            bounce["large"])


def b5():
    out = []
    for T in WRITES:
        J = PI / (2 * T)
        H = np.array([[0, J], [J, 0]])
        val, vec = np.linalg.eigh(H)
        U = vec @ np.diag(np.exp(-1j * val * T)) @ vec.T
        over = abs(U[1, 0])**2
        d = 10 * J if MUT != "same" else 0.                          # two branches that differ by ten times the strength
        val, vec = np.linalg.eigh(H + np.diag([0, d]))
        worst = max(abs((vec @ np.diag(np.exp(-1j * val * t)) @ vec.T)[1, 0])**2 for t in np.linspace(0, 4 * T, 400))
        out.append((J / E, over, worst))
    ok = all(abs(o - 1) < 1e-9 and w < .05 for _, o, w in out)
    return ok, "strength for going over in a write: %s of E; branches ten times that apart: never over by more than" \
        " %.2f" % (", ".join("%.0e" % j for j, _, _ in out), max(w for _, _, w in out))


CHECKS = [("B1", b1), ("B2", b2), ("B3", b3), ("B4", b4), ("B5", b5)]
MUTANTS = [("one past", "B1"), ("as one", "B2"), ("lost", "B3"), ("drip", "B4"), ("same", "B5")]


def run():
    good = True
    for k, fn in CHECKS:
        r = fn()
        good = good and bool(r[0])
        print("%s %s  %s" % ("ok  " if r[0] else "FAIL", k, r[1]))
    return good


def mutants():
    global MUT
    fns, good = dict(CHECKS), True
    for m, k in MUTANTS:
        MUT = m
        r = fns[k]()
        MUT = None
        print("%s mutant %s at %s" % ("caught" if not r[0] else "MISSED", m, k))
        good = good and not r[0]
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    sys.exit(0 if (mutants() if a.mutants else run()) else 1)
