#!/usr/bin/env python3
"""fields_885.py -- item 885: what the fields of the record demand of, forbid to and suggest about a light of the count.

  f1   exact: the sums of the forces with the count, with and without the neutrino's other hand; gravity's own sum
  f2   exact: the hot rule leaves one mix of heavies and lights alone: the count; so do the weak force's sums
  f3   exact: which poles may carry a step of the count; how many of 13 force fields two kinds of pole hold
  f4   exact: a field with a height law can't carry the count: the heavy field, the light field, the six copies
  f5   exact: a colourless bunch of whole spin, made of known kinds and hands, has an even count
  f6   computed: the three lights that are held: strength at our plane's own scale, width, own strength in the bulk
  f7   computed: the candidate as one more of either family, against the limit
  f8   computed: own strength times own room, in the bulk's grains: the family's, and the candidate's at the limit
  f9   exact: a light's unrest against gravity's: 13/128, 27/128; with a leak the balance factors
  f10  computed on 702's inside: a whole light of the count beside the six copies: leaks and the longest l
  f11  computed on the same: M's field of 649 taken as a light: what it leaves over
  f12  estimate: broken on our plane alone: the value it takes against stars, over what our plane's push is
  f13  computed, estimate: broken in the whole bulk: value, reach, touch against the weak force, energy
  f14  computed: gravity's least strength, on a plane and with the hand as the bearer in the bulk
  f15  exact: closed net with a filling that takes the count by k: solvable just when the sum is a multiple of k
  f16  estimate: could the light field have sorted matter from opposites?
  f17  exact: the Higgs carries no count; charge and count mix through the known kinds
  f18  estimate: heat of three hands; how hot a start fills them if the bulk's light is broken
  f19  exact: held matter has no sharp step of hidden motion: gravity's own light can't count it
Own code but for f10, f11, which load the record's inside_alike.py by path (702).
python3 -B fields_885.py [--selftest | --mutants | --table]
"""
import csv
import itertools
import math
import os
import sys
import time
from fractions import Fraction as F

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
LEM = os.environ.get("LEMMAS", HERE)
MUT = ""
HC = 1.973269804e-16                                              # GeV m
MPL = 2.435323e18                                                 # GeV, reduced
MU = 0.93149410                                                   # GeV
AG = MU ** 2 / (8 * math.pi * MPL ** 2)                           # G m_u^2 / (hbar c)
GLIM = 1.07e-25                                                   # READ in the record (2507.02723): count on count
ELL = (0.667e-9, 10.607e-6)
HEAVY = (1.1e6, 8.9e3)                                            # GeV, strength one (659, READ)
PUSH = (1.33e6, 1.05e4)                                           # GeV, fourth root of the push (778, READ)
FOOT = (82, 73)                                                   # (BULK649-857, READ)
STAR = 8e13                                                       # of gravity: small supernovae at best (866, READ)
ROWS = []


def mu(n):
    return MUT == n


def row(what, a, b, unit, how, chk):
    ROWS.append((what, a, b, unit, how, chk))


def bulk(i):
    ell = ELL[i] / HC
    return (MPL ** 2 / ell) ** (1 / 3), ell                       # M5 (reduced), l in 1/GeV


def over(g2):
    return g2 / (4 * math.pi) / AG


# ------------------------------------------------------------------------------------------------ kinds, exact
# name, colours, weak members, Y, heavies, lights, colour index (0, 1): all as left-handed kinds
KINDS = [("Q", 3, 2, F(1, 6), F(1, 3), 0), ("u^c", 3, 1, F(-2, 3), F(-1, 3), 0), ("d^c", 3, 1, F(1, 3), F(-1, 3), 0),
         ("L", 1, 2, F(-1, 2), 0, 1), ("e^c", 1, 1, F(1), 0, -1), ("hand^c", 1, 1, F(0), 0, -1)]


