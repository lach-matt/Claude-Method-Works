#!/usr/bin/env python3
"""WRAPPED-886: what black hole stars tell our model (item 886).  Own code; nothing imported from the record.

usage: python3 wrapped_886.py [--selftest | --mutants | --tsv]
From the start: the bulk's reach l (0.667 nm; 10.607 um), N = 2.5e28 bits, Newton's G, and the constants of nature.
exact:    w2, w8, w9 (books on small cases), w11 (light's pace), w14 (the law's power), w20
computed: w1, w3, w5, w6, w12, w13, w17
estimate: w4, w7, w10, w15, w16, w18, w19
READ:     write 0.22 to 0.43 us; 0.23 to 0.46 ms, 0.47 E out meanwhile, leaving 0.15 to 0.29 us; ms, 44, 45; 48, 49
          clocks (CHECK-EDGE-850); the copy bears 2e-17; 6e-16 of E (CHECK-OPEN3-784, A9); a code ends at a half lost,
          a quarter to a third spoilt (INTACT-788, 3); a hole reaches down l ln(r/l) (CHECK-HALO-854, A); old lines at
          most 4e-10 of the dark matter in the open sky (FIELD-855)
STARS:    face 5,000 K, 6e-5 dots a cubic megaparsec, one of 5e7 suns at 0.01 to 0.02 of its limit; covers of 1e24
          to 1e26 atoms a square cm, 1e9 to 1e11 a cubic cm (STARS-886, the print page of this item)
recalled: 27 first knocks a charge in a cm of air; 2 MeV a g/cm2; 36.1 g/cm2 in water; the count of holes today
Pairs: smallest; largest l."""
import math
import sys
import time
from fractions import Fraction as Q
import numpy as np
from scipy.integrate import solve_ivp

PI = math.pi
G, C, HB, KB, SB = 6.6743e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 5.670374e-8
A = 4 * SB / C
SUN, YR, EV, MP, AL = 1.98841e30, 3.15576e7, 1.602176634e-19, 1.67262e-27, 1 / 137.036
MU0 = 4e-7 * PI
KAP = 0.034                                             # m2/kg, free electrons in young gas
EPS = 0.1                                               # share of what falls in that comes out as light
ELL = (0.667e-9, 1.0607e-5)
N = 2.5e28
S = N * math.log(2)
WRITE = ((.22e-6, .43e-6), (.23e-3, .46e-3))
LEAVE = ((.15e-6, .29e-6), (.15e-3, .29e-3))
SHUT = ((44, 45), (48, 49))
ROWS = []


def near(a, b, tol=.05):
    return abs(a / b - 1) < tol


def row(what, small, large, unit, sure, check):
    f = lambda v: v if isinstance(v, str) else "%.3g" % v
    ROWS.append((what, f(small), f(large), unit, sure, check))


def hole(l):
    """radius m, weight J, clock s, heat J"""
    r = (2 * HB * G / C**3 * l * S / PI**2)**(1 / 3)
    return r, 3 * PI * r * r * C**4 / (8 * G * l), r / C, HB * C / (2 * PI * r)


H = [hole(l) for l in ELL]


def limit(M):
    return 4 * PI * G * M * C / KAP


def face(M, T=5000.0):
    """radius of a wrapping of weight M that shines at its limit with warmth T"""
    return math.sqrt(limit(M) / (4 * PI * SB * T**4))


def w1(mut=False):
    """a wrapped hole in the sky: glow, size"""
    M = 1e6 * SUN
    L, R = limit(M), face(M) if not mut else face(M, 50000.0)
    rs = 2 * G * M / C**2
    cold = HB * C**3 / (8 * PI * G * 1e4 * SUN * KB)
    row("glow of a wrapped body of 1e6 suns at its limit", L, L, "W", "computed", "w1")
    row("its face at 5,000 K", R, R, "m", "computed", "w1")
    row("own heat of a hole of 1e4 suns", cold, cold, "K", "computed", "w1")
    return near(L, 1.47e37) and near(R, 1.82e14) and near(R / rs, 6.2e4), \
        "1e6 suns: %.2e W, face %.2e m = %.0f earth-sun, %.1e edges; a hole of 1e4 suns is itself at %.0e K" % (
            L, R, R / 1.496e11, R / rs, cold)


