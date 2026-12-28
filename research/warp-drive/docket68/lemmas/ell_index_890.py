#!/usr/bin/env python3
"""ell_index_890.py (item 890, the index of what hangs on l).  Own code, stdlib only; nothing is imported from
the record.
  A  the values: each remade from the constants at both ends of l, held against the figure that the record prints
  B  the table:  every row of ELL-INDEX-890.tsv that names a pure power must have top/foot = (l_top/l_foot)^power
  C  the roads:  the roads' own values of l, worked from what is measured or assumed
  D  the five:   the ten untried quantities at 0.7 nm, 10 nm, 0.1, 1 and 10 um
python3 ell_index_890.py [--selftest | --mutants | --five | --values]      Pairs: smallest; largest l.
Measured or recalled inputs are named in IN; "READ" there means read in the record's own pages, not at source.
"""
import math
import os
import sys

PI, LN2 = math.pi, math.log(2)
C, HB, G = 2.99792458e8, 1.054571817e-34, 6.67430e-11
EV, KB = 1.602176634e-19, 1.380649e-23
MU0, YR = 1.25663706212e-6, 3.15576e7
HC = HB * C                                              # J m
HCG = HC / EV / 1e9                                      # GeV m
LP = math.sqrt(HB * G / C**3)
FOOT, TOP = 0.667e-9, 10.607e-6
ELL = (FOOT, TOP)
FIVE = (0.7e-9, 10e-9, 0.1e-6, 1e-6, 10e-6)
SUN = 1.98841e30
IN = dict(rho=5.25e-10,        # J/m3, the dark energy (SOLVE-648)
          N=2.5e28,            # bits, a body (834)
          Nx=2.7426e15,        # bits, the example README (r_h/l5 = 72762.24)
          mbody=70.0, m3=0.0503, star=1.257e3, gkin=106.75,
          beta=7.5e-5,         # mm2, HUST 2020, 68 (READ, 624)
          beta95=(14.6e-6 / 1e-3)**2 * 2 / 3,    # both balances, 95 (853)
          zero=3.533e10,       # GeV, where the Higgs quartic is nought (620)
          eq=1.6e-13,          # count on count over gravity (READ, NEUTRON-866)
          proton=2.4e34,       # years (READ, CHECK-879)
          lens=1e22,           # g, lensing's top for old holes (recalled in 887)
          cone2=7e11)          # GeV, light's cone bent in second power (recalled, mine)
MUT = None


def m(name, a, b):
    """a, or b if this mutant is on"""
    return b if MUT == name else a


# ------------------------------------------------------------------------------------------------ the laws
def g5(l): return G * l
def l5(l): return (LP**2 * l) ** m("l5", 1 / 3, 1 / 2) * (1 if MUT != "l5" else 1e-18)
def e5(l): return HCG / l5(l)                                                      # GeV
def push(l): return 3 * C**4 / (4 * PI * G * l ** m("push", 2, 3)) * (1 if MUT != "push" else 1e-6)
def push4(l): return (push(l) * HC**3) ** 0.25 / EV / 1e12                         # TeV
def pull(l, r): return 2 * l**2 / (m("pull", 3, 2) * r**2)                          # part of Newton's
def near_pull(l, r): return 4 * l / (3 * PI * r)
def radius(n, l): return (2 * n * LN2 / PI**2) ** (1 / 3) * l5(l)
def energy(r, l): return 3 * PI * C**4 * r**2 / (m("energy", 8, 4) * g5(l))
def warm(r): return HCG / (m("warm", 2, 4) * PI * r)                               # GeV, a hole under l
def width(w, l): return math.sqrt(8 * g5(l) * w / (3 * PI)) / C                    # m, w in kg
def bstar(l): return math.sqrt(m("bstar", 1, 2) * MU0 * push(l))                    # 776: B*^2 = mu0 x push
def heavy(l): return push4(l) / m("heavy", 2, 8) ** 0.25                           # TeV, strength one
def thick(l): return HCG / (heavy(l) * 1e3)
def heat(l, x): return push4(l) * (30 * x / (PI**2 * IN["gkin"])) ** 0.25          # TeV, x pushes
def note(l): return 9.37e-5 * (1e-3 / l) ** m("note", 0.5, 1) * 106.75 ** (-1 / 12)  # Hz
def dark(l, c4=1.0): return c4 * HC / (16 * PI**2 * l ** m("dark", 4, 3)) * (1 if MUT != "dark" else 1e6)
def content(l): return IN["rho"] / dark(l)
def meet(l): return PI**2 / (2 * LN2) * (l / LP) ** 2
def rank(l): return math.sqrt(PI / 2) * l / LP
def small(l): return 3 * PI * C**2 * (0.424 * l) ** 2 / (8 * g5(l)) * 1e3          # g


