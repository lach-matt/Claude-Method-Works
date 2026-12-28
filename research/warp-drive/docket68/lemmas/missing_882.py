#!/usr/bin/env python3
"""Item 882: the missing half of the count, put to the cypher program.  Runs everything again from the coders' tables.

  (no flag)    write MISSING-882.tsv        --selftest   m1 to m16 against the pinned answers, and against both programs
  --show       print the same lines         --mutants    a broken copy for each check; every one has to be caught
  --tables D   where codea/ and codeb/ lie (else $R882, else ../cypher-missing-2026-12-28)

The four tables are read as the coders left them; one cell of codeb's second table is both occupied and possible (the
neutrons' own) and is read as occupied, as its coder says.  A1, A2, B1, B2 are the tables.  Both programs are read only.
Stdlib only.  Every flag takes under a minute."""
import csv
import importlib.util
import itertools
import math
import os
import random
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3] / "tools" / "cypher.py"
COLLAB = HERE.parents[4] / "warp-theory-collaboration"
MUT = None
FILES = {"A1": "codea/coding1.tsv", "A2": "codea/coding2.tsv", "B1": "codeb/coding1.tsv", "B2": "codeb/coding2.tsv"}
LANG = ("algebra", "geometry", "information", "order", "statistics")
STATE = {"occupied": 0, "possible": 1, "shut": 2}
_cache = {}


def where():
    said = sys.argv[sys.argv.index("--tables") + 1] if "--tables" in sys.argv else os.environ.get("R882")
    for d in (said, HERE.parent / "cypher-missing-2026-12-28"):
        if d and (Path(d) / FILES["A1"]).exists():
            return Path(d)
    raise SystemExit("the coders' tables aren't here: give --tables DIR")


def load(k):
    """axes; rows (entry, state, cell); state of each cell; occupied; claimed (not shut); cells of each entry"""
    if k not in _cache:
        raw = list(csv.reader(open(where() / FILES[k], encoding="utf-8"), delimiter="\t"))
        axes = raw[0][2:-1]
        rows = [(int(r[0]), r[1], tuple(map(int, r[2:-1]))) for r in raw[1:] if r]
        st = {}
        for _, s, c in rows:
            if c not in st or STATE[s] < STATE[st[c]]:
                st[c] = s
        ent = {}
        for e, s, c in rows:
            if s != "shut":
                ent.setdefault(e, set()).add(c)
        _cache[k] = dict(axes=axes, rows=rows, st=st, occ=sorted(c for c in st if st[c] == "occupied"),
                         ok=sorted(c for c in st if st[c] != "shut"), ent=ent,
                         shut=sorted(c for c in st if st[c] == "shut"))
    return _cache[k]


def count(k, c):
    """the count C in that coding's own scale: its sign, or its step"""
    v = {"A1": lambda: c[1], "A2": lambda: c[0], "B1": lambda: c[4], "B2": lambda: c[4] - c[5]}[k]()
    return -v if MUT == "sign" else v


def charge(k, c):
    return {"A1": lambda: c[0], "A2": lambda: c[1], "B1": lambda: c[3], "B2": lambda: c[3]}[k]()


def place(k, c):
    return {"A1": c[3:], "A2": c[2:], "B1": c[:3], "B2": c[:3]}[k]


def twin(k, c):
    """the same place, every count turned"""
    if MUT == "twin":
        return c[:-1] + (c[-1] + 1,)
    return {"A1": lambda: (-c[0], -c[1], -c[2]) + c[3:], "A2": lambda: (-c[0],) + c[1:],
            "B1": lambda: c[:3] + (-c[3], -c[4]), "B2": lambda: c[:3] + (-c[3], -c[4], -c[5])}[k]()


def half(k, e):
    """an entry's cells for the missing half: no charge over, the count below nought"""
    return sorted(c for c in load(k)["ent"].get(e, ()) if count(k, c) < 0 and charge(k, c) == 0)


# ------------------------------------------------------------------ the five languages, own code
def alph(X):
    return [sorted({c[i] for c in X}) for i in range(len(X[0]))]


def ranked(X):
    """each scale's values replaced by their rank among those seen, as cypher.py reads a table"""
    r = [{v: i for i, v in enumerate(a)} for a in alph(X)]
    return lambda c: tuple(m[v] for m, v in zip(r, c))