def w2(mut=False):
    """how deep in gas the heart lies: the same for every weight"""
    d = []
    for m in (1e4, 1e6, 1e9):
        M = m * SUN
        R = face(M)
        d.append(KAP * M / (4 * PI * R * R) * (1 if not mut else m**.1))
    law = KAP**2 * SB * 5000.0**4 / (4 * PI * G * C)
    row("knocks deep the heart lies, any weight at its limit", law, law, "1", "exact law, at 5,000 K", "w2")
    return all(near(x, law, 1e-9) for x in d) and near(law, 1.63e5), "deep in knocks: %.3g for 1e4, 1e6, 1e9 suns" % law


def lane_emden():
    """a ball of gas and light, boiling through (n = 3): centre over mean density, centre's push in G M2/R4"""
    end = lambda x, y: y[0]
    end.terminal = True
    s = solve_ivp(lambda x, y: [y[1], -max(y[0], 0)**3 - 2 * y[1] / x], (1e-6, 10), [1, -1e-6 / 3], events=end,
                  rtol=1e-10, atol=1e-12)
    x, d = s.t[-1], -s.y[1][-1]
    return x / (3 * d), 1 / (16 * PI * d * d)


def heart(M, T, eta):
    """the hole whose feeding, eta of what heat can be carried through its reach, gives the whole's limit"""
    rho, p = lane_emden()
    rho *= 3 / (4 * PI)                                 # centre density in M/R3
    k = 4 / 3 * p / rho                                 # sound squared in GM/R
    L, R = limit(M), face(M, T)
    c = 4 * PI * eta * 4 * rho / math.sqrt(k)           # L = c G^1.5 Mh^2 M^.5 R^-2.5
    return math.sqrt(L * R**2.5 / (c * G**1.5 * math.sqrt(M)))


def w3(mut=False):
    """how fast it grows: bare, by its own limit; wrapped, by the whole's"""
    tE = KAP * C / (4 * PI * G)                         # c2 M / limit
    fold = tE * EPS / (1 - EPS)
    bare = math.log(100) * fold
    wrapped = fold * (1e4 / 1e6 if not mut else 1.0)
    row("100 to 1e4 suns, bare", bare / YR / 1e6, bare / YR / 1e6, "million years", "computed, a tenth as light", "w3")
    row("0 to 1e4 suns in 1e6", wrapped / YR / 1e6, wrapped / YR / 1e6, "million years", "computed", "w3")
    return near(bare / wrapped, 460.5, .01) and near(fold / YR, 4.28e7), \
        "one e-fold %.0f million years; to 1e4 suns bare %.0f, in 1e6 suns %.2f; %.0f times sooner" % (
            fold / YR / 1e6, bare / YR / 1e6, wrapped / YR / 1e6, bare / wrapped)


def w4(mut=False):
    """when the simple wrapping is gone: its face can't be cooler than some 4,000 K"""
    M = 1e6 * SUN
    lo, hi = heart(M, 4000.0 if not mut else 400.0, .1) / M, heart(M, 4000.0, .003) / M
    heat = 1.5 * G * M * M / face(M) / limit(M) / YR    # n = 3
    row("largest hole in the simple wrapping, of the whole", lo, hi, "1", "estimate", "w4")
    row("the wrapping's memory of its heat, 1e6 suns", heat, heat, "years", "estimate", "w4")
    p = math.log(heart(2 * M, 5000., .1) / heart(M, 5000., .1)) / math.log(2)
    return .005 < lo < .02 and .03 < hi < .1 and 3e3 < heat < 8e3 and near(p, 7 / 8, .01), \
        "hole over whole at 4,000 K: %.3f to %.3f; it goes as the whole^%.3f; heat lasts %.0f years" % (lo, hi, p, heat)


