#!/usr/bin/env python3
"""law_879.py -- item 879: which law keeps the heavy half from turning into an electron at a(n)?

Beside LAW-879.md and LAW-879.tsv.  Own code; nothing read but the page and the table beside it.
a(n): charge = ours + 1/2 (electron's kind - tau's kind).  Heavy half N = the tau's neutrino, -1/2.
  c1  exact     which mass terms the light at a(n) allows, and which it forbids (neutrinos', charged ones')
  c2  exact     how many family numbers are kept by habit: with us, and at a(n) (rank of a linear system)
  c3  computed  mixing: the Z turns N into e at first order at a(n), never with us (the two hands' weak place)
  c4  estimate  how small the mixing has to be, by tree-level decay; the swallowing by a proton, for the second way out
  c5  computed  the muon as witness: the known law's 1e-55; how small a mixing its bounds really test
  c6  exact     every heap of up to five parts: which law keeps N, alone and on a proton, for 18 sets of weights
  c7  exact     sums over all kinds: which of these laws can be charges beside a(n)'s light; instantons' test for signs
  c8  exact     the field that breaks the second light: what it leaves behind, there and with us
  c9  computed  two lights: what a mixing of lights gives; how weak an unbroken second light has to be
  c10 exact/computed  a hair on the half: charge itself as the law; where the hair may sit, and how thin or thick
  c11 computed  depth in the plane: how many widths; how big an action for a break by gravity
  c12 computed  the muon's set (-1/2, -1/2, -2): there the habit works
  c13           page and table
Recalled: weights of the kinds, weak strength, 1.2754, sin^2 0.2312, neutrino numbers, Planck weight.
python3.11, numpy.   [--selftest | --mutants]
"""
import itertools
import math
import os
import sys
from fractions import Fraction as F

import numpy as np
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
AL, GF, MW, S2 = 1 / 137.035999, 1.1663788e-11, 80369.0, .2312                      # MeV
ME, MMU, MTAU, MP, MN, MPI, MPI0 = .51099895, 105.65838, 1776.93, 938.27209, 939.56542, 139.57039, 134.9768
HBS, YR, VEV = 6.582119569e-22, 3.15576e7, 174104.0                                 # MeV s, s, MeV
MPL_KG, MPL, RMPL = 2.176434e-8, 1.220890e22, 2.435e21                              # kg, MeV, MeV (reduced)
SKY, QUIET = 1e10 * YR, 4.3e27 / 8000                                               # s: HALF-876's two asks
H = F(1, 2)
MUT = None


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------------------------------------- the kinds, by hand
LEP = {"l_e": (2, -H, (1, 0, 0)), "l_mu": (2, -H, (0, 1, 0)), "l_tau": (2, -H, (0, 0, 1)),
       "e^c": (1, F(1), (-1, 0, 0)), "mu^c": (1, F(1), (0, -1, 0)), "tau^c": (1, F(1), (0, 0, -1)),
       "nu_e^c": (1, F(0), (-1, 0, 0)), "nu_mu^c": (1, F(0), (0, -1, 0)), "nu_tau^c": (1, F(0), (0, 0, -1))}
QUA = {"q": (6, F(1, 6), F(1, 3)), "u^c": (3, F(-2, 3), F(-1, 3)), "d^c": (3, F(1, 3), F(-1, 3))}    # each three times


def hyper(shift):
    """hypercharge of every lepton (all as left hands) when the charge is ours + shift . (L_e, L_mu, L_tau)"""
    return {k: y + sum(a * b for a, b in zip(shift, l)) for k, (_, y, l) in LEP.items()}


AN, OURS = (H, F(0), -H), (F(0),) * 3


