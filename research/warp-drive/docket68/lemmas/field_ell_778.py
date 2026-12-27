#!/usr/bin/env python3
"""field_ell_778.py -- the strongest field our plane can bear, and l: what is measured, and what would settle it (778).

The tie under test: light's law has all of the plane's push s behind it, s = B*^2/mu0 = 3 c^4/(4 pi G l^2).
M is the law's scale, the fourth root of s, in TeV. phi is the part of the push that answers (phi = 1: all of it).
"Wall": the record's own plane, made by one field that turns (659), light's strength eps(u) following it (675, 676).
"Born": the root with E^2 - B^2 only. "Born-Infeld": the same root with the (E.B)^2 term as well.
Four-photon numbers z1, z2: L4 = z1 (F_mn F^mn)^2 + z2 F_mn F^nr F_rl F^lm, in TeV^-4 (the experiments' own).

READ (sources in FIELD-ELL-778.tsv): z limits and reaches, HUST's beta_3, the Y numbers, masses, stars, PVLAS.
READ from the record: l's window, the wall's shape, Y today (675), the pole's 1.23605 and 454 TeV (677).
Recalled: the photon flux of a proton (Budnev and others), its form factors, the T T form of a graviton's exchange.
Assumed: 0.9 of the protons survive (CMS's own size, as recalled); light's law holds up to the energies used.

  F1  the tie's numbers at both ends of the window
  F2  for any eps(u) the wall's law lies at or under the root: so B* l <= 6.026e18 T m, equal only for eps ~ the wall
  F3  the wall gives Born's law and not Born and Infeld's: z1 = 1/(32 s), z2 = 0; one swing of light slowed, one not
  F4  the experiments' limits turned into M and l, by the square form of the rate; the published 0.71 TeV^2 comes back
  F5  own sum over the protons' light: the cross-section that CMS and TOTEM's limit stands for, against their 0.61 fb
  F6  the reach of the next machines, and how many events at the window's top; cut at the heavy field's own mass
  F7  the rate of light on light at the top; where it passes the known particles' share
  F8  one laboratory's magnet: PVLAS, and how far short
  F9  the pole's weight: a second reading of the same number, no l in it; 677's weight at 684's push
  F10 light's heavy waves: k = 1/2 for matter in the middle, 0 for matter spread as light is; limits and reaches in l
  F11 gravity's side: beta_3 into l, what sharper means, a cold resonator (estimate), stars, old black holes
  F12 two sightings: phi, and G; two limits can never clash; what a sighting under 10.5 TeV would mean
  F13 tried for a second relation: light's own bulk law fails where gravity's does; 1/137 run up to M
  F14 if the other forces or all matter share the push: gluons, and T T

  python3 field_ell_778.py --selftest | --mutants | --tsv
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import exp1

MUT = {}
G, C, HB, MU0 = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.25663706212e-6
EV, LP = 1.602176634e-19, 1.616255e-35
TOP, FOOT = 10.607e-6, 0.667e-9                                  # m (the record: 624, 620)
TEV = 1e12 * EV                                                  # J
FB = 0.3893794e6                                                 # 1 TeV^-2 in fb
A0, A1, A2 = 194.0, 161.7, 44.47                                 # TeV^8, READ: CMS-TOTEM's ellipse, in 2604.07300 eq. 4
MW = 0.0804                                                      # TeV


def push(l):
    return 3 * C ** 4 / (4 * math.pi * G * l * l) * (2 if MUT.get("F1") else 1)      # J/m^3


def scale(s):
    return (s * (HB * C) ** 3) ** 0.25 / TEV                      # TeV, s in J/m^3


def ell(m):
    """l from the law's scale in TeV, phi = 1"""
    return TOP * (scale(push(TOP)) / m) ** 2


def f1():
    bl = math.sqrt(MU0 * push(1.0))
    m = [scale(push(x)) for x in (TOP, FOOT)]
    b = [bl / x for x in (TOP, FOOT)]
    ok = abs(bl / 6.026e18 - 1) < 2e-4 and abs(m[0] - 10.53) < 0.01 and abs(m[1] / 1328 - 1) < 2e-3
    return ok, "B* l = %.4g T m; M = %.2f and %.0f TeV; B* = %.3g and %.3g T" % (bl, *m, *b)


