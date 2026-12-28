#!/usr/bin/env python3
"""check_cells_864.py -- second reader of CELLS-864.md (each of the wall table's 36 gaps, universe by universe).

Own code; nothing is imported from cells_864.py.  It reads the record's captures and the page's .tsv and .json, writes
nothing.

  c1   the 36 from the chart alone; steps short 1, 1, 2; five reasons for 36 cells                             exact
  c2   strong lines, own solver (Laguerre functions): published fixtures at one atomic unit                 computed
  c3   where 3d(-2) goes under 2s; 2p(-1) always lies between it and the first s; 4f, 5g come down as well  computed
  c4   no new orbit: 3d(-2) stays the lowest of its way of lying from no lines to strong ones               computed
  c5   one way of lines favours three of the 25, never six: lying and spin must turn together                  exact
  c6   published changes of ground state, in tesla: He, Li, Be, Ca                                             READ
  c7   other pulls: d level with the second s at r^2 only; the first s lowest in every one                  computed
  c8   the ten in lines: some meet again on the way; strong lines give seven steps, not ten; a short form (c8b) exact
  c9   what parts a pair: no still pull; lines, turning, and the push of unpaired electrons do                 exact
  c10  the seats' order is Hund's: it gives the ground terms of d1 to d10                           exact, READ, recalled
  c11  the numbers of the two eV tables from the captures, sulphur and chlorine from the new listings           READ
  c12  "the" 3d of an atom is a spread; the walk against the lowest and against the mean                READ, computed
  c13  what holds each of the ten: nine measured, cobalt's is NIST's own estimate                               READ
  c14  e(n), a(n), z(n): the numbers                                                                     exact, computed
  c15  gravity's share by a second road (one integral over the bulk's waves)                                computed
  c16  a sky that tears 3d open, with the turning's own wall; a sky gone before one turn                     estimate
  c17  lines: per area, distances from a hole, whole skies                                                  computed
  c18  light turned up: which of the ten's elements last, with textbook drop numbers                         estimate
  c19  the .json against the .tsv, and what it lacks for a picture                                              exact

python3 check_cells_864.py [--selftest | --mutants | --slider]
"""

import csv
import json
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import eval_genlaguerre, gammaln, j1, roots_genlaguerre, y1

HERE = os.path.dirname(os.path.abspath(__file__))


def root():
    p = HERE
    while p != "/":
        if os.path.exists(os.path.join(p, "LOWDIN-WALK.tsv")):
            return p
        p = os.path.dirname(p)
    return "/home/user/Claude-Method-Works"


ROOT = root()
RAW = os.path.join(ROOT, "extracted/archives/restore-point-2-13/spectra_raw")
CAP = os.path.join(ROOT, "extracted/archives/restore-point-2-13/captures")
Q2 = os.path.join(ROOT, "extracted/archives/spectra-levels-store/deliver/queue2")
NIST = os.path.join(ROOT, "tables/nist-levels")
MUT = set()
EV, HA, A0, B0 = 8065.543937, 27.211386, 5.29177211e-11, 2.350517e5
ME_U, TAU, G, C, HB = 5.48579909e-4, 2.4188843e-17, 6.6743e-11, 2.99792458e8, 1.054571817e-34
ALPHA, MUB, LINE = 7.2973526e-3, 0.46686448, 4.135667696e-15
ELL = (0.667e-9, 10.607e-6)


# ---- the chart -----------------------------------------------------------------------------------------------------
def chart():
    """the wall table: s in columns 1 and 2, d in 3 to 12, p in 13 to 18; helium drawn at 18.  A gap has filled cells on
    both sides"""
    out = []
    for row, have in ((1, {1, 18}), (2, {1, 2, *range(13, 19)}), (3, {1, 2, *range(13, 19)})):
        for c in range(1, 18):
            if c not in have:
                l, k = (0, c) if c < 3 else (2, c - 2) if c < 13 else (1, c - 12)
                half = 2 * l + 1
                out.append((row, c, row, l, l - (k - 1) % half, 1 if k <= half else -1))
    return out


