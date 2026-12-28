#!/usr/bin/env python3
"""ell_direct_890.py -- item 890, brief ELL-DIRECT: what has been measured of a depth like ours, to December 2026.
Page: ELL-DIRECT-890.md.  Own code; nothing imported from the record, nothing written there.

Our depth: one plane, both sides alike, bent with length l, without end, no gravity term of its own.
exact     e1 the law of the extra pull and its two ends; e2 a flat ring of length L pulls and shines, close by, as l = L;
          e3 the swing of two bodies: what the extra pull does to the pitch of their waves
READ      every published limit (LIMITS below; the page and the tsv say where)
computed  e4 the balances' power-law limit; e5 orbits; e6 the waves of 2023 to 2025; e7 stars; e8 colliders;
          e9 near limits; e10 neutrons in silicon; e11 the shadow; e12 what the next instruments would see
Run: python3 ell_direct_890.py [--selftest | --mutants | --tsv]
"""
import math
import sys
import warnings

import numpy as np
from scipy.integrate import quad
from scipy.special import j1, y1

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
PI, MUT = math.pi, set()
G, C, HBARC, MSUN, AU = 6.6743e-11, 2.99792458e8, 1.973270e-16, 1.98841e30, 1.495979e11   # HBARC in GeV m
MP = 2.435e18                          # reduced Planck mass, GeV
UM = 1e-6


# ---------------------------------------------------------------- the law
def weight(x):
    """how much a loose wave of mass m = x/l touches our plane, per dx, tensor factor 4/3 in"""
    tens = 1.0 if "tensor" in MUT else 4 / 3
    return tens * (2 / PI**2) / (x * (j1(x)**2 + y1(x)**2))


def smooth(f, a, b, n=4000):
    """integral over ln x, by Simpson"""
    u = np.linspace(math.log(a), math.log(b), 2 * n + 1)
    x = np.exp(u)
    y = f(x) * x
    h = u[1] - u[0]
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def extra(r):
    """extra pull in the potential, as a part of Newton's; r in units of l"""
    return smooth(lambda x: weight(x) * np.exp(-x * r), 1e-7, 60 / r + 60)


def extra_force(r):
    return smooth(lambda x: weight(x) * np.exp(-x * r) * (1 + x * r), 1e-7, 60 / r + 60)


def far(r):
    return 2 / (3 * r**2)


def near(r):
    return 4 / (3 * PI * r)


# ---------------------------------------------------------------- turning a limit into l
def from_beta(beta_m2):
    """l from a limit on the potential term beta/r^2 (beta in m^2)"""
    return math.sqrt(1.5 * beta_m2) if "coef" not in MUT else math.sqrt(beta_m2)


def ring(L):
    """a flat ring of length L: same G5, so the same pull and the same shining close by"""
    return L if "ring" not in MUT else L / (2 * PI)


def from_yukawa(alpha, lam):
    """l from a strength far above gravity's at a short range lam: equal pulls at r = lam, near law"""
    return alpha * 2 * math.exp(-1) / (2 * 4 / (3 * PI)) * lam * (1 if "yukawa" not in MUT else PI)


def perigee(beta, p):
    """turn of the nearest point per round, radians, for the potential term beta/r^2"""
    k = 6 if "perigee" not in MUT else 2
    return k * PI * beta / p**2


def num_perigee(beta, e=0.2):
    """the same by summing the orbit itself: p = 1, GM = 1"""
    # u'' + u = 1 + 3 beta u^2   (h^2 = 1); integrate from nearest to nearest
    def f(y):
        return np.array([y[1], 1 + 3 * beta * y[0]**2 - y[0]])
    y, th, h = np.array([1 + e, 0.0]), 0.0, 1e-3
    # start at the true turning point of the changed orbit: u' = 0 there anyway
    last = 0
    while True:
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
        z = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        th += h
        if th > 1 and y[1] > 0 >= z[1]:
            return th - h + h * y[1] / (y[1] - z[1]) - 2 * PI
        y = z


# ---------------------------------------------------------------- waves of two bodies
def psi4(eta):
    """the known 2PN number of the pitch, no spin"""
    return 15293365 / 508032 + 27145 / 504 * eta + 3085 / 72 * eta**2


