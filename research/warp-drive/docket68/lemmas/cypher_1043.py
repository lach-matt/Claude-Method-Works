#!/usr/bin/env python3
"""Item 1043, G, stage 1: small questions with known answers, put to the cypher program.  Page: CYPHER-1043.md; the
questions and their known answers were laid down in QUESTIONS-1043.md before the first run (its fingerprint is checked).

  (no flag)  print every part   --part c1  one part   --selftest  the parts against the pinned answers
  --mutants  a broken copy each, every one must be caught   --tsv  write CYPHER-1043.tsv beside the page
  --hide A --version 0 [--tries 300]  rung 2's long run for one table and one of its six versions, kept in HIDE-1043.tsv

Board's program: tools/cypher.py, run itself (c1, c3, c4) and held against the quick code here (c0), which does the
shufflings.  Second program: the collaboration's cypher_binding.py (c1j).  The record's list code: code_939.py,
encode_labels.py.  All read only.  Measured values: HOME-1043.tsv; sums: SUMS-1043.tsv (sums_1043.py, another python).
Stdlib only, one thread; every flag under a minute."""
import hashlib
import importlib.util
import itertools as it
import math
import random
import sys
import time
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REPO = Path("/home/user/Claude-Method-Works")
COLLAB = Path("/home/user/warp-theory-collaboration")
D68 = REPO / "research/warp-drive/docket68/lemmas"
ASKED_BEFORE = "061e46c6aec62644982b27feb6e44806"
MUT = None


def module(name, path):
    if name in sys.modules:
        return sys.modules[name]
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


# ------------------------------------------------------------------ the voices: quick code, pairs of columns as bits
def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _in_hull(p, P):
    """is the flat point p in the hull of P: no line through p has all of P strictly on one side"""
    if p in P or MUT == "hull":
        return True
    a = sorted({math.atan2(y - p[1], x - p[0]) for x, y in P})
    return all(v - u < math.pi + 1e-9 for u, v in zip(a, a[1:] + [a[0] + 2 * math.pi]))      # no gap over half a turn


def pair(kind, P, na, nb):
    """the pairs (a, b) that a voice lets by, from the pairs P that are seen"""
    return _pair(kind, P, na, nb, MUT)


@lru_cache(maxsize=200000)
def _pair(kind, P, na, nb, mut):
    if kind == "S":
        return P if MUT != "pairs" else frozenset(it.product({a for a, _ in P}, {b for _, b in P}))
    g = it.product(range(na), range(nb))
    if kind == "G":
        return frozenset(p for p in g if _in_hull(p, P))
    if kind == "+":                                                  # both scales the same way round
        return frozenset((a, b) for a, b in g if any(x >= a and y <= b for x, y in P) and any(x <= a and y >= b for x, y in P))
    return frozenset((a, b) for a, b in g if any(x >= a and y >= b for x, y in P) and any(x <= a and y <= b for x, y in P))


class Tab:
    """a table: rows as tuples of values that can be put in order"""

    def __init__(self, X):
        self.X = X = sorted(set(X))
        self.d = len(X[0])
        self.vals = [sorted({x[i] for x in X}) for i in range(self.d)]
        self.rank = [{v: r for r, v in enumerate(a)} for a in self.vals]
        self.R = {self.code(x) for x in X}
        self.sh = {(i, j): frozenset((r[i], r[j]) for r in self.R) for i, j in it.combinations(range(self.d), 2)}

    def code(self, x):
        try:
            return tuple(m[v] for m, v in zip(self.rank, x))
        except KeyError:
            return None

    def voice(self, v, flip=None):
        """a function: does this voice want (or have) the box with these ranks"""
        n = [len(a) for a in self.vals]
        f = flip or (0,) * self.d
        if v == "statistics":
            if self.d < 3:
                return lambda r: r in self.R
            k = lambda i, j: "S"
        elif v == "geometry":
            k = lambda i, j: "G"
        elif v == "order":
            k = lambda i, j: "+" if (f[i] == f[j]) != (MUT == "turn") else "-"
        else:
            rows = list(self.R)
            le = lambda a, b, i: a >= b if f[i] else a <= b
            return lambda r: all(any(s[i] == r[i] and all(le(s[j], r[j], j) for j in range(self.d)) for s in rows)
                                 for i in range(self.d))
        t = [(i, j, pair(k(i, j), P, n[i], n[j])) for (i, j), P in self.sh.items()]
        return lambda r: all((r[i], r[j]) in p for i, j, p in t)

    def asks(self, v, flip=None):
        """every box without a row that the voice wants, as values"""
        w = self.voice(v, flip)
        return {tuple(self.vals[i][r] for i, r in enumerate(c)) for c in it.product(*[range(len(a)) for a in self.vals])
                if c not in self.R and w(c)}


def board(X, voice, flip=None):
    """the same from the board's own program, tools/cypher.py; None if it is silent"""
    cy = module("cy1043", REPO / "tools/cypher.py")
    X = sorted(set(X))
    d = len(X[0])
    f = flip or (0,) * d
    names = ["c%d" % i for i in range(d)]
    vo = {n: sorted({x[i] for x in X}, reverse=bool(f[i])) for i, n in enumerate(names)}
    ix = cy.Index("t", names, X, value_order=vo)
    s, _ = cy.ADMISSION[voice][0](ix, {"statistics_order": 2, "algebra_budget": 60000})
    if s is None:
        return None
    return {tuple(ix.decode[i][v] for i, v in enumerate(c)) for c in s} - set(X)


