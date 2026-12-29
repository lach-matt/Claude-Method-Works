#!/usr/bin/env python3
"""closed_956.py -- endless inward, closed outward (items 956, 958, 959): what 638's shape has of it, what is a law, and
what a round closed hidden space would be beside it.  Own code.

  A  the shape         a1 to a6      B  the law            b1 to b4      C  no way up again   c1 to c3
  D  the round sphere  d1 to d6      E  what it does       e1 to e3
  --words tries the page's own numbers, its form, and the old sentences it wants changed.

Depth factor F: 1 at the top; clocks go as 1/F, own gravity as 1/F^2.  h: the hidden space scaled so that ours is flat
beside it, g = F^-2 (ours + h).  k: how steeply F rises away from a sheet (1/l for our plane, 1/a for a wall).
"Nothing below nought" is, for every hidden direction n,   Ric_h(n,n) + 6 F''(n,n)/F >= 3 H^2   (H: our sky's growth).

python3 closed_956.py [--selftest | --mutants | --words]        no argument: the numbers of CLOSED-956.md
                                                                (--words from elsewhere: D68=path of docket68)
"""
import itertools
import math
import os
import re
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1, jv, y1, yv

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("D68") or os.path.join(HERE, "..")          # the record: docket68 (this file sits in its lemmas)
C, G, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
ELL = (0.667e-9, 10.607e-6)                 # an example; the largest that is allowed (68 in 100)
AW = (9e-27, 8e-25)                         # a wall's reach (READ, the record)
H0 = 67.4e3 / 3.0857e22                     # recalled
LH = C / (H0 * math.sqrt(0.685))            # the dark energy's length
CASSINI = (2.1e-5, 2.3e-5)                  # READ in the record, B6P-SCALE.md
MD4 = 7.1e3                                 # GeV, READ 2102.10874, table 10, four hidden ways
MUT, OUT, CHECKS = "", {}, []


def m(name, good, bad):
    return bad if MUT == name else good


def check(f):
    CHECKS.append(f)
    return f


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------------------------------------------- the bend, by jets
def ricci(g, dg, ddg):
    """Ricci from the metric's value, first and second slopes: dg[c][a][b], ddg[c][d][a][b]"""
    gi = np.linalg.inv(g)
    low = 0.5 * (np.einsum('bca->abc', dg) + np.einsum('cba->abc', dg) - dg)            # low[a][b][c]
    gam = np.einsum('ad,dbc->abc', gi, low)
    dgi = -np.einsum('ab,ebc,cd->ead', gi, dg, gi)
    dlow = 0.5 * (np.einsum('ebca->eabc', ddg) + np.einsum('ecba->eabc', ddg) - ddg)
    dgam = np.einsum('ead,dbc->eabc', dgi, low) + np.einsum('ad,edbc->eabc', gi, dlow)
    return (np.einsum('aabc->bc', dgam) - np.einsum('caab->bc', dgam)
            + np.einsum('aad,dbc->bc', gam, gam) - np.einsum('acd,dab->bc', gam, gam))


def conformal(F, dF, ddF):
    """jets of F^-2 eta in eight directions"""
    eta = np.diag([-1.0] + [1.0] * 7)
    g = eta / F**2
    dg = np.einsum('c,ab->cab', -2 * dF / F**3, eta)
    ddg = np.einsum('cd,ab->cdab', 6 * np.outer(dF, dF) / F**4 - 2 * ddF / F**3, eta)
    return g, dg, ddg


# ------------------------------------------------------------------------------------------------- A, the shape
@check
def a1():
    """any four steps: each room solves the bulk's law with one constant, 7(k1^2 + .. + k4^2)"""
    rng, worst = np.random.default_rng(1), 0
    for _ in range(6):
        k = rng.uniform(0.2, 3, 4)
        y = rng.uniform(0.1, 2, 4)
        dF = np.concatenate([np.zeros(4), k])
        F = 1 + k @ y
        g, dg, ddg = conformal(F, dF, np.zeros((8, 8)))
        want = -m("a1", 7, 6) * (k @ k) * g
        worst = max(worst, np.abs(ricci(g, dg, ddg) - want).max() / np.abs(want).max())
    return worst < 1e-12


def side(power, n=4):
    """room of one side with F^-power, in units of 1/(k1..kn): the t^(n-1)/(n-1)! shells of F = 1 + t"""
    if power <= n:
        return None
    top = math.factorial(n - 1) * math.factorial(power - n - 1)
    return Fr(top, math.factorial(power - 1) * math.factorial(n - 1))


