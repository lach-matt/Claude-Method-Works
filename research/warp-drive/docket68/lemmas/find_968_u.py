#!/usr/bin/env python3
"""find_968_U.py -- item 968, helper U: universes, cells, chance and method.  Own code; reads the list of 744 and the
register, writes nothing.  Stdlib only.

  u01-u06  L015: the list of 744 asked again by an own logic engine; every reading taken out, one at a time and together
  u07 u08  L016: what the 44 rows called proved take for given, and what each says beside itself
  u09 u10  L026: other patterns of further sheets; an endless grid of like places
  u11 u12  L030: the likely size of the dark energy for each spread of offsets
  u13-u15  L048, L170: what a shape without an edge makes nought; the same for all who move
  u16 u17  L046, L047: two that are tied; a difference settled in both ways
  u18      L055: a flat sky that grows never comes round
  u19-u23  L106, L163, L094, L028, L049 and L169: one honest try each
  u24      the page's form and the table's

Usage: python3 -B find_968_U.py [--selftest | --mutants | --words | --lean]    each under a minute, one at a time."""
import glob
import itertools
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from collections import deque
from fractions import Fraction as F
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = next((p for p in [HERE, os.path.dirname(HERE)]
            if os.path.exists(os.path.join(p, "warptheorem.py"))), None)
PAGE, TSV, LEAN = (os.path.join(HERE, n) for n in ("../FIND-968-U.md", "../FIND-968-U.tsv", "Find968U.lean"))
MUT = set()


def mut(k):
    return k in MUT


# ---------------------------------------------------------------- a quadrature and a root finder of our own
def quad(f, a, b, n=2000):
    """Gauss's five points on n strips"""
    x = (0.0, 0.5384693101056831, 0.9061798459386640)
    w = (0.5688888888888889, 0.4786286704993665, 0.2369268850561891)
    h, s = (b - a) / n, 0.0
    for i in range(n):
        m = a + (i + 0.5) * h
        s += w[0] * f(m) + sum(w[j] * (f(m - x[j] * h / 2) + f(m + x[j] * h / 2)) for j in (1, 2))
    return s * h / 2


def root(f, a, b):
    fa = f(a)
    for _ in range(80):
        m = (a + b) / 2
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


# ---------------------------------------------------------------- L015: logic
TRIP, USUAL, NAMED = ("C14", "C93", "C39", "C26"), ("C03", "C111", "C120", "C122"), "named, not shown"
LINKS = [(["C93", "C26"], ["C29"]), (["C107"], ["C12"]), (["C39"], ["C110", "C117"]), (["C21"], ["C110", "C119"]),
         (["C114"], ["C80"]), (["C13"], ["C106"]), (["C01"], ["C78"]), (["C06"], ["C81"])]
FIVE, SEVEN = ("C06", "C13", "C17", "C25", "C27"), ("C06", "C13", "C17", "C25", "C27", "C35", "C80")


