#!/usr/bin/env python3
"""neutron_866.py -- why it is the neutron that asks (item 866, 1).  Beside NEUTRON-866.md; writes NEUTRON-866.tsv.

Own code; from the record only tables are read: AME2020 Table I, the CIAAW isotopes (repository); and the lives cut
from NUBASE2020 (data/neutron_866_lives.txt).
  n1  exact     what each part of an atom carries under each known field; a neutral atom's charge under the Z is -N/2
  n2  exact     N = (heavies - lights) - (electric charge) for atoms, ions, muonic atoms, antiatoms; where it fails
  n3  exact     the sums that a charge has to pass before it can have a field of its own, with and without the partner
  n4  exact     which charges tell z(n) from x(n), and in what the decay carries the count off
  n5  read      z(n)'s light nuclei: held against every split in two; their beta energies and lives
  n6  computed  own drop: what the heavy ones ask, by a cheaper excess or by firmer binding; their beta energies
  n7  computed  the ways: weak force's reach; lighter neutron = heavier electron = constant isospin field; neutrino
  n8  estimate  if the neutrino is its own opposite, pairs of neutrons go; what a hot start leaves of heavy neutrinos
  n9  computed  limits on a field of the count, against gravity
  n10 estimate  what a field of the count, or the neutrino's partner, is on our plane if it leaks in as gravity does
  n11 computed  one amount alone: a cheaper excess with the weak force left on; the steadiest atoms then
  n12 computed  what comes back through the bulk from a field that is heavy on our plane; the stock; hydrogen's margin
Labels READ in the page.  Pairs: smallest, largest l.  python3.11, numpy, scipy, sympy.  [--selftest | --mutants | --tsv]
"""
import math
import os
import random
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/Claude-Method-Works"
NUB = os.path.join(HERE, "data", "neutron_866_lives.txt")
HYD, NEU, ME = 7.28897106, 8.0713181, 0.51099895                    # MeV: hydrogen's, neutron's excess; electron
YEAR, HBC_EVM, C = 3.156e7, 1.973269804e-7, 2.99792458e8            # s; eV m; m/s
ELL = (0.667e-9, 10.607e-6)
GU2 = 6.6743e-11 * 1.66053907e-27**2 / (1.054571817e-34 * C)        # gravity between two units of weight, as alpha
MPL = 2.435e18                                                       # GeV, reduced
MUT = None
HEAVY = 35e6                                                         # eV: a neutrino over every beta energy here


def mu(name):
    return MUT == name


# ---------------------------------------------------------------------------------------------- parts of an atom
# (electric charge, isospin's third part, heavy number, light number, count of electron-kind only)
PART = {"up": (F(2, 3), F(1, 2), F(1, 3), F(0)), "down": (F(-1, 3), F(-1, 2), F(1, 3), F(0)),
        "electron": (F(-1), F(-1, 2), F(0), F(1)), "muon": (F(-1), F(-1, 2), F(0), F(1)),
        "neutrino": (F(0), F(1, 2), F(0), F(1)), "light": (F(0),) * 4, "gluon": (F(0),) * 4}


def add(*names):
    return tuple(sum(PART[n][i] for n in names) for i in range(4))


PART["proton"], PART["neutron"] = add("up", "up", "down"), add("up", "down", "down")
PART["pi-"] = tuple(PART["down"][i] - PART["up"][i] for i in range(4))


def total(**k):
    """charges of a heap; a minus in the number means opposites"""
    return tuple(sum(F(v) * PART[n.replace("_", "-")][i] for n, v in k.items()) for i in range(4))


def zcharge(t):
    """what the Z sees at rest: isospin's third part - 2 s2 Q, as (constant, coefficient of s2)"""
    return t[1], -2 * t[0]


def n1():
    rng = random.Random(1)
    ok = PART["proton"][0] == 1 and PART["neutron"][0] == 0
    for _ in range(200):
        z, n = rng.randint(1, 120), rng.randint(0, 200)
        e = z + (1 if mu("n1") else 0)
        t = total(proton=z, neutron=n, electron=e)
        ok &= zcharge(t) == (F(-n, 2), 0) and t[0] == 0
    sq = [sum(PART[q][0] ** 2 for q in qs) for qs in (("up", "up", "down"), ("up", "down", "down"))]
    ok &= sq == [1, F(2, 3)]
    mun = 1.91304 * 3.15245e-8                                       # eV per tesla
    reach = HBC_EVM / 91.19e9
    return ok, ("a neutral atom's charge under the Z is -N/2, whatever the mixing (200 atoms); squares of the quarks' "
                "charges: proton %s, neutron %s; the neutron's magnetism %.2e eV a tesla, its own rest energy at %.1e T;"
                " the Z's reach %.2e m" % (sq[0], sq[1], mun, 939.565e6 / mun, reach))


