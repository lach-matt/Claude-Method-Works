#!/usr/bin/env python3
"""The README's way out at position n, put to the math (item 1000).  Own code; numpy for the runs.
--selftest  w01 to w16, each with its numbers      --mutants  a broken copy of each (all must be caught)
--words     the page's form, each old text once    --lean     WayOut1000.lean and its false copies
--tsv       writes WAYOUT-1000.tsv                 (each mode under a minute, one process, one thread)
Units inside: hbar = c = 1; lengths in the hole's radius r, times in beats r/c.
D = 5: a hole of five directions smaller than l, our sheet through its middle; D = 4: our own four."""
import math
import os
import re
import subprocess
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
PI, LN2 = math.pi, math.log(2)
LP, CC, HB, EV = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
BODY, SMALL = 2.5e28, 7.12e9                      # a body's README; the theorem's least one
ELLS = (0.667e-9, 10.607e-6)
ALL = 106.75                                      # all kinds we know
PRICE = {5: 64 / 27, 4: 125 / 27}                 # a hole that is its own flash, each layer through its own face
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) < tol
def trap(y, x): return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)


def solve(f, lo, hi, n=200):
    """root of a rising f between lo and hi, by halving the logarithm"""
    for _ in range(n):
        mid = math.sqrt(lo * hi)
        lo, hi = (lo, mid) if f(mid) > 0 else (mid, hi)
    return math.sqrt(lo * hi)


# ---------------------------------------------------------------- 1. the test
def kappa(D): return (D - 3) / 2                                   # the pull, in 1/r
def width2(D): return ((D - 1) / 2)**(2 / (D - 3)) * (D - 1) / (D - 3)   # (aim that is just caught / r) squared
def smarr(D): return (D - 2) / (D - 3)                             # E = smarr * S * kappa / 2 pi


def lead(D):
    """S^4 = lead * g * (kappa t) * S_h^3 : free light of g kinds through the hole's own width"""
    return (4 / 3)**4 * (PI**2 / 30) * PI * width2(D) * kappa(D)**2 * (smarr(D) / (2 * PI))**3


def folds(N, Nh, D=5, g=2.0, price=None):
    """e-folds (kappa t) that N bits take out of a room of Nh bits"""
    return (PRICE[D] if price is None else price) * LN2 / lead(D) * N * (N / Nh)**3 / g


def glow(D, g): return g / (120 * PI) if D == 5 else 9 * g / (10240 * PI)     # one beat's glow times r, by width


def life(Nh, D=5, g=ALL):
    """e-folds (kappa t) that the white face lasts in a quiet sky: ln(2 E / one e-fold's or beat's debt)"""
    E = (3 if D == 5 else 2) * Nh * LN2 / (4 * PI)                 # E r
    return math.log(2 * E / (glow(D, g) * (1 if D == 5 else 2)))


def least_room(N, D=5, g=2.0, price=None, extra=1.0):
    return solve(lambda n: life(n, D) - extra * folds(N, n, D, g, price), N, N**2)


def hole5(Nb, l):
    l5 = (LP**2 * l)**(1 / 3); r = (2 * Nb * LN2 / PI**2)**(1 / 3) * l5
    return r, 3 * Nb * LN2 * HB * CC / (4 * PI * r)


def hole4(Nb):
    r = LP * math.sqrt(Nb * LN2 / PI)
    return r, HB * CC * Nb * LN2 / (2 * PI * r)


@check
def w01(m=False):
    """the leaving's law, told in e-folds of the face, has one number, 8/45, in four directions and in five"""
    a, b = lead(5), lead(4)
    ok = abs(a - 8 / 45) < 1e-13 and abs(b - 8 / 45) < 1e-13
    six = lead(6) / lead(5)
    # second direction: follow rays, find the width; add up heat's own sum
    for D in (4, 5):
        k = D - 3; lo, hi = 1.0, 6.0
        for _ in range(50):
            x = (lo + hi) / 2                                       # turning point exists iff max of f/r^2 > 1/x^2
            r = np.linspace(1.0001, 12, 200001); caught = np.max((1 - r**-k) / r**2) < 1 / x**2
            lo, hi = (x, hi) if caught else (lo, x)
        ok &= near(lo**2, width2(D) if not m else 4.0 * width2(D), 1e-6)
    w = np.linspace(1e-6, 60, 600001); e = trap(w**3 / np.expm1(w), w)   # flux a side = g T^4 e / (8 pi^2)
    ok &= near(e / (8 * PI**2), PI**2 / 120, 1e-6)
    OUT["w01"] = dict(lead5=a, lead4=b, six_over_five=six, coefficient_ln2_45_8=LN2 * 45 / 8,
                      with_price5=PRICE[5] * LN2 * 45 / 8, with_price4=PRICE[4] * LN2 * 45 / 8)
    return bool(ok and near(six, 1.215, .01))


@check
def w02(m=False):
    """of a room of Nn bits a white face lets out (lead g L / ln 2)^(1/4) Nn^(3/4), no more; so N bits want room
       N^(4/3) at every N, in four directions and in five; at own size next to nothing gets out"""
    ok = True; q = .75 if not m else .8; tab = {}
    for D in (5, 4):
        for N in (SMALL, 1e16, BODY, 1e45, 1.3651e66):
            Nn = N**(4 / 3); L = life(Nn, D); got = (lead(D) * 2 * L / LN2)**.25 * Nn**q
            ok &= near(folds(got, Nn, D, 2.0, 1.0), L, 1e-9); tab[(D, "%.3g" % N)] = got / N; ok &= 1 < got / N < 4
    own = {nm: (lead(5) * g * life(BODY) / LN2)**.25 * BODY**-.25 for nm, g in (("light", 2), ("all kinds", ALL))}
    up = {pr: solve(lambda n: folds(n, n, 5, ALL, price=pr) - life(n, 5), 3, 1e6) for pr in (1.0, PRICE[5])}
    # the slowest lawful way: same order out as in, each layer through the face as it is just then
    x = (np.arange(200000) + .5) / 200000; slow = {}
    for D, a in ((5, 1), (4, 2)):
        W = x**-a + (1 - x)**-a; h = W**(-1 / 3); h /= h.mean(); each = .5 * np.mean(W * h**4)
        K = np.mean((1 - x)**-a * h**4 * (1 - x)**(-1 / (D - 3)))
        base = folds(BODY, BODY**(4 / 3), D, price=1.0); slow[D] = (each * base / kappa(D), K * base, life(BODY**(4 / 3), D))
    ok &= near(slow[5][0], 6.55, .01) and near(slow[5][1], 14.16, .01)
    c43 = {D: solve(lambda z: life(z * BODY**(4 / 3), D) - slow[D][1] / z**3, .05, 9) for D in (5, 4)}
    floor = {D: least_room(BODY, D, 2.0, price=1.0) / BODY**(4 / 3) for D in (5, 4)}
    OUT["w02"] = dict(part_that_fits=tab, gets_out_at_own_size=own, own_size_passes_up_to_bits=up,
                      kinds_wanted_at_own_size=folds(BODY, BODY, g=1.0, price=1.0) / life(BODY),
                      slowest_lawful_beats_folds_life=slow, least_room_over_N43=dict(floor=floor, slowest_lawful=c43),
                      coefficient=lead(5) / LN2, life_coefficients=(180 * LN2, 10240 * LN2 / 18))
    return bool(ok and 40 < up[PRICE[5]] < 50 and own["light"] < 1e-6)

