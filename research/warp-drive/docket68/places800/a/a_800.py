#!/usr/bin/env python3
"""a_800.py: the white hole and README question put to a(n), elements 1 to 120 with twice the electrons (item 800).

Beside A-800.md and SHEET-a.tsv.  a(n) by POSITIONS-691.md, 4: our nuclei, our gravity, our light; an electron of half
our charge and of our mass; so 2n electrons round a nucleus of n.  Pairs: smallest and largest l.
  exact:    A1 (whole-charge rule on a closed surface; quarter spin), A3's counting, A5's scaling, A6's map, A7, A9
  computed: A2 (lowest states of a charge in P lines, on a net), A3 (lines), A4 (E, bits, times), A5 (own atom sum),
            A6, A8, A10, A12, A13
  estimate: A11 (how much of their matter stops hard light; what breaks a copy)
  READ:     a = 8.5e-18, 2.13e-16 m; l; writes 2.2e28, 9.3e28 clocks (WHITE-OURS-756); colour 1.03/a; lines 0.6 to
            1.2 of a unit field (CORE-792); a pole 57,000 or 454 TeV (779, 677); an old hole's life 4.5 min or 3 h
            (735); a copy dies of 2e-17 or 6e-16 of E (ENERGY-785, 0.5)
  recalled: standard atomic weights; what the crust and the sky are made of; how hard light is stopped; dry ice's 194.7 K
  assumed:  one light field for both planes, whose lines run from one to the other (767, 792); weak force as ours
  imported: lemmas/eight_positions.py (EIGHT, scaled, share), bits_shared.py (SYM), measure.py (a body's atoms)
Closed here, not used: how anything is read, decoded or sorted at position n; coupled sides; quiet states at a face.
Run: python3 a_800.py [--selftest | --mutants]
"""
import glob
import math
import os
import sys
import time
from fractions import Fraction as F

import numpy as np

sys.dont_write_bytecode = True                             # the record is read only
HERE = os.path.dirname(os.path.abspath(__file__))
C, HB, G, MU0 = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.25663706e-6
EV, QM, U, ME = 1.602176634e-19, 4.135667696e-15, 1.66053907e-27, 9.1093837e-31
A, ELL = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6)
WRITE, LIFE, POLE = (2.2e28, 9.3e28), (4.5 * 60, 3 * 3600.0), (57000e12, 454e12)
HALF = F(1, 2)                                             # their electron's charge, in ours
WEIGHT = {"H": 1.008, "Li": 6.94, "Be": 9.0122, "C": 12.011, "N": 14.007, "O": 15.999, "Ne": 20.180, "Na": 22.990,
          "Mg": 24.305, "Al": 26.982, "P": 30.974, "S": 32.06, "Cl": 35.45, "K": 39.098, "Ca": 40.078, "Fe": 55.845,
          "Zn": 65.38}
NAME = {1: "H", 3: "Li", 4: "Be", 6: "C", 7: "N", 8: "O", 10: "Ne", 11: "Na", 12: "Mg", 13: "Al", 15: "P", 16: "S",
        17: "Cl", 19: "K", 20: "Ca", 26: "Fe", 30: "Zn"}
Z = {v: k for k, v in NAME.items()}
Z.update({"Si": 14, "Ti": 22})
MUT, CACHE = None, {}


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def record():
    """the positions' own numbers, out of the record's scripts"""
    if "ep" not in CACHE:
        for d in [os.environ.get("DOCKET68", "")] + glob.glob("/home/*/*/research/warp-drive/docket68"):
            if d and os.path.exists(os.path.join(d, "lemmas", "eight_positions.py")):
                sys.path.insert(0, os.path.join(d, "lemmas"))
                break
        import eight_positions
        CACHE["ep"] = eight_positions
        CACHE["share"] = eight_positions.share()
        n, _ = eight_positions.measure.atom_counts()
        CACHE["atoms"] = {k: v for k, v in n.items() if k in Z and k != "Li"}
    return CACHE["ep"], CACHE["share"], CACHE["atoms"]