def count(t):
    return t[2] - t[3] - t[0]                                        # heavies less lights less electric charge


def n2():
    rng, ok = random.Random(2), True
    for _ in range(400):
        z, n = rng.randint(1, 120), rng.randint(0, 250)
        e, m, s = rng.randint(0, z + 1), rng.randint(0, 2), rng.choice((1, -1))
        t = total(proton=s * z, neutron=s * n, electron=s * e, muon=s * m)
        ok &= (t[2] - t[3] if mu("n2") else count(t)) == s * n
    pion = count(total(proton=20, neutron=20, electron=19, **{"pi-": 1})) - 20
    # a(n): twice the electrons.  Electric charge moves to Q + (L_e - L_mu)/2: electron -1/2, neutrino +1/2
    z = 6
    a = total(proton=z, neutron=z, electron=2 * z)
    qa = a[0] + F(1, 2) * a[3]
    a_count = a[2] - a[3]
    ok &= pion == 1 and qa == 0 and a_count == 0
    dec = total(neutron=1), total(proton=1, electron=1, neutrino=-1), total(proton=1, electron=1)
    ok &= count(dec[0]) + dec[0][0] == count(dec[1]) + dec[1][0] == 1 and dec[2][2] - dec[2][3] == 0
    pair = total(neutron=2), total(proton=2, electron=2)
    ok &= (pair[0][2] - pair[0][3]) - (pair[1][2] - pair[1][3]) == 2
    return ok, ("holds for 400 atoms, ions, muonic atoms and their opposites (-N); one pion too many: %+d; "
                "a(n)'s carbon:"
                " electric %s, count %s, neutrons 6; n: 1, p + e: 0, with the antineutrino 1; two for two with none: 2 "
                "missing" % (pion, qa, a_count))


# ------------------------------------------------------------------------------------- the sums for a charge
Y = dict(q=F(1, 6), u=F(2, 3), d=F(-1, 3), l=F(-1, 2), e=F(-1), n=F(0))


def sums(x, partner=True):
    """six sums over one family; x: charge of q, u, d, l, e, n (u, d, e, n: the right hand)"""
    n = x["n"] if partner else 0
    return (2 * x["q"] - x["u"] - x["d"], 3 * x["q"] + x["l"],
            6 * x["q"] * Y["q"]**2 + 2 * x["l"] * Y["l"]**2 - 3 * x["u"] * Y["u"]**2 - 3 * x["d"] * Y["d"]**2
            - x["e"] * Y["e"]**2,
            6 * x["q"]**2 * Y["q"] + 2 * x["l"]**2 * Y["l"] - 3 * x["u"]**2 * Y["u"] - 3 * x["d"]**2 * Y["d"]
            - x["e"]**2 * Y["e"],
            6 * x["q"]**3 + 2 * x["l"]**3 - 3 * x["u"]**3 - 3 * x["d"]**3 - x["e"]**3 - n**3,
            6 * x["q"] + 2 * x["l"] - 3 * x["u"] - 3 * x["d"] - x["e"] - n)


def fam(b, lep, t3r=0):
    b, lep, t = F(b), F(lep), F(t3r)
    return dict(q=b / 3, u=b / 3 + t / 2, d=b / 3 - t / 2, l=lep, e=lep - t / 2, n=lep + t / 2)


CAND = {"heavies": [(1, 0)] * 3, "lights": [(0, 1)] * 3, "heavies - lights": [(1, -1)] * 3,
        "heavies - 3 electron kind": [(1, -3), (1, 0), (1, 0)], "electron kind - muon kind": [(0, 1), (0, -1), (0, 0)],
        "isospin, right hands": [(0, 0, 1)] * 3}


