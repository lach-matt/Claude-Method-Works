#!/usr/bin/env python3
"""both_sums_752.py -- item 752, second half: the README as a superposition to which both mouths contribute.

M, 752: "... I say it is and it isn't over the hill until it is observe at either face".  The page is BOTH-SUMS-752.md.
Own code; nothing of the record is imported.  Units: r_h = c = hbar = 1, a clock = r_h/c, a colour or energy in
hbar c/r_h (23.2 GeV at the small mouth, 0.94 GeV at the large).  s is light's own length.

COMPUTED here:
  S1  one hill (the one face: l(l+1)/(s^2 + 4)), worked from the corridor and from position n's sky.  Over with
      amplitude t, not over with r.  The wave found outside, followed back: a share G from the corridor, 1 - G from the
      sky.  Three pasts for a corridor with a face at each mouth.  The matched wave.
  S2  two hills and an open throat: every go added with its phase.  Colours that get by whole, their width, the mean.
  S3  the README's light: least W, bits for just E, by one hill, two one way, echoes as numbers, echoes as waves.
  S4  two hills that aren't alike; when a plain throat has two hills at all.
  S5  the chance that every quantum is over: three kinds of light, and for the README's.
  S6  the books of three states: outside our mouth, in the corridor, out at position n.
  S7  the README's own weight if gravity answers the mean: the pull, and when it shuts the way.
  S8  the same if there is a shape of space for each branch: quanta by themselves, and the whole as one.
  S9  a bound whole at the hill: all or none, with a step 1/n wide.
  S10 two places: strength and pace, how alike the energies must be, and steps one by one under a bond.
  S11 watchers: the mouth's heat (what is left of the superposition is at most the likeness of two glows).
  S12 watchers: the still field on a face with a pull (soft quanta), as a lump and evenly spread.
  S13 watchers: the README's own later light at position n's face.
READ in the record: N = 2.5e28 bits, the three writes, E = 1.5 N ln2/(2 pi); all kinds glow 6.4e-29 E a clock; a face
  lasts until the sum of its pull is ln(4k/6.4e-29) (zeno_748, life); l5 = 1/1.5e9; sky hits (FAR-MOUTH-743, 3); least
  W and bits at E of HILL-SUMS-751, held against mine.
RECALLED: the room for bits in thinned light g(T n); soft quanta F k T/pi (Danielson, Satishchandran, Wald); weight at
  far off as the whole energy; bosons in two places under a bond.
ASSUMED: like hills; still round shapes; test waves; gravity's soft quanta with 8 pi G5 m^2 for a charge squared; all
  kinds of glow tell as well as light does, by their power; a bound whole shares its energy freely among its quanta.
NOT WORKED: how anything is read at position n, or what light keeps a face quiet (closed here, not read).
Run: python3 both_sums_752.py [--selftest | --mutants]      no flag: checks with numbers.
--selftest: checks, then mutants.
"""
import math
import sys
import time

import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipe, ellipk

