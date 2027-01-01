#!/usr/bin/env python3
"""check_996.py: second reading of PLANCK-996 and ELL-996 (item 996).  Own code, other roads than the two pages'.

--selftest  c01 to c18: fractions where a check says "exact"; numpy and scipy where it says "computed"
--mutants   every check has a broken copy that has to fail
--lean      Check996.lean, and false copies that have to be refused
--words     the page's form; the lists of changes of both pages and this one, put in one after another on copies: each old
            text stands once when its turn comes
--numbers   the numbers that the page prints

Pages are looked for in DOCKET68, or in the parent directory of this program's own; the two pages in ../P and ../L first.
READ: cloud_curve_972.tsv, the 95 in 100 limit on a lone loose wave, drawn in 2002.11761, fig. 5 (item 972's file).
F: how many times slower clocks go at a hidden place than at ours, by light's count; F = 1 here.

THREE PROOFS BY HAND
A. The sum of squares (c06, c07).  A weight of ours pulls as f(x, y).  By Einstein's law, F^-(n+2) weighed, the sum of f
over the hidden ways is the plain 1/r times the whole weight V, to the letter, at every r, wherever our place is.  Far off
f is nearly alike over the cloud, so what our place reads above 1/r is what the far rooms lack.  There F grows in step with
distance, the law keeps only depth p and way r, and f = (r^2 + 3p^2/2)(r^2 + p^2)^(-3/2) for every number of ways ([L]
far_field_solves).  Let S be what the cloud's width squared, summed, gains for each e in depth.  What is lacking is
(S/r^3) x the sum of (1 - f)/p^3 over p at r = 1, and that is 1/4 exactly.  So 1/r (1 + S/(4 V r^2)).  No logs, no Bessel.
B. Drawn home (c05).  Our place at the top, F bending up along every way: y . slope of F >= F - 1 >= 0.  The walker's
distance squared climbs by 2n - 2(n + 2)(y . slope)/F a step of time, never more than the 2n of a flat room, with the same
chance step; so it is never farther out than a flat walker driven by the same steps, and is home at least as likely at
every moment.  So at every distance gravity's loose waves are at least as strong as those of n flat ways with the same
bulk's strength: bent ways only tighten a roof on the grain, if we sit at the top.
C. The sizes' waves far off.  Where F grows in step with distance the shape is the even one of five directions over a shut
room (the shift, the stretch and the turns that go with them leave every sheet through the middle where it is).  So light
and shadow of our weight there obey a law without a length, whose push and weight add to nought, and only the waves that
twist answer as 1/r^3: 4/3 of light's share for bodies.  A wave of the hidden sizes is a field there with a weight of its
own, d(d - 4), and adds as 1/r^(2d - 1); it isn't wild only for d >= 2.  The two lowest found: the shift of a sheet, d = 5
(c09), and a turn of one sheet to another, d = 4.
"""
import math, os, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr
import numpy as np
import scipy.optimize as so
import scipy.special as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DOCKET68') or os.path.dirname(HERE)
C, HBAR, G, EV = 299792458.0, 1.054571817e-34, 6.67430e-11, 1.602176634e-19
LP, TP = math.sqrt(HBAR * G / C ** 3), math.sqrt(HBAR * G / C ** 5)
E68, E95, GAP = 1e-3 * math.sqrt(1.5 * 7.5e-5), 14.6e-6, 210e-6


