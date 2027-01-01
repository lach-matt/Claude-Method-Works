#!/usr/bin/env python3
"""half_876.py -- item 876: is there something unaccounted for that lets the README be realized at a(n)?

Beside HALF-876.md and HALF-876.tsv.  a(n): our nuclei, gravity, light and electron's weight; the electron's charge -1/2.
Own code.  Read only: AME2020 Table I, the CIAAW weights and isotopes (repository), a body's atoms (docket68/measure.py).
  c1  exact     sets of charges with no contradiction; who then has a half, and of which sign
  c2  exact     what the known laws let mix, by charge alone
  c3  exact in kind, weights measured: the lightest heap with the same kept numbers (every heap of up to 4 parts)
  c4  computed  how fast a proton swallows the electron neutrino's opposite; tested on the muon in hydrogen
  c5  estimate  how long a thing of -1/2 stays on its proton beside a nucleus of 4 (its hop and the core's approach)
  c6  computed  one electron round a core of +1/2; how much the core's width shows
  c7  computed  the two-atom molecule, own sum of two electrons in 23 round functions; its hold against the core's weight
  c8  computed  two such things on one proton (three-term sum for two electrons)
  c9  estimate  how long a join behind a hill lasts, against the weight of hydrogen's core
  c10 computed  the electron's neutrino for both jobs: weights and nuclei with which its -1/2 is never swallowed
  c11 estimate  do cores fuse in a molecule
  c12 computed  the body there: atoms served, weight, height, warmth, pressure, pace
  c13 exact     elements 1 to 120: pull over push is the number of electrons; which nuclei last
  c14 estimate  how little the electron and its twin in charge may mix
  c15 computed  other ways: strong lines, a pole's angle, a charged neutron, a salt, parts in hydrogen's place
  c16 computed  the muon with -1/2: when it lasts
  c17 estimate  what a hot start leaves; the tie that the weight asks for
  c18           page and table: width, length, columns
Recalled: particle weights, weak strength, 1.2754, the 188 a second of the muon, helium's 24.587 and 79.005 eV,
fluorine's 3.40 eV, a hill of 2.9 eV over 3.5 atomic units for hydrogen's moves, a body's 8,000 decays a second.
python3.11, numpy, scipy.   [--selftest | --mutants | --tsv]
"""
import itertools
import math
import os
import sys
import time
from fractions import Fraction as F

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.special import erf

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/Claude-Method-Works"
D68 = REPO + "/research/warp-drive/docket68"
AME = REPO + "/extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"
AL, HBC, A0, HBS, C = 1 / 137.035999, 197.3269804, 52917.721, 6.582119569e-22, 2.99792458e23    
    # MeV fm, fm, MeV s, fm/s
ME, MMU, MTAU, MP, MN = 0.51099895, 105.65838, 1776.93, 938.27208816, 939.56542052                 # MeV
MPI, MPI0, MW, GF, GA, VUD = 139.57039, 134.9768, 80369.0, 1.1663788e-11, 1.2754, 0.9737
YR, HA, U = 3.15576e7, 27.211386, 1.66053907e-27
HALF = F(1, 2)
MUT, CACHE = None, {}


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------------------------------------- c1, c2 charges
def books(q, partner):
    """q: charges of the three electron-kinds; partner[i]: has that family's neutrino a second hand?  Hypercharge of
    the pair is q + 1/2; quarks as ours (proton 1, neutron 0).  Four sums; all have to be nought"""
    y = [x + HALF for x in q]
    two = 3 * 3 * F(1, 6) + sum(y)                                   # light with two weak lines
    cube = 3 * 3 * (2 * F(1, 6) ** 3 - F(2, 3) ** 3 - F(-1, 3) ** 3)
    pull, one = F(0), 3 * (2 * 3 * F(1, 6) - 3 * F(2, 3) - 3 * F(-1, 3))
    for yy, qq, p in zip(y, q, partner):
        nu = qq + 1
        cube += 2 * yy ** 3 - qq ** 3 - (nu ** 3 if p else 0)
        pull += 2 * yy - qq - (nu if p else 0)
    strong = 3 * (2 * F(1, 6) - F(2, 3) - F(-1, 3))
    return two, cube, pull + one, strong


def c1():
    e = -HALF
    steps = [F(k, 4) for k in range(-20, 13)]
    bare = [(m, t) for m in steps for t in steps if not any(books((e, m, t), (0, 0, 0)))]
    full = [(m, t) for m in steps for t in steps if not any(books((e, m, t), (1, 1, 1)))]
    want = F(-3) if not mu("c1") else F(-2)
    law = all(e + m + t == want for m, t in full) and len(full) == sum(F(-5, 2) - m in steps for m in steps)
    halves = [x for x in full if all((2 * v).denominator == 1 for v in x)]
    minus = {}
    for m, t in halves:                                              # who else has -1/2, as matter
        who = [n for n, v in (("muon", m), ("tau", t), ("muon's neutrino", m + 1), ("tau's "
            "neutrino", t + 1)) if v == -HALF]
        if who:
            minus[m, t] = who
    two = sorted(bare) == [(F(-3, 2), F(-1)), (F(-1), F(-3, 2))]
    mixed = not any(books((e, F(-1), F(-3, 2)), (1, 0, 1)))          # the family like ours needs no second hand
    ok = two and law and mixed and len(minus) == 4 and minus[F(-1), F(-3, 2)] == ["tau's neutrino"]
    return ok, ("no second hands: only (muon, tau) = %s; with them every set whose three charges add up to -3 (%d of %d "
                "tried, %d in halves); the electron's neutrino always +1/2; a second -1/2 in matter: %s" % (
                    " or ".join("(%s, %s)" % x for x in sorted(bare)), len(full), len(steps) ** 2, len(halves),
                    "; ".join("(%s, %s): %s" % (a, b, w[0]) for (a, b), w in sorted(minus.items()))))


