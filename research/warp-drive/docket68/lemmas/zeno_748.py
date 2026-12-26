#!/usr/bin/env python3
"""zeno_748.py -- item 748: Zeno's paradox against the corridor's two faces.  The page is ZENO-LONG-748.md.

Units: r_h = c = hbar = 1, a clock = r_h/c.  R^2 = x^2 + w^2, b = sqrt(1 - w^2), s = the gap x - b to the face, k = the
pull (1 for an empty hole), l5 = the bulk's smallest length = 1/1.5e9, G5 = l5^3.  Faces: "pull" f = 1 - 1/R^2 (k = b);
"room" f = y^2/(1+y+y^2); "bounce" f = y^3/((1+y)(1+y^2)), y = R^2 - 1; "one" = the pull family at w = 1.
COMPUTED HERE, own code (numpy, sympy, stdlib):
  Z1  a faller at a face with pull: gap by the far clock, own clock.    Z2  the same at cold faces; let go at rest.
  Z3  a hovering person's ruler to each face.                           Z4  what drifts up to a white face from outside.
  Z5  how many halvings, and by when.                                   Z6  the arrow at one instant, and pinning it.
  Z7  two states and pair-making under looks.                           Z8  a wave asked "past the point yet?".
  Z9  light under the same looks: they change nothing.                  Z10 what the looks cost.
  Z11 soft quanta through a face, by two routes.                        Z12 the still field on a face; amounts.
  Z13 a holder that comes one step behind; cooling by the face's own glow.
READ in the record: N = 2.5e28 bits, 3.9 bits a quantum, the glow 6.4e-29 E a clock, the start 4/e^2 of a ray's age
(far_mouth_743.py); the writes (3.7e25 to 9.3e28 clocks); the pull sqrt(D) at a fixed throat (two_faces_747.py).
RECALLED: looks a time dt apart act on a slow wave as an absorbing step of height (4/3)/dt; soft quanta through a face as
a loss of "two places at once" (Danielson, Satishchandran, Wald).  ASSUMED: a look within dt handles at least 1/(2 dt)
of energy; a scalar stands in for light and gravity in Z12; g^2 = 8 pi G5 m^2 for gravity (size only).
Not worked: how anything is told or read at a far end (closed here, not read).
Run: python3 zeno_748.py [--selftest | --mutants]      --selftest runs the checks and then the mutants; about 15 s.
"""
import math
import sys

import numpy as np
import sympy as sp

PI, LN2 = math.pi, math.log(2)
RL = 1.5e9; L5 = 1 / RL; G5 = L5 ** 3
NB = 2.5e28; E = 1.5 * NB * LN2 / (2 * PI); QUANT = 3.9 / NB * E; LAM = 6.4e-29; C0 = 4 / math.e ** 2
WR = (3.7e25, 2.2e28, 9.3e28)
GL = np.polynomial.legendre.leggauss(40)


def quad(g, a, b, n=60):
    """Gauss-Legendre on n equal parts; g takes an array"""
    e = np.linspace(a, b, n + 1); h = (e[1:] - e[:-1]) / 2; m = (e[1:] + e[:-1]) / 2
    x = m[:, None] + h[:, None] * GL[0]
    return float((g(x) * GL[1] * h[:, None]).sum())


def life(k):
    """clocks until the empty sky's debt, k^2 LAM a clock, crowded by sinh^2(ku/2)/k^2, doubles colours"""
    return math.log(4 * k / LAM) / k


def quiet(T):
    """the largest pull whose far face lasts T clocks under an empty sky"""
    k = 60 / T
    for _ in range(60):
        k = math.log(4 * k / LAM) / T
    return k


def shape(kind, w):
    b = math.sqrt(max(0.0, 1 - w * w)); y = lambda s: s * (2 * b + s)
    f = {"pull": lambda s: y(s) / (1 + y(s)), "room": lambda s: y(s) ** 2 / (1 + y(s) + y(s) ** 2),
         "bounce": lambda s: y(s) ** 3 / ((1 + y(s)) * (1 + y(s) ** 2))}[kind]
    return f, b


def fall(kind, w, s1, s0, e=1.0):
    """far clock and own clock from the gap s0 to the gap s1, falling with energy e (over rest energy)"""
    f, _ = shape(kind, w); q = lambda z: np.exp(z)
    v = lambda z: np.sqrt(e * e - f(q(z)))
    return (quad(lambda z: q(z) * e / (f(q(z)) * v(z)), math.log(s1), math.log(s0)),
            quad(lambda z: q(z) / v(z), math.log(s1), math.log(s0)))


