#!/usr/bin/env python3
"""check_instant_830.py -- second reader's own sums on INSTANT-830 (items 830 to 834).  Own code, own road; it imports
nothing of instant_830.py.  Units: c (radius of a hole that weighs the README's energy E, five dimensions) = 1, light 1,
hbar 1; a clock is c over light's speed; nats S = N ln 2 with N = 2.5e28; E c = 3 S/(4 pi).
exact:    s1 (given the shell's law as READ), s3's ratios, s4, s5's law, s7's laws, s8, s9, s12
computed: s2's times, s6 (thin plane or bare waist, one lobe of light, still shape), s10, s11 (round plain wave in five
          dimensions with its own pull, node grid fine in the middle, polar clocks), s13's amounts
READ:     the shell's waves (gr-qc/0107102, eqs. 7 to 12) and its time (gr-qc/0507017, eqs. 23, 79, 94, p. 30);
          the page's colour 1.035 and 4.0e27 quanta; writes 4e19; 9e20 and 9.3e28 clocks;
          lines in a place c wide 2.1e9; 8.1e7; the README's 15,800; 12 kinds a line (LINE-SUMS-751.md); glow 6.4e-29;
          4e-29 E a clock; c = 1.52e9 l5; the age rule (r_h/l5)^1 to ^1.5 (b_bounce.py, Q3, an estimate)
recalled: the ceiling's weight for a round ball, and that its second part is never below nought
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), no argument: both.
"""
import cmath
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PI = math.pi
N = 2.5e28
S = N * math.log(2)
E = 3 * S / (4 * PI)
WRITE, LONG = (4e19, 9e20), 9.3e28
SEC = (8.5e-18 / 2.998e8, 2.1e-16 / 2.998e8)
FULL, OWN = (2.1e9, 8.1e7), 15800.0


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def s1(bad=False):
    """the shell's wave: which sign comes out, and who chose it"""
    p = np.linspace(0, 60, 60001)
    amp = p**3 * np.exp(-p)                                                          # psi/sqrt(p), energies over nought
    w = np.gradient(p)

    def psi(t, r, shut):                                                             # shut: the wave is nought at r = 0
        base = np.sin(r * p) if shut != bad else np.cos(r * p)
        return (amp * np.exp(-1j * t * p) * base * w).sum()
    out, back = {}, {}
    for shut in (True, False):
        inn, exi = psi(-20, 20, shut), psi(20, 20, shut)                             # the crest, coming and going
        f = (amp * w).sum() / 2                                                      # the bare crest, no turn at all
        out[shut] = (exi / inn).real if abs(inn) > .5 * f else 0
        back[shut] = [abs(psi(t, 0, shut)) for t in (-40, -20, 0)]
    fade = math.log(max(back[False][1], 1e-99) / max(back[False][0], 1e-99)) / math.log(2)
    ok = close(out[True], -1, 1e-3) and close(out[False], 1, 1e-3) and max(back[True]) < 1e-12 and fade > 3.9
    return ok, "shut at r = 0 (their choice) the shell comes out with %+.3f of what went in; left open there, %+.3f.  " \
        "The open one is nought at the middle too, long before (fading as clocks^-%.1f), and loses nothing either: so " \
        "the minus is a choice" % (out[True], out[False], fade)


def s2(bad=False):
    """how long the shell is away, and how long a hole stands meanwhile"""
    g = 1.0 if not bad else 0.0
    F = lambda q: math.sqrt(1 - q) * (2 + 2 * g * q * math.log((1 - q) / q))         # eq. 94, no mirror; q = hole/r_o
    mean = quad(F, 0, 1, limit=200)[0]
    q = np.linspace(.01, .5, 200001)
    y = np.sqrt(1 - q) * (2 + 2 * g * q * np.log((1 - q) / q))
    top = y[np.argmax(y)]
    late = [2 * math.log(1 / x - 1) for x in (1e-2, 1e-6, 1e-12)]                    # clocks over light's way
    ok = close(mean, 4 / 15 * (7 - 4 * math.log(2)), 1e-6) and close(top, 2.32658, 1e-5) and max(late) < 60
    return ok, "their eq. 79 and p. 30 come out (%.4f, %.5f).  Seen from 1e2, 1e6, 1e12 hole widths the shell is back " \
        "%.0f, %.0f, %.0f clocks later than plain light: no long hole, beside a write of 4e19 or more" % (
            mean, top, *late)