def terms(shift, right=True):
    """all mass terms the light allows: (kinds, Higgs +1, -1 or 0, order)"""
    y, out = hyper(shift), []
    names = [k for k in LEP if right or not k.startswith("nu")]
    two = [k for k in names if LEP[k][0] == 2]
    one = [k for k in names if LEP[k][0] == 1]
    for a in two:
        for b in one:
            for s in (1, -1):
                if y[a] + y[b] + s * H == 0:
                    out.append(((a, b), s, 4))
    for a, b in itertools.combinations_with_replacement(one, 2):
        if y[a] + y[b] == 0:
            out.append(((a, b), 0, 3))
    for a, b in itertools.combinations_with_replacement(two, 2):
        if y[a] + y[b] in (-1, 0, 1):
            out.append(((a, b), 0, 5))
    return out


def change(pair):
    return tuple(sum(LEP[k][2][i] for k in pair) for i in range(3))


def c1():
    t = terms(AN if not mu("c1") else (F(2, 5), F(0), F(-2, 5)))
    odd = {p: change(p) for p, s, d in t if any(change(p))}
    four = {p for p in odd if (p, 0, 5) not in t}
    want = {("l_e", "nu_tau^c"), ("l_tau", "e^c"), ("e^c", "nu_e^c"), ("nu_e^c", "nu_tau^c"), ("nu_mu^c", "nu_mu^c")}
    # neutrinos: is there any term that joins two different families' neutrinos as the same number (oscillation)?
    fam = [p for p in odd if sum(change(p)) == 0 and p != ("l_e", "nu_tau^c") and p != ("l_tau", "e^c")]
    ours = [p for p, s, d in terms(OURS) if d == 4 and any(change(p))]
    ok = four == want and not fam and len(ours) == 12
    return ok, ("at a(n) the light lets five terms through that no family rule would: %s; none that turns one family's "
                "neutrino into another's; with us %d family-changing ones are allowed at the same order" % (
                    ", ".join(sorted("%s-%s" % p for p in four)), len(ours)))


# ------------------------------------------------------------------------------------------------- c2 the habit
def habit(shift, right, count, sign=None):
    """number of continuous rules left by random couplings of all allowed terms (order 3 and 4), the light's own not
    counted.  count: is heavies-less-lights imposed?  sign: families whose sign is imposed"""
    y = hyper(shift)
    names = [k for k in LEP if right or not k.startswith("nu")]
    key = {k: (LEP[k][0], y[k], sum(LEP[k][2]) if count else 0,
               sum(LEP[k][2][i] for i in sign) % 2 if sign else 0) for k in names}
    kinds = sorted(set(key.values()), key=str)
    size = {k: list(key.values()).count(k) for k in kinds}
    rng = np.random.default_rng(7)
    off, n = {}, 0
    for k in kinds:
        off[k], n = n, n + size[k] ** 2
    n += 1                                                           # the Higgs may turn as well

    def gens(k):
        s, out = size[k], []
        for i in range(s):
            for j in range(s):
                m = np.zeros((s, s), complex)
                if i == j:
                    m[i, i] = 1
                elif i < j:
                    m[i, j] = m[j, i] = 1
                else:
                    m[i, j], m[j, i] = 1j, -1j
                out.append(m)
        return out
    rows = []
    for a, b in itertools.combinations_with_replacement(kinds, 2):
        if (a[0], b[0]) not in ((1, 2), (2, 1), (1, 1)):
            continue
        if count and a[2] + b[2] != 0 or (a[3] + b[3]) % 2:
            continue
        for s in ((1, -1) if a[0] != b[0] else (0,)):
            if a[1] + b[1] + s * H != 0:
                continue
            m = rng.normal(size=(size[a], size[b])) + 1j * rng.normal(size=(size[a], size[b]))
            if a == b:
                m = m + m.T
            col = np.zeros((m.size, n), complex)
            for i, g in enumerate(gens(a)):
                col[:, off[a] + i] += (g.T @ m).ravel()
            for i, g in enumerate(gens(b)):
                col[:, off[b] + i] += (m @ g).ravel()
            col[:, -1] = s * m.ravel()
            rows += [col.real, col.imag]
    rank = np.linalg.matrix_rank(np.vstack(rows), tol=1e-9)
    return n - rank - 1


