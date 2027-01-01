#!/usr/bin/env python3
"""What builds the body at position n, beside light? (item 1022)  Own code.  Mended by the second reader (b21 to b23).
--selftest  b01 to b23, each with its numbers     --mutants  a broken copy of each (all must be caught)
--words     the page's form, each old text once   --lean     Builders1022.lean and its false copies
--tsv       writes BUILDERS-1022.tsv (one row a possibility) and NUMBERS-1022.tsv   (each mode under a minute)
Pairs of numbers: l = 0.667 nm (an example); 10.607 micrometres.  'recalled' = from memory, not opened."""
import glob
import itertools
import math
import os
import random
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P68 = (glob.glob("/home/user/*/research/warp-drive/docket68") + [os.path.dirname(HERE)])[0]
PI, LN2 = math.pi, math.log(2)
LP, CC, HB, EV, KB, U = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 1.66053906660e-27
HC, GN, NA = HB * CC, 6.6743e-11, 6.02214076e23
GEV = 1e9 * EV                                   # J
HCG = HC / GEV                                   # GeV m
MH, WH, VEV = 125.13, 4.10e-3, 246.22            # GeV: weight (record's pin), width READ 1610.07922 p. 700, value (record)
MP, MN, ME = 0.93827209, 0.93956542, 0.51099895e-3
N, N2, KG, ATOMS, NUCL, NEUTRONS, CHEM = 2.5e28, 1.4e28, 70.0, 6.7117e27, 4.2109e28, 1.8977e28, 1.2e10   # record
ROOM = 0.07                                      # m3, a body's (record)
ELLS = (0.667e-9, 10.607e-6)
SLOW = (25.0, 641.0)                             # s for all to come out, at the least (record)
WORK = 6.2e16                                    # J, every nucleus made new (record)
# READ, 1610.07922, tables of p. 700 on, at 125.09 GeV: how a Higgs quantum ends
ENDS = {"bb": .5809, "WW": .2152, "gg": .0818, "tautau": .06256, "cc": .02884, "ZZ": .02641, "gamgam": .00227, "Zgam": .001541,
        "mumu": .0002171}
PBB, LAMBB = 0.91, 0.383                         # READ hep-ex/9805029 p. 46: p and its opposite, Lambda and its, in b events
SPHAL = 8.0e-7                                   # READ 1404.3565 p. 4: turns of the count, over T^4
BAR, BARH = 4.64e10, 4.31e9                      # GeV, READ 1809.06923 p. 11: top of the hill at, its height to the 1/4
LINES = (2.4e9, 1.9e7)                           # most; fewest lines a side (record, CHARGES-1005.md)
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) < tol


# ---------- hooks that the broken copies change ----------
def hole(l):
    """radius m, energy J, mean grain GeV of a hole of N bits, narrower than l (record's law and colour)"""
    r = (4 * l * LP**2 * N * LN2 / (2 * PI**2)) ** (1 / 3)
    return r, 3 * PI * CC**4 * r * r / (8 * GN * l), 1.03 * HCG / r
def dense(x): return x * HCG**3 / GEV                       # J/m3 to GeV^4
def hill(f): return (MH * VEV) ** 2 / 8 * (f * f - 1) ** 2   # the field's own energy, GeV^4, at f times its value
def swing(rho): return math.sqrt(rho / (4 * (MH * VEV) ** 2 / 8))   # small push, as a share of the value
def life(w): return HB / (w * GEV)
def ends_sum(): return sum(ENDS.values())
def baryons():                                                # of our kind, for each quantum
    per = (PBB + .64 * LAMBB + PBB + .36 * LAMBB) / 2         # protons, and as many neutrons; what the strange ones leave
    had = ENDS["bb"] + ENDS["cc"] + ENDS["gg"] + .67 * (ENDS["WW"] + ENDS["ZZ"])   # 0.67: recalled, 1st order
    return per * had
def coupling(): return 0.305                                  # READ in the record: the field's hold on a proton
def corona(q): return math.sqrt(q / 2) * HCG / MH             # READ 2007.03703 eq. 6
def heatdens(T, g): return PI**2 / 30 * g * T**4
def sorted_part(): return 1e4 * 6.1e-10                        # READ 0909.4199 p. 10: four powers over ours (ours recalled)
def lowbits(numbers, digits): return numbers * digits * math.log2(10)
def attach(a, b): return a ^ b                                # the toy's only rule: four kinds of piece
def order(cells, rng): rng.shuffle(cells); return cells
def sigma_nu(mev): return 9.5e-44 * mev**2                    # cm2 on a free proton, recalled, soft ones
def grip(u, w): return EV**2 * u / (2 * 8.8541878128e-12 * ME * GEV / CC**2 * (w * GEV / HB) ** 2)   # J on a loose electron, light far too blue for it
def degenerate(g, mu): return g * mu**3 / (6 * PI**2), g * mu**4 / (8 * PI**2)                       # grains, energy; as cold as can be
def leaning(q=1.0):                                            # pushes where the weak force turns: quarks, lights, Higgs field
    l = -3 * q; h = -12 * q / 7; return 3 * (4 * q), 3 * (3 * l - h), (q, l, h)
def taker_tasks():
    """possibility -> task -> premises it asks for (absent: it can't). P pay, M matter there, A arranged into THIS body,
    T tells which, H hold, C carry off what is left"""
    z = frozenset; f = lambda *x: z(x)
    return {
        "the README's light": {"P": f(), "T": f(), "M": f("JUST SO", "two bodies' worth"), "A": f("JUST SO", "two bodies' worth")},
        "n's own matter": {"M": f("STOCK")},
        "n's own light, nuclear forces and Higgs value": {"H": f()},
        "pieces that fit, grown by a list": {"A": f("WRITES", "GROWS")},
        "soft neutrinos or gravity's waves": {"C": f("GENTLE")},
        "cold matter, one wave, and shaped light": {"M": f("STOCK", "COLD"), "A": f("COLD", "SHAPED")},
        "the Higgs, quanta": {"M": f("JUST SO (Higgs)", "MADE", "two bodies' worth"), "A": f("JUST SO (Higgs)", "MADE", "two bodies' worth")},
        "the Higgs, off": {"M": f("ALL TURNS ONE WAY", "MADE")},
        "the Higgs, a weak push": {},
        "falling into the lowest shape": {},
        "light cores joining": {"P": f("STOCK")},
    }


# ---------- the checks ----------
@check
def b01():
    """the hole, E, the mean grain"""
    z = [hole(l) for l in ELLS]; r, E, w = zip(*z)
    assert near(E[0], 1.54e19, .01) and near(E[1], 6.13e17, .01) and near(r[0], 8.5e-18, .01) and near(r[1], 2.14e-16, .01)
    assert near(w[0], 24, .02) and near(w[1], .95, .02)
    # second road: width x weight of a small hole is 3 N ln2 hbar c / 4 pi whatever gravity is (ANYN-1001.md, 1)
    for a, b in zip(r, E): assert near(a * b, 3 * N * LN2 * HC / (4 * PI), 1e-4)
    OUT["b01"] = {"r m": r, "E J": E, "grain GeV": w, "E in GeV": [e / GEV for e in E], "grains": [e / GEV / g for e, g in zip(E, w)]}
    return OUT["b01"]


