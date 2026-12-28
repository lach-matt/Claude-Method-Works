#!/usr/bin/env python3
"""Item 885: a light of the count, put to the cypher program by honest tables of fields and of charges.

  (no flag)  print every part    --part f1  one part    --selftest  f1 to f10 against pinned answers
  --mutants  a broken copy each  --tsv  write CYPHER-FIELDS-885.tsv beside this file

Own code for the voices (bit sets), held against tools/cypher.py and the collaboration's cypher_binding.py (both read
only).  Stdlib only, python3.11 or later; every flag stays under a minute.  Facts: known physics as recalled; the
record's own particles from research/warp-drive/fundamental.py; M's own fields as the rulings 649 to 676 state them."""
import importlib.util
import itertools as it
import random
import sys
import time
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
COLLAB = REPO.parent / "warp-theory-collaboration"
MUT = None
V = ("order", "information", "geometry", "statistics")
QUICK = ("order", "geometry", "statistics")


def module(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


# ------------------------------------------------------------------ the voices, by their definitions
def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


@lru_cache(maxsize=None)
def hull(P, na, nb):
    """points of the na x nb grid inside the hull of the flat points P, by corners"""
    P = sorted(P)
    out = set(P)
    for p in it.product(range(na), range(nb)):
        if p in out:
            continue
        ok = any(_cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
                 and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]) for a, b in it.combinations(P, 2))
        if not ok:
            for a, b, c in it.combinations(P, 3):
                if _cross(a, b, c):
                    s = (_cross(a, b, p), _cross(b, c, p), _cross(c, a, p))
                    if min(s) >= 0 or max(s) <= 0:
                        ok = True
                        break
        if ok:
            out.add(p)
    return frozenset(out)


class Box:
    """the box of values seen in X, and what each voice asks for in it, as bit sets"""

    def __init__(self, X):
        self.X = X = sorted(set(X))
        self.d = d = len(X[0])
        self.vals = [sorted({x[i] for x in X}) for i in range(d)]
        self.rank = [{v: r for r, v in enumerate(a)} for a in self.vals]
        self.cells = list(it.product(*[range(len(a)) for a in self.vals]))
        self.at = {c: k for k, c in enumerate(self.cells)}
        self.has = [[0] * len(a) for a in self.vals]
        for k, c in enumerate(self.cells):
            for i, r in enumerate(c):
                self.has[i][r] |= 1 << k
        self.R = [self.code(x) for x in X]
        self.seen = 0
        for r in self.R:
            self.seen |= 1 << self.at[r]
        self.all = (1 << len(self.cells)) - 1

    def code(self, x):
        try:
            return tuple(m[v] for m, v in zip(self.rank, x))
        except KeyError:
            return None

    def bit(self, x):
        """the bit of a box; nought if one of its values is seen nowhere"""
        r = self.code(x)
        return 0 if r is None else 1 << self.at[r]

    def pair(self, i, j, good):
        m = 0
        for a, b in good:
            m |= self.has[i][a] & self.has[j][b]
        return m

    def voices(self, which=V):
        """{voice: [a bit set for each turning of the scales]}"""
        d, out = self.d, {}
        prs = list(it.combinations(range(d), 2))
        sizes = [len(a) for a in self.vals]
        shadow = {(i, j): frozenset((r[i], r[j]) for r in self.R) for i, j in prs}
        if "statistics" in which:
            m = self.all
            if d > 2:
                for (i, j), P in shadow.items():
                    m &= self.pair(i, j, P)
                out["statistics"] = [m]
        if "geometry" in which:
            m = self.all
            for (i, j), P in shadow.items():
                m &= self.pair(i, j, hull(P, sizes[i], sizes[j]))
            out["geometry"] = [m]
        if "order" in which:
            both = {}
            for (i, j), P in shadow.items():
                g = list(it.product(range(sizes[i]), range(sizes[j])))
                same = [(a, b) for a, b in g if any(x >= a and y <= b for x, y in P) and any(x <= a and y >= b for x, y
                                                                                              in P)]
                turn = [(a, b) for a, b in g if any(x >= a and y >= b for x, y in P) and any(x <= a and y <= b for x, y
                                                                                              in P)]
                both[i, j] = (self.pair(i, j, same), self.pair(i, j, turn))
            res = []
            for f in it.product((0, 1), repeat=d - 1):
                f = (0,) + f
                m = self.all
                for (i, j), t in both.items():
                    m &= t[f[i] ^ f[j]]
                res.append(m)
            out["order"] = res
        if "information" in which:
            res, n = [], len(self.R)
            le = [[sum(1 << k for k in range(n) if self.R[k][i] <= v) for v in range(sizes[i])] for i in range(d)]
            ge = [[sum(1 << k for k in range(n) if self.R[k][i] >= v) for v in range(sizes[i])] for i in range(d)]
            eq = [[a & b for a, b in zip(le[i], ge[i])] for i in range(d)]
            for f in it.product((0, 1), repeat=d):
                side, m = [ge[i] if f[i] else le[i] for i in range(d)], 0
                for k, c in enumerate(self.cells):
                    low = -1
                    for i in range(d):
                        low &= side[i][c[i]]
                    if low and all(low & eq[i][c[i]] for i in range(d)):
                        m |= 1 << k
                res.append(m)
            out["information"] = res
        return out


def ones(m):
    return bin(m).count("1")


# ------------------------------------------------------------------ the tables: fields
# hg: the gluon's reach, 1 by law (it has no rest weight), 0 as seen (never past a nucleus).  hv: does the Higgs act on
# the neutrino (not known).  own: M's fields 649, 660, 664, 676.  year: what was known then (recalled).
YEARS = {1960: ("photon", "W", "pion", "gravity"), 1980: ("photon", "W", "Z", "gluon", "gravity")}


def pick(rows, year):
    if year:
        rows = {k: v for k, v in rows.items() if k in YEARS[year]}
    else:
        rows.pop("pion", None)
    return rows


