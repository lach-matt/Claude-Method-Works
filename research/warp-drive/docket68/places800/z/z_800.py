#!/usr/bin/env python3
"""z_800.py -- the white hole and the README, asked of z(n): elements 1 to 120, twice the neutrons (items 690, 795, 800).

Beside Z-800.md and SHEET-z.tsv.  Own code; the drop, the mass table and the isotopes come from the record's
lemmas/three_tables.py (689), everything else is worked here.  Pairs of numbers: smallest and largest l.
  exact:    Z1's reading factor, Z2's whole count, Z4's mixing of light and weak force, Z7 (three flips), Z8's one bit
  computed: Z1, Z2's shell, Z3 (one hole, two planes, unlike lines; 676's law), Z5, Z6, Z9's shares, Z11
  estimate: Z4's Higgs energy, Z5's slowest rate, Z8, Z10 (pions left behind; good to a factor of 3)
  READ:     a, l, writes, lines 1.4e9 and 5.4e7, 0.77 (OPEN-HOLDER-784), 2.7e20 T (CHECK-776), 18 and 3 E a day before
            (CASE-795), the body's make-up (ENERGY-785), masses AME2020
  extract:  mirror molecules differ by 1e-17 to 1e-14 of warmth; H2-18O runs 1.0536 times as thick as water
  recalled: W 80.4, Higgs 125 GeV and 246 GeV; sin^2 = 0.231; kinds and their masses; light on nucleons; protein 10.6 kg
  assumed:  the hole of CORE-792, 4.3, with c = a; one gravity (785); 676's law counts light and its partner as one;
            their light is as strong as ours when the weak force is off
Closed here, not used: how anything is read, decoded or sorted at position n; coupled sides; quiet states at a face.
Run: python3 z_800.py [--selftest | --mutants]        (python3.11 with numpy, scipy; some 10 s each)
"""
import math
import os
import re
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lemmas"))
sys.dont_write_bytecode = True
sys.path.insert(0, REC)
import three_tables as tt  # noqa: E402

C, HB, G, QE, YEAR = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19, 3.156e7
GEV, U, NA = QE * 1e9, 1.66053906660e-27, 6.02214e23
HBC = HB * C / GEV                                                   # GeV m
A, ELL = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6)
WRITE, LINES = (2.2e28, 9.3e28), (1.4e9, 5.4e7)
S2W, MW, MH, VEV = 0.2312, 80.4, 125.2, 246.22
OURS, WEAKER = 1 - S2W, 1e10                                         # light's share of the kind that lines keep; 689
HUMAN = {"O": 0.613533, "C": 0.228291, "H": 0.099877, "N": 0.025683, "Ca": 0.014268, "P": 0.011129, "K": 0.001998,
         "S": 0.001998, "Na": 0.001427, "Cl": 0.001355, "Mg": 0.000271, "Fe": 0.000060}
ZED = {"H": 1, "C": 6, "N": 7, "O": 8, "Na": 11, "Mg": 12, "P": 15, "S": 16, "Cl": 17, "K": 19, "Ca": 20, "Fe": 26}
MUT = None
_KEEP = {}


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def drop():
    if not _KEEP:
        ex, iso = tt.table()
        d = tt.Drop(ex)
        _KEEP.update(ex=ex, d=d, n0=tt.ours(iso, d, ex))
    return _KEEP["ex"], _KEEP["d"], _KEEP["n0"]


def amounts(i):
    """E (J), bits, grain (GeV) of a hole of radius A[i] in five dimensions, G5 = G l"""
    a, g5 = A[i], G * ELL[i]
    E = 3 * math.pi * C**4 * a * a / (8 * g5)
    return E, math.pi**2 * a**3 * C**3 / (2 * g5 * HB) / math.log(2), 1.03 * HBC / a


