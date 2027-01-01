#!/usr/bin/env python3
"""check_879.py -- the second reader's own sums on LAW-879, PARTICLE-879 and OWN-879 (a(n), an electron of -1/2).

Own code, run before the three scripts were opened.  Labels: exact, computed, estimate.
One row holds every set of charges here:  charge = ours + 1/2 (electron's kind - tau's) + t (muon's kind - tau's).
  s1  exact     the charge sums; the row; one number a pattern
  s2  exact     every lawful term (bare or with one Higgs) in five sets: which family numbers are left kept, which twins
  s3  exact     every heap of up to five light parts beside the nucleons: what a piece can end in, law by law
  s4  computed  the same on the nuclei a body has (AME2020): from which weight on, up to which
  s5  exact     the theorem of pieces: k like pieces that leave half a charge on a nucleus; every way with k up to 3
  s6  exact     the one sign as a leftover: its sums; which signs pass; charge, spin and heavies already keep the muon's
  s7  exact     the walls' turns: 24, of which 4 leave each wall where it is; they act on three directions as the signs
  s8  exact     two lights in the bulk: what a tie by twos leaves; the least our bulk has to supply, set by set
  s9  computed  the hair: how many of our lines the least pole then has, against the hole's own count and a pole's weight
  s10 computed  holds and sizes; moving over to the next nucleus (WKB); two quarters as helium's two electrons
  s11 computed  can one piece of -3/2 hold two helium nuclei?  two-centre sum; do cores of +1/2 fuse?
  s12 estimate  new forces: how far off; the least term that lets -3/2 go; our proton against our bulk's scale
  s13 estimate  a muon of charge nought left over from a hot start
  s14 computed  a body: weight, pieces, helium-like nuclei, elements that lack a nucleus
  s15           my page: old words stand once, lines, limits
python3.11 check_879.py [--selftest | --mutants]
"""
import itertools
import math
import os
import re
import sys
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
AME = os.path.join(HERE, "..", "..", "..", "..") + "/extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"
AL, HBC, HBAR = 1 / 137.035999, 197.3269804, 6.582119569e-22                # -, MeV fm, MeV s
ME, MMU, MTAU, MP, MN, MPI, U = .51099895, 105.6583755, 1776.93, 938.2720881, 939.5654205, 139.57039, 931.49410242
GF, YR, H = 1.1663788e-11, 3.15576e7, F(1, 2)                               # MeV^-2, s
SETS = {"half": F(0), "hair": F(1, 1009), "-3/2": F(1), "quarters": F(-1, 4), "muon's": F(1, 2), "3/4": F(1, 4)}
MUT = set()


def mu(k):
    return k in MUT


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


def row(t):
    """charges of the three neutrinos; the charged member of each family lies one below"""
    return {"e": H, "m": F(t), "t": -H - F(t)}


def fields(t, hands="emt"):
    """left-handed leptons: name, weak size, hypercharge, (Le, Lm, Lt)"""
    out = []
    for i, f in enumerate("emt"):
        q, one = row(t)[f], tuple(int(j == i) for j in range(3))
        anti = tuple(-x for x in one)
        out += [("L" + f, 2, q - H, one), ("c" + f, 1, 1 - q, anti)]
        if f in hands:
            out.append(("n" + f, 1, -q, anti))
    return out


# ---------------------------------------------------------------------------------------------------------- s1
def sums(t, hands="emt"):
    lep = [(d, y) for _, d, y, _ in fields(t, hands)]
    qk = [(6, F(1, 6)), (3, F(-2, 3)), (3, F(1, 3))] * 3
    weak = sum(y for d, y in lep if d == 2) + 3 * 3 * F(1, 6)
    if mu("s1"):
        weak += F(1, 4)
    return weak, sum(d * y for d, y in lep + qk), sum(d * y ** 3 for d, y in lep + qk)


def s1():
    ok = all(sums(F(k, 12)) == (0, 0, 0) for k in range(-40, 41))
    bare = [F(k, 12) for k in range(-40, 41) if sums(F(k, 12), "") == (0, 0, 0)]
    pat = {n: tuple(row(t)[f] for f in "emt") for n, t in SETS.items()}
    ok &= bare == [-H, F(0)] and pat["-3/2"] == (H, 1, F(-3, 2)) and pat["quarters"] == (H, F(-1, 4), F(-1, 4))
    ok &= all(sum(p) == 0 for p in pat.values())
    return ok, ("every t passes with second hands, without them only t = 0 and -1/2; neutrinos (e, mu, tau): " + "; "
        "".join(
        "%s %s" % (n, " ".join(str(x) for x in p)) for n, p in pat.items() if n != "hair"))


# ---------------------------------------------------------------------------------------------------------- s2
def terms(t):
    """pairs of left-handed fields that make a lawful term, bare or with one Higgs (+1/2 or -1/2)"""
    fs, out = fields(t), []
    for i, a in enumerate(fs):
        for b in fs[i:]:
            y, same = a[2] + b[2], a[0] == b[0]
            if a[1] == b[1] and y == 0 and not (same and a[1] == 2):        # two like weak pairs cancel
                out.append((a, b, "bare"))
            elif {a[1], b[1]} == {1, 2} and abs(y) == H:
                out.append((a, b, "Higgs"))
    return [x for x in out if x[2] == "Higgs"] if mu("s2") else out


