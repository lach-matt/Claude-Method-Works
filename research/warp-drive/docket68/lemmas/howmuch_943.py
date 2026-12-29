#!/usr/bin/env python3
"""HOWMUCH-943: how much, for how long and by whose measure does position n's sky weigh on ours?  (item 943)
Own code; nothing taken over from other pages' scripts.
exact:    m02, m03, m05's law, m07, m08, m12, m13, m14
computed: m01, m04, m06, m09, m10, m11, m15, m16, m17
READ:     r, E, l (SHARE-873.tsv); walls 0.4 to 0.8 a thick each side (NEIGHBOURS-788, 0.3); 0.107 kinds
          (MANY-941, there 2603.13226); weight of matter like ours at most 0.10 to 0.26 (CHECK-WEIGHT-853, 3) or 0.1 to
          0.4 (its table 1); sky distances and the start's numbers: 2503.14738, table IV, eqs. A1, A2, 2
Every sum on the bulk takes one arrangement, held fixed for the sum, but for m05, m07.
Run: --selftest | --mutants | --words | --lint PAGE | --lean FILE
"""
import math
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import least_squares

C, G, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
R0, E0, ELL = (8.49e-18, 2.135e-16), (1.541e19, 6.127e17), (0.667e-9, 10.607e-6)
NU1 = 7 / 8 * (4 / 11) ** (4 / 3)                       # one kind of light neutrino beside light, by weight
KINDS = 1 / NU1 + 3.044                                  # a sky like ours, in kinds
MOST = 0.107
OB = 0.02237                                             # our ordinary matter, in units of 1.878e-26 kg/m3
PAIR = lambda q, f="%.2g": "; ".join(f % x for x in q)


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ---------------------------------------------------------------- 1. weaker gravity
def m01(bad=False):
    """what a sky like ours weighs, in kinds; the most warmth; the R under which a sky as warm as ours goes unseen"""
    early = 10.75 / 1.75                                 # when helium was made: all light things, one kind = 7/4
    power = 2 if not bad else 1
    rmax = (MOST / KINDS) ** (1 / power)
    warm = (MOST / KINDS) ** .25
    ok = near(KINDS, 7.45, 2e-3) and near(early, 6.14, 2e-3) and near(rmax, .12, 3e-3) and near(warm, .346, 2e-3)
    return ok, dict(kinds=KINDS, early=early, rmax=rmax, warm=warm, at=rmax ** 2 * KINDS)


def m02(bad=False):
    """a full sky weighs R^2 here; what reads x here reads 1/x there: by n's own law of growth, not by shared marks"""
    out = []
    for r in (.5, .12, .03, 2., 7.):
        a = math.sqrt(r)
        ours, theirs = 1.0, 1.0                          # each by its own metre
        gn = r * G                                       # n's strength by its own metre and clock
        # our law: pace^2 = (8 pi G/3)(ours + W); theirs: (pace/a)^2 = (8 pi gn/3)(theirs + V). One growth for both.
        # by marks both have, ours lies there with ours/a^4 a cubic own metre; so V is known, W is solved for
        v = ours / a ** (4 if not bad else 3)
        w = gn * (theirs + v) * a ** 2 / G - ours
        out.append((r, w, v))
    ok = all(near(w, r * r, 1e-12) and near(w * v, 1, 1e-12) for r, w, v in out)
    return ok, {("R%g" % r): (w, v) for r, w, v in out}


def m03(bad=False):
    """how far down, or along a wall, a strength R lies; d(n) must come out at 0.35 l (the record's)"""
    k = .5 if not bad else 1
    y = lambda r: k * math.log(1 / r)
    rows = {r: (y(r), [y(r) * l for l in ELL], [y(r) * l / q for l, q in zip(ELL, R0)]) for r in (.5, .12, .05, .01)}
    return near(rows[.5][0], .3466, 1e-3) and near(rows[.12][0], 1.06, 1e-3), rows