def falls(l):
    """g: a fifth of what one light's reach holds at one push (x = 1/2), after its meal as a fluid"""
    x = 0.5
    born = C**2 * l / (4 * G) * x**-0.5 * (1 + x) ** -1.5
    meal = (math.sqrt(x) + math.sqrt(1 + x)) ** (4 / PI * 32 * math.sqrt(3) / 27)
    return m("falls", 0.2, 0.002) * born * meal * 1e3


def count_light(l):
    """a light of the count whose strength goes by the bend: count on count over gravity between neutrons"""
    g = HCG / l / 2.435e18
    return g ** m("count", 2, 1) / (4 * PI) / (0.939565 / 1.22089e19) ** 2


def life(mh, l, mnu=None, logs=False):
    """years: how long the heaviest neutrino lasts whose hand (rest energy mh, eV) is held at our plane"""
    mnu = mnu or IN["m3"]
    hce = HC / EV
    n, y = mh * l / hce - m("life", 0.5, 1.5), mnu * l / hce
    if n <= 0:
        return 0.0
    lg = math.log(HB / EV / mnu * n / PI / YR) + 2 * math.lgamma(n) + 2 * n * math.log(2 / y)
    return lg if logs else math.exp(min(lg, 700))


def sun_fold(l): return 3 * 5e5 / (8 * G * l * m("sun", 1.5e5, 1.5e3)) / YR        # years, WRAPPED-886's core
def swept(l): return 8 * G * l * 7e17 * m("swept", 2e4, 2e6) / (3 * C**2)          # part of its weight, neutron star
def proton(l): return 1e12 * (FOOT / l) ** m("proton", 4 / 3, 1 / 3)               # years; 1e12 is COUNTLIGHT-884's
def own_pull(l, r): return (l / r) ** (2 + 2 * math.sqrt(4 + m("own", -2.69, 2.69)))   # the separate field, if as strong
def slip(l): return 4.2e-18 * (l / FOOT) ** m("slip", 2 / 3, 1 / 3)                # m; 4.2e-18 is OLDHOLES-887's
def now_heat(l): return 971 * (l / FOOT) ** m("now", -0.25, -0.5)                  # keV; 971 is OLDHOLES-887's
def last(l): return 10.6 * C**2 * (l / FOOT) ** m("last", -0.5, 0.5)                 # J; 10.6 kg is OLDHOLES-887's
def cone2(l): return (1.0 / e5(l)) ** 2                                            # light of 1 GeV, second power


def solve(f, want, lo, hi):
    """f rises or falls steadily; log bisection"""
    up = f(hi) > f(lo)
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if (f(mid) < want) == up:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


