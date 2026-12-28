#!/usr/bin/env python3
"""heats_891.py -- item 891: the heat of black hole stars and the extra heat in the oldest light (HEATS-891.md)

Own code; nothing of the record is imported.  h1 to h21; each check has one broken copy that must fail.
exact:     h5 (two rulers for one wave), h9 (slopes), h12 (spin), h16 (books), h20 (law of the unit)
computed:  h1, h2, h3, h4, h6, h7, h8, h10, h11, h13, h14, h15, h17, h21
estimate:  h18, h19; h8 and h10 lean on recalled bounds
READ in the record: 6e-5 dots a cubic megaparsec, 10^44.4 erg/s, the weighed dot (STARS-886); 0.1 to 0.27 more to eat
        (WRAPPED-886); seeds 3e-13 to 3e-11 (STARS-886); holes that end now at most 2e-8; 5e-8 of the dark matter
        (OLDHOLES-887); 0.107 and 2.990 +- 0.070 kinds (853, PRINT-884); the parting: heat over push 13.4,
        the face 2.96e-8; 4.2e-4 m off (TWINS-889); a fluid feeds as time^1.307 (OLDHOLES-887);
        7, 46, 83 times the push's heat (646)
recalled: kinds of particle against warmth; the oldest light's two distortions, under 9e-5 and 1.5e-5; the heat of
        today's hot gas, 1.8e-6; 4e5 to 6e5 suns of holes a cubic megaparsec; first elements spoilt by some 1e-13 GeV
        a unit of disorder; how a bump of one size bends the oldest light's spectrum
Closed here: how a partner or a share is told apart; coupled sides; reading at n; quiet light.
Run: --selftest, --mutants, --tsv (writes the table)
"""

import math
import os
import sys
import time

import numpy as np
from scipy.special import h1vp, hankel1

PI = math.pi
G, C, HB, KB, QE = 6.6743e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
SUN, YR, MPC, GEV = 1.98841e30, 3.15576e7, 3.0856775814913673e22, 1e9 * QE
GKG = GEV / C**2
HC = HB * C / GEV  # GeV m
MPL = math.sqrt(HB * C**5 / G) / GEV
ELL = (0.667e-9, 10.607e-6)
H0, OM = 67.4e3 / MPC, 0.315
T0 = 2.7255
UG = PI**2 / 15 * (KB * T0) ** 4 / (HB * C) ** 3  # the oldest light today, J/m^3
RDM = 0.264 * 3 * H0**2 * C**2 / (8 * PI * G)  # dark matter today, J/m^3
S0 = 2.891e9  # units of disorder in a m^3 today
MOST = 0.107
ROWS = []


def near(a, b, tol):
    return abs(a / b - 1) < tol


def row(what, small, large, unit, sure, h):
    ROWS.append((what, small, large, unit, sure, h))


# --------------------------------------------------------------------------------------------- the clock
KINDS = [
    (200, 106.75),
    (80, 96),
    (30, 86),
    (5, 85),
    (2, 73),
    (0.6, 62),
    (0.25, 40),
    (0.15, 17),
    (0.05, 11.5),
    (0.01, 10.75),
    (1e-3, 10.6),
    (3e-4, 5.5),
    (1e-4, 3.6),
    (3e-5, 3.36),
]  # warmth in GeV, kinds (recalled)


def kinds(t):
    x = [math.log(a) for a, _ in KINDS][::-1]
    return float(np.interp(math.log(t), x, [b for _, b in KINDS][::-1]))


def age_hot(t):
    """seconds after the start at warmth t (GeV), plain gravity"""
    return 0.301 / math.sqrt(kinds(t)) * MPL / t**2 * HB / GEV


def warm_at(sec):
    lo, hi = 1e-4, 1e9
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if age_hot(mid) > sec else (lo, mid)
    return lo


def age_z(z, rad=1.0):
    """seconds after the start at a given redshift, heat and matter and the dark energy together"""
    orad = rad * UG * (1 + 3.044 * 7 / 8 * (4 / 11) ** (4 / 3)) / (3 * H0**2 * C**2 / (8 * PI * G))
    u = np.linspace(math.log(1e-13), -math.log(1 + z), 6000)
    a = np.exp(u)
    return float(np.trapezoid(1 / (H0 * np.sqrt(orad / a**4 + OM / a**3 + 1 - OM - orad)), u))


KIND = 7 / 8 * (4 / 11) ** (4 / 3)  # one kind over the oldest light's energy


def h1(m=False):
    """the clock"""
    r = 1.0 if not m else 30.0
    t = {z: age_z(z, r) for z in (2e6, 5e4, 3.4e3, 1090, 10, 8, 4)}
    row("one kind of extra heat, over the oldest light's energy", KIND, KIND, "1", "exact, warmths recalled", "h1")
    row("spectrum no longer mended after", t[2e6] / 86400, t[2e6] / 86400, "days", "computed", "h1")
    row("oldest light sets out", t[1090] / YR, t[1090] / YR, "years", "computed", "h1")
    row(
        "dots seen, from z 8 to 4",
        (t[4] - t[8]) / YR / 1e6,
        (t[4] - t[8]) / YR / 1e6,
        "million years",
        "computed",
        "h1",
    )
    return (
        55 < t[2e6] / 86400 < 85 and near(t[1090] / YR, 3.72e5, 0.05) and near(KIND, 0.2271, 1e-3),
        "days to z 2e6: %.0f; years to 5e4: %.0f, to equal weights (3400): %.0f, to 1090: %.0f; z 10, 8, 4: %.2f, %.2f, "
        "%.2f billion years; one kind is %.4f of the light"
        % (t[2e6] / 86400, t[5e4] / YR, t[3.4e3] / YR, t[1090] / YR, *(t[z] / YR / 1e9 for z in (10, 8, 4)), KIND),
    )