# ---------------------------------------------------------------------------------------------------- Z1 the arrival
def z1():
    """nothing in E, weight, pull, colour or time goes by neutrons or the weak force; reading factor root(G/Gn)"""
    r, ok = [], True
    for i in (0, 1):
        E, N, grain = amounts(i)
        T = WRITE[i] * A[i] / C
        factor = math.sqrt(1.0 / (0.5 if mu("Z1") else 1.0))          # their gravity over ours is 1
        ok &= near(factor, 1, 1e-12) and near(N, 2.5e28, 0.03)
        watts = E / T
        r.append((E, E / C**2, N * math.log10(2), grain, T, watts, math.sqrt(watts / (4 * math.pi * 1361)) / 1e3,
                  G * E / C**2, 2 * A[i], E * factor / E))
    ok &= 170 < r[0][1] < 173 and 6.7 < r[1][1] < 7.0
    names = "E J|kg|odds 10^-|grain GeV|lasts s|watts|as sunlight at km|pull at 1 m|dark spot m|reads".split("|")
    return ok, "; ".join("%s %.3g, %.3g" % (n, r[0][k], r[1][k]) for k, n in enumerate(names))


# ------------------------------------------------------------------------------------------ Z2 lines, and what they are
def z2():
    """one line is h/e; it is whole if (their least charge) x (line) = a whole number of h.  Where eB > mH^2 the weak
    force's order is gone (READ).  eB = Q/(2 r^2)"""
    least = 0.5 if mu("Z2") else 1.0                                  # their electron's charge over ours
    whole = near(least % 1.0, 0, 1e-12)
    r = []
    for i in (0, 1):
        Q = LINES[i]
        shell = [math.sqrt(Q / 2) / m * HBC for m in (MH, MW)]
        root = math.sqrt(Q / 2) / (A[i] / HBC)                        # root of eB at the hole, GeV
        r.append((*shell, shell[0] / A[i], root / 1e3))
    tesla = MH**2 * GEV**2 / (HB * C * C * QE)
    heavy = MW * math.sqrt(WEAKER) / 1e3                              # their W in TeV, if only its reach is cut
    ok = whole and near(tesla, 2.7e20, 0.03) and r[1][3] * 1e3 > MH and r[0][3] < heavy
    return ok, ("one line of ours is %.0f of theirs; %.2g T melts the weak force's order: out to %.1e, %.1e m (%.0f, "
                "%.0f a), W's own mark %.1e, %.1e m; the lines at the hole stand at %.0f, %.1f TeV, their W at %.0f "
                "TeV or more: no shell there" % (1 / least if least else 0, tesla, r[0][0], r[1][0], r[0][2], r[1][2],
                                                 r[0][1], r[1][1], r[0][3], r[1][3], heavy))


# --------------------------------------------------------------------------- Z3 one hole, two planes, unlike lines
def shoot(T0, p, R=300.0):
    """a light sheet with lines (676: root(1 + p^2/r^4)) out of a hole of the bulk (radius 1) at latitude T0, square to
    it: height far off, draw in s c^2.  Angle form, own code"""
    def lnw(rho, T):
        u = 0.25 / rho**2
        return math.log(1 - u) + 0.5 * math.log((1 + u) ** 4 * (rho * math.cos(T)) ** 4 + p * p)

    def rhs(_, y):
        x, T, b = y
        rho, h = math.exp(x), 1e-6
        gx = (lnw(rho * math.exp(h), T) - lnw(rho * math.exp(-h), T)) / (2 * h)
        gT = (lnw(rho, T + h) - lnw(rho, T - h)) / (2 * h)
        return [math.cos(b), math.sin(b), -math.sin(b) * gx + math.cos(b) * gT - math.sin(b)]

    h, d, half = 1e-5, 1e-3, 0.5
    at = [0.5 * math.log(math.cos(t) ** 4 + p * p) for t in (T0 - h, T0 + h)]
    T2 = (at[1] - at[0]) / (2 * h)
    end = lambda s, y: y[0] - math.log(R)
    end.terminal = True
    y = solve_ivp(rhs, (0, 60), [math.log(half + d), T0 + T2 * d * d, math.atan(half * 2 * T2 * d)], rtol=1e-8,
                  atol=1e-10, events=end).y[:, -1]
    r, z = math.exp(y[0]) * math.cos(y[1]), math.exp(y[0]) * math.sin(y[1])
    q = r * r * math.tan(y[1] + y[2])
    return z + q / r, 4 * math.pi * q