def kept(t):
    """family numbers (x, y, z) that every lawful term leaves alone"""
    m = np.array([[p + q for p, q in zip(a[3], b[3])] for a, b, _ in terms(t)] or [[0, 0, 0]], float)
    u, s, vh = np.linalg.svd(np.vstack([m, np.zeros((3, 3))]))
    null = vh[np.sum(s > 1e-9):]
    return len(null), [bool(len(null)) and near(np.linalg.norm(null @ np.eye(3)[i]), 1, 1e-9) for i in range(3)]


def s2():
    r = {n: kept(t) for n, t in SETS.items()}
    ok = r["half"][1][2] is False and r["-3/2"][1][2] and r["hair"][0] >= 2 and not r["quarters"][1][2]
    crossing = {n: sorted({"%s-%s" % (a[0], b[0]) for a, b, _ in terms(t) if a[0][1] != b[0][1]})
                for n, t in SETS.items()}
    ok &= crossing["-3/2"] == [] and len(crossing["half"]) == 3 and crossing["hair"] == []
    ok &= all(set(x[1] for x in c.split("-")) == {"m", "t"} for c in crossing["quarters"])
    return ok, "terms that join two families: half %d (%s); -3/2 none; hair none; quarters %d, muon's with tau's" % (
        len(crossing["half"]), ", ".join(crossing["half"]), len(crossing["quarters"]))


# ---------------------------------------------------------------------------------------------------------- s3
def kinds(t, w):
    """name: charge, weight, family vector.  w = weights of the three neutrinos"""
    k = {}
    for i, f in enumerate("emt"):
        q, one = row(t)[f], tuple(int(j == i) for j in range(3))
        k["n" + f], k["l" + f] = (q, w[i], one), (q - 1, (ME, MMU, MTAU)[i], one)
    for n in list(k):
        q, m, v = k[n]
        k[n + "~"] = (-q, m, tuple(-x for x in v))
    return k


LAWS = {"charge": lambda v: (), "count": lambda v: (sum(v),), "sign": lambda v: ((v[1] + v[2]) % 2,),
        "e-tau": lambda v: (v[0] - v[2],), "mu-tau": lambda v: (v[1] - v[2],), "tau's": lambda v: (v[2],),
        "families": lambda v: tuple(v)}
NUC = {1: {0: [("n", MN)], 1: [("p", MP)]},
       2: {0: [("2n", 2 * MN)], 1: [("d", 1875.61294)], 2: [("2p", 2 * MP)]},
       4: {1: [("t+n", 2808.92113 + MN)], 2: [("he4", 3727.37941), ("t+p", 2808.92113 + MP), ("he3+n", 2808.39161 + MN)],
           3: [("he3+p", 2808.39161 + MP)], 0: [("4n", 4 * MN)]}}


def exits(t, w, law, start, a=0, z=0, size=5):
    """lightest heap other than the start itself; start = list of kinds, beside a nucleus (a, z)"""
    k = kinds(t, w)
    q0 = sum(k[s][0] for s in start) + z
    v0 = [sum(k[s][2][i] for s in start) for i in range(3)]
    m0 = sum(k[s][1] for s in start) + (min(m for _, m in NUC[a][z]) if a else 0)
    par, need, best = len(start) % 2, LAWS[law](v0), None
    names = [n for n in k if k[n][1] <= m0 + 1e-9]
    if mu("s3"):
        par = 1 - par
    for n in range(size + 1):
        if n % 2 != par:
            continue
        for c in itertools.combinations_with_replacement(names, n):
            if a == 0 and len(c) == 1 and c[0] == start[0] and len(start) == 1:
                continue
            q, m = sum(k[x][0] for x in c), sum(k[x][1] for x in c)
            for zz, l in (NUC[a].items() if a else [(0, [("", 0.)])]):
                if q + zz != q0:
                    continue
                for nm, mm in l:
                    if m + mm >= m0 - 1e-6 or (sorted(c) == sorted(start) and zz == z):
                        continue
                    if LAWS[law]([sum(k[x][2][i] for x in c) for i in range(3)]) != need:
                        continue
                    if best is None or m + mm < best[0]:
                        best = (m + mm, " ".join((nm,) + c).strip())
    return best


WEIGHTS = [10., 30., 80., 104., 150., 400., 1000., 1700.]


def lasts(t, law, start, a=0, z=0, lo=0., hi=1776., size=5, we=(1e-7, 2., 40.), wm=None):
    """does the piece last at every weight on the list, for each choice of the other neutrinos' weights?"""
    for m in WEIGHTS:
        if lo <= m <= hi:
            for x in we:
                w = (x, wm(m) if wm else 1e-7, m)
                b = exits(t, w, law, start, a, z, size)
                if b:
                    return False, (m, x, b[1])
    return True, None


