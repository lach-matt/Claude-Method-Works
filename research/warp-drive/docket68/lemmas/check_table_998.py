#!/usr/bin/env python3
"""check_table_998.py -- TABLE-998 read a second time and, mended, a third: my own drawings put to its program, its water
and its count again.  Page: CHECK-TABLE-998.md.  Own code; the page's program table_998.py (with JOINS-998.tsv and
links_998.py) is only asked: it is given a drawing and says a string.  Places are in angstrom, drawn from known lengths and
angles (recalled).  "Shaken": each place moved by chance, each way by the spread named in the check (hydrogen twice that).

A fault is told as it stands today or as mended; a check is good if the table does wholly the one or wholly the other.
exact: k07's two ends, k08, k12 on what they run over | computed: k01 to k06, k09, k11, k13
trial: k09's small sums of one molecule, k10's waters (own programs; recomputed where the frames are at hand)
Run: --selftest | --mutants | --words PAGE | nothing: the selftest
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import math
import random
import re
import sys
import time
from collections import Counter

import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BUG = set(); on = BUG.__contains__


def theirs(m=[]):
    if not m:
        for d in (os.environ.get("TABLE998"), HERE, os.path.join(HERE, "lemmas"), os.path.join(HERE, "..", "..", "T", "W"), os.path.join(HERE, "..", "lemmas")):
            if d and os.path.exists(os.path.join(d, "table_998.py")): sys.path.insert(0, os.path.abspath(d)); m.append(__import__("table_998")); break
        else: raise FileNotFoundError("table_998.py")
    return m[0]


v = lambda *a: np.array(a, float)
unit = lambda a: a / np.linalg.norm(a)
THIRDS = (0, 2 * math.pi / 3, 4 * math.pi / 3)
ring = lambda k, r, z=0., off=0.: [v(r * math.cos(off + 2 * math.pi * i / k), r * math.sin(off + 2 * math.pi * i / k), z) for i in range(k)]
glass = lambda P: [v(p[0], p[1], -p[2]) for p in P]
TET = [unit(v(*x)) for x in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
CUBE = [v(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]


def drawn(n, P):
    T = theirs(); return T.Drawing([T.NUM[x] for x in n], [[round(1e5 * float(c) / T.A0) for c in p] for p in P])


def asked(n, P):
    """the page's string for a drawing, or '!' and why it stopped"""
    T = theirs()
    try: return T.string(drawn(n, P))
    except (T.OnWall, NotImplementedError) as e: return "! " + str(e)


def said(n, P):
    """joins, ties and pressed pairs by element, as the page's program reads them"""
    G, _ = theirs().joins(drawn(n, P)); nm = lambda E: dict(Counter("".join(sorted((n[a], n[b]))) for a, b in E)); return nm(G.strong), nm(G.ties), nm(G.pressed)


def shaken(n, P, rnd, by):
    by = 0 if on("calm") else by
    return [p + v(*(rnd.gauss(0, by * (2 if x == "H" else 1)) for _ in range(3))) for x, p in zip(n, P)]


def strings(n, P, by=.04, times=12, seed=1):
    rnd = random.Random(seed); return Counter(asked(n, shaken(n, P, rnd, by)) for _ in range(times))


# ------------------------------------------------------------------ things, in angstrom
def water(): return ["O", "H", "H"], [v(0, 0, 0), v(.958, 0, 0), .958 * v(math.cos(1.824), math.sin(1.824), 0)]
def ammonia(): return ["N"] + ["H"] * 3, [v(0, 0, 0)] + ring(3, .94, -.38)
def benzene(): return ["C"] * 6 + ["H"] * 6, ring(6, 1.395) + ring(6, 2.48)
def cubane(): return ["C"] * 8 + ["H"] * 8, [.785 * c for c in CUBE] + [1.414 * c for c in CUBE]
def phosphorus(): return ["P"] * 4, [2.21 * math.sqrt(3 / 8) * t for t in TET]
def sulphur(): return ["S"] * 8, [p + v(0, 0, .495 * (-1) ** i) for i, p in enumerate(ring(8, 2.34))]
def salt(): return ["Na" if c[0] * c[1] * c[2] > 0 else "Cl" for c in CUBE], [1.41 * c for c in CUBE]


def boron_cage():
    f = (1 + 5 ** .5) / 2; I = [v(*p) for a in (-1, 1) for b in (-f, f) for p in ((0, a, b), (a, b, 0), (b, 0, a))]
    return ["B"] * 12 + ["H"] * 12, [.89 * p for p in I] + [1.516 * p for p in I]


def diborane(): return ["B", "B"] + ["H"] * 6, [v(.885, 0, 0), v(-.885, 0, 0), v(0, 0, .99), v(0, 0, -.99)] + [v(1.47 * a, 1.03 * b, 0) for a in (1, -1) for b in (1, -1)]
def bifluoride(): return ["F", "H", "F"], [v(-1.145, 0, 0), v(0, 0, 0), v(1.145, 0, 0)]
def three_hydrogens(): return ["H"] * 3, ring(3, .504)
def xenon(): return ["Xe"] + ["F"] * 4, [v(0, 0, 0)] + ring(4, 1.95)
def c3h2(): return ["C", "C", "C", "H", "H"], [v(0, 0, 0), v(1.26, .66, 0), v(1.26, -.66, 0), v(1.9, 1.53, 0), v(1.9, -1.53, 0)]
def s2n2(): return ["S", "N"] * 2, ring(4, 1.17)
def iodine(gap=3.50): a, b = v(2.72, 0, 0), v(2.72 + gap * math.cos(1.2), gap * math.sin(1.2), 0); return ["I"] * 4, [v(0, 0, 0), a, b, b + 2.72 * unit(v(1, -.3, .15))]
def methyl_on(m, d): return [m, "C", "H", "H", "H"] + (["Cl"] if m == "Mg" else []), [v(0, 0, 0), v(d, 0, 0)] + [v(d + .4, p[0], p[1]) for p in ring(3, 1.02)] + ([v(-2.2, 0, 0)] if m == "Mg" else [])


def pentane_cage():
    """bicyclo[1.1.1]pentane: the two carbons at its tips lie 187 pm apart and aren't joined"""
    a = 1.05 if on("long_cage") else .935; r = math.sqrt(1.55 ** 2 - a * a); n, P = ["C"] * 5 + ["H"] * 8, [v(0, 0, a), v(0, 0, -a)] + ring(3, r) + [v(0, 0, a + 1.09), v(0, 0, -a - 1.09)]
    for t in THIRDS: o, q = v(math.cos(t), math.sin(t), 0), v(-math.sin(t), math.cos(t), 0); P += [(r + .62) * o + .9 * q, (r + .62) * o - .9 * q]
    return n, P


def octane_cage():
    """bicyclo[2.2.2]octane: three bridges whose arms lie right over each other"""
    P, H = [v(0, 0, 1.29), v(0, 0, -1.29)], [v(0, 0, 2.39), v(0, 0, -2.39)]
    for t in THIRDS:
        o, q = v(math.cos(t), math.sin(t), 0), v(-math.sin(t), math.cos(t), 0)
        for s in (1, -1): c = 1.44 * o + v(0, 0, .775 * s); P.append(c); H += [c + .5 * o + .88 * q + v(0, 0, .42 * s), c + .5 * o - .88 * q + v(0, 0, .42 * s)]
    return ["C"] * 8 + ["H"] * 14, P + H