def hidden(X, cause, flips, voices=("order", "geometry", "statistics")):
    """hide each row by itself: {voice: [came back, wrong readings asked beside it at the same causes]}, and how many
    rows were gone with a value.  cause: how many columns are causes; the rest is the reading"""
    out, gone, X = {v: [0, 0] for v in voices}, 0, sorted(set(X))
    for x in X:
        T = Tab([y for y in X if y != x] if MUT != "peek" else X)
        r = T.code(x)
        if r is None:
            gone += 1
            continue
        for v in voices:
            w = T.voice(v, flips if v in ("order", "information") else None)
            if not w(r):
                continue
            out[v][0] += 1
            if cause < T.d:
                out[v][1] += sum(w(r[:-1] + (k,)) for k in range(len(T.vals[-1])) if k != r[-1])
    return out, gone


# ------------------------------------------------------------------ c0: the quick code against the board's program
def c0():
    """my quick voices against tools/cypher.py on tables drawn by lot, all turnings; order against algebra"""
    rng, n, bad, same = random.Random(1043), 0, 0, 0
    for _ in range(60):
        d = rng.randint(2, 4)
        X = sorted({tuple(rng.randint(0, 3) for _ in range(d)) for _ in range(rng.randint(3, 11))})
        if len(X) < 2:
            continue
        T = Tab(X)
        for f in it.product((0, 1), repeat=d):
            for v in ("order", "geometry", "statistics", "information"):
                b = board(X, v, f)
                if b is None:
                    continue
                n += 1
                bad += b != T.asks(v, f) if MUT != "quick" else b != T.asks(v, f) ^ {X[0]}
            same += board(X, "algebra", f) != board(X, "order", f)
    return {"comparisons": n, "differ": bad, "order differs from algebra": same}


# ------------------------------------------------------------------ c1: equations
S5 = (1, 2, 4, 8, 16)


def eq(name):
    """rows: two causes (or three) and the reading; the turning in which the reading rises with both"""
    g = lambda a, b, f: [(x, y, f(x, y)) for x in a for y in b]
    if name == "1a length":
        return g(S5, S5, lambda s, w: 1 / (s * w)), (1, 1, 0)
    if name == "1b strength":
        return g(S5, S5, lambda s, w: (s * s if MUT != "law" else s) * w), (0, 0, 0)
    if name == "1c sum":
        return g(range(5), range(5), lambda a, b: a + b), (0, 0, 0)
    if name == "1d pace":
        return g(S5, S5, lambda b, t: math.exp(-b / t)), (1, 0, 0)
    if name == "1e pace, even steps":
        return g(range(1, 6), range(1, 6), lambda b, t: round(math.exp(-b / t), 12)), (1, 0, 0)
    raise KeyError(name)


EQ = ("1a length", "1b strength", "1c sum", "1d pace", "1e pace, even steps")


def c1():
    """the equations, with the board's own program for the wrong boxes: [wrong, back of 25, gone]"""
    out = {}
    for n in EQ:
        X, f = eq(n)
        h, gone = hidden(X, 2, f)
        out[n] = {v: [len(board(X, v, f)), h[v][0], round(h[v][1] / max(1, h[v][0]), 2)] for v in h}
        out[n]["gone with their row"] = gone
        out[n]["readings"] = len({x[2] for x in X})
    yes = {"1f ridge over warmth": ([(a, b) for a in range(5) for b in range(5) if a >= b], (0, 0)),
           "1g three by pairs": ([x for x in it.product(range(5), repeat=3) if x[0] >= x[1] >= x[2]], (0, 0, 0)),
           "1h three together": ([x for x in it.product(range(5), repeat=3) if sum(x) >= 6], (0, 0, 0)),
           "1h, one scale turned": ([x for x in it.product(range(5), repeat=3) if sum(x) >= 6], (1, 0, 0)),
           "1h, put in one column": (sorted({(a + b, c) for a, b, c in it.product(range(5), repeat=3) if a + b + c >= 6}),
                                     (1, 0))}
    for n, (X, f) in yes.items():
        h, gone = hidden(X, len(X[0]), f)
        b = {v: board(X, v, f) for v in h}
        out[n] = {v: ["silent" if b[v] is None else len(b[v]), h[v][0] if b[v] is not None else "silent"] for v in h}
        out[n]["rows"] = len(X)
    return out


def c1i():
    """all 19,683 tables of two causes and one reading, three steps each: which come out with no wrong box"""
    n = {"order, some turning": 0, "one cause alone, and only rising or only falling": 0, "both the same tables": 0,
         "geometry": 0, "statistics": 0, "statistics, both causes count": 0}
    G = list(it.product(range(3), repeat=2))
    one = {}
    for f in it.product(range(3), repeat=3):
        if all(a <= b for a, b in zip(f, f[1:])) or all(a >= b for a, b in zip(f, f[1:])):
            one[tuple(f[a] for a, b in G)] = one[tuple(f[b] for a, b in G)] = 1
    for z in it.product(range(3), repeat=9):
        T = Tab([(a, b, c) for (a, b), c in zip(G, z)])
        box = list(it.product(range(3), range(3), range(len(T.vals[2]))))
        whole = lambda w: all(not w(c) or c in T.R for c in box)
        o = any(whole(T.voice("order", f)) for f in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)))
        n["order, some turning"] += o
        n["one cause alone, and only rising or only falling"] += z in one
        n["both the same tables"] += o and z in one
        n["geometry"] += whole(T.voice("geometry"))
        s = whole(T.voice("statistics"))
        n["statistics"] += s
        a = any(z[3 * i + j] != z[3 * k + j] for i in range(3) for k in range(3) for j in range(3))
        b = any(z[3 * i + j] != z[3 * i + k] for i in range(3) for k in range(3) for j in range(3))
        n["statistics, both causes count"] += s and a and b
    return n


def second():
    if str(COLLAB) not in sys.path:
        sys.path.insert(0, str(COLLAB))
    from computational import cypher_binding
    return cypher_binding


