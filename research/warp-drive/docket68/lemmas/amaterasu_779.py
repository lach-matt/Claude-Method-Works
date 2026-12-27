#!/usr/bin/env python3
"""amaterasu_779.py -- the Amaterasu particle: how it bends, shines, hits, and what it says to our work (item 779).

Own code, from the laws.  SI units, energies in eV.  Nothing is written anywhere.

READ (papers opened, see AMATERASU-779.tsv): 244 EeV (+-29, +51 -76), 212 if iron, zenith angle 38.6, exposure 1.6e4
km2 sr yr, limits on fast magnetic charges, the loss of such a charge in air at a Lorentz factor of 1e11 and where one
kind of loss takes over from another.  READ from the record: l at its two ends, the README's r_h, B* l = 6.026e18 T m,
the pole's weight (454 and 57,000 TeV), the counts of lines and poles.  RECALLED: constants of nature, the slowing of
light by the electron's cloud, the rough share of gluons in a proton, the size of the hit on air.
ASSUMED: the Galaxy's lines are 3 microgauss, alike over 1 kpc; the void's 1 nanogauss, alike over 1 Mpc (upper limit).

  K1  the energy in joules, and in the middle of the hit
  K2  the bend, followed step by step: electron, proton, iron, magnetic charge
  K3  through the void's cells: the angles, beside the discoverers' own limits
  K4  the electron shines its energy away: 1.1e13 times a proton; what is left after 1 kpc
  K5  as waves: length, narrowest ring in lines, spin
  K6  a magnetic charge: 68.5 times the force on a proton; energy per kpc; the papers' own tables checked
  K7  traced back through the Galaxy: a magnetic charge of this energy keeps no direction
  K8  what such a charge leaves in the air, beside what was seen
  K9  the most it can lose in one hit (exact), checked by boosting there and back
  K10 how much energy a plain charge would need to leave 2.4e20 eV in the air
  K11 counts: one event, the limits, and what the Earth would catch
  K12 how far such a charge runs through rock
  K13 gravity's waves shed by something faster than they are, four dimensions; Moore and Nelson's bound got again
  K14 the same into the bulk, five dimensions; the weight of the bulk's modes; Cline and Valcarcel's number got again
  K15 our pages: lines slow light and not gravity; the birth's rest heat slows gravity by 1e-68
  K16 matter against light: 7e-24; lines that would let it outrun light; a smallest length alike for everyone
  K17 the hit beside our plane's scale and the bulk's
  K18 the neck's lines: how many, how long to catch as many, and how little they would bend this particle
  K19 the sum in 2504.17802: a push of 1.6e-22 N gives far less than the energy seen
  K20 a neutrino's chance to hit the air; how much of the sky the void fills

  python3 amaterasu_779.py --selftest | --mutants
"""
import math
import sys

import numpy as np
from scipy.integrate import quad

MUT = set()
E0, QE, C, HB, MU0, GN = 244e18, 1.602176634e-19, 299792458.0, 1.054571817e-34, 1.25663706212e-6, 6.67430e-11
ALPHA, HBC = 1 / 137.035999, 1.973269804e-7                      # HBC in eV m
ME, MP, MFE = 0.51099895e6, 938.27209e6, 52.09e9                 # eV
PC = 3.0856775814913673e16
GAL, VOID = (3e-10, 1e3 * PC), (1e-13, 1e6 * PC)                 # tesla, metres
ELL, RH, POLE = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (57000e12, 454e12)
BL = 6.026e18                                                    # T m, the record's B* l
MPL = 1.220890e28                                                # eV
YEAR, EARTH = 3.156e7, 4 * math.pi * 6.371e8 ** 2                # s, cm2
SLANT = 1033 * math.exp(-1370 / 8400.0) / math.cos(math.radians(38.6))  # g/cm2 of air along the way


def mut(k):
    return k in MUT


def near(a, b, t):
    return abs(a / b - 1) < t


def middle(e, m=MP):
    """energy in the middle, a thing of energy e on one nucleon at rest"""
    return math.sqrt(2 * e * MP * (0.5 if mut("K1") else 1) + MP ** 2 + m ** 2)


