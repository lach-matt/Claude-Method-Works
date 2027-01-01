#!/usr/bin/env python3
"""check_shortgrav.py: second reader of SHORTGRAV-1049 (item 1049, X6).  Own sums y01 to y15; nothing imported from the page's program.

exact:    y01 (the pull, by a second road), y02, y03 (finer or closer, by shape), y07 (what sides do to the pull)
computed: y04 (own reading of 2002.11761, fig. 5), y05, y06, y08, y09, y11 to y13
estimate: y10, y14, y15
READ by me: 2002.11761 (fig. 5 from its source), 2605.18212 v2 (eq. 3, fig. 5, 5.1), 1410.7267 p. 4, 2511.19276 p. 3, 1502.02838 p. 11,
2506.19906 (abstract, fig. 1), 2602.13829 p. 7, 2509.13409 p. 7, 2603.25458 p. 1, 2607.22323 p. 3, 2612.22228 p. 18, hep-ph/0010103 p. 10
Run: python3.11 -B check_shortgrav.py [--selftest | --mutants | --print]
"""
import math, os, sys, warnings
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1, y1, k0e, k1e
warnings.filterwarnings("ignore")
PI, G, HB, C, KB, QE = math.pi, 6.6743e-11, 1.054571817e-34, 299792458.0, 1.380649e-23, 1.602176634e-19
LP = math.sqrt(HB * G / C**3); BAD = set()
TOP, NM12 = 14.6e-6, 11.9e-9


def b(name, good, bad): return bad if name in BAD else good


# own reading of the drawing's corner points, strength still allowed (95 in 100) against reach in m
SEA = [(6.29e-6, 3.9e5), (7.08e-6, 9.58e4), (7.88e-6, 3.01e4), (8.88e-6, 9.1e3), (9.98e-6, 3.09e3), (1.1e-5, 1360), (1.3e-5, 359), (1.4e-5, 208),
       (1.59e-5, 83), (1.79e-5, 39.2), (1.99e-5, 21), (2.19e-5, 12.4), (2.49e-5, 6.41), (2.79e-5, 3.73), (3.19e-5, 2.08), (3.48e-5, 1.45),
       (3.98e-5, .877), (4.48e-5, .585), (4.98e-5, .419), (5.57e-5, .3), (6.27e-5, .218), (7.06e-5, .162), (7.85e-5, .126), (8.85e-5, .097),
       (9.94e-5, .0766), (1.09e-4, .0641), (1.29e-4, .0487), (1.39e-4, .0439), (1.59e-4, .0376), (1.79e-4, .0339), (1.99e-4, .0317),
       (2.48e-4, .029), (3.17e-4, .0275), (3.97e-4, .0265), (4.96e-4, .0254), (6.24e-4, .0238), (7.82e-4, .0217), (1e-3, .0191)]
WUH = [(3.02e-5, 36), (3.88e-5, 3.95), (4.83e-5, .917), (5.61e-5, .373), (6.56e-5, .152), (7.86e-5, .0667), (8.91e-5, .0395), (1.02e-4, .0252),
       (1.25e-4, .0134), (1.6e-4, .00706), (2.39e-4, .00403), (2.91e-4, .00346), (3.77e-4, .00334), (5.19e-4, .00374), (6.94e-4, .00485)]
DRAWN = [(1e-7, 1e8), (1e-6, 2e4), (1e-5, 1e2), (2e-5, 2e1)]           # a small magnet afloat over a cold plane, drawn (2602.13829, fig. 4, one error)


def a_of(m, l): return 8 / (3 * PI**2) / (j1(m * l)**2 + y1(m * l)**2)


def extra(r, l):
    u = np.linspace(math.log(1e-7 / max(r, l)), math.log(60 / r), 20001); m = np.exp(u)
    return float(np.trapezoid(a_of(m, l) * np.exp(-m * r), u))


def second(r, l):
    """the other road: our plane's own answer to a still weight at pitch p, 4 pi/p^2 (1 + (2/3) p l K0/K1), turned back into distance"""
    q = lambda p: k0e(p * l) / k1e(p * l) - 1
    lo = quad(lambda p: q(p) * math.sin(p * r), 0, 20 / r, limit=800)[0]
    hi = quad(q, 20 / r, np.inf, weight="sin", wvar=r, limlst=200)[0]
    return b("road", 4, 2) * l / (3 * PI) * (1 / r + lo + hi)


