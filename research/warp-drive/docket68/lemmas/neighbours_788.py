#!/usr/bin/env python3
"""neighbours_788.py -- item 788: which universes sit next to us, and how many (with 789 and 790).

Page: NEIGHBOURS-788.md.  Own code; nothing of the record is imported.  Units c = 1 inside a check unless said.
Pairs: smallest and largest l.  A = r_h, the throat's radius; a = how far a wall reaches (1.53 to 6 l5).
  exact:    K1 rooms round our place; K3 a still grid of walls in 8D, every push outward, constants that step; K4 one
            step in place is one step in one push; K5 half our gravity along a wall; K6 light's and gravity's shares
            along the walls; K9 the skin's price; K10 what a still whole fixes; K12 what can be shared at most
  computed: K2 how many places can lie nearest (counts, and an own upper bound); K8 the neck's shakes
  estimate: K7 the draw and the hole if the bulk is wide along the walls; K11 how sharp a gap is; K13 what the sky
            allows; K14 planes that lean
  checked:  K15 M's words quoted on the page, against the rulings; the page's size
  read:     l, r_h (the record); 5.4, one quarter, 7.1 TeV (BULK-635); 0.64 (LACK-769 4); gap 3.71 to 8.4 throats, bill
            10.98 (1 + 3 b^2) push a^3 = 5.7e-8 / 8.8e-11 E at b = 1 (CHECK-769); edge 1.24 (CHECK-GAP-769)
  recalled: 24 in four directions is proved (seen in a search's extract); no new charge lighter than 100 GeV.
  assumed:  thin walls at right angles, Einstein's law, no quantum terms, each wall a constant of its own (729).
CLOSED and not touched: how a share is found, sorted, told apart or read; what picks a partner from one side.
Run: python3 neighbours_788.py [--selftest | --mutants]
"""
import itertools
import math
import os
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import linprog
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
MUT = os.environ.get("NEXT_MUT", "")
PI, HB, C, G = math.pi, 1.054571817e-34, 2.99792458e8, 6.67430e-11
ELL, A = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
L5 = tuple((G * HB * v / C ** 3) ** (1 / 3) for v in ELL)
REACH = (1.53 * L5[0], 6 * L5[1])                                       # the least and the greatest reach of a wall
HERE = Path(__file__).resolve().parent


def pair(f, s="%.1e"):
    return " / ".join(s % f(i) for i in (0, 1))


def k1():
    """rooms round our place: one sign for each of our plane and three walls"""
    n = 4 if MUT != "k1" else 3
    rooms = list(itertools.product((1, -1), repeat=n))
    by = [sum(1 for r in rooms if r.count(-1) == k) for k in range(n + 1)]
    mirror = sum(1 for r in rooms if math.prod(r) < 0)                       # odd: no plain turn brings it back
    walls3 = [math.comb(3, k) for k in range(4)]
    return by == [1, 4, 6, 4, 1] and mirror == 8 and walls3 == [1, 3, 3, 1], \
        "16 rooms meet at our place; from any one of them the others lie across 1, 2, 3, 4 walls: %s. By the three " \
        "walls alone: %s. An odd number of turned sides, a true mirror image: %d; an even one is a plain turn" % (
            by[1:], walls3[1:], mirror)


def lattice(basis):
    b = np.array(basis)
    v = np.array([np.array(c) @ b for c in itertools.product(range(-2, 3), repeat=len(b)) if any(c)])
    q = (v ** 2).sum(1)
    return int((abs(q - q.min()) < 1e-9).sum())


def bound(n, deg=16):
    """Delsarte's upper bound on how many like balls touch one, by linear programming"""
    t = np.linspace(-1, 0.5 if MUT != "k2" else 0.7, 2500)

    def geg(x):
        g = [np.ones_like(x), x * 1.0]
        for k in range(1, deg):
            g.append(((2 * k + n - 2) * x * g[k] - k * g[k - 1]) / (k + n - 2))
        return np.array(g[1:])
    r = linprog(np.ones(deg), A_ub=geg(t).T, b_ub=-np.ones(len(t)), bounds=[(0, None)] * deg, method="highs")
    return 1 + r.fun