PI, LN2 = math.pi, math.log(2)
NB = 2.5e28; N = NB * LN2; E = 1.5 * N / (2 * PI); LAM = 6.4e-29; L5 = 1 / 1.5e9
WR = {"charges": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
U = (23.2, 0.94)                                                   # GeV in one unit, small and large mouth
MUT = None
CACHE = {}


# ------------------------------------------------------------------------------------------------ waves
def evenodd(V, h, w):
    """V(s) on s = 0, h, 2h .. for a wall alike on both sides, one column a track: what gets by and what comes back,
    from the two phases of the even and the odd wave"""
    n, w2, c = len(V), (w * w)[None, :], h * h / 12
    k = lambda i: np.sqrt(np.maximum(w2 - V[i][:, None], 1e-12)); ph = []
    for odd in (0, 1):
        k0, V2 = w2 - V[0][:, None], 2 * (V[1] - V[0])[:, None] / h ** 2
        a = np.full((V.shape[1], w.size), 1. - odd)
        b = h - k0 * h ** 3 / 6 + (k0 * k0 + 3 * V2) * h ** 5 / 120 if odd else \
            1 - k0 * h * h / 2 + (k0 * k0 + V2) * h ** 4 / 24
        qa, qb, keep = 1 + c * k0, 1 + c * (w2 - V[1][:, None]), []
        for i in range(2, n):
            qc = 1 + c * (w2 - V[i][:, None])
            d = ((12 - 10 * qb) * b - qa * a) / qc; a, b, qa, qb = b, d, qb, qc
            if i >= n - 5:
                keep.append(d)
        dp = (keep[0] - 8 * keep[1] + 8 * keep[3] - keep[4]) / (12 * h)
        K = k(n - 3); K1 = (k(n - 2) - k(n - 4)) / (2 * h)
        ph.append(np.arctan2(-(dp + K1 / (2 * K) * keep[2]), K * keep[2]))
    d = ph[0] - ph[1]
    return np.sin(d) ** 2, np.cos(d) ** 2


def scatter(s, V, w):
    """a wave that runs one way only at the left end, followed to the right: its two amplitudes there"""
    h = s[1] - s[0]; c = h * h / 12; w2 = np.asarray(w, float) ** 2; n = len(s); keep = []
    k = lambda i: np.sqrt(w2 - V[i] + 0j)
    a, b = 1 / np.sqrt(k(0)), np.exp(1j * h * (k(0) + k(1)) / 2) / np.sqrt(k(1))
    qa, qb = 1 + c * (w2 - V[0]), 1 + c * (w2 - V[1])
    for i in range(2, n):
        qc = 1 + c * (w2 - V[i]); d = ((12 - 10 * qb) * b - qa * a) / qc; a, b, qa, qb = b, d, qb, qc
        if i >= n - 5:
            keep.append(d)
    p, K = keep[2], k(n - 3); dp = (keep[0] - 8 * keep[1] + 8 * keep[3] - keep[4]) / (12 * h)
    q = dp + (k(n - 2) - k(n - 4)) / (4 * h * K) * p
    return (p * np.sqrt(K) - 1j * q / np.sqrt(K)) / 2, (p * np.sqrt(K) + 1j * q / np.sqrt(K)) / 2


def bisect(fn, lo, hi, n=70):
    for _ in range(n):
        m = (lo + hi) / 2; up = fn(m) < 0; lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return (lo + hi) / 2


def table():
    """what gets by the one face's hill: tracks l = 1 to 110 by colours to 60.  Solved to l = 22 and colour 8, where at
    least 1e-6 comes back; beyond that by the closed rough formula 4 L (K - E)(1 - 4w^2/L^2), L^2 = l(l+1)"""
    if "tab" not in CACHE:
        l = np.arange(1, 23); h = .015; s = np.arange(0, 90, h)
        w1 = np.concatenate([np.arange(.08, 2, .02), np.arange(2, 4, .05), np.arange(4, 8.01, .2)])
        G1, R1 = evenodd((l * (l + 1))[None, :] / (s * s + 4)[:, None], h, w1)
        w = np.concatenate([w1, np.arange(8.75, 60, .75)]); la = np.arange(1, 111); n = len(w1)
        L = np.sqrt(la * (la + 1.))[:, None]; m = 1 - 4 * (w / L) ** 2
        z = np.clip(4 * L * (ellipk(m) - ellipe(m)), -600, 600); G, R = 1 / (1 + np.exp(z)), 1 / (1 + np.exp(-z))
        ok = (R[:22, :n] > 1e-6) & (G[:22, :n] > 1e-9) & (l[:, None] / w1 < 30)
        G[:22, :n], R[:22, :n] = np.where(ok, G1, G[:22, :n]), np.where(ok, R1, R[:22, :n])
        CACHE["tab"] = w, 2. * (2 * la + 1)[:, None], np.maximum(G, 1e-14), R
    return CACHE["tab"]


def comb(k=24):
    """two like hills far apart: what gets by, 1/(1 + F sin^2(phi/2)), at k phases, each with its share of colours"""
    _, _, G, R = table(); F = 4 * R / G ** 2; q = np.sqrt(1 + F); out = []
    for a in (np.arange(k) + .5) / k * PI - PI / 2:
        t = math.tan(a) / q
        out.append(((1 + t * t) / (1 + (1 + F) * t * t), 1 / math.cos(a) ** 2 / q / k / (1 + t * t)))
    return out


def light(ways, T, beta, red=None):
    """the light of least energy: x = 1/(exp(beta w/T) - 1) quanta past the hill in each wave.  Bits (nats), energy,
    quanta sent, energy and quanta turned back, -ln of the chance that none is, for three kinds of light"""
    w, many, _, _ = table(); many = many * (1 if red is None else red); tot = np.zeros(8)
    if MUT == "half the tracks":
        many = many / 2
    for tr, p in ways:
        x = np.where(tr > 2e-14, 1 / np.expm1(np.minimum(beta * w / tr, 700)), 0); n = x / tr
        g = (1 + x) * np.log1p(x) - x * np.log(np.maximum(x, 1e-300)); b = 1 - tr
        rows = (g, n * w, n, n * w * b, n * b, -n * np.log(tr), np.log1p(n * b), n * w * w)
        tot += [float(np.trapezoid((many * p * r).sum(0), w)) for r in rows]
    return tot * T / (2 * PI)


def solve(ways, T, want, col):
    z = brentq(lambda z: math.log(max(light(ways, T, math.exp(z))[col], 1e-300) / want), -7, 6, xtol=1e-6)
    return math.exp(z), light(ways, T, math.exp(z))


# ------------------------------------------------------------------------------------------------ the checks
def s1():
    w = np.array([10, 15, 23, 40]) / U[0]; s = np.arange(-150, 150.001, .015); V = 2 / (s * s + 4)
    if MUT == "a leak":
        V = V - .02j * np.exp(-s * s)
    A, B = scatter(s, V, w); G, R = 1 / abs(A) ** 2, abs(B / A) ** 2
    t, rs = 1 / A, B / A                                           # as the sky sees it; the mirror gives the face's side
    A2, B2 = scatter(s, V[::-1], w); rf = B2 / A2
    unit = max(abs(G + R - 1)); same = max(abs(abs(rf) ** 2 - R))
    b = -rf / t; nought = abs(rf + t * b) ** 2; power = abs(b) ** 2
    ok = unit < 1e-6 and same < 1e-6 and max(abs(power * G / R - 1)) < 1e-6 and max(nought) < 1e-12
    ok &= max(abs(R[:3] - [.97, .523, .013])) < 2e-3 and abs(R[3] / 5.4e-6 - 1) < .05
    txt = "; ".join("%g GeV: over %.4g, not %.4g; pasts of what is found there: our sky %.3g, our mouth's edge %.3g, "
                    "position n's sky %.3g; matched wave %.3g" % (g, G[i], R[i], G[i] ** 2, G[i] * R[i], R[i], power[i])
                    for i, g in enumerate((10, 15, 23, 40)))
    return ok, "over + not over = 1 to %.0e, alike from both sides; small mouth, lowest wave: %s" % (unit, txt)


def s2():
    d = .05; h = .04; s = np.arange(0, PI / (2 * d) + 100, h)
    x = bisect(lambda x: x + np.arctan(x / d) / d - s, np.zeros_like(s), s + 1); R2 = x * x + 1 + d * d
    w = np.arange(.33, .85, 5e-5); T, back = (q[0] for q in evenodd((2 * (x * x + d * d) / R2 ** 2)[:, None], h, w))
    z = np.arange(0, 300, .02); G, R = (q[0] for q in evenodd((2 / (z * z + 4))[:, None], .02, w))
    top = [j for j in range(1, len(w) - 1) if T[j] > .05 and T[j] >= T[j - 1] and T[j] > T[j + 1]]; rows, ok = [], True
    for j in top[2:7]:
        a = j - int(np.argmax(T[j::-1] < T[j] / 2)); b = j + int(np.argmax(T[j:] < T[j] / 2))
        F = 4 * R[j] / G[j] ** 2; law = 2 * math.asin(min(1, F ** -.5)) / PI * d
        rows.append("%.3f (by %.4f, one hill %.3f, width %.4f, law %.4f)" % (w[j], T[j], G[j], w[b] - w[a], law))
        ok &= T[j] > .99 and abs((w[b] - w[a]) / law - 1) < .12
    ok &= T.max() > .9999; one = G / (1 + R) if MUT != "one way only" else G * G; got = []
    for a in (.4, .5, .6, .7):
        m = (w >= a) & (w < a + 2 * d); got.append((T[m].mean(), one[m].mean(), (G * G)[m].mean()))
        ok &= abs(got[-1][0] / got[-1][1] - 1) < .13
    sh = []
    for g in (10, 15, 23):
        a, b = (q[0, 0] for q in evenodd((2 / (z * z + 4))[:, None], .02, np.array([g / U[0]]))); F = 4 * b / a ** 2
        sh.append("%g GeV: %.2g of the colours by half or more; on the mean %.3g; one way %.2g" % (
            g, 1 if F < 1 else 2 * math.asin(F ** -.5) / PI, a / (1 + b), a * a))
    return ok, "throat 1.001 wide, steps of %.2f: whole at %s.  Mean over colours, law G/(1 + R), one way G^2: %s.  " \
        "%s" % (d, "; ".join(rows), ", ".join("%.3f %.3f %.3f" % g for g in got), "; ".join(sh))


def s3():
    w, _, G, R = table(); C = comb(); red = (G < .5) * 1.; ok, out = True, []
    ways = {"one hill": [(G, 1.)], "two, one way": [(G * G, 1.)], "echoes as numbers": [(G / (1 + R), 1.)],
            "echoes as waves": C}
    read = {"charges": (11.1, .16), "small l": (1.51, .72), "large l": (1.05, .96)}
    for nm, T in WR.items():
        r = {}
        for k, v in ways.items():
            q = solve(v, T, N, 0)[1]; b, p = solve(v, T, E, 1); i = light(v, T, b, red)[0] / N
            z = brentq(lambda z: math.log(max(light(v, T, math.exp(z), red)[1], 1e-300) / E), -9, 6, xtol=1e-5)
            r[k] = q[1] / E, p[0] / N, i, light(v, T, math.exp(z), red)[0] / N
        ok &= abs(r["one hill"][0] / read[nm][0] - 1) < .01 and abs(r["one hill"][1] - read[nm][1]) < .006
        ok &= r["two, one way"][1] < r["echoes as numbers"][1] < r["echoes as waves"][1] < 1
        out.append(nm + ": " + "; ".join("%s %.3f E, bits for E %.3f, %.4f, %.2f" % ((k,) + v) for k, v in r.items()))
    return ok, "(least W; of N, what E brings; of that in red colours: one hill lets by under half; what E would " \
        "bring in red colours alone)\n      " + "\n      ".join(out)


def s4():
    z = np.arange(0, 300, .02); out, ok = [], True
    for g in (10, 15):
        for e in (.01, .1, .3):
            a = [q[0, 0] for q in evenodd((2 / (z * z + 4))[:, None], .02, np.array([g / U[0] * (1 + e / 2) ** .5]))]
            b = [q[0, 0] for q in evenodd((2 / (z * z + 4))[:, None], .02, np.array([g / U[0] * (1 - e / 2) ** .5]))]
            T = a[0] * b[0] / (1 - math.sqrt(a[1] * b[1])) ** 2
            if MUT == "alike" and e > .2:
                T = 1.
            out.append("%g GeV, weights apart by %g: %.3f" % (g, e, T))
            ok &= {.01: T > .999, .1: T > .9, .3: T < .95}[e]
    u = np.linspace(1e-4, 1, 20001); two = [m for m in np.arange(.05, 1., .05) if (u * (1 - m * u)).argmax() < 20000]
    ok &= abs(min(two) - .55) < 1e-9; half = math.sqrt(2 * (1 - .5))
    return ok, "best share by at a like colour: %s.  A plain throat 1 wide, a load m on each side: two hills only for " \
        "m over 1/2 (first in steps of 0.05: %.2f); half loaded it has one, at the throat, %.2f units high (one face: " \
        "%.3f)" % (", ".join(out), min(two), half, math.sqrt(.5))


def s5():
    # 6 quanta, each by with G; light with an even beat; light as hot as can be: straight sums over what comes back
    G = .7; R = .3; n = 6; m = 2.; k = np.arange(400)
    fixed = sum(math.comb(n, j) * R ** j * G ** (n - j) * (j == 0) for j in range(n + 1))
    beat = sum(math.exp(-m) * m ** j / math.factorial(j) * G ** j for j in range(60))
    hot = float(((m / (1 + m)) ** k / (1 + m) * G ** k).sum())
    law = (n * -math.log(G), m * R if MUT != "forgets the share" else m, math.log1p(m * R))
    ok = max(abs(-math.log(a) / b - 1) for a, b in zip((fixed, beat, hot), law)) < 1e-9; out = []
    _, _, Gt, _ = table()
    for nm, T in WR.items():
        q = solve([(Gt, 1.)], T, N, 0)[1]; ok &= q[6] <= q[4] <= q[5] and q[4] > 1e25
        out.append("%s: %.2g quanta, %.1f in 100 of them back (%.1f of the energy), all over e^-%.2g, e^-%.2g, e^-%.2g; "
                   "the number back is sharp to %.0e" % (nm, q[2], 100 * q[4] / q[2], 100 * q[3] / q[1], q[5], q[4],
                                                         q[6], q[4] ** -.5))
    return ok, "-ln(all over) = n ln(1/G), the mean number back, ln(1 + it) wave by wave.  README's light at its " \
        "least W (fixed numbers, even beat, hottest): " + "; ".join(out)


def s6():
    # weight inside a sphere R, in each universe: a mouth, and a round front of light at a radius
    M1, Mn, W = 1., 1., .8; pay = W if MUT != "position n doesn't pay" else 0
    st = {"outside our mouth": ((M1, 3., W), (Mn, 0, 0)), "in the corridor": ((M1 + W, 0, 0), (Mn, 0, 0)),
          "out at position n": ((M1 + W, 0, 0), (Mn - pay, 3., W))}
    far = {k: tuple(m + (w if r < 50 else 0) for m, r, w in v) for k, v in st.items()}
    near = {k: tuple(m + (w if r < 1.5 else 0) for m, r, w in v) for k, v in st.items()}
    ok = len({tuple(round(q, 12) for q in v) for v in far.values()}) == 1
    f = lambda M, r: 1 - M / r ** 2; ok &= abs(f(M1 + W, 9.) - f(far["outside our mouth"][0], 9.)) < 1e-12
    tide = [(1e-15 / 1.) ** 2]                                     # uneven by all of it, r = 1e-15 m, seen from 1 m
    return ok, "from far off, ours and theirs: %s; the mouths: %s.  Uneven, the README changes the pull at 1 m by " \
        "%.0e of itself at the most" % ("; ".join("%s %.1f, %.1f" % (k, *v) for k, v in far.items()),
                            "; ".join("%.1f, %.1f" % v for v in near.values()), tide[0])


def shut(kind, T):
    """clocks after which the sum of the pull reaches ln(4k/LAM).  'stream': weight W = E comes evenly over T; 'mean':
    the whole goes over as sin^2 of an even turn over T, and gravity answers the mean share.  Pull sqrt(D)/(1 + D)"""
    pw = .5 if MUT != "pull as the share" else 1.
    if kind == "stream":
        k = lambda t: (t / T) ** pw; tot = lambda t: t * k(t) / (1 + pw)
    else:
        sn = lambda t: math.sin(PI * t / 2 / T); k = lambda t: sn(t) ** (2 * pw) / (1 + sn(t) ** 2); r = 2 ** -.5
        tot = lambda t: 2 * T / PI * r * (math.atanh(r) - math.atanh(math.cos(PI * t / 2 / T) * r))
        if T > 1e6:                                                # early on, where the sum is wanted
            tot = lambda t: PI * t * t / (4 * T) if pw == .5 else (PI / 2 / T) ** 2 * t ** 3 / 3
    g = lambda z: tot(math.exp(z)) - math.log(max(4 * k(math.exp(z)) / LAM, 1.0001))
    return math.exp(brentq(g, 0, math.log(T), xtol=1e-12)) if g(math.log(T)) > 0 else None


def s7():
    q = 1.5 / E; out = []; ok = abs(math.sqrt(q) - 1.9e-14) < 1e-15
    st = [shut("stream", T) for T in WR.values()]; me = [shut("mean", T) for T in WR.values()]
    ok &= 3e9 < st[0] < 6e9 and 4e10 < st[2] < 9e10                # READ: 4e9 to 6e10
    sh = [math.sin(PI * t / 2 / T) ** 2 for t, T in zip(me, WR.values())]; ok &= 1e-24 < sh[0] < 1e-23
    edge = brentq(lambda T: 2 * T / PI * .62323 - math.log(2 / LAM), 10, 1e4)
    low = brentq(lambda T: 2 * T / PI - math.log(2 / LAM), 10, 1e4); ok &= shut("mean", .9 * edge) is None
    ok &= shut("mean", 1.1 * edge) is not None; ok &= 90 < low < edge < 180
    for nm, a, b, c in zip(WR, st, me, sh):
        out.append("%s: stream shut after %.1g, the whole turning over after %.1g, when %.1g of it is over" % (
            nm, a, b, c))
    return ok, "one quantum of 1.5 units gives a pull %.1e.  %s.  Over within %.0f to %.0f clocks, the mean never " \
        "shuts it" % (math.sqrt(q), "; ".join(out), low, edge)


def s8():
    # n quanta, each cos q here and sin q there: the branches, and the share over in each
    out, ok = [], True
    for n in (10, 100, 1000):
        k = np.arange(n + 1)
        lg = np.array([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) for i in k])
        p = np.exp(lg - n * LN2); mean = (p * k / n).sum()
        wide = math.sqrt((p * (k / n - mean) ** 2).sum())
        ends = p[0] + p[-1]; ok &= abs(wide * 2 * math.sqrt(n) - 1) < 1e-9 and abs(math.log2(ends) - 1 + n) < 1e-6
        pull = (p * np.sqrt(k / n)).sum()
        out.append("%d: mean pull %.3f, spread of the share %.3f, all or none 2^%d" % (
            n, pull, wide, round(math.log2(ends))))
    # 8 of them under a law: one that turns each by itself, one that turns all 8 in one step.  In each branch: the pull
    # there is by what is over, times what is still to come, averaged
    m = 8; st = np.arange(2 ** m); over = np.array([bin(i).count("1") for i in st]) / m; met = []
    one = sum(((st[:, None] ^ st[None, :]) == 1 << j) * 1. for j in range(m)); whole = np.zeros_like(one)
    whole[0, -1] = whole[-1, 0] = 1
    if MUT == "a branch halfway":
        whole[0, 15] = whole[15, 0] = .5
    for H in (one, whole):
        e, v = np.linalg.eigh(H); top = 0.; end = 0.
        for t in np.linspace(0, PI / 2, 60):
            p = abs(v @ (np.exp(-1j * e * t) * v[0])) ** 2
            top = max(top, float((p * np.sqrt(over) * (1 - over)).sum())); end = p[-1]
        met.append((top, end))
    ok &= met[0][0] > .3 and met[1][0] < 1e-12 and abs(met[1][1] - 1) < 1e-9 and abs(met[0][1] - 1) < 1e-9
    # all at once as light: N bits in one clock
    w, many = np.linspace(1e-4, 60, 60001), 8.
    ent = lambda x: (1 + x) * np.log1p(x) - x * np.log(x)
    x = 1 / np.expm1(w); a, b = (np.trapezoid(many * w ** 2 * q, w) / (2 * PI) for q in (ent(x), w * x))
    th = (N / a) ** (1 / 3); cost = b * th ** 4 / E; ok &= 1e9 < cost < 5e9
    run = np.linspace(-math.sqrt(3), math.sqrt(3), 20001)
    go = np.trapezoid(1 / (1 + 1 / np.sqrt(run ** 2 + 1)), run)
    return ok, "halfway, quanta by themselves: %s.  Eight under a law: pull times what is still to come, at its most, " \
        "one by one %.2f, all in one step %.0e; both end over by %.4f, %.4f.  One thin round front goes from sphere 2 " \
        "to sphere 2 in %.2f clocks of the stream whatever it weighs; as free light in one clock it would weigh " \
        "%.1g E" % ("; ".join(out), met[0][0], met[1][0], met[0][1], met[1][1], go, cost)


