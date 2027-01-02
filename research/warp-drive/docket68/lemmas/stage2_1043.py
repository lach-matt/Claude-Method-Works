#!/usr/bin/env python3
"""Item 1043, G, stage 2: a net of six strengths of light by six weights of the electron, yes-or-no questions worked by
physics, and what the cypher program makes of them.  Questions and forecasts: QUESTIONS2-1043.md, saved before any sum.

  (no flag)  print every part   --part s3   --selftest   --mutants   --tsv (STAGE2-1043.tsv)
Run with a python that has pyscf 2.15 (numpy, scipy).  Electrons' sums: SUMS2-1043.json (sums2_1043.py).  Cores' motion: own
code here.  Own units: length 1/(strength*weight), energy strength^2*weight of ours; a core's weight there is M/weight."""
import hashlib
import importlib.util
import itertools as it
import json
import math
import random
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
ASKED_BEFORE = "92feeafd8f05497f449d041e10ef7cf4"
S6, W6 = (0.30, 0.45, 0.65, 1.0, 1.25, 1.6), (0.5, 1.0, 1.5, 2.3, 3.5, 5.0)
NET = list(it.product(S6, W6))
SHOWN = [(.3, .5), (.3, 3.5), (.3, 5.), (.45, 1.5), (.65, 1.), (.65, 2.3), (1., .5), (1., 1.), (1., 5.), (1.25, 2.3), (1.6, .5), (1.6, 5.)]
HIDDEN = [p for p in NET if p not in SHOWN]
PLAN = {"1.1": (1., 1.), "2.1": (.65, 1.), "5.1": (1.25, 2.3), "7.1": (.3, 3.5)}
KT, EV, CM, AMU, A0 = 215.46, 27.211386, 219474.6313, 1822.888486, 0.529177210903      # 310 K in cm-1
MH, MD, MN, MO = 1.00782503, 2.01410178, 14.0030740, 15.9949146
GUESS = ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (3, 2), (2, 3), (1, -1), (2, -1), (1, -2))
MUT = None
_s = importlib.util.spec_from_file_location("cypher_1043", HERE / "cypher_1043.py")
cy = importlib.util.module_from_spec(_s)
sys.modules["cypher_1043"] = cy
_s.loader.exec_module(cy)
D = json.load(open(OUT / "SUMS2-1043.json"))


def scale(a, w):
    """the place's own energy over ours"""
    return (a * a if MUT != "scale" else a) * w


def theta(a, w, same):
    """home's warmth in the place's own energy, as cm-1 of ours; or the same part as at home"""
    return (KT if MUT != "warm" else 300.0) if same != (MUT == "part") else KT / scale(a, w)


# ------------------------------------------------------------------ the cores' own motion
def levels(V, x, mass, n=24):
    """lowest steps of a weight on a line with pull V, even steps, sine functions between (atom units)"""
    N, h = len(x), x[1] - x[0]
    i, j = np.indices((N, N))
    with np.errstate(divide="ignore"):
        T = np.where(i == j, np.pi ** 2 / 3, 2.0 * (-1.0) ** (i - j) / (i - j) ** 2.0) / (2 * mass * h * h)
    return eigh(T + np.diag(V), subset_by_index=[0, n - 1])


@lru_cache(maxsize=None)
def drag(xc):
    lo, hi = 0.5, 4.0
    for _ in range(30):
        m = (lo + hi) / 2
        e = umbrella(xc, 1.0, k=m)[0]
        lo, hi = (m, hi) if e[1] - e[0] > 0.793 else (lo, m)
    return lo


RIDGE = 2020.0                                                       # ammonia's, cm-1 (READ, 0908.2983, p. 4)