def m04(bad=False):
    """the hill at our plane: the push cut out by the hole's ball, over its weight; and that weight from its radius"""
    e = [3 * math.pi / 8 * q * q / l * C ** 4 / G for q, l in zip(R0, ELL)]
    push = [3 * C ** 4 / (4 * math.pi * G * l * l) for l in ELL]
    ball = 4 / 3 * math.pi if not bad else 4 * math.pi
    hill = [p * ball * q ** 3 for p, q in zip(push, R0)]
    share = [h / x for h, x in zip(hill, e)]
    ok = all(near(x, y, 3e-2) for x, y in zip(e, E0)) and all(near(s, 8 / (3 * math.pi) * q / l, 1e-9)
                                                              for s, q, l in zip(share, R0, ELL))
    ok &= near(hill[0], 1.7e11, 4e-2) and near(hill[1], 1.0e7, 7e-2)      # REACH-907's b5
    return ok, dict(hill=hill, share=share, push=push)


def m05(bad=False):
    """over the hill the hole falls by itself: time, speed and what is over at n's plane; by steps, against the law"""
    rows = {}
    for r in (.5, .12, .05, .01):
        zend, z, v, t = r ** -.5, 1.0, 0.0, 0.0
        dt = zend * 1e-4
        acc = lambda z, v: (1 - v * v) / z * (1 if not bad else 1.5)
        while z < zend:
            k1v, k1z = acc(z, v), v
            k2v, k2z = acc(z + k1z * dt / 2, v + k1v * dt / 2), v + k1v * dt / 2
            v += k2v * dt
            z += k2z * dt
            t += dt
        rows[r] = (t, v, 1 - math.sqrt(r), 1 / math.sqrt(r) - 1, [t * l / C for l in ELL])
    ok = all(near(q[0], math.sqrt(1 / r - 1), 2e-3) and near(q[1], math.sqrt(1 - r), 2e-3) for r, q in rows.items())
    return ok and near(rows[.5][2], .293, 2e-3), rows


def m06(bad=False):
    """n's plane bent up to ours at the hole only: a tube as wide as the hole, in E, for a whole push; and how wide a
    patch must be that stands by itself (flat bulk, height 1.31 of its neck)"""
    f = lambda r: quad(lambda s: math.exp(-s), 0, .5 * math.log(1 / r))[0]      # clocks along the tube
    e = [3 * math.pi / 8 * q * q / l * C ** 4 / G for q, l in zip(R0, ELL)]
    push = [3 * C ** 4 / (4 * math.pi * G * l * l) for l in ELL]
    area = 4 * math.pi if not bad else 2 * math.pi
    cost = {r: [area * q * q * p * l * f(r) / x for q, p, l, x in zip(R0, push, ELL, e)] for r in (.5, .12, .05, .01)}
    lift = 2 * quad(lambda s: 1 / math.sqrt((2 - s * s) * (1 + (1 - s * s) ** 2)) , 0, 1)[0]
    # u = 1/(1-s^2): int_1^inf du/sqrt(u^4-1) = int_0^1 2 ds / sqrt((2-s^2)(1+(1-s^2)^2))
    neck = .5 * math.log(1 / .12) / lift
    wide = [neck * l for l in ELL]
    still = [1.5 * C ** 4 / G * w * f(.12) ** 2 / x for w, x in zip(wide, e)]
    ok = all(near(c[0], c[1], 1e-9) and near(c[0], 8 / math.pi * (1 - math.sqrt(r)), 1e-9) for r, c in cost.items())
    return ok and near(lift, 1.31103, 1e-4), dict(cost={r: c[0] for r, c in cost.items()}, lift=lift, wide=wide,
                                                 still=still)


# ---------------------------------------------------------------- 2. time
def swing(k, m, depth, times):
    """one wave on a plane whose depth changes slowly: x'' + (k^2 + m^2 a^2) x = 0 by our marks; its energy there"""
    n = 200000
    t = np.linspace(0, times, n)
    dt = t[1] - t[0]
    a = depth(t / times)
    w2 = k * k + (m * a) ** 2
    x, p = 1.0, 0.0
    e = []
    for i in range(n - 1):
        p -= .5 * dt * w2[i] * x
        x += dt * p
        p -= .5 * dt * w2[i + 1] * x
        if i in (0, n - 2):
            e.append(.5 * (p * p + w2[i + 1] * x * x))
    return e[1] / e[0]


