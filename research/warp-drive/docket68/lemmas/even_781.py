#!/usr/bin/env python3
"""even_781.py -- does light that is shared evenly between the two planes pull them together, and how hard? (item 781)

Page: EVEN-781.md.  Own code from the laws; nothing of the record's scripts is imported.
Units: a = 1 the throat's radius (the README's r_h), hbar = c = 1; s a half plane's push, 3/(8 pi G5 l); E the README's
energy, 8 G5 E = 3 pi a^2, so E/l = pi^2 s a^2.  b: the lines' field, in units of the most the plane's law lets count;
u = 1 + b^2.  w: a colour (the README's 1.03).  D: the gap.  Pairs: smallest and largest l.
  exact:    V1, V2, V3 (straight wide street, first order in the light), V8, V10 (law), V12, V14 (two paces).
  computed: V4, V7 (half-wave rule, tested on a true root), V9, V10 (amounts), V11, V13.
  estimate: V5 (light taken as one number, lines even in the ring), V6.
  READ from the record: l, r_h, the two shortest writes and the longest, the need (23 to 76 s a^2), lines snap from 1.4.
  assumed:  thin planes that follow at once; nothing that holds a thing draws harder than it weighs.

  V1  the tie's pull from the colour at a fixed wave number; even, odd, lines turned round
  V2  the same from the stress on the sheet
  V3  light's own weight in lines, without and with what holds it, and the lines on the other sheet
  V4  where the pull beats the push in a wide street
  V5  on a ring round the throat: the pull, and the leak into the bulk
  V6  how much light the lines can carry there, and how far that is from the need
  V7  light held by the neck's own lines: where, how blue, how long
  V8  the same pull with no bit, one bit, many bits; none in a swap
  V9  what the even light would have to weigh by the tie alone
  V10 weights on both planes: they push the planes by their weight and draw each other by its square
  V11 whether such a pull stands: the planes' stiffness against its growth
  V12 which sharing pulls by weight: here and there, one whole here or there, as many here as there
  V13 weights let go, and weights that circle
  V14 lines made alike slowly: light goes over by way of the pattern that pulls, if it starts in the stronger lines

Run: python3 even_781.py --selftest | --mutants | --table
"""
import math
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import spherical_jn

MUT = {}
PI, G, C, HB = math.pi, 6.67430e-11, 299792458.0, 1.054571817e-34
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)              # metres (READ, the record)
LA = [l / a for l, a in zip(ELL, A0)]                            # l over a
SHORT, LONG = (1e-6 * C / A0[0], 6e-4 * C / A0[1]), (4e25, 9e28)  # writes, in clocks (READ)
W0 = 1.03
EJ = [3 * PI * C ** 4 * a * a / (8 * G * l) for l, a in zip(ELL, A0)]                      # E in joules
EN = [e * a / HB / C for e, a in zip(EJ, A0)]                                              # E in hbar c/a


def tie(b):
    """pull of even light at a small gap, in its energy over l"""
    u = 1 + b * b
    return b * b * (1 + u + u * u) / (2 * u ** 1.5)


def v1():
    """uw^2 = k^2 - b^2 k^2 g/q (1 +- e^(-qD)), q^2 = k^2 - w^2: both patterns solved exactly, then moved in D"""
    worst = 0.0
    signs = []
    for b in (0.2, 0.7, 1.4):
        for D in (0.5, 3.8):
            l, k, u = 1e5, 0.6, 1 + b * b
            g = (u * u + u + 1) / (u ** 1.5 * l)

            def colour(sign, D):
                f = lambda w: u * w * w - k * k + b * b * k * k * g / math.sqrt(k * k - w * w) * (
                    1 + sign * math.exp(-math.sqrt(k * k - w * w) * D))
                w0 = k / math.sqrt(u)
                return brentq(f, w0 * (1 - 1e-2 * b * b), w0 * (1 + 1e-9), xtol=1e-16, rtol=1e-15)
            w = k / math.sqrt(u)
            law = tie(b) * math.exp(-b * w * D) / l
            for turned in (1, -1):                               # lines read the other way over there
                for pattern in (1, -1):                          # light's field alike or unlike on the two sheets
                    sg = turned * pattern
                    pull = (colour(sg, D + 0.05) - colour(sg, D - 0.05)) / 0.1 / w
                    worst = max(worst, abs(pull / (sg * law * (1 if not MUT.get("V1") else 2)) - 1))
                    if b == 0.7 and D == 0.5:
                        signs.append(pull > 0)
    return worst < 2e-3 and signs == [True, False, False, True], (
        "energy over gap at a fixed wave number against b^2(1 + u + u^2)/(2 u^1.5) e^(-bwD)/l: off by %.0e at most; "
        "alike pulls, unlike pushes; with the lines turned the other way about: %s" % (worst, signs))