@lru_cache(maxsize=None)
def umbrella(xc, w, mh=MH, ridge=1.0, own=False, k=None):
    """ammonia along its lowest way from one side to the other, all four cores moving: steps in cm-1 (own units).  own:
    all from my own sum (it missed at home); else home's ridge and home's split put in, the second by one factor k on the
    cores' weight along the way; the form of the way is mine, and heavy hydrogen and the first swing are the test"""
    if k is None:
        k = 1.0 if own else drag(xc)
    R = np.array(D["NH3 " + xc])
    P, V = [], []
    for b, r, e in R:
        s, c = np.sin(np.radians(b)), np.cos(np.radians(b))
        X = np.array([[0, 0, 0]] + [[r * s * np.cos(p), r * s * np.sin(p), r * c] for p in (0, 2 * np.pi / 3, 4 * np.pi / 3)]) / A0
        m = np.array([MN, mh, mh, mh])
        P.append((X - (m[:, None] * X).sum(0) / m.sum()) * np.sqrt(m[:, None]))
        V.append(e)
    s = np.concatenate([[0], np.cumsum([np.linalg.norm(b - a) for a, b in zip(P, P[1:])])])
    top = s[-1]
    q = np.array(V) - min(V)
    # even about the flat form: mirror the points, one smooth curve through all
    xs = np.concatenate([s - top, (top - s)[::-1][1:]])
    vs = np.concatenate([q, q[::-1][1:]])
    f = CubicSpline(xs, vs)
    lo = float(np.min(f(np.linspace(-top, top, 4001))))
    if not own:
        ridge = ridge * RIDGE / CM / (float(f(0)) - lo)
    x = np.linspace(-top, top, 161)
    e, _ = levels((f(x) - lo) * ridge, x, AMU * k * (1 / w if MUT != "weight" else 1.0))
    return e * CM, (float(f(0)) - lo) * CM * ridge


@lru_cache(maxsize=None)
def twist(w, heavy=False, B=None, V=(394.7, 2531.8, 112.2)):
    """hydrogen peroxide's twist; ridges and kinetic number in print (2610.41782, table I)"""
    vt, vc, m = V
    B = (B or (21.6 if heavy else 40.1)) * (w if MUT != "still" else 1)
    c = math.cos(math.radians(m))
    # V = a0 + a1 cos + a2 cos2 + a3 cos3 with V(m)=0, V'(m)=0, V(180)=vt, V(0)=vc, as a cubic in cos
    M = np.array([[1, c, c * c, c ** 3], [0, 1, 2 * c, 3 * c * c], [1, -1, 1, -1], [1, 1, 1, 1]], float)
    k = np.linalg.solve(M, [0, 0, vt, vc])
    n = np.arange(-60, 61)
    H = np.diag(B * n.astype(float) ** 2).astype(float)
    co = np.polynomial.chebyshev.poly2cheb(k)
    for j, a in enumerate(co):
        H += a * (np.eye(len(n)) if j == 0 else 0.5 * (np.eye(len(n), k=j) + np.eye(len(n), k=-j)))
    return np.linalg.eigvalsh(H)[:24]


def beats(e, th=None):
    """how many of its own beats a side lasts: steps in pairs, each pair swings over at its own split, by warmth's odds"""
    p = [(e[i], e[i + 1]) for i in range(0, len(e) - 1, 2)]
    beat = (p[1][0] + p[1][1] - p[0][0] - p[0][1]) / 2
    if th is None or MUT == "cold":
        return beat / (2 * (p[0][1] - p[0][0]))
    z = [math.exp(-((a + b) / 2 - (p[0][0] + p[0][1]) / 2) / th) for a, b in p]
    return 1 / sum(q / sum(z) * 2 * (b - a) / beat for q, (a, b) in zip(z, p))


@lru_cache(maxsize=None)
def h2(w, m=MH):
    """hydrogen: depth under its parts with the shaking in (eV), and the mean length over home's at rest, own units"""
    R = np.array(D.get("h2 big", D["h2"]))
    f = CubicSpline(R[:, 0] / A0, R[:, 1])
    x = np.linspace(R[0, 0] / A0, R[-1, 0] / A0, 241)
    e, v = levels(f(x) + 1.0, x, m / 2 * AMU / w, 3)                 # two free atoms: -1
    return -e[0] * EV, float((v[:, 0] ** 2 * x).sum() * A0), (e[1] - e[0]) * CM