def k1():
    j, p, fe = E0 * QE, middle(E0), middle(212e18 / 56)
    pair = [(2 * w) ** 2 / (2 * MP) for w in POLE]
    ok = near(j, 39.1, .01) and near(p, 677e12, .01) and near(fe, 84.3e12, .01) and near(pair[1], 4.39e20, .01)
    return ok, "%.1f J; middle %.0f TeV (proton), %.0f a nucleon (iron, 212 EeV); a pair of our poles needs %.2g or \
%.2g eV on a nucleon" % (j, p / 1e12, fe / 1e12, pair[0], pair[1])


def follow(kind, e, b, length, n=4000):
    """direction and energy after a way of that length across (or, for a pole, from across) even lines b along x"""
    lines = np.array([1.0, 0, 0])
    p = np.array([0, 0, 1.0]) * e                                # momentum times c, eV; all of them run at c
    pull = C * b                                                 # eV per metre for one unit of charge

    def force(q):
        u = q / np.linalg.norm(q)
        if kind == "pole":
            return pull / (2 * ALPHA) * lines
        return {"electron": -1, "proton": 1, "iron": 26}[kind] * pull * np.cross(u, lines)
    h = length / n
    for _ in range(n):
        a = force(p)
        m = force(p + h * a / 2)
        m2 = force(p + h * m / 2)
        p = p + h * (a + 2 * m + 2 * m2 + force(p + h * m2)) / 6
    if mut("K2"):
        p[2] *= 1.02
    return p


def k2():
    b, el = GAL
    turn = {}
    for kind, e in (("electron", E0), ("proton", E0), ("iron", 212e18)):
        p = follow(kind, e, b, el)
        turn[kind] = math.degrees(math.atan2(p[1], p[2]))
        keep = np.linalg.norm(p) / e
        if abs(keep - 1) > 1e-9:
            return False, "energy not kept"
    pole = follow("pole", E0, b, el)
    lean, gain = math.degrees(math.atan2(pole[0], pole[2])), np.linalg.norm(pole) - E0
    rad = [E0 / (C * GAL[0]), 212e18 / 26 / (C * GAL[0]), E0 / (C * VOID[0]), 212e18 / 26 / (C * VOID[0])]
    kpc = [r / PC / 1e3 for r in rad]
    ok = near(turn["electron"], -turn["proton"], 1e-9) and near(abs(turn["proton"]), .651, .01) and \
        near(abs(turn["iron"]), 19.5, .01) and near(kpc[0], 87.9, .01) and near(kpc[1], 2.94, .01)
    return ok, "1 kpc of 3 uG turns an electron %+.2f, a proton %+.2f, iron %+.1f degrees; a pole leans %.0f degrees \
to the lines and gains %.1e eV; radii %.0f and %.1f kpc, in 1 nG %.0f and %.1f Mpc" % (
        turn["electron"], turn["proton"], turn["iron"], abs(lean), gain, kpc[0], kpc[1], kpc[2] / 1e3, kpc[3] / 1e3)


def walk(z, e, b, cell, n, tries=4000, pole=False, seed=1):
    """n cells of even lines with random directions; the mean-square angle between first and last direction"""
    rng = np.random.default_rng(seed)
    p = np.tile([0, 0, 1.0], (tries, 1)) * e
    for _ in range(n):
        u = rng.normal(size=(tries, 3))
        u /= np.linalg.norm(u, axis=1)[:, None]
        for _ in range(20):
            if pole:
                p = p - C * b * cell / 20 / (2 * ALPHA) * u      # traced back
            else:
                d = p / np.linalg.norm(p, axis=1)[:, None]
                p = p + z * C * b * cell / 20 * np.cross(d, u)
    ang = np.degrees(np.arccos(np.clip(p[:, 2] / np.linalg.norm(p, axis=1), -1, 1)))
    return math.sqrt(np.mean(ang ** 2)), np.median(ang), np.linalg.norm(p, axis=1)