def stress(b, e, m):
    """676's law, lines b along x, light along z with its magnetic side m along them; in units of s"""
    f = np.zeros((4, 4), complex)
    f[2, 0], f[0, 2], f[2, 3], f[3, 2] = e, -e, b + m, -b - m
    M = np.diag([-1.0, 1, 1, 1]) + f
    inv = np.linalg.inv(M)
    return -np.sqrt(-np.linalg.det(M)) * (inv + inv.T) / 2


ETA = np.diag([-1.0, 1, 1, 1])


def pair(X, Y, third=3.0):
    """X.Y - tr X tr Y/3: what gravity makes of two stresses in five dimensions"""
    return float(((ETA @ X @ ETA) * Y).sum() - (ETA * X).sum() * (ETA * Y).sum() / third)


def light(b):
    """mean stress of light in lines whose number is kept, for energy 1; the lines' own stress"""
    u, A = 1 + b * b, 1e-3
    k = math.sqrt(u)
    ph = np.arange(32) / 32 * 2 * PI
    back = stress(b, 0, 0).real
    S = np.mean([stress(b, -A * math.cos(p), k * A * math.cos(p)).real for p in ph], 0) - back
    return S / S[0, 0], back


def v2():
    worst = 0.0
    for b in (0.2, 0.7, 1.4):
        u, h = 1 + b * b, 1e-20
        k = math.sqrt(u)
        t = stress(b, -1j * h, 1j * h * k).imag / h              # first order in the wave, crest value
        S = np.mean([stress(b, -1e-3 * math.cos(p), k * 1e-3 * math.cos(p)).real for p in np.arange(32) / 16 * PI], 0)
        energy = 2 * (S - stress(b, 0, 0).real)[0, 0] / 1e-6     # both sheets
        push = 3 / 8 / PI                                        # G5 s, per 1/l
        force = 16 * PI * push / 4 / 2 * pair(t, t, 3.0 if not MUT.get("V2") else 2.0)     # T dh/dy/2, mean of cos^2
        worst = max(worst, abs(force / energy / tie(b) - 1))
    return worst < 1e-5, "half of stress x slope of the other sheet's gravity, over the energy: off by %.0e" % worst


def v3():
    out = []
    for b in (0.3, 1.0, 1.4):
        u = 1 + b * b
        S, back = light(b)
        own = 1.5 * pair(S, -ETA * 1.0)                          # on the other plane's push alone
        full = 1.5 * pair(S, back)                               # and on its lines
        rest = 1.5 * pair(np.diag([1.0, 0, 0, 0]), -ETA * 1.0)
        out.append((b, own, full, abs(own + b * b / u), abs(full - b * b * (1 - b * b) / (2 * u ** 1.5)), rest))
        if MUT.get("V3"):
            out[-1] = (b, own, full, abs(own - b * b / u), 0, rest)
    ok = all(o[3] < 1e-5 and o[4] < 1e-5 and abs(o[5] + 0.5) < 1e-12 for o in out)
    return ok, "; ".join("b %.1f: on the push %.3f, with the other sheet's lines %.3f" % o[:3] for o in out) + (
        "; light with what holds it, or anything whole at rest: %.3f of its energy over l (minus pushes)" % out[0][5])


def v4():
    least = brentq(lambda b: tie(b) - 0.5, 0.1, 1.4)
    red = [math.log(2 * tie(b)) / b / 3.8 for b in (1.0, 1.4)]   # bluest light that still pulls at the neck's gap
    own = max((tie(b) * math.exp(-b * W0 * 3.8 * (0 if MUT.get("V4") else 1)), b) for b in np.linspace(0.05, 1.4, 271))
    return abs(least - 0.615) < 0.01 and own[0] < 0.06 and red[1] < 0.35, (
        "small gap: the pull beats half from b = %.2f, is %.2f at 1, %.2f at 1.4; at the gap 3.8 only for colours "
        "under %.2f, %.2f; the README's own colour pulls with %.3f at the most (b = %.2f)" % (
            least, tie(1.0), tie(1.4), *red, *own))


