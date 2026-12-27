#!/usr/bin/env python3
"""check_779.py -- second reader's sums for AMATERASU-779.md (item 779).  Own code, not amaterasu_779.py's.

READ (opened for this check): 2311.14231, 2312.13273, 2403.12322, 2604.21099, 2609.06631, astro-ph/0001233, 2109.13719
(IceCube's own paper), 2610.30968, 1609.04451, 2507.05136, 2405.03528, hep-ph/0106220, hep-ph/0312245, 2503.18321.
READ in the record: the pole's weight, l, the counts of poles (1.5e8 at 679, 15,800 since 734), the neck's lines.
RECALLED: constants; Ahlen's stopping law and dry air's density term; a muon's pair loss 1.4e-6 cm2/g; photons on
nucleons; rough quark and gluon shares; the numbers of a published map of the Galaxy's lines (2012, regular part).
That map is tested here on two things it is known for (D3) before it is used.
ESTIMATE: D6, D7, D10, D15.  Exact: D1, D2, D5, D8.  The rest is computed.

  D1  the hit: joules, middle, a pair of poles          D9  a pole that eats nucleons: the most it can do
  D2  the bend and its sign, from the circle            D10 which limit covers which weight; Parker's sharper bound
  D3  the bend in a published map of the Galaxy         D11 679's count of days, then and since 684
  D4  the electron shines, by another formula           D12 slow gravity in four dimensions, from the tensors
  D5  a pole's gain, and why the printed table is low   D13 the same into the bulk, all five spins; how deep it looks
  D6  what a pole leaves in the air                     D14 one cone: the limits; the parts' waves; a length for all
  D7  how far a pole runs in rock                       D15 the hit beside our plane's scale, quarks put in
  D8  the hardest hit, by scanning; three poles tied    D16 rates: the Earth's catch, luck, the neutrino, the push

  python3 check_779.py --selftest | --mutants
"""
import math
import sys

import numpy as np

MUT = set()
QE, C, HB, MU0, EPS0 = 1.602176634e-19, 299792458.0, 1.054571817e-34, 4e-7 * math.pi, 8.8541878128e-12
HBC, AL, KPC, YR = 1.973269804e-7, 1 / 137.035999, 3.0856775814913673e19, 3.156e7       # eV m, -, m, s
ME, MP, MFE, MPL = 0.51099895e6, 938.27209e6, 52.09e9, 1.220890e28                      # eV
E0, EFE, POLE, ELL = 244e18, 212e18, (57000e12, 454e12), (0.667e-9, 10.607e-6)
UG = C * KPC * 1e-10                                    # eV that one unit of charge gets from 1 microgauss over 1 kpc
NA, SLANT, EARTH = 6.02214e23, 1121.0, 2 * 6.371e8 * 5.51             # last: g/cm2 straight through the Earth


def m(k):
    return k in MUT


def near(a, b, t):
    return abs(a / b - 1) < t


def d1():
    s = lambda e, w: math.sqrt(w * w + MP * MP + 2 * e * MP)                             # noqa: E731
    p, fe = s(E0, MP), s(EFE / 56, MP)
    pair = (2 * POLE[1]) ** 2 / (2 * MP) * (4 if m("D1") else 1)
    ok = near(p, 677e12, .005) and near(fe, 84.3e12, .005) and near(pair, 4.39e20, .005)
    return ok, "%.1f J; %.0f and %.0f TeV in the middle; a pair of 454 TeV poles asks for %.2e eV, %.1f Amaterasus" % (
        E0 * QE, p / 1e12, fe / 1e12, pair, pair / E0)