def sums(charge, hand=True):
    s = dict.fromkeys(("cube", "gravity", "XXY", "XYY", "weak", "colour"), F(0))
    for n, c, w, y, b, l in KINDS:
        if n == "hand^c" and not hand:
            continue
        x, d = charge(b, l), c * w
        s["cube"] += d * x ** 3
        s["gravity"] += d * x
        s["XXY"] += d * x * x * y
        s["XYY"] += d * x * y * y
        s["weak"] += (c * x if w == 2 else 0)
        s["colour"] += (w * x if c == 3 else 0)
    return {k: 3 * v for k, v in s.items()}                       # three families


def f1():
    count = (lambda b, l: b - l) if not mu("f1") else (lambda b, l: b + l)
    w, o = sums(count), sums(count, False)
    ok = not any(w.values()) and o["gravity"] == -3 and o["cube"] == -3 and \
        not any(o[k] for k in ("XXY", "XYY", "weak", "colour"))
    row("the count's sums with the hand: colour, weak, light twice, itself, gravity", 0, 0, "", "exact", "f1")
    row("the same without the hand: itself; gravity", int(o["cube"]), int(o["gravity"]), "short by", "exact", "f1")
    return ok, "count's sums with the hand %s; without it only itself and gravity fail, by %s and %s" % (
        [str(v) for v in w.values()], o["cube"], o["gravity"])


def f2():
    a, b = sp.symbols("a b")
    hot = 3 * 3 * a * sp.Rational(1, 3) * 1 + 3 * b               # nine quarks (count of heavies 1/3 each), three lights
    if mu("f2"):
        hot = 3 * a - 3 * b
    s = {k: sums(lambda x, l: x) [k] for k in ("weak", "XYY")}, {k: sums(lambda x, l: l)[k] for k in ("weak", "XYY")}
    weak = a * sp.Rational(str(s[0]["weak"])) + b * sp.Rational(str(s[1]["weak"]))
    r1, r2 = sp.solve(hot, b)[0], sp.solve(weak, b)[0]
    return r1 == -a and r2 == -a, "of a x heavies + b x lights the hot rule keeps b = %s, " \
        "the weak force's sums b = %s" % (
        r1, r2)


# ------------------------------------------------------------------------------------------------ poles and fillings
def pole_ok(p, c, tri, half):
    """p steps of Y's magnetism (light's), c of the count's; colour flux tri/3, weak flux half/2"""
    out = []
    for n, col, w, y, b, l in KINDS:
        x = F(b) - F(l)
        sgn = {"Q": 1, "u^c": -1, "d^c": -1}.get(n, 0)
        for t in ((1, -1) if w == 2 else (0,)):
            out.append(sgn * F(tri, 3) + t * F(half, 2) + y * p + x * c)
    return all(v.denominator == 1 for v in out)


