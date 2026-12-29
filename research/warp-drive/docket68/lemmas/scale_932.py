#!/usr/bin/env python3
"""scale_932.py -- items 932 and 933: l counted in pixels, the smallest universe, and "always a scale".
Own code, stdlib only.   python3 scale_932.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.

Units: a bend is one over a reach.  kappa^2 = sum of the four sheets' bends squared (one pull, flat sky, right angles).
Pixel l1 = 2/kappa: the reach where all four sheets are alike.  N = l/l1.  k = kappa x grain (l8).  n = l/own Planck
length.
x = our plane's bend over kappa = 1/(2N).  g: gravity over ours.  READ: 638, 845, 852, 729, 890; LLR 2012.12032, p. 9.
"""
import math
import os
import random
import re
import subprocess
import sys
import tempfile
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11             # CODATA 2022
LP = math.sqrt(HB * G / C ** 3)
RHO, LAM = 5.25e-10, 2.845e-122                                  # J/m^3 (201); Lambda l_P^2 (paper on the 26, slot 1.4)
ELLS = (0.667e-9, 10.607e-6)                                     # an example with no end (898); the measured roof
WALLS = (1.5, 6.0)                                               # a wall's reach in l5 (READ 638: a chosen range)
LN2, PI = math.log(2), math.pi
MUT = ""


def m(name):
    return MUT == name


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


# ---- one universe ---------------------------------------------------------------------------------------------------
def room():
    """the wave's room in 638's shape, reaches taken out: 16 rooms x int s^3/6 (1+s)^-6 ds = 16 B(4,2)/6"""
    beta = F(math.factorial(3) * math.factorial(1), math.factorial(5))
    return 16 * beta / 6 if not m("s01") else 8 * beta / 6


def grav(b):
    """G/G8 from four bends"""
    return math.prod(b) / float(room())


def l5(l):
    return (LP * LP * l) ** (1 / 3)


class U:
    """our universe at reach l, like walls of wl l5; all else follows"""
    def __init__(s, l, wl):
        s.l, s.a = l, wl * l5(l)
        s.l8 = (float(room()) * s.a ** 3 * l5(l) ** 3) ** (1 / 6)
        s.kap = math.sqrt(1 / l ** 2 + 3 / s.a ** 2)
        s.k, s.pix, s.n = s.kap * s.l8, 2 / s.kap, l / LP
        s.N = l / s.pix
        s.gtop = (s.kap / 2) ** 4 / (1 / (l * s.a ** 3))
        s.lp1 = LP * math.sqrt(s.gtop)
        s.n1 = s.pix / s.lp1


def ends(f):
    """(smallest, largest) of f over the two chosen wall reaches, at each l"""
    r = []
    for l in ELLS:
        v = [f(U(l, w)) for w in WALLS]
        r.append((min(v), max(v)))
    return r


def gB(N):
    """gravity over the pixel's, one pull, walls alike"""
    x = 1 / (2 * N)
    t = (1 - x * x) if not m("s05") else 1.0
    return x * t ** 1.5 / (0.5 * 0.75 ** 1.5)


# ---- the checks -----------------------------------------------------------------------------------------------------
def s01():
    """gravity is 15/2 G8 x the four bends; at one pull it is most where all four are alike"""
    rnd = random.Random(932)
    top = grav([0.5] * 4)
    ok = room() == F(2, 15) and near(top, 15 / 32)
    for _ in range(20000):
        v = [abs(rnd.gauss(0, 1)) for _ in range(4)]
        q = math.sqrt(sum(t * t for t in v))
        ok &= grav([t / q for t in v]) <= top * (1 + 1e-12)
    return ok


def s02():
    """no arrangement has all four reaches under the pixel; the room (product of reaches) is least there too"""
    rnd = random.Random(933)
    w = 2.0 if not m("s02") else 2.2
    lo, room_lo = 9e9, 9e9
    for _ in range(20000):
        v = [abs(rnd.gauss(0, 1)) for _ in range(4)]
        q = math.sqrt(sum(t * t for t in v))
        r = [q / t for t in v]
        lo, room_lo = min(lo, max(r)), min(room_lo, math.prod(r))
    return lo >= w and room_lo >= 16 and near(max([2.0] * 4), 2.0) and lo < 2.1


def s03():
    """one pull and like walls leave one reach only; another reach needs other walls or another pull"""
    pull, wall = F(13, 36), F(1, 9)
    p = pull - (3 if not m("s03") else 2) * wall
    return p == F(1, 36) and (pull - 3 * F(1, 10)) != p and (F(1, 2) - 3 * wall) != p