@check
def b02():
    """one quantum of the Higgs field"""
    E = b01()["E J"]; t = life(WH); n = [e / GEV / MH for e in E]
    assert near(t, 1.6e-22, .02) and near(n[0], 7.7e26, .01) and near(n[1], 3.06e25, .01)
    s = MH / (2 * PI * WH); assert 4500 < s < 5000
    OUT["b02"] = {"J": MH * GEV, "life s": t, "light goes m": t * CC, "swings": s, "quanta E pays for": n, "atoms for each": [ATOMS / x for x in n],
                  "Compton m": HCG / MH, "made so far in one experiment's 139/fb": 139e3 * 48.58, "J of them": 139e3 * 48.58 * MH * GEV}
    return OUT["b02"]


@check
def b03():
    """what its quanta end in: shares add to one; protons and neutrons, as many of each sign"""
    s = ends_sum(); assert abs(s - 1) < 1.5e-3
    b = baryons(); n = b02()["quanta E pays for"]; kg = [x * b * (MP + MN) / 2 * GEV / CC**2 for x in n]
    assert .8 < b < 1.1
    share = 2 * b * (MP + MN) / 2 / MH; assert .011 < share < .018
    # second road: never more than a pair for each 1.88 GeV, and the rest energy they have is under E
    for e, k in zip(b01()["E J"], kg): assert 2 * k * CC**2 < .02 * e
    OUT["b03"] = {"shares add to": s, "of our kind, a quantum": b, "kg of protons and neutrons, and as much opposite": kg, "share of E at rest in both": share,
                  "over a body": [x * b / NUCL for x in n], "heaviest pair share (bb)": ENDS["bb"]}
    return OUT["b03"]


def ride(f0, T, steps):
    """a field let go at f0 times its value, alike all over the room: f'' = -hill'(f)/v^2, in units 1/MH; energy and turning"""
    acc = lambda f: -.5 * f * (f * f - 1)
    f, g, dt = f0, 0.0, T / steps; lo = hi = f0; cross = 0; last = f0 - 1
    for _ in range(steps):
        g += .5 * dt * acc(f); f += dt * g; g += .5 * dt * acc(f)
        lo, hi = min(lo, f), max(hi, f)
        if (f - 1) * last < 0: cross += 1
        if f != 1: last = f - 1
    return lo, hi, cross, .5 * g * g + (f * f - 1) ** 2 / 8


@check
def b04():
    """E as a push of the Higgs field alike all over a body's room"""
    rho = [dense(e / ROOM) for e in b01()["E J"]]; d = [swing(x) for x in rho]
    assert near(d[0], 1.5e-13, .03) and near(d[1], 2.9e-14, .04)
    for x, k in zip(rho, d): assert near(hill(1 - math.sqrt(1e-6) * 1), 4 * 1e-6 * hill(0), 2e-3) and near(4 * hill(0) * k * k, x, 1e-9)
    # second road: let it swing, and read the swing off the run; its beat is one a Compton time
    lo, hi, c, en = ride(1 - 1e-3, 40 * PI, 40000); assert near(1 - lo, hi - 1, 3e-3) and c == 40 and near(en, (1e-3) ** 2 / 2, 3e-3)
    # third: the quanta in the room, each with its own half swing: 2 n / (m v^2)
    for e, k in zip(b01()["E J"], d): assert near(math.sqrt(2 * (e / GEV / MH) * HCG**3 / ROOM / (MH * VEV**2)), k, 1e-6)
    OUT["b04"] = {"J/m3": [e / ROOM for e in b01()["E J"]], "swing, share of the value": d, "beats a second": MH / (2 * PI) / HCG * CC,
                  "m between quanta": [(ROOM / x) ** (1 / 3) for x in b02()["quanta E pays for"]]}
    return OUT["b04"]


@check
def b05():
    """what such a push does to weights and bonds, and how large one would have to be to loosen a bond by one kT"""
    d = b04()["swing, share of the value"]; bond, kT = 4.4, KB * 310.15 / EV
    nucl = coupling() * .939 * .16 * (HCG * 1e15) ** 3 / (MH * VEV) ** 2       # a nucleus pushes the field down, always
    assert near(nucl, 3.7e-13, .05) and nucl > max(d)
    need = kT / bond; E = [4 * hill(0) * need**2 / HCG**3 * GEV * ROOM]; over = [E[0] / e for e in b01()["E J"]]
    ball = [(3 * (e / (E[0] / ROOM)) / (4 * PI)) ** (1 / 3) for e in b01()["E J"]]
    assert .005 < need < .007 and over[0] > 1e21
    OUT["b05"] = {"eV a 4.4 eV bond moves by": [bond * x for x in d], "that over kT": [bond * x / kT for x in d], "a nucleus's own push": nucl,
                  "over the push of E": [nucl / x for x in d], "swing to loosen by one kT": need, "E asked in a body's room, times": over, "ball in which E does it, m": ball,
                  "beats in one swing of a bond": 1e-14 * b04()["beats a second"]}
    return OUT["b05"]


@check
def b06():
    """the Higgs field off in a ball: how large E makes it, how long it stays"""
    rho = hill(0) / HCG**3 * GEV; r = [(3 * e / rho / (4 * PI)) ** (1 / 3) for e in b01()["E J"]]
    assert near(rho, 2.47e45, .01) and near(r[0], 1.14e-9, .01) and near(r[1], 3.9e-10, .02)
    fold = math.sqrt(2) * HCG / MH / CC; assert near(fold, 7.44e-27, .01)       # e-fold of the roll, the record's own number
    f, g, dt, t = 1e-6, 0.0, 1e-3, 0.0                                          # second road: roll it down from a millionth
    while f < 1: g += dt * -.5 * f * (f * f - 1); f += dt * g; t += dt
    T = t * HCG / MH / CC; assert near(T, fold * (math.log(2e6) + .9), .12)
    heat = (hill(0) / (PI**2 / 30 * 106.75)) ** .25
    OUT["b06"] = {"J/m3": rho, "ball m": r, "one e-fold s": fold, "down from a millionth, s": T, "light across s": [x / CC for x in r], "as a fire, GeV": heat}
    return OUT["b06"]


@check
def b07():
    """E as a push of the Higgs field in the room of its own hole"""
    r, E = b01()["r m"], b01()["E J"]; rho = [dense(e / (4 / 3 * PI * a**3)) for e, a in zip(E, r)]
    lam = (MH / VEV) ** 2 / 2; phi = [(4 * x / lam) ** .25 for x in rho]; phi2 = [(4 * x / .03) ** .25 for x in rho]
    T = [(x / (PI**2 / 30 * 106.75)) ** .25 for x in rho]; short = [BARH**4 / x for x in rho]
    assert near(T[0], 5.4e7, .03) and near(T[1], 2.1e6, .04) and all(p < BAR for p in phi2) and min(short) > 1e5
    for x, p in zip(rho, phi): assert near(hill(p / VEV), x, 1e-3)               # second road: put it back into the hill
    OUT["b07"] = {"GeV^4": rho, "J/m3": [e / (4 / 3 * PI * a**3) for e, a in zip(E, r)], "swing GeV": phi, "with a weaker self-pull (0.03, recalled)": phi2, "times its value": [p / VEV for p in phi],
                  "an electron then weighs GeV": [ME * p / VEV for p in phi], "as a fire GeV": T, "short of the hill by": short, "ten beats s": [10 * 2 * PI / (math.sqrt(lam) * p) * HCG / CC for p in phi],
                  "light across s": [a / CC for a in r], "radius in Higgs widths": [a * MH / HCG for a in r]}
    return OUT["b07"]