# ------------------------------------------------------------------------------------------------ A: values
def values():
    """name: (mine at the foot, mine at the top, the record's foot, the record's top, tolerance, page)"""
    N, Nx = IN["N"], IN["Nx"]
    r, rx = [radius(N, l) for l in ELL], [radius(Nx, l) for l in ELL]
    p = {}

    def put(name, f, rec, tol, page):
        p[name] = (*[f(l) for l in ELL], *rec, tol, page)
    put("bulk's least length l5, m", l5, (5.585e-27, 1.4045e-25), .003, "WARPTHEOREM 378")
    put("bulk's own scale, GeV", e5, (3.533e10, 1.405e9), .003, "ell_higgs H3; 620")
    put("the same, reduced, GeV", lambda l: e5(l) / (8 * PI) ** (1 / 3), (1.2e10, 4.8e8), .02, "COUNTLIGHT-884")
    put("our plane's push, J/m3", push, (6.5e61, 2.568e53), .01, "WARPTHEOREM 624; SOLVE-648")
    put("its fourth root, TeV", push4, (1330, 10.5), .01, "FIELD-ELL-778")
    put("extra pull at 25 um", lambda l: pull(l, 25e-6), (4.7e-10, .12), .02, "CHASE-646")
    put("beta, mm2", lambda l: 2 / 3 * l**2 * 1e6, (2.966e-13, 7.5e-5), .003, "SOLVE-648; 624")
    put("clock on the ground", lambda l: pull(l, 6.371e6), (7.3e-33, 1.8e-24), .04, "CHASE-646")
    put("standing pull c2/l, m/s2", lambda l: C**2 / l, (1.35e26, 8.5e21), .02, "BULK-805")
    put("example README's hole, m", lambda l: radius(Nx, l), (4.06417e-22, 1.02198e-20), .001, "WARPTHEOREM, statement")
    put("example README's E, J", lambda l: energy(radius(Nx, l), l), (3.53036e10, 1.40394e9), .001, "the same")
    put("body's hole, m", lambda l: radius(N, l), (8.5e-18, 2.15e-16), .01, "BITS-702")
    put("body's E, J", lambda l: energy(radius(N, l), l), (1.56e19, 6.2e17), .015, "BITS-702")
    put("its warmth, GeV", lambda l: warm(radius(N, l)), (3.7, .147), .01, "BOND-729")
    put("its clock, s", lambda l: radius(N, l) / C, (2.8e-26, 7.1e-25), .02, "BULKWAY-LITERATURE-722")
    put("hole over l", lambda l: radius(N, l) / l, (1.27e-8, 2.0e-11), .01, "BOND-729")
    put("E over the body's m "
        "c2", lambda l: energy(radius(N, l), l) / (IN["mbody"] * C**2), (2.4, .097), .04, "ENERGY-785")
    put("greatest magnetism, T", bstar, (6.026e18 / FOOT, 6.026e18 / TOP), .003, "FIELD-ELL-778")
    put("heavy field at strength one, TeV", heavy, (1117, 8.86), .005, "field_ell_778; HEAVY-659")
    put("our plane's thickness, m", thick, (1.79e-22, 2.22e-20), .02, "HAND-884 t3")
    put("heat at one push, TeV", lambda l: heat(l, 1), (546, 4.3), .01, "OLDHOLES-887")
    put("heat at 4.76 pushes, TeV", lambda l: heat(l, 4.76), (806, 6.4), .01, "BIRTH-730")
    put("pitch of the first waves, Hz", note, (78e-3, .62e-3), .02, "CHASE-646")
    put("dark energy at content one, J/m3", dark, (1.0e9, 1.6e-8), .03, "DEPTH-823")
    put("content the dark energy asks", content, (5.2e-19, .0332), .02, "SOLVE-648")
    put("where the two ends meet, bits", meet, (1.21e52, 3.07e60), .02, "WARPTHEOREM 624")
    put("largest hole that is small, g", small, (1.9e20, 3.0e24), .03, "OLDHOLES-887")
    put("hole that falls in at one push, g", falls, (2e20, 3e24), .15, "OLDHOLES-887")
    put("a hole of 3 suns reaches down, "
        "m", lambda l: l * math.log(6 * G * SUN / C**2 / l), (20e-9, .22e-3), .02, "WRAPPED-886")
    put("mass that ties in 1 s at gap l, "
        "kg", lambda l: math.sqrt(3 * PI * HB * l / (4 * G)), (5.0e-17, 6.3e-15), .01, "BOND-729")
    put("e-fold in the Sun's heart, years", sun_fold, (9e11, 5.6e7), .02, "WRAPPED-886")
    put("count's light by the bend, of gravity", count_light, (2.0e-13, 8.0e-22), .03, "COUNTLIGHT-884")
    put("leak's energy, eV", lambda l: HC / EV / l, (296, .0186), .01, "X17-699")
    put("face of the bulk, 82; 73 l, m", lambda l: l * (82 if l == FOOT else 73), (55e-9, .77e-3), .02, "VALLEY-857")
    return p