def s3(bad=False):
    """the ceiling: pi E R for light, 2 pi E R for any field, beside a hole's bits, by dimensions"""
    row = {}
    for D in (4, 5, 6, 8):
        r, m = sp.symbols("r m", positive=True)
        f = 1 - (m / r) ** (D - 3)
        heat = sp.diff(f, r).subs(r, m) / (4 * sp.pi)
        # dE = T dS with S ~ m^(D-2), E ~ m^(D-3):  S/(E m) = (D-3)/(D-2)/(T m)
        per = sp.simplify(sp.Rational(D - 3, D - 2) / (heat * m))
        row[D] = (sp.nsimplify(sp.pi / per), sp.nsimplify((2 if not bad else 1) * sp.pi / per))
    F = sp.Matrix(5, 5, lambda i, j: 0 if i == j else sp.Symbol("F%d%d" % (min(i, j), max(i, j))) * (1 if i < j else -1))

    def trace(D):                                                                    # light's own stress: nought in 4
        eta = sp.diag(-1, *[1] * (D - 1))
        G = F[:D, :D]
        sq = (eta * G * eta * G.T).trace()
        T = G * eta * G.T - eta * sq / 4
        return sp.simplify((eta * T).trace() / sq)
    tr = (trace(4), trace(5))
    x = np.linspace(0, 1, 20001)                                                     # a ball's weight at r: 2 pi(1-r2)/2
    rho = np.exp(-((x - .5) / .1) ** 2)
    e, k = np.trapezoid(rho * x * x, x), np.trapezoid(PI * (1 - x * x) * rho * x * x, x)
    ok = row[5] == (sp.Rational(3, 4), sp.Rational(3, 2)) and row[4][0] == sp.Rational(1, 2) and row[8][0] > 1 \
        and tr[0] == 0 and tr[1] != 0 and k < PI * e
    return ok, "light's ceiling over a hole's bits: four, five, six, eight dimensions %s, %s, %s, %s; any field twice " \
        "that (five: %s).  Light's stress has trace %s in our four and %s F^2 in five: the 3/4 is for our light, on " \
        "our plane, not for the bulk's waves" % (row[4][0], row[5][0], row[6][0], row[8][0], row[5][1], *tr)


def s4(bad=False):
    """only the whole is a hole with all its lines"""
    room = lambda x: x ** (1.5 if not bad else 1.0)
    two, half = 2 * room(.5), room(.5) / .5
    part = brentq(lambda x: room(x) - x * .5, 1e-6, .9) if not bad else 1.0           # half the lines to each joule
    spin = [math.sqrt(1 - j * j) for j in (.1, .5)]                                  # five dimensions, one turn, same E
    ok = close(two, 2**-.5) and close(half, 2**-.5) and close(part, .25, 1e-6) and spin[0] < 1
    return ok, "two halves hold %.3f N.  A part of x E holds x^1.5 N: full with fewer lines than its share (%.2f of " \
        "them at a half).  If a part carries half as many lines a joule, a hole of %.2f E holds all of its own.  A " \
        "hole that spins at 0.1, 0.5 of the most has room for %.3f, %.3f N" % (two, half, part, *spin)


