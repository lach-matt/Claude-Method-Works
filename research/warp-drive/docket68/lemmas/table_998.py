#!/usr/bin/env python3
"""table_998.py -- the table that row ENCODE was owed, at work: atoms in space to one string, and back (item 998)
Page: TABLE-998.md.  The table is JOINS-998.tsv; every wall's number is read from it and none stands here.

A drawing: atoms (number of charge, place in whole numbers), how many of its units make one atom width at that place, the
electrons of each piece if it isn't neutral, a metal atom's unpaired electrons, the way a magnet's atom points.
WORDS  what the table says of a drawing: joined, tied, pressed, beside, inside; hands, sides, turns; threads, links.
       Each wall is the sign of a whole-number sum of products of places, so nothing is rounded.
STRING the least string of those words over all orders of telling the atoms; books for links and knots: links_998.py.
DRAW   from the string alone a drawing that has the same words; found by pushing and pulling, then checked in whole numbers.
It stops aloud at two big loops in one piece, links through rings of ties, a ring closed by ties that may be knotted, a ring that may or
may not slip off, a chain that goes through a ring more than once, and a thing right on a wall.  What it can't see and doesn't say: two
things with the same words that yet can't be led into each other (TABLE-998.md, 0).

exact:    t01 to t09, t11, t15 to t18 on what they run over | computed: t10's wide ends, t12's drawings
estimate: t13 (how many lie near a wall), t14 (the count) | READ, recalled: as each line of the table says
Run: --selftest | --mutants | --words PAGE | nothing: the strings
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import functools
import itertools
import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as F

import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
BUG = set(); on = BUG.__contains__


def near_by(name, *more):
    for d in (HERE, os.path.join(HERE, ".."), *more):
        if d and os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
    raise FileNotFoundError(name)


def books(m=[]):
    """links_998.py as it stands: loops to books, and the least book"""
    if not m:
        sys.path.insert(0, os.path.dirname(near_by("links_998.py", os.environ.get("LINKS998"), os.path.join(HERE, "..", "..", "S0"))))
        m.append(__import__("links_998"))
    return m[0]


# ------------------------------------------------------------------ the table
SYM = ("X H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc "
       "Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi "
       "Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm").split()
NUM = {s: i for i, s in enumerate(SYM)}


@functools.lru_cache(None)
def table():
    L = [l.split("\t") for l in open(near_by("JOINS-998.tsv"), encoding="utf-8").read().rstrip("\n").split("\n")]
    return {r[0]: dict(zip(L[0], r)) for r in L[1:]}


@functools.lru_cache(None)
def n_(key): return F(table()[key]["number"].split()[0])


@functools.lru_cache(None)
def reach(z): return n_("r." + SYM[z]) if z < len(SYM) else n_("r.else")


@functools.lru_cache(None)
def breadth(z): return n_("b." + SYM[z]) if z < len(SYM) and "b." + SYM[z] in table() else reach(z) + n_("b.else")


@functools.lru_cache(None)
def group(key):
    """the elements a line names: single ones and runs"""
    out = set()
    for w in re.findall(r"[A-Z][a-z]?(?:-[A-Z][a-z]?)?", table()[key]["elements"].split(", to ")[0].split(", ")[0]):
        a, _, b = w.partition("-"); out |= set(range(NUM[a], NUM[b or a] + 1)) if a in NUM else set()
    return frozenset(out)


@functools.lru_cache(None)
def takers(): return frozenset(NUM[w] for w in table()["w3"]["elements"].split(", to ")[1].split())


IONS = lambda z: z in group("w3")                                    # the big ions, and Mg with them
TAKES = lambda z: z in takers()
PLAIN = frozenset([1, 2, 5, 6, 7, 8, 9, 10, 14, 15, 16, 17, 18, 32, 33, 34, 35, 36, 51, 52, 53, 54, 85, 86])
METAL = lambda z: z not in PLAIN
LOOSE_ION = lambda z: IONS(z) and z not in (4, 12)                    # no hand but that of four arms


@functools.lru_cache(None)
def wall(a, b, what):
    """square of a wall's distance in hundredths of the atom width, as a fraction"""
    if what == "beside": return (n_("w6") * (breadth(a) + breadth(b))) ** 2
    if what == "pressed": return (n_("w5") * (breadth(a) + breadth(b))) ** 2
    if what == "tie": return (reach(a) + reach(b) + n_("w4")) ** 2
    f = {"join": "w1m" if METAL(a) or METAL(b) else "w1h" if max(a, b) > 18 else "w1", "H": "w2", "H2": "w2b", "ion": "w3"}[what]
    return (n_(f) * (reach(a) + reach(b))) ** 2


# ------------------------------------------------------------------ whole-number geometry
dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
sub = lambda a, b: (a[0] - b[0], a[1] - b[1], a[2] - b[2])
add = lambda a, b: (a[0] + b[0], a[1] + b[1], a[2] + b[2])
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
det = lambda a, b, c: dot(a, cross(b, c))


class OnWall(ValueError): pass


def sign(x):
    if not x: raise OnWall("right on a wall")
    return 1 if x > 0 else -1


def odd(s): return sum(x > y for x, y in itertools.combinations(s, 2)) % 2


class Drawing:
    """atoms as (Z, place), places whole numbers; width: how many units make the place's atom width"""
    def __init__(s, Z, X, width=1000, charge=None, spin=None, way=None):
        s.Z, s.X, s.width = list(Z), [tuple(int(v) for v in p) for p in X], width
        s.charge, s.spin, s.way = dict(charge or {}), dict(spin or {}), dict(way or {})

    def moved(s, f, other=None):
        """every place (and every way) put through f; other: a mirror's turning over of a magnet's way"""
        return Drawing(s.Z, [f(p) for p in s.X], s.width, s.charge, s.spin, {v: (other or f)(w) for v, w in s.way.items()})

    def told(s, p):
        """the same atoms told in another order: atom v is now p[v]"""
        q = sorted(range(len(p)), key=p.__getitem__)
        m = lambda d: {p[v]: x for v, x in d.items()}
        return Drawing([s.Z[v] for v in q], [s.X[v] for v in q], s.width, m(s.charge), m(s.spin), m(s.way))

    def plus(s, o, by=(0, 0, 0)):
        n = len(s.Z); m = lambda d, e: {**d, **{v + n: x for v, x in e.items()}}
        return Drawing(s.Z + o.Z, s.X + [add(p, by) for p in o.X], s.width, m(s.charge, o.charge), m(s.spin, o.spin), m(s.way, o.way))


# ------------------------------------------------------------------ who is joined to whom
def one_way(faces):
    """the faces turned so that each join of two is gone along once each way; None if they make no closed shell"""
    has = defaultdict(list)
    for i, f in enumerate(faces):
        for a, b in zip(f, f[1:] + f[:1]): has[frozenset((a, b))].append(i)
    if not faces or any(len(q) != 2 for q in has.values()) or len({v for f in faces for v in f}) - len(has) + len(faces) != 2: return None
    out, todo = {0: faces[0]}, [0]
    for i in todo:
        f = out[i]
        for a, b in zip(f, f[1:] + f[:1]):
            j = next(j for j in has[frozenset((a, b))] if j != i); g = faces[j]; along = (a, b) in zip(g, g[1:] + g[:1])
            if j not in out: out[j] = g[::-1] if along else g; todo.append(j)
            elif (a, b) in zip(out[j], out[j][1:] + out[j][:1]): return None
    return [out[i] for i in range(len(faces))] if len(out) == len(faces) else None


class Graph:
    """joins, ties, pressed pairs, and what follows from them alone: kinds of ends, rings, which hands and turns are told"""
    def __init__(s, Z, strong, ties, pressed=()):
        s.Z, n = list(Z), len(Z); s.S, s.T = [set() for _ in Z], [set() for _ in Z]
        s.strong, s.ties, s.pressed = sorted(set(map(tuple, map(sorted, strong)))), sorted(ties), sorted(map(tuple, map(sorted, pressed)))
        for a, b in s.strong: s.S[a].add(b); s.S[b].add(a)
        for a, b in s.ties: s.T[b].add(a); s.T[a].add(b)
        s.piece, k = [None] * n, 0
        for v in range(n):
            if s.piece[v] is None:
                todo = [v]; s.piece[v] = k
                for u in todo:
                    for w in s.S[u]:
                        if s.piece[w] is None: s.piece[w] = k; todo.append(w)
                k += 1
        s.pieces = k; s.ring = {}
        for a, b in s.strong: s.ring[a, b] = s.ring[b, a] = s._round(a, b)
        s.hands, s.turns, s.shells = s._hands(), s._turns() + s._screws(), s._shells()

    def _round(s, a, b, most=9):
        """the shortest ring of joins through a-b, as a tuple, or () if it has more than `most` atoms"""
        come, todo = {a: None}, [a]
        for u in todo:
            for w in sorted(s.S[u]):
                if w not in come and not (u == a and w == b):
                    come[w] = u; todo.append(w)
                    if w == b:
                        r = [b]
                        while come[r[-1]] is not None: r.append(come[r[-1]])
                        return tuple(r) if len(r) <= most else ()
        return ()

    def flat(s, v): return (s.Z[v], len(s.S[v])) in ((6, 3), (5, 3), (7, 3), (7, 2)) and not s.upright(v) or s.Z[v] == 6 and len(s.S[v]) == 2 and not s.straight(v)
    def bent(s, v): return s.Z[v] in (8, 16, 34) and len(s.S[v]) == 2
    def straight(s, v): return s.Z[v] == 6 and len(s.S[v]) == 2 and (on("straight_ring") or not any(0 < len(s.ring[v, x]) <= 7 for x in s.S[v]))

    def upright(s, v):
        """a nitrogen of three joins that is surely no flat one: in a ring of three, or with nothing flat (or able to make it so) beside it"""
        return not on("no_nitrogen") and s.Z[v] == 7 and len(s.S[v]) == 3 and (any(len(s.ring[v, x]) == 3 for x in s.S[v]) or
                                                     all(s.Z[x] in (1, 9, 17, 35, 53) or (s.Z[x], len(s.S[x])) in ((8, 2), (6, 4), (7, 3)) for x in s.S[v]))

    def _hands(s):
        """(atom, sort, arms): 4 the volume of four ends; 3 each three of them flat, right or left, M opposite arms as well"""
        out = []
        for v, z in enumerate(s.Z):
            strong, all_ = sorted(s.S[v]), sorted(s.S[v] | s.T[v])
            if z == 1: continue
            if METAL(z) and not LOOSE_ION(z):
                if len(all_) >= 3: out.append((v, "M", all_))
            elif METAL(z):
                if len(all_) == 4: out.append((v, "4", all_))
            elif len(strong) >= 4 and z > 10: out.append((v, "M", strong))
            elif len(strong) == 4: out.append((v, "4", strong))
            elif len(strong) < 4 and len(all_) == 4: out.append((v, "4", all_))
            elif len(strong) == 3 and (z in group("h2") or s.upright(v)): out.append((v, "3", strong))
        return out

    def rings_by(s, a, b, most=7):
        """every ring of up to `most` atoms through the join a-b that has no short cut"""
        far, edge, out = {a: 0}, [a], []
        for u in edge: edge += [w for w in s.S[u] if far[u] < most and w not in far and not far.update({w: far[u] + 1})]

        def go(p):
            for w in s.S[p[-1]]:
                if w == a:
                    if len(p) > 2: out.append(tuple(p))
                elif w not in p and len(p) + far.get(w, 99) <= most and not any(w in s.S[x] for x in p[1:-1]): go(p + [w])
        go([a, b]); return sorted(q for q in out if not any(x in s.S[a] for x in q[2:-1]))

    def _pairs_up(s, q):
        """can the ring q of flat atoms be written with its double bonds all inside it?  Then no join that leaves it is double"""
        need = [s.Z[x] == 6 and len(s.S[x]) == 3 and not any(s._stiff(x, y) == 3 for y in s.S[x]) or (s.Z[x], len(s.S[x])) == (7, 2) for x in q]
        if all(need): return len(q) % 2 == 0
        i = need.index(False); runs = "".join("x" if n else " " for n in need[i:] + need[:i]).split(); return all(len(w) % 2 == 0 for w in runs)

    def _crowd(s, a, A):
        """if flat atom a lies with both its arms A in a ring of five or six flat atoms that pairs up: how many of A bear something but H"""
        if on("by_side"): return None
        if len(A) != 2: return None
        q = next((q for q in s.rings_by(a, A[0], 6) if A[1] in q and len(q) > 4 and all(s.flat(x) or s.bent(x) for x in q) and s._pairs_up(q)), None)
        if q is None: return None
        out = [[y for y in s.S[x] if y not in q] for x in A]; return sum(.5 if all(s.Z[y] in (7, 8, 9) for y in o) else 1 for o in out if o and all(s.Z[y] > 1 for y in o))

    def _boat(s, a, b):
        """does a-b lie in a ring of six whose first and fourth atoms, not these two, are bridged by one to three atoms more"""
        for q in s.rings_by(a, b, 6) if len(s.ring[a, b]) == 6 and not on("no_boat") else ():
            p, e = q[-1], q[2]; seen, edge = {*q}, {p}
            for _ in range(4):
                edge = {w for u in edge for w in s.S[u]}
                if e in edge and _: return True
                edge -= seen; seen |= edge
        return False

    def _screws(s):
        """line t10: along the outer rim of fused flat rings, each run of fused atoms round which the rings turn by half a turn or more;
        and a run of two with something but H on both its ends.  Told for each five (four) atoms in a row"""
        rim, turn = defaultdict(list), {}
        for a, b in s.strong:
            if not s.ring[a, b] or len(s.ring[a, b]) > 7 or not (s.flat(a) and s.flat(b)): continue
            q = s.rings_by(a, b)
            if len(q) == 1 and all(s.flat(x) or s.bent(x) for x in q[0]): rim[a].append(b); rim[b].append(a); turn[a, b] = turn[b, a] = {5: 108, 6: 120, 7: 129}.get(len(q[0]), 90)
        fused = {v for v in rim if len(rim[v]) == 2 and len(s.S[v]) == 3 and turn[v, rim[v][0]] and not {*s.rings_by(v, rim[v][0])[0]} >= {*rim[v]}}; out, done = [], set()
        for v in sorted(fused):
            if v in done: continue
            run = [v]
            for end in (0, 1):
                while run[-1] in fused:
                    w = [x for x in rim[run[-1]] if x not in run[-2:-1]]; w = w[0] if len(run) > 1 or end else min(w)
                    if w in run: break
                    run.append(w)
                run.reverse()
            done |= {*run} & fused; inner = run[1:-1]
            if len(run) < 4 or not all(x in fused for x in inner): continue
            far = sum(turn[x, y] + turn[x, z] - 180 for y, x, z in zip(run, inner, run[2:])); ends = [[y for y in s.S[e] if y not in rim[e]] for e in (run[0], run[-1])]
            if on("no_screw"): continue
            if len(inner) > 2 and far >= 180: out += [("t10", "s", w[1], w[3], [w[0]], [w[4]]) for w in zip(run, run[1:], run[2:], run[3:], run[4:])]
            elif len(inner) == 2 and far >= 120 and all(e and s.Z[e[0]] > 1 for e in ends): out.append(("t10", "s", run[1], run[2], [run[0]], [run[3]]))
        return out

    def _shells(s):
        """closed shells of flat atoms, or of boron and carbon with five joins or more: their faces, all gone round one way"""
        out, seen = [], set(); five = lambda v: s.Z[v] in (5, 6) and len(s.S[v]) >= 5; flat = lambda v: s.flat(v) and len(s.S[v]) == 3
        for kind, small in ((flat, 20), (five, 5)):
            for v in range(len(s.Z)):
                if v in seen or not kind(v): continue
                q = [v]; seen.add(v)
                for u in q: q += [w for w in sorted(s.S[u]) if kind(w) and w not in seen and not seen.add(w)]
                if len(q) < small or kind is flat and any(w not in seen for u in q for w in s.S[u]): continue
                own = {*q}; faces = set()
                for a in q:
                    for b in s.S[a]:
                        if a < b and b in own:
                            for f in (s.rings_by(a, b, 3) if kind is five else s.rings_by(a, b, 7)): i = f.index(min(f)); f = f[i:] + f[:i]; faces.add(f if f[1] < f[-1] else (f[0], *f[:0:-1]))
                faces = one_way(sorted(faces))
                if faces: out.append(faces)
        return out

    def _stiff(s, v, x):
        """how stiffly flat atom v holds its arm x: a lone O or S, then N of two, then C of three, then the rest"""
        z, k = s.Z[x], len(s.S[x])
        return 3 if z in (8, 16) and k == 1 else 2 if (z, k) == (7, 2) else 1 if (z, k) == (6, 3) else 0

    def _turns(s):
        """(line, sort, a, b, arms of a, arms of b).  Sorts: c same side or other side; s left or right; o the order of arms"""
        out = []; heavy = lambda q: [x for x in q if s.Z[x] > 1]
        for a0, b0 in s.strong:
            if s.straight(a0) and s.straight(b0): continue
            a, b, pa, pb, mid = a0, b0, b0, a0, 0                    # a straight chain between two ends is one join
            if s.straight(a0): a, b, pa, pb = b0, a0, a0, b0
            while s.straight(b) and b != a:
                pb, b = b, next(x for x in s.S[b] if x != pb); mid += 1
            if mid and (a == b or (a, pa) > (b, pb)): continue
            A, B = sorted(s.S[a] - {pa}), sorted(s.S[b] - {pb})
            if not A or not B or METAL(s.Z[a]) or METAL(s.Z[b]): continue
            fa, fb, ba, bb = s.flat(a), s.flat(b), s.bent(a), s.bent(b); ring = s.ring.get((a, b), ())
            if mid:
                if fa and fb: out.append(("t3", "s", a, b, A, B) if mid % 2 else ("t2", "c", a, b, A, B))
                continue
            if ring and len(ring) <= 5:
                odd_ = [x for x in ring if s.Z[x] != 6]
                if len(ring) == 5 and len(odd_) == 1 and not (fa or fb):
                    if odd_[0] not in s.S[a] | s.S[b] and odd_[0] not in (a, b):
                        out.append(("t1", "s", a, b, [x for x in A if x in ring], [x for x in B if x in ring]))
                continue
            if s._boat(a, b): continue
            if (fa or ba) and (fb or bb) and (fa or fb):
                if ring and len(ring) <= 7: continue
                ca, cb = s._crowd(a, A), s._crowd(b, B)              # held upright by what sits beside the join: left or right, no side
                big = lambda q: any(s.Z[x] > 1 < len(s.S[x]) for x in q)
                if None not in (ca, cb) and ca + cb >= 1 or ca == 2 and big(B) or cb == 2 and big(A): out.append(("t2b", "s", a, b, A, B))
                else: out.append(("t2", "c", a, b, A, B))
            elif any(s.Z[e] in (8, 16) and not heavy(q) for e, q in ((a, A), (b, B))) and not (fa or fb) and not (ba and bb and 16 in (s.Z[a], s.Z[b])): continue       # a hydroxyl swings free, but not on sulphur
            elif ba and bb: out.append(("t3", "s", a, b, A, B))
            elif fa or fb:
                if fb: a, b, A, B = b, a, B, A                       # a is the flat end
                if s.Z[a] == 7:
                    if heavy(A) and heavy(B): out.append(("t4", "o", a, b, heavy(A), heavy(B)))
                elif s.Z[a] == 6 and len(A) > 1:
                    lone = [x for x in A if s._stiff(a, x) == 3 and s.Z[x] == 8]; side = [x for x in B if s.Z[x] not in (1, 7)]
                    r6 = [r for x in A for r in [s.ring[a, x]] if r and len(r) in (5, 6) and all(s.flat(y) or s.bent(y) for y in r) and set(A) <= set(r)]
                    q = [s._stiff(a, x) for x in A]; kin = [(s.Z[x], len(s.S[x])) for x in A]
                    if len(lone) == 1 and any(s.Z[x] == 7 for x in A) and [s.Z[x] for x in B].count(7) == 1 and len(side) < 2:
                        if side: out.append(("t5", "s", a, b, lone, side))      # glycine has no side: not told
                    elif r6 or kin[0] == kin[1]:
                        if len(heavy(B)) == 1: out.append(("t6", "s", a, b, A, heavy(B)))
                    elif q[0] != q[1]: out.append(("t7", "o", a, b, [A[q.index(min(q))]], B))
            elif any(s.Z[e] == 8 and any(s.flat(x) and any(s._stiff(x, y) == 3 for y in s.S[x]) for x in q) for e, q in ((a, A), (b, B))): out.append(("t8", "o", a, b, heavy(A), heavy(B)))
            else: out.append(("t8", "o", a, b, A, B))
        return out