# ------------------------------------------------------------------------------------------------ C: roads
def roads():
    """name: (l by my own sum, the record's l, tolerance, page)"""
    L = (HC / IN["rho"]) ** 0.25
    lam = lambda c4: solve(lambda l: dark(l, c4), IN["rho"], 1e-9, 1e-3)              # noqa: E731
    step = lambda k: solve(lambda l: dark(l, k * thick(l) / l), IN["rho"], 1e-12, 1e-3)   # noqa: E731
    body = lambda n: solve(lambda l: energy(radius(n, l), l) / (IN["mbody"] * C**2), 1, 1e-12, 1e-3)  # noqa: E731
    q = {
        "balance, 68": (math.sqrt(1.5 * IN["beta"]) * 1e-3, 10.607e-6, .001, "624"),
        "Higgs tie": (solve(e5, IN["zero"], 1e-14, 1e-3), .667e-9, .005, "620"),
        "one crossing field, 31/2560": (lam(31 / 2560), 8.244e-6, .002, "SOLVE-648"),
        "closed circle, 3 zeta(5)/(2 pi)^6": (L * (3 * 1.0369277551 / (2 * PI) ** 6) ** .25, 7.43e-6, .003, "379"),
        "odd scalar alone, 131/1024": (lam(131 / 1024), 14.86e-6, .002, "614"),
        "one Majorana, 167/3840": (lam(167 / 3840), 11.35e-6, .002, "614"),
        "content one, no more": (L, 88.1e-6, .002, "379"),
        "step by the thickness, C 1": (step(1), 12e-9, .05, "STEP-662"),
        "step by the thickness, C 30": (step(30), 26e-9, .05, "STEP-662"),
        "copies, 6: most": (L * (2 * .016 / (32 * PI**2)) ** .25, 8.8e-6, .02, "LIGHTLAW-665"),
        "copies, 5: most": (L * (2 * .099 / (32 * PI**2)) ** .25, 13.9e-6, .02, "LIGHTLAW-665"),
        "pixel share": ((PI ** .25) * L, 117.3e-6, .002, "SECOND-640"),
        "Planck density by Einstein's coupling": (math.sqrt(48 * PI) * LP, 1.985e-34, .002, "ell_fix X4"),
        "bulk at Planck's curvature": ((40 ** .5) ** .75 * LP, 3.99 * LP, .01, "ell_fix X2"),
        "E is the body's rest energy": (body(IN["N"]), 9.8e-9, .06, "ENERGY-785"),
        "the same, older count of bits": (body(1.088e29), .19e-6, .03, "SEEN-702"),
        "light on light, M over 0.84 TeV": (solve(push4, .84, 1e-9, 1), 1.66e-3, .02, "FIELD-ELL-778"),
        "heavy field over 1.9 TeV": (solve(heavy, 1.9, 1e-9, 1), 231e-6, .02, "FIELD-ELL-778"),
        "old holes at 1e22 g": (solve(falls, IN["lens"], 1e-12, 1), 3e-8, .2, "OLDHOLES-887"),
        "count's light by the bend": (solve(count_light, IN["eq"], 1e-12, 1e-3), .76e-9, .03, "COUNTLIGHT-884"),
        "plane's push at the weak scale, 246 GeV": (solve(push4, .24622, 1e-9, 1), 1.94e-2, .01, "B6P-SCALE"),
        "waves heard at 25 Hz": (solve(note, 25, 1e-20, 1), 6e-15, .1, "CHASE-646"),
        "neutrino gone in 1e9 years, hand 1.21 "
        "keV": (solve(lambda l: life(1210, l), 1e9, 3e-10, 3e-9), .667e-9, .01, "HAND-884"),
        "the same, hand 1.02 keV": (solve(lambda l: life(1020, l), 1e9, 3e-10, 3e-9), .80e-9, .02, "HAND-884"),
        "earth's README where the ends meet": (solve(meet, 9.3e51, 1e-13, 1e-3), .584e-9, .02, "ell_fix X5"),
    }
    # new here, nothing in the record to hold them against
    new = {
        "proton's life by the bulk's scale, if no law keeps the count": solve(proton, IN["proton"], 1e-32, 1e-3),
        "light's cone by the bulk's grain, second power, strength one": solve(e5, IN["cone2"], 1e-20, 1e-3),
        "first elements: plane's own weight under 1 in 100 at 1 MeV":
            solve(lambda l: PI**2 / 30 * 10.75 * (1e6 * EV) ** 4 / HC**3 / (2 * push(l)), .01, 1e-6, 1e12),
        "1.47 E is the body's rest "
        "energy": solve(lambda l: 1.47 * energy(radius(IN["N"], l), l) / (70 * C**2), 1, 1e-12, 1e-3),
        "c(n)'s half, once the hand's late warming thins it (187; 0.1)":
            FOOT * 187 ** (math.log(TOP / FOOT) / math.log(187 / .1)),
        "the Sun born with a hole of 1e20 g is eaten by now":
            solve(lambda l: math.log(SUN * 1e3 / 1e20) * sun_fold(l), 4.6e9, 1e-9, 1e-3),
    }
    return q, new


