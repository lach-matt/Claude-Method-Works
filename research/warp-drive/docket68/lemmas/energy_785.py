#!/usr/bin/env python3
"""energy_785.py -- the README's rest energy goes over (785 (2)); one amount, read by each universe (786, 787).

Page: ENERGY-785.md; places in the record: ENERGY-785.tsv.  Own code; nothing of the record's scripts is imported.
Pairs of numbers: smallest and largest l (0.667 nm, 10.607 um).  E: the README's energy, that of a hole which holds its N
bits.  r_h: that hole's radius.  G5: the bulk's gravity, G l.  "Reads f times as much": there, by their own clocks.
  exact:    B2 B5 B6 B7 B8 B10 B11.   computed: B1 B3 B4 B9 B12 B14.   estimate: B13, the counts N but a body's.
  READ:     B7's entries (LIGHT-775, 2; ONEWAY-772, 5), l's two ends, N = 2.5e28 (706; 0.5 to 3.2e28, BITS-702), the
            body's make-up (stock.HUMAN), bonds 1.1947e10 J (LOOSE L1), the neck's write 33 min and 13 h (WIDTH-781),
            its gap 4.7 r_h (LACK-769), 9.3e51 bits for the Earth at the old count (earth_cap K5), mass excesses
            (AME2020 Table I), B15's quotes, B16's places.
  recalled: the drop's Coulomb number 0.711 MeV, a neutron star's 1.4 Suns in 12 km, sunlight 1361 W/m2.
  assumed:  one G5 for the whole bulk (785 (1), as read at 771); a wet body's bits go as its weight.

  B1  E for a person, and the l at which it is 70 kg x c^2
  B2  E goes as N^(2/3) l^(-1/3), m c^2 as N: they meet at one weight for each l
  B3  the bodies: a virus, a cell, a mouse, a person, a tonne, the Earth
  B4  item 108's line by the four-dimensional law, and the line that holds for a body's hole
  B5  a round README has a rest energy, E, though no part of it has rest mass; a straight beam has none
  B6  a hole or a throat of fixed size passes no energy in sum
  B7  the books of ours and theirs, by shape
  B8  the books at position n, by reading: what is counted twice
  B9  the most rest energy that can be handed over with no nucleon lost or made
  B10 two planes in one still bulk: an amount reads sqrt(G/G_n) times as much there
  B11 the energy that N bits ask for, there, when G5 is the bulk's
  B12 how much the reading must differ, and how much room each cause gives
  B13 what light's strength does to m c^2
  B14 what lands: size, power, warmth, room
  B15 the quotes on the page, word for word
  B16 the places in the table, word for word

Run: python3 energy_785.py --selftest | --mutants | --table
"""
import glob
import html
import math
import os
import re
import sys
import time
from fractions import Fraction as F

import sympy as sp

MUT = {}
HERE = os.path.dirname(os.path.abspath(__file__))
PI, G, C, HB = math.pi, 6.67430e-11, 299792458.0, 1.054571817e-34
LN2, MEV, U = math.log(2), 1.602176634e-13, 1.66053906660e-27
ELL = (0.667e-9, 10.607e-6)
KG, BITS, RANGE = 70.0, 2.5e28, (0.5e28, 3.2e28)
BODIES = (("virus", 1e-18), ("cell", 1e-12), ("mouse", 0.02), ("person", 70.0), ("tonne", 1e3), ("Earth", 5.972e24))
BONDS_J = 1.1947e10
HUMAN = {"O": 0.613533, "C": 0.228291, "H": 0.099877, "N": 0.025683, "Ca": 0.014268, "P": 0.011129, "K": 0.001998,
         "S": 0.001998, "Na": 0.001427, "Cl": 0.001355, "Mg": 0.000271, "Fe": 0.000060}