def spectrum(L, R, wd):
    r = np.linspace(max(0.3, R - 5 * wd), R + 5 * wd, 900)
    dr = r[1] - r[0]
    g = np.exp(-((r - R) / wd) ** 2 / 2)
    f = np.sqrt(g / g.sum() / dr) / r
    p = np.linspace(1e-4, (L + 1) / R + 12 / wd, 1500)
    J = np.array([(f * spherical_jn(L, q * r) * r * r).sum() * dr for q in p])
    return p, 2 / PI * p * p * J * J, r, f, dr


def ring(L, b, R, wd, D, spec=None):
    """part of the wide street's small-gap pull that is left on a ring; energy lost to the bulk, over (1/l) a clock;
    how fast the two patterns fall out of step, over 1/l"""
    p, dens = (spec or spectrum(L, R, wd))[:2]
    w = math.sqrt(L * (L + 1)) / (R * math.sqrt(1 + b * b))
    n = 2000
    th = (np.arange(n) + 0.5) / n * PI / 2
    low, kap = np.interp(w * np.sin(th), p, dens), w * np.cos(th)
    x = (np.arange(3 * n) + 0.5) / 3 / n * math.acosh(max(p[-1] / w, 1.0001))
    hi, q = np.interp(w * np.cosh(x), p, dens), w * np.sinh(x)
    dt, dx = PI / 2 / n, x[1] - x[0]
    left = (low * np.cos(kap * D) * kap).sum() * dt + (hi * np.exp(-q * D) * q).sum() * dx
    leak = 2 * w * tie(b) * (low * (1 + np.cos(kap * D))).sum() * dt
    split = 2 * w * tie(b) * ((hi * np.exp(-q * D)).sum() * dx - (low * np.sin(kap * D)).sum() * dt)
    return left, leak, split


RINGS = ((3.16, 1.26, 3.4), (3.16, 0.843, 3.4), (3.16, 0.843, 3.8), (2.2, 0.7, 2.9), (1.7, 0.5, 2.4))


def v5():
    p, dens, r, f, dr = spectrum(0, 3.0, 0.7)                    # test: still, no lobes, by a sum in space
    D = 3.0
    by_p = (dens * np.exp(-p * D)).sum() * (p[1] - p[0])
    A, B = np.meshgrid(r, r)
    F1, F2 = np.meshgrid(f, f)
    by_r = 4 * D / PI * (F1 * F2 * A * A * B * B / ((D * D + (A - B) ** 2) * (D * D + (A + B) ** 2))).sum() * dr * dr
    out = []
    for R, wd, D in RINGS:
        for L in (1, 2, 3):
            sp = spectrum(L, R, wd)
            for b in (0.3, 0.6, 1.0, 1.4):
                x = ring(L, b, R, wd, D, sp)
                out.append((x[0] * tie(b) * (4 if MUT.get("V5") else 1), L, b, R, D, x[0], x[1], x[2]))
    best = max(out)
    own = max((ring(1, b0 / R ** 2, R, wd, D)[0] * tie(b0 / R ** 2), R) for b0 in (1.1, 1.4) for R, wd, D in RINGS)
    leak = [o[6] for o in out if o[2] >= 1.0]
    gone = [[x / v for v in (max(leak), min(leak))] for x in LA]
    stay = [math.log(s / x) / (2 * (math.acosh(math.sqrt(2.96)) - 1.4 / math.sqrt(2.96))) for s, x in zip(SHORT, LA)]
    dark = math.exp(-1.4 * stay[1] / (3.16 * math.sqrt(2.96)) * 3.8)
    ok = abs(by_p / by_r - 1) < 2e-3 and best[0] < 0.5 and own[0] < 0.1 and gone[0][1] < 1e-3 * SHORT[0]
    return ok, (
        "sum over waves against sum in space %.4f; best pull on a ring %.2f of its energy over l (%d lobe, b = %.1f, "
        "ring %.2f, gap %.1f; %.2f of the small-gap one), against the push of 0.50; in the neck's own lines %.3f; it "
        "leaks away in %.0e to %.0e, %.0e to %.0e clocks (swap at the best: %.0e, %.0e), a write is %.0e, %.0e; to "
        "stay it needs %.0f, %.0f lobes, and then the pull is down by %.0e" % (
            by_p / by_r, *best[:6], own[0], *gone[0], *gone[1], *(PI / best[7] * x for x in LA), *SHORT, *stay, dark))