POW = dict(gravity=F(-1), planck=F(-1, 2), light=F(-1, 2), push=F(-1), sheet=F(-1), field=F(-1, 2), count=F(3, 2),
           bits=F(3), near_pull=F(2), fall_s=F(1), fall_beats=F(3, 2), band=F(2), horizon_like_dark=F(2),
           horizon_like_miss=F(3))


def family_a(N):
    """walls kept, G5 = 1, hbar = c = 1; every amount from its own law"""
    l = N
    g = 1 / l if not m("s04") else 1 / l ** 2
    lp = math.sqrt(g)
    push = 3 / (4 * PI * g * l * l)
    mis = 1e-3
    return dict(gravity=g, planck=lp, light=lp, push=push, sheet=12 / l / (8 * PI), field=math.sqrt(push), count=l / lp,
                bits=l * l / (4 * LN2 * lp * lp), near_pull=2 * l * l / 3, fall_s=PI * l / math.sqrt(2 * mis),
                fall_beats=PI * l / math.sqrt(2 * mis) / lp, band=g ** -2, horizon_like_dark=PI * 3 / (8 * PI * g) / g,
                horizon_like_miss=PI * l * l / (2 * mis) / g)


def s04():
    """the powers of N with the walls kept"""
    a, b = family_a(3.0), family_a(3.0 * 7)
    return all(near(math.log(b[q] / a[q]) / math.log(7), float(POW[q]), 1e-9) for q in POW)


def s05():
    """one pull: G = 1.54/N x (1 - 1/4N^2)^1.5 of the pixel's; nought at half a pixel; 1.54/N to 1 in 100 from N = 6.1"""
    c = (4 / 3) ** 1.5
    n1 = math.sqrt(1 / (4 * (1 - 0.99 ** (2 / 3))))
    ok = near(gB(1), 1) and gB(0.5) == 0 and near(gB(2), math.sqrt(125 / 256)) and near(n1, 6.1, 0.01)
    ok &= near(gB(6.2) / (c / 6.2), 1, 0.01) and near(c, 1.5396, 1e-4)
    peak = max((gB(0.5 + i / 1000), 0.5 + i / 1000) for i in range(1, 4000))
    return ok and near(peak[1], 1, 1e-9)


def s06():
    """the pixel in numbers, and our N"""
    N, gt, pix = ends(lambda u: u.N), ends(lambda u: u.gtop), ends(lambda u: u.pix)
    f = 1.0 if not m("s06") else 1.5396
    ok = all(near(v, w, 0.03) for v, w in zip([t * f for p in N for t in p], (1.72e16, 6.9e16, 1.09e19, 4.36e19)))
    ok &= all(near(v, w, 0.03) for v, w in zip([t for p in gt for t in p], (1.12e16, 4.48e16, 7.08e18, 2.83e19)))
    ok &= all(near(v, w, 0.03) for v, w in zip([t for p in pix for t in p], (9.67e-27, 3.87e-26, 2.43e-25, 9.73e-25)))
    u = U(ELLS[1], 1.5)
    return ok and near(u.N / u.gtop, (4 / 3) ** 1.5, 1e-9)


def s07():
    """three "smallest": l alone ends at 1/kappa with gravity nought; l in own Planck lengths at sqrt2/kappa; all
    else at 2/kappa"""
    def own(x):                                                   # n k^3 for our bend x (kappa = 1)
        b = math.sqrt((1 - x * x) / 3)
        return math.sqrt(2 / 15 / (x * b ** 3)) / x
    best = min((own(i / 4000), i / 4000) for i in range(1, 4000))
    want = math.sqrt(0.5) if not m("s07") else 0.5
    g = best[1] * (1 - best[1] ** 2) ** 1.5 / (0.5 * 0.75 ** 1.5)
    return (near(best[1], want, 1e-3) and near(best[0], 2.35, 2e-3) and near(own(0.5), 2.92, 2e-3)
            and near(g, 0.77, 2e-3))


def wave(x):
    """852's lowest wave (product of the four bends), squared, laid out along our own bend x = 1/(2N)"""
    return x * x * (1 - x * x) ** (3.5 if not m("s08") else 0.5)


def integ(f, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2))
                    + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))


def chance():
    z = integ(wave, 0, 1)
    under2 = integ(wave, 0.25, 1) / z
    lo, hi = 0.0, 1.0
    for _ in range(50):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if integ(wave, 0, c, 400) < z / 2 else (lo, c)
    x1 = max((wave(i / 2000), i / 2000) for i in range(1, 2000))[1]
    x2 = max((wave(i / 2000) * i, i / 2000) for i in range(1, 2000))[1]
    ours = [tuple(1 / (24 * N ** 3) / z for N in p) for p in ends(lambda u: u.N)]
    return under2, 1 / (2 * lo), 1 / (2 * x1), 1 / (2 * x2), ours