def h2(m=False):
    """all the light of black hole stars, against the oldest light"""
    n, lum = 6e-5 / MPC**3, 10 ** (44.4 if not m else 47.4) * 1e-7  # per m^3, W
    zs = np.linspace(4, 8, 200)
    ts = np.array([age_z(z) for z in zs])
    e = -float(np.trapezoid(n * lum / (1 + zs), ts))  # J/m^3 today
    share, sky = e / UG, e * C / (4 * PI) * 1e9  # nW/m^2/sr
    zz = 6.0
    y = e * (1 + zz) / (UG * (1 + zz)) / 4  # if every bit went into gas
    peak = 2898.0 / 5000 * (1 + zz)
    row(
        "light of all black hole stars, z 8 to 4, over the oldest light's energy",
        share,
        share,
        "1",
        "computed, READ inputs",
        "h2",
    )
    row("the same as if it were kinds", share / KIND, share / KIND, "kinds", "computed", "h2")
    row("the same in today's near infrared sky", sky, sky, "nW/m2/sr, of some 10", "computed", "h2")
    row("bend of the spectrum if all of it went into gas", y, y, "1", "estimate, at most", "h2")
    return (
        2e-6 < share < 1e-5 and sky < 0.02,
        "%.1e of the oldest light, %.1e kinds; %.1e nW/m2/sr, peak at %.1f um; bend at most %.1e"
        % (share, share / KIND, sky, peak, y),
    )


def h3(m=False):
    """all holes ever: their weight today times a tenth over nine tenths"""
    out = []
    for rho in (4e5, 6e5):
        e = rho * SUN * C**2 / 9 * (1 if not m else 100) / MPC**3 / 3  # mean z some 2
        out.append(e / UG)
    row(
        "light of all holes ever, over the oldest light's energy",
        out[0],
        out[1],
        "1 (low; high)",
        "computed, weight recalled",
        "h3",
    )
    row("the same as if it were kinds", out[0] / KIND, out[1] / KIND, "kinds (low; high)", "computed", "h3")
    return 0.001 < out[0] < 0.004 and out[
        1
    ] / KIND < 0.02, "%.4f to %.4f of the oldest light, %.3f to %.3f kinds' worth" % (*out, *(o / KIND for o in out))


# --------------------------------------------------------------------------------------------- the glow, own solver
def through(dim, kind, l, w, h=0.02):
    """share of a wave that the hill round a hole lets by; face at 1, f = 1 - 1/r (dim 4) or 1 - 1/r^2 (dim 5).
    s, v, h: plain, light, matter on the plane; RW, Z: gravity in four; B: a plain field of the bulk; T, V, S: gravity's
    three sorts in five.  Runge and Kutta outward, matched to free waves"""
    n = dim - 3
    far = 60.0 if dim == 5 else 250.0
    star = (lambda r: r + math.log(r - 1)) if n == 1 else (lambda r: r + 0.5 * math.log((r - 1) / (r + 1)))
    xs, xe = -22.0 / n, star(far)
    num = int((xe - xs) / h) + 1
    h = (xe - xs) / num
    y = np.empty(2 * num + 1)
    y[0] = (xs - 1) * n + (0 if n == 1 else math.log(2.0))

    def slope(u):
        r = 1 + math.exp(u)
        return 1 / r if n == 1 else (r + 1) / (r * r)

    k = 0.5 * h
    for i in range(2 * num):
        a = slope(y[i])
        b = slope(y[i] + k / 2 * a)
        c = slope(y[i] + k / 2 * b)
        d = slope(y[i] + k * c)
        y[i + 1] = y[i] + k / 6 * (a + 2 * b + 2 * c + d)
    r = 1 + np.exp(y)
    f = np.exp(y) * (1 / r if n == 1 else (r + 1) / r**2)
    nu, x = l + 0.5, 1 / r
    if kind == "s":
        v = f * (l * (l + 1) / r**2 + n * r ** (-n - 1.0) / r)
    elif kind == "v":
        v = f * l * (l + 1) / r**2
    elif kind == "h":
        q, fp, nu = np.sqrt(f), n * r ** (-n - 1.0), l - 0.5
        v = (l * q / r) ** 2 - f * l * (fp / (2 * q) / r - q / r**2)
    elif kind == "RW":
        v = f * (l * (l + 1) / r**2 - 3 / r**3)
    elif kind == "Z":
        a = (l - 1) * (l + 2)
        v = f / (r * (a + 3 * x)) ** 2 * (a**3 + 2 * a * a + 3 * a * a * x + 9 * a * x * x + 9 * x**3)
    else:
        nu, x, a = l + 1.0, 1 / r**2, l * (l + 2) - 3
        if kind in "BT":
            v = f / r**2 * (l * (l + 2) + 0.75 + 2.25 * x)
        elif kind == "V":
            v = f / r**2 * (l * (l + 2) + 0.75 - 6.75 * x)
        else:
            q = 1296 * x**3 + 12 * (52 * a - 12) * x**2 - 36 * (12 - a) * a * x + 16 * a**3 + 60 * a * a
            v = f * q / (16 * r * r * (a + 6 * x) ** 2)
    ww = w * w
    p = np.exp(-1j * w * xs)
    d = -1j * w * p
    for i in range(num):
        v0, v1, v2 = v[2 * i] - ww, v[2 * i + 1] - ww, v[2 * i + 2] - ww
        a1, b1 = d, v0 * p
        a2, b2 = d + h / 2 * b1, v1 * (p + h / 2 * a1)
        a3, b3 = d + h / 2 * b2, v1 * (p + h / 2 * a2)
        a4, b4 = d + h * b3, v2 * (p + h * a3)
        p, d = p + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), d + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    z, dz = (w * xe, 1.0) if n == 1 else (w * r[-1], f[-1])
    hh = np.sqrt(PI * z / 2) * hankel1(nu, z)
    hp = (np.sqrt(PI * z / 2) * h1vp(nu, z) + hankel1(nu, z) * math.sqrt(PI / 2) / (2 * np.sqrt(z))) * w * dz
    a = (p * hp - d * hh) / (np.conj(hh) * hp - np.conj(hp) * hh)
    return 1 / np.abs(a) ** 2