def d2():
    out = []
    for z, e in ((-1, E0), (1, E0), (26, EFE)):
        r = e / (abs(z) * 3 * UG)                       # kpc
        out.append(math.copysign(math.degrees(math.asin(1 / r)), z))
    r = [E0 / (3 * UG), EFE / 26 / (3 * UG), E0 / UG, EFE / 26 / UG]                     # 1 nG: Mpc for kpc
    cell = math.degrees(1 / r[3]) * math.sqrt(2 / 3 * 10) * (2 if m("D2") else 1)
    ok = near(out[1], .651, .01) and out[0] == -out[1] and near(out[2], 19.9, .03) and 15 < cell < 18
    return ok, "1 kpc: electron %+.2f, proton %+.2f, iron %+.1f degrees; radii %.0f and %.1f kpc, %.0f and %.1f Mpc in \
1 nG; iron over 10 Mpc of the void %.0f in heading, its source stands off by %.0f" % (
        *out, *r, cell, cell / math.sqrt(3))


ARM, EDGE = (.1, 3., -.9, -.8, -2., -4.2, 0., 2.7), (5.1, 6.3, 7.1, 8.3, 9.8, 11.4, 12.7, 15.5)
PS, PC, PT = math.sin(math.radians(11.5)), math.cos(math.radians(11.5)), math.tan(math.radians(78.5))
XT = math.tan(math.radians(49))


def step(x, h, w):
    return 1 / (1 + math.exp(max(-700., min(700., -2 * (abs(x) - h) / w))))


def lines(p):
    """microgauss at p (kpc, the Sun at -8.5, 0, 0): disk, ring, halo and the X-shaped part"""
    x, y, z = p
    r = math.hypot(x, y)
    out = np.zeros(3)
    if math.sqrt(r * r + z * z) < 1 or r > 20:
        return out
    cp, sp, ph, lf = x / r, y / r, math.atan2(y, x), step(z, .40, .27)
    if 3 < r < 5:
        out += [-.1 * (1 - lf) * sp, .1 * (1 - lf) * cp, 0]
    elif r >= 5:
        for turn in (-1, 1, 3):
            rn = r * math.exp(-(ph + turn * math.pi) / PT)
            if rn <= EDGE[7]:
                break
        b = next((ARM[i] for i in range(8) if rn < EDGE[i]), 0) * 5 / r * (1 - lf)
        out += [b * (PS * cp - PC * sp), b * (PS * sp + PC * cp), 0]
    h = math.exp(-abs(z) / 5.3) * lf * (1.4 * (1 - step(r, 9.22, .2)) if z >= 0 else -1.1 * (1 - step(r, 16.7, .2)))
    out += [-h * sp, h * cp, 0]
    rc = 4.8 + abs(z) / XT
    if r < rc:
        rp = r * 4.8 / rc
        th, b = math.atan2(abs(z), r - rp), 4.6 * math.exp(-rp / 2.9) * (rp / r) ** 2
    else:
        rp = r - abs(z) / XT
        th, b = math.radians(49), 4.6 * math.exp(-rp / 2.9) * rp / r
    c = math.cos(th) * (1 if z >= 0 else -1)
    return out + [b * c * cp, b * c * sp, b * math.sin(th)]


def back(l, b, e, z=0, g=0, h=.05):
    """traced back from the Earth to 20 kpc from the middle: degrees turned, longitude, latitude, energy out there"""
    l, b = math.radians(l), math.radians(b)
    n = np.array([math.cos(b) * math.cos(l), math.cos(b) * math.sin(l), math.sin(b)])
    x, p = np.array([-8.5, 0, 0]), -n * e

    def f(x, p):
        u, w = p / np.linalg.norm(p), lines(x)
        return -u, (-g * UG / (2 * AL) * w if g else -z * UG * np.cross(u, w))
    s = 0.
    while np.linalg.norm(x) < 20 and s < 200:
        a = f(x, p)
        q = f(x + h / 2 * a[0], p + h / 2 * a[1])
        x, p, s = x + h * q[0], p + h * q[1], s + h
    e1 = np.linalg.norm(p)
    w = -p / e1
    return (math.degrees(math.acos(max(-1, min(1, w @ n)))), math.degrees(math.atan2(w[1], w[0])) % 360,
            math.degrees(math.asin(w[2])), e1)


def apart(a, b):
    a, b = [np.radians(v) for v in (a, b)]
    return math.degrees(math.acos(math.sin(a[1]) * math.sin(b[1]) + math.cos(a[1]) * math.cos(b[1]) *
                                  math.cos(a[0] - b[0])))