# ------------------------------------------------------------------------------------------------ D: the untried
def five():
    return [
        ("1 count's light by the bend: pull on pull, of gravity (limit 1.6e-13)", "-2", count_light),
        ("2 separate field's own pull at 25 um, of gravity, if as strong", "4.3", lambda l: own_pull(l, 25e-6)),
        ("3 warmth of an old hole of 1e17 g, keV", "-1/2", lambda l: warm(width(1e14, l)) * 1e6),
        ("4 warmth at which a bare hole's glow breaks off, MeV", "-2/3", lambda l: warm(slip(l)) * 1e3),
        ("5 warmth of old holes that end now, keV", "-1/4", now_heat),
        ("6 e-fold of an old hole in the Sun's heart, years", "-1", sun_fold),
        ("7 part of its weight an old hole eats in one pass of a neutron star", "1", swept),
        ("8 energy an old hole gives off in its last second, if it stays, J", "-1/2", last),
        ("9 proton's life if no law keeps the count, years (seen: over 2.4e34)", "-4/3", proton),
        ("10 light's cone bent by the bulk's grain at 1e4 GeV, second power", "2/3", lambda l: 1e8 * cone2(l)),
        ("for comparison: extra pull at 25 um, of gravity", "2", lambda l: pull(l, 25e-6)),
        ("for comparison: heaviest neutrino's life, hand of 1.257 keV, 10^ years", "e^",
         lambda l: life(IN["star"], l, logs=True) / math.log(10)),
    ]


# ------------------------------------------------------------------------------------------------ B: the table
HERE = os.path.dirname(os.path.abspath(__file__))


def table():
    with open(os.path.join(HERE, "..", "ELL-INDEX-890.tsv"), encoding="utf-8") as f:
        rows = [x.rstrip("\n").split("\t") for x in f if x.strip()]
    return rows[0], rows[1:]


def number(s):
    """first number of a cell; None if there is none"""
    s = s.replace(",", "").strip().lstrip("<>~")
    out = ""
    for ch in s:
        if ch in "0123456789.eE+-":
            out += ch
        else:
            break
    try:
        return float(out.rstrip("eE+-"))
    except ValueError:
        return None