# ---- one electron in lines, Laguerre functions ---------------------------------------------------------------------
def radial(l, nb, lam, power):
    """<r^power>, or for None the kinetic matrix, between functions r^l e^(-lam r) L_k^(2l+2)(2 lam r)"""
    x, w = roots_genlaguerre(nb + 14, 2 * l)
    k = np.arange(nb)
    norm = np.exp(0.5 * (gammaln(k + 1) - gammaln(k + 2 * l + 3)))
    p = np.array([n * eval_genlaguerre(int(i), 2 * l + 2, x) for i, n in zip(k, norm)])
    if power is not None:
        return (p * w * x**(2.0 + power)) @ p.T / (2 * lam)**power
    dp = np.array([-n * eval_genlaguerre(int(i) - 1, 2 * l + 3, x) if i else 0 * x for i, n in zip(k, norm)])
    d = l * p - x * p / 2 + x * dp
    return 0.5 * (2 * lam)**2 * ((d * w) @ d.T + l * (l + 1) * (p * w) @ p.T)


def across(l, nb, lam):
    """<r^2> between l and l + 2"""
    x, w = roots_genlaguerre(nb + 16, 2 * l + 4)
    f = lambda q: np.array([math.exp(0.5 * (math.lgamma(i + 1) - math.lgamma(i + 2 * q + 3))) *
                            eval_genlaguerre(i, 2 * q + 2, x) for i in range(nb)])
    return (f(l) * w * x**2) @ f(l + 2).T / (2 * lam)**2


def lined(g, m, odd=0, nl=8, nb=20):
    """lowest energies (hartree, no spin) of hydrogen in g atomic units of lines; odd: turned over along the lines"""
    lam = max(0.5 if m == 0 else 1.1 / (m + 1), 0.85 * math.sqrt(g))
    ls = [m + odd + 2 * i for i in range(nl)]
    h, q = np.zeros((nl * nb, nl * nb)), 0.0 if "no squeeze" in MUT else g * g / 8
    for i, l in enumerate(ls):
        a, b = slice(i * nb, (i + 1) * nb), slice((i + 1) * nb, (i + 2) * nb)
        c2 = (2 * l * l + 2 * l - 1 - 2 * m * m) / ((2 * l - 1) * (2 * l + 3))
        h[a, a] = radial(l, nb, lam, None) - radial(l, nb, lam, -1) + q * (1 - c2) * radial(l, nb, lam, 2)
        if i + 1 < nl:
            o = math.sqrt(((l + 1)**2 - m * m) * ((l + 2)**2 - m * m) / ((2 * l + 1) * (2 * l + 5))) / (2 * l + 3)
            h[a, b] = -q * o * across(l, nb, lam)
            h[b, a] = h[a, b].T
    return np.linalg.eigvalsh(h)[:3] - m * g / 2


def held(g, m, n=0, odd=0, **size):
    """how deep under the edge, lines run so that this way of lying is the low one"""
    return g / 2 - lined(g, m, odd, **size)[n]


# ---- other pulls ---------------------------------------------------------------------------------------------------
def pull(nu, l):
    lam, nb = {-1: (0.5, 34), 1: (1.5, 40), 2: (1.5, 50), 4: (2.6, 48)}[nu]
    v = radial(l, nb, lam, nu)
    return np.linalg.eigvalsh(radial(l, nb, lam, None) + (v if nu > 0 else -v))[:2]


# ---- the ten -------------------------------------------------------------------------------------------------------
def ladder(j):
    m = np.arange(j, -j - 1, -1.0)
    return np.diag(m), np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)


def ten(b, zeta, turn=0.0, push=0.0, still=None):
    """10 x 10: the spin's tie, lines (tesla), turning about the same way, unpaired neighbours' push, a still pull"""
    (lz, lp), (sz, sp) = ladder(2), ladder(0.5)
    a, s = np.kron(lz, np.eye(2)), np.kron(np.eye(5), sz)
    h = zeta * (np.kron(lz, sz) + 0.5 * (np.kron(lp, sp.T) + np.kron(lp.T, sp)))
    h = h + MUB * b * (a + 2.0023193 * s) + turn * (a + s) + push * s
    return h if still is None else h + np.kron(still, np.eye(2))


def any_still_pull(seed):
    """a random still pull on the five ways of lying (the same run backwards in time)"""
    r = np.random.default_rng(seed)
    a = r.normal(size=(5, 5)) + 1j * r.normal(size=(5, 5))
    a, k = a + a.conj().T, np.fliplr(np.diag([(-1.0)**m for m in range(5)]))
    return a + k @ a.conj() @ k.T


