#!/usr/bin/env python3
"""check_778.py -- the second reader's own sums on FIELD-ELL-778.md (the strongest field our plane can bear, and l).

Own code from the laws. The wall: one field u with 2V = cos^2 u, so u = gd(y), push 2, the heavy field's mass 1; light's
strength eps with Int eps dy = 1; 676's eps = cos^2(u)/2. M: fourth root of the push, TeV. b: field over the root of
the push. READ (opened by number): 2311.02725, 2604.07300, 2612.09099, 2203.17111, 2605.18212; the record's l, weights,
702's shares. Recalled: a proton's photon flux and form factors; PVLAS's sign rule. Assumed: 68 in 100 of a bell curve
for HUST's limit; 0.9 of the protons survive; a width of 1 in 100 for the heavy field's threshold.

  K1  waves on 676's wall in a magnet, solved in depth: one swing is slowed to 1/root(1 + b^2), exactly and at every
      colour up to (1 + b^2)/b heavy masses; its partner not at all; the law with E.B is not this wall's
  K2  the ceiling on phi: safe for strengths that follow the field's value, broken by those that follow its slope
  K3  the known charges' share of light's strength is stiff: phi may reach 1.2 with them
  K4  the pole's weight at each item's push: 671's, 684's; both ends of l; what one hole takes in by itself
  K5  the published numbers, turned into M and l by own sums
  K6  the law fails over the heavy field's mass: the wall's whole answer to two photons, today's limit and FCC-hh
  K7  gravity: 68 against 95 in 100, and what "2.04 times sharper" really decides
  K8  who can clash with whom: only two upper limits; a sighting under the top's M
  K9  675's floor beside 702's ceiling, when the ceiling goes with the strength
  K10 PVLAS has a sign, and the wall's is the other one

  python3 check_778.py --selftest | --mutants
"""
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq

MUT = {}
G, C, HB, MU0, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.25663706212e-6, 1.602176634e-19
TOP, FOOT, TOP671 = 10.607e-6, 0.667e-9, 6.124e-6                # m
FB = 0.3893794e6                                                  # 1/TeV^2 in fb
MW, YMAX = 0.0804, 3.5e-4


def m_of(l, part=1.0):
    """the fourth root of the push 3 c^4/(4 pi G l^2) x part, in TeV"""
    return (part * 3 * C ** 4 / (4 * math.pi * G * l * l) * (HB * C) ** 3) ** 0.25 / (1e12 * EV)


def l_of(m):
    return TOP * (m_of(TOP) / m) ** 2


# ------------------------------------------------------------------ K1
def pace(b, k, n=1201, box=9.0):
    """lines along x, light along z with momentum k (heavy mass 1), magnetic side along the lines.  Light's wave a(y)
    and the shake v(y) of the wall: -(eps a')' - k B eps' v = s eps a, -v'' + W v - k B eps' a = s v, s = w^2 - k^2"""
    y = np.linspace(-box, box, n)
    h = y[1] - y[0]
    mu, B = math.sqrt(1 + b * b), b * math.sqrt(2)               # push 2
    cs, sn = 1 / np.cosh(mu * y), np.tanh(mu * y)
    eps, d = cs ** 2 / 2, -cs * sn                                # eps and d eps/du at the squeezed wall
    W = -(1 + b * b) * (cs ** 2 - sn ** 2)                        # V'' + eps'' B^2/2
    half = (eps[1:] + eps[:-1]) / 2
    K = np.zeros((2 * n, 2 * n))
    i = np.arange(n - 1)
    for p, q, s in ((i, i, 1), (i + 1, i + 1, 1), (i, i + 1, -1), (i + 1, i, -1)):
        np.add.at(K, (p, q), s * half / h ** 2)
        np.add.at(K, (p + n, q + n), s / h ** 2)
    j = np.arange(n)
    K[j + n, j + n] += W
    if not MUT.get("K1"):
        K[j, j + n] -= k * B * d
        K[j + n, j] -= k * B * d
    root = np.concatenate([1 / np.sqrt(eps), np.ones(n)])
    s = eigh(K * np.outer(root, root), eigvals_only=True, subset_by_index=[0, 0])[0]
    return math.sqrt(1 + s / k ** 2)


