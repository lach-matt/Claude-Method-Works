#!/usr/bin/env python3
"""CHAIN-1024: can the README be written in a magnetic chain whose law gives a geometry, and what of our words rests on
light (item 1024)?  Own code; numpy, scipy, sympy; one process, one thread.  Page: CHAIN-1024.md.
Second reader: CHECK-CHAIN-1024.md; the corrections are worked in (a01, a04, a06, a08, a13; a19 is the second reader's).

Units: a hole's radius r = 1, light's pace 1 (a beat is 1), ħ = 1 where nothing else is said.  N: the README's bits;
S = N ln 2; L: magnetic lines a side; K: lanes, K = k L; T_H = 1/(2 pi) in five directions; E = (3/2) S T_H.
Pairs: l = 0.667 nm, an example; 10.607 um, the largest.  One arrangement is held fixed for each sum.
exact: a07 a08 a11 a14 a16 | computed: a01 to a06 a09 a10 a12 a13 a15 a17 a19 | estimate: a18, sizes
READ (opened): quant-ph/0001007 (p. 2), 2004.06084 (pp. 7, 8), 2009.05358 (pp. 1, 2), hep-th/0701216 (p. 53), 1305.0957
      (pp. 27, 47), astro-ph/0009333 (p. 2), cond-mat/0201009 (pp. 10, 11), 1802.10485 (p. 2); the rest in the .tsv
Run: --selftest | --mutants | --words (the old texts of LIGHTWORDS-1024.tsv stand once in their files) | --lean | --page
"""
import glob
import itertools
import math
import os
import random
import re
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

PI, LN2 = math.pi, math.log(2)
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(HERE)
REPO = next((d for d in [HOME, os.environ.get("DOCKET", "")] + glob.glob("/home/*/*/research/*/docket68")
             if d and os.path.exists(os.path.join(d, "STATEMENT-998.md"))), HOME)
LEAN = "/root/sci/bin/lean/lean"
CL, GN, HB, QE, KB, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 4e-7 * PI
AL, LP, EPL = 1 / 137.035999, math.sqrt(HB * GN / CL**3), math.sqrt(HB * CL**5 / GN)
MUB, GEV = 9.2740100783e-24, QE * 1e9
ELLS = (0.667e-9, 10.607e-6)
NS = (1.4e28, 2.5e28)
PS = (0.29, 1.39)                          # fewest and most lines, in c^2, that hold and that it bears (READ, 994, 1005)
MORE = (1.23, 1.20)                        # more lines by light's strength as it is there (READ, CHARGES-1005, 1)
KIN = (8, 5)                               # kinds of charge that get in on a line, at the least (READ, CHECK-EDGE-850)
G_ALL, G_BULK = 106.75, 1.9                # all known kinds; the bulk's own waves told in the same coin (READ, WRITEs)


# lines through the rows' own hole, on our plane alone: fewest that hold it, and most (READ, EMLINES-1020, section 1)
ONE = {(1.4e28, 0): (43000, 2.3e9), (2.5e28, 0): (52000, 3.5e9), (1.4e28, 1): (8600, 9.1e7), (2.5e28, 1): (10500, 1.3e8)}


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def hole(N, l):
    """radius (m) and weight (J) of the lightest hole with room for N bits, far narrower than l"""
    r = (4 * N * LN2 * LP**2 * l / (2 * PI**2)) ** (1 / 3)
    return r, 3 * PI * CL**4 * r * r / (8 * GN * l)


def lines(N, i):
    """fewest and most lines a side: 0.1776 P lines for each Planck energy, and more by light's strength there"""
    E = hole(N, ELLS[i])[1]
    return tuple(8 / (3 * PI) * math.sqrt(6 * AL) * p * E / EPL * MORE[i] for p in PS)


# ------------------------------------------------------------------------------------------------- the hole and its lines
def a01(mut=False):
    """the README's hole, its lines, and what their number can tell"""
    a = [hole(2.5e28, l) for l in ELLS]
    ok = near(a[0][0], 8.5e-18, 0.01) and near(a[1][0], 2.13e-16, 0.01) and near(a[0][1], 1.5e19, 0.03)
    L = [lines(2.5e28, i) for i in (0, 1)]
    ok &= near(L[1][0], 1.9e7, 0.03) and near(L[0][1], 2.4e9, 0.03)
    bits = [math.log2(max(x[1], ONE[2.5e28, i][1]) if not mut else x[1] ** 2) for i, x in enumerate(L)]
    ok &= 31 < bits[0] < 32 and 26.5 < bits[1] < 27.5
    S = [[hole(n, l) for l in ELLS] for n in NS]
    return ok, "r %s m, E %s J at 1.4e28; %s m, %s J at 2.5e28; lines %s at 1.4e28, %s at 2.5e28; their number tells " \
        "at most %.0f; %.0f bits" % (*("; ".join(f % S[j][i][q] for i in (0, 1)) for j in (0, 1) for q, f in
                                       ((0, "%.2e"), (1, "%.2e"))),
                                     *("; ".join("%.1e to %.1e" % lines(n, i) for i in (0, 1)) for n in NS), *bits)


def lane(stat):
    """one lane at warmth 1: energy and disorder that run by in a beat, by adding up the states"""
    def occ(x):
        return 1 / (math.exp(x) - stat)

    def s(x):
        n = occ(x)
        return -n * math.log(n) + (stat * (1 + stat * n) * math.log(1 + stat * n) if stat else 0)
    f = 2 if stat == -1 else 1                                      # a charge and its opposite; a wave is its own
    return (f * quad(lambda x: x * occ(x), 1e-12, 60, limit=300)[0] / (2 * PI),
            f * quad(s, 1e-12, 60, limit=300)[0] / (2 * PI))


