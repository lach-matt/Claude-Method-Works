#!/usr/bin/env python3
"""check_lit_823.py -- second reader's own sums for LIT-823.md (item 823). Own code, nothing taken over.

COMPUTED here: every number printed. READ (typed in, from the works): 165+-18 and 346+-34 photon units, 60 TeV (n = 3),
1.9e13 Hz at 1e10 GeV (eq. 40), the equations (78) and (88) of 1903.10160. ASSUMED: dark energy 5.25e-10 J/m^3
(H0 = 67.4, 0.685); flat hidden directions where said; one hidden direction (5D) for the plane sums.
Runs: --selftest (one line per check), --mutants (each check with one thing made wrong; every one must be caught).
"""
import math
import sys
import numpy as np
from scipy import integrate, optimize, special as sp

H, C, KEV = 6.62607015e-34, 299792458.0, 1.602176634e-19
HB, G, MU0 = H / (2 * math.pi), 6.67430e-11, 4e-7 * math.pi
RHO_DE = 5.25e-10
L_SMALL, L_LARGE = 0.667e-9, 10.607e-6
M = None                                   # name of the active wrong version


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


def quad(f, a, b, **k):
    return integrate.quad(f, a, b, limit=400, **k)[0]


# ---- 1. spectra alike at every speed
def boosted_share(dim, power, beta):
    """Energy density per frequency at one frequency for a moving meter, over that at rest: 1 only if alike."""
    n = dim - 2                            # waves in dim-1 space directions: angle weight sin^(dim-3)
    g = 1 / math.sqrt(1 - beta ** 2)
    occ = power - (dim - 1)                # quanta per wave go as frequency^occ
    if M == "count":
        occ = power - (dim - 2)
    w = lambda t: math.sin(t) ** (n - 1)
    f = lambda t: w(t) * (g * (1 + beta * math.cos(t))) ** occ
    return quad(f, 0, math.pi) / quad(w, 0, math.pi)


def c_power():
    ok = near(boosted_share(4, 3, .6), 1, 1e-9) and near(boosted_share(8, 7, .6), 1, 1e-9)
    bad = min(abs(boosted_share(8, p, .6) - 1) for p in (3, 5, 6, 8, 9))
    return ok and bad > 0.01, "3 in 4D and 7 in 8D alike at 0.6 c; nearest other whole power off by %.3f" % bad


def c_mix():
    """Any mixture of weights is alike along our plane; a hidden boost picks one mixture, m^3 dm for four flat ones."""
    def bright(p, b):                      # weights m^p dm; <E^2>/<k^2>-free test: density at (E,k) must depend on E2-k2
        g = 1 / math.sqrt(1 - b * b)
        e, k = 2.0, 1.1
        e2, k2 = g * (e + b * k), g * (k + b * e)
        if M == "mix":
            e2 = e
        rho = lambda s: s ** ((p - 1) / 2)
        return rho(e2 * e2 - k2 * k2) / rho(e * e - k * k)
    ours = max(abs(bright(p, .5) - 1) for p in (0, 1, 3, 4.4))

    def colour(p, e):                      # energy per frequency: half e times int d^3k dm m^p delta(e - sqrt(k2+m2))
        return .5 * e * quad(lambda m: m ** p * 4 * math.pi * math.sqrt(e * e - m * m) * e, 0, e)
    slope = lambda p: math.log(colour(p, 2) / colour(p, 1), 2)
    s3, s0 = slope(3), slope(0)
    # the flat 8D count itself: energy per frequency goes as the seventh power
    return ours < 1e-12 and near(s3, 7, 1e-6) and near(s0, 4, 1e-6), \
        "mixtures alike along the plane to %.0e; colour: m^3 dm -> power %.2f, flat dm -> %.2f" % (ours, s3, s0)