def w5(mut=False):
    """our hole by l and N alone, and what it glows on each plane during the quick write"""
    out = []
    for i, (r, E, clk, T) in enumerate(H):
        out.append((r, E, clk, T / EV / 1e9, [.235 * E / t for t in WRITE[i]],
                    [.47 * E / t * clk / T for t in WRITE[i]]))
    a, b = out
    e = .235 * H[0][1] if not mut else H[0][1]
    row("our hole's radius", a[0], b[0], "m", "computed", "w5")
    row("its weight E", a[1], b[1], "J", "computed", "w5")
    row("its heat", a[3], b[3], "GeV", "computed", "w5")
    row("its glow out on each plane during the write", .235 * a[1], .235 * b[1], "J", "READ share, computed", "w5")
    ok = near(a[0], 8.5e-18) and near(b[0], 2.1e-16) and near(a[1], 1.54e19) and near(b[1], 6.1e17) and \
        near(a[3], 3.70) and near(b[3], .147) and near(e, 3.62e18)
    return ok, "r %.2g; %.2g m, E %.3g; %.3g J, heat %.2f; %.3f GeV, a side %.1e to %.1e; %.1e to %.1e W, " \
        "%.1e; %.1e grains a clock at most" % (a[0], b[0], a[1], b[1], a[3], b[3], *a[4][::-1], *b[4][::-1], a[5][0],
                                               b[5][0])


def w6(mut=False):
    """can weight hold anything round our hole against its glow?"""
    out = []
    for i, (r, E, clk, T) in enumerate(H):
        P = [.235 * E / t for t in WRITE[i]][::-1]
        out.append(([p / limit(E / C**2) for p in P], [p / limit(1.0 if not mut else 1e6) for p in P]))
    row("glow on one plane over the light limit of E", out[0][0][0], out[1][0][0], "1, at least", "computed", "w6")
    row("weight whose limit it would be", "%.1e to %.1e" % tuple(out[0][1]), "%.1e to %.1e" % tuple(out[1][1]), "kg",
        "computed", "w6")
    ok = near(out[0][0][0], 6.6e21) and near(out[1][0][0], 6.2e18) and near(out[0][1][1], 2.2e24) and \
        near(out[1][1][0], 4.2e19)
    return ok, "over E's limit %.1e to %.1e; %.1e to %.1e times; asks %.1e to %.1e; %.1e to %.1e kg (Earth 6.0e24)" % (
        *out[0][0], *out[1][0], *out[0][1], *out[1][1])


def w7(mut=False):
    """at the hole's own edge, where the bulk's pull is strongest: push over pull on one loose charge at its heat"""
    out = []
    for i, (r, E, clk, T) in enumerate(H):
        sig = 8 * PI / 3 * (AL * HB * C / T)**2
        P = .235 * E / WRITE[i][1]
        pull = T / r if not mut else T / r * 1e9        # rest energy T, g = c2/r at the edge
        out.append(sig * P / (4 * PI * r * r * C) / pull)
    row("push over pull on a loose charge at the edge", out[0], out[1], "1, at least", "estimate", "w7")
    return near(out[0], 5.6e5, .1) and near(out[1], 1.3e4, .1), "push over pull at the edge %.1e; %.1e" % tuple(out)


def w8(mut=False):
    """a ball of gas under l, held by gravity that falls as 1/R3: stable only if its push stiffens faster than this"""
    n = Q(3)                                            # the gas fills three directions
    need = lambda k: 1 + Q(k) / n                       # weight's energy goes as R^-k, heat as R^(-n (gamma - 1))
    sky, bulk = need(1), need(2 if not mut else 1)
    row("least stiffness of a star: far over l; under l", str(sky), str(bulk), "gamma", "exact", "w8")
    return sky == Q(4, 3) and bulk == Q(5, 3), "a star asks gamma over %s where gravity is ours, over %s under l; " \
        "light has 4/3, plain gas 5/3" % (sky, bulk)