def v6():
    """light no stronger than the lines it runs in, on both sheets, in a ring of 3.16, spread 0.84"""
    b, u = 1.4, 2.96
    vol = 4 * PI * 3.16 ** 2 * math.sqrt(2 * PI) * 0.843
    e = [vol * b * b / u ** 1.5 / (PI ** 2 * x) * (1e7 if MUT.get("V6") else 1) for x in LA]          # in E
    short = [[need / PI ** 2 / (tie(b) * x) for need in (23, 76)] for x in e]
    quanta = [x * n / 0.26 for x, n in zip(e, EN)]
    bits = [0.5 * math.log2(PI * math.e * q / 2) for q in quanta]
    return e[0] < 2e-7 and e[1] < 1e-9 and short[0][0] > 1e6 and 30 < bits[1] < bits[0] < 40, (
        "at most %.0e, %.0e E of light; with even a wide street's pull too little by %.0e to %.0e, %.0e to %.0e; "
        "%.0e, %.0e quanta, in one even pattern %.0f, %.0f bits" % (*e, *short[0], *short[1], *quanta, *bits))


_PROF = {}


def neck(b0, end=12.0, n=12001):
    """r and the wave's hill along the neck, by proper length from the waist.  Light with its magnetic side along the
    lines: runs at light's speed along them, at 1/sqrt(u) round the neck; its strength goes as u^(-1/4)"""
    if b0 not in _PROF:
        s = np.linspace(0, end, n)
        h, r, y, v = s[1], np.ones(n), 1.0, 0.0
        f = lambda r: 2 * r ** 3 * (1 + b0 * b0) / (r ** 4 + b0 * b0) ** 2
        for i in range(1, n):
            k1 = f(y)
            y1, v1 = y + h / 2 * v, v + h / 2 * k1
            k2 = f(y1)
            y2, v2 = y + h / 2 * v1, v + h / 2 * k2
            k3 = f(y2)
            y3, v3 = y + h * v2, v + h * k3
            y, v = y + h / 6 * (v + 2 * v1 + 2 * v2 + v3), v + h / 6 * (k1 + 2 * k2 + 2 * k3 + f(y3))
            r[i] = y
        q = (1 + b0 * b0 / r ** 4) ** -0.25
        qq = np.gradient(np.gradient(q, s, edge_order=2), s, edge_order=2)
        qq[:2] = qq[2]
        _PROF[b0] = s, r, qq / q
    return _PROF[b0]


def held(b0, L):
    """lowest light held at the waist: colour, ln of how long it stays, where its hill begins and ends; None if none"""
    s, r, extra = neck(b0)
    v = L * (L + 1) * r * r / (r ** 4 + b0 * b0 * (0 if MUT.get("V7") else 1)) + extra
    i, ds = int(np.argmax(v[:4000])), s[1]
    act = lambda e: np.sqrt(np.clip(e - v[:i], 0, None)).sum() * ds
    if i < 5 or act(v[i]) < PI / 4:
        return None
    e = brentq(lambda e: act(e) - PI / 4, v[:i].min(), v[i])
    j = i - int(np.argmax(v[i::-1] < e))
    k = i + int(np.argmax(v[i:] < e))
    S = np.sqrt(np.clip(v[j:k] - e, 0, None)).sum() * ds
    trip = (1 / np.sqrt(np.clip(e - v[:j], 1e-9, None))).sum() * ds * math.sqrt(e)
    return math.sqrt(e), math.log(2 * trip) + 2 * S, r[j], r[k]


def true_root(b0, L, w):
    s, r, extra = neck(b0)
    v = L * (L + 1) * r * r / (r ** 4 + b0 * b0) + extra
    n, h = 6001, s[1]

    def miss(w):
        f = h * h / 12 * (w * w - v[:n])
        y0, y1 = 1.0 + 0j, None
        y1 = (1 - 5 * f[0]) * y0 / (1 + f[1])
        for i in range(1, n - 1):
            y0, y1 = y1, ((2 - 10 * f[i]) * y1 - (1 + f[i - 1]) * y0) / (1 + f[i + 1])
        m = n - 2
        kap = np.sqrt(w * w - v[m - 1:m + 2] + 0j)
        slope = 1j * kap[1] - (kap[2] - kap[0]) / (2 * h) / (2 * kap[1])
        d = np.exp(slope * h)
        return y1 / y0 - d                                       # y0 at m, y1 at m + 1
    a, c = complex(w), complex(w) * (1 - 1e-5j)
    fa, fc = miss(a), miss(c)
    for _ in range(12):
        a, fa, c = c, fc, c - fc * (c - a) / (fc - fa)
        fc = miss(c)
        if abs(c - a) < 1e-12:
            break
    return c