def m07(bad=False):
    """a plane sinks from our depth to R = 0.12: light on it keeps its whole weight on us, matter loses it as sqrt R"""
    a1 = math.sqrt(.12)
    way = lambda s: 1 + (a1 - 1) * (3 * s * s - 2 * s ** 3)
    light = swing(1.0, 0.0 if not bad else 1.0, way, 400.0)
    matter = swing(0.02, 1.0, way, 400.0)
    # and running: a light ray in a plane that moves at v down has k_t = k/sqrt(1 - v^2) by our marks: never less
    run = [1 / math.sqrt(1 - v * v) for v in (0, .5, .9)]
    ok = near(light, 1, 1e-6) and near(matter, a1, 2e-2) and min(run) == 1
    return ok, dict(light=light, matter=matter, a=a1, run=run)


def m08(bad=False):
    """a universe born with ours, out of one heat, in one gravity: as warm read from here at every depth (Tolman)"""
    r = .12
    here = 1.0
    own = here / math.sqrt(r) if not bad else here * math.sqrt(r)
    kinds = KINDS * (own * math.sqrt(r)) ** 4
    return near(kinds, KINDS, 1e-12) and near(own, 2.887, 1e-3), dict(own=own, kinds=kinds)


# the sky's own data
BAO = [(.295, 7.942, .075), (.510, 13.588, .167, 21.863, .425, -.459), (.706, 17.351, .177, 19.455, .330, -.404),
       (.934, 21.576, .152, 17.641, .193, -.416), (1.321, 27.601, .318, 14.176, .221, -.434),
       (1.484, 30.512, .760, 12.817, .516, -.500), (2.330, 38.988, .531, 8.632, .101, -.431)]
MU = np.array([.01041, .02223, .14208])
COV = 1e-9 * np.array([[.006621, .12444, -1.1929], [.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]])
WHITE = np.linalg.cholesky(np.linalg.inv(COV)).T
OG = 2.4728e-5                                           # our light, 2.7255 K
ONE = OG * NU1                                           # one kind
LOW = np.concatenate([np.linspace(0, 3, 1201)[:-1], np.geomspace(3, 1089.9, 2400)])
HIGH = np.geomspace(1089.9, 1e8, 4000)


def pace2(z, om, h, late, zon, what, de=(-1., 0.)):
    """our sky's pace squared, in units of (100 km/s/Mpc)^2; late: what comes to weigh from zon on; before that it is
    a store that doesn't thin"""
    m = .06 / (1.9516 * 8.617333e-5 * 1.0) / (1 + z)     # one neutrino of 0.06 eV
    nu = ONE * 3.044 / 3 * (1 + z) ** 4 * (2 + (1 + (.3173 * m) ** 1.83) ** (1 / 1.83))
    seen = om * (1 + z) ** 3 + OG * (1 + z) ** 4 + nu
    if what == "matter":
        add = late * OB * (1 + np.minimum(z, zon)) ** 3
    elif what == "warmth":
        add = late * ONE * (1 + np.minimum(z, zon)) ** 4
    else:
        add = late * np.ones_like(z)
    now = (om + OG + ONE * 3.044 / 3 * (2 + (1 + (.3173 * m * (1 + z)) ** 1.83) ** (1 / 1.83))
           + {"matter": late * OB, "warmth": late * ONE}.get(what, late))
    a = 1 / (1 + z)
    dark = (h * h - now) * a ** (-3 * (1 + de[0] + de[1])) * np.exp(-3 * de[1] * (1 - a))
    return seen + add + dark


def along(y, x):
    return np.concatenate([[0], np.cumsum(.5 * (y[1:] + y[:-1]) * np.diff(x))])


def theta(ob, om, h, late=0., zon=0., what="matter", de=(-1., 0.)):
    dm = along(2997.92458 / np.sqrt(pace2(LOW, om, h, late, zon, what, de)), LOW)
    cs = 1 / np.sqrt(3 * (1 + .75 * ob / OG / (1 + HIGH)))
    hi = pace2(HIGH, om, h, late, zon, what, de)
    rs = np.trapezoid(2997.92458 * cs / np.sqrt(hi), HIGH) + 2997.92458 * cs[-1] / math.sqrt(hi[-1]) * (1 + 1e8)
    return rs / dm[-1], dm


CAL = 0.0104110 / theta(.02237, .02237 + .1200, .6736)[0]


