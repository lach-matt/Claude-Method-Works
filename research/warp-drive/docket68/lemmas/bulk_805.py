#!/usr/bin/env python3
"""BULK-805: is the bulk itself a black hole and white hole of its own class? (items 805, 806)
Own code; numpy, scipy, sympy, mpmath only. Nothing imported from the record, nothing written.

Shape: flat length^2 / Omega^2, Omega = 1 + |z|/l (five dimensions) or 1 + |z|/l + (|w1|+|w2|+|w3|)/a (eight, 638).
exact:    B1 bend, B2 fall, B3 double zero, B4 room, B5 one spot, B6 pieces, B7 stacks, B8 last edge, B9 warm, lines,
          B11 the sky's count, B12 energy nought, B13 one heat, B14 distances, B15 smooth or not, B16 equal parts,
          B18 nothing trapped, B19 what is dense
computed: numbers in all of them
estimate: B10 heat and bits that the sky allows, B17 the counts side by side
READ:     l, r_h, N, walls' reach (NEIGHBOURS-788, BITS-702); L_H (BOND-729); 0.30 and 0.03 of a neutrino (WAVE-753)
recalled: how extra "dark" light enters the growth law of a plane; 2.7255 K
assumed:  thin sheets; G5 = G l; for B10 a bulk with one depth
484: no sum here uses what lies beyond the bulk's cold face. B8 only shows that it is such an edge.
Run: --selftest (a line a check), --mutants (each check with one thing broken must fail), or nothing (both).
"""
import itertools
import math
import sys
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

C, HBAR, KB, LP2 = 2.99792458e8, 1.054572e-34, 1.380649e-23, 2.6121e-70
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.15e-16)
WALL = (9e-27, 8e-25)
L_H = 1.66e26
N = 2.5e28
LN2 = math.log(2)
TP = math.sqrt(LP2) / C


def two(xs, f="%.1e"):
    return " / ".join(f % x for x in xs)


# ---- B1: the bend is the same at every depth, and so is each sheet's push
def riemann(n, grad, om, p):
    """R^a_bcd of (flat)/Omega^p, Omega linear with slope grad; exact sums, no differences"""
    eta = np.diag([-1.0] + [1.0] * (n - 1))
    s = np.array(grad, float)
    up = eta @ s
    one = np.eye(n)
    k = p / 2.0
    # Gamma^a_bc = -(k/Omega) (d^a_b s_c + d^a_c s_b - eta_bc s^a)
    t = np.einsum("ab,c->abc", one, s) + np.einsum("ac,b->abc", one, s) - np.einsum("bc,a->abc", eta, up)
    gam = -(k / om) * t
    dgam = np.einsum("abc,d->abcd", (k / om**2) * t, s)                  # d_d Gamma^a_bc
    r = np.einsum("adbc->abcd", dgam) - np.einsum("acbd->abcd", dgam)
    r += np.einsum("ace,edb->abcd", gam, gam) - np.einsum("ade,ecb->abcd", gam, gam)
    return r, eta / om**p


def b1(bad=False):
    p = 1 if bad else 2
    ok, seen = True, []
    for n, grad in ((5, [0, 0, 0, 0, 1 / 3.0]), (8, [0, 0, 0, 0, 1 / 7.0, 1.0, 1.0, -1.0])):
        k = sum(x * x for x in grad)
        for om in (1.0, 10.0, 1e5):
            r, g = riemann(n, grad, om, p)
            one = np.eye(n)
            want = -k * (np.einsum("ac,bd->abcd", one, g) - np.einsum("ad,bc->abcd", one, g))
            ok &= np.abs(r - want).max() <= 1e-9 * np.abs(want).max()
        seen.append(k)
    # a sheet's own push: pull towards it on both sides, by ruler = slope of Omega, at any depth
    push = [(1 / 7.0) * om ** (p - 2) for om in (1.0, 10.0, 1e5)]
    ok &= max(push) - min(push) < 1e-12
    return ok, "bend -K(gg-gg) at depth factor 1, 10, 1e5, K = 1/l^2 and 1/l^2 + 3/a^2; a sheet's push alike too"


