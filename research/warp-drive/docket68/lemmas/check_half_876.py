#!/usr/bin/env python3
"""check_half_876.py -- the second reader's own sums on HALF-876 (a(n), an electron of -1/2, a core of +1/2).

Own code; the page's script was opened only after these ran.  Labels: exact (fractions), computed, estimate.
  k1  exact     the charge sums; with and without second hands; sets with another half, opposites counted; quarks may pay
  k2  exact     the difference (electron's kind less tau's) and the count as forces of their own: do their sums come to 0
  k3  exact     which weight terms the charges allow between families; which kept numbers are left
  k4  exact     whole and half charge: what charge and spin alone keep apart
  k5  computed  every heap of up to four parts, three levels of law: where the half on a proton or by itself ends
  k6  computed  the half on the other nuclei: where the tau takes over (AME2020; bound tau solved on a net)
  k7  computed  how fast a proton swallows the electron's neutrino of -1/2; what that asks of the tau's one
  k8  estimate  mixing with the electron: how small it must be, and how large the weights by themselves would make it
  k9  estimate  the muon of -1/2: why it is safer
  k10 estimate  moving over to the next core
  k11 computed  chemistry: sizes, depths, two on one proton, the body
  k12 estimate  halves and their opposites: what is left over
  k13 exact     803's other way: light that acts on every nucleon
  k14           the old wordings quoted stand once in the page; my page's limits
python3 check_half_876.py [--selftest | --mutants]
"""
import itertools, math, os, re, sys
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

AME = ("/home/user/Claude-Method-Works/extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv")
AL, HBC, HBAR = 1 / 137.035999, 197.3269804, 6.582119569e-22             # MeV fm, MeV s
ME, MMU, MTAU, MP, MN, MPI, U = 0.51099895, 105.6583755, 1776.93, 938.2720881, 939.5654205, 139.57039, 931.49410242
GF, GA, VUD, SW2 = 1.1663788e-11, 1.2754, 0.9737, 0.2312                  # MeV^-2
YEAR = 3.15576e7
MUT = set()
H = F(1, 2)


def mu(k):
    return k in MUT


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ------------------------------------------------------------------------------------------------- fields and sums
def leptons(qn, hands=(1, 1, 1)):
    """left-handed fields of three families from the neutrinos' charges: name, weak size, Y, family"""
    out = []
    for fam, q, h in zip("emt", qn, hands):
        out += [("L" + fam, 2, q - H, fam), ("c" + fam, 1, 1 - q, fam)]
        if h:
            out.append(("N" + fam, 1, -q, fam))
    return out


def quarks(yq=(F(1, 6),) * 3):
    out = []
    for i, y in enumerate(yq):
        out += [("Q%d" % i, 6, y), ("u%d" % i, 3, -y - H), ("d%d" % i, 3, -y + H)]
    return out


def sums(lep, qk):
    f = [(d, y) for _, d, y, _ in lep] + [(d, y) for _, d, y in qk]
    weak = sum(y for _, d, y, _ in lep if d == 2) + 3 * sum(y for _, d, y in qk if d == 6)
    colour = sum((2 if d == 6 else 1) * y for _, d, y in qk)
    return weak, colour, sum(d * y for d, y in f), sum(d * y**3 for d, y in f)


def clean(qn, hands=(1, 1, 1), yq=(F(1, 6),) * 3):
    return all(s == 0 for s in sums(leptons(qn, hands), quarks(yq)))


def k1():
    grid = [F(k, 12) for k in range(-48, 49)]
    line = all(clean((H, a, b)) == (a + b == -H) for a in grid[::3] for b in grid[::3])
    bare = [(a, b) for a in grid for b in grid if clean((H, a, b), (0, 0, 0))]
    one = [h for h in itertools.product((0, 1), repeat=3) if any(
        clean((H, a, b), h) and all(q == 0 or k for q, k in zip((H, a, b), h)) for a in grid for b in grid)]
    halves = [(F(k, 2), -H - F(k, 2)) for k in range(-12, 13)]       # whole row, both sides
    part = [s for s in halves if any(x == -H for q in s for x in (q, q - 1))]
    twin = [s for s in halves if any(abs(x) == H for q in s for x in (q, q - 1))]
    if mu("k1"):
        twin = part
    # the quarks may pay as well: second quark family at +1/2 and -1/2, muon's and tau's kin as ours
    qpay = clean((H, F(0), F(0)), yq=(F(1, 6), F(0), F(1, 6)))
    odd_one = all((a.denominator == 2) != (b.denominator == 2) for a, b in halves)
    ok = line and bare == [(-H, F(0)), (F(0), -H)] and len(part) == 4 and len(twin) == 6 and qpay and odd_one
    ok &= all(h[0] and (h[1] or h[2]) for h in one)
    extra = [(str(a - 1), str(b - 1)) for a, b in twin if (a, b) not in part]
    return ok, ("with second hands a whole line of sets: %s; without: %d; in halves %d with a -1/2, %d if opposites "
                "count, the extra ones (muon, tau) = %s; second quark family can pay instead: %s" % (
                    line, len(bare), len(part), len(twin), extra, qpay))


