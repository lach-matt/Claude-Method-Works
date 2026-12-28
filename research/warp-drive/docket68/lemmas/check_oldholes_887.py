#!/usr/bin/env python3
"""check_oldholes_887.py -- the second reader's own numbers on item 887 (old small holes).  Own code: nothing is loaded
from the two pages' scripts.  Pairs: smallest; largest l (0.667 nm; 10.607 um).

  c1  our plane's push in heat; the weight inside light's reach at one push is c^2 l/(3 sqrt3 G), exactly
  c2  the meal: free light 2/pi, a fluid 32 sqrt3/27 times that (its own critical point), and its closed form
  c3  the road: least weight / (c^2 l/G) for a birth at a given heat; cooler births weigh more
  c4  the roof on l, by lensing's top, by how much falls in, by the meal; an honest spread
  c5  how much hotter than its push our plane has to be to undo the roof
  c6  the hum of the same bumps: its pitch; weight and pitch together give l
  c7  small holes: width, warmth, life (4 kinds of known greybody numbers, recalled)
  c8  one hole on a thin plane with nothing else: no hold, a push that goes as the cube (print: no barrier)
  c9  684's hold: barrier over one quantum; how fast it may fall off with size before it fails; where a hole slips
  c10 if the bend doesn't hold: how soon off, and how many poles it asks
  c11 how fast a hole eats a star from within: our bulk against plain gravity
  c12 the count: GeV for each; heat at birth; what is eaten afterwards; weight then
  c13 leftovers: they shed weight and not count
  c14 the slipped: how much of our heat they must eat
  c15 the lean: the strength that empties the lines in time; the width from which a whole light does it
  c16 three light hands from holes that ruled: 0.15 kinds
  c17 the record's own thermometer (CHASE-646, 3: extra heat lets our plane reach 3, 19 or 34 fourth roots of its push)
  c19 births by falling in, no meal: heat over the push's for the slipped, for leftovers' mothers, for the window's foot
  c18 lines that only run through a hole still here: what their field weighs beside the hole

python3 check_oldholes_887.py [--selftest | --mutants]
"""
import math
import random
import sys

C, G, HB = 2.99792458e8, 6.6743e-11, 1.054571817e-34
GEV, YEAR = 1.602176634e-10, 3.15576e7
LP, HC = math.sqrt(HB * G / C ** 3), HB * C
L = (0.667e-9, 10.607e-6)
SUN, MPL = 1.98847e30, 1.220890e19
MUT = ""
GAM = 0.2                                              # share of light's reach that falls in (a guess in both pages)


def push(l):
    return 3 * C ** 4 / (4 * math.pi * G * l * l)


def heat(rho, g=106.75):                               # GeV
    return (rho * 30 / (math.pi ** 2 * g) * HC ** 3) ** 0.25 / GEV


def reach(x):
    """weight inside light's reach over c^2 l/G; x = energy over twice the push"""
    return 0.25 * x ** -0.5 * (1 + x) ** (-1.5 if MUT != "c1" else -1.0)


def fluid():
    """a gas of light into 1 - 1/r^2 (the slice of a five-dimensional hole), critical point, over 4 pi r_h^2 rho"""
    r2 = 2.0                                           # f = 1 - 1/r2 = 1/r2, u^2 = 1/(2 r2)
    f, u2 = 1 - 1 / r2, 1 / (2 * r2)
    n = (f + u2) ** -1.5
    w = 1 / 3 if MUT != "c2" else 0.0
    return r2 * (1 + w) * n ** (4 / 3) * math.sqrt(u2) * math.sqrt(f + u2)


def meal(x, k):
    return (math.sqrt(x) + math.sqrt(1 + x)) ** (4 * k / math.pi)


def meal_run(x, k, n=20000):
    """d ln M = (32/3) G l rho k dt, stepped"""
    s, lo = 0.0, math.log(1e-10)
    h = (math.log(x) - lo) / n
    for i in range(n):
        y = math.exp(lo + (i + 0.5) * h)
        # dt = d ln rho / (4 H); H = (2/l) sqrt(y(1+y)); rho = 3 y/(2 pi G l^2)
        s += (32 / 3) * k * 3 * y / (2 * math.pi) / (4 * 2 * math.sqrt(y * (1 + y))) * h
    return math.exp(s)