def k1():
    """a = cosh(q y), v = sech(m y) sinh(q y)/root 2 up to sign, m = root(1 + b^2), q = k b/m, solves both equations
    with s = -k^2 b^2/(1 + b^2) at every k: pace 1/root(1 + b^2) exactly, held as long as q < m, k < (1 + b^2)/b"""
    y, h = np.linspace(-4, 4, 41), 1e-3
    worst = 0.0
    for b, k in ((0.26, 0.5), (0.97, 1.7), (3.0, 2.0)):
        m, q = math.sqrt(1 + b * b), k * b / math.sqrt(1 + b * b)
        a = lambda z: np.cosh(q * z)
        v = lambda z: np.sinh(q * z) / np.cosh(m * z) / math.sqrt(2)
        eps = lambda z: np.cosh(m * z) ** -2.0 / 2
        two = lambda f, z: (f(z + h) - 2 * f(z) + f(z - h)) / h ** 2
        mix = k * b * math.sqrt(2) * np.tanh(m * y) / np.cosh(m * y)
        s = -(k * b) ** 2 / (1 + b * b)
        flow = (eps(y + h / 2) * (a(y + h) - a(y)) - eps(y - h / 2) * (a(y) - a(y - h))) / h ** 2
        one = -flow - mix * v(y) - s * eps(y) * a(y)
        w = -(1 + b * b) * (2 / np.cosh(m * y) ** 2 - 1)
        twice = -two(v, y) + w * v(y) - mix * a(y) - s * v(y)
        worst = max(worst, abs(one).max(), abs(twice).max())
    law = 1 / math.sqrt(1 + 0.97 ** 2)
    held, loose = pace(0.97, 1.0, 801), pace(0.97, 6.0, 801)
    edge = math.sqrt(1 + (1 + 0.97 ** 2 - 2 * 6 * 0.97) / 36)     # past the limit: the bulk's own lowest wave
    # the other swing: F^2 isn't touched at first order, so the wall isn't shaken and light keeps its pace.
    # The two laws at second order in the wave, E = (e, 0, 0), B = (b, m, 0): push 1, by differences

    def second(law_, b, d=1e-3):
        f = lambda e, m: law_(2 * (b * b + m * m - e * e), -4 * e * b)
        ee, mm = [(f(*[d * z for z in v]) - 2 * f(0, 0) + f(*[-d * z for z in v])) / d ** 2 for v in ((1, 0), (0, 1))]
        return math.sqrt(-mm / ee)
    other = [second(x, 0.97) for x in (lambda p, q: 1 - math.sqrt(1 + p / 2),
                                       lambda p, q: 1 - math.sqrt(1 + p / 2 - q * q / 16))]
    ok = worst < 1e-3 and abs(held / law - 1) < 1e-3 and abs(loose / edge - 1) < 5e-3 and abs(other[0] - 1) < 1e-5 \
        and abs(other[1] - law) < 1e-5
    return ok, "exact wave in depth, left over %.0e; b = 0.97: pace %.4f at k = 1 against %.4f; held up to k = %.1f " \
        "heavy masses, at 6 it runs at %.3f in the bulk; the other swing %.4f, by Born and Infeld %.4f" % (
            worst, held, law, (1 + 0.97 ** 2) / 0.97, loose, *other)


# ------------------------------------------------------------------ K2, K3
def bill(b2, a, f, two_v):
    """least energy with eps = a(u) + f(u) u'^2, exact by the first integral: Int root((2V + B^2 a)(1 + B^2 f)) du"""
    return quad(lambda u: math.sqrt((two_v(u) + b2 * a(u)) * (1 + b2 * f(u))), -math.pi / 2, math.pi / 2, limit=300,
                epsabs=1e-12)[0]


def phi_of(a, f, two_v):
    x = 1e-2
    push = bill(0, a, f, two_v)
    unit = (bill(1e-5, a, f, two_v) - push) / 0.5e-5              # Int eps dy
    e = bill(x, a, f, two_v)
    fourth = 8 * (push + x * unit / 2 - e) / x ** 2               # = unit^2/(phi push)
    return unit ** 2 / (push * fourth) if abs(fourth) > 1e-6 else math.inf


