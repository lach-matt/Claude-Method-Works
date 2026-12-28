#!/usr/bin/env python3
"""cells_872.py -- item 872: how many cells (single universes) there are, and could be.  Page: CELLS-872.md.
Own code; nothing of the record's scripts is imported.
  exact    : b1 bits of a sky with an edge; b2 the bulk holds the same bits, however many planes; b3 in 8D;
             b5 no last number without a floor; b8 the depth's stair; b10 the grains of the hidden room; b11 how many
             grains carry gravity's chance; b14 the sums of arrangements; b15 the two printed rules on a chain of slots
  computed : b4 bits of a universe that lasts N beats; b6 how sharp a plane's place is; b9 planes that push as ours do;
             b12 what a further plane does to our gravity; b13 all eleven in one stair
  estimate : b7 kinds told apart; b12's 10.5; 0.9; b16 the shares (every range and window in it is a choice)
  READ     : a = 1.5 to 6 l5 (SIGMA-638); the skin 1.8e-22; 2.2e-20 m (REGION-869, 2b; HEAVY-659); push up to 1.4 times
             the fit, light 0 to 9 of ours, stars from 1e-5 to 40 or 120 of our gravity, galaxies to 100 times our dark
             energy (EDGES-845); strong force 0.95 to 1.06 (CHECK-AXIS-866); print's counts (page, section 7)
  recalled : H0 67.4, dark energy's part 0.685, age 13.8e9 years; Higgs's value 0.39 to 1.64 of ours
  assumed  : 638's shape at rest; one bit for each 4 ln 2 least areas of an edge (print); thin planes; no Cauchy horizon
Pairs are for the smallest and the largest l.  log = powers of ten.
Run: python3 cells_872.py [--selftest | --mutants | --tsv]      no argument: the numbers of the page
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.special import beta, betainc, betaincinv, digamma, gammaln

PI, C, HBAR, LP = math.pi, 299792458.0, 1.054571817e-34, 1.616255e-35
HC, TP, YEAR, LN2, LN10 = HBAR * C, LP / C, 3.15576e7, math.log(2), math.log(10)
ELL, WALL = (0.667e-9, 10.607e-6), (1.5, 6.0)
SKY = C / (67.4e3 / 3.0857e22 * math.sqrt(0.685))                   # our sky's edge once only dark energy is left, m
AGE = 13.8e9 * YEAR
DARK = 5.25e-10                                                       # J/m^3
SKIN = (1.8e-22, 2.2e-20)
MUT = ""


def mut(name):
    return MUT == name


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ---- the bulk ------------------------------------------------------------------------------------------------------
def l5(e):
    return (LP ** 2 * e) ** (1 / 3)


def bulk(i, m):
    """a wall's reach, the bulk's grain, kappa x l"""
    e = ELL[i]
    a = m * l5(e)
    return a, (2 / 15 * a ** 3 * l5(e) ** 3) ** (1 / 6), math.sqrt(1 + 3 * (e / a) ** 2)


def spread(f):
    """least and most of f(i, wall) over the walls, for each l"""
    return [(min(f(i, m) for m in WALL), max(f(i, m) for m in WALL)) for i in (0, 1)]


# ---- bits ----------------------------------------------------------------------------------------------------------
def nats_edge(radius, planck=LP):
    return PI * (radius / planck) ** 2 if not mut("edge_whole") else 4 * PI * (radius / planck) ** 2


def bits(nats):
    return nats / LN2


def log_states(nats):
    """log10 of the number of states"""
    return nats / LN10


def nats_beats(n, sky="still"):
    """most that fits in the widest look of a universe that lasts n of its own beats.  still: an unmoving sky;
    falls: matter and a push that is short, from start to end"""
    if sky == "still":
        return PI * n * n / 4 if not mut("whole_life") else PI * n * n
    return PI * (2 * beta(1 / 6, .5) / 3 / 2 * 3 / (2 * PI)) ** 2 * n * n


def b1():
    s = nats_edge(SKY)
    return near(s, 3.3e122, .02) and near(bits(s), 4.8e122, .02) and near(log_states(s), 1.44e122, .02)


def face(y0, planes=(), G5=1.0, l=1.0):
    """a bulk round a top plane whose sky grows: two sides, bend 1/l, further planes (place, bend past it) on both
    sides, dark energy fixed by the foot.  Returns (the sky's edge followed down
    the depth to the foot, its area / 4 G5; 1/G of the top; the sky's radius)"""
    H = 1 / (l * math.sinh(y0 / l))                                   # a = 1 at the top; a'^2 = q^2 a^2 + H^2
    y, a, q, run, tot = 0.0, 1.0, 1 / l, list(planes), 0.0
    while True:
        end = math.asinh(q * a / H) / q                                # way left to the foot at this bend
        nxt = run[0][0] - y if run else math.inf
        w = min(end, nxt)
        f = lambda s: (H / q * math.sinh(q * (end - s))) ** 2
        tot += quad(f, 0, w, epsabs=1e-13, epsrel=1e-12)[0]
        if end <= nxt:
            break
        a, y = H / q * math.sinh(q * (end - w)), y + w
        q = run.pop(0)[1]
    both = 2 if not mut("one_side") else 1
    return both * tot * 4 * PI / H ** 2 / (4 * G5), 2 * tot / G5, 1 / H


def b2():
    """our sky's edge, followed down through the depth, has just the bits of the top's own sky, whatever the planes"""
    ok = True
    for y0, pl in ((3., ()), (5., ((.7, 2.), (1.1, 5.))), (4., ((.1, 1.5), (.2, 2.), (.3, 9.)))):
        s, invG, L = face(y0, pl)
        ok &= near(s, PI * L * L * invG, 1e-9)
    y0 = 3.0                                                          # one plane: against the closed form
    s, invG, L = face(y0)
    ok &= near(invG, (math.cosh(y0) / math.sinh(y0) - y0 / math.sinh(y0) ** 2), 1e-9)
    for x in (.7, .1):   # a universe at depth x: its sky x L, its length x lP
        ok &= near(nats_edge(x * SKY, x * LP), nats_edge(SKY))
    return bool(ok)


def b3():
    """8D at rest: the face's area over 4 G8 is pi L^2/G again, for G = G8/V and both sums are of Omega^-6"""
    power = 6 if not mut("wrong_power") else 5
    V = 16 / 6 * quad(lambda s: s ** 3 * (1 + s) ** -power, 0, np.inf)[0]
    a, g, k = bulk(0, 1.5)
    return near(V, 2 / 15, 1e-9) and near(g ** 6 / (V * ELL[0] * a ** 3), LP ** 2, 1e-9)


def b4():
    """a sky with matter that falls in: a = sin(pi t/T)^(2/3), T = 2 pi L/3; widest look = pi x (half the light way)^2"""
    way = quad(lambda x: 1 / math.sqrt(x - x ** 4), 0, 1, epsabs=1e-12)[0]        # one half, in L; a_max = 1
    ok = near(way, beta(1 / 6, .5) / 3, 1e-7)
    n = 1e7
    ok &= near(nats_beats(n, "falls"), PI * way ** 2 * (3 * n / (2 * PI)) ** 2, 1e-6)
    best = max(r * (1 - r) for r in np.linspace(0, 1, 20001))         # still: two cones meet at half the life
    ok &= near(nats_beats(n), PI * (n / 2) ** 2, 1e-9) and near(best, .25, 1e-6)
    T = 2 * PI / 3 * SKY / C
    ok &= near(T / YEAR, 37e9, .02) and 1 < bits(nats_beats(1)) < 1.2 and 6 < bits(nats_beats(1, "falls")) < 6.2
    return bool(ok)


def b5():
    """per kind finite, all kinds endless: for any count B there is a weaker gravity, or a less dark energy, past it"""
    s0 = nats_edge(SKY)
    ok = True
    for B in (1e130, 1e200, 1e300):
        g = math.sqrt(s0 / B) / 2
        ok &= nats_edge(SKY, LP * math.sqrt(g)) * (1 / g if not mut("same_sky") else g ** 2) > B     # like dark J/m^3
    return bool(ok)


def blur(l, d):
    """how unsharp a plane's own place is over a patch d wide, m (its push at the fit)"""
    push = 3 * HC / (4 * PI * LP ** 2 * l ** 2)
    w2 = quad(lambda k: k * math.exp(-k * k) / (4 * PI ** 2), 0, 20)[0] / d ** 2
    return math.sqrt(HC * w2 / push)


def fine():
    """how many values of one amount can be told apart for each e-fold of it: by grain (gravity by depth), by a plane's
    own blur over all our sky, by the whole sky at once"""
    by_grain = spread(lambda i, m: ELL[i] / (2 * bulk(i, m)[1]))
    by_blur = [e / (2 * blur(e, SKY)) for e in ELL]
    return by_grain, by_blur, nats_edge(SKY) if not mut("fine_root") else nats_edge(SKY) ** .5


def b6():
    g, b, w = fine()
    ok = near(b[0], b[1], 1e-6) and near(b[0], 2.2e61, .03) and near(blur(1e-9, 1e-9) / LP, .2303, 1e-3)
    ok &= near(b[0] ** 2, 1.5 * w, 1e-6)   # exact: the square is 3/2 of the sky's own count
    return bool(ok and 3e16 < g[0][0] < g[0][1] < 1e17 and 2e19 < g[1][0] < 5e19)


RULERS = 30   # 26 free by known laws (431), light and the fit among them; gravity, sides, own lines, the angle
FOLDS = (50, 200)        # e-folds of range on each: a choice


def kinds():
    """by the grain, by the plane's own blur, by the whole sky as one measure (the first since
    CHECK-COUNTS-872.md, k14)"""
    g, b, w = fine()
    k = RULERS if not mut("one_ruler") else 1
    return k * math.log10(g[0][0] * FOLDS[0]), k * math.log10(b[0] * FOLDS[0]), k * math.log10(w * FOLDS[1])


def b7():
    least, lo, hi = kinds()
    two = math.log10(2)
    return (540 < least < 560 and 1850 < lo < 1950 and 3650 < hi < 3800 and 6000 < lo / two < 6500
            and 12000 < hi / two < 12800)


# ---- planes in one bulk --------------------------------------------------------------------------------------------
def foot(i):
    """depth to the foot, in l, with today's bend"""
    return math.asinh(SKY / ELL[i])


def slots(i, gap):
    return foot(i) * ELL[i] / gap


def like_ours(i, gap, step=2.0, down=None):
    """planes on one side, one gap apart, each adding `step` to the bend (in 1/l), until the depth factor has grown by
    e^down (the foot, if none is given)"""
    down = foot(i) if down is None else down
    return math.sqrt(2 * down * ELL[i] / (step * gap)) if not mut("no_push") else slots(i, gap)


def b8():
    ok = near(foot(0), 82.5, .01) and near(foot(1), 72.9, .01)
    gr = [slots(i, l5(ELL[i])) for i in (0, 1)]
    ok &= near(gr[0], 1e19, .1) and near(gr[1], 5.5e21, .1)                       # as CHECK-EDGES-845, k14
    # one constant: bends that grow by any small step stay under kappa, the walls push a hair less, all real
    _, _, k = bulk(0, 6.0)
    q = 1 + np.linspace(0, 1, 1000) * (k * .999 - 1) * (1 if not mut("past_kappa") else 1.01)
    left = k * k - q * q
    return bool(ok and (left > 0).all() and (np.diff(q) > 0).all())


def walls(i, m):
    """further walls on one side of ours, a grain apart, by a wall's own reach: next to no push; pushing as ours do"""
    a, g, _ = bulk(i, m)
    n = math.asinh(SKY / a) * a / g
    return n, math.sqrt(n)


def b9():
    """walk the stair plane by plane and compare with the root law"""
    ok = 200 < walls(0, 1.5)[0] < 210 and 14 < walls(0, 1.5)[1] < 15 and 19 < walls(1, 6.)[1] < 21
    for lam, x, step in ((80., 1e6, 2.), (70., 1e7, 2.), (80., 1e6, .5)):          # x: l over the gap
        q, s, n = 1.0, 0.0, 0
        while s < lam:
            s, q, n = s + q / x, q + step, n + 1
        ok &= near(n, math.sqrt(2 * lam * x / step), .01)
    a = [like_ours(i, SKIN[i]) for i in (0, 1)]
    k = [r[0] / 2 for r in spread(lambda i, m: bulk(i, m)[2])]                      # the walls' own limit, like steps
    ok &= 3e9 < like_ours(0, l5(ELL[0])) < 3.3e9
    return bool(ok and 1.5e7 < a[0] < 2e7 and 1.7e8 < a[1] < 2.1e8 and all(k[i] > 1e6 * a[i] for i in (0, 1)))


def room(i, m, top=None):
    """grains of the hidden room, down to the foot all round, by its own metre"""
    a, g, _ = bulk(i, m)
    s = 2 * SKY / ELL[i] if top is None else top
    part = math.log1p(s) - 11 / 6 + 3 / (1 + s) - 1.5 / (1 + s) ** 2 + 1 / (3 * (1 + s) ** 3)
    return 8 / 3 * ELL[i] * a ** 3 / g ** 4 * (part if not mut("no_log") else 1)


def b10():
    ok = True
    for s in (3., 50.):
        num = 16 / 6 * quad(lambda x: x ** 3 * (1 + x) ** -4, 0, s, epsabs=1e-12)[0]
        a, g, _ = bulk(0, 1.5)
        ok &= near(room(0, 1.5, s) * g ** 4 / (ELL[0] * a ** 3), num, 1e-9)
    a, g, _ = bulk(1, 6.)
    ok &= near(8 / 3 * ELL[1] * a ** 3 / g ** 4, 20 * (g / LP) ** 2, 1e-9)
    return bool(ok and 1e20 < room(0, 1.5) < 2e20)


def carry(i, m):
    """gravity's chance over the hidden room's grains: (the best grain's share, 1/sum p^2, e^entropy, grains that hold
    the best half, the best nine tenths, all to the foot)"""
    _, g, _ = bulk(i, m)
    N = (g / LP) ** 2
    out = []
    for part in (.5, .9):
        u = betaincinv(4, 2, part)
        out.append(room(i, m, u / (1 - u)))
    return 1 / N, (7 if not mut("two_ways") else 2) * N, math.exp(2 * (digamma(6) - digamma(2))) * N, *out, room(i, m)


def b11():
    c = carry(0, 1.5)
    N = 1 / c[0]
    p2 = quad(lambda s: s ** 3 * (1 + s) ** -8, 0, np.inf)[0] * 16 / 6                 # sum p^2 = l8^4 p2/(V^2)
    ok = near(c[1] / N, (2 / 15) ** 2 / p2 * 15 / 2, 1e-9)
    h = quad(lambda s: s ** 3 * (1 + s) ** -6 * 2 * math.log1p(s), 0, np.inf)[0] / beta(4, 2)
    ok &= near(c[2] / N, math.exp(h), 1e-8) and near(c[2] / N, 13.02, 1e-3)
    u = betaincinv(4, 2, .5)
    ok &= near((1 - u) ** 2, .098, .02) and near(betainc(4, 2, .5), 0.1875, 1e-9)      # half of it: g over a tenth
    return bool(ok and 1e-3 < c[1] / c[5] < 1e-2)


def louder(x2, turn, both=False):
    """our gravity over what it would be without a further plane where gravity is x2 of ours; bend past it: turn x"""
    cut = x2 * (1 - 1 / turn)
    return 1 / (1 - (cut if both else cut / 2)) if not mut("no_cut") else 1.0


def quiet(i):
    """how deep, in l, a plane unlike ours must lie for its unrest here to be under our dark energy (coefficient 1)"""
    return max(0., .25 * math.log(HC / (16 * PI ** 2 * ELL[i] ** 4) / DARK))


def b12():
    s0, g0, _ = face(9.)
    ok = True
    for y, t in ((.35, 3.), (2., 3.)):
        _, g1, _ = face(9., ((y, t),))
        ok &= near(louder(math.exp(-2 * y), t, True), g0 / g1, 2e-3)
    return bool(ok and louder(1, 1e9) < 2.0001 and near(quiet(0), 10.5, .02) and near(quiet(1), .85, .03))


STUDIED = {"2b": 2., "2c": 2., "2P": 2., "x": 1., "c": 1., "z": 1., "a": 1., "y": 1., "e": 1., "b": 1., "d": .5}


def stair(gs, gap, l=1.0, step=2.0):
    """planes down one side with gravities gs (falling); like ones a gap apart; returns depths and bends or None"""
    y, q, out = 0.0, 1 / l, [(0.0, 1 / l)]
    for g0, g1 in zip(gs, gs[1:]):
        dy = max(gap, math.log(g0 / g1) / (2 * q))
        y, q = y + dy, q + step / l
        out.append((y, q))
    return out


def b13():
    """all eleven in one arrangement, the strongest on top; and with us on top only those not over us"""
    gs = sorted(STUDIED.values(), reverse=True)
    gap = SKIN[0] / ELL[0]
    s = stair(gs, gap)
    g, y0, q0 = gs[0], 0.0, 1.0
    ok = len(s) == 11
    for (y, q), want in zip(s[1:], gs[1:]):
        g *= math.exp(-2 * q0 * (y - y0))
        ok &= near(g, want, 1e-9) or near(g, want, 1e-10 + 25 * gap * 11)              # a hair under its like
        y0, q0 = y, q
    ok &= s[-1][1] < bulk(0, 6.)[2] and s[-1][0] < foot(0)
    fits = [k for k, v in STUDIED.items() if v <= (1 if not mut("any_over_us") else 2)]
    return bool(ok and len(fits) == 8)


# ---- arrangements --------------------------------------------------------------------------------------------------
def log_choose(n, k):
    if n > 1e15:                                                      # Stirling on k alone, k far under n
        return (k * (math.log(n / k) + 1)) / LN10
    return (gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)) / LN10