def least(x, gam=GAM, k=None):
    return gam * reach(x) * meal(x, fluid() if k is None else k)


def roof(grams, x=0.5, gam=GAM, k=None):               # micrometres
    return grams * 1e-3 * G / C ** 2 / least(x, gam, k) * 1e6


def undo(grams, k=None, l=L[1]):
    """heat over the push's own, in degrees, from which even the largest l is let in"""
    want, lo, hi = grams * 1e-3 * G / C ** 2 / l, 1e-4, 1e40
    for _ in range(400):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if least(m, GAM, k) > want else (lo, m)
    return (2 * lo) ** 0.25


def spread(n=40000, seed=887):
    rnd, out = random.Random(seed), []
    for _ in range(n):
        gam = 10 ** rnd.uniform(-2, 0)
        k = rnd.uniform(0, fluid())
        top = 10 ** rnd.uniform(22, math.log10(2e23))
        out.append(roof(top, 0.5, gam, k))
    out.sort()
    return [out[int(n * q)] for q in (0.05, 0.5, 0.95)], sum(o > 10.607 for o in out) / n


def pitch(l, x):
    """today's peak (Hz) of the hum of bumps that come in at x: 2/sqrt3 of a H/2 pi"""
    t = heat(2 * x * push(l))
    a = 2.7255 * 8.617333e-14 / t * (3.91 / 106.75) ** (1 / 3)
    return 2 / math.sqrt(3) * 2 * C / l * math.sqrt(x * (1 + x)) * a / (2 * math.pi)


def plain_weight(f):                                   # grams, 1810.12218 eq. 5 is 33 gam (1e-9/f)^2 suns (READ)
    f0 = f / (2 / math.sqrt(3) if MUT != "c6" else 1)
    return 33 * GAM * (1e-9 / f0) ** 2 * SUN * 1e3


def weight(l, x):
    return least(x) * C ** 2 * l / G * 1e3


def solve(w, f):
    """weight and pitch -> l and x"""
    lo, hi = 1e-3, 1e12
    for _ in range(300):
        x = math.sqrt(lo * hi)
        l = w * 1e-3 * G / C ** 2 / least(x)
        lo, hi = (x, hi) if pitch(l, x) < f else (lo, x)
    return l, x


def wide(m, l):                                        # kg -> m
    return math.sqrt(8 * G * l * m / (3 * math.pi * C ** 2))


def weigh(r, l):
    return 3 * math.pi * C ** 2 * r * r / (8 * G * l)


def warm(r):                                           # GeV
    return HC / (2 * math.pi * r) / GEV


def life(m, l, fer=6, bos=2):
    """s; Page's shares a state in 2M units, times Harris and Kanti's for one more dimension (recalled)"""
    p = 4 * (fer * 4.09e-5 * 14.2 + bos * 1.68e-5 * 27.1)
    return wide(m, l) ** 4 * 3 * math.pi * C ** 2 / (8 * G * l) / (2 * p * HB)


def shove(u0, far=400.0, n=80000):
    """a thin plane round a five-dimensional hole, still: r^2 = 1 + s^2.  Returns its height far off and dE/dheight over
    4 pi (push) r_h^2.  Energy: s r cos^2 u sqrt(1 + r^2 u'^2)"""
    def der(s, u, q):                                  # q = s r^3 cos^2 u u'/S
        r = math.sqrt(1 + s * s)
        a = q / (s * r ** 2 * math.cos(u) ** 2) if s > 0 else 0.0
        v = a / math.sqrt(max(1e-30, 1 - a * a)) / r   # u'
        big = math.sqrt(1 + (r * v) ** 2)
        return v, -2 * s * r * math.cos(u) * math.sin(u) * big
    s, u, q, t = 0.0, u0, 0.0, 0.0
    tm = math.asinh(far)
    h = tm / n
    for _ in range(n):
        def g(t_, u_, q_):
            z = math.sinh(t_)
            a, b = der(z, u_, q_)
            return a * math.cosh(t_), b * math.cosh(t_)
        a1, b1 = g(t, u, q)
        a2, b2 = g(t + h / 2, u + h / 2 * a1, q + h / 2 * b1)
        a3, b3 = g(t + h / 2, u + h / 2 * a2, q + h / 2 * b2)
        a4, b4 = g(t + h, u + h * a3, q + h * b3)
        u += h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        q += h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        t += h
    s = math.sinh(t)
    r = math.sqrt(1 + s * s)
    v, _ = der(s, u, q)
    big_r, z = r * math.cos(u), r * math.sin(u)
    dr = s / r
    dz, dbr = dr * math.sin(u) + r * math.cos(u) * v, dr * math.cos(u) - r * math.sin(u) * v
    k = big_r ** 2 * dz / dbr
    return z + k / big_r, k