def s3():
    X = ["nt"]
    r, h = {}, F(0)
    for law in ("charge", "count", "e-tau", "sign", "mu-tau"):
        r[law] = (lasts(h, law, X), lasts(h, law, X, 1, 1, size=4))
    ok = not r["charge"][0][0] and not r["count"][1][0] and not r["e-tau"][1][0]
    ok &= all(r[k][i][0] for k in ("sign", "mu-tau") for i in (0, 1))
    he = lasts(h, "sign", X, 4, 2, size=4)[0]
    pair = exits(h, (40., 1e-7, 100.), "sign", X * 2)                        # two halves together, the sign alone
    two = exits(h, (40., 1e-7, 100.), "mu-tau", X * 2)
    hair = lasts(SETS["hair"], "charge", X)[0] and lasts(SETS["hair"], "charge", X, 1, 1, size=4)[0]
    ok &= he and pair[1] == "le le" and two[1] == "le le nm~ nm~" and hair
    hw = lambda m: 60.                                                       # MeV, the muon's neutrino of +1
    q32 = exits(F(1), (1e-7, 60., 100.), "charge", X)
    q32h = exits(F(1), (40., 60., 100.), "charge", X)
    keep32 = lasts(F(1), "tau's", X, wm=hw)[0] and lasts(F(1), "tau's", X, 4, 2, size=4, wm=hw)[0]
    low = exits(F(1), (40., 60., 1.4), "charge", X)
    qq = [lasts(F(-1, 4), "charge", X, a, z, hi=104., size=4 if a else 5, wm=lambda m: m + 5)[0]
          for a, z in ((0, 0), (1, 1))]
    q2 = [lasts(F(-1, 4), "charge", X * 2, a, z, hi=104., size=4 if a else 5, wm=lambda m: m + 5)[0]
          for a, z in ((0, 0), (1, 1))]
    ok &= q32 is not None and keep32 and low is None and all(qq) and all(q2)
    ok &= q32h[1] == "le le le"
    return ok, ("half: by charge alone %s; count, on a proton: %s; e-tau: %s; one sign or mu-tau: nothing, alone, on "
        "p, on "
                "He; two halves that meet: %s under the sign, %s under mu-tau or a hair; -3/2 by charge alone: %s (%s "
                "if the +1/2 one is heavy), with "
                "the lawful terms nothing, at 1.4 MeV nothing at all; quarters: nothing, one or two, alone or on p" % (
                    r["charge"][0][1][2], r["count"][1][1][2], r["e-tau"][1][1][2], pair[1], two[1], q32[1], q32h[1]))


# ---------------------------------------------------------------------------------------------------------- s4
def table():
    out = {}
    for l in open(AME):
        if l[0] != "#" and l.strip():
            z, n, a, sy, me = l.split("\t")[:5]
            z, a = int(z), int(a)
            out[a, z] = a * U + float(me) / 1000 - z * ME                    # nucleus, electrons' own hold left out
    return out


STABLE = {1: [1], 2: [4], 3: [6, 7], 4: [9], 5: [10, 11], 6: [12, 13], 7: [14, 15], 8: [16, 17, 18], 9: [19],
          10: [20, 21, 22], 11: [23], 12: [24, 25, 26], 13: [27], 14: [28, 29, 30], 15: [31], 16: [32, 33, 34],
          28: [58, 60, 62], 27: [59], 53: [127]}
ODD = {"H": 1, "F": 9, "Na": 11, "P": 15, "Cl": 17, "K": 19, "N": 7}