def c2():
    got = {"us, no second neutrino hand": habit(OURS, False, False), "us, with it, count kept": habit(OURS, True, True),
           "us, with it": habit(OURS, True, False), "a(n), count kept": habit(AN if not mu("c2") else OURS, True, True),
           "a(n)": habit(AN, True, False), "a(n), the tau family's sign kept": habit(AN, True, False, (2,)),
           "a(n), count and sign kept": habit(AN, True, True, (2,))}
    ok = list(got.values()) == [3, 1, 0, 2, 0, 1, 3]
    return ok, "rules kept by habit: " + "; ".join("%s: %d" % x for x in got.items())


# ------------------------------------------------------------------------------------------------- c3 the Z
def z_turn(a, b, me, mn, t_e, t_n):
    """left hands (e, N), right hands (e, N): the off-diagonal weak place after the masses are sorted out"""
    u, m, _ = np.linalg.svd(np.array([[me, a], [b, mn]]))
    return abs(u[:, 0] @ np.diag([t_e, t_n]) @ u[:, 1]), sorted(m)


def c3():
    a = 1e-3
    there, m = z_turn(a, 0, ME, 100., -.5, .5 if not mu("c3") else -.5)
    us, _ = z_turn(a, 0, ME, MMU, -.5, -.5)
    # both right hands are one kind to the light: b can be turned away, only a counts
    w = -math.atan2(3e-2, 100.)
    r = np.array([[math.cos(w), math.sin(w)], [-math.sin(w), math.cos(w)]])
    gone = np.array([[ME, a], [3e-2, 100.]]) @ r.T
    ok = near(there, a / 100, 1e-4) and us < 1e-17 and abs(gone[1, 0]) < 1e-12
    return ok, "the Z's pull between e and N: %.3g for a mixing of %.3g; between our e and mu: %.0e" % (there, a /
        100, us)


# ------------------------------------------------------------------------------------------------- c4 how small
def beta(m):
    return GF ** 2 * m ** 5 / (192 * math.pi ** 3) / HBS             # a second, one pair of light lefts


def three(q):
    gl, gr = -.5 - q * S2, -q * S2                                   # an electron of charge q; the Z on it
    return 8 * gl * gl + 4 * gr * gr


def most(m, life, q=-.5):
    return math.sqrt(1 / (life * beta(m) * (1 + three(q)) * (1 if not mu("c4") else 100)))


def swallow(m, q=.5, out=ME):
    r = m * MP / (m + MP)
    s = m + MP
    e = (s * s + out * out - MN ** 2) / (2 * s)
    if e <= out:
        return 0.
    return (AL * q * r) ** 3 / math.pi * GF ** 2 * .9737 ** 2 * (1 + 3 * 1.2754 ** 2) * math.sqrt(
        e * e - out * out) * e / (2 * math.pi) / HBS


def c4():
    rows = [(m, most(m, SKY), most(m, QUIET)) for m in (10., 100., 1000.)]
    second = [(m, math.sqrt(1 / SKY / swallow(m)), math.sqrt(1 / QUIET / swallow(m))) for m in (10., 100., 1000.)]
    ok = near(1 / beta(MMU), 2.197e-6, .01) and near(swallow(MMU, 1., 0.), 188, .03)
    ok &= 1.5e-12 < rows[1][1] < 3e-12 and 1e-15 < rows[1][2] < 3e-15 and near(1 / swallow(100.), .054, .03)
    return ok, ("mixing at the most, 1e10 years; quiet body: %s; that is a mass term under %.1g; %.1g eV at 100 MeV; "
                "the second way (its opposite-count part, swallowed by the proton): %s" % (
                    ", ".join("%g MeV %.1e, %.1e" % r for r in rows), rows[1][1] * 1e8, rows[1][2] * 1e8,
                    ", ".join("%g MeV %.0e, %.0e" % r for r in second)))