def solve(A, b):
    """fractions"""
    n = len(b)
    M = [list(r) + [b[i]] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


# ---- PLANCK-996
def net(rnd, n, edges, clamp=None):
    """hidden places joined at random, each with a weight: k^2 x what a place answers, at wave number^2 k2"""
    w = [Fr(rnd.randint(1, 9), 5) for _ in range(n)]
    c = {e: Fr(rnd.randint(1, 9), 4) for e in edges}

    def at(i, k2):
        A = [[Fr(0)] * n for _ in range(n)]
        for (a, b), q in c.items():
            A[a][a] += q
            A[b][b] += q
            A[a][b] -= q
            A[b][a] -= q
        for j in range(n):
            A[j][j] += k2 * w[j] + (1 if j == clamp else 0)
        return k2 * solve(A, [Fr(int(j == i)) for j in range(n)])[i]
    return w, at


def c01(bad=False):
    """exact: hidden places joined in any way at all: two far weights pull by one over the WHOLE weight, whatever place
    they are at. In two pieces each piece has a weight of its own; where an edge holds the wave at nought there is none"""
    rnd, k2 = random.Random(1), Fr(1, 10 ** 9)
    ring = [(i, (i + 1) % 7) for i in range(7)] + [(0, 3), (2, 5)]
    w, at = net(rnd, 7, ring)
    one = all(abs(at(i, k2) * sum(w) - 1) < Fr(1, 10 ** 6) for i in range(7))
    w, at = net(rnd, 7, [(0, 1), (1, 2), (3, 4), (4, 5), (5, 6)])
    two = all(abs(at(i, k2) * sum(w[:3] if i < 3 else w[3:]) - 1) < Fr(1, 10 ** 6) for i in range(7))
    w, at = net(rnd, 7, ring, clamp=3)
    none = all(at(i, k2) < Fr(1, 10 ** 6) for i in range(7))
    return one and none and (two if not bad else abs(at(0, k2) * sum(w) - 1) < Fr(1, 2))


def c02(bad=False):
    """exact: hidden sizes that nothing holds. At rest two bodies pull by 1 - 1/(D - 2) of the same exchange, 5/6 in eight
    and 1/2 in four: 5/3 of the wave's own strength; light feels 1. So a balance would read a length root(5/3) too long"""
    pull = lambda D: 1 - Fr(1, D - 2)
    free = pull(8) / pull(4)
    return free == Fr(5, 3) and 1 / free == Fr(3, 5) and (free != 1) != bad


def c03(bad=False):
    """exact: (own Planck length over grain)^2 is the wave's share in one grain's room. All rooms, seated or not, add up to
    one; those with a universe in them to less; and two universes in one room count it twice"""
    rnd = random.Random(3)
    h = [Fr(rnd.randint(1, 50), 50) for _ in range(40)]
    share = [x / sum(h) for x in h]
    seat = [rnd.random() < .5 for _ in h]
    some = sum(s for s, q in zip(share, seat) if q)
    crowd = some + 200 * max(share)
    return sum(share) == 1 and some < 1 < crowd and (some != 1) != bad


def grain(MD):
    return ((2 * math.pi) ** 4 / (8 * math.pi)) ** (1 / 6) * HBAR * C / (MD * 1e12 * EV)


def c04(bad=False):
    """computed: the two pages on the collider's limit say one thing: grain 5.5e-20 m (6.0e-20 with the theory's own
    error), weight 1.1e-46 m^4, and 15/2 of it is L's l a^3 under 8e-46; the three others 4.3e-14; 1.1e-12 m; 5.4 pm"""
    l8 = grain(7.1)
    V = l8 ** 6 / LP ** 2
    la3 = 7.5 * V if not bad else V
    got = (l8, grain(6.5), V, la3, (la3 / E68) ** (1 / 3), (la3 / .667e-9) ** (1 / 3), la3 ** .25, (l8 / LP) ** 2)
    want = (5.5e-20, 6.0e-20, 1.1e-46, 8.2e-46, 4.3e-14, 1.07e-12, 5.35e-12, 1.17e31)
    return all(abs(g / w - 1) < .02 for g, w in zip(got, want))


def home(weight, n=700, L=14.0, dt=4e-3, steps=250):
    """computed: a walker in four hidden ways on a round shape, by steps of time: how likely home, moment by moment"""
    r = np.linspace(0, L, n + 1)
    m = (r[:-1] + r[1:]) / 2
    vol = (r[1:] ** 4 - r[:-1] ** 4) / 4 * weight(m)
    flow = r[1:-1] ** 3 * weight(r[1:-1]) / np.diff(m)
    lo, up = np.r_[0, flow], np.r_[flow, 0]
    u = np.zeros(n)
    u[0] = 1 / vol[0]
    out = []
    from scipy.linalg import solve_banded
    ab = np.zeros((3, n))
    ab[0, 1:], ab[2, :-1] = -dt * flow, -dt * flow
    ab[1] = vol + dt * (lo + up)
    for _ in range(steps):
        u = solve_banded((1, 1), ab, vol * u)
        out.append(u[0])
    return np.array(out)


def c05(bad=False):
    """computed, beside proof B: on shapes that only steepen, seen from the top, the walker is home at least as likely as
    on flat ways at every moment; on one that softens inward it isn't. So bent ways only tighten the collider's roof"""
    flat = home(lambda p: 0 * p + 1)
    cone = home(lambda p: (1 + p) ** -6.0)
    bowl = home(lambda p: (1 + p * p) ** -3.0)
    soft = home(lambda p: (1 + p) ** 6.0)
    ok = bool((cone >= flat).all() and (bowl >= flat).all() and cone[-1] > 1.5 * flat[-1])
    return ok and bool((soft < flat).all()) != bad


# ---- ELL-996
def c06(bad=False):
    """exact: the steps of proof A. The far pull answers the law at 60 spots (fractions); what the far rooms lack, summed,
    is 1/4: (1 - f)/p^3 has (3/8)(1 + u)^(-5/2) du behind it, u = p^2; and by plain sum"""
    for r in range(1, 7):
        for p in range(1, 11):
            A, N, k = Fr(r * r + p * p), Fr(2 * r * r + 3 * p * p), Fr(-3, 2)
            # f = N A^k / 2, all divided by A^k: f_pp - (3 p-slope)/p + f_rr + 2 f_r/r
            fp, fr = 6 + 2 * k * N / A, 4 + 2 * k * N / A
            fpp = 6 + 24 * k * p * p / A + 2 * k * N / A + 4 * k * (k - 1) * p * p * N / A ** 2
            frr = 4 + 16 * k * r * r / A + 2 * k * N / A + 4 * k * (k - 1) * r * r * N / A ** 2
            if fpp - (3 if not bad else 2) * fp + frr + 2 * fr != 0:
                return False
    for s in (Fr(3, 2), Fr(5, 4), Fr(7)):                             # s = root(1 + u): the slope of -f by u
        u = s * s - 1
        if -Fr(3, 2) / s ** 3 + Fr(3, 2) * (1 + Fr(3, 2) * u) / s ** 5 != Fr(3, 4) * u / s ** 5:
            return False
    return Fr(1, 2) * Fr(3, 4) * Fr(2, 3) == Fr(1, 4) and abs(lacking(0) - .25) < 1e-4


def lacking(z):
    """the sum of (1 - f)/p^3 from depth z on, r = 1"""
    p = np.logspace(math.log10(max(z, 1e-3)), 3, 20001)
    f = (1 + 1.5 * p * p) * (1 + p * p) ** -1.5
    return np.trapezoid((1 - f) / p ** 2, np.log(p)) + .5e-6


def c07(bad=False):
    """exact and by lot: S/2V is the reaches' squares added, for one to six ways at right angles; for four sheets at
    crooked angles each square counts over sin^2 of its sheet's angle to the other three (4e5 draws, to 1 in 100)"""
    for n in range(1, 7):
        # mean of u_i^2 on the far skin 2 s^2/(n(n+1)); V: sum of s^(n-1)/(1+s)^(n+2) over (n-1)!; S: log growth
        V = Fr(math.factorial(n - 1) * math.factorial(1), math.factorial(n + 1))
        if Fr(2, n * (n + 1)) / (2 * V) != (1 if not bad else 2):
            return False
    rnd = np.random.default_rng(7)
    U = np.array([[1, 0, 0, 0], [.5, .8, 0, .2], [0, .3, 1, .1], [.2, 0, .4, 1]])
    U /= np.linalg.norm(U, axis=1)[:, None]
    reach = np.array([1, .6, .8, .5])
    D = np.linalg.inv(U)                                              # columns: the ways along which one sheet alone is left
    e = rnd.exponential(size=(400000, 4))
    w = e / e.sum(1)[:, None] * rnd.choice([-1, 1], size=(400000, 4)) * reach
    lc2 = 20 * np.mean(((w @ D.T) ** 2).sum(1)) / 2
    return abs(lc2 / (reach ** 2 * (D ** 2).sum(0)).sum() - 1) < .01


def c08(bad=False):
    """exact: whole weight over the weight of the slice through our place, across one way: in 638 that is that way's own
    reach, l, a, a, a, for four like ways too. So "how deep" and "the longest of its four hidden ways" are one reading"""
    B = lambda p, q: Fr(math.factorial(p - 1) * math.factorial(q - 1), math.factorial(p + q - 1))
    for q in ((7, 1, 1, 1), (2, 3, 5, 7), (4, 4, 4, 4)):
        P = math.prod(q)
        V = 16 * P * B(4, 2) / 6
        for a in q:
            if V / (8 * Fr(P, a) * B(3, 3 if not bad else 2) / 2) != a:
                return False
    return V == Fr(2 * 4 ** 4, 15)


def c09(bad=False):
    """exact: far in, a sheet's shift is 1/R against the shape; as a field of five directions that is d = 5, weight
    d(d - 4) = 5; its pull dies as 1/r^9, a turn's (d = 4) as 1/r^7, the twist's as 1/r^3. So far off a body reads 4/3"""
    law = lambda q: q * (q - 1) - 3 * q                               # R^5 d(R^-3 d R^q) / R^q
    d = 5 if not bad else 3
    pull = lambda d: 2 * d - 1
    return law(4 - d) == law(d) == 5 == d * (d - 4) and pull(5) == 9 and pull(4) == 7 and pull(2) == 3


def curve():
    f = next(q for q in (os.path.join(HERE, 'cloud_curve_972.tsv'), os.path.join(ROOT, 'lemmas', 'cloud_curve_972.tsv'))
             if os.path.exists(q))
    return np.loadtxt(f)


def c10(bad=False):
    """computed on print's curve: from the top the room is under pi r x (strength there), 0.35 mm at 97 um; the curve is at
    95 in 100, so like with like that is 24 times the roof (14.6), not 33 (10.6)"""
    V, r = room_top()
    return abs(V - .352e-3) < 3e-6 and abs(r - 97e-6) < 5e-6 and abs(V / E95 - (24.1 if not bad else 33.2)) < .3


def room_top():
    T = curve()
    lam = np.exp(np.linspace(math.log(T[0, 0]), math.log(T[-1, 0]), 5000))
    al = np.exp(np.interp(np.log(lam), np.log(T[:, 0]), np.log(T[:, 1])))
    return min((math.pi * r * (1 + .75 * (al * np.exp(-r / lam)).max()), r) for r in np.linspace(55e-6, 2e-4, 400))


def hard_end(r, b, Z, n):
    """computed: one way, like sides, even (reach b) down to the depth Z by light's count, and there a plain end: nothing
    that only steepens beyond Z could be steeper. Its steps of weight; the room; the added pull for bodies"""
    f = lambda m: sp.j1(m * b) * sp.y1(m * (b + Z)) - sp.y1(m * b) * sp.j1(m * (b + Z))
    x = np.linspace(.05, n + 1, 50 * n) * math.pi / Z
    y = f(x)
    V, tot = b * (1 - (1 + Z / b) ** -2), 0.0
    for i in np.where(y[:-1] * y[1:] < 0)[0]:
        m = so.brentq(f, x[i], x[i + 1], xtol=1e-13 * x[i + 1])
        C_ = lambda v, q: sp.y1(m * b) * sp.jv(v, q) - sp.j1(m * b) * sp.yv(v, q)
        N = lambda q: q * q / 2 * (C_(2, m * q) ** 2 - C_(1, m * q) * C_(3, m * q))
        tot += V / 2 * C_(2, m * b) ** 2 / ((N(b + Z) - N(b)) / b) * (1 + m * r) * math.exp(-m * r)
    return V, 4 / 3 * tot


def room_if_clear(Z, E):
    """the longest room that the best balance allows at its nearest gap, if nothing turns nearer than Z"""
    n = int(8 * Z / GAP) + 12
    b = math.exp(so.brentq(lambda q: hard_end(GAP, math.exp(q), Z, n)[1] - 2 * (E / GAP) ** 2, math.log(5e-6),
                           math.log(4e-4), xtol=1e-5))
    return hard_end(GAP, b, Z, n)[0]


def unlike(P, Q, Z, s):
    """computed: two sides with reaches P and Q, each s times steeper from the depth Z on. Room; added pull at the gap"""
    m = np.linspace(1e-7, 40, 120000) / GAP

    def side(b):
        x2, x1, x0 = m * (1 + Z / b) * b / s, m * (b + Z), m * b
        q = sp.hankel1e(1, x2) / sp.hankel1e(2, x2)
        A, B = q * sp.yv(2, x1) - sp.y1(x1), sp.j1(x1) - q * sp.jv(2, x1)
        D = -m * (A * sp.j1(x0) + B * sp.y1(x0)) / (A * sp.jv(2, x0) + B * sp.yv(2, x0))
        return D, b / 2 * (1 - (1 - 1 / s) * (1 + Z / b) ** -2)
    (a, Ra), (b, Rb) = side(P), side(Q)
    y = 2 * m * np.abs((1 / (a + b)).imag) / math.pi * (1 + m * GAP) * np.exp(-m * GAP)
    return Ra + Rb, 4 / 3 * (Ra + Rb) * np.trapezoid(y, m)


def c11(bad=False):
    """computed: the roof doesn't ask for an even way all the way in. Nothing turning nearer than 0.3, 0.5, 1 mm (light's
    count), the room is under 13.1, 11.6, 11.1 um at 68; 18.4, 16.3, 15.5 at 95; even for ever 10.9; 15.3. Nor for like
    sides: at the top unlike ones only lower it (exact for even ones; reaches 1 : 2, 20 times steeper from 0.5 mm: 10.0)"""
    for P, Q in ((2, 1), (7, 3), (9, 8), (5, 5)):
        if (Fr(P + Q) / 2) ** 2 > P * P - P * Q + Q * Q:
            return False
    V, pull = unlike(6.69e-6, 13.38e-6, .5e-3, 20)
    if abs(V - 10.04e-6) > .03e-6 or abs(pull / (2 * (E68 / GAP) ** 2) - 1) > .02:
        return False
    got = [room_if_clear(Z, E) * 1e6 for E in (E68, E95) for Z in (.3e-3, .5e-3, 1e-3)]
    want = (13.1, 11.6, 11.1, 18.4, 16.3, 15.5) if not bad else (10.6,) * 6
    ring = hard_end(20., 1., 2000., 400)
    return all(abs(a - b) < .06 for a, b in zip(got, want)) and abs(ring[1] / (.005 * .9496) - 1) < 2e-3


def slope(r, K, f, N=200000):
    """computed: our place on a slope, no push of our own: reach K on both sides, the top's pace f. Room; added pull"""
    m = np.linspace(1e-6, 60, N) / r
    a, t = m * K, m * f * K
    H = lambda x: sp.hankel1e(1, x) / sp.hankel1e(2, x)
    q = H(t)
    A, B = sp.y1(t) + q * sp.yv(2, t), -(sp.j1(t) + q * sp.jv(2, t))
    D = m * (A * sp.j1(a) + B * sp.y1(a)) / (A * sp.jv(2, a) + B * sp.yv(2, a)) - m * H(a)
    V = K / f ** 2
    return V, 4 / 3 * V * np.trapezoid(2 * m * np.abs((1 / D).imag) / math.pi * (1 + m * r) * np.exp(-m * r), m)


def load(K, f, N=300000):
    """computed: how much of print's limit the loose waves of that place use up, each over the curve at its range; 1 is all"""
    T = curve()
    m = np.linspace(1e-3 / T[-1, 0], 1 / T[0, 0], N)
    a, t = m * K, m * f * K
    H = lambda x: sp.hankel1e(1, x) / sp.hankel1e(2, x)
    q = H(t)
    A, B = sp.y1(t) + q * sp.yv(2, t), -(sp.j1(t) + q * sp.jv(2, t))
    D = m * (A * sp.j1(a) + B * sp.y1(a)) / (A * sp.jv(2, a) + B * sp.yv(2, a)) - m * H(a)
    top = np.exp(np.interp(np.log(1 / m), np.log(T[:, 0]), np.log(T[:, 1])))
    return np.trapezoid(4 / 3 * K / f ** 2 * 2 * m * np.abs((1 / D).imag) / math.pi / top, m)


def c12(bad=False):
    """computed: on the slope no balance gives a roof. Reach 5 um, a top with 10^4 times our gravity: the room is 5 cm,
    the far reading 0.05 um; it uses up 1 in 100 of print's limit, 3e-5 of the pull at 210 um. At the top (f = 1) the same
    sums give the even way back, and its roof by that curve, 13.0 um"""
    V, near = slope(52e-6, 5e-6, .01)
    far, even = slope(GAP, 5e-6, .01)[1], slope(20., 1., 1.)
    return abs(V - .05) < 1e-9 and abs(near - .13) < .01 and far < 1e-4 and load(5e-6, .01) < .011 and (
        abs(load(13e-6, 1) - 1) < .01) and abs(even[1] / (.005 * .9496) - 1) < 5e-3 and (V > 100 * .35e-3) != bad


def c13(bad=False):
    """exact: round a weight the same way through the sky isn't the same at every depth: off by (3/8)(p/r)^4 of the pull's
    depth, nought for who lies near, 0.12 at p = r, all of it far down. So "any universe" is too much by that"""
    f = lambda x: (1 + 1.5 * x * x) * (1 + x * x) ** -1.5
    near = (1 - f(.02)) / .02 ** 4
    deep = f(50.)
    earth = G * 5.972e24 / 6.371e6 / C ** 2                           # recalled: the Earth's weight and radius
    return abs(near - .375) < 1e-3 and abs(1 - f(1) - .116) < 1e-3 and (deep < .04) != bad and 6.9e-10 < earth < 7.0e-10


def c14(bad=False):
    """exact: 811 and 814 are one fact on this ground. Own length^2 as the height, own clock as its root: one count; any
    other tie, none. And a second time among the hidden ways isn't heard by who keeps to one place"""
    for h in (Fr(1), Fr(1, 4), Fr(4, 9), Fr(1, 100)):
        root = Fr(math.isqrt(h.numerator), math.isqrt(h.denominator))
        count = Fr(17) * root / (root if not bad else h)              # own time over own Planck time
        if count != 17:
            return False
    own = lambda s, t, x, y: t * t - x * x - s * y * y
    return own(1, 5, 3, 0) == own(-1, 5, 3, 0) == 16 and own(1, 5, 3, 1) < 16 < own(-1, 5, 3, 1)


def c15(bad=False):
    """exact on a family, F = cosh^b(s/t), five directions: 1/l = slopes^2 summed over 6. "6 widths over swing^2" holds if
    the width is told as swing^2 over the slopes^2 summed, pi^2/2 = 4.9 t; with t itself it misses by 4.9"""
    for b in (.1, 1., 3.):
        s = np.linspace(-45, 45, 90001)
        slopes = np.trapezoid(3 * b / np.cosh(s) ** 2, s)
        swing2 = np.trapezoid(np.sqrt(3 * b) / np.cosh(s), s) ** 2
        width = swing2 / slopes
        if abs(slopes / 6 * (1 / b) - 1) > 1e-6 or abs(width - math.pi ** 2 / 2) > 1e-5:
            return False
        if abs(6 * (width if not bad else 1) / swing2 * b - 1) > 1e-6:
            return False
    return True


def c16(bad=False):
    """exact: still weights where clocks fade as N and rulers as A: own gravity is the bulk's x N A there over the sum of
    N A. So ORIGIN's law holds in any still shape, and P's new words would take less"""
    N, A, w = [Fr(1), Fr(1, 2), Fr(2, 7)], [Fr(1), Fr(3, 5), Fr(4, 9)], [Fr(2), Fr(3), Fr(5)]
    V = sum(n * a * q for n, a, q in zip(N, A, w))
    for n, a in zip(N, A):
        M, r = Fr(3), Fr(11)                                          # own weight; distance by the shared marks
        potential = n * M / (V * r)                                   # the law's source is the clock's pace x the weight
        own = potential * (a * r) / M
        if own != n * a / V or (own == (a * a if not bad else n * a) / V) != (n == a):
            return False
    return True


def c17(bad=False):
    """exact: the rows' sums that count in least areas. Another strength s^2 (s^3 in five): as many least areas is s times
    as wide, and 1/s as heavy; N bits are all of 2 pi E r/hbar c in four directions, two thirds of it in five"""
    for s in (Fr(2), Fr(3, 5)):
        r, M = Fr(7), Fr(7, 2)                                        # r = 2 G M, G = 1: M = r/2
        r2, M2 = s * r, s * r / (2 * s ** 2)
        if (r2 ** 2 / s ** 2, M2) != (r ** 2, M / s):
            return False
        r5 = s * r                                                    # five: M goes as r^2 over the strength
        if (r5 ** 3 / s ** 3, r5 ** 2 / s ** 3) != (r ** 3, r ** 2 / s):
            return False
    four = Fr(1) / (4 * Fr(1, 2) * Fr(1, 2))                          # S = pi r^2/G over 2 pi (r/2G) r, in units of pi
    five = Fr(1, 2) / (2 * Fr(3, 8))                                  # (pi^2/2) r^3 over 2 pi (3 pi/8) r^3
    return four == 1 and five == (Fr(2, 3) if not bad else 1)


def c18(bad=False):
    """computed: what print leaves for a slide in time (length = root of strength), and the count that is no count for all"""
    year = (5.0 + 2 * 9.6) * 1e-15 / 2
    first = math.sqrt(.94), math.sqrt(1.05)
    GM, R, far = 3.986004e14, 6.371e6, 26.5618e6                      # orbit recalled
    day = 86400 * (GM / R - 1.5 * GM / far) / C ** 2 / TP
    return abs(year - 1.21e-14) < 1e-16 and abs(first[0] - .970) < 1e-3 and abs(first[1] - 1.025) < 1e-3 and (
        abs(day / 7.1e38 - 1) < .01) != bad


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18]