def mixes(eps):
    """all terms of two hands and at most one Higgs, for charge = ours + eps (electron's kind - tau's kind)"""
    fam = {"e": eps, "mu": F(0), "tau": -eps}
    pair = {k: -HALF + s for k, s in fam.items()}
    one = {}
    for k, s in fam.items():
        one[k] = -1 + s
        one["nu_" + k] = s
    out = set()
    for l, yl in pair.items():                                       # pair, Higgs (1/2 or -1/2), second hand
        for r, yr in one.items():
            for h in (HALF, -HALF):
                if -yl + h + yr == 0:
                    out.add((("nu_" if h < 0 else "") + l, r))
    kept = {x for x in out if x[0] != x[1]}
    broken = {tuple(sorted((a, b))) for a in one for b in one if one[a] + one[b] == 0}      # two hands, no Higgs
    return kept, broken


def c2():
    kept, broken = mixes(HALF)
    near_by = [mixes(HALF + d) for d in (F(1, 10), F(-1, 10))]
    want = {("e", "nu_tau"), ("nu_tau", "e")} if not mu("c2") else set()
    ok = kept == want and ("nu_e", "nu_tau") in broken and ("e", "nu_e") in broken
    ok &= all(not k and ("e", "nu_e") not in b for k, b in near_by)
    return ok, ("at just a half the electron and the tau's neutrino are twins in charge and may mix: %s; if the count "
                "isn't kept these may join too: %s; at 0.4 or 0.6 no such twin" % (sorted(kept), sorted(broken)))


# ------------------------------------------------------------------------------------------------- c3 lightest heap
SETS = {"tau's neutrino": (-HALF, F(-1), F(-3, 2)), "muon's neutrino": (-HALF, F(-3, 2), F(-1)),
        "muon": (-HALF, -HALF, F(-2))}


def kinds(name, nu, mmu=MMU):
    k = {"p": ((F(1), 1, 0, 0, 0), MP), "n": ((F(0), 1, 0, 0, 0), MN), "pi+": ((F(1), 0, 0, 0, 0), MPI),
         "pi-": ((F(-1), 0, 0, 0, 0), MPI), "pi0": ((F(0), 0, 0, 0, 0), MPI0)}
    for i, (n, w) in enumerate((("e", ME), ("mu", mmu), ("tau", MTAU))):
        fam = tuple(int(j == i) for j in range(3))
        for nm, c, x in ((n, SETS[name][i], w), ("nu_" + n, SETS[name][i] + 1, nu[i])):
            k[nm] = ((c, 0) + fam, x)
            k["anti-" + nm] = ((-c, 0) + tuple(-v for v in fam), x)
    return k


RULE = {"families": lambda v: v, "tau's neutrino": lambda v: (v[0], v[1], v[2] + v[4], v[3]),
        "muon": lambda v: (v[0], v[1], v[2] + v[3], v[4])}           # what is left when charge alone rules the mixing


def lightest(start, k, rule, size=4):
    r = RULE[rule]

    def tot(names):
        return r(tuple(sum(k[x][0][i] for x in names) for i in range(5)))
    goal, best = tot(start), (1e99, ())
    for n in range(size + 1):
        for c in itertools.combinations_with_replacement(k, n):
            w = sum(k[x][1] for x in c)
            if w < best[0] and any(c.count(x) < start.count(x) for x in start) and tot(c) == goal:
                best = (w, c)
    return best


def room(start, me, k, rule="families"):
    """how heavy may 'me' be before the start is no longer the lightest heap with its numbers?"""
    w, c = lightest(start, k, rule)
    rest = sum(k[x][1] for x in start if x != me)
    return w - rest, c


def c3():
    k = kinds("tau's neutrino", (1e5, 0.0, 1e5))                    
        # weights in question put far up: they are the unknowns
    a = room(["nu_e"], "nu_e", k)
    a2 = [room([*x], "nu_e", k, "tau's neutrino")[0] for x in (("nu_e",), ("nu_e", "e"))]       # charge alone rules
    b = room(["p", "anti-nu_e"], "anti-nu_e", k)
    d = room(["p", "anti-nu_e", "e"], "anti-nu_e", k)
    k2 = kinds("tau's neutrino", (100.0, 0.0, 1e5))
    t = room(["p", "nu_tau"], "nu_tau", k2)
    s = room(["p", "nu_tau"], "nu_tau", k2, "tau's neutrino")
    k3 = kinds("tau's neutrino", (100.0, 0.0, 100.0))
    full = lightest(["p", "nu_tau", "e"], k3, "families")[0] - (MP + ME + 100.0)
    swap = k3["n"][1] + k3["nu_e"][1] - k3["p"][1] - k3["e"][1]
    m = room(["nu_mu"], "nu_mu", kinds("muon's neutrino", (100.0, 1e5, 0.0)))
    if mu("c3"):
        b = (106.0, ())
    ok = near(a[0], ME + MMU, 1e-6) and min(a2) > a[0] - 1e-6 and near(b[0], MN + ME - MP, 1e-6) and near(d[0], MN -
        MP - ME, 1e-6)
    ok &= t[0] > MTAU and "tau" in t[1] and s[1] == ("p", "e") and full > 0 and near(m[0], MMU + ME + 100, 1e-6)
    return ok, ("+1/2 by itself lasts under %.1f MeV (%s), alone or with its electron, families kept or not; its "
        "opposite on a proton only under %.3f (%s), with an "
                "electron by it under %.3f (%s); the tau's neutrino on a proton under %.0f + the other's weight (%s), "
                "and "
                "nothing swallows it (dearest swap %+.1f MeV at 100, 100); if families aren't kept it goes to %s; the "
                "muon's under %.1f + the other's weight" % (
                    a[0], " + ".join(a[1]), b[0], " + ".join(b[1]), d[0], " + ".join(d[1]), t[0] - 100, " + ".join(t[1]),
                    swap, " + ".join(s[1]) + " and light", m[0] - 100))