def arrangements(i):
    """log10 of: each grain of the depth a plane or none; ours-like planes only, up to what the push allows; each grain
    with any kind"""
    n = 2 * slots(i, l5(ELL[i]))
    k = like_ours(i, SKIN[i]) * 2
    m = 2 * slots(i, SKIN[i])
    any_kind = n * kinds()[2]
    return n * math.log10(2) if not mut("one_side_only") else n / 2 * math.log10(2), log_choose(m, k), any_kind


def b14():
    ok = near(log_choose(1000, 20), math.log10(math.comb(1000, 20)), 1e-6)
    ok &= near(log_choose(1e16, 1e7), 1e7 * math.log10(1e9 * math.e), 1e-6)
    ok &= all(near(math.log10(sum(math.comb(n, k) for k in range(n + 1))), n * math.log10(2), 1e-12) for n in (5, 60))
    a, b = arrangements(0), arrangements(1)
    return bool(ok and 5e18 < a[0] < 7e18 and 3e21 < b[0] < 4e21 and a[2] < 1e-50 * log_states(nats_edge(SKY)))


def many(costs):
    """slots that hold a plane or none, weight e^(-cost) each: 1/sum p^2 over all arrangements"""
    out = 1.0
    for c in costs:
        p = 1 / (1 + math.exp(min(c, 700)))
        out /= p * p + (1 - p) ** 2
    return out if not mut("count_all") else 2.0 ** len(costs)