def s9():
    z = np.arange(0, 60, .004); out, ok, w0 = [], True, math.sqrt(.5)
    for n in (1, 2, 4, 8):
        V = (n * n if MUT != "one wall for all" else 1) * 2 / (z * z + 4)
        G, R = (q[0] for q in evenodd(V[:, None], .004, n * np.array([.6, w0, .85]))); out.append((n, G))
    odds = [[math.log(max(g[i], 1e-300) / max(1 - g[i], 1e-300)) / n for n, g in out] for i in (0, 2)]
    rule = [-4 * math.sqrt(2) * (ellipk(1 - 2 * c * c) - ellipe(1 - 2 * c * c)) for c in (.6, .85)]
    ok &= all(abs(q[-1] / r - 1) < .015 and abs(q[-1] - r) < abs(q[0] - r) for q, r in zip(odds, rule)); slope = 4 * PI
    _, _, Gt, _ = table(); la = np.arange(1, 111); sums = []
    for T in WR.values():
        be, q = solve([(Gt, 1.)], T, N, 0); w, many, _, _ = table(); x = 1 / np.expm1(np.minimum(be * w / Gt, 700)) / Gt
        x = np.where(Gt > 2e-14, x, 0)
        tops = float(np.trapezoid((many * x * np.sqrt(la * (la + 1.))[:, None] / 2).sum(0), w)) * T / 2 / PI
        sums.append(tops / q[1])
    ok &= max(sums) < 1; most = E / w0
    return ok, "bound as 1, 2, 4, 8, share over at colour 0.6, 0.707, 0.85: %s; as e^(%.2f n), 1 - e^(-%.2f n).  " \
        "Both over and not only within 1/(4 pi n) = %.0e of the top.  With E in the lowest wave: over for sure up to " \
        "%.2g quanta (%.1f bits each).  The tops add up to %s of the least W" % (
            "; ".join("%.2g %.3f %.7f" % tuple(g) for _, g in out), rule[0], rule[1], 1 / slope / 6e27, most, NB / most,
            ", ".join("%.2f" % q for q in sums))


