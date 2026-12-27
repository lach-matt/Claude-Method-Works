#!/usr/bin/env python3
"""open_light_761.py -- item 761, the lot "light" (O002, O044, O057, O066, O067, O068), for the hole and for the coin of 758.

Units: r_h = c = hbar = 1 (r_h: the radius of a hole of the README's energy E; a clock is r_h/c); weights in E.  Side i
of the coin is f_i = 1 - M_i/r^2 + c/r^4, c from lines that run through the throat; the throat, radius a, is thin and
light passes it without touching (assumed, as in coin_758.py).  q_i = sqrt(f_i(a)) is a side's gate.
COMPUTED here:
  L1  how light's waves get through a coin; against the skeptic's table (CHECK-758.md M1: 2, 58, 85, 94 in 100)
  L2  (exact) N bits in just E, through an opening wide against the waves: light at twice the hole's heat, 1/pi
  L3  the time N bits take with just E, for coins of several widths, and for the coin of 760's claim C
  L4  the same with K times E and as much light back (claim D): the time falls as K^-3 and faster
  L5  the pull by which focused light holds a coin's mouth, a weightless one too; the hole as control (0.105, 0.190)
  L6  a mouth that weighs nothing: after n quanta its centre of weight runs at 1/sqrt n (exact); the throat has to go
      with it once the push times the time beats E r_h (deduced); the least weight for a feed that follows it from D
  L7  (exact) every lump of light that goes through, either way, kicks the throat INWARD by e/(2 a^2)
  L8  a stream that wobbles at the throat's own beat: how far the size moves; it hangs on the weight, not on the time
  L9  a coin that runs off (no lines): from how near it has to be steered, and with how much light
  L10 narrow gates: light's delay in a cold throat, pi/(2q); the least gate; the bill when the two streams take turns
  L11 light that meets light: what is lost, against K, with and without the light that comes back
  L12 the opening against the best focus: how wide, how heavy, how fast
  L13 a start too fast for the light's hold: caught by brighter light, let down slowly, it ends calmer by sqrt F
  L14 bills: light on the way at one time; light that carries a mouth's weight at 1 g
  L15 the light's hold on a coin's mouth against the kicks of both streams, K = 1 and 4; the hole caught at 16 times the
      power (drag and kicks by mouth_light.py's own formulas, imported by path and never copied)
  L16 a near-cold coin of the README's own size with the light in turns: gates, size, colours, weights, far clocks
READ from the record: r_h, N (706), E (702), the hadron cross-section 370 nb (720), the hole's hold (mouth_light.py), its
write and power (720).  READ in print: 0.59 nm for a crossed pair of lenses at 17 keV (2006.00297, p. 26).
ASSUMED: a perfect focus from all sides, light of one heat in the waves of which more than a set share gets through; each
kick independent; the holder's law p = p0 + eta (sigma - sigma0).
Run: python3 open_light_761.py [--selftest | --mutants | --table]        (selftest some 30 s)
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import spherical_jn, spherical_yn

sys.dont_write_bytecode = True
PI2, HB, C = 2 * math.pi, 1.0545718e-34, 2.99792458e8
RH = {"small": 8.49e-18, "large": 2.135e-16}
N = 2.5e28; NLN = N * math.log(2); E0 = 3 / (4 * math.pi) * NLN                 # E r_h/(hbar c), five dimensions
MUT = None
CLAIM_C = (0.99, 0.69, 1.71, 1.1 * 0.99 ** 4); EVEN = (1.0, 1.2, 1.2, 1.1)


def area(y, x):
    return float(np.trapezoid(y, x))


def joule(size):
    return E0 * HB * C / RH[size]


# ---- light's waves through a coin -----------------------------------------------------------------------------------
def leg(M, c, a, w, top, R=40.0, n=1300):
    """one side: what far in- and outgoing waves belong to (u, du/dr*) = (1, 0) and (0, 1) at the throat"""
    f = lambda r: 1 - M / r ** 2 + c / r ** 4
    j = np.arange(1, top + 1.0); L = j * (j + 1)
    x = np.linspace(math.log(a), math.log(R), n + 1); h = x[1] - x[0]
    U = np.zeros((2, len(w), top)); V = np.zeros_like(U); U[0] = 1; V[1] = 1; w2 = (w ** 2)[None, :, None]

    def rhs(s, U, V):
        r = math.exp(s); F = f(r)
        return r / F * V, r * (L / r ** 2 - w2 / F) * U
    for s in x[:-1]:
        a1, b1 = rhs(s, U, V); a2, b2 = rhs(s + h / 2, U + h / 2 * a1, V + h / 2 * b1)
        a3, b3 = rhs(s + h / 2, U + h / 2 * a2, V + h / 2 * b2); a4, b4 = rhs(s + h, U + h * a3, V + h * b3)
        U = U + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4); V = V + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    z = (w * (R - quad(lambda r: 1 / f(r) - 1, R, np.inf)[0]))[:, None]; W = w[:, None]
    jj = np.arange(1, top + 1)[None, :]
    J, Y, dJ, dY = spherical_jn(jj, z), spherical_yn(jj, z), spherical_jn(jj, z, True), spherical_yn(jj, z, True)
    h1, h2 = z * (J + 1j * Y), z * (J - 1j * Y)
    d1, d2 = W * ((J + 1j * Y) + z * (dJ + 1j * dY)), W * ((J - 1j * Y) + z * (dJ - 1j * dY))
    det = h2 * d1 - h1 * d2
    return (U * d1 - h1 * V) / det, (h2 * V - U * d2) / det


def coin(a, M1, M2, c, w, top):
    """light of our colour w sent in at our side: S, what comes back; G, the share that goes over; the new colour"""
    f = lambda M: 1 - M / a ** 2 + c / a ** 4
    q1, q2 = math.sqrt(f(M1)), math.sqrt(f(M2)); x = q2 / q1
    i1, o1 = leg(M1, c, a, w, top); i2, o2 = leg(M2, c, a, w * x, top)
    be = -i2[0] / i2[1]; over = o2[0] + be * o2[1]; b1 = -be * q1 / q2          # nothing comes in on the far side
    if MUT == "L1": b1 = -b1
    I, O = i1[0] + b1 * i1[1], o1[0] + b1 * o1[1]
    return O / I, abs(over / I) ** 2, x


def bits(m):
    m = np.maximum(m, 1e-290)
    return (m + 1) * np.log1p(m) - m * np.log(m)


def flow(w, G, T, cut):
    """a clock: weight over, bits over (in units of ln 2 = 0.69), quanta over, weight sent; light at heat T"""
    j = np.arange(1, G.shape[1] + 1.0); n = 1 / np.expm1(np.minimum(w / T, 600))[:, None] * (G > cut)
    g = 2 * (2 * j + 1)
    s = lambda y: area((g * y).sum(1), w) / PI2
    return s(G * n * w[:, None]), s(bits(G * n)), s(G * n), s(n * w[:, None])


def grid(T, a):
    top = max(5.0, 17 * T)
    return np.linspace(0.08, top, 64), int(1.5 * top * a) + 3


def write(shape, K=1.0, cut=0.5, steps=5, still=False):
    """light of one heat brings N bits over with the weight K E: its heat, the clocks, sent over gone over, quanta/E"""
    a, A, B, c = shape; f = lambda M: 1 - M / a ** 2 + c / a ** 4; st = []
    w, top = grid(1.05 * K / math.pi, a)
    for _ in range(0 if still else steps):
        dm = K / steps; Am = A + dm / 2; Bm = B - dm / 2 * math.sqrt(f(B) / f(A)); st.append((Am, Bm))
        A, B = A + dm, B - dm * math.sqrt(f(Bm) / f(Am))
    Gs = [coin(a, p, q, c, w, top)[1] for p, q in (st or [(A, B)])]

    def tot(T):
        r = [flow(w, G, T, cut) for G in Gs]
        return [sum(v) / len(r) for v in zip(*((1 / x[0], x[1] / x[0], x[3] / x[0], x[2] / x[0]) for x in r))]
    T = brentq(lambda T: tot(T)[1] * K - NLN / E0, 0.2 * K / math.pi, 1.5 * K / math.pi, xtol=1e-5)
    t = tot(T)
    return {"T": T, "clocks": K * E0 * t[0], "sent": t[2], "quanta": K * t[3], "P": 1 / t[0]}


def hold(w, S, G, T, cut):
    """the spring K over P/(c r_h) (formula READ: mouth_held.py H2, mouth_light.py A4)"""
    j = np.arange(1, S.shape[1] + 1.0); c = (j * (j + 2) / (3 * (j + 1)))[:-1]
    n = 1 / np.expm1(w / T)[:, None] * (G > cut)
    if MUT == "L5": S = S.conj()
    k = -4 * area((c * (n[:, :-1] - n[:, 1:]) * (S[:, 1:] * S[:, :-1].conj()).imag).sum(1) * w ** 2, w) / PI2
    return k / flow(w, G, T, cut)[0]


# ---- the thin throat ------------------------------------------------------------------------------------------------
class Throat:
    def __init__(s, shape, eta):
        s.a, A, B, s.c = shape; q1, q2 = math.sqrt(s.f(s.a, A)), math.sqrt(s.f(s.a, B)); s.eta = eta
        s.S0 = -(q1 + q2) / s.a; P0 = ((s.fp(s.a, A) / q1 + s.fp(s.a, B) / q2) / 2 - 2 * s.S0) / 3
        s.K, s.own, s.q, s.M = s.S0 + P0, 2 * s.a ** 2 * (q1 + q2), (q1, q2), (A, B)

    def f(s, r, M): return 1 - M / r ** 2 + s.c / r ** 4

    def fp(s, r, M): return 2 * M / r ** 3 - 4 * s.c / r ** 5

    def slope(s, r):
        y = (s.a / r) ** (3 * (1 + s.eta))
        return -(s.S0 + s.K / (1 + s.eta) * (y - 1)) + 3 * s.K * y

    def acc(s, r, v, A, B):
        b1, b2 = math.sqrt(s.f(r, A) + v * v), math.sqrt(s.f(r, B) + v * v)
        return (s.slope(r) - s.fp(r, A) / 2 / b1 - s.fp(r, B) / 2 / b2) / (1 / b1 + 1 / b2)

    def beat2(s, h=1e-5): return -(s.acc(s.a + h, 0, *s.M) - s.acc(s.a - h, 0, *s.M)) / 2 / h


def wobble(shape, eta, W, T, m, both):
    """W goes over each way in T of the holder's clocks, m deep at the throat's own beat: the size moves, over W"""
    t = Throat(shape, eta); om = math.sqrt(t.beat2()); dt = 0.03; x, v = t.a, 0.0; A, B = t.M; top = 0.0
    sign = -1 if MUT != "L8" else 0
    for k in range(int(T / dt)):
        r1 = W / T * (1 + m * math.sin(om * k * dt)) * dt; r2 = r1 if both else W / T * dt
        q1, q2 = math.sqrt(t.f(x, A)), math.sqrt(t.f(x, B)); e1, e2 = r1 / q1, r2 / q1
        v += t.acc(x, v, A, B) * dt + sign * (e1 + e2) / (2 * x * x); x += v * dt
        A += (e1 - e2) * q1; B -= (e1 - e2) * q2; top = max(top, abs(x - t.a))
    return top / W


# ---- the checks -----------------------------------------------------------------------------------------------------
def l1():
    w = np.array([1.035, 2.0]); g = [coin(a, 0.0, 1.0, 0.0, w, 3)[1][0, 0] for a in (1.05, 1.25, math.sqrt(2), 1.6)]
    S, G, _ = coin(*CLAIM_C, w, 4)
    ok = all(abs(x - y) < 0.03 for x, y in zip(g, (0.02, 0.58, 0.85, 0.94))) and abs(abs(S) ** 2 + G - 1).max() < 1e-3
    return ok, "the first light over at a = 1.05, 1.25, 1.41, 1.6: %s; none is lost" % ", ".join("%.2f" % x for x in g)


def l2():
    S = math.pi ** 2 / 2; E = 3 * math.pi / 8                                    # times r_h^3/G5; bits, weight of it
    T = 4 * E / (3 * S) * (1 if MUT != "L2" else 1.5); wide = write((3.0, 0.0, 1.0, 0.0))
    return abs(T * math.pi - 1) < 1e-12 and abs(wide["T"] * math.pi - 1) < 0.05, \
        "T = 4E/3S = %.4f = 1/pi, twice 1/(2 pi); through a coin 3 wide %.3f" % (T, wide["T"])


def l3():
    o = {k: write(v) for k, v in (("1.41", (math.sqrt(2), 0.0, 1.0, 0.0)), ("2", (2.0, 0.0, 1.0, 0.0)), ("C", CLAIM_C))}
    if MUT == "L3": o["C"]["clocks"] /= 10
    ok = 8e28 < o["1.41"]["clocks"] < 1.2e29 and 3.4e28 < o["2"]["clocks"] < 5e28 and 2e29 < o["C"]["clocks"] < 4e29
    return ok, "; ".join("%s: %.2f of the hole's heat, %.1e clocks, %.0f min, %.0f h, %.2f sent for 1 over" % (
        k, v["T"] * PI2, v["clocks"], v["clocks"] * RH["small"] / C / 60, v["clocks"] * RH["large"] / C / 3600,
        v["sent"])
        for k, v in o.items())


def l4():
    r = {K: write(EVEN, K, still=True) for K in (1, 2, 4)}; t = [r[K]["clocks"] for K in (1, 2, 4)]
    p = math.log(t[1] / t[2], 2) if MUT != "L4" else math.log(t[1] / t[2], 4)
    return 2.8 < p < 3.3 and t[0] / t[1] > 8, "K = 1, 2, 4: %s clocks; the last step falls as K^-%.1f" % (
        ", ".join("%.1e" % x for x in t), p)


def l5():
    w = np.linspace(0.08, 5.0, 90); T = 0.32; r = {}
    for k, s in (("weightless", (math.sqrt(2), 0.0, 1.0, 0.0)), ("in flat space", (1.0, 0.0, 0.0, 0.0)), ("C", CLAIM_C),
                 ("even", EVEN)):
        S, G, _ = coin(*s, w, 11); r[k] = [hold(w, S, G, T, q) for q in (0.5, 0.1)]
    S, G, _ = coin(1.0005, 1.0, 1.0, 0.0, w, 11)                                 # not a hole: both hills; only its sign
    ok = all(0 < x < y for x, y in r.values()) and 0.05 < r["weightless"][0] < 0.07
    return ok, "K over P/(c r_h), cut at a half and a tenth: %s (the hole: 0.10, 0.19, READ)" % "; ".join(
        "%s %.2f, %.2f" % (k, *v) for k, v in r.items())


def l6():
    rng = np.random.default_rng(6); n = 4000; u = rng.normal(size=(200, n, 3))
    u /= np.linalg.norm(u, axis=2)[:, :, None]
    p = np.cumsum(u, axis=1); v = np.sqrt((p ** 2).sum(2)); law = {}
    for m in (100, 1000, 4000):
        law[m] = math.sqrt((v[:, m - 1] ** 2).mean()) / m * math.sqrt(m) * (1 if MUT != "L6" else math.sqrt(m) / 10)
    D = 0.02                                                                     # kicks a clock, just E in 2e29 clocks
    need = {k: [math.sqrt(D / 3) * (2 * d / RH[k]) ** 1.5 / E0 for d in (1.0, 10.0)] for k in RH}
    ok = all(abs(x - 1) < 0.1 for x in law.values()) and 0.01 < need["small"][1] < 0.2
    return ok, "speed x sqrt n: %s; followed from 1 and 10 m a mouth weighs %.0e, %.0e E (small), %.0e, %.0e (large)" \
        % (", ".join("%.2f" % x for x in law.values()), *need["small"], *need["large"])


def l7():
    out = []; t = Throat(CLAIM_C, 1 / 3); a = t.a; A, B = t.M; e = 1e-5
    b = lambda v, A, B: math.sqrt(t.f(a, A) + v * v) + math.sqrt(t.f(a, B) + v * v)
    for v in (0.05, -0.05):
        b1, b2 = math.sqrt(t.f(a, A) + v * v), math.sqrt(t.f(a, B) + v * v)
        for way in (1, -1):                                                      # met by the holder with energy e
            A2, B2 = A + way * e * (b1 - way * v), B - way * e * (b2 + way * v)
            new = brentq(lambda x: b(x, A2, B2) - b(v, A, B), v - 0.02, v + 0.02, xtol=1e-15); out.append((new - v) / e)
    law = -1 / (2 * a * a) * (1 if MUT != "L7" else -1)
    return all(abs(x / law - 1) < 1e-3 for x in out), "kick over energy, both ways, throat opening or closing: %s; " \
        "law -1/(2a^2) = %.4f" % (", ".join("%.4f" % x for x in out), law)


def l8():
    r = [wobble(EVEN, 1 / 3, 1e-2, T, 1.0, both) for T in (300.0, 1200.0) for both in (True, False)]
    still = wobble(EVEN, 1 / 3, 1e-2, 1200.0, 0.0, True)
    return abs(r[0] / r[2] - 1) < 0.05 and 0.6 < r[2] < 0.75 and 0.3 < r[3] < 0.4 and still < 0.01, \
        "size moves %.2f per E if both streams wobble fully, %.2f if one does (%.2f, %.2f in a quarter of the time); " \
        "%.4f if none" % (r[2], r[3], r[0], r[1], still)


def l9():
    t = Throat((math.sqrt(2), 0.5, 0.5, 0.0), 1.0); k = math.sqrt(-t.beat2()); q = t.q[0]
    m = 2 * t.a ** 2 * (1 / t.q[0] + 1 / t.q[1]) * E0; jit = math.sqrt(1 / (2 * m * k))
    if MUT == "L9": jit = 1e-60
    clocks = math.log(0.1 * t.a / jit) / k / q; near = clocks / 2
    P = 2 * t.a ** 2 * k * k * jit * q * q                                       # E a far clock, all pushed inward
    return 10 < near < 25 and P > 1e-15, "grows %.2f e-folds a clock; from its own unrest, %.0e, to a tenth in %.0f: " \
        "steered from within %.0f r_h (%.0e, %.0e m); light would have to go through at %.0e E a clock" % (
            k * q, jit, clocks, near, near * RH["small"], near * RH["large"], P)


def delay(q):
    """clocks from r = 3 to the throat, a = 1, in a cold shape with the gate q"""
    f = lambda y: ((1 + y) ** 2 - 1) ** 2 / (1 + y) ** 4 + q * q / (1 + y) ** 2
    return quad(lambda s: math.exp(s) / f(math.exp(s)), math.log(q * 1e-6), math.log(2.0), limit=400)[0]


def l10():
    r = [delay(q) * q for q in (1e-3, 1e-6, 1e-9)]; lim = math.pi / 4 if MUT != "L10" else math.pi
    P = [1 / 4e28, 13 / 1.8e25]; q = [(math.pi / 2 * p) ** (1 / 3) for p in P]
    turns = {t: 4 * math.sqrt(t / 3000) for t in (1e-9, 1e-6, 1e-3, 1.0, 300.0)}
    ok = all(abs(x / lim - 1) < 5e-3 for x in r[1:]) and 2e-10 < q[0] < 5e-10
    return ok, "delay x gate %.3f (pi/4) a side; least gate %.0e to %.0e, the holder's own %.0e to %.0e E; turns %s" % (
        r[-1], *q, 4 * q[0], 4 * q[1], ", ".join("%.0e s: %.0e E" % kv for kv in turns.items()))


def lost(size, K, back):
    """the share of the README's quanta that turn into other things where light meets light, over a way of 2 r_h"""
    gev = HB * C / 1.602177e-10 / RH[size]; T = K / math.pi
    n = 2 * 1.2020569 / math.pi ** 2 * T ** 3 * (2 if back else 1)
    s = 2 * (2.7 * T) ** 2
    pair = lambda m: 4 * math.pi / 137.036 ** 2 * max(math.log(s * (gev / m) ** 2) - 1, 0) / s
    had = 3.7e-35 / RH[size] ** 2 * (1 if MUT != "L11" else 0)
    return 2 * n * (sum(pair(m) for m in (0.511e-3, 0.1057, 1.777)) + had)


