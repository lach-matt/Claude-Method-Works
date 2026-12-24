#!/usr/bin/env python3
"""condition_ladder.py -- item 686: what if the 8D bulk is made of energy conditions?

M, 686: "What if the 8D bulk is comprised of energy conditions made up by its interacting fields? Each cell/pixel of the
bulk is a universe with its own unique combination of energy conditions".

There are four conditions: null N (nothing is lighter than nothing along light), weak W (energy is never below zero),
dominant D (nothing flows faster than light) and strong S (gravity pulls).

  L1 (computed, exact, any number of dimensions, any pressures) They are not free of one another.  Of the 16 ways to keep
     and break them only 5 can happen.  Two identities do it, with n pressures p_i in n + 1 dimensions:
       (n - 2) rho + sum p = sum (rho + p_i) - 2 rho             so N kept and W broken forces S
       (n - 2) rho + sum p = (p_1 - rho) + sum_(i > 1)(rho + p_i)  so W kept and D broken forces S
     Call "it pushes" P: N kept and S broken.  Then P needs D, D needs W, W needs N.  The five are one ladder:
     0 N broken; 1 pulls, energy below zero; 2 stiffer than light allows; 3 ordinary; 4 pushes.
  L2 (computed, The Method's operator) Written as kept and broken, N W D S, the five cells are open: E = 2, and the two
     cells asked for are the two that L1 forbids.  Written as the ladder, N W D P, they are closed: E = 0.  It is 641's
     repair again: nested, the index closes.
     And a second way, which is M's own: ask what holds everywhere in a universe that has several fields or places.  Then
     each condition is kept only if all of them keep it, and the two missing cells are filled: a pull beside a push keeps
     N alone.  The five become seven, N W D S, and those are closed, E = 0.  Our 8D bulk is such a one: N alone.
  L3 (computed) Where the bulk's own things stand.
  L4 (computed, exact) Two fields together never stand below the lower of the two, and they push only if one of them
     does.  N, W and D each survive adding.
  L5 (computed, exact) The adopted bulk at rest has no curvature but what its energies fix: its Weyl part is nothing, at
     every point and through every wall, with an offset or without.  So at rest the bulk is its energies.  A hole in it
     is the other way about: all Weyl, and no energy at any point outside it.
  L6 (computed) The rungs by themselves cannot tell universes apart.  Of 641's 25 cells they see 2 kinds.  With the
     amounts beside them, all 25.  F fields at Q places have 5^(F Q) sets of rungs: many, and not endless.
  L7 (computed) And a universe can change its rung.  Ours went from 3 to 4 when its dark energy came to outweigh half its
     matter, at redshift 0.63.
  L8 (computed, exact) Mass and motion, M's correction: things with no rest mass in 4D have one together, and it is their
     energy of motion.  Two like beams of light back to back weigh all of it; two side by side weigh nothing.
  L9 (computed, exact; added at 690) Rung 2 is not empty.  Going out of our plane the heavy field's height falls below
     zero before its energy does, because its bending still counts.  In between it stands on rung 2, whatever the
     numbers: a skin at our plane's edge, ln(2)/2 = 0.35 of the plane's half-thickness wide when the plane is thin.

WHAT THIS IS NOT.  L1 is for stresses with a rest frame; light in one beam is their edge, rung 3.  Gravity's own waves
have no local energy, so no rung.  That the bulk is made of these conditions is M's idea, being worked and not ruled.

python3 condition_ladder.py [--selftest | --mutants]
"""
import importlib.util
import itertools
import math
import os
import random
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import ell_pull as ep  # noqa: E402

MUT = {}
WORDS = ("What if the 8D bulk is comprised of energy conditions made up by its interacting fields?",
         "Each cell/pixel of the bulk is a universe with its own unique combination of energy conditions")
RUNG = {(0, 0, 0, 0): 0, (1, 0, 0, 1): 1, (1, 1, 0, 1): 2, (1, 1, 1, 1): 3, (1, 1, 1, 0): 4}   # N W D S