def k2():
    dn = {1: [[1]], 2: [[1, 0], [0.5, math.sqrt(3) / 2]], 3: [[1, 1, 0], [1, -1, 0], [0, 1, -1]],
          4: [[1, 1, 0, 0], [1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]]}
    best = [lattice(dn[k]) for k in dn]
    square = [lattice(np.eye(k)) for k in dn]
    room = [3 ** k - 1 for k in dn]
    up = [bound(k) for k in (2, 3, 4)]
    ok = best == [2, 6, 12, 24] and square == [2, 4, 6, 8] and abs(up[2] - 25.56) < 0.05 and up[0] < 6.05
    return ok, "nearest places in 1 to 4 directions: %s if walls may lean, %s at right angles; %s share a room with " \
        "ours. Own upper bounds in 2, 3, 4 directions: %.2f, %.2f, %.2f" % (best, square, room, *up)


def ricci(slope, om, n=8):
    """Ricci tensor of eta/Omega^2 where Omega is linear (slopes given, value om): brute force, in fractions"""
    e = [F(-1)] + [F(1)] * (n - 1)
    d = list(slope)
    dl = lambda i, j: 1 if i == j else 0

    def gam(i, j, k):                                              # Gamma^i_jk times Omega: constant in space
        return -(dl(i, j) * d[k] + dl(i, k) * d[j]) + (e[j] / e[i] * d[i] if j == k else 0)
    g = [[[gam(i, j, k) for k in range(n)] for j in range(n)] for i in range(n)]
    ric = [[F(0)] * n for _ in range(n)]
    for j in range(n):
        for k in range(n):
            s = F(0)
            for i in range(n):
                s += -g[i][j][k] * d[i] + g[i][j][i] * d[k]                       # d(1/Omega) = -slope/Omega^2
                for m in range(n):
                    s += g[i][i][m] * g[m][j][k] - g[i][k][m] * g[m][j][i]
            ric[j][k] = s / om ** 2
    return ric, e


def k3():
    """a grid: in each outside direction the slope climbs at every wall.  Each room is empty bulk of its own constant"""
    rng, ok, tops, trial = np.random.default_rng(3), True, 0, 400
    for _ in range(6):
        s = [F(int(rng.integers(-9, 10)), int(rng.integers(1, 9))) for _ in range(4)]
        om = F(int(rng.integers(3, 30)), 7)
        ric, e = ricci([F(0)] * 4 + s, om)
        k = -7 * sum(v * v for v in s) if MUT != "k3" else -7 * sum(s) ** 2
        ok &= all(ric[i][j] == (k * e[i] / om ** 2 if i == j else 0) for i in range(8) for j in range(8))
    for _ in range(trial):                                                 # every push outward: one strongest place
        om = np.zeros([4] * 4)
        for i in range(4):
            sl = np.sort(rng.uniform(-1, 1, 5))
            sl[0], sl[-1] = -1, 1
            f = np.concatenate([[0], np.cumsum(sl[1:4] * rng.uniform(0.1, 2, 3))])
            om = om + f.reshape([4 if j == i else 1 for j in range(4)])
        tops += int((om < om.min() + 1e-12).sum() == 1)
    return ok and tops == trial, "every room of the grid is empty bulk, constant -7 x (sum of its four slopes " \
        "squared), exactly; a wall's push is 6 x its step in slope/(8 pi G8), the same all along it. With every push " \
        "outward %d of %d grids have one place of strongest gravity" % (tops, trial)


def k4():
    """a universe is a crossing, one wall from each direction: its four pushes.  A step in place, a step in one push"""
    push = [[10 * i + j for j in range(3)] for i in range(4)]
    here = (1, 1, 1, 1)
    diff = {}
    for x in itertools.product(range(3), repeat=4):
        if x != here:
            place = sum(abs(p - q) for p, q in zip(x, here))
            val = sum(push[i][x[i]] != push[i][here[i]] for i in range(4 if MUT != "k4" else 3))
            diff[place, val] = diff.get((place, val), 0) + 1
    return diff == {(1, 1): 8, (2, 2): 24, (3, 3): 32, (4, 4): 16}, \
        "of the 80 crossings that share a room with ours 8, 24, 32, 16 differ in 1, 2, 3, 4 of the four pushes, " \
        "and as many steps lie between"