def k3():
    n = 1 if mut("K3") else 27
    p, fe = walk(1, E0, *VOID, n)[0], walk(26, 212e18, *VOID, 10)[0]
    low = walk(26, 164e18, *VOID, 33)[0]
    ok = .8 < p < 1 and 15 < fe < 20
    return ok, "27 Mpc in the void's cells turn a proton %.1f degrees, 10 Mpc turn iron %.0f (the discoverers: under 1 \
and under 20); iron at 164 EeV over 33 Mpc: %.0f" % (p, fe, low)


def shine(z, m, e, b):
    """eV per metre shone away across lines b"""
    g = e / m
    return (z * QE) ** 4 * b ** 2 * g ** 2 / (6 * math.pi * 8.8541878128e-12 * (m * QE / C ** 2) ** 2 * C ** 2) / QE


def k4():
    ratio = shine(1, ME, E0, GAL[0]) / shine(1, MP, E0, GAL[0])
    far = {k: E0 / shine(1, ME, E0, b) / PC for k, b in (("gal", GAL[0]), ("void", VOID[0]))}
    k = shine(1, ME, E0, GAL[0]) / E0 ** (1 if mut("K4") else 2)
    e, s = E0, 0.0                                               # dE/ds = -k E^2, followed
    while s < 1e3 * PC:
        h = min(.02 / (k * e), 1e3 * PC - s)
        e = e / (1 + k * e * h)
        s += h
    chi = E0 / ME * GAL[0] / 4.414e9
    ok = near(ratio, 1.137e13, .01) and near(far["gal"], 1.17e-3, .02) and 2e14 < e < 4e14 and chi < 1e-3
    return ok, "%.4g times a proton; an electron loses it all in %.2g pc (%.0f times the Earth's way to the Sun) of \
the Galaxy's lines, %.0f kpc of 1 nG; after 1 kpc at most %.1e eV are left; a proton needs %.0e pc" % (
        ratio, far["gal"], far["gal"] * 206265, far["void"] / 1e3, e, far["gal"] * ratio)


def k5():
    lam = 2 * math.pi * HBC / (E0 if not mut("K5") else E0 * 4)
    ring = math.sqrt(HB / (QE * GAL[0]))
    spin = (1.15965e-3 * E0 / ME, 1.792847 * E0 / MP)
    l5 = [(HB * GN / C ** 3 * x) ** (1 / 3) for x in ELL]
    ok = near(lam, 5.08e-27, .01) and near(ring, 1.48e-3, .01) and near(spin[0], 5.54e11, .01) and \
        l5[0] > lam and near(l5[1] / lam, 27.7, .03)
    return ok, "wave %.2e m, whatever it is; narrowest ring in the Galaxy's lines %.1f mm for any single charge; the \
spin turns %.1e (electron) or %.1e (proton) times for each turn of the way; the bulk's smallest \
length %.1e or %.1e m" % (
        lam, ring * 1e3, spin[0], spin[1], l5[0], l5[1])


def lift(b, el):
    """eV one step of magnetic charge gains along lines: (h/e) B L / mu0"""
    return 2 * math.pi * HB / QE * b * el / MU0 / QE


def k6():
    f = lift(1, 1) / C * (.5 if mut("K6") else 1)
    kpc = lift(*GAL)
    jets, sheets, gal10 = lift(1e-8, 1e2 * PC), lift(1e-10, 30e6 * PC), lift(3e-10, 1e4 * PC)
    ok = near(f, 1 / (2 * ALPHA), 1e-4) and near(kpc, 1.9e20, .01) and near(jets, 6.4e20, .02)
    ok = ok and near(sheets, 1.9e24, .02)
    return ok, "force on it %.2f times that on a proton; 1 kpc of 3 uG gives %.2e eV, a void's cell %.1e; jets and \
sheets %.1e, %.1e (2604.21099 prints the same; 2403.12322 has 1.7e20, 5e23, low by %.1f and %.1f; the 2000 paper's \
3e20 for a galaxy should be %.1e)" % (f, kpc, lift(*VOID), jets, sheets, jets / 1.7e20, sheets / 5e23, gal10)


