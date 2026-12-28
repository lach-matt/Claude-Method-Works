#!/usr/bin/env python3
"""ell_holes_890.py -- item 890: what black holes say of the bulk's bending length l (ELL-HOLES-890.md,
ELL-HOLES-890.tsv)

Large holes, holes of l's own size, and our own hole.  Own code; nothing of the record is imported.
exact:    h4 (weight x warmth^2 x l), h6, h21 (slopes), h13 (energy of one line)
computed: h1, h2, h3, h5, h11, h12, h14
estimate: h7 (telescopes, chance), h8 (slip: READ, 887 on 684), h9, h10, h15 to h18, h20
READ:     the mid-size family (lemmas/data/gmid_N24.json, item 542: its three columns are copied below); the hole's
          write, lines and lean (850); slip widths 4.2e-18; 2.6e-15 m (887); extra heat 0.107 (853); Higgs zero 3.533e10
          GeV (607); eq. 7, 8 of hep-th/0212132; eq. 1 of 2505.24586; eq. 14 of 2407.04609; eq. 9, 10, 16 of 1809.05089;
          2107.14244; C5 = 4 log(2.71 to 2.8 r) of 1604.04832
recalled: the even X-ray sky (Gruber's fit); areas of the telescopes; masses of the particles
Closed here: how a partner or a share is told apart; coupled sides; reading at n; quiet light.
Run: --selftest | --mutants (each check with one thing broken must fail) | --selftest --tsv (writes the table)
"""
import math
import os
import sys
import time

import numpy as np

G, C, HB, KB, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
GEV, YR, PC, AU, SUN = 1e9 * EV, 3.15576e7, 3.0856775814913673e16, 1.495978707e11, 1.98841e30
PI, LN2, ALPHA = math.pi, math.log(2), 1 / 137.035999
HC = HB * C / GEV                                                       # GeV m
LP = math.sqrt(HB * G / C**3)
ELL = (0.667e-9, 10.607e-6)
FIVE = (0.667e-9, 1e-8, 1e-7, 1e-6, 10.607e-6)
FOUR = (1e-9, 3e-8, 1e-6, 1e-5)
N0 = 2.5e28                                                             # the README, bits
AGE = 13.8e9 * YR
RHO = 0.4 * GEV / C**2 * 1e6                                            # dark matter near us, kg/m^3
SPAN = math.log(ELL[1] / ELL[0])
ROWS = []


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def row(name, value, kind):
    ROWS.append((name, value, kind))


def between(lo, hi, ell):
    """a power law of l drawn through its values at the two ends of the window"""
    return lo * (ell / ELL[0]) ** (math.log(hi / lo) / SPAN)


# ------------------------------------------------------------------------------ the glow: steps of constant hill
def shares(n, spin, order, w):
    """share of one wave that the hill of f = 1 - 1/r^n lets by, for each w: the hill cut into thin steps (own route)"""
    r = np.concatenate([1 + np.geomspace(1e-9, 1.0, 2600), np.geomspace(2.0, 4000.0, 2400)[1:]])
    rs = r + (np.log(r - 1) if n == 1 else 0.5 * np.log((r - 1) / (r + 1)))
    d, m = np.diff(rs), np.sqrt((r[1:]) * (r[:-1]))
    m = np.where(m < 2, 1 + np.sqrt((r[1:] - 1) * (r[:-1] - 1)), m)
    f, fp = -np.expm1(-n * np.log(m)), n * m ** (-n - 1.0)
    if spin == 0:
        v = f * (order * (order + 1) / m**2 + fp / m)
    elif spin == 1:
        v = f * order * (order + 1) / m**2
    else:
        q = np.sqrt(f)
        v = (order * q / m) ** 2 + f * order * (fp / (2 * q * m) - q / m**2)
    w = np.asarray(w, dtype=complex)
    a, b = np.ones_like(w), 1j * w                                       # psi, psi' of the wave going out at the far end
    for i in range(len(d) - 1, -1, -1):                                  # step inward through each cell exactly
        k = np.sqrt(w * w - v[i] + 0j)
        k = np.where(np.abs(k) < 1e-12, 1e-12, k)
        c, s = np.cos(k * d[i]), np.sin(k * d[i])
        a, b = a * c - b * s / k, a * k * s + b * c
    came = (a + b / (1j * w)) / 2                                        # the part running outward at the face
    return np.real(1 / np.abs(came) ** 2)


W = np.linspace(0.02, 2.6, 87)
_S = {}


def lobes(n, spin):
    if (n, spin) not in _S:
        lo = {0: 0, 1: 1, 2: 1}[spin]
        tot = 0
        for o in range(lo, lo + 5):
            tot = tot + (2 * o if spin == 2 else 2 * o + 1) * shares(n, spin, o, W)
        _S[(n, spin)] = tot
    return _S[(n, spin)]


def glow(n, spin, mass=0.0, what="power"):
    """one state of one kind; spin 2 stands for matter (a half); in hbar c^2/r^2, or c/r for numbers; mass over heat"""
    t = n / (4 * PI)
    y = lobes(n, spin) / (np.exp(W / t) + (1 if spin == 2 else -1)) / (2 * PI)
    if what == "power":
        y = y * W
    x = np.linspace(max(mass * t, W[0]), W[-1], 700) if mass * t < W[-1] else None
    return 0.0 if x is None else float(np.trapezoid(np.interp(x, W, y), x))


KINDS = [(1, 2, 0), (2, 6, 0), (2, 4, 0.511e-3), (2, 4, 0.10566), (2, 4, 1.777)]
FREE = [(2, 12, m) for m in (2e-3, 5e-3, 0.095, 1.27, 4.18, 172.6)] + [(1, 16, 0), (1, 6, 80.4), (1, 3, 91.2), (0, 1,
    125.0)]
_P = {}