NUC = {"H": (1, 1, 7288.97), "C": (6, 12, 0.0), "N": (7, 14, 2863.42), "O": (8, 16, -4737.00), "Na": (11, 23, -9529.85),
       "Mg": (12, 24, -13933.6), "P": (15, 31, -24440.5), "S": (16, 32, -26015.5), "Cl": (17, 35, -29013.5),
       "K": (19, 39, -33807.2), "Ca": (20, 40, -34846.4), "Fe": (26, 56, -60607.0)}          # Z, A, excess in keV


def docket():
    for base in [os.environ.get("DOCKET68", ""), HERE, os.path.dirname(HERE)] + glob.glob(
            os.path.expanduser("/home/*/*/research/warp-drive/docket68")):
        if base and os.path.exists(os.path.join(base, "M-RULINGS-2026-10-03.md")):
            return base
    return None


def rh(bits, ell, g=G):
    """2 pi^2 r^3 c^3/(4 G5 hbar) = N ln2"""
    return (2 * bits * LN2 * HB * g * ell / (PI ** 2 * C ** 3)) ** (1 / 3)


def energy(bits, ell, g=G):
    """3 pi c^4 r^2/(8 G5)"""
    return 3 * PI * C ** 4 * rh(bits, ell, g) ** 2 / (8 * g * ell)


def bits_of(m):
    return 9.3e51 * BITS / 1.088e29 if m > 1e20 else BITS * m / KG


def meets(m, bits):
    """the l at which E(bits) is m c^2: E goes as l^(-1/3)"""
    return ELL[0] * (energy(bits, ELL[0]) / (m * C * C)) ** 3


def b1():
    e = [energy(BITS * (4 if MUT.get("B1") else 1), x) for x in ELL]
    r = [x / (KG * C * C) for x in e]
    l0 = meets(KG, BITS * (4 if MUT.get("B1") else 1))
    span = [meets(KG, n) for n in RANGE]
    old = meets(KG, 1.088e29)
    ok = 6.0e17 < e[1] < 6.3e17 and 1.5e19 < e[0] < 1.6e19 and 9.5e-9 < l0 < 1.1e-8 and abs(old / 0.19e-6 - 1) < 0.05
    return ok, ("E %.3g to %.3g J, %.4f to %.3f of 70 kg c^2 (%.3g J); equal at l = %.3g nm (count's range: %.2g to "
                "%.3g nm); at the old count %.3g um, as SEEN-702 has it; r_h %.3g, %.3g m" % (
                    e[1], e[0], r[1], r[0], KG * C * C, l0 * 1e9, span[0] * 1e9, span[1] * 1e9, old * 1e6,
                    rh(BITS, ELL[0]), rh(BITS, ELL[1])))


def b2():
    N, l, g, h, c, m, n = sp.symbols("N l G hbar c m n", positive=True)
    r = (2 * N * sp.log(2) * h * g * l / (sp.pi ** 2 * c ** 3)) ** sp.Rational(1, 3)
    E = 3 * sp.pi * c ** 4 * r ** 2 / (8 * g * l)
    if MUT.get("B2"):
        E = E * N ** sp.Rational(1, 3)
    exps = [sp.simplify(sp.diff(sp.log(E), v) * v) for v in (N, l, g)]
    ratio = sp.simplify(E.subs(N, n * m) / (m * c ** 2))
    slope = sp.simplify(sp.diff(sp.log(ratio), m) * m)
    ok = exps == [sp.Rational(2, 3), -sp.Rational(1, 3), -sp.Rational(1, 3)] and slope == -sp.Rational(1, 3)
    mx = [KG * (energy(BITS, x) / (KG * C * C)) ** 3 for x in ELL + (7.43e-6, 8.24e-6)]
    return ok, ("E goes as N^%s l^%s G^%s, E over m c^2 as weight^(%s): one weight for each l. For a wet body %.4g kg, "
                "%.2g kg; at 7.43 and 8.24 um %.2g and %.2g kg" % (*exps, slope, *mx))


