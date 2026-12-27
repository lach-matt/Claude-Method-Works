#!/usr/bin/env python3
"""compare_800.py -- the ten places of items 800, 801 and 803 side by side.  Beside COMPARE-800.md and COMPARE-800.tsv.

Reads the eleven sheets of places800, checks their numbers against each other and against own sums, gives every line one
meaning and one rule for the verdict words, writes the table (--write) and asks the record's cypher.py about it.
  exact:    P2, P3, P6 (counts), P7 (sharp step), P10 (hands), P11 (one arrow of time), P12, P13's theorem
  computed: P1, P4 (own finite cells), P5 (light sheets with 676's law on one hole; own road: latitude against log
            distance, momentum form), P13
  estimate: P8, P9
  READ:     l; bits 2.5e28; writes; lines snap at 1.4 (CORE-792); weak force's share 0.77 of the lines' cost
            (OPEN-HOLDER-784); bonds 1.1947e10 J (ENERGY-785); 30 m of water; warmth 0.64 (LACK-769)
  assumed:  676's law for the hypercharge kind; one snap for all planes; the order of the verdict words in P13
Closed here, not used: how anything is read or sorted there; coupled sides; quiet states at a face.
Run: python3 compare_800.py [--selftest | --mutants | --write]
"""
import csv
import glob
import importlib.util
import itertools
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402
from scipy.linalg import solve_banded  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
R800 = os.path.dirname(HERE)
CYPHER = (glob.glob("/home/*/*/tools/cypher.py") or [""])[0]                          # the record's own, read only
C, HB, G, EV, MU0 = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19, 1.25663706e-6
QM = 4.135667696e-15                                                   # one line, h/e, Wb
ELL, BITS, WRITE, BONDS = (0.667e-9, 10.607e-6), 2.5e28, (2.2e28, 9.3e28), 1.1947e10
SHEETS = {"x": "cx/SHEET-x", "y": "ye/SHEET-y", "z": "z/SHEET-z", "a": "a/SHEET-a", "b": "b/SHEET-b", "c": "cx/SHEET-c",
          "d": "d/SHEET-d", "e": "ye/SHEET-e", "OTHERSIDE": "cx/SHEET-OTHERSIDE", "OWNPLACE": "cx/SHEET-OWNPLACE"}