def s10():
    ok, out = True, []
    for n, u in ((2, 40.), (3, 30.), (4, 25.), (6, 20.)):          # H = -J(a+b + b+a) - U/2 sum n(n - 1), J = 1
        k = np.arange(n + 1.); H = np.diag(-u / 2 * (k * (k - 1) + (n - k) * (n - k - 1)))
        for i in range(n):
            H[i, i + 1] = H[i + 1, i] = -math.sqrt((i + 1) * (n - i))
        e = np.linalg.eigvalsh(H); law = 2 * n / (u ** (n - 1) * (math.factorial(n - 1) if MUT != "no count" else 1))
        out.append("%d: %.3g (law %.3g)" % (n, e[1] - e[0], law)); ok &= abs((e[1] - e[0]) / law - 1) < .06
    g = lambda T: PI / (2 * T); t = np.linspace(0, 1, 5); turn = np.sin(g(1.) * t) ** 2; ok &= abs(turn[-1] - 1) < 1e-12
    apart = lambda r: 1 / (1 + (r / 2) ** 2); ok &= abs(apart(2.) - .5) < 1e-12       # energies apart by r strengths
    y = 10.; per = math.log(y) - 1
    return ok, "strength for a turn in 1 clock %.2f units (%.0f; %.2g GeV), in 20: %.1g; %.1g GeV, in a long write " \
        "%.1e units, %.0e E.  Energies apart by twice the strength: at most half goes over.  Steps one by one under a " \
        "bond, splitting for n: %s; at bond x n = 10 steps it falls as e^(-%.1f n)" % (
            g(1), g(1) * U[0], g(1) * U[1], g(20) * U[0], g(20) * U[1], g(WR["large l"]), g(WR["large l"]) / E,
            ", ".join(out), per)