def b15():
    from itertools import product
    cs = (.3, 1., 2.)
    w = [math.exp(-sum(c for c, b in zip(cs, s) if b)) for s in product((0, 1), repeat=3)]
    ok = near(many(cs), sum(w) ** 2 / sum(x * x for x in w), 1e-12)
    ok &= near(many([0.] * 12), 2 ** 12)
    deep = .5 * (2 / 3) * nats_edge(SKY) * math.exp(-2 * foot(0))         # the least cost there is: just over the foot
    return bool(ok and deep > 1e40 and near(many([700.] * 100), 1, 1e-12) and near(many([-700.] * 100), 1, 1e-9))


# ---- shares --------------------------------------------------------------------------------------------------------
def ruler_ends(i):
    """gravity over ours: the least that our dark energy per m^3 allows, the most the bulk can give"""
    e = ELL[i]
    weak = (HC / DARK * 3 / (8 * PI) / LP ** 2) ** -1
    weak = e ** 2 / (3 * HC / (8 * PI * LP ** 2 * DARK))                  # reach l/g = sky sqrt(1/g): g = (l/sky)^2
    a, _, k = bulk(i, 1.5)
    return weak, 9 * e / (16 * a)


def miss(i):
    """how far our push is over the fit, as a part of it"""
    return (ELL[i] / SKY) ** 2 / 2


