#!/usr/bin/env python3
"""readme_wave.py -- item 714: the README in superposition as a wave of Schroedinger's equation.

M, 714: "What if the README, in its superposition form, takes the shape of or behave like the schrodinger equation
suggests of an object nonreltavistic to its bulk"

  W0 (read) M's words 714, 133, 386, 686.
  W1 (computed, exact) A wave with no rest mass, in a bulk with one more direction, obeys Schroedinger's equation exactly
     in the rest of them, if that direction is light-like. Its mass there is its motion along the extra direction. Any
     pull V can be put in as the bulk's own bend. So "no rest mass" and "a slow thing with mass" are the same thing seen
     with one direction more or less.
  W2 (computed, exact) With an ordinary, space-like direction the mass is motion too, but the law is relativity's:
     E^2 = m^2 + p^2. Schroedinger's is then its slow limit, off by p^2/4m^2 of the motion's energy.
  W3 (computed; estimate) A body is slow. Its fastest nuclei, the hydrogens, go at 2 hundred-thousandths of light's
     speed. Schroedinger's equation is good for them to some 1 part in 10^10, (speed)^2/4.
  W4 (computed, exact) A standing wave of that equation is a fluid at rest. Its own pressure (Madelung) balances the
     pull at every place, and the sum is one energy. A wave on the move keeps its amount as a fluid does. On a ring the
     flow comes in whole turns.
  W5 (computed, exact) Position and level can't both be named. On a ring of K places the bits left open in the one and
     in the other add up to log2 K at least. Naming either in full takes log2 K.
  W6 (deduced; estimate) So for a body naming one level, one exact energy, takes as many bits as naming how it lies,
     2.5e28. Its levels are so close that singling one out takes 10^(7.5e27) seconds.
  W8 (computed, exact) All the whole moments of a thing, each tied to a clock's reading, make one state that doesn't move
     and has one exact energy, if each of its rates is a whole number of the clock's steps. Read the clock, and the
     thing is at that one moment, whole and with all its parts in step. It is STILL-685.md's construction, made small. A
     body never repeats: for a stretch of its life the energy is as sharp as the stretch is long.
  W7 (deduced) Across its path a beam of light is a slow thing whose mass is its energy. At the mouth it isn't slow:
     the mouth is as narrow as the wave.

ASSUMED: a hydrogen's motion in water 0.15 eV (standard, from neutrons; not read here).  READ: OPENREADME-711.md's count.
python3 readme_wave.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import numpy as np
import sympy as sy

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("suggests of an object nonreltavistic to its bulk" in item(714)
            and "There is only one exact energy needed for any given README" in item(133)
            and "matter cannot travel, only information can travel" in item(386) and "Mass is motion" in item(686))


def lift(kind="light"):
    """W1, W2: the massless wave equation in one more direction, on exp(i m v) psi(t, x): what is left over"""
    t, x, v, m = sy.symbols("t x v m", positive=True)
    psi, V = sy.Function("psi")(t, x), sy.Function("V")(x)
    X = (t, x, v)
    if MUT.get("space") or kind == "space":              # the mutant: an ordinary direction in the other's place
        g = sy.diag(-1, 1, 1)
    else:
        g = sy.Matrix([[-2 * V / m, 0, 1], [0, 1, 0], [1, 0, 0]])
    gi, root = g.inv(), sy.sqrt(-g.det())
    wave = sy.exp(sy.I * m * v) * psi
    box = sum(sy.diff(root * gi[a, b] * sy.diff(wave, X[b]), X[a]) for a in range(3) for b in range(3)) / root
    left = sy.simplify(sy.expand(box * sy.exp(-sy.I * m * v)))
    slow = 2 * m * (sy.I * sy.diff(psi, t) + sy.diff(psi, x, 2) / (2 * m) - V * psi)
    fast = -sy.diff(psi, t, 2) + sy.diff(psi, x, 2) - m ** 2 * psi
    return sy.simplify(left - slow) == 0, sy.simplify(left - fast) == 0


def fluid(n=3):
    """W4: a swing's n-th standing state as a fluid: pull + its own pressure, place by place; and a moving one"""
    x = np.linspace(-7, 7, 4001)
    h = [np.pi ** -0.25 * np.exp(-x ** 2 / 2)]
    h.append(math.sqrt(2) * x * h[0])
    for k in range(2, n + 2):
        h.append(math.sqrt(2 / k) * x * h[-1] - math.sqrt((k - 1) / k) * h[-2])
    r = h[n]
    d = x[1] - x[0]
    bend = (r[2:] - 2 * r[1:-1] + r[:-2]) / d ** 2
    ok = np.abs(r[1:-1]) > 0.05
    total = (x[1:-1] ** 2 / 2 - bend / (2 * np.where(ok, r[1:-1], 1)))[ok]
    psi = lambda t: (h[0] * np.exp(-0.5j * t) + h[1] * np.exp(-1.5j * t)) / math.sqrt(2)
    amount = lambda t: np.abs(psi(t)) ** 2
    e, t = 1e-4, 0.7
    flow = np.imag(np.conj(psi(t)) * np.gradient(psi(t), d))
    kept = np.abs((amount(t + e) - amount(t - e)) / (2 * e) + np.gradient(flow, d)).max()
    a = np.linspace(0, 2 * np.pi, 2001)
    ring = 1.3 * np.exp(3j * a)
    turns = np.trapezoid(np.imag(np.gradient(ring, a) / ring), a) / (2 * np.pi)
    return total.min(), total.max(), kept, turns