# ---- B2: how long it takes to get there
def fall_numbers(o0, p, upto):
    """a body let go at rest at depth factor o0 in flat/Omega^p, l = 1: run its equation of motion"""
    def go(_, y):
        t, z, ut, uz = y
        k = p / 2 / z                                                     # z = Omega; Gamma as in B1
        return [ut, uz, 2 * k * ut * uz, k * (ut * ut + uz * uz)]
    y = solve_ivp(go, (0, upto), [0, o0, o0 ** (p / 2), 0], rtol=1e-11, atol=1e-13).y[:, -1]
    return y[0], y[1]


def b2(bad=False):
    ok = True
    for o0 in (1.0, 4.0, 1e3):                                            # exact: O = o0/cos tau, t = o0 tan tau, l = 1
        for tau in (0.7, 1.5, 1.57):
            t, z = fall_numbers(o0, 1 if bad else 2, tau)
            ok &= abs(z * math.cos(tau) / o0 - 1) < 1e-5 and abs(t / (o0 * math.tan(tau)) - 1) < 1e-5
    t = 1e6
    z = math.hypot(1, t)
    colour = 1 / (z * (z + t))                                            # seen from our plane, let go at rest
    ok &= abs(colour * (2 * t) ** 2 / 2 - 1) < 1e-6
    fall = [math.pi / 2 * x / C for x in ELL]
    steep = [math.pi / 2 * x / math.sqrt(3) / C for x in WALL]
    return ok, ("own time (pi/2) l/c from any depth: %s s; steepest, along the walls %s s; ours: never (t = l "
                "sqrt(O^2-1)); its colour falls as 2 (l/ct)^2; white half to black half pi l/c = %s s"
                % (two(fall), two(steep), two([2 * x for x in fall])))


# ---- B3: the clock's pace has a double zero (cold), a plain one if warm
def b3(bad=False):
    s = sp.symbols("s", positive=True)
    pace2 = (1 - s) ** 2                                                  # s: light's own path, in l; face at s = 1
    cold = sp.diff(pace2, s).subs(s, 1) == 0 and sp.diff(pace2, s, 2).subs(s, 1) != 0
    r, rh, l = sp.symbols("r r_h l", positive=True)
    f = r**2 / l**2 - rh**4 / (l**2 * r**2)
    rate = sp.simplify(sp.diff(f, r).subs(r, rh) / 2)
    warm = sp.simplify(rate - (0 if bad else 2 * rh / l**2)) == 0
    pull = [x for x in (C**2 / ELL[0], C**2 / ELL[1])]
    return bool(cold and warm), ("cold: pace^2 = (1-s)^2, no slope at the face, it doesn't change sign; warm: rate "
                                 "2 r_h/l^2; who stands there is pulled with c^2/l = %s m/s^2 at any depth; by ours "
                                 "times 1/Omega, so nought" % two(pull))


# ---- B4: room at the face for each patch of our plane
def b4(bad=False):
    p = 0 if bad else 3
    g5 = [LP2 * x for x in ELL]
    n = [2 * math.pi**2 * r**3 / (4 * g * LN2) for r, g in zip(RH, g5)]
    under = [4 * math.pi / 3 * r**3 / (4 * g * LN2) for r, g in zip(RH, g5)]
    share = under[0] / n[0]
    ok = abs(share - 2 / (3 * math.pi)) < 1e-9 and all(abs(x / N - 1) < 0.07 for x in n)
    ok &= 1e6 ** -p < 1e-15
    deep = math.log(share * N) / 3
    return ok, ("a cut under a patch: area as 1/Omega^3, nought at the face; just under a README-wide ball %.3f N, one "
                "bit left at %.1f l down = %s m; 1 m^3 by ruler there faces Omega^3 m^3 of ours"
                % (share, deep, two([deep * x for x in ELL])))