def shares(i):
    """rows: name, share on the log ruler, share on the even ruler.  All ranges are choices, named on the page"""
    g0, g1 = ruler_ends(i)
    dec = math.log10(g1 / g0)
    h, top = miss(i), 0.4
    least = 1 / nats_edge(SKY)
    span = 2 * math.log10(1 / least)
    lg = {"stars, by gravity": (math.log10(120 / 1e-5) / dec, 120 / g1)}
    lasts_log = (math.log10(top / least) + math.log10(h / least)) / span
    lasts = (top + h) / (1 + top)   # over the fit, or short by no more than ours
    clump_log = (math.log10(100 * h / least) + math.log10(h / least)) / span
    clump = 101 * h / (1 + top)
    lg["a life as long as ours or longer, by the push"] = (lasts_log, lasts)
    lg["galaxies, by the push at our gravity"] = (clump_log, clump)
    f = lambda x: 101 * h * math.exp(-2 * x)                               # the band of pushes grows as 1/g^2
    if mut("no_wedge"):
        f = lambda x: 101 * h
    both = quad(f, math.log(1e-5), math.log(120), epsrel=1e-9, limit=200)[0] / (dec * LN10) / (1 + top)
    lg["stars, both rulers at once"] = (lg["stars, by gravity"][0] * clump_log, both)
    bind = (ELL[i] / (HC / (13.6 * 1.602e-19))) ** 2 / 2                    # sky must not tear the lightest atom
    lg["any atoms, by the push"] = ((math.log10(min(bind, top) / least) + math.log10(min(bind, 1) / least)) / span,
                                    (min(bind, top) + min(bind, 1)) / (1 + top))
    scale = HC / bulk(i, 1.5)[1] / 1.602e-10                                # the bulk's own scale, GeV
    # strong force, Higgs's value, up, down, electron: windows as parts of a log ruler, and even up to the bulk's scale
    mlog = [.05 / 20, math.log10(1.64 / .39) / 15, .5 / 6, .5 / 6, 2.4 / 6]
    mev = [.11 / 3, (1.64 ** 2 - .39 ** 2) * (246 / scale) ** 2, 2e-5, 3e-5, 1e-5]
    lg["matter like ours, five rulers"] = (math.prod(mlog), math.prod(mev))
    light = (math.log10(75 / 53 / .2) / math.log10(9 / .01), (75 / 53 - .2) / 9)
    lg["our README, light and all"] = (math.prod(mlog) * light[0] * lasts_log, math.prod(mev) * light[1] * lasts)
    lg["what a map of skies with stars leaves out"] = (1 - lg["stars, both rulers at once"][0], 1 - both)
    return lg