# ----------------------------------------------------------------------------------------- k2 forces of their own
def k2():
    """our own charges; X = electron's kind less tau's; C = heavies less lights.  every mixed sum of Y, X, C, grav"""
    def table(hands):
        rows = []
        for d, y in ((6, F(1, 6)), (3, F(-2, 3)), (3, F(1, 3))):
            for _ in range(3):
                rows.append((d, y, F(0), F(1, 3) if d == 6 else -F(1, 3), d == 6))
        for x in (1, 0, -1):
            if mu("k2"):
                x = abs(x)
            rows += [(2, -H, F(x), F(-1), True), (1, F(1), F(-x), F(1), False)]
            if hands:
                rows.append((1, F(0), F(-x), F(1), False))
        return rows

    def bad(rows, cols):
        out = []
        for c in cols:
            if sum(r[0] * r[c] for r in rows) or sum(r[0] / 2 * r[c] for r in rows if r[4]):
                out.append(c)
        for t in itertools.combinations_with_replacement(cols, 3):
            if sum(r[0] * r[t[0]] * r[t[1]] * r[t[2]] for r in rows):
                out.append(t)
        return out
    three, two = bad(table(True), (1, 2, 3)), bad(table(False), (1, 2))
    count_bare = bad(table(False), (1, 3))
    # light = our charge + X/2 gives the page's charges
    page = [(-1 + H * x, H * x) for x in (1, 0, -1)] == [(-H, H), (-1, 0), (F(-3, 2), -H)]
    ok = not three and not two and bool(count_bare) and page
    return ok, ("light's Y, the difference and the count together, with second hands: %s out; Y and the difference "
                "without: %s out; the count without: %d out; our charge + half the difference = the page's set: %s" % (
                    len(three), len(two), len(count_bare), page))


# --------------------------------------------------------------------------------------- k3 what the charges allow
def terms(fields, top=5):
    """pairs of left-handed fields joined to a term that the weak force and Y let stand; size 3, 4 or 5"""
    out = []
    for (a, da, ya, fa), (b, db, yb, fb) in itertools.combinations_with_replacement(fields, 2):
        s = ya + yb
        if da == db == 1 and s == 0:
            out.append((3, a, b))
        elif da != db and abs(s) == H:
            out.append((4, a, b))
        elif da == db == 2 and s == 0 and a != b:
            out.append((3, a, b))
        elif da == db == 2 and s in (1, -1, 0):
            out.append((5, a, b))
    return [t for t in out if t[0] <= top]


def kept(fields, tt):
    """how many kept numbers are left on the fields, beside Y itself"""
    names = [f[0] for f in fields]
    m = np.zeros((len(tt), len(names)))
    for i, (_, a, b) in enumerate(tt):
        m[i, names.index(a)] += 1
        m[i, names.index(b)] += 1
    return len(names) - (np.linalg.matrix_rank(m) if len(tt) else 0)


def cross(tt):
    return sorted({"".join(sorted(a[-1] + b[-1])) for _, a, b in tt if a[-1] != b[-1]})