@check
def a2():
    """all its room: 1/840 a side and 2/105; by gravity's own weight 1/120 and 2/15"""
    r8, r6 = side(m("a2", 8, 7)), side(6)
    num = quad(lambda t: t**3 / 6 / (1 + t)**8, 0, np.inf)[0]
    rng = np.random.default_rng(2)                      # by throwing darts, four unlike steps
    k = np.array([0.7, 1.3, 2.0, 0.4])
    u = rng.random((400000, 4))
    y = u / (1 - u) / k
    w = (1 + y @ k)**-8.0 / np.prod((1 - u)**2 * k, axis=1)
    OUT["side8"], OUT["side6"], OUT["all8"], OUT["all6"] = r8, r6, 16 * r8, 16 * r6
    return (r8 == Fr(1, 840) and r6 == Fr(1, 120) and 16 * r8 == Fr(2, 105) and 16 * r6 == Fr(2, 15)
            and near(num, 1 / 840, 1e-9) and near(w.mean() * np.prod(k), 1 / 840, 0.03))


@check
def a3():
    """length to depth factor F along any way: ln F over its steepness, so no end; own room: the same, a logarithm"""
    k = np.array([0.7, 1.3, 2.0, 0.4])
    ok = True
    for n in ([1, 0, 0, 0], [0.5, 0.5, 0.5, 0.5], [0.1, 0.9, 0.3, 0.2]):
        n = np.array(n) / np.linalg.norm(n)
        s = k @ n
        for F in (10., 1e3):
            L = quad(lambda r: 1 / (1 + s * r), 0, (F - 1) / s, limit=200)[0]
            ok &= near(L, math.log(F) / s, 1e-6)

    def own(F):
        return m("a3", 1, 2) * (math.log(F) - 11 / 6 + 3 / F - 1.5 / F**2 + 1 / (3 * F**3)) / 6
    for F in (3., 50., 1e4):
        ok &= near(quad(lambda t: t**3 / 6 / (1 + t)**4, 0, F - 1, limit=400)[0], own(F), 1e-6)
    OUT["own"] = lambda F: 16 * own(F)
    return ok


@check
def a4():
    """the tunnel: at depth factor F the sixteen sides close into one surface with no edge, of a girth that settles"""
    corners = [tuple(s if j == i else 0 for j in range(4)) for i in range(4) for s in (1, -1)]
    cells = {d: set() for d in range(4)}
    for sg in itertools.product((1, -1), repeat=4):
        vs = [tuple(sg[i] if j == i else 0 for j in range(4)) for i in range(4)]
        for d in range(4):
            for c in itertools.combinations(sorted(vs), d + 1):
                cells[d].add(c)
    count = [len(cells[d]) for d in range(4)]
    each = {t: sum(set(t) < set(c) for c in cells[3]) for t in cells[2]}

    def loop(F, a, b):                                  # once round the top in the plane of two ways, by its own rods
        return 4 * math.hypot(a, b) * (F - 1) / m("a4", F, 1)
    OUT["sides"] = count
    ok = count == [8, 24, 32, 16] and len(corners) == 8 and set(each.values()) == {2}
    return ok and near(loop(1e6, 1, 0.3), loop(1e9, 1, 0.3), 1e-5) and near(loop(1e6, 1, 0.3), 4 * math.hypot(1, .3),
        1e-5)


def pieces(neigh, nodes):
    seen, out = set(), 0
    for s in nodes:
        if s in seen:
            continue
        out += 1
        stack = [s]
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x)
                stack += [z for z in neigh(x) if z not in seen]
    return out


@check
def a5():
    """how many inward ends: away from the top two sides touch across one sheet if there are two ways or more"""
    def ends(n):
        nodes = list(itertools.product((1, -1), repeat=n))
        apart = 1 if m("a5", n, 2) == 1 else 0
        return pieces(lambda x: [] if apart else [x[:i] + (-x[i],) + x[i + 1:] for i in range(n)], nodes)
    OUT["ends"] = [ends(n) for n in (1, 2, 3, 4)]
    return OUT["ends"] == [2, 1, 1, 1]


def foot(ell, growth=None):
    """a growing sky: own size of the sky at depth r is sinh((r_f - r)/ell) x ell; the foot by a ruler"""
    return ell * math.asinh((growth or LH) / ell)