def edge(p):
    return math.acos(math.sqrt(p / 1.4))                              # the lines' field at the face stays under 1.4


def height(p, F):
    """height at which the draw is F, on the branch where it grows with the distance"""
    T = np.linspace(0.02, edge(p), 13)
    v = [shoot(t, p)[1] - F for t in T]
    for i in range(len(T) - 2, -1, -1):
        if v[i] < 0 <= v[i + 1]:
            return shoot(brentq(lambda t: shoot(t, p)[1] - F, T[i], T[i + 1], xtol=1e-6), p)[0]
    return float("nan")


def z3():
    rows, ok = [], True
    root = 1.0 if mu("Z3") else math.sqrt(OURS)                       # the same lines press ours with 0.77
    for pn in (0.8, 1.0, 1.2):
        po = pn * root
        top = min(shoot(edge(pn), pn)[1], shoot(edge(po), po)[1])
        for part in (0.5, 0.98):
            ho, hn = height(po, part * top), height(pn, part * top)
            rows.append((pn, part, ho / (ho + hn), ho + hn))
    alike = height(1.0, 1.0) / (2 * height(1.0, 1.0))
    ours = [shoot(edge(p), p)[1] - shoot(0.75 * edge(p), p)[1] for p in (0.5, 0.6)]    # rising or not, at the edge
    draws = [shoot(edge(p), p)[1] for p in (0.6, 1.2)]
    ok = all(0.53 < x[2] < 0.62 for x in rows) and alike == 0.5 and ours[0] < 0 < ours[1] and near(draws[0], 0.7, 0.03)
    s = [x[2] for x in rows]
    return ok, ("our plane stands at %.2f to %.2f of the gap from the hole, theirs at %.2f to %.2f (gaps %.1f to "
                "%.1f c); alike lines: %.2f; steady only from 0.6 on by our side's count, so %.2f by theirs; %.2f times "
                "as many lines" % (min(s), max(s), 1 - max(s), 1 - min(s), min(x[3] for x in rows),
                                   max(x[3] for x in rows), alike, 0.6 / root, 1 / root))


# ------------------------------------------------------------------------------------- Z4 how a weak force is put out
def z4():
    """1/e^2 = 1/g^2 + 1/g'^2.  Hold e; g can't go under e.  The slow force goes by v alone: G_F = 1/(root2 v^2)"""
    e2 = 4 * math.pi / 128
    g2 = e2 / S2W
    least = min((x for x in np.geomspace(1e-4, 10, 20001) if x > e2 or mu("Z4")), default=0) / g2
    v = VEV * math.sqrt(WEAKER)
    r = []
    for i in (0, 1):
        s = 3 * C**4 / (8 * math.pi * G * ELL[i] ** 2)                # half a plane's push, J/m^3
        s_gev = s / GEV * HBC**3
        well = 0.129 / 4 * v**4
        r.append((s_gev**0.25 / 1e3, well / s_gev, 0.129 * s_gev / well))
    left = 1 / (1 / e2 - 1 / g2) / e2                                 # the force dropped: light is the other kind alone
    _, d, n0 = drop()
    lead = d.split(82, 126)
    firm = sum(d.split(z, 2 * n0[z], left) <= lead and d.alpha(z, 2 * n0[z], left, 0.77) < 0 for z in range(3, 121))
    ok = near(least, S2W, 1e-2) and near(r[0][0], 1.1e3, 0.1) and r[0][1] > 1e3 and near(left, 1.30, 0.01)
    return ok, ("by its strength it falls to %.2f of ours at the least, or light falls too; dropped, light is %.2f "
                "times as strong (atoms %.2f as wide; %d of 3 to 120 stay firmer than lead); by its reach: v %.0f TeV, "
                "W %.0f TeV; the plane's push stands at %.0f, %.1f TeV; the Higgs's own energy would be %.0e, %.0e "
                "of it, unless its self-pull is under %.0e, %.0e" % (
                    least, left, 1 / left, firm, v / 1e3, MW * math.sqrt(WEAKER) / 1e3,
                    r[0][0], r[1][0], r[0][1], r[1][1], r[0][2], r[1][2]))