def s4():
    m, out = table(), {}
    up = lambda a, z: m[a, z + 1] - m[a, z] if (a, z + 1) in m else math.inf  # a neutron there turns into a proton
    dn = lambda a, z: m[a, z - 1] - m[a, z] if (a, z - 1) in m else math.inf
    for nm, z, w in (("half", lambda n: (n + 1) // 2, MTAU), ("-3/2", lambda n: (n + 3) // 2, MTAU),
                     ("quarters", lambda n: (n + 1) // 2, MMU)):
        lim = {e: max(w + up(a, z(n)) for a in STABLE[z(n)]) for e, n in ODD.items() if e != "H"}
        out[nm] = (min(lim.values()), max(lim.values()))
    # the count: does any nucleus of a body notice if it isn't kept?  (A,Z) -> (A,Z+1) + 2 e ; + 2 e -> (A,Z-1)
    body = [(a, z) for z in (1, 3, 4, 5, 6, 8, 9, 10, 13) for a in STABLE[z]]
    a1 = [min((up(a, z) + 2 * ME, a, z) for a, z in body if up(a, z) < math.inf)]
    a2 = [min((dn(a, z) - 2 * ME, a, z) for a, z in body if dn(a, z) < math.inf)]
    neutron = MN - MP - 2 * ME
    # -3/2 with a new force: proton to neutron and one electron out
    newp = {(a, z): dn(a, z) + ME for a, z in [(1, 1)] + [(x, y) for y in (5, 7, 9, 10, 11) for x in STABLE[y]]}
    he = 2808.92113 + MN + ME - 3727.37941
    ok = out["half"][0] > 1770 and near(out["half"][0], 1777.5, .001) and near(out["-3/2"][0], 1780., .001)
    ok &= a1[0][0] > 0 and a2[0][0] > 0 and neutron > 0 and near(newp[1, 1], 1.80, .01) and near(he, 21.6, .01)
    ok &= out["quarters"][0] > (107 if mu("s4") else 100)
    return ok, ("up to: half on N to K %.0f to %.0f; -3/2 %.0f to %.0f; quarters %.1f to %.0f (hydrogen %.1f by a free "
                "neutron's 104.4); count not kept: a loose neutron falls with %.2f MeV over, a body's nuclei hold by "
                "%.2f "
                "(%d,%d) and %.2f (%d,%d); a new force could end -3/2 in neutron + electron from %.2f on a proton, %.1f "
                "on helium" % (out["half"] + out["-3/2"] + out["quarters"] + (MMU, neutron) + a1[0] + a2[0] +
                               (newp[1, 1], he)))


# ---------------------------------------------------------------------------------------------------------- s5
def s5():
    """k pieces of -c on charge Z, Z - k c = 1/2.  Electron's kinds have +-1/2 and spin 1/2: n of them make a charge q
    just when 2 q is whole and like n.  So j pieces can end so just when 2 j c is whole and like j (even or odd)."""
    free = lambda j, c: (2 * j * c).denominator == 1 and (2 * j * c - j) % 2 == (1 if mu("s5") else 0)
    rows, thm = [], True
    for k in (1, 2, 3, 4, 5):
        for z in range(1, 6):
            c = (z - H) / k
            open_ = [j for j in range(1, k + 1) if free(j, c)]
            thm &= bool(open_) == (k % 2 == 1)                               # odd: the k together may end; even: never
            if k <= 3 and z <= 3:
                fewest = int(2 * k * c) if open_ else None
                rows.append((k, z, c, open_, fewest))
    # by brute force too: charges and spins of up to seven electron's kinds
    heap = {(sum(s) * H, n % 2) for n in range(8) for s in itertools.product((1, -1), repeat=n)}
    brute = all(any(-j * c == q and j % 2 == p for q, p in heap) == (j in o) for k, z, c, o, _ in rows for j in
        range(1, k + 1))
    ok = thm and brute
    return ok, "even k: never, by charge, spin and heavies alone; odd k: into 2kc electrons at least: " + "; ".join(
        "%d of -%s on Z=%d: %s" % (k, c, z, "never" if not o else "%d electrons" % f) for k, z, c, o, f in rows if z < 3)


# ---------------------------------------------------------------------------------------------------------- s6
def s6():
    """a sign s(family) = +-1: weak instantons turn one of each weak pair; strong ones 2 of each quark flavour hand"""
    res = {}
    for s in itertools.product((0, 1), repeat=3):
        weak = sum(s) % 2                                                   
            # one lepton pair of each family, 9 quark pairs
        grav = sum(s) * 4 % 2                                                # left-handed fields that are odd
        res[s] = weak == 0 and grav == 0
    good = sorted(s for s, v in res.items() if v and any(s))
    if mu("s6"):
        good.append((0, 0, 1))
    # charge, spin and heavies already give the muon's sign at t = 0: 2Q + F + A = L_mu (mod 2)
    k = kinds(F(0), (1, 1, 1))
    auto = all((2 * k[n][0] + 1 - k[n][2][1]) % 2 == 0 for n in k) and (2 * 1 + 1 + 1) % 2 == 0 and (0 + 1 + 1) % 2 == 0
    # mu - tau broken by a field of two leaves it; e - tau can't
    left = all((-1) ** (a[2][1] - a[2][2]) == (-1) ** (a[2][1] + a[2][2]) for a in k.values())
    ok = good == [(0, 1, 1), (1, 0, 1), (1, 1, 0)] and auto and left
    return ok, "signs that pass: two families odd, any two of three; the tau's alone doesn't; muon's sign = 2 x " \
    "charge + spin " \
               "+ heavies (even or odd) at t = 0, so the pair's sign is the tau's: exact"


# ---------------------------------------------------------------------------------------------------------- s7
def s7():
    turns = []
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3), int)
            for i in range(3):
                m[p[i], i] = sg[i]
            if round(np.linalg.det(m)) == (-1 if mu("s7") else 1):
                turns.append(m)
    stay = [m for m in turns if np.all(np.abs(m) == np.eye(3, dtype=int))]
    signs = sorted(tuple(int(x < 0) for x in np.diag(m)) for m in stay)
    ab = all(np.array_equal(a @ b, b @ a) for a in stay for b in stay)
    q = np.diag([.5, 0, -.5])                                                # what a(n)'s light adds, family by family
    comm = [m for m in turns if np.allclose(m @ q @ m.T, q)]
    # copies: one on each wall on each side of our plane; a wall's own flip leaves a copy on that wall
    copies = all(tuple(abs(m[:, i]).argmax() for i in range(3)) == (0, 1, 2) for m in stay)
    # thirds: electron w, tau w^2; the electron neutrino's opposite w^2 as well: no help; half turn: + and -
    w = np.exp(2j * np.pi / 3)
    third = abs(np.conj(w) - w ** 2) < 1e-12
    ok = len(turns) == 24 and len(stay) == 4 and signs == [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)] and ab
    ok &= len(comm) == 4 and copies and third
    det = all(sum(s) % 2 == 0 for s in signs)
    return ok and det, ("24 turns of the three walls, %d leave each wall where it is; on three directions they are "
        "(+++), "
                        "(+--), (-+-), (--+): just the signs of s6; %d turns leave a(n)'s light alone, the same ones; a "
                        "third of a turn has the electron neutrino's opposite and the half "
                        "alike" % (len(stay), len(comm)))