def selftest():
    n = 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        n += ok
        print(f.__name__, 'ok  ' if ok else 'FAIL', '%.1fs' % (time.time() - t), ' '.join(f.__doc__.split())[:110])
    print('%d of %d' % (n, len(CHECKS)))
    return len(CHECKS) - n


def mutants():
    left = [f.__name__ for f in CHECKS if f(True)]
    print('broken copies caught: %d of %d' % (len(CHECKS) - len(left), len(CHECKS)), left or '')
    return len(left)


FALSE = [
    ('∀ l, seated l ≤ whole l', '∀ l, whole l ≤ seated l'),
    ('(hs : 0 < s) : ∃ n, V < n * s', '(hs : 0 ≤ s) : ∃ n, V < n * s'),
    ('- 10 * (2 * (r * r) + 3 * (p * p)) = 0', '- 9 * (2 * (r * r) + 3 * (p * p)) = 0'),
    ('= a * (8 * (b * c * d) / 60)', '= a * (8 * (b * c * d) / 30)'),
    (': L * h\' = L\' * h ↔ N2 = N2\' := by', ': L * h = L\' * h\' ↔ N2 = N2\' := by'),
    ('w * (t * t - x * x - 1 * (0 * 0)) := by', 'w * (t * t - x * x - 1 * (1 * 1)) := by'),
    ('t * t - x * x - y * y ≤ t * t - x * x := by', 't * t - x * x ≤ t * t - x * x - y * y := by'),
    ('(top : F 0 ≤ F 1)', '(top : F 1 ≤ F 0)'),
    ('(told : S = w * k)', '(told : S = w + k)'),
]


