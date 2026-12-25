#!/usr/bin/env python3
"""our_mouth_743.py -- item 743: does the glow apply to our mouth, the black face on our side, and why?

Units: r_h = c = hbar = 1, so a clock is r_h/c and energies are in hbar c/r_h.  k is the face's pull (1 = empty hole).
A kind = one kind of wave running straight out (two directions, t and x).  Its outflow is F = -(1/24 pi) S[p; u]: p(u)
says from which place of the start the ray came that leaves at u, S is the Schwarzian (recalled, standard).  A steady
pull k gives F = k^2/(48 pi).
H1 sizes, and which of 21, 42, 64 clocks is which.  H2 a hole made of gathered light: how soon the glow is there.
H3 how long a face must stand, by counting quanta.  H4 what was there before.  H5 fed by grains.  H6 feed light
that bounces adds and doesn't mix.  H7 magnetic charges.  H8 a mouth there at once: two starts.  H9 a weight at rest at
the edge, let go.  H10 a face that ends.  H11 a cold face made at one moment.  H12 a cold face that moves, or is
fed, or is slightly warm.  H13 lifetimes against a write (336).  H14 waves with a smallest length.  H15 all small
departures.  H16 how quick an opening may be.
COMPUTED HERE: all of these, own code; nothing of the record is imported.
READ in the record: power 2.8e16 W, 2.1e16 and 2.5e17 W with charges, the swing, light that passes by, 0.46, 0.06 to
0.10 (MOUTH-720); 15,800 charges (PARTICLES-702); the writes; light's share of the glow, 1.7 and 7.8 in 100, less by
3,500 to 43,000 with charges, and the feed's heat, 1.8 to 2.7 or 13 to 25 times the hole's (WRITE-702).
ASSUMED: round; free waves but where said; the plain rule area/4 for bits; a charge's lines leave evenly on our plane.
Run: python3 our_mouth_743.py [--selftest | --mutants]        (numpy, scipy, sympy; under 40 s)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad

PI, LN2 = math.pi, math.log(2)
HBARC, C, HBARC_GEV = 3.16153e-26, 2.99792458e8, 1.973270e-16                                # J m, m/s, GeV m
N = 2.5e28
E = 1.5 * N * LN2 / (2 * PI)                                              # first law, S = N ln2 = area/4, E = 3S/(4 pi)
RL5 = (4 * N * LN2 / (2 * PI ** 2)) ** (1 / 3)                                          # the mouth in smallest lengths
RS, RB = 8.5e-18, 2.1e-16                                                                # r_h at the two ends, metres
WRITES = {"large l, charges": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
P = {"small l": 2.8e16 * RS ** 2 / (HBARC * C), "1 kind a line": 2.1e16 * RB ** 2 / (HBARC * C),
     "12 kinds a line": 2.5e17 * RB ** 2 / (HBARC * C)}                                  # READ in W; hbar c/r_h a clock
r, y, x, u = sp.symbols("r y x u", positive=True)


def h1(mut=False):
    # a wave of age t was e^t shorter to a faller; its place then is e^-t from the face, sqrt(2 e^-t) for a hoverer
    t_fall = math.log(RL5); t_hover = math.log(2 * RL5 ** (2 if not mut else 1))
    t_quantum = math.log(E)                                                     # one quantum would weigh as the hole
    heat = [HBARC_GEV / (2 * PI * v) for v in (RS, RB)]
    ok = abs(t_fall - 21) < .5 and abs(t_hover - 42.9) < .5 and abs(t_quantum - 63.6) < .3 and abs(E / 4.14e27 - 1) < .01
    return ok, "E = %.3g, r_h = %.2g l5, heat %.1f and %.2f GeV.  %.0f clocks: a wave is l5 short to one who falls " \
        "in; %.0f: it is l5 from the face to one who hovers, and a meeting there has the bulk's Planck energy; " \
        "%.0f: it would weigh as much as the hole.  Part of a write inside 42 clocks: %.0e at the most" % (
            E, RL5, *heat, t_fall, t_hover, t_quantum, 42 / min(WRITES.values()))


def h2(mut=False):
    # light falls in as one round front, nothing before: p = -2r, u = -2 r*, F = (1/24pi)(f'^2/8 - f f''/4)
    f = 1 - 1 / r ** (2 if not mut else 1)
    F = sp.simplify(48 * sp.pi * (sp.diff(f, r) ** 2 / 8 - f * sp.diff(f, r, 2) / 4) / (24 * sp.pi))
    if sp.simplify(F - (3 / r ** 4 - 2 / r ** 6)) != 0:
        return False, "another outflow: %s" % F
    z = lambda q: sp.nsolve(F - q, r, (1.0001, 3), solver="bisect")
    age = lambda v: float(-2 * v - sp.log((v - 1) / (v + 1)))
    t = [age(z(q)) for q in (.5, .9, .99)]
    return t[2] - t[0] < 4, \
        "outflow over the steady glow's = %s, never above 1: half at %.1f, 90 in 100 at %.1f, 99 at %.1f clocks" % (
            F, *t)


def packet(uu, uc, lo=.1, hi=.9):
    w = np.linspace(lo, hi, 161); g = np.sin(PI * (w - lo) / (hi - lo)) ** 2; g /= math.sqrt(np.trapezoid(g * g, w))
    G = np.trapezoid(g / np.sqrt(w) * np.exp(-1j * np.outer(uu - uc, w)), w, axis=1)
    return G, float(np.trapezoid(g * g / (np.exp(2 * PI * w) - 1), w))


def kernel(uu, dp, diff, S):
    d = uu[:, None] - uu[None, :]; np.fill_diagonal(d, 1.); q = diff.copy(); np.fill_diagonal(q, 1.)
    K = dp[:, None] * dp[None, :] / q ** 2 - 1 / d ** 2; K[np.diag_indices_from(K)] = S / 6
    return K


def count(uu, K, uc):
    G, th = packet(uu, uc); h = uu[1] - uu[0]; return float(np.real(-(G @ K @ G.conj())) * h * h / (4 * PI ** 2)) / th


def h3(mut=False):
    # quanta found in a wave packet (some 10 clocks long, middle pitch 0.5 c/r_h), over the thermal number
    uu = np.arange(-45, 75, .12); q = np.full_like(uu, 0.)                    # gathered light: q = ln(r - 1), by Newton
    for _ in range(200):
        e = np.exp(q); g = 2 * (1 + e) + q - np.log(2 + e) + uu; q -= np.clip(g / (2 * e + 1 - e / (2 + e)), -1, 1)
    e = np.exp(q); f = e * (2 + e) / (1 + e) ** 2; S = -(3 / (1 + e) ** 4 - 2 / (1 + e) ** 6) / 2
    dif = e[:, None] - e[None, :]                                               # p = -2r, dp/du = f
    K = kernel(uu, f, 2 * dif, S); a = [count(uu, K, v) for v in (-10, 0, 5, 10, 30)]
    b = []; stand = (3, 10, 20, 30)
    for T in stand:                                                        # the pull stands for T clocks only, then ends
        ka = .5 * (np.tanh((uu - 15 + T / 2) / .5) - np.tanh((uu - 15 - T / 2) / .5)); h = uu[1] - uu[0]
        if mut:
            ka = ka * 0 + .5 * ka                                              # half the pull
        s = np.concatenate([[0], np.cumsum((ka[1:] + ka[:-1]) * h / 2)]); dp = np.exp(-s); dka = np.gradient(ka, h)
        inc = h * (dp[1:] + dp[:-1]) / 2 - h * h / 12 * np.diff(-ka * dp)
        t = np.concatenate([[0], np.cumsum(inc[::-1])])[::-1]
        b.append(count(uu, kernel(uu, dp, t[:, None] - t[None, :], -dka - ka ** 2 / 2), 15.))
    ok = abs(a[-1] - 1) < .02 and a[0] < .2 and abs(b[-1] - 1) < .1 and b[0] < .8
    return ok, "gathered light, packets that leave at -10, 0, 5, 10, 30 clocks: %s of the thermal number; a pull that " \
        "stands only %s clocks: %s" % (", ".join("%.2f" % v for v in a), ", ".join(map(str, stand)),
                                       ", ".join("%.2f" % v for v in b))


def h4(mut=False):
    # what could stand where the glow of age t comes from: a quantum e^t bluer at the start.  It must weigh less than E
    p_ = lambda t: math.exp(t if not mut else 0); last = next((t for t in range(1, 200) if .5 * p_(t) > E), None)
    feed = 2.7 * 2.54 / (2 * PI)                                       # a feed quantum's mean energy at the smallest l
    own = math.log(feed / (1 / (2 * PI)))
    return last is not None and 60 < last < 68, \
        "the gathered light's own quanta matter for the first %.0f clocks or so; from %s clocks on, a quantum that " \
        "could change the glow would have weighed more than the whole hole: a hole made of energy E has to glow " \
        "after that" % (
            own + 1, last)


def h5(mut=False):
    # grains: m jumps up at random by eps, falls evenly.  y = distance from the true face H; both run backwards in time
    rng = np.random.default_rng(3); h, T, eps = .01, 80, 1e-3; n = int(T / h)
    kick = rng.poisson(.2 * h, n) * eps / (.2 if mut else 1)
    m = 1 + np.cumsum(kick) - .2 * eps * h * np.arange(1, n + 1)
    if mut:
        m = 1 + np.cumsum(kick)                                                        # fed, and nothing given back
    out = []
    for mm in (m, np.ones(n)):
        H = np.empty(n + 1); H[n] = math.sqrt(mm[-1])
        for i in range(n - 1, -1, -1):
            a = H[i + 1]; b_ = a - h / 4 * (1 - mm[i] / a ** 2); H[i] = a - h / 2 * (1 - mm[i] / b_ ** 2)
        row = []
        for age in range(10, 61, 5):
            v = 1.                                                               # the ray is one mouth off at v = age
            for i in range(int(age / h) - 1, -1, -1):
                sl = lambda q, HH: mm[i] * q * (2 * HH + q) / (2 * HH ** 2 * (HH + q) ** 2)
                v -= h * sl(v - h / 2 * sl(v, H[i + 1]), (H[i] + H[i + 1]) / 2)
            row.append(math.log(v))
        out.append(row)
    d = np.array(out[0]) - np.array(out[1]); slope = np.polyfit(np.arange(10, 61, 5), out[0], 1)[0]
    return bool(abs(d).max() < 40 * eps and abs(slope + 1) < .01), \
        "grains of 1/1000 of the hole, some 4e24 times ours: by age 60 one grain times e^60 is %.0e, yet the late " \
        "rays are off by %.3f at the most and go on thinning by %.4f a clock (steady: 1).  In our hole: some 1e-14" % (
            eps * math.exp(60), abs(d).max(), -slope)


def h6(mut=False):
    # near-face pair (n_H quanta on each side), a hill that lets a share G through, feed n_in from outside: exact
    res = []
    for G, x_, hot in ((.3, 2.7, 2.54), (.9, 5., 2.54), (.05, 1., 1.77), (.5, 3., 25.)):
        nh, ni = 1 / (math.exp(x_) - 1), 1 / (math.exp(x_ / hot) - 1); c = math.sqrt(nh * (nh + 1))
        V = np.array([[nh + .5, c, 0], [c, nh + .5, 0], [0, 0, ni + .5]])     # pair (0, 1), feed 2
        t, s = math.sqrt(G), math.sqrt(1 - G); B = np.array([[t, 0, s], [0, 1, 0], [-s, 0, t]])
        if mut:                                                                       # a hill that makes quanta itself
            B[0, 0] = B[2, 2] = math.sqrt(1 + s * s)
        Vo = B @ V @ B.T; res.append((Vo[0, 0] - .5 - (1 - G) * ni) / (G * nh) - 1)
        res.append(np.trace(Vo) - np.trace(V))
    drown = [.46 / .017, .06 / .078 * 3500, .10 / .078 * 43000]
    return max(map(abs, res)) < 1e-12, \
        "what leaves = share x glow + (1 - share) x feed, to %.0e: the feed adds, the glow stays.  In light alone the " \
        "aimed feed that misses outshines the glow %.0f to 1 (smallest l), %.0f to %.0f to 1 (largest, with " \
        "charges); all kinds together, the glow wins by %.1f and %.0f to 1" % (
            max(map(abs, res)), *drown, 1 / .46, 1 / .10)


def h7(mut=False):
    n = 15800; U = n ** 2 * 137.036 / 8                                # n^2 hbar c/(8 alpha r_h), the lines' own energy
    # first law at a fixed face: E = E0 + U, E0 ~ S^(2/3), U ~ S^(-1/3) on our plane; and the charged hole of the books
    S, q = sp.symbols("S q", positive=True); T = lambda e: sp.diff(e, S)
    books = sp.simplify(T(S ** sp.Rational(2, 3) + q ** 2 * S ** sp.Rational(-2, 3)) / T(S ** sp.Rational(2, 3)))
    ok = sp.simplify(books - (1 - q ** 2 / S ** sp.Rational(4, 3))) == 0                            # k = 1 - q^2/r^4
    dk = U / (2 * E) if not mut else U / 2; cold = n * math.sqrt(2 * E / U)
    base = n / (48 * PI)
    return ok and dk < 1e-17 and cold > 1e12, \
        "15,800 charges: lines hold %.2f J, k = 1 - %.0e.  For k = 0 it would take %.0e of them.  What changes is the " \
        "power: %.0f a clock for one kind a line and %.0f for 12 (READ %.0f and %.0f), against 0.13 without" % (
            U * HBARC / RB, dk, cold, base, 12 * base, P["1 kind a line"], P["12 kinds a line"])


def h8(mut=False):
    # there at once.  A: empty on the falling observers' slice, p = r, dp/du = -(1 - 1/r).  B: at rest, p = proper length
    g = 1 - 1 / r if not mut else 1 - 1 / (2 * r)                             # mutant: the way out never stands still
    A = sp.diff(g, r) ** 2 - 2 * g * sp.diff(g, r, 2); h = x / sp.sqrt(1 + x ** 2)
    B = sp.simplify(sp.diff(h, x) ** 2 - 2 * h * sp.diff(h, x, 2))
    a, b = sp.lambdify(r, A), sp.lambdify(x, B); at = [float(A.subs(r, 1)), float(B.subs(x, 0))]
    top = max(b(v) for v in np.linspace(.001, 3, 3000)); tA = float(sp.nsolve(A - .99, r, 1.05)) if not mut else 2
    age = -tA - math.log(tA - 1)
    half = float(sp.nsolve(A - .5, r, 1.6)) if not mut else 2; ah = -half - math.log(half - 1)
    du = lambda v: math.sqrt(1 + v * v) / v
    more = quad(lambda v: (b(v) - 1) * du(v), 1e-6, 1)[0] + quad(lambda v: b(v) * du(v), 1, np.inf)[0]
    return at == [1, 1] and age - ah < 4, \
        "full glow at the face in both.  A: from half to 99 in 100 within %.1f clocks, never above 1.  B: at most " \
        "%.2f times the steady glow, once.  Beyond a glow that starts at once, B gives off %.3f of a quantum's " \
        "energy a kind" % (
            age - ah, top, more / (48 * PI))


def h9(mut=False):
    # weight E at rest at proper distance d from its own face, all quiet; then it falls as light.  Rays before: p = u
    d = 1 / RL5; r0 = 1 + d * d / 2; F = lambda v: 3 / v ** 4 - 2 / v ** 6; t = sp.symbols("t")
    p = t / d if not mut else -sp.exp(-t); q = sp.diff(p, t, 2) / sp.diff(p, t)      # mutant: falling already
    before = float(-2 * (sp.diff(q, t) - q ** 2 / 2)); after = F(r0)
    late = -1 - .5 * math.log(d * d / 4)                                                                    # -r*(r0)
    return before == 0 and abs(after - 1) < 1e-9 and 20 < late < 22, \
        "nothing while it rests; the full glow (%.6f) from the first ray after it is let go.  At d = l5 those outside " \
        "see that %.0f clocks late" % (after, late)


def h10(mut=False):
    # any history of the pull k(u): p' = exp(-int k), F = (k^2 + 2 k')/(48 pi): no question about the end of time in it
    k = sp.Function("k")(u); s = sp.Function("s")(u); p1 = sp.exp(-s)
    S = (sp.diff(p1, u, 2) / p1 - sp.Rational(3, 2) * (sp.diff(p1, u) / p1) ** 2).subs(sp.diff(s, u, 2), sp.diff(k, u))
    S = S.subs(sp.diff(s, u), k); F = sp.expand(-S / (24 * sp.pi) * 48 * sp.pi)
    ok = sp.simplify(F - (k ** 2 + (2 if not mut else 0) * sp.diff(k, u))) == 0
    T, w = 40., .5; kk = lambda v: .5 * (math.tanh(v / w) - math.tanh((v - T) / w))
    tot = quad(lambda v: kk(v) ** 2, -20, T + 20, points=[0, T], limit=400)[0]
    per = [WRITES[n] / (48 * PI) for n in WRITES]
    return ok and abs(tot - T) < 1, \
        "F = (k^2 + 2k')/(48 pi), exact: a pull that begins and ends gives %.1f/(48 pi) for %.0f clocks, and the two " \
        "ends cancel.  Over a write: %.1e to %.1e quanta's energy a kind, or %.0e to %.0e E" % (
            tot, T, min(per), max(per), min(per) / E, max(per) / E)


SHAPES = {"one face": (y / (1 + y), 0), "cold bounce w .6": (y ** 3 / ((1 + y) * (1 + y * y)), .64),
          "slow inside w .6": (y ** 3 / ((1 + y) * (160 + y * y)), .64),
          "cold room w .6": (y ** 2 / (1 + y + y * y), .64),
          "the law": (y * y / ((y + sp.Rational(1, 2)) ** 2 + sp.Rational(1, 4)), .5)}


def h11(mut=False):
    # k = 0, made at one moment.  By parts: energy out = (1/12pi) int (d sqrt(g)/dx)^2 dx, dp/du = -g.  y = R2 - face's
    res = {}
    for n, (f, x2) in SHAPES.items():
        for start, g in (("front", f / 2), ("falling", f / (1 + sp.sqrt(1 - f)))):
            q = sp.lambdify(y, sp.diff(g, y) ** (2 if not mut else 1) / (2 * g) * sp.sqrt(y + x2), "math")
            res[n, start] = sum(quad(lambda t: q(t * t) * 2 * t, a, b, limit=200)[0]
                                for a, b in ((1e-6, .1), (.1, 1), (1, 5), (5, 300))) / (12 * PI)
    v = list(res.values()); lanes = 12 * 15800
    return abs(res["one face", "front"] - 1 / 128) < 1e-5 and max(v) < .02, \
        "given off on our side, once, in quanta's energy a kind: %s.  That is %.0e E at the most; with 190,000 kinds " \
        "along lines %.0e E" % ("; ".join("%s %.4f to %.4f" % (n, res[n, "front"], res[n, "falling"]) for n in SHAPES),
                          max(v) / E, max(v) * lanes / E)


def h12(mut=False):
    # (1) a cold face a x^2 that moves out at rate s: rays x' = a x^2/2 - s part as exp(sqrt(2 a s) t)
    a, s = 4., 1e-4; X = math.sqrt(2 * s / a); h = .05; z = X * (1 + 1e-6); z0 = z - X
    for _ in range(int(200 / h)):
        d = lambda q: a * q * q / 2 - (s if not mut else 0); m_ = z + h / 2 * d(z); z += h * d(m_)
    rate = math.log(max(z - X, 1e-300) / z0) / 200; ok = abs(rate / math.sqrt(2 * a * s) - 1) < .01
    # (2) the law's mouth grown through one write: r = sqrt(m/2), a = 2/r^2
    law = {n: math.sqrt(2 * 4 * .5 / math.sqrt(2) / T) for n, T in WRITES.items()}
    # (3) the one face, throat fixed, fed a share D of E: f = 1 - (1 + D)/(1 + x^2)
    D = sp.symbols("D", positive=True); f = 1 - (1 + D) / (1 + x ** 2)
    k = sp.simplify(sp.diff(f, x).subs(x, sp.sqrt(D)) / 2); ok = ok and sp.simplify(k - sp.sqrt(D) / (1 + D)) == 0
    one = math.sqrt(1.09 / E)
    # (4) a pull k over a write: fewer than one quantum while k T < 1
    return bool(ok), \
        "moving at rate s it glows as k = sqrt(2as) (%.5f against %.5f): the law's mouth, grown in one write, k = " \
        "%.0e to %.0e, %.2f of a quantum's energy a kind over its last doubling.  The one face, fed at a fixed " \
        "throat: k = %s, and one quantum of README makes it %.0e.  Quiet for a write means k below %.0e to %.0e" % (
            rate, math.sqrt(2 * a * s), min(law.values()), max(law.values()), 4 * math.sqrt(2) / (48 * PI), k, one,
            1 / max(WRITES.values()), 1 / min(WRITES.values()))


def h13(mut=False):
    clock = {"small l": RS / C, "1 kind a line": RB / C, "12 kinds a line": RB / C}
    write = {"small l": (11 * 60, 14 * 60), "1 kind a line": (163, 213), "12 kinds a line": (26, 33)}           # READ, s
    pw = 2 if not mut else -1; txt, ok, need = [], True, []
    for n, p in P.items():
        life = E / (p * pw) * clock[n]                                     # E ~ r^2, power ~ 1/r^2: E/(2P)
        ok = ok and 0 < life < write[n][0]; txt.append("%s %.3g s against %d to %d s" % (n, life, *write[n]))
        need.append(math.sqrt(abs(life) / write[n][1]))
    return ok, "one life against a write: %s.  To close within a write needs k of %.2f to %.2f at the least; to leave " \
        "a way out needs k below 2e-25 (READ, 742).  Nothing is both" % ("; ".join(txt), min(need), max(need))


def h14(mut=False):
    # waves that never get shorter than about 1/L (to a faller), on a flow that passes their speed at x = 0 with slope 1
    n, Lx, L, D = 4096, 160., 15., .4; dx = Lx / n; xx = (np.arange(n) - n / 2) * dx; k = 2 * PI * np.fft.fftfreq(n, dx)
    v = -1 + D * np.tanh(xx / D * (.5 if mut else 1)) + 2 * D * (.5 - .5 * np.tanh((xx + 45) / 2))
    om = L * np.tanh(k / L)
    phi = np.where(k > 0, np.exp(-((k - 1.1) / .16) ** 2 / 2), 0) * np.exp(-1j * k * (32 + Lx / 2))
    w = om - (1 - D) * k; wt = np.where(k > 0, k * abs(phi) ** 2, 0)
    th = float((wt / (np.exp(np.clip(2 * PI * np.where(k > 0, w, 1), 1e-9, 500)) - 1)).sum() / wt.sum())
    half = .02; ph = np.exp(1j * om * half / 2); start = float((k * abs(phi) ** 2).sum())
    rhs = lambda q: v * np.fft.ifft(1j * k * np.fft.fft(q))                                           # backwards in time
    for _ in range(int(125 / half)):
        q = np.fft.ifft(phi * ph); a = rhs(q)
        b = rhs(q + half / 2 * a); c = rhs(q + half / 2 * b); d = rhs(q + half * c)
        phi = np.fft.fft(q + half / 6 * (a + 2 * b + 2 * c + d)) * ph
    nm = k * abs(phi) ** 2; got = float(-nm[k < 0].sum() / nm.sum()); hi = float(nm[abs(k) > L / 2].sum() / nm.sum())
    return bool(abs(got / th - 1) < .05 and abs(nm.sum() / start - 1) < .01), \
        "smallest length 1/15 of the mouth: %.4f quanta in the packet, the glow's rule says %.4f (ratio %.3f).  All " \
        "of it (%.2f) came from waves near the smallest length, that never were at the face" % (got, th, got / th, hi)


def h15(mut=False):
    acc = {"swing": (1.1e11) ** 2 * RS, "charged": (1.0e11) ** 2 * RB / 3}
    rows = {"the bulk's bend, r_h/l": RS / .667e-9, "one quantum leaves, 1/E": .5 / E,
            "count jitters, 1/sqrt N": 1 / math.sqrt(N), "the feed about it, P/E": P["12 kinds a line"] / E,
            "its swing, against its pull": max(acc["swing"] * RS, acc["charged"] * RB) / C ** 2,
            "spin of random light": E / (2.8e27) ** 2, "its charges": 15800 ** 2 * 137.036 / 8 / 2 / E}
    if mut:
        rows["count jitters, 1/sqrt N"] = math.sqrt(N) / E ** .5
    top = max(rows, key=rows.get)
    return rows[top] < 2e-8, "k is that of a still empty hole to %.0e (%s).  The rest: %s" % (
        rows[top], top, "; ".join("%s %.0e" % (a, b) for a, b in rows.items() if a != top))


def h16(mut=False):
    # a seam closed in time tau stirs about c1/tau a kind, c1 from 0.01 to 0.1 (estimate), in all kinds up to 1/tau
    t = []
    for c1 in (.01, .1):
        light = (E / (2 * c1)) ** (1 / 3 if not mut else 1); bulk = (E / (5 / 3 * c1)) ** (1 / 4)      # mutant: 1 kind
        t.append((RL5 / light, RL5 / bulk, 1 / bulk))
    return t[1][2] < 1e-6 and .1 < t[0][0] < 1, \
        "light on our plane alone: an opening in under %.2f to %.2f l5/c costs more than E; with the bulk's own waves " \
        "in under %.0f to %.0f l5/c, %.0e of a clock" % (t[0][0], t[1][0], t[0][1], t[1][1], t[1][2])


CHECKS = [("H%d" % i, fn) for i, fn in enumerate((h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15,
                                                  h16), 1)]


def main():
    mut = "--mutants" in sys.argv; bad = 0
    for n, fn in CHECKS:
        ok, note = fn(mut)
        bad += ok if mut else not ok
        print(n, ("NOT CAUGHT" if ok else "caught") if mut else "%s  %s" % ("ok " if ok else "BAD", note), flush=True)
    print("%s: %d of %d" % ("mutants caught" if mut else "selftest", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