def room(c, far=False):
    x, y = np.log([p[0] for p in c]), np.log([p[1] for p in c]); u = np.linspace(x[0], x[-1], 6001); al = np.exp(np.interp(u, x, y)); m = np.exp(-u)
    if "sum" in BAD: m = m * 1.5
    return 10**brentq(lambda t: np.trapezoid(a_of(m, 10**t) / al, u) - 1, -7, 3)


def y01():
    out = [("the two roads agree at r = %g l" % s, extra(s * 1e-6, 1e-6) / second(s * 1e-6, 1e-6), 1, .004) for s in (.03, .3, 1, 3, 20)]
    return out + [("near 4l/3 pi r", extra(1e-9, 1e-6) / (4e3 / (3 * PI)), 1, .005), ("far 2l^2/3r^2", extra(1e-3, 1e-6) / (2e-6 / 3), 1, .005)]


def lay(d, p, q): return math.log((d + p) * (d + q) / (d * (d + p + q)))


def sheets(d, p, q, l):
    """extra pull between two wide plates, exact law, in units of 2 pi G rho^2"""
    u = np.linspace(math.log(1e-9 / max(d, l)), math.log(200 / max(d, l * 1e-3)), 40001); m = np.exp(u)
    return float(np.trapezoid(a_of(m, l) * np.exp(-m * d) * np.expm1(-m * p) * np.expm1(-m * q) / m**2, u))


def y02():
    l = 12e-9; f = [lay(d, d, d * b("thick", 1, 2)) for d in (1e-3, 52e-6, 1e-6)]; s = [sheets(d, d, d, l) / (2 * l * l / 3) for d in (52e-6, 1e-6, 1e-7)]
    return [("foils as thick as their gap: ln(4/3) at every gap", x, math.log(4 / 3), 1e-9) for x in f] + \
           [("the same by the exact law, gap 52 um", s[0], math.log(4 / 3), .001), ("gap 1 um", s[1], math.log(4 / 3), .01), ("gap 0.1 um: a twentieth less", s[2], .945 * math.log(4 / 3), .01),
            ("as part of Newton's, times (d/l)^2", 2 / 3 * math.log(4 / 3), .192, .005)]


def ball(c, r1=1., r2=1., n=200000):
    h = 2 * r2 / n; D = c - r2 + h * (np.arange(n) + .5)
    return float(np.sum(PI * D / c * (r2**2 - (c - D)**2) * 2 * PI / D * (-2 * r1 + D * np.log((D + r1) / (D - r1)))) * h)


def y03():
    l, p, q = 12e-9, .2e-3, 1.8e-3; g = sheets(.21e-3, p, q, l); w = [sheets(d, p, q, l) / g for d in (52e-6, 1e-6, 1e-10)]
    F = lambda s: (ball(2 + s - s / 3) - ball(2 + s + s / 3)) / (2 * s / 3); e = [F(s) / F(.2) for s in (.02, .002)]
    thin = [sheets(d, p, p, l) / sheets(.21e-3, p, p, l) for d in (52e-6, 1e-10)]
    return [("plates of 0.2 and 0.2 mm, 0.21 to 0.052 mm", thin[0], 3.66, .01), ("to touching", thin[1], 35.9, .03), ("plates of 0.2 and 1.8 mm, 0.21 to 0.052 mm", w[0], 2.57, .02), ("to 0.001 mm", w[1], 9.05, .02), ("to touching, at 12 nm", w[2], b("touch", 17.9, 179), .03),
            ("of the 1.5 million asked that leaves", (TOP / NM12)**2 / w[2], 8.4e4, .04), ("two balls, gap 0.2 to 0.002 of their radius", e[1], 2.23, .03)]


def y04():
    s, w = room(SEA), room(WUH); x = sorted({p[0] for p in SEA} | {p[0] for p in WUH}); f = lambda c, t: math.exp(np.interp(math.log(t), np.log([p[0] for p in c]), np.log([p[1] for p in c]))) if c[0][0] <= t <= c[-1][0] else 1e99
    t = room([(v, 1 / math.hypot(1 / f(SEA, v), 1 / f(WUH, v))) for v in x])
    return [("Seattle 2020, um (page 28)", s * 1e6, 26.8, .02), ("Wuhan 2020, um (page 14.5)", w * 1e6, 14.1, .02), ("both, um (record 14.6)", t * 1e6, 13.5, .02)]


