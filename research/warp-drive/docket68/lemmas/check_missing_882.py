#!/usr/bin/env python3
"""Second reader on item 882: a fair chance for the cypher program, and the books.

  (no flag)   print every check       --selftest   k1 to k15 against pinned answers      --mutants   a broken copy each

Own code for the voices (by their definitions), held against tools/cypher.py; the program itself does the long loops.
The tables: T1 the record's own index of the fundamental particles (research/warp-drive/fundamental.py, seated long
before item 882); T2 mine, not blind: charge, count, hand, family of every known hand; T3 nuclei by protons and
neutrons (AME 2020); T4 mine: what is over, body by body; A1 to B2 the coders'.  Both repositories are read only.
Runs on python3.11 or later, stdlib only; every flag stays under a minute."""
import csv
import importlib.util
import itertools as it
import math
import random
import sys
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[4]
COLLAB = REPO.parent / "warp-theory-collaboration"
R882 = Path(__file__).resolve().parent.parent / "cypher-missing-2026-12-28"
MUT = None
V = ("order", "algebra", "information", "geometry", "statistics")


def module(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


CY = module("cy882c", REPO / "tools/cypher.py")
sys.path.insert(0, str(REPO / "research/warp-drive"))


# ---------------------------------------------------------------- the program, and my own voices
def program(X, flip=(), voices=V, order=None):
    """{voice: cells asked for or there}, the box of values seen; scales in flip are read backwards"""
    d = len(next(iter(X)))
    rows = [tuple(-v if i in flip else v for i, v in enumerate(c)) for c in X]
    ix = CY.Index("t", list(map(str, range(d))), rows, value_order=order)
    back = lambda c: tuple(-ix.decode[i][v] if i in flip else ix.decode[i][v] for i, v in enumerate(c))
    out = {}
    for l in voices:
        s, _ = CY.ADMISSION[l][0](ix, {"statistics_order": 2, "algebra_budget": 60000})
        out[l] = set() if s is None else {back(c) for c in s}
    return out, {back(c) for c in ix.ambient()}


def turnings(d):
    """every choice of scales to read backwards but the one that turns them all: 2^d - 1"""
    return [f for k in range(d) for f in it.combinations(range(d), k)]


def inside(p, P):
    """is p in the hull of the flat points P?  by corners: some point, line or triangle of P holds it"""
    if p in P:
        return True
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    for a, b in it.combinations(P, 2):
        if cr(a, b, p) == 0 and all(min(a[i], b[i]) <= p[i] <= max(a[i], b[i]) for i in (0, 1)):
            return True
    for a, b, c in it.combinations(P, 3):
        s = [cr(a, b, p), cr(b, c, p), cr(c, a, p)]
        if cr(a, b, c) and (min(s) >= 0 or max(s) <= 0):
            return True
    return False


def mine(X, c):
    """which voices ask for c, by the definitions; X, c already in ranks"""
    d, out = len(c), set()
    if any(c[i] not in {x[i] for x in X} for i in range(d)):
        return out
    prs = list(it.combinations(range(d), 2))
    if all(any(y[j] <= c[j] and y[i] >= c[i] for y in X) for i, j in it.permutations(range(d), 2)):
        out |= {"order", "algebra"}
    if d > 2 and all(any(y[i] == c[i] and y[j] == c[j] for y in X) for i, j in prs):
        out.add("statistics")
    low = [y for y in X if all(a <= b for a, b in zip(y, c))]
    if low and tuple(map(max, zip(*low))) == c:
        out.add("information")
    if all(inside((c[i], c[j]), {(y[i], y[j]) for y in X}) for i, j in prs):
        out.add("geometry")
    return out


def hide_each(X, voices=V, hidden=None, flip=()):
    """hide each cell in turn: {voice: [found, sum over tries of asked/empty]}, tries that could succeed"""
    X, r, n = sorted(X), {l: [0, 0.0] for l in voices}, 0
    for h in hidden or X:
        Y = [c for c in X if c != h]
        if any(all(c[i] != h[i] for c in Y) for i in range(len(h))):
            continue
        n += 1
        o, box = program(Y, flip, voices)
        for l in voices:
            r[l][0] += h in o[l] if MUT != "blind" else 0
            r[l][1] += (len(o[l]) - len(Y)) / (len(box) - len(Y))
    return n, r


# ---------------------------------------------------------------- the tables
def seated():
    import fundamental
    return {p: tuple(c) for _, p, *c in fundamental.rows()}


def hands(partner=False):
    """every known hand of matter and its opposite: (charge in thirds, count in thirds, hand 0 left 1 right, family)"""
    one = [("uL", 2, 1, 0), ("dL", -1, 1, 0), ("uR", 2, 1, 1), ("dR", -1, 1, 1), ("vL", 0, -3, 0), ("eL", -3, -3, 0),
           ("eR", -3, -3, 1)] + ([("vR", 0, -3, 1)] if partner else [])
    out = {}
    for n, q, c, h in one:
        for g in (1, 2, 3):
            out[n + str(g)] = (q, c, h, g)
            out["~" + n + str(g)] = (-q, -c, 1 - h if MUT != "hand" else h, g)
    return out


def weak():
    """the same hands by the weak force's two axes, the count and the family; and where the partner would sit"""
    t = {"uL": (1, 0, 1), "dL": (-1, 0, 1), "uR": (0, 1, 1), "dR": (0, -1, 1), "vL": (1, 0, -3), "eL": (-1, 0, -3),
         "eR": (0, -1, -3)}
    X = {s + n + str(g): tuple(x if s == "" else -x for x in c) + (g,) for n, c in t.items() for g in (1, 2, 3)
         for s in ("", "~")}
    return X, {(0, s, -3 * s, g) for s in (1, -1) for g in (1, 2, 3)}


FILES = {"A1": "codea/coding1.tsv", "A2": "codea/coding2.tsv", "B1": "codeb/coding1.tsv", "B2": "codeb/coding2.tsv"}


def coder(k):
    raw = [r for r in csv.reader(open(R882 / FILES[k], encoding="utf-8"), delimiter="\t") if r]
    return {int(r[0]): tuple(map(int, r[2:-1])) for r in raw[1:] if r[1] == "occupied"}


PARTNER = {(0, -3, 1, g) for g in (1, 2, 3)} | {(0, 3, 0, g) for g in (1, 2, 3)}


# ---------------------------------------------------------------- the checks
def k1():
    """a value that no row has is never asked for: by the code (the box is made of the values seen), in every roster"""
    rng, bad, differ, same, n = random.Random(5), 0, 0, 0, 0
    for _ in range(120):
        d = rng.randint(3, 4)
        X = sorted({tuple(rng.choice((0, 1, 3, 4)) for _ in range(d)) for _ in range(rng.randint(2, 9))})
        full = {str(i): list(range(6)) for i in range(d)}            # the scale names values that no row has
        o, box = program(X, order=full)
        seen = [{c[i] for c in X} for i in range(d)]
        n += 1
        bad += any(c[i] not in seen[i] for l in V for c in o[l] for i in range(d))
        same += o["order"] == o["algebra"]
        rk = [{v: i for i, v in enumerate(sorted(s))} for s in seen]
        r = lambda c: tuple(m[v] for m, v in zip(rk, c))
        o2, _ = program([r(c) for c in X])
        Y = [r(c) for c in X]
        for c in box if len(box) < 100 else rng.sample(sorted(box), 60):
            got = mine(Y, r(c)) if MUT != "voices" else mine(Y[1:], r(c))
            differ += got != {l for l in V if r(c) in o2[l]}
    asked = {r: sorted(set(v["languages"]) & set(V)) for r, v in CY.ROSTERS.items()}
    return dict(tables=n, unseen_value_asked=bad, mine_differs=differ, order_is_algebra=same,
                rosters={r: len(v) for r, v in asked.items()})


def k2():
    """the page's control: of the hidden measured entries, how many had a box to be asked for at all?"""
    tries, could, found = 0, [], []
    for k in FILES:
        X = coder(k)
        for e in X:
            Y = [c for f, c in X.items() if f != e or MUT == "control"]
            tries += 1
            if all(X[e][i] in {c[i] for c in Y} for i in range(len(X[e]))):
                could.append((k, e))
                T = turnings(len(X[e]))
                a = [{l for l in V if X[e] in program(Y, f)[0][l]} for f in T]
                found.append((sorted(set().union(*a)), min(map(len, a)), max(map(len, a))))
    return dict(tries=tries, could=could, found=found)


def k3():
    """T1: hide each particle; the electron and the positron in every turning of the scales; shuffled tables"""
    B = seated()
    X = set(B.values())
    n, r = hide_each(X)
    both = {}
    for name, p in (("electron", 11), ("positron", -11)):
        got = [{l for l in V if B[p] in program(X - {B[p]}, f)[0][l]} for f in turnings(4)]
        both[name] = {l: sum(l in g for g in got) for l in V}
    rng, best, share = random.Random(882), [], []
    for _ in range(150):
        cols = [list(z) for z in zip(*sorted(X))]
        for c in cols:
            if MUT != "shuffle":
                rng.shuffle(c)
        m, q = hide_each(set(zip(*cols)), ("geometry",))
        best.append((q["geometry"][0] - q["geometry"][1]) / m)
        share.append(q["geometry"][0] / m)
    real = (r["geometry"][0] - r["geometry"][1]) / n
    return dict(cells=len(X), tries=n, found={l: v[0] for l, v in r.items()},
                luck={l: round(v[1], 1) for l, v in r.items()}, turnings=both, shuffled=len(best), as_good=sum(b >=
                    real for b in best),
                shuffled_find=round(sum(share) / len(share), 2))


def k4():
    """T1 as it stood in 1970 and in 1977: does it ask for what was found later?"""
    B, out = seated(), {}
    for year, known, later in ((1970, (1, 2, 3, 11, 12, 13, 14, 22), (4,)),
                               (1977, (1, 2, 3, 4, 5, 11, 12, 13, 14, 15, 22), (6, 16)),
                               (1935, (1, 2, 11, 12, 22), (13, 3))):
        known = [i for i in known if MUT != "early" or i in (1, 2, 11, 12, 22)]
        X = {B[s * i] for i in known for s in (1, -1) if s * i in B}
        T = turnings(4)
        o, box = program(X)
        out[year] = dict(asked=len(o["geometry"] - X), empty=len(box - X), later={
            i: {l: sum(B[i] in program(X, f)[0][l] for f in T) for l in ("order", "geometry")} for i in later})
    out["luck"] = round(math.prod(out[y]["asked"] / out[y]["empty"] for y in (1970, 1977, 1977)), 4)
    return out


def k5():
    """T1: hide every trace of the electron's like (all three families); does anything ask for it?"""
    B = seated()
    out = {}
    for name, H in (("electron, positron", (11, -11)), ("e, mu, tau", (11, 13, 15)),
                    ("and their opposites", (11, 13, 15, -11, -13, -15))):
        X = {c for p, c in B.items() if p not in H or MUT == "traces"}
        out[name] = {l: sum(all(B[p] in o[l] for p in H) for o in (program(X, f)[0] for f in turnings(4)))
                     for l in ("order", "geometry", "statistics")}
    return out


def k6():
    """T3: hide 60 of the 356 light nuclei"""
    iso = module("iso882", REPO / "tools/isotopes.py")
    X = {(Z, N) for Z, N, *_ in iso.read() if Z <= 20 and N <= 30}
    n, r = hide_each(X, ("order", "information", "geometry"), random.Random(1).sample(sorted(X), 60))
    return dict(nuclei=len(X), tries=n, found={l: v[0] for l, v in r.items()},
                luck={l: round(v[1], 1) for l, v in r.items()})


def k7():
    """T2 with nothing hidden: what is asked for; the partner is the neutrino's other hand and its opposite"""
    X = set(hands(MUT == "partner").values())
    T, o = turnings(4), None
    per = {l: set() for l in V}
    for f in T:
        o, box = program(X, f)
        for l in V:
            A = o[l] - X
            per[l].add((len(A & PARTNER), len(A)))
    W, w = weak()
    W = set(W.values())
    ow, bw = program(W)
    return dict(cells=len(X), empty=len(box - X), asked={l: sorted(v) for l, v in per.items()},
                only_the_partner=program(X)[0]["statistics"] - X == PARTNER,
                weak_axes={l: (len((ow[l] - W) & w), len(ow[l] - W)) for l in V}, weak_empty=len(bw - W))


def k8():
    """T2, the matched controls: hide one hand and its opposite; a whole kind; one hand in all families"""
    H, out = hands(), {}
    kinds = ("uL", "dL", "uR", "dR", "vL", "eL", "eR")
    tests = {"one hand": [{n + g, "~" + n + g} for n in kinds for g in "123"],
             "whole kind": [{s + k + h + g for h in "LR" for s in ("", "~")} for k in "udve" for g in "123"],
             "one hand, all families": [{s + n + g for g in "123" for s in ("", "~")} for n in kinds]}
    false = 0
    for t, sets in tests.items():
        got = dict.fromkeys(V, 0)
        for s in sets:
            hid = {H[n] for n in s if n in H}
            X = {c for n, c in H.items() if n not in s or MUT == "matched"}
            o, _ = program(X)
            for l in V:
                got[l] += hid <= o[l] and not hid & X
            false += len(o["statistics"] - X - hid - PARTNER)
        out[t] = (len(sets), got)
    for name, e in (("electron and positron, whole", ("eL1", "eR1", "~eL1", "~eR1")),
                    ("the electron's right hand", ("eR1", "~eR1"))):
        o, _ = program({c for n, c in H.items() if n not in e})
        out[name] = sorted(l for l in V if {H[n] for n in e} <= o[l])
    out["statistics: asked in 40 tries, neither hidden nor the partner"] = false
    return out


def k9(tries=20000):
    """tables of seven hands drawn blindly: how often would the same rule ask for the partner, or for one pair only?"""
    trip = list(it.product(range(-3, 4), (-3, -1, 1, 3), (0, 1)))
    pairs = sorted({tuple(sorted((c, (-c[0], -c[1], 1 - c[2])))) for c in trip})
    rng, n, ask, lone, both = random.Random(882), 0, 0, 0, 0
    for _ in range(tries):
        S = {c for p in rng.sample(pairs, 7) for c in p}
        if len({c[0] for c in S}) < 7 or len({c[1] for c in S}) < 4 or (0, -3, 1) in S:
            continue
        P = [{(c[i], c[j]) for c in S} for i, j in ((0, 1), (0, 2), (1, 2))]
        A = [c for c in trip if c not in S and (c[0], c[1]) in P[0] and (c[0], c[2]) in P[1] and (c[1], c[2]) in P[2]]
        n += 1
        hit = (0, -3, 1) in A or MUT == "random"
        ask += hit
        lone += len(A) == 2
        both += hit and len(A) == 2
    return dict(tables=n, partner=round(ask / n, 2), one_pair=round(lone / n, 2), partner_alone=round(both / n, 3))


def k10():
    """the collaboration's program: the electron in T1, the partner in T2, and known hands that get the same word"""
    sys.path.insert(0, str(COLLAB))
    from computational import cypher_binding as cb

    def ask(X, co, cand):
        X = set(X) - {cand}
        dom = {c: sorted({x[i] for x in X}) for i, c in enumerate(co)}
        src = dict(edition="882", locator="t", generator="check", coding="exact")
        r = cb.evaluate({"schema": "cypher-binding/0.3", "name": "t", "predicate": "demanded-by-other-rows",
                         "coordinates": list(co), "value_order": dom,
                         "population": {"cells": [list(c) for c in it.product(*dom.values())], "source": "a"},
                         "rows": [{"cell": list(c), "source": "a"} for c in sorted(X)], "sources": {"a": src},
                         "roster": "33.1", "options": {"statistics_order": 2}}, list(cand))
        iv = r.get("invariants") or {}
        why = "corner" if isinstance(iv.get("hull"), dict) and not iv["hull"]["holds"] else ""
        return (str(r["binary"]), len(r["admits"]["exact_rows"]), why)
    B, H = seated(), hands()
    co = ("q", "c", "h", "g")
    known = {n: ask(H.values(), co, c) for n, c in H.items() if n[-1] == "3" or n in ("eR1", "eR2", "eL1")}
    return dict(electron=ask(B.values(), ("j", "q", "c", "g"), B[11]),
                partner=ask(H.values(), co, (0, -3, 1, 1) if MUT != "second" else H["uR1"]),
                same_word=sorted(n for n, v in known.items() if v == ("None", 5, "corner")),
                yes=sum(v[0] == "True" for v in known.values()), known=len(known))


def k11():
    """the seated indexes of particles: is any cell asked for the turned twin of a seen one?"""
    import demand
    import registry
    turn = {"fundamental.index": lambda c: (c[0], -c[1], c[2], c[3]), "mesons.index": lambda c: (*c[:3], -c[3]),
            "baryons.index": lambda c: (c[0], -c[1], c[2], *(-x for x in c[3:]))}
    out = {}
    for n, t in turn.items():
        X = set(registry.index_of(n))
        if MUT == "twin":
            X = set(sorted(X)[1:])
        D = set(demand.demand(X))
        out[n] = (len(X), len(D), sum(t(c) not in X for c in X), sum(t(c) in X for c in D))
    return out


def k12():
    """the count's light: do its sums over all left-running hands come to nought?  a family's cubes, and plain sum"""
    out = {}
    for name, p in (("without", False), ("with", True)):
        s = [0, 0]
        for n, (q, c, h, g) in hands(p if MUT != "sums" else False).items():
            if g == 1 and h == 0:
                many = 3 if n.strip("~")[0] in "ud" else 1
                s[0] += many * F(c, 3)
                s[1] += many * F(c, 3) ** 3
        out[name] = tuple(map(int, s))
    return out


def k13():
    """the books, in units of 1e-10 a grain of old light: which place can hold -0.7 alone; which is needed"""
    big, half = F(10) ** 9, F(-7, 10)
    can = {4: (-F(5, 100) * 10 ** 10, F(5, 100) * 10 ** 10), 9: (F(0), F(1, 100)), 11: (F(0),) * 2, 17: (F(0),) * 2}
    home, out = (4, 5, 7, 8, 9, 10, 11), {}
    if MUT == "home":
        home += (14,)
    for law, own in (("home", home), ("bulk", home + (6, 12, 13, 14, 15, 17))):
        R = {e: can.get(e, (-big, big)) for e in own}
        alone = tuple(sorted(e for e in own if R[e][0] <= half <= R[e][1]))
        rest = lambda e, i: sum(R[f][i] for f in own if f != e)
        need = [e for e in own if not rest(e, 0) <= half <= rest(e, 1)]
        out[law] = (alone, need)
    metals = 0.0025                                                  # recalled: what stars have made, over all the sky
    made = (2 * metals + metals) / 2                                 # helium and heavier: half their weight is neutrons
    out["neutrons made in stars"] = round(made / (0.247 / 2 + made), 3)
    full = 0.047 ** 0.75 * 3 / 11                                    # a hand's full sea, warmth by 0.047 kinds: a grain
    out["one hand over in"] = round(0.7e-10 / full, 11)
    return out


def ball(R, a, n=300):
    """pull of an even ball by a law one power steeper than gravity's, against a point's; R from its middle, radius a"""
    s = m = 0.0
    for i in range(n):
        r = a * (i + .5) / n
        for j in range(n):
            c = -1 + 2 * (j + .5) / n
            s += r * r * (R - r * c) / (R * R + r * r - 2 * R * r * c) ** 2
            m += r * r
    return s / m * R ** 3


def k14():
    """the count's own pull: how large at the limit, 1.6e-13 of gravity count on count; on which bodies; to the half"""
    lim = 1.6e-13 if MUT != "limit" else 8.1e-12
    share = lambda *p: sum(w * (A - Z) / A for w, A, Z in p) / sum(w for w, *_ in p)
    pt, ti = share((.9, 195.084, 78), (.1, 102.906, 45)), share((.9, 47.867, 22), (.06, 26.982, 13), (.04, 50.942, 23))
    earth = share((.32, 55.845, 26), (.30, 15.999, 8), (.15, 28.086, 14), (.14, 24.305, 12), (.03, 32.06, 16),
                  (.02, 58.693, 28), (.017, 40.078, 20), (.016, 26.982, 13))
    d, G, sun = pt - ti, 6.674e-11, 1.989e30
    twin = G * 6e10 * sun / (8 * 3.086e19) ** 2                      # a galaxy as ours, lying on ours, 8 kpc off
    dark = lim * 0.7 / (5.4 * 6.0) * d * 5e-11                       # dark matter's pull on us: recalled
    k = ball(7.081e6, 6.371e6)
    sat, bal = lim * 7.081e6 / k, 1.4e-7 * 0.05                      # metres: strength inside, times where lines run off
    return dict(shares=(round(pt, 3), round(ti, 3), round(earth, 3)), earth="%.1e" % (lim * earth * d),
                dark="%.0e" % dark, twin="%.0e" % (lim * .117 * d * twin), ball=round(k, 1),
                inside={"%.3g" % r: "%.0e" % (min(sat, bal) / r) for r in (10.6e-6, 0.667e-9)}, sat="%.0e" % sat)


def k15():
    """T4: what is over, body by body (atoms; stars, with the neutrinos they send out; our sky as a whole)"""
    P = dict(p=(1, 1, 0), n=(0, 1, 0), e=(-1, 0, 1), v=(0, 0, 1))
    X = {P[k] + (s,) for s, t in enumerate(("pne", "pnev" if MUT != "stars" else "pne", "pne")) for k in t}
    T = turnings(4)
    votes = lambda Y, c: {l: sum(c in program(Y, f)[0][l] for f in T) for l in V}
    out = {"sky's " + k: votes(X - {P[k] + (2,)}, P[k] + (2,)) for k in "pne"}
    out["neutrinos over in our sky"] = votes(X, P["v"] + (2,))
    return out


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]
PINS = {
    "k1": lambda r: (r["unseen_value_asked"], r["mine_differs"], r["order_is_algebra"]) == (0, 0, 120),
    "k2": lambda r: r["tries"] == 14 and r["could"] == [("A1", 2)]
    and r["found"][0][0] == ["algebra", "geometry", "information", "order"],
    "k3": lambda r: r["tries"] == 24 and [r["found"][l] for l in V] == [21, 21, 14, 20, 1] and r["as_good"] == 0
    and r["luck"]["geometry"] == 3.8 and all(r["turnings"][p][l] == 15 for p in r["turnings"]
                                             for l in ("order", "geometry")),
    "k4": lambda r: r[1970]["later"][4] == dict(order=15, geometry=15) and all(
        r[1977]["later"][i] == dict(order=15, geometry=15) for i in (6, 16)) and not any(
        v for x in r[1935]["later"].values() for v in x.values()) and (r[1970]["asked"], r[1970]["empty"]) == (12, 71),
    "k5": lambda r: r["electron, positron"]["geometry"] == 15 and all(
        r[n]["geometry"] == 0 == r[n]["statistics"] for n in ("e, mu, tau", "and their opposites")),
    "k6": lambda r: r["tries"] == 60 and r["found"] == dict(order=58, information=53, geometry=59)
    and r["luck"]["geometry"] < 3,
    "k7": lambda r: (r["cells"], r["empty"]) == (42, 126) and r["asked"]["statistics"] == [(6, 6)]
    and r["only_the_partner"] and r["asked"]["geometry"] == [(6, 54)] and r["weak_axes"]["statistics"] == (0, 0)
    and r["weak_axes"]["geometry"] == (0, 12),
    "k8": lambda r: r["one hand"][1]["statistics"] == 18 and r["one hand"][1]["geometry"] == 21
    and r["whole kind"][1]["statistics"] == 0 and r["whole kind"][1]["order"] == 10
    and r["one hand, all families"][1]["statistics"] == 0 and r["electron and positron, whole"] == [],
    "k9": lambda r: 0.32 < r["partner"] < 0.38 and 0.15 < r["one_pair"] < 0.23 and r["partner_alone"] < 0.07,
    "k10": lambda r: r["electron"] == ("None", 3, "") and r["partner"] == ("None", 5, "corner")
    and "eR3" in r["same_word"],
    "k11": lambda r: [v[1] for v in r.values()] == [46, 15, 1012] and not any(v[2] or v[3] for v in r.values()),
    "k12": lambda r: r["without"] != (0, 0) and r["with"] == (0, 0),
    "k13": lambda r: r["home"] == ((4, 5, 7, 8, 10), [])
    and r["bulk"] == ((4, 5, 6, 7, 8, 10, 12, 13, 14, 15), []),
    "k14": lambda r: r["earth"] == "4.7e-15" and r["dark"] == "1e-26" and r["twin"] == "1e-25",
    "k15": lambda r: [r["neutrinos over in our sky"][l] for l in ("order", "geometry", "statistics")] == [15] * 3
    and r["sky's e"]["geometry"] == 0 and r["sky's n"]["geometry"] == 15}
BROKEN = {"voices": k1, "control": k2, "blind": k3, "shuffle": k3, "early": k4, "traces": k5, "partner": k7, "hand": k7,
          "matched": k8, "random": k9, "second": k10, "twin": k11, "sums": k12, "home": k13, "limit": k14,
          "stars": k15}


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught = 0
        for m, f in BROKEN.items():
            MUT = m
            try:
                alive = PINS[f.__name__](f())
            except (KeyError, IndexError, ValueError, ZeroDivisionError, TypeError):
                alive = False
            MUT = None
            caught += not alive
            print("ALIVE " if alive else "caught", m, f.__name__)
        print("%d of %d caught" % (caught, len(BROKEN)))
        return 0 if caught == len(BROKEN) else 1
    good = 0
    for f in CHECKS:
        r = f()
        ok = bool(PINS[f.__name__](r))
        good += ok
        if "--selftest" not in sys.argv or not ok:
            print(f.__name__, f.__doc__.split("\n")[0], "\n   ", r)
        print("ok  " if ok else "FAIL", f.__name__)
    print("%d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