def in_hull(p, P):
    if p in P:
        return True
    rel = [(a - p[0], b - p[1]) for a, b in P]
    for v in rel:
        for n in ((v[1], -v[0]), (-v[1], v[0])):
            s = [n[0] * w[0] + n[1] * w[1] for w in rel]
            if min(s) >= 0 and min(w[0] * v[0] + w[1] * v[1] for w, t in zip(rel, s) if t == 0) > 0:
                return False
    return True


def asks(X, c):
    """which languages ask for the cell c from the rows X (a row is always asked for)"""
    D, out = len(c), []
    if any(c[i] not in {x[i] for x in X} for i in range(D)) and MUT != "unseen":
        return ()                                      # no language reaches a value that no row has: both programs
    prs = list(itertools.combinations(range(D), 2))
    if all(any(y[j] <= c[j] and y[i] >= c[i] for y in X) for i in range(D) for j in range(D) if i != j):
        out += ["algebra", "order"]                    # the two give one answer in every run: m2
    if all(any(y[i] == c[i] and y[j] == c[j] for y in X) for i, j in (prs[:1] if MUT == "stat" else prs)):
        out.append("statistics")
    if all(in_hull((c[i], c[j]), {(y[i], y[j]) for y in X}) for i, j in prs):
        out.append("geometry")
    low = [y for y in X if all(a <= b for a, b in zip(y, c))]
    if low and tuple(map(max, zip(*low))) == c:
        out.append("information")
    return tuple(sorted(out))


def turns(X):
    """every way to turn the scales round, one by one; a scale with one value has nothing to turn"""
    A = alph(X)
    free = [i for i in range(len(A)) if len(A[i]) > 1]
    for m in itertools.product((1, -1), repeat=len(free)):
        f = [1] * len(A)
        for i, s in zip(free, m):
            f[i] = s
        yield f


def loose(X):
    """empty cell -> language -> in how many turnings it is asked for; and the number of turnings"""
    X, out, T = sorted(set(X)), {}, list(turns(X))
    for f in T:
        Y = [tuple(a * s for a, s in zip(c, f)) for c in X]
        for c in itertools.product(*alph(X)):
            if c not in X:
                for l in asks(Y, tuple(a * s for a, s in zip(c, f))):
                    out.setdefault(c, Counter())[l] += 1
    return out, len(T)


def strict(got, n):
    return sorted(c for c, v in got.items() if all(v[l] == n for l in LANG))


def openness(X):
    """E, the cells asked for and not there: the mean over the five languages and all turnings"""
    got, n = loose(X)
    return F(sum(sum(v.values()) for v in got.values()), 5 * n)


def rank_corr(a, b):
    def rk(v):
        s = sorted(v)
        return [(s.index(x) + len(s) - 1 - s[::-1].index(x)) / 2 for x in v]
    a, b = rk(a), rk(b)
    m, n = sum(a) / len(a), sum(b) / len(b)
    va, vb = sum((x - m) ** 2 for x in a), sum((x - n) ** 2 for x in b)
    return sum((x - m) * (y - n) for x, y in zip(a, b)) / math.sqrt(va * vb) if va * vb else 0.0


# ------------------------------------------------------------------ the checks; each gives a dict of answers
def m1():
    """the tables, against the numbers in the coders' own pages"""
    out = {}
    for k in FILES:
        n = Counter(load(k)["st"].values())
        out[k] = (n["occupied"], n["possible"], n["shut"])
    of = {s: {c for _, t, c in load("B2")["rows"] if t == s} for s in STATE}
    out["B2 both"] = tuple(sorted(of["occupied"] & of["possible"]))
    return out


def m3():
    """the measured cells alone: strict asks, loose asks, empty cells within the values seen, half cells among them"""
    out = {}
    for k in FILES:
        t = load(k)
        X = t["ok"] if MUT == "occupied" else t["occ"]
        got, n = loose(X)
        box = math.prod(map(len, alph(X))) - len(X)
        given = [len([c for c in itertools.product(*alph(X)) if c not in X and l in asks(X, c)]) for l in LANG]
        ours = {place(k, c) for c in t["occ"]}
        out[k] = dict(E=tuple(given), strict=len(strict(got, n)), loose=len(got), empty=box, turnings=n,
                      half_entries=tuple(e for e in range(4, 18) if any(c in got for c in half(k, e))),
                      away=sum(place(k, c) not in ours and not any(place(k, c)[-1] == p[-1] for p in ours) for c in got))
    return out