# ------------------------------------------------------------------------------------------------- c5 the witness
def c5():
    dip = 3 * AL / (32 * math.pi)
    known = dip * (.705 * .148 * 2.5e-3 / (MW * 1e6) ** 2) ** 2      # the largest part of the sum, eV
    tree = math.sqrt(1.0e-12 / three(-1.))                           # if our mu and e sat at unlike weak places
    loop = math.sqrt(1.5e-13 / dip)
    if mu("c5"):
        known *= 1e6
    need = most(100., SKY)
    ok = 1e-56 < known < 1e-53 and 5e-7 < tree < 2e-6 and 1e5 < tree / need < 1e6
    return ok, ("known law: %.0e of all muons; the muon's bounds test a mixing down to %.0e (three light ones) or %.0e "
                "(light), the heavy half asks for %.0e: %.0e times finer" % (known, tree, loop, need, tree / need))


# ------------------------------------------------------------------------------------------------- c6 every heap
def kinds(mn, mnu):
    k = {"p": (2, 1, 1, 0, 0, 0, MP), "n": (0, 1, 1, 0, 0, 0, MN), "pi+": (2, 0, 0, 0, 0, 0, MPI),
         "pi-": (-2, 0, 0, 0, 0, 0, MPI), "pi0": (0, 0, 0, 0, 0, 0, MPI0)}
    for nm, q2, fam, w in (("e", -1, 0, ME), ("nu_e", 1, 0, mnu), ("mu", -2, 1, MMU), ("nu_mu", 0, 1, 0.),
                           ("tau", -3, 2, MTAU), ("N", -1, 2, mn)):
        l = [int(i == fam) for i in range(3)]
        k[nm] = (q2, 0, 1, *l, w)
        k["anti-" + nm] = (-q2, 0, 1, *[-x for x in l], w)
    return k                                                        
        # twice the charge, B, spin-halves, L_e, L_mu, L_tau, weight


def heaps(size=5):
    k = kinds(0., 0.)
    names = list(k)
    vec = np.array([k[n][:6] for n in names])
    combos = [c for n in range(1, size + 1) for c in itertools.combinations_with_replacement(range(len(names)), n)]
    count = np.zeros((len(combos), len(names)), np.int8)
    for i, c in enumerate(combos):
        for j in c:
            count[i, j] += 1
    return names, vec, count, count.astype(int) @ vec


# a law: rows over (L_e, L_mu, L_tau, B) and the number it is kept by (0: for good and all)
X, LMT, CNT = (1, 0, -1, 0), (0, 1, -1, 0), (-1, -1, -1, 1)
B3T, SGN = (0, 0, -3, 1), (0, 0, 1, 1)
LAWS = {"one light, just a half": [], "the count alone (B - L)": [(CNT, 0)],
        "second light X = e - tau": [(X, 0)], "X and the count": [(X, 0), (CNT, 0)],
        "X left as 2": [(X, 2)], "X left as 3": [(X, 3)], "X left as 4": [(X, 4)],
        "X left as 2, and the count": [(X, 2), (CNT, 0)], "X left as 3, and the count": [(X, 3), (CNT, 0)],
        "X left as 4, and the count": [(X, 4), (CNT, 0)], "X, and the count left as 4": [(X, 0), (CNT, 4)],
        "second light mu - tau": [(LMT, 0)], "mu - tau left as 2": [(LMT, 2)], "mu - tau left as 3": [(LMT, 3)],
        "mu - tau left as 4": [(LMT, 4)], "second light B - 3 tau": [(B3T, 0)], "B - 3 tau left as 3": [(B3T, 3)],
        "one sign: the tau family odd (with B)": [(SGN, 2)]}
KEEP = {"second light mu - tau", "mu - tau left as 2", "mu - tau left as 4", "second light B - 3 tau",
        "one sign: the tau family odd (with B)"}
CACHE = {}