SORT = {
    "s": (range(0, 6), lambda l: 2 * l + 1),
    "v": (range(1, 7), lambda l: 2 * l + 1),
    "h": (range(1, 7), lambda l: 2 * l),
    "RW": (range(2, 6), lambda l: 2 * l + 1),
    "Z": (range(2, 6), lambda l: 2 * l + 1),
    "B": (range(0, 6), lambda l: (l + 1) ** 2),
    "T": (range(2, 7), lambda l: 2 * (l - 1) * (l + 3)),
    "V": (range(2, 7), lambda l: 2 * l * (l + 2)),
    "S": (range(2, 7), lambda l: (l + 1) ** 2),
}
GRID = {4: np.linspace(0.01, 1.8, 80), 5: np.linspace(0.02, 3.6, 80)}
_L = {}


def glow(dim, kind, mass=0.0):
    """power of one state (gravity: of its whole sort) in hbar c^2/r^2; mass over the hole's heat: only waves above it"""
    if (dim, kind) not in _L:
        ls, deg = SORT[kind]
        _L[dim, kind] = sum(deg(l) * through(dim, kind, l, GRID[dim]) for l in ls)
    w, t = GRID[dim], (dim - 3) / (4 * PI)
    y = w * _L[dim, kind] / (np.exp(w / t) + (1 if kind == "h" else -1)) / (2 * PI)
    if mass * t > w[0]:
        if mass * t >= w[-1]:
            return 0.0
        ww = np.linspace(mass * t, w[-1], 400)
        return float(np.trapezoid(np.interp(ww, w, y), ww))
    return float(np.trapezoid(y, w))


def waves(dim):
    return glow(4, "RW") + glow(4, "Z") if dim == 4 else glow(5, "T") + glow(5, "V") + glow(5, "S")


SEEN = [("v", 2, 0), ("h", 6, 0), ("h", 4, 5.1e-4), ("h", 4, 0.1057), ("h", 4, 1.777)]
FREE = [
    ("h", 24, 0.005),
    ("h", 12, 0.095),
    ("h", 12, 1.27),
    ("h", 12, 4.18),
    ("h", 12, 172.6),
    ("v", 16, 0),
    ("v", 6, 80.4),
    ("v", 3, 91.2),
    ("s", 1, 125.0),
]
PION = [("s", 3, 0.138)]
_P = {}


def seen(dim, t):
    """all known kinds but gravity's waves, at a hole's heat t (GeV)"""
    key = (dim, round(math.log(t), 1))
    if key not in _P:
        u = math.exp(key[1])
        _P[key] = sum(g * glow(dim, k, m / u) for k, g, m in SEEN + (FREE if u > 0.155 else PION))
    return _P[key]


def h5(m=False):
    """my solver against known numbers"""
    a = [glow(4, k) for k in "svh"] + [waves(4)]
    known = [2.98e-4, 6.74e-5, 1.64e-4, 1.54e-5]
    b = [glow(5, k) / glow(4, k) for k in "svh"]
    ratio = [8.94, 27.1, 14.2]  # print, 2003, recalled
    iso = glow(4, "RW") / glow(4, "Z") * (1 if not m else 1.1)  # two rulers, one answer: exact
    g = waves(5) / glow(5, "s")
    row(
        "gravity's waves out of a small hole of our bulk, over one plain field on our plane",
        g,
        g,
        "1",
        "computed; print .61",
        "h5",
    )
    return (
        all(near(x, y, 0.01) for x, y in zip(a, known))
        and all(near(x, y, 0.02) for x, y in zip(b, ratio))
        and abs(iso - 1) < 1e-4,
        "plain hole %.3e, %.3e, %.3e, waves %.2e (known %s); ours over plain %.2f, %.1f, %.1f (print 8.94, "
        "27.1, 14.2); the two rulers of gravity's waves agree to %.0e; ours %.2e, %.2f of a plain field"
        % (*a, known, *b, abs(iso - 1), waves(5), g),
    )


def heat(kg, ell):
    """a hole's radius (m) and heat (GeV); ell None: plain gravity"""
    if ell is None:
        r = 2 * G * kg / C**2
        return r, HC / (4 * PI * r)
    r = math.sqrt(8 * G * ell * kg / (3 * PI)) / C
    return r, HC / (2 * PI * r)


def life(kg, ell, m=False):
    """seconds a hole lasts, alone, and the mean share of gravity's waves and of three hands on our plane (six states)"""
    dim = 5 if ell else 4
    mm = np.geomspace(kg * 1e-9, kg, 160)
    p, dt = [], []
    for x in mm:
        r, t = heat(x, ell)
        s, w, h = seen(dim, t), waves(dim), 6 * glow(dim, "h")
        p.append((w / (s + w), (w + h) / (s + w + h)))
        dt.append(C**2 * r * r / (HB * C**2 * (s + w)) * (1 if not m else 1e3))
    q = np.array(p)
    return float(np.trapezoid(dt, mm)), [float(np.trapezoid(q[:, i], mm)) / kg for i in (0, 1)]


def ends_at(sec, ell, m=False):
    lo, hi = 1e-12, 1e13
    for _ in range(45):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if life(mid, ell, m)[0] < sec else (lo, mid)
    return lo


WHEN = {
    "0.05 s": 0.05,
    "one second": 1.0,
    "three minutes": 180.0,
    "a thousand seconds": 1e3,
    "two months": 5.9e6,
    "the oldest light": 1.17e13,
    "today": 4.35e17,
}
_E = {}


def ending():
    if not _E:
        for k, s in WHEN.items():
            _E[k] = [ends_at(s, e) for e in (*ELL, None)]
    return _E