def glow():
    if "glow" not in CACHE:
        s = np.arange(-16, 260, .05); w = np.arange(.02, 3.2, .02)
        e = np.exp(bisect(lambda m: 1 + np.exp(m) + .5 * (m - np.log(2 + np.exp(m))) - s, np.full(s.shape, -60.),
                          np.full(s.shape, 7.)))
        r = 1 + e; f = e * (2 + e) / r ** 2
        A = [np.nan_to_num(1 / abs(scatter(s, l * (l + 1) * f / r ** 2, w)[0]) ** 2) for l in range(1, 7)]
        e = np.exp(bisect(lambda m: 1 + np.exp(m) + m - np.log(2 + np.exp(m)) - s, np.full(s.shape, -60.),
                          np.full(s.shape, 7.)))
        x = 1 + e; f = e * (2 + e) / (x * x + 1)                    # one face with E more: k = 1/2, f = 1 - 2/R^2
        B = [np.nan_to_num(1 / abs(scatter(s, l * (l + 1) * f / (x * x + 1), w)[0]) ** 2) for l in range(1, 7)]
        CACHE["glow"] = w, A, B
    return CACHE["glow"]


def s11():
    w, A, B = glow(); many = [2 * (2 * l + 1) for l in range(1, 7)]
    add = lambda q: sum(m * np.trapezoid(z, w) for m, z in zip(many, q)) / (2 * PI)
    occ = lambda r: [np.interp(w * r, w, a, left=0, right=1) / np.expm1(np.minimum(2 * PI * w * r, 600)) for a in A]
    alike = lambda n, m: np.log(np.sqrt((1 + n) * (1 + m)) - np.sqrt(n * m))
    j = np.arange(500); a, b = .7, 1.9
    straight = np.sqrt((a / (1 + a)) ** j / (1 + a) * (b / (1 + b)) ** j / (1 + b)).sum()
    ok = abs(alike(a, b) + math.log(straight)) < 1e-9
    power = add([w * n for n in occ(1.)]); every = LAM * E / power
    rate = lambda D: add([alike(n, m) for n, m in zip(occ(1.), occ(math.sqrt(1 + D) if MUT != "one weight" else 1.))])
    whole = rate(1.); small = rate(.01) / 1e-4; cold = add([.5 * np.log1p(b / np.expm1(4 * PI * w)) for b in B])
    q = 1.2 / E; one = small * q * q * WR["large l"]; ok &= whole > 0 and 10 < 1 / (whole * every) < 60
    ok &= 10 < 1 / (cold * every) < 100 and one * every < 1e-25
    return ok, "empty mouth, light's glow %.2g units a clock, all kinds %.0f times that.  E more on it: light alone " \
        "tells after %.0f clocks, all kinds %.0f.  A cold mouth that gets a pull of 1/2 by it: %.0f and %.0f.  One " \
        "quantum more: %.0e in the longest write" % (power, every, 1 / whole, 1 / whole / every, 1 / cold,
                                                      1 / cold / every, one * every)


