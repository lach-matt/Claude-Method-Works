#!/usr/bin/env python3
"""countlight_884.py -- could the count (heavies less lights) have a light among the bulk's fields? (item 884).
Beside COUNTLIGHT-884.md; writes COUNTLIGHT-884.tsv.  Own code; numbers of the record are typed in and named.

  L1  exact     a neutral atom's count is its neutrons; the light that takes neutrons for protons is the count's own;
                a light of the kinds (a(n)) passes the neutron by
  L2  exact     how many hands the sums ask for, in whole numbers; two hands of count -1 fix the third
  L3  exact     every lawful product of known fields changes the count by an even number; what a break by k lets happen
  L4  exact     the least poles: lines of light, lines of the count, colour; when a filling holds the hand
  L5  exact     one field for charge and count: the sixteen of five signs; carriers; none in the smaller one
  L6  computed  in one field the count's light can't be weak; which part stays whole for which value
  L7  exact     closed net of places: a whole light needs a sum of nought; one broken place takes up all of it
  L8  exact     an even sky: with the lines kept home the sum is nought; with a depth it needn't be
  L9  computed  strength on our plane of a bulk light: M_bulk/M_Pl in any number of directions; the slow running off
  L10 computed  the guess that gravity is weakest: window for the strength; what carries it; the scale of something new
  L11 estimate  a light thinned by the depth, or kept off our plane, is still seen by stars
  L12 computed  can our own neutrinos hide it?  round bodies; far out
  L13 computed  README, body, hole
  L14 computed  the three side by side; the planes' pull; the one-way lane of 775; protons in one field
  L15 exact     a whole light has one strength on every plane; a far layer that holds more lines only makes it weaker
  L16 exact     light in a bent bulk: a shape that is a plain product with the plane's own bars it; a shape whose ripple
                changes with depth takes it, as an exact answer of gravity's and light's own laws; its size
  L17 exact     "whole, weak, a half missing; or broken, none need be": every case of whole or broken, closed or endless
Pairs: smallest, largest l.  python3, numpy, sympy.  [--selftest | --mutants | --tsv]
"""
import itertools
import math
import os
import random
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
HBC = 1.973269804e-7                                                 # eV m
HC_J = 3.16152677e-26                                                # J m
C, NA, YEAR = 2.99792458e8, 6.02214076e23, 3.156e7
MN = 931.494e6                                                       # eV, one unit of atomic weight
MPL = 2.435323e27                                                    # eV, reduced Planck energy
ELL = (0.667e-9, 10.607e-6)                                          # m, the window (record)
GLIM = 1.07e-25                                                      # MICROSCOPE's limit (READ in NEUTRON-866, n9)
ALG = (MN / MPL) ** 2 / (8 * math.pi)                                # gravity between two units of weight, as an alpha
NUMAX, NUSEEN = 0.45, 0.05                                           # eV: at most (record); one of ours (recalled)
MUT = None
OUT = []


def mu(n):
    return MUT == n


def put(key, val, unit, label):
    OUT.append((key, val, unit, label))


def over(g):
    """count force between two neutrons, against their gravity"""
    return g * g / (4 * math.pi) / ALG


# --------------------------------------------------------------- one family, written left-handed: colour, weak, Y, count
FAM = {"q": (3, 2, F(1, 6), F(1, 3)), "uc": (-3, 1, F(-2, 3), F(-1, 3)), "dc": (-3, 1, F(1, 3), F(-1, 3)),
       "l": (1, 2, F(-1, 2), F(-1)), "ec": (1, 1, F(1), F(1)), "nc": (1, 1, F(0), F(1))}
Q = {"p": F(1), "n": F(0), "e": F(-1), "nu": F(0)}
B = {"p": F(1), "n": F(1), "e": F(0), "nu": F(0)}
L = {"p": F(0), "n": F(0), "e": F(1), "nu": F(1)}
CNT = {k: B[k] - L[k] for k in Q}


def L1():
    rng, ok = random.Random(3), True
    for _ in range(400):
        z, n = rng.randint(1, 118), rng.randint(0, 190)
        e = z + (1 if mu("L1") else 0)
        ok &= z * Q["p"] + e * Q["e"] == 0 and z * CNT["p"] + n * CNT["n"] + e * CNT["e"] == n
    a, b = sp.symbols("a b")
    x = {k: a * sp.Rational(Q[k]) + b * sp.Rational(CNT[k]) for k in Q}
    s = sp.solve([x["n"] - x["p"]], [a, b], dict=True)
    same = s == [{a: 0}]
    ratio = [CNT["p"], CNT["n"], CNT["e"], CNT["nu"]] == [1, 1, -1, -1]
    kinds_neutron = 0                                                # electron's kind less tau's: a neutron has neither
    ok &= same and ratio and kinds_neutron != CNT["n"]
    # a(n): can charge + x * count make the electron -1/2 and leave the neutron without charge?
    xx = F(-1, 2)
    ok &= Q["e"] + xx * CNT["e"] == F(-1, 2) and Q["n"] + xx * CNT["n"] == F(-1, 2)
    put("neutral atoms whose count is their neutrons", 400, "of 400", "exact")
    return ok, ("400 of 400 neutral atoms count their neutrons; a light alike on neutron and proton, with electron = "
                "-proton, has nought of charge in it: it is the count's; mixing count into charge to halve the "
                "electron "
                "gives the neutron -1/2")