# ---------------------------------------------------------------------------------------------------------- s8
def s8():
    """bulk charges (ours, second light) of each kind; a(n)'s light = ours + second/2; ties = whole multiples
    of (-1, 2)"""
    fam = {"half": (1, 0, -1), "-3/2": (1, 2, -3), "quarters": (2, -1, -1)}
    den = {"half": 2, "-3/2": 2, "quarters": 4}
    out = {}
    for n, x in fam.items():
        d, k = den[n], {}
        for i, f in enumerate("emt"):
            k["n" + f], k["l" + f] = (0, x[i]), (-1, x[i])
        ok = all(F(a) + F(b, d) == kinds(SETS[n], (1, 1, 1))[m][0] for m, (a, b) in k.items())
        tie = (-1, d)
        # does a tie of one step join the piece to an electron's kind (or its opposite)?
        piece, opens = k["nt"], []
        for m in ("le", "ne"):
            for s in (1, -1):
                dq = (s * k[m][0] - piece[0], s * k[m][1] - piece[1])
                for j in range(-3, 4):
                    if dq == (j * tie[0], j * tie[1]):
                        opens.append((m, s, j))
        out[n] = (ok, opens)
    lone = out["half"][1]
    if mu("s8"):
        lone = lone[1:]
    # half: electron by one step; electron neutrino's opposite by none.  A sign (+, -, -) that the tie leaves alone
    sgn = {"le": 1, "ne": 1, "nt": -1}
    barred = all(sgn[m] != sgn["nt"] for m, s, j in lone)
    # is that sign made of what a tie by two steps leaves?  characters exp(i pi (a q + b k)) with a tie of two fixed
    found = []
    for a4 in range(4):
        for b4 in range(4):
            ch = lambda q, k: np.exp(1j * np.pi / 2 * (a4 * q + b4 * k))
            if abs(ch(-2, 4) - 1) < 1e-9 and abs(ch(0, 1) - 1) < 1e-9 and abs(ch(-1, 1) - 1) < 1e-9 \
                    and abs(ch(0, -1) + 1) < 1e-9:
                found.append((a4, b4))
    ok = all(v[0] for v in out.values()) and sorted(lone) == [("le", 1, 1), ("ne", -1, 0)] and barred and not found
    ok &= out["-3/2"][1] == [] and out["quarters"][1] == []
    return ok, ("half: a tie of one step makes it an electron, none at all is needed for the electron neutrino's "
        "opposite; "
                "the one sign bars both, and isn't what a tie by twos leaves; -3/2 and quarters: no tie joins them to "
                "the "
                "electron's kinds, so the second light that a(n) asks for is all")


# ---------------------------------------------------------------------------------------------------------- s9
def s9():
    lo, hi = 1e-28, 5e-18
    lines = (1 / hi, 1 / lo)
    hole = (1.7e7, 8.4e8)                                                    # A-800, 1: the lines of the README's hole
    pole = 454 * 1.602e-7 / 8.98755e16                                       # kg, 677's pole of one line
    ratio = lines[0] / hole[1]
    heavy = (pole * lines[0], pole * lines[0] ** 2)
    # upper end: odd atoms push as hard as they fall
    up = MP / 1.22089e22 / math.sqrt(AL) / .16
    ok = ratio > (1e10 if mu("s9") else 1e8) and near(up, hi, .3)
    return ok, "the least pole has %.0e to %.0e of our lines; the README's hole carries %.0e to %.0e, %.0e times " \
    "too few; " \
               "one pole %.0e to %.0e kg; upper end by falling %.0e" % (lines + hole + (ratio,) + heavy + (up,))


# ---------------------------------------------------------------------------------------------------------- s10
def red(m, M):
    return m * M / (m + M)


def cross(m, c, hold, z_in, z_out, R):
    """log of (tries a second x chance) to pass from a core (charge z_in seen, hold in MeV) to a bare nucleus
    z_out, R in fm"""
    v = lambda x: -c * AL * HBC * (z_in / x + z_out / (R - x))
    E = -hold - c * AL * HBC * z_out / R
    top = math.sqrt(z_in) / (math.sqrt(z_in) + math.sqrt(z_out)) * R
    if v(top) <= E:
        return 41.
    a = brentq(lambda x: v(x) - E, R * 1e-9, top)
    b = brentq(lambda x: v(x) - E, top, R * (1 - 1e-9))
    s = quad(lambda x: math.sqrt(max(0., 2 * m * (v(x) - E))) / HBC, a, b, limit=200)[0]
    return math.log(hold / math.pi / HBAR) - 2 * s


def two(m, M=MP):
    """two pieces of -1/4 on a proton = helium's kind with Z = 4 (13.65557 hartree for two, 8 for one: recalled)"""
    har = red(m, M) * (AL / 16) ** 2
    return 8 * har, (13.65557 - 8) * har


HOP = 4 * 95.8e3                                                           
    # fm: one join at a(n) from an oxygen-like core