def meets(zeta, lo, hi):
    """fields between lo and hi at which two of the ten lie level"""
    jz = np.round(2 * np.diag(ten(0, 0, turn=1.0))).astype(int)
    blocks = [np.where(jz == v)[0] for v in range(-5, 6, 2)]
    lev = lambda b: np.concatenate([np.linalg.eigvalsh(ten(b, zeta)[np.ix_(i, i)]) for i in blocks])
    tag, bs = [n for n, i in enumerate(blocks) for _ in i], np.geomspace(lo, hi, 700)
    e, hits = np.array([lev(b) for b in bs]), []
    for i in range(10):
        for j in range(i):
            d = e[:, i] - e[:, j]
            for k in np.where(d[1:] * d[:-1] < 0)[0] if tag[i] != tag[j] else ():
                hits.append(brentq(lambda b: (lambda v: v[i] - v[j])(lev(b)), bs[k], bs[k + 1]))
    return sorted(hits)


# ---- data ----------------------------------------------------------------------------------------------------------
def tab(path):
    with open(path, encoding="utf-8") as f:
        return [x.rstrip("\n").split("\t") for x in f if x.strip() and x[0] != "#"]


def levels(name, conf):
    """(level, term, J), lowest first, from the capture or listing that holds this atom"""
    if name in ("SI", "ClI", "NaI"):
        with open(os.path.join(NIST, name + "_levels.csv"), encoding="utf-8") as f:
            rows = [(r[0], r[1], r[2], r[4]) for r in csv.reader(f) if len(r) > 4 and not r[0].startswith("#")]
    else:
        p = os.path.join(Q2 if name == "AlI" else RAW, name + ".tsv")
        rows = [r[:4] for r in tab(p) if len(r) > 3]
    if conf == "Limit":
        return float(next(r[3] for r in rows if r[1] == "Limit"))
    return sorted((float(r[3].strip("[]")), r[1], r[2]) for r in rows if r[0] == conf)


def edges():
    e, mark = {}, {}
    for r in tab(os.path.join(ROOT, "extracted/archives/method16-rp-b-data/LADDER-H-Ar-I-III.tsv"))[1:]:
        e[int(r[0]), int(r[2])] = float(r[6]) / EV
    for r in tab(os.path.join(CAP, "LADDER-K-Kr.tsv")):
        e[int(r[0]), int(r[1])], mark[int(r[0]), int(r[1])] = float(r[2]), r[3]
    return e, mark


HELD = {"Na": (11, "NaI", "2p6.3d", "NaI", "2p6.4s"), "Mg": (12, "MgI", "3s3d", "MgI", "3s4s"),
        "Al": (13, "AlI", "3s2.3d", "AlI", "3s2.4s"), "Si": (14, "SiI_LS", "3d", "SiI", "3s23p4s"),
        "P": (15, "PI", "3d", "PI", "4s"), "S": (16, "SI", "3s2.3p3.(4S*).3d", "SI", "3s2.3p3.(4S*).4s"),
        "Cl": (17, "ClI", "3s2.3p4.(3P).3d", "ClI", "3s2.3p4.(3P).4s"), "Ar": (18, "ArI", "3d", "ArI", "4s")}


def width(depth):
    n = math.sqrt(HA / 2 / depth)
    return (3 * n * n - (n - 1) * n) / 2 * A0 * 1e9


# ---- gravity in the atom, second road ------------------------------------------------------------------------------
def share(times, ell, mass=22.98977):
    """share of the depth: the cloud of 3d is averaged first, then one integral over the bulk's waves is left"""
    mean, lam = lambda m: (1 + 1.5 * m)**-6 / 9, ell / A0
    f = lambda u: mean(math.exp(u) / lam) / (j1(math.exp(u))**2 + y1(math.exp(u))**2)
    more = 0 if "plain gravity" in MUT else 8 / (3 * math.pi**2) * quad(
        f, -16, math.log(3e3 * max(lam, 1)), limit=800, epsrel=1e-10)[0]
    return G * times * mass * 1.6605391e-27 * 9.1093837e-31 / (HB * C * ALPHA) * (mean(0) + more) * 18