def solve(g, a, b, n=200):
    for _ in range(n):
        m = (a + b) / 2
        a, b = (m, b) if g(m) > 0 else (a, m)
    return (a + b) / 2


def z1(mut=False):
    # empty hole, w = 0, from rest far off (e = 1), clocks from R = 2: t = (4 - R^2)/2 + ln(3/(R^2 - 1))/2
    kind = "pull" if not mut else "room"
    gaps, own, rows = [], [], []
    for t in range(0, 11):
        z = solve(lambda q: fall(kind, 0, math.exp(q), 1.0)[0] - t, -60, 0) if t else 0.0
        gaps.append(math.exp(z)); own.append(fall(kind, 0, math.exp(z), 1.0)[1] if t else 0.0)
    g = np.array(gaps); exact = (3 - g * (2 + g)) / 2 + np.log(3 / (g * (2 + g))) / 2
    late = [gaps[i + 1] / gaps[i] for i in (7, 8, 9)]; ost = [own[i + 1] - own[i] for i in range(10)]
    ok = np.allclose(exact, range(11), atol=1e-6) and all(abs(q / math.exp(-2) - 1) < 1e-3 for q in late)
    ok = ok and abs(own[-1] - 1.5) < 1e-6 and all(abs(ost[i + 1] / ost[i] / math.exp(-2) - 1) < .01 for i in (6, 7, 8))
    for w in (.6, .95):                                           # any throat: the gap falls as exp(-2 k t), k = b
        k = math.sqrt(1 - w * w); t = [fall("pull", w, s, 1.0)[0] for s in (1e-8, 1e-9)]
        ok = ok and abs((t[1] - t[0]) * 2 * k / math.log(10) - 1) < 1e-4
    rows = "; ".join("t %d: gap %.1e, own %.4f" % (t, gaps[t], own[t]) for t in (0, 1, 2, 3, 5, 10))
    return ok, "pull 1, from R = 2: " + rows + "; own clock ends at 1.5.  The gap halves each %.3f clocks" % (LN2 / 2)


def z2(mut=False):
    out, ok = [], True
    for kind, p in (("room", 2), ("bounce", 3)):                  # far clock: gap ~ t^(-1/(p-1)); own clock finite
        k2 = kind if not mut else "pull"
        t = [fall(k2, .6, s, 1.0) for s in (1e-5, 5e-6, 2.5e-6)]
        r = (t[2][0] - t[1][0]) / (t[1][0] - t[0][0]); o = (t[2][1] - t[1][1]) / (t[1][1] - t[0][1])
        ok = ok and abs(r / 2 ** (p - 1) - 1) < 1e-2 and abs(o - .5) < 1e-3
        out.append("%s: each half takes %.2f times the far clock of the last and %.2f of the own; own clock from s = 1 "
                   "%.4f" % (kind, r, o, t[2][1]))
    # let go at rest at the gap s0: own time to the face (s = s0 sin^2 q)
    def rest(kind, w, s0):
        f, _ = shape(kind, w); f0 = f(np.array(s0))
        g = lambda q: 2 * s0 * np.sin(q) * np.cos(q) / np.sqrt(np.maximum(f0 - f(s0 * np.sin(q) ** 2), 1e-300))
        return quad(g, 0, PI / 2, 20)
    A, B = 4 * .64, 8 * .8 ** 3; c3 = quad(lambda q: 2 * np.sin(q) * np.cos(q) / np.sqrt(1 - np.sin(q) ** 6), 0, PI / 2)
    tab = {k: [rest(k, .6, s) for s in (1e-2, 1e-4, 1e-6)] for k in ("pull", "room", "bounce")}
    ok = ok and abs(tab["room"][2] / (PI / 2 / math.sqrt(A)) - 1) < 1e-3
    ok = ok and abs(tab["bounce"][2] * math.sqrt(B * 1e-6) / c3 - 1) < 1e-3
    ok = ok and abs(tab["pull"][2] / math.sqrt(2e-6 / .8) - 1) < 1e-3
    s = sp.symbols("s", positive=True)                            # no energy, inside the bounce: own time has no end
    lead = sp.integrate(s ** sp.Rational(-3, 2), (s, 0, 1))
    ok = ok and lead == sp.oo
    out.append("let go at rest at gaps 1e-2, 1e-4, 1e-6, own clocks to the face: " + "; ".join(
        "%s %.3g %.3g %.3g" % (k, *v) for k, v in tab.items()))
    return ok, "; ".join(out) + "; no energy at all (inside the bounce): never, by the own clock too"