def L2():
    """the unseen kinds have to add up to -3, and their cubes to -3 (three families, count of the seen ones)"""
    lin = cub = grav = mix = col = weak = F(0)
    for name, (c, w, y, b) in FAM.items():
        if name == "nc":
            continue
        m = abs(c) * w
        lin += m * b
        cub += m * b ** 3
        mix += m * y * b * b
        grav += m * y * y * b
        col += w * b if abs(c) == 3 else 0
        weak += abs(c) * b if w == 2 else 0
    need = (3 * lin, 3 * cub)                                        # left-handed sum of the seen; hands add -x each
    ok = need == (-3, -3) and mix == 0 and grav == 0 and col == 0 and weak == 0
    t = int(need[0]) + (1 if mu("L2") else 0)
    one = t == t ** 3 and t == -3
    # two: x + y = t, x^3 + y^3 = t  ->  x y = (t^3 - t)/(3 t)
    p = F(t ** 3 - t, 3 * t)
    disc = F(t * t) - 4 * p
    two = disc >= 0 and math.isqrt(disc.numerator) ** 2 == disc.numerator and \
        math.isqrt(disc.denominator) ** 2 == disc.denominator
    # three: 3 (x+y)(y+z)(z+x) = t^3 - t, and (x+y)+(y+z)+(z+x) = 2 t
    prod = F(t ** 3 - t, 3)
    three = set()
    if prod.denominator == 1 and prod != 0:
        k = abs(int(prod))
        divs = [s * d for d in range(1, k + 1) if k % d == 0 for s in (1, -1)]
        for a, b in itertools.product(divs, divs):
            if int(prod) % (a * b) == 0:
                c = int(prod) // (a * b)
                if a + b + c == 2 * t:
                    three.add(tuple(sorted((t - a, t - b, t - c))))
    ok &= not one and not two and three == {(-1, -1, -1), (-4, -4, 5)}
    third = t + 2
    ok &= third == -1 and third ** 3 == -3 + 2
    # tie to the neutrino through the Higgs, which has no count: the hand must have the neutrino's own -1
    ties = {s: sum(1 for v in s if v == -1) for s in three}
    ok &= ties.get((-1, -1, -1)) == 3 and ties.get((-4, -4, 5)) == 0
    put("unseen kinds the sums ask for at least", 3, "", "exact")
    return ok, ("seen kinds: sum and cubes short by 3 and 3; one or two new kinds never mend it (two: root of %s); "
                "three "
                "do in %d ways in whole numbers, %s; only -1 can tie to a neutrino; two that do fix the third at %d" %
                (disc, len(three), sorted(three), third))


def L3():
    names = list(FAM)
    ks, seen = {}, 0
    kinds = [(n, s) for n in names for s in (1, -1)]
    odd = 0
    for size in (2, 4, 6):
        for combo in itertools.combinations_with_replacement(kinds, size):
            tri = sum(s * (0 if abs(FAM[n][0]) == 1 else (1 if FAM[n][0] > 0 else -1)) for n, s in combo) % 3
            if tri:
                continue
            y = sum(s * FAM[n][2] for n, s in combo)
            if (2 * y).denominator != 1:
                continue
            d = sum(1 for n, s in combo if FAM[n][1] == 2) + abs(int(2 * y))
            if d % 2:
                continue                                             # weak doublets, Higgses added to mend Y
            c = sum(s * FAM[n][3] for n, s in combo)
            seen += 1
            odd += c.denominator != 1 or int(c) % 2
            ks[int(c)] = ks.get(int(c), 0) + 1
    least = {k: (k if k % 2 == 0 else 2 * k) for k in range(1, 7)}   # by how much matter's count can then change
    if mu("L3"):
        least[3] = 3
    own = {k: 2 % least[k] == 0 for k in least}                      # may a neutrino be its own opposite (change by 2)?
    ok = odd == 0 and seen > 500 and own == {1: True, 2: True, 3: False, 4: False, 5: False, 6: False}
    ok &= least[3] == 6 and min(abs(c) for c in ks if c) == 2
    # the ways to give a neutrino weight: with the hand (l nc h) 0; without it (l l h h) -2
    ok &= FAM["l"][3] + FAM["nc"][3] == 0 and 2 * FAM["l"][3] == -2
    put("lawful products of up to 6 known fields that change the count by an odd number", odd, "of %d" % seen, "exact")
    put("least change of matter's count if the light is broken by threes", least[3], "", "exact")
    return ok, ("%d lawful products, none changes the count by an odd number; least changes for a break by 1..6: %s; a "
                "neutrino may be its own opposite only for a break by 1 or 2; weight with the hand changes the count "
                "by 0, "
                "without it by 2" % (seen, [least[k] for k in range(1, 7)]))