def k2():
    rng = np.random.default_rng(778)
    none, value, slope = (lambda u: 0.0), [], []
    for _ in range(12):
        c = rng.uniform(0, 1, 4)
        two_v = lambda u, c=c: math.cos(u) ** 2 * (1 + c[0] * math.sin(u) ** 2)
        a = lambda u, c=c: math.cos(u) ** (1.4 + 3 * c[1]) * (0.2 + c[2] * math.sin(u) ** 2)
        value.append(phi_of(a, none, two_v))
        slope.append(phi_of(a, lambda u, c=c: 2 * c[3] * math.cos(u) ** 2, two_v))
    cs = lambda u: math.cos(u) ** 2
    s = 0.0 if MUT.get("K2") else 0.25
    mixed = phi_of(lambda u: cs(u) * (0.5 - s), lambda u: s, cs)  # the heavy field's whole energy, over the push
    stiff = bill(1.0, lambda u: cs(u) / 4, lambda u: 0.25, cs) - 2.5
    ok = max(value) < 1 + 1e-3 and max(slope) > 1.02 and mixed == math.inf and abs(stiff) < 1e-9
    return ok, "strength by the field's value: phi %.2f to %.2f; with its slope as well up to %.1f; by its whole " \
        "energy, the same sech^2 at rest: phi = %s, energy = push + B^2/2 to %.0e" % (
            min(value), max(value), max(slope), mixed, stiff)


def k3():
    wall = 125.0 / 137.036                                       # the wall's own share, if 1/a = 125 at the heavy mass
    cs = lambda u: math.cos(u) ** 2
    x = 1e-2
    e = bill(x * (wall if not MUT.get("K3") else 1), lambda u: cs(u) / 2, lambda u: 0.0, cs)
    e += x * (1 - wall) / 2 if not MUT.get("K3") else 0
    phi = 1 / (2 * 8 * (2 + x / 2 - e) / x ** 2)
    ok = abs(phi / (1 / wall ** 2) - 1) < 1e-2 and 1.15 < phi < 1.25
    return ok, "with 9 in 100 of light's strength from known charges phi = %.2f; B* l up to %.2e T m" % (
        phi, 6.026e18 * math.sqrt(phi))


# ------------------------------------------------------------------ K4
def k4():
    thin = math.gamma(0.25) ** 2 / (6 * math.sqrt(math.pi)) * (math.pi * 137.036) ** 0.75 / math.sqrt(4 * math.pi)
    m671 = m_of(TOP671, 0.5)                                      # 3 c^4/(8 pi G l^2): both planes' push on one surface
    m684 = m_of(TOP) * (1.3 if MUT.get("K4") else 1)
    was, now = thin * m671, 454 * m684 / m671
    foot, small = now * math.sqrt(TOP / FOOT), 454 * math.sqrt(TOP / FOOT)
    ok = abs(was - 384) < 1.5 and abs(now - 410) < 2 and abs(small / 57250 - 1) < 1e-3 and abs(foot / 51740 - 1) < 2e-3
    return ok, "671: M %.2f TeV, thin pole %.0f; 684: thin %.0f, real %.0f, at the foot %.0f and not %.0f; the hill " \
        "for the next charge is of its own rest energy at %.0f and not 23,400" % (
            m671, was, thin * m684, now, foot, small, 23400 * now / 454)


# ------------------------------------------------------------------ K5
def form(z1, z2):
    return 48 * z1 * z1 + 40 * z1 * z2 + 11 * z2 * z2


BI, WALL = (-1 / 32, 1 / 8), (1 / 32, 0.0)