# ---- a sky that pulls ----------------------------------------------------------------------------------------------
def torn(wall):
    """growth (1/s) at which the way out for sodium's 3d lies open; the turning's own wall in or out"""
    r = np.linspace(6.5, 400, 40000)
    top = lambda h: np.max(-1 / r - h * h * r * r / 2 + (3 / r**2 if wall else 0))
    return brentq(lambda h: top(h) + 1.5221 / HA + h * h * 126 / 2, 1e-3, 1.2e-2) / TAU


# ---- drop, textbook numbers ----------------------------------------------------------------------------------------
def lasts(z, q):
    """textbook drop (15.75, 17.8, 0.711, 23.7 MeV); q: light over ours.  log10 of the longest life against alphas"""
    b = lambda z, a: 15.75 * a - 17.8 * a**(2 / 3) - 0.711 * q * z * (z - 1) / a**(1 / 3) - 23.7 * (a - 2 * z)**2 / a
    best = -99
    for a in range(int(1.6 * z), int(3.6 * z)):
        m = lambda y: -b(y, a) + (0.782 + (1 - q) * 0.75) * (a - y)
        if not (m(z) <= m(z - 1) and m(z) <= m(z + 1)):
            continue
        e = 28.2957 + 0.75 * (1 - q) + b(z - 2, a - 4) - b(z, a)
        if e <= 0:
            return 999
        rt, r0 = 2 * (z - 2) * 1.43996 * q / e, 1.2 * ((a - 4)**(1 / 3) + 4**(1 / 3))
        if rt > r0:
            x = r0 / rt
            best = max(best, -21 + 0.8686 * math.sqrt(8 * (a - 4) / a * 931.494 * e) / 197.327 * rt *
                       (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x))))
    return best


def most(z):
    q = 1.0
    while lasts(z, q) > 17.5 and q < 6:
        q += 0.05
    return round(q - 0.05, 2)