def L4():
    """pole: mY lines of light's kind, mB of the count, weak part b, colour a (mod 3): every kind must see whole "
      "steps"""
    out = {}
    for my, mb in itertools.product(range(-3, 4), repeat=2):
        for a, b in itertools.product(range(3), range(2)):
            fine = True
            for n, (c, w, y, cnt) in FAM.items():
                base = y * my + cnt * mb
                cols = [F(0)] if abs(c) == 1 else [(1 if c > 0 else -1) * F(a, 3)]
                iso = [F(0)] if w == 1 else [F(b, 2)]
                for v in cols:
                    for u in iso:
                        fine &= (base + v + u).denominator == 1
            if fine:
                out[my, mb] = (a, b)
    if mu("L4"):
        out[1, 1] = (1, 1)
    ok = out[1, 0][0] != 0 and out[0, 1][0] != 0 and out[1, 1][0] == 0 and (out[0, 3][0], out[3, 0][0]) == (0, 0)
    ok &= all((my - mb) % 3 == 0 or v[0] != 0 for (my, mb), v in out.items()) and len(out) == 49
    # a filling of such poles shuts a kind in when the kind sees any of its lines
    hand = {(my, mb): (0 * my - 1 * mb) != 0 for my, mb in out}
    ok &= not hand[1, 0] and hand[0, 1] and hand[1, 1] and all(v == (k[1] != 0) for k, v in hand.items())
    put("colour of a pole with one line of light and one of the count", out[1, 1][0], "thirds", "exact")
    return ok, ("least pole of light alone carries colour (%d thirds), of the count alone too (%d); one line of "
                "each, none;"
                " a filling holds the hand on a plane exactly if its poles carry lines of the count" %
                (out[1, 0][0], out[0, 1][0]))


def sixteen():
    res = []
    for s in itertools.product((F(1, 2), F(-1, 2)), repeat=5):
        if sum(1 for v in s if v < 0) % 2 == (1 if mu("L5") else 0):
            cnt = F(2, 3) * (s[0] + s[1] + s[2])
            tl, tr = (s[3] - s[4]) / 2, (s[3] + s[4]) / 2
            res.append((s, cnt, tl, tr, tl + tr + cnt / 2))
    return res


def L5():
    r = sixteen()
    got = sorted((c, q) for _, c, _, _, q in r)
    want = []
    for n, (c, w, y, cnt) in FAM.items():
        for t in ((F(1, 2), F(-1, 2)) if w == 2 else (F(0),)):
            want += [(cnt, y + t)] * abs(c)
    ok = len(r) == 16 and got == sorted(want)
    ok &= sum(c for c, _ in got) == 0 and sum(c ** 3 for c, _ in got) == 0
    hand = [v for v in r if v[1] == 1 and v[4] == 0 and v[2] == 0]
    ok &= len(hand) == 1                                             # one of sixteen: the hand's opposite
    # carriers = roots (+-1, +-1 in two places) + 5: count them by what they do
    roots = []
    for i, j in itertools.combinations(range(5), 2):
        for a, b in itertools.product((1, -1), repeat=2):
            v = [0] * 5
            v[i], v[j] = a, b
            roots.append(v)
    kn = ql = right = dec = 0
    for v in roots:
        c = F(2, 3) * sum(v[:3])
        tl, tr = F(v[3] - v[4], 2), F(v[3] + v[4], 2)
        if any(v[:3]) and any(v[3:]):
            dec += 1
        elif any(v[:3]):
            kn += c == 0
            ql += c != 0
        else:
            kn += tl != 0 and tr == 0
            right += tr != 0 and tl == 0
    total = len(roots) + 5
    known = kn + 2 + 1 + 1                                           # two of colour, one weak, one of light at rest
    ok &= (total, known, ql, right, dec) == (45, 12, 6, 2, 24)
    # the smaller field (five by five): the traceless diagonals that leave colour and weak alone are one line only
    m = sp.Matrix([[3, 2]]).nullspace()
    ok &= len(m) == 1
    fam5 = {"dc": -F(1, 3), "l": F(1, 2)}                            # five = (dc, l): count there -1/3 and -1
    ok &= FAM["dc"][3] / fam5["dc"] != FAM["l"][3] / fam5["l"]       # not a multiple of the one line: count isn't in it
    put("carriers of the least one field that holds charge and count and all sixteen", total, "12 known", "exact")
    put("the same with a fourth colour, left and right alike", 21, "12 known", "exact")
    return ok, ("the 16 signs with an even number of minuses give one family with its hand, charge for charge; the "
                "hand is "
                "one of them; sums nought; carriers %d: known %d, quark to lepton %d, right-handed %d, one more "
                "neutral, %d "
                "that let protons go; the next smaller field has no room for the "
                "count" % (total, known, ql, right, dec))


def L6():
    gp = 0.357                                                       # strength of Y (recalled)
    # Y = T3R + count/2:  1/g'^2 = 1/gR^2 + 1/gB^2, so gB on count/2 is at least g'
    gmin = min(1 / math.sqrt(1 / gp ** 2 - 1 / gr ** 2) for gr in np.linspace(gp * 1.0001, 3.5, 4000))
    g = gp / 2
    ok = gmin >= gp and over(g) > 1e35
    # charges (T3L, T3R, count) of values; what stays whole is what no value feels
    v = {"Higgs": (F(-1, 2), F(1, 2), 0), "right, by twos": (0, -1, 2), "right, by ones": (0, F(-1, 2), 1),
         "right, no count": (0, 0, 0), "turner, no count": (0, 1, 0)}
    if mu("L6"):
        v["right, by twos"] = (0, 0, 0)

    def whole(names):
        m = sp.Matrix([[sp.Rational(F(x)) for x in v[n]] for n in names])
        return m.nullspace()
    def has(ns, w):
        m = sp.Matrix.hstack(*ns)
        return m.rank() == sp.Matrix.hstack(m, sp.Matrix(w)).rank()
    charge, count = [1, 1, sp.Rational(1, 2)], [0, 0, 1]
    both = whole(["Higgs"])
    ours = whole(["Higgs", "right, by twos"])
    ours1 = whole(["Higgs", "right, by ones"])
    other = whole(["Higgs", "turner, no count"])
    ok &= len(both) == 2 and has(both, charge) and has(both, count)
    ok &= len(ours) == 1 and has(ours, charge) and not has(ours, count)
    ok &= len(ours1) == 1 and has(ours1, charge) and not has(ours1, count)
    ok &= len(other) == 1 and has(other, count) and not has(other, charge)
    put("count's light in one field with charge, whole, at least", "%.1e" % over(g), "of gravity", "computed")
    return ok, ("in one field the count's light on a neutron is at least %.2f: %.1e of gravity, %.1e over the limit, "
                "so it "
                "must be broken; a value by ones or twos leaves charge whole and not the count; another value leaves "
                "the "
                "count whole and not charge" % (g, over(g), over(g) / over(GLIM)))