def bind(cb, X, pop=None):
    co = ["c%d" % i for i in range(len(X[0]))]
    dom = {k: sorted({x[i] for x in X}) for i, k in enumerate(co)}
    return {"schema": "cypher-binding/0.3", "name": "t", "predicate": "demanded-by-other-rows", "coordinates": co,
            "value_order": dom, "rows": [{"cell": list(x), "source": "a"} for x in X], "roster": "33.1",
            "population": {"cells": [list(x) for x in pop or it.product(*dom.values())], "source": "a"},
            "sources": {"a": dict(edition="1043", locator="t", generator="check", coding="exact")},
            "options": {"statistics_order": 2}}


def c1j():
    """the collaboration's gate on the equations: [rows that could come back; true box let by, and alone; the same by its
    equations only, without its rule that nothing may lie outside the straight hull of the rows]; its word for one row"""
    cb, out = second(), {}
    lg = lambda v: round(math.log2(v))
    X = {"length, logs": [(lg(a), lg(b), lg(c)) for a, b, c in eq("1a length")[0]], "length, plain": eq("1a length")[0],
         "strength, logs": [(lg(a), lg(b), lg(c)) for a, b, c in eq("1b strength")[0]],
         "strength, plain": eq("1b strength")[0], "sum, plain": eq("1c sum")[0],
         "pace, plain": [(a, b, round(c, 9)) for a, b, c in eq("1d pace")[0]],
         "pace, its log": [(a, b, -a / b) for a, b, _ in eq("1d pace")[0]]}
    for n, R in X.items():
        ok = alone = could = eqs = 0
        for x in R:
            Y = [y for y in R if y != x]
            if any(x[i] not in {y[i] for y in Y} for i in range(3)):
                continue
            could += 1
            b = cb.validate_binding(bind(cb, Y))
            q = {z: cb.invariants(b, Y, (x[0], x[1], z)) for z in b["domains"]["c2"]}
            g = {z: v[0] if MUT != "gate" else True for z, v in q.items()}
            e = {z: v[1]["affine"]["holds"] and v[1]["polynomial"] != "NOT-RUN" and v[1]["polynomial"]["holds"] for z, v in q.items()}
            eqs += sum(e.values()) == 1 and e[x[2]]
            ok += g[x[2]]
            alone += sum(g.values()) == 1 and g[x[2]]
        out[n] = [could, ok, alone, eqs]
    R = X["length, logs"]
    x = (2, 2, -4)
    r = cb.evaluate(bind(cb, [y for y in R if y != x]), list(x))
    out["its word on the middle row of the length"] = (r["decision"], len(r["admits"]["exact_rows"]))
    return out


# ------------------------------------------------------------------ c2: home's measured things
def home():
    R = []
    for l in open(OUT / "HOME-1043.tsv", encoding="utf-8"):
        if l[0] == "#":
            continue
        f = l.rstrip("\n").split("\t")
        if f[0] == "kind":
            H = f
        else:
            r = dict(zip(H, f))
            for k in ("a", "b", "order"):
                r[k] = int(r[k])
            for k in ("len", "ang", "shake", "ridge"):
                r[k] = None if r[k] == "-" else float(r[k])
            if MUT == "slip" and r["name"] == "H2S":
                r["len"] = 1.236
            R.append(r)
    return R


def sums():
    p = OUT / "SUMS-1043.tsv"
    return {l.split("\t")[0]: l.rstrip("\n").split("\t")[1:-1] for l in open(p, encoding="utf-8")}


def c20():
    """every length and angle of the table against one sum of mine: worst misses, in parts of 100 and degrees"""
    S, miss, n, src = sums(), [], [0, 0], {"len": {}, "ang": {}}
    for r in home():
        for k in ("len", "ang"):
            if r[k] is not None:
                s = r["src_" + k][:1]
                src[k][s] = src[k].get(s, 0) + 1
        v = S.get(r["kind"] + " " + r["name"])
        if not v or r["len"] is None:
            continue
        dl = 100 * (float(v[0]) / r["len"] - 1)
        miss.append((abs(dl), r["name"], round(dl, 1), "length"))
        n[0] += 1
        if r["kind"] == "hyd":
            da = float(v[1]) - r["ang"]
            n[1] += 1
            if abs(da) > 2:
                miss.append((99, r["name"], round(da, 1), "angle"))
    miss.sort(reverse=True)
    a = [float(S["hyd " + r["name"]][1]) - r["ang"] for r in home() if r["kind"] == "hyd" and "hyd " + r["name"] in S]
    return {"lengths, angles checked": n, "worst": [m[1:] for m in miss[:4]], "over 3 in 100 or 2 degrees":
            [m[1:] for m in miss if m[0] > 3], "worst angle": round(max(map(abs, a)), 1), "where from": src}


def cuts(v, K, how):
    """the limits between K classes: equal numbers in each, or equal steps"""
    v = sorted(v)
    if how == "steps":
        return [v[0] + (v[-1] - v[0]) * k / K for k in range(1, K)]
    c = []
    for k in range(1, K):
        i = round(len(v) * k / K)
        c.append((v[i - 1] + v[i]) / 2)
    return c


def cls(x, c):
    return sum(x > q for q in c)


#  name: (kind, causes, reading, the turning told beforehand: 1 is turned)
TABLES = {"A length": ("hyd", ("a", "b"), "len", (0, 1, 0)), "B angle": ("hyd", ("a", "b"), "ang", (1, 0, 0)),
          "C shaking": ("hyd", ("a", "b"), "shake", (1, 0, 0)), "D ridge": ("turn", ("a", "b"), "ridge", (0, 1, 0)),
          "E length, two atoms": ("two", ("a", "b", "order"), "len", (0, 0, 1, 0)),
          "F shaking, two atoms": ("two", ("a", "b", "order"), "shake", (1, 1, 0, 0))}