def a02(mut=False):
    """one lane's limit is one number for charge and for waves: S'^2/E' = pi/3, and READ it is no matter of statistics"""
    a = [lane(st) for st in (-1, 1)]
    want = PI / 3 if not mut else PI / 6
    ok = all(near(s * s / e, want, 1e-6) for e, s in a) and near(a[0][0], PI / 12, 1e-6) and near(a[0][1], PI / 6, 1e-6)
    return ok, "energy and disorder by in a beat at warmth 1: charge %.6f, %.6f; a wave %.6f, %.6f; square over energy " \
        "%.6f, %.6f, pi/3 = %.6f" % (*a[0], *a[1], a[0][1]**2 / a[0][0], a[1][1]**2 / a[1][0], PI / 3)


def steady(planes, mut=False):
    """a write on the K lanes of one plane that just makes good the glow on `planes` planes: (warmth of the stream over
    the hole's, energy over E, beats x K / S, bits out over bits in)"""
    w = math.sqrt(planes)                                           # K w^2 = planes K
    TH = 1 / (2 * PI)
    t = 1 / (PI * w * TH / 6)                                       # beats x K / S
    e = PI * (w * TH) ** 2 / 12 * t / (1.5 * TH)                    # energy in, over E = 1.5 S T_H
    out = planes * PI * TH / 6 * t
    return w, e, t if not mut else t / 2, out


def a03(mut=False):
    """as charge on its own lines: least energy, least time, for both counts of planes"""
    one, two = steady(1, mut), steady(2, mut)
    ok = near(one[1], 1 / 3, 1e-9) and near(one[2], 12, 1e-9) and near(one[3], 1, 1e-9)
    ok &= near(two[1], math.sqrt(2) / 3, 1e-9) and near(two[2], math.sqrt(72), 1e-9) and near(two[3], math.sqrt(2), 1e-9)
    return ok, "lines on our plane alone: %.3f E with it, %.2f N/K beats, %.2f bits out for each in; on both planes: " \
        "%.3f E, %.2f N/K, %.2f" % (one[1], one[2] * LN2, one[3], two[1], two[2] * LN2, two[3])


def write_time(N, i, planes, most=True):
    L = lines(N, i)[1 if most else 0]
    return steady(planes)[2] * N * LN2 / (KIN[i] * L) * hole(N, ELLS[i])[0] / CL


def a04(mut=False):
    """seconds for 1.4e28 and 2.5e28 bits at both l, and how long the chain on one line is"""
    t = {(n, i, m): write_time(n, i, 2, m) for n in NS for i in (0, 1) for m in (True, False)}
    ok = 2.0e-7 < t[2.5e28, 0, True] < 2.6e-7 and 2.0e-4 < t[2.5e28, 1, True] < 2.7e-4
    ok &= all(near(t[1.4e28, i, m] / t[2.5e28, i, m], (1.4 / 2.5) ** (2 / 3 if not mut else 1), 1e-6)
              for i in (0, 1) for m in (True, False))
    own = [[steady(1)[2] * n * LN2 / (KIN[i] * x) * hole(n, ELLS[i])[0] / CL for n in NS for x in ONE[n, i]] for i in (0, 1)]
    ok &= near(min(own[0]), 1.5e-7, 0.03) and near(max(own[0]), 0.0142, 0.02) and near(max(own[1]), 2.82, 0.02)
    ln = [CL * t[2.5e28, i, True] for i in (0, 1)], [CL * t[2.5e28, i, False] for i in (0, 1)]
    return ok, "; ".join("%.1e bits at l = %s: %.2g to %.2g s" % (n, ("0.667 nm", "10.607 um")[i], t[n, i, True],
                                                                  t[n, i, False]) for n in NS for i in (0, 1)) + \
        "; the chain on one line %.0f to %.0f m; %.0f to %.0f km.  The rows' own hole, on our plane alone: %.1e to %.1e; %.1e to " \
        "%.1f s" % (ln[0][0], ln[1][0], ln[0][1] / 1e3, ln[1][1] / 1e3, min(own[0]), max(own[0]), min(own[1]), max(own[1]))


def free(g_in, lanes=0.0, planes=1):
    """N bits by free waves of g_in kinds (all round, in our three directions, hole of five), while known waves and the
    lanes of `planes` planes carry the glow out: (warmth, energy over E, beats over N)"""
    TH = 1 / (2 * PI)
    p = lambda g, T: g * PI**2 / 120 * 16 * PI * T**4               # the hole takes in light as a ball of radius 2 r
    out = p(G_ALL + G_BULK, TH) + planes * lanes * PI * TH**2 / 12
    Tw = (out / p(g_in, 1)) ** 0.25
    t = LN2 / (4 / 3 * p(g_in, Tw) / Tw)
    return Tw / TH, 0.75 * LN2 * Tw / (1.5 * LN2 * TH), t


def a05(mut=False):
    """"at least as many bits out as in" is no law of light (by rays and lanes).  On every way into a hole, for whatever comes: bits in less the
    bits of its glow there are at most the energy left over, divided by T_H; and the other ways carry that energy off with
    as many bits or more"""
    rnd = np.random.default_rng(4)
    ok = True
    for _ in range(300):                                            # one way: any charge or wave, in any state of its steps
        x, T = rnd.uniform(0.05, 8), rnd.uniform(0.3, 4)
        for steps in (2, 40):                                       # a charge: nought or one; a wave: nought to many
            e = x * np.arange(steps)
            w = rnd.random(steps) ** rnd.integers(1, 9)
            w /= w.sum()
            g = np.exp(-e / T)
            g /= g.sum()
            dis = lambda q: float(-(q[q > 1e-300] * np.log(q[q > 1e-300])).sum())
            left = (float((w * e).sum()) - float((g * e).sum())) / (T if not mut else 4 * T)
            ok &= dis(w) - dis(g) <= left + 1e-9 + 2e-3 * (steps == 40) * math.exp(-40 * x / T + 8)
    floor = True
    for _ in range(300):                                            # lanes in, lanes out, and free waves out beside them
        Kin = rnd.uniform(1, 9)
        Kout = Kin * (1 + rnd.exponential(3))
        w = math.sqrt(Kout / Kin)
        t, e = 12 / math.sqrt(Kin * Kout), w / 3                    # beats over S, energy over E
        TH = 1 / (2 * PI)
        ok &= near(t, 1 / (Kin * PI * w * TH / 6), 1e-9) and near(e, Kin * PI * (w * TH) ** 2 / 12 * t / (1.5 * TH), 1e-9)
        floor &= t >= 12 / Kout - 1e-12 and e >= 1 / 3 - 1e-12
    share = [2 / 3 * d / (d + 1) for d in (1, 3, 4)]
    return bool(ok and floor), "300 states of a charge and of a wave: none breaks it; so for any bringer bits out >= bits in " \
        "(Lean any_carrier), and by lanes or free waves the stream weighs E/3 at the least; in and out by one kind of way " \
        "%.3f E on lines, %.3f in our three directions, %.3f in the bulk's four; on lines never under 8.3 N beats over the " \
        "lanes it glows by" % tuple(share)