def k3():
    page, muon = leptons((H, F(0), -H)), leptons((H, H, F(-1)))
    apart = leptons((H, F(1, 3), F(-5, 6)))
    sixth = leptons((H, F(3, 2), F(-2)))
    t4 = {k: terms(v, 4) for k, v in (("page", page), ("muon", muon), ("apart", apart), ("sixth", sixth))}
    same = dict((n, (d, y)) for n, d, y, _ in page)
    twins = same["ce"] == same["Nt"] == (1, H)                                # electron's and tau-neutrino's right hand
    if mu("k3"):
        twins = same["ce"] == same["Nm"]
    # total count kept: lefts +1, the rest -1; then only pairs doublet with singlet stand
    whole = [t for t in t4["page"] if t[0] == 4]
    left = {k: kept(v, t4[k]) for k, v in (("page", page), ("muon", muon), ("apart", apart), ("sixth", sixth))}
    left_count = kept(page, whole)
    never = not any("m" in c for c in cross(terms(page, 5)))
    eaten = (3, "Ne", "Nt") in t4["page"]
    ok = twins and "et" in cross(t4["page"]) and never and cross(t4["apart"]) == [] and eaten
    ok &= "et" in cross(whole) and left_count == 2 and "em" in cross(t4["muon"]) and "em" in cross(t4["sixth"])
    return ok, ("page's set: electron's and tau-neutrino's right hands alike in every charge: %s; families joined by "
                "allowed terms %s (muon's never: %s); with the count kept still %s, kept numbers %d of 3; a term that "
                "joins the two neutrinos' second hands needs no Higgs: %s; set with thirds: %s" % (
                    twins, cross(t4["page"]), never, cross(whole), left_count, eaten, cross(t4["apart"]) or "none")
                + "; kept numbers left %s" % left)


# ---------------------------------------------------------------------------------------- k4, k5 particles and heaps
def kinds(qn, mnu, light=True):
    """name: (charge, heavies, (Le, Lm, Lt), spin half?, weight); opposites added"""
    m = {"e": (qn[0] - 1, 0, (1, 0, 0), 1, ME), "mu": (qn[1] - 1, 0, (0, 1, 0), 1, MMU),
         "tau": (qn[2] - 1, 0, (0, 0, 1), 1, MTAU), "ve": (qn[0], 0, (1, 0, 0), 1, mnu[0]),
         "vm": (qn[1], 0, (0, 1, 0), 1, mnu[1]), "vt": (qn[2], 0, (0, 0, 1), 1, mnu[2])}
    out = dict(m)
    for k, (q, b, l, s, w) in m.items():
        out["~" + k] = (-q, -b, tuple(-x for x in l), s, w)
    out.update({"p": (F(1), 1, (0, 0, 0), 1, MP), "n": (F(0), 1, (0, 0, 0), 1, MN),
                "pi+": (F(1), 0, (0, 0, 0), 0, MPI), "pi-": (F(-1), 0, (0, 0, 0), 0, MPI),
                "g": (F(0), 0, (0, 0, 0), 0, 0.0)})
    return out


def number(parts, ks, law):
    q = sum((ks[p][0] for p in parts), F(0))
    b = sum(ks[p][1] for p in parts)
    l = tuple(sum(ks[p][2][i] for p in parts) for i in range(3))
    s = sum(ks[p][3] for p in parts) % 2
    return {"families": (q, b, s, l), "count": (q, b, s, sum(l)), "charge": (q, b, s)}[law]


def lightest(parts, ks, law, most=4):
    want, best = number(parts, ks, law), (sum(ks[p][4] for p in parts), tuple(parts))
    for n in range(1, most + 1):
        for c in itertools.combinations_with_replacement(sorted(ks), n):
            w = sum(ks[p][4] for p in c)
            if w < best[0] - 1e-9 and number(c, ks, law) == want:
                best = (w, c)
    return best


def ends(parts, which, qn, law, mnu, lo=0.001, hi=4000.0):
    """weight of the half (index which) above which the heap has a lighter one; None if never below hi"""
    def over(m):
        w = list(mnu)
        w[which] = m
        ks = kinds(qn, w)
        return sum(ks[p][4] for p in parts) - lightest(parts, ks, law)[0] > 1e-7
    if over(lo):
        return lo, None
    if not over(hi):
        return None, None
    a, b = lo, hi
    for _ in range(26):
        c = (a + b) / 2
        a, b = (a, c) if over(c) else (c, b)
    w = list(mnu)
    w[which] = b * 1.0001
    return b, lightest(parts, kinds(qn, w), law)[1]


