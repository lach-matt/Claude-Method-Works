#!/usr/bin/env python3
"""INSTANT-830: the hole in the middle as the README itself, for an instant (items 830 to 834).  Own code; numpy.

Units: c (the hole's radius) = 1, light 1, hbar 1; a clock is c over light's speed.  Five dimensions round the planes.
E = 3 pi c^2/(8 G5) and N ln2 = pi^2 c^3/(2 G5), so E c = 3 N ln2/(4 pi) at both ends of the window.
exact:    P1's size law, P2 (given its READ theorem), P3, P4's bound, P7, P9 to P13, P15 to P17, P18's three
          directions, P19's laws (one light cone, carriers without rest mass)
computed: P1's sums, P4's shares, P5 (a round plain wave in five dimensions with its own pull; stand-in for
          gravity's), P6, P8, P14, P18's tail, P19's amounts
READ:     N = 2.5e28; c = 1.52e9 l5 = 8.5e-18 or 2.1e-16 m; writes 4e19 and 9e20 (charge on the lines), 9.3e28 clocks;
          quanta 4.0e27 at colour 1.035; tracks in a throat c wide 1.4e9 to 2.1e9, 5.4e7 to 8.1e7; the README's
          15,800 lines; a turning place b wide costs 4 E (b/c)^2 below nought (TURN-823, FACE-793); glow 6.4e-29 E
          or up to 4e-29 E a clock;
          E = 1.54e19, 6.1e17 J; the ceilings pi R E (1802.07184, conformal fields) and 2 pi R E (0804.2182,
          2409.14408); the count bound of 1606.02297
assumed:  Einstein's law in the bulk; round shapes; flat space for the loose waves; thin shells
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or no argument (both).
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import j1, jv, spherical_jn, spherical_yn

PI, LN2 = math.pi, math.log(2)
N = 2.5e28
S = N * LN2                                                                          # nats
E = 3 * S / (4 * PI)                                                                 # E c / hbar
CL5, WRITE, LONG, JOULE = 1.52e9, (4e19, 9e20), 9.3e28, (1.54e19, 6.1e17)
SEC, TRACKS, GLOW = (8.5e-18 / 2.998e8, 2.1e-16 / 2.998e8), (2.1e9, 8.1e7), (6.4e-29, 4e-29)
QUANTA, COLOUR = 4.0e27, 1.035


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def dens(d, swings):
    """warm loose waves in d directions: energy = dens x room x T^(d + 1)"""
    sph = 2 * PI ** (d / 2) / math.gamma(d / 2)
    return swings * math.gamma(d + 1) * float(mp.zeta(d + 1)) * sph / (2 * PI) ** d


def gas(d, swings, R=1.0, en=E):
    """most bits of loose waves in a ball of radius R with energy en"""
    ball = 2 * PI ** (d / 2) / math.gamma(d / 2) / d * R**d
    return (d + 1) / d * en / (en / (dens(d, swings) * ball)) ** (1 / (d + 1)) / LN2


# ---------------------------------------------------------------------------------------------- 1. one thing, one energy
def p1(mut=False):
    """loose waves in the hole's size, with E"""
    g = (2, 5, 20) if not mut else (1, 1, 1)
    L, B, W = gas(3, g[0]), gas(4, g[1]), gas(7, g[2])
    x = np.linspace(0, 1, 20001)[1:] ** 4                                            # own road: add up dE/T from nought
    T = (x * E / (dens(3, 2) * 4 * PI / 3)) ** 0.25
    road = (float(np.trapezoid(E / T, x)) + E * x[0] / T[0] * 4 / 3) / LN2
    size = ((N / L) ** (4 / 3), (N / B) ** (5 / 4))
    kinds = ((N / L) ** 4, (N / B) ** 5)
    ok = near(L, 1.3e21, .03) and near(B, 3.4e22, .02) and near(road, L, 1e-3) and near(gas(3, 2, size[0]), N, 1e-9)
    return ok, "light %.2e bits, %.1e of N; the bulk's waves (5 swings, 4 directions) %.2e, %.1e; if eight dimensions " \
        "counted (20 swings) %.0e of N.  All N as light with E ask a ball %.1e c wide, as the bulk's waves %.1e c; or " \
        "%.0e, %.0e times as many swings" % (L, L / N, B, B / N, W / N, *size, *kinds)