def m4():
    """no language in any turning asks for a value that no row has"""
    rng, bad, n = random.Random(882), 0, 0
    for _ in range(300):
        D = rng.randint(3, 5)
        X = sorted({tuple(rng.choice((0, 2, 3)) for _ in range(D)) for _ in range(rng.randint(2, 7))})
        i = rng.randrange(D)
        c = list(rng.choice(X))
        c[i] = rng.choice((-1, 1, 4))
        for f in turns(X):
            n += 1
            bad += bool(asks([tuple(a * s for a, s in zip(x, f)) for x in X], tuple(a * s for a, s in zip(c, f))))
    return dict(tried=n, asked=bad)


def m5():
    """hide each measured entry: its cell alone, then its cell and every trace; strict and loose"""
    out = {}
    for k in FILES:
        t = load(k)
        for e in (1, 2, 3, 9):
            mine = [c for f, s, c in t["rows"] if f == e and s == "occupied"]
            if not mine:
                continue
            c = mine[0]
            X = [x for x in t["occ"] if x != c or MUT == "hide"]
            got, n = loose(X)
            v = got.get(c, {}) if MUT != "hide" else dict.fromkeys(LANG, n)
            out[k, e] = (len(v), n, all(v.get(l, 0) == n for l in LANG))
    t = load("A1")
    c = (0, 1, 1, 0, 0)                                # the neutrons again, with what fell in hidden too
    got, _ = loose([x for x in t["occ"] if x[1:3] != (1, 1) or x[0] == 1])
    out["A1", "2 and 9"] = len(got.get(c, {}))
    return out


def kin(k, c):
    """an electron's trace: charge below nought with the count below nought, or its opposite, at any place"""
    if k == "A1":
        return c[:3] in ((-1, -1, 0), (1, 1, 0))
    if k == "A2":
        return c[1] == 1 and c[0] < 0
    if k == "B1":
        return c[3:] == (-1, -1)
    return c[3:] in ((-1, 0, 1), (1, 0, -1))


def m6():
    """the possible cells counted as rows too: hidden cells asked back; forbidden cells asked for all the same"""
    out = {}
    for k in FILES:
        t = load(k)
        el = next(c for e, _, c in t["rows"] if e == 3)
        bare = [c for c in t["ok"] if not kin(k, c) and c != el]
        out[k] = dict(electron=len(asks([c for c in t["ok"] if c != el], el)), no_trace=len(asks(bare, el)),
                      others={e: len(asks([x for x in t["ok"] if x != c], c)) for e, s, c in t["rows"]
                              if s == "occupied" and e != 3},
                      forbidden=(sum(len(asks(t["ok"], c)) == 5 for c in t["shut"]), len(t["shut"])))
    return out


def votes(k, drop=(), mix=None, bounds=True):
    """each entry left out whole: how many languages the rest gives its half cells, in the mean"""
    t, out = load(k), {}
    ent = {e: sorted(v) for e, v in t["ent"].items()}
    if not bounds:                                     # the shut cells count as possible ones
        ent = {e: sorted({c for f, _, c in t["rows"] if f == e}) for e in ent}
    if mix is not None:                                # the count's own axes shuffled among the rows
        ax = {"A1": (1,), "A2": (0,), "B1": (4,), "B2": (4, 5)}[k]
        flat = [(e, c) for e in sorted(ent) for c in ent[e]]
        vals = [tuple(c[i] for i in ax) for _, c in flat]
        mix.shuffle(vals)
        ent = {}
        for (e, c), v in zip(flat, vals):
            c = list(c)
            for i, x in zip(ax, v):
                c[i] = x
            ent.setdefault(e, []).append(tuple(c))
    cut = lambda c: tuple(x for i, x in enumerate(c) if i not in drop)
    for e in range(4, 18):
        h = half(k, e)
        if h:
            rest = sorted({cut(c) for f in ent if f != e for c in ent[f]})
            out[e] = sum(len(asks(rest, cut(c))) for c in h) / len(h)
    return out