def power(t, n=2, free=None):
    """all known kinds at heat t (GeV), in hbar c^2/r^2; quarks free above 0.155 GeV"""
    free = t > 0.155 if free is None else free
    key = (round(12 * math.log(t)), n, free)
    if key not in _P:
        u = math.exp(key[0] / 12)
        _P[key] = 1.01 * sum(g * glow(n, s, m / u) for s, g, m in KINDS + (FREE if free else [(0, 3, 0.138)]))
    return _P[key]


# ------------------------------------------------------------------------------ the laws of a small and a wide hole
def heat(r, small=True):
    return HC / ((2 if small else 4) * PI * r)                            # GeV


def kg(r, ell):
    return 3 * PI * C**2 * r * r / (8 * G * ell)


def width(m, ell):
    return math.sqrt(8 * G * ell * m / (3 * PI)) / C


def life(r, ell):
    u = np.linspace(math.log(r * 1e-4), math.log(r), 260)
    y = [3 * PI * C**2 * math.exp(4 * a) / (4 * G * ell * HB * power(heat(math.exp(a)))) for a in u]
    return float(np.trapezoid(y, u))


def solve(f, lo, hi, want):
    up = f(hi) > f(lo)
    for _ in range(70):
        mid = math.sqrt(lo * hi)
        if (f(mid) < want) == up:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def readme(ell, bits=N0):
    """width, weight, warmth of the hole that holds so many bits: 2 pi^2 r^3 = 4 S l5^3, l5^3 = l_P^2 l"""
    r = (2 * bits * LN2 * LP**2 * ell / PI**2) ** (1 / 3)
    return r, kg(r, ell), heat(r)


# (1/(4 pi T l), radius on our plane, horizon's area), l = 1; READ, gmid_N24
MID = [(.085, .1471, .05735), (.12, .1976, .13429), (.2, .3029, .44875), (.3, .4211, 1.1038), (.4, .5324, 2.0515),
       (.5, .6359, 3.2386), (.6, .7373, 4.6915), (.8, .9348, 8.349), (1, 1.1296, 13.016), (1.5, 1.6112, 28.948),
       (2, 2.0949, 51.078), (3, 3.07, 113.95), (5, 5.0466, 315.23), (10, 10.021, 1256.9), (20, 20.006, 5022.4)]


def middle():
    """radius, weight (c^2 l/G), 4 pi T l of the holes round l's own size, the weight by dE = T dS from the least up"""
    b, r, a = (np.array(x) for x in zip(*MID))
    s, t = a / 4, 1 / (4 * PI * b)
    e = [3 * PI / 8 * (2 * s[0] / PI**2) ** (2 / 3)]
    for i in range(1, len(b)):                                           # power law between neighbours, exact step
        q = math.log(t[i] / t[i - 1]) / math.log(s[i] / s[i - 1]) + 1
        e.append(e[-1] + (t[i] * s[i] - t[i - 1] * s[i - 1]) / q)
    return r, np.array(e), 1 / b


# ------------------------------------------------------------------------------ the checks
def h1(mut=False):
    """round l's own size: where the plain law bends into ours"""
    r, e, q = middle()
    if mut:
        e = e * 1.4
    at = [float(np.exp(np.interp(math.log(x), np.log(r), np.log(e)))) for x in (0.4244, 1.0)]
    qt = [float(np.exp(np.interp(math.log(x), np.log(r), np.log(q)))) for x in (0.4244, 1.0)]
    tk = [[k * HC / (4 * PI * x) * GEV / KB for k in qt] for x in ELL]
    m = [[k * C**2 * x / G for k in at] for x in ELL]
    ev = [HC * 1e9 * qt[0] / (4 * PI * x) for x in ELL]
    row("weight c^2 l/G, kg", "%.1e; %.1e" % tuple(C**2 * x / G for x in ELL), "exact")
    row("hole 0.42 l wide: weight, kg; warmth, eV", "%.1e; %.1e | %.0f; %.1e" % (m[0][0], m[1][0], *ev), "computed on "
        "READ data")
    row("hole l wide: weight, kg; warmth, K", "%.1e; %.1e | %.1e; %.0f" % (m[0][1], m[1][1], tk[0][1], tk[1][1]),
        "computed on READ data")
    return near(e[-1], r[-1] / 2, 0.004) and near(e[0], 3 * PI / 8 * r[0] ** 2, 0.12), \
        "carried by T dS from 0.15 l to 20 l the weight ends at %.3f of the wide law (%.4f); 0.42 l wide: %.3f c^2 " \
        "l/G, %.1e; " \
        "%.1e kg, %.0f; %.2e eV; l wide: %.3f, %.1e; %.1e kg, %.1e; %.0f K" \
        % (e[-1], e[-1] / (r[-1] / 2), at[0], m[0][0], m[1][0], *ev, at[1], m[0][1], m[1][1], tk[0][1], tk[1][1])


def h2(mut=False):
    """my own glow against known numbers and the record's"""
    plain = [glow(1, s) for s in (0, 2, 1)]
    ours = [glow(2, s) for s in (0, 2, 1)]
    known, rec = (2.98e-4, 1.64e-4, 6.74e-5), 1.8e-3
    if mut:
        plain[2] *= 1.2
    return all(near(a, b, 0.03) for a, b in zip(plain, known)) and near(ours[2], rec, 0.1), \
        "a state of plain, matter, light: plain hole %.2e, %.2e, %.2e (known 2.98e-4, 1.64e-4, 6.74e-5); ours %.2e, " \
        "%.2e, " \
        "%.2e; all kinds at 3.7 GeV %.3f, at 0.15 free %.3f, bound %.3f, at 1 keV %.4f" \
        % (*plain, *ours, power(3.7), power(0.149, 2, True), power(0.149, 2, False), power(1e-6))


