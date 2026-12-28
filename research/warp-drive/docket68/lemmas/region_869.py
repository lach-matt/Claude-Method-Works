#!/usr/bin/env python3
"""region_869.py -- can a region of the bulk make z(n)'s neutrinos heavy?  Own code; nothing is imported from the record.
  g1  exact     hands by counting: a tower on a chain with any rest energies; how many weights are nought (ranks over Q)
  g2  exact     one hand held at z(n)'s plane, whole tower: the mixture without weight; its share of n and of the bulk
  g3  computed  two sets of hands, each with its own place: both weights, by the full law of the tower
  g4  exact     the count's sums on each plane; fewest hands
  g5  computed  how heavy the hand has to be round z(n) (tie one), how far off we are; the door by our own neutrino
  g6  computed  a region with one tie for all and no tail: the most it does
  g7  estimate  a hand's own unrest: law checked by an integral; how heavy a hand the bulk's bend bears
  g8  computed  M's field of 649 as the ruler
  g9  computed  the heavy field; the light field; the bend; along a wall
  g10 computed  a hand turned over at both planes: its unrest between them (law checked), what our own needs
  g11 computed  one set of hands and one number with a border between us and n: both weights at one tie; our sides unlike
  g12 estimate  what the edge weighs; what it costs to bring along
  g13 computed  no distance at all; a hand too many; who passes through
  g14 estimate  what we'd see: heavy neutral things in Z decays; how hot our sky may have been
Read from the record: l, radii, a, masses, u, the 1.3 keV line, the quickest decay.  Assumed: thin planes, flat strip.
python3.11, numpy, scipy, sympy, mpmath.   [--selftest | --mutants]    Pairs: smallest, largest l.
"""
import math
import random
import sys
from fractions import Fraction as F

import mpmath as mp
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

HC = 1.973269804e-16                 # GeV m
LP2 = 2.61228e-70                    # m^2
V = 174.1                            # GeV
J = 1.602176634e-10                  # J a GeV
ELL = (0.667e-9, 10.607e-6)          # m
L5 = tuple((LP2 * x) ** (1 / 3) for x in ELL)          # m
RH = tuple(1.515e9 * x for x in L5)                    # the hole's radius, from N = 2.50e28 bits
MH = (1.1e6, 8.9e3)                  # GeV, heavy field at strength one (HEAVY-659)
NEAR, MID = 1.2, 3.7                 # planes apart, in radii (BULKMAP-815, 5)
OURS, HEAVY = 0.0503e-9, 0.033       # GeV
KEV = 1.257e-6                       # GeV: our hand's least rest energy by the star of 1987
AGE = 1e10 * 3.156e7                 # s
QUICK = 1e-3                         # s, z(n)'s quickest decay
DE = 5.25e-10 / J * HC ** 3          # GeV^4, dark energy
MUT = None


def mut(n):
    return MUT == n


def l5(i):
    return L5[i] / HC                # 1/GeV


def bend(i):
    return HC / ELL[i]               # GeV


def m5r(i):
    return (8 * math.pi) ** (-1 / 3) / l5(i)           # GeV, kappa^(-2/3)


def push(i):
    return 6 * m5r(i) ** 3 * bend(i)                   # GeV^4


def lam(i):
    return 6 * m5r(i) ** 3 * bend(i) ** 2              # GeV^5


def need(i, m=HEAVY, tie=1.0):
    """rest energy of the hand on both sides of the plane that holds it: m^2 = tie^2 v^2 l5 M"""
    return (m / (tie * V)) ** 2 / l5(i)


def pair(f, a, b):
    return (f % a) + "; " + (f % b)