def z3(mut=False):
    # ruler from the gap s1 to s0
    def rul(kind, w, s1, s0):
        f, _ = shape(kind, w)
        return quad(lambda z: np.exp(z) / (np.sqrt(f(np.exp(z))) if not mut else 1), math.log(s1), math.log(s0))
    a = rul("pull", 0, 1e-16, 1.0)
    halves = {k: [rul(k, .6, s / 2, s) for s in (1e-4, 5e-5)] for k in ("pull", "room", "bounce")}
    r = {k: v[1] / v[0] for k, v in halves.items()}
    ok = abs(a - math.sqrt(3)) < 1e-6 and abs(r["pull"] - 2 ** -.5) < 1e-3 and abs(r["room"] - 1) < 1e-3
    ok = ok and abs(r["bounce"] - 2 ** .5) < 1e-3 and abs(halves["room"][1] - LN2 / 1.6) < 1e-3
    near = []
    for k in (1e-1, 1e-25, 1e-29):                                # all but cold: the plain family with w near 1
        w2 = 1 - k * k; X = math.sqrt(4 - w2)                     # x = k cosh q
        d = quad(lambda q: np.sqrt((k * np.cosh(q)) ** 2 + w2), 0, math.acosh(X / k))
        near.append(d)
    ok = ok and abs(near[2] - near[1] - math.log(1e4)) < 1e-6
    return ok, "ruler from R = 2 to a face with pull 1: %.4f (sqrt 3); each half against the last: pull %.3f, room " \
        "%.3f (%.3f r_h each), bounce %.3f; from R = 2 to a face with pull 0.1, 1e-25, 1e-29: %.1f, %.1f, %.1f r_h" % (
            a, r["pull"], r["room"], halves["room"][1], r["bounce"], *near)


def z4(mut=False):
    # from outside toward a white face, by the clock u of what comes out: light ds/du = -f/2; one with rest mass too
    def light(kind, w, s1, s0):
        f, _ = shape(kind, w); return quad(lambda z: 2 * np.exp(z) / f(np.exp(z)), math.log(s1), math.log(s0))
    kind = ("pull", "room", "bounce") if not mut else ("room", "room", "room")
    h = [(light(k, w, 1e-6 / 4, 1e-6 / 2) / light(k, w, 1e-6 / 2, 1e-6)) for k, w in zip(kind, (0, .6, .6))]
    one = light("pull", 0, 1e-9 / 2, 1e-9)
    ok = abs(h[0] - 1) < 1e-3 and abs(h[1] - 2) < 1e-3 and abs(h[2] - 4) < 1e-3 and abs(one - LN2) < 1e-6
    # a faller with e = 1: du = dt + dx*/..., what meets him is bluer by du/dtau = (e + sqrt(e^2 - f))/f
    f, _ = shape("pull", 0); own = fall("pull", 0, 1e-14, 1.0)[1]
    s = math.exp(-20.); u = quad(lambda z: np.exp(z) * (1 / np.sqrt(1 - f(np.exp(z))) + 1) / f(np.exp(z)), -20., 0)
    blue = (1 + math.sqrt(1 - f(s))) / f(s)
    last = 1.5 - fall("pull", 0, s, 1.0)[1]
    ok = ok and abs(own - 1.5) < 1e-6 and abs(math.log(blue) - 20 - 0) < .1 and abs(last / s - 1) < 1e-3
    return ok, "light's gap at a white face halves each %.3f clocks with pull 1; at the cold room each half takes " \
        "%.2f, at the cold bounce %.2f times as long as the last; a faller's own clock runs out at 1.5; after %.1f " \
        "clocks he has %.0e of his own left and what comes out meets him %.0e times bluer" % (
            one, h[1], h[2], u, last, blue)


def age_y(u, mut=False):
    """y = R^2 - 1 of a ray that starts at R = 2 at u = 0 toward a white face, pull 1 (steps in ln y)"""
    z, n = math.log(3), 4000; h = u / n
    g = lambda z: -1 / math.sqrt(1 + math.exp(z)) * (1 if not mut else .5)
    for _ in range(n):
        a = g(z); b = g(z + h * a / 2); c = g(z + h * b / 2); d = g(z + h * c); z += h * (a + 2 * b + 2 * c + d) / 6
    return z