def joins(D):
    """the table's distances put to a drawing: joins, ties, pressed pairs, pairs of pieces beside each other"""
    Z, X = D.Z, D.X; n = len(Z); u2 = F(D.width, 100) ** 2           # square of 0.01 width, in the drawing's units
    if on("in_metres"): u2 = F(1000, 100) ** 2
    P = np.array(X, float).reshape(n, 3) / D.width * 100
    gap = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)) if n else np.zeros((0, 0)); close = defaultdict(list)
    for a, b in zip(*np.nonzero(np.triu(gap < 1400 * (D.width / 1000 if on("in_metres") else 1), 1))): close[int(a)].append(int(b))
    d2 = {(a, b): dot(*[sub(X[a], X[b])] * 2) for a in close for b in close[a]}
    less = lambda e, w: sign(w * u2 - d2[e]) > 0
    strong, ties, pressed, near = [], [], [], defaultdict(list)
    for (a, b) in d2: near[a].append(b); near[b].append(a)
    key = lambda a, b: (a, b) if a < b else (b, a)
    bearer = {}
    for h in range(n):
        if Z[h] != 1 or not near[h]: continue
        share = lambda x: F(d2[key(h, x)]) / (reach(1) + reach(Z[x])) ** 2
        x = min(near[h], key=share)
        bridge = lambda y: (METAL(Z[y]) or Z[y] == 5) and less(key(h, y), wall(1, Z[y], "H2"))
        if sum(share(y) == share(x) for y in near[h]) > 1 and less(key(h, x), wall(1, Z[x], "H")) and not bridge(x): raise OnWall("between two bearers")
        if less(key(h, x), wall(1, Z[x], "H")): bearer[h] = x; strong.append(key(h, x))
        for y in near[h]:
            if y != x and bridge(y): strong.append(key(h, y))
    bare = []
    for a, b in d2:
        if 1 in (Z[a], Z[b]): continue
        ia, ib = IONS(Z[a]), IONS(Z[b])
        if (ia and TAKES(Z[b])) or (ib and TAKES(Z[a])):
            if less((a, b), wall(Z[a], Z[b], "ion")): ties.append((a, b) if ia else (b, a))
        elif ia and ib: bare.append((a, b))
        elif ia or ib:                                               # of the big ions only the small ones are joined to carbon
            if {Z[a], Z[b]} <= group("w3c") and less((a, b), wall(Z[a], Z[b], "join")): strong.append((a, b))
        elif less((a, b), wall(Z[a], Z[b], "join")): strong.append((a, b))
    wet = {a for a, _ in ties}
    strong += [e for e in bare if not wet & {*e} and less(e, wall(Z[e[0]], Z[e[1]], "join"))]
    G = Graph(Z, strong, ties)

    def far(a, b, most=3):
        """more than three joins or ties apart"""
        seen, edge = {a}, {a}
        for _ in range(most):
            edge = {w for u in edge for w in G.S[u] | G.T[u]} - seen; seen |= edge
        return b not in seen
    lean = []
    for h, d in bearer.items():
        if not TAKES(Z[d]): continue
        for t in near[d]:
            if t == h or not TAKES(Z[t]) or t in G.S[d]: continue
            if less(key(d, t), wall(Z[d], Z[t], "tie")) and far(d, t):
                p, q = sub(X[h], X[d]), sub(X[t], X[d]); c = dot(p, q)
                if c > 0 and sign(c * c - n_("w4b") * dot(p, p) * dot(q, q)) > 0: lean.append((h, t))
    G = Graph(Z, strong, ties + lean); tied = {key(*e) for e in ties} | {key(bearer[h], t) for h, t in lean}
    for a, b in d2:
        if 1 not in (Z[a], Z[b]) and b not in G.S[a] and (a, b) not in tied and less((a, b), wall(Z[a], Z[b], "pressed")) and far(a, b): pressed.append((a, b))
    G = Graph(Z, strong, ties + lean, pressed if not on("no_press") else ())
    beside = {key(G.piece[a], G.piece[b]) for a, b in d2 if Z[a] == Z[b] == 6 and G.piece[a] != G.piece[b] and less((a, b), wall(6, 6, "beside"))}
    return G, beside


# ------------------------------------------------------------------ the words: each a sign, or an order made of signs
def azimuths(X, a, b, arms):
    """the order in which arms (atom, end it sits on) stand round a-b, right-handed as seen along it, from the first on"""
    e = sub(X[b], X[a]); V = [sub(X[x], X[v]) for x, v in arms]; ee = dot(e, e); r = V[0]
    half = []
    for v in V[1:]:
        s, c = det(e, r, v), ee * dot(r, v) - dot(e, r) * dot(e, v)
        if not s: sign(-1 if c < 0 else 0)                          # one just across from the first is no wall; over it is
        half.append(0 if s > 0 else 1 if not s else 2)
    idx = sorted(range(1, len(V)), key=functools.cmp_to_key(lambda i, j: (half[i - 1] > half[j - 1]) - (half[i - 1] < half[j - 1])
                 if half[i - 1] != half[j - 1] else -sign(det(e, V[i], V[j]))))
    return [arms[0][0]] + [arms[i][0] for i in idx]


def hand_word(X, v, sort, arms):
    """4: the arms in a right-handed order.  3, M: {three arms: right-handed order, or None for flat}, and the opposite pairs"""
    V = {x: sub(X[x], X[v]) for x in arms}
    if sort == "4":
        p = arms; s = sign(det(sub(X[p[1]], X[p[0]]), sub(X[p[2]], X[p[0]]), sub(X[p[3]], X[p[0]])))
        return tuple(p) if s > 0 else (p[1], p[0], *p[2:])
    key, three, opp = ("h2" if sort == "3" else "h4"), {}, set()
    if sort == "M":
        for x, y in itertools.combinations(arms, 2):
            c = dot(V[x], V[y])
            if c < 0 and sign(c * c - n_("h5") * dot(V[x], V[x]) * dot(V[y], V[y])) > 0: opp.add((x, y))
    for c in itertools.combinations(arms, 3):
        if any(e in opp for e in itertools.combinations(c, 2)) and not on("all_threes"): continue     # two of them opposite: flat by that, or nearly so, and no hand
        d = det(*[V[x] for x in c]); l = math.prod(dot(V[x], V[x]) for x in c)
        three[c] = None if sign(d * d - n_(key) * l) < 0 else c if d > 0 else (c[1], c[0], c[2])
    return three, frozenset(opp)


def turn_word(X, sort, a, b, A, B):
    """s, c: {(x, y): sign}.  o: the arms of both ends in the order they stand round the join, seen from a to b"""
    if sort == "o": return tuple(azimuths(X, a, b, [(x, a) for x in A] + [(y, b) for y in B]))
    e = sub(X[b], X[a]); ee = dot(e, e); out = {}
    for x in A:
        for y in B:
            p, q = sub(X[x], X[a]), sub(X[y], X[b])
            out[x, y] = sign(det(e, p, q)) if sort == "s" else sign(ee * dot(p, q) - dot(e, p) * dot(e, q))
    return out


def outward(X, faces):
    """do the faces go round, seen from outside, against the clock?  The sign of the room they shut in"""
    vol = 0
    for f in faces: vol += sum(det(X[f[0]], X[f[i]], X[f[i + 1]]) for i in range(1, len(f) - 1))
    return sign(vol) > 0


class Words:
    """all that the table says of a drawing"""
    def __init__(s, G, hand, turn, beside=(), charge=None, spin=None, way=None, inside=(), thread=(), loops=None):
        s.G, s.hand, s.turn, s.beside, s.inside = G, hand, turn, set(beside), set(inside)
        s.charge, s.spin, s.way, s.thread, s.loops = charge or {}, spin or {}, way or {}, list(thread), loops
        s.shell = []                                                # closed shells: their faces, each gone round as seen from outside
        s.rings, s.how = [], []                                     # from a string: the loops in its order, and their books


def words_of(D):
    G, beside = joins(D); X = D.X
    hand = {v: hand_word(X, v, sort, arms) for v, sort, arms in G.hands if not (on("no_hand") and sort == "4" or on("no_sulphur") and sort == "3")}
    turn = {(t[2], t[3]): turn_word(X, t[1], *t[2:]) for t in G.turns if not (on("no_side") and t[0] == "t2" or on("no_turn") and t[0] in ("t8", "t1", "t4"))}
    charge = defaultdict(int)
    for v, q in D.charge.items(): charge[G.piece[v]] += q
    way = {}
    for v, m in D.way.items():
        way[v] = {}
        for x in sorted(G.S[v] | G.T[v]):
            r = sub(X[x], X[v]); c = dot(m, r)
            way[v][x] = 0 if sign(c * c - n_("m1") * dot(m, m) * dot(r, r)) < 0 else 1 if c > 0 else 2
    if on("no_charge"): charge = {}
    if on("no_way"): way = {}
    W = Words(G, hand, turn, beside, dict(charge), D.spin, way)
    if not on("no_shell"): W.shell = [f if outward(X, f) else [q[::-1] for q in f] for f in G.shells]
    W.inside, W.thread, W.loops = holds(D, G)
    return W


# ------------------------------------------------------------------ what hangs on sticks that never meet
def closed_rings(G, ties=False):
    """a least set of rings of joins (or of joins and ties), by length, and which of them let nothing through (line k1)"""
    left = {v: set(q) | (G.T[v] if ties else set()) for v, q in enumerate(G.S)}; todo = [v for v in left if len(left[v]) < 2]
    for v in todo:
        for u in list(left[v]):
            left[v].discard(u); left[u].discard(v)
            if len(left[u]) == 1: todo.append(u)
    E = sorted({(min(a, b), max(a, b)) for a in left for b in left[a]}); bit = {e: 1 << i for i, e in enumerate(E)}
    want = len(E) - sum(1 for v in left if left[v]) ; seen = set(); k = 0
    for v in left:
        if left[v] and v not in seen:
            k += 1; q = [v]; seen.add(v)
            for u in q: q += [w for w in left[u] if w not in seen and not seen.add(w)]
    want += k; cand = set()
    for v in left:
        if not left[v] or len(cand) > 20000: continue
        come, d, q = {v: None}, {v: 0}, [v]
        for u in q:
            for w in sorted(left[u]):
                if w not in come: come[w] = u; d[w] = d[u] + 1; q.append(w)
        for a, b in E:
            if a in come and come[a] != b and come[b] != a:
                pa, pb = [a], [b]
                while come[pa[-1]] is not None: pa.append(come[pa[-1]])
                while come[pb[-1]] is not None: pb.append(come[pb[-1]])
                if len(set(pa) & set(pb)) == 1:
                    r = pa[::-1] + pb[:-1]; i = r.index(min(r)); r = r[i:] + r[:i]
                    cand.add(tuple(r) if r[1] < r[-1] else (r[0], *r[:0:-1]))
    base, out = {}, []
    for r in sorted(cand, key=lambda r: (len(r), r)):
        if len(out) == want: break
        m = 0
        for a, b in zip(r, r[1:] + r[:1]): m ^= bit[min(a, b), max(a, b)]
        while m and m.bit_length() in base: m ^= base[m.bit_length()]
        if m: base[m.bit_length()] = m; out.append(r)
    return [(r, not ties and shut(G, r)) for r in out]


def rounds_linked(X, r, q):
    """how often the round q goes through the round r, each way counted with its sign"""
    m = len(r); mid = tuple(sum(X[v][j] for v in r) for j in range(3)); big = lambda p: tuple(m * x for x in p)
    return sum(pierces((big(X[a]), big(X[b])), (mid, big(X[c]), big(X[d]))) for a, b in zip(q, q[1:] + q[:1]) for c, d in zip(r, r[1:] + r[:1]))


def longest(G, a, b): return float(wall(G.Z[a], G.Z[b], "join")) ** .5


def shut(G, r):
    """a round of sticks seen from a point inside its own hull fills a whole turn at least (Fenchel); each stick here, at its
    longest and with its ends as near as the wall allows to an atom of the least breadth, fills so much"""
    small = min((breadth(z) for z in {*G.Z} | {6} if z > 1), default=breadth(6)); tot = 0
    for a, b in zip(r, r[1:] + r[:1]):
        k = float(n_("w5") * (min(breadth(G.Z[a]), breadth(G.Z[b])) + small)); tot += 2 * math.asin(min(1, longest(G, a, b) / 2 / k))
    return math.degrees(tot) < float(n_("k1"))


def pierces(P, T):
    """+1 or -1 if the stick P goes through the triangle T, 0 if not; on its edge is a wall"""
    (p, q), (a, b, c) = P, T; n = cross(sub(b, a), sub(c, a)); u, v = dot(n, sub(p, a)), dot(n, sub(q, a))
    if (u > 0) == (v > 0) and u and v: return 0
    d = sub(q, p); s = [det(d, sub(a, p), sub(b, p)), det(d, sub(b, p), sub(c, p)), det(d, sub(c, p), sub(a, p))]
    if min(s) < 0 < max(s): return 0
    if 0 in s or not u or not v: raise OnWall("a stick on the edge of a ring's disc")
    return 1 if v > u else -1


