#!/usr/bin/env python3
"""check.py -- every number and every decidable claim of the paper beside it (PAPER.md).

    python3 check.py              one line per obligation, a summary, exit 1 on any failure
    python3 check.py --selftest   the same, plus negative controls that must each be refuted
    python3 check.py --values     the numbers the paper prints, in the order it prints them

stdlib only.  Two instruments are imported by path and never copied: the hierarchy law's five
closure operators (hlaw.py, with decomposable.py beside it), and the check of the twenty-six
constants paper (../constants26/check.py), whose index, permutation, unit vectors and cited
cosmology this paper reads.  Exact arithmetic (fractions.Fraction) throughout; the only floats
are the four numbers quoted from the constants paper's cosmology.

Statuses, never merged:
  PROVED            proved in the paper; what runs here is the identity's exact instance
  EXHAUSTIVE        a finite family visited whole, the family named (a stated grid is such a family)
  SAMPLED           seeded random rational points, the count stated; evidence, not proof
  CITED             a number printed in a named source, compared with the number computed here
  REFUTATION        a statement of the manuscript shown false by a computed witness
  MEASURED          a float computed from cited inputs, compared at the precision printed

The negative controls are false statements, most of them sentences or figures of the manuscript
this paper was prepared from; each must be refuted by the same code that passes the obligations.
"""
import importlib.util
import itertools
import math
import os
import random
import sys
from fractions import Fraction as Fr
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
import hlaw  # noqa: E402  the hierarchy law as an instrument
import decomposable as D  # noqa: E402  its definitions from scratch (k-determinacy among them)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


C26 = _load("constants26_check", os.path.join(HERE, "..", "constants26", "check.py"))

RESULTS = []
VALUES = []
SEED = 20261204


STATUSES = ("PROVED", "EXHAUSTIVE", "SAMPLED", "CITED", "REFUTATION", "MEASURED")
COUNTS = {}


def check(name, got, want=True, status=None):
    assert status in STATUSES, status
    COUNTS[status] = COUNTS.get(status, 0) + 1
    ok = got == want
    RESULTS.append(ok)
    print("%-4s %-15s %s%s" % ("ok" if ok else "FAIL", status, name, "" if ok else "   got %r want %r" % (got, want)))
    return ok


def value(label, v):
    VALUES.append((label, v))
    return v


def rq(rng, lo=-9, hi=9, den=4):
    """a random rational with a small denominator"""
    return Fr(rng.randint(lo * den, hi * den), rng.randint(1, den))


def det(rows):
    """exact determinant by fraction-free cofactor expansion (sizes up to 5 are all that is used)"""
    n = len(rows)
    if n == 1:
        return rows[0][0]
    if n == 2:
        return rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
    total = 0
    for j in range(n):
        if rows[0][j] == 0:
            continue
        minor = [r[:j] + r[j + 1:] for r in rows[1:]]
        total += (-1) ** j * rows[0][j] * det(minor)
    return total


def catalan(k):
    return math.comb(2 * k, k) // (k + 1)


# --------------------------------------------------------------------------- polygons
def diagonals(n):
    return [(i, j) for i in range(1, n + 1) for j in range(i + 2, n + 1) if not (i == 1 and j == n)]


def crosses(d, e):
    (a, b), (c, f) = d, e
    return a < c < b < f or c < a < f < b


@lru_cache(None)
def _tri(vs):
    """triangulations of the convex polygon on the vertices vs (in cyclic order), as sets of diagonals"""
    if len(vs) < 3:
        return (frozenset(),)
    out = []
    for k in range(1, len(vs) - 1):
        extra = set()
        if k > 1:
            extra.add(tuple(sorted((vs[0], vs[k]))))
        if k < len(vs) - 2:
            extra.add(tuple(sorted((vs[k], vs[-1]))))
        for left in _tri(vs[:k + 1]):
            for right in _tri(vs[k:]):
                out.append(frozenset(left | right | extra))
    return tuple(out)


def triangulations(n):
    return _tri(tuple(range(1, n + 1)))


def dissections(n):
    """every set of pairwise non-crossing diagonals of the n-gon (the faces of the associahedron,
    the empty set included), as frozensets"""
    ds = diagonals(n)
    out = []

    def grow(start, chosen):
        out.append(frozenset(chosen))
        for i in range(start, len(ds)):
            if all(not crosses(ds[i], c) for c in chosen):
                grow(i + 1, chosen + [ds[i]])

    grow(0, [])
    return out


def as_cells(sets, ds):
    return frozenset(tuple(1 if d in s else 0 for d in ds) for s in sets)


# --------------------------------------------------------------------------- A. the projective line
def f_int(a, b, x):
    """the canonical function of the interval [a, b] at x:  Omega = f dx = d log((x - a) / (x - b))"""
    return Fr(1) / (x - a) - Fr(1) / (x - b)


def part_line():
    grid_a, grid_b, grid_x = [Fr(k) for k in range(-6, 1)], [Fr(k, 2) for k in range(3, 17, 2)], [Fr(k, 3) for k in range(1, 22, 3)]
    ok = all(f_int(a, b, x) == (b - a) / ((x - a) * (b - x)) for a in grid_a for b in grid_b for x in grid_x)
    check("the interval: 1/(x-a) - 1/(x-b) = (b-a)/((x-a)(b-x)), on a 7 x 7 x 7 grid", ok, status="PROVED")
    grid_c = [Fr(k, 5) for k in range(41, 76, 5)]
    ok = all(f_int(a, b, x) + f_int(b, c, x) == f_int(a, c, x) for a in grid_a for b in grid_b for c in grid_c for x in grid_x)
    check("subdivision: f[a,b] + f[b,c] = f[a,c], the pole at b cancelling, on a 7^4 grid", ok, status="PROVED")
    rng = random.Random(SEED)
    n_inst = 0
    ok = True
    for m in range(1, 9):
        for _ in range(25):
            cs = rng.sample([Fr(k, 2) for k in range(-20, 21)], m)
            x = rq(rng, -30, 30, 7)
            if x in cs:
                continue
            total = sum(f_int(cs[t], cs[(t + 1) % m], x) for t in range(m))
            prod = Fr(1)
            for t in range(m):
                prod *= (x - cs[(t + 1) % m]) / (x - cs[t])
            ok = ok and total == 0 and prod == 1
            n_inst += 1
    check("Theorem 1: for m = 1..8 points in any order, the m interval forms around the circle sum to zero and the product of ratios is 1 (%d instances)" % n_inst, ok, status="PROVED")
    value("Theorem 1 instances", n_inst)
    # the same identity read as the cycle product of the constants paper, on its own cycles
    cyc_list = C26.cycles(C26.S)
    ok = True
    for cyc in cyc_list:
        m = len(cyc)
        cs = rng.sample([Fr(k, 3) for k in range(-15, 16)], m)
        x = max(cs) + Fr(rng.randint(1, 9), 2)                              # to the right of every point: every value positive
        vals = {slot: x - cs[t] for t, slot in enumerate(cyc)}
        ok = ok and all(v > 0 for v in vals.values()) and C26.cycle_product(vals, cyc) == 1
        ok = ok and sum(f_int(cs[t], cs[(t + 1) % m], x) for t in range(m)) == 0
    check("on the seven cycles of S (lengths %s), with v = x - c positive: the cycle product of the constants paper is 1 and the forms sum to zero" % sorted(len(c) for c in cyc_list), ok, status="PROVED")
    cs = [Fr(0), Fr(2), Fr(5), Fr(9)]
    x = Fr(3)                                                               # between the points: two of the four values are negative
    signs = sorted((x - c > 0) for c in cs)
    ok = sum(f_int(cs[t], cs[(t + 1) % 4], x) for t in range(4)) == 0
    check("positivity is not used: with x among the points (two values negative, two positive) the sum is still zero", (ok, signs), (True, [False, False, True, True]), status="PROVED")
    # change of chart
    ok, n_inst = True, 0
    for _ in range(200):
        al, be, ga, de = (rq(rng) for _ in range(4))
        if al * de - be * ga == 0:
            continue
        a, b, y = rq(rng), rq(rng), rq(rng)
        mob = lambda t: (al * t + be) / (ga * t + de)
        if a == b or ga * y + de == 0 or ga * a + de == 0 or ga * b + de == 0 or y in (a, b):
            continue
        dxdy = (al * de - be * ga) / (ga * y + de) ** 2
        ok = ok and f_int(mob(a), mob(b), mob(y)) * dxdy == f_int(a, b, y)
        n_inst += 1
    check("Proposition 2: under x = (alpha y + beta)/(gamma y + delta) the interval form pulls back to the interval form (%d instances)" % n_inst, ok, status="PROVED")


# --------------------------------------------------------------------------- B. simplices and polygons
# the two triangulations of the cyclic polytope on six points, each as its three simplices (labels 1..6)
CYC_LEFT = [(1, 2, 3, 4, 5), (1, 2, 3, 5, 6), (1, 3, 4, 5, 6)]
CYC_RIGHT = [(2, 3, 4, 5, 6), (1, 2, 4, 5, 6), (1, 2, 3, 4, 6)]


