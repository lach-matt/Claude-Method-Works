#!/usr/bin/env python3
"""hold_760.py -- item 760: what holds the coin's throat steady, and what that does to its size and its cost.

M, 760: "Yes, look for what holds the coin's throat open and steady", and "any magnetism in the corridor is an active
part of the corridor and not something crossing/traversing it".  The board's own first sums.  Five dimensions, round,
no spin, a thin holder of radius a that light passes without touching.  Side i: f_i = 1 - M_i/r^2 + c/r^4, with c
from a field whose lines run through the throat (they thread the three-sphere; the same on both sides).  ASSUMED:
that field as a stand-in for the magnetic lines of the record, which lie on our plane.  Units: a = 1 in H1 to H3 (m =
M/a^2, Q = c/a^4); in H4 to H6 lengths in radii of a hole of the README's energy E, weights in E.  eta is the
holder's stiffness, dp/dsigma: 0 for dust, 1/3 for a gas of light, 1 for as stiff as light allows.

The holder moves as da^2/dt^2 = -V(a), V = f1 - F1^2, F1 = (s + (f1 - f2)/s)/2, s = -(8 pi G/3) sigma a, and what it
is made of keeps d(sigma a^3) = -p d(a^3).  It stands still where V = V' = 0 and V'' > 0.
  H1 (computed; exact for sides alike) WITHOUT LINES IT NEVER STANDS STILL for any eta from 0 to 1, whatever the
     sides weigh.
  H2 (exact) WITH LINES, sides alike:  V'' = 20Q - 6m - 2(m - 2Q)^2/f + (2 + 3 eta)(4m - 6Q - 2),  f = 1 - m + Q.  It
     is above nought in a wide band.  At Q = 1: for m from 0 (dust), 1 (light gas) and 1.5 (stiffest) up to 2.
  H3 (exact) A NEARLY COLD THROAT (Q = 1, m near 2) is steady for every stiffness: V'' = 8, a swing of 2c/a by its
     own clock.
  H4 (computed) THE README'S OWN SIZE.  With Q = 1.01, ours 0.655 E before and theirs 1.650 E, eta = 1/3: steady
     through the whole passage, the size changes by 1 or 2 parts in 1,000, the colours run from 0.52 to 1.96, theirs
     pays, and the holder's own energy is -3.5 E.  The plain coin (758) had to be 1.41 wide, took -6.8 E and ran off.
  H5 (computed) THE ROOT LAW.  If only the weight W is over at one time, the holder's energy goes as the root of W.
  H6 (exact) THE BREATH (671).  If for each lump that goes over an equal weight, seen from far on our side, comes
     back, each mouth weighs what it did: nothing gained and nothing lost (750), and W is one lump.
Run: python3 hold_760.py   |   --selftest   |   --mutants          (some 10 s; numpy)

"""
import math
import sys

import numpy as np

sys.dont_write_bytecode = True


def curve(m1, m2, Q, eta, h=1e-4):
    """V'' of a holder at rest at a = 1 (numerically, from its own law)"""
    f = lambda r, m: 1 - m / r ** 2 + Q / r ** 4
    q1, q2 = math.sqrt(f(1, m1)), math.sqrt(f(1, m2)); s = q1 + q2; sp = (m1 - 2 * Q) / q1 + (m2 - 2 * Q) / q2
    spp = -(2 + 3 * eta) * (sp - s)                                          # from d(sigma a^3) = -p d(a^3)

    def V(r):
        d = r - 1; ss = s + sp * d + spp * d * d / 2
        return f(r, m1) - ((ss + (f(r, m1) - f(r, m2)) / ss) / 2) ** 2
    return (V(1 + h) - 2 * V(1) + V(1 - h)) / h ** 2


def closed(m, Q, eta):
    return 20 * Q - 6 * m - 2 * (m - 2 * Q) ** 2 / (1 - m + Q) + (2 + 3 * eta) * (4 * m - 6 * Q - 2)