# ---------------------------------------------------------------- the wall: u' = cos u, 2V = cos^2 u, push 2
def energy(b2, eps):
    """least energy a unit area of the wall in a field, exact for one field: Int sqrt(2V + B^2 eps) du"""
    return 2 * quad(lambda u: math.sqrt(math.cos(u) ** 2 + b2 * eps(u)), 0, math.pi / 2, epsabs=1e-11, limit=400)[0]


def profile(p):
    n = 2 * quad(lambda u: math.cos(u) ** (p - 1), 0, math.pi / 2)[0]    # Int eps dy = 1, dy = du/cos u
    return lambda u: math.cos(u) ** p / n


def answering(p):
    """phi for eps ~ sech^p: 1/phi = push x Int eps^2/(2V) dy"""
    e = profile(p)
    return 1 / (2 * 2 * quad(lambda u: e(u) ** 2 / math.cos(u) ** 3, 0, math.pi / 2)[0])


def f2():
    root = lambda b2: 2 * math.sqrt(1 + b2 / 2)
    worst, same = -9.0, 0.0
    for p in (1.2, 1.5, 2, 3, 4, 6, 10):
        e = profile(p)
        for b2 in (0.01, 0.3, 2, 30, 1e3):
            gap = energy(b2, e) / root(b2) - 1
            if MUT.get("F2"):
                gap = -gap
            worst = max(worst, gap)
            if p == 2:
                same = max(same, abs(gap))
    e = profile(4)                                               # phi against the energy itself, small field
    lead = 8 * (2 + 0.5 * 1e-2 - energy(1e-2, e)) / 1e-4         # = 1/(phi push)
    ph = [answering(p) for p in (1.5, 2, 3, 4, 6)]
    ok = worst < 1e-9 and same < 1e-9 and abs(lead * 2 * ph[3] - 1) < 5e-3 and abs(ph[1] - 1) < 1e-9 \
        and max(ph) < 1 + 1e-9
    return ok, "never over the root (worst %.0e), equal for cos^2 to %.0e; phi = %s for sech^1.5, 2, 3, 4, 6" % (
        worst, same, ", ".join("%.2f" % x for x in ph))


def f3():
    e, m, b, s, i, j = sp.symbols("e m b s i j", positive=True)
    born = lambda f2, ff: 1 - sp.sqrt(1 + f2 / 2)                 # push 1, f2 = F_mn F^mn, ff = F F-dual
    full = lambda f2, ff: 1 - sp.sqrt(1 + f2 / 2 - ff ** 2 / 16)
    out = []
    for law in (born, full):
        q = sp.expand(sp.series(law(i * s, j * s), s, 0, 3).removeO().coeff(s, 2))
        a, c = q.coeff(i, 2), q.coeff(j, 2)                       # F^4 = (F2)^2/2 + (FF)^2/4
        z2 = 4 * c
        z1 = a - z2 / 2
        speeds = []
        for ex, ey, bx, by in ((0, s * e, b + s * m, 0), (s * e, 0, b, s * m)):      # lines along x, light along z
            f2, ff = 2 * (bx ** 2 + by ** 2 - ex ** 2 - ey ** 2), -4 * (ex * bx + ey * by)
            q2 = sp.expand(sp.simplify(sp.diff(law(f2, ff), s, 2).subs(s, 0) / 2))
            speeds.append(sp.simplify(-q2.coeff(m, 2) / q2.coeff(e, 2)))             # v^2
        out.append((z1, z2, speeds))
    slow = 1 / (1 + b ** 2)
    want = ((sp.Rational(1, 32), 0, [slow, slow if MUT.get("F3") else 1]), (-sp.Rational(1, 32), sp.Rational(1, 8),
            [slow] * 2))
    ok = all(sp.simplify(o[0] - w[0]) == 0 and sp.simplify(o[1] - w[1]) == 0
             and all(sp.simplify(x - y) == 0 for x, y in zip(o[2], w[2])) for o, w in zip(out, want))
    return ok, "the wall: z1, z2 = %s, %s over s, speeds^2 %s; Born-Infeld: %s, %s, speeds^2 %s" % (
        out[0][0], out[0][1], out[0][2], out[1][0], out[1][1], out[1][2])