def k5():
    """785, 691: a place whose gravity is half of ours, one step along a wall: Omega = sqrt 2"""
    om = math.sqrt(2) if MUT != "k5" else 2
    step = [math.log(om) * v for v in REACH]
    l8 = [(2 / 15 * (v / w) ** 3) ** (1 / 6) * w for v, w in zip(REACH, L5)]           # G8 = G5 (2/15) a^3
    gap = [3.71 * v for v in A]
    side = [math.hypot(g, s) / g - 1 for g, s in zip(gap, step)]
    s, r = om - 1, []
    for jump in (0.0, 0.1, 1.0):                         # a wall there with 0.1 or 1 of ours; what it does to the share
        def w(x):
            return 1 + (abs(x) if x < s else s + (1 + 2 * jump) * (x - s))
        r.append(sum(quad(lambda x: w(x) ** -4 / 5, *q)[0] for q in ((-np.inf, 0), (0, s), (s, np.inf))))
    ok = abs(om ** -2 - 0.5) < 1e-12 and 2e-27 < step[0] < 4e-27 and max(side) < 1e-15 and r[2] > 0.8 * r[0]
    return ok, "strength %.2f at %.2f of the wall's reach, %s m, %s of the least length l8; beside a gap of %s m " \
        "that is nothing. One amount reads %.2f times as much there, a mouth %.2f times as wide. A wall of 0.1 or 1 " \
        "of ours there takes %.1f, %.0f in 100 of gravity's share" % (
            om ** -2, math.log(om), pair(lambda i: step[i]), pair(lambda i: step[i] / l8[i], "%.1f"),
            pair(lambda i: gap[i]), om, 1 / om, *(100 * (1 - v / r[0]) for v in r[1:]))


def k6():
    """light along the walls: share Omega^-4 if our plane thins as 1/Omega, Omega^-3 if it keeps its own thickness"""
    p = 4 if MUT != "k6" else 3.5
    held = lambda q, top: 4 * quad(lambda s: s * s * (1 + s) ** -q, 0, top, limit=400)[0]
    lig, gra, s = held(p, np.inf), held(6, np.inf), math.sqrt(2) - 1
    out = 1 - held(4, s) / (4 / 3)
    kept = [held(3, 10.0 ** k) / math.log(10) for k in (4, 5)]                             # 4 ln(top): no end to it
    return abs(lig - 4 / 3) < 1e-6 and abs(gra - 2 / 15) < 1e-9 and abs(out - 0.975) < 1e-3 and \
        abs(kept[1] - kept[0] - 4) < 1e-2, \
        "if our plane thins along the walls light's share is %.4f a^3 (gravity's %.4f), %.1f in 100 of it farther out " \
        "than the place of half gravity; if it keeps its thickness the share grows by 4 a^3 an e-fold, without end. " \
        "Either way the even wave has one value all along: a charge there has the charge it has here" % (
            lig, gra, 100 * out)


def k7():
    """k directions along the walls opened to a width L (no bend): Newton's draw in 5 + k dimensions, and a hole"""
    area = lambda d: 2 * PI ** (d / 2) / math.gamma(d / 2)                               # a unit sphere in d directions
    f = lambda n: (n - 3) * 8 * PI / ((n - 2) * area(n - 1))                             # F = f G m m'/D^(n-2)
    c = [f(5 + k) / f(5) for k in range(4)]
    hole = [(16 * PI * 1.0 * 4 ** k * 3 * PI / 8 / ((3 + k) * area(4 + k))) ** (1 / (2 + k)) for k in range(4)]
    tail = [3 * (v / (3.71 * w)) ** 2 for v, w in zip(REACH, A)]                         # TENSION-759's next term
    if MUT == "k7":
        c[1] = 1
    return abs(f(5) - 8 / (3 * PI)) < 1e-12 and abs(c[1] - 27 / 32) < 1e-12 and abs(hole[0] - 1) < 1e-12, \
        "the draw against E1 E2 a^2/(E D^3): x %.2f L/D, x %.2f (L/D)^2, x %.2f (L/D)^3, so as D^-4, D^-5, D^-6; the " \
        "README's hole %.2f, %.2f, %.2f times as wide if L is 4 of its own. In the shape of 638 the next term is %s" % (
            c[1], c[2], c[3], *hole[1:], pair(lambda i: tail[i]))