# ------------------------------------------------------------------------------------------------- Z5 their nuclei
def z5():
    ex, d, n0 = drop()
    two = 1 if mu("Z5") else 2
    held, share, firm = 0, 0.0, []
    for e, s in HUMAN.items():
        z, n = ZED[e], two * n0[ZED[e]]
        if (z, n) not in ex:
            continue
        m = ex[(z, n)][0]
        if n:
            one, both = ex[(z, n - 1)][0] + tt.NEU - m, ex[(z, n - 2)][0] + 2 * tt.NEU - m
            firm.append((min(one, both), e))
            if min(one, both) <= 0:
                continue
        held, share = held + 1, share + s

    def cost(z):
        a, b, n = 0.0, 1.6, two * n0[z]
        for _ in range(22):
            k = (a + b) / 2
            f = [float(d.bind(z, n - j, k=k)) for j in (0, 1, 2)]
            a, b = (k, b) if f[0] > f[1] and f[0] > f[2] else (a, k)
        return a
    costs = {z: cost(z) for z in (17, 26, 30, 34, 53)}
    slow = []
    for z in range(2, 120):                                            # the quickest beta decay: ft = 10^4 s
        k = min(1.0, 0.77 if z > 60 else 1.0)
        n = two * n0[z]
        q = tt.NEU - tt.HYD + float(d.bind(z + 1, n - 1, k=k) - d.bind(z, n, k=k))
        if q > 0.6:
            slow.append((1e4 / ((q / 0.511 + 1) ** 5 / 30), z, q))
    quick = min(slow)
    weaker = math.sqrt(1e10 * YEAR / quick[0])
    neutron = d.p[0] / d.p[3]
    ok = held == 10 and near(share, 0.9986, 1e-3) and costs[17] >= 1 and 0.9 < costs[26] < 1 and 1e9 < weaker < 1e12
    return ok, ("%d of a body's 12 main kinds seen held, %.2f in 100 of its weight; loosest %s by %.1f MeV; spare "
                "neutrons may cost %s of ours; quickest decay (element %d, %.0f MeV) %.0e s, so the weak force %.0e "
                "times weaker; neutrons alone hold only under %.2f" % (
                    held, 100 * share, min(firm)[1], min(firm)[0],
                    ", ".join("%.2f for %d" % (v, k) for k, v in costs.items()), quick[1], quick[2], quick[0], weaker,
                    neutron))


# --------------------------------------------------------------------------------------------------- Z6 the body, and E
def body(two=2):
    ex, d, n0 = drop()

    def mass(z, n):
        if (z, n) in ex:
            return z + n + ex[(z, n)][0] / tt.AMU
        return z * (1 + tt.HYD / tt.AMU) + n * (1 + tt.NEU / tt.AMU) - float(d.bind(z, n)) / tt.AMU
    here = there = atoms = neutrons = 0.0
    for e, s in HUMAN.items():
        z, n = ZED[e], n0[ZED[e]]
        k = 70 * s / (mass(z, n) * U)
        here, there = here + k * mass(z, n) * U, there + k * mass(z, two * n) * U
        atoms, neutrons = atoms + k, neutrons + k * n
    return here, there, atoms, neutrons


