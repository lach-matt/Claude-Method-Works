#!/usr/bin/env python3
"""check_weigh_943.py: second reader of HOWMUCH-943, LINK-943, OTHER-944, SEEN-945 (items 943 to 945, 948).  Own code;
the first sums (weights, fall, tube, helium, fit, strip) were made before the four scripts were opened.
--selftest: every check;  --mutants: every check with its broken part must fail;  --words: the page's numbers, and every
quote of its change table stands once;  --lean: CheckWeigh943.lean passes, its broken copies are refused.
Each sum on the bulk takes one arrangement, held fixed for the sum.  Pairs: l = 0.667 nm, an example; 10.607 um."""
import itertools, math, os, re, subprocess, sys, tempfile, time, warnings
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize
warnings.simplefilter("ignore")
C, G, HB, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.380649e-23
ELL, RAD, E = (0.667e-9, 10.607e-6), (8.49e-18, 2.135e-16), (1.541e19, 6.127e17)
NU = 7 / 8 * (4 / 11) ** (4 / 3)                         # one kind of light neutrino over light, by weight
KINDS, MOST, DARK = 1 / NU + 3.044, 0.107, 5.36          # a sky like ours; allowed (95 in 100); unseen over ordinary
H0, OM = 68.17e3 / 3.0857e22, 0.303
OG = 2.4728e-5; OB = 0.02237; HL = 0.6817
OR = OG * (1 + 3.044 * NU) / HL ** 2; OL = 1 - OM - OR
YR = 3.15576e7
near = lambda a, b, t: abs(a - b) <= t * abs(b)
N = {}


# ---- 1. the weights ------------------------------------------------------------------------------------------------
def w01(bad=False):
    """any sky, by its own values: its strength R, how much it holds a cubic metre of its own; both books from the
    one law of
    growth, and the limits.  Kinds of heat are free: only the weight counts"""
    ok = True
    rng = np.random.default_rng(1)
    for _ in range(200):                                  # any values, not the eight
        R, atoms, heat, push = rng.uniform(.01, 9), *rng.lognormal(0, 1, 3)
        here = R * R * (atoms + heat + push)              # what it weighs on us, our metre
        ours = rng.lognormal(0, 1)
        grow_here = G * (ours + here)                     # our pace squared
        grow_there = (R if not bad else 1) * G * (atoms + heat + push + ours / R ** 2)
        ok &= near(grow_there * R, grow_here, 1e-12)      # one growth, their clock runs at root R of ours
        x, y = here / ours, (ours / R ** 2) / (atoms + heat + push)
        ok &= near(x * y, 1, 1e-12)
    cap = lambda lim, k=KINDS: (lim / k) ** .25
    N.update(warm=cap(MOST), rmax=(MOST / KINDS) ** .5, loose=(.3 / KINDS) ** .5, part=KINDS / MOST, bare=cap(MOST,
        1 / NU),
             eight=(MOST / 8 / KINDS) ** .5, full=(math.sqrt(.10), math.sqrt(.26)))
    return ok and near(N["warm"], .346, .01) and near(N["rmax"], .12, .01) and near(N["loose"], .20, .01)


def w02(bad=False):
    """one amount, two readings: E over root R there; the beat reads root R there; so amount x beat is one number,
    for any R"""
    ok = True
    for R in (.003, .12, .5, 1, 2, 7, 90):
        s = math.sqrt(R); beat = math.sqrt(HB * G / C ** 5)
        there = E[0] / s * (math.sqrt(HB * R * G / C ** 5) if not bad else beat)
        ok &= near(there, E[0] * beat, 1e-12) and near(math.sqrt(HB * R * G / C ** 5), s * beat, 1e-12)
    N["planck"] = [e * math.sqrt(HB * G / C ** 5) / HB for e in E]
    return ok


# ---- 2. the ways there ----------------------------------------------------------------------------------------------
def w03(bad=False):
    """down the depth: by steps, a body let go at our plane, till n's plane at R = 0.12; hill; tube"""
    z1, t, z = 1 / math.sqrt(.12), 0.0, 1.0               # in l; own height 1/z; the kept energy 1
    dz = (z1 - 1) / 400000
    zs = np.arange(1 + dz / 2, z1, dz)
    pace = np.sqrt(1 - 1 / zs ** 2) if not bad else np.full_like(zs, 1.0)
    t = float(np.sum(dz / pace))
    N["fall"] = [t * l / C for l in ELL]
    N["pass"] = math.sqrt(1 - .12); N["extra"] = 1 - math.sqrt(.12); N["reads"] = 1 / math.sqrt(.12)
    push = [3 * C ** 4 / (4 * math.pi * G * l * l) for l in ELL]
    N["hill"] = [p * 4 / 3 * math.pi * r ** 3 / e for p, r, e in zip(push, RAD, E)]
    tube = [quad(lambda y: p * 4 * math.pi * r * r * math.exp(-y / l), 0, 1.0601 * l)[0] / e for p, r, l,
        e in zip(push, RAD, ELL, E)]
    N["tube"] = tube[0]
    return near(t, math.sqrt(1 / .12 - 1), 2e-3) and near(tube[1], 8 / math.pi * (1 - math.sqrt(.12)),
        2e-3) and near(N["hill"][0], 1.08e-8, .02)