def A(hg=0, hv=0, own=0, year=0):
    """spin; felt by quarks, electron, neutrino (yes, no); by right hands too; reaches far"""
    r = {"photon": (1, 1, 1, 0, 1, 1), "W": (1, 1, 1, 1, 0, 0), "Z": (1, 1, 1, 1, 1, 0), "gluon": (1, 1, 0, 0, 1, hg),
         "gravity": (2, 1, 1, 1, 1, 1), "Higgs": (0, 1, 1, hv, 1, 0), "pion": (0, 1, 0, 0, 1, 0)}
    if own:
        r |= {"660": (0, 1, 1, 1, 1, 0), "664": (0, 0, 0, 0, 0, 1)}
    return pick(r, year)


def B(sg=1, hv=0, own=0, year=0):
    """spin; far; push +, pull -, nothing 0 between two neutrons, proton and electron, neutron and electron, two
    electrons, two neutrinos.  sg: what holds nuclei is the gluon (spin 1) or its rest, the pion (spin 0)"""
    r = {"photon": (1, 1, 0, -1, 0, 1, 0), "Z": (1, 0, 1, -1, 1, 1, 1), "gluon": (sg, 0, -1, 0, 0, 0, 0),
         "gravity": (2, 1, -1, -1, -1, -1, -1), "Higgs": (0, 0, -1, -1, -1, -1, -hv), "pion": (0, 0, -1, 0, 0, 0, 0)}
    if own:
        r |= {"660": (0, 0, -1, -1, -1, -1, -1), "664": (0, 1, 0, 0, 0, 0, 0)}
    return pick(r, year)


def C(grav=0, own=0):
    """the record's own particles: spin doubled, charge in thirds, colour, family; and gravity's quantum"""
    if str(REPO / "research/warp-drive") not in sys.path:
        sys.path.insert(0, str(REPO / "research/warp-drive"))
    import fundamental
    r = {str(p): tuple(c) for _, p, *c in fundamental.rows()}
    if grav:
        r["gravity"] = (4, 0, 1, 0)
    if own:
        r["660"] = (0, 0, 1, 0)
    return r


def D(hg=0, hq=0, own=0, year=0):
    """spin; far; a kept count behind it; made heavy by the Higgs; its own quanta feel it; it turns kinds into others.
    hq: the Higgs is made heavy by itself, or not so counted"""
    r = {"photon": (1, 1, 1, 0, 0, 0), "W": (1, 0, 0, 1, 1, 1), "Z": (1, 0, 0, 1, 1, 0), "gluon": (1, hg, 1, 0, 1, 1),
         "gravity": (2, 1, 1, 0, 1, 0), "Higgs": (0, 0, 0, hq, 1, 0), "pion": (0, 0, 0, 0, 1, 1)}
    if own:
        r |= {"660": (0, 0, 1, 0, 1, 0), "664": (0, 1, 0, 0, 1, 0)}
    return pick(r, year)


KINDS = {"uL": (1, 2, 0), "dL": (1, -1, 0), "uR": (1, 2, 1), "dR": (1, -1, 1), "eL": (0, -3, 0), "eR": (0, -3, 1),
         "vL": (0, 0, 0)}                                             # colour, charge in thirds, hand (0 left, 1 right)
HAND = {"vR": (0, 0, 1)}                                              # the neutrino's other hand, never seen


def E(hg=0, hv=0, hand=0, own=0, year=0, pt=1):
    """each row one field on one kind: spin; far; it turns the kind into another; the kind's colour, charge, hand"""
    K = KINDS | (HAND if hand else {})
    f = {"photon": ((1, 1, 0), [k for k in K if K[k][1]]), "Z": ((1, 0, 0), [k for k in K if k != "vR"]),
         "W": ((1, 0, 1), [k for k in K if k[1] == "L"]), "gluon": ((1, hg, 1), [k for k in K if K[k][0]]),
         "gravity": ((2, 1, 0), list(K)), "pion": ((0, 0, pt), [k for k in K if K[k][0]]),
         "Higgs": ((0, 0, 0), [k for k in K if K[k][1] or hv])}
    if own:
        f["660"] = ((0, 0, 0), [k for k in K if k != "vR"])
    return {(n, k): s + K[k] for n, (s, ks) in pick(f, year).items() for k in ks}


BODIES = {"pL": (1, 3, 0), "nL": (1, 0, 0), "pR": (1, 3, 1), "nR": (1, 0, 1), "eL": (0, -3, 0), "eR": (0, -3, 1),
          "vL": (0, 0, 0)}                                            # the kinds of 1960: proton, neutron, electron


def E60(pt=1):
    """E as of 1960, before quarks.  pt: the pion counted as turning proton into neutron (the charged), or not"""
    f = {"photon": ((1, 1, 0), ("pL", "pR", "eL", "eR")), "W": ((1, 0, 1), ("pL", "nL", "eL", "vL")),
         "gravity": ((2, 1, 0), tuple(BODIES)), "pion": ((0, 0, pt), ("pL", "nL", "pR", "nR"))}
    return {(n, k): s + BODIES[k] for n, (s, ks) in f.items() for k in ks}


ZS = {"uL": 1, "uR": -1, "dL": -1, "dR": 1, "eL": -1, "eR": 1, "vL": 1}


def E2(hg=0, hv=0):
    """E with the sign of what the kind carries of that field's charge, and every kind's opposite as a row too"""
    out = {}

    def put(n, s, k, a):
        c, q, h = KINDS[k]
        out[n, k, a] = s + (a, c, q, h)
        out[n, "~" + k, a] = s + (a if n in ("gravity", "Higgs") else -a, c, -q, 1 - h)
    for k, (c, q, _) in KINDS.items():
        if q:
            put("photon", (1, 1, 0), k, 1 if q > 0 else -1)
        put("Z", (1, 0, 0), k, ZS[k])
        if k[1] == "L":
            put("W", (1, 0, 1), k, 1 if k[0] in "uv" else -1)
        for a in (1, -1) if c else ():
            put("gluon", (1, hg, 1), k, a)
        put("gravity", (2, 1, 0), k, 1)
        if q or hv:
            put("Higgs", (0, 0, 0), k, 1)
    return out