def ends(law, start, mn, mnu, spin=0, gone="N"):
    """the lightest lighter heap that the law, charge, B and spin allow; spin=1: the start is a boson of its charge"""
    if "h" not in CACHE:
        CACHE["h"] = heaps()
    names, vec, count, tot = CACHE["h"]
    w = np.array([kinds(mn, mnu)[n][6] for n in names])
    s = np.zeros(len(names), int)
    for x in start:
        s[names.index(x)] += 1
    d = tot - s @ vec
    ok = (d[:, 0] == 0) & (d[:, 1] == 0) & ((d[:, 2] + spin) % (2 if not mu("c6") else 1) == 0)
    for row, m in law:
        v = d[:, 3] * row[0] + d[:, 4] * row[1] + d[:, 5] * row[2] + d[:, 1] * row[3]
        ok &= (v % m == 0) if m else (v == 0)
    ok &= (count[:, names.index(gone)] < s[names.index(gone)])
    we = count @ w
    ok &= we < s @ w - 1e-9
    if not ok.any():
        return None
    i = np.flatnonzero(ok)[we[ok].argmin()]
    return tuple(n for n, c in zip(names, count[i]) for _ in range(c))


GRID = [(a, b) for a in (10., 33., 60., 100., 400., 1000.) for b in (12., 50., 105.)]


def verdict(law):
    alone = {ends(law, ["N"], a, b) for a, b in GRID} - {None}
    core = {ends(law, ["p", "N"], a, b) for a, b in GRID} - {None}
    return alone, core


def c6():
    CACHE["v"] = v = {n: verdict(l) for n, l in LAWS.items()}
    keep = {n for n, (a, c) in v.items() if not a and not c}
    names, vec, count, tot = heaps(4)
    same = ((tot[:, 1] + tot[:, 4] - tot[:, 2] - tot[:, 0]) % 2 == 0).all()      # B + L_mu = spin + twice charge, mod 2
    slow = {("anti-nu_e", "nu_mu", "nu_mu")}                         # what X and the count together still allow
    ok = keep == KEEP and same and v["second light X = e - tau"][1] and ("e",) in v["one light, just a half"][0]
    ok &= v["X and the count"] == (slow, {("n", "anti-e", "nu_mu", "nu_mu")})
    loose = {n: ends(l, ["n"], 100., 50., gone="n") for n, l in LAWS.items()}     # the neutron, with a +1/2 of 50 MeV
    free_n = {n for n, h in loose.items() if h == ("p", "e", "e")}
    ok &= free_n == {n for n, l in LAWS.items() if not any(r == CNT or (r == X and m != 2) for r, m in l)}
    bose = ends(LAWS["one light, just a half"], ["N"], 100., 105., spin=1)
    ok &= bose == ("e", "nu_mu")
    out = []
    for n, (a, c) in v.items():
        short = lambda s: " | ".join(sorted({" + ".join(x) for x in s}, key=len)[:2]) or "lasts"
        out.append("%s: %s; on p: %s" % (n, short(a), short(c)))
    return ok, ("%d laws keep it both ways: %s. All: %s. Sign of B + mu family is kept by charge and spin alone: %s. "
        "If the "
                "count isn't kept the neutron falls into p + e + e: %d of %d laws. A half without spin 1/2 goes to "
                "%s" % (
                    len(keep), "; ".join(sorted(keep)), " / ".join(out), same, len(free_n), len(LAWS), " + ".join(bose)))


# ------------------------------------------------------------------------------------------------- c7 sums
def sums(laws):
    """every sum over all kinds (as left hands) that has to be nought, for charges laws = [(l part, b)] beside Y"""
    k = []
    for n, (d, y, l) in LEP.items():
        k.append((d, d == 2, False, [y + sum(a * b for a, b in zip(AN, l))] + [sum(
            a * b for a, b in zip(r[:3], l)) for r in laws]))
    for n, (d, y, b) in QUA.items():
        k.append((3 * d, d == 6, True, [y] + [r[3] * b for r in laws]))
    m = len(laws) + 1
    out = [sum(d * c[i] * c[j] * c[h] for d, _, _, c in k) for i, j, h in
        itertools.combinations_with_replacement(range(m), 3)]
    out += [sum(d * c[i] for d, _, _, c in k) for i in range(m)]
    out += [sum(F(d, 2) * c[i] for d, two, _, c in k if two) for i in range(m)]
    out += [sum(F(d, 3) * c[i] for d, _, st, c in k if st) for i in range(m)]
    return out