# --------------------------------------------------------------------------------------------- c4 swallowed by a proton
def swallow(m, q=0.5, out=ME, bare=False):
    """a second: at rest beside the proton, all spins alike; q: its charge"""
    r = m * MP / (m + MP)
    here = (AL * q * r) ** 3 / math.pi
    s = m + MP
    e = (s * s + out * out - MN ** 2) / (2 * s)
    if e <= out:
        return 0.0
    return here * GF ** 2 * VUD ** 2 * (1 + 3 * GA ** 2) * math.sqrt(e * e - out * out) * e / (2 * math.pi) / HBS


def c4():
    known = swallow(MMU, 1.0 if not mu("c4") else 0.5, 0.0)
    t = {m: 1 / swallow(m) for m in (2, 5, 10, 33, 50, 100)}
    ok = near(known, 188, 0.03) and swallow(1.80) == 0 and near(t[50], 1.46, 0.02) and near(t[2] / YR, 4.1, 0.03)
    return ok, ("the muon in hydrogen %.0f a second (known 188); its -1/2 lasts on a proton, by weight in MeV: %s" % (
        known, ", ".join("%g: %.2g s" % x for x in t.items())))


# ------------------------------------------------------------------------------------------------- c5 does it stay put
def zbl(x):
    return .18175 * np.exp(-3.1998 * x) + .50986 * np.exp(-.94229 * x) + .28022 * np.exp(-.4029 * x) + .02817 * np.exp(
        -.20162 * x)


def approach(r0, re, q1, q2, m, n1, n2):
    """twice the hindered path of two cores from re to r0, clouded by electrons; the join itself is only its bottom"""
    a = 4 * .8854 * A0 / (n1 ** .23 + n2 ** .23)
    r = np.geomspace(r0, re, 3001)
    v = AL * HBC * q1 * q2 * (zbl(r / a) / r - zbl(re / a) / re)
    return 2 * np.trapezoid(np.sqrt(np.maximum(2 * m * v, 0)), r) / HBC


def hop(r, m, z2):
    k, red = AL / 2 * HBC, m * MP / (m + MP)
    e = -(AL / 2) ** 2 * red / 2 - k * z2 / r
    x = np.linspace(r * 1e-5, r * (1 - 1e-5), 6001)
    return 2 * np.trapezoid(np.sqrt(2 * red * np.maximum(-k * (1 / x + z2 / (r - x)) - e, 0)), x) / HBC


def stays(m, z2=4, join=96.0, other=9.0):
    """seconds till the thing of -1/2 goes over from its proton to a bare nucleus z2, one join (4 x ours) away"""
    re = 4e3 * join if not mu("c5") else 4e3 * join / 4
    big = (MP + m) * other * 931.5 / (MP + m + other * 931.5)
    s = min(approach(r, re, .5, z2, big, 1, 2 * z2) + hop(r, m, z2) for r in np.geomspace(500, re, 60))
    tries = (AL / 2) ** 2 * m * MP / (m + MP) / 2 / (2 * math.pi * HBS)
    return math.exp(min(s, 690)) / tries, s


def least(seconds):
    lo, hi = 2.0, 60.0
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if stays(mid)[0] > seconds else (mid, hi)
    return hi


def c5():
    sky, quiet = least(1e10 * YR), least(4.3e27 / 8000)
    grid = np.linspace(4, 9, 101)
    best = max((min(stays(m)[0], 1 / swallow(m)), m) for m in grid)
    gain = 15 * (AL / 2) ** 2 * 100 * MP / (100 + MP) / 2 * 1e6
    ok = 8 < sky < 11 and sky < quiet < 13 and best[0] < 2 * 86400 and 8900 < gain < 9100
    return ok, ("next to a nucleus of 4 it stays 1e10 years from %.1f MeV on, with under 8,000 moves a second in a body "
                "from %.1f on; 3, 6, 10, 20, 100 MeV: %s s; each move would free %.0f eV (at 100); the electron "
                "neutrino's "
                "opposite at its best, %.1f MeV, lasts %.0f hours on a proton" % (
                    sky, quiet, ", ".join("%.0e" % stays(m)[0] for m in (3, 6, 10, 20, 100)), gain, best[1],
                    best[0] / 3600))