def power(s):
    s = s.replace("~", "").strip()
    try:
        a, _, b = s.partition("/")
        return float(a) / float(b) if b else float(a)
    except ValueError:
        return None


def table_faults():
    head, rows = table()
    bad, tested = [], 0
    seen = set()
    for r in rows:
        if len(r) != len(head):
            bad.append((r[0], "columns %d for %d" % (len(r), len(head))))
            continue
        if r[0] in seen:
            bad.append((r[0], "twice"))
        seen.add(r[0])
        p, a, b = power(r[2]), number(r[3]), number(r[4])
        if p is None or a is None or b is None:
            continue
        tested += 1
        got = math.log(abs(b / a)) / math.log(TOP / FOOT)
        if MUT == "table" and tested == 5:
            got += 0.5
        slack = 0.06 if "~" in r[2] else 0.03
        if abs(got - p) > slack:
            bad.append((r[0], "power %s, by its ends %.3f" % (r[2], got)))
    return bad, tested, len(rows)


# ------------------------------------------------------------------------------------------------ run
def run(show=False):
    ok, lines = True, []
    v = values()
    for k, (a, b, ra, rb, tol, page) in v.items():
        good = abs(a / ra - 1) <= tol and abs(b / rb - 1) <= tol
        ok &= good
        lines.append("%s %-42s %.4g; %.4g   record %.4g; %.4g   %s" % ("ok " if good else "BAD", k, a, b, ra, rb, page))
    q, new = roads()
    for k, (a, ra, tol, page) in q.items():
        good = abs(a / ra - 1) <= tol
        ok &= good
        lines.append("%s %-42s l = %.4g m   record %.4g   %s" % ("ok " if good else "BAD", k, a, ra, page))
    for k, a in new.items():
        lines.append("new %-60s l = %.3g m" % (k, a))
    want = {"proton": 1.1e-26, "light's": 8.6e-14, "first e": 9e7, "1.47 E": 3.1e-8, "c(n)": 5.5e-7, "the Sun": 3.95e-6}
    for k, a in new.items():
        w = next(x for y, x in want.items() if k.startswith(y))
        ok &= abs(a / w - 1) < .03
    f = [[g(l) for l in FIVE] for _, _, g in five()]
    pins = (1.8e-13, 1.96e-2, 4.7, 12.3, 88, 8.5e11, 1.9e-14, 7.78e15, 9.4e11, 8.3e-14)
    for i, w in enumerate(pins):
        j = 4 if i in (1, 3, 4, 7) else 0                     # where the law bites
        ok &= abs(f[i][j] / w - 1) < .06
    bad, tested, n = table_faults()
    ok &= not bad and n >= 80 and tested >= 60
    lines.append("table: %d rows, %d with a pure power tested by their ends, faults: %s" % (n, tested, bad or "none"))
    lines.append("%d values and %d roads remade" % (2 * len(v), len(q)))
    if show:
        print("\n".join(lines))
    return ok


MUTANTS = ("l5", "push", "pull", "energy", "warm", "bstar", "heavy", "note", "dark", "falls", "count", "life", "sun",
           "swept", "proton", "own", "slip", "now", "last", "table")


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught = []
        for x in MUTANTS:
            MUT = x
            try:
                c = not run()
            except (ValueError, OverflowError, ZeroDivisionError, StopIteration):
                c = True
            caught.append((x, c))
        MUT = None
        print("mutants caught %d/%d%s" % (sum(c for _, c in caught), len(caught),
                                          "" if all(c for _, c in caught) else "; missed "
                                          "" + str([x for x, c in caught if not c])))
        return 0 if all(c for _, c in caught) and run() else 1
    if "--five" in sys.argv:
        for n, p, g in five():
            print("%-72s %5s  %s" % (n, p, " | ".join("%.2g" % g(l) for l in FIVE)))
        return 0
    ok = run(show=True)
    print("selftest", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