OWN = 15 * LP                                          # our plane's own part of gravity (READ, 684, 823)


def hold(r, l, power=1.0):
    """684's bend, 0.42 r/l where it was computed (0.28 to 0.64 l), let fall as another power below 0.28 l"""
    if MUT == "c9":
        return -0.42 * r / l
    at = 0.28
    return 0.42 * (r / l if r / l > at else at * (r / l / at) ** power)


def loose(r, l):
    return 2 / 15 * OWN * l / r ** 2


def barrier(r, l, power=1.0):
    """height over one quantum's worth; the push goes as hold d - (4/15) d^3"""
    h = hold(r, l, power) - loose(r, l)
    return math.copysign(4 * math.pi * 0.9375 * h * h * push(l) * r ** 3, h) / (warm(r) * GEV)


def slips(l):
    lo, hi = 1e-21, 1e-10
    for _ in range(200):
        m = math.sqrt(lo * hi)
        lo, hi = (lo, m) if barrier(m, l) > 40 else (m, hi)
    return hi


def off_time(r, l):
    """no bend: the drive is our plane's own part; e-folds from one kick to the hole's own width"""
    rate = math.sqrt(8 / math.pi * r / l * loose(r, l)) * C / r
    kick = warm(r) * GEV / (weigh(r, l) * C * rate)
    return math.log(r / kick) / rate


def poles(r, l):
    """no bend: lines of h/e whose field, e times the push, makes up for our plane's own part and the heat"""
    e = (loose(r, l) + math.sqrt(40 * warm(r) * GEV / (4 * math.pi * 0.9375 * push(l) * r ** 3))) / 0.79
    b = math.sqrt(2 * e * push(l) / (8.8541878e-12 * C ** 2))
    return b * 4 * math.pi * r * r / 4.135667696e-15


def eats(l, rho=1.5e5, cs=5e5, lam=0.25):
    """years to grow by e in a star's heart, narrow holes: r_B^2 = 4 G M l/(3 pi c_s^2)"""
    return 1 / (4 * math.pi * lam * 4 / (3 * math.pi) * G * l * rho / cs) / YEAR


def eats_plain(m, rho=1.5e5, cs=5e5, lam=0.25):
    return cs ** 3 / (4 * math.pi * lam * G * G * m * rho) / YEAR


def eaten(m, l, cs=5e5):
    """years till a hole of m kg has the star: even pace while its grip is narrower than l, then the plain law"""
    turn = l * cs * cs / G
    return eats(l) * max(0.0, math.log(turn / m)) + eats_plain(max(turn, m))


def threads(grams, l, half, a):
    """field energy of the lines that a hole must pass on, over its own; strength a, light kept to the plane"""
    m = grams * 1e-3
    q = m * C ** 2 / GEV / (DM_PER_UNIT / half)
    return a * q * q * HC / (2 * wide(m, l)) / (m * C ** 2)


DM_PER_UNIT = 5.36 * 0.938 * 6.0                       # GeV of dark matter for each unit of count
HALF = (0.7, 16.9)


def later(l, x):
    """counts a hole can have eaten since a birth at x, all of one sign, for each GeV it weighs"""
    k, n, s = fluid(), 4000, 0.0
    lx = math.log(x)
    for i in range(n):
        y = math.exp(lx - 40 * (i + 0.5) / n)
        dlnm = (2 * k / math.pi) * math.sqrt(y / (1 + y)) * 40 / n
        s += dlnm * meal(y, k) / meal(x, k) / (3 * heat(2 * y * push(l)))
    return s + 1 / meal(x, k) / (3 * heat(2 * x * push(l)))