def E3(hg=0, hv=0, fill=1, heavy=1):
    """E with a home: 0 our plane, 1 the bulk.  Gravity has both (656, 785); fill: 676's magnetism, light's own field
    in the bulk, felt by charges; heavy: 660's, which holds each kind.  649's (what it touches isn't stated) and 664's
    (no tie to matter) give no rows"""
    ch = [k for k in KINDS if KINDS[k][1]]
    f = {"photon": ((1, 1, 0, 0), ch), "Z": ((1, 0, 0, 0), list(KINDS)), "W": ((1, 0, 1, 0), [k for k in KINDS if k[1]
         == "L"]), "gluon": ((1, hg, 1, 0), [k for k in KINDS if KINDS[k][0]]), "gravity": ((2, 1, 0, 0), list(KINDS)),
         "gravity, bulk": ((2, 1, 0, 1), list(KINDS)), "Higgs": ((0, 0, 0, 0), list(KINDS) if hv else ch)}
    if heavy:
        f["660"] = ((0, 0, 0, 1), list(KINDS))
    if fill:
        f["676"] = ((1, 1, 0, 1), ch)
    return {(n, k): s + KINDS[k] for n, (s, ks) in f.items() for k in ks}


def F(hg=0, hv=0, sep=0, fill=1):
    """spin; far; home (0 our plane, 1 the bulk); felt by the electron; by the neutrino.  Needs M's own fields.
    sep: 649's field acts on matter or not (not stated); fill: 676's magnetism counted as felt by charges"""
    return {"photon": (1, 1, 0, 1, 0), "W": (1, 0, 0, 1, 1), "Z": (1, 0, 0, 1, 1), "gluon": (1, hg, 0, 0, 0),
            "gravity, leaked in": (2, 1, 0, 1, 1), "gravity": (2, 1, 1, 1, 1), "Higgs": (0, 0, 0, 1, hv),
            "649": (0, 0, 1, sep, sep), "660": (0, 0, 1, 1, 1), "664": (0, 1, 1, 0, 0), "676": (1, 1, 1, fill, 0)}


# ------------------------------------------------------------------ the tables: kept counts and charges
def P(ck=2, cf=2, co=0, fk=0, count=1, light=0):
    """how well kept (2 always, 1 but for the hot rule, 0 not); its field (0 none seen, 1 short, 2 far); sums nought
    without the neutrino's other hand; with it; broken by the hot rule; forgotten by holes.
    cf, co: colour's field far by law or short as seen; forgotten or not.  fk: families' kinds kept, or not"""
    r = {"charge": (2, 2, 1, 1, 0, 0), "weight and motion": (2, 2, 1, 1, 0, 0), "turning": (2, 2, 1, 1, 0, 0),
         "colour": (2, cf, 1, 1, 0, co), "weak seat": (0, 1, 1, 1, 0, 1), "heavies": (1, 0, 0, 0, 1, 1),
         "lights": (1, 0, 0, 0, 1, 1), "families' kinds": (fk, 0, 1, 1, 0, 1), "count": (ck, 0, 0, 1, 0, 1)}
    if not count:
        r.pop("count")
    return r


SIGN = {"charge": (1, 1, -1, -1, -1, -1, 0), "Z": (1, -1, -1, 1, -1, 1, 1), "colour": (1, 1, 1, 1, 0, 0, 0),
        "weight": (1, 1, 1, 1, 1, 1, 1), "left seat": (1, 0, -1, 0, -1, 0, 1), "mixed": (1, 1, 1, -1, -1, -1, -1)}
RIVAL = {"count": (1, 1, 1, 1, -1, -1, -1), "lights": (0, 0, 0, 0, 1, 1, 1), "right seat": (0, 1, 0, -1, 0, -1, 0)}
HANDS = ("uL", "uR", "dL", "dR", "eL", "eR", "vL")


def W(basis=0, weight=1, hand=0):
    """charges that have a field, by the sign of what each hand carries (uL uR dL dR eL eR vL), and each turned round.
    basis 0: charge and the Z's (as we meet them); 1: left seat and the mixed charge (as the law has them); 2: all"""
    use = [("charge", "Z"), ("left seat", "mixed"), ("charge", "Z", "left seat", "mixed")][basis] + ("colour",)
    ext = {"colour": 0, "charge": 0, "Z": 0, "left seat": 0, "mixed": 0, "weight": 1}
    r = {}
    for n in use + (("weight",) if weight else ()):
        v = SIGN[n] + ((ext[n],) if hand else ())
        r[n] = v
        if n != "weight":
            r["~" + n] = tuple(-a for a in v)
    return r


CF = (1, 2)


def G(hand=0, cf=2, kept=0):
    """each row one charge on one kind: can go below nought; its field (0 none seen, 1 short, 2 far); its sums come to
    nought; the hot rule leaves it; the kind's colour, charge, hand.  hand 0: sums without the neutrino's other hand;
    1: sums with it; 2: with it, and the hand itself a kind.  cf: colour's field short as seen (1), far by law (2).
    kept 1: in place of the hot rule, kept whatever happens (not: families' kinds, for neutrinos change; the seat)"""
    K, s = KINDS | (HAND if hand == 2 else {}), int(hand > 0)
    if MUT == "sums":
        s = 1
    qk, lp = [k for k in K if K[k][0]], [k for k in K if not K[k][0]]
    f = {"charge": ((1, 2, 1, 1), [k for k in K if K[k][1]]), "left seat": ((1, 1, 1, 1 - kept), [k for k in K if k[1] ==
                                                                                                    "L"]),
         "colour": ((1, cf, 1, 1), qk), "weight": ((0, 2, 1, 1), list(K)), "heavies": ((1, 0, 0, 0), qk),
         "lights": ((1, 0, 0, 0), lp), "families' kinds": ((1, 0, 1, 1 - kept), lp), "count": ((1, 0, s, 1), list(K))}
    return {(n, k): a + K[k] for n, (a, ks) in f.items() for k in ks}