def pitch():
    """our term beside the leading one: phase = lead (1 - K a x^2), a = (l c^2/GM)^2.  K by power counting of mine."""
    # r = (1 + 2a x^2/3)/x ; r^2 w^2 = x (1 + 4a x^2/3) ; E = x(1/2 + 2a x^2/3) - x(1 - 2a x^2/3) (1 + 2a x^2/3)
    e = 0.5 * 4 / 3 - (-2 / 3 + 2 / 3)                     # x^3 a term of E
    e_term = e                                             # E = -x/2 + e_term a x^3
    slope = 2 * 3 * e_term                                 # dE/dx = -1/2 (1 - slope a x^2)
    flux = 4 * 2 / 3                                       # r^4 w^6
    up = flux + slope                                      # dx/dt
    # d2Psi/df2 ~ v^-11 (1 - up a v^4), twice integrated in f ~ v^3
    lead, ours = 1 / ((3 - 11) * (6 - 11)), 1 / ((3 - 7) * (6 - 7))
    return up * ours / lead if "pitch" not in MUT else up


def from_wave(dphi4, eta, mass):
    a = dphi4 * psi4(eta) / pitch()
    return G * mass * MSUN / C**2 * math.sqrt(a)


# ---------------------------------------------------------------- flat plates, for what comes next
def plates(s, t, l):
    """extra pull over Newton's between two wide plates t thick, s apart (all in the same length)"""
    two = 2 if "plate" not in MUT else 1
    f = lambda x: weight(x) * (l / x)**2 * np.exp(-x * s / l) * (1 - np.exp(-x * t / l))**two
    return smooth(f, 1e-8, 80 * l / s + 80) / t**2


def solve(fun, want, lo, hi):
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if fun(mid) < want else (lo, mid)
    return math.sqrt(lo * hi)


# ---------------------------------------------------------------- the published limits, READ unless said
def results():
    r = {}
    r["hust68"] = from_beta(7.5e-5 * 1e-6) / UM
    r["uw68"] = from_beta(2.5e-4 * 1e-6) / UM
    r["uw07"] = from_beta(1.3e-4 * 1e-6) / UM
    r["both95"] = 14.6                                     # the record's joint fit, GRAVITY-853
    r["cant"] = from_yukawa(1.4e4, 10e-6)                  # m
    r["sph5"], r["sph10"] = from_yukawa(1e7, 5e-6), from_yukawa(1.5e6, 10e-6)
    r["yale"] = from_yukawa(2e9, 1e-6)
    r["bounce"] = from_yukawa(2.4e11, 5.6e-6)
    r["mg"] = 1e3 * 1.0e-3 * math.sqrt(0.106 / 2)          # 7.6 mg plates some 1 mm apart, 5.3 % at one error; mm
    gm = 3.986004e14
    r["lageos_hi"] = from_beta(4.1e12 / gm)
    r["lageos_lo1"], r["lageos_lo2"] = from_beta(1.4e14 / gm), from_beta(3.7e14 / gm)
    a = 3.844e8 * (1 - .0549**2)
    turn = 0.1e-3 / 206264.806 / 13.2556                   # 0.1 mas a year, 13.26 rounds a year
    r["moon"] = from_beta(turn * a**2 / (6 * PI))
    gm_p = G * 2.587 * MSUN / C**2                         # the double pulsar: general relativity's turn good to 1e-4
    pp = 8.79e8 * (1 - .0878**2)
    r["pulsar"] = from_beta(1e-4 * gm_p * pp) / 1e3
    r["pulsar_old"] = from_beta(0.03 / 57.29578 / (365.25 / .10225156) * pp**2 / (6 * PI)) / 1e3
    gm_s = G * 4.3e6 * MSUN / C**2
    r["s2"] = from_beta(0.14 * gm_s * 1000 * AU * (1 - .8846**2)) / AU
    r["wave"] = from_wave(0.18, 0.242, 15.1) / 1e3         # km
    # the shining grows as the radius, so two ways of shining add: 1/R = 1/R1 + 1/R2 (table 5: collisions; pions)
    both = lambda x, y: 1 / (1 / x + 1 / y) if "add" not in MUT else x + y
    r["sn_lo"], r["sn_hi"] = ring(2 * PI * both(83, 38)) / 1e3, ring(2 * PI * both(530, 780)) / 1e3
    r["sn"] = ring(2 * PI * both(300, 360)) / 1e3          # the one its authors use, 17.8 suns, cautious pions
    r["ns"], r["rg"] = ring(2 * PI * 1.5e3) / 1e3, ring(2 * PI * 1.1e4) / 1e3
    sun = 1.3e8 * (1 / PI) * (3.5e-6 / HBARC)              # W per metre of l: plain shining times loose waves
    r["sun"] = 0.02 * 3.828e26 / sun
    r["cms"] = ring(MP**2 / 8.0e3**3 * HBARC)
    md = (2 * 11.2e3**4 / (PI * 2.5e3))**(1 / 3)           # one depth from two: same count of events, estimate; GeV
    r["md1"] = md / 1e3
    r["jet"] = ring(2 * PI * MP**2 / md**3 * HBARC)
    r["lep"] = ring(2 * PI * MP**2 / 2.4e3**3 * HBARC)
    r["shadow"] = 4.3e-2 * AU
    q1, q3 = 2.00, 4.63                                    # silicon's (111) and (400) planes, 1/Angstrom
    r["neutron"] = 2e-4 / (3.9e-27 * (2 / 3) * (1 / q1 - 1 / q3)) * 1e-10
    r["gw17"] = 0.535 * 3.0857e22
    return r


