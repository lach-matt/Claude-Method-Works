#!/usr/bin/env python3
"""length_942.py -- item 942 (2): can the length of l, and why it is so, be determined from all we have?
Own code (numpy, scipy).  SI units unless said.  Nothing in the repository is written.
  c01 the tie, and the stretch that leaves our gravity as it is     c02 how many numbers are free, word by word
  c03 every set of up to three of the record's words tried: which fix l, and at what       c04 the ladder of whole counts
  c05 luck: the bulk's other lengths set equal to 14 known ones     c06 the riddle told as pull, as push, as weight
  c07 a force that grows strong: how well it would have to be known c08 who can ask feels no l; how odd our weak
  gravity is
  c09 how many lines each law of lines asks                         c10 the light field's swing at its end: 10.7, 9.0 um
  c11 light on light on the way in: the soft part counted right     c12 the trip's floors and roofs
  c13 the grown way's first hole and our plane's thickness          c14 how near c(n)'s holder lets l go
  c15 the hum of the turn: whose band holds which l                 c16 PRE-942.txt is the file that was written first
  c17 the joint sum, strict                                         c18 the joint sum with my chances, x 3, : 3
  c19 the same if the trip works                                    c20 the rule: determined, or not?
  c21 the chance that the next balances see l                       c22 the record's numbers stand in its pages
  c23 how much harder gravity would pull at 25 um if l were 9.0 um
python3 length_942.py [--selftest | --mutants | --words | --lean | --table]
"""
import csv
import hashlib
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.special import erf, jv, kve, yv  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "LENGTH-942.md")
PRE = os.path.join(os.path.dirname(PAGE), "PRE-942.txt")
D68 = os.path.join(HERE, "..")
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.602176634e-19
PI, HBC, LN2 = math.pi, HB * C, math.log(2)
LP = math.sqrt(HB * G / C ** 3)
OLD, TOP = 0.667e-9, 10.607e-6
BODY, EXAMPLE, RHO = 2.5e28, 2742570311524972, 5.25e-10
FIRST = "74e57ac7e997174b70860336f5672a1cda990f1488bd826ca5b9b05db48132f1"
MUT = ""


def near(x, y, tol=.02):
    return abs(x / y - 1) <= tol


def l5(ell):
    return (LP * LP * ell) ** (1 / 3)


def rh(n, ell):
    return (2 * n * LN2 / PI ** 2) ** (1 / 3) * l5(ell)


def energy(n, ell):
    return 3 * PI * C ** 4 * rh(n, ell) ** 2 / (8 * G * ell)


def push(ell):
    return 3 * C ** 4 / (4 * PI * G * ell * ell)


def heavy(ell, g=1.0):
    """the heavy field's weight in J, M^4 = g push/2 (659)"""
    return (g * push(ell) * HBC ** 3 / 2) ** .25


def solve(f, lo, hi):
    """the root of f, falling through nought from lo to hi"""
    for _ in range(200):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo


# ---------------------------------------------------------------- the bulk by itself
def tie(ell, a, g):
    return 7.5 * g ** 6 / (ell * a ** 3)


def c01():
    ell, a = OLD, 3 * l5(OLD)
    g = (LP ** 2 * ell * a ** 3 / 7.5) ** (1 / 6)
    s, out = 7.0, []
    power = 3 if MUT != "c01" else 2
    out.append(near(tie(s ** power * ell, s * a, s * g), LP ** 2, 1e-9))
    out.append(near((s * a) / (s * g), a / g, 1e-12))
    return all(out), "grain and walls 7 times longer, l %g times: our gravity the same" % s ** 3


VAR = ("l", "a", "grain", "M", "f2", "g", "D", "h")
BASE = [({"l": 1, "a": 3, "grain": -6}, math.log(7.5 / LP ** 2)),
        ({"f2": 1, "M": 1, "l": 2}, math.log(3 * C ** 4 / (8 * PI * G) * HBC ** 3)),
        ({"g": 1, "f2": 1, "M": -3}, 0.0),
        ({"D": 1, "h": 1, "l": -4}, math.log(16 * PI ** 2 * RHO / HBC))]


def words_():
    end = tall(6, 1.37, math.sqrt(4 - 2.90))
    return {"one bit to the least pixel": ({"a": 1, "grain": -1}, math.log(math.sqrt(3) / 1.21)),
            "bend length = grain": ({"a": 1, "grain": -1}, math.log(math.sqrt(3))),
            "strength one": ({"g": 1}, 0.0),
            "swing at its end": ({"D": 1}, math.log(end)),
            "a quarter turn out": ({"h": 1}, math.log(.5)),
            "at the top of the swing": ({"h": 1}, 0.0),
            "one bit to our own pixel": ({"l": 1}, math.log(math.sqrt(4 * LN2) * LP)),
            "the README's E is the body's own m c2": ({"l": 1}, math.log(own_weight())),
            "l is a wave of ultraviolet": ({"l": 1}, math.log(35e-9)),
            "half a quantum a pixel is the dark energy": ({"l": 1}, .25 * math.log(PI * HBC / RHO)),
            "our plane's step is the dark energy": ({"M": 1, "l": 5}, math.log(HBC ** 2 / (16 * PI ** 2 * RHO))),
            "light and gravity end at one length": ({"l": 1}, math.log(2e-15)),
            "gravity's unrest, a share two pixels wide": ({"l": 1}, math.log(4e-16))}


