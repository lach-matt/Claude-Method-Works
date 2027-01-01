#!/usr/bin/env python3
"""check_links_998.py -- second reading of LINKS-998.md (a code that names links, knots and turns; rows ENCODE and R3)
Page: CHECK-LINKS-998.md.  Own code; links_998.py is only run as it stands (found beside this file, in ../../S0, or where
LINKS998 points) and attacked.  CheckLinks998.lean has the row in its general form and the bridge to print.

exact:    k01 to k04 (whole numbers and fractions), k05, k06, k07 on what they run over
computed: k08 (one box of 939's simulated water, by closed rings and not by ties)
estimate: k09, k10 | recalled: iron in a body, bends of a fat, what a body has of small rings
Run: --selftest | --mutants | --words PAGE
"""
import base64
import itertools
import math
import os
import random
import re
import sys
import time
import zlib
from collections import Counter, defaultdict
from fractions import Fraction as F

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
BUG = set(); on = BUG.__contains__


def theirs(m=[]):
    if not m:
        for d in (os.environ.get("LINKS998", ""), HERE, os.path.join(HERE, "..", "..", "S0")):
            if d and os.path.exists(os.path.join(d, "links_998.py")): sys.path.insert(0, d); break
        m.append(__import__("links_998"))
    return m[0]


dot = lambda a, b: sum(x * y for x, y in zip(a, b))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
det = lambda a, b, c: dot(a, cross(b, c))


# ------------------------------------------------------------------ the bridge to print
def nearest(a, b, c, d):
    """the shortest way between two sticks, as a vector, in fractions: inside both, or from an end to the other stick"""
    u, v, w = sub(b, a), sub(d, c), sub(a, c); uu, vv, uv = dot(u, u), dot(v, v), dot(u, v); D = uu * vv - uv * uv; best = []
    at = lambda s, t: tuple(w[i] + s * u[i] - t * v[i] for i in range(3))
    if D:
        s, t = F(uv * dot(v, w) - vv * dot(u, w), D), F(uu * dot(v, w) - uv * dot(u, w), D)
        if 0 <= s <= 1 and 0 <= t <= 1: best.append(at(s, t))
    clip = lambda x: min(F(1), max(F(0), x))
    for s in (0, 1): best.append(at(F(s), clip(F(dot(v, at(s, 0)), vv))))
    for t in (0, 1): best.append(at(clip(F(-dot(u, at(0, t)), uu)), F(t)))
    return min(best, key=lambda x: dot(x, x))


def k01():
    """two sticks are more than w apart just when some direction n, shorter than 1, has n.(a - b) > w for all four pairs
    of ends; so 'for every two points of them' goes, and each wall is a plain P > 0, that is P t t = 1 for some t"""
    rnd = random.Random(1); far = n = 0
    for _ in range(3000):
        a, b, c, d = [tuple(rnd.randint(-5, 5) for _ in range(3)) for _ in range(4)]
        if a == b or c == d: continue
        g = nearest(a, b, c, d); gg = dot(g, g); ends = [dot(g, sub(p, q)) for p in (a, b) for q in (c, d)]
        if on("short_way"): ends = [x - 1 for x in ends]
        if gg: n += 1; far += all(x >= gg for x in ends)            # with n = g/|g|: n.(a - b) >= |g| for all four
        else:                                                        # they touch: no direction parts them
            far += not any(all(dot(m, sub(p, q)) > 0 for p in (a, b) for q in (c, d))
                           for m in itertools.product((-2, -1, 0, 1, 2), repeat=3)); n += 1
    return far == n, "%d pairs of sticks" % n


# ------------------------------------------------------------------ the wall at an atom
def sq(a): return dot(a, a)


def spread(arms):
    """the least of (distance of two ends)^2 over (arm)^2, arms of like length"""
    return min(F(sq(sub(a, b)), sq(a)) for a, b in itertools.combinations(arms, 2))


TETRA = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
OCTA = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
THREE = [(1, 1, 0), (1, 0, 1)]                                       # 60 degrees: two ring arms in a ring of three