def n3():
    out, ok = {}, True
    for name, fs in CAND.items():
        for p in (True, False):
            s = [sum(v) for v in zip(*(sums(fam(*f), p) for f in fs))]
            out[name, p] = tuple(str(v) for v in s)
    zero = ("0",) * 6
    ok &= out["heavies - lights", not mu("n3")] == zero and out["heavies - lights", False][4:] == ("-3", "-3")
    ok &= out["heavies", True] != zero and out["lights", True] != zero
    ok &= out["electron kind - muon kind", False] == zero
    ok &= out["heavies - 3 electron kind", True] == zero and out["isospin, right hands", True] == zero
    # all charges alike for the three families that leave every rest mass allowed: q, l, Higgs h
    q, l, h = sp.symbols("q l h")
    x = dict(q=q, u=q + h, d=q - h, l=l, e=l - h, n=l + h)
    dims = []
    for partner in (True, False):
        s = sums({k: sp.sympify(v) for k, v in x.items()}, partner)
        s = [sp.expand(sp.nsimplify(sp.sympify(str(v)))) for v in s]
        lin = [s[i] for i in (0, 1, 2, 5)]
        m = sp.Matrix([[sp.diff(v, w) for w in (q, l, h)] for v in lin])
        null = m.nullspace()
        a = sp.symbols("a0:%d" % len(null))
        gen = sum((a[i] * null[i] for i in range(len(null))), sp.zeros(3, 1))
        rest = [sp.simplify(s[i].subs(dict(zip((q, l, h), gen)))) for i in (3, 4)]
        withh0 = m.col_join(sp.Matrix([[0, 0, 1]])).nullspace()
        dims.append((len(null), all(r == 0 for r in rest), len(withh0)))
        if partner:
            ok &= withh0[0][1] == -3 * withh0[0][0]
    ok &= dims == [(2, True, 1), (1, True, 0)]
    return ok, ("sums (strong, weak, light twice, light once, cube, gravity) for heavies - lights: %s with a "
                "partner, %s "
                "without; heavies alone %s; lights alone %s; charges alike in all families: %d ways with the "
                "partner (one"
                " is light's own), %d without; that leave the Higgs alone: %d, %d" % (
                    out["heavies - lights", True], out["heavies - lights", False], out["heavies", True],
                    out["lights", True], dims[0][0], dims[1][0], dims[0][2], dims[1][2]))


def n4():
    x, z = total(proton=6, neutron=6, electron=6), total(proton=6, neutron=12, electron=6)
    c = {"heavies": lambda t: t[2], "lights": lambda t: t[3], "heavies - lights": lambda t: t[2] - t[3],
         "heavies - 3 electron kind": lambda t: t[2] - 3 * t[3], "electron kind - muon kind": lambda t: t[3],
         "isospin (nucleus)": lambda t: t[1] + F(1, 2) * t[3], "light": lambda t: t[0],
         "Z's": lambda t: zcharge(t)[0]}
    r = {k: (f(x), f(z)) for k, f in c.items()}
    tells = [k for k, v in r.items() if v[0] != v[1]]
    if mu("n4"):
        tells.append("lights")
    same = PART["proton"][2] - PART["proton"][3] == PART["neutron"][2] - PART["neutron"][3] == 1
    ok = tells == ["heavies", "heavies - lights", "heavies - 3 electron kind", "isospin (nucleus)", "Z's"] and same
    return ok, ("carbon here and there: %s; tell them apart: %s; inside a nucleus proton and neutron count alike: %s" % (
        ", ".join("%s %s, %s" % (k, *v) for k, v in r.items()), ", ".join(tells), same))


# ------------------------------------------------------------------------------------------------- the nuclei
_T = {}


def tables():
    if _T:
        return _T["ex"], _T["n0"], _T["life"]
    ex, iso, life = {(0, 1): (NEU, "M")}, {}, {}
    p = os.path.join(REPO, "extracted", "archives", "restore-point-2-13", "captures", "AME2020-TableI.tsv")
    for ln in open(p, encoding="utf-8"):
        if ln[0] != "#":
            f = ln.rstrip("\n").split("\t")
            ex[int(f[0]), int(f[1])] = (float(f[4]) / 1000, f[6].strip())
    rows = [ln.rstrip("\n").split("\t") for ln in open(os.path.join(REPO, "tables", "ciaaw",
            "ISOTOPIC-COMPOSITIONS.tsv"), encoding="utf-8") if ln[0] != "#"][1:]
    for r in rows:
        iso.setdefault(int(r[0]), []).append((float(r[3] or r[7] or 0), int(r[2])))
    unit = {"ms": 1e-3, "us": 1e-6, "ns": 1e-9, "s": 1.0, "m": 60.0, "h": 3600.0, "d": 86400.0, "y": YEAR,
            "ky": 1e3 * YEAR}
    for ln in open(NUB, encoding="utf-8"):
        if ln[0] == "#" or ln[7] != "0":
            continue
        a, z, t, u = int(ln[:3]), int(ln[4:7]), ln[69:78].strip(" #>~<"), ln[78:80].strip()
        try:
            life[z, a - z] = float(t.replace("#", "")) * unit[u]
        except (ValueError, KeyError):
            pass
    n0 = {z: max(v)[1] - z for z, v in iso.items()}
    _T.update(ex=ex, n0=n0, life=life)
    return ex, n0, life