VERSIONS = [(K, h) for K in (3, 4, 5) for h in ("numbers", "steps")]


def things(name, K, how):
    """[(causes, class, the number itself)], and the turning"""
    if name == "H three in one":
        out = []
        for k, t in enumerate(("A length", "C shaking", "B angle")):
            out += [(c + (k,), z, x) for c, z, x in things(t, K, how)[0]]
        return out, (0, 1, 0, 0)
    kind, ca, rd, f = TABLES[name]
    R = [r for r in home() if r["kind"] == kind and r[rd] is not None]
    c = cuts([r[rd] for r in R], K, how)
    return [(tuple(r[k] for k in ca), cls(r[rd], c), r[rd]) for r in R], f


def c2w():
    """added after the first runs.  Rung 2 again in short: [best voice, nearest row] for the six versions, with the order
    voice also in the turning that fits best (told wrongly beforehand for B and D), and a wide table: the length asked
    where row, column *and* shaking are told"""
    out = {}
    for n in list(TABLES)[:4]:
        v = []
        for K, how in VERSIONS:
            L, f = things(n, K, how)
            Q = [(c, z) for c, z, _ in L]
            top = max(marks(Q, (0,) + g, True)[0]["order"] for g in it.product((0, 1), repeat=len(f) - 1))
            v.append((round(max(marks(Q, f)[0].values()), 2), round(top, 2), round(nearest(Q), 2)))
        out[n + ": best of all voices, order in the best turning, nearest row"] = v
    v = []
    for K, how in VERSIONS:
        L, S = things("A length", K, how)[0], dict((c, z) for c, z, _ in things("C shaking", K, how)[0])
        Q = [(c + (S[c],), z) for c, z, _ in L]
        v.append((round(max(marks(Q, (0, 1, 1, 0))[0].values()), 2), round(nearest(Q), 2)))
    out["wide: best voice, nearest row"] = v
    return out


def voices_for(d, f, lean):
    V = [("geometry", [None]), ("statistics", [None]), ("order", [f]), ("order, mean", [(0,) + g for g in it.product((0, 1), repeat=d - 1)])]
    return V if lean else V + [("information", [f]), ("information, mean", list(it.product((0, 1), repeat=d)))]


def marks(Q, f, lean=False):
    """mean mark of each voice over the boxes, each hidden by itself; Q: [(causes, class)]"""
    X = sorted({c + (z,) for c, z in Q})
    d = len(X[0])
    V = voices_for(d, f, lean)
    tot, gone = {v: 0.0 for v, _ in V}, 0
    for x in X:
        T = Tab([y for y in X if y != x] if MUT != "peek" else X)
        r = T.code(x)
        if r is None:
            gone += 1
            continue
        nz = range(len(T.vals[-1]))
        for v, F in V:
            m = 0.0
            for g in F:
                w = T.voice(v.split(",")[0], g)
                if w(r):
                    m += 1 / sum(w(r[:-1] + (k,)) for k in nz)
            tot[v] += m / len(F)
    return {v: m / len(X) for v, m in tot.items()}, gone


def nearest(Q, which=None):
    """the rule of thumb: the class of the row fewest steps away, several shared out.  which: a column that only names"""
    X, tot = sorted({c + (z,) for c, z in Q}), 0.0
    n = len(X[0]) - 1
    V = [sorted({x[i] for x in X}) for i in range(n)]
    for x in X:
        Y = [y for y in X if y != x or MUT == "near"]
        d = [sum((x[i] != y[i]) if i == which else abs(V[i].index(x[i]) - V[i].index(y[i])) for i in range(n)) for y in Y]
        N = [y for y, e in zip(Y, d) if e == min(d)]
        tot += sum(y[-1] == x[-1] for y in N) / len(N)
    return tot / len(X)


def plain(name, K, how):
    """a plain sum: what each cause adds by itself, fitted to the numbers of the other rows; then the class"""
    if name[0] == "H":
        return None
    L, _ = things(name, K, how)
    c = cuts([x for _, _, x in L], K, how)
    hit = 0
    for k, (ca, z, x) in enumerate(L):
        R = [q for i, q in enumerate(L) if i != k]
        lev = [sorted({q[0][i] for q in R}) for i in range(len(ca))]
        if any(ca[i] not in lev[i] for i in range(len(ca))):
            continue
        eff = [dict.fromkeys(v, 0.0) for v in lev]
        mean = sum(q[2] for q in R) / len(R)
        for _ in range(60):                                          # one cause after the other, till it stands
            for i in range(len(ca)):
                for v in lev[i]:
                    q = [u[2] - mean - sum(eff[j][u[0][j]] for j in range(len(ca)) if j != i) for u in R if u[0][i] == v]
                    eff[i][v] = sum(q) / len(q)
        hit += cls(mean + sum(eff[i][ca[i]] for i in range(len(ca))), c) == z
    return hit / len(L)


def row2(name, K, how, tries, lean=False):
    L, f = things(name, K, how)
    Q = [(c, z) for c, z, _ in L]
    real, gone = marks(Q, f, lean)
    top = max(real.values())
    rng = random.Random(1043)
    if MUT == "lot":
        rng.shuffle = lambda z: None
    def worse(every):
        n = 0
        for _ in range(tries):
            if every:
                cols = [list(c) for c in zip(*[c + (z,) for c, z in Q])]
                for c in cols:
                    rng.shuffle(c)
                P = [(r[:-1], r[-1]) for r in zip(*cols)]
            else:
                z = [q[1] for q in Q]
                rng.shuffle(z)
                P = [(c, k) for (c, _), k in zip(Q, z)]
            n += max(marks(P, f, lean)[0].values()) >= top - 1e-9
        return round(100 * n / tries)
    T = Tab([c + (z,) for c, z in Q])
    known = {c: z for c, z in Q}
    second_ = {v: sum(x[:-1] in known for x in T.asks(v, f if v == "order" else None)) for v in ("order", "geometry", "statistics")}
    return {"boxes": len(T.X), "gone": gone, "marks": {v: round(m, 2) for v, m in real.items()}, "best": round(top, 3),
            "nearest row": round(nearest(Q, 2 if name[0] == "H" else None), 3), "plain sum": plain(name, K, how) and round(plain(name, K, how), 3),
            "readings shuffled, as good, in 100": worse(False), "all columns shuffled": worse(True),
            "second readings asked": second_}