def gens():
    s = [np.array(m, complex) / 2 for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    g3 = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for c in (1, -1j):
            m = np.zeros((3, 3), complex)
            m[i, j], m[j, i] = c, np.conj(c)
            g3.append(m / 2)
    g3 += [np.diag(d).astype(complex) / 2 for d in ((1, -1, 0), (1, 1, -2))]
    return g3, s


def held(kinds, seed=5):
    """kinds: (p, c, colour, weak); values lie at random.  How many of the 13, and is the loose one just the count's?"""
    g3, g2 = gens()
    rng, cols = np.random.default_rng(seed), []
    phis = [rng.normal(size=(col, w)) + 1j * rng.normal(size=(col, w)) for p, c, col, w in kinds]
    for a in range(13):
        v = []
        for (p, c, col, w), f in zip(kinds, phis):
            if a < 8:
                d = g3[a] @ f if col == 3 else 0 * f
            elif a < 11:
                d = f @ g2[a - 8].T if w == 2 else 0 * f
            else:
                d = (p if a == 11 else c) * f
            v.append(np.concatenate([(1j * d).real.ravel(), (1j * d).imag.ravel()]))
        cols.append(np.concatenate(v))
    m = np.array(cols).T
    u, s, vt = np.linalg.svd(m)
    n = int((s > 1e-9 * s[0]).sum())
    loose = vt[n:]
    pure = n == 12 and abs(abs(loose[0][12]) - 1) < 1e-9
    return n, pure


def kind(p, c):
    tri = next(t for t in (0, 1, 2) if pole_ok(p, c, t, p % 2))
    return p, c, (3 if tri else 1), (2 if p % 2 else 1)


def f3():
    least = kind(1, 0), kind(0, 1), kind(1, 1)
    form = all((kind(p, c)[2] == 1) == ((p - c) % 3 == 0) for p in range(7) for c in range(7))
    same = held([kind(1, 0), kind(1, 0)])
    one = {(p, c): held([kind(1, 0), kind(p, c)])[0] for p in range(1, 5) for c in range(0, 5)}
    if mu("f3"):
        one[1, 3] = 12
    full = sorted(k for k, v in one.items() if v == 13)
    ok = least == ((1, 0, 3, 2), (0, 1, 3, 1), (1, 1, 1, 2)) and form and same == (12, True) and \
        one[1, 3] == 13 and all(one[p, 0] <= 12 for p in range(1, 5))
    row("force fields held by two kinds of pole, neither with a step of the count", same[0], same[0], "of "
        "13", "exact", "f3")
    row("the same, one kind with three steps of the count beside light's one", one[1, 3], one[1, 3], "of "
        "13", "exact", "f3")
    return ok, "poles (light's steps, count's: colour, weak): %s; two alike hold %d of 13 and leave just the count's; " \
        "all 13 are held beside the least pole by %s" % (least, same[0], full)


def f4():
    u, al, th = sp.symbols("u alpha theta", real=True)
    heavy, light = sp.cos(u) ** 2, (1 - sp.cos(6 * th)) / 2
    if mu("f4"):
        heavy = sp.Integer(1)
    dh, dl = sp.diff(heavy, u), sp.diff(light, th)

    def leaks(v):
        return sorted(math.cos(v / 6 + k * math.pi / 3) for k in range(6))
    gap = [min(b - a for a, b in zip(q, q[1:])) for q in (leaks(0.0), leaks(math.pi / 2))]
    ok = sp.simplify(dh) != 0 and sp.simplify(dl) != 0 and gap[0] < 1e-12 and gap[1] > .1
    row("least difference between two of the six leaks, a quarter turn out", gap[1], gap[1], "swings", "exact", "f4")
    return ok, "slopes of the two height laws %s, %s: not nought, so no turn of the angle is free; six leaks apart " \
    "by at " \
        "least %.2f swings today, by %.0f at rest" % (sp.simplify(dh), sp.simplify(dl), gap[1], gap[0])


def f5():
    fer = [(3 * (F(b) - F(l)), {"Q": 1, "u^c": -1, "d^c": -1}.get(n, 0)) for n, c, w, y, b, l in KINDS]
    fer += [(-x, -t) for x, t in fer]
    kinds, bad, seen = sorted(set(fer)), 0, set()
    for n in (2, 4, 6, 8):
        for q in itertools.combinations_with_replacement(kinds, n):
            if sum(t for _, t in q) % 3 == 0:                     # can be colourless
                c = sum(x for x, _ in q) / 3
                seen.add(c)
                bad += c.denominator != 1 or c % 2 != 0
    if mu("f5"):
        bad += 1
    odd = all(x % 2 == 1 for x, _ in kinds)
    return bad == 0 and odd and {2, 4,
        6} <= seen, "3 x count is odd for every kind of half spin: %s; colourless bunches " \
        "of 2 to 8 have counts %s, none odd" % (odd, sorted(int(c) for c in seen if c >= 0))


# ------------------------------------------------------------------------------------------------ strengths
def lights(m):
    t = math.log(m / 91.19) / (2 * math.pi)                       # one loop; start values recalled
    a1, a2, a3 = 59.0 - 41 / 10 * t, 29.6 + 19 / 6 * t, 8.47 + 7 * t
    ay = a1 * 5 / 3
    return {"Y": ay, "weak": a2, "strong": a3, "light": ay + a2}


def f6():
    out = []
    for i in (0, 1):
        a, (m5, ell) = lights(HEAVY[i]), bulk(i)
        w = 2 / HEAVY[i]                                          # cos^2 law: the room is 2 t (675, 659)
        own = {k: 4 * math.pi / v * w * m5 for k, v in a.items()}
        out.append((a, w * HC, own))
        for k in a:
            ROWS.append(("1/strength of %s at our plane's scale, %s l" % (k, ("smallest", "largest")[i]), a[k], own[k],
                         "own strength in the bulk's grains beside it", "computed", "f6"))
    r = [max(o[0][k] for k in ("Y", "weak", "strong")) / min(o[0][k] for k in ("Y", "weak", "strong")) for o in out]
    if mu("f6"):
        r[0] = 40
    row("room of the held lights in our plane", out[0][1], out[1][1], "m", "computed", "f6")
    return max(r) < 10, "1/strengths %s; %s: within a factor %.1f; %.1f; room %.1e; %.1e m" % (
        *[{k: round(v, 1) for k, v in o[0].items()} for o in out], *r, out[0][1], out[1][1])


def f7():
    out = []
    for i in (0, 1):
        a, (m5, ell) = lights(HEAVY[i]), bulk(i)
        home = [over(4 * math.pi / a[k]) for k in ("Y", "strong")]
        spread = over(4 * math.pi / a["Y"] * (2 / HEAVY[i]) / (2 * FOOT[i] * ell))
        grain = over(1 / (m5 * ell))
        out.append((home, spread, grain))
    lim = over(GLIM ** 2)
    if mu("f7"):
        lim = 1e30
    row("the candidate held as light is, strength of Y to strong", "%.0e to %.0e" % tuple(out[0][0]),
        "%.0e to %.0e" % tuple(out[1][0]), "of gravity", "computed", "f7")
    row("the candidate loose, with Y's own strength, over the whole depth", out[0][1], out[1][1], "of "
        "gravity", "computed", "f7")
    row("the candidate loose, strength one at the bulk's own scale, over one l", out[0][2], out[1][2], "of gravity",
        "computed (866 has it)", "f7")
    row("the limit", lim, lim, "of gravity", "READ", "f7")
    ok = 1.5e-13 < lim < 1.7e-13 and all(o[1] / lim > 1e30 and o[2] / lim > 1e29 for o in out)
    return ok, "held: %s of gravity; loose with Y's own strength %.0e; %.0e; at the grain's %.0e; %.0e; limit %.1e, " \
    "so " \
        "over it by %.0e; %.0e at least" % (["%.0e to %.0e" % tuple(o[0]) for o in out], out[0][1], out[1][1], out[0][2],
                                           out[1][2], lim, min(out[0][0][0], *out[0][1:]) / lim, min(out[1][0][0],
                                               *out[1][1:]) / lim)


def f8():
    fam, cand = [], []
    for i in (0, 1):
        a, (m5, ell) = lights(HEAVY[i]), bulk(i)
        fam.append([4 * math.pi / a[k] * 2 for k in ("Y", "weak", "strong")])          # strength x room x own scale (M)
        cand.append(GLIM ** 2 * ell * m5 * (1 if not mu("f8") else 1e30))
    row("strength x room x own scale: the three held lights", min(fam[0]), max(fam[1]), "", "computed", "f8")
    row("the same for a whole light of the count at the limit, room one l", cand[0], cand[1], "", "computed", "f8")
    ok = min(map(min, fam)) > .1 and max(map(max, fam)) < 5 and max(cand) < 1e-29
    return ok, "strength x room x own scale: held lights %.2f to %.1f, gravity 1; " \
        "the count's light, whole, at most %.0e; %.0e" % (
        min(map(min, fam)), max(map(max, fam)), *cand)


# ------------------------------------------------------------------------------------------------ the dark energy's
# balance
def logterm(n0, shift):
    """-128 x the x^-4 term of ln of the condition K_(n-1) + shift/x K_n, for one part"""
    y = sp.symbols("y")

    def ser(n):
        t = s = sp.Integer(1)
        for k in range(1, 6):
            t = t * (4 * n ** 2 - (2 * k - 1) ** 2) * y / (8 * k)
            s += t
        return s
    whole = ser(sp.Integer(n0) - 1) + shift * y * ser(sp.Integer(n0)) if shift is not None else ser(sp.Integer(n0))
    return sp.expand(-128 * sp.series(sp.log(whole), y, 0, 5).removeO().coeff(y, 4))


def f9():
    b = sp.symbols("b")
    grav, odd_g = logterm(2, sp.Integer(0)), logterm(2, None)     # K1; K2
    lig, odd_l = logterm(1, b), logterm(1, None)                  # K0 + b K1/x; K1
    if mu("f9"):
        lig = lig + 1
    one = sp.factor(5 * grav + 3 * lig)
    both = 5 * (grav + odd_g), 3 * (lig.subs(b, 0) + odd_l)
    ok = grav == 27 and lig.subs(b, 0) == -13 and sp.expand(one - 48 * (b - 2) * (2 * b ** 3 -
        1)) == 0 and both == (-90, 42)
    row("running of gravity's waves, both kinds; of one whole light", *map(int, both), "/128", "exact", "f9")
    return ok, "gravity %s, a whole light %s to a part (/128); one light with a leak b beside gravity, waves alike " \
    "on both " \
        "sides: %s; both kinds of wave: gravity %s, light %s" % (grav, lig.subs(b, 0), one, *both)


CACHE = {}


def inside():
    if not CACHE:
        sys.path.insert(0, LEM)
        import inside_alike as ia
        ei = ia.ei
        g, v = ia.order4((-1.5, 3.75, 0)), ia.order4((-.5, .75, 0))
        a = np.array([[h ** i * m ** j for i, j in ei.MON] for h, m in ei.PTS])
        CACHE.update(ia=ia, g=g, v=v, poly=np.linalg.lstsq(a, np.array([ia.order4(p) for p in ei.PTS]), rcond=None)[0])
    return CACHE["ia"], CACHE["g"], CACHE["v"], CACHE["poly"]


def f10():
    ia, g, v, poly = inside()
    out = {}
    for n in (0, 1):
        both = [6 * g[2] + 3 * n * v[2], 6 * g[3] + 3 * n * v[3] * (1 if not mu("f10") else -40)]
        e = ia.end(poly, both, 1, 0.0, (.83, .85))
        rows = ia.solve(1.2, poly, both, np.linspace(.3, 1.8, 61))
        b, m = rows[-1] if rows else (float("nan"), float("nan"))
        out[n] = e[4], b + 1.5, m - 3.75, ia.length(ia.height(b, 1.2, m)) if rows else float("nan"), e[6]
    ok = abs(out[0][0] - 10.66) < .02 and abs(out[0][3] - 7.8) < .1 and out[0][4] < 1e-8 and out[1][4] < 1e-8 and \
        10.9 < out[1][0] < 11.05 and abs(v[3] * 128 + 14) < 1e-6
    row("longest l by the six copies, um: without; with a whole light of the "
        "count", out[0][0], out[1][0], "um", "computed", "f10")
    row("mean leak at a swing of 1.2: without; with it", out[0][1], out[1][1], "", "computed", "f10")
    row("l at a swing of 1.2: without; with it", out[0][3], out[1][3], "um", "computed", "f10")
    return ok, "longest l %.2f um without, %.2f with it; at a swing of 1.2 mean leak %.3f, %.3f, l %.2f, %.2f um" % (
        out[0][0], out[1][0], out[0][1], out[1][1], out[0][3], out[1][3])


def f11():
    from scipy.optimize import brentq
    ia, g, v, poly = inside()

    def left(h, one):
        c = ia.copies([h], .75, poly)
        base = (5 * g[0], 5 * g[1]) if one else (5 * g[2] + 3 * (v[2] - v[0]), 5 * g[3] + 3 * (v[3] - v[1]))
        return base[0] + 3 * c[0], base[1] + 3 * c[1]
    out = {}
    for one in (True, False):
        r, hs = [], np.linspace(-.4871, 3, 90)
        for p, q in zip(hs, hs[1:]):
            if left(p, one)[1] * left(q, one)[1] < 0:
                h = brentq(lambda x: left(x, one)[1], p, q)
                r.append((h + .5, left(h, one)[0]))
        out[one] = r
    if mu("f11"):
        out[False] = [(b, -c) for b, c in out[False]]
    ell = [ia.LONG * (c / 16 / math.pi ** 2) ** .25 if c > 0 else None for _, c in out[True]]
    ok = [round(b, 3) for b, _ in out[True]] == [.794, 2.0] and len(out[False]) == 1 and out[False][0][1] < -1 and \
        20 < ell[0] < 25 and ell[1] is None
    row("649's field as a light: leak; what is left over (window: 0 to "
        "0.033)", out[False][0][0], out[False][0][1], "", "computed", "f11")
    row("the same with half of the waves counted: leak; l", out[True][0][0], ell[0], "um", "computed", "f11")
    return ok, "waves of both kinds: leak %.2f, left over %.2f, the wrong sign; half of them, as 649 counted: leaks " \
    "%.3f, %.2f, " \
        "l %.1f um or none" % (*out[False][0], out[True][0][0], out[True][1][0], ell[0])


# ------------------------------------------------------------------------------------------------ broken shapes
def f12():
    lim, w, out = STAR * AG * 4 * math.pi, .1, []                 # GeV: three times a young star's heat of 30 MeV
    for i in (0, 1):
        g5 = 1 / bulk(i)[0]                                       # strength one at the bulk's scale
        whole = g5 * w / math.pi / lim
        need = (4 * w ** 3 / (3 * math.pi * g5 * lim)) ** .25     # w^2 A^2 / 2 on the plane
        v = need / (math.sqrt(2) * 4)                             # a value that takes the count by fours
        out.append((whole, v, v / PUSH[i] * (1 if not mu("f12") else 1e-6)))
    p = math.log(out[1][2] / out[0][2]) / math.log(ELL[1] / ELL[0])
    at = ELL[0] * out[0][2] ** (-1 / p)
    row("a whole light of strength one in the bulk: what young stars lose, over the "
        "limit", out[0][0], out[1][0], "times", "estimate", "f12")
    row("broken on our plane alone: value asked (by fours)", out[0][1], out[1][1], "GeV", "estimate", "f12")
    row("the same over the fourth root of our plane's push", out[0][2], out[1][2], "times", "estimate", "f12")
    return out[0][2] > 1 and out[1][2] > 50 and at < ELL[0], "stars lose %.0e; %.0e times too much to a whole one; " \
    "broken on our " \
        "plane alone it takes a value of %.0e; %.0e GeV, %.1f; %.0f times our plane's own scale " \
        "(level at l = %.0e m)" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], at)