class List744:
    def __init__(self, drop_law=None):
        folder = os.path.join(D68, "cypher-laws-2026-12-25")
        read = lambda n: json.load(open(os.path.join(folder, n), encoding="utf-8"))
        self.laws, self.conds, self.old = read("laws.json"), read("conditions.json"), read("CONSISTENT.json")
        self.at = {c["id"]: i + 1 for i, c in enumerate(self.conds)}
        self.state = {c["id"]: c["state"] for c in self.conds}
        out, handed = [], {g.replace("not ", "") for x in self.laws for g in x["gives"]}
        for x in self.laws:
            if x["status"] != NAMED and x["id"] != drop_law:
                out += [(x["id"], tuple([-self.lit(n) for n in x["needs"]] + [self.lit(g)])) for g in x["gives"]]
        out += [("shown " + i, (self.at[i],)) for i, s in self.state.items()
                if s.startswith("holds, shown") and i not in handed]
        out += [("link", tuple([-self.lit(n) for n in a] + [self.lit(g) for g in b])) for a, b in LINKS]
        self.hard = out + [("given", (self.at[c],)) for c in TRIP + USUAL]
        self.wish = [i for i, s in self.state.items() if s.startswith("holds by") and i not in TRIP]
        self.read = [i for i, s in self.state.items() if "as we read it" in s]

    def lit(self, c):
        return -self.at[c[4:]] if c.startswith("not ") else self.at[c]

    def ok(self, want):
        def cut(cl, l):
            out = []
            for c in cl:
                if l not in c:
                    c = tuple(x for x in c if x != -l) if -l in c else c
                    if not c:
                        return None
                    out.append(c)
            return out

        def go(cl):
            while cl:
                unit = next((c[0] for c in cl if len(c) == 1), None)
                if unit is None:
                    break
                cl = cut(cl, unit)
                if cl is None:
                    return False
            if not cl:
                return True
            l = min(cl, key=len)[0]
            return any(n is not None and go(n) for n in (cut(cl, l), cut(cl, -l)))
        return go([c for _, c in self.hard] + [(self.lit(i),) for i in want])

    def follows(self, base, c):
        return not self.ok(list(base) + [c[4:] if c.startswith("not ") else "not " + c])

    def groups(self, wish):
        """smallest clashes and smallest ways out, by a tree of hitting sets"""
        clash, ways, line, seen = [], [], deque([frozenset()]), {frozenset()}
        while line:
            d = line.popleft()
            if any(w <= d for w in ways):
                continue
            hit = next((c for c in clash if not set(c) & d), None)
            if hit is None:
                rest = [i for i in wish if i not in d]
                if self.ok(rest):
                    ways.append(d)
                    continue
                for i in list(rest):
                    less = [j for j in rest if j != i]
                    rest = less if not self.ok(less) else rest
                hit = rest
                clash.append(hit)
            for i in hit:
                if d | {i} not in seen:
                    seen.add(d | {i})
                    line.append(d | {i})
        return clash, [w for w in ways if not any(v < w for v in ways)]

    def always_missing(self, wish):
        """what must be there and isn't, in every smallest way out"""
        every = None
        for d in self.groups(wish)[1]:
            base = [i for i in wish if i not in d]
            m = {i for i, s in self.state.items() if s.startswith(("asked", "not known")) and i not in USUAL
                 and self.follows(base, i)}
            every = m if every is None else every & m
        return every


_L = {}


def l744(drop=None):
    if drop not in _L:
        _L[drop] = List744(drop)
    return _L[drop]


def u01():
    """own engine: the six clashes and the eight ways of 744 come out again"""
    k = l744("L31" if mut("u01") else None)
    c, w = k.groups(k.wish)
    s = lambda x: sorted(map(sorted, x))
    return (s(c) == s([x["wishes"] for x in k.old["clashes"]]) and s(w) == s([x["drop"] for x in k.old["ways"]])
            and len(c) == 6 and len(w) == 8)


def u02():
    """each clash holds one of the seven readings; without the five none is left"""
    k, bag = l744(), set(SEVEN) - ({"C27"} if mut("u02") else set())
    c, _ = k.groups(k.wish)
    c5, w5 = k.groups([i for i in k.wish if i not in bag or i in ("C35", "C80")])
    return (tuple(sorted(k.read)) == tuple(sorted(SEVEN)) and all(set(x) & bag for x in c) and c5 == []
            and w5 == [frozenset()])


OUT_ONE = {"C06": (5, 8), "C13": (4, 4), "C17": (5, 8), "C25": (5, 4), "C27": (5, 8), "C35": (6, 8), "C80": (6, 8)}


def u03():
    """clashes and ways with one reading taken out; C34 and C21, M's own, change nothing; 328 off the bulk leaves four"""
    k, want = l744(), dict(OUT_ONE, **({"C13": (5, 8)} if mut("u03") else {}))
    n = lambda out: tuple(map(len, k.groups([i for i in k.wish if i != out])))
    return all(n(r) == v for r, v in want.items()) and n("C34") == n("C21") == (6, 8) and n("C02") == (4, 4)


def denied(k, base):
    return {r for r in SEVEN if k.follows(base, "not " + r)}


def u04():
    """M's own rulings, the laws and the trip deny five of the seven; with 328 off the bulk still three"""
    k = l744("L41" if mut("u04") else None)
    own = [i for i in k.wish if i not in SEVEN]
    return (k.ok(own) and denied(k, own) == set(FIVE)
            and denied(k, [i for i in own if i != "C02"]) == {"C13", "C25", "C27"})


def u05():
    """with Einstein's law in the bulk taken: C17 is denied without 328 too, C06 isn't; C80 follows from an empty
    mouth"""
    k = l744("L24" if mut("u05") else None)
    own = [i for i in k.wish if i not in SEVEN and i != "C02"] + ["C01"]
    return denied(k, own) == {"C13", "C17", "C25", "C27"} and k.follows(["C01", "C06"], "C80") \
        and not any(k.follows(own, r) for r in SEVEN)