def versions(f):
    """every free choice both ways"""
    free = {"A": {"hg": (0, 1), "hv": (0, 1)}, "B": {"sg": (0, 1), "hv": (0, 1)}, "C": {"grav": (0, 1)},
            "D": {"hg": (0, 1), "hq": (0, 1)}, "E": {"hg": (0, 1), "hv": (0, 1)}, "E2": {"hg": (0, 1), "hv": (0, 1)},
            "F": {"hg": (0, 1), "hv": (0, 1), "sep": (0, 1), "fill": (0, 1)},
            "G": {"hand": (0, 1, 2), "cf": CF, "kept": (0, 1)},
            "E3": {"hg": (0, 1), "hv": (0, 1), "fill": (0, 1), "heavy": (0, 1)},
            "P": {"cf": CF, "co": (0, 1), "fk": (0, 1)}, "W": {"basis": (0, 1, 2), "weight": (0, 1)}}[f.__name__]
    for c in it.product(*free.values()):
        a = dict(zip(free, c))
        yield a, f(**a)


# ------------------------------------------------------------------ hide and find
def groups(T):
    """what is hidden together: a box (whoever shares it), or, in W, a charge with its turned twin"""
    out = {}
    for n, x in T.items():
        twin = isinstance(n, str) and (n[0] == "~" or "~" + n in T)
        out.setdefault(n.strip("~") if twin else x, set()).add(x)
    return list(out.values())


def hide(X, H, which=QUICK):
    """hide the boxes H: None if a value goes with them; else {voice: (found, luck)}, each a mean over the turnings"""
    Y = set(X) - set(H)
    if len(Y) < 2:
        return None
    b = Box(Y)
    bits = {b.bit(h) for h in H}
    if 0 in bits:
        return None
    hb, empty, out = sum(bits), len(b.cells) - ones(b.seen), {}
    for l, ms in b.voices(which).items():
        out[l] = (0.0 if MUT == "blind" else sum(ones(m & hb) for m in ms) / len(ms) / ones(hb),
                  sum(ones(m & ~b.seen) for m in ms) / len(ms) / empty)
    return out


def score(X, Hs, which=QUICK):
    """hide each in turn: how many could be asked for at all, {voice: [found, luck]}"""
    r, n = {l: [0.0, 0.0] for l in which}, 0
    for H in Hs:
        g = hide(X, H, which)
        if g:
            n += 1
            for l, (f, k) in g.items():
                r[l][0] += f
                r[l][1] += k
    return n, r


def best(n, r):
    return max((f - k) / n for f, k in r.values()) if n else 0.0


def shuffled(X, tries, rng):
    """the same columns, each shuffled by itself: the best voice's (found - luck) each time"""
    out, X = [], sorted(X)
    for _ in range(tries):
        cols = [list(c) for c in zip(*X)]
        for c in cols if MUT != "shuffle" else ():
            rng.shuffle(c)
        Y = set(zip(*cols))
        out.append(best(*score(Y, [{y} for y in sorted(Y)])))
    return out


def lot(T, rng):
    """the same fields and kinds, each field on as many kinds as it has, but which ones drawn by lot"""
    by, kind = {}, {k: x[-3:] for (_, k), x in T.items()}
    for (n, k), x in T.items():
        by.setdefault((n, x[:-3]), []).append(k)
    return {(n, k): s + kind[k] for (n, s), ks in by.items() for k in rng.sample(sorted(kind), len(ks))}


def absent(T):
    """pairs of field and kind known not to be: the kind has none of that field's charge.  Left out: light on the
    neutrino, for its box is the candidate's; and the Higgs on the neutrino, which nobody knows"""
    sig, kind = {n: x[:-3] for (n, _), x in T.items()}, {k: x[-3:] for (_, k), x in T.items()}
    return {(n, k): sig[n] + kind[k] for n in sig for k in kind if (n, k) not in T
            and (n, k) not in {("photon", "vL"), ("photon", "vR"), ("charge", "vL"), ("charge", "vR"), ("Higgs", "vL")}}


def word(b, o, x):
    """what the voices say of box x: 'a value nobody has', 'there', or {voice: share of its turnings that ask}"""
    k = b.bit(x)
    if not k:
        return "a value nobody has"
    return "there" if k & b.seen else {l: round(sum(bool(m & k) for m in ms) / len(ms), 2) for l, ms in o.items()}


def always(w):
    """asked for by order, geometry and statistics in every turning"""
    return isinstance(w, dict) and all(w[l] == 1 for l in QUICK)


def table(T):
    b = Box(T.values())
    return b, b.voices()


NU = (0, 0, 0)


# ------------------------------------------------------------------ the parts
def f1():
    """my voices against the board's program, in all turnings; both programs on boxes of my tables"""
    cy, rng, bad, n = module("cy885", REPO / "tools/cypher.py"), random.Random(3), 0, 0
    for _ in range(40):
        d = rng.randint(3, 4)
        X = sorted({tuple(rng.choice((0, 1, 3, 4)) for _ in range(d)) for _ in range(rng.randint(3, 9))})
        b = Box(X)
        o = b.voices()
        for l in V:
            T = [(0,) + f for f in it.product((0, 1), repeat=d - 1)] if l == "order" else \
                list(it.product((0, 1), repeat=d)) if l == "information" else [(0,) * d]
            for f, m in zip(T, o[l]):
                ix = cy.Index("t", list(map(str, range(d))), [tuple(-v if q else v for v, q in zip(x, f)) for x in X])
                s, _ = cy.ADMISSION[l][0](ix, {"statistics_order": 2, "algebra_budget": 60000})
                got = {tuple(-ix.decode[i][v] if f[i] else ix.decode[i][v] for i, v in enumerate(c)) for c in s}
                m = m if MUT != "voices" else m ^ 1
                bad += got != {tuple(b.vals[i][r] for i, r in enumerate(c)) for k, c in enumerate(b.cells) if m >> k & 1}
                n += 1
    if str(COLLAB) not in sys.path:
        sys.path.insert(0, str(COLLAB))
    from computational import cypher_binding as cb
    src, out = dict(edition="885", locator="t", generator="check", coding="exact"), {}
    for name, T, c in (("a far light on the neutrino, E", E(), (1, 1, 0) + NU),
                       ("the same, G with the hand's sums", G(1), (1, 2, 1, 1) + NU),
                       ("the same, G without", G(0), (1, 2, 0, 1) + NU),
                       ("known, hidden: light on the electron", E(), (1, 1, 0) + KINDS["eL"]),
                       ("known not to be: colour on the electron", E(1), (1, 1, 1) + KINDS["eL"])):
        X = set(T.values()) - {c}
        co = ["c%d" % i for i in range(len(c))]
        dom = {k: sorted({x[i] for x in X}) for i, k in enumerate(co)}
        r = cb.evaluate({"schema": "cypher-binding/0.3", "name": "t", "predicate": "demanded-by-other-rows",
                         "coordinates": co, "value_order": dom, "rows": [{"cell": list(x), "source": "a"} for x in
                                                                         sorted(X)],
                         "population": {"cells": [list(x) for x in it.product(*dom.values())], "source": "a"},
                         "sources": {"a": src}, "roster": "33.1", "options": {"statistics_order": 2}}, list(c))
        out[name] = (r["decision"], len(r["admits"]["exact_rows"]))
    return dict(compared=n, differ=bad, second_program=out)


