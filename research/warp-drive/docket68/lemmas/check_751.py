#!/usr/bin/env python3
"""check_751.py -- a skeptic's own sums on HILL-751.md.

Read from the record: E = 4.14e27 hbar c/r_h, N = 2.5e28 bits, writes of 3.7e25, 2.2e28, 9.3e28 clocks, 3.6e9 strings,
r_h/l5 = 1.52e9.  Assumed: five dimensions, Einstein's law, strings spread evenly and as heavy as they pull.  Units:
r_h = hbar = c = 1; u = 1/r; the strings' own shape is f = (1 - u)^2.
  C1  The strings' own shape, from their weight.  Wall of a wiggle f f'/r, of light 2 f/r^2: their tops, like for like,
      and where they stand.  What the mouth weighs out to r: (2 r - 1) E.
  C2  THE STRINGS DRAW EACH OTHER.  A bundle of strings that bunches sideways feels its own gravity.  By the rule for how
      a bundle of strings narrows (sum of the bend over the string's own two directions, 8 pi G (2/3) rho), a bunching
      pattern has the wall f f'/r - (2/3) 8 pi G rho f = -2 u^4 (1 - u)^2: below nought everywhere.  So it grows.  The
      pace, from the lowest state.  Checked on a wall with a known lowest state, and in four dimensions, where strings
      don't draw each other.  Holds for patterns finer than the mouth.
  C3  The least weight of the README's light, by getting the most room through position n's hill: every shape of wave,
      every colour, best share-out.  Our own waves by our own run up the hill.
  C4  The wiggle's 0.42 to 0.61 E: the colour at which less than one quantum comes back, and each quantum's room for
      bits.
  C5  How long a cold mouth on strings lets anything out once the README's weight goes through at W: k = sqrt(share).
  C6  Strings lead inward too: what a sky at 2.7 K sends down them onto position n's face in a write.
  C7  The joint wave of light and charge: the two walls and the count of ways that are more light than charge.
Usage: python3 -B check_751.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import numpy as np
import sympy as sp

E, N = 4.14e27, 2.5e28
WRITES = (3.7e25, 2.2e28, 9.3e28)
MUT = None


def c1():
    r, a, m = sp.symbols("r a m", positive=True)
    # G^t_t = 3/(2 r^3) d/dr [r^2 (f - 1)] = -8 pi G rho, rho = a/r^3 (strings that neither start nor end)
    f = 1 - 2 / r + 1 / r**2
    rho = sp.simplify(-3 / (2 * r**3) * sp.diff(r**2 * (f - 1), r))
    ok = sp.simplify(rho * r**3) == 3
    u = np.linspace(1e-4, 1 - 1e-4, 200001)
    wig, light = 2 * (1 - u)**3 * u**3, 2 * (1 - u)**2 * u**2
    if MUT == "unlike":
        light = 2 * (1 - u**2) * u**2
    tw, tl = math.sqrt(wig.max()), math.sqrt(light.max())
    at = 1 / u[wig.argmax()]
    ok = ok and abs(tw - 1 / (4 * math.sqrt(2))) < 1e-6 and abs(tl / tw - 2) < 1e-4
    #  strings that end at R: empty outside with weight (2R - 1) E; light has no hill beyond R once R^2 >= 2 (2R - 1)
    R = 2 + math.sqrt(2)
    return ok, "wiggle %.4f, light in the SAME shape %.4f (at an empty mouth 0.7071); its top at r = %.2f, where the" \
        " mouth weighs %.1f E; no hill for light beyond the strings' ends from r = %.2f on: %.1f E" % (
            tw, tl, at, 2 * at - 1, R, 2 * R - 1)


def lowest(V, x):
    """lowest eigenvalue of -psi'' + V psi, by a tridiagonal matrix and bisection on sign changes"""
    h = x[1] - x[0]
    d, e2 = 2 / h**2 + V, 1 / h**4
    lo, hi = V.min(), 0.0

    def below(lam):
        q, n = math.inf, 0
        for v in d:
            q = v - lam - (e2 / q if q != 0 else e2 / 1e-300)
            n += q < 0
        return n
    if below(-1e-7) == 0:
        return 0.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if below(mid) else (mid, hi)
    return (lo + hi) / 2


def c2():
    draw = 2 / 3 if MUT != "four" else 0.0                           # (D - 4)/(D - 2) x 2: nought in four dimensions
    h = 0.05
    x = np.arange(-150, 250, h)
    #  x = r + 2 ln(r - 1) - 1/(r - 1): solve for r
    y = np.where(x > 3, np.log(np.maximum(x - 1, 1.0)), -np.log(np.maximum(1 - x, 1.0)))
    for _ in range(60):
        g = 1 + np.exp(y) + 2 * y - np.exp(-y) - x
        y -= g / (np.exp(y) + 2 + np.exp(-y))
    r = 1 + np.exp(y)
    u, f = 1 / r, (np.exp(y) / r)**2
    V = 2 * (1 - u)**3 * u**3 - draw * 3 * u**3 * f
    lam = lowest(V, x)
    z = np.arange(-12, 12, 0.02)
    known = lowest(-2 / np.cosh(z)**2, z)
    pace = math.sqrt(-lam) if lam < 0 else 0.0
    ok = abs(known + 1) < 1e-3 and pace > 0.01 and V.max() < 1e-9
    return ok, "test wall %.4f (-1); " % known + "deepest %.4f; bunching grows e-fold in %s clocks; a write is" \
        " 4e25 and more" % (
        V.min(), "%.1f" % (1 / pace) if pace else "no")


def gets_by(l, w):
    """share of light's wave l that climbs an empty mouth's hill, for an array of colours"""
    h, x = 0.02, np.arange(-12, 100, 0.01)
    y = np.where(x > 2, np.log(np.maximum(x - 1, .5)), 2 * (x - 1) + math.log(2))
    for _ in range(80):
        e = np.exp(np.minimum(y, 50))
        g = 1 + e + 0.5 * (y - np.log(2 + e)) - x
        y -= g / (e + 0.5 - 0.5 * e / (2 + e))
    r = 1 + np.exp(y)
    V = l * (l + 1) * np.exp(y) * (1 + r) / r**4
    a, b = np.exp(1j * w * x[0]), 1j * w * np.exp(1j * w * x[0])
    for i in range(0, len(x) - 2, 2):
        q0, q1, q2 = V[i] - w * w, V[i + 1] - w * w, V[i + 2] - w * w
        k1, m1 = b, q0 * a
        k2, m2 = b + h / 2 * m1, q1 * (a + h / 2 * k1)
        k3, m3 = b + h / 2 * m2, q1 * (a + h / 2 * k2)
        k4, m4 = b + h * m3, q2 * (a + h * k3)
        a, b = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), b + h / 6 * (m1 + 2 * m2 + 2 * m3 + m4)
    k = np.sqrt(np.maximum(w * w - V[len(x) - 1], 1e-6))
    out = (a + b / (1j * k)) / 2
    return np.minimum(1, w / (k * np.abs(out)**2))


def c3():
    near, w = np.linspace(0.04, 6, 150), np.concatenate([np.linspace(0.04, 6, 300), np.linspace(6.05, 60, 700)])
    #  waves 1 to 6 by a run up the hill to 6 units; the rest by the height and bend of the hill's top
    G = []
    for l in range(1, 90):
        L = l * (l + 1)
        g = 1 / (1 + np.exp(np.clip(2 * math.pi * (L / 4 - w * w) / math.sqrt(L / 2), -500, 500)))
        if l < 7:
            g = np.where(w <= 6, np.interp(w, near, gets_by(l, near)), g)
        G.append(g)
    if MUT == "nohill":
        G = [np.ones_like(w) for _ in G]
    rows = []
    for T in WRITES:
        lo, hi = 1e-3, 60.0
        for _ in range(60):
            beta = math.sqrt(lo * hi)
            bits = cost = back = 0.0
            for l, g in enumerate(G, 1):
                y = 1 / np.expm1(np.minimum(beta * w / np.maximum(g, 1e-12), 600))
                y = np.maximum(y, 1e-280)
                room = np.log1p(y) + y * np.log1p(1 / y)
                m = 2 * (2 * l + 1) * T / (2 * math.pi)
                bits += m * np.trapezoid(room, w) / math.log(2)
                n = y / np.maximum(g, 1e-12)
                cost += m * np.trapezoid(w * n, w)
                back += m * np.trapezoid(w * n * (1 - g), w)
            lo, hi = (beta, hi) if bits > N else (lo, beta)
        rows.append((cost / E, 100 * back / cost))
    ok = abs(gets_by(1, np.array([0.43, 0.99]))[0] - 0.118) < 0.01
    ok = ok and 0.95 < rows[2][0] < 1.15 and 1.35 < rows[1][0] < 1.65 and 10 < rows[0][0] < 12
    return ok, "least W and in 100 back: " + "; ".join(
        "%.3g clocks %.2f E, %.1f" % (T, *q) for T, q in zip(WRITES, rows))


def c4():
    out, tracks = [], 3 * 3.6e9 if MUT != "single" else 3.0
    for T in WRITES:
        c, n = 2.5, 1e27
        for _ in range(300):
            c = math.log(n * 1.0) / 25.13
            p = n / (tracks * T * 0.12 / (2 * math.pi))
            n = 0.5 * n + 0.5 * N / max(math.log2(math.e / p), 0.5) if p < 1 else 1.02 * n
        out.append((n * (c + 0.06) / E, c, N / n))
    ok = 0.35 < out[2][0] < 0.5 and 0.5 < out[0][0] < 0.7
    return ok, "; ".join("%.2f E at %.2f units, %.0f bits a quantum" % q for q in out)


def c5():
    out = []
    for T, W in zip(WRITES, (0.61, 0.5, 0.42)):
        t = (1.5 * 64 * math.sqrt(T / W))**(2 / 3)                   # int sqrt(W t/T) dt = 64
        out.append(t if MUT != "holds" else T)
    return max(out) < 1e12, "a cold mouth on strings, fed at W: spoilt after " + ", ".join(
        "%.0e" % t for t in out) + " clocks of " + ", ".join("%.0e" % T for T in WRITES)


def c6():
    rows = []
    for T, unit in zip(WRITES, (0.94e9, 23.2e9, 0.94e9)):
        th = 2.348e-4 / unit
        rate = 4 * 2 * 1.2020569 * th**3 / (2 * math.pi)             # 4 w^2 gets by, two sorts of ends left out
        rows.append(rate * 1.08e10 * T if MUT != "dark" else 0.0)
    return rows[2] > 1, "quanta of a 2.7 K sky led in along the strings in a write: " + ", ".join(
        "%.2g" % q for q in rows)


def c7():
    g2 = 15800 / 137.036 / math.pi
    ok, n = True, 0
    for l in range(1, 60):
        L = l * (l + 1)
        m = np.array([[L, math.sqrt(g2 * L)], [math.sqrt(g2 * L), g2 if MUT != "loose" else 2 * g2]])
        ev, vec = np.linalg.eigh(m)
        ok = ok and abs(ev[0]) < 1e-9 * ev[1] and abs(ev[1] - L - g2) < 1e-9 * ev[1]
        n += (2 * l + 1) * (vec[0, 0]**2 > 0.5)
    return ok and n == 35, "one wall nought, the other l(l+1) + %.1f; %d ways more light than charge" % (g2, n)


CHECKS = [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5), ("C6", c6), ("C7", c7)]
MUTS = [("unlike", "C1"), ("four", "C2"), ("nohill", "C3"), ("single", "C4"), ("holds", "C5"), ("dark", "C6"),
        ("loose", "C7")]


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