def k4():
    ks = kinds((H, F(0), -H), (30.0, 0.0, 50.0))
    halfs = {k for k in ks if ks[k][0].denominator == 2}
    good = halfs == {a + b for a in ("", "~") for b in ("e", "ve", "tau", "vt")}
    good &= all(sum(p in halfs for p in c) % 2 == (2 * number(c, ks, "charge")[0]) % 2
                for c in itertools.combinations_with_replacement(sorted(ks), 3))
    alone = lightest(("vm",), kinds((H, F(0), -H), (30.0, 5.0, 50.0)), "charge")[1]
    alone_x = lightest(("vt",), kinds((H, F(0), -H), (30.0, 5.0, 50.0)), "charge")[1]
    if mu("k4"):
        alone = alone_x
    ok = good and alone == ("vm",) and "e" in alone_x
    return ok, ("number of electron's and tau's kin, odd or even, goes with charge alone: %s; so the muon's neutrino "
                "has no way out by charge and spin: %s; the half has: %s" % (good, alone, "+".join(alone_x)))


def k5():
    page, muon = (H, F(0), -H), (H, H, F(-1))
    r = {}
    r["ve bar on p"] = ends(("p", "~ve"), 0, page, "families", (0, 0.0, 5000.0))
    r["with electron"] = ends(("p", "~ve", "e"), 0, page, "families", (0, 0.0, 5000.0))
    r["ve alone"] = ends(("ve",), 0, page, "families", (0, 0.0, 5000.0))
    for m in (0.001, 33.0, 104.0, 200.0):
        r["vt on p, ve %g" % m] = ends(("p", "vt"), 2, page, "families", (m, 0.0, 0))
    r["vt alone, count"] = ends(("vt",), 2, page, "count", (33.0, 0.0, 0))
    r["vt on p, count, no electron way"] = None
    ks = kinds(page, (3.0, 0.0, 100.0))
    r["vt+p by charge only"] = (lightest(("p", "vt"), ks, "charge")[1],)
    r["vt+p by count"] = (lightest(("p", "vt"), ks, "count")[1],)
    # does charge and total count let p + half -> n + neutrino of +1/2 (through mixing)?
    swallow = number(("p", "vt"), ks, "count") == number(("n", "ve"), ks, "count")
    swallow2 = number(("p", "vt"), ks, "charge") == number(("n", "~e"), ks, "charge")
    # muon of -1/2 on a proton: least weight of its neutrino, families kept or only the count
    def muon_ok(a, b, law):
        k = kinds(muon, (a, b, 0.0))
        return lightest(("p", "mu"), k, law)[1] == ("p", "mu") or lightest(("p", "mu"), k, law)[0] >= MP + MMU - 1e-9
    lone = brentq(lambda m: 0.5 - muon_ok(120.0, m, "families"), 90, 120)
    pair = muon_ok(2.0, 104.5, "families"), muon_ok(2.0, 104.0, "families"), muon_ok(0.5, 104.5, "families")
    six = kinds((H, F(3, 2), F(-2)), (200.0, 300.0, 300.0))
    best6 = lightest(("p", "~mu"), six, "families")[1], lightest(("p", "~mu"), six, "count")[1]
    lone_vt = lightest(("vt",), kinds(muon, (110.0, 110.0, 50.0)), "charge")[1]
    want = 1.804 if not mu("k5") else 1.293
    t = MTAU + ME
    ok = near(r["ve bar on p"][0], want, 1e-3) and near(r["with electron"][0], 0.782, 2e-3)
    ok &= near(r["ve alone"][0], 106.17, 1e-3) and near(r["vt on p, ve 33"][0], t + 33, 1e-3)
    ok &= near(r["vt on p, ve 200"][0], MTAU + MMU, 1e-3) and r["vt alone, count"][0] < ME + 0.01
    ok &= best6[0] == ("p", "~mu") and best6[1] == ("n", "~e") and lone_vt == ("vt",)
    ok &= swallow and swallow2 and near(lone, 104.36, 1e-3) and pair == (True, False, False)
    return ok, ("opposite neutrino on a proton to %.3f, %.3f with an electron; +1/2 alone to %.1f; the tau's half on a "
                "proton to %.0f, %.0f, %.0f, %.0f with the other at 0, 33, 104, 200; if only the count is kept it ends "
                "at %.2f, as %s; muon: its own neutrino over %.2f and the two together over %.2f; a muon of +1/2: its "
                "opposite stays on a proton with families kept, with the count alone it goes to %s; beside a muon of "
                "-1/2 "
                "the tau's neutrino of -1 has no way out by charge and spin" % (
                    r["ve bar on p"][0], r["with electron"][0], r["ve alone"][0], *(r["vt on p, ve %g" % m][0]
                    for m in (0.001, 33.0, 104.0, 200.0)), r["vt alone, count"][0], "+".join(r["vt alone, count"][1]),
                    lone, MMU - ME, "+".join(best6[1])))