def v7():
    x = held(1.4, 40)
    if x is None:
        return False, "no light is held"
    c = min((true_root(1.4, 40, x[0] * f) for f in (0.9997, 0.9995, 0.9993)), key=lambda c: abs(c.imag))
    test = -1 / (2 * c.imag) / math.exp(x[1])
    first = next(L for L in range(1, 200) if held(1.4, L))
    out = []
    for b0 in (1.25, 1.4):
        for t in (SHORT[0], SHORT[1], LONG[0], LONG[1]):
            L = int(brentq(lambda L: held(b0, L)[1] - math.log(t), 150, 1500, xtol=0.5))
            out.append((b0, L, held(b0, L)[0], held(b0, L)[3]))
    shut = (1.96 - 1) / (1.96 + 1)
    ok = 0.4 < test < 2.5 and abs(c.real / x[0] - 1) < 1e-3 and 8 < first < 30 and out[4][1] > 150
    return ok, (
        "half-wave rule against the true root: colour %.5f, time %.2f; with b = 1.4 at the waist light is held from %d "
        "lobes up, between radius 1 and %.2f (top of the hill at %.2f); to last a write it needs %s lobes, colours %s "
        "(b = 1.25: %s lobes); it draws the waist shut with %.2f of its energy over a" % (
            c.real / x[0], test, first, out[4][3], math.sqrt(1.4), ", ".join("%d" % o[1] for o in out[4:]),
            ", ".join("%.0f" % o[2] for o in out[4:]), ", ".join("%d" % o[1] for o in out[:4]), shut))


def bits(M):
    p = np.linalg.svd(M, compute_uv=False) ** 2
    p = p[p > 1e-14] / p.sum()
    return float(-(p * np.log2(p)).sum())


def v8():
    """the pull goes as <a1* a2> + its mirror; M[i, j]: i quanta here, j there"""
    def pull(M):
        i, j = np.meshgrid(np.arange(M.shape[0]), np.arange(M.shape[1]), indexing="ij")
        hop = np.zeros_like(M)
        hop[1:, :-1] = np.sqrt(i[1:, :-1] * j[:-1, 1:]) * M[:-1, 1:]                       # one from there to here
        n = ((i + j) * abs(M) ** 2).sum()
        return 2 * (np.conj(M) * hop).sum().real / n
    n, dim = 8, 40
    even, turned = np.zeros((dim, dim), complex), np.zeros((dim, dim), complex)
    for i in range(n + 1):
        even[i, n - i] = math.sqrt(math.comb(n, i) / 2 ** n)
        turned[i, n - i] = even[i, n - i] * (1j if not MUT.get("V8") else 1) ** (n - i)
    c = np.array([math.exp(-2) * 2 ** k / math.sqrt(math.factorial(k)) for k in range(dim)], complex)
    one = np.array([[0, 1], [1, 0]], complex) / math.sqrt(2)
    lone = np.outer(c, c)
    v = [(pull(M), bits(M)) for M in (lone, one, even, turned)]
    ok = all(abs(x[0] - 1) < 1e-6 for x in v[:3]) and abs(v[3][0]) < 1e-9 and v[0][1] < 1e-9 and abs(v[1][1] - 1) < 1e-9
    return ok, ("two halves in step that share nothing: pull %.3f, %.2f bits; one quantum: %.3f, %.2f; eight in one "
                "pattern: %.3f, %.2f; eight in the middle of a swap: %.3f, %.2f" % sum(v, ()))


def v9():
    need = [n / PI ** 2 for n in (23, 76)]                       # in E/l
    wide = [x / (tie(1.4) - 0.5) for x in need]
    if MUT.get("V9"):
        wide = [x * 0.01 for x in wide]
    return abs(need[0] - 2.33) < 0.01 and abs(need[1] - 7.70) < 0.01 and 1 < wide[0] < wide[1] < 5, (
        "need %.1f to %.1f E/l; at the very best (b = 1.4, small gap, no thinning out, holder counted) %.1f to %.1f E "
        "of light" % (*need, *wide))


