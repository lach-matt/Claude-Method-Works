#!/usr/bin/env python3
"""check_ell_a_890.py -- second reader A on item 890: ELL-SOURCE, ELL-INDEX, ELL-DIRECT.  Page: CHECK-ELL-A-890.md.
Own code from the laws.  k17 alone takes the 2020 Seattle balance from the record's instrument, by path
(lemmas/check_gravity_853.py: its 285 torques and its handling of gap, cut and scale).
k1 the three pixels   k2 other readings of a pixel   k3 only two lengths   k4 an l of 10 to 121 nm
k5 the Higgs pull's nought   k6 how far past our plane's thickness   k7 where the forces' own laws give out
k8 the pull with forces spread, and with the top quark spread too   k9 numbers left open   k10 the walls' miss
k11 the extra pull near and far   k12 roads' values   k13 the count's light   k14 two roads that clash
k15 the separate field's pull   k16 Wuhan's four means on it   k17 both balances   k18 the star of 1987
k19 two holes circling   k20 what is drawn   k21 one count of roads   k22 every old wording stands once
Run: python3 check_ell_a_890.py [--selftest | --mutants]
"""
import csv
import glob
import importlib.util
import math
import os
import re
import sys
import warnings

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import gamma, hankel1, jv, yv
from scipy.stats import norm

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
C, H, G, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
PI, LN2 = math.pi, math.log(2)
LP = math.sqrt(H * G / C ** 3)
RHO = 5.2447e-10                                    # J/m^3, READ in the record (619)
LDE = (H * C / RHO) ** .25
FOOT, TOP = 0.667e-9, 10.607e-6
GEV = 1e9 * EV
MN = 1.67492750e-27
MUT = {}


def near(x, y, tol=.02):
    return abs(x / y - 1) <= tol


def root(f, a, b):                                  # in powers: the lengths are tiny
    return math.exp(brentq(lambda t: f(math.exp(t)), math.log(a), math.log(b), xtol=1e-13))


def push(l):
    return 3 * C ** 4 / (4 * PI * G * l * l)


def heavy(l, g=1.0):                                # 659: M^4 = g push/2, GeV
    return (g * push(l) / 2 * (H * C) ** 3) ** .25 / GEV


def l5(l):
    return (l * LP ** 2) ** (1 / 3)


def e5(l):
    return H * C / l5(l) / GEV


# ------------------------------------------------------------------------------------------------ the pixel
def k1():
    plane = math.sqrt(4 * LN2) * LP                 # area l^2 = 4 ln2 l_P^2
    bulk = root(lambda l: l ** 3 / l5(l) ** 3 - 4 * LN2, 1e-36, 1e-33)
    ball = root(lambda l: 2 * PI ** 2 * l ** 3 / l5(l) ** 3 - 4 * LN2, 1e-36, 1e-33)   # H1's own round hole
    wave = 1.0 if "k1" not in MUT else 2 * PI
    q = lambda n, w=1.0: (n * PI / w * H * C / RHO) ** .25 / wave                        # n half quanta, wave w pixels
    v = [q(1), q(2), q(5), q(1, 2)]
    ok = near(plane, bulk, 1e-9) and near(plane / LP, 1.665, 1e-3) and near(v[0], 117e-6, .01) and min(v) > 14.9e-6 * 6
    return ok, "one bit %.3g m (%.2f l_P; as a round hole %.2f); half a quantum %.0f um, two swings or a whole " \
        "one %.0f, " \
        "five %.0f, a wave of two pixels %.0f" % (plane, plane / LP, ball / LP, *[1e6 * x for x in v])


def k2():
    bits = [l * l / (4 * LN2 * LP ** 2) for l in (FOOT, 1e-8, 1.21e-7, TOP)]
    y = np.linspace(0, 60, 600001)
    room = 2 * np.trapezoid(np.exp(-2 * y if "k2" not in MUT else -y), y)                # both sides, in l
    pull = math.sqrt(4 * PI ** 2 / 3)               # half a quantum in l^4 against the bulk's own 3c^4/(4 pi G5 l^2)
    face = [(8 * LN2 / 15 * s ** 3) ** .25 for s in (1.533, 6)]                          # one bit on l^6, 638's shape
    grain = 7.5                                     # 2 l a^3/15 = l8^4, a over l8
    ok = near(room, 1, 1e-4) and near(bits[0], 6.1e50, .01) and near(bits[3], 1.55e59, .01) and near(pull, 3.63, .01) \
        and near(face[0], 1.07, .01) and near(face[1], 2.99, .01)
    return ok, "bits on a pixel's face %.1e; %.1e, %.1e, %.1e; gravity's wave is %.4f l deep; a quantum against the " \
        "bulk's pull %.2f l_P; a bit on eight dimensions' face %.2f to %.2f l_P; one grain of the witness's: " \
        "under %.1f" \
        % (bits[0], bits[3], bits[1], bits[2], room, pull, *face, grain)