@check
def w03(m=False):
    """which n: a narrow hole has the same room at every n of one arrangement; with another strength there it goes as
       the root; a wide one as n's G; an own-size hole would want an n stronger than the bulk has to give"""
    ok = True; res = {}
    def s5(E, G5): return (4 * PI / 3)**1.5 * math.sqrt(2 * G5 / PI**2) * E**1.5      # nats in a hole of weight E
    def s4(E, G): return 4 * PI * G * E * E
    for g in (1e-3, .2, 7.0, 1e4):
        ok &= near(s5(3.0, g) / s5(3.0, 1), math.sqrt(g) if not m else g, 1e-12) and near(s4(3.0, g) / s4(3.0, 1), g, 1e-12)
    l = ELLS[0]; l5 = (LP**2 * l)**(1 / 3); r, E = hole5(BODY, l)
    ok &= near(s5(E / (HB * CC), l5**3), BODY * LN2, 1e-9)                            # the bits come back out of the law
    wide = lambda g: s4(E / (HB * CC), g * LP**2) / (BODY * LN2)                      # room at n, narrow here, wide there
    ok &= near(wide(1e12), 9 * PI / 8 * r * 1e12 / l, 1e-9)
    for ll in ELLS:
        a5 = (LP**2 * ll)**(1 / 3); line = []
        for N in (SMALL, BODY, 1e40):
            rr = hole5(N, ll)[0]; line.append(N**(1 / 3) / (9 * PI / 8 * rr / ll))
        ok &= near(line[0], line[2], 1e-9)                                           # the line asks nothing of N
        top = [9 * ll / (16 * a * a5) for a in (6.0, 1.5)]                            # the record's edge (638's shape)
        res["l=%.3g" % ll] = dict(line=line[1], top=top, over=(line[1] / top[1], line[1] / top[0]), l_over_l5=ll / a5)
        ok &= line[1] > top[1]
        E0 = hole5(BODY, ll)[1]; rn = 2 * 6.6743e-11 * top[1] * E0 / CC**4           # the widest it can be at any n
        res["l=%.3g" % ll]["longest_way_out_s"] = 180 * rn / CC; ok &= 180 * rn / CC < 1e-3 * (2e-7 if ll < 1e-8 else 2e-4)
    # one constant for the whole bulk: no walls give a narrow hole more room than three alike with no bend inward
    rng = np.random.default_rng(4); z = rng.dirichlet(np.ones(4), 20000)              # shares of the constant
    best = float(np.max(np.sqrt(z[:, 0] * z[:, 1] * z[:, 2])) / math.sqrt(1 / 27)); ok &= best <= 1
    Nh = BODY**(4 / 3)
    res.update(roomy_narrow_at_n_up_to=[8 / (9 * PI) * ll / hole5(Nh, ll)[0] for ll in ELLS], narrow_up_to_r_over_l=8 / (9 * PI), best_of_20000_walls=best**.5,
               l_over_which_five={N: LP * math.sqrt(2 * N**(4 / 3) * LN2 / PI**2) for N in (SMALL, BODY)},
               kinds_n_may_have=124.8 * Nh * math.exp(-14.16))
    OUT["w03"] = res
    return bool(ok)



def hole5_g(Nb, lp, l):
    """the same in metres and joules with another Planck length (hbar, c the same)"""
    l5 = (lp**2 * l)**(1 / 3); r = (2 * Nb * LN2 / PI**2)**(1 / 3) * l5
    return r, 3 * Nb * LN2 * HB * CC / (4 * PI * r)


# ---------------------------------------------------------------- light that is turned back on the way out
def release(T, q, D=5, turn=2.0, n=240, p=None, heal=True):
    """a hole that empties in T beats by its own clock; of each part that leaves, the share q turns back at `turn` radii.
       Round layers, each crossing by Einstein's law.  Returns the part still inside when an edge shuts (0: none does)."""
    k = D - 3; p = {5: .75, 4: .6}[D] if p is None else p
    x = lambda s: max(0.0, 1 - s)**p
    R = np.zeros(0); w = np.zeros(0); cap = 1.0
    sub = 2
    for i in range(n):
        m0, m1 = x(i / n), x((i + 1) / n); e = m0 - m1
        M = m0 + np.concatenate(([0.0], np.cumsum(w)))[:-1] if len(w) else np.zeros(0)
        if len(w):
            y = R**k - M
            if np.min(y - w) <= 0: return m0
            share = 1 - w / y; ej = e * np.concatenate(([1.0], np.cumprod(share)))[:-1]
            w = w * (1 + ej / y) if heal else w
        rn = turn * m0**(1 / k); j = int(np.searchsorted(R, rn))
        R = np.insert(R, j, rn); w = np.insert(w, j, q * e)
        for _ in range(sub):
            M = m1 + np.concatenate(([0.0], np.cumsum(w)))[:-1]
            fi = 1 - M / R**k; fo = 1 - (M + w) / R**k
            if np.min(fo) <= 0: return m1
            pace = np.concatenate(([1.0], np.cumprod(fi / fo)))[:-1]
            R = R - .5 * fi * pace * T / n / sub
            if np.any(R <= 0): return m1
    return 0.0


def longest(q, D=5, turn=2.0, n=240, p=None):
    lo, hi = .2, 40.0
    for _ in range(14):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if release(mid, q, D, turn, n, p) < 2e-2 else (lo, mid)
    return math.sqrt(lo * hi)


@check
def w04(m=False):
    """with 6 in 100 of its own light turned back near by the leaving has to be over in 3.6 to 7.4 beats (3.4 to 7.7);
       the room for that is N^(4/3), to a fifth, for every N"""
    res = {}; q = .06 if not m else 1e-9
    for D in (5, 4): res[D] = [longest(q, D, tr, p=1.0) for tr in (1.5, 2.0, 3.0)]
    light = longest(.004, 5, 2.0, p=1.0); st = longest(.07, 5, 1.5, p=1.0)           # the record's own case: 3.3
    room = {}
    for D in (5, 4):
        unit = folds(BODY, BODY**(4 / 3), D, price=1.0) / kappa(D); z = []
        for T in res[D]: z.append((unit * price(T, D) / T)**(1 / 3))
        room[D] = z
    lo, hi = min(room[5]), max(room[5]); quick = 2.08; slow = release(6.55, .06, 5, 2.0, p=1.0)
    OUT["w04"] = dict(beats_at_most=res, one_in_250_back=light, record_case=st, room_over_N43=room,
                      energy_times=[(z**(2 / 3)) * BODY**(2 / 9) for z in (lo, hi)], shut_in_at_2_1=release(quick, .06, p=1.0),
                      shut_in_at_6_5=slow, shut_in_at_12=release(12, .06, p=1.0))
    return bool(3 < min(res[5]) < 4 and 7 < max(res[5]) < 8 and .75 < lo < hi < .95 and release(quick, .06, p=1.0) == 0.0)