def l11():
    r = {(k, K): (lost(k, K, False), lost(k, K, True)) for k in RH for K in (1, 2, 4, 8)}
    most = {k: brentq(lambda K: lost(k, K, False) - 0.01, 0.1, 60) for k in RH}
    ok = 0.005 < r["small", 1][0] < 0.012 and r["large", 1][0] < 5e-4 and 6 < most["large"] < 13
    return ok, "lost alone: %s; one in 100 at K = %.1f (small), %.0f (large); twice that with light coming back" % (
        ", ".join("%s K %d %.0e" % (*k, v[0]) for k, v in r.items()), most["small"], most["large"])


def l12():
    wave = {k: PI2 / (2.7 / math.pi) * v for k, v in RH.items()}; F = 0.59e-9     # a wave of the README's light; a lens
    if MUT == "L12": F = 0.59e-15
    miss = {k: F / v for k, v in wave.items()}; a = F / 2 / RH["large"]
    kg = 2 * a * a * joule("large") / C ** 2; t = 3.8e28 / a ** 2 * RH["large"] / C
    return 1e6 < miss["small"] < 1e8 and 1e12 < kg < 1e15, "one wave is %.1e, %.1e m; the best lens is %.0e, %.0e " \
        "times wider; a throat as wide as it is %.0e r_h, each mouth %.0e kg, and just E passes in %.0e s" % (
            *wave.values(), *miss.values(), a, kg, t)


