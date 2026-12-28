#!/usr/bin/env python3
"""cells_864.py -- item 864: each of the wall table's 36 gaps for itself, in eleven universes, and along the bulk map.

Own code.  It reads (never writes) the record's level captures, ionisation ladders, walk table, mass table and
observed configurations, and writes CELLS-864.tsv (36 cells x 11 universes) and cells_864.json (data for a picture).

  k1  the 36, built here from the layout, agree with CELLS-BOOKS-857.tsv                                    exact
  k2  how far each of the 25 is shut: nodes n - l - 1 = -2 (1d), -1 (1p, 2d); by spin a further half step   exact
  k3  what pull opens them: the first d is level with the second s where the pull's potential goes as r^2,
      under it beyond; the first p and the first d are never as low as the first s                          computed
  k4  the ten: 4 + 6 without lines, five pairs that nothing but lines can part, all ten apart with lines    exact
  k5  the place in the atoms of row 3, read from the captured levels; the walk beside it                    READ
  k6  3d comes to lie under 4s between one and two electrons lost, for 11 electrons and for 19              READ
  k7  each of the ten has a number of its own: what holds its electron in the atom two electrons short      READ
  k8  light's strength: depth L^2, width 1/L, splitting L^4, lines per area L^2                             exact
  k9  twice the neutrons: a shift of the place by the nucleus's weight, and by its size                     computed
  k10 gravity in the atom, with the bulk's own law nearer than the reach                                    computed
  k11 lines: where 2d(-2) comes under 2s, where calcium's and potassium's outer electron goes over          computed
  k12 the hole's own lines: how near to it the cells change                                                 computed
  k13 push and time: a sky that tears the place open; a sky that is gone before one turn                    estimate
  k14 to which strength of light the ten's own elements last; where their order would be lost               estimate
  k15 who fills each of the ten first; which two the law of shells moves; how a(n) fills them               READ, exact
  k16 the sign: charge and lines turned together leave each place as it is; one alone turns their order     exact
  k17 the table: 396 rows; 25 without a number anywhere, 11 with one everywhere

python3 cells_864.py [--selftest | --mutants | --write]
"""

import csv
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.sparse import bmat, diags, identity
from scipy.sparse.linalg import eigsh
from scipy.special import jv, spherical_jn, yv

HERE = os.path.dirname(os.path.abspath(__file__))


def root():
    p = HERE
    while p != "/":
        if os.path.exists(os.path.join(p, "LOWDIN-WALK.tsv")):
            return p
        p = os.path.dirname(p)
    return "/home/user/Claude-Method-Works"


ROOT = root()
D68 = os.path.join(ROOT, "research", "warp-drive", "docket68")
RP = os.path.join(ROOT, "extracted", "archives", "restore-point-2-13")
RAW = os.path.join(RP, "spectra_raw")
Q2 = os.path.join(ROOT, "extracted", "archives", "spectra-levels-store", "deliver", "queue2")
MUT = set()

RINF, EV, HA, A0 = 109737.31568, 8065.543937, 27.211386, 5.29177211e-11
ME_U, HBAR, C, G, ME, U, ALPHA = (5.48579909e-4, 1.054571817e-34, 2.99792458e8, 6.6743e-11, 9.1093837e-31,
                                  1.6605391e-27, 7.2973526e-3)
TAU, B0, LINE, MUB = (2.4188843e-17, 2.350517e5, 4.135667696e-15, 0.46686448
                      )  # atom's beat s; T; one line, Wb; cm^-1 per T
ELL = (0.667e-9, 10.607e-6)
HOLE = (1.4e9, 5.4e7)  # lines on the README's hole (COMPARE-800)

L_E = 0.305
UNIVERSES = [
    # id, what it is, light, gravity, neutrons, sign, unit of the electron's charge, ruler, field, how sure, words
    ("x", "ours", 1, 1, 1, 1, 1, "none", "none", "exact", "It is the yardstick: every ruler at 1."),
    ("z", "twice the neutrons, no weak force", 1, 1, 2, 1, 1, "weak force", "none known", "no law",
     "No law of ours ties the weak force or the neutrons to anything in the bulk."),
    ("d", "half our gravity", 1, 0.5, 1, 1, 1, "gravity", "gravity", "exact",
     "Its place in the depth, 0.35 of the reach down, or its plane's own bend and push, half of ours."),
    ("e", "elements 1 to 240", L_E, 1, 1, 1, 1, "light's strength", "magnetism, one field with light",
     "exact as a tie; the amount not derived",
     ("Two least poles there pull 10.8 times as hard as here. What sets it: a plane 3.2 times as thick, or a"
      " weaker light in the bulk. By 729, if it holds, gravity too.")),
    ("c", "the sign turned", 1, 1, 1, -1, 1, "sign", "magnetism", "exact, on M's 694 and 767",
     "The bulk's lines read the other way there. Gravity can't tell it from us."),
    ("a", "twice the electrons", 0.25, 1, 1, 1, 0.5, "electron's charge", "magnetism, by the least step of charge",
     "deduced", "Half a charge step, or light a quarter as strong. Its element n is our 2n."),
    ("y", "elements 121 to 240", L_E, 1, 1, 1, 1, "light's strength", "as e(n)", "as e(n)", "One cell with e(n)."),
    ("b", "elements 241 to 360", 0.2, 1, 1, 1, 1, "light's strength", "as e(n), poles' pull 25 times", "as e(n)",
     "A plane five times as thick, or a weaker light in the bulk."),
    ("2b", "twice our gravity", 1, 2, 1, 1, 1, "gravity", "gravity", "exact",
     "The bulk's pull on matter is twice ours there."),
    ("2c", "twice our gravity, shells by the plain rule", 1, 2, 1, 1, 1, "gravity; law of shells",
     "gravity; none known", "exact; no law", "As 2b. No law of ours ties the law of shells to the bulk."),
    ("2P", "a longer Planck length", 1, 2, 1, 1, 1, "gravity", "gravity", "exact",
     "Twice our gravity, by its Planck length.")
]
REACH = {"d": 2.0, "2b": 0.5**0.5, "2c": 0.5**0.5,
         "2P": 2**0.5}  # each one's own reach over ours: 1/root(gravity x push)
SYM = dict(zip(range(21, 31), "Sc Ti V Cr Mn Fe Co Ni Cu Zn".split()))
COMMON = {2: 4, 11: 23, 12: 24, 21: 45, 22: 48, 23: 51, 24: 52, 25: 55, 26: 56, 27: 59, 28: 58, 29: 63, 30: 64}


# ---- the cells -----------------------------------------------------------------------------------------------------
def seats(l):
    return [(m, s) for s in (1, -1) for m in range(l, -l - 1, -1)]