def z6():
    here, there, atoms, neutrons = body(1 if mu("Z6") else 2)
    rest = here * C * C, there * C * C
    E = [amounts(i)[0] for i in (0, 1)]
    more = there - here
    ex = _KEEP["ex"]
    w = {k: k[0] + k[1] + ex[k][0] / tt.AMU for k in ((1, 0), (6, 6), (6, 12), (8, 8), (8, 16))}
    each = 1.0, (2 * w[1, 0] + w[8, 16]) / (2 * w[1, 0] + w[8, 8]), w[6, 12] / w[6, 6]
    ok = each[0] < each[1] < each[2] and near(there, 101.6, 0.01) and near(more, neutrons * 1.675e-27, 0.02) \
        and near(atoms, 6.7e27, 0.02)
    return ok, ("%.1f kg from %.1f, %.3f times; %.2e atoms; %.2e more neutrons, theirs, %.2e J; rest energy %.2e here, "
                "%.2e J there; E is %.2f, %.3f of it here and %.2f, %.3f there; hydrogen %.3f, water %.3f, "
                "carbon %.3f times as heavy" % (
                    there, here, there / here, atoms, neutrons, more * C * C, *rest, E[0] / rest[0], E[1] / rest[0],
                    E[0] / rest[1], E[1] / rest[1], *each))


# ------------------------------------------------------------------------------------------------ Z7 the three flips
def path(q, g, x0, v0, hand=0.0, T=3.0):
    """a charge q past a pole g that also pulls it; 'hand' is a force along r x v, as only a handed law has"""
    def f(_, y):
        r, v = y[:3], y[3:]
        d3 = np.linalg.norm(r) ** 3
        a = q * g * np.cross(v, r) / d3 - r / d3 + hand * np.cross(r, v) / d3 * 1.0
        return np.concatenate([v, a])
    so = solve_ivp(f, (0, T), np.concatenate([x0, v0]), rtol=1e-10, atol=1e-12)
    return so.y[:3, -1], so.y[3:, -1]


def z7():
    x, v = np.array([1.0, 0.2, 0.1]), np.array([0.1, 0.9, 0.5])
    h = 0.05 if mu("Z7") else 0.0
    X, V = path(1, 0.4, x, v, h)
    P, _ = path(1, -0.4, -x, -v, h)                                    # mirror (through a point): the pole turns
    Q, _ = path(-1, -0.4, x, v, h)                                     # charge and pole turned: same road
    R, _ = path(1, -0.4, X, -V, h)                                     # film run back: the pole turns
    miss = [float(np.abs(a).max()) for a in (P + X, Q - X, R - x)]
    broken = float(np.abs(path(1, -0.4, -x, -v, 0.05)[0] + path(1, 0.4, x, v, 0.05)[0]).max())
    ok = max(miss) < 1e-6 and broken > 1e-3
    return ok, ("mirror with the pole turned misses by %.0e, charges with the pole by %.0e, the film run back by %.0e; "
                "with a handed force the mirror misses by %.2f" % (*miss, broken))


# -------------------------------------------------------------------------------------------------- Z8 left and right
def z8():
    """places that have a hand: one a residue of protein but glycine's 8 in 100; warmth at 310 K = 2577 J a mole"""
    places = 10.6e3 / 110 * 0.92 * NA
    bits = {n: math.log2(2**n / 2 ** (n - 1)) for n in (1, 5, 40)}    # all hands told against one another: one is left
    if mu("Z8"):
        bits = {n: float(n) for n in bits}
    ours, theirs = (1e-17, 1e-14), (1e-17 / WEAKER, 1e-14 / WEAKER)
    tilt = [x * places for x in ours]                                  # over a whole body, in units of warmth
    share = places / 2.5e28
    ok = all(near(b, 1, 1e-12) for b in bits.values()) and 1e25 < places < 1e26
    return ok, ("%.0e places with a hand, %.1f in 1,000 of the README if each is told; told against one another the "
                "whole lacks 1 bit; a mirror body differs here by %.0e to %.0e of warmth a place (%.0e of a grain of "
                "warmth over the body at the least), there by %.0e to %.0e or nought" % (
                    places, 1e3 * share, *ours, tilt[0], *theirs))


