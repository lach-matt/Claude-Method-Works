#!/usr/bin/env python3
"""bounce_sums_755.py -- item 755, the bounce: does the whole inside go over as one, what magnetism does there, a
trigger.

The page is BOUNCE-SUMS-755.md.  Own code; nothing is imported from the record.

Words.  The *line* is the long direction inside the hole, z.  A *place* is a point of it.  Y is the sphere's size
squared, xi = -r^2 f, k the number that is above nought where the sphere falls and below where it rises.  *Volume to
go*, y = 3 Y^2/(2k): above nought before the turn, below after.  T is the clock that belongs to the bulk's constant
Lambda.  Units: G5 = l5^3, hbar = c = 1.  Exact sums have r_h = 1.

  A1 (exact) The rule at each place, one Lambda for all: the wave of many places hangs on their volumes to go only
     through the sum.  Any state of two places, put under the rule, keeps the sum and nothing else.
  A2 (exact) So on the even cut (all places at one reading) all are here or all there, never part and part.  If each
     place had a constant of its own the halfway state would be mixed, and all would be over some 10 spreads later.
  A3 (exact) An empty round inside has one mass all along the line (brute-force Ricci).
  A4 (exact power; computed) Slopes along the line against the fall: k_z^2 (r/r_h)^6/4.  Differences freeze.
  A5 (computed from READ figures) How far the places are out of step, by clocks that fell in with the README.
  A6 (estimate) Gravity's own ripples as long as a patch, at the turn: in five dimensions and in eight.
  A7 (exact) Down the walls: neighbours one reach apart are still nearly in touch; a below 3.25 l5 the deep turn first.
  A8 (exact) A place that isn't round, with steady rates: the clock is slow, and both signs of i have a state.
  B1 (exact; computed) A wave at a hill in space and at the same hill in time: T x G = 1.  One in, 1 + B out.
  B2 (exact; computed) What runs on magnetic lines in the lowest level gets no kick: B = 0; an electron 4e-14.
  C1 (exact) A round field of charge q inside QB: xi loses q^2/Y.  <Y><1/Y> = sqrt 2 at the turn.  Two faces only if
     sqrt2 q^2/Y_min + Y_min < mu; beyond that four.  The share here and there doesn't change.
  C2 (computed; estimate) 15,800 charges at the turn, three ways of counting, and the most charges.
  C3 (exact) Billiards: a field's wall changes the directions and never the size, in 4 and in 7 space directions.
     Lines along the line of the hole are level: they never get there.
  D1 (exact) Any drive that hangs on the size, at any pitch: the share here and there stays as it was.
  D2 (exact threshold; computed) The one pitch that turns falling into rising by itself: twice the hole's own.
  D3 (exact) Two like branches: the best pitch is their difference in weight, which is nought.
  E1 (computed) The fall and the rise at the turn; what a trigger wave would come out as.
  E2 (exact) What moves k: only energy plus push along the line.  Waves hurry the fall and brake the rise; lines
     along the hole do neither.
READ: r_h = 1.52e9 l5, r_b = 6.6e4 l5, 15,800 charges, N = 2.5e28, the hole's own flutter 3.3e14 bits (TIE-732), the
  writes, 2e-10 and 3e-5 for the charges' bend (ROWS-676), 440 million (STIRRED-734).
ASSUMED: QB's round inside; slopes along the line left out in A1, A2; the plane's field spread over the sphere in C2.
Run: python3 bounce_sums_755.py  |  --selftest  |  --mutants      (under a minute, one process; numpy, scipy, sympy,
  mpmath)
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import gamma, hyp1f1

RH, RB = 1.52e9, 6.6e4                                  # in l5
N_BITS, CHARGES = 2.5e28, 15800
SMALL, LARGE = dict(rh=8.5e-18, E=1.54e19), dict(rh=2.1e-16, E=6.1e17)              # m, J
WRITES = (3.7e25, 9.3e28)                               # clocks
HB, CC = 1.0546e-34, 2.998e8
TAU_B = 72 ** .25 / 2                                    # time left at the record's place, in l5


# ---------------------------------------------------------------------------------------------------- A: the places
def a1(mut=False):
    T, L, x1, x2, Y1, Y2, k1, k2 = sp.symbols("T Lambda xi1 xi2 Y1 Y2 k1 k2", real=True, nonzero=True)
    L2 = L * 2 if mut else L                             # mutant: the second place has another constant
    F = lambda x, Y, k, l: k * x + 3 / k * (l * Y ** 2 / 2 - 3 * Y)
    psi = sp.exp(sp.I * (F(x1, Y1, k1, L) + F(x2, Y2, k2, L2) + L * T))
    H = lambda f, x, Y: sp.diff(f, x, Y) / (3 * Y) - 3 / Y * f
    same = sp.simplify((H(psi, x1, Y1) - H(psi, x2, Y2)) / psi) == 0
    total = sp.simplify(sp.diff(sp.log(psi).expand(force=True), L)
                        - sp.I * (T + 3 * Y1 ** 2 / (2 * k1) + 3 * Y2 ** 2 / (2 * k2))) == 0
    #  on a ring of M readings: any state of two places, averaged over shifts of one against the other
    M = 48; rng = np.random.default_rng(1)
    st = rng.normal(size=(M, M)) + 1j * rng.normal(size=(M, M))
    out = sum(np.roll(np.roll(st, s, 0), -s, 1) for s in range(M))
    spread = max(np.ptp(np.array([out[i, (s - i) % M] for i in range(M)]).real) for s in range(M))
    return same and total and spread < 1e-10, "one Lambda: the wave hangs on T + the sum of the places' volumes to " \
        "go; for one sum all splits weigh the same, to %.0e" % spread


def straggle(n, left=0.01):
    """spreads x of the clock after which n places, each with a clock of its own, are all over but for a chance left"""
    lo, hi = 0., 60.
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if mp.mpf(n) * mp.erfc(x) / 2 > left else (lo, x)
    return x


def a2(mut=False):
    s = np.linspace(-8, 8, 4000); f = np.exp(-s ** 2); f /= f.sum()     # one number s = sum of volumes to go, at T = 0
    offs = np.array([0., 0., 0.]) if not mut else np.array([0., .4, -.4])                 # the even cut, three places
    y = s[:, None] / 3 + offs
    here, there = f[(y > 0).all(1)].sum(), f[(y < 0).all(1)].sum()
    mixed = 1 - here - there
    u = s[:, None] / 3 + np.array([0., .4, -.4]); torn = f[(u > 0).any(1) & (u < 0).any(1)].sum()       # an uneven cut
    n = 3.2e42
    x, xs = straggle(n), straggle(n * 5.5e13)
    tau = [TAU_B * math.sqrt(v / .676) for v in (x, xs)]
    sec = [tau[1] * h["rh"] / RH / CC for h in (SMALL, LARGE)]
    return abs(mixed) < 1e-9 and abs(here - .5) < 1e-3 and 9 < x < 11 and 5 < tau[0] < 6.5, \
        "halfway, even cut: all here %.3f, all there %.3f, mixed %.0e; same state, uneven cut: mixed %.2f.  A " \
        "constant for each place: over after %.1f to %.1f spreads, %.1f to %.1f l5/c past the turn (%.0e, %.0e s)" % (
            here, there, abs(mixed), torn, x, xs, *tau, *sec)


def ricci(g, X, i, j):
    n = len(X); gi = g.inv()
    G = lambda a, b, c: sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                            for d in range(n)) / 2
    r = 0
    for a in range(n):
        r += sp.diff(G(a, i, j), X[a]) - sp.diff(G(a, i, a), X[j])
        r += sum(G(a, a, e) * G(e, i, j) - G(a, j, e) * G(e, i, a) for e in range(n))
    return sp.simplify(r)


def a3(mut=False):
    y, z, c, th, ph = X = sp.symbols("y z chi theta phi", positive=True)
    A, B, mu = sp.Function("A")(y, z), sp.Function("B")(y, z), sp.symbols("mu", positive=True)
    g = sp.diag(-A, B, y, y * sp.sin(c) ** 2, y * sp.sin(c) ** 2 * sp.sin(th) ** 2)       # y = r^2 is the time
    r = ricci(g, X, 0, 1)
    law = sp.simplify(r - sp.Rational(3, 4 if not mut else 2) * sp.diff(A, z) / (A * y)) == 0
    f = {A: 1 / (4 * (mu - y)), B: (mu - y) / y}
    g0 = g.subs(f)
    flat = all(ricci(g0, X, i, i) == 0 for i in range(3))
    return law and flat, "R_yz = (3/4) dA/dz /(A y): empty means A, and so the mass, is the same at every place"


def frozen(k, r1, r0=0.9):
    """P = r (1 - r^2) dphi/dr of a round wave with k_z = k, run inward to r1 (r_h = 1)"""
    def rhs(x, u):
        r = math.exp(x)
        return [u[1] / (1 - r * r), -k * k * r ** 6 / (1 - r * r) * u[0]]
    s = solve_ivp(rhs, [math.log(r0), math.log(r1)], [1., .7], rtol=1e-11, atol=1e-13, method="DOP853")
    return s.y[1, -1]


def a4(mut=False):
    ratio = lambda k, r: k * k * r ** (6 if not mut else 4) / 4
    end = {k: frozen(k, 1e-3) for k in (3., 30.)}
    d = [abs(frozen(3., r) / end[3.] - 1) for r in (.2, .1)]
    pw = math.log(d[0] / d[1]) / math.log(2)
    rb = RB / RH
    ok = 5.3 < pw < 6.1 and abs(ratio(1, .5) / ratio(1, .25) - 2 ** 6) < 1e-9
    stop = [(2 / k) ** (1 / 3) for k in (3., 30.)]
    return ok, "what a wave still changes falls as r^%.1f; slopes against the fall at the turn %.0e k_z^2, for the " \
        "README's bluest (30) %.0e; out of touch from %.2f and %.2f r_h on (k_z = 3, 30)" % (
            pw, ratio(1, rb), ratio(30, rb), *stop)


def a5(mut=False):
    dt = lambda dN: RH * dN / (3 if not mut else 3e-9)                 # face to middle takes r_h; r ~ N^1/3
    flutter = dt(3.3e14 / N_BITS)
    clock = RH * 15 / WRITES[0] / 2                                      # mass brought in by one clock at the most
    limit = 3 * TAU_B / RH
    patches = [w * 3 * (RH / RB) ** 3 for w in WRITES]
    return flutter < 1e-4 and clock < 1e-14 and 1e-9 < limit < 1e-8, \
        "flutter 3.3e14 bits: %.1e l5/c, %.1e of the turn's %.2f; from one clock to the next under %.0e; in step " \
        "while the bits agree to %.1e; patches along the line %.0e to %.0e" % (
            flutter, flutter / TAU_B, TAU_B, clock, limit, *patches)


def a6(mut=False):
    k = 1 / TAU_B
    five = math.sqrt(16 * math.pi * k ** 3 / (16 * math.pi ** 2))        # d^4k/(2pi)^4 /(2k), h = sqrt(16 pi G) phi
    if mut:
        five = math.sqrt(16 * math.pi * (RB * k / RH) ** 3 / (16 * math.pi ** 2))
    sph = 2 * math.pi ** 3.5 / gamma(3.5) / (2 * math.pi) ** 7 / 2       # d^7k/(2pi)^7 /(2k)
    eight = [math.sqrt(16 * math.pi * sph) * (math.sqrt((2 / 15) ** (1 / 3) * a) * k) ** 3 for a in (1.53, 6.)]
    far = five * (1 / 100) ** .75
    return .2 < five < .5 and .005 < eight[0] < eight[1] < .2, "each kind of ripple, root mean square: %.2f (five), " \
        "%.3f and %.2f (eight, a = 1.53 and 6 l5); at a turn of a hundredth of the bend %.2f" % (five, *eight, far)


def a7(mut=False):
    l8sq = lambda a: (2 / 15) ** (1 / 3) * a                             # G8 = (2/15) a^3 G5
    dirs = 3 if not mut else 1
    slope = lambda a: dirs * math.sqrt(72) * l8sq(a) / (4 * a * a)       # against light: above 1 the deep turn is felt
    lo, hi = .1, 50.
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if slope(m) > 1 else (lo, m)
    touch = [TAU_B / a for a in (1.53, 6.)]
    return abs(lo - 3.25) < .02 and touch[0] > .9, "a wave one reach long down the walls has %.2f and %.2f of a " \
        "swing left at the turn; the deep layers turn first, and it can be felt, for a below %.2f l5" % (*touch, lo)


def a8(mut=False):
    """chi'' + (lam^2 + 1/4)/v^2 chi = -+ i chi: sqrt(v) K_(i lam)(e^(+-i pi/4) v), its share near v = 0"""
    mp.mp.dps = 20
    order = mp.mpc(0, 3) if not mut else mp.mpf("1.2")                    # mutant: a wall that pushes the wave off
    ok, near = True, []
    for sg in (1, -1):
        w = mp.exp(sg * 1j * mp.pi / 4)
        g = lambda u: abs(mp.besselk(order, w * mp.exp(u))) ** 2 * mp.exp(2 * u)
        whole = mp.quad(g, [mp.log("1e-3"), -3, 0, 2, 4])
        tail = [mp.quad(g, [mp.log(a), mp.log(10 * a)]) / whole for a in ("1e-6", "1e-7", "1e-8") for a in [mp.mpf(a)]]
        ok &= tail[2] < tail[1] < tail[0] < 1e-6 and g(mp.mpf(5)) < g(mp.mpf(0)) * mp.mpf("1e-20")
        near.append(float(tail[0]))
    rates = [(-.5, .5, .5, .5), (-.5, .5, .5, .5, 0, 0, 0), (1 / 4, 1 / 4, 1 / 4, 1 / 4 - 0)]
    slow = all(abs(sum(p) - 1) < 1e-12 for p in rates)                    # volume ~ time left: its sum is finite
    act = 3 * math.pi / 8 * RH ** 3 * (RB / RH) ** 3 / 3
    return bool(ok and slow), "both signs of i have a state (shares near the middle %.0e, %.0e): a joint is forced, " \
        "rates kept or not; for one patch the number is %.0e, far from any doubt of ordering" % (*near, act)


# ---------------------------------------------------------------------------------------------------- B: the quanta
C0 = math.sqrt(2) * gamma(.75) / math.sqrt(math.pi)                      # Y(0) = C0/sqrt(sigma), k = 3


def meanY(T, sig):
    z = (sig * T) ** 2
    if z > 500:
        return C0 / math.sqrt(sig) * gamma(.5) / gamma(.75) * z ** .25 * (1 - 1 / (16 * z))
    return C0 / math.sqrt(sig) * float(hyp1f1(-.25, .5, -z))


def stir(rb, w, lam, m2=0., back=False):
    """|alpha|^2, |beta|^2 over the mean shape: psi'' + (w^2 + lam xi/Y^2 + m2 xi/Y) psi = 0, dx = dT/(2 xi sqrt Y)"""
    sig = (C0 / rb ** 2) ** 2
    hi, lo = 1., .3
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if meanY(m, sig) < 1 else (lo, m)
    Th = lo

    def rhs(u, p):                                                       # T = Th (1 - e^-s), s = sinh-like in u
        s = math.exp(u) - math.exp(u0)
        T = -Th * math.expm1(-s); Y = meanY(T, sig); xi = 1 - Y
        dx = Th * math.exp(-s) / (2 * xi * math.sqrt(Y)) * math.exp(u)
        V = w * w + lam * xi / Y ** 2 + m2 * xi / Y
        return [p[1] * dx, -V * p[0] * dx, p[3] * dx, -V * p[2] * dx]
    u0 = math.log(.05 / sig / Th)
    s = solve_ivp(rhs, [u0, math.log(16.)], [1., 0., 0., 1.], rtol=1e-10, atol=1e-12, method="DOP853")
    a, ap, b, bp = s.y[:, -1]
    #  from an edge to the other: even and odd halves.  M maps (psi, psi'/w) in to out
    M = np.array([[a, b * w], [ap / w, bp]]) @ np.array([[bp, b * w], [ap / w, a]])
    be = ((M[0, 0] - M[1, 1]) + 1j * (M[1, 0] + M[0, 1])) / 2
    al = ((M[0, 0] + M[1, 1]) + 1j * (M[1, 0] - M[0, 1])) / 2
    return abs(al) ** 2, abs(be) ** 2


def b1(mut=False):
    got = [stir(r, 1.13, 2.) for r in (.26, .0083, .002)]
    ok = all(abs(a - b - 1) < 1e-5 * a for a, b in got)
    big = got[2][1] * (.002 * RH / RB) ** 2                              # goes as 1/r_b^2
    space, time = 1 / got[1][0], got[1][0]                               # the same wave equation, x as place or as time
    if mut:
        time = 1 / (1 + got[1][1])                                       # the mutant takes the turn for a hill in space
    lost = 4e27 * (1 - space)
    return ok and time >= 1 and abs(space * time - 1) < 1e-9 and 4.2e8 < big < 4.7e8, \
        "one in, out %.0f, %.0f and (record's place) %.1e; the same hill in space lets through 1 in %.0f, and turns " \
        "back %.0e of the README's 4e27 quanta.  In time none" % (got[0][0], got[1][0], big, 1 / space, lost)


def b2(mut=False):
    me = LARGE["rh"] * 9.109e-31 * CC / HB                               # an electron's rest mass, in 1/r_h
    low = stir(.0083, 1.13, 0. if not mut else 2.)[1]
    el = [stir(r, 1.13, 0., 1e-2)[1] for r in (.0083, .002)]             # a heavy stand-in: B goes as mass^4
    e = el[1] * (me ** 2 / 1e-2) ** 2
    nxt = CHARGES + 1
    return low < 1e-9 and abs(el[0] / el[1] - 1) < .1 and e < 1e-11, "lowest level: B = %.0e; an electron at the " \
        "large hole %.0e, whatever the least size; the next level is kicked as light with l(l+1) = %d" % (low, e, nxt)


# ---------------------------------------------------------------------------------------------------- C: magnetism
def ga(a, x):
    return gamma((1 + a) / 2) / math.sqrt(math.pi) * hyp1f1(-a / 2, .5, -np.minimum(x * x, 600.))


def faces(q2, mu=1., Ymin=1e-3, sign=1):
    """zeros of <xi> = mu - <Y> - q2 <1/Y> over the clock's reading x (in spreads), k = 3"""
    x = np.concatenate([-np.geomspace(2e6, 1e-4, 9000), np.geomspace(1e-4, 2e6, 9000)])
    far = np.abs(x) > 20
    ax = np.where(far, np.abs(x), 1.)
    y = np.where(far, np.sqrt(ax), ga(.5, np.where(far, 0., x))) / ga(.5, 0.)
    i = np.where(far, 1 / np.sqrt(ax), ga(-.5, np.where(far, 0., x))) * ga(.5, 0.)
    xi = mu - Ymin * y - sign * q2 / Ymin * i
    return int((np.diff(np.sign(xi)) != 0).sum())