def k3():
    at = lambda x: math.log(LDE / x) / math.log(LDE / LP)
    a, b = at(TOP), at(FOOT)
    sixth = LP ** (1 / 6) * LDE ** (5 / 6 if "k3" not in MUT else 4 / 5)
    return near(a, .0299, .01) and near(b, .1666, .01) and near(sixth, .664e-9, .01), \
        "of hbar, c, G and the dark energy only %.3g m and %.1f um can be made; the window is %.3f to %.3f of the way " \
        "down (in powers); one sixth is %.3f nm" % (LP, LDE * 1e6, a, b, sixth * 1e9)


def hole(l, n=2.5e28):
    r = (2 * n * LN2 / PI ** 2) ** (1 / 3) * l5(l)
    return r, 3 * PI * C ** 4 * r * r / (8 * G * l)


def note(l, own=False):
    """pitch today of a wave one l long when c over the sky's growth was l; own: that growth's own wave, 2 pi longer"""
    x = math.sqrt(2) - 1                            # 2x + x^2 = 1, x = weight over push
    t = (30 * x * push(l) * (H * C) ** 3 / (PI ** 2 * 106.75)) ** .25
    f = C / l * (3.91 / 106.75) ** (1 / 3) * 2.7255 * 1.380649e-23 / t
    return f / (2 * PI if own else 1)


def k4():
    out = []
    for l in (1e-8, 1.21e-7):
        r, e = hole(l)
        kt = math.sqrt(3 * H * H * C ** 4 / (32 * PI * G * 1e14 * l)) / EV / 1e3
        out.append((2 * PI * H * C / l / EV, 2 / 3 * (l / 25e-6) ** 2, heavy(l) / 1e3, e / (70 * C * C), note(l) * 1e3,
                    note(l, True) * 1e3, kt))
    a, b = out
    ok = near(a[0], 124, .01) and near(b[0], 10.2, .01) and near(a[2], 288.5, .01) and near(a[3], .993, .02) \
        and near(b[3], .433, .02) and (near(a[4], 20.6, .03) if "k4" not in MUT else near(a[4], 3.3))
    return ok, "l 10; 121 nm: light of %.0f; %.1f eV, extra pull at 25 um %.1e; %.1e, heavy field %.0f; %.0f " \
        "TeV, E over a " \
        "body's m c^2 %.2f; %.2f, the hum %.0f; %.1f mHz (its own wave %.1f; %.1f), an old hole of 1e17 g %.1f; " \
        "%.2f keV" \
        % tuple(x for p in zip(a, b) for x in p)


# ------------------------------------------------------------------------------------------------ the foot
K = 1 / (16 * PI ** 2)


def start(mt=172.60, mh=125.13, a3=.1180):          # couplings at the top quark's weight; matching recalled
    l = .12604 + .00206 * (mh - 125.15) - .00004 * (mt - 173.34)
    y = .93690 + .00556 * (mt - 173.34) - .00042 * (a3 - .1184) / .0007
    g3 = 1.1666 + .00314 * (a3 - .1184) / .0007 - .00046 * (mt - 173.34)
    return [5 / 3 * .3583 ** 2, .64776 ** 2, g3 ** 2, y ** 2, l]