def m7():
    """votes for each entry, against a plain count of the other entries that lie in the same place"""
    out = {}
    for k in FILES:
        t, v = load(k), votes(k)
        n = {}
        for e in v:
            here = {place(k, c) for c in half(k, e)}
            n[e] = sum(any(place(k, c) in here for c in t["ent"][f]) for f in t["ent"] if f != e)
        out[k] = dict(votes={e: round(x, 2) for e, x in v.items()}, plain=n,
                      r=round(rank_corr(list(v.values()), [n[e] for e in v]), 2))
    return out


def m8():
    """is the turned cell asked for more than the unturned one?  (same, more, less)"""
    out = {}
    for k in FILES:
        t, n = load(k), [0, 0, 0]
        for e in range(4, 18):
            rest = sorted(set().union(*(v for f, v in t["ent"].items() if f != e)))
            for c in half(k, e):
                a, b = len(asks(rest, c)), len(asks(rest, twin(k, c)))
                n[0 if a == b else 1 if a > b else 2] += 1
        out[k] = tuple(n)
    return out


def m9(tries=100):
    """shuffled tables: how often the electron's cell is there, or asked for by all five, all the same"""
    out = {}
    for k in FILES:
        t, rng, hit = load(k), random.Random(7), 0
        el = next(c for e, _, c in t["rows"] if e == 3)
        cols = [list(z) for z in zip(*[c for c in t["ok"] if c != el])]
        for _ in range(tries):
            for z in cols:
                if MUT != "shuffle":
                    rng.shuffle(z)
            Y = sorted(set(zip(*cols)))
            hit += el in Y or len(asks(Y, el)) == 5
        out[k] = hit
    return out


def m10():
    """the kinder way: which cell, put in, leaves the index least open?  known charges first, then the half"""
    out = {}
    for k in FILES:
        t = load(k)
        sg = (lambda c: (c[1] == 1) * ((c[0] > 0) - (c[0] < 0))) if k == "A2" else (lambda c: charge(k, c))
        row = {}
        for e, s in ((3, -1), (1, 1)):
            true = next(c for f, _, c in t["rows"] if f == e)
            X = [c for c in t["occ"] if c != true]
            cand = [c for c in t["ok"] if sg(c) == s]
            g = {c: openness(X + [c]) for c in cand}
            row[e] = (1 + sum(g[c] < g[true] for c in cand), sum(g[c] == g[true] for c in cand), len(cand))
        seen = [{y[i] for y in t["occ"]} for i in range(len(t["axes"]))]
        g, near = {}, {}
        for e in range(4, 18):
            for c in half(k, e):
                g[e] = min(g.get(e, F(10 ** 6)), openness(t["occ"] + [c]))
                near[e] = max(near.get(e, 0), sum(c[i] in seen[i] for i in range(len(seen)) if MUT != "near" or i))
        row["half"] = tuple(e for e in g if g[e] == min(g.values()))
        row["nearest"] = tuple(e for e in near if near[e] == max(near.values()))
        out[k] = row
    return out


def m11(tries=20):
    """the count's axis dropped, or shuffled: is the order of the entries the same as before? (rank correlation)"""
    out = {}
    for k in FILES:
        v = votes(k)
        d = votes(k, drop={"A1": (1, 2), "A2": (0,), "B1": (4,), "B2": (4, 5)}[k])
        rng = random.Random(3)
        s = [votes(k, mix=rng) for _ in range(tries if k != "B2" else 5)]
        base = [v[e] for e in v]
        out[k] = (round(rank_corr(base, [d[e] for e in v]), 2),
                  round(sum(rank_corr(base, [x[e] for e in v]) for x in s) / len(s), 2))
    return out


# ------------------------------------------------------------------ plain books: units of 1e-10 a grain of old light
INF = F(10 ** 9)
P, N, E_ = F(53, 10), F(7, 10), F(53, 10)
SHEET = {1: "P0", 2: "P0", 3: "P0", 4: "P1", 5: "P1", 6: "P5", 7: "P1", 8: "P1", 9: "P3", 10: "P2", 11: "P4", 12: "P5",
         13: "P6", 14: "P7", 15: "P8", 16: "P9", 17: "P5"}
OURS = ("P0", "P1", "P2", "P3", "P4")                  # P9 is another moment: lines end on what is there now