def mat(rows):
    return np.array([[r[0].get(v, 0) for v in VAR] for r in rows], float)


def rank(rows):
    return np.linalg.matrix_rank(mat(rows)) if rows else 0


def free(names):
    w = words_()
    return len(VAR) - rank(BASE + [w[n] for n in names])


def gives(names):
    """l, if this set of words fixes it; None if not, or if two of them tell one amount twice"""
    w = words_()
    rows = BASE + [w[n] for n in names]
    if rank(rows) < len(rows):
        return None
    if rank(rows + [({"l": 1}, 0)]) > rank(rows):
        return None
    return math.exp(np.linalg.lstsq(mat(rows), np.array([r[1] for r in rows]), rcond=None)[0][0])


def c02():
    k = "one bit to the least pixel"
    got = [free([]), free([k]), free([k, "strength one"]), free([k, "strength one", "swing at its end"]),
           free([k, "strength one", "swing at its end", "a quarter turn out"])]
    want = [4, 3, 2, 1, 0] if MUT != "c02" else [3, 2, 1, 0, 0]
    return got == want, "free numbers: %s; with the four words %s" % (got[0], got[1:])


def tried():
    w = list(words_())
    hit, n = {}, 0
    for size in (1, 2, 3):
        for s in itertools.combinations(w, size):
            n += 1
            if any(set(h) <= set(s) for h in hit):
                continue
            v = gives(s)
            if v:
                hit[s] = v
    return n, hit


def c03():
    n, hit = tried()
    pairs = {s: v for s, v in hit.items() if len(s) == 2}
    singles = [s for s in hit if len(s) == 1]
    blind = [w for w in ("one bit to the least pixel", "bend length = grain") if any(w in s for s in hit)]
    ok = n == 377 and len(singles) == 6 and len(pairs) == 3 and not blind and len(hit) == 9
    v = sorted(pairs.values())
    ok = ok and near(v[0], 1.24e-8) and near(v[1], 8.96e-6) and near(v[2], 1.066e-5)
    if MUT == "c03":
        ok = bool(blind)
    return ok, "%d sets, %d fix l: %d single words, %d pairs (%s m)" % (n, len(hit), len(singles), len(pairs),
                                                                       ", ".join("%.3g" % x for x in v))


def pixels(ell, k):
    return .5 * k * ell / ((LP ** 2 * ell * (math.sqrt(3) / k) ** 3 / 7.5) ** (1 / 3))


def ladder(k):
    """912's four counts, our plane two sheets, the least pixel (932) in the same bulk: p^2 = 1 + 3 q^2, N = p/2"""
    p, q, out = 1, 0, []
    for _ in range(60):
        n = p / 2
        ell = LP * (n / pixels(LP, k)) ** 1.5
        out.append(ell)
        p, q = (2 * p + 3 * q, p + 2 * q) if MUT != "c04" else (2 * p + 2 * q, p + 2 * q)
    return out


def c04():
    r = [x for x in ladder(1.21) if 1e-8 < x < TOP]
    s = [x for x in ladder(1.0) if 1e-8 < x < TOP]
    ok = near(pixels(LP, 1.0), .565, .002) and near(r[-1], 2.86e-6) and near(r[-1] / r[-2], 7.21) and near(s[-1],
        5.07e-6)
    return ok, "rungs %.2g times apart: %s um by one bit; %s by bend = grain" % (r[-1] / r[-2], ", ".join(
        "%.2g" % (x * 1e6) for x in reversed(r)), ", ".join("%.2g" % (x * 1e6) for x in reversed(s)))


KNOWN = dict(electron=.510999, muon=105.658, proton=938.272, tau=1776.9, W=80369., Z=91188., Higgs=125200., top=172570.,
             strong=332., meet=2e19)                                                        # MeV


def c05():
    m = 1e6 * EV
    known = {k: HBC / (v * m) for k, v in KNOWN.items()}
    known.update(Bohr=5.29177e-11, radius=8.41e-16, dark=(HBC / RHO) ** .25, neutrino=HBC / (.05 * EV))
    s = 3.0
    inv = {"l5": lambda x: x ** 3 / LP ** 2, "a": lambda x: (x / s) ** 3 / LP ** 2,
           "grain": lambda x: (x / (2 * s ** 3 / 15) ** (1 / 6)) ** 3 / LP ** 2,
           "thickness": lambda x: TOP * (x * heavy(TOP) / HBC) ** 2}
    if MUT == "c05":
        inv["l"] = lambda x: x
    vals = [f(x) for f in inv.values() for x in known.values()]
    hit = sum(3e-20 < v < TOP for v in vals)
    return len(vals) == 56 and hit == 0, "%d plain ties, %d between 3e-20 m and the roof" % (len(vals), hit)