def h3(mut=False):
    """the README's own hole: what each quantity is, and its power of l"""
    a, b = [readme(x) for x in ELL]
    t = [life(x[0], e) for x, e in zip((a, b), ELL)]
    act = [x[1] * C * x[0] / HB for x in (a, b)]                           # weight x width, in hbar/c: the same at any l
    pc = [power(a[2]) / act[0], power(b[2], 2, True) / act[1], power(b[2], 2, False) / act[1]]
    slope = [math.log(y / x) / SPAN for x, y in zip(a, b)]
    if mut:
        slope[1] *= 2
    row("README's hole: width, m; weight, kg; warmth, GeV", "%.1e; %.1e | %.0f; %.1f | %.2f; %.3f"
        % (a[0], b[0], a[1], b[1], a[2], b[2]), "exact on 2.5e28 bits")
    row("the same, bare: life", "%.0f s; %.1f h" % (t[0], t[1] / 3600), "computed")
    return near(slope[0], 1 / 3, 1e-9) and near(slope[1], -1 / 3, 1e-9) and near(slope[2], -1 / 3, 1e-9) and \
        near(t[0], 272, 0.15) and near(pc[0], 5.1e-29, 0.12) and near(pc[2], 1.2e-29, 0.15) and near(act[0], act[1],
            1e-9), \
        "%.2e; %.2e m, %.0f; %.1f kg, %.2f; %.3f GeV; bare life %.0f s; %.1f h (record 272 s; 3.3 h); loses %.1e; " \
        "%.1e, %.1e " \
        "of itself a clock (record 5.1e-29; 3.6, 1.2e-29); powers of l: width %.3f, weight %.3f, warmth %.3f" \
        % (a[0], b[0], a[1], b[1], a[2], b[2], t[0], t[1] / 3600, *pc, *slope)


def h4(mut=False):
    """weight x warmth^2 x l is a constant of nature for every small hole: l = 3 hbar^2 c^4/(32 pi G M (kT)^2)"""
    k = [kg(r, e) * (heat(r) * GEV) ** 2 * e for r in (1e-18, 3e-13) for e in ELL]
    want = 3 * HB**2 * C**4 / (32 * PI * G) * (2 if mut else 1)
    row("weight x (kT)^2 x l, for any small hole, kg J^2 m", "%.3e" % want, "exact")
    return all(near(x, want, 1e-9) for x in k), \
        "%.4e kg J^2 m at every width and l (exact); so an error of 10 in 100 in the weight and 5 in the warmth " \
            "gives l to 14" % want


def ending(ell, t):
    """radius of a small hole that has t seconds left"""
    return solve(lambda r: life(r, ell), 1e-22, 1e-11, t)


def slip(ell):
    return between(4.2e-18, 2.6e-15, ell)


def h5(mut=False):
    """the end of a small old hole on our plane, for five lengths"""
    out = []
    for e in FIVE:
        r1, ry = ending(e, 1.0), ending(e, YR)
        s = slip(e)
        out.append((kg(r1, e), heat(r1), heat(ry), kg(s, e), heat(s), life(s, e), kg(r1, e) * C**2 / 2))
    if mut:
        out[0] = (out[0][0] * 1.5,) + out[0][1:]
    flat = 1.06e13 / 7.8e3 / 1e3                                          # kg, one second left, plain (READ, 2505.24586)
    for e, o in zip(FIVE, out):
        row("end of a hole, l = %.3g m" % e, "1 s left: %.2g kg, %.2g GeV; 1 year left: %.2g GeV; bare it leaves our "
            "plane with "
            "%.0f kg at %.2g GeV, %.2g s left" % o[:6], "computed; the leaving: estimate on READ")
    return near(out[0][0], 10.6, 0.08) and near(out[-1][0], 0.08, 0.15) and flat > 1e5 * out[0][0], \
        "one second left: " + ", ".join("%.2g" % o[0] for o in out) + " kg, " + ", ".join("%.2g" % o[1] for o in out) + \
        " GeV (plain %.1e kg, 7,800 GeV); a year left: " % flat + ", ".join("%.2g" % o[2] for o in
            out) + " GeV; bare ones " \
        "leave with " + ", ".join("%.0f" % o[3] for o in out) + " kg at " + ", ".join("%.2g" % o[4] for o in out) + \
        " GeV, " + ", ".join("%.2g" % o[5] for o in out) + " s left"