def h6(m=False):
    """which hole ends when"""
    e = ending() if not m else {k: [ends_at(s, x, True) for x in (*ELL, None)] for k, s in list(WHEN.items())[:2]}
    for k, v in e.items():
        row(
            "weight of a hole that ends at: " + k,
            v[0] * 1e3,
            v[1] * 1e3,
            "g (plain %.1e)" % (v[2] * 1e3),
            "computed",
            "h6",
        )
    a = e["one second"]
    return near(a[0], 10.6, 0.12) and near(a[1], 0.081, 0.15) and near(a[2], 1.3e6, 0.15), "; ".join(
        "%s: %.1e; %.1e g (plain %.1e)" % (k, *(x * 1e3 for x in v)) for k, v in e.items()
    ) + " (887 has 10.6; 0.08 kg at one second)"


def extra(dark, x, g):
    """kinds of extra heat, if a share x of the sky ends as holes and a share dark of their glow stays dark"""
    return 43 / 7 * (10.75 / g) ** (1 / 3) * dark * x / (1 - dark * x)


def h7(m=False):
    """how many kinds the end of small holes gives, and how much of the sky they may have been"""
    e = ending()
    out = {}
    for i, ell in enumerate((*ELL, None)):
        s = life(e["0.05 s"][i], ell)[1]
        s = [a * (10 if m else 1) for a in s]
        late = [extra(a, 1, 10.75) for a in s]
        early = [extra(a, 1, 106.75) for a in life(1e-3 if ell else 1e3, ell)[1]]
        need = [MOST / 43 * 7 / (s[1] * (1 + MOST / 43 * 7)), 0.04 / 43 * 7 / (s[1] * (1 + 0.04 / 43 * 7))]
        out[i] = (s, early, late, need)
    a, b, p = out[0], out[1], out[2]
    row(
        "share of a small hole's glow in gravity's waves",
        a[0][0],
        b[0][0],
        "1 (plain %.1e)" % p[0][0],
        "computed",
        "h7",
    )
    row("the same with three hands held at our plane", a[0][1], b[0][1], "1 (plain %.3f)" % p[0][1], "computed", "h7")
    row(
        "extra heat if such holes were the whole sky when they ended: waves alone, early to late",
        "%.3f to %.3f" % (a[1][0], a[2][0]),
        "%.3f to %.3f" % (b[1][0], b[2][0]),
        "kinds (plain %.4f to %.4f)" % (p[1][0], p[2][0]),
        "computed",
        "h7",
    )
    row(
        "the same with three hands",
        "%.2f to %.2f" % (a[1][1], a[2][1]),
        "%.2f to %.2f" % (b[1][1], b[2][1]),
        "kinds (plain %.2f to %.2f)" % (p[1][1], p[2][1]),
        "computed",
        "h7",
    )
    row(
        "share of the sky that gives 0.107; 0.04 kinds, ended at 0.05 s, three hands",
        "%.2f; %.2f" % tuple(a[3]),
        "%.2f; %.2f" % tuple(b[3]),
        "1",
        "computed",
        "h7",
    )
    # dark heat made after the first elements: how much seen light comes with it
    with_it = 0.04 * KIND / a[0][1]
    row(
        "seen light that comes with 0.04 kinds of dark heat, over the oldest light",
        with_it,
        0.04 * KIND / b[0][1],
        "1",
        "computed",
        "h7",
    )
    early = [extra_share(i, 106.75) for i in (0, 1)]
    row(
        "share of the sky that gives 0.04 kinds, ended while all kinds are about",
        early[0],
        early[1],
        "1",
        "computed",
        "h7",
    )
    return (
        0.004 < a[0][0] < 0.008 and near(a[1][0], 0.0166, 0.15) and a[2][0] < 0.06 and 0.1 < a[3][1] < 0.2,
        "waves %.4f; %.4f (plain %.5f), with hands %.3f; %.3f (plain %.3f); kinds if all: waves %.3f to %.3f; %.3f to "
        "%.3f (plain %.4f to %.4f), with hands %.2f to %.2f; %.2f to %.2f (plain %.2f to %.2f); for 0.107, 0.04: %.2f, "
        "%.2f; %.2f, %.2f; seen light with 0.04 dark kinds: %.2f; 0.04 kinds early ask %.2f; %.2f"
        % (
            a[0][0],
            b[0][0],
            p[0][0],
            a[0][1],
            b[0][1],
            p[0][1],
            a[1][0],
            a[2][0],
            b[1][0],
            b[2][0],
            p[1][0],
            p[2][0],
            a[1][1],
            a[2][1],
            b[1][1],
            b[2][1],
            p[1][1],
            p[2][1],
            *a[3],
            *b[3],
            with_it,
            *early,
        ),
    )


SEED = ((3e-13, 1e3 * SUN), (3e-11, 1e4 * SUN))  # READ, STARS-886 s10
NOW = (2e-8, 5e-8)  # READ, OLDHOLES-887 p17
DM = RDM / S0 / GEV  # GeV of dark matter for each unit of disorder


def as_dark(x, sec):
    """a share x of the sky at a time, told as the share of today's dark matter it would be had it lasted"""
    return x * 0.75 * warm_at(sec) / DM