@check
def a6():
    """under a growing sky the depth has a foot: 82; 73 l by a ruler, yet endless by our clock and in halvings"""
    ok = True
    for l in (1.0, 0.3):                                # the law of depth: s'^2 = s^2/l^2 + 1, s'' = s/l^2
        rf = foot(l, 50.)
        s = lambda r: l * math.sinh((rf - r) / l)
        ok &= near(s(0), 50., 1e-9)
        h = 1e-4
        ok &= near(((s(1 + h) - s(1 - h)) / 2 / h)**2, m("a6", 1, 0) + s(1)**2 / l**2, 1e-6)
    OUT["foot"] = [foot(l) for l in ELL]
    OUT["footl"] = [foot(l) / l for l in ELL]
    OUT["footw"] = [foot(a) / a for a in AW]
    # light's time to r by our clock: LH ln[tanh(rf/2l)/tanh((rf-r)/2l)], without end at the foot
    t = [math.log(math.tanh(82 / 2) / math.tanh(e / 2)) for e in (1e-3, 1e-6, 1e-12)]
    ok &= t[0] < t[1] < t[2] and near(t[2] - t[1], math.log(1e6), 1e-3)
    # places where gravity is halved again and again: no last one, all before the foot
    rf = OUT["footl"][0]
    place = lambda n: rf - math.asinh(math.sinh(rf) * 2**(-n / 2))
    ps = [place(n) for n in (1, 2, 100, 230, 240, 260, 300)]
    ok &= all(a < b < rf for a, b in zip(ps, ps[1:])) and near(ps[0], math.log(2) / 2, 1e-6)
    OUT["half"], OUT["n10"] = ps[0], sum(place(n) < rf - 1 for n in range(1, 400))
    return ok


# ------------------------------------------------------------------------------------------------- B, the law
@check
def b1():
    """hidden ways scaled like ours, nothing below nought: every way leads down without end <=> the room is finite"""
    rng, seen = np.random.default_rng(3), [0, 0]
    phi = np.linspace(0, 2 * math.pi, 2881)[:-1]
    U = np.stack([np.cos(phi), np.sin(phi)], 1)
    R = np.geomspace(1e-3, 1e7, 1500)
    for trial in range(40):
        n = rng.normal(size=(3, 2))
        n /= np.linalg.norm(n, axis=1)[:, None]
        c = rng.uniform(0.2, 1, 3)
        d = rng.uniform(-1, 1, 3)
        b = rng.normal(size=2) * 0.7
        rec = np.abs(U @ n.T) @ c + U @ b                # how fast F grows along each way, far out
        if abs(rec.min()) < 0.05:
            continue
        F = np.abs(R[:, None, None] * (U @ n.T)[None] - d) @ c + R[:, None] * (U @ b)[None] + 3
        F = np.where(F > 1e-2, F, 1e-2)                  # where F would reach nought, gravity grows without end
        shell = (F**-4.0).mean(1) * 2 * math.pi * R      # two hidden ways: gravity's weight is F^-4
        part = np.concatenate([[0], np.cumsum((shell[1:] + shell[:-1]) / 2 * np.diff(R))])
        settles = part[-1] < 1.01 * part[np.searchsorted(R, 1e5)]
        down = rec.min() > m("b1", 0, -0.6)
        seen[int(down)] += 1
        if settles != down:
            return False
    return min(seen) > 5


@check
def b2():
    """exact step of the law: a way that doesn't lead down once never does, from any spot (F bends up only)"""
    rng = np.random.default_rng(4)
    for _ in range(200):
        n, c, d = rng.normal(size=(5, 4)), rng.uniform(0.1, 1, 5), rng.normal(size=5)
        v = rng.normal(size=4)
        F = lambda y: (c * np.abs(n @ y - d)).sum() - (m("b2", 0, 1) * np.abs(3 * y).sum())
        for _ in range(3):
            x = rng.normal(size=4) * 3
            f = [F(x + t * v) for t in (0, 1, 2, 5, 50)]
            sl = [(f[i + 1] - f[i]) / (s2 - s1) for i, (s1, s2) in enumerate(zip((0, 1, 2, 5), (1, 2, 5, 50)))]
            if any(q < p - 1e-9 for p, q in zip(sl, sl[1:])):
                return False
    return True


def swell(mm, p, r):
    """h = dr^2 + s^2 (round), F: a hidden space that swells; both conditions of 'nothing below nought'"""
    s = lambda x: x * (1 + x * x)**((mm - 1) / 2)
    F = lambda x: (1 + x * x)**(p / 2)
    h = 1e-3 * max(r, 0.05)
    d1 = lambda f: (f(r + h) - f(r - h)) / 2 / h
    d2 = lambda f: (f(r + h) - 2 * f(r) + f(r - h)) / h**2
    rad = -3 * d2(s) / s(r) + 6 * d2(F) / F(r)
    tan = -d2(s) / s(r) + 2 * (1 - d1(s)**2) / s(r)**2 + 6 * d1(s) * d1(F) / s(r) / F(r)
    return rad, tan