def room(e, bounds=True):
    """least and most count an entry may hold"""
    if e in (11, 17):
        return F(0), F(0)                              # bears none of the three
    if bounds and e == 4:
        return -F(5, 100) * 10 ** 10, F(5, 100) * 10 ** 10
    if bounds and e == 9 and MUT != "nine":
        return F(0), F(1, 100)                         # over, under 1e-12
    return -INF, INF                                   # 13's heavies are bounded (m13); its neutrinos aren't


def m12():
    """who could hold the half alone; who is needed; for the light kept to our sheet, and running in the bulk"""
    out = {}
    seen = P - E_ + (N if MUT != "neutrons" else 0)
    for law in ("kept", "bulk"):
        for b in (True, False):
            own = [e for e in range(4, 18) if (SHEET[e] in OURS if law == "kept" and MUT != "kept" else True)
                   and (SHEET[e] != "P9" or MUT == "past")]
            R = {e: room(e, b) for e in own}
            alone = tuple(e for e in own if R[e][0] <= -seen <= R[e][1])
            needed = tuple(e for e in own if not (sum(R[f][0] for f in own if f != e) <= -seen
                                                  <= sum(R[f][1] for f in own if f != e)))
            out[law, "bounds" if b else "no bounds"] = dict(alone=alone, needed=needed)
    out["the half"] = -seen
    el = [e for e in range(4, 18) if SHEET[e] in OURS and any(charge("A1", c) for c in load("A1")["ent"][e])]
    out["charge, electron hidden"] = dict(amount=-P, where="our sheet", may_hold=tuple(el))
    out["count, neutron hidden"] = P - E_
    return out


def m13():
    """amounts"""
    heavies, dark = P + N, F(54, 10)
    share = N / heavies
    top = [dark * heavies * F(w, 100) * share / N for w in (4, 8)]
    return dict(neutron_share=round(float(share), 3), sharper=float(F(5, 100) * 10 ** 10 / N),
                beside_like_us=tuple(round(float(x), 2) for x in top),
                all_neutrinos=float(N) * 1e-10 / (9 / 11), hot_rule=round(float(heavies * F(79, 28)), 1))


def solved(rows, want):
    """does the row 'want' follow from the equations?  exact elimination"""
    def rank(M):
        M, r = [list(map(F, x)) for x in M], 0
        for c in range(len(M[0])):
            p = next((i for i in range(r, len(M)) if M[i][c]), None)
            if p is None:
                continue
            M[r], M[p] = M[p], M[r]
            for i in range(len(M)):
                if i != r and M[i][c]:
                    f = M[i][c] / M[r][c]
                    M[i] = [x - f * y for x, y in zip(M[i], M[r])]
            r += 1
        return r
    return rank(rows) == rank(rows + [want])


def books():
    """name -> (what is known, what is asked)"""
    k = {"electrons, nothing else may hold charge": ([(1, 0, 0), (0, 0, 1), (1, -1, 0)], (0, 1, 0)),
         "electrons, charge may lie past our light too": ([(1, 0, 0), (1, -1, 1)], (0, 1, 0)),
         "the half, taken in one lump": ([(1, 0, 0), (0, 0, 1), (1, 1, 0)], (0, 1, 0)),
         "kept: at home unseen": ([(1, 0, 0), (1, 1, 1)], (0, 1, 0)),
         "kept: past our light": ([(1, 0, 0), (1, 1, 1)], (0, 0, 1)),
         "bulk: at home": ([(1, 0, 0, 0), (1, 1, 1, 1)], (0, 1, 0, 0)),
         "bulk: in the bulk": ([(1, 0, 0, 0), (1, 1, 1, 1)], (0, 0, 1, 0)),
         "bulk: on other sheets": ([(1, 0, 0, 0), (1, 1, 1, 1)], (0, 0, 0, 1)),
         "bulk, home read by its lines: on other sheets": ([(1, 0, 0, 0), (1, 1, 1, 1), (0, 1, 0, 0)], (0, 0, 0, 1)),
         "bulk, home read by its lines: all that is away": ([(1, 0, 0), (1, 1, 1), (0, 1, 0)], (0, 0, 1))}
    if MUT == "book":
        k = {n: (r[1:], w) for n, (r, w) in k.items()}
    return k


def m14():
    """does each asked number follow from the equations?  plain elimination; m2 asks the program the same"""
    return {n: solved(r, w) for n, (r, w) in books().items()}