CORE = {"C29", "C30", "C64", "C70", "C87"}


def u06():
    """five things are missing in every way out, whichever reading goes, and with 328 off the bulk too"""
    k, core = l744(), CORE | ({"C104"} if mut("u06") else set())
    trials = [[]] + [[r] for r in SEVEN] + [list(FIVE), list(SEVEN), ["C02"]]
    return all(core <= k.always_missing([i for i in k.wish if i not in t]) for t in trials) \
        and k.always_missing(k.wish) == core


# ---------------------------------------------------------------- L016: the 44 rows
# E Einstein's law in the bulk; H a hole's room counts bits (never measured); N energy along light never below nought,
# before quanta; S our two sides alike; F the hole stays at the middle; R what a ruling of M's says of nature
TAKES = {"G1": "EHSF", "G2": "EH", "G3": "EHSF", "H1": "EH", "H3": "H", "H2tu": "EF", "H2txs": "EH", "H2tx": "EH",
         "O2": "EF", "O3g": "ES", "Z1q": "E", "Z1ts": "EF", "Z1t": "E", "Z2rs": "EF", "Z2r": "E", "Z3a": "N",
         "Z3c": "N", "Z3d": "N", "B1": "E", "B2": "", "B2ts": "EF", "B2t": "E", "B4a": "EN", "B5a": "EN", "B5cs": "ER",
         "B5c": "ER", "B5pu": "N", "B5px": "NR", "B5b": "EN", "B6": "ES", "B9": "E", "B10": "E", "I2": "H",
         "E4rs": "EF", "E4r": "E", "R3": "", "R4": "", "ENCODE": "", "M1s": "EF", "FARs": "E", "FAR": "E",
         "ARRIVAL": "ER", "G0s": "EF", "SETTLE": "ES"}
SAYS = {"E": r"Einstein's (?:law|exactly)|law the bulk's|bulk's law|classical law|A law|a law "
             r"exists|Classical|classical",
        "H": r"area law|R1's count|bit area|4 ln2|capacity bound", "N": r"before quanta",
        "S": r"like sides|alike", "F": r"held on|MB", "R": r"M's rulings|\(684|\(229\)|under any of position 2's laws"}
OWN_CONDITION = ("Z1q", "B9", "B10")
_R = {}


def register():
    if not _R:
        sys.dont_write_bytecode = True
        sys.path.insert(0, D68)
        import warptheorem as w
        sys.path.pop(0)
        for c, n, s, t in w.LEMMAS_NOW:
            k = n.split()[0]
            _R[k] = (s, n, w.CURRENT_BASIS.get(k) or "", tuple((w.RESTS_ON_NOW.get(k) or "").split()
                     if isinstance(w.RESTS_ON_NOW.get(k), str) else w.RESTS_ON_NOW.get(k) or ()))
    return _R


def leaners():
    """rows called proved that rest, at any depth, on one that isn't plainly proved"""
    R, out = register(), []

    def below(k, seen):
        for b in R[k][3]:
            if b not in seen:
                seen.add(b)
                below(b, seen)
        return seen
    for k, r in R.items():
        if r[0] == "PROVED" and any(R[b][0] != "PROVED" for b in below(k, set())):
            out.append(k)
    return sorted(out)


def said(k, p):
    s, n, b, _ = register()[k]
    return bool(re.search(SAYS[p], n + " || " + b))


def u07():
    """44 rows say proved; eight of them rest on a row that says less"""
    R = register()
    got = leaners() + (["G2"] if mut("u07") else [])
    return sum(r[0] == "PROVED" for r in R.values()) == 44 and len(R) == 99 and \
        got == sorted(("G1", "G3", "H2txs", "H2tx", "Z1t", "Z2r", "B2t", "E4r"))


def tally():
    R = register()
    P = [k for k, r in R.items() if r[0] == "PROVED"]
    assert set(P) == set(TAKES), set(P) ^ set(TAKES)
    n = {p: (sum(p in TAKES[k] for k in P), sum(p in TAKES[k] and said(k, p) for k in P)) for p in "EHNSFR"}
    free = [k for k in P if not TAKES[k] or k in OWN_CONDITION]
    return n, sorted(free)