def p2(mut=False):
    """the ceiling that doesn't ask what the light is"""
    er = E if not mut else S / (2 * PI)                                              # (a hole of four dimensions)
    ball, any_ = PI * er / S, 2 * PI * er / S
    r = np.linspace(0, 1, 101)                                                       # the rule's weight over the ball
    top = (2 * PI * (1 - r**2) / 2).max()
    ok = near(ball, 0.75, 1e-12) and near(any_, 1.5, 1e-12) and near(top, PI, 1e-12)
    return ok, "a ball of radius c with E, flat: light, however many kinds, at most %.2f N, so it wants %.2f c; any " \
        "field at most %.2f N, so %.2f c would do: that rule alone doesn't ask for a hole" % (ball, 1 / ball, any_,
                                                                                             1 / any_)


def p3(mut=False):
    """only the whole is a hole with all its lines"""
    room = lambda x: x ** (1.5 if not mut else 2 / 3)                                # room of a hole of x E, in N
    two, thousand = 2 * room(.5), 1000 * room(1e-3)
    L = 10.0                                                                        # a hole drawn out to a rod, L c long
    rho = 3 * PI / (4 * L)
    rod = PI * rho**2 * L / (PI**2 / 2)
    ok = near(two, 0.7071, 1e-3) and near(thousand, 0.0316, 1e-2) and near(rod * L, 9 * PI / 8, 1e-9)
    return ok, "a hole of x E has room for x^1.5 N lines, x of them come with it: 2 holes hold %.2f N, 1,000 hold " \
        "%.3f N; drawn out to a rod of length L c: %.2f/L of N.  A string's count goes as its energy and would fill " \
        "it at a grain of %.2f c" % (two, thousand, rod * L, (4 * PI / 3) / (2 * PI * math.sqrt(2)))


# --------------------------------------------------------------------------------------- 2. how it gets so tight
def conc(kc, d, l=0, n=24):
    """the largest parts of a wave with no colour over kc that can lie within radius 1 at one moment"""
    x, w = np.polynomial.legendre.leggauss(n)
    r, wr = (x + 1) / 2, w / 2
    k, wk = kc * r, kc * wr
    J = jv(l + (d - 2) / 2, np.outer(k, r))
    return np.linalg.svd(np.sqrt(np.outer(k * wk, r * wr)) * J, compute_uv=False) ** 2


def p4(mut=False):
    """one line's wave, and what tying the lines together can't do"""
    one = E / N
    wave, q = 2 * PI / one, 2 * PI / COLOUR
    k = one if not mut else 2 * PI * one
    a3, a4, b3, b4 = conc(k, 3)[0], conc(k, 4)[0], conc(COLOUR, 3)[0], conc(COLOUR, 4)[0]
    low = (4 * PI / 3) ** 2 * one**3 / (2 * PI) ** 3                                 # the law for long waves
    rng = np.random.default_rng(1)
    ev = np.concatenate([conc(COLOUR, 3, l)[:3] for l in (0, 1)])                    # any tied state of three quanta
    worst = 0.0
    for _ in range(200):
        psi = rng.normal(size=(6, 6, 6)) + 1j * rng.normal(size=(6, 6, 6))
        P = np.abs(psi) ** 2 / np.linalg.norm(psi) ** 2
        worst = max(worst, sum(P.sum(axis=tuple(j for j in range(3) if j != i)) @ ev for i in range(3)) / 3)
    tm = float(mp.findroot(lambda z: mp.diff(lambda y: y * mp.sqrt(PI / (2 * y)) * mp.besselj(1.5, y), z), 2.74))
    ok = near(wave, 8 * PI**2 / (3 * LN2), 1e-12) and near(a3, low, 2e-2) and a3 < 4e-4 and worst <= ev.max() + 1e-12
    return ok, "a line of E/N has a wave of %.2f c, a quantum of the README (colour 1.035) one of %.1f c.  Of waves " \
        "no shorter than that at most %.1e (light), %.1e (bulk) lies within c at once; at colour 1.035 %.3f, %.3f.  " \
        "Tied together in any way: no more (200 tied states).  One quantum a line, shut into c: %.1f E" \
        % (wave, q, a3, a4, b3, b4, tm / one)