def k7():
    out = {}
    for n in (1, 2, 3):
        out[n] = (walk(1, E0, *GAL, n)[1], walk(26, 212e18, *GAL, n)[1], walk(0, E0, *GAL, n, pole=not mut("K7"))[1])
    rng = np.random.default_rng(3)
    u = rng.normal(size=(20000, 10, 3))
    u /= np.linalg.norm(u, axis=2)[:, :, None]
    e = np.linalg.norm(u.sum(axis=1), axis=1) * lift(*GAL)
    share = np.mean(e > 1.7e20)
    ok = all(out[n][2] > 1.6 * out[n][1] for n in out) and out[3][2] > 40 and out[3][0] < 2 and share > .9
    return ok, "traced back through 1, 2, 3 kpc (median): proton %.1f %.1f %.1f, iron %.0f %.0f %.0f, pole %.0f %.0f \
%.0f degrees; a pole from rest has %.1e eV after ten such cells (median), over 1.7e20 in %.0f of 100" % (
        *[out[n][0] for n in (1, 2, 3)], *[out[n][1] for n in (1, 2, 3)], *[out[n][2] for n in (1, 2, 3)],
        np.median(e), 100 * share)


def loss(g):
    """GeV per g/cm2 a one-step charge leaves in air.  READ: pairs take over at 1e4, nuclei at 1e6 and as g^1.28, and
    7e8 in all at 1e11.  That fixes the three"""
    s = 1e-4
    a = 7e8 / (1 + 1e11 * s + s * 1e6 ** -.28 * 1e11 ** 1.28)
    return a * (1 + s * g + s * 1e6 ** -.28 * g ** 1.28)


def k8():
    left = [loss(E0 / w) * SLANT * 1e9 for w in POLE]
    muon = 1.4e-6 * .10566 * (1 / (2 * ALPHA)) ** 2 * (E0 / POLE[1])  # pairs, scaled from a muon's loss (recalled)
    strong = [E0 / w * .2 * 6.022e23 * 5e-26 * SLANT * 1e9 for w in POLE]    # READ law; 0.2 GeV, 50 mb a nucleon
    if mut("K8"):
        left = [x * 1e4 for x in left]
    ok = 1e14 < left[1] < 1e15 and 1e12 < left[0] < 3e13 and .3 < muon / loss(E0 / POLE[1]) < 4
    return ok, "%.0f g/cm2 of air; at a Lorentz factor of %.1e (%.1e) our pole leaves %.0e (%.0e) eV: %.0e (%.0e) \
times less than seen (LHAASO's own scale: %.0e); the pair loss got another way: %.0f against %.0f GeV; \
with a proton's strong force too %.0e (%.0e) times less" % (
        SLANT, E0 / POLE[1], E0 / POLE[0], left[1], left[0], E0 / left[1], E0 / left[0],
        E0 / (160e12 * E0 / POLE[1] / 1e5), muon, loss(E0 / POLE[1]),
        E0 / (strong[1] + left[1]), E0 / (strong[0] + left[0]))


def hardest(w, m=MP):
    g = E0 / w
    return 2 * m * (g * g - 1) / (1 + 2 * g * m / w + (m / w) ** 2) / (E0 if not mut("K9") else E0 / 3)


def k9():
    f = [hardest(w) for w in POLE]
    chk = []
    for w in (POLE[1], 10 * POLE[1]):                            # straight back in the middle frame, by hand
        p = math.sqrt(E0 ** 2 - w ** 2)
        v = p / (E0 + MP)
        g = (E0 + MP) / math.sqrt(w ** 2 + MP ** 2 + 2 * E0 * MP)
        chk.append((g * (g * MP + v * (g * v * MP)) - MP) / E0)
    ok = near(chk[0], hardest(POLE[1]), 1e-6) and near(chk[1], hardest(10 * POLE[1]), 1e-6) and near(f[1], .69, .01)
    hits = 1 / f[0]
    barn = hits / (SLANT / 1.6605e-24) / 1e-24
    air = hardest(POLE[0], 14 * MP)
    return ok, "at most %.2f of its energy to one nucleon at 454 TeV, %.1e at 57,000 (%.1e to a whole nitrogen): there \
it takes %.0f of the hardest hits, so %.0f barn a nucleon, a proton has 0.1" % (f[1], f[0], air, hits, barn)