def told(ell):
    """what is left over: as pull (two ends of a), as push beside a wall's, as the heavy weight beside the bulk's own"""
    a = [1.53 * l5(ell), 6 * l5(ell)]
    return [x * x / (3 * ell * ell) for x in a], [ell / x for x in a], HBC / heavy(ell) / l5(ell)


def c06():
    s, b = told(OLD), told(TOP)
    p = 1 / 4 if MUT != "c06" else 1 / 3
    ok = near(s[0][0], 5.5e-35) and near(b[0][0], 1.4e-40, .03) and near(s[1][1], 2.0e16) and near(b[1][0], 4.9e19)
    ok = ok and near(s[2], 3.2e4) and near(b[2], 1.6e5) and near(b[2] / s[2], (b[1][0] / s[1][0]) ** p, .001)
    return ok, "pull %.0e to %.0e; %.0e to %.0e. A wall pushes %.1e to %.1e; %.1e to %.1e times harder. Weights %.1e; " \
        "%.1e apart" % (s[0][0], s[0][1], b[0][0], b[0][1], s[1][1], s[1][0], b[1][1], b[1][0], s[2], b[2])


def c07():
    x = [math.log(told(v)[2]) for v in (OLD, TOP, 3e-20)]
    step = 1.01
    lever = []
    for v in (OLD, TOP):
        want = math.log(told(v)[2]) * (step if MUT != "c07" else 1 / step)
        w = solve(lambda m: want - math.log(told(m)[2]), v * .1, v * 10)
        lever.append(w / v)
    ok = near(x[0], 10.4) and near(x[1], 12.0) and near(x[2], 6.4) and near(lever[0], 1.86) and near(lever[1], 2.05)
    return ok, "powers of e: %.1f; %.1f, at 3e-20 m %.1f. One in 100 of the force moves l %.2f; %.2f times" % (
        *x, *lever)


def c08():
    """even chance for the pull that is left: pixels N go as N^-3; so N over x times the least that askers bear: x^-2"""
    p = [x ** (-2 if MUT != "c08" else -1) for x in (40, 120)]
    return near(1 / p[0], 1600) and near(1 / p[1], 14400), "as weak as ours or weaker: 1 in %.0f; 1 in %.0f" % (
        1 / p[0], 1 / p[1])


def c09():
    n = [v / LP for v in (OLD, TOP)]
    steep = [x ** (4 / 9 if MUT != "c09" else 1 / 4) for x in n]
    ten = [x / .8 for x in n]
    ok = near(steep[0], 2.4e11, .03) and near(steep[1], 1.8e13, .03) and near(ten[0], 5.2e25) and near(ten[1], 8.2e29)
    return ok, "as l goes with lines^(9/4): %.1e; %.1e lines; one to one %.1e; %.1e" % (*steep, *ten)


def tall(n, a, nu):
    """the light field's greatest height, 665's law, swing a at its end (the lowest leak on the floor)"""
    def g(x):
        big = 1 + x * kve(abs(nu - 1), x) / kve(nu, x) / a
        t = math.cosh(n * math.acosh(big)) if big > 1 else 1.0
        return x ** 3 * math.log1p(2 / (t - 1)) if t > 1 else 0.0
    cut = (1e-9, .3, 2, 10, 60, 700)
    return sum(quad(g, p, q, limit=200)[0] for p, q in zip(cut, cut[1:]))


def c10():
    d = tall(6 if MUT != "c10" else 5, 1.37, math.sqrt(4 - 2.90))
    v = [((HBC / RHO) * d * h / (16 * PI ** 2)) ** .25 for h in (1, .5)]
    return near(d, .0338) and near(v[0], 10.66e-6) and near(v[1], 8.96e-6), \
        "height %.4f: l = %.1f um at the top, %.1f a quarter turn out" % (d, v[0] * 1e6, v[1] * 1e6)


def soft(ell, both):
    """light through light, the soft part: it reaches a femtometre, so what counts is how many others are within one, not
    how small the spot is.  rate: .2151 of power (720), each 2.57 x .43 of hbar c/r; both: the chance for a pair of
    quanta
    that pass within a femtometre"""
    each = 2.7 * 2.57 / (2 * PI)
    r = rh(BODY, ell) if MUT != "c11" else rh(BODY, ell) ** 2 / 1e-15
    return .2151 / each * 1e-15 / r * both


def hard(ell):
    """898's harsher sum: the whole rate laid on the spot itself"""
    t = 2.57 / (2 * PI)
    return 2 * 2 * 1.2020569 / PI ** 2 * t ** 3 * 3.7e-35 / rh(BODY, ell) ** 2


def c11():
    at = [solve(lambda m: soft(m, p) - .1, 1e-26, 1e-9) for p in (5e-6, 3e-5)]
    old = solve(lambda m: hard(m) - .1, 1e-22, 1e-6)
    ok = near(old, 4.7e-11, .05) and .8e-18 < at[0] < 1.2e-18 and 1.8e-16 < at[1] < 2.6e-16 and near(hard(OLD), .017,
        .05)
    return ok, "a tenth lost: %.1e m by the harsher sum; %.0e to %.0e m by the soft one; at 0.667 nm %.1e to %.1e" % (
        old, at[0], at[1], soft(OLD, 5e-6), soft(OLD, 3e-5))