BI, BORN = (-1 / 32, 1 / 8), (1 / 32, 0.0)


def rate(z1, z2):
    return 48 * z1 * z1 + 40 * z1 * z2 + 11 * z2 * z2


def least(z1lim, law):
    """M in TeV from a one-number limit |z1| < z1lim"""
    s = math.sqrt(rate(*law) / (rate(z1lim, 0) if not MUT.get("F4") else rate(0, z1lim)))
    return s ** 0.25


def cms(law):
    x = math.sqrt(A0 * law[0] ** 2 + A1 * law[0] * law[1] + A2 * law[1] ** 2)        # needs x/s < 1
    return x ** 0.25


def f4():
    a, b = cms(BI), cms(BORN)
    c, d = least(0.073, BI), least(0.073, BORN)
    ok = abs(a * a - 0.71) < 0.005 and abs(c / a - 1) < 0.01 and abs(d / b - 1) < 0.01 and 1.6e-3 < ell(a) < 1.9e-3
    return ok, "today M > %.3f (Born-Infeld, published 0.71^0.5 = 0.843), %.3f (the wall): l < %.2f, %.2f mm, %.0f " \
        "and %.0f" \
        " tops; in push 1 part in %.0f" % (a, b, ell(a) * 1e3, ell(b) * 1e3, ell(a) / TOP, ell(b) / TOP,
            (ell(a) / TOP) ** 2)


# ---------------------------------------------------------------- protons' light
MP, MUP2, QMAX = 0.9382721, 7.7801, 2.0                           # GeV, magnetic moment^2, GeV^2


def flux(x):
    """photons per unit of xi round a proton that stays whole (Budnev and others, recalled)"""
    q0 = MP ** 2 * x * x / (1 - x)

    def f(lq):
        q = math.exp(lq)
        ge = (1 + q / 0.71) ** -4
        gm = MUP2 * ge
        fe = (4 * MP ** 2 * ge + q * gm) / (4 * MP ** 2 + q)
        return (1 - x) * (1 - q0 / q) * fe + x * x / 2 * gm
    a = 1 / 137.036 / math.pi / x
    return (2 if MUT.get("F5") else 1) * a * quad(f, math.log(q0), math.log(QMAX), limit=200)[0]


def exclusive(root, xa, xb, eta, pt, q, mlow=0.0, mhigh=1e9, n=70):
    """fb: Int f f sigma, the pure four-photon term, root in TeV, cuts on the photons; q the square form in TeV^-8"""
    pa, wa = np.polynomial.legendre.leggauss(n)
    la = [math.log(v) for v in xa]
    lb = [math.log(v) for v in xb]
    x1 = np.exp((la[1] - la[0]) / 2 * pa + (la[1] + la[0]) / 2)
    x2 = np.exp((lb[1] - lb[0]) / 2 * pa + (lb[1] + lb[0]) / 2)
    f1_, f2_ = [np.array([flux(v) for v in z]) for z in (x1, x2)]
    c = np.linspace(-1 + 1e-9, 1 - 1e-9, 801)
    tot = 0.0
    for i in range(n):
        for j in range(n):
            s = x1[i] * x2[j] * root ** 2
            m = math.sqrt(s)
            if not mlow < m < mhigh:
                continue
            y = 0.5 * math.log(x1[i] / x2[j])
            h = np.arctanh(c)
            keep = (np.abs(h + y) < eta) & (np.abs(-h + y) < eta) & (m / 2 * np.sqrt(1 - c * c) > pt)
            sig = s ** 3 * q / (256 * math.pi) * np.trapezoid(np.where(keep, (3 + c * c) ** 2, 0.0), c)
            tot += wa[i] * wa[j] * x1[i] * x2[j] * f1_[i] * f2_[j] * sig
    return tot * (la[1] - la[0]) / 2 * (lb[1] - lb[0]) / 2 * FB