def y05():
    k = math.sqrt(b("form", 1.5, 1))
    return [("Wuhan's r^-3 term 7.5e-5 at 1 mm (68), um", k * math.sqrt(7.5e-5) * 1e3, 10.607, .0005), ("Seattle 2007's 1.3e-4 (68), um", k * math.sqrt(1.3e-4) * 1e3, 14.0, .01),
            ("the review's 11 um for a pull that fades as ours, um", k * 11, 13.5, .01)]


def y06():
    l, R = 10.607e-6, 7e-6 / math.log(1 + 8 / 3 / extra(7e-6, 10.607e-6)); ring = lambda r: 8 / 3 / math.expm1(r / R) if "steps" not in BAD else 8 / 3 * math.exp(-r / R)
    return [("ours at 7 um", extra(7e-6, l), .451, .005), ("a closed flat way alike there, radius um, all its steps", R * 1e6, 3.62, .005), ("the same at 7 um", ring(7e-6), .451, .01),
            ("at 50 um: ours", extra(50e-6, l), .0237, .01), ("the closed way", 8 / 3 / math.expm1(50e-6 / R), 2.7e-6, .02), ("ours over it", extra(50e-6, l) * math.expm1(50e-6 / R) * 3 / 8, 8.8e3, .03)]


def y07():
    c = lambda t: 4 * (1 - t + t * t) / (1 + t)**2; d = lambda t: (1 - t) / (1 + t); T = lambda e: (1 - math.sqrt(e / 3)) / (1 + math.sqrt(e / 3))
    return [("c = 1 + 3 d^2, t = %g" % t, c(t) - 1, b("square", 3, 1) * d(t)**2, 1e-9) for t in (0, .3, .9)] + \
           [("c known to 1 in 100: sides alike to t", T(.01), .89, .005), ("to 1 in 10", T(.1), .69, .005), ("c to see 1 in 7e11", 3 * (1 / 1.4e12)**2, 1.5e-24, .03)]


def y08():
    out = []
    for n, bare, one, tev in ((1.4e28, 6.7, 3.3, 356), (2.5e28, 11.9, 5.9, 267)):
        h = math.sqrt(8 * math.log(.042 * n) / (45 * PI)) / .8; a = 2 * math.log(2) / (8 * PI * b("push", .8, .6)); th = PI**2 / 12
        out += [("TIGHT's top, no thickness, nm, %g" % n, a * n / h * LP * 1e9, bare, .01), ("at strength one, nm", a * n / (h + th * math.sqrt(8 * PI / 3)) * LP * 1e9, one, .01),
                ("our plane, as a knock, TeV", HB * C / (math.sqrt(a * n / th) * LP) / QE / 1e12, tev, .01)]
    N = [3e31, 6e31]
    for _ in range(40): h = [math.sqrt(8 * math.log(.042 * x) / (45 * PI)) / .8 for x in N]; N = [TOP / LP * (h[0]) / .0689, TOP / LP * (h[1] + PI**2 / 12 * math.sqrt(8 * PI / 3)) / .0689]
    return out + [("bodies at once for which 14.6 um would do, no thickness", N[0] / 2.5e28, 1300, .02), ("at strength one", N[1] / 2.5e28, 2560, .02)]


def y09():
    l = NM12
    return [("finer than both balances, for 11.9 nm", (TOP / l)**b("finer", 2, 1), 1.5e6, .02), ("for 5.9 nm", (TOP / 5.9e-9)**2, 6.1e6, .02),
            ("powers of ten, 14.6 um to 11.9 nm", math.log10(TOP / l), 3.09, .005), ("Newton's own pull to be known, foils, gap 52 um", 2 / 3 * math.log(4 / 3) * (l / 52e-6)**2, 1.0e-8, .02),
            ("gap 20 um", 2 / 3 * math.log(4 / 3) * (l / 20e-6)**2, 6.8e-8, .02), ("gap 1 um", 2 / 3 * math.log(4 / 3) * (l / 1e-6)**2, 2.7e-5, .02)]