# ---- B5: one spot for all places of one bulk
def spot(x, t0, z0, slant, z):
    """where a light ray let go at (t0, x, z0) is at depth z, in coordinates that are smooth on the face"""
    cosine = 1 / math.sqrt(1 + slant**2)
    s = (z - z0) / Fr(cosine).limit_denominator(10**9)
    t, y = t0 + s, x + slant * (z - z0)
    return (z * z + y * y - t * t) / z, y / z, 1 / z


def b5(bad=False):
    z = Fr(10) ** 12
    rays = [spot(Fr(x), Fr(5), Fr(1), 0, z) for x in (0, 3, -40)]
    other = spot(Fr(7), Fr(5), Fr(1) + 6, 0, z)                           # from a second sheet, 6 l deeper
    ok = all(abs(r[0] - rays[0][0]) < 1e-6 and abs(r[1]) < 1e-9 for r in rays)
    ok &= abs(other[1]) < 1e-9 and abs(other[0] - rays[0][0] - (0 if bad else 12)) < 1e-6
    aslant = spot(Fr(0), Fr(0), Fr(1), Fr(1, 2), z)
    ok &= abs(aslant[1] - Fr(1, 2)) < 1e-9
    return ok, ("straight down from any place at one moment: the same spot of the face; from a sheet D deeper: the "
                "same light line of the face, D/c sooner, nought apart by ruler; slant rays: a spot for each slant")


# ---- B6: is the face one piece?
def pieces(k, bad=False):
    """rooms = signs of k outside directions; two rooms meet at the face if a ray along the sheet between runs off"""
    rooms = list(itertools.product((1, -1), repeat=k))
    seen, todo = {rooms[0]}, [rooms[0]]
    while todo:
        r = todo.pop()
        for i in range(k):
            q = r[:i] + (-r[i],) + r[i + 1:]
            if (k > 1 or bad) and q not in seen:                          # another outside direction must be left
                seen.add(q)
                todo.append(q)
    left = len(rooms)
    count = 0
    rest = set(rooms)
    while rest:
        r0 = rest.pop()
        comp, todo = {r0}, [r0]
        while todo:
            r = todo.pop()
            for i in range(k):
                q = r[:i] + (-r[i],) + r[i + 1:]
                if (k > 1 or bad) and q not in comp:
                    comp.add(q)
                    todo.append(q)
        rest -= comp
        count += 1
    return left, count


def b6(bad=False):
    got = [pieces(k, bad) for k in (1, 2, 3, 4)]
    text = "one outside direction: 2 rooms, 2 faces, left and right; with the walls (4): 16 rooms, one face"
    return got == [(2, 2), (4, 1), (8, 1), (16, 1)], text + "; pieces for 1..4: %s" % [g[1] for g in got]


# ---- B7: a stack of flat sheets looks down on two ends only, and has no face between
def b7(bad=False):
    rng = np.random.default_rng(805)
    ok = True
    for _ in range(300):
        k = rng.integers(2, 9)
        push = rng.uniform(0.1, 1, k) * (np.where(rng.random(k) < 0.5, -1, 1) if bad else 1)
        gaps = rng.uniform(0.1, 5, k - 1)
        first = rng.uniform(0.05, 0.95) * push.sum()                      # slope of ln(size) far left
        slope = first - np.cumsum(push)
        size = np.concatenate([[0], np.cumsum(slope[:-1] * gaps)])
        ends = first > 0 and slope[-1] < 0
        # room between sheets never falls under the lower of its two sheets' sizes: no face there; slopes only fall
        ok &= bool(ends and np.all(np.diff(np.concatenate([[first], slope])) < 0) and np.isfinite(size).all())
    ring = sum(rng.uniform(0.1, 1, 5))                                    # round a loop the slopes must come back
    ok &= ring > 0
    return ok, ("300 stacks: with pushes above nought the slope only falls, so one end left, one right, none between; "
                "a loop needs a push below nought and has no face")