def f5():
    s = 0.9 * exclusive(13.0, (0.035, 0.15), (0.035, 0.18), 2.5, 0.1, rate(0.073, 0), 0.35)
    m = 3.0
    whole = 22.4 * m ** 6 * rate(*BI) / (256 * math.pi)           # against 7 m^6/(1280 pi) of the literature
    ok = 0.45 < s / 0.61 < 1.6 and abs(whole / (7 * m ** 6 / (1280 * math.pi)) - 1) < 1e-9
    return ok, "own sum %.2f fb at z1 = 0.073 TeV^-4, against the 0.61 fb they print" % s


def f6():
    lhc = [least(1.43e-3, x) for x in (BI, BORN)]
    fcc = [least(2.71e-6, x) for x in (BI, BORN)]
    five = [least(4.85e-6, x) for x in (BI, BORN)]
    top = scale(push(TOP))
    box = (85.0, (0.04, 0.2), (0.04, 0.2), 5.0, 0.2)
    unit = 0.9 * 30e3 * exclusive(*box, 1.0, 6.0)                 # events for a square form of 1 TeV^-8
    n = [unit * rate(*x) / top ** 8 for x in (BI, BORN)]
    ref = unit * rate(2.71e-6, 0)
    heavy = top / 2 ** 0.25                                       # the heavy field's mass at strength one (659)
    low = 0.9 * 30e3 * exclusive(*box, 1.0, 3.4, heavy if not MUT.get("F6") else 1e9)
    cut = [x * (low / unit) ** 0.125 for x in fcc]                # same count needed, only pairs of light under it
    ok = abs(lhc[0] - 2.24) < 0.02 and abs(fcc[0] - 10.74) < 0.02 and abs(fcc[1] - 10.36) < 0.02 and 2 < ref < 9 \
        and ell(five[0]) > TOP and abs(heavy - 8.86) < 0.02 and max(cut) < 9.5
    return ok, "HL-LHC M %.2f / %.2f TeV, l %.0f / %.0f um; FCC-hh %.2f / %.2f TeV, l %.1f / %.1f um; 5 sigma only " \
        "to " \
        "l > %.1f / %.1f um; %.1f / %.1f events at the top (%.1f at their limit); light under %.1f TeV alone: " \
        "%.1f / %.1f TeV, l %.0f / %.0f um" % (
            *lhc, *[ell(x) * 1e6 for x in lhc], *fcc, *[ell(x) * 1e6 for x in fcc], *[ell(x) * 1e6 for x in five], *n,
            ref, heavy, *cut, *[ell(x) * 1e6 for x in cut])


def f7():
    top = scale(push(TOP))
    s = lambda m, law: 22.4 * m ** 6 * rate(*law) / top ** 8 / (256 * math.pi) * FB
    r = [s(m, BI) for m in (1, 3, 10)] + [s(10, BORN)]
    foot = 22.4 * 10 ** 6 * rate(*BI) / scale(push(FOOT)) ** 8 / (256 * math.pi) * FB
    # READ: at 85 TeV the pure term for z1 = 1e-5 passes the known share near 6 TeV; the ratio goes as m^8
    cross = 6.0 * (rate(1e-5, 0) * top ** 8 / rate(*BORN)) ** ((1 if MUT.get("F7") else 0.125))
    # estimate: the known share at 10 TeV, falling as 1/m^2
    known = s(cross, BORN) * (cross / 10) ** 2
    need = [3 * math.sqrt(known / lum) for lum in (1e3, 1e4)]      # fb for 3 sigma in 1 and 10 per ab of light on light
    far = [ell(top * (r[3] / x) ** 0.125) * 1e6 for x in need]
    ok = abs(r[0] / 4.5e-6 - 1) < 0.03 and abs(r[2] / r[0] - 1e6) < 1 and 7.5 < cross < 9.5 and 3 < far[0] < 6
    return ok, "at the top %.1e, %.1e, %.1f fb at 1, 3, 10 TeV (the wall %.1f at 10); at the foot %.0e fb at 10; " \
        "it passes" \
        " the known particles' light only over some %.0f TeV; light on light at 10 TeV, 1 and 10 /ab: l %.1f, %.1f " \
        "um" % (
            *r, foot, cross, *far)