def h8(m=False):
    """one straight spread, weight in each step of size ~ M^-p, p = 1/2 as one birth at an even share gives"""
    e, p = ending(), 0.5 if not m else 0.1
    out = []
    for i in (0, 1):
        now, light = e["today"][i], e["0.05 s"][i]
        over, steep, warm = [], [], []
        for f, ms in SEED:
            over.append(f * (ms / now) ** p / NOW[i])
            q = math.log(NOW[i] / f) / math.log(ms / now)  # the steepest line that passes today's bound
            steep.append(q)
            warm.append(
                extra(life(light, ELL[i])[1][1], min(NOW[i] * (now / light) ** q / as_dark(1, 0.05), 1), 10.75)
            )
        knee, bent = 0.2 * C**2 * ELL[i] / G, []  # below it our bulk's own slope, no meal
        for f, ms in SEED:
            bent.append(f * (ms / knee) ** p * (knee / now) ** (0.125 if not m else 0.01) / NOW[i])
        out.append((over, steep, warm, bent))
    a, b = out
    row(
        "a straight spread (p 1/2) through the seeds: too many holes ending now, by",
        "%.0e to %.0e" % tuple(a[0]),
        "%.0e to %.0e" % tuple(b[0]),
        "times",
        "computed on READ bounds",
        "h8",
    )
    row(
        "the same with our bulk's own slope under l, no meal (a meal makes it worse)",
        "%.0e to %.0e" % tuple(a[3]),
        "%.0e to %.0e" % tuple(b[3]),
        "times",
        "computed on READ bounds",
        "h8",
    )
    row(
        "steepest straight spread allowed, p",
        "%.2f; %.2f" % tuple(a[1]),
        "%.2f; %.2f" % tuple(b[1]),
        "1 (3e-13; 3e-11)",
        "computed",
        "h8",
    )
    row("extra heat it gives", max(a[2]), max(b[2]), "kinds, at most", "computed", "h8")
    return (
        min(a[0] + b[0]) > 1e4 and min(a[3] + b[3]) > 100 and max(a[2] + b[2]) < 1e-9,
        "too many now by %.0e to %.0e; %.0e to %.0e, with our own slope %.0e to %.0e; %.0e to %.0e; "
        "steepest %.2f, %.2f; %.2f, %.2f; then heat of %.0e; %.0e kinds at most"
        % (*a[0], *b[0], *a[3], *b[3], *a[1], *b[1], max(a[2]), max(b[2])),
    )


def h9(m=False):
    """the slope that an even share gives: plain, and for holes of our bulk without and with their meal"""
    s = 32 * math.sqrt(3) / 27 * 2 / PI  # weight ~ time^s, a fluid's meal
    t = np.geomspace(1e-8, 1e-4, 200)  # time over l/c, plane far over its push
    size = t**0.25  # growth goes as energy
    m0 = 1 / t * t**3  # what lies in light's reach
    num = 1 / t * size**3 / m0  # holes for each step, a fixed bit of sky
    p_no = -np.polyfit(np.log(m0), np.log(num * m0), 1)[0]
    mf = m0 * t ** (-s)
    p_me = -np.polyfit(np.log(mf), np.log(num * mf), 1)[0]
    size, m0 = t ** (0.5 if not m else 0.25), t  # plain: energy ~ 1/t^2
    num = t**-2.0 * size**3 / m0
    p_pl = -np.polyfit(np.log(m0), np.log(num * m0), 1)[0]
    row(
        "weight in each step of size goes as M^-p for an even share: plain | ours, no meal | ours, full meal",
        "%.3f | %.3f | %.2f" % (p_pl, p_no, p_me),
        "same",
        "p",
        "exact law",
        "h9",
    )
    return near(p_pl, 0.5, 1e-6) and near(p_no, 0.125, 1e-6) and near(
        p_me, (0.25 + s) / (2 - s), 1e-6
    ), "p = %.4f plain, %.4f under l without a meal, %.3f with a full one (s = %.3f)" % (p_pl, p_no, p_me, s)


def h10(m=False):
    """the spread that does both: a hump of light ones that ends sharply, and next to nothing between"""
    e, out = ending(), []
    first = 1e-13 / DM * (1 if not m else 1e14)  # first elements, recalled, rough
    for i in (0, 1):
        hump = as_dark(extra_share(i), 0.05)
        drop = math.log(hump / first) / math.log(e["a thousand seconds"][i] / e["0.05 s"][i])
        drop2 = math.log(hump / NOW[i]) / math.log(e["today"][i] / e["0.05 s"][i])
        early = ends_at(1e-11, ELL[i])
        hump3 = extra_share(i, 106.75) * 0.75 * 150 / DM
        drop3 = math.log(hump3 / first) / math.log(e["a thousand seconds"][i] / early)
        join = [math.log(hump / f) / math.log(ms / e["0.05 s"][i]) for f, ms in SEED]
        out.append((hump, drop, drop2, early, drop3, join))
    a, b = out
    row("the hump that gives 0.04 kinds, had it lasted, over the dark matter", a[0], b[0], "times", "computed", "h10")
    row(
        "how steeply it must fall to spare the first elements, p, ended at 0.05 s; at 1e-11 s",
        "%.1f; %.1f" % (a[1], a[4]),
        "%.1f; %.1f" % (b[1], b[4]),
        "p",
        "estimate, bound recalled",
        "h10",
    )
    row(
        "a straight line from that hump to the seeds would have p",
        "%.2f; %.2f" % tuple(a[5]),
        "%.2f; %.2f" % tuple(b[5]),
        "p (3e-13; 3e-11)",
        "computed",
        "h10",
    )
    row("weight of a hole that ends at 1e-11 s", a[3] * 1e3, b[3] * 1e3, "g", "computed", "h10")
    return (
        a[0] > 1e5 and 2 < a[1] < 8 and 1 < a[4] < 4,
        "hump %.0e; %.0e times the dark matter, over the seeds %.0e; fall p %.1f; %.1f (today %.1f; %.1f); ended at "
        "1e-11 s: %.1e; %.1e g, p %.1f; %.1f; joining line p %.2f, %.2f; %.2f, %.2f"
        % (a[0], b[0], a[0] / 3e-11, a[1], b[1], a[2], b[2], a[3] * 1e3, b[3] * 1e3, a[4], b[4], *a[5], *b[5]),
    )


def extra_share(i, g=10.75):
    d = life(ending()["0.05 s"][i], ELL[i])[1][1]
    k = 0.04 * 7 / 43 * (g / 10.75) ** (1 / 3)
    return min(k / (d * (1 + k)), 1.0)