def b16():
    a, b = ruler_ends(0), ruler_ends(1)
    ok = near(a[0], 1.6e-71, .03) and near(b[0], 4.1e-63, .03) and near(a[1], 4.5e16, .03) and near(b[1], 2.8e19, .03)
    ok &= near(miss(0), 8.1e-72, .03) and near(miss(1), 2e-63, .03)
    s = shares(0)
    band = 101 * miss(0) * (1e10 - 120 ** -2.) / 2 / math.log(a[1] / a[0]) / 1.4
    ok &= near(s["stars, both rulers at once"][1], band, 1e-6) and all(0 <= x <= 1 for v in s.values() for x in v)
    return bool(ok)


AMOUNTS = {  # what each studied universe differs in from ours (BULKMAP-845, 1; push as built, and if it fits)
    "x": (), "y": ("light .31",), "e": ("light .31",), "z": ("neutrinos",), "a": ("charge half",), "b": ("light .20",),
    "c": ("sign",), "d": ("gravity half",), "2b": ("gravity 2", "push 1"), "2c": ("gravity 2", "push 1", "shells"),
    "2P": ("gravity 2", "push 1/4")}


def b17():
    built = len(set(AMOUNTS.values()))
    fit = len({tuple(x for x in v if not x.startswith("push") or mut("push_kept")) for v in AMOUNTS.values()})
    wide = math.log10(max(STUDIED.values()) / min(STUDIED.values()))
    part = wide / math.log10(ruler_ends(0)[1] / ruler_ends(0)[0])
    return built == 10 and fit == 9 and near(wide, .602, .01) and .006 < part < .008