def cells():
    """the 36 from the layout alone: rows 1 to 3 of 18 columns, d in 3 to 12, p in 13 to 18, helium drawn at 18"""
    out = [dict(no=1, row=1, col=2, name="1s", n=1, l=0, k=2, m=0, s=-1)]
    for n in (1, 2, 3):
        for l, first, last in ((2, 3, 12), (1, 13, 17 if "p six" not in MUT else 18)):
            if l == 1 and n > 1:
                continue
            for k, (m, s) in enumerate(seats(l)[:last - first + 1], 1):
                out.append(
                    dict(no=len(out) + 1,
                         row=n,
                         col=first + k - 1,
                         name="%d%s" % (n, "spd"[l]),
                         n=n,
                         l=l,
                         k=k,
                         m=m,
                         s=s))
    for c in out:
        c["nodes"] = c["n"] - c["l"] - 1
        c["kind"] = "shut" if c["nodes"] < 0 else "helium" if c["l"] == 0 else "3d"
        # with spin: j = l - 1/2 wants one step less than j = l + 1/2 (Dirac's radial number n - |kappa|)
        lo, hi = c["l"], c["l"] + 1
        c["share_hi"] = (c["l"] + 1 + c["m"] * c["s"]) / (2 * c["l"] + 1)  # how much of the seat is j = l + 1/2
        c["radial_lo_hi"] = (c["n"] - lo, c["n"] - hi)
    return out


