#!/usr/bin/env python3
"""halo_854.py -- item 854: may a halo of dark matter be the event horizon of a white hole?  Every fair reading.

Units: SI unless said.  Pairs: smallest; largest l (0.667 nm; 10.607 um).  G5 = G l, l5^3 = G5 hbar/c^3 (641, 702).
exact:    h1, h2 (law), h3, h4 (the fall), h5 (law), h6 (the 3/4), h10 (law), h12 (law)
computed: h7, h8 on two public tables (READ: 1901.05966, sparc_btfr.txt; 2406.09685, table 2); h9, h11, h16, h17, h22
estimate: h13 to h15, h18 to h21
READ:     2409.12261 (S2: under some 1,200 suns, 1 sigma); 1903.09972 (cocoons, table 5); 2605.28953 (leftovers);
          2610.26482 (small holes in a bulk like ours: 3.66e-5 at 1e11 g, 1 um); 2007.03703 (cold magnetic holes)
recalled: masses of the holes in the Galaxy, Andromeda (READ: M33, astro-ph/0107135, abstract); the sky's X-ray light
assumed:  0.4 GeV/cm^3 of dark matter near the Sun; a halo of 1e12 suns, 250 kpc wide; Einstein's law; thin planes
Closed here: how shares are found or read; coupled sides.  No Cauchy horizon: h5's face is a warm one, from outside.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), no argument: both.
"""
import math
import os
import sys
import time

G, C, HB, KB, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
SUN, PC, YR, LY = 1.98841e30, 3.0856775814913673e16, 3.15576e7, 9.4607304725808e15
GEV = 1e9 * EV / C**2                                                                  # kg
AGE = 13.8e9 * YR
ELL = (0.667e-9, 10.607e-6)
PI, ALPHA = math.pi, 1 / 137.035999
RHO = 0.4 * GEV * 1e6                                                                  # kg/m^3, near the Sun
MH, RH = 1e12 * SUN, 250e3 * PC
RHOC = 3 * (67.4e3 / (1e6 * PC)) ** 2 / (8 * PI * G)
RDM = 0.264 * RHOC
GG = 4.30091e-3                                                                        # pc (km/s)^2 / sun
HERE = os.path.dirname(os.path.abspath(__file__))


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def quad(f, a, b, n=4000, log=False):
    """Simpson; log = True: even steps in log x"""
    if log:
        return quad(lambda u: f(math.exp(u)) * math.exp(u), math.log(a), math.log(b), n)
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def l5(ell):
    return (G * ell * HB / C**3) ** (1 / 3)


def weight5(r, ell):
    """kg of a small round hole of radius r in the bulk, felt on our plane"""
    return 3 * PI * C**2 * r**2 / (8 * G * ell)


def size5(m, ell):
    return math.sqrt(8 * G * ell * m / (3 * PI)) / C


# ------------------------------------------------------------------------------------------ reading 1: one edge
def h1(mut=False):
    """one edge as wide as the halo"""
    rs = 2 * G * MH / C**2
    if mut:
        rs *= 1e3
    ratio = RH / rs
    v = math.sqrt(G * MH / RH)
    law = near(ratio, (C / v) ** 2 / 2, 1e-9)                                            # exact: how fast things turn
    rows = [(C / (u * 1e3)) ** 2 / 2 for u in (10, 220, 1500)]
    return law and near(rs / LY, 0.312, 0.01) and near(ratio, 2.6e6, 0.03), \
        "edge of 1e12 suns: %.2f ly wide in radius; the halo is %.2g times wider (200 kpc: %.2g); the ratio is " \
        "(c/v)^2/2:" \
        " dwarf 10 km/s %.1e, 220 km/s %.1e, heaviest cluster 1500 km/s %.1e; an edge 250 kpc wide weighs %.1e suns" \
        % (rs / LY, ratio, 200e3 * PC / rs, *rows, RH * C**2 / 2 / G / SUN)