def c2(name, tries=300, lean=False, only=None):
    return {"%d, equal %s" % v: row2(name, *v, tries, lean) for k, v in enumerate(VERSIONS) if only in (None, k)}


HANDS = [(p, g) for p in (2, 3, 4, 5) for g in (14, 15, 16) if not (p == 2 and g > 14)]     # recalled


def c2g():
    """where a hand lasts at room warmth, yes or no; rows are the yes"""
    h, gone = hidden(HANDS, 2, (0, 0))
    return {"rows": len(HANDS), "wrong": {v: len(board(HANDS, v, (0, 0))) for v in ("order", "geometry")},
            "back": {v: h[v][0] for v in ("order", "geometry")}, "gone": gone}


# ------------------------------------------------------------------ c3: the controls
POS = {"1.1": 1.0, "c(n)": 1.0, "2.3": 7000.0, "1.2": 1 / 2000}     # how many times as heavy n's grains are, in step


def four(K=4, how="numbers", ours=False):
    """(position, thing, which reading, class): pure numbers, or (ours) lengths and shakings by our metre and second"""
    H = [r for r in home() if r["kind"] == "hyd"]
    X, h2 = [], next(r for r in home() if r["name"] == "H2")
    for k, rd in enumerate(("len", "shake", "ang")):
        V = []
        for p, s in POS.items():
            for t, r in enumerate(H):
                if r[rd] is None:
                    continue
                scale = {"len": 1 / s, "shake": s, "ang": 1}[rd]
                one = 1.3 if MUT == "place" and p == "1.2" and r["name"] == "PH3" else 1
                v, u = r[rd] * scale * one, (h2[rd] * scale if h2[rd] else 1)
                V.append((p, t, k, v if ours else round(v / u, 9)))
        c = cuts([v[3] for v in V] if ours else [v[3] for v in V if v[0] == "1.1"], K, how)
        X += [v[:3] + (cls(v[3], c),) for v in V]
    return X


def at(X, p):
    return {x[1:] for x in X if x[0] == p}


def c3():
    """home, c(n), 2.3, 1.2: alike in pure numbers, unlike by our metre; one number moved; one row hidden"""
    out = {}
    for ours in (False, True):
        alike = {}
        for K, how in VERSIONS:
            X = four(K, how, ours)
            if MUT == "metre" and not ours:
                X = four(K, how, True)
            for v in ("order", "geometry", "statistics"):
                b = board(X, v, (0, 0, 0, 0))
                alike[v] = alike.get(v, 0) + (len({frozenset(at(b, p)) for p in POS}) == 1)
                if not ours and v in ("order", "geometry", "statistics") and (K, how) == (4, "numbers"):
                    h = board([x[1:] for x in X if x[0] == "1.1"], v, (0, 0, 0))
                    out.setdefault("home's answer, the four's answer", {})[v] = (len(h), len(b))
        out["versions of 6 with one answer at all four, " + ("our metre" if ours else "pure numbers")] = alike
    X = four()
    S = set(X)
    right = odd = others = n = back = beside = 0
    for x in X:
        for s in (-1, 1):
            z = x[3] + s
            if not 0 <= z < 4:
                continue
            n += 1
            T = Tab((S - {x}) | {x[:3] + (z,)})
            w = T.voice("statistics")
            right += w(T.code(x))
            others += all(w(T.code((p,) + x[1:3] + (z,))) for p in POS if p != x[0])
        T = Tab(S - {x})
        w = T.voice("statistics")
        r = T.code(x)
        back += w(r)
        beside += sum(w(r[:3] + (k,)) for k in range(len(T.vals[3]))) - w(r)
    out["one number moved"] = {"tries": n, "right one asked back there": right, "moved one asked at the three others": others}
    out["one row hidden"] = {"rows": len(X), "back": back, "other readings asked beside it": beside}
    return out


# ------------------------------------------------------------------ c4: the list itself
def joined(d):
    """can atoms with these numbers of hands be joined into one thing, no hand left, joins of one to three: by search"""
    n = len(d)
    P = list(it.combinations(range(n), 2))
    def go(k, left, near):
        if k == len(P):
            if any(left):
                return False
            seen, q = {0}, [0]
            for v in q:
                for a, b in near:
                    for x, y in ((a, b), (b, a)):
                        if x == v and y not in seen:
                            seen.add(y); q.append(y)
            return len(seen) == n
        i, j = P[k]
        for o in range(0, min(3, left[i], left[j]) + 1):
            l = list(left); l[i] -= o; l[j] -= o
            if all(l[v] == 0 or any(v in P[m] for m in range(k + 1, len(P))) for v in range(n)) and \
               go(k + 1, l, near + ([(i, j)] if o else [])):
                return True
        return False
    return go(0, list(d), [])


def can(c, n, o, h):
    """the same by rule, for any size: an even number of hands, enough to hold all, none with more than all the others"""
    d = [4] * c + [3] * n + [2] * o + [1] * h
    if h < 0 or not d:
        return False
    if (c, n, o, h) == (2, 0, 0, 0):
        return False                                                 # would need a join of four
    return (sum(d) % 2 == 0 or MUT == "odd") and sum(d) >= 2 * (len(d) - 1) and 2 * max(d) <= sum(d)


