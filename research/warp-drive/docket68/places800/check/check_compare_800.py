#!/usr/bin/env python3
"""check_compare_800.py -- second reader of COMPARE-800 and of the ten sheets of item 800.  Beside CHECK-COMPARE-800.md.

Own code, own roads.  It reads the sheets, the comparison's table and two data files of the record (the mass table and
the isotopes); it imports no script of the record.
  exact:    q4 (light planes, gap to nought), q5, q8, q10, q11, q13
  computed: q1, q2, q3, q6, q7, q14, q15, q16
  estimate: q9, q12, q17
  READ:     l; bits 2.5e28; writes; lines snap at 1.4 and P = 1 is 1.4e9 lines (CORE-792); light's share 0.7688 at the
            spot (OPEN-HOLDER-784); all bonds 1.1947e10 J (ENERGY-785); plane's thickness over the mouth's radius 2e-5 to
            1e-4 (OPEN-OPENING-761, 5); a body's make-up by weight; today's 0.14 and 2.990 +- 0.070 kinds are search
            extracts (2025, 2026), not opened
  recalled: light's length in water 36.1 g/cm^2, a photon on a nucleon 0.12 mb, light's part of neutron less proton 1 MeV
  assumed:  676's law, thin still planes, one snap for all planes
Closed here, not used: how anything is read or sorted there; coupled sides; quiet states at a face.
Run: python3 check_compare_800.py [--selftest | --mutants]
"""

import glob
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from scipy.interpolate import CubicSpline  # noqa: E402
from scipy.special import k1e, kve  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
R800 = os.path.dirname(HERE)
ROOT = (glob.glob("/home/*/*/tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv") or [""])[0].split("tables/ciaaw")[0]
C, HB, G, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
ELL, BITS, WRITE, MIX = (0.667e-9, 10.607e-6), 2.5e28, (2.2e28, 9.3e28), 0.7688
FILES = dict(
    x="cx/SHEET-x",
    y="ye/SHEET-y",
    z="z/SHEET-z",
    a="a/SHEET-a",
    b="b/SHEET-b",
    c="cx/SHEET-c",
    d="d/SHEET-d",
    e="ye/SHEET-e",
    OTHERSIDE="cx/SHEET-OTHERSIDE",
    OWNPLACE="cx/SHEET-OWNPLACE",
)
NAMES = list(FILES)
MUT, KEEP, CELLS = None, {}, {}


def mu(n):
    return MUT == n


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def lines(path):
    with open(path, encoding="utf-8") as f:
        return [s.rstrip("\n").split("\t") for s in f]


def table():
    if "table" not in KEEP:
        KEEP["table"] = {
            r[1]: dict(zip(NAMES, r[2:])) for r in lines(os.path.join(R800, "compare", "COMPARE-800.tsv"))[1:]
        }
    return KEEP["table"]


def sheets():
    if "sheets" not in KEEP:
        KEEP["sheets"] = {
            n: {r[1]: r[2:6] for r in lines(os.path.join(R800, p + ".tsv"))[1:]} for n, p in FILES.items()
        }
    return KEEP["sheets"]


def cell(place, line, mine, tol, pat=r"([0-9]+(?:\.[0-9]+)?)", which=0):
    """one cell of the comparison's table against my number"""
    got = re.findall(pat, table()[line][place].split(": ", 1)[1])
    ok = len(got) > which and near(float(got[which]), mine, tol)
    CELLS[place, line, which] = ok
    return ok


# ------------------------------------------------------------------------------------------------- q1 the one object
def hole(i):
    g5 = G * ELL[i]
    a = (BITS * math.log(2) * 2 * g5 * HB / (math.pi**2 * C**3)) ** (1 / 3)
    return a, 3 * math.pi * C**4 * a * a / (8 * g5)


def q1():
    out, ok = [], True
    for i in (0, 1):
        a, E = hole(i)
        q, t = 1.03 * HB * C / a, WRITE[i] * a / C
        out.append((a, E / C**2, q / EV / 1e9, t, E / t, E / q))
    r = np.linspace(1.05, 4, 300001)
    spot = float((r / np.sqrt(1 - r**-2.0)).min()) * (1 if not mu("q1") else 0.5)
    odds = BITS * math.log10(2)
    for n in NAMES:
        ok &= cell(n, "chance", odds, 0.01, r"\^\(([0-9.]+e[0-9]+)\)")
        for i in (0, 1):
            for key, unit, v in (("before", "kg", out[i][1]), ("light", "GeV", out[i][2])):
                m = re.search(r"([0-9.]+) %s" % unit, sheets()[n][key][1 + i])
                ok &= m is None or near(float(m.group(1)), v, 0.02)
    ok &= near(spot, 2, 1e-6) and near(spot * out[0][0], 1.7e-17, 0.01) and near(spot * out[1][0], 4.3e-16, 0.01)
    return (
        ok,
        "%.0f, %.2f kg; %.1f, %.3f GeV; %.0f s, %.1f h; %.2e, %.2e W; %.1e grains; dark within %.3f a = 1.7e-17, "
        "4.3e-16 m (a radius); odds 1 in 10^(%.2e) at both"
        % (
            out[0][1],
            out[1][1],
            out[0][2],
            out[1][2],
            out[0][3],
            out[1][3] / 3600,
            out[0][4],
            out[1][4],
            out[0][5],
            spot,
            odds,
        ),
    )