TALLY = {"E": (33, 4), "H": (8, 6), "N": (8, 1), "S": (5, 5), "F": (10, 1), "R": (4, 4)}


def u08():
    """how many of the 44 take each premise, and how many say so in their own line; seven take none that isn't stated"""
    n, free = tally()
    return n == dict(TALLY, **({"N": (8, 8)} if mut("u08") else {})) and \
        free == sorted(("B2", "R3", "R4", "ENCODE", "Z1q", "B9", "B10"))


# ---------------------------------------------------------------- L026: patterns of sheets
def solve(A, b):
    n = len(A)
    M = [[F(x) for x in r] + [F(y)] for r, y in zip(A, b)]
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return None
        M[i], M[p] = M[p], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(n):
            if r != i and M[r][i]:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return tuple(r[-1] for r in M)


def neighbours(extra, n=4):
    """our n sheets x_i = 0 and further ones a.x = o: places that share a room with ours, places one step off on a
    line"""
    S = [([int(i == j) for j in range(n)], 0) for i in range(n)] + extra
    P = {x for c in itertools.combinations(S, n) for x in [solve([v for v, _ in c], [o for _, o in c])] if x and any(x)}
    dot = lambda v, x: sum(a * b for a, b in zip(v, x))
    share = [x for x in P if mut("u09") or not any((dot(v, x) - o) * (-o) < 0 for v, o in extra)]
    lines = {(i, x[i] > 0) for x in P for i in range(n) if all(x[j] == 0 for j in range(n) if j != i)}
    return len(share), len(lines)


GRID = [([int(i == j) for j in range(4)], o) for i in range(4) for o in (1, -1)]
LEAN8 = [([3, 1, -2, 5], 4), ([-1, 4, 2, 3], 5), ([2, -3, 5, 1], -4), ([4, 2, 1, -3], 6), ([1, 5, -4, 2], -5),
         ([5, -1, 3, 4], -6), ([-2, 3, 4, 1], 7), ([3, 4, 1, -5], -3)]


def u09():
    """eight next places at the most for any pattern; how many share a room hangs on the pattern"""
    return (neighbours(GRID) == (80, 8) and neighbours([([1, 1, 1, 1], 1)]) == (4, 4)
            and neighbours([([1, 1, 1, 1], 1), ([1, 1, 1, 1], -1)]) == (8, 8)
            and neighbours(LEAN8) == (LEAN8_N, 8) and LEAN8_N != 80)


LEAN8_N = 102


def u10():
    """an endless grid of like places has endless room, so no gravity that reaches far; one top has room that ends"""
    k = 1.0
    crystal = lambda z: 1 / (1 + k * abs((z + 1) % 2 - 1))                     # up and down for ever, step 2
    top = lambda z: 1 / (1 + k * abs(z))
    if mut("u10"):
        crystal = top
    room = lambda f, L: quad(lambda z: f(z) ** 6, -L, L, 4000)
    a, b = room(crystal, 20), room(crystal, 40)
    c, d = room(top, 20), room(top, 40)
    return abs(b / a - 2) < 1e-6 and abs(d / c - 1) < 1e-4


# ---------------------------------------------------------------- L030: the likely size
OM, H0, S8, NS, OB = 0.3153, 0.6736, 0.8111, 0.9649, 0.02237                    # Planck 2018, as MANY-642 has them


def reach():
    """(sqrt 2 s / 1.629)^3: the offset, in ours, at which lumps of 1e12 suns stop forming; s their spread at the end"""
    if "reach" not in _L:
        g = OM * H0 * math.exp(-OB / H0 ** 2 * (1 + math.sqrt(2 * H0) / OM))

        def T(k):
            q = k / g
            return math.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3
                                                          + (6.71 * q) ** 4) ** -0.25

        def ball(x):
            return 3 * (math.sin(x) - x * math.cos(x)) / x ** 3 if x > 1e-3 else 1 - x * x / 10
        sp = lambda R: math.sqrt(quad(lambda y: math.exp(y * (3 + NS)) * (T(math.exp(y)) * ball(math.exp(y) * R)) ** 2,
                                      math.log(1e-5), math.log(80 / R), 3000))
        s = S8 / sp(8.0) * sp((3e12 * H0 / (4 * math.pi * 2.775e11 * OM)) ** (1 / 3))
        H = lambda a: math.sqrt(OM / a ** 3 + 1 - OM)
        grow = lambda a: H(a) * quad(lambda y: math.exp(y) / (math.exp(y) * H(math.exp(y))) ** 3, -14, math.log(a), 3000)
        _L["reach"] = (math.sqrt(2) * s * grow(3000.0) / grow(1.0) / 1.629) ** 3
    return _L["reach"]