def f13():
    m, out = .443, []                                            
        # GeV: where the small supernovae's band ends (866, READ)
    for i in (0, 1):
        m5, ell = bulk(i)
        g5 = 1 / m5
        val = (m * m / (2 * 16 * g5)) ** (1 / 3)                  # a five-dimensional value, by fours, as an energy
        touch = g5 / (2 * m)                                      # on our plane, count on count, close to rest
        if mu("f13"):
            touch *= 1e6
        deep = m * m * val ** 3 / 4 / (6 * m5 ** 3 / ell ** 2)
        out.append((val, touch, touch / 1.166e-5, touch / (1 / 7000. ** 2), deep))
    row("broken in the whole bulk: value of the filling", out[0][0], out[1][0], "GeV", "computed", "f13")
    row("its touch on our plane, over the weak force's", out[0][2], out[1][2], "", "computed", "f13")
    row("the same over what colliders allow (7 TeV, recalled)", out[0][3], out[1][3], "", "computed", "f13")
    row("depth of the filling's energy over the bulk's constant", out[0][4], out[1][4], "", "estimate", "f13")
    row("reach", HC / m, HC / m, "m", "computed", "f13")
    return out[0][3] < .1 and out[1][3] < .5, "quantum over 0.44 GeV, reach %.2f fm; filling's value %.0f; %.0f " \
    "GeV; touch %.0e; %.0e " \
        "of the weak force's, %.0e; %.0e of the colliders' limit; its energy %.0e; %.1f of the bulk's constant" % (
            HC / m * 1e15, out[0][0], out[1][0], out[0][2], out[1][2], out[0][3], out[1][3], out[0][4], out[1][4])


