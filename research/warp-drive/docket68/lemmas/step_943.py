#!/usr/bin/env python3
"""STEP-943 (items 943, 948): can a second crossing, with a light of its own, stand one small step along a wall from
ours?

Own code, but for s06, which puts a new shape into the seated law of small shakings of lemmas/cross_757.py (imported,
not copied).
exact:    s01 to s04, s09, s11 (the count), s16;   computed: s05, s06, s07, s08, s10, s12, s15;   estimate: s13, s14
READ:     r, E (HOWMUCH-943); 1.53 and 6 l5, "SOURCE's need, no row rests on it" (GAPS-8D-727); six copies, three
walls x two
          sides (COPIES-667); 3e-13; 2e-4 (MATCH-938, 2); one lone hole covers 18 to 21 a along a wall (SHAPE-8D-727)
Every sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --lint PAGE | --lean FILE"""
import importlib.util
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile
import time

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

sys.dont_write_bytecode = True
LEM = os.path.dirname(os.path.abspath(__file__)) + "/"
C, HC, LP = 299792458.0, 3.16152677e-26, 1.616255e-35                                   # m/s, J m, m
# hbar c in GeV m, Planck weight in GeV
GEVM, MPL = 1.973269804e-16, 1.220890e19
ELL, RH = (0.667e-9, 10.607e-6), (8.49e-18, 2.135e-16)
L5 = tuple((LP * LP * x) ** (1 / 3) for x in ELL)
RS = (.2, .15, .12)
PAIR = lambda q, f="%.2g": "; ".join(f % x for x in q)


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ------------------------------------------------------------------ the walls' reach, counted in grains (like walls)
def reach(X):
    """X = reach over the bulk's least length l8; l8^6 = (2/15) l5^3 a^3 (638).  Gives a in l5, a in metres (pair)."""
    x = .5 ** 0 * (2 / 15) ** (1 / 3) * X * X
    return x, tuple(x * q for q in L5)


def thick(X):
    """half thickness 1/M over the reach, for a field at strength one: push 12/(8 pi a) in grains = M^7 (as
    MAGNET-754, G10)"""
    return (12 / (8 * math.pi * X)) ** (-1 / 7) / X


def grains(x):
    """the record's reach x in l5, in grains"""
    return x / (2 * x ** 3 / 15) ** (1 / 6)


# ------------------------------------------------------------------ 1. the place
def ricci(met, z, e=2e-3):
    n = len(z)
    I = np.eye(n) * e

    def G(p):
        D = np.array([(met(p + v) - met(p - v)) / (2 * e) for v in I])
        low = (np.einsum("bac->abc", D) + np.einsum("cab->abc", D) - D) / 2
        return np.einsum("ad,dbc->abc", np.linalg.inv(met(p)), low)
    g = G(z)
    dG = np.array([(G(z + v) - G(z - v)) / (2 * e) for v in I])
    return np.einsum("aabc->bc", dG) - np.einsum("caba->bc", dG) + np.einsum("aae,ebc->bc", g,
        g) - np.einsum("ace,eba->bc", g, g)


def s01(bad=False):
    """Einstein's law for lengths shrunk by Om: Ric = 6 Om_ij/Om + eta (lap Om/Om - 7 (dOm)^2/Om^2); so a room of one
    slope g has
    Ric = -7 g^2 (times the metric), and a sheet's push goes as the jump of the slope, whatever Om is"""
    rng = np.random.default_rng(3)
    A = rng.normal(size=(4, 4)); A = A @ A.T / 6
    k = rng.normal(size=4) / 4
    eta = np.diag([-1.] + [1] * 7)
    Om = lambda z: 1.7 + k @ z[4:] + z[4:] @ A @ z[4:] / 2
    z = np.r_[np.zeros(4), rng.normal(size=4) / 5]
    R = ricci(lambda q: eta / Om(q) ** 2, z)
    o, d = Om(z), k + A @ z[4:]
    want = eta * (np.trace(A) / o - (7 if not bad else 6) * d @ d / o ** 2)
    want[4:, 4:] += 6 * A / o
    return np.abs(R - want).max() < 1e-4, dict(off=np.abs(R - want).max())