def k5():
    a0, a1, a2 = 194.0, 161.7, 44.47
    today = [(a0 * p * p + a1 * p * q + a2 * q * q) ** 0.125 for p, q in (BI, WALL)]
    if MUT.get("K5"):
        today = [x ** 2 for x in today]
    reach = lambda z: [(form(*x) / form(z, 0)) ** 0.125 for x in (BI, WALL)]
    hl, fcc, find = reach(1.43e-3), reach(2.71e-6), reach(4.85e-6)
    size = [form(*x) * 1.4 / (16 * math.pi) / m_of(TOP) ** 8 * FB for x in (BI, WALL)]        # at 1 TeV
    um = lambda m: l_of(m) * 1e6
    ok = abs(today[0] ** 2 - 0.71) < 3e-3 and abs(today[1] - 0.812) < 1e-3 and abs(um(today[0]) - 1660) < 10 \
        and abs(um(fcc[1]) - 11.0) < 0.1 and abs(size[0] / 4.5e-6 - 1) < 0.01
    return ok, "today %.3f, %.3f TeV: %.2f, %.2f mm; HL-LHC %.0f, %.0f um; FCC-hh %.1f, %.1f, to find it %.1f, %.1f " \
        "um; %.1e, %.1e fb at 1 TeV, a million times that at 10" % (
            *today, *[um(x) / 1e3 for x in today], *map(um, hl), *map(um, fcc), *map(um, find), *size)


# ------------------------------------------------------------------ K6
TAB = {}


def answer(width=1e-2):
    """the wall's answer to F^2 at mass^2 s (heavy mass 1), over that at rest: 676's eps' = sech tanh meets waves of
    momentum q with weight (1 + q^2)^2 sech^2(pi q/2)/(1 + q^2); real under 1, open to the bulk over 1"""
    if width not in TAB:
        q = np.linspace(0, 9, 9001)
        w = (1 + q * q) / np.cosh(math.pi * q / 2) ** 2
        s = np.concatenate([-np.logspace(5, -3, 200), [0], np.linspace(.004, .9, 100), np.linspace(.901, 1.4, 300),
                            np.linspace(1.405, 12, 400), np.logspace(math.log10(12.1), 5, 120)])
        v = [math.pi / 2 * np.trapezoid(w / (1 + q * q - x - 1j * (width if x > 0 else 0)), q) for x in s]
        TAB[width] = s, np.array(v)
    s, v = TAB[width]
    return lambda x: np.interp(x, s, v.real) + 1j * np.interp(x, s, v.imag)


def flux(x):
    m, mu = 0.9382721, 7.7801
    q0 = m * m * x * x / (1 - x)

    def f(lq):
        q = math.exp(lq)
        ge = (1 + q / 0.71) ** -4
        return (1 - x) * (1 - q0 / q) * (4 * m * m + mu * q) * ge / (4 * m * m + q) + x * x / 2 * mu * ge
    return quad(f, math.log(q0), math.log(2.0))[0] / (137.036 * math.pi * x)


def light(root, xa, xb, n=36):
    p, w = np.polynomial.legendre.leggauss(n)
    side = [(np.sqrt(a * b) * (b / a) ** (p / 2), w * math.log(b / a) / 2) for a, b in (xa, xb)]
    g = [np.array([v * flux(v) for v in s[0]]) * s[1] for s in side]
    x1, x2 = np.meshgrid(side[0][0], side[1][0], indexing="ij")
    return (x1 * x2).ravel() * root ** 2, (0.5 * np.log(x1 / x2)).ravel(), np.outer(*g).ravel()


def rate(beam, m, heavy, eta, pt, low, width=1e-2, lost=False):
    """fb of two photons into two (or, lost, into the heavy field's waves that leave for the bulk), whole protons"""
    r = answer(width) if heavy else (lambda x: 1 + 0j * x)
    c = np.linspace(-1 + 1e-6, 1 - 1e-6, 241)
    h, tot, z = np.arctanh(c), 0.0, 8 / (32 * m ** 4)
    for s, y, w in zip(*beam):
        if s < low * low:
            continue
        if lost:
            tot += w * z * s * float(r(s / heavy ** 2).imag) / 2
            continue
        t, u = -s * (1 - c) / 2, -s * (1 + c) / 2
        v = (heavy or 1.0) ** 2
        a, b, d = s * s * r(s / v), t * t * r(t / v), u * u * r(u / v)
        keep = (abs(h + y) < eta) & (abs(y - h) < eta) & (math.sqrt(s) / 2 * np.sqrt(1 - c * c) > pt)
        amp = 2 * (abs(a + b + d) ** 2 + abs(a) ** 2 + abs(b) ** 2 + abs(d) ** 2) * z * z / 4
        tot += w * np.trapezoid(np.where(keep, amp, 0), c) / (64 * math.pi * s)
    return 0.9 * tot * FB