def own_weight(kg=70.0):
    return solve(lambda m: energy(BODY, m) / C ** 2 - kg, 1e-12, 1e-3)


def small_from(n, x=.1):
    return LP * math.sqrt(2 * n * LN2 / PI ** 2) * x ** (-1.5 if MUT != "c12" else -1)


def c12():
    b, e = small_from(BODY), small_from(EXAMPLE)
    span = [math.log10(TOP / x) for x in (22.4 * LP, b)] + [math.log10(.9e-9 / b)]
    ok = near(b, 3.0e-20, .03) and near(e, 1.0e-26, .05) and near(own_weight(), 9.8e-9) and near(span[0], 28.5, .01)
    kg = [energy(BODY, x) / C ** 2 for x in (OLD, TOP, b)]
    ok = ok and near(kg[0], 171, .01) and near(kg[1], 6.8, .01) and near(kg[2], 4.8e5, .02)
    return ok, \
        "floors %.1e m for a body, %.1e for the example; %.1f powers of ten in all, %.1f if a body is to go, %.1f " \
        "with 850 as written; %.0f; %.1f; %.1e kg" % (b, e, *span, *kg)


def c13():
    out = []
    for v in (OLD, TOP, 1e-15):
        e4 = 4 * math.sqrt(HB * C ** 5 / G)
        r = math.sqrt(8 * G * v * e4 / (3 * PI * C ** 4))
        out.append(r / (HBC / heavy(v, 1.0 if MUT != "c13" else v / OLD)))
    return near(out[0], 1.08, .02) and near(out[1], out[0], 1e-6) and near(out[2], out[0], 1e-6), \
        "first hole over our plane's thickness: %s" % ", ".join("%.3f" % x for x in out)


def c14():
    t = HBC / (1.9e12 * EV)
    gap = lambda v: t * math.log(2 * v / t) if MUT != "c14" else t
    low = solve(lambda m: gap(m) - 2 * rh(BODY, m), 1e-18, 1e-6)
    wide = solve(lambda m: 10 * t - rh(BODY, m), 1e-18, 1e-6)
    ok = near(low, 6.7e-13, .03) and near(wide, 1.2e-12, .03) and near(gap(OLD) / rh(BODY, OLD), .285)
    s = lambda v: HBC / heavy(v) * math.log(2 * v * heavy(v) / HBC) / rh(BODY, v)
    ok = ok and max(s(10 ** x) for x in range(-20, -4)) < .01
    return ok, \
        "lightest heavy field: the holder's gap fits from %.1e m on, a hole ten times our plane's thickness from " \
        "%.1e; at strength one the gap fits everywhere" % (low, wide)


def turn(ell, kinds=106.75):
    """pitch today of the sky's own wave when its pace was one l: push's heat x with x^2 + 2x = 1"""
    x = math.sqrt(2) - 1
    t = (30 * x * push(ell) * HBC ** 3 / (PI ** 2 * kinds)) ** .25
    a = (3.909 / kinds) ** (1 / 3) * 2.7255 * 1.380649e-23 / t
    return a * C / (2 * PI * ell)


def c15():
    f = turn(OLD) * (1 if MUT != "c15" else 2 * PI)
    band = lambda hz: OLD * (f / hz) ** 2
    ok = near(f, 12.7e-3) and near(turn(TOP), 1.0e-4, .03) and near(band(1), 1.1e-13, .05)
    ok = ok and near(band(10), 1.1e-15, .05) and near(band(1000), 1.1e-19, .05)
    return ok, \
        "%.1f; %.2f mHz; LISA's 0.1 mHz to 1 Hz is l of %.1e to %.0e m, the ground's 10 to 1000 Hz %.0e to %.0e" % (
        f * 1e3, turn(TOP) * 1e3, band(1), band(1e-4), band(1000), band(10))


def c16():
    got = hashlib.sha256(open(PRE, "rb").read()).hexdigest()
    return got == (FIRST if MUT != "c16" else "0" * 64), "PRE-942.txt " + got[:8]


# ---------------------------------------------------------------- the joint sum, as PRE-942.txt has it
X = np.arange(math.log10(22.4 * LP), -3.99, .01)
ELL = 10 ** X


def cdf(z):
    return .5 * (1 + erf(z / math.sqrt(2)))


def roof(c, s):
    return 1 - cdf((X - math.log10(c)) / s)


def floor_(c, s):
    return cdf((X - math.log10(c)) / s)


def box(a, b):
    return ((X >= math.log10(a)) & (X <= math.log10(b))) * 1.0


def swing():
    """l goes as swing^1.95 over 1.5 um and ^1.5 under it (the table of INSIDE-702), the swing even in powers"""
    m = np.where(X >= math.log10(1.5e-6), 1 / 1.95, 1 / 1.5) * box(.215e-6, 10.7e-6)
    return m / m.max()


SPREAD = {"a": np.ones_like(X), "b": 10 ** (-4 / 3 * (X - X[0])), "c": 10 ** (X - X[-1])}