def k8():
    """the bare neck's round shakes: in its own depth it runs off; in any further flat direction nothing grows"""
    n, S = 6000, 60.0
    s = (np.arange(n) + 0.5) * S / n
    h = S / n
    r = np.empty(n)
    x, y = 1 + 1e-12, 0.0                                                # dr/ds = sqrt(1 - 1/r^4), started off by hand
    for i in range(n):                                                                          # r'' = 2/r^5
        for _ in range(4):
            q = h / 4 * (0.5 if i == 0 else 1)
            ym = y + q / 2 * 2 / x ** 5
            x += q * ym
            y = ym + q / 2 * 2 / x ** 5
        r[i] = x
    mid = np.append((r[:-1] + r[1:]) / 2, r[-1])                                     # the even shakes; phi' = 0 at s = 0
    main = np.empty(n)
    main[0] = mid[0] ** 2 / r[0] ** 2
    main[1:] = (mid[:-1] ** 2 + mid[1:] ** 2) / r[1:] ** 2
    off = -mid[:-1] ** 2 / (r[:-1] * r[1:]) / h ** 2
    pull = 6 / r ** 6
    low = eigh_tridiagonal(main / h ** 2 - pull, off, select="i", select_range=(0, 0))[0][0]
    more = eigh_tridiagonal(main / h ** 2 - (pull if MUT == "k8" else 0), off, select="i", select_range=(0, 0))[0][0]
    return abs(1 / math.sqrt(-low) - 0.876) < 0.01 and more > 0, \
        "in its own depth e-fold in %.3f clocks (the record: 0.875 to 0.876); in a further direction the slowest " \
        "shake has rate^2 = +%.0e: none grows" % (1 / math.sqrt(-low), more)


def k9():
    """unlike pushes p and 1 - p: a skin of half the difference across the hole (FIELD-742), against the neck's bill"""
    out = []
    for q in (0.5, 0.31, 0.20):                                                    # their push over ours
        d = (1 - q) / (1 + q)                                                     # pushes 1 + d and 1 - d in half pushes
        skin = (1 + d - (1 - d)) / 2 * (4 * PI / 3 if MUT != "k9" else 40)
        out.append((q, d, skin / (10.98 * 4), d / (2 * 1.24)))
    ok = all(v[2] < 0.1 and v[3] < 0.5 for v in out)
    return ok, "their push %s of ours: skin %s of the bill at b = 1, %s E at the most; it draws the waist in with " \
        "%s of what a neck was seen to bear" % (
            ", ".join("%.2f" % v[0] for v in out), ", ".join("%.3f" % v[2] for v in out),
            pair(lambda i: max(v[2] for v in out) * (5.7e-8, 8.8e-11)[i]), ", ".join("%.2f" % v[3] for v in out))


