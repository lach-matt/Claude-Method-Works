#!/usr/bin/env python3
"""check_rubik_818.py: a second reader's own sums on RUBIK-818.md (items 818, 820).  Beside CHECK-RUBIK-818.md.

Own roads: sympy's permutation groups for every count of turns; a tie of odd and even orders for the threads; Fourier
sums for the copies' shield; a net of conductors, folded by Kirchhoff's rule, for one wave.
A place = (z, w1, w2, w3), each -1, 0, 1; kinds, turns, 694 (our plane's sides keep) and 667 (six copies) as there.
  exact      C1 to C7, C9, C10, C12, C15    computed   C8, C11 (a grid)    READ   C13, M's words in the rulings file
  assumed    638's shape, thin like walls at right angles
Closed here: how a joint is chosen, how a share is found or read.  Nothing is summed through a last edge (484).
Usage: --selftest, --mutants (one a check, each must be caught).  numpy, scipy, sympy beside the stdlib.
"""
import math
import os
import re
import sys
from collections import Counter
from itertools import combinations, permutations, product

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from sympy.combinatorics import Permutation, PermutationGroup

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULINGS = os.path.join(HERE, "M-RULINGS-2026-10-03.md")
F, C, lg = math.factorial, math.comb, math.log2
P4 = list(product((-1, 0, 1), repeat=4))
MID = [p for p in P4 if p[0] == 0]
WAYS = [(pm, s) for pm in permutations(range(4)) for s in product((1, -1), repeat=4) if pm[0] == 0]


def act(g, p):
    return tuple(s * p[i] for i, s in zip(*g))


def right(g):
    """a turn and no mirror"""
    pm, s = g
    return (-1) ** sum(pm[a] > pm[b] for a, b in combinations(range(4), 2)) * math.prod(s) == 1


def gravity(g):
    return right(g)


def r694(g):
    return right(g) and g[1][0] == 1


def r667(g):
    return r694(g) and g[0] == (0, 1, 2, 3)


def turns(P, allow, axes, what="place"):
    """each turn of all beyond one sheet, as a permutation of places, of stickers, or of places with their way round"""
    ds = [tuple(s * (j == i) for j in range(4)) for i in range(4) for s in (1, -1)]
    pts = {"place": [(p, None) for p in P], "facing": [(p, d) for p in P for d in ds],
           "seen": [(p, d) for p in P for d in ds if sum(a * b for a, b in zip(p, d)) == 1]}[what]
    ix = {q: i for i, q in enumerate(pts)}
    G = set()
    for i, side in product(axes, (1, -1)):
        for g in WAYS:
            if g[0][i] == i and g[1][i] == 1 and allow(g):
                G.add(tuple(ix[(act(g, p), d and act(g, d))] if p[i] == side else ix[(p, d)] for p, d in pts))
    return pts, sorted(G - {tuple(range(len(pts)))})


def order(G):
    return PermutationGroup([Permutation(list(g)) for g in G]).order()


def held(p):
    return p[0] != 0, sum(x != 0 for x in p[1:])


# what a region must keep if it is to lie elsewhere at rest: gravity: its kind; 694: its side too; 667: its walls too
KEEP = {"gravity": held, "694": lambda p: (p[0], held(p)), "667": lambda p: (p[0], tuple(x != 0 for x in p[1:]))}


def likes(rule):
    return Counter(KEEP[rule](p) for p in P4)