def d3():
    rng = np.random.default_rng(1)
    known = np.mean([back(rng.uniform(0, 360), math.degrees(math.asin(rng.uniform(-1, 1))), 60e18, 1, h=.1)[0]
                     for _ in range(60)])
    way, k = (36.2, 30.9), (5 if m("D3") else 1)
    p, fe, heavy = back(*way, E0, 1), back(*way, EFE, 26 * k), back(*way, E0, 26 * k)
    a, b = back(*way, E0, g=1), back(*way, E0, g=-1)
    off = apart(heavy[1:3], (95.7, 11.7))               # the galaxy READ says is close to it, 2311.14231 p. 9
    ok = 4.2 < known < 6.2 and off < 15 and 40 < fe[0] < 70 and 45 < b[0] < 60 and 75 < a[0] < 90 and p[0] < 3
    return ok, "tests: a proton of 60 EeV turns %.1f degrees on average (recalled 5.2), iron at 244 lands %.0f degrees \
from the galaxy the discoverers name.  From this event's place: proton %.1f, iron %.0f, a north %.0f, a south %.0f \
degrees; the poles had %.0e and %.0e eV outside" % (known, off, p[0], fe[0], a[0], b[0], a[3], b[3])


def d4():
    rt = 6.6524587e-29                                  # Thomson's cross-section, m2; pull on the lines' own energy
    def rate(mass, e, b):                               # noqa: E306   eV per metre
        return 2 * rt * (ME / mass) ** 2 * b * b / (2 * MU0) * (e / mass) ** (2 if not m("D4") else 1) / QE
    pc = KPC / 1e3
    half = E0 / rate(ME, E0, 3e-10) / pc                # E falls as 1/(1 + s/half): half is left there, not none
    left = E0 / (1 + 1e3 / half)
    ratio = rate(ME, E0, 3e-10) / rate(MP, E0, 3e-10)
    ok = near(half, 1.17e-3, .02) and near(left, 2.85e14, .03) and near(ratio, (MP / ME) ** 4, 1e-9)
    return ok, "half is gone after %.2e pc, nine tenths after %.3f pc; after 1 kpc %.1e eV are left whatever it began \
with; %.4g times a proton" % (half, 9 * half, left, ratio)


def d5():
    g_si, one = 2 * math.pi * HB / QE, 1e-10
    kpc = g_si * 3 * one * KPC / MU0 / QE * (2 if m("D5") else 1)
    gauss = 4.80320e-10 / (2 * AL) * 1e-4 * 1e-4 * 3.0857e24 / 1.60218e-12               # the paper's own g and units
    jets, sheets = [g_si * b * one * d * 1e3 * KPC / MU0 / QE for b, d in ((100, 1e-4), (1, 30))]
    low = [jets / math.sqrt(4 * math.pi), sheets / math.sqrt(4 * math.pi)]
    ok = near(kpc, 1.90e20, .01) and near(gauss, jets, .01) and near(low[0], 1.75e20, .05) and near(low[1], 5.2e23, .05)
    return ok, "1 kpc of 3 uG: %.2e eV.  The paper's own g gives %.1e and %.1e, it prints 1.7e20 and 5e23: too low by \
%.1f and %.1f.  Over the root of 4 pi: %.2e and %.1e, so two sets of units were mixed" % (
        kpc, jets, sheets, jets / 1.7e20, sheets / 5e23, *low)


def loss(g, rock=False):
    """GeV per g/cm2 of a one-step pole: hits on electrons (Ahlen), pairs, photons on nuclei (low, high)"""
    z2 = (1 / (2 * AL)) ** 2
    dens = max(0, 2 * math.log(g) - 10.596)             # dry air
    hits = .307075e-3 * .499 * z2 * (math.log(2 * ME * g * g / 85.7) + .203 - .5 - dens / 2 - .248)
    pairs = z2 * 1.4e-6 * .105658 * g * (1.5 if rock else 1)
    def nuc(cut):                                       # noqa: E306
        w2 = 2 * .938 * g * cut
        return NA * .8 * 67.7e-30 * w2 ** .0808 * 2 * AL / math.pi * z2 * g * cut
    if m("D6") or m("D7"):
        hits, pairs = hits * 100, pairs * 100
    return hits, pairs, nuc(.3), nuc(.77)