def reach(x):
    """what lies in light's reach at energy x (over twice the push), in c^2 l/G"""
    return 0.25 * x**-0.5 * (1 + x) ** -1.5


def h11(m=False):
    """the heaviest hole that can have both planes in it by falling in: born before the parting"""
    x, s = 13.4 / 2, 32 * math.sqrt(3) / 27
    k = reach(x) * (math.sqrt(x) + math.sqrt(1 + x)) ** (4 / PI * s) * (1 if not m else 1e14)  # all of it, full meal
    kg = [k * C**2 * e / G for e in ELL]
    short = [1e3 * SUN / v for v in kg]
    need = 1e3 * SUN * G / (C**2 * k)
    wide = [math.sqrt(8 * k / (3 * PI))] * 2
    row(
        "heaviest hole that both planes can be in, by a fall before they part",
        kg[0] * 1e3,
        kg[1] * 1e3,
        "g",
        "estimate, at most",
        "h11",
    )
    row("the same in suns", kg[0] / SUN, kg[1] / SUN, "suns", "estimate, at most", "h11")
    row("a seed of 1e3 suns is heavier by", short[0], short[1], "times", "estimate", "h11")
    row("depth of the bulk that a shared seed of 1e3 suns would ask", need, need, "m, at least", "estimate", "h11")
    return (
        min(short) > 1e10 and need > 1e6,
        "%.3f c2 l/G: %.1e; %.1e g, %.1e; %.1e suns, %.2f l wide; seeds are %.0e; %.0e times "
        "heavier; l over %.1e m" % (k, *(v * 1e3 for v in kg), *(v / SUN for v in kg), wide[0], *short, need),
    )


def ring(a):
    """innermost ring round a turning hole: energy and turn that a gram brings (Einstein's law, exact)"""
    z1 = 1 + (1 - a * a) ** (1 / 3) * ((1 + a) ** (1 / 3) + (1 - a) ** (1 / 3))
    z2 = math.sqrt(3 * a * a + z1 * z1)
    r = 3 + z2 - math.sqrt((3 - z1) * (3 + z1 + 2 * z2))
    d = math.sqrt(1 - 3 / r + 2 * a / r**1.5)
    return (1 - 2 / r + a / r**1.5) / d, math.sqrt(r) * (1 - 2 * a / r**1.5 + a * a / r**2) / d


def drawn(a, part):
    """energy that lines on our side can draw for each gram eaten over there, the hole's spin kept; part: the lines' turn
    over the hole's (1 loses nothing, 1/2 gives most power)"""
    e, l = ring(a)
    return (l - 2 * a * e) / (2 * (1 + math.sqrt(1 - a * a)) / (a * part) - 2 * a)


def h12(m=False):
    """spin: the one road by which a big hole gives back here what it ate there"""
    aa = np.linspace(0.01, 0.9999, 4000)
    best = max((drawn(a, 0.5 if not m else 0.05), a) for a in aa)
    roof = max((drawn(a, 1.0), a) for a in aa)
    free = 1 - math.sqrt(0.5)
    # step a hole forward: fed there, drawn here, and see that nothing is made
    a, mass, turn, inn, out = 0.7, 1.0, 0.7, 0.0, 0.0
    for _ in range(2000):
        a = turn / mass**2
        e, l = ring(a)
        dm = 1e-3 * mass
        dj = l * dm * mass
        ev = drawn(a, 0.5) * dm
        turn += dj - ev * 2 * (2 * mass * (1 + math.sqrt(1 - a * a))) / a
        mass += e * dm - ev
        inn, out = inn + dm, out + ev
        inn_e = inn
    row(
        "a gram eaten there gives here along lines, at most power; at no loss",
        "%.2f; %.2f" % (best[0], roof[0]),
        "same",
        "of its rest energy",
        "exact, Einstein's law",
        "h12",
    )
    row("most of a hole's weight that is spin", free, free, "1", "exact", "h12")
    return (
        near(best[0], 0.1586, 0.01) and near(roof[0], 0.417, 0.01) and near(a, 0.7, 1e-2) and out < inn_e,
        "%.3f at a spin of %.2f; no loss %.3f at %.2f; spin at most %.3f of the weight; over %.1f e-folds: spin %.3f, "
        "drawn %.3f of what was fed" % (*best, *roof, free, math.log(mass), a, out / inn),
    )


def h13(m=False):
    """how much brighter a shared hole can be here than one of ours alone"""
    eat = (0.1, 0.27) if not m else (10.0, 27.0)
    limit = [1 + s for s in eat]
    lines = [1 + drawn(0.7, 0.5) * s / 0.1 for s in eat]
    roof = 1 + 0.417 * eat[1] / 0.1
    look = [1 / (1 + s) for s in eat]
    asked = (50, 299)
    row(
        "a shared hole's limit, over one of ours alone",
        limit[0],
        limit[1],
        "times (0.1; 0.27 more food)",
        "computed",
        "h13",
    )
    row(
        "the same by lines too: most power; roof",
        "%.2f to %.2f" % tuple(lines),
        "%.1f" % roof,
        "times",
        "computed",
        "h13",
    )
    row("light for each gram it gains, over the usual", look[0], look[1], "times", "exact, given the food", "h13")
    row("asked by the light rulers", asked[0], asked[1], "times the limit", "READ, STARS-886", "h13")
    return (
        roof < 3 and look[1] < 0.8 and asked[0] / roof > 20,
        "limit %.2f to %.2f; lines %.2f to %.2f, roof %.1f; light a gram "
        "%.2f to %.2f; asked %d to %d, short by %.0f and more"
        % (*limit, *lines, roof, *look, *asked, asked[0] / roof),
    )


KAP = 0.034  # m^2/kg