def shake2(w, heavy=False):
    """half the sum of all swings of two waters less those of two single ones, smooth (cm-1)"""
    out = []
    for n in ("one", "two"):
        q = D["waters"][n]
        m = np.repeat([MO if z == 8 else MD if heavy else MH for z in q["Z"]], 3) * AMU / w
        g = np.linalg.eigvalsh(np.array(q["H"]) / np.sqrt(np.outer(m, m)))
        out.append(0.5 * np.sqrt(np.clip(g, 0, None))[6:].sum() * CM)
    return out[1] - 2 * out[0]


DE2 = 5.02 * 349.755                                                 # two waters, no shaking (READ, 0709.4351, p. 11, its ref. 5)
D02 = 1105.0                                                         # the same with it, measured (recalled)


def tie(w, heavy=False):
    """what two waters' tie is worth, own units (cm-1): depth in print, shaking's share fitted to home's, its change worked"""
    c = (DE2 - D02) / shake2(1.0)
    return DE2 - (c * shake2(w, heavy) if MUT != "deep" else 0)


def over(vals, a):
    """a reading at the strength a, from sums at some strengths, straight in strength squared between them"""
    k = sorted(vals)
    return float(np.interp(a * a, [q * q for q in k], [vals[q] for q in k]))


def sumsat(name, pick):
    return {float(k.split()[-1]): pick(v) for k, v in D.items() if k.startswith(name + " ") and not k.endswith(" s") and isinstance(v, list)}


def ridge(a):
    v = sumsat("NH3 ridge", lambda v: v[1][2] - v[0][2])
    return over(v, a) / v[1.0]


# ------------------------------------------------------------------ the questions
def q_join(a, w, same=False):
    return (2.38 - 0.25 * math.sqrt(w)) / (theta(a, w, same) / CM * EV)


D0 = 4.47801                                                         # H-H at home, measured (recalled), eV


def q_h2(a, w, same=False):
    """second reader: home's own number is the measured one, as QUESTIONS2-1043.md lays down; the weight's change is worked.  (Before: my own curve, 1.3 in 100 too weak)"""
    return D0 * h2(w)[0] / h2(1.0)[0] / (theta(a, w, same) / CM * EV)


def q_side(a, w, how):
    e = umbrella("b3lyp", w, MH, round(ridge(a), 5))[0]
    return beats(e, None if how == "cold" else theta(a, w, how == "same"))


def q_hand(a, w, how):
    return beats(twist(w), None if how == "cold" else theta(a, w, how == "same"))


def q_tie(a, w, same=False):
    return tie(w) / theta(a, w, same)


def q_hi(a, w):
    v = sumsat("HI b3lyp", lambda v: v[0])
    return 100 * abs(over(v, a) / v[1.0] - 1)


def q_mean(a, w):
    return 100 * abs(h2(w)[1] / h2(1.0)[1] - 1)


def bent(x, a):
    """angle; H-H over the arm; ridge to straight (kJ/mol, own units)"""
    v = lambda i: over(sumsat(x + " b3lyp", lambda q: q[i]), a)
    return v(1), 2 * math.sin(math.radians(v(1)) / 2), v(3)


Q = {  # name: (reading, limit, yes if at least, turning told before)
    "a1": (lambda a, w: q_join(a, w), 50, True, (0, 1)), "a2": (lambda a, w: q_h2(a, w), 50, True, (0, 1)),
    "a3": (lambda a, w: min(q_join(a, w, True), q_h2(a, w, True)), 50, True, (0, 0)),
    "b1": (lambda a, w: q_side(a, w, "cold"), 100, True, (0, 0)), "b2": (lambda a, w: q_side(a, w, "home"), 100, True, (0, 1)),
    "b3": (lambda a, w: q_side(a, w, "same"), 100, True, (0, 0)), "b4": (lambda a, w: q_hand(a, w, "cold"), 10, True, (0, 0)),
    "b5": (lambda a, w: q_hand(a, w, "home"), 10, True, (0, 1)), "b5 same": (lambda a, w: q_hand(a, w, "same"), 10, True, (0, 0)),
    "c1": (lambda a, w: q_tie(a, w), 1, True, (0, 1)), "c2": (lambda a, w: q_tie(a, w), 3, True, (0, 1)),
    "c3 once": (lambda a, w: q_tie(a, w, True), 1, True, (0, 0)), "c3": (lambda a, w: q_tie(a, w, True), 3, True, (0, 0)),
    "d1": (q_hi, 1, True, (0, 0)), "d2": (q_mean, 1, True, (0, 0))}


