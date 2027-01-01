#!/usr/bin/env python3
"""shortgrav_1049.py -- printed limits on gravity at short distances, put to our bend and to TIGHT (item 1049).
Page: SHORTGRAV-1049.md.  Own code; nothing imported from the record, nothing written there.
Second reader: CHECK-SHORTGRAV-1049.md; its corrections are worked in (g02, g13 mended; g19 to g22 new).

The one new step: our bend's extra pull is a sum of pulls that die off as exponentials, exactly:
    extra(r) = sum over m of a(m) e^(-m r),   a(m) dm = 8 dm / (3 pi^2 m (J1(ml)^2 + Y1(ml)^2)).
So a printed limit A(range) on one such pull says for ours:  S(l) = sum of a(m)/A(1/m);  S = 1 is the limit on l.
That counts all ranges as pulling the same way in the data (they have one sign), so it is the sharpest honest reading.
CURVES: points taken from the vector drawings of the prints (2002.11761 fig. 5; 1410.7267 fig. 4; 2511.19276 fig. 1),
good to some 10 in 100; the cantilever's are its table V (0802.2350) and serve as the test of the reading.
g01 law | g02 TIGHT's top | g03 the balances | g04 the nearer ones | g05 how far short of 12 nm | g06 the stretch
g07 foils | g08 how sharp, by gap | g09 neutrons | g10 molecules | g11 the cold membrane | g12 knocks
g13 a closed way or our bend | g14 the old leak | g15 sides | g16 the hum | g17 warmth | g18 by distance
g19 closer or finer, by shape | g20 prints for just our law | g21 what a pull tells of sides | g22 stars
Run: python3.11 -B shortgrav_1049.py [--selftest | --mutants | --print]
"""
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1, y1

PI, G, HBAR, C, KB, EV = math.pi, 6.6743e-11, 1.054572e-34, 2.99792458e8, 1.380649e-23, 1.602177e-19
LP = math.sqrt(HBAR * G / C**3)
MUT = set()


def k(name, good, bad):
    return bad if name in MUT else good


# ---- printed curves: range in um : strength still allowed, 95 in 100 ------------------------------------------------
CUR = {
    "wuhan2020": "694:0.0051 519:0.0039 377:0.0035 291:0.0036 240:0.0042 161:0.0074 125:0.014 102:0.026 89.5:0.041 "
                 "79:0.07 66:0.16 56.4:0.39 48.6:0.95 39.1:4.1 30.4:37",
    "seattle2020": "999:0.02 881:0.021 782:0.023 703:0.024 624:0.025 555:0.026 496:0.027 447:0.027 397:0.028 348:0.028 "
                   "318:0.029 278:0.029 249:0.03 219:0.032 199:0.033 179:0.035 159:0.039 140:0.046 130:0.051 110:0.067 "
                   "99.9:0.08 88.9:0.1 78.9:0.13 71:0.17 63:0.23 56:0.31 50.1:0.43 45.1:0.6 40.1:0.91 35.1:1.5 32.1:2.1 "
                   "28.1:3.8 25.1:6.6 22.1:13 20.1:21 18.1:40 16.1:84 14.1:210 13.1:360 11.1:1400 10.1:3100 8.97:9100 "
                   "7.97:3e4 7.16:9.5e4 6.36:3.8e5",
    "seattle2007": "989:0.0031 496:0.0026 249:0.0079 174:0.02 150:0.031 125:0.055 99.9:0.11 89.9:0.16 80:0.25 75:0.32 "
                   "70:0.41 65:0.55 60:0.76 55:1.1 50.1:1.6 45.1:2.5 40.1:4.3 35.1:8.2 30.1:18 25.1:49 20.1:190 "
                   "15.1:1300 10.1:4.1e4 9.08:1.4e5",
    "wuhan2012": "397:0.0073 412:0.0067 443:0.0057 478:0.0048 517:0.0041 562:0.0035 611:0.003 664:0.0025 724:0.0022 "
                 "792:0.0019 864:0.0017 946:0.0015 999:0.0014",
    "cantilever2008": "4:3.1e7 6:4.6e5 10:1.4e4 18:1.1e3 34:2.5e2 66:1.5e2",
    "spheres2026": "1:3e10 5:1e7 10:1.5e6 100:1.5e6",
    "indiana2016": "0.02:2.8e17 0.03:1.5e16 0.04:3.1e14 0.06:4.6e12 0.1:9.6e10 0.2:2e9 0.3:3.2e8 0.5:4.8e7 1:5.8e6 "
                   "2:9.9e5 3:3.9e5 5:1.3e5 8:4.8e4 10:3e4 15:1.3e4 20:7.3e3",
    "plates2007": "0.0158:2.1e18 0.017:7.6e17 0.018:3.8e17 0.019:2.1e17 0.020:1.3e17",
    "neutrons2021": "0.001:1.8e20 0.002:4.5e19 0.003:2e19 0.005:7.2e18 0.007:3.7e18 0.01:1.8e18 0.012:1.3e18 "
                    "0.015:8e17 0.018:5.6e17",
    "grating2025": "0.001:1.8e27 0.002:5.7e25 0.003:7.5e24 0.005:5.9e23 0.01:1.9e22 0.015:3.7e21",
}