def k6():
    cms = light(13.0, (0.035, 0.15), (0.035, 0.18))
    cut = (2.5, 0.1, 0.35)
    old = rate(cms, 0.812, None, *cut)
    limit = []
    for g, high, low in ((0.1, 0.5, 0.05), (1.0, 1.0, 0.3), (3.0, 1.3, 0.7)):
        ms = np.arange(high, low, -0.05)
        k = 0.0 if MUT.get("K6") else (g / 2) ** 0.25
        prev = None
        for m in ms:                                              # from above: the first M that is shut out
            now = rate(cms, m, k * m, *cut) / old - 1
            if now > 0:
                break
            prev = now
        limit.append(m + 0.05 * now / (now - prev))
    fcc = light(85.0, (0.04, 0.2), (0.04, 0.2))
    top = m_of(TOP)
    box = (5.0, 0.2, 6.0)
    n = lambda *a, **k: 30e3 * rate(fcc, *a, **k)
    flat, edge = n(top, None, *box), n((1 / (32 * 2.71e-6)) ** 0.25, None, *box)
    real = [n(top, top * (g / 2) ** 0.25, *box) for g in (0.1, 1.0, 3.0)]
    thin = n(top, top / 2 ** 0.25, *box, width=3e-3)
    gone = n(top, top / 2 ** 0.25, *box, lost=True)
    reach = brentq(lambda x: n(x, x / 2 ** 0.25, *box) - edge, 11, 17, xtol=0.05)
    ok = limit[0] < 0.4 and 0.55 < limit[1] < 0.75 and 1.0 < limit[2] < 1.2 \
        and 0.3 < old / 0.61 < 1 and 2 < flat < 2.6 and edge < 3 \
        and real[0] < 1 < 10 < real[1] and abs(thin / real[1] - 1) < 0.5 and gone > 100 and 13.5 < reach < 15
    return ok, "own rate at the limit %.2f fb (theirs 0.61). Strength 0.1, 1, 3: today M > %.2f, %.2f, %.2f TeV, " \
        "l < %.0f, %.1f, %.1f mm. FCC-hh at the top: %.1f pairs by the plain law (%.1f at their own limit), " \
        "%.1f, %.0f, %.0f at strength 0.1, 1, 3 " \
        "(%.0f with a third of the width); lost to the bulk at strength 1: %.0f; reach at strength 1: %.1f TeV, " \
        "%.1f um" % (
            old, *limit, *[l_of(x) * 1e3 for x in limit], flat, edge, *real, thin, gone, reach, l_of(reach) * 1e6)


# ------------------------------------------------------------------ K7, K8
def k7():
    one = 7.5e-5 if not MUT.get("K7") else 7.5e-5 / 1.96          # (mm)^2: HUST's 68 in 100
    beta = lambda l: 2 * (l * 1e-3) ** 2 / 3                      # l in um
    l95 = math.sqrt(1.5 * 1.96 * one) * 1e3
    rows = [(l, one / beta(l), 1.96 * one / beta(l), 5 * one / beta(l)) for l in (10.607, 8.24, 7.43)]
    more = 1 / rows[2][1]
    ok = abs(l95 - 14.85) < 0.02 and abs(rows[2][1] - 2.04) < 0.01 and abs(rows[2][3] - 10.2) < 0.1 \
        and abs(more - 0.49) < 0.01
    return ok, "top at 95 in 100: %.1f um, M %.1f TeV; a field of 7.43 um is %.2f of HUST's error. Sharper by, " \
        "for 68, 95 in 100 and 5 sigma: %s" % (
            l95, m_of(l95 * 1e-6), more, "; ".join("%.2f um %.2f, %.1f, %.1f" % x for x in rows))