def z5(mut=False):
    n = math.log2(RL); logy = age_y(60, mut); c = logy + 60       # y = e^c e^-u; exact c = ln(4 e^2/3)
    dbl = math.log(C0 / LAM); mine = c - math.log(LAM)
    pair = 2 * math.log(RL); whole = 6 * math.log(RL)
    ok = abs(c - math.log(4 * math.e ** 2 / 3)) < 1e-6 and 64 < dbl < 64.6 and abs(n - 30.48) < .01
    ok = ok and abs(math.log(RL) - 21.13) < .01
    cold = (2 * RL / 2.56, RL ** 2 / (8 * .512))                   # gap s: u = 2/(A s), 1/(B s^2)
    T = WR[0]; counts = (T / LN2, math.log2(4 * .64 * T / 2), .5 * math.log2(8 * .512 * T))
    ok = ok and 84 < counts[1] < 86 and 42 < counts[2] < 44
    return ok, "%.1f halvings from r_h to l5: %.1f clocks for light at a white face, %.1f by the far clock for a " \
        "faller's gap, %.1f for his ruler distance, %.1f as seen by his own light; pair energy at 1/l5 after %.1f " \
        "halvings (%.1f clocks); colours doubled after %.1f (%.1f clocks; %.1f if the ray starts at R = 2); the " \
        "whole E in the pair after %.0f (%.0f); halvings in the shortest write: pull %.1e, room %.0f, bounce %.0f; "\
        "the first 30.5 take %.0e clocks at the room, %.0e at the bounce" % (
            n, n * LN2, n * LN2 / 2, n * LN2, 2 * n * LN2, pair / LN2, pair, dbl / LN2, dbl, mine, whole / LN2, whole,
            *counts, *cold)


def z6(mut=False):
    HB, m, v = 1.054571817e-34, .02, 50.
    x = np.linspace(-12, 12, 4001); h = x[1] - x[0]; g = np.exp(-x ** 2 / 4) / (2 * PI) ** .25   # width sigma = 1
    k0 = 3. if not mut else 0.
    move = g * np.exp(1j * k0 * x); d = lambda q: np.gradient(q, h)
    mean = lambda q: float(((q.conj() * -1j * d(q)).sum() * h).real)
    same = np.abs(np.abs(move) ** 2 - g ** 2).max(); over = abs((g * move).sum() * h) ** 2
    ok = same < 1e-12 and abs(mean(move) - 3) < 1e-3 and abs(mean(g + 0j)) < 1e-9 and abs(over - math.exp(-9)) < 1e-6
    lam = 2 * PI * HB / (m * v); dv = HB / (2 * m * 1e-10); dt = HB / (m * v * v / 2)
    return ok, "two waves with the same places, one at rest, one moving (3 per width): place pictures differ by %.0e," \
        " mean motion %.3f against %.0e, likeness %.1e.  Arrow, 20 g at 50 m/s: wavelength %.1e m; pinned to 1e-10 m " \
        "its speed is off by %.1e m/s; hbar over its energy %.1e s.  One README quantum, %.2f, pinned to under %.2f " \
        "clocks costs more than itself; pinned to l5: %.1e" % (
            same, mean(move), abs(mean(g + 0j)), over, lam, dv, dt, QUANT, 1 / (2 * QUANT), RL / 2)


def z7(mut=False):
    H = np.array([[0, .5], [.5, 0]]); w, V = np.linalg.eigh(H)
    U = lambda t: (V * np.exp(-1j * w * t)) @ V.conj().T
    two = []
    for n in (1, 2, 10, 100, 1000):                               # a full flip, Omega t = pi, looked at n times
        a = np.array([1, 0], complex); p = 1.0
        for _ in range(n if not mut else 1):
            q = U(PI / (n if not mut else 1)) @ a; p *= abs(q[0]) ** 2; a = np.array([1, 0], complex)
        two.append(p)
    ok = all(abs(p - math.cos(PI / 2 / n) ** (2 * n)) < 1e-9 for p, n in zip(two, (1, 2, 10, 100, 1000)))
    M = 240; G = np.diag(np.arange(1., M), -1); K = 1j * (G - G.T); w, V = np.linalg.eigh(K)     # pairs made at rate k
    none = lambda t: abs((V[0] * np.exp(-1j * w * t)) @ V[0].conj()) ** 2
    ok = ok and all(abs(none(t) - 1 / math.cosh(t) ** 2) < 1e-6 for t in (.1, .5, 1., 1.5))
    rate = [-math.log(none(d)) / d for d in (1., .1, .01)]
    ok = ok and abs(rate[2] / .01 - 1) < 1e-3 and abs(none(.01) / math.exp(-1e-4) - 1) < 1e-6
    return ok, "two states, still in the first after 1, 2, 10, 100, 1000 looks: " + ", ".join("%.4f" % p for p in two) \
        + "; pairs made by the pull: no pair yet after t clocks 1/cosh^2(kt); asked every 1, .1, .01 clocks a pair " \
          "comes at %.3f, %.4f, %.5f a clock, unasked at 2" % tuple(rate)