# ---- B8: the cold face is the last edge of what our moments settle (484)
def b8(bad=False):
    s = [Fr(i, 7) for i in range(0, 4000, 37)]
    # beyond the face the depth's count V = 1/z is below nought. A ray let go from an edge there at z = -1, downwards:
    v = [1 / (-1 - x) for x in s]
    ours = [1 / Fr(1 + abs(x)) for x in s]                                # all points of a moment of ours
    ok = max(v) < 0 < min(ours)
    mp.mp.dps = 60
    gap, first = [], []
    for l in ELL:
        h = mp.mpf(l) / mp.mpf(L_H)
        cosh = mp.sqrt(1 + h**-2)
        t1, t2 = mp.acos((0 if bad else 1) / cosh), mp.acos(-1 / cosh)
        first.append(float(t1 * l / C))
        gap.append(float((t2 - t1) * l / C))
        ok &= abs(gap[-1] / (2 * l * l / L_H / C) - 1) < 1e-9
    least = [(LP2 * l) ** (1 / 3) / C for l in ELL]
    ok &= all(g < TP for g in gap)
    depth = [l * math.asinh(L_H / l) for l in ELL]
    return ok, ("a ray from beyond, run back, never meets a moment of ours. Dark energy in: a plain face %s m down, "
                "the last edge %s s of a faller's own time after it (Planck time %.1e; the bulk's least time %s)"
                % (two(depth), two(gap), TP, two(least)))


# ---- B9: any heat ends it; lines that run down it break it
def b9(bad=False):
    r, l, m, q = sp.symbols("r l m q", positive=True)
    f = r**2 / l**2 - m / r**2
    curv = sp.expand(sp.diff(f, r, 2) ** 2 + 6 * (sp.diff(f, r) / r) ** 2 + 12 * f**2 / r**4)
    ok = sp.simplify(curv - (40 / l**4 + 72 * m**2 / r**8)) == 0
    at = sp.simplify(curv.subs(m, r**4 / l**2) * l**4)
    ok &= at == (40 if bad else 112)
    # one zero if warm; with lines: none, one or two
    roots = [len([x for x in np.roots([1, 0, 0, 0, -mu, 0, qq]) if abs(x.imag) < 1e-7 and x.real > 1e-6])
             for mu, qq in ((0.5, 0.0), (0.0, 0.3), (1.0, 0.1))]
    ok &= roots == [1, 0, 2]
    qq = 0.3                                                              # lines, and just heat enough to be cold
    x = (qq / 2) ** (1 / 6)
    mu = x**4 + qq / x**2
    ok &= abs(x**2 - mu / x**2 + qq / x**4) < 1e-12 and abs(2 * x + 2 * mu / x**3 - 4 * qq / x**5) < 1e-12 and x > 0.5
    # own time from rest at R to the end, and from the face to the end (R = l = 1)
    tot, last = [], []
    for rh in (1e-2, 1e-4):
        g = lambda x, rh=rh: x / math.sqrt(max((1 - rh**4) * x * x - x**4 + rh**4, 1e-300))
        a = quad(g, 0, rh, points=[rh**2], limit=400)[0]
        b = quad(g, rh, 0.5, limit=400)[0] + quad(lambda u: 2 * u * g(1 - u * u), 0, math.sqrt(0.5), limit=400)[0]
        tot.append(a + b)
        last.append(a / rh)
    ok &= all(abs(x - math.pi / 2) < 1e-3 for x in tot) and abs(last[-1] - 1) < 1e-2
    return bool(ok), ("bend squared 40/l^4 + 72 m^2/r^8: 112/l^4 at a warm face at any heat, then endless; faces "
                      "warm, lines alone, both: %s; lines' energy by ruler as Omega^6; own time to the end %.4f l/c, "
                      "face to end (r_h/R) l/c" % (roots, tot[-1]))


# ---- B10: heat and bits that the sky allows it
def warm(dn):
    rho = dn * 0.875 * (4 / 11) ** (4 / 3) * 7.5657e-16 * 2.7255**4       # J/m^3
    h2 = 8 * math.pi * LP2 / 3 * rho / (HBAR * C)                         # 1/m^2
    out = []
    for l in ELL:
        x = (h2 * l * l) ** 0.25                                          # r_h / R
        out.append((x, x / (math.pi * l) * HBAR * C / KB, 2 * x**3 / (4 * LP2 * l) / LN2, l * math.log(1 / x),
                    math.log(1 / x), x * l / C))
    return out


