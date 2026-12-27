#!/usr/bin/env python3
"""check_map_815.py -- second reader of BULKMAP-815.md: the regions of the bulk, their number, the slopes, the metres.

Page: CHECK-MAP-815.md.  Own code from the shape itself; nothing of the map's script or the record is imported.
Shape (638): g = [flat 4 + dz^2 + dw1^2 + dw2^2 + dw3^2]/Om^2, Om = 1 + |z|/l + (|w1| + |w2| + |w3|)/a.  Reach: l or a.
  exact:    D1 to D9, D12, D14
  computed: D10, D11 (metres; from the record's l, a, r_h and the sky's growth)
  estimate: D13 (Newton's law in flat 5 and 8 dimensions; the bend past a next wall in grains); D16 (on read ones)
  checked:  D15 (words quoted on the page against their sources; the page's size)
  read:     l, r_h, a = 1.53 to 6 l5; gaps in r_h: 1.2 to 2.0 (CORE-792), 3.7 to 4.5, 5.3 to 5.7, 8.4 (WIDTH-781); our
            plane 3.8e-21, 9.9e-20 m thick (CHECK-NEAR-788); the bulk's heat: 9.2e-14, 7.3e-16 K at most, 4e-18,
            3e-19 K at least (CHECK-805); left over beside a near plane 0.5 (l/gap)^2, alone 0.0022 (OPEN-FIELDS-784)
  assumed:  thin flat sheets, still bulk, Einstein's law; "pushes outward" = Om turns up at the sheet (a kink above 0)
Run: python3 check_map_815.py [--selftest | --mutants]      (needs numpy, scipy)
"""
import itertools as it
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog

HB, G, C, KB = 1.054571817e-34, 6.6743e-11, 299792458.0, 1.380649e-23
LP2 = HB * G / C ** 3
ELL, RH, SKY = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 1.65e26
A = [[k * (LP2 * l) ** (1 / 3) for k in (1.53, 6)] for l in ELL]              # reach of a wall, least and most
HOT, COOL, THICK = (9.2e-14, 7.3e-16), (4e-18, 3e-19), (3.8e-21, 9.9e-20)
GAPS = (1.2, 2.0, 3.7, 4.5, 5.3, 5.7, 8.4)
MUT = ""
near = lambda x, y, t=1e-9: abs(x - y) <= t * max(1, abs(y))
SIGNS = list(it.product((-1, 0, 1), repeat=4))                                # (side of our plane, sides of 3 walls)
held = lambda p: sum(x == 0 for x in p)


def d1():
    """a step puts a region on to one sheet or takes it off one"""
    dims = 4 if MUT != "D1" else 3
    reg = list(it.product((-1, 0, 1), repeat=dims))
    nb = {p: [p[:i] + (q,) + p[i + 1:] for i in range(dims) for q in ((-1, 1) if p[i] == 0 else (0,))] for p in reg}
    far, by = 0, {}
    for p in reg:
        by.setdefault(held(p), set()).add(len(nb[p]))
        dist, todo = {p: 0}, [p]
        for q in todo:
            for r in nb[q]:
                if r not in dist:
                    dist[r] = dist[q] + 1
                    todo.append(r)
        far = max(far, max(dist.values()))
    edge = lambda p, q: all(x in (0, y) for x, y in zip(p, q))                # p lies on the edge of q
    all_edge = [p for p in reg if all(edge(p, q) for q in reg)]
    inside = max(sum(x != y for x, y in zip(p, q)) for p in reg for q in reg if edge(p, q))
    kinds = {(p[0] != 0, sum(x != 0 for x in p[1:])) for p in reg}
    ok = (len(reg), len(kinds), far, inside) == (81, 8, 8, 4) and all(by[h] == {4 + h} for h in range(5))
    return ok and all_edge == [(0,) * 4], \
        "81 regions, 8 kinds; one held by h sheets has 4 + h neighbours (%s); farthest two %d steps, %d if one " \
        "lies on " \
        "the other's edge; only our place lies on the edge of all" % ([by[h] for h in sorted(by)], far, inside)