def misfit(p, late, zon, what, start=True, bend=False):
    ob, om, h = p[:3]
    de = (p[3], p[4]) if bend else (-1., 0.)
    th, dm = theta(ob, om, h, late, zon, what, de)
    rd = 147.05 * (ob / .02236) ** -.13 * (om / .1432) ** -.23
    out = list(WHITE @ (np.array([th * CAL, ob, om]) - MU)) if start else [(ob - .0223) / .0005]
    for row in BAO:
        z = row[0]
        d = np.interp(z, LOW, dm) / rd
        hh = 2997.92458 / math.sqrt(pace2(np.array([z]), om, h, late, zon, what, de)[0]) / rd
        if len(row) == 3:
            out.append(((z * d * d * hh) ** (1 / 3) - row[1]) / row[2])
        else:
            _, a, sa, b, sb, c = row
            u, v = (d - a) / sa, (hh - b) / sb
            out += [u, (v - c * u) / math.sqrt(1 - c * c)]
    if bend:
        out += [max(0, p[3] + p[4]) * 30]
    return np.array(out)


def fit(late, zon, what, start=True, bend=False, p0=None):
    p0 = p0 if p0 is not None else [.0223, .1415, .68] + ([-.6, -1.2] if bend else [])
    s = least_squares(misfit, p0, args=(late, zon, what, start, bend), x_scale=[1e-4, 1e-3, 5e-3] + [.1, .3] * bend)
    return 2 * s.cost, s.x


def most(zon, what, top, bend=False, n=13):
    """under what amount lie 95 in 100, if nought or more is asked; the reach is widened till the end is out of doubt"""
    out = reach(zon, what, top, bend, n)
    while out[2] > 1e-3 and top < 1e5:
        top *= 2
        out = reach(zon, what, top, bend, n)
    return out


def reach(zon, what, top, bend, n):
    grid = np.linspace(0, top, n)
    chi, p = [], None
    for g in grid:
        c, p = fit(g, zon, what, bend=bend, p0=p)
        chi.append(c)
    chi = np.array(chi)
    fine = np.linspace(0, top, 2001)
    like = np.exp(-.5 * (np.interp(fine, grid, chi) - chi.min()))
    cum = along(like, fine)
    return float(np.interp(.95, cum / cum[-1], fine)), float(chi[0] - chi.min()), float(like[-1])


WHENS = (1000., 100., 10., 1., .3)


def m09(bad=False):
    """what the sky's data allow for a sky that comes to weigh only from a time on. First the fit is tried on what its
    makers print: matter 0.2975 +- 0.0086 of the whole, h times the sound's reach 101.54 +- 0.73"""
    chi, p = fit(0., 0., "matter", start=False)
    om = (p[1] + .06 / 93.14) / p[2] ** 2
    hrd = p[2] * 147.05 * (p[0] / .02236) ** -.13 * (p[1] / .1432) ** -.23
    ok = abs(om - .2975) < .002 and abs(hrd - 101.54) < .15 and abs(chi - 10.2) < .6
    return (ok if not bad else abs(om - .3153) < .002), dict(om=om, hrd=hrd, chi=chi)


def m10(bad=False):
    """the most weight that may have come late, matter in our ordinary matter, warmth in kinds"""
    mat = {z: most(z, "matter", .30 if z > .5 else .8)[0] for z in WHENS}
    tops = {1000.: 4., 100.: 30., 10.: 250., 1.: 1500., .3: 4000.}
    war = {z: most(z, "warmth", tops[z])[0] for z in WHENS}
    free = most(1000., "matter", .5, bend=True, n=9)[0]
    push = [fit(g, 0., "push")[0] for g in (0., .1, -.1)]
    ok = mat[1000.] < .1 and war[10.] > 3 * KINDS and max(push) - min(push) < 1e-3 and free > mat[1000.]
    if bad:
        ok = war[1000.] > KINDS
    return ok, dict(mat=mat, war=war, free=free, push=push)