def rows():
    out = []
    for name, m in BODIES:
        n = bits_of(m) * (1e6 if MUT.get("B3") else 1)
        out.append((name, m, n, [energy(n, x) / (m * C * C) for x in ELL], meets(m, n), [rh(n, x) / x for x in ELL]))
    return out


def b3():
    o = rows()
    l = {r[0]: r[4] for r in o}
    ok = (l["virus"] > l["cell"] > l["mouse"] > ELL[1] and ELL[0] < l["person"] < 2e-8 and
          ELL[0] < l["tonne"] < 1.1 * ELL[0] and l["Earth"] < 1e-20 and all(max(r[5]) < 0.6 for r in o))
    return ok, "; ".join("%s %.1e bits, E/(m c^2) %.2g, %.2g, enough for l up to %.2g m" % (
        r[0], r[2], *r[3], r[4]) for r in o) + "; person: 7.43 and 8.24 um are %.0f and %.0f times too long" % (
            7.43e-6 / l["person"], 8.24e-6 / l["person"])


def b4():
    h = 2 * PI * HB
    four = 8 * PI ** 2 * G * KG ** 2 / (h * C * LN2) * (3 if MUT.get("B4") else 1)
    five = [BITS * (KG * C * C / energy(BITS, x)) ** 1.5 for x in ELL]
    r4 = 2 * G * KG / C ** 2
    earth = 8 * PI ** 2 * G * 5.972e24 ** 2 / (h * C * LN2)
    wide = [(n / BITS) ** (1 / 3) for n in five]
    ok = abs(four / 1.875e20 - 1) < 2e-3 and 6e27 < five[0] < 7e27 and 7.5e29 < five[1] < 8.5e29 and r4 < 1e-15 * ELL[0]
    return ok, ("70 kg, four-dimensional law: %.4g bits, for a hole %.1e m wide in a bulk that reaches %.1e m: the law "
                "doesn't hold there; the line that does: %.2g and %.2g bits (%.2f and %.1f times ours; %.2f and %.1f "
                "times as wide); the Earth's: %.4g bits, %.1e times its own" % (
                    four, r4, ELL[0], *five, five[0] / BITS, five[1] / BITS, *wide, earth, earth / bits_of(6e24)))


def b5():
    w = sp.Symbol("w", positive=True)
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    if MUT.get("B5"):
        dirs = dirs[:1] * 6

    def mass(ds):
        e = sum(w for _ in ds)
        p = [sum(w * d[i] for d in ds) for i in range(3)]
        return sp.sqrt(sp.simplify(e ** 2 - sum(q ** 2 for q in p))), e
    each = mass([(1, 0, 0)])[0]
    whole, e = mass(dirs)
    beam = mass([(1, 0, 0)] * 6)[0]
    ok = each == 0 and sp.simplify(whole - e) == 0 and beam == 0
    return ok, "one quantum's rest energy %s; six that come in evenly from all sides %s of %s; six in one beam %s" % (
        each, whole, e, beam)


def b6():
    v, r, a, b, z = sp.symbols("v r a b z")
    mu = sp.Function("mu")(v)
    f = 1 - mu / r ** 2
    x = (v, r, a, b, z)
    g = sp.diag(0, 0, r ** 2, r ** 2 * sp.sin(a) ** 2, r ** 2 * sp.sin(a) ** 2 * sp.sin(b) ** 2)
    g[0, 0], g[0, 1], g[1, 0] = -f, 1, 1
    gi = sp.simplify(g.inv())
    n = 5
    gam = [[[sp.simplify(sum(gi[i, s] * (sp.diff(g[s, j], x[k]) + sp.diff(g[s, k], x[j]) - sp.diff(g[j, k], x[s]))
                             for s in range(n)) / 2) for k in range(n)] for j in range(n)] for i in range(n)]
    ric = sum(sp.diff(gam[i][0][0], x[i]) - sp.diff(gam[i][0][i], x[0]) + sum(
        gam[i][i][s] * gam[s][0][0] - gam[i][0][s] * gam[s][0][i] for s in range(n)) for i in range(n))
    flow = sp.simplify(ric)
    want = sp.Rational(3, 2) * sp.diff(mu, v) / r ** 3
    size = sp.sqrt(mu)
    ok = sp.simplify(flow - want) == 0 and sp.simplify(sp.diff(size, v) * 2 * size - sp.diff(mu, v)) == 0
    still = flow.subs(mu, sp.Symbol("k") + (v if MUT.get("B6") else 0)).doit()
    return ok and still == 0, "what runs in at a round hole of five dimensions: R_vv = %s; its size is sqrt(mu); size " \
        "fixed: %s" % (sp.sstr(want), still)