def l13():
    """a mass on a spring of 1, first F times stiffer and then let down slowly over some 60 swings"""
    out = []
    for F in (16.0, 100.0):
        x, v, dt, T = 0.0, 1.0, 0.002, 400.0; E1 = v * v / 2                     # starts at the point, too fast
        for i in range(int(T / dt)):
            s = i * dt / T; k = F ** (1 - s) if MUT != "L13" else (F if s < 0.5 else 1.0)
            v -= k * x * dt; x += v * dt
        out.append((v * v + x * x) / 2 / E1 * math.sqrt(F))
    grain = 2.03 / math.sqrt(16)                                                 # the shell's grain over the well (720)
    return all(abs(y - 1) < 0.03 for y in out) and grain < 1, "let down slowly, its energy ends at 1/sqrt F (x %s); " \
        "16 times brighter puts the grain, 2 of the well, at %.1f" % (", ".join("%.3f" % y for y in out), grain)


def l14():
    t = {"small": 1.0e29, "large": 1.0e29}; r = {}
    for k in RH:
        P = joule(k) / (t[k] * RH[k] / C); kg = joule(k) / C ** 2
        r[k] = (P, P * 2 * 1000 / C, 9.81 * kg * C / 0.24 / (1 if MUT != "L14" else C), 1.2 * 9.81 * kg * C / 0.45)
    ok = 1e12 < r["small"][2] < 1e13 and r["small"][1] < 1e-8 * joule("small")
    return ok, "; ".join("%s: just E at %.1e W, %.0e J on the way with lamps 1 km off; %.1e W carries the hole at 1 g, "
                         "%.1e W a coin's mouth" % (k, *v) for k, v in r.items())