def s12():
    x, g = np.polynomial.legendre.leggauss(200)

    def Q(nu, X):                                                  # the still field on an empty mouth's face
        b = 40 / (nu + 1); q = (x + 1) * b / 2
        return float((g * b / 2 * (X + math.sqrt(X * X - 1) * np.cosh(q)) ** (-nu - 1)).sum())
    ok = abs(Q(0, 7.) - .5 * math.log(4 / 3)) < 1e-9; l0 = 2 if MUT != "round part too" else 0
    S = lambda a, b=0: sum((l + 1) ** 2 / (2 * PI ** 2) * (
        Q(l / 2, 2 * a * a - 1) - (Q(l / 2, 2 * b * b - 1) if b else 0)) ** 2 for l in range(l0, 30))
    c = 3 * PI ** 2                                                # 8 pi G5 E, with G5 = 3 pi/(8 E)
    old = c * E * S(2., 3.) / PI; ok &= abs(old / 7e23 - 1) < .15   # READ, zeno_748: 7e23 a clock, places 2 and 3
    lump = c * E * S(2.) / PI; _, _, Gt, _ = table(); q = solve([(Gt, 1.)], WR["large l"], N, 0)[1]
    even = c * q[7] / E * S(2.) / PI; one = c * (q[1] / q[2]) ** 2 / E * S(2.) / PI * WR["large l"]
    near = c * q[7] / E * S(1.5) / PI; ok &= one < 1e-1 and 1e2 < 2 / near < 2 / even < 1e5
    return ok, "at sphere 2 against gone, pull 1: the whole as a lump %.0e soft quanta a clock; spread evenly %.1e, " \
        "so told after %.0e clocks (%.0e from sphere 1.5); one quantum %.0e in the longest write.  Places 2 and 3: " \
        "%.1e" % (lump, even, 2 / even, 2 / near, one, old)