SHAPES = {                                   # ours: mouth, sky; theirs: mouth, sky.  Before and after, in E
    "rows' hole": ((1, 0, 1, 0), (0, 1, 0, 1)),
    "opened bridge, coin": ((0, 1, 1, 0), (1, 0, 0, 1)),
    "neck, bubble, street": ((0, 1, 0, 0), (0, 0, 0, 1)),
}


def b7():
    out, ok = [], True
    for name, (p, q) in SHAPES.items():
        ours, theirs = q[0] + q[1] - p[0] - p[1], q[2] + q[3] - p[2] - p[3]
        if MUT.get("B7") and name == "opened bridge, coin":
            theirs += 1
        ok &= ours + theirs == 0 and (theirs == 1) == name.startswith("neck")
        out.append("%s: ours %+d, theirs %+d" % (name, ours, theirs))
    return ok, "; ".join(out) + " (in E): only on the neck, the bubble and the street does E change sides"


def at_n(lands, stock, copy):
    """what is left over there when the copy stands: energy is kept"""
    return lands + stock - copy


def b8():
    m, hold = F(1), F(1, 500)                                       # the body's m c^2; the most that can be taken up
    out = {}
    for name, lands in (("a", F(1, 10)), ("a, small l", F(5, 2)), ("b", F(1)), ("c", hold)):
        stock = m - (lands if MUT.get("B8") else (hold if name == "c" else 0))
        out[name] = (stock, at_n(lands, stock, m))
    ok = all(s >= m * (1 - F(1, 100)) for s, _ in out.values()) and out["b"][1] == m and out["c"][1] == 0
    return ok, "lands, stock brings, left over, in m c^2: " + "; ".join("(%s) %s" % (
        k, ", ".join(str(x) for x in v)) for k, v in out.items()) + ". The stock brings its nucleons' m c^2 always"


def nuclear():
    floor = NUC["Fe"][2] / NUC["Fe"][1] * (0 if MUT.get("B9") else 1)
    up = down = mass = coul = elec = count = 0.0
    for k, share in HUMAN.items():
        z, a, d = NUC[k]
        atoms = share * KG / (a * U + d * 1e3 * 1.602176634e-19 / C ** 2)
        up += atoms * (d - a * floor)
        down += atoms * (a * NUC["H"][2] - d)
        count += atoms * a
        mass += atoms * (a * 931.49410 + d / 1e3)
        coul += atoms * 0.711 * z * (z - 1) / a ** (1 / 3)
        elec += atoms * z * 0.51099895
    return up * 1e3 * 1.602176634e-19, down * 1e3 * 1.602176634e-19, coul / mass, elec / mass, count