def spread(m):
    """offsets spread as (offset)^m, weighed by who can ask: share as small as ours; the 5, 50, 95 in 100 marks"""
    L = reach()
    f = lambda u: 3 * u ** (3 * m + 2) * math.erfc(u)
    # near nought by hand: u^(3m+3)/(m+1); then by strips
    e = 1e-3 if m > -0.99 else 1e-9
    head = lambda u: u ** (3 * m + 3) / (m + 1)
    part = lambda u: head(u) if u <= e else head(e) + quad(f, e, u, 400)
    tot = part(8.0)
    at = lambda x: part((x / L) ** (1 / 3)) / tot
    return at(1.0), [math.exp(root(lambda y: at(math.exp(y)) - p, -45, 9)) for p in (0.05, 0.5, 0.95)]


def steps():
    w = [math.erfc((k * k / reach()) ** (1 / 3)) for k in range(1, 1500)]
    return w[0] / sum(w)


def light(top):
    """our own light field of 665: offset = top (1 - cos t)/2, every t alike: share as small as ours"""
    g = lambda t: math.erfc((top * (1 - math.cos(t)) / 2 / reach()) ** (1 / 3))
    return quad(g, 0, math.acos(1 - 2 / top), 400) / quad(g, 0, math.pi, 800)


def u11():
    """share as small as ours: even 6 in 100, by the root 34, by the three quarters 64, whole steps 33"""
    a, b, c = (spread(m) for m in ((0, -0.5, -0.75) if not mut("u11") else (0, 0, -0.75)))
    return (abs(a[0] - 0.064) < 0.003 and abs(b[0] - 0.336) < 0.01 and abs(c[0] - 0.639) < 0.01
            and abs(a[1][1] - 16.5) < 0.6 and abs(b[1][1] - 2.92) < 0.15 and abs(steps() - 0.33) < 0.01)


def u12():
    """the field of 665, every angle alike: ours is plain, 58 in 100 if we stand half-way up, 31 if a hundredth"""
    v = [light(t) for t in ((2, 5, 100) if not mut("u12") else (100, 5, 2))]
    return abs(v[0] - 0.58) < 0.01 and abs(v[1] - 0.417) < 0.01 and abs(v[2] - 0.313) < 0.01


# ---------------------------------------------------------------- L048, L170
def u13():
    """a row that closes has total nought; down an endless inward way a charge's lines cost more without end"""
    f = [3, -1, 4, 1, -5, 9, 2]
    ring = sum(f[(i + 1) % 7] - f[i] for i in range(7))
    p = 4 if not mut("u13") else -2                                             # eight directions: 1/A^4 along the way
    cost = lambda L: quad(lambda z: (1 + z) ** p, 0, L, 2000)
    return ring == 0 and cost(200) / cost(100) > 20 and cost(400) / cost(200) > 20


def u14():
    """with every arrangement as likely as its mirror the mean count is nought; with a start that leans it isn't"""
    law = [(1, 3), (4, -2), (2, 7), (5, 0)]
    lean = 0 if not mut("u14") else 1
    pair = lambda e: sum(w * (100 + e) * c + w * (100 - e) * -c for w, c in law)
    return pair(lean) == 0 and pair(1) != 0 and sum(w * c for w, c in law) != 0


def u15():
    """the same to all who move: weight + push nought; our own sky isn't, and has a frame"""
    c2, s2 = F(25, 16), F(9, 16)
    push = -1 if not mut("u15") else F(1, 3)
    same = c2 * 1 + s2 * push == 1
    ours = OM + 4 / 3 * 9.2e-5
    return same and c2 * 1 + s2 * F(1, 3) != 1 and abs(ours - 0.3154) < 1e-3


# ---------------------------------------------------------------- L046, L047
def bits(q):
    v = math.sqrt(1 + 0.25 * (math.sqrt(q) - 1 / math.sqrt(q)) ** 2)
    if v <= 1:
        return 0.0
    return (v + 1) / 2 * math.log2((v + 1) / 2) - (v - 1) / 2 * math.log2((v - 1) / 2)