# ------------------------------------------------------------------------------------------------------ counting
def g1():
    rnd = random.Random(869)
    bad, seen = 0, {}
    for _ in range(60):
        n = rnd.randint(3, 6)
        net = rnd.choice((-1, 0, 1))                   # what the far ends' signs leave: hands of the needed kind
        nl, nr = n, n + net                            # the tower: n pairs, and the net hand
        planes = rnd.randint(1, 3)
        # one field: rows are left-handed (tower, then the planes' neutrinos), columns right-handed
        rows = [[F(rnd.randint(-9, 9)) if abs(r - c) <= 1 else F(0) for c in range(nr)] for r in range(nl)]
        for r in range(min(nl, nr)):
            rows[r][r] = F(rnd.randint(10, 30))
        rows += [[F(rnd.randint(1, 9)) for _ in range(nr)] for _ in range(planes)]
        rank = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in r] for r in rows]).rank()
        light = nl + planes - rank
        want = planes - net + (1 if mut("g1") else 0)
        bad += light != max(want, 0)
        seen[(planes, net)] = light
    ok = bad == 0 and seen[(2, 1)] == 1 and seen[(1, 1)] == 0
    return ok, "60 towers with any rest energies: (planes that share a field, hands the far ends leave) -> neutrinos " \
        "without weight %s" % dict(sorted(seen.items()))


def g2():
    M, D, gx, gz = sp.symbols("M D g_x g_z", positive=True)
    y = sp.symbols("y", positive=True)
    ax = sp.Integer(1)
    prof = gx * ax * sp.exp(-M * y)                    # the tower's part between the planes, m = -M there
    az = -prof.subs(y, D) / gz                         # taken up whole at z(n)'s plane, so nothing runs on
    if mut("g2"):
        az = -az
    zero = sp.simplify(sp.diff(prof, y) + M * prof) == 0 and sp.simplify(prof.subs(y, D) + gz * az) == 0
    bulk = sp.simplify(sp.limit(sp.integrate(prof ** 2, (y, 0, D)), D, sp.oo))
    ok = bool(zero) and sp.simplify(az * gz / gx + sp.exp(-M * D)) == 0 and sp.simplify(bulk - gx ** 2 / (2 * M)) == 0
    share = [need(i) ** -2 * HEAVY ** 2 / 2 for i in (0, 1)]
    return ok, "one field, turned over at n's plane alone: ours less e^-MD of theirs has no weight at all, tower and " \
        "all; its part in the bulk is g^2/2M = %s at tie one" % pair("%.1e", *share)


def green(mu2, M, yf, a, b):
    """tower's law for a field of rest energy M turned over at yf: right-handed part, from a to b"""
    k = mp.sqrt(M * M - mu2)
    g0 = lambda d: mp.exp(-k * abs(d)) / (2 * k)       # noqa: E731
    return g0(a - b) - g0(a - yf) * g0(b - yf) * 2 * M * k * (k + M) / mu2


def two_sets(mu2, D, MA, MB, gA, gB):
    pos = (mp.mpf(0), mp.mpf(D))
    m = mp.matrix(2, 2)
    for i in (0, 1):
        for j in (0, 1):
            m[i, j] = (1 if i == j else 0) + gA ** 2 * green(mu2, MA, D, pos[i], pos[j]) \
                + gB ** 2 * green(mu2, MB, 0, pos[i], pos[j])
    return m


def root(f, lo, hi):
    lo, hi = mp.log(lo), mp.log(hi)
    s = mp.sign(f(mp.exp(lo)))
    if s == mp.sign(f(mp.exp(hi))):
        return None
    for _ in range(150):
        mid = (lo + hi) / 2
        if mp.sign(f(mp.exp(mid))) == s:
            lo = mid
        else:
            hi = mid
    return mp.exp(lo)