def b9():
    up, down, _, _, count = nuclear()
    mc = KG * C * C
    e = [energy(BITS, x) for x in ELL]
    ok = 0.9e16 < up < 1.7e16 and 4e16 < down < 6e16 and up < 0.03 * e[1]
    table = True
    base = docket()
    if base:
        p = os.path.join(base, "../../..", "extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv")
        if os.path.exists(p):
            got = {}
            for line in open(p, encoding="utf-8"):
                q = line.split("\t")
                if len(q) > 4 and q[0].isdigit():
                    got[int(q[0]), int(q[2])] = float(q[4])
            table = all(abs(got[z, a] - d) < 0.6 for z, a, d in NUC.values())
    return ok and table, (
        "%.3g nucleons; from iron to a body takes %.2g J, %.2g of its m c^2, %.2g and %.2g of E; from hydrogen it gives "
        "%.2g J; all bonds %.2g J, %.1g of m c^2, %.0e and %.0e of E" % (
            count, up, up / mc, up / e[0], up / e[1], down, BONDS_J, BONDS_J / mc, BONDS_J / e[0], BONDS_J / e[1]))


def b10():
    y, l, g5, X, w = sp.symbols("y l G5 X w", positive=True)
    pace = sp.exp(-y / l)                                      # their plane's clocks over ours, y deeper in one bulk
    room = sp.integrate(sp.exp(-2 * w / l), (w, 0, sp.oo)) * 2     # ours at the crest, bulk on both sides
    ours, theirs = g5 / room, pace ** (1 if MUT.get("B10") else 2) * g5 / room
    reads = X / pace
    ok = sp.simplify(reads / X - sp.sqrt(ours / theirs)) == 0 and sp.simplify(ours - g5 / l) == 0
    d = [4.7 * rh(BITS, x) / x for x in ELL]
    return ok, ("their strength %s of ours, the amount reads %s times as much: sqrt(G/G_n); on the neck, 4.7 r_h apart, "
                "the two clocks differ by %.1g and %.1g at the most" % (sp.simplify(theirs / ours), reads / X, *d))


def b11():
    N, l, ln, g5, h, c = sp.symbols("N l l_n G5 hbar c", positive=True)

    def e5(ell):
        g = g5 * (ell / l if MUT.get("B11") else 1)
        r = (2 * N * sp.log(2) * h * g / (sp.pi ** 2 * c ** 3)) ** sp.Rational(1, 3)
        return 3 * sp.pi * c ** 4 * r ** 2 / (8 * g)
    small = sp.simplify(e5(ln) / e5(l))
    e4 = sp.sqrt(N * h * c ** 5 * sp.log(2) / (4 * sp.pi * sp.Symbol("g", positive=True)))
    big = sp.simplify(e4.subs(sp.Symbol("g", positive=True), g5 / ln) / e4.subs(sp.Symbol("g", positive=True), g5 / l))
    return small == 1 and sp.simplify(big - sp.sqrt(ln / l)) == 0, (
        "the same N bits, there over here: small hole %s, whatever l is there; hole wider than l %s, that is "
        "sqrt(G/G_n)" % (small, big))


def b12():
    need = {}
    for name, m in BODIES:
        need[name] = [m * C * C / energy(bits_of(m), x) for x in ELL]
    p = need["person"]
    mid = [KG * C * C / energy(BITS, x) for x in (7.43e-6, 8.24e-6)]
    room = [4.7 * rh(BITS, x) / x for x in ELL]
    sun, star = G * 1.989e30 / C ** 2, 1.4 * G * 1.989e30 / C ** 2
    deep = {"Earth": G * 5.972e24 / C ** 2 / 6.371e6, "Sun's face": sun / 6.957e8,
            "neutron star": 1 / math.sqrt(1 - 2 * star / 12e3) - 1}
    if MUT.get("B12"):
        room = [1.0, 20.0]
    edge = 1 - 1 / p[1] ** 2
    weight = [[KG * x for x in ((1 - 3 * r), (1 + 3 * r))] for r in room]
    ok = 0.38 < p[0] < 0.42 and 9 < p[1] < 11 and max(room) < 1e-6 and deep["neutron star"] < 0.4
    return ok, ("needed, to make E read m c^2: " + "; ".join("%s %.2g, %.2g" % (k, *v) for k, v in need.items()) +
                "; person at 7.43 and 8.24 um %.1f, %.1f; as strength of gravity there, G_n/G: person %.2g, %.2g; room "
                "on the neck %.0e, %.0e; by depth: " % (*mid, p[0] ** -2, p[1] ** -2, *room) + ", ".join(
                    "%s %.1e" % x for x in deep.items()) + "; %.1f needs a place at %.4f of the way to a hole's edge "
                "(r_s over r); on the neck at a given l one weight fits, to %.0e, %.0e" % (
                    p[1], edge, (weight[0][1] - weight[0][0]) / KG, (weight[1][1] - weight[1][0]) / KG))