def bracket(Y, Zs):
    """the canonical function of the simplex with vertices Zs at the point Y, both in projective
    coordinates:  <Z0..Zm>^m / prod_i <Z0..Y(at i)..Zm>.  Antisymmetric in the vertices."""
    m = len(Zs) - 1
    bot = Fr(1)
    for i in range(m + 1):
        bot *= det(Zs[:i] + [Y] + Zs[i + 1:])
    return Fr(det(Zs)) ** m / bot


def alternating_sum(Y, Zs, signs=None):
    total = Fr(0)
    for i in range(len(Zs)):
        s = (-1) ** i if signs is None else signs[i]
        total += s * bracket(Y, Zs[:i] + Zs[i + 1:])
    return total


def random_points(rng, count, dim):
    while True:
        Zs = [[Fr(rng.randint(-6, 6)) for _ in range(dim)] for _ in range(count)]
        Y = [Fr(rng.randint(-6, 6)) for _ in range(dim)]
        if all(det(list(sub)) != 0 for sub in itertools.combinations(Zs, dim)) and \
           all(det([Y] + list(sub)) != 0 for sub in itertools.combinations(Zs, dim - 1)):
            return Y, Zs


def pentagon(c13, c14, c24):
    """the kinematic pentagon in the plane (X13, X14): its five vertices in counter-clockwise order"""
    return [(Fr(0), Fr(0)), (c13, Fr(0)), (c13 + c14, c14), (c13 + c14, c14 + c24), (Fr(0), c14 + c24)]


def planar_X(c13, c14, c24, x13, x14):
    return {(1, 3): x13, (1, 4): x14, (2, 4): x14 - x13 + c13, (2, 5): c13 + c14 - x13, (3, 5): c14 + c24 - x14}


def m5(X):
    return (1 / (X[(1, 3)] * X[(1, 4)]) + 1 / (X[(2, 4)] * X[(2, 5)]) + 1 / (X[(1, 3)] * X[(3, 5)])
            + 1 / (X[(1, 4)] * X[(2, 4)]) + 1 / (X[(2, 5)] * X[(3, 5)]))


def fan(poly, apex, Y, drop=None):
    """the sum of the triangle functions of the fan triangulation of a convex polygon from one vertex"""
    n = len(poly)
    Z = [[Fr(1), p[0], p[1]] for p in poly]
    total = Fr(0)
    for k in range(1, n - 1):
        if drop == k:
            continue
        total += bracket(Y, [Z[apex], Z[(apex + k) % n], Z[(apex + k + 1) % n]])
    return total


def part_simplices():
    rng = random.Random(SEED + 1)
    for dim, count, label in ((2, 200, "three points of the line"), (3, 200, "four points of the plane, convex or not"), (5, 60, "six points of projective four-space")):
        ok = True
        for _ in range(count):
            Y, Zs = random_points(rng, dim + 1, dim)
            ok = ok and alternating_sum(Y, Zs) == 0
        check("the alternating sum of simplex functions over %s vanishes (%d instances)" % (label, count), ok, status="SAMPLED")
    rng_g = random.Random(SEED + 11)
    ok = True
    for _ in range(100):
        Y, Zs = random_points(rng_g, 3, 3)
        while True:
            g = [[Fr(rng_g.randint(-4, 4)) for _ in range(3)] for _ in range(3)]
            if det(g) != 0:
                break
        act = lambda v: [sum(g[r][c] * v[c] for c in range(3)) for r in range(3)]
        ok = ok and bracket(act(Y), [act(z) for z in Zs]) == bracket(Y, Zs) / det(g)
    check("a linear change g of the plane's homogeneous coordinates divides the simplex function by det g (100 instances): with the measure, which is multiplied by det g, the form is unchanged", ok, status="SAMPLED")
    # the cyclic polytope: six points on the moment curve
    ts = [Fr(k) for k in (1, 2, 3, 5, 8, 13)]
    Zm = [[t ** e for e in range(5)] for t in ts]
    minors = [det([Zm[i] for i in range(6) if i != skip]) for skip in range(6)]
    check("six points on the moment curve of projective four-space: all six ordered maximal minors are positive", all(mn > 0 for mn in minors), status="EXHAUSTIVE")
    ok = True
    for _ in range(40):
        cs = [Fr(rng.randint(1, 9), rng.randint(1, 4)) for _ in range(6)]
        Y = [sum(c * z[e] for c, z in zip(cs, Zm)) for e in range(5)]         # a point of the polytope's interior
        g = lambda *idx: bracket(Y, [Zm[i - 1] for i in idx])
        ok = ok and sum(g(*b) for b in CYC_LEFT) == sum(g(*b) for b in CYC_RIGHT)
    check("there, [12345] + [12356] + [13456] = [23456] + [12456] + [12346] at 40 interior points: two triangulations, one function", ok, status="SAMPLED")
    # the kinematic pentagon
    cgrid = [Fr(1), Fr(3, 2), Fr(2), Fr(7, 2), Fr(5)]
    xgrid = [Fr(k, 4) for k in (-9, -3, 1, 2, 5, 11, 23)]
    ok, n_pts = True, 0
    for c13 in cgrid:
        for c14 in cgrid:
            for c24 in cgrid:
                poly = pentagon(c13, c14, c24)
                for x13 in xgrid:
                    for x14 in xgrid:
                        X = planar_X(c13, c14, c24, x13, x14)
                        if any(v == 0 for v in X.values()):
                            continue
                        Y = [Fr(1), x13, x14]
                        try:
                            vals = {fan(poly, apex, Y) for apex in range(5)}
                        except ZeroDivisionError:                              # the point lies on a spurious edge of a triangulation
                            continue
                        ok = ok and vals == {m5(X)}
                        n_pts += 1
    check("the kinematic pentagon: its five triangulations give one function, and it is the five-point amplitude, at %d grid points inside and outside" % n_pts, ok, status="EXHAUSTIVE")
    value("pentagon grid points", n_pts)


# --------------------------------------------------------------------------- C. the associahedron
def amplitude(n, X):
    """the planar cubic tree amplitude: the sum over triangulations of the product of 1/X over its diagonals"""
    total = Fr(0)
    for t in triangulations(n):
        term = Fr(1)
        for d in t:
            term /= X[d]
        total += term
    return total


def sub_amplitude(vs, X):
    total = Fr(0)
    for t in _tri(tuple(vs)):
        term = Fr(1)
        for d in t:
            term /= X[d]
        total += term
    return total


def pair_table(n):
    """for every pair of diagonals, the set of patterns (x_d, x_e) that occur among the triangulations"""
    ds = diagonals(n)
    T = triangulations(n)
    table = {}
    for d, e in itertools.combinations(ds, 2):
        table[(d, e)] = {(int(d in t), int(e in t)) for t in T}
    return table