def entropy(psi, keep, n):
    rest = [i for i in range(n) if i not in keep]
    t = psi.reshape([2] * n).transpose(list(keep) + rest).reshape(2**len(keep), -1)
    p = np.linalg.svd(t, compute_uv=False)**2
    p = p[p > 1e-15]
    return -(p * np.log2(p)).sum()


def stirred(k, w, s, rng, stir=True):
    """k unsettled bits in a wrapping of w, s of them unknown; share of the k in the first m of all, m = 0 to k + w"""
    n, tot = k + w, 2 * k + w + s
    d = 2**n
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(z)
    U = q * (np.diag(r) / abs(np.diag(r))) if stir else np.eye(d)
    psi = np.zeros((2**(k + s), d), complex)
    for a in range(2**k):
        for b in range(2**s):
            psi[(a << s) | b, (a << w) | (b << (w - s))] = 1
    psi = (psi / np.linalg.norm(psi) @ U.T).reshape(-1)
    ref, out = list(range(k)), []
    for m in range(n + 1):
        o = list(range(k + s, k + s + m))
        i = entropy(psi, ref, tot) + (entropy(psi, o, tot) if m else 0) - entropy(psi, ref + o, tot)
        out.append(i / (2 * k))
    return out


def w9(mut=False):
    """order in a wrapping that stirs: in no part under half; if the wrapping has disorder of its own, later still"""
    rng = np.random.default_rng(886)
    a, b = stirred(1, 7, 0, rng, not mut), stirred(1, 7, 2, rng, not mut)
    row("order found in 1/4; 1/2; 3/4 of what a cold wrapping gives back", "%.2f; %.2f; %.2f" % (a[2], a[4], a[6]),
        "same", "1", "exact books, small case", "w9")
    row("the same, a quarter of the wrapping's own state unknown", "%.2f; %.2f; %.2f" % (b[2], b[4], b[6]), "same", "1",
        "exact books, small case", "w9")
    ok = a[2] < .06 and .4 < a[4] < .6 and a[6] > .9 and b[4] < .2 and .75 < b[6] < .97 and near(a[8], 1, 1e-6) and \
        near(b[8], 1, 1e-6)
    return ok, "cold: 2, 4, 6, 8 of 8 hold %.2f %.2f %.2f %.2f; with 2 unknown %.2f %.2f %.2f %.2f" % (
        a[2], a[4], a[6], a[8], b[2], b[4], b[6], b[8])


def w10(mut=False):
    """plain stuff that stays put by being heavy, not by weight, for the whole trip; what becomes of the grains"""
    out = []
    for i, (r, E, clk, T) in enumerate(H):
        en, res = 1.235 * E, []
        for j in (0, 1):
            t = WRITE[i][j] + LEAVE[i][j]
            res.append((t * math.sqrt(2 * en / (4 / 3 * PI * (1000. if not mut else 1.))))**.4)
        u = en / (4 / 3 * PI * res[1]**3)
        warm = KB * (u / A)**.25
        ten = (E / 41860 / (4 / 3 * PI * 1000))**(1 / 3)
        out.append((res[0], res[1], warm / EV / 1e3, 4 / 3 * en / warm / S, ten))
    row("water that stays put for the trip, radius", "%.1f to %.1f" % out[0][:2], "%.0f to %.0f" % out[1][:2], "m",
        "estimate", "w10")
    row("its warmth then", out[0][2], out[1][2], "keV", "estimate", "w10")
    row("grains of heat for each bit of the README", out[0][3], out[1][3], "1", "estimate", "w10")
    row("water that takes E and warms by ten degrees, radius", out[0][4], out[1][4], "m", "computed", "w10")
    ok = near(out[0][1], 5.4, .05) and near(out[1][1], 46, .05) and near(out[0][2], 6.7, .1) and \
        near(out[1][2], .61, .1) and 1e5 < out[1][3] < out[0][3] < 1e7 and near(out[0][4], 4440, .05)
    return ok, "stays put: %.1f to %.1f m, %.1f keV, %.1e grains a bit; %.0f to %.0f m, %.2f keV, %.1e.  Takes E for " \
        "ten degrees: %.0f; %.0f m" % (*out[0][:4], *out[1][:4], out[0][4], out[1][4])