def born_weight(t, g):                                 # g, whole reach, plain gravity
    h = 1.66 * math.sqrt(g) * t * t / MPL
    return MPL ** 2 / (2 * h) * GEV / C ** 2 * 1e3


def leftover(i):
    left, mother = (7.4e-17, 3.0e-18)[i], (3e-5, 5e-7)[i]          # kg (READ, HALO-854, CHECK-HALO-854)
    asks = [left * C ** 2 / GEV / (DM_PER_UNIT / h) for h in HALF]
    x = math.sqrt(GAM / 4 / (mother * G / C ** 2 / L[i]))
    room = mother * C ** 2 / GEV / (3 * heat(2 * x * push(L[i])))
    return asks, room


def lean(r):
    """strength at which a hole's lines are shed within its own life, to a number of order one: mu Q/T N = 1"""
    return 2 / math.pi ** 2 * (LP / r) ** (2 if MUT != "c15" else 1)


def ruled():
    f, v, s = 90 * 4.09e-5 * 14.2, 24 * 1.68e-5 * 27.1, 4 * 7.44e-5 * 8.94
    share = 6 * 4.09e-5 * 14.2 / (f + v + s)
    return share * 106.75 / 2 * (3.909 / 106.75) ** (4 / 3) * 8 / 7 * (11 / 4) ** (4 / 3)


def near(a, b, t=0.1):
    return abs(a / b - 1) < t