def k10():
    lo, hi = 1e6, 1e13
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if loss(mid) * SLANT * 1e9 < E0 else (lo, mid)
    if mut("K10"):
        lo *= 1e3
    e = [lo * w for w in POLE]
    ok = 2e10 < lo < 8e10 and 1e25 < e[1] < 4e25
    return ok, "Lorentz factor %.1e: %.0e eV at 454 TeV, %.0e at 57,000. 1 nG over 1 Mpc gives %.0e a cell, so %.0e \
cells in a row" % (lo, e[1], e[0], lift(*VOID), (e[1] / lift(*VOID)) ** 2)


def k11():
    one = 1 / (1.6e4 * 1e10 * YEAR) * (1e3 if mut("K11") else 1)
    here = math.exp(np.interp(math.log(E0 / POLE[1]), np.log([1e5, 1e6, 1e7]), np.log([2.557e-16, 2.24e-18, 8.8e-19])))
    catch = lambda f: f * math.pi * EARTH                        # noqa: E731   a second, all ways down
    rec = 1.5e8 / (catch(1e-18) / 2) / YEAR
    luck = 1.6e4 / (1.6e4 + 1.22e5)                              # all on the smaller array (Auger's share recalled)
    ok = near(one, 1.98e-22, .02) and here > 1e3 * one and near(rec * 12, 7, .08)
    return ok, "one such event is %.1e per cm2 s sr. Limits: IceCube 2e-19, %.0f times more; LHAASO %.0e at this \
Lorentz factor; Auger 3e-21 from 1e11 up; Parker 1e-15. The Earth would get one every %.0f s; 15,800 of one kind in \
%.1f years. The record's seven months: %.1f with its 1e-18, %.0f with 2e-19. If the sky sent them evenly, the smaller \
array gets the only one %.0f times in 100" % (
        one, 2e-19 / one, here, 1 / catch(one), 15800 / (catch(one) / 2) / YEAR, rec * 12, rec * 60, 100 * luck)


def k12():
    way = [quad(lambda x: math.exp(x) * w / 1e9 / loss(math.exp(x)), math.log(3), math.log(E0 / w))[0] for w in POLE]
    earth = 2 * 6.371e8 * 5.51 * 1.0 * (100 if mut("K12") else 1)
    r = [x / earth for x in way]
    return .1 < r[1] < 5 and r[0] > 3, "it runs through %.1e g/cm2 (454 TeV) or %.1e (57,000): %.1f or %.0f times \
straight through the Earth" % (way[1], way[0], r[1], r[0])


def shed4(p, d):
    """eV^2 of power shed as gravity's waves, four dimensions, d = how much slower they are"""
    return p * p / MPL ** 2 * quad(lambda k: k * (2 * d * (1 - k / p)) ** 2, 0, p)[0] * (100 if mut("K13") else 1)


def bound4(p, el):
    return math.sqrt(1 / (3 * shed4(p, 1.0) * el / HBC / p))   # the loss goes as p^4: time left is p/(3 loss)


def k13():
    closed = near(shed4(1e20, 1e-3), 1e80 * 1e-6 / 3 / MPL ** 2, 1e-6)
    mn = MPL / math.sqrt((.1 * 3e20) ** 3 * 1e4 * PC / HBC)      # their time limit, their numbers
    got = bound4(.1 * 3e20, 1e4 * PC)
    p, fe = bound4(.1 * E0, 1e7 * PC), bound4(.1 * 212e18 / 56, 1e7 * PC)
    ok = closed and near(mn, 2e-15, .1) and near(got, mn, 1e-3)
    return ok, "their bound got again, %.1e over 10 kpc; Amaterasu over 10 Mpc: gravity slower than matter by at most \
%.0e (proton) or %.0e (iron)" % (mn, p, fe)