def c1(mut=False):
    Y, q, k, m = sp.symbols("Y q k mu", positive=True)
    f = 1 - m / Y + q ** 2 / Y ** 2
    W = 6 * q ** 2 / Y ** 2                                              # the field in the rule: -(2/3) p p' - 6 + W = 0
    line = sp.simplify(sp.integrate((W - 6) / 6, Y) + m + Y * f) == 0     # d xi/dY = (W - 6)/6 at k = 3
    two = abs(ga(.5, 0.) * ga(-.5, 0.) - math.sqrt(2)) < 1e-12
    crit = (1 - 1e-3) * 1e-3 / math.sqrt(2)
    sg = 1 if not mut else -1
    n = [faces(c * crit, sign=sg) for c in (0., .5, .98, 1.02, 3.)]
    turn = sp.simplify(sp.solve(f, Y)[0] * sp.solve(f, Y)[1] - q ** 2) == 0
    return line and two and turn and n == [2, 2, 2, 4, 4], "faces met for q^2 at 0, .5, .98, 1.02, 3 of the limit: " \
        "%s; <Y><1/Y> = sqrt 2; the sphere can turn by itself only where f = 0, at a second face" % n


def c2(mut=False):
    al = 1 / 137.036
    dens = CHARGES ** 2 / (32 * math.pi * al)                            # field energy on our plane, times r^4
    #  spread over the sphere: 2/(pi r); xi loses (16 pi l5^3 2 dens/pi /6) 2 <1/r>
    lose = 16 * math.pi * 2 * dens / math.pi / 3 / RB / RH ** 2
    worst = 2e-10 * (RH / RB) ** 2 if not mut else 2e-10 * (RH / RB) ** 4
    lim = 1 / math.sqrt(2)
    most = [CHARGES * math.sqrt(lim / worst), CHARGES * lim / worst]     # bend by the square of the lines, or by them
    joule = CHARGES * 4e14 * 1.602e-19
    left = [CHARGES * s for s in (1e-6, 3e-5)]
    ok = lose < 1e-12 and worst < lim and 3e4 < most[0] < 5e4 and 9e4 < most[1] < 1.2e5
    return ok, "their bend at the turn against the hole's: %.0e (ours, stiff plane), 3e-5 (READ), %.2f (the worst " \
        "growth there is); limit %.3f; most charges at the worst %.0f to %.0f; at 71,000 it is %.1f to %.1f; lines " \
        "left at the turn if pairs are torn out: %.2f to %.1f; %d charges weigh %.0f J" % (
            lose, worst, lim, *most, worst * 71e3 / CHARGES, worst * (71e3 / CHARGES) ** 2, *left, CHARGES, joule)