def fall(w, n=500, shape=0, pull=True, stop=0.2):
    """a round burst of width w and whole weight E falls in, with its own pull; far clock, staggered grid"""
    r0 = max(8.0, 5 * w)                                                             # begins well off the middle
    R = r0 + 5 * w
    h = R / n
    f = np.arange(n + 1) * h
    c = (f[1:] + f[:-1]) / 2
    vol = (f[1:] ** 4 - f[:-1] ** 4) / 4
    pr = (lambda x: np.exp(-((x - r0) / w) ** 2)) if shape == 0 else \
        (lambda x: (x - r0) / w * np.exp(-((x - r0) / w) ** 2))
    e = 1e-4 * w
    dp = lambda x: (pr(x + e) - pr(x - e)) / (2 * e)
    Pi = dp(c) / c**1.5
    Phi = np.zeros(n + 1)
    Phi[1:] = dp(f[1:]) / f[1:] ** 1.5 - 1.5 * pr(f[1:]) / f[1:] ** 2.5

    def bent(Phi, Pi, k):
        T = k * (0.5 * (Phi[1:] ** 2 + Phi[:-1] ** 2) + Pi**2)
        I = np.concatenate([[0], np.cumsum(c * T * h)])
        M = np.concatenate([[0], np.cumsum(T * np.exp((I[1:] + I[:-1]) / 2) * vol)]) * np.exp(-I)
        A = np.ones(n + 1)
        A[1:] = 1 - M[1:] / f[1:] ** 2
        return M, A, np.exp(I - I[-1])
    lo, hi = 1e-6, 1e3
    for _ in range(50):
        k = math.sqrt(lo * hi)
        with np.errstate(over="ignore", invalid="ignore"):
            much = not bent(Phi, Pi, k)[0][-1] <= 1                                  # (too strong a field overflows)
        lo, hi = (lo, k) if much else (k, hi)

    def rate(Phi, Pi):
        M, A, g = bent(Phi, Pi, k)
        Ag = A * g if pull else np.ones(n + 1)
        X = Ag * Phi
        Y = (Ag[1:] + Ag[:-1]) / 2 * Pi
        a = np.zeros(n + 1)
        a[1:-1] = (Y[1:] - Y[:-1]) / h
        a[-1] = -(Phi[-1] - Phi[-2]) / h
        return a, (f[1:] ** 3 * X[1:] - f[:-1] ** 3 * X[:-1]) / vol, (A if pull else np.ones(n + 1)), M
    t, dt, best, got = 0.0, 0.4 * h, 1.0, 0.0
    while t < r0 + 5 + 2 * w:
        a1, b1, A, M = rate(Phi, Pi)
        i = int(np.argmin(A))
        if A[i] < best:
            best, got = float(A[i]), float(M[i])
        if best < stop:
            return True, best, got
        a2, b2 = rate(Phi + dt / 2 * a1, Pi + dt / 2 * b1)[:2]
        a3, b3 = rate(Phi + dt / 2 * a2, Pi + dt / 2 * b2)[:2]
        a4, b4 = rate(Phi + dt * a3, Pi + dt * b3)[:2]
        Phi, Pi = Phi + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4), Pi + dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        t += dt
    return False, best, got


def p5(mut=False):
    """does the pull of all of them close a hole, and for which waves"""
    out = []
    for shape, mean, lo, hi in ((0, math.sqrt(PI / 2), 1.2, 2.4), (1, 1.880, 1.6, 3.2)):  # mean colour x width
        for _ in range(6):
            w = (lo + hi) / 2
            lo, hi = (w, hi) if fall(w, shape=shape, pull=not mut)[0] else (lo, w)
        out.append(mean / ((lo + hi) / 2))
    mine = fall(math.sqrt(PI / 2) / COLOUR, 900, pull=not mut, stop=0.10)
    long_ = fall(math.sqrt(PI / 2) / (E / N), 500, pull=not mut)
    blue = fall(math.sqrt(PI / 2) / 4, 900, pull=not mut, stop=0.10)
    ok = 0.6 < out[0] < 0.8 and 0.75 < out[1] < 0.95 and mine[0] and blue[0] and not long_[0]
    return ok, "a round burst that weighs E closes a hole if its quanta have a mean colour over %.2f or %.2f (two " \
        "shapes).  At 1.035 it closes, with %.2f of E in it at first (0.8 later, on a " \
        "finer grid), at 4 with %.2f; at E/N (0.166) it runs through and out, never over %.3f of what a hole " \
        "asks" % (*out, mine[2], blue[2], 1 - long_[1])