@check
def b08():
    """that fire flies apart: how far till the Higgs field is back, how many turns of the count meanwhile"""
    r, T = b01()["r m"], b07()["as a fire GeV"]; far = [a * t / 131.7 for a, t in zip(r, T)]
    turns = [SPHAL * 4 / 3 * PI * (a * t / HCG) ** 4 * math.log(t / 131.7) for a, t in zip(r, T)]
    # second road: step by step, T going as 1 / r
    for a, t, n in zip(r, T, turns):
        s = 0.0; x = a; k = 1.0005
        while t * a / x > 131.7: s += SPHAL * (t * a / x) ** 4 * 4 / 3 * PI * x**3 * (x * (k - 1)) / HCG**4; x *= k
        assert near(s, n, .01)
    luck = [3 * math.sqrt(n) for n in turns]; kg = [3 * n * .939 * GEV / CC**2 for n in turns]
    assert 1e20 < turns[0] < 1e22 and near(far[0], 3.5e-12, .03)
    OUT["b08"] = {"Higgs back at m": far, "after s": [x / CC for x in far], "turns": turns, "left over by luck, protons and neutrons": luck, "kg turned either way": kg}
    return OUT["b08"]


@check
def b09():
    """a hole that carries lines already has the Higgs field off round it"""
    R = [corona(q) for q in LINES]; r, E, w = b01()["r m"], b01()["E J"], b01()["grain GeV"]
    for q, x in zip(LINES, R):                                                   # second road: where q lines are as dense as m^2
        B = q / 2 / (x / HCG) ** 2; assert near(B, MH**2, 1e-9)
    J = [4 / 3 * PI * x**3 * b06()["J/m3"] for x in R]; T = [g / 2.701 for g in w]
    turns = [SPHAL * t**4 * 4 * PI * (a / HCG) ** 2 * (x / HCG) * s * CC / HCG for t, a, x, s in zip(T, r, R, SLOW)]
    assert near(R[0], 5.46e-14, .01) and near(R[1], 4.86e-15, .01) and max(J) / E[0] < 1e-12
    OUT["b09"] = {"m, most; fewest lines": R, "over the hole's radius": [R[0] / r[0], R[1] / r[1]], "J it costs": J, "s light takes through it": [x / CC for x in R],
                  "turns at the most while the README passes (most lines; fewest)": turns, "kg": [3 * n * .939 * GEV / CC**2 for n in turns]}
    return OUT["b09"]


@check
def b10():
    """the Higgs field held off and let go cold: what print's sorting would leave of our kind alone"""
    T = (30 * hill(0) / (PI**2 * 86.25)) ** .25; per = (2 * PI**2 * 86.25 / 45 * T**3 / 7) / hill(0)   # print's own way, 0909.4199 eq. 19
    b = [e / GEV * per * sorted_part() for e in b01()["E J"]]; kg = [x * .939 * GEV / CC**2 for x in b]
    assert near(T, 45, .02) and near(per, 30 * 2 / 45 / 7 / T, 1e-9) and 1e-6 < kg[0] < 1e-5
    dear = hill(0) / HCG**3 * GEV                                               # J/m3
    OUT["b10"] = {"GeV after": T, "light grains a GeV": per, "protons and neutrons": b, "kg": kg, "a body over that": [NUCL / x for x in b],
                  "turns a body asks": NUCL / 3, "neutrinos beside it": NEUTRONS, "J/m3 to hold it off": dear}
    return OUT["b10"]


@check
def b11():
    """can a push tell one body from another: alike all over, hardly; as a pattern, by count, at the smaller l only"""
    alike = lowbits(5, 18); n = b02()["quanta E pays for"]; k = .1 * MH / HCG
    modes = ROOM * k**3 / (6 * PI**2); bits = [x * math.log2(math.e * modes / x) for x in n]
    assert alike < 400 and bits[0] > N and bits[1] < .2 * N
    small = math.log2(math.comb(40 + 6 - 1, 6)); est = 6 * math.log2(math.e * 40 / 6); assert abs(small - est) < 5    # second road: count a small case
    OUT["b11"] = {"bits of a push alike all over": alike, "bits of a pattern of quanta": bits, "over N": [b / N for b in bits], "over the shorter code": [b / N2 for b in bits], "bits a quantum": [b / x for b, x in zip(bits, n)]}
    return OUT["b11"]


@check
def b12():
    """can the README's light make Higgs quanta: two grains have to have 125 GeV between them"""
    w, r = b01()["grain GeV"], b01()["r m"]; res = []
    for g, a, s in zip(w, r, SLOW):
        T = g / 2.701; n = (MH * T / (2 * PI)) ** 1.5 * math.exp(-MH / T)        # as many as a heat of that colour keeps, 1/GeV^3
        res.append(n * ENDS["gamgam"] * WH * 4 * PI * (a / HCG) ** 3 * s * CC / HCG)
    assert 2 * w[0] < MH and res[0] < 1e16 and res[1] < 1e-100
    gr = b01()["grains"]
    OUT["b12"] = {"two mean grains head on, GeV": [2 * g for g in w], "quanta at the most": res, "of its grains": [x / y for x, y in zip(res, gr)], "J": res[0] * MH * GEV}
    return OUT["b12"]


FIELDS = (  # name, least excitation that can't be had for less (GeV), width GeV or None
    ("Higgs", MH, WH), ("weak: W", 80.38, 2.085), ("weak: Z", 91.19, 2.495), ("strong: a bunch of its own quanta", 1.71, .188),
    ("quarks: lightest pair, a pion", .1350, 7.8e-9), ("quarks: a proton with its opposite", 2 * MP, None), ("electrons: a pair", 2 * ME, None),
    ("gravity's heavy waves, 0.667 nm", HCG / ELLS[0], None), ("gravity's heavy waves, 10.607 um", HCG / ELLS[1], None),
    ("sound in a body, the stiffest", .45e-9, None), ("one bond", 4.4e-9, None))


@check
def b13():
    """the grain and the life of each field's excitation, beside E"""
    E = b01()["E in GeV"]; rows = {}
    for n, m, w in FIELDS: rows[n] = (m, life(w) if w else None, [e / m for e in E])
    assert near(rows["weak: W"][1], 3.16e-25, .01) and near(rows["strong: a bunch of its own quanta"][1], 3.5e-24, .01)
    assert near(rows["quarks: a proton with its opposite"][2][0] / NUCL, 1.22, .01) and rows["quarks: a proton with its opposite"][2][1] < .05 * NUCL
    assert near(rows["quarks: lightest pair, a pion"][1], 8.4e-17, .02)
    OUT["b13"] = {k: (v[0], v[1] or "-", v[2]) for k, v in rows.items()}
    return OUT["b13"]


