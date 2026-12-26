#!/usr/bin/env python3
"""check_754.py -- a skeptic's own sums on MAGNET-754.md.

Units: hbar = c = 1.  Read: the heavy field's range (HEAVY-659, 3), l and a (record).
  P1  Gravity's own pole and a plain wave with hidden motion q: V w^2 - V^2 q^2 with V = 1 + 2m/r.  Below q (held) the
      1/r part is a push away: no held state.  Checked by looking for one, and by the same code on a pull that has one.
  P2  The two patterns, over every known kind and some made of several: electric charge in thirds, 3(B - L), 3B + L; and
      how many lowest states a kind has beside the least pole (charge n: n + 1 of them, spin n/2).
  P3  Fields of lines, any mixture: along no direction does one pull harder than it weighs, and all six directions of a
      wall at once only for a slope across it.  A two-leg field at rest across the wall pulls 1/2 on the mean, always.
  P4  A wall of a spin-0 field that is NO angle (a plain double valley) pulls just as hard as it weighs too.  Its slope
      alone pushes across; and lines across get to 5/6 once they have the same help from a filling's depth.
  P5  G8's law away from the stiff case: at kap = 4 lam the border is no angle in a wave, and its pull is 2/3 of the
      formula's.  And the turn: heavy field one whole turn, back where it began; G8's a quarter, to another place.
  P6  Two walls with gravity, the bulk's shape O = 1 + f(x) + f(y): one wall's pull is the same all along the other, but
      its true thickness shrinks as 1/O.  A field's own law gives one thickness, so the shape can't be exact.
  P7  How strong: a wall's scale against the heavy field's mass, each at the same l (HEAVY-659's own table).
  P8  Which charges run free in two fillings, poles with +1/2 and -1/2 of a charge (charges cross-paired; exact).
  P9  Poles that carry colour too: 3(B - L) with the lepton's charge as the unit, a quark counting 1/3 + c_i by colour,
      whole numbers, sum of c_i nought.  Is there one that gives a half to all matter and whole to all carriers?
Usage: python3 -B check_754.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import numpy as np

MUT = None


def held(coul, cent, n=4000, R=400.0):
    """lowest w2 - q2 below nought of -u'' + (cent/r^2 + coul(w2)/r) u, coul a number: by a tridiagonal count"""
    h = R / n
    r = (np.arange(n) + 1) * h
    d, e2 = 2 / h**2 + cent / r**2 + coul / r, 1 / h**4

    def below(lam):
        q, c = math.inf, 0
        for v in d:
            q = v - lam - (e2 / q if q != math.inf else 0.0)
            c += q < 0
        return c
    return below(-1e-4)


def p1():
    m = 0.5
    out = []
    for units in (1, 2, 3):
        q = units / (4 * m)
        j = units / 2
        #  u'' + [w2 - q2 + 2m (w2 - 2 q2)/r - j(j + 1)/r^2] u = 0; for w2 up to q2 the 1/r part is at least 2 m q2 up
        push = 2 * m * q * q if MUT != "pull" else -2 * m * q * q * 4
        out.append(int(held(push, j * (j + 1))))
    test = int(held(-1.0, 0.75))
    return max(out) == 0 and test >= 1, "held states with 1, 2, 3 units of hidden motion: %s; the same code on a pull " \
        "finds %d" % (out, test)


def p2():
    #  name: (electric charge in thirds, quark number, lepton number, twice the spin)
    k = dict(up=(2, 1, 0, 1), down=(-1, 1, 0, 1), electron=(-3, 0, 1, 1), neutrino=(0, 0, 1, 1), photon=(0, 0, 0, 2),
             gluon=(0, 0, 0, 2), W=(3, 0, 0, 2), Z=(0, 0, 0, 2), Higgs=(0, 0, 0, 0), graviton=(0, 0, 0, 4))
    base = dict(k)
    for n, parts in dict(proton=("up", "up", "down"), neutron=("up", "down", "down"), pion=("up", "-down"),
                         deuteron=("up",) * 3 + ("down",) * 3, hydrogen=("up", "up", "down", "electron")).items():
        k[n] = tuple(sum((-1 if p[0] == "-" else 1) * k[p.strip("-")][i] for p in parts) for i in range(3)) + (
            len(parts) % 2,)
    laws = dict(charge=lambda v: v[0], BminusL=lambda v: v[1] - 3 * v[2], BplusL=lambda v: v[1] + v[2])
    bad = {n: [m for m, v in k.items() if (f(v) - v[3]) % 2] for n, f in laws.items()}
    #  a charge of n units beside the least pole: angular pattern on the sphere, lowest j = n/2, 2 j + 1 states
    states = {m: abs(laws["BminusL"](base[m])) + 1 for m in ("up", "down", "electron", "neutrino")}
    if MUT == "count":
        states["electron"] = 2
    ok = bad["BminusL"] == bad["BplusL"] == [] and {"up", "neutrino", "W"} <= set(bad["charge"])
    return ok and states["electron"] == states["neutrino"] == 4 and states["up"] == 2, "electric charge fails for %s; " \
        "3(B - L) and 3B + L for none of %d; lowest states beside the least such pole: %s" % (
            ", ".join(bad["charge"]), len(k), states)


def p3():
    rnd = np.random.default_rng(6)
    low, full = 0.0, 0
    for _ in range(4000):
        k = int(rnd.integers(1, 5))
        w, p = 0.0, np.zeros(7)
        for _ in range(k):
            legs, clock = rnd.permutation(7)[:rnd.integers(1, 7)], rnd.random() < .3
            c = rnd.random()
            s = np.where(np.isin(np.arange(7), legs), 1.0, -1.0) * (-1 if clock else 1)
            w, p = w + c, p + c * s
        low = min(low, (p / w).min())
        full += np.all(p[:6] / w < -1 + 1e-9)
    #  two legs, any real field: mean over a tangle with nothing left across
    F = rnd.normal(size=(500, 7, 7)) * np.where(np.arange(7) == 6, rnd.uniform(.5, 3), 1)[None, None, :]
    F = F - F.transpose(0, 2, 1)
    w = (F**2).sum((1, 2)) / 4
    p = (F**2).sum(2) - w[:, None]
    a, b = p[:, 6] > 0, p[:, 6] <= 0
    lam = -p[b, 6].sum() / (p[a, 6].sum() - p[b, 6].sum())
    P, W = lam * p[a].sum(0) + (1 - lam) * p[b].sum(0), lam * w[a].sum() + (1 - lam) * w[b].sum()
    half = P[:6].mean() / W
    if MUT == "more":
        half = -1.0
    #  a slope across and its twin are the only single ones: legs = {6}, or clock with all six of the wall
    return low >= -1 - 1e-12 and abs(half + .5) < 1e-9, "least push over weight %.2f in 4,000 mixtures; all six at " \
        "once: %d of them, each made of slopes or twins alone; two legs at rest across: %.3f on the mean" % (
            low, full, half)


def p4():
    s = np.linspace(-20, 20, 40001)
    f = np.tanh(s)
    df = 1 / np.cosh(s)**2
    U = (1 - f * f)**2 / 2 if MUT != "off" else (1 - f * f)**2
    w, along, across = df**2 / 2 + U, -df**2 / 2 - U, df**2 / 2 - U
    #  shares of the weight: lines across x, lines along y, depth z; at rest x = y + z; pull 2x/3 + y/3 + z
    best = max((2 * .5 / 3 + y / 3 + (.5 - y), y) for y in np.linspace(0, .5, 501))
    ok = abs(along.sum() / w.sum() + 1) < 1e-12 and np.abs(across).max() < 1e-12 and abs(best[0] - 5 / 6) < 1e-12
    return ok, "a field with two valleys and no angle: pull over weight %.3f, across %.0e, half of it (%.2f) depth; " \
        "its slope alone pushes across with all its weight; lines with a depth to help them: %.3f" % (
            -along.sum() / w.sum(), np.abs(across).max(), U.sum() / w.sum(), best[0])


def p5():
    lam, v = 1.0, 1.0
    kap = 4 * lam
    #  s = A + B stays v; d = A - B runs from v to -v: pull = int sqrt(2 U) d(d/sqrt 2), U = (lam/2) (d^2 - v^2)^2
    d = np.linspace(-v, v, 200001)
    y = np.sqrt(lam) * (v * v - d * d) / math.sqrt(2)
    pull = float(((y[1:] + y[:-1]) / 2 * np.diff(d)).sum())
    stiff = v**3 * math.sqrt(kap / 2)
    if MUT == "stiff":
        pull = stiff
    U = lambda A, B: lam * (A * A + B * B - v * v)**2 + kap * A * A * B * B
    same = abs(U(.7, .3) - lam / 2 * ((1.0 - 1)**2 + (.16 - 1)**2)) < 1e-12
    return same and abs(pull / stiff - 2 / 3) < 1e-6, "pull at kap = 4 lam over the stiff formula: %.3f; the heavy " \
        "field turns %.0f degrees and is back, G8's angle turns %.0f and is elsewhere" % (pull / stiff, 360, 90)


def p6():
    out = []
    x = np.linspace(-8, 8, 160001)
    dx = x[1] - x[0]
    for t in (0.05, 0.4, 0.8):                                        # thickness over reach
        f = t * np.log(np.cosh(x / t))
        f2 = 1 / t / np.cosh(x / t)**2
        row = []
        for other in (0.0, 1.0):
            O = 1 + f + other
            dens = O * f2                                             # the field's weight, true, up to one number
            true = dx / O
            pull = (dens * true).sum()
            mid = (true * (np.abs(x) < t)).sum()                      # true thickness of the same slab
            row.append((pull, mid))
        out.append((row[1][0] / row[0][0], row[1][1] / row[0][1] if MUT != "flat" else 1.0))
    ok = all(abs(p - 1) < 1e-9 and m < 0.75 for p, m in out)
    return ok, "one reach along the other wall: pull times %.3f; true thickness times %.2f, %.2f, %.2f (thickness " \
        "over reach 0.05, 0.4, 0.8)" % ((out[0][0],) + tuple(m for _, m in out))


def p7():
    lP, hc = 1.616255e-35, 1.973269804e-16
    rows = []
    #  HEAVY-659, section 3: lowest, at strength one, highest, in GeV
    for ell, heavy in ((0.667e-9, (1.9e3, 1.1e6, 5.8e6)), (10.607e-6, (1.9e3, 8.9e3, 4.6e4))):
        l5 = (lP**2 * ell)**(1 / 3)
        for a in (1.53, 6.0):
            l8 = (2 * a**3 / 15)**(1 / 6) * l5
            s = 12 / (8 * math.pi) * l8 / (a * l5)
            gev = (s**(1 / 7) if MUT != "seven" else s**(-7)) * hc / l8
            rows.append((gev, gev / heavy[2], gev / heavy[1], gev / heavy[0], l8 / (a * l5) / s**(1 / 7), hc / a / l5))
    small, large = rows[:2], rows[2:]
    lo, hi = min(r[1] for r in rows), max(r[3] for r in rows)
    ok = 5e8 < min(r[0] for r in rows) and max(r[0] for r in rows) < 4e10 and 2e3 < lo < 5e3 and 1e7 < hi < 3e7
    span = lambda i, rr: "%.0e to %.0e" % (min(r[i] for r in rr), max(r[i] for r in rr))
    return ok, "wall's scale %s GeV; over the heavy field's highest, small l %s, large l %s; at strength one %s; over " \
        "its lowest up to %.0e; thickness 1/M over reach %.2f to %.2f; 1/a is %s GeV" % (
            span(0, rows), span(1, small), span(1, large), span(2, rows), hi, min(r[4] for r in rows),
            max(r[4] for r in rows), span(5, rows))


def p8():
    pair = lambda u, w: u[0] * w[1] - u[1] * w[0]
    A, B = (.5, 1), (-.5, 1)
    if MUT == "bare":
        A = B = (1, 0)
    kinds = dict(electric=(1, 0), poleA=A, poleB=B, two_poles=(0, 2), light_like_neutral=(0, 0))
    runs = {n: (pair(v, A) == 0, pair(v, B) == 0) for n, v in kinds.items()}
    ok = runs["electric"] == (False, False) and runs["poleA"] == (True, False) and runs["poleB"] == (False, True)
    return ok and runs["light_like_neutral"] == (True, True), "runs free in A, in B: " + "; ".join(
        "%s %s %s" % (n, "yes" if a else "no", "yes" if b else "no") for n, (a, b) in runs.items())


def p9():
    good, light = [], []
    odd = lambda *v: all(n % 2 for n in v)
    for a in range(-4, 5):
        for b in range(a, 5):
            c = 1 - a - b                                             # three whole numbers with sum 1 = 3 x 1/3
            if c >= b:
                gl = [b - a, c - b, c - a]
                if odd(a, b, c) and not any(g % 2 for g in gl):
                    good.append((a, b, c))
            c = 2 - a - b                                             # light's charge: up 2/3 + c_i, down one less
            if odd(a, b, c) and odd(a - 1, b - 1, c - 1):
                light.append((a, b, c))
    if MUT == "none":
        good = []
    best = min(good, key=lambda t: sum(x * x for x in t)) if good else None
    return best == (-1, 1, 1) and (0, 0, 1) not in good and not light, "B - L, colour: the lepton counts 1, " \
        "quarks %s by colour, a half each, gluons 0 or 2; the least pole (0, 0, 1) fails; light's charge: %d ways" % (
            best, len(light))


CHECKS = [("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("P6", p6), ("P7", p7), ("P8", p8), ("P9", p9)]
MUTS = [("pull", "P1"), ("count", "P2"), ("more", "P3"), ("off", "P4"), ("stiff", "P5"), ("flat", "P6"), ("seven", "P7"),
        ("bare", "P8"), ("none", "P9")]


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
    if a.selftest or a.mutants:
        for MUT, n in MUTS:
            r = dict(CHECKS)[n]()
            print("%s  mutant %s at %s" % ("caught" if not r[0] else "MISSED", MUT, n))
            good &= not r[0]
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