# ---------------------------------------------------------------- 3. a second gravity
def light_one(x, n=6000):
    """the two lowest masses, in 1/l, of gravity between two like tops with a floor between, bend 1/l, x reaches down
    to the floor and x up again: -(a^4 f')' = m^2 a^2 f, by steps"""
    y = np.linspace(0, 2 * x, n + 1)
    h = y[1] - y[0]
    a = np.exp(-np.minimum(y, 2 * x - y))
    mid = np.exp(-np.minimum(y[:-1] + h / 2, 2 * x - y[:-1] - h / 2)) ** 4
    d = np.zeros(n + 1)
    d[:-1] += mid
    d[1:] += mid
    d /= h
    o = -mid / h
    wt = a * a * h
    wt[0] /= 2
    wt[-1] /= 2
    s = 1 / np.sqrt(wt)
    v = eigh_tridiagonal(d * s * s, o * s[:-1] * s[1:], select="i", select_range=(0, 1))[0]
    return math.sqrt(max(v[1], 0))


def m11(bad=False):
    """the faint tie: m = 2 sqrt2 e^(-2x)/l; the way across; what the floor owes, by our marks"""
    ok = all(near(light_one(x), 2 * math.sqrt(2) * math.exp(-(2 if not bad else 1) * x), 2e-2) for x in (2.5, 3.5))
    far = C / (67.4e3 / 3.0857e22)                     # as far as light goes in one growth of our sky
    down = [math.sqrt(2 * math.sqrt(2) * far / l) for l in ELL]      # 1/clock's pace on the floor
    t = [2 * l * d / C for l, d in zip(ELL, down)]
    deep = [2 * math.log(d) for d in down]
    owes = 3 * C ** 4 / (32 * math.pi * G * far ** 2)
    whole = 3 * C ** 4 / (8 * math.pi * G * far ** 2)
    # pulls: a heavy wave pulls still weight 2/3 where a light one pulls 1/2, and light alike (1 and 1)
    own, cross, bent = .5 * .5 + .5 * 2 / 3, .5 * .5 - .5 * 2 / 3, .5 + .5
    share = lambda z: (1 / math.sqrt(.315 * (1 + z) ** 3 + 9.2e-5 * (1 + z) ** 4 + .685)) ** 2
    ok &= near(cross / own, -1 / 7, 1e-9) and near(bent / own / 2, 6 / 7, 1e-9)
    return ok, dict(t=t, deep=deep, owes=owes / whole, cross=cross / own, bent=bent / own / 2, first=share(1089.9))


def m12(bad=False):
    """slope^2 = (a/l)^2 + pace^2: for a sky that grows it is never nought, so no floor; for one that falls back it is"""
    sign = 1 if not bad else -1
    a = np.linspace(1e-9, 1, 100001)
    hl = .1
    grows = np.min(a * a + sign * hl * hl) > 0
    back = np.min(np.abs(a * a - hl * hl)) < 1e-6
    return grows and back, {}


# ---------------------------------------------------------------- 4. a push that takes it off
def m13(bad=False):
    """a push doesn't thin: what cancels a warm sky at 1 MeV stops our growth at once; and what it leaves later"""
    kinds_all = 2 * 10.75 / 1.75                         # ours and theirs when helium was made
    need = 10.75 / 1.75
    stop = (need / kinds_all) ** (.25 if not bad else 1)
    hole = .060 * 10.75 / 1.75                           # READ 1607.06858: at most -6.0 in 100, before the pairs went
    return near(stop, .841, 1e-3), dict(stop=stop, hole=hole, short=need / hole)


# ---------------------------------------------------------------- 5. the superposition
def m14(bad=False):
    """three arrangements: ours alone with the README here; both skies, README here; both skies, README at n. A law that
    leaves skies standing joins the last two only. How much weight is found, and with it where the README is"""
    w = np.diag([0., 1., 1.])
    h = np.array([[0, 0, 0], [0, 0, .3], [0, .3, 0]], float)
    if bad:
        h[0, 2] = h[2, 0] = .3
    ev, u = np.linalg.eigh(h)
    psi0 = np.array([math.sqrt(.5), math.sqrt(.5), 0])
    psi = u @ (np.exp(-1j * ev * math.pi / .6) * (u.T @ psi0))
    p = abs(psi) ** 2
    mean = float((p * np.diag(w)).sum())
    return near(p[2], .5, 1e-9) and near(mean, .5, 1e-9), dict(arrives=float(p[2]), mean=mean, share=MOST / KINDS)