# --------------------------------------------------------------------------------------------- k6 the other nuclei
def ame():
    out = {}
    for line in open(AME, encoding="utf-8"):
        if line[:1] == "#" or not line.strip():
            continue
        z, n, a, s, d, u, q = line.rstrip("\n").split("\t")[:7]
        z, a = int(z), int(a)
        be = 14.4381 * z**2.39 + 1.55468e-6 * z**5.35                          # eV, electrons
        out[z, a] = a * U + float(d) / 1000 - z * ME + be / 1e6
    return out


def bound(z, a, q, m, mn):
    """depth, MeV, of a particle of charge -q and weight m round a nucleus (even ball), on a net"""
    red, r0 = m * mn / (m + mn), 1.2 * a ** (1 / 3) * math.sqrt(1.0) if a > 1 else 1.09
    aa = HBC / (red * AL * z * q)
    top, n = 25 * aa + 6 * r0, 6000
    r = np.linspace(0, top, n + 2)[1:-1]
    h, k = r[0], z * q * AL * HBC
    v = np.where(r < r0, -k / (2 * r0) * (3 - (r / r0) ** 2), -k / r)
    t = HBC**2 / (2 * red * h * h)
    return -eigh_tridiagonal(2 * t + v, -t * np.ones(n - 1), select="i", select_range=(0, 0))[0][0]


HOST = {"N": (4, 9), "Na": (6, 12), "P": (8, 16), "Cl": (9, 19), "K": (10, 20), "F": (5, 11), "Al": (7, 14)}


def k6():
    m, out = ame(), {}
    for el, (z, a) in HOST.items():
        def gain(x):
            return (x + m[z, a] - bound(z, a, 0.5, x, m[z, a])
                    - MTAU - m[z + 1, a] + bound(z + 1, a, 1.5, MTAU, m[z + 1, a]))
        out[el] = brentq(gain, 1500, 2100) if not mu("k6") else 1810.0
    mus = {}
    for el, (z, a) in HOST.items():
        def gain2(x):
            return (x + m[z, a] - bound(z, a, 0.5, x, m[z, a])
                    - MMU - m[z + 1, a] + bound(z + 1, a, 1.5, MMU, m[z + 1, a]))
        mus[el] = brentq(gain2, 60, 200)
    small = [bound(1, 1, 0.5, x, MP) * 1e6 for x in (10.0, 100.0)]
    ok = near(small[1], 602, 0.02) and near(small[0], 65.9, 0.02) and 1770 < out["N"] < 1782 and out["N"] < MTAU + 33
    return ok, ("half on a proton held by %.0f; %.0f eV at 10; 100 MeV; on the odd elements' nuclei the tau takes over "
                "at %s MeV, whatever the +1/2 neutrino weighs; the muon from the muon's neutrino at %s" % (*small, *(
                    ", ".join("%s %.0f" % kv for kv in sorted(d.items(), key=lambda x: x[1])) for d in (out, mus))))


# ------------------------------------------------------------------------------------- k7 swallowed by the proton
def eaten(m):
    """seconds till a proton swallows the electron's neutrino of -1/2 (spins averaged)"""
    red = m * MP / (m + MP)
    e = m + MP - red * (AL / 2) ** 2 / 2 - MN
    e = e - (e * e - ME * ME) / (2 * MN)                                      # recoil
    if e <= ME:
        return math.inf
    dens = (red * AL / 2) ** 3 / math.pi
    r = GF**2 * VUD**2 * (1 + 3 * GA**2) * math.sqrt(e * e - ME * ME) * e / (2 * math.pi) * dens
    return HBAR / (r if not mu("k7") else 8 * r)