def h14(m=False):
    """the one weighed dot: does its light account for its weight?"""
    mass = 10**7.7 * SUN
    lum = [s * 4 * PI * G * mass * C / KAP * (1 if not m else 100) for s in (0.01, 0.02)]
    age = age_z(7.04)
    made = [9 * v * age / C**2 / mass for v in lum]
    row(
        "weighed dot: weight its glow of today would have built since the start",
        made[0],
        made[1],
        "of its weight (low; high glow)",
        "computed, READ inputs",
        "h14",
    )
    return 0.1 < made[0] < made[
        1
    ] < 0.5, "%.1e to %.1e W; in %.2f billion years it builds %.2f to %.2f of its weight" % (
        *lum,
        age / YR / 1e9,
        *made,
    )


def h15(m=False):
    """own heat of a big hole; and small shared holes that end: half of both meals comes out on each side"""
    kg = 1e4 * SUN
    p = HB * C**6 / (15360 * PI * G**2 * kg**2) * (1 if not m else 1e60)
    lim = 4 * PI * G * kg * C / KAP
    ours, theirs, birth = 3.0, 3 * 0.44**4, 1.0
    back = (ours + theirs + birth) / 2
    row("own glow of a hole of 1e4 suns over its limit", p / lim, p / lim, "1", "computed", "h15")
    row(
        "c(n) 0.44 as warm: a shared hole of weight 1 that eats 3 here gives back here",
        back,
        back,
        "of weight at birth",
        "exact in the mean, meals taken",
        "h15",
    )
    return p / lim < 1e-60 and back < ours + birth and near(
        (3 + 3 + 1) / 2, 3.5, 1e-9
    ), "%.0e W, %.0e of its limit; small ones: eats %.1f here, %.2f there, gives back %.2f on each side" % (
        p,
        p / lim,
        ours,
        theirs,
        back,
    )


def h16(m=False):
    """our own chain: what goes in, what comes out"""
    glow_each = math.sqrt(2) / 6  # READ, exact: CHECK-886, 1
    come = 1 + 2 * glow_each * (1 if not m else 0)  # E at the opening, the stream's own share
    out_n, out_us = 1 + glow_each, glow_each
    row(
        "our own hole: put in | out at n | out here",
        "%.3f | %.3f | %.3f" % (come, out_n, out_us),
        "same",
        "E",
        "exact books",
        "h16",
    )
    return near(
        come, out_n + out_us, 1e-12
    ), "in %.4f E; out %.4f at n and %.4f here; n put in nothing and gets %.3f E; we are poorer by the same" % (
        come,
        out_n,
        out_us,
        out_n,
    )


def h17(m=False):
    """fed at the limit on both sides: how much sooner it grows heavy"""
    fold = KAP * C / (4 * PI * G) / 9 / YR / 1e6  # million years, a tenth comes out
    n = math.log(5e7 / 1e2)
    alone, both = n * fold, n * fold / (2 if not m else 1)
    row(
        "100 to 5e7 suns at the limit: ours alone | fed on both sides alike",
        "%.0f | %.0f" % (alone, both),
        "same",
        "million years",
        "computed",
        "h17",
    )
    return near(fold, 42.8, 0.02) and near(
        alone / both, 2, 1e-9
    ), "one e-fold %.0f million years; to 5e7 suns %.0f alone, %.0f if both sides feed it as hard as light allows" % (
        fold,
        alone,
        both,
    )


def h18(m=False):
    """seeds born of plain bumps: what the bumps themselves leave in the oldest light"""
    orad = UG * (1 + 3.044 * KIND) / (3 * H0**2 * C**2 / (8 * PI * G))
    out = {}
    for suns in (1e3, 1e4, 1e5):
        hor = suns * SUN / (0.2 * 0.85)  # a fifth falls in; fewer kinds later
        k = math.sqrt(C**2 / (2 * G) * H0 * math.sqrt(orad) / C / hor) * MPC  # a Mpc
        out[suns] = (k, 2.2 * 0.01 * (math.exp(-k / 5400) - math.exp(-((k / 31.6) ** 2))) * (1 if not m else 1e-6))
    born = [5 * G * v / C**3 for _, v in SEED]  # a fifth of light's reach, c^3 t/G
    part = [f * DM / (0.75 * warm_at(t)) for (f, _), t in zip(SEED, born)]
    row("seeds of 1e3; 1e4 suns are born at", born[0], born[1], "s after the start (1e3; 1e4 suns)", "computed", "h18")
    row("their share of the sky then", part[0], part[1], "1 (1e3; 1e4 suns)", "computed", "h18")
    hum = 1.6e-5 * 0.01**2 / 5.6e-6
    row(
        "bend of the spectrum by bumps that make seeds of 1e3; 1e4 suns",
        out[1e3][1],
        out[1e4][1],
        "1 (limit 9e-5)",
        "estimate, law recalled",
        "h18",
    )
    row("extra heat in the hum of such bumps", hum, hum, "kinds", "estimate, recalled", "h18")
    return out[1e4][1] > 9e-5 > out[1e3][1] and hum < 1e-3, "; ".join(
        "%.0e suns: k %.1e a Mpc, bend %.0e" % (s, *v) for s, v in out.items()
    ) + "; hum %.0e kinds; born at %.3f, %.2f s with %.0e, %.0e of the sky" % (hum, *born, *part)


def h19(m=False):
    """can the light ones simply fall in?  heat asked, in the push's own heat (646 allows 7, 46 or 83)"""
    out = []
    for i, e in enumerate(ELL):
        want = ending()["one second"][i] * G / (C**2 * e) / 0.2
        lo, hi = 1e-3, 1e30
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if reach(mid) > want else (lo, mid)
        out.append((2 * lo) ** 0.25 * (1 if not m else 0.01))
    row(
        "heat asked for a fall into holes that end in the first second, no meal",
        out[0],
        out[1],
        "times the push's heat (allowed 83)",
        "estimate",
        "h19",
    )
    return min(out) > 83, "%.0f; %.0f times the push's own heat, without a meal; more with one" % tuple(out)