def ifs(f, trip, pions=True):
    p = lambda x: min(.9, x * f)
    n = None
    q, w, a, b = p(.02), p(.10), p(.05), p(.003)
    o = [[("", 1 - p(.03), n, n), ("nu", p(.03), roof(.6e-9, .2), n)],
         [("", 1 - q, n, n), ("count", q / 2, floor_(.74e-9, .1), n), ("count", q / 2, floor_(.15e-9, .1), n)],
         [("", 1 - w, n, n), ("depths", .6 * w, roof(.05e-9, .35), n), ("depths", .25 * w, roof(4e-9, .35), n),
          ("depths", .15 * w, roof(45e-9, .35), n)],
         [("", 1 - p(.10), n, n), ("one", p(.10), roof(.5e-6, .45), n)],
         [("", 1 - p(.01), n, n), ("holes", p(.01), roof(.4e-6, .7), n)],
         [("", 1 - a - b, n, n), ("light", a, n, swing()), ("one", b, n, box(12e-9, 26e-9))],
         [("", 1 - p(.005), n, n), ("one", p(.005), n, box(2e-9, 43e-9))],
         [("", 1 - p(.01), n, n), ("uv", p(.01), n, box(10e-9, 121e-9))]]
    if trip:
        if pions:
            o.append([("", .75, n, n), ("pions", .25, floor_(5e-11, .3), n)])
        o.append([("", .7, n, n), ("850", .3, roof(.9e-9, .36), n)])
    return o


def joint(spread, f=1.0, trip=False, strict=False, pions=True):
    base = np.exp(-.5 * ((ELL / 10.6e-6) ** 2) ** (2 if MUT != "joint" else .5))
    if trip:
        base = base * (X >= math.log10(3.0e-20))
    if strict:
        d = SPREAD[spread] * base
        return d / d.sum()
    out = np.zeros_like(X)
    for combo in itertools.product(*ifs(f, trip, pions)):
        names = [c[0] for c in combo]
        if "one" in names and "depths" in names:
            continue
        like, mark, w = base.copy(), None, 1.0
        for c in combo:
            w *= c[1]
            if c[2] is not None:
                like = like * c[2]
            if c[3] is not None:
                mark = c[3] if mark is None else mark * c[3]
        if (like if mark is None else like * mark).max() < .1:
            continue
        d = like * (SPREAD[spread] if mark is None else mark)
        out += w * d / d.sum()
    return out / out.sum()


CACHE = {}


def cut(spread, *a, **k):
    key = (spread, a, tuple(sorted(k.items())), MUT)
    if key not in CACHE:
        d = joint(spread, *a, **k)
        s = np.cumsum(d)
        CACHE[key] = [10 ** np.interp(p, s, X) for p in (.16, .5, .84)] + [d[X > math.log10(5e-6)].sum()]
    return CACHE[key]


def lots(v, *w, tol=.12):
    return all(near(x, y, tol) for x, y in zip(v, w))


def with_mut(name):
    def deco(f):
        def g():
            global MUT
            keep = MUT
            if MUT == f.__name__:
                MUT = name
            try:
                return f()
            finally:
                MUT = keep
        g.__name__ = f.__name__
        return g
    return deco


@with_mut("joint")
def c17():
    a, b, c = (cut(s, strict=True) for s in "abc")
    ok = lots(a, 1.3e-29, 6.2e-20, 3.0e-10) and lots(b, 4.0e-34, 5.9e-34, 1.4e-33) and lots(c, 1.8e-6, 5.7e-6, 1.0e-5)
    return ok, "a %s; b %s; c %s" % tuple("%.1e, %.1e, %.1e" % tuple(v[:3]) for v in (a, b, c))


@with_mut("joint")
def c18():
    r = {(s, f): cut(s, f) for s in "abc" for f in (1 / 3, 1, 3)}
    ok = lots(r["a", 1], 2.3e-29, 3.8e-19, 5.8e-9) and lots(r["b", 1], 4.1e-34, 6.3e-34, 2.2e-33) and \
        lots(r["c", 1], 2.1e-7, 3.9e-6, 9.4e-6) and lots(r["a", 3][1:3], 1.0e-17, 7.8e-8)
    return ok, "; ".join("%s x%.2g: %s" % (s, f, ", ".join("%.1e" % x for x in v[:3])) for (s, f), v in r.items())


@with_mut("joint")
def c19():
    r = {(s, m): cut(s, trip=True, strict=m) for s in "abc" for m in (True, False)}
    r["a", "soft"] = cut("a", trip=True, pions=False)
    ok = lots(r["a", True], 6.3e-18, 5.6e-13, 5.0e-8) and lots(r["a", False], 2.1e-17, 2.1e-11, 6.0e-8) and \
        lots(r["c", False], 4.8e-10, 1.3e-6, 8.2e-6) and lots(r["a", "soft"], 4.0e-18, 1.4e-13, 1.2e-8)
    return ok, "; ".join("%s %s: %s" % (s, m, ", ".join("%.1e" % x for x in v[:3])) for (s, m), v in r.items())