def net(rng, n):
    """a closed net of n places, joined; whole weights"""
    w = [[F(0)] * n for _ in range(n)]
    for i in range(n):
        j = (i + 1) % n
        w[i][j] = w[j][i] = F(rng.randint(1, 5))
    for _ in range(n):
        i, j = rng.sample(range(n), 2)
        w[i][j] = w[j][i] = F(rng.randint(1, 5))
    m = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            if i != j:
                m[i, j] = -sp.Rational(w[i][j])
        m[i, i] = sp.Rational(sum(w[i]))
    return m


def L7():
    rng, ok, taken = random.Random(7), True, []
    for _ in range(12):
        n = rng.randint(5, 8)
        lap = net(rng, n)
        src = sp.zeros(n, 1)
        for i in range(1, n):
            src[i] = rng.randint(-4, 4)
        src[1] += 1 - sum(src)                                       # sum = 1: something is over
        ok &= sp.Matrix.hstack(lap, src).rank() > lap.rank()         # whole and closed: no field exists
        bal = src.copy()
        bal[2] -= 1
        ok &= sp.Matrix.hstack(lap, bal).rank() == lap.rank()        # with the half put anywhere: it does
        brk = lap.copy()
        if not mu("L7"):
            brk[0, 0] += rng.randint(1, 9)                           # one broken place (0), nothing else changed
        if brk.det() == 0:
            return False, "no field with one broken place"
        phi = brk.LUsolve(src)
        up = (brk[0, 0] - lap[0, 0]) * phi[0]
        ok &= up == sum(src) == 1
        taken.append(up)
    put("share of the whole sum that one broken place takes up", 1, "", "exact")
    return ok, ("12 closed nets: with a whole light a sum that isn't nought has no field at all; put the half "
                "anywhere and it "
                "has; break the light at one single place and it always has, and that place takes up all of the sum")


def L8():
    n = 6
    ring = sp.zeros(n, n)
    for i in range(n):
        ring[i, i] += 2
        ring[i, (i + 1) % n] -= 1
        ring[(i + 1) % n, i] -= 1
    even = sp.ones(n, 1)
    home = (ring * even) == sp.zeros(n, 1)                           # an even field has no lines at all: only sum nought
    ok = home and sp.Matrix.hstack(ring, even).rank() > ring.rank()
    # with a depth: two sheets joined place by place, the second holds the half
    big = sp.zeros(2 * n, 2 * n)
    big[:n, :n] = ring + sp.eye(n)
    big[n:, n:] = ring + sp.eye(n)
    big[:n, n:] = big[n:, :n] = -sp.eye(n)
    src = sp.Matrix([1] * n + [(-1 if not mu("L8") else 1)] * n)
    ok &= sp.Matrix.hstack(big, src).rank() == big.rank()
    if ok:
        sol = sp.Matrix([sp.Rational(1, 2)] * n + [-sp.Rational(1, 2)] * n)
        ok &= big * sol == src                                       # every line goes straight across
    # were our sky not exactly even: how much field energy would 0.7 units of count give across the sky?
    nb = 0.25 * 0.117                                                # neutrons a cubic metre (heavies 0.25, recalled)
    dens = GLIM ** 2 * nb ** 2 * (1.4e26) ** 2 / 18 * HC_J
    share = dens / 7.7e-10
    ok &= share < 1e-15
    put("field energy of our neutrons' count over the whole sky, at the limit", "%.0e" % share, "of the "
                                                                                                "sky's", "estimate")
    return ok, ("an exactly even sheet with its lines kept home can't hold any sum but nought; with a second sheet "
                "it can, "
                "all lines going straight over; a slope across our sky would weigh %.0e of it, so nobody would see "
                "it" % share)