def haem(out):
    """iron, `out` above the four nitrogens of its ring, the fifth over it: as in blood that has given up its oxygen"""
    return ["Fe"] + ["N"] * 5, [v(0, 0, out)] + ring(4, math.sqrt(2.07 ** 2 - out ** 2)) + [v(0, 0, out + 2.1)]


def iron_water(split):
    a = v(0, 0, 2.0); b = a + 2.62 * unit(v(.9, 0, .55)); d = unit(b - a)
    return ["Fe"] + ["N"] * 5 + ["O", "H", "O", "H", "H", "H"], [v(0, 0, 0)] + ring(4, 2.05) + [v(0, 0, -2.05), a, a + .97 * unit(v(-.5, .75, .5)), b, b + .98 * unit(v(.3, .9, .4)),
            b + .98 * unit(v(.3, -.9, .4)), b - 1.03 * d if split else a + d]


def upright_rings(deg, x="Br", y="F"):
    """two flat rings joined, each with x and y beside the join, turned by deg"""
    n, P = [], []
    for s, t in ((1, 0.), (-1, math.radians(deg))):
        for k in range(6): p = ring(6, 1.40)[k]; n.append("C"); P.append(v(s * (p[0] + 2.15), p[1] * math.cos(t), p[1] * math.sin(t)))
        for k in (0, 1, 2, 4, 5):
            e = {2: x, 4: y}.get(k, "H"); p = ring(6, 1.40 + {"H": 1.08, "F": 1.35, "Cl": 1.74, "Br": 1.90, "I": 2.10}[e])[k]; n.append(e); P.append(v(s * (p[0] + 2.15), p[1] * math.cos(t), p[1] * math.sin(t)))
    return n, P


def screw(hand, k=6, rise=3.5):
    """hexahelicene: six flat rings fused in a winding stair"""
    at = {}
    for r in range(k):
        t = math.radians(60 * r)
        for j in range(6):
            x, y = (math.sqrt(3) * 1.4 * f(t) + 1.4 * f(math.radians(60 * j + 30)) for f in (math.cos, math.sin)); a = math.atan2(y, x); a += 2 * math.pi * round((t - a) / 2 / math.pi)
            at.setdefault((round(x, 2), round(y, 2), round(a, 2)), v(x, y, hand * rise * a / 2 / math.pi))
    P = list(at.values()); H = []
    for i, q in enumerate(P):
        near = [w for j, w in enumerate(P) if j != i and np.linalg.norm(w - q) < 1.7]
        if len(near) == 2: H.append(q + 1.08 * unit(2 * q - near[0] - near[1]))
    return ["C"] * len(P) + ["H"] * len(H), P + H


def small_nitrogen(s):
    """N-chloro-2-methylaziridine, chlorine on the methyl's side (1) or across (-1)"""
    N, a, b = v(0, 0, .86), v(.74, 0, -.4), v(-.74, 0, -.4); d = unit(v(.5, .83, -.25)); m = a + 1.51 * d; e = unit(np.cross(d, v(0, 0, 1))); f = np.cross(d, e)
    return ["N", "C", "C", "Cl", "C"] + ["H"] * 6, [N, a, b, N + 1.75 * unit(v(0, s * .93, .37)), m, a + 1.09 * unit(v(.5, -.83, -.25)), b + 1.09 * unit(v(-.5, .83, -.25)),
            b + 1.09 * unit(v(-.5, -.83, -.25))] + [m + 1.09 * (.33 * d + .94 * (math.cos(t + 1) * e + math.sin(t + 1) * f)) for t in THIRDS]


BASES = {"A": "N9 -1.291 4.498 C8 0.024 4.897 N7 0.877 3.902 C5 0.071 2.771 C6 0.369 1.398 N6 1.611 0.909 N1 -0.668 0.532 C2 -1.912 1.023 N3 -2.320 2.290 C4 -1.267 3.124 M -2.479 5.346",
         "T": "N1 -1.284 4.500 C2 -1.462 3.135 O2 -2.562 2.608 N3 -0.298 2.407 C4 0.994 2.897 O4 1.944 2.119 C5 1.106 4.338 M7 2.466 4.961 C6 -0.024 5.057 M -2.481 5.354",
         "G": "N9 -1.289 4.551 C8 0.023 4.962 N7 0.870 3.969 C5 0.071 2.833 C6 0.424 1.460 O6 1.554 0.955 N1 -0.700 0.641 C2 -1.999 1.087 N2 -2.949 0.139 N3 -2.342 2.364 C4 -1.265 3.177 M -2.477 5.399",
         "C": "N1 -1.285 4.542 C2 -1.472 3.158 O2 -2.628 2.709 N3 -0.391 2.344 C4 0.837 2.868 N4 1.875 2.027 C5 1.056 4.275 C6 -0.023 5.068 M -2.477 5.402"}
HELD = {"A": ("N6",), "T": ("N3",), "G": ("N1", "N2"), "C": ("N4",)}


def base(k):
    w = BASES[k].split(); nm = w[::3]; P = [v(float(a), float(b), 0) for a, b in zip(w[1::3], w[2::3])]; n = ["C" if x[0] == "M" else x[0] for x in nm]; m = len(P)
    for i in range(m):
        near = [P[j] for j in range(m) if j != i and np.linalg.norm(P[j] - P[i]) < 1.7]; d = unit(P[i] - near[0]); f = np.cross(d, v(0, 0, 1))
        if nm[i][0] == "M": new = [P[i] + 1.09 * (.33 * d + .94 * (math.cos(t + .3) * v(0, 0, 1) + math.sin(t + .3) * f)) for t in THIRDS]
        elif nm[i] in HELD[k] and len(near) == 1: new = [P[i] + 1.01 * (.5 * d + s * .866 * f) for s in (1, -1)]
        elif len(near) == 2 and (n[i] == "C" or nm[i] in HELD[k]): new = [P[i] + 1.05 * unit(2 * P[i] - near[0] - near[1])]
        else: new = []
        n += ["H"] * len(new); P += new
    return n, P


def pair(a, b, turned=12):
    """two bases of a strand and its partner, turned against each other like a ship's screw"""
    (n, P), (m, Q) = base(a), base(b); c, s = math.cos(math.radians(turned)), math.sin(math.radians(turned))
    return n + m, P + [v(p[0] * c + p[2] * s, -p[1], p[0] * s - p[2] * c) for p in Q]