def b13():
    _, _, coul, elec, _ = nuclear()
    if MUT.get("B13"):
        coul *= 100
    prot = 0.55 * 1.0 / 938.3
    return 5e-4 < coul < 2e-3 and coul + prot < 3e-3, (
        "of a body's m c^2 the charges' push in its nuclei is %.1e, the protons' own %.0e (recalled), the electrons' "
        "rest %.1e: with light at 0.2 of ours m c^2 falls by %.1e at the most, the strong force left alone" % (
            coul, prot, elec, 0.8 * (coul + prot)))


def b14():
    e = [energy(BITS, x) for x in ELL]
    write = (33 * 60.0, 13 * 3600.0)
    p = [a / b for a, b in zip(e, write)]
    if MUT.get("B14"):
        p = [x * 1e6 for x in p]
    sun = [math.sqrt(x / (4 * PI * 1361)) / 1e3 for x in p]
    push = 101325 * 0.07
    warm = 3500 * KG
    ok = 140 < e[1] / 4.184e15 < 155 and 3600 < e[0] / 4.184e15 < 3800 and 10 < sun[1] < sun[0] < 1000
    return ok, ("%.3g to %.3g megatons; over the neck's write %.1e and %.1e W, as bright as sunlight at %.0f and %.0f "
                "km; one degree of warmth in the copy %.1e and %.1e of E; air out of its room %.1g J, %.0e of E" % (
                    e[1] / 4.184e15, e[0] / 4.184e15, *p, *sun, warm / e[0], warm / e[1], push, push / e[1]))


QUOTES = (
    (785, "it has to contain a rest energy even though the matter is supplied by position n"),
    (785, "what ever the rest energy of the geometric object contained within the README does transfer"),
    (785, "may the README's energy arrive at position n along with its order"),
    (786, "the same rest energy may read different in two different universes"),
    (787, "one and the same amount of energy goes over, but what it counts for there depends on that universe"),
    (136, "the README is the energy, not separate"),
    (136, "activates the higgs field forming the mass defined in the README"),
    (137, "matter is neither created nor destroyed, only reorganized"),
    (148, "matter at position 2 can rearrange to accommodate the README"),
    (155, "Into the copy's mass"),
    (155, "Position 2's expansion"),
    (111, "that and only that which is provided by the closing of the horizon."),
    (133, "There is only one exact energy needed for any given README"),
    (240, "The mass on position 2's side is not equal to ours."),
    (336, "I think it is B"),
    (432, "the energy is there at the opening. It is the README itself."),
    (280, "not a change in its expansion rate everywhere."),
    (680, "The README is currently massless/matterless, only information about the matter/mass"),
    (693, "The other end of our corridor is whatever we chose to entangle to"),
    (750, "nothing from position n should be lost, and we should gain nothing"),
)


OTHERS = ("LIGHT-775.md", "MOVED-776.md", "SEEN-702.md", "OPENING-741.md")


def flat(s):
    return re.sub(r"\s+", " ", s)