COLS = list(SHEETS)
ND, BI, NC, BA, NK = "no difference", "by itself", "needs a change", "barred", "not known"
OURS, NONE = "whole; other pole by name", "nothing came"
# One rule.  Does the line hold there?  A law or a lack forbids it: barred.  No cause or carrier is known: not known.
# Something must be altered or supplied: needs a change.  It holds and reads as at x(n): no difference; else by itself.
T = {
    "differs": [(ND, "nothing: we are the yardstick"), (NC, "light 0.31; no elements below 121"),
                (NC, "no weak force; twice the neutrons"), (NC, "the electron's charge is half"), (NC, "light 0.20"),
                (BI, "one sign, no amount"), (NC, "gravity half"), (NC, "light 0.31"), (BI, "leaks swing the other way"),
                (ND, "only the place")],
    "carried": [(ND, "nothing to carry over"), (NK, "nothing sets light or stock"),
                (NK, "nothing switches one force off"), (NK, "nothing halves a charge"),
                (NK, "nothing weakens light alone"), (NK, "nothing turns matter's sign"),
                (NK, "needs two numbers, no reason"), (NK, "nothing sets light's strength"),
                (BI, "our plane's other face"), (NK, "nothing carries a chosen place")],
    "before": [(ND, "weight, spot, pole; no unseen world"), *[(BI, "same; feels our Earth, 9.8")] * 5,
               (BI, "same; Earth 9.8, lighter matter 13.9"), (BI, "same; feels our Earth, 9.8"), (ND, "what we "
               "measure ourselves"),
               (NC, "an E must stand there first")],
    "lines": [(ND, "whole"), (BI, "whole; bears 0.56 as many"), (BI, "whole; press theirs 1.14 times ours"),
              (NC, "half, or whole if light ¼"), (BI, "whole; bears 0.45 as many"), (ND, OURS),
              (BI, "whole; bears 0.71 as many"), (BI, "whole; bears 0.56 as many"), (ND, "the very same lines"),
              (BI, "whole; they close in our sky")],
    "light": [(ND, "ours"), (NC, "sharp step sends 28% home"), (ND, "ours"), (ND, "ours; their electron feels half"),
              (NC, "sharp step sends 44% home"), (ND, "ours"), (ND, "ours, if two numbers change"),
              (NC, "sharp step sends 28% home"), (BA, "no light on that side"), (ND, "ours")],
    "not_theirs": [*[(ND, "old small hole; this was dark")] * 8, (BA, NONE), (BI, "from our own sky: true")],
    "chance": [(ND, "1 in 10^(7.5e27)")] * 10,
    "must_be": [*[(ND, "something shares our gravity and lines")] * 8, (BA, NONE), (BI, "a sender in our own sky")],
    "flip": [(ND, "wants its hand kept"), (BI, "nobody there to mind"), (BI, "laws don't mind, food does"),
             (BI, "nothing alive to mind"), (ND, "wants its hand kept"), (BI, "wants its hand turned"),
             (ND, "wants its hand kept"), (ND, "wants its hand kept"), (BA, "comes out on our side"),
             (NC, "time can't turn; hand kept")],
    "names": [(ND, "as written"), (BA, "62 in 100 atoms missing"), (ND, "as written"), (BA, "64 in 100 atoms missing"),
              (BI, "as written, lengths in atoms"), (ND, "as written"), (ND, "as written"),
              (BI, "as written, lengths in atoms"), (ND, "our own table"), (ND, "as written")],
    "body": [(ND, "70 kg, 310 K"), (BA, "three tonnes of metal"), (BI, "102 kg, 310 K"),
             (BA, "dry ice; a stone would do"), (NC, "8.5 m, at 12 K"), (ND, "70 kg, 310 K, their matter"),
             (ND, "70 kg, 310 K"), (NC, "5.5 m, at 30 K"), (BA, "no matter of its own"), (ND, "70 kg, 310 K")],
    "rest": [*[(ND, "E reads 1.00")] * 6, (ND, "1.00; deeper or lighter matter 1.41"), *[(ND, "E reads 1.00")] * 2,
             (NC, "the far end pays E")],
    "place": [(ND, "midway; gap up to 2.0"), (NC, "0.75 from us; gap 1.3"), (NC, "0.58 from us; gap 1.6"),
              (NC, "midway; at light ¼: 0.80, 1.2"), (NC, "0.85 from us; gap 1.2"), (NC, "midway; emptier and colder "
              "than us"),
              (NC, "lighter matter, then midway; gap 2.0"), (NC, "0.75 from us; gap 1.3"), (BA, "no plane of its own"),
              (NC, "two holes with one face")],
    "stay": [*[(NC, "nothing catches E")] * 8, (BA, "nothing there"), (NC, "nothing catches E")],
    "bar": [(NK, "no such flash known"), (BA, "a lack: no hydrogen"), (NK, "gap: weak force off, why?"),
            (BA, "count: no hydrogen, 803 or not"), (NK, "gap: light weak, why?"), (NK, "gap: matter turned, why?"),
            (NK, "gap: matter lighter, why?"), (NK, "gap: light weak, why?"), (BA, "one plane, one clock (684's "
            "reading)"),
            (NC, "known laws: owes 4 E")],
    "story": [(ND, "came; we gave it matter"), (BA, "nobody there to tell it"), (BI, "came; the copy is heavier"),
              (BI, "came; we can't build it"), (BI, "came; it hardly touched us"), (ND, "came; we gave it matter"),
              (BI, "came; our gravity had no part"), (BI, "came; it fits us, larger"), (BA, NONE),
              (BI, "came; go and ask who")],
    "planck": [*[(ND, "1")] * 3, (BI, "0.707, if our line is whole"), *[(ND, "1")] * 2, (BI, "0.707 alone or with "
    "lighter matter"),
               *[(ND, "1")] * 3],
}
KEYS = list(T)
MUT = None
_M = {}