def s5(bad=False):
    """the sign's turn through a point: numbers of any kind of swing, and exact pulses"""
    c, wg = np.polynomial.legendre.leggauss(1200)
    ph = np.arange(12) * 2 * PI / 12

    def field(kind, z):                                                              # waves from all sides, seen at z e3
        tot = 0
        for u in ph:
            s = np.sqrt(1 - c * c)
            k = np.stack([s * math.cos(u), s * math.sin(u), c])
            P = np.eye(3)[:, :, None] - k[:, None, :] * k[None, :, :]                # what is across the ray
            if kind == 0:
                a = (1.5 + .3 * k[2] + .2 * k[0])[None]
            elif kind == 1:
                a = np.einsum("ijn,j->in", P, np.array([1., .4j, .3]))
            else:
                Q = np.array([[1, .5j, .2], [.5j, -.6, 0], [.2, 0, -.4]])
                a = np.einsum("ijn,jk,kln->iln", P, Q, P)
                a = (a - P * np.einsum("iin->n", a) / 2).reshape(9, -1)
            tot = tot + (a * np.exp(1j * z * c) * wg).sum(axis=-1)
        return tot
    z = np.linspace(300, 312, 61)
    turn = []
    for kind in (0, 1, 2):
        A = np.stack([np.exp(1j * z), np.exp(-1j * z)], axis=1) / z[:, None]
        far = np.linalg.lstsq(A, np.array([field(kind, v) for v in z]), rcond=None)[0][0]     # out at +z, ray +e3
        near = np.linalg.lstsq(np.conj(A), np.array([field(kind, -v) for v in z]), rcond=None)[0][0]   # same ray, in
        i = np.argmax(abs(far))
        turn.append(complex(far[i] / near[i]))
    t, r = sp.symbols("t r", positive=True)
    pulse = sp.Lambda(t, sp.exp(-(t - 40) ** 2))
    signs = {}
    for d, m in ((3, 0), (5, 1), (7, 2)):
        G = sp.Function("G")
        f = (G(t + r) - G(t - r)) / r                                                # exact in three directions
        for _ in range(m):
            f = sp.diff(f, r) / r                                                    # each step adds two directions
        wave = sp.simplify(sp.diff(f, t, 2) - sp.diff(f, r, 2) - (d - 1) / r * sp.diff(f, r)) == 0
        num = f.subs(G, pulse).doit()
        inn, out = (float(num.subs({t: v, r: 3000}).evalf()) for v in (-2959.5, 3040.5))    # half a step off the crest
        signs[d] = (out / inn, wave)
    want = {3: -1, 5: 1, 7: -1} if not bad else {3: 1, 5: 1, 7: 1}
    ok = all(abs(v + 1) < .02 for v in turn) and all(w and close(b, want[d], .02) for d, (b, w) in signs.items())
    return ok, "in three directions the ray comes out times %+.3f, %+.3f, %+.3f (plain, spin 1, spin 2).  Exact " \
        "pulses in 3, 5, 7 directions: %+.2f, %+.2f, %+.2f" % (*(v.real for v in turn),
                                                               *(signs[d][0] for d in (3, 5, 7)))


def over(x, V, w, l):
    """part over, part home, and the phase of what gets over, beside a ray that runs the same way (degrees)"""
    f = CubicSpline(x, V)
    q = lambda y: math.sqrt(w * w - f(y))

    def wave(y, s):
        a = q(y) ** -.5
        return a, a * (1j * s * q(y) + f(y, 1) / (4 * q(y) ** 2))
    a, da = wave(x[-1], 1)
    sol = solve_ivp(lambda y, Y: [Y[1], (f(y) - w * w) * Y[0]], (x[-1], x[0]), [a + 0j, da], rtol=1e-8, atol=1e-10)
    cin, home = np.linalg.solve(np.array([wave(x[0], 1), wave(x[0], -1)]).T, sol.y[:, -1])
    tail = l * (l + 1) / (2 * w) * (1 / abs(x[0]) + 1 / x[-1])
    return abs(1 / cin) ** 2, abs(home / cin) ** 2, math.degrees(cmath.phase(cmath.exp(-1j * (w * (x[-1] - x[0]) + tail))
                                                                             / cin))