def light():
    """the 18 of the first 20: loosest split into any two known parts; beta energy; life"""
    ex, n0, life = tables()
    out = []
    for z in range(1, 21):
        n = (1 if mu("n5") else 2) * n0[z]
        if (z, n) not in ex:
            continue
        m = ex[z, n][0]
        cuts = [(ex[a, b][0] + ex[z - a, n - b][0] - m, (a, b)) for a in range(z // 2 + 1) for b in range(n + 1)
                if (a, b) in ex and (z - a, n - b) in ex]
        two = [(ex[z, n - 2][0] + 2 * NEU - m, (0, 2))] if n >= 2 and (z, n - 2) in ex else []
        lo = min(cuts + two) if cuts + two else (None, None)
        q = m - ex[z + 1, n - 1][0] if n and (z + 1, n - 1) in ex else None
        q2 = m - ex[z + 2, n - 2][0] if n > 1 and (z + 2, n - 2) in ex else None
        up = ex[z - 1, n + 1][0] - m if (z - 1, n + 1) in ex and z > 1 else None
        out.append((z, n, lo, q, q2, up, life.get((z, n)), ex[z, n][1]))
    return out


def n5():
    r = light()
    held = [x for x in r if x[2][0] is None or x[2][0] > 0]
    qs = [x[3] for x in r if x[3]]
    lives = sorted((x[6], x[0]) for x in r if x[6] and x[0] > 1)
    ok = len(r) == 18 and len(held) == 18 and 22 < max(qs) < 24 and lives[0][0] < 0.01
    lo = min((x[2][0], x[0], x[2][1]) for x in r if x[2][0] is not None)
    est = sum(x[7] != "M" for x in r)
    return ok, ("%d nuclei, %d of them with an estimated weight; %d hold against every split in two; loosest: "
                "element %d, "
                "%.2f MeV, part %s; beta energies %.1f to %.1f MeV (element %d); shortest life %.1f ms (element "
                "%d); two "
                "at once %.1f MeV at most" % (
                    len(r), est, len(held), lo[1], lo[0], lo[2], min(qs), max(qs),
                    max((x[3], x[0]) for x in r if x[3])[1],
                    lives[0][0] * 1e3, lives[0][1], max(x[4] for x in r if x[4])))


class Drop:
    """volume, skin, light, excess, excess in the skin (kappa scanned), pairing; fitted for A > 15"""

    def __init__(self):
        ex, _, _ = tables()
        k = [q for q, v in ex.items() if v[1] == "M" and sum(q) >= 16]
        z, n = np.array(k, float).T
        b = np.array([q[0] * HYD + q[1] * NEU - ex[q][0] for q in k])
        best = None
        for kap in np.linspace(0, 3, 31):
            m = self.cols(z, n, kap)
            p, *_ = np.linalg.lstsq(m, b, rcond=None)
            rms = float(np.sqrt(((m @ p - b) ** 2).mean()))
            if best is None or rms < best[0]:
                best = rms, kap, p
        self.rms, self.kap, self.p = best
        self.count = len(k)

    @staticmethod
    def cols(z, n, kap):
        a = z + n
        pair = (np.mod(z, 2) == 0) * 1.0 + (np.mod(n, 2) == 0) - 1
        return np.stack([a, -a ** (2 / 3), -z * (z - 1) / a ** (1 / 3), -(n - z) ** 2 / a / (1 + kap * a ** (-1 / 3)),
                         pair / np.sqrt(a)], -1)

    def bind(self, z, n, k=1.0, firm=0.0):
        """k: what an excess costs over ours; firm: the central pull up by it (READ 0712.2968: 120 A - 97 A^2/3)"""
        z, n = np.asarray(z, float), np.asarray(n, float)
        c = self.cols(z, n, self.kap)
        a = z + n
        return c @ self.p + (1 - k) * -c[..., 3] * self.p[3] + firm * (120 * a - 97 * a ** (2 / 3))

    def loose(self, z, n, **w):
        """the smaller of what one and two neutrons cost to take out (for two: the pair)"""
        b = [float(self.bind(z, n - j, **w)) for j in (0, 1, 2)]
        return min(b[0] - b[1], b[0] - b[2])

    def beta(self, z, n, **w):
        return NEU - HYD + float(self.bind(z + 1, n - 1, **w) - self.bind(z, n, **w))


def drop():
    if "d" not in _T:
        _T["d"] = Drop()
    return _T["d"]


def middle(z):
    """our own N where nature gives none: the drop's steadiest"""
    _, n0, _ = tables()
    if z in n0:
        return n0[z]
    d = drop()
    ns = np.arange(z, 2 * z)
    w = [(float(n * NEU + z * HYD) - float(d.bind(z, n)), n) for n in ns]
    a = min(range(2 * z, 3 * z), key=lambda A: min((HYD * p + NEU * (A - p) - float(d.bind(p, A - p)), abs(p - z))
            for p in range(z - 3, z + 4))[1]) if w else 0
    return a - z


def solve(f, a, b):
    for _ in range(40):
        m = (a + b) / 2
        a, b = (m, b) if f(m) else (a, m)
    return a, b


def heavy():
    if "h" in _T and not mu("n6"):
        return _T["h"]
    d, r = drop(), []
    for z in range(21, 121):
        n = (1 if mu("n6") else 2) * middle(z)
        k = solve(lambda m: d.loose(z, n, k=m) > 0, 0.0, 1.6)[0]
        x = 0.0 if d.loose(z, n) > 0 else solve(lambda m: d.loose(z, n, firm=m) <= 0, 0.0, 0.5)[1]
        r.append((z, n, k, x, d.loose(z, n), d.beta(z, n, k=min(1, k)), d.beta(z, n, firm=x)))
    if not mu("n6"):
        _T["h"] = r
    return r


def n6():
    d, r = drop(), heavy()
    k, x = min((v[2], v[0]) for v in r), max((v[3], v[0]) for v in r)
    first = min(v[0] for v in r if v[3] > 0) if any(v[3] > 0 for v in r) else 0
    q = max((v[5], v[0]) for v in r), max((v[6], v[0]) for v in r)
    lighter = [x[0] / 0.37, x[0] / 0.47, x[0] / 0.27]                 # the pull grows by 0.37 +- 0.10 as the quarks go
    lam = 1 / (1 - lighter[0])
    al = 7 * math.log(lam) / (2 * math.pi)                           # one loop, six kinds: change of 1/strength
    ok = 0.70 < k[0] < 0.85 and 0.01 < x[0] < 0.08 and q[0][0] < 30 and d.rms < 3.2
    return ok, ("drop right to %.2f MeV on %d; an excess may cost %.2f of ours (element %d), or the pull is up "
                "by %.1f in "
                "100 (element %d), first asked at %d; that is light quarks lighter by %.0f in 100 (%.0f to "
                "%.0f), or the "
                "strong force's scale %.2f times, 1/strength less by %.2f of some 14; beta energies then at most "
                "%.1f (%d)"
                " and %.1f MeV (%d); at ours the loosest is short by %.1f MeV" % (
                    d.rms, d.count, *k, 100 * x[0], x[1], first, *(100 * v for v in lighter), lam, al, *q[0], *q[1],
                    -min(v[4] for v in r)))


# ------------------------------------------------------------------------------------------------- the ways
def n7():
    lt, hv = light(), heavy()
    quick = min(x[6] for x in lt if x[6] and x[0] > 1)
    qmax = max(max(x[3] for x in lt if x[3]), max(max(v[5], v[6]) for v in hv))
    reach = (1e10 * YEAR / quick) ** 0.25                            # life goes as the Higgs's value to the fourth
    # lighter neutron by s, heavier electron by s, constant isospin field s: one and the same number in every decay
    win = [(x[3], x[5]) for x in lt if x[3] and x[5]]
    best = max(((sum(a <= s <= b for a, b in win)), -s) for s in np.arange(0, 35, 0.05))
    most = max(a for a, _ in win), min(b for _, b in win)
    hyd = NEU - HYD
    d = drop()
    z, n = 50, 140
    v = 5.0                                 # MeV a neutron, a constant field on isospin
    own = [d.loose(z, n), 0]
    energy = lambda p, m: -float(d.bind(p, m)) - v * (m - p) / 2      # noqa: E731
    free = -v / 2 if not mu("n7") else 0.0                             # broken: the loose neutron forgets the field
    own[1] = min(energy(z, n - 1) + free - energy(z, n), energy(z, n - 2) + 2 * free - energy(z, n))
    shift = d.beta(z, n) - (energy(z, n) - energy(z + 1, n - 1) + hyd)
    need = 7.0                                                        # MeV of symmetry energy to be taken off
    # fm^2: strength over rest energy squared, both sides
    g2 = 2 * need / 0.16 / 197.327
    ok = abs(own[0] - own[1]) < 1e-9 and abs(shift - v) < 1e-9 and 1e5 < reach < 3e5
    ok &=  30 < qmax < HEAVY / 1e6 and all(v[0] == 1 or v[3] is None or v[3] > hyd for v in lt)
    ok &= hyd < min(a for a, _ in win)
    every = [(d.beta(v[0], v[1], k=min(1, v[2])), d.beta(v[0] - 1, v[1] + 1, k=min(1, v[2]))) for v in hv]
    every += [(d.beta(q, 2 * middle(q)), d.beta(q - 1, 2 * middle(q) + 1)) for q in range(2, 21)]
    ok &= max(a for a, _ in every) > min(b for _, b in every)
    return ok, ("(a) the Higgs's value up by %.1e (W %.0f TeV), the ties down as far; (b) a shift s of neutron "
                "less proton "
                "less electron: hydrogen lives below %.3f MeV, the light ones ask %.1f to %.1f, one s does for %d of %d "
                "(at %.1f) and for %d of 119 by the drop; a constant isospin field of %.0f MeV moves beta by "
                "%.1f and what holds a neutron by %.0e; (c) "
                "an electron of %.1f MeV, %.0f times ours; (d) a neutrino over %.1f MeV; (e) a pull between neutrons "
                "that takes 7 MeV off: strength over rest energy squared %.2f fm2" % (
                    reach, 80.4e-3 * reach, hyd, min(a for a, _ in win), most[0], best[0], len(win), -best[1],
                    max(sum(a <= s <= b for a, b in every) for s in np.arange(0, 35, 0.1)), v, shift,
                    abs(own[0] - own[1]), ME + most[0], (ME + most[0]) / ME, qmax, g2))


def n8():
    """own opposite: scaled from 3.8e26 years at 0.028 to 0.122 eV and 2.46 MeV (recalled); life as 1/m^2, energy^-5"""
    lt = light()
    q2 = max(x[4] for x in lt if x[4])
    m = HEAVY
    t = [3.8e26 / ((m / w) ** 2 * (q2 / 2.46) ** 5) for w in (0.028, 0.122)]
    kept = [w / (1e10 if not mu("n8") else 1) for w in t]
    # what a hot start leaves of a neutrino of 26 MeV with our weak force: 1.07e9 x/(sqrt(g) Mpl sigma v)
    gf, mg = 1.1664e-5, HEAVY / 1e9
    sv = 5 * gf**2 * mg**2 / (2 * math.pi)
    x = 8.0
    for _ in range(50):
        x = math.log(0.038 * 2 * 1.22e19 * mg * sv / math.sqrt(10.75 * x))
    om = 1.07e9 * x / (math.sqrt(10.75) * 1.22e19 * sv)
    ok = max(kept) < 1 and 1e2 < om < 1e5
    return ok, ("a neutrino of %.0f MeV that is its own opposite: pairs gone in %.0e to %.0e years; made hot it "
                "would weigh "
                "%.0f times today's matter, freezing at %.0f MeV" % (
                HEAVY / 1e6, *sorted(t), om / 0.143, HEAVY / 1e6 / x))


# ------------------------------------------------------------------------------------------------- limits, and the bulk
def over(g):
    return g * g / (4 * math.pi) / GU2


LIMIT = [("20,000 km and more", 1.07e-25, "MICROSCOPE, by 2507.02723, READ"),
         ("2,000 km", 2.01e-25, "the same"), ("200 km", 3.60e-24, "the same"),
         ("a hand's breadth up", 1e-22, "torsion balance, as 2606.20393 gives it, READ"),
         ("2 pm to micrometres", 5e-13, "young neutron stars, 2012.05427, READ (abstract)"),
         ("0.45 fm to 200 fm", 2.5e-12, "small supernovae, 2610.35379, READ; shut from there to 5.7e-6")]


def n9():
    r = [(w, g, over(g), s) for w, g, s in LIMIT]
    allh = over(8e-25 if not mu("n9") else 1.6e-24)
    ratio = allh / r[0][2]
    floor = 0.05 / (MPL * 1e9)
    ok = abs(r[0][2] / 1.57e-13 - 1) < 0.02 and abs(allh / 8.7e-12 - 1) < 0.02 and 50 < ratio < 60
    return ok, ("; ".join("%s: g under %.3g, %.2g of gravity" % x[:3] for x in r)
                + "; for all heavies %.2g, so the count "
                "is %.0f times tighter; least by the weak-gravity guess %.0e, %.0e of gravity; X17's 17 MeV reaches "
                "%.1e m" % (allh, ratio, floor, over(floor), HBC_EVM / 17e6))


def bulk(i):
    """M5 (GeV) of a bulk with reach l, and M5 l, from the reduced Planck energy squared = M5^3 l"""
    ell = ELL[i] / (HBC_EVM * 1e-9)                                  # 1/GeV
    m5 = (MPL**2 / ell) ** (1 / 3)
    return m5, m5 * ell


def n10():
    out, ok = [], True
    for i in (0, 1):
        m5, ml = bulk(i)
        g = 1 / math.sqrt(ml)                                        # strength one at M5, spread over one l
        miss = over(g) / over(1.07e-25)
        nu = [174.1e9 * m5 / f / MPL for f in (2.45, 1.24)]           # eV: partner spread as gravity is, tie one; walls
        held = (HEAVY / 174.1e9) ** 2 * m5                            # GeV of bulk rest energy that holds the partner so
        loose = (0.45 / 174.1e9) ** 2 * m5 * 1e9                     # eV, ours at most, if it were held at all
        out.append((m5, g, over(g), miss, nu, held, loose, HBC_EVM / ELL[i]))
    a, b = out
    if mu("n10"):
        a = (*a[:3], 1.0, *a[4:])
    ok = a[3] > 1e33 and b[3] > 1e30 and 10 < b[4][0] < b[4][1] < 40 and a[6] < a[7] and b[6] < b[7]
    size = HEAVY / 174.1e9, 0.45 / 174.1e9
    return ok, ("strength of the bulk's own gravity scale one: g %.0e, %.0e on our plane, %.0e, %.0e of gravity, "
                "over the "
                "limit by %.0e, %.0e; the neutrino's partner spread as gravity is: %.0f to %.0f, %.0f to %.0f eV "
                "with a tie"
                " of one; over 35 MeV it has to be held, by a bulk rest energy of %.0f, %.1f GeV; ours under "
                "0.45 eV isn't "
                "held (%.0e, %.0e eV against %.0f, %.3f eV of one l); its share on the plane %.1e there, %.1e "
                "here at most,"
                " %.0e apart" % (a[1], b[1], a[2], b[2], a[3], b[3], *a[4], *b[4], a[5], b[5], a[6], b[6], a[7], b[7],
                                 *size, size[0] / size[1]))


def steady(z, k):
    d = drop()
    return [n for n in range(int(0.6 * z), 6 * z + 4) if d.beta(z, n, k=k) <= 0 <= d.beta(z - 1, n + 1, k=k)
            and d.loose(z, n, k=k) > 0]


def n11():
    out = []
    for k in (1.0, 0.4, 0.3, 0.27, 0.2):
        got = {z: steady(z, k if not mu("n11") else 1.0) for z in range(2, 121)}
        rat = [(float(np.mean(s)) / middle(z), z) for z, s in got.items() if s]
        twice = [z for z, s in got.items() if s and min(s) <= 2 * middle(z) <= max(s)]
        out.append((k, sum(a for a, _ in rat) / len(rat), min(rat), max(rat), twice))
    d = drop()
    body = {z: [round(float(np.mean(steady(z, 0.3))) / middle(z), 2)] for z in (6, 7, 8, 15, 20, 26)}
    three = out[2]
    ok = abs(out[0][1] - 1) < 0.05 and 1.8 < three[1] < 2.1 and max(len(o[4]) for o in out) < 60 and not out[0][4]
    pot = d.p[3] * 0.3 - 12.3
    return ok, ("; ".join("excess at %.2f of ours: %.2f times our neutrons on the average (%.2f for %d to %.2f for %d), "
                "exactly twice in %d of 119" % (k, m, lo[0], lo[1], hi[0], hi[1], len(t)) for k, m, lo, hi, t in out)
                + "; carbon, nitrogen, oxygen, phosphorus, calcium, iron at 0.30: %s; "
                "an excess of neutrons costs %.1f MeV "
                "here, some 12.3 of it by crowding alone, so the pull itself would be %.0f; neutrons alone hold "
                "under %.2f"
                % (", ".join("%.2f" % v[0] for v in body.values()), d.p[3], pot, d.p[0] / d.p[3]))


def n12():
    m = 443e6                                                        # eV: where the small supernovae's band ends
    back = [over(1 / math.sqrt(bulk(i)[1])) * 6 * (HBC_EVM / (m * max(1e-9, ELL[i]))) ** 4 for i in (0, 1)]
    room = [ELL[i] * over(1 / math.sqrt(bulk(i)[1])) / over(1.07e-25) for i in (0, 1)]
    # neutrons a heavy one: first gas; oxygen, lead there
    ours, theirs = F(1, 8), (F(24, 36), F(252, 334))
    if mu("n12"):
        ours = F(7, 8)
    lam = 1 / (1 - max(v[3] for v in heavy()) / 0.37)
    gap = [((1.2933 + em) / lam - em, 1.2933 + em - em * lam) for em in (0.5, 1.0)]   # quarks lighter; scale up
    low = min(min(g) for g in gap)
    ok = back[0] < 1e-3 and back[1] < 1e-20 and ours < theirs[0] and low > ME
    return ok, ("heavy on our plane by 443 MeV or more it leaves %.0e, %.0e of gravity at 1 nm, 10.6 um, falling "
                "as 1/r^5; "
                "a room wide enough to thin it to the limit: %.0e, %.0e m; neutrons a heavy particle: %s in our "
                "first gas, "
                "%s to %s in their oxygen and lead; neutron less proton with the quarks lighter or the scale up: "
                "%.2f MeV "
                "at least, the electron %.2f" % (*back, *room, ours, theirs[0], theirs[1], low, ME))


CHECKS = [("n%d" % i, globals()["n%d" % i]) for i in range(1, 13)]
STATUS = dict(n1="exact", n2="exact", n3="exact", n4="exact", n5="read", n6="computed", n7="computed", n8="estimate",
              n9="computed on READ limits", n10="estimate", n11="computed", n12="computed; estimate")


def run():
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += ok
        print("[%s] %s (%s) %s" % ("ok" if ok else "FAIL", name, STATUS[name], text))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    hit = 0
    for name, f in CHECKS:
        MUT = name
        try:
            ok = f()[0]
        except Exception:                                            # a broken copy may also stop
            ok = False
        MUT = None
        hit += not ok
        print("  %s %s" % (name, "caught" if not ok else "MISSED"))
    print("mutants: %d/%d" % (hit, len(CHECKS)))
    return hit == len(CHECKS)


def tsv():
    rows = [("part", "item", "a", "b", "c", "d", "label")]
    for n in ("proton", "neutron", "electron", "up", "down", "neutrino", "light", "gluon"):
        t = PART[n]
        z = zcharge(t)
        rows.append(("charges", n, "light %s" % t[0], "Z %s%+.4f" % (z[0], float(z[1]) * 0.2387),
                     "heavies less lights %s"
                     % (t[2] - t[3]), "isospin's third part %s" % t[1], "exact; s2 = 0.2387"))
    for name, fs in CAND.items():
        for p in (True, False):
            s = [str(sum(v)) for v in zip(*(sums(fam(*f), p) for f in fs))]
            rows.append(("sums", name, "partner %s" % p, " ".join(s),
                         "fits" if set(s) == {"0"} else "doesn't", "", "exact"))
    for z, n, lo, q, q2, up, t, kind in light():
        rows.append(("light nuclei", "Z %d N %d" % (z, n), "loosest split MeV %s" % (None if lo[0] is None else
                     "%.2f" % lo[0]), "beta MeV %s" % (q and "%.2f" % q), "life s %s" % (t and "%.3g" % t),
                     "window up to MeV %s" % (up and "%.2f" % up), "READ" if kind == "M" else "READ, estimated weight"))
    for z, n, k, x, s, b1, b2 in heavy():
        rows.append(("heavy nuclei", "Z %d N %d" % (z, n), "excess may cost %.3f" % min(k, 1), "pull up by %.4f" % x,
                     "loosest neutron at ours MeV %.2f" % s, "beta MeV %.1f; %.1f" % (b1, b2), "computed, drop"))
    for w, g, a, s in [(w, g, over(g), s) for w, g, s in LIMIT]:
        rows.append(("limits", w, "g < %.3g" % g, "%.3g of gravity" % a, s, "", "computed on READ"))
    with open(os.path.join(os.path.dirname(HERE), "NEUTRON-866.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join("\t".join(map(str, r)) for r in rows) + "\n")
    print("rows: %d" % (len(rows) - 1))
    return True


if __name__ == "__main__":
    job = mutants if "--mutants" in sys.argv else tsv if "--tsv" in sys.argv else run
    sys.exit(0 if job() else 1)