def inner(t, B, r0):
    c = math.sqrt(t ** 4 + B * B)
    f = lambda x: 2 * c / math.sqrt((x * x + 2 * t) * ((t + x * x) ** 2 + t * t))
    return 2 * quad(f, 0, math.sqrt(r0 - t))[0], c


def outer(K, B, r0):
    A = (K * K - B * B) / r0 ** 4
    return 2 * quad(lambda x: K / math.sqrt(1 - A * x ** 4) / r0, 0, 1)[0] if A < 1 else 1e9


def needed(t, B, r0, D0):
    """waist t, B lines, planes at rest D0 apart: the pull a thin ring at r0 must give, and the gap there"""
    D, c = inner(t, B, r0)
    top = (math.sqrt(r0 ** 4 + B * B) - c) * (1 - 1e-10)
    P = brentq(lambda P: D + outer(c + P, B, r0) - D0, 0, top)
    return 4 * PI * P, D


def shells(D, r0):
    """two like shells on the two planes, each of x E: they draw each other with x^2 E a^2 times this"""
    return 1 / (D * (D * D + 4 * r0 * r0))


def v10():
    # one law, two uses: a weight's field on the other plane's push, and on another weight
    # clocks and lengths together give +v, v = 1/(4 rho^2); its end, which doesn't hang on D, is taken off
    f = lambda D: quad(lambda q: PI * D * math.tan(q) ** 2 - PI * D / math.cos(q) ** 2, 0, PI / 2 - 1e-5)[0]
    push = -(f(3.9) - f(3.7)) / 0.2 / PI ** 2                    # in E/l
    v = lambda d: 1 / (2 * d * d)                                # what a weight E takes off another's clock
    draw = (v(3.8 - 1e-4) - v(3.8 + 1e-4)) / 2e-4 * 3.8 ** 3
    c = np.linspace(-1, 1, 200001)
    mean = np.trapezoid(3.4 / (3.4 ** 2 + 2 * 3.16 ** 2 * (1 - c)) ** 2, c) / 2 / shells(3.4, 3.16)
    out = []
    for r0 in (2.2, 3.16, 4.0):
        for b in (1.1, 1.4):
            F, D = needed(1.0, b, r0, 8.4)
            x = [math.sqrt(F / PI ** 2 / y / shells(D, r0) * (1 if not MUT.get("V10") else 1e8)) for y in LA]
            out.append((r0, F, D, *x, [1 / y / shells(D, r0) for y in LA]))
    both = [2 * min(o[3 + i] for o in out) for i in (0, 1)], [2 * max(o[3 + i] for o in out) for i in (0, 1)]
    at = out[3]
    thick = [at[3 + i] * PI ** 2 * LA[i] / (4 * PI * 3.16 ** 2 * math.sqrt(2 * PI) * 0.843) for i in (0, 1)]
    ok = abs(push - 0.5) < 2e-3 and abs(draw - 1) < 1e-6 and abs(mean - 1) < 1e-6
    ok = ok and 1e-3 < both[0][0] < both[1][0] < 2e-2
    return ok, (
        "for E on one plane the other is pushed by %.4f E/l; two weights E draw each other by %.6f E a^2/D^3; shells "
        "%.6f. Needed on the two planes together: %.1e to %.1e, %.1e to %.1e E (%.2g to %.2g kg, %.2g to %.2g g); they "
        "pull more than they push from %.0e, %.0e E each; as thick as %.0e, %.0e times the plane's own push" % (
            push, draw, mean, both[0][0], both[1][0], both[0][1], both[1][1], both[0][0] * EJ[0] / C ** 2,
            both[1][0] * EJ[0] / C ** 2, both[0][1] * EJ[1] / C ** 2 * 1e3, both[1][1] * EJ[1] / C ** 2 * 1e3,
            *at[5], *thick))


def stands(b, r0, D0):
    F, D = needed(1.0, b, r0, D0)
    (f1, d1), (f2, d2) = needed(1.002, b, r0, D0), needed(0.998, b, r0, D0)
    stiff = -(f1 - f2) / (d1 - d2) * D / F                       # how fast the need rises as the planes near
    grow = 1 + 2 * D * D / (D * D + 4 * r0 * r0)                 # how fast the weights' pull does
    if MUT.get("V11"):
        grow = 0.0
    x = [math.sqrt(F / PI ** 2 / y / shells(D, r0)) for y in LA]
    rate = [2 * (grow - stiff) * q * shells(D, r0) / D for q in x]
    return stiff, grow, [1 / math.sqrt(q) if q > 0 else None for q in rate], [2 * q for q in x], F