def h2(mut=False):
    """a small hole on our plane is wider than plain gravity's, a wide one isn't"""
    r = [1e-15, 1e-9]
    ok = all(near(x / (2 * G * weight5(x, e) / C**2), 4 * e / (3 * PI * x) * (2 if mut else 1), 1e-9)
             for x in r for e in ELL)
    need = 3 * PI / 4 * RH * (RH / (2 * G * MH / C**2))                                   # the reach that would do it
    seen = 46e9 * LY
    return ok and need / seen > 50, \
        "small hole: wider than plain by 4l/(3 pi r); to do it for a halo the reach l would have to be %.1e m, " \
        "%.0f times " \
        "the seen universe; ours adds some (l/r)^2 = %.0e" % (need, need / seen, (ELL[1] / RH) ** 2)


def h3(mut=False):
    """a hole on another plane: its width along ours for its weight as felt here"""
    out = []
    for w in (1e-9, 0.3, 1.0, 7.0):                                                       # their metre over ours
        m = 3e30                                                                          # their kg
        there = 2 * G * w**2 * m / C**2                                                   # gravity there: w^2 G
        here, felt = there / w, m * w
        out.append(here / (2 * G * (felt if not mut else m) / C**2))
    return all(near(x, 1, 1e-12) for x in out), \
        "on any plane that shares our gravity: width along ours over plain edge of its felt weight = %s: the sum " \
        "never " \
        "changes" % ", ".join("%.3f" % x for x in out)


def h4(mut=False):
    """a lump off all planes falls, and what we feel of it spreads at light's speed"""
    z0 = 1.0
    z, t, dt = z0 * (1 + 1e-10), 0.0, 1e-4                                                # dz/dt = sqrt(1 - z0^2/z^2)
    t = math.sqrt(z * z - z0 * z0)
    while t < 5:
        f = lambda q: math.sqrt(max(0.0, 1 - (z0 / q) ** (2 if not mut else 1)))
        k = f(z + dt / 2 * f(z))
        z, t = z + dt * k, t + dt
    ok = near(z, math.sqrt(z0**2 + t**2), 1e-3)
    cross = RH / C / YR
    return ok, "free fall in the bulk: z^2 = z0^2 + (ct)^2 (exact): what we feel of a lump is as wide as z, so it " \
        "is wider " \
        "than a halo after %.1e yr, %.0f times shorter than the sky's age" % (cross, AGE / YR / cross)


def face(rho, ell):
    """how deep (ruler, in l) a flat warm face of the bulk lies that weighs rho per volume of ours; its heat here"""
    z = (3 * C**2 * ell**2 / (8 * PI * G * rho)) ** 0.25
    return math.log(z / ell), HB * C / (PI * z * KB), z


def h5(mut=False):
    """a wide dent of the bulk's own warm face, right under the halo: here the sum does change"""
    nu = 0.2271 * 4.645e-31                                                                # one more kind of neutrino
    sky = 0.17 * nu * (30 if mut else 1)
    T = [face(sky, e)[1] for e in ELL]
    ok = near(T[0], 9.5e-14, 0.05) and near(T[1], 7.3e-16, 0.05)                           # the record's (805, B2)
    mean = MH / (4 * PI / 3 * RH**3)
    a, b, c_ = ([face(x, e)[0] for e in ELL] for x in (mean, RHO, sky))
    return ok, "face as deep as %.1f; %.1f l weighs what a halo does on the whole, %.1f; %.1f l what it does at the " \
        "Sun; the sky's allowance (0.17 kinds of neutrino) is %.1f; %.1f l, %.1e; %.1e K; a halo at the Sun is %.0e " \
        "times that, all dark matter spread even %.0e times" % (*a, *b, *c_, *T, RHO / sky, RDM / sky)