def k7():
    t = {m: eaten(m) for m in (2.0, 10.0, 33.0, 100.0)}
    life = 1e10 * YEAR
    mix = {m: math.sqrt(t[m] / life) for m in t}
    ok = near(t[2.0] / YEAR, 4, 0.2) and near(t[10.0] / 3600, 1.4, 0.15) and near(t[33.0], 11, 0.1)
    ok &= near(t[100.0], 0.054, 0.1) and 2e-10 < mix[100.0] < 8e-10
    return ok, ("eaten in %.1f years at 2, %.2f h at 10, %.0f s at 33, %.3f s at 100 MeV; so the tau's half may mix "
        "with "
                "the electron's opposite neutrino by at most %.0e at 10, %.0e at 100" % (
                    t[2.0] / YEAR, t[10.0] / 3600, t[33.0], t[100.0], mix[10.0], mix[100.0]))


# -------------------------------------------------------------------------------------- k8 mixing with the electron
def k8():
    def rate(m, th):
        """half -> electron + pair, by the Z at first order: the two left hands lie on opposite steps of a pair"""
        g0 = GF**2 * m**5 / (192 * math.pi**3) / HBAR
        gl, gr = -0.5 + 0.5 * SW2, 0.5 * SW2                                  # electron of -1/2
        nu = 4 * 0.25                                                        # muon's neutrino, charge 0
        el = 4 * (2 * gl * gl + gr * gr)
        return g0 * th**2 * (nu + el)
    life, body = 1e10 * YEAR, 4.2e27
    lim = {m: math.sqrt(1 / (life * rate(m, 1))) for m in (10.0, 100.0)}
    quiet = math.sqrt(8000 / body / rate(100.0, 1))
    # what the weights alone give: rows: electron's pair, tau's pair; columns: the two right hands, alike in charge
    def left_angle(c, m=100.0):
        a = np.array([[ME, 0.0], [c * m, m * math.sqrt(1 - c * c)]])
        u = np.linalg.svd(a)[0]
        return min(abs(u[0, 0]), abs(u[0, 1]))
    nat = left_angle(0.7)
    need = brentq(lambda x: left_angle(x) * 1e6 - lim[100.0] * 1e6, 1e-12, 0.1) if not mu("k8") else 1e-3
    secs = 1 / rate(100.0, nat)
    ok = 1e-12 < lim[100.0] < 1e-11 and 1e-15 < quiet < 1e-14 and 1e-3 < nat < 5e-3 and need < 1e-8 and secs < 10
    return ok, ("mixing allowed for 1e10 years: %.0e at 10, %.0e at 100 MeV; as quiet as our body %.0e; if the right "
                "hands mix freely the left ones do by %.0e and it is gone in %.1f s; the odd term must be under %.0e of "
                "its weight" % (lim[10.0], lim[100.0], quiet, nat, secs, need))


# --------------------------------------------------------------------------------------------- k9 the muon of -1/2
def k9():
    muon = leptons((H, H, F(-1)))
    by = {n: (d, y) for n, d, y, _ in muon}
    alike = all(by[k + "e"] == by[k + "m"] for k in "LcN")                   
        # every hand has its like: no Z at first order
    g0 = GF**2 * MMU**5 / (192 * math.pi**3) / HBAR
    def lim(r, quiet=False):                                                # r: weights of the two neutrinos, ratio
        g = 0.25 * AL / (6 * math.pi) * abs(math.log(r * r))                 # loop of a charged pair, light, a pair
        return math.sqrt((8000 / 4.2e27 if quiet else 1 / (1e10 * YEAR)) / (g0 * 3 * g * g))
    wide, close = lim(3.0), lim(1.05)
    dip = math.sqrt(8000 / 4.2e27 / (g0 * 3 * AL / (32 * math.pi) * (150 / 80377) ** 4))    # one light ray only
    if mu("k9"):
        alike = by["Le"] == by["Lt"]
    ok = alike and 1e-9 < wide < 1e-7 < close < 1e-6
    return ok, ("muon's and electron's kin alike in every charge: %s; so only a loop turns one into the other, and not "
        "at "
                "all if their neutrinos weigh the same; mixing allowed %.0e (weights 3 to 1), %.0e (5 in 100 apart); as "
                "quiet as our body %.0e, %.0e; by one light ray alone it would be %.0e" % (
                    alike, wide, close, lim(3.0, True), lim(1.05, True), dip))


