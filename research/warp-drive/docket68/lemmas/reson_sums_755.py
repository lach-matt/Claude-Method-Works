#!/usr/bin/env python3
"""reson_sums_755.py -- item 755, M's last paragraph: how and why position n's mouth lets the README out; hills, tune, pull.

Own code; nothing of the record is imported.  The page is RESONANCE-SUMS-755.md.  Units: r_h = c = hbar = 1; a clock = r_h/c; a
colour or energy in hbar c/r_h (23.2 GeV at the small mouth, 0.94 at the large); s is light's own length.  R is the
share that a hill turns back, G = 1 - R.  EPS = 1/4e27: one quantum of the README.

COMPUTED here:
  Q1  two alike hills: the best colours get by whole; how wide they are; how many bits fit in them.
  Q2  how alike and how steady two hills must be for that.
  Q3  a chain of graded hills: flat tops; bits with 2, 10 and 50 rooms (upper limit).
  Q4  a bound on anything passive at a mouth: the sum of ln(1/|r|)/w^2 over all colours is pi a at the most, a its reach.
      EXACT for a thing that adds no energy, flat empty space beyond a, any l >= 1; tried on random layers.
  Q5  a timed half-turn and a swept passage between two rooms: what is left behind, how much slower.
  Q6  the swept passage when what has gone over shifts the tune (own weight, by the mean).
  Q7  an open corridor whose near end is shut: every quantum over by going again; how shut, how many goes, what light.
  Q8  a wider mouth at position n: least light with not one quantum back.
  Q9  a mouth with room for just N bits can't pay for that light, whatever its gravity.
  Q10 clocks that run apart (a pull): the far hill, the far price, what a thin throat asks for it; a voltage.
  Q11 the lowest tones of light round each mouth.
  Q12 a hill that is shaken: quanta lifted, lowered, made.
  Q13 tones caught at the throat of an open corridor (rough formula, WKB).
  Q14 push and recoil if all the light goes one way.
READ in the record: N = 2.5e28 bits, the three writes, E = 1.5 N ln2/(2 pi); shapes of COLD/HILL-751; least W with no
  quantum back 4.3, 5.2, 16 E (HILL-SUMS-751), held against mine; g^2 = 37 for the large mouth's lines (LINE-SUMS-751);
  the bounce's turn, 7e-9 of a clock (BOTH-752).
RECALLED: the room for bits in light that is thinned, g(n); the law of a sech/tanh passage (tried here by numbers).
ASSUMED: round still shapes, test waves, like clocks far off unless said; a mouth's weight goes as size^2/G5, its room
  as size^3/G5 (small holes, five dimensions); far tails for l above 24 by the rough formula.
NOT WORKED: how anything is read at position n, which half goes with which, light that keeps a face quiet, opening a
  way by coupling two shared sides (closed here).
Run: python3 reson_sums_755.py [--selftest | --mutants]      no flag: the checks with their numbers.
"""
import math
import sys
import time
import warnings

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ellipe, ellipk