# ------------------------------------------------------------------------------------------------- c6 one electron
def c6():
    q = .5 if not mu("c6") else 1.0
    wide = A0 / (q * .5) / 1e3                                       # pm
    deep = 13.6057 * (q * .5) ** 2
    rows = []
    for m in (10, 100, 1000):
        a = HBC / (AL / 2 * m * MP / (m + MP)) / 1e3                 # pm
        rows.append((m, a, 4 * (a / wide) ** 2))                     # first order: the cloud's 3 a^2 under the electron
    ok = near(wide, 211.67, 1e-3) and near(deep, .8504, 1e-3) and near(rows[1][1], .598, .01) and rows[1][2] < 1e-4
    return ok, "%.1f pm wide, %.3f eV deep; core of p and its -1/2, by weight: %s" % (wide, deep, "; ".join(
        "%d MeV: %.3g pm, depth off by %.1g" % r for r in rows))


# ------------------------------------------------------------------------------------------------- c7 two atoms
def f0(t):
    t = np.maximum(t, 1e-14)
    return .5 * np.sqrt(np.pi / t) * erf(np.sqrt(t))


def two_atoms(r, q=1.0, zc=1.0, k=1.0):
    """lowest energy of two electrons (charge -q) round two cores zc; atomic units; k shrinks the round functions"""
    ex, cen = [], []
    for s in (-1, 1):
        at = np.array([0, 0, s * r / 2])
        for a in (22.0, 5.0, 1.45, .50, .18):
            ex.append(a * k * k), cen.append(at)
        for v in np.vstack((np.eye(3), -np.eye(3))):
            ex.append(1.1 * k * k), cen.append(at + .35 / k * v)
    ex.append(.6 * k * k), cen.append(np.zeros(3))
    a, c = np.array(ex), np.array(cen)
    p, m = a[:, None] + a[None], a[:, None] * a[None] / (a[:, None] + a[None])
    d2 = ((c[:, None] - c[None]) ** 2).sum(-1)
    mid = (a[:, None, None] * c[:, None] + a[None, :, None] * c[None]) / p[..., None]
    n = (2 * a / np.pi) ** .75
    s = n[:, None] * n[None] * (np.pi / p) ** 1.5 * np.exp(-m * d2)
    h = m * (3 - 2 * m * d2) * s
    for z in (-r / 2, r / 2):
        h = h - q * zc * 2 * np.sqrt(p / np.pi) * s * f0(p * ((mid - np.array([0, 0, z])) ** 2).sum(-1))
    w = p[:, :, None, None] * p[None, None] / (p[:, :, None, None] + p[None, None])
    far = ((mid[:, :, None, None] - mid[None, None]) ** 2).sum(-1)
    g = q * q * 2 / np.sqrt(np.pi) * np.sqrt(w) * s[:, :, None, None] * s[None, None] * f0(w * far)
    e, u = np.linalg.eigh(s)
    x = u[:, e > 1e-7] / np.sqrt(e[e > 1e-7])
    h = x.T @ h @ x
    for _ in range(4):
        g = np.tensordot(g, x, axes=(0, 0))
    m = len(h)
    one = np.eye(m)
    big = np.einsum("ik,jl->ijkl", h, one) + np.einsum("ik,jl->ijkl", one, h) + np.einsum("ikjl->ijkl", g)
    i, j = np.triu_indices(m)
    f = np.where(i == j, .5 ** .5, 1.0)
    mat = (big[i[:, None], j[:, None], i[None], j[None]] + big[i[:, None], j[:, None], j[None], i[None]]) * f[:,
        None] * f
    return eigh(mat, eigvals_only=True, subset_by_index=[0, 0])[0] + zc * zc / r


def curve():
    if "curve" not in CACHE:
        rs = np.array([.3, .4, .5, .65, .8, .95, 1.1, 1.25, 1.4, 1.55, 1.7, 1.9, 2.1, 2.4, 2.8, 3.3, 4, 5, 6.5, 9])
        es = np.array([two_atoms(r) for r in rs])
        CACHE["curve"] = (rs, es, CubicSpline(rs, es - 1 / rs))
    return CACHE["curve"]


def hold(core):
    """what the lowest state of two such atoms is held by; core in MeV; as a share of the well"""
    rs, es, f = curve()
    m, r = core / ME, np.linspace(.3, 9, 3000)
    d, v = r[1] - r[0], f(r) + 1 / r - es[-1]
    e = eigh_tridiagonal(2 / (m * d * d) + v[1:-1], np.full(len(r) - 3, -1 / (m * d * d)), eigvals_only=True, select="i",
                         select_range=(0, 0))[0]
    return -e, -e / (es[-1] - es.min())


def c7():
    rs, es, _ = curve()
    well, at = (es[-1] - es.min()) * HA, rs[es.argmin()]
    q = .5 if not mu("c7") else .6
    ratio = two_atoms(1.4) / two_atoms(5.6, q, .5, .25)
    rows = [(n, *hold(m)) for n, m in (("ours", MP), ("p and 100 "
        "MeV", MP + 100), ("100", 100.), ("33", 33.), ("15", 15.))]
    ok = near(well, 4.748, .02) and at == 1.4 and near(ratio, 16, 1e-9) and near(rows[0][1] * HA, 4.48, .03)
    return ok, ("well %.2f eV at %.1f atomic units (known 4.75, 1.40); there 1 in %.6f of it at 4 times the distance; "
                "share of the well left as hold, by the core's weight: %s; so %.3f eV there for our %.2f" % (
                    well, at, ratio, ", ".join("%s %.2f" % (n, s) for n, _, s in rows), rows[1][1] * HA / 16,
                    rows[0][1] * HA))