def k10():
    """a still whole of K arrangements, each with a clock and something that moves"""
    K, m = 5, 4
    lev = np.arange(m) * 1.0
    hc, hm = np.diag(-lev), np.diag(lev)
    one = np.eye(m)
    inner = np.kron(hc, one) + np.kron(one, hm)
    mix = lambda t: t * (K * np.eye(K) - np.ones((K, K)))
    if MUT == "k10":
        inner = inner + 0.3 * np.eye(m * m)
    free = np.linalg.eigvalsh(np.kron(np.eye(K), inner))
    still = int((abs(free) < 1e-9).sum())
    rng = np.random.default_rng(1)
    bell = np.zeros(m * m)
    bell[[i * m + i for i in range(m)]] = 1 / math.sqrt(m)
    share = rng.normal(size=K)
    share /= np.linalg.norm(share)
    w = np.kron(share, bell)
    left = np.linalg.norm(np.kron(np.eye(K), inner) @ w)
    e, v = np.linalg.eigh(mix(0.01))
    even = v[:, 0] ** 2
    return still == K * m and left < 1e-9 and abs(even - 1 / K).max() < 1e-9, \
        "arrangements that can't pass into one another: %d still states, and any shares do (tried: %s). If they can, " \
        "with a rate t, the still one has 1/%d each, the next lies %d t up" % (
            still, ", ".join("%.2f" % v for v in share ** 2), K, round((e[1] - e[0]) / 0.01))


def k11():
    """how far the gap trembles in a patch as wide as the throat, and in all our sky; one near enough by chance"""
    s = [3 * C ** 4 / (8 * PI * G * v ** 2) for v in ELL]                                                # a half push
    patch = [math.sqrt(HB * C / (s[i] * A[i] ** (4 if MUT != "k11" else 3))) for i in (0, 1)]
    sky = [math.sqrt(HB * 4.35e17 / (s[i] * 4 * PI / 3 * (4.4e26) ** 3 / C ** 2)) for i in (0, 1)]
    many = [ELL[i] / (8.4 * A[i]) for i in (0, 1)]
    want = [math.sqrt(HB * C / (s[i] * A[i] ** 3)) / math.sqrt(A[i]) for i in (0, 1)]        # sqrt(quantum/patch's E)
    ok = all(abs(patch[i] / want[i] - 1) < 1e-9 for i in (0, 1)) and max(patch) < 2e-8 and max(sky) < 1e-40
    return ok, \
        "a patch's gap is sharp to %s of the throat; the whole plane's place spreads by %s m in the sky's age; one " \
        "would lie within 8.4 throats by chance if there were %s of them within l" % (
            pair(lambda i: patch[i]), pair(lambda i: sky[i], "%.0e"), pair(lambda i: many[i], "%.0e"))


def tangle(rho):
    y = np.array([[0, -1j], [1j, 0]])
    f = np.kron(y, y)
    v = np.sort(np.sqrt(np.abs(np.linalg.eigvals(rho @ f @ rho.conj() @ f).real)))[::-1]
    return max(0.0, v[0] - v[1:].sum()) ** 2


def k12():
    """how much one bit can share with K others at once: the shares add up to 1 at the most (tried on random wholes)"""
    rng, worst = np.random.default_rng(12), 0
    for K in (2, 3, 4):
        for _ in range(60):
            z = rng.normal(size=2 ** (K + 1)) + 1j * rng.normal(size=2 ** (K + 1))
            z *= np.array([rng.uniform(0.2, 1) ** bin(i).count("1") for i in range(2 ** (K + 1))])
            z = (z / np.linalg.norm(z)).reshape([2] * (K + 1))
            tot = 0
            for j in range(1, K + 1):
                m = np.moveaxis(z, j, 1).reshape(4, -1)
                tot += tangle(m @ m.conj().T)
            r = z.reshape(2, -1)
            full = 4 * abs(np.linalg.det(r @ r.conj().T))                              # what it shares with all together
            worst = max(worst, tot - (full if MUT != "k12" else 0.1 * full))
    even = [4 * K / (K + 1) ** 2 for K in (1, 2, 8, 24)]
    return worst < 1e-6 and even[0] == 1, "180 wholes: never more than what it shares with all together (worst %.0e). " \
        "In full with one means none with the rest; alike with 1, 2, 8, 24 at once: %s in all" % (
            worst, ", ".join("%.2f" % v for v in even))