def slope(x, two=True, n=1.0, top=False):
    """d/d ln E of g1^2 g2^2 g3^2 y^2 lambda; n: carriers a loop counts; top: the top quark spread as well"""
    a, b, c, y, l = x
    A, B, D, Y = a * n, b * n, c * n, y * (n if top else 1)
    d = [a * a * 4.1 * (n if top else 1), b * b * (-19 / 6 if n == 1 else (25 / 6) * (n if top else 1) - 22 / 3 * n),
         c * c * (-7 if n == 1 else 4 * (n if top else 1) - 11 * n), y * (4.5 * Y - 8 * D - 9 / 4 * B - 17 / 20 * A),
         l * (12 * l + 6 * Y - 4.5 * B - .9 * A) - 3 * Y * Y + 9 / 16 * B * B + 27 / 400 * A * A + 9 / 40 * A * B]
    d = [K * q for q in d]
    if two:
        e = [a * a * (44 / 5 * c + 27 / 10 * b + 199 / 50 * a - 17 / 10 * y),
             b * b * (12 * c + 35 / 6 * b + .9 * a - 1.5 * y), c * c * (-26 * c + 4.5 * b + 1.1 * a - 2 * y),
             y * (y * (-12 * y - 12 * l + 36 * c + 225 / 16 * b + 393 / 80 * a) + 6 * l * l - 108 * c * c - 5.75 * b * b
                  + 1187 / 600 * a * a + 9 * c * b + 19 / 15 * c * a - 9 / 20 * a * b),
             l * l * (-156 * l - 72 * y + 54 * b + 54 / 5 * a) + l * y * (40 * c + 45 / 4 * b + 17 / 4 * a - 1.5 * y)
             + l * (1887 / 400 * a * a - 73 / 16 * b * b + 117 / 40 * a * b) + y * y * (15 * y - 16 * c - .8 * a)
             + y * (63 / 20 * a * b - 9 / 8 * b * b - 171 / 200 * a * a) + 305 / 32 * b ** 3 - 3411 / 4000 * a ** 3
             - 289 / 160 * a * b * b - 1677 / 800 * a * a * b]
        d = [p + K * K * q for p, q in zip(d, e)]
    return [2 * q for q in d]


MEMO = {}


def known():
    if "sm" not in MEMO:
        MEMO["sm"] = solve_ivp(lambda t, x: slope(x), (math.log(172.6), math.log(1e13)), start(), rtol=1e-9, atol=1e-12,
                               dense_output=True).sol
    return MEMO["sm"]


def k5():
    z = math.exp(brentq(lambda t: known()(t)[4], math.log(1e6), math.log(1e13)))
    z0 = 3.533e10 * (1 if "k5" not in MUT else 10)
    l = (H * C / (z0 * GEV)) ** 3 / LP ** 2
    return 2e10 < z < 5e10 and near(l, FOOT, .01), "the known particles' law, two loops: nought at %.1e GeV " \
        "(record, three " \
        "loops, 3.5e10); that is l = %.3f nm" % (z, l * 1e9)


def k6():
    r = [e5(l) / heavy(l) for l in (FOOT, TOP)]
    s = [e5(l) / (heavy(l) * f) for l, f in ((FOOT, 5800 / 1117), (TOP, 46.3 / 8.86))]
    p = math.log(r[1] / r[0]) / math.log(TOP / FOOT)
    end = FOOT * r[0] ** (-6 if "k6" not in MUT else -3)
    ok = near(r[0], 3.16e4, .02) and near(r[1], 1.59e5, .02) and near(p, 1 / 6, 1e-6) and end < LP
    return ok, "own scale over the heavy field's weight: %.2g; %.2g, %.1f; %.1f powers of ten (heaviest field " \
        "%.1f; %.1f); it " \
        "goes as l^%.4f, so they meet only at %.1g m, under l_P" % (*r, *[math.log10(x) for x in r + s], p, end)


def k7():
    """a light kept with strength sech^2(My): g5^2 = 2 g^2/M; loops as large as the thing itself at E = 24 pi^3/g5^2"""
    out = []
    for l in (FOOT, TOP):
        g3 = known()(math.log(heavy(l)))[2]
        w = 24 * PI ** 3 / 2 * (1 if "k7" not in MUT else 100)
        out.append((w / (4 * PI / 128), w / g3, w / 3 / g3))
    ok = near(out[0][0], 3790, .02) and 150 < out[0][2] < 230 and e5(FOOT) / heavy(FOOT) > 5 * out[0][0]
    return ok, "light's own law gives out at %.0f heavy weights (778: 3,700), colour's at %.0f to %.0f; %.0f to %.0f" % (
        out[0][0], out[0][2], out[0][1], out[1][2], out[1][1])


def tower(x):
    """carriers that count at E = x M, for a source in the plane's middle: waves of the well M^2(1 - 2 sech^2)"""
    q = math.sqrt(max(x * x - 1, 0))
    return 1 + 2 / PI * (q - math.atan(q))