@check
def b3():
    """where it fails with nothing below nought: a hidden space that bends by itself and swells"""
    mm, p = m("b3", 0.75, 0.999), 0.1
    ok = all(min(swell(mm, p, r)) > 0 for r in np.geomspace(0.05, 1e4, 60))
    grows = 3 * mm - 6 * p > -1                          # the room's integrand goes as r^(3m - 6p): endless
    endless = p < 1                                      # by a ruler the way has no end, and F has none either
    return ok and grows and endless


@check
def b4():
    """far gravity needs finite room, whatever the bend: a way that stays level has endless room; a push below nought or
    a sky that falls back lets a way lead up"""
    level = [quad(lambda z: (1 + z)**-3, 0, 5)[0] + (Z - 5) * 6**-3 for Z in (1e4, 1e5, 1e6)]
    ok = level[2] > 9 * level[1] > 80 * level[0]
    kink = m("b4", -1, 1)                                # F's slope drops from 1 to 0 at z = 5: a push below nought
    ok &= kink < 0
    # sky that falls back: pace cosh((d-r)/l)/cosh(d/l): down to a floor, then up without end
    W = lambda r: math.cosh(3 - r) / math.cosh(3)
    return ok and W(3) < W(0) and W(9) > W(0)


# ------------------------------------------------------------------------------------------------- C, no way up again
def gap(Fm, S, k, kp):
    """how far light from one top has spread when it reaches the other (s): under nought it has met itself before, so the
    way isn't a shortest one.  Straight slopes k down from F = 1 to Fm and kp up again to F = S."""
    d, dp = (Fm - 1) / k, (Fm - S) / kp
    return d + (1 - m("c1", 2, 1) * (k + kp) / Fm * d) * dp


def law(Fm, S, k, kp):
    return k * (Fm - 2) / (Fm - 1) <= kp * (2 * S - Fm) / (Fm - S)


@check
def c1():
    """the law of two tops: k(Fm-2)/(Fm-1) <= k'(2S-Fm)/(Fm-S); so like tops keep the floor over half our pace"""
    rng = np.random.default_rng(5)
    for _ in range(4000):
        S = 10**rng.uniform(-1, 1.5)
        Fm = max(1, S) * (1 + 10**rng.uniform(-2, 1.5))
        k, kp = 10**rng.uniform(-1, 1, 2)
        if law(Fm, S, k, kp) != (gap(Fm, S, k, kp) >= 0):
            return False
    # the same with a rounded floor, by running the spread itself: s'' = 2 (F''/F) s where nothing is below nought
    for Fm, S in ((1.8, 1.), (2.3, 1.), (10., 6.0), (10., 7.2)):
        d, dp, w = Fm - 1, Fm - S, 0.02
        s, v, r, dr = 1e-9, 1.0, 0.0, 2e-4
        F, u, hit = 1.0, 1.0, False
        while r < d + dp - 1e-9:
            f2 = -2 * math.exp(-((r - d) / w)**2 / 2) / (w * math.sqrt(2 * math.pi))
            v += 2 * f2 / F * s * dr
            u += f2 * dr
            s, F, r = s + v * dr, F + u * dr, r + dr
            hit |= s < 0
        if hit == law(Fm, S, 1, 1):
            return False
    OUT["like"] = brentq(lambda F: gap(F, 1, 1, 1), 1.5, 5)
    OUT["faint"] = brentq(lambda S: gap(148.4, S, 1, 1), 75, 148)      # 5 l down, walls as steep as ours
    return near(OUT["like"], 2, 1e-9) and OUT["faint"] > 148.4 / 2


def span(k, xc):
    """closed shape of two hidden ways (AdS soliton, f = 1 - x^5, x = floor's F over F): how far round a sheet of step k
    runs from its lowest spot to the crossing"""
    x1 = (1 - k * k)**0.2

    def g(u):
        x = x1 - (x1 - xc) * u * u
        return 2 * u * k * (x1 - xc) / ((1 - x**5) * math.sqrt(max(1 - x**5 - k * k, 1e-300)))
    return quad(g, 0, 1, limit=200)[0]


def lune(q):
    def h(c):
        k1 = math.sqrt(c / (1 + q * q))
        xc = (1 - c)**0.2
        return span(k1, xc) + span(q * k1, xc) - m("c2", 2, 1) * math.pi / 5
    c = brentq(h, 0.02, 0.99999)
    return c, (1 - c)**0.2, math.sqrt(c / (1 + q * q))