def p6(mut=False):
    """but a burst in few swings has no room for the lines"""
    bits = lambda n, K: (K * math.log1p(n / K) + n * math.log1p(K / n)) / LN2       # free quanta, n in K swings
    few = [bits(QUANTA, K) if not mut else QUANTA for K in (10, 100)]
    lo, hi = 1e26, 1e33
    for _ in range(200):
        K = math.sqrt(lo * hi)
        lo, hi = (K, hi) if bits(QUANTA, K) < N else (lo, K)
    ok = 500 < few[0] < 1.5e3 and few[1] < 1e4 and 1e28 < K < 1e30
    return ok, "4.0e27 quanta in 10 or 100 swings can be told apart in %.0f or %.0f bits; for N they have to be " \
        "spread over %.1e swings, %.3f in each" % (*few, K, QUANTA / K)


# ----------------------------------------------------------------------------------------------- 3. an instant
def p7(mut=False):
    """the least times"""
    whole, turn = 1 / E, PI / (2 * E)
    line = PI / (2 * E / N) if not mut else PI / (2 * E)
    tracks = 3 * S**2 / (PI * E)                                                     # one track: S^2 = pi E T/3
    face = 4 * S                                                                     # the face's area over G5
    need = [T * q for T, q in zip(WRITE, TRACKS)]
    mid, even = S / (2 * PI * E / 4), S / (2 * PI * E / 6)                           # 1606.02297: weight t(T - t)/T
    ok = near(line, 2 * PI**2 / (3 * LN2), 1e-12) and near(tracks, face, 1e-12) and near(mid, 8 / 3, 1e-12) \
        and near(even, 4, 1e-12) and all(0.8 < x / tracks < 1.6 for x in need)
    return ok, "by energy alone %.1e clocks, to turn into its opposite %.1e; a line with its own share %.2f; all N " \
        "past a place with E at least %.2f to %.0f; clocks x tracks = 4 N ln2 = %.2e, just the patches of the face " \
        "(the writes: %.1e, %.1e); the whole's phase turns over %.1e times a clock; the hole mixes its bits in %.0f" \
        % (whole, turn, line, mid, even, tracks, *need, E / PI, math.log(S))


def p8(mut=False):
    """the record's case (162, 163, 432): E there from the opening, its state set in the write, then let go"""
    lost = [g * T for g, T in zip(GLOW, WRITE)]                                      # what the glow takes meanwhile
    bring = [100 * 4 * S / q for q in TRACKS]                                        # clocks for bits that bring E/100
    line = [T / N for T in (*WRITE, LONG)]                                           # clocks a line takes
    swings = (2, 5) if not mut else (1, 1)
    a3 = dens(3, swings[0]) / 4 * 4 * PI * 2**2                                               # light's power over T^4
    a4 = dens(4, swings[1]) * 2 / (3 * PI) * 2 * PI**2 * 2**3                              # the bulk's waves over T^5
    light = (0.75 * S) ** 4 / (E**3 * a3)                                            # all N with just E
    bulk = (0.8 * S) ** 5 / (E**4 * a4)
    stroke = 3.0
    dear = ((light / stroke) ** (1 / 3), (bulk / stroke) ** 0.25)                    # energy for all N in one stroke
    part = ((stroke / light) ** 0.25, (stroke / bulk) ** 0.2)                        # or the part that E takes out
    ok = max(lost) < 1e-7 and near(light, 4.9e28, .03) and near(bulk, 3.3e28, .05) and 20 < light * SEC[0] / 60 < 26
    return ok, "a hole from the opening on (gate nought).  Its glow takes %.0e, %.0e of E in the shortest writes; " \
        "bits whose motion brings no more than E/100 take %.1e, %.1e clocks (%.0e, %.2f s).  A line takes " \
        "%.0e, %.0e, %.1f clocks, the last 30 lines %.0e, %.0e, %.0f; short of m lines an unfinished README " \
        "passes for the whole one in 1 of 2^m.  Let go with " \
        "just E: as light %.1e clocks, %.0f min and %.1f h, as the bulk's waves %.1e; in 3 clocks %.0e, %.0e of the " \
        "lines, or all of them for %.0e E, %.0e E" % (*lost, *bring, *(
            b * s for b, s in zip(bring, SEC)), *line, *(30 * x for x in line), light, light *
                                                      SEC[0] / 60, light * SEC[1] / 3600, bulk, *part, *dear)