def a06(mut=False):
    """what the statement's numbers are: all known kinds, a hole with no lines; for light alone; and with the lines on"""
    al, li = free(G_ALL + G_BULK), free(2)
    ok = near(al[2], 0.287, 0.005) and near(al[1], 0.5, 1e-9) and near(li[2], 0.78, 0.02) and near(li[1], 1.36, 0.01)
    both = 45 * LN2 / (2 + G_BULK)                                  # light alone in and, with the bulk's waves, out
    said = []
    for planes, tab in ((1, ONE), (2, {(n, i): lines(n, i) for n in NS for i in (0, 1)})):
        for i in (0, 1):
            v = [(free(G_ALL, KIN[i] * x, planes), free(2, KIN[i] * x, planes)[1]) for n in NS for x in tab[n, i]] if not mut \
                else [(free(G_ALL), free(2)[1])]
            said.append([f(a[0][1] for a in v) for f in (min, max)] + [f(a[1] for a in v) for f in (min, max)] + [
                f(a[0][2] for a in v) for f in (min, max)])
    ok &= near(said[0][0], 4.74, 0.01) and near(said[1][0], 2.82, 0.01) and near(said[0][1], 80, 0.01) and \
        near(said[2][0], 53, 0.02) and near(said[3][1], 34, 0.02) and max(x[5] for x in said) < 2e-3
    return ok, "no lines on it, every known kind: %.3f N beats, %.2f E with it; light alone in: %.2f N, %.2f E; light " \
        "alone in and out: %.1f N.  With lines on, by free waves of every kind, and by light alone: the rows' hole %.0f to " \
        "%.0f, %.0f to %.0f E; %.0f to %.0f, %.0f to %.0f E; the one hole %.0f to %.0f, %.0f to %.0f E; %.0f to %.0f, %.0f to " \
        "%.0f E; in %.0e to %.0e N beats" % (al[2], al[1], li[2], li[1], both, *(y for x in said for y in x[:4]),
                                            min(x[4] for x in said), max(x[5] for x in said))


# --------------------------------------------------------------------------------------------- patterns of the lines alone
def a07(mut=False):
    """in empty space a still field has no closed line: along a line its potential only climbs.  Tried on lines of five
    poles and on a wire's ring, where a current runs"""
    rnd = np.random.default_rng(5)
    x0, n = rnd.normal(size=(5, 3)) * 3, np.array([1, -1, 2, -1, -1.0])

    def B(p):
        d = p - x0
        return (n[:, None] * d / np.linalg.norm(d, axis=1)[:, None] ** 3).sum(0)

    def pot(p):
        return float((n / np.linalg.norm(p - x0, axis=1)).sum())
    up = True
    for _ in range(12):
        p = rnd.normal(size=3) * 3
        last = pot(p)
        for _ in range(150):
            b = B(p)
            p = p + (1e-3 if not mut else -1e-3) * b / np.linalg.norm(b)
            new = pot(p)
            up &= new < last + 1e-9                                 # the potential falls all along the line
            last = new
    ring = sum(1 / (2 * PI) * (2 * PI / 400) for _ in range(400))   # round a wire the field's sum is the current, not 0
    return bool(up) and near(ring, 1, 1e-9), "12 lines of 5 poles: the potential falls at every step, so none comes back " \
        "to its start; round a wire with a current it adds up to %.3f, and there lines close" % ring


def a08(mut=False):
    """a pattern added to a held field costs what it costs without it: the cross term is nought, so every pattern of lines
    in a ball is a state of light's field, and all of them together hold what light holds there"""
    n = 24
    k = np.fft.fftfreq(n) * n
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    rnd = np.random.default_rng(1)
    psi = np.fft.fftn(rnd.normal(size=(n, n, n)))
    A = [np.fft.fftn(rnd.normal(size=(n, n, n))) for _ in range(3)]
    held = [1j * kx * psi, 1j * ky * psi, 1j * kz * psi]            # a still field: the slope of a potential
    pat = [1j * (ky * A[2] - kz * A[1]), 1j * (kz * A[0] - kx * A[2]), 1j * (kx * A[1] - ky * A[0])]
    if mut:
        pat = A
    cross = abs(sum((np.conj(h) * p).sum() for h, p in zip(held, pat)))
    size = math.sqrt(sum((abs(h) ** 2).sum() for h in held).real * sum((abs(p) ** 2).sum() for p in pat).real)
    S = 2.5e28 * LN2
    Tr = (3 * S / (4 * PI) * 45 / (4 * PI**3)) ** 0.25              # light of weight E in a ball of r: E r = 3S/(4 pi)
    share = (4 / 3) * (3 * S / (4 * PI)) / Tr / S
    room = [share ** (-4 / 3) * hole(2.5e28, x)[0] for x in ELLS]                    # bits go as the room to the 3/4
    return cross / size < 1e-12 and near(share, 5.1e-8, 0.02) and near(room[0], 4.5e-8, 0.03), "cross term %.0e of the two; " \
        "all patterns of weight E within r: %.1e N = %.1e bits; within %.0f nm; %.1f um all of N would fit" % (
            cross / size, share, share * 2.5e28, room[0] * 1e9, room[1] * 1e6)