def part_associahedron():
    counts = [len(triangulations(n)) for n in range(3, 11)]
    check("triangulations of the n-gon, n = 3..10: 1, 2, 5, 14, 42, 132, 429, 1430, the Catalan numbers; diagonals n(n-3)/2",
          (counts, [len(diagonals(n)) for n in range(4, 11)]), ([catalan(n - 2) for n in range(3, 11)], [n * (n - 3) // 2 for n in range(4, 11)]), status="EXHAUSTIVE")
    ok = True
    n_diag = 0
    for n in range(4, 10):
        T = triangulations(n)
        for (i, j) in diagonals(n):
            left = tuple(range(i, j + 1))
            right = tuple(range(j, n + 1)) + tuple(range(1, i + 1))
            with_d = {t - {(i, j)} for t in T if (i, j) in t}
            pairs = {a | b for a in _tri(left) for b in _tri(right)}
            ok = ok and with_d == pairs and len(with_d) == catalan(j - i - 1) * catalan(n - j + i - 1)
            n_diag += 1
    check("factorisation, n = 4..9: the triangulations through a diagonal are exactly the pairs (left, right), Catalan x Catalan of them (%d diagonals)" % n_diag, ok, status="EXHAUSTIVE")
    rng = random.Random(SEED + 2)
    ok = True
    for n in (5, 6, 7):
        for _ in range(6):
            X = {d: Fr(rng.randint(1, 30), rng.randint(1, 5)) for d in diagonals(n)}
            for (i, j) in diagonals(n):
                residue = sum((lambda t: math.prod([1 / X[e] for e in t if e != (i, j)], start=Fr(1)))(t) for t in triangulations(n) if (i, j) in t)
                left = tuple(range(i, j + 1))
                right = tuple(range(j, n + 1)) + tuple(range(1, i + 1))
                ok = ok and residue == sub_amplitude(left, X) * sub_amplitude(right, X)
    check("the residue of the n-point amplitude on every channel is the product of the two lower amplitudes, n = 5, 6, 7, at 6 rational points each", ok, status="SAMPLED")
    # the weighted family: factorisation selects one point of it
    sel = []
    for n in (5, 6, 7):
        T = triangulations(n)
        forced = set()
        injective = True
        for d in diagonals(n):
            through = [t for t in T if d in t]
            injective = injective and len({t - {d} for t in through}) == len(through)
            forced |= set(through)                                            # the residue at d reads off the weight of each triangulation through d
        sel.append((len(T), len(forced), injective))
    check("Proposition 1: in the family of weighted sums over cubic trees (dimension 5, 14, 42 at n = 5, 6, 7), unit residues on all channels fix every weight",
          sel, [(5, 5, True), (14, 14, True), (42, 42, True)], status="EXHAUSTIVE")
    # the pair table, and what it implies for the statistics closure
    ok = True
    for n in range(5, 10):
        for (d, e), pats in pair_table(n).items():
            want = {(0, 0), (0, 1), (1, 0)} if crosses(d, e) else {(0, 0), (0, 1), (1, 0), (1, 1)}
            ok = ok and pats == want
    check("Proposition 4, n = 5..9: two diagonals occur together in a triangulation exactly when they do not cross, and every other pattern occurs for every pair", ok, status="EXHAUSTIVE")
    schroeder = [len(dissections(n)) for n in range(4, 9)]
    check("sets of pairwise non-crossing diagonals of the n-gon, n = 4..8: 3, 11, 45, 197, 903", schroeder, [3, 11, 45, 197, 903], status="EXHAUSTIVE")
    sizes = {}
    for n in (5, 6):
        ds = diagonals(n)
        Tn = as_cells(triangulations(n), ds)
        Dn = as_cells(dissections(n), ds)
        cl, _ = hlaw.closures(Tn)
        sizes[n] = tuple(len(cl[L]) for L in hlaw.LANGS)
        inside = tuple(cl[L] <= Dn for L in hlaw.LANGS)
        check("n = %d: the law's five closures of the %d triangulations have %s cells (%s); statistics is exactly the %d non-crossing sets"
              % (n, len(Tn), list(sizes[n]), ", ".join(hlaw.LANGS), len(Dn)), (cl["statistics"] == Dn, all(a <= b for a, b in [(cl[x], cl[y]) for x, y in hlaw.LAWFUL])), (True, True), status="EXHAUSTIVE")
        check("n = %d: of the five closures, those that stay inside the non-crossing sets: %s" % (n, [L for L, v in zip(hlaw.LANGS, inside) if v]),
              [L for L, v in zip(hlaw.LANGS, inside) if v], ["geometry", "statistics"], status="EXHAUSTIVE")
        clD, _ = hlaw.closures(Dn)
        check("n = %d: the non-crossing sets are a fixed point of statistics, and their sublattice hull is the whole box of %d cells" % (n, 2 ** len(ds)),
              (clD["statistics"] == Dn, len(clD["algebra"])), (True, 2 ** len(ds)), status="EXHAUSTIVE")
        Jn = set(cl["information"])
        cyls = []
        for k in range(2, len(ds)):
            cyls.append(len(cyl_k(Jn, len(ds), k)))
            if cyls[-1] == len(Jn):
                break
        check("n = %d: the information closure of the triangulations has %d cells and is not 2-determined; its k-cylinders for k = 2, 3, ... have %s cells, so the least k is %d"
              % (n, len(Jn), cyls, len(cyls) + 1), (len(Jn), cyls), {5: (16, [32, 16]), 6: (150, [512, 265, 150])}[n], status="EXHAUSTIVE")
    value("closure sizes n=5 (order, algebra, geometry, information, statistics)", sizes[5])
    value("closure sizes n=6", sizes[6])
    ds4 = diagonals(4)
    T4, D4 = as_cells(triangulations(4), ds4), as_cells(dissections(4), ds4)
    cl4, _ = hlaw.closures(T4)
    check("n = 4: the statistics closure of the two triangulations is the two triangulations, not the three non-crossing sets (the bound n >= 5 is sharp)",
          (cl4["statistics"] == T4, len(D4)), (True, 3), status="EXHAUSTIVE")


# --------------------------------------------------------------------------- D. the positive Grassmannian
def decorated_by_type(n):
    """the number of decorated permutations of [n] with k anti-exceedances, k = 0..n: a permutation,
    its fixed points coloured two ways; i is an anti-exceedance if pi^-1(i) > i, or if i is a fixed
    point of the second colour"""
    counts = [0] * (n + 1)
    for p in itertools.permutations(range(n)):
        a = sum(1 for j in range(n) if p[j] < j)
        fixed = sum(1 for j in range(n) if p[j] == j)
        for extra in range(fixed + 1):
            counts[a + extra] += math.comb(fixed, extra)
    return counts


def anti_exceedances(listing, f):
    pos = {x: i for i, x in enumerate(listing)}
    return sum(1 for x in listing if pos[f(x)] < pos[x])


def part_grassmannian():
    by_type = {n: decorated_by_type(n) for n in range(1, 7)}
    check("decorated permutations of 4 letters by type: 1, 15, 33, 15, 1; totals for 1..6 letters: 2, 5, 16, 65, 326, 1957",
          (by_type[4], [sum(by_type[n]) for n in range(1, 7)]), ([1, 15, 33, 15, 1], [2, 5, 16, 65, 326, 1957]), status="EXHAUSTIVE")
    check("against the published cell counts of the non-negative Grassmannian: 33 for (2,4), 131 for (2,5), 473 for (2,6), 883 for (3,6)",
          (by_type[4][2], by_type[5][2], by_type[6][2], by_type[6][3]), (33, 131, 473, 883), status="CITED")
    rng = random.Random(SEED + 7)
    ok, ok_pos, n_mat = True, True, 0
    for n in (4, 5, 6, 7):
        for _ in range(50):
            M = [[rq(rng) for _ in range(n)] for _ in range(2)]
            pm = lambda i, j: M[0][i] * M[1][j] - M[0][j] * M[1][i]
            ok = ok and all(pm(i, k) * pm(j, l) == pm(i, j) * pm(k, l) + pm(i, l) * pm(j, k) for i, j, k, l in itertools.combinations(range(n), 4))
            n_mat += 1
        ts = sorted(rng.sample([Fr(k, 2) for k in range(-20, 21)], n))
        ok_pos = ok_pos and all(ts[j] - ts[i] > 0 for i, j in itertools.combinations(range(n), 2))
    check("the three-term relation p_ik p_jl = p_ij p_kl + p_il p_jk holds for every 2 x n matrix tried, n = 4..7 (%d matrices with entries of either sign)" % n_mat, ok, status="SAMPLED")
    check("on the columns (1, t) with t increasing every minor is positive, p_ij = t_j - t_i: positivity is a condition on the matrix, the relation is not", ok_pos, status="PROVED")
    a0 = anti_exceedances(C26.X, C26.S)
    fixed = [x for x in C26.X if C26.S(x) == x]
    check("S in the published listing: %d anti-exceedances among its 24 moved slots and 2 fixed slots, hence four decorations, of types (%d, 26), (%d, 26) twice and (%d, 26)" % (a0, a0, a0 + 1, a0 + 2),
          (len(fixed), a0), (2, 9), status="EXHAUSTIVE")
    value("anti-exceedances of S, published listing", a0)
    check("S carries tiers 1 and 2 to themselves and exchanges tiers 3 and 4", sorted({(x[0], C26.S(x)[0]) for x in C26.X}), [(1, 1), (2, 2), (3, 4), (4, 3)], status="EXHAUSTIVE")
    by_order, perms = {}, set()
    for perm in itertools.permutations((1, 2, 3, 4)):
        listing = [x for t in perm for x in C26.X if x[0] == t]
        by_order[perm] = anti_exceedances(listing, C26.S)
        pos = {x: i for i, x in enumerate(listing)}
        perms.add(tuple(pos[C26.S(x)] for x in listing))
    spread = sorted(set(by_order.values()))
    check("over the 24 orders of the four tiers the count stays at %s, and the permutation of the 26 positions takes %d different forms" % (spread, len(perms)),
          (spread, len(perms)), ([9], 12), status="EXHAUSTIVE")
    value("anti-exceedances of S over the 24 tier orders; distinct position permutations", (spread, len(perms)))
    listing = list(C26.X)
    rot = sorted({anti_exceedances(listing[r:] + listing[:r], C26.S) for r in range(26)})
    rev = anti_exceedances(listing[::-1], C26.S)
    check("over the 26 rotations of the published listing the count stays at %s; with the listing reversed it is %d" % (rot, rev), (rot, rev), ([9], 15), status="EXHAUSTIVE")
    value("anti-exceedances of S over the 26 rotations, and reversed", (rot, rev))
    back = {C26.S(x): x for x in listing}
    s_inv = lambda x: back[x]
    check("inversion and reversal of the listing each exchange the count with its complement among the 24 moved slots, 9 with 15; the two together return 9",
          (anti_exceedances(listing, s_inv), anti_exceedances(listing[::-1], s_inv)), (15, 9), status="EXHAUSTIVE")

    def one_sign(M, k):
        ms = [det([[M[r][c] for c in I] for r in range(k)]) for I in itertools.combinations(range(len(M[0])), k)]
        return all(v > 0 for v in ms) or all(v < 0 for v in ms)

    M3 = [[Fr(t) ** e for t in (1, 2, 3, 5, 8, 13)] for e in range(3)]
    keep = {q for q in itertools.permutations(range(6)) if one_sign([[row[c] for c in q] for row in M3], 3)}
    dihedral = {tuple((i + r) % 6 for i in range(6)) for r in range(6)} | {tuple((r - i) % 6 for i in range(6)) for r in range(6)}
    check("three rows, six columns on the moment curve: the 20 maximal minors are positive, and of the 720 orders of the columns exactly 12 leave the minors of one sign, the rotations and reflections of the hexagon",
          (one_sign(M3, 3), len(keep), keep == dihedral), (True, 12, True), status="EXHAUSTIVE")
    M2 = [[Fr(1)] * 5, [Fr(t) for t in (1, 2, 3, 5, 8)]]
    keep2 = sorted(q for q in itertools.permutations(range(5)) if one_sign([[row[c] for c in q] for row in M2], 2))
    plain = [[row[c] for c in (1, 2, 3, 4, 0)] for row in M2]
    twisted = [[row[c] for c in (1, 2, 3, 4)] + [-row[0]] for row in M2]
    signed = sum(1 for q in itertools.permutations(range(5))
                 if any(one_sign([[sg[j] * row[c] for j, c in enumerate(q)] for row in M2], 2) for sg in itertools.product((1, -1), repeat=5)))
    check("two rows, five columns (1, t): of the 120 orders only the increasing and the decreasing leave the minors of one sign; the cyclic shift does not, and does once the column that wraps is negated, the sign (-1)^(k-1) of the cited remark; with signs on the columns allowed, 10 orders do",
          (keep2, one_sign(plain, 2), one_sign(twisted, 2), signed), ([(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], False, True, 10), status="EXHAUSTIVE")
    cyc = [c for c in C26.cycles(C26.S) if len(c) > 1]
    low = [x for c in cyc for x in c] + fixed                                 # each cycle listed in its own order: one descent per cycle
    high = [x for c in cyc for x in reversed(c)] + fixed                      # each cycle reversed: all but one step descends
    check("Proposition 5: over all listings the count ranges from 5 (one per cycle) to 19 (all but one per cycle), both attained",
          (anti_exceedances(low, C26.S), anti_exceedances(high, C26.S), len(cyc), sum(len(c) - 1 for c in cyc)), (5, 19, 5, 19), status="PROVED")
    Zw = [[Fr(1), Fr(1), Fr(1)], [Fr(1), Fr(2), Fr(3)], [Fr(1), Fr(5), Fr(8)]]
    minors2 = [det([[Zw[r][c] for c in cols] for r in rows]) for rows in itertools.combinations(range(3), 2) for cols in itertools.combinations(range(3), 2)]
    check("a 3 x 3 matrix with positive entries and all nine 2 x 2 minors positive whose determinant is -1: positivity of order three is not determined by order two",
          (all(v > 0 for row in Zw for v in row), all(mn > 0 for mn in minors2), det(Zw)), (True, True, -1), status="EXHAUSTIVE")
    Zv = [[Fr(1), Fr(1), Fr(1)], [Fr(1), Fr(2), Fr(3)], [Fr(1), Fr(4), Fr(9)]]
    check("beside it, the Vandermonde matrix on 1, 2, 3 has every minor positive (determinant 2)", (det(Zv), all(det([[Zv[r][c] for c in cols] for r in rows]) > 0 for rows in itertools.combinations(range(3), 2) for cols in itertools.combinations(range(3), 2))), (2, True), status="EXHAUSTIVE")


# --------------------------------------------------------------------------- E. the moduli space and the unit basis
def u_coord(z, i, j):
    """the dihedral coordinate u_ij = [i i+1 | j+1 j] on n ordered points z (1-based, cyclic)"""
    n = len(z)
    zi, zi1, zj, zj1 = z[i - 1], z[i % n], z[j - 1], z[j % n]
    return (zi - zj1) * (zi1 - zj) / ((zi - zj) * (zi1 - zj1))


def part_moduli():
    rng = random.Random(SEED + 3)
    ok_eq, ok_range, ok_inv, n_conf = True, True, True, 0
    for n in (4, 5, 6, 7):
        chords = diagonals(n)
        for _ in range(20):
            z = sorted(rng.sample([Fr(k, 3) for k in range(-40, 41)], n))
            us = {ch: u_coord(z, *ch) for ch in chords}
            for ch in chords:
                prod = Fr(1)
                for other in chords:
                    if crosses(ch, other):
                        prod *= us[other]
                ok_eq = ok_eq and us[ch] + prod == 1
            ok_range = ok_range and all(0 < v < 1 for v in us.values())
            al, be, ga, de = Fr(2), Fr(1), Fr(1), Fr(3)
            w = [(al * t + be) / (ga * t + de) for t in z if ga * t + de != 0]
            if len(w) == n:
                ok_inv = ok_inv and all(u_coord(w, *ch) == us[ch] for ch in chords)
            n_conf += 1
    check("the u-equations u_ij + prod over crossing chords of u_kl = 1, for n = 4..7 and every chord, at %d ordered configurations" % n_conf, ok_eq, status="SAMPLED")
    check("on ordered points every u_ij lies strictly between 0 and 1, and each is unchanged by a Moebius map of the points", (ok_range, ok_inv), (True, True), status="SAMPLED")
    # four points: the scattering equation as a map
    ok = True
    for c in (Fr(1), Fr(5, 2), Fr(7)):
        for k in range(1, 12):
            sig = Fr(k, 12)
            s = c * sig
            t = c - s
            ok = ok and s / sig - t / (1 - sig) == 0                              # sigma = s / (s + t) solves the four-point scattering equation
            ok = ok and f_int(0, 1, sig) == f_int(0, c, s) * c                    # the worldsheet form is the pull-back of the kinematic form
            ok = ok and f_int(0, c, s) == 1 / s + 1 / t                           # ... and the kinematic form is the amplitude 1/s + 1/t
    check("four points: sigma = s/(s+t) solves the scattering equation and carries d sigma/(sigma(1-sigma)) to (1/s + 1/t) ds on s + t = c", ok, status="PROVED")
    d_glh = C26.det3([C26.GN, C26.L_PL, C26.HB])
    d_planck = C26.det3([C26.L_PL, C26.T_PL, C26.M_PL])
    check("Proposition 3: the change of unit basis (c, hbar, G) -> (G, l, hbar) multiplies d log c ^ d log hbar ^ d log G by -3/2; (l, t, m) of Planck by -1/2",
          (d_glh, d_planck), (Fr(-3, 2), Fr(-1, 2)), status="PROVED")
    value("determinants of the two unit-basis changes", (d_glh, d_planck))
    lam_l2 = C26.mul(C26.powr(C26.L_PL, 2), C26.powr(C26.L_PL, -2))               # a length squared over a length squared
    check("a dimensionless monomial has exponent vector zero in either basis: it is a function on the quotient, which the factor -3/2 does not reach", lam_l2, (Fr(0), Fr(0), Fr(0)), status="PROVED")


# --------------------------------------------------------------------------- F. accordiohedra, cyclohedra, Stokes polytopes
def quadrangulations(n):
    k = (n - 4) // 2
    return [d for d in dissections(n) if len(d) == k and all((j - i) % 2 == 1 for i, j in d)]


def centrally_symmetric_triangulations(two_n):
    half = two_n // 2

    def image(d):
        a, b = ((d[0] - 1 + half) % two_n) + 1, ((d[1] - 1 + half) % two_n) + 1
        return (min(a, b), max(a, b))

    return [t for t in triangulations(two_n) if {image(d) for d in t} == set(t)], image


def part_stokes():
    check("quadrangulations of the 4-, 6-, 8- and 10-gon: 1, 3, 12, 55, the Fuss-Catalan numbers C(3N, N)/(2N+1) of the cited source",
          [len(quadrangulations(n)) for n in (4, 6, 8, 10)], [math.comb(3 * N, N) // (2 * N + 1) for N in (1, 2, 3, 4)], status="EXHAUSTIVE")
    splits = {frozenset(s) for s in itertools.combinations(range(1, 7), 3) if 1 in s}
    planar = [s for s in splits if any(s == frozenset(((k + i - 1) % 6) + 1 for i in range(3)) or frozenset(range(1, 7)) - s == frozenset(((k + i - 1) % 6) + 1 for i in range(3)) for k in range(1, 7))]
    check("six points, quartic vertices: 10 one-propagator trees, of which 3 are planar; the Stokes polytopes carry the 3", (len(splits), len(planar)), (10, 3), status="EXHAUSTIVE")
    # the weights: alpha_1 (1/X14 + 1/X36) + alpha_2 (1/X25 + 1/X14) + alpha_3 (1/X36 + 1/X25) = 1/X14 + 1/X25 + 1/X36
    M = [[Fr(1), Fr(1), Fr(0)], [Fr(0), Fr(1), Fr(1)], [Fr(1), Fr(0), Fr(1)]]      # rows: coefficient of 1/X14, 1/X25, 1/X36
    dM = det(M)
    sol = [det([[Fr(1) if c == col else M[r][c] for c in range(3)] for r in range(3)]) / dM for col in range(3)]
    rng = random.Random(SEED + 4)
    ok = True
    for _ in range(20):
        x14, x25, x36 = (Fr(rng.randint(1, 20), rng.randint(1, 4)) for _ in range(3))
        ok = ok and Fr(1, 2) * ((1 / x14 + 1 / x36) + (1 / x25 + 1 / x14) + (1 / x36 + 1 / x25)) == 1 / x14 + 1 / x25 + 1 / x36
    check("the three one-dimensional Stokes polytopes of the hexagon reproduce the planar six-point amplitude with weights (1/2, 1/2, 1/2), and with no others (determinant 2)",
          (sol, dM, ok), ([Fr(1, 2)] * 3, 2, True), status="EXHAUSTIVE")
    cs, orbits = [], []
    for half in (2, 3, 4, 5):
        tri_cs, image = centrally_symmetric_triangulations(2 * half)
        cs.append(len(tri_cs))
        orbits.append(len({frozenset((d, image(d))) for d in diagonals(2 * half)}))
    check("centrally symmetric triangulations of the 4-, 6-, 8- and 10-gon: 2, 6, 20, 70 = C(2n-2, n-1); orbits of diagonals: 2, 6, 12, 20 = n^2 - n",
          (cs, orbits), ([math.comb(2 * h - 2, h - 1) for h in (2, 3, 4, 5)], [h * h - h for h in (2, 3, 4, 5)]), status="EXHAUSTIVE")
    faces = []
    for half in (3, 4):
        tri_cs, image = centrally_symmetric_triangulations(2 * half)
        orbs = sorted({tuple(sorted({d, image(d)})) for d in diagonals(2 * half)})
        verts = [frozenset(o for o in orbs if o[0] in t) for t in tri_cs]
        pats_ok = True
        compatible = set()
        for a, b in itertools.combinations(orbs, 2):
            pats = {(int(a in v), int(b in v)) for v in verts}
            pats_ok = pats_ok and {(0, 0), (0, 1), (1, 0)} <= pats
            if (1, 1) in pats:
                compatible.add((a, b))
        cliques = []

        def grow(start, chosen):
            cliques.append(frozenset(chosen))
            for i in range(start, len(orbs)):
                if all((c, orbs[i]) in compatible for c in chosen):
                    grow(i + 1, chosen + [orbs[i]])

        grow(0, [])
        below = {frozenset(sub) for v in verts for r in range(len(v) + 1) for sub in itertools.combinations(sorted(v), r)}
        faces.append((len(orbs), len(verts), pats_ok, set(cliques) == below, len(cliques)))
    check("the cyclohedron of the hexagon and of the octagon: the sets of pairwise compatible orbits are exactly the faces (13 and 63 of them), so here too the faces are the statistics closure of the vertices",
          faces, [(6, 6, True, True, 13), (12, 20, True, True, 63)], status="EXHAUSTIVE")
    ct_S = C26.cycle_type(C26.S)
    ct_gen, ct_tier = C26.cycle_type(C26.s_gen), C26.cycle_type(C26.s_tier)
    check("cycle types on the 26 slots: S has %s; its two factors have %s and %s; S has no cycle of length 3" % (ct_S, ct_gen, ct_tier),
          (ct_S, 3 in ct_S), ([1, 1, 4, 4, 4, 6, 6], False), status="EXHAUSTIVE")
    value("cycle types (S, generation factor, tier factor)", (ct_S, ct_gen, ct_tier))


# --------------------------------------------------------------------------- G. the cosmological chain
def psi_time(xs, ys):
    """the wavefunction of the chain graph with vertex energies xs and edge energies ys, from its
    time-integral representation: each propagator is three terms (two time orderings and a boundary
    term), each with a factor 1/(2y); a time-ordered integral of exponentials over
    eta_1 < ... < eta_n < 0 is the product of the reciprocals of the partial sums of exponents.
    Returns (value, number of terms, number of time-ordered pieces)."""
    n = len(xs)
    total, pieces = Fr(0), 0
    for combo in itertools.product("ABC", repeat=len(ys)):
        expo = list(xs)
        later = []                                   # (a, b): eta_a > eta_b
        sign = Fr(1)
        for e, kind in enumerate(combo):
            a, b, y = e, e + 1, ys[e]
            sign /= 2 * y
            if kind == "A":                          # theta(eta_a - eta_b) exp(-y (eta_a - eta_b))
                expo[a] -= y
                expo[b] += y
                later.append((a, b))
            elif kind == "B":
                expo[a] += y
                expo[b] -= y
                later.append((b, a))
            else:                                    # the boundary term  - exp(+y (eta_a + eta_b))
                expo[a] += y
                expo[b] += y
                sign = -sign
        for order in itertools.permutations(range(n)):          # earliest first
            pos = {v: i for i, v in enumerate(order)}
            if any(pos[a] < pos[b] for a, b in later):
                continue
            term, partial = Fr(1), Fr(0)
            for v in order:
                partial += expo[v]
                term /= partial
            total += sign * term
            pieces += 1
    return total, 3 ** len(ys), pieces


def psi_rec(xs, ys):
    """the same wavefunction from the recursion on cut edges; returns (value, number of terms)"""
    if len(xs) == 1:
        return Fr(1) / xs[0], 1
    total, terms = Fr(0), 0
    for e, y in enumerate(ys):
        left_x = list(xs[:e + 1])
        right_x = list(xs[e + 1:])
        left_x[-1] += y
        right_x[0] += y
        lv, lt = psi_rec(left_x, list(ys[:e]))
        rv, rt = psi_rec(right_x, list(ys[e + 1:]))
        total += lv * rv
        terms += lt * rt
    return total / sum(xs), terms


def part_cosmological():
    rng = random.Random(SEED + 5)
    pos = lambda: Fr(rng.randint(1, 12), rng.randint(1, 3))
    ok = True
    for _ in range(40):
        x1, x2, y = pos(), pos(), pos()
        tv, terms, pieces = psi_time([x1, x2], [y])
        ok = ok and tv == 1 / ((x1 + x2) * (x1 + y) * (x2 + y)) == psi_rec([x1, x2], [y])[0] and (terms, pieces) == (3, 4)
    check("two sites: the time-integral representation (3 terms, each with the factor 1/(2y)) sums to 1/((x1+x2)(x1+y)(x2+y)) at 40 points", ok, status="PROVED")
    report = []
    for sites, npts in ((3, 30), (4, 8)):
        ok = True
        for _ in range(npts):
            xs, ys = [pos() for _ in range(sites)], [pos() for _ in range(sites - 1)]
            tv, terms, pieces = psi_time(xs, ys)
            rv, rterms = psi_rec(xs, ys)
            ok = ok and tv == rv
        report.append((sites, terms, pieces, rterms))
        check("%d sites: the time-integral representation (%d terms, %d time-ordered pieces) equals the recursion on cut edges (%d terms) at %d points" % (sites, terms, pieces, rterms, npts), ok, status="SAMPLED")
    value("chain: (sites, time-integral terms, time-ordered pieces, recursion terms)", report)
    x1, x2, x3, y12, y23 = Fr(2), Fr(3), Fr(5), Fr(7), Fr(11)
    closed = (1 / ((x1 + x2 + x3) * (x1 + y12) * (x2 + y12 + y23) * (x3 + y23))) * (1 / (x2 + x3 + y12) + 1 / (x1 + x2 + y23))
    check("three sites in closed form: 1/((x1+x2+x3)(x1+y12)(x2+y12+y23)(x3+y23)) (1/(x2+x3+y12) + 1/(x1+x2+y23))", psi_rec([x1, x2, x3], [y12, y23])[0], closed, status="PROVED")
    finite = psi_rec([x1, x2, x3], [Fr(0), y23])[0]
    check("the closed form is finite at y12 = 0, where every term of the time-integral representation has a pole", finite == 1 / ((x1 + x2 + x3) * x1 * (x2 + y23) * (x3 + y23)) * (1 / (x2 + x3) + 1 / (x1 + x2 + y23)), status="PROVED")
    check("recursion terms for chains of 1..6 sites: 1, 1, 2, 5, 14, 42", [psi_rec([Fr(1)] * k, [Fr(1)] * (k - 1))[1] for k in range(1, 7)], [1, 1, 2, 5, 14, 42], status="EXHAUSTIVE")
    ok = True
    for sites in (2, 3, 4):
        for _ in range(10):
            xs, ys = [pos() for _ in range(sites)], [pos() for _ in range(sites - 1)]
            lam = pos()
            ok = ok and psi_rec([lam * x for x in xs], [lam * y for y in ys])[0] == psi_rec(xs, ys)[0] / lam ** (2 * sites - 1)
    check("chains of 2, 3 and 4 sites: the wavefunction is homogeneous of degree -(2n-1) in its 2n-1 energies, so with the measure it is a form on projective space (30 instances)", ok, status="SAMPLED")


# --------------------------------------------------------------------------- H. the positive tropical Grassmannian
def tree_point(n, weights, leaves=None):
    """p = -(tree distance) for the planar tree dual to a set of non-crossing diagonals with
    positive weights; leaf i is the side of the n-gon from vertex i to vertex i+1, and the
    diagonal (a, b) separates the leaves a..b-1 from the rest.  `leaves` adds a length to each leaf."""
    p = {}
    for i, j in itertools.combinations(range(1, n + 1), 2):
        dist = sum(w for (a, b), w in weights.items() if (a <= i < b) != (a <= j < b))
        if leaves:
            dist += leaves[i] + leaves[j]
        p[(i, j)] = -dist
    return p


def positive_relations(n, p):
    return all(p[(i, k)] + p[(j, l)] == min(p[(i, j)] + p[(k, l)], p[(i, l)] + p[(j, k)]) for i, j, k, l in itertools.combinations(range(1, n + 1), 4))


def tropical_relations(n, p):
    """the three-term relation of the full tropical Grassmannian: the minimum is attained at least twice"""
    for i, j, k, l in itertools.combinations(range(1, n + 1), 4):
        terms = sorted((p[(i, k)] + p[(j, l)], p[(i, j)] + p[(k, l)], p[(i, l)] + p[(j, k)]))
        if terms[0] != terms[1]:
            return False
    return True


def part_tropical():
    rng = random.Random(SEED + 6)
    ok, n_trees = True, []
    for n in (5, 6, 7):
        T = triangulations(n)
        n_trees.append(len(T))
        for t in T:
            for _ in range(4):
                w = {d: Fr(rng.randint(1, 15), rng.randint(1, 3)) for d in t}
                leaves = {i: Fr(rng.randint(0, 9), 2) for i in range(1, n + 1)}
                ok = ok and positive_relations(n, tree_point(n, w, leaves))
    check("every planar trivalent tree on 5, 6 and 7 leaves (%s of them) satisfies p_ik + p_jl = min(p_ij + p_kl, p_il + p_jk) for all i<j<k<l, with 4 random positive weightings and arbitrary leaf lengths each" % n_trees,
          (ok, n_trees), (True, [5, 14, 42]), status="SAMPLED")
    # a non-planar tree: the split {1, 3} | {2, 4, 5}
    w = Fr(3)
    p = {(i, j): -(w if (i in (1, 3)) != (j in (1, 3)) else Fr(0)) for i, j in itertools.combinations(range(1, 6), 2)}
    check("the tree with the non-planar split {1,3} | {2,4,5} satisfies the tropical relation and fails the positive one", (tropical_relations(5, p), positive_relations(5, p)), (True, False), status="EXHAUSTIVE")
    P = tree_point(4, {(1, 3): Fr(1)})
    Q = tree_point(4, {(2, 4): Fr(1)})
    add = {k: P[k] + Q[k] for k in P}
    mx = {k: max(P[k], Q[k]) for k in P}
    A = {(1, 2): Fr(-2), (3, 4): Fr(-2), (1, 4): Fr(0), (2, 3): Fr(0), (1, 3): Fr(-4), (2, 4): Fr(0)}
    B = dict(A)
    B[(1, 3)], B[(2, 4)] = Fr(0), Fr(-4)
    mn = {k: min(A[k], B[k]) for k in A}
    check("four leaves: two points of the fan whose sum leaves it, two whose coordinate-wise maximum leaves it, two whose coordinate-wise minimum leaves it",
          ([positive_relations(4, v) for v in (P, Q, A, B)], [positive_relations(4, v) for v in (add, mx, mn)]), ([True] * 4, [False] * 3), status="EXHAUSTIVE")


# --------------------------------------------------------------------------- I. projections, the law, and the two anchors
def hull_cells(X, box):
    """the cells of the box in the convex hull of X, by Caratheodory: a point of the hull of a set
    in dimension d is a convex combination of at most d + 1 of its points; exact arithmetic"""
    X = sorted(X)
    d = len(box)
    out = set()
    for p in itertools.product(*box):
        if p in X:
            out.add(p)
            continue
        found = False
        for size in range(2, d + 2):
            for sub in itertools.combinations(X, size):
                if _in_simplex(p, sub):
                    found = True
                    break
            if found:
                break
        if found:
            out.add(p)
    return frozenset(out)


def _in_simplex(p, pts):
    """is p a convex combination of pts?  Solve for barycentric weights by exact elimination."""
    k, d = len(pts), len(p)
    rows = [[Fr(pt[c]) for pt in pts] + [Fr(p[c])] for c in range(d)] + [[Fr(1)] * k + [Fr(1)]]
    r = 0
    piv = []
    for c in range(k):
        pr = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        rows[r] = [v / rows[r][c] for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    if any(all(v == 0 for v in row[:-1]) and row[-1] != 0 for row in rows):
        return False
    if len(piv) < k:                                 # affinely dependent points: a smaller subset is tried elsewhere
        return False
    return all(rows[i][-1] >= 0 for i in range(k))


def cylinder(projs, d=3):
    return {x for x in itertools.product((0, 1), repeat=d) if all((x[i], x[j]) in projs[(i, j)] for (i, j) in projs)}


def cyl_k(S, d, k):
    """the cells of {0,1}^d all of whose projections to k coordinates occur in S"""
    S = set(S)
    pr = {T: {tuple(x[i] for i in T) for x in S} for T in itertools.combinations(range(d), k)}
    return {x for x in itertools.product((0, 1), repeat=d) if all(tuple(x[i] for i in T) in pr[T] for T in pr)}


def cyclic_polytope_faces():
    """the faces of the convex hull of six points of the moment curve in four dimensions, each as its
    set of vertices 0..5, computed from the points: a facet is four points whose hyperplane has the
    other two strictly on one side, and the polytope is simplicial, so the faces are the subsets of facets"""
    ts = [Fr(k) for k in (1, 2, 3, 5, 8, 13)]
    Zm = [[t ** e for e in range(5)] for t in ts]
    facets = set()
    for A in itertools.combinations(range(6), 4):
        signs = [det([Zm[a] for a in A] + [Zm[x]]) for x in range(6) if x not in A]
        if all(v > 0 for v in signs) or all(v < 0 for v in signs):
            facets.add(frozenset(A))
    faces = {frozenset(sub) for f in facets for r in range(5) for sub in itertools.combinations(sorted(f), r)}
    return facets, faces


def part_cyclic():
    facets, faces = cyclic_polytope_faces()
    gale = {frozenset({i, (i + 1) % 6, j, (j + 1) % 6}) for i in range(6) for j in range(6)}
    gale = {f for f in gale if len(f) == 4}
    fvec = [sum(1 for f in faces if len(f) == r) for r in range(5)]
    check("the cyclic polytope on six points of the moment curve in four dimensions: 9 facets, the sets {i, i+1, j, j+1}; faces by number of vertices 1, 6, 15, 18, 9, 49 in all with the empty face",
          (facets == gale, fvec, len(faces)), (True, [1, 6, 15, 18, 9], 49), status="EXHAUSTIVE")
    cells = {tuple(1 if v in f else 0 for v in range(6)) for f in faces}
    c2, c3 = cyl_k(cells, 6, 2), cyl_k(cells, 6, 3)
    nonfaces = [set(sub) for r in range(1, 7) for sub in itertools.combinations(range(6), r)
                if frozenset(sub) not in faces and all(frozenset(q) in faces for q in itertools.combinations(sub, r - 1))]
    check("its faces are not 2-determined: every pair of vertices is an edge, so the cylinder over the pairs is all 64 sets, 15 of them spurious; they are 3-determined; the minimal non-faces are {1,3,5} and {2,4,6}",
          (len(c2), len(c2 - cells), c3 == cells, D.kdet(cells, [[0, 1]] * 6, 2), D.kdet(cells, [[0, 1]] * 6, 3), nonfaces), (64, 15, True, False, True, [{0, 2, 4}, {1, 3, 5}]), status="EXHAUSTIVE")
    value("cyclic polytope: faces, 2-cylinder, spurious", (len(faces), len(c2), len(c2 - cells)))

    def split(side):
        seen = {}
        for b in side:
            for q in itertools.combinations([v - 1 for v in b], 4):
                seen[frozenset(q)] = seen.get(frozenset(q), 0) + 1
        return {q for q, c in seen.items() if c == 2}, {q for q, c in seen.items() if c == 1}

    (cut_l, out_l), (cut_r, out_r) = split(CYC_LEFT), split(CYC_RIGHT)
    all4 = {frozenset(q) for q in itertools.combinations(range(6), 4)}
    check("the 15 sets of four points are the denominators of the six brackets: the 9 facets occur once on each side of the identity, and the other 6 are the cuts, the three that contain {1,3,5} on one side and the three that contain {2,4,6} on the other",
          (out_l == facets, out_r == facets, cut_l == {q for q in all4 if {0, 2, 4} <= q}, cut_r == {q for q in all4 if {1, 3, 5} <= q}, len(cut_l | cut_r | facets)),
          (True, True, True, True, 15), status="EXHAUSTIVE")


W = [(0, 0, 0), (0, 1, 1), (1, 0, 1)]
TETRA = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
PRINTED_P23 = {(0, 0), (1, 1)}


def part_projections():
    cube = list(itertools.product((0, 1), repeat=3))
    not2 = {L: 0 for L in hlaw.LANGS}
    n_sets = 0
    geom_ne_hull = 0
    hull_inside = hull_is_self = geom_is_stat = True
    for r in range(1, 9):
        for sub in itertools.combinations(cube, r):
            X = frozenset(sub)
            cl, box = hlaw.closures(X)
            n_sets += 1
            for L in hlaw.LANGS:
                if not D.kdet(cl[L], box, 2):
                    not2[L] += 1
            h = hull_cells(X, box)
            hull_inside = hull_inside and h <= cl["geometry"]
            hull_is_self = hull_is_self and h == X
            geom_is_stat = geom_is_stat and cl["geometry"] == cl["statistics"]
            if h != cl["geometry"]:
                geom_ne_hull += 1
    check("over all %d non-empty subsets of the cube: closures that are not 2-determined: order %d, algebra %d, geometry %d, statistics %d, information %d"
          % (n_sets, not2["order"], not2["algebra"], not2["geometry"], not2["statistics"], not2["information"]),
          (n_sets, not2["order"], not2["algebra"], not2["geometry"], not2["statistics"], not2["information"]), (255, 0, 0, 0, 0, 54), status="EXHAUSTIVE")
    value("subsets of the cube whose join-closure is not 2-determined", not2["information"])
    check("over the same 255 sets: the convex hull's cells are the set itself, the law's geometry closure equals its statistics closure, and %d sets are not recovered from their three projections" % geom_ne_hull,
          (hull_inside, hull_is_self, geom_is_stat, geom_ne_hull), (True, True, True, 90), status="EXHAUSTIVE")
    value("vertex sets of the cube not recovered from their three coordinate projections", geom_ne_hull)
    n2, same2 = 0, True
    grid = list(itertools.product((0, 1, 2), repeat=2))
    for r in range(1, 10):
        for sub in itertools.combinations(grid, r):
            X = frozenset(sub)
            cl, box = hlaw.closures(X)
            same2 = same2 and hull_cells(X, box) == cl["geometry"]
            n2 += 1
    check("in two dimensions the two agree: over all %d non-empty subsets of the 3 x 3 grid the law's geometry closure is the convex hull's cells" % n2, (n2, same2), (511, True), status="EXHAUSTIVE")
    full = [[0, 1, 2], [0, 1, 2]]
    rev_ok = True
    for r in range(1, 10):
        for sub in itertools.combinations(grid, r):
            h = hull_cells(sub, full)
            for fx, fy in ((0, 1), (1, 0), (1, 1)):
                flip = lambda pt: (2 - pt[0] if fx else pt[0], 2 - pt[1] if fy else pt[1])
                rev_ok = rev_ok and hull_cells([flip(pt) for pt in sub], full) == frozenset(flip(pt) for pt in h)
    check("and the hull commutes with each of the three coordinate reversals of the grid, over the same 511 sets", rev_ok, status="EXHAUSTIVE")
    # the three-cell witness
    J = D.joinclose(W)
    projs = {(i, j): {(x[i], x[j]) for x in J} for i, j in ((0, 1), (0, 2), (1, 2))}
    cyl = cylinder(projs)
    check("the three-cell witness: its join-closure adds (1,1,1); the projections are {00,01,10,11}, {00,01,11}, {00,01,11}; the cylinder has 5 cells, (0,0,1) spurious",
          (sorted(J - set(W)), sorted(projs[(0, 1)]), sorted(projs[(0, 2)]), sorted(projs[(1, 2)]), len(cyl), sorted(cyl - J)),
          ([(1, 1, 1)], [(0, 0), (0, 1), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 1)], [(0, 0), (0, 1), (1, 1)], 5, [(0, 0, 1)]), status="EXHAUSTIVE")
    printed = dict(projs)
    printed[(1, 2)] = PRINTED_P23
    cyl_p = cylinder(printed)
    check("the manuscript's third projection {00, 11} omits the image of (1,0,1): with it the cylinder has 3 cells, loses (1,0,1) and has no spurious cell",
          (sorted(cyl_p), (1, 0, 1) in cyl_p, sorted(cyl_p - J)), ([(0, 0, 0), (0, 1, 1), (1, 1, 1)], False, []), status="REFUTATION")
    fam = []
    for dd in range(3, 9):
        Xd = C26.witness_family(dd)
        Jd = D.joinclose(Xd)
        box = [[0, 1]] * dd
        e_last = tuple(1 if k == dd - 1 else 0 for k in range(dd))
        fam.append((dd, len(Jd), e_last in Jd, D.kdet(Jd, box, dd - 1)))
    check("the family X_d, d = 3..8: the join-closure has 2^(d-1) cells, omits e_d, and is not (d-1)-determined", fam, [(dd, 2 ** (dd - 1), False, False) for dd in range(3, 9)], status="EXHAUSTIVE")
    # the alternating tetrahedron
    clT, boxT = hlaw.closures(frozenset(TETRA))
    hT = hull_cells(TETRA, boxT)
    projT = [sorted({(x[i], x[j]) for x in TETRA}) for i, j in ((0, 1), (0, 2), (1, 2))]
    check("the alternating tetrahedron: every coordinate projection is the full square, so the cylinder is the cube (8 cells); its convex hull holds 4; the law's geometry closure has 8",
          (all(len(p) == 4 for p in projT), len(hT), len(clT["geometry"])), (True, 4, 8), status="REFUTATION")
    # dissections are 2-determined, triangulations are not
    res = []
    for n in (5, 6):
        ds = diagonals(n)
        box = [[0, 1]] * len(ds)
        res.append((n, D.kdet(as_cells(dissections(n), ds), box, 2), D.kdet(as_cells(triangulations(n), ds), box, 2)))
    check("n = 5, 6: the non-crossing sets are 2-determined and the triangulations alone are not", res, [(5, True, False), (6, True, False)], status="EXHAUSTIVE")


def part_anchors():
    X26 = frozenset(C26.X)
    cl, _ = hlaw.closures(X26)
    sizes = tuple(len(cl[L]) for L in hlaw.LANGS)
    image = {C26.S(x) for x in C26.X}
    check("the 26 addresses: |S(X)| - |X| = 0, as for every bijection; the law's closures have %s cells (%s), excess %s"
          % (list(sizes), ", ".join(hlaw.LANGS), [s - 26 for s in sizes]), (len(image) - 26, sorted(s - 26 for s in sizes)), (0, [0, 2, 8, 8, 8]), status="EXHAUSTIVE")
    value("closures of the 26 addresses (order, algebra, geometry, information, statistics)", sizes)
    check("the relabelled permutation is the same permutation: S_G(x) = S(x) on all 26 slots", all(C26.S_G(x) == C26.S(x) for x in C26.X), status="EXHAUSTIVE")
    check("slots of the published index: 1.4 is Lambda l^2, 2.10 the leptonic phase, and the neutrino masses sit at 4.2, 4.4, 4.6 (4.3 and 4.5 are the muon and the tau)",
          (C26.NAMES[(1, 4)], C26.NAMES[(2, 10)], [C26.NAMES[(4, j)] for j in range(2, 7)]),
          ("Lambda l^2", "delta (PMNS)", ["m_nu1/m_Pl", "m_mu/m_Pl", "m_nu2/m_Pl", "m_tau/m_Pl", "m_nu3/m_Pl"]), status="CITED")
    lam, g = C26.lambda_lpl2()
    mpl = C26.DATA["m_Pl"]
    entropy = 3 * math.pi / g
    rho4 = (g / (8 * math.pi)) ** 0.25 * mpl * 1e3
    bare = g ** 0.25 * mpl * 1e3
    sig = C26.sig
    check("from the constants paper's cited cosmology: Lambda l^2 = 2.85e-122, 3 pi/(Lambda l^2) = 3.31e122, the vacuum scale 2.24 meV (5.01 meV without the 8 pi)",
          (sig(g, 3), sig(entropy, 3), sig(rho4, 3), sig(bare, 3)), (2.85e-122, 3.31e122, 2.24, 5.01), status="MEASURED")
    check("the manuscript's three figures are the same formulas at Lambda l^2 = 1e-122 exactly: 3 pi/1e-122 = 9.42e122 and (1e-122)^(1/4) m_Pl = 3.861 meV",
          (sig(3 * math.pi / 1e-122, 3), sig(1e-122 ** 0.25 * mpl * 1e3, 4)), (9.42e122, 3.861), status="MEASURED")
    check("the rounding is a factor 2.85 in the first two and 1.30 in the third; the third also omits the 8 pi, a further factor 2.24",
          (sig(g / 1e-122, 3), sig((g / 1e-122) ** 0.25, 3), sig((8 * math.pi) ** 0.25, 3)), (2.85, 1.3, 2.24), status="MEASURED")
    value("Lambda l^2, entropy, vacuum scale meV, without 8 pi", (sig(g, 4), sig(entropy, 4), sig(rho4, 4), sig(bare, 4)))


# --------------------------------------------------------------------------- negative controls
def negative_controls():
    """Each entry is a false statement and the verdict the code above gives it; a verdict of True
    means the statement was NOT refuted, which fails the run."""
    print("-- negative controls: each must be refuted")
    J = D.joinclose(W)
    true_p23 = {(x[1], x[2]) for x in J}
    projs = {(i, j): {(x[i], x[j]) for x in J} for i, j in ((0, 1), (0, 2), (1, 2))}
    printed = dict(projs)
    printed[(1, 2)] = PRINTED_P23
    X26 = frozenset(C26.X)
    cl26, _ = hlaw.closures(X26)
    lam, g = C26.lambda_lpl2()
    mpl = C26.DATA["m_Pl"]
    sig = C26.sig
    clT, boxT = hlaw.closures(frozenset(TETRA))
    ds5 = diagonals(5)
    T5, D5 = as_cells(triangulations(5), ds5), as_cells(dissections(5), ds5)
    cl5, _ = hlaw.closures(T5)
    ds4 = diagonals(4)
    cl4, _ = hlaw.closures(as_cells(triangulations(4), ds4))
    rng = random.Random(SEED + 9)
    Y, Zs = random_points(rng, 6, 5)
    x14, x25, x36 = Fr(2), Fr(3), Fr(5)
    poly = pentagon(Fr(1), Fr(2), Fr(3))
    Yp = [Fr(1), Fr(1, 2), Fr(1)]
    a, b, y = Fr(1), Fr(4), Fr(2)
    mob = lambda t: (2 * t + 1) / (t + 3)
    p_np = {(i, j): -(Fr(3) if (i in (1, 3)) != (j in (1, 3)) else Fr(0)) for i, j in itertools.combinations(range(1, 6), 2)}
    P, Q = tree_point(4, {(1, 3): Fr(1)}), tree_point(4, {(2, 4): Fr(1)})
    cs = [Fr(0), Fr(2), Fr(5), Fr(9)]
    Zw = [[Fr(1), Fr(1), Fr(1)], [Fr(1), Fr(2), Fr(3)], [Fr(1), Fr(5), Fr(8)]]
    splits = {frozenset(s) for s in itertools.combinations(range(1, 7), 3) if 1 in s}
    cyc_cells = {tuple(1 if v in f else 0 for v in range(6)) for f in cyclic_polytope_faces()[1]}
    Mtp = [[Fr(1)] * 4, [Fr(t) for t in (1, 2, 3, 5)]]
    swapped = [[row[c] for c in (1, 0, 2, 3)] for row in Mtp]
    pm = [swapped[0][i] * swapped[1][j] - swapped[0][j] * swapped[1][i] for i, j in itertools.combinations(range(4), 2)]
    all_orders_one_sign = all(v > 0 for v in pm) or all(v < 0 for v in pm)
    term_at_zero_ok = True
    try:
        psi_time([Fr(2), Fr(3)], [Fr(0)])
    except ZeroDivisionError:
        term_at_zero_ok = False
    controls = [
        ("the manuscript's third projection {00, 11} is the projection of the join-closure", PRINTED_P23 == true_p23),
        ("the cylinder over the manuscript's three printed projections has the five cells it prints", len(cylinder(printed)) == 5),
        ("the ledger excess E = 0 is the closure excess of the 26 addresses in every language", all(len(cl26[L]) == 26 for L in hlaw.LANGS)),
        ("S_G is a second permutation, different from S", any(C26.S_G(x) != C26.S(x) for x in C26.X)),
        ("Lambda l^2 is 1.00e-122 to three figures", sig(g, 3) == 1.00e-122),
        ("the de Sitter entropy is 9.42e122", sig(3 * math.pi / g, 3) == 9.42e122),
        ("3.861 meV is the fourth root of the vacuum energy density", sig((g / (8 * math.pi)) ** 0.25 * mpl * 1e3, 4) == 3.861),
        ("the published index holds Lambda l^2 at slot 1.1", C26.NAMES[(1, 1)] == "Lambda l^2"),
        ("slots 4.2 to 4.6 are all neutrino masses", all("nu" in C26.NAMES[(4, j)] for j in range(2, 7))),
        ("S has a cycle of length 3", 3 in C26.cycle_type(C26.S)),
        ("a convex polytope is determined by its coordinate projections (the alternating tetrahedron)", len(hull_cells(TETRA, boxT)) == 8),
        ("the law's geometry closure is the convex hull in three dimensions", clT["geometry"] == hull_cells(TETRA, boxT)),
        ("the join-closure of the triangulations of the pentagon stays inside the non-crossing sets", cl5["information"] <= D5),
        ("information is contained in statistics on the pentagon's triangulations", cl5["information"] <= cl5["statistics"]),
        ("at n = 4 the statistics closure of the triangulations is the set of non-crossing sets", len(cl4["statistics"]) == 3),
        ("the triangulations of the pentagon are 2-determined", D.kdet(T5, [[0, 1]] * 5, 2)),
        ("the Stokes weights (1, 1, 1) reproduce the six-point amplitude", (1 / x14 + 1 / x36) + (1 / x25 + 1 / x14) + (1 / x36 + 1 / x25) == 1 / x14 + 1 / x25 + 1 / x36),
        ("all ten six-point quartic channels are planar", len(splits) == 3),
        ("the tree with the split {1,3} | {2,4,5} lies in the positive tropical Grassmannian", positive_relations(5, p_np)),
        ("the positive tropical Grassmannian is closed under addition", positive_relations(4, {k: P[k] + Q[k] for k in P})),
        ("dropping one triangle leaves the pentagon's function unchanged", fan(poly, 0, Yp, drop=2) == fan(poly, 0, Yp)),
        ("the six simplex functions sum to zero with all signs plus", alternating_sum(Y, Zs, signs=[1] * 6) == 0),
        ("the canonical function, without the measure, is unchanged by a change of chart", f_int(mob(a), mob(b), mob(y)) == f_int(a, b, y)),
        ("the cyclic sum vanishes with one interval left out", sum(f_int(cs[t], cs[(t + 1) % 4], Fr(3)) for t in range(3)) == 0),
        ("the change of unit basis (c, hbar, G) -> (G, l, hbar) preserves the logarithmic volume form up to sign", abs(C26.det3([C26.GN, C26.L_PL, C26.HB])) == 1),
        ("positivity of all 2 x 2 minors gives a positive determinant", det(Zw) > 0),
        ("each term of the two-site time-integral representation is finite at y = 0", term_at_zero_ok),
        ("the faces of the cyclic polytope on six points are the sets of pairwise adjacent vertices", len(cyl_k(cyc_cells, 6, 2)) == len(cyc_cells)),
        ("the type of the cell labelled by S is the same in every listing of the 26 slots", anti_exceedances(list(C26.X)[::-1], C26.S) == anti_exceedances(list(C26.X), C26.S)),
        ("the information closure of the triangulations of the pentagon is 2-determined", cyl_k(set(cl5["information"]), 5, 2) == set(cl5["information"])),
        ("every order of the columns keeps the minors of a totally positive matrix of one sign", all_orders_one_sign),
    ]
    bad = 0
    for text, verdict in controls:
        refuted = not verdict
        print("%-4s %-15s %s" % ("ok" if refuted else "FAIL", "REFUTED" if refuted else "NOT REFUTED", text))
        bad += 0 if refuted else 1
    print("%d negative controls, %d not refuted" % (len(controls), bad))
    return bad


def main(argv):
    part_line()
    part_simplices()
    part_associahedron()
    part_grassmannian()
    part_moduli()
    part_stokes()
    part_cosmological()
    part_tropical()
    part_projections()
    part_cyclic()
    part_anchors()
    bad = 0
    if "--selftest" in argv:
        bad = negative_controls()
    if "--values" in argv:
        print("-- values")
        for label, v in VALUES:
            print("   %s: %s" % (label, v))
    fails = RESULTS.count(False)
    print("by status: " + ", ".join("%s %d" % (k, COUNTS[k]) for k in STATUSES if k in COUNTS))
    print("%d obligations, %d failed" % (len(RESULTS), fails))
    return 1 if fails or bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