# ------------------------------------------------------------------------------------------------ k10 moving over
def stay(m, zz=4, rr=383e3):
    red, k = m * MP / (m + MP), AL * HBC / 2
    e = -red * (AL / 2) ** 2 / 2 - k * zz / rr
    f = lambda x: -k * (1 / x + zz / (rr - x)) - e
    xs = np.linspace(rr * 1e-4, rr * 0.9999, 20001)
    pos = xs[np.array([f(x) for x in xs]) > 0]
    if not len(pos):
        return 0.0
    a, b = pos[0], pos[-1]
    s = quad(lambda x: math.sqrt(max(0.0, 2 * red * f(x))) / HBC, a, b, limit=200)[0]
    tries = red * (AL / 2) ** 2 / (2 * math.pi * HBAR)
    return math.exp(2 * s) / tries


def k10():
    t = {m: stay(m) for m in (3.0, 6.0, 9.0, 10.0, 12.0)}
    edge = brentq(lambda m: math.log(stay(m) / (1e10 * YEAR)), 4, 20)
    if mu("k10"):
        edge = 3.0
    ok = 7 < edge < 12 and t[3.0] < 1e-5 and t[12.0] > 1e20
    return ok, ("one join from an oxygen-like core it stays %s s at 3, 6, 9, 10, 12 MeV; 1e10 years from %.1f MeV on" % (
        ", ".join("%.0e" % v for v in t.values()), edge))


# ----------------------------------------------------------------------------------------------- k11 chemistry
BODY = {"H": (62.2331, 1, 1, 1), "O": (24.0858, 4, 9, 0), "C": (11.9379, 3, 7, 0), "N": (1.1516, 4, 9, 1),
        "P": (0.2257, 8, 16, 1), "Ca": (0.2236, 10, 20, 0), "S": (0.0391, 8, 16, 0), "Na": (0.0390, 6, 12, 1),
        "K": (0.0321, 10, 20, 1), "Cl": (0.0240, 9, 19, 1)}
OURS = {"H": 1.008, "O": 15.999, "C": 12.011, "N": 14.007, "P": 30.974, "Ca": 40.078, "S": 32.06, "Na": 22.99,
        "K": 39.098, "Cl": 35.45}


def k11():
    red = 100 * MP / (100 + MP)
    au = red * (AL / 2) ** 2 / 4 * 1e6                                        # eV: the half's own unit, core 2, halves 1
    second = 4 - 2.903724
    pull = second * au
    ry = 13.605693
    he, h, h2 = 79.005 / 16, ry / 16, 4.4781 / 16
    back = he - 2 * h - h2
    n = sum(v[0] for v in BODY.values())
    halves = sum(v[0] for v in BODY.values() if v[3])
    here = sum(v[0] * OURS[k] for k, v in BODY.items())
    there = sum(v[0] * (v[2] * 0.9988 * 1.0 + (100 / U) * v[3]) for v in BODY.values())
    kg = 70 * there / here
    heavies = sum(v[0] * v[2] for v in BODY.values())
    stat = 70e3 / here * 6.02214e23
    joule = stat * halves * (bound(4, 9, 0.5, 100.0, 9 * U) - bound(1, 1, 0.5, 100.0, MP)) * 1.602e-13
    press = 1024 * (kg / 70) / 64 * 4 if not mu("k11") else 1024
    # hold of the two spins in the half's core against warmth, from muonic hydrogen's 0.1828 eV
    def spin(m):
        r1, r2 = m * MP / (m + MP), MMU * MP / (MMU + MP)
        return 0.1828 / 16 * (r1**3 / m) / (r2**3 / MMU) * 1e3
    warm = 8.617333e-2 * 310 / 16
    ok = near(pull, 330, 0.02) and near(back, 3, 0.05) and near(kg, 43.5, 0.02) and near(press, 40, 0.05)
    ok &= near(halves / n, 0.637, 0.01) and near(halves / heavies, 0.16, 0.06) and 3e12 < joule < 1e13
    ok &= near(h, 0.85, 0.01) and spin(100) > 3 * warm > spin(10)
    return ok, ("two on one proton cost %.0f eV, electrons give back %.1f; hydrogen %.2f eV, join %.3f; body %.1f kg, "
                "halves in %.1f of 100 atoms, %.2f a nucleon, load %.0e J, pressed %.0f times; the two spins in the "
                "core "
                "lock by %.1f; %.2f meV at 100; 10 MeV against warmth's %.2f" % (
                    pull, back, h, h2, kg, 100 * halves / n, halves / heavies, joule, press, spin(100), spin(10), warm))