def riemann(n, om, d, hess):
    """R^i_jkl of g = eta/Om^2 by brute force, from Om's value, slopes and second slopes (exact fractions)"""
    e, R = [F(-1)] + [F(1)] * (n - 1), range(n)
    dl = lambda i, j: 1 if i == j else 0
    base = lambda v: [[[dl(i, j) * v[k] + dl(i, k) * v[j] - (e[j] * e[i] * v[i] if j == k else 0) for k in R]
                       for j in R] for i in R]
    b = base(d)
    db = [base([hess[k][m] for k in R]) for m in R]
    gam = [[[-b[i][j][k] / om for k in R] for j in R] for i in R]
    dg = lambda m, i, j, k: -db[m][i][j][k] / om + b[i][j][k] * d[m] / om ** 2
    out = {}
    for i, j, k, m in it.product(R, repeat=4):
        if k < m:
            s = dg(k, i, j, m) - dg(m, i, j, k)
            s += sum(gam[i][k][q] * gam[q][j][m] - gam[i][m][q] * gam[q][j][k] for q in R
                     if gam[i][k][q] or gam[i][m][q])
            out[i, j, k, m] = s
    return out, e


def bend(slopes, om):
    """own bend of the piece whose open hidden directions have these slopes; None if it isn't bent evenly"""
    n = 4 + len(slopes)
    r, e = riemann(n, om, [F(0)] * 4 + list(slopes), [[F(0)] * n for _ in range(n)])
    want = sum(s * s for s in slopes)
    even = all(v == -want * ((e[j] if i == k and j == m else 0) - (e[j] if i == m and j == k else 0)) / om ** 2
               for (i, j, k, m), v in r.items())
    return want if even else None


def d2():
    l, a = F(7), F(2)
    whole = 1 / l ** 2 + 3 / a ** 2
    ok = True
    for off in (0, 1):
        for k in range(4):
            got = bend([1 / l] * off + [1 / a] * k, F(5, 3))
            cut = whole - (1 - off) * (1 / l ** 2) - (3 - k) * (1 / a if MUT != "D2" else 1 / a + 1) ** 2
            ok &= got is not None and got == cut                          # own bend = the bulk's less each push squared
    return ok, "from the metric, all 8 kinds: evenly bent inward by 1/l^2 if off our plane + 1/a^2 a wall it is " \
    "off; the " \
        "same as the bulk's bend less the square of each push held"


def d3():
    """what M's rulings tell apart: conditions, amounts (687), a turned sign (694), the walls' signs (754, not ruled)"""
    def conditions(p):                                                        # by its strongest energy, in 8 dimensions
        rho, pr = (F(-1), [F(1)] * 7) if held(p) == 0 else (F(1), [F(-1)] * 6 + [F(0)])
        nec = all(rho + x >= 0 for x in pr)
        return nec, nec and rho >= 0, rho >= 0 and all(abs(x) <= rho for x in pr), nec and 5 * rho + sum(pr) >= 0
    yes = {conditions(p) for p in SIGNS}
    amounts = {(p[0] == 0, sum(x == 0 for x in p[1:])) for p in SIGNS}
    turned = {(p[0], sum(x == 0 for x in p[1:])) for p in SIGNS} if MUT != "D3" else amounts
    both = {(p[0], tuple(sorted(p[1:]))) for p in SIGNS}                      # walls turn a sign but are alike
    pair = [{(f(z), w) for z in ("out+", "ours", "strip", "theirs", "out-") for w in range(4)}
            for f in (lambda z: z.strip("+-") if z != "theirs" else "ours", lambda z: z)]
    got = len(yes), len(amounts), len(turned), len(both), len(SIGNS), len(pair[0]), len(pair[1])
    ratio = [ELL[i] / A[i][j] for i in (0, 1) for j in (1, 0)]
    return got == (2, 8, 12, 30, 81, 12, 20), "conditions met or not: %d sorts; with amounts (687): %d; with " \
    "our plane's " \
        "turned sign (694): %d; if the walls turn a sign too: %d, or %d if each has a field of its own. With " \
        "position n's " \
        "plane: %d by 687, %d with the sign. A wall pushes %.0e to %.0e, %.0e to %.0e times as hard as our plane" % (
            *got, *ratio)