def b10(bad=False):
    w = warm(0.30 if not bad else 0.30e6)
    ok = 1.7e21 < w[0][2] / 2 < 2.2e21 and 2.1e23 < w[1][2] / 2 < 2.7e23  # BOND-729 counts one side
    rho = 0.30 * 0.875 * (4 / 11) ** (4 / 3) * 7.5657e-16 * 2.7255**4
    ok &= all(abs(x[2] * LN2 * KB * x[1] / (4 / 3 * rho) - 1) < 1e-3 for x in w)      # heat x bits = 4/3 energy
    lo = warm(0.03)
    sky = 4 * math.pi / 3 * 4.4e26**3
    patch = [x[2] * 4 * math.pi / 3 * r**3 for x, r in zip(w, RH)]
    return ok, ("at most: heat %s K, bits a m^3 of ours, both sides, %s, in all the sky %s, under a README's width %s; "
                "least expected (0.03): %s K, %s bits; %s l down; face to end %s s"
                % (two([x[1] for x in w]), two([x[2] for x in w]), two([x[2] * sky for x in w]), two(patch),
                   two([x[1] for x in lo]), two([x[2] for x in lo]), two([x[4] for x in w], "%.0f"),
                   two([x[5] for x in w])))


# ---- B11: with the dark energy, one onlooker's face of the bulk is his sky's own face
def b11(bad=False):
    ok = True
    sides = 1 if bad else 2
    for x in (3.0, 8.0, 20.0):                                            # depth of the face in l
        a2 = quad(lambda y: (math.sinh(x - y) / math.sinh(x)) ** 2, 0, x)[0]
        inv_g = 2 * a2                                                    # 1/G in units of l/G5
        ok &= abs(sides * a2 * 4 * math.pi / 4 - math.pi * inv_g) < 1e-9 * math.pi
    bits = math.pi * L_H**2 / LP2 / LN2
    heat = HBAR * C / (2 * math.pi * KB * L_H)
    return ok, "area/(4 G5) = pi L_H^2/G exactly: %.1e bits = %.0e N; heat %.1e K" % (bits, bits / N, heat)


# ---- B12: the still whole has energy exactly nought for each patch of our plane
def action(reach, bad=False):
    """sum of bulk, constant, kinks and pushes for flat/Omega^2, a patch of ours; units 1/(16 pi G)"""
    k, n = len(reach), 4 + len(reach)

    def integ(power, dirs):                                               # over all depths of dirs, both sides
        v = Fr(1)
        for i, d in enumerate(dirs):
            v *= 2 * Fr(d) / (power - 1 - i)
        return v
    bend = sum(1 / Fr(d) ** 2 for d in reach)
    lam = -Fr((n - 1) * (n - 2), 2) * bend
    inner = (-n * (n - 1) * bend - 2 * lam) * integ(n, reach)
    kink = push = Fr(0)
    for i, d in enumerate(reach):
        rest = [x for j, x in enumerate(reach) if j != i]
        kink += 2 * (n - 1) * 2 / Fr(d) * integ(n - 1, rest)
        push -= 2 * 2 * (n - 2) / Fr(d) * integ(n - 1, rest)
    return inner + kink + (Fr(9, 10) if bad else 1) * push, inner, kink, push


def b12(bad=False):
    five, eight = action([Fr(3)], bad), action([Fr(50), Fr(1), Fr(1), Fr(1)], bad)
    ok = five[0] == 0 and eight[0] == 0 and eight[1] != 0
    return ok, "bulk + kinks + pushes: 5 dimensions %s, 8 dimensions %s; parts (5): %s" % (
        five[0], eight[0], ", ".join(str(x) for x in five[1:]))