def d6():
    out = []
    for w in POLE:
        h, p, a, b = loss(E0 / w)
        out.append([(h + p + x) * 1e9 * SLANT for x in (a, b)])
    less = [[E0 / x for x in y] for y in out]
    lhaaso = E0 / (160e12 * E0 / POLE[1] / 1e5)
    ok = 1.5e5 < less[1][1] < less[1][0] < 4e5 and 1e13 < out[0][0] < 4e13 and 2e5 < lhaaso < 4e5
    return ok, "454 TeV: %.1e to %.1e eV in air, %.1e to %.1e times too little (by LHAASO's own scale %.0e); 57,000 \
TeV: %.0e, %.0e times too little" % (*out[1], less[1][1], less[1][0], lhaaso, out[0][0], less[0][0])


def ways():
    r = []
    for w in POLE:
        gs = np.exp(np.linspace(math.log(3), math.log(E0 / w), 4000))
        f = np.array([w / 1e9 / (sum(loss(g, True)[:2]) + sum(loss(g)[2:]) / 2) for g in gs])
        r.append(float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(gs))))
    return r


def d7():
    r = ways()
    ok = .08 < r[1] / EARTH < .4 and 1 < r[0] / EARTH < 3
    return ok, "through %.1e or %.1e g/cm2 of rock: %.2f (454 TeV) or %.1f (57,000) times straight through the Earth; \
IceCube and 2507.05136 give 1e11 GeV for one Earth at a slow pace, so %.1f" % (
        r[1], r[0], r[1] / EARTH, r[0] / EARTH, E0 / 1e20)


def hardest(w):
    """share of the energy given to a proton at rest, the most over all angles in the middle frame"""
    s = w * w + MP * MP + 2 * E0 * MP
    p0 = math.sqrt(E0 * E0 - w * w)
    ps, g = MP * p0 / math.sqrt(s), (E0 + MP) / math.sqrt(s)
    c = np.linspace(-1, 1, 2001)
    return float(np.max(g * (math.hypot(ps, MP) - (p0 / (E0 + MP)) * ps * c) - MP)) / E0


def d8():
    f = [hardest(w * (.3 if m("D8") else 1)) for w in POLE]
    three = [hardest(3 * w) for w in POLE]
    barn = 1 / f[0] / (NA * SLANT) / 1e-24
    rule = [(3 * w / 1e9) ** 2 / (2 * E0 / 1e9 * .938) for w in POLE]
    ok = near(f[1], .69, .01) and near(1 / f[0], 7097, .01) and near(three[1], .197, .02) and rule[1] > 4
    return ok, "at most %.2f and 1 in %.0f of its energy a hit; %.0f barn for the heavy one; three tied: %.2f and 1 \
in %.0f, and their M^2 is %.1f or %.0e times 2 E m, where the paper asks for under 1" % (
        f[1], 1 / f[0], barn, three[1], 1 / three[0], rule[1], rule[0])


def d9():
    out = []
    for w in POLE:
        s = w * w + 2 * E0 * MP
        quark = MP * E0 / math.sqrt(s) / 3              # its momentum in the middle frame, eV
        out.append(3 * NA * SLANT * math.pi * (HBC * 100 / quark) ** 2 * (1e12 if m("D9") else 1))
    return max(out) < 1e-5, "a pole that eats nucleons can't do so more often than one wave allows: a chance of %.0e \
(454 TeV) or %.0e in our air" % (out[1], out[0])