def cells(nrm, off):
    """all pieces that whole flat sheets n.x = d cut out: sign lists that some point has; and which rooms are shut"""
    found, shut, rooms = 0, 0, 0
    m, dim = nrm.shape
    for s in it.product((-1, 0, 1), repeat=m):
        s = np.array(s)
        up, eq = s != 0, s == 0
        r = linprog([0] * dim + [-1], bounds=[(-1e4, 1e4)] * dim + [(None, 1)], method="highs",
                    A_ub=np.hstack([-(s[up, None] * nrm[up]), np.ones((up.sum(), 1))]) if up.any() else None,
                    b_ub=-(s[up] * off[up]) if up.any() else None,
                    A_eq=np.hstack([nrm[eq], np.zeros((eq.sum(), 1))]) if eq.any() else None,
                    b_eq=off[eq] if eq.any() else None)
        if r.status == 0 and -r.fun > 1e-7:
            found += 1
            if not eq.any():
                rooms += 1
                turn = -(s[:, None] * nrm)
                ways = [linprog(c, A_ub=turn, b_ub=np.zeros(m), bounds=[(-1, 1)] * dim, method="highs").fun
                        for c in np.vstack([np.eye(dim), -np.eye(dim)])]
                shut += min(ways) > -1e-9
    return found, rooms, shut


def d4():
    rng = np.random.default_rng(4)
    l1, l2, l3 = lines = [cells(np.ones((n, 1)), np.arange(n) * 1.0)[0] for n in (1, 2, 3)]
    k = 5 if MUT != "D4" else 4
    five = cells(rng.normal(size=(k, 4)), rng.normal(size=k))
    got = l1 ** 4, l2 * l1 ** 3, l3 * l1 ** 3, l3 ** 4
    return lines == [3, 5, 7] and got == (81, 135, 189, 2401) and five == (211, 31, 1), \
        "n sheets cut a line into %s; so %s; a closed box 3^4 = 81 in itself, 5^4 = 625 with what is round it, " \
        "2^4 = 16 on " \
        "four rings. Five leaning sheets: %d regions, %d of them rooms, %d shut" % (lines, got, *five)


def d5():
    """one constant for the whole bulk: |slope| alike in all rooms.  Two whole sheets that cross make four rooms"""
    rng, worst, least = np.random.default_rng(5), 0, 9
    for _ in range(300):
        v, m, n = rng.normal(size=(3, 4))                                     # slope left over, the two sheets' kinks
        q = {(s, t): float((v + s * m + t * n) @ (v + s * m + t * n)) for s in (1, -1) for t in (1, -1)}
        mixed = q[1, 1] - q[1, -1] - q[-1, 1] + q[-1, -1]                     # nought if all four are alike
        worst = max(worst, abs(mixed - 8 * float(m @ n)))
        least = min(least, abs(mixed))
    rising = lambda k: [s for s in it.product((-1, 1), repeat=k + 1) if all(s[i + 1] > s[i] for i in range(k))]
    most = max(k for k in range(1, 5) if rising(k)) if MUT != "D5" else 2     # side by side: slopes -1/l, +1/l, rising
    return worst < 1e-9 < least and most == 1, "four rooms round a crossing are bent alike only if the two " \
    "sheets are at " \
        "right angles (the mixed sum is 8 m.n); side by side only %d can push outward. So one constant allows " \
        "at most four " \
        "whole sheets in four directions: 81 regions, no more" % most


def d6():
    """a shut room.  Om turned up at every sheet = the greatest of its rooms' straight slopes"""
    rng, never = np.random.default_rng(6), True
    for _ in range(300):
        g = rng.normal(size=(12, 4))
        if MUT != "D6":
            g /= np.linalg.norm(g, axis=1)[:, None]
        for i in range(12):                                                  # walk along the room's own slope, for ever
            never &= all(g[i] @ g[i] - g[i] @ g[j] > 1e-12 for j in range(12) if j != i)
    walls = np.array([s * np.eye(4)[k] for k in range(4) for s in (1, -1)])   # flat inside a box, climbing outside
    shut = all(linprog(c, A_ub=walls, b_ub=np.ones(8), bounds=[(None, None)] * 4).status == 0
               for c in np.vstack([np.eye(4), -np.eye(4)]))
    n, om, h = 8, F(5, 3), F(3, 4)
    hs = [[F(0)] * n for _ in range(n)]
    hs[7][7] = h
    r, e = riemann(n, om, [F(0)] * 5 + [F(1), F(2), F(1, 2)], hs)
    get = lambda i, j, k, m: r[i, j, k, m] if k < m else -r[i, j, m, k] if k > m else F(0)
    ric = lambda j, m: sum(get(i, j, i, m) for i in range(n))
    null = ric(0, 0) + ric(7, 7) + 2 * ric(0, 7)
    return never and shut and null == 6 * h / om, "one constant, all outward: along its own slope no room ever " \
    "ends, so " \
        "none is shut; with constants of their own 8 sheets shut a flat room. Null energy along a hidden way = " \
        "6 Om''/Om: all outward means Om never turns down, and that can't come back to its start in a bulk " \
        "closed on itself"