def ahead():
    """what the next ones would see; um, 95 unless said"""
    a = {}
    a["hust10"] = 14.6 / math.sqrt(10)
    err = plates(52, 50, 28)                               # what Seattle's 28 um means as a part of Newton's at its gap
    a["err"] = err
    a["uw20"] = solve(lambda l: plates(20, 50, l), err, .1, 200)
    a["uw20thin"] = 28 * 20 / 52                           # everything shrunk alike, the same care
    a["uw20thinbest"] = 14 * 20 / 52
    best = plates(52, 50, 14)                              # with gap and scale known (CHECK-GRAVITY-853)
    a["uw20best"] = solve(lambda l: plates(20, 50, l), best, .1, 200)
    a["need743"], a["need1"] = plates(20, 50, 7.43), plates(20, 50, 1.0)
    a["percent"] = solve(lambda l: plates(1, 1, l), .01, .001, 200)   # l over gap, if known to 1 in 100
    a["need01"], a["needfoot"] = plates(1, 1, .1), plates(1, 1, 6.67e-4)
    # small plates, 15 um apart, 0.1 mm thick, pull known to 4 in 100
    a["mini"] = solve(lambda l: plates(15, 100, l), .04, .1, 200)
    # the same balance if only its thermal noise counted: 2.6 mm plates, 0.5 mm thick, 30 days
    tn = 6.84e-22 / (2 * PI * G * 2330**2 * (2.6e-3)**2 * (5e-4)**2 * 23.7e-3)
    a["minibest"] = solve(lambda l: plates(15, 500, l), 2 * tn, .01, 100)
    a["minineed"] = 2 * tn
    # a floating magnet, spheres 2 to 4 mm apart, strength 1e-5 at 2 mm
    d = lambda lam, x: (1 + x / lam) * math.exp(-x / lam) / x**2
    yuk = 1e-5 * (d(2, 2) - d(2, 4))
    a["float"] = math.sqrt(yuk / (2 * (1 / 2**4 - 1 / 4**4))) * 1e3
    a["floatgap"] = yuk / (1 / 4 - 1 / 16) / ((2 / 8 - 2 / 64) / (1 / 4 - 1 / 16)) * 1e6     # nm of gap that mimic it
    a["tweezers"] = 2 * PI * 18
    a["colliders"] = (12.5 / 11.2)**4
    return a