warnings.filterwarnings("ignore")
PI, LN2, MUT = math.pi, math.log(2), None
NB = 2.5e28; N = NB * LN2; E = 1.5 * N / (2 * PI); EPS = 1 / 4e27; LE = math.log(4e27)
WR = {"charges": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
U = (23.2, 0.94); RH = {"charges": 2.1e-16, "small l": 8.5e-18, "large l": 2.1e-16}
CACHE = {}


# ------------------------------------------------------------------------------------------------ light at a hill
def numerov(V, h, w):
    """V on an even line, one column a track: G and R for each track and colour (a wave that leaves to the left)"""
    n, w2, c = len(V), w[None, :] ** 2, h * h / 12
    k = lambda i: np.sqrt(w2 - V[i][:, None] + 0j)
    a = np.ones((V.shape[1], w.size), complex) / np.sqrt(k(0))
    b = np.exp(-1j * h * (k(0) + k(1)) / 2) / np.sqrt(k(1)); keep = []
    qa, qb = 1 + c * (w2 - V[0][:, None]), 1 + c * (w2 - V[1][:, None])
    for i in range(2, n):
        qc = 1 + c * (w2 - V[i][:, None]); a, b, qa, qb = b, ((12 - 10 * qb) * b - qa * a) / qc, qb, qc
        if i >= n - 5:
            keep.append(b)
    y, K = keep[2], k(n - 3); g = (keep[0] - 8 * keep[1] + 8 * keep[3] - keep[4]) / (12 * h)
    g = g + (k(n - 2) - k(n - 4)) / (4 * h * K) * y; q = np.sqrt(K)
    return 4 / abs(y * q + 1j * g / q) ** 2, abs((y * q - 1j * g / q) / (y * q + 1j * g / q)) ** 2


GW = np.concatenate([np.arange(.06, 2, .03), np.arange(2, 5, .12), np.arange(5, 12.1, .35)])


def rough(shape, L2, w):
    """ln(R/G) by the action between the two turning places"""
    if shape == "one face":
        L, m = np.sqrt(L2), 1 - 4 * w * w / L2
        return 4 * L * (ellipk(m) - ellipe(m))
    x, g = np.polynomial.legendre.leggauss(48); L2, w = np.broadcast_arrays(L2 * 1., w * 1.); H = []
    D = np.sqrt(L2 * L2 - 4 * w * w * L2 + 0j); up = L2 < 4 * w * w
    mid = np.where(up, np.maximum(L2 / (2 * w * w), 1.3), L2 / (2 * w * w))
    for b in ((L2 - D) / (2 * w * w), (L2 + D) / (2 * w * w)):
        t = 0
        for th, gg in zip((x + 1) * PI / 4, g * PI / 4):
            u = mid + (b - mid) * np.sin(th)
            t = t + gg * np.sqrt(L2 * (u - 1) / u ** 2 - w * w + 0j) * np.sqrt(u) / (2 * (u - 1)) * \
                (b - mid) * np.cos(th)
        H.append(np.real(t))
    return np.where(up, -4 * abs(H[1]), 2 * (H[1] - H[0]))


def wall(shape, c, h=.02):
    """light's wall over l(l+1) on the line s - ic (moved off the real line, what comes back is e^(4wc) larger)"""
    if shape == "one face":
        return 1 / ((np.arange(-110, 110, h) - 1j * c) ** 2 + 4)
    s = np.arange(-20, 110, h); q = LN2 + 2 * (s[0] - 1j * c - 1); out = []
    f = lambda q: (2 + np.exp(q)) / (1 + np.exp(q)) ** 2
    for v in s:
        y = np.exp(q); out.append(y * (2 + y) / (1 + y) ** 4); m = 6 if v < 8 else 2; k = h / m
        for _ in range(m):
            a = f(q); b = f(q + k / 2 * a); d = f(q + k / 2 * b); q = q + k / 6 * (a + 2 * b + 2 * d + f(q + k * d))
    return np.array(out)


def tab(shape):
    if shape not in CACHE:
        l = np.arange(1, 25); L2 = l * (l + 1.); c = 1.8 if shape == "one face" else 1.4
        G, R = numerov(L2 * wall(shape, 0.).real[:, None], .02, GW)
        _, S = numerov(L2 * wall(shape, c)[:, None], .02, GW); S = np.log(S) - 4 * GW * c
        CACHE[shape] = np.where(R > 1e-5, np.log(G), np.log1p(-np.exp(np.minimum(S, -1)))), \
            np.where(R > 1e-5, np.log(R), S)
    return CACHE[shape]


def hill(shape, l, w):
    """ln R and ln G for tracks l and colours w"""
    q = np.clip(rough(shape, (l * (l + 1.))[:, None], w[None, :]), -600, 600)
    lr, lg = -np.log1p(np.exp(-q)), -np.log1p(np.exp(q)); tg, tr = tab(shape)
    for i, k in enumerate(l):
        if k <= 24:
            ok = (w >= GW[0]) & (w <= GW[-1]) & (k / w < 25)
            lr[i, ok], lg[i, ok] = (np.interp(w[ok], GW, t[int(k) - 1]) for t in (tr, tg))
    return lr, lg


W = np.concatenate([np.geomspace(.03, .3, 40)[:-1], np.arange(.3, 3, .02), np.arange(3, 12, .1), np.arange(12, 60, 1.)])
LT = np.arange(1., 121)
bits = lambda x: (1 + x) * np.log1p(x) - x * np.log(np.maximum(x, 1e-300))


def light(shape, T, b=1., ours=True, goes=1):
    """least light for N bits when position n's hill is b times as wide and less than one quantum is still thrown back
    there after so many goes: (energy sent, energy let in by our hill, quanta), energies in E"""
    R = np.exp(goes * hill(shape, LT, b * W)[0]); G = np.exp(hill(shape, LT, W)[1]) if ours else np.ones_like(R)
    if MUT == "ours for theirs":
        R = np.exp(hill(shape, LT, W)[0])
    d = 2 * (2 * LT + 1)[:, None] * T / (2 * PI); I = lambda z: float(np.trapezoid((d * z).sum(0), W))

    def at(be, mu):
        x = 1 / np.expm1(np.minimum(be * W / np.maximum(G, 1e-300) + mu * R, 700)); return x

    def solve(m):
        g = lambda z: math.log(max(I(bits(at(math.exp(z), math.exp(m)))), 1e-300) / N)
        return at(math.exp(brentq(g, -9, 9, xtol=1e-7)), math.exp(m))
    back = lambda m: math.log(max(I(solve(m) * R), 1e-300))
    x = solve(-30 if back(-30) < 0 else brentq(back, -30, 75, xtol=1e-3))
    return I(x / G * W) / E, I(x * W) / E, I(x)


def fill(weight, T, w=W, l=LT, power=1.):
    """most bits (of N) for the energy power x E, if only a share `weight` of each track's colours may be used"""
    d = 2 * (2 * l + 1)[:, None] * T / (2 * PI) * weight; ds = d.sum(0)

    def at(z):
        x = 1 / np.expm1(np.minimum(math.exp(z) * w, 700)); return np.trapezoid(ds * bits(x), w) / N, \
            np.trapezoid(ds * x * w, w) / E
    z = brentq(lambda z: math.log(max(at(z)[1], 1e-300) / power), -70, 6, xtol=1e-8); return at(z)[0]


# ------------------------------------------------------------------------------------------------ the checks
def q1():
    # two like bumps 30 apart, small enough to follow the best colour to the end
    h = .01; s = np.arange(-40, 40, h); bump = lambda c: 1.2 / np.cosh(s - c) ** 2
    two = bump(15) + bump(-15 if MUT != "one bump" else 1e3)
    f = lambda w: numerov(two[:, None], h, np.array([w]))[1][0, 0]
    ws = np.arange(.55, .75, .001); r = numerov(two[:, None], h, ws)[1][0]; j = int(r[1:-1].argmin()) + 1
    a, b = ws[j - 1], ws[j + 1]
    for _ in range(45):
        c, d = a + .382 * (b - a), a + .618 * (b - a); a, b = (a, d) if f(c) < f(d) else (c, b)
    w0 = (a + b) / 2; least = f(w0); g1, r1 = (q[0, 0] for q in numerov(bump(0.)[:, None], h, np.array([w0])))
    nxt = [ws[i] for i in range(1, len(ws) - 1) if r[i] < r[i - 1] and r[i] < r[i + 1] and i != j]
    step = min(abs(q - w0) for q in nxt) if nxt else PI / 30; dw = 2e-5
    law = 4 * r1 / g1 ** 2 * (PI * dw / step) ** 2; seen = f(w0 + dw)
    ok = least < 1e-6 and abs(seen / law - 1) < .1
    lr, lg = hill("one face", LT, W); lF = LN2 * 2 + lr - 2 * lg; out = []
    win = np.where(lr > -LE, np.minimum(1, 2 / PI * np.exp((-LE - lF) / 2)), 0) * (W < 3)[None, :]
    blue = (lr < -LE) * 1.
    for nm, T in WR.items():
        a, b = fill(win, T) * NB, fill(blue, T); out.append("%s %.1g bits, %.2g" % (nm, a, b))
        ok &= a < 1e-7 * NB and .02 < b < .3
    return ok, "at the best colour %.0e comes back; %.0e off it %.2g, law F x phase^2 %.2g (one bump turns back " \
        "%.2f).  " \
        "Of the README for E: in the best colours under 3 units, and as a share in the plain blue: %s" % (
            least, dw, seen, law, r1, "; ".join(out))


def q2():
    out, ok = [], True; w0 = np.array([.65, .8, 1., 1.5]); l = np.array([1.]); d = 1e-3
    R = lambda w: np.exp(hill("one face", l, w)[0][0]); r = R(w0)
    sl = abs(np.sqrt(R(w0 * (1 + d))) - np.sqrt(R(w0 * (1 - d)))) / (2 * d)
    alike = 2 * math.sqrt(EPS) * (1 - r) / sl; long = np.sqrt(EPS / (4 * r / (1 - r) ** 2)) / w0
    for w, q, a, z in zip(w0, r, alike, long):
        big = 1e6 * a; q2 = R(np.array([w * (1 + big / 2)]))[0]        # a million times larger: the law is a square
        far = (math.sqrt(q) - math.sqrt(q2)) ** 2 / (1 - math.sqrt(q * q2)) ** 2
        far = math.sqrt(far) if MUT == "first power" else far; ok &= abs(far / (1e12 * EPS) - 1) < .1
        out.append("%.2g units: weights to %.1e, length to %.1e r_h" % (w, a, z))
    return ok, "; ".join(out) + ".  At 0.8 units that length is %.0e of l5, and the README's own weight spoils " \
        "the tune " \
        "after %.0e of it" % (long[1] * 1.5e9, alike[1])


def q3():
    ok, far = True, []
    for n in (1, 2, 5, 10):
        k = np.arange(1, n + 1); g = 2 * np.sin((2 * k - 1) * PI / (2 * n))
        if MUT == "alike rooms":
            g = np.ones(n)
        M = np.zeros((n, n), complex)
        for i in range(n - 1):
            M[i, i + 1] = M[i + 1, i] = 1 / math.sqrt(g[i] * g[i + 1])
        M[0, 0] -= 1j / g[0]; M[-1, -1] -= 1j / g[-1]              # what the first and last room lose to the outside
        for x in (.3, .7, 1.):
            t = np.linalg.inv(x * np.eye(n) - M)[0, -1] * 2 / math.sqrt(g[0] * g[-1]); T = abs(t) ** 2 if n > 1 else \
                1 / (1 + x * x)
            ok &= abs(T - 1 / (1 + x ** (2 * n))) < 1e-9
        far.append("%d: %.1g" % (n, EPS ** (1 / (2 * n))))
    lr, lg = hill("one face", LT, W); lF = 2 * LN2 + lr - 2 * lg; rows = []
    half = np.where(lF > 0, 2 / PI * np.arcsin(np.exp(-np.maximum(lF, 0) / 2)), 1.)
    for nm, T in WR.items():
        got = [fill(np.where(lF > 0, half * EPS ** (1 / (2 * n)),
                             np.minimum(1, 2 / PI * np.exp(np.minimum((-LE / n - lF) / 2, 1)))), T) for n in (1, 10, 50)]
        rows.append("%s %.2f, %.2f, %.2f" % ((nm,) + tuple(got))); ok &= got[0] < got[1] < got[2] < 1
    return ok, "graded rooms give 1/(1 + x^2n) exactly.  Share of the half-way width that is open to 1 in 4e27, " \
        "by rooms: " \
        "%s.  Bits for E with 1, 10, 50 rooms, at the most: %s" % (", ".join(far), "; ".join(rows))


def q4():
    w = np.concatenate([np.geomspace(1e-3, .02, 40)[:-1], np.arange(.02, 30, .002), np.arange(30, 300, .02)])

    def total(V, d, a, l):
        p = np.ones_like(w, complex); q = -1j * w
        for v in V:
            k = np.sqrt(w * w - v + 0j); c, s = np.cos(k * d), np.sin(k * d) / np.where(k == 0, 1, k)
            p, q = c * p + s * q, -k * k * s * p + c * q
        z = w * a; e = np.exp(1j * z)
        o, do = (e * (1 + 1j / z), e * (1j - 1 / z - 1j / z ** 2) * w) if l == 1 else \
            (e * (1 + 3j / z - 3 / z ** 2), e * (1j - 3 / z - 6j / z ** 2 + 6 / z ** 3) * w)
        r = abs((np.conj(o) * q - p * np.conj(do)) / (p * do - o * q))
        return np.trapezoid(-np.log(np.minimum(r, 1)) / w ** 2, w) / (PI * a)
    g = np.random.default_rng(3); most = [0, 0]
    for t in range(40):
        n, a, L, l = g.integers(1, 10), g.uniform(.5, 4), g.uniform(.3, 6), 1 + t % 2
        V = g.uniform(0, 3, n) if t > 1 else [0.]                      # the first two: nothing inside, all flat
        most[l - 1] = max(most[l - 1], total(V, L / n, a, l) * (2 if MUT == "half the reach" else 1))
        flat = most[0] if t == 0 else flat
    ok = .95 < flat < 1.01 and max(most) < 1.01
    v = np.concatenate([np.geomspace(.02, .1, 20)[:-1], np.arange(.1, 6, .01), np.arange(6, 60, .1)]); out = []

    def best(a, T):
        """most bits for E: tracks with l(l+1) < (w a)^2, each with its own bands, int dw/w^2 <= 2 pi a/63.6"""
        l = np.arange(1., int(60 * a) + 1); B = 2 * PI * a / LE; iv = np.trapezoid

        def at(be):
            f = -np.log(-np.expm1(-be * v)) * v * v; x = 1 / np.expm1(np.minimum(be * v, 700)); S = Y = 0
            for k in l:
                lo = math.sqrt(k * (k + 1)) / a
                if be * lo > 50 or lo > 59:
                    break
                r = np.where(v >= lo, f, -1.); q, top = 0., r.max()
                if iv(np.where(r > 0, 1 / v ** 2, 0), v) > B:
                    for _ in range(26):
                        m = (q + top) / 2; q, top = (m, top) if iv(np.where(r > m, 1 / v ** 2, 0), v) > B else (q, m)
                    q = top
                d = 2 * (2 * k + 1) * T / (2 * PI) * (r > q); S += iv(d * bits(x), v); Y += iv(d * x * v, v)
            return S / N, Y / E
        z = brentq(lambda z: math.log(max(at(math.exp(z))[1], 1e-300)), -4, 4, xtol=1e-3); return at(math.exp(z))[0]
    for nm, lo, hi in (("large l", 2.4, 2.9), ("small l", 4.1, 4.8)):
        f0, f1 = best(lo, WR[nm]), best(hi, WR[nm]); a = lo + (1 - f0) * (hi - lo) / (f1 - f0); ok &= f0 < 1 < f1
        out.append("%s %.1f" % (nm, a))
    f = best(74., WR["charges"]); ok &= abs(f - 1) < .04
    return ok, "tried: %.2f and %.2f of the bound at the most (l = 1, 2).  All colours over w: reach %.1f/w.  " \
        "All bits for E, " \
        "none back: reach at least %s, charges some 74 mouth radii" % (most[0], most[1], LE / (2 * PI), ", ".join(out))


def two(B, Om, tau, c=0., dt=.02, span=9.):
    """two rooms: tune B tanh(t/tau), bond Om sech(t/tau), and a shift c by the share gone over; the share left"""
    B, c = 0. if MUT == "no slide" else B, abs(c) if MUT == "either way" else c
    a, b, t = 1 + 0j, 0j, -span * tau; n = int(2 * span * tau / dt)

    def f(t, a, b):
        e = B * math.tanh(t / tau) + c * (abs(b) ** 2 - abs(a) ** 2); o = Om / math.cosh(t / tau)
        return -.5j * (e * a + o * b), -.5j * (o * a - e * b)
    for _ in range(n):
        k1 = f(t, a, b); k2 = f(t + dt / 2, a + dt / 2 * k1[0], b + dt / 2 * k1[1])
        k3 = f(t + dt / 2, a + dt / 2 * k2[0], b + dt / 2 * k2[1]); k4 = f(t + dt, a + dt * k3[0], b + dt * k3[1])
        a += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        b += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); t += dt
    return abs(a) ** 2