def m15():
    """a fifth table, my own and NOT blind, made to help the program: charge; light 0, heavy 1; where (0 seen, 1 unseen
    at home, 2 the bulk, 3 another sheet); the count that is over.  The opposites and the neutrino go in as kinds that
    are known, with nothing over."""
    kinds = {"proton": (1, 1, 0, 1), "neutron": (0, 1, 0, 1), "electron": (-1, 0, 0, -1), "its opposite": (1, 0, 0, 0),
             "proton's": (-1, 1, 0, 0), "neutron's": (0, 1, 0, 0), "neutrino": (0, 0, 1, 0)}
    got, n = loose([c for k, c in kinds.items() if k != "electron" or MUT == "own"])
    whole, _ = loose(list(kinds.values()))
    away = [c for c in whole if c[2] > 1]
    return {"electron asked by": len(got.get(kinds["electron"], {})), "an electron with nothing over, by":
            len(got.get((-1, 0, 0, 0), {})), "strict": len(strict(got, n)), "loose": len(got),
            "with it back, away": len(away), "home unseen, below nought, by": len(whole.get((0, 0, 1, -1), {})),
            "loose, with it back": len(whole)}


def m16():
    """without the bounds: whose votes change; how like the order stays; the electron's own votes then"""
    out = {}
    for k in FILES:
        t, v, w = load(k), votes(k), votes(k, bounds=MUT == "bounds")
        el = next(c for e, _, c in t["rows"] if e == 3)
        out[k] = dict(changed=tuple(e for e in v if abs(v[e] - w[e]) > .01),
                      r=round(rank_corr([v[e] for e in v], [w[e] for e in v]), 2),
                      electron=len(asks([c for c in t["st"] if c != el], el)))
    return out


CHECKS = [m1, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15, m16]


# ------------------------------------------------------------------ against both programs (m2)
def m2():
    rep = {}
    sp = importlib.util.spec_from_file_location("cy882", REPO)
    cy = importlib.util.module_from_spec(sp)
    sys.modules["cy882"] = cy
    sp.loader.exec_module(cy)
    sys.path.insert(0, str(COLLAB))
    from computational import cypher_binding as cb
    ops = dict(algebra=cy.op_algebra, geometry=cy.op_geometry, information=cy.op_information, order=cy.op_order,
               statistics=cy.op_statistics)
    rng, bad, same, n, gap = random.Random(1), 0, 0, 0, 0
    jobs = [load(k)["occ"] for k in FILES] + [load(k)["ok"] for k in ("A1", "A2", "B1")]
    jobs += [sorted({tuple(rng.randint(0, 3) for _ in range(D)) for _ in range(rng.randint(2, 9))})
             for D in (3, 4, 5) for _ in range(12)]
    for number, X in enumerate(jobs):
        r = ranked(X)
        ix = cy.Index("x", [str(i) for i in range(len(X[0]))], X)
        sets = {l: {tuple(ix.decode[i][v] for i, v in enumerate(c)) for c in f(ix, {})[0]} for l, f in ops.items()}
        same += sets["algebra"] == sets["order"]
        for c in itertools.product(*alph(X)):
            n += 1
            theirs = tuple(sorted(l for l in LANG if c in sets[l]))
            bad += theirs != asks([r(x) for x in X], r(c))
            gap += number < 4 and theirs != asks(X, c)      # ranks among the seen, or the declared steps: the same here
    rep["cypher.py: cells, differing"] = (n, bad)
    rep["measured tables: ranks or steps, differing"] = gap
    rep["algebra is order, in"] = (same, len(jobs))

    def binding(axes, sure, maybe, pop):
        src = lambda c: dict(edition="item 882", locator="table", generator="missing_882", coding=c)
        return {"schema": "cypher-binding/0.3", "name": "i882", "predicate": "demanded-by-other-rows",
                "coordinates": list(axes), "value_order": dict(zip(axes, alph(pop))),
                "population": {"cells": [list(c) for c in pop], "source": "box"},
                "rows": [{"cell": list(c), "source": "sure"} for c in sure]
                + [{"cell": list(c), "source": "maybe"} for c in maybe],
                "sources": {"box": src("exact"), "sure": src("exact"), "maybe": src("uncertain")}, "roster": "33.1",
                "options": {"statistics_order": 2}, "invariant_degree": 1}
    verdicts = Counter()
    for k in FILES:
        t = load(k)
        may = [c for c in t["ok"] if c not in t["occ"]]
        cells = sorted({c for e in range(4, 18) for c in half(k, e)})
        for c in cells if k != "B2" else random.Random(2).sample(cells, 8):
            r = cb.evaluate(binding(t["axes"], t["occ"], may, t["ok"]), list(c))
            verdicts["half", str(r["binary"])] += 1
        el = next(c for e, _, c in t["rows"] if e == 3)
        r = cb.evaluate(binding(t["axes"], [c for c in t["occ"] if c != el], may, t["ok"]), list(el))
        verdicts["electron", str(r["binary"])] += 1
        bad += tuple(r["admits"]["all_rows"]) != asks([c for c in t["ok"] if c != el], el)
    rep["the other program's verdicts"] = dict(verdicts)
    agree = {}
    for name, (eqs, want) in books().items():
        d, b = len(want), 2 if len(want) == 3 else 1
        rows = {tuple(sum(a * e[i] for a, e in zip(m, eqs)) for i in range(d))
                for m in itertools.product(range(-3, 4), repeat=len(eqs))}
        rows = sorted(r for r in rows if max(map(abs, r)) <= b and r != want)
        box = list(itertools.product(range(-b, b + 1), repeat=d))
        r = cb.evaluate(binding([str(i) for i in range(d)], rows, [], box), list(want))
        agree[name] = r["binary"] is True
    rep["equations: the program says fixed"] = agree
    rep["differing in all"] = bad
    return rep