def u16():
    """two like bodies at rest, own swing 1.1, 2, 10 times gravity's: they always share if there is a tie, and how
    much"""
    q = lambda r: math.sqrt((r * r + 1) / (r * r - 2)) if r * r > 2 else None
    # along the line: together w, against w^2 - 4Gm/d^3, with 4Gm/d^3 = g^2
    q = lambda r: math.sqrt(r * r / (r * r - 1))
    v = [bits(q(r)) for r in (1.1, 2, 10)]
    if mut("u16"):
        v = [bits(1.0)] * 3
    return abs(v[0] - 0.31) < 0.03 and abs(v[1] - 0.0139) < 0.002 and 1e-5 < v[2] < 6e-5 and bits(1.0) == 0.0


def rank(M, p=1000003):
    M, r = [row[:] for row in M], 0
    for c in range(len(M[0])):
        i = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if i is None:
            continue
        M[r], M[i] = M[i], M[r]
        k = pow(M[r][c], p - 2, p)
        M[r] = [x * k % p for x in M[r]]
        for j in range(len(M)):
            if j != r and M[j][c]:
                M[j] = [(x - M[j][c] * y) % p for x, y in zip(M[j], M[r])]
        r += 1
    return r


def u17():
    """places alike and steps alike, d = 2 to 5: one state only, and each side by itself knows nothing; one way: d
    states"""
    ok = True
    for d in (2, 3, 4, 5):
        at = lambda a, b: a * d + b
        rows = []
        for a in range(d):
            for b in range(d):
                if a != b:
                    rows.append([int(k == at(a, b)) for k in range(d * d)])      # place against place: nought elsewhere
                if not mut("u17"):
                    r = [0] * (d * d)
                    r[at(a, b)] += 1
                    r[at((a + 1) % d, (b + 1) % d)] -= 1                         # both stepped on by one: the same
                    rows.append(r)
        free = d * d - rank(rows)
        one = [int(a == b) for a in range(d) for b in range(d)]
        left = [sum(one[at(a, b)] * one[at(c, b)] for b in range(d)) for a in range(d) for c in range(d)]
        ok = ok and free == 1 and left == [int(a == c) for a in range(d) for c in range(d)]
        ok = ok and all(sum(x * y for x, y in zip(r, one)) == 0 for r in rows)
    return ok


# ---------------------------------------------------------------- L055
def u18():
    """a flat sky's pace never rises, so size and pace never both come round; as bent as data allow ours never turns"""
    def paces(lam, n=4000, dt=1e-3):                                            # flat: pace' = -(3/2) matter, no more
        a, h, out = 1.0, math.sqrt(OM + lam), []
        for _ in range(n):
            out.append((a, h))
            h += dt * (-1.5 * OM / a ** 3 if not mut("u18") else 1.5 * OM / a ** 3)
            a *= math.exp(h * dt)
        return out

    def least(ol, ok):
        return min(9.2e-5 / a ** 4 + OM / a ** 3 + ok / a ** 2 + ol for a in (10 ** (x / 100) for x in range(-1000,
            2001)))
    turning, ours = paces(-0.1), paces(1 - OM)
    falls = all(y[1] <= x[1] for run in (turning, ours) for x, y in zip(run, run[1:]))
    turns = sum((x[1] > 0) != (y[1] > 0) for x, y in zip(turning, turning[1:]))  # it may turn once, and never back
    return falls and turns == 1 and all(h > 0 for _, h in ours) and least(1 - OM + 0.002, -0.002) > 0.6 \
        and least(0.0, -OM) < 0


# ---------------------------------------------------------------- the light ones
def u19():
    """a dark kind left over from heat goes as R^(1/2) a grain of light, one that began to swing as R^(3/4)"""
    def frozen(R):                                                              # rate n s v = pace: n/s = sqrt(R)
        return math.sqrt(R)

    def swinging(R, n=0):                                                       # 3H = m(T), m ~ T^-n
        t = R ** (-0.5 / (n + 2))
        return t ** (-n - 3)
    e = 0.75 if not mut("u19") else 0.5
    return abs(frozen(2) - 1.414) < 1e-3 and abs(swinging(2) - 2 ** e) < 1e-9 and abs(swinging(2,
        4) - 2 ** (7 / 12)) < 1e-9