def s10():
    hold = lambda m, c, z, M: .5 * red(m, M) * (c * z * AL) ** 2
    M4 = 3727.38
    lim = {}
    ask = -math.log(1e10 * YR) + (150 if mu("s10") else 0)
    f = lambda m: cross(m, .5, hold(m, .5, 1, MP), 1, 4, HOP) - ask
    lim["half"] = brentq(f, 2, 60)
    f = lambda m: cross(m, 1.5, hold(m, 1.5, 2, M4), 2, 4, HOP) - ask
    lim["-3/2"] = brentq(f, .6, 20)
    f = lambda m: cross(m, .25, two(m)[1], .75, 4, HOP) - ask
    lim["quarters"] = brentq(f, 3, 90)
    def pair(m):                                                             # two of -3/4 on helium, Z = 8/3
        return ((8 / 3 - 5 / 16) ** 2 - 32 / 9) * red(m, M4) * (9 / 16 * AL) ** 2
    f = lambda m: cross(m, .75, pair(m), 1.25, 4, HOP) - ask
    lim["3/4"] = brentq(f, 1, 60)
    e = {m: hold(m, 1.5, 2, M4) * 1e3 for m in (10, 100, 1000)}
    q = two(100.)
    size = {m: HBC / (red(m, M4) * 3 * AL) for m in (1.5, 10, 100, 1000)}
    ok = 5 < lim["half"] < 12 and .8 < lim["-3/2"] < 3 and 12 < lim["quarters"] < 40
    ok &= near(e[100], 23.3, .01) and near(q[1] * 1e6, 106, .02)
    return ok, ("stays 1e10 years beside an oxygen-like core from: half %.1f MeV, -3/2 %.1f, quarters %.0f; -3/2 on "
        "helium "
                "holds by %.1f, %.1f, %.0f keV at 10, 100, 1,000 MeV, %.1f pm wide at 1.5 MeV, %.2f at 10, %.0f fm at "
                "100; "
                "on beryllium 4 times firmer; two quarters at 100 MeV: %.0f and %.0f eV; two of -3/4 on helium: from "
                "%.1f MeV, at the muon's weight by %.1f keV" % (
                    lim["half"], lim["-3/2"], lim["quarters"], e[10], e[100], e[1000], size[1.5] / 1e3, size[10] / 1e3,
                    size[100], q[0] * 1e6, q[1] * 1e6, lim["3/4"], pair(MMU) * 1e3))


# ---------------------------------------------------------------------------------------------------------- s11
def bo(za, zb, R, exps=np.geomspace(.03, 300, 16)):
    """one light charge -1 between two fixed charges; Gaussians on both and in the middle; energy with the push"""
    pts = [(0., a) for a in exps] + [(R, a) for a in exps] + [(R / 2, a) for a in exps[:10]]
    n = len(pts)
    S, Hm = np.zeros((n, n)), np.zeros((n, n))
    f0 = lambda x: 1 - x / 3 if x < 1e-9 else .5 * math.sqrt(math.pi / x) * math.erf(math.sqrt(x))
    for i, (xa, a) in enumerate(pts):
        for j, (xb, b) in enumerate(pts[:i + 1]):
            p, d = a + b, (xa - xb) ** 2
            g, P = a * b / p, (a * xa + b * xb) / p
            s = (math.pi / p) ** 1.5 * math.exp(-g * d)
            nrm = (4 * a * b / math.pi ** 2) ** .75
            k = g * (3 - 2 * g * d) * s
            v = -2 * math.pi / p * math.exp(-g * d) * (za * f0(p * P ** 2) + zb * f0(p * (P - R) ** 2))
            S[i, j] = S[j, i] = nrm * s
            Hm[i, j] = Hm[j, i] = nrm * (k + v)
    w, c = np.linalg.eigh(S)
    keep = w > 1e-9
    X = c[:, keep] / np.sqrt(w[keep])
    return np.linalg.eigvalsh(X.T @ Hm @ X)[0] + za * zb / R


def dip(za, zb):
    """is there a hollow in the curve between 1 and 12 widths?  depth against the hill outside, and against far apart"""
    r = np.linspace(.8, 14, 67)
    e = np.array([bo(za, zb, x) for x in r])
    i = [j for j in range(1, len(r) - 1) if e[j] < e[j - 1] and e[j] <= e[j + 1] and max(e[j:]) - e[j] > 1e-4]
    far = -max(za, zb) ** 2 / 2
    return (r[i[0]], max(e[i[0]:]) - e[i[0]], e[i[0]] - far) if i else None


def s11():
    h2, he, be, pp = dip(1., 1.), dip(4 / 3, 4 / 3), dip(4 / 3, 8 / 3), dip(2 / 3, 2 / 3)
    lo, hi = 1.0, 1.33                                                      
        # where the hollow rises to the level of lying apart
    for _ in range(9):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dip(mid, mid)[2] < 0 else (lo, mid)
    unit = {m: red(m, 3727.38) * (1.5 * AL) ** 2 * 1e3 for m in (10, 100)}   # keV
    be8 = 2 * 4.002603254 - 8.005305102                                     
        # helium + helium against beryllium-8 (recalled)
    G = lambda M, q, R: math.pi * math.sqrt(2 * M * AL * q * R / HBC)        # 2 x action from R down to nought
    fus = {"ours p p": G(MP / 2, 1, 74e3), "ours p O": G(red(MP, 14895.), 8, 95.8e3),
           "HeX HeX": G((3727.4 + 100) / 2, .25, 296e3), "HeX Be": G(red(3827.4, 8392.8), 2, HOP),
           "half p p": G((MP + 100) / 2, .25, 296e3)}
    ok = near(h2[2], -.1026, .02) and he[2] > 0 and be is None and pp[2] < 0 and near(lo, 1.228, .01) and be8 < 0
    ok &= fus["HeX HeX"] > (1e3 if mu("s11") else 1.9 * fus["ours p p"]) and fus["HeX Be"] > fus["ours p O"]
    return ok, ("two like nuclei round one piece lie lower than apart only up to %.3f of its charge (print 1.228); "
        "helium "
                "has 4/3: a shallow hollow %.2f keV above, %.2f deep at 100 MeV, helium with beryllium none, two "
                "protons "
                "yes; helium + helium give no nucleus (%.0f keV short); fusing in the cold, e^-: ours p p %.0f, ours p "
                "O "
                "%.0f; cores He He %.0f, He Be %.0f, by the half p p %.0f" % (
                    (lo + hi) / 2, he[2] * unit[100], he[1] * unit[100], -be8 * U * 1e3, fus["ours p p"], fus["ours p "
                        "O"],
                    fus["HeX HeX"], fus["HeX Be"], fus["half p p"]))