def s08():
    """by the even ruler's lowest wave: 89 in 100 under two pixels, middle 1.06, tops 1.06 and 0.91; checked by
    throwing"""
    u2, med, t1, t2, ours = chance()
    ok = near(u2, 0.894, 0.002) and near(med, 1.063, 0.002) and near(t1, 1.061, 0.002) and near(t2, 0.913, 0.002)
    rnd = random.Random(852)
    w = s = 0.0
    for _ in range(60000):
        v = [rnd.gauss(0, 1) for _ in range(4)]
        q = sum(t * t for t in v)
        p = math.prod(t * t for t in v) / q ** 4
        s += p
        w += p * (v[0] ** 2 / q > 1 / 16)
    return ok and near(w / s, u2, 0.02) and near(ours[0][0], 1.9e-49, 0.05) and near(ours[1][1], 1.2e-59, 0.05)


def s09():
    """gravity's chance a grain, (own Planck length/grain)^2 = (15/32) k^4 at the pixel: 3 to 49 in 100; ours 3e-18
    to 1e-17"""
    e = ends(lambda u: (u.lp1 / u.l8) ** (2 if not m("s09") else 1))
    o = ends(lambda u: (LP / u.l8) ** 2)
    u = U(1e-7, 2.0)
    return (near(e[0][0], 0.030, 0.03) and near(e[0][1], 0.49, 0.01) and near(o[0][0], 2.7e-18, 0.03)
            and near(o[1][1], 1.7e-20, 0.03) and near((u.lp1 / u.l8) ** 2, 15 / 32 * u.k ** 4))


def rank(rows):
    a = [[F(x) for x in r] for r in rows]
    r = 0
    for c in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][c] != 0), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        a[r] = [x / a[r][c] for x in a[r]]
        a = [row if i == r or row[c] == 0 else [x - row[c] * y for x, y in zip(row, a[r])] for i, row in enumerate(a)]
        r += 1
    return r


def count(*more):
    """numbers left open.  d ln of: grain, k, N, misfit, and the one-bit rule and a sight of l if named"""
    # order: grain, k, N, h ;  l = 2 N grain / k ;  l_P^2 = 7.5 grain^6/(l a^3), a = sqrt3 grain/k (to 1 in 4N^2)
    ell = [1, -1, 1, 0]
    a = [1, -1, 0, 0]
    planck = [6 - ell[0] - 3 * a[0], -ell[1] - 3 * a[1], -ell[2], 0]
    dark = [-3 * ell[0], -3 * ell[1], -3 * ell[2], 1]             # h x push, any powers with h in it
    rows = [planck, dark]
    if "bit" in more:
        rows.append([0, 1, 0, 0] if not m("s10") else [0, 0, 0, 1])
    if "ell" in more:
        rows.append(ell)
    if "ratio" in more:                                           # another universe's ratio: nothing new
        rows.append([0, 0, 0, 0])
    return 4 - rank(rows)


def s10():
    """two open (890's count); one with a pixel of one bit; none with a measured l besides; a pixel alone fixes
    nothing"""
    return count() == 2 and count("bit") == 1 and count("ell") == 1 and count("bit", "ell") == 0 and count("ratio") == 2


def s11():
    """N = 0.565 k^2 n^(2/3); pixel = 1.77 l5/k^2, 2/k grains: the last has no l"""
    c = 7.5 ** (1 / 3) / (2 * math.sqrt(3))
    ok = near(c, 0.5651, 1e-3) and near(1 / c, 1.7697, 1e-3)
    for l in (1e-12, 1e-9, 1e-5):
        for w in (1.5, 3, 6):
            u = U(l, w)
            ok &= near(u.N, c * u.k ** 2 * u.n ** (2 / 3 if not m("s11") else 1), 1e-6) and near(u.pix / u.l8, 2 / u.k)
    return ok and near(U(1e-12, 3).pix / U(1e-12, 3).l8, U(1e-5, 3).pix / U(1e-5, 3).l8, 1e-6)


def onebit(face=1.0):
    """k where a pixel's face, face x l1^2, holds one bit: 64/(7.5 k^6) x face = 4 ln 2"""
    k = (64 / 7.5 * face / (4 * LN2)) ** (1 / 6)
    return k, 3 / k ** 2 / 7.5 ** (1 / 3), math.sqrt(15 / 32) * k ** 2


