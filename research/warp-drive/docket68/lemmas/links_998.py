#!/usr/bin/env python3
"""links_998.py -- a string that names links, knots and turns beside atoms, joins, hands and sides (item 998, sum S0)
Page: LINKS-998.md.  Own code, whole numbers only (but for s12, a count).  LinksCode.lean has the proof of "one string".

A thing here: molecules, each a list (element, joins strong or leaning, the hand) with at most one big loop, and each loop
drawn in space as a path of unit steps on a grid.  Its string: LIST, then HOW.
  LIST  each kind of molecule once, then how many.  Least over all orders; twins (like atoms on one atom) told as a count.
  HOW   for every clump of loops that can't be pulled apart the least "book": the loops lie on the spine of a book at n
        places, one leaf of the book for each of n arcs, and each leaf told as the two places it joins.
  A ladder (two strands, rung on rung, as DNA): one strand's book and one whole number, how often the strands go round.
  A thing held by width (a ring on a rod with stoppers): the least drawing in its room, s10.
Two books are one thing where the moves of arc presentations lead from one to the other (Cromwell; Dynnikov, math/0208153).
exact:     s01 to s11 on what they run over; in s05 that is every book of up to six leaves
computed:  s12 on one box of simulated water (939's recipe) | estimate: s13, the body | READ: 1.4e28 and the make-up (702, 939)
Not written: a molecule with several big loops in one clump (print has books for graphs: 1711.08116, 1412.2267).
Run: --selftest | --mutants | --words | nothing: the strings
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

BUG = set()
on = BUG.__contains__


# ------------------------------------------------------------------ whole numbers as bits
def gam(n):
    b = format(n + 1, "b")
    return "0" * (len(b) - 1) + b


class Bits:
    def __init__(s, t): s.t, s.i = t, 0

    def raw(s, w):
        s.i += w
        return int(s.t[s.i - w:s.i] or "0", 2)

    def gam(s):
        z = 0
        while s.t[s.i + z] == "0": z += 1
        s.i += z
        return s.raw(z + 1) - 1


def fix(k, m):
    """k out of m, in as few bits as will do for all m"""
    w = (m - 1).bit_length() if m > 1 else 0
    return format(k, "0%db" % w) if w else ""


def zig(k): return 2 * k if k >= 0 else -2 * k - 1
def zag(n): return n // 2 if n % 2 == 0 else -(n + 1) // 2


# ------------------------------------------------------------------ LIST: one molecule
# a molecule: Z, joins [(a, b, kind)], kind 1 strong, 2 leaning (a gives), 3 a mark along a loop; sense {atom: its four
# strongly joined neighbours in a right-handed order}
def odd(s): return sum(x > y for x, y in itertools.combinations(s, 2)) % 2


def slim(Z, joins, sense):
    """put each atom that hangs by one strong join on its bearer, as a count; a hand between twins needs no bit"""
    deg = Counter(x for a, b, _ in joins for x in (a, b))
    bear = {}
    for a, b, k in joins:
        for x, y in ((a, b), (b, a)):
            if k == 1 and deg[x] == 1 and (deg[y] > 1 or (deg[y] == 1 and (Z[y], -y) > (Z[x], -x))): bear[x] = y
    keep = [v for v in range(len(Z)) if v not in bear]
    hang = {v: sorted(Z[x] for x in bear if bear[x] == v) for v in keep}
    hands = {}
    for v, s in sense.items():
        mine = [x for x in s if x in bear]
        if len({Z[x] for x in mine}) == len(mine) or on("twins_kept"): hands[v] = s
    return keep, hang, bear, hands


def spell(Z, joins, sense):
    """the least string of one molecule, and the order of its kept atoms.  Like choices are tried once: where two orders
    give one string, the swap between them is a symmetry, and what a known symmetry makes alike isn't tried again"""
    keep, hang, bear, hands = slim(Z, joins, sense)
    at = {v: i for i, v in enumerate(keep)}
    n = len(keep)
    near = [[] for _ in range(n)]
    for a, b, k in joins:
        if a in at and b in at:
            near[at[a]].append((at[b], 1 if k == 1 else 2 * k)); near[at[b]].append((at[a], 1 if k == 1 else 2 * k + 1))

    def settle(col):
        while True:
            sig = [(col[v], tuple(sorted((k, col[u]) for u, k in near[v]))) for v in range(n)]
            rank = {s: i for i, s in enumerate(sorted(set(sig)))}
            new = [rank[s] for s in sig]
            if len(rank) == len(set(col)): return new
            col = new

    def write(col):
        order = sorted(range(n), key=col.__getitem__); pos = {v: i for i, v in enumerate(order)}
        out = gam(n)
        for i, v in enumerate(order):
            h = Counter(hang[keep[v]])
            out += gam(Z[keep[v]]) + gam(len(h)) + "".join(gam(z) + gam(c) for z, c in sorted(h.items()))
            back = sorted((i - pos[u], k) for u, k in near[v] if pos[u] < i)
            out += gam(len(back)) + "".join(gam(d - 1) + gam(k) for d, k in back)
        for i, v in enumerate(order):
            s = hands.get(keep[v])
            out += "0" if s is None else "1" + str(
                0 if on("no_hand") else odd([(0, pos[at[x]]) if x in at else (1, Z[x]) for x in s]))
        return out, order

    swaps, first = [], {}

    def same_orbit(a, done, fixed):
        seen, todo = {a}, [a]
        use = [g for g in swaps if all(g[x] == x for x in fixed)]
        while todo:
            x = todo.pop()
            if x in done: return True
            for g in use:
                if g[x] not in seen: seen.add(g[x]); todo.append(g[x])
        return False

    def go(col, fixed):
        col = settle(col)
        cells = defaultdict(list)
        for v in range(n): cells[col[v]].append(v)
        many = [c for c in cells if len(cells[c]) > 1]
        if not many:
            code, order = write(col)
            if code in first:
                g = [0] * n
                for x, y in zip(first[code], order): g[x] = y
                swaps.append(g)
            else: first[code] = order
            return code, order
        c = min(many, key=lambda c: (len(cells[c]), c)); best, done = None, []
        for v in cells[c]:
            if done and same_orbit(v, set(done), fixed): continue
            r = go([2 * x + (u != v) if x == c else 2 * x + 1 for u, x in enumerate(col)], fixed + [v])
            done.append(v)
            if best is None or (len(r[0]), r[0]) < (len(best[0]), best[0]): best = r
        return best
    start = [(Z[v], tuple(hang[v]), v in hands) for v in keep]
    rank = {s: i for i, s in enumerate(sorted(set(start)))}
    if on("any_order"): return write(list(range(n)))[0], [keep[v] for v in range(n)]
    code, order = go([rank[s] for s in start], [])
    return code, [keep[v] for v in order]