def d10():
    top = 1 / math.sqrt(1 - .995 ** 2)                  # READ: IceCube looked at 0.750 to 0.995 of light's speed
    g = [E0 / w for w in POLE]
    x = math.log10(g[1]) - 5
    lh = 2.557e-16 * (2.24e-18 / 2.557e-16) ** x
    ice = [2e-19 / min(1, r / EARTH) for r in ways()]   # only what comes up through the Earth was kept
    one = 1 / (1.6e4 * 1e10 * YR)
    sharp = [1e-16 * w / 1e26 * (1e9 if m("D10") else 1) for w in POLE]                  # READ, 1609.04451 p. 4
    ok = near(top, 10, .02) and near(lh, 8.05e-18, .02) and ice[1] > 4e-19 and one > 1e3 * max(sharp)
    return ok, "IceCube looked up to %.0f resting masses, ours have %.0e and %.0e; LHAASO at the first %.0e; IceCube \
stretched: %.0e (454 TeV) and %.0e; one Amaterasu %.1e; Parker's sharper bound %.0e or %.0e" % (
        top, g[1], g[0], lh, ice[1], ice[0], one, sharp[1], sharp[0])


def d11():
    caught = lambda f: f / 2 * (2 * math.pi * 6.371e8) ** 2        # noqa: E731   of one kind, a second
    old = [1.5e8 / caught(f) / YR * 12 for f in (1e-18, 2e-19)]
    new = [(15800 if not m("D11") else 1.5e8) / caught(f) / 3600 for f in (1e-18, 2e-19)]
    ok = near(old[0], 7.1, .02) and near(old[1], 35.5, .02) and new[1] < 4
    return ok, "150 million: %.1f and %.0f months; 15,800, a body's since 684: %.1f and %.1f hours" % (*old, *new)


def tensors(massive, x, y):
    """what a massless scalar's push gives a wave of share x, mass share y, in both metrics, over delta^2 p^4"""
    u, s = 1 - x, x * x * (1 - y * y)
    a, b, c, d = -2., -2 * u * u, s - 2 * u, s - 4 * u
    full = 2 * a * b + 2 * c * c - 4 * s * d + 4 * s * s
    return full - (2 * c - 4 * s) ** 2 * (1 / 3 if massive else 1 / 2)


def d12():
    x = (np.arange(20000) + .5) / 20000
    got = float(np.mean(x * tensors(False, x, 0.))) / 2 * (3 if m("D12") else 1)         # power = G p^4 d^2 times this
    p, el = .1 * 3e20, 10 * KPC / HBC
    bound = MPL / math.sqrt(3 * got * p ** 3 * el)      # 1/p^3 grows by 3 got G d^2 a second
    ok = near(got, 1 / 3, 1e-3) and near(bound, 2e-15, .1)
    return ok, "the loss is G p^4 d^2 times %.4f (theirs 1/3); 10 kpc gives %.1e" % (got, bound)


def d13():
    n = 400
    x, y = np.meshgrid((np.arange(n) + .5) / n, (np.arange(n) + .5) / n)
    mine = float(np.mean(x * x * tensors(True, x, y))) / 8                               # in units of theta^4 = (2 d)^2
    page = 4 / 3 * float(np.mean(x * x * (1 - x) ** 2 * (1 - y * y) ** 2))
    if m("D13"):
        mine *= 100
    out, deep = [], []
    for p, e in ((.1 * E0, 0), (.1 * EFE / 56, 0)):
        for ell in ELL:
            rate = mine * 4 * 2 ** .5 * ell / math.pi / HBC * p ** 4 / MPL ** 2           # per eV^-1, times d^2.5
            d = (1 / (4 * rate * 1e4 * KPC / HBC)) ** .4
            out.append(d)
            deep.append(HBC / (math.sqrt(2 * d) * p / 2))
    ok = 1.5 < mine / page < 3.5 and near(out[1], 6.9e-22, .2) and max(deep) < 2e-15
    return ok, "all five spins give %.2f times the page's loss, so the bounds are %.0e, %.0e (proton), %.0e, %.0e \
(iron); they look %.0e to %.0e m deep into the bulk" % (mine / page, *out, min(deep), max(deep))