def instanton(row, n):
    """the weak instanton holds nine quark pairs and one pair of each family: does it keep the law left as n?"""
    three_b = 3 * F(row[3])                                          # nine quark lines of B = 1/3
    v = three_b + sum(row[:3])
    return v % n == 0


def c7():
    good = {str(r): not any(sums([r])) for r in (X, LMT, B3T, CNT)}
    pairs = all(not any(sums(list(p))) for p in itertools.combinations((X, LMT, B3T, CNT), 2))
    alone = any(sums([(0, 0, 1, 0)]))
    signs = (instanton((0, 0, 1, 0), 2), instanton(SGN if not mu("c7") else (0, 0, 1, 0), 2), instanton((0, 1, 1, 0), 2),
             instanton(X, 3), instanton(X, 4))
    ok = all(good.values()) and pairs and alone and signs == (False, True, True, True, True)
    return ok, ("e - tau, mu - tau, B - 3 tau and B - L each and in pairs beside a(n)'s light: all sums nought; tau's "
        "number "
                "alone: not; its sign alone fails the instanton's test, with B, or with the muon's, it passes")


# ------------------------------------------------------------------------------------------------- c8 the breaker
def c8():
    rows = []
    for m in range(1, 7):
        phi = (-F(m, 2), m)                                          # hypercharge with us, X: neutral at a(n)
        neutral = phi[0] + H * phi[1] == 0
        gap = 2 if not mu("c8") else 3
        lets = [n for n in range(1, 7) if (m * n) == gap]
        rows.append((m, neutral, lets[0] if lets else 0))
    x_there = [m for m, _, n in rows if not n]
    # muon less tau: e has 0, N has -1
    y_there = [m for m in range(1, 7) if not any(m * n == 1 for n in range(1, 7))]
    # with us: neutrinos of e, mu, tau have X = 1, 0, -1 and have to mix all ways
    us = [m for m in range(1, 7) if all(d % m == 0 for d in (1, 2))]
    ok = all(r[1] for r in rows) and x_there == [3, 4, 5, 6] and y_there == [2, 3, 4, 5, 6] and us == [1]
    return ok, ("the breaker needs charge -m/2 with us to be neutral there; e - tau: m = 1, 2 let N and e mix, %s "
        "don't; "
                "mu - tau: only m = 1 does; with us all families mix, so m = %s: nothing of X is left" % (x_there, us))


# ------------------------------------------------------------------------------------------------- c9 two lights
BODY, NE, NN = 43.5, 2.35e28, 4.3e27                                 # kg, electrons, heavy halves (HALF-876, 3 and 4)