def passage(M1, M2, c, eta, W=1.0, n=60, a0=1.0, back=False):
    """the README goes over in n lumps, the size by the holder's own law; rows (M1, M2, a, q1, q2, V'' a^2, s, Q)"""
    f = lambda r, M: 1 - M / r ** 2 + c / r ** 4; fp = lambda r, M: 2 * M / r ** 3 - 4 * c / r ** 5
    q1, q2 = math.sqrt(f(a0, M1)), math.sqrt(f(a0, M2)); S0 = -(q1 + q2) / a0
    K = S0 + ((fp(a0, M1) / (2 * q1) + fp(a0, M2) / (2 * q2)) - 2 * S0) / 3   # density plus push at a0
    S = lambda r: S0 + K / (1 + eta) * ((a0 / r) ** (3 * (1 + eta)) - 1)
    sp = lambda r: -S(r) + 3 * K * (a0 / r) ** (3 * (1 + eta))                # slope of s = -r S
    G = lambda r, A, B: fp(r, A) / (2 * math.sqrt(f(r, A))) + fp(r, B) / (2 * math.sqrt(f(r, B))) - sp(r)

    def rest(r, A, B):
        for _ in range(40):
            h = 1e-6 * r; g = G(r, A, B); step = g * 2 * h / (G(r + h, A, B) - G(r - h, A, B)); r -= step
            if abs(step) < 1e-13 * r:
                return r
        raise ValueError("no rest")
    a, A, B, w, rows = a0, M1, M2, W / n, []
    for k in range(n + 1):
        g1, g2 = f(a, A), f(a, B); Q = c / a ** 4
        if min(g1, g2) <= 0:
            return None
        ss = -a * S(a)
        Vf = lambda r: f(r, A) - ((-r * S(r) + (f(r, A) - f(r, B)) / (-r * S(r))) / 2) ** 2
        h = 2e-4 * a; bend = (Vf(a + h) - 2 * Vf(a) + Vf(a - h)) / h ** 2 * a * a
        rows.append((A, B, a, math.sqrt(g1), math.sqrt(g2), bend, ss, Q))
        if k == n:
            return rows
        for go in ((w, -w) if back else (w,)):       # light passes: q1 + q2 at the throat stays (light_750.py, L5)
            p1, p2 = math.sqrt(f(a, A)), math.sqrt(f(a, B)); A += go; n1 = math.sqrt(f(a, A))
            B = a * a * (1 + c / a ** 4 - (p1 + p2 - n1) ** 2)
        a = rest(a, A, B)


GOOD = (0.6551, 1.650, 1.011)


def h1(mut):
    worst = -9e9; Q = 0.0 if not mut else 1.0
    for eta in (0.0, 1 / 3, 1.0):
        for m1 in np.linspace(0, 0.995, 41):
            for m2 in np.linspace(m1, 0.995, 21):
                worst = max(worst, curve(m1, m2, Q, eta))
    top = max(closed(m, 0, e) for m in np.linspace(0, 0.9999, 4001) for e in (0, 0.5, 1))
    return worst < 0 and top < 0, "V'' at the most %.2f without lines (sides alike: %.2f)" % (worst, top)


def h2(mut):
    rng = np.random.default_rng(2); worst = 0.0
    for _ in range(300):
        Q = rng.uniform(0, 1.6); m = rng.uniform(0, 0.97 + Q); e = rng.uniform(0, 1)
        worst = max(worst, abs(curve(m, m, Q, e) - closed(m, Q, e)) / (1 + abs(closed(m, Q, e))))
    low = []
    for e in (0.0, 1 / 3, 1.0):
        ok = [m for m in np.linspace(0, 1.9999, 20000) if closed(m, 1.0 if not mut else 0.3, e) > 0]
        low.append((min(ok), max(ok)) if ok else (9, 9))
    good = worst < 1e-3 and low[0][0] < 1e-3 and abs(low[1][0] - 1) < 0.01 and abs(low[2][0] - 1.5) < 0.01 and min(
        x[1] for x in low) > 1.99
    return good, "the formula holds to %.0e; at Q = 1 steady for m from %.2f, %.2f, %.2f up to 2" % (
        worst, low[0][0], low[1][0], low[2][0])