# ------------------------------------------------------------------------------------------------------ Z9 their rivals
def z9():
    """what a dying small hole gives, by kind, at 3.7 and 0.15 GeV of heat; and the bluest grain of two that meet"""
    kinds = (("light", 2, 0), ("neutrinos", 5.25, 0), ("glue", 16, 1), ("electrons", 3.5, 0), ("muons", 3.5, 0.106),
             ("taus", 3.5, 1.777), ("uds", 31.5, 1), ("c", 10.5, 1.27), ("b", 10.5, 4.18), ("pions", 3, 0.14))
    r = []
    for i in (0, 1):
        T = HBC / (2 * math.pi * A[i])
        g = {}
        for n, w, m in kinds:
            free = T > 0.16
            if n in ("glue", "uds", "c", "b") and not free or n == "pions" and free or 2.8 * T < m * (m != 1):
                continue
            g[n] = w
        seen = sum(g.values()) - (0 if mu("Z9") else g["neutrinos"])
        r.append((T, 2 / seen, g["neutrinos"] / sum(g.values())))
    grain = [amounts(i)[2] for i in (0, 1)]
    last = {"nucleon": 0.938, "strange": 1.116, "tau": 1.777, "charm": 2.29, "bottom": 5.62, "top": 173.0}
    over = [[n for n, m in last.items() if m > x] for x in grain]
    E = [amounts(i)[0] for i in (0, 1)]
    packed = [(3 * e / C**2 / (4 * math.pi * 2.3e17 * 173 / 0.938)) ** (1 / 3) / a for e, a in zip(E, A)]
    ok = over[0] == ["top"] and "nucleon" not in over[1] and near(r[0][1], 0.0247, 0.02) and min(packed) > 1e8
    return ok, ("a dying hole's own light is %.3f, %.2f of what they can see of it, and %.2f, %.2f of its energy would "
                "be neutrinos, unseen; grains %.0f, %.2f GeV: pairs of %s, or of %s, could give them if they last; "
                "packed as tight as top matter E is still %.0e, %.0e holes wide" % (
                    r[0][1], r[1][1], r[0][2], r[1][2], *grain, over[0][0], ", ".join(over[1]), *packed))


# --------------------------------------------------------------------------------------------- Z10 what E leaves behind
def z10():
    """light stopped in their water: tracks 0.57 E0 X0/k^2, light on a nucleon 0.35, 0.22, 0.125 mb; four in ten give a
    charged pion, one in three of those is pi+ (protons 10 in 26), six in ten get out of the nucleus"""
    x0, out = 36.1 * 26.04 / 18.01, []
    for i in (0, 1):
        E, _, g = amounts(i)
        k = np.linspace(0.2, g, 200001)
        sig = np.where(k < 0.45, 0.35, np.where(k < 1.5, 0.22, 0.125)) * 1e-27
        hits = 0.57 * g * x0 * NA * float(np.sum(sig / k**2) * (k[1] - k[0]))
        plus = hits * 0.4 * 0.38 * 0.6 * E / GEV / g
        kept = plus * 0.1396 * GEV / E
        out.append((hits, plus, kept))
    grow = WEAKER if mu("Z10") else WEAKER**2
    lives = [t * grow / YEAR for t in (2.603e-8, 2.197e-6)]
    ok = all(5e-5 < x[2] < 2e-3 for x in out) and lives[1] > 1e6
    return ok, ("a grain knocks a nucleus %.2f, %.3f times; %.0e, %.0e lasting pi+, that hold %.0e, %.0e of E; if the "
                "weak force is only %.0e times weaker a pion lasts %.0e and a muon %.0e years" % (
                    out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], WEAKER, *lives))