def h20(m=False):
    """c(n)'s warmth; how heavy a hole must be to reach the face behind which c(n) lies; what it drinks there"""
    twin = 43 / 7 * (10.75 / 106.75) ** (1 / 3)
    slow = [twin / MOST + 1, twin / 0.04 + 1]
    deep = (2.96e-8, 4.2e-4)  # READ, TWINS-889, 0.107 kinds
    suns = [e * math.exp(d / e) * C**2 / (2 * G) / SUN for d, e in zip(deep, ELL)]
    then = [v / 8.04 for v in suns]  # the face lay ln(8.04) l nearer at z 7
    kg = 10**7.7 * SUN
    rs = 2 * G * kg / C**2
    drink = 27 / 4 * PI * rs * rs * MOST * KIND * UG * 8.04**4 * C * (1 if not m else 1e20)
    lum = 0.015 * 4 * PI * G * kg * C / KAP
    row("extra heat of a c(n) as warm as we are, one gravity", twin, twin, "kinds", "exact, kinds recalled", "h20")
    row(
        "speed factor of the parting that leaves 0.107; 0.04 kinds",
        slow[0],
        slow[1],
        "1 (0.107; 0.04)",
        "exact law, READ",
        "h20",
    )
    row(
        "holes that reach down to the common start's face today, from",
        suns[0],
        suns[1],
        "suns (good to some 3 times)",
        "estimate",
        "h20",
    )
    row("the same at z 7", then[0], then[1], "suns (good to some 3 times)", "estimate", "h20")
    row("dark heat such a hole drinks at z 7, over its glow", drink / lum, drink / lum, "1", "estimate", "h20")
    return (
        near(twin, 2.86, 0.01) and suns[0] < 10** 7.7 < suns[1] and drink / lum < 1e-12,
        "%.2f kinds; speed factor %.0f, %.0f; from %.0e; %.0e suns today, %.0e; %.0e at z 7; it drinks %.0e of its glow"
        % (twin, *slow, *suns, *then, drink / lum),
    )


def h4(m=False):
    """old holes under l as all the dark matter: what they put into the oldest light's spectrum before it set out"""
    out = []
    for foot, i in ((6.1e12, 0), (4.8e10, 1)):  # kg, READ, OLDHOLES-887
        last = life(foot, ELL[i])[0]
        zs = np.geomspace(2e6, 1090, 60)
        ts = np.array([age_z(z) for z in zs])
        e = RDM * (1 + zs) ** 3 / (UG * (1 + zs) ** 4) / (2 * last)  # life goes as weight squared
        out.append(float(np.trapezoid(e, ts)) * (1 if not m else 1e9))
    # and the seeds, shining at their limit all that time
    seed = 3e-11 * float(np.trapezoid(RDM / (UG * (1 + zs)) * 4 * PI * G / (KAP * C), ts))
    row(
        "old holes as all the dark matter (window's foot): heat put into the spectrum",
        out[0],
        out[1],
        "of the oldest light",
        "computed, READ foot",
        "h4",
    )
    row(
        "seeds, at their limit from two months to 370,000 years",
        seed,
        seed,
        "of the oldest light",
        "computed, at most",
        "h4",
    )
    return max(out) < 1e-9 and seed < 1e-12, "%.0e; %.0e of the oldest light's energy; seeds at their limit %.0e" % (
        *out,
        seed,
    )


def h21(m=False):
    """what one dot gives off in its whole life, against the weight that the light rulers give its hole"""
    lum = 10**44.4 * 1e-7
    off = [lum * y * 1e6 * YR / C**2 / SUN * (1 if not m else 1e-3) for y in (20, 46)]  # suns of pure energy
    grow = 9 * lum / C**2 / SUN * YR  # suns a year, a tenth comes out
    last = [w / grow / 1e6 for w in (1e4, 1e5)]
    spin = 0.293 * 1e5
    row(
        "given off by one dot in 20; 46 million years",
        off[0],
        off[1],
        "suns of pure energy (20; 46)",
        "computed, READ inputs",
        "h21",
    )
    row(
        "a hole of 1e4; 1e5 suns doubles at that glow in",
        last[0],
        last[1],
        "million years (1e4; 1e5 suns)",
        "computed",
        "h21",
    )
    row(
        "all the spin a hole of 1e5 suns can hold, over what is given off",
        spin / off[0],
        spin / off[1],
        "1 (20; 46)",
        "computed",
        "h21",
    )
    return (
        off[0] > 5e4 and last[1] < 5 and spin < off[0],
        "%.1e to %.1e suns; food %.0e to %.0e suns; doubles in %.2f; %.1f million "
        "years; its spin would pay for %.2f to %.2f of it"
        % (*off, 10 * off[0], 10 * off[1], *last, spin / off[1], spin / off[0]),
    )


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21]


def main():
    t0, good = time.time(), 0
    broken = "--mutants" in sys.argv
    for f in CHECKS:
        ok, words = f(broken)
        if broken:
            good += not ok
            print("%-4s %s" % (f.__name__, "caught" if not ok else "MISSED"))
        else:
            good += bool(ok)
            print("%-4s %-4s %s: %s" % (f.__name__, "ok" if ok else "FAIL", f.__doc__.split("\n")[0], words))
    print("%d of %d %s, %.0f s" % (good, len(CHECKS), "broken copies caught" if broken else "pass", time.time() - t0))
    if "--tsv" in sys.argv and not broken:

        def tell(v):
            return v if isinstance(v, str) else "%.3g" % v

        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "HEATS-891.tsv"), "w") as fh:
            fh.write("what\tsmallest l\tlargest l\tunit\thow sure\tcheck\n")
            for a in ROWS:
                fh.write("\t".join((a[0], tell(a[1]), tell(a[2]), *a[3:])) + "\n")
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main())