def k02():
    """a wall of 1.42 arms at an atom lets the plain four-armed atom in, and shuts out every atom of five arms or more,
    every ring of three and every ring of four"""
    wall = F(142, 100) ** 2 if not on("low_wall") else F(99, 100)
    rnd = random.Random(2); five = 0.0
    for _ in range(40):                                              # five arms pushed apart as far as they go
        P = [[rnd.gauss(0, 1) for _ in range(3)] for _ in range(5)]; step = .2
        for it in range(500):
            P = [[x / math.sqrt(dot(p, p)) for x in p] for p in P]
            i, j = min(itertools.combinations(range(5), 2), key=lambda e: math.dist(P[e[0]], P[e[1]]))
            e = [x - y for x, y in zip(P[i], P[j])]; s = step * .99 ** it
            P[i] = [x + s * y for x, y in zip(P[i], e)]; P[j] = [x - s * y for x, y in zip(P[j], e)]
        P = [[x / math.sqrt(dot(p, p)) for x in p] for p in P]
        five = max(five, min(math.dist(p, q) for p, q in itertools.combinations(P, 2)))
    four = 0                                                         # rings of four in space: one corner is 90 or less
    for _ in range(4000):
        q = [tuple(rnd.randint(-9, 9) for _ in range(3)) for _ in range(4)]
        if len(set(q)) == 4: four += all(dot(sub(q[i - 1], q[i]), sub(q[(i + 1) % 4], q[i])) < 0 for i in range(4))
    return spread(TETRA) > wall > spread(OCTA) == 2 and spread(THREE) == 1 < wall and five < 2 ** .5 + 1e-6 and not four, \
        "four arms %.3f, six %.3f, a ring of three %.3f, five at the best %.4f" % tuple([math.sqrt(x) for x in (spread(TETRA), 2, 1)] + [five])


def volume(e): return det(sub(e[1], e[0]), sub(e[2], e[0]), sub(e[3], e[0]))


def k03():
    """the wall that does it: the four ends never lie in one plane (the room between them keeps its sign).  The atoms of
    a ring of three and of a ring of four are in; the mirror image is on the other side; turning never gets it across"""
    ring3 = [(1, 1, 0), (1, -1, 0), (-1, 0, 1), (-1, 0, -1)]         # two ring arms, two others across
    ring4 = [(1, 0, 0), (0, 1, 0), (-1, -1, 2), (-1, -1, -2)]
    good = all(volume(e) != 0 for e in (TETRA, ring3, ring4))
    for e in (TETRA, ring3, ring4):
        m = [(x, y, -z) for x, y, z in e]; good &= volume(m) == -volume(e)
        for p in itertools.permutations(range(3)):                   # all 24 turns of a cube
            for s in itertools.product((1, -1), repeat=3):
                sign = (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) * s[0] * s[1] * s[2]
                if sign == 1 or on("mirror_too"): good &= volume([tuple(s[i] * v[p[i]] for i in range(3)) for v in e]) == volume(e)
    flat = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
    return good and volume(flat) == 0, "a flat four-armed atom (platinum, copper) needs a line of its own in the table"


def k04():
    """an electron twice as heavy halves every length (Coulomb's law, nuclei at rest).  A table in metres then shuts out
    the very same body; a table in shares of the place's own atom width doesn't see it.  Over R3's window (the cores' masses, 0.90 to 1.03 of ours) a mean length moves by 2 in 1,000 at most"""
    shift = max(abs(.031 * (m ** -.5 - 1)) for m in (.90, 1.03))     # 3.1 in 100 of a hydrogen pair's length: exactcopy.py, X1
    joins = {"O-H": (F(96, 100), F(529, 1000)), "C-C": (F(154, 100), F(529, 1000))}; ok = []
    for m in (F(1, 2), F(1), F(2)):
        for L, a in joins.values():
            lo, hi, unit = F(8, 10) * L, F(12, 10) * L, (F(1) if on("in_metres") else a / m / a)
            ok.append((lo < L / m / unit < hi, lo < L / m < hi))
    return all(x for x, _ in ok) and not all(y for _, y in ok) and shift < .002, \
        "in metres %d of %d stay in the table; in R3's window %.2f in 1,000" % (sum(y for _, y in ok), len(ok), 1000 * shift)