def k13():
    """what the sky allows"""
    n = (2, 8, 24, 80)
    fill = [min(0.25, 5.4 / v) for v in n]
    warm = [0.64 * v ** (-0.25 if MUT != "k13" else 0.25) for v in n]
    row = [ELL[1] / (3.71 * v) for v in A]
    l8 = HB * C / (7.1e12 * 1.602176634e-19)                 # the least length, if 8D starts at 7.1 TeV
    wide = [l8 ** 2 / v for v in L5]
    each = [wide[i] / (3.71 * A[i]) for i in (0, 1)]
    return warm[3] < warm[0] < 0.64 and 1e11 < row[0] < 1e12 and 4 < each[1] < 10, \
        "for %s neighbours each at most %s as full as ours (dark matter 5.4), %s as warm. In the depth %s planes fit " \
        "in 10.6 um. Along the walls the bulk could be %s m wide at the most, room for %s planes a direction" % (
            ", ".join(map(str, n)), ", ".join("%.2f" % v for v in fill), ", ".join("%.2f" % v for v in warm),
            pair(lambda i: row[i], "%.0e"), pair(lambda i: wide[i]), pair(lambda i: each[i], "%.0f"))


def k14():
    """a plane that leans: along the walls it can't matter; in our own space the neck slides to where the two meet"""
    lean = [REACH[i] / (3.71 * A[i]) for i in (0, 1)]                      # change of the gap over a wall's reach
    law = lambda r: 1 / math.sqrt(r ** 4 - 1)                              # the still bare sheet: height for each radius
    gap = 2 * (quad(lambda u: 2 * u * law(1 + u * u), 0, 1)[0] + quad(law, 2, np.inf)[0])         # of a neck of radius 1
    bill = lambda g: 10.98 * (g / gap) ** (3 if MUT != "k14" else -3)      # push x a^3, a = gap / 2.62
    slide = (bill(3.72) - bill(3.70)) / 0.02 / bill(3.71) * 3.71           # above nought: less to pay where it is nearer
    return max(lean) < 2e-9 and abs(gap - 2.622) < 1e-3 and abs(slide - 3) < 1e-3, "leaning by 45 degrees along a " \
        "wall changes the gap by %s of itself. Leaning by t in our own space the bill falls by %.2f t/gap a metre " \
        "toward the line where they meet (still gap %.3f radii)" % (pair(lambda i: lean[i]), slide, gap)


def k15():
    """each quotation written as NNN: "words" on the page stands in that ruling; the page's size"""
    text = HERE.parent / "M-RULINGS-2026-10-03.md"
    flat = lambda s: re.sub(r"\s+", " ", s)
    part = {m[1]: flat(m[0]) for m in re.finditer(r"(?ms)^(\d+)\. .*?(?=^\d+\. |\Z)", text.read_text())}
    page = unlit((HERE.parent / "NEIGHBOURS-788.md").read_text())
    q = re.findall(r'(\d{2,3})(?: \(\d\))?: "([^"]+)"', flat(page))
    q += [("693", "the one beside us")] if MUT == "k15" else []
    bad = [v for v in q if v[1] not in part.get(v[0], "")]
    rows = page.splitlines()
    last = rows[max(i for i, r in enumerate(rows) if r.startswith("## For M")) + 1:]
    ok = len(q) >= 5 and not bad and len(rows) <= 130 and max(len(r) for r in rows if r[:1] != "|") <= 121 and len(last) <= 10
    return ok, "%d quotations looked up, not found: %s; %d lines, longest %d, last part %d" % (
        len(q), bad or "none", len(rows), max(map(len, rows)), len(last))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for f in CHECKS:
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "--only", f.__name__],
                               env=dict(os.environ, NEXT_MUT=f.__name__), capture_output=True, text=True)
            hit = r.returncode != 0 and "FAIL" in r.stdout
            bad += not hit
            print("mutant %s: %s" % (f.__name__, "caught" if hit else "NOT CAUGHT " + r.stderr[-300:]))
        return bad
    todo = [f for f in CHECKS if "--only" not in sys.argv or f.__name__ == sys.argv[-1]]
    bad = 0
    for f in todo:
        ok, say = f()
        bad += not ok
        print("%s %s: %s" % ("ok  " if ok else "FAIL", f.__name__.upper(), say))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