# ------------------------------------------------------------------ pinned answers, broken copies, output
def pins():
    """name -> (check, what must hold)"""
    same = lambda d, f: all(f(d[k]) for k in FILES)
    return {
        "m1 the tables are the coders' own": (
            m1, lambda r: r == {"A1": (4, 63, 19), "A2": (4, 95, 39), "B1": (3, 38, 21), "B2": (3, 199, 65),
                                "B2 both": ((4, 1, 1, 0, 1, 0),)}),
        "m3 strict: none; loose: every empty cell within the values seen": (
            m3, lambda r: same(r, lambda x: x["strict"] == 0 and x["loose"] == x["empty"] and x["away"] == 0)
            and [r[k]["empty"] for k in FILES] == [20, 12, 3, 21]
            and [r[k]["half_entries"] for k in FILES] == [(5, 7, 8), (4, 5, 8), (), (4, 5, 7, 8)]),
        "m4 never a value unseen": (m4, lambda r: r["asked"] == 0 and r["tried"] > 2000),
        "m5 electron and proton never asked back": (
            m5, lambda r: all(r[k, e][0] == 0 for k in FILES for e in (1, 3)) and r["A1", 2][0] == 4
            and [r[k, 2][0] for k in ("A2", "B1", "B2")] == [0, 0, 0] and r["A1", "2 and 9"] == 0
            and not any(v[2] for v in r.values() if isinstance(v, tuple))),
        "m6 possible cells as rows": (
            m6, lambda r: [r[k]["electron"] for k in FILES] == [2, 5, 0, 0] and same(r, lambda x: x["no_trace"] < 5)
            and [r[k]["forbidden"] for k in FILES] == [(1, 19), (19, 39), (1, 21), (13, 65)]),
        "m7 votes go by how many share the place": (m7, lambda r: [r[k]["r"] for k in FILES] == [.93, .86, .82, .72]),
        "m8 turned and unturned alike": (
            m8, lambda r: [r[k] for k in FILES] == [(24, 1, 1), (36, 0, 2), (13, 0, 1), (67, 4, 12)]),
        "m9 shuffled": (m9, lambda r: r == {"A1": 1, "A2": 97, "B1": 0, "B2": 90}),
        "m10 the kinder way says home": (
            m10, lambda r: [r[k][3] for k in FILES] == [(1, 3, 9), (1, 1, 13), (1, 1, 6), (17, 5, 31)]
            and same(r, lambda x: set(x["half"]) <= {4, 5, 7, 8} and set(x["half"]) <= set(x["nearest"]))
            and [r[k]["nearest"] for k in FILES] == [(5, 7, 8), (4, 5, 8), (4, 5, 7, 8), (4, 5, 7, 8)]),
        "m11 the count's axis": (m11, lambda r: same(r, lambda x: x[0] > .5)),
        "m12 the books": (
            m12, lambda r: r["kept", "bounds"] == dict(alone=(4, 5, 7, 8, 10), needed=())
            and r["bulk", "bounds"] == dict(alone=(4, 5, 6, 7, 8, 10, 12, 13, 14, 15), needed=())
            and r["kept", "no bounds"]["alone"] == (4, 5, 7, 8, 9, 10) and r["the half"] == F(-7, 10)
            and r["charge, electron hidden"]["may_hold"] == (10,) and r["count, neutron hidden"] == 0),
        "m13 amounts": (m13, lambda r: r["neutron_share"] == .117 and 7e8 < r["sharper"] < 7.2e8
                        and r["beside_like_us"] == (.22, .43) and r["hot_rule"] == 16.9),
        "m14 equations": (m14, lambda r: [int(v) for v in r.values()] == [1, 0, 1, 0, 0, 0, 0, 0, 0, 1]),
        "m15 my own table, not blind": (
            m15, lambda r: list(r.values()) == [0, 3, 0, 18, 0, 3, 29]),
        "m16 without the bounds": (
            m16, lambda r: [r[k]["changed"] for k in FILES] == [(4, 6), (6,), (), (12,)]
            and [r[k]["electron"] for k in FILES] == [4, 5, 0, 5] and same(r, lambda x: x["r"] >= .93)),
    }