def q5():
    s = [two(1., 1., T) for T in (1., 2., 3.)]; law = [1 / math.cosh(PI * T / 2) ** 2 for T in (1., 2., 3.)]
    ok = all(abs(a / b - 1) < 1e-2 for a, b in zip(s, law)); err = (.05, .1); half = [two(0., 1 + e, 1.) for e in err]
    ok &= all(abs(a / math.sin(PI * e / 2) ** 2 - 1) < .01 for a, e in zip(half, err)) and s[2] < half[0] / 10
    off = 2 / PI * math.sqrt(EPS); need = math.log(4 / EPS) / PI; weak = 1 / (1 - math.sqrt(1 - .64))
    ok &= 20 < need < 21
    un = two(1., .8, 3.); lw = math.cosh(PI * 3 / 2 * .6) ** 2 / math.cosh(PI * 3 / 2) ** 2; ok &= abs(un / lw - 1) < .01
    rows = ", ".join("%s %.0e m" % (k, WR[k] * RH[k] / 2) for k in WR); rare = LE + math.log(100)
    return ok, "left behind by a swept passage, its slide as strong as its bond, 1, 2, 3 long: %s (law sech^2); " \
        "bond a " \
        "fifth weaker, 3 long: %.1e.  A half-turn 5 in 100 off leaves %.1e.  For 1 in 4e27: a half-turn right " \
        "to %.0e; a " \
        "sweep %.1f times as long, or %.0f if the bond may be a fifth weaker.  e^(-2 pi g^2/rate): %.1f in the " \
        "exponent, " \
        "%.0f times slower than for half, %.0f than for 99 in 100.  At %.1f all are over with chance %.2f.  " \
        "Rooms half a " \
        "write long: %s" % (", ".join("%.2g" % q for q in s), un, half[0], off, need, need * weak, LE, LE / LN2,
                            LE / math.log(100), rare, math.exp(-4e27 * math.exp(-rare)), rows)