def widths(T, D=5, ns=24, nb=121, R0=20.0):
    """an even flash of T beats: up to what aim (over the grown hole's) light is caught, for each moment of coming in.
       Rays with aim in a round shape whose weight comes in with the flash"""
    k = D - 3; top = math.sqrt(width2(D)); s = (np.arange(ns) + .5) / ns; b = np.linspace(.2, 1.02, nb) * top
    S, B = np.meshgrid(s, b, indexing="ij"); mu = lambda v: np.clip(v / T, 1e-12, 1)
    r = np.full(S.shape, R0); v = S * T; f = 1 - mu(v) / r**k
    V = B * B / (r * r * (1 + np.sqrt(np.maximum(0, 1 - B * B * f / r**2)))); v = v + B * B / (2 * R0)
    go = np.ones(S.shape, bool); fell = ~go

    def rhs(v, r, V):
        M = mu(v); return V, .5 * ((1 - M / r**k) * V - B * B / (r * r * V)), -.5 * k * M / r**(k + 1) * V * V + B * B / r**3
    for _ in range(1500):
        h = np.where(go, .03 * r, 0); a = rhs(v, r, V); c = rhs(v + h / 2 * a[0], r + h / 2 * a[1], V + h / 2 * a[2])
        v, r, V = v + h * c[0], np.where(go, np.maximum(r + h * c[1], 1e-6), r), V + h * c[2]
        dead = go & (r < .15 * mu(v)**(1 / k)) & (mu(v) > 1e-3); fell |= dead
        go &= ~dead & (r < R0 * 1.05) & ~((v > T + 6) & (r > 3))
        if not go.any(): break
    return np.array([b[np.argmin(np.append(z, False)) - 1] if z[0] else 0.0 for z in fell]) / top


def price(T, D=5):
    """what an even flash in the same order both ways costs in time, against one through the grown hole's full width"""
    with np.errstate(all="ignore"): b = widths(T, D)
    return float(np.mean(np.minimum(b, b[::-1])**.5))**-4


@check
def w17(m=False):
    """ray by ray, in the same order out as in: 2.1 beats each way at room N^(4/3), by light alone (five directions)"""
    unit = folds(BODY, BODY**(4 / 3), 5, price=1.0); T = 2.0
    for _ in range(6): T = .5 * T + .5 * unit * price(T)
    still = float(widths(1e-3)[-1])                                                  # a hole that stands: full width
    OUT["w17"] = dict(beats=T, price=price(T), four={z: price(z, 4) for z in (3.5, 5.0, 7.5)}, standing=still)
    return bool(near(T if not m else 2 * T, 2.08, .03) and near(still, 1, .02))


# ---------------------------------------------------------------- 2. the turn
@check
def w05(m=False):
    """one round layer: its two amounts are its energy and its moment, in any number of directions; its radius squared
       is a parabola in time for every state; so it comes out again, and never under the spread of its moment"""
    E = np.linspace(0, 60, 120001); ok = True; res = {}
    for nm, psi in (("bell", (E**3) * np.exp(-E) * np.exp(1j * 5 * E)),
                    ("two humps", E * (np.exp(-(E - 8)**2) + .6 * np.exp(-(E - 20)**2 / 4)) * np.exp(1j * (9 * E + .05 * E**2))),
                    ("with a delay", (E**2) * np.exp(-.5 * E) * np.exp(1j * (4 * E + 2 * np.sin(E))))):
        psi = psi / math.sqrt(trap(abs(psi)**2, E)); r2 = []
        ts = np.array([-16., -8., 0., 3., 7., 12., 20.])
        for t in ts:
            f = psi * np.exp(-1j * E * t); d = np.gradient(f, E)
            r2.append(trap(abs(d)**2, E))
        c = np.polyfit(ts, r2, 2); t0 = -c[1] / 2 / c[0]; least = c[2] - c[1]**2 / 4 / c[0]
        mean = trap(E * abs(psi)**2, E); dE = math.sqrt(trap(E * E * abs(psi)**2, E) - mean**2)
        ok &= abs(c[0] - (1 if not m else 2)) < 2e-3 and least > 1 / (4 * dE**2) * .999
        ok &= max(abs(np.polyval(c, ts) / np.array(r2) - 1)) < 2e-3
        res[nm] = dict(turns_at=t0, least_radius=math.sqrt(least), floor=1 / (2 * dE))
    # print's own packet (k = 2), its chance kept and none at the middle
    r = np.linspace(0, 400, 40001); kp, lam = 2, 1.0; keep = []
    for t in (-30., 0., 30.):
        amp = math.factorial(kp) * (2 * lam)**(kp + .5) / math.sqrt(2 * PI * math.factorial(2 * kp))
        P = amp * (1j / (lam + 1j * t + 1j * r)**(kp + 1) - 1j / (lam + 1j * t - 1j * r)**(kp + 1))
        keep.append(trap(abs(P)**2, r)); ok &= abs(P[0]) < 1e-15
    ok &= max(abs(np.array(keep) - 1)) < 2e-3
    Eh = hole5(BODY**(4 / 3), ELLS[0])[1]; l5 = (LP**2 * ELLS[0])**(1 / 3)
    OUT["w05"] = dict(states=res, hc_over_E_m=HB * CC / Eh, spread_for_l5_J=HB * CC / (2 * l5), l5_m=l5)
    return bool(ok)


def tort(r, D, rh=1.0):
    """light's own count of distance; its real part runs on through the face, and is 0 at the middle"""
    z = r / rh
    return rh * (z + .5 * np.log(abs((z - 1) / (z + 1)))) if D == 5 else rh * (z + np.log(abs(z - 1)))


@check
def w06(m=False):
    """when, by a clock that stays outside: print's rule gives light's way there and back, 5.3 and 7.4 beats from three
       radii; a small mirror at the middle changes nothing; the sum itself fixes no time (any delay may be put in)"""
    back = {D: 2 * float(tort(3.0, D)) for D in (5, 4)}
    ok = near(back[5], 5.307, 1e-3) and near(back[4], 7.386, 1e-3)
    u = np.linspace(-4, 4, 80001); P = np.exp(-u * u / 2); P /= trap(P, u); lim = {}
    for D in (5, 4):
        row = []
        for mir in (1e-1, 1e-2, 1e-4, 0.0):
            E = 1 + .1 * u; rh = np.sqrt(E) if D == 5 else E         # the energy spread by a tenth
            row.append(trap(P * 2 * (tort(3.0, D, rh) - tort(mir, D, rh)), u))
        lim[D] = row; ok &= abs(row[-2] - row[-1]) < 1e-3
        E = 1 + .1 * u[::10] + 1e-7; rh = np.sqrt(E) if D == 5 else E   # a mirror as wide as the hole: a finite peak
        peak = trap(P[::10] * 2 * (tort(3.0, D, rh) - tort(1.0, D, rh)), u[::10]); ok &= back[D] < peak < 20
        lim[(D, "mirror at r")] = peak
    # the delay is whatever phase is put in: d(phase)/dE
    E = np.linspace(1e-3, 40, 400001); psi = E**3 * np.exp(-.5 * (E - 15)**2); psi = psi / math.sqrt(trap(abs(psi)**2, E))
    for tau in (0.0, 7.0, 90.0):
        late = trap(np.real(np.conj(psi * np.exp(1j * tau * E)) * (-1j) * np.gradient(psi * np.exp(1j * tau * E), E)), E)
        ok &= abs(late - (tau if not m else 0)) < .02 * max(1, tau)
    meet = {5: solve(lambda r: float(tort(r, 5)), 1.0001, 3), 4: solve(lambda r: float(tort(r, 4)), 1.0001, 3)}
    OUT["w06"] = dict(there_and_back_from_3r=back, with_mirror=lim, one_sky_meets_at=meet)
    return bool(ok and near(meet[5], 1.19968, 1e-3) and near(meet[4], 1.27846, 1e-3))