def s02(bad=False):
    """two walls one behind the other along one line, slopes -g, b, c: both push outward if -g < b < c.  Rooms'
    constant ~ slope^2:
    alike on all sides gives b = +-g and c = g: no second wall.  With steps: any R, any step.  Alike pushes: slopes
    1, 3, 5"""
    like = [(b, c) for b in (-1, 1) for c in (-1, 1) if 1 + b > 0 and c - b > 0]
    step = {R: .5 * math.log(1 / R) for R in (.5,) + RS}                                 # in reaches of the room between
    ladder = [2 * n + 1 for n in range(4)] if not bad else [n + 1 for n in range(4)]
    alike = {b - a for a, b in zip([-1] + ladder, ladder)}
    ok = like == [] and alike == {2} and near(step[.15], .9486, 1e-3)
    # any R at any step, with sound pushes
    got = []
    for R, s in itertools.product((1e-6, .1, .5, .999), (1e-3, 1., 50.)):
        # flat drawing, our slope to the left -max(b,1)
        b = (R ** -.5 - 1) / s
        got.append(b > -max(b, 1) and b + 1 > b)
    return ok and all(got), dict(step=step, grains={R: tuple(step[R] * grains(x) for x in (1.53, 6)) for R in step})


def s03(bad=False):
    """right-signed matter means Om curves up; then gravity's strength 1/Om^2 has one top along any line: no second
    top"""
    rng = np.random.default_rng(5)
    two = 0
    for _ in range(300):
        w = np.linspace(-5, 5, 801)
        a, s, j = rng.uniform(.05, 1, 5), rng.uniform(-4, 4, 5), rng.uniform(0, 1, 5)
        if bad:
            j[0] = -3
        O = 9 + rng.normal() * w * .3 + sum(J * A * np.logaddexp(w / A - S / A, S / A - w / A) for A, S, J in zip(a,
            s, j))
        f = 1 / O ** 2
        two += int(((f[1:-1] > f[:-2] * (1 + 1e-13)) & (f[1:-1] > f[2:] * (1 + 1e-13))).sum() > 1)
    return two == 0, dict(two=two)


def leaning(R=.17, h2=1.2):
    """rooms (height, slope) of ours and of a second crossing along wall line 1, one constant; directions: depth,
    walls 1, 2, 3"""
    eps = 1e-3
    h = math.sqrt((3 - h2 * h2) / 2)
    s = R ** -.5 - 1
    old = [(1., np.array(q) * [eps, 1, 1, 1]) for q in itertools.product((1, -1), repeat=4)]
    new = [(1 - s * (h2 - 1), np.array([a * eps, h2, b * h, c * h])) for a, b, c in itertools.product((1, -1), repeat=3)]
    return old, new, s, h


def s04(bad=False):
    """NEXT36-947's leaning sheet by my own road: least lean 35.26 degrees; the whole crossing; its sheets' pushes;
    each new room
    slides by itself, exact, no push either way, and then the 16 rooms no longer meet in one point"""
    th = []
    # a new slope on the sphere |g| = |c|, walls only
    c, rng = np.ones(3), np.random.default_rng(2)
    for n in rng.normal(size=(6000, 3)) * 10 ** rng.uniform(-3, 1, 6000)[:, None]:
        g = (c + n) / np.linalg.norm(c + n) * math.sqrt(3)
        if g[0] > 1 + 1e-7:
            th.append(math.degrees(math.acos((g - c)[0] / np.linalg.norm(g - c))))
    old, new, s, h = leaning()
    P = np.array([0, s, 0, 0.])
    f = lambda y, rooms: max(b + g @ y for b, g in rooms)
    meet = sum(abs(b + g @ P - f(P, old + new)) < 1e-9 for b, g in old + new)
    free = [(b - .01 * i, g) for i, (b, g) in enumerate(new)]                            # slid each by its own amount
    ps = [P * (1 + .001 * i) for i in range(-60, 200)]
    most = max(sum(abs(b + g @ p - f(p, old + free)) < 1e-9 for b, g in old + free) for p in ps)
    kk = {round(float(g @ g), 9) for _, g in old + free}
    # leaning sheet over one of our walls
    push = np.linalg.norm(new[0][1] - old[0][1]) / 2
    ok = abs(min(th) - (35.264 if not bad else 45)) < .3 and min(th) > (35.264 if not bad
        else 0) and meet == 16 and most < 16 and len(kk) == 1
    # light's 1/strength ~ the three walls' thicknesses
    alpha = push ** (-1 / 7) * h ** (-2 / 7)
    return ok, dict(least=min(th), push=push, other=h, meet=meet, most=most, alpha=alpha)