# ------------------------------------------------------------------------------------------------- c8 two on one proton
def pair_round(z):
    """two alike round one centre of z: three-term sum e^(-k s) (1, u, t^2), Hylleraas; atomic units"""
    base = [(0, 0, 0), (0, 0, 1), (0, 2, 0)]                          # powers of s, t, u

    def integ(a, c, b, k):                                           # s^a t^c u^b e^(-2 k s), 0 < t < u < s
        return math.gamma(a + b + c + 3) / (2 * k) ** (a + b + c + 3) / ((c + 1) * (b + c + 2))

    def mats(k):
        n, h = np.zeros((3, 3)), np.zeros((3, 3))
        for i, (a, c, b) in enumerate(base):
            for j, (a2, c2, b2) in enumerate(base):
                pw = (a + a2, c + c2, b + b2)

                def g(coef, ds, dt, du):
                    return coef * integ(pw[0] + ds, pw[1] + dt, pw[2] + du, k) if coef else 0.0
                n[i, j] = g(1, 2, 0, 1) - g(1, 0, 2, 1)
                pot = -4 * z * g(1, 1, 0, 1) + g(1, 2, 0, 0) - g(1, 0, 2, 0)
                kin = 0.0
                # d/ds = a/s - k; d/dt = c/t; d/du = b/u
                for (x, xs), (y, ys) in itertools.product(((a, -1), (-k, 0)), ((a2, -1), (-k, 0))):
                    kin += g(x * y, 2 + xs + ys, 0, 1) - g(x * y, xs + ys, 2, 1)
                kin += g(c * c2, 2, -2, 1) - g(c * c2, 0, 0, 1) + g(b * b2, 2, 0, -1) - g(b * b2, 0, 2, -1)
                for (x, xs), bb in [((a, -1), b2), ((-k, 0), b2), ((a2, -1), b), ((-k, 0), b)]:
                    kin += g(x * bb, 1 + xs, 0, 1) - g(x * bb, 1 + xs, 2, -1)
                for cc, bb in ((c, b2), (c2, b)):
                    kin += g(cc * bb, 2, 0, -1) - g(cc * bb, 0, 0, 1)
                h[i, j] = kin + pot
        return n, (h + h.T) / 2
    return min(eigh(h, n, eigvals_only=True)[0] for n, h in (mats(k) for k in np.linspace(z - .5, z, 41)))


def c8():
    e2 = pair_round(2.0)
    m = 100.0
    unit = m * MP / (m + MP) * (AL / 4) ** 2 * 1e6                   # eV: two things of 1/2, a proton of 1
    cost = (2 * -2.0 - e2) * unit * (-1 if not mu("c8") else 1)
    gain = 79.005 / 16 - 2 * 13.6057 / 16
    ok = near(e2, -2.9024, 5e-4) and near(cost, 330, .02) and gain < 4
    return ok, ("two round one: %.4f (known -2.9037); to put two on one proton and leave the next bare costs %.0f eV at "
                "100 MeV, %.0f at 10, and the electrons give back %.1f at the most" % (
                    e2, cost, cost * (10 * MP / (10 + MP)) / (100 * MP / (100 + MP)), gain))


# ------------------------------------------------------------------------------------------------- c9 joins behind a
# hill
def shift_time(core, hill=2.9, wide=3.5):
    """seconds till a hydrogen of this core weight goes through a round hill (ours: eV, atomic units); a(n)'s own pace"""
    s = math.pi / 2 * wide * math.sqrt(2 * core / ME * hill / HA)
    return 16 / 1e14 * math.exp(min(s, 690)), s


def c9():
    t = {n: shift_time(m)[0] for n, m in (("15", 15.), ("33", 33.), ("106", 106.), ("proton", MP), ("p and "
        "100", MP + 100))}
    lo, hi = 10.0, 2000.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if shift_time(mid)[0] > 1000 * YR else (mid, hi)
    ok = t["15"] < 1 and t["106"] < 86400 and t["p and 100"] / YR > 1e15 and 200 < hi < 400
    if mu("c9"):
        ok = t["106"] > 1000 * YR
    return ok, ("a join that only a hill holds lasts, by the weight of hydrogen's core in MeV: %s s; a thousand years "
        "ask "
                "for %.0f MeV" % (", ".join("%s: %.1g" % x for x in t.items()), hi))


# ------------------------------------------------------------------------------------------------- c10 one for both jobs
def table():
    if "ame" not in CACHE:
        t = {}
        for ln in open(AME, encoding="utf-8"):
            f = ln.rstrip("\n").split("\t")
            if len(f) > 4 and f[0].isdigit():
                t[int(f[0]), int(f[0]) + int(f[1])] = float(f[4]) / 1e3
        CACHE["ame"] = t
    return CACHE["ame"]


def low(z, a):
    t = table()
    c = [t[z, a]] if (z, a) in t else []
    for lz, la in ((0, 1), (0, 2), (0, 3), (0, 4), (1, 1), (1, 2), (1, 3), (2, 4)):
        if (z - lz, a - la) in t and z > lz:
            c.append(t[z - lz, a - la] + (la * t[0, 1] if lz == 0 else t[lz, la]))
    return min(c) if c else None


def spans(z):
    """(from, to, A): neutrino weights with which this nucleus stays whole and keeps the -1/2 beside it for good"""
    t, out = table(), []
    for (zz, a), m in t.items():
        if zz != z or low(z, a) < m - 1e-9 or low(z - 1, a) is None:
            continue
        end = low(z - 1, a) - m if not mu("c10") else 1e9
        start = max([0.0] + [m - t[k, a] for k in (z - 1, z + 1) if (k, a) in t])
        if start < end:
            out.append((start, end, a))
    return out