@check
def w07(m=False):
    """every lawful choice turns it: a wall that loses nothing, whatever else the layer carries and whatever is mixed;
       a middle with finitely many places only delays; an endless room, or a place shut off, holds it"""
    rng = np.random.default_rng(11); ok = True; res = {}

    def wall(d):                                                     # a random lossless rule on d marks
        q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))); return q * (np.diag(r) / abs(np.diag(r)))

    def run(lab, places, cells=40, steps=90, shut=False, endless=False):
        inn = np.zeros((cells, lab), complex); out = np.zeros((cells, lab), complex); mid = np.zeros(places, complex)
        v = rng.normal(size=lab) + 1j * rng.normal(size=lab); inn[10] = v / np.linalg.norm(v)
        U = wall(lab + places)
        if shut: U = np.eye(lab + places, dtype=complex); U[:lab, :lab] = 0; U = np.roll(np.eye(lab + places), 1, 0)
        kept = []; gone = 0.0; deep = 0.0
        for _ in range(steps):
            a = np.concatenate((inn[0], mid)); inn[:-1] = inn[1:]; inn[-1] = 0
            gone += float(np.sum(abs(out[-1])**2)); out[1:] = out[:-1]
            if endless: deep += float(np.sum(abs(a[:lab])**2)); b = np.zeros(lab + places, complex)
            else: b = U @ a
            if m: b = b * .9
            out[0] = b[:lab]; mid = b[lab:]
            kept.append(gone + deep + sum(float(np.sum(abs(z)**2)) for z in (inn, out, mid)))
        return dict(out=gone + float(np.sum(abs(out)**2)), middle=float(np.sum(abs(mid)**2)) + deep, kept=kept[-1])
    for nm, a in (("bare wall, 1 mark", (1, 0)), ("bare wall, 12 marks", (12, 0)), ("8 marks, 6 places", (8, 6)),
                  ("2 marks, 12 places", (2, 12, 40, 600))):
        z = run(*a); res[nm] = z; ok &= abs(z["kept"] - 1) < 1e-9 and z["out"] > .995
    z = run(4, 0, endless=True); res["endless room"] = z; ok &= z["out"] < 1e-12 and abs(z["kept"] - 1) < 1e-9
    OUT["w07"] = res
    return bool(ok)


@check
def w08(m=False):
    """a row of layers: no layer that turned by itself gets out through the others (five directions); and its film run
       backward, each with its own colour, is no lawful sum: it turns the sign of an area that a lawful one keeps"""
    ok = True; gap = {}
    for D in (5, 4):
        k = D - 3
        for share in (.5, .9):
            m1, m2 = share, 1.0

            def after(r):                                            # the crossing: f_past f_future = f_in f_out
                fS, fE = 1 - m1 / r**k, 1 - m2 / r**k; return r**k * (1 - fE / fS)
            for r in (m2**(1 / k) * .999, (m1**(1 / k) + m2**(1 / k)) / 2):
                shut = after(r) > r**k; ok &= shut if not m else not shut
            r = m2**(1 / k) * 1.001; ok &= after(r) < r**k and after(r) < m2
            gap[(D, share)] = 2 * float(tort(m2**(1 / k), D, m1**(1 / k)))    # beats the second must be behind
    slips = {}
    for D, p, T in ((5, .75, 4.62), (5, 1.0, 2.08), (5, 1.0, 6.5), (4, 1.0, 5.0), (4, 1.0, 18.0)):
        k = D - 3; who = []
        for s0 in (0.0, .01, .1, .3, .6, .9):                        # let go from the middle behind layer s0, others pass it
            x = lambda s: min(1.0, s)**p; d = 1e-5; v = s0 * T + d; r = .499 * d; away = None
            while away is None:
                h = min(.02 * r, .02 * (v - s0 * T)); fn = lambda v, r: .5 * (1 - (x(v / T) - x(s0)) / r**k)
                a = fn(v, r); r += h * fn(v + h / 2, r + h * a / 2); v += h
                if r < 1e-7 or (fn(v, r) < -5): away = False
                elif r > 2.5: away = True
            who.append(away)
        slips[(D, p, T)] = who
    ok &= not any(any(z) for (D, p, T), z in slips.items() if D == 5)
    # three bells of two layers each; <a|b><b|c><c|a> is kept by every lawful rule and turned by the film run backward
    e = np.linspace(.1, 12, 120); A, B = np.meshgrid(e, e, indexing="ij")
    def bell(e1, v1, e2, v2):
        z = np.exp(-(A - e1)**2 / 2 - (B - e2)**2 / 2 - 1j * (A * v1 + B * v2)); return z / np.linalg.norm(z)
    S = [(5, 0, 6, 1.2), (5.8, .7, 5.5, 1.6), (5.4, -.3, 6.6, .6)]
    tri = lambda Z: np.vdot(Z[0], Z[1]) * np.vdot(Z[1], Z[2]) * np.vdot(Z[2], Z[0])
    t0 = tri([bell(*s) for s in S]); same = tri([bell(a, b + 9, c, d + 9) for a, b, c, d in S])
    back = tri([bell(a, 9 - b, c, 9 - d) for a, b, c, d in S])
    ok &= abs(same - t0) < 1e-9 and abs(back - np.conj(t0)) < 1e-9 and abs(t0.imag) > .05 * abs(t0)
    OUT["w08"] = dict(beats_behind_needed=gap, slips_out=slips, kept_by_law=complex(t0), film_backward=complex(back))
    return bool(ok)

@check
def w09(m=False):
    """a thick even soup of light: in any number of directions it swings as one weight on a spring, on a half line; it
       turns for every rule at the end that keeps its energy above nought; one that doesn't holds a part for ever"""
    ok = True; res = {}
    for D in (4, 5, 6, 8):                                           # a'^2 = a^(4-D) - a^2 in the count of light
        b = (D - 2) / 2; a = .4; eta = math.asin(a**b) / b; h = 1e-4; e = eta
        while a < .8:
            g = lambda a: math.sqrt(max(0.0, a**(4 - D) - a * a)); k1 = g(a); k2 = g(a + h * k1 / 2); a += h * k2; e += h
        ok &= abs(a**b - math.sin(b * e if not m else e * 1.1)) < 1e-6
    # as a wave: a free half line, and a rule at its end psi' = beta psi
    n, L = 700, 140.0; h = L / n; xs = (np.arange(n) + .5) * h
    psi0 = np.exp(-(xs - 30)**2 / (2 * 5.0**2)) * np.exp(-1j * .9 * xs); psi0 /= np.linalg.norm(psi0)
    for nm, beta in (("shut", None), ("free", 0.0), ("pushes", .5), ("holds", -.5)):
        H = np.diag(np.full(n, 2.0)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)
        H[0, 0] = 3.0 if beta is None else 1.0 + 2 * beta * h / (2 + beta * h)
        ev, V = np.linalg.eigh(H / h**2); c = V.T @ psi0
        mean = [float(np.sum(xs * abs(V @ (np.exp(-1j * ev * t) * c))**2)) for t in (0., 17., 40.)]
        res[nm] = dict(mean_width=mean, lowest=float(ev[0])); ok &= mean[1] < mean[0] and mean[2] > mean[1] + 20
        ok &= (ev[0] < -.2) == (nm == "holds")
    own = {D: 2 / D for D in (4, 5)}                                 # even light: width goes as own time^(2/D)
    quiet = {}
    for D in (4, 5):                                                 # how much the edge's loss of push has reached
        reach = own[D] / (1 - 2 / D) / math.sqrt(D - 1); quiet[D] = (1 - reach)**(D - 1)
    OUT["w09"] = dict(rules=res, beats_to_the_middle_by_its_own_clock=own, still_even_at_the_middle=quiet)
    return bool(ok)