def s13():
    # position n's one face, f = x^2 near it.  A quantum of weight D (in E) sits there; how late a later ray comes out
    D, n = 1e-6, 400001; u = np.linspace(2., 200., n); xx = 2 / u
    fin, fout = xx * xx + D, xx * xx; late = np.trapezoid(fin / fout - 1, u); law = D * (u[-1] ** 3 - 8) / 12
    law = law if MUT != "square law" else D * (u[-1] ** 2 - 4) / 12; ok = abs(late / law - 1) < 1e-6; out = []
    _, _, Gt, _ = table()
    for nm, T in WR.items():
        q = solve([(Gt, 1.)], T, N, 0)[1]; rho = q[2] / T; c = q[1] / q[2]; D = c / E
        sig = math.sqrt(q[7] / q[2] - c * c)
        a = .5 * math.log(16 / (rho * sig * sig * D * D)); b = (2016 / (rho * sig * sig * D * D)) ** (1 / 7)
        d = (75 / (rho * sig * sig * D * D)) ** (1 / 6); far = 2 / math.sqrt(D); ok &= 50 < a < 75 and b < d < far < T
        out.append("%s (%.2g quanta a clock, colour %.1f, spread %.1f): pull 1 %.0f, one face %.0e, cold bounce %.0e;"
                   " colours doubled at the one face only after %.0e" % (nm, rho, c, sig, a, b, d, far))
    return ok, "one quantum at position n's face makes later light late by (its weight/E) u^3/12.  Clocks until the " \
        "README's own later light has told: " + "; ".join(out)