def hole(i):
    """energy (J), bits, clock (s), grain (J) of a hole of radius A[i] in five dimensions, G5 = G l"""
    a, l5 = A[i], G * ELL[i]
    return (3 * math.pi * C**4 * a * a / (8 * l5), math.pi**2 * a**3 * C**3 / (2 * l5 * HB) / math.log(2), a / C,
            1.03 * HB * C / a)


def lines(i):
    """lines of 4.3, counted in h/e: unit field from half a push on a ball of radius a"""
    s = 3 * C**4 / (8 * math.pi * G * ELL[i] ** 2)
    n = math.sqrt(MU0 * s) * 4 * math.pi * A[i] ** 2 / QM
    return 0.6 * n, 1.2 * n


# ------------------------------------------------------------------------------------------ A1 the whole-charge rule
def a1():
    """any wave of a charge on a closed surface: go round every small face, each edge once each way.  All turns
    together make nothing, so charge x lines is a whole number of turns.  Spin of charge beside pole: q P/2"""
    rng = np.random.default_rng(1)
    n, turn = 12, 0.0
    ex, ey, ez = (rng.uniform(-9, 9, (n + 1,) * 3) for _ in range(3))        # a phase for each edge of a cube's skin
    f = lambda a, b, c, d: np.angle(np.exp(1j * (a + b - c - d)))
    sides = [(ex[:-1, :-1, k], ey[1:, :-1, k], ex[:-1, 1:, k], ey[:-1, :-1, k], s) for k, s in ((0, -1), (n, 1))]
    sides += [(ey[k, :-1, :-1], ez[k, 1:, :-1], ey[k, :-1, 1:], ez[k, :-1, :-1], s) for k, s in ((0, -1), (n, 1))]
    sides += [(ez[:-1, k, :-1], ex[:-1, k, 1:], ez[1:, k, :-1], ex[:-1, k, :-1], s) for k, s in ((0, -1), (n, 1))]
    turn = sum(s * f(a, b, c, d).sum() for a, b, c, d, s in sides) / (2 * math.pi)
    whole = abs(turn - round(turn)) < 1e-9
    q = F(1) if mu("A1") else HALF
    allowed = [p for p in range(1, 13) if (q * p).denominator == 1]
    ours = [p for p in range(1, 13) if (F(1) * p).denominator == 1]
    back = math.cos(2 * math.pi * float(q))                 # their electron, once round one line of ours
    ok = whole and allowed == [2, 4, 6, 8, 10, 12] and len(ours) == 12 and near(back, -1, 1e-12) and q / 2 == F(1, 4)
    return ok, ("random edges on a closed skin turn %.6f times, whole; lines they allow, of 1 to 12: %s; we allow all; "
                "round one of our lines their electron comes back times %+.0f; beside one it has %s of spin" % (
                    turn, allowed, back, q / 2))


# ------------------------------------------------------------------------------------ A2 lanes: states a line gives
def lowest(k, n=12):
    """a charge on a closed n x n net with k whole turns through it: how many states lie together at the bottom"""
    phi, h = 2 * math.pi * float(k) / n**2, np.zeros((n * n, n * n), complex)
    at = lambda x, y: (x % n) * n + y % n
    for x in range(n):
        for y in range(n):
            h[at(x, y + 1), at(x, y)] -= np.exp(1j * phi * x)
            h[at(x + 1, y), at(x, y)] -= np.exp(-1j * phi * n * y) if x == n - 1 else 1
    e = np.linalg.eigvalsh(h + h.conj().T)
    gaps = np.diff(e[:3 * max(1, math.ceil(k)) + 3])
    return int(np.argmax(gaps)) + 1