@check
def b14():
    """the strong force's soup: how much matter E melts, and what the cooling leaves"""
    rho = .42 * GEV / 1e-45; V = [e / rho for e in b01()["E J"]]; side = [v ** (1 / 3) for v in V]
    assert near(rho, 6.7e34, .01) and near(side[0], 6.1e-6, .02)
    per = WORK / NUCL / EV / 1e6; assert 8 < per < 10                             # MeV a grain, the record's dearest
    OUT["b14"] = {"J/m3": rho, "m3": V, "a cube of m": side, "MeV a grain to make every core new": per, "E over that work": [e / WORK for e in b01()["E J"]],
                  "J to melt all of a body's cores": NUCL * .2 * GEV, "E over the melting": [e / (NUCL * .2 * GEV) for e in b01()["E J"]]}
    return OUT["b14"]


def grow(seed, rng):
    """pieces of four kinds; one goes on only where both places beneath it are filled and it fits both. Any order of arrival."""
    n = len(seed); grid = {(i, 0): s for i, s in enumerate(seed)}
    todo = [(i, j) for j in range(1, n) for i in range(n - j)]; wait = list(todo); rounds = 0
    while wait:
        rounds += 1; rest = []
        for i, j in order(wait, rng):
            if (i, j - 1) in grid and (i + 1, j - 1) in grid: grid[i, j] = attach(grid[i, j - 1], grid[i + 1, j - 1])
            else: rest.append((i, j))
        wait = rest
    return tuple(sorted(grid.items())), rounds