def shed5(p, d, ell, plain=False):
    """the same into a bulk of reach l (short waves: an open fifth direction); modes weigh l/pi each dm, 4/3 for spin"""
    top = math.sqrt(2 * d)
    inner = quad(lambda x: x ** 2 * (1 - x) ** 2, 0, 1)[0] * quad(lambda y: (1 - y * y) ** 2, 0, 1)[0]
    c = inner * top ** 5
    if plain:
        return c / d ** 2.5
    return c * 4 / 3 / math.pi * ell / HBC * p ** 5 / MPL ** 2 * (1e6 if mut("K14") else 1)


def bound5(p, el, ell):
    return (1 / (4 * shed5(p, 1.0, ell) * el / HBC / p)) ** .4   # goes as p^5


def k14():
    from scipy.special import j1, y1
    w = lambda x: 2 / math.pi ** 2 / x / (j1(x) ** 2 + y1(x) ** 2)     # noqa: E731   weight of a mode, l = 1
    modes = near(w(1e-3), 5e-4, .01) and near(w(300.0), 1 / math.pi, .01)
    cv = shed5(1, 1, 1, plain=True)
    mm = bound4(3e19, 1e4 * PC) / bound5(3e19, 1e4 * PC, 1e-3)
    p = [bound5(.1 * E0, 1e7 * PC, x) for x in ELL]
    fe = [bound5(.1 * 212e18 / 56, 1e7 * PC, x) for x in ELL]
    ok = modes and near(cv, .1, .02) and 1e5 < mm < 1e7 and near(p[1], 9.8e-22, .1)
    return ok, "a millimetre of bulk sharpens it %.0e times (they say some 1e7); our bulk, 10 Mpc: at most %.0e or \
%.0e (proton), %.0e or %.0e (iron)" % (mm, p[0], p[1], fe[0], fe[1])


def k15():
    gal = [(GAL[0] * x / BL) ** 2 / 2 for x in ELL]
    street = 1 - 1 / math.sqrt(1 + .26 ** 2)
    sign = -1 if not mut("K15") else 1                           # light in lines is slower than gravity: none is shed
    rest = (ELL[1] * 2.195e-18 / C) ** 2 * .040 * 9.2e-5
    ok = sign * street < 0 and gal[1] < 1e-60 and near(math.log10(rest), -67.7, .01)
    return ok, "light in the Galaxy's lines is slower by %.0e or %.0e, in a street of b = 0.26 by %.3f, and gravity \
isn't: wrong side for the bound. The birth's rest heat slows gravity by %.0e, %.0e times under it" % (
        gal[0], gal[1], street, rest, bound5(.1 * E0, 1e7 * PC, ELL[1]) / rest)


def k16():
    d = [(m / e) ** 2 / 2 for m, e in ((MP, E0), (MFE, 212e18))]
    ours = [BL / x * MP / E0 for x in ELL]
    cloud = 4.414e9 * math.sqrt(d[0] / (7 / 90 * ALPHA / math.pi))
    l5 = [(HB * GN / C ** 3 * x) ** (1 / 3) for x in ELL]
    part = .1 * 212e18 / 56                                      # a part of iron, eV
    eta = [d[1] / ((part * x / HBC) ** 2) * (1 if not mut("K16") else 1e18) for x in l5]
    slow = [2e-17 / ((part * x / HBC) ** 2) for x in l5]         # the other sign: 2e-17 (READ, 2405.03528, p. 4)
    ok = near(d[0], 7.4e-24, .01) and near(d[1], 3.0e-20, .02) and max(eta) < 1e-15
    ok = ok and max(slow) < 1e-12 and near(cloud, .9, .05)
    return ok, "matter isn't faster than light by more than %.1e (proton), %.1e (iron); it would outrun light across \
%.0e or %.0e T by 676's law, and across %.1f T by the electron's cloud; a cone bent at the bulk's smallest length: at \
most %.0e or %.0e of what one would guess, and %.0e or %.0e the other way" % (
        d[0], d[1], ours[0], ours[1], cloud, eta[0], eta[1], slow[0], slow[1])