@lru_cache(maxsize=None)
def reading(q, a, w):
    return Q[q][0](a, w)


def says(q, p):
    return (reading(q, *p) >= Q[q][1]) != (MUT == "no")


# ------------------------------------------------------------------ the program, and its rivals
def asked(rows, turn, voice="order"):
    """the hidden places that the board's program asks for from these rows"""
    return cy.board(rows, voice, turn) if len(rows) > 1 else set()


def program(T, turn, voice="order"):
    """{hidden place: True, False, None}: asked by the yes-rows alone, by the no-rows alone, or silent"""
    y, n = (asked([p for p in T if T[p] == k], turn, voice) for k in (True, False))
    if MUT == "swap":
        y, n = n, y
    return {p: None if (p in y) == (p in n) else p in y for p in NET if p not in T}


def near(T):
    out = {}
    for p in NET:
        if p not in T:
            d = {q: (abs(S6.index(p[0]) - S6.index(q[0])) if MUT != "far" else 0) + abs(W6.index(p[1]) - W6.index(q[1])) for q in T}
            k = [T[q] for q in T if d[q] == min(d.values())]
            out[p] = sum(k) / len(k)
    return out


def sorting(T):
    """the best of twelve single combinations on the shown places, cut in the middle; {place: share of yes}"""
    best = []
    for p, q in GUESS:
        s = {x: p * math.log(x[0]) + q * math.log(x[1]) for x in NET}
        v = sorted({round(s[x], 9) for x in T})
        for c in [v[0] - 1] + [(a + b) / 2 for a, b in zip(v, v[1:])] + [v[-1] + 1]:
            for up in (True, False):
                best.append((sum(T[x] != ((s[x] > c) == up) for x in T), (p, q), {x: (s[x] > c) == up for x in NET if x not in T}))
    m = (min if MUT != "worst" else max)(b[0] for b in best)
    B = [b for b in best if b[0] == m]
    return {x: sum(b[2][x] for b in B) / len(B) for x in B[0][2]}, sorted({b[1] for b in B})


def grows(T, turn):
    """added after the first look: if a yes only spreads along each cause (known from physics, not from the table), a yes
    carries to every place further on, and a no to every place before.  The first cause spreads upward, the second too
    where the turning has it turned, else downward"""
    up = lambda p, q: p[0] >= q[0] and (p[1] >= q[1] if turn[1] else p[1] <= q[1])
    return {p: True if any(v and up(p, q) for q, v in T.items()) else False if any(not v and up(q, p) for q, v in T.items()) else None
            for p in NET if p not in T}


def score(G, truth):
    """places right, silent ones half"""
    return sum((0.5 if MUT != "silent" else 1) if g is None else (g if truth[p] else 1 - g) for p, g in G.items())


def run(q, tries=1000):
    T = {p: bool(says(q, p)) for p in NET}
    shown = {p: T[p] for p in SHOWN}
    turn = Q[q][3]
    P, G = program(shown, turn), program(shown, turn, "geometry")
    if MUT == "peek":
        P = {p: T[p] for p in P}
    r = dict(yes=sum(T.values()), shown_yes=sum(shown.values()), right=sum(v == T[p] for p, v in P.items() if v is not None),
             wrong=sum(v != T[p] for p, v in P.items() if v is not None), silent=sum(v is None for v in P.values()))
    r["score"], r["geometry"] = score(P, T), score(G, T)
    r["nearest"], (s, r["sorted by"]) = round(score(near(shown), T), 2), sorting(shown)
    r["sorting"] = round(score(s, T), 2)
    N = near(shown)
    r["nearest wrong"] = round(sum(abs(N[p] - T[p]) for p in N), 2)
    if q not in ("d2", "b2"):
        g = grows(shown, turn)
        r["spreading: right, wrong, silent"] = tuple(sum(c(g[p], T[p]) for p in g) for c in (lambda a, b: a is not None and a == b,
                                                                                            lambda a, b: a is not None and a != b, lambda a, b: a is None))
    rng, n, v = random.Random(1043), 0, list(shown.values())
    if len(set(v)) > 1:
        for _ in range(tries):
            rng.shuffle(v)
            n += score(program(dict(zip(SHOWN, v)), turn), T) >= r["score"]
        r["shuffled as good, in 100"] = round(100 * n / tries, 1)
    return r