# ---- checks --------------------------------------------------------------------------------------------------------
def checks():
    out = []
    add = lambda tag, ok, text: out.append((tag, bool(ok), text))
    c = chart()
    if "helium home" in MUT:
        c = c[16:]
    steps = [r[2] - r[3] - 1 for r in c]
    with open(os.path.join(ROOT, "research/warp-drive/docket68/CELLS-BOOKS-857.tsv"), encoding="utf-8") as f:
        bk = [(int(r["period"]), int(r["group"]), int(r["n"]), int(r["l"]), int(r["ml"]), 1 if r["ms"][0] == "+" else -1)
              for r in csv.DictReader(f, delimiter="\t")]
    kinds = {(r[2], r[3]) for r in c}
    add("c1", c == bk and [steps.count(k) for k in (-2, -1, 0)] == [10, 15, 11] and len(kinds) == 5,
        "36 as listed: %s; two steps short 10, one 15, none 11; reasons (kinds) %d" % (c == bk, len(kinds)))

    fix = [held(1.0, m, n, nl=11, nb=22) for m, n in ((0, 0), (1, 0), (2, 0), (0, 1))]
    want = [0.831169, 0.456597, 0.353048, 0.160469]
    add("c2", all(abs(a - b) < 5e-5 for a, b in zip(fix, want)), "held at one unit of lines, 1s 2p 3d 2s: %s;"
        " published (recalled) %s" % (" ".join("%.6f" % v for v in fix), want))

    d2 = lambda g, m: held(g, m) - held(g, 0, 1)
    g3, g4, g5 = (brentq(lambda g: d2(g, m), 0.05, 0.9, xtol=1e-5) for m in (2, 3, 4))
    p0 = brentq(lambda g: held(g, 2) - held(g, 0, 0, 1), 0.05, 0.9, xtol=1e-5)
    order = all(held(g, 0) > held(g, 1) > held(g, 2) > held(g, 3) for g in (0.02, 0.05, 0.122, 0.5, 0.711, 2.153))
    add("c3", abs(g3 * B0 / 2.87e4 - 1) < 0.02 and order and g3 < g4 < g5 and p0 > g3,
        "hydrogen: 3d under 2s at %.4f = %.2e T, 4f %.2e, 5g %.2e; 3d under 2p's m = 0 at %.2e; always 1s, 2p, 3d, 4f in"
        " this order: %s; at 0.711 they lie %s eV deep" % (g3, g3 * B0, g4 * B0, g5 * B0, p0 * B0, order, " ".join(
            "%.1f" % (held(0.711, m) * HA) for m in range(4))))

    path = [(held(g, 2), held(g, 2, 1)) for g in (1e-3, 0.02, 0.05, 0.122, 0.5, 1.0)]
    add("c4", abs(path[0][0] - 1 / 18 - 1e-3 * 1.5) < 2e-4 and min(a - b for a, b in path) > 0.02,
        "m = 2, even: the lowest is 3d without lines (%.4f) and stays alone; the next one never comes nearer than %.3f" %
        (path[0][0] - 1.5e-3, min(a - b for a, b in path)))

    top = [(r[1], r[4], r[5]) for r in c if r[2] - r[3] < 1 and abs(r[4]) == r[3]]
    one = [t for t in top if t[1] > 0 and (t[2] > 0 or "spin free" in MUT)]
    two = [t for t in top if t[1] < 0 and t[2] < 0]
    add("c5", [t[0] for t in one] == [3, 13, 3] and [t[0] for t in two] == [12, 12],
        "lying and spin both low: lines one way %d of the 25 (columns %s), the other way %d, for 1p's sixth seat is"
        " helium's own column; the wrong spin costs %.0f eV at 1.7e5 T" % (len(one), [t[0] for t in one], len(two),
                                                                           2 * 5.788e-5 * 1.67e5))

    pub = {"Be 2p": 0.0412, "Ca 3d": 0.06, "Li 2p": 0.17633, "He 2p": 0.711, "Be 3d, 1s full": 0.957, "Li 3d": 2.153,
           "Li 3d, 2004": 2.210, "Be 4f": 4.567}
    t = {k: v * B0 for k, v in pub.items()}
    add("c6", 1.40e4 < t["Ca 3d"] < 1.42e4 and 1.66e5 < t["He 2p"] < 1.68e5 and 5.0e5 < t["Li 3d"] < 5.1e5,
        "; ".join("%s %.2e T" % x for x in t.items()))

    pw = {n: [pull(n, l) for l in (0, 1, 2)] for n in (-1, 1, 2, 4)}
    diff = {n: v[2][0] - v[0][1] for n, v in pw.items()}
    low = all(v[0][0] < v[1][0] < v[2][0] for v in pw.values())
    add("c7", abs(diff[2]) < 1e-6 and diff[-1] > 0.069 and diff[1] > 0.1 and diff[4] < -0.4 and low,
        "first d less second s: 1/r %.4f, r %.3f, r^2 %.0e, r^4 %.3f; the first s lowest in all: %s" %
        (diff[-1], diff[1], diff[2], diff[4], low))

    na = {j: v for v, _, j in levels("NaI", "2p6.3d")}
    split = na["5/2"] - na["3/2"]
    zeta, hit = split / 2.5, meets(split / 2.5, 7.3e-4, 3.0)
    at0 = np.round(np.linalg.eigvalsh(ten(0, zeta)), 6)
    tight = np.sort(np.diff(np.linalg.eigvalsh(ten(3.0, 0.0 if "no tie" in MUT else zeta))))[:3]
    lines = {r[4] + r[5] for r in c if r[2] == 3}
    add("c8", sorted((at0 == v).sum() for v in set(at0)) == [4, 6] and len(lines) == 7 and
        len(hit) == 8 and 0.02 < tight[2] < 0.03,
        "4 + 6, %.3f apart; from 7.3e-4 T up two of them lie level again at %d strengths, %.3f to %.3f T; strong lines:"
        " %d steps for ten seats, the three doubled ones %s cm^-1 apart at 3 T" %
        (split, len(hit), hit[0] if hit else 0, hit[-1] if hit else 0, len(lines), " ".join("%.3f" % v for v in tight)))

    def short(b):                                              # the ten in one line, for a slider
        x, r = MUB * b, [(j / 2, t) for j in range(-5, 6, 2) for t in ((1, -1) if abs(j) < 5 else (1 if j > 0 else -1,))]
        root = lambda j: math.sqrt(x * x + 2 * x * j * zeta + 6.25 * zeta**2)
        return sorted(-zeta / 4 + x * j + (t * root(j) / 2 if abs(j) < 2.5 else 5 * zeta / 4 + t * x / 2) for j, t in r)
    slide = max(np.max(np.abs(short(b) - np.linalg.eigvalsh(ten(b, zeta)))) / (MUB * b) for b in (0.01, 0.1, 1.0, 50.0))
    add("c8b", slide < 0.004, "the slider's short form agrees with the full sum to %.4f of a step" % slide)

    pair = lambda h: np.max(np.diff(np.linalg.eigvalsh(h))[::2])
    still = max(pair(ten(0, 0.7, still=any_still_pull(s))) for s in range(5))
    parts = [pair(ten(0.1, 0.7)), pair(ten(0, 0.7, turn=0.05)), pair(ten(0, 0.7, push=0.05))]
    add("c9", (parts[2] if "push still" in MUT else still) < 1e-9 and min(parts) > 1e-2,
        "a pair stays level in any still pull (%.0e); parted by lines %.3f, by turning %.3f, by unpaired neighbours'"
        " push %.3f" % (still, *parts))

    seat = [(r[4], r[5]) for r in c if r[2] == 3]
    if "other order" in MUT:
        seat = sorted(seat, key=lambda x: (-x[0], -x[1]))
    terms = ["%d%s" % (abs(sum(x[1] for x in seat[:n])) + 1, "SPDFGHI"[abs(sum(x[0] for x in seat[:n]))])
             for n in range(1, 11)]
    read = [tab(os.path.join(ROOT, "recovered/ScIII_asd.tsv"))[1][1], tab(os.path.join(Q2, "VIII.tsv"))[0][1][-2:],
            tab(os.path.join(Q2, "CrIII.tsv"))[1][1]]
    add("c10", terms == "2D 3F 4F 5D 6S 5D 4F 3F 2D 1S".split() and [terms[0], terms[2], terms[3]] == read,
        "the listed order gives %s; captured for Sc, V, Cr two short: %s" % (" ".join(terms), " ".join(read)))

    edge, mark = edges()
    low3, low4 = ({k: (v[0], *levels(*v[i:i + 2])[0]) for k, v in HELD.items()} for i in (1, 3))
    d = {k: tuple(edge[x[k][0], 0] - x[k][1] / EV for x in (low3, low4)) for k in HELD}
    if "high term" in MUT:
        d["S"] = (edge[16, 0] - levels("SI", HELD["S"][2])[-1][0] / EV, d["S"][1])
    page = {"Na": (1.52, 1.95), "Mg": (1.89, 2.54), "Al": (1.96, 2.84), "Si": (2.28, 3.23), "P": (2.07, 3.55),
            "S": (1.944, 3.836), "Cl": (2.060, 4.046), "Ar": (1.78, 4.21)}
    lim = [abs(levels(n, "Limit") / EV - edge[z, 0]) < 1e-5 for n, z in (("SI", 16), ("ClI", 17), ("NaI", 11))]
    al = 3 - math.sqrt(109734.8 / (48278.480 - low3["Al"][1]))
    argon = edge[18, 0] - 111667.765 / EV
    add("c11", all(abs(d[k][i] - page[k][i]) < 0.0051 for k in d for i in (0, 1)) and all(lim) and abs(al - 0.368) < 2e-3
        and all(a < b for a, b in d.values()) and low3["S"][2:] == ("5D*", "4") and low3["Cl"][2:] == ("4D", "7/2"),
        "3d; 4s, eV: %s; lowest rows: %s; widths S %.3f, Cl %.3f nm; aluminium's 3d falls short by %.3f; argon's lowest"
        " 3d (recalled, not held) %.3f, width %.2f" %
        ("  ".join("%s %.3f %.3f" % (k, *v) for k, v in d.items()), ", ".join("%s %s" % (k, low3[k][2])
                                                                              for k in low3), width(d["S"][0]),
         width(d["Cl"][0]), al, argon, width(argon)))

    walk = {}
    for r in tab(os.path.join(ROOT, "LOWDIN-WALK.tsv"))[1:]:
        if r[:2] == ["hf", "137.035999"] and 11 <= int(r[2]) <= 18:
            walk[int(r[2])] = {p.split(":")[0]: -float(p.split(":")[1]) * HA for p in r[12].split(";")}
    fr = lambda j: float(j.split("/")[0]) / (2 if "/" in j else 1)
    spread = {}
    for k in ("Mg", "Si", "S", "Cl"):
        v = [(edge[HELD[k][0], 0] - a / EV, 2 * fr(j) + 1) for a, _, j in levels(HELD[k][1], HELD[k][2])]
        spread[k] = (v[0][0], v[-1][0], sum(a * b for a, b in v) / sum(b for _, b in v), walk[HELD[k][0]]["3d"])
    add("c12", all(s[0] > s[2] > s[1] for s in spread.values()) and spread["Cl"][0] - spread["Cl"][1] > 0.4 and
        all(abs(spread[k][2] - spread[k][3]) < abs(spread[k][0] - spread[k][3]) for k in ("S", "Cl")),
        "3d from, to, mean of the held levels, walk; walk short by, against the lowest and the mean: " +
        "; ".join("%s %.2f %.2f %.3f %.3f; %.2f %.2f" % (k, *v, v[0] - v[3], v[2] - v[3]) for k, v in spread.items()))

    ten3 = {z: (edge[z, 2], mark[z, 2]) for z in range(21, 31)}
    add("c13", [z for z, v in ten3.items() if v[1] != "M"] == [27] and
        [z for z in range(22, 31) if ten3[z][0] < ten3[z - 1][0]] == [26],
        "eV: %s; not measured, by the source's own mark: %s (cobalt)" %
        (" ".join("%.2f" % v[0] for v in ten3.values()), [z for z, v in ten3.items() if v[1] != "M"]))

    light = 0.305 if "light cubed" not in MUT else 0.305**1.5
    ms = lambda a, b: ME_U * (1 / a - 1 / b)
    z3, zf, zh = ms(23, 35), ms(56, 86), (0.903724 + 0.159069) * ms(4.0015, 6.0178) / 0.903570
    add("c14", abs(light**2 - 0.0930) < 1e-3 and abs(1 / light - 3.28) < 0.01 and abs(z3 - 8.2e-6) < 5e-8 and
        abs(zh - 5.4e-5) < 3e-7 and abs(d["Mg"][0] / 16 - 0.118) < 1e-3,
        "e(n) %.4f, %.2f; sodium %.4f eV, iron %.2f, helium %.3f; z(n) %.1e, iron %.1e, helium %.1e; a(n) %.3f %.2f"
        " %.3f; heavier in z(n): sodium %.2f, iron %.2f" %
        (light**2, 1 / light, d["Na"][0] * light**2, 30.651 * light**2, 24.5874 * light**2, z3, zf, zh, d["Mg"][0] / 16,
         30.651 / 16, 24.5874 / 16, 35 / 23, 86 / 56))

    x, h = [share(1, e) for e in ELL], [share(0.5, 2 * e) for e in ELL]
    add("c15", abs(x[0] / 3.06e-38 - 1) < 0.02 and abs(x[1] / 2.283e-34 - 1) < 0.01 and
        abs((x[0] - h[0]) / 8.6e-39 - 1) < 0.05 and abs((x[1] - h[1]) / 6.7e-39 - 1) < 0.1,
        "ours %.3e; %.3e, d(n) %.3e; %.3e, less by %.1e; %.1e of the depth" % (*x, *h, x[0] - h[0], x[1] - h[1]))

    over, turn = lambda rate, e: math.expm1(0.5 * math.log1p((rate * e / C)**2)), 2 * math.pi * 27 * TAU
    r0, r1, one = torn(False), torn(True), [math.sqrt(1 + (math.pi * e / C / turn)**2) for e in ELL]
    add("c16", 2e-7 < over(r0, ELL[0]) < 4e-7 and r0 < r1 < 1.5 * r0 and abs(one[1] - 27) < 1,
        "torn over the fit by %.1e; %.0f, with the turning's own wall %.1e; %.0f; no time for one turn from 1 +"
        " %.1e; %.0f"
        % (over(r0, ELL[0]), over(r0, ELL[1]), over(r1, ELL[0]), over(r1, ELL[1]), one[0] - 1, one[1]))

    off = lambda b, n: math.sqrt(n * LINE / ((4 if "half ball" not in MUT else 2) * math.pi * b))
    bs = [7.3e-4, 0.107, 1.41e4, 2.87e4, 1.671e5, 2.25e5, 5.06e5]
    age = lambda b: 1 / (2 * math.sqrt(8 * math.pi * G * b * b / (8e-7 * math.pi) / C**2 / 3))
    hole = [tuple(off(b, n) for n in (1.0e9, 1.9e9, 3.8e7, 7.6e7)) for b in bs]
    add("c17", abs(age(1.671e5) / 3600 - 16.7) < 0.3 and hole[0][0] < 0.025 < hole[0][1] and
        hole[4][0] < 1.7e-6 < hole[4][1], "per m^2 %s; the one hole's 1 to 1.9e9; 3.8 to 7.6e7 lines, m: %s; a whole sky"
        " %.0f h (helium's)" % (" ".join("%.1e" % (b / LINE) for b in bs), " | ".join("%.1e-%.1e; %.1e-%.1e" % v
        for v in hole), age(1.671e5) / 3600))

    mo = [most(z) for z in range(21, 31)]
    add("c18", 1.3 < min(mo) and max(mo) < 3, "textbook drop: the ten's own elements last to %.2f to %.2f of our light" %
        (min(mo), max(mo)))

    with open(os.path.join(HERE, "data", "cells_864.json"), encoding="utf-8") as f:
        js = json.load(f)
    with open(os.path.join(os.path.dirname(HERE), "CELLS-864.tsv"), encoding="utf-8") as f:
        ts = {(r["universe"], int(r["cell"])): r for r in csv.DictReader(f, delimiter="\t")}
    if "stale json" in MUT:
        js["states"]["e"][30]["depth_eV"] = 1.5
    bad = [(u, r["cell"]) for u, rows in js["states"].items() for r in rows
           if str(r["depth_eV"]) != ts[u, r["cell"]]["depth_eV"] or r["state"] != ts[u, r["cell"]]["state"]]
    lack = [k for k in ("reason", "depth_status", "own_status", "width_status", "in_lines", "no_lines_cm1")
            if k not in js["states"]["x"][26]]
    add("c19", not bad and len(ts) == 396, "396 rows agree: %s; not in the .json: %s; c(n)'s scandium is called %s;"
        " numbers for a slider of lines: %s; sulphur's 3d there: %s" %
        (not bad, ", ".join(lack) or "nothing", ts["c", 27]["own_element"], [k for k in js if "line" in k] or "none",
         js["row3"]["S"]["d3"]))
    return out