def g3():
    mp.mp.dps = 90
    out = []
    for i in (0, 1):
        MA = mp.mpf(need(i))
        D = NEAR * RH[i] / HC
        gA, gB = mp.sqrt(V * V * l5(i)), mp.mpf(OURS) / mp.sqrt(MA)          # one tie each, the same on both planes
        if mut("g3"):
            gB = gA
        det = lambda m: mp.det(two_sets(m * m, D, MA, MA, gA, gB))           # noqa: E731
        lo, hi = root(det, OURS / 30, OURS * 30), root(det, HEAVY / 10, HEAVY * 10)
        if not lo or not hi:
            return False, "no such weights"
        m = two_sets(lo * lo, D, MA, MA, gA, gB)
        mix = abs(m[1, 0] / m[1, 1])                   # how much of n's neutrino our light one holds
        out.append((float(lo) * 1e9, float(hi) * 1e3, float(mp.log10(mix + mp.mpf(10) ** -80))))
    ok = all(abs(o[0] / 0.0503 - 1) < 1e-3 and abs(o[1] / 33 - 1) < 1e-3 and o[2] < -10.3 for o in out)
    return ok, "two sets, one tie each for every plane, each turned over at one plane: ours %s eV, theirs %s MeV; our " \
        "light one holds 10^%s of theirs at 1.2 radii" % tuple(
            pair(f, *[o[k] for o in out]) for k, f in enumerate(("%.4f", "%.2f", "%.0f")))


def g4():
    # left-handed kinds of one family: how many, the count (baryons less leptons)
    fam = [(6, F(1, 3)), (3, F(-1, 3)), (3, F(-1, 3)), (2, F(-1)), (1, F(1))]
    hand = [(1, F(1))]
    s = lambda kinds, p: sum(n * q ** p for n, q in kinds)                   # noqa: E731
    bare = [3 * s(fam, p) for p in (1, 3)]
    full = [3 * s(fam + hand, p) for p in (1, 3)]
    # a mixture without weight is left for every neutrino without a hand
    least = lambda ours, theirs: ours + theirs                               # noqa: E731
    rows = {"each weight that is seen": least(2, 3), "the count's sums on both": least(3, 3)}
    if mut("g4"):
        full = bare
    # one field a family turned over at both, n's face turned: n's kinds seen from here are right-handed
    net = 3 - 3
    ok = bare == [-3, -3] and full == [0, 0] and rows == {"each weight that is seen": 5,
                                                          "the count's sums on both": 6} and net == 0
    return ok, "a plane's sums are out by %s without hands, %s with three; fewest net hands for both planes: %s; if " \
        "n's face is turned three fields give both" % (tuple(map(int, bare)), tuple(map(int, full)), rows)


def g5():
    M = [need(i) for i in (0, 1)]
    if mut("g5"):
        M = [m / 100 for m in M]
    tail = math.log(HEAVY / OURS)
    door = math.sqrt(QUICK / AGE)
    asks = -math.log(door)
    off = [[M[i] * r * RH[i] / HC for r in (1.2, 2.0, 3.7)] for i in (0, 1)]
    leak = QUICK / (OURS / HEAVY) ** 2 / 3.156e7
    thick = [asks * HC / m for m in M]
    board = [tail * HC / d for d in (3e-17, 8e-16)]
    ok = 1200 < M[0] < 1330 and 47 < M[1] < 54 and all(abs(a / b - 1) < 1e-9 for a, b in zip(*off)) \
        and off[0][0] > asks and 20 < tail < 20.6 and 23 < asks < 24 and 1e7 < leak < 2e7
    return ok, "at tie one the hand must weigh %s GeV on both sides of n's plane (one side counted: %s); then we lie " \
        "%.0f, %.0f, %.0f of its lengths off at 1.2, 2.0, 3.7 radii, at any l; asked: %.1f for weights, %.1f so that " \
        "our light one doesn't empty n (at 20.3 it does so in %.1e years); that is %s m round their plane; the " \
        "board's 20 lengths alone: %s GeV; with hands on the planes the ties are %.1e there, %.1e here" % (
            pair("%.0f", *M), pair("%.0f", M[0] / 2, M[1] / 2), *off[0], tail, asks, leak, pair("%.1e", *thick),
            pair("%.0f", *board), HEAVY / V, OURS / V)


def cap(i):
    return (30 * math.pi ** 2 * lam(i)) ** 0.2