def h6(mut=False):
    """the light curve tells the dimensions: glow as 1/sqrt(time left) in ours, as time^(-2/3) in plain gravity"""
    def run(n):
        """dM/dt = -1/r^2 with M = r^n (n = 2 ours, 1 plain): glow against time left, followed step by step"""
        r, t, seen, dt = 1e-3, 0.0, [], None
        while r < 1:
            dr = 1e-3 * r
            t += n * (r + dr / 2) ** (n + 1) * dr
            r += dr
            seen.append((t, r**-2, 1 / r))
        a, b = seen[len(seen) // 2], seen[-1]
        return [math.log(b[i] / a[i]) / math.log(b[0] / a[0]) for i in (1, 2)]
    a, b = run(2), run(1)
    if mut:
        a = b
    return near(a[0], -0.5, 0.01) and near(a[1], -0.25, 0.01) and near(b[0], -2 / 3, 0.01) and near(b[1], -1 / 3,
        0.01), \
        "glow against time left %.3f, warmth %.3f in ours; %.3f and %.3f in plain gravity" % (*a, *b)


def photons(e1, t, ell=None):
    """light above e1 (GeV) from heat t to the end: eq. 1 of 2505.24586 for a plain hole, times the weight ours
    has left"""
    if e1 < t:
        n = 9e35 * (2 * t**-1.5 * (e1**-0.5 - t**-0.5) + 0.5 * t**-2)
    else:
        n, t = 9e35 * 0.5 * e1**-2, e1
    return n if ell is None else n * kg(HC / (2 * PI * t), ell) / (1.06e10 / t)


def sky(e):
    """E^2 dN/dE of the even X-ray and gamma sky, keV/(cm^2 s sr), e in keV (Gruber's fit, recalled)"""
    if e < 60:
        return e * 7.877 * e**-0.29 * math.exp(-e / 41.13)
    return e * (0.0259 * (e / 60) ** -5.5 + 0.504 * (e / 60) ** -1.58 + 0.0288 * (e / 60) ** -1.05)


def dying(ell):
    """least weight still here, and how many can die near us in a cubic parsec and year, if they make as much X-ray and
    gamma light as the whole even sky has (equal numbers in each step of weight)"""
    r = ending(ell, AGE)
    m, t = kg(r, ell), heat(r) * 1e6
    x = W * 2 * PI                                                       # energy over heat
    dn = 2 * lobes(2, 1) / np.expm1(x) / (2 * PI) * C / r
    col = 1.2e22 * GEV / C**2 / m                                         # half the sky, a cm^2 (halo, recalled)
    worst = max(a * w * d * col / (4 * PI) / sky(a) for a, w, d in zip(x * t, W, dn) if a > 1)
    f = min(1.0, 1 / worst)
    return m, f, f * RHO * PC**3 / m / (2 * AGE / YR)


def h7(mut=False):
    """how far off an end would be seen, and how often one may come that near"""
    lat, lha = (0.9, 0.1, 10), (5e4, 500.0, 10)                           # m^2, GeV, quanta wanted (recalled)

    def far(tel, t, ell):
        return math.sqrt(photons(tel[1], t, ell) * tel[0] / (4 * PI * tel[2])) / AU
    plain = [far(lat, 7.8e3 / 100 ** (1 / 3), None), far(lha, 7.8e3 / 100 ** (1 / 3), None)]
    got = []
    for e in FIVE:
        t = heat(ending(e, 100.0))
        m, f, rate = dying(e)
        d = [far(lat, t, e), far(lha, t, e)]
        got.append((*d, rate, rate * 4 / 3 * PI * (d[0] * AU / PC) ** 3, m, f))
        row("an end seen from, AU, l = %.3g m: space telescope at 0.1 GeV | LHAASO" % e, "%.0f | "
            "%.2g" % tuple(d), "estimate")
    if mut:
        plain[1] *= 5
    row("ends near us at most, a cubic parsec and year; within reach, a year", "%.0e to %.0e; %.0e to %.0e"
        % (got[0][2], got[-1][2], got[0][3], got[-1][3]), "estimate")
    return 2e4 < plain[1] < 2e5 and got[0][0] < 1e3 and got[-1][3] < 1e-3, \
        "plain hole seen from %.0f and %.1e AU (print: 0.5 pc = 1e5 AU for LHAASO); ours: space telescope " \
        % tuple(plain) + \
        ", ".join("%.0f" % g[0] for g in got) + " AU, LHAASO " + ", ".join("%.2g" % g[1] for g in
            got) + " AU; ends at most " + \
        ", ".join("%.0e" % g[2] for g in got) + " a cubic parsec and year (share of the dark matter " + \
        ", ".join("%.0e" % g[5] for g in got) + "), within reach " + ", ".join("%.0e" % g[3] for g in got) + " a year"


def h8(mut=False):
    """from which l on a bare hole of the README's weight can't stay on our plane"""
    def gap(e):
        return slip(e) / readme(e)[0] * (3 if mut else 1)
    cross = solve(gap, *ELL, 1.0)
    p = math.log(slip(ELL[1]) / slip(ELL[0])) / SPAN
    row("l over which a bare hole as heavy as the README's has left our plane, m", "%.1e" % cross, "estimate on READ "
        "(684, 887)")
    return near(p, 2 / 3, 0.02) and 3e-9 < cross < 1e-8, \
        "slip width goes as l^%.3f, the README's as l^(1/3): equal at l = %.1f nm; over it an old hole's end can't " \
        "be taken for " \
        "a white mouth of ours, and ours needs its lines to stay" % (p, cross * 1e9)


def h9(mut=False):
    """the old road: large holes that lose weight to the bulk; what it would give, had it stood"""
    def l_age(suns, yrs):
        return math.sqrt(1.2e2 * suns**3 / yrs) * 1e-3                     # eq. 8 of hep-th/0212132
    def l_loss(suns, a_year):
        return math.sqrt(a_year * suns**2 / 2.8e-3) * 1e-3                 # eq. 7
    a = [l_age(8.5, 1.1e7), l_age(10, 1e10), l_age(4.53, 1.15e10)]
    b = [l_loss(30, x) for x in (1e-11, 1e-15)]
    if mut:
        a[1] *= 3
    row("dead road, l from ages: 8.5 suns, 11 million y | 10 suns, 1e10 y | 4.53 suns, 1.15e10 y, m", "%.1e | %.1e | "
        "%.1e" % tuple(a),
        "their law, READ")
    row("dead road, l from pairs of 30 suns that merge at all: careful | bold, m", "%.1e | %.1e" % tuple(b), "their "
        "laws, READ")
    return near(a[0], 8e-5, 0.1) and near(a[1], 3e-6, 0.2) and b[1] < 3e-8, \
        "ages: under %.0f um, %.1f um, %.1f um; pairs that merge: %.1f um or %.0f nm" % (a[0] * 1e6, a[1] * 1e6, a[2]
            * 1e6,
                                                                                b[0] * 1e6, b[1] * 1e9)


def h10(mut=False):
    """the shape of the sky's holes: a depth widens the shadow by (2/27)(l c^2/GM)^2 (eq. 14 of 2407.04609)"""
    def top(suns, err):
        return G * suns * SUN / C**2 * math.sqrt(err * 27 / 2)
    sgr = [top(4.3e6, x / (3 * math.sqrt(3)) - 1) for x in (5.5, 5.3)]
    ring = top(62.7, 0.024 + 0.007)
    best = [2 / 27 * (e * C**2 / (G * 3 * SUN)) ** 2 for e in ELL]
    if mut:
        ring /= 100
    row("l from shape: Sgr A* shadow | ringing of GW250114, m", "%.0e, %.0e | %.0e" % (*sgr, ring), "B, upper; estimate")
    row("what our l does to the shadow of 3 suns", "%.0e; %.0e" % tuple(best), "computed")
    return near(sgr[0], 5.7e9, 0.1) and near(sgr[1], 2.4e9, 0.4) and 2e4 < ring < 1e5, \
        "Sgr A*: %.1e, %.1e m (print 5.7e9, 2.4e9); GW250114, note good to 3 in 100: %.0f km; to see our l on 3 " \
        "suns the shape " \
        "must be known to %.0e; %.0e" % (*sgr, ring / 1e3, *best)


def h11(mut=False):
    """how far down the sky's holes reach, and whether they touch the bulk's own great face (730)"""
    deep = [[e * math.log(2.75 * 2 * G * m * SUN / C**2 / e) for m in (3, 4e10)] for e in ELL]
    rho = 0.107 * 0.2271 * 4.17e-14                                        # J/m^3, the most dark heat today (READ, 853)
    z = [(3 * e**2 * C**4 / (8 * PI * G * rho)) ** 0.25 for e in ELL]
    t = [HB * C / (PI * KB * x) for x in z]
    touch = [x / 2.75 for x in z]
    suns = [x * C**2 / (2 * G * SUN) for x in touch]
    down = [e * math.log(x / e) for e, x in zip(ELL, z)]
    colder = [HB * C / (4 * PI * KB * r) / x for r, x in zip(touch, t)]   
        # hole's warmth over the face's, at first touch
    gain = [4 * PI * 27 / 4 * r**2 * rho * C / C**2 * YR / (m * SUN) for r, m in zip(touch, suns)]
    if mut:
        colder = [x * 4 for x in colder]
    row("reach into the depth: 3 | 4e10 suns, m", "%.1e; %.1e | %.1e; "
        "%.1e" % (deep[0][0], deep[1][0], deep[0][1], deep[1][1]),
        "computed on READ")
    row("the bulk's great face, if dark heat is at its most: warmth, K; how far down, m; holes that touch it from, suns",
        "%.0e; %.0e | %.1e; %.1e | %.0e; %.0e" % (*t, *down, *suns), "computed; touching: estimate")
    return deep[1][1] < 1e-3 and max(colder) < 1 and max(gain) < 1e-12, \
        "reach %.0f nm; %.2f mm for 3 suns, %.0f nm; %.2f mm for the heaviest; great face at most %.0e; %.0e K " \
        "warm, %.0f nm; " \
        "%.2f mm down, touched by holes over %.0e; %.0e suns, which are then %.2f; %.2f times as warm as it: heat " \
        "runs into them, %.0e; %.0e of their " \
        "weight a year" % (deep[0][0] * 1e9, deep[1][0] * 1e3, deep[0][1] * 1e9, deep[1][1] * 1e3, *t, down[0] * 1e9,
            down[1] * 1e3,
                           *suns, *colder, *gain)


def h12(mut=False):
    """a dark passer-by whose weight the planets tell: its warmth gives l, and no warmth gives a floor"""
    out = []
    for g in (1e17, 1e18, 1e19):
        m = g / 1e3
        plain = 1.06e13 / g * 1e6                                          # keV
        ours = [heat(width(m, e)) * 1e6 for e in ELL]
        out.append((g, plain, *ours))
    m = 1e15
    floor = 3 * HB**2 * C**4 / (32 * PI * G * m * (1e3 * EV) ** 2)
    num = [2 * glow(2, 1, 0, "number") * C / width(m, e) for e in ELL]
    reach = [math.sqrt(x * 1.0 * 1e5 / (4 * PI * 30)) / AU for x in num]   # 1 m^2, a day, 30 quanta
    odds = [PI * (x * AU) ** 2 * RHO / m * 2.5e5 * YR for x in reach]      # all the dark matter, 250 km/s
    if mut:
        floor *= 0.1
    row("passer-by of 1e18 g: seen from, AU; so near once in, years", "%.0e; %.0e | %.0e; "
        "%.0e" % (*reach, *(1 / x for x in odds)),
        "estimate")
    for o in out:
        row("passer-by of %.0e g: warmth in plain gravity | ours, keV" % o[0], "%.3g | %.3g; %.2g" % o[1:], "computed")
    row("passer-by of 1e18 g with no glow over 1 keV of warmth: l is over, m", "%.1e" % floor, "I: computed")
    return near(floor, 1.56e-9, 0.03) and out[0][1] > 20 * out[0][2] and 1e-4 < reach[0] < 1, \
        "; ".join("%.0e g: %.3g keV, ours %.3g; "
        "%.2g" % o for o in out) + "; 1e18 g felt but colder than 1 keV: l over %.2f nm; " \
        "%.0e; %.0e quanta a second, 30 of them in a day on 1 m^2 from %.0e; %.0e AU, so near once in %.0e; %.0e years" \
        % (floor * 1e9, *num, *reach, *(1 / x for x in odds))


def lines(r, ell):
    """lines whose field at the edge is as strong as our plane's push (READ, 887)"""
    return math.sqrt(24 * ALPHA) * r * r / (ell * LP)


def h13(mut=False):
    """each magnetic line through the hole goes with the same energy at every l; the bits that fit on it tell l"""
    per = 3 * PI / 8 / math.sqrt(24 * ALPHA) * math.sqrt(HB * C**5 / G)
    got = [kg(r, e) * C**2 / lines(r, e) for r in (1e-18, 1e-15) for e in ELL]
    r1 = [math.sqrt(e * LP / math.sqrt(24 * ALPHA)) for e in ELL]
    bits = [PI**2 * r**3 / (2 * LP**2 * e) / LN2 for r, e in zip(r1, ELL)]
    if mut:
        got[1] *= 2
    row("least hole with one whole line: energy, J (any l) | bits", "%.1e | %.1e; %.1e" % (per, *bits), "exact | exact")
    row("its weight, mg; width, m", "%.3f | %.1e; %.1e" % (per / C**2 * 1e6, *r1), "exact")
    return all(near(x, per, 1e-9) for x in got) and near(math.log(bits[1] / bits[0]) / SPAN, 0.5, 1e-9), \
        "%.2e J a line (%.3f mg, %.1f tonnes of TNT) at every l; one line's hole holds %.1e; %.1e bits, as the root " \
        "of l" \
        % (per, per / C**2 * 1e6, per / 4.184e9, *bits)


def h14(mut=False):
    """the least README that would show l: energy against bits, and what a machine of a given fineness asks"""
    def joule(n, e):
        return readme(e, n)[1] * C**2
    few = [joule(1e3, e) for e in ELL]
    fine = [kg(1e-19, e) * C**2 for e in ELL]
    held = [PI**2 * (1e-19) ** 3 / (2 * LP**2 * e) / LN2 for e in ELL]
    lam = (joule(N0, ELL[0]) / joule(N0, ELL[1])) ** 3 * ELL[0] / ELL[1]    # l goes as bits^2 / energy^3
    if mut:
        lam *= 1.1
    row("README of 1,000 bits: energy, J; width, m", "%.0f; %.1f | %.0e; "
        "%.0e" % (*few, *(readme(e, 1e3)[0] for e in ELL)), "exact")
    row("a machine as fine as 1e-19 m: energy for a hole, J; its bits", "%.0e; %.0e | %.0e; "
        "%.0e" % (*fine, *held), "exact")
    return near(lam, 1, 1e-9) and few[0] < 1e3 and fine[0] > 1e14, \
        "1,000 bits: %.0f; %.1f J in %.0e; %.0e m; a packet 1e-19 m wide becomes a hole at %.0e; %.0e J, with %.0e; " \
        "%.0e bits; " \
        "l = bits^2/energy^3 (exact), so 3 in 100 on the energy gives l to 10" % (*few, *(readme(e, 1e3)[0] for e in
            ELL), *fine, *held)


def folds(ell, best=True):
    """how far 850's law leans while the README goes out: 18 S/lanes/2e18 (READ), ten lanes a line (six from
    0.155 GeV down)"""
    p = between(1.9e9, 7.6e7, ell) * (1 if best else 0.505)
    return 18 * N0 * LN2 / (p * (10 if readme(ell)[2] > 0.155 else 6)) / 2e18


def h15(mut=False):
    """from which l on 850's law can't hold the edge till all is out"""
    edge = solve(folds, 1e-10, 1e-7, 10.0 * (4 if mut else 1))
    eight = solve(lambda e: 1.25 * folds(e), 1e-10, 1e-7, 10.0)              # the second reader's eight lanes, not ten
    out = [1 - max(0.0, 1 - 10 / folds(e)) ** 3 for e in FOUR]
    worst = [1 - max(0.0, 1 - 8 / folds(e, False)) ** 3 for e in FOUR]        # fewest lines and eight lanes
    row("850's law holds till all is out for l up to, m", "%.1e at best; %.1e with eight lanes a line" % (edge, eight),
        "estimate on READ (850)")
    row("share of the README out before its edge leans away, l = 1 nm, 0.03, 1, 10 um", ", "
        "".join("%.2f" % x for x in out)
        + " at best; " + ", ".join("%.2f" % x for x in worst) + " at worst", "estimate on READ")
    return near(folds(ELL[0]), 8.2, 0.03) and near(folds(ELL[1]), 342, 0.05) and 1e-9 < edge < 1.5e-9, \
        "%.1f; %.0f e-folds at the ends, 10 borne; enough up to l = %.1f nm at best, %.2f with eight lanes; out in " \
        "time: %s; at worst %s" % (folds(ELL[0]), folds(ELL[1]), edge * 1e9, eight * 1e9, ", "
        "".join("%.2f" % x for x in out),
                                   ", ".join("%.2f" % x for x in worst))


def h16(mut=False):
    """up to which l the README's hole is hot enough for free quarks"""
    edge = solve(lambda e: readme(e)[2], 1e-9, 1e-4, 0.155 * (3 if mut else 1))
    row("quarks run free round the README's hole for l under, m", "%.1e" % edge, "computed; 0.155 GeV recalled")
    return near(edge, 9.3e-6, 0.05), "0.155 GeV is met at l = %.1f um: free below" % (edge * 1e6)


def h17(mut=False):
    """could the great neutrino of 2023 (220 PeV) be an old hole's end in our bulk?"""
    t = 220e6 / 4                                                          # GeV: such quanta come at some 4 heats
    e = [kg(HC / (2 * PI * t), x) * C**2 / GEV for x in ELL]
    n = [0.05 * x / 220e6 for x in e]
    d = [math.sqrt(x * 400 / (4 * PI)) for x in n]                          # 400 m^2 for the detector (recalled)
    if mut:
        d = [x * 1e6 for x in d]
    row("the 220 PeV neutrino as an old hole's end: how near, m", "%.0e; %.0e" % tuple(d), "estimate")
    return max(d) < 1e5, "left at that warmth: %.0e; %.0e GeV, %.0e; %.0e such neutrinos; it would have died within " \
    "%.0f; %.0f m " \
        "of the detector" % (*e, *n, *d)


def h18(mut=False):
    """cosmic rays, small holes and the Higgs: a printed top on l, and why it says nothing the foot hasn't said"""
    def l_of(ev):
        return (HB * C / (ev * EV)) ** 3 / LP**2
    top = l_of(10**18.82)
    turn = 3.533e19 * (0.01 if mut else 1)
    bulk = [HB * C / (LP**2 * e) ** (1 / 3) / EV for e in ELL]
    row("top on l if cosmic rays' small holes would have ended our vacuum, m", "%.1e, only if the Higgs turns under "
        "%.0e eV; it "
        "turns at %.1e" % (top, 10**18.82, turn), "I; READ and computed")
    row("the bulk's own scale, eV", "%.1e; %.1e" % tuple(bulk), "exact")
    return near(l_of(turn), ELL[0], 0.02) and max(bulk) <= turn * 1.01, \
        "10^18.82 eV is l = %.2f um; the bulk's scale runs from %.2e to %.2e eV, never over the Higgs' turning " \
        "%.2e: their own " \
        "condition fails all through the window" % (top * 1e6, *bulk, turn)


def h19(mut=False):
    """the table for M: our hole and the old ones at four lengths"""
    tab = []
    for e in FOUR:
        r, m, t = readme(e)
        fed = between(0.22e-6, 0.23e-3, e)                                 
            # quickest write that keeps it full (READ, 850)
        dark = between(5e17, 2e23, e)
        s, old = slip(e), ending(e, AGE)
        tab.append((m, r, t, m * C**2 * math.sqrt(2) / 6, life(r, e), fed, dark, kg(old, e) * 1e3, heat(old) * 1e6,
            heat(s)))
        row("our hole, l = %.0e m: kg, m, GeV, first glow J, bare life s, quickest write s" % e,
            "%.0f, %.1e, %.2f, %.1e, %.0f, %.0e" % tab[-1][:6], "exact, computed; write READ")
        row("the same: near plane costs dark energy | least old hole here, g, keV | bare ones go dark at, GeV",
            "%.0e | %.1e, %.0f | %.3g" % tab[-1][6:], "READ, by powers | computed | estimate")
    if mut:
        tab[0], tab[3] = tab[3], tab[0]
    return tab[0][0] > tab[1][0] > tab[2][0] > tab[3][0] and near(tab[0][5] / tab[3][5], (1e-9 / 1e-5) ** 0.72, 0.1), \
        " | ".join("%.0f kg %.1e m %.2f GeV %.1e J %.0f s %.0e s %.0e %.0e g %.0f keV %.3g GeV" % x for x in tab)


def h20(mut=False):
    """holes of l's own size: how long they last, and from which weight a star or a planet can't feel l"""
    last = [life(0.42 * e, e) / YR for e in ELL]
    pull = [[e * v * v / (2 * G) * 1e3 for e in ELL] for v in (5e5, 5e3)]    
        # reach 2GM/v^2 = l; Sun's heart, rock (m/s)
    size = [0.131 * C**2 * e / G * 1e3 for e in ELL]
    if mut:
        size = [x * 1e-8 for x in size]
    row("a hole 0.42 l wide lasts, years", "%.0e; %.0e" % tuple(last), "computed")
    row("in the Sun's heart | in rock only holes under this weight feel l, g", "%.0e; %.0e | %.0e; "
        "%.0e" % (*pull[0], *pull[1]),
        "estimate")
    return min(last) > 1e20 and all(a > 20 * b for a, b in zip(size, pull[0])), \
        "a hole 0.42 l wide lasts %.0e; %.0e years; a star feels l only in holes under %.0e; %.0e g, rock under " \
        "%.0e; %.0e g; " \
        "those of l's own size weigh %.0e; %.0e g" % (*last, *pull[0], *pull[1], *size)


def h21(mut=False):
    """the knee: where the summed glow of all old holes of all weights bends, and how it falls above it"""
    t = [dying_heat(e) for e in FIVE]
    slope = math.log(t[-1] / t[0]) / SPAN
    fall = {}
    for n, k in ((2, 2), (1, 1)):                                        
        # light for each step of warmth: weight ~ warmth^-k
        x = np.geomspace(1.0, 1e3, 40001)
        w = x ** -float(k)
        e = [float(np.sum(-np.diff(w) * np.interp(q / np.sqrt(x[1:] * x[:-1]) * 1.0, *BAND))) for q in (30.0, 100.0)]
        fall[n] = math.log(e[1] / e[0]) / math.log(100 / 30)
    if mut:
        fall[2] = fall[1]
    row("warmth of the holes that end today, keV, l = 0.667 nm, 10 nm, 0.1, 1, 10.6 um", ", "
        "".join("%.0f" % x for x in t), "computed")
    return near(slope, -0.25, 0.12) and near(fall[2], -2, 0.03) and near(fall[1], -1, 0.03), \
        "holes that end today: " + ", ".join("%.0f" % x for x in
            t) + " keV, as l^%.2f; above the knee the summed light falls as " \
        "E^%.2f in ours, E^%.2f in plain gravity (E^2 dN/dE)" % (slope, fall[2], fall[1])


BAND = (np.linspace(0, 40, 801), np.linspace(0, 40, 801) ** 4 / np.expm1(np.maximum(np.linspace(0, 40, 801), 1e-6)))


def dying_heat(ell):
    return heat(ending(ell, AGE)) * 1e6


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21]