def unspell(B):
    """a molecule back: kept atoms first in the code's order, then what hangs on them"""
    n = B.gam(); Z, joins, hang = [], [], []
    for i in range(n):
        Z.append(B.gam()); hang.append([z for _ in range(B.gam()) for z, c in [(B.gam(), B.gam())] for _ in range(c)])
        for _ in range(B.gam()):
            d, k = B.gam() + 1, B.gam()
            joins.append((i, i - d, 1) if k == 1 else (i, i - d, k // 2) if k % 2 == 0 else (i - d, i, k // 2))
    for i in range(n):
        for z in hang[i]: joins.append((i, len(Z), 1)); Z.append(z)
    near, sense = defaultdict(list), {}
    for a, b, k in joins:
        if k == 1: near[a].append(b); near[b].append(a)
    for i in range(n):
        if B.raw(1):
            s = sorted((x for x in near[i] if x < n)) + sorted((x for x in near[i] if x >= n), key=Z.__getitem__)
            sense[i] = (s[1], s[0], *s[2:]) if B.raw(1) else tuple(s)
    return Z, joins, sense


# ------------------------------------------------------------------ HOW: books
# a book: a tuple of leaves (from, to, loop); each of the n places on the spine is left once and reached once
def book_of(paths):
    """from loops of unit steps on the grid (corner points, closed) to a book: looked at from above, a little aslant, so
    that no two sticks lie on each other; where a stick along x is over one along y both are bent a little"""
    H, V, nxt = {}, {}, {}                         # name: key of its height (or breadth), what level z it lies at
    runs, serial = [], itertools.count()
    for l, P in enumerate(paths):
        sticks = []
        m = len(P)
        for i in range(m):
            p, q = P[i], P[(i + 1) % m]; ax = [j for j in range(3) if p[j] != q[j]]
            assert len(ax) == 1
            if sticks and sticks[-1][0] == ax[0]: sticks[-1][2] = q
            else: sticks.append([ax[0], p, q])
        if len(sticks) > 1 and sticks[0][0] == sticks[-1][0]: sticks[0][1] = sticks.pop()[1]
        seq = []
        for a, p, q in sticks:
            t = next(serial)
            if a == 0: seq.append(("H", (p[1], p[2], t), p[2], t))
            elif a == 1: seq.append(("V", (p[0], p[2], t), p[2], t))
        full = []
        flat = [s for s in sticks if s[0] != 2]
        for i, s in enumerate(seq):
            full.append(s); u = seq[(i + 1) % len(seq)]
            if s[0] == u[0]:
                e = flat[i][2]; t = next(serial)
                full.append(("V", (e[0], e[2], t), e[2], t) if s[0] == "H" else ("H", (e[1], e[2], t), e[2], t))
        runs.append(full)
    # every stick with its reach
    allH, allV = [], []
    for l, full in enumerate(runs):
        for i, (k, key, z, t) in enumerate(full):
            a, b = full[i - 1][1], full[(i + 1) % len(full)][1]
            (allH if k == "H" else allV).append((key, min(a, b), max(a, b), z, t))
    bend = defaultdict(list)                       # where the flat one is over the upright one
    for hk, x1, x2, hz, ht in allH:
        for vk, y1, y2, vz, vt in allV:
            if x1 < vk < x2 and y1 < hk < y2 and (hz > vz) != on("over_under"):
                bend[ht].append((vk, vt)); bend[vt].append((hk, ht))
    for t in bend: bend[t].sort()
    leaves = []                                    # (breadth key, from height key, to height key, loop)
    for l, full in enumerate(runs):
        pts = []                                   # the path as heights and breadths in turn
        for i, (k, key, z, t) in enumerate(full):
            a, b = full[i - 1][1], full[(i + 1) % len(full)][1]
            cr = bend.get(t, [])
            ids = list(range(len(cr)))
            up = a < b
            seq = []
            for j in (ids if up else ids[::-1]):
                ok, ot = cr[j]; m = [x for x, y in bend[ot]].index(key)
                here, there = (2 * j, 2 * j + 2) if up else (2 * j + 2, 2 * j)
                if k == "H": seq += [("H", key + (-here,)), ("V", ok + (2 * m + 1,)), ("H", key + (-there,))]
                else: seq += [("V", key + (here,)), ("H", ok + (-(2 * m + 1),)), ("V", key + (there,))]
            if not seq: seq = [(k, key + (0,))]
            if pts and pts[-1] == seq[0]: seq = seq[1:]
            for s in seq:
                if not pts or pts[-1] != s: pts.append(s)
        for i, (k, key) in enumerate(pts):
            assert k != pts[i - 1][0]
            if k == "V": leaves.append((key, pts[i - 1][1], pts[(i + 1) % len(pts)][1], l))
    leaves.sort(); hs = {h: i for i, h in enumerate(sorted({x for f in leaves for x in f[1:3]}))}
    assert len(hs) == len(leaves)
    return tuple((hs[a], hs[b], l) for _, a, b, l in leaves)


def apart(a, b, c, d):
    """on a ring of places: c and d on one side of a and b"""
    lo, hi = min(a, b), max(a, b)
    return (lo < c < hi) == (lo < d < hi)


def shorter(bk):
    """every book with one leaf less that one pull gives: two neighbours on a leaf, or two leaves side by side at a place"""
    n = len(bk)
    size = Counter(l for _, _, l in bk)
    for k, (a, b, l) in enumerate(bk):
        if size[l] == 2: continue
        if (a - b) % n in (1, n - 1):              # a leaf between neighbouring places: shrink it away
            f = lambda x: x - (x > a)
            yield tuple((f(b) if x == a else f(x), f(b) if y == a else f(y), m) for j, (x, y, m) in enumerate(bk) if j != k)
        c, d, m = bk[(k + 1) % n]
        if l == m and len({a, b, c, d}) == 3:      # leaves side by side with a place in common: one leaf
            x, y, gone = (a, d, b) if b == c else (c, b, a)
            f = lambda q: q - (q > gone)
            out = [(f(p), f(q), r) for p, q, r in bk]; out[k] = (f(x), f(y), l); del out[(k + 1) % n]
            yield tuple(out)


def alike(bk):
    """every book of the same size that one swap gives: two leaves, or two places, side by side, whose arcs don't cross"""
    n = len(bk)
    for k in range(n):
        j = (k + 1) % n
        a, b, c, d = *bk[k][:2], *bk[j][:2]
        if len({a, b, c, d}) == 4 and (apart(a, b, c, d) or on("swap_all")):
            o = list(bk); o[k], o[j] = o[j], o[k]; yield tuple(o)
    at = [[] for _ in range(n)]
    for k, (a, b, _) in enumerate(bk): at[a].append(k); at[b].append(k)
    for i in range(n):
        j = (i + 1) % n
        if len({*at[i], *at[j]}) == 4 and apart(*at[i], *at[j]):
            f = {i: j, j: i}; yield tuple((f.get(a, a), f.get(b, b), l) for a, b, l in bk)


def longer(bk):
    """every book with one leaf more that undoes a pull: a place is split in two, with a short new leaf between them"""
    n = len(bk)
    for k, (a, b, l) in enumerate(bk):
        for up in (0, 1):                          # the leaf that reaches b, the new one, then the one that leaves b
            f = lambda x: x + (x > b)
            o = [(f(x) + (x == b and not up), f(y) + (x != b and y == b and up), m) for x, y, m in bk]
            for at in (k, k + 1): yield tuple(o[:at] + [(b + up, b + 1 - up, l)] + o[at:])


def turned(bk):
    """the least of all ways to begin: which leaf first, which place lowest"""
    n = len(bk); best = None
    for r in range(n):
        t = [((a + r) % n, (b + r) % n, l) for a, b, l in bk]; m = min(t)
        for k in range(n):
            if t[k] == m:
                c = tuple(t[k:] + t[:k])
                if best is None or c < best: best = c
    return best


def clumps(bk):
    """the loops of a book, sorted into clumps with no crossing between them, each with the book that is left for it"""
    loops = sorted({l for _, _, l in bk}); up = {l: l for l in loops}

    def top(x):
        while up[x] != x: x = up[x]
        return x
    for _, _, _, l, m, _ in crossings(bk): up[top(l)] = top(m)
    for c in sorted({top(l) for l in loops}):
        part = [f for f in bk if top(f[2]) == c]; hs = {h: i for i, h in enumerate(sorted({x for f in part for x in f[:2]}))}
        yield tuple((hs[a], hs[b], l) for a, b, l in part)


def crossings(bk):
    """(leaf, place, sign, loop over, loop under, goes up): a leaf passes over every arc along the spine that it meets"""
    at = defaultdict(dict)
    for k, (a, b, l) in enumerate(bk): at[b]["in"] = k; at[a]["out"] = k
    out = []
    for k, (a, b, l) in enumerate(bk):
        for h in range(min(a, b) + 1, max(a, b)):
            p, q = at[h]["in"], at[h]["out"]       # along the place: from the leaf that reaches it to the one that leaves
            if min(p, q) < k < max(p, q): out.append((k, h, (1 if b > a else -1) * (1 if p > q else -1), l, bk[p][2], b > a))
    return out


def shrink(bk, seed=998, most=6000):
    """pull and swap until no shorter book is found; a walk at first, then every book of that size within reach"""
    rnd = random.Random(seed)
    while True:
        s = next(shorter(bk), None)
        if s: bk = s; continue
        if len(bk) > 9:                            # a walk of swaps
            for _ in range(4000):
                c = list(alike(bk))
                if not c: break
                bk = rnd.choice(c); s = next(shorter(bk), None)
                if s: break
            if s: bk = s; continue
        seen, todo = {turned(bk)}, [turned(bk)]
        for x in todo:
            s = next(shorter(x), None)
            if s: break
            for y in alike(x):
                t = turned(y)
                if t not in seen and len(seen) < most: seen.add(t); todo.append(t)
        if s: bk = s; continue
        return bk, seen


def family(bk, most=60000):
    """every book as short as this one that is the same thing, as far as a detour by one leaf more leads.  Swaps alone
    don't do: the knot of four crossings has two books of six leaves that only meet by way of seven (found in s05)"""
    low, high = [turned(bk)], []; seen, wide = {low[0]}, set()
    if on("no_detour"): return shrink(bk)[1]
    while low or high:
        if low:
            x = low.pop(); more = [(turned(y), 0) for y in alike(x)] + [(turned(y), 1) for y in longer(x)]
        else:
            x = high.pop(); more = [(turned(y), 1) for y in alike(x)] + [(turned(y), 0) for y in shorter(x)]
        for y, up in more:
            if y not in (wide if up else seen): (wide if up else seen).add(y); (high if up else low).append(y)
        assert len(wide) < most, "too many books to look through"
    return seen


def page(bk, kinds, both):
    """a clump's book as bits: leaves, loops, which place each leaf joins to which, then each loop's kind and, where its
    two ways round differ, its way"""
    n = len(bk); pairs = {p: i for i, p in enumerate(itertools.combinations(range(n), 2))}
    out = gam(n) + "".join(fix(pairs[min(a, b), max(a, b)], len(pairs)) for a, b, _ in bk); seen = set()
    for a, b, l in bk:
        if l not in seen:
            seen.add(l); out += gam(kinds[l]) + ("" if both[l] else str(int(a > b)))
    return out


def unpage(B, oneway):
    n = B.gam(); pairs = list(itertools.combinations(range(n), 2)); w = (len(pairs) - 1).bit_length() if len(pairs) > 1 else 0
    raw = [pairs[B.raw(w)] for _ in range(n)]; out, kinds, l = [None] * n, [], 0
    for k in range(n):
        if out[k]: continue
        kind = B.gam(); kinds.append(kind); a, b = raw[k]
        if oneway[kind] and B.raw(1): a, b = b, a
        j = k
        while out[j] is None:
            out[j] = (a, b, l)
            j = next(i for i in range(n) if i != j and b in raw[i])
            a, b = b, raw[j][0] + raw[j][1] - b
        l += 1
    return tuple(out), kinds


def least_page(bk, kinds, both):
    bk, _ = shrink(bk)
    if on("first_found"): return page(bk, kinds, both), bk
    n = len(bk); best = None
    for x in family(bk):
        for r in range(n):
            t = tuple(((a + r) % n, (b + r) % n, l) for a, b, l in x)
            for k in range(n):
                if 0 in t[k][:2]:
                    s = page(t[k:] + t[:k], kinds, both)
                    if best is None or s < best[0]: best = s, t[k:] + t[:k]
    return best


# ------------------------------------------------------------------ the whole string
# a thing: [(Z, joins, sense, ring, path)]: ring the loop's atoms in order (or None), path its corner points, same way round
def write(thing):
    spelled = []
    for Z, joins, sense, ring, path in thing:
        if sum(k == 1 for *_, k in joins) - len(Z) + 1 > bool(ring): raise ValueError("a loop that no path was given for")
        code, order = spell(Z, joins, sense); both = True
        if ring:                                   # is the loop the same read backwards?
            mark = lambda r: spell(Z, joins + [(r[i - 1], r[i], 3) for i in range(len(r))], sense)[0]
            f, b = mark(ring), mark(ring[::-1]); both = f == b
            if (len(b), b) < (len(f), f): path = path[::-1]
        spelled.append((code, both, path if ring else None))
    kinds = sorted({(len(c), c) for c, _, _ in spelled}); num = {c: i for i, (_, c) in enumerate(kinds)}
    many = Counter(c for c, _, _ in spelled)
    out = gam(len(kinds)) + "".join(c + gam(many[c] - 1) for _, c in kinds)
    loops = [(num[c], both, p) for c, both, p in spelled if p]
    how = []
    if loops:
        todo = [book_of([p for _, _, p in loops])]
        while todo:
            small, seen = shrink(todo.pop())       # apart is apart when one picture shows it (Dynnikov: a swap away at most)
            parts = next((c for c in map(list, map(clumps, seen)) if len(c) > 1), None)
            if parts: todo += parts; continue
            if len(small) > 2 or len({l for *_, l in small}) > 1:
                how.append(least_page(small, {l: k for l, (k, _, _) in enumerate(loops)}, {l: b for l, (_, b, _) in enumerate(loops)})[0])
    how.sort(key=lambda s: (len(s), s))
    if on("no_how"): how = []
    return out, gam(len(how)) + "".join(how)


def read(bits):
    """molecules, how many of each, and the books"""
    B = Bits(bits); mols = []
    for _ in range(B.gam()): mols.append((unspell(B), B.gam() + 1))
    oneway = []
    for (Z, joins, sense), _ in mols:
        r = ring_of(Z, joins)
        mark = lambda r: spell(Z, joins + [(r[i - 1], r[i], 3) for i in range(len(r))], sense)[0]
        oneway.append(bool(r) and mark(r) != mark(r[::-1]))
    books = [unpage(B, oneway) for _ in range(B.gam())]
    return mols, books, B.i == len(bits)


def ring_of(Z, joins):
    """the one loop of a molecule, in the way its spelling calls forward (the lesser string when marked so)"""
    near = defaultdict(set)
    for a, b, k in joins: near[a].add(b); near[b].add(a)
    left = set(range(len(Z)))
    while True:
        out = [v for v in left if len(near[v] & left) < 2]
        if not out: break
        left -= set(out)
    if not left: return None
    r = [min(left)]
    while len(r) < len(left):
        c = [u for u in near[r[-1]] & left if u not in r]
        if not c: return None
        r.append(min(c))
    return r


def draw(mols, books):
    """a thing again, drawn on the grid from the string alone; clumps side by side"""
    thing, shift, left = [], 0, [n for _, n in mols]

    def add(k, path):
        (Z, joins, sense), _ = mols[k]; r = ring_of(Z, joins)
        if r:
            mark = lambda r: (lambda s: (len(s), s))(spell(Z, joins + [(r[i - 1], r[i], 3) for i in range(len(r))], sense)[0])
            if mark(r[::-1]) < mark(r): r = r[::-1]
        thing.append((Z, joins, sense, r, path)); left[k] -= 1
    for bk, kinds in books:
        for l, k in enumerate(kinds): add(k, walk(bk, l, shift))
        shift += 2 * len(bk) + 4
    for k in range(len(mols)):
        while left[k]:
            add(k, [(shift, 0, 0), (shift + 2, 0, 0), (shift + 2, 2, 0), (shift, 2, 0)]); shift += 6
    return thing


def walk(bk, l, shift=0):
    """loop l of a book as corner points: leaf k stands at x = 2k, one step up; place i lies at y = 2i, on the ground"""
    out = {a: (k, b) for k, (a, b, m) in enumerate(bk) if m == l}; a = a0 = min(out); P = []
    while True:
        k, b = out[a]; x = shift + 2 * k
        P += [(x, 2 * a, 0), (x, 2 * a, 1), (x, 2 * b, 1), (x, 2 * b, 0)]; a = b
        if a == a0: return P


# ------------------------------------------------------------------ what tells books apart for sure
def jones(bk):
    """the Jones polynomial of a book, as {power of A: whole number}, from all ways to cut its crossings"""
    cr = crossings(bk); idx = {(k, h): i for i, (k, h, *_) in enumerate(cr)}
    at = {a: k for k, (a, b, l) in enumerate(bk)}; ends = [[None] * 4 for _ in cr]; edge, bare = 0, 0       # N, E, S, W
    for a0 in sorted({min(a for a, _, m in bk if m == l) for *_, l in bk}):
        a, seq = a0, []
        while True:
            k = at[a]; b = bk[k][1]; q = at[b]
            seq += [(idx[k, h], 2, 0) if b > a else (idx[k, h], 0, 2) 
                    for h in (range(a + 1, b) if b > a else range(a - 1, b, -1)) if (k, h) in idx]
            seq += [(idx[j, b], 3, 1) if q > k else (idx[j, b], 1, 3)
                    for j in (range(k + 1, q) if q > k else range(k - 1, q, -1)) if (j, b) in idx]
            a = b
            if a == a0: break
        bare += not seq
        for i, (c, into, out) in enumerate(seq): ends[c][into] = edge + i; ends[c][out] = edge + (i + 1) % len(seq)
        edge += len(seq)
    tot = Counter()
    for s in range(1 << len(cr)):
        up = list(range(edge)); loops = edge + bare

        def top(x):
            while up[x] != x: up[x] = up[up[x]]; x = up[x]
            return x
        for i, (n, e, d, w) in enumerate(ends):
            for x, y in (((n, e), (d, w)) if s >> i & 1 else ((n, w), (d, e))):
                x, y = top(x), top(y)
                if x != y: up[x] = y; loops -= 1
        p = {2 * bin(s).count("1") - len(cr): 1}
        for _ in range(loops - 1):
            q = Counter()
            for e, c in p.items(): q[e + 2] -= c; q[e - 2] -= c
            p = q
        for e, c in p.items(): tot[e] += c
    w = sum(c[2] for c in cr)
    return tuple(sorted((e - 3 * w, c * (-1) ** (w % 2)) for e, c in tot.items() if c))


def round_each_other(bk):
    """how often loop goes round loop: half the signs of their crossings"""
    t = Counter()
    for _, _, s, l, m, _ in crossings(bk):
        if l != m: t[min(l, m), max(l, m)] += s
    assert all(v % 2 == 0 for v in t.values())
    return {k: v // 2 for k, v in t.items() if v}


# ------------------------------------------------------------------ drawings
def units(P):
    out = []
    for p, q in zip(P, P[1:] + P[:1]):
        d = [(y > x) - (y < x) for x, y in zip(p, q)]; r = p
        while r != q: out.append(r); r = tuple(x + e for x, e in zip(r, d))
    return out


def bent(paths, steps, rnd):
    """push single sticks over single free squares of the grid: nothing is broken, nothing passes through anything"""
    paths = [units(P) for P in paths]; used = {p for P in paths for p in P}
    for _ in range(steps):
        P = rnd.choice(paths); i = rnd.randrange(len(P)); m = len(P); p, q = P[i], P[(i + 1) % m]
        ax = next(j for j in range(3) if p[j] != q[j]); j = rnd.choice([x for x in range(3) if x != ax]); e = rnd.choice((1, -1))
        a, b = [tuple(v + e * (x == j) for x, v in enumerate(r)) for r in (p, q)]; before, after = P[i - 1], P[(i + 2) % m]
        if before == a and after == b:
            if m == 4: continue
            new = [(i, None), ((i + 1) % m, None)]
        elif before == a and b not in used: new = [(i, b)]
        elif after == b and a not in used: new = [((i + 1) % m, a)]
        elif a not in used and b not in used and m < 60:
            P[i + 1:i + 1] = [a, b]; used |= {a, b}; continue
        else: continue
        for k, v in new:
            used.discard(P[k]); P[k] = v
            if v: used.add(v)
        P[:] = [v for v in P if v]
        if on("pass_through"): used = set(paths[0])
    return paths


def braid(word, m):
    """strands side by side, plaited by word (+i: strand i over its right-hand neighbour) and closed round the outside"""
    s = [[(3 * j, 0, 0)] for j in range(m)]; who = list(range(m))
    for c, g in enumerate(word):
        i, z = abs(g) - 1, 1 if g > 0 else -1; x, y = 3 * i, 4 * c
        for j in range(m):
            P = s[who[j]]
            if j == i: P += [(x, y, z), (x, y + 2, z), (x + 3, y + 2, z), (x + 3, y + 4, z), (x + 3, y + 4, 0)]
            elif j == i + 1: P += [(x + 3, y + 2, 0), (x, y + 2, 0), (x, y + 4, 0)]
            else: P.append((3 * j, y + 4, 0))
        who[i], who[i + 1] = who[i + 1], who[i]
    T, out, done = 4 * len(word), [], set()
    end = {w: j for j, w in enumerate(who)}
    for j in range(m):
        if j in done: continue
        P, k = [], j
        while k not in done:
            done.add(k); e = end[k]; r = m - 1 - e
            P += s[k] + [(3 * e, T + 1 + r, 0), (3 * m + r, T + 1 + r, 0), (3 * m + r, -1 - r, 0), (3 * e, -1 - r, 0)]; k = e
        out.append([p for i, p in enumerate(P) if p != P[i - 1]])
    return out


def look_from(paths, k):
    """the same thing seen from another of the 24 sides of a cube (no mirror)"""
    p, s = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)
            if (-1) ** odd(p) * s[0] * s[1] * s[2] == 1][k]
    return [[tuple(s[i] * v[p[i]] for i in range(3)) for v in P] for P in paths]


def mirror(paths): return [[(x, y, -z) for x, y, z in P] for P in paths]


def bead_ring(n, path, mark=()):
    """a ring of n atoms of carbon, some of them another element, on that path"""
    return [dict(mark).get(i, 6) for i in range(n)], [(i, (i + 1) % n, 1) for i in range(n)], {}, list(range(n)), path


# ------------------------------------------------------------------ a ladder: two strands, rung on rung
def ladder(units_, one, two):
    """LIST of the whole, one strand's book, and how often the strands go round each other, both followed one way"""
    n = len(units_); Z = list(units_) + [{6: 7, 7: 6}.get(z, z) for z in units_]
    joins = [(s * n + i, s * n + (i + 1) % n, 1) for s in (0, 1) for i in range(n)] + [(i, n + i, 2) for i in range(n)]
    mark = lambda e: spell(Z, joins + [(s * n + i, s * n + (i + e) % n, 3) for s in (0, 1) for i in range(n)], {})[0]
    f, b = mark(1), mark(-1)                       # is the ladder the same read backwards?
    if (len(b), b) < (len(f), f): one, two = one[::-1], two[::-1]
    bk, _ = shrink(book_of([one])); axis = least_page(bk, {0: 0}, {0: f == b})[0] if len(bk) > 2 else gam(2)
    turns = round_each_other(book_of([one, two])).get((0, 1), 0)
    return gam(1) + spell(Z, joins, {})[0] + gam(0), axis + ("" if on("no_turns") else gam(zig(turns)))


def draw_ladder(how, oneway):
    """both strands from the string alone: the second runs beside the first, and circles it where turns are wanting"""
    B = Bits(how); bk = ((0, 1, 0), (1, 0, 0))
    if B.gam() > 2: B = Bits(how); bk, _ = unpage(B, [oneway])
    turns = zag(B.gam()); P = walk(bk, 0); s = 6
    near = lambda s: ([tuple(s * v for v in p) for p in P], [tuple(s * v + 1 for v in p) for p in P])
    want = turns - round_each_other(book_of(near(s))).get((0, 1), 0); s += 4 * abs(want); one, two = near(s)
    i = next(i for i in range(len(P)) if P[i][1] != P[(i + 1) % len(P)][1])
    (x, y, z), up = two[i], 1 if P[(i + 1) % len(P)][1] > P[i][1] else -1; extra = []; c = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    if want * up > 0: c = [c[0], c[3], c[2], c[1]]
    for t in range(4 * abs(want)):
        a, b = c[t % 4], c[(t + 1) % 4]; y += up; extra += [(x - 1 + a[0], y, z - 1 + a[1]), (x - 1 + b[0], y, z - 1 + b[1])]
    return one, two[:i + 1] + extra + two[i + 1:]


# ------------------------------------------------------------------ rooms: what is held by width
RING = {(x, y, 0) for x in range(3) for y in range(3) if (x, y) != (1, 1)}


def rod(stopped):
    """a rod five long through the middle; with stoppers its two ends are plates three wide"""
    return {(1, 1, z) for z in range(-2, 3)} | ({(x, y, z) for x in range(3) for y in range(3) for z in (-2, 2)} if stopped else set())


ROUND = {(x, 1, z) for x in (1, 2, 3) for z in (-1, 0, 1)} - {(2, 1, 0)}    # a like ring, upright, through the first


def room(shape, start, far=7):
    """all places the other gets to by steps of one, the ring held fast, nothing ever in the same spot.  A step sweeps just
    the cubes it leaves and the cubes it comes to, so nothing is passed through on the way (exact)"""
    free = lambda o: all((x + o[0], y + o[1], z + o[2]) not in RING for x, y, z in shape) or on("ghostly")
    assert free(start); seen, todo = {start}, [start]
    for o in todo:
        for i in range(3):
            for e in (1, -1):
                p = tuple(v + e * (i == j) for j, v in enumerate(o))
                if p not in seen and max(map(abs, p)) <= far and free(p): seen.add(p); todo.append(p)
    return seen


def room_string(shape, start):
    return min(("".join(gam(zig(v)) for v in o) for o in room(shape, start)), key=lambda s: (len(s), s))


# ------------------------------------------------------------------ a body
WATERS, UNITS, FAT, CODE, LOW, HIGH = 1.4e27, 5.7e25, 9.2e24, 1.4e28, 1.2e28, 1.6e28                # READ: 702, 939
BOXES = dict(waters=9000, rings=6812, through=15)        # trial: 939's simulated water, nine boxes, rings of up to 11 (work/thread.py)


def water_price(waters, rings, through, near=16):
    """bits a water: for each ring of a least set whether a tie goes through it, and for those which one and which way"""
    q = through / rings; h = -q * math.log2(q) - (1 - q) * math.log2(1 - q)
    return rings / waters * h + through / waters * (math.log2(near) + 1)


def body():
    """what the links, knots and turns of a body cost beside 1.4e28 bits: (what, how many, bits each: least, likely, most)"""
    w = water_price(**BOXES)
    return [("a tie of water through a ring of ties", WATERS, w, w, 2 * w),
            ("a side group of protein through a ring of water round it", UNITS, 0, 1, 5),
            ("three-stranded fibre: turns between ties", UNITS * .3 / 3, 0, .02, 8),
            ("protein chains: knot or noose not as its kind has it", UNITS / 400, 0, .1, 1),
            ("DNA's turns: one bit for each spool of 200 pairs, 3e12 cells", 3e12 * 6.4e9 / 200, 0, 1, 2),
            ("DNA's loops: turns, and what goes through them, 1e5 a cell", 3e12 * 1e5, 0, 10, 30),
            ("mitochondria's rings: turns, linked or not, 1e4 a cell", 3.7e13 * 1e4, 0, 6, 20),
            ("bags in bags, 1e5 a cell", 3.7e13 * 1e5, 0, 17, 20)]


# ------------------------------------------------------------------ things to write
SQUARE = [(0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0)]
THROUGH, BESIDE = [(1, 1, -1), (3, 1, -1), (3, 1, 1), (1, 1, 1)], [(5, 1, -1), (7, 1, -1), (7, 1, 1), (5, 1, 1)]
NOSE = ((0, 7), (2, 8))                            # two other atoms, so that a ring's two ways round are unlike


def ring8(path, mark=()): return bead_ring(8, path, mark)


def things():
    return {"two rings apart": [ring8(SQUARE), ring8(BESIDE)], "two rings linked": [ring8(SQUARE), ring8(THROUGH)],
            "two rings linked twice": [ring8(P) for P in braid((1,) * 4, 2)],
            "three rings in a row": [ring8(P) for P in braid((1, 1, 2, 2), 3)],
            "three rings, each through each": [ring8(P) for P in braid((1, 2) * 3, 3)],
            "one ring, plain": [ring8(SQUARE)], "one ring, knot of three": [ring8(braid((1, 1, 1), 2)[0])],
            "the same, seen in a mirror": [ring8(braid((-1, -1, -1), 2)[0])],
            "one ring, knot of four": [ring8(braid((1, -2, 1, -2), 3)[0])],
            "two one-way rings linked": [ring8(SQUARE, NOSE), ring8(THROUGH, NOSE)],
            "the same, one of them turned over": [ring8(SQUARE, NOSE), ring8(THROUGH[::-1], NOSE)]}


def whole(thing): return "".join(write(thing))


def on_paths(thing, paths): return [(*m[:4], P) for m, P in zip(thing, paths)]


def smiles(t):
    """a small reader: atoms, branches, ring numbers, =; hydrogens filled in"""
    Z, joins, left, back, last, k, open_ = [], [], [], [], None, 1, {}
    for c in t:
        if c == "(": back.append(last)
        elif c == ")": last = back.pop()
        elif c == "=": k = 2
        elif c.isdigit():
            if c in open_: a = open_.pop(c); joins.append((a, last, 1)); left[a] -= 1; left[last] -= 1
            else: open_[c] = last
        else:
            Z.append({"C": 6, "N": 7, "O": 8}[c]); left.append({"C": 4, "N": 3, "O": 2}[c])
            if last is not None: joins.append((last, len(Z) - 1, 1)); left[last] -= k; left[-1] -= k
            last, k = len(Z) - 1, 1
    for i in range(len(Z)):
        for _ in range(left[i]): joins.append((i, len(Z), 1)); Z.append(1)
    near = defaultdict(list)
    for a, b, _ in joins: near[a].append(b); near[b].append(a)
    return Z, joins, {i: tuple(near[i]) for i in near if len(near[i]) == 4}


CHOLESTEROL = "CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C"                                       # recalled


def starch(n):
    """n sugar units in a chain, each joined to the next, 21 atoms each and a water over"""
    s = "O"
    for i in range(n): s = "OC1C(O)C(O)C(%s)C(CO)O1".replace("1", str(i % 2 + 1)) % s
    return smiles(s)


def other_hand(m, where=None): return m[0], m[1], {v: (s[1], s[0], *s[2:]) if where in (None, v) else s for v, s in m[2].items()}


def shuffled(m, rnd):
    Z, joins, sense = m; p = list(range(len(Z))); rnd.shuffle(p); Y = [0] * len(Z)
    for v, z in enumerate(Z): Y[p[v]] = z
    turn = lambda s: [s[i] for i in rnd.choice([q for q in itertools.permutations(range(4)) if not odd(q)])]
    return Y, [(p[a], p[b], k) if k != 1 or rnd.random() < .5 else (p[b], p[a], k) for a, b, k in rnd.sample(joins, len(joins))], \
        {p[v]: tuple(p[x] for x in turn(s)) for v, s in sense.items()}


# ------------------------------------------------------------------ checks
def s01():
    """whole numbers come back from their bits, one after the other"""
    B = Bits("".join(gam(k) + gam(zig(-k)) for k in range(600)))
    return all(B.gam() == k and zag(B.gam()) == -k for k in range(600)) and B.i == len(B.t), B.i


def s02():
    """LIST is exact: on every way to join up to five atoms one string for one list, unlike for unlike, and back"""
    out, good = [], True
    for n in range(1, 6):
        pairs = list(itertools.combinations(range(n), 2)); a, b = {}, {}
        for s in range(1 << len(pairs)):
            J = [p for i, p in enumerate(pairs) if s >> i & 1]; Z = [6] * n
            if n < 5: Z[0] = 8
            slow = min(tuple(sorted(tuple(sorted((q[x], q[y]))) for x, y in J)) for q in itertools.permutations(range(n)) if n == 5 or q[0] == 0)
            c = spell(Z, [(x, y, 1) for x, y in J], {})[0]
            a.setdefault(slow, set()).add(c); b.setdefault(c, set()).add(slow)
            B = Bits(c); good &= spell(*unspell(B))[0] == c and B.i == len(c)
        good &= all(len(v) == 1 for v in a.values()) and all(len(v) == 1 for v in b.values()); out.append(len(b))
    return good and out[-1] == 34, out


def s03():
    """hands and leaning joins: the two hands of alanine differ, glycine has one string; a water on a water isn't HO- by H3O+"""
    ala, gly = smiles("NC(C)C(=O)O"), smiles("NCC(=O)O"); rnd = random.Random(3); c = lambda m: spell(*m)[0]
    tart = smiles("OC(=O)C(O)C(O)C(=O)O"); mid = [v for v in tart[2]]; forms = {c(tart), c(other_hand(tart)), c(other_hand(tart, mid[0])),
                                                                               c(other_hand(tart, mid[1]))}
    two, split = ([8, 1, 1, 8, 1, 1], [(0, 1, 1), (0, 2, 1), (3, 4, 1), (3, 5, 1), (1, 3, 2)], {}), \
        ([8, 1, 1, 8, 1, 1], [(0, 1, 2), (0, 2, 1), (3, 4, 1), (3, 5, 1), (1, 3, 1)], {})
    same = all(c(shuffled(m, rnd)) == c(m) for m in (ala, gly, tart, other_hand(ala), two, split) for _ in range(12))
    back = all(c(unspell(Bits(c(m)))) == c(m) for m in (ala, gly, tart, other_hand(ala), two, split))
    return same and back and c(ala) != c(other_hand(ala)) and c(gly) == c(other_hand(gly)) and len(forms) == 3 and c(two) != c(split), \
        (len(c(ala)), len(c(gly)), "three tartaric acids", len(c(two)))


def s04():
    """the large ones it stumbled over: cholesterol, a starch chain of forty units, in any order, with their hands"""
    rnd, out, good = random.Random(4), [], True
    for m in (smiles(CHOLESTEROL), starch(40)):
        t = time.time(); c = spell(*m)[0]; out += [(len(m[0]), len(c), "%.2f s" % (time.time() - t))]
        good &= all(spell(*shuffled(m, rnd))[0] == c for _ in range(3)) and spell(*unspell(Bits(c)))[0] == c != spell(*other_hand(m))[0]
        good &= Counter(m[0]) == ({6: 27, 1: 46, 8: 1} if len(out) == 1 else {6: 240, 1: 402, 8: 201})
    return good, out


def bare(bk): return tuple((a, b) for a, b, _ in bk)


def with_loops(f):
    to, num = dict(f), {}; n = 0
    for a, _ in f:
        if a not in num:
            while a not in num: num[a] = n; a = to[a]
            n += 1
    return tuple((a, b, num[a]) for a, b in f)


def s05():
    """HOW is exact on every book of up to six leaves: the moves sort them into 21 things, and 21 marks that no move can
    change (the Jones polynomial, how often loop goes round loop) tell the 21 apart"""
    norm = lambda f: bare(turned(tuple((a, b, 0) for a, b in f))); up = {}; rnd = random.Random(5)
    for n in range(2, 7):
        for s in itertools.permutations(range(1, n)):
            for u in itertools.permutations(range(n)):
                if u[0] and all(x != y for x, y in zip(s, u[1:])): f = norm(tuple(zip((0,) + s, u))); up[f] = f

    def top(x):
        while up[x] != x: up[x] = up[up[x]]; x = up[x]
        return x
    for f in list(up):
        for g in (alike, shorter):
            for y in g(with_loops(f)): up[top(norm(bare(y)))] = top(f)
    first = {}
    for f in up: r = top(f); first[r] = min(first.get(r, f), f, key=lambda g: (len(g), g))
    for f in first.values():
        bk = with_loops(f)
        if len(bk) == 6 and len(list(clumps(bk))) == 1:
            for y in family(bk): up[top(norm(bare(y)))] = top(f)
    sets = defaultdict(list)
    for f in up: sets[top(f)].append(f)
    mark = lambda f: (lambda bk: (jones(bk), tuple(sorted(round_each_other(bk).values())), max(l for *_, l in bk)))(with_loops(f))
    marks = [{mark(f) for f in rnd.sample(v, min(40, len(v)))} for v in sets.values()]
    return len(sets) == 21 == len(set().union(*marks)) and all(len(m) == 1 for m in marks), \
        "%d books, %d families by swaps and pulls, %d things, %d marks" % (len(up), len(first), len(sets), len(set().union(*marks)))


def s06():
    """two rings linked and the same two apart have one LIST and two strings; eleven things, eleven strings"""
    T = {k: write(v) for k, v in things().items()}; a, b = T["two rings apart"], T["two rings linked"]
    alone = len({x + y for x, y in T.values()}) == len(T)
    return a[0] == b[0] and a[1] != b[1] and alone, {k: (len(x), len(y)) for k, (x, y) in T.items()}


def s07():
    """bent at random (nothing broken, nothing passed through), seen from any side, told in any order: one string still"""
    rnd, good, n = random.Random(7), True, 0
    for k, th in things().items():
        c = whole(th)
        for r in range(5 if len(th) < 3 else 3):
            P = look_from(bent([m[4] for m in th], 400, rnd), rnd.randrange(24)); t = on_paths(th, P); rnd.shuffle(t)
            if r % 2: t = [(Z, J, S, R[::-1], Q[::-1]) for Z, J, S, R, Q in t]
            good &= whole(t) == c; n += 1
    a = things()
    sides = [whole(on_paths(a[k], mirror([m[4] for m in a[k]]))) == whole(a[k]) for k in
             ("one ring, knot of four", "two rings linked", "one ring, knot of three", "two one-way rings linked")]
    return good and sides == [True, True, False, False], "%d drawings; mirror alike: %s" % (n, sides)


def s08():
    """back: from the string alone a drawing on the grid, and from the drawing the same string"""
    good = True
    for k, th in things().items():
        c = whole(th); mols, books, all_ = read(c); good &= all_ and whole(draw(mols, books)) == c
    return good, "%d of %d" % (len(things()), len(things()))


def s09():
    """a ladder's turns: flat with two turns, or one turn and one kink in the ring, is one string; each other count another"""
    U = [6, 6, 7, 6, 7, 7, 6, 8]; lad = lambda w, m: "".join(ladder(U, *braid(w, m)))
    kink = (2, 1, 3, 2)
    flat, bentone, back = lad((1,) * 4, 2), lad(kink + (1, 1), 4), lad((-2, -1, -3, -2) + (1,) * 6, 4)
    others = {lad((e,) * (2 * k), 2) for k in range(1, 5) for e in (1, -1)}
    knot = lad((2, 1, 3, 2) * 3, 4); good = flat == bentone == back and len(others) == 8 and knot not in others
    plain = lambda w, m: {bare(turned(tuple((a, b, 0) for a, b, _ in x))) for x in family(shrink(book_of(braid(w, m)))[0])}
    good &= bool(plain((1,) * 4, 2) & plain(kink + (1, 1), 4))               # the same by moves of both strands, too
    for w, m in (((1,) * 4, 2), ((-1,) * 6, 2), (kink * 3, 4), (kink * 3 + (1, 1), 4)):
        L, how = ladder(U, *braid(w, m)); good &= ladder(U, *draw_ladder(how, True))[1] == how
    real = len(gam(2)) + len(gam(zig(1578)))
    return good, "knotted ladder %d bits; a ring of 16,569 pairs, 1,578 turns: %d bits beside its list" % (len(knot), real)


def s10():
    """held by width: a ring on a rod with stoppers is a room of its own; take the stoppers off and the two are one.
    Two stiff rings linked have a room of their own, too, as HOW says by another road"""
    out = [(room_string(rod(s), (0, 0, 0)), room_string(rod(s), (5, 0, 0)), len(room(rod(s), (0, 0, 0)))) for s in (True, False)]
    o = [zag(b) for B in [Bits(out[0][1])] for b in (B.gam(), B.gam(), B.gam())]
    two = [room(ROUND, s) for s in ((0, 0, 0), (5, 0, 0))]
    return out[0][0] != out[0][1] and out[1][0] == out[1][1] and room_string(rod(True), tuple(o)) == out[0][1] and \
        not two[0] & two[1], (out, [len(x) for x in two])


def s11():
    """without HOW the strings of linked and apart are one, as 971 found; with it nothing in LIST moves"""
    T = things(); a, b = write(T["two rings apart"]), write(T["two rings linked"])
    return a[0] == b[0] and a[1] == gam(0) and len(b[1]) > len(a[1]), (a[1], b[1])


def s12():
    """one box of simulated water: how many ties go through a ring of a least set of rings (up to nine long)"""
    import numpy as np
    raw = zlib.decompress(base64.b85decode(BOX)); n = 1000; v = np.frombuffer(raw, "<u2").astype(int); L = 31.112689
    O = v[:3 * n].reshape(n, 3) * .01; E = [tuple(e) for e in v[3 * n:].reshape(-1, 2)]; near, vec = [[] for _ in range(n)], {}
    for a, b in E: d = O[b] - O[a]; d -= L * np.round(d / L); vec[a, b], vec[b, a] = d, -d; near[a].append(b); near[b].append(a)
    K, dist = 9, np.full((n, n), 99, np.int8)
    for s in range(n):
        dist[s, s] = 0; q = [s]
        for u in q:
            for w in near[u]:
                if dist[s, w] > dist[s, u] + 1 <= K: dist[s, w] = dist[s, u] + 1; q.append(w)
    rings = []
    for a in range(n):
        st = [(a,)]
        while st:
            p = st.pop(); m = len(p)
            for w in near[p[-1]]:
                if w == a and m > 2 and p[1] < p[-1]:
                    if all(dist[p[i], p[j]] == min(j - i, m - j + i) for i in range(m) for j in range(i + 1, m)) and \
                            np.abs(sum(vec[p[i - 1], p[i]] for i in range(m))).max() < 1e-6: rings.append(p)
                elif w > a and w not in p and m < K and dist[a, w] <= min(m, K - m) and \
                        all(dist[p[i], w] >= 2 for i in range(1, m - 1)): st.append(p + (w,))
    num, lead, least_set = {e: i for i, e in enumerate(E)}, {}, []
    for p in sorted(rings, key=len):
        x = 0
        for a, b in zip(p, p[1:] + p[:1]): x ^= 1 << num[(a, b) if (a, b) in num else (b, a)]
        while x and x.bit_length() in lead: x ^= lead[x.bit_length()]
        if x: lead[x.bit_length()] = x; least_set.append(p)
    A = np.array([O[a] for a, b in E]); D = np.array([vec[a, b] for a, b in E]); hit = []
    for p in least_set:
        P = [O[p[0]]]
        for a, b in zip(p, p[1:]): P.append(P[-1] + vec[a, b])
        P = np.array(P); c = P.mean(0); M = A + D / 2 - c; sh = -L * np.round(M / L); a0 = A + sh - c; go = np.zeros(len(E), int)
        for u, w in zip(P - c, np.roll(P, -1, 0) - c):
            h = np.cross(D, w); det = h @ u; det[abs(det) < 1e-12] = 1e-12
            x = (a0 * h).sum(1) / det; q = np.cross(a0, u); y = (D * q).sum(1) / det; k = (q @ w) / det
            go += ((x >= 0) & (y >= 0) & (x + y <= 1) & (k > 0) & (k < 1)) * np.sign(det).astype(int)
        hit += [(len(p), E[i]) for i in np.nonzero(go)[0] if not {*E[i]} & {*p}]
    return len(E) == 1748 and len(hit) == 2, "%d ties, %d rings, a least set of %d, ties through one of them: %s" % (len(E), len(rings), len(least_set), len(hit))


def s13():
    """a body: what it adds, in bits, least, likely and most; the 1.4e28 stays inside its range"""
    rows = body(); tot = [sum(n * r[i] for _, n, *r in rows) for i in range(3)]; w = water_price(**BOXES)
    print("".join("        %-62s %8.2g %s\n" % (k, n, "  ".join("%8.2g" % (n * x) for x in r)) for k, n, *r in rows), end="") if "--selftest" in sys.argv and not BUG else 0
    if on("knots_dear"): tot[2] += 1e28
    return .015 < w < .03 and LOW - CODE < tot[0] < tot[2] < HIGH - CODE and 50 * tot[2] > CODE, \
        "a water %.3f bits; in all %.2g, %.2g, %.2g; in 1,000 of 1.4e28: %.1f, %.1f, %.0f" % (w, *tot, *(1000 * x / CODE for x in tot))


CHECKS = (s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13)
MUTANTS = dict(any_order=s02, twins_kept=s03, no_hand=s03, over_under=s08, swap_all=s05, no_detour=s05, first_found=s07, no_how=s06,
               pass_through=s07, no_turns=s09, ghostly=s10, knots_dear=s13)


def words(path):
    """the page: its lines, its last part, and its figures held against the sums"""
    t = open(path, encoding="utf-8").read(); lines = t.rstrip("\n").split("\n"); flat = " ".join(t.split())
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    last = t.split("**For M, in plain words.**")[1].split(); T = {k: write(v) for k, v in things().items()}; good = True
    rows = body(); tot = [1000 * sum(n * r[i] for _, n, *r in rows) / CODE for i in range(3)]
    for text, got, want in FIGURES(T, tot):
        ok = text in flat and all(abs(g - w) <= .03 * abs(w) for g, w in zip(got, want)); good &= ok
        print(("ok   " if ok else "FAIL ") + text + "   " + ", ".join("%.4g" % g for g in got))
    good &= old_words(path); lines = [l for l in lines if not l.startswith("|")]
    print("%d lines beside the tables (100 at most), too long: %s; last part %d words (130 at most)" % (len(lines), long_, len(last)))
    return good and len(lines) <= 100 and not long_ and len(last) <= 130 and "No second reader yet." in lines[1] and "?" not in " ".join(last)


def FIGURES(T, tot):
    """what stands on the page, what the sums give, what it was when the page was written"""
    how = lambda *k: [len(T[x][1]) for x in k]; U = [6, 6, 7, 6, 7, 7, 6, 8]; w = water_price(**BOXES)
    return [("| 135 each | 1; 22; 34 |", how("two rings apart", "two rings linked", "two rings linked twice"), (1, 22, 34)),
            ("| 135 each | 35; 35 |", how("three rings in a row", "three rings, each through each"), (35, 35)),
            ("| 133 each | 1; 29; 33 |", how("one ring, plain", "one ring, knot of three", "one ring, knot of four"), (1, 29, 33)),
            ("| as its units are | 8 |", [len(ladder(U, *braid((1,) * 4, 2))[1])], (8,)),
            ("1,578 turns | – | 26 |", [len(gam(2)) + len(gam(zig(1578)))], (26,)),
            ("| one list | 3; 7 |", [len(room_string(rod(True), (x, 0, 0))) for x in (0, 5)], (3, 7)),
            ("1.7 in 1,000 waters", [1000 * BOXES["through"] / BOXES["waters"]], (1.67,)),
            ("| 3.6e25 (to 7.1e25) |", [WATERS * w, 2 * WATERS * w], (3.55e25, 7.1e25)),
            ("| 5.7e25 (0 to 2.8e26), a guess |", [UNITS, 5 * UNITS], (5.7e25, 2.85e26)),
            ("| 5.7e24 places | 1e23 (to 4.6e25) |", [UNITS * .1, UNITS * .002, UNITS * .8], (5.7e24, 1.14e23, 4.56e25)),
            ("9e25 (3.6e25 to 4e26): 7 in 1,000 (2.5 to 29)", [x * CODE / 1000 for x in tot] + tot, (3.55e25, 9.26e25, 4.01e26, 2.54, 6.61, 28.6)),
            ("more than 1.42 arms apart", [2 ** .5], (1.4142,)), ("some two lie within 1.4143", [2 ** .5], (1.4142,)),
            ("196,344 of them", [190728 + 5616], (196344,)), ("843 atoms", [len(starch(40)[0])], (843,))]


def old_words(path):
    """each old text of the page's last table stands just once in its file"""
    here, good = os.path.dirname(os.path.abspath(path)), True
    roots = (here, os.path.join(here, "..", "P"), os.environ.get("DOCKET68", "."))           # DOCKET68: where the record's pages are
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`(?:, proposed)?:\*\* \| (.*) \|$", open(path, encoding="utf-8").read(), re.M):
        for old in re.findall(r"«([^»]*)» → «", cell):
            f = next((os.path.join(r, name) for r in roots if os.path.exists(os.path.join(r, name))), None)
            n = open(f, encoding="utf-8").read().count(old.replace("¦", "|")) if f else -1; good &= n == 1
            print(("ok   " if n == 1 else "FAIL ") + "%s: «%s» stands %d time(s)" % (name, old[:60], n))
    return good


def main():
    arg, good, t0 = sys.argv[1:], True, time.time()
    if not arg:
        for k, v in things().items(): a, b = write(v); print("%-34s LIST %3d  HOW %3d  %s" % (k, len(a), len(b), b))
        return 0
    if "--selftest" in arg:
        for f in CHECKS:
            t = time.time(); ok, got = f(); good &= bool(ok); print(("ok   " if ok else "FAIL ") + f.__name__ + " " + " ".join(f.__doc__.split()))
            print("        %s  [%.1f s]" % (got, time.time() - t), flush=True)
    if "--mutants" in arg:
        n = 0
        for b, f in MUTANTS.items():
            BUG.clear(); BUG.add(b)
            try: caught = not f()[0]
            except (AssertionError, IndexError, KeyError, ValueError, StopIteration, TypeError): caught = True
            BUG.clear(); n += caught; print("broken copy %-13s %s %s" % (b, f.__name__, "caught" if caught else "MISSED"), flush=True)
        good &= n == len(MUTANTS); print("%d of %d caught" % (n, len(MUTANTS)))
    if "--words" in arg: good &= words(os.path.join(os.path.dirname(os.path.abspath(__file__)), "LINKS-998.md"))
    print("ALL GOOD" if good else "NOT GOOD", "%.0f s" % (time.time() - t0))
    return 0 if good else 1


BOX = (
    'c-kGAW0)UF*M|?PtE;*uwry;ZjkU4OiEZ1O*tR{%#^%KKB$?RG#@24$^SmGKtE&IgT{!hSsB13UEM9S}rrPLI!CuG^a+|sY?5e8>|AtAd*KmmMt3'
    '0|ne6y2vO)O(ZnVn`7cMT#8sO+x4E$)@p_wWy|0$g=lZG1YzVX7ZD_o6Vqp6IgqpY%bD?)q~+R}*&lQ@9_jF&BfQ!C<Hgi*;c&I(Y0#xXf-Wb_*I'
    'pK^ksOU}fj<68E(m@eBGP7cjmXgG>BS)rHGJ6lAh@-6gE3n%E_j8nx=;529Ew!R^9S>RC|5tD|;tOB(4v_Y&AfTpGr!62Uw3Fj!#H`IjiV35Vfce'
    'ErF6^&>g23Jq$R&-}*r@<W5U>bk$k9CB|sw`z;Gbwzv5#iLUy1UH+lDuPz35FI__pm*OEwky3sdXn3$x2xRvlt-ApG>g`om%$j?9wc`=y~e>L_rQ'
    'k8do7_PtO*oE_jl8);2f=^kA7S;9z(sFrkCGPEl`EjH0miUs^~q`rGwnIXHeFQ6SN8v;1uY{wS%$2B`+By;_l|P?aqDNWxtnN!_lCaZU^oByT-S1'
    'b?u;)eP^xm><XxD+Sz(=lGp3zHaq;*3H($xg1fn)ZkT+t%@qwUs3&;RW(<<ruBLIY-XsaxVvbT{HO58il2FUt_xDhU8erRE%#gSCKfRs*<YzXFCa'
    'JWrgm&={<IKi@F;bn>H*C0Vhbtg(F|fB@Yf@7W^Tr(I>9#Kpm(?7y)ocPz1Pkb$=?L|)81Coi*xDz16+3&C-3RpxV+U)zWkG&gACy$nDGURBjvDZ'
    '4*lDurmb^artx9knJ0(EU>N=Cl5!BTOxRbqap1B)1&~IaF1xsuJ{Tsgev-EqFR7KiK{4Tf@Orwu#lTD8ay^GdCz%|twh=mLM@$NwIkS5wQ7~izz4'
    '|K?s&_B3*5T?K{9YpE#JXrUI5;Tz~QXxOHUgI8lv;A-CHGDR$TuQG{5E9rRyN=SY@vcuHd8x5?O~((ES5S@e&ha2Trk>(OKckD}uW%YO`)_%k7wY'
    'fz`vAHrx<N2q@ATRR-7$^LhE0R7G{vv#F4;{kquOM~c+o<>(tW$0yPAHszkW$6@GEXN#a&<X+D{)6p*LYMm`6o*J<J0ic!+z7+v$Y*C)fsWsF0~{'
    'oIlN^rOm3pnXF&SFOjYpjTaSd;{N`67YcJ!5u4l{Hz_%@mzi_Z0<HxmIXSoTpV>EN5;S+I^$EWxE>O#CNu3R^s%WOU>#w^)4zH-1%s1U-SfS?AbQ'
    'lM<FdM{yDt-^O*>zCG!05xihcAN+?u#nNz3oMR6J?^Wb_<mY;zJEjp5UbyTRnynYO$J3y>NuCCq9re_~shxx!x#mk&O$_^$4{?C&g%Lhsx^@vx&@'
    '=AO;^Y0qo+El*y$F48*W6DFS!cZ(cYZhoxMBJ_pIf(;f%aT_s<c;vAvx!JoEW5D%)sLTXJn@gp|D3jS%oJl4k#Q~=siMy{cnaur+LY}1AD4s0`tU'
    '1P7J%I509SIX{Hvp;A6+zhgrZ!Vt7?X~pl;{}zL8tA=Vvfw>7@;tAYsN#Zpz?DqEY5c!TDE<r@`e9UG9W+Dy<=CAE1?ORttY(I(35lU9y)w^y(08'
    'GzJ>-4o>*}GZWtW>vJQ;p^IbCzE>HqB&q#=G=)!XZ(%6TJ#9{w3`trw|E`(1TX{}e3=(%OR(#b)S-!8@B=TbCC$xK*aJsvOJ@zIgAvd7PNz@+;5B'
    'w!uei<=%Kd^jN(as$#Stw;JPxa9$2|1Jy1a+pFa@^@n=JI6chpufq*a?8o<#^Eez$lU!QAicUp`gLCG&KC9E|ZYqxd%CAKk{j`3R-@{!~M|1*H7h'
    '=1Peo?+iC2crP$DuYo9EBNr2zM5{kFj&@JloK<#&xE>m!HlCT~sO^jha$Ja|L6oF5Y7m;9_h>dHrj2Qxkk~?^H1t7xUu)$cNkUIPG@dX%AGi?aXa'
    'V7F-c8%;}EW(>w)_x%#@Gm&(lyy7_zcddkXk?09uo<@D}iZ91s57Y2J3>N)(zospBN93%=^@1=qV!A4!$|6dkr7?k2dULAeQJcTbo4qD-j3=-m37'
    '2#&NT&}EZ>YV-w{jr=k5@XmS-hR6&$n53ec&;4Oq;j;x)Q}l2`rq{wf1{oR?e!7Nh?6i}9dh@4U&n!jG{@Z5Db#pAhV8rpt`<(@Qr>Xg&Kqi%`8h'
    'CsNOvervjF@Ax}@61U37OY;O*ra{MDc8y|Upv3iH_eDij`?aIYK1^>=bv9E=4ezEtz(tHJtMU^#(at#_)E?3>nHh>v&!Od&d^S8*vnrkNb1@lyo<'
    '(nZxua_@fiSZo*vSGd5;_2PT~VtHz1^SdOv3rF#P>K}i!x7u%}mw2PFzCNS><mk>1v`d72OlSWDJW;Viw$cb%%Fk6d8l+e1Ub?hO5X|s)`lHl?AS'
    '2xf&Zq*mtS;e21S{N9&Kp$ozf)gR5|uq_W~eJR2SuuITCHyRq241Gj@8B28@b+o4)}-jdHMYZw9I>FFRHOVcpagdi5tW)No|<A>^(HGLz0<As<ld'
    '}mYTj^K8GCFZ=ed<x$3s-;+^qAX`$YZx9teOl0Qi`<N-Vy7Tbl~O3w_gtK@i?hIlim9sdZXsG({ZY{Z2y&8y<7;WlrJ$!U5S7t&6T@SfS{?hIEVL'
    '*&xA)%f18WY@Vo-dSB+4bm-LE>*@~?x*zE@i=pc7Wy6Sb@-;AQdRSnTe<;WN1wfmt{+xl=Uoko@Gw_{otp2p_P+Zg{OBPMDclXRT};IPGNNvTX@g'
    '!Sl=rF;6ynZOJUR*6X%M}FL+X|->_3*MT~3Ym-kABGL^iHNn}SwSQ)SjK+%Oj#a&s3rr9-i+zG~l^1bTtKMAL%$UiKi8?+3$lIqJ(h><ic)d^0V*'
    '#O9GZVjJRoHw-@+@K(61`l+AVAF6ljnx=%z_fZdmV|EYx;uQ9qoh{lZL4_cf*+H`;pWM>nL2|fffBH}SuXZn^_l8bO3>cv|dNuVLUEPb){p}qufg'
    'fGR3MvIFU3rr)D6NN@DbSf>28rC4pq4kzb$5SBWp;>%s!F)rEW|<XH^0Jb5|55~Yjr!n3QhN7>Nu1+NEqDI-QZjhZo3kNgklF3TfX0k$NV_B++KG'
    '@EO`}!0p5C*-0tyHVm5o)c1Kp#@RPd%*CC_q_On;W^yT{|X2@9`)B5xbiz%m)+PiiU?DKL<^}E1bG0nWI{8Ux*&YLhb)DLrgC@*EDLzD-{+kgB_-'
    'd1m+vQUP<V|Mq@#<$}k((YChg0Uu=7r<DY>Ziq_oSpXDt?G`KPc?SGs8+DZ^wU#C|KX(VWvpz+@?5Hh6Vw*!3ZDAzRaY@_u>V4B_p|xG%v<%@PBw'
    'M?p}zG72a`l4qjg$XpfdXnd7XD!a%VpLTP36d9OW)~UtBhC38uh*{jRW3ck~Q>;?v$tGs4>!Z0Da+lcmM~RA;G=cS**b$1~M1)rnpN(ewkzz#qND'
    'lvsaP*HuDqAH;^Qp!74kW2Vt*Y-xH01#CyZKUd?-{%~0DR(qfH2KCI(tuN^?b4Oj_Y(W`QkILY*;0xcfG3@uClAUd8a!r~IP533GVpPAptid#?K_'
    ')<L8=(*QYt;<X)oxd@{4e;#oYn>GIy;odxFpcjF2%95$R6+?(LNWGz#Q=gLR{}(-ASj{)1fxbQpr_6NTsLxt-VdEU$D<?gzDJYl=bd;i(!)+;i6~'
    '@J5$z%s*${aHu&3+xC19qlY>XDx?jZ{lDN6UKEeJbB}`Q<_)G9yr|_Rb^I)Er%Z1wx+BcKT+F&Ui&>7tV?}=hjd>H=5?--_6sXX2&a};KZ&$fWx_'
    '8;BSgi%h@z)u?t3w{NATw9K>VoCjV++XXjwz;v3zrd@fe$mz7IaW70RfxY-qQfP=0LOyQd=e*mSFuF!mwK*N1uguqrW*#_jEkzD?z{Q~WvQxrtOu'
    'Kma_2d~163BU6=YP&R9Sr#cLyW=3|?ONV5?9jJ4L^<2RTe1r>yR|Tc=8?&X`G}Rb<f2bTi$lZO|Aq1O=_~+q><M8;<z7?HJb=(n@Ua>v?t%>X5en'
    'eLK%ZP`99iUyP1$Th|R|`!Qj<ztFz~eV~R)9(1sqY?z*<E>Ip_%r6NW%%5I+ZxC<S4I!VIp~<DPz3_$#)gJx=FoR8J@0^$0Pw0<zUvw8&8B#-b|D'
    'mWcC;#O+slbZ)&us($ms%;e&?R1Hz0vJZ7>o<TB^%||NrPGb4Y&<|`&~Ioy;Iq!ry@R&wY>=MqiyVEvQZ9f96OJ1+A(^Kf7?%H_6GIb5W5p<tHka'
    '%l;`&TUNys=u@7{4IhQ^7)fKl-RY_e}$HnySks9iSxsEDS{h*azxZ0!+QH0rqvuTY#z_hdqewl-C#byrDQ@h}zzX;aogC>H<=>NQJx|dWU7##K%_'
    '&p((SSD`BW*cHkO7&3PFXVQ+1;G|*K_~n}s;m70AN+sCQ-*t2ybpf=;I3N)#r#&TxHJB6?>GGRBZDJ$J;cZNI1JDFv)rd(E55-}Ubt5zsLJ_GiQt'
    '79>$PHn6n<aarDK>`W)4-BZ(C9s116ULPjJ?|9=!KIm`r|ju4HT31UAC-f&JWGPuH!3Lbf@5)jcUp<<_aak~+1YCZu@q%T<v(_8c6htGjZ36MN0H'
    'GI@hLPAd}<ghUIe;ok9c?~{ueatg1xWmFahV5mNi(|DqH+!f`DHfiv~#_?X^d}?X-!dq{?TTXj}>rz+#&;{YQ7eXWL9UkEl+ALmlbZ!_|=C722S9'
    ';n2c_C3MPjKUZw?&DiYs@ss25*Dit~ZSinp0&i=j)K1L8MNuGkfLDSE%C`3^tiz_O$=jt@p+SYyCMm!YrdPrWZ8{PSR3ip*_FRfADRokwA5W^|rH'
    'edZ+JGTyLT6Zs)q2!5yv)5BxUfio5KZyZTVf%rmbbBNTP<Re#r!W0@4#(f{oLo|(8Rn>oWh@c~THjqOL;t_Gon9cG_??lrcZ{aj*)MS2t`p&p#kH'
    'c^*ULY?2uk^5LFa|Du_A9|fhVmO$^hCc;!R7d^NpNRu(6?aSLGD%^hcbH;(4gDR|o<G^Y{l+><RkhD_Mrdw&dnqUvJX1sAqIp9D@UfntL;VicS3U'
    'j3K?xVf47d68JyTNRNFq~B<(HdVchkT$<vWt8W19`GsL2)lYa3uu?4rl`>w>suu$${QR6{tq{t*N^mYu6(sP%9u_>Ol>KDEHRYmcbBx-s8?<RKfe'
    'oU7xlagk;;-Jk>@wX6B&H=`D?!q02+o5J2O?YXC31kHq)!CoG00)Jre0=w&@E;2B-kR9p1`lan^oWy6%06pK&AAGS1)h8V8g{n&aQMb)&BC+9(33'
    'scV(Nlwox{tf(7J9u*Tho~qne<Yrm4N0rgVw+}uEj}g33_Xv@@af+V@s`-!(_K*TxrP~`AtEoL_YFb9N`{&cg#sMFxY@Iv7x__Ut1sU1<nn^Yc`i'
    'VZ1TG9VDJaW;brQP-pfy63$;_t4d^D^(Zo{ou!rqSWvM)*h4kv0{%mgteQhJP(*A8%s1n2>r&SBJML&UV-XyOyu2K*EJKmLGGR3BUy_lx2|6g#*<'
    '>O1Pqv@s>;%HlmLUqnyj9cOAaz)M*v=3HOSTK){c~iKII^^9l34-EkBJ4J!wC`esBrqeyrq{hy7?1n;mAIjc$@$D|9K(4ai&sYVb_e`Iw2<ZpUtJ'
    'Bk$1YKS(P&qdHp*Rlu3Btz`s++0Y~=dcT)}2D8|G0(@0yw}wN6$%hxKW#P7ypZg@Z+O*ZrUvJjX@%Vq&-rHzm0rKKHi!`}A1e>gt)lVT;r|W6VyK'
    'SXLcjySO`YXWtcEq}kZn>u-i|FY3izu@4n>iS;agYzA|<&g`E1SK%*S@8Y=0t_NogF6mXal2n)9>>Yd0e`&W+6G-h!+6ms-!0FmjOHAaKK_Oj1bU'
    'z7O(=>gBy1AKVtp4du_8xL1A9R=H*2B0zNC4ARlpojSGU@4v?dDcu9=+Q;;!<HTuLZx6`)4v75Nw5OQcI48t>W8n)JOR0{o%c$?`C}P&|l^+3|_!'
    'b$q;e;9e(a$i&RdV{k_mjeSmm=R_++ovQ8Nqqw?D<{7UYUtFVr7!3M7xjmC~Dot~tN(tmCbK9DnL2Ki|SzX=kX`9WFUXrse=scxf%+<}_-QcW_ID'
    'GoHm7pi~o!JqCTc!AA_w=kF6fWK^d_rbeIKjD3_A8M*v;@K_y2sOu6P-9^g)b)4KF1*8%Ga$B9*{|plj#P<5?%4T(g@ZIn?6*eOb(=-8n#u%gcpL'
    'WQROU-?8SDFL{2`b?VrpkyLl@>>e9(MV(Sq@qRn~djrt{{>eP$mPwzpKQ;0OPL?QW8JuS-h)sbuTgS~$oa^O|~1Z7Iq97j&fC&L5zSm&tpIhjcQt'
    '2kT*lV5*<rJD|&{a?VqQy+|A1uM4?2n<=PkNDLTcdgzm;xyo#!gQMqEN5=~Jtp1gI{!U#6quFJ4p*mvI^KS30`OhWtzXT!nm|IPSz1eiu+avF!3o'
    '&MkKactb8kef+W(RIijZBT;msEy_{S1s4<(_z>rOJr1OM^Kk%8fTyf{bv|ehx0eS+8#}8d3ylU=3#W3+j5fCb;ev*#YFMqV(F`lpAmfT}bXnP5C^'
    'h*U2P$j4?UvQ}ZD3p-AAn@%kQ?SL<l4dFu+P?(l(g2cIN^`~?TGwO103!+Sbm2L;>xiK+qhvCs8etPWFQya!S_0hB|K`V}BABa{Gys=|BWD<P2N^'
    'Abo<QP@rlqmX4(hWO0Tjulh{1$$A!DpC-QJy7VuYazSz%d>{es9}z<o_x3nJ`9m|u5g|V^gsj4q;0?!)`EpclC|PXzX1nO69Rb-;16;j7hU*U$j='
    'T6a0n!W5GW*^!VpMAA+U*~L3)e^DJU9b6n0W{$PUrrr%+M)CpZRFfEchIV?aBK0c|)Y?1q@|NtlB%VWK?W;#d$5V!=6~A;pqt8w(b5Y<Mj<j|vzY'
    'l8ApS5H<@@!haMOdI+<H-@-GF2M;(tq=NX+UzkSmp$aE}n~(tNOJ1tN31!ZNP?HkE3{C{4ArY(*o={>)f{9_YP*(aWI0<COByd`o$4Q|ICWWd(FX'
    '0I%lN)0)_)l1e$zdBLhi8-=CUXjiMkz$oDIqVUgsPMh-U{V8m5h~2&My@xN)2IB-vXwF^FkSU?#gMzPHEt8VI-x2LzEWwVOoeMZ3L%-1CUPMPX`N'
    'xGL#-FL3)Ud>0yfWr*L{W&KY1nWPrU=m*m5Y@LfpAncy$T1l=hUybxHPGjL{@hM6IRGDC6B0#`5#{Gu$7N&0_tR&baV1`9id5u6RGKsK0(*&qjHh'
    'e5K!VfY7R5_$@`Ifwj~11@0>C_y=)Jm!S-(&puyVxL@cd&mVNgfsXjG=)E5tng0y88|oe7cNM4s(^W*0p^9)oEOe;K8a!Z;gs;03&21qAUDkdkQ)'
    'n%whM{|3&L|@Hx+_rqPqWtv{V=tL1BoAh2gRE%W@G|3Pqrvw9UDwXu2rWkanaHE?ziIEV5F#fW=@d6ocQ=G8KcKR2&{baj45B#79fO4K4{wv82pZ'
    '5{_^w7)zxjE0%(O(qATQ;nL6sOTz(SAe9l{EhBzgMk0AxSPx}kHI;)J!akuFmlwO0hgZT9ssIJBg7{qp_&^omn(S-~R)VHn3ARa{*%B(lRA~=z6('
    '~$qAY9l?Rb@?8p%hmGjn$x}kdmswDXtE!p*pOV2=a?+z;LV~K2QS^b4^HzH6=FGgojuQE(*1%7G&XCV%OSombFDUwg2}YB$=}g+`u{@u@>TRT^Nd'
    'WMIVCnmvX4Yicr`l+!1bZJ-Kt#6CbE2F`z!&qz0n72Jl&kh7F)8HI(%?gnq(4p(r(ixzGrnVIx>B{fFEbmP2E)ePeh>jp3&dlbeX|G=crXaBK>_M'
    'JZo|P1Fo_adTLK&EcvLO3h&>w}5ugLdK95TS9c9y|9>D!Axi+F}oF<6B=`Ci50EIx7&!G+CU6!BQ|XdOQ0<z#kLS7Oy_pchT6%P?O`>vhmF)8W^x'
    'Ar>HrbK2JQ%dU`J>vETWFEf;+(;=mbZx6TGBOqVdk6xz3{d&d^=@1Go!ZrY>+z7%cs9+!cC4SBYy~ArE$ghtLf?>Lz~I4eoJw_zSyByyy<sxCdm!'
    '9x#}Cz-Z||;GXhcPstKJ#V30~YU%~Gr0vJO<=lEptm`d)*9V?*Unqio;k{6V`ocr%C${J(e$)>(a(~flf5{00#D@mRJ_g9&20$JfD1JLg&UP@2hr'
    'zPv!LVQWmxe%eVV7`GD8WM|BMpTYI21e{24!%VoYOE^&S8)i!({w0*u%r21`d~eGhE{MaEUP^B*u?`L^uLk(@1!NBcT_Kf{r)}3i2rN_ffE!M?*I'
    'p4SR&2LNOWx&tZ({axA3AvEt`rp$UzH888l7;5b+*WRvGEG+xeeJe<V|(2OQPBu#`HFcJO{(o4T2O_I1d34ERmyKu7j))YvFQ{=3sKxv)=_j#(E)'
    'l|q$)8Jo;02Zf7buk?t!*sCHo}w90N$TfyI1{qaEYa>PiPf`UkWidviymi-kIWWdm@W37Be`M@w8A-JuetC>6kZtTLIs)!afEKdMd2>Zhw(gL&S`'
    '<<i3RXN*h34!7mf+1co8rzf^yQ{<;5@r7sC!(43}sL91;HHrH~hwicXe79bP79xD2KWi+Q=kspV2Zu7GN|LgL#BiEk@mlSH+cyb8ia%}Y64&LLcC'
    'hH!}^Ys7cfKv!A|rzNvT!?m!M{)U5Mu^+Gw&I;3Uy}Y|#V&4Ywp$%}IHi&O;l<_yhabc45Px2<oRhyt6ZGyeL89L!+8Fw=@lzt!HBC&4^bQZqiRv'
    '0LZq;0bHZL*K;l0Ub@XW_i`uk#Mcu{$IO?vU8ML!NhvMs`AH+6j$#m*loxP+jQ7d*qDwz+B!7$#E|<Ac6P6JlrR`+y|+6KOB~*F&6hjHHv^RjDY1'
    'rD?T7+aRA0hyNVA&T|5Z?2(N^1cu4kq2!`@ucqU(m;$g@{N8lA45q~=(G5;ux#G~*=cuYqD`54@VWAIe?h{piwIAp`)kcLl4emnuUg;43w;**kdP'
    'f9&@QhfEKJfDJDcnXHnDL782MMtM4FP(uncm}f58AvVt<$M<A<5|h)=ioG-gDBxTpO@TvUTT~3;^XIGKVN_ectOtK0*t2%a@H56M!G0@;}WzNit#'
    '0>Wg_7YM#>%|#m14)k}pF-ybPKy!)M{Q5W-iaCb=T9<O=*LG^VTI;Z-^JtFnfxaz0ljHb+5ejFOryO8hoT>W^zM0Ix~Dy#_0!@A$gZSl1=C-GF?2'
    'Q_l9L)G{|E#@v$Fa!X?5Eoi~F#iwq=4!jMAgiU-0GRSRnCf$*5?m}j|D|O>N*p2tZ7w<uD;VR#kThD#?SBS+AM6VCvEI$-KehBmVG1Q~SVy`EVj-'
    'EhA;i~Y2o=P5i3gJR!eg>29nSA?P;=Du?dLe%NLVWWD?BkcBt(UM#D9Zmxe)<P;@GGd!ucgj@4LSJ@45v4;_BXJd-vZ%VsYTua3cZ9+_+E11d#PX'
    'ELn`_pzkh%<^bv*$!}*iM=g$&@KSLA#0*QqE{8jw)E7Yd1k~6<Sa{>9g=<K`X;_q-$*iAoRE&uPog})%J+@VScz4<?>BmR?o_gl{3x73Wk#eaUo5'
    '(bQmfYTANmavWp(;#6Lp@{TzFk@$w8!j<+V};#N;coQsj<AX~jzo>w$j4g3P+^}inhkD1gL{MtWbumdQy9(x=BEIg2|J~Kl^y0ohY6*f#UZ!}L$C'
    '%*mZxa=SU`@B7brRo<QV@?6vxEt7!%)6EYw0`VWO~$V`Bk|gKsbnCY83i;Bj1BB|8hFxR{FLVO@-e;liI354&)DjLQiy9VWmA!Z0BhCB#9(K~97@'
    'DKR#|#Q0ShDE)K7ElPsPIVtAFq_X#<IGK}SEJ}t&I5`%_<hX@XU>{0>D~0yb@60JNE2hNwoC?D*71pCv*osr*U`mbqISoz_D<2oaIW6|Zw78tp;Y'
    'do4J%!#v0?vT_Fasu|3^;)^;ugw?O4?4G2{%(F4CBn012f}6$}Hn$!C90AzX+S9e}l7PamtF7DH}SW6la%y4jCf{Zlj#I40B>;&WXi17Z%1`_)Yk'
    'ea$#QK5&wx1^e29z-1uF{&3WWfm<L0IC6pKMiv{LWJ{&9e<qblA%8&6lKc3?PxReTDelCa=u^@gH=2IbDkA<*?wATd7g>eNJk-ZlYT@}UZR1^zIJ'
    'BEviu8N6Xis3zB7!}8H!bmQTPq_rv;gX`WlGu_;ie^fop;FjF7$MB(()b!nV@WQ9)2S>r=W<wDSkL8Uj`CPk7|#{Z7Z!0vR8$eSQziMnl4!jWKBd'
    'ao2P@-DX{&K%JjzwX52|2Ku8J|KDpr>ECRfLCSRDhZj)jB{R0Ee{4Fs-%!?-3sqnh$vO}xgn@TPoSo@(J*u8sADyIcn=Q614_9qhq%@rx*NIfaV-'
    'LS>A4_*=+G_2k^^<65kb@uc0&^~IhI@Pw!{IW@%Q*if|65Q|YG(RpLMi;cw=jj;_i5q&nny}}S~f=jt6MqyLYXHyxoDITI`NJ4dC1T`1?HW#06E_'
    '-VsbG5(-AwIRhZqyQ`#>HnsLu!T5g+4+vZjGs^HFg&Ia~teRZE%-xg4*I0Y>Pvv9bUwCvYvLbmJav>JIH=I$Xp%dOgo7`b;6Uv1nw;7*%_w_|56t'
    '`EJO-dg!$YRr(sv@NL}%&P?x*m59%)CcE>u>o)Io_4?My>F%R{U_4g9{_7<P%gK?-2UJ@#BU%VyWGE(S5{V{{ko%`cq9w_!6D0Ucx4{<PR9*og>2'
    'ri@{xKsFphhlMI5{Kae@zNs{hQDdJ=wO8CdIUOYZ}TYJjH9qVjm9N7THYNk@n#IJ!!h_+7{ud5N8{wo#)}=t%X-G+KSCd#h{=SpJP9x3B%DE$@EA'
    '`PjZT)>G#Seat$B*9cZz&BRs3!m5>Ll@5{aMT42iKbL=!VapED&c&cwnzQ~Y73`1dS4K(jCg&&I+u8$+et!gIuD=i)Y;E4G;{dYy+wX`bkOq1b&P'
    'P8OyJNq7-H#YLEg7R&iB#wybG5h8er`1lfurAx#fOL2=Ra|AELw6qM{3)5&heilM_IriceawaR}oL1mvUMXX(#D_vWUM2BumBg{tqMy|gFIQs;4i'
    '`;?i!ZFf-oi>=i+Aa7iA8^7D`AW<jn?5D-heA;gN(BgM+;ws??MLNB>LYZF>*8hE2j{bx8gsz6<-PWXe$QtoSwH~X4;17c)RFpyR2=8=y8|$=`Os'
    '-yKxQe!S}cqnfJ<`_F+Nc2JgpAv>yiuaio8dBQPIDh%F-UH64(=azHeG5UUA^`4G;bLwG}o&4)1s9maxm1kd6Td?9q>Ba)krN?bgOhxnNI|1ta|5'
    'FL{kb6nPb0*4Aqgp+&{eL9JM&?y<~6n5Y<SV@@1XGODTMX%>D2Az|2ofoZMz;}27_wq$~?-D-2OXA~^62BtlOd=&0MM_+}EPKC<e@VNBuZV50h~}'
    '<}-&~b_T*ai)Z^lug_iNZhSS_68>o`Ez!8as+-4uVliA=Zfr+AR&TPXFF#OT|&n(ts~x{Im#p8Wlu#Ekp0hWnE9?qfZEfFJMy_N521kB69@9!h+B'
    'BysLB_7G;%6U@d>CAK`nJ^Wnu{9Iz+3(4g#F^lj@NX9Qk53leey~R#Kf8mP|!S5tryp#35$8th6{vh9fz+=Ki{)ofrqvV*6xSc;q9R4gi_#ztnBD'
    'Kg@iG$x{yl;}<zhfi%E;jitKKBC)@J~7aUvh50@Fo2x`Qty)Gf;X)T24$)Nzpv^s1SJ+L7Mgm<JizivJ@sHW=qdFpm-F}X>#<1qR|YFMvFKGEv6X'
    'spKy_5QcjLVDL6JoQXCq~aj7N6rBm|NU10&or@trx<rh+OLW(bh3JruKoQQ5vBD%wg=?NvKNt{H+PfF7%DP84cl#-HBA5KpFg_E3u5(oo0B_$Oaa'
    'w@9Csp%%ArrDf^whFsBEgh${l$q1X9@0@tPERi>J>BFCbb&I^ZOTM*gh8BzW>6NoNLlHPkd3oaKF&t3DZA`jR4Vk~98{Qd(niWjByC;JCF{s7Ys)'
    'R`$U_G>FEysTG?DXBJT5@Rgr;1Oo>4)n$AxGJ6{Z?on8LUyHKd|+n*XA7!fq}`Z>bn%m$n5Lm-&j*Rw_v|sg%rLioOZ$xwNdQH2uM4Xb+bqBeWGJ'
    'aXA`K6==9nfGbi}sz|M=5<L=-t57GZBHvc0QCx!#P)+(JtmN8shic0@YSRj?Lv5&z%u$!x3x?}bZw{raRF6Wq0reH`azlE^ji?<pqUXW~+2u{)4m'
    'F|C+*IajDz<J$Yp59=mXq$mt!N&#qP4P;liZeuQCpfIToGz>2eCs3*>^{Iw<A^OPGZx}R8UyJUFaX`O6RCMwc+lxmwV9(?oAVf9o&cVa9>$xKYAy'
    '0<^J@722gAsAT}N#dKoD87)UdD5M81{w2ueNeg~7~A+(f+(qJA+n|PS4aTLYnQIt!lEYuQa^Jv;cqv<w}p$#;Ky75?9`&iNBI65lUy)U%j3A9djv'
    '0K`6Jdt7u8+bC6;i;5Fn8Gu}HZw#=Gi496=(})%XN#8Sh<4_P-^`^?VwIybU;JVLt)~Taofc9dUP#k<k<77(Hu7TepTz{y-sUCb^HN&FD`*w16q~'
    'G+c~;R`3YRg$X$!BR;rutP<qdRPh!n2yCb7vDTF6`JPoW)eqer}he$!5|;Z8cpyT#Y`h+plc%e+tQxStO5K~lmkJ}ToJBge<-I-d|7oS->;QocD&'
    '@5R$=^BG#lXJuXIsF`q?&&z(#(<>nvU!)3rS@w5X#=1hKI7+mCO*D61G;*D?@(r=eEh-}1=X<ig2lSC1NX&U4{fDBTN7RHL(_DT=)%X=P<~LMMIK'
    '*#h3BMOze4s@9QT*zYoabk;*;hKt-^AuWDGmQiml(JWOIBmW>Dl8{ta&5*+=UG%7t*rjL>zDm4&lKZjhk?EPRKF16UXG?9E<<rI6O=^#&P)?$Kwc'
    '2z$N92Hu6P9PRYfEdz^+d2xn!qA~MT)&d9Sl6EEP*9LZTYinDSUXXC1zotN+*JehOy6VAhbb3rb{h4>&BmbM7DmD$D$N4Xd;;}X15X6i1S;8I+j%'
    'W^lNFPGyX!eK5if2+XzWEE|NrCga8aTV?-vkVXpaZSF&wRt|*llkh)bA7(g4SA>R@Cdi!uG~S^)=AddiLY~KSxaYLFTeKUo;;L$^Bf+?r)AZvc?_'
    '@O@jREO$avHF8PDX)Jd3x>FL!w!Utu{V;Sn#E_cw?wHuDAE#<%4!QDU*1{D2?x{{h6M&z1')

if __name__ == "__main__":
    sys.exit(main())