def books():
    with open(os.path.join(D68, "CELLS-BOOKS-857.tsv"), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


# ---- pulls of another shape ----------------------------------------------------------------------------------------
def power(nu, l, k=2, h=0.01):
    """lowest levels in a pull whose potential goes as sign(nu) r^nu, one body, no spin"""
    x = np.arange(math.log(1e-6), math.log(60 if nu < 0 else 12), h)
    r, n = np.exp(x), len(x)
    d = diags([-1 / 12, 16 / 12, -30 / 12, 16 / 12, -1 / 12], [-2, -1, 0, 1, 2], shape=(n, n)) / h**2
    t = -0.5 * (d - 0.25 * identity(n))
    v = (l * (l + 1) if "no turning" not in MUT else l) / (2 * r * r) + math.copysign(1, nu) * r**nu
    s = diags(1 / r)
    sig = -0.8 if nu < 0 else 0.5
    return np.sort(eigsh((s @ t @ s + diags(v)).tocsc(), k=k, sigma=sig, which="LM", return_eigenvectors=False))


def box():
    z = {}
    for l in range(5):
        x, f, got = 0.5, lambda t, l=l: spherical_jn(l, t), []
        while len(got) < 3:
            if f(x) * f(x + 0.05) < 0:
                got.append(brentq(f, x, x + 0.05))
            x += 0.05
        for i, v in enumerate(got, 1):
            z["%d%s" % (i, "spdfg"[l])] = v
    return z


# ---- the ten in lines ----------------------------------------------------------------------------------------------
def ten(b, zeta, charge=1, field=1):
    """energies (cm^-1) of the ten 3d places in b tesla: zeta L.S + mu B (Lz + g Sz); each with its 2 mj"""
    out, sg = [], charge * field
    gs = 2.00231930
    for mj2 in range(-5, 6, 2):
        base = [(ml, s) for s in (1, -1) for ml in range(-2, 3) if 2 * ml + s == mj2]
        h = np.zeros((len(base), len(base)))
        for i, (m, s) in enumerate(base):
            h[i, i] = zeta * m * s / 2 + sg * MUB * b * (m + gs * s / 2)
            for j, (m2, s2) in enumerate(base):
                if s != s2 and abs(m - m2) == 1:
                    h[i, j] = zeta / 2 * math.sqrt(6 - m * m2)
        out += [(e, mj2) for e in np.linalg.eigvalsh(h)]
    return sorted(out)


def gap(b, zeta):
    e = [v for v, _ in ten(b, zeta)]
    return min(q - p for p, q in zip(e, e[1:]))


# ---- what the record holds -----------------------------------------------------------------------------------------
def rows(path):
    with open(path, encoding="utf-8") as f:
        return [x.rstrip("\n").split("\t") for x in f if x.strip() and not x.startswith("#")]


def level(path, conf, term, j=None):
    hits = [
        float(r[3].strip("[]")) for r in rows(path)
        if len(r) > 3 and r[0] == conf and r[1] == term and j in (None, r[2])
    ]
    if not hits:
        raise LookupError((path, conf, term, j))
    return hits[0]


def lowest(name, orbit):
    """the lowest row held of an orbit, any term and any J, from the listings fetched by M's word (868)"""
    with open(os.path.join(ROOT, "tables", "nist-levels", name + "_levels.csv"), encoding="utf-8") as f:
        got = [r for r in csv.reader(x for x in f if not x.startswith("#")) if r and r[0].endswith("." + orbit)]
    return min(float(r[4].strip("[]")) for r in got if r[4])


def ladders():
    ie = {}
    p = os.path.join(ROOT, "extracted", "archives", "method16-rp-b-data", "LADDER-H-Ar-I-III.tsv")
    for r in rows(p)[1:]:
        ie[(int(r[0]), int(r[2]))] = float(r[6]) / EV
    for r in rows(os.path.join(RP, "captures", "LADDER-K-Kr.tsv")):
        if r[0].isdigit():
            ie[(int(r[0]), int(r[1]))] = float(r[2])
    return ie


def walk():
    out = {}
    for r in rows(os.path.join(ROOT, "LOWDIN-WALK.tsv"))[1:]:
        out[(r[0], r[1], int(r[2]))] = {k: -float(v) for k, v in (p.split(":") for p in r[12].split(";"))}
    return out


def hosts(ie, wk):
    """row 3: how deep the empty 3d lies under the edge, where 4s lies, how far the outer electron is from it"""
    raw, q2 = lambda n: os.path.join(RAW, n + ".tsv"), lambda n: os.path.join(Q2, n + ".tsv")
    read = {
        11: (level(q2("NaI"), "2p6.3d", "2D", "5/2"), level(q2("NaI"), "2p6.4s", "2S")),
        12: (level(raw("MgI"), "3s3d", "1D"), level(raw("MgI"), "3s4s",
                                                    "3S")), 13: (level(q2("AlI"), "3s2.3d", "2D",
                                                                       "3/2"), level(q2("AlI"), "3s2.4s", "2S")),
        14: (level(raw("SiI_LS"), "3d", "1D*"), level(raw("SiI"), "3s23p4s", "3P°", "0")),
        15: (min(level(raw("PI"), "3d", t) for t in ("4F", "2P", "2F", "4D")), level(raw("PI"), "4s", "4P")),
        18: (level(raw("ArI"), "3d", "2[7/2]*"), level(raw("ArI"), "4s", "2[3/2]*", "2")),
        16: (lowest("SI", "3d"), lowest("SI", "4s")),
        17: (lowest("ClI", "3d"), lowest("ClI", "4s"))
    }
    out = {}
    for z, name in zip(range(11, 19), "Na Mg Al Si P S Cl Ar".split()):
        w = wk[("hf", "137.035999", z)]
        h = dict(name=name, edge=ie[(z, 0)], walk3d=w["3d"] * HA, walk4s=w["4s"] * HA)
        h["d3"], h["s4"] = ie[(z, 0)] - read[z][0] / EV, ie[(z, 0)] - read[z][1] / EV
        h["up"] = read[z][0] / EV
        n = math.sqrt(HA / 2 / h["d3"])
        h["width"] = (3 * n * n - (n - 1) * n) / 2 * A0 * 1e9  # an orbit with no node and this depth
        out[z] = h
    return out


def series(ie):
    """3d and 4s under the edge, by electrons lost, for 11 and for 19 electrons"""
    raw = lambda n: os.path.join(RAW, n + ".tsv")
    na = (level(os.path.join(Q2, "NaI.tsv"), "2p6.3d", "2D", "5/2"), level(os.path.join(Q2, "NaI.tsv"), "2p6.4s", "2S"))
    e11 = {
        0: (11, na[0], na[1]), 1: (12, level(raw("MgII"), "3d", "2D", "5/2"), level(raw("MgII"), "4s", "2S")),
        2: (13, level(raw("AlIII"), "3d", "2D"), level(raw("AlIII"), "4s", "2S")),
        3: (14, level(raw("SiIV"), "3d", "2D"), level(raw("SiIV"), "4s", "2S"))
    }
    sc = os.path.join(ROOT, "recovered", "ScIII_asd.tsv")
    e19 = {
        0: (19, level(raw("KI"), "3d", "2D"), 0.0), 1: (20, level(raw("CaII"), "3d", "2D", "3/2"), 0.0),
        2: (21, 0.0, level(sc, "3p6.4s", "2S")), 3: (22, 0.0, level(raw("TiIV"), "3p6.4s", "2S"))
    }
    out = {}
    for n, e in ((11, e11), (19, e19)):
        for q, (z, d, s) in e.items():
            lim = ie[(z, q)] if (z, q) in ie else 364093.1 / EV
            out[(n, q)] = (lim - d / EV, lim - s / EV)
    return out


def ground():
    spec = importlib.util.spec_from_file_location("lw1g", os.path.join(ROOT, "method", "members", "LW1-ground.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    tab = next(v for v in vars(m).values() if isinstance(v, dict) and 24 in v and len(v) > 100)
    out = {}
    for z in range(19, 31):
        q = [t for t in tab[z][1].replace("]", "] ").split() if t.startswith("3d")]
        out[z] = int(q[0][2:] or 1) if q else 0
        if "no exceptions" in MUT and z in (24, 29):
            out[z] -= 1
    return out


# ---- gravity between a nucleus and an electron, near and far -------------------------------------------------------
def nearer(r, ell):
    """by how much gravity on a flat plane with one bent direction is over Newton's at distance r (known law)"""
    if "newton only" in MUT:
        return 1.0
    x = r / ell
    f = lambda u: math.exp(-math.exp(u) * x) / (jv(1, math.exp(u))**2 + yv(1, math.exp(u))**2)
    top = math.log(60 / x) if x > 0 else 50
    val = quad(f, -14, top, limit=400, epsabs=0, epsrel=1e-6)[0]
    return 1 + 8 / (3 * math.pi**2) * val


def gravity_share(mass_u, g, ell, light=1.0, helium=False):
    """gravity's part in the depth of one place, as a share of that depth"""
    r = np.linspace(0.05, 12 if helium else 60, 60)
    p = r**2 * np.exp(-3.4 * r) if helium else r**6 * np.exp(-2 * r / 3)
    w = p / p.sum()
    f = np.array([nearer(x * A0 / light, ell) for x in r])
    pull = G * g * mass_u * U * ME / (HBAR * C * ALPHA * light)  # over the pull of one charge step
    return pull * float((w * f / r).sum()) / (0.9036 if helium else 1 / 18)


# ---- one electron in lines -----------------------------------------------------------------------------------------
def levels(gam, m, l0, star=None, nl=6, k=3, h=0.02, sig=-0.6):
    """lowest levels without spin, one electron round one charge, l = l0, l0 + 2, ...; star: l0's own shell number, if
    the core gives it one"""
    x = np.arange(math.log(1e-6), math.log(400.0), h)
    r, n = np.exp(x), len(x)
    d = diags([-1 / 12, 16 / 12, -30 / 12, 16 / 12, -1 / 12], [-2, -1, 0, 1, 2], shape=(n, n)) / h**2
    t, s = -0.5 * (d - 0.25 * identity(n)), diags(1 / r)
    b = [[None] * nl for _ in range(nl)]
    dia = 0.0 if "no swelling" in MUT else gam**2 / 8
    for i in range(nl):
        l = l0 + 2 * i
        le = star - 1 if (star and i == 0) else l
        c2 = (2 * l * l + 2 * l - 1 - 2 * m * m) / ((2 * l - 1) * (2 * l + 3))
        b[i][i] = s @ t @ s + diags(le * (le + 1) / (2 * r * r) - 1 / r + dia * r * r * (1 - c2))
        if i + 1 < nl:
            o = math.sqrt(((l + 1)**2 - m * m) * ((l + 2)**2 - m * m) / ((2 * l + 1) * (2 * l + 5))) / (2 * l + 3)
            b[i][i + 1] = b[i + 1][i] = diags(-dia * r * r * o)
    w = eigsh(bmat(b, format="csc"), k=k, sigma=sig, which="LM", return_eigenvectors=False)
    return np.sort(w) + gam * m / 2


def meet(depth_s, depth_o, l, flip):
    """the lines (atomic unit) at which an s place of depth_s (eV) meets the place l, m = -l of depth_o; flip: the s
    electron stands the other way"""
    ns, no = math.sqrt(HA / 2 / depth_s), math.sqrt(HA / 2 / depth_o)
    f = lambda q: (levels(q, -l, l, no, sig=-0.5 / no**2)[0] - levels(q, 0, 0, ns, sig=-0.5 / ns**2)[0] -
                   (q if flip else 0))
    return brentq(f, 1e-3, 0.6, xtol=1e-4)


# ---- the nucleus, by the drop --------------------------------------------------------------------------------------
class Drop:
    H, N, AL = 7.28897106, 8.0713181, 28.2957

    def __init__(self):
        ex = {}
        for r in rows(os.path.join(RP, "captures", "AME2020-TableI.tsv")):
            ex[(int(r[0]), int(r[1]))] = (float(r[4]) / 1000, r[6].strip())
        self.ex = ex
        ks = [k for k, v in ex.items() if v[1] == "M" and sum(k) >= 16]
        z, n = np.array(ks, float).T
        y = np.array([k[0] * self.H + k[1] * self.N - ex[k][0] for k in ks])
        self.p, res, _, _ = np.linalg.lstsq(self.cols(z, n).T, y, rcond=None)
        self.rms = math.sqrt(res[0] / len(y))

    @staticmethod
    def cols(z, n):
        a = z + n
        pair = (np.mod(z, 2) == 0) * 1.0 + (np.mod(n, 2) == 0) - 1
        return np.array([
            a, -(a**(2 / 3)), -z * (z - 1) / a**(1 / 3), -((n - z)**2) / a, (n - z)**2 / a**(4 / 3), pair / np.sqrt(a)
        ])

    def bind(self, z, n, q):
        w = self.p.copy()
        w[2] *= q
        return np.tensordot(w, self.cols(z, n), 1)

    def split(self, z, n, q):
        return q * self.p[2] * z * z / (2 * self.p[1] * (z + n))

    def life(self, z, n, q):
        a, e = z + n, float(self.AL + 0.75 * (1 - q) + self.bind(z - 2, n - 2, q) - self.bind(z, n, q))
        if e <= 0:
            return 999.0
        r, turn = 1.2 * ((a - 4)**(1 / 3) + 4**(1 / 3)), 2 * (z - 2) * 1.4399645 * q / e
        if turn <= r:
            return -22.0
        mu, x = 4 * (a - 4) / a * 931.494, r / turn
        w = math.sqrt(2 * mu * e) / 197.32698 * turn * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
        return math.log10(math.log(2) * 2 * r / (math.sqrt(2 * e / mu) * 2.998e23)) + 2 * w / math.log(10)

    def lasts(self, z, q):
        n = np.arange(max(1, int(0.4 * z)), int(2.5 * z) + 6, dtype=float)
        m = lambda d: d * (self.H - self.N - (1 - q)) - self.bind(z + d, n - d, q)
        for x in n[(m(0) <= m(1)) & (m(0) <= m(-1))]:
            if self.split(z, x, q) <= self.split(82, 126, 1) and self.life(z, x, q) > 17.5:
                return True
        return False

    def most(self, z):
        q = 1.0
        while self.lasts(z, q) and q < 20:
            q += 0.05
        return round(q - 0.05, 2)


# ---- sums ----------------------------------------------------------------------------------------------------------
def heavy(z, times):
    a = COMMON[z]
    return a if times == 1 or "neutrons once" in MUT else z + times * (a - z)


def mass_shift(z, times):
    """share by which a place lies deeper for the nucleus's weight, against ours (the plain part)"""
    return ME_U * (1 / heavy(z, 1) - 1 / heavy(z, times))


def helium_shift():
    """the depth of helium's second seat with 4 neutrons for 2: weight (READ masses; the mixed part <p1.p2> = 0.15907 and
    the density at the nucleus recalled), then size (radii 1.678 and 2.068 fm, recalled)"""
    m4, m6 = 4.002603 - 2 * ME_U, 6.018886 - 2 * ME_U
    w = ME_U * (1 / m4 - 1 / m6) * (0.903724 + 0.159069)  # hartree
    size = 2 * math.pi / 3 * 2 * (2 * 1.810429 - 8 / math.pi) * (2.068**2 - 1.678**2) * 1e-30 / A0**2
    return w / 0.903570, w * HA / EV**-1, size * 6.5796839e9  # share; cm^-1; MHz


def torn(depth_au, r2):
    """growth rate (1/s) of a sky that pulls the place open: the barrier's top falls to the place"""
    f = lambda h: 1.5 * h**(2 / 3) - depth_au - r2 * h * h / 2
    return brentq(f, 1e-6, 0.03 if depth_au < 0.1 else 0.9) / TAU


def over_fit(rate, ell):
    x = rate * ell / C
    return math.sqrt(1 + x * x) - 1 if x > 1e-6 else x * x / 2


def compute():
    o = dict(cells=cells(), books=books(), ie=ladders(), walk=walk(), ground=ground())
    o["hosts"], o["series"] = hosts(o["ie"], o["walk"]), series(o["ie"])
    o["power"] = {nu: [power(nu, l)[:2] for l in (0, 1, 2)] for nu in (-1, 1, 2, 4)}
    o["box"] = box()
    na = os.path.join(Q2, "NaI.tsv")
    o["split"] = level(na, "2p6.3d", "2D", "5/2") - level(na, "2p6.3d", "2D", "3/2")
    o["zeta"] = o["split"] / 2.5
    if "no spin tie" in MUT:
        o["zeta"] = 0.0
    width = 1 / (2 * math.pi * 19.5e-9) / 2.99792458e10  # natural width, cm^-1; life 19.5 ns, recalled
    o["apart"] = brentq(lambda b: gap(b, o["zeta"] or -0.02) - width, 1e-6, 5e-3) if o["zeta"] else 0
    o["even"] = brentq(lambda b: MUB * b - abs(o["split"]), 1e-3, 1)  # lines as strong as the 4 + 6
    d3 = o["hosts"][11]["d3"]
    o["share"], o["share he"] = {}, {}
    for u in UNIVERSES:
        k = REACH.get(u[0], 1) if "own reach" not in MUT else 1
        o["share"][u[0]] = [
            gravity_share(24 if u[0] == "a" else 35 if u[0] == "z" else 23, u[3], ell * k, u[2]) for ell in ELL
        ]
        o["share he"][u[0]] = [gravity_share(6 if u[0] == "z" else 4, u[3], ell * k, u[2], True) for ell in ELL]
    o["planck"] = o["hosts"][11]["width"] * 1e-9 / 1.616255e-35
    o["he z"] = helium_shift()
    o["1s in lines"] = levels(1.0, 0, 0, sig=-0.4)[0], levels(1.0, -1, 1, sig=0.0)[0]
    under = lambda q: levels(q, -2, 2, sig=-0.2)[0] - levels(q, 0, 0, sig=-0.6)[1]
    o["2d opens"] = brentq(under, 0.02, 0.3, xtol=1e-4)
    k3d, ca = o["ie"][(19, 0)] - 21534.68 / EV, o["ie"][(20, 0)]
    lv = lambda c, t, j: level(os.path.join(RAW, "CaI.tsv"), c, t, j) / EV
    o["na meets"] = meet(o["hosts"][11]["s4"], d3, 2, False)
    o["k meets"] = meet(o["ie"][(19, 0)], k3d, 2, False), meet(o["ie"][(19, 0)], o["ie"][(19, 0)] - 13042.896 / EV, 1,
                                                               False)
    o["ca meets"] = meet(ca, ca - lv("3d4s", "3D", "1"), 2, True), meet(ca, ca - lv("4s4p", "3P°", "0"), 1, True)
    near = lambda t: [
        math.sqrt(n * LINE / (4 * math.pi * t)) if "flat spread" not in MUT else n * LINE / t for n in HOLE
    ]
    o["near"] = {
        k: near(t)
        for k, t in (("ten apart", o["apart"]), ("4 + 6 gone", o["even"]), ("calcium", o["ca meets"][0] * B0),
                     ("2d", o["2d opens"] * B0), ("helium", 0.711 * B0))
    }
    # how old a sky is that holds so many lines all through (their energy alone, thinning as it grows)
    o["sky"] = [1 / (2 * math.sqrt(8 * math.pi * G / 3 * (t * B0) ** 2 / (2 * 1.25663706e-6) / C**2))
                for t in (o["ca meets"][0], 0.711)]
    r3, rh = torn(d3 / HA, 126.0), torn(o["ie"][(2, 0)] / HA, 1.19)
    o["torn"] = [over_fit(r3, e) for e in ELL], [over_fit(rh, e) for e in ELL]
    turn = 2 * math.pi * 27 * TAU
    o["one turn"] = [math.sqrt(1 + (math.pi * e / C / turn)**2) for e in ELL], turn
    dr = Drop()
    o["drop"] = dr.rms, max(z for z in range(3, 100) if all(dr.lasts(y, 1.0) for y in range(3, z + 1)))
    o["drop"] += (all(dr.lasts(z, 0.65) for z in range(3, 121)), all(dr.lasts(z, L_E) for z in range(121, 241)))
    o["most"] = {z: dr.most(z) for z in list(range(11, 19)) + list(range(21, 31))}
    # order lost: relativity's part grows as light squared (first order), from the walk at our c and at c endless
    o["order"] = {}
    for z in (21, 22, 23):
        a, b = o["walk"][("hf", "137.035999", z)], o["walk"][("hf", "inf", z)]
        o["order"][z] = math.sqrt((b["3d"] - b["4p"]) / ((b["3d"] - a["3d"]) - (b["4p"] - a["4p"])))
    o["first"] = {}
    for z in range(21, 31):
        for k in range(1, o["ground"][z] + 1):
            o["first"].setdefault(k, z)
    ev = [z for z in range(22, 31, 2)]
    o["a steps"] = [o["ground"][z] - (o["ground"][z - 2] if z > 22 else 0) for z in ev]
    o["table"] = table(o)
    return o


# ---- the table -----------------------------------------------------------------------------------------------------
def table(o):
    out = []
    d3, w3 = o["hosts"][11]["d3"], o["hosts"][11]["width"]
    mg, wmg = o["hosts"][12]["d3"], o["hosts"][12]["width"]
    he, whe = o["ie"][(2, 0)], 0.929472 * A0 * 1e9
    for uid, what, light, g, nt, sign, unit, ruler, field, sure, words in UNIVERSES:
        if uid == "e" and "light once" in MUT:
            scale = light
        else:
            scale = light**2
        for c in o["cells"]:
            r = dict(universe=uid,
                     cell=c["no"],
                     name=c["name"],
                     m=c["m"],
                     spin="+1/2" if c["s"] > 0 else "-1/2",
                     row=c["row"],
                     column=c["col"],
                     steps=c["nodes"])
            chart = "yes"
            if uid in "yb" and len(uid) == 1:
                chart = "no: its own stretch has no such row; its universe has"
            elif uid == "a" and c["row"] == 1:
                chart = "no: it has no hydrogen, so nothing asks for the first row's"
            elif uid == "c":
                chart = "yes, turned left for right and top for bottom"
            r["chart asks"] = chart
            blank = dict(host="",
                         depth_eV="",
                         depth_status="",
                         width_nm="",
                         width_status="",
                         against_ours="",
                         against_status="",
                         gravity_share="",
                         no_lines_cm1="",
                         in_lines="",
                         own_element="",
                         own_eV="",
                         own_status="",
                         first_filled="")
            r.update(blank)
            if c["kind"] == "shut":
                r["state"] = "shut"
                far = "one step" if c["nodes"] == -1 else "two steps"
                turn = ("it can't lie under the first s in any pull toward the middle"
                        if c["row"] == 1 else "it would open with a pull that grows as the distance")
                lines = ""
                if c["no"] in TURNS and uid != "a":
                    lines = "; no lines open it, but in strong ones the atom's own %s takes its turn" % TURNS[c["no"]][0]
                r["reason"] = "l is %s over what the pull allows; %s%s" % (far, turn, lines)
                out.append(r)
                continue
            r["gravity_share"] = "%.1e; %.1e" % tuple(o["share he" if c["kind"] == "helium" else "share"][uid])
            if c["kind"] == "helium":
                r.update(state="filled, drawn elsewhere",
                         host="helium" if uid != "a" else "its element 1",
                         depth_eV=round(he * scale, 4),
                         width_nm=round(whe / light, 4),
                         in_lines=c["s"],
                         depth_status="READ" if scale == 1 else "exact scaling of READ",
                         width_status="recalled" if light == 1 else "exact scaling of recalled",
                         own_element=("anti-" if uid == "c" else "") + ("He" if uid != "a" else "a(1)"),
                         own_eV=round(he * scale, 4),
                         own_status="READ" if scale == 1 else "exact scaling of READ",
                         first_filled="He" if uid != "a" else "a(1)",
                         reason=("helium's" if uid != "a" else "its element 1's") +
                         " second electron is here; the chart draws it last in the row")
            else:
                k, z = c["k"], 20 + c["k"]
                hd, hw, hn = (d3, w3, "sodium") if uid != "a" else (mg, wmg, "its element 6 (as magnesium)")
                own = o["ie"][(z, 2)] * scale
                r.update(state="real, empty in row 3",
                         host=hn,
                         depth_eV=round(hd * scale, 4),
                         width_nm=round(hw / light, 3),
                         depth_status="READ" if scale == 1 else "exact scaling of READ",
                         width_status="computed",
                         no_lines_cm1=round(o["zeta"] * c["m"] * c["s"] / 2 * light**4, 6),
                         in_lines=(c["m"] + c["s"]) * (sign if "one turn" in MUT else 1),
                         own_element=("anti-" if uid == "c" else "") + SYM[z],
                         own_eV=round(own, 3),
                         own_status="READ" if scale == 1 else "exact scaling of READ",
                         first_filled=SYM[o["first"][k]],
                         reason="4s fills first; %s fills it one row down, and first of all with two electrons lost" %
                         SYM[z])
                if uid == "a":
                    r["reason"] = "4s fills first there too; its elements 11 to 15 fill the ten, by 2, 3, 1, 2 and 2"
                    if z % 2:
                        r.update(own_element="none: its elements are our even ones", own_eV="", own_status="")
                    else:
                        r["own_element"] = "a(%d), our %s" % (z // 2, SYM[z])
                    r["first_filled"] = "a(%d)" % next(y // 2 for y in range(22, 31, 2) if o["ground"][y] >= k)
                if uid == "2c":
                    r["first_filled"] = SYM[z]
            sh = scale - 1
            if nt == 2:
                sh = o["he z"][0] if c["kind"] == "helium" else mass_shift(11, 2)
                r["against_status"] = "computed, the plain part" if c["kind"] != "helium" else "computed"
                if c["kind"] == "3d":
                    r["own_eV"] = round(o["ie"][(20 + c["k"], 2)] * (1 + mass_shift(20 + c["k"], 2)), 5)
                    r["own_status"] = "READ, with the plain part of the shift"
                else:
                    r["own_eV"] = round(he * (1 + sh), 5)
                r["depth_eV"] = round((he if c["kind"] == "helium" else d3) * (1 + sh), 6)
                r["depth_status"] = "READ, with the computed shift"
            elif sh:
                r["against_status"] = "exact, slow electrons"
            else:
                r["against_status"] = "exact" if uid in "xc" else "exact but for gravity's share"
            r["against_ours"] = "%.3g" % sh if sh else "0"
            if uid in ("2b", "2c", "2P"):
                r["reason"] += ("; as built its sky falls in within a thousandth of a turn or 15 turns; "
                                "this holds if its push fits")
            out.append(r)
    return out


# (Q2) the seats whose turn a real orbit takes in strong lines: whose, in which atom, from what tesla, where it is read
TURNS = {
    12: ("2p", "helium", 1.7e5, "physics/9910017"),
    2: ("3d", "lithium", 5.1e5, "physics/9910017"),
    17: ("3d", "beryllium", 2.2e5, "physics/0009004")
}

COLS = ("universe cell name m spin row column steps state chart_asks host depth_eV depth_status width_nm width_status"
        " against_ours against_status gravity_share no_lines_cm1 in_lines own_element own_eV own_status first_filled"
        " reason").split()

RULERS = [
    dict(ruler="gravity",
         moves="the 11, by 2e-38 to 2e-34 of their depth; to 6e-19 at the map's strong edge",
         law=("share of the depth goes as gravity x the nucleus's "
              "weight / light's strength; nearer than the reach only the bulk's own gravity counts"),
         state="none",
         sure="computed"),
    dict(ruler="its plane's push",
         moves="none",
         law="only through how long the sky stands, and how fast it grows",
         state=(
             "over the fit by {t0:.0e}; {t1:.0f} times: 3d is torn open, helium's seat at {h0:.0e}; {h1:.0f}. With our"
             " push and gravity over {g0:.7f}; {g1:.0f} times: the sky is gone before one turn"),
         sure="estimate"),
    dict(ruler="how alike the two sides",
         moves="as gravity",
         law="through gravity alone, 2t/(1 + t)",
         state="none",
         sure="exact"),
    dict(ruler="the walls' push", moves="as gravity", law="through gravity alone", state="none", sure="exact"),
    dict(ruler="the lightest wall",
         moves="none",
         law="nothing, until a jump ends all at once",
         state="none",
         sure="exact"),
    dict(ruler="light's strength",
         moves="the 11",
         law="depth L^2, width 1/L, the ten's 4 + 6 L^4, lines per area L^2",
         state=("up: the ten's own elements stop lasting at {m0:.1f} to {m1:.1f} (the record's rule: 2.5 to 3.6); from"
                " {o0:.1f} on scandium's last electron would skip 3d. Down: none"),
         sure="exact; the states estimate"),
    dict(ruler="magnetism: filling, poles' pull, a pole's weight",
         moves="none by themselves",
         law="they go along with gravity and light",
         state="none",
         sure="exact"),
    dict(ruler="magnetism: lines through its own sky",
         moves="the 11; the 25 have nothing that could move",
         law="(m + 2s) x 5.8e-5 eV a tesla, then the orbits shrink",
         state=("{a:.1e} T: all ten apart; {e:.2f} T: the 4 + 6 gone; 1.4e4 T: calcium's outer electron goes over to"
                " 3d (READ, PMC12573758; this script's rough model {c:.1e}); {d:.1e} T: hydrogen's 3d under its 2s;"
                " 1.7e5 T: helium's seat empties, its own 2p fills; 2.2e5 T: beryllium's 3d fills;"
                " 5.1e5 T: lithium's (READ)"),
         sure="computed, but where READ"),
    dict(ruler="magnetism: the angle of a pole's charge",
         moves="none",
         law="nothing in an atom without a pole",
         state="none",
         sure="exact"),
    dict(ruler="electron's charge",
         moves="the 11",
         law="with a charge step of 1/k element n is our k n, light 1/k^2",
         state="at 1/2: five of the ten lose their own element, the first row's 16 aren't asked for",
         sure="exact"),
    dict(ruler="weak force",
         moves="none",
         law="the neutrons it lets stay shift the 11 by 3 to 54 parts in a million",
         state="none",
         sure="computed"),
    dict(ruler="sign",
         moves="none",
         law="charge and lines turn together, so each place reads the same",
         state="none",
         sure="exact"),
    dict(ruler="law of shells",
         moves="two: the ten's 5th and 10th",
         law="with our exceptions chromium and copper fill them, without manganese and zinc",
         state="none",
         sure="READ")
]


def rulers(o):
    f = dict(t0=o["torn"][0][0],
             t1=o["torn"][0][1],
             h0=o["torn"][1][0],
             h1=o["torn"][1][1],
             g0=o["one turn"][0][0],
             g1=o["one turn"][0][1],
             o0=o["order"][21],
             a=o["apart"],
             e=o["even"],
             c=o["ca meets"][0] * B0,
             d=o["2d opens"] * B0,
             m0=min(o["most"][z] for z in range(21, 31)),
             m1=max(o["most"][z] for z in range(21, 31)))
    return [{k: v.format(**f) if k == "state" else v for k, v in r.items()} for r in RULERS]


# (Q2) what a picture with a slider of lines needs; the closed form and hydrogen's depths are the second reader's,
# the last two of 2s from CHECK-MAP36-864.md
LINES = dict(
    tesla=[1e-4, 1e6],
    ten_cm1="-z/4 + x j +- sqrt(x^2 + 2 x j z + 6.25 z^2)/2; one level at each end of j",
    x_per_tesla=MUB,
    z_cm1=-0.0199,
    j=[-2.5, -1.5, -0.5, 0.5, 1.5, 2.5],
    marks=[
        dict(tesla=7.3e-4, what="all ten apart"),
        dict(tesla=0.107, what="the 4 + 6 gone"),
        dict(tesla=1.4e4, what="calcium's outer electron goes over to 3d (READ)"),
        dict(tesla=1e5, what="the strongest lines of white dwarfs (READ, search extract)"),
        dict(tesla=1.7e5, what="helium's seat empties; its own 2p fills (READ)"),
        dict(tesla=1e9, what="neutron stars, up to here (READ, search extract)")
    ],
    hydrogen_eV=dict(columns=["tesla", "1s", "2p", "3d", "4f", "2s"],
                     rows=[[2.35e2, 13.62, 3.43, 1.55, 0.90, 3.41], [2.35e3, 13.74, 3.67, 1.88, 1.30, 3.53],
                           [7.05e3, 14.01, 4.15, 2.46, 1.88, 3.73], [1.41e4, 14.40, 4.77, 3.10, 2.46, 3.91],
                           [2.87e4, 15.17, 5.80, 4.05, 3.31, 4.05], [4.70e4, 16.07, 6.82, 4.93, 4.08, 4.05],
                           [9.40e4, 18.08, 8.74, 6.56, 5.50, 4.06], [1.67e5, 20.65, 10.88, 8.33, 7.05, 4.21],
                           [2.25e5, 22.34, 12.21, 9.43, 8.01, 4.33], [5.06e5, 28.47, 16.80, 13.22, 11.32, 4.78],
                           [7.05e5, 31.69, 19.14, 15.16, 13.01, 4.97]]))


def write(o):
    with open(os.path.join(D68, "CELLS-864.tsv"), "w", encoding="utf-8") as f:
        f.write("\t".join(COLS) + "\n")
        for r in o["table"]:
            f.write("\t".join(str(r[c.replace("_", " ") if c == "chart_asks" else c]) for c in COLS) + "\n")
    un = [
        dict(id=u[0],
             what=u[1],
             light=u[2],
             gravity=u[3],
             neutrons=u[4],
             sign=u[5],
             charge_step=u[6],
             leaves_ours_at=u[7],
             carried_by_field=u[8],
             how_sure=u[9],
             words=u[10],
             reach=REACH.get(u[0], 1),
             gravity_share=o["share"][u[0]],
             width_in_own_planck_lengths=o["planck"] / u[2] / math.sqrt(u[3])) for u in UNIVERSES
    ]
    static = [
        dict(cell=c["no"],
             row=c["row"],
             column=c["col"],
             name=c["name"],
             m=c["m"],
             two_s=c["s"],
             steps=c["nodes"],
             group=("shut by a law"
                    if c["kind"] == "shut" else "filled, drawn elsewhere" if c["kind"] == "helium" else "real, empty"),
             lines_can_open=False,
             turn_taken=dict(zip(("by", "atom", "from_tesla", "read"), TURNS[c["no"]])) if c["no"] in TURNS else None)
        for c in o["cells"]
    ]
    st = {
        u["id"]: [{
            k: r[k]
            for k in ("cell", "state", "chart asks", "host", "depth_eV", "depth_status", "width_nm", "width_status",
                      "against_ours", "against_status", "no_lines_cm1", "in_lines", "own_element", "own_eV",
                      "own_status", "first_filled", "reason")
        } for r in o["table"] if r["universe"] == u["id"]]
        for u in un
    }
    js = dict(item=864,
              words="36 cells as a chart, a universe to pick, each cell's state and number",
              cells=static,
              universes=un,
              states=st,
              rulers=rulers(o),
              lines=LINES,
              row3={
                  h["name"]: {k: round(v, 4) if isinstance(v, float) else v
                              for k, v in h.items()}
                  for h in o["hosts"].values()
              },
              by_charge={"%d electrons, %d lost" % k: [round(x, 3) for x in v]
                         for k, v in o["series"].items()})
    with open(os.path.join(HERE, "data", "cells_864.json"), "w", encoding="utf-8") as f:
        json.dump(js, f, ensure_ascii=False, indent=1)
        f.write("\n")


# ---- checks --------------------------------------------------------------------------------------------------------
def checks(o):
    r, cs = [], o["cells"]
    ok = len(cs) == 36 and all((int(b["period"]), int(b["group"]), b["subshell"], int(b["ml"]),
                                b["ms"][0]) == (c["row"], c["col"], c["name"], c["m"], "+" if c["s"] > 0 else "-")
                               for b, c in zip(o["books"], cs))
    r.append(("k1", "the 36 agree with the seated list, seat for seat", ok))
    n = [c["nodes"] for c in cs]
    miss = [c["name"] for c in cs if c["kind"] == "shut" and c["radial_lo_hi"][0] == 0]
    r.append(("k2", "steps short: two %d, one %d; with spin the least one needs no step but the wrong hand in %s" %
              (n.count(-2), n.count(-1), sorted(set(miss))), (n.count(-2), n.count(-1)) == (10, 15) and
              set(miss) == {"1p", "2d"}))
    pw, bx = o["power"], o["box"]
    diff = {nu: pw[nu][2][0] - pw[nu][0][1] for nu in pw}
    never = all(pw[nu][0][0] < pw[nu][1][0] < pw[nu][2][0] for nu in pw)
    r.append(("k3", "first d less second s: r^-1 %.4f, r %.3f, r^2 %.5f, r^4 %.3f; box %.3f and %.3f; first s always"
              " lowest: %s" % (diff[-1], diff[1], diff[2], diff[4], bx["1d"], bx["2s"], never), abs(diff[2]) < 1e-4 and
              diff[-1] > 0.05 and diff[1] > 0 and diff[4] < 0 and bx["1d"] < bx["2s"] and never))
    z = o["zeta"]
    e0 = [round(v, 7) for v, _ in ten(0, z)]
    pairs = sorted({round(z * c["m"] * c["s"] / 2, 7) for c in cs if c["kind"] == "3d"})
    r.append(
        ("k4", "no lines: %s at a level, %.3f cm^-1 apart, seats in %d pairs; all apart by a width from %.1e T, 4 + 6"
         " gone at %.3f T" % (sorted(e0.count(v) for v in set(e0)), o["split"], len(pairs), o["apart"], o["even"]),
         sorted(e0.count(v) for v in set(e0)) == [4, 6] and len(pairs) == 5 and gap(1.0, z) > 1e-3 and
         5e-4 < o["apart"] < 1e-3))
    h = o["hosts"]
    r.append(("k5", "3d in row 3, eV: %s; 4s: %s; walk: %s" %
              (" ".join("%s %s" % (v["name"], "%.3f" % v["d3"] if v["d3"] else "-")
                        for v in h.values()), " ".join("%.3f" % v["s4"] if v["s4"] else "-"
                                                       for v in h.values()), " ".join("%.2f" % v["walk3d"]
                                                                                      for v in h.values())),
              abs(h[11]["d3"] - 1.5221) < 2e-4 and all(v["d3"] < v["s4"] for v in h.values() if v["d3"]) and
              all(v["walk3d"] < v["walk4s"] for v in h.values()) and abs(h[16]["d3"] - 1.944) < 1e-3 and
              abs(h[17]["s4"] - 4.046) < 1e-3))
    s = o["series"]
    sg = {k: v[0] > v[1] for k, v in s.items()}
    r.append(("k6", "3d; 4s by electrons lost: %s" % "  ".join("%d/%d %.2f %.2f" % (*k, *v) for k, v in s.items()),
              all(sg[(e, q)] == (q >= 2) for e in (11, 19) for q in range(4))))
    third = [o["ie"][(z_, 2)] for z_ in range(21, 31)]
    r.append(("k7", "the ten's own numbers: %s eV" % " ".join("%.2f" % v for v in third), len(set(third)) == 10 and
              [i for i in range(1, 10) if third[i] < third[i - 1]] == [5]))
    t = {(q["universe"], q["cell"]): q for q in o["table"]}
    r.append(("k8", "e(n)'s 3d in sodium: %.4f eV, %.2f nm; its 4 + 6 %.1e of ours" %
              (t[("e", 27)]["depth_eV"], t[("e", 27)]["width_nm"], L_E**4),
              abs(t[("e", 27)]["depth_eV"] / t[("x", 27)]["depth_eV"] - L_E**2) < 1e-4 and
              abs(t[("e", 27)]["width_nm"] * L_E - t[("x", 27)]["width_nm"]) < 1e-3))
    ms = mass_shift(11, 2)
    r.append(("k9",
              "z(n): sodium's 3d deeper by %.2e, %.3f cm^-1, %.1f GHz; helium's seat by %.2e, %.1f cm^-1, its size %.0f"
              " MHz back" % (ms, ms * h[11]["d3"] * EV, ms * h[11]["d3"] * EV * 29.9792, *o["he z"]),
              8.0e-6 < ms < 8.3e-6 and 5.3e-5 < o["he z"][0] < 5.5e-5 and 14 < o["he z"][2] < 17))
    g = o["share"]
    r.append(
        ("k10", "gravity's share of the depth: ours %.1e; %.1e, d(n) %.1e; %.1e, d less ours %.1e; %.1e; far %.4f, near"
         " %.4f" % (*g["x"], *g["d"], g["d"][0] - g["x"][0], g["d"][1] - g["x"][1],
                    (nearer(30.0, 1.0) - 1) * 900 * 1.5, nearer(1e-3, 1.0) * 1e-3 * 3 * math.pi / 4),
         g["x"][0] < 1e-37 and abs(g["d"][1] / g["x"][1] - 1) < 1e-3 and g["d"][0] / g["x"][0] < 0.9 and
         abs((nearer(30.0, 1.0) - 1) * 1350 - 1) < 0.05))
    f = o["1s in lines"]
    r.append(
        ("k11", "fixtures %.6f %.6f; 2d's first seat under 2s at %.3f = %.2e T; sodium's 3d under 4s %.1e T; potassium"
         " 3d, 4p %.1e, %.1e; calcium 3d, 4p %.2e, %.2e" % (*f, o["2d opens"], o["2d opens"] * B0, o["na meets"] * B0,
                                                            *(v * B0 for v in o["k meets"]), *(v * B0
                                                                                               for v in o["ca meets"])),
         abs(f[0] + 0.331169) < 2e-5 and abs(f[1] - 0.043403) < 2e-5 and 0.11 < o["2d opens"] < 0.13 and
         0.9e4 < o["ca meets"][0] * B0 < 1.3e4 and abs(o["ca meets"][0] / o["ca meets"][1] - 1) < 0.1))
    r.append(
        ("k12", "from the README's hole: %s; a sky so full of lines is %.0f s old (calcium), %.0f s (helium)" %
         ("; ".join("%s %.1e, %.1e m" % (k, *v) for k, v in o["near"].items()), *o["sky"]),
         1e-2 < o["near"]["ten apart"][0] < 4e-2 and 1e-6 < o["near"]["helium"][0] < 3e-6 and 5e5 < o["sky"][0] < 1.2e6))
    r.append(
        ("k13", "torn open over the fit by %.0e; %.0f (3d), %.0e; %.0f (helium's); no time for one turn (%.1e s) from"
         " gravity %.7f; %.0f" % (*o["torn"][0], *o["torn"][1], o["one turn"][1], *o["one turn"][0]),
         o["torn"][0][0] < o["torn"][1][0] and 1 < o["one turn"][0][0] < 1.00001 and 20 < o["one turn"][0][1] < 35))
    m = o["most"]
    r.append(
        ("k14", "drop %.2f MeV; all to %d last at our light, to 120 at 0.65 %s, 121 to 240 at 0.305 %s; the ten to %s;"
         " row 3 to %s; order lost from %.1f" %
         (*o["drop"], [m[z_]
                       for z_ in range(21, 31)], [m[z_]
                                                  for z_ in range(11, 19)], o["order"][21]), o["drop"][1] == 82 and
         o["drop"][2] and o["drop"][3] and 1.5 < min(m[z_] for z_ in range(21, 31)) < 2 and 2.8 < o["order"][21] < 3.5))
    fr = [SYM[o["first"][k]] for k in range(1, 11)]
    r.append(("k15", "first filled by %s; plain rule moves %s; a(n) fills %s" %
              (" ".join(fr), [k for k in range(1, 11) if SYM[20 + k] != fr[k - 1]], o["a steps"]),
              [k for k in range(1, 11) if SYM[20 + k] != fr[k - 1]] == [5, 10] and o["a steps"] == [2, 3, 1, 2, 2]))
    turn = -1 if "one turn" in MUT else 1
    both = max(abs(p[0] - q[0]) for p, q in zip(ten(0.05, z), ten(0.05, z, -1, -1 * turn)))
    same = [p[1] for p in ten(0.05, z)] == [q[1] for q in ten(0.05, z, -1, -1 * turn)]
    alone = [p[1] for p in ten(0.05, z)] == [-q[1] for q in ten(0.05, z, -1, 1)]
    r.append(("k16",
              "charge and lines both turned: the ten differ by %g, same order %s; charge alone: order turned over %s" %
              (both, same, alone), both < 1e-12 and same and alone))
    num = {u[0]: [q for q in o["table"] if q["universe"] == u[0] and q["depth_eV"] != ""] for u in UNIVERSES}
    r.append(("k17", "%d rows; with a number: %s" % (len(o["table"]), sorted({len(v)
                                                                              for v in num.values()})),
              len(o["table"]) == 396 and {len(v)
                                          for v in num.values()} == {11} and
              [c["no"] for c in cs if c["kind"] == "shut" and c["m"] == c["l"]] == [2, 7, 12, 15, 17, 22]))
    return r


def selftest():
    r = checks(compute())
    for tag, text, ok in r:
        print("[%s] %s %s" % ("ok" if ok else "FAIL", tag, text))
    print("selftest: %d/%d" % (sum(x[2] for x in r), len(r)))
    return all(x[2] for x in r)


def mutants():
    """p six: helium not on 1p's sixth seat.  no spin tie: no 4 + 6.  light once: depth goes as light, not its square.
    newton only: no nearer law.  own reach: d(n) keeps our reach.  no swelling: the orbit's shrinking left out.
    one turn: the sign without the lines.  neutrons once: z(n) with ours.  no exceptions: chromium and copper by
    the plain rule.  no turning: the turning's own push halved.  flat spread: the hole's lines don't thin as a ball's"""
    n = 0
    for name, tag in (("p six", "k1"), ("no spin tie", "k4"), ("light once", "k8"), ("newton only", "k10"),
                      ("own reach", "k10"), ("no swelling", "k11"), ("one turn", "k16"), ("neutrons once", "k9"),
                      ("no exceptions", "k15"), ("no turning", "k3"), ("flat spread", "k12")):
        MUT.add(name)
        try:
            bad = [x[0] for x in checks(compute()) if not x[2]]
        except Exception as e:  # a broken copy may also stop
            bad = [tag, type(e).__name__]
        MUT.clear()
        n += tag in bad
        print("[%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, " ".join(bad)))
    print("mutants: %d/11" % n)
    return n == 11


if __name__ == "__main__":
    if "--write" in sys.argv:
        write(compute())
        sys.exit(0)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