def s6(bad=False):
    """round a waist: at short waves and at the README's own colour"""
    x = np.linspace(-150, 150, 30001)
    V = 2 / (x * x + 1) if not bad else 0 * x
    bare = {w: over(x, V, w, 1 if not bad else 0) for w in (1.035, 3., 12.)}
    rows = {}
    for a, h in ((1.006, .6), (1.03, 1.0), (1.6, 3.1)):                              # our plane round the hole
        s = np.linspace(-6.5, 6.5, 30001)
        R, Z = a * np.cosh(s), h * np.tanh(s)
        r = np.hypot(R, Z)
        f = 1 - 1 / r**2
        dl = np.sqrt(np.gradient(r, s) ** 2 / f + (r * np.gradient(np.arctan2(R, Z), s)) ** 2)
        dx = dl / np.sqrt(f)
        y = np.concatenate([[0], np.cumsum((dx[1:] + dx[:-1]) / 2) * (s[1] - s[0])])
        y -= y[len(y) // 2]
        k = abs(y) < 150
        rows[a] = [over(y[k], (2 * f / R**2)[k], w, 1) for w in (.85, 1.035, 1.2)]
    mine = [v[1][2] for v in rows.values()]
    ok = close(bare[12.][2], -180 / 12, .01) and bare[1.035][0] < .13 and all(v[1][0] > .88 for v in rows.values()) \
        and all(-150 < m < -120 for m in mine)
    return ok, "bare waist, light: at the README's colour 1.035 only %.2f gets over, %.2f comes home; what gets over " \
        "is %.0f degrees off at colour 3, %.0f at 12 (180 over the colour).  Collars with waists 1.006, 1.03, 1.6 c: " \
        "%.2f, %.2f, %.2f over at 1.035, and there it is %.0f, %.0f, %.0f degrees off; at 0.85 %.0f, %.0f, %.0f; at " \
        "1.2 %.0f, %.0f, %.0f: by colour, no one sign" % (
            bare[1.035][0], bare[1.035][1], bare[3.][2], bare[12.][2], *(v[1][0] for v in rows.values()), *mine,
            *(v[0][2] for v in rows.values()), *(v[2][2] for v in rows.values()))


def s7(bad=False):
    """clocks, tracks, the bill, and what a still narrow place weighs"""
    T, k, tau = sp.symbols("T k tau", positive=True)
    en, nat = sp.pi / 12 * k * tau * T**2, sp.pi / 6 * k * tau * T                    # one way, no rest mass
    prod = sp.simplify(3 * nat**2 / (sp.pi * en))                                     # = k tau
    law = 3 * S**2 / (PI * E)
    heat = 6 * S / (PI * law)
    x, b, G = sp.symbols("x b G", positive=True)
    E5 = lambda y: 3 * sp.pi * y**2 / (8 * G)
    sharp = sp.simplify(-(3 / (8 * sp.pi * G)) * (2 / b) * 2 * sp.pi**2 * b**3 / E5(b))    # kink 2/b in the spread
    held = sp.simplify(E5(b) / E5(1)) if not bad else b                               # a still narrowest place
    fixed = [4 * E * (n / m) * (4 * S / n) / E for m in FULL for n in (OWN, 10 * OWN)]
    kinds = [fixed[0] / 10, fixed[2] / 6, fixed[2] / 2]
    gev = [heat * .19733 / (1e15 * c) for c in (8.5e-18, 2.1e-16)]
    ok = prod == k * tau and close(law, 4 * S) and sharp == -4 and held == b**2 and close(fixed[0], fixed[1]) \
        and close(fixed[0], 1.3e20, .03) and close(fixed[2], 3.4e21, .02)
    return ok, "clocks x lanes = %.2e = 4 N ln2 with just E, at a heat of %.2f units, %.0f; %.2f GeV.  A bare sharp " \
        "place owes %d of its own hole's weight, and still it weighs (b/c)^2 E, whatever runs through.  Bill x " \
        "clocks %.1e; %.1e E if one kind of charge rides; with ten; six or two kinds %.1e; %.1e or %.1e" % (
            law, heat, *gev, sharp, fixed[0], fixed[2], *kinds)


def s8(bad=False):
    """what names the moment"""
    line = [t / N for t in (*WRITE, LONG)]
    early = [x * sum((.5 if not bad else 1.) ** m for m in range(1, 200)) for x in line]   # one try a clock
    # with one try a clock, how many lines are missing, half the times, when it goes too soon
    gone, m = 0.0, 200
    while m > 0 and gone < math.log(2):
        gone += line[2] * .5**m
        m -= 1
    blank = sum(v == 0 for v in range(2**6)) / 2**6                                  # six lines still blank, all READMEs
    ok = close(early[0], 1.6e-9, .01) and early[1] < 1e-7 and early[2] > 1 and blank == 2**-6
    return ok, "tried once a clock, a law that asks for the whole README goes too soon in %.0e; %.0e of the shortest " \
        "writes, but %.1f times over in the longest: there, half the times, with %d or more lines missing.  Six lines " \
        "still blank pass in 1 of %.0f: the arithmetic is right, and names nothing that does the asking" % (
            *early, m + 1, 1 / blank)


def s9(bad=False):
    """833: do part by part and the whole at an open moment agree about one part?"""
    M, q = 24, 3
    J = np.zeros((M,) * q, complex)
    for i in range(M):
        J[(i,) * q] = M**-.5
    one = np.full(M, M**-.5, complex)
    whole = np.einsum("iab,jab->ij", J, J.conj())
    single = np.outer(one, one.conj())                                               # each at its own open moment
    blur = np.eye(M) / M                                                             # each at a moment left to chance
    train = [np.diag((np.arange(M) == 4 + 7 * j).astype(float)) for j in range(q)]    # strung in order: as in case B
    when = lambda rho: np.diag(rho).real
    F = np.exp(-2j * PI * np.outer(np.arange(M), np.arange(M)) / M) / M**.5
    colour = lambda rho: np.diag(F @ rho @ F.conj().T).real
    if bad:
        whole = single
    same_when = np.allclose(when(whole), when(single))
    ok = same_when and not np.allclose(colour(whole), colour(single)) and np.allclose(whole, blur) \
        and not np.allclose(when(train[1]), when(whole)) and close(colour(single).max(), 1, 1e-9)
    return ok, "one part of a whole with an open moment beside a part on its own: 'when' alike (%s); 'which colour' " \
        "not: the one is sure of it (%.2f), the other spread (%.3f).  Strung in order, part 2 has its own moment " \
        "(%.0f against %.3f): not even 'when' agrees.  Alike in all only if each part's moment is left to " \
        "chance (%s)" % (
            same_when, colour(single).max(), colour(whole).max(), when(train[1]).max(), when(whole).max(),
            np.allclose(whole, blur))


def s10(bad=False):
    """what light with E takes out in one stroke"""
    a = PI**2 / 60 * (1 if not bad else 1e3)                                         # both swings, power over T^4
    T = (E / (3 * 4 * PI * 2**2 * a)) ** .25                                         # out of twice the hole's radius
    part = 4 / 3 * E / T / S
    n = 4.0e27
    bits = lambda K: (K * math.log1p(n / K) + n * math.log1p(K / n)) / math.log(2)
    need = brentq(lambda y: math.log(bits(math.exp(y)) / N), math.log(1e20), math.log(1e33))
    ok = close(part, 8.8e-8, .03) and 700 < bits(10) < 1100 and 28 < need / math.log(10) < 30
    return ok, "in 3 clocks light with E takes %.1e of the lines; ten swings hold %.0f bits; N want %.1e swings" % (
        part, bits(10), math.exp(need))


def burst(F, half, pull=True, n=600):
    """a round plain wave of whole weight E runs in, with its own pull; does a face form, and with how much in it?"""
    r0 = half + 4
    R = r0 + half + 1
    x = np.linspace(0, 1, n + 1)
    H, r, J = x[1], R * (.25 * x + .75 * x**3), R * (.25 + 2.25 * x**2)
    d = 1e-4
    y, dF = r - r0, lambda u: (F(u + d) - F(u - d)) / (2 * d)
    A, B, m = np.zeros(n + 1), np.zeros(n + 1), r > .5
    A[m] = dF(y[m]) / r[m] ** 1.5 - 1.5 * F(y[m]) / r[m] ** 2.5
    B[m] = dF(y[m]) / r[m] ** 1.5

    def add(u):
        u = u * J
        return np.concatenate([[0], np.cumsum(u[1:] + u[:-1]) * H / 2])

    def shape(A, B, k):
        s = k * (A * A + B * B)
        i = add(r * s)
        mu = np.exp(-i) * add(np.exp(i) * r**3 * s)
        f = np.ones(n + 1)
        f[1:] -= mu[1:] / r[1:] ** 2
        return mu, f, np.exp(i - i[-1])
    lo, hi = 1e-8, 1e3
    for _ in range(60):
        k = math.sqrt(lo * hi)
        with np.errstate(all="ignore"):
            much = not shape(A, B, k)[0][-1] <= 1
        lo, hi = (lo, k) if much else (k, hi)

    r4 = r**4

    def smooth(u, sg):
        g, q = np.concatenate([sg * u[2:0:-1], u]), np.zeros(n + 1)
        q[:-2] = g[:-4] - 4 * g[1:-3] + 6 * g[2:-2] - 4 * g[3:-1] + g[4:]
        return -.02 * q / (H * J)

    def rate(A, B):
        mu, f, g = shape(A, B, k)
        v = f * g if pull else np.ones(n + 1)
        X, Y = r**3 * v * A, v * B
        a, b = np.zeros(n + 1), np.zeros(n + 1)
        a[1:-1] = (Y[2:] - Y[:-2]) / (r[2:] - r[:-2])
        b[1:-1] = 4 * (X[2:] - X[:-2]) / (r4[2:] - r4[:-2])                          # even through the middle
        b[0] = 4 * X[1] / r4[1]
        return a + smooth(A, -1) * (r > 0), b + smooth(B, 1), mu, f, v
    t, low, dr = 0., 1., np.diff(r)
    while t < r0 + half + 3:
        a1, b1, mu, f, v = rate(A, B)
        i = int(np.argmin(f))
        low = min(low, f[i])
        if pull and f[i] < .15:
            return True, mu[i]
        h = .4 * min((dr / v[1:]).min(), 4 * dr.min())
        a2, b2 = rate(A + h / 2 * a1, B + h / 2 * b1)[:2]
        a3, b3 = rate(A + h / 2 * a2, B + h / 2 * b2)[:2]
        a4, b4 = rate(A + h * a3, B + h * b3)[:2]
        A, B, t = A + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), B + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4), t + h
        A[0] = 0
    if not pull:
        return False, k * add(r**3 * (A * A + B * B))[-1]
    return False, low