def f8():
    b = 2.5
    n = b * b / (2 * MU0 * push(TOP))                             # n - 1 of the slowed swing
    dn = (12 + 2 * 17) * 1e-23
    s = b * b / (2 * MU0 * dn)
    qed = 2.5e-23
    lead = math.sqrt(0.006 * (100 if MUT.get("F8") else 1))       # b where the known charges' fixed share is passed
    ok = abs(n / 9.7e-48 - 1) < 0.01 and 3.5e-6 < scale(s) < 4.5e-6 and abs(lead - 0.077) < 0.002 \
        and 1e24 < qed / n < 1e25
    star = 1e22 / (2 * MU0 * push(TOP))                           # a magnetar, 1e11 T
    muon = 0.10566e-3 * ((1 / (137.036 * math.pi)) ** 2 / 1e-10) ** 0.25              # TeV: (a/pi)^2 (m/M)^4 = 1e-10
    ok = ok and 1e-26 < star < 2e-26 and 1e-3 < muon < 3e-3
    return ok, "2.5 T slows light by %.1e at the top; PVLAS sees 1.7e-22, %.0e too coarse; it gives M > %.1f MeV, " \
        "l < %.0e m; a magnetar %.1e; the muon's magnet M > %.1f GeV, l < %.0f m (estimate);" \
        " known charges do %.0e times more in a weak magnet, and less only over b = %.2f, %.1e T" % (
            n, 1.7e-22 / n, scale(s) * 1e6, ell(scale(s)), star, muon * 1e3, ell(muon), qed / n, lead,
            lead * math.sqrt(MU0 * push(TOP)))


THIN = math.gamma(0.25) ** 2 / (6 * math.sqrt(math.pi))


def f9():
    pure = THIN * (math.pi * 137.036) ** 0.75 / math.sqrt(4 * math.pi)               # weight over M: only 1/137 in it
    top = scale(push(TOP))
    was = scale(push(6.124e-6) / 2)                               # 677 used 671's push, 3 c^4/(8 pi G l^2), at 6.124 um
    old = pure * was
    now = 454 * top / was * (1.2 if MUT.get("F9") else 1)
    seen = 3.6 / pure
    ok = abs(old - 384) < 2 and abs(pure - 32.95) < 0.05 and abs(now - 410) < 2
    return ok, "a thin plane's pole weighs %.1f M at every l; 677's 384 TeV comes back (%.0f) with 671's push; " \
        "with 684's it is" \
        " %.0f, and 454 becomes %.0f TeV; none under 3.6 TeV: M > %.2f TeV, l < %.0f cm" % (
            pure, old, pure * top, now, seen, ell(seen) * 100)


def waves(c):
    """k: light's heavy waves between charges spread as sech^(2c), c their bulk mass over the heavy field's (675, 702).
    One charge's field: eps a' = Int_0^y (eps - rho); k = Int (eps a')^2/eps dy, so it is never under nought"""
    y = np.linspace(0, 12, 24001)
    if c is None:
        inside = np.full_like(y, 0.5)                             # all of it in the middle
    else:
        rho = np.cosh(y) ** (-2.0 * c)
        whole = math.sqrt(math.pi) * math.gamma(c) / math.gamma(c + 0.5)              # Int sech^(2c)
        inside = np.concatenate([[0], np.cumsum((rho[1:] + rho[:-1]) / 2) * (y[1] - y[0])]) / whole
    eps = np.cosh(y) ** -2.0 / 2
    return 2 * np.trapezoid(((np.tanh(y) / 2 - inside)[y < 9]) ** 2 / eps[y < 9], y[y < 9])


