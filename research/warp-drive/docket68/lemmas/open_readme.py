#!/usr/bin/env python3
"""open_readme.py -- item 711: a README that can be in any position of its motion until position n realises it.

M, 711: "Lets keep both versions for now and keep working this out because a superposition README is not a 4D object in
motion, it is a 4D that can be un any position of motion until it is realize in position n"

  O0 (read) M's words 711, 147, 133, 146 and 438.
  O1 (computed, exact for a motion that repeats evenly) Lay all the positions of a swing on one another, each as
     strongly as the next and their phases going round, and what you have doesn't move. Nothing about it changes with
     time. A thing at one position of the motion does move.
  O2 (computed, exact) It also has one exact energy, where the thing in motion has a spread of energies. That is 133's
     "only one exact energy", on the board's reading. Which energy comes from how often the phases go round.
  O2b (computed) A motion that doesn't repeat evenly never quite gets there. On an uneven swing one round laid together
     leaves a spread of 1 step of energy, ten 0.1, a hundred 0.01: one over the time. A body's water never
     repeats. For it what can be had is the warm mixture, which doesn't change either (exact) but has no one energy.
  O3 (computed) When it is realised it is found at one position. The chance of each is the share of its time the
     motion spends there.
  O4 (deduced) So the README names the motion and not the position. For a motion of K positions the settled README
     spends log2 K bits to say which. The open one spends none. It is not 707's moved-over README, which carries a
     state that nobody knows and needs 2N bits.
  O5 (computed on a toy; a theorem, READ, for nearly every state with a wide choice of energies) Nearly any one
     superposition of a large body looks, in each small part, just as the warm body does on average. The difference
     shrinks as 2^(-n/2) with n two-way parts.
  O6 (computed by the record's functions; estimate) The trip if the README states only what stays put. body_bits.py's
     first count is that: 4e25 bits (1.3 to 6e25), six hundred times fewer. The hole is 8.5 times narrower, the energy
     73 times less.
  O7 (computed) What position n then settles by itself is all the rest, 2.5e28 bits. They never cross.
  O8 (computed on stays_put.py's guesses) What is bonded to what doesn't hold a body's shape or the brain's wiring, so
     more has to be stated, and how much needs a line. The trip can set one that nobody picks: what will have moved by
     itself before the write is done stays open. It is where N(t) and the write's own time meet: 4.4 to 8.2e25 bits
     and 0.03 to 5 s. stays_put.py is a helper's count by time, made without seeing this file. Both are led by the
     foreign ions in bone, so that they agree in size says little about the rest.

What this is not: a proof that such a README is still M's traveller.  Which parts may be left open is M's.
ASSUMED: an even swing as the motion in O1 to O3; O6 takes the whole difference between body_bits.py's two counts as
motion.
python3 open_readme.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import body_bits as bb  # noqa: E402
import body_now as bn  # noqa: E402
import stays_put as sp  # noqa: E402

SETTLED = 2.5e28
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("it is a 4D that can be un any position of motion until it is realize in position n" in item(711)
            and "is the copy's motion part of the README? - No" in item(147)
            and "There is only one exact energy needed for any given README" in item(133)
            and "no tolerance at all" in item(146)
            and "potential to be other states is carried as part of the README" in item(438))


def at(alpha, dim):
    """a swing at one position of its motion (a coherent state)"""
    v = np.zeros(dim, complex)
    v[0] = math.exp(-abs(alpha) ** 2 / 2)
    for k in range(1, dim):
        v[k] = v[k - 1] * alpha / math.sqrt(k)
    return v


def swing(n=40, dim=140, steps=512):
    """O1, O2: all the positions of the swing on one another, their phases going round n times"""
    r = math.sqrt(n)
    every = 1 if not MUT.get("half") else 2                           # the mutant: only half of the positions
    psi = np.zeros(dim, complex)
    for k in range(steps // every):
        f = 2 * math.pi * k / steps
        psi += np.exp(1j * n * f) * at(r * np.exp(-1j * f), dim)
    psi /= np.linalg.norm(psi)
    one = at(r, dim)
    e = np.arange(dim) + 0.5
    turn = lambda v, t: np.exp(-1j * e * t) * v
    still = min(abs(np.vdot(psi, turn(psi, t))) for t in np.linspace(0, 6, 25))
    moves = min(abs(np.vdot(one, turn(one, t))) for t in np.linspace(0, 6, 25))
    spread = lambda v: math.sqrt(max((np.abs(v) ** 2 * e ** 2).sum() - (np.abs(v) ** 2 * e).sum() ** 2, 0))
    return psi, still, moves, spread(psi), spread(one)


def uneven(rounds, n=40, dim=160):
    """O2b: a swing whose pull is uneven, x^2/2 + 0.02 x^4, laid together over so many rounds: the spread of energy"""
    a = np.diag(np.sqrt(np.arange(1, dim + 40)), 1)
    x = (a + a.T) / math.sqrt(2)
    h = np.diag(np.arange(dim + 40) + 0.5) + 0.02 * np.linalg.matrix_power(x, 4)
    e, v = np.linalg.eigh(h[:dim, :dim])
    c = v.T @ at(math.sqrt(n), dim).real
    top = e[np.argmax(c ** 2)]
    k = np.argmin(np.abs(e - top))
    turn = 2 * math.pi / ((e[k + 1] - e[k - 1]) / 2)
    w = (c * np.sinc((e - top) * turn * rounds / (2 * math.pi))) ** 2
    w /= w.sum()
    return math.sqrt(max((w * e ** 2).sum() - (w * e).sum() ** 2, 0)) / (2 * math.pi / turn)


def line(write, at_bits):
    """O8: the time at which what is still as it was takes just that long to write; the write goes as N^(4/3)"""
    lo, hi = -9.0, 7.0
    for _ in range(70):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if write * (sp.N(10 ** m) / at_bits) ** (4 / 3) > 10 ** m else (lo, m)
    return 10 ** lo, sp.N(10 ** lo)


def found(psi, r):
    """O3: where it is found, against the share of time the swing spends there (both as sums from the left)"""
    x = np.linspace(-r * math.sqrt(2) * 1.6, r * math.sqrt(2) * 1.6, 6001)
    h = [np.pi ** -0.25 * np.exp(-x ** 2 / 2)]
    h.append(math.sqrt(2) * x * h[0])
    for k in range(2, len(psi)):
        h.append(math.sqrt(2 / k) * x * h[-1] - math.sqrt((k - 1) / k) * h[-2])
    p = np.abs(sum(c * y for c, y in zip(psi, h))) ** 2
    a = np.cumsum(p) * (x[1] - x[0])
    edge = math.sqrt(2 * r * r + 1)
    b = np.where(x < -edge, 0, np.where(x > edge, 1, 0.5 + np.arcsin(np.clip(x / edge, -1, 1)) / math.pi))
    return float(np.abs(a - b).max())


def looks(n, seed=711):
    """O5: one superposition of 2^n states at random; how far one part of it is from the average of them all"""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(40):
        v = rng.normal(size=(2, 2 ** (n - 1))) + 1j * rng.normal(size=(2, 2 ** (n - 1)))
        v /= np.linalg.norm(v)
        out.append(np.abs(np.linalg.eigvalsh(v @ v.conj().T - np.eye(2) / 2)).sum() / 2)
    return float(np.mean(out))


def trip(bits):
    h = [bn.hole(bits, x) for x in (bn.tr.LOW, bn.tr.TOP)]
    t = bn.tr.trip(bits)
    return {"rh": [x["rh"] for x in h], "kg": [x["kg"] for x in h], "J": [x["kg"] * bn.C ** 2 for x in h],
            "light": [t[k]["light"] for k in ("low", "top")], "lines": t["lines"], "q": bn.charges(bits)["n"][1]}


def compute():
    o = {"words": words()}
    psi, o["still"], o["moves"], o["spread"], o["one"] = swing()
    o["found"] = found(psi, math.sqrt(40))
    o["looks"] = {n: looks(n) for n in (4, 8, 12)}
    c = bb.counts()
    o["open"] = c["a"]
    o["trip"] = {"settled": trip(SETTLED), "open": trip(c["a"][1])}
    b = o["trip"]["open"]
    o["uneven"] = [uneven(k) for k in (1, 10, 100)]
    o["line"] = [line(x, c["a"][1]) for x in (*b["light"][0], *b["lines"], *b["light"][1])]
    return o


def checks(o):
    a, b = o["trip"]["settled"], o["trip"]["open"]
    r = [("O0", "read", "M's words", o["words"])]
    r.append(("O1", "computed, exact", "all positions together: the same after any time to %.0e; at one position: down "
              "to %.0e of itself" % (1 - o["still"], o["moves"]), 1 - o["still"] < 1e-9 and o["moves"] < 1e-6))
    r.append(("O2", "computed, exact", "spread of energy: %.0e steps for all positions together, %.1f for one" % (
        o["spread"], o["one"]), o["spread"] < 1e-5 and o["one"] > 6))
    u = o["uneven"]
    r.append(("O2b", "computed", "an uneven swing laid together for 1, 10 and 100 rounds: spread %.2g, %.2g, %.2g "
              "steps" % tuple(u), u[0] > 0.8 and 5 < u[0] / u[1] < 15 and 5 < u[1] / u[2] < 15))
    r.append(("O3", "computed", "found where the swing spends its time, to %.3f" % o["found"], o["found"] < 0.03))
    r.append(("O5", "computed on a toy", "one superposition against the average, seen in one part: " + ", ".join(
        "%.3f with %d parts" % (v, k) for k, v in o["looks"].items()),
              o["looks"][12] < o["looks"][8] / 2 < o["looks"][4] / 4))
    r.append(("O6", "estimate", "%.1e bits (%.1e to %.1e): r_h %.1e to %.1e m, %.2f to %.1f kg, %.1e to %.1e J; %.0f "
              "charges; settled: %.1e to %.1e J, %.0f charges" % (
                  o["open"][1], o["open"][0], o["open"][2], *b["rh"], *b["kg"][::-1], *b["J"][::-1], b["q"],
                  *a["J"][::-1], a["q"]),
              70 < a["J"][0] / b["J"][0] < 76 and 8 < a["rh"][0] / b["rh"][0] < 9))
    r.append(("O6", "estimate", "the write with light: %s s at the smallest l; %s s with charges, %s s without at the "
              "largest (settled: %s; %s; %s)" % tuple(" to ".join("%.2g" % x for x in y) for y in (
                  b["light"][0], b["lines"], b["light"][1], a["light"][0], a["lines"], a["light"][1])),
              b["light"][0][1] < a["light"][0][0] / 1000))
    t, n = [x[0] for x in o["line"]], [x[1] for x in o["line"]]
    r.append(("O8", "estimate", "the line the trip sets: %.2g to %.2g s, %.1e to %.1e bits" % (
        min(t), max(t), min(n), max(n)), max(n) < 1e26 and max(t) < 10))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    MUT["half"] = True
    bad = not selftest(True)
    MUT.clear()
    print("mutant half (only half of the positions laid together) %s" % ("caught" if bad else "MISSED"))
    print("%d/1 caught" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