def f14():
    on = math.sqrt(2) * GLIM * MPL * 1e9                          # eV: heaviest bearer, four dimensions
    low = [(m / on) ** 2 * over(GLIM ** 2) for m in (.05, .009)]
    deep = [math.sqrt(1.5 * 2 * FOOT[i]) * GLIM * MPL * 1e9 for i in (0, 1)]      # five, room: the depth to its foot
    if mu("f14"):
        low[0] = 1
    row("least strength if gravity is the weakest: lightest bearer 0.05; 0.009 eV", low[0], low[1], "of "
        "gravity", "computed", "f14")
    row("heaviest hand that may be the bearer in the bulk, at the limit", deep[0], deep[1], "eV", "computed", "f14")
    ok = 2e-21 < low[0] < 4e-21 and 360 < on < 380 and all(1.3e3 < d < 1e4 for d in deep)
    return ok, "bearer on a plane under %.0f eV; least strength %.1e (0.05 eV), %.1e (0.009 eV) of gravity; in the " \
    "bulk the hand can " \
        "be the bearer up to %.0f; %.0f eV, and it starts at 1,300" % (on, *low, *deep)


def f15():
    bad = 0
    for k in (2, 3, 4):
        for q in itertools.product(range(-2, 3), repeat=4):      
            # four places on a closed ring; filling may give k x n each
            total = sum(q)
            can = any(total + k * n == 0 for n in range(-9, 10)) 
                # lines on a ring exist just when what they end on adds to 0
            if mu("f15"):
                can = total == 0
            bad += can != (total % k == 0)
    m = np.array([[1 if j == i else -1 if j == (i - 1) % 4 else 0 for j in range(4)] for i in range(4)])
    rank = np.linalg.matrix_rank(m)
    return bad == 0 and rank == 3, "ring of four places: lines exist for a sum of nought only (rank %d of 4); with " \
    "a filling by " \
        "k = 2, 3, 4 just for multiples of k: %d misses in 1,875" % (rank, bad)