def bounce_off(p, w):
    """the rates after a wall w, scaled to add up to 1; and whether the size still falls"""
    p, w = np.array(p, float), np.array(w, float); d = len(p)
    up = w - w.sum() / (d - 1); norm = w @ up
    v = p - 2 * (w @ p) / norm * up
    return v / v.sum(), v.sum(), norm


def c3(mut=False):
    e = lambda d, *i: [1. if j in i else 0. for j in range(d)]
    five, eight = [-.5, .5, .5, .5], [-.5, .5, .5, .5, 0, 0, 0]
    a, sa, _ = bounce_off(five, e(4, 0))
    b, sb, _ = bounce_off(eight, e(7, 0))
    c, sc, _ = bounce_off(eight, e(7, 0, 4, 5))
    ok = np.allclose(a, [1, 0, 0, 0]) and np.allclose(b, [.625, .375, .375, .375, -.25, -.25, -.25])
    ok = ok and all(abs((q * q).sum() - 1) < 1e-9 for q in (a, b, c))
    rng = np.random.default_rng(4); falls = True
    for d in (4, 7):                                                     # every wall of gravity, of light, of 4 indexes
        walls = [e(d, i) for i in range(d)] + [[1. - x for x in e(d, i, j)] for i in range(d) for j in range(i)]
        walls += [[1. + x for x in np.array(e(d, i)) - np.array(e(d, j, k))] for i in range(d) for j in range(d)
                  for k in range(j) if len({i, j, k}) == 3]
        if d == 7:
            walls += [e(d, i, j, k) for i in range(d) for j in range(i) for k in range(j)]
        if mut:
            walls += [[1.] * d]                                          # mutant: a wall of the size itself
        for _ in range(60):
            u = rng.normal(size=d); u -= u.mean(); u *= math.sqrt(1 - 1 / d) / np.linalg.norm(u); p = 1 / d + u
            for w in walls:
                q, s, n = bounce_off(p, w)
                falls &= bool(n > 0 and s > 0)
    lines = [1 - .5 - .5, 1 - .5 - .5]                                   # lines along z cross two sphere directions
    fmt = lambda q: "(" + ", ".join("%.3g" % round(x, 9) for x in q) + ")"
    return bool(ok and falls and lines == [0, 0]), "light's wall takes our end to %s in five, %s in eight; the " \
        "four-index field's to %s; the size falls on after every wall; lines along the hole: rate 0" % (
            fmt(a), fmt(b), fmt(c))