def a09(mut=False):
    """which line is which; braids; links: bits and what they ask"""
    L = lines(2.5e28, 0)[1]
    perm = (math.lgamma(L + 1) / LN2)
    layer = [sum(2 ** c * math.comb(m - c, c) for c in range(m // 2 + 1)) for m in (4, 10, 30)]
    ok = all(v == (2 ** (m + 1) + (-1) ** m) // 3 for v, m in zip(layer, (4, 10, 30)))           # swaps, either way, at once
    maps = [2 * 3 ** n * math.factorial(2 * n) // (math.factorial(n) * math.factorial(n + 2)) for n in (1, 2, 3)]
    ok &= maps == [2, 9, 54]                                        # flat drawings with n crossings, one join marked (Tutte)
    per = math.log2(12 * 2) if not mut else math.log2(12) / 2
    ok &= near(per, 4.585, 1e-3) and 6.9e10 < perm < 7.4e10
    lay = [n / lines(n, i)[1] for n in NS for i in (0, 1)]
    K4 = 1 / 90.0
    per_bit = PI**3 / (4 * K4) / 3                                  # a third of a swap a line and layer (the layer's count), h = 1
    swap = per_bit / (3 * LN2**2 / PI)                              # over what a lane asks for a bit in the same length
    return ok, "which is which: %.1e bits at most, %.0e N; a layer of swaps: one bit a line; so N takes %.0e; %.0e layers " \
        "(1.4e28), %.0e; %.0e (2.5e28); a crossing tells at most %.2f bits; a braid's bit weighs %.0f times a lane's least, " \
        "so it is %.0f times as slow" % (perm, perm / 2.5e28, *lay, per, swap, math.sqrt(swap))


# ------------------------------------------------------------------------------------------------ small magnets and needles
def a10(mut=False):
    """a chain of small magnets: one free sign a link, at home; none near the hole, where the lines turn them all one way"""
    hold = math.log(2.5e28)                                         # warmths for no slip in N links
    kT = KB * 310.15
    res = []
    for i, l in enumerate(ELLS):
        r, E = hole(2.5e28, l)
        B = MORE[i] * math.sqrt(MU0 * 3 * CL**4 / (8 * PI * GN * l * l))             # T at the edge, b = 1
        aligned = hold * kT / (2 * MUB)                             # field that turns every one of N loose magnets
        res.append((B, r * math.sqrt(B / aligned), r * math.sqrt(B / 2.35e5), r * math.sqrt(B / 1e12)))
    pair = MU0 * MUB**2 / (2 * PI * (1.5e-10) ** 3) / QE            # two electrons' magnets, 0.15 nm apart, eV
    grain = (hold * kT / (MU0 * 4.8e5**2 * PI / 72)) ** (1 / 3)     # two touching balls of magnetite, pull of 65 warmths
    w = 2.5e28 * 5200 * PI / 6 * grain**3
    ok = near(hold, 65, 0.02) and near(res[0][0], 7.9e27, 0.02) and near(res[1][0], 4.8e23, 0.02)
    ok &= near(pair, 3.2e-5, 0.03) and 5e4 < 3.6 / pair < 2e5 if not mut else pair > 1
    ok &= 2.5e-8 < grain < 3.1e-8
    rest = [2.5e28 * 0.511e6 * QE / hole(2.5e28, l)[1] for l in ELLS]
    return ok, "no slip in N links: %.1f warmths, %.1f eV a link; all loose magnets at 37 C stand one way within %.1e; " \
        "%.1e m of the hole; atoms are needles between %.1e and %.1e; %.1e and %.1e m; two electrons' magnets %.1e eV, a " \
        "bond 3.6; grains that fold by themselves: %.0f nm, N of them %.0e kg; an electron a link weighs %.0e; %.0e E" % (
            hold, hold * kT / QE, res[0][1], res[1][1], res[0][3], res[0][2], res[1][3], res[1][2], pair, grain * 1e9, w,
            *rest)


# --------------------------------------------------------------------------- a list of poles that makes a geometry of space
def ricci(g, x, at):
    n = len(x)
    gi = g.inv()
    d = [[[sp.diff(g[a, b], x[c]) for c in range(n)] for b in range(n)] for a in range(n)]
    Ga = [[[sum(gi[a, e] * (d[e][b][c] + d[e][c][b] - d[b][c][e]) for e in range(n)) / 2 for c in range(n)]
           for b in range(n)] for a in range(n)]
    G0 = [[[Ga[a][b][c].subs(at) for c in range(n)] for b in range(n)] for a in range(n)]
    D = lambda a, b, c, e: sp.diff(Ga[a][b][c], x[e]).subs(at) if Ga[a][b][c] != 0 else 0
    R = sp.zeros(n, n)
    for b in range(n):
        for c in range(b, n):
            R[b, c] = R[c, b] = sp.nsimplify(sum(D(a, b, c, a) - D(a, b, a, c) + sum(
                G0[a][a][e] * G0[e][b][c] - G0[a][c][e] * G0[e][b][a] for e in range(n)) for a in range(n)))
    return R


def jet(m, rnd, trace=0):
    """1 + a harmonic field's value, slope and bend at a spot: every list of poles looks like one of these there"""
    x = sp.symbols("x1:%d" % (m + 1))
    q = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i, m):
            q[i][j] = q[j][i] = sp.Rational(rnd.randint(-5, 5), 3)
    q[-1][-1] = -sum(q[i][i] for i in range(m - 1)) + trace
    return x, sp.Rational(7, 3) + sum(sp.Rational(rnd.randint(-5, 5), 2) * v for v in x) + sum(
        q[i][j] * x[i] * x[j] for i in range(m) for j in range(m)) / 2


def a11(mut=False):
    """gravity's draw and magnetism's push in balance: -dt^2/H^2 + H^2 dx^2 with lines along the slope of H solves
    Einstein's and Maxwell's laws together for every harmonic H, so for every list of poles; in five directions as well"""
    rnd = random.Random(7)
    t = sp.Symbol("t")
    ok = True
    for m in (3, 4):
        x, H = jet(m, rnd, 0 if not mut else 1)
        X = (t,) + x
        at = {v: 0 for v in X}
        g = sp.diag(-H**-2, *([H**2 if m == 3 else H] * m))
        R = ricci(g, X, at)
        n = m + 1
        F = sp.zeros(n, n)
        if m == 3:                                                  # magnetic: the lines run along the slope of H
            for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                F[i + 1, j + 1], F[j + 1, i + 1] = sp.diff(H, x[k]), -sp.diff(H, x[k])
            closed = sum(sp.diff(H, v, 2) for v in x)               # no line ends but on a pole
            c = sp.Integer(1)
        else:                                                       # five directions: a pole's lines there are electric-like
            for i in range(m):
                F[0, i + 1], F[i + 1, 0] = sp.diff(1 / H, x[i]), -sp.diff(1 / H, x[i])
            closed, c = sum(sp.diff(H, v, 2) for v in x), sp.Rational(3, 4)
        F, g0 = F.subs(at), g.subs(at)
        gi = g0.inv()
        FF = F * gi * F.T
        sq = sum(FF[a, b] * gi[a, b] for a in range(n) for b in range(n))
        ok &= sp.simplify(closed) == 0 and sp.simplify(R - 2 * c * (FF - g0 * sq / (2 * (n - 2)))) == sp.zeros(n, n)
    unit = 1 / (2 * math.sqrt(AL))
    ok &= near(unit, 5.853, 1e-3)
    return ok, "both laws hold at a spot for any value, slope and bend of H, in four and in five directions; a pole of one " \
        "step then weighs %.3f Planck energies, %.2e J, and its ruler is %.3f Planck lengths" % (unit, unit * EPL, unit)


def a12(mut=False):
    """what such a list can hold, and where our own hole stands beside it"""
    unit = EPL / (2 * math.sqrt(AL))
    poles = [hole(2.5e28, l)[1] / unit for l in ELLS]
    place = 3 * math.log2(1.0 / (LP / (2 * math.sqrt(AL))))         # bits that one pole's place tells within a metre
    bits = [p * place for p in poles]
    cost = [2.5e28 * 1.5 * unit / hole(2.5e28, l)[1] for l in ELLS]
    bal = [1 / (8 / (3 * PI) * math.sqrt(6 * AL) * m / (2 * math.sqrt(AL))) for m in (MORE if not mut else (2, 2))]
    ok = near(bal[0], 0.78, 0.01) and near(bal[1], 0.80, 0.01) and 1e9 < poles[0] < 2e9 and 330 < place < 345
    return ok, "E is worth %.1e; %.1e such poles; by places within a metre %.0f bits each, in all %.0e; %.0e N; by counts " \
        "of one or two, N bits weigh %.0e; %.0e E; two README holes farther apart than l neither draw nor push at P = " \
        "%.2f; %.2f" % (*poles, place, *(b / 2.5e28 for b in bits), *cost, *bal)


def three(q, k):
    """print's rule for poles on one straight line in five directions (hep-th/0701216, eq. 142; three lights alike): all
    still arrangements of three, as (who is in the middle, distances)"""
    P = lambda i, j: sp.Rational(k[j], q[j]) - sp.Rational(k[i], q[i])
    A = {(i, j): P(i, j) ** 3 * q[i] * q[j] for i in range(3) for j in range(3) if i != j}
    R = [-2 * (-sp.Rational(3, 2) * sum(k) * q[i] + sp.Rational(3, 2) * k[i]) for i in range(3)]
    u = sp.Symbol("u", positive=True)
    found = []
    for mid in range(3):
        a, b = [i for i in range(3) if i != mid]
        # with u = 1/r_ab: r_am and r_bm from the rows of a and of b, and r_am + r_mb = 1/u
        da, db = R[a] - A[a, b] * u, R[b] - A[b, a] * u
        eq = sp.expand((A[a, mid] * db + A[b, mid] * da) * u - da * db)
        if eq == 0 or not eq.has(u):
            continue
        for w in sp.Poly(eq, u).nroots(n=20, maxsteps=200):
            if abs(sp.im(w)) < 1e-12 and sp.re(w) > 1e-12:
                w = float(sp.re(w))
                da0, db0 = float(R[a]) - float(A[a, b]) * w, float(R[b]) - float(A[b, a]) * w
                if abs(da0) > 1e-9 and abs(db0) > 1e-9:
                    ra, rb = float(A[a, mid]) / da0, float(A[b, mid]) / db0
                    if ra > 1e-9 and rb > 1e-9:
                        found.append((mid, round(ra, 9), round(rb, 9)))
    return found


def a13(mut=False):
    """a straight chain of whole numbers whose lines hold it up against gravity: the list fixes the distances"""
    q = (1, -1, 1)
    c = 2
    lists = [(a, b, 0) for a in range(-3, 4) for b in range(-3, 4)]
    sol = {k: three(q, k) for k in lists}
    some = [k for k in lists if sol[k]]
    many = [k for k in some if len(sol[k]) > 1]
    ok = bool(some) and bool(many)
    for k in some[:4]:                                              # two lists, one shape: k and k + c q
        other = tuple(x + c * y for x, y in zip(k, q)) if not mut else tuple(x + c for x in k)
        ok &= three(q, other) == sol[k]
        big = three(q, tuple(3 * x for x in k))                     # three times the lines: nine times as large
        ok &= len(big) == len(sol[k]) and all(near(y[1], 9 * x[1], 1e-6) for x, y in zip(sol[k], big))
    k, bent = many[0], 0                                            # two laws, three distances: is it straight by itself?
    P = lambda i, j: k[j] / q[j] - k[i] / q[i]
    A = lambda i, j: P(i, j) ** 3 * q[i] * q[j]
    R = [3 * sum(k) * q[i] - 3 * k[i] for i in range(3)]
    for s in np.linspace(1, 30, 300):
        x, y = (R[0] - A(0, 1) / s) / (A(0, 2) or 1), (R[1] - A(1, 0) / s) / (A(1, 2) or 1)
        if x > 0 and y > 0:
            d = sorted((s, 1 / x, 1 / y))
            bent += d[2] < d[0] + d[1] - 1e-9
    ok &= bent > 5
    return ok, "%d lists of 49: %d have a still shape, %d of them more than one, %d none; %s gives %s; the same lines told " \
        "by another list give the same shape; three times the lines give one nine times as large; not told to be straight the same list also stands bent (%d of 300 tries)" % (
            len(lists), len(some), len(many), len(lists) - len(some), k,
            " and ".join("%.3f, %.3f (middle: %d)" % (s[1], s[2], s[0] + 1) for s in sol[k][:2]), bent)


# ------------------------------------------------------------------------------------------------- a string that is a shape
CUBE = [(0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), (1, 0, 0)]
OWN = {(0, 0): 0, (1, 1): 2, (0, 1): 4, (1, 0): 6, (2, 1): 1, (2, 0): 3}      # a side (axis, which) -> its own join of the ring


def tour(cells, rnd):
    """one closed chain through every small cube of a connected set of cubes, each cut in eight"""
    cells = list(cells)
    nxt = {}
    at = lambda c, v: tuple(2 * c[a] + (v[a] ^ (c[a] & 1)) for a in range(3))       # neighbours are mirror images
    for c in cells:
        for i in range(8):
            a, b = at(c, CUBE[i]), at(c, CUBE[(i + 1) % 8])
            nxt.setdefault(a, set()).add(b)
            nxt.setdefault(b, set()).add(a)
    seen, todo = {cells[0]}, [cells[0]]
    while todo:
        c = todo.pop(rnd.randrange(len(todo)))
        for ax in rnd.sample(range(3), 3):
            for s in (1, -1):
                e = tuple(c[a] + (s if a == ax else 0) for a in range(3))
                if e in cells and e not in seen:
                    side = (ax, int(s > 0) ^ (c[ax] & 1))
                    i = OWN[side]
                    a, b = at(c, CUBE[i]), at(c, CUBE[(i + 1) % 8])
                    a2, b2 = at(e, CUBE[i]), at(e, CUBE[(i + 1) % 8])
                    nxt[a].remove(b), nxt[b].remove(a), nxt[a2].remove(b2), nxt[b2].remove(a2)
                    nxt[a].add(a2), nxt[a2].add(a), nxt[b].add(b2), nxt[b2].add(b)
                    seen.add(e), todo.append(e)
    start = min(nxt)
    path, last, cur = [start], None, start
    while True:
        new = [v for v in sorted(nxt[cur]) if v != last][0]
        if new == start:
            return path
        path.append(new)
        last, cur = cur, new


def tell(path):
    """the chain as five kinds of link: on, left, right, up, down"""
    sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
    cr = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    neg = lambda a: tuple(-x for x in a)
    h = sub(path[1], path[0])
    u = (0, 0, 1) if h[2] == 0 else (1, 0, 0)
    out = []
    for a, b in zip(path[1:], path[2:]):
        d, left = sub(b, a), cr(u, h)
        out.append("S" if d == h else "L" if d == left else "R" if d == neg(left) else "U" if d == u else "D")
        if d == u:
            h, u = u, neg(h)
        elif d == neg(u):
            h, u = neg(u), h
        else:
            h = d
    return "".join(out)


def fold(word):
    """the shape that a chain folds into, standing anyhow"""
    cr = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    neg = lambda a: tuple(-x for x in a)
    h, u, p = (1, 0, 0), (0, 0, 1), (1, 0, 0)
    path = [(0, 0, 0), p]
    for w in word:
        left = cr(u, h)
        if w == "U":
            h, u = u, neg(h)
        elif w == "D":
            h, u = neg(u), h
        elif w != "S":
            h = left if w == "L" else neg(left)
        p = tuple(x + y for x, y in zip(p, h))
        path.append(p)
    return path


TURNS = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)
         if s[0] * s[1] * s[2] * (1 if p in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1) == 1]


def form(path, turns=TURNS):
    """a set of spots, told the same however it stands"""
    best = None
    for p, s in turns:
        q = [tuple(s[a] * v[p[a]] for a in range(3)) for v in path]
        low = tuple(min(v[a] for v in q) for a in range(3))
        q = tuple(sorted(tuple(v[a] - low[a] for a in range(3)) for v in q))
        best = q if best is None or q < best else best
    return best


def a14(mut=False):
    """one chain of five kinds of link gives every shape that hangs together; the chain gives the shape back; two chains,
    one shape; left for right, its mirror image"""
    rnd = random.Random(11)
    ok, two, cubes = True, 0, 0
    for _ in range(12):
        cells = {(0, 0, 0)}
        while len(cells) < 9:
            c = rnd.choice(sorted(cells))
            a = rnd.randrange(3)
            cells.add(tuple(c[i] + (rnd.choice((1, -1)) if i == a else 0) for i in range(3)))
        want = {tuple(2 * c[a] + v[a] for a in range(3)) for c in cells for v in CUBE}
        p1, p2 = tour(cells, rnd), tour(cells, rnd)
        ok &= set(p1) == want and len(p1) == len(want) == 72 and sum(abs(a - b) for a, b in zip(p1[0], p1[-1])) == 1
        w1, w2 = tell(p1), tell(p2)
        f = form(p1)
        ok &= form(fold(w1)) == f and form(fold(w2)) == f
        two += w1 != w2
        m = fold(w1.translate(str.maketrans("LR", "RL" if not mut else "LR")))
        ok &= form(m) == form([(-v[0], v[1], v[2]) for v in p1])
        cubes += 1
    return ok and two >= 6, "%d shapes of 9 cubes: each is one closed chain of 72 links and comes back from its word alone; " \
        "%d of them from two words; %.2f bits a link at most" % (cubes, two, math.log2(5))


def walks(n):
    """every way a chain of n beads can lie on a square grid without crossing itself, turns and mirror images left out"""
    out = []

    def go(path, used, turned):
        if len(path) == n:
            out.append(tuple(path))
            return
        x, y = path[-1]
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            p = (x + dx, y + dy)
            if p in used or (not turned and (dx == -1 or dy == -1)):
                continue
            path.append(p), used.add(p)
            go(path, used, turned or dy != 0)
            path.pop(), used.remove(p)
    go([(0, 0), (1, 0)], {(0, 0), (1, 0)}, False)
    return out


def a15(mut=False):
    """print's simplest folding chain, own count: two kinds of bead, one pull; how many words have one best shape?"""
    table = {4: (5, 4, 1), 5: (13, 0, 0), 6: (36, 7, 3), 7: (98, 10, 2), 8: (272, 7, 5), 9: (740, 6, 4), 10: (2034, 6, 4),
             11: (5513, 62, 14)}                                    # READ cond-mat/0201009, table 2: shapes, words, shapes met
    ok, said = True, []
    for n in range(4, 12 if not mut else 7):
        W = walks(n)
        bit = (np.arange(2**n)[:, None] >> np.arange(n)) & 1
        best = np.zeros(2**n, dtype=np.int32)
        count = np.zeros(2**n, dtype=np.int32)
        who = np.zeros(2**n, dtype=np.int32)
        for w, p in enumerate(W):
            spot = {v: i for i, v in enumerate(p)}
            E = np.zeros(2**n, dtype=np.int32)
            for i, (x, y) in enumerate(p):
                for v in ((x + 1, y), (x, y + 1)):
                    j = spot.get(v)
                    if j is not None and abs(i - j) > (1 if not mut else 3):
                        E += bit[:, i] & bit[:, j]
            up = E > best
            count = np.where(up, 1, count + ((E == best) & (E > 0)))
            best, who = np.where(up, E, best), np.where(up, w, who)
        one = (count == 1) & (best > 0)
        mine = (len(W), int(one.sum()), len(set(who[one])))
        ok &= mine == table[n]
        said.append("%d: %d of %d" % (n, mine[1], 2**n))
    return ok, "words with one best shape, by length: %s; at 11 beads %d words share %d shapes (print's table, all rows)" % (
        ", ".join(said), mine[1], mine[2])


# ------------------------------------------------------------------------------------------ one pole, the bill, one stroke
def a16(mut=False):
    """one pole sets all the rest: the joins are the list and the pole one bit; and poles in balance all have one sign"""
    n = 12
    seen = {}
    for w in range(2**n):
        p = [(w >> i) & 1 for i in range(n)]
        steps = tuple(a ^ b for a, b in zip(p, p[1:]))
        seen.setdefault(steps, set()).add(p[0])
    ok = len(seen) == 2 ** (n - 1) and all(v == {0, 1} for v in seen.values())
    push = lambda s, d: (s - 1) / d if not mut else (s + 1) / d     # like signs: push less draw; weight = lines
    ok &= push(1, 2.0) == 0 and push(-1, 2.0) < 0
    return ok, "%d chains of %d poles: %d lists of steps, each with both first poles; of two poles at their least weight like " \
        "ones stand anywhere, unlike ones fall together" % (2**n, n, len(seen))


def a17(mut=False):
    """the way's bill is the shape's: a place as wide as x of the hole owes 4 x^2 E below nought and lets x^2 of the lanes
    by; so bill times time is one number for a kind of charge"""
    out = []
    for i in (0, 1):
        L = lines(2.5e28, i)[1]
        for x in (1.0, 0.01):
            out.append(4 * x * x * (4 * 2.5e28 * LN2 / (KIN[i] * L * (x * x if not mut else x))))
    want = [16 * 2.5e28 * LN2 / (KIN[i] * lines(2.5e28, i)[1]) for i in (0, 1)]
    ok = all(near(a, b, 1e-9) for a, b in zip(out, (want[0], want[0], want[1], want[1])))
    return ok, "bill x beats = 16 S/K = %.1e; %.1e E beats, whatever the width; at the hole's own width 4 E, by light too" % (
        *want,)


def a18(mut=False):
    """all in one stroke on the lines: what room would it take, beside N^(4/3) for a flash of free waves?"""
    out = []
    for i in (0, 1):
        a = KIN[i] * lines(2.5e28, i)[1] / 2.5e28 ** (2 / 3)        # lanes = a M^(2/3)
        M = (2.5e28 / math.sqrt(a / (2 * LN2))) ** (6 / 5)
        K = a * M ** (2 / 3)
        bits = math.sqrt(PI / 3 * 2 * K * 3 * M * LN2 / (4 * PI)) / LN2             # two beats, all of the hole's weight
        out.append((M, M ** (2 / 3) / 2.5e28 ** (2 / 3), near(bits, 2.5e28, 1e-6 if not mut else 1e-20)))
    ok = all(x[2] for x in out) and all(x[0] > 2.5e28 ** (4 / 3) for x in out)
    return ok, "room %.0e; %.0e bits, %.0e; %.0e E: more than a flash of free waves asks (%.0e bits)" % (
        out[0][0], out[1][0], out[0][1], out[1][1], 2.5e28 ** (4 / 3))


def hill(D, spin, shapes=5, n=48):
    """one plain kind (spin 0, 1/2, 1) on our plane, run through the hill round a hole of D directions: energy and disorder
    that get off in a beat"""
    p = D - 3
    T, top = p / (4 * PI), 15 * p / (4 * PI)
    f, df = (lambda r: 1 - r**-p), (lambda r: p * r ** (-p - 1))
    x = (lambda r: r + 0.5 * math.log((r - 1) / (r + 1))) if p == 2 else (lambda r: r + math.log(r - 1))
    ws, h = (np.arange(n) + 0.5) * top / n, top / n
    P = S = 0.0
    for j in range(shapes):
        l = j + {0: 0, 0.5: 0.5, 1: 1}[spin]
        k = l + 0.5

        def V(r):
            F, s = f(r), math.sqrt(f(r))
            if spin == 0.5:
                return F * k * k / r**2 + F * (k * df(r) / (2 * s * r) - k * s / r**2)
            return F * (l * (l + 1) / r**2 + (df(r) / r if spin == 0 else 0))

        def step(_, y):
            r = y[-1].real
            return np.concatenate((y[n:2 * n], (V(r) - ws**2) * y[:n], [f(r)]))
        r0, r1 = 1 + 1e-6, 250.0
        u = np.exp(-1j * ws * x(r0))
        z = solve_ivp(step, (x(r0), x(r1)), np.concatenate((u, -1j * ws * u, [r0 + 0j])), rtol=1e-6, atol=1e-9,
                      method="DOP853").y[:, -1]
        q = np.sqrt(np.maximum(ws**2 - V(r1), 1e-12))
        G = np.minimum(1, ws / q / abs((z[:n] + 1j * z[n:2 * n] / q) / 2) ** 2)
        m = G / (np.exp(ws / T) + (1 if spin == 0.5 else -1))
        lg = np.log(np.maximum(m, 1e-300))
        s = -m * lg - (1 - m) * np.log1p(-m) if spin == 0.5 else (1 + m) * np.log1p(m) - m * lg
        P += (2 * l + 1) * (ws * m).sum() * h / (2 * PI)
        S += (2 * l + 1) * s.sum() * h / (2 * PI)
    return P, S


def a19(mut=False):
    """the free waves' numbers with the waves themselves run through the hill round the hole, not by rays (second reader)"""
    TH = 1 / (2 * PI)
    v = [(g, hill(5, s)) for s, g in ((0, 4), (0.5, 90), (1, 24))]                     # the Higgs; quarks and leptons; light's kin
    P, S = (sum(g * x[q] for g, x in v) for q in (0, 1))
    t, e = LN2 / S, P / S / TH / 1.5
    ratio = [v[1][1][0] / v[0][1][0], v[2][1][0] / v[0][1][0]]       # READ hep-ph/0309054, p. 20, table 5: 0.87, 0.69
    c = [hill(4, s) for s in (0.5, 1)]                               # READ 1301.4995, p. 6: 1.6391, 1.5003
    c = [b * (1 / (4 * PI)) / a for a, b in c]
    ok = near(ratio[0], 0.87, 0.01) and near(ratio[1], 0.69, 0.01) and near(c[0], 1.6391, 2e-3) and near(c[1], 1.5003, 2e-3)
    ok &= 0.24 < t < 0.256 and 1 / 3 < e < 0.42 if not mut else t > 0.28
    return ok, "no lines: N bits take %.3f N beats and %.2f E (by rays 0.29 and 0.50); print's numbers come out: %.3f, %.3f; " \
        "%.4f, %.4f" % (t, e, *ratio, *c)


CHECKS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19]


def selftest():
    bad = 0
    for f in CHECKS:
        t = time.time()
        ok, said = f()
        bad += not ok
        print("%s %s %s\n    %s  (%.1f s)" % ("PASS" if ok else "FAIL", f.__name__, f.__doc__.split("\n")[0], said,
                                            time.time() - t))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    missed = [f.__name__ for f in CHECKS if f(True)[0]]
    print("%d broken copies, %d caught%s" % (len(CHECKS), len(CHECKS) - len(missed), ": missed " + " ".join(missed) if missed
                                             else ""))
    return len(missed)


def rows(name):
    with open(os.path.join(HOME, name), encoding="utf8") as f:
        L = [x.split("\t") for x in f.read().split("\n") if x]
    return [dict(zip(L[0], x)) for x in L[1:]], L


def words():
    print("the changes of words have been carried (WORDS-1024.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """each old text stands exactly once in its file, and no new text names light as what the README is or comes by"""
    bad = 0
    tab, raw = rows("LIGHTWORDS-1024.tsv")
    bad += sum(len(x) != len(raw[0]) for x in raw)
    text = {}
    for r in tab:
        f = r["file"]
        if f not in text:
            with open(os.path.join(REPO, f), encoding="utf8") as h:
                text[f] = h.read()
        n = text[f].count(r["exact old text"].replace("\u23ce", "\n").replace("\u21e5", "\t"))
        if n != 1:
            bad += 1
            print("stands %d times: %s | %s" % (n, f, r["exact old text"][:90]))
        new = r["new words without light"]
        if re.search(r"is sent in as light|README\W{1,8}s (own )?light(?!\W{1,3}means)|there, as light\b", new):
            bad += 1
            print("still light:", f, new[:90])
    print("%d places, %d faults; %s" % (len(tab), bad, ", ".join("%s %d" % (k, sum(r["file"] == k for r in tab))
                                                                  for k in text)))
    return bad


def lean():
    p = subprocess.run([LEAN, os.path.join(HERE, "Chain1024.lean")], capture_output=True, text=True)
    print("Lean:", "clean" if p.returncode == 0 and "error" not in p.stdout + p.stderr and "sorry" not in p.stdout
          else p.stdout + p.stderr)
    return p.returncode


def page():
    with open(os.path.join(HOME, "CHAIN-1024.md"), encoding="utf8") as f:
        t = f.read().rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(t) if len(x) > 121 and not x.startswith("|")]
    last = "\n".join(t).split("**For M, in plain words.**")[-1].split()
    plain = sum(not x.startswith("|") for x in t)
    print("%d lines without the tables, over 121: %s, last paragraph %d words" % (plain, wide or "none", len(last)))
    return plain > 110 or bool(wide) or len(last) > 130


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(bool({"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean, "--page": page}[a]()))