def along(f, step):
    """places the given steps apart along a closed curve, blown up till it closes"""
    u = np.linspace(0, 2 * math.pi, 40001); X = np.array([f(a) for a in u]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; k = sum(step) / s[-1]
    return [v(*(np.interp(a, s * k, X[:, j] * k) for j in range(3))) for a in np.r_[0, np.cumsum(step)][:-1]]


KNOT = lambda a: (math.sin(a) + 2 * math.sin(2 * a), math.cos(a) - 2 * math.cos(2 * a), -1.35 * math.sin(3 * a))
ROUND = lambda a: (3 * math.cos(a), 3 * math.sin(a), .2 * math.sin(2 * a))


def chain_that_ties(f, k=90):
    """HO at one end leans on the O of the other: a ring closed by one tie (or, broken copy, by a join)"""
    if on("joined_knot"): return ["C"] * k, along(f, [1.42] * k)
    return ["O", "H", "O"] + ["C"] * k, along(f, [.97, 1.80] + [1.42] * (k + 1))


def forked_rod(up, k=14, bar=9, arm=9):
    """a ring of k carbons, `up` along a rod that forks at both ends; both arms of a fork are laid side by side, 2.7 A apart"""
    n, P, h = ["C"] * bar, [v(0, 0, 1.42 * (i - (bar - 1) / 2)) for i in range(bar)], .71 * (bar - 1)
    for s, x, y in ((1, 1.04, .86), (-1, 1.35, 0.)):
        for a in (1, -1): P += [v(a * x, a * y, s * (h + .5 + 1.42 * j)) for j in range(arm)]; n += ["C"] * arm
    r = random.Random(3); return n + ["C"] * k, P + [p + v(r.uniform(-.03, .03) - .22, r.uniform(-.03, .03) + .27, r.uniform(-.03, .03) + up) for p in ring(k, .95 / math.sin(math.pi / k), 0, .1)]


def three_colours(loop):
    """own test that the closed chain is knotted: Fox's three colours counted over its crossings (9 for the knot of three, 3 for none)"""
    P = [p @ np.array([[.36, .48, -.8], [-.8, .6, 0], [.48, .64, .6]]).T for p in loop]; m = len(P); X = []
    for i, j in itertools.combinations(range(m), 2):
        if (j - i) % m in (1, m - 1): continue
        (a, b), (c, d) = (P[i], P[(i + 1) % m]), (P[j], P[(j + 1) % m]); M = np.array([[b[0] - a[0], c[0] - d[0]], [b[1] - a[1], c[1] - d[1]]])
        if abs(np.linalg.det(M)) < 1e-12: continue
        s, t = np.linalg.solve(M, [c[0] - a[0], c[1] - a[1]])
        if 0 < s < 1 and 0 < t < 1: over = a[2] + s * (b[2] - a[2]) > c[2] + t * (d[2] - c[2]); X.append((j + t, i + s) if over else (i + s, j + t))      # (under, over)
    X.sort(); k = len(X); arc = lambda x: sum(x > u for u, _ in X) % k if k else 0
    rows = [[(1 if c == i else 0) + (1 if c == (i + 1) % k else 0) + (1 if c == arc(o) else 0) for c in range(k)] for i, (_, o) in enumerate(X)]; rank = 0
    for c in range(k):                                                # rank over the three colours
        p = next((r for r in range(rank, k) if rows[r][c] % 3), None)
        if p is None: continue
        rows[rank], rows[p] = rows[p], rows[rank]; q = rows[rank][c] % 3; rows[rank] = [x * q % 3 for x in rows[rank]]
        for r in range(k):
            if r != rank and rows[r][c] % 3: z = rows[r][c]; rows[r] = [(x - z * y) % 3 for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return 3 ** (k - rank) if k else 3


# ------------------------------------------------------------------ new drawings, not seen by the author
def placed(rows):
    """a thing from its joins: (element, on, length, and, angle, after, turn)"""
    n, P = [], []
    for r in rows:
        n.append(r[0]); k = len(P)
        if k < 2: P.append(v(r[2] if k else 0, 0, 0)); continue
        a, b = P[r[1]], P[r[3]]; g = math.radians(r[4]); e = unit(a - b); c = np.cross(P[r[5]] - b, e) if k > 2 else v(0, 0, 1); c = -unit(c); t = math.radians(r[6]) if k > 2 else 0.
        P.append(a + r[2] * (-math.cos(g) * e + math.sin(g) * (math.cos(t) * np.cross(c, e) + math.sin(t) * c)))
    return n, P


def methyl_nitrate(t=0): return placed([("N",), ("O", 0, 1.40), ("C", 1, 1.44, 0, 113), ("O", 0, 1.20, 1, 112, 2, 180 + t), ("O", 0, 1.20, 1, 118, 2, t)] + [("H", 2, 1.09, 1, 109, 0, a) for a in (180, 60, -60)])
def nitroethane(t=70): return placed([("N",), ("C", 0, 1.50), ("C", 1, 1.52, 0, 109), ("O", 0, 1.22, 1, 117, 2, t), ("O", 0, 1.22, 1, 117, 2, 180 + t)] + [("H", 1, 1.09, 0, 107, 2, a) for a in (121, -121)] + [("H", 2, 1.09, 1, 110, 0, a) for a in (180, 60, -60)])
def thiol(t=60): return placed([("S",), ("C", 0, 1.82), ("H", 0, 1.34, 1, 97), ("C", 1, 1.53, 0, 110, 2, t)] + [("H", 1, 1.09, 0, 108, 2, t + a) for a in (121, -121)] + [("H", 3, 1.09, 1, 110, 0, a) for a in (180, 60, -60)])


def middle_ester(t):
    """a fat's middle ester cut short (isopropyl acetate), the hydrogen turned by t from over the acid's carbon"""
    q = [("O",), ("C", 0, 1.45), ("H", 1, 1.09, 0, 109), ("C", 0, 1.35, 1, 117, 2, t), ("O", 3, 1.21, 0, 123, 1, 0), ("C", 3, 1.50, 0, 111, 1, 180), ("C", 1, 1.52, 0, 108, 2, 120), ("C", 1, 1.52, 0, 108, 2, -120)]
    return placed(q + [("H", 5, 1.09, 3, 110, 0, a) for a in (30, 150, -90)] + [("H", c, 1.09, 1, 110, 0, a) for c in (6, 7) for a in (60, 180, -60)])


def on_a_ring(subs):
    """a flat ring of six; subs: place -> atoms as (element, outward, along the ring, up) from the ring's atom"""
    n, P = ["C"] * 6, ring(6, 1.39); R = list(P)
    for k, p in enumerate(R):
        o = unit(p); u = v(-o[1], o[0], 0)
        for e, x, y, z in subs.get(k, [("H", 1.08, 0, 0)]): n.append(e); P.append(p + x * o + y * u + v(0, 0, z))
    return n, P


METHYL = lambda s: [("C", 1.50, 0, 0)] + [("H", 1.86, 1.03 * math.cos(1.5708 + s * a), 1.03 * math.sin(1.5708 + s * a)) for a in THIRDS]
HYDROXYL = lambda t: [("O", 1.36, 0, 0), ("H", 1.63, .92 * math.cos(math.radians(t)), .92 * math.sin(math.radians(t)))]
def thyroid(t=0.): return on_a_ring({0: HYDROXYL(t), 1: [("I", 2.10, 0, 0)], 5: [("I", 2.10, 0, 0)]})
def vitamin_e(t=0.): return on_a_ring({0: HYDROXYL(t), 1: METHYL(1), 5: METHYL(-1), 3: [("F", 1.35, 0, 0)]})


def flat_by_a_tie():
    """2-(2-hydroxyphenyl)pyridine: its OH leans on the nitrogen and holds both rings in one plane"""
    A, B = [p + v(2.13, 0, 0) for p in ring(6, 1.39, 0, math.pi)], [p - v(2.13, 0, 0) for p in ring(6, 1.39)]; c = v(2.13, 0, 0); k = 5 if A[5][1] > 0 else 1
    far = lambda p, m, l: m + (p - m) * l / 1.39; O = far(A[k], c, 2.74); n = ["C"] * 6 + ["C", "N"] + ["C"] * 4 + ["O", "H"]; P = A + B + [O, O + .99 * unit(unit(B[1] - O) + v(0, .12, 0))]
    for i in range(1, 6):
        if i != k: n.append("H"); P.append(far(A[i], c, 2.47))
    return n + ["H"] * 4, P + [far(B[i], -c, 2.47) for i in range(2, 6)]


def anilide(t):
    """N-methyl-N-(2-iodophenyl)acetamide, its ring turned by t out of the amide's plane"""
    n, P = placed([("N",), ("C", 0, 1.37), ("O", 1, 1.23, 0, 122), ("C", 1, 1.51, 0, 117, 2, 180), ("C", 0, 1.46, 1, 119, 2, 180), ("C", 0, 1.43, 1, 123, 2, 0)] + [("H", 3, 1.09, 1, 110, 0, x) for x in (30, 150, -90)] + [("H", 4, 1.09, 0, 110, 1, x) for x in (30, 150, -90)])
    e = unit(P[5] - P[0]); w = unit(np.cross(e, P[1] - P[0])); f = math.cos(math.radians(t)) * np.cross(w, e) + math.sin(math.radians(t)) * w; c = P[5] + 1.39 * e
    R = [c + 1.39 * (math.cos(k * math.pi / 3) * -e + math.sin(k * math.pi / 3) * f) for k in range(6)]
    return n + ["C"] * 5 + ["I"] + ["H"] * 4, P + R[1:] + [c + (R[k] - c) * (1.39 + (2.10 if k == 1 else 1.08)) / 1.39 for k in range(1, 6)]


def cyclophane():
    """[2.2]paracyclophane: two flat rings one over the other, held at both ends by two carbons whose arms lie over each other"""
    n, P = [], []
    for s in (1, -1):
        for k, p in enumerate(ring(6, 1.39)): n.append("C"); P.append(v(p[0], (1.545 - (0 if k % 3 else .16)) * s, p[1]))
        for k, p in enumerate(ring(6, 2.47)):
            if k % 3: n.append("H"); P.append(v(p[0], 1.645 * s, p[1]))
        for x in (1, -1): n += ["C", "H", "H"]; P += [v(2.72 * x, .79 * s, 0), v(3.17 * x, 1.17 * s, .9), v(3.17 * x, 1.17 * s, -.9)]
    return n, P


def oxolane(w):
    """a ring of four carbons and an oxygen, its pucker w degrees along its round"""
    P = [p + v(0, 0, .38 * math.cos(2 * k * 2 * math.pi / 5 + math.radians(w))) for k, p in enumerate(ring(5, 1.25))]; n = ["O"] + ["C"] * 4
    for i in range(1, 5):
        a, b = P[i - 1], P[(i + 1) % 5]; o, u = unit(P[i] - (a + b) / 2), unit(np.cross(b - P[i], a - P[i])); n += ["H", "H"]; P += [P[i] + 1.09 * (.58 * o + s * .815 * u) for s in (1, -1)]
    return n, P


def six_with_three():
    """cyclohexyne: a ring of six with two carbons of two joins"""
    P = [p + v(0, 0, .25 * (-1) ** k if k in (3, 4) else 0) for k, p in enumerate(ring(6, 1.39))]; n = ["C"] * 6
    for k in (2, 3, 4, 5): o = unit(P[k] - (P[k - 1] + P[(k + 1) % 6]) / 2); n += ["H", "H"]; P += [P[k] + 1.09 * (.58 * o + s * v(0, 0, .81)) for s in (1, -1)]
    return n, P


def blood_copper(): return placed([("Cu",), ("S", 0, 2.10), ("N", 0, 1.95, 1, 132), ("N", 0, 2.04, 1, 121, 2, 178), ("S", 0, 2.82, 1, 109, 2, -85), ("C", 1, 1.82, 0, 108, 2, 90), ("C", 4, 1.80, 0, 100, 1, 70), ("C", 4, 1.80, 0, 110, 1, -170)])
def iron_cube(): F = [.96 * v(*p) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]; return ["Fe"] * 4 + ["S"] * 8, F + [-4 / 3 * f for f in F] + [f + 2.25 * unit(f) for f in F]
def phosphate(): P = [v(0, 0, 0)] + [1.55 * t for t in TET]; return ["P", "O", "O", "O", "O", "C", "C"], P + [P[3] + 1.43 * unit(v(-1, .2, .3)), P[4] + 1.43 * unit(v(-1, -.1, .9))]
def silicon(): return ["Si", "H", "F", "Cl", "C"], [v(0, 0, 0)] + [l * t for l, t in zip((1.48, 1.60, 2.05, 1.87), TET)]
def boron_six(): d = [s * v(*p) for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) for s in (1, -1)]; return ["B"] * 6 + ["H"] * 6, [1.195 * p for p in d] + [2.385 * p for p in d]


def boron_ten():
    P = [v(0, 0, 1.86), v(0, 0, -1.86)] + ring(4, 1.30, .77) + ring(4, 1.30, -.77, math.pi / 4); return ["B"] * 10 + ["H"] * 10, P + [p + 1.19 * unit(p) for p in P]


def marked_cage(hand, open_=False):
    """ten borons and two carbons in a shell, a chlorine on one corner and a fluorine beside it; open_: one corner gone"""
    n, P = boron_cage(); n, P = list(n), [v(*p) for p in P]; by = lambda i: {j for j in range(12) if j != i and np.linalg.norm(P[i] - P[j]) < 2}
    a = min(by(0)); n[0] = n[a] = "C"; c = min(by(0) & by(a)); f = min((by(c) & by(a)) - {0} - by(0))
    for i, e, l in ((c, "Cl", 1.79), (f, "F", 1.37)): n[12 + i] = e; P[12 + i] = P[i] + l * unit(P[i])
    far = max(range(12), key=lambda i: np.linalg.norm(P[i] - P[0])); keep = [i for i in range(24) if not open_ or i % 12 != far]
    return [n[i] for i in keep], [v(P[i][0], P[i][1], hand * P[i][2]) for i in keep]


def metal(e, kind, a, k=2):
    """a small block of a metal: face (fcc) or middle (bcc) of each cube taken too"""
    G = [v(*p) for p in itertools.product(range(2 * k + 1), repeat=3) if (sum(p) % 2 == 0 if kind == "fcc" else len({x % 2 for x in p}) == 1)]; return [e] * len(G), [a / 2 * p for p in G]


# a ring of nine led over a rod's end that branches into two single carbons: 17 atoms (rod 6, branches 2, ring 9), tenths of a pm,
# each frame joined to the next by straight lines; found by a search of my own, and here only looked at
FRAMES = [
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 0 0 -1400 0 0 0 1300 0 600 -1300 0 600 2924 0 -2700 2240 1879 -2700 508 2879 -2700 -1462 2532 -2700 -2747 1000 -2700 -2747 -1000 -2700 -1462 -2532 -2700 508 -2879 -2700 2240 -1879 -2700",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -24 1 -1242 72 -3 541 1365 20 1896 -676 0 1745 2821 -13 -333 2103 1816 14 432 2585 664 -1514 2392 1033 -2964 1014 1209 -2974 -997 1225 -1530 -2388 1076 419 -2578 711 2100 -1825 61",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -29 1 -1219 76 -5 601 1399 22 2026 -616 1 1759 2797 -16 -172 2085 1815 204 431 2575 933 -1511 2389 1389 -2961 1016 1633 -2970 -994 1652 -1529 -2381 1441 417 -2566 991 2081 -1825 258",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -33 1 -1201 77 -6 647 1398 23 2136 -598 3 1753 2775 -18 -38 2071 1814 361 432 2567 1154 -1499 2396 1687 -2932 1021 1997 -2940 -991 2021 -1517 -2386 1747 416 -2557 1221 2066 -1828 419",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -37 1 -1185 75 -7 690 1352 23 2240 -620 1 1745 2756 -21 100 2060 1815 515 440 2562 1368 -1469 2403 1980 -2882 1024 2362 -2890 -987 2389 -1486 -2386 2049 423 -2551 1444 2054 -1831 579",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -40 1 -1172 73 -8 727 1265 23 2335 -682 1 1752 2738 -23 243 2052 1816 670 455 2559 1579 -1416 2397 2269 -2814 1028 2726 -2820 -982 2757 -1432 -2374 2347 439 -2547 1665 2046 -1836 740",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -41 1 -1163 61 -11 793 907 16 2580 -951 16 1757 2700 -29 754 2048 1826 1176 508 2558 2228 -1236 2356 3140 -2552 1036 3808 -2556 -962 3851 -1247 -2320 3246 496 -2543 2338 2041 -1860 1259",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -35 0 -1189 57 -12 793 627 5 2698 -1146 29 1705 2699 -34 1198 2053 1827 1607 551 2563 2724 -1116 2330 3786 -2379 1045 4595 -2379 -950 4645 -1120 -2284 3908 544 -2547 2847 2047 -1871 1694",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -29 0 -1227 64 -11 768 436 -3 2738 -1280 40 1647 2717 -36 1581 2061 1823 1980 579 2539 3137 -1033 2316 4296 -2264 1053 5202 -2259 -944 5255 -1031 -2261 4430 574 -2528 3267 2051 -1871 2070",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -21 0 -1273 80 -10 731 306 -11 2729 -1378 51 1593 2745 -39 1956 2061 1811 2350 598 2517 3535 -970 2308 4770 -2175 1061 5748 -2166 -938 5804 -959 -2245 4912 596 -2511 3670 2048 -1863 2439",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -13 0 -1321 102 -9 686 243 -17 2693 -1439 60 1552 2772 -42 2309 2051 1794 2700 609 2498 3912 -922 2306 5200 -2107 1070 6235 -2092 -934 6292 -901 -2233 5349 610 -2497 4049 2034 -1851 2785",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 -4 0 -1365 125 -7 640 220 -19 2647 -1475 68 1524 2777 -45 2626 2036 1782 3014 616 2481 4248 -884 2303 5575 -2051 1076 6652 -2031 -930 6711 -851 -2222 5729 619 -2485 4388 2020 -1846 3095",
    "0 0 -7000 0 0 -5600 0 0 -4200 0 0 -2800 0 0 -1394 138 -7 612 220 -20 2621 -1487 72 1512 2771 -47 2809 2030 1783 3196 619 2474 4447 -863 2304 5796 -2021 1081 6898 -1998 -928 6957 -825 -2217 5954 626 -2481 4587 2014 -1852 3276"
]


def nine(t):
    """the frame at t (0 to 12), with a like end at the rod's other side"""
    i = min(int(t), len(FRAMES) - 2); A, B = (np.array(FRAMES[j].split(), float).reshape(17, 3) / 1000 for j in (i, i + 1)); X = A + (t - i) * (B - A)
    return ["C"] * 19, list(X) + [X[0] + v(1.30, .08, -.61), X[0] + v(-1.30, -.08, -.61)]


# ------------------------------------------------------------------ the checks
def many(q, by=.04, times=30, seed=1): return len(strings(*q, by=by, times=times, seed=seed))
def most(q, by=.04, times=30, seed=1): return strings(*q, by=by, times=times, seed=seed).most_common(1)[0][1]
def steady(q, times=20): s = strings(*q, times=times); return len(s) == 1 and next(iter(s))[0] != "!"
def turns(q): G = theirs().joins(drawn(*q))[0]; return Counter(t[0] for t in G.turns)


STATE = {}
def told(name, fault, mended):
    """a fault as it was told, or wholly mended; anything else is neither"""
    STATE[name] = "stands" if fault and not mended else "mended" if mended and not fault else "NEITHER"; return STATE[name] != "NEITHER"


def k01():
    """known things come out as known, and the same when shaken by 4 pm"""
    want = {"water": (water(), ({"HO": 2}, {})), "ammonia": (ammonia(), ({"HN": 3}, {})), "benzene": (benzene(), ({"CC": 6, "CH": 6}, {})), "cubane": (cubane(), ({"CC": 12, "CH": 8}, {})),
            "white phosphorus": (phosphorus(), ({"PP": 6}, {})), "sulphur of eight": (sulphur(), ({"SS": 8}, {})), "salt": (salt(), ({}, {"ClNa": 12})),
            "iron, water on water": (iron_water(0), ({"FeN": 5, "FeO": 1, "HO": 4}, {"HO": 1})), "iron, water split": (iron_water(1), ({"FeN": 5, "FeO": 1, "HO": 4}, {"HO": 1}))}
    if on("long_iron"): want["benzene"] = (benzene(), ({"CC": 7, "CH": 6}, {}))
    bad = [k for k, (d, w) in want.items() if said(*d)[:2] != w or not steady(d, 8)]; at, gc = said(*pair("A", "T")), said(*pair("G", "C")); rnd = random.Random(1); d = pair("G", "C"); shook = Counter()
    for _ in range(50): shook[sum(said(d[0], shaken(*d, rnd, .04))[1].values())] += 1
    return not bad and (sum(at[1].values()), sum(gc[1].values())) == (2, 3) and asked(*iron_water(0)) != asked(*iron_water(1)), "9 things as known%s; A-T 2 ties, G-C 3 (shaken: %s); water's split pair on iron apart" % (bad or "", dict(shook))


def k02():
    """the faults of my first reading, drawing by drawing: what is mended, what stands as the page now tells it"""
    one = lambda a, b: asked(*a) != asked(*b) and steady(a) and steady(b); M = {}
    M["t2, flat rings upright (75 and 90)"] = all(one(upright_rings(t), upright_rings(-t if not on("same_hand") else t)) for t in (75, 90)); M["screw of six"] = one(screw(1), screw(-1)); M["h3, nitrogen in a ring of three"] = asked(*small_nitrogen(1)) != asked(*small_nitrogen(-1))
    M["boron cage"] = steady(boron_cage()); M["eight-carbon cage"] = steady(octane_cage()); M["h4, blood's iron 0 to .5 A"] = all(steady(haem(d), 40) for d in (0., .36, .40, .50)); M["k2, the fork"] = asked(*forked_rod(0)) == asked(*forked_rod(20.)) and asked(*forked_rod(12.))[0] == "!"
    a, b = chain_that_ties(KNOT), chain_that_ties(ROUND); M["knot closed by a tie: aloud"] = asked(*a)[0] == asked(a[0], glass(a[1]))[0] == "!" != asked(*b)[0]; M["c-C3H2"] = steady(c3h2()); M["XeF4, diborane, flat A-T"] = all(asked(*q)[0] != "!" for q in (xenon(), diborane(), pair("A", "T", 0)))
    M["iodine's next"] = {said(iodine()[0], shaken(*iodine(), random.Random(s), .05))[0]["II"] for s in range(40)} == {2}; M["C on Mg, Li"] = said(*methyl_on("Mg", 2.10))[0].get("CMg") == 1 == said(*methyl_on("Li", 2.0))[0].get("CLi")
    left = said(*pentane_cage())[0].get("CC") == 7 and said(*s2n2())[0].get("SS") == 1 and all(asked(*q)[0] == "!" for q in (bifluoride(), three_hydrogens())); no = [k for k, x in M.items() if not x]
    return not no and left, "mended: %d of %d%s; as the page says: a five-carbon cage's tips and S2N2 joined, FHF- and H3+ without a string" % (len(M) - len(no), len(M), "; NOT: %s" % no if no else "")


def k03():
    """new drawings that come out right: left and right apart and steady, metals with many arms steady"""
    two = {"crowded rings, I and Cl": (upright_rings(85, "I", "Cl"), upright_rings(-85, "I", "Cl")), "marked shell of ten borons and two carbons": (marked_cage(1), marked_cage(-1 if not on("one_cage") else 1)), "silicon's hand": (silicon(), (silicon()[0], glass(silicon()[1])))}
    bad = [k for k, (a, b) in two.items() if asked(*a) == asked(*b) or not steady(a) or not steady(b)]; one = {"iron and sulphur, a cube of four": iron_cube(), "phosphate": phosphate(), "boron, six": boron_six(), "boron, ten": boron_ten()}
    bad += [k for k, q in one.items() if most(q, .03) < 30]; told_open = asked(*marked_cage(1, True)) == asked(*marked_cage(-1, True))
    return not bad and told_open, "%d pairs apart, %d others steady%s; the marked shell with a corner gone: left and right one string, as the page says" % (len(two), len(one), "; not right: %s" % bad if bad else "")


def k04():
    """t2b puts a wall where a hydroxyl likes to lie: between two neighbours on a flat ring; and where a tie holds two rings flat"""
    Q = {"thyroid hormone's OH": thyroid(), "vitamin E's OH": vitamin_e(), "two rings held flat by a tie": flat_by_a_tie()}; q = {k: (asked(*d)[0] == "!", many(d), turns(d)["t2b"]) for k, d in Q.items()}; plain = steady(on_a_ring({0: HYDROXYL(2)}))
    if on("no_hydroxyl"): q["thyroid hormone's OH"] = (False, 1, 1)
    return told("t2b's wall where it lies flat", all(a and n > 2 and t for a, n, t in q.values()), all(not a and n == 1 and not t for a, n, t in q.values())) and plain, "%s; plain phenol steady: %s" % ("; ".join("%s: %s flat, %d strings in 30 shakes" % (k, "refused" if a else "a string", n) for k, (a, n, _) in q.items()), plain)


def k05():
    """h3 calls the flat nitrogen of a nitrate or a nitro group 'surely upright', and t8 then tells its turn"""
    T = theirs(); a, b = methyl_nitrate(), nitroethane(); f = lambda q: T.joins(drawn(*q))[0]; up = [f(q).upright(0) for q in (a, b)]; flat = asked(*a)[0] == "!"; t8 = ["t8" in [t[0] for t in f(q).turns if 0 in t[2:4]] for q in (a, b)]
    if on("bent_nitrate"): flat = not flat
    return told("h3, nitrate and nitro", all(up) and flat and all(t8), not any(up) and not flat and not any(t8)), "counted upright: %s; methyl nitrate, drawn flat as it lies: %s; its turn told by t8: %s" % (up, "no string" if flat else "a string", t8)


def k06():
    """a carbon of two joins in a small ring beside one of four: the program breaks off with an error"""
    def what(q):
        try: return asked(*q)[0]
        except IndexError: return "broke off"
    one = what(six_with_three() if not on("benzene_for_it") else benzene()); rnd = random.Random(23); C = Counter()
    for _ in range(80):
        k = rnd.choice((20, 30)); P = []
        while len(P) < k:
            p = v(*(rnd.uniform(0, (11. * k) ** (1 / 3)) for _ in range(3)))
            if all(np.linalg.norm(p - q) > 1.15 for q in P): P.append(p)
        C[what(([rnd.choice("CCCNOS") for _ in P], P))] += 1
    return told("two-armed carbon beside one of four", one == "broke off" and C["broke off"] > 0, one in "01" and not C["broke off"]), "cyclohexyne: %s; of 80 crowded heaps %d broke off, %d stopped aloud" % (one if len(one) > 1 else "a string", C["broke off"], C["!"])


def k07():
    """aluminium's atoms aren't joined at all, and the second ring of neighbours in lithium and caesium stands on the wall"""
    w = lambda e: float(theirs().wall(theirs().NUM[e], theirs().NUM[e], "join")) ** .5 * .529177; al = metal("Al", "fcc", 4.05 if not on("tight_block") else 3.8); j = said(*al); li, cs = metal("Li", "bcc", 3.51, 1), metal("Cs", "bcc", 6.14, 1); cu = said(*metal("Cu", "fcc", 3.61, 1))[0]
    near = min(abs(w("Li") - 351), abs(w("Cs") - 614)); loose = not j[0]
    return told("aluminium", loose and w("Al") < 286, not loose and 290 < w("Al") < 400) and cu == {"CuCu": 36}, "aluminium: neighbours at 286 pm, wall %.0f: %s; lithium 351 and %.0f, caesium 614 and %.0f (shaken by 6 pm: %d and %d strings in 12); copper 12 each" % (w("Al"), "no join, %d pairs pressed" % sum(j[2].values()) if loose else "joined", w("Li"), w("Cs"), many(li, .06, 12), many(cs, .06, 12))


def k08():
    """line k2 by a hair: a ring of nine, told as held by an end of two single carbons, is led over it and no wall is met"""
    T = theirs(); top = len(FRAMES) - 1; J, near, low, step = said(*nine(0))[0], 9., 9., 0.; same = True; last = None
    for t in np.linspace(0, top, 40 * top + 1):
        n, P = nine(t); X = np.array(P)
        if on("long_step") and t > 6: X[8:17] += v(1.2, 0, 0)
        d = np.linalg.norm(X[:, None] - X[None], axis=-1); R = d[np.ix_([*range(8), 17, 18], range(8, 17))]; near = min(near, R.min()); step = max(step, 0 if last is None else np.abs(X - last).max()); last = X
        if abs(t * 4 - round(t * 4)) < 1e-9: q = said(n, list(X)); same &= q[0] == J and not q[2]
    a, b = asked(*nine(0)), asked(*nine(top)); W = [T.words_of(drawn(*nine(t))).thread if s[0] != "!" else None for t, s in ((0, a), (top, b))]; wall = float(T.wall(6, 6, "pressed")) ** .5 * .00529177; clear = same and near > wall and step < .2
    return clear and told("k2, ring of nine", bool(W[0]) and W[1] == [] and a != b, not W[0] and W[1] == []), "ring to rod never nearer than %.3f A, wall %.3f; joins kept, none pressed: %s; 'held' at the start: %s, at the end: %s" % (near, wall, same, bool(W[0]), bool(W[1]))


# own small sums, trial: a molecule's best energy (units of 2625.5 kJ/mol) with one turn held, all else let go; HF, 6-31G (ester), 6-31G* (thiol)
ESTER, THIOL = {0: -305.720156, 15: -305.719894, 30: -305.720319, 45: -305.720349, 60: -305.719102}, {0: -437.696234, 60: -437.698466}


def k09():
    """walls told though the ridge is under the page's own 3 kT, and things that still lie on one"""
    kt = 2625.5 / (8.314462618e-3 * 310); e = (max(ESTER[0], ESTER[15]) - min(ESTER.values())) * kt; h = (THIOL[0] - THIOL[60]) * kt; fat = many(middle_ester(0)); cut = {"[2.2]paracyclophane": many(cyclophane()), "a ring of four carbons and an oxygen": many(oxolane(0))}
    an = many(anilide(90)), asked(*anilide(80)) == asked(*anilide(-80)); cu = most(blood_copper(), .04, 40); t = turns(thiol())["t8"] == 2
    if on("high_ridge"): e += 4
    ok = e < 1 and 2 < h < 3 and told("t8, a fat's middle ester", fat > 1, fat == 1) and told("t8, S-H", t, not t) and told("on a wall still: cage, ring, anilide, blood's copper", min(cut.values()) > 1 and an[0] > 2 and an[1] and cu < 36, max(cut.values()) == 1 and an[0] == 1 and not an[1] and cu == 40)
    return ok, "a fat's middle ester: ridge %.1f kT where its hydrogen passes the acid, %d strings; S-H: %.1f kT; shaken: %s; an anilide with iodine: %d strings, left and right one: %s; blood's copper (132 degrees beside 135): the same in %d of 40" % (e, fat, h, cut, *an, cu)


NEAR = {"three points": (.263, .293, .368, .261, 1.832, 1.767), "five points": (.345, .391, .456, .336, 1.738, 1.628)}      # a water: near the wall at 340/35, 350/30, 370/37, the least of all; ties at the new wall, at the old


def frames(files):
    """own waters, if they are at hand: for each hydrogen and each other water how far and how far off the line"""
    R, A, N = [], [], 0
    for f in files:
        p = next((p for p in (os.path.join(d, f) for d in (os.environ.get("OWNWATERS", ""), os.path.join(HERE, "..", "T", "work"))) if os.path.exists(p)), None)
        if not p: return None
        L = open(p).read().split("\n"); i = 0
        while i < len(L) and L[i].startswith("F"):
            n, b = int(L[i].split()[1]), float(L[i].split()[2]); x = np.array([l.split() for l in L[i + 1:i + 1 + 3 * n]], float).reshape(n, 3, 3); i += 1 + 3 * n; N += n
            d = x[None, :, 0] - x[:, None, 0]; d -= b * np.rint(d / b); r = np.sqrt((d ** 2).sum(-1)); np.fill_diagonal(r, 99)
            for h in (1, 2): u = x[:, h] - x[:, 0]; u /= np.linalg.norm(u, axis=1)[:, None]; a = np.degrees(np.arccos(np.clip((d * u[:, None]).sum(-1) / r, -1, 1))); m = r < 4.6; R.append(r[m]); A.append(a[m])
    return np.concatenate(R), np.concatenate(A), N


def k10():
    """the tie's wall at 340 pm and 35 degrees has nearly the fewest beside it, by my own waters of both kinds"""
    out, ok = [], True; AC = math.degrees(math.acos(math.sqrt(2 / 3)))
    for k, fs in (("three points", ("w1.xyz", "w2.xyz", "w3.xyz")), ("five points", ("m1.xyz", "m2.xyz"))):
        q, seen = frames(fs), list(NEAR[k])
        if q:
            R, A, N = q; near = lambda r, a: float((abs(np.maximum((R - r) / .1, (A - a) / 5)) < 1).sum() / N); seen = [near(3.4, AC), near(3.5, 30), near(3.7, 36.87), min(near(r, a) for r in np.arange(3.1, 3.81, .05) for a in range(26, 45)), float(((R < 3.4) & (A < AC)).sum() / N), float(((R < 3.5) & (A < 30)).sum() / N)]
            ok &= all(abs(x - y) < .002 for x, y in zip(seen, NEAR[k]))
        if on("old_wall"): seen[0] = seen[1]
        ok &= seen[0] < 1.04 * seen[3] and seen[0] < seen[1] < seen[2]; out.append("%s%s: %.3f at the new wall, %.3f at the old, %.3f at 370/37, the least of all %.3f; ties %.2f (%.2f before)" % (k, "" if q else " (as recorded)", *seen))
    return ok and abs(float(theirs().wall(8, 8, "tie")) ** .5 * .529177 - 340) < 1, "; ".join(out)


def count(hands=.643, ties=1.832 / 1.767, second=.031 * 9):
    """bits of a body by 939's prices (READ): a water's ties 6.7 bits at the old wall, grown as my own waters' ties; who leans on two; fat, protein, small things, sugar; links, rings"""
    return 1.4e27 * (6.7 * ties + second + hands) + 1.2e27 + 6.6e26 + 5e26 + 4e25 + 1.1e26 + 3e25 + 5e24


def k11():
    """the count, 1.4e28, and the range 1.2 to 1.6e28"""
    c = count(hands=1.42 if on("old_hand") else .643); side = count(.643 + .3)
    return 1.30e28 < c < 1.38e28 and 1.35e28 < side < 1.45e28, "by my own sum %.2e, the page's 1.36e28; with one taken hydrogen's side %.2e; both inside 1.2 to 1.6e28" % (c, side)


def k12():
    """line t2's sign is blind to the mirror, t2b's isn't (whole numbers; the proof is in CheckTable998.lean)"""
    rnd = random.Random(7); dot, det = theirs().dot, theirs().det; side = lambda e, p, q: dot(e, e) * dot(p, q) - dot(e, p) * dot(e, q)
    for _ in range(4000):
        e, p, q = (tuple(rnd.randint(-99, 99) for _ in range(3)) for _ in range(3)); m = (lambda x: x) if on("no_glass") else (lambda x: (x[0], x[1], -x[2])); E, A, B = m(e), m(p), m(q)
        if side(e, p, q) != side(E, A, B) or det(e, p, q) != -det(E, A, B): return False, "fails at %s" % ((e, p, q),)
    return True, "4000 drawings"


# ------------------------------------------------------------------ small changes to the page's program, tried in a copy held in memory
CHANGES = [
    ("all(s.Z[x] in (1, 8, 9, 17, 35, 53) or (s.Z[x], len(s.S[x])) in ((6, 4), (7, 3)) for x in s.S[v]))","all(s.Z[x] in (1, 9, 17, 35, 53) or (s.Z[x], len(s.S[x])) in ((8, 2), (6, 4), (7, 3)) for x in s.S[v]))"),
    ("return sum(bool(o) and all(s.Z[y] > 1 for y in o) for o in out)","return sum(.5 if all(s.Z[y] in (7, 8, 9) for y in o) else 1 for o in out if o and all(s.Z[y] > 1 for y in o))"),
    ("if None not in (ca, cb) and ca + cb or 2 in (ca, cb): out.append","big = lambda q: any(s.Z[x] > 1 < len(s.S[x]) for x in q)\n                if None not in (ca, cb) and ca + cb >= 1 or ca == 2 and big(B) or cb == 2 and big(A): out.append"),
    ("any(s.Z[e] == 8 and not heavy(q) for e, q in ((a, A), (b, B)))","any(s.Z[e] in (8, 16) and not heavy(q) for e, q in ((a, A), (b, B)))"),
    ("                elif s.Z[a] == 6:\n","                elif s.Z[a] == 6 and len(A) > 1:\n"),
    ("            else: out.append((\"t8\", \"o\", a, b, A, B))","            elif any(s.Z[e] == 8 and any(s.flat(x) and any(s._stiff(x, y) == 3 for y in s.S[x]) for x in q) for e, q in ((a, A), (b, B))): out.append((\"t8\", \"o\", a, b, heavy(A), heavy(B)))\n            else: out.append((\"t8\", \"o\", a, b, A, B))"),
]
REACHES = {"r.Al": "229", "r.Li": "242", "k2": "0.86"}


def tried(m=[]):
    """the page's program with CHANGES and REACHES worked in; a change whose old words are gone is passed over"""
    if not m:
        T = theirs(); t = open(T.__file__, encoding="utf-8").read(); done = 0
        for a, b in CHANGES if not on("no_changes") else []: done += t.count(a) == 1; t = t.replace(a, b) if t.count(a) == 1 else t
        M = type(sys)("table_998_tried"); M.__file__ = T.__file__; sys.modules["table_998_tried"] = M; exec(compile(t, T.__file__, "exec"), M.__dict__)
        for k, x in REACHES.items():
            if k in M.table() and not on("no_changes"): M.table()[k]["number"] = x
        m.append((M, done))
    return m[0]


def k13():
    """the changes I propose, tried: each new fault goes, each old point stays mended"""
    M, done = tried([]); real = theirs(); theirs.__defaults__[0][:] = [M]
    try:
        bad = [k for k, q in (("thyroid", thyroid()), ("vitamin E", vitamin_e()), ("flat by a tie", flat_by_a_tie()), ("methyl nitrate", methyl_nitrate()), ("nitroethane", nitroethane()), ("middle ester", middle_ester(0)), ("cages", octane_cage()), ("blood's iron", haem(.36))) if not steady(q)]
        bad += [k for k, a, b in (("rings", upright_rings(90), upright_rings(-90)), ("screw", screw(1), screw(-1)), ("nitrogen", small_nitrogen(1), small_nitrogen(-1)), ("marked shell", marked_cage(1), marked_cage(-1))) if asked(*a) == asked(*b)]
        bad += ["cyclohexyne"] * (asked(*six_with_three())[0] == "!") + ["S-H"] * (turns(thiol())["t8"] != 1) + ["aluminium"] * (said(*metal("Al", "fcc", 4.05, 1))[0] != {"AlAl": 36}) + ["ring of nine"] * (asked(*nine(0))[0] != "!") + ["fork"] * (asked(*forked_rod(0)) != asked(*forked_rod(20.)))
    finally: theirs.__defaults__[0][:] = [real]
    return not bad, "%d changes worked in%s" % (done, "; not right: %s" % bad if bad else "; seventeen drawings as they should be")


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13]
COPIES = {"long_iron": k01, "same_hand": k02, "one_cage": k03, "no_hydroxyl": k04, "bent_nitrate": k05, "benzene_for_it": k06, "tight_block": k07, "long_step": k08, "high_ridge": k09, "old_wall": k10, "old_hand": k11, "no_glass": k12, "no_changes": k13}