# ---------------------------------------------------------------- 3. waves that aren't round
def wave(l, D=5, T=None, far=24.0, umax=60.0, nu=2400, nv=700, wide=1.0, p=.75, kind="light"):
    """a wave comes from outside toward a white face, held or emptying in T beats.  ds2 = -f du2 - 2 du dr + r2 dO.
       Returns e-folds that what waits has gained, the pull added up, and the share of the wave that got there."""
    k = D - 3; mu = lambda u: 1.0 if T is None else max(0.0, 1 - u / T)**p
    v = np.linspace(far - 8, far + 14, nv); dv = v[1] - v[0]; du = umax / nu; c0 = int(np.argmin(abs(v - far)))
    r = np.interp(v / 2, *table(D)); rv = (1 - r**-k) / 2            # r at u = 0, by light's own count
    chi = -(v - far) / wide**2 * np.exp(-((v - far) / wide)**2 / 2); start = trap(chi**2, v)
    K = 0.0; log = []

    def add(y): return np.concatenate(([0.0], np.cumsum((y[1:] + y[:-1]) * dv / 2)))

    def rhs(r, rv, M, chi):
        s = -rv * l * (l + 1) / (2 * r * r)
        if kind != "light": s = s - k * M / (2 * r**(k + 1)) * rv / r
        return -.5 * (1 - M / r**k), -.5 * k * M / r**(k + 1) * rv, s * add(chi)
    for i in range(nu):
        a = rhs(r, rv, mu(i * du), chi); h = du / 2; M = mu((i + .5) * du)
        b = rhs(r + h * a[0], rv + h * a[1], M, chi + h * a[2]); K += du * .5 * k * M / (r + h * a[0])[c0]**(k + 1)
        r, rv, chi = r + du * b[0], rv + du * b[1], chi + du * b[2]
        if (i + 1) % (nu // 20) == 0:
            log.append(((i + 1) * du, K, math.log(trap(chi**2 / rv, v)), trap(chi**2, v) / start, float(r[c0]), mu((i + 1) * du)))
    return log


_T = {}


def table(D):
    if D not in _T:
        z = np.concatenate((np.linspace(-40, math.log(.5), 6000), np.log(np.linspace(.50001, 60, 20000))))
        r = 1 + np.exp(z); s = r + (.5 * (z - np.log(r + 1)) if D == 5 else z); _T[D] = (s, r)
    return _T[D]


@check
def w10(m=False):
    """on a face that stays, what waits gains e for each e-fold of the pull, for every way of swinging; what differs is
       how much of a wave gets there at all"""
    ok = True; res = {}
    for D in (5, 4):
        for l, kind in ((0, "other"), (1, "light"), (2, "light"), (3, "light")):
            L = wave(l, D, umax=44.0 if D == 5 else 60.0, kind=kind); a, b = L[-5], L[-1]
            rate = (b[2] - a[2]) / (b[0] - a[0]) / kappa(D); res[(D, l)] = dict(rate=rate, share=b[3], later=-math.log(b[3]))
            ok &= abs(rate - (1 if not m else 1 + l)) < .02
    OUT["w10"] = res
    return bool(ok and res[(5, 1)]["share"] > res[(5, 2)]["share"] > res[(5, 3)]["share"])

@check
def w11(m=False):
    """on a face that shrinks it gains by the pull where it waits, again for every way of swinging; fast shrinking
       leaves it behind: less is gained than by the rule of one e a present beat"""
    ok = True; res = {}
    for l, kind in ((0, "other"), (1, "light"), (2, "light"), (3, "light")):
        L = wave(l, 5, T=40.0, far=10.0, umax=37.0, nu=3000, kind=kind, p=1.0); a, b = L[11], L[-1]
        rate = (b[2] - a[2]) / ((b[1] - a[1]) if not m else (b[0] - a[0])); res[l] = dict(rate=rate, share=b[3], left=b[5])
        ok &= abs(rate - 1) < .02
    gains = {}
    for T in (2.08, 4.0, 6.55, 40.0):                                # one grain at the face from the start, even leaving
        r, K, n = 1.0, 0.0, 20000
        for i in range(n):
            M = 1 - (i + .5) / n; r += -.5 * (1 - M / r**2) * T / n; K += T / n / r
        gains[T] = (K, 2 * T)                                        # the gain of its share; the rule's own count
    OUT["w11"] = dict(ways=res, e_folds_whole_leaving=gains)
    return bool(ok and all(a < b for a, b in gains.values()))



def hill(l, D, w):
    """share of light of pitch w that gets through the hill, by its own equation run from the face outward"""
    k = D - 3; s0, s1, n = -14.0, 90.0, 5200; h = (s1 - s0) / n
    S, Rr = table(D); ss = s0 + h * np.arange(2 * n + 1) / 2; rr = np.interp(ss, S, Rr)
    V = (1 - rr**-k) * l * (l + 1) / rr**2; y = np.ones_like(w, complex); z = -1j * w * y
    for i in range(n):
        a, b, c = V[2 * i] - w * w, V[2 * i + 1] - w * w, V[2 * i + 2] - w * w
        k1, j1 = z, a * y; k2, j2 = z + h / 2 * j1, b * (y + h / 2 * k1)
        k3, j3 = z + h / 2 * j2, b * (y + h / 2 * k2); k4, j4 = z + h * j3, c * (y + h * k3)
        y, z = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), z + h / 6 * (j1 + 2 * j2 + 2 * j3 + j4)
    x = w * rr[-1]                                                   # split into in and out with the free waves there
    if l == 1: o = np.exp(1j * x) * (1 + 1j / x); od = 1j * np.exp(1j * x) * (1 + 1j / x - 1 / x**2)
    elif l == 2:
        o = np.exp(1j * x) * (1 + 3j / x - 3 / x**2)
        od = np.exp(1j * x) * (1j - 3 / x - 3j / x**2 - 3j / x**2 + 6 / x**3)
    else:
        o = np.exp(1j * x) * (1 + 6j / x - 15 / x**2 - 15j / x**3)
        od = np.exp(1j * x) * (1j - 6 / x - 15j / x**2 + 15 / x**3 - 6j / x**2 + 30 / x**3 + 45j / x**4)
    i_, id_ = np.conj(o), np.conj(od); A = (z / w * o - y * od) / (id_ * o - i_ * od)
    return 1 / abs(A)**2