def h6(mut=False):
    """such a dent, or any stream at light's speed, bends light 3/4 as much as its pull on stars says, and won't stay"""
    # weak field: stars feel rho + p_r + 2 p_t, light the mean of that and rho
    def bend(pr, pt):
        pull = 1 + pr + 2 * pt
        return (pull + 1) / 2 / pull
    warm, beam, cold = bend(1 / 3, 1 / 3), bend(1 if not mut else 0, 0), bend(0, 0)
    spread = RH / (C / math.sqrt(3)) / YR
    pot = G * MH / RH / C**2
    return near(warm, 0.75, 1e-12) and near(beam, 0.75, 1e-12) and cold == 1 and spread < 2e6, \
        "bending over pull: warm face %.2f, beam of light %.2f, cold %.2f; the dent runs apart in %.1e yr " \
        "(c/sqrt3); a " \
        "halo's hold is %.0e of what it takes" % (warm, beam, cold, spread, pot * 3)


# -------------------------------------------------------------------------- the two public tables
def sparc():
    rows = []
    for line in open(os.path.join(HERE, "data", "sparc_btfr.txt")):
        if line[0] != "#" and line.strip():
            n, m, em, v, ev = line.split()
            rows.append((float(m), float(em), math.log10(float(v)), float(ev) / float(v) / math.log(10)))
    return rows


LENS = {"discs": ((10.08, 137.4, 11.9), (10.66, 180.1, 13.6), (10.95, 200.5, 11.9), (11.23, 236.1, 15.9)),
        # under 300 kpc
        "all": ((10.10, 137.3, 11.5), (10.66, 182.1, 10.8), (10.96, 204.7, 8.2), (11.29, 260.2, 6.2))}


def line_fit(rows, scatter=0.026):
    """log M = a + s log V; errors on both and an own spread across the line (dex): the maximum likelihood"""
    best = None
    for i in range(0, 401):
        s = 2.0 + 0.0075 * i
        w = [1 / (em**2 + (s * ev) ** 2 + scatter**2 * (1 + s * s)) for m, em, v, ev in rows]
        a = sum(q * (r[0] - s * r[2]) for q, r in zip(w, rows)) / sum(w)
        like = sum(q * (r[0] - a - s * r[2]) ** 2 - math.log(q * (1 + s * s)) for q, r in zip(w, rows))
        if best is None or like < best[0]:
            best = (like, s, a)
    err = 0.0
    for i in range(1, 400):
        s = best[1] + 0.005 * i
        w = [1 / (em**2 + (s * ev) ** 2 + scatter**2 * (1 + s * s)) for m, em, v, ev in rows]
        a = sum(q * (r[0] - s * r[2]) for q, r in zip(w, rows)) / sum(w)
        like = sum(q * (r[0] - a - s * r[2]) ** 2 - math.log(q * (1 + s * s)) for q, r in zip(w, rows))
        if like > best[0] + 1:
            err = 0.005 * i
            break
    return best[1], best[2], err


def h7(mut=False):
    """do light and stars feel the same halo?  Lensing speeds against turning speeds at one ordinary mass"""
    s, a, e = line_fit(sparc())
    out = {}
    for k, rows in LENS.items():
        q = [(v / 10 ** ((m - a) / s) * (0.86 if mut else 1), ev / 10 ** ((m - a) / s)) for m, v, ev in rows]
        w = [1 / y**2 for x, y in q]
        out[k] = (sum(x * z for (x, y), z in zip(q, w)) / sum(w), sum(w) ** -0.5)
    sysm = 10 ** (0.1 / s) - 1  # 0.1 dex in the stars' mass
    x, dx = out["discs"]
    tot = math.hypot(dx, sysm)
    hot, weyl = math.sqrt(0.75), math.sqrt(1.18)
    pull = 1 / x**2 - 1
    ok = near(s, 3.85, 0.06) and abs(x - 1) < 1.5 * tot and (x - hot) / tot > 1.2
    return ok, "own fit M ~ V^%.2f +- %.2f (print 3.85 +- 0.09); lens speed over turning speed at one mass: discs " \
        "%.3f +- " \
        "%.3f, all %.3f +- %.3f, and %.0f in 100 from the stars' mass; cold 1; light-fast stream or warm face " \
        "%.3f, off by " \
        "%.1f sigma; Weyl fluid %.3f, off by %.1f; extra pull on stars only: %.0f +- %.0f in 100" \
        % (s, e, x, dx, *out["all"], 100 * sysm, hot, (x - hot) / tot, weyl, (weyl - x) / tot, 100 * pull, 200 * tot)