def g6():
    top = [1 / l5(i) for i in (0, 1)]
    if mut("g6"):
        top = [t * t for t in top]
    m = [OURS * math.sqrt(t / KEV) * 1e3 for t in top]
    c = [OURS * math.sqrt(cap(i) / KEV) * 1e6 for i in (0, 1)]
    ask = KEV * (HEAVY / OURS) ** 2
    ok = 8 < m[0] < 9 and 1.5 < m[1] < 1.9 and all(x < 6 for x in c) and ask > max(top)
    return ok, "one tie for all and no tail goes as the root of the rest energy: from our 0.05 eV at 1.3 keV up to %s " \
        "MeV if the hand is as heavy as the bulk's grain (%s GeV); %s keV if the stretch is one l long; 33 MeV asks " \
        "%.0e GeV" % (pair("%.1f", *m), pair("%.1e", *top), pair("%.1f", *c), ask)


def g7():
    # third slope in m^2 of the one-loop sum, by an integral and by the closed form |m|^5/(30 pi^2)
    room = quad(lambda p: p ** 4 / (p * p + 1) ** 3, 0, math.inf)[0]
    num = -2 * 2 * (8 * math.pi ** 2 / 3) / (2 * math.pi) ** 5 * room
    x = sp.symbols("x", positive=True)
    law = -x ** sp.Rational(5, 2) / (30 * sp.pi ** 2)
    if mut("g7"):
        law = law / 4
    closed = float(sp.diff(law, x, 3).subs(x, 1))
    r = [need(i) ** 5 / (30 * math.pi ** 2) / lam(i) for i in (0, 1)]
    ok = abs(num / closed - 1) < 1e-6 and 5e-6 < r[0] < 3e-5 and 3 < r[1] < 7
    return ok, "a hand's unrest is -M^5/(30 pi^2) a bulk volume (law checked), the same for either sign; against the " \
        "bulk's own bend it is %s for one hand of g5; it equals the bend at %s GeV" % (
            pair("%.1e", *r), pair("%.3g", cap(0), cap(1)))


def g8():
    u, D = 0.1, [MID * r for r in RH]
    out = []
    for i in (0, 1):
        full = math.sqrt(u) * m5r(i)                   # tie of the hand to the field: one, at the bulk's own scale
        K = full * bend(i)                             # GeV^2: the slope of the rest energy
        if mut("g8"):
            K *= 1e4
        soft = min(full, cap(i)) * bend(i)             # with its unrest under the bend one l off
        w = lambda k: V * math.sqrt(l5(i) * math.sqrt(k / math.pi)) * 1e3    # noqa: E731
        out.append((full, K * D[i] / HC, HC / math.sqrt(K), w(K), K * (D[i] / HC) ** 2 / 2, w(soft)))
    ok = 3 < out[0][3] < 5 and 0.6 < out[1][3] < 1 and out[0][4] < 20 and out[1][4] < 1 and out[0][5] < 0.3
    c = list(zip(*out))
    return ok, "649's field (u 0.1, tie one): rest energy %s GeV, its change from us to n (3.7 radii) %s GeV; hand %s " \
        "m wide; n's neutrino %s MeV, our tail e^-%s; with its unrest under the bend %s MeV" % (
            pair("%.1e", *c[0]), pair("%.2g", *c[1]), pair("%.1e", *c[2]), pair("%.1f", *c[3]), pair("%.2g", *c[4]),
            pair("%.2g", *c[5]))


def g9():
    tie = [need(i) / MH[i] for i in (0, 1)]
    skin = [HC / m for m in MH]
    asks = -math.log(math.sqrt(QUICK / AGE))
    mphi = 2e-33 * 1e-9
    flat = [(mphi / bend(i)) ** 2 for i in (0, 1)]
    c = [KEV / bend(i) for i in (0, 1)], [need(i) / bend(i) for i in (0, 1)]
    a = ((9e-27, 3e-26), (2e-25, 8e-25))
    if mut("g9"):
        a = ((9e-17, 3e-16), (2e-15, 8e-15))
    wall = [[asks * HC / x * l5(i) for x in reversed(a[i])] for i in (0, 1)]
    ok = all(t < 0.02 for t in tie) and all(f < 1e-60 for f in flat) and min(map(min, wall)) > 3 and c[0][0] > 4 \
        and min(c[1]) > 1e9
    return ok, "heavy field: tie %s of its natural size holds the hand, on every plane alike; its skin is %s m, a " \
        "tail inside it asks a tie of %.0f; light field: one value to %s, a wall of it %.0e m; bend: %s of 1/l for " \
        "ours, %s for theirs; along a wall, one reach off: %.0f to %.0f; %.0f to %.0f times the bulk's own scale" % (
            pair("%.1e", *tie), pair("%.1e", *skin), asks, pair("%.0e", *flat), HC / mphi, pair("%.0e", *c[0]),
            pair("%.0e", *c[1]), *wall[0], *wall[1])