def k17():
    f, s = 10.5e12, middle(E0)
    a = .5 / quad(lambda x: x ** -.4 * (1 - x) ** 6, 0, 1)[0]    # gluons carry half; x g = a x^-0.4 (1-x)^6 (recalled)

    def pairs(tau):
        def g(x):
            return a * x ** -.4 * (1 - x) ** 6
        return quad(lambda y: quad(lambda z: g(math.exp(z)) * g(math.exp(y - z)), y, 0)[0], math.log(tau), 0)[0]
    n = pairs((f / s) ** 2)
    size = math.pi * (HBC / f) ** 2 * 1e4                        # cm2
    odds = n * size / 8e-26 * (1e6 if mut("K17") else 1)         # a proton on a nucleon of air, some 80 mb (recalled)
    l5 = [(HB * GN / C ** 3 * x) ** (1 / 3) for x in ELL]
    ok = 1e-9 < odds < 1e-6 and s > f and s < 1330e12 and s < 2 * POLE[1] and s < 1e-3 * HBC / l5[1]
    return ok, "%.0f TeV: %.0f times our plane's 10.5, half of its 1,330; %.0f pairs of gluons over 10.5 TeV, so 1 hit \
in %.0e at the most feels it; the bulk's own scale is %.0e or %.0e TeV" % (
        s / 1e12, s / f, n, 1 / odds, HBC / l5[0] / 1e12, HBC / l5[1] / 1e12)


def k18():
    one = 1 / (1.6e4 * 1e10 * YEAR) * math.pi * EARTH / 2
    years = [n / one / YEAR for n in (5.4e7, 2.1e9)]
    turn = []
    for ell, a in zip(ELL, RH):
        b = 1.0 * BL / ell / math.sqrt(2)
        turn.append(3.7 * a * C * b / E0 * (1e5 if mut("K18") else 1))
    ok = near(years[0], 1080, .1) and turn[0] < .5 and turn[1] < 1e-3
    return ok, "54 million to 2.1 billion lines: %.0f to %.0f years of all that the whole Earth would get; the neck's \
lines turn Amaterasu by %.0f or %.2f degrees on its way through" % (
        years[0], years[1], *[math.degrees(x) for x in turn])


def k19():
    push = 9e9 * 1e32 * 1.602e-19 / 3e22 ** 2 * (1e3 if mut("K19") else 1)
    way, allin = E0 * QE / push, push * 3e22 / QE
    ok = near(push, 1.6e-22, .01) and way > 1e23 and allin < E0 / 5
    return ok, "%.1e N needs %.1f Mpc and not a billion km (%.0e times more); all it can ever give from 1 Mpc out is \
%.0e eV" % (push, way / PC / 1e6, way / 1e12, allin)


def k20():
    sigma = 7.84e-36 * (E0 / 1e9) ** (.363 if not mut("K20") else .663)          # cm2 a nucleon (recalled)
    odds = sigma * SLANT / 1.6605e-24
    sky = 1.6 * math.pi / (4 * math.pi)
    return 3e-5 < odds < 3e-4 and near(sky, .4, 1e-9), "a neutrino of this energy hits the air 1 time in %.0f; the \
void fills %.0f in 100 of the sky, so 4 in 10 things from anywhere point back to it" % (1 / odds, 100 * sky)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]


def run(show=True):
    good = 0
    for f in CHECKS:
        ok, words = f()
        good += bool(ok)
        if show:
            print("%-4s %-5s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", words))
    return good


def main():
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__.upper())
            ok = f()[0]
            caught += not ok
            print("%-4s %s" % (f.__name__.upper(), "missed" if ok else "caught"))
        MUT.clear()
        print("%d of %d mutants caught" % (caught, len(CHECKS)))
        return caught != len(CHECKS)
    good = run()
    print("%d of %d checks" % (good, len(CHECKS)))
    return good != len(CHECKS)


if __name__ == "__main__":
    sys.exit(main())