def L9():
    rows, ok = [], True
    for l in ELL:
        inv = HBC / l                                                # eV
        m5 = (MPL ** 2 * inv) ** (1 / 3)
        g5 = 1 / math.sqrt(m5 / inv)
        same = []
        for n in (1, 2, 3, 4):                                       # M_Pl^2 = M^(2+n) V, 1/g^2 = M^n V
            m = m5
            v = MPL ** 2 / m ** (2 + n)
            same.append(1 / math.sqrt(m ** n * v))
        ok &= all(abs(s / (m5 / MPL) - 1) < 1e-9 for s in same) and abs(g5 / (m5 / MPL) - 1) < 1e-9
        far = 2e7
        log = math.log(far / l)
        rows.append((m5, g5, over(g5), over(g5) / log, over(g5) / over(GLIM), over(g5) / log / over(GLIM), inv / MPL,
                     over(inv / MPL), log))
    # gathered or not: gravity's weight in the depth falls as W^(n+2), a light's as W^n, W = 1/(1 + sum|z|)
    r = sp.symbols("r", positive=True)
    for n in (1, 2, 3, 4):
        shell = 2 ** n * r ** (n - 1) / sp.factorial(n - 1)
        grav = sp.integrate(sp.expand(shell) / (1 + r) ** (n + 2), (r, 0, sp.oo))
        lead = sp.limit(shell * r / (1 + r) ** (n if not mu("L9") else n + 1), r, sp.oo)
        ok &= grav.is_finite and lead > 0
    need = GLIM * MPL
    room = [l * o[4] for l, o in zip(ELL, rows)]
    ok &= 250 < need < 270 and abs(math.log10(rows[0][4]) - 33.3) < 0.2 and abs(math.log10(rows[1][4]) - 30.5) < 0.3
    ok &= rows[1][6] < GLIM < rows[0][6]
    lmin = HBC / need
    put("bulk's own scale (reduced)", "%.2g; %.2g" % (rows[0][0] / 1e9, rows[1][0] / 1e9), "GeV", "computed")
    put("a bulk light of strength one there, on our plane", "%.1e; %.1e" % (rows[0][1], rows[1][1]), "", "computed")
    put("the same against gravity", "%.0e; %.0e" % (rows[0][2], rows[1][2]), "", "computed")
    put("the same, with its lines running off in the depth, at 20,000 km", "%.0e; %.0e" % (rows[0][3], rows[1][3]), "",
        "computed")
    put("over the limit by, after that", "%.0e; %.0e" % (rows[0][5], rows[1][5]), "", "computed")
    put("scale that a light of the limit's strength would belong to", "%.0f" % need, "eV", "computed")
    put("our bulk's scale over that", "%.0e; %.0e" % (rows[0][0] / need, rows[1][0] / need), "", "computed")
    put("1/strength^2 at least", "%.1e" % (1 / GLIM ** 2), "", "computed")
    put("a light that goes by the bend: strength", "%.1e; %.1e" % (rows[0][6], rows[1][6]), "", "estimate")
    put("the same against gravity", "%.1e; %.1e" % (rows[0][7], rows[1][7]), "", "estimate")
    put("it passes the limit from l", "%.2f" % (lmin * 1e9), "nm up", "estimate")
    return ok, ("a light of strength one at the bulk's scale has g = M/M_Pl here whatever the number of directions: "
                "%.1e; "
                "%.1e, %.0e; %.0e of gravity, %.0e; %.0e with the slow running off (logs %.0f; %.0f); the limit asks "
                "a scale "
                "of %.0f eV, ours is %.1e; %.1e GeV; going by the bend it is %.1e; %.1e, %.1e; %.1e of gravity, and "
                "passes "
                "from %.2f nm; room asked %.0e; %.0e m" %
                (rows[0][1], rows[1][1], rows[0][2], rows[1][2], rows[0][3], rows[1][3], rows[0][8], rows[1][8], need,
                 rows[0][0] / 1e9, rows[1][0] / 1e9, rows[0][6], rows[1][6], rows[0][7], rows[1][7], lmin * 1e9, *room))


def L10():
    top = math.sqrt(2) * GLIM * MPL                                  # eV: heaviest carrier by the guess, at the limit
    low = {m: (m / MN) ** 2 for m in (NUMAX, NUSEEN)}
    el = (0.51099895e6 / MN) ** 2
    if mu("L10"):
        top /= 1e4
    ok = 300 < top < 420 and low[NUMAX] < over(GLIM) and el > over(GLIM)
    ok &= abs(over(math.sqrt(1 / 2) * NUMAX / MPL) / low[NUMAX] - 1) < 1e-6
    bend = [math.sqrt(2) * HBC / l for l in ELL]
    hand = 1.3e3
    new = GLIM * MPL
    pole = [2 * math.pi / GLIM ** 2 * HBC / l * 1.602177e-19 / C ** 2 for l in (HBC / new,)] # kg, core as asked
    ok &= hand > top
    put("limit on the count's light, against gravity", "%.1e" % over(GLIM), "", "READ in the record")
    put("least strength by the guess, lightest neutrino 0.45; 0.05 eV; 0", "%.1e; %.1e; 0" % (low[NUMAX], low[NUSEEN]),
        "of gravity", "computed")
    put("the same if the electron had to meet it", "%.1e" % el, "of gravity", "computed")
    put("heaviest carrier that meets it at the limit", "%.0f" % top, "eV", "computed")
    put("something new in this light at the latest at", "%.2f" % (HBC / new * 1e9), "nm", "computed")
    put("a pole of the count, core that wide", "%.0e" % pole[0], "kg", "estimate")
    put("by the bend, lightest neutrino at most", "%.0f; %.3f" % tuple(bend), "eV", "estimate")
    return ok, ("strength allowed by the guess from %.1e (0.45 eV), %.1e (0.05 eV) or nought (no weight) up to the "
                "limit "
                "%.1e; at the limit a carrier under %.0f eV is asked: neutrinos do, the electron would ask %.1e; the "
                "hand "
                "starts at 1,300 eV; something new from %.2f nm on; a pole of it weighs %.0e kg; by the bend the "
                "lightest "
                "neutrino is under %.0f; %.3f eV" % 
                (low[NUMAX], low[NUSEEN], over(GLIM), top, el, HBC / new * 1e9, pole[0],
                                                      *bend))