# ------------------------------------------------------------------ the parts
def s1():
    """home first: my sums against what is measured"""
    e, v = umbrella("b3lyp", 1.0, own=True)
    e2, v2 = umbrella("pbe0", 1.0, own=True)
    d, _ = umbrella("b3lyp", 1.0, MD, own=True)
    k = [umbrella(x, 1.0, m)[0] for x in ("b3lyp", "pbe0") for m in (MH, MD)]
    t, td = twist(1.0), twist(1.0, True)
    o = {k: D["H2O2 b3lyp %d" % k] for k in (112, 180, 0)}
    p = {k: D["H2O2 pbe0 %d" % k] for k in (112, 180, 0)}
    return {"ammonia's ridge, cm-1 (2,020)": (round(v), round(v2)), "its split (0.79)": (round(float(e[1] - e[0]), 2), round(float(e2[1] - e2[0]), 2)),
            "its first swing (968 and 932)": (round(e[3] - e[0]), round(e[2] - e[0])),
            "with heavy hydrogen, split (0.053)": round(d[1] - d[0], 3),
            "home's ridge and split put in (after the miss): split, heavy split (0.053), first swings (968, 932); two shapes": [(round(float(
                k[i][1] - k[i][0]), 2), round(float(k[i + 1][1] - k[i + 1][0]), 3), round(float(k[i][3] - k[i][0])), round(float(k[i][2] - k[i][0]))) for i in (0, 2)],
            "peroxide's two ridges, own sums (387 to 395; 2,460 to 2,532)": tuple(round((x[k][1] - x[112][1]) * CM) for x in (o, p) for k in (180, 0)),
            "its split (11.4), from the ridges in print": round(t[1] - t[0], 1), "heavy (1.9)": round(td[1] - td[0], 2),
            "its next steps (254.5; 370.9)": (round(float(t[2] - t[0]), 1), round(float(t[3] - t[0]), 1)),
            "H2, eV (4.478)": round(h2(1.0)[0], 3), "its first step, cm-1 (4,161)": round(h2(1.0)[2]), "heavy H2, eV (4.556)": round(h2(1.0, MD)[0], 3),
            "two waters, depth, cm-1 (1,756)": round(D["tie"]), "shaking's share (651)": round(shake2(1.0)),
            "two heavy waters (1,244)": round(tie(1.0, True)),
            "HI, Å (1.609)": [round(D["HI %s 1.00" % x][0], 3) for x in ("b3lyp", "pbe0")],
            "H2S, Å, degrees (1.336; 92.1)": [round(x, 2) for x in D["H2S b3lyp 1.00"][:2]],
            "H2Te, Å, degrees (1.658; 90.3)": [round(x, 2) for x in D["H2Te b3lyp 1.00"][:2]] if isinstance(D.get("H2Te b3lyp 1.00"), list) else "not done"}


def s2():
    """the tables by physics: the reading at the plan's places, how many of 36 say yes, and the grid (rows strengths up)"""
    out = {}
    for q in Q:
        out[q] = {"yes": sum(bool(says(q, p)) for p in NET), "plan": {n: float("%.3g" % reading(q, *p)) for n, p in PLAN.items()},
                  "grid": " ".join("".join("Y" if says(q, (a, w)) else "." for w in W6) for a in S6)}
    return out


def s3(tries=1000):
    """the program on each table that has both answers; right and wrong among the 24 hidden places"""
    return {q: run(q, tries) for q in Q if 0 < sum(bool(says(q, p)) for p in SHOWN) < 12}


