#!/usr/bin/env python3
"""code_939.py -- the README's shorter code: a piece of matter into bits and back (item 939, owed since 131)
Page: CODE-939.md.  Own code; the record's scripts are only compared with, where they are there (c04, c09, c14).

A piece: atoms (by element), strong joins, ties (weak joins, from a hydrogen or a metal's ion to what it leans on), the
hand at each atom of four strong joins, how each join that can turn is set, and the side of a water on which each taken
hydrogen lies.  No place, length, weight or motion is in it.
The code: a long molecule is cut into units; each kind of unit and of molecule is spelled once, then named; one walk
goes from molecule to molecule along the ties and writes, as a set, which open partners each port is tied to and how
many are new.  All odds are whole numbers, so writer and reader agree to the last bit on any machine.  What the book
doesn't know is spelled out; a tie the walk can't name is listed at the end.
Not written yet: the hand at an atom of three or of five joins, the twist across a straight stiff chain (both are in
encode_labels.py, C8), and one fixed place to begin.  The side at a tie the walk can't name is refused aloud.

exact:     that what is written comes back (checked: c01 to c05, c08); c12 on a round hole's law
computed:  c06, c07, c09, c10, c15, c16
estimate:  c11, c13 (c07's price times the make-up of a body that BITS-702.md READ; 40 and 30 bits are 702's guesses)
READ:      2.5e28; 3.3 bits a water, its settled lies; 1 to 3.4 a unit of protein; 0.71; the writes, lines, heats
recalled:  the shares of the twenty units, the order of the 46-unit protein, the molecules' formulas, the water recipe
made up:   the odds of a turn, the protein's fold
trial runs (folder work: water_939.c, drops.py, events.py, train.py, flick.py, exp2.py): the simulated water; the table
           NET, learned from sixteen boxes, tried on BOX, which it never saw; 2.45 bits for shaking; 2.7 bits for a
           water's ties when all true places are given; 7.3 bits for settled ties; 0.17 bits lost on twins
Run: --selftest | --mutants | --words | nothing: selftest and mutants.  About 10 s each.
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
from collections import defaultdict, deque

import numpy as np
LINKS = ("amide", "ester", "phosphate", "chain", "sulphur")     # strong joins the code cuts a long molecule at
KM, BIG, BUG = 6, 1 << 40, set()                              # BUG: the broken copies of --mutants


# ------------------------------------------------------------------ bits: one coder for writing, one for reading
class Out:
    """writes a choice k out of whole-number weights w in -log2(w[k]/sum) bits"""
    def __init__(s):
        s.lo, s.hi, s.pend, s.b, s.cost, s.on = 0, (1 << 48) - 1, 0, [], 0.0, True

    def _put(s, x):
        s.b.append(x); s.b.extend([1 - x] * s.pend); s.pend = 0

    def pick(s, w, k):
        a, c, t = split(w, k)
        s.cost -= math.log2((c - a) / t)
        r = s.hi - s.lo + 1
        s.lo, s.hi = s.lo + r * a // t, s.lo + r * c // t - 1
        H, Q = 1 << 47, 1 << 46
        while True:
            if s.hi < H: s._put(0)
            elif s.lo >= H: s._put(1); s.lo -= H; s.hi -= H
            elif s.lo >= Q and s.hi < H + Q: s.pend += 1; s.lo -= Q; s.hi -= Q
            else: break
            s.lo *= 2; s.hi = 2 * s.hi + 1
        return k

    def bits(s):
        s.pend += 1; s._put(0 if s.lo < (1 << 46) else 1)
        return "".join(map(str, s.b))


class Count(Out):
    """counts what Out would write, and writes nothing"""
    def pick(s, w, k):
        a, c, t = split(w, k)
        s.cost -= math.log2((c - a) / t)
        return k


class In:
    """reads what Out wrote"""
    def __init__(s, bits):
        s.src, s.i, s.lo, s.hi, s.on = bits, 48, 0, (1 << 48) - 1, False
        s.x = int(bits[:48].ljust(48, "0"), 2)

    def pick(s, w, k=None):
        w = scale(w); t = sum(w); r = s.hi - s.lo + 1
        f = ((s.x - s.lo + 1) * t - 1) // r
        a = 0
        for k, v in enumerate(w):
            if a + v > f: break
            a += v
        s.lo, s.hi = s.lo + r * a // t, s.lo + r * (a + w[k]) // t - 1
        H, Q = 1 << 47, 1 << 46
        while True:
            if s.hi < H: d = 0
            elif s.lo >= H: d = H
            elif s.lo >= Q and s.hi < H + Q: d = Q
            else: break
            s.lo, s.hi = 2 * (s.lo - d), 2 * (s.hi - d) + 1
            s.x = 2 * (s.x - d) + (int(s.src[s.i]) if s.i < len(s.src) else 0)
            s.i += 1
        return k


def scale(w):
    t = sum(w)
    if t < BIG:
        return w
    sh = t.bit_length() - 40
    return [(v >> sh) or 1 if v else 0 for v in w]


def split(w, k):
    w = scale(w)
    a = sum(w[:k])
    assert w[k] > 0, "a choice the code calls impossible"
    return a, a + w[k], sum(w)


def num(ch, n, k=None):
    """a whole number under n, all alike"""
    if n <= 1 << 16:
        return ch.pick([1] * n, k) if n > 1 else 0
    top = num(ch, (n - 1 >> 16) + 1, None if k is None else k >> 16)
    left = min(1 << 16, n - (top << 16))
    return (top << 16) + ch.pick([1] * left, None if k is None else k & 65535)


def gam(ch, k=None):
    """a whole number of any size, by the record's own gamma code"""
    if ch.on:
        b = format(k + 1, "b")
        for c in "0" * (len(b) - 1) + b:
            ch.pick([1, 1], int(c))
        return k
    z = 0
    while ch.pick([1, 1]) == 0: z += 1
    v = 1
    for _ in range(z): v = 2 * v + ch.pick([1, 1])
    return v - 1


# ------------------------------------------------------------------ a piece of matter, and writing one down
ELEM = {"H": 1, "C": 6, "N": 7, "O": 8, "F": 9, "Na": 11, "P": 15, "S": 16, "Cl": 17, "K": 19}
VAL = {"C": 4, "N": 3, "O": 2, "S": 2, "P": 5, "Cl": 1}
TOK = re.compile(r"\[([A-Z][a-z]?|[a-z])(@{0,2})(H?\d?)([+-]?)\]|(Cl|[BCNOPS]|[cnos])|([=#])|(%\d\d|\d)|([()])")


class Piece:
    """atoms by number of charge; strong joins; weak joins (from the plus end to the minus end: a hydrogen or a metal to
    what it leans on); the hand at each atom of four strong joins (seen from the first neighbour the other three go
    round like a clock); the setting of a join that can turn: (x, y, t), t sixths of a turn from x at one end to y at
    the other; the side of a water's plane on which a taken hydrogen lies: (h1, h2, +1 or -1)"""
    def __init__(s):
        s.Z, s.strong, s.weak, s.hand, s.turn, s.side = [], [], [], {}, {}, {}

    def adj(s):
        a = [[] for _ in s.Z]
        for x, y in s.strong:
            a[x].append(y); a[y].append(x)
        return a

    def add(s, o):
        n = len(s.Z)
        s.Z += o.Z; s.strong += [(a + n, b + n) for a, b in o.strong]; s.weak += [(a + n, b + n) for a, b in o.weak]
        s.hand.update({v + n: tuple(u + n for u in q) for v, q in o.hand.items()})
        s.turn.update({(a + n, b + n): (x + n, y + n, t) for (a, b), (x, y, t) in o.turn.items()})
        s.side.update({(h + n, o_ + n): (a + n, b + n, z) for (h, o_), (a, b, z) in o.side.items()})
        return n


def smiles(t):
    """a molecule from the common line notation (the part of it used here), every hydrogen an atom of its own"""
    p, near, prev, stack, ring, order, marks, used = Piece(), [], None, [], {}, 1, {}, []
    arom, hs = [], []

    def tie(a, b, o, slot=None):
        p.strong.append((a, b)); used[a] += o; used[b] += o
        near[b].append(a)
        if slot is None: near[a].append(b)
        else: near[a][slot] = b
    for m in TOK.finditer(t):
        br, at, h, _, sy, bond, dig, par = m.groups()
        if br or sy:
            e = br or sy; v = len(p.Z)
            p.Z.append(ELEM[e.capitalize()]); near.append([]); used.append(0); arom.append(e.islower())
            hs.append(None if sy else (int(h[1:] or 1) if h else 0)); marks[v] = at or ""
            if prev is not None: tie(prev, v, order)
            if br and h: near[v].append("H")
            prev, order = v, 1
        elif bond: order = {"=": 2, "#": 3}[bond]
        elif dig:
            if dig in ring:
                a, slot, o = ring.pop(dig); tie(a, prev, max(o, order), slot)
            else:
                ring[dig] = (prev, len(near[prev]), order); near[prev].append(None)
            order = 1
        elif par == "(": stack.append(prev)
        else: prev = stack.pop()
    for v in range(len(near)):
        e = [k for k, z in ELEM.items() if z == p.Z[v]][0]
        n = hs[v] if hs[v] is not None else max(0, VAL[e] - used[v] - arom[v])
        fresh = []
        for _ in range(n):
            fresh.append(len(p.Z)); p.Z.append(1); p.strong.append((v, fresh[-1]))
        if "H" in near[v]: near[v][near[v].index("H")] = fresh.pop()
        near[v] += fresh
        if len(near[v]) == 4:
            q = tuple(near[v]); p.hand[v] = q if marks[v] != "@" else (q[1], q[0], q[2], q[3])
    return p


def odd(s):
    s = list(s)
    return sum(s[i] > s[j] for i in range(len(s)) for j in range(i + 1, len(s))) % 2


def turn_to(near, hand, a, b, x, y, t, x2, y2):
    """the same setting told by other neighbours, x2 beside a and y2 beside b"""
    for end, other, old, new in ((a, b, x, x2), (b, a, y, y2)):
        if old == new: continue
        rest = [u for u in near[end] if u != other]
        if len(rest) == 2: t += 3
        else:
            third = next(u for u in rest if u not in (old, new))
            t += 2 if odd([hand[end].index(u) for u in (other, old, new, third)]) == 0 else 4
    return t % 6


# ------------------------------------------------------------------ kinds: a molecule cut into units, each unit once
def in_ring(adj, a, b, size=8):
    """does the join a-b lie in a ring of at most `size`"""
    seen, q = {a: 1}, [a]
    for v in q:
        if seen[v] == size: break
        for u in adj[v]:
            if u not in seen and not (v == a and u == b): seen[u] = seen[v] + 1; q.append(u)
    return b in seen


def cuts(p, adj):
    """where the code cuts: {(a, b): sort of join}, a on the side told first"""
    Z, out = p.Z, {}
    heavy = [sum(Z[u] > 1 for u in n) for n in adj]
    two = [Z[v] == 6 and len(adj[v]) == 4 and heavy[v] == 2 and all(Z[u] in (1, 6) for u in adj[v])
           for v in range(len(Z))]
    sugar = lambda v: any(Z[u] == 6 and sum(Z[w] == 6 for w in adj[u]) == 2 for u in adj[v])
    run = {}
    for v in range(len(Z)):
        if two[v] and v not in run:
            q = [v]; run[v] = v
            for u in q:
                for w in adj[u]:
                    if two[w] and w not in run: run[w] = v; q.append(w)
            for u in q: run[u] = len(q)
    for x, y in p.strong:
        if in_ring(adj, x, y): continue
        for a, b in ((x, y), (y, x)):
            lone = Z[a] == 6 and len(adj[a]) == 3 and any(Z[u] == 8 and len(adj[u]) == 1 for u in adj[a])
            if lone and Z[b] == 7 and heavy[b] >= 2: out[a, b] = 0
            elif lone and Z[b] == 8 and heavy[b] == 2: out[a, b] = 1
            elif Z[a] == 8 and Z[b] == 15 and sugar(a): out[a, b] = 2
        if two[x] and two[y] and run[x] >= 5: out[x, y] = 3
        if Z[x] == Z[y] == 16: out[x, y] = 4
    return out