def w04(bad=False):
    """along a wall: where R = 0.12 and 0.20 lie, told in the bulk's least length (a wall reaches 1.7 to 3.5 of them:
    the pixel,
    2/root 3 of a wall's reach, is 2.0 to 4.0, READ SCALE-932); E still counts 2.9 there"""
    a = [x * math.sqrt(3) / 2 for x in (2.0, 4.0)]
    far = lambda R: .5 * math.log(1 / R)
    N["grains"] = [far(.12) * x for x in a] if not bad else [far(.12) * x * 1e10 for x in a]
    N["grains2"] = [far(.20) * x for x in a]
    N["clear"] = [math.exp(-2 * 2 * w) for w in (.4, .8)]
    return max(N["grains"]) < 4 and near(N["clear"][0], .20, .02) and near(N["clear"][1], .041, .02)


def w05(bad=False):
    """two gravities tied faintly, the reach as long as today's sky: what the README sheds by the plain linear law
    (my own
    derivation: 2/(3 pi) x 4 x int w^4 e^-w2 with the wave's own strength half ours; LINK's 0.28 to a factor of 2),
    and how it
    comes to the floor, against the floor's own push in a cube of a reach"""
    lam = C / H0; num = 4 / (3 * math.pi) * quad(lambda w: w ** 4 * math.exp(-w * w), 0, 30)[0]
    N["roll"], N["shed"], N["floor"] = [], [], []
    for e, l in zip(E, ELL):
        up = math.sqrt(2 * math.sqrt(2) * lam / l); t = 2 * l * up / C
        N["roll"].append(t); N["shed"].append(num * G * e * lam ** 4 / (C ** 9 * t ** 5) if not bad else 1e-3)
        N["floor"].append(4 * math.pi * G * e * up / (3 * C ** 4 * l))
    return min(N["shed"]) > 1e20 and N["floor"][0] > 100 and N["floor"][1] < 1e-4


# ---- 3. late warmth ---------------------------------------------------------------------------------------------------
def age(z):
    return quad(lambda a: 1 / (a * H0 * math.sqrt(OM / a ** 3 + OR / a ** 4 + OL)), 0, 1 / (1 + z), limit=200)[0] / YR


def w06(bad=False):
    """a neighbour of our strength that turns its own weight into heat till it is as warm as we: how much that takes"""
    heat = KINDS * NU * OG / OB                            # our heat over our atoms, by weight, today
    take = lambda z: heat * ((1 + z) if not bad else 1)
    at = lambda yr: brentq(lambda z: age(z) - yr, 1e-9, 2000)
    N["now"] = take(0) / .1; N["z40"], N["z16"] = at(4e7), at(1.6e7)
    N["w40"], N["w16"] = take(N["z40"]), take(N["z16"])
    ztenth = .1 * .1 / heat - 1; N["ttenth"] = age(ztenth) / 1e9
    N["burn"] = .75 * .007                                 # all its hydrogen to helium, of its weight (0.007 recalled)
    return N["w40"] > .09 and N["w16"] > .18 and N["now"] > 3 * N["burn"]


BAO = [(.295, None, None, 7.942, .075, 0), (.510, 13.588, .167, 21.863, .425, -.459), (.706, 17.351, .177, 19.455,
    .330, -.404),
       (.934, 21.576, .152, 17.641, .193, -.416), (1.321, 27.601, .318, 14.176, .221, -.434), (1.484, 30.512, .760,
           12.817, .516, -.500),
       (2.330, 38.988, .531, 8.632, .101, -.431)]        # 2503.14738, table IV: recalled first, then held against m09's