def p9(mut=False):
    """beside it, part by part"""
    rows, ok = [], True
    for T, J in zip(WRITE, JOULE):
        x = 2 / T                                                                    # there for two clocks: in and out
        own = math.sqrt(x) * CL5                                                     # radius of a hole of x E, in l5
        room = x**1.5 / x if not mut else 1.0                                        # room of its own hole / its lines
        loose = gas(4, 5, 1.0, x * E) / (x * N)
        ok = ok and own < 1 and near(room, math.sqrt(x), 1e-9) and loose < 0.05 and x < 1e-18
        rows.append((x, x * J, x * N, x * QUANTA, own, room, loose))
    f = "%.1e of E (%.1e J), %.1e lines, %.0e quanta; its own hole %.2f l5 wide, with room for %.1e of its lines; " \
        "loose waves in size c for %.0e"
    return ok, "in the middle at once: small " + f % rows[0] + "; large " + f % rows[1]


def p10(mut=False):
    """beside it, growing from nought: what can hold the part x of E at the size c"""
    x, m, R, g = sp.symbols("x m R g", positive=True)
    sig = 3 * (1 - sp.sqrt(1 - m / R**2)) / R                                        # x 1/(8 pi G5)
    p = -sp.diff(sig * R**3, R) / (3 * R**2)                                         # the skin's work at one weight
    push = sp.simplify((p / sig).subs({m: x, R: 1}).subs(x, 1 - g**2))
    want = ((1 + g**2) / g - 2) / (3 * (1 - g))
    light = [1 - s**2 for s in sp.solve(sp.Eq(want, sp.Rational(1, 3)), g) if s < 1]
    most = [1 - s**2 for s in sp.solve(sp.Eq(want, 1 if not mut else 2), g) if s < 1]
    ball = 1 - sp.solve(2 * g - 1, g)[0] ** 2                                        # even density: clocks stop inside
    ok = sp.simplify(push - want) == 0 and light == [sp.Rational(3, 4)] and most == [sp.Rational(15, 16)] \
        and ball == sp.Rational(3, 4)
    return ok, "a skin at radius c: light running round holds itself at %s of E and nowhere else; a push no greater " \
        "than the weight bears %s of E at the most; a filled ball %s.  Beyond that it must fall in" % (
            light[0], most[0], ball)


def p11(mut=False):
    """clocks, order and price"""
    t = np.linspace(0, 1, 200001)
    own = float(np.trapezoid(np.sqrt(1 - t), t))                                     # its clock at c while it fills up
    inside = float(np.trapezoid(t[:-1] / np.sqrt(1 - t[:-1] ** 2), t[:-1]))          # a fall from rest at the face
    s = t[1:-1]                                                                      # let fall from rest far off
    meet = float(np.trapezoid(s * (1 - 1 / s) / (1 - 1 / s**2) if not mut else s, s))
    ahead = max((x ** (2 / 3) - x, x) for x in np.linspace(0, 1, 27001))
    crest = [T / 3 for T in WRITE]
    ok = near(own, 2 / 3, 1e-4) and near(inside, 1, 5e-3) and near(meet, LN2 - 0.5, 1e-3) \
        and near(ahead[0], 4 / 27, 1e-6)
    return ok, "inside a hole each part is at the middle within %.2f of its own clocks, and two parts let go over " \
        "%.3f clocks apart never meet there; held at c while it fills evenly its own clock counts %.3f of the " \
        "write; grown " \
        "from nought as a hole, the energy runs ahead of the lines, by %.3f E at %.2f; all out in 3 clocks with its " \
        "crests kept costs %.0e, %.0e E" % (inside, meet, own, *ahead, *crest)


def p12(mut=False):
    """whole at one stroke whose moment isn't settled, beside part by part (740, 752, 833)"""
    M, q = 40, 3                                                                     # moments, quanta
    whole = np.zeros((M,) * q)
    for i in range(M):
        whole[(i,) * q] = 1 / math.sqrt(M)                                           # all at one moment, moment open
    parts = np.full((M,) * q, M ** (-q / 2))                                         # each at a moment of its own

    def look(psi):
        P = np.abs(psi) ** 2
        one = [P.sum(axis=tuple(j for j in range(q) if j != i)) for i in range(q)]
        return np.array(one), P[7, 7, 7]
    a, b = look(parts), look(whole if not mut else parts)
    ok = np.allclose(a[0], b[0]) and near(a[0][0, 7], 1 / M, 1e-9) and near(b[1] / a[1], M ** (q - 1), 1e-6)
    return ok, "3 quanta, 40 moments: every question about one part alone has the same answer (at the middle %.4f, " \
        "%.4f); all three there together %.1e against %.4f: all or nothing" % (a[0][0, 7], b[0][0, 7], a[1], b[1])