def h3(mut):
    eps = 1e-6; Q = 1.0 if not mut else 0.5
    v = [closed(1 + Q - eps, Q, e) for e in (0.0, 0.5, 1.0)]
    return all(abs(x - 8) < 1e-3 for x in v), "V'' = %s for three kinds of stiffness" % ", ".join("%.3f" % x for x in v)


def h4(mut):
    M1, M2, Q = GOOD if not mut else (0.0, 1.0, 0.45)
    try:
        r = passage(M1, M2, Q, 1 / 3)
    except ValueError:
        return False, "it runs off"
    if r is None:
        return False, "a side shuts"
    size = max(x[2] for x in r) / min(x[2] for x in r) - 1; cost = max(2 * x[2] * x[6] for x in r)
    ok = min(x[5] for x in r) > 0 and size < 5e-3 and abs(cost - 3.53) < 0.05 and r[-1][1] > 0
    ok = ok and 0.5 < r[0][4] / r[0][3] and r[-1][4] / r[-1][3] < 2
    note = "V'' from %.1f up, size changes by %.1e, colours %.2f to %.2f, theirs %.2f to %.2f E, holder -%.2f E"
    return ok, note % (
        min(x[5] for x in r), size, r[0][4] / r[0][3], r[-1][4] / r[-1][3], r[0][1], r[-1][1], cost)


def h5(mut):
    M1, M2, Q0 = GOOD; g1, g2 = 1 - M1 + Q0, 1 - M2 + Q0; cost = []
    for W in (1.0, 0.1, 0.01, 1e-4):
        k = W if not mut else 1.0; Q = 1 + (Q0 - 1) * k
        r = passage(1 + Q - g1 * k, 1 + Q - g2 * k, Q, 1 / 3, W=W, n=20)
        cost.append(max(2 * x[2] * x[6] for x in r) if r and min(x[5] for x in r) > 0 else 0)
    law = [c / math.sqrt(W) for c, W in zip(cost, (1.0, 0.1, 0.01, 1e-4))]
    # [Item 760, 2026-12-27: the figure for one quantum is the bare root law carried on to 1 in 4e27.  It is NOT reached:
    #  light takes ever longer through a nearly cold throat, so many quanta are inside at once, and three helpers find
    #  1e-9 to 4e-8 E instead (OPEN-INFO-761.md 1.3).]
    return max(law) / max(min(law), 1e-9) < 1.05, "holder's energy %s E for 1, 0.1, 0.01, 0.0001 of E over at a "\
        "time; the bare root law at 1 in 4e27 (not reached): %.0e E" % (
            ", ".join("%.3g" % c for c in cost), cost[0] * math.sqrt(1 / 4e27))


def h6(mut):
    M1, M2, Q = GOOD; r = passage(M1, M2, Q, 1 / 3, n=60, back=not mut)
    d = max(abs(r[-1][0] - M1), abs(r[-1][1] - M2))
    return d < 1e-9, "after a whole README over and an equal weight home, the mouths' weights are off by %.0e E" % d


CHECKS = [("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4), ("H5", h5), ("H6", h6)]


def main():
    if "--mutants" in sys.argv:
        got = [(n, not f(True)[0]) for n, f in CHECKS]
        print("\n".join("%-3s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("%d/%d mutants caught" % (sum(c for _, c in got), len(got))); return 0 if all(c for _, c in got) else 1
    res = [(n,) + f(False) for n, f in CHECKS]
    for n, ok, note in res:
        print("%-5s %-3s %s" % ("ok" if ok else "FAIL", n, note))
    print("hold_760: %d/%d" % (sum(r[1] for r in res), len(res))); return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