MU = np.array([.01041, .02223, .14208])
IC = np.linalg.inv(1e-9 * np.array([[.006621, .12444, -1.1929], [.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))
XG, WG = np.polynomial.legendre.leggauss(48); CK = 2997.92458; CAL = [1.0]


def misfit(p, amt, zon, kind, store):
    h, wb, wbc = p; last = {}

    def e2(z):
        m = .06 / 1.676e-4 / (1 + z)
        on = 1.0147 * NU * OG * (1 + (.3173 * m) ** 1.83) ** (1 / 1.83)
        zz = np.minimum(z, zon); on_ = (z < zon) | store
        more = np.where(on_, amt * (OB * (1 + zz) ** 3 if kind == "m" else NU * OG * (1 + zz) ** 4), 0)
        return wbc * (1 + z) ** 3 + (OG * (1 + 2.0294 * NU) + on) * (1 + z) ** 4 + more
    ol = h * h - float(e2(np.array(0.)))
    pace = lambda z: np.sqrt(e2(z) + ol) / CK

    def way(z):
        cut = [0] + ([math.log1p(zon)] if 0 < zon < z else []) + [math.log1p(z)]; tot = 0
        for a, b in zip(cut, cut[1:]):
            n = int(b - a) + 1
            for k in range(n):
                u = (a + (b - a) * (k + .5) / n) + (b - a) / n / 2 * XG
                tot += (b - a) / n / 2 * np.sum(WG * np.exp(u) / pace(np.exp(u) - 1))
        return tot
    zs = 1048 * (1 + .00124 * wb ** -.738) * (1 + .0783 * wb ** -.238 / (1 + 39.5 * wb ** .763) * wbc ** (.560 / (1
        + 21.1 * wb ** 1.81)))
    a = (XG + 1) / 2 / (1 + zs)
    sound = np.sum(WG / 2 / (1 + zs) / (a * a * np.sqrt(wbc / a ** 3 + OG * (1 + 3.044 * NU) / a ** 4) / CK
        * np.sqrt(3 * (1 + .75 * wb / OG * a))))
    th = sound / way(zs) * CAL[0]
    rd = 147.05 * (wb / .02236) ** -.13 * (wbc / .1432) ** -.23
    v = np.array([th, wb, wbc]) - MU; c2 = float(v @ IC @ v)
    for z, m, sm, hh, sh, rho in BAO:
        dm, dh = way(z), 1 / float(pace(np.array(z)))
        if m is None:
            c2 += (((z * dm * dm * dh) ** (1 / 3) / rd - hh) / sh) ** 2
        else:
            q, r = (dm / rd - m) / sm, (dh / rd - hh) / sh; c2 += (q * q + r * r - 2 * rho * q * r) / (1 - rho * rho)
    return c2, th


def best(amt, zon, kind, store, x0=(0, 0, 0)):
    s, sc = np.array([.6834, .0224, .13987]), np.array([.005, 1e-4, 1e-3])
    r = minimize(lambda q: misfit(s + q * sc, amt, zon, kind, store)[0], x0, method="BFGS", options=dict(gtol=1e-3))
    return r.fun, r.x


def w07(bad=False):
    """my own fit: most weight that may start to count late, 95 in 100, taken from a store that didn't thin; and with
    no store"""
    CAL[0] = 1.0; CAL[0] = .0104110 / misfit((.6736, .02237, .14237), 0, 0, "m", False)[1]
    N["late"] = {}
    for zon, tops in ((1000, (.12, 14)), (100, (.12, 30)), (10, (.16, 130)), (1, (1., 1800))):
        for kind, top in zip("mr", tops):
            for store in ((True, False) if zon == 1 else (True,)):
                xs = np.linspace(0, top, 9); x0 = (0, 0, 0); c = []
                for x in xs:
                    f, x0 = best(x, zon, kind, store, x0); c.append(f)
                c = np.array(c); xf = np.linspace(0, top, 2001)
                co = np.polyfit(xs, c, 3); L = np.exp(-(np.polyval(co, xf) - np.polyval(co,
                    xf).min()) / 2); cdf = np.cumsum(L) / L.sum()
                N["late"][zon, kind, store] = float(xf[np.searchsorted(cdf, .95)])
    q = N["late"]; page = {(1000, "m"): .045, (100, "m"): .042, (10, "m"): .060, (1, "m"): .30, (1000, "r"): 5., (100,
        "r"): 9.3, (10, "r"): 41, (1, "r"): 530}
    return all(near(q[z, k, True], v if not bad else 3 * v, .45) for (z, k), v in page.items())


# ---- 4. their first minutes
# --------------------------------------------------------------------------------------------
ME, Q, HBS, GN = .51099895, 1.29333236, 6.582119569e-22, 6.70883e-45
NET = {}


def _net():
    if NET: return
    Tg = np.geomspace(3e-3, 40, 420); y = np.linspace(0, 60, 6001)[1:]; dy = y[1] - y[0]
    re_, pe = [], []
    for T in Tg:
        e = np.sqrt(y * y + (ME / T) ** 2); f = 1 / (np.exp(np.minimum(e, 600)) + 1)
        re_.append(2 / math.pi ** 2 * np.sum(y * y * e * f) * dy); pe.append(2 / math.pi ** 2 * np.sum(y ** 4 / 3 / e
            * f) * dy)
    s4 = 4 * math.pi ** 2 / 45; aT = ((s4 + np.array(re_) + np.array(pe)) / s4) ** (-1 / 3)
    lna = np.log(aT / Tg)[::-1]
    NET.update(lna=lna, lT=np.log(Tg)[::-1], rho=(math.pi ** 2 / 15 + np.array(re_))[::-1])
    lo = np.linspace(0, math.sqrt(Q * Q - ME * ME), 2001)[1:-1]
    norm = np.sum(lo * lo * (Q - np.sqrt(lo * lo + ME * ME)) ** 2) * (lo[1] - lo[0])
    fd = lambda x: 1 / (np.exp(np.clip(x, -500, 500)) + 1); W = []
    for l, lt in zip(lna, NET["lT"]):
        T, Tn = math.exp(lt), (4 / 11) ** (1 / 3) * math.exp(-l)
        p = np.linspace(0, max(40 * T, 6), 8001)[1:]; e = np.sqrt(p * p + ME * ME); d = p[1] - p[0]; g, h = e - Q, e + Q
        W.append((np.sum(p * p * (h * h * fd(e / T) * fd(-h / Tn) + g * g * fd(-e / T) * fd(g / Tn))) * d / norm / 878.4,
                  np.sum(p * p * (g * g * fd(e / T) * fd(-g / Tn) + h * h * fd(-e / T) * fd(h / Tn))) * d / norm
                      / 878.4))
    NET["W"] = np.log(np.maximum(np.array(W), 1e-200))


def heat(l):
    """a sky's heat, its light x size = 1 today, at size e^l"""
    lt = np.interp(l, NET["lna"], NET["lT"]) if l < NET["lna"][-1] else -l
    if l < NET["lna"][0]: lt = -l + NET["lT"][0] + NET["lna"][0]
    return float(np.interp(l, NET["lna"],
        NET["rho"])) * math.exp(4 * lt) + 3.044 * 7 / 8 * math.pi ** 2 / 15 * (4 / 11) ** (4 / 3) * math.exp(-4 * l)


def rates(t):
    a = t ** (1 / 3); c = a * a; ex = lambda x: math.exp(max(-600, min(600, x)))
    return (4.742e4 * (1 - .8504 * t ** .5 + .4895 * t - .09623 * t ** 1.5 + 8.471e-3 * t * t - 2.8e-4 * t ** 2.5)
        if t < 20 else 2e4,
            2.65e3 / c * ex(-3.72 / a) * (1 + .112 * a + 1.99 * c + 1.56 * t + .162 * t * a + .324 * t * c),
            3.95e8 / c * ex(-4.259 / a) * (1 + .0979 * a + .765 * c + .525 * t + 9.61e-3 * t * a + .0167 * t * c),
            max(0, 4.17e8 / c * ex(-4.258 / a) * (1 + .0978 * a + .518 * c + .355 * t - .010 * t * a - .018 * t * c)),
            7.21e8 * max(.2, 1 - .508 * t ** .5 + .228 * t),
            1.063e11 / c * ex(-4.559 / a - (t / .0754) ** 2) * (1 + .092 * a - .375 * c - .242 * t + 33.82 * t * a
                + 55.42 * t * c) + 8.047e8 / c * ex(-.4857 / t),
            5.021e10 / c * ex(-7.144 / a - (t / .27) ** 2) * (1 + .058 * a + .603 * c + .245 * t + 6.97 * t * a
                + 7.19 * t * c) + 5.212e8 / t ** .5 * ex(-1.762 / t))


def helium(R=1., w=0., eta=6.1, twins=0, feel=True):
    """helium by weight at gravity R, their light w times ours read from here, eta own atoms a 1e10 grains of light"""
    _net(); T0 = 8.; l0 = float(np.interp(-math.log(T0), -NET["lT"], NET["lna"])); l1 = math.log(125.)
    hc = 197.3269804e-13; nb = eta * 1e-10 * 2 * 1.2020569 / math.pi ** 2 / hc ** 3; NA = 6.02214076e23
    Bd, Bt, Bh, Ba = 2.224566, 8.481798, 7.718043, 28.29561

    def go(x, Y):
        l = l0 + x; T = math.exp(np.interp(l, NET["lna"], NET["lT"])); n, p, d, t, h, a = Y
        wn, wp = (math.exp(np.interp(l, NET["lna"], NET["W"][:, k])) for k in (0, 1))
        # ours, in their marks: R^2 here / R^2
        rho = heat(l) * (1 + twins) + (heat(l + math.log(w)) if w and feel else 0)
        pace = math.sqrt(8 * math.pi / 3 * GN * R * rho) / HBS
        b = nb * math.exp(-3 * l); rb = b / NA; mu = lambda m: (m * 931.494 * T / (2 * math.pi) / hc ** 2) ** 1.5
        r = rates(T * 11.6045); k = lambda m, g, q: g * m ** 1.5 * math.exp(-q / T)
        f = (rb * r[0] * (n * p - d * 4 / 3 * mu(.5) * math.exp(-Bd / T) / b),
            rb * r[1] * (d * p - h * 3 * mu(2 / 3) * math.exp((Bd - Bh) / T) / b),
             rb * r[2] * (d * d / 2 - h * n / 2 * k(4 / 3, 9 / 4, Bh - 2 * Bd)),
                 rb * r[3] * (d * d / 2 - t * p / 2 * k(4 / 3, 9 / 4, Bt - 2 * Bd)),
             rb * r[4] * (h * n - t * p * k(1, 1, Bt - Bh)), rb * r[5] * (t * d - a * n * k(1.5, 3, Ba - Bt - Bd)),
                 rb * r[6] * (h * d - a * p * k(1.5, 3, Ba - Bh - Bd)))
        q = wn * n - wp * p
        return np.array([-q - f[0] + f[2] - f[4] + f[5], q - f[0] - f[1] + f[3] + f[4] + f[6],
            f[0] - f[1] - 2 * f[2] - 2 * f[3] - f[5] - f[6],
                         f[3] + f[4] - f[5], f[1] + f[2] - f[4] - f[6], f[5] + f[6]]) / pace
    n0 = 1 / (1 + math.exp(Q / T0)); b0 = nb * math.exp(-3 * l0)
    d0 = n0 * (1 - n0) * b0 * .75 / (469.5 * T0 / (2 * math.pi) / hc ** 2) ** 1.5 * math.exp(Bd / T0)
    y = solve_ivp(go, (0, l1 - l0), [n0, 1 - n0, d0, 1e-24, 1e-24, 1e-30], method="Radau", rtol=1e-4, atol=1e-12,
        first_step=1e-12).y[:, -1]
    return 4 * y[5], y[2] / y[1]


def under(R, W=.25, w=None):
    """under us, at the most warmth our start allows, or as warm as we by its own"""
    w = w or min((MOST / KINDS) ** .25, math.sqrt(R)); f = min(1, W / R ** 2)
    return helium(R, w, 6.1 * f * (math.sqrt(R) / w) ** 3, feel=FEEL[0])[0]


FEEL = [True]


def w08(bad=False):
    """SEEN's row 7, by my own net; ours; half our gravity held apart"""
    FEEL[0] = not bad
    N["ours"] = helium(); N["apart"] = helium(.5)[0]
    N["row7"] = [under(R) for R in (.03, .12, .5, 1, 2, 7)]; N["he02"] = under(.2)
    FEEL[0] = True
    return near(N["ours"][0], .245, .015) and near(N["ours"][1], 2.6e-5, .05) and near(N["apart"], .185, .02) and \
        all(near(a, b, .02) for a, b in zip(N["row7"], (.53, .43, .55, .59, .64, .68)))


# ---- 5. do the four say one thing
# ------------------------------------------------------------------------------------------
def w09(bad=False):
    """stars: a disc of their gas in a halo like ours (200 km/s, spin 0.035), as in SEEN's row 8 by my own algebra;
    warmth by its
    own measure; so the window by values"""
    share = 1 if not bad else 30

    def slow(R, f):
        got = .55 * min(1, math.sqrt(f * math.sqrt(R)))    # what gets down cools as weight x own pace
        return share * R * R * f / (1 + DARK) * got * 200 / (2 * math.e * .035)
    kelvin = lambda v: 1.22 * 1.6735e-27 * (v * 1e3) ** 2 / KB
    N["slow"] = [slow(R, min(1, .25 / R ** 2)) for R in (.03, .12, .5, 1, 2, 7)]
    N["kelvin"] = [kelvin(slow(R, 1)) for R in (.12, .15, .20, .31)]
    N["own"] = [(MOST / KINDS) ** .25 / math.sqrt(R) for R in (.12, .15, .20, .31, .5)]
    return all(near(a, b, .15) for a, b in zip(N["slow"], (.03, .8, 19, 11, 7,
        3))) and N["kelvin"][0] < 100 < N["kelvin"][1]


def w10(bad=False):
    """a sky that began by itself has ripples of its own; how much may it weigh (0.1 in 100 of the power out of step
    at most:
    READ in CHECK-MANY-941, for ripples wholly the other way round)"""
    cap = math.sqrt(1e-3 / 9) if not bad else 1.0          # out of step: 3 x its share
    N["free"] = [cap * DARK, cap * (1 + DARK)]
    return .05 < N["free"][0] < N["free"][1] < .07 and .12 ** 2 < N["free"][0] < .5 ** 2


def w11(bad=False):
    """what they find unseen: all that weighs here, their own part taken out"""
    W = (.0009, .0144, .25)
    N["unseen"] = [(1 + DARK) / x - (1 if not bad else 1 / x) for x in W]
    return near(N["unseen"][2], 24.4, .01) and near(N["unseen"][1], 441, .01)


def w12(bad=False):
    """the README's mark; one lump at the spot; the ball from here and by their metre"""
    kg = [1.472 * e / C ** 2 for e in (1.5e19, 6.1e17)]
    N["out"] = [math.sqrt(G * m / 1e-11) for m in kg]; N["light"] = .236 / 1.472
    N["lump"] = G * 70 / 1e-11 / 1.0 if not bad else 0.1
    d = 4e-9 * 5.972e24 / (4 / 3 * math.pi * 3.844e8 ** 3); s = math.sqrt(.12)
    here = (3 * 70 * s / (4 * math.pi * d)) ** (1 / 3) / 1e3
    N["ball"] = [(3 * 70 / (4 * math.pi * d)) ** (1 / 3) / 1e3, here, here * s]
    return near(N["out"][0], 40, .02) and near(N["ball"][1], 3.9, .02) and N["lump"] > 100


def w13(bad=False):
    """LINK's equation with a store in the bulk: any ties, any E; the far pulls all stay, n loses nothing, and yet
    the ties needn't be
    alike; with the store shut they must"""
    loose = 0; ok = True
    for a in itertools.product(range(3), repeat=2):
        for b in itertools.product(range(3), repeat=2):
            # what the bulk must take up of each gravity's pull
            gives = [x * 4 - y * 4 for x, y in zip(a, b)]
            keep = all(-4 * x + 4 * y + s == 0 for x, y, s in zip(a, b, gives))
            ok &= keep
            if a != b: loose += 1; ok &= any(gives)
            else: ok &= not any(gives)
            if bad: ok &= not any(gives)
    N["loose"] = loose if "loose" not in N else N["loose"]
    return ok and loose == 72


# ---- 6. another universe and l
# -------------------------------------------------------------------------------------------------
def w14(bad=False):
    """M's 932: a reach told in pixels, walls told in grains.  With our Planck length that gives l; reach beside
    reach doesn't"""
    lp = math.sqrt(HB * G / C ** 3); back = []; count = []
    for l in ELL:
        for k in (1.7, 3.5):                                              # a wall's reach in grains
            g = (lp * lp * l * k ** 3 * 2 / 15) ** (1 / 3); a = k * g; px = 2 / math.sqrt(3 / a ** 2 + 1
                / l ** 2); n = l / px
            count.append(n)

            def tie(lg):                                                  # given n and k only: find l
                g_ = math.exp(lg); l_ = n * 2 / math.sqrt(3) * k * g_ if not bad else l
                return math.log(lp * lp * l_ * (k * g_) ** 3 * 2 / 15) - 6 * lg
            lo, hi = tie(math.log(1e-34)), tie(math.log(1e-15))
            if lo * hi > 0: return False
            g_ = math.exp(brentq(tie, math.log(1e-34), math.log(1e-15))); back.append(n * 2 / math.sqrt(3) * k * g_ / l)
            if bad: back[-1] = 0
    N["pixels"] = count
    return all(near(x, 1, 1e-6) for x in back) and 5e15 < min(count) < 1e17 and 1e18 < max(count) < 1e20


def w15(bad=False):
    """the strip's width as our dark energy: the number of one field by my own sum over its waves, by differences of
    sizes"""
    zeta5 = sum(1 / k ** 5 for k in range(1, 4000)); one = 3 * zeta5 / (128 * math.pi ** 2)
    # by images: a field between two ends is a ring of twice the width, half of it: sum over windings
    # five ways of room, per spot
    f = lambda L: sum(3 / (4 * math.pi ** 2) / (2 * L * n) ** 5 for n in range(1, 400)) * L
    lam = (HB * C / (.697 * 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G))) ** .25
    N["strip"] = [(k * one) ** .25 * lam * 1e6 for k in ((1, 3, 12) if not bad else (.01, .03, .12))]
    return near(f(1.0), one, 1e-3) and min(N["strip"]) > 10.607


PS = np.geomspace(2e-3, 400, 90)


def split(x, fit=(1.369, 2.3255, -2.903), bend=3.):
    """OTHER's step, on its law, by stepping the waves' slopes through the depth: no Bessel functions"""
    s, m, m2 = fit; z0 = math.exp(x); tot = []; nu = math.sqrt(4 + m2)
    for p in PS:
        rhs = lambda t, y: [4 * y[0] - y[0] ** 2 + p * p * math.exp(2 * t) + m2, y[0]]
        u = solve_ivp(rhs, (math.log(1e-4 / max(p, 1)), 0), [2 + nu, 0], method="LSODA", rtol=1e-8, atol=1e-10).y[0, -1]
        r = solve_ivp(rhs, (0, x), [u, 0], method="LSODA", rtol=1e-9, atol=1e-11).y[:, -1]; u2, gu = r
        far = math.log(max(60 / p, 3 * z0))
        v2, v1 = solve_ivp(rhs, (far, 0), [1.5 - p * math.exp(far), 0], method="LSODA", rtol=1e-9, atol=1e-11,
            t_eval=[x, 0]).y[0]
        gv = math.log((u - v1) / (u2 - v2)) + 4 * x - gu; out = 0
        for th, sg in ((math.pi, 1), (0, -1)):
            for k in range(3):
                c = s * math.cos(th + 2 * math.pi * k / 3); b1, b2 = m + c, m - bend - c
                out += sg * (math.log1p(-(u - b1) / (v1 - b1) * (v2 + b2) / (u2 + b2) * math.exp(gv - gu))
                    + math.log(u2 + b2) + math.log(m + c - v2))
        tot.append(p ** 4 * out)
    d = math.log(PS[1] / PS[0]); return (sum(tot) - (tot[0] + tot[-1]) / 2) * d / (16 * math.pi ** 2)


def w16(bad=False):
    """its lengths: 6.1 um at 1.06 reaches, 6.5 at 1"""
    unit = (HB * C / 5.25e-10) ** .25 * 1e6
    N["step"] = [unit * abs(split(x, bend=3. if not bad else 2.)) ** .25 for x in (1.06, 1.)]
    return near(N["step"][0], 6.1, .02) and near(N["step"][1], 6.5, .02)


def w17(bad=False):
    """the ladder with a plane of one step: which rungs stay, by trying all threes of squares"""
    p, q, stay = 1, 0, []
    for j in range(5):
        want = 4 * p * p - 1
        got = any(math.isqrt(want - a * a - b * b) ** 2 == want - a * a - b * b for a in range(math.isqrt(want) + 1)
                  for b in range(a, math.isqrt(want - a * a) + 1)) if want > 0 else False
        stay.append(got); p, q = 2 * p + 3 * q, p + 2 * q
    return stay == ([True, False, True, False, True] if not bad else [True] * 5)


CHECKS = [w01, w02, w03, w04, w05, w06, w07, w08, w09, w10, w11, w12, w13, w14, w15, w16, w17]
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "CHECK-WEIGH-943.md")
flat = lambda t: re.sub(r"\s+(?:> )?", " ", t)