def b15():
    base = docket()
    if not base:
        return True, "the record isn't here: not checked"
    t = open(os.path.join(base, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    marks = [(int(m.group(1)), m.start()) for m in re.finditer(r"(?m)^(\d+)\. ", t)]
    at = {}
    for i, (n, p) in enumerate(marks):
        at.setdefault(n, t[p:marks[i + 1][1] if i + 1 < len(marks) else len(t)])
    quotes = QUOTES + (((336, "the energy crosses to position n"),) if MUT.get("B15") else ())
    bad = [(n, q) for n, q in quotes if flat(q) not in flat(at[n])]
    page, missing, said = os.path.join(docket() or HERE, "ENERGY-785.md"), [], []
    if os.path.exists(page):
        pool = flat(t + " ".join(open(os.path.join(base, x), encoding="utf-8").read() for x in OTHERS))
        said = [q for q in re.findall(r'"([^"]+)"', flat(open(page, encoding="utf-8").read())) if q.count(" ") > 1]
        missing = [q for q in said if q not in pool]
    return not bad and not missing, "%d quotes found in their items, %d on the page found in the record%s" % (
        len(quotes) - len(bad), len(said) - len(missing), "; NOT: %s" % (bad + missing) if bad + missing else "")


def b16():
    base, tsv = docket(), os.path.join(docket() or HERE, "ENERGY-785.tsv")
    if not base or not os.path.exists(tsv):
        return False, "table or record missing"
    lines = open(tsv, encoding="utf-8").read().rstrip("\n").split("\n")
    if MUT.get("B16"):
        lines[3] = lines[3].replace("radiation", "gloom")
    seen, bad = {}, []
    joined = open(os.path.join(base, "warptheorem.py"), encoding="utf-8").read()
    joined = flat(re.sub(r'"\s*\n\s*"', "", joined))
    for row in lines[1:]:
        where, line, now, new, why = row.split("\t")[:5]
        if where == "chainmap.html":        # the map as it stood at item 783; it has been rewritten since
            continue
        if where.startswith("row "):
            if now not in joined:
                bad.append((where, now))
            continue
        if where not in seen:
            raw = open(os.path.join(base, where), encoding="utf-8").read().split("\n")
            seen[where] = [flat(html.unescape(re.sub(r"<[^>]+>", "", x))) for x in raw]
        text = seen[where]
        near = flat(" ".join(text))
        if now.strip("…") not in near:
            bad.append((where, line))
    return not bad, "%d places, %d of them the register's rows; words not found: %s" % (
        len(lines) - 1, sum(x.startswith("row ") for x in lines), bad or "none")


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16]


def main(argv):
    t = time.time()
    if argv[:1] == ["--mutants"]:
        caught = 0
        for f in CHECKS:
            n = f.__name__.upper()
            MUT.clear()
            MUT[n] = True
            try:
                ok = f()[0]
            except (ValueError, TypeError, ZeroDivisionError, KeyError):
                ok = False
            caught += not ok
            print("%-4s %s" % (n, "NOT CAUGHT" if ok else "caught"), flush=True)
        MUT.clear()
        print("mutants caught %d of %d, %.0f s" % (caught, len(CHECKS), time.time() - t))
        return int(caught != len(CHECKS))
    if argv[:1] == ["--table"]:
        for r in rows():
            print("%-7s %8.1e kg %8.1e bits  E %.2e %.2e J  E/mc2 %.2e %.2e  l up to %.2e m  r_h/l %.1e %.1e" % (
                r[0], r[1], r[2], *[energy(r[2], x) for x in ELL], *r[3], r[4], *r[5]))
        for n in (RANGE[0], BITS, RANGE[1], 1.088e29):
            print("70 kg at %.2e bits: E/mc2 %.3f %.3f, equal at %.3g nm" % (
                n, *[energy(n, x) / (KG * C * C) for x in ELL], meets(KG, n) * 1e9))
        return 0
    good = 0
    for f in CHECKS:
        ok, msg = f()
        good += bool(ok)
        print("%-4s %-4s %s" % ("ok" if ok else "FAIL", f.__name__.upper(), msg), flush=True)
    print("%d of %d, %.0f s" % (good, len(CHECKS), time.time() - t))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