# ------------------------------------------------------------------ their program, attacked
def k05():
    """the program gives one string to unlike things, without a word: a ring on a rod and off it, a noose and a plain
    loop, the two sides of a stiff join, CH3 with an electron more or less; loops that lie on each other are 'linked'"""
    L = theirs(); ring = L.ring8(L.SQUARE); rod = (*L.smiles("CC(C)(C)CCCCCC(C)(C)C"), None); w = lambda t: "".join(L.write(t))
    on_it, off = [ring, (*rod, [(1, 1, -2), (1, 1, 3)])], [ring, (*rod, [(9, 9, -2), (9, 9, 3)])]
    n = 8; tail = lambda path: ([6] * (n + 5), [(i, (i + 1) % n, 1) for i in range(n)] + [(0, 8, 1)] + [(8 + i, 9 + i, 1) for i in range(4)], {},
                                list(range(n)), path)
    import inspect
    told = inspect.getsource(L.spell) + inspect.getsource(L.write)
    flat = w([L.ring8(L.SQUARE), L.ring8(L.SQUARE)]) == w(L.things()["two rings linked"])        # one loop twice on one spot
    butene = L.smiles("CC=CC"); methyl = ([6, 1, 1, 1], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], {})
    same = w(on_it) == w(off) if not on("trust") else w(on_it) != w(off)
    return same and flat and "side" not in told and "charge" not in told and len(butene + methyl) == 6 and \
        len(L.write([tail(L.SQUARE)])[1]) == 1, "rod on/off, noose, sides, charge, loops on one spot"


def k06():
    """what it does well: cholesterol and its mirror image, each of its centres turned; knots of five crossings and their
    mirror images; two links it must tell from two loose rings; one link in far drawings"""
    L = theirs(); ch = L.smiles(L.CHOLESTEROL); c = L.spell(*ch)[0]; rnd = random.Random(6)
    hands = {L.spell(*L.other_hand(ch, v))[0] for v in ch[2]} - {c}; B = lambda w, m: L.write([L.ring8(P) for P in L.braid(w, m)])[1]
    five = [B((1,) * 5, 2), B((-1,) * 5, 2), B((1, 1, 1, 2, -1, 2), 3), B((-1, -1, -1, -2, 1, -2), 3)]
    far = B((1, 1, 1, 1, 1, 2), 3) == five[0] and B((2, -1, 2, 1, 1, 1), 3) == five[2]
    wh = L.braid((1, -2, 1, -2, -2), 3); w = L.write([L.ring8(P) for P in wh])[1]; loose = B((1, -1), 2); borr = B((1, -2) * 3, 3)
    P = L.look_from(L.bent(wh, 900, rnd), 7); far &= L.write([L.ring8(p) for p in P])[1] == w
    try: B((1,) * 7, 2); aloud = False
    except AssertionError: aloud = True
    if on("blind"): w = loose
    return len(hands) == 8 and L.spell(*L.other_hand(ch))[0] != c and len(set(five)) == 4 and far and aloud and \
        len({w, loose, borr, B((1, 1), 2)}) == 4 and loose == "1" and lk(wh) == [0] == sorted(set(lk(L.braid((1, -2) * 3, 3)))), \
        "%d centres of cholesterol with a hand; strings of %s bits" % (len(hands), [len(x) for x in five + [w, borr]])


# ------------------------------------------------------------------ own marks: links from the drawing in space
LOOK = ((1000, 37, 211), (-41, 1000, 133), (-200, -130, 1000))      # a look a little aslant; its volume is above nought


def passes(paths):
    """every crossing as seen along LOOK: (loop, stick, how far along) for the upper and the lower, and the sign"""
    R = [[tuple(dot(r, p) for r in LOOK) for p in P] for P in paths]; S = [(l, i, P[i], P[(i + 1) % len(P)]) for l, P in enumerate(R) for i in range(len(P))]
    out = []
    for (l, i, a, b), (m, j, c, d) in itertools.combinations(S, 2):
        u, v, w = sub(b, a), sub(d, c), sub(c, a); D = u[0] * v[1] - u[1] * v[0]
        if not D or l == m and (j - i) % len(R[l]) in (1, len(R[l]) - 1): continue
        s, t = F(w[0] * v[1] - w[1] * v[0], D), F(w[0] * u[1] - w[1] * u[0], D)
        if 0 < s < 1 and 0 < t < 1:
            up = a[2] + s * u[2] > c[2] + t * v[2]; x, y = (l, i, s), (m, j, t)
            out.append((x, y, 1 if D > 0 else -1) if up else (y, x, -1 if D > 0 else 1))
    return out