def L11():
    res = []
    for l in ELL:
        m5 = (MPL ** 2 * HBC / l) ** (1 / 3)
        star = 1e4 / (2 * math.pi * m5)                              # g^2 of all its waves up to 10 keV
        nova = 3e7 / (2 * math.pi * m5)                              # up to 30 MeV
        res.append((star / (5e-13) ** 2, nova / (2.5e-12) ** 2, math.sqrt(nova)))
    if mu("L11"):
        res = [(a * 1e-12, b, c) for a, b, c in res]
    ok = all(a > 1e7 and b > 1e9 and c < 5.7e-6 for a, b, c in res)  # inside the shut band of NEUTRON-866, n9
    # how fast must it thin?  strength ~ (l/r)^p beside gravity
    lim = ((2e7, 1.6e-13), (0.05, 1.4e-7), (39e-6, 4.0))
    ps = []
    for l in ELL:
        o = over((MPL ** 2 * HBC / l) ** (1 / 3) / MPL)
        ps.append([math.log(o / s) / math.log(d / l) for d, s in lim])
    ok &= ps[0][2] > 4 and ps[1][2] > 25
    put("a bulk light of strength one near us, however thin far off: over what stars allow", "%.0e; %.0e" %
        (res[0][0], res[1][0]), "times", "estimate")
    put("the same by small supernovae", "%.0e; %.0e" % (res[0][1], res[1][1]), "times", "estimate")
    return ok, ("stars would lose %.0e; %.0e times too much into it, small supernovae %.0e; %.0e; to pass the "
                "balances its "
                "pull would have to fall %.1f; %.0f powers faster than gravity's by 39 um" %
                (res[0][0], res[1][0], res[0][1], res[1][1], ps[0][2], ps[1][2]))


def L12():
    dens = 1.07e4 / 1.6605e-27 * 0.6                                 # neutrons a cubic metre in a heavy metal
    pf = (6 * math.pi ** 2 * dens / 3) ** (1 / 3) * HBC              # eV: three kinds, one hand each
    push = dens * pf / 4 * 1.602177e-19                              # Pa
    g = 5.0e-9 if not mu("L12") else 5.0e-3
    lam = math.pi / (g * pf) / math.sqrt(3) * HBC * math.sqrt(2)     # m, how deep the sea lets the lines in
    n1 = 0.5 / 1.6605e-27                                            # neutrons in a kilogram
    ghold = math.sqrt(pf * 4 * math.pi * 0.05 / (n1 * HBC))  # strength from which a kilogram, 5 cm, holds them
    ok = push > 1e14 and 1e-3 < lam < 1 and ghold > 1e-9
    # far out, at the limit: the thin sea of the old neutrinos
    n = 336e6 * HBC ** 3                                             # eV^3
    warm = (5.3e-4) ** 2 / (3 * NUSEEN)                              # eV, thirds of p^2/m
    deb = math.sqrt(warm / (GLIM ** 2 * n)) * HBC
    beat = GLIM * math.sqrt(n / NUSEEN) / 1.44e-33                   # its beats in one age of the sky
    ok &= 1e20 < deb < 1e23 and beat > 10
    put("push of the neutrinos that would hide a solid's neutrons", "%.0e" % push, "Pa (solids bear some 1e11, "
                                                                                   "recalled)", "estimate")
    put("strength from which a kilogram could hold them", "%.0e" % ghold, "", "estimate")
    put("distance beyond which our old neutrinos hide lumps, at the limit", "%.0e" % deb, "m", "estimate")
    return ok, ("to hide a solid's neutrons takes as many neutrinos, with %.0f eV of motion and %.0e Pa: they'd "
                "burst it; a "
                "kilogram could hold them only from a strength of %.0e on; at the limit's strength the old neutrinos "
                "hide "
                "lumps beyond %.0e m, with %.0f beats of time" % (pf, push, ghold, deb, beat))


BODY = {"O": (0.65, 16, 8), "C": (0.185, 12, 6), "H": (0.095, 1.008, 0), "N": (0.032, 14, 7), "Ca": (0.015, 40, 20),
        "P": (0.010, 31, 16), "K": (0.004, 39, 20), "S": (0.003, 32, 16)}


def L13():
    n = sum(70e3 * f / a * k * NA for f, a, k in BODY.values())
    atoms = {"O": 8, "C": 6, "H": 1, "N": 7}
    # what goes over has no matter in it: count nought, so from it alone no body: heavies less lights would have to be N
    readme = 0
    z = sum(70e3 * f / a * NA * (atoms.get(k, 0)) for k, (f, a, _) in BODY.items())
    ok = readme == 0 and n > 0 and z > n
    cap = math.sqrt(4.1e27 * 4 * math.pi) / GLIM                     # count at which its field alone would be all of E
    cost = n ** 2 * GLIM ** 2 / (4 * math.pi) / 4.1e27
    if mu("L13"):
        cap = n / 10
    ok &= cap > 1e9 * n and cost < 1e-20
    u = GLIM ** 2 / (4 * math.pi) * 1.8e51 * HBC / 6.371e6           # eV, a neutrino at the ground
    ok &= u < 1e-12
    put("neutrons in a body of 70 kg", "%.1e" % n, "", "computed")
    put("count the README's hole could hold", "%.0e" % cap, "", "estimate")
    put("a neutrino's hold on the Earth by this light, at the limit", "%.0e" % u, "eV", "computed")
    return ok, ("a body has %.1e neutrons, the README none: no matter, count nought; the hole could hold %.0e, a "
                "body's count "
                "would cost %.0e of E; a neutrino is held to the ground by %.0e eV at the limit" % (n, cap, cost, u))