def record():
    """mouth_light.py of item 720, beside this script or in the repository; read only"""
    far = os.path.dirname(os.path.abspath(__file__))
    for d in (os.path.dirname(os.path.abspath(__file__)), far):
        if os.path.exists(os.path.join(d, "mouth_light.py")):
            sys.path.insert(0, d); import mouth_light; return mouth_light
    raise SystemExit("mouth_light.py not found")


def well(ml, w, S, n, k):
    """how deep the light's hold is, by the whole force curve out to 3 r_h"""
    x = np.array([0, 0.15, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]); d = best = 0.0
    f, _ = ml.curve(w[::k], S[::k], n[::k], x)
    for i in range(1, len(x)):
        d -= (f[i] + f[i - 1]) / 2 * (x[i] - x[i - 1]); best = max(best, d)
    return best


def l15():
    ml = record(); out = []; cold = (1.0, 1.96, 1.96, 1.0)
    for K in (1.0, 4.0):
        T = K * 0.325; w = np.linspace(0.08, max(5.0, 16 * T), 60); S, G, _ = coin(*cold, w, int(1.5 * w[-1]) + 5)
        if MUT == "L15": S = S.conj()
        n = ml.fill(w, G, T, 0.1); old = ml.TH
        ml.TH = T; q = ml.spring(w, S, n); ml.TH = old                           # as much light back, at T
        d = well(ml, w, S, n, 4); P = flow(w, G, T, 0.1)[0]
        out.append((d / (q["D"] / 2 / q["z"]), d * 2 * cold[1] * P / (3 * q["D"] * K)))
    c = ml.cases()["small l"]; w = np.linspace(0.08, 6.0, 60); s = ml.smat(w, 17); G = 1 - abs(s) ** 2; r = []
    for F in (1, 16):
        n = ml.fill(w, G, ml.tune(w, G, F * c["p"], 0.1), 0.1); d = well(ml, w, s, n, 4)
        r.append((C * math.sqrt(2 * d / c["M"]), 2.7 * ml.TH / 2 / d))
    ok = out[0][1] < 0.2 and out[1][0] > 5 and out[1][1] > 1 and r[0][1] > 1.5 and r[1][1] < 0.3
    return ok, "a near-cold coin's mouth: well over the kicks' heat %.2f, kept %.2f of a write, K 1; %.0f, %.1f, K 4." \
        " The hole: caught below %.1e m/s, grain %.1f of the well; at 16 times the power %.1e, %.2f" % (
            *out[0], *out[1], *r[0], *r[1])