def jost(p, M, D):
    """det of the turned-over pair over the far-apart one, by carrying the solution across"""
    k = mp.sqrt(p * p + M * M)
    # psi'' = (k^2 - 2M d(0) + 2M d(D)) psi, start e^{ky}
    f, d = mp.mpf(1), k
    d -= 2 * M * f
    f, d = f * mp.cosh(k * D) + d / k * mp.sinh(k * D), f * k * mp.sinh(k * D) + d * mp.cosh(k * D)
    d += 2 * M * f
    grow = (f + d / k) / 2 * mp.exp(-k * D)
    return grow / ((1 - M / k) * (1 + M / k))


def unrest(M, D):
    f = lambda q: q ** 3 * mp.log1p(M * M / (q * q) * mp.exp(-2 * mp.sqrt(q * q + M * M) * D))               # noqa: E731
    return float(-2 / (8 * mp.pi ** 2) * mp.quad(f, [0, M / 10, M, 1 / D, 10 / D, 100 / D]))


def g10():
    mp.mp.dps = 40
    p, M, D = mp.mpf("0.37"), mp.mpf("1.1"), mp.mpf("1.9")
    law = 1 + (M / p) ** 2 * mp.exp(-2 * mp.sqrt(p * p + M * M) * D)
    if mut("g10"):
        law = 1 - (M / p) ** 2 * mp.exp(-2 * mp.sqrt(p * p + M * M) * D)
    same = abs(jost(p, M, D) / law - 1) < 1e-25
    light = [3 * unrest(KEV, r * MID / HC) for r in RH]
    asks, close = [], []
    for i, far in ((0, MID), (1, MID), (0, NEAR), (1, NEAR)):
        D = far * RH[i] / HC
        big = lambda x: math.log(3 * (x / D) ** 2 / (4 * math.pi ** 2) * (2 * x + 1) / (4 * D * D * DE)) - 2 * x
        (asks if far == MID else close).append(brentq(big, 5, 200))
    unhold = [brentq(lambda x: math.log(x * HC / (MID * RH[i])) - x - math.log(OURS / 100), 5, 200) for i in (0, 1)]
    least = [asks[i] * HC / (MID * RH[i]) for i in (0, 1)]
    q = mp.mpf(OURS) / mp.sqrt(mp.mpf(KEV))
    freed = lambda mu: sweep(mu, -mp.mpf(KEV), [("L", q), (mp.mpf(KEV), MID * RH[0] / HC), ("R", q)], -mp.mpf(KEV))
    left = float(root(freed, 1e-18, 1e-12))
    tight = [close[i] * HC / (NEAR * RH[i]) for i in (0, 1)]
    ok = same and abs(left / (OURS ** 2 / KEV) - 1) < 1e-3 and all(abs(v) > 1e25 * DE for v in light) \
        and all(55 < x < 70 for x in asks) and max(unhold) < min(asks)
    return ok, "hands turned over at both planes: law checked; at 1.3 keV their unrest between planes 3.7 radii apart " \
        "is %s times the dark energy; it falls under it from %s lengths on, %s GeV (at 1.2 radii %s GeV); our hand " \
        "stays ours from %s lengths; let go, our neutrino keeps %.0e eV if theirs ties to it as ours, else nought" % (
            pair("%.0e", *[abs(v) / DE for v in light]), pair("%.0f", *asks), pair("%.0f", *least), pair("%.0f", *tight),
            pair("%.0f", *unhold),
            left * 1e9)