def f10():
    k = [waves(x) for x in (None, 1.0, 1.2, 2.0, 0.8)]
    base = 0.5 if not MUT.get("F10") else 0.05
    out = []
    for y in (3.5e-4, 1.2e-4, 0.2e-4, 0.06e-4):                   # today (675), HL-LHC, a 500 GeV e+e-, 100 TeV
        mh = MW * math.sqrt(base / y)
        out.append((mh, ell(mh * 2 ** 0.25) * 1e6))               # strength one: s = 2 mh^4
    spread = MW * math.sqrt(k[2] / 3.5e-4)
    ued = ell(1.9 * 2 ** 0.25) * 1e6                              # 659's 1.9 TeV, matter spread through the plane
    ok = abs(k[0] - 0.5) < 2e-3 and k[1] < 1e-9 and abs(k[3] - 1 / 12) < 1e-4 and abs(out[0][0] - 3.04) < 0.01 \
        and abs(out[0][1] - 90.1) < 1 and abs(out[3][1] - 1.55) < 0.03 and spread < 1
    return ok, "k = %.3f in the middle, %.0e for bulk mass 1 (spread as light is), %.4f at 1.2, %.4f at 2, %.3f at " \
        "0.8;" \
        " mass and l at strength 1: %s; at bulk mass 1.2 only %.2f TeV; 659's 1.9 TeV: l < %.0f um" % (
            *k, "; ".join("%.1f TeV, %.3g um" % x for x in out), spread, ued)


def f11():
    l = lambda b3: math.sqrt(1.5 * b3) * 1e3 * (1.2 if MUT.get("F11") else 1)        # um, b3 in units of (1 mm)^2
    top = l(7.5e-5)
    sharper = [(top / x) ** 2 for x in (8.24, 7.43, 1.0)]
    extra = [2 * x * x / (3 * 25.0 ** 2) * 100 for x in (top, 7.43, 1.0)]
    slab = lambda lam, gap, thick: math.sqrt(1.5 * lam ** 2 * math.exp(-gap / lam) / exp1(gap / thick))
    # the same rule on the 2020 balance: too gloomy by this
    test = slab(38.6, 52.0, 54.0) / l(2.5e-4)
    cold = slab(10.0, 25.0, 50.0)
    star = 2 * math.pi * 230                                      # m: G5 = G l as G5 = G 2 pi R (weakest pion sum)
    hole = [3.0, 10.0]
    rough, both = 11.0 * math.sqrt(1.5), top * math.sqrt(1.96)    # the review's Lambda; a 95 % top, estimate
    ok = abs(top - 10.607) < 0.002 and abs(sharper[1] - 2.04) < 0.01 and 2 < test < 3.5 and 4 < cold < 5.5
    return ok, "top %.3f um (95 %% some %.1f; the 2026 review's rougher reading %.1f); " \
        "sharper by %.2f, %.2f, %.0f for 8.24, 7.43, 1 um; gravity more by %.0f, %.1f, %.2f %% " \
        "at 25 um; a" \
        " cold resonator %.1f um by a slab rule that is %.1f times too gloomy on 2020: some %.0f to %.0f; stars " \
        "%.0f m; old" \
        " holes %.0f (worst %.0f) um, M > %.0f TeV" % (
            top, both, rough, *sharper, *extra, cold, test, cold / test, cold, star, *hole, scale(push(3e-6)))


def f12():
    top = scale(push(TOP))
    part = lambda m, l: (m / scale(push(l))) ** 4
    hl, clic = least(1.43e-3, BI), 2.8
    p = [part(x, TOP) for x in (hl, clic, 5.0)]
    b, l = math.sqrt(MU0 * push(8e-6)), 8e-6
    g = 3 * MU0 * C ** 4 / (4 * math.pi * b * b * l * l) * (1.1 if MUT.get("F12") else 1)
    err = math.hypot(1 / (2 * math.sqrt(10)), 0.2)                # ten events; gravity's sign at 5 sigma
    ok = abs(g / G - 1) < 1e-12 and max(p) < 0.06 and p[0] < 0.003 and part(top, TOP) == 1
    return ok, "a sighting at M = %.1f, 2.8, 5 TeV leaves phi <= %.2g, %.2g, %.2g; at phi = 1 both sightings give " \
        "G, to some" \
        " %.0f %% at first" % (hl, *p, err * 100)