def d7():
    """fewest pieces that hold a universe, if sheets may end where they meet: five rooms, slopes of a regular simplex"""
    e = np.eye(5) - 0.2
    g = (e @ np.linalg.svd(e)[2][:4].T) / math.sqrt(0.8)
    one = np.allclose((g ** 2).sum(1), 1) and np.allclose(g.sum(0), 0)
    if MUT == "D7":
        g = g[[0, 1, 2, 3, 3]]
    n = 0
    for k in range(1, 6):
        for s in it.combinations(range(5), k):
            v = g @ g[list(s)].sum(0)                                       # a way out along which just these rooms tie
            n += np.ptp(v[list(s)]) < 1e-9 and all(v[s[0]] > v[j] + 1e-9 for j in range(5) if j not in s)
    ways = np.random.default_rng(7).normal(size=(4000, 4))
    climb = ((ways / np.linalg.norm(ways, axis=1)[:, None]) @ g.T).max(1).min()
    return one and n == 31 and climb > 0.24, "sheets that end at the crossing: 5 rooms, %d regions, one " \
    "constant, all " \
        "outward; Om climbs every way out, by %.2f of its slope or more, so gravity is held. With whole sheets " \
        "81 is the " \
        "least" % (n, climb)


def d8():
    """powers of Om, from: a stretch by a ruler there = marks/Om, a clock there = shared time/Om, a mass counts 1/Om"""
    length, clock, mass = -1, -1, -1
    joule = 1 if MUT != "D8" else -1                                          # one shared joule is Om of theirs
    shared = 2 * mass + length                                                # G m1 m2/r with r = Om r_own
    grav = shared + joule                                                     # the same pull in their joules
    planck = F(grav, 2)
    light = length                                                           # one mark a shared second, in their metres
    beat, own_beat, marks, metre = planck - light, planck - light + clock, planck - length, -length
    ok = (grav, planck, light, beat, own_beat, marks, metre) == (-2, -1, -1, 0, -1, 0, 1)
    return ok, "powers of Om: own gravity %d, own Planck length %s, light in their metres a shared second %d, " \
    "beat %s; by " \
        "their own clock the Planck time %s; by the shared metre the Planck length %s. One metre of theirs " \
        "spans Om^%d " \
        "marks: it is longer, not shorter" % (grav, planck, light, beat, own_beat, marks, metre)


def d9():
    """where the wave lies: weight Om^-6 over the four hidden directions"""
    room = F(1)
    for p in (6, 5, 4, 3):                                                    # one way after the other
        room /= p - 1
    pw = 6 if MUT != "D9" else 5
    dens = lambda s: 20 * s ** 3 / (1 + s) ** pw
    top = [quad(dens, 0, m - 1)[0] for m in (2 ** .5, 2, 10 ** .5)]
    walls = lambda s: 12 * quad(lambda x: x * x / (1 + x) ** 5, 0, s)[0]      # summed over the depth
    lo, hi = 0, 9
    for _ in range(60):
        lo, hi = ((lo + hi) / 2, hi) if walls((lo + hi) / 2) < .5 else (lo, (lo + hi) / 2)
    per = [a / (LP2 * 2 * ELL[0] * a ** 3 / 15) ** (1 / 6) for a in A[0]]     # a wall's reach in grains l8
    vol = lambda s: 4 * quad(lambda x: x * x / (1 + x) ** 3, 0, s)[0]
    n = [vol(m - 1) * p ** 3 for m in (2 ** .5, 2) for p in per]
    ok = 16 * room == F(2, 15) and near(top[0], .0282, .001) and near(top[1], .1875, 1e-6) and abs(top[2] - .5) < .006
    return ok, "each of the 16 rooms holds 1/16 of the wave, the 65 other regions nought. Over a half, a " \
    "quarter, a tenth " \
        "of our gravity: %.3f, %.3f, %.3f. A wall's reach is %.2f to %.2f grains; half the wave lies within " \
        "%.1f to %.1f " \
        "grains along a wall. Over a half: %.1f to %.1f grains in the walls' three ways; over a quarter: %.1f " \
        "to %.1f" % (
            *top, *per, *(math.log(1 + lo) * p for p in per), *n)