# ------------------------------------------------------------------------------------------------- 4. the signs
def p13(mut=False):
    """through an empty point: (d - 1) quarter turns, for any shape, spin 1 and 2 as well"""
    rows, ok = [], True
    x, w = np.polynomial.legendre.leggauss(3000)
    amp = lambda c: 2.0 + 0.7 * c - 0.4 * c * c + 0.2 * c**3                         # nowhere nought at the poles
    for d in (2, 3, 4, 7):
        def field(kr):                                                               # along the axis
            if d == 2:
                th = np.cos(np.linspace(0, 2 * PI, 6001)[:-1])
                return np.mean(np.exp(1j * kr * th) * amp(th)) * 2 * PI
            return np.sum(w * (1 - x * x) ** ((d - 3) / 2) * np.exp(1j * kr * x) * amp(x))
        kr = np.linspace(700, 720, 401)
        y = np.array([field(k) for k in kr]) * kr ** ((d - 1) / 2)
        out, in_ = np.linalg.lstsq(np.stack([np.exp(1j * kr), np.exp(-1j * kr)], axis=1), y, rcond=None)[0]
        turn = (-np.angle((out / amp(1.0)) / (in_ / amp(-1.0))) / (PI / 2)) % 4      # in quarters, modulo a whole turn
        want = ((d - 1) if not mut else d) % 4
        ok = ok and abs((turn - want + 2) % 4 - 2) < 0.02
        rows.append("%d: %.2f" % (d, turn))
    k = np.array([0.3, -0.5, 0.81])                                                 # light, gravity: a handed slant wave
    k /= np.linalg.norm(k)
    e1 = np.cross(k, [0, 0, 1.0])
    e1 /= np.linalg.norm(e1)
    e = (e1 + 1j * np.cross(k, e1)) / math.sqrt(2)
    hand = lambda v: float((1j * np.cross(v, v.conj()) @ k).real)
    kept = near(hand(-e), hand(e), 1e-12) and abs(hand(e)) > .9
    return ok and kept, "quarter turns lost, by directions (whole turns left out): " + ", ".join(rows) + ": the " \
        "opposite sign in 3 and 7, a quarter off in 2 and 4.  Each part of a swing obeys the same law, so spin 1 and " \
        "spin 2 get the same, and the hand stays"


def throat(w, l):
    """a tube's waist of radius c: part over, part home, both waves; l = 0 plain, l = 1 light"""
    V = (lambda x: 1 / (x * x + 1) ** 2) if l == 0 else (lambda x: l * (l + 1) / (x * x + 1))
    X = 60.0 / min(w, 1.0)

    def h(z, s):                                                                     # out (s = 1) or in (s = -1)
        H = 1j * s * spherical_jn(l, z) - spherical_yn(l, z)
        dH = 1j * s * spherical_jn(l, z, True) - spherical_yn(l, z, True)
        return z * H, w * (H + z * dH)
    sol = solve_ivp(lambda x, y: [y[1], (V(x) - w * w) * y[0]], (X, -X), h(w * X, 1), rtol=1e-9, atol=1e-11)
    a, b = sol.y[0, -1], -sol.y[1, -1]
    m = np.array([h(w * X, -1), h(w * X, 1)]).T
    cin, chome = np.linalg.solve(m, [a, b])
    fac = (-1j) ** l / (1j) ** l                                                     # to plain exp(-iwx), exp(+iwx)
    return abs(1 / cin) ** 2, abs(chome / cin) ** 2, fac / cin, fac * chome / cin


def p14(mut=False):
    """round a waist there is no point to pass through"""
    lo, mid, hi, pl = throat(E / N, 1), throat(COLOUR, 1), throat(12.0, 1), throat(12.0, 0)
    deg = lambda z: math.degrees(np.angle(z))
    point = -((-1) ** 1)                                                             # the empty point, l = 1: -(-1)^l
    want = 0.0 if not mut else 180.0
    ok = lo[0] < 1e-3 and near(lo[3].real, point, 2e-2) and hi[0] > 0.98 and abs(deg(hi[2]) - want) < 25 \
        and abs(deg(pl[2]) - want) < 10 and near(mid[0] + mid[1], 1, 1e-4)
    return ok, "light at a bare waist: a line of E/N %.0e over, the rest home as from an empty point, turned over; at " \
        "1.035 %.2f over; at 12 %.2f over, its phase %.0f degrees off, a plain wave's %.0f: no opposite sign" % (
            lo[0], mid[0], hi[0], deg(hi[2]), deg(pl[2]))