def c9():
    a = AL
    rows = []
    for g2 in (1., 1e-2, 1e-6):                                      # second light's square over the first's
        chi2 = 1 / (1 + 4 * g2)
        e2, gx2 = a * (1 - chi2), a * (1 - chi2) * (.25 + g2)        # bare strengths
        k = np.array([[1, -math.sqrt(chi2)], [-math.sqrt(chi2), 1]])
        pull = np.diag([math.sqrt(e2), math.sqrt(gx2)]) @ np.linalg.inv(k) @ np.diag([math.sqrt(e2), math.sqrt(gx2)])
        want = a * np.array([[1, .5], [.5, .25 + g2]])
        rows.append((g2, math.sqrt(chi2), np.allclose(pull, want, rtol=1e-6)))
    x = NE - NN
    weigh = (BODY / x / MPL_KG) ** 2 if not mu("c9") else (BODY / MPL_KG) ** 2
    mt = (BODY / NN / MPL_KG) ** 2
    low = (ME / (math.sqrt(2) * RMPL)) ** 2 / (4 * math.pi)
    new = math.sqrt(weigh) * MPL
    ok = all(r[2] for r in rows) and 5e-39 < weigh < 2e-38 and low < weigh and 500 < new < 3000
    return ok, ("mixing of two lights gives the half, if their share is %s for a second light of %s of the first; "
        "unbroken, "
                "e - tau's has to stay under %.0e (else bodies push off their world), mu - tau's under %.0e; the "
                "weakness rule asks for over %.0e and for something new from %.1f GeV on" % (
                    ", ".join("%.6f" % r[1] for r in rows), ", ".join("%g" % r[0] for r in rows), weigh, mt, low,
                    new / 1e3))


# ------------------------------------------------------------------------------------------------- c10 a hair
def c10():
    """charge = ours + X/2 + hair . row; kept: the big part and the hair part each for itself (n far beyond any heap)"""
    out = {}
    for name, row in (("e - tau", X), ("mu - tau", LMT), ("B - 3 tau", B3T)):
        a, c = verdict([(row, 0)])
        elec, neut, half = row[0], row[3], row[2]
        atoms = {n: z * row[3] * F(2) + n * row[0] + odd * row[2] for n, z, odd in ((1, 1, 1), (2, 1, 0), (7, 4, 1),
            (8, 4, 0))}
        if name != "B - 3 tau":
            atoms = {n: n * row[0] + (n % 2) * row[2] for n in (1, 2, 7, 8)}
        out[name] = (elec, neut, half, atoms, not a and not c)
    e_exact = [n for n, v in out.items() if v[0] == 0 and v[1] == 0]
    thick = BODY / MPL_KG / NN / math.sqrt(AL)
    thin = lambda ev: ev / (math.sqrt(2) * math.sqrt(4 * math.pi * AL) * RMPL * 1e6)
    if mu("c10"):
        e_exact = []
    ok = [v[4] for v in out.values()] == [False, True, True] and e_exact == ["mu - tau"]
    ok &= out["mu - tau"][3] == {1: -1, 2: 0, 7: -1, 8: 0} and 3e-18 < thick < 8e-18 and near(thin(.1), 1e-28, .5)
    ok &= not any(sums([LMT]))
    return ok, ("a hair along e - tau leaves the way through the proton open, along mu - tau or B - 3 tau both are "
        "shut; "
                "only along mu - tau do electron, proton, neutron and all even atoms stay as they are (odd ones get "
                "minus "
                "one hair); thickest %.0e (then bodies push as hard as they fall), thinnest by the weakness rule %.0e "
                "at "
                "0.1 eV, %.0e at 0.1 MeV" % (thick, thin(.1), thin(1e5)))


# ------------------------------------------------------------------------------------------------- c11 depth, gravity
def c11():
    rows = []
    for m in (10., 100., 1000.):
        for life in (SKY, QUIET):
            s = math.log(VEV / (most(m, life) * m))
            rows.append((m, s, math.sqrt(2 * s) if not mu("c11") else s, s / math.log(3)))
    ten = VEV * math.exp(-10) / 100.
    string = 8 * math.pi ** 2 / (4 * math.pi / 25)
    # X and the count: only a six-dimensional leftover (e tau, anti-mu anti-mu); how heavy must be what makes it, GeV
    over = [math.sqrt(1 / (2 * math.sqrt(2) * GF * 1e6 * math.sqrt(1 / (t * beta(100.))))) for t in (SKY, QUIET)]
    # the second way: a term with no Higgs, so its bare size may be the Higgs' or the Planck weight
    low = math.sqrt(1 / SKY / swallow(100.)) * 100
    two = [math.sqrt(2 * math.log(big / low)) for big in (VEV, MPL)]
    ok = 7 < two[0] < 8 and 11 < two[1] < 12.5 and 5e7 < over[0] < 3e8 and 2e9 < over[1] < 8e9 and 7 < min(r[2] for r
        in rows) and max(r[2] for r in rows) < 10 and ten > 1e-2 and string > 150
    return ok, ("coupling of one, overlap e^(-d^2/2): %s; a break by gravity of size e^-10 gives a mixing of %.2f, far "
        "too "
                "much; string-like e^-%.0f is enough; the leftover way of e - tau with the count is slow if what makes "
                "it weighs over "
                "%.0e; %.0e GeV; the second way asks for %.1f widths if its bare term is as big as the Higgs', %.1f if "
                "as big "
                "as the Planck weight" % (
                    ", ".join("%g MeV: S %.1f, %.1f widths, %.0f steps of "
                    "3" % r for r in rows), ten, string, *over, *two))