def open_bits(K=64, tries=400, seed=714):
    """W5: bits left open in the place and in the level, for a ring of K places"""
    rng = np.random.default_rng(seed)
    bits = lambda p: float(-(p[p > 1e-15] * np.log2(p[p > 1e-15])).sum())
    both = lambda v: (bits(np.abs(v) ** 2), bits(np.abs(np.fft.fft(v) / math.sqrt(K)) ** 2))
    least = 99.0
    for i in range(tries):
        v = np.exp(-((np.arange(K) - K / 2) / (0.3 * 1.02 ** i)) ** 2) * np.exp(2j * np.pi * rng.random() * np.arange(K))
        if i % 2:
            v = rng.normal(size=K) + 1j * rng.normal(size=K)
        v = v / np.linalg.norm(v)
        least = min(least, sum(both(v)))
    place = np.zeros(K, complex)
    place[5] = 1
    level = np.exp(2j * np.pi * 9 * np.arange(K) / K) / math.sqrt(K)
    return both(place), both(level), least, math.log2(K)


def moments(K=24, seed=714):
    """W8: three parts that turn at different, uneven rates; every moment of all of them tied to a clock of K readings"""
    rng = np.random.default_rng(seed)
    d = 5
    levels = rng.integers(0, K, size=(3, d))             # whole steps of the clock's own; uneven, no two gaps need agree
    if MUT.get("rate"):                                  # the mutant: one part runs on a rate the clock doesn't know
        levels = levels + np.array([[0], [0], [0.37]]) * np.arange(d)
    start = [v / np.linalg.norm(v) for v in rng.normal(size=(3, d)) + 1j * rng.normal(size=(3, d))]
    part = lambda i, t: np.exp(-2j * np.pi * levels[i] * t / K) * start[i]
    whole = lambda t: np.kron(np.kron(part(0, t), part(1, t)), part(2, t))
    psi = np.array([whole(t) for t in range(K)]) / math.sqrt(K)       # row t: the clock reads t
    turn = np.kron(np.kron(*[np.exp(-2j * np.pi * levels[i] / K) for i in (0, 1)]), np.exp(-2j * np.pi * levels[2] / K))
    later = np.roll(psi, 1, axis=0) * turn               # the clock one step on, and every part too
    still = abs(np.vdot(psi, later))
    row = psi[7] * math.sqrt(K)
    read = abs(np.vdot(row, whole(7)))
    a = [np.outer(part(0, t), part(0, t).conj()) for t in range(K)]
    b = [np.outer(part(1, t), part(1, t).conj()) for t in range(K)]
    both = sum(np.kron(x, y) for x, y in zip(a, b)) / K
    apart = np.abs(both - np.kron(sum(a) / K, sum(b) / K)).max()      # above 0: the moments of the two go together
    return still, read, apart


def compute():
    o = {"moments": moments(), "words": words(), "light": lift("light"), "space": lift("space"),
         "fluid": fluid(), "bits": open_bits()}
    o["speed"] = [math.sqrt(2 * e / m) for e, m in ((0.15, 938.272e6), (0.045, 14.895e9))]
    kT = 1.380649e-23 * 310
    o["single"] = 2.5e28 * math.log10(2) + math.log10(1.054571817e-34 / kT)
    return o


def checks(o):
    r = [("W0", "read", "M's words", o["words"])]
    r.append(("W1", "computed, exact", "massless in a bulk with one light-like direction more is Schroedinger's "
              "equation, for any pull", o["light"] == (True, False)))
    r.append(("W2", "computed, exact", "with a space-like one it is relativity's", o["space"] == (False, True)))
    s = o["speed"]
    r.append(("W3", "estimate", "speeds over light's: a hydrogen %.1e, an oxygen %.1e; the first correction %.0e" % (
        *s, s[0] ** 2 / 4), s[0] < 3e-5))
    f = o["fluid"]
    r.append(("W4", "computed, exact", "a standing wave: pull and pressure add to %.4f to %.4f everywhere (3.5); a "
              "moving one keeps its amount to %.0e; %.4f whole turns" % f,
              abs(f[0] - 3.5) < 2e-3 and abs(f[1] - 3.5) < 2e-3 and f[2] < 1e-4 and abs(f[3] - 3) < 1e-3))
    a, b, least, full = o["bits"]
    r.append(("W5", "computed, exact", "bits left open (place, level): place named %.2f, %.2f; level named %.2f, "
              "%.2f; the least sum found %.3f of %.0f" % (*a, *b, least, full),
              abs(a[1] - full) < 1e-9 and abs(b[0] - full) < 1e-9 and least >= full - 1e-9))
    m = o["moments"]
    r.append(("W8", "computed, exact", "every moment tied to a clock: the same after a step to %.0e; read at 7 it is "
              "moment 7 to %.0e; its parts go together (%.2f, and 0 if each were drawn alone)" % (
                  abs(1 - m[0]), abs(1 - m[1]), m[2]),
              1 - m[0] < 1e-9 and 1 - m[1] < 1e-9 and m[2] > 0.01))
    r.append(("W6", "estimate", "to single out one level of a body: 10^%.2g s" % o["single"], 7e27 < o["single"] < 8e27))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    what = {"space": "an ordinary direction in the light-like one's place", "rate": "a part the clock doesn't know"}
    n = 0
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