def curve(name):
    a = np.array([[float(x) for x in t.split(":")] for t in CUR[name].split()])
    i = np.argsort(a[:, 0])
    return a[i, 0] * 1e-6, a[i, 1]


def allowed(name, lam):
    L, A = curve(name)
    return math.exp(np.interp(math.log(lam), np.log(L), np.log(A)))


def dens(m, l):
    """a(m): how much of our extra pull has the range 1/m"""
    x = m * l
    return k("dens", 8, 6) / (3 * PI**2 * m) / (j1(x)**2 + y1(x)**2)


def extra(r, l):
    """our bend's extra pull (in the potential), as a part of Newton's"""
    f = lambda t: math.exp(t) * dens(math.exp(t), l) * math.exp(-math.exp(t) * r)
    return quad(f, math.log(1e-7 / max(r, l)), math.log(60 / r), limit=900)[0]


def S(l, name):
    L, A = curve(name)
    t = np.linspace(math.log(L[0]), math.log(L[-1]), 4000)
    a = np.exp(np.interp(t, np.log(L), np.log(A)))
    m = np.exp(-t)
    return np.trapezoid(dens(m, l) * m / (a if "inv" not in MUT else a**0.9), t)


def room(name):
    return 10**brentq(lambda t: S(10**t, name) - 1, -7, 18)


# ---- the checks: each gives rows (what, mine, expected, tolerance as a part) ----------------------------------------
def g01():
    far, near = extra(1e-3, 1e-6) / (2 / 3 * 1e-6), extra(1e-9, 1e-6) / (4 / (3 * PI) * 1e3)
    return [("far pull over 2 l^2/3r^2", far, 1, .002), ("near pull over 4l/3 pi r", near, 1, .005)]


def g02():
    c, n = k("tight", 2.4, 4.8), 0.069
    top = lambda N: n * N / c * LP * 1e9
    need = lambda l: l / LP * c / n
    return [("TIGHT's top, nm, 1.4e28 bits", top(1.4e28), 6.5, .02), ("TIGHT's top, nm, 2.5e28 bits", top(2.5e28), 11.6, .02),
            ("bits for which 14.6 um would do", need(14.6e-6), 3.1e31, .03),
            ("the same in bodies of 2.5e28", need(14.6e-6) / 2.5e28, 1257, .03),
            ("and if our plane is as thick as strength one makes it", 14.6e-6 / LP * (c + PI**2 / 12 * math.sqrt(8 * PI / 3)) / n / 2.5e28, 2510, .03)]


def g03():
    return [("Wuhan 2020, um (record 14.5)", room("wuhan2020") * 1e6, 14.5, .03),
            ("Seattle 2020, um (record 28)", room("seattle2020") * 1e6, 28, .04),
            ("Seattle 2007, um", room("seattle2007") * 1e6, 20.9, .03),
            ("Wuhan 2012, um", room("wuhan2012") * 1e6, 43.8, .03)]


def g04():
    return [("cantilever 2008, m", room("cantilever2008"), 0.017, .05), ("spheres 2026, m", room("spheres2026"), 26, .05),
            ("Indiana 2016, m", room("indiana2016"), 0.38, .05), ("plates 2007, m", room("plates2007"), 6.5e10, .05),
            ("neutrons 2021, m", room("neutrons2021"), 2.5e10, .05), ("grating 2025, m", room("grating2025"), 4.3e14, .05),
            ("the figure's cantilever at 10 um over its table", 1.4e4 / allowed("cantilever2008", 1e-5), 1, .01)]


def g05():
    l = k("short", 11.6e-9, 5.9e-9)
    w = {"wuhan2020": 1.5e6, "seattle2020": 4.6e6, "cantilever2008": 2.4e9, "indiana2016": 1.13e10,
         "spheres2026": 1.35e12, "neutrons2021": 2.6e18, "grating2025": 4.6e22}
    return [("too coarse for 12 nm, times, " + n, 1 / S(l, n), v, .05) for n, v in w.items()] + \
           [("Wuhan for 5.9 nm", 1 / S(5.9e-9, "wuhan2020"), 5.8e6, .05)]