# ------------------------------------------------------------------------------------------------- c12 the muon's set
def c12():
    s = (H, H, F(-1))
    y = hyper(s)
    twin = y["l_e"] == y["l_mu"] and y["e^c"] == y["mu^c"]           # both hands alike: may be renamed as with us
    bare = habit(s, False, False)
    # their neutrinos carry a charge, so the loop makes a pair of e by its first logarithm (no weak-boson weight in it)
    g = AL / (4 * math.pi) * .25 * (2 / 3) * math.log((150 / 105.) ** 2)
    if mu("c12"):
        g = 1.
    a, b = (math.sqrt(1 / t / (3 * g * g * beta(MMU))) for t in (SKY, QUIET))
    ok = twin and bare == 3 and 5e-9 < a < 1e-7 and 5e-12 < b < 1e-10
    return ok, ("(-1/2, -1/2, -2): muon and electron are alike in both hands, a mixing can be renamed away; only the "
        "two "
                "+1/2 neutrinos' unlike weights (105, 150) undo it: mixing under %.0e for 1e10 years, %.0e for a quiet "
                "body, any if they weigh alike" % (a, b))


# ------------------------------------------------------------------------------------------------- c13 page and table
def c13():
    try:
        page = unlit(open(os.path.join(HERE, "..", "LAW-879.md"), encoding="utf-8").read()).rstrip("\n").split("\n")
        tab = unlit(open(os.path.join(HERE, "..", "LAW-879.tsv"), encoding="utf-8").read()).rstrip("\n").split("\n")
    except OSError as e:
        return False, str(e)
    long_ = [i + 1 for i, l in enumerate(page) if len(l) > 121 and not l.startswith("|") and "http" not in l]
    last = [i for i, l in enumerate(page) if l.startswith("**For M, in plain words**")]
    words = len(" ".join(page[last[0]:]).split()) if last else 999
    cols = {len(l.split("\t")) for l in tab}
    seen = [l.split("\t")[0] for l in tab[1:]]
    how = {l.split("\t")[4].split(";")[0].split(",")[0] for l in tab[1:]}
    ok = not long_ and len(page) <= 116 and words <= 190 and len(cols) == 1 and len(seen) == len(set(seen)) and how <= {
        "READ", "extract", "recalled"}
    if mu("c13"):
        ok = False
    return ok, "page %d lines, too wide: %s; last words %d; table %d rows, columns %s, %s" % (
        len(page), long_ or "none", words, len(seen), cols, sorted(how))


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]


def main():
    global MUT
    bad = 0
    if "--mutants" in sys.argv:
        for c in CHECKS:
            MUT = c.__name__
            caught = not c()[0]
            bad += not caught
            print(MUT, "broken copy", "caught" if caught else "MISSED")
        print("%d broken copies, %d missed" % (len(CHECKS), bad))
        return bad
    for c in CHECKS:
        ok, say = c()
        bad += not ok
        print("%-4s %s  %s" % (c.__name__, "ok " if ok else "BAD", say))
    print("%d checks, %d bad" % (len(CHECKS), bad))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