def q6():
    T = 12.; r = {c: two(12., 1., T, c, .012, 9.) for c in (0., 6., -6.)}
    ok = r[-6.] < 1e-6 and r[6.] > .5 and .1 < r[0.] < .4
    return ok, "a slide 12 bonds wide, too fast by itself: %.2f is left behind.  If what goes over runs with " \
        "the slide " \
        "(shift 6 bonds): %.2f is left.  If it works against the slide, it keeps itself in tune: %.0e" % (
            r[0.], r[6.], r[-6.])


def q7():
    out, ok = [], True; l = np.array([1.]); G = lambda w: float(np.exp(hill("one face", l, np.array([w]))[1][0, 0]))
    for g, w in ((10, 10 / 23.2), (15, 15 / 23.2), (23, 23 / 23.2)):
        Gn = G(w); Rn = 1 - Gn
        for Go in (0., Gn):
            x, n, o = 1., 0., 0.
            for _ in range(20000):
                n += x * Gn; o += x * Rn * Go; x *= Rn * (1 - Go)
            ok &= abs(n - Gn / (1 - Rn * (1 - Go))) < 1e-9 and abs(n + o + x - 1) < 1e-9
            if Go:
                like = o
        goes = LE / -math.log(Rn); out.append("%d GeV: %.0f goes; with two like hills %.2f comes home" % (g, goes, like))
        ok &= abs(like - Rn / (1 + Rn)) < 1e-6 and goes > 1
    k = G(.09) / .09 ** 6; gate = (EPS / k) ** (1 / 6) if MUT != "a gate ajar" else .3
    leak = k * gate ** 6; ok &= leak * 4e27 < 1.01 and abs(G(.18) / G(.09) / 64 - 1) < .35
    many = []
    for nm, T in WR.items():
        e = [light("one face", T, 1., True, n)[0] for n in (1, 3, 10, 30, 100)]
        ok &= all(a >= b - 1e-6 for a, b in zip(e, e[1:])) and e[3] < 1.1 * e[4] and e[0] > 1.4 * e[4]
        many.append("%s %s, a throat short of shut by %.0e" % (nm, ", ".join("%.2f" % v for v in e),
                                                              (2 * PI / T) ** 2 / 2))
    d = .01; way = quad(lambda x: (x * x + 1 + d * d) / (x * x + d * d) - 1, -np.inf, np.inf, points=None)[0]
    ok &= abs(way * d / PI - 1) < 1e-6                                 # light's own length across such a throat: pi/d
    return ok, "near end shut, lowest wave: %s.  Our gate may let by 1 in 4e27: a mouth some %.0e as wide (for one " \
        "unit), or none.  Least light in E, no quantum left inside after 1, 3, 10, 30, 100 goes, and the throat whose " \
        "length for light holds half a write: %s" % ("; ".join(out), gate, "; ".join(many))