def s11(bad=False):
    """does the README's colour close a hole, by the number of swings"""
    def pack(n):
        return (lambda u: np.cos(u) * np.exp(-2 * (u / (PI * n)) ** 2)) if n else (lambda u: np.exp(-u * u))
    out, sw = [], []
    for n, col in ((0, 1.035), (2, 1.035), (3, 1.035), (3, 1.6)):
        u = np.linspace(-60, 60, 2**15, endpoint=False)
        p, k = abs(np.fft.rfft(pack(n)(u))) ** 2, 2 * PI * np.fft.rfftfreq(2**15, u[1] - u[0])
        mean = (k * k * p).sum() / (k * p).sum()                                     # energy over number of quanta
        d = np.cumsum(np.gradient(pack(n)(u), u) ** 2)
        L = u[np.searchsorted(d, .95 * d[-1])] - u[np.searchsorted(d, .05 * d[-1])]
        s = col / mean
        sw.append(mean * L / 2 / PI)
        out.append(burst(lambda z, s=s, n=n: pack(n)(z * s), max(1.5 * L, 3.) / s, pull=not bad))
        if bad:
            break
    ok = len(out) == 4 and [v[0] for v in out] == [True, True, False, True] and .5 < out[0][1] < .65 \
        and out[2][1] > .8
    if bad:
        return out[0][0], ""
    return ok, "all in half a swing at colour 1.035: closes, %.2f of E in it at first (the page has 0.57).  In %.1f " \
        "swings: closes, with %.2f.  In %.1f swings: it runs through and out, never over %.2f of what a hole asks.  " \
        "At colour 1.6 those close too, with %.2f" % (out[0][1], sw[1], out[1][1], sw[2], 1 - out[2][1], out[3][1])