def selftest():
    ok = 0
    P_ = pins()
    for name, (f, want) in P_.items():
        r = f()
        good = bool(want(r))
        ok += good
        print("ok  " if good else "FAIL", name, "" if good else r)
    if REPO.exists() and COLLAB.exists():
        r = m2()
        good = (r["differing in all"] == 0 == r["measured tables: ranks or steps, differing"]
                and r["algebra is order, in"][0] == r["algebra is order, in"][1]
                and not any(k[1] == "True" for k in r["the other program's verdicts"])
                and r["equations: the program says fixed"] == m14())
        print("ok  " if good else "FAIL", "m2 both programs give what the own code gives", r)
        ok += good
        print("%d of %d" % (ok, len(P_) + 1))
        return 0 if ok == len(P_) + 1 else 1
    print("%d of %d; the programs aren't here, m2 NOT RUN" % (ok, len(P_)))
    return 0 if ok == len(P_) else 1


BROKEN = {"occupied": "m3", "unseen": "m4", "hide": "m5", "stat": "m6", "sign": "m7", "twin": "m8", "shuffle": "m9",
          "near": "m10", "nine": "m12", "kept": "m12", "past": "m12", "neutrons": "m12", "book": "m14",
          "own": "m15", "bounds": "m16"}


def mutants():
    global MUT
    P_, caught = pins(), 0
    for mut, at in BROKEN.items():
        MUT = mut
        f, want = next(v for n, v in P_.items() if n.split()[0] == at)
        try:
            alive = bool(want(f()))
        except (KeyError, IndexError, ValueError, ZeroDivisionError) as x:
            alive = False
        MUT = None
        caught += not alive
        print("caught" if not alive else "ALIVE ", mut, at)
    print("%d of %d caught" % (caught, len(BROKEN)))
    return 0 if caught == len(BROKEN) else 1


def lines():
    out = [("part", "table", "what", "answer")]
    for f in CHECKS:
        out.append((f.__name__, "all", "about", " ".join(f.__doc__.split())))
        for k, v in f().items():
            tab, what = (k if isinstance(k, tuple) else (k if k in FILES else "all", "" if k in FILES else k))
            if isinstance(v, dict):
                for a, b in v.items():
                    out.append((f.__name__, tab, ("%s %s" % (what, a)).strip(), b))
            else:
                out.append((f.__name__, tab, what, v))
    return ["\t".join(str(x) for x in r) for r in out]


def main():
    if "--selftest" in sys.argv:
        return selftest()
    if "--mutants" in sys.argv:
        return mutants()
    text = "\n".join(lines()) + "\n"
    if "--show" in sys.argv:
        print(text, end="")
    else:
        (HERE.parent / "MISSING-882.tsv").write_text(text, encoding="utf-8")
        print("MISSING-882.tsv: %d lines" % text.count("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