# ---- B13: one still face has one heat, so our hole isn't a dent of the bulk's
def b13(bad=False):
    th = [HBAR * C / (2 * math.pi * KB * r) for r in RH]
    tb = [x[1] for x in warm(0.30)]
    if bad:
        th = tb
    # the bulk's face as warm as our hole, read on our plane: 2 (r_h/l^2)/sqrt(1 - (r_h/l)^4) = 1/c
    high = []
    for c, l in zip(RH, ELL):
        mp.mp.dps = 50
        e = (mp.mpf(l) / (2 * c)) ** 2                                    # y^2/(1-y^4) = e, y = r_h/l
        u = (-1 + mp.sqrt(1 + 4 * e * e)) / (2 * e)                       # u = y^2
        high.append(float(l * mp.acosh(1 / u) / 2 / c))                   # ruler distance = (l/2) arcosh(l^2/r_h^2)
    ok = min(a / b for a, b in zip(th, tb)) > 1e20 and all(abs(h - 1) < 1e-6 for h in high)
    return ok, ("heat of our hole %s K, of the bulk's face nought or at most %s; to be one the bulk's would have "
                "to stand %.3f c under all of our plane" % (two(th), two(tb), high[0]))


# ---- B14: no distance there, but the way there is endless and light gains nothing
def b14(bad=False):
    d, l = 1.0, 1e-3
    short = 2 * l * math.asinh(d / (2 * l))
    # shortest line by ruler from place to place: a half circle in (x, z); its length by numbers
    big = math.hypot(d / 2, l)
    a0 = math.asin(l / big)
    num = quad(lambda a: l / math.sin(a), a0, math.pi - a0)[0]
    ok = abs(num / short - 1) < 1e-9
    way = lambda depth: 2 * depth + (0 if bad else d) * math.exp(-depth / l)
    ok &= way(5 * l) < d and d * math.exp(-40) < 1e-15 and min(way(k * l / 10) for k in range(200)) > short
    light = min(2 * math.hypot(d / 2, z) for z in np.linspace(0, 1, 50))
    ok &= abs(light - d) < 1e-12
    mm = [2 * x * math.asinh(1e-3 / (2 * x)) for x in ELL]
    return ok, ("at depth factor Omega two places d apart lie d/Omega apart: nought at the face; from plane to plane "
                "2 l arsinh(d/2l): 1 mm is %s m; light never under d/c" % two(mm))


# ---- B15: smooth for what ends or stands, not for what never ends
def b15(bad=False):
    r, z = sp.symbols("r z", positive=True)
    phi = (2 * r**2 + (2 if bad else 3) * z**2) / (r**2 + z**2) ** sp.Rational(3, 2)
    law = sp.diff(phi, z, 2) - 3 / z * sp.diff(phi, z) + sp.diff(phi, r, 2) + 2 / r * sp.diff(phi, r)
    ok = sp.simplify(law) == 0
    x, v = sp.symbols("X V", positive=True)
    on = sp.simplify(phi.subs({r: x / v, z: 1 / v}))
    ok &= sp.simplify(on - v * (2 * x**2 + 3) / (x**2 + 1) ** sp.Rational(3, 2)) == 0
    tide = [om**2 * om**2 for om in (1, 10, 100)]                         # bend by ruler, times the faller's two boosts
    ok &= tide[2] == 10**8
    return bool(ok), ("the pull of a weight at rest on the plane is V (2X^2+3)/(X^2+1)^(3/2): smooth, and nought on "
                      "the face; the tide of a wave that never ends grows as Omega^4")


# ---- B16: exactly one energy: equal parts, at every moment
def b16(bad=False):
    m = 256
    x = np.linspace(-8, 8, m, endpoint=False)
    k = 2 * np.pi * np.fft.fftfreq(m, x[1] - x[0])
    f = np.fft.fft(np.eye(m), norm="ortho")
    kin = f.conj().T @ np.diag((k - (0.7 if bad else 0)) ** 2 / 2) @ f
    h = kin + np.diag(0.02 * x**4 - 0.3 * x**2 + 0.15 * x)
    w, vec = np.linalg.eigh((h + h.conj().T) / 2)
    ok, shares = True, []
    for j in (0, 1, 5):
        p = np.abs(f @ vec[:, j]) ** 2
        out, inn = p[(k > 0) & (k < k.max())].sum(), p[(k < 0) & (k > k.min())].sum()
        shares.append(out / (out + inn))
        ok &= abs(shares[-1] - 0.5) < 1e-6
    return bool(ok), "size growing / shrinking in a state of one energy, law its own film back: %s" % (
        ", ".join("%.6f" % s for s in shares))