def law(M, e, q=1.0, n=120001):
    """one field, one line: v' = M sqrt(cos^2 v + e^2 b(v)), two whole turns; slope of ln Om = W/6; ours slopes -1,
    +1 (reach 1)"""
    v = np.linspace(-math.pi / 2, 1.5 * math.pi, n)[1:-1]
    vp = M * np.sqrt(np.cos(v) ** 2 + e * e * np.cos((v - math.pi / 2) / 2) ** 2)
    f2 = 1 + (q - 1) * .5 * (1 + np.tanh((v - math.pi / 2) * 6))
    cum = lambda y, x: np.r_[0, np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(x))]
    I = cum(vp * f2, v)
    f2 = f2 * 12 / np.interp(math.pi / 2, v, I)
    sl = -1 + cum(vp * f2, v) / 6
    y = cum(1 / vp, v)
    y -= np.interp(0, v, y)
    lnO = cum(sl, y)
    lnO -= np.interp(0, y, lnO)
    s = float(np.interp(math.pi, v, y))
    return dict(v=v, vp=vp, f2=f2, sl=sl, y=y, lnO=lnO, s=s, R=math.exp(-2 * np.interp(s, y, lnO)))


def shake(r, N, cut=1e-10, bad=False):
    """lowest shakings of field and gravity together (spin 0): -Psi'' + V Psi = m^2 Psi in the flat drawing,
    gravity's rules solved;
    V = -4 H' - 2 H p' + (ln B)'' + (ln B)'^2, H = -(ln Om)', p = ln phi', ln B = 3 ln Om - p (own derivation for
    seven along the wall)"""
    ph2 = r["f2"] * r["vp"] ** 2
    ok = np.nonzero(ph2 > cut * ph2.max())[0]
    Y = np.linspace(r["y"][ok[0]], r["y"][ok[-1]], N)
    L, P = CubicSpline(r["y"], r["lnO"])(Y), CubicSpline(r["y"], .5 * np.log(ph2))(Y)
    O, h = np.exp(L), Y[1] - Y[0]
    d = lambda f: np.gradient(f, h, edge_order=2) / O
    H, lB = -d(L), 4 * L - P
    V = -4 * d(H) - 2 * H * d(P - L) + d(d(lB)) + d(lB) ** 2
    if bad:
        V = V - 2 * d(d(lB))                                                             # the partner's sign turned
    c = 2 / (O[1:] + O[:-1]) / h
    D = V * O * h
    D[:-1] += c
    D[1:] += c
    m = O * h
    return eigh_tridiagonal((D / m)[1:-1], -c[1:-1] / np.sqrt(m[1:-2] * m[2:-1]), select="i", select_range=(0, 1))[0]


def s05(bad=False):
    """does it rest, with gravity in?  the least shaking has m^2 > 0 at every step; and it is what push and bend give
    by another road:
    m^2 = (push of the tails) (tail's fall - 7/a) / wall's weight, for a light second wall"""
    low = {}
    for M, e in ((6.5, .5), (13, .2), (13, .03), (40, .02)):
        low[(M, e)] = shake(law(M, e), 9000, bad=bad)[0]
    r = law(40, .02, q=.03)
    k = r["v"] > math.pi / 2
    T = np.trapezoid((r["f2"] * r["vp"] ** 2)[k], r["y"][k])
    F = .5 * np.interp(math.pi / 2, r["v"], r["f2"]) * (40 * .02) ** 2
    Om, Os = math.exp(np.interp(math.pi / 2, r["v"], r["lnO"])), r["R"] ** -.5
    est = F * (3.5 + math.sqrt(12.25 + 1600) - 7) / T / Os ** 2 * (Os / Om) ** 7
    two = shake(r, 14000, bad=bad)[0]
    return all(x > 0 for x in low.values()) and abs(two / est - 1) < .05, dict(low=low, two=two, est=est)


def jets(rooms, tau, y):
    """a smooth valley, tau ln(sum exp(room/tau)): its value and slopes up to the fourth"""
    b = np.array([q[0] for q in rooms]) + np.array([q[1] for q in rooms]) @ y
    G = np.array([q[1] for q in rooms])
    p = np.exp((b - b.max()) / tau)
    O = tau * math.log(p.sum()) + b.max()
    p = p / p.sum()
    k = p @ G
    X = G - k
    h = np.einsum("r,ri,rj->ij", p, X, X)
    t = np.einsum("r,ri,rj,rk->ijk", p, X, X, X)
    f = np.einsum("r,ri,rj,rk,rl->ijkl", p, X, X, X, X) - np.einsum("ij,kl->ijkl", h, h) - np.einsum("ik,jl->ijkl", h,
        h) \
        - np.einsum("il,jk->ijkl", h, h)
    return O, k, h / tau, t / tau ** 2, f / tau ** 3