def q8():
    rows, ok = [], True; read = {"charges": 16.1, "small l": 5.2, "large l": 4.4}
    for nm, T in WR.items():
        r = {b: light("one face", T, b) for b in (1., 3., 6., 10.)}; CACHE["w" + nm] = r[1.][1]
        ok &= abs(r[1.][0] / read[nm] - 1) < .04 and r[10.][0] < r[6.][0] < r[3.][0] < r[1.][0]
        rows.append("%s: " % nm + ", ".join("%g wide %.2f (%.2f let in)" % (b, v[0], v[1]) for b, v in r.items()))
    ok &= light("one face", WR["large l"], 10.)[1] < 1.03
    e = light("empty", WR["large l"], 8.)[1], light("empty", WR["large l"], 12.)[1]; ok &= 1 < e[1] < e[0] < 1.3
    return ok, "least light in E with not one quantum back at position n (one face at both): %s.  Empty mouths, " \
        "large l: 8 " \
        "wide %.2f, 12 wide %.2f let in" % ("; ".join(rows), e[0], e[1])


def q9():
    # own units of position n's mouth: N bits at its own size weigh E whatever its gravity; b its size, g its G x l
    rows, ok = [], True
    for nm, T in WR.items():
        f = {b: b * light("one face", T, b, False)[0] for b in (.5, 1., 4.)}  # least light over that weight
        ok &= all(v > 3.5 for v in f.values()) and f[.5] < f[1.] < f[4.]; room = f[1.]
        m = 1.5 * room if MUT != "no weight lost" else room            # sqrt(g m) wide while the weight m is paid out
        g = 1.; M = m ** (2 / 3); x = np.linspace(0, M, 200001)[1:]
        paid = np.trapezoid(np.sqrt(g * x) / f[1.], x); ok &= abs(paid - 1) < 2e-3   # every bit out as the weight ends
        rows.append("%s short %.1f times (half as wide %.1f, 4 times %.1f), room for %.1f N at least, %.1f as " \
            "it shrinks; "
                    "with our gravity %.1f E" % (nm, f[1.], f[.5], f[4.], room, m, M))
    b = {k: light("one face", WR["large l"], k)[1] for k in (8., 10.)}
    z = brentq(lambda z: math.log(light("one face", 10 ** z, 1., False)[0]), 38, 40.5, xtol=.02)
    ok &= 39.5 < z < 40.3
    return ok, "; ".join(rows) + ".  Just E's weight and %s.  E would do in a write of %.0e clocks, %.0e longest" % (
        ", ".join("%g wide: G x l %.0f times ours, room for %.0f N" % (k, k * k / v, k * v) for k, v in b.items()),
        10 ** z, 10 ** z / WR["large l"])