def s12():
    """one bit: k 1.206, walls 1.05 l5, own Planck length 0.996 grain; a ball's face instead: k 1.84, 0.45 l5"""
    k, a, p = onebit()
    k2, a2, _ = onebit(4 * PI)
    bits = ends(lambda u: u.n1 ** 2 / (4 * LN2 if not m("s12") else 1))
    u = U(1e-8, a)
    return (near(k, 1.206, 1e-3) and near(a, 1.053, 2e-3) and near(p, 0.996, 1e-3) and near(k2, 1.84, 2e-3)
            and near(a2, 0.45, 0.01) and near(bits[0][0], 2.9, 0.01) and near(bits[1][1], 185, 0.01)
            and near(u.n1 ** 2, 4 * LN2, 1e-6))


def pell(top):
    r, (x, y) = [], (1, 0)
    while x < top:
        r.append((x, y))
        x, y = 2 * x + 3 * y, x + 2 * y
        if m("s13"):
            x += 1
    return r


def s13():
    """whole steps, walls alike: 1 + 3n^2 = 4N^2 gives N = 1, 13, 181, 2521; with ours two steps 1, 3.5, 13, 48.5"""
    p = pell(1e22)
    one = [x // 2 for x, y in p if x % 2 == 0]
    two = [F(x, 2) for x, y in p if x > 1]
    brute = [N for N in range(1,
        3000) if (4 * N * N - 1) % 3 == 0 and math.isqrt((4 * N * N - 1) // 3) ** 2 * 3 == 4 * N * N - 1]
    fits = []
    for lo, hi in ends(lambda u: u.N):
        fits.append(([v for v in one if lo <= v <= hi], [float(v) for v in two if lo <= v <= hi]))
    return (brute == one[:len(brute)] == [1, 13, 181, 2521] and two[:4] == [1, F(7, 2), 13, F(97, 2)]
            and fits[0][0] == [] and near(fits[0][1][0], 3.6e16, 0.01) and near(fits[1][0][0], 2.6e19, 0.01)
            and near((2 + math.sqrt(3)) ** 2, 13.93, 1e-3) and all(1 <= len(f[1]) <= 2 for f in fits))


def s14():
    """down the depth: each further l takes the same share, e; l by its own metre is alike at each depth; bits a cell
    = n^2"""
    l, step = 1.0, 1.0
    z = lambda s: l * (math.exp(s / l) - 1)                        # the bent way s down, on the flat drawing
    size = lambda s: 1 / (1 + z(s) / l) if not m("s14") else 1 / (1 + s / l)
    ok = all(near(size(s + step) / size(s), math.exp(-1), 1e-9) for s in (0, 1, 5, 20))
    for s0 in (0.0, 0.35, 3.0):                                    # how far down until a length there has shrunk e times
        ok &= near(math.log(size(s0) / size(s0 + 1e-6)) / 1e-6, 1.0, 1e-3)
    u = U(ELLS[0], 1.5)
    ok &= near(u.l ** 3 / l5(u.l) ** 3, u.n ** 2) and near(u.n ** 2, 1.7e51, 0.01) and near(U(ELLS[1], 6).n ** 2,
        4.3e59, 0.01)
    return ok


LLR = (5.0 + 2 * 9.6) * 1e-15                                     # a year, two errors (READ 2012.12032, p. 9)


def s15():
    """sliding: with G5 kept l moves as 1/G: under 2.4e-14 a year; alone, against a kept push, by h at most; walls:
    4N^2-1"""
    h = [RHO / (3 * C ** 4 / (4 * PI * G * l * l)) for l in ELLS]
    ok = near(LLR, 2.4e-14, 0.01) and near(LLR * 13.8e9, 3.3e-4, 0.02) and near(h[0], 8.1e-72, 0.01) and near(h[1],
        2.0e-63, 0.03)
    for N in (1.0, 2.0, 7.0):                                      # the lever, by a small step of the walls
        q = (1 - 1 / (4 * N * N)) / 3
        d = 1e-7
        p0, p1 = 1 - 3 * q, 1 - 3 * q * (1 - 2 * d)                # walls' reach a up by d
        ok &= near(-0.5 * math.log(p1 / p0) / d, -(4 * N * N - (1 if not m("s15") else 0)), 1e-4)
    lever = ends(lambda u: 4 * u.N ** 2)
    return ok and near(lever[0][0], 1.2e33, 0.02) and near(lever[1][1], 7.6e39, 0.01)


def s16():
    """a look and the unrest: 0.17/n and 1/n^2 of l; ours 4e-27; 2.6e-31 and 6e-52; 2e-60, the pixel's 0.75 to 6 and
    0.2 to 13 in 100"""
    o = [0.17 / (l / LP) for l in ELLS]
    e = ends(lambda u: 0.17 / u.n1)[0]
    q = ends(lambda u: u.n1 ** (-2 if not m("s16") else -1))[0]
    return (near(o[0], 4.1e-27, 0.01) and near(o[1], 2.6e-31, 0.01) and near(e[0], 0.0075, 0.01) and near(e[1], 0.060,
        0.01)
            and near(q[0], 0.00195, 0.01) and near(q[1], 0.125, 0.01)
            and near((ELLS[0] / LP) ** -2, 5.9e-52, 0.01) and near((ELLS[1] / LP) ** -2, 2.3e-60, 0.01))


def twin():
    """our gravity a second time, at half a pixel: our bend = kappa, walls far weaker.  The walls' reach, m"""
    r = []
    for l in ELLS:
        for w in WALLS:
            u = U(l, w)
            q = (0.5 * 0.75 ** 1.5 / u.gtop) ** (2 / 3)            # 1 - x^2
            r.append(math.sqrt(3 / q) / u.kap if not m("s17") else 1 / u.kap)
    return r


def s17():
    t = twin()
    u = U(ELLS[0], 1.5)
    x2 = 1 - 3 / (t[0] * u.kap) ** 2
    g = grav([u.kap * math.sqrt(x2)] + [1 / t[0]] * 3) / grav([1 / u.l] + [1 / u.a] * 3)
    return near(min(t), 4.3e-21, 0.02) and near(max(t), 2.35e-18, 0.02) and near(g, 1, 1e-3)


def s18():
    """dark energy: Lambda l_P^2 x n^2 = 6 x the misfit (paper's slot 1.4 against 201's offset); fifteen are counted
    in l_P"""
    ok = True
    for l in ELLS:
        h = RHO / (3 * C ** 4 / (4 * PI * G * l * l))
        ok &= near(LAM * (l / LP) ** 2, (6 if not m("s18") else 3) * h, 0.01)
    return ok and 6 + 6 + 2 + 1 == 15


def s19():
    """the board's "3 to 11 grains" is 16a/9 in l5: the pixel is 1.7 to 6.9 l5, 2.0 to 4.0 grains of eight"""
    b = [16 * w / 9 for w in WALLS]
    p5 = [U(1e-8, w).pix / l5(1e-8) for w in WALLS]
    p8 = [U(1e-8, w).pix / U(1e-8, w).l8 for w in WALLS]
    f = 1 if not m("s19") else 1.54
    return (near(b[0], 2.7, 0.02) and near(b[1], 10.7, 0.01) and near(p5[0] * f, 1.73, 0.01) and near(p5[1], 6.93, 0.01)
            and near(p8[0], 1.98, 0.01) and near(p8[1], 3.96, 0.01))


def s20():
    """whole steps of 729: l = l1/Q.  Steps are of the bend, the unit is the widest; under a ceiling of 9 the
    narrowest is l/9"""
    ladder = [F(1, q) for q in range(1, 19)]                       # ours at Q = 2, ceiling 9 times ours
    ours = ladder[1]
    low = ladder[17] if not m("s20") else ladder[8]
    return ours / low == 9 and max(ladder) == ladder[0] and (ladder[1] / ladder[2]) == F(3, 2)


def s21():
    """who can ask (643): g 1e-5 to 120 lies at N from ours/120 to 1e5 ours; the pixel is 14 to 17 powers below"""
    lo = [p[0] / 120 for p in ends(lambda u: u.N)] + [p[1] / 120 for p in ends(lambda u: u.N)]
    lg = [math.log10(v) for v in lo]
    return min(lg) > (14 if not m("s21") else 15) and max(lg) < 17.6


def box(k):
    """gravity's quantum at the pixel's place, in a true box one grain wide: density (1 + (kappa/2) sum|y|)^-6,
    summed exactly"""
    q = k / 4
    return sum((-1) ** j * math.comb(4, j) * (1 + j * q) ** (-2 if not m("s22") else -3) for j in range(5))


def s22():
    """852's 3 to 49 in 100 is the density's top times a grain; in a box one grain wide it is 0.8 to 5 in 100"""
    e = ends(lambda u: box(u.k))[0]
    x = [(i + 0.5) / 16 * 0.5 for i in range(16)]                  # the same by plain summing, k = 1
    c, s = 0.5, 0.0
    for a in x:
        for b in x:
            for d in x:
                s += sum((1 + c * (a + b + d + f)) ** -6 for f in x)
    s *= (0.5 / 16) ** 4 * 120 * c ** 4
    return near(e[0], 0.0085, 0.01) and near(e[1], 0.0517, 0.01) and near(s, box(1.0), 0.01)


def side(N, k):
    """our reach and the own Planck length in grains, and how many times one goes into the other (one pull, walls
    alike)"""
    l, p = 2 * N / k, math.sqrt(15 / 32) * k * k * math.sqrt(gB(N))
    return l, p, l / p if p else math.inf


def s23():
    """l and the Planck length along N: l x l_P^2 is one number (walls kept); nearest at 0.71 pixel; they meet from k
    = 1.33 on"""
    f = [family_a(N) for N in (2.0, 90.0, 4e5)]
    tie = [N * a["planck"] ** (2 if not m("s23") else 1) for N, a in zip((2.0, 90.0, 4e5), f)]
    ok = near(tie[0], tie[1]) and near(tie[1], tie[2])
    ok &= near(side(1e6, 1)[0] * side(1e6, 1)[1] ** 2, side(1e9, 1)[0] * side(1e9, 1)[1] ** 2, 1e-9)
    ok &= near(side(1e9, 1)[0] * side(1e9, 1)[1] ** 2 / (side(1, 1)[0] * side(1, 1)[1] ** 2), (4 / 3) ** 1.5, 1e-9)
    for l in ELLS:                                                  # the bulk's own length lies a third of the way up
        ok &= near(math.log(l5(l) / LP) / math.log(l / LP), 1 / 3)
        for w in WALLS:
            u = U(l, w)
            ok &= near(side(u.N, u.k)[2], u.n, 1e-6)
    low = min((side(0.5 + i / 5000, 1.0)[2], 0.5 + i / 5000) for i in range(1, 6000))
    ok &= near(low[1], math.sqrt(0.5), 1e-3) and near(low[0], 2.35, 2e-3)
    k1, k2 = low[0] ** (1 / 3), side(1, 1.0)[2] ** (1 / 3)
    return ok and near(k1, 1.33, 2e-3) and near(k2, 1.43, 2e-3) and near(side(1, k2)[2], 1) and near(side(1, k2)[0],
        1.40, 2e-3)


CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21,
    s22, s23]


def selftest(quiet=False):
    bad = 0
    for f in CHECKS:
        try:
            ok = bool(f())
        except Exception as e:                                      # a broken copy may stop altogether
            ok = False
            if not quiet:
                print("   ", f.__name__, "stopped:", e)
        bad += not ok
        if not quiet:
            print(("ok   " if ok else "FAIL ") + f.__name__ + "  " + (f.__doc__
                or "our gravity a second time").split("\n")[0])
    return bad


def mutants():
    global MUT
    missed = []
    for f in CHECKS:
        MUT = f.__name__
        try:
            ok = bool(f())
        except Exception:
            ok = False
        if ok:
            missed.append(MUT)
    MUT = ""
    print(f"{len(CHECKS) - len(missed)} of {len(CHECKS)} broken copies caught", missed or "")
    return len(missed)


# ---- the numbers on the page ----------------------------------------------------------------------------------------
def pairs(f):
    return [t for p in ends(f) for t in p]


def words():
    """each phrase has to stand on the page, and each number in it has to be the script's own, at the digits printed"""
    u2, _, t1, t2, ours = chance()
    k, a, p = onebit()
    k2, a2, _ = onebit(4 * PI)
    KA, KB = U(1e-8, 1.5).k, U(1e-8, 6).k
    KM = side(0.5 ** 0.5, 1)[2] ** (1 / 3), side(1, 1)[2] ** (1 / 3)
    W = [
        ("1.7e16 to 6.9e16; at most 1.1e19 to 4.4e19", pairs(lambda u: u.N)),
        ("1.1e16 to 4.5e16; 7.1e18 to 2.8e19 times ours", pairs(lambda u: u.gtop)),
        ("9.7e-27 to 3.9e-26; 2.4e-25 to 9.7e-25 m", pairs(lambda u: u.pix)),
        ("1.7e-27 to 3.4e-27; 4.3e-26 to 8.6e-26 m", pairs(lambda u: u.lp1)),
        ("1.1e8 to 2.1e8; 2.7e9 to 5.3e9 times ours", pairs(lambda u: math.sqrt(u.gtop))),
        ("2.0 to 4.0 grains", [t / 1 for t in ends(lambda u: u.pix / u.l8)[0]]),
        ("2.9 to 185 bits", ends(lambda u: u.n1 ** 2 / 4 / LN2)[0]),
        ("1.54/N", [(4 / 3) ** 1.5]),
        ("0.65 of N", [0.75 ** 1.5]),
        ("from 6 pixels on", [math.sqrt(1 / (4 * (1 - 0.99 ** (2 / 3))))]),
        ("89 in 100", [100 * u2]),
        ("1.06 or 0.91 pixels", [t1, t2]),
        ("2e-49 to 3e-51; 7e-58 to 1e-59", [ours[0][0], ours[0][1], ours[1][0], ours[1][1]]),
        ("3 to 49 in 100", [100 * t for t in ends(lambda u: (u.lp1 / u.l8) ** 2)[0]]),
        ("N = 0.565 k² n^⅔", [7.5 ** (1 / 3) / 2 / math.sqrt(3)]),
        ("1.77 l5/k²", [2 * math.sqrt(3) / 7.5 ** (1 / 3)]),
        ("k = 1.21", [k]),
        ("walls of 1.05 l5", [a]),
        ("0.996 of a grain", [p]),
        ("k = 1.84 and 0.45 l5", [k2, a2]),
        ("1.7e51; 4.3e59", [(l / LP) ** 2 for l in ELLS]),
        ("2.4e-14 of itself a year", [LLR]),
        ("8e-72; 2e-63", [RHO / (3 * C ** 4 / (4 * PI * G * l * l)) for l in ELLS]),
        ("4e-27; 3e-31", [0.17 / (l / LP) for l in ELLS]),
        ("0.8 to 6 in 100", [100 * t for t in ends(lambda u: 0.17 / u.n1)[0]]),
        ("4e-21 to 2e-18 m", [min(twin()), max(twin())]),
        ("1.7 to 6.9 l5", [U(1e-8, w).pix / l5(1e-8) for w in WALLS]),
        ("2.7 to 10.7 l5", [16 * w / 9 for w in WALLS]),
        ("3.6e16", [next(float(F(x, 2)) for x, y in pell(1e22) if 1.72e16 < x / 2 < 6.9e16)]),
        ("2.6e19", [next(float(F(x, 2)) for x, y in pell(1e22) if 1.09e19 < x / 2 < 4.36e19)]),
        ("0.9 to 5 in 100", [100 * t for t in ends(lambda u: box(u.k))[0]]),
        ("2.8 to 23 of its own Planck lengths", ends(lambda u: u.n1)[0]),
        ("ours 6e50; 2e59", [(l / LP) ** 2 / 4 / LN2 for l in ELLS]),
        ("ours 3e-18 to 1e-17; 4e-21 to 2e-20", pairs(lambda u: (LP / u.l8) ** 2)),
        ("shrinks lengths to 0.37", [math.exp(-1)]),
        ("1.4; 2.8 | 0.61; 0.15 | 2.3; 18", [side(0.5 ** 0.5, q)[i] for i in range(3) for q in (KA, KB)]),
        ("2.0; 4.0 | 0.70; 0.17 | 2.8; 23", [side(1, q)[i] for i in range(3) for q in (KA, KB)]),
        ("7e16; 2e16 | ours, ℓ = 0.667 nm | 1.4e17; 7e16 | 3.3e-9; 1.7e-9 | 4.1e25", [6.895e16, 1.724e16, None]
         + [side(U(ELLS[0], w).N, U(ELLS[0], w).k)[i] for i in (0, 1) for w in WALLS] + [ELLS[0] / LP]),
        ("4e19; 1e19 | ours, at the roof | 9e19; 4e19 | 1.3e-10; 7e-11 | 6.6e29", [4.36e19, 1.09e19]
         + [side(U(ELLS[1], w).N, U(ELLS[1], w).k)[i] for i in (0, 1) for w in WALLS] + [ELLS[1] / LP]),
        ("walls of 0.87 or 0.75 l5", [3 / q ** 2 / 7.5 ** (1 / 3) for q in (KM[0], KM[1])]),
        ("k = 1.33 (at 0.71 pixels) or 1.43", [KM[0], 0.5 ** 0.5, KM[1]]),
        ("13.9 times the last", [(2 + 3 ** 0.5) ** 2]),
        ("0.77 of the top", [math.sqrt(0.5) * 0.5 ** 1.5 / (0.5 * 0.75 ** 1.5)]),
    ]
    page = " ".join(open(os.path.join(HERE, "..", "SCALE-932.md"), encoding="utf8").read().replace("*", "").split())
    bad = 0
    for phrase, vals in W:
        nums = re.findall(r"(?<![A-Za-z\d.])\d+(?:\.\d+)?(?:e-?\d+)?", phrase.replace("l5", "").replace("in 100", ""))
        there = phrase in page
        ok = there and len(nums) >= len(vals)
        for s, v in zip(nums, vals):
            man, _, ex = s.partition("e")
            dig = len(man.partition(".")[2])
            v2 = v / 10 ** int(ex) if ex else v
            ok &= v is None or abs(float(man) - v2) <= 0.5 * 10 ** -dig * 1.0001
        if not ok:
            bad += 1
            print("NOT" if not there else "OFF", phrase, ["%.4g" % v for v in vals if v is not None])
    print(f"{len(W) - bad} of {len(W)} phrases stand on the page with the script's own numbers")
    lines = open(os.path.join(HERE, "..", "SCALE-932.md"), encoding="utf8").read().split("\n")
    long = [i + 1 for i, t in enumerate(lines) if len(t) > 121 and not t.startswith("|")]
    last = open(os.path.join(HERE, "..", "SCALE-932.md"), encoding="utf8").read().strip().split("**For M, in plain "
        "words.**")
    print(f"{len(lines) - 1} lines; too long: {long or 'none'}; words for M: {len(last[-1].split())}")
    return bad + len(long) + (len(lines) - 1 > 175) + (len(last) != 2) + (len(last[-1].split()) > 150)


LEAN = "/root/sci/bin/lean/lean"
BROKEN = [("(4*p > S ∧ 4*q > S ∧ 4*r > S ∧ 4*s > S)", "(4*p ≥ S ∧ 4*q ≥ S ∧ 4*r ≥ S ∧ 4*s ≥ S)"), ("256 * (p * q * (r "
    "* s)) ≤", "257 * (p * q * (r * s)) ≤"),
          ("(b : p' + 3*q = S) : p = p'", "(b : p' + 2*q = S) : p = p'"), ("3*q = (4*(n*n) - 1)*p", "3*q = (4*(n*n))*p"),
          (": G₁ = N*G := by", ": G₁ = N*N*G := by"), ("c*G₅ = N*N*N*(c₁*G₅)", "c*G₅ = N*N*(c₁*G₅)"),
          ("l₁*k = 2*grain", "l₁*k = grain"), ("≠ 4 * (1*5*5*5)", "= 4 * (1*5*5*5)"),
          ("3*((x+2*y)*(x+2*y)) = 1", "3*((x+y)*(x+y)) = 1"), ("4*(13*13))", "4*(14*14))"),
          ("4*p = S ∧ 4*q = S ∧ 4*r = S ∧ 4*s = S := by", "4*p > S ∧ 4*q = S ∧ 4*r = S ∧ 4*s = S := by")]


def lean():
    src = open(os.path.join(HERE, "Scale932.lean"), encoding="utf8").read()

    def go(txt):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "T.lean")
            open(f, "w", encoding="utf8").write(txt)
            r = subprocess.run([LEAN, f], capture_output=True, text=True)
            return r.returncode == 0 and "sorry" not in r.stdout
    ok = go(src)
    print("Scale932.lean:", "passes" if ok else "FAILS")
    left = [b for b in BROKEN if b[0] not in src or go(src.replace(b[0], b[1], 1))]
    print(f"{len(BROKEN) - len(left)} of {len(BROKEN)} broken copies refused", left or "")
    return (not ok) + len(left)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        b = selftest()
        print(f"{len(CHECKS) - b} of {len(CHECKS)} checks pass")
        sys.exit(b > 0)
    if arg == "--mutants":
        sys.exit(mutants() > 0)
    if arg == "--words":
        sys.exit(words() > 0)
    if arg == "--lean":
        sys.exit(lean() > 0)
    for name, f in (("N", lambda u: u.N), ("gravity, over ours", lambda u: u.gtop), ("pixel, m", lambda u: u.pix),
                    ("own Planck length, m", lambda u: u.lp1), ("light, own metre and shared beat",
                        lambda u: math.sqrt(u.gtop)),
                    ("k", lambda u: u.k), ("own count n1", lambda u: u.n1), ("bits a face",
                        lambda u: u.n1 ** 2 / 4 / LN2)):
        print(f"{name:36s}", "  ".join(f"{t:.3g}" for t in pairs(f)))
    print("side by side: N, then l, own Planck length (both in grains), ratio, at walls of 1.5 l5 and of 6 l5")
    ka, kb = U(1e-8, 1.5).k, U(1e-8, 6).k
    for N in (0.5, math.sqrt(0.5), 1, 10, 1e4, 1e8, 1e12):
        print(f"  {N:8.3g}", "   ".join("%.3g %.3g %.3g" % side(N, k) for k in (ka, kb)))
    for l in ELLS:
        print("  ours at", l, "   ".join("%.3g: %.3g %.3g %.3g" % (U(l, w).N, *side(U(l, w).N, U(l,
            w).k)) for w in WALLS))
    print("chance:", chance())
    print("one bit:", onebit(), onebit(4 * PI))
    print("twin, walls' reach:", twin())