def k8():
    rng = np.random.default_rng(8)
    clash = 0
    for _ in range(2000):                                         # limits l < a (gravity), phi push > m^4 (light)
        a, m = 10 ** rng.uniform(-9, -4), 10 ** rng.uniform(-1, 3)
        l = min(a, l_of(m)) * (0.5 if not MUT.get("K8") else 2)  # is there an l under both, phi = 1?
        clash += not (l < a and m_of(l) > m)
    seen_l, limit = 8e-6, 13.0                                    # gravity sees 8 um, light sees nothing up to 13 TeV
    need = (limit / m_of(seen_l)) ** 4
    early = [(m / m_of(x)) ** 4 for m in (2.24, 5.0, 9.5) for x in (TOP, 14.85e-6)]
    ok = clash == 0 and need > 1.2 and early[0] < 0.0025 and early[4] < 0.7 and early[5] > 1
    return ok, "2,000 pairs of limits: %d clash; one sighting beside a limit can (phi over %.2f); light seen at " \
        "2.24, 5, 9.5 TeV: phi under %s by the top at 68 and 95" % (
            clash, need, ", ".join("%.3f/%.3f" % x for x in zip(early[::2], early[1::2])))


# ------------------------------------------------------------------ K9, K10
def far(c):
    """light's heavy waves between charges spread as sech^(2c)"""
    y = np.linspace(0, 9, 18001)
    rho = np.cosh(y) ** (-2.0 * c)
    whole = math.sqrt(math.pi) * math.gamma(c) / math.gamma(c + 0.5)
    inside = np.concatenate([[0], np.cumsum((rho[1:] + rho[:-1]) / 2) * (y[1] - y[0])]) / whole
    return 2 * np.trapezoid((np.tanh(y) / 2 - inside) ** 2 * 2 * np.cosh(y) ** 2, y)


def share(c):
    """the particles' share of the push at strength one (PARTICLES-702, 6), and as c^5 over 2 (estimate)"""
    return float(np.interp(c, (1, 1.2, 1.5, 2), (0.10, 0.31, 1.3, 6.2))) if c <= 2 else 6.2 * (c / 2) ** 5


def k9():
    floor = lambda c: MW * math.sqrt(max(far(c), 0) / YMAX)
    row = [floor(c) for c in (1.0, 1.2, 2.0, 3.0)]
    m1 = m_of(TOP) / 2 ** 0.25
    most = 0.31 if not MUT.get("K9") else 0.31 * 1e-3
    c = brentq(lambda c: share(c) * (floor(c) / m1) ** 4 - most, 1.25, 12)
    low = [2 * (x / m_of(8.24e-6)) ** 4 for x in (3.04, 1.9)]
    ok = row[0] < 1e-6 and abs(row[1] - 0.45) < 0.01 and abs(row[2] - 1.24) < 0.01 and 3 < c < 4.5 \
        and 1.6 < floor(c) < 2 \
        and abs(low[0] - 0.0084) < 2e-4
    return ok, "floor %.0e, %.2f, %.2f, %.2f TeV at bulk mass 1, 1.2, 2, 3; 702's ceiling goes with the strength, " \
        "so there it is %.1f and the floor up to %.1f; strength over %.4f (3.04 TeV) or %.4f (1.9) at 8.24 um" % (
            *row, c, floor(c), *low)


def k10():
    mid, err, B = 12e-23, 17e-23, 2.5                             # n(electric along) - n(electric across)
    down = 2 * err - mid if not MUT.get("K10") else 2 * err + mid
    m = [((B * B / (2 * MU0 * d)) * (HB * C) ** 3) ** 0.25 / (1e6 * EV) for d in (2 * err + mid, down)]
    l = [l_of(x * 1e-6) / 1e3 for x in m]
    ok = abs(m[0] - 4.0) < 0.05 and abs(m[1] - 4.8) < 0.05
    return ok, "the wall slows the swing the known charges slow least: M > %.1f and not %.1f MeV, l < %.0f and not " \
        "%.0f km" % (
        m[1], m[0], l[1], l[0])


CHECKS = [("K%d" % (i + 1), f) for i, f in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10))]


def main(argv):
    if "--mutants" in argv:
        caught = 0
        for name, f in CHECKS:
            MUT.clear()
            MUT[name] = True
            try:
                bad = not f()[0]
            except Exception:
                bad = True
            caught += bad
            print("%-4s %s" % (name, "caught" if bad else "MISSED"), flush=True)
        MUT.clear()
        print("%d of %d mutants caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("%-4s %s  %s" % (name, "ok  " if ok else "FAIL", text), flush=True)
    print("%d of %d checks" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