def f16():
    dark = (2.25e-3) ** 4                                         # eV^4
    T = 130e9
    H = 1.66 * math.sqrt(106.75) * T ** 2 / 1.2209e28
    pace = dark / (3 * H * (MPL * 1e9) ** 2)
    r = pace / T * (1 if not mu("f16") else 1e70)
    row("light field's pace over the heat when the hot rule stops; asked is some 1e-9", r, r, "", "estimate", "f16")
    return r < 1e-60, "at 130 GeV the light field turns by %.0e of the heat; some 1e-9 would be asked" % r


def f17():
    h, = sp.symbols("h"),
    y = {k[0]: k[4] - k[5] for k in KINDS}
    ties = [y["Q"] + y["u^c"] + h, y["Q"] + y["d^c"] - h, y["L"] + y["e^c"] - h, y["L"] + y["hand^c"] + h]
    s = sp.solve([sp.nsimplify(sp.sympify(str(t))) for t in ties], h, dict=True)
    mix = 3 * sum(k[1] * k[2] * k[3] * (k[4] - k[5]) for k in KINDS)
    if mu("f17"):
        mix = 0
    row("charge (Y) times count, over all known kinds", str(mix), str(mix), "", "exact", "f17")
    return s == [{h: 0}] and mix == 8, "all four ties leave the Higgs with a count of %s; " \
        "Y x count over all kinds %s, so the two mix" % (
        s[0][h] if s else None, mix)