def sweep(mu, left, segs, right):
    """R' = -mR + mu L, L' = mL - mu R; planes: ('L', g): L jumps g^2 R/mu, ('R', g): R jumps -g^2 L/mu"""
    k = mp.sqrt(left ** 2 - mu ** 2)
    R, L = (mp.mpf(1), -mu / (k - left)) if left < 0 else (mu / (k + left), mp.mpf(1))
    for s in segs:
        if s[0] == "L":
            L += s[1] ** 2 * R / mu
        elif s[0] == "R":
            R -= s[1] ** 2 * L / mu
        else:
            m, d = s
            k = mp.sqrt(m * m - mu * mu)
            c, h = mp.cosh(k * d), mp.sinh(k * d) / k
            R, L = R * (c - m * h) + L * mu * h, L * (c + m * h) - R * mu * h
    k = mp.sqrt(right ** 2 - mu ** 2)
    r, el = (mp.mpf(1), mu / (k + right)) if right > 0 else (-mu / (k - right), mp.mpf(1))
    return R * el - L * r


def g11():
    mp.mp.dps = 160
    M = mp.mpf(1)                                      # n's side: +-M; our cell: the number adds N
    N = mp.mpf("1.7") * M
    total = NEAR * RH[0] / HC * need(0)                # 65 lengths, any l
    d = mp.log(HEAVY / OURS) / (N - M)                 # border off our plane
    g = mp.mpf(HEAVY) / mp.mpf(need(0))                # tie one, on both planes
    # from below: under n (+M), n's plane (theirs is right-handed as seen from here), -M, border, N - M, ours, N + M
    segs = [("R", g), (-M, total - d), (N - M, d), ("L", g)]
    if mut("g11"):
        segs = [("L", g), (-M, total - d), (N - M, d), ("L", g)]
    f = lambda mu: sweep(mu, M, segs, N + M)           # noqa: E731
    # both weights come out of one tie; the border's hand is a little less high, so ours is a little less
    lo, hi = root(f, g * mp.mpf(10) ** -12, g * mp.mpf(10) ** -5), root(f, g / 30, g * 30)
    if not lo or not hi:
        return False, "no such weights"
    lo, hi = float(lo) * need(0) * 1e9, float(hi) * need(0) * 1e3
    r = [need(i) ** 5 / (30 * math.pi ** 2) / lam(i) * (2.7 ** 5 - 0.7 ** 5) for i in (0, 1)]
    room = float(total - d)
    ok = 0.01 < lo < 0.2 and 30 < hi < 36 and room > 34.2 and r[0] < 0.01 and r[1] > 10
    return ok, "one set, one tie of one on both planes, one number that steps between them: ours %.3f eV, theirs %.1f " \
        "MeV; border %.0f lengths off us, %.0f off them; but our two sides then bend unlike by %s of the bend" % (
            lo, hi, float(d), room, pair("%.0e", *r))


def g12():
    out = []
    for i in (0, 1):
        M = need(i)
        w = [M ** 4 / (16 * math.pi ** 2), 4 * M ** 3 * MH[i], 4 * M ** 3 * m5r(i)]
        if mut("g12"):
            w[2] *= 1e6
        ball = 4 / 3 * math.pi * RH[i] ** 3
        jm = [x * J / HC ** 3 for x in w]
        out.append([x / push(i) for x in w] + [jm[0] * ball, jm[2] * ball, jm[0] * 0.07, push(i) * J / HC ** 3])
    E = (1.5e19, 6.1e17)
    ok = abs(out[0][6] / 6.5e61 - 1) < 0.02 and all(o[2] < 0.05 for o in out) and all(o[4] < 1e-9 * e for o, e in zip(
        out, E)) and all(o[5] > 1e18 * e for o, e in zip(out, E))
    return ok, "the edge at n's plane weighs from %s (what its hands alone make of it) over %s to %s of our push; " \
        "brought along over a ball of the hole's radius %s J at least, %s J at most; over a body's room %s E" % (
            pair("%.0e", out[0][0], out[1][0]), pair("%.0e", out[0][1], out[1][1]), pair("%.0e", out[0][2], out[1][2]),
            pair("%.0e", out[0][3], out[1][3]), pair("%.0e", out[0][4], out[1][4]),
            pair("%.0e", out[0][5] / E[0], out[1][5] / E[1]))