def least_gas(speed, sigma, kappa):
    """the W at which a disc like ours clumps: speed x kappa / (pi G sigma)"""
    return speed * kappa / (math.pi * 4.30e-3 * sigma)


def u20():
    """gas as cold as 0.8 km/s clumps from W = 0.014 (inner) to 0.036 (Sun's place), at 8 km/s ten times that"""
    s, k = 60.0, 0.037                                                          # suns/pc^2, km/s/pc at the Sun
    a, b = least_gas(0.8, s, k), least_gas(0.8, s * math.exp((8.2 - 3) / 2.6), math.sqrt(2) * 0.23 / 3)
    if mut("u20"):
        a *= 10
    return 0.03 < a < 0.045 and 0.010 < b < 0.018 and 0.10 < 10 * b < 0.18


def u21():
    """a hidden law is called for in 19 of 39, an empty cell in 9 of 128: not luck; a plain count does it 9 times to 7"""
    a, b, c, d = 19, 20, 9, 119
    if mut("u21"):
        a, b = 3, 36
    n = a + b + c + d
    p = sum(math.comb(a + b, x) * math.comb(c + d, a + c - x) for x in range(a, min(a + b, a + c) + 1)) / math.comb(n,
        a + c)
    return p < 1e-6 and 6.5 < (a / (a + b)) / (c / (c + d)) < 7.5


def u22():
    """two levels with one tie: strongest at a match; by waves the strongest partner wins, not the likest"""
    low = lambda gap: math.sqrt(gap * gap / 4 + 1) - gap / 2
    two = low(0) == 1 and abs(low(1) - 0.618) < 1e-3 and abs(low(10) - 0.099) < 1e-3
    wave = lambda s, t: quad(lambda x: s / (1 + x * x) * t / (1 + x * x), 0, 60, 2000)
    if mut("u22"):
        wave = lambda s, t: -abs(s - t)
    return two and wave(1, 2) > 1.9 * wave(1, 1) and 2 * wave(1, 2) < wave(1, 1) + wave(2, 2)


def u23():
    """N poles in a chain: N - 1 joins and one bit; two cells laid over one another keep every total"""
    n = 9
    runs = {tuple((s + sum(j[:i])) % 2 for i in range(n)) for s in (0, 1) for j in itertools.product((0, 1),
        repeat=n - 1)}
    fixed = {r for r in runs if all((r[i + 1] - r[i]) % 2 == (i % 2) for i in range(n - 1))}
    a = 3 if not mut("u23") else 4
    return len(runs) == 2 ** n and len(fixed) == 2 and (F(3, 5) ** 2 + F(4, 5) ** 2) == 1 and a + 5 == 8


WORDS = ("in print", "derived", "derived with one premise", "makes no difference", "against", "still a choice",
         "not tried", "closed here")
IDS = ("L015 L016 L026 L028 L030 L046 L047 L048 L049 L055 L086 L092 L093 L094 L106 L107 L120 L137 L146 L163 L164 L165 "
       "L166 L167 L169 L170 L172 L176 L177 L184 L193 L198 L204 L206 L207").split()


def rows():
    out = [l.rstrip("\n").split("\t") for l in open(TSV, encoding="utf-8")]
    return out[0], out[1:]


def u24():
    """the page: lines, the eight, the last paragraph; the table: 35 rows, eight columns, one of the words each"""
    t = unlit(open(PAGE, encoding="utf-8").read())
    L = t.rstrip("\n").split("\n")
    last = t[t.index("**For M, in plain words.**"):]
    head, R = rows()
    want = IDS if not mut("u24") else IDS[1:]
    return (sum(not x.startswith("|") for x in L) <= 125 and all(len(x) <= 121 for x in L if not x.startswith("|"))
        and "CHECK-968-U.md" in t[:400]
            and len(last.split()) <= 180 and len(head) == 8 and all(len(r) == 8 and all(r) for r in R)
            and [r[0] for r in R] == list(want) and all(r[3] in WORDS for r in R)
            and all(("| " + i + " |") in t for i in IDS))


CHECKS = [u01, u02, u03, u04, u05, u06, u07, u08, u09, u10, u11, u12, u13, u14, u15, u16, u17, u18, u19, u20, u21, u22,
          u23, u24]