def L14():
    pp = (1 / 137.036) / ((938.272e6 / MPL) ** 2 / (8 * math.pi))
    lane = (3e-4, over(3e-4) / over(GLIM))
    # two planes: count's pull on each other against their weight's, both evenly filled as our sky, seven parts in sixty
    share = over(GLIM) * 0.117 ** 2
    # one field broken at the bulk's scale: a proton's life, M^4/(alpha^2 m^5)
    life = []
    for l in ELL:
        m5 = (MPL ** 2 * HBC / l) ** (1 / 3)
        life.append(m5 ** 4 / ((1 / 40) ** 2 * (938.272e6) ** 5) * 6.582e-16 / YEAR)
    if mu("L14"):
        life[0] *= 1e30
    ok = 1.2e36 < pp < 1.3e36 and lane[1] > 1e40 and share < 1e-14 and max(life) < 2.4e34
    put("light between two protons, against gravity", "%.2e" % pp, "", "computed")
    put("lane of 775 asks a strength over the limit for a whole light by", "%.0e" % lane[1], "times", "computed")
    put("count's pull between two planes against their weight's, at most", "%.0e" % share, "", "estimate")
    put("a proton's life if one field for all is broken at the bulk's scale", "%.0e; %.0e" % tuple(life), "years",
        "estimate")
    return ok, ("two protons: light %.2e of gravity; the count at most %.1e; two planes' counts pull with %.0e of "
                "their "
                "weight; 775's lane asks %.0e times more than a whole light may have; protons in one field for all: "
                "%.0e; "
                "%.0e years, asked 2.4e34" % (pp, over(GLIM), share, lane[1], *life))


def L15():
    """depth as a chain: place i has room k[i] for lines along it, joints w between; long waves: p2 -> 0"""
    rng, ok = random.Random(15), True
    p2, vals = sp.symbols("p2", positive=True), []
    for far in (1, 1000):
        n = 5
        k = [sp.Integer(rng.randint(1, 4)) for _ in range(n)]
        k[-1] *= far                                                 # a layer far from us (place 0) with much more room
        m = sp.zeros(n, n)
        for i in range(n):
            m[i, i] += k[i] * p2
        for i in range(n - 1):
            w = rng.randint(1, 4)
            m[i, i] += w
            m[i + 1, i + 1] += w
            m[i, i + 1] -= w
            m[i + 1, i] -= w
        if mu("L15"):
            m[2, 2] += 1                                             # broken at one place
        inv = m.inv()
        got = {sp.limit(p2 * inv[i, j], p2, 0) for i in range(n) for j in range(n)}
        ok &= got == {sp.Rational(1, sum(k))}
        vals.append(sum(k))
    ok &= vals[1] > 100 * vals[0]
    put("strength^2 of a whole light on every plane", "1 / (all the room for its lines)", "", "exact")
    return ok, ("two depths of five planes: any source, any plane, far off one and the same strength, 1 over all the "
                "room "
                "(%s; %s)" % tuple(vals))


def ricci(g, x):
    n = len(x)
    gi = g.inv()
    gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    r = sp.zeros(n, n)
    for b in range(n):
        for c in range(b, n):
            v = sum(sp.diff(gam[a][b][c], x[a]) - sp.diff(gam[a][b][a], x[c]) for a in range(n))
            v += sum(gam[a][a][d] * gam[d][b][c] - gam[a][c][d] * gam[d][b][a] for a in range(n) for d in range(n))
            r[b, c] = r[c, b] = sp.simplify(v)
    return r