def seated():
    sp = importlib.util.spec_from_file_location("cross_757", LEM + "cross_757.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def s06(bad=False):
    """the leaning crossing with thick sheets, pushed: at random spots the seated law of 757 holds for this very
    valley (m^2 x squares =
    squares, up to a flow), and its matter is right-signed everywhere looked at, so no shaking grows"""
    x = seated()
    old, new, s, h = leaning()
    rng = np.random.default_rng(8)
    worst, least = 0, 9
    for _ in range(4):
        y = np.r_[rng.normal() * .3, rng.uniform(-.3, 1.3) * s, rng.normal(size=2) * .5]
        g = jets(old + new, .3, y)
        M = np.array([x.shaking(g, x.fields(v))["rule"] for v in np.eye(210)]).T
        _, sv, vt = np.linalg.svd(M)
        n0 = int((sv > 1e-9 * sv[0]).sum())
        r = x.shaking(g, x.fields(vt[n0:].T @ rng.normal(size=210 - n0)))
        worst = max(worst, abs(r["left"] + r["squares"] * (1 if not bad else .5) - r["flow"]) / r["squares"])
    for y in rng.normal(size=(3000, 4)) * [3, s, 2, 2] + [0, s / 2, 0, 0]:
        least = min(least, np.linalg.eigvalsh(jets(old + new, .3, y)[2])[0])
    P = jets(old + new, .05, np.array([0, s, 0, 0.]))[0]
    return worst < 1e-6 and least > -1e-12, dict(worst=worst, least=least, height=P, thin=1 + s)


def dip(z):
    """steps of z thicknesses (1/M): how deep the push dips between the two walls, e (over 1: one wall, no dip)"""
    v = (np.arange(20000) + .5) * math.pi / 20000
    f = lambda e: float((1 / np.sqrt(np.cos(v) ** 2 + e * e * np.cos((v - math.pi / 2) / 2) ** 2)).sum() * math.pi
        / 20000)
    return brentq(lambda e: f(e) - z, 1e-9, 50) if f(1e-9) > z else 0.


def s07(bad=False):
    """two walls or one?  step ln(1/R)/2 reaches against the thickness a field at strength one can have"""
    out = {}
    for X in (grains(1.53), grains(6), 6., 12., 25.):
        out[X] = (thick(X) if not bad else thick(X) / 4,
            {R: dip(.5 * math.log(1 / R) / (thick(X) if not bad else thick(X) / 4)) for R in RS})
    # step in thicknesses at which the dip is gone
    melt = brentq(lambda z: dip(z) - 1, 1, 6)
    need = {R: tuple(brentq(lambda X: dip(.5 * math.log(1 / R) / thick(X)) - e, 1.2, 90) for e in (1, .5,
        .1)) for R in (.5,) + RS}
    first = {X: math.exp(-2 * melt * thick(X)) for X in (grains(1.53), grains(6), 6., 12.)}
    ks = sorted(out)
    ok = near(out[ks[0]][0], .69, .02) and near(out[ks[1]][0], .39,
        .02) and out[ks[0]][1][.12] > 1 and out[ks[1]][1][.15] > 1 and out[12.][1][.15] < .25
    return ok, dict(out=out, melt=melt, need=need, first=first)


def s08(bad=False):
    """rest: like turns push, fading as x^L with x = 1/Om, L > 7; a second wall a little too light is drawn back up
    the bend as x^7.
    At rest the second slope is (7 d x^7)(L - 7) > 0.  And how fast they part if nothing holds them"""
    ok = True
    for Ma in (1.44, 2.6, 7.6, 40):
        L = 3.5 + math.sqrt(12.25 + Ma * Ma)
        if bad:
            L = 7 - L / 7
        d, u = 1., math.log(3)
        c = 7 * d * math.exp(-7 * u) / (L * math.exp(-L * u))
        E = lambda s: -d * math.exp(-7 * s) + c * math.exp(-L * s)
        h = 1e-4
        ok &= abs(E(u + h) - E(u - h)) / (2 * h) < 1e-6 and (E(u + h) + E(u - h) - 2 * E(u)) > 0
    part, note = {}, {}
    for X in (grains(6), 12.):
        Ma, R = 1 / thick(X), .15
        e = min(1., dip(.5 * math.log(1 / R) * Ma))
        r = law(Ma, e)
        # push of the tails, walls weigh 12 each
        F = .5 * np.interp(math.pi / 2, r["v"], r["f2"]) * (Ma * e) ** 2
        Om, Os = math.exp(np.interp(math.pi / 2, r["v"], r["lnO"])), r["R"] ** -.5
        L = 3.5 + math.sqrt(12.25 + Ma * Ma)
        # the gap's own wave at rest, m a (s05's second road, two like walls)
        note[X] = math.sqrt(2 * F * (L - 7) / 12 / Os ** 2 * (Os / Om) ** 7)
        part[X] = tuple(math.sqrt(12 / (2 * F * (3.5 + math.sqrt(12.25 + Ma * Ma)))) * a / C for a in reach(X)[1])
    return bool(ok), dict(part=part, note=note)


# ------------------------------------------------------------------ 2. its light
def lights(w, E, k=3):
    """light's waves over one hidden line, strength E(w): -(E A')' = m^2 E A, loose ends; links by the exact sum of
    1/E"""
    h = w[1] - w[0]
    Em = 2 / (1 / E[1:] + 1 / E[:-1])
    D = np.zeros(len(w))
    D[:-1] += Em
    D[1:] += Em
    m = E * h * h
    return eigh_tridiagonal(D / m, -Em / np.sqrt(m[1:] * m[:-1]), select="i", select_range=(0, k - 1))[0]


def s09(bad=False):
    """own light: as many lights without rest mass as pieces into which spots of strength nought cut the way. 
    Light's strength going
    with the walls' angle (cos^2 v): two like turns pass such a spot once, always.  A floor instead gives n's light a
    rest mass"""
    r = law(7.6, .15)
    n = 6000
    w = np.linspace(-.9, r["s"] + .5, n)
    v, O = np.interp(w, r["y"], r["v"]), np.exp(np.interp(w, r["y"], r["lnO"]))
    flat = lights(w, O ** -4.)
    mid = np.interp(math.pi / 2, r["v"], r["y"])
    out = {}
    for fl in (1e-2, 1e-3, 1e-4, 1e-5):
        out[fl] = lights(w, O ** -4 * (np.cos(v) ** 2 + fl))[:2]
    cut = O ** -4 * np.cos(v) ** 2 if not bad else O ** -4 * (np.cos(v) ** 2 + 1e-2)
    i = int(np.searchsorted(w, mid))
    # the spot itself: both sides on their own
    if not bad:
        two = (lights(w[:i], cut[:i])[0], lights(w[i:], cut[i:])[0])
    else:
        two = (0, lights(w, cut)[1])
    fall = math.log(out[1e-3][1] / out[1e-5][1]) / math.log(100)
    # MeV: a pair of their electrons, if light were shared
    me = [1.022 * math.sqrt(R) for R in RS]
    # R up to which their electrons are under 100 GeV
    top = (100e3 / .511) ** 2
    return abs(flat[0]) < 1e-8 and flat[1] > 1 and max(abs(x) for x in two) < 1e-8 and abs(fall - .5) < .1, \
        dict(flat=flat, out=out, fall=fall, pair=me, top=top)


# ------------------------------------------------------------------ 3. the hole on both
def s10(bad=False):
    """one hole over all crossings: how many steps wide; the face's share nearer n; what E counts for; each light
    gets alike"""
    wide = {X: tuple(r / (.5 * math.log(1 / .15) * a) for r, a in zip(RH, reach(X)[1])) for X in (grains(1.53),
        grains(6), 12.)}
    share = {}
    # face per step of the flat drawing ~ Om^-4; slopes -1, 1, 3
    for R in RS:
        P = (4 if not bad else 1)
        x = np.linspace(0, 4000, 4000001) ** 1.0
        Om = lambda q: np.where(q < R ** -.5 - 1, 1 + q, R ** -.5 + 3 * (q - (R ** -.5 - 1)))
        f = Om(x) ** -P
        tot = 1 / 3 + np.trapezoid(f, x)
        k = x > R ** -.25 - 1                                                            # half way by the ruler
        share[R] = np.trapezoid(f[k], x[k]) / tot
    # a light held at a crossing: metric there is ours times one number, and light doesn't feel such a number: its
    # power by the shared clock is alike
    reads = {R: (R ** -.5, .5 * R ** -.5) for R in RS}
    exact = {R: ((R ** .75 - R ** 1.5) / 3 + R ** 1.5 / 9) / (1 / 3 + (1 - R ** 1.5) / 3 + R ** 1.5 / 9) for R in RS}
    # it ends where its width is .21 a (READ)
    cover = {X: tuple((.21 * a / r) ** 2 for r, a in zip(RH, reach(X)[1])) for X in wide}
    # lights that share alike; what a share reads there
    each = {n: {R: (1 / n, R ** -.5 / n) for R in RS} for n in (2, 4, 8, 27)}
    return all(near(share[R], exact[R], 2e-3) for R in RS) and min(min(q) for q in wide.values()) > 1e6, \
        dict(wide=wide, share=exact, reads=reads, cover=cover, each=each)


# ------------------------------------------------------------------ 4. our dark energy
def s11(bad=False):
    """six copies = three walls x two sides, copy k's leak m + A cos(th + 60 k), k and k+3 on one wall, above and
    below.  All alike:
    only waves of six a turn.  A further wall along one of the three makes that wall's pair unlike: a wave of two a
    turn is left"""
    # any law of one copy's leak; z: its surroundings
    F = lambda x, z: z * (x ** 2 + .3 * x ** 3 + .1 * x ** 4 + .05 * x ** 6)
    th = np.arange(720) * 2 * math.pi / 720

    def waves(z):
        E = sum(F(2.2 + .9 * np.cos(th + math.pi * k / 3), z[k % 3]) for k in range(6))
        c = np.abs(np.fft.rfft(E)) / 360
        return [round(float(c[n]), 12) for n in range(1, 7)]
    all3, one = waves((1.1, 1.1, 1.1) if not bad else (1.1, 1, 1)), waves((1, 1.07, 1.07))
    # how much of a copy's room past n's wall is lost
    miss = {R: R / 3 for R in RS}
    # so weak must a single one be (3e-13; 2e-4: READ)
    lone = [3 * x for x in (3e-13, 2e-4)]
    far = [.5 * math.log(1 / x) for x in lone]
    size = {X: tuple(HC / (16 * math.pi ** 2) / (.949 * a) ** 4 / 5.3e-10 for a in reach(X)[1]) for X
        in (grains(1.53), grains(6))}
    return max(all3[:5]) < 1e-9 and all3[5] > 1e-6 and one[1] > 1e-3 and max(one[0], one[2]) < 1e-9, \
        dict(all3=all3, one=one, miss=miss, over=[[miss[R] / x for x in (3e-13, 2e-4)] for R in RS], lone=lone,
            far=far, size=size)


def s12(bad=False):
    """so a step along the walls comes along all three alike: places at one, two, three steps at once, their
    strengths, and what they may hold"""
    out = {}
    for R in RS:
        h = R ** -.5 - 1
        out[R] = [(1 + n * h) ** -2 for n in (1, 2, 3)]
    count = (sum(1 for q in itertools.product((0, 1), repeat=3) if any(q)), sum(1 for q in itertools.product((-1, 0,
        1), repeat=3) if any(q)))
    s = lambda R, m: sum(c * (1 + n * (R ** -.5 - 1)) ** -4 for n, c in zip((1, 2, 3), m))
    one = math.sqrt(.107 / 7.45)
    full = [brentq(lambda R: s(R, m) - .107 / 7.45, 1e-4, .5) for m in ((1, 0, 0), (3, 0, 0), (3, 3, 1), (6, 12, 8))]
    # own warmth, three alike and nothing else
    warm = {R: (.107 / 7.45 / 3) ** .25 / math.sqrt(R) for R in RS}
    return count == ((7, 26) if not bad else (8, 27)) and near(full[0], one,
        1e-6) and full[1] > full[2] > full[3], dict(out=out, full=full, warm=warm)


def s13(bad=False):
    """what is heavy and shared at the walls' reach carries heat across: our sky's warmth above which the two would
    have one heat"""
    out = {}
    for X in (grains(1.53), grains(6), 12.):
        M = [GEVM / a for a in reach(X)[1]]
        out[X] = (M, [(1.66 * math.sqrt(106.75) * m ** (4 if not bad else 2) / MPL) ** (1 / 3) for m in M])
    v = out[12.][1]
    return 1e2 < min(v) < max(v) < 1e7, out


def s14(bad=False):
    """is it our sort of atoms?  light's and the strong force's strength go as one over the walls' thickness. 
    Thickness off by x moves the
    strong force's own scale (the proton's weight) by exp(2 pi x/(7 alpha_s)), alpha_s some 0.04 at a wall's reach"""
    k = 2 * math.pi / (7 * .04)
    x = {q: math.expm1(k * q) if not bad else k * q for q in (.01, .39)}
    lean = s04()[1]["alpha"]
    return near(x[.01], .25, .06) and 1.3 < lean < 1.5, dict(k=k, one=x[.01], lean=lean, prot=math.exp(k * (lean - 1)))


def s15(bad=False):
    """walls that reach farther: what stands in the way?  the hole has to cover the step, light has to be held within
    1e-19 m"""
    top = [min(r / 20, 1e-19) for r in RH]
    Xt = [math.sqrt(t / l / (2 / 15) ** (1 / 3)) for t, l in zip(top, L5)]
    now = [reach(X)[0] for X in (grains(1.53), grains(6))]
    ok = near(now[0], 1.53, 1e-9) and near(now[1], 6, 1e-9) and min(Xt) > (100 if not bad else 1e5)
    return ok, dict(top=top, X=Xt, twelve=reach(12.), trace=[(reach(12.)[1][i] / RH[i]) ** 2 for i in (0, 1)])


def s16(bad=False):
    """from far off, with no word on the step: gravity's pull of two of their grains over two of ours is (weight
    ratio)^2; a grain made alike by
    its own metre weighs sqrt(R) of ours in the shared Planck weight.  So R is a ratio of weights, and lighter kinds
    at no step at all look the same"""
    ok = True
    for R in RS:
        m = math.sqrt(R)                                                                 # by the depth factor
        pull = m * m if not bad else m
        ok &= near(pull, R, 1e-12)
    return ok, dict(weight={R: math.sqrt(R) for R in RS})


CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16]


