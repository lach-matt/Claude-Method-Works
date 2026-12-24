#!/usr/bin/env python3
"""cell_attraction.py -- item 694: the attraction between two cells of the same system, and what a turned sign does.

M, 694: "describe the attraction between two cells of the same system"; and to "Do you rule that a turned sign makes
another cell?": "yes". Before it: "there is the whole opposites attract thing" (178); "There are always two entangled
opposing forces that balance together. Often they appear as reflections of each other" (188); "their is another force
that pulls the whole of the bulk together" (641).

  A1 (computed, exact) Sharing pulls. Let two cells of one system share anything at all, and the lowest level of the two
     together goes lower and the highest goes higher, while the sum of all levels stays what it was. That is the
     Method's rule for a pair, rank(a v b) + rank(a ^ b) = rank(a) + rank(b), with the lesser made less and the greater
     made greater: nothing is gained or lost, and still there is a pull.
  A2 (computed, exact) The pull is strongest at a match. With a link g and a mismatch m the gain is
     sqrt(g^2 + m^2/4) - m/2: all of g when the levels match, a tenth of g at m = 10 g, and g^2/m far off. So a cell is
     drawn most to the one that mimics it (687).
  A3 (computed) It is a pull over distance too. Two alike hollows with one thing shared between them: the shared level
     falls as they come together, and the pull grows by the same factor for each step closer. Make them unlike and it is
     weaker at every distance.
  A4 (computed) A turned sign pulls. Two walls of the heavy field's kind, one the other's mirror with the sign turned,
     draw together. Two with the same sign push apart, as hard. Both fall off alike with distance.
  A5 (computed) So does the quantum part, whatever the wall is made of: a thing and its own mirror image always attract
     (READ: Kenneth and Klich; Bachas). Two unlike things need not: one that holds a field at nothing and one that holds its slope at
     nothing push apart.
  A6 (computed, exact) A magnetic line through our plane is a north to one side and a south to the other. So the cell
     across our plane sees every charge of ours with its sign turned, the pair adds up to nothing, and by the oldest
     rule opposites attract.

WHAT THIS IS NOT. It says how two cells pull and how hard, not how anyone picks one. For still walls that push outward
the plain gravity between two cells is nought, at any distance (641): pull and push cancel. What is described here comes
on top of that balance.

python3 cell_attraction.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
WORDS = {694: ("describe the attraction between two cells of the same system", "Do you rule that a turned sign makes"),
         178: ("there is the whole opposites attract thing",), 188: ("reflections of each other",),
         641: ("pulls the whole of the bulk together",)}


def shared(tries=4000):
    """A1: chance systems of two cells with their own levels, then any link: the lowest and highest, and the sum"""
    rng, worst, off = np.random.default_rng(694), 1.0, 0.0
    for _ in range(tries):
        n, m = rng.integers(1, 5, 2)
        own = np.concatenate([rng.normal(size=n), rng.normal(size=m)])
        h = np.diag(own).astype(complex)
        v = rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m))
        h[:n, n:], h[n:, :n] = v, v.conj().T
        e = np.linalg.eigvalsh(h)
        worst = min(worst, own.min() - e[0], e[-1] - own.max())
        off = max(off, abs(e.sum() - own.sum()))
    return worst, off


def gain(m, g=1.0):
    """A2: how far the lower level falls below the lower of the two"""
    return math.sqrt(g * g + m * m / 4) - m / 2


def hollows(apart, unlike=0.0, size=16.0, n=900):
    """A3: the lowest level of one thing in two round hollows whose middles are 'apart', less its level in the deeper
    one alone; hbar = m = 1"""
    x = np.linspace(-size, size, n)
    h = x[1] - x[0]

    def low(v):
        side = np.full(n - 1, 0.5 / h ** 2)
        return float(np.linalg.eigvalsh(np.diag(1 / h ** 2 + v) - np.diag(side, 1) - np.diag(side, -1))[0])
    a, b = -1.0 / np.cosh(x + apart / 2) ** 2, -(1.0 - unlike) / np.cosh(x - apart / 2) ** 2
    return low(a + b) - low(a)


def walls(apart, turned):
    """A4: the energy of two walls of the law 1 - cos(phi) laid side by side, over that of the two far apart"""
    def kink(y):
        return 4 * math.atan(math.exp(y))

    def dk(y):
        return 2 / math.cosh(y)
    s = -1 if turned and not MUT.get("same sign") else 1

    def density(y):
        phi = kink(y + apart / 2) + s * kink(y - apart / 2)
        slope = dk(y + apart / 2) + s * dk(y - apart / 2)
        alone = dk(y + apart / 2) ** 2 + dk(y - apart / 2) ** 2       # each alone: its energy is its slope squared
        return slope ** 2 / 2 + 1 - math.cos(phi) - alone
    return quad(density, -40, 40, limit=400, points=(-apart / 2, apart / 2))[0]


def quantum(apart, one, two):
    """A5: the quantum energy, per area, of a massless field of spin 0 between two flat things in 3 directions, each
    sending back a share r(k) of what meets it; hbar = c = 1"""
    f = lambda k: k * k * math.log(1 - one(k) * two(k) * math.exp(-2 * k * apart))      # noqa: E731
    return quad(f, 0, 40 / apart, limit=200)[0] / (4 * math.pi ** 2)


def lines(tries=2000):
    """A6: chance lines through a plane, counted from this side and from the other"""
    rng, both = np.random.default_rng(6), 0
    for _ in range(tries):
        z = rng.normal(size=12)
        step = np.sign(np.diff((z > 0).astype(int)))
        here, there = int(step.sum()), int(np.sign(np.diff((-z > 0).astype(int))).sum())
        both = max(both, abs(here + there))
    return both


def compute():
    o = {"words": all(w in " ".join(el._item(i).split()) for i, ws in WORDS.items() for w in ws)}
    o["shared"], o["gain"] = shared(), [gain(m) for m in (0, 1, 10, 100)]
    d = (3.0, 4.0, 5.0, 6.0)
    o["hollows"] = [hollows(a) for a in d], [hollows(a, 0.2) for a in d]
    o["walls"] = [(walls(a, True), walls(a, False)) for a in (6.0, 8.0, 10.0)]
    ends = {"wall 1 with its mirror": 1.0, "wall 5 with its mirror": 5.0, "wall 0.1 with its mirror": 0.1}
    o["quantum"] = {}
    for name, b in ends.items():
        r = (lambda b: lambda k: -b / (b + 2 * k))(b)
        o["quantum"][name] = quantum(1.0, r, r), quantum(1.2, r, r)
    held, slope = (lambda k: -1.0), (lambda k: 1.0)
    o["quantum"]["held with sloped"] = quantum(1.0, held, slope), quantum(1.2, held, slope)
    o["lines"] = lines()
    return o


def checks(o):
    r = [("A0", "read", "M's words 694, 178, 188 and 641", o["words"])]
    worst, off = o["shared"]
    r.append(("A1", "computed, exact", "4000 chance pairs of cells: the lowest level falls and the highest rises every "
              "time (least by %.1g), and the sum moves by %.0e" % (worst, off), worst > 0 and off < 1e-10))
    g = o["gain"]
    r.append(("A2", "computed, exact", "the gain at mismatch 0, 1, 10 and 100 times the link: %s of it" % " ".join(
        "%.3f" % v for v in g), g[0] == 1 and all(a > b for a, b in zip(g, g[1:])) and abs(g[3] - 0.01) < 1e-4))
    like, unlike = o["hollows"]
    ratio = [a / b for a, b in zip(like, like[1:])]
    r.append(("A3", "computed", "alike hollows 3, 4, 5, 6 apart: %s; each step closer by %s; unlike ones: %s" % (
        " ".join("%.4f" % v for v in like), " ".join("%.2f" % v for v in ratio), " ".join("%.4f" % v for v in unlike)),
        all(a < b < 0 for a, b in zip(like, like[1:])) and all(a < b for a, b in zip(like, unlike))))
    w = o["walls"]
    r.append(("A4", "computed", "walls 6, 8, 10 apart, sign turned: %s; the same: %s" % (
        " ".join("%.4f" % a for a, _ in w), " ".join("%+.4f" % b for _, b in w)),
        all(a < 0 < b for a, b in w) and all(a[0] < b[0] for a, b in zip(w, w[1:]))
        and all(a[1] > b[1] for a, b in zip(w, w[1:]))))
    q = o["quantum"]
    r.append(("A5", "computed", "; ".join("%s: %.2e, and %.2e further off" % (k, *v) for k, v in q.items()),
              all((v[0] < v[1] < 0) if "mirror" in k else (v[0] > v[1] > 0) for k, v in q.items())))
    r.append(("A6", "computed, exact", "2000 chance lines: what one side counts and what the other counts add up to %d"
              % o["lines"], o["lines"] == 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    k = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (k, len(r)))
    return k == len(r)


def mutants():
    """same sign: the turned wall given the sign of the other"""
    MUT["same sign"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] same sign: %s" % ("caught" if "A4" in bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % ("A4" in bad))
    return "A4" in bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