def g13():
    # both planes at one place: the hand can't tell them.  rows ours, theirs; columns A, B
    m = sp.Matrix([[sp.Rational(1), 0], [sp.Rational(1), 0]])
    ev = (m * m.T).eigenvects()
    light = [v[2][0] for v in ev if v[0] == 0][0]
    half = light[0] ** 2 / (light[0] ** 2 + light[1] ** 2)
    if mut("g13"):
        half = sp.Rational(1, 4)
    many = QUICK / (OURS / HEAVY) ** 2 / 3.156e7       # a light hand of ours that is held at n's plane as well
    floor = OURS / math.sqrt(QUICK / AGE)
    sun, relic = 6.5e14, 1.12e8 * 3 * 3e8 / 4          # a m^2 and s
    area = [math.pi * r * r for r in RH]
    ok = half == sp.Rational(1, 2) and 1e7 < many < 2e7 and 0.7 < floor < 1.1 and max(relic * a for a in area) < 1e-10
    return ok, "no distance at all: what stays light is %s ours, %s theirs, so both are spoilt; a light hand held at " \
        "n's plane too empties it in %.0e years unless its own weigh over %.1f GeV; through the hole's width pass %s " \
        "of the Sun's and %s of the oldest neutrinos a second, through half a square metre %.0e" % (
            half, 1 - half, many, floor, pair("%.0e", *[sun * a for a in area]),
            pair("%.0e", *[relic * a for a in area]), sun / 2)


def g14():
    MZ = 91.19
    share = [(HEAVY / need(i)) ** 2 / 2 for i in (0, 1)]
    M = need(1)
    ps = lambda s: (1 - s / MZ ** 2) ** 2 * (1 + s / (2 * MZ ** 2))                                          # noqa: E731
    g2 = HEAVY ** 2 / M
    dens = quad(lambda t: g2 / math.pi / (M * M + t * t) * ps(M * M + t * t), 0, math.sqrt(MZ ** 2 - M * M))[0]
    if mut("g14"):
        dens *= 1e4
    seen = 6e12 * 2 * 0.0667 * dens
    from_l = ELL[1] * (M / MZ) ** 3
    hot = []
    for i in (0, 1):
        Mi = need(i)
        f = lambda x: math.log(l5(i) * (Mi / x) ** 2 / (8 * math.pi) / (1.66 * 9.3 * (Mi / x) ** 2 / 1.22e19)) - x \
            - math.log(0.05)                           # noqa: E731
        hot.append(Mi / brentq(f, 1, 100))
    ok = 1e3 < seen < 1e6 and 1e-10 < share[0] < 1e-9 and 1e-7 < share[1] < 1e-6 and hot[1] < 10 < hot[0] < 200
    return ok, "if that hand ties to our plane as well (one tie for all): %s of each neutrino here is in it; at the " \
        "largest l it would show in some %.0e of 6e12 Z decays (l over %.1f um); our sky can't have been hotter than " \
        "some %s GeV, or it lost its heat to the bulk" % (pair("%.0e", *share), seen, from_l * 1e6, pair("%.0f", *hot))


CHECKS = [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13, g14]


def main():
    global MUT
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--mutants":
        caught = 0
        for c in CHECKS:
            MUT = c.__name__
            try:
                ok = c()[0]
            except Exception:                          # noqa: BLE001
                ok = False
            caught += not ok
            print(MUT, "caught" if not ok else "MISSED")
        print("%d of %d broken copies caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for c in CHECKS:
        ok, text = c()
        good += bool(ok)
        print(("ok   " if ok else "FAIL ") + c.__name__ + "  " + text)
    print("%d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