def w11(mut=False):
    """whatever answers to the flip has to lie this near"""
    out = [[k / 2 * h[0] * (1 if not mut else 1e6) for k in s] for h, s in zip(H, SHUT)]
    row("farthest that can answer before a white edge shuts", out[0][1], out[1][1], "m", "exact, times READ", "w11")
    row("the same in the hole's radii", SHUT[0][1] / 2, SHUT[1][1] / 2, "r", "exact, times READ", "w11")
    return near(out[0][1], 1.9e-16) and near(out[1][1], 5.2e-15), \
        "within %.1f; %.1f r: %.1e; %.1e m, %.2f; %.1f protons' radii" % (SHUT[0][1] / 2, SHUT[1][1] / 2, out[0][1],
        out[1][1], out[0][1] / 8.4e-16, out[1][1] / 8.4e-16)


def w12(mut=False):
    """water right up to our hole: when does the first molecule reach the edge?"""
    out = []
    for i, (r, E, clk, T) in enumerate(H):
        v = 640.0
        b = r * C / v if not mut else r * (C / v)**2
        rate = 3.34e28 * PI * b * b * v
        out.append((b, 1 / rate / clk, rate * LEAVE[i][1]))
    feed = [.47 * h[1] / t[0] / C**2 / (4 * PI * h[0]**2 * C) for h, t in zip(H, WRITE)]
    row("clocks to the first molecule, in water", out[0][1], out[1][1], "clocks", "estimate", "w12")
    row("density round it that would feed it", feed[0], feed[1], "kg/m3", "computed", "w12")
    return near(out[0][1], 3.3e16, .1) and near(out[1][1], 2.1e12, .1) and feed[1] > 1e25, \
        "caught within %.1e; %.1e m; first after %.1e; %.1e clocks; %.0f; %.1e while it leaves; to feed it: %.0e; " \
        "%.0e kg/m3" % (out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], *feed)


def w13(mut=False):
    """a white face of 1e4 suns inside 1e6 suns of gas: its own light comes back"""
    m, M = 1e4 * SUN, 1e6 * SUN
    fold = 4 * G * m / C**3
    a = limit(M) * fold / (m * C * C)
    n = math.log(1 / a) if not mut else math.log(1 / a) * 10
    bare = math.log(m * C * C / (2.7 * KB * 2.725))
    v = math.sqrt(2 * m / M)
    own, whole = m * C * C / limit(m) / YR, m * C * C / limit(M) / YR
    row("white face of 1e4 suns in 1e6: black after", n * fold, n * fold, "s", "computed", "w13")
    row("the same in empty sky, one old grain waiting", bare * fold, bare * fold, "s", "computed", "w13")
    row("least time to empty gently: by its own limit; by the whole's", "%.3g; %.3g" % (own, whole), "same", "years",
        "computed", "w13")
    row("if it goes at once: the gas flies at", v, v, "of light's speed", "computed", "w13")
    return near(n, 34, .02) and near(bare, 169, .02) and near(n * fold, 6.7) and near(v, .141), \
        "%.0f e-folds, %.1f s; bare %.0f, %.0f s; to empty gently %.1e years, by its own limit %.1e; at a stroke the " \
        "gas goes at %.2f c" % (n, n * fold, bare, bare * fold, whole, own, v)