def words():
    v = {f.__name__: f()[1] for f in CHECKS}
    for R, d in v["s02"]["step"].items():
        print("R %.2f: step %.2f reaches = %.1f to %.1f grains at 1.53; 6 l5" % ((R, d) + v["s02"]["grains"][R]))
    a = v["s04"]
    print("least lean %.2f deg; leaning sheet's push %.2f of a wall's, the two others %.2f; %d rooms meet, %d after "
          "sliding; 1/light x %.2f" % (
        a["least"], a["push"], a["other"], a["meet"], a["most"], a["alpha"]))
    print("least shaking m^2 a^2:", {k: "%.3g" % x for k, x in v["s05"]["low"].items()},
        "two roads %.4g %.4g" % (v["s05"]["two"], v["s05"]["est"]))
    print("757's law on the leaning valley: off by %.0e; least second slope %.0e" % (v["s06"]["worst"],
        v["s06"]["least"]))
    print("dip gone under a step of %.2f thicknesses" % v["s07"]["melt"])
    print("two walls to be seen only for R under", {"%.1f" % X: "%.3f" % x for X, x in v["s07"]["first"].items()})
    for X, (t, d) in v["s07"]["out"].items():
        x, a = reach(X)
        print("reach %.2f grains = %.1f l5 = %s m: half thickness %.2f a; dip at R .2 .15 .12: %s; push there %s of "
              "the most" % (
            X, x, PAIR(a), t, PAIR(d.values()), PAIR([min(1, e) ** 2 for e in d.values()])))
    print("reach needed (grains) for a dip at all; to a quarter of the push; to a hundredth:",
        {R: ["%.1f" % x for x in q] for R, q in v["s07"]["need"].items()})
    print("parting if not held, s:", {"%.1f" % X: PAIR(q) for X, q in v["s08"]["part"].items()})
    print("the gap's own wave, m a and GeV:", {"%.1f" % X: ("%.2f" % x,
        PAIR([x * GEVM / a for a in reach(X)[1]])) for X, x in v["s08"]["note"].items()})
    q = v["s09"]
    print("one light on a plane: m^2 a^2 %.0e, next %.3g; floor -> second light's m a:" % (q["flat"][0],
        q["flat"][1]), {f: "%.2g" % math.sqrt(x[1]) for f, x in q["out"].items()},
            "falls as floor^%.2f (m^2)" % q["fall"])
    print("shared light: a pair of their electrons from %s MeV; under 100 GeV for R up to %.1e" % (PAIR(q["pair"],
        "%.2f"), q["top"]))
    q = v["s10"]
    print("hole over step (R .15):", {"%.1f" % X: PAIR(w) for X, w in q["wide"].items()}, "face nearer n:",
        {R: "%.3f" % s for R, s in q["share"].items()},
          "E reads; half E reads:", {R: "%.2f, %.2f" % s for R, s in q["reads"].items()}, "covers R down to",
              {"%.1f" % X: PAIR(w, "%.0e") for X, w in q["cover"].items()})
    print("shares of 2, 4, 8, 27 lights, here and as read there:", {n: {R: "%.3f, %.2f" % x for R,
        x in d.items()} for n, d in q["each"].items()})
    q = v["s11"]
    print("waves 1..6 a turn, all alike:", q["all3"], "one wall unlike:", q["one"], "miss", {R: "%.3f" % x for R,
        x in q["miss"].items()},
          "over the allowed:", [PAIR(x, "%.0e") for x in q["over"]], "alone only if R under", PAIR(q["lone"]), "=",
              PAIR(q["far"], "%.1f"), "reaches; strip's unrest over our dark energy", {"%.1f" % X: PAIR(w,
                  "%.0e") for X, w in q["size"].items()})
    q = v["s12"]
    print("one, two, three steps:", {R: PAIR(x) for R, x in q["out"].items()}, "as warm as we, all of them: R under "
        "(1; 3; 7; 26 places)", PAIR(q["full"], "%.3f"), "own warmth of three alike:", {R: "%.2f" % x for R,
            x in q["warm"].items()})
    print("heat across: weight, roof (GeV):", {"%.1f" % X: (PAIR(a), PAIR(b)) for X, (a, b) in v["s13"].items()})
    q = v["s14"]
    print("strong force: thickness 1 in 100 off -> its scale by %.2f; leaning: light %.2f times weaker, the scale "
          "down %.0e times" % (q["one"], q["lean"], q["prot"]))
    q = v["s15"]
    print("longest reach %s m = %s grains; 12 grains = %.0f l5 = %s m; trace at the hole %s" % (PAIR(q["top"]),
        PAIR(q["X"]), q["twelve"][0], PAIR(q["twelve"][1]), PAIR(q["trace"], "%.0e")))
    print("their grain's weight over ours:", {R: "%.2f" % x for R, x in v["s16"]["weight"].items()})