def lk(paths):
    t = Counter({e: 0 for e in itertools.combinations(range(len(paths)), 2)})
    for (l, *_), (m, *_), s in passes(paths):
        if l != m: t[min(l, m), max(l, m)] += s
    return sorted(abs(v) // 2 for v in t.values())


def bracket(paths):
    """Kauffman's bracket, set right by the crossings of each loop with itself: a mark of the link, whichever way its loops
    are followed"""
    cr = passes(paths); at = defaultdict(list)
    for k, (o, u, _) in enumerate(cr): at[o[0]].append((o[1:], k, 1)); at[u[0]].append((u[1:], k, 0))
    ends, e, bare = [[0] * 4 for _ in cr], 0, 0
    for l in range(len(paths)):
        seq = sorted(at[l]); bare += not seq
        for i, (_, k, over) in enumerate(seq):
            a, b = e + i, e + (i + 1) % len(seq); pos = cr[k][2] > 0
            if not over: ends[k][0], ends[k][2] = a, b
            elif pos: ends[k][3], ends[k][1] = a, b
            else: ends[k][1], ends[k][3] = a, b
        e += len(seq)
    state = {frozenset(): {0: 1}}
    add = lambda p, q, s, n: [q.__setitem__(x + s, q.get(x + s, 0) + n * c) for x, c in p.items()]

    def join(pairs, a, b):
        """tie label a to label b: returns the pairs and whether a loop closed"""
        d = dict(pairs); d.update({y: x for x, y in pairs})
        if a == b: return pairs, 1
        x, y = d.get(a), d.get(b); gone = {z for z in (a, b, x, y) if z is not None}
        if x == b: return frozenset(p for p in pairs if not {*p} & gone), 1
        return frozenset([p for p in pairs if not {*p} & gone] + [tuple(sorted((a if x is None else x, b if y is None else y)))]), 0
    for a, b, c, d in ends:
        new = {}
        for pairs, poly in state.items():
            for s, two in ((1, ((a, b), (c, d))), (-1, ((a, d), (b, c)))) if not on("other_cut") else ((1, ((a, d), (b, c))), (-1, ((a, b), (c, d)))):
                q, loops = pairs, 0
                for x, y in two: q, r = join(q, x, y); loops += r
                p = poly
                for _ in range(loops):
                    t = {}; add(p, t, 2, -1); add(p, t, -2, -1); p = t
                add(p, new.setdefault(q, {}), s, 1)
        state = new
    p = state.get(frozenset(), {0: 1})
    for _ in range(bare):
        t = {}; add(p, t, 2, -1); add(p, t, -2, -1); p = t
    w = sum(s for o, u, s in cr if o[0] == u[0])
    return tuple(sorted((x - 3 * w, c * (-1) ** (w % 2)) for x, c in p.items() if c)), tuple(lk(paths))


def k07():
    """closed plaits of three strands, up to five crossings, thrown at random: whenever two get one string, my own marks
    (worked out from the drawing in space) agree; and one link bent keeps its mark"""
    L = theirs(); rnd = random.Random(7); by, back, n = defaultdict(set), defaultdict(set), 0
    for _ in range(90):
        w = tuple(rnd.choice((1, -1, 2, -2)) for _ in range(rnd.randint(2, 5))); P = L.braid(w, 3)
        try: s = "".join(L.write([L.ring8(p) for p in P]))
        except AssertionError: continue
        if on("one_for_all"): s = s[:9]
        m = bracket(P); by[s].add(m); back[m].add(s); n += 1
    P = L.braid((1, -2, 1, -2, -2), 3); m = bracket(P); good = all(bracket(L.bent(P, 250, rnd)) == m for _ in range(2)) and bracket(L.mirror(P)) != m
    return good and all(len(v) == 1 for v in by.values()), "%d plaits, %d strings, %d marks; a mark with two strings: %d" % (
        n, len(by), len(back), sum(len(v) > 1 for v in back.values()))


# ------------------------------------------------------------------ the count
def k08(memo={}):
    """one box of simulated water: closed rings of ties that go through each other (share no water), rings of up to ten"""
    import numpy as np
    n, A = 1000, 31.112689; v = np.frombuffer(zlib.decompress(base64.b85decode(theirs().BOX)), "<u2").astype(int); O = v[:3 * n].reshape(n, 3) * .01
    E = [tuple(map(int, e)) for e in v[3 * n:].reshape(-1, 2)]; near = [set() for _ in range(n)]; K = 10; D = [{} for _ in range(n)]
    for a, b in E: near[a].add(b); near[b].add(a)
    for s in range(n):
        D[s][s] = 0; q = [s]
        for u in q:
            if D[s][u] < K // 2 + 1:
                for w in near[u]:
                    if w not in D[s]: D[s][w] = D[s][u] + 1; q.append(w)
    go = lambda a, b: (lambda x: x - A * np.round(x / A))(O[b] - O[a]); rings = []

    def grow(p):
        m = len(p)
        for w in near[p[-1]]:
            if w == p[0] and m > 2 and p[1] < p[-1]:
                if all(D[p[i]].get(p[j]) == min(i - j, m - i + j) for i in range(m) for j in range(i)): rings.append(p)
            elif w > p[0] and w not in p and m < K and D[p[0]].get(w, 99) <= min(m, K - m) and not any(w in near[x] for x in p[1:-1]): grow(p + (w,))
    for a in range(n): grow((a,))
    num = {e: i for i, e in enumerate(E)}; B = np.array([O[a] for a, b in E]); V = np.array([go(a, b) for a, b in E]); has = defaultdict(list)
    for k, p in enumerate(rings):
        for a, b in zip(p, p[1:] + p[:1]): has[num.get((a, b), num.get((b, a)))].append(k)
    links = set()
    for k, p in enumerate(rings):
        P = [O[p[0]]]
        for a, b in zip(p, p[1:]): P.append(P[-1] + go(a, b))
        if np.abs(P[-1] + go(p[-1], p[0]) - P[0]).max() > 1e-6: continue
        P = np.array(P); c = P.mean(0); a0 = B + V / 2 - c; a0 = a0 - A * np.round(a0 / A) - V / 2; hit = np.zeros(len(E), int)
        for u, w in zip(P - c, np.roll(P, -1, 0) - c):
            N = np.cross(u, w); t = V @ N; t[abs(t) < 1e-12] = 1e-12; k_ = -(a0 @ N) / t; X = a0 + k_[:, None] * V; nn = N @ N
            x, y = np.cross(X, w) @ N / nn, np.cross(u, X) @ N / nn
            hit += ((k_ > 0) & (k_ < 1) & (x >= 0) & (y >= 0) & (x + y <= 1)) * np.sign(t).astype(int)
        for j in {j for e in np.nonzero(hit)[0] for j in has[e]}:
            q = rings[j]
            if {*q} & {*p} and not on("shared_too"): continue
            if sum(hit[num[a, b]] if (a, b) in num else -hit[num[b, a]] for a, b in zip(q, q[1:] + q[:1])): links.add((min(j, k), max(j, k)))
    knots = []                                                       # pairs that share a tie are one and the same event
    ties = lambda k: {frozenset(e) for e in zip(rings[k], rings[k][1:] + rings[k][:1])}
    for a, b in sorted(links):
        t = ties(a) | ties(b); old = [x for x in knots if x & t]; knots = [x for x in knots if not x & t] + [t.union(*old)]
    memo["events"] = len(knots); loose = sum(not x for x in near)
    return len(links) == 5 and len(knots) == 3 and loose == 0 and sum(len(x) == 5 for x in near) == 72, "%d rings, %d linked pairs in %d places; waters without a tie: %d" % (len(rings), len(links), len(knots), loose)


WATERS, UNITS, FAT, N939, LOW, HIGH = 1.4e27, 5.7e25, 9.2e24, 1.4e28, 1.2e28, 1.6e28              # READ: LINKS-998, 939, 702


def count():
    """own road, least, likely, most.  Water: to say which waters have such a place costs log2(1/share) + 1.44 each, and 5
    more for which ring and way.  Protein: half the side groups look into water; the mouth of the cage round one is one of
    its 12 to 20 faces, or is settled by the rest.  Fibre and chains: a top, one bit each.  DNA: a top, a bit a pair"""
    q = .003; one = lambda q: q * (math.log2(1 / q) + 1.44 + 5)
    return {"water": (WATERS * one(.001), WATERS * one(q), WATERS * one(.006)), "protein": (0, UNITS * .5 * 1.5, UNITS * math.log2(20)),
            "fibre": (0, 1e23, UNITS * .1 * 4), "chains": (0, 1e22, 1.4e23 * 5), "DNA": (0, 2e20, 3e12 * 6.4e9)}


def k09():
    """the count by my own road: between 1 and 30 in 1,000, likeliest some 7; 1.4e28 stays in its range"""
    c = count(); tot = [sum(v[i] for v in c.values()) for i in range(3)]; share = [1000 * t / N939 for t in tot]
    if on("heavy"): tot[2] += 4e27
    return 1 <= share[0] < 2.5 and 5 < share[1] < 10 and 20 < share[2] < 31 and LOW < N939 + tot[0] < N939 + tot[2] < HIGH and c["DNA"][2] < 1e-5 * N939, \
        "in all %.2g, %.2g, %.2g; in 1,000: %.1f, %.1f, %.0f" % (*tot, *share)


def k10():
    """what the rule leaves out and 1.4e28 holds: how each loose join of a fat is turned; and what charge and sense cost"""
    lie = -sum(p * math.log2(p) for p in (.6, .2, .2)); fat = 3 * (15 * lie) + 9 * 1.2; out = FAT * fat, FAT * 85
    links = sum(v[1] for v in count().values()); iron = 4.2 / 55.85 * 6.022e23; top = iron * (1 + 3) if not on("dear") else 1e27
    return 60 < fat < 90 and out[0] > 5 * links and top < 2e-5 * N939, \
        "a fat %.0f bits, in a body %.1e to %.1e, %.0f to %.0f times the links; iron %.1e atoms, charge and sense %.1e at the most" % (
            fat, *out, out[0] / links, out[1] / links, iron, top)


CHECKS = (k01, k02, k03, k04, k05, k06, k07, k08, k09, k10)
MUTANTS = dict(short_way=k01, low_wall=k02, mirror_too=k03, in_metres=k04, trust=k05, blind=k06, one_for_all=k07, other_cut=k07, shared_too=k08, heavy=k09, dear=k10)


def words(path):
    t = open(path, encoding="utf-8").read(); lines = t.rstrip("\n").split("\n"); n = sum(not l.startswith("|") for l in lines); good = n <= 70
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]; last = t.split("**For M, in plain words.**")[1]
    roots = [HERE, os.path.join(HERE, "..", "..", "S0"), os.path.join(HERE, "..", "..", "P"), os.environ.get("DOCKET68", ".")]
    for names, cell in re.findall(r"^\| \*\*In `([^`]+)`(?:, proposed)?:\*\* \| (.*) \|$", t, re.M):
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", cell):
            f = next((os.path.join(r, names) for r in roots if os.path.exists(os.path.join(r, names))), None)
            k = open(f, encoding="utf-8").read().count(old.replace("¦", "|")) if f else -1; good &= k == 1
            print(("ok   " if k == 1 else "FAIL ") + "%s: «%s» %d" % (names, old[:70], k))
        good &= cell.count("«") == cell.count("»") == 2 * cell.count("» → «")
    print("%d lines beside the tables (70), too long %s, last part %d words (120)" % (n, long_, len(last.split())))
    return good and not long_ and len(last.split()) <= 120 and "?" not in last


def main():
    arg = sys.argv[1:]; good, t0 = True, time.time()
    if "--words" in arg: good = words(arg[arg.index("--words") + 1])
    elif "--mutants" in arg:
        for name, f in MUTANTS.items():
            BUG.clear(); BUG.add(name)
            try: bad = f()[0]
            except Exception as e: bad = False
            good &= not bad; print("broken copy %-12s %s %s" % (name, f.__name__, "NOT caught" if bad else "caught"), flush=True)
        BUG.clear()
    else:
        for f in CHECKS:
            t = time.time(); ok, say = f(); good &= bool(ok)
            print("%s %s %s\n        %s  [%.1f s]" % ("ok  " if ok else "FAIL", f.__name__, " ".join(f.__doc__.split()), say, time.time() - t), flush=True)
    print("ALL GOOD" if good else "NOT GOOD", "%.0f s" % (time.time() - t0)); return 0 if good else 1


if __name__ == "__main__": sys.exit(main())