def f2(tables=(A, B, C, D, F, P, W), tries=60):
    """hide and find: every version of a table, against luck and against its own columns shuffled"""
    out = {}
    for f in tables:
        for a, T in versions(f):
            rng = random.Random(885)
            X = set(T.values())
            H = groups(T)
            n, r = score(X, H)
            s = shuffled(X, tries, rng)
            as_good = round(sum(z >= best(n, r) - 1e-9 for z in s) / tries, 2)
            row = dict(rows=len(X), hidden=len(H), could=n, found={l: round(v[0], 1) for l, v in r.items()}, luck={
                l: round(v[1], 1) for l, v in r.items()}, as_good=as_good)
            out[f.__name__ + " " + " ".join("%s%s" % z for z in a.items())] = row
    return out


def f3(tables=(E, G), tries=30):
    """the tables of pairs: the same, and two harsher tests: kinds drawn by lot; pairs known not to be"""
    out = f2(tables, tries)
    for f in tables:
        for a, T in versions(f):
            rng, name = random.Random(8), f.__name__ + " " + " ".join("%s%s" % z for z in a.items())
            real, L = best(*score(set(T.values()), groups(T))), []
            for _ in range(15):
                Y = lot(T, rng)
                L.append(best(*score(set(Y.values()), groups(Y))))
            b, o = table(T)
            no = [word(b, o, x) for x in set(absent(T).values() if MUT != "absent" else T.values())]
            no = [w for w in no if isinstance(w, dict)]
            out[name] |= dict(by_lot=round(sum(z >= real - 1e-9 for z in L) / 15, 2), known_not=len(no),
                              asked_all_the_same={l: sum(w[l] == 1 for w in no) for l in QUICK})
    return out


def f4():
    """whole fields hidden from the table of pairs; and what it would have asked for in 1960 and 1970"""
    out = {}
    for hg, hv in it.product((0, 1), repeat=2):
        T = E(hg, hv)
        for n in dict.fromkeys(k[0] for k in T):
            H = {x for k, x in T.items() if k[0] == n} - {x for k, x in T.items() if k[0] != n}
            g = hide(T.values(), H)
            name = "hidden whole: %s, gluon far %d%s" % (n, hg, ", Higgs on the neutrino" * hv)
            out[name] = "a first of its sort" if g is None else {
                l: (round(v[0], 2), round(v[1], 2)) for l, v in g.items()}
    H = {(2, 0, 1, 0)}
    out["the record's own table: light and the Z, one box"] = {l: (round(a, 2), round(k, 2)) for l, (a, k) in hide(
        C().values(), H).items()}
    out["the record's own table: W+ and W-"] = {l: (round(a, 2), round(k, 2)) for l, (a, k) in hide(
        C().values(), {(2, 3, 1, 0), (2, -3, 1, 0)}).items()}
    for y, f, K in ((1960, E60, BODIES), (1970, lambda pt: E(year=1960, pt=pt), KINDS)):
        for pt in (0, 1):
            T = f(pt)
            if MUT == "year":
                T |= {("Z", k): (1, 0, 0) + K[k] for k in K}
            b, o = table(T)
            ask = {tuple(b.vals[i][r] for i, r in enumerate(c)) for k, c in enumerate(b.cells)
                   if o["statistics"][0] >> k & 1 and not b.seen >> k & 1}
            z, g = {(1, 0, 0) + v for v in K.values()}, {(1, 0, 1) + v for v in K.values() if v[0]}
            far = {x for x in ask if x[:3] == (1, 1, 0)}
            out["%d, pion turning %d" % (y, pt)] = dict(
                empty=len(b.cells) - len(b.X), asked=len(ask), the_Z=len(ask & z), of=len(z), gluon=len(ask & g),
                far_light=len(far), other=len(ask - z - g - far))
    for hg in (0, 1):
        b, o = table(E(hg, year=1980))
        out["1980, gluon far %d" % hg] = dict(empty=len(b.cells) - len(b.X), asked=ones(o["statistics"][0] & ~b.seen),
                                             Higgs=word(b, o, (0, 0, 0) + KINDS["eL"]), far_light=word(b, o, (
                                                 1, 1, 0) + NU))
    for hg in (0, 1):
        b, o = table(A(year=1960, hg=hg))
        out["1960, felt yes or no, %d" % hg] = {n: word(b, o, x) for n, x in (
            ("Z", (1, 1, 1, 1, 1, 0)), ("gluon", (1, 1, 0, 0, 1, 0)), ("Higgs", (0, 1, 1, 0, 1, 0)),
            ("count", (1, 1, 1, 1, 1, 1)))} | {"asked": ones(o["statistics"][0] & ~b.seen), "empty": len(b.cells) - 4}
    return out