def f18():
    kin = (10.75 / 106.75) ** (4 / 3)
    out = []
    for i in (0, 1):
        g5 = 1 / bulk(i)[0]
        # rate ~ (g5 T / 2)^2 T / 10 against 17 T^2 / 1.22e19 GeV
        out.append(17.1 / 1.2209e19 * 4 * 10 / g5 ** 2)
    if mu("f18"):
        kin = .5
    row("three full seas of hands", 3 * kin, 3 * kin, "kinds", "computed", "f18")
    row("start that fills them, light broken in the bulk, strength one", out[0], out[1], "GeV, 5 times either "
        "way", "estimate", "f18")
    return .13 < 3 * kin < .15 and out[0] > out[1], "three full seas %.3f kinds against 0.107; " \
        "filled by a start over some %.0e; %.0e GeV" % (
        3 * kin, *out)


def f19():
    th = np.linspace(-math.pi, math.pi, 4001)[:-1]
    w = np.exp(-(th / .3) ** 2 / 2)
    if mu("f19"):
        w = w * np.exp(3j * th)
    c = {n: abs(np.mean(w * np.exp(-1j * n * th))) ** 2 for n in range(-12, 13)}
    s = sum(c.values())
    mean, top = sum(n * v for n, v in c.items()) / s, max(c.values()) / s
    row("held matter's share in any one step of hidden motion, at most", top, top, "", "computed", "f19")
    return abs(mean) < 1e-9 and top < .5, "a thing held at one place of a ring: mean step %.0e, " \
        "at most %.2f in any one step" % (mean, top)