def f13():
    a = 1 / 125.0                                                 # at 10 TeV, run up from 1/128 (recalled slopes)
    e5 = [HB * C / (LP * LP * l) ** (1 / 3) / TEV for l in (TOP, FOOT)]
    mh = [scale(push(l)) / 2 ** 0.25 for l in (TOP, FOOT)]
    # in heavy masses: light's five-dimensional loops are one
    fail = 24 * math.pi ** 3 / (2 * 4 * math.pi * a)
    r = [x / (fail * y) for x, y in zip(e5, mh)]
    want = TOP * r[0] ** (-6 if not MUT.get("F13") else -1)
    slack = (FOOT / want) ** (1 / 6)
    run = (137.036 * a) ** 0.5
    ok = abs(r[1] / r[0] / (FOOT / TOP) ** (1 / 6) - 1) < 1e-6 and want < 1e-13 and 6 < slack < 11
    return ok, "light's bulk law fails at %.0f heavy masses, %.3g TeV; gravity's at %.3g; %.0f and %.1f times " \
        "apart at the two" \
        " ends; equal at l = %.0e m, out of the window unless a factor %.0f is missing; 1/137 run to M moves B* by " \
        "%.1f %%" % (
            fail, fail * mh[0], e5[0], *r, want, slack, (run - 1) * 100)


def f14():
    rng = np.random.default_rng(778)
    worst = 0.0
    for _ in range(50):
        e, b = rng.normal(size=3), rng.normal(size=3)
        t = np.zeros((4, 4))
        t[0, 0] = (e @ e + b @ b) / 2
        t[0, 1:] = t[1:, 0] = np.cross(e, b)
        t[1:, 1:] = t[0, 0] * np.eye(3) - np.outer(e, e) - np.outer(b, b)
        eta = np.diag([-1.0, 1, 1, 1])
        tt = np.trace(t @ eta @ t @ eta)
        l4 = ((e @ e - b @ b) ** 2 / 4 + (e @ b) ** 2) / 2        # Born-Infeld's fourth order, push 1
        worst = max(worst, abs(l4 - tt / (4 if MUT.get("F14") else 8)))
    tt = 13.4 / (16 * math.pi) ** 0.25                            # 2 pi/Lambda^4 = 1/(8 s)
    g = [1.04, 2.1, 4.5, 13.0]
    ok = worst < 1e-9 and abs(tt - 5.03) < 0.01 and abs(ell(13.0) * 1e6 - 7.0) < 0.1
    return ok, "Born-Infeld's fourth order is T T/(8 s) to %.0e; dijets then M > %.2f TeV, l < %.0f um; gluons " \
        "sharing: %s" % (
        worst, tt, ell(tt) * 1e6, "; ".join("%.3g TeV, %.3g um" % (x, ell(x) * 1e6) for x in g))


CHECKS = [("F%d" % (i + 1), f) for i, f in enumerate((f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14))]