@check
def w12(m=False):
    """the quiet sky's debt, light alone, way by way: the lowest swing owes most; the face's life told again"""
    ok = True; res = {}
    for D in (5, 4):
        T = kappa(D) / (2 * PI); w = np.linspace(.04, 3.2 if D == 5 else 2.2, 80); tot = []
        for l in (1, 2, 3):
            G = hill(l, D, w); ok &= bool(G.max() < 1.02)
            tot.append(2 * (2 * l + 1) * trap(w * np.minimum(G, 1) / np.expm1(w / T), w) / (2 * PI))
        res[D] = dict(each=tot, all=sum(tot), by_width=glow(D, 2), life_shift=math.log(glow(D, 2) / sum(tot)))
    page = res[4]["all"] / 4 / 3.371e-5                              # print's old number for light, 3.37e-5 / M^2
    OUT["w12"] = dict(debt=res, over_the_known_number=page)
    return bool(ok and near(page if not m else page * 2, 1, .04) and res[5]["each"][0] > 5 * res[5]["each"][1])


def stiff(D): return (D - 2) * (D - 3) / 2                         # READ: hep-th/9408169, eq. 3.9, no charge


def push(theta, D, cut=6000):
    """how hard one stray at theta = 0 pushes on light that leaves at theta, over the same weight spread evenly"""
    if D == 5: return 1.5 * PI * math.sinh(math.sqrt(2) * (PI - theta)) / (math.sinh(math.sqrt(2) * PI) * math.sin(theta))
    c = math.cos(theta); p0, p1, s, eps = 1.0, c, 1 + c, 3e-3        # the bumps added up, damped a little
    for L in range(2, cut):
        p0, p1 = p1, ((2 * L - 1) * c * p1 - (L - 1) * p0) / L; s += (2 * L + 1) * p1 / (L * (L + 1) + 1) * math.exp(-eps * L)
    return s


@check
def w13(m=False):
    """a stray's shape: each bump pushes less than the even part; a lump shuts its own patch sooner, the far side later"""
    ok = True
    for D in (4, 5, 6): ok &= abs(stiff(D) - (D - 2) * kappa(D)) < 1e-12        # the same number by the pull
    less = {D: [stiff(D) / (L * (L + D - 3) + stiff(D)) for L in range(5)] for D in (4, 5)}
    if m: less[5] = [1 / z for z in less[5]]
    ok &= all(a > b for D in less for a, b in zip(less[D], less[D][1:]))
    for th in (.6, 1.3, 2.5):                                        # five directions: the bumps against the closed form
        s = sum((L + 1) * math.sin((L + 1) * th) / math.sin(th) * 3 / (L * (L + 2) + 3) * math.exp(-L * 2e-3) for L in range(8000))
        ok &= near(s, push(th, 5), 2e-2)
    ok &= near(push(PI, 4), PI / math.cosh(PI * math.sqrt(3) / 2), 1e-2)        # four: at the far side
    far = {4: -math.log(push(PI, 4)), 5: -math.log(push(PI - 1e-4, 5))}
    patch = {t: (1.5 * PI * math.exp(-t))**2 / 4 for t in (20, 10, 5, 3)}        # share of a sheet's sky lost t beats before
    OUT["w13"] = dict(pushes=less, far_side_later_e_folds=far, share_lost_beats_before=patch,
                      own_patch_sooner=math.log(1.5 * PI / (2.9e-23 / 1.2e-14)), two_lobes=1 + 2 * less[4][2])
    return bool(ok)

@check
def w14(m=False):
    """a turning face: the pull is less, the same all over, so it lasts longer by a beat's count; the leaving hardly
       changes; chance's own turn is nothing"""
    res = {}; ok = True; Nh = BODY**(4 / 3)
    for a in (0, .3, .6, .9, .99):
        q = math.sqrt(1 - a * a); k5 = q; k4 = q / (1 + q)           # five directions, one turn along our sheet; four
        if m: k5 = 2 - q
        res[a] = dict(pull=(k5, 2 * k4), room=(q, (1 + q) / 2), beats=(life(Nh * q) / k5, life(Nh * (1 + q) / 2, 4) / k4))
        ok &= res[a]["beats"][0] >= res[0]["beats"][0] and res[a]["beats"][1] >= res[0]["beats"][1]
    spin = 5.4 / math.sqrt(3.602 * BODY * LN2)
    OUT["w14"] = dict(turning=res, chance=spin)
    return bool(ok and spin < 1e-12)


@check
def w15(m=False):
    """what it costs to stay black before the turn: print's times from a few beats to room-many, and the glow lost"""
    Nh = BODY**(4 / 3); M = math.sqrt(Nh * LN2 / (4 * PI)); res = {}
    g = .5 * (1.353e-4 * 2 / 2) * 1                                  # light's glow in four directions, E r a beat
    E = Nh * LN2 / (2 * PI)
    rate = (1.35e-4 + 2 * 1.9e-5 + 3 * 3.3e-4) / E                   # light, gravity, three neutrinos (known numbers)
    for nm, beats in (("one layer", 7.4), ("the knock at the face", math.log(Nh)), ("a cloud, M^2", 4 * PI / 3 * M),
                      ("a cloud, M^3 (number put at 1)", M * M / 2)):
        res[nm] = dict(beats=beats, glows_off=beats * rate)
    if m: res["a cloud, M^3 (number put at 1)"]["glows_off"] *= 1e5
    OUT["w15"] = res
    return bool(near(res["a cloud, M^2"]["beats"], 8.4e18, .03) and all(z["glows_off"] < 1e-2 for z in res.values()))


@check
def w16(m=False):
    """the bill at room N^(4/3), both ends of l; how near n's own matter may be"""
    res = {}; ok = True; Nh = BODY**(4 / 3)
    for l in ELLS:
        r, E = hole5(Nh, l); r0, E0 = hole5(BODY, l)
        res["l=%.3g" % l] = dict(radius=r, energy=E, times=E / E0, beat=r / CC, kg=E / CC**2, over_l=r / l,
                                 densest_sky=.05 * E / CC**2 / (4 * PI / 3 * (3 * r)**3))
        ok &= r < 1e-4 * l and near(E / E0, 2.045e6 if not m else 1, .01)
    r, E = hole4(Nh); res["no bulk"] = dict(radius=r, energy=E)
    OUT["w16"] = res
    return bool(ok)