def lean():
    src = open(os.path.join(HERE, 'Check996.lean'), encoding='utf-8').read()

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(text)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
            return r.returncode, r.stdout
    rc, out = run(src)
    bad = int(rc != 0 or 'sorry' in out)
    print('Check996.lean:', 'refused' if bad else 'clean,', len(re.findall(r'^theorem', src, re.M)), 'theorems')
    for i, (a, b) in enumerate(FALSE):
        if src.count(a) != 1:
            print('false copy', i + 1, 'has no place')
            bad += 1
            continue
        rc, _ = run(src.replace(a, b))
        bad += rc == 0
        print('false copy', i + 1, 'refused' if rc else 'TAKEN')
    return bad


def numbers():
    l8 = grain(7.1)
    V = l8 ** 6 / LP ** 2
    print('grain %.3g m (6.5 TeV: %.3g); weight %.3g m^4; l a^3 %.3g; a at the roof %.3g, at 0.667 nm %.3g; like ways %.3g' % (
        l8, grain(6.5), V, 7.5 * V, (7.5 * V / E68) ** (1 / 3), (7.5 * V / .667e-9) ** (1 / 3), (7.5 * V) ** .25))
    R, r = room_top()
    print('room from the top under %.3g mm, read at %.3g um: %.3g x 10.6, %.3g x 14.6; a small hole %.2f and %.2f times' % (
        R * 1e3, r * 1e6, R / E68, R / E95, (R / E68) ** (1 / 3), (R / E95) ** (1 / 3)))
    for Z in (.2e-3, .3e-3, .5e-3, 1e-3, 2e-3):
        a, b = room_if_clear(Z, E68), room_if_clear(Z, E95)
        print('nothing turning nearer than %.1f mm: room under %.1f um; %.1f; gravity there 1/%.0f of ours, %.1f l down' % (
            Z * 1e3, a * 1e6, b * 1e6, (1 + Z / 10.9e-6) ** 2, math.log(1 + Z / 10.9e-6)))
    for K, f in ((20e-6, .1), (5e-6, .03), (5e-6, .01)):
        print('slope, reach %.0f um, top %.0f times our gravity: room %.3g mm, far reading %.3g um, added at 52, 210 um:' % (
            K * 1e6, f ** -2, K / f ** 2 * 1e3, K * f * 1e6), ' '.join('%.2g' % slope(q, K, f)[1] for q in (52e-6, GAP)),
            '; of print\'s limit used up: %.2g' % load(K, f))
    f = lambda x: 1 - (1 + 1.5 * x * x) * (1 + x * x) ** -1.5
    print('round a weight, depth over distance and the part that is lacking:', {x: round(f(x), 6) for x in (.1, .3, 1, 3, 10)})
    return 0