def watched(dt, k0=2., sig=2.5, x0=-12., T=12., N=6144, L=96., look=True):
    x = np.arange(N) * L / N - L / 2; k = 2 * PI * np.fft.fftfreq(N, L / N)
    a = np.exp(-(x - x0) ** 2 / (4 * sig ** 2) + 1j * k0 * x); a /= math.sqrt((abs(a) ** 2).sum() * L / N)
    U = np.exp(-.5j * k * k * dt); left = x < 0
    for _ in range(round(T / dt)):
        a = np.fft.ifft(U * np.fft.fft(a))
        if look:
            a = a * left
    ph = abs(np.fft.fft(a)) ** 2
    return (abs(a) ** 2).sum() * L / N * ph[k < 0].sum() / ph.sum()


def step(dt, k0=2., sig=2.5):
    k = np.linspace(k0 - 2 / sig, k0 + 2 / sig, 2001); w = np.exp(-2 * sig ** 2 * (k - k0) ** 2)
    q = np.sqrt(k * k + 8j / 3 / dt)
    return float((w * abs((k - q) / (k + q)) ** 2).sum() / w.sum())


def z8(mut=False):
    ds = (12., 2., .5, .1, .01, .003); r = [watched(d, look=not mut) for d in ds]; s = [step(d) for d in ds]
    ok = r[0] < .01 and all(a < b for a, b in zip(r, r[1:])) and r[-1] > .8
    ok = ok and all(abs(a - b) < .035 for a, b in zip(r[2:], s[2:]))
    need = 4 / 3 * (.01 / 2 / math.sqrt(2)) ** 2
    return ok, "turned back when asked every (hbar over its energy times) " + ", ".join(
        "%g: %.3f [%.3f]" % (2 * d, a, b) for d, a, b in zip(ds, r, s)) \
        + "; [] = an absorbing step.  99 in 100 back asks for looks %.1e hbar/energy apart" % need