def y10():
    al = (5e-14)**2 / (4 * PI) * (1.22089e19 / b("star", .939565, 9.39565))**2
    return [("what cooling neutron stars leave, in gravity's measure", al, 3.4e10, .02), ("under the desks' 1e11 at 0.1 um, times", 9.6e10 / al, 2.9, .03), ("under 1.8e18 at 10 nm, times", 1.8e18 / al, 5.4e7, .03),
            ("star of 1987 against neutrons, in our l", 2.5e10 / 1.0e3, 2.5e7, .01)]


def y11():
    mp = .938272e9; E = lambda e: math.sqrt(2 * mp * e) / 1e12
    return [("ray of 244 EeV, TeV", E(2.44e20), b("ray", 677, 957), .002), ("share for 267 TeV", 267 / E(2.44e20), .39, .02), ("share for 356", 356 / E(2.44e20), .53, .02),
            ("37 TeV read as a length over TIGHT's 7.4; 5.5e-22 m", HB * C / (37e12 * QE) / 7.4e-22, 7.2, .01), ("", HB * C / (37e12 * QE) / 5.54e-22, 9.6, .01)]


def y12():
    dE = .0011 * 1.239842e-4 * QE; al = G * 1.672622e-27**2; one = dE / (al * 4 / (3 * PI) * 1.85e20)
    neu = 2 * G * 1.674927e-27**2 * 28.0855 * 1.660539e-27 / HB**2 * 1e-20 / 4.1507e-15
    return [("molecules, m, one pair of grains (print 2e18)", one, 1.5e18, .04), ("four pairs (page 4e17)", one / b("pairs", 4, 2), 3.7e17, .04), ("silicon's pull on neutrons per A^2 (print 3.9e-27)", neu, 3.9e-27, .04)]


def y13():
    return [("old leak, 10 suns, 1e10 years, um", 1e3 * math.sqrt(120 * 10**3 / b("leak", 1e10, 1e8)), 3.46, .01), ("hum for 11.9 nm, mHz", 78 * math.sqrt(.667 / 11.9), 18.5, .01)]


def y14():
    A, rho = 1e-2, 19300; l = 11.6e-9; P = 2 * PI * G * rho**2 * 2 * l * l / 3 * math.log(4 / 3)
    shake = lambda T, Q, t: math.sqrt(4 * KB * T * .01 * 2 * PI / t / Q / 3.156e7); volt = lambda d: 8.8542e-12 * 1e-6 / 2 / d**2 / P
    return [("10 g over 100 cm^2 of gold is a foil of, um", .01 / (rho * A) * 1e6, 52, .01), ("pull over shake, 0.01 K, quality 1e6, a beat of 1000 s, a year", P * A / shake(.01, 1e6, 1e3), b("quality", 38, 3.8), .03),
            ("at quality 1e4", P * A / shake(.01, 1e4, 1e3), 3.8, .03), ("a thousandth of a volt over the pull, gap 10 um", volt(1e-5), 1.1e10, .03), ("at the foil's own gap, 52 um", volt(52e-6), 4.1e8, .03)]


def y15():
    return [("magnet afloat over a cold plane, drawn: our l, mm", room(DRAWN) * 1e3, b("drawn", 1.25, .0125), .05)]


ALL = [y01, y02, y03, y04, y05, y06, y07, y08, y09, y10, y11, y12, y13, y14, y15]
BROKEN = ["road", "thick", "touch", "sum", "form", "steps", "square", "push", "finer", "star", "ray", "pairs", "leak", "quality", "drawn"]


def run(show=False):
    bad = []
    for f in ALL:
        for what, mine, want, tol in f():
            ok = abs(mine - want) <= tol * abs(want)
            if show: print("%s %-72s %.4g (%.4g)%s" % (f.__name__, what, mine, want, "" if ok else "  FAILS"))
            if not ok: bad.append((f.__name__, what, mine, want))
    return bad


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--mutants":
        miss = 0
        for m in BROKEN:
            BAD.clear(); BAD.add(m); r = run(); miss += not r; print("%-8s %s" % (m, "caught by " + ", ".join(sorted({x[0] for x in r})) if r else "MISSED"))
        print("%d broken copies, %d missed" % (len(BROKEN), miss)); sys.exit(bool(miss))
    r = run(arg == "--print")
    for x in r: print("FAILS", *x)
    print("%d checks, %s" % (len(ALL), "all pass" if not r else "%d rows fail" % len(r))); sys.exit(bool(r))