def place(T, x):
    """x's place among all empty boxes by the mean of the four voices: (place, how many level with it, empty boxes)"""
    b, o = table(T)
    v = {}
    for k, c in enumerate(b.cells):
        if not b.seen >> k & 1:
            key = tuple(b.vals[i][r] for i, r in enumerate(c))
            v[key] = sum(sum(m >> k & 1 for m in o[l]) / len(o[l]) for l in V) / 4
    return sum(a > v[x] + 1e-12 for a in v.values()) + 1, sum(abs(a - v[x]) < 1e-12 for a in v.values()), len(v)


def f5():
    """the candidate in the tables of pairs: with the hand and without, with M's fields and without, beside its rivals"""
    out = {}
    for hand, own, hg in it.product((0, 1), repeat=3):
        T = E(hg, hand=hand, own=own)
        b, o = table(T)
        K = KINDS | (HAND if hand else {})
        ask = lambda ks: [word(b, o, (1, 1, 0) + K[k]) for k in ks]
        out["E, gluon far %d, hand in %d, M's fields in %d" % (hg, hand, own)] = dict(
            neutrino=ask(["vL"])[0], place=place(T, (1, 1, 0) + NU), already_light=sum(w == "there" for w in ask(K)),
            heavies_own=sum(w != "there" for w in ask([k for k in K if K[k][0]])),
            on_the_hand=always(word(b, o, (1, 1, 0) + HAND["vR"])),
            Z_on_the_hand=always(word(b, o, (1, 0, 0) + HAND["vR"])))
    for hand, cf, kept in it.product((0, 1, 2), CF, (0, 1)):
        T = G(hand, cf, kept)
        b, o = table(T)
        K, s = KINDS | (HAND if hand == 2 else {}), int(hand > 0)
        new = {}
        for n, sg, ks in (("count", (1, 2, s, 1), list(K)),
                          ("heavies", (1, 2) + (int(MUT == "rival"),) * 2, [k for k in K if K[k][0]]),
                          ("lights", (1, 2, 0, 0), [k for k in K if not K[k][0]]),
                          ("families' kinds", (1, 2, 1, 1 - kept), [k for k in K if not K[k][0]])):
            w = [word(b, o, sg + K[k]) for k in ks]
            new[n] = (sum(z == "there" for z in w), sum(map(always, w)), sum(isinstance(z, dict) and not always(z)
                                                                            for z in w))
        out["G, hand %d, colour %d, kept %d" % (hand, cf, kept)] = new | {"place": place(T, (1, 2, s, 1) + NU)}
    for cf in CF:                                                     # the matched control: electric charge's own light
        T = {k: (x[0], 0) + x[2:] if k[0] == "charge" else x for k, x in G(0, cf).items()}
        b, o = table(T)
        w = [word(b, o, (1, 2, 1, 1) + KINDS[k]) for k in KINDS if KINDS[k][1]]
        out["G, electric charge's own light taken out, colour %d" % cf] = (sum(z == "there" for z in w), sum(map(
            always, w)), sum(isinstance(z, dict) and not always(z) for z in w))
    return out


PATTERN = {"count": dict(u=1, d=1, e=-1, v=-1), "heavies": dict(u=1, d=1), "lights": dict(e=1, v=1),
           "heavies and lights": dict(u=1, d=1, e=1, v=1), "seat": dict(u=1, d=-1, e=-1, v=1)}


def f6():
    """with signs: is any pattern of charges asked for before another?  boxes not there yet, and asked for always"""
    out = {}
    for a, T in versions(E2):
        b, o = table(T)
        r = {}
        for n, p in PATTERN.items():
            w = [word(b, o, x) for k, (c, q, h) in KINDS.items() if k[0] in p
                 for x in ((1, 1, 0, p[k[0]], c, q, h), (1, 1, 0, -p[k[0]], c, -q, 1 - h))]
            w = [z for z in w if z != "there"]
            r[n] = (len(w), sum(map(always, w)) if MUT != "signs" else 0)
        out[" ".join("%s%s" % z for z in a.items())] = r
    return out


def f7():
    """home and reach: a light on the neutrino, far or short, on our plane or in the bulk; M's 676 and 660 in or out"""
    out = {}
    where = {"plane, far": (1, 1, 0, 0), "bulk, far": (1, 1, 0, 1 if MUT != "home" else 0), "plane, short": (1, 0, 0, 0),
             "bulk, short": (1, 0, 0, 1)}
    for a, T in versions(E3):
        b, o = table(T)
        ws = {n: word(b, o, x + NU) for n, x in where.items()}
        out[" ".join("%s%s" % z for z in a.items())] = {
            n: w if isinstance(w, str) else "always" if always(w) else "order %s, statistics %s" % (
                w["order"], w["statistics"]) for n, w in ws.items()}
        if a["hg"] == a["hv"] == 0:                                   # does this table find its own hidden rows?
            real, rng = best(*score(set(T.values()), groups(T))), random.Random(885)
            Y = [lot(T, rng) for _ in range(20)]
            out["test, fill%d heavy%d" % (a["fill"], a["heavy"])] = dict(
                as_good=sum(z >= real - 1e-9 for z in shuffled(set(T.values()), 20, rng)) / 20,
                by_lot=sum(best(*score(set(y.values()), groups(y))) >= real - 1e-9 for y in Y) / 20)
    return out