def w14(mut=False):
    """old holes under l in the hot start of a plane with a depth: weight goes as time^(2F/pi), until l/2c"""
    l, F = ELL[1], .5
    tc = l / (2 * C)
    m, t0 = 1e10, tc * 1e-6
    rho = lambda t: 3 / (32 * PI * G * t * tc)
    n = 40000
    f = (tc / t0)**(1 / n)
    m0, t = m, t0
    r2 = lambda x: 8 * G * l * x / (3 * PI * C * C) * (1 if not mut else 2)
    for _ in range(n):
        dt = t * (f - 1)
        k1 = F * 4 * PI * r2(m) * rho(t) * C
        m += F * 4 * PI * r2(m + k1 * dt / 2) * rho(t + dt / 2) * C * dt
        t += dt
    p = math.log(m / m0) / math.log(tc / t0)
    top = [x * C * C / (2 * G) / SUN for x in ELL]
    row("heaviest hole our bulk can change", top[0], top[1], "suns", "exact", "w14")
    row("until", ELL[0] / 2 / C, tc, "s after the start", "exact", "w14")
    return near(p, 2 * F / PI, 1e-3) and near(top[1], 3.6e-9), \
        "power %.4f against 2F/pi = %.4f; holes under %.1e; %.1e suns, till %.1e; %.1e s" % (
            p, 2 * F / PI, *top, ELL[0] / 2 / C, tc)


def w15(mut=False):
    """an old hole under l in a star's heart: its e-fold doesn't ask how heavy it is"""
    out, v, d = [], 5.0e5, 1.5e5
    for l in ELL:
        for M in (1e11, 1e12):
            r2 = 8 * G * l * M / (3 * PI * C * C)
            out.append(M / (PI * r2 * (C / v)**2 * v * d) * (1 if not mut else M / 1e11) / YR / 1e6)
    plain = v**3 / (4 * PI * G * G * 1e12 * d) / YR / 1e6
    row("e-fold of an old small hole in the Sun's heart", out[0], out[2], "million years", "estimate", "w15")
    return near(out[2], 56, .02) and near(out[2], out[3], 1e-9) and near(out[0], out[1], 1e-9), \
        "%.1e; %.0f million years, whatever its weight; by plain gravity %.1e for 1e12 kg" % (out[0], out[2], plain)


def w16(mut=False):
    """how clear the way has to be: a charge is noted at each knock it gives; light goes farther"""
    knock = 2700 / 1.2 * (1 if not mut else 1e-6)       # knocks for each kg/m2
    lig = 1 / (361 * 9 / 7)
    air = [t / 2700 for t in (.25, 1 / 3)]
    far = [math.sqrt(210 * knock / (4 * PI * t)) for t in (1 / 3, .25)]
    body = lig * 210 / (4 * PI * .25**2)
    grains = [.235 * h[1] / (1.1866 * h[3]) for h in H]
    left = [g / (4 * PI * far[1]**2) * 2e5 * EV for g in grains]
    safe = [math.sqrt(g * 2e5 * EV / (4 * PI * b / 70)) for g, b in zip(grains, (2e-17 * H[0][1], 6e-16 * H[1][1]))]
    v = math.sqrt(2 * left[0])
    row("air a charge README may pass in a metre", "%.1e to %.1e" % tuple(air), "same", "of our air", "estimate", "w16")
    row("70 kg spread so thin that it passes unnoted, radius", "%.0f to %.0f" % tuple(far), "same", "m", "estimate",
        "w16")
    row("light stopped by 70 kg in a ball of 0.25 m", 1 - math.exp(-body), 1 - math.exp(-body), "1", "computed", "w16")
    row("what the first glow leaves in their matter at that distance", left[0], left[1], "J/kg", "estimate, at least",
        "w16")
    row("distance at which a body bears it", safe[0], safe[1], "m", "estimate", "w16")
    ok = near(far[1], 388, .02) and near(left[0], 8.6e7) and near(left[0], left[1], .01) and 1.4e6 < safe[0] < 2e6 and \
        near(body, .576, .01)
    return ok, "air %.1e to %.1e; a knock each %.1e m of water; 70 kg over %.0f to %.0f m; light stopped %.2f; first " \
        "glow leaves %.1e; %.1e J/kg; it moves %.1e to %.1e; %.1f to %.1f m in the write; safe from %.1e; %.1e m" % (
            *air, 1 / knock / 1000, *far, 1 - math.exp(-body), *left, *[v * t for t in WRITE[0] + WRITE[1]], *safe)