# ---------------------------------------------------------------- 6. the positions
def m15(bad=False):
    """each by its own measure: the most warmth 0.346/sqrt R (0.394 where there are no light neutrinos), and how full,
    if its matter may weigh 0.10; 0.26 of ours"""
    want = dict(x=(1, 0), c=(1, 0), d=(.5, 0), y=(.31, 0), b=(.20, 0), a=(1, 0), z=(1, 1), twelve=(.12, 0),
                five=(.05, 0), one=(.01, 0))
    out = {}
    for k, (r, no) in want.items():
        kinds = KINDS if not no else 1 / NU1
        read = (MOST / kinds) ** .25
        out[k] = (read, read / math.sqrt(r) if not bad else read, .10 / r ** 2, .26 / r ** 2, r * r)
    ok = near(out["d"][1], .49, 1e-2) and near(out["b"][1], .774, 1e-2) and near(out["twelve"][1], 1, 2e-3)
    return ok and near(out["z"][0], .394, 5e-3), out


def m16(bad=False):
    """many skies, each as warm and full as ours by its own measure: how weak each must be"""
    p = .5 if not bad else .25
    r = {n: (MOST / KINDS / n) ** p for n in (1, 2, 8, 80)}
    return all(near(n * q * q * KINDS, MOST, 1e-9) for n, q in r.items()), r


def m17(bad=False):
    """along a wall: from which R on two walls no longer lie in each other, each 0.4 to 0.8 a thick on each side"""
    clear = [math.exp(-2 * 2 * t) if not bad else math.exp(-2 * t) for t in (.4, .8)]
    inside = [d < 2 * t for d in (.5 * math.log(2), .5 * math.log(1 / .12)) for t in (.4, .8)]
    return near(clear[0], .2019, 1e-3) and inside == [True, True, False, True], dict(clear=clear)


CHECKS = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12, m13, m14, m15, m16, m17]


def words():
    v = {f.__name__: f()[1] for f in CHECKS}
    a, d, h, f = v["m01"], v["m03"], v["m04"], v["m05"]
    print("kinds %.2f, at helium %.2f; warmth %.3f; R %.4f, a full sky there weighs %.4f of our matter, %.0f times less "
          "than ours there" % (a["kinds"], a["early"], a["warm"], a["rmax"], a["rmax"] ** 2, a["rmax"] ** -2))
    for r in (.5, .12, .05, .01):
        print("R %.2f: %.2f l down = %s m = %s radii; fall %.2f l/c = %s s, at %.3f c, over %.2f E, there read %.2f E; "
              "E reads %.2f there; tube %.2f E" % (r, d[r][0], PAIR(d[r][1]), PAIR(d[r][2]), f[r][0], PAIR(f[r][4]),
                                                  f[r][1], f[r][2], f[r][3], r ** -.5, v["m06"]["cost"][r]))
    print("hill %s J = %s E" % (PAIR(h["hill"]), PAIR(h["share"])))
    print("patch that stands by itself: lift %.3f necks; %s m; %s E" % (v["m06"]["lift"], PAIR(v["m06"]["wide"]),
                                                                       PAIR(v["m06"]["still"])))
    print("sinking to 0.12: light keeps %.6f, matter %.3f (root R %.3f)" % (v["m07"]["light"], v["m07"]["matter"],
                                                                           v["m07"]["a"]))
    print("born with us, at 0.12: own thermometer %.2f, still %.2f kinds" % (v["m08"]["own"], v["m08"]["kinds"]))
    s, m = v["m09"], v["m10"]
    print("fit tried: matter %.4f, h r %.2f, chi2 %.1f" % (s["om"], s["hrd"], s["chi"]))
    age = lambda z: quad(lambda q: 1 / (1 + q) / math.sqrt(.315 * (1 + q) ** 3 + 9.2e-5 * (1 + q) ** 4 + .685), z,
                         np.inf)[0] * 14.5
    for z in WHENS:
        print("from 1+z = %g (our sky %.3g billion years old): matter under %.3f of our ordinary; warmth under %.3g "
              "kinds = %.2f of our warmth" % (1 + z, age(z), m["mat"][z], m["war"][z], (m["war"][z] / KINDS) ** .25))
    print("matter from the start on, if dark energy may change: %.3f; push: misfit changes by %.1e" % (
        m["free"], max(m["push"]) - min(m["push"])))
    print("a sky as warm as ours today weighs %.2e of our ordinary matter, %.1e of all" % (KINDS * ONE / OB,
                                                                                         KINDS * ONE / .4543))
    print("neutrino limit read as late matter: 0.163 eV = %.3f, 0.064 eV = %.3f" % (.163 / 93.14 / OB, .064 / 93.14
                                                                                  / OB))
    g = v["m11"]
    print("second gravity: way across %s s, planes %s l apart; floor owes %.2f of our sky's whole weight, by our marks; "
          "cross pull %.3f of own; light bent %.3f; share at the oldest light %.1e" % (
              PAIR(g["t"]), PAIR(g["deep"], "%.0f"), g["owes"], g["cross"], g["bent"], g["first"]))
    q = v["m13"]
    print("push against warmth: growth stops at %.2f MeV; hole of the bulk lends %.2f kinds, %.0f times short" % (
        q["stop"], q["hole"], q["short"]))
    print("superposition: arrives %.2f, mean weight %.2f; share allowed by the mean %.4f" % (
        v["m14"]["arrives"], v["m14"]["mean"], v["m14"]["share"]))
    for k, q in v["m15"].items():
        print("%-7s read from here %.3f; own %.2f; full at most %.2g to %.2g; a full one weighs %.4f" % ((k,) + q))
    print("many: " + ", ".join("%d: %.3f" % x for x in v["m16"].items()))
    print("walls clear from R %.2f, surely from %.3f" % tuple(v["m17"]["clear"]))