def f8():
    """beside plain counting: how high the hidden box stands among the empty ones, 100 the top and 50 luck"""
    def rank(v, h):
        o = [a for x, a in v.items() if x != h]
        return 100 * (sum(a < v[h] - 1e-12 for a in o) + .5 * sum(abs(a - v[h]) < 1e-12 for a in o)) / len(o)

    def near(Y, b):
        """a box's neighbours: the rows that differ from it in one value only"""
        out = {}
        for k, c in enumerate(b.cells):
            if not b.seen >> k & 1:
                x = tuple(b.vals[i][r] for i, r in enumerate(c))
                out[x] = sum(sum(p != q for p, q in zip(x, y)) == 1 for y in Y)
        return out
    out = {}
    for name, T in (("C", C()), ("E", E()), ("E gluon far", E(1)), ("G", G(0)), ("G with the hand's sums", G(1))):
        X, p, q = set(T.values()), [], []
        for h in sorted(X):
            Y = X - {h}
            if any(all(y[i] != h[i] for y in Y) for i in range(len(h))):
                continue
            b = Box(Y)
            o = b.voices()
            v = {tuple(b.vals[i][r] for i, r in enumerate(c)): sum(sum(m >> k & 1 for m in o[l]) / len(o[l]) for l in V)
                 for k, c in enumerate(b.cells) if not b.seen >> k & 1}
            p.append(rank(v, h) if MUT != "tally" else 50)
            q.append(rank(near(Y, b), h))
        out[name] = (round(sum(p) / len(p)), round(sum(q) / len(q)))
    for name, T, c in (("E", E(), (1, 1, 0) + NU), ("G with the hand's sums", G(1), (1, 2, 1, 1) + NU)):
        b = Box(T.values())
        t = near(set(T.values()), b)
        out["the candidate by neighbours alone, " + name] = (sum(a > t[c] for a in t.values()) + 1, sum(
            a == t[c] for a in t.values()), len(t))
    rng, hit = random.Random(885), 0
    for _ in range(200):                                              # by lot: light's one kind left out
        S = lot(E(), rng)
        miss = next(k for k in KINDS if ("photon", k) not in S)
        b = Box(S.values())
        w = word(b, b.voices(("statistics",)), (1, 1, 0) + KINDS[miss])
        hit += w == "there" or w["statistics"] == 1
    out["light on six kinds drawn by lot: the seventh asked for, of 200"] = hit
    return out


def f9(top=6):
    """beside plain sums: charges alike in all families that leave the Higgs alone and whose sums come to nought"""
    def nought(a, b, c, d, e, n, m=1):
        """quark pair a, its right hands b, c; light pair d, right hands e, n: all in left-running hands"""
        return (2 * a - b - c == 0 and 3 * a + d == 0 and 6 * a - 3 * b - 3 * c + 2 * d - e - m * n == 0
                and 6 * a**3 - 3 * b**3 - 3 * c**3 + 2 * d**3 - e**3 - m * n**3 == 0)
    out = {}
    for m, name in ((0, "without the hand"), (1, "with it")):
        wide = range(-3 * top, 3 * top + 1)
        S = [(a, a + h, a - h, d, d - h, d + h if m else 0) for a in range(-top, top + 1) for d in wide for h in wide
             if nought(a, a + h, a - h, d, d - h, d + h if m else 0,
                                                                  m if MUT != "partner" else 0)]
        S = [x for x in S if any(x)]
        two = any(x[i] * y[j] != x[j] * y[i] for x in S for y in S[:1] for i, j in it.combinations(range(6), 2))
        out[name] = (1 + two, (1, 1, 1, -3, -3, -3) in S)
    own = {"heavies": (1, 1, 1, 0, 0, 0), "lights": (0, 0, 0, 1, 1, 1), "count, without the hand": (1, 1, 1, -3, -3, 0),
           "count": (1, 1, 1, -3, -3, -3), "electric charge's mixed part": (1, 4, -2, -3, -6, 0)}
    return out | {n: nought(*x) for n, x in own.items()}


def f10():
    """tables that can't answer (exact): the box is full, or it needs a value nobody has"""
    out, rows = {}, C()
    b, o = table(rows)
    out["C, the record's own"] = (word(b, o, (2, 0, 1, 0)), sorted(k for k, x in rows.items() if x == (2, 0, 1, 0)))
    out["C asks now"] = (ones(o["geometry"][0] & ~b.seen), len(b.cells) - len(b.X))
    b, o = table(D())
    out["D, what stands behind it"] = word(b, o, (1, 1, 1, 0, 0, 0))
    T = {k: x + ((0,) if MUT != "axis" else (1,)) for k, x in A(1).items()}
    b, o = table(T)
    out["an axis 'acts on the count'"] = word(b, o, (1, 1, 1, 1, 1, 1, 1))
    rank = {"gravity": 0, "W": 1, "Z": 1, "Higgs": 1, "photon": 2, "gluon": 3}
    b, o = table({k: x + (rank[k],) for k, x in A(1).items()})
    out["an axis 'how strong' (the count's: under gravity)"] = word(b, o, (1, 1, 1, 1, 1, 1, -1))
    amount = {n: v for n, v in (("charge", (2, 2, -1, -1, -3, -3, 0)), ("left seat", (1.5, 0, -1.5, 0, -1.5, 0, 1.5)),
                                ("mixed", (.5, 2, .5, -1, -1.5, -3, -1.5)))}
    b, o = table({s + n: tuple(-a if s else a for a in v) for n, v in amount.items() for s in ("", "~")})
    out["true amounts in place of signs"] = word(b, o, (1, 1, 1, 1, -3, -3, -3))
    b, o = table(P())
    out["P, properties of charges"] = word(b, o, (2, 2, 0, 1, 0, 0))
    b, o = table(W(2))
    out["W, signs on the hands"] = word(b, o, RIVAL["count"])
    b, o = table(B())
    out["B, push or pull"] = word(b, o, (1, 1, 1, -1, -1, 1, 1))
    for hg in (0, 1):
        b, o = table(A(hg))
        out["A, felt yes or no, %d" % hg] = word(b, o, (1, 1, 1, 1, 1, 1))
    return out