def a2():
    p = 6
    q = 1.0 if mu("A2") else 0.5
    theirs, proton, sound = lowest(q * p), lowest(p), []
    for odd in (6, 7):
        sound.append(near(math.cos(2 * math.pi * q * odd), 1, 1e-9))         # does the net close?
    ok = theirs == 3 and proton == 6 and sound == [True, False]
    return ok, ("six of our lines hold %d lowest states of their electron and %d of a proton: half a lane for each of "
                "our lines; with 7 the net doesn't close" % (theirs, proton))


# --------------------------------------------------------------------------------------------------- A3 the count
def a3():
    ep, _, _ = record()
    small = {k: (HALF if v[3] else F(1)) for k, v in ep.EIGHT.items()}       # smallest loose charge at each position
    if mu("A3"):
        small["a"] = F(1)
    step = {}
    for k, q in small.items():
        step[k] = next(p for p in range(1, 9) if (p * q).denominator == 1 and p >= 1)
    r = [lines(i) for i in (0, 1)]
    cost = [POLE[i] * EV / hole(i)[0] for i in (0, 1)]
    ok = step["a"] == 2 and all(v == 1 for k, v in step.items() if k != "a") and near(r[0][1], 1.7e9, 0.03)
    return ok, ("lines in ours %.1e to %.1e, or %.1e to %.1e; in theirs %.1e to %.1e, or %.1e to %.1e; least step that "
                "suits both sides: %s; one pole more costs %.0e, %.0e of E" % (
                    *r[0], *r[1], *(x / step["a"] for t in r for x in t), step, *cost))


# ------------------------------------------------------------------------------------------ A4 amounts and readings
def a4():
    out = []
    for i in (0, 1):
        E, bits, clock, grain = hole(i)
        t = WRITE[i] * clock
        out.append((E, E / C**2, bits, 2 * A[i], grain / EV / 1e9, t, E / t,
                    math.sqrt(E / t / (4 * math.pi * 1361)) / 1e3, t / 16, A[i] / 4, bits * math.log10(2)))
    ep, _, _ = record()
    same = [x == y for x, y in zip(ep.EIGHT["a"], ep.EIGHT["x"])]           # first, last, neutrons, electrons, gravity
    if mu("A4"):
        same[4] = False
    pull = G * 5.972e24 / 6.371e6**2
    ok = same == [True, True, True, False, True] and near(out[0][0], 1.54e19, 0.02) and near(out[1][1], 6.8, 0.02)
    names = ("E J|kg|bits|dark spot m|grain GeV|release s|watts|sunlight at km|release in their atoms' beats, as "
             "s|radius by their atoms' rule, as m|odds 10^-").split("|")
    return ok, "; ".join("%s %.3g, %.3g" % (n, out[0][k], out[1][k]) for k, n in enumerate(names)) + (
        "; gravity, clocks as ours, a reading of 1.00; our Earth pulls %.1f there" % pull)


# ----------------------------------------------------------------------------------------- A5 element 1 is helium
def pair_atom(pull, push, box, n):
    """two alike electrons round one centre, each in the other's mean field; atomic units; energy and mean radius"""
    r = np.linspace(box / n, box, n)
    d = r[1] - r[0]
    off = np.full(n - 1, -0.5 / d**2)
    u = r * np.exp(-pull * r)
    from scipy.linalg import eigh_tridiagonal
    e = 0.0
    for _ in range(60):
        u /= math.sqrt((u * u).sum() * d)
        inner = np.cumsum(u * u) * d
        outer = np.cumsum((u * u / r)[::-1])[::-1] * d
        v = push * (inner / r + outer - u * u * d / r)
        w, x = eigh_tridiagonal(1 / d**2 - pull / r + v, off, select="i", select_range=(0, 0))
        new = np.abs(x[:, 0]) / math.sqrt(d)
        u, last, e = np.sqrt(0.5 * u * u + 0.5 * new * new), e, w[0]
        if abs(e - last) < 1e-11:
            break
    return 2 * e - (u * u * v).sum() * d, (u * u * r).sum() * d