def verdict(trip):
    """PRE-942.txt, E"""
    v = {(s, f): cut(s, f, trip=trip) for s in "abc" for f in (1 / 3, 1, 3)}
    narrow = all(v[s, 1][2] / v[s, 1][0] < 10 for s in "abc")
    mids = [v[s, 1][1] for s in "abc"]
    agree = max(mids) / min(mids) < 3
    firm = all(max(v[s, f][1] / v[s, 1][1], v[s, 1][1] / v[s, f][1]) < 3 for s in "abc" for f in (1 / 3, 3))
    return narrow, agree, firm, math.log10(max(mids) / min(mids)), math.log10(v["a", 1][2] / v["a", 1][0]), \
        math.log10(v["a", 3][1] / v["a", 1 / 3][1])


def c20():
    a, b = verdict(False), verdict(True)
    ok = not any(a[:2]) and not any(b[:2]) and near(a[3], 27.8, .01) and near(a[4], 20.4, .01) and not a[2]
    ok = ok and near(b[3], 13.2, .03)
    if MUT == "c20":
        ok = all(a[:3])
    return ok, \
        "not determined; middles %.0f powers of ten apart (trip: %.0f); a's 68 in 100 %.1f wide; chances move it " \
        "%.1f" % (a[3], b[3], a[4], a[5])


@with_mut("joint")
def c21():
    p = [100 * cut(s)[3] for s in "abc"]
    return near(p[0], 1.6, .1) and near(p[1], .6, .15) and near(p[2], 42, .05), \
        "l over 5 um, in 100: a %.1f, b %.1f, c %.0f" % tuple(p)


SAID = (("ELL-DIRECT-890.md", "under 10.6 µm (68), 14.6 (95)"), ("CHECK-ELL-B-890.md", "0.9 nm in the middle"),
        ("ELL-JOINT-890.md", "98 roads"), ("FLOOR-898.md", "4.7e-31 m at strength one"),
        ("CHECK-SCALE-932.md", "this one (1.21)"), ("EDGES-845.md", "to 40 (stars pass too near planets)"),
        ("CHECK-NEAR-938.md", "0.28; 0.016 r"), ("ELL-QUANTUM-912.md", "35; 44 kinds"),
        ("INSIDE-702.md", "The swing ends at 1.37"), ("ELL-HOLES-890.md", "2e-9 a year"),
        ("SLIDE-934.md", "why our push is so small beside the walls'"), ("ELL-SKY-890.md", "12.7 mHz"),
        ("ELL-MATTER-890.md", "2e-15 m"), ("OWN-879.md", "at the largest ℓ it falls apart too often"),
        ("ELL-SOURCE-890.md", "of 45 plain blends of l_P and 88 μm seven hit the window"))


def flat(p):
    return " ".join(open(p, encoding="utf-8").read().replace("*", "").split())


def c22():
    miss = []
    for page, w in SAID:
        p = os.path.join(D68, page)
        if not os.path.exists(p):
            miss.append(page + " (not found)")
            continue
        if (w if MUT != "c22" else "never there") not in flat(p):
            miss.append(page)
    return not miss, "%d places of the record hold%s" % (len(SAID), "; missing: %s" % miss if miss else "")


def extra(ell, r):
    """how much harder gravity pulls at r, one plane, sides alike: 1 + (8/3 pi^2) sum of the bulk's waves (exact law)"""
    c = 8 / (3 * PI ** 2) * (1 if MUT != "c23" else 2)
    f = lambda m: c * (1 + m * r) * math.exp(-m * r) / (m * (jv(1, m * ell) ** 2 + yv(1, m * ell) ** 2))
    cuts = [x / r for x in (1e-9, .01, .1, 1, 5, 20, 60)]
    return sum(quad(f, p, q, limit=200)[0] for p, q in zip(cuts, cuts[1:]))


def c23():
    a, b, d = extra(TOP, 25e-6), extra(8.96e-6, 25e-6), extra(8.96e-6, 20e-6)
    return near(a, .191) and near(b, .150,
        .03), "harder pull at 25 um: %.3f at the roof, %.3f at 9.0 um; at 20 um %.3f" % (
        a, b, d)


ALL = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22, c23]


# ---------------------------------------------------------------- the page
FORBID = (r"bulk at rest", r"still bulk", r"static", r"motionless", r"undisturbed", r"\bquiet\b", r"[Nn]obody has "
    r"tested")


def row(s):
    """one line of the page's table in section 3"""
    f = lambda v: re.sub(r"e([-+])0", r"e\1", "%.0e" % v)
    x, y, z = cut(s, strict=True), cut(s), cut(s, trip=True)
    return "| %s; %s; %s | %s; **%s**; %s | %s; **%s**; %s |" % tuple(f(v) for q in (x, y, z) for v in q[:3])