# ---------------------------------------------------------------- the checks
def checks():
    out = []
    ok = lambda name, x, want, tol: out.append((name, x, want, abs(x - want) <= tol * abs(want)))
    ok("e1 far law 2/3 (l/r)^2, at 60 l", extra(60.) / far(60.), 1, .02)
    ok("e1 near law 4/(3 pi) l/r, at l/400", extra(1 / 400) / near(1 / 400), 1, .02)
    ok("e1 the record's 45 % at 7 um for 10.6 (its own code, 853)", extra(7 / 10.607), .45, .015)
    ok("e1 the record's 1.3 % at 50 um for 7.43", extra(50 / 7.43), .0126, .02)
    slow = quad(lambda u: weight(math.exp(u)) * math.exp(u - math.exp(u)), -20, 4.5, limit=800)[0]
    ok("e1 by another way of summing, at one l", extra(1.), slow, 1e-4)
    # a ring by its own sum: 1 + (8/3) sum exp(-2 pi n r/L)
    rr = 1 / 300
    own = 8 / 3 / (math.exp(2 * PI * rr) - 1)
    ok("e2 a ring of length l pulls as our depth close by", own / extra(rr), ring(1.), .02)
    ok("e2 loose waves per unit mass: l/pi against 2R", weight(300.) / (4 / 3) * PI, 1, .01)
    ok("e3 our term in the pitch: 200/3", pitch(), 200 / 3, 1e-9)
    ok("e3 the known 2PN number at equal masses", psi4(.25), 46.2, .005)
    ok("e4 Wuhan's 7.5e-5 is the record's 10.607 um", results()["hust68"], 10.607, 1e-3)
    ok("e5 turn of the nearest point, by the orbit itself", num_perigee(1e-4) / perigee(1e-4, 1), 1, .01)
    r, a = results(), ahead()
    ok("e5 Moon, against the READ 524 m (k = 1, so x 1.225)", r["moon"] / (524 * math.sqrt(1.5)), 1, .06)
    ok("e5 satellites, tight reading, m", r["lageos_hi"], .124, .02)
    ok("e5 double pulsar, km", r["pulsar"], 22.2, .03)
    ok("e6 waves, km", r["wave"], 7.9, .03)
    ok("e7 supernova, km", r["sn"], 1.028, .01)
    ok("e7 supernova, loosest, km", r["sn_hi"], 1.98, .01)
    ok("e7 old neutron stars, km", r["ns"], 9.42, .01)
    ok("e8 colliders: two ways to one number", r["cms"] / r["jet"], 1.25, .1)
    ok("e9 cantilever, m", r["cant"], .121, .02)
    ok("e10 neutrons, m", r["neutron"] / 2.7e13, 1, .05)
    ok("e12 plates far apart against thick: closed form", plates(15., 500., .3) / (2 / 3 * .3**2 / 500**2 *
       math.log(515**2 / (15 * 1015.))), 1, .03)
    ok("e12 tenfold Wuhan, um", a["hust10"], 4.62, .01)
    ok("e12 shrinking all lengths alike shrinks l alike", solve(lambda l: plates(20, 50 * 20 / 52, l), a["err"], .1, 200)
       / a["uw20thin"], 1, .01)
    ok("e12 7.43 um at a gap of 20: far-tail sum by hand", a["need743"] / (2 / 3 * 7.43**2 / 50**2 *
       math.log(70**2 / (20 * 120.))), .85, .1)
    ok("e12 floating magnet at best, um", a["float"], 3.7, .03)
    ok("e12 known to 1 in 100: l over the gap", a["percent"], math.sqrt(.01 / (2 / 3 * math.log(4 / 3))), .1)
    return out


MUTANTS = ["tensor", "coef", "ring", "perigee", "pitch", "add", "yukawa", "plate"]