def s12(bad=False):
    """inside: who meets whom, and one moment for all of it by the hole's own clock"""
    speed = lambda r: r * r / (r + 1) if not bad else r                              # -dv/dr of a fall from rest far off
    gap = quad(speed, 0, 1)[0]
    deep = 4.5e-5                                                                    # where the record's old turn lies
    ins = [0., 1., 7.5, 40.]                                                         # light let in at these clocks
    tr = lambda v, r: v - (r + .5 * math.log((1 - r) / (1 + r)))                     # its place on the inside's line
    place = [tr(v, deep) for v in ins]
    ok = close(gap, math.log(2) - .5, 1e-9) and np.allclose(np.diff(place), np.diff(ins)) \
        and all(close(tr(v, .5) - v, tr(0, .5)) for v in ins)
    return ok, "dropped from rest, two parts over %.3f clocks apart can't even be reached by light sent after; light " \
        "itself never catches light.  But inside, size is the clock: at every one size all parts are there at once, " \
        "%.0f clocks of line apart for the first and last of four: one moment for the whole" % (
            gap, place[-1] - place[0])


def s13(bad=False):
    """how long, beside the rules in print"""
    glow = [g * t for g, t in zip((6.4e-29, 4e-29), WRITE)]
    end = [g * LONG for g in (6.4e-29, 4e-29)]
    age = [1.52e9**p for p in ((1, 1.5) if not bad else (3, 3))]                     # the age rule, five dimensions
    slow = [100 * 4 * S / m for m in FULL]
    ok = max(glow) < 1e-7 and end[0] > 3 and max(age) < WRITE[0] and close(slow[0], 3.3e21, .02)
    return ok, "glow in the shortest writes %.0e; %.0e E, in the longest %.1f; %.1f E.  By the age rule the hole " \
        "would turn white after some %.0e to %.0e clocks, %.0e to %.0e times too soon for the shortest write" % (
            *glow, *end, *age, WRITE[0] / age[1], WRITE[0] / age[0])


CHECKS = [("s%d" % i, globals()["s%d" % i]) for i in range(1, 14)]


def main(bad):
    wrong = 0
    for name, fn in CHECKS:
        t = time.time()
        ok, text = fn(bad)
        wrong += bool(ok) if bad else not ok
        if bad:
            print("%-4s %s" % (name, "broken copy PASSED" if ok else "broken copy caught"))
        else:
            print("%-4s %s %s: %s  [%.1f s]" % (name, "ok  " if ok else "FAIL", fn.__doc__, text, time.time() - t))
    print("%d of %d %s" % (len(CHECKS) - wrong, len(CHECKS), "broken copies caught" if bad else "checks hold"))
    return wrong


if __name__ == "__main__":
    a = sys.argv[1:]
    n = 0
    if "--mutants" not in a:
        n += main(False)
    if "--selftest" not in a:
        n += main(True)
    sys.exit(1 if n else 0)