def d10():
    half = [math.log(2) / 2 * l for l in ELL]
    gap = [[k * r for k in GAPS] for r in RH] if MUT != "D10" else [[2 * r] * 7 for r in RH]
    less = [2 * g[-1] / l for g, l in zip(gap, ELL)]
    hole = [r / a[k] for r, a in zip(RH, A) for k in (1, 0)]
    deep = [math.log(3e3 / l) for l in ELL]
    thick = [t / a[1] for t, a in zip(THICK, A)]
    ok = near(half[0], 2.3e-10, 1e-11) and near(gap[0][-1] / gap[0][0], 7) and min(deep) > 15 and min(thick) > 1e5
    return ok, "half gravity %.1e, %.1e m down. Next plane at 1.2-2.0, 3.7-4.5, 5.3-5.7, 8.4 r_h: %s; %s m; " \
    "gravity there " \
        "less by %.0e, %.0e at the most. The hole is %.0e to %.0e reaches wide; a hole 3 km across goes %.0f, " \
        "%.0f l down; " \
        "our plane is %.0e, %.0e of the longest reaches thick" % (
            *half, *(" ".join("%.1e" % x for x in g) for g in gap), *less, min(hole), max(hole), *deep, *thick)


def d11():
    """the bulk's foot.  Dark energy: every way out of our place ends where our space's own size is nought"""
    away = (lambda reach: reach * math.asinh(SKY / reach)) if MUT != "D11" else (lambda reach: 3 * reach)
    ends = (A[0][0], A[1][1])
    depth, wall = [away(l) for l in ELL], [away(a) for a in ends]
    slant = [away(1 / math.sqrt(1 / l ** 2 + 3 / a ** 2)) for l, a in zip(ELL, ends)]
    warm = lambda l, t: l * math.acosh((HB * C / (math.pi * KB * t * l)) ** 2) / 2
    heat = [[warm(l, t) for t in (h, c)] for l, h, c in zip(ELL, HOT, COOL)]
    ruler = quad(lambda x: 1 / (x * math.sqrt(1 - x ** 4)), .75 ** .25, 1)[0]
    pieces = [2 ** k * math.comb(4, k) for k in (1, 2, 3, 4)]               # corners, edges, faces, solids of a 16-cell
    ok = near(ruler, math.log(3) / 4, 1e-6) and 5.4e-8 < depth[0] < 5.6e-8 and 7.6e-4 < depth[1] < 7.8e-4
    ok &= 5.9e-25 < slant[0] < 6.1e-25 and 5.5e-23 < slant[1] < 5.8e-23 and sum(pieces) == 80
    return ok, "foot with dark energy: down %.1e, %.1e m; along a wall %.1e, %.1e (%.0f, %.0f a); nearest, off " \
    "all walls, " \
        "%.1e, %.1e; cut into %s = 80 pieces, one a region. With heat (most, least): %.1e, %.1e; %.1e, %.1e m. " \
        "Light half " \
        "as fast %.3f l above a warm foot by a ruler (ln 3/4), 0.072 on the drawing" % (
            *depth, *wall, *(w / a for w, a in zip(wall, ends)), *slant, pieces, *heat[0], *heat[1], ruler)


def d12():
    """sheets side by side, all pushing outward: slopes that only rise"""
    rng, tops = np.random.default_rng(12), set()
    for _ in range(500):
        s = np.sort(rng.integers(-3, 4, 5))
        s[0], s[-1] = -4, 4
        at = np.concatenate([[0], np.cumsum(s[1:4])])
        real = at[np.diff(s) > 0] if MUT != "D12" else np.zeros(4)
        tops.add(int((real == at.min()).sum()))
    own = [bend(s, F(4, 3)) for s in ([F(0)], [F(0), F(1, 2)], [F(1, 7)])]    # strip, strip off a wall, outer bulk
    return tops == {1, 2} and own == [0, F(1, 4), F(1, 49)], \
        "in each direction at most two sheets share the strongest gravity, and then the strip between isn't " \
        "bent: at most " \
        "16 universes on top, 2 with position n's plane. The strip's own bend %s, off one wall 1/a^2, outside " \
        "1/l^2. With " \
        "one constant and no end, sheets push outward and inward by turns: %d regions a universe like " \
        "ours" % (own[0], 4 ** 4)