def s4():
    """which of twelve guesses strength^p x weight^q sorts a worked reading over all 36 places with fewest turned pairs"""
    R = {"length at rest, H2, our metre": lambda a, w: 1 / (a * w), "H2's join, our joule": lambda a, w: h2(w)[0] * a * a * w,
         "shaking over join, H2": lambda a, w: h2(w)[2] / h2(w)[0], "ammonia's beats, cold": lambda a, w: q_side(a, w, "cold"),
         "peroxide's beats, cold": lambda a, w: q_hand(a, w, "cold"), "HI's length, own units": lambda a, w: over(sumsat("HI b3lyp", lambda v: v[0]), a),
         "two waters' tie over home's warmth": lambda a, w: q_tie(a, w), "ammonia's beats, home's warmth": lambda a, w: q_side(a, w, "home")}
    out = {}
    for n, f in R.items():
        z = {p: f(*p) for p in NET}
        c = []
        for p, q in GUESS:
            s = {x: p * math.log(x[0]) + q * math.log(x[1]) for x in NET}
            up = dn = 0
            for x, y in it.combinations(NET, 2):
                a, b = s[x] - s[y], (z[x] - z[y]) / abs(z[x])
                a, b = (0 if abs(a) < 1e-9 else a), (0 if abs(b) < 1e-4 else b)
                if a == 0 and b == 0:
                    continue
                up += a * b <= 0
                dn += a * b >= 0
            c.append((min(up, dn), (p, q)))
        c.sort()
        b = []
        for p, q in GUESS:                                           # the same put to the board's program: wrong boxes
            X = sorted({(round(p * math.log(x[0]) + q * math.log(x[1]), 9), float("%.4g" % z[x])) for x in NET})
            dbl = len(X) - len({x[0] for x in X})
            b.append((min(len(cy.board(X, "order", f)) for f in ((0, 0), (0, 1))) + 1000 * (dbl > 0), (p, q)))
        b.sort()
        out[n] = {"turned pairs of 630": [(int(x), y) for x, y in c[:2]], "wrong boxes (1000: two readings at one cause)": b[:2]}
    return out


def edge(f, lo, hi, want):
    """where f leaves the yes, by halving"""
    if f(hi) == want:
        return None
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) == want else (lo, m)
    return round(lo, 3)


def s5():
    """how far each relation may move from home's, one at a time"""
    half = lambda f: edge(f, 1.0, 12.0, True)
    out = {"weight up, ammonia 100 beats cold": half(lambda w: q_side(1, w, "cold") >= 100),
           "weight up, peroxide 10 beats cold": half(lambda w: q_hand(1, w, "cold") >= 10),
           "weight up, two waters three times warmth, same part": half(lambda w: tie(w) >= 3 * KT),
           "weight up, two waters once": half(lambda w: tie(w) >= KT),
           "weight up, H2's mean length 1 in 100": half(lambda w: q_mean(1, w) < 1),
           "weight down, the same": round(1 / edge(lambda u: q_mean(1, 1 / u) < 1, 1.0, 12.0, True), 3) if edge(lambda u: q_mean(1, 1 / u) < 1, 1.0, 12.0, True) else None}
    warm = lambda f: edge(f, 1.0, 40.0, True)
    out["warmth over join up, peroxide's O-O 50 times"] = warm(lambda t: 2.13 / (t * KT / CM * EV) >= 50)
    out["warmth over join up, H2"] = warm(lambda t: h2(1.0)[0] / (t * KT / CM * EV) >= 50)
    out["warmth over join up, two waters three times"] = warm(lambda t: tie(1.0) >= 3 * t * KT)
    for w in (1.0, 2.3, 3.5):
        out["H2 at weight %s: first step over depth, over home's; depth with the shaking in, over home's" % w] = (
            round(h2(w)[2] / (h2(w)[0]) / h2(1.0)[2] * h2(1.0)[0], 3), round(h2(w)[0] / h2(1.0)[0], 3))
    out["weight up, peroxide's split, heavy over light (print 1.88/11.44)"] = round(float((twist(1.0, True)[1] - twist(1.0, True)[0]) / (twist(1.0)[1] - twist(1.0)[0])), 3)
    e = umbrella("b3lyp", 1.0, MH, round(ridge(1.0), 5))[0]
    out["warmth over join up, ammonia 100 beats"] = warm(lambda t: beats(e, t * KT) >= 100)
    v = sumsat("HI b3lyp", lambda v: v[0])
    out["HI's length, in 100, at each strength (b3lyp; pbe0)"] = ({a: round(100 * (v[a] / v[1.0] - 1), 2) for a in sorted(v)},
        {a: round(100 * (x / sumsat("HI pbe0", lambda v: v[0])[1.0] - 1), 2) for a, x in sorted(sumsat("HI pbe0", lambda v: v[0]).items())})
    for x in ("H2O", "H2S", "H2Te"):
        if len(sumsat(x + " b3lyp", lambda q: q[1])) == 3:
            out[x + ": angle, H-H over arm, ridge to straight kJ/mol"] = {a: tuple(round(q, 3) for q in bent(x, a)) for a in (0.3, 1.0, 1.6)}
    out["ammonia's ridge, over home's"] = {a: round(ridge(a), 4) for a in (0.3, 1.0, 1.6)}
    out["methane flat; its C-H let go, kJ/mol"] = [round(x) for x in D["planar"]]
    return out