def phrases():
    return ["377 sets", "nine fix ℓ", "7.2 times apart", "2.9, 0.40, 0.055 μm", "56 plain ties", "none falls",
            "10.7 μm", "9.0 μm", "2e16 to 8e16", "1.3e19 to 4.9e19", "3e4; 2e5", "1 in 1,600; 14,400", "10.4; 12.0",
            "1.9; 2.1 times", "2.4e11; 1.8e13", "1e-18 to 2e-16 m", "3.0e-20 m", "14.5 powers of ten", "28.5 powers "
                "of ten",
            "10.5", "1.08", "7e-13 m", "1e-13 m", "1e-19 to 1e-15 m",
            "18 powers wide, 20.4", "28 powers of ten", "13 if the trip works", "gravity pulls 15 in 100 (11 to 19 "
                "*(Q2)*) harder at 25",
            "1.5; 0.6; 42 in 100", "74e57ac7"] + [row(s) for s in "abc"]


def words():
    t = open(PAGE, encoding="utf-8").read()
    one = re.sub(r"\s+", " ", t)
    bad = [p for p in phrases() if re.sub(r"\s+", " ", p) not in one]
    lines = t.rstrip("\n").split("\n")
    long_ = [i for i, s in enumerate(lines, 1) if len(s) > 121 and not s.startswith("|")]
    last = t[t.index("**For M, in plain words.**"):]
    n = len(last.split()) - 5
    f = [p for p in FORBID if re.search(p, t)]
    print("%d phrases from the sums, %d not on the page%s" % (len(phrases()), len(bad),
        "".join("\n  " + b for b in bad)))
    print("%d lines; too long: %s; words for M: %d; forbidden: %s" % (len(lines), long_, n, f))
    return bool(bad or long_ or len(lines) > 175 or n > 150 or f)


LEAN = os.path.join(HERE, "Length942.lean")
BREAKS = (("2 * (p * p) * (l * (a * a * a)) = 15 * (g * g * g * (g * g * g))",
           "2 * (p * p) * (l * (a * a)) = 15 * (g * g * g * (g * g * g))"),
          ("Tie p (s * s * s * l) (s * a) (s * g) := by", "Tie p (s * s * l) (s * a) (s * g) := by"),
          ("(pos : 0 < l) (h : Tie p l a g) (k : Law a g) :", "(pos : 0 ≤ l) (h : Tie p l a g) (k : Law a g) :"),
          ("(w' : a' = k * g')", "(w' : a' = a')"),
          ("(2 * p + 3 * q) * (2 * p + 3 * q) = 1", "(2 * p + 2 * q) * (2 * p + 2 * q) = 1"),
          ("(h2 : t * t = d * l)", "(h2 : t * t * t = d * l)"), ("(h : roof < floor)", "(h : roof ≤ floor)"))