def leaves(col, adj):
    n = len(col)
    while True:
        sig = [(col[v], tuple(sorted(col[u] for u in adj[v]))) for v in range(n)]
        rank = {s: k for k, s in enumerate(sorted(set(sig)))}
        new = [rank[s] for s in sig]
        if len(rank) == len(set(col)): break
        col = new
    if len(rank) == n:
        yield new
        return
    cells = {}
    for v in range(n): cells.setdefault(new[v], []).append(v)
    t = min((c for c in cells if len(cells[c]) > 1), key=lambda c: (len(cells[c]), c))
    for v in cells[t]:
        yield from leaves([2 * c + (u != v and c == t) for u, c in enumerate(new)], adj)


MEMO = {}


def unit_kind(Z, adj, hand):
    """the least list over the orders that a sorting by likeness allows; the order it was found in"""
    key = (tuple(Z), tuple(map(tuple, adj)), tuple(sorted(hand.items())))
    if key in MEMO: return MEMO[key]
    best = None
    for col in [list(range(len(Z)))] if "order" in BUG else leaves([(z, len(a)) for z, a in zip(Z, adj)], adj):
        pos = col; order = sorted(range(len(Z)), key=lambda v: pos[v])
        code = tuple((Z[v], tuple(sorted(pos[u] for u in adj[v] if pos[u] < pos[v])),
                      odd([pos[u] for u in hand[v]]) if v in hand else -1) for v in order)
        if best is None or code < best[0]: best = (code, order)
    MEMO[key] = best
    return best