@check
def c2():
    """a closed shape of two hidden ways with our two sheets and one constant, nothing else: it exists, and crosses
    twice"""
    rows = []
    for q in (1, 0.5, 0.1):
        c, xc, k1 = lune(q)
        k2 = q * k1
        f = 1 - xc**5
        right = k1 * k2 / f - math.sqrt((1 - k1 * k1 / f) * (1 - k2 * k2 / f))      # square crossing
        pas = max(1, (1 - k1 * k1)**0.2 / xc)                                         # over the steeper sheet
        rows.append((q, c, xc, pas))
        if abs(right) > 1e-9 or not 0 < c < 1 or pas > 2:
            return False
    # the bend of the building block, by jets: r^2 (eta + f dt^2) + dr^2/(r^2 f), one constant
    r = 1.7
    f0, f1, f2 = 1 - r**-5, 5 * r**-6, -30 * r**-7
    g = np.diag([-r * r, r * r, r * r, r * r, r * r * f0, 1 / (r * r * f0)])
    A = r * r * f0
    A1, A2 = 2 * r * f0 + r * r * f1, 2 * f0 + 4 * r * f1 + r * r * f2
    dg, ddg = np.zeros((6, 6, 6)), np.zeros((6, 6, 6, 6))
    dg[5] = np.diag([-2 * r, 2 * r, 2 * r, 2 * r, A1, -A1 / A**2])
    ddg[5][5] = np.diag([-2, 2, 2, 2, A2, 2 * A1**2 / A**3 - A2 / A**2])
    OUT["lune"] = rows
    return np.abs(ricci(g, dg, ddg) + 5 * g).max() < 1e-10


@check
def c3():
    """closed like a ball, the four sheets cross an even number of times; folded once over, or on a ring, once"""
    ball = [s for s in (1, -1)]                          # y1 = .. = y4 = 0 on the four-sphere: the two poles
    folded = {tuple(sorted((s, -s))) for s in ball}      # the two poles made one place
    # on a ball any closed walk crosses each sheet an even number of times: sides flip and must come home
    rng = np.random.default_rng(6)
    for _ in range(300):
        side_, flips = [1] * 4, [0] * 4
        for i in rng.integers(0, 4, 37):
            side_[i] *= -1
            flips[i] += 1
        for i in range(4):
            if side_[i] != 1 and m("c3", True, False):
                flips[i] += 1
        if any(x % 2 for x in flips):
            return False
    return len(ball) == 2 and len(folded) == 1


# ------------------------------------------------------------------------------------------------- D, the round sphere
@check
def d1():
    """a round one whose size nothing holds: space bends 1/(1+n) as much as clocks slow; the Sun's number"""
    gam = lambda n: (1 - Fr(n, n + 2)) / (1 + Fr(n, n + m("d1", 2, 1)))
    OUT["gam"], OUT["errs"] = gam(4), float((1 - gam(4)) / Fr(23, 1000000))
    return gam(4) == Fr(1, 5) and all(gam(n) == Fr(1, n + 1) for n in range(1, 7))


@check
def d2():
    """a free size far down is felt less: 5.1 l and deeper passes the Sun (law READ, hep-th/9911055, eq. 27)"""
    low = -(CASSINI[0] - 2 * CASSINI[1])                 # two errors
    om = 1 / low - 2
    d = 0.5 * math.log(m("d2", 2, 3) * om / 3 + 1)
    OUT["free"], OUT["freeF"] = d, math.exp(d)
    OUT["freem"] = [d * l for l in ELL]
    al = 1 / (3 + 2 * om)
    return near(al, math.exp(-2 * d) / 3, 1e-9) and abs(d - 5.10) < 0.01


def shape(p, q):
    """weak warp F = 1 + eps(-p z - q z^2) on the round four-sphere: size's mass^2 over eps^2, by lobes mu(8 - mu)"""
    one = p * p * Fr(1, 5)                               # mean of (p z)^2
    two = q * q * (Fr(3, 35) - Fr(1, 25))                # of q(z^2 - 1/5) squared
    return 4 * (8 - 4) * one + 10 * (8 - 10) * two