def mu(k):
    return MUT == k


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def sheet(n):
    """key -> (answer, small, large, verdict); the sheets of d have other header words, so by place"""
    with open(os.path.join(R800, SHEETS[n] + ".tsv"), encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
    return {r[1]: r[2:6] for r in rows if len(r) >= 6}


def first(text, unit):
    m = re.search(r"([0-9][0-9.,]*(?:e[0-9]+)?)\s*" + unit, text)
    return float(m.group(1).replace(",", "")) if m else None


# -------------------------------------------------------------------------------- P1 one hole, one README, ten sheets
def hole(i):
    """from the bits alone: S = 2 pi^2 a^3 c^3/(4 G5 hbar)"""
    g5 = G * ELL[i]
    a = (BITS * math.log(2) * 4 * g5 * HB / (2 * math.pi**2 * C**3)) ** (1 / 3)
    E = 3 * math.pi * C**4 * a * a / (8 * g5)
    q = 1.03 * HB * C / a
    return dict(a=a, E=E, kg=E / C**2, gev=q / EV / 1e9, n=E / q, s=WRITE[i] * a / C, W=E * C / (WRITE[i] * a),
                odds=BITS * math.log10(2), pull=G * E / C**2, plane=a / (math.pi**2 * ELL[i]))


def p1():
    h = [hole(0), hole(1)]
    bad, seen = [], 0
    want = {("before", r"kg"): "kg", ("light", r"GeV"): "gev"}
    if mu("P1"):
        h[1]["kg"] *= 1.2
    for n in COLS:
        s = sheet(n)
        for (key, unit), name in want.items():
            for i in (0, 1):
                v = first(s[key][1 + i], unit)
                if v is not None:
                    seen += 1
                    if not near(v, h[i][name], 0.02):
                        bad.append((n, key, i, v))
    odds = {n: [re.findall(r"[0-9.]+e27", v)[0] for v in sheet(n)["chance"][1:3]] for n in COLS}
    unlike = [n for n, v in odds.items() if v[0] != v[1]]
    ok = not bad and seen >= 30 and h[0]["odds"] == h[1]["odds"] and near(h[0]["n"], 4.0e27, 0.01)
    return ok, ("weight %.1f, %.2f kg, %.1f, %.3f GeV, %.0f s, %.1f h, %.2e, %.2e W, %.2e grains; pull at 1 m %.2e, "
                "%.2e: "
                "%d numbers of the sheets agree to 2 in 100. Odds 1 in 10^(%.2e) at BOTH sizes; the sheets of %s "
                "have two "
                "unlike ones (their radius was rounded). A plane weighs on the hole by %.1e, %.1e of E" % (
                    h[0]["kg"], h[1]["kg"], h[0]["gev"], h[1]["gev"], h[0]["s"], h[1]["s"] / 3600, h[0]["W"], h[1]["W"],
                    h[0]["n"], h[0]["pull"], h[1]["pull"], seen, h[0]["odds"], ", ".join(unlike), h[0]["plane"],
                    h[1]["plane"]))


# --------------------------------------------------------------------------------------------------- P2 the dark spot
def p2():
    """light that just gets by a round hole of the bulk: least of r/root(1 - 1/r^2)"""
    r = np.linspace(1.01, 5, 400001)
    b = (r / np.sqrt(1 - r**(-2.0 if not mu("P2") else -1.0))).min()
    return near(b, 2, 1e-6), "the dark spot's radius is %.4f a, so 1.7e-17 or 4.3e-16 m is a radius, not a width" % b


# ---------------------------------------------------------------------------------------- P3 three ways to half our G
def p3():
    """(their metre, second, kilogram over ours; G in our units)"""
    p = math.sqrt(0.5)
    ways = {"bulk of its own, bent half": (1, 1, 1, 0.5, 0), "deeper in our bulk": (1 / p, 1 / p, p, 1, 1),
            "their matter 0.71 as heavy": (1 / p, 1 / p, p, 1, 1), "half a push, beside us": (1, 1, 1, 1, 1)}
    r = {}
    for n, (L, S, M, g, felt) in ways.items():
        r[n] = dict(G=g * M * S * S / L**3, E=S * S / (M * L * L), earth=9.82 * felt * S * S / L)
    old = 0.5 * 9.82 if not mu("P3") else 9.82                          # CASE-795's 4.9
    ok = near(r["deeper in our bulk"]["earth"], 13.9, 0.002) and near(r["half a push, beside us"]["earth"], 9.82, 1e-9)
    ok &= all(not near(v["earth"], old, 0.05) for v in r.values()) and near(r["deeper in our bulk"]["E"], 2**0.5, 1e-9)
    ok &= [round(v["G"], 9) for v in r.values()] == [0.5, 0.5, 0.5, 1.0]
    return ok, "; ".join("%s: gravity %.2f, E reads %.2f, our Earth pulls %.1f" % (n, v["G"], v["E"], v["earth"])
                         for n, v in r.items()) + "; 4.9 comes out of none"


# --------------------------------------------------------------------------- P4 side by side: one strength of gravity
def answer(p, l1, l2, D=1e-3, n=9000):
    """still pull of a weight on plane 1 or 2, read on 1 and 2.  Cells across the depth: (a^4 f')' = p^2 a^2 f - source;
    the strip between is unbent, outside a = e^(-y/l)"""
    top = 11.0 * max(l1, l2)
    y = np.r_[-np.linspace(0, top, n)[::-1] - D / 2, np.linspace(-D / 2, D / 2, 7)[1:-1], np.linspace(0, top, n) + D / 2]
    a = np.where(y < -D / 2, np.exp((y + D / 2) / l1), np.where(y > D / 2, np.exp(-(y - D / 2) / l2), 1.0))
    h, m = np.diff(y), (a[1:] + a[:-1]) / 2
    k = m**4 / h
    w = np.zeros(len(y))
    w[1:] += h / 2 * m**2
    w[:-1] += h / 2 * m**2
    M = np.zeros((3, len(y)))
    M[0, 1:], M[2, :-1] = -k, -k
    M[1] = p * p * w
    M[1, 1:] += k
    M[1, :-1] += k
    i, j = n - 1, len(y) - n
    out = []
    for s in (i, j):
        b = np.zeros(len(y))
        b[s] = 1
        f = solve_banded((1, 1), M, b)
        out.append((f[i] * p * p, f[j] * p * p))
    return out


def p4():
    l2 = 2.0 if not mu("P4") else 1.0
    f = answer(2e-3, 1.0, l2)
    one = max(abs(v / f[0][0] - 1) for r in f for v in r)
    deep = math.log(2) / 2                                              # e^(-2 y/l) = 1/2
    c = [deep * ELL[i] / 1.84 for i in (0, 1)]                          # the hole that would still reach there (P5)
    w = [(c[i] / hole(i)["a"]) ** 2 for i in (0, 1)]
    ok = one < 1e-3 and near(f[0][0], 2 / 3, 0.01) and 1e14 < w[0] < 4e14 and 5e19 < w[1] < 2e20
    return ok, ("push 1 and 1/2 a hair apart read %.4f and %.4f, one strength to %.0e; half of ours lies %.3f l down; "
                "a hole that both could run into then weighs %.0e, %.0e E (%.0e, %.0e kg)" % (
                    f[0][0], f[1][1], one, deep, *w, *(w[i] * hole(i)["kg"] for i in (0, 1))))


# --------------------------------------------------------------------------- P5 one hole, two planes that push unlike
def lane(T0, P, X=7.0):
    """a thin plane with lines P out of a hole of radius 1, square to it at latitude T0.  x = ln(2 rho); weight F dx
    root(1 + T'^2); m = F T'/root.  Gives its height far off and its draw, in s c^2"""
    def F(x, t):
        r = 0.5 * math.exp(x)
        u = 0.25 / r / r
        q = ((1 + u) * r * math.cos(t)) ** 4 + P * P
        ft = -2 * (1 - u) * r * ((1 + u) * r) ** 4 * math.cos(t)**3 * math.sin(t) / math.sqrt(q)
        return (1 - u) * r * math.sqrt(q), ft

    def go(x, y):
        f, ft = F(x, y[0])
        rt = math.sqrt(max(f * f - y[1] ** 2, 1e-300))
        return [y[1] / rt, ft * f / rt]
    x0 = 1e-4
    t, m = solve_ivp(go, (x0, X), [T0, x0 * F(x0, T0)[1] / 2], rtol=1e-8, atol=1e-11).y[:, -1]
    f = F(X, t)[0]
    d, r = m / math.sqrt(f * f - m * m), 0.5 * math.exp(X)
    R, z = r * math.cos(t), r * math.sin(t)
    q = R * R * (math.sin(t) + math.cos(t) * d) / (math.cos(t) - math.sin(t) * d)
    return z + q / R, 4 * math.pi * q


def curve(P, snap=1.4, n=12):
    P = round(P, 6)
    if P not in _M:
        top = math.acos(math.sqrt(P / snap))
        u = np.linspace(0, 1, n + 1)
        v = np.array([(0.0, 0.0)] + [lane(k * top, P) for k in u[1:]])
        _M[P] = PchipInterpolator(u, v[:, 0]), PchipInterpolator(u, v[:, 1])
    return _M[P]


def widest(P, push, light):
    """the widest gap at which the hole rests and is held: (gap, our share of it, draw).  P: our lines on our plane"""
    P2 = P / math.sqrt(push * light)
    if max(P, P2) >= 1.4:
        return None
    (h1, f1), (h2, f2) = curve(P), curve(P2)
    w, best = np.linspace(0, 1, 201), None
    for u in np.linspace(0.05, 1, 77):
        f = float(f1(u))
        g = push * f2(w) - f
        for k in np.nonzero(g[:-1] * g[1:] <= 0)[0]:
            v = brentq(lambda s: push * float(f2(s)) - f, w[k], w[k + 1])
            a, b = float(h1(u, 1)), float(h2(v, 1))
            if f > 0 and a > 0 and b > 0 and float(f1(u, 1)) / a + push * float(f2(v, 1)) / b > 0:
                D = float(h1(u) + h2(v))
                if best is None or D > best[0]:
                    best = (D, float(h1(u)) / D, f)
    return best


CASES = {"alike: x, c, a": (1, 1, (0.6, 0.8, 1.0, 1.2)), "z": (1, 1 / 1.30, (0.61, 0.70, 0.79, 0.88, 1.05)),
         "d": (0.5, 1, (0.6, 0.65, 0.675, 0.7, 0.75, 0.94)), "d, light half": (0.5, 0.5, (0.6, 0.64, 0.66, 0.69)),
         "y, e": (1, 0.31, (0.6, 0.66, 0.73, 0.77)), "b": (1, 0.2, (0.6, 0.617, 0.623)),
         "e, push 0.31": (0.31, 0.31, (0.36, 0.43)), "b, push 0.2": (0.2, 0.2, (0.2, 0.277))}


def holds():
    if "holds" not in _M:
        _M["holds"] = {n: {P: widest(P, s, q) for P in Ps} for n, (s, q, Ps) in CASES.items()}
    return _M["holds"]


def p5():
    r, best = holds(), {}
    for n, v in r.items():
        v = {P: k for P, k in v.items() if k}
        top = max(v, key=lambda P: v[P][0])
        best[n] = (*v[top][:2], top, min(k[1] for k in v.values()), max(k[1] for k in v.values()))
    if mu("P5"):
        best["b"] = best["y, e"]
    want = {"alike: x, c, a": (2.0, 0.5), "z": (1.64, 0.58), "d": (1.84, 0.54), "d, light half": (1.43, 0.70),
            "y, e": (1.30, 0.75), "b": (1.17, 0.85)}
    ok = all(near(best[n][0], g, 0.02) and abs(best[n][1] - s) < 0.02 for n, (g, s) in want.items())
    ok &= best["d"][3] < 0.5 < best["d"][4]                             # half a push: midway only at one count
    ok &= max(CASES["b"][1], best["b, push 0.2"][0]) < 0.5
    return ok, "widest gap in radii, the hole's place in it from our side (range over the lines): " + "; ".join(
        "%s %.2f at %.2f (%.2f to %.2f)" % (n, b[0], b[1], b[3], b[4]) for n, b in best.items())


# ------------------------------------------------------------------------------------------------------- P6 the lines
def p6():
    unit = [math.sqrt(MU0 * 3 * C**4 / (8 * math.pi * G * ELL[i]**2)) * 4 * math.pi * hole(i)["a"]**2 / QM
            for i in (0, 1)]
    more = 1 / math.sqrt(0.77) if not mu("P6") else 1.0                 # at the spot our own lines cost 0.77 of light's
    bear = {"y, e": math.sqrt(0.31), "b": math.sqrt(0.2), "d": math.sqrt(0.5), "z": 1 / more}
    # least charge x line over that place's own Planck constant: whole?
    turn = {"y, e, b, c, d, z": 1.0, "a": 0.5, "a, 803": 0.5 / 0.5, "a, two lines": 2 * 0.5}
    whole = [k for k, v in turn.items() if near(v % 1, 0, 1e-12) and v >= 1]
    ok = near(more, 1.14, 0.005) and "a" not in whole and len(whole) == 3 and near(unit[0], 1.4e9, 0.02)
    return ok, ("P = 1 is %.2e, %.2e lines of ordinary light; at the spot %.2f times as many, so from P = 0.6 on %.1e, "
                "%.1e and not 8.4e8, 3.3e7; the far plane bears %s of what ours bears; whole for %s; not for a(n) as "
                "it stands" % (*unit, more, 0.6 * unit[0] * more, 0.6 * unit[1] * more,
                               ", ".join("%s %.2f" % v for v in bear.items()), " / ".join(whole)))


# -------------------------------------------------------------------------------------- P7 a step in light's strength
def p7():
    f = (lambda q: ((1 - q) / (1 + q)) ** 2) if not mu("P7") else (lambda q: (1 - q) ** 2)
    r = {q: 100 * f(q) for q in (0.5, 0.31, 0.2)}
    ok = near(r[0.5], 11.1, 0.01) and near(r[0.31], 27.7, 0.01) and near(r[0.2], 44.4, 0.01)
    return ok, "a sharp step turns back %.0f, %.0f, %.0f in 100 at light 0.5, 0.31, 0.20 (in the tube 4, 15, 30: READ, "\
        "b_800)" % tuple(r.values())


# ---------------------------------------------------------------------------------------------- P8 what stops E there
def p8():
    lg = lambda q: math.log(183 / q * 7.5 ** (-1 / 3))
    km = {q: 0.030 * q**-6 * lg(1) / lg(q) for q in (0.5, 0.31, 0.2)}
    bond = {q: [BONDS * q * q / hole(i)["E"] for i in (0, 1)] for q in (1, 0.31, 0.2)}
    old = 1e-6 if not mu("P8") else 1e-9                                 # c, x, z, the far place: "1e-6 of E"
    felt = {q: [hole(i)["s"] * q * q for i in (0, 1)] for q in (0.25, 0.31, 0.2)}
    ok = near(km[0.31], 27, 0.02) and near(km[0.2], 345, 0.02) and near(km[0.5], 1.67, 0.02) and old > 40 * bond[1][1]
    ok &= near(bond[1][0], 7.8e-10, 0.01) and near(felt[0.31][0], 60, 0.01)
    return ok, ("water that stops all: %.1f, %.0f, %.0f km at light 0.5, 0.31, 0.20; all bonds of one body hold %.1e, "
                "%.1e of E here (not 1e-6), %.0e, %.0e at 0.31, %.0e, %.0e at 0.20; felt by their atoms' beat: a(n) "
                "%.0f s, %.1f h, e(n) %.0f s, %.1f h, b(n) %.0f s, %.0f min" % (
                    *km.values(), *bond[1], *bond[0.31], *bond[0.2], felt[0.25][0], felt[0.25][1] / 3600, felt[0.31][0],
                    felt[0.31][1] / 3600, felt[0.2][0], felt[0.2][1] / 60))


# ------------------------------------------------------------------------------- P9 what a neighbour may be, and ages
def p9():
    kinds = 3.045 + 8 / 7 * (11 / 4) ** (4 / 3)
    most = kinds * 0.64**4
    two = (most / 2 / kinds) ** 0.25
    now = (0.3 / kinds) ** 0.25
    age = {n: 4.6 / q**2 for n, q in (("e", 0.31), ("b", 0.2))}
    if mu("P9"):
        two = 0.64
    ok = near(two, 0.54, 0.01) and 0.4 < now < 0.5 and near(most, 1.25, 0.01) and near(age["e"], 48, 0.01)
    ok &= age["b"] > 100
    return ok, ("0.64 of our warmth is for one neighbour (%.2f kinds of neutrino), %.2f each for two, %.2f if only 0.3 "
                "kinds are free; as many beats as life took here are %.0f billion years at e(n), %.0f at b(n)" % (
                    most, two, now, age["e"], age["b"]))


# ------------------------------------------------------------------------------------------- P10 which hand comes out
def p10():
    """corner (two sideways arrows and the way it runs) in at a point n of our plane, out at g(n).  In order it runs out
    front first, else tail first.  Own eye: the plane's own up, away from the hole.  Planes: beside (theirs is ours
    turned over: up' = -up) or one and the same"""
    rng = np.random.default_rng(3)
    spot = {("beside", "same"): np.diag([1, 1, 1, -1.0]), ("beside", "opposite"): -np.eye(4),
            ("one plane", "same"): np.eye(4), ("one plane", "opposite"): -np.eye(4),
            ("one plane", "mirror"): np.diag([-1, 1, 1, 1.0])}
    up, res = np.array([0, 0, 0, 1.0]), {}
    for (pl, sp), g in spot.items():
        for order in (True, False):
            n = np.r_[rng.normal(size=3), 0]
            n /= np.linalg.norm(n)
            q, _ = np.linalg.qr(np.c_[n[:3], rng.normal(size=(3, 2))])
            t1, t2 = np.r_[q[:, 1], 0], np.r_[q[:, 2], 0]
            face = up if pl == "one plane" or mu("P10") else -up
            here = np.linalg.det(np.c_[t1, t2, -n, up])
            there = np.linalg.det(np.c_[g @ t1, g @ t2, (1 if order else -1) * (g @ n), face])
            res[pl, sp, order] = "kept" if here * there > 0 else "turned"
    b = {k[1:]: v for k, v in res.items() if k[0] == "beside"}
    o = {k[1:]: v for k, v in res.items() if k[0] == "one plane"}
    ok = [b[k] for k in (("same", True), ("opposite", True), ("same", False), ("opposite", False))] == [
        "kept", "turned", "turned", "kept"]
    ok &= o["opposite", True] == o["mirror", True] == "kept" and o["same", True] == "turned"
    return ok, ("planes back to back, by their own eye: %s. Both ends on our plane, in order (the only order one clock "
                "leaves): %s: so one way of two, not two of four" % (
                    "; ".join("%s spot, %s first: %s" % (k[0], "front" if k[1] else "tail", v) for k, v in b.items()),
                    "; ".join("%s %s" % (k[0], v) for k, v in o.items() if k[1])))


# ------------------------------------------------------------------ P11 who may turn time at the join and pay nothing
def p11():
    """regions with one arrow of time each; a way outside keeps it (+1), the join keeps (k = 1) or turns it (-1).  One
    arrow for all exists only if every ring of ways multiplies to +1"""
    def arrow(edges):
        s = {edges[0][0]: 1}
        for _ in edges:
            for a, b, k in edges:
                if a in s and b not in s:
                    s[b] = s[a] * k
                elif b in s and a not in s:
                    s[a] = s[b] * k
        return all(s[a] * s[b] == k for a, b, k in edges)
    shapes = {"two bulks": [], "one bulk, planes beside (212)": [("here", "there", 1)], "both ends in our universe":
              [("here", "there", 1)]}
    r = {(n, k): arrow([("here", "there", k), *e]) for n, e in shapes.items() for k in (1, -1)}
    if mu("P11"):
        r["one bulk, planes beside (212)", -1] = True
    ok = all(r[n, 1] for n in shapes) and [n for n in shapes if r[n, -1]] == ["two bulks"]
    return ok, ("time turned at the join (no bill) leaves one before and after for all only with %s; with one bulk, a "
                "neighbour and a far place of our own pay alike, 4 E, or have none in common" % "; ".join(
                    n for n in shapes if r[n, -1]))


# ----------------------------------------------------------------------------------------- P12 Planck length and time
def p12():
    """Gaussian: e^2 = alpha hbar c, one line's pole g = hbar c/(2 e): l_P^2 = hbar G/c^3 = 2 G e g/c^4"""
    al = 1 / 137.035999
    e, lp = math.sqrt(al * HB * C), math.sqrt(HB * G / C**3)
    g = HB * C / 2 / e
    same = near(math.sqrt(2 * G * e * g / C**4), lp, 1e-12)
    step = lambda G_, e_, g_: (math.sqrt(G_ * e_ * g_), e_ * g_)        # Planck length and constant over ours
    r = {"y, e": step(1, 0.31**0.5, 0.31**-0.5), "b": step(1, 0.2**0.5, 0.2**-0.5), "a, one line whole": step(1, 0.5, 1),
         "a, bulk's step two": step(1, 0.5, 2), "d alone": step(0.5, 1, 1), "d beside us": step(1, 1, 1)}
    hb = r["a, one line whole"][1]
    size, bond = hb**2 / 0.25, 0.25**2 / hb**2                          # atoms: hbar^2/(m e'^2), m e'^4/hbar^2
    lone = [Z for Z in range(1, 121) if 2 * Z == 1] if not mu("P12") else [1]   # whole atoms with one electron
    five = {"a, one line whole": hb ** (1 / 3), "d": 1.0}               # the bulk's own least length
    ok = same and near(r["a, one line whole"][0], 0.5**0.5, 1e-12) and near(r["d alone"][0], 0.5**0.5, 1e-12)
    ok &= all(near(r[k][0], 1, 1e-12) for k in ("y, e", "b", "a, bulk's step two", "d beside us")) and not lone
    ok &= near(size, 1, 1e-12) and near(bond, 0.25, 1e-12)
    return ok, ("l_P^2 = 2 G e g/c^4 holds; over ours: %s. a(n) with half our Planck constant: its element n is still "
                "our 2n, as wide, a quarter as firm (%.0f K); whole atoms with one electron: %d. The bulk's least "
                "length "
                "there %.2f of ours, at d(n) %.0f" % (", ".join("%s %.3f" % (k, v[0]) for k, v in r.items()), 310 * bond,
                                                   len(lone), five["a, one line whole"], five["d"]))


# -------------------------------------------------------------------------------- P13 the ten as an index (cypher.py)
def cypher():
    if "cypher" not in _M:
        sp = importlib.util.spec_from_file_location("cypher_800", CYPHER)
        m = importlib.util.module_from_spec(sp)
        sys.modules["cypher_800"] = m
        sp.loader.exec_module(m)
        _M["cypher"] = m
    return _M["cypher"]


ORDERS = {"under barred": (ND, BI, NC, NK, BA), "lowest": (NK, ND, BI, NC, BA), "over barred": (ND, BI, NC, BA, NK)}


def p13():
    c, keys = cypher(), [k for k in KEYS if k != "planck"]
    row = {n: tuple(T[k][i][0] for k in keys) for i, n in enumerate(COLS)}
    twins = sorted({tuple(sorted((a, b))) for a in COLS for b in COLS if a < b and row[a] == row[b]})
    asked = {}
    for name, order in ORDERS.items():
        ix = c.Index("ten places", keys, sorted(set(row.values())), value_order={k: order for k in keys})
        S = c.op_algebra(ix, {"algebra_budget": 6000})[0]
        asked[name] = len(S) - len(ix.cells)
    # the staircase closure and the closure under better-of-two and worse-of-two are one thing: tried on seven questions
    few = ["differs", "before", "lines", "light", "names", "body", "bar"]
    ix = c.Index("few", few, sorted({tuple(T[k][i][0] for k in few) for i in range(10)}),
                 value_order={k: ORDERS["under barred"] for k in few})
    same = c.op_order(ix, {})[0] == c.op_algebra(ix, {})[0]
    if mu("P13"):
        same, twins = False, []
    ok = same and twins == [("b", "e")] and len(set(asked.values())) == 3 and min(asked.values()) > 100
    return ok, ("%d unlike rows of ten (alike: %s). Asked for and not there, by where 'not known' stands in the order: "
                "%s. "
                "Both closures alike on seven questions: %s" % (
                    len(set(row.values())), " and ".join(twins[0]) if twins else "-", asked, same))


# -------------------------------------------------------------------- P14 the table, its words, and the one statement
def p14():
    ok = all(len(T[k]) == 10 for k in KEYS) and all(1 <= len(v[1].split()) <= 6 for k in KEYS for v in T[k])
    moved = [(n, k) for i, n in enumerate(COLS) for k in KEYS if k != "planck" and sheet(n)[k][3] != T[k][i][0]]
    const = [k for k in KEYS if len({T[k][i] for i in range(8)}) == 1]
    # what reaches the hole: push, light at the spot, least charge over Planck constant, depth.  Alike in all four must
    # mean alike in every line that is told before matter is touched
    four = {"x": (1, 1, 1, 0), "c": (1, 1, 1, 0), "z": (1, 1.3, 1, 0), "a": (1, 1, 0.5, 0), "b": (1, .2, 1, 0),
            "d": (.5, 1, 1, 0), "e": (1, .31, 1, 0), "y": (1, .31, 1, 0)}
    if mu("P14"):
        four["z"] = (1, 1, 1, 0)
    mid = {n: T["place"][COLS.index(n)][1].startswith("midway") for n in four}
    ln = {n: T["lines"][COLS.index(n)] for n in four}
    pairs = [(m, n) for m, n in itertools.combinations(four, 2) if four[m] == four[n]]
    ok &= all(mid[n] == (v[:2] == (1, 1)) for n, v in four.items() if n != "d")
    ok &= all(ln[m][0] == ln[n][0] for m, n in pairs) and len(pairs) == 2
    ok &= const == ["not_theirs", "chance", "must_be", "stay"]
    return ok, ("17 lines, ten places, at most six words. By the one rule %d of the sheets' 160 verdict words had to "
                "change. Alike to the word at all eight positions: %s. Places alike in the four numbers: %s" % (
                    len(moved), ", ".join(const), pairs))


def p15():
    p = os.path.join(HERE, "COMPARE-800.md")
    with open(p, encoding="utf-8") as f:
        L = f.read().rstrip("\n").split("\n")
    wide = [i + 1 for i, s in enumerate(L) if len(s) > (120 if not mu("P15") else 60)]
    at = [i for i, s in enumerate(L) if s.startswith("**For M, in plain words.**")]
    ok = len(L) <= 116 and not wide and len(at) == 1 and len(L) - at[0] <= 10
    with open(os.path.join(HERE, "COMPARE-800.tsv"), encoding="utf-8") as f:
        ok &= f.read() == tsv()
    return ok, "page: %d lines, too long: %s, for M %s lines; the table on disk is the table here" % (
        len(L), wide, [len(L) - i for i in at])


def tsv():
    out = ["\t".join(["line", "question"] + [n if len(n) > 1 else n + "(n)" for n in COLS])]
    for i, k in enumerate(KEYS):
        out.append("\t".join([str(i + 1), k] + ["%s: %s" % v for v in T[k]]))
    return "\n".join(out) + "\n"


CHECKS = [("P%d" % (i + 1), f) for i, f in enumerate((p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15))]


def main():
    global MUT
    if "--write" in sys.argv:
        with open(os.path.join(HERE, "COMPARE-800.tsv"), "w", encoding="utf-8") as f:
            f.write(tsv())
        return 0
    t = time.time()
    if "--mutants" in sys.argv:
        left = []
        for n, f in CHECKS:
            MUT = n
            if f()[0]:
                left.append(n)
        MUT = None
        print("%d mutants, %s, %.0f s" % (len(CHECKS), "NOT caught: %s" % left if left else "all caught",
                                          time.time() - t))
        return bool(left)
    bad = 0
    for n, f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s %s  %s" % (n, "good" if ok else "BAD ", text))
    print("%d of %d good, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