def k8():
    out = []
    for l in (FOOT, TOP):
        m = heavy(l)
        x0 = known()(math.log(m))
        for top in (False, True):
            f = lambda t, v: slope(v, False, max(tower(math.exp(t)), 1.0000001) if "k8" not in MUT else 1.0, top)
            s = solve_ivp(f, (0, math.log(150)), x0, rtol=1e-8, atol=1e-11, dense_output=True).sol
            u = np.exp(np.linspace(0, math.log(150), 600))
            lam = np.array([s(math.log(q))[4] for q in u])
            neg = u[lam < 0]
            out.append((lam.min(), u[lam.argmin()], neg[0] if len(neg) else None))
    ok = out[0][2] is None and out[2][2] is None and out[0][0] > .02 and 4 < out[1][2] < 8 and 4 < out[3][2] < 8
    return ok, "forces alone spread: least %.3f at %.0f heavy weights, never nought (top end %.3f at %.0f); top " \
        "quark spread " \
        "as well: nought at %.1f; %.1f" % (out[0][0], out[0][1], out[2][0], out[2][1], out[1][2] or 0, out[3][2] or 0)


# ------------------------------------------------------------------------------------------------ how many numbers
def k9():
    """columns: K8 G8 push wall | f M | m b A angle; rows: what is measured or tied, by numbers at a point of
    no meaning"""
    eps = 1e-6

    def five(v):
        L5, G5, s = v
        l = L5 ** -.5
        return [G5 / l, s * G5 - 1 / l]              # G and the offset

    def eight(v):
        K8, G8, s, w = v
        a = 1 / (w * G8 ** .5)                       # each wall holds its own bend
        l = (K8 - 3 / a ** 2) ** -.5
        g5 = G8 / a ** 3
        return [g5 / l, s * g5 - 1 / l]

    maker = lambda v: eight([v[0], v[1], v[2] ** 2 * v[3], v[4]])
    lightf = lambda v: eight([v[0], v[1], v[2] ** 2 * v[3], v[4]])[:1] + [
        eight([v[0], v[1], v[2] ** 2 * v[3], v[4]])[1] - v[5] ** 3 * (1 - math.cos(v[6]))] + [
        eight([v[0], v[1], v[2] ** 2 * v[3], v[4]])[1] * 1.0]

    def free(f, v):
        v = np.array(v, float)
        J = np.array([(np.array(f(v + eps * np.eye(len(v))[i])) - np.array(f(v - eps * np.eye(len(v))[i]))) / 2 / eps
                      for i in range(len(v))]).T
        return len(v) - np.linalg.matrix_rank(J, 1e-6)
    n = [free(five, [2., 1.1, .7]), free(eight, [40., 1.1, .7, 2.]), free(maker, [40., 1.1, .8, .9, 2.]),
         free(lightf, [40., 1.1, .8, .9, 2., .6, .5])]
    if "k9" in MUT:
        n[0] += 1
    return n == [1, 2, 3, 4], "left open: five directions %d; 638's eight %d; with the plane's maker %d; with a " \
        "light field " \
        "%d (swing and place, one law for the offset)" % tuple(n)


def k10():
    out = [1 / l ** 2 / (1 / l ** 2 + (3 if "k10" not in MUT else 300) / (s * l5(l)) ** 2) for l in (FOOT, TOP)
           for s in (1.533, 6)]
    same = (LP / FOOT) ** (4 / 3), (LP / TOP) ** (4 / 3)
    return near(out[0], 5.5e-35, .02) and near(out[3], 2.1e-39, .02) and .3 < out[0] / same[0] < 13, \
        "left over: %.1e to %.1e; %.1e to %.1e; (l_P/l)^(4/3) is %.1e; %.1e, the same number told again" % (*out, *same)


# ------------------------------------------------------------------------------------------------ the extra pull
def grav(u):
    return 4 / 3 * 2 / PI ** 2 / u / (jv(1, u) ** 2 + yv(1, u) ** 2)


def field(nu, b):
    """a field of weight^2 nu^2 - 4 and leak b, as strong in the bulk as gravity's own extra waves"""
    def w(u):
        g = .5 / (nu - 2 + b / 2 - u * hankel1(nu - 1, u) / hankel1(nu, u))
        return 4 / 3 * 2 * u / PI * np.imag(g)
    return w


def extra(x, w=grav, force=False):
    m = np.geomspace(1e-7, 60 / x + 60, 20000)
    return float(np.trapezoid(w(m) * np.exp(-m * x) * (1 + m * x if force else 1) * m, np.log(m)))