HEAD = ("block", "name", "seen or assumed", "law that ties it to l (power)", "l or value", "honest "
    "error", "kind", "leans on",
        "sharper by, when", "label and source")
ROADS = [
    ("ages of known holes", "old holes of 4.5 to 10 suns are still there", "life = 120 y M^3 (1 mm/l)^2; l as "
        "age^(-1/2)",
     "would be 3e-6 m (10 suns), 1e-6 m or more (4.5 suns or more)", "to 3 times", "D: static wide holes solved 2011, "
     "2012; made by a "
     "fall 2016; turning 2021", "the guess that the bulk acts as (l/l_P)^2 free kinds of light", "nothing",
     "READ hep-th/0212132 eq. 8, 0906.5351, 1604.04832, 2108.00016, 2107.14244 note 1; extract 1909.04050, "
     "hep-th/0608208; h9"),
    ("pairs of holes merge at all", "loss must be under 1e-11 (careful) or 1e-15 (bold) suns a year", "loss = 2.8e-3 "
        "l_mm^2/M^2; l as "
     "loss^(1/2)", "would be 1.8e-6 m or 1.8e-8 m", "100 times, by the start distance", "D: the same root as the ages",
     "the same guess", "nothing", "READ 2107.14244 eq. 9; h9"),
    ("revival: a colder horizon in the depth", "the bulk's great face, if dark heat is at 0.107 kinds", "face's depth "
        "l ln(z/l), "
     "z^4 = 3 l^2 c^4/(8 pi G rho)", "none", "to twice in the touching", "D as a road: holes wide enough to touch are "
     "colder than it",
     "730; solved droplets", "dark heat measured", "READ 2301.02587; record 730, 853; h11"),
    ("shadow of our galaxy's hole", "4.3 to 5.5 GM/c^2", "wider by (2/27)(l c^2/GM)^2; l as error^(1/2)", "under 2.4e9 "
        "to 5.7e9 m",
     "68 in 100", "B, upper", "gravity's first term in the depth", "never enough: 3 suns differ by 2e-27; 4e-19",
     "READ 2407.04609 eq. 14 to 16; h10"),
    ("ringing of GW250114", "main note within +0.7 (-2.3, +2.4) in 100", "the same term, note taken as "
        "1/shadow", "under some 6e4 m",
     "to 3 times", "B, upper", "the same term", "never enough", "extract 2610.09503; estimate h10"),
    ("tidal charge", "not below -0.38 M^2 (GW150914; ten ringings)", "none: a free number in print; the depth's first "
        "term is l^2/r^3",
     "-", "-", "D as a road", "a shape with no bulk known for it", "-", "READ 2311.03556, 2407.04609 eq. 2"),
    ("weight and warmth of one small hole", "one is seen", "l = 3 hbar^2 c^4/(32 pi G M (kT)^2); -1 in weight, -2 in "
        "warmth",
     "gives l", "14 in 100 for 10 and 5", "I: one is seen", "a hole in five dimensions", "chance", "exact; h4"),
    ("the last flash", "an end is seen, with its distance", "glow as (l t)^(-1/2), warmth as (l t)^(-1/4)", "gives l",
     "as above", "I: one is seen, and it stays on our plane", "the same law; the hold of 684", "2e-9 a year within "
     "reach at most",
     "h5, h6, h7; READ 2505.24586; extract 2603.16508, 2610.14058, 2512.08778"),
    ("where a bare one goes dark", "a glow that breaks off", "warmth as l^(-2/3)", "gives l", "to twice", "I (887)",
     "the hold of 684, whose sign isn't summed (CHECK-OLDHOLES-887)", "that sum first", "record 887; h5"),
    ("the bend in the summed glow", "old holes of all weights", "bend at some 5 times 982 to 93 keV, l as bend^(-4); "
        "above it one power "
     "steeper than plain", "gives l", "four times the bend's", "I: such holes are, and outshine the rest", "the same "
     "law",
     "MeV telescopes, 2027 on (recalled)", "h21"),
    ("a dark passer-by", "weight felt by the planets, warmth or none seen", "as weight and warmth", "over 1.6e-9 m for "
        "1e18 g colder "
     "than 1 keV", "as the weight's", "I: one is seen", "the same law", "once in 3e3; 3e5 years so near", "h12; READ "
     "2605.26204"),
    ("old small holes as the dark matter", "all of it, by a plain fall, no hotter than one push", "weight at least 0.2 "
        "c^2 l/G; l as "
     "weight", "under 4e-7 m", "5e-8 to 1.1e-5", "I, three ifs", "lensing's top 1e23 to 2e23 g", "lensing now; with "
     "the hum of "
     "their birth, LISA in the 2030s", "record, CHECK-OLDHOLES-887, 1"),
    ("cosmic rays, small holes and the Higgs", "our vacuum still stands", "bulk's scale as l^(-1/3); over 10^18.8 "
        "eV", "would be under "
     "1.0e-7 m", "-", "C with the foot: needs the Higgs to turn below the bulk's scale, never so above the foot", "the "
     "Higgs tie",
     "the top quark's weight", "READ 1809.05089 eq. 9, 16; record 382; h18"),
    ("850's law holds to the end", "the README leaves before the edge leans away", "e-folds as l^(1/3)", "up to 1.2e-9 "
        "m (6e-10 with "
     "eight lanes a line)", "to 4 times", "I: the law as put in by hand", "lanes, 10 e-folds borne", "a sum", "record "
     "850; h15"),
    ("our own hole: energy against bits", "a known number of bits, and the energy at which the hole appears", "l = k "
        "bits^2/energy^3",
     "gives l", "3 times the energy's error", "M, once built", "bits fill the hole's room", "the machine", "exact; h3, "
     "h14"),
    ("our own hole: energy against fineness", "a packet of known width turns into a hole", "energy = 3 pi c^4 w^2/(8 G "
        "l); -1", "gives l",
     "the energy's, and twice the width's", "M, once built", "five-dimensional gravity", "the machine", "exact; h14"),
]


def write():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "ELL-HOLES-890.tsv"), "w", encoding="utf-8") as fh:
        fh.write("\t".join(HEAD) + "\n")
        for r in ROADS:
            fh.write("\t".join(("road",) + r) + "\n")
        for n, v, k in ROWS:
            fh.write("\t".join(("number", n, "", "", v, "", "", "", "", k)) + "\n")


def main():
    t0 = time.time()
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            try:
                bad = not f(True)[0]
            except Exception:                                             # a broken copy may break the sum itself
                bad = True
            caught += bad
            print("%-4s %s" % (f.__name__, "caught" if bad else "NOT CAUGHT"))
        print("%d of %d broken copies caught, %.0f s" % (caught, len(CHECKS), time.time() - t0))
        return 0 if caught == len(CHECKS) else 1
    good = True
    for f in CHECKS:
        ok, msg = f()
        good &= bool(ok)
        print("%-4s %s %s" % (f.__name__, "ok  " if ok else "FAIL", msg))
    if "--tsv" in sys.argv:
        write()
    print("%s, %.0f s" % ("all good" if good else "FAILED", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