def c4a():
    """small formulas: the rows that valence allows; what each voice asks for, and how it is judged"""
    F, diff = [], 0
    for c, n, o in it.product(range(4), repeat=3):
        if 1 <= c + n + o <= 3:
            for h in range(0, 11):
                a = can(c, n, o, h)
                if 1 < c + n + o + h <= 7:
                    diff += a != joined([4] * c + [3] * n + [2] * o + [1] * h)
                if a:
                    F.append((c, n, o, h))
    out = {"rows": len(F), "rule and search differ": diff}
    G = [(c, n, o, (2 * c + 2 + n - h) // 2) for c, n, o, h in F]
    for name, X in (("by counts", F), ("by pairs of hydrogens missing", G)):
        for v in ("order", "geometry", "statistics"):
            odd = ok = no = 0
            for x in board(X, v, (0, 0, 0, 0)):
                c, n, o, h = x if X is F else x[:3] + (2 * x[0] + 2 + x[1] - 2 * x[3],)
                if (c, n, o, h) == (0, 0, 0, 2) or can(c, n, o, h):
                    ok += 1
                elif (h + n) % 2:
                    odd += 1
                else:
                    no += 1
            out["%s, %s" % (name, v)] = {"asked": odd + ok + no, "can be": ok, "odd number of hands": odd, "can't be": no}
    return out


SHELF = ("O N C OO S SS F Cl N#N O=O O=C=O C#N CC C=C C#C CO CN C=O CC=O OC=O CC(=O)O NC=O CS COC CCO NN NO NCC(=O)O "
         "N[C@@H](C)C(=O)O N[C@H](C)C(=O)O CC=CC CC=C C=C=C C1CC1").split()
HANDN = {"H": 1, "O": 2, "N": 3, "C": 4}
PLACE = {"H": 1, "C": 6, "N": 7, "O": 8}
OPEN = {("O", 1, 1): "OH", ("N", 1, 1): "NH", ("N", 2, 2): "NH2", ("C", 2, 2): "CH2", ("C", 3, 3): "CH3", ("C", 1, 1): "CH"}


def rule23():
    """what an atom may have round it by valence: (element, joins, of them to hydrogen)"""
    out = set()
    for e, v in HANDN.items():
        for d in range(1, v + 1):
            for h in range(0, d + 1):
                rest, k = v - h, d - h
                if (k == 0 and rest == 0) or (k > 0 and k <= rest <= 3 * k):
                    out.add((e, d, h))
    return out


def judge(x):
    e, d, h = x
    if x in rule23():
        return "valence"
    if x in OPEN or x == ("C", 1, 0):
        return "open hand" if x in OPEN else "print: CO"
    if (e, d) in (("N", 4), ("O", 3)):
        return "with a charge"
    return "a bridge" if (e, d) == ("H", 2) else "no such thing in small"


def round_it(shelf=SHELF):
    """the shelf's own rows, out of the lists that the record's code reads; and does each list come back whole"""
    co = module("code939", D68 / "code_939.py")
    S, back, n = {("H", 1, 1)}, 0, 0
    sym = {1: "H", 6: "C", 7: "N", 8: "O"}
    for t in shelf:
        p = co.smiles(t)
        b, order = co.write(p)
        back += co.same(p, co.read(b), order)
        n += 1
        for v, near in enumerate(p.adj()):
            if p.Z[v] in sym:
                S.add((sym[p.Z[v]], len(near), sum(p.Z[u] == 1 for u in near)))
    return S, back, n


def ask4(S, by, up=True):
    key = {e: (v if up else -v) for e, v in by.items()}
    inv = {v: e for e, v in key.items()}
    X = [(key[e], d, h) for e, d, h in S]
    return {v: {(inv[a], d, h) for a, d, h in board(X, v, (0, 0, 0))} for v in ("order", "geometry", "statistics")}


def c4b():
    """what an atom may have round it: asked for from the shelf, and from all 23 that valence allows"""
    S, back, n = round_it()
    R = rule23()
    if MUT == "valence":
        R = R | {("C", 3, 3)}
    out = {"lists on the shelf, come back whole": (n, back), "allowed by valence": len(R), "on the shelf": len(S & R),
           "on the shelf, not allowed": sorted(S - R), "missing": sorted(R - S)}
    for nm, T, by, up in (("shelf, by hands", S, HANDN, True), ("shelf, by place", S, PLACE, True),
                          ("shelf, by place, down", S, PLACE, False), ("all 23, by hands", R, HANDN, True)):
        for v, a in ask4(T, by, up).items():
            j = {}
            for x in a:
                j[judge(x)] = j.get(judge(x), 0) + 1
            out["%s, %s" % (nm, v)] = {"asked": len(a), **dict(sorted(j.items()))}
    o = ask4(S, HANDN)
    out["shelf, by hands, the boxes"] = {v: sorted(a) for v, a in o.items()}
    return out


def c4c():
    """does the code refuse a thing that can't be"""
    en, co = module("encl", D68 / "encode_labels.py"), module("code939", D68 / "code_939.py")
    Z, b = [2] + [1] * 5, [(0, k) for k in range(1, 6)]
    w = en.encode_body(Z, b)
    z, c = en.decode_body(w)
    p = co.Piece(); p.Z, p.strong = list(Z), list(b)
    try:
        bits, order = co.write(p)
        new = co.same(p, co.read(bits), order)
    except Exception as e:
        new = type(e).__name__
    return {"helium with five hydrogens, old code: read back": sorted(z) == sorted(Z) and len(c) == 5, "939's code": new}


def c4d():
    """the doubtful lists by a sum: energy over the lightest parts beside, in kJ/mol (under nought: holds), and whether
    it stayed whole when it was let go"""
    return {k: v for k, v in sums().items() if k.startswith("stand ")}


# ------------------------------------------------------------------ c5: the plan's own table
PLAN = {"1.1": (1, 1), "c(n)": (1, 1), "2.3": (1, 1), "1.2": (1, 1), "2.1": (0.65, 1), "5.1": (1.25, 2.3), "7.1": (0.30, 3.5),
        "z(n)": (1, 1), "a(n)": (1, 1)}


def net(m, k):
    """a full net of m strengths by k weights, and for each rule the places where the list holds"""
    A = [0.3 * (1.6 / 0.3) ** (i / (m - 1)) for i in range(m)]
    W = [0.5 * (4 / 0.5) ** (i / (k - 1)) for i in range(k)]
    return A, W


def places():
    return {n: p if MUT != "plan" or n != "2.1" else (1, 1) for n, p in PLAN.items()}


def c5():
    """the plan's places: how many pairs of amounts, which place is gone with its row; then made-up full nets"""
    L = places()
    P = sorted(set(L.values()))
    gone = [n for n, p in L.items() if Tab([q for m, q in L.items() if m != n]).code(p) is None]
    out = {"pairs of amounts": len(P), "gone with their row": gone}
    for m, k in ((4, 4), (6, 6)):
        A, W = net(m, k)
        tot, yes, back, wrong, near = 0, 0, 0, 0, 0
        for bound in (0.2, 0.4, 0.8, 1.6):
            hold = {(a, w): a * a * w >= bound for a in A for w in W}
            X = [p for p, h in hold.items() if h]
            for p, h in hold.items():
                T = Tab([q for q in X if q != p])
                r = T.code(p)
                says = r is not None and T.voice("order", (0, 1))(r)
                tot += 1
                yes += h
                back += h and says
                wrong += (not h) and says
                D = {q: abs(A.index(q[0]) - A.index(p[0])) + abs(W.index(q[1]) - W.index(p[1])) for q in hold if q != p}
                N = [q for q, e in D.items() if e == min(D.values())]
                near += sum(hold[q] == h for q in N) / len(N)
        out["net %d by %d" % (m, k)] = {"places": tot, "hold": yes, "asked back": back, "asked wrongly": wrong,
                                        "right, program": round((tot - yes - wrong + back) / tot, 2),
                                        "right, nearest row": round(near / tot, 2)}
    return out


def c5b():
    """added after rung 1 was seen: which combination strength^p × weight^q leaves a table whole?  The law is known:
    strength of a join goes as p = 2, q = 1, length as -1, -1; 4 by 4 net, steps that don't fit each other"""
    out = {}
    for nm, (P, Q) in {"strength of a join": (2, 1), "length": (-1, -1), "shaking over strength": (0, 0.5)}.items():
        win = []
        for (m, k) in ((4, 4), (6, 6)):
            A, W = net(m, k)
            z = {(a, w): a ** P * w ** Q for a in A for w in W}
            good = []
            for p, q in ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (3, 2), (2, 3), (1, -1), (2, -1), (1, -2)):
                X = sorted({(round(a ** p * w ** q, 9), round(z[a, w], 9)) for a in A for w in W})
                if len({x[0] for x in X}) < len(X):                  # one cause with two readings: it doesn't settle it
                    continue
                if any(not Tab(X).asks("order", f) for f in ((0, 0), (0, 1))):
                    good.append((p, q))
            win.append(good)
        out[nm] = {"4 by 4": win[0], "6 by 6": win[1]}
    return out


PARTS = {"c0": c0, "c1": c1, "c1i": c1i, "c1j": c1j, "c20": c20, "c2w": c2w, "c2g": c2g, "c3": c3, "c4a": c4a, "c4b": c4b, "c4c": c4c,
         "c4d": c4d, "c5": c5, "c5b": c5b}
C2 = list(TABLES) + ["H three in one"]
WHOLE = ("order", "geometry", "statistics")


def holds(n, r):
    """the answers as they came out.  Forecasts that missed are in the page; nothing here was bent to fit them"""
    get = lambda k: [r[k][v] for v in WHOLE]
    if n == "c0":
        return r["comparisons"] > 2000 and r["differ"] == r["order differs from algebra"] == 0
    if n == "c1":
        a = [[60, 9, 3.11], [60, 21, 2.48], [60, 0, 0.0]]
        return get("1a length") == get("1c sum") == get("1d pace") == a and [x[:2] for x in get("1b strength")] == [[74, 9], [74,
            19], [30, 0]] and (r["1e pace, even steps"]["gone with their row"], r["1e pace, even steps"]["readings"]) == (16, 19) \
            and get("1f ridge over warmth") == [[0, 9], [0, 12], ["silent"] * 2] and get("1g three by pairs") == [[0, 28], [0, 31],
            [0, 22]] and [x[0] for x in get("1h three together")] == [53, 19, 19] and \
            [x[0] for x in get("1h, one scale turned")] == [28, 19, 19] and get("1h, put in one column")[0][0] == 0
    if n == "c1i":
        return list(r.values()) == [31, 31, 31, 31, 267, 216]
    if n == "c1j":
        return [r[k] for k in r][:7] == [[23, 21, 21, 23], [23, 0, 0, 23], [21, 19, 19, 21], [21, 13, 13, 21], [23, 21, 21, 23],
                                         [23, 10, 4, 0], [23, 15, 15, 23]] and list(r.values())[7] == ("UNDECIDED", 3)
    if n == "c20":
        return r["lengths, angles checked"] == [46, 12] and not r["over 3 in 100 or 2 degrees"]
    if n == "c2w":
        v = list(r.values())
        return [sum(a[0] > a[2] for a in q) for q in v[:4]] == [4, 0, 0, 4] and all(a < b for a, b in v[4])
    if n == "c2g":
        return r["wrong"] == {"order": 0, "geometry": 0} and r["back"] == {"order": 7, "geometry": 6}
    if n == "c3":
        h, a, b, m, s = r.values()
        return all(4 * x == y for x, y in h.values()) and set(a.values()) == {6} and set(b.values()) == {0} and \
            set(m.values()) == {276} and s == {"rows": 176, "back": 176, "other readings asked beside it": 188}
    if n == "c4a":
        q = [r[k]["odd number of hands"] for k in list(r)[2:]]
        return r["rows"] == 51 and r["rule and search differ"] == 0 and q == [224, 70, 0, 0, 0, 0]
    if n == "c4b":
        q = lambda k: [r["%s, %s" % (k, v)]["asked"] for v in WHOLE]
        return r["allowed by valence"] == 23 and r["lists on the shelf, come back whole"] == (34, 34) and q("shelf, by hands") == [
            9, 9, 4] and q("shelf, by place") == [23, 11, 4] and q("shelf, by place, down") == [22, 11, 4] and \
            all(r["all 23, by hands, " + v] == {"asked": 5, "open hand": 5} for v in WHOLE)
    if n == "c4c":
        return set(r.values()) == {True}
    if n == "c4d":
        w = {k[6:]: (float(v[0]), v[2]) for k, v in r.items()}
        return all(w[k][0] < -200 and w[k][1] == "whole" for k in ("NH4+", "OH3+", "CH5+", "CH3", "NH2", "OH", "CO")) and \
            w["NH4"][0] > 10 and w["NH4"][1] == "whole" and w["OH3"][1] == w["CH5"][1] == "apart"
    if n == "c5":
        a, b = r["net 4 by 4"], r["net 6 by 6"]
        return r["pairs of amounts"] == 4 and r["gone with their row"] == ["2.1", "5.1", "7.1"] and \
            (a["asked back"], a["asked wrongly"], b["asked back"], b["asked wrongly"]) == (21, 0, 57, 0)
    return [v["6 by 6"] for v in r.values()] == [[(2, 1)], [(1, 1)], [(0, 1)]]


def lotcheck():
    """for the broken copy 'lot': the lengths, 4 classes, 40 shufflings; as good at most 1 in 20"""
    return row2("A length", 4, "numbers", 40, True)["readings shuffled, as good, in 100"] <= 5


BROKEN = {"turn": "c1", "quick": "c0", "law": "c1", "peek": "c1", "gate": "c1j", "hull": "c0", "pairs": "c0", "slip": "c20",
          "near": "c2w", "lot": None, "metre": "c3", "place": "c3", "odd": "c4a", "valence": "c4b", "plan": "c5"}


def show(n, r):
    print("\n%s  %s" % (n, (PARTS[n].__doc__ if n in PARTS else "")))
    for k, v in r.items():
        print("  %s: %s" % (k, v))


def flat(v):
    return ", ".join("%s %s" % q for q in v.items()) if isinstance(v, dict) else str(v)


def main(a):
    global MUT
    assert hashlib.md5((OUT / "QUESTIONS-1043.md").read_bytes()).hexdigest() == ASKED_BEFORE, "the questions were changed"
    if "--selftest" in a:
        bad = 0
        for n, f in PARTS.items():
            t = time.time()
            ok = holds(n, f())
            bad += not ok
            print("%s %s (%.1f s)" % (n, "holds" if ok else "FAILS", time.time() - t))
        return bad
    if "--mutants" in a:
        left = 0
        for m, n in BROKEN.items():
            test = (lambda: holds(n, PARTS[n]())) if n else lotcheck
            sound = test()
            MUT = m
            try:
                caught = not test()
            except (KeyError, IndexError, ValueError, ZeroDivisionError):
                caught = True
            MUT = None
            left += not (sound and caught)
            print("%s (%s): %s" % (m, n or "c2", "caught" if sound and caught else "sound copy FAILS" if not sound else "NOT caught"))
        print("%d broken copies, %d not caught" % (len(BROKEN), left))
        return left
    tries = int(a[a.index("--tries") + 1]) if "--tries" in a else 300
    only = int(a[a.index("--version") + 1]) if "--version" in a else None
    if "--hide" in a:                                                # the long one, kept: one table, one version, one line
        nm = next(q for q in C2 if q[0] == a[a.index("--hide") + 1])
        with open(OUT / "HIDE-1043.tsv", "a", encoding="utf-8") as h:
            for k, v in c2(nm, tries, False, only).items():
                h.write("\t".join([nm, k] + ["%s: %s" % (x, flat(y)) for x, y in v.items()] + ["tries: %d" % tries]) + "\n")
        return 0
    if "--tsv" in a:
        src = {"c20": "computed (B3LYP) against READ and recalled", "c4d": "computed (B3LYP, def2-SVPD)"}
        with open(OUT / "CYPHER-1043.tsv", "w", encoding="utf-8") as h:
            h.write("part\twhat\tvalue\tlabel\n")
            for n, f in PARTS.items():
                for k, v in f().items():
                    h.write("\t".join((n, str(k), flat(v), src.get(n, "exact (a count)"))) + "\n")
            for l in open(OUT / "HIDE-1043.tsv", encoding="utf-8"):
                q = l.rstrip("\n").split("\t")
                h.write("\t".join(("c2", q[0] + "; " + q[1], "; ".join(q[2:]), "computed on measured values")) + "\n")
        return 0
    for n in ([a[a.index("--part") + 1]] if "--part" in a else PARTS):
        t = time.time()
        if n in PARTS:
            show(n, PARTS[n]())
        else:
            nm = next(q for q in C2 if q[0] == n)
            show(nm, c2(nm, tries, False, only))
        print("  (%.1f s)" % (time.time() - t))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