def q10():
    s = np.arange(-150, 150, .02); out, ok = [], True
    for p in (1., 2., 4.):
        w = .45; a = numerov((2 / (s * s + 4 * p * p))[:, None], .02, np.array([w]))[1][0, 0]
        q = p if MUT != "no pull" else 1.; b = numerov((2 / (s * s + 4))[:, None], .02, np.array([q * w]))[1][0, 0]
        ok &= abs(a / b - 1) < 2e-2; out.append("%g: %.2g" % (p, a))
    g = np.random.default_rng(5); least = 9.; n = 0
    for _ in range(200000):
        A, m1, m2 = g.uniform(.5, 12), g.uniform(0, 12), g.uniform(0, 12)   # throat^2 and weights, in E
        if m1 < A and m2 < A:
            p = math.sqrt((1 - m2 / A) / (1 - m1 / A))
            if p > 1.2 and m2 >= p:
                n += 1; least = min(least, A / p, m1 / p)
    ok &= n > 500 and least > 1
    # a voltage that lifts a charge from 0.5 to 3 units within a mouth's radius, against the field that tears out pairs
    tear = .51099895e6 ** 2 / (1.973269804e-7); volts = [2.5 * u * 1e9 / x / tear for u, x in zip(U, (8.5e-18, 2.1e-16))]
    ok &= abs(tear / 1.323e18 - 1) < 1e-3 and min(volts) > 1e6
    return ok, "far clocks slower by 1, 2, 4 than ours: at 10 GeV back %s, just as light so many times bluer.  It " \
        "arrives that much bluer, and position n's mouth pays that much more.  Thin throats tried that can pay: %d; " \
        "every one has a room and both weights over (pull) x W.  A voltage for charges: %.0e, %.0e times what tears " \
        "out pairs" % (
            (", ".join(out), n) + tuple(volts))