def k11():
    far = near(extra(1e3) * 1.5e6, 1, 1e-3)
    close = near(extra(1e-3) * 3 * PI / 4e3, 1 if "k11" not in MUT else 1.5, 2e-3)
    p = [100 * extra(25 / l) for l in (TOP * 1e6, 8.24, 7.43, 10., 1.)]
    q = [100 * extra(25 / l, force=True) for l in (TOP * 1e6, 8.24, 7.43)]
    f = [100 * 2 / 3 * (l / 25) ** 2 for l in (TOP * 1e6, 8.24, 7.43)]
    ok = far and close and near(p[0], 7.4, .01) and near(p[2], 4.2, .01) and near(q[0], 19.1, .01) \
        and near(q[2], 11.1, .01)
    return ok, "2 l^2/3r^2 far off, 4 l/3 pi r close by; at 25 um for 10.6, 8.24, 7.43: %.1f, %.1f, %.1f %% in " \
        "potential " \
        "(%.0f, %.0f, %.0f in force), and not %.1f, %.1f, %.1f; for 10 and 1 um %.1f, %.2f" % (*p[:3], *q, *f, *p[3:])


def k12():
    t = TOP * 1e6
    b = lambda x: 1e3 * math.sqrt(1.5 * x)
    m4 = (push(TOP) * (H * C) ** 3) ** .25 / GEV
    e = lambda k: root(lambda l: k * hole(l)[1] / (70 * C * C) - 1, 1e-10, 1e-5)
    z5 = 1.0369277551433699
    v = dict(wuhan=b(7.5e-5), y2007=b(1.3e-4), seattle=b(2.5e-4), alone95=b(1.96 * 7.5e-5),
             both95=b(1.96 / math.hypot(1 / 7.5e-5, 1 / 2.5e-4)), light_mm=t * (m4 / 840) ** 2 / 1e3,
             field=t * (heavy(TOP) / 1900) ** 2, weak_cm=t * (m4 / 246) ** 2 / 1e4,
             cross=(31 / 2560 / 16 / PI ** 2) ** .25 * LDE * 1e6, ring=(3 * z5 / (2 * PI) ** 6) ** .25 * LDE * 1e6,
             rest_nm=e(1) * 1e9, bill_nm=e(1.47) * 1e9, proton=FOOT / (2.4e34 / 1e12) ** .75,
             cone=FOOT / (7e11 / e5(FOOT)) ** 3,
             hum=note(FOOT) * 1e3, warm=math.sqrt(3 * H * H * C ** 4 / (32 * PI * G * 1e14
                                                                                                * FOOT)) / EV / 1e3)
    want = dict(wuhan=10.607, y2007=13.96, seattle=19.4, alone95=14.85, both95=14.5, light_mm=1.67, field=230,
                weak_cm=1.94,
                cross=8.24, ring=7.43, rest_nm=9.8, bill_nm=31, proton=1.1e-26, cone=8.6e-14, hum=80, warm=4.8)
    if "k12" in MUT:
        v["ring"] *= 2
    return all(near(v[k], want[k], .03) for k in want), "; ".join("%s %.3g" % q for q in v.items())


def k13():
    lim = 1.6e-13 * (1 if "k13" not in MUT else 10)
    # strength g = (1/l) over the Planck weight; n = 2 or 1/4 pi by its kind
    w = lambda n: math.sqrt(n / lim) * H / (MN * C)
    a, b = w(2), w(1 / 4 / PI)
    mp = math.sqrt(H * C / G) * C * C / EV
    g = math.sqrt(4 * PI * lim * (MN * C * C / EV / mp) ** 2)
    turn = g * mp / math.sqrt(8 * PI)                # where print has so weak a light turn into something else
    ok = near(a, .743e-9, .01) and near(b, .148e-9, .01) and near(H * C / EV / turn, a, .01)
    return ok, "over %.2f nm, or %.2f by the other usual Planck weight: G drops out; print's mark, %.0f eV, " \
        "is %.2f nm: the same sum, no second road" % (a * 1e9, b * 1e9, turn, H * C / EV / turn * 1e9)