def lean():
    exe = "/root/sci/bin/lean/lean"
    src = open(LEAN, encoding="utf-8").read()

    def run(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.lean")
            open(p, "w", encoding="utf-8").write(s)
            r = subprocess.run([exe, p], capture_output=True, text=True, timeout=50)
            return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout
    ok = run(src)
    n = 0
    for old, new in BREAKS:
        assert src.count(old) >= 1, old
        n += not run(src.replace(old, new, 1))
    print("Lean passes: %s; broken copies refused: %d of %d" % (ok, n, len(BREAKS)))
    return not (ok and n == len(BREAKS))


CLAIMS = """
t01|stretch grain and walls s times and l s^3 times: our gravity and every plain number of the bulk by itself
stay|-|exact|638's shape; Lean stretch, blind, no_value; c01
t02|so no law about the bulk by itself fixes l; what fixes it: l over a wall's reach, with the wall's reach in
grains|-|exact|Lean fixed_by_two; our plane's part in the pull (1 in 1e33 or less) left out, READ SCALE-932, 3
t03|free numbers: l, a wall's reach, the heavy field's strength, the light field's swing|4|exact|c02; READ
ELL-SOURCE-890, 2
t04|sets of up to three of the record's 13 words tried; sets that fix l|377; 9 (6 single words, 3 pairs)|exact
count|c03; the choice of the 13 is mine
t05|665's light field is the dark energy, swing at its end|10.7 um at the top; 9.0 um a quarter turn out|computed;
two things put in by hand|c10; READ INSIDE-702
t06|strength one, our plane's step is the dark energy|12 to 26 nm|computed; its sign came out wrong|c03; READ
ELL-SKY-890, 3
t07|one bit to the least pixel, and bend length = grain|no l; 1.21 against 1 for one amount|exact|READ CHECK-SCALE-932, 3
t08|one bit, four counts, even d(n), a pixel in our own bulk: a ladder|2.9; 0.40; 0.055 um, 7.2 apart|computed on a
test law|c04; Lean rung; 912, 932, 691
t09|four words that leave nothing free|l = 9.0 um; 15 in 100 harder pull at 25 um|computed|c02, c03, c23
t10|plain ties of the bulk's four other lengths to 14 known lengths|56; none between 3e-20 m and the roof|computed,
walls at 3 l5|c05
t11|roof|10.6 um (68), 14.6 (95)|READ, measured|ELL-DIRECT-890
t12|floor on paper: bulk of five gently bent|3.6e-34 m|exact, its 1 in 100 a choice|READ FLOOR-898
t13|trip: a hole's last part on MB|4.7e-31 m|a mark of ours|READ CHECK-SCALE-932
t14|trip: a body's hole at the small end, as worked; the example's|3.0e-20; 1.0e-26 m|exact for r = l/10|c12; READ
FLOOR-898
t15|trip: a tenth of the README's light lost to pions|under 1e-18 to 2e-16 m, not under 0.05 nm|estimate, one
hand|c11; the cross-section READ in mouth_held.py
t16|trip: along the lines, fixed or grown hole, glow against feed|no l asked|exact on the lanes' law|READ GROW-940
(draft), CHECK-EDGE-850
t17|the grown way's first hole over our plane's thickness|1.08 at every l|exact at strength one|c13; Lean first_hole
t18|trip: 850 as we wrote it|under 0.9 nm (0.2 to 3)|estimate|READ CHECK-ELL-B-890, 5
t19|trip: the copy made of the README's own E|under 9.8 nm, or a floor if the body pays|computed; an if|c12; READ
ELL-INDEX-890
t20|trip: c(n)'s holder at the lightest heavy field|over 7e-13 m; no l asked at strength one|computed on a lead|c14;
READ CHECK-NEAR-938, 3
t21|left if the trip works as worked; with 850 as written|14.5; 10.5 powers of ten|computed|c12
t22|wanting the trip is no evidence for l|-|premise, 441|-
t23|joint sum, even in powers of ten, with my chances|2e-29; 4e-19; 6e-9 m|computed on my chances|c18; PRE-942.txt
t24|the same, nothing makes it long|4e-34; 6e-34; 2e-33 m|computed on my chances|c18
t25|the same, even in length|2e-7; 4e-6; 9e-6 m|computed on my chances|c18
t26|the rule: determined?|no; middles 28 powers of ten apart, 13 with the trip|computed|c20
t27|three times my chances or a third move the first middle by|2 powers of ten|computed|c20
t28|what is left of the pull|1 in 1e33 to 2e34; 5e38 to 7e39|exact|c06
t29|a wall pushes harder than our plane by|2e16 to 8e16; 1.3e19 to 4.9e19|exact|c06
t30|the heavy field's weight under the bulk's own scale by|3e4; 2e5|exact at strength one|c06; READ ONELENGTH-935, 3
t31|self-tuning is flat for any value of the push, so at every l|no number|READ|hep-th/0001197, p. 4; hep-th/0004133,
p. 1
t32|lines asked, l as lines^(9/4); one to one|2.4e11; 1.8e13 and 5e25; 8e29|computed on READ|c09; hep-th/0505160, p.
14; hep-th/0004134, p. 1
t33|a field driven to the edge by early growth|10.7; 9.0 um if it is the light field|READ, then an if|2105.08617, p.
5; c10
t34|a force that grows strong slowly: 1 in 100 of it moves l|1.9; 2.1 times|computed|c07; hep-ph/9907447, p. 3
t35|a force grows by logs in four directions only|-|deduced|counting powers
t36|who can ask feels no l under a metre; gravity as weak as ours by an even chance for the pull|1 in 1,600;
14,400|estimate|c08; the 40 and 120 READ EDGES-845
t37|hum of our sky's turn: LISA; the ground|1e-13 m to the roof; 1e-19 to 1e-15 m|computed, if something was violent
then|c15; READ ELL-SKY-890, 2
t38|a hum hides growth in its pitch unless its tails are resolved|-|READ|2612.23430, p. 1
t39|chance that l is over 5 um|1.5; 0.6; 42 in 100|computed on my chances|c21
t40|lensing in infrared and ultraviolet still allows|100 times all the dark matter|READ|2609.05610, p. 1; 2611.38983,
p. 1
t41|fading neutrinos lift the sky's limit to|0.23 eV (95)|READ|2601.04312, p. 1
t42|one jet and nothing, two flat depths: now; LHC's end; 100 TeV|11.2; 12.5; 22 TeV|READ|2610.36107, p. 1
"""


def table():
    rows = [r.split("|") for r in CLAIMS.strip().split("\n")]
    assert all(len(r) == 5 for r in rows)
    with open(os.path.join(os.path.dirname(PAGE), "LENGTH-942.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "claim", "value", "how_sure", "basis"])
        w.writerows(rows)
    print("%d claims written" % len(rows))
    return False


def main():
    global MUT
    if "--table" in sys.argv:
        return table()
    if "--words" in sys.argv:
        return words()
    if "--lean" in sys.argv:
        return lean()
    if "--mutants" in sys.argv:
        got = 0
        for f in ALL:
            MUT = f.__name__
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                caught = True
            got += caught
            print(f.__name__, "caught" if caught else "MISSED")
        MUT = ""
        print("%d of %d broken copies caught" % (got, len(ALL)))
        return got != len(ALL)
    good = 0
    for f in ALL:
        ok, s = f()
        good += ok
        print("ok  " if ok else "FAIL", f.__name__, s)
    print("%d of %d" % (good, len(ALL)))
    return good != len(ALL)


if __name__ == "__main__":
    sys.exit(int(bool(main())))