def place(name):
    return os.path.join(HERE, "..", name)


def words():
    text = open(PAGE).read(); f = flat(text); bad = 0; g = lambda *a: N[a[0]]
    want = [("0.346", N["warm"], .346, .01), ("0.12", N["rmax"], .12, .01), ("a fifth at 0.3", N["loose"], .20, .01),
            ("1 part in 70", N["part"], 70, .01), ("1.8 to 3.7", N["grains"][0], 1.8, .03), ("1.8 to 3.7",
                N["grains"][1], 3.7, .02),
            ("1e34; 1e22", math.log10(N["shed"][0]), 34, .01), ("1e34; 1e22", math.log10(N["shed"][1]), 22, .01),
            ("600", N["floor"][0], 600, .03), ("1e-5", N["floor"][1], 1.2e-5, .05), ("2 in 100 of its weight",
                N["now"], .02, .08),
            ("0.11", N["w40"], .106, .02), ("0.19", N["w16"], .193, .02), ("1.4 billion", N["ttenth"], 1.4, .02),
                ("1 in 200", N["burn"], .005, .06),
            ("0.035, 0.038, 0.055 and 0.29", N["late"][1000, "m", True], .035, .12), ("0.035, 0.038, 0.055 and 0.29",
                N["late"][100, "m", True], .038, .1),
            ("0.035, 0.038, 0.055 and 0.29", N["late"][10, "m", True], .055, .1), ("0.035, 0.038, 0.055 and 0.29",
                N["late"][1, "m", True], .29, .1),
            ("3, 8, 37 and 510", N["late"][1000, "r", True], 3, .15), ("3, 8, 37 and 510", N["late"][100, "r", True],
                8.4, .12),
            ("3, 8, 37 and 510", N["late"][10, "r", True], 37, .1), ("3, 8, 37 and 510", N["late"][1, "r", True], 510,
                .1),
            ("0.6 and 1,070", N["late"][1, "m", False], .6, .12), ("0.6 and 1,070", N["late"][1, "r", False], 1070, .12),
            ("0.243", N["ours"][0], .243, .01), ("0.53, 0.43, 0.55, 0.59, 0.63, 0.67", N["row7"][0], .53, .01),
                ("0.53, 0.43, 0.55, 0.59, 0.63, 0.67", N["row7"][1], .43, .015),
            ("0.53, 0.43, 0.55, 0.59, 0.63, 0.67", N["row7"][5], .67, .015), ("0.47", N["he02"], .47, .02), ("240 K",
                N["kelvin"][1], 240, .03), ("870 K", N["kelvin"][2], 870, .03),
            ("90 K", N["kelvin"][0], 90, .05), ("0.89 to 0.77", N["own"][1], .89, .01), ("0.89 to 0.77", N["own"][2],
                .77, .01), ("0.06", N["free"][0], .06, .1), ("24, 441 and 7,070", N["unseen"][2], 24.4, .01),
            ("24, 441 and 7,070", N["unseen"][1], 441, .01), ("24, 441 and 7,070", N["unseen"][0], 7066, .01),
                ("40; 8 m", N["out"][0], 40, .02),
            ("40; 8 m", N["out"][1], 8.2, .03), ("16 in 100", N["light"], .16, .01), ("1.3 km", N["ball"][2], 1.3,
                .04), ("6.14", N["step"][0], 6.14, .005), ("6.50", N["step"][1], 6.5, .005),
            ("1.7 E", N["tube"], 1.66, .02), ("2.9 E", N["reads"], 2.9, .01), ("0.65 E", N["extra"], .65, .01),
                ("0.3 to 0.5", N["full"][0], .316, .01), ("0.3 to 0.5", N["full"][1], .51, .01)]
    for t, v, w, tol in want:
        ok = t in f and near(v, w, tol); bad += not ok
        if not ok: print("WRONG", t, "here %.4g" % v, "" if t in f else "not on the page")
    q = 0
    for line in text.split("\n"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|\s*$", line)
        for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", m.group(2)) if m else ():
            q += 1
            if m.group(1).startswith("M-RULINGS"): continue                  # there they went into notes
            if new.startswith("- **Along a wall the hill"): continue         # mended since by STEP-943.md
            new = "Second reader: `CHECK-WEIGH-943.md`" if old.startswith("No second reader yet") else new
            c = flat(open(place(m.group(1))).read()).count(flat(new))        # worked in: the new words stand, once
            if c != 1: bad += 1; print("QUOTE stands", c, "times:", m.group(1), new[:80])
    rows = text.split("\n"); long_ = [i + 1 for i, l in enumerate(rows) if len(l) > 121 and not l.startswith("|")]
    fm = len(text.split("**For M, in plain words.**")[1].split())
    bad += bool(long_) + (len(rows) > 111) + (fm > 150)
    print("%d numbers, %d quotes, %d lines, too long: %s, for M %d words; %d wrong" % (len(want), q, len(rows) - 1,
        long_, fm, bad)); return bad


BROKEN = [("(back : ∀ g, d g = 0)", "(back : ∀ g, d g = d g)"), ("(keep : ∀ g, E * (c g true - c g false) + d g = 0) "
    ": (∀", "(keep : ∀ g, E * (c g true - c g false) + d g = 1) : (∀"),
          ("(∀ g, 1 * (c g true - c g false) + d g = 0) ∧ ¬", "(∀ g, d g = 0 ∧ 1 * (c g true - c g false) + d g = 0) "
              "∧ ¬"),
          ("(g0 : 0 < g) (g1", "(g0 : 0 ≤ g) (g1"), ("(h' : Tie p (n * (k * g')) (k * g') g')", "(h' : Tie (p + 1) (n "
              "* (k * g')) (k * g') g')"),
          ("(Eₙ * tₙ) = E * t", "(Eₙ * t) = E * tₙ"), ("s * s = 1", "s * s = 2"), ("(books R v j i) = 1", "(books R v "
              "i j) = 1"),
          ("total ≤ cap → w ≤ cap", "w ≤ cap → total ≤ cap")]


def lean():
    src = open(os.path.join(HERE, "CheckWeigh943.lean")).read()

    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "T.lean"); open(p, "w").write(t)
            r = subprocess.run(["/root/sci/bin/lean/lean", p], capture_output=True, text=True,
                timeout=55); return r.returncode, r.stdout
    rc, out = run(src); print("CheckWeigh943.lean", "passes" if rc == 0 else out[:600]); bad = rc != 0 or "sorry" in src
    for a, b in BROKEN:
        if src.count(a) != 1: print("NOT ONCE", a); bad += 1; continue
        rc, _ = run(src.replace(a, b)); bad += rc == 0; print("refused" if rc else "PASSED", b)
    return bad


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"; rc = 0
    if arg in ("--selftest", "--words", "--mutants"):
        for f in CHECKS:
            t = time.time()
            try: ok = bool(f(arg == "--mutants"))
            except Exception as x: ok = False; print(f.__name__, "broke:", repr(x)[:200])
            good = ok != (arg == "--mutants"); rc += not good
            if arg != "--words" or not good: print(("ok  " if good else "FAIL"), f.__name__,
                "%.1f s" % (time.time() - t))
        print(len(CHECKS), "checks" if arg != "--mutants" else "broken copies,", rc,
            "wrong" if arg != "--mutants" else "missed")
    if arg == "--selftest": print({k: (["%.4g" % x for x in v] if isinstance(v, (list, tuple)) else v) for k,
        v in N.items()})
    if arg == "--words": rc += words()
    if arg == "--lean": rc += lean()
    sys.exit(bool(rc))