def g06():
    p = lambda a, b: math.log10(a / b)
    top, t = 14.6e-6, k("stretch", 11.6e-9, 11.6e-10)
    return [("powers of ten, 14.6 um to TIGHT's top", p(top, t), 3.10, .01), ("searched: 1 mm to 14.6 um", p(1e-3, top), 1.84, .01),
            ("gained by 5 um", p(top, 5e-6), 0.47, .02), ("gained by 1.4 um", p(top, 1.4e-6), 1.02, .01),
            ("still missing in fineness at 1.4 um", (1.4e-6 / 11.6e-9)**2, 1.46e4, .02),
            ("still missing in fineness at 5 um", (5e-6 / 11.6e-9)**2, 1.86e5, .02)]


def foil(d, l, D=None):
    """extra pull between two wide foils of thickness D a gap d apart, as a part of Newton's"""
    D = D or d
    f = lambda t: (lambda m: m * dens(m, l) * math.exp(-m * d) * (-math.expm1(-m * D))**2 / m**2)(math.exp(t))
    return quad(f, math.log(1e-4 / max(d, l)), math.log(60 / d), limit=900)[0] / D**2


def plain(r, l, foils=False):
    """the second way to the same sums: even steps in m, no change of variable"""
    m = np.linspace(1e-6 / l, 40 / r, 2_000_001)
    w = np.exp(-m * r) * (((1 - np.exp(-m * r)) / (m * r))**2 if foils else 1)
    return np.trapezoid(8 / (3 * PI**2 * m) / (j1(m * l)**2 + y1(m * l)**2) * w, m)


def g07():
    c = 2 / 3 * k("foil", math.log(4 / 3), math.log(3 / 2))
    rho, l = 19300, 11.6e-9
    newton = lambda d: 2 * PI * G * rho**2 * d**2
    return [("foils as thick as the gap: part of Newton's over (l/d)^2", foil(1e-5, 1e-8) * 1e6, c, .005),
            ("so 1 in 100 sees l at this part of the gap (record: a quarter)", math.sqrt(.01 / c), .25, .1),
            ("their extra pull for 11.6 nm in gold, Pa, gap 1 um", foil(1e-6, l) * newton(1e-6), 4.03e-18, .02),
            ("the same, gap 100 um", foil(1e-4, l) * newton(1e-4), 4.03e-18, .02),
            ("a parallel-plate design's aim, 1e-9 Pa, over it", 1e-9 / (c * l**2 * 2 * PI * G * rho**2), 2.5e8, .03)]


def g08():
    l, out = 11.6e-9, []
    for d, e in ((210e-6, 5.85e-10), (52e-6, 9.54e-9), (20e-6, 6.45e-8), (5e-6, 1.03e-6), (1e-6, 2.58e-5), (1e-7, 2.5e-3)):
        out.append(("foils, 11.6 nm, gap %.3g um: part of Newton's" % (d * 1e6), foil(d * k("gap", 1, 2), l), e, .04))
    return out + [("the same, gap 11.6 nm, against a plain sum in steps", foil(l, l), plain(l, l, foils=True), .01)]


def g09():
    mn, M, b = 1.674927e-27, 28.0855 * 1.660539e-27, 4.1507e-15
    c = k("neutron", 2, 4) * G * mn**2 * M / HBAR**2 / b * 1e-20
    return [("pull of silicon on neutrons, per A^2 (print 3.9e-27)", c, 3.9e-27, .05),
            ("so the curve's shift at 10 nm, as a part", 3.9e-27 * 1.8e18 * 1e4, 7.0e-5, .02)]


def g10():
    aG = G * 1.672622e-27**2 / (HBAR * C)
    hc, r2 = HBAR * C / EV, 1.85e20
    dE = 0.0011 * 1.239842e-4
    one = lambda n: dE / (aG * hc * n * 4 / (3 * PI) * r2)
    return [("D2, 4 pairs of grains, m", one(k("grains", 4, 2)), 3.7e17, .03), ("with one pair, m (print 2e18)", one(1), 1.5e18, .03)]


def g11():
    G0, Gf, st, sy, r = 6.67, 7.26, .43, .73, 1.54e-3
    hi = (Gf - G0) / G0 + 1.645 * math.hypot(st, sy) / G0
    p = k("membrane", 4, 2)
    return [("the excess still allowed, as a part", hi, .297, .02), ("so l, mm", r * math.sqrt(hi / p) * 1e3, .42, .02)]