# ---------------------------------------------------------------------------------------------------- D: a trigger
def d1(mut=False):
    M, L = 800, 20.; y = np.linspace(-L, L, M, endpoint=False); dt = y[1] - y[0]
    rng = np.random.default_rng(3); worst, flips = 0., []
    for om in (0., .01, .3, 1., 3., 30., "sweep"):
        psi = np.zeros((M, 2), complex); psi[:, 0] = np.exp(-(y - 8) ** 2 / 2); psi /= np.linalg.norm(psi)
        free = (np.abs(psi) ** 2).sum(1); g = 2 * rng.random() * (1 + np.exp(-y ** 2))
        for n in range(M // 2 - 80):
            T = n * dt
            psi = np.roll(psi, -1, 0); free = np.roll(free, -1)          # every place moves on by one step
            a = g * math.cos(om * T if om != "sweep" else .05 * T * T) * dt
            c, s = np.cos(a), np.sin(a)
            psi = np.stack([c * psi[:, 0] - 1j * s * psi[:, 1], c * psi[:, 1] - 1j * s * psi[:, 0]], 1)
            if mut:                                                      # mutant: a drive that ties a size to its mirror
                m = np.roll(psi[::-1], 1, 0); psi = math.cos(.02) * psi - 1j * math.sin(.02) * m
            worst = max(worst, abs((np.abs(psi[y < 0]) ** 2).sum() - free[y < 0].sum()))
        flips.append(float((np.abs(psi[:, 1]) ** 2).sum()))
    return worst < 1e-12 and max(flips) > .2, "seven drives, still to fast and swept: the share over there never " \
        "moves by more than %.0e, while the wave's own state is turned by up to %.2f" % (worst, max(flips))


def flip(product, eps=.02, U=100., J=4):
    """falling k = 1; the drive 2 eps cos(kap xi - nu u), kap nu = product; share turned to rising after U"""
    kap = 2.; nu = product / kap; k = 1. - kap * np.arange(-J, J + 1)

    def rhs(u, p):
        up, dn = np.roll(p, -1), np.roll(p, 1); up[-1] = dn[0] = 0
        return -1j / k * (p + eps * (np.exp(-1j * nu * u) * up + np.exp(1j * nu * u) * dn))
    s = solve_ivp(rhs, [0, U], np.eye(2 * J + 1, dtype=complex)[J], rtol=1e-9, atol=1e-12, t_eval=np.linspace(0, U, 400))
    amt = np.abs(s.y) ** 2 * np.abs(k)[:, None]
    kept = np.abs((np.abs(s.y) ** 2 * k[:, None]).sum(0) - 1).max()
    return amt[k < 0].sum(0).max(), kept


def d2(mut=False):
    at = 4. if not mut else 1.
    hit, kept = flip(at); low = max(flip(p)[0] for p in (.1, 1., 2.5))
    grow = math.sinh(.02 * 100) ** 2
    act = SMALL["E"] * SMALL["rh"] / (HB * CC)                           # the hole's energy times a clock
    patch = 8 * act * (RB / RH) ** 3 / 3 / RH                            # local pitch for one patch, in c/l5
    pitch = [2 * h["E"] / HB for h in (SMALL, LARGE)]
    return hit > 5 and low < .02 and kept < 1e-5 and abs(hit / grow - 1) < .15, "at the pair pitch %.1f turned to " \
        "rising (rule %.1f), below it at most %.0e; that pitch is %.0e and %.0e a second for a hole, and one quantum " \
        "of it weighs two holes; for one patch alone %.0e swings in l5/c" % (hit, grow, low, *pitch, patch)


def d3(mut=False):
    g = .1

    def most(de, om):
        """a coupling g that turns at the pitch om, between branches whose weights differ by de"""
        off = de - om if not mut else de + om
        return g * g / (g * g + off * off / 4)
    H = lambda de, om: np.array([[(de - om) / 2, g], [g, -(de - om) / 2]])

    def run(de, om):
        e, v = np.linalg.eigh(H(de, om)); t = np.linspace(0, 40 / g, 4000)
        a = (v[1] * v[0].conj()) @ np.exp(-1j * np.outer(e, t))
        return (np.abs(a) ** 2).max()
    rows = [(0., 0.), (0., 1.), (1., 0.), (1., 1.)]
    ok = all(abs(run(*r) - most(*r)) < 2e-3 for r in rows)
    need = [math.pi / 2 / w / (4.14e27) for w in WRITES]
    along = [math.cos(w * math.pi / 1.13) for w in (0., 1.13)]           # two places half a wave apart on the line
    return ok and along[0] == 1 and along[1] < -.99, "like branches: a still tie moves all (%.2f), a tie at pitch 1 " \
        "%.2f; unlike by 1: still %.2f, at pitch 1 %.2f; strength for a write %.0e to %.0e of E; a wave of any pitch " \
        "is of opposite sign half a wave along the line" % (*[run(*r) for r in rows], *need[::-1])


def e1(mut=False):
    v = RH / RB
    amp = 4.4e8 if not mut else 1.
    quanta = 4.14e27 / amp                                               # quanta of hbar c/r_h that come out as E
    turn = [TAU_B * h["rh"] / RH / CC for h in (SMALL, LARGE)]
    return 2.2e4 < v < 2.4e4 and quanta < 1e20, "the sphere closes at %.0f times light's pace at the turn and opens " \
        "as fast; the last stretch takes %.0e, %.0e s; a trigger wave of %.0e quanta comes out as heavy as the hole" % (
            v, *turn, quanta)


def e2(mut=False):
    X, Y, N, p, fz, fl, l, q = sp.symbols("X Y N p fz fl l q", positive=True)
    H = N * (p ** 2 / (2 * X * Y) + Y ** 2 * fz ** 2 / (2 * X) + l * fl ** 2 / 2)        # a wave on the inside, xi = X
    rho = p ** 2 / (2 * X * Y ** 2) + Y * fz ** 2 / (2 * X) + l * fl ** 2 / (2 * Y)
    push = p ** 2 / (2 * X * Y ** 2) + Y * fz ** 2 / (2 * X) - l * fl ** 2 / (2 * Y)      # along the line
    if mut:
        push = -push
    rate = sp.simplify(-sp.diff(H, X) - N * Y / (2 * X) * (rho + push)) == 0
    same = sp.simplify(H - N * Y * rho) == 0
    field = 6 * q ** 2 / Y ** 2                                          # lines along the hole: no xi in it
    return rate and same and sp.diff(field, X) == 0, "k changes only by (energy + push along the line) x N Y/(2 xi): " \
        "never down for anything known.  It hurries the fall and brakes the rise.  Lines along the hole: nought"


CHECKS = [("A1", a1), ("A2", a2), ("A3", a3), ("A4", a4), ("A5", a5), ("A6", a6), ("A7", a7), ("A8", a8), ("B1", b1),
          ("B2", b2), ("C1", c1), ("C2", c2), ("C3", c3), ("D1", d1), ("D2", d2), ("D3", d3), ("E1", e1), ("E2", e2)]


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