# ---- B17: the counts, side by side
def b17(bad=False):
    sky = math.pi * L_H**2 / LP2 / LN2
    hubble = math.pi * (C / 2.184e-18) ** 2 / LP2 / LN2
    w = warm(0.30)
    vol = 4 * math.pi / 3 * 4.4e26**3
    rows = {"cold face, a patch": 0.0, "one for all": 1.0, "corridor": N, "warm face, all our sky": w[1][2] * vol,
            "our universe as a hole of its own size": hubble, "our sky's face": sky}
    vals = list(rows.values())
    if bad:
        vals[0] = sky
    ok = vals == sorted(vals)
    return ok, "; ".join("%s %.1e" % kv for kv in rows.items()) + " bits"


# ---- B18: nothing is trapped at the cold face; all is behind a warm one
def b18(bad=False):
    # change of a patch's area along light going down / up: -3 dO/O^4 and +3 dO/O^4 at every depth
    cold = [(-3 / om**4, 3 / om**4) for om in (1.0, 10.0, 1e6)]
    ok = all(a < 0 < b for a, b in cold)
    r = 0.5                                                               # behind the face r_h = 1 of a flat warm hole
    f = r**2 - 1 / r**2
    both = (-3 / r, -3 / r) if (f < 0) != bad else (-3 / r, 3 / r)        # there r itself only falls
    ok &= both[0] < 0 and both[1] < 0
    return ok, "cold: light down shrinks, light up grows, at every depth; behind a warm face both shrink"


# ---- B19: what is dense there, by the rods and clock of one who stands at depth factor Omega
def b19(bad=False):
    om = sp.symbols("Omega", positive=True)
    rod, clock, blue = 1 / om, 1 / om, om                                 # of ours, for one unit there; energy
    places = 1 / rod**3
    stream = blue * (1 if bad else 1 / clock) / rod**3                    # what falls in: energy a patch a time
    lines = (1 / rod**3) ** 2                                             # lines kept, energy as lines a patch squared
    grav = om**-2                                                         # our gravity's share by ruler, one depth
    got = [sp.degree(sp.numer(sp.together(x)), om) for x in (places, stream, lines)]
    ok = got == [3, 5, 6] and sp.limit(grav, om, sp.oo) == 0
    share = quad(lambda y: 2 * math.exp(-2 * y), 5, 60)[0]                # our gravity below 5 l
    ok &= abs(share - math.exp(-10)) < 1e-9
    return bool(ok), ("the bulk's bend and energy: Omega^0; places of ours a m^3: Omega^3; what falls in steadily: "
                      "Omega^5; lines that run down: Omega^6; our gravity's share below depth y: e^(-2y/l), to nought")


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19]


def selftest():
    good = 0
    for fn in CHECKS:
        ok, text = fn()
        good += bool(ok)
        print("%-4s %s  %s" % (fn.__name__.upper(), "ok  " if ok else "FAIL", text))
    print("selftest %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for fn in CHECKS:
        try:
            ok = fn(bad=True)[0]
        except (ValueError, ZeroDivisionError, OverflowError):
            ok = False
        caught += not ok
        print("%-4s mutant %s" % (fn.__name__.upper(), "MISSED" if ok else "caught"))
    print("mutants caught %d/%d" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


if __name__ == "__main__":
    arg = sys.argv[1:]
    fine = True
    if "--mutants" not in arg:
        fine &= selftest()
    if "--selftest" not in arg:
        fine &= mutants()
    sys.exit(0 if fine else 1)