def g12():
    hct = HBAR * C / EV / 1e12
    mp = 0.938272e9
    both = lambda E: math.sqrt(2 * mp * E) / 1e12
    back = lambda T: (T * 1e12)**2 / (2 * mp) * k("knock", 1, 2)
    lam = lambda T: hct / T
    return [("our plane's thickness 7.4e-22 m in TeV", lam(7.4e-22), 267, .01), ("5.5e-22 m in TeV", lam(5.5e-22), 359, .01),
            ("37 TeV in m", lam(37), 5.33e-21, .01), ("record's 4e-20 m over 7.4e-22", 4e-20 / 7.4e-22, 54, .01),
            ("over 5.5e-22", 4e-20 / 5.5e-22, 73, .01), ("37 TeV's length over 7.4; 5.5e-22 (upper)", lam(37) / 5.5e-22, 9.7, .01),
            ("ray of 2.44e20 eV on a proton, TeV", both(2.44e20), 677, .01), ("neutrino of 2.2e17 eV, TeV", both(2.2e17), 20.3, .01),
            ("neutrino that knocks with 270 TeV, eV", back(270), 3.9e19, .02), ("with 360 TeV, eV", back(360), 6.9e19, .02),
            ("share of each proton's energy a quark pair needs, 270", 270 / 677, .40, .01), ("360", 360 / 677, .53, .01)]


def g13():
    l, near, far = 10.607e-6, 7e-6, 50e-6
    a = extra(near, l)
    R = near / math.log(1 + k("ring", 8 / 3, 1.0) / a)          # all its steps, not the first alone (second reader)
    ring = 8 / 3 / math.expm1(far / R)
    return [("ours at 7 um, part", a, .45, .02), ("ours at 50 um", extra(far, l), .024, .03), ("a closed way alike at 7: R, um", R * 1e6, 3.62, .02),
            ("that way at 50 um", ring, 2.7e-6, .03), ("ours over the closed way at 50 um", extra(far, l) / ring, 8.8e3, .05)]


def g14():
    l = lambda M, T: 1e-3 * math.sqrt(k("leak", 120, 1200) * M**3 / T)
    return [("old leak: 10 suns, 1e10 years, um (record 3)", l(10, 1e10) * 1e6, 3.5, .02)]


def g15():
    l = 11.6e-9
    d = 2 * l
    return [("two rooms, nm: how near the near distance must be", d * 1e9 * k("sides", 1, 10), 23.2, .01),
            ("pull there, part of Newton's, against a plain sum", extra(d, l), plain(d, l), .01),
            ("allowed there by the best print over it", allowed("indiana2016", d) / extra(d, l), 1e18, .5),
            ("pull at 7 um if l is 10.6 um over the best print there", allowed("indiana2016", 7e-6) / extra(7e-6, 10.607e-6), 1.4e5, .1)]


def g16():
    f = lambda l: 78 * (0.667e-9 / l)**k("hum", .5, 1)
    return [("the hum for 11.6 nm, mHz", f(11.6e-9), 18.7, .02), ("for 5.9 nm", f(5.9e-9), 26.2, .02), ("for 10.607 um (record 0.62)", f(10.607e-6), .62, .02)]


def g17():
    A, sig = 1e-2, 4.03e-18 * 1e-2
    n = lambda T: math.sqrt(4 * KB * T * 0.01 * 2 * PI / 1000 / k("warmth", 1e6, 1e2)) / math.sqrt(3.156e7)
    stray = 8.854e-12 * 1e-6 / 2 / (1e-5)**2
    return [("extra pull on 100 cm^2, N", sig, 4.0e-20, .02), ("warmth's shake in a year at 0.01 K, N", n(.01), 1.05e-21, .03),
            ("signal over it", sig / n(.01), 38, .04), ("the same at 300 K", sig / n(300), .22, .04),
            ("a thousandth of a volt at 10 um over the extra pull", stray / 4.03e-18, 1.1e10, .03)]