def tone(shape, L2, w):
    """lowest tone: the wave that only leaves, from both ends (the line turned in the complex plane), met at y = 1"""
    fe = lambda y: y / (1 + y); fb = lambda y: y ** 3 / ((1 + y) * (1 + y * y)); fr = lambda y: y * y / (1 + y + y * y)
    F, w0, ch, lo = {"one face": (fe, 1., -2, 8.), "empty": (fe, 0., 0, 16.), "cold bounce": (fb, .96, -.5, 2.5),
                     "cold room": (fr, .6, -1, 4.2),
                     "strings": (lambda y: (1 - 1 / np.sqrt(1 + y)) ** 2, 0., -1, 4.2)}[shape]
    paths = []
    for side in (-1, 1):
        q = np.linspace(8. if side > 0 else -lo, 0, 4001); c = .5 * (2 if side > 0 else ch); t = np.tanh(q / 1.5)
        y = np.exp(q + 1j * c * t * t); f = F(y); J = y * (1 + 1j * c * 2 * t * (1 - t * t) / 1.5) / (
            2 * np.sqrt(1 + y - w0 ** 2) * f)
        paths.append((side, 2 * (q[1] - q[0]), J.tolist(), (L2 * f / (1 + y)).tolist()))

    def miss(w):
        g2 = []
        for side, h, J, V in paths:
            g = 1j * w * side * (-1 if MUT == "a wave comes in too" and side > 0 else 1)
            for i in range(0, 4000, 2):
                a = J[i] * (V[i] - w * w - g * g); u = g + h / 2 * a; b = J[i + 1] * (V[i + 1] - w * w - u * u)
                u = g + h / 2 * b; d = J[i + 1] * (V[i + 1] - w * w - u * u); u = g + h * d
                g += h / 6 * (a + 2 * b + 2 * d + J[i + 2] * (V[i + 2] - w * w - u * u))
            g2.append(g)
        return g2[0] - g2[1]
    a, b = w, w * (1.01 + .01j); fa, fb_ = miss(a), miss(b)
    for _ in range(20):
        a, b, fa = b, b - fb_ * (b - a) / (fb_ - fa), fb_
        if abs(b - a) < 1e-8:
            break
        fb_ = miss(b)
    return complex(b)


def q11():
    rows, ok, most = [], True, 0
    for nm, g in (("empty", .58 - .32j), ("one face", .63 - .22j), ("cold bounce", .49 - .22j),
                  ("cold room", .51 - .24j),
                  ("strings", .33 - .085j)):
        a = tone(nm, 2., g); life = -1 / (2 * a.imag); most = max(most, life); ok &= abs(a - g) < .02
        rows.append("%s %.3f %.3fi: %.1f, %.2f GeV, energy e-fold in %.1f clocks, last quantum of E's worth in %.0f" % (
            nm, a.real, a.imag, a.real * U[0], a.real * U[1], life, life * LE))
    a = tone("one face", 39., 3.1 - .25j); ok &= abs(a - (3.1028 - .2481j)) < 2e-3
    x = tone("one face", 6., 1.18 - .24j); ok &= abs(x ** 2 - 1.5 * (1 - 0j)) < .7 and abs(x.imag + .354 * .675) < .01
    ok &= most < 10
    return ok, "; ".join(rows) + ".  With the large mouth's lines, light's other joint wave: %.2f GeV, gone in " \
        "%.1f clocks; the " \
        "first has no hill and no tone.  A tone is some %.0e times too slow for the bounce" % (
            a.real * U[1], -1 / (2 * a.imag), 1 / (7e-9 * 2 * a.real))


def shake(w, Om, h, m=3, H=.05, far=80):
    n = np.arange(-m, m + 1); wn = w + n * Om; M = 2 * m + 1; sg = np.sign(wn); I = np.eye(M); c = H * H / 12
    s = np.arange(-far, far + H / 2, H); V = 2 / (s * s + 4)
    C = I + h / 2 * (np.eye(M, k=1) + np.eye(M, k=-1) * (MUT != "only down"))
    Q = lambda i: np.diag(wn ** 2) - V[i] * C; K = lambda i: np.sqrt(np.maximum(wn ** 2 - V[i], 1e-12)) * sg; keep = []
    a = np.diag(1 / np.sqrt(abs(K(0)))).astype(complex)
    y = np.diag(np.exp(-.5j * H * (K(0) + K(1))) / np.sqrt(abs(K(1))))
    Fa, Fb = (I + c * Q(0)) @ a, (I + c * Q(1)) @ y
    for i in range(2, len(s)):
        Fa, Fb = Fb, 12 * y - 10 * Fb - Fa; y = np.linalg.solve(I + c * Q(i), Fb)
        if i >= len(s) - 5:
            keep.append(y)
    d = (keep[0] - 8 * keep[1] + 8 * keep[3] - keep[4]) / (12 * H); k = K(len(s) - 3)[:, None]
    r = np.sqrt(abs(k)); y = keep[2]
    x = np.linalg.solve((y * r + 1j * d * r / k) / 2, I[:, m]); b = (y * r - 1j * d * r / k) / 2 @ x
    o, b = abs(x) ** 2, abs(b) ** 2
    return o[sg > 0].sum(), b[sg > 0].sum(), (sg * (o + b)).sum(), (abs(wn) * (o + b)).sum() / w


def q12():
    q = {k: shake(*k) for k in ((.43, .3, 0.), (.43, .3, .3), (.65, .633, 0.), (.65, .633, .05), (.65, .633, .3),
                                (.65, 1.3, .3),
                                (2.5, 1.3, 0.), (2.5, 1.3, .3))}
    ok = all(abs(v[2] - 1) < 1e-4 for v in q.values()); a = q[.65, 1.3, .3]
    ok &= a[0] + a[1] > 1.2 and a[3] > 1.3 and q[.43, .3, .3][0] < .06 and q[2.5, 1.3, .3][1] > 5 * q[2.5, 1.3, 0.][1]
    return ok, "small mouth, lowest wave, a tone that shakes the hill by 5 or 30 in 100.  10 GeV: over %.3f, by " \
        "30 %.3f.  15 " \
        "GeV at the mouth's own tone: %.3f, by 5 %.3f, by 30 %.3f.  At twice its colour, by 30: over %.2f and " \
        "back %.2f of what " \
        "came, so %.2f new quanta each, %.1f times the energy.  At 58 GeV back %.1e, by 30 %.1e" % (
            q[.43, .3, 0.][0], q[.43, .3, .3][0], q[.65, .633, 0.][0], q[.65, .633, .05][0], q[.65, .633, .3][0],
            a[0], a[1],
            a[0] + a[1] - 1, a[3], q[2.5, 1.3, 0.][1], q[2.5, 1.3, .3][1])