def d14():
    cone = [(w / e) ** 2 / 2 for w, e in ((MP, E0), (MFE, EFE))]
    l5 = [(HB * 6.6743e-11 / C ** 3 * x) ** (1 / 3) for x in ELL]
    whole = [2 * math.pi * HBC / E0 / x for x in l5]
    part = [2 * math.pi * HBC / (.1 * EFE / 56) / x for x in l5]
    bend = [(.1 * EFE / 56 * x / HBC) ** 2 for x in l5]
    # p -> p + light along the way.  With a frame at rest there is energy to spare, once the bend beats the mass.
    k, w = 1e-3, 1e-7 * (1 if not m("D14") else 0)      # share taken by the light; (m/p)^2
    frame = (1 + w + .01) ** .5 - ((1 - k) ** 2 + w + .01 * (1 - k) ** 4) ** .5 - k
    # a length alike for everyone: E = e/(1 + a e), p likewise, and e, p' add as in Einstein's law: none to spare, ever
    alike = (1 + w) ** .5 - ((1 - k) ** 2 + w) ** .5 - k
    ok = near(cone[0], 7.4e-24, .01) and near(cone[1], 3e-20, .02) and frame > 0 and alike < 0
    return ok, "matter isn't faster by over %.1e (proton), %.1e (iron); the whole's wave is %.2f or 1/%.0f of the \
smallest length, a part's %.0f or %.0f times it; a grid at rest would bend by %.0e or %.0e, %.0e times 2e-17; a length \
alike for everyone lets nothing shine (%.0e to spare, with a grid %.0e)" % (
        *cone, whole[0], 1 / whole[1], *part, *bend, bend[0] / 2e-17, alike, frame)


def d15():
    s, f = math.sqrt(2 * E0 * MP), 10.5e12
    lx = np.linspace(2 * math.log(f / s), 0, 700)[:-1]
    x = np.exp(lx)
    h = lx[1] - lx[0]
    glue, quark = 1.065 * x ** -.4 * (1 - x) ** 6, 1.34 * x ** -.25 * (1 - x) ** 4        # each holds half

    def pairs(q):
        i, j = np.meshgrid(lx, lx)
        return float(np.sum(np.outer(q, q)[i + j > lx[0]])) * h * h
    size = math.pi * (HBC / f) ** 2 * 1e4 * (1e5 if m("D15") else 1)
    odds = [8e-26 / (pairs(q) * size) for q in (glue, glue + quark)]
    return 1e7 < odds[1] < odds[0] < 1e8, "1 hit in %.0e by gluons alone, 1 in %.0e with the quarks" % tuple(odds)


def d16():
    one = 1 / (1.6e4 * 1e10 * YR) * math.pi * 4 * math.pi * 6.371e8 ** 2
    yrs = [n / (one / 2) / YR for n in (5.4e7, 2.1e9)]
    nu = 1 / (7.84e-36 * (E0 / 1e9) ** .363 * NA * SLANT)
    push = 8.98755e9 * 1e32 * QE / 3e22 ** 2 * (1e4 if m("D16") else 1)
    far = E0 * QE / push / 1e12
    ok = near(1 / one, 315, .02) and near(yrs[0], 1080, .02) and near(nu, 13900, .02) and near(far, 2.4e11, .03)
    return ok, "one every %.0f s; %.0f to %.0f years for the neck; luck %.0f in 100; a neutrino 1 in %.0f; push: \
%.1e times as far" % (1 / one, *yrs, 100 * 1.6 / (1.6 + 12.2), nu, far)


CHECKS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16]


def main():
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__.upper())
            ok = f()[0]
            missed += ok
            print("%-4s %s" % (f.__name__.upper(), "missed" if ok else "caught"))
        print("%d of %d mutants caught" % (len(CHECKS) - missed, len(CHECKS)))
        return missed > 0
    bad = 0
    for f in CHECKS:
        ok, words = f()
        bad += not ok
        print("%-4s %-5s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", words))
    print("%d of %d checks" % (len(CHECKS) - bad, len(CHECKS)))
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