def fades(l, m_hand, m=.05):
    """ln of the life, s: a hand of rest energy m_hand (eV) held at our plane, by the pole of K_(n+1)/K_n, n =
    M l - 1/2"""
    k = H * C / EV / l
    n = m_hand / k - .5
    return math.log(H / EV / m) - (math.log(PI / n) - 2 * math.lgamma(n) + 2 * n * math.log(m / k / 2))


def k14():
    line = 1257.0 if "k14" not in MUT else 700.0     # eV, 1987's star; the loss goes as 1 over its square
    age = math.log(1e9 * 3.156e7)
    k = lambda l: H * C / EV / l
    bent = lambda l, f: (1 + math.sqrt((line / math.sqrt(f) / k(l)) ** 2 + .25)) * k(l)
    roof_ = lambda f: root(lambda l: fades(l, bent(l, f)) - age, 5e-11, 1e-8)
    flat = lambda f: root(lambda l: fades(l, line / math.sqrt(f)) - age, .6 * H * C / EV / line * math.sqrt(f), 1e-8)
    r = [1e9 * roof_(f) for f in (1, 2, 5, 14)]
    u = 1e9 * flat(1)
    meet = [math.exp(brentq(lambda t: g(math.exp(t)) / .743e-9 - 1, 0, 2.6)) for g in (roof_, flat)]
    ok = all(near(x, y, .02) for x, y in zip(r, (.46, .68, 1.13, 2.03))) and near(u, .64, .02) \
        and near(meet[0], 2.36, .03)
    return ok, "the neutrinos' roof %.2f nm (%.2f with the star's line unbent); star 2, 5, 14 times off %.2f, " \
        "%.2f, %.2f; the " \
        "count's light's floor 0.74 is met at %.1f (%.1f) times off" % (r[0], u, *r[1:], *meet)


# ------------------------------------------------------------------------------------------------ the separate field
NU, LEAK = math.sqrt(4 - 2.73), 2.58                 # READ 660


def k15():
    w = field(NU, LEAK)
    p = 2 + 2 * NU
    d = NU - 2 + LEAK / 2
    exact = 16 / 3 / math.sqrt(PI) * NU * gamma(NU + 1.5) / gamma(NU) / d ** 2 * (1 if "k15" not in MUT else 2)
    ok = near(extra(1e-3, w) / extra(1e-3), 1, 1e-2) and near(extra(300., w) * 300 ** p, exact, .02) \
        and near(p, 4.25, .01)
    return ok, "power %.2f; close by as gravity's extra; far off %.0f (l/r)^%.2f, not 1; at 25 um for 10 um " \
        "%.3f of gravity " \
        "(bare law %.3f); at 1 mm for 10.6 um %.1e" % (p, exact, p, extra(2.5, w), .4 ** p, extra(1e3 / 10.607, w))


GAP, SEEN = np.array([.21, .23, .295, 1.095]), np.array([.5, -.6, -.5, -.8])            # mm; READ in the record (853)


def plates(m):
    m = np.asarray(m, float)[:, None]
    return np.exp(-m * GAP) * (1 - np.exp(-m * .2)) ** 2 / m ** 2


def unit():
    """Wuhan's error unit, from its own printed limit on 1/r^3"""
    m = np.geomspace(1e-3, 900, 1500)
    s = np.trapezoid(m[:, None] ** 2 * plates(m), np.log(m), axis=0)
    b, e = s @ SEEN / (s @ s), (s @ s) ** -.5
    x = brentq(lambda x: norm.cdf((x - b) / e) - norm.cdf((-x - b) / e) - .683, 0, 50 * e)
    return 7.5e-5 / x


def roof(chi, l, power):
    x = np.array([chi(q) for q in l])
    like, g = np.exp(-(x - x.min()) / 2), l ** power
    c = np.concatenate([[0], np.cumsum((like[1:] + like[:-1]) / 2 * np.diff(g))])
    return [1e3 * float(np.interp(p, c / c[-1], l)) for p in (.683, .95)], float(chi(l[0]) - x.min())


def k16():
    c = unit()
    u = np.geomspace(1e-6, 3e3, 4000)

    def chi(w):
        ww = w(u) * u
        return lambda l: float(((SEEN - np.trapezoid(ww[:, None] * plates(u / l), np.log(u), axis=0) / c) ** 2).sum())
    l = np.linspace(2e-4, .06, 160)
    a, _ = roof(chi(grav), l, 2)
    b, _ = roof(chi(field(NU, LEAK if "k16" not in MUT else 1.8)), l, 2 + 2 * NU)
    return near(a[0], 9.8, .03) and near(a[1], 14.0, .03) and near(b[1], 31, .04), "Wuhan alone, 68 and 95: " \
        "gravity's own " \
        "%.1f, %.1f um; the separate field if as strong %.1f, %.1f" % (*a, *b)