def g18():
    Q, d = 4.6e10, 7.0e-5                                     # silicon's widest swing, 1/m; what the curve allows
    neu = lambda L: d / (3.9e-7 * L**2 * (Q * L)**2 / (1 + (Q * L)**2))
    rows = [(1e-3, allowed("wuhan2012", .999e-3), 1.6e7), (3e-4, allowed("wuhan2020", 3e-4), 3.6e6), (1e-4, allowed("wuhan2020", 1e-4), 3.1e6),
            (5e-5, allowed("seattle2020", 5e-5), 1.2e7), (1e-5, allowed("seattle2020", 1e-5), 3.6e9),
            (1e-6, allowed("indiana2016", 1e-6), 6.5e10), (1e-7, allowed("indiana2016", 1e-7), 1.3e13),
            (1e-8, allowed("neutrons2021", 1e-8), 6.0e18), (1e-9, allowed("neutrons2021", 1e-9), 3.9e19),
            (1e-10, neu(1e-10), 3.7e20), (1e-11, neu(1e-11), 2.1e22)]
    return [("at %.0e mm: allowed %.2g, ours at 11.6 nm %.2g; too coarse by" % (r * 1e3, a, extra(r, 11.6e-9)),
             a / extra(r, 11.6e-9) * k("table", 1, 3), e, .12) for r, a, e in rows]


def g19():
    lay = lambda d, a, b: math.log((d + a) * (d + b) / (d * (d + a + b)))
    a, b, d = 0.2e-3, 1.8e-3, k("closer", 0.21e-3, 2.1e-3)     # Wuhan's plates (READ 2605.18212, fig. 8) and its gap
    m = np.exp(np.linspace(math.log(1e-3), math.log(2e13), 400_001))
    w = lambda s: np.trapezoid(dens(m, 1.2e-8) * np.exp(-m * s) * np.expm1(-m * a) * np.expm1(-m * b) / m, np.log(m))
    return [("foils as thick as their gap, pull in newtons: 50 um over 1 um", lay(5e-5, 5e-5, 5e-5) / lay(1e-6, 1e-6, 1e-6), 1, 1e-9),
            ("Wuhan's own plates, 0.052 mm over 0.21 mm", lay(52e-6, a, b) / lay(d, a, b), 2.57, .01),
            ("the same, touching, for 12 nm", w(1e-10) / w(d), 17.9, .03)]


def g20():
    c = k("print", 1.5, 1.0)
    return [("Wuhan's r^-3 term, 7.5e-5 at 1 mm (68), um", math.sqrt(c * 7.5e-5) * 1e3, 10.607, .001), ("Seattle 2007, 1.3e-4 (68), um", math.sqrt(c * 1.3e-4) * 1e3, 13.96, .002),
            ("the review's 11 um, a pull that fades as ours, um", math.sqrt(c) * 11, 13.5, .005)]


def g21():
    c = lambda t: 4 * (1 - t + t * t) / (1 + t)**2
    t = brentq(lambda t: c(t) - 1 - k("square", .01, .1), 0, 1)
    return [("the far pull known to 1 in 100 leaves sides alike to t", t, .891, .002), ("three times the square of the difference", 3 * ((1 - t) / (1 + t))**2, .01, 1e-6)]


def g22():
    al = (5e-14)**2 / (4 * PI) * (1.22089e19 / .939565)**2 * k("star", 1, 100)
    return [("a light particle: cooling neutron stars leave, times gravity", al, 3.4e10, .02), ("under the best desk at 0.1 um, times", allowed("indiana2016", 1e-7) / al, 2.9, .05),
            ("at 10 nm", allowed("neutrons2021", 1e-8) / al, 5.4e7, .05)]


CHECKS = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19, g20, g21, g22]
BROKEN = ["dens", "inv", "tight", "short", "stretch", "foil", "gap", "neutron", "grains", "membrane", "knock", "ring", "leak",
          "sides", "hum", "warmth", "table", "closer", "print", "square", "star"]


def run(show=False):
    bad = []
    for g in CHECKS:
        for what, mine, want, tol in g():
            ok = abs(mine - want) <= tol * abs(want)
            if show:
                print("%s  %-74s %.4g  (%.4g)%s" % (g.__name__, what, mine, want, "" if ok else "   FAILS"))
            if not ok:
                bad.append((g.__name__, what, mine, want))
    return bad


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--mutants":
        missed = []
        for m in BROKEN:
            MUT.clear()
            MUT.add(m)
            b = run()
            print("%-10s %s" % (m, "caught by " + ", ".join(sorted({x[0] for x in b})) if b else "MISSED"))
            missed += [] if b else [m]
        print("%d broken copies, %d missed" % (len(BROKEN), len(missed)))
        sys.exit(bool(missed))
    b = run(arg == "--print")
    for x in b:
        print("FAILS", *x)
    print("%d checks, %d rows, %s" % (len(CHECKS), sum(len(g()) for g in CHECKS), "all pass" if not b else "%d fail" % len(b)))
    sys.exit(bool(b))