def selftest():
    good = True
    for f in CHECKS:
        t = time.time()
        ok = bool(f()[0])
        good &= ok
        print("%s %s %.1f s" % (f.__name__, "ok" if ok else "FAILS", time.time() - t))
    print("%d checks, %s" % (len(CHECKS), "all pass" if good else "NOT all pass"))
    return good


def mutants():
    caught = 0
    for f in CHECKS:
        try:
            ok = bool(f(True)[0])
        except (ValueError, ZeroDivisionError, FloatingPointError):
            ok = False
        caught += not ok
        print("%s broken: %s" % (f.__name__, "caught" if not ok else "NOT CAUGHT"))
    print("%d of %d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


BROKEN = [("same (u * s, t * s) (u, t)", "same (u * s, t) (u, t)"), ("same (k * a, a) (k * b, b)", "same (k * a, 1) "
    "(k * b, 1)"),
          ("m * a < m * b :=", "m * b < m * a :="), ("most * a < k * a :=", "k * a < most * a :="),
          ("a * a + p * p ≠ 0 :=", "a * a - p * p ≠ 0 :="), ("w1 = w2 := by omega", "w1 = w2 + 1 := by omega"),
          ("  kb : x.b = y.b   -- the", "  kb : x.a = y.a   -- the"), ("(x.b = true → 0 < x.w)", "(x.b = true → 0 ≤ "
              "x.w)"),
          ("p.2.at_ = Side.ours) := by", "p.2.at_ = Side.theirs) := by")]


def lean(path):
    """the Lean file passes, and every broken copy is refused"""
    import os
    import subprocess
    import tempfile
    exe, text = "/root/sci/bin/lean/lean", open(path, encoding="utf-8").read()
    run = lambda f: subprocess.run([exe, f], capture_output=True, timeout=50).returncode == 0
    good, refused = run(path) and "sorry" not in text and "axiom " not in text, 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(BROKEN):
            assert text.count(a) == 1, a
            f = os.path.join(d, "B%d.lean" % i)
            open(f, "w", encoding="utf-8").write(text.replace(a, b))
            refused += not run(f)
    print("Lean: %s; %d of %d broken copies refused" % ("passes" if good else "FAILS", refused, len(BROKEN)))
    return good and refused == len(BROKEN)


def lint(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    while lines and not lines[-1]:
        lines.pop()
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.lstrip().startswith("|")]
    text = "\n".join(lines)
    last = text[text.rfind("**For M, in plain words.**"):]
    n = len(last.split()) - 5
    print("%d lines; too long: %s; For M: %d words" % (len(lines), long, n))
    return len(lines) <= 175 and not long and n <= 150


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--words" in a:
        words()
    elif "--lint" in a:
        sys.exit(not lint(a[a.index("--lint") + 1]))
    elif "--lean" in a:
        sys.exit(not lean(a[a.index("--lean") + 1]))
    elif "--mutants" in a:
        sys.exit(not mutants())
    else:
        sys.exit(not selftest())