def L16():
    """bulk bent with l = 1: W = 1/z; light's wave A = a(u) x du; law R_ab = -4 g_ab + k (F_ac F_b^c - g_ab F^2/6)"""
    u, v, x, y, z = X = sp.symbols("u v x y z", positive=True)
    k, beta = sp.symbols("k beta")
    a = sp.Function("a")(u)
    f = sp.Function("f")(z)

    def left(h):
        g = sp.Matrix([[h, -1, 0, 0, 0], [-1, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]]) / z ** 2
        fs = sp.zeros(5, 5)
        fs[2, 0], fs[0, 2] = a, -a                                   # F = dA
        gi = g.inv()
        ff = sp.simplify(fs * gi * fs.T)
        sq = sp.simplify(sum(gi[i, j] * ff[i, j] for i in range(5) for j in range(5)))
        root = z ** -5
        flow = [sp.simplify(sum(sp.diff(root * (gi * fs * gi.T)[i, j], X[i]) for i in range(5))) for j in range(5)]
        return sp.simplify(ricci(g, X) + 4 * g), ff, sq, flow
    # (i) plain product: the ripple h may not know the depth.  Room f(z) for light's lines
    h0 = -beta * a ** 2 * (x ** 2 + y ** 2)
    e0, ff, sq, _ = left(h0)
    cond = sp.simplify(e0[0, 0] - k * f * ff[0, 0])                  # must vanish at every depth
    sol = sp.solve(cond, f)
    ok = sq == 0 and len(sol) == 1 and sp.simplify(sol[0] * z ** 2).diff(z) == 0        # f ~ W^2, and never f = 1
    # (ii) the ripple changes with depth, light an ordinary one, f = 1; plane at z = 1, the ripple's slope nought there
    c = -k / 2
    d = (2 * beta - c) / 4
    h1 = a ** 2 * (-beta * (x ** 2 + y ** 2) + c * z ** 4 * sp.log(z) + d * z ** 4 - beta * z ** 2)
    if mu("L16"):
        h1 += a ** 2 * z ** 3
    e1, ff, sq, flow = left(h1)
    rest = sp.simplify(e1 - k * ff)
    ok &= rest == sp.zeros(5, 5) and all(t == 0 for t in flow) and sp.simplify(sp.diff(h1, z).subs(z, 1)) == 0
    # (iii) how large, for bodies at rest: field's push over the bend, at the plane and as deep as one stands off
    size = []
    for l in ELL:
        for g, n, r in ((GLIM, 1.8e51, 6.371e6), (GLIM, 1.6e56, 6.96e8), (min(GLIM, HBC / l / MPL), 1.6e56, 6.96e8)):
            top = (g * n) ** 2 / (32 * math.pi ** 2 * MPL ** 2) * HBC ** 2 / (6 * math.log(r / l))      # m^2
            size.append((top * l * l / r ** 4, top / l ** 2))
    ok &= size[0][0] < 1e-50 and size[1][1] > 1 and size[3][1] < 1e-9
    put("push of the Earth's count on the bulk's shape, at the plane, at the limit", "%.0e; %.0e" %
        (size[0][0], size[3][0]), "of the bend", "estimate")
    put("the same as deep as we stand off", "%.0e; %.0e" % (size[0][1], size[3][1]), "of the bend", "estimate")
    put("the same under the Sun", "%.0e; %.1f" % (size[1][1], size[4][1]), "of the bend", "estimate")
    put("the same under the Sun if the strength goes by the bend", "%.0e; %.0e" % (size[2][1], size[5][1]), "of the "
                                                                                                            "bend",
        "estimate")
    return ok, ("plain product: light fits only if the room for its lines goes as the square of the clocks' pace, "
                "never if it "
                "is even; with a ripple that changes with depth an ordinary light's wave is an exact answer; push "
                "over bend at"
                " the plane %.0e; %.0e (Earth), as deep as one stands off %.0e; %.0e, under the Sun %.0e; %.1f, by "
                "the bend "
                "%.0e; %.0e" % (size[0][0], size[3][0], size[0][1], size[3][1], size[1][1], size[4][1], size[2][1],
                                size[5][1]))


def L17():
    rng, ok = random.Random(17), True
    p2 = sp.symbols("p2", positive=True)
    told = {}
    for case in ("whole, closed", "whole, endless", "broken here", "broken on the next plane", "broken far off"):
        n = 6
        m = sp.zeros(n, n)
        for i in range(n - 1):
            w = rng.randint(1, 4)
            m[i, i] += w
            m[i + 1, i + 1] += w
            m[i, i + 1] -= w
            m[i + 1, i] -= w
        spot = {"whole, closed": None, "whole, endless": n - 1, "broken here": 0, "broken on the next plane": 1,
                "broken far off": n - 1}[case]
        if spot is not None and not (mu("L17") and case == "broken far off"):
            m[spot, spot] += rng.randint(1, 5)                       # lines can leave the net here: taken up, or run out
        src = sp.zeros(n, 1)
        src[0] = 1                                                   # our sum, on our plane
        told[case] = sp.Matrix.hstack(m, src).rank() == m.rank()     # may our sum stand alone?
        inv = (m + p2 * sp.eye(n)).inv()
        told[case, "far"] = sp.limit(p2 * inv[0, 0], p2, 0) != 0     # does the far pull last?
    ok &= [told[c] for c in ("whole, closed", "whole, endless", "broken here", "broken on the next plane",
                             "broken far off")] == [False, True, True, True, True]
    ok &= told["whole, closed", "far"] and not told["broken on the next plane", "far"]
    # by steps of k, closed: our sum may stand alone if it is a multiple of k
    ok &= [s for s in range(-7, 8) if s % 3 == 0] == [-6, -3, 0, 3, 6]
    put("cases of five in which our sum needs a partner", 1, "whole and closed", "exact")
    return ok, ("our sum needs a partner in one case of five: whole and closed; not if the bulk is endless, nor if "
                "the light "
                "is broken here, on the next plane or far off; broken on the next plane it has no far pull here either")


CHECKS = [("L%d" % i, globals()["L%d" % i]) for i in range(1, 18)]
STATUS = dict(L1="exact", L2="exact", L3="exact", L4="exact", L5="exact", L6="exact; computed", L7="exact", L8="exact; "
              "estimate", L9="computed; estimate", L10="computed; estimate", L11="estimate", L12="estimate",
              L13="computed; estimate", L14="computed; estimate", L15="exact",
              L16="exact; estimate", L17="exact")


def run(show=True):
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        if show:
            print("[%s] %s (%s) %s" % ("ok" if ok else "FAIL", name, STATUS[name], text))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    hit = 0
    for name, f in CHECKS:
        MUT = name
        try:
            ok = f()[0]
        except Exception:                                            # a broken copy may also stop
            ok = False
        MUT = None
        hit += not ok
        print("mutant %s: %s" % (name, "caught" if not ok else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (hit, len(CHECKS)))
    return hit == len(CHECKS)


def tsv():
    OUT.clear()
    if not run(False):
        return False
    with open(os.path.join(HERE, "..", "COUNTLIGHT-884.tsv"), "w") as fh:
        fh.write("what\tvalue\tunit or against\tlabel\n")
        for r in OUT:
            fh.write("\t".join(str(x) for x in r) + "\n")
    print("rows: %d" % len(OUT))
    return True


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    sys.exit(0 if {"--selftest": run, "--mutants": mutants, "--tsv": tsv}[a[0]]() else 1)