def v11():
    far = stands(1.25, 3.16, 8.4)
    firm = lambda b, d: (lambda s: s[0] > s[1])(stands(b, 3.16, d))
    six = [max(d for d in np.arange(4.8, 8.4, 0.05) if firm(b, d)) for b in (1.25, 1.4)]
    near = stands(1.4, 3.16, 5.5)
    ok = far[0] < far[1] and 5 < six[0] < six[1] < 6.3 and near[0] > near[1]
    if not ok:
        return ok, "no hilltop at 8.4: stiffness %.2f, growth %.2f" % far[:2]
    return ok, (
        "planes at rest 8.4 apart, b = 1.25, ring at 3.16: the planes' answer grows as gap^-%.2f, the weights' pull as "
        "gap^-%.2f: a hilltop, e-fold in %.0f, %.0f clocks; it stands for planes that rest under %.1f (b = 1.25) or "
        "%.1f (1.4) apart; at 5.5 and 1.4 a pull of %.0f will do, %.1e, %.1e E in all" % (
            far[0], far[1], *far[2], *six, near[4], *near[3]))


def v12():
    """mean of (energy here) x (energy there), over the square of the whole; 200 quanta"""
    n = 200
    k = np.arange(n + 1)
    p = np.array([math.comb(n, int(i)) / 2.0 ** n for i in k])
    each = (p * k * (n - k)).sum() / n ** 2                      # each quantum on both planes, evenly
    whole = 0.5 * 0 * n / n ** 2 + 0.5 * n * 0 / n ** 2          # all here or all there
    if MUT.get("V12"):
        whole = 0.25
    m = 1.0 * np.arange(20000)                                   # as many here as there, number unsure, one track
    q = 100 / 101
    t = (1 - q) * q ** m
    alike = (t * m * m).sum() / (2 * (t * m).sum()) ** 2
    x2 = [(stands(1.25, 3.16, 8.4)[3][i] / 2) ** 2 if not MUT.get("V11") else 1e-6 for i in (0, 1)]
    part = [(1 - math.sqrt(1 - 4 * y)) / 2 for y in x2]
    ok = abs(each - 0.25 * (1 - 1 / n)) < 1e-9 and whole == 0 and abs(alike - 0.5) < 0.01 and part[0] < 1e-4
    return ok, (
        "halves put on each plane, nothing shared: 0.2500; each quantum on both, %d bits: %.4f; the whole here or the "
        "whole there, 1 bit: %.4f; as many here as there: up to %.3f. With all of E at the ring the pull would do as "
        "soon as 1 part in %.0e, %.0e of it is over there; half and half it is %.0e, %.0e times too strong" % (
            n, each, whole, alike, *(1 / y for y in part), *(0.25 / y for y in x2)))