def turns(q2, share, start=0.5, eta=1 / 3, turn=300.0, n=6, dt=0.03):
    """light in turns through a throat a = 1, Q = 1, gates q^2; a turn brings share x q^2 (counted on our side) over"""
    t = Throat((1.0, 2 - q2, 2 - q2, 1.0), eta); x, v = 1.0, 0.0; A, B = t.M
    low, big, col, gap, tot = 9.0, 0.0, 1.0, 0.0, 0.0
    for i in range(n + 1):
        way = -1 if i % 2 == 0 else 1; part = start if i == 0 else (1 - start if i == n else 1.0)
        for _ in range(int(turn * part / dt)):
            a1, a2 = math.sqrt(t.f(x, A)), math.sqrt(t.f(x, B))
            e = share * q2 / turn * dt / (a1 if MUT != "L16" or way > 0 else a2)
            v += t.acc(x, v, A, B) * dt - e / (2 * x * x); x += v * dt; A += way * e * a1; B -= way * e * a2
            low = min(low, a1, a2); big = max(big, abs(x - 1)); col = max(col, a2 / a1, a1 / a2)
            gap += (1 / a1 - 1 / a2) * dt; tot += dt / a1
    return low / math.sqrt(q2), big, col, (B - t.M[1]) / q2, gap / tot