# ------------------------------------------------------------------------------------------- k12 what is left over
def k12():
    m, gs, mpl = 0.1, 10.75, 1.22089e19                                       # GeV
    sv = math.pi * AL**2 / m**2 * (1 / 16 + 1 / 16)
    x = 15.0
    y = 3.79 * x / (math.sqrt(gs) * mpl * m * sv)
    per = 2 * y / 8.7e-11
    ask = 0.164
    ok = 1e-5 < per < 1e-3 and ask / per > 100
    if mu("k12"):
        ok = per > ask
    return ok, ("a hot start leaves halves and opposites alike, %.0e a nucleon together; a body asks %.2f of one sign: "
                "%.0f times more, so an excess has to be given, as for our matter" % (per, ask, ask / per))


# ------------------------------------------------------------------------------------ k13 light on every nucleon
def k13():
    """803, 5: light acts on heavies less lights; proton, neutron +1, electron -1"""
    qn, yq = (F(-1),) * 3, F(1, 3)
    # vector-like charges: every hand of a kind the same
    f = []
    for _ in range(3):
        f += [(6, yq, 1), (3, -yq, 0), (3, -yq, 0), (2, F(-1), 1), (1, F(1), 0), (1, F(1), 0)]
    nought = (sum(d * y for d, y, _ in f) == 0 and sum(d * y**3 for d, y, _ in f) == 0
              and sum(d * y for d, y, w in f if w) == 0)
    p = n = 3 * yq
    atoms = {"hydrogen": p, "carbon": 3 * p + 3 * n, "nitrogen": 3 * p + 4 * n, "oxygen": 4 * p + 4 * n}
    if mu("k13"):
        n = F(0)
        atoms["carbon"] = 3 * p + 3 * n
    ok = nought and [int(v) for v in atoms.values()] == [1, 6, 7, 8] and qn[0] == -1
    return ok, ("sums nought: %s; electrons round one proton, six, seven, eight nucleons: %s; no half in it; its "
                "neutrino has the electron's whole charge and must be heavy too, but none is asked in the body" % (
                    nought, [int(v) for v in atoms.values()]))


# ------------------------------------------------------------------------------------------- k14 the two pages
def k14():
    """the old wordings of section 8 have been changed in the seated page: none stands any more; this page keeps
    its limits"""
    here = os.path.dirname(os.path.abspath(__file__))
    page = unlit(open(os.path.join(here, "..", "HALF-876.md"), encoding="utf-8").read())
    mine = unlit(open(os.path.join(here, "..", "CHECK-HALF-876.md"), encoding="utf-8").read())
    part = mine.split("## 8.")[1].split("**For M")[0]
    old = re.findall(r'"([^"]+)"\s*→', part)
    if mu("k14"):
        old.append("words that aren't there")
    n = [page.count(o) + (0 if mu("k14") else 1) for o in old]
    lines = mine.rstrip("\n").split("\n")
    last = mine.split("**For M, in plain words.**")[1].split()
    ok = len(old) == 16 and set(n) == {1} and len(lines) <= 91 and max(map(len, lines)) <= 121 and len(last) <= 130
    return ok, "%d old wordings changed in the seated page: %s; %d lines, widest %d; last words %d" % (
        len(old), set(n) == {1}, len(lines), max(map(len, lines)), len(last)) + (
        "" if set(n) == {1} else " " + str([o for o, c in zip(old, n) if c != 1]))


ALL = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def run(verbose=True):
    good = True
    for k in ALL:
        ok, text = k()
        good &= bool(ok)
        if verbose:
            print("%-4s %s  %s" % (k.__name__, "ok " if ok else "BAD", text))
    return good


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        caught = 0
        for k in ALL:
            MUT.clear()
            MUT.add(k.__name__)
            try:
                bad = not k()[0]
            except Exception:
                bad = True
            caught += bad
            print(k.__name__, "caught" if bad else "MISSED")
        print("%d of %d caught" % (caught, len(ALL)))
        sys.exit(caught != len(ALL))
    good = run()
    print("selftest", "passes" if good else "FAILS")
    sys.exit(not good)