def tool():
    spec = importlib.util.spec_from_file_location("cypher_cl", os.path.join(ROOT, "tools", "cypher.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cypher_cl"] = mod
    spec.loader.exec_module(mod)
    return mod


def kept(rho, p):
    """which of N W D S a stress keeps, p its pressures, by general relativity in len(p) + 1 dimensions"""
    n = len(p)
    null = all(rho + x >= 0 for x in p)
    weak = null and rho >= 0
    strong = null and (n - 2) * rho + sum(p) >= 0
    if MUT.get("loose"):                                           # strong without its light-like half
        strong = (n - 2) * rho + sum(p) >= 0
    return int(null), int(weak), int(weak and all(abs(x) <= rho for x in p)), int(strong)


def happen(tries=60000):
    """L1: every set met among whole-number stresses in 4 to 11 dimensions, and the two identities on each"""
    rng, seen, wrong = random.Random(686), set(), 0
    for _ in range(tries):
        n = rng.randint(3, 10)
        w = rng.choice((1, 2, 5))
        rho, p = rng.randint(-w, w), [rng.randint(-w, w) for _ in range(n)]
        if rng.random() < 0.3:
            p = [p[0]] * n
        pull = (n - 2) * rho + sum(p)
        wrong += pull != sum(rho + x for x in p) - 2 * rho
        wrong += pull != (p[0] - rho) + sum(rho + x for x in p[1:])
        seen.add(kept(rho, p))
    return seen, wrong


def closing(c):
    """L2: E of the five cells written N W D S and written N W D P, by sublattice and by R"""
    out = []
    for cells in (sorted(RUNG), sorted((n, w, d, n * (1 - s)) for n, w, d, s in RUNG)):
        ix = c.Index("rungs", ["N", "W", "D", "X"], cells)
        full = c.op_algebra(ix, {})[0]
        out.append((len(full) - len(cells), len(c.op_order(ix, {})[0]) - len(cells),
                    sorted(full - set(ix.cells))))
    return out


def everywhere(c):
    """L2: what a universe of several fields keeps everywhere: the five taken together in every way; E"""
    five = sorted(RUNG)
    sets = {tuple(min(x) for x in zip(*some)) for k in range(1, 6) for some in itertools.combinations(five, k)}
    ix = c.Index("everywhere", ["N", "W", "D", "S"], sorted(sets))
    bulk = tuple(min(x) for x in zip(kept(-1, [1] * 7), kept(1, [0] + [-1] * 6)))
    return len(sets), len(c.op_algebra(ix, {})[0]) - len(sets), len(c.op_order(ix, {})[0]) - len(sets), bulk


def stands():
    """L3: the bulk's own things, in the dimensions each lives in"""
    def field(k, u, g=0.0, n=7):                                   # spin 0: moving k, bending g along y, u high
        return k + g + u, [k + g - u] + [k - g - u] * (n - 1)
    return {"the 8D bulk's pull": RUNG[kept(-1, [1] * 7)], "a wall that pushes": RUNG[kept(1, [0] + [-1] * 6)],
            "three walls and our plane together": RUNG[kept(4, [-3] * 4 + [-4] * 3)],
            "the heavy field, inside our plane": RUNG[kept(*field(0, 1, 1))],
            "the heavy field, at our plane's edge": RUNG[kept(*field(0, -1, 3))],
            "the heavy field, out in the bulk": RUNG[kept(*field(0, -1))],
            "the light field turning, as now": RUNG[kept(*field(0.05, 1, n=3))],
            "the light field passing its rest": RUNG[kept(*field(1, 0, n=3))],
            "matter": RUNG[kept(1, [0] * 3)], "light": RUNG[kept(Fr(1), [Fr(1, 3)] * 3)],
            "a magnetic field": RUNG[kept(1, [-1, 1, 1])], "our dark energy": RUNG[kept(1, [-1] * 3)],
            "the squeezed nothing between two plates": RUNG[kept(-1, [-3, 1, 1])]}


def adding(tries=60000):
    """L4: for two fields on rungs r and s, the rungs their sum was seen on"""
    rng, out = random.Random(6860), {}
    for _ in range(tries):
        n = rng.choice((3, 7))
        two = [(rng.randint(-6, 6), [rng.randint(-6, 6) for _ in range(n)]) for _ in range(2)]
        two = [(r, [p[0]] * n if rng.random() < 0.7 else p) for r, p in two]
        a, b = sorted(RUNG.get(kept(*x), -1) for x in two)
        both = RUNG.get(kept(two[0][0] + two[1][0], [x + y for x, y in zip(two[0][1], two[1][1])]), -1)
        out.setdefault((a, b), set()).add(both)
    return out


def bending(n, slope, offset):
    """L5: the Weyl part's largest entry and the Ricci part's, for g = eta/f^2 with f = 1 + slope.x + offset x.x at one
    point, exact; and what the energies fix"""
    eta = [-1] + [1] * (n - 1)
    x = [Fr(k + 1, 3 * k + 7) for k in range(n)]
    f = 1 + sum(s * y for s, y in zip(slope, x)) + offset * sum(e * y * y for e, y in zip(eta, x))
    d = [s + 2 * offset * e * y for s, e, y in zip(slope, eta, x)]
    dd = [[2 * offset * eta[i] if i == j else Fr(0) for j in range(n)] for i in range(n)]
    # Riemann, all down, from phi = -ln f: f^-2 (eta_ad T_bc + eta_bc T_ad - eta_ac T_bd - eta_bd T_ac)
    grad = sum(e * v * v for e, v in zip(eta, d))
    t = [[-dd[i][j] / f + (eta[i] / f ** 2 * grad / 2 if i == j else 0) for j in range(n)] for i in range(n)]

    def riem(a, b, c, e):
        g = lambda i, j: eta[i] if i == j else 0                   # noqa: E731
        return (g(a, e) * t[b][c] + g(b, c) * t[a][e] - g(a, c) * t[b][e] - g(b, e) * t[a][c]) / f ** 2
    up = [e * f ** 2 for e in eta]
    r = range(n)
    ric = [[sum(up[m] * riem(m, i, m, j) for m in r) for j in r] for i in r]
    rs = sum(up[m] * ric[m][m] for m in r)
    met = [e / f ** 2 for e in eta]
    worst = Fr(0)
    for a, b, c, e in itertools.combinations_with_replacement(r, 4):
        for q in set(itertools.permutations((a, b, c, e))):
            i, j, k, m = q
            g = lambda u, v: met[u] if u == v else 0               # noqa: E731
            w = riem(i, j, k, m) - (g(i, k) * ric[j][m] - g(i, m) * ric[j][k] - g(j, k) * ric[i][m] + g(j, m) * ric[i][k]
                                    ) / (n - 2) + rs * (g(i, k) * g(j, m) - g(i, m) * g(j, k)) / ((n - 1) * (n - 2))
            worst = max(worst, abs(w))
    return worst, max(abs(v) for row in ric for v in row)


def hole():
    """L5: a hole in five dimensions, f = 1 - 1/r^2: its Ricci part and its Weyl part, along r, at r = 2"""
    r = Fr(2)
    f, f1, f2 = 1 - 1 / r ** 2, 2 / r ** 3, -6 / r ** 4
    tr, ang, sph = -f2 / 2, -f1 / (2 * r), (1 - f) / r ** 2     # sectional: t-r, t-angle = r-angle, angles
    return abs(tr + 3 * ang) + abs(2 * ang + 2 * sph), max(abs(tr), abs(ang), abs(sph))


def kinds(pull=6, top=3, most=3):
    """L6: 641's cells by their amounts and by their rungs: a pull left is rung 1, a push over is rung 4"""
    cells = set()
    for a in itertools.product(range(1, top + 1), repeat=4):
        k7 = pull - a[0]
        k6, k5 = k7 - a[1], k7 - a[1] - a[2]
        k4 = k5 - a[3]
        if k5 >= 1 and -most <= k4 <= 0:
            cells.add((k7, k6, k5, k4))
    return len(cells), len({tuple(1 if k > 0 else 4 if k < 0 else None for k in c) for c in cells})


def turned(matter=0.315):
    """L7: the redshift where 1 + 3 w of everything is nothing, and the rung just before and just after"""
    z = (2 * (1 - matter) / matter) ** (1 / 3) - 1

    def rung(at):
        m, v = matter * (1 + at) ** 3, 1 - matter
        return RUNG[kept(m + v, [-v] * 3)]
    return z, rung(z + 0.01), rung(z - 0.01)


def skin(thin=1e-12, d=8):
    """L9: a plane A' = -s tanh(y/t) in d dimensions, made by one field: its rungs from the middle outward, and the
    width of rung 2 in units of t.  phi'^2 = -(d-2)A'', V = -(d-1)(d-2)/2 A'^2 - (d-2)/2 A''; thin = s t"""
    out, y = [], 0.0
    edge = [math.asinh(math.sqrt(k / ((d - 1) * thin))) for k in (1, 2)]
    for y in (0.0, edge[0] - 0.01, edge[0] + 0.01, edge[1] - 0.01, edge[1] + 0.01):
        bend, slope = thin / math.cosh(y) ** 2, (thin * math.tanh(y)) ** 2      # both times t^2
        g, u = (d - 2) * bend / 2, (d - 2) / 2 * (bend - (d - 1) * slope)
        out.append(RUNG[kept((g + u) / thin, [(g - u) / thin] + [-(g + u) / thin] * (d - 2))])
    return out, edge[1] - edge[0]


def beams():
    """L8: the rest mass of two beams of light of energy 1, back to back and side by side; and of 6 at random"""
    def mass(ps):
        e = sum(math.sqrt(sum(x * x for x in p)) for p in ps)
        return math.sqrt(max(0.0, e * e - sum(sum(p[i] for p in ps) ** 2 for i in range(3))))
    return mass([(1, 0, 0), (-1, 0, 0)]), mass([(1, 0, 0), (1, 0, 0)])


def compute():
    c = tool()
    text = " ".join(el._item(686).split())
    return {"words": all(w in text for w in WORDS), "happen": happen(), "closing": closing(c),
            "everywhere": everywhere(c), "stands": stands(),
            "adding": adding(), "weyl": [bending(8, [Fr(0)] * 4 + [Fr(1), Fr(3), Fr(3), Fr(3)], Fr(0)),
                                         bending(8, [Fr(0)] * 4 + [Fr(1), Fr(3), Fr(3), Fr(3)], Fr(-1, 50))],
            "hole": hole(), "kinds": kinds(), "turned": turned(), "beams": beams(), "skin": skin(),
            "pull": ep.index(6, 3, 3, c)}


def checks(o):
    r = [("L0", "read", "M's words 686", o["words"])]
    seen, wrong = o["happen"]
    r.append(("L1", "computed, exact", "of 16 ways to keep and break the four, %d happen in 60000 stresses in 4 to 11 "
              "dimensions; the two identities fail %d times" % (len(seen), wrong), seen == set(RUNG) and wrong == 0))
    raw, nest = o["closing"]
    r.append(("L2", "computed", "written N W D S, E = %d (by R %d), asking for %s; written N W D P, E = %d (by R %d)" % (
        raw[0], raw[1], raw[2], nest[0], nest[1]), raw[0] == 2 and nest[:2] == (0, 0)))
    many, e, er, bulk = o["everywhere"]
    r.append(("L2b", "computed, exact", "what holds everywhere in a universe of several fields: %d cells, E = %d (by R "
              "%d); the 8D bulk, a pull with walls that push, keeps N W D S = %s" % (many, e, er, bulk),
              (many, e, er, bulk) == (7, 0, 0, (1, 0, 0, 0))))
    s = o["stands"]
    r.append(("L3", "computed", "; ".join("%s, %d" % x for x in s.items()),
              s["the 8D bulk's pull"] == 1 and s["a wall that pushes"] == 4 and s["our dark energy"] == 4
              and s["matter"] == s["light"] == s["a magnetic field"] == 3 and s["the heavy field, inside our plane"] == 4
              and s["the heavy field, out in the bulk"] == 1 and s["the squeezed nothing between two plates"] == 0))
    low = all(min(v) >= a for (a, b), v in o["adding"].items() if a >= 0)
    push = all(4 not in v for (a, b), v in o["adding"].items() if a > 0 and b < 4)
    r.append(("L4", "computed, exact", "two fields never stand below the lower of the two (%s), and push only if one "
              "does (%s), over %d pairs of rungs" % (low, push, len(o["adding"])), low and push))
    r.append(("L5", "computed, exact", "the adopted bulk's Weyl part %s without an offset and %s with one, its "
              "Ricci part not nothing; a hole's Ricci part %s, its Weyl part %s" % (
                  o["weyl"][0][0], o["weyl"][1][0], *o["hole"]),
              all(w == 0 and k > 0 for w, k in o["weyl"]) and o["hole"][0] == 0 and o["hole"][1] > 0))
    r.append(("L6", "computed", "641's %d cells are %d kinds by rungs alone; by pushes E = %d, by amounts nested E = "
              "%d; 5 fields at 16 places have %.0e sets of rungs" % (*o["kinds"], o["pull"][1], o["pull"][3], 5.0 ** 80),
              o["kinds"] == (25, 2) and o["pull"][0] == 25 and o["pull"][3] == 0))
    z, a, b = o["turned"]
    r.append(("L7", "computed", "our universe went from rung %d to rung %d at redshift %.2f" % (a, b, z),
              (a, b) == (3, 4) and abs(z - 0.63) < 0.01))
    r.append(("L8", "computed, exact", "two beams of light of energy 1 weigh %g back to back and %g side by side"
              % o["beams"],
              o["beams"] == (2.0, 0.0)))
    r.append(("L9", "computed, exact", "the heavy field from our plane's middle outward stands on rungs %s; rung 2 is "
              "%.3f wide" % o["skin"], o["skin"][0] == [4, 4, 2, 2, 1] and abs(o["skin"][1] - math.log(2) / 2) < 1e-3))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """the strong condition without its light-like half: the ladder breaks"""
    MUT["loose"] = True
    seen, _ = happen()
    MUT.clear()
    bad = seen != set(RUNG)
    print("  [%s] loose: %d sets happen" % ("caught" if bad else "MISSED", len(seen)))
    print("mutants: %d/1" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