# ---------------------------------------------------------------- running it
def fmt(v):
    if isinstance(v, dict): return "{" + ", ".join("%s: %s" % (k, fmt(x)) for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    return "%.4g" % v if isinstance(v, (float, np.floating)) else str(v)


def selftest():
    bad = 0
    for f in CHECKS:
        t = time.time(); ok = f(); bad += not ok
        print("%s %s  (%.1f s) %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t, " ".join(f.__doc__.split())))
        print("      " + fmt(OUT.get(f.__name__, "")))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


def mutants():
    bad = 0
    for f in CHECKS:
        ok = f(True); bad += ok; print("%s broken copy %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
    print("%d of %d caught" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [("turns", "(hout : ∀ k a, f (false, k, a) = (false, k + 1, a)) (a : A) :\n    ∃ b, f (true, 0, a) = (false, 0, b)",
          "(hout : ∀ k a, f (false, k, a) = (false, k + 1, a)) (a : A) :\n    ∃ b, f (true, 0, a) = (false, 1, b)"),
         ("turns without 'nothing lost'", "    (inj : ∀ x y, f x = f y → x = y)\n    (hin", "    (inj : ∀ x : Bool × Nat × A, x = x)\n    (hin"),
         ("room", "∀ z, f z < z", "∀ z, z < f z"),
         ("never twice", "(h : it f (n + k) x = it f n x) : it f k x = x", "(h : it f (n + k) x = it f n x) : it f n x = x"),
         ("first can't pass", "(hs : y - w < 0) : (y + e) * (y - w) < 0", "(hs : y - w < 0) : 0 < (y + e) * (y - w)"),
         ("film", "area p (-q) p' (-q') = -(area p q p' q')", "area p (-q) p' (-q') = area p q p' q'"),
         ("every N", "(a ^ 3) ^ 4 = (a ^ 4) ^ 3", "(a ^ 4) ^ 4 = (a ^ 5) ^ 3"),
         ("no n helps", "∀ n, ¬ tout ≤ life n", "∀ n, tout ≤ life n")]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "WayOut1000.lean"), encoding="utf-8").read(); bad = 0
    run = lambda s: subprocess.run([exe, "--stdin"], input=s, capture_output=True, text=True, timeout=50)
    z = run(src); good = z.returncode == 0 and "error" not in z.stdout and "sorry" not in src; bad += not good
    print("WayOut1000.lean: %d theorems, %s" % (src.count("\ntheorem "), "pass" if good else "FAIL " + z.stdout[:400]))
    for nm, old, new in FALSE:
        ok = src.count(old) == 1 and run(src.replace(old, new)).returncode != 0; bad += not ok
        print("  false copy, %s: %s" % (nm, "refused" if ok else "NOT REFUSED"))
    return bad


def words():
    print("the changes of words have been carried (WORDS-1000.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    page = os.path.join(HERE, "WAYOUT-1000.md"); t = open(page, encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]
    if len(nt) > 100: bad.append("lines %d" % len(nt))
    bad += ["line %d: %d" % (i, len(x)) for i, x in enumerate(L, 1) if len(x) > 121 and not x.startswith("|")]
    if "No second reader yet." not in "".join(L[1:4]): bad.append("no second reader line")
    heads = ("**The answer.**", "What goes against it, strongest first", "What it does for the rows", "Words to change",
             "**For M, in plain words.**")
    at = [t.find(h) for h in heads]
    if min(at) < 0 or at != sorted(at): bad.append("order %s" % at)
    last = t[at[-1]:].replace("**For M, in plain words.**", ""); nw = len(last.split())
    if nw > 130: bad.append("plain words %d" % nw)
    if "?" in last: bad.append("a question for M")
    if "\u2014" in t or "\u2013" in t: bad.append("long dash")
    for w in ("at rest", "motionless", "the dial", "Cauchy", "brought near"):
        if w in t: bad.append("word: " + w)
    flat = lambda s: re.sub(r"\s+", " ", s); n = 0; part = t[at[3]:at[4]]
    for row in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", part, re.M):
        body = flat(open(os.path.join(P68, row[0]), encoding="utf-8").read())
        for old in re.findall(r"«([^«»]*)» →", row[1]):
            n += 1; c = body.count(flat(old.replace("¦", "|")))
            if c != 1: bad.append("%s: old text stands %d times: %s" % (row[0], c, old[:50]))
    if part.count("«") != part.count("»"): bad.append("marks")
    print("lines %d (%d with tables), longest %d, plain words %d, old texts %d" % (len(nt), len(L), max(map(len, nt)), nw, n))
    print("WORDS OK" if not bad else "WORDS: " + "; ".join(bad)); return len(bad)


def tsv():
    for f in CHECKS: f()
    o = OUT; g = lambda x: "%.3g" % x; two = lambda z: "%.3g; %.3g" % tuple(z)
    s, big = o["w03"]["l=6.67e-10"], o["w03"]["l=1.06e-05"]; w2, w4, w13 = o["w02"], o["w04"], o["w13"]
    sm, lg = o["w16"]["l=6.67e-10"], o["w16"]["l=1.06e-05"]; d5, d4 = o["w12"]["debt"][5], o["w12"]["debt"][4]
    rows = [("id", "claim", "value", "how sure", "stands on", "check")]
    def add(*z): rows.append(z)
    add("T1", "N bits by free light of g kinds, in or out of a room of M bits: e-folds of the face it takes, lead^-1 ln2 N^4/(g M^3) at the least", "lead 8/45, in four and in five directions", "exact on the law of free light", "law of heat's light; the width of a round hole", "w01")
    add("T2", "the white face's life in a quiet sky, e-folds", "ln(124.8 M/g) in five directions; ln(394.3 M/g) in four", "known law, round waves; never seen", "L013", "w02")
    add("T3", "bits that get out of a room of M bits before the face ends, at the most", "(0.2565 g L)^(1/4) M^(3/4)", "exact on T1 and T2", "L013", "w02")
    add("T4", "a body's README from a hole of its own size: part that gets out, light; all kinds", two(w2["gets_out_at_own_size"].values()), "computed", "T3", "w02")
    add("T5", "READMEs that an own-size hole lets out whole, up to bits (by the face as it is then; on any reading)", two((w2["own_size_passes_up_to_bits"][PRICE[5]], w2["own_size_passes_up_to_bits"][1.0])), "computed", "T3", "w02")
    add("T6", "least room over N^(4/3), no hole with less does it: five; four directions, as light", two((w2["least_room_over_N43"]["floor"][5], w2["least_room_over_N43"]["floor"][4])), "exact on T1, T2", "T3", "w02")
    add("T7", "the same, same order out as in, each layer by the face as it is then", two((w2["least_room_over_N43"]["slowest_lawful"][5], w2["least_room_over_N43"]["slowest_lawful"][4])), "computed", "same pace", "w02")
    add("T8", "the slowest lawful way at room N^(4/3), five directions: beats each way; e-folds used; face's life", "%.3g; %.3g; %.3g" % w2["slowest_lawful_beats_folds_life"][5], "computed", "same pace", "w02")
    add("T9", "ray by ray at room N^(4/3), even flow, as light: beats each way", g(o["w17"]["beats"]), "computed; the shape of a radial flash", "same pace", "w17")
    add("T10", "beats the leaving may take if 6 in 100 turn back at 1.5, 2, 3 radii; five directions", ", ".join(map(g, w4["beats_at_most"][5])), "computed, round layers", "Einstein's law for light that crosses light", "w04")
    add("T11", "the same, four directions", ", ".join(map(g, w4["beats_at_most"][4])), "computed, round layers", "the same", "w04")
    add("T12", "room over N^(4/3) for that, five; four directions", "%s; %s" % (", ".join(map(g, w4["room_over_N43"][5])), ", ".join(map(g, w4["room_over_N43"][4]))), "computed", "T9, T10", "w04")
    add("T13", "energy for it over the README's own E, a body", two(w4["energy_times"]), "computed", "T12", "w04")
    add("T14", "the bill at room N^(4/3): radius m", two((sm["radius"], lg["radius"])), "computed", "hole smaller than l", "w16")
    add("T15", "the same: energy J", two((sm["energy"], lg["energy"])), "computed", "the same", "w16")
    add("N1", "narrow here and at n, one arrangement: room at n over room here", "1, whatever n's gravity and l", "exact", "Einstein's law in the bulk", "w03")
    add("N2", "narrow, another strength there, same energy", "(G5 at n / G5)^(1/2)", "exact", "the same", "w03")
    add("N3", "wide here and at n, same energy (H2tx done again)", "G'/G", "exact", "Einstein's law", "w03")
    add("N4", "narrow here, wide at n, same energy", "(9 pi/8) r/l_n = 3.53 r/l_n; from r over 0.283 l_n on", "exact at both ends; between them not worked", "the same", "w03")
    add("N5", "n's gravity over ours from which an own-size hole would have room N^(4/3) at n, for every N", two((s["line"], big["line"])), "exact on N4; 0.545 l/l5", "one arrangement", "w03")
    add("N6", "the strongest universe there can be, over ours (845)", "%s; %s" % (two(s["top"]), two(big["top"])), "record; shape of 638, a picture", "L178, dropped", "w03")
    add("N7", "N5 over N6, as light in lawful order (times 1.095 to 1.25)", two((s["over"][0] * 1.095, s["over"][1] * 1.25)), "computed on a picture", "N5, N6", "w03")
    add("N8", "one constant for the bulk: the most narrow-hole strength any walls give, over ours", "1 (three alike, no bend inward)", "exact in 638's shape", "L178, dropped", "w03")
    add("N9", "longest an own-size hole's way out is open at any n, s; its shortest write 2e-7; 2e-4 s", two((s["longest_way_out_s"], big["longest_way_out_s"])), "computed", "same pace; N6", "w03")
    add("N10", "the densest sky at n that a roomy hole bears, kg/m3", two((sm["densest_sky"], lg["densest_sky"])), "estimate", "5 in 100 of its weight within 3 radii", "w16")
    add("Q1", "a round layer's two amounts are its energy and its moment on the far clock, in any number of directions", "area dE dv, no more", "exact", "Einstein's law outside; energy moves the clock", "w05")
    add("Q2", "its mean distance squared from the middle", "(t - t0)^2 + spread^2, spread >= hbar c / 2 dE", "exact", "chance kept; distance as in print's rule", "w05, Lean never_under_the_spread")
    add("Q3", "nothing lost and nowhere else to be: every lawful choice turns it, whatever it carries", "all of it", "exact", "two premises", "w07, Lean turns")
    add("Q4", "a middle with finitely many places only delays; an endless room or a shut-off place holds", "-", "exact (a proof by hand with Lean never_same_twice); computed", "the same", "w07")
    add("Q5", "there and back from three radii by print's rule, beats; five; four", two((o["w06"]["there_and_back_from_3r"][5], o["w06"]["there_and_back_from_3r"][4])), "computed; the rule is a choice (READ gr-qc/0507017, p. 37)", "r* nought at the middle", "w06")
    add("Q6", "print's other waits, beats: a cloud M^2; a cloud M^3", two((o["w15"]["a cloud, M^2"]["beats"], o["w15"]["a cloud, M^3 (number put at 1)"]["beats"])), "READ 2109.08667 p. 4; 1904.13220 p. 12; estimate", "four directions", "w15")
    add("Q7", "what glows off while it waits so long, part", two((o["w15"]["a cloud, M^2"]["glows_off"], o["w15"]["a cloud, M^3 (number put at 1)"]["glows_off"])), "estimate", "light, neutrinos, gravity", "w15")
    add("Q8", "a layer that turns by itself and meets a later one within their common face", "doesn't get out", "exact (round)", "Einstein's law for light that crosses light", "w08, Lean first_cant_pass")
    add("Q9", "the row's film run backward, each layer its own colour, as a rule for all flashes", "no lawful sum", "exact", "chance and overlaps kept", "w08, Lean film_isnt_lawful")
    add("Q10", "an even soup of light in D directions: width^((D-2)/2) swings as a weight on a spring, on a half line", "turns for every rule that keeps energy above nought", "exact; runs", "even and round", "w09")
    add("Q11", "part of an even ball still even when it gets to the middle, five; four", two((o["w09"]["still_even_at_the_middle"][5], o["w09"]["still_even_at_the_middle"][4])), "computed", "its edge loses push at the speed of sound", "w09")
    add("W1", "what waits at a face gains, in e-folds of the pull there, for l = 0, 1, 2, 3", "1, 1, 1, 1", "exact near the face; runs, standing and shrinking", "one light cone", "w10, w11")
    for D, d in ((5, d5), (4, d4)):
        add("W2." + str(D), "quiet sky's debt as light, l = 1, 2, 3, part of it; %d directions" % D, ", ".join(g(z / d["all"]) for z in d["each"]), "computed (print's number for light met to 1 in 400)", "L013", "w12")
    add("W3", "how hard the bumps of a stray push, over its even part, L = 1, 2, 3; five; four directions", "1/2, 3/11, 1/6; 1/3, 1/7, 1/13", "exact on READ hep-th/9408169, eq. 3.9, p. 9", "a face that stays", "w13")
    add("W4", "far side from a single stray shut later by, e-folds; five; four", two((w13["far_side_later_e_folds"][5], w13["far_side_later_e_folds"][4])), "computed", "the same", "w13")
    add("W5", "one grain shuts a patch of its own width sooner by, beats", g(w13["own_patch_sooner"]), "estimate", "the same", "w13")
    add("W6", "a grain at the face from the start: its gain over an even leaving of 2.08, 6.55 beats, e-folds", two((o["w11"]["e_folds_whole_leaving"][2.08][0], o["w11"]["e_folds_whole_leaving"][6.55][0])), "computed", "record's law", "w11")
    for a in (.6, .9): add("W7." + str(a), "a turning face, a = %s of the most: beats it lasts, five; four directions" % a, two(o["w14"]["turning"][a]["beats"]), "computed", "the pull is one all over a turning face", "w14")
    for r, st in (("RL", "computed and theorized"), ("FACE2s", "computed and theorized"), ("FACE2", "computed and theorized"), ("E1xs", "first sentence stands; the rest as RL"), ("E1x", "first sentence stands; the rest as RL"),
                  ("M1P2xs", "stands on named premises; its last words as RL"), ("M1P2x", "stands on named premises; its last words as RL"), ("O1a", "first sentence stands; the rest as RL")):
        add("ROW " + r, "see WAYOUT-1000.md, What it does for the rows", "L186 no longer used", st, "named there", "-")
    with open(os.devnull if "WAYOUT-1000.tsv" in os.listdir(os.path.join(HERE, "..")) else os.path.join(HERE, "WAYOUT-1000.tsv"), "w", encoding="utf-8") as h:  # the seated table was amended by the second reader
        for z in rows:
            assert len(z) == 6 and not any("\t" in str(c) for c in z); h.write("\t".join(map(str, z)) + "\n")
    print("%d rows" % (len(rows) - 1)); return 0


if __name__ == "__main__":
    t0 = time.time(); rc = 0
    todo = {"--selftest": selftest, "--mutants": mutants, "--lean": lean, "--words": words, "--tsv": tsv}
    for a in sys.argv[1:] or ["--selftest"]:
        if a not in todo: sys.exit(__doc__)
        rc += todo[a]()
    print("%.1f s" % (time.time() - t0)); sys.exit(bool(rc))