# ------------------------------------------------------------------------------- q2, q3 one hole, two unlike planes
def shapes(t0, P, S=200.0, n=900):
    """a thin plane with lines P out of a round hole of the bulk, radius 1.  My road: s = true distance from the face,
    r^2 = 1 + s^2, the hole's clock s/r; latitude t(s); weight 4 pi (s/r) root(r^4 cos^4 t + P^2) root(ds^2 + r^2 dt^2).
    Many latitudes at once, fixed steps in root(s).  Height far off, draw, weight, z and ring radius at the cut"""
    t = np.array(t0, float)

    def f(s, t):
        r2, c = 1 + s * s, np.cos(t)
        w = np.sqrt(r2 * r2 * c**4 + P * P)
        k = s / math.sqrt(r2)
        return k * w, -2 * k * r2 * r2 * c**3 * np.sin(t) / w

    def go(u, y):
        s = u * u
        F, Ft = f(s, y[0])
        r2 = 1 + s * s
        tp = y[1] / np.sqrt(np.maximum(r2 * (F * F * r2 - y[1] ** 2), 1e-300))
        q = np.sqrt(1 + r2 * tp * tp)
        return 2 * u * np.array([tp, Ft * q, F * q])

    U = np.linspace(0, math.sqrt(S), n + 1)
    s0 = U[1] ** 2
    F, Ft = f(s0, t)
    y = np.array([t + Ft / F * s0**2 / 4, Ft * s0 / 2, F * s0 / 2])
    for i in range(1, n):
        u, h = U[i], U[i + 1] - U[i]
        a = go(u, y)
        b = go(u + h / 2, y + h / 2 * a)
        c = go(u + h / 2, y + h / 2 * b)
        y = y + h / 6 * (a + 2 * b + 2 * c + go(u + h, y + h * c))
    s, r = S, math.sqrt(1 + S * S)
    t, m, e = y
    F = f(s, t)[0]
    tp = m / (r * np.sqrt(F * F * r * r - m * m))
    R, z = r * np.cos(t), r * np.sin(t)
    q = R * R * (s / r * np.sin(t) + R * tp) / (s / r * np.cos(t) - z * tp)
    return z + q / R, 4 * math.pi * q, 4 * math.pi * e, z, R


def branch(P, n=17):
    k = "b%.4f" % P
    if k not in KEEP:
        t = np.linspace(1e-6, math.acos(math.sqrt(P / 1.4)), n)
        h, d = shapes(t, P)[:2]
        x = np.linspace(0, 1, n)
        KEEP[k] = CubicSpline(x, h), CubicSpline(x, d)
    return KEEP[k]


def rest(P, push, light, more=1.0):
    """widest gap at which the hole rests and is held: gap, its place from our plane, draw.  Only push and P2 enter"""
    P2 = P * more / math.sqrt(push * light)
    if max(P, P2) >= 1.4:
        return None
    (h1, d1), (h2, d2) = branch(P), branch(P2)
    x, y = np.linspace(0, 1, 101), np.linspace(0, 1, 801)
    H, D, K = h2(y), push * d2(y), push * d2(y, 1) / h2(y, 1)
    best = None
    for u in x[1:]:
        a, f = float(h1(u)), float(d1(u))
        g = D - f
        for j in np.nonzero(g[:-1] * g[1:] <= 0)[0]:
            b = H[j] + (H[j + 1] - H[j]) * g[j] / (g[j] - g[j + 1])
            if f > 0 and a > 0 and b > 0 and d1(u, 1) / h1(u, 1) + K[j] > 0 and (best is None or a + b > best[0]):
                best = a + b, a / (a + b), f
    return best


def close(P, push, light, D=0.3):
    """the same with the planes only D apart: the hole's place"""
    (h1, d1), (h2, d2) = branch(P), branch(P / math.sqrt(push * light))
    x = np.linspace(0.002, 1, 1500)
    H, F, X, Y = h2(x), push * d2(x), h1(x), d1(x)
    g = Y - np.interp(D - X, H, F)
    i = int(np.nonzero((D - X > H[0]) & (g >= 0))[0][0])
    return float(X[i] / D)


PLACES = {
    "x": (1, 1, 1, (0.6,)),
    "z": (1, 1, 1 / math.sqrt(MIX), (0.74, 0.78, 0.82)),
    "d": (0.5, 1, 1, (0.65, 0.68, 0.7)),
    "d half": (0.5, 0.5, 1, (0.62, 0.64, 0.66)),
    "e": (1, 0.31, 1, (0.7, 0.74, 0.77)),
    "b": (1, 0.2, 1, (0.6, 0.61, 0.62)),
    "a, light 1/4": (1, 0.25, 1, (0.64, 0.68, 0.69)),
    "e, mixing not thinned": (1, 0.31, 1 / math.sqrt(MIX), (0.62, 0.65, 0.67)),
    "b, mixing not thinned": (1, 0.2, 1 / math.sqrt(MIX), (0.6, 0.62)),
}