def swarm(spin, T, N=70, D=3.4, R=3.16, wd=0.5, dt=0.05, soft=0.35, seed=1):
    """weights on two flat sheets, all drawing all by gravity's law in five dimensions; 1 = the whole of a sheet; time
    in clocks times root x"""
    g = np.random.default_rng(seed)
    n = g.normal(size=(2 * N, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    X = np.clip(g.normal(R, wd, 2 * N), 1.2, None)[:, None] * n
    gap = np.zeros((2 * N, 2 * N))
    gap[:N, N:] = gap[N:, :N] = D * D

    def acc(X):
        d = X[:, None] - X[None]
        r2 = (d ** 2).sum(2) + gap + soft ** 2
        return -(d / r2[:, :, None] ** 2).sum(1) / N
    A = acc(X)
    e = np.cross(n, g.normal(size=X.shape))
    e /= np.linalg.norm(e, axis=1)[:, None]
    v = np.sqrt(np.clip(-(A * X).sum(1), 0, None))
    V = spin * v[:, None] * e
    V[:N] -= V[:N].mean(0)
    V[N:] -= V[N:].mean(0)
    log, t = [], 0.0
    while t < T:
        V += dt / 2 * A
        X = X + dt * V
        A = acc(X)
        V += dt / 2 * A
        t += dt
        r = np.concatenate([np.linalg.norm(X[i] - X[i].mean(0), axis=1) for i in (slice(0, N), slice(N, None))])
        log.append((t, np.median(r), np.percentile(r, 10), np.percentile(r, 90)))
    return log, 2 * PI * R / np.median(v)


def v13():
    root = [1 / math.sqrt(q / 2) for q in stands(1.25, 3.16, 8.4)[3]]
    rest, _p = swarm(0.0 if not MUT.get("V13") else 1.0, 25)
    turn, period = swarm(1.0, 90)
    fall = next((q[0] for q in rest if q[1] < 1.6), None)
    wide = next((q[0] for q in turn if q[3] > 2 * turn[0][3]), None)
    ok = fall is not None and wide is not None and wide < 1.5 * period
    return ok, "no fall, or the swarm holds" if not ok else (
        "let go at rest, half are inside 1.6 radii after %.0f, %.0f clocks; circling (70 on each plane, one round "
        "takes %.0f, %.0f clocks) the swarm has spread to twice its width after %.0f, %.0f" % (
            *(fall * x for x in root), *(period * x for x in root), *(wide * x for x in root)))


def v14():
    """two paces, tie 1: here slower by x, x swept from 40 to -40 at rate r; the lower pattern is the alike one"""
    def sweep(start, r=0.4, n=60000):
        T = 80 / r
        dt, v, log = T / n, np.array([1.0, 0], complex), []
        for i in range(n):
            x = start * (40 - r * (i + 0.5) * dt) / 2            # half the difference of the paces
            o = math.hypot(x, 1.0)                               # the tie lowers the alike pattern
            c, s = math.cos(o * dt), 1j * math.sin(o * dt) / o
            v = np.array([(c + s * x) * v[0] + s * v[1], s * v[0] + (c - s * x) * v[1]])
            if i in (n // 2, n - 1):
                log += [abs(v[1]) ** 2, 2 * (v[0].conjugate() * v[1]).real]
        return log
    strong, weak = sweep(1), sweep(-1 if not MUT.get("V14") else 1)
    ok = strong[1] > 0.95 and weak[1] < -0.95 and strong[2] > 0.99 and abs(strong[0] - 0.5) < 0.05
    return ok, ("light that starts in the stronger lines: half way %.2f of it is over there and the pull is %+.2f of "
                "the most, at the end %.3f; light that starts in the weaker ones: half way the pull is %+.2f" % (
                    strong[0], strong[1], strong[2], weak[1]))


CHECKS = [v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14]


def main(argv):
    t = time.time()
    if argv[:1] == ["--mutants"]:
        caught = 0
        for f in CHECKS:
            n = f.__name__.upper()
            MUT.clear()
            MUT[n] = True
            try:
                ok = f()[0]
            except (ValueError, StopIteration, TypeError, ZeroDivisionError):
                ok = False
            caught += not ok
            print("%-4s %s" % (n, "NOT CAUGHT" if ok else "caught"), flush=True)
        MUT.clear()
        print("mutants caught %d of %d, %.0f s" % (caught, len(CHECKS), time.time() - t))
        return int(caught != len(CHECKS))
    if argv[:1] == ["--table"]:
        for R, wd, D in RINGS:
            for L in (1, 2, 3, 5):
                for b in (0.3, 0.6, 1.0, 1.4):
                    x = ring(L, b, R, wd, D)
                    print("ring %.2f gap %.1f lobes %d b %.1f: left %.3f pull %.3f leak %.2f/l split %.2f/l" % (
                        R, D, L, b, x[0], x[0] * tie(b), x[1], x[2]))
        for D0 in (8.4, 7, 6, 5.5, 5):
            for b in (1.1, 1.25, 1.4):
                for r0 in (2.2, 3.16):
                    s = stands(b, r0, D0)
                    print("rest %.1f b %.2f ring %.2f: need %.0f, stiff %.2f growth %.2f %s, E in all %.1e %.1e" % (
                        D0, b, r0, s[4], s[0], s[1], "stands" if s[0] > s[1] else "hilltop", *s[3]))
        return 0
    good = 0
    for f in CHECKS:
        ok, msg = f()
        good += bool(ok)
        print("%-4s %-4s %s" % ("ok" if ok else "FAIL", f.__name__.upper(), msg), flush=True)
    print("%d of %d, %.0f s" % (good, len(CHECKS), time.time() - t))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