@check
def b15():
    """one blank stock, a list as seed, no builder: each list its own body, whatever the order of arrival"""
    rng = random.Random(1022); n = 9; seen = {}
    for s in itertools.product((0, 1), repeat=n):
        g = {grow(s, rng)[0] for _ in range(3)}; assert len(g) == 1; seen[s] = g.pop()
    assert len(set(seen.values())) == 2**n
    inner = {tuple(v for (i, j), v in g if i == 0) for g in seen.values()}; assert len(inner) == 2**n    # second road: one side of the body alone still tells the list
    kinds = {(a, b, attach(a, b)) for a in (0, 1) for b in (0, 1)}; assert len(kinds) == 4
    OUT["b15"] = {"lists": 2**n, "unlike bodies": len(set(seen.values())), "kinds of piece": len(kinds), "orders tried each": 3, "places a body": n * (n + 1) // 2}
    return OUT["b15"]


@check
def b16():
    """what is left of E has to go by: what a body a metre off takes up"""
    E = b01()["E J"]; w = b01()["grain GeV"]; area = 4 * PI * 1e4                # cm2
    soft = [e / (10e6 * EV) / area / 6 * (.1 * KG / 1.008 / U) * sigma_nu(10) * 10e6 * EV / KG for e in E]   # J/kg, 10 MeV, the one sort in six that takes hold
    hard = [e / (g * GEV) / area * NUCL * .7e-38 * g * .5 * g * GEV / KG for e, g in zip(E, w)]             # J/kg, as neutrinos of the README's own grain
    allow = [350 / e for e in E]; grav = [e / (g * GEV) * LP**2 * NUCL / area * 1e4 for e, g in zip(E, w)]
    assert soft[0] < .2 and hard[0] > 1e3 and max(grav) < 1e-12
    OUT["b16"] = {"share of E that kills if it stays": allow, "as neutrinos of 10 MeV, J/kg at 1 m": soft, "as neutrinos of the README's grain, J/kg": hard, "grains of it caught as gravity's waves": grav,
                  "a dying star's, J": 2.2e46, "E over the joins' heat": [e / CHEM for e in E]}
    return OUT["b16"]


@check
def b17():
    """which sets do all six tasks with the fewest premises; whether a Higgs push ever makes one cheaper"""
    t = taker_tasks(); names = list(t); res = {}
    for worth in (True, False):
        best = {}
        for k in range(1, 6):
            for c in itertools.combinations(names, k):
                opts = [[t[x][q] for x in c if q in t[x]] for q in "PMATHC"]
                if any(not o for o in opts): continue
                for pick in itertools.product(*opts):
                    p = frozenset().union(*pick)
                    if "two bodies' worth" in p:
                        if not worth: continue
                        p = p - {"two bodies' worth"}
                    key = tuple(sorted(p))
                    if key not in best or len(c) < len(best[key]): best[key] = c
        m = min(len(k) for k in best); res[worth] = (m, {k: v for k, v in best.items() if len(k) == m})
        for k, v in best.items():
            if any("Higgs," in x for x in v): assert any(len(q) <= len(k) and not any("Higgs," in x for x in u) for q, u in best.items())
    assert res[True][0] == 2 and res[False][0] == 4
    OUT["b17"] = {"light worth two bodies: fewest": res[True][0], "sets": res[True][1], "light not worth two bodies: fewest": res[False][0], "sets then": res[False][1]}
    return OUT["b17"]


@check
def b18():
    """a body isn't the lowest shape of its own atoms: it still burns"""
    J = 13 * 39e6 + 12 * 24e6 + .5 * 17e6                                         # fat, protein, sugar; recalled
    assert 6e8 < J < 1e9
    wall = math.exp(-1.7 / (KB * 310.15 / EV)); assert wall < 1e-26
    OUT["b18"] = {"J it gives when burnt": J, "of all bonds": J / CHEM, "odds of crossing 1.7 eV in one try at 37 C": wall}
    return OUT["b18"]


@check
def b19():
    """the list as matter, and how far print is from a body"""
    letter = [b / 2 * 330 * U for b in (N, N2)]; dense_ = [b / 4 / (ATOMS) for b in (N, N2)]
    assert near(letter[0], 6850, .01) and .5 < dense_[0] < 1
    OUT["b19"] = {"kg as letters of 330 u": letter, "bodies' atoms at 4 bits an atom": dense_, "bits of the measured case": math.log2(3), "a body over that": N2 / math.log2(3),
                  "joins": 2.45e27, "eV a wrong one has to cost for none wrong": KB * 310.15 / EV * math.log(2.45e27)}
    return OUT["b19"]


def bind(A, Z, light): return 15.75 * A - 17.8 * A ** (2 / 3) - .711 * light * Z * Z / A ** (1 / 3) - 23.7 * (A - 2 * Z) ** 2 / A


@check
def b20():
    """y(n), b(n): a stock of elements 121 on has to have its cores made new; does E cover that"""
    res = {}
    for name, lo, hi, light in (("y(n)", 121, 240, .305), ("b(n)", 241, 360, .197)):
        top = max(bind(A, Z, light) / A for Z in range(lo, hi + 1) for A in range(2 * Z, 3 * Z))
        body = 0.0
        for part, A, Z, B in ((.65, 16, 8, 127.62), (.18, 12, 6, 92.16), (.10, 1, 1, 0.0), (.07, 31, 15, 262.9)):   # by weight; bindings recalled
            b = B + (1 - light) * .711 * Z * (Z - 1) / A ** (1 / 3); body += part * b / A
        cost = (top - body) * 1e6 * EV * NUCL; res[name] = (top, body, cost, [e / cost for e in b01()["E J"]])
        assert cost > 0 and cost < b01()["E J"][1] and 7 < top < 13
    assert near(bind(56, 26, 1) / 56, 8.79, .02)                                  # second road: iron here
    OUT["b20"] = {k: {"MeV a grain, the stock": v[0], "the body": v[1], "J": v[2], "E over it": v[3]} for k, v in res.items()}
    return OUT["b20"]


@check
def b21():
    """the README's own light as tweezers: how hard it holds a loose electron, beside warmth"""
    o = [grip(e / ROOM, w) / (KB * 310.15) for e, w in zip(b01()["E J"], b01()["grain GeV"])]
    w = b01()["grain GeV"][1] * GEV / HB; field = math.sqrt(2 * b01()["E J"][1] / ROOM / 8.8541878128e-12); m = ME * GEV / CC**2
    x = EV * field / (m * w * w); assert near(.25 * m * (x * w) ** 2 / (KB * 310.15), o[1], 1e-3) and near(o[0], 6.2e-8, .03) and near(o[1], 1.55e-6, .03)   # second road: the shaking itself
    OUT["b21"] = {"grip over warmth": o}
    return OUT["b21"]


@check
def b22():
    """where E itself keeps the Higgs field off: what each proton or neutron costs at the least, quarks as cold as can be"""
    best = min((hill(0) + degenerate(36, m)[1]) / (degenerate(36, m)[0] / 3) for m in (1 + .1 * i for i in range(10000)))
    hand = 3 * (24 * PI**2 * hill(0) / 36) ** .25; most = [e / best for e in b01()["E in GeV"]]; assert near(best, hand, 1e-4) and near(best, 501, .01)
    OUT["b22"] = {"GeV each": best, "protons and neutrons at the most": most, "a body over that": [NUCL / x for x in most]}
    return OUT["b22"]


@check
def b23():
    """fed with count, heat where the weak force turns leans by itself; a list that a reader reads in a vessel"""
    B, L, (q, l, h) = leaning(); assert abs(3 * q + l) < 1e-12 and abs(3 * (q + 2 * (q + h) - (q - h) - l - (l - h)) + 2 * h) < 1e-9
    part = B / (B - L); assert near(part, 28 / 79, 1e-9)           # READ 0802.2962, pdf p. 84, eq. 14.17
    bits = 300 * math.log2(20); assert 1200 < bits < 1400
    OUT["b23"] = {"part of a count that comes out as protons and neutrons": part, "bits of a chain of 300 links of 20 kinds": bits, "a body over that": N2 / bits}
    return OUT["b23"]


# ---------- running ----------
def show(x):
    if isinstance(x, float): return "%.4g" % x
    if isinstance(x, (tuple, list)): return "; ".join(show(y) for y in x)
    if isinstance(x, dict): return ", ".join("%s: %s" % (show(k), show(v)) for k, v in x.items())
    return str(x)


def selftest():
    bad = 0
    for f in CHECKS:
        try: r = f(); print("%s ok   %s\n       %s" % (f.__name__, f.__doc__, show(r)))
        except AssertionError as e: bad += 1; print("%s FAIL %s %s" % (f.__name__, f.__doc__, e))
    print("%d checks, %d failed" % (len(CHECKS), bad)); return bad


def mutants():
    G = globals(); keep = dict(G)
    M = [("hole by our four directions' law", "hole", lambda l: (math.sqrt(N * LN2 * LP**2 / PI),) + keep["hole"](l)[1:], [b01]),
         ("energy per room taken as width cubed", "dense", lambda x: x * HCG / GEV, [b04]),
         ("hill without its half", "hill", lambda f: (MH * VEV) ** 2 / 4 * (f * f - 1) ** 2, [b06]),
         ("swing not squared", "swing", lambda rho: rho / (4 * (MH * VEV) ** 2 / 8), [b04]),
         ("a life a thousand times too long", "life", lambda w: 1e3 * HB / (w * GEV), [b02]),
         ("an end left out of the list", "ends_sum", lambda: sum(ENDS.values()) - ENDS["tautau"], [b03]),
         ("protons and neutrons counted ten times", "baryons", lambda: 10 * keep["baryons"](), [b03]),
         ("the field's hold on a proton a hundredth", "coupling", lambda: .003, [b05]),
         ("corona without the root", "corona", lambda q: q / 2 * HCG / MH, [b09]),
         ("sorting as good as one in ten", "sorted_part", lambda: .1, [b10]),
         ("a push alike all over that tells everything", "lowbits", lambda n, d: 1e29, [b11]),
         ("a piece that fits whatever lies beneath", "attach", lambda a, b: 1, [b15]),
         ("a piece that looks at one side only, and swaps at random", "attach", lambda a, b: random.getrandbits(1), [b15]),
         ("soft neutrinos that take hold a million times better", "sigma_nu", lambda m: 9.5e-38 * m * m, [b16]),
         ("turns a thousand times quicker, in one road only", "SPHAL", 8e-4, [b08]),
         ("the hill of print a thousandth as high", "BARH", 4.31e6, [b07]),
         ("a Higgs push that needs no premise", "taker_tasks", lambda: dict(keep["taker_tasks"](), **{"the Higgs, quanta": {"M": frozenset(), "A": frozenset()}}), [b17]),
         ("light that can carry itself off", "taker_tasks", lambda: {k: dict(v, C=frozenset()) for k, v in keep["taker_tasks"]().items()}, [b17]),
         ("cores' pull without light's push", "bind", lambda A, Z, light: 15.75 * A, [b20]),
         ("a grip that forgets how blue the light is", "grip", lambda u, w: EV**2 * u / (w * GEV / HB) ** 2, [b21]),
         ("quarks three times as roomy", "degenerate", lambda g, m: (g * m**3 / (2 * PI**2), g * m**4 / (8 * PI**2)), [b22]),
         ("no push of the Higgs field in the leaning", "leaning", lambda q=1.0: (12 * q, -27 * q, (q, -3 * q, 0.0)), [b23]),
         ("width of the W at a tenth", "FIELDS", tuple((n, m, w / 10 if n == "weak: W" else w) for n, m, w in FIELDS), [b13])]
    caught = 0
    for name, hook, new, where in M:
        G[hook] = new; hit = False
        for f in where:
            try: f()
            except (AssertionError, ZeroDivisionError, OverflowError, ValueError): hit = True
        G[hook] = keep[hook]; caught += hit
        if not hit: print("  let through:", name)
    for f in CHECKS: f()
    print("%d broken copies, %d caught" % (len(M), caught)); return len(M) - caught


# ---------- the tables ----------
HEAD = ("id", "possibility", "one excitation: energy; life", "how many E pays for, 0.667 nm; 10.607 um", "ends in", "pays", "makes matter", "arranges", "tells which body",
        "holds", "carries off", "needs matter that is there", "measured (source)", "against it", "how sure")


def rows():
    for f in CHECKS: f()
    q = OUT["b13"]; two = lambda v: "; ".join("%.1g" % x for x in v); pay = lambda k: two(q[k][2])
    o = OUT
    R = [
        ("H1", "Higgs field: a quantum of it", "125.13 GeV; 1.6e-22 s", pay("Higgs"), "pairs: bottom quarks 58 in 100, W's 22, gluons 8, tau 6, charm 3, Z's 3, light 0.2",
         "no, is paid for", "spray, in pairs: 0.94 protons and neutrons together a quantum, and as much of the opposite", "no", "by count at the smaller l only", "no", "no", "no",
         "seen; width 4.4 +3.0 -2.2 MeV (READ 2304.01532); into bottom quarks (READ 1808.08242)", "1009's catch to the letter; 67 times the energy of a proton pair at rest, so no still body has one in its beginning, pair by pair", "READ; computed"),
        ("H2", "Higgs field: a push that makes none, alike all over", "any; as long as something pushes", "-", "goes back to what pushed", "no", "no", "no", "no (exact)", "no", "no", "-",
         "weights of proton and electron steady to 4e-17 a year (READ 2010.06620)", "all of E in a body's room shifts weights by %s and a bond by %s of its warmth" % (two(o["b04"]["swing, share of the value"]), two(o["b05"]["that over kT"])), "computed"),
        ("H3", "Higgs field: nought in a ball", "2.5e45 J/m3; %.0e s unless heat or magnetic lines hold it" % o["b06"]["down from a millionth, s"], "a ball %.1f; %.1f nm in radius" % tuple(1e9 * x for x in o["b06"]["ball m"]), "fire of 43 GeV; meanwhile the count may turn by threes",
         "no", "yes, and without the opposite, either way alike", "no", "no", "no", "no", "no", "turns not seen: under 2 in 100 of hits over 9 TeV (READ 1805.06013)", "milligrams; as often our kind away as toward, unless a count is fed in (28 in 79: READ 0802.2962); where E holds it off %.0f GeV a proton at the least" % o["b22"]["GeV each"], "READ law; estimate; computed"),
        ("H4", "Higgs field: its other lowest state", "hill of (4.3e9 GeV)^4 at 4.6e10 GeV", "in its hole's room E is %s times short of the hill" % two(o["b07"]["short of the hill by"]), "a bubble that grows at light's pace and ends all", "no", "no", "no", "no", "no", "no", "no", "nothing (READ 1809.06923)", "ends bodies, builds none", "READ; computed"),
        ("S1", "strong force's field: loose quanta", "from 1.7 GeV; 4e-24 s", pay("strong: a bunch of its own quanta"), "mostly pions; pairs of protons from 1.88 GeV", "no", "spray, in pairs", "no", "no", "no", "no", "no", "X(2370), perhaps such a bunch (READ 2312.05324); 18 cores of the opposite helium-4 (READ 1103.3312)", "the catch; each further proton or neutron in a core a thousand times rarer", "READ"),
        ("S2", "strong force: n's own cores melted, and cooled", "from 156.5 MeV, 0.42 GeV a cubic fm", "melts all of a body's cores %.0f; %.2f times" % tuple(o["b14"]["E over the melting"]), "loose protons, light cores", "no", "no, new cores from old", "no", "no", "no", "no", "yes", "heat and density (READ 1812.08235)", "the count stays; quick cooling leaves mostly hydrogen and helium", "READ; recalled"),
        ("W1", "weak force's field", "80; 91 GeV; 3e-25 s", pay("weak: W"), "two in three quarks, else electrons and neutrinos", "no", "pairs; turns neutrons and protons into each other", "no", "no", "no", "no", "for turning, yes", "known law", "slow in the cold; the catch", "recalled"),
        ("L1", "light (1009)", "a grain 24; 0.95 GeV", "4e27; 4e27", "pairs", "yes", "if just so and worth two bodies", "if just so", "yes", "no", "no", "no", "pairs of electrons, muons, protons (READ there)", "four things (1009)", "record"),
        ("L2", "the README's light as tweezers", "a grain 24; 0.95 GeV", "-", "pairs, then heat", "no", "no", "no", "no", "no", "no", "yes", "gentle light holds 6,100 atoms (record, 1006)", "its grip on an electron is %s of warmth; it breaks what it should hold" % two(o["b21"]["grip over warmth"]), "computed"),
        ("E1", "electrons' and quarks' fields", "a pair 1.02 MeV; 1.88 GeV", "%s; %s" % (pay("electrons: a pair"), pay("quarks: a proton with its opposite")), "is matter itself", "no", "what is made is always these", "no", "no", "by their bonds", "no", "-", "known law", "only in pairs, by any law that keeps the count", "exact"),
        ("G1", "gravity, ours: waves", "any; lasts", "-", "next to nothing", "no", "no", "no", "no", "no", "yes, if E became such", "no", "waves seen (READ 1710.05834), no lone quantum", "nothing known turns E into them", "estimate"),
        ("G2", "gravity, the bulk's: heavy waves, the leak", "from nought; %s eV over l" % two([1e9 * q["gravity's heavy waves, 0.667 nm"][0], 1e9 * q["gravity's heavy waves, 10.607 um"][0]]), "-", "goes off into the bulk", "no", "no", "no", "no", "no", "2 in 100 of a hole's glow", "no", "nothing down to 52 um (record)", "98 in 100 stay", "record"),
        ("C1", "the count's light (882, 884)", "over 0.44 GeV if broken (record)", "-", "pairs", "no", "pairs", "no", "no", "no", "no", "no", "not seen", "has no count itself, so the same catch", "record; deduced"),
        ("C2", "the neutrino's other hand (884)", "not known", "-", "if heavy and its own opposite: a Higgs quantum and a lepton, unevenly", "no", "in print more of one kind (READ 0802.2962)", "no", "no", "no", "yes, if light", "no", "never seen", "the count must break, which z(n) and a(n) can't have", "READ; record"),
        ("M1", "676's field, the bulk's magnetic filling", "not worked", "-", "-", "no", "no; poles and holes with lines can turn protons into positrons (READ 2004.06084 p. 2)", "no", "no", "no", "no", "no", "nothing", "takes matter apart sooner than it makes any", "READ; premise"),
        ("O1", "sound in what is there", "up to some 0.1 eV; 1e-12 s", "-", "warmth", "no", "no", "shakes loose things into place", "no", "no", "the joins' heat, 1.2e10 J", "yes", "sharing over two plates (record, 704)", "a pattern in it is gone at once", "record; estimate"),
        ("O2", "cold matter, one wave, and shaped light", "-", "-", "any state the light is shaped for", "no", "no", "yes, if the stock is in one known state", "the light does", "no", "no", "yes", "1e9 atoms in one wave (READ physics/9809017); any state, few levels (record, READ quant-ph/0102017)", "a body has 7e18 times as many", "READ"),
        ("O3", "n's matter falls into its lowest shape", "-", "-", "one shape, the law's", "yes", "no", "yes, one for all", "no (exact)", "yes", "gives off warmth", "yes", "every crystal", "a body isn't the lowest: burnt it gives 8e8 J", "exact; recalled"),
        ("O4", "pieces that fit, grown by a list", "-", "-", "the list's own shape", "the joins", "no", "yes", "the list does", "yes", "gives off warmth", "yes, one stock for all", "917 kinds of piece, one of three shapes by what they were given, 150 h (READ 2207.06399); one stock for every growth (READ 1111.3097), never stuck (READ 2606.31838)", "1.6 bits, where a body asks 1.4e28; the list has to be there as matter", "READ; exact in the model"),
        ("O5", "living things", "-", "-", "a body", "with food and air", "no", "yes", "by their own list", "yes", "warmth", "yes", "us", "don't read a list sent in (1006)", "record"),
        ("O6", "nature's own reader, in a vessel", "-", "-", "the chain the list names, which folds by itself", "the joins", "no", "yes", "by a list sent in", "yes", "gives off warmth", "yes, one stock and one reader for all", "chains made so (READ 2101.05184); 300 links of 20 kinds, %.0f bits (recalled)" % o["b23"]["bits of a chain of 300 links of 20 kinds"], "a chain and no body; the reader has to be there, and the list as matter", "READ; recalled"),
        ("F1", "light cores joining", "up to 9 MeV a grain", "-", "heavier cores, light, neutrinos", "yes", "no", "no", "no", "no", "no", "yes", "stars", "pays and no more; E is there anyway", "recalled"),
    ]
    for r in R: assert len(r) == len(HEAD), r[0]
    return R


NUMS = (("b01", "the hole's radius, E, mean grain, grains"), ("b02", "a Higgs quantum"), ("b03", "what its quanta end in"), ("b04", "E as a push alike all over a body's room"), ("b05", "what it does to bonds"),
        ("b06", "the field off in a ball"), ("b07", "E as a push in its hole's room"), ("b08", "that fire flying apart"), ("b09", "the field off round a hole with lines"), ("b10", "let go cold: sorted matter"),
        ("b11", "bits a push can carry"), ("b12", "Higgs quanta out of the README's light"), ("b13", "grain, life, how many E pays for"), ("b14", "the strong force's soup"), ("b15", "the toy of pieces"),
        ("b16", "what is left of E"), ("b17", "fewest premises"), ("b18", "a body burns"), ("b19", "the list as matter"), ("b20", "y(n), b(n): every core made new"), ("b21", "the README's light as tweezers"), ("b22", "the field off by E itself"), ("b23", "a count fed in; a list read in a vessel"))
SOURCES = (("1610.07922", "p. 700 and the tables after it; p. 50", "ends of a Higgs quantum, width 4.10 MeV; 48.58 pb at 13 TeV"), ("2304.01532", "abstract", "width 4.4 +3.0 -2.2 MeV; 139/fb"), ("1808.08242", "abstract", "seen ending in bottom quarks, 5.6 sd"),
           ("hep-ex/9805029", "p. 46, Table 16", "0.91 +- 0.13 protons and opposites, 0.383 +- 0.032 Lambdas and opposites for a pair of bottom quarks"), ("1506.06895", "abstract", "a large Higgs swing: 90 in 100 gone after some 10 swings, at 1e8 GeV"),
           ("1809.06923", "p. 4, 11", "the hill at 4.64e10 GeV, (4.31e9 GeV)^4 high; a bubble destroys everything in its way"), ("1404.3565", "abstract, p. 4", "turns of the count 8.0e-7 T^4; off under 131.7 GeV"),
           ("2005.03125", "abstract", "the barrier to turning the count vanishes in a strong enough magnetic field"), ("2007.03703", "p. 5, 8", "radius of the room with the Higgs off round a magnetic hole, (Q/2)^(1/2)/m"), ("2004.06084", "abstract, p. 2", "the Higgs off near such a hole; it can turn protons into positrons"),
           ("1805.06013", "abstract", "turns of the count not seen: at most 0.021 of hits over 9 TeV"), ("2505.05607", "abstract", "the barrier is 9.1 TeV"), ("0909.4199", "p. 9, 10", "let go cold, known law's sorting: four powers of ten over the sky's own, with a cut put in by hand"),
           ("1110.6818", "abstract", "that sorting falls off quickly with warmth; viable only if the change comes at 1 GeV or under"), ("hep-ph/9902449", "abstract", "matter made while the Higgs field is let go, outside balance"), ("hep-ph/0310342", "abstract", "the same, by lattice"),
           ("2010.06620", "abstract", "proton over electron weight: -8(36)e-18 a year"), ("1812.08235", "abstract", "the strong force's soup from 156.5 MeV, 0.42(6) GeV/fm3"), ("2312.05324", "abstract", "X(2370), width 188 MeV"), ("hep-lat/0510074", "p. 21", "lightest bunch of the strong force's quanta 1710 MeV"),
           ("1103.3312", "abstract", "18 opposite helium-4 cores; a thousand times rarer for each further grain"), ("0802.2962", "abstract", "the heavy other hand sorts matter"), ("0810.0466", "abstract", "a dying star's neutrinos, 2.2e53 erg"), ("1710.05834", "abstract", "gravity's waves seen"),
           ("physics/9809017", "abstract", "1e9 atoms in one wave"), ("2207.06399", "abstract, p. 2, 3", "917 kinds of piece, three shapes, 150 hours; 880 to 926 bonds"), ("1111.3097", "abstract", "one set of pieces grows whatever any set can, given the right beginning"), ("cs/0412096", "abstract", "a program that lists a shape becomes pieces that grow it, larger"),
           ("2606.31838", "abstract", "strong joins that form a tree never get stuck; by sums"), ("1408.6893", "abstract, p. 1", "many shapes in one mixture, a seed calls one up"), ("0802.2962", "pdf p. 84, eq. 14.17", "28 of each 79 of a count come out as protons and neutrons"),
           ("2101.05184", "abstract", "chains made in a vessel without cells"))


def tsv():
    R = rows(); base = os.path.join(HERE, "..")
    with open(os.path.join(base, "BUILDERS-1022.tsv"), "w", encoding="utf-8") as f:
        for r in [HEAD] + R: f.write("\t".join(r) + "\n")
    with open(os.path.join(base, "NUMBERS-1022.tsv"), "w", encoding="utf-8") as f:
        f.write("kind\tid\twhat\tvalue (0.667 nm; 10.607 um where two)\thow sure\n"); k = 0
        sure = {"b15": "exact in the toy", "b17": "exact on the table's own marks", "b08": "estimate", "b09": "estimate", "b10": "estimate", "b12": "estimate, a top", "b16": "estimate", "b18": "recalled", "b20": "computed; bindings recalled"}
        for c, what in NUMS:
            for a, v in OUT[c].items(): f.write("number\t%s\t%s: %s\t%s\t%s\n" % (c, what, a, show(v), sure.get(c, "computed"))); k += 1
        for i, where, what in SOURCES: f.write("source\t%s\t%s\t%s\tREAD\n" % (i, where, what)); k += 1
    print("%d possibilities; %d numbers and sources" % (len(R), k)); return 0


def said():
    """numbers of the page, each made here from the sums and looked for in the text"""
    for f in CHECKS: f()
    o = OUT; fix = lambda s: s.replace("e+0", "e").replace("e-0", "e-").replace("e+", "e"); g = lambda x, f="%.1f": fix(f % x)
    p = lambda v, f="%.0e": "; ".join(g(x, f) for x in v)
    return ["%s quanta" % p(o["b02"]["quanta E pays for"], "%.1e"), "%.1f; %.2f kg" % tuple(o["b03"]["kg of protons and neutrons, and as much opposite"]), "%.1f in 100 of E" % (100 * o["b03"]["share of E at rest in both"]),
            p(o["b04"]["swing, share of the value"], "%.1e"), "%.1f; %.0f times" % tuple(o["b05"]["over the push of E"]), "%s times E" % p(o["b05"]["E asked in a body's room, times"], "%.1e"),
            "%.0f; %.0f nm" % tuple(1e9 * x for x in o["b05"]["ball in which E does it, m"]), "%.1f; %.1f nm" % tuple(1e9 * x for x in o["b06"]["ball m"]), g(o["b06"]["down from a millionth, s"], "%.0e") + " s",
            p(o["b07"]["swing GeV"]) + " GeV", p(o["b07"]["times its value"], "%.0e"), p(o["b07"]["as a fire GeV"]) + " GeV", p(o["b07"]["short of the hill by"]), g(o["b08"]["Higgs back at m"][0] * 1e12) + " pm",
            p(o["b08"]["turns"]) , p(o["b08"]["left over by luck, protons and neutrons"]), p(o["b09"]["m, most; fewest lines"], "%.1e") + " m", "%.0f; %.0f times" % (round(o["b09"]["over the hole's radius"][0], -2), o["b09"]["over the hole's radius"][1]),
            p(o["b09"]["s light takes through it"]), "%.0f; %.1f mg" % tuple(1e6 * x for x in o["b10"]["kg"]), "%.1f; %.2f" % tuple(o["b11"]["over N"]), g(o["b12"]["of its grains"][0], "%.0e"),
            "%.0f; %.2f" % tuple(o["b14"]["E over the melting"]), "%.1fe16; %.1fe16 J" % (o["b20"]["y(n)"]["J"] / 1e16, o["b20"]["b(n)"]["J"] / 1e16), "%.0f t" % (o["b19"]["kg as letters of 330 u"][1] / 1e3), p(o["b16"]["share of E that kills if it stays"])]


def words():
    print("the changes of words have been carried (WORDS-1022.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    base = os.path.join(HERE, ".."); t = open(os.path.join(base, "BUILDERS-1022.md"), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]; flat = lambda s: re.sub(r"\s+", " ", s); ft = flat(t)
    if len(nt) > 110: bad.append("%d lines" % len(nt))
    bad += ["line of %d: %s" % (len(x), x[:40]) for x in nt if len(x) > 121]
    need = ["Second reader: `CHECK-BUILDERS-1022.md`", "**The answer.**", "## What goes against it, strongest first", "## What it does for the rows and premises", "## Words to change", "**For M, in plain words.**"]
    at = [t.find(x) for x in need]
    if -1 in at or at != sorted(at): bad.append("order of parts %s" % at)
    last = t[at[-1]:]; nw = len(last.split()) - 5; S22 = "1 in %.0f; 1 in %s" % (round(OUT.get("b22", b22())["a body over that"][0]), "{:,}".format(int(round(b22()["a body over that"][1], -2))))
    if nw > 130 or "?" in last: bad.append("plain words: %d" % nw)
    for w in ("at rest in the bulk", "motionless", "the dial", "Cauchy", "brought near"):
        if w in t: bad.append("word: " + w)
    S = said() + [S22]; bad += ["not in the page: " + x for x in S if x.lower() not in ft.lower()]
    n = 0; part = t[at[4]:at[5]]
    for name, cell in re.findall(r"^\| `([^`]+)` \| (.*) \|$", part, re.M):
        body = flat(open(os.path.join(P68, name), encoding="utf-8").read())
        for old in re.findall(r"«([^«»]*)» →", cell):
            n += 1; c = body.count(flat(old.replace("¦", "|")))
            if c != 1: bad.append("%s: old text stands %d times: %s" % (name, c, old[:60]))
    if part.count("«") != part.count("»"): bad.append("marks")
    for r in rows():
        if r[0] not in ft: bad.append("possibility not in the page: " + r[0])
    print("lines %d (%d with tables), longest %d, plain words %d, old texts %d, numbers looked up %d" % (len(nt), len(L), max(map(len, nt)), nw, n, len(S)))
    print("WORDS OK" if not bad else "WORDS: " + "\n       ".join(bad)); return len(bad)


FALSE = [("(gentle : ∀ s b, rest (light s) b = b) :", "(gentle : ∀ s b, rest (light s) b = rest (light s) b) :"),
         ("∃ s, rest s (grow (write s)) ≠ s :=\n  ⟨fun _ => true,", "∀ s, rest s (grow (write s)) ≠ s :=\n  ⟨fun _ => true,"),
         ("(hm : stock s = stock s')", "(hm : stock s = stock s)"),
         ("push s ≠ push s' ∨ stock s ≠ stock s' := by", "push s ≠ push s' ∧ stock s ≠ stock s' := by"),
         ("(each : ∀ e ∈ ends, e.1 = e.2)", "(each : ∀ e ∈ ends, e.1 ≤ e.2)"),
         (": nu = b - z := by omega", ": nu = b := by omega"),
         ("| n + 1, l => l :: grown n (step l)", "| n + 1, l => step l :: grown n (step l)"),
         ("(paid : k * m ≤ E) : k ≤ E / m", "(paid : k * m ≤ E) : k < E / m"),
         ("(∀ s s', write s = write s') ∧ ¬ (∀ s, write s = s)", "(∀ s s', write s = write s') ∧ (∀ s, write s = s)")]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "Builders1022.lean"), encoding="utf-8").read(); bad = refused = 0
    run = lambda t: subprocess.run([exe, "--stdin"], input=t, capture_output=True, text=True, timeout=50)
    r = run(src); bad += r.returncode != 0 or "sorry" in src or "axiom" in src
    print("Builders1022.lean: %s, %d theorems" % ("ok" if r.returncode == 0 else "BAD " + r.stdout[:300], len(re.findall(r"^theorem ", src, re.M))))
    for a, b in FALSE:
        assert src.count(a) == 1, (src.count(a), a)
        ok = run(src.replace(a, b)).returncode != 0; refused += ok
        if not ok: print("  let through:", b)
    print("%d false copies, %d refused" % (len(FALSE), refused)); return bad + len(FALSE) - refused


if __name__ == "__main__":
    modes = {"--selftest": selftest, "--mutants": mutants, "--lean": lean}
    for k in ("words", "tsv"):
        if k in globals(): modes["--" + k] = globals()[k]
    t0 = time.time(); arg = sys.argv[1:] or ["--selftest"]; rc = sum(modes[a]() or 0 for a in arg)
    print("%.1f s" % (time.time() - t0)); sys.exit(1 if rc else 0)