def l16():
    r = turns(0.04, 0.5); hit = brentq(lambda s: turns(0.04, 0.5, s, dt=0.15)[4], 0.3, 0.9, xtol=1e-3)
    ok = r[0] > 0.6 and r[1] < 1e-3 and r[2] < 2 and abs(r[3]) < 0.02
    return ok, "turns of half of q^2, q = 0.2: a gate never under %.2f of itself, size to %.0e, colours to x%.2f, " \
        "their weight back to %.0e of q^2; the far clocks' drift, %.1f in 100, nought if it starts %.2f of a turn in" % (
            r[0], r[1], r[2], abs(r[3]), 100 * r[4], hit)


CHECKS = [("L%d" % i, globals()["l%d" % i]) for i in range(1, 17)]


def table():
    for lab, s in (("1.05", (1.05, 0, 1, 0)), ("1.25", (1.25, 0, 1, 0)), ("1.41", (math.sqrt(2), 0, 1, 0)),
                   ("1.6", (1.6, 0, 1, 0)), ("2", (2.0, 0, 1, 0)), ("3", (3.0, 0, 1, 0)), ("claim C", CLAIM_C)):
        for cut in (0.5, 0.1):
            o = write(s, cut=cut); t = [o["clocks"] * RH[k] / C for k in RH]
            print("%-8s cut %.1f: %.2f T_H, %.2e clocks, %.0f min, %.1f h, sent %.2f, quanta/E %.2f" % (
                lab, cut, o["T"] * PI2, o["clocks"], t[0] / 60, t[1] / 3600, o["sent"], o["quanta"]))


def main():
    global MUT
    if "--table" in sys.argv:
        table(); return 0
    if "--mutants" in sys.argv:
        good = 0
        for n, f in CHECKS:
            MUT = n
            try: bad = not f()[0]
            except (ValueError, ZeroDivisionError): bad = True
            good += bad; print("%-4s %s" % (n, "caught" if bad else "NOT CAUGHT"))
        MUT = None; print("%d/%d mutants caught" % (good, len(CHECKS))); return 0 if good == len(CHECKS) else 1
    res = [(n,) + f() for n, f in CHECKS]
    for n, ok, note in res:
        print("%-5s %-4s %s" % ("ok" if ok else "FAIL", n, note))
    print("light: %d/%d" % (sum(r[1] for r in res), len(res))); return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