def lint(path):
    bad, table = 0, False
    L = open(path, encoding="utf8").read().split("\n")
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); bad += 1
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at "
                     r"rest|still|static|quiet|motionless)", l):
            print("word, line %d: %s" % (i, l[:90])); bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    print("%d lines, %d words for M, %d faults" % (len(L) - (L[-1] == ""), n, bad))
    return bad == 0 and n <= 150 and len(L) <= 131


def quotes(path):
    """every quoted old text stands once in the page it names (scratch pages excepted)"""
    ok, t = True, open(path, encoding="utf8").read()
    mended = open(LEM + "../CHECK-NEXT-948.md", encoding="utf8").read()
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", t):
        p = next((q for q in (os.path.join(os.path.dirname(LEM[:-1]), page),) if os.path.exists(q)), None)
        for old, _ in re.findall(r"«(.*?)» → «(.*?)»", cell):
            n = " ".join(open(p, encoding="utf8").read().split()).count(old) if p else -1
            print("%-28s %2d  %s" % (page, n, old[:70])); ok &= n == 1 or old in mended
    return ok


def lean(path):
    exe = "/root/sci/bin/lean/lean"
    exe = exe if os.path.isfile(exe) else os.path.join(exe, "bin", "lean")
    src = open(path, encoding="utf8").read()
    run = lambda t: (lambda d: subprocess.run([exe, d], capture_output=True, text=True, timeout=55))(
        (lambda f: (f.write(t), f.close(), f.name)[2])(tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False,
            dir=os.path.dirname(os.path.abspath(path)))))
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    bad = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " "), re.M)
    base = src.split("/- broken copies")[0]
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bad)
    for f in os.listdir(os.path.dirname(os.path.abspath(path))):
        if re.fullmatch(r"tmp\w+\.lean", f):
            os.unlink(os.path.join(os.path.dirname(os.path.abspath(path)), f))
    print("broken copies refused: %d of %d" % (ref, len(bad)))
    return good.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        words(); return 0
    if a[0] == "--lint":
        return 0 if lint(a[1]) else 1
    if a[0] == "--quotes":
        return 0 if quotes(a[1]) else 1
    if a[0] == "--lean":
        return 0 if lean(a[1]) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, FloatingPointError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            got = bool(f()[0]); print(("ok   " if got else "FAIL ") + f.__name__ + "  "
                + " ".join(f.__doc__.split())[:150])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