def pulled_free(D, G, ring, u, v, seen):
    """lead the ring's piece off over the end that v begins: its middle from atom to atom along the chain and then straight on, or
    straight on at once, along the stick u-v it stands at or towards the middle of what hangs there; and see in whole numbers whether
    any wall of w5 or w7 is met on the way.  True is a proof; False is only 'not so'"""
    here = tuple(sum(D.X[x][j] for x in ring) for j in range(3)); m, far = len(ring), 60 * D.width * len(ring); come, todo = {v: None}, [v]
    for w in todo: todo += [x for x in sorted(G.S[w]) if x in seen and x not in come and not come.update({x: w})]
    tip, road = todo[-1], []
    while tip is not None: road.append(tuple(m * c for c in D.X[tip])); tip = come[tip]
    road = road[::-1]; last = sub(road[-1], road[-2] if len(road) > 1 else here); roads = [road + [add(road[-1], tuple(40 * c for c in last))]]
    for e in (sub(D.X[v], D.X[u]), sub(tuple(sum(D.X[x][j] for x in seen) * m for j in range(3)), tuple(len(seen) * c for c in here))):
        l = math.isqrt(dot(e, e)) or 1; roads.append([add(here, tuple(far * c // l for c in e))])
    return any(led_along(D, G, ring, here, road) for road in roads)


def led_along(D, G, ring, here, road):
    """the ring's piece moved as a whole, its middle from `here` to each place of the road in turn"""
    Z, k, m = D.Z, G.piece[ring[0]], len(ring); X = [tuple(m * c for c in p) for p in D.X]; u2 = F(D.width * m, 100) ** 2
    mine = [x for x in range(len(Z)) if G.piece[x] == k]; rest = [x for x in range(len(Z)) if G.piece[x] != k]
    off = (0, 0, 0)
    for q in road:
        way = sub(sub(q, here), off); ww = dot(way, way); Y = {a: add(X[a], off) for a in mine}; off = add(off, way)
        if not ww: continue
        for a in mine:
            for b in rest:
                if 1 in (Z[a], Z[b]): continue
                r = sub(Y[a], X[b]); s = -dot(r, way); low = F(dot(r, r)) if s <= 0 else F(dot(add(r, way), add(r, way))) if s >= ww else dot(r, r) - F(s * s, ww)
                if low <= wall(Z[a], Z[b], "pressed") * u2: return False
        for a, b in G.strong:                                        # each stick of the ring sweeps a strip: no stick may cut it
            if G.piece[a] != k: continue
            for c, d in G.strong:
                if G.piece[c] != k and any(pierces((X[c], X[d]), T) for T in ((Y[a], Y[b], add(Y[b], way)), (Y[a], add(Y[b], way), add(Y[a], way)))): return False
    return True


def holds(D, G):
    """cages, rods and nooses held by width, and the loops that are left for the books"""
    Z = D.Z; X = nudged(D.X); rings = closed_rings(G); wide = [r for r, c in rings if not c]; by = defaultdict(list)
    for r in wide: by[G.piece[r[0]]].append(r)
    if any(len(q) > 1 for q in by.values()): raise NotImplementedError("two big loops in one piece")
    if G.ties:
        tied = [r for r, _ in closed_rings(G, True)]; odd_ = [r for r in tied if any(b not in G.S[a] for a, b in zip(r, r[1:] + r[:1]))]
        if any(not {*r} & {*q} and rounds_linked(X, r, q) for r in odd_ for q in tied): raise NotImplementedError("links through rings of ties")
        if any(len(pulled_in([[X[v] for v in r]])[0]) > 3 for r in odd_) and not on("no_warning"): raise NotImplementedError("a ring closed by ties that may be knotted")
    inside, thread = set(), []
    faces = defaultdict(list)
    for r, c in rings:
        if c: faces[G.piece[r[0]]].append(r)
    for k, fs in faces.items():
        for g in (sorted(set(range(G.pieces)) - {k}) if len(fs) > 3 else ()):
            v = next(v for v in range(len(Z)) if G.piece[v] == g)
            if in_cage(D, X, G, k, X[v]): inside.add((g, k))
    for (k, (r,)) in sorted(by.items()):
        mid = tuple(sum(X[v][j] for v in r) for j in range(3)); m = len(r); big = lambda p: tuple(m * x for x in p); cut = []
        for a, b in G.strong:
            if a in r or b in r or any(a in q and b in q for q in wide): continue
            n = sum(pierces((big(X[a]), big(X[b])), (mid, big(X[p]), big(X[q]))) for p, q in zip(r, r[1:] + r[:1]))
            if n: cut.append((a, b) if n > 0 else (b, a))
        for g in sorted({G.piece[a] for a, _ in cut}):
            mine = [e for e in cut if G.piece[e[0]] == g]
            if len(mine) > 1: raise NotImplementedError("a chain that goes through a ring more than once")
            (a, b), = mine; side = [part(G, v, {frozenset((a, b))}, set(r)) for v in (a, b)]
            if b in side[0][0]: raise NotImplementedError("a loop through a ring that no book tells")
            ends = [wide_end(D, G, r, v, *s) for v, s in zip((a, b), side)]
            if all(e is not None for e in ends):
                if not on("no_thread"): thread.append((r, ends[0], ends[1]))
            elif g == k or not any(e is None and pulled_free(D, G, r, u, v, s[0]) for e, u, v, s in zip(ends, (b, a), (a, b), side)):
                raise NotImplementedError("can't tell whether the ring slips off")
    loops = [r for q in by.values() for r in q]
    return inside if not on("no_cage") else set(), thread, [(r, [D.X[v] for v in r]) for r in loops] or None


def nudged(X):
    """places made 64 times finer and each moved by chance by a hair: whether a stick goes through a ring hangs on no such hair, but a
    thing drawn quite flat would else lie on the edge of the triangles the ring is filled with"""
    rnd = random.Random(64); return [tuple(64 * c + rnd.randint(-9, 9) for c in p) for p in X]


def part(G, v, cut, ring):
    """what hangs on v when the joins in cut are cut; stops at the ring's atoms, and says at which it arrived"""
    seen, todo, at = {v}, [v], []
    for u in todo:
        for w in G.S[u]:
            if frozenset((u, w)) in cut or w in seen: continue
            if w in ring: at.append(w); continue
            seen.add(w); todo.append(w)
    return seen, at


def strands(G, v, p, deep=0):
    """how many strands a ring has to hold at once, at the least, to let pass all that hangs on v, come to from p: it may take a
    branching's arms one by one, the thinnest first, and lay each alongside; what waits then counts for one.  A ring has two sides"""
    arms = [x for x in G.S[v] if x != p and G.Z[x] > 1]
    if deep > 40 or any(G.ring.get((v, x)) for x in arms): return 2
    b = sorted(strands(G, x, v, deep + 1) for x in arms)
    return 1 if not b else b[0] if len(b) == 1 else max(1 + b[-2], b[-1])


def wide_end(D, G, ring, v, seen, at):
    """the atom that names an end which the ring can't leave by, whatever way its arms are laid (line k2): the ring's own atom that it
    hangs on; or the first branching, if all the ring's joins at their longest can't go round so many strands at the walls of w1, w5"""
    if at: return at[0]
    p, u = None, v
    while True:
        arms = [x for x in G.S[u] if x != p and x in seen and G.Z[x] > 1]
        if len(arms) != 1 or G.ring.get((u, arms[0])): break
        p, u = u, arms[0]
    if not arms: return None
    L = sum(longest(G, a, b) for a, b in zip(ring, ring[1:] + ring[:1])); l = longest(G, ring[0], ring[1]); k = math.sqrt((float(n_("w5")) * 2 * float(breadth(6))) ** 2 - (l / 2) ** 2)
    need = l * math.pi / math.asin(l / 2 / k) + {1: 0, 2: 2, 3: 3}.get(strands(G, u, p), 4) * float(n_("k2")) * float(wall(6, 6, "join")) ** .5
    return u if need > L or on("all_wide") else None


def in_cage(D, X, G, k, p):
    """is the place p inside the shell of shut rings of piece k: the rings filled with triangles, if each join lies in two"""
    rings = [r for r in small_rings(G, k) if shut(G, r)]; has = defaultdict(list)
    for i, r in enumerate(rings):
        for a, b in zip(r, r[1:] + r[:1]): has[frozenset((a, b))].append((i, (a, b)))
    if not rings or any(len(q) != 2 for q in has.values()): return False
    way, todo = {0: 1}, [0]
    for i in todo:
        r = rings[i]
        for a, b in zip(r, r[1:] + r[:1]):
            for j, e in has[frozenset((a, b))]:
                if j != i:
                    w = way[i] * (-1 if e == (a, b) else 1)
                    if way.setdefault(j, w) != w: return False
                    if j not in todo: todo.append(j)
    w = 64 * D.width; far = (p[0] + 9973 * w + 13, p[1] + 3001 * w + 7, p[2] + 1009 * w + 11); n = 0
    for i, w in way.items():
        r = [X[v] for v in rings[i]]; m = len(r); mid = tuple(sum(x[j] for x in r) for j in range(3)); big = lambda q: tuple(m * x for x in q)
        n += w * sum(pierces((big(p), big(far)), (mid, big(a), big(b))) for a, b in zip(r, r[1:] + r[:1]))
    return bool(n)


def small_rings(G, k):
    """every ring of piece k that has no short cut, up to eight atoms"""
    out = set(); atoms = [v for v in range(len(G.Z)) if G.piece[v] == k]

    def grow(p):
        for w in G.S[p[-1]]:
            if w == p[0] and len(p) > 2 and p[1] < p[-1]:
                if all(b not in G.S[a] or (i - j) % len(p) in (1, len(p) - 1) for i, a in enumerate(p) for j, b in enumerate(p) if i > j): out.add(p)
            elif w > p[0] and w not in p and len(p) < 8 and not any(w in G.S[x] for x in p[1:-1]): grow(p + (w,))
    for v in atoms: grow((v,))
    return sorted(out)


# ------------------------------------------------------------------ loops to books (links_998.py does the books)
def cut_by(P, T):
    """does the stick P cut the triangle T?  One that shares a corner with it does so only if it runs back into it"""
    for i, c in enumerate(T):
        if c in P:
            d = sub(P[1] if P[0] == c else P[0], c); a, b = sub(T[i - 2], c), sub(T[i - 1], c); n = cross(a, b)
            return any(n) and dot(n, d) == 0 and dot(n, cross(a, d)) >= 0 and dot(n, cross(d, b)) >= 0
    try: return pierces(P, T) != 0
    except OnWall: return True


def pulled_in(P):
    """closed corner paths with every corner taken out over whose triangle no stick goes; three corners are left of what isn't tangled"""
    P = [list(l) for l in P]; sticks = lambda: [(l[i - 1], l[i]) for l in P for i in range(len(l))]; again = True
    while again:
        again = False
        for l in P:
            i = 0
            while i < len(l) and len(l) > 3:
                T = (l[i - 1], l[i], l[(i + 1) % len(l)])
                if not any(cut_by(s, T) for s in sticks() if s not in ((T[0], T[1]), (T[1], T[2]))): l.pop(i); again = True
                else: i += 1
    return P


def on_the_grid(loops):
    """closed corner paths bent into sticks along x, y and z: first corners are pulled in, then each stick is laid along the
    three ways in turn; each step sweeps a triangle, and is taken only if no stick cuts it"""
    P = pulled_in([nudged(l) for l in loops]); sticks = lambda: [(l[i - 1], l[i]) for l in P for i in range(len(l))]
    for l in P:
        i = 0
        while i < len(l):
            p, q = l[i], l[(i + 1) % len(l)]
            if sum(a != b for a, b in zip(p, q)) < 2: i += 1; continue
            for o in itertools.permutations(range(3)):
                c1 = tuple(q[j] if j == o[0] else p[j] for j in range(3)); c2 = tuple(p[j] if j == o[2] else q[j] for j in range(3))
                rest = [s for s in sticks() if s != (p, q)]
                if not any(cut_by(s, T) for s in rest for T in ((p, c1, q), (c1, c2, q))):
                    l[i + 1:i + 1] = [c for c in (c1, c2) if c not in (p, q)]; break
            else:
                m = tuple((a + b) // 2 for a, b in zip(p, q))
                if m in (p, q): raise NotImplementedError("a knot too tight for the grid")
                l.insert(i + 1, m); continue
            i += 1
    return P


def clumped(loops, kinds):
    """the least books of the loops, each told with its kind (a whole number) and its way round"""
    L = books(); todo, how = [L.book_of(on_the_grid(loops))], []
    while todo:
        small, seen = L.shrink(todo.pop())
        parts = next((c for c in map(list, map(L.clumps, seen)) if len(c) > 1), None)
        if parts: todo += parts; continue
        if len(small) > 2 or len({l for *_, l in small}) > 1:
            how.append(L.least_page(small, dict(enumerate(kinds)), {i: False for i in range(len(kinds))})[0])
    how.sort(key=lambda s: (len(s), s)); return L.gam(len(how)) + "".join(how)


# ------------------------------------------------------------------ the string
def gam(n):
    b = format(n + 1, "b"); return "0" * (len(b) - 1) + b


def zig(k): return 2 * k if k >= 0 else -2 * k - 1
def zag(n): return n // 2 if n % 2 == 0 else -(n + 1) // 2
def fix(k, m): return format(k, "0%db" % (m - 1).bit_length()) if m > 1 else ""


class Bits:
    def __init__(s, t): s.t, s.i = t, 0

    def raw(s, w): s.i += w; return int(s.t[s.i - w:s.i] or "0", 2)

    def fix(s, m): return s.raw((m - 1).bit_length()) if m > 1 else 0

    def gam(s):
        z = 0
        while s.t[s.i + z] == "0": z += 1
        s.i += z; return s.raw(z + 1) - 1


def first_edge(faces, pos):
    """of a shell: its first atom a, that one's first neighbour b in it, and the two atoms x, y that stand before a on the face gone along
    a-b, and after a on the face gone along b-a: turned over, the shell gives y, x"""
    a = min((v for f in faces for v in f), key=pos.__getitem__); near = [(f, i) for f in faces for i in range(len(f)) if f[i] == a]
    b = min((f[(i + 1) % len(f)] for f, i in near), key=pos.__getitem__)
    x = next(f[i - 1] for f, i in near if f[(i + 1) % len(f)] == b); y = next(f[(i + 1) % len(f)] for f, i in near if f[i - 1] == b); return a, b, x, y


def spelled(W, order):
    """the words as bits, the atoms told in this order.  What is told at all follows from the joins, so only answers stand"""
    G = W.G; n = len(order); pos = [0] * n
    for i, v in enumerate(order): pos[v] = i
    back = [[] for _ in range(n)]
    for k, E in ((0, G.strong), (1, G.ties), (3, G.pressed)):
        for a, b in E:
            i, j = pos[a], pos[b]; back[max(i, j)].append((abs(i - j) - 1, 2 if k == 1 and i < j else k))
    out = [gam(n)]
    for i, v in enumerate(order):
        out.append(gam(0 if on("no_element") and G.Z[v] != 1 else G.Z[v])); out.append("0" if v not in W.spin else "1" + gam(W.spin[v])); out.append(str(int(v in W.way)))
        back[i].sort(); out.append(gam(len(back[i])) + "".join(gam(d) + fix(k, 4) for d, k in back[i]))
    rank = {}
    for v in order: rank.setdefault(G.piece[v], len(rank))
    for k in rank: out.append(gam(zig(W.charge.get(k, 0))))
    for pairs, both in ((W.beside, True), (W.inside, False)):
        q = sorted(tuple(sorted((rank[a], rank[b]))) if both else (rank[a], rank[b]) for a, b in pairs)
        out.append(gam(len(q)) + "".join(fix(a, len(rank)) + fix(b, len(rank)) for a, b in q))
    by = {v: (sort, arms) for v, sort, arms in G.hands}
    for v in order:
        if v not in W.hand: continue
        sort, arms = by[v]; w = W.hand[v]
        if sort == "4": out.append(str(odd([pos[x] for x in w]))); continue
        three, opp = {frozenset(c): o for c, o in w[0].items()}, {frozenset(o) for o in w[1]}; s = sorted(arms, key=pos.__getitem__)
        if sort == "M": out += [str(int(frozenset(c) in opp)) for c in itertools.combinations(s, 2)]
        for c in itertools.combinations(s, 3):
            if frozenset(c) in three: o = three[frozenset(c)]; out.append("0" if o is None else "1" + str(odd([pos[x] for x in o])))
    for f in sorted(W.shell, key=lambda f: min(pos[v] for q in f for v in q)):       # a shell, seen from outside: one sign
        a, b, x, y = first_edge(f, pos); out.append(str(int(pos[x] > pos[y])))
    for t in sorted(G.turns, key=lambda t: sorted((pos[t[2]], pos[t[3]]))):
        _, sort, a, b, A, B = t
        if (a, b) not in W.turn: continue
        w = W.turn[a, b]
        if sort == "o":
            q = list(w) if pos[a] < pos[b] else list(w)[::-1]; left = sorted(A + B, key=pos.__getitem__)
            i = q.index(left[0]); q = q[i:] + q[:i]; left.pop(0)
            for x in q[1:]: out.append(fix(left.index(x), len(left))); left.remove(x)
        else:
            A, B = (sorted(q, key=pos.__getitem__) for q in ((A, B) if pos[a] < pos[b] else (B, A)))
            out += [str(int((w[x, y] if (x, y) in w else w[y, x]) < 0)) for x in A for y in B]
    for v in order:
        if v in W.way: out += [fix(W.way[v][x], 3) for x in sorted(W.way[v], key=pos.__getitem__)]
    rounds = []
    for r, p, q in W.thread:                                         # the ring from its first atom towards its lesser neighbour
        i = min(range(len(r)), key=lambda i: pos[r[i]]); f = r[i:] + r[:i]
        if pos[f[1]] > pos[f[-1]]: f, p, q = (f[0], *f[:0:-1]), q, p
        rounds.append((pos[f[0]], pos[f[1]], pos[p], pos[q]))
    out.append(gam(len(rounds)) + "".join(fix(x, n) for r in sorted(rounds) for x in r))
    if W.loops:
        q = []
        for r, P in W.loops:
            i = min(range(len(r)), key=lambda i: pos[r[i]]); f, P = list(r[i:] + r[:i]), P[i:] + P[:i]
            if pos[f[1]] > pos[f[-1]]: f, P = [f[0]] + f[:0:-1], [P[0]] + P[:0:-1]
            q.append((pos[f[0]], P))
        q.sort(); key = tuple(x for x, _ in q)
        cache = W.__dict__.setdefault("memo", {}); way = tuple((tuple(P[0]), tuple(P[1])) for _, P in q)
        if way not in cache: cache[way] = clumped([P for _, P in q], list(range(len(q))))
        out.append(cache[way])
    else: out.append(gam(0))
    return "".join(out)


def least(W):
    """the least string over all orders that a sorting by likeness allows.  Hands and turns take part in the sorting; where
    two orders give one string the swap between them is a symmetry of the whole, and what it makes alike isn't tried again"""
    G = W.G; n = len(G.Z); link = [[] for _ in range(n)]
    for k, E in ((0, G.strong), (1, G.ties), (3, G.pressed)):
        for a, b in E: link[a].append((b, k)); link[b].append((a, k + (k == 1)))
    four = [(v, W.hand[v]) for v, sort, _ in G.hands if sort == "4" and v in W.hand]
    three = [(v, o) for v, sort, _ in G.hands if sort != "4" and v in W.hand for o in W.hand[v][0].values() if o]
    rounds = [(a, b, W.turn[a, b]) for _, sort, a, b, _, _ in G.turns if sort == "o" and (a, b) in W.turn]
    pairs = [(a, b, x, y, w) for _, sort, a, b, _, _ in G.turns if sort != "o" and (a, b) in W.turn for (x, y), w in W.turn[a, b].items()]
    size = Counter(G.piece); near = defaultdict(list)
    for k, E in ((0, W.beside), (1, W.inside)):
        for a, b in E: near[a].append((b, k)); near[b].append((a, 2 * k))
    members = defaultdict(list)
    for v in range(n): members[G.piece[v]].append(v)

    def settle(col):
        while True:
            sig = [[] for _ in range(n)]
            for v in range(n): sig[v] += [(k, col[u]) for u, k in link[v]]
            for v, arms in four:
                c = [col[x] for x in arms]
                for i, x in enumerate(arms):
                    rest = c[:i] + c[i + 1:]
                    if len(set(rest)) == 3: sig[x].append((10, col[v], (odd(rest) + i) % 2, *sorted(rest)))
                if len(set(c)) == 4: sig[v].append((11, odd(c)))
            for v, (x, y, z) in three:
                for p, q, r in ((x, y, z), (y, z, x), (z, x, y)): sig[p].append((12, col[v], col[q], col[r]))
                c = [col[x], col[y], col[z]]
                if len(set(c)) == 3: sig[v].append((13, odd(c), *sorted(c)))
            for a, b, w in rounds:
                m = len(w); c = [col[x] for x in w]
                for i, x in enumerate(w):
                    f, r = c[i:] + c[:i], c[i::-1] + c[:i:-1]
                    sig[x] += [(14, col[a], col[b], *f), (14, col[b], col[a], *r)]
                sig[a].append((15, col[b], min(c[i:] + c[:i] for i in range(m)))); sig[b].append((15, col[a], min(c[i::-1] + c[:i:-1] for i in range(m))))
            for a, b, x, y, w in pairs:
                for p, q, r, s in ((x, a, b, y), (y, b, a, x)): sig[p].append((16, w, col[q], col[r], col[s])); sig[q].append((17, w, col[p], col[r], col[s]))
            for v, w in W.way.items():
                for x, k in w.items(): sig[v].append((18, k, col[x])); sig[x].append((19, k, col[v]))
            if near:
                pc = {k: tuple(sorted(col[v] for v in q)) for k, q in members.items()}
                for k, q in near.items():
                    t = tuple(sorted((w, pc[u]) for u, w in q))
                    for v in members[k]: sig[v].append((20, t))
            for f in W.shell:
                for q in f:
                    for x, v, y in zip(q[-1:] + q[:-1], q, q[1:] + q[:1]): sig[v].append((22, col[x], col[y])); sig[x].append((23, col[v], col[y])); sig[y].append((24, col[x], col[v]))
            for r, p, q in W.thread:
                sig[p].append((21, 0)); sig[q].append((21, 0))
                for x in r: sig[x].append((21, 1))
            sig = [(col[v], sorted(map(repr, sig[v]))) for v in range(n)]; keys = [repr(s) for s in sig]
            rank = {k: i for i, k in enumerate(sorted(set(keys), key=lambda k: (int(k[1:k.index(",")]), k)))}
            new = [rank[k] for k in keys]
            if len(rank) == len(set(col)): return new
            col = new
    swaps, first = [], {}

    def alike(a, done, fixed):
        seen, todo = {a}, [a]; use = [g for g in swaps if all(g[x] == x for x in fixed)]
        while todo:
            x = todo.pop()
            if x in done: return True
            for g in use:
                if g[x] not in seen: seen.add(g[x]); todo.append(g[x])
        return False

    def go(col, fixed):
        col = settle(col); cells = defaultdict(list)
        for v in range(n): cells[col[v]].append(v)
        many = [c for c in cells if len(cells[c]) > 1]
        if not many:
            order = sorted(range(n), key=col.__getitem__); code = spelled(W, order)
            if code in first:
                g = [0] * n
                for x, y in zip(first[code], order): g[x] = y
                swaps.append(g)
            else: first[code] = order
            return code, order
        c = min(many, key=lambda c: (len(cells[c]), c)); best, done = None, set()
        for v in cells[c]:
            if done and alike(v, done, fixed): continue
            r = go([2 * x + (u != v) if x == c else 2 * x + 1 for u, x in enumerate(col)], fixed + [v]); done.add(v)
            if best is None or (len(r[0]), r[0]) < (len(best[0]), best[0]): best = r
        return best
    start = [(G.Z[v], W.spin.get(v, -1), v in W.way, size[G.piece[v]], W.charge.get(G.piece[v], 0), len(G.S[v]), len(G.T[v])) for v in range(n)]
    rank = {s: i for i, s in enumerate(sorted(set(start)))}
    if on("any_order"): return spelled(W, list(range(n)))
    return go([rank[s] for s in start], [])[0]


def string(D): return least(words_of(D))


def unspelled(t):
    """the words back from the string, the atoms in the string's own order"""
    B = Bits(t); n = B.gam(); Z, spin, way, E = [], {}, {}, {0: [], 1: [], 3: []}
    for i in range(n):
        Z.append(B.gam())
        if B.raw(1): spin[i] = B.gam()
        if B.raw(1): way[i] = {}
        for _ in range(B.gam()):
            j = i - B.gam() - 1; k = B.fix(4)
            E[1 if k == 2 else k].append((i, j) if k == 1 else (j, i) if k == 2 else (j, i))
    G = Graph(Z, E[0], E[1], E[3]); charge = {k: zag(B.gam()) for k in range(G.pieces)}; two = []
    for _ in range(2): two.append({(B.fix(G.pieces), B.fix(G.pieces)) for _ in range(B.gam())})
    hand, turn = {}, {}
    for v, sort, arms in G.hands:
        flip = lambda c: (c[1], c[0], *c[2:])
        if sort == "4": hand[v] = flip(arms) if B.raw(1) else tuple(arms); continue
        opp = frozenset(c for c in itertools.combinations(arms, 2) if B.raw(1)) if sort == "M" else frozenset()
        hand[v] = {c: (None if not B.raw(1) else flip(c) if B.raw(1) else c) for c in itertools.combinations(arms, 3) if not any(e in opp for e in itertools.combinations(c, 2))}, opp
    shell = []
    for f in sorted(G.shells, key=lambda f: min(v for q in f for v in q)):
        a, b, x, y = first_edge(f, range(n)); shell.append(f if (x > y) == B.raw(1) else [q[::-1] for q in f])
    for _, sort, a, b, A, P in sorted(G.turns, key=lambda t: sorted((t[2], t[3]))):
        if sort == "o":
            left = sorted(A + P); q = [left.pop(0)]
            while left: q.append(left.pop(B.fix(len(left))))
            q = q if a < b else q[::-1]; i = q.index(A[0]); turn[a, b] = tuple(q[i:] + q[:i])
        else:
            turn[a, b] = {(x, y) if a < b else (y, x): 1 - 2 * B.raw(1) for x in (A if a < b else P) for y in (P if a < b else A)}
    for v in way: way[v] = {x: B.fix(3) for x in sorted(G.S[v] | G.T[v])}
    thread = [tuple(B.fix(n) for _ in range(4)) for _ in range(B.gam())]; base = B.i; how = []
    wide = [r for r, c in closed_rings(G) if not c]; rings = []
    for r in wide:
        i = r.index(min(r)); f = r[i:] + r[:i]; rings.append(f if f[1] < f[-1] else (f[0], *f[:0:-1]))
    rings.sort(); L = books()
    for _ in range(B.gam()):
        b2 = L.Bits(t); b2.i = B.i; how.append(L.unpage(b2, [True] * len(rings))); B.i = b2.i
    W = Words(G, hand, turn, two[0], charge, spin, way, two[1])
    W.shell = shell; W.thread = [(next(r for r in rings if r[:2] == q[:2]), q[2], q[3]) for q in thread]; W.rings, W.how = rings, how
    assert B.i == len(t); return W


# ------------------------------------------------------------------ a drawing from the words
IDEAL = math.acos(-1 / 3)


def corner(G, v, x, y):
    """the angle that is asked for at v between its arms x and y; only a start, the walls decide"""
    r = next((r for r in (G.ring.get((v, x), ()), G.ring.get((v, y), ())) if r and {x, v, y} <= set(r)), ())
    if 3 <= len(r) <= 5: return math.pi * (1 - 2 / len(r))
    if G.straight(v): return math.pi
    if G.flat(v): return 2 * math.pi / 3 if len(r) != 7 else math.radians(127)
    if G.bent(v): return math.radians(104 if 1 in (G.Z[x], G.Z[y]) else 112 if G.Z[v] == 8 else 102)
    return IDEAL if len(G.S[v]) != 3 else math.radians(103)


def targets(W, more=()):
    """pairs with a length, fours with a volume: what the words ask of a drawing, in atom widths; for the turns in `more` with more weight"""
    G = W.G; n = len(G.Z); long_ = {}; vol = []
    R = lambda a, b: float(reach(G.Z[a]) + reach(G.Z[b])) / 100
    for a, b in G.strong: long_[a, b] = R(a, b), .5 if METAL(G.Z[a]) and METAL(G.Z[b]) else 1.0
    for r, _, _ in W.thread:                                         # a small ring round a stick has to stretch, or it lies flat on its walls
        for a, b in zip(r, r[1:] + r[:1]) if len(r) < 10 else (): long_[min(a, b), max(a, b)] = .92 * longest(G, a, b) / 100, 1.0
    bearer = {h: min(G.S[h]) for h, _ in G.ties if G.Z[h] == 1}
    for h, t in G.ties:
        if h in bearer: d = bearer[h]; long_[min(d, t), max(d, t)] = R(d, t) + 2.9, .3; long_[min(h, t), max(h, t)] = R(d, t) + 2.9 - R(h, d), .5
        else: long_[min(h, t), max(h, t)] = R(h, t), 1.0
    for a, b in G.pressed: long_[a, b] = .85 * wall(G.Z[a], G.Z[b], "pressed") ** .5 / 100, 1.0
    put = lambda x, y, d, w: long_.setdefault((min(x, y), max(x, y)), (d, w))
    arm = lambda v, x: long_[min(v, x), max(v, x)][0]
    hands = {v: (sort, arms) for v, sort, arms in G.hands}
    for v in range(n):                                               # a run of straight atoms is held out straight, end to end
        for x in G.S[v] if not G.straight(v) else ():
            p, q, d = v, x, arm(v, x)
            while G.straight(q) and q != v: p, q = q, next(y for y in G.S[q] if y != p); d += arm(p, q); put(v, q, 1.03 * d, 6.0)
    for v in range(n):
        arms = sorted(G.S[v] | (G.T[v] if G.Z[v] != 1 else set())); sort = hands.get(v, (0, 0))[0]
        for x, y in itertools.combinations(arms, 2):
            if sort == "M":
                c = tuple(sorted((x, y))); o = W.hand[v][1]; free = [k for k in W.hand[v][0] if x in k and y in k]
                a = math.pi if c in o else math.pi / 2 if o or not free else IDEAL
                if len(arms) == 5 and o and c not in o and not any(x in k or y in k for k in o): a = 2 * math.pi / 3
            elif G.T[v] and G.Z[v] != 1: a = IDEAL
            else: a = corner(G, v, x, y)
            p, q = arm(v, x), arm(v, y); put(x, y, math.sqrt(p * p + q * q - 2 * p * q * math.cos(a)), .6 if not G.T[v] else .15)
        if v in W.hand:
            w = W.hand[v]
            if sort == "4":
                for i in range(4):
                    c = list(w[:i] + w[i + 1:]); c = c if i % 2 == 0 else [c[1], c[0], c[2]]
                    vol.append((v, *c, .77 * math.prod(arm(v, x) for x in c)))
            else:
                for c, o in w[0].items():                            # at least so large, or at most
                    l = math.prod(arm(v, x) for x in c); vol.append((v, *(o or c), .92 * l, 0) if sort == "3" and o else (v, *(o or c), (.5 if o else .2) * l, 2 if o else 3))
        elif G.flat(v) and len(G.S[v]) == 3 and not all(G.ring.get((v, x)) for x in G.S[v]): vol.append((v, *sorted(G.S[v]), 0.0))
    for line, sort, a, b, A, B in G.turns:
        if (a, b) not in W.turn: continue
        if line == "t10": vol += [(x, a, b, y, w * 9.0, 1) for (x, y), w in W.turn[a, b].items()]; continue
        pa, pb = ends_of(G, a, b); SA, SB = sorted(G.S[a] - {pa}), sorted(G.S[b] - {pb}); gap = span(G, a, b)
        fa, fb = frame(W, a, pa, SA, 1), frame(W, b, pb, SB, -1); good = []
        for k in range(72):
            X = placed(G, a, b, fa, fb, gap, math.radians(5 * k + 1.3))
            try: good.append(turn_word(X, sort, a, b, A, B) == W.turn[a, b])
            except OnWall: good.append(False)
        if not any(good):                                            # caught in passing: the arms stand unevenly
            if sort != "o" or {*SA, *SB} != {*A, *B}: continue
            turned_to(W.turn[a, b], fa, fb); good = [k == 0 for k in range(72)]
        run = max(((k, l) for k in range(72) for l in [next((l for l in range(72) if not good[(k + l) % 72]), 72)]), key=lambda e: e[1])
        X = placed(G, a, b, fa, fb, gap, math.radians(5 * (run[0] + (run[1] - 1) / 2) + 1.3) if run[1] > 1 or sort != "o" else 0.0); real = lambda p: [c / 1e6 for c in p]
        for x in SA:
            for y in SB:
                if x != y and not (G.ring.get((a, b)) and len(G.ring[a, b]) <= 5):
                    p, q = real(X[x]), real(X[y]); put(x, y, math.dist(p, q), 1.5 if (a, b) in more else .3)
                    V = det(sub(real(X[a]), p), sub(real(X[b]), p), sub(q, p)); vol.extend([(x, a, b, y, V, 1)] * (6 if (a, b) in more else 1))
                elif sort == "s" and x in A and y in B:
                    vol.append((x, a, b, y, W.turn[a, b][x, y] * .5 * gap ** 3, 1))
    return long_, vol


def ends_of(G, a, b):
    """the neighbour of a and of b on the way from one to the other"""
    if b in G.S[a]: return b, a
    for x in G.S[a]:
        p, q = a, x
        while G.straight(q): p, q = q, next(y for y in G.S[q] if y != p)
        if q == b and x != b: return x, p


def span(G, a, b):
    p, d, q = a, 0.0, ends_of(G, a, b)[0]
    while True:
        d += float(reach(G.Z[p]) + reach(G.Z[q])) / 100
        if q == b: return d
        p, q = q, next(y for y in G.S[q] if y != p)


def frame(W, v, axis, arms, way):
    """where the arms of v stand round its axis, in its own frame: (turn about the axis, lean from it)"""
    G = W.G; hand = {v_: (sort, W.hand[v_]) for v_, sort, _ in G.hands if v_ in W.hand}; third = 2 * math.pi / 3
    if len(arms) == 1: turn = [0.0]
    elif G.flat(v): turn = [0.0, math.pi]
    elif len(arms) == 2: turn = [0.0, 2.1]
    else: turn = [0.0, third, 2 * third]
    lean = [corner(G, v, axis, x) for x in arms]
    f = {x: (t, l) for x, t, l in zip(arms, turn, lean)}
    if v in hand and len(arms) in (2, 3):                            # is this the hand that is asked for?  If not, turn it over
        P = {x: (math.sin(l) * math.cos(t), math.sin(l) * math.sin(t), way * math.cos(l)) for x, (t, l) in f.items()}
        P[axis] = (0, 0, way); sort, w = hand[v]
        if sort == "4" and all(x in P for x in w): s = det(sub(P[w[1]], P[w[0]]), sub(P[w[2]], P[w[0]]), sub(P[w[3]], P[w[0]]))
        elif sort != "4": s = next((det(*[P[x] for x in o]) for o in w[0].values() if o and all(x in P for x in o)), 1)
        else: s = 1
        if s < 0: f = {x: (-t, l) for x, (t, l) in f.items()}
    return f


def turned_to(w, fa, fb):
    """turns for the arms of both ends that stand in the order w, each end's own as evenly spread as that allows"""
    m = len(w); q = [2 * math.pi * k / m for k in range(m)]; own = []
    for f in (fa, fb):
        i = [k for k, x in enumerate(w) if x in f]
        own += [(i[k - 1], i[k], 2 * math.pi / max(len(i), 2 if len(i) < 2 else 3) if len(i) != 2 else None) for k in range(len(i))] if len(i) > 1 else []
    for _ in range(400):
        g = [0.0] * m
        for i, j, d in own:
            if d: e = (q[j] - q[i]) % (2 * math.pi) - d; g[j] -= e; g[i] += e
        for k in range(m):
            e = .3 - (q[k] - q[k - 1]) % (2 * math.pi)
            if e > 0: g[k] += 3 * e; g[k - 1] -= 3 * e
        q = [x + .1 * y for x, y in zip(q, g)]
    for f in (fa, fb):
        for k, x in enumerate(w):
            if x in f: f[x] = q[k], f[x][1]


def placed(G, a, b, fa, fb, gap, th):
    """both ends in space, a at nought and b up the third way, b's arms turned by th; whole millionths of the atom width"""
    X = {a: (0, 0, 0), b: (0, 0, round(gap * 1e6))}
    for f, v, way, t0, z0 in ((fa, a, 1, 0, 0), (fb, b, -1, th, gap)):
        for x, (t, l) in f.items():
            d = float(reach(G.Z[v]) + reach(G.Z[x])) / 100
            X[x] = tuple(round(1e6 * c) for c in (d * math.sin(l) * math.cos(t + t0), d * math.sin(l) * math.sin(t + t0), z0 + way * d * math.cos(l)))
    return X


def settled(Z, strong, ties=(), seed=0, **more):
    """words for a thing of which only the joins are given: each hand and each turn thrown, each turn well off its walls"""
    G = Graph(Z, strong, ties); r = random.Random(seed); W = Words(G, {}, {}, **more)
    for v, sort, arms in G.hands:
        if sort != "M":
            c = tuple(arms) if r.random() < .5 else (arms[1], arms[0], *arms[2:]); W.hand[v] = c if sort == "4" else ({tuple(arms): c}, frozenset())
    screw = r.choice((1, -1))
    for line, sort, a, b, A, B in G.turns:
        if line == "t10": W.turn[a, b] = {(A[0], B[0]): screw}; continue
        pa, pb = ends_of(G, a, b); fa, fb = frame(W, a, pa, sorted(G.S[a] - {pa}), 1), frame(W, b, pb, sorted(G.S[b] - {pb}), -1); got = []
        for k in range(72):
            try: got.append(turn_word(placed(G, a, b, fa, fb, span(G, a, b), math.radians(5 * k + 1.3)), sort, a, b, A, B))
            except OnWall: got.append(None)
        n = Counter(map(repr, got)); W.turn[a, b] = r.choice([g for g in got if n[repr(g)] > 9])
    return W


TO, ON = [1, 2, 0], [2, 0, 1]


def relax(W, start=None, seed=0, steps=2500, more=()):
    """push and pull the atoms till the words' lengths and volumes are met and nothing unjoined is too near; in atom widths"""
    G = W.G; n = len(G.Z); rnd = np.random.default_rng(seed); long_, vol = targets(W, more)
    P = np.array([k for k in long_]).reshape(-1, 2); d0 = np.array([v[0] for v in long_.values()]); w0 = np.array([v[1] for v in long_.values()])
    V = np.array([v[:4] for v in vol], int).reshape(-1, 4); v0 = np.array([v[4] for v in vol], float); scale = np.maximum(abs(v0), 4.0); lie = w0 == .3; kind = np.array([v[5] if len(v) > 5 else 0 for v in vol], int); lies = kind == 1
    hop = np.full((n, n), 9)
    for s in range(n):
        q = [s]; hop[s, s] = 0
        for u in q:
            if hop[s, u] < 4:
                for x in G.S[u] | G.T[u]:
                    if hop[s, x] == 9: hop[s, x] = hop[s, u] + 1; q.append(x)
    close, push = (1.12, 6.0) if W.thread or W.how else (1.25, 1.5 if start is not None else .5); w0 = np.where(w0 == 1.0, 9.0 if W.thread else 4.0 if W.how or start is not None and n < 100 else 1.5, w0)
    low = np.zeros((n, n)); C = [v for v in range(n) if G.Z[v] == 6]
    for a in range(n):
        for b in range(a):
            if (b, a) in long_ or (min(a, b), max(a, b)) in long_: continue
            za, zb = G.Z[a], G.Z[b]
            if 1 in (za, zb): m = (3.6 if za == zb else 4.2) * (close / 1.25) ** .7
            else:
                m = close * float(wall(za, zb, "pressed")) ** .5 / 100
                if TAKES(za) and TAKES(zb) and hop[a, b] > 3: m = max(m, float(wall(za, zb, "tie")) ** .5 / 100 + .5)
                if IONS(za) or IONS(zb): m = max(m, 7.5)
            if METAL(za) and METAL(zb): m = 1.2 * float(wall(za, zb, "join")) ** .5 / 100
            elif hop[a, b] <= 3: m = min(m, 1.3 * float(reach(za) + reach(zb)) / 100 + .3) if hop[a, b] == 2 else min(m, 4.3 if 1 in (za, zb) else 5.0)
            elif za == zb == 6 and G.piece[a] != G.piece[b] and (min(G.piece[a], G.piece[b]), max(G.piece[a], G.piece[b])) not in W.beside: m = 9.0
            low[a, b] = m
    I, J = np.nonzero(low); lo = low[I, J]; dim = 3 if start is not None else 4
    X = np.array(start, float) + rnd.normal(0, .12 * seed, (n, 3)) if start is not None else rnd.normal(0, 1.2 * n ** (1 / 3) + 1, (n, 4))
    v, dt, al, good = np.zeros_like(X), .05, .1, 0
    for it in range(steps):
        f = np.zeros_like(X); D = X[P[:, 0]] - X[P[:, 1]]; r = np.sqrt((D ** 2).sum(1)) + 1e-9
        now = max(1.0, 6.0 - 8.0 * it / steps) if not W.how else min(1.0, max(0.0, 3.0 * it / steps - 1))    # the lies are asked for hardest at first; on linked loops last
        g = (-2 * np.where(lie, now * w0, w0) * (np.clip(r - d0, -1, 1) if W.how else r - d0) / r)[:, None] * D; np.add.at(f, P[:, 0], g); np.add.at(f, P[:, 1], -g)
        D = X[I] - X[J]; r = np.sqrt((D ** 2).sum(1)) + 1e-9; h = r < lo; g = (2 * max(push, (18.0 if W.thread or W.how else 8.0) * it / steps - 2) * (lo[h] - r[h]) / r[h])[:, None] * D[h]
        np.add.at(f, I[h], g); np.add.at(f, J[h], -g)
        if len(V):
            A, B, E = [X[V[:, k], :3] - X[V[:, 0], :3] for k in (1, 2, 3)]; BE, EA, AB = (x[:, TO] * y[:, ON] - x[:, ON] * y[:, TO] for x, y in ((B, E), (E, A), (A, B)))
            q = np.einsum("ij,ij->i", A, BE); e = q - v0; e[kind == 2] = np.minimum(e[kind == 2], 0); k3 = kind == 3; e[k3] = np.sign(q[k3]) * np.maximum(abs(q[k3]) - v0[k3], 0); e = e / scale ** 2; c = -2 * (e * np.where(lies, now, 1.0))[:, None] * 1.5
            for k, m in ((1, BE), (2, EA), (3, AB)): np.add.at(f[:, :3], V[:, k], c * m); np.add.at(f[:, :3], V[:, 0], -c * m)
        if dim == 4: f[:, 3] -= 2 * min(2., 4 * it / steps) * X[:, 3]
        p = (f * v).sum()
        if p > 0: v = (1 - al) * v + al * f * math.sqrt((v * v).sum() / ((f * f).sum() + 1e-12)); good += 1
        else: v[:] = 0; dt *= .5; al = .1; good = 0
        if good > 5: dt = min(dt * 1.1, .25); al *= .99
        dt = max(dt, .01); v += dt * f; s = dt * v; top = np.sqrt((s ** 2).sum(1)).max(); cap = .25 if start is None else .12
        X += s * min(1, cap / (top + 1e-12))
        if it > .65 * steps and (f * f).sum() < 1e-6 * n: break
    return X[:, :3]


def whole(W, X, width=1000):
    way = {}
    for v, w in W.way.items():                                       # a way for a magnet's atom: the first of many that suits
        rnd = random.Random(1)
        for _ in range(4000):
            m = [rnd.gauss(0, 1) for _ in range(3)]
            def cls(x):
                r = X[x] - X[v]; c = float(np.dot(m, r)); q = c * c / np.dot(m, m) / np.dot(r, r); return 0 if q < float(n_("m1")) else 1 if c > 0 else 2
            if all(cls(x) == k for x, k in w.items()): way[v] = tuple(round(1000 * c) for c in m); break
    first = {}
    for v, k in enumerate(W.G.piece): first.setdefault(k, v)
    return Drawing(W.G.Z, [[round(width * c) for c in p] for p in X], width, {first[k]: q for k, q in W.charge.items() if q}, W.spin, way)


def draw(t, tries=12):
    """from the string alone a drawing in whole numbers with the same string"""
    return found(unspelled(t), t, tries)


def found(W, t, tries=12):
    """a drawing in whole numbers that has these words and this string"""
    for s in range(tries):
        try:
            X = relax(W, first_places(W, s), s, 4000 if W.how else 1000 if len(W.G.Z) > 100 else 2500)
            for again in range(3):                                   # the turns that came out otherwise are asked for harder, from where it stands
                D = whole(W, X)
                if string(D) == t: return D
                wrong = {(a, b): sort for _, sort, a, b, A, B in W.G.turns if (a, b) in W.turn and turn_word(D.X, sort, a, b, A, B) != W.turn[a, b]}
                if not wrong or again == 2: break
                for (a, b), sort in wrong.items(): X = half_round(W.G, X, a, b) if sort == "c" else X
                X = relax(W, X, 0, 1500, wrong)
        except (OnWall, NotImplementedError): pass
    raise NotImplementedError("no drawing found in %d tries" % tries)


def half_round(G, X, a, b):
    """what hangs on b turned half round the join a-b, unless a ring holds it: no push takes a flat stiff join to its other side"""
    side = sorted(part(G, b, {frozenset((a, b))}, ())[0])
    if a in side: return X
    Y = np.array(X, float); u = Y[b] - Y[a]; u /= np.linalg.norm(u); r = Y[side] - Y[b]; Y[side] = Y[b] + 2 * np.outer(r @ u, u) - r; return Y


def first_places(W, seed):
    """where to begin: thrown at random; or grown from atom to atom if it is large; or, for what hangs on sticks that never
    meet, the ring laid flat with the chain led through it, and linked loops as the book has them"""
    G = W.G; n = len(G.Z); rnd = random.Random(seed)
    shells = [k for k in range(G.pieces) if sum(c and G.piece[r[0]] == k for r, c in closed_rings(G)) > 8]
    if not W.thread and not W.how and not shells: return grown(W, rnd) if n > 60 and not closed_rings(G) else None
    X = {}
    for r, p, q in W.thread:
        m = len(r); R = sum(float(reach(G.Z[v])) for v in r) / 100 * 2 / m / 2 / math.sin(math.pi / m) * 1.02; side = max(1, R / 2.8)
        if p in r: p, q, up = q, p, -1                               # q is the ring's own atom; p the wide end
        else: up = 1
        if q in r:
            i = r.index(q); r = r[i:] + r[:i]; go = way_to(G, q, p, set(r))
            bow = [(1.25, .6), (1, 1.35)] if seed % 2 == 0 else [(1.3, -.35), (1.85, 0), (1.75, .8), (1.1, 1.5)]      # leaves upwards, or downwards
            bow = [(R * x, 0., R * z) for x, z in [(1, 0), *bow, (.3, 1.65), (0, 1.2), (0, -9)]]; i, s = 0, 0.0
            for v in go:                                             # out from the ring, over it and down through its middle
                while s > math.dist(bow[i], bow[i + 1]): s -= math.dist(bow[i], bow[i + 1]); i += 1
                f = s / math.dist(bow[i], bow[i + 1]); X[v] = tuple((1 - f) * a + f * b for a, b in zip(bow[i], bow[i + 1])); s += 2.75
            X = {v: (x, y, up * z) for v, (x, y, z) in X.items()}
        else:
            go = way_to(G, p, q, set()); c = (len(go) - 1) / 2
            for k, v in enumerate(go): X[v] = (0., 0., (k - c) * 2.75)
        for k, v in enumerate(r): X[v] = (R * math.cos(2 * math.pi * k / m), R * math.sin(2 * math.pi * k / m), .7 * (-1) ** k if m < 10 else 0.)
    for k in shells:                                                 # a shell's three slowest ways to swing are its three ways in space
        q = [v for v in range(n) if G.piece[v] == k]; M = np.array([[float(len(G.S[a])) if a == b else -float(b in G.S[a]) for b in q] for a in q])
        P = np.linalg.eigh(M)[1][:, 1:4]; P /= np.linalg.norm(P, axis=1)[:, None]; l = np.mean([np.linalg.norm(P[q.index(a)] - P[q.index(b)]) for a, b in G.strong if a in q and b in q])
        own = next((f for f in W.shell if f[0][0] in q), None)
        if own and not outward({v: tuple(int(1e6 * c) for c in p) for v, p in zip(q, P)}, own): P[:, 0] *= -1
        for v, p in zip(q, P): X[v] = tuple(float(c) * 2.75 / l + (40. * k if j == 0 else 0) for j, c in enumerate(p))
        for g, c in W.inside:
            for v in range(n):
                if c == k and G.piece[v] == g: X[v] = (40. * k + rnd.gauss(0, .3), rnd.gauss(0, .3), rnd.gauss(0, .3))
    L = books(); shift = 0
    for bk, kinds in W.how:
        scale = max(3.4, min(6.5, min(1.2 * sum(float(reach(G.Z[v])) for v in W.rings[k]) / 50 / len(L.units(L.walk(bk, l))) for l, k in enumerate(kinds))))
        for l, k in enumerate(kinds):
            P = L.units(L.walk(bk, l)); r = W.rings[k]; m = len(r); g = scale
            for i, v in enumerate(r):
                s = i * len(P) / m; j = int(s); f = s - j; a, b = P[j], P[(j + 1) % len(P)]
                X[v] = tuple(g * ((1 - f) * x + f * y) + (shift if c == 0 else 0) for c, (x, y) in enumerate(zip(a, b)))
        shift += 20 * len(bk) + 20
    todo = sorted(X)
    for v in todo:
        for x in sorted(G.S[v]):
            if x not in X:
                d = [rnd.gauss(0, 1) for _ in range(3)]; c = [sum(X[u][j] for u in G.S[v] if u in X) for j in range(3)]; k = sum(u in X for u in G.S[v])
                d = [.4 * a + (X[v][j] - c[j] / max(k, 1)) for j, a in enumerate(d)]; l = math.sqrt(sum(a * a for a in d)) + 1e-9; b = float(reach(G.Z[v]) + reach(G.Z[x])) / 100
                X[x] = tuple(X[v][j] + b * d[j] / l for j in range(3)); todo.append(x)
    far = max([abs(c) for p in X.values() for c in p] + [0]) + 15
    for v in range(n):
        if v not in X:
            k = G.piece[v]; c = (far * (1 + k), 0., 0.); X[v] = tuple(a + rnd.gauss(0, 3) for a in c)
    return [X[v] for v in range(n)]


def way_to(G, p, q, shun):
    come, todo = {p: None}, [p]
    for u in todo:
        for w in sorted(G.S[u]):
            if w not in come and (w == q or w not in shun): come[w] = u; todo.append(w)
    r = [q]
    while come[r[-1]] is not None: r.append(come[r[-1]])
    return r[::-1]


def grown(W, rnd):
    """a tree of joins from its middle outwards: each new set of arms is turned as the words ask, and clear of the rest"""
    G = W.G; turn = {frozenset((t[2], t[3])): t for t in G.turns}; out = [None] * len(G.Z); off = 0.
    for k in range(G.pieces):
        mine = [v for v in range(len(G.Z)) if G.piece[v] == k]; root = max(mine, key=lambda v: (len(G.S[v]), -v)); X = {root: (off, 0., 0.)}
        todo = [(None, root)]
        for p, v in todo:
            arms = sorted(G.S[v] - ({p} if p is not None else set()))
            if not arms: continue
            if p is None: axis, rest = arms[0], arms[1:]; X[axis] = (off, 0., float(reach(G.Z[v]) + reach(G.Z[axis])) / 100); f = frame(W, v, axis, rest, 1); e = (0., 0., 1.)
            else: rest = arms; f = frame(W, v, p, rest, 1); d = sub(X[p], X[v]); l = math.sqrt(dot(d, d)); e = tuple(c / l for c in d)
            a = (1., 0., 0.) if abs(e[0]) < .8 else (0., 1., 0.); u = cross(e, a); l = math.sqrt(dot(u, u)); u = tuple(c / l for c in u); w = cross(e, u); best = None
            for s in range(36):
                th = math.radians(10 * s + 1.3); Y = {}
                for x, (t, z) in f.items():
                    d = float(reach(G.Z[v]) + reach(G.Z[x])) / 100
                    Y[x] = tuple(X[v][j] + d * (math.sin(z) * (math.cos(t + th) * u[j] + math.sin(t + th) * w[j]) + math.cos(z) * e[j]) for j in range(3))
                t = turn.get(frozenset((p, v))); fit = 1
                if t and (t[2], t[3]) in W.turn:
                    try: fit = turn_word({x: tuple(round(1e6 * c) for c in q) for x, q in {**X, **Y}.items()}, *t[1:]) == W.turn[t[2], t[3]] or 0
                    except OnWall: fit = 0
                    if fit: fit += mid_run(W, t, X, Y, v, e)
                m = min([math.dist(q, c) for x, q in X.items() if x not in (p, v) for c in Y.values()] + [8.0]) + rnd.uniform(0, .8)
                if best is None or (fit, m) > best[0]: best = (fit, m), Y
            X.update(best[1]); todo += [(v, x) for x in arms]
        for v in mine: out[v] = X[v]
        off += 40.
    return out


def mid_run(W, t, X, Y, v, e):
    """does the word still hold with the new arms turned 25 degrees either way"""
    n = 0
    for s in (-25, 25):
        c, k = math.cos(math.radians(s)), math.sin(math.radians(s)); Q = {}
        for x, q in Y.items():
            r = sub(q, X[v]); z = dot(r, e); g = cross(e, r); Q[x] = tuple(X[v][j] + r[j] * c + g[j] * k + e[j] * z * (1 - c) for j in range(3))
        try: n += turn_word({x: tuple(round(1e6 * a) for a in q) for x, q in {**X, **Q}.items()}, *t[1:]) == W.turn[t[2], t[3]]
        except OnWall: pass
    return n


# ------------------------------------------------------------------ things to try it on
A0 = 52.9177                                                         # our own atom width, in pm (recalled): only to put lengths in


def at(names, P, **k):
    """a drawing from places in hundredths of a nanometre's tenth (angstrom)"""
    return Drawing([NUM[x] for x in names.split()], [[round(1e5 * c / A0) for c in p] for p in P], **k)


def line(t):
    """atoms and joins from the common line notation, with Cl, Br, S and =O; hydrogens filled in"""
    Z, S, left, back, last, k, open_ = [], [], [], [], None, 1, {}
    for m in re.finditer(r"Cl|Br|[CNOSFP]|[()=#]|\d", t):
        c = m.group()
        if c == "(": back.append(last)
        elif c == ")": last = back.pop()
        elif c in "=#": k = 2 if c == "=" else 3
        elif c.isdigit():
            if c in open_: a = open_.pop(c); S.append((a, last)); left[a] -= 1; left[last] -= 1
            else: open_[c] = last
        else:
            Z.append(NUM[c]); left.append({"C": 4, "N": 3, "O": 2, "S": 2, "P": 3}.get(c, 1))
            if last is not None: S.append((last, len(Z) - 1)); left[last] -= k; left[-1] -= k
            last, k = len(Z) - 1, 1
    for i in range(len(Z)):
        for _ in range(max(0, left[i])): S.append((i, len(Z))); Z.append(1)
    return Z, S


@functools.lru_cache(None)
def made(t, seed=0, charge=0):
    """a drawing of a molecule told by its joins, in lies thrown by seed; its words are then read off it like any other's"""
    Z, S = line(t); W = settled(Z, S, seed=seed, charge={0: charge} if charge else None)
    return found(W, least(W))


mirror = lambda D: D.moved(lambda p: (p[0], p[1], -p[2]), lambda m: (-m[0], -m[1], m[2]))     # a magnet's way is a turning sense


def spun(D, rnd):
    """seen from any side: three turns with whole-number sides (3-4-5, 5-12-13, 8-15-17), the unit made finer to match"""
    def t(D, ax, a, b, c):
        i, j = [k for k in range(3) if k != ax]

        def f(p):
            q = [c * x for x in p]; q[i], q[j] = a * p[i] - b * p[j], b * p[i] + a * p[j]; return tuple(q)
        E = D.moved(f); E.width = D.width * c; return E
    for ax in rnd.sample(range(3), 3): D = t(D, ax, *rnd.choice([(3, 4, 5), (4, -3, 5), (-5, 12, 13), (12, 5, 13), (8, 15, 17), (-15, -8, 17)]))
    return D


def shaken(D, rnd, by=.03):
    """each atom a little off its place, by up to `by` of the atom width each way"""
    k = int(by * D.width); return Drawing(D.Z, [tuple(c + rnd.randint(-k, k) for c in p) for p in D.X], D.width, D.charge, D.spin, D.way)


def about(D, a, b, deg, G=None):
    """all that hangs on b turned about the join a-b"""
    G = G or joins(D)[0]; move, _ = part(G, b, {frozenset((a, b))}, set()); A = np.array(D.X[a], float); e = np.array(D.X[b], float) - A; e /= np.linalg.norm(e)
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); X = list(D.X)
    for v in move: r = np.array(D.X[v], float) - A; X[v] = tuple(int(round(x)) for x in A + r * c + np.cross(e, r) * s + e * (e @ r) * (1 - c))
    return Drawing(D.Z, X, D.width, D.charge, D.spin, D.way)


T4 = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
out_ = lambda v, l: tuple(l * c / math.sqrt(dot(v, v)) for c in v)


def halo(): return at("C F Cl Br H", [(0, 0, 0)] + [out_(v, l) for v, l in zip(T4, (1.35, 1.77, 1.94, 1.09))])


def iron(names): return at("Fe " + names, [(0, 0, 0)] + [out_(v, 1.98 if n == "F" else 2.3) for n, v in zip(names.split(), [(1, .02, .01), (-1, .01, .03), (.02, 1, -.01), (.01, -1, .02), (.03, .01, 1), (-.01, .02, -1)])])


def platinum(names): return at("Pt " + names, [(0, 0, 0)] + [out_(v, {"F": 1.9, "Cl": 2.3, "Br": 2.45}[n]) for n, v in zip(names.split(), ((1, .02, .03), (-1, .01, -.02), (.01, 1, .02), (.02, -1, .01)))])


def bar(way, second=None):
    """two cubes of iron side by side, one corner of nickel; the way of the atoms in the middle of each"""
    c = [(x, y, z) for x in range(3) for y in range(2) for z in range(2)]; P = [tuple(2.87 * (v + .01 * ((i * 7 + k * 3) % 5)) for k, v in enumerate(p)) for i, p in enumerate(c)]
    P += [(1.43, 1.44, 1.42), (4.31, 1.43, 1.44)]
    return at("Ni " + "Fe " * 13, P, way={12: way, 13: second or way})


def water(o, h1, h2): return [o, h1, h2]


def drop(taken, names="O O F Cl"):
    """a water in the middle that leans on F and Cl, with hydrogens of other waters taken at the places given"""
    P = [(0, 0, 0), (.79, .56, 0), (-.79, .56, 0), out_((.79, .56, .01), 2.8), out_((-.79, .56, .02), 3.1)]; Z = "O H H F Cl"
    for k, v in enumerate(taken):
        o = out_(v, 2.85); h = out_(v, 1.87); w = cross(v, (.3, .5, .9)); w = out_(w, .93); P += [o, h, tuple(a + b + c * .3 for a, b, c in zip(o, w, out_(v, .9)))]; Z += " O H H" if not k else " O H Cl"
    return at(Z, P, charge={3: -1, 4: -1})


def ball():
    """the shell of sixty carbons, and a place for a guest"""
    g = (1 + 5 ** .5) / 2; V = set()
    for p in ((0, 1, 3 * g), (1, 2 + g, 2 * g), (g, 2, 2 * g + 1)):
        for s in itertools.product((1, -1), repeat=3):
            q = [a * b for a, b in zip(p, s)]
            for r in range(3): V.add(tuple(round(c, 9) + 0. for c in q[r:] + q[:r]))
    return [tuple(1.43 / 2 * c for c in p) for p in sorted(V)]


def chair(up, down):
    """a ring of six in its chair, one atom with a chlorine upright (up) or outward (down) and the next with a bromine"""
    P, Z = [], []
    for k in range(6): a = math.pi / 3 * k; P.append((1.45 * math.cos(a), 1.45 * math.sin(a), .25 * (-1) ** k)); Z.append("C")
    for k in range(6):
        a = math.pi / 3 * k; s = (-1) ** k; x = (P[k][0], P[k][1], P[k][2] + s); e = (P[k][0] + .94 * math.cos(a), P[k][1] + .94 * math.sin(a), P[k][2] - s * .34)
        for p, n, l in ((x, "Cl" if (k, "x") in up else "Br" if (k, "x") in down else "H", 0), (e, "Cl" if (k, "e") in up else "Br" if (k, "e") in down else "H", 0)):
            d = sub(p, P[k]); L = {"H": 1.09, "Cl": 1.78, "Br": 1.95}[n]; P.append(tuple(a + b for a, b in zip(P[k], out_(d, L)))); Z.append(n)
    rnd = random.Random(1); return at(" ".join(Z), [tuple(c + rnd.uniform(-.02, .02) for c in p) for p in P])


@functools.lru_cache(None)
def threaded(kind):
    """a ring of nine carbons (on a bare rod twelve) and a stiff rod, with or without wide ends, on it or off it; or the ring with a tail"""
    if "off" in kind:                                                # laid beside it, as near as can be
        D = threaded({"off": "rod", "bare rod, off": "bare rod"}[kind]); G = joins(D)[0]; X, Z = np.array(D.X, float), np.array(D.Z); a, b = ((np.array(G.piece) == k) & (Z > 1) for k in (0, 1))
        s = next(s for s in range(4000, 40000, 100) if np.linalg.norm(X[a][:, None] - X[b][None] - [s, 0, 0], axis=-1).min() > 7300)
        return Drawing(D.Z, [add(p, (s, 0, 0)) if G.piece[v] else p for v, p in enumerate(D.X)])
    ph = "C%d=CC=CC=C%d"; end = "C(%s)(%s)%s" % tuple(ph % (k, k) for k in (2, 3, 4)); ring, rod = "C1" + "C" * (10 if kind in ("bare rod", "doubtful") else 7) + "C1", {True: (ph % (5, 5)) + "C(%s)(%s)C#CC#C%s" % (ph % (6, 6), ph % (7, 7), end), False: "C#CC#C", None: "CC(C)C#CC#CC(C)C"}
    if kind in ("noose", "tail"): Z, S = line("C1(CCCCCCCC#CC#C%s)" % end + "C" * 7 + "C1")
    else:
        Z, S = line(ring); Y, R = line(rod[None if kind == "doubtful" else not kind.startswith("bare")]); n = len(Z); S = S + [(a + n, b + n) for a, b in R]; Z = Z + Y
    for s in range(2, 14):
        W = settled(Z, S, seed=s); G = W.G; r = tuple(next(r for r, c in closed_rings(G) if not c))
        ends = [v for v in range(len(Z)) if Z[v] == 6 and len(G.S[v]) == 4 and sum(G.flat(x) for x in G.S[v]) == 3]
        if kind == "rod": W.thread = [(r, *ends)]
        elif kind == "noose": W.thread = [(r, 0, ends[0])]
        elif kind == "bare rod": W.thread = [(r, n, n + 3)]
        elif kind == "doubtful": W.thread = [(r, n + 1, n + 7)]
        if W.thread and kind != "noose": W.beside = {(0, 1)}
        for a, b in list(W.turn):                                    # a ring's turns can't be thrown one by one
            if a in r and b in r: del W.turn[a, b]
        try:
            X = relax(W, first_places(W, s), s, steps=2600)
            D = whole(W, X)
            if kind == "doubtful" and joins(D)[0].strong == G.strong: return D
            w = words_of(D)
            good = lambda w: w.G.strong == G.strong and not w.G.ties and not w.G.pressed and bool(w.thread) == (kind in ("rod", "noose"))
            if not good(w): continue
            if "rod" in kind or kind == "noose":  # its turns as they came, drawn well off their walls
                W.turn = w.turn; E = whole(W, relax(W, X, 0, 1500)); w = words_of(E); D = E if good(w) else D
            return D
        except (OnWall, NotImplementedError) as e: pass
    raise ValueError("no drawing of " + kind)


@functools.lru_cache(None)
def looped(n, word, strands):
    """rings of n sulphurs each, drawn along a closed plait and drawn tight"""
    L = books(); k = len(L.braid(word, strands)); S = [(j * n + i, j * n + (i + 1) % n) for j in range(k) for i in range(n)]
    for s in range(10):
        W = settled([16] * n * k, S, seed=s); W.turn = {}; W.rings = [tuple(range(j * n, j * n + n)) for j in range(k)]
        W.how = [(L.shrink(L.book_of(L.braid(word, strands)))[0], list(range(k)))]
        try:
            X = relax(W, first_places(W, s), s, 4000); W.turn = words_of(whole(W, X)).turn
            D = whole(W, relax(W, X, 0, 4000)); w = words_of(D)      # its turns as they came, drawn well off their walls
            if w.G.strong == W.G.strong and not w.G.pressed and len(unspelled(string(D)).how) == 1: return D
        except (OnWall, NotImplementedError): pass
    raise ValueError("no drawing of a plait")


def apart(D, k, by):
    """piece k carried off"""
    G = joins(D)[0]; return Drawing(D.Z, [add(p, by) if G.piece[v] == k else p for v, p in enumerate(D.X)], D.width, D.charge, D.spin, D.way)


def grown_(D, by):
    """the same thing at a place where the atom is `by` times as wide"""
    E = D.moved(lambda p: tuple(by * c for c in p)); E.width = by * D.width; return E


def hydrogen_moved(D, h, t):
    """hydrogen h carried over to the atom it leans on, as far from it as it was from its bearer"""
    G = joins(D)[0]; d = min(G.S[h]); v = sub(D.X[d], D.X[t]); l = math.dist(D.X[h], D.X[d]) / math.sqrt(dot(v, v)); X = list(D.X)
    X[h] = add(D.X[t], tuple(round(l * c) for c in v)); return Drawing(D.Z, X, D.width, D.charge, D.spin, D.way)


FAT = "CCCCCCCCC=CCCCCCCCC(=O)OCC(OC(=O)CCCCCCCC=CCCCCCCCC)COC(=O)CCCCCCCC=CCCCCCCCC"            # recalled
METH = "CS(=O)CCC(N)C(=O)O"                                          # methionine with an oxygen on its sulphur (recalled)
V = {}                                                               # figures that the page prints


# ------------------------------------------------------------------ checks
def alike(D, rnd, k=3, by=.02):
    """one string however it is told, seen and shaken; and a stretch of the very place's atom width"""
    s = string(D); ok = True
    for i in range(k):
        p = list(range(len(D.Z))); rnd.shuffle(p); ok &= string(shaken(spun(D.told(p), rnd), rnd, by)) == s
    return ok


# measured lengths in pm (recalled; Na-O READ): two elements, length, joined or not
KNOWN = [("C C", 154, 1), ("C C", 120, 1), ("C C", 250, 0), ("C C", 215, 0), ("C H", 109, 1), ("C H", 215, 0), ("C N", 147, 1), ("C N", 240, 0), ("C O", 143, 1),
         ("C O", 120, 1), ("C O", 235, 0), ("O H", 96, 1), ("N H", 101, 1), ("H H", 74, 1), ("H H", 151, 0), ("H H", 178, 0), ("P O", 161, 1), ("P O", 148, 1),
         ("O O", 250, 0), ("O O", 148, 1), ("O O", 220, 0), ("S S", 205, 1), ("S S", 330, 0), ("S C", 181, 1), ("S C", 270, 0), ("S H", 134, 1), ("N N", 145, 1),
         ("N N", 220, 0), ("Fe N", 200, 1), ("Fe N", 221, 1), ("Fe S", 230, 1), ("Zn N", 205, 1), ("Zn S", 235, 1), ("Ca O", 240, 1), ("Ca O", 280, 1), ("Ca P", 310, 0),
         ("Mg O", 207, 1), ("Mg O", 420, 0), ("Na O", 235, 1), ("Na O", 450, 0), ("K O", 280, 1), ("K O", 450, 0), ("I C", 210, 1), ("Se C", 195, 1), ("Fe Fe", 248, 1),
         ("Fe Fe", 287, 1), ("Fe Fe", 406, 0), ("Cu Cu", 256, 1), ("Cu Cu", 361, 0), ("Na Na", 372, 1), ("Na Na", 429, 0), ("Cl Na", 282, 1), ("F C", 135, 1), ("Br C", 194, 1), ("I I", 292, 1), ("I I", 368, 0), ("Br Br", 340, 0)]


def t01():
    """the table: one line for each wall, whole numbers and shares; every element from 1 to 150 has its two numbers; known
    lengths fall on the right side of w1, w2, w3, and none nearer than 5 in 100 to it"""
    T = table(); nums = [F(r["number"].split()[0]) for r in T.values() if r["number"][0] in "+-0123456789" and r["number"] != "-"]; least_, where = 9, None
    good = all(reach(z) > 0 < breadth(z) for z in range(1, 151)) and all(F(r["number"]).denominator == 1 for k, r in T.items() if k[:2] in ("r.", "b."))
    good &= all(r["label"].split(",")[0].strip() in ("READ", "recalled", "ours") for r in T.values())
    for e, L, j in KNOWN:
        a, b = (NUM[x] for x in e.split()); k = "H" if 1 in (a, b) else None if IONS(a) != IONS(b) and not (TAKES(a) or TAKES(b)) else "ion" if (IONS(a) and TAKES(b)) or (IONS(b) and TAKES(a)) else "join"
        if k is None: good &= not j; continue                        # a big ion is tied to takers only
        q = L / (float(wall(a, b, k)) ** .5 * A0 / 100)
        if 1 in (a, b) and not j: q *= float(n_("w2"))                # a hydrogen has its bearer: who is farther in shares isn't joined
        if on("narrow"): q *= 1.3
        good &= (q < 1) == bool(j)
        if abs(q - 1) < least_: least_, where = abs(q - 1), (e, L)
    V["margin"] = least_, where; V["lines"] = len(T)
    return good and least_ > .05, "%d lines, %d numbers; nearest known length %s at %.0f in 100 from its wall" % (len(T), len(nums), where, 100 * least_)


def t02():
    """the same body where the electron weighs half or a third: every length twice or three times as long in metres, and one
    string; a table in metres shuts it out"""
    D = [halo(), made("CC(N)C(=O)O"), drop([(.1, -.6, .9), (-.2, -.6, -.9)]), iron("F F F Cl Cl Cl")]
    return all(string(grown_(d, k)) == string(d) for d in D for k in (2, 3)), "%d things at 2 and 3 times the width" % len(D)


def t03():
    """hands: a thing and its mirror image; at a ring of three and of four; a thing that is its own mirror image has one string"""
    rnd = random.Random(3); three, four = made("C1C(F)C1Cl", 1), made("C1CC(F)C1Cl", 1)
    two = [halo(), made("CC(N)C(=O)O"), three, four]; one = [made("CC(=O)O"), made("C1CC1"), platinum("F F Cl Cl")]
    good = all(string(mirror(d)) != string(d) for d in two) and all(string(mirror(d)) == string(d) for d in one) and all(alike(d, rnd) for d in two + one)
    spread = min(math.dist(out_(sub(three.X[x], three.X[0]), 1), out_(sub(three.X[y], three.X[0]), 1)) for x, y in itertools.combinations(sorted(joins(three)[0].S[0]), 2))
    return good and spread < 1.42, "ends at the ring of three %.2f arms apart: 1.42 would have shut it out" % spread


def t04():
    """hands by element: sulphur's in a spoilt methionine; nitrogen's where it is surely a pyramid, and not in an amide, out of whose flat its
    hydrogen is pushed to either side; iron with six arms, platinum with four"""
    d = made(METH, 2); G = joins(d)[0]; s = next(v for v, z in enumerate(d.Z) if z == 16); x = [u for u in G.S[s]]
    o = next(u for u in x if d.Z[u] == 8); n = np.cross(*[np.array(sub(d.X[u], d.X[s]), float) for u in x if u != o]); n /= np.linalg.norm(n); r = np.array(sub(d.X[o], d.X[s]), float)
    X = list(d.X); X[o] = add(d.X[s], tuple(int(round(c)) for c in r - 2 * n * (n @ r))); e = Drawing(d.Z, X)      # the oxygen put on the other side
    amine = at("N F C H H H H", AMINE)
    forms = {string(d), string(e), string(mirror(d)), string(mirror(e))}; lone = at("S O F Cl", [(0, 0, 0), (1.2, .1, .6), (-.7, 1.2, .6), (-.9, -1.6, .8)])
    am = made("CC(=O)NC"); g = joins(am)[0]; v = am.Z.index(7); h = next(x for x in g.S[v] if am.Z[x] == 1); up = np.cross(*[np.array(sub(am.X[x], am.X[v]), float) for x in g.S[v] if x != h]); up *= 500 / np.linalg.norm(up)
    push = {string(Drawing(am.Z, [add(x, tuple(int(k * c) for c in up)) if i == h else x for i, x in enumerate(am.X)])) for k in (-1, 0, 1)}
    six = [iron("F F F Cl Cl Cl"), iron("F Cl F Cl F Cl"), iron("F Cl F Br Cl Br"), mirror(iron("F Cl F Br Cl Br"))]; rnd = random.Random(4)
    flat = [platinum("F F Cl Cl"), platinum("F Cl F Cl"), platinum("F Br F Br")]
    return len(forms) == 4 and string(lone) != string(mirror(lone)) and string(amine) != string(mirror(amine)) and len(push) == 1 and len({string(x) for x in six + flat}) == 7 and all(alike(x, rnd, 2) for x in six + flat + [d]), \
        "spoilt methionine %d strings; iron F3Cl3 2, F2Cl2Br2 a pair; platinum 3" % len(forms)


def t05():
    """the two sides of a stiff join, got by turning one end half round; allene's twist"""
    a = made("CC=CC"); b = about(a, 1, 2, 180); al = at("C C C Cl H Br H", [(0, 0, 0), (1.31, .01, 0), (2.62, 0, .02), (-.9, 1.5, .03), (-.55, -.93, .02), (3.6, .04, 1.65), (3.15, .01, -.94)])
    p = made("CC(=O)NC"); q = about(p, 1, 3, 180); rnd = random.Random(5)
    return string(a) != string(b) and string(about(b, 1, 2, 180)) == string(a) and string(al) != string(mirror(al)) and string(p) != string(q) and \
        all(alike(x, rnd) for x in (a, b, al, p)), "butene, an amide, dichloroallene's like"


def angle(X, a, b, c, d):
    """the turn a-b-c-d in degrees, as proteins' two angles are told"""
    p, q, r = (np.array(sub(X[y], X[x]), float) for x, y in ((a, b), (b, c), (c, d))); m, n = np.cross(p, q), np.cross(q, r)
    return math.degrees(math.atan2(np.cross(m, n) @ q / np.linalg.norm(q), m @ n)) % 360


def protein_walls(d):
    """turn each of the two joins once round by 3 degrees at a time: at which angles does its word change?  For a left-handed unit"""
    G = joins(d)[0]; f, s = (next(t for t in G.turns if t[0] == k) for k in ("t4", "t5")); n, ca, co, cb, before = f[2], f[3], s[2], s[5][0], f[4][0]
    after = next(x for x in G.S[co] if d.Z[x] == 7); h = next(x for x in G.S[ca] if d.Z[x] == 1); v = lambda x: sub(d.X[x], d.X[ca]); out = []
    if dot(v(h), cross(v(co), v(cb))) > 0: return None               # seen from H, CO, side and N go round like a clock in ours
    for t, four in ((f, (before, n, ca, co)), (s, (n, ca, co, after))):
        last, w = None, []
        for k in range(0, 361, 3):
            X = about(d, t[2], t[3], k, G).X
            try: x = turn_word(X, *t[1:])
            except OnWall: continue
            if last is not None and x != last: w.append(angle(X, *four))
            last = x
        out.append(sorted(w))
    return out


def t06():
    """loose joins: butane's three lies; a sulphur bridge's two; a protein's two angles; chairs; a ring on a chain has none of
    its own; a methyl's third turn is no turn"""
    b = made("CCCC"); lies = [about(b, 1, 2, k * 120) for k in range(3)]; s = made("CSSC"); d = made("CC(=O)NC(C)C(=O)NC", 1); G = joins(d)[0]; rnd = random.Random(6)
    def turned(name, by):                                            # the word at that one join as the far end goes round
        t = next(t for t in G.turns if t[0] == name); out = set()
        for k in by:
            w = turn_word(about(d, t[2], t[3], k, G).X, *t[1:]); out.add(w if isinstance(w, dict) is False and w[0] == min(w) else w[w.index(min(w)):] + w[:w.index(min(w))] if isinstance(w, tuple) else tuple(sorted(w.items())))
        return len(out)
    phi, psi = turned("t4", range(0, 360, 15)), turned("t5", range(0, 360, 15)); falls = protein_walls(made("CC(=O)NC(C)C(=O)NC", 10))
    c1, c2 = chair({(0, "x")}, {(1, "x")}), chair({(0, "e")}, {(1, "e")}); tol = made("CC1=CC=CC=C1")
    near = lambda got, want: len(got) == len(want) and all(min(abs(g - w - c) for g in got for c in (0, 360, -360)) < 10 for w in want)
    V["lies"] = len({string(x) for x in lies}), len({string(s), string(mirror(s))}), phi, psi
    return V["lies"] == (3, 2, 2, 2) and falls and near(falls[0], (0, 120)) and near(falls[1], (60, 240)) and string(c1) != string(c2) and string(about(tol, 1, 0, 30)) == string(tol) and string(about(b, 1, 0, 120)) == string(b) and \
        all(alike(x, rnd) for x in lies + [s, d, c1, c2]), "lies of butane, S-S, first and second angle: %s; walls at %s" % (V["lies"], [[round(x) for x in f] for f in falls])


def t07():
    """a whole fat, 167 atoms: one carbon chain turned a third at one join gives another string; its joins by line of the table"""
    d = made(FAT, 0); G = joins(d)[0]; n = Counter(t[0] for t in G.turns); ch3 = sum(t[0] == "t8" and any(sum(d.Z[x] == 1 for x in G.S[v]) == 3 for v in t[2:4]) for t in G.turns)
    other = [string(about(d, 3, 4, k, G)) for k in (120, 240)]; s = string(d); est = sum(t[0] == "t8" and 8 in (d.Z[t[2]], d.Z[t[3]]) for t in G.turns); V["fat"] = (n["t8"] - ch3 - est, est, n["t7"], n["t2"], len(s), sum(d.Z[a] == d.Z[b] == 6 for a, b in G.strong), sum(d.Z[a] == 1 for a in range(len(d.Z))))
    return len({s, *other}) == 3 and V["fat"][:4] == (38, 3, 9, 6) and alike(d, random.Random(7), 2), "three lies each %d, at an ester's oxygen %d, beside a stiff join %d, stiff %d; %d bits; C-C %d, H %d" % V["fat"]


def t08():
    """ties: a water that leans on a water, and HO- beside H3O+, which the record's program reads alike; which side of a water
    one taken hydrogen lies on isn't told, two taken have a hand; a side group with and without its charge; pressed; beside"""
    two = at("O H H O H H", [(0, 0, 0), (.95, .05, 0), (-.3, .9, .02), (2.8, 0, 0), (3.2, .6, .6), (3.2, .5, -.7)], charge={0: 0}); split = hydrogen_moved(two, 1, 3)
    split.charge = {0: -1, 3: 1}; one, same = drop([(.1, -.6, .9)]), drop([(.1, -.6, -.9)]); q = drop([(.1, -.6, .9), (-.2, -.6, -.9)]); rnd = random.Random(8)
    acid = made("CC(=O)O"); G = joins(acid)[0]; h = next(v for v, z in enumerate(acid.Z) if z == 1 and any(acid.Z[x] == 8 for x in G.S[v])); keep = [v for v in range(len(acid.Z)) if v != h]
    bare = lambda c: Drawing([acid.Z[v] for v in keep], [acid.X[v] for v in keep], charge={0: c}); ne = lambda r: at("Ne Ne", [(0, 0, 0), (r, .1, .2)]); me = made("C")
    near = lambda r: me.plus(me, (int(r * 1e5 / A0), 70, 90)); lists = {string(x) for x in (acid, bare(-1), bare(0))}
    good = string(two) != string(split) and string(one) == string(same) and string(q) != string(mirror(q)) and len(lists) == 3
    return good and string(ne(2.)) != string(ne(3.2)) and string(near(3.9)) != string(near(6.)) and all(alike(x, rnd) for x in (two, split, q, bare(-1), near(3.9))), \
        "water and its split pair apart; acid, acetate, the same without its charge: %d strings" % len(lists)


def t09():
    """magnets: a bar with one corner marked, north towards it or away; its two halves alike or against each other"""
    w, v = (1000, 13, 7), (-1000, -13, -7); rnd = random.Random(9); D = [bar(w), bar(v), bar(w, v), bar(v, w)]
    plain = bar(w); plain.Z[0] = 26; turned = bar(v); turned.Z[0] = 26                # unmarked, and turned as a whole: one thing
    spin = iron("F F F Cl Cl Cl"); more = Drawing(spin.Z, spin.X, spin=({0: 4})); less_ = Drawing(spin.Z, spin.X, spin=({0: 5}))
    return len({string(x) for x in D}) == 4 and string(plain) == string(turned) and string(more) != string(less_) and all(alike(x, rnd, 2, .01) for x in D), "4 strings for 4 bars"


def forked(up, k=14, arm=9):
    """a ring of k carbons, `up` along a rod that forks at both ends, the arms of each fork side by side: wide to look at, and yet free"""
    rnd = random.Random(2); w = lambda: rnd.uniform(-.03, .03); rod = [(w(), w(), 1.42 * (i - 4)) for i in range(9)]; P = list(rod)
    for s in (1, -1): P += [(a * 1.35 + w(), w(), s * (6.2 + 1.42 * j) + w()) for a in (1, -1) for j in range(arm)]
    R = .95 / math.sin(math.pi / k); P += [(R * math.cos(2 * math.pi * i / k) + w(), R * math.sin(2 * math.pi * i / k) + w(), up + w()) for i in range(k)]
    return at("C " * len(P), P)


def t10():
    """held by width: a ring on a stoppered rod and beside it; without stoppers one string; a noose and the same tail drawn
    out; where the ends are neither surely wide nor surely free it stops aloud"""
    rod, off, bare, loose, noose, tail, odd_ = (threaded(k) for k in ("rod", "off", "bare rod", "bare rod, off", "noose", "tail", "doubtful")); rnd = random.Random(10)
    w = [words_of(x) for x in (rod, off)]; aloud = False; fork = [string(forked(z)) for z in (0., 19.6)]
    try: string(odd_)
    except NotImplementedError: aloud = True
    return string(rod) != string(off) and {*w[0].beside} == {*w[1].beside} and string(bare) == string(loose) and len(words_of(noose).thread) == 1 and not words_of(tail).thread and \
        aloud and fork[0] == fork[1] and all(alike(x, rnd, 1, .05) for x in (rod, bare, noose)), "ring of 9, ends of three flat rings; noose of %d atoms; ends of C(CH3)2H: aloud; a fork whose arms lie side by side: free, one string" % len(noose.Z)


def t15():
    """a guest in a shell of sixty carbons, and the same guest beside it"""
    B = ball(); inn, out = at("C " * 60 + "He", B + [(.1, .2, .05)]), at("C " * 60 + "He", B + [(7., .2, .05)])
    return string(inn) != string(out) and words_of(inn).inside == {(1, 0)} and alike(inn, random.Random(15), 2, .005), "%d and %d bits" % (len(string(inn)), len(string(out)))


def t11():
    """links and knots, by links_998's books: two rings linked and apart; a knot of three and its mirror image; what isn't
    written stops aloud: two big loops in one piece, two rings of waters linked, a knot that one tie closes"""
    h = looped(12, (1, 1), 2); k = looped(40, (1, 1, 1), 2); rnd = random.Random(11); far = apart(h, 1, (90000, 0, 0)); aloud = 0
    for x in (made_two_loops(), wet_rings(0.0), tied_ring(True)):
        try: string(x)
        except NotImplementedError: aloud += 1
    string(tied_ring(False)); string(wet_rings(9.0))                                           # the same two rings of waters side by side are no trouble
    return string(h) != string(far) and string(k) != string(mirror(k)) and aloud == 3 and all(alike(x, rnd, 2, .01) for x in (h, far, k)), "linked %d bits, apart %d, knot %d" % (len(string(h)), len(string(far)), len(string(k)))


def made_two_loops():
    """two rings of twelve sulphurs with a carbon in common"""
    r = 4.0; f = lambda i: (r - r * math.cos(2 * math.pi * i / 12), r * math.sin(2 * math.pi * i / 12), .3 * (-1) ** i)
    P = [(0, 0, 0)] + [f(i) for i in range(1, 12)] + [(-x, z + .1, y) for x, y, z in map(f, range(1, 12))]
    return at("C " + "S " * 22, P)


def wet_rings(off):
    """two rings of six waters, each leaning on the next; the second stands upright in the first, or `off` to the side"""
    P = []
    for j in (0, 1):
        for k in range(6):
            a, b = math.pi / 3 * k, math.pi / 3 * (k + 1); o = (2.85 * math.cos(a), 2.85 * math.sin(a), .1 * (-1) ** k); n = (2.85 * math.cos(b), 2.85 * math.sin(b), -.1 * (-1) ** k)
            for p in (o, add(o, out_(sub(n, o), .96)), add(o, out_((math.cos(a), math.sin(a), 1.2), .96))): P.append(p if not j else (p[0] + 2.9 + off, p[2] + .05, p[1] + .03))
    return at("O H H " * 12, P)


def tied_ring(knot, n=96):
    """a chain of n carbons with O at both ends, one of which leans on the other: a ring that one tie closes, knotted or not"""
    f = (lambda a: (math.sin(a) + 2 * math.sin(2 * a), math.cos(a) - 2 * math.cos(2 * a), 1.3 * math.sin(3 * a))) if knot else (lambda a: (3 * math.sin(a), 3 * math.cos(a), .3 * math.sin(3 * a)))
    a = np.linspace(0, 2 * math.pi, 20001); C = np.array([f(x) for x in a]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; step = [.97, 1.85] + [1.43] * (n + 1)
    C *= sum(step) / l[-1]; l *= sum(step) / l[-1]; s = np.r_[0, np.cumsum(step)][:-1]
    return at("O H O " + "C " * n, [tuple(float(np.interp(x, l, C[:, j])) for j in range(3)) for x in s])


def t12():
    """back: from the string alone a drawing in whole numbers, and from that the same string"""
    D = [halo(), made("CC(N)C(=O)O"), mirror(made("CC(N)C(=O)O")), made("C1C(F)C1Cl", 1), made("C1CC(F)C1Cl", 1), made(METH, 2), iron("F Cl F Br Cl Br"), platinum("F Cl F Cl"), about(made("CC=CC"), 1, 2, 180),
         made("CC(=O)NC(C)C(=O)NC", 1), chair({(0, "x")}, {(1, "x")}), drop([(.1, -.6, .9), (-.2, -.6, -.9)]), bar((1000, 13, 7), (-1000, -13, -7)), at("C " * 60 + "He", ball() + [(.1, .2, .05)]),
         made(PAIR), made(SCREW), made("CC1CN1Cl", 1), shelled(((0, "B"), (7, "N"), (23, "B"))), iron5(.38), threaded("rod"), threaded("noose"), looped(12, (1, 1), 2), looped(40, (1, 1, 1), 2), made(FAT, 0)]
    n = 0
    for d in D:
        s = string(d)
        if on("bad_back"): s = s[:-1] + str(1 - int(s[-1]))
        n += string(draw(s)) == string(d)
        if on("bad_back"): break
    return n == len(D), "%d of %d" % (n, len(D))
def t16():
    """nothing is refused: 150 heaps of atoms of any kind, thrown down at random, each has a string, the same however it is told
    and seen, and its words come back from it"""
    rnd = random.Random(5); n = 0; kinds = set()
    for _ in range(150):
        k = rnd.randint(4, 12); Z = [rnd.choice([1, 1, 6, 6, 7, 8, 8, 15, 16, 11, 17, 26, 20, rnd.randint(1, 118)]) for _ in range(k)]; kinds |= {*Z}
        D = Drawing(Z, [[rnd.randint(-5500, 5500) for _ in range(3)] for _ in range(k)]); p = list(range(k)); rnd.shuffle(p); s = string(D)
        if on("mirrored"): D = mirror(D)
        n += string(spun(D.told(p), rnd)) == s == least(unspelled(s))
    return n == 150, "%d heaps, %d elements" % (n, len(kinds))


AMINE = [(0, 0, 0), (1.3, .2, .45), (-.6, 1.2, .4), (-.5, -.8, .42), (-1.6, 1.1, .7), (0., 1.9, 1.), (-.6, 1.6, -.6)]      # nitrogen with F, CH3 and H
PAIR = "C1(C2=C(F)C=CC=C2Br)=C(F)C=CC=C1Br"                            # two flat rings, each with F and Br beside the join
SCREW = "C1=CC=C2C(=C1)C=CC3=C2C4=C(C=C3)C=CC5=C4C6=CC=CC=C6C=C5"     # six flat rings in a winding stair


def steady(D, rnd, by=.075, k=6):
    """one string, still and with each atom shaken by 4 pm each way"""
    s = string(D); return all(string(shaken(D, rnd, by)) == s for _ in range(k))


def shelled(mark=()):
    """the shell of sixty carbons with other atoms at some places"""
    n = ["C"] * 60
    for i, z in mark: n[i] = z
    return at(" ".join(n), ball())


def iron5(h):
    """iron as in blood without its oxygen: four nitrogens in a ring, `h` angstrom under it, and a fifth over it"""
    f = math.sqrt(2.07 ** 2 - h * h); return at("Fe N N N N N", [(0, 0, 0)] + [(f * math.cos(a), f * math.sin(a), -h) for a in (.1, 1.69, 3.22, 4.83)] + [(.02, .03, 2.1)])


def bridged():
    """eight carbons, two of them held apart by three bridges of two, whose arms lie right over each other"""
    Z, P = ["C", "C", "H", "H"], [(0, 0, 1.28), (0, 0, -1.28), (0, 0, 2.38), (0, 0, -2.38)]
    for a in (0, 2 * math.pi / 3, 4 * math.pi / 3):
        for s in (1, -1):
            f = lambda r, q, z: (r * math.cos(a) - q * math.sin(a), r * math.sin(a) + q * math.cos(a), s * z)
            Z += ["C", "H", "H"]; P += [f(1.45, 0, .78), f(1.96, .87, 1.18), f(1.96, -.87, 1.18)]
    return at(" ".join(Z), P)


def t17():
    """the lines mended since the second reading, by my own drawings: left and right apart, each steady when shaken"""
    rnd = random.Random(17); bad = []; ok = lambda name, x: x or bad.append(name)
    for name, d in (("flat rings upright", made(PAIR)), ("screw of six rings", made(SCREW)), ("nitrogen in a ring of three", made("CC1(C)CN1Cl", 1)), ("nitrogen with H, F and a carbon", made("CNF")), ("marked shell", shelled(((0, "B"), (7, "N"), (23, "B"))))):
        ok(name, string(d) != string(mirror(d)) and steady(d, rnd) and steady(mirror(d), rnd))
    two = made("C1=CC=CC=C1C2=CC=CC=C2"); ok("plain flat rings", string(two) == string(mirror(two)) and steady(two, rnd)); ok("plain shell", string(shelled()) == string(mirror(shelled())))
    ok("two upright nitrogens", steady(made("CN(F)N(C)F", 2), rnd) and steady(made("CN(C)O"), rnd))
    ok("eight-carbon cage", steady(bridged(), rnd))
    ok("blood's iron", len({string(iron5(h)) for h in (.02, .2, .36, .4, .5)}) == 1 and all(steady(iron5(h), rnd, k=20) for h in (.02, .36, .4))); i = [(a, b * 1.618, 0) for a in (1, -1) for b in (1, -1)]
    B = [p[k:] + p[:k] for p in i for k in range(3)]; ok("boron cage", steady(at("B " * 12 + "H " * 12, [out_(p, 1.70) for p in B] + [out_(p, 2.88) for p in B]), rnd))
    ok("ring of three with a two-armed carbon", steady(at("C C C H H", [(0, 0, .02), (1.26, .66, 0), (1.26, -.66, 0), (1.9, 1.53, .01), (1.9, -1.53, 0)]), rnd)); ok("four fluorines on xenon, flat", string(at("Xe F F F F", [(0, 0, 0), (1.95, 0, 0), (-1.95, 0, 0), (0, 1.95, 0), (0, -1.95, 0)])))
    return not bad, "thirteen kinds%s" % ("; not right: %s" % bad if bad else "")


def readers(m=[]):
    """the second reader's own drawings, if that program is at hand"""
    if not m:
        try: sys.path.insert(0, os.path.dirname(near_by("check_table_998.py", os.path.join(HERE, "..", "..", "check", "T")))); m.append(__import__("check_table_998"))
        except FileNotFoundError: m.append(None)
    return m[0]


def t18():
    """the same by the second reader's drawings, still and shaken by 4 pm (hydrogen 8): what had one string has two, what had many has one"""
    c = readers()
    if c is None: return True, "the second reader's program isn't here"
    def s(q, by=0., rnd=random.Random(18)):
        try: return string(at(" ".join(q[0]), [tuple(float(x) for x in p) for p in (c.shaken(*q, rnd, by) if by else q[1])]))
        except (OnWall, NotImplementedError) as e: return "! " + str(e)
    many = lambda q, k=12: {s(q, .04) for _ in range(k)}; bad = []; ok = lambda name, x: x or bad.append(name)
    for name, a, b in (("rings", c.upright_rings(75), c.upright_rings(-75)), ("upright rings", c.upright_rings(90), c.upright_rings(-90)), ("screw", c.screw(1), c.screw(-1)), ("nitrogen", c.small_nitrogen(1), c.small_nitrogen(-1))):
        A, B = many(a), many(b); ok(name, s(a) != s(b) and not A & B and (len(A) == len(B) == 1 or name[0] == "n"))
    ok("cages", len(many(c.boron_cage())) == len(many(c.octane_cage())) == 1); ok("blood's iron", all(len(many(c.haem(d), 40)) == 1 for d in (0., .36, .40, .50)))
    ok("fork", s(c.forked_rod(0)) == s(c.forked_rod(20.)) and s(c.forked_rod(12.))[0] == "!"); k = c.chain_that_ties(c.KNOT); ok("knot closed by a tie", s(k)[0] == s((k[0], c.glass(k[1])))[0] == "!" and s(c.chain_that_ties(c.ROUND))[0] != "!")
    ok("got none before", all(s(q)[0] != "!" for q in (c.xenon(), c.diborane(), c.c3h2(), c.pair("A", "T", 0)))); ok("still none", all(s(q)[0] == "!" for q in (c.bifluoride(), c.three_hydrogens())))
    ok("known things", all(len(many(q, 6)) == 1 for q in (c.water(), c.ammonia(), c.benzene(), c.cubane(), c.phosphorus(), c.sulphur(), c.salt(), c.iron_water(0), c.iron_water(1))) and s(c.iron_water(0)) != s(c.iron_water(1)))
    return not bad, "ten kinds%s" % ("; not right: %s" % bad if bad else "")


# ------------------------------------------------------------------ how many lie near a wall, and the count
KT = 8.314462618e-3 * 310                                            # kJ/mol at a body's warmth
WATERS, UNITS, FATS, N939, LOW, HIGH = 1.4e27, 5.7e25, 9.2e24, 1.386e28, 1.2e28, 1.6e28            # READ: 939, 702
LINKED, SIGNS = (2e25, 1.1e26, 3.9e26), 2e23                         # READ: CHECK-LINKS-998, its count and its top for charge and sense
TIES_939, HANDS_939 = 6.72, 1.42                                     # READ: CODE-939, bits a water
# trial (work/ridge.py, least_near2.py, price.py) on 18,000 simulated waters of 939's own runs, all hydrogens in place, at the walls w4 and
# w4b: a water's ties, each told once; how many of them another hydrogen's second; 939's own coder prices the rest .19 bits dearer than before
TRIAL = dict(two_taken=.643, flat=.0191, long=.0904, bent=.170, second=.031, dearer=.19)


def stretch(D, w, mu, r0, pm):
    """share of its time that a join is past a wall at pm, and that it is within one spread of it: Morse's curve (D kJ/mol, w a
    centimetre, mu in units of mass, r0 pm: recalled) with its levels at 310 K, quanta and all"""
    hb, u = 1.054571817e-34, 1.66053907e-27; De = D * 1e3 / 6.02214e23; m = mu * u; a = 2 * math.pi * 2.99792458e10 * w * math.sqrt(m / 2 / De)
    r = np.linspace(max(.35 * r0, 30), 2.6 * r0, 700) * 1e-12; h = r[1] - r[0]; t = hb * hb / 2 / m / h / h; U = De * (1 - np.exp(-a * (r - r0 * 1e-12))) ** 2
    e, v = np.linalg.eigh(np.diag(U + 2 * t) - np.diag(np.full(len(r) - 1, t), 1) - np.diag(np.full(len(r) - 1, t), -1)); k = e < .9 * De
    p = np.exp(-(e[k] - e[0]) / (KT * 1e3 / 6.02214e23)); rho = (v[:, k] ** 2 * p).sum(1) / p.sum(); mean = (rho * r).sum(); sd = math.sqrt((rho * (r - mean) ** 2).sum())
    return rho[r > pm * 1e-12].sum(), rho[r > pm * 1e-12 - sd].sum(), sd * 1e12


def swing(U, walls, d=10):
    """share of its time that a join with the turning curve U (kJ/mol) is within d degrees of one of its walls"""
    x = np.arange(-180, 180, .25); p = np.exp(-np.array([U(math.radians(q)) for q in x]) / KT); p /= p.sum()
    return float(p[np.any([abs((x - w + 180) % 360 - 180) <= d for w in walls], 0)].sum()), x, p


CHAIN = lambda f: (lambda c: 8.314462618e-3 * (1116 + 1462 * c - 1578 * c * c - 368 * c ** 3 + 3156 * c ** 4 - 3788 * c ** 5))(-math.cos(f))    # recalled


def t13():
    """how many of a body's pairs lie within one shaking of each wall (estimate); the table's last column says the same"""
    pm = lambda a, b, k: float(wall(NUM[a], NUM[b], k)) ** .5 * A0 / 100; cc = stretch(370, 990, 6.0, 153, pm("C", "C", "join")); ch = stretch(430, 2990, .923, 109, pm("C", "H", "H"))
    ccs, n8, n7 = 53 * FATS + 3 * UNITS, 38 * FATS + 1.5 * UNITS, 9 * FATS; fan = lambda f: 7 * (1 - math.cos(2 * f))
    near = {"w1": cc[1] * ccs, "w4": TRIAL["long"] * WATERS, "w4b": TRIAL["bent"] * WATERS, "h1": TRIAL["flat"] * TRIAL["two_taken"] * WATERS,
            "t8": swing(CHAIN, (0, 120, -120))[0] * n8, "t7": swing(lambda f: 4.15 * (1 - math.cos(3 * f)), (60, -60, 180))[0] * n7,
            "t3": swing(lambda f: 4.184 * (3.5 * (1 + math.cos(2 * f)) + .6 * (1 + math.cos(3 * f))), (0, 180))[0] * .005 * UNITS,
            "t6": swing(lambda f: 4 * (1 + math.cos(2 * f)), (0, 180))[0] * .07 * UNITS, "t2": swing(fan, (90, -90))[0] * .03 * UNITS}
    V["near"], V["past"] = near, (cc[0] * ccs, cc[0], ch[0], cc[2], ch[2]); good = True
    for k, x in near.items():
        said = re.match(r"[\d.]+e\d+", table()[k]["how many of a body's lie within their shaking of it"]); said = float(said.group()) if said else 0
        if on("no_shaking"): x *= 5
        good &= bool(said) and .6 < said / x < 1.6
    return good and cc[0] < 1e-13 and ch[0] < 1e-20, "; ".join("%s %.1e" % e for e in near.items()) + "; C-C past its wall %.0e of %.1e" % (V["past"][0], ccs)


def t14():
    """the count with the table: what it takes off and what it adds"""
    _, x, p = swing(CHAIN, (0,)); q = [p[abs(x) > 120].sum(), p[(x > 0) & (x <= 120)].sum(), p[(x < 0) & (x >= -120)].sum()]; lie = -sum(float(a) * math.log2(a) for a in q)
    _, x, p = swing(lambda f: 4.15 * (1 - math.cos(3 * f)), (0,)); side = math.log2(3); fat = 38 * lie + 9 * side; hands = TRIAL["two_taken"] * 1.0 if not on("old_hands") else HANDS_939
    h = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p); second = h(TRIAL["second"]) + 2.5 * TRIAL["second"]; off = (HANDS_939 - hands) * WATERS; ties = (TRIAL["dearer"] + second) * WATERS
    passing = .006 * (math.log2(1 / .006) + 1.44 + 2.6) * (38 * FATS + 1.5 * UNITS); rings = .05 * UNITS + 2.1e24
    tot = [n - off + ties + l + passing + rings + SIGNS for n, l in zip((LOW, N939, HIGH), LINKED)]; V["count"] = (fat, fat * FATS, off, ties, passing, rings, tot)
    return 60 < fat < 75 and 1.0e27 < off < 1.2e27 and 5e26 < ties < 8e26 and 1.33e28 < tot[1] < 1.38e28 and tot[2] < 1.65e28, \
        "a fat's loose joins %.0f bits, %.1e in a body; hands of water %.1e less, ties %.1e more; caught in passing %.1e; rings %.0e; in all %.2e, %.2e, %.2e" % (*V["count"][:6], *tot)


CHECKS = (t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16, t17, t18)
MUTANTS = dict(narrow=t01, in_metres=t02, no_hand=t03, any_order=t03, no_sulphur=t04, no_side=t05, no_turn=t06, no_charge=t08, no_press=t08, no_element=t04, no_way=t09, no_thread=t10,
               no_cage=t15, all_wide=t10, bad_back=t12, no_shaking=t13, mirrored=t16, by_side=t17, no_screw=t17, no_nitrogen=t17, no_boat=t17, all_threes=t17, straight_ring=t17, no_shell=t17, no_warning=t11, old_hands=t14)


def words(path):
    """the page: its length, its last part, and every old text of 'Words to change' standing once in its file"""
    t = open(path, encoding="utf-8").read(); lines = t.rstrip("\n").split("\n"); n = sum(not l.startswith("|") for l in lines); last = t.split("**For M, in plain words.**")[1]
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]; good = n <= 90 and not long_ and len(last.split()) <= 120 and "?" not in last
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`(?:, proposed)?:\*\* \| (.*) \|$", t, re.M):
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", cell):
            f = near_by(name, os.environ.get("DOCKET68")); k = open(f, encoding="utf-8").read().count(old.replace("¦", "|")); good &= k == 1
            print(("ok   " if k == 1 else "FAIL ") + "%s: «%s» %d" % (name, old[:70], k))
        good &= cell.count("«") == cell.count("»") == 2 * cell.count("» → «")
    print("%d lines beside the tables (90), too long %s, last part %d words (120)" % (n, long_, len(last.split()))); return good


def main():
    arg = sys.argv[1:]; good, t0 = True, time.time()
    if "--words" in arg: good = words(arg[arg.index("--words") + 1])
    elif "--mutants" in arg:
        for f in dict.fromkeys(MUTANTS.values()):                    # the drawings first, by the sound copy; a broken one then reads them
            if f is not t12: f()
        for name, f in MUTANTS.items():
            BUG.clear(); BUG.add(name); t = time.time()
            try: bad = f()[0]
            except Exception as e: bad = False
            good &= not bad; print("broken copy %-11s %s %s  [%.1f s]" % (name, f.__name__, "NOT caught" if bad else "caught", time.time() - t), flush=True)
        BUG.clear()
    elif "--selftest" in arg:
        for f in CHECKS:
            t = time.time(); ok, say = f(); good &= bool(ok); print("%s %s %s\n        %s  [%.1f s]" % ("ok  " if ok else "FAIL", f.__name__, " ".join(f.__doc__.split()), say, time.time() - t), flush=True)
    else:
        for name, d in (("a carbon with four unlike arms", halo()), ("its mirror image", mirror(halo())), ("alanine", made("CC(N)C(=O)O")), ("iron, like arms on one side", iron("F F F Cl Cl Cl")), ("iron, in a belt", iron("F Cl F Cl F Cl"))):
            print("%-30s %s" % (name, string(d)))
        return 0
    print("ALL GOOD" if good else "NOT GOOD", "%.0f s" % (time.time() - t0)); return 0 if good else 1


if __name__ == "__main__": sys.exit(main())