BODY_ODD = {"N": 7, "Na": 11, "P": 15, "Cl": 17, "K": 19}


def c10():
    every = {n: spans((k + 1) // 2) for n, k in BODY_ODD.items()}
    good = [m for m in np.arange(1, 30, .05) if all(any(s < m < e for s, e, _ in v) for v in every.values())]
    top = max(good)
    pick = {n: max((e, a) for s, e, a in v if s < top < e)[1] for n, v in every.items()}
    ours = min(max(e for s, e, a in v if s == 0) for v in every.values())
    rate = {}
    for m in (10., 15.):                                             # its two signs side by side in N-H
        s = approach(20., 4 * 101e3, .5, 3.5, m, 1, 7)
        rate[m] = 1 / (math.pi * AL ** 2 / 16 / m ** 2 * HBC ** 2 * 2 * C * 100 / (4 * 101e3) ** 3 * math.exp(-s)) / YR
    ok = 14.5 < top < 15.5 and 4 < ours < 5.5 and pick["Cl"] == 25 and rate[10.] < 1e10 < rate[15.]
    return ok, ("N, Na, P, Cl, K keep it for good up to %.1f MeV, with nuclei of A = %s; with nuclei that last here up "
                "to %.1f; side by side in N-H its two signs find each other in %.0e years at 10 MeV, %.0e at 15" % (
                    top, pick, ours, rate[10.], rate[15.]))


# ------------------------------------------------------------------------------------------------- c11 fusing
def c11():
    there = approach(20., 4 * 109e3, .5, 3, 1038 * 7 * 931.5 / (1038 + 7 * 931.5), 1, 6)
    k = 1 if not mu("c11") else 30
    here = approach(20., 4 * 109e3, .5, 3, MP * 12 * 931.5 / (MP + 12 * 931.5), 1, 6) * k
    last = 300 * 4.0                                                 # the last 1.2 pm with the whole charge, not half
    bare = 4 * math.sqrt(2 * 900 * AL * 3 * last / HBC) * (1 - math.sqrt(.5))
    ok = there > 350 and near(there, here, .1) and bare < 40
    return ok, ("hindered path of p's core to lithium's, one join away: %.0f, ours to carbon %.0f, plus at most %.0f "
        "where "
                "its half no longer covers it: e to minus that a try, so never" % (there, here, bare))


# ------------------------------------------------------------------------------------------------- c12 the body
def atoms():
    if "atoms" not in CACHE:
        sys.path.insert(0, D68)
        import measure
        CACHE["atoms"] = measure.atom_counts()
    return CACHE["atoms"]


NUM = {"H": 1, "Li": 3, "C": 6, "N": 7, "O": 8, "F": 9, "Na": 11, "Mg": 12, "P": 15, "S": 16, "Cl": 17, "K": 19,
       "Ca": 20, "Fe": 26, "Zn": 30}


def weights():
    if "w" not in CACHE:
        w = {}
        for ln in open(REPO + "/tables/ciaaw/STANDARD-ATOMIC-WEIGHTS.tsv", encoding="utf-8"):
            f = ln.split("\t")
            if f[0].isdigit() and f[4]:
                w[int(f[0])] = float(f[4])
        CACHE["w"] = w
    return CACHE["w"]


def body(m=100.0):
    n, kg = atoms()
    w, tot = weights(), sum(n.values())
    new = 0.0
    for s, k in n.items():
        z = (NUM[s] + 1) // 2
        new += k * (w[z] + (m / 931.494 if NUM[s] % 2 else 0) + (NUM[s] - z) * ME / 931.494) * U
    odd = sum(k for s, k in n.items() if NUM[s] % 2) / tot
    return tot, odd, n["H"] / tot, new, kg


def c12():
    tot, odd, h, new, kg = body()
    k = 16 if not mu("c12") else 4
    press = new / kg * 4 / 64 * (k * 64)                             # weight on the feet over what the stuff bears
    pace = 16 * math.sqrt(new / kg)
    light = 1 - (odd - h)
    ok = near(odd, .637, .003) and near(light, .985, .002) and 42 < new < 45 and 35 < press < 45
    return ok, ("%.1f in 100 atoms need the half (%.1f are hydrogen); hydrogen and the even ones alone are %.1f in 100; "
                "at 100 MeV the body weighs %.1f kg, %.1f with 1,000; 6.8 m tall for 1.7; works at %.1f K; its own "
                "weight presses it %.0f times as hard as us for what it can bear, so it stands where things fall with "
                "under %.2f m/s2; all goes %.0f times slower" % (100 * odd, 100 * h, 100 * light, new,
                                                               body(1000.)[3], 310 / k, press, 9.81 / press, pace))


# ------------------------------------------------------------------------------------------------- c13 the elements
def c13():
    q, ok = HALF, True
    for n in range(1, 121):
        z, extra = (n + 1) // 2, n % 2
        core = z - extra * HALF
        ok &= core == F(n, 2) and core / q == n and (core * q) / (q * q) == n
    if mu("c13"):
        ok = F(1) / q == 1
    here = {int(ln.split("\t")[0]) for ln in open(REPO + "/tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv", encoding="utf-8")
            if ln[0].isdigit()}
    lack = [n for n in range(1, 121) if (n + 1) // 2 not in here]
    t = table()
    tc = t[43, 99] - t[44, 99]
    ok &= lack == [85, 86] and .25 < tc < .35
    return ok, ("all 120 are whole, and a core's pull over the push of two electrons is just their number; nuclei that "
                "last here serve all but %s (technetium), and those last too once the electron's neutrino is over %.2f "
                "MeV; element 120 is neodymium with 120 electrons, as quick as our %d" % (lack, tc, 30))


# ------------------------------------------------------------------------------------------------- c14 mixing
def c14():
    out = []
    for m in (10., 100., 1000.):
        rate = GF ** 2 * m ** 5 / (192 * math.pi ** 3) / HBS / 4    
            # twin goes to the electron and a light pair by the Z
        if mu("c14"):
            rate = GF ** 2 * m ** 5 / (192 * math.pi ** 3)
        out.append((m, math.sqrt(1 / (1e10 * YR) / rate), math.sqrt(8000 / 4.3e27 / rate)))
    free = 1 / (GF ** 2 * MMU ** 5 / (192 * math.pi ** 3) / HBS)
    ok = near(free, 2.197e-6, .01) and 1e-12 < out[1][1] < 1e-11 and 3e-15 < out[1][2] < 6e-15
    return ok, ("mixing with the electron at the most, for 1e10 years; for a body no more restless than ours: %s" % "; "
        "".join(
        "%g MeV %.0e, %.0e" % x for x in out))


# ------------------------------------------------------------------------------------------------- c15 other ways
def c15():
    lines = 2.35052e5 / (.5 * 16)                                    # the same flux through a cloud 4 times as wide
    tev = [57000e6 * 1.78266e-30, 454e6 * 1.78266e-30]
    tot, odd, *_ = body()
    poles = [w * odd * tot for w in tev]
    t = table()
    six = [(z, 6 - 2 * z) for z in range(0, 3) if 6 - 2 * z >= max(z, 1)]           # a neutron of +1/2: 2 Z + A = 6
    bound = [(z, a) for z, a in six if z and (z, a) in t and low(z, a) >= t[z, a] - 1e-9]
    salt = (24.587 - 3.401 - 1.7476 * 14.3996 / 2.0) / 16            # ion of element 1 beside the greediest, 4 x 0.2 nm
    parity = all((sum(p) - n) % 2 == n % 2 for p in itertools.product((6, 8, 16, 20), repeat=3) for n in range(4))
    if mu("c15"):
        parity = not parity
    ok = near(lines, 2.94e4, .01) and not bound and salt > .3 and parity and 1e6 < poles[1] < poles[0]
    return ok, ("strong lines from %.1e T on; poles in the cores weigh %.0e or %.0e kg a body; a neutron of +1/2 is "
                "hydrogen, but nothing holds together with 2Z + A = 6 (tried %s), so no carbon; an ion of element 1 in "
                "a "
                "salt lacks %.2f eV; even atoms always leave an even number of joins open" % (
                    lines, *poles, six, salt))


# ------------------------------------------------------------------------------------------------- c16 the muon
def c16():
    k = kinds("muon", (1e5, 1e5, 1e5))
    k["nu_mu"] = (k["nu_mu"][0], 0.0)
    need = -(k["n"][1] - k["p"][1] - k["mu"][1])                     # its neutrino at least
    if mu("c16"):
        need += 5
    k = kinds("muon", (need + .01,) * 2 + (1e5,))
    lasts = lightest(["p", "mu"], k, "families")[0] > MP + MMU
    k = kinds("muon", (need - .01,) * 2 + (1e5,))
    falls = lightest(["p", "mu"], k, "families")
    twin = lightest(["mu"], k, "muon")[1]                             # what charge alone would let it become
    free = GF ** 2 * MMU ** 5 / (192 * math.pi ** 3) / HBS
    loop = free * 3 * AL / (32 * math.pi) * (150. / MW) ** 4         # to an electron and light, with full mixing
    mixing = math.sqrt(8000 / 4.3e27 / loop)
    ok = lasts and falls[0] < MP + MMU and twin == ("e",) and near(need, 104.365, 1e-4) and 1e-8 < mixing < 1e-6
    return ok, ("a muon of -1/2 lasts on a proton if both neutrinos of +1/2 weigh over %.1f MeV (else %s); by a round "
                "trip through them it goes to an electron and light, %.0e a second times mixing squared: mixing under "
                "%.0e "
                "for a quiet body" % (need, " + ".join(falls[1]), loop, mixing))


# ------------------------------------------------------------------------------------------------- c17 start, tie
def c17():
    sv = 2 * math.pi * AL ** 2 / 16 / (.1 ** 2) * 3.8938e-28 * 2.998e10                 # cm3/s at 100 MeV
    left = .12 * 5e-26 / sv / .0224                                  # against ordinary matter, by weight
    each = left * 938 / 100
    tot, odd, _, new, _ = body()
    need = odd * tot / ((new / U))
    tie = [m / 174e3 for m in (10., 100., 1777.)]
    known = [2.2, 4.7, .511, 93.5, 105.66, 1273., 1776.9, 4183., 172570.]
    inside = sum(10 < m < 1777 for m in known)
    ok = 1e-6 < left < 1e-4 and .15 < need < .25 and inside == (4 if not mu("c17") else 9)
    return ok, ("a hot start leaves %.0e of matter's weight, %.0e a heavy particle; the body asks for %.2f; tie %s "
                "(electron 3e-6); of the nine charged kinds we know %d weigh in the window" % (
                    left, each, need, ", ".join("%.0e" % x for x in tie), inside))


# ------------------------------------------------------------------------------------------------- c18 page, table
def rows():
    out = [("part", "what", "charge", "lasts_from_MeV", "lasts_to_MeV", "what_ends_it", "how_sure", "check")]
    a = out.append
    a(("core-maker", "electron's neutrino, its opposite, on a proton", "-1/2", "-", "1.804 (0.782 with an electron by "
        "it)",
       "swallowed: neutron and opposite electron; under 9 MeV it also runs to the next nucleus", "exact in kind", "c3 "
       "c4 c5"))
    a(("core-maker", "the same on N, Na, P, Cl, K's nuclei", "-1/2", "10", "4.8 (nuclei that last here); 15.2 (others)",
       "swallowed", "computed", "c10"))
    a(("nucleus", "electron's neutrino by itself", "+1/2", "any; joins hold 0.82 of the well at 100, 0.70 at 33; "
        "behind a hill minutes at 106",
       "106.2 (pion 140.1)", "electron, opposite muon, muon's neutrino", "exact in kind", "c3 c7 c9"))
    a(("core-maker", "tau's neutrino, tau -3/2", "-1/2", "10", "1777 + the other's weight",
       "tau and what W makes; or mixing with the electron", "computed; mixing estimate", "c3 c5 c14"))
    a(("core-maker", "muon's neutrino, muon -3/2", "-1/2", "10", "106.2 + the other's weight", "the same with the muon",
       "computed", "c3 c5"))
    a(("core-maker", "muon, tau -2", "-1/2", "10", "its neutrinos' weight + 1.29", "neutron and its neutrino; mixing",
       "computed", "c5 c16"))
    for m in (2, 3, 5, 6, 7, 8, 10, 12, 15, 20, 33, 50, 100, 300, 1000):
        s = swallow(m)
        a(("time", "%d MeV, -1/2 on a proton" % m, "-1/2", "stays %.1e s" % stays(m)[0],
           "electron's kind swallowed in %.1e s" % (1 / s), "core %.3g pm wide" % (
               HBC / (AL / 2 * m * MP / (m + MP)) / 1e3), "estimate; computed", "c4 c5 c6"))
    n, _ = atoms()
    tot = sum(n.values())
    sym = {1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne", 13: "Al", 15: "P"}
    for s, k in sorted(n.items(), key=lambda x: -x[1]):
        z = (NUM[s] + 1) // 2
        a(("atom of the body", s, "core %s/2" % NUM[s], "nucleus %s%s" % (sym[z], " with one "
            "-1/2" if NUM[s] % 2 else ""),
           "%.4f in 100 atoms" % (100 * k / tot), "-", "exact; counts from the record", "c12 c13"))
    for w, v, h, c in (
            ("0.85 eV, 4 times as wide, core under some pm", "right", "computed", "c6"),
            ("its opposite on a proton lasts under 106 to 140 MeV", "wrong: 1.80 (0.78); at 33 MeV it lasts 11 s, at "
                "100 0.05 s", "computed", "c3 c4"),
            ("106 to 140 for the neutrino itself", "right: 106.2, 140.1", "exact in kind", "c3"),
            ("from 33 MeV every neutron stays", "right, but not with it on a proton", "record, 866", "c4"),
            ("a heavy electron that lasts would do too", "right, if its neutrinos weigh as much", "computed", "c16"),
            ("64 in 100 atoms", "right: 63.7", "computed", "c12"),
            ("they may move over to heavier nuclei", "not from some 10 MeV on", "estimate", "c5"),
            ("a second amount changed", "the charge is one number; the weights are more", "exact; deduced", "c1 c17"),
            ("our neutrinos' charge under 1e-10", "far too mild: 1e-21 from neutral matter", "READ hep-ph/9209259 p. "
                "13", "-")):
        a(("board's first sum", w, "-", "-", v, "-", h, c))
    return out


def c18():
    page, tab = os.path.join(HERE, "..", "HALF-876.md"), \
        os.path.join(HERE, "..", "HALF-876.tsv")
    if not (os.path.exists(page) and os.path.exists(tab)):
        return False, "page or table missing"
    from lightline import unlit  # the line of item 1033 at the head of a page is not counted
    text = unlit(open(page, encoding="utf-8").read()).rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(text) if len(x) > (121 if not mu("c18") else 60) and not x.startswith("|")]
    want = "\n".join("\t".join(r) for r in rows()) + "\n"
    same = open(tab, encoding="utf-8").read() == want
    last = " ".join(text).split("**For M, in plain words**")[-1].split()
    ok = len(text) <= 120 and not wide and same and all(len(r) == 8 for r in rows()) and len(last) < 150
    return ok, "%d lines, too wide: %s; table as computed: %s; last part %d words" % (len(text), wide or "none", same,
                                                                                    len(last))


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18]


def main():
    global MUT
    t0 = time.time()
    if "--tsv" in sys.argv:
        with open(os.path.join(HERE, "..", "HALF-876.tsv"), "w", encoding="utf-8") as f:
            f.write("\n".join("\t".join(r) for r in rows()) + "\n")
        return 0
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, KeyError):
                caught = True
            missed += not caught
            print("%-4s broken copy %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        print("%d of %d caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s %s  %s" % (f.__name__, "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