@check
def d3():
    """two like tops always run off; unlike ones can hold if ½ < q/p < 1.87; the draft's raised pole is a floor, no
    top"""
    edge = math.sqrt(float(shape(1, 0) / -shape(0, 1)))
    OUT["edge"] = edge
    tops = lambda p, q: (-p - 2 * q < 0) and (-p + 2 * q > 0)       # F least at both poles
    b = (0.1, 1, 1, 1)                                   # the draft's second pole: F's bend there is b^2 - 2A
    A = m("d3", 1, 0)
    OUT["pole"] = [x * x - 2 * A for x in b]
    # B23, term by term: kappa = 16 A^2/5 - (2/7)(sum D^2 - (sum D)^2/5)
    kap = lambda A: 16 * A * A / 5 - 2 / 7 * (sum((x * x - A)**2 for x in b) - sum(x * x - A for x in b)**2 / 5)
    OUT["kap"] = (kap(0), kap(1))
    return (shape(0, 1) < 0 and tops(1, 0.6) and shape(1, Fr(6, 10)) > 0 and not tops(1, 0.4) and abs(edge - 1.87) < 0.01
            and max(OUT["pole"]) < 0 and near(kap(0), -14851 / 43750, 1e-3 * 6) and near(kap(1), 130199 / 43750, 1e-3))


@check
def d4():
    """how small a round one would have to be: by colliders, and by the balances if its size is held"""
    MP = math.sqrt(HB * C / (8 * math.pi * G)) * C**2 / 1.602176634e-10                 # GeV
    V = MP**2 * (2 * math.pi)**m("d4", 4, 2) / MD4**6
    R = (V * 3 / (8 * math.pi**2))**0.25 * 1.973269804e-16
    OUT["Rc"] = R
    OUT["range"] = 1 / math.sqrt(130199 / 43750)         # reach of the size's own pull, in R/eps
    return 1.2e-12 < R < 1.7e-12 and near(OUT["range"], 0.580, 1e-3)


def endless(r):
    w = lambda x: (4 / math.pi**2) / (x * (j1(x)**2 + y1(x)**2))
    a = quad(lambda x: w(x) * math.exp(-x * r), 0, 1, limit=400)[0]
    return (a + quad(lambda x: w(x) * math.exp(-x * r), 1, 1 + 60 / r, limit=2000)[0]) / 2


def capped(r, Fc):
    D = lambda x: j1(x) * yv(1, x * Fc) - y1(x) * jv(1, x * Fc)
    N = lambda x: yv(1, x * Fc) * jv(2, x) - jv(1, x * Fc) * yv(2, x)
    tot, step = 0.0, math.pi / (Fc - 1) / 20
    x = step / 2
    old = D(x)
    while x < 40 / r:
        new = D(x + step)
        if old * new < 0:
            z = brentq(D, x, x + step)
            h = 1e-5 * z
            tot += abs(2 * N(z) * 2 * h / (D(z + h) - D(z - h))) * math.exp(-z * r)
        x, old = x + step, new
    return tot * (1 - Fc**-2) / 2


@check
def d5():
    """extra pull at 7 and 50 um, endless and closed further down (largest l; gravity's five kinds, potential)"""
    r = [7e-6 / ELL[1], 50e-6 / ELL[1]]
    f = m("d5", 4 / 3, 1)
    OUT["end"] = [f * endless(x) for x in r]
    OUT["cap"] = {F: [f * capped(x, F) for x in r] for F in (3, 10, 50)}
    ok = near(endless(20), 1 / 800, 0.04) and near(capped(r[0], 60), endless(r[0]), 0.01)
    return ok and near(OUT["end"][0], 0.45, 0.02) and near(OUT["end"][1], 0.024, 0.03)       # the record's 45 and 2.4


@check
def d6():
    """sum rules (the first in print, READ hep-th/0106140, eq. 13): 638 obeys; flat hidden space can't close"""
    k = [Fr(7, 10), Fr(13, 10), Fr(2), Fr(2, 5)]         # pushes 24 k_i on each sheet against 84 sum k^2 in the rooms
    vol = Fr(1)
    for x in k:
        vol /= x
    room = 16 * side(8) * vol                            # all sixteen sides, F^-8
    sheets = 0
    for x in k:
        three = Fr(math.factorial(2) * math.factorial(3), math.factorial(6) * math.factorial(2)) * vol * x      # F^-7
        sheets += 24 * x * 8 * three
    pull = m("d6", 84, 83) * sum(x * x for x in k) * room
    return sheets == pull