def w17(mut=False):
    """how far down into the bulk the sky's holes reach; and how much matter wrapped holes hold"""
    reach = [[math.log(2 * G * m * SUN / C**2 / l) for m in (3, 1e6, 1e9)] for l in ELL]
    halo = [math.log(2 * G * 1e12 * SUN / C**2 / l) for l in ELL]           # the record's 57; 47
    rb = .0493 * 1.27e11                                # suns a cubic megaparsec, ordinary matter
    held = [6e-5 * m / rb for m in (1e5, 5e7 if not mut else 5e12)]
    row("holes of 3 suns; 1e6 suns reach down", "%.0f; %.0f" % tuple(reach[0][:2]), "%.0f; %.0f" % tuple(reach[1][:2]),
        "l", "READ rule, computed", "w17")
    row("that is", reach[0][0] * ELL[0], reach[1][0] * ELL[1], "m, for 3 suns", "computed", "w17")
    row("ordinary matter in wrapped holes at a time", held[0], held[1], "of all", "estimate: 1e5; 5e7 suns each", "w17")
    ok = near(halo[0], 57, .02) and near(halo[1], 47, .02) and near(reach[1][0] * ELL[1], 2.2e-4) and held[1] < 1e-6
    return ok, "reach %.0f, %.0f, %.0f; %.0f, %.0f, %.0f l: %.1e; %.1e m for 3 suns; matter held %.0e to %.0e" % (
        *reach[0], *reach[1], reach[0][0] * ELL[0], reach[1][0] * ELL[1], *held)


def w18(mut=False):
    """the heart of a wrapped hole against the star of 1987 (30 MeV): most that its heat can be; neutrinos from it"""
    out = []
    for m in (1e4, 1e2):
        rs = 2 * G * m * SUN / C**2
        u = limit(1e6 * SUN) / EPS / (4 * PI * rs * rs * C)
        T = KB * (u / A)**.25 / EV
        ne = u / (.9 * MP * C * C)                      # as many electrons as so fast a fall brings
        out.append((T, 1e-48 * (T / 1e6)**2 * ne * C * 10 * rs / C, rs))
    ratio = [3e7 / o[0] * (1 if not mut else 1e-3) for o in out]
    row("heat of the heart, at most, hole of 1e4; 100 suns in 1e6", out[0][0] / 1e3, out[1][0] / 1e3, "keV", "estimate",
        "w18")
    row("share of its light that turns to neutrinos by heat", out[0][1], out[1][1], "1, at most", "estimate", "w18")
    return near(out[0][0], 1340, .05) and 1e3 < ratio[1] < ratio[0] < 1e5 and max(o[1] for o in out) < 1e-12, \
        "%.1f; %.0f keV at most, %.0f; %.0f times cooler than 1987's; neutrinos %.0e; %.0e of the light" % (
            out[0][0] / 1e3, out[1][0] / 1e3, *ratio, out[0][1], out[1][1])