def c1(m=0):
    """our plane's 27: the ordinary cube only if its sides keep (694) and gravity alone must fit"""
    a = {(r, w): order(turns(MID, f, (1, 2, 3), w)[1]) for r, f in (("694", r694 if not m else gravity),
                                                                    ("667", r667)) for w in ("place", "seen")}
    free = order(turns(MID, gravity, (1, 2, 3), "seen")[1])
    way = order(turns(MID, r694, (1, 2, 3), "facing")[1])
    allo = F(8) * 3 ** 8 * F(12) * 2 ** 12
    ok = a["694", "seen"] == 43252003274489856000 and allo == 12 * a["694", "seen"] and a["667", "seen"] == 663552 \
        and a["694", "place"] == F(8) * F(12) // 2 and way == 2048 * a["694", "seen"] and free == 768 * a["694", "seen"]
    return ok, "694: %.4e seen, 1 in %d, %.2e with each way round; six copies: %d; sides free to trade: %.1e" \
        % (a["694", "seen"], allo // a["694", "seen"], way, a["667", "seen"], free)


def c2(m=0):
    """81 = three such cubes, two of them free to turn as one, but for a tie of 1 in 4 (694); by gravity 3.0e58"""
    cube = F(8) * F(12) // 2
    a = order(turns(P4, r694, (0, 1, 2, 3))[1])
    g = order(turns(P4, gravity, (0, 1, 2, 3))[1])
    h = order(turns(P4, r667, (0, 1, 2, 3))[1])
    return a == 24 ** 2 * cube ** 3 // (4 if not m else 1) and abs(g / 3.0023e58 - 1) < 1e-3 \
        and abs(h / 6.958e11 - 1) < 1e-3, \
        "694: %.4e = 24^2 (8! 12!/2)^3 / 4; gravity %.2e = 2^%.1f; six copies %.2e" % (a, g, lg(g), h)


def c3(m=0):
    """all there are (820) under each rule, and how many families turns leave apart"""
    al = {r: math.prod(F(n) for n in likes(r).values()) for r in KEEP}
    re_ = {"gravity": order(turns(P4, gravity, (0, 1, 2, 3))[1]), "694": order(turns(P4, r694, (0, 1, 2, 3))[1]),
           "667": order(turns(P4, r667, (0, 1, 2, 3))[1])}
    fam = {r: al[r] // re_[r] for r in al}
    pat = C(12, 6) * C(24, 12) * C(16, 8)
    ok = abs(al["gravity"] / 1.729e62 - 1) < 1e-3 and fam["gravity"] == (5760 if not m else 96) and all(
        al[r] % re_[r] == 0 for r in al) and abs(al["694"] / 2.689e48 - 1) < 1e-3 and abs(al["667"] / 8.865e28 - 1) \
        < 1e-3 and pat == 32157498653280
    return ok, "; ".join("%s %.1e = 2^%.1f, families %.4g" % (r, al[r], lg(al[r]), fam[r]) for r in al) \
        + "; sides alone %.1e" % pat


def c4(m=0):
    """bits: one region, the most over any cut, under each rule; by turns 62.9 from the odd/even rules of the turns"""
    one = {r: sorted({round(lg(n), 1) for n in likes(r).values()}) for r in KEEP}
    top = {r: sum(lg(C(n, n // 2)) for n in likes(r).values()) for r in KEEP}
    G = turns(P4, gravity, (0, 1, 2, 3))[1]
    kinds = [k for k, n in likes("gravity").items() if n > 6]
    n = [likes("gravity")[k] for k in kinds]
    V = {(0,) * 5}
    for g in G:
        v = []
        for k in kinds:
            o = [i for i, p in enumerate(P4) if held(p) == k]
            v.append(Permutation([o.index(g[i]) for i in o]).parity())
        V |= {tuple((a + b) % 2 for a, b in zip(v, u)) for u in V}

    def frac(w):
        return sum(all(b or not a for a, b in zip(v, w)) for v in V) / 2 ** sum(w)
    grid = 0                                                               # all 646,425 cuts gone through
    for x in n:
        grid = np.add.outer(grid, [lg(C(x, y)) for y in range(x + 1)])
    three = [[0 if y < 2 else 2 if x - y < 2 else 1 for y in range(x + 1)] for x in n]
    T = np.zeros((3,) * 5)
    for q in product(range(3), repeat=5):
        T[q] = lg(len(V) / 32 / frac([y > 0 for y in q]) / frac([y < 2 for y in q]))
    best = float((grid + T[np.ix_(*three)]).max())
    ok = len(V) == 8 and abs(best - 62.85) < .01 and np.allclose([top[r] for r in KEEP],
                                                                 [66.17, 60.91 if not m else 66.17, 50.65], atol=.01)
    return ok, "turns %.1f; all: gravity %.1f, 694 %.1f, six copies %.1f; one region: 694 %s, copies %s" \
        % (best, top["gravity"], top["694"], top["667"], one["694"], one["667"])


def sums(arr, k):
    """the even sum over arrangements: thread between places 0 and 1; bits between the first k places and the rest"""
    n = len(arr[0])
    rho, rows, cols, ent = Counter(), {}, {}, []
    by = {}
    for g in arr:
        by.setdefault(g[2:], []).append(g[:2])
        ent.append((rows.setdefault(g[:k], len(rows)), cols.setdefault(g[k:], len(cols))))
    for q in by.values():
        for a, b in product(q, q):
            rho[(a[0], b[1], b[0], a[1])] += 1 / len(arr)                  # one of the two turned about
    M = np.zeros((n * n, n * n))
    for (a, b, c, d), x in rho.items():
        M[a * n + b, c * n + d] += x
    S = np.zeros((len(rows), len(cols)))
    for a, b in ent:
        S[a, b] = len(arr) ** -.5
    p = np.linalg.svd(S, compute_uv=False) ** 2
    return float(abs(np.linalg.eigvalsh(M)).sum()), float(-sum(x * lg(x) for x in p if x > 1e-12))


def c5(m=0):
    """two kinds of three, odd in one only with odd in the other (as turns do) or free: who shares with whom?"""
    sg = lambda q: sum(a > b for a, b in combinations(q, 2)) % 2
    allo = [a + tuple(x + 3 for x in b) for a in permutations(range(3)) for b in permutations(range(3))]
    tied = [q for q in allo if m or sg(q[:3]) == sg(q[3:])]
    a, b = sums(allo, 3), sums(tied, 3)
    ok = np.allclose(a, (1 + 2 / 3, 0), atol=1e-9) and np.allclose(b, (1, 1), atol=1e-9)
    return ok, "all: like with like a thread (%.3f = 1 + 2/n), unlike kinds %.0f bits; turns: like %.3f, none; " \
        "unlike kinds %.0f bit" % (a[0], abs(a[1]), b[0], b[1])


def c6(m=0):
    """our plane's sides traded all at once: who holds the bit, and is it another arrangement at all?"""
    flip = lambda A: {(-p[0],) + p[1:]: r for p, r in A.items()}
    A = {p: p for p in P4}                                     # place: the region that lies there, named by its home
    B = flip(A)
    holders = [p for p in P4 if A[p] != B[p]]

    def inside(A):
        """said from within: where each region lies as seen from one of them, the upper depth"""
        up = [p for p, r in A.items() if r == (1, 0, 0, 0)][0][0]
        return frozenset((r, (p[0] * up,) + p[1:]) for p, r in A.items())
    same = inside(A) == inside(B)
    # a trade that isn't the whole: only what lies beyond one wall
    D = {p: (A[(-p[0],) + p[1:]] if p[1] == 1 else A[p]) for p in P4}
    part = inside(A) == inside(D)
    return len(holders) == (54 if not m else 81) and same and not part, \
        "%d of 81 hold it, we and our plane's 26 don't; from inside the same arrangement: %s; a part traded: %s" \
        % (len(holders), same, part)


def c7(m=0):
    """walls with unlike sides: 81 regions all unlike; a turned half carries one or two whole walls more"""
    names = len({p for p in P4})
    kinds = len(set(map(held, P4)))
    mis = {}
    for g in WAYS:
        if g[0][1] == 1 and g[1][1] == 1 and right(g) and g[1][0] == 1:
            n = set()
            for q in product((-1, 1), repeat=3):
                p = (q[0], 1) + q[1:]
                h = act(g, p)                                              # the signs that came to lie here
                if m:                                                      # names of the walls traded along: no turn
                    h = p
                n.add(sum(a != b for a, b in zip(h, p)))
            mis.setdefault("half" if g[0] == (0, 1, 2, 3) else "quarter", set()).update(n)
    out = []
    for l in (0.667e-9, 10.607e-6):
        l5 = (1.054571817e-34 * 6.6743e-11 / 299792458. ** 3 * l) ** (1 / 3)
        out += [3 * 299792458. ** 4 / (4 * math.pi * 6.6743e-11 * (k * l5) ** 2) for k in (1.53, 6)]
    return names == 81 and kinds == 8 and mis == {"half": {0, 2}, "quarter": {1}}, \
        "unlike: %d of 81 differ; quarter turn %s wall more, half %s; one wall %.0e to %.0e, %.0e to %.0e J a m^3" \
        % (names, mis.get("quarter"), max(mis["half"]), out[1], out[0], out[3], out[2])


def c8(m=0):
    """the six copies' shield at a joint of our plane, by Fourier sums over any pushes that heed who sits where"""
    rng = np.random.default_rng(818)
    t = np.arange(96) * 2 * math.pi / 96
    co = {k: rng.normal(size=(7, 7)) for k in ("side", "wall", "far")}
    three = rng.normal(size=(3, 3))
    got = Counter()
    for g in [g for g in WAYS if r694(g)]:
        pm = [g[0].index(i) for i in (1, 2, 3)] if not m else [1, 2, 3]
        cop = [(i, 0, 120 * i) for i in range(3)] + [(pm[i] - 1, 1, 120 * i + 180) for i in range(3)]
        c = [np.cos(t + math.radians(a)) for _, _, a in cop]
        V = 0
        for a, b in permutations(range(6), 2):
            k = "side" if cop[a][1] == cop[b][1] else "wall" if cop[a][0] == cop[b][0] else "far"
            V = V + sum(co[k][i, j] * c[a] ** i * c[b] ** j for i in range(7) for j in range(7) if i + j < 7)
        for a, b, d in permutations(range(6), 3):
            if cop[a][1] == cop[b][1] != cop[d][1] and cop[a][0] == cop[d][0]:
                V = V + sum(three[i, j] * c[a] ** (i + 1) * c[b] ** (j + 1) * c[d] for i in range(3) for j in range(3))
        f = abs(np.fft.rfft(V)) / 96
        got[int(np.nonzero(f[1:] > 1e-9)[0][0]) + 1] += 1
    return got == {6: 4, 3: 8, 2: 12}, "first push let in: how many of 24 joints: %s" % dict(got)


def c9(m=0):
    """141: turns leave each plane's regions in their plane; gravity fits any two arrangements; names want bits"""
    stay = all(P4[g[i]][0] == p[0] for ax in ((0,), (1, 2, 3)) for g in turns(P4, r694 if not m else gravity, ax)[1]
               for i, p in enumerate(P4))
    G = turns(P4, r694, (0, 1, 2, 3))[1]
    fits = all(held(P4[g[i]]) == held(p) for g in G for i, p in enumerate(P4))
    n = 43252003274489856000
    return stay and fits and abs(lg(n) - 65.23) < .01 and abs(lg(663552) - 19.34) < .01, \
        "each stays in its plane: %s; kinds always meet kinds: %s; a match by name of two 27s: %.1f bits, with the " \
        "six copies %.1f" % (stay, fits, lg(n), lg(663552))


def c10(m=0):
    """n's plane with ours, 135: eleven never move; the depth has a first push now"""
    P5 = [(z,) + w for z in range(-2, 3) for w in product((-1, 0, 1), repeat=3)]
    ix = {p: i for i, p in enumerate(P5)}
    sets = [(lambda p: p[0] == 2), (lambda p: p[0] <= 0), (lambda p: p[0] == -2)] if not m else []
    G = [[ix[act(g, p)] if t(p) else ix[p] for p in P5] for t in sets for g in WAYS if r694(g)]
    for i, s in product((1, 2, 3), (1, -1)):
        G += [[ix[act(g, p)] if p[i] == s else ix[p] for p in P5] for g in WAYS
              if r694(g) and g[0][i] == i and g[1][i] == 1]
    fix = [p for p in P5 if all(g[ix[p]] == ix[p] for g in G)]
    return len(fix) == 11, "never move: %d of 135" % len(fix)


def net(N, l=2.0, a=1.0, h=.5, mass=.3, at=(0, 0, 0, 0), fold=None):
    """a wave with a source as a net of conductors; fold: places of one voltage joined"""
    x = [i - (N - 1) / 2 for i in range(N)]
    Om = lambda q: 1 + h * abs(q[0]) / l + h * (abs(q[1]) + abs(q[2]) + abs(q[3])) / a
    name = fold or (lambda q: q)
    ix, R, K, X = {}, [], [], []
    src = Counter()
    for q in product(x, repeat=4):
        i = ix.setdefault(name(q), len(ix))
        R.append(i), K.append(i), X.append(mass * Om(q) ** -6)
        if all(abs(u - v) < 1 for u, v in zip(q, at)):
            src[i] += 1
        for d in range(4):
            if q[d] + 1 <= x[-1]:
                p = q[:d] + (q[d] + 1,) + q[d + 1:]
                j = ix.setdefault(name(p), len(ix))
                g = Om(tuple((u + v) / 2 for u, v in zip(p, q))) ** -6
                R += [i, j, i, j]
                K += [i, j, j, i]
                X += [g, g, -g, -g]
    n = len(ix)
    b = np.zeros(n)
    for i, v in src.items():
        b[i] = v
    v = spsolve(coo_matrix((X, (R, K)), shape=(n, n)).tocsc(), b)
    return n, float(sum(v[i] * w for i, w in src.items()) / sum(src.values()))


def c11(m=0):
    """one sum tried: the pull at our place of a source there, with all hidden ways, full and folded"""
    whole = lambda q: (abs(q[0]),) + tuple(sorted(map(abs, q[1:])))
    N = 6
    full, few = net(N), net(N, fold=whole)
    off = (2, 0, 0, 0) if not m else (0, 0, 0, 0)
    a, wrong = net(N, at=off), net(N, at=off, fold=whole)
    good = net(N, at=off, fold=lambda q: (q[0],) + tuple(sorted(map(abs, q[1:]))))
    left = {}
    for p in P4:
        left[held(p)] = sum(act(g, p) == p for g in WAYS)
    ok = abs(full[1] / few[1] - 1) < 1e-10 and few[0] == 30 and abs(a[1] / good[1] - 1) < 1e-10 \
        and abs(a[1] / wrong[1] - 1) > 1e-3
    return ok and left[(False, 0)] == 96 and left[(True, 0)] == 48 and left[(False, 1)] == 16, \
        "%d numbers for %d, pull %.6f both; source down the depth: %d numbers right, the 96 wrong by %.0f in 100; " \
        "ways left: us 96, depth %d, along a wall %d, elsewhere %s" % (
            few[0], full[0], few[1], good[0], 100 * abs(a[1] / wrong[1] - 1), left[(True, 0)], left[(False, 1)],
            sorted({v for k, v in left.items() if k[0] + k[1] > 1}))


def c12(m=0):
    """no first push sideways holds for 638 alone; with n's plane on one side the depth has one"""
    mats = {k: [np.array([[g[1][i] * (g[0][i] == j) for j in range(4)] for i in range(4)]) for g in WAYS
                if k == 96 or g[1][0] == 1] for k in (96, 48)}
    if m:
        mats[48] = mats[96]
    one = {k: round(sum(np.trace(M) for M in v) / len(v)) for k, v in mats.items()}
    two = {k: round(sum((np.trace(M) ** 2 + np.trace(M @ M)) / 2 for M in v) / len(v)) for k, v in mats.items()}
    return one == {96: 0, 48: 1} and two == {96: 2, 48: 2}, "first pushes: %s; second: %s" % (one, two)


SAID = {686: "Each cell/pixel of the bulk is a universe with its own unique combination of energy conditions",
        687: "Entanglement happens not between the same geometry in two positions, but two different geometries that "
             "mimic each other", 694: "Do you rule that a turned sign makes another cell? - yes",
        809: "unique to each universe even if more than one universe has the same value",
        126: "it is realized in the same place the position 1 occupies while the corridor exists",
        141: "their surfaces contain their own movements from within their own contained dimensions",
        821: "The bulk shifts its cells in rubiks shifts so that entanglement corridors can form",
        822: "this question can only ever apply to an observer in 8D, but yes"}


def c13(m=0):
    """M's words, each found under its own number"""
    t = open(RULINGS, encoding="utf-8").read()
    bad = []
    for n, w in SAID.items():
        a = re.search(r"^%d\. \*\*" % (n + (1 if m else 0)), t, re.M)
        b = a and re.search(r"^\d+\. \*\*", t[a.end():], re.M)
        body = re.sub(r"\s+", " ", (t[a.start():a.end() + b.start()] if b else t[a.start():]) if a else "")
        bad += [n] if w not in body else []
    return not bad, "%d sayings, not found: %s" % (len(SAID), bad)


def c14(m=0):
    """this reader's page: size and words"""
    t = open(os.path.join(HERE, "CHECK-RUBIK-818.md"), encoding="utf-8").read()
    L = t.rstrip("\n").split("\n") + [""] * (99 if m else 0)
    last = t.split("**For M, in plain words.**")[-1].strip().split("\n")
    miss = [w for w in ("663,552", "2.7e48", "60.9", "54 of the 81", "unique combination", "closed here")
            if w not in re.sub(r"\s+", " ", t)]
    return len(L) <= 74 and max(map(len, L)) <= 120 and len(last) <= 7 and not miss, \
        "%d lines, longest %d, last part %d, missing %s" % (len(L), max(map(len, L)), len(last), miss)


def c15(m=0):
    """1,048 of 2,025 trades in part leave the kinds; kinds under the 96 ways"""
    real = other = 0
    for x, y in combinations(P4, 2):
        lo, hi = tuple(map(min, x, y)), tuple(map(max, x, y))
        if m or {lo, hi} != {x, y}:
            real += 1
            other += Counter(map(held, (lo, hi))) != Counter(map(held, (x, y)))
    kinds = len({frozenset(act(g, p) for g in WAYS) for p in P4})
    return (real, other, kinds) == (2025, 1048, 8), "%d, %d; %d kinds" % (real, other, kinds)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15]


def main():
    mut = "--mutants" in sys.argv
    if not mut and "--selftest" not in sys.argv:
        print(__doc__)
        return 0
    bad = 0
    for f in CHECKS:
        try:
            ok, say = f(1) if mut else f()
        except Exception as e:
            ok, say = False, "%s: %s" % (type(e).__name__, e)
        ok = ok != mut
        bad += not ok
        print("%-4s %-6s %s" % (f.__name__.upper(), ("caught" if ok else "MISSED") if mut else "ok" if ok else "FAIL",
                                say), flush=True)
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