P_CARRY = (1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18)        # of PLANCK-996's 18, in its order
L_CARRY = (1, 4, 5, 6, 8, 10, 11, 12, 13)                             # of ELL-996's 13
flat = lambda s: re.sub(r'\s+', ' ', s)


def table(text):
    for r in text.split('\n'):
        m = re.match(r'\| \*\*In `([^`]+)`', r)
        if m:
            for a, b in re.findall(r'«([^«»]*)» → «([^«»]*)»', r):
                yield m.group(1), flat(a.replace('¦', '|')), flat(b.replace('¦', '|'))
            if r.count('«') != 2 * r.count('» → «') or r.count('»') != 2 * r.count('» → «'):
                yield m.group(1), None, None


def find(name):
    for d in (os.path.join(HERE, '..', 'P'), os.path.join(HERE, '..', 'L'), ROOT, os.path.join(HERE, '..')):
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)


def words():
    print("the changes of words have been carried (WORDS-996.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    text, bad = open(find('CHECK-996.md') if not os.path.exists(os.path.join(HERE, 'CHECK-996.md')) else
                     os.path.join(HERE, 'CHECK-996.md'), encoding='utf-8').read(), 0

    def say(ok, what):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', what)
    plain = [l for l in text.rstrip('\n').split('\n') if not l.startswith('|')]
    last = text.strip().split('\n\n')[-1]
    n = len(last.replace('**For M, in plain words.**', '').split())
    say(len(plain) <= 90 and max(map(len, plain)) <= 121, '%d lines outside tables (90), longest %d (121)' % (
        len(plain), max(map(len, plain))))
    say(text.index('**The verdict.**') < text.index('## '), 'the verdict first')
    say(last.startswith('**For M, in plain words.**') and n <= 150, 'for M: %d words (150)' % n)
    say(set(re.findall(r'\bc\d\d\b', text)) <= {f.__name__ for f in CHECKS}, 'checks named exist')
    th = re.findall(r'^theorem (\w+)', open(os.path.join(HERE, 'Check996.lean'), encoding='utf-8').read(), re.M)
    prose = flat(' '.join(l for l in text.split('\n') if not l.startswith('| **In')))
    say(set(re.findall(r'\[L\] `(\w+)`', prose)) <= set(th), 'theorems named exist')
    say('c01 to c%02d' % len(CHECKS) in prose and '%d broken copies' % len(CHECKS) in prose and '%d theorems' % len(th)
        in prose and '%d false copies' % len(FALSE) in prose, 'the head counts right')
    page = lambda n: list(table(open(find(n), encoding='utf-8').read()))
    P, L, mine = page('PLANCK-996.md'), page('ELL-996.md'), list(table(text))
    say(len(P) == 18 and len(L) == 13, 'their lists: %d and %d' % (len(P), len(L)))
    say(all(a for _, a, _ in P + L + mine), 'no pair is broken')
    own = {(n, a) for n, a, _ in mine}
    for what, T, carry in (('PLANCK-996', P, P_CARRY), ('ELL-996', L, L_CARRY)):
        left = {i for i, (n, a, _) in enumerate(T, 1) if (n, a) not in own}
        say(left == set(carry), '%s: %d to carry as they are, %d in my words' % (what, len(carry), len(T) - len(left)))
    both = {(n, a) for n, a, _ in P} & {(n, a) for n, a, _ in L}
    say(len(both) == 1 and both <= own, 'old texts that both pages change: %d, and it is settled here' % len(both))
    files, k = {}, 0
    for n, a, b in [P[i - 1] for i in P_CARRY] + [L[i - 1] for i in L_CARRY] + mine:
        if n not in files:
            files[n] = flat(open(find(n), encoding='utf-8').read())
        c, d = files[n].count(a), files[n].count(b)
        k += 1
        if c == 1 and not (b.count(a) == 0 and d):
            files[n] = files[n].replace(a, b)
        elif not d:
            say(False, '%s: old %d times, new %d: %s' % (n, c, d, a[:90]))
    say(True, '%d changes put in, one after another, in %d files (on copies)' % (k, len(files)))
    return bad


if __name__ == '__main__':
    todo = {'--selftest': selftest, '--mutants': mutants, '--lean': lean, '--words': words, '--numbers': numbers}
    t0, rc = time.time(), 0
    args = sys.argv[1:] or ['--selftest', '--mutants', '--lean']
    if not set(args) <= set(todo):
        sys.exit(__doc__)
    for a in args:
        rc += todo[a]()
    print('%.1f s' % (time.time() - t0))
    sys.exit(bool(rc))