def z9(mut=False):
    # light one way: a shift.  Looks at the place between the shifts leave the place's odds as they were
    n = 256; rng = np.random.default_rng(1)
    a = rng.normal(size=n) + 1j * rng.normal(size=n); a[96:] = 0; a /= np.linalg.norm(a)
    lost = []
    for m in (1, 4, 16, 64):                                      # "past cell 128 yet?" asked every m steps, 64 in all
        q = a.copy(); q = np.roll(q, 32); p = 0.0
        for _ in range(64 // m):
            q = np.roll(q, m); p += (abs(q[128:]) ** 2).sum(); q[128:] = 0
        lost.append(p)
    want = (abs(a[32:96]) ** 2).sum(); ok = all(abs(p - want) < 1e-12 for p in lost)
    F = np.fft.fft(np.eye(n)) / math.sqrt(n); kk = 2 * PI * np.fft.fftfreq(n)
    light = F.conj().T @ np.diag(np.exp(-1j * kk)) @ F; slow = F.conj().T @ np.diag(np.exp(1j * 2 * np.cos(kk))) @ F
    def odds(U, look):
        r = np.outer(a, a.conj())
        for _ in range(20):
            r = U @ r @ U.conj().T
            if look:
                r = np.diag(np.diag(r))
        return np.diag(r).real
    d = [abs(odds(U, 1) - odds(U, 0)).sum() / 2 for U in ((light if not mut else slow), slow)]
    ok = ok and d[0] < 1e-9 and d[1] > .1
    sheet = lambda g: ((g / (2 + g)) ** 2, 4 * g / (2 + g) ** 2, (2 / (2 + g)) ** 2)       # back, kept, through
    ok = ok and all(abs(sum(sheet(g)) - 1) < 1e-12 for g in (.1, 2., 1e3)) and abs(sheet(2.)[1] - .5) < 1e-12
    # near a white face the gap runs as e^-kt: in ln(gap) that is a plain shift, so the same holds there
    return ok, "light past a mark, asked 64, 16, 4, 1 times: lost %s; 20 steps with a sharp look at the place each " \
        "time move the odds by %.0e for light and %.2f for a slow thing; light that can run both ways, watched by a "\
        "thin sheet: at most %.2f is caught, and a strong watcher (1000) turns %.3f back" % (
            " ".join("%.6f" % p for p in lost), *d, sheet(2.)[1], sheet(1e3)[0])


def z10(mut=False):
    cost = lambda dt: 1 / (2 * dt ** 2) if not mut else 1 / (2 * dt)
    even = solve(lambda dt: cost(dt) - 1 / (48 * PI), .01, 1e4); T = WR[0]
    tenth, once = .2, 1 / T                                       # pair rate k^2 dt against 2k; k^2 dt T = 1
    short = cost(L5); left = L5 * T; spent = E / short
    kall = quiet(T); look = math.sqrt(.5 / E); qall = kall ** 2 * E; ok = 2e-25 < kall < 3e-25 and life(1.) < 67
    seen = (24 * E) ** (1 / 3)                                    # looks of 1/2 each clock pile up as E^-1 u^3/24
    apart = math.sqrt(T / (2 * qall)); ok = ok and 1e9 < seen < 1e10 and 1e23 < apart < 1e24
    ok = ok and abs(even - math.sqrt(24 * PI)) < 1e-6 and 1e9 < spent < 1e10 and left > 1e15 and look / kall > 1e9
    return ok, "looks cost as much as one kind's glow when %.2f clocks apart; a tenth of the pairs: %.1f apart, %.0f " \
        "times that glow; none in the shortest write: %.1e clocks apart, %.0e l5; looks l5 apart use E up in %.0e " \
        "clocks and still let %.0e pairs by; a pull that does no harm in it: %.1e; one look of half a quantum into a " \
        "cold face gives %.1e; the look that may fall in: %.0e, so it lasts %.0e clocks, and for many of them they are "\
        "%.0e apart (%.0f a write); a cold white face looked at from outside once a clock lasts %.0e clocks" % (
            even, tenth, cost(tenth) * 48 * PI, once, once / L5, spent, left, kall, look, qall, 1 / (2 * qall),
            apart, T / apart, seen)


def soft(k, T, tau=1.0, route=1, mut=False):
    """soft quanta for a field 1 held on the face for T clocks, switched evenly over tau: N/(area times field^2)"""
    if route == 1:                                                # pairs of times: -(1/pi) <ln((2/k) sinh(k|v-v'|/2))>
        ln = lambda d: np.log(d) if k == 0 else np.log(2 / k) + k * d / 2 + np.log(-np.expm1(-k * d)) - LN2
        one = quad(lambda d: 2 * (tau - d) / tau ** 2 * ln(d), 1e-300, tau)
        far = quad(lambda d: (tau - abs(d)) / tau ** 2 * ln(T + d), -tau, tau)
        return 2 * (far - one) / PI
    co = lambda q: 1.0 if k == 0 or mut else 1 / np.tanh(PI * q / k)
    g = lambda q: q * co(q) * 4 * np.sin(q * T / 2) ** 2 / q ** 2 * np.sinc(q * tau / 2 / PI) ** 2
    return quad(g, 1e-9, 400, 8000) / PI


def z11(mut=False):
    pts = ((0, 20.), (0, 200.), (.05, 100.), (1., 20.))
    two = [(soft(k, T), soft(k, T, route=2, mut=mut)) for k, T in pts]
    ok = all(abs(a / b - 1) < 5e-3 for a, b in two)
    slope = (soft(1., 60) - soft(1., 50)) / 10; cold = (soft(0, 1e6) - soft(0, 1e3)) / math.log(1e3)
    ok = ok and abs(slope * PI - 1) < 1e-3 and abs(cold * PI / 2 - 1) < 1e-3
    crowd = lambda k, T: T * T if k == 0 else (math.sinh(k * T / 2) * 2 / k) ** 2      # how light piles up at that pull
    for k in (0, .01, .3):
        d = [PI * soft(k, T) - math.log(crowd(k, T)) for T in (100., 300., 900.)]
        ok = ok and max(d) - min(d) < 1e-3
    T = WR[0]
    return ok, "two routes " + ", ".join("%.4f %.4f" % t for t in two) + "; a clock adds %.4f k = k/pi; cold: 2/pi " \
        "for each e-fold of T (%.4f); it is ln(pile-up)/pi and a constant.  Shortest write: pull 1 %.1e, cold %.0f" % (
            slope, cold, T / PI, 2 / PI * math.log(T) + soft(0, 1e3) - 2 / PI * math.log(1e3))


def leg_q(nu, X):
    """Legendre's Q by its integral; the still field on an empty hole's face of a source at 2R^2 - 1 = X, nu = l/2"""
    return quad(lambda q: (X + math.sqrt(X * X - 1) * np.cosh(q)) ** (-nu - 1), 0, 40 / (nu + 1), 80)


def slope_in(kind, w, l, s1, mut=False):
    """d ln(field)/d ln(gap) of the regular still field at the gap s1 (Riccati, outward)"""
    b = math.sqrt(1 - w * w); lam = l * (l + 2)
    f, _ = shape(kind if not mut else "pull", w)
    F = lambda s: ((b + s) ** 2 + w * w) ** 1.5 * f(s)
    def rhs(z, q):
        s = math.exp(z); h = s * 1e-5; dF = (F(s + h) - F(s - h)) / 2e-5 / F(s)
        return q - q * q + lam * math.sqrt((b + s) ** 2 + w * w) * s * s / F(s) - dF * q
    z = math.log(s1) - (14 if kind != "bounce" else 3); q = 0.5
    if kind == "bounce":
        q = math.sqrt(lam / 4.1 / math.exp(z))
    n = 6000; h = (math.log(s1) - z) / n
    for _ in range(n):
        a = rhs(z, q); c = rhs(z + h / 2, q + h * a / 2); d = rhs(z + h / 2, q + h * c / 2); e = rhs(z + h, q + h * d)
        q += h * (a + 2 * c + 2 * d + e) / 6; z += h
    return q


def face_field(k, l):
    """the regular still field on the face over the field at the gap 1, plain family with the pull k"""
    w = math.sqrt(1 - k * k); lam = l * (l + 2); z0 = math.log(k * 1e-5); n = 3000; h = -z0 / n; q = tot = 0.0; z = z0
    y = lambda s: s * (2 * k + s)
    def rhs(z, q):                                                # F = R^3 f = y sqrt(1 + y)
        s = math.exp(z); Y = y(s); dF = s * (2 * k + 2 * s) * (1 / Y + .5 / (1 + Y))
        return q - q * q + lam * (1 + Y) * s * s / ((1 + Y) * Y) - dF * q
    for _ in range(n):
        a = rhs(z, q); c = rhs(z + h / 2, q + h * a / 2); d = rhs(z + h / 2, q + h * c / 2); e = rhs(z + h, q + h * d)
        m = q + h * (a + 2 * c + 2 * d + e) / 6; tot += h * (q + m) / 2; q = m; z += h
    return math.exp(-tot)


def z12(mut=False):
    ok = abs(leg_q(0, 7.) - .5 * math.log(4 / 3)) < 1e-9 and abs(leg_q(1, 7.) - (3.5 * math.log(4 / 3) - 1)) < 1e-9
    z = np.array([3.99, 4., 4.01]); q = [leg_q(.5, 2 * v - 1) for v in z]             # l = 1 solves the still equation
    d1 = (q[2] - q[0]) / .02; d2 = (q[2] - 2 * q[1] + q[0]) / 1e-4
    ok = ok and abs((12 * d2 + 7 * d1) / (.75 * q[1]) - 1) < 1e-3
    S = lambda l0, a, b: sum((l + 1) ** 2 / (2 * PI ** 2) * (leg_q(l / 2, 2 * a * a - 1) - leg_q(l / 2, 2 * b * b - 1))
                             ** 2 for l in range(l0, 40))
    s1, s2 = S(1, 2., 3.), S(2, 2., 3.)
    p = {}
    for kind, w, l, A in (("pull", 1., 1, 1.), ("room", .6, 1, 2.56), ("room", .6, 2, 2.56)):    # w = 1: the one face
        got = slope_in(kind, w, l, 1e-6, mut); want = (-1 + math.sqrt(1 + 4 * l * (l + 2) / A)) / 2
        p[(kind if w < 1 else "one", l)] = got; ok = ok and abs(got / want - 1) < 1e-3
    turn = slope_in("bounce", .6, 1, 1e-4, mut); ok = ok and abs(turn / math.sqrt(3 / (8 * .512) / 1e-4) - 1) < .05
    room, bb = shape("room", .6); xs = [math.sqrt(R * R - .36) - bb for R in (2., 3.)]
    s0 = (leg_q(0, 7.) - leg_q(0, 17.)) ** 2 / (2 * PI ** 2)       # a scalar's even part, l = 0
    c0 = quad(lambda s: ((s + bb) ** 2 + .36) ** -1.5 / room(s), *xs) ** 2 / (2 * PI ** 2)
    near = [math.log(face_field(1e-2, l) / face_field(1e-3, l)) / math.log(10) for l in (1, 2)]
    ok = ok and all(abs(a / ((-1 + math.sqrt(1 + 4 * l * (l + 2))) / 2) - 1) < .01 for a, l in zip(near, (1, 2)))
    grav = lambda m: 8 * PI * G5 * m * m; T = WR[0]
    whole = grav(E) * s2 / PI; grain = [grav(QUANT) * s2 / PI * t for t in (WR[0], WR[-1])]
    slowly = grav(E) * s1 * T ** (-2 * p[("room", 1)])
    blind = [(PI / (grav(E) * s * T)) ** (1 / (2 * q + 1)) for s, q in zip((s1, s2), near)]
    return ok, "places R = 2 and 3, field sum on the face %.2e (l = 0; %.2e at the room), %.2e (l from 1), %.2e "\
        "(l from 2); a scalar charge g in the shortest write: pull 1 %.1e g^2, cold room %.2f g^2; at a " \
        "cold face the l > 0 field " \
        "dies as gap^%.2f (one face), ^%.2f and ^%.2f (room, l = 1, 2), at the bounce faster than any power; held at " \
        "pull 1, gravity: the whole README %.0e soft quanta a clock, one quantum %.0e to %.0e in a write; the whole " \
        "README moved over the shortest write past the cold room: about %.0e in all; near cold the field on the face "\
        "goes as k^%.2f, k^%.2f, so a whole write tells less than one quantum below k = %.0e (l = 1), %.0e (l = 2)" % (
            s0, c0, s1, s2, (s0 + s1) * T / PI, c0 * (2 / PI * math.log(T) + soft(0, 1e3) - 2 / PI * math.log(1e3)),
            p[("one", 1)], p[("room", 1)], p[("room", 2)], whole, *grain, slowly, *near, *blind)


def z13(mut=False):
    x, D = sp.symbols("x D", positive=True)
    f = 1 - (1 + D) / (x ** 2 + 1); pull = sp.simplify((sp.diff(f, x) / 2).subs(x, sp.sqrt(D)))
    ok = sp.simplify(pull - sp.sqrt(D) / (1 + D)) == 0
    T = WR[0]; pow_ = 1 if not mut else .5; kall = quiet(T)
    lag = kall ** (2 * pow_) * T; k1 = (QUANT / E) ** (.5 / pow_); lasts = life(k1)
    half = LN2 / LAM; need = math.log2(1 / kall ** 2)
    ok = ok and lag / L5 < 1e-13 and 1e-15 < k1 < 1e-13 and lasts < T / 1e8 and half * need > 1e4 * T
    return ok, "pull sqrt(D)/(1 + D).  A holder one README quantum behind: pull %.1e, the far face lasts %.0e clocks; " \
        "the lag it may have in the shortest write: %.0e clocks, %.0e l5.  Cooling by its own glow: the share above " \
        "cold halves in no less than %.0e clocks, and it takes %.0f halvings: %.0e clocks" % (
            k1, lasts, lag, lag / L5, half, need, half * need)


CHECKS = [z1, z2, z3, z4, z5, z6, z7, z8, z9, z10, z11, z12, z13]


def run(quiet=False):
    good = True
    for c in CHECKS:
        ok, txt = c(); good = good and bool(ok)
        if not quiet or not ok:
            print("%s %s  %s" % ("ok  " if ok else "FAIL", c.__name__.upper(), txt))
    return good


def mutants():
    good = 0
    for c in CHECKS:
        try:
            ok, _ = c(mut=True); word = "MISSED" if ok else "caught"
        except Exception as err:                                  # a crash isn't a catch
            word = "CRASH (%s)" % type(err).__name__
        good += word == "caught"; print("mutant %-4s %s" % (c.__name__.upper(), word))
    print("%d of %d mutants caught" % (good, len(CHECKS)))
    return good == len(CHECKS)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--mutants" in a:
        sys.exit(0 if mutants() else 1)
    done = run()
    if "--selftest" in a:
        done = mutants() and done
        print("SELFTEST", "passed" if done else "FAILED")
    sys.exit(0 if done else 1)