def words(path):
    """the page's form: 75 lines of 121 characters, tables excepted; each old text once in its file; no model's name"""
    L = open(path, encoding="utf-8").read().rstrip("\n").split("\n"); text = [l for l in L if not l.startswith("|")]; bad = ["%d: %d long" % (i, len(l)) for i, l in enumerate(L, 1) if len(l) > 121 and not l.startswith("|")]
    if len(text) > 75: bad.append("%d lines" % len(text))
    for l in L:
        m = re.match(r"\| \*\*In `([^`]+)`[^|]*\*\* \| (.*) \|$", l)
        if not m or "«" not in m.group(2): continue
        f = next((os.path.join(d, m.group(1)) for d in (os.path.join(HERE, "..", "..", "T", "W"), os.path.join(HERE, "..", "..", "F", "C"), HERE, os.path.join(HERE, ".."), os.path.join(HERE, "..", "lemmas"), os.environ.get("DOCKET", "")) if d and os.path.exists(os.path.join(d, m.group(1)))), None)
        if not f: bad.append("no file " + m.group(1)); continue
        t = open(f, encoding="utf-8").read()
        for p in re.split(r"(?<=»)(?: \([^()]*\))? · (?=«)", m.group(2)):
            o = re.match(r"«([^«»]*)» → «([^«»]*)»", p)
            if not o: bad.append("form: " + p[:60]); continue
            if t.count(o.group(1).replace("¦", "|")) != 1: bad.append("%s holds %d times: %s" % (m.group(1), t.count(o.group(1).replace("¦", "|")), o.group(1)[:60]))
    last = next((i for i, l in enumerate(L) if l.startswith("**For M, in plain words.**")), None)
    if last is None or "?" in "\n".join(L[last:]) or len(" ".join(L[last:]).split()) > 105: bad.append("last paragraph")
    return bad, len(text), len(" ".join(L[last:]).split()) - 5 if last is not None else 0


def main():
    a = sys.argv[1:]
    if a[:1] == ["--words"]: r = words(a[1]); print("\n".join(r[0]) or "WORDS GOOD", r[1:]); return bool(r[0])
    t = time.time(); bad = 0
    if a[:1] == ["--mutants"]:
        for b, c in COPIES.items():
            BUG.clear(); BUG.add(b); u = time.time()
            try: ok = c()[0]
            except Exception as e: ok = False
            bad += ok; print("broken copy %-12s %s %s  [%.1f s]" % (b, c.__name__, "SLIPPED THROUGH" if ok else "caught", time.time() - u), flush=True)
    else:
        for c in CHECKS: u = time.time(); ok, s = c(); bad += not ok; print("%s %s %s\n        %s  [%.1f s]" % ("ok  " if ok else "BAD ", c.__name__, c.__doc__.split("\n")[0], s, time.time() - u), flush=True)
    if STATE and a[:1] != ["--mutants"]: print("new points: " + "; ".join("%s: %s" % e for e in STATE.items()))
    print("ALL GOOD" if not bad else "%d BAD" % bad, "%.0f s" % (time.time() - t)); return bool(bad)


if __name__ == "__main__": sys.exit(main())