def b18():
    """print's counts, made again: flux choices 10^(3.59 Q), Q = 1,820,448/24; e^(e^(3 x 60)); a brain's 1e16 bits"""
    q = 1820448 / 24 * (3.59 if not mut("half_flux") else 2.95)
    return (near(q, 272000, .005) and near(math.exp(180) / LN10, 10 ** 77.8, .05)
            and near(1e16 * math.log10(2), 3e15, .01))


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18]
MUTANTS = {"edge_whole": b1, "one_side": b2, "wrong_power": b3, "whole_life": b4, "same_sky": b5, "fine_root": b6,
           "one_ruler": b7, "past_kappa": b8, "no_push": b9, "no_log": b10, "two_ways": b11, "no_cut": b12,
           "any_over_us": b13, "one_side_only": b14, "count_all": b15, "no_wedge": b16,
           "push_kept": b17, "half_flux": b18}


def rows():
    """what is counted, smallest l, largest l, how sure, what it takes"""
    s = nats_edge(SKY)
    two = lambda f: tuple(f(i) for i in (0, 1))
    rng = lambda f: tuple("%.1e to %.1e" % r for r in spread(f))
    e = lambda t: tuple("%.2g" % x for x in t)
    gr, bl, wh = fine()
    least, lo, hi = kinds()
    fall = lambda n: ("%.1e to %.1e" % (bits(nats_beats(n)), bits(nats_beats(n, "falls"))))
    out = [("smooth ruler, any one amount", "no last number", "no last number", "exact", "nothing"),
           ("bits of a sky like ours, at most",
            "%.2g" % bits(s), "%.2g" % bits(s), "exact on print's rule", "dark energy stays"),
           ("log10 of the cells with a sky like ours, every filling a cell",
            *e((log_states(s),) * 2), "exact on print's rule",
            "one bit for each 4 ln 2 least areas"),
           ("the same with our dark energy's sign turned (37e9 years), bits", fall(2 * PI / 3 * SKY / C / TP),
            fall(2 * PI / 3 * SKY / C / TP), "computed", "from start to end"),
           ("twice our gravity, our push (4e-18; 6e-14 s), bits",
            fall(10 ** 25.7), fall(10 ** 29.9), "computed", "life READ EDGES-845"),
           ("strongest, push far off (9 to 71 beats), bits",
            "%.0f to %.0f" % (bits(nats_beats(9)), bits(nats_beats(71, "falls"))),
            "the same", "computed", "life READ CHECK-EDGES-845"),
           ("one beat, bits", fall(1), "the same", "computed", ""),
           ("sky that stands still or comes to rest", "no last number", "no last number", "exact", "no edge"),
           ("values told apart per e-fold: gravity by depth, by the grain",
            *("%.1e to %.1e" % r for r in gr), "computed", ""),
           ("the same by the plane's own blur over our whole sky", *e(bl), "computed", "push at the fit"),
           ("the same with the whole sky as one measure", *e((wh, wh)), "estimate", ""),
           ("log10 of the cells by their amounts, 30 smooth rulers: by the grain; by the blur; by the whole sky",
            "%.0f; %.0f; %.0f" % (least, lo, hi), "the same", "estimate", "30 rulers, 50 to 200 e-folds"),
           ("depth to the foot, in l", *e(two(foot)), "exact", "today's bend"),
           ("planes on one side, a grain apart, next to no push",
            *e(two(lambda i: slots(i, l5(ELL[i])))), "computed", ""),
           ("the same, a plane's skin apart", *e(two(lambda i: slots(i, SKIN[i]))), "computed", "skin READ"),
           ("planes on one side that push as ours does, a grain apart",
            *e(two(lambda i: like_ours(i, l5(ELL[i])))), "computed", ""),
           ("the same, a skin apart", *e(two(lambda i: like_ours(i, SKIN[i]))), "computed", ""),
           ("of these, with at least half our gravity",
            *e(two(lambda i: like_ours(i, SKIN[i], down=LN2 / 2))), "computed", ""),
           ("push that the walls can give up, in planes like ours, one side",
            *rng(lambda i, m: bulk(i, m)[2] / 2), "exact", ""),
           ("further walls on one side, a grain apart, next to no push",
            *rng(lambda i, m: walls(i, m)[0]), "computed", ""),
           ("the same, pushing as ours do", *rng(lambda i, m: walls(i, m)[1]), "computed", ""),
           ("our gravity with a plane like ours close by on one side",
            "%.2f" % louder(1, 3), "the same", "exact", "bend past it 3/l"),
           ("grains of the whole hidden room, to the foot", *rng(room), "computed", "most places in one arrangement"),
           ("gravity's chance in the best grain", *rng(lambda i, m: carry(i, m)[0]), "exact", ""),
           ("grains that carry it, 1/sum p^2",
            *rng(lambda i, m: carry(i, m)[1]), "exact", "7 (grain/own least length)^2"),
           ("the same by e^entropy", *rng(lambda i, m: carry(i, m)[2]), "exact", "13.0 (grain/own least length)^2"),
           ("grains that hold half of it; part of all",
            *("%.1e; %.1e" % (carry(i, 1.5)[3], carry(i, 1.5)[3] / carry(i, 1.5)[5])
                                                      for i in (0, 1)), "computed", "gravity over a tenth of ours"),
           ("grains that hold nine tenths; part of all",
            *("%.1e; %.1e" % (carry(i, 1.5)[4], carry(i, 1.5)[4] / carry(i, 1.5)[5])
                                                      for i in (0, 1)), "computed", ""),
           ("log10 of the arrangements: each grain of the depth a plane or none",
            *e(two(lambda i: arrangements(i)[0])), "computed", ""),
           ("log10, only planes as thick and hard as ours, as many as fit",
            *e(two(lambda i: arrangements(i)[1])), "estimate", ""),
           ("log10, each grain any kind", *e(two(lambda i: arrangements(i)[2])), "estimate", ""),
           ("arrangements that carry the chance, either printed rule",
            "1", "1", "exact on the rules", "cost over 1 a plane"),
           ("our gravity with one more plane at half ours, past it 3 times the bend",
            "%.3f" % louder(.5, 3), "the same", "exact", "one side"),
           ("depth past which an unlike plane leaves our dark energy alone, in l",
            *e(two(quiet)), "estimate", "coefficient 1"),
           ("studied universes; as amounts; if each push fits",
            "11; 10; 9", "the same", "exact", "y(n) = e(n); 2b = 2P"),
           ("gravity's ruler in powers of ten; part the eleven span",
            *("%.1f; %.4f" % (math.log10(ruler_ends(i)[1] / ruler_ends(i)[0]),
            .602 / math.log10(ruler_ends(i)[1] / ruler_ends(i)[0])) for i in (0, 1)), "computed", "")]
    a, b = shares(0), shares(1)
    for k in [q for q in a if q == "stars, by gravity"]:   # the other shares are told no more (second reader)
        out.append(("share, log ruler: " + k, "%.2g" % a[k][0], "%.2g" % b[k][0], "guess", "ranges chosen"))
        out.append(("share, even ruler: " + k, "%.2g" % a[k][1], "%.2g" % b[k][1], "guess", "ranges chosen"))
    return out


def main(argv):
    global MUT
    if "--selftest" in argv:
        bad = 0
        for c in CHECKS:
            ok = c()
            bad += not ok
            print("%-4s %s" % (c.__name__, "ok" if ok else "FAILS"))
        print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
        return bad
    if "--mutants" in argv:
        missed = 0
        for name, c in MUTANTS.items():
            MUT = ""
            sound = c()   # a broken copy counts only if the sound one passes
            MUT = name
            try:
                caught = sound and not c()
            except Exception:
                caught = True
            MUT = ""
            missed += not caught
            print("%-14s %-4s %s" % (name, c.__name__, "caught" if caught else "MISSED"))
        print("%d of %d caught" % (len(MUTANTS) - missed, len(MUTANTS)))
        return missed
    head = ("what", "smallest_l", "largest_l", "how_sure", "it_takes")
    if "--tsv" in argv:
        here = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CELLS-872.tsv")
        with open(here, "w") as f:
            f.write("\n".join("\t".join(r) for r in [head] + rows()) + "\n")
        return 0
    for r in rows():
        print("%-78s | %-22s | %-22s | %s" % r[:4])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