# ------------------------------------------------------------------------------------------------- Z11 how it would run
def z11():
    """water's thickness goes as the root of its molecule's weight; which warmth of our water is as thick?"""
    thick = lambda t: 2.414e-5 * 10 ** (247.8 / (t + 273.15 - 140))   # Vogel's law, Pa s
    root = 0.0 if mu("Z11") else 0.5
    test = (20.015 / 18.011) ** root
    ratio = (26.03 / 18.011) ** root
    same = brentq(lambda t: thick(t) - ratio * thick(37), 0, 37.5)
    level = [(me / 12, me / 18) for me in (1 / 1822.89,)][0]
    dense = 26.03 / 18.011
    ok = near(test, 1.0536, 1e-3) and 25 < same < 32 and near((level[0] - level[1]) * 1e6, 15.2, 0.02)
    return ok, ("heavy-oxygen water %.4f (print 1.0536); theirs %.2f times as thick and %.2f as dense: as ours at %.0f "
                "degrees; carbon's levels %.0f parts in a million off, hydrogen's 0" % (
                    test, ratio, dense, same, (level[0] - level[1]) * 1e6))


# -------------------------------------------------------------------------------------------- Z12 the light hand-over
def z12():
    """776's street: ours keeps 0.77 on the way in; on the way out what is caught is 0.77 of it with us, all with them"""
    turn = math.asin(math.sqrt(S2W))
    way_in = math.cos(turn) ** 2
    back = 1.0 if not mu("Z12") else math.cos(turn) ** 2
    ok = near(way_in * way_in, 0.59, 0.01) and near(way_in * back, 0.77, 0.01)
    return ok, "at one go %.2f with a partner like us, %.2f with z(n)" % (way_in**2, way_in * back)


# ------------------------------------------------------------------------------------------------------- Z13 the files
VERDICT = {"by itself", "needs a change", "barred", "no difference", "not known"}
LABEL = {"exact", "computed", "estimate", "READ", "deduced", "assumed"}
KEYS = ("differs carried before lines light not_theirs chance must_be flip names body rest place stay bar "
        "story").split()


def z13():
    with open(os.path.join(HERE, "SHEET-z.tsv"), encoding="utf-8") as f:
        rows = [x.rstrip("\n").split("\t") for x in f]
    bad = [] if rows[0] == ["line", "key", "answer", "number at the small l", "number at the large l", "verdict",
                            "label", "source"] else ["head"]
    if [r[:2] for r in rows[1:]] != [[str(i + 1), k] for i, k in enumerate(KEYS)]:
        bad.append("keys")
    for r in rows[1:]:
        most = 40 if r[1] == "story" else 25
        if len(r) != 8 or len(r[2].split()) > (most if not mu("Z13") else 5) or r[5] not in VERDICT or \
                not set(r[6].split("; ")) <= LABEL or not all(r):
            bad.append("%s (%d words)" % (r[1], len(r[2].split())))
    with open(os.path.join(HERE, "Z-800.md"), encoding="utf-8") as f:
        page = f.read().split("\n")
    long = [i + 1 for i, x in enumerate(page) if len(x) > 120]
    names = [x for x in ("cla" + "ude", "gp" + "t", "op" + "us", "gem" + "ini") if re.search(x, "\n".join(page), re.I)]
    ok = not bad and not long and len(page) <= 91 and not names
    return ok, "16 lines, %d bad %s; page %d lines, too long: %s" % (len(bad), bad, len(page) - 1, long)


CHECKS = [("Z%d" % i, globals()["z%d" % i]) for i in range(1, 14)]


def selftest():
    good = 0
    for name, f in CHECKS:
        t = time.time()
        ok, text = f()
        good += bool(ok)
        print("[%s] %s (%.1f s) %s" % ("ok" if ok else "FAIL", name, time.time() - t, text))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    caught = 0
    for name, f in CHECKS:
        MUT = name
        try:
            ok = f()[0]
        except Exception as err:                                      # a crash is no catch
            print("  %s crashed: %r" % (name, err))
            ok = True
        MUT = None
        caught += not ok
        print("  %s %s" % (name, "caught" if not ok else "MISSED"))
    print("mutants: %d/%d" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