# ------------------------------------------------------------------------------------------------- E, what it does
@check
def e1():
    """hairs: the way down is nought at the top only in 638; on a closed ball there must be a second bald spot"""
    rng = np.random.default_rng(7)
    k = np.array([0.7, 1.3, 2.0, 0.4])
    bare = 0
    for _ in range(2000):                                # rounded sheets: F = 1 + sum k (sqrt(d^2 + y^2) - d)
        y = rng.normal(size=4) * 3
        slope = k * y / np.sqrt(0.01 + y * y)
        bare += np.linalg.norm(slope) < 1e-9
    b2 = [0.01, 1, 1, 1]                                 # the draft's raised pole: bald spots of its warp on the ball
    others = [1 / (1 - x) for x in b2 if x != 1 and abs(1 / (1 - x)) < 1]
    spots = 2 + len(others)
    tot = (-1)**4 * 1 + m("e1", 1, 0)                    # top +1, floor +1 in four ways
    return bare == 0 and spots == 2 and tot == 2


@check
def e2():
    """the deep end: a faller's own time is a quarter round, finite; by our clock none arrives"""
    q = quad(lambda s: 1 / math.sqrt(1 - s * s), 0, 1)[0]       # W = e^(-r/l), dr W/sqrt(1 - W^2)
    L = [1 / math.sqrt(1 / l**2 + 3 / a**2) for l, a in zip(ELL, AW)]
    OUT["fall"] = [m("e2", q, 2 * q) * l / C for l in ELL]
    OUT["fallw"] = [q * x / C for x in L]
    light = [ELL[0] * (F - 1) / C for F in (1e3, 1e6, 1e9)]
    return near(OUT["fall"][0], 3.5e-18, 0.02) and near(OUT["fall"][1], 5.6e-14, 0.02) and light[2] > 900 * light[1]


@check
def e3():
    """any number of universes in one arrangement, weaker ones too: every sheet pushes outward, so one top, and from
    each of them the way outward ends there"""
    rng = np.random.default_rng(8)
    for _ in range(300):
        z = np.sort(rng.uniform(-5, 5, 9))
        c = rng.uniform(0.05, 1, 9)
        if MUT == "e3":
            c[4] = -3
        t = np.linspace(-9, 9, 3601)
        F = np.abs(t[:, None] - z) @ c + rng.uniform(-0.9, 0.9) * c.sum() * t
        up = np.diff(F) < -1e-12
        if np.count_nonzero(up[1:] & ~up[:-1]):          # it rose and falls again: a second top
            return False
    return True


# ------------------------------------------------------------------------------------------------- the page's words
def fmt(x, n=2):
    return "%.*g" % (n, x)


def numbers():
    run(quiet=True)
    own = OUT["own"]
    lines = ["room of a side %s, all %s; gravity's own weight %s, %s" % (OUT["side8"], OUT["all8"], OUT["side6"],
        OUT["all6"]),
             "own hidden room to F = 1e3: %.2f; 1e36: %.0f; 1e32: %.0f (reaches multiplied)" % (own(1e3), own(1e36),
                 own(1e32)),
             "foot: %.1f; %.1f l = %s m; %s m; along a wall %.0f; %.0f a" % (*OUT["footl"], *map(fmt, OUT["foot"]),
                 *OUT["footw"]),
             "first halving %.3f l; halvings till one l above the foot %d" % (OUT["half"], OUT["n10"]),
             "inward ends for 1, 2, 3, 4 ways: %s; surface at any depth %s" % (OUT["ends"], OUT["sides"]),
             "like tops: floor at F = %.4f; 5 l down a second top at F = %.1f, gravity %.1e of ours" % (OUT["like"],
                 OUT["faint"],
                                                                                              OUT["faint"]**-2),
             "closed with two sheets (q, c, floor's pace, pass): %s" % [[round(x, 3) for x in r] for r in OUT["lune"]],
             "free round: %s, %.0f errors off; free but deep: %.2f l = %s m; %s m, F = %.0f" % (OUT["gam"],
                 OUT["errs"], OUT["free"],
                                                                                       *map(fmt, OUT["freem"]),
                                                                                           OUT["freeF"]),
             "weak warps: unlike tops hold for q/p 0.5 to %.2f; kappa %.4f, %.4f; far pole's bend %s" % (OUT["edge"],
                 *OUT["kap"],
                                                                                                 OUT["pole"]),
             "collider: R under %s m; reach of a held size %.3f R/eps" % (fmt(OUT["Rc"]), OUT["range"]),
             "extra pull at 7; 50 um: endless %.3f; %.4f" % tuple(OUT["end"]),
             *["   closed at F = %d (%.1f l): %.3f; %.5f" % (F, math.log(F), *v) for F, v in OUT["cap"].items()],
             "faller's own time %s; %s s down the depth, %s; %s s the steepest way" % (*map(fmt, OUT["fall"]),
                 *map(fmt, OUT["fallw"]))]
    print("\n".join(lines))