def p15(mut=False):
    """opposite points sewn: what the sewing does to a swing; and the very middle of a hole"""
    s = -1 if not mut else 1
    k, t = np.array([0, 0, 1.0]), np.array([1.0, 0, 0])
    e = np.array([1, 1j, 0]) / math.sqrt(2)
    # at P = -k the ray runs inward along k; it goes on from -P = k outward along k; swings go over by J = -1
    lit, grav = s * e, s * s * np.outer(e, e)
    f3 = np.column_stack([k, t, np.cross(k, t)])
    turn3 = np.linalg.det(f3 @ np.diag([1, s, s]) @ np.linalg.inv(f3))
    turn4 = np.linalg.det(np.diag([1.0, s, s, s]))
    r = sp.symbols("r", positive=True)
    f = -1 / r**2                                                                    # inside, close to r = 0
    V = f * (sp.Rational(3, 2) * sp.diff(f, r) / r + sp.Rational(3, 4) * f / r**2)    # plain wave, five dimensions
    star = sp.integrate(1 / f, r)
    nu = sp.sqrt(sp.simplify(V * star**2) + sp.Rational(1, 4))                       # V = (nu^2 - 1/4)/star^2
    quarters, plane = 2 * nu + 1, sp.limit(f / r**2 * star**2, r, 0)
    ok = np.allclose(lit, -e) and np.allclose(grav, np.outer(e, e)) and near(turn3, 1, 1e-9) and near(turn4, -1, 1e-9) \
        and quarters == 1 and plane == 0
    return ok, "sewn: light's swing goes over with the sign %+d, gravity's with %+d; the hand on our plane kept " \
        "(%+d), in the bulk's four directions turned (%+d).  At the very middle of a hole a plain wave loses %s " \
        "quarter; for " \
        "light on our plane the law has no edge there (%s), the sign is the rule one puts in" % (
            round((lit @ e.conj()).real), round(np.vdot(np.outer(e, e), grav).real), round(turn3), round(turn4),
            quarters, plane)


def p16(mut=False):
    """a sign common to one thing, and between two"""
    both = np.array([1, 0, 0, 1.0]) / math.sqrt(2)                                   # a quantum there or none, shared
    hands = np.array([0, 1, 1, 0.0]) / math.sqrt(2)                                  # one quantum, either hand, shared
    flip = np.kron(np.diag([1.0, -1.0]) if not mut else -np.eye(2), np.eye(2))       # -1 for each quantum there
    a, b = (flip @ both) @ both, (-hands) @ hands
    rho = lambda v: v.reshape(2, 2) @ v.reshape(2, 2).T
    alone = np.abs(rho(flip @ both) - rho(both)).max()
    ok = abs(a) < 1e-12 and near(abs(b), 1, 1e-12) and alone < 1e-12
    return ok, "shared as 'a quantum there or none', the -1 makes another state of the two (overlap %.0f) and leaves " \
        "the README alone as it was (change %.0f); shared as 'this hand or that', nothing (overlap %.0f)" % (
            abs(a), alone, abs(b))


def p17(mut=False):
    """what a skin going out leaves: the weight inside and outside it"""
    r, R, m = sp.symbols("r R m", positive=True)
    f = 1 - m / r**2
    ric = sp.simplify(sp.diff(f, r, 2) / 2 + sp.Rational(3, 2) * sp.diff(f, r) / r)  # empty outside at one weight only
    turn = sp.simplify(2 * (1 - f) / r**2 - sp.diff(f, r) / r)
    inner = sp.solve(sp.limit(r**2 * (1 - f), r, 0) if not mut else m - 1, m)        # a plain middle: which weight?
    flux = sp.simplify(sp.diff(r**3 * sp.diff(1 / r**2, r), r))                      # a line's count: the same all along
    ok = ric == 0 and turn == 0 and inner in ([], [0]) and flux == 0
    return ok, "round and empty has one weight only; with a plain middle that weight is nought.  So inside the skin " \
        "there is nothing, outside it all of E, wherever the skin is.  A line's count is the same all along it, and " \
        "'in' here is 'out' there"