def q13():
    def ring(d, l):
        L2 = l * (l + 1.); a2 = 1 + d * d; f = lambda x: L2 * (x * x + d * d) / (x * x + a2) ** 2
        J = lambda x: (x * x + a2) / (x * x + d * d) if MUT != "plain length" else 1.; xt = math.sqrt(1 - d * d)

        def act(w):
            i = brentq(lambda x: f(x) - w * w, 0, xt)
            return i, 2 * quad(lambda t: math.sqrt(max(w * w - f(i * math.sin(t)), 0)) * J(i * math.sin(t)) * i *
                               math.cos(t),
                               0, PI / 2, limit=200)[0]
        lo, hi = math.sqrt(f(0.)) * (1 + 1e-9), math.sqrt(L2) / 2 * .99999
        if act(hi)[1] < PI / 2:
            return None
        w = brentq(lambda w: act(w)[1] - PI / 2, lo, hi); i = act(w)[0]
        o = brentq(lambda x: f(x) - w * w, xt, 1e4 * l + 10); m, r = (o + i) / 2, (o - i) / 2
        K = quad(lambda t: math.sqrt(max(f(m + r * math.sin(t)) - w * w, 0)) * J(m + r * math.sin(t)) * r * math.cos(t),
                 -PI / 2, PI / 2, limit=200)[0]
        T = 2 * quad(lambda t: w / math.sqrt(max(w * w - f(i * math.sin(t)), 1e-30)) * J(i * math.sin(t)) * i *
                     math.cos(t),
                     0, PI / 2, limit=200)[0]
        return w, (math.log(T) + 2 * K) / math.log(10)
    out, ok, want = [], True, math.log10(2.2e28)
    for d, first in ((.05, 6), (.2, 12), (.5, 38)):
        a, b = ring(d, first), ring(d, first - 1); ok &= bool(a and b) and a[1] > want > b[1]
        out.append("throat %.3f: l = %d, %.0f; %.1f GeV (1e%.0f clocks)" % (math.sqrt(1 + d * d), first, a[0] * U[0],
                                                                            a[0] * U[1], a[1]))
    return ok, "first tone at the throat that outlasts a write of 2.2e28 clocks: " + "; ".join(out)


def q14():
    # a mouth that takes light in, or gives it off, one way, bit by bit: its speed (energies as seen from far off)
    def push(m, W, sign, n=20000):
        e, p = m, 0.                                                  # energy and momentum of the mouth
        for _ in range(n):
            e, p = e + sign * W / n, p + (W / n if MUT != "no push" else 0.)
        return p / e, math.sqrt(max(e * e - p * p, 0))
    a, b = push(1., 1., 1), push(2., 1., -1); ok = abs(a[0] - .5) < 1e-9 and abs(b[0] - 1.) < 1e-9 and b[1] < 1e-3
    c = push(2., .75, -1); ok &= abs(c[0] - .6) < 1e-9 and abs(c[1] - 1) < 1e-9
    return ok, "E of light from one side into a mouth of E sets it off at %.2f of light's speed.  A mouth of 2 " \
        "E that sends " \
        "0.75 E one way goes back at %.2f with E left at rest, and with E sent nothing is left.  From all sides " \
        "evenly: no " \
        "push" % (a[0], c[0])


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14]
MUTANTS = [("one bump", q1), ("first power", q2), ("alike rooms", q3), ("half the reach", q4), ("no slide", q5),
           ("either way", q6), ("a gate ajar", q7), ("ours for theirs", q8), ("no weight lost", q9), ("no pull", q10),
           ("a wave comes in too", q11), ("only down", q12), ("plain length", q13), ("no push", q14)]


def run(show):
    good = 0
    for i, f in enumerate(CHECKS, 1):
        t = time.time(); ok, txt = f(); good += ok
        print("Q%d %s%s" % (i, "ok" if ok else "FAILS", "  " + txt if show or not ok else ""),
              "(%.1f s)" % (time.time() - t))
    print("%d of %d checks hold" % (good, len(CHECKS))); return good == len(CHECKS)


def mutants():
    global MUT
    n = 0
    for nm, f in MUTANTS:
        MUT = nm
        try:
            bad = not f()[0]
        except (ValueError, ZeroDivisionError):
            bad = True
        MUT = None; n += bad; print("mutant '%s' %s" % (nm, "caught" if bad else "SURVIVES"))
    print("%d of %d mutants caught" % (n, len(MUTANTS))); return n == len(MUTANTS)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--mutants" in a:
        sys.exit(0 if mutants() else 1)
    good = run("--selftest" not in a)
    if "--selftest" in a:
        good = mutants() and good
    sys.exit(0 if good else 1)