def checks():
    c = []
    c.append(("c1 push in heat %.0f; %.1f TeV; weight in reach %.4f c^2 l/G" % (
        heat(push(L[0])) / 1e3, heat(push(L[1])) / 1e3, reach(0.5)),
        near(heat(push(L[1])), 4327, 0.01) and abs(reach(0.5) - 1 / (3 * math.sqrt(3))) < 1e-12))
    c.append(("c2 fluid over free light %.4f; time^%.3f; one push %.2f or %.2f, 4.76 pushes %.1f" % (
        fluid(), 2 / math.pi * fluid(), meal(0.5, 1), meal(0.5, fluid()), meal(2.38, fluid())),
        abs(fluid() - 32 * math.sqrt(3) / 27) < 1e-9 and near(meal_run(0.5, fluid()), meal(0.5, fluid()), 1e-3)))
    seq = [least(x) for x in (0.005, 0.05, 0.5, 2.38, 24, 240)]
    c.append(("c3 least weight at rho/push 0.01, 0.1, 1, 4.76, 48, 480: " + ", ".join("%.3f" % s for s in seq),
              all(a > b for a, b in zip(seq, seq[1:])) and near(seq[2], 0.215, 0.01) and near(seq[3], 0.126, 0.01)))
    r1 = [roof(w) for w in (1e22, 1e23, 2e23)]
    sp, over = spread()
    c.append(("c4 roof for tops 1e22, 1e23, 2e23 g: %.3f, %.2f, %.2f um; spread 5, 50, 95 in 100: %.3f, %.2f, %.1f um; "
              "no roof at all in %.1f in 100" % (*r1, *sp, 100 * over), near(r1[0], 0.0345, 0.01)
              and near(r1[1], 0.345, 0.01) and 0.03 < sp[0] < 0.09 and 0.4 < sp[1] < 1.2 and 4 < sp[2] < 14))
    u = [undo(w, k) for w in (1e22, 1e23, 2e23) for k in (0.0, None)]
    c.append(("c5 degrees over the push's that undo it: 1e22 g %.1f to %.1f; 1e23 g %.1f to %.1f; 2e23 g %.1f to %.1f"
              % tuple(u), all(1 < v < 12 for v in u) and near(u[3], 4.64, 0.02)))
    fs = [pitch(l, 0.5) for l in (L[0], 3.5e-8, 3.5e-7, L[1])]
    l0, x0 = solve(weight(1e-7, 30.0), pitch(1e-7, 30.0))
    ratio = [weight(1e-7, x) / plain_weight(pitch(1e-7, x)) for x in (0.005, 0.5, 5, 50, 500)]
    c.append(("c6 pitch at one push %.1e, %.1e, %.1e, %.1e Hz; weight over plain gravity's for the same pitch, at "
              "rho/push 0.01, 1, 10, 100, 1000: " % tuple(fs) + ", ".join("%.1f" % r for r in ratio),
              near(l0, 1e-7, 1e-3) and near(x0, 30, 1e-3) and 0.8 < ratio[0] < 1.6 and ratio[3] > 10
              and 1e-4 < fs[3] < fs[0] < 0.1))
    w7 = [(weigh(3.2e-14, L[0]) * 1e3, warm(3.2e-14) * 1e6), (weigh(3.4e-13, L[1]) * 1e3, warm(3.4e-13) * 1e6)]
    ages = [life(6.1e12, L[0]) / 4.35e17, life(1.8e7, L[1]) / 4.35e17]
    c.append(("c7 widths 3.2e-14; 3.4e-13 m: %.1e g %.0f keV; %.1e g %.0f keV; 1.8e10 g lives %.1f ages" % (
        *w7[0], *w7[1], ages[1]), near(w7[0][0], 2.5e12, 0.1) and near(w7[1][0], 1.8e10, 0.1) and 0.6 < ages[1] < 2))
    z1, k1 = shove(0.1)
    z2, k2 = shove(0.2)
    c.append(("c8 thin plane alone: push/height^3 = %.4f, %.4f (4/15 = 0.2667), away, no term in height" % (
        -k1 / z1 ** 3, -k2 / z2 ** 3), near(-k1 / z1 ** 3, 4 / 15, 0.03) and k1 < 0))
    foot = ((1.6e-12, L[0]), (1.8e-11, L[1]))
    b = [barrier(r, l) for r, l in foot]
    worst = [max((p / 10 for p in range(10, 60) if barrier(r, l, p / 10) > 40), default=0) for r, l in foot]
    sl = [slips(l) for l in L]
    c.append(("c9 684's hold at the window's foot %.0e; %.0e quanta; stands if it falls as size^%.1f; ^%.1f; slips at "
              "%.1e; %.1e m, %.0f; %.0f kg" % (*b, *worst, *sl, weigh(sl[0], L[0]), weigh(sl[1], L[1])),
              all(v > 1e20 for v in b) and min(worst) > 2 and near(sl[0], 4.2e-18, 0.2) and near(sl[1], 2.6e-15, 0.2)))
    o, q = [off_time(r, l) for r, l in foot], [poles(r, l) for r, l in foot]
    c.append(("c10 no bend: off in %.0e; %.0e s; asks %.0e; %.0e poles" % (*o, *q),
              all(v < 1e-3 for v in o) and q[1] > 1e8))
    e = eats(L[1])
    need = next(l for l in (i * 1e-8 for i in range(1, 2000)) if eaten(1e13, l) < 1.28e10)
    c.append(("c11 grows by e in %.0e years at the largest l, whatever it weighs; eats its star from 5e13 g in %.0e "
              "years; plain gravity, 1e16 g: %.0e; for 1e16 g a star's age is enough from l = %.1f um" % (
                  e, eaten(4.8e10, L[1]), eats_plain(1e13), need * 1e6),
              near(e, 1.1e8, 0.3) and eaten(4.8e10, L[1]) < 5e9 and eats_plain(1e13) > 1e11 and 0.3 < need * 1e6 < 2))
    per = [DM_PER_UNIT / h for h in HALF]
    lat = [later(l, 0.5) * DM_PER_UNIT for l in L]
    bw = [born_weight(per[0] / 3, 86), born_weight(per[1] / 3, 70)]
    c.append(("c12 one count for each %.0f or %.1f GeV; born under %.1f or %.1f GeV, %.0e or %.0e g; born at one push, "
              "with all later meals: %.0e; %.0e units at most" % (*per, per[0] / 3, per[1] / 3, *bw, *lat),
              near(per[0], 44, 0.03) and near(per[1], 1.8, 0.03) and all(v < 0.1 for v in lat) and bw[0] > 1e29))
    lf = [leftover(i) for i in (0, 1)]
    c.append(("c13 a leftover has to keep %.0e to %.0e; %.0e to %.0e counts; its mother ate %.0e; %.0e quanta" % (
        *lf[0][0], *lf[1][0], lf[0][1], lf[1][1]), all(r > 50 * max(a) for a, r in lf)))
    sh = [h * 1e-10 * 3.9 / 7.04 for h in HALF]
    c.append(("c14 the slipped must eat %.0e or %.0e of all quanta" % tuple(sh), near(sh[0], 4e-11, 0.1)
              and near(sh[1], 9.4e-10, 0.1)))
    gate = LP * math.sqrt(2 / math.pi ** 2 / 1e-51)
    c.append(("c15 strength that empties the lines in time: %.0e at 4.6e-20 m; a whole light of 1e-51 does it from "
              "%.1e m, %.0e g at the largest l" % (lean(4.6e-20), gate, weigh(gate, L[1]) * 1e3),
              1e-33 < lean(4.6e-20) < 1e-30 and 1e-10 < gate < 1e-9))
    c.append(("c16 three light hands: %.3f kinds" % ruled(), near(ruled(), 0.151, 0.02)))
    top = [h ** 4 for h in (3.0, 19.0, 34.0)]            # that root is not the push's heat: kinds of particle count
    top = [v * (math.pi ** 2 * 106.75 / 30 if MUT != "c17" else 1) for v in top]
    t = [least(v / 2) for v in top]
    ro = [[w * 1e-3 * G / C ** 2 / p * 1e6 for w in (1e22, 1e23, 2e23)] for p in t]
    lo = [p * C ** 2 * L[1] / G * 1e3 for p in t]
    word = ("c17 at most %.0f, %.0f, %.0f times the push's heat, %.0e to %.0e pushes; full meal: roof for 1e22, "
            "1e23, 2e23 g %.2f, %.1f, %.1f um; %.0f, %.0f, %.0f; %.0f, %.0f, %.0f; "
            "least weight at the largest l %.0e, %.0e, %.0e g; "
            "bulk's own scale over the push's heat %.0e; %.0e")
    c.append((word % (*(v ** 0.25 for v in top), top[0], top[2], *ro[0], *ro[1], *ro[2], *lo, 1.2e10 / heat(push(L[0])),
                      4.8e8 / heat(push(L[1]))),
              3 < ro[0][0] < 5 and ro[0][1] > 10.6 and ro[1][0] > 10.6 and 1e19 < lo[2] < 1e20
              and near(top[0], 2843, 0.01)))

    def asked(kg, l):
        return (2 * math.sqrt(GAM / 4 / (kg * G / C ** 2 / l))) ** 0.25
    hh = [asked(m, l) for m, l in ((42, L[0]), (1050, L[1]), (3e-5, L[0]), (5e-7, L[1]), (6.1e12, L[0]), (4.8e10, L[1]))]
    full = [undo(w, None, l) for w, l in ((6.1e15, L[0]), (4.8e13, L[1]))]
    c.append(("c19 heat over the push's, falling in, no meal: slipped %.0f; %.0f, leftovers' mothers %.0f; %.0f, "
              "window's foot %.1f; %.0f; the foot with a full meal %.0f; %.0f; %.0f is the most" % (
                  *hh, *full, top[2] ** 0.25),
              min(hh[:4]) > top[2] ** 0.25 > max(hh[4:]) and full[0] < top[2] ** 0.25 < full[1]))
    th = [threads(w, l, 16.9, 1e-51 if MUT != "c18" else 1e-20) for l in L for w in (1e19, 1e22)]
    c.append(("c18 field of the lines passed on, over the hole's weight, 1e19 and 1e22 g: %.0e, %.0e; %.0e, %.0e" %
              tuple(th),
              max(th) < 1e-6))
    return c


MUTANTS = ("c1", "c2", "c6", "c9", "c15", "c17", "c18")


def main(a):
    global MUT
    if "--mutants" in a:
        bad = 0
        for m in MUTANTS:
            MUT = m
            try:
                hit = [t.split()[0] for t, ok in checks() if not ok]
            except (StopIteration, ValueError, ZeroDivisionError) as e:
                hit = [type(e).__name__]
            bad += not hit
            print("mutant %s: %s" % (m, "caught by " + ", ".join(hit) if hit else "SURVIVED"))
        return bad
    res = checks()
    for t, ok in res:
        print("ok  " if ok else "FAIL", t)
    print("%d of %d" % (sum(ok for _, ok in res), len(res)))
    return sum(not ok for _, ok in res)


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