def q2():
    res = {}
    for n, (p, q, more, Ps) in PLACES.items():
        res[n] = max((v for P in Ps if (v := rest(P, p, q, more))), default=None)
    if mu("q2"):
        res["b"] = res["e"]
    KEEP["rest"] = res
    ok = near(res["x"][0], 2.0, 0.01) and abs(res["x"][1] - 0.5) < 1e-3
    ok &= cell("x", "place", res["x"][0], 0.02) and res["b, mixing not thinned"] is None
    for n, tol in (("y", 0.02), ("e", 0.02), ("z", 0.02), ("b", 0.02)):
        g = res["e" if n == "y" else n]
        ok &= cell(n, "place", g[1], tol) and cell(n, "place", g[0], 0.04, which=1)
    ok &= near(res["d"][0], 1.84, 0.01) and abs(res["d"][1] - 0.54) < 0.012 and near(res["d half"][0], 1.44, 0.01)
    ok &= abs(res["d half"][1] - 0.69) < 0.015 and res["a, light 1/4"][1] > 0.75
    tight = {n: close(P, *PLACES[n][:2]) for n, P in (("d", 0.68), ("e", 0.74), ("b", 0.61), ("a, light 1/4", 0.68))}
    ok &= abs(tight["d"] - 0.45) < 0.01 and abs(tight["e"] - 0.69) < 0.01 and abs(tight["b"] - 0.76) < 0.01
    return ok, "widest gap in a, the hole's place in it from us: " + "; ".join(
        "%s %s" % (n, "none" if v is None else "%.2f at %.2f" % v[:2]) for n, v in res.items()
    ) + (". With the planes only 0.3 a apart: " + ", ".join("%s %.2f" % v for v in tight.items()))


def q3():
    """is the draw the slope of the weight?  Two shapes beside each other, cut at 30 and at 60 (the flat part taken off,
    what is left of the cut goes as 1 over it)"""
    bad = 0.0
    for t in (0.2, 0.35, 0.5):
        got = []
        for S in (30.0, 60.0):
            h, d, e, z, R = shapes([t - 0.01, t + 0.01], 1.0, S=S, n=2500)
            got.append(float(np.diff(e - 4 * math.pi * R**3 / 3)[0] / np.diff(h)[0] / d.mean()))
        bad = max(bad, abs((2 * got[1] - got[0]) * (1 if not mu("q3") else 1.2) - 1))
    bare = shapes([math.radians(15), math.radians(80)], 0.0)[1]
    ok = bad < 0.01 and bare[0] < 0 and near(bare[1], -2.73, 0.02)
    return ok, "weight's slope against the draw: off by %.4f at most; bare planes are pushed off, %.2f, %.2f" % (
        bad,
        -bare[0],
        -bare[1],
    )


# ------------------------------------------------------------------------------------ q4, q5 half gravity, and E there
def q4():
    """two light planes, bulk bent with reach l1 outside ours and l2 outside theirs, flat strip d between: the still pull
    at colour p, by Bessel's own solutions (own road: the two joins as a 2 by 2 matrix)"""

    def pull(p, l1, l2, d):
        k = [p * k1e(p * v) / kve(2, p * v) for v in (l1, l2)]
        c, s = p / math.tanh(p * d), p / math.sinh(p * d)
        return np.linalg.inv(np.array([[k[0] + c, -s], [-s, k[1] + c]])) * p * p

    far = pull(1e-3, 1.0, 2.0 if not mu("q4") else 1.0, 1e-7)
    near_ = pull(50.0, 1.0, 2.0, 1e-7)
    one = float(np.abs(far / far[0, 0] - 1).max())
    deep = math.log(2) / 2
    ok = one < 1e-6 and near(far[0, 0], 2 / 3, 1e-3) and near(near_[0, 0], near_[1, 1], 1e-3)
    c = [deep * ELL[i] / 1.84 / hole(i)[0] for i in (0, 1)]
    for n in ("y", "z", "a", "b", "c", "d", "e"):
        ok &= cell(n, "before", 9.82, 0.01)
    return (
        ok,
        "unlike pushes side by side: all four readings alike to %.0e (both %.4f); half of ours lies %.4f l down; a "
        "hole that reached so far would weigh %.0e, %.0e E" % (one, far[0, 0], deep, c[0] ** 2, c[1] ** 2),
    )


def q5():
    """what THEY read, from their metre, second and kilogram.  Pure number: gravity = G m^2/(h c)"""
    k = math.sqrt(0.5)
    way = {
        "own bulk": (0.5, 1, 1),
        "0.35 l down": (1, k, 0),
        "matter 0.71": (1, 1, k),
        "half push beside us": (1, 1, 1),
    }
    r = {}
    for n, (g, pace, m) in way.items():
        m1 = m or 1.0
        unit = 1 / m1  # their atoms' width and beat over ours
        E = 1 / (pace * m1)
        fall = 9.82 / pace / m1 if n != "own bulk" else 0.0  # a = g/pace, in their own units
        r[n] = dict(pure=g * m1 * m1 * pace * pace, E=E, last=pace / unit, fall=fall, lP=math.sqrt(g) * pace * m1)
    if mu("q5"):
        r["matter 0.71"]["E"] = 1.0
    m = r["matter 0.71"]
    ok = near(m["pure"], 0.5, 1e-12) and near(m["E"], 2**0.5, 1e-12) and near(m["fall"], 13.9, 0.002)
    ok &= near(m["lP"], k, 1e-12) and r["half push beside us"]["pure"] == 1 and r["own bulk"]["E"] == 1
    ok &= cell("d", "rest", 1.0, 1e-9) and cell("d", "rest", m["E"], 0.01, which=1) and cell("d", "planck", k, 0.001)
    ok &= all(not near(v["fall"], 4.9, 0.1) for v in r.values())
    return ok, "; ".join(
        "%s: gravity %.2f, E %.2f, lasts %.2f, Earth %.1f, Planck length %.3f"
        % (n, *(v[j] for j in ("pure", "E", "last", "fall", "lP")))
        for n, v in r.items()
    )