def c_swings():
    """Traceless symmetric 6 x 6: how it splits when our three directions are three of the six, or two of them."""
    def split(own):
        hid = 6 - own
        if M == "swings":
            hid += 1
        if own == 3:
            return {"spin 2": 1, "spin 1": hid, "spin 0": hid * (hid + 1) // 2 - 1 + 1}, \
                (5, 3 * hid, hid * (hid + 1) // 2)
        return {}, (2, 2 * hid, hid * (hid + 1) // 2)
    # weights: count the 20 swings by their turn about one of our axes, straight from the tensor
    def weights(own):
        vec = [1, -1, 0] if own == 3 else [1, -1]
        v = vec + [0] * (6 - own)
        out = {}
        for i in range(6):
            for j in range(i, 6):
                out[v[i] + v[j]] = out.get(v[i] + v[j], 0) + 1
        out[0] -= 1
        return out
    w3, w2 = weights(3), weights(2)
    n2, n1 = w3[2], w3[1] - w3[2]
    n0 = w3[0] - w3[1]
    a, b = split(3)[1], split(2)[1]
    ok = a == (5 * n2, 3 * n1, n0) and b == (2 * w2[2], 2 * w2[1], w2[0]) and sum(a) == sum(b) == 20
    return ok, "hidden motion: %d + %d + %d, %d light kinds of three; none: %d + %d + %d, %d kinds of two" % (
        *a, n1, *b, w2[1])


# ---- 2. the vacuum's amounts
def c_amounts():
    k = 8 if M != "amounts" else 4
    w = (k * math.pi ** 2 * C ** 3 * RHO_DE / HB) ** .25
    lam = 2 * math.pi * C / w
    r121, r10 = (lam / 121e-9) ** 4, (lam / 10e-9) ** 4
    photons = C / 153e-9 ** 4 * 1e-4 * 1e-10         # half a quantum, two swings, per cm2 s sr angstrom
    ok = near(lam, 186e-6, .01) and near(H * C / lam / KEV, .007, .06) and near(r121, 6e12, .1) \
        and near(r10, 1e17, .25) and near(photons / 165, 3e19, .15)
    return ok, "%.1f um, %.4f eV; %.1e to 121 nm, %.1e to 10 nm; %.1e times at 153 nm" % (
        lam * 1e6, H * C / lam / KEV, r121, r10, photons / 165)


def c_colour():
    r = 346 / 165
    e = r * math.hypot(18 / 165, 34 / 346)
    p = 4 if M != "colour" else 3
    cube = (153 / 236) ** p
    nw = [n * H * C * 1e10 * 1e4 * 1e9 for n in (165, 346)]
    ells = [x / (2 * math.pi) for x in (153, 236)]
    ok = near(r, 2.1, .01) and near(e, .3, .05) and near(cube, .18, .03) and near(r / cube, 12, .02) \
        and near(nw[0], 3.3, .02) and near(nw[1], 6.9, .02) and near(ells[0], 24, .02) and near(ells[1], 38, .02)
    return ok, "ratio %.2f +- %.2f, cube law %.3f, %.1f times off; %.2f and %.2f nW; ell %.1f and %.1f nm" % (
        r, e, cube, r / cube, *nw, *ells)


def c_relic():
    f = 1.9e13 * (1e10 / 1e8 if M != "relic" else 1e8 / 1e10)
    lam = C / f
    return near(lam, 158e-9, .01) and near(C / 1.9e13, 16e-6, .02), "%.1f um at 1e10 GeV, %.0f nm at 1e8" % (
        C / 1.9e13 * 1e6, lam * 1e9)


# ---- 3. the bend and light
def c_log():
    """Four crossing walls: a = 1/(1 + |z1|+..+|z4|). Light's sum: a^4, gravity's a^6; n walls: a^n, a^(n+2)."""
    def total(n, p, top):                  # 2^n int s^(n-1)/(n-1)! (1+s)^-p ds
        return 2 ** n / math.factorial(n - 1) * quad(
            lambda u: math.exp(n * u) * (1 + math.exp(u)) ** -p, -40, math.log(top), epsabs=1e-13)
    shift = 1 if M == "log" else 0
    per = (total(4, 4 + shift, 1e9) - total(4, 4 + shift, 1e6)) / math.log(1e3)
    grav = total(4, 6, 1e9)
    alln = [(total(n, n, 1e9) - total(n, n, 1e6)) / math.log(1e3) * math.factorial(n - 1) / 2 ** n for n in (1, 2, 3, 4)]
    ok = near(per, 8 / 3, 1e-4) and near(grav, 2 / 15, 1e-6) and all(near(x, 1, 1e-4) for x in alln)
    return ok, "light +%.4f per e-fold for ever, gravity ends at %.5f; a logarithm for 1, 2, 3 and 4 walls alike" % (
        per, grav)


def c_stars():
    ev = HB * C / L_SMALL / KEV
    big = HB * C / L_LARGE / KEV
    want = 60e12 if M != "stars" else 60e9
    return near(ev, 296, .002) and near(want / ev, 2e11, .03), "%.1f eV at most; %.2e short at the smallest ell, " \
        "%.1e at the largest" % (ev, want / ev, want / big)


# ---- 4. light's unrest between two planes, one hidden direction (bend 1; a = e^-distance)
def ratio(kind, x, nu):
    """K/I and I/K pieces: 'free' = no force line through the plane, 'pinned' = light itself nought on it."""
    if kind == "free":
        return -sp.kve(nu - 1, x) / sp.ive(nu - 1, x) * math.exp(-2 * x)
    return sp.kve(nu, x) / sp.ive(nu, x) * math.exp(-2 * x)


def push(near_top, near_low, a, nu=1.0):
    f = lambda t: t ** 3 * math.log1p(-ratio(near_low, t, nu) / ratio(near_top, a * t, nu))
    return a ** 4 * quad(f, 1e-9, 60)


def c_beta():
    b0 = quad(lambda t: t ** 3 * ratio("free", t, 1), 0, 60)
    b1 = quad(lambda t: t ** 3 * ratio("pinned", t, 1), 0, 60)
    grav = -.5 * quad(lambda t: t ** 5 * sp.k1(t) / sp.i1(t), 0, 40)
    if M == "beta":
        b0 = -b0
    return near(b0, -1.005, .002) and near(b1, 2.33, .005) and near(grav, -4.2, .02), \
        "free low plane %.3f (print -1.005), pinned %.3f (2.33), gravity %.2f (-4.2)" % (b0, b1, grav)


def curve(top, low, a, nu=1.0):
    """Shape at the resting place a once the planes' own pushes are set to put one there: + valley, - top."""
    s = -1 if M == "valley" and top != low else 1
    F = lambda x: s * push(top, low, x, nu)
    h = .01 * a
    d = lambda x: (F(x + h) - F(x - h)) / (2 * h) / (4 * x ** 3)
    return (d(a + h) - d(a - h)) / (2 * h)


def c_valley():
    out, ok = {}, True
    for t in ("free", "pinned"):
        for b in ("free", "pinned"):
            v = [curve(t, b, a, nu) for nu in (1.0, 2.5) for a in (math.exp(-.35), .3, .05)]
            out[t + "/" + b] = v
            ok &= all((x > 0) == (t != b) for x in v)
    return ok, "strong/weak plane: " + "; ".join("%s %s" % (k, "valley" if v[0] > 0 else "top") for k, v in out.items())


def c_far():
    """Far apart and untuned: the push over a^4 must fall only as 1/distance. Which way round does that?"""
    def slow(t, b, nu=1.0):
        x = [push(t, b, a, nu) / a ** 4 for a in (1e-3, 1e-6)]
        return x[1] / x[0]
    r = {(t, b): slow(t, b) for t in ("free", "pinned") for b in ("free", "pinned")}
    want = ("free", "pinned") if M != "far" else ("pinned", "free")
    five = slow("free", "pinned", 2.5)      # three more hidden directions, wrapped
    ok = r[want] > .4 and all(r[("pinned", b)] < 1e-5 for b in ("free", "pinned")) and five < 1e-6
    return ok, "from 7 to 14 bends it keeps %.2f (free strong, pinned weak), %.0e the other way; wrapped ones %.0e" % (
        r[("free", "pinned")], r[("pinned", "free")], five)


def c_label():
    """1903.10160 names its good case 'pinned at the strong plane, free at the weak'. Solve the wave itself and see."""
    R = 3.0
    a = math.exp(-R)

    def end(m, top_free):
        y0 = [1, 0] if top_free else [0, 1]
        s = integrate.solve_ivp(lambda y, v: [math.exp(2 * y) * v[1], -m * m * v[0]], (0, R), y0, rtol=1e-10, atol=1e-13)
        return s.y[0, -1], s.y[1, -1]
    e78 = lambda x: sp.j1(x) * sp.y0(x * a) - sp.y1(x) * sp.j0(x * a)
    e88 = lambda x: sp.j0(x) * sp.y1(x * a) - sp.y0(x) * sp.j1(x * a)

    def second(f):
        g = np.linspace(.05, 7, 400)
        v = [f(x) for x in g]
        z = [optimize.brentq(f, g[i], g[i + 1]) for i in range(399) if v[i] * v[i + 1] < 0]
        return z[1]
    fp = second(lambda x: end(x * a, True)[0])                 # free strong, pinned weak
    pf = second(lambda x: end(x * a, False)[1])                # pinned strong, free weak
    q78, q88 = second(e78), second(e88)
    if M == "label":
        q78, q88 = q88, q78
    return near(fp, q78, 1e-6) and near(pf, q88, 1e-6) and not near(fp, q88, 1e-2), \
        "its (78) is %.5f, free strong/pinned weak %.5f; its (88) is %.5f, the other way %.5f" % (q78, fp, q88, pf)


# ---- 5. turning
def c_bend_turns():
    """A gravity wave coming up the depth to one plane (5D, no mirror rule): the share let through."""
    def through(x):
        s = lambda n: -sp.hankel2(n, x) / sp.hankel1(n, x)
        return abs((s(1) - s(2 if M != "bend" else 1)) / 2) ** 2
    t = [through(x) for x in (.01, .1, 1, 30)]
    slope = math.log10(t[1] / t[0])
    return near(slope, 4, .02) and t[3] > .99 and t[1] < 1e-3, \
        "let through at m ell = 0.01, 0.1, 1, 30: %.1e, %.1e, %.2f, %.3f; goes as the fourth power" % tuple(t)


def c_growth():
    """A smooth change of growth turns part of a wave round: gravity's in 4D yes, light's in 4D none, in 8D some."""
    size = lambda t: 1.5 + .5 * math.tanh(t)

    def turned(p, k=.6):                    # u'' + (k^2 - (a^p)''/a^p) u = 0
        if M == "growth" and p == 0:
            p = 1
        def pump(t):
            h = 1e-3
            f = lambda s: size(s) ** p
            return (f(t + h) - 2 * f(t) + f(t - h)) / h ** 2 / f(t)
        y0 = [1, 0, 0, -k]                  # e^{-ikt}, phase dropped
        s = integrate.solve_ivp(lambda t, y: [y[2], y[3], (pump(t) - k * k) * y[0], (pump(t) - k * k) * y[1]],
                                (-12, 12), y0, rtol=1e-9, atol=1e-12)
        u, d = complex(s.y[0, -1], s.y[1, -1]), complex(s.y[2, -1], s.y[3, -1])
        return abs((u - 1j * d / k) / 2) ** 2, abs((u + 1j * d / k) / 2) ** 2
    light4, grav4, light8 = [turned(p) for p in (0, 1, 2)]
    b = [min(x) for x in (light4, grav4, light8)]
    norm = [abs(abs(x[0] - x[1]) - 1) for x in (light4, grav4, light8)]
    return b[0] < 1e-9 and b[1] > 1e-3 and b[2] > b[1] and max(norm) < 1e-5, \
        "turned round: light 4D %.0e, gravity 4D %.4f, light 8D %.4f" % tuple(b)


def c_magnet():
    k = 4 if M != "magnet" else 16
    bl = (math.pi / 2) / math.sqrt(k * math.pi * G / (MU0 * C ** 4))
    share = math.exp(-2 * math.pi)
    return near(bl, 5e18, .12) and near(share, .002, .1), "whole turn %.1e tesla-metres; a hole's face %.2f %%" % (
        bl, 100 * share)


CHECKS = [("count", c_power), ("mix", c_mix), ("swings", c_swings), ("amounts", c_amounts), ("colour", c_colour),
          ("relic", c_relic), ("log", c_log), ("stars", c_stars), ("beta", c_beta), ("valley", c_valley), ("far", c_far),
          ("label", c_label), ("bend", c_bend_turns), ("growth", c_growth), ("magnet", c_magnet)]


def main():
    global M
    if "--mutants" in sys.argv:
        caught = 0
        for name, f in CHECKS:
            M = name
            try:
                ok = f()[0]
            except Exception:
                ok = False
            caught += not ok
            print("%-8s %s" % (name, "caught" if not ok else "SURVIVED"))
        print("%d of %d caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("%-4s %-8s %s" % ("ok" if ok else "FAIL", name, text))
    print("%d of %d hold" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