PARTS = {f.__name__: f for f in (f1, f2, f3, f4, f5, f6, f7, f8, f9, f10)}
PINS = {
    "f1": lambda r: (r["compared"], r["differ"]) == (812, 0) and [v for v in r["second_program"].values()] == [
        ("UNDECIDED", 5), ("UNDECIDED", 5), ("UNDECIDED", 0), ("UNDECIDED", 4), ("UNDECIDED", 5)],
    "f2": lambda r: all((v["as_good"] < .05) == (k[0] == "C") for k, v in r.items()) and (
        r["C grav0"]["could"], r["C grav0"]["found"]["geometry"], r["C grav0"]["luck"]["geometry"]) == (24, 20, 3.8),
    "f3": lambda r: all(v["as_good"] == 0 and v["asked_all_the_same"]["order"] == v["known_not"] == v[
        "asked_all_the_same"]["geometry"] for v in r.values()) and max(v["by_lot"] for v in r.values()) > .3
    and (r["E hg1 hv0"]["found"]["statistics"], r["E hg1 hv0"]["could"], r["E hg1 hv0"]["known_not"],
         r["E hg1 hv0"]["asked_all_the_same"]["statistics"]) == (31, 34, 6, 6),
    "f4": lambda r: all(r["hidden whole: Z, gluon far %d" % h]["statistics"][0] == 1
                        and r["hidden whole: W, gluon far %d" % h]["statistics"][0] == 0
                        and r["hidden whole: gravity, gluon far %d" % h] == r[
                            "hidden whole: Higgs, gluon far %d" % h] == "a first of its sort" for h in (0, 1))
    and [r["hidden whole: photon, gluon far %d" % h]["statistics"][0] for h in (0, 1)] == [0, 1]
    and r["the record's own table: light and the Z, one box"]["geometry"][0] == 1
    and [r["1970, pion turning 0"][k] for k in ("empty", "asked", "the_Z", "far_light")] == [171, 8, 7, 1]
    and [r["1970, pion turning 1"][k] for k in ("asked", "the_Z", "gluon", "far_light")] == [4, 0, 2, 1]
    and [r["1960, pion turning 0"][k] for k in ("asked", "the_Z", "far_light")] == [13, 7, 4]
    and [r["1980, gluon far %d" % h]["asked"] for h in (0, 1)] == [2, 7] and r["1980, gluon far 0"]["Higgs"][0] == "a"
    and r["1960, felt yes or no, 0"]["asked"] == 3 and always(r["1960, felt yes or no, 0"]["count"]),
    "f5": lambda r: len(r) == 22 and all(always(v["neutrino"]) and v["place"][:2] == (1, 1) and (
        v["already_light"], v["heavies_own"]) == (6, 0) for k, v in r.items() if k[0] == "E")
    and all((v["count"] == (0, 0, 7) and v["place"][0] > 70) if "hand 0" in k else (
        v["count"][:2] in ((6, 1), (6, 2)) and v["place"][0] < 4) for k, v in r.items() if k.startswith("G, hand"))
    and all(v["heavies"][:2] == (0, 0) == v["lights"][:2] and (v["families' kinds"][1] > 0) == ("kept 0" in k)
            for k, v in r.items() if k.startswith("G, hand"))
    and r["G, hand 0, colour 1, kept 0"]["place"] == (81, 1, 348)
    and [v for k, v in r.items() if "taken out" in k] == [(0, 0, 6), (4, 2, 0)],
    "f6": lambda r: len(r) == 4 and all(a == b > 0 for v in r.values() for a, b in v.values()),
    "f7": lambda r: len(r) == 20 and all(v["as_good"] == 0 for k, v in r.items() if k[0] == "t") and all(
        v["plane, far"] == "always" and v["plane, short"] == "there" and (
        v["bulk, far"] == "always") == ("fill1" in k) and (v["bulk, short"] == "always") == ("fill1 heavy1" in k)
        for k, v in r.items() if k[0] != "t"),
    "f8": lambda r: (r["C"], r["E"], r["G with the hand's sums"]) == ((92, 95), (98, 89), (99, 93)) and r[
        "light on six kinds drawn by lot: the seventh asked for, of 200"] == 200
    and r["the candidate by neighbours alone, E"] == (1, 31, 160),
    "f9": lambda r: r["without the hand"] == (1, False) and r["with it"] == (2, True) and [r[k] for k in (
        "heavies", "lights", "count, without the hand", "count")] == [False, False, False, True],
    "f10": lambda r: r["C, the record's own"] == ("there", ["22", "23"]) and r["C asks now"] == (36, 226) and [r[k] for k
        in ("an axis 'acts on the count'", "an axis 'how strong' (the count's: under gravity)",
            "true amounts in place of signs")] == ["a value nobody has"] * 3 and r["D, what stands behind it"] == "there"
    and not any(always(r[k]) for k in ("P, properties of charges", "W, signs on the hands", "B, push or pull"))}
BROKEN = {"voices": f1, "blind": lambda: f2((C,), 20), "shuffle": lambda: f2((C,), 5), "absent": lambda: f3((E,), 5),
          "year": f4, "rival": f5, "sums": f5, "signs": f6, "home": f7, "tally": f8, "partner": f9, "axis": f10}
NAME = {"blind": "f2", "shuffle": "f2", "absent": "f3"}


def holds(name, r):
    try:
        return bool(PINS[name](r))
    except (KeyError, TypeError, IndexError):
        return False


def show(name, r):
    print("\n%s  %s" % (name, PARTS[name].__doc__))
    for k, v in r.items():
        print("  %s: %s" % (k, v))


def main(a):
    global MUT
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
        for m, f in BROKEN.items():
            n = NAME.get(m) or f.__name__
            sound = holds(n, f())
            MUT = m
            caught = not holds(n, f())
            MUT = None
            left += not (sound and caught)
            print("%s: %s" % (m, "caught" if sound and caught else "sound copy FAILS" if not sound else "NOT caught"))
        return left
    if "--tsv" in a:
        with open(HERE.parent / "CYPHER-FIELDS-885.tsv", "w", encoding="utf-8") as h:
            h.write("part\twhat\tmeasure\tvalue\n")
            for n, f in PARTS.items():
                for k, v in f().items():
                    for m, x in (v.items() if isinstance(v, dict) else [("", v)]):
                        h.write("\t".join((n, str(k), str(m), str(x))) + "\n")
        return 0
    for n in [a[a.index("--part") + 1]] if "--part" in a else PARTS:
        show(n, PARTS[n]())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