CHECKS = [("S%d" % i, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13), 1)]
MUTANTS = [("S1", "a leak"), ("S2", "one way only"), ("S3", "half the tracks"), ("S4", "alike"),
           ("S5", "forgets the share"), ("S6", "position n doesn't pay"), ("S7", "pull as the share"),
           ("S8", "a branch halfway"), ("S9", "one wall for all"), ("S10", "no count"), ("S11", "one weight"),
           ("S12", "round part too"), ("S13", "square law")]


def run(show=True):
    bad = 0
    for n, f in CHECKS:
        r = f(); bad += not r[0]
        print("%-3s %s  %s" % (n, "ok " if r[0] else "BAD", r[1] if show else r[1][:90].split("\n")[0]))
    print("checks: %d of %d hold" % (len(CHECKS) - bad, len(CHECKS)))
    return not bad


def mutants():
    global MUT
    n = 0; fs = dict(CHECKS)
    for c, m in MUTANTS:
        MUT = m
        try:
            got = not fs[c]()[0]
        except (ValueError, ZeroDivisionError, OverflowError):
            got = True
        n += got; print("mutant %-3s %-24s %s" % (c, m, "caught" if got else "NOT CAUGHT"))
    MUT = None; print("mutants: %d of %d caught" % (n, len(MUTANTS)))
    return n == len(MUTANTS)


if __name__ == "__main__":
    t0 = time.time(); good = True
    if "--mutants" not in sys.argv:
        good = run("--selftest" not in sys.argv)
    if "--mutants" in sys.argv or "--selftest" in sys.argv:
        good = mutants() and good
    print("%.0f s; %s" % (time.time() - t0, "PASSED" if good else "FAILED"))
    sys.exit(not good)