def h8(mut=False):
    """cocoons of a fixed kind round every dark object: M = L v^2/G with one L for all"""
    rows = sparc()
    s, a, e = line_fit(rows)
    Ls = sorted(GG * 10**r[0] / 10 ** (2 * r[2]) / 1e3 for r in rows)                        # kpc
    med = Ls[len(Ls) // 2]
    off = [0.5 * (r[0] + math.log10(GG / (med * 1e3))) - r[2] for r in rows]
    rms = math.sqrt(sum(x * x for x in off) / len(off))
    noise = math.sqrt(sum((r[1] / 2) ** 2 + r[3] ** 2 for r in rows) / len(rows))
    power = 2.0 if not mut else 3.8
    return (s - power) / math.hypot(e, 0.25) > 5 and rms > 1.4 * noise, \
        "one L for all asks M ~ V^2; seen %.2f +- %.2f (3.5 to 4.0 with all faults); L needed runs from %.2f to " \
        "%.0f kpc, " \
        "middle %.1f; speeds miss by %.0f in 100 where the errors allow %.0f" \
        % (s, e, Ls[0], Ls[-1], med, 100 * (10**rms - 1), 100 * (10**noise - 1))


# ------------------------------------------------------------------------------------------ reading 2: a stream
def h9(mut=False):
    """the printed cocoon model against the star S2"""
    r = 9.4e-6                                                                              # kpc, S2's farthest
    s2 = 4.3e6 * 1 * r / 6.3
    s3 = 3.2e6 * (1e3 if not mut else 1) * r / 12.0, 4.3e6 * (1e3 if not mut else 1) * r / 12.0
    aim = 2.6 * 2 * G * 10 * SUN / C**2 / (1e4 * LY)
    draco = 3e5 * 220 / 1.1e7                                                                  # recalled; pc
    return s2 < 1200 < s3[0], "dark weight inside S2's path: coupling alike for all %.0f suns, central hole " \
        "coupled 1000 " \
        "times stronger %.0f to %.0f; seen under some 1200 (1 sigma); what comes in from 10,000 light years has " \
        "to hit a " \
        "10-sun hole to 1 part in %.0e; the dwarf Draco asks for L = %.0f pc" % (s2, *s3, 1 / aim, draco)


def h10(mut=False):
    """the amount: density 1/r^2, flat turning; and the board's figure for light"""
    v = 220e3
    cold = v**3 / G / SUN * YR
    beam = v**2 * C / (2 * G) / SUN * YR  # light pulls twice its energy
    plain = v**2 * C / G / SUN * YR
    r = 8.2e3 * PC
    local = 4 * PI * r**2 * RHO * v / SUN * YR
    tim = [4.3e6 / x for x in (cold, beam)]
    return near(cold, 2530, 0.01) and near(plain / cold, C / v * (1 if not mut else 700), 1e-9), \
        "at 220 km/s %.0f suns a year (from 0.4 GeV/cm^3 at the Sun %.0f); at light's speed %.2g, or %.2g with " \
        "its double " \
        "pull: %.0f and %.0f times that, not a million; our Galaxy's own hole would be used up in %.0f yr or %.1f " \
        "yr" \
        % (cold, local, plain, beam, plain / cold, beam / cold, *tim)


def h11(mut=False):
    """one stream out of the Galaxy's middle, against S2"""
    ap = 9.4e-3                                                                             # pc
    per = 4 * PI * 8.2e3**2 * (RHO / SUN * PC**3)                                           # suns per pc at one speed
    even = per * ap
    out = 500.0  # km/s at the Sun, to get out
    bh = 4.3e6

    def v(r):
        return math.sqrt(out**2 + 2 * 220.0**2 * math.log(8.2e3 / max(r, 1.0)) + 2 * GG * bh * (1 / r - 1 / 8.2e3))
    slow = per * quad(lambda r: out / v(r), 1e-6, ap, log=True) * (1e-3 if mut else 1)
    flux = per * out * 1e3 * YR / PC
    return even > 30 * 1200 and slow > 5 * 1200, "inside S2's path: %.0f suns if it runs at one speed, %.0f if it " \
        "starts fast " \
        "enough to climb out (500 km/s here, %.0f km/s at S2's farthest); seen under some 1200 (1 sigma): %.0f " \
        "and %.0f " \
        "times too much; the stream is then %.0f suns a year" % (even, slow, v(ap), even / 1200, slow / 1200, flux)


def h12(mut=False):
    """does the hole in the middle set the halo?"""
    gal = {"ours": (4.3e6, 220.0), "Andromeda": (1.4e8, 250.0), "M33": (1500.0, 115.0)}
    rate = {k: (v * 1e3) ** 3 / G / SUN * YR / m for k, (m, v) in gal.items()}
    if mut:
        rate["M33"] = rate["ours"]
    return rate["M33"] / rate["Andromeda"] > 1e3, "suns a year for each sun of the middle hole: " + ", ".join(
        "%s %s%.1e" % (k, "over " if k == "M33" else "", x) for k, x in rate.items())


def h13(mut=False):
    """what steady streams would add to the whole sky"""
    n = 5e-3  # galaxies like ours, /Mpc^3
    dark = RDM * (1e6 * PC) ** 3 / SUN
    slow = 4500 * 13e9 * n / dark
    fast = 220e3**2 * C / (2 * G) / SUN * YR * 13e9 * n / dark
    halo = 4500 * 13e9 / 1e12
    if mut:
        slow *= 1e-2
    return slow > 3 and fast > 1e3, "over the sky's age: %.0f times a halo from each middle; %.0f times all dark " \
        "matter if " \
        "cold, %.0f if light-fast (one galaxy like ours in 200 Mpc^3, assumed)" % (halo, slow, fast)


def h14(mut=False):
    """a white edge in our Galaxy's middle: how long till what falls in turns it black (rule of WHITE-736, 7)"""
    M = 4.3e6 * SUN
    tm = G * M / C**3
    gas = 7e-9 * SUN / YR                                                                   # recalled: 5 to 10e-9
    a = gas * 4 * tm / M
    warm = 4 * tm * math.log(1 / a) * (1e9 if mut else 1)
    cold = 1.4 * tm / math.sqrt(a)
    r = 1.6e-11                                                                             # h17's foot, largest l
    b = 4.2e-14 * C * PI * (2 * r) ** 2 * r / C / (weight5(r, ELL[1]) * C**2)               # the sky's cold light
    tiny = r / C * math.log(1 / b)
    return warm < 1e5 and tiny < 1e-15, "4M = %.0f s; gas falling in a share %.0e in that time: warm %.1f hours, " \
        "cold %.0f years; a warm white one of h17's kind, %.0e m: %.0e s, by the sky's cold light" \
        % (4 * tm, a, warm / 3600, cold / YR, r, tiny)


# ------------------------------------------------------------------------------------------ reading 3: a cloud
def h15(mut=False):
    """the least holes: weight, distance, flow"""
    mp = math.sqrt(HB * C / G)
    m = [weight5(l5(e), e) * (1e6 if mut else 1) for e in ELL]
    gap = [(x / RHO) ** (1 / 3) for x in (*m, mp)]
    flow = [RHO / x * 270e3 for x in (*m, mp)]
    return near(m[0] / GEV, 4.1e10, 0.06) and near(m[1] / GEV, 1.65e9, 0.06), \
        "least hole %.1e; %.1e kg (%.1e; %.1e GeV), size %.1e; %.1e m, plain gravity %.1e kg, 1.6e-35 m; apart " \
        "%.0f; " \
        "%.0f m, plain %.0f km; through a square metre %.1f; %.0f a second, plain %.2f a year" \
        % (*m, *(x / GEV for x in m), *(l5(e) for e in ELL), mp, gap[0], gap[1], gap[2] / 1e3, flow[0], flow[1],
           flow[2] * YR)


def evap5(x, ell, g=110):
    """seconds a small hole of radius x l5 glows (shining on our plane only, twice its radius seen)"""
    return 22.5 * PI**2 * x**4 / g * l5(ell) / C


def h16(mut=False):
    """leftovers as all the dark matter: the heaviest mother, and the life it asks for"""
    need = RDM / GEV / 1e6 / 2891.0  # GeV per bit of heat (cm^-3)

    def heat(t, g=106.75):  # GeV, holes had ruled till t
        rho = 3 * (2 / (3 * t)) ** 2 / (8 * PI * G) * C**2
        return (30 * rho * (HB * C) ** 3 / (PI**2 * g)) ** 0.25 / EV / 1e9
    out = []
    for e in ELL:                                                                            # 0.75 T/x^2 = need
        lo, hi = 1.0, 1e12
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if 0.75 * heat(evap5(mid, e)) / mid**2 > need else (lo, mid)
        out.append((lo, weight5(lo * l5(e), e), math.log10(AGE * C / l5(e)) / math.log10(lo),
                    PI**4 / 4 * lo**6 * l5(e) / C))
    lo, hi = 1.0, 1e15                                                                       # plain gravity, M in m_P
    tp = math.sqrt(HB * G / C**5)
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if 0.75 * heat(5120 * PI / 28 * mid**3 * tp) / mid > need else (lo, mid)
    plain, k = lo * 2.176e-5, math.log10(AGE / tp) / math.log10(lo) - (3.5 if mut else 0)
    body = [(x[0] / 1.52e9) ** 4 for x in out]
    return 1e5 < plain < 2e6 and k > 5.5 and all(x[2] > 8 for x in out), \
        "plain gravity: mothers of %.1e g at the most (print: 5e5 to 1e6), so a life of M^%.1f at least (print: " \
        "M^7), not M^4 " \
        "or M^5; our bulk: %.1e; %.1e kg, holes of %.1e; %.1e l5, a life of size^%.1f; %.1f, where the rule of " \
        "M^4 gives " \
        "size^6 (%.0f; %.0f s) and that of M^5 size^7; from holes as wide as the README's at most %.0e; %.0e of " \
        "the dark " \
        "matter" % (plain, k, *(x[1] for x in out), *(x[0] for x in out), *(x[2] for x in out), *(x[3] for x in out),
                    *body)


SKYE = ((1.0, 11.0), (3.0, 21.0), (10.0, 43.0), (30.0, 45.0), (60.0, 36.0), (100.0, 25.0), (200.0, 14.0), (500.0, 7.0),
        (1e3, 4.0), (3e3, 2.5), (1e4, 1.7), (1e5, 1.3))  # keV; keV/cm2/s/sr, recalled


def greybody(u):
    """what a round hole takes in of light, over pi x (its seen radius)^2; u = seen radius x 2 pi/wave.  Long-wave law
    (4/3 A M^2 w^2, recalled) joined to one full lobe; the 2.2 is set so that h17's whole power is the known 3.37e-5"""
    if u > math.sqrt(3):
        return 1.0
    y = 0.00975 * u**4 * math.exp(2.2 * u * u)
    return 3 * y / (1 + y) / u**2


def share(m, ell, band=(1.0, 1e5)):
    """the most dark matter (1 = all) in holes of m kg, by the sky's X-ray and gamma light; ell None: plain gravity"""
    r = size5(m, ell) if ell else 0
    rs = 2 * G * m / C**2
    if ell and r < ell:
        T, seen = HB * C / (2 * PI * r), 2 * r
    else:
        T, seen = HB * C / (4 * PI * rs), 1.5 * math.sqrt(3) * rs
    T /= EV * 1e3                                                                            # keV
    col = 1.2e22 / (m / GEV)  # holes/cm^2, half the sky
    worst = 0.0
    for i in range(len(SKYE) - 1):
        (e0, b0), (e1, b1) = SKYE[i], SKYE[i + 1]
        for j in range(12):
            E = e0 * (e1 / e0) ** (j / 12)
            B = b0 * (b1 / b0) ** (j / 12)
            x = E / T
            if x > 600 or not band[0] <= E <= band[1]:
                continue
            u = E * 1e3 * EV * seen / (HB * C)
            rate = u**2 * greybody(u) / (PI * HB) / math.expm1(x) * 1e3 * EV                    # per keV and second
            worst = max(worst, E**2 * rate * col / (4 * PI) / B)
    return 1 / worst if worst else 1e99


def h17(mut=False):
    """ordinary small holes as all the dark matter: where the window opens in our bulk"""
    # power of light alone from a plain hole, in hbar c^6/(G M)^2: seen radius sqrt(27) M, heat 1/(8 pi M)
    power = quad(lambda w: w * (27 * w * w) * greybody(math.sqrt(27) * w) / PI / math.expm1(8 * PI * w), 1e-4, 2.0)
    edge = []
    for e in (None, *ELL, 1e-6):
        lo, hi = 1e8, 1e18
        for _ in range(60):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if share(mid, e) < (1 if not mut else 1e-6) else (lo, mid)
        edge.append(lo)
    top = 1e19
    r = [size5(top, ELL[1]), 2 * G * top / C**2, size5(edge[2], ELL[1]), size5(edge[1], ELL[0])]
    old = [weight5((AGE * C / l5(e) * 10 / (22.5 * PI**2)) ** 0.25 * l5(e), e) for e in ELL]
    apart = [(x / RHO) ** (1 / 3) / 1.496e11 for x in (edge[2], top)]
    return near(power, 3.37e-5, 0.05) and near(edge[0], 1e14, 0.3) and near(edge[3], 1e11, 0.4), \
        "checks: a plain hole's light %.2e (known 3.37e-5); the window opens at %.1e g in plain gravity (print " \
        "1e17) and " \
        "%.1e g at l = 1 um (print: up to 1000 times lower; another 1e15). Ours: %.1e; %.1e g, and it shuts at " \
        "some 1e22 " \
        "(lensing). There holes are %.1e; %.1e m wide at its foot, %.1e m at its top at the largest l (plain " \
        "%.1e), and " \
        "%.2f to %.0f times the way to the Sun apart; gone by their own glow below %.0e; %.0e g; heat at the foot " \
        "%.0f; %.1f keV" \
        % (power, edge[0] * 1e3, edge[3] * 1e3, edge[1] * 1e3, edge[2] * 1e3, r[3], r[2], r[0], r[1], *apart,
           *(x * 1e3 for x in old), *(HB * C / (2 * PI * x) / EV / 1e3 for x in (r[3], r[2])))


def h18(mut=False):
    """cold magnetic holes: does one keep its lines when poles are as light as ours, and does it stay in a galaxy?"""
    pole = (51700e3 * GEV, 410e3 * GEV)                                                       # record, 778
    out = []
    for e, mp in zip(ELL, pole):
        if mut:
            mp *= 1e4
        L5, comp = l5(e), HB / (mp * C)

        def cold(r):
            """lines and kg; least weight at given lines: exact in four dimensions, taken over to five"""
            if r < e:
                x = r / L5
                return math.sqrt(3 * PI * ALPHA) * x**1.5, 3 * weight5(r, e)
            lp = math.sqrt(HB * G / C**3)
            return r / lp * math.sqrt(4 * ALPHA), r * C**2 / G
        lo, hi = 1e2 * L5, 1e3
        for _ in range(200):
            r = math.sqrt(lo * hi)
            P, M = cold(r)
            hold = 4 * PI * ALPHA * (r / comp) ** 2 / P                                       # tearing: e^-hold
            want = math.log(max(P, 1) * AGE * C / r)  # some P^2 AGE/r tries, P lost
            lo, hi = (r, hi) if hold < want else (lo, r)
        P, M = cold(lo)
        lo2, hi2 = 1e2 * L5, 1e3
        for _ in range(200):  # stays if slung under 220 km/s
            r = math.sqrt(lo2 * hi2)
            q, m = cold(r)
            lo2, hi2 = (r, hi2) if 1.9e11 * GEV * q > 0.5 * m * (220e3 / C) ** 2 else (lo2, r)
        out.append((lo, M, P, cold(lo2)[1], M / P / GEV))
    (r0, m0, p0, k0, q0), (r1, m1, p1, k1, q1) = out
    lim = [min(6e-3, 6e-3 * (q / 6.3e19) ** 2) for q in (q0, q1)]
    return m0 < m1 and 1e19 < m1 < 1e23 and k1 < m1, \
        "a cold one keeps its lines from %.0e; %.0e kg on (size %.0e; %.0e m); lighter ones shed poles and are " \
        "gone; below " \
        "%.0e; %.0e kg the Galaxy's own lines would sling them out; share at the most %.0e; %.0e (print 6e-3, " \
        "Andromeda)" \
        % (m0, m1, r0, r1, k0, k1, *lim)


def h19(mut=False):
    """our poles themselves as dark matter"""
    out = []
    for m, lim in ((51700e3 * GEV, 1e-18), (410e3 * GEV, 8e-18)):
        flow = RHO / m * 270e3 / 1e4 / (4 * PI) * (1e-18 if mut else 1)
        out.append(lim / flow)
    return all(x < 1e-13 for x in out), "poles of 51,700; 410 TeV: at the most %.0e; %.0e of the dark matter " \
        "(record's " \
        "limits)" % tuple(out)


# ------------------------------------------------------------------------------------------ reading 4: M's own object
def h20(mut=False):
    """others' corridors that open here"""
    size = (8.5e-18, 2.1e-16)
    E = [weight5(r, e) for r, e in zip(size, ELL)]
    least = [weight5(l5(e), e) for e in ELL]
    if mut:
        E = least
    n = [MH / x for x in E]
    left = [MH / x for x in least]
    lopside = [a / b for a, b in zip(E, least)]
    base = 0.049 * RHOC * 0.1 * LY**3 / AGE  # kg a second in a cubic ly
    light = 1e-14 * LY**3 / AGE / C**2
    ok = near(E[0], 172, 0.03) and near(E[1], 6.6, 0.03) and lopside[1] > 1e17
    return ok, "a README weighs %.0f; %.1f kg; a halo is %.0e; %.0e of them, %.0e; %.0e a second for 13.8e9 yr; " \
        "if only a " \
        "least hole stays, %.0e; %.0e arrivals, and %.0e; %.0e kg of plain stuff for each kg left; allowed by the " \
        "count of " \
        "ordinary matter %.1f; %.0f a second in each cubic light year, by the sky's light one in %.0f; %.0f s" \
        % (*E, *n, *(x / AGE for x in n), *left, *lopside, *(base / x for x in E), *(x / light for x in E))


ALL = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    bad = 0
    if arg in ("", "--selftest"):
        for f in ALL:
            t = time.time()
            ok, text = f()
            bad += not ok
            print("%-4s %s  %s [%s; %.1f s]" % (f.__name__, "ok  " if ok else "FAIL", f.__doc__.split("\n")[0], text,
                                                time.time() - t))
        print("selftest: %d of %d" % (len(ALL) - bad, len(ALL)))
    if arg in ("", "--mutants"):
        caught = 0
        for f in ALL:
            try:
                ok = f(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                ok = False
            caught += not ok
            if ok:
                print("NOT CAUGHT", f.__name__)
        print("mutants: %d of %d caught" % (caught, len(ALL)))
        bad += len(ALL) - caught
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