def words():
    bad = []
    path = os.path.join(HERE, "CLOSED-956.md")
    page = open(path if os.path.exists(path) else os.path.join(D68, "CLOSED-956.md"), encoding="utf-8").read()
    rows = page.split("\n")
    text_ = [r for r in rows if not r.startswith("|")]
    if len(text_) > 130:
        bad.append("lines: %d" % len(text_))
    bad += ["long line %d: %d" % (i + 1, len(r)) for i, r in enumerate(rows) if len(r) > 121 and not r.startswith("|")]
    flat = " ".join(page.split())
    tail = flat[flat.index("**For M, in plain words.**") + 26:]
    if len(tail.split()) > 160:
        bad.append("for M: %d words" % len(tail.split()))
    run(quiet=True)
    e0, e1_ = OUT["end"]
    c = OUT["cap"]
    want = {"1/840": OUT["side8"] == Fr(1, 840), "2/105": OUT["all8"] == Fr(2, 105), "2/15": OUT["all6"] == Fr(2, 15),
            "82; 73 ℓ": [round(x) for x in OUT["footl"]] == [82, 73] or [round(x, 0) for x in OUT["footl"]] == [82, 72],
            "55 nm; 0.77 mm": near(OUT["foot"][0], 55e-9, 0.01) and near(OUT["foot"][1], 0.77e-3, 0.01),
            "0.35 ℓ": near(OUT["half"], 0.35, 0.02), "5.1 ℓ": abs(OUT["free"] - 5.1) < 0.02,
            "3.4 nm; 54 μm": near(OUT["freem"][0], 3.4e-9, 0.01) and near(OUT["freem"][1], 54e-6, 0.01),
            "1.4e-12 m": near(OUT["Rc"], 1.4e-12, 0.03), "35,000 errors": near(OUT["errs"], 35000, 0.01),
            "45; 2.4": near(e0, .45, .01) and near(e1_, .024, .02),
            "28; 0.02": near(c[3][0], .28, .03) and near(c[3][1], .0002, .2),
            "43; 1.5": near(c[10][0], .43, .02) and near(c[10][1], .015, .02),
            "45; 2.3": near(c[50][0], .45, .01) and near(c[50][1], .023, .02),
            "0.69 of the top's pace for like pushes, 0.41 for 1 to 20": near(lune(0.05)[1], 0.41,
                0.02) and near(lune(1)[1], 0.69, 0.01),
            "1.87": abs(OUT["edge"] - 1.87) < 0.005,
            "3.5e-18; 5.6e-14 s": near(OUT["fall"][0], 3.5e-18, .02) and near(OUT["fall"][1], 5.6e-14, .02),
            "2.7e-35; 2.4e-33 s": near(OUT["fallw"][0], 2.7e-35, .03) and near(OUT["fallw"][1], 2.4e-33, .03),
            "1.02e-4": 0.9e-4 < OUT["faint"]**-2 < 1.1e-4}
    for w, ok in want.items():
        if w not in flat:
            bad.append("not on the page: " + w)
        if not ok:
            bad.append("doesn't come out: " + w)
    for f, old in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| «(.+?)» →", page):
        text = open(os.path.join(D68, f), encoding="utf-8").read()
        n = text.count(old.replace(" / ", "\n")) if " / " in old else text.count(old)
        if n != 1:
            bad.append("%s: «%s» stands %d times" % (f, old[:50], n))
    print("\n".join(bad) if bad else "words: all right (%d lines beside tables, %d words for M)" % (len(text_),
        len(tail.split())))
    return not bad


def run(quiet=False):
    bad = []
    for f in CHECKS:
        try:
            ok = bool(f())
        except Exception as err:                         # a broken copy may break outright: that is caught too
            ok = False
            if not MUT:
                print(f.__name__, repr(err))
        if not ok:
            bad.append(f.__name__)
        if not quiet:
            print("%-3s %-5s %s" % (f.__name__, "ok" if ok else "WRONG", " ".join(f.__doc__.split())))
    return bad


def mutants():
    global MUT
    missed = []
    for f in CHECKS:
        MUT = f.__name__
        for g in CHECKS:
            if g is f:
                try:
                    ok = bool(g())
                except Exception:
                    ok = False
                if ok:
                    missed.append(MUT)
    MUT = ""
    print("%d broken copies, %d caught" % (len(CHECKS), len(CHECKS) - len(missed)), missed)
    return not missed


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    if "--words" in sys.argv:
        sys.exit(0 if words() else 1)
    if "--selftest" in sys.argv:
        b = run()
        print("%d checks, %d wrong" % (len(CHECKS), len(b)))
        sys.exit(1 if b else 0)
    numbers()