CHECKS = [("f%d" % i, globals()["f%d" % i]) for i in range(1, 20)]


def selftest():
    good, t = 0, time.time()
    for n, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("  [%s] %s %s" % ("ok" if ok else "FAIL", n, text))
    print("selftest: %d/%d, %.0f s" % (good, len(CHECKS), time.time() - t))
    return good == len(CHECKS)


def mutants():
    global MUT
    caught = 0
    for n, f in CHECKS:
        MUT = n
        try:
            ok = f()[0]
        except Exception:                                         # noqa: BLE001
            ok = False
        caught += not ok
        if ok:
            print("  MISSED", n)
    MUT = ""
    print("mutants: %d/%d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


def table():
    ROWS.clear()
    for _, f in CHECKS:
        f()
    fmt = lambda x: "%.3g" % x if isinstance(x, float) else str(x)
    with open(os.path.join(HERE, "..", "FIELDS-885.tsv"), "w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, delimiter="\t", lineterminator="\n")
        w.writerow(["what", "smallest l, or first", "largest l, or second", "unit", "how sure", "check"])
        w.writerows([r[0], fmt(r[1]), fmt(r[2]), *r[3:]] for r in ROWS)
    print("rows:", len(ROWS))
    return True


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    a = sys.argv[1:]
    sys.exit(0 if (mutants() if "--mutants" in a else table() if "--table" in a else selftest()) else 1)