# --------------------------------------------------------------------------------------------- 5. what is left behind
def p18(mut=False):
    """energy left within c after a round burst has gone through"""
    k = np.linspace(0, 80, 40001)[1:]
    dk = k[1] - k[0]
    r = np.linspace(0, 1, 21)[1:]
    amp = k**3 * np.exp(-k / 2)

    def left(t):                                                                     # the bulk's four directions
        e = 0.0
        for ri in r:
            z = k * ri
            pt = (amp * k * 2 * j1(z) / z * np.sin(k * t)).sum() * dk
            pr = (amp * k * 2 * jv(2, z) / z * np.cos(k * t)).sum() * dk
            e += (pt * pt + pr * pr) * ri**3
        return e
    fours = [left(t) / left(0) for t in (5, 10, 20)]
    fade = math.log(fours[1] / fours[2]) / LN2
    F = lambda x: np.where(np.abs(x) < 1, (1 - x * x) ** 4, 0.0)                     # three: r phi = F(t+r) - F(t-r)
    late = 2.5 if not mut else 1.5
    x = np.linspace(0.01, 1, 50)
    sharp = float(np.abs(F(late + x) - F(late - x)).max())
    ok = sharp == 0 and fours[2] < 1e-6 and fade > 6
    return ok, "in 3 directions nothing at all once a sharp burst is by (%.0f); in the bulk's 4 a tail: %.0e, %.0e, " \
        "%.0e of what was there after 5, 10, 20 clocks, falling as clocks^-%.0f" % (sharp, *fours, fade)


def p19(mut=False):
    """item 834: the sign's turn, the light's turn, and a README written as charge on the lines"""
    a, b, q, n, l = sp.symbols("a b q n l", positive=True)
    ray = sp.Matrix([1, sp.cos(a), sp.sin(a)])                                       # light at the angle a to a line
    met = sp.simplify((ray.T * sp.diag(b**2 / 2, -b**2 / 2, b**2 / 2) * ray)[0])     # what it meets of the line
    along = met.subs(a, 0)
    # a round place with q lines through it: what slants costs l(l + 1) - (q/2)^2 with l from q/2 up, spin gives q/2
    spin = q / 2 if not mut else 0
    track = sp.simplify((l * (l + 1) - (q / 2) ** 2 - spin).subs(l, q / 2))          # charge at its lowest
    light = 1 * (1 + 1)                                                              # light has no wave under l = 1
    rows = []
    for (lo, hi), s in zip(((1.4e9, 2.1e9), (5.4e7, 8.1e7)), SEC):
        need = 15800.0
        T = 4 * S / need                                                             # P7's law: clocks x tracks
        stroke = 4 * S / 3 / hi
        rows.append((math.sqrt(need / hi), math.sqrt(need / lo), 4 * need / hi, 4 * need / lo, T * s, 4 * stroke,
                     math.sqrt(stroke), 16 * S / hi))                                # and 4 E x tracks/full
    wide = math.sqrt(light) / COLOUR                                                 # light has to be over the hill
    ok = along == 0 and sp.simplify(met - b**2 * sp.sin(a) ** 2) == 0 and track == 0 and near(rows[0][2], 3e-5, .02) \
        and rows[1][3] < 1.3e-3
    f = "%.1e to %.1e c wide, %.0e to %.0e E below nought, %.2g s; in one stroke of 3 clocks it'd be %.0e E, %.0e c wide"
    return ok, "along a line light meets %s of it.  Charge at its lowest on the lines pays %s for slanting, light at " \
        "least %d, so light of the README's colour asks a place %.2f c wide, %.1f E below nought.  15,800 lines ask " \
        "one " % (along, track, light, wide, 4 * wide**2) + f % rows[0][:7] + "; large " + f % rows[1][:7] + ". " \
        " Bill x " \
        "clocks = 16 N ln2/(lines of a place c wide) x E = %.1e, %.1e" % (rows[0][7], rows[1][7])


CHECKS = [("P%d" % i, globals()["p%d" % i]) for i in range(1, 20)]


def run(mut=False):
    bad = 0
    for name, fn in CHECKS:
        t = time.time()
        ok, text = fn(mut)
        bad += bool(ok) if mut else not ok
        if mut:
            print("%-4s %s" % (name, "broken copy caught" if not ok else "BROKEN COPY PASSED"))
        else:
            print("%-4s %s  %s  [%.1f s]" % (name, "ok  " if ok else "FAIL", text, time.time() - t))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "broken copies caught" if mut else "checks hold"))
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    n = 0
    if "--mutants" not in a:
        n += run()
    if "--selftest" not in a:
        n += run(True)
    sys.exit(1 if n else 0)