def a5():
    ep, _, _ = record()
    q = 1.0 if mu("A5") else 0.5
    he = pair_atom(2.0, 1.0, 14.0, 4000)
    th = pair_atom(1.0 * q, q * q, 61.0, 4600)              # another box and another net than helium's
    exact = all(ep.scaled(z, w)[0] == ep.scaled(z, w)[1] for z in range(1, 121) for w in (1, 6, 7, 8, 120))
    ok = near(he[0], -2.8617, 2e-3) and near(he[0] / th[0], 16, 2e-3) and near(th[1] / he[1], 4, 2e-3) and exact
    return ok, ("helium %.4f, their element 1 %.5f: %.3f times weaker, %.3f times as wide; all 120: %s; two protons "
                "push 1, proton and electron pull %.2f, two electrons push %.2f of ours" % (
                    he[0], th[0], he[0] / th[0], th[1] / he[1], exact, q, q * q))


# ----------------------------------------------------------------------------------------------- A6 names and body
def a6():
    _, (bits, odd), atoms = record()
    tot = sum(atoms.values())
    kg = {k: v * WEIGHT[k] * U for k, v in atoms.items()}
    noble = {2, 10, 18, 36, 54, 86, 118}
    inert = sum(v for k, v in atoms.items() if 2 * Z[k] in noble) / tot
    keep = {k: v for k, v in atoms.items() if Z[k] % 2 == (1 if mu("A6") else 0)}
    share, byweight = sum(keep.values()) / tot, sum(kg[k] for k in keep) / sum(kg.values())
    there = sum(v * WEIGHT[NAME[Z[k] // 2]] * U for k, v in keep.items() if Z[k] // 2 in NAME)
    extra = sum(v * Z[k] for k, v in atoms.items()) * ME
    ratio = atoms["O"] / atoms["C"]
    dry = 3 * min(atoms["C"], atoms["O"] / 2) / sum(keep.values())
    ok = near(share, 1 - odd, 2e-3) and near(bits["a"], 1.78, 0.01) and near(ratio, 2.0, 0.02) and 30 < there < 38
    return ok, ("n goes to n/2: %.1f in 100 of a body's atoms have a partner, %.0f in 100 of its weight; oxygen to "
                "carbon there %.3f, so %.0f in 100 of what is kept is carbon dioxide; it would weigh %.1f kg there; as "
                "written %.0f in 100 are inert and the whole weighs %.1f kg and %.0f g of electrons more" % (
                    100 * share, 100 * byweight, ratio, 100 * dry, there, 100 * inert, sum(kg.values()), 1e3 * extra))


# --------------------------------------------------------------------------------------------------- A7 no hydrogen
def a7():
    q = HALF
    neutral = {}
    for n in range(1, 121):
        k = F(n) / q
        neutral[n] = int(k) if k.denominator == 1 else None
    if mu("A7"):
        neutral[1] = 1
    one = [n for n, k in neutral.items() if k == 1]
    odd = [n for n, k in neutral.items() if k % 2]
    need = q                                                # charge of a nucleus that one electron would close
    left = F(1) - q                                         # a proton with one electron
    ok = not one and not odd and need == F(1, 2) and left == F(1, 2)
    return ok, ("whole atoms with one electron: %s; with an odd number: %s; hydrogen's part needs a nucleus of charge "
                "%s, none is; a proton with one electron is left with %s" % (one or "none", odd or "none", need, left))


# ---------------------------------------------------------------------------------- A8 what they could build at all
STONES = {"quartz": "Si O", "chalk": "Ca C O", "magnesia": "Mg O", "olivine": "Mg Fe Si O", "rust": "Fe O",
          "diamond": "C", "sulphur": "S", "dry ice": "C O", "gypsum, dried": "Ca S O", "rutile": "Ti O",
          "water": "H O", "salt": "Na Cl", "feldspar": "K Al Si O", "bone": "Ca P O H", "sugar": "C H O",
          "protein": "C H N O S"}
CRUST = {"O": 46.1, "Si": 28.2, "Al": 8.23, "Fe": 5.63, "Ca": 4.15, "Na": 2.36, "Mg": 2.33, "K": 2.09, "Ti": 0.565,
         "H": 0.14}                                         # weight in 100 (recalled)


def a8():
    want = 1 if mu("A8") else 0
    can = [k for k, v in STONES.items() if all(Z[x] % 2 == want for x in v.split())]
    w = dict(WEIGHT, Si=28.085, Ti=47.867)
    n = {k: v / w[k] for k, v in CRUST.items()}
    share = sum(v for k, v in n.items() if Z[k] % 2 == want) / sum(n.values())
    ok = len(can) == 10 and "quartz" in can and "water" not in can and 0.85 < share < 0.90
    return ok, "all of even number: %s; of the Earth's crust %.0f in 100 atoms are" % (", ".join(can), 100 * share)


# ------------------------------------------------------------------------------------------ A9 what else must change
def a9():
    """charge books of a neutron's end; then the sums that a law of light with our kinds has to bring to nought"""
    q = HALF
    nu = -(0 - F(1) + q)                                    # 0 = 1 - q + (its opposite): their neutrino's own charge
    def sums(x):                                            # x: shift of the electron's, muon's, tau's family
        pair, grav = 3 * F(3, 3), 0                         # quarks: 3 families, 3 colours, 1/3
        cube = 3 * (6 * F(1, 3)**3 - 3 * F(4, 3)**3 - 3 * F(-2, 3)**3)
        for s in x:
            pair += -1 + s
            grav += 2 * (-1 + s) - (-2 + s)
            cube += 2 * (-1 + s)**3 - (-2 + s)**3
        return pair, cube, grav
    first = 1 - 0                                           # doublet's middle: -1 to 0, a shift of one
    good = [(b, c) for b in [F(k, 4) for k in range(-8, 9)] for c in [F(k, 4) for k in range(-8, 9)]
            if sums((F(first), b, c)) [:2] == ((0, 0) if not mu("A9") else (1, 1)) and sums((F(first), b, c))[2]
            == sums((F(0), F(0), F(0)))[2]]
    other = sorted({abs(-1 + b / 2) for b, c in good if b} | {abs(-1 + c / 2) for b, c in good if c})
    short = 2 * 1 - 1                                       # electrons a nucleus asks for more, less the one it makes
    ok = nu == F(1, 2) and len(good) == 2 and other == [F(3, 2)] and short == 1
    return ok, ("their neutrino has charge %s; with our kinds only, just %d ways to balance: the muon or the tau then "
                "has %s; each decay leaves its atom %d electron short, the neutrino takes the other half" % (
                    nu, len(good), ", ".join(map(str, other)), short))


# ------------------------------------------------------------------------------------------------------ A10 warmth
def a10():
    k = 16.0 if not mu("A10") else 1.0
    warm, ice = 310 / k, 194.7 / k
    lead = 24.587 / k
    size = 1.7 * (1 / float(HALF) ** 2)
    ok = near(warm, 19.4, 0.01) and near(ice, 12.2, 0.01) and near(lead, 1.54, 0.01) and size == 6.8
    return ok, ("what works at 310 K works at %.1f; dry ice goes at %.1f; their element 1 holds its electron with %.2f "
                "eV; a man's shape is %.1f m tall" % (warm, ice, lead, size))


# ---------------------------------------------------------------------------------------- A11 what stops hard light
def stop(z, q, electrons, wide):
    """1/length in weight per area, up to one common factor: pairs made at the nucleus and at the electrons"""
    core = z * z * q**4 * math.log(184.15 * wide / electrons ** (1 / 3))
    return core + electrons * q**6 * math.log(1194.0 * wide / electrons ** (2 / 3))


def a11():
    q = 0.5 if not mu("A11") else 1.0
    r = {n: stop(Z[n], 1.0, Z[n], 1.0) / stop(Z[n], q, 2 * Z[n], 1 / q**2) for n in ("C", "O", "Fe")}
    tolerance = [x / 16 for x in (2e-17, 6e-16)]
    bare = q**4
    ok = all(12 < v < 16 for v in r.values()) and near(bare, 1 / 16, 1e-12)
    return ok, ("a loose electron takes %.4f of what ours takes from light; hard light needs %.1f, %.1f, %.1f times the "
                "weight of carbon, oxygen, iron nuclei to stop; a copy is spoilt by %.0e, %.0e of E" % (
                    bare, *r.values(), *tolerance))


# ------------------------------------------------------------------------------------------------ A12 their own rivals
def a12():
    day = 86400.0 if not mu("A12") else 0.0
    old = [math.sqrt(day / t + 1) for t in LIFE]
    blue = [hole(i)[3] / EV / 938.272e6 for i in (0, 1)]
    odds = [hole(i)[1] * math.log10(2) for i in (0, 1)]
    long = [WRITE[i] / math.log(hole(i)[0] / hole(i)[3]) for i in (0, 1)]
    ok = near(old[0], 18, 0.02) and near(old[1], 3, 0.02) and blue[0] > 20 and near(odds[0], 7.6e27, 0.01)
    return ok, ("an old small hole weighed %.0f, %.1f E the day before and shone; the grain is %.0f, %.2f times the "
                "bluest that matter with its opposite gives; thrown by chance 1 in 10^%.2g, 10^%.2g; it shone %.0e, "
                "%.0e times too long for a white face" % (*old, *blue, *odds, *long))


# ---------------------------------------------------------------------------------------- A13 where the stuff would be
SKY = {"H": 2.43e10, "He": 2.34e9, "Li": 55.5, "Be": 0.74, "C": 7.08e6, "O": 1.41e7}     # atoms for a million silicon


def a13():
    s = dict(SKY)
    if mu("A13"):
        s["Li"], s["Be"] = s["C"], s["O"]
    al = sum(s.values()) + 1e7
    c, o = s["Li"] / SKY["C"], s["Be"] / SKY["O"]
    ok = c < 1e-5 and o < 1e-7 and 0.88 < s["H"] / al < 0.93 and 0.07 < s["He"] / al < 0.1
    return ok, ("what acts as carbon there is %.0e as common as carbon here, as oxygen %.0e; %.0f in 100 of their atoms "
                "act as helium, %.0f in 100 as beryllium, a metal" % (c, o, 100 * s["H"] / al, 100 * s["He"] / al))


# ------------------------------------------------------------------------------------------------- A14 page and sheet
KEYS = ("differs carried before lines light not_theirs chance must_be flip names body rest place stay bar story").split()
VERDICT = {"by itself", "needs a change", "barred", "no difference", "not known"}
LABEL = {"exact", "computed", "estimate", "READ", "deduced", "assumed"}


def a14():
    sheet, page = os.path.join(HERE, "SHEET-a.tsv"), os.path.join(HERE, "A-800.md")
    if not (os.path.exists(sheet) and os.path.exists(page)):
        return False, "sheet or page missing"
    rows = [x.rstrip("\n").split("\t") for x in open(sheet, encoding="utf-8")]
    head, rows = rows[0], rows[1:]
    cap = 25 if not mu("A14") else 5
    bad = [r[1] for r in rows if len(r) != 8 or len(r[2].split()) > (40 if r[1] == "story" else cap)
           or r[5] not in VERDICT or not set(r[6].split(", ")) <= LABEL]
    text = open(page, encoding="utf-8").read().rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(text) if len(x) > 120]
    ok = [r[1] for r in rows] == KEYS and len(head) == 8 and not bad and len(text) <= 90 and not wide
    return ok, "%d rows, bad: %s; page %d lines, too wide: %s" % (len(rows), bad or "none", len(text), wide or "none")


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14]


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, TypeError):
                caught = True
            missed += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