# ---------------------------------------------------------------------------------------------------------- s12
def years(m, lam):
    """three light ones out of m (MeV) by a contact of scale lam (GeV): 192 pi^3 lam^4 / m^5"""
    return 192 * math.pi ** 3 * (lam * 1e3) ** 4 / m ** 5 * HBAR / YR


def least_term(t):
    """fewest dimensions of a term with one tau's field and no other tau's: fermions 3/2, Higgs 1; Lorentz and
    weak size"""
    fs = {n: (d, y) for n, d, y, _ in fields(t)}
    fs.update({"Q": (2, F(1, 6)), "u": (1, F(-2, 3)), "d": (1, F(1, 3))})
    light = [n for n in fs if n[-1] in "e" or n in "Qud"]
    third = {"Q": 1, "u": 2, "d": 2}
    best = {}
    for start in ("nt", "Lt", "ct"):
        for bars in itertools.product((0, 1), repeat=3):
            for c in itertools.product(light, repeat=3):
                y = fs[start][1] + sum(-fs[n][1] if b else fs[n][1] for n, b in zip(c, bars))
                und = 1 + sum(1 - b for b in bars)
                if und % 2:                                                  # spins: even number of each hand
                    continue
                col = sum((-third[n] if b else third[n]) for n, b in zip(c, bars) if n in third) % 3
                like = {}
                for n, b in zip(c, bars):
                    like[n, b] = like.get((n, b), 0) + 1
                if col or any(v > 2 for (n, b), v in like.items() if fs[n][0] == 1 and n[0] in "cn"):
                    continue
                dub = (fs[start][0] == 2) + sum(fs[n][0] == 2 for n in c)
                hy = abs(y) / H
                if hy.denominator != 1 or (dub + int(hy)) % 2:
                    continue
                key = 6 + int(hy)
                tag = " ".join([start] + [n + ("*" if b else "") for n, b in zip(c, bars)])
                q = "quarks" if any(n in third for n in c) else "leptons"
                three = q == "leptons" and all(n[-1] == "e" and n[0] == "c" and b for n, b in zip(c, bars))
                best.setdefault(q, []).append((key, tag))
    return {k: min(v)[0] for k, v in best.items()}, best


def s12():
    lam = lambda m, y: brentq(lambda s: math.log(years(m, 10 ** s) / y), 0, 25)
    a, b = 10 ** lam(100., 1e10), 10 ** lam(100., 1.7e16)
    pl = years(100., 1.22e19)
    p = 10 ** lam(MP, 2.4e34)
    bulk = [years(MP, x) for x in (1.6e9, 4e10)]
    piece = [years(100., x) for x in (1.6e9, 4e10)]
    top = [100 * (years(100., x) / 1e10) ** .2 for x in (1.6e9, 4e10)]
    d = least_term(F(1))[0]
    ok = 1e8 < a < 2e9 and pl > 1e50 and p > 1e15 and bulk[1] < (1e10 if mu("s12") else 1e18) and d["leptons"] == 6
    ok &= d["quarks"] == 6
    return ok, ("-3/2 at 100 MeV: 1e10 years ask for a new force beyond %.0e GeV, a quiet body for %.0e; at gravity's "
        "scale "
                "%.0e years; at our bulk's own scale (1.6e9; 4e10 GeV) %.0e; %.0e years, 1e10 years up to %.0f; %.0f "
                "MeV; "
                "our proton at that scale %.0e; %.0e years, measured over 2.4e34, so beyond %.0e GeV; least term that "
                "lets "
                "-3/2 go: %d dimensions" % ((a, b, pl) + tuple(piece) + tuple(top) + tuple(bulk) + (p, d["leptons"])))


# ---------------------------------------------------------------------------------------------------------- s13
def s13():
    m, M, g = .10566, 1.22089e19, 10.75                                      # GeV
    s2 = .2312
    c = sum((T - 2 * q * s2) ** 2 + .25 for T, q in ((-.5, -.5), (.5, .5)))   # electron's pair and its neutrino's there
    sv = (1.1663788e-5) ** 2 * m ** 2 / (2 * math.pi) * c
    x = 10.
    for _ in range(60):
        x = math.log(.038 * 4 * m * M * sv / math.sqrt(g * x))
    om = 1.07e9 * x / (math.sqrt(g) * M * sv) * 2
    if mu("s13"):
        om /= 1e5
    ratio = om / .143
    k = kinds(F(1), (1, 1, 1))                                              
        # why one of the muon's two is left for good:
    odd = all((2 * k[n][0]) % 2 == (0 if n[1] == "m" else 1) for n in k)    
        # an odd number of the others has a broken charge
    ok = 1e3 < ratio < 1e6 and odd
    return ok, ("a muon of charge nought that can't fall apart is left over from a hot start with %.0e times today's "
        "matter "
                "(stops at x = %.0f, some %.0f MeV); gone if its neutrino of +1 weighs under %.1f MeV less the +1/2 "
                "one, "
                "or if the start was cooler" % (ratio, x, 1e3 * m / x, MMU - ME))