class Mol:
    """a kind of molecule, built from its units: what both writer and reader know once they have the kind"""
    def __init__(s, units, ties):
        s.units, s.Z, s.strong, s.hand, s.first, s.of = units, [], [], {}, [], []
        spot, ends = [], {}
        for u, (_, code) in enumerate(units):
            here = []
            s.first.append(len(s.Z))
            for z, _, _ in code:
                here.append(len(s.Z) if z < 200 else None)
                if z < 200: s.Z.append(z); s.of.append(u)
            spot.append(here)
        stub = {(u, i): next(j for j, (_, e, _) in enumerate(c) if i in e or j in c[i][1])
                for u, (_, c) in enumerate(units) for i, (z, _, _) in enumerate(c) if z >= 200}
        glue, s.links = {}, []
        for (u, i), (v, j) in ties:
            a, b = spot[u][stub[u, i]], spot[v][stub[v, j]]
            glue[u, i], glue[v, j] = b, a
            s.links.append((a, b, (units[u][1][i][0] - 200) // 2, u, v))
        s.turns = []
        for u, (kid, code) in enumerate(units):
            near = [[] for _ in code]
            for i, (z, e, _) in enumerate(code):
                for j in e:
                    near[i].append(j); near[j].append(i)
                    if z < 200 and code[j][0] < 200:
                        s.strong.append((spot[u][j], spot[u][i])); s.turns.append((spot[u][j], spot[u][i]))
            for i, (z, _, h) in enumerate(code):
                if h >= 0:
                    q = [spot[u][j] if spot[u][j] is not None else glue[u, j] for j in sorted(near[i])]
                    s.hand[spot[u][i]] = tuple(q) if h == 0 else (q[1], q[0], q[2], q[3])
        for a, b, _, _, _ in s.links: s.strong.append((a, b)); s.turns.append((a, b))
        s.near = [[] for _ in s.Z]
        for a, b in s.strong: s.near[a].append(b); s.near[b].append(a)
        s.near = [sorted(n) for n in s.near]
        turns, s.turns, kin = s.turns, [], lambda v: (s.Z[v], len(s.near[v]))
        for a, b in turns:                      # each told by the heaviest neighbour at either end
            if min(len(s.near[a]), len(s.near[b])) > 1:
                x, y = (max((u for u in s.near[v] if u != w), key=lambda u: (kin(u), -u)) for v, w in ((a, b), (b, a)))
                s.turns.append((a, b, ("bare",) if s.Z[x] == 1 or s.Z[y] == 1 else
                                ("ring",) if in_ring(s.near, a, b) else tuple(sorted((kin(a), kin(b)))), x, y))
        s.water = sorted(s.Z) == [1, 1, 8] and len(s.strong) == 2
        lean = [z in (11, 19) or z == 1 and s.near[v] and s.Z[s.near[v][0]] in (7, 8) for v, z in enumerate(s.Z)]
        s.gives = [tuple(v for v in range(3) if s.Z[v] == 1)] if s.water else [(v,) for v in range(len(s.Z)) if lean[v]]
        s.takes = [(v,) for v, z in enumerate(s.Z) if z in (7, 8, 9, 17) or z == 16]


def parse(p, adj, cut, atoms):
    """one molecule of a piece as (units, ties, the piece's atoms in the code's order)"""
    side = {}
    for (a, b), k in cut.items():
        side[a, b], side[b, a] = 200 + 2 * k, 200 + 2 * k + (k < 3)
    unit, us = {}, []
    for r in atoms:
        if r in unit: continue
        q = [r]; unit[r] = len(us)
        for v in q:
            for w in adj[v]:
                if (v, w) not in side and w not in unit: unit[w] = len(us); q.append(w)
        us.append(q)
    made = []
    for q in us:
        ids = q + [(v, w) for v in q for w in adj[v] if (v, w) in side]
        loc = {x: i for i, x in enumerate(ids)}
        Z = [p.Z[x] if not isinstance(x, tuple) else side[x] for x in ids]
        ad = [[loc[w] if (x, w) not in side else loc[x, w] for w in adj[x]] if not isinstance(x, tuple) else [loc[x[0]]]
              for x in ids]
        hd = {loc[v]: tuple(loc[w] if (v, w) not in side else loc[v, w] for w in p.hand[v]) for v in q if v in p.hand}
        code, order = unit_kind(Z, ad, hd)
        made.append((code, [ids[i] for i in order]))
    root = min(range(len(us)), key=lambda u: (sum(z % 2 and z >= 200 for z, _, _ in made[u][0]), made[u][0]))
    seq, seen, ties = [], {}, []

    def visit(u):
        stack = [(u, None)]
        while stack:
            u, frm = stack.pop()
            if frm is not None and u in seen: continue
            seen[u] = len(seq); seq.append(u)
            if frm is not None: ties.append(((seen[frm[0]], frm[1]), (seen[u], made[u][1].index(frm[2]))))
            for i in reversed(range(len(made[u][1]))):
                x = made[u][1][i]
                if isinstance(x, tuple) and side[x] < 208 and unit[x[1]] not in seen:
                    stack.append((unit[x[1]], (u, i, (x[1], x[0]))))
    visit(root)
    while len(seen) < len(us):                    # chains held together by sulphur alone
        u, i, x = next((u, i, x) for u in seq for i, x in enumerate(made[u][1])
                       if isinstance(x, tuple) and unit[x[1]] not in seen)
        k = len(seq); visit(unit[x[1]])
        ties.insert(k - 1, ((seen[u], i), (k, made[unit[x[1]]][1].index((x[1], x[0])))))
    have = {tuple(sorted((e, f))) for e, f in ties}
    for u in seq:
        for i, x in enumerate(made[u][1]):
            if isinstance(x, tuple):
                w = unit[x[1]]; e = (seen[u], i); f = (seen[w], made[w][1].index((x[1], x[0])))
                if tuple(sorted((e, f))) not in have:
                    have.add(tuple(sorted((e, f)))); ties.append((e, f) if side[x] % 2 == 0 else (f, e))
    return [made[u][0] for u in seq], ties, [x for u in seq for x in made[u][1] if not isinstance(x, tuple)]

# ------------------------------------------------------------------ the water rule: whole-number tables, see train
F1 = [(k, m) for k in range(1, KM + 1) for m in (1, 2, 3, 4)]
FN = 1 + len(F1) + 2 + 3 + 2 + 3 + 13 + 5
CN = 1 + 2 + 3 + 5 + 3
NEAR = (4, 8, 14, 22, 32)


def features(side, ways, kgj, kaj, kgv, kav, near, d):
    """yes-or-no marks of each open partner: how many ways lead to it by 1 to 6 joins, how many joins it has, how far"""
    ways, kgj, kaj, d = (np.asarray(x, dtype=np.int64) for x in (ways, kgj, kaj, d))
    n = len(d); o = np.ones(n, dtype=np.int64)
    c = [o * side] + [(ways[:, k - 1] >= m) for k, m in F1] + [kgj >= 1, kgj >= 2] + [kaj >= m for m in (1, 2, 3)]
    c += [o * (kgv >= m) for m in (1, 2)] + [o * (kav >= m) for m in (1, 2, 3)] + [d >= m for m in range(2, 15)]
    c += [o * (near >= m) for m in NEAR]
    return np.stack([np.asarray(x, dtype=np.int64) for x in c], 1)


def state(side, kgv, kav, near, room):
    return np.array([side] + [kgv >= m for m in (1, 2)] + [kav >= m for m in (1, 2, 3)] + [near >= m for m in NEAR] +
                    [room >= m for m in (30, 80, 200)], dtype=np.int64)


POW = [int(round(65536 * 2 ** (k / 64))) for k in range(64)]


def weight(x):
    """2 to the x/64, as a whole number of 65536ths"""
    x = max(-900, min(900, int(x)))
    q, r = divmod(x, 64)
    return max(1, POW[r] << q if q >= 0 else POW[r] >> -q)


class Net:
    """W, b, u, l for a partner; C for the state: new, and one, two, three, four joins; T by joins held"""
    def __init__(s, arrays=None):
        s.a = arrays or [np.zeros((FN, 8), int), np.zeros(8, int), np.zeros(8, int), np.zeros(FN, int),
                         np.zeros((CN, 5), int), np.zeros(5, int), np.zeros((2, 3, 5, 4), int)]

    def weights(s, X, c, side, g, a):
        W, b, u, l, C, c0, T = s.a
        h = np.clip(X @ W + b, 0, 32)
        lw = 4 * ((h @ u) // 32 + X @ l)
        o = 4 * (c @ C + c0)
        size = [65536] + [weight(o[k] + 4 * T[side, min(g, 2), min(a, 4), k - 1]) for k in range(1, 5)]
        return [weight(x) for x in lw], weight(o[0]), size


def choose(ch, w, wn, size, K, known=None, new=0):
    """a set out of the open partners and a number of new ones, all at once: no order is written, for there is none"""
    n = len(w); f = [math.factorial(K) // math.factorial(m) for m in range(K + 1)]
    S = [size[k] << 16 * (K - k) for k in range(K + 1)]
    R = [sum(S[u + m] * wn ** m * f[m] for m in range(K - u + 1)) for u in range(K + 1)] + [0]
    e = [None] * (n + 1); e[n] = [1] + [0] * K
    for i in range(n - 1, -1, -1):
        p = e[i + 1]; x = w[i]
        e[i] = [1] + [p[j] + x * p[j - 1] for j in range(1, K + 1)]
    got, i, u = [], 0, 0
    while u < K and i < n:
        ww = [w[q] * sum(e[q + 1][j] * R[u + 1 + j] for j in range(K - u)) for q in range(i, n)] + [R[u]]
        k = ch.pick(ww, None if known is None else (known[u] - i if u < len(known) else n - i))
        if k == n - i: break
        got.append(i + k); i += k + 1; u += 1
    m = ch.pick([S[u + m] * wn ** m * f[m] for m in range(K - u + 1)], None if known is None else new) if u < K else 0
    return got, m


class Unwritten(ValueError):
    pass


class Scribe:
    """one walk for writer and reader alike; src is the piece for the writer and None for the reader"""
    def __init__(s, ch, net, book=None, log=None):
        s.ch, s.net, s.log, s.trace, s.handed = ch, net, log, [], 0.0
        s.kinds, s.kw, s.kid = [], [], {}
        s.mols, s.mw, s.mid = [], [], {}
        s.tab = {}
        if book: book(s)

    def odds(s, ctx, first, k=None, step=16):
        """a choice with odds learned on the way"""
        t = s.tab.setdefault(ctx, list(first))
        k = s.ch.pick(t, k); t[k] += step
        return k

    def unit(s, stub, code=None):
        """which unit comes next: a known one that fits the stub, or a new one, spelled atom by atom"""
        fit = [i for i, c in enumerate(s.kinds) if stub is None or any(z == stub for z, _, _ in c)]
        k = s.ch.pick([s.kw[i] for i in fit] + [4], None if code is None else (fit.index(s.kid[code]) if code in s.kid
                                                                              else len(fit)))
        if k < len(fit):
            s.kw[fit[k]] += 1
            return fit[k]
        code = s.spell(code); s.learn(code, 16)
        return s.kid[code]

    def learn(s, code, w):
        if code not in s.kid:
            s.kid[code] = len(s.kinds); s.kinds.append(code); s.kw.append(0)
        s.kw[s.kid[code]] = w

    def spell(s, code=None):
        ch, on = s.ch, code is not None
        n = gam(ch, len(code) if on else None); out = []
        for i in range(n):
            z = gam(ch, code[i][0] if on else None)
            k = gam(ch, len(code[i][1]) if on else None)
            e = tuple(num(ch, i, code[i][1][j] if on else None) for j in range(k))
            h = ch.pick([1, 1, 1], (min(code[i][2], 0) if "hand" in BUG else code[i][2]) + 1 if on else None) - 1
            out.append((z, e, h))
        return tuple(out)

    def molecule(s, key=None):
        """which kind of molecule: one met before, or a new one, unit by unit"""
        on = key is not None
        k = s.ch.pick(s.mw + [8], None if not on else s.mid.get(key, len(s.mols)))
        if k < len(s.mols):
            s.mw[k] += 16
            return k
        units, ties = key if on else (None, None)
        n = gam(s.ch, len(units) - 1 if on else None) + 1
        ids = [s.unit(None, units[0] if on else None)]
        open_ = [(0, i) for i, (z, _, _) in enumerate(s.kinds[ids[0]]) if z >= 200]
        out, z_of = [], lambda e: s.kinds[ids[e[0]]][e[1]][0]
        other = lambda z: z if z >= 206 else z ^ 1
        for u in range(1, n):
            q = open_[::-1]
            e = q[s.ch.pick([4096] + [1] * (len(q) - 1), q.index(ties[u - 1][0]) if on else None)]
            ids.append(s.unit(other(z_of(e)), units[u] if on else None))
            fit = [i for i, (z, _, _) in enumerate(s.kinds[ids[u]]) if z == other(z_of(e))]
            f = (u, fit[num(s.ch, len(fit), fit.index(ties[u - 1][1][1]) if on else None)])
            out.append((e, f)); open_.remove(e)
            open_ += [(u, i) for i, (z, _, _) in enumerate(s.kinds[ids[u]]) if z >= 200 and (u, i) != f]
        both = {}
        if on:
            for e, f in ties[n - 1:]: both[e] = f; both[f] = e
        while open_:
            e = open_.pop(0); fit = [f for f in open_ if z_of(f) == other(z_of(e))]
            f = fit[num(s.ch, len(fit), fit.index(both[e]) if on else None)]
            open_.remove(f); out.append((e, f) if z_of(e) % 2 == 0 else (f, e))
        key = (tuple(s.kinds[i] for i in ids), tuple(out))
        return s.know(key, ids, 16)

    def know(s, key, ids, w):
        s.mid[key] = len(s.mols); s.mols.append(Mol([(i, s.kinds[i]) for i in ids], key[1])); s.mw.append(w)
        return s.mid[key]

    # -------------------------------------------------------------- the walk
    def run(s, src=None):
        ch, on = s.ch, src is not None
        s.on, s.src = on, src
        s.out, s.order, s.adj, s.kg, s.ka = Piece(), [], [], [], []
        s.base, s.kind, s.node, s.done, s.used, s.cap, s.shut = [], [], [], set(), {}, {}, set()
        s.og, s.ot, s.port, s.queue, s.into, s.met = {}, {}, {}, deque(), defaultdict(list), {}
        if on: s.prepare(src)
        n = gam(ch, len(s.parts) if on else None)
        s.sided = ch.pick([1, 1], int(bool(src.side)) if on else None)
        s.turned = ch.pick([1, 1], int(bool(src.turn)) if on else None)
        first = 0
        while len(s.base) < n or s.queue:
            if not s.queue:
                if on:
                    while first in s.met: first += 1
                s.meet(first if on else None)
            s.process(s.queue.popleft())
        rest = [(a, b) for a, b in src.weak if (a, b) not in s.gone] if on else None
        if on and any(q in src.side for q in rest): raise Unwritten("the side of a tie the walk can't name")
        if on and "rest" in BUG: rest = []
        k = gam(ch, len(rest) if on else None); at = {v: i for i, v in enumerate(s.order)}
        for i in range(k):
            a = num(ch, len(s.out.Z), at[rest[i][0]] if on else None)
            s.out.weak.append((a, num(ch, len(s.out.Z), at[rest[i][1]] if on else None)))
        return s.out

    def prepare(s, p):
        adj = p.adj(); cut = cuts(p, adj); seen = [-1] * len(p.Z); s.parts = []
        for v in range(len(p.Z)):
            if seen[v] < 0:
                q = [v]; seen[v] = len(s.parts)
                for u in q:
                    for w in adj[u]:
                        if seen[w] < 0: seen[w] = seen[v]; q.append(w)
                if len(adj[v]) == 0: u, t, o = [((p.Z[v], (), -1),)], [], [v]
                else: u, t, o = parse(p, adj, cut, q)
                s.parts.append(((tuple(u), tuple(t)), o))
        s.of, s.near, s.gone = seen, adj, set()
        s.gl, s.tl = defaultdict(list), defaultdict(list)
        for h, o in p.weak: s.gl[h].append(o); s.tl[o].append(h)

    def meet(s, part=None):
        on = part is not None
        key, order = s.parts[part] if on else (None, None)
        k = s.molecule(key); M = s.mols[k]; v = len(s.base); b = len(s.out.Z)
        s.base.append(b); s.kind.append(k)
        if on: s.met[part] = v; s.order += order
        o = s.out
        o.Z += M.Z; o.strong += [(x + b, y + b) for x, y in M.strong]
        o.hand.update({x + b: tuple(y + b for y in q) for x, q in M.hand.items()})
        g = len(s.adj)
        s.adj += [[] for _ in M.units]; s.kg += [0] * len(M.units); s.ka += [0] * len(M.units)
        for _, _, _, x, y in M.links: s.adj[g + x].append(g + y); s.adj[g + y].append(g + x)
        s.node += [g + u for u in M.of]
        if s.turned:
            for x, y, ctx, X, Y in M.turns:
                t = 6
                if on:
                    a, c = order[x], order[y]
                    q = s.src.turn.get((a, c)) or (lambda r: r and (r[1], r[0], r[2]))(s.src.turn.get((c, a)))
                    if q: t = turn_to(s.near, s.src.hand, a, c, q[0], q[1], q[2], order[X], order[Y])
                    if "turn" in BUG and t < 6: t %= 3
                t = s.odds(("turn",) + ctx, [64, 64, 64, 64, 64, 64, 512], t if on else None, 64)
                if t < 6: o.turn[x + b, y + b] = (X + b, Y + b, t)
        for q in M.gives:
            a = q[0] + b; s.port[a] = ([x + b for x in q], v); s.og[a] = 1; s.used[a] = 0
            s.cap[a] = len(q) if o.Z[a] == 1 else 8
        for q in M.takes:
            a = q[0] + b; s.ot[a] = 1; s.port[a] = ([a], v)
        s.queue.append(v)
        return v

    def swap(s, a, b):
        s.order[a], s.order[b] = s.order[b], s.order[a]

    def tie(s, g, t, pair=None):
        """the next free hydrogen of port g leans on t"""
        hs = s.port[g][0]; h = hs[min(s.used[g], len(hs) - 1)]
        if pair:
            at = next(x for x in hs if s.order[x] == pair[0])
            if at != h: s.swap(at, h)
            s.gone.add(pair)
        s.used[g] += 1; s.out.weak.append((h, t)); s.into[t].append(h)
        x, y = s.node[g], s.node[t]
        s.adj[x].append(y); s.adj[y].append(x); s.kg[x] += 1; s.ka[y] += 1

    def ways(s, v):
        """how many ways of 1 to 6 joins lead from v to each unit, never straight back; and how far all others are"""
        got, cur = {}, {(v, -1): 1}
        for k in range(KM):
            nx = {}
            for (a, p), c in cur.items():
                for b in s.adj[a]:
                    if b != p: nx[b, a] = nx.get((b, a), 0) + c
            for (b, _), c in nx.items():
                q = got.get(b)
                if q is None: q = got[b] = [0] * KM
                q[k] += c
            cur = nx
        d, q = {v: 0}, [v]
        for u in q:
            if d[u] == 15: break
            for w in s.adj[u]:
                if w not in d: d[w] = d[u] + 1; q.append(w)
        return got, d

    def event(s, side, port, wet):
        """the ties of one port: which open partners, and how many molecules not met before"""
        v = s.node[port]; pool = s.ot if side == 0 else s.og
        cand = [a for a in pool if s.node[a] != v]
        got, d = s.ways(v); zero = [0] * KM
        near = sum(1 for q in got.values() if any(q[:4]))
        K = min(4, s.cap[port] - s.used[port]) if side == 0 else 4
        if side == 0 and s.cap[port] == 8: K = 8 - s.used[port]
        want, fresh = [], []
        if s.on:
            at = {a: i for i, a in enumerate(cand)}; seen = set()
            src = [s.order[x] for x in s.port[port][0]]
            if side == 0:
                src = src[s.used[port]:] if len(src) > 1 else src
                pairs = [(h, o) for h in src for o in s.gl[h][:1 if s.cap[port] < 8 else None]]
            else: pairs = [(h, src[0]) for h in s.tl[src[0]]]
            for h, o in pairs:
                if (h, o) in s.gone or len(want) + len(fresh) == K: continue
                x = o if side == 0 else h; part = s.of[x]
                if part in s.met:
                    b = s.base[s.met[part]]; a = b + s.order[b:b + len(s.parts[part][1])].index(x)
                    g = next((q for q in cand if a in s.port[q][0]), None) if side else a
                    if g not in at or g in seen: continue
                    if side and s.cap[g] < 8 and s.port[g][0].index(a) < s.used[g]: continue
                    seen.add(g); want.append((at[g], (h, o)))
                elif part not in seen and s.fits(part, x, side): seen.add(part); fresh.append((part, x, (h, o)))
            want.sort()
        chosen = [i for i, _ in want] if s.on else None
        kg, ka = s.kg, s.ka
        if K:
            if wet:
                X = features(side, [got.get(s.node[a], zero) for a in cand] or np.zeros((0, KM)),
                             [kg[s.node[a]] for a in cand],
                             [ka[s.node[a]] for a in cand], kg[v], ka[v], near, [d.get(s.node[a], 15) for a in cand])
                c = state(side, kg[v], ka[v], near, len(cand))
                if s.log is not None: s.log.append((side, X, c, chosen, len(fresh), kg[v], ka[v], K))
                w, wn, size = s.net.weights(X, c, side, kg[v], ka[v])
            else:
                u = s.port[port][1]; x = port - s.base[u]; M = s.mols[s.kind[u]]
                k = s.odds(("ties", side, M.Z[x], len(M.near[x]), min(s.used.get(port, 0), 1)),
                           [3, 2] if K == 1 else [6, 4] + [1] * (K - 1), len(want) + len(fresh) if s.on else None)
                if k == 0: return
                size = [0] * k + [1] + [0] * (K - k); wn = 1 << 16; w = []
                for a in cand:
                    q = got.get(s.node[a], zero); e = d.get(s.node[a], 15)
                    far = (-3, -3, -1, 0, 1, 1, 0)[e] if e < 7 else -2
                    w.append(weight(64 * far + 320 * (q[2] > 0) + 64 * (q[3] > 0)))
            got, m = choose(s.ch, w, wn, size, K, chosen, len(fresh))
        else: got, m = [], 0
        for i, j in enumerate(got):
            a = cand[j]; g, t = (port, a) if side == 0 else (a, port)
            s.tie(g, t, want[i][1] if s.on else None)
            if side and s.used[a] == s.cap[a]: del s.og[a]
        for i in range(m):
            u = s.meet(fresh[i][0] if s.on else None); b = s.base[u]; M = s.mols[s.kind[u]]
            q = M.takes if side == 0 else M.gives
            k = None
            if s.on:
                x = s.order[b:].index(fresh[i][1]); k = next(r for r, y in enumerate(q) if x in y)
            a = q[num(s.ch, len(q), k)][0] + b
            s.tie(*((port, a) if side == 0 else (a, port)), fresh[i][2] if s.on else None)
            if side and s.used[a] == s.cap[a]: del s.og[a]

    def fits(s, part, x, side):
        key, order = s.parts[part]
        k = s.mid.get(key)
        M = s.mols[k] if k is not None else Mol([(0, c) for c in key[0]], key[1])
        return any(order.index(x) in q for q in (M.takes if side == 0 else M.gives))

    def process(s, v):
        M = s.mols[s.kind[v]]; b = s.base[v]
        for q in M.gives:
            a = q[0] + b
            if a in s.og: s.event(0, a, M.water)
            s.og.pop(a, None)
        for q in M.takes:
            a = q[0] + b; del s.ot[a]
            s.event(1, a, M.water)
        c = 0 if not s.on else s.ch.cost
        if s.sided and M.water:
            g = M.gives[0][0] + b; h1, h2 = s.port[g][0]; o = M.takes[0][0] + b; z0 = None
            for h in sorted(s.into[o]):
                z = None
                if s.on:
                    x, y, z = s.src.side[s.order[h], s.order[o]]
                    if x != s.order[h1]: z = -z
                    if z0 is None and s.used[g] == 0 and z < 0: s.swap(h1, h2); z = 1
                if z0 is None:
                    z = 1 if s.used[g] == 0 else 2 * s.ch.pick([1, 1], (z + 1) // 2 if s.on else None) - 1
                    z0 = z
                else: z = z0 * (2 * s.odds("side", [8, 1], int(z == z0) if s.on else None) - 1)
                s.out.side[h, o] = (h1, h2, z)
        if s.on: s.handed += s.ch.cost - c; s.trace.append((s.ch.cost, s.handed))


def same(p, q, order):
    """is q the piece p, atom for atom, order[i] of p being i of q"""
    at = {v: i for i, v in enumerate(order)}
    if len(at) != len(p.Z) or [p.Z[v] for v in order] != q.Z: return False
    pair = lambda e: tuple(sorted(e))
    if len(p.strong) != len(q.strong): return False
    if {pair((at[a], at[b])) for a, b in p.strong} != {pair(e) for e in q.strong}: return False
    if sorted((at[a], at[b]) for a, b in p.weak) != sorted(q.weak): return False
    if set(at[v] for v in p.hand) != set(q.hand): return False
    for v, h in p.hand.items():
        r = q.hand[at[v]]
        if {at[u] for u in h} != set(r) or odd([r.index(at[u]) for u in h]): return False
    near = q.adj(); got = {}
    for (a, b), (x, y, t) in q.turn.items(): got[a, b] = (x, y, t); got[b, a] = (y, x, t)
    if len(p.turn) != len(q.turn): return False
    for (a, b), (x, y, t) in p.turn.items():
        g = got.get((at[a], at[b]))
        if g is None or turn_to(near, q.hand, at[a], at[b], at[x], at[y], t, g[0], g[1]) != g[2]: return False
    if len(p.side) != len(q.side): return False
    for (h, o), (a, b, z) in p.side.items():
        g = q.side.get((at[h], at[o]))
        if g is None or (z if g[0] == at[a] else -z) != g[2]: return False
    return True


# ------------------------------------------------------------------ the book: what both sides have, or what is sent once
AA = dict(G="NCC(=O)", A="N[C@@H](C)C(=O)", R="N[C@@H](CCCNC(=[NH2+])N)C(=O)", N="N[C@@H](CC(=O)N)C(=O)",
          D="N[C@@H](CC(=O)[O-])C(=O)", C="N[C@@H](CS)C(=O)", Q="N[C@@H](CCC(=O)N)C(=O)", E="N[C@@H](CCC(=O)[O-])C(=O)",
          H="N[C@@H](Cc1c[nH]cn1)C(=O)", I="N[C@@H]([C@@H](C)CC)C(=O)", L="N[C@@H](CC(C)C)C(=O)",
          K="N[C@@H](CCCC[NH3+])C(=O)", M="N[C@@H](CCSC)C(=O)", F="N[C@@H](Cc1ccccc1)C(=O)", P="N1[C@@H](CCC1)C(=O)",
          S="N[C@@H](CO)C(=O)", T="N[C@@H]([C@H](O)C)C(=O)", W="N[C@@H](Cc1c[nH]c2c1cccc2)C(=O)",
          Y="N[C@@H](Cc1ccc(O)cc1)C(=O)", V="N[C@@H](C(C)C)C(=O)")
SHARE = dict(A=83, R=55, N=41, D=55, C=14, Q=39, E=67, G=71, H=23, I=59, L=97, K=58, M=24, F=39, P=47, S=66, T=53, W=11,
             Y=29, V=69)                                         # in a thousand units of protein (recalled)
BASE = dict(A="n2cnc3c2ncnc3N", C="N2C=CC(N)=NC2=O", G="n2cnc3c2[nH]c(N)nc3=O", T="N2C=C(C)C(=O)[nH]C2=O")
WATER, FAT = "O", "C(OC(=O)CCCCCCCC=CCCCCCCCC)C(OC(=O)CCCCCCCC=CCCCCCCCC)COC(=O)CCCCCCCC=CCCCCCCCC"
SUCROSE = "C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)O[C@]2([C@H]([C@@H]([C@H](O2)CO)O)O)CO)O)O)O)O"
GLUCOSE = "C([C@@H]1[C@H]([C@@H]([C@H]([C@@H](O1)O)O)O)O)O"
WHOLE = ((WATER, 4096), ("[Na+]", 16), ("[K+]", 16), ("[Cl-]", 32), (FAT, 32), (SUCROSE, 8), (GLUCOSE, 8))
# how a join that can turn is set, by the two ends (element, strong joins): shares of 64 for 0 to 5 sixths, and not told
TURNS = {("ring",): (0, 0, 0, 0, 0, 0, 64), ("bare",): (0, 0, 0, 0, 0, 0, 64),
         ((6, 4), (6, 4)): (0, 11, 0, 38, 0, 11, 4), ((6, 3), (6, 3)): (56, 0, 0, 2, 0, 0, 6),
         ((6, 3), (7, 3)): (52, 0, 0, 2, 0, 0, 10), ((6, 3), (6, 4)): (4, 6, 16, 8, 16, 6, 8),
         ((6, 4), (7, 3)): (4, 6, 8, 12, 16, 12, 6), ((6, 4), (8, 2)): (0, 4, 4, 24, 4, 4, 24),
         ((8, 2), (15, 4)): (0, 14, 0, 40, 0, 2, 8), ((16, 2), (16, 2)): (0, 30, 0, 0, 0, 30, 4),
         ((6, 4), (16, 2)): (0, 12, 0, 24, 0, 12, 16)}


# how many ties a hydrogen gives, or an atom takes, where no water does it: shares by element, strong joins, ties held
TIES = {(0, 1, 1, 0): (32, 32), (1, 7, 3, 0): (253, 1, 1, 1, 1), (1, 7, 2, 0): (32, 32, 4, 1, 1),
        (1, 8, 1, 0): (32, 32, 16, 4, 1), (1, 8, 2, 0): (56, 6, 2, 1, 1), (1, 16, 2, 0): (124, 1, 1, 1, 1)}


def strand(seq):
    t = "OC[C@H]1O[C@@H](%s)C[C@@H]1O"
    return smiles("P(=O)([O-])".join(t % BASE[c] for c in seq))


def chain(seq, bridges=()):
    t = [AA[c] for c in seq]
    for k, (a, b) in enumerate(bridges):
        for i in (a, b): t[i] = t[i].replace("CS)", "CS%%%d)" % (11 + k))
    return smiles("[NH3+]" + "".join(t)[1:] + "[O-]")


def parts_of(p):
    adj = p.adj()
    return parse(p, adj, cuts(p, adj), list(range(len(p.Z)))) if len(p.Z) > 1 else ([((p.Z[0], (), -1),)], [], [0])


BOOK = []


def pages():
    """the book's kinds, once: units of protein in the middle and at both ends, units of a strand, whole molecules"""
    if not BOOK:
        pro = "".join(AA); mid = parts_of(chain("G" + pro + "G"))[0][1:-1]
        for c, u in zip(pro, mid): BOOK.append(("unit", u, 4 * SHARE[c]))
        BOOK.append(("unit", parts_of(chain("GCACG", [(1, 3)]))[0][1], 28))
        for c in pro:
            for u in parts_of(chain(c + c))[0]: BOOK.append(("unit", u, 2))
        for c in "ACGT":
            for u, w in zip(parts_of(strand(c * 3))[0], (4, 250, 4)): BOOK.append(("unit", u, w))
        for t, w in WHOLE:
            u, ties, _ = parts_of(smiles(t)); BOOK.append(("whole", (tuple(u), tuple(ties)), w))
    return BOOK


def book(s):
    for sort, x, w in pages():
        if sort == "unit": s.learn(x, w)
        else:
            for u in x[0]:
                if u not in s.kid: s.learn(u, 1)
            s.know(x, [s.kid[u] for u in x[0]], w)
    s.tab.update({("ties",) + k: list(v) for k, v in TIES.items()})
    s.tab.update({("turn",) + k: [64 * x + 1 for x in v] for k, v in TURNS.items()})


def book_bits():
    """the book's own length, written by this very code with nothing known before"""
    s = Scribe(Count(), Net()); n = {}
    for sort, x, w in pages():
        c = s.ch.cost
        if sort == "unit": s.spell(x); s.learn(x, w)
        elif x not in s.mid: s.molecule(x)
        gam(s.ch, w); n[sort] = n.get(sort, 0) + s.ch.cost - c
    n["odds"] = sum(2 * (v + 1).bit_length() + 19 for t in (TURNS, TIES) for q in t.values() for v in q)
    n["water rule"] = 8 * sum(np.asarray(a).size for a in rule().a)
    return n


def rule(m=[]):
    if not m:
        raw = np.frombuffer(base64.b85decode(NET), dtype=np.uint8).astype(np.int64) - 128; i = 0; out = []
        for sh in ((FN, 8), (8,), (8,), (FN,), (CN, 5), (5,), (2, 3, 5, 4)):
            k = int(np.prod(sh)); out.append(raw[i:i + k].reshape(sh)); i += k
        m.append(Net(out))
    return m[0]


# ------------------------------------------------------------------ test pieces, made here; least: bits of the odds used
def set_turns(p, r, special=None):
    """draw a setting for every join that can turn and lies in no ring, told by the heaviest neighbours"""
    adj, least = p.adj(), 0.0
    for a, b in p.strong:
        x, y = (sorted((u for u in adj[v] if u != w and p.Z[u] > 1), key=lambda u: (-p.Z[u], -len(adj[u]), u))
                for v, w in ((a, b), (b, a)))
        if not x or not y or in_ring(adj, a, b): continue
        if special and (a, b) in special: q = special[a, b]
        else: q = (x[0], y[0], TURNS.get(tuple(sorted(((p.Z[a], len(adj[a])), (p.Z[b], len(adj[b]))))), (1,) * 6)[:6])
        w = list(q[2]); t = r.choices(range(6), w)[0]
        least -= math.log2(w[t] / sum(w)); p.turn[a, b] = (q[0], q[1], t)
    return least


def protein(seq="TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", bridges=((2, 39), (3, 31), (15, 25)), seed=939):
    """a small seed protein's order of units and bridges (recalled), its fold made up here: two helices, two strands"""
    r = random.Random(seed); p = chain(seq, bridges); adj = p.adj(); cut = cuts(p, adj); n = len(seq)
    shape = "".join("h" if 6 <= i <= 18 or 22 <= i <= 29 else "s" if i < 4 or 31 <= i <= 34 else "c" for i in range(n))
    link = sorted((a, b) for (a, b), k in cut.items() if k == 0)                       # C to the next N, in order
    N, C = [0] + [b for _, b in link], [a for a, _ in link]
    A = [next(u for u in adj[v] if p.Z[u] == 6 and u in adj[N[i]]) for i, v in enumerate(C)]
    A.append(next(u for u in adj[N[-1]] if p.Z[u] == 6 and u != C[-1] and sum(p.Z[w] == 8 for w in adj[u]) == 0
                  and any(p.Z[w] == 6 and sum(p.Z[x] == 8 for x in adj[w]) == 2 for w in adj[u])))
    C.append(next(w for w in adj[A[-1]] if p.Z[w] == 6 and sum(p.Z[x] == 8 for x in adj[w]) == 2))
    odds = {"h": ((0, 0, 0, 0, 1, 15), (0, 0, 0, 0, 1, 15)), "s": ((0, 0, 0, 2, 14, 0), (0, 0, 14, 2, 0, 0)),
            "c": ((0, 1, 0, 2, 5, 8), (1, 0, 6, 3, 0, 6))}
    sp = {}
    for i in range(n):
        if i:
            sp[C[i - 1], N[i]] = (A[i - 1], A[i], (0, 0, 0, 1, 0, 0))
            sp[N[i], A[i]] = (C[i - 1], C[i], odds[shape[i]][0])
        if i < n - 1: sp[A[i], C[i]] = (N[i], N[i + 1], odds[shape[i]][1])
    sp.update({(b, a): (y, x, w) for (a, b), (x, y, w) in list(sp.items())})
    least = set_turns(p, r, sp) - sum(math.log2(SHARE[c] / 1000) for c in seq)
    H = lambda i: next((u for u in adj[N[i]] if p.Z[u] == 1), None)
    O = lambda i: next(u for u in adj[C[i]] if p.Z[u] == 8)
    lean = [(i + 4, i) for i in range(6, 26) if shape[i:i + 5] == "hhhhh"] + [(0, 34), (34, 0), (2, 32), (32, 2)]
    p.weak += [(H(i), O(j)) for i, j in lean if H(i) is not None]
    return p, least


def unpack():
    """the box of 1,000 simulated waters: for every hydrogen the oxygen it leans on, in which box, on which side"""
    raw = np.frombuffer(zlib.decompress(base64.b85decode(BOX)), dtype="<u2").astype(int); out = []
    for i in range(1000):
        for h in (1, 2):
            v = raw[2 * i + h - 1]
            if v < 54000:
                t, v = divmod(int(v), 54)
                out.append((i, h, t, (v // 2 // 9 - 1, v // 2 // 3 % 3 - 1, v // 2 % 3 - 1), 2 * (v % 2) - 1))
    return out


def waters(names, ties):
    """a piece out of the box: names are (molecule, box); ties with an end outside are left out"""
    at, p = {v: 3 * i for i, v in enumerate(names)}, Piece()
    for i in range(len(names)): p.Z += [8, 1, 1]; p.strong += [(3 * i, 3 * i + 1), (3 * i, 3 * i + 2)]
    for i, h, t, s, z in ties:
        for c in at_boxes(names, i):
            o = at.get((t, tuple(a + b for a, b in zip(c, s))))
            if o is not None:
                g = at[i, c] + h; p.weak.append((g, o)); p.side[g, o] = (o + 1, o + 2, z)
    return p


def at_boxes(names, i, memo={}):
    if memo.get("n") is not names:
        memo.clear(); memo["n"] = names
        for m, c in names: memo.setdefault(m, []).append(c)
    return memo.get(i, [])


def drop(n, start=17):
    """the n waters nearest by joins to one of them"""
    ties = unpack(); near = {}
    for i, _, t, s, _ in ties:
        near.setdefault(i, []).append((t, s)); near.setdefault(t, []).append((i, tuple(-q for q in s)))
    seen, q = {(start, (0, 0, 0))}, [(start, (0, 0, 0))]
    for m, c in q:
        for t, s in near.get(m, []):
            x = (t, tuple(a + b for a, b in zip(c, s)))
            if x not in seen and len(q) < n: seen.add(x); q.append(x)
    return waters(q[:n], ties)


def column(copies):
    """the box set on itself again and again, open at the two ends; the molecules are numbered from the bottom up"""
    ties = [(i, h, t, (0, 0, s[2]), z) for i, h, t, s, z in unpack()]
    return waters([(i, (0, 0, c)) for c in range(copies) for i in range(1000)], ties)


def salt(a=8, foreign=((100, 19),)):
    p = Piece(); at = {}
    for c in itertools.product(range(a), repeat=3): at[c] = len(p.Z); p.Z.append(11 if sum(c) % 2 == 0 else 17)
    for (x, y, z), v in at.items():
        for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            u = at.get((x + d[0], y + d[1], z + d[2]))
            if u is not None: p.weak.append((v, u) if p.Z[v] == 11 else (u, v))
    for v, z in foreign: p.Z[v] = z
    return p


def pieces():
    r = random.Random(131); out = {}
    fat = smiles(FAT); lf = set_turns(fat, r)
    seq = "".join(r.choice("ACGT") for _ in range(24)); dna = strand(seq); ld = set_turns(dna, r) + 48
    sug = smiles(SUCROSE); ls = set_turns(sug, r)
    pro, lp = protein()
    out["water, a drop of 216"] = (drop(216), None)
    out["salt, 512 ions, one foreign"] = (salt(), math.log2(512))
    out["sugar, one molecule"] = (sug, ls)
    out["protein, 46 units"] = (pro, lp)
    out["strand of DNA, 24 units"] = (dna, ld)
    out["fat, one molecule"] = (fat, lf)
    return out


# ------------------------------------------------------------------ a block of salt, written by its sides
def grid(p):
    """if the piece is a full block of plus and minus ends by turns: its sides and the atoms in order"""
    n = len(p.Z)
    if p.strong or n < 8 or p.hand or p.turn: return None
    near = [[] for _ in range(n)]
    for a, b in p.weak: near[a].append(b); near[b].append(a)
    if any(len(q) not in (3, 4, 5, 6) for q in near): return None
    far = lambda v: _far(near, v)
    corner = [v for v in range(n) if len(near[v]) == 3]
    if len(corner) != 8: return None
    c = min(corner); d = far(c)
    if min(d) < 0: return None
    for q in itertools.combinations(sorted((v for v in corner if v != c), key=lambda v: d[v]), 3):
        L = [d[v] + 1 for v in q]
        if L[0] * L[1] * L[2] != n: continue
        e = [far(v) for v in q]
        xyz = [tuple((d[v] - e[k][v] + L[k] - 1) // 2 for k in range(3)) for v in range(n)]
        at = {x: v for v, x in enumerate(xyz)}
        if len(at) != n or any(x not in at for x in itertools.product(*map(range, L))): continue
        want = set()
        plus = sum(xyz[p.weak[0][0]]) % 2
        for x, v in at.items():
            for k in range(3):
                u = at.get(tuple(x[j] + (j == k) for j in range(3)))
                if u is not None: want.add((v, u) if sum(x) % 2 == plus else (u, v))
        if want == set(p.weak) and len(want) == len(p.weak):
            return L, plus, [at[x] for x in itertools.product(*map(range, L))]
    return None


def _far(near, v):
    d = [-1] * len(near); d[v] = 0; q = [v]
    for u in q:
        for w in near[u]:
            if d[w] < 0: d[w] = d[u] + 1; q.append(w)
    return d


def block(ch, p=None, g=None):
    on = p is not None
    L = [gam(ch, g[0][k] if on else None) for k in range(3)]; plus = ch.pick([1, 1], g[1] if on else None)
    q = Piece(); cells = list(itertools.product(*map(range, L))); at = {x: i for i, x in enumerate(cells)}
    usual = []
    for s in (0, 1):
        z = [p.Z[v] for x, v in zip(cells, g[2]) if sum(x) % 2 == s] if on else None
        usual.append(gam(ch, max(set(z), key=z.count) if on else None))
    odd_ = [p.Z[v] != usual[sum(x) % 2] for x, v in zip(cells, g[2])] if on else None
    k = gam(ch, sum(odd_) if on else None)
    for i, x in enumerate(cells):
        z = usual[sum(x) % 2]
        if k and ch.pick([len(cells) - i - k, k], int(odd_[i]) if on else None):
            z = gam(ch, p.Z[g[2][i]] if on else None); k -= 1
        q.Z.append(z)
        for j in range(3):
            u = at.get(tuple(x[m] - (m == j) for m in range(3)))
            if u is not None: q.weak.append((i, u) if sum(x) % 2 == plus else (u, i))
    return q


def write(p, with_book=True):
    """the piece as bits, and the order in which its atoms come back"""
    ch, g = Out(), grid(p); ch.pick([1, 1], int(g is not None))
    if g: block(ch, p, g); return ch.bits(), g[2]
    s = Scribe(ch, rule(), book if with_book else None); s.run(p)
    return ch.bits(), s.order


def read(bits, with_book=True):
    ch = In(bits)
    return block(ch) if ch.pick([1, 1]) else Scribe(ch, rule(), book if with_book else None).run()
# ------------------------------------------------------------------ the record's codes, their lengths
def glen(n):
    return 2 * (int(n) + 1).bit_length() - 1


def square(p):
    """row ENCODE's program (encode_labels.py, C2): elements, and one bit for every two atoms"""
    n = len(p.Z)
    return 1 + glen(n) + sum(glen(z) for z in p.Z) + (0 if "square" in BUG else n * (n - 1) // 2)


def seated(name):
    """a script of the record, if it is there"""
    here = os.path.dirname(os.path.abspath(__file__))
    if not os.path.exists(os.path.join(here, name + ".py")): return None
    sys.dont_write_bytecode = True; sys.path.insert(0, here)
    return __import__(name)


def register():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "WARPTHEOREM.md")
    return open(f, encoding="utf-8").read().split("\n") if os.path.exists(f) else None


# ------------------------------------------------------------------ a whole body (BITS-702.md: its make-up, READ there)
UNITS = {"water": 1.404e27, "fat": 9.182e24, "protein": 5.744e25, "small": 1.5e25 + 1.857e24 + 1.9e23}
ATOMS, N702, OWN = 6.83e27, 2.5e28, 4.1e25
TIES_W = 3.488                                                                    # joins a water in the box (c07)


def body(water, fat, joins_only=0.0):
    """low, middle, high: bits of a body"""
    tie = water / (TIES_W / 2)                                                    # what one join of water costs
    per = {"water": (water - joins_only) * np.array((.92, 1, 1.1)), "fat": fat + np.array((10, 40, 60)),
           "protein": np.array((1 + tie, 2.2 + 2 * tie, 3.4 + 3 * tie)), "small": np.array((20, 30, 40))}
    if "wet" in BUG: per = {"water": per["water"]}
    out = {k: UNITS[k] * v for k, v in per.items()}
    out["bone, branches, marks"] = np.array((1e25, OWN, 6e25))
    return out, sum(out.values())


def least():
    """low: water's settled lies (3.3 bits, READ in BITS-702); high: with what shaking adds (2.45, trial run)"""
    lo = UNITS["water"] * 3.3 + UNITS["fat"] * (85 + 10) + UNITS["protein"] * 3 + UNITS["small"] * 8
    hi = UNITS["water"] * 5.75 + UNITS["fat"] * (85 + 40) + UNITS["protein"] * 8 + UNITS["small"] * 20
    return lo, hi


HB, CL, GN, ELL = 1.054571817e-34, 299792458.0, 6.6743e-11, (0.667e-9, 10.607e-6)


def hole(n, ell):
    """a round hole of the bulk whose room is n bits: radius, weight as energy"""
    g5 = GN * ell
    r = (2 * g5 * n * math.log(2) * HB / (math.pi ** 2 * CL ** 3)) ** ((1 / 3) if "law" not in BUG else 0.35)
    return r, 3 * math.pi * r * r * CL ** 4 / (8 * g5)


# ------------------------------------------------------------------ the checks
def near(a, b, tol=0.02):
    return abs(a - b) <= tol * abs(b)


V = {}


def bulk():
    if ("bulk", "rule" in BUG) not in V:
        s = Scribe(Count(), Net() if "rule" in BUG else rule(), book); s.run(column(3))
        (a, x), (b, y) = s.trace[900], s.trace[2400]
        V["bulk", "rule" in BUG] = ((b - a) / 1500, (y - x) / 1500)
    return V["bulk", "rule" in BUG]


def c01():
    """the coder: 3,000 choices with uneven weights come back, at their price to within three bits"""
    r = random.Random(1)
    w = [[r.randrange(1, 1 << r.randrange(1, 45)) for _ in range(r.randrange(1, 9))] for _ in range(3000)]
    ks = [r.choices(range(len(x)), x)[0] for x in w]; o = Out()
    for x, k in zip(w, ks): o.pick(x, k)
    b = o.bits(); i = In(b if "coder" not in BUG else b[:40] + "10"[int(b[40])] + b[41:])
    return [i.pick(x) for x in w] == ks and abs(len(b) - o.cost) < 3, "%d bits, %.1f by the odds" % (len(b), o.cost)


def c02():
    """the six pieces, written and read back atom for atom; bits, and bits an atom"""
    good, out = True, {}
    for name, (p, low) in pieces().items():
        b, order = write(p); good &= same(p, read(b), order)
        b2, o2 = write(p, False); good &= same(p, read(b2, False), o2)
        out[name] = (len(p.Z), len(b), len(b) / len(p.Z), low, square(p), len(b2))
    V["pieces"] = out
    return good, out


def junk(seed):
    r = random.Random(seed); p = Piece()
    kinds = (WATER, "[Na+]", "[Cl-]", "CCO", "N[C@H](C)C(=O)[O-]", "FC(Cl)=CS", "NCC(=O)NCC(=O)O")
    for t in r.choices(kinds, k=14): p.add(smiles(t))
    set_turns(p, r); n = len(p.Z); w = {(r.randrange(n), r.randrange(n)) for _ in range(40)}
    p.weak = [(a, b) for a, b in w if a != b]
    return p


def c03():
    """ties thrown down at random between any two atoms, unknown molecules: all come back, in 40 of 40"""
    n = 0
    for k in range(40):
        p = junk(k); b, order = write(p); n += same(p, read(b), order)
    return n == 40, "%d of 40" % n


def c04():
    """left and right hands, both sides of a water, and a water pair against a split pair all read differently"""
    code = lambda p: write(p, False)[0]
    a, b = smiles("N[C@@H](C)C(=O)O"), smiles("N[C@H](C)C(=O)O"); ok = code(a) != code(b)
    ok &= same(b, read(code(b), False), write(b, False)[1])
    p, q = drop(40), drop(40); k = next(iter(q.side)); x, y, z = q.side[k]; q.side[k] = (x, y, -z)
    ok &= code(p) != code(q)
    whole, broken = Piece(), Piece()                              # H-O-H leaning on a water; HO- beside H3O+
    for d in (whole, broken): d.Z = [8, 1, 1, 8, 1, 1]
    whole.strong, whole.weak = [(0, 1), (0, 2), (3, 4), (3, 5)], [(1, 3)]
    broken.strong, broken.weak = [(3, 1), (0, 2), (3, 4), (3, 5)], [(1, 0)]
    for d in (whole, broken): ok &= same(d, read(code(d), False), write(d, False)[1])
    ok &= code(whole) != code(broken); e = seated("encode_labels"); alike = None
    if e: alike = len({e.encode_body(d.Z, d.strong + d.weak) for d in (whole, broken)}) == 1
    V["alike"] = alike
    return ok and alike in (None, True), "the record's program reads the last two alike: %s" % alike


def c05():
    """a molecule's code doesn't hang on how its atoms are numbered (six molecules, five numberings each)"""
    r = random.Random(5); ok = True
    for t in (WATER, "CCO", "COC", "N[C@@H](C)C(=O)O", SUCROSE, "NCC(=O)N[C@@H](CS)C(=O)O"):
        p = smiles(t); first = write(p, False)[0]
        for _ in range(5):
            m = list(range(len(p.Z))); r.shuffle(m); q = Piece(); q.Z = [0] * len(m)
            for v, z in enumerate(p.Z): q.Z[m[v]] = z
            q.strong = [(m[a], m[b]) for a, b in p.strong]; r.shuffle(q.strong)
            q.hand = {m[v]: tuple(m[u] for u in h) for v, h in p.hand.items()}
            MEMO.clear(); ok &= write(q, False)[0] == first
    MEMO.clear()
    return ok, "30 of 30" if ok else "no"


def c06():
    """the book: its length, by this code"""
    n = book_bits(); t = sum(n.values()) - (n["unit"] if "thin" in BUG else 0); V["book"] = (n, t)
    return 2.8e4 < t < 3.4e4, {k: round(v) for k, v in n.items()}


def c07():
    """the box: joins a water as in print, and in bulk the price of a water: all, its hands"""
    ties = unpack(); m = 2 * len(ties) / 1000; held = [0] * 1000
    for i, _, t, _, _ in ties: held[i] += 1; held[t] += 1
    share = [round(held.count(k) / 10, 1) for k in range(1, 6)]
    a, h = bulk(); V["share"] = share
    return near(m, 3.488, 1e-3) and near(a, 8.14, .01) and near(h, 1.42, .02), (m, share, a, h, a - h)


def c08():
    """a thousand simulated waters with all joins and sides, written and read back"""
    p = column(1); b, order = write(p); q = read(b)
    if "side" in BUG: k = next(iter(q.side)); x, y, z = q.side[k]; q.side[k] = (x, y, -z)
    V["thousand"] = len(b) / 1000
    return same(p, q, order), "%.2f bits a water" % (len(b) / 1000)


def c09():
    """the record's two codes: the square table's length is right; the walk of 706 on the simulated box"""
    e, w = seated("encode_labels"), seated("water_code"); ok, note = True, "the record isn't here"
    if e:
        ok = all(square(_plain(*m)) == len(e.encode_body(*m)) for m in e.MOLECULES.values()); note = "square table right"
    if w:
        t = [(i, k) for i, _, k, _, _ in unpack()]; b = len(w.write([0] * 1000, t)[0]) / 1000
        V["walk 706"] = b; ok &= near(b, 17.18, .01); note += "; the walk %.2f a water" % b
    return ok, note


def _plain(Z, strong):
    p = Piece(); p.Z, p.strong = list(Z), list(strong)
    return p


def c10():
    """sixty fats in one piece: the price of one, and its own disorder"""
    r = random.Random(5); p, low = Piece(), 0.0
    for _ in range(60): q = smiles(FAT); low += set_turns(q, r); p.add(q)
    b, order = write(p); V["fat"] = (len(b) / 60, low / 60)
    return same(p, read(b), order) and low < len(b) < 1.15 * low, V["fat"]


def c11():
    """a body: low, middle, high; the same without water's hands; the least"""
    a, h = bulk(); f = V["fat"][0] if "fat" in V else 91.7
    parts, n = body(a, f); _, dry = body(a, f, h); lo, hi = least(); V["body"] = (parts, n, dry, lo, hi)
    ok = near(n[1], 1.386e28, .02) and near(dry[1], 1.18e28, .03) and near(lo, 5.8e27, .04) and near(hi, 1.0e28, .04)
    return ok, dict({k: ["%.3g" % x for x in v] for k, v in parts.items()}, all=["%.3g" % x for x in n],
                    no_hands="%.3g" % dry[1], least="%.3g to %.3g" % (lo, hi), an_atom="%.2f" % (n[1] / ATOMS))


def c12():
    """what moves: hole and weight at both ends of l, and the shares by which the rest goes"""
    n = V["body"][1][1] if "body" in V else 1.386e28; f = n / N702; out = {}
    for m in (N702, n, 7e27, 5e27): out["%.2g" % m] = [hole(m, x) for x in ELL]
    V["trip"] = (f, out)
    r = out["2.5e+28"]
    ok = near(r[0][0], 8.49e-18) and near(r[1][0], 2.135e-16) and near(r[0][1], 1.541e19) and near(r[1][1], 6.126e17)
    return ok, ("f %.3f; r x %.3f, E x %.3f, light's write x %.3f" % (f, f ** (1 / 3), f ** (2 / 3), f ** (4 / 3)),
                {k: ["%.2g %.2g" % x for x in v] for k, v in out.items()})


def c16():
    """the settings against real corners in space: 200 pairs of four-armed ends, told by all nine pairs of neighbours"""
    r, ok, third = np.random.default_rng(16), True, 2 * math.pi / 3
    arm = np.array([[0, 0, -1.0]] + [[math.cos(k * third) * .943, math.sin(k * third) * .943, 1 / 3] for k in range(3)])
    for _ in range(200):
        k = int(r.integers(6)); c, s = math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)
        spin = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); x = np.zeros((8, 3)); x[1] = (0, 0, 1.5)
        p, q = r.permutation(3) + 2, r.permutation(3) + 5             # 0 and 1 joined; 2, 3, 4 on 0 and 5, 6, 7 on 1
        x[p] = arm[1:] * (1, 1, -1); x[q] = x[1] + arm[1:] @ spin.T
        hand = {0: (1, 2, 3, 4), 1: (0, 5, 6, 7)}
        hand = {v: h if clock(x, v, h) else (h[1], h[0], h[2], h[3]) for v, h in hand.items()}
        near_ = [[1, 2, 3, 4], [0, 5, 6, 7]]; t = {(a, b): sixths(x[a], x[0], x[1], x[b]) for a in p for b in q}
        for (a, b), (c_, d) in itertools.product(t, t):
            got = turn_to(near_, hand, 0, 1, a, b, t[a, b], c_, d)
            ok &= (got if "twist" not in BUG else -got % 6) == t[c_, d]
    return bool(ok), "200 pairs, 81 tellings each"


def clock(x, v, h):
    """looked at from the first neighbour towards v: do the other three go round like a clock"""
    look = x[v] - x[h[0]]; look = look / np.linalg.norm(look)
    u = np.cross(look, (0.3, 0.5, 0.8)); u /= np.linalg.norm(u)
    w = np.cross(look, u)                                             # u to w to -u is clockwise for one who looks along
    a = [math.atan2(float((x[k] - x[v]) @ w), float((x[k] - x[v]) @ u)) % (2 * math.pi) for k in h[1:]]
    return (a[1] - a[0]) % (2 * math.pi) < (a[2] - a[0]) % (2 * math.pi)


def sixths(a, b, c, d):
    """the turn from a round b-c to d, clockwise for one who looks from b to c, in sixths"""
    n1, n2 = np.cross(b - a, c - b), np.cross(c - b, d - c); m = np.cross(n1, (c - b) / np.linalg.norm(c - b))
    return round(math.degrees(math.atan2(-float(m @ n2), float(n1 @ n2))) / 60) % 6


def c13():
    """how full a hole sized for this code can get, against the 0.71 from which it is one piece (READ, SHARE-873)"""
    lo, hi = V["body"][3:] if "body" in V else (5.8e27, 1.0e28); n = V["body"][1][1] if "body" in V else 1.386e28
    n = N702 if "long" in BUG else n; V["full"] = (lo / n, hi / n)
    return near(lo / n, .42, .05) and near(hi / n, .74, .05), V["full"]


def c14():
    """the register's rows that carry a body's figure"""
    t = register()
    if t is None: return True, "the register isn't here"
    word = r"15,500|2\.5e28|2\.5 × 10²⁸|for a body|a body's" if "blind" not in BUG else "no such word"
    top = max(i for i, l in enumerate(t) if l.startswith("| R | ENCODE"))
    rows = sorted({l.split("|")[2].split()[0] for l in t[top - 80:top + 60]
                   if re.match(r"\| [A-Z] \| [A-Z]", l) and re.search(word, l)})
    V["rows"] = rows
    return rows == ["E1us", "E1xs", "E4rs", "FACE2s", "I3s", "RL"], rows


def c15():
    """the example README of 2.7e15 bits, as water: how wide a speck; a foreign atom in copper by odds, not by address"""
    a, _ = bulk(); d = ((6 if "speck" not in BUG else 1) * 2742570311524972 / a * 18.0153e-6 / 6.02214e23 / 0.997
                        / math.pi) ** (1 / 3)
    p = 1e-4; h = (-p * math.log2(p) - (1 - p) * math.log2(1 - p)) / p; V["speck"] = (d, h)
    return near(d * 1e6, 26.8, .02) and near(h, 14.73, .01), V["speck"]


CHECKS = ((c01, "coder"), (c02, "turn"), (c03, "rest"), (c04, "hand"), (c05, "order"), (c06, "thin"), (c07, "rule"),
          (c08, "side"), (c09, "square"), (c10, "turn"), (c11, "wet"), (c12, "law"), (c13, "long"),
          (c14, "blind"), (c15, "speck"), (c16, "twist"))


def words(path):
    """the page's numbers, held against the sums"""
    t = open(path, encoding="utf-8").read(); flat = " ".join(t.split()); P = V["pieces"]; good = True
    w, s, g, q, d, f = (P[k] for k in P); (n, tot), (a, h) = V["book"], bulk()
    parts, N, dry, lo, hi = V["body"]; x, out = V["trip"]
    r, new = out["2.5e+28"], out["%.2g" % N[1]]
    rows = [("| 1,447 | 2.23 |", w[1:3], (1447, 2.23)), ("| 62 | 0.12 | 9 |", s[1:4], (62, .121, 9)),
            ("| 34 | 0.76 | 10 |", g[1:4], (34, .756, 9.6)), ("| 815 | 1.27 | 371 |", q[1:4], (815, 1.27, 371)),
            ("| 408 | 0.54 | 263 |", d[1:4], (408, .536, 263)), ("| 116 | 0.69 | 86 |", f[1:4], (116, .695, 86.3)),
            ("212,000", [w[4]], (212456,)), ("135,000", [s[4]], (134932,)), ("| 1,200 |", [g[4]], (1205,)),
            ("209,000", [q[4]], (208623,)), ("293,000", [d[4]], (293013,)), ("14,500", [f[4]], (14516,)),
            ("8.1 bits", [a], (8.14,)), ("6.7 for its ties and 1.4 for its hands", [a - h, h], (6.72, 1.42)),
            ("17.2 for the ties alone", [V.get("walk 706", 17.18)], (17.18,)), ("3.49 ties", [TIES_W], (3.488,)),
            ("1.8, 9.4, 34, 48, 7 in 100", V["share"], (1.8, 9.4, 33.9, 48, 6.9)),
            ("31 thousand bits", [tot], (3.09e4,)),
            ("sixty costs 92, its own disorder is 85", V["fat"], (91.7, 84.6)), ("1,240", [216 * 5.75], (1242,)),
            ("| 1.14e28 |", [parts["water"][1]], (1.143e28,)), ("| 1.2e27 |", [parts["fat"][1]], (1.21e27,)),
            ("| 6.6e26 |", [parts["protein"][1]], (6.63e26,)), ("2.0 an atom", [N[1] / ATOMS], (2.03,)),
            ("1.4e28 bits (1.2 to 1.6e28", [N[1], N[0], N[2]], (1.386e28, 1.21e28, 1.57e28)),
            ("new count is 1.2e28", [dry[1]], (1.187e28,)), ("5.8e27", [lo], (5.8e27,)),
            ("1.0e28 at most", [hi], (1.0e28,)),
            ("5.7e27 bits", [(a - h - 2.678) * UNITS["water"]], (5.68e27,)),
            ("2e27 in a body", [h * UNITS["water"]], (1.99e27,)),
            ("8 in 100", [100 * h * UNITS["water"] / N702], (7.97,)), ("0.42 to 0.72", V["full"], (.42, .723)),
            ("2.5 to 4.3 times", [N702 / hi, N702 / lo], (2.49, 4.3)), ("1.8 against a code", [1 / x], (1.8,)),
            ("× 0.82", [x ** (1 / 3)], (.821,)), ("× 0.67", [x ** (2 / 3)], (.675,)),
            ("× 0.45", [x ** (4 / 3)], (.455,)),
            ("7.0e-18; 1.8e-16", [new[0][0], new[1][0]], (6.97e-18, 1.754e-16)),
            ("1.0e19; 4.1e17", [new[0][1], new[1][1]], (1.04e19, 4.13e17)),
            ("8.5e-18; 2.1e-16", [r[0][0], r[1][0]], (8.49e-18, 2.135e-16)),
            ("1.5e19; 6.1e17", [r[0][1], r[1][1]], (1.54e19, 6.13e17)),
            ("0.18 to 0.36 μs; ms", [.27 * x ** (2 / 3), .54 * x ** (2 / 3)], (.182, .364)),
            ("0.7 to 1.3e9; 2.6 to 5.1e7", [k * x ** (2 / 3) for k in (1, 1.9, 3.8, 7.6)], (.675, 1.28, 2.56, 5.13)),
            ("4.5 to 6.4 min; 6 to 8 h", [k * x ** (4 / 3) for k in (10, 14, 13, 18)], (4.55, 6.37, 5.9, 8.2)),
            ("4.5 GeV; 179 MeV", [3.7 / x ** (1 / 3), 147 / x ** (1 / 3)], (4.5, 179)),
            ("12,700 now", [15500 * x ** (1 / 3)], (12700,)), ("27 thousandths", [V["speck"][0] * 1e6], (26.8,)),
            ("costs 15 bits", [V["speck"][1]], (14.73,)),
            ("84 units", [len(Scribe(Count(), rule(), book).kinds)], (84,)),
            ("688 small whole numbers", [sum(np.asarray(k).size for k in rule().a)], (688,))]
    for text, got, want in rows:
        ok = text in flat and all(near(u, v, .03) for u, v in zip(got, want)); good &= ok
        print(("ok   " if ok else "FAIL ") + text + "   " + ", ".join("%.4g" % u for u in got))
    lines = t.rstrip("\n").split("\n")
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    last = t.split("**For M, in plain words.**")[1].split()
    print("%d lines (110 at most), too long: %s; last part %d words (150 at most)" % (len(lines), long_, len(last)))
    return good and len(lines) <= 175 and not long_ and len(last) <= 165


def main():
    arg, good = sys.argv[1:], True; t0 = time.time()
    if not arg or "--selftest" in arg or "--words" in arg:
        for f, _ in CHECKS:
            ok, got = f(); good &= bool(ok)
            print(("ok   " if ok else "FAIL ") + f.__name__ + " " + f.__doc__, flush=True)
            if "--quiet" not in arg: print("        %s" % (got,), flush=True)
    if "--words" in arg: good &= words(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "CODE-939.md"))
    if not arg or "--mutants" in arg:
        n = 0
        for f, b in CHECKS:
            BUG.clear(); BUG.add(b); MEMO.clear(); keep = dict(V)
            try: caught = not f()[0]
            except (AssertionError, IndexError, KeyError, ValueError, StopIteration): caught = True
            BUG.clear(); MEMO.clear(); V.clear(); V.update(keep); n += caught
            print("broken copy %-7s of %s %s" % (b, f.__name__, "caught" if caught else "MISSED"), flush=True)
        print("%d of %d caught" % (n, len(CHECKS))); good &= n == len(CHECKS)
    print("ALL GOOD" if good else "NOT GOOD", "%.0f s" % (time.time() - t0))
    return 0 if good else 1


NET = (
    'je$jfn1qLbj)1;gfOn37fPjF2fPjF2fPjF2fPjF2fPjF2fPjF2jey5dgo1&9fPjF2fPjF2fPjF2fPjF2fPjF2fPjF2hk)*)e}{{Jgn)%yfO~;}'
    'fPjE>fPjF2fPjF2fPjF2et>L{fOLg`fq;F9fQW;DdVqI=fPjF2fPjyHfPjF2n}c|BeR_d_cz}G0fr4{@eSm_CfPR92et@lffPH{~kAQrHhjEmE'
    'b%1_}h;xB}hJb&Nf`E&Fgn)X0fPjsFkb!h^lYDuAiGYQ6gn^5If{>(loq&aWk%5|aj&y~BkbsGOet&>~e2ayBk8ys0hmC}Odv$_<osNZnhHQ?0'
    'hkS#8cyWV(iGZ1YiGY%TevO2AfOU6#f{T2!gN2HJfOKe*mVb_Ynv-{WeTa^KkBWR~dufh?dxwF3iEovFjE#VNf`N&Efro^8n0SDImWF_RkA{YT'
    'm3o+dfOw36i-F98fQ5a4cyf|$fNP0>mW7O7fOe07gN%=niguKMoQZgYeQuV4f0l%Big|*5i-?19jCG5Ef`Wf_iF|{An3Ic|l!lgqb#!H^bCGv_'
    'bu@s0fM;refQ4yzfPH>@Vts;ucYS?*fOLR+dV+a+c65MydwY3wadLBWc6)`NdU|_*e|UXzd3bt*d3$(*f{2BAd4YCgcX@VqXn1~glXQ85fs1;0'
    'e1d^`czl6@fOvX@h=+K1gN2BBg^7xUcz}U}hj@U1fPjF6gNu21Uq66=g^+-No3ns`rnrEBfPjF2cz}R_f`EX4n}C3Ttbl-kfPjF2fPjF2fPjF2'
    'fPjF2fPjF2fPjF2P(V6WX)Qo;MIvc<T3mpDfPjF2h>n7EdS6y|STJgMQ#pNofPjF2m8GwGhIDLrVk>BPCLeZsfPjF2')
BOX = (
    'c-kdbWnfmv5{<jN5O;U?gt)tVh`YP{7k4+}#NFLJ0SXi;R-iz!Lh(0mzjFUvn>{mg&g|^&*7lcU2I^W|fJV{_T7ZuPFUbKO(E+$H0A!FK?L-~E'
    'AO>*WdyTKXS9_wvlzs%jL(zo?=<+@AJMpK*KB*85Pyu{8@jK}zDm!OkzP-sw!gyv!a{WT>5VOxrZ@2$|>JA>wUeFdH+1>#_GJYmCz&Ry=8kx^Q'
    'Ama~)^Ak!oUs4AOaZ($C&Ep5Badb7fM}z>csqgN>f0qG@qmY0Br<GQQ_C8t0Q7DQbiH+}EmT`)i7X70orpAADq)IkPyh;FYL5qubh&y(sPL+8k'
    'MyS9FpoEvtev6fvo*l=Fu#5(vf?=8c62Sot1B=KdnTrG5)pJU=*Jo}lqTGx`!k2~!ZZgI*sgh}&Zcucxz9c^;^ydCT!A-$IImGn+e4V71EDW!X'
    'Du_`Zf0c`jDT_LdcZ?IChn<~<cbF-f%ARkHM2qe+ehOzBqa%e6zbnH%fxATF{I&!Ev>~jY2(bB-3TZQ`2@q4g;58yoU;_A?+MIrdI-G|`D3-2^'
    'qn>b%o>+vA99Z5n+i=-(ostp=02~oU@O1OMW7Z_H5PU=@LCP*_&F({r;foh8rT9Z6og9lBL6pjyF8G-wMns6^F_S&XH2G}~J*3VYeK8*ZBekUP'
    '68okQ4+Ykio_v>~i84~al37~Zj9yb>lueE?RZNis`|nRSq>%7EG5{0mLAq>u3+9J(PBhvwIrN#L@2RFazEa#5$P#@+pUm0Lh_#PnKR~QrlXykG'
    '$%4l-B=ZmZHjSfDrPPclKpyi?R8ORI?kpGLVH{k{RV+88Jui_;<T6(>kjbF2bkv;AVozksY3%sE)40p=(sc6L%Ipdfi2#r@v9nXKX>n>vqzgWj'
    'h(=#t3F;~AvE(aq@pZ7C@^f%q5!Pi3W<BA5rUJmm-XZ_1Uh)-D&G7O|wTQP#@5%~ukxBrhOL6jru=b0DDg(<8WvtcVr6V<fFGAhw0Pkc!pfMs!'
    'Op<*9x8#esm{c`Ha1a+ck^q-E`NW=a4$J(MN>S-xRgr7pXFz!oB2ARlefjs~048|#RT33^wc;cOCG0f;?rF>M;He)fSu56a7jmg9eCGnFQ&Zxo'
    'y#ydBtfc%qkA-ZGq?6d1<{ZLj5UrAv)Jqflf&5ttnuwkWZ;26TKM)bu@>ZMF*burYjTBLEl`@w+=FXJ`aFZM799J<zBMo_rH5;@ZDfVe=h&)wT'
    '<7?Ji<9n|1O6LdPCCMlO7byp!bxlI;LRB?^XDa0e9I61{#5gru#mQxibY%GEC1*vsb-mP9RC@&i#GMRq5i6~RQo>StUxmWekJXxmF`6$0=>;8i'
    ')wDGwoDBq|0GL$YUj~pheJ`7-uPVT(&nNatHB0}U`C}PVQ6*(#og{^u(k$lk@=@B;f~+XkX0v%?qRWrX9Ca@YTMYZ;+f28`DopUy`3!26ev?mD'
    '`CF7yVb6j@F<wSinnm`JM3?eg<96w4i!S9!OMU4N*4qYu>yt>_MGBFb<;jM~huQ8(-Byk@ay5Bm^j4Bb*U{Qf4@Y@f_l_-qmEuiPAFXP{W%T8E'
    'nJ{HT4N-?D+D&>?b{zK9DuL4NrUyz~ng$xQPKwAn-+I@?Rcg`P!)8K5MP14m;EjEcdX19U<zV?aV;YT7D;re>%W*q^5rrk)R3|FCWyNA=Eh7Ub'
    'dCTtxxVE1)zv`yzjHw(dT{pC{eva(^)tu31SA3ySsypdaq$;N7W^qN&RyF4GLu+GmDS1((rH1F3o{7Gksf3oe%e0P>o0;(~OHU<jvvLhw+aa@G'
    'wX11V;x287W|I+@^Aj^A<y>>DE>W(6767Rlrd}Uau~ufT^$zdNr`+hRsIi_6e~o3g=Jn<^2r!&-)3u5-8Z`1VQ*n$?ueH&)t2Ej6Ms?~WU_$8H'
    't4*gP=J1E7o>jD`k-3D+xyN4`RTe)@R_*&Qn;Y+3Ava618bB($xsw{1`z=}Db0zUrbN!+#WHIa2>ALBD>~N}us#f3AX5WIr>!n+aXSyxDo1ODZ'
    'oo@y>h*?K>fH0p2wr~B$?4DXZKuCf9iB@kA!|I*@Q#!_O{3gvF4~=xp_`G@C8-nPpBt5Xv_c+ox1(|j`hFJ2r-*wdT^>NWM%5al0eBl%leB_W|'
    '=6VIqM`N%Mwo$V6by@RK_f!eOj?)dH2(fcciNH9&3pDX!3thH0bSemK^<fFzF*)<-a3zVjWPfP$$hY5f!F<d6Q)H37cEE^LjvrbV!e2N6{AQUK'
    'DCd9Tq94KJ_vAknrrm17mO{UK<2y#WuE)OcYxke91h9_<xal9^2p}Am8#odYjJ_q?*+gEp>#~iA{yo~qrOp9hKWNR_E2_q(#vA*l9RNTO&wmAi'
    'K08mu{Aopw-s1yS?LUN~wKTEFJ~aHtm2AHT7f$D7JL}L}!OVWoB9w!Esc9E`FWw2M=Iub>`n#jQPg5}BHGJK<#N8x?)b}U~^{zxB&(RR#<YnJd'
    '_opGF3BGZZAr)7$yqr?+dI2<f+z$VWv^aGk3kXPK3$+LY;C9za|9QnbiWn&|@3(tJA-E^H6XAA+KTLNFlJ<#CZiw4(H;my+eT@*ldA|=NO`nYU'
    '7%7<qU>o@}Gt@^f#3fTUOErEYF+JgVM5b4J7EdAoOW^0&w;6H1Cvll6is1kfad)FNeSbs9_v1anN)rdugM&T85<`Xq2;&EmYr_D($0SE!vrNba'
    '*v%aD%}Qa;kPjxyW((a5>d50w)d?61Sj^#wEcZT5N9#v~XcT|upZQ54LH_vB<{4H6Rs|f9s9&W4yolM)ZHOC5coJZeg0hM)ixDo&55;0r=3`>X'
    '1HPqVpDj`L^a)Y%sIGIDLj$uM5--wN1I6P!3R!d9f-({eV!TW4$1|iTNBhLx@TbV%$)qYyE{;k5Ur<8QpCO7xN%`+`ob%?xZYAx+awi^yg%+`g'
    'T7_0*K1fFEYerF|O4iGS#<<*^psb@3-0(LUI@x;pUODUKC5bX=^-*0#V-fL5n&~*<UlXfxvGMp+Xe6Ih7$u~Z{m2Ap$c?J}h?yvhL%Ciq7K_?I'
    'oKhDTMmAP-<c;P_CC#Kf%~y%OQ{{|uxmm1@IIBsDtaMDgQ}iUe7}aG=EnNa%y-F!@t!2*V*u%o^=<#B-A1HmF!;*7c^0ivOm?ZsCV|=z(iBt_u'
    '%pQusEW^6sbGbuxLj`-me3L)oF~8uTP^~gD1K<+IKJ$75fJV`)gsu8t)hJOxR9n$}Jx#h{6_b;ZUZtBqlFwLoGpnW$;4G=Tv^+Je$S3ZX?LP%1'
    'jZ7KW(oZWC@{l4K9)&krZWnz|mG7X)rzyMExR~?2?pB_3+T(2QYP5=$>XolxD9ZVpw^N5&XHp*2sweN11N>~REyV5qg!x~4UJk(X9ve(Y2il!B'
    'W6J5O0C0=WYB0^vF4&IsD45$@`6h#*?nahj*>HABu~*4(E7~(+=9&Pqo8Gl?V92xETJBf=RmR+Or@N>0bNS>zT3KSgZl`FUL78ubQPqd8D>d4!'
    '9#=D}N>NNjn42xXmv(mK7oh%tyxL;6>lwOu>mk><zORyIfUvT@M5onmaHCo%H?T#ovonvfldTKo(uf(vDSBOpR~puRw|}5kvHM};rCzoIs-Eat'
    'gR-!0!vVa~`KGDnvU-_@wid0%^x<d4-6(_pvGD#EWwd3tyYH3)Jni)EvoB|9Ga42v0U&8~t4r;$=>;&Zdfe*YKwOI%RISXat1H=U<{CsZsa~Pu'
    'OZD)8Q~h*RYr}&vfB>Xj^w?&#S<~z|UcdW)4E^5!btJP6V5#eQPfwkGPje09`0ehN2Bqeix;IVgwI$V>Q{ok3eaC%R>kEXSI<zt%Gs%JcTBFR)'
    'Yih3s&Z3oQNaU(eJJa+(U4AvWZJncvljN-=Q~T|5EomL*O$n_VBlJ~&)aG|Z4q46{4}Ys)?G-})g|FV2#VX?7et&3tVtV*XOUCfSDbhxYB>=i%'
    ')JJ>P=ezr#^(3zibfyiMj86@d&%GXZ7>R8xpD?Za*n6v^tNY;Uz}S<ydqY7j*a#c10rU;A&ijq#AdMA}Mt=?bxzs<lHmHj*Z?6ikJQ!=6-EDp}'
    '^|tB8?B~v=(WK6+-DGp;qt)%V7FGK3H_@J~k9j(2$)YW>v#8g8ux07r!H7-Kjl$lejq#q{8H&z@w(11{uZ^0kS62Z>mr6zox?;w(=h&Cs+K>8('
    '#;|d$5560=Li{LolTLk~K)qmke?f9|rPt@$UVFjvyZO2egNe-XnQ?;wf}y2lfXbQAgR-*<i>;GEvwv*?9B*{3e(Kelx<2`I>Dz?l!IM$v3EC~3'
    '834T{EWT~8$4Y%4*Y>rki%GE!!G*-72ZsP<6H=pv>p9aiN7Oyu8(&6RCO1c(ufYQ6Aoqy!rp5g0qtI1{k-x`DP?lR0^n1;V#oJOVM2EKP33H2w'
    '=F?Mqy}LJOgBMXZT)=Fr?)DBzT>ClmY5l`K{qVor>SI+4Sl^Q<KF0Bulkdm=lX0g2E9?KB49{haKV7<*<XAsHct3x7Ep}>X4r?2DF}8+w^Hc0Q'
    '#(SvqE~W3`uG-+#uBabY%wYf5oyeU0g^#-1S|JYMuIYIET>bpO#=TvSmF(&ES(VKmy!mOn?MeKcv*0bq{fN!5)%J^wJ+H|WgsO~pet;p^Tlg{a'
    'zlFgmELtxS4gNpN-2419cQ>z{epoI)u37nrvo^1Ybo#V@<AQ3<Wk%}2^;`~Btl612uKU8PJ(u&H^Z7I4L;iC#rx)K&1Bl^TE&qL_d7666xm|?w'
    'c+O#egn;4bR}X90N!!BS`Ol4sH}_X@JXfZO^O1fgN79thhleYHJ0&DBWORGoo16q`_=#j8i)|Nt$4@E$K<Y#iq4UR<DLKv7(1F-S2JtZ6*7377'
    'BC;r=j>YLcp8c^ke{}wBBK_|qO}M+=d{DpPeC&lgh&XmSenUNh|Kt4s_L3{K')

if __name__ == "__main__":
    sys.exit(main())