def k17():
    p = os.path.join(D68, "lemmas", "check_gravity_853.py")
    if not os.path.exists(p):
        return True, "the record's instrument isn't here: not run"
    if "cg" not in MEMO:
        s = importlib.util.spec_from_file_location("cg853", p)
        MEMO["cg"] = importlib.util.module_from_spec(s)
        s.loader.exec_module(MEMO["cg"])
        o = MEMO["cg"].sea()
        MEMO["sea"] = (o["mu"], *MEMO["cg"].clean(o["M"], o["p"][0] - 1))
    mu, S, r = MEMO["sea"]
    P, lm, u = plates(mu) / unit(), np.log(mu), np.geomspace(1e-6, 4e3, 8000)

    def chi(w):
        a0 = w(u) * u * np.gradient(np.log(u))

        def f(l):
            q = np.log(u / l)
            ok = (q > lm[0]) & (q < lm[-1])
            i = np.searchsorted(lm, q[ok]) - 1
            t = (q[ok] - lm[i]) / (lm[1] - lm[0])
            a = np.bincount(i, a0[ok] * (1 - t), len(lm)) + np.bincount(i + 1, a0[ok] * t, len(lm))
            return ((r - a @ S) ** 2).sum() + ((SEEN - a @ P) ** 2).sum()
        return f
    l = np.linspace(2e-4, .07, 140)
    sep = field(NU, LEAK if "k17" not in MUT else 1.8)
    a, _ = roof(chi(grav), l, 2)
    b, g = roof(chi(sep), l, 2 + 2 * NU)
    c, g3 = roof(chi(field(NU, 2.3)), l, 2 + 2 * NU)
    d, _ = roof(chi(lambda x: x ** 3.3 / gamma(4.3)), l, 4.3)
    e, _ = roof(chi(lambda x: grav(x) + sep(x)), l, 2)
    need = (b[1] / a[1]) ** (2 + 2 * NU)
    ok = near(b[0], 24, .03) and near(b[1], 28, .03) and near(c[1], 22.2, .03) and near(d[1], 57, .04) \
        and near(e[1], 13.8, .03)
    return ok, "both balances, 68 and 95: gravity's own %.1f, %.1f um; separate field alone %.0f, %.0f (leak " \
        "2.3: %.0f, %.0f; " \
        "bare law (l/r)^4.3: %.0f, %.0f); both pulls at once %.1f, %.1f; best sign %.1f in chi^2; to lead it " \
        "must be over %.0f " \
        "times as strong" % (*a, *b, *c, *d, *e, max(g, g3), need)


# ------------------------------------------------------------------------------------------------ stars, holes, the next
def k18():
    add = lambda x, y: 2 * PI / (1 / x + 1 / y) / 1e3
    v = add(300, 360), add(83, 38), add(530, 780), 2 * PI * 230 / 1e3
    if "k18" in MUT:
        v = (2 * PI * 300 / 1e3,) + v[1:]
    return near(v[0], 1.03, .01) and near(v[1], .164, .01) and near(v[2], 1.98, .01) and near(v[3], 1.445, .01), \
        "1987's star, table 5 READ: %.2f km (%.2f to %.1f); 778's took pions alone by the bolder way, %.2f" % v


def k19():
    """V = -(M/r)(1 + s/r^2), s = 2 l^2/3; circular orbits and the plain quadrupole, by numbers"""
    s = 1e-4

    def ph(s, x):                                    # d ln terms: energy and shining as functions of x = w^(2/3)
        r = brentq(lambda r: r ** 3 * x ** 3 - (1 + 3 * s / r / r), .5 / x, 2 / x)
        return r, .5 * r * r * x ** 3 - (1 + s / r / r) / r
    x, d = .01, 1e-6
    de = lambda s: (ph(s, x * (1 + d))[1] - ph(s, x * (1 - d))[1]) / (2 * d * x)
    rate = lambda s: ph(s, x)[0] ** 4 * x ** 9 / de(s)                                   # dx/dt but for a number
    up = (rate(s) / rate(0) - 1) / (s * x * x)       # dx/dt = lead (1 + up s x^2)
    k = up * (1 / 4) / (1 / 40) * 2 / 3              # twice summed over v^3: v^-7 against v^-11
    psi = 15293365 / 508032 + 27145 / 504 * .242 + 3085 / 72 * .242 ** 2
    l = G * 15.1 * 1.98841e30 / C ** 2 * math.sqrt(.18 * psi / k) / 1e3
    return near(k, 200 / 3 if "k19" not in MUT else 50, .01) and near(l, 7.9, .02), "our term in the pitch %.1f " \
        "(200/3); " \
        "l under %.1f km" % (k, l)