# ---------------------------------------------------------------------------------------------------------- s14
KG = {"H": (7.0, 1.008), "C": (16., 12.011), "N": (1.8, 14.007), "O": (43., 15.999), "Na": (.10, 22.990), "Mg": (.019,
    24.305),
      "P": (.78, 30.974), "S": (.14, 32.06), "Cl": (.095, 35.45), "K": (.14, 39.098), "Ca": (1.0, 40.078), "Fe":
          (.0042, 55.845)}
NUM = {"H": 1, "C": 6, "N": 7, "O": 8, "Na": 11, "Mg": 12, "P": 15, "S": 16, "Cl": 17, "K": 19, "Ca": 20, "Fe": 26}
LIGHT = {1: 1.0073, 2: 4.0015, 3: 6.94, 4: 9.012, 5: 10.81, 6: 12.011, 7: 14.007, 8: 15.999, 9: 18.998, 10: 20.180,
         11: 22.990, 12: 24.305, 13: 26.982}


def s14():
    n = {e: k / a for e, (k, a) in KG.items()}
    tot = sum(n.values())
    here = sum(k for k, _ in KG.values())
    out = {}
    for nm, c, k in (("half", H, 1), ("-3/2", F(3, 2), 1), ("quarters", F(1, 4), 2)):
        kg = piece = nucl = 0.
        for e, x in n.items():
            N = NUM[e]
            z = int(F(N, 2) + (k * c if N % 2 else 0))
            kg += x * (LIGHT[z] + (k * 100 / U if N % 2 else 0))
            piece += x * k * (N % 2)
            nucl += x * round(LIGHT[z])
        out[nm] = (kg, kg / here, piece / nucl)
    gone = {nm: [N for N in range(1, 121) if (N // 2 if N % 2 == 0 else (N + s) // 2) in (43, 61)]
            for nm, s in (("half", 1), ("-3/2", 3))}
    helium = n["H"] / tot
    ok = near(out["half"][0], 43.4, .02) and near(out["half"][2], .16, .06) and gone["-3/2"] == [83, 86, 119]
    ok &= near(helium, .62, .02) and out["-3/2"][1] < (.5 if mu("s14") else .98)
    return ok, ("70 kg of ours: half %.1f kg, -3/2 %.0f kg (%.2f of ours), quarters %.1f; pieces a nucleon %.2f, %.2f, "
        "%.2f; "
                "%.0f in 100 nuclei must be helium with a piece; elements without a nucleus that lasts: half %s, -3/2 "
                "%s" % (
                    out["half"][0], out["-3/2"][0], out["-3/2"][1], out["quarters"][0], out["half"][2], out["-3/2"][2],
                    out["quarters"][2], 100 * helium, gone["half"], gone["-3/2"]))


# ---------------------------------------------------------------------------------------------------------- s15
def s15():
    page = os.path.join(HERE, "..", "CHECK-879.md")
    kept = ("so it can't go, by either way.", "That would mend 0.2.", "the muon's family moves too, by a whole step;")
    if not os.path.exists(page):
        return False, "no page yet"
    txt = unlit(open(page, encoding="utf-8").read())
    lines = txt.split("\n")
    ok = len(lines) <= 111 and all(len(l) <= 121 or l.startswith("|") for l in lines)
    bad, n = [], 0
    src = {"LAW": "LAW-879.md", "PARTICLE": "PARTICLE-879.md", "OWN": "OWN-879.md"}
    flat = lambda s: re.sub(r"\s+", " ", s)
    for key, p in src.items():
        body = flat(unlit(open(os.path.join(HERE, "..", p), encoding="utf-8").read()))
        part = re.search(r"\*\*%s\.\*\*(.*?)(?=\n\*\*[A-Z]+\.\*\*|\n## |\n\*\*For M)" % key, txt, re.S)
        for old in re.findall(r"“([^“”]+)” →", flat(part.group(1)) if part else ""):
            n += 1
            if body.count(old) != (1 if old in kept else 0):   # three only got words added
                bad.append((key, old, body.count(old)))
    form = txt[txt.index("**For M, in plain words"):]
    words = len(re.sub(r"\*\*For M, in plain words\.\*\*", "", form).split())
    ok &= not bad and n >= 8 and words <= (10 if mu("s15") else 170)
    return ok, "%d lines, longest %d; %d old words, all changed in the seated pages but: %s; For M %d words" % (
        len(lines), max(len(l) for l in lines if not l.startswith("|")), n, bad, words)


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]


def main():
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__)
            try:
                good = f()[0]
            except Exception:
                good = False
            caught += not good
            print("%-4s broken copy %s" % (f.__name__, "NOT CAUGHT" if good else "caught"))
        print("%d of %d caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    bad = 0
    for f in CHECKS:
        good, note = f()
        bad += not good
        print("%s %-4s %s" % ("ok  " if good else "FAIL", f.__name__, "" if "--selftest" in sys.argv else note))
    print("%d of %d pass" % (len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