PARTS = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5}


GRID = {"a2": "....YY ..YYYY .YYYYY YYYYYY YYYYYY YYYYYY", "b1": " ".join(["YYY..."] * 6), "a1": "...... ....YY ...YYY .YYYYY YYYYYY YYYYYY", "b4": " ".join(["YY...."] * 6), "c1": "...... .YYYYY YYYYYY YYYYYY YYYYYY YYYYYY",
        "c2": "...... ...... ...YY. YYYYYY YYYYYY YYYYYY", "c3": " ".join(["YYYY.."] * 6), "d2": " ".join(["...YYY"] * 6)}
RIGHT = {"a1": (11, 0, 17.5, 20.67, 23.0), "b4": (13, 0, 18.5, 21.67, 20.8), "c1": (13, 0, 18.5, 21.0, 23.0), "c2": (11, 1, 17.0, 21.67, 20.5),
         "c3": (12, 0, 18.0, 21.0, 22.0), "d2": (14, 0, 19.0, 21.67, 20.6)}


def holds():
    """the answers as they came out, a part of them"""
    for c in (reading, h2, twist, umbrella, drag):
        c.cache_clear()
    g = lambda q: " ".join("".join("Y" if says(q, (a, w)) else "." for w in W6) for a in S6)
    if any(g(q) != v for q, v in GRID.items()):
        return False
    for q, v in RIGHT.items():
        r = run(q, 20)
        if (r["right"], r["wrong"], r["score"], r["nearest"], r["sorting"]) != v:
            return False
    t = twist(1.0, True)
    return abs(reading("b5", 1.0, 1.0) - 4.03) < 0.02 and abs(t[1] - t[0] - 1.88) < 0.05 and abs(tie(1.0, True) - 1265) < 2 and abs(umbrella("b3lyp", 1.0)[0][1] - umbrella("b3lyp", 1.0)[0][0] - 0.793) < 0.01


BROKEN = ("scale", "weight", "cold", "swap", "peek", "warm", "part", "no", "still", "deep", "worst", "silent", "far")


def main(a):
    global MUT
    assert hashlib.md5((OUT / "QUESTIONS2-1043.md").read_bytes()).hexdigest() == ASKED_BEFORE, "the questions were changed"
    if "--selftest" in a:
        print("holds" if holds() else "FAILS")
        return 0
    if "--mutants" in a:
        ok = holds()
        for m in BROKEN:
            MUT = m
            try:
                c = not holds()
            except (ValueError, ZeroDivisionError, IndexError, KeyError):
                c = True
            print(m, "caught" if ok and c else "NOT caught")
        return 0
    if "--tsv" in a:
        with open(OUT / "STAGE2-1043.tsv", "w", encoding="utf-8") as h:
            h.write("part\twhat\tvalue\tlabel\n")
            for n, f in PARTS.items():
                for k, v in f().items():
                    h.write("\t".join((n, k, str(v), "computed")) + "\n")
        return 0
    for n in ([a[a.index("--part") + 1]] if "--part" in a else PARTS):
        print("\n%s  %s" % (n, PARTS[n].__doc__))
        for k, v in PARTS[n]().items():
            print("  %s: %s" % (k, v))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