def table():
    """what, value, units, l it gives in um, status, link"""
    a = "https://arxiv.org/abs/"
    um = lambda m: "%.3g" % (ell(m) * 1e6)
    h = lambda m: "%.3g" % (ell(m * 2 ** 0.25) * 1e6)
    r = [("side", "what", "value", "units", "l_um", "stands on", "status", "link")]
    f, g, n = "field", "gravity", "field, next"
    r += [
        (f, "CMS-TOTEM: light on light, tagged protons, 95 %", "z1 0.073, z2 0.15", "TeV^-4", um(cms(BI)) + " " \
        "(Born-Infeld); "
         + um(cms(BORN)) + " (the wall)", "light alone", "READ", a + "2311.02725"),
        (f, "the same as a Born-Infeld scale", "beta > 0.71", "TeV^2", um(0.71 ** 0.5), "light alone", "READ",
            a + "2604.07300"),
        (f, "ATLAS Pb-Pb read as Born-Infeld", "M > 0.1", "TeV", um(0.1), "light alone", "READ", a + "1703.08450"),
        (f, "atoms, electron and muon", "M > 1e-4 (questioned)", "TeV", um(1e-4), "light alone", "READ in",
            a + "1703.08450"),
        (f, "PVLAS: two swings in 2.5 T", "(12 +- 17)e-23", "", um(4.0e-6) + " (the wall; none for Born-Infeld)",
            "light alone",
         "READ", a + "2005.12913"),
        (f, "poles not seen", "over 3.6", "TeV", um(3.6 / 32.95), "a pole made as a point is", "recalled",
            a + "2308.04835"),
        (f, "the muon's magnet, known to 1e-10", "M > 0.0016", "TeV", "4.6e+08", "(a/pi)^2 (m/M)^4", "estimate",
         "own sum"),
        (f, "a magnetar's field, 1e11 T, slows light", "1.5e-26 at the top", "", "none", "nothing sees so little",
         "estimate", "own sum"),
        (f, "gluons to light, ATLAS 36.7 /fb", "M > 1.04", "TeV", um(1.04), "gluons share the push", "READ",
            a + "1802.02416"),
        (f, "light's heavy waves, Y < 3.5e-4", "mass > 3.04", "TeV", h(3.04), "strength 1, matter in the middle",
         "READ in the record", "BORN-675.md, 6"),
        (f, "known particles spread through the plane", "mass > 1.9", "TeV", h(1.9), "strength 1", "READ in the record",
         "HEAVY-659.md, 3; " + a + "2110.00500"),
        (f, "dilepton peaks, 13 and 13.6 TeV", "Z' > 5.5", "TeV", "none", "the wall's heavy waves have no peak", "READ",
         a + "2607.28334"),
        (f, "dijets, T T exchange, CMS 138 /fb", "Lambda_T > 13.4", "TeV", um(13.4 / (16 * math.pi) ** 0.25),
         "all matter answers as light does", "READ", a + "2603.25458"),
        (g, "HUST 2020, power law, 68 %", "beta_3 < 7.5e-5", "", "10.607", "a warped bulk", "READ in the record",
            "624"),
        (g, "review of 2026: nothing newer", "Lambda < 11", "um", "13.5", "the same data, read more roughly", "READ",
         a + "2605.18212"),
        (g, "supernova 1987A, one flat direction", "R < 230 (38 to 540)", "m", "%.1e" % (2 * math.pi * 230 * 1e6),
         "G5 = G l = 2 pi R G", "READ", a + "2510.18975"),
        (g, "old neutron stars, new spin-0 forces", "g < 5e-14", "", "none", "not for gravity's own waves", "READ",
         a + "2506.19906"),
        (g, "old black hole in RZ2109", "l < 3, worst case 10", "um", "3 (10)",
         "that large holes leak fast; still holes are known", "READ", a + "0906.5351"),
        (g, "the foot: the Higgs tie", "0.667 (0.017 to 14)", "nm", "0.000667", "a reading, not a measurement",
         "READ in the record", "620"),
        (n, "HL-LHC, tagged protons, 6 /ab", "z1 1.43e-3", "TeV^-4", um(least(1.43e-3, BI)), "light alone", "READ",
         a + "2612.09099"),
        (n, "CLIC at 3 TeV", "M 2.8", "TeV", um(2.8), "light alone", "READ", a + "2203.17111"),
        (n, "FCC-hh, 85 TeV, 30 /ab", "z1 2.71e-6", "TeV^-4", um(least(2.71e-6, BI)) + "; " + um(least(2.71e-6, BORN)),
         "light alone, law good to 17 TeV", "READ", a + "2612.09099"),
        (n, "gluons to light, 100 TeV, 20 /ab, 3 sigma", "M 13", "TeV", um(13.0), "gluons share the push", "READ",
         a + "1802.02416")]
    for y, w in ((1.2e-4, "HL-LHC"), (0.2e-4, "e+e- at 500 GeV"), (0.06e-4, "100 TeV, 10 /ab")):
        r.append((n, "light's heavy waves, " + w, "Y %.2g" % y, "", h(MW * math.sqrt(0.5 / y)),
                  "strength 1, matter in the middle", "READ", a + "1609.08157"))
    r.append(("gravity, next", "cold microscale resonator, 0.1 K", "alpha 1 at 10 um", "", "2 to 5 (estimate)",
              "it works as proposed", "READ", a + "2406.13020"))
    return r


def main(argv):
    if "--tsv" in argv:
        for row in table():
            print("\t".join(row))
        return 0
    if "--mutants" in argv:
        caught = 0
        for name, f in CHECKS:
            MUT.clear()
            MUT[name] = True
            try:
                bad = not f()[0]
            except Exception:
                bad = True
            caught += bad
            print("%-4s %s" % (name, "caught" if bad else "MISSED"))
        MUT.clear()
        print("%d of %d mutants caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("%-4s %s  %s" % (name, "ok  " if ok else "FAIL", text))
    print("%d of %d checks" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