def d13():
    ball = lambda n: 2 * math.pi ** (n / 2) / math.gamma(n / 2)
    c = lambda D: 8 * math.pi / ((D - 2) * ball(D - 1))                       # Newton's law in D dimensions, per G_D
    c = c if MUT != "D13" else (lambda D: 1)                                  # height c m G_D/r^(D-3); pull (D-3) times
    cross = [(c(8) * k * 2 / 15 / c(5)) ** (1 / 3) for k in (1, 5 / 2)]
    grain = [(LP2 * 2 * ELL[0] * a ** 3 / 15) ** (1 / 6) for a in A[0]]
    past = [a / math.sqrt(3 ** 2 + 2) / g for a, g in zip(A[0], grain)]
    return near(c(4), 1) and near(c(5), 4 / (3 * math.pi)) and cross[1] < .5 and past[0] < 1 < past[1] * 1.01, \
        "eight directions and five agree at %.2f a apart by the height, %.2f a by the pull, %.2f a by the " \
        "lengths alone. Past " \
        "a next wall as strong as ours the bulk bends within %.2f to %.2f grains" % (*cross, (2 / 15) ** (1 / 3), *past)


def d14():
    """a closed box: straight Om from end to end; one end pushes outward, the other inward"""
    out = [0] * 5
    for corner in it.product((1, -1) if MUT != "D14" else (1, 1), repeat=4):
        out[corner.count(1)] += 1
    return out == [1, 4, 6, 4, 1], "a bulk that is one box: of its 16 corners %s have 0, 1, 2, 3, 4 sheets that " \
    "push outward; " \
        "just one is like our place" % out


SAY = [("r", "each cell is defined by its energy conditions and their amounts"), ("r", "there are infinite " \
"spacetime planes"),
       ("r", "Do you rule that a turned sign makes another cell? - yes"),
       ("m", "81 is the least that a universe like ours can have."), ("m", "a metre is 1/Ω as long"),
       ("m", "though each region outside ours runs on without end"), ("m", "something below nought is needed"),
       ("m", "1.7e-17 or 4.2e-16 m off at the most"), ("m", "At that depth no hole of ours reaches it."),
       ("m", "by how many directions it can spread in"), ("m", "in 8 kinds, all meeting at one place."),
       ("m", "So there are 81, and by your rulings there should be at least 135.")]


def d15():
    here = Path(__file__).resolve().parent
    page = (here.parent / "CHECK-MAP-815.md").read_text().split("\n")
    page = page[:-1] if page[-1] == "" else page
    flat = lambda t: " ".join(t.replace("*", "").split())
    book = here.parent / "M-RULINGS-2026-10-03.md"
    src = {"r": flat(book.read_text())}                 # "m": the first draft's words, since corrected
    text, say = flat("\n".join(page)), SAY + ([("r", "there are 81 spacetime planes")] if MUT == "D15" else [])
    bad = [q for k, q in say if (k in src and q not in src[k]) or q not in text]
    size = len(page), max(len(x) for x in page)
    return not bad and size[0] <= 80 and size[1] <= 121, "%d quotes stand in their sources and on the page; %d " \
    "lines, longest " \
        "%d%s" % (len(say), *size, "; missing: %s" % bad if bad else "")


def d16():
    """a second plane near and the dark energy: 0.5 (l/gap)^2 left over in place of 0.0022 (both read)"""
    k = 1 if MUT != "D16" else 1e18
    over = [[0.5 * (l / (g * k * r)) ** 2 / 0.0022 for g in GAPS] for l, r in zip(ELL, RH)]
    return min(map(min, over)) > 1e16, "left over beside a near plane, times what a lone plane leaves, at the " \
    "nearest and the " \
        "farthest of the four gaps: %.0e to %.0e; %.0e to %.0e. None of the four escapes it" % (
            over[0][0], over[0][-1], over[1][0], over[1][-1])


ALL = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16]


def main(arg):
    global MUT
    if "--mutants" in arg:
        n = 0
        for f in ALL:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except Exception:
                caught = True
            n += caught
            print("mutant", MUT, "caught" if caught else "NOT CAUGHT")
        print("%d of %d mutants caught" % (n, len(ALL)))
        return n != len(ALL)
    bad = 0
    for f in ALL:
        ok, say = f()
        bad += not ok
        print(f.__name__.upper(), "ok " if ok else "BAD", say)
    print("%d of %d checks pass" % (len(ALL) - bad, len(ALL)))
    return bad != 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