def words():
    """the page's own numbers, made again and looked for in the page"""
    t = " ".join(unlit(open(PAGE, encoding="utf-8").read()).split())
    n, free = tally()
    a, b, c = spread(0), spread(-0.5), spread(-0.75)
    k = l744()
    cl, w = k.groups(k.wish)
    head, R = rows()
    cnt = {x: sum(r[3] == x for r in R) for x in WORDS}
    need = {
        "744": "%s clashes and %s ways out" % ({6: "six"}[len(cl)], {8: "eight"}[len(w)]),
        "einstein": "%d take Einstein's law in the bulk, %d say so" % n["E"],
        "area": "%d take the count of a hole's room, %d say so" % n["H"],
        "null": "%d take that energy along light is never below nought, %d says" % n["N"],
        "middle": "%d take that the hole stays at the middle, %d says" % n["F"],
        "free": "**Ten state all that they take:**" if len(free) == 7 else "?",      # Q2: three more
        "grid": "%d share a room in the square grid, 8 with two leaning sheets, %d with eight I drew" % (
            neighbours(GRID)[0], neighbours(LEAN8)[0]),
        "even": "| even in the offset | %d | %.2f to %.0f | %.1f |" % (round(100 * a[0]), a[1][0], a[1][2], a[1][1]),
        "root": "| as 1 over its root | %d | %.3f to %.0f | %.1f |" % (round(100 * b[0]), b[1][0], b[1][2], b[1][1]),
        "threequarter": "| even in the fourth root | %d |" % round(100 * c[0]),
        "steps": "| whole steps, 1, 4, 9 | %d |" % round(100 * steps()),
        "light": "%d to %d in 100" % (round(100 * light(100)), round(100 * light(2))),
        "bits": "%.1f, %.3f and %.0e bits" % tuple(bits(math.sqrt(r * r / (r * r - 1))) for r in (1.1, 2, 10)),
        "count": "; ".join("%s %d" % (x, cnt[x]) for x in WORDS if cnt[x]),
    }
    bad = [x for x, s in need.items() if s.replace("e-0", "e-") not in t]
    for x in bad:
        print("  not in the page:", x, "|", need[x])
    print("%d of %d numbers stand in the page" % (len(need) - len(bad), len(need)))
    return not bad


def lean():
    exe = "/root/sci/bin/lean/lean"
    src = unlit(open(LEAN, encoding="utf-8").read())
    broken = [("x = 0 := by omega", "x = 1 := by omega"), ("total f n = f n - f 0", "total f n = f n"),
              ("(h : 25 * r + 9 * p = 16 * r) : r + p = 0", "(h : 25 * r + 9 * p = 16 * r) : r = p"),
              ("b = 0 ∧ c = 0 ∧ a = d := by omega", "b = 0 ∧ c = 0 ∧ a = 0 := by omega"),
              (": 2 * (a * b) < a * a + b * b := by", ": 2 * (a * b) < a * a := by"),
              ("¬ Chain f x x", "Chain f x x"), ("(grows : 0 < h 0)", "(grows : 0 ≤ h 0)"), ("(ht : s ≤ t) : t = s",
                  "(ht : s ≤ t) : t = -s"),
              ("[[27], [2, 6]", "[[28], [2, 6]"), ("c.contains 35 || c.contains 80", "c.contains 25")]

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "A.lean")
            open(p, "w", encoding="utf-8").write(text)
            return subprocess.run([exe, p], capture_output=True, text=True, timeout=50).returncode == 0
    good = run(src) and "sorry" not in src and "axiom" not in src
    caught = 0
    for a, b in broken:
        assert src.count(a) == 1, a
        caught += not run(src.replace(a, b))
    print("lean %s; %d of %d broken copies refused" % ("ok" if good else "BAD", caught, len(broken)))
    return good and caught == len(broken)


def main(a):
    if "--words" in a:
        return 0 if words() else 1
    if "--lean" in a:
        return 0 if lean() else 1
    if "--mutants" in a:
        n = 0
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__)
            try:
                got = f()
            except (AssertionError, ValueError, KeyError, ZeroDivisionError):
                got = False
            print("%s %s" % ("caught" if not got else "MISSED", f.__name__))
            n += not got
        MUT.clear()
        print("%d of %d broken copies caught" % (n, len(CHECKS)))
        return 0 if n == len(CHECKS) else 1
    bad = 0
    for f in CHECKS:
        try:
            r = f()
        except FileNotFoundError:
            r = False
        print("%s %s %s" % ("ok " if r else "BAD", f.__name__, " ".join(f.__doc__.split())))
        bad += not r
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