def tsv():
    r, a = results(), ahead()
    H = "id\tauthors\tyear\tdistance or energy\tlimit\tl for our law\tkind\troot\tREAD or extract\tlink"
    R = [
     ("wuhan2020", "Tan and others", "2020", "gaps 210 to 1095 um", "term r^-3 under 7.5e-5 (1 mm), 68 "
         "%", f"{r['hust68']:.2f} um (68); 14.5 um (95, record)", "B", "torsion balance", "READ in the record (624, "
         "853)", "PRL 124, 051301"),
     ("seattle2020", "Lee and others", "2020", "gaps 52 um to 3 mm", "strength 1 out over 38.6 um, 95 %; r^-3 under "
         "2.5e-4, 68 %", f"{r['uw68']:.1f} um (68); 28 um (95, record)", "B", "torsion balance", "READ in the record "
         "(623, 853)", "2002.11761"),
     ("both", "the record's own fit of the two", "2026", "52 um to 3 mm", "-", "14.6 um (95); 14.0 to 14.5 by the "
         "second reader", "B", "the two rows above", "READ in the record (853)", "GRAVITY-853.md"),
     ("seattle2007", "Kapner; Adelberger and others", "2007", "gaps 55 um to 9.5 mm", "r^-3 under 1.3e-4, 68 "
         "%", f"{r['uw07']:.2f} um (68)", "B", "torsion balance", "READ in the record", "hep-ph/0611184"),
     ("review2026", "Murata, Fujiie, Suzuki", "2026", "1e-12 m to planets", "the two 2020 balances lead from 1 um to 1 "
         "mm; two flat depths under 11 um", "none new", "-", "review", "READ (v2, 8 Sept.)", "2605.18212"),
     ("species2025", "Ewasiuk, Profumo", "2025", "Wuhan's data", "light kinds under 1.1e62 (scalars)", "the same 10.6 "
         "um in other words", "C", "Wuhan 2020", "READ", "2509.02801"),
     ("mg2026", "An and others", "2026", "plates 0.654 to 1.554 mm apart, 7.6 mg", "G to 5.3 % (one error)", f"some "
         f"{r['mg']:.2f} mm (estimate)", "B", "torsion balance", "READ (parts)", "s41467-026-78187-4"),
     ("aalto2026", "Herbst, Rej, Depellette and others", "2026", "gap over 270 um, centres over 1.54 mm", "pull falls "
         "as distance^-3 as expected", "not worked: no percent figure read", "B", "cold membrane", "READ "
         "(parts)", "2611.08619"),
     ("cantilever2008", "Geraci and others", "2008", "range 10 um", "strength under 1.4e4", f"{r['cant']:.2f} "
         f"m", "B", "cantilever", "READ in the record", "0802.2350"),
     ("spheres2026", "Venugopalan and others", "2026", "gap 6 um", "under 1e7 at 5 um, 1.5e6 at 10 um, 95 "
         "%", f"{r['sph10']:.0f} to {r['sph5']:.0f} m", "B", "floating sphere", "READ", "2412.13167"),
     ("casimir2011", "Sushkov and others", "2011", "range 1 um", "under 2e9", f"{r['yale']:.0f} m; up to 1000 times "
         f"less by the one below", "B", "Casimir pendulum", "READ in the record", "1108.2547"),
     ("casimir2016", "Chen and others", "2016", "30 to 8000 nm", "up to 1000 times better than before, 95 %", "some 2 "
         "m or more (estimate; its curve is a figure)", "B", "Casimir, taken away", "READ", "1410.7267"),
     ("bounce2015", "neutrons over a mirror", "2015", "range 5.6 um", "under 2.4e11", f"{r['bounce']:.1e} "
         f"m", "B", "bouncing neutrons", "READ in the record", "1512.09134"),
     ("neutron2021", "Heacock and others", "2021", "0.1 to 0.3 nm", "scattering in silicon as known, to some "
         "1e-4", f"{r['neutron']:.0e} m (estimate)", "B", "neutrons in a crystal", "READ (parts)", "2103.05428"),
     ("molecules2015", "Salumbides and others", "2015", "0.1 nm", "D2, HD+ levels", "2e18 m (their sum, our "
         "law)", "B", "molecules", "READ", "1502.02838"),
     ("muonic2025", "Matias, Lemos", "2025", "under 1e-12 m", "Yukawa limits only", "not worked; looser than "
         "molecules", "B", "muonic atoms", "extract", "2511.00719"),
     ("grace2012", "Iorio", "2012", "satellites, 6.8e6 m", "5 m by their sum", "5 m (their sum, k = 1/2)", "B", "GRACE "
         "range", "READ", "1112.3517"),
     ("lageos2018", "Iorio, Ruggiero", "2018", "satellites, 1.2e7 m", "K3 under 4.1e12 (tight), 1.4 to 3.7e14 m^5/s^2 "
         "(loose)", f"{r['lageos_hi']:.2f} m; {r['lageos_lo1']:.2f} to {r['lageos_lo2']:.2f} m", "B", "laser "
         "ranging", "READ", "1807.11807"),
     ("moon2012", "Iorio", "2012", "3.8e8 m", "turn of the near point to 0.1 mas a year", f"{r['moon']:.0f} m (own "
         f"sum); 524 to 741 theirs", "B", "laser ranging", "READ", "1112.3517"),
     ("mercury2012", "Iorio", "2012", "5.8e10 m", "ranging", "13 to 48 km "
         "(theirs)", "B", "planets", "READ", "1112.3517"),
     ("sn1987a", "Hardy, Sokolov, Stubbs", "2025", "30 to 50 MeV", "one flat ring: radius under 38 to 780 "
         "m", f"{r['sn_lo']:.2f} to {r['sn_hi']:.1f} km", "B", "star cooling", "READ (table 5)", "2510.18975"),
     ("oldns", "the same", "2025", "keV", "radius under 1.5 km, 95 %", f"{r['ns']:.1f} km", "B", "star cooling", "READ "
         "(table 4)", "2510.18975"),
     ("redgiant", "the same", "2025", "10 keV", "radius under 1.0 to 1.1e4 m", f"63 to {r['rg']:.0f} km", "B", "star "
         "cooling", "READ (table 2)", "2510.18975"),
     ("sun", "own sum on the Sun's plain shining, 1.3e8 W", "2026", "some 4 keV", "under 2 % of its "
         "light", f"{r['sun']:.0e} m (estimate)", "B", "star cooling", "READ in 2610.30984; sum own", "2610.30984"),
     ("oldns-scalar", "Fiorillo and others", "2025", "um to pm", "a new spin-0 pull", "none: not gravity's own "
         "waves", "-", "star cooling", "extract; READ in the record", "2506.19906"),
     ("gwtc4", "LIGO, Virgo, KAGRA", "2026", "two holes of 15 suns, some 100 km", "2PN number to -0.03 +0.16 -0.15, 90 "
         "%", f"{r['wave']:.1f} km (estimate)", "B", "gravity's waves", "READ (table 2)", "2603.19020"),
     ("gwtc5", "LIGO, Virgo, KAGRA", "2026", "168 events", "1.7 to 2.6 times finer, led by heavier holes", "some 5 to "
         "8 km (estimate)", "B", "gravity's waves", "READ", "2607.19293"),
     ("doublepulsar", "Kramer and others; Iorio", "2012, 2021", "8.8e8 m", "turn as known, to some "
         "1e-4", f"{r['pulsar']:.0f} km (own sum); 80 to 112 theirs", "B", "pulsar timing", "READ (1112.3517); 1e-4 as "
         "cited in 2603.19020", "1112.3517"),
     ("gw170817", "Visinelli, Bolis, Vagnozzi", "2018", "40 Mpc", "short cut through the depth", "0.535 Mpc "
         "(theirs)", "B", "gravity's waves", "READ", "1711.06628"),
     ("darksirens", "Chen, Zhang", "2026", "Gpc", "dimensions 4.38 +1.91 -1.01, 68 %", "none: ours keeps 4 at every "
         "such distance (exact)", "-", "gravity's waves", "extract", "2606.14549"),
     ("ringdown", "Mishra, Carullo, Chakraborty", "2023", "holes of some 60 suns", "tidal charge", "none: a free "
         "number, not tied to l", "-", "gravity's waves", "READ (parts)", "2311.03556"),
     ("shadow", "Lemos, Campos, Brito", "2024", "1e10 m", "size of the Galaxy's own hole", f"{r['shadow']:.1e} m "
         f"(theirs, 95 %, our law)", "B", "radio picture", "READ", "2407.04609"),
     ("s2", "GRAVITY; own sum", "2025", "some 220 AU", "turn as known, to some 14 % (recalled)", f"{r['s2']:.1f} AU "
         f"(estimate)", "B", "star orbit", "extract; error recalled", "2504.02908"),
     ("cms2024", "CMS", "2024", "over 1 TeV", "one bent depth with an end: M5 over 8.0 TeV", f"{r['cms']:.1e} m if it "
         f"carried over; it doesn't quite", "B", "colliders", "READ", "2405.09320"),
     ("atlas2021", "ATLAS; own step from two depths to one", "2021", "some 2.5 TeV", f"two depths: 11.2 TeV; one: some "
         f"{r['md1']:.0f} TeV", f"{r['jet']:.1e} m (estimate)", "B", "colliders", "READ in 2605.18212", "2605.18212"),
     ("lep", "Giudice, Plehn, Strumia", "2004", "0.2 TeV", "one depth: over 2.4 TeV", f"{r['lep']:.1e} "
         f"m", "B", "colliders", "READ", "hep-ph/0408320"),
     ("xraybinaries", "several", "2009 to 2014", "holes of 3 to 10 suns", "3 to 161 um", "none: needs big holes to "
         "leak fast", "D", "holes' leak", "READ in the record", "0906.5351; 0812.0809"),
     ("ripple", "Perivolaropoulos; Krishak, Desai", "2016 to 2020", "Seattle 2007", "a ripple 0.1 mm long: 2 errors, "
         "or 'strong', by the count used", "none: our pull has one sign and no ripple (exact)", "-", "Seattle "
         "2007", "extract (3)", "1611.07293; 1904.09462; 2003.10127"),
     ("dd-review", "Vafa", "2026", "one flat depth", "0.1 to 10 um asked for", "not ours", "I", "dark "
         "energy", "READ", "2610.04909"),
     ("dd-cascade", "Lee, Randall, Riojas", "2026", "the same", "its dark matter as first drawn is ruled out", "not "
         "ours", "-", "gravity's heavy copies", "READ (parts)", "2609.36234"),
     ("dd-gamma", "Langhoff", "2026", "the same", "radius under 0.2 um", "not ours: loose waves don't stay "
         "(deduced)", "-", "gamma rays, first elements", "READ (parts)", "2610.01825"),
     ("dd-icecube", "IceCube", "2026", "0.5 to 100 TeV", "radius under 0.17 um if the neutrino's other hand lives "
         "there", "not ours as it stands", "I", "neutrinos", "extract", "2608.29746"),
     ("next-seattle", "Apple, Gundlach, Paulson, Ross", "2026", "gap 20 um, being tried out", "none given", f"some "
         f"{a['uw20thin']:.0f} to {a['uw20']:.0f} um; {a['uw20thinbest']:.0f} to {a['uw20best']:.0f} at best "
         f"(estimate)", "next", "torsion balance", "READ (report of 1 April 2026)", "CENPA Annual Report 2025, 5.2"),
     ("next-wuhan", "Wuhan, drawn 2022", "2022", "ranges 40 to 800 um", "ten times finer at 300 "
         "um", f"{a['hust10']:.1f} um", "next", "torsion balance", "READ in the record (853)", "CQG 39, ac647a"),
     ("next-resonator", "Manley and others", "2024", "gaps from 25 um", "drawn", "8.7 to 9 um", "next", "cold "
         "ribbon", "READ in the record (853)", "2406.13020"),
     ("next-mini", "An and others", "2026", "gap 15 um", "drawn", f"{a['mini']:.0f} um if known to 4 %; "
         f"{a['minibest']:.1f} by noise alone (estimate)", "next", "torsion balance", "READ (supplement "
         "5)", "s41467-026-78187-4"),
     ("next-float", "Amaral and others", "2026", "2 to 4 mm", "1e-5 at 2 mm, five years to build", f"{a['float']:.1f} "
         f"um at best (estimate)", "next", "floating magnet", "READ (parts)", "2506.17385"),
     ("next-tweezers", "Galanis, Geraci", "2026", "0.9 um", "one ring: 18 um radius in its last stage, one "
         "error", f"{a['tweezers']:.0f} um", "next", "cold atoms", "READ", "2610.38660"),
     ("next-humboldt", "Hoyle's group", "2026", "under 50 um", "still being cleaned up", "none "
         "given", "next", "torsion balance", "READ (abstracts, Oct. 2026)", "APS Far West 2026"),
     ("next-et", "Torri", "2026", "two neutron stars", "loudness 1000", "12 m (theirs, our law)", "next", "gravity's "
         "waves", "READ", "2611.31279"),
    ]
    return "\n".join([H] + ["\t".join(x) for x in R]) + "\n"


def main():
    if "--tsv" in sys.argv:
        sys.stdout.write(tsv())
        return 0
    if "--mutants" in sys.argv:
        bad = 0
        for m in MUTANTS:
            MUT.clear(); MUT.add(m)
            hit = [n for n, x, w, good in checks() if not good]
            print(f"broken: {m:8s} caught by {len(hit)}: {hit[0] if hit else 'NOTHING'}")
            bad += not hit
        print("mutants", len(MUTANTS) - bad, "of", len(MUTANTS), "caught")
        return bad
    bad = 0
    for n, x, w, good in checks():
        print("ok  " if good else "BAD ", f"{n}: {x:.5g} (want {w:.5g})")
        bad += not good
    if "--selftest" not in sys.argv:
        print("\nl for our law, today")
        for k, v in results().items():
            print(f"  {k:12s} {v:.4g}")
        print("ahead (um, or a part of Newton's)")
        for k, v in ahead().items():
            print(f"  {k:12s} {v:.4g}")
    print("selftest", "passed" if not bad else f"FAILED {bad}")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