def k20():
    def two(s, t, l):
        m = np.geomspace(1e-8, 80 * l / s + 80, 12000)
        return float(np.trapezoid(grav(m) * (l / m) ** 2 * np.exp(-m * s / l) * (1 - np.exp(-m * t / l)) ** 2 * m,
                                  np.log(m))) / t ** 2
    q = brentq(lambda l: two(1, 1, l) - .01, .01, 2)
    a, b, c = two(1, 1, .1), two(1, 1, 6.67e-4), two(1, 1, 1.)
    if "k20" in MUT:
        q *= 2
    return near(q, .247, .03) and near(a, 1.84e-3, .02) and near(b, 8.5e-8, .03), "known to 1 in 100, plates " \
        "see l down to " \
        "%.2f of their gap; at a gap of 1 um l of 1 um pulls %.2f of gravity, 0.1 um %.1e, the foot %.1e" % (q, c, a, b)


NEW = ("mg2026 cantilever2008 spheres2026 casimir2016 bounce2015 neutron2021 molecules2015 lageos2018 moon2012 "
       "mercury2012 "
       "gwtc4 doublepulsar shadow s2 oldns redgiant sun atlas2021").split()              # DIRECT's, not in INDEX


def k21():
    p = os.path.join(D68, "ELL-INDEX-890-ROADS.tsv")
    if not os.path.exists(p):
        return True, "tables not here: not run"
    r = list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))
    d = {x["id"] for x in csv.DictReader(open(os.path.join(D68, "ELL-DIRECT-890.tsv"), encoding="utf-8"),
                                         delimiter="\t")}
    ifs = sum(x["kind"].startswith("I") for x in r)
    dead = sum(x["kind"].startswith("D") for x in r)
    ok = (len(r), len({x["root"] for x in r}), ifs, dead) == (77, 15, 33, 23) and set(NEW) <= d \
        and len(set(NEW)) == (18 if "k21" not in MUT else 17)
    return ok, "INDEX: %d roads, %d roots, %d ifs, %d dead; DIRECT adds %d, SOURCE 3 (a bit, two whole pixels, " \
        "the bulk's own " \
        "beat): %d in all, on 17 roots" \
        % (len(r), len({x["root"] for x in r}), ifs, dead, len(NEW), len(r) + len(NEW) + 3)


PLACE = {"ell_chase.py": D68 + "/lemmas"}


def k22():
    page = os.path.join(D68, "CHECK-ELL-A-890.md")
    if not os.path.exists(page):
        return True, "page not here: not run"
    n, bad = 0, []
    for row in open(page, encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \|(.*)\|\s*$", row)
        if not m:
            continue
        name = os.path.basename(m[1])
        path = os.path.join(PLACE.get(name, D68), name)
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        flat = re.sub(r"\s+", " ", text)
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            n += 1
            old, new = old.replace("¦", "|"), new.replace("¦", "|")
            here = flat.count(old)
            if here > (0 if old not in new else 1) or "k22" in MUT:             # as seated: the old words are changed
                bad.append("%s: %d x %s" % (name, here, old[:50]))
    return n > 0 and not bad, \
        "%d wordings, each old one changed in the seated page%s" % (n, "; " + "; ".join(bad)
                                                                                                    if bad else "")


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22]


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for f in CHECKS:
            MUT.clear()
            MUT[f.__name__] = 1
            try:
                got = not f()[0]
            except Exception:
                got = True
            bad += not got
            print("%-4s %s" % (f.__name__, "caught" if got else "MISSED"))
        print("broken copies: %d of %d caught" % (len(CHECKS) - bad, len(CHECKS)))
        return bad
    bad = 0
    for f in CHECKS:
        ok, t = f()
        bad += not ok
        print("%-4s %s  %s" % (f.__name__, "ok " if ok else "BAD", t))
    print("checks: %d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