def w19(mut=False):
    """the one weighed dot: light bears 0.015 of its wrapping.  Turning, stirring, streaming, magnetism?"""
    M = 5e7 * SUN
    L = .015 * limit(M)
    R = math.sqrt(L / (4 * PI * SB * 5000.0**4))
    v = math.sqrt(G * M / R)                            # turning speed at the face
    col = [n * 1e4 * MP for n in (1e24, 1e26)]          # kg/m2, STARS
    den = [n * 1e6 * MP for n in (1e9, 1e11)]           # kg/m3, STARS
    push = [c * G * M / R**2 for c in col]              # what has to be borne, Pa
    light = KAP * col[0] * L / (4 * PI * R * R * C) / push[0]
    B = [math.sqrt(2 * MU0 * p) * 1e4 for p in push]    # gauss
    ask = [b / (d / 4.2e-28)**(2 / 3 if not mut else 1 / 3) * 1e9 for b, d in zip(B, den)]
    cap = math.sqrt(2 * MU0 * 4e-10 * 2.26e-27 * C * C) * 1e13
    stir = [4 * PI * R * R * c * v * v / 2 / (R / v) / L for c in col]
    flow = [4 * PI * R * c * v * YR / SUN for c in col]
    eat = L / (EPS * C * C) * YR / SUN
    row("weighed dot: its face", R, R, "m", "computed", "w19")
    row("turning speed there", v / 1e3, v / 1e3, "km/s", "computed", "w19")
    row("lines that would bear its cover, thin; thick", "%.0f; %.0f" % tuple(B), "same", "gauss", "estimate", "w19")
    row("old field that gives them if nothing is lost", "%.1f; %.1f" % tuple(ask), "same", "nanogauss today", "estimate",
        "w19")
    row("most old field the record allows", cap, cap, "nanogauss today", "READ, computed", "w19")
    row("stirring that would bear it, over its glow", "%.1f; %.0f" % tuple(stir), "same", "1", "estimate", "w19")
    row("streaming cover; what the glow asks", "%.0f; %.0f; %.3f" % (*flow, eat), "same", "suns a year", "estimate",
        "w19")
    ok = near(light, .015, .01) and near(R, 1.57e14) and near(B[0], 34, .1) and .3 < ask[1] < ask[0] < 3 and \
        near(cap, 4.5) and .3 < stir[0] < 1
    return ok, "face %.2e m = %.0f edges; %.0f km/s; light bears %.3f; lines %.0f to %.0f gauss, from %.1f; %.1f nG " \
        "today (the record allows %.1f); stirring costs %.1f to %.0f of the glow; streaming %.1f to %.0f suns a year, " \
        "%.3f eaten; round in %.1f years" % (R, R * C * C / (2 * G * M), v / 1e3, light, *B, *ask, cap, *stir, *flow,
                                             eat, 2 * PI * R / v / YR)


def w20(mut=False):
    """the light limit under l: pull 1/R3, light 1/R2, so it falls with distance and holds no layer steady"""
    r2 = Q(1)
    lim = lambda R, p: R**2 * r2 / R**p                 # glow at which push equals pull at R, up to one constant
    near_, far_ = [lim(Q(k), 3 if not mut else 2) for k in (1, 2, 4)], [lim(Q(k), 2) for k in (1, 2, 4)]
    drop = [H[i][0] / ELL[i] for i in (0, 1)]
    row("light limit at 1; 2; 4 r, under l", "%s; %s; %s" % tuple(near_), "same", "of that at r", "exact", "w20")
    return near_ == [1, Q(1, 2), Q(1, 4)] and far_ == [1, 1, 1], \
        "under l the limit at 1, 2, 4 r goes as %s, %s, %s; far off it is one number.  From r to l it falls by %.0e; " \
        "%.0e" % (*near_, *drop)


CHECKS = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20]


def main():
    t = time.time()
    if "--mutants" in sys.argv:
        bad = [f.__name__ for f in CHECKS if f(True)[0]]
        print("%d broken copies, %d caught%s, %.0f s" % (len(CHECKS), len(CHECKS) - len(bad), "; missed: " +
              ", ".join(bad) if bad else "", time.time() - t))
        return 1 if bad else 0
    good = 0
    for f in CHECKS:
        ok, words = f()
        good += ok
        if "--selftest" not in sys.argv and "--tsv" not in sys.argv:
            print("%-4s %s  %s\n       %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, words))
    if "--tsv" in sys.argv:
        print("what\tsmallest l\tlargest l\tunit\thow sure\tcheck")
        for r in ROWS:
            print("\t".join(r))
    else:
        print("%d of %d checks pass, %.0f s" % (good, len(CHECKS), time.time() - t))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