# ----------------------------------------------------------------------------------------- q6, q7 nuclei and the slip
HYD, NEU, HE4 = 7.28897106, 8.0713181, 28.2957


def nuclei():
    if "nuc" in KEEP:
        return KEEP["nuc"]
    ex, iso = {}, {}
    for f in lines(ROOT + "extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"):
        if not f[0].startswith("#"):
            ex[int(f[0]), int(f[1])] = float(f[4]) / 1000, f[6].strip()
    for f in lines(ROOT + "tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv"):
        if f[0].isdigit():
            iso.setdefault(int(f[0]), []).append((float(f[3] or f[7] or 0), int(f[2])))
    z, n, b = np.array(
        [(z, n, z * HYD + n * NEU - v[0]) for (z, n), v in ex.items() if v[1] == "M" and z + n >= 16]
    ).T
    a, best = z + n, None
    for w in np.linspace(1.2, 1.6, 81):  # my fit: straight, but for this one number
        X = np.c_[
            a,
            -(a ** (2 / 3)),
            -z * (z - 1) / a ** (1 / 3),
            -((n - z) ** 2) / a / (1 + w * a ** (-1 / 3)),
            ((z % 2 == 0) * 1.0 + (n % 2 == 0) - 1) / np.sqrt(a),
        ]
        c, off = np.linalg.lstsq(X, b, rcond=None)[:2]
        if best is None or off[0] < best[0]:
            best = off[0], w, c
    KEEP["nuc"] = ex, {k: max(v)[1] - k for k, v in iso.items()}, best[2], best[1], math.sqrt(best[0] / len(b))
    return KEEP["nuc"]


def bind(z, n, q=1.0):
    _, _, c, w, _ = nuclei()
    a = z + n
    return (
        c[0] * a
        - c[1] * a ** (2 / 3)
        - q * c[2] * z * (z - 1) / a ** (1 / 3)
        - c[3] * (n - z) ** 2 / a / (1 + w * a ** (-1 / 3))
        + c[4] * ((z % 2 == 0) * 1.0 + (n % 2 == 0) - 1) / np.sqrt(a)
    )


def steady(z, q, sign):
    """sign -1: a proton rids itself of light's weight as light weakens (right); +1: as three_tables.py has it"""
    n = np.arange(int(0.8 * z), int(2.5 * z) + 6, dtype=float)
    m = [d * (HYD - NEU + sign * (1 - q)) - bind(z + d, n - d, q) for d in (0, 1, -1)]
    return n[(m[0] <= m[1]) & (m[0] <= m[2])]


def lasts(z, q, sign):
    c = nuclei()[2]
    for n in steady(z, q, sign):
        if q * z * z / (z + n) > 82 * 82 / 208:
            continue
        e = HE4 + 0.75 * (1 - q) + bind(z - 2, n - 2, q) - bind(z, n, q)
        if e <= 0:
            return True
        a = z + n
        r, turn = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 2 * (z - 2) * 1.4399645 * q / e
        if turn > r:
            v, x = math.sqrt(2 * e / (4 * (a - 4) / a * 931.494)), r / turn
            g = 4 * (a - 4) / a * 931.494 * v / 197.32698 * turn * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
            if math.log10(2 * r * math.log(2) / (v * 2.998e23)) + 2 * g / math.log(10) > 17.5:
                return True
    return c is None


def limit(zs, sign, lo, hi):
    for _ in range(8):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if all(lasts(z, m, sign) for z in zs) else (lo, m)
    return lo


def q6():
    sets = ((range(60, 121), 0.6, 0.7), (range(121, 241), 0.28, 0.34), (range(241, 361), 0.18, 0.22))
    good = [limit(z, -1 if not mu("q6") else 1, a, b) for z, a, b in sets]
    slip = [limit(z, 1, a, b) for z, a, b in sets]
    miss = [z for z in range(121, 241) if not lasts(z, 0.31, -1)], [
        z for z in range(241, 361) if not lasts(z, 0.2, -1)
    ]
    np_ = 1.293 + (1 - 0.31)
    ok = all(a < b for a, b in zip(good, slip)) and near(good[1], 0.305, 0.004) and near(slip[1], 0.3105, 0.004)
    ok &= miss == ([237, 239, 240], [357, 359]) and near(np_, 2.0, 0.02)
    ok &= (
        cell("y", "differs", good[1], 0.02)
        and cell("e", "differs", good[1], 0.02)
        and cell("b", "differs", good[2], 0.02)
    )
    return (
        ok,
        "drop off by %.2f MeV; last from light %.3f, %.4f, %.4f down; with the record's sign %.3f, %.4f, %.4f; at"
        " 0.31 %s, at 0.20 %s miss by about 1 in 100 or less; neutron over proton 1.29 -> %.2f MeV, so the slip"
        " is one" % (nuclei()[4], *good, *slip, miss[0], miss[1], np_),
    )