def selftest():
    r = checks()
    for tag, ok, text in r:
        print("[%s] %s %s" % ("ok" if ok else "FAIL", tag, text))
    print("selftest: %d/%d" % (sum(x[1] for x in r), len(r)))
    return all(x[1] for x in r)


def mutants():
    """each broken copy has to be caught by its own check"""
    todo = (("helium home", "c1"), ("no squeeze", "c2"), ("spin free", "c5"), ("no tie", "c8"), ("push still", "c9"),
            ("other order", "c10"), ("high term", "c11"), ("light cubed", "c14"), ("plain gravity", "c15"),
            ("half ball", "c17"), ("stale json", "c19"))
    n = 0
    for name, tag in todo:
        MUT.add(name)
        try:
            bad = [x[0] for x in checks() if not x[1]]
        except (ValueError, IndexError, ZeroDivisionError) as e:   # a broken copy may also stop
            bad = [tag, type(e).__name__]
        MUT.clear()
        n += tag in bad
        print("[%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, " ".join(bad)))
    print("mutants: %d/%d" % (n, len(todo)))
    return n == len(todo)


def slider():
    """hydrogen's places in lines, for a picture: tesla; how deep 1s, 2p, 3d, 4f and 2s lie, eV"""
    print("T\t1s\t2p\t3d\t4f\t2s")
    for g in (0.001, 0.003, 0.01, 0.03, 0.06, 0.1, 0.1222, 0.2, 0.4, 0.711, 0.957, 1.5, 2.153, 3.0):
        v = [held(g, m) for m in range(4)] + [held(g, 0, 1)]
        print("%.2e\t%s" % (g * B0, "\t".join("%.2f" % (x * HA) for x in v)))
    return True


if __name__ == "__main__":
    if "--slider" in sys.argv:
        sys.exit(0 if slider() else 1)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