WEIGHT = {
    "O": 0.613533,
    "C": 0.228291,
    "H": 0.099877,
    "N": 0.025683,
    "Ca": 0.014268,
    "P": 0.011129,
    "K": 0.001998,
    "S": 0.001998,
    "Na": 0.001427,
    "Cl": 0.001355,
    "Mg": 0.000271,
    "Fe": 0.00006,
}
ZED = dict(H=1, C=6, N=7, O=8, Na=11, Mg=12, P=15, S=16, Cl=17, K=19, Ca=20, Fe=26)
U = 1.66053907e-27


def atoms():
    ex, iso = nuclei()[:2]
    mass = lambda z, n: z + n + (ex[z, n][0] if (z, n) in ex else z * HYD + n * NEU - float(bind(z, n))) / 931.494
    return {e: 70 * w / (mass(ZED[e], iso[ZED[e]]) * U) for e, w in WEIGHT.items()}, mass, iso


def q7():
    at, mass, iso = atoms()
    tot = sum(at.values())
    H = 100 * at["H"] / tot
    odd = 100 * sum(v for e, v in at.items() if ZED[e] % 2) / tot
    two = sum(v * mass(ZED[e], (2 if not mu("q7") else 1) * iso[ZED[e]]) * U for e, v in at.items())
    mid = lambda z, q: z + (s := steady(z, q, -1))[len(s) // 2]
    heavy = [sum(v * mid(j + ZED[e], q) * U for e, v in at.items()) / 1e3 for j, q in ((120, 0.31), (240, 0.2))]
    ice = sum(v * mass(ZED[e] // 2, iso[ZED[e] // 2]) * U for e, v in at.items() if ZED[e] % 2 == 0)
    ok = cell("y", "names", H, 0.01) and cell("a", "names", odd, 0.01) and cell("z", "body", two, 0.01)
    ok &= near(two, 101.6, 0.002) and near(heavy[0], 3.0, 0.03) and near(heavy[1], 5.9, 0.03) and near(ice, 34, 0.02)
    ok &= cell("x", "body", 70, 1e-9) and cell("d", "body", 70, 1e-9) and near(at["O"] / at["C"], 2.018, 0.005)
    return (
        ok,
        "%.2e atoms, hydrogen %.0f in 100, odd numbers %.0f in 100; z(n)'s copy %.1f kg; by number 121 on %.2f t, "
        "241 on %.2f t; a(n): oxygen to carbon %.3f to 1, %.1f kg, gone above %.0f K"
        % (tot, H, odd, two, *heavy, at["O"] / at["C"], ice, 194.7 / 16),
    )


# -------------------------------------------------------------------------------- q8 what weaker light does to a body
def q8():
    """slow charges: every length as 1/q, every energy as q^2, so beats 1/q^2, strength q^5, weight a volume q^3"""
    p = 2 if not mu("q8") else 1
    tall, warm = {q: 1.7 / q for q in (0.5, 0.31, 0.2)}, {q: 310 * q**p for q in (0.5, 0.31, 0.2)}
    load = {q: q**3 / q / q**5 for q in (0.31, 0.2)}
    felt = {q: WRITE[0] * hole(0)[0] / C * q * q for q in (0.31, 0.25, 0.2)}
    age = [13.8 * q * q for q in (0.31, 0.2)]  # one bulk, one beginning (deduced)
    ok = cell("b", "body", tall[0.2], 0.01) and cell("b", "body", warm[0.2], 0.05, which=1)
    ok &= cell("e", "body", tall[0.31], 0.01) and cell("e", "body", warm[0.31], 0.01, which=1)
    ok &= near(warm[0.5], 78, 0.01) and near(load[0.2], 125, 1e-9) and near(load[0.31], 34, 0.02)
    ok &= near(9.82 / 125, 0.08, 0.02) and near(felt[0.31], 60, 0.01) and near(felt[0.25], 39, 0.01)
    return (
        ok,
        "b(n) %.1f m, %.1f K; e(n) %.2f m, %.1f K; d(n) with half light %.1f K; on our ground %.0f and %.0f times our"
        " burden; the blaze is felt as %.0f, %.0f, %.0f s at e(n), a(n), b(n); as old as our sky, e(n) and b(n) have"
        " had as many beats as %.2f, %.2f billion of our years"
        % (tall[0.2], warm[0.2], tall[0.31], warm[0.31], warm[0.5], load[0.2], load[0.31], *felt.values(), *age),
    )


# ------------------------------------------------------------------------------------- q9 what stops the light, steps
def q9():
    """barns a molecule of water: pairs (q^3 and a logarithm), free electrons (q^2), nucleons (q); q^3 in number"""
    pair0 = 7 / 9 * 18.015 / (6.022e23 * 36.08) * 1e24
    lg = lambda q: math.log(183 / q * 7.5 ** (-1 / 3))

    def km(q, gev, all_=True):
        x = gev / 0.511e-3
        el = 0.2495 / x * (math.log(2 * x) + 0.5) * 10
        nu = (0.12e-3 if gev > 5 else 0.2e-3) * 18.015
        s = pair0 * q**3 * lg(q) / lg(1) + (el * q * q + nu * q if all_ else 0)
        return math.log(4e27) / (s * 1e-24 * 3.343e22 * q**3) / 1e5

    pw = 6 if not mu("q9") else 3
    r = {q: (km(q, 24, False), km(q, 24), km(q, 0.95)) for q in (1, 0.5, 0.31, 0.2)}
    nolog = 0.030 * 0.31**-pw
    back = {q: 100 * ((1 - q) / (1 + q)) ** 2 for q in (0.5, 0.31, 0.25, 0.2)}
    gray = 1.04 * 1.6022e-13 / 1e-3  # a grain on a square cm: 1.04 MeV cm^2/g, no shower
    R = math.sqrt(4e27 * gray / 4.5 / (4 * math.pi)) / 1e5  # km; half die at 4.5 gray
    ok = (
        near(r[0.2][0], 340, 0.02)
        and near(r[0.31][0], 27, 0.04)
        and near(nolog, 34, 0.01)
        and near(r[1][0], 0.030, 0.03)
    )
    ok &= (
        cell("y", "light", back[0.31], 0.02)
        and cell("e", "light", back[0.31], 0.02)
        and cell("b", "light", back[0.2], 0.02)
    )
    ok &= near(back[0.5], 11, 0.02) and 600 < R < 1600
    bonds = [1.1947e10 / hole(i)[1] for i in (0, 1)]
    ok &= near(bonds[0], 7.8e-10, 0.02) and near(bonds[1], 2.0e-8, 0.03)
    return (
        ok,
        "water that stops all, pairs alone: %.0f m, %.1f, %.0f, %.0f km at 1, 0.5, 0.31, 0.2; with the other ways"
        " %.0f and %.0f km at 0.2; 34 km for e(n) leaves out a logarithm; sharp steps send home %s in 100; a body's"
        " bonds %.1e, %.1e of E; half die within some %.0f km"
        % (
            1e3 * r[1][0],
            r[0.5][0],
            r[0.31][0],
            r[0.2][0],
            r[0.2][1],
            r[0.2][2],
            ", ".join("%.0f" % v for v in back.values()),
            *bonds,
            R,
        ),
    )


# --------------------------------------------------------------------------------------------- q10 a(n) and whole lines
def q10():
    """a line turns a wave by (steps of charge) x (lines).  Pushes: step x step x light's strength there"""
    built = dict(steps=(1.0, 0.5), light=1.0)  # proton, electron, as the sheet has it
    other = dict(
        steps=(2.0, 1.0), light=0.25 if not mu("q10") else 1.0
    )  # one step and two, light a quarter as strong
    push = lambda w: tuple(w["light"] * a * b for a, b in ((w["steps"][0],) * 2, w["steps"], (w["steps"][1],) * 2))
    same = push(built) == push(other) == (1.0, 0.5, 0.25)
    whole = [all(near(s % 1, 0, 1e-12) for s in w["steps"]) for w in (built, other)]
    neutrino = other["steps"][0] - other["steps"][1]  # neutron -> proton + electron + this
    bear = {n: math.sqrt(p * q) for n, (p, q) in dict(y=(1, 0.31), e=(1, 0.31), b=(1, 0.2), d=(0.5, 1)).items()}
    ok = same and whole == [False, True] and neutrino == 1.0
    for n, v in bear.items():
        ok &= cell(n, "lines", v, 0.02)
    ok &= cell("z", "lines", 1 / math.sqrt(MIX), 0.01) and "half" in table()["lines"]["a"]
    CELLS["a", "lines", 0] = whole[0] is False
    return (
        ok,
        "proton 1, electron 1/2 at our light, or proton 2, electron 1 at a quarter of it: the same three pushes %s; "
        "our one line is whole: %s, %s; then a line costs 4 times as much there and their plane bears %.2f of ours"
        % (push(other), *whole, math.sqrt(other["light"])),
    )


# ------------------------------------------------------------------------------------------------------- q11 Planck
def q11():
    lp = math.sqrt(HB * G / C**3)
    e = math.sqrt(HB * C / 137.035999)
    g = HB * C / (2 * e)
    ident = near(math.sqrt(2 * G * e * g) / C**2, lp, 1e-12)
    # half the Planck constant, G the same number = all weights doubled, gravity halved, in words of one constant
    h, big = 0.5, 0.5
    pure_half_h = 1.0 / h  # G m^2/(h c) with h half: 2
    say = dict(m=1 / h, G=h)  # one h: weights up by 2, G down by 2
    pure_one_h = say["G"] * say["m"] ** 2
    thick = {n: math.sqrt(q) for n, q in (("y, e", 0.31), ("a", 0.25), ("b", 0.2), ("d", 0.5))}  # one number for both
    ok = (
        ident and near(pure_half_h, pure_one_h if not mu("q11") else 1.0, 1e-12) and near(math.sqrt(big), 0.707, 1e-3)
    )
    ok &= cell("a", "planck", math.sqrt(h), 0.001)
    for n in ("x", "y", "z", "b", "c", "e", "OTHERSIDE", "OWNPLACE"):
        ok &= cell(n, "planck", 1.0, 1e-9)
    return (
        ok,
        "l_P^2 = 2 G e g/c^4: %s; half h with G kept is weights doubled and gravity halved; if one number sets light"
        " and gravity: %s of ours" % (ident, ", ".join("%s %.2f" % v for v in thick.items())),
    )


# ------------------------------------------------------------------------------------------- q12 what a neighbour may be
def q12():
    light = 8 / 7 * (11 / 4) ** (4 / 3)
    twin = light + 3.044
    warm = lambda extra, kinds=twin: (extra / kinds) ** 0.25
    old = twin * 0.64**4
    now = [warm(v if not mu("q12") else 1.25) for v in (0.30, 0.14, 2.990 + 2 * 0.070 - 3.044)]
    ok = near(twin, 7.45, 0.01) and near(old, 1.25, 0.01) and 0.3 < now[2] < now[1] < now[0] < 0.46
    ok &= near((old / 2 / twin) ** 0.25, 0.54, 0.01)
    many = (twin + 3.044 - 2.990) / 0.070
    return (
        ok,
        "a neighbour as warm as we are counts as %.2f kinds of neutrino (%.0f times today's error); 0.64 stands for"
        " %.2f kinds, 0.54 is each of two; 0.30, 0.14 and %.2f kinds leave %.2f, %.2f, %.2f of our warmth; z(n)"
        " without neutrinos counts %.2f, so %.2f; matter: ours is 1 part of the 5.4 that has room"
        % (twin, many, old, 2.990 + 0.14 - 3.044, *now, light, warm(0.14, light)),
    )


# ------------------------------------------------------------------------------------------ q13 hands, and one clock
def q13():
    """by pencil: out at the spot g(n); a corner of two sideways arrows and the way it runs.  Its hand by the plane's own
    up.  Same spot: the way turns, sideways arrows stay.  Opposite spot: sideways arrows turn, the way stays"""
    kept = {}
    for spot in ("same", "opposite"):
        for first in ("front", "tail"):
            side, way = (1, -1) if spot == "same" else (-1, 1)  # sign of each sideways arrow; of the way
            way *= 1 if first == "front" else -1
            for up, name in ((-1, "back to back"), (1, "same way or our own plane")):
                kept[name, spot, first] = side * side * way * up == 1
    b = [v for k, v in kept.items() if k[0] == "back to back"]
    o = [v for k, v in kept.items() if k[0] != "back to back" and k[2] == "front"]
    # one before and after for all: walk any closed way; the join turns time (-1), a way round outside keeps it (+1)
    ring = lambda join, outside: join * outside > 0
    bill_free = {"two bulks": True, "one bulk": ring(-1, 1 if not mu("q13") else -1), "one universe": ring(-1, 1)}
    ok = sum(b) == 2 and sum(o) == 1 and kept["back to back", "same", "front"] and not bill_free["one bulk"]
    want = dict(x="kept", b="kept", c="turned", d="kept", e="kept", OWNPLACE="kept")
    for n, w in want.items():
        CELLS[n, "flip", 0] = w in table()["flip"][n]
        ok &= CELLS[n, "flip", 0]
    return (
        ok,
        "hand kept in %d ways of 4, on our own plane in %d of 2; time may turn at the join and all keep one order: %s"
        % (sum(b), sum(o), bill_free),
    )


# --------------------------------------------------------------------------------- q14, q15 the table and the index
def q14():
    T, S = table(), sheets()
    moved = [(k, n) for k in S["x"] for n in NAMES if S[n][k][3] != T[k][n].split(": ")[0]]
    unlike = [k for k in S["x"] if S["x"][k] != S["c"][k]]
    ye = [k for k in S["x"] if S["y"][k] == S["e"][k]]
    fuller = [n for n in NAMES if "quarter" in T["place"][n]]
    harder = [(k, n) for k, n in moved if T[k][n].startswith("barred")]
    if mu("q14"):
        unlike = unlike[1:]
    ok = len(moved) == 46 and unlike == ["before", "place", "bar"] and len(ye) == 8 and fuller == []
    # [2026-12-27, after the corrections were worked into the table: d(n)'s place no longer reads barred]
    ok &= sorted(harder) == [("names", "y")] and all(
        len(T) == 17 and len(v) == 10 for v in T.values()
    )
    return (
        ok,
        "%d of 160 verdict words changed; made harder to 'barred': %s; c(n) and x(n) alike in %d of 16; y(n) and e(n)"
        " in %d; the quarter stands in the cell of %s alone"
        % (len(moved), harder, 16 - len(unlike), len(ye), fuller),
    )


def closed(rows, order):
    """the rows as numbers, closed under the better and the worse of two, taken again and again: how many are added"""
    v = {w: i for i, w in enumerate(order.split("|"))}
    S = new = {tuple(v[w] for w in r) for r in rows}
    start = len(S)
    while new:
        new = {tuple(map(f, a, b)) for a in new for b in S for f in ((min, max) if not mu("q15") else (min,))} - S
        S = S | new
    return start, len(S) - start


def q15():
    orders = {
        "under barred": "no difference|by itself|needs a change|not known|barred",
        "over barred": "no difference|by itself|needs a change|barred|not known",
        "lowest": "not known|no difference|by itself|needs a change|barred",
    }
    word = {(n, k): table()[k][n].split(": ")[0] for k in table() if k != "planck" for n in NAMES}
    rows = lambda w: [[w[n, k] for k in table() if k != "planck"] for n in NAMES]
    mended = dict(word)
    mended["d", "place"], mended["d", "bar"] = "needs a change", "not known"
    asked = {n: closed(rows(word), o) for n, o in orders.items()}
    then = {n: closed(rows(mended), o)[1] for n, o in orders.items()}
    # [2026-12-27: before the corrections the table asked for 343, 552 and 737; it now holds d(n)'s two mended words]
    ok = [v for v in asked.values()] == [(9, 158), (9, 310), (9, 325)] and list(then.values()) == [158, 310, 325]
    return ok, "9 unlike rows, asked for besides: %s; with d(n)'s two words as I would have them: %s" % (asked, then)


# ----------------------------------------------------------------------------------------- q16 the one statement
def q16():
    """does the hole at rest know push and light apart from P2 = P/root(push x light)?  And what else could reach it"""
    a, b = rest(0.6, 0.8, 0.9), rest(0.6, 0.8, 0.45 * 2 if not mu("q16") else 0.45)
    P2 = 0.6 / math.sqrt(0.5 * 0.62), 0.6 / math.sqrt(1 * 0.31)
    twin = rest(0.6, 0.5, 0.62), rest(0.6, 1, 0.31)  # same P2, unlike push: unlike rest
    fall = 5.670374e-8 * 2.725**4 * math.pi * (2 * hole(0)[0]) ** 2 * WRITE[0] * hole(0)[0] / C / hole(0)[1]
    plane = [hole(i)[0] / (math.pi**2 * ELL[i]) for i in (0, 1)]
    thick = 2e-5, 1e-4
    ok = (
        a == b
        and near(*P2, 1e-12)
        and abs(twin[0][1] - twin[1][1]) > 0.02
        and fall < 1e-50
        and thick[0] > 1e3 * plane[0]
    )
    return (
        ok,
        "the rest needs two numbers, push and the lines' weight there (P2); push unlike at one P2 moves the hole from"
        " %.2f to %.2f; their sky's warmth brings %.0e of E; a plane's own weight %.0e, %.0e of E, but its thickness"
        " is %.0e to %.0e of the radius" % (twin[1][1], twin[0][1], fall, *plane, *thick),
    )


# -------------------------------------------------------------------------------------- q17 odds and ends of the sheets
def q17():
    E = [hole(i)[1] for i in (0, 1)]
    au = math.sqrt(4e27 / 10 / 4 / math.pi) / 1.496e11
    met = 2 * 70 * C**2
    pions = [2e26 * 0.13957 * 1.6022e-10 / E[0], 8e24 * 0.13957 * 1.6022e-10 / E[1]]
    grow = 1e10**2 if not mu("q17") else 1e10**3
    pion = 2.603e-8 * grow / 3.156e7  # years, if the weak force is 1e10 times weaker
    shell = [math.sqrt(n / 2) / 125.2 * 1.9733e-16 for n in (1.4e9, 5.4e7)]
    old = [4.57 / q**2 for q in (0.31, 0.2)]
    ok = near(au, 38, 0.02) and near(met / E[0], 0.81, 0.02) and near(met / E[1], 21, 0.03)
    ok &= (
        near(pions[0], 3e-4, 0.05)
        and near(pions[1], 3e-4, 0.05)
        and 5e4 < pion < 1e5
        and near(shell[0], 4.2e-14, 0.01)
    )
    ok &= near(4 * E[0], 6.2e19, 0.01) and near(4 * E[1], 2.4e18, 0.03) and near(24 / 0.011, 2200, 0.02)
    ok &= near(E[0] / (101.6 * C**2), 1.69, 0.01) and near(old[0], 48, 0.02) and near(shell[1], 8.2e-15, 0.01)
    return (
        ok,
        "a flash seen to %.0f Sun distances; a body and its opposite %.2f, %.0f E; pions hold %.1e, %.1e of E and"
        " last %.0e years at 1e10 times weaker; shell %.1e, %.1e m; 4 E = %.1e, %.1e J; as many beats as life took"
        " here: %.0f, %.0f billion years at e(n), b(n)"
        % (au, met / E[0], met / E[1], *pions, pion, *shell, 4 * E[0], 4 * E[1], *old),
    )


def q18():
    """cells counted, and the page's own form"""
    good = sum(CELLS.values())
    places = {k[0] for k in CELLS}
    with open(os.path.join(HERE, "CHECK-COMPARE-800.md"), encoding="utf-8") as f:
        L = f.read().rstrip("\n").split("\n")
    wide = [i + 1 for i, s in enumerate(L) if len(s) > (120 if not mu("q18") else 60)]
    at = [i for i, s in enumerate(L) if s.startswith("**For M, in plain words.**")]
    ok = (
        good == len(CELLS) >= 40
        and len(places) == 10
        and len(L) <= 110
        and not wide
        and len(at) == 1
        and len(L) - at[0] <= 8
    )
    return (
        ok,
        "%d of %d numbers in the table's cells come out, over %d places; page %d lines, too long %s, for M %s"
        % (good, len(CELLS), len(places), len(L), wide, [len(L) - i for i in at]),
    )


CHECKS = [
    ("q%d" % (i + 1), f)
    for i, f in enumerate((q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16, q17, q18))
]


def main():
    global MUT
    t = time.time()
    if "--mutants" in sys.argv:
        for _, f in CHECKS[:-1]:
            f()
        left = []
        for n, f in CHECKS:
            MUT = n
            if f()[0]:
                left.append(n)
        MUT = None
        print(
            "%d mutants, %s, %.0f s"
            % (len(CHECKS), "NOT caught: %s" % left if left else "all caught", time.time() - t)
        )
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
