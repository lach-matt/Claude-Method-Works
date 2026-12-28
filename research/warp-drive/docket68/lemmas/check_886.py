#!/usr/bin/env python3
"""CHECK-886: the second reader's own sums on STARS-886 and WRAPPED-886.  Nothing is imported from either page.
usage: python3 check_886.py [--selftest | --mutants]
READ in the record: write 0.22 to 0.43 us; 0.23 to 0.46 ms; edge shut after 44, 45; 48, 49 clocks; reach l ln(r/l).
recalled: 0.2 MeV m2/kg lost by a fast charge; 5.1e7 J/kg between water's atoms; the Sun's heart 150 g/cm3, 1.57e7 K.
Pairs: smallest; largest l."""
import math
import sys
import time
import numpy as np
from scipy.integrate import solve_ivp

PI, G, C, HB, KB = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.380649e-23
SB, EV, MP, SUN, YR, AU = 5.670374e-8, 1.602176634e-19, 1.67262e-27, 1.98841e30, 3.15576e7, 1.495979e11
ELL, BITS = (0.667e-9, 1.0607e-5), 2.5e28
S = BITS * math.log(2)
WRITE = ((.22e-6, .43e-6), (.23e-3, .46e-3))
LEAVE = ((.15e-6, .29e-6), (.15e-3, .29e-3))


def near(a, b, tol=.05):
    return abs(a / b - 1) < tol


def hole(l):
    """a hole with one more depth, by its room alone: S = 2 pi2 r3 / 4 G5, G5 = G l; T = 1/2 pi r; E = 3 S T / 2"""
    r = (4 * S * G * HB * l / (2 * PI**2 * C**3))**(1 / 3)
    T = HB * C / (2 * PI * r)
    return r, 1.5 * S * T, r / C, T


H = [hole(l) for l in ELL]
LANE_E, LANE_S, LANE_N = PI / 12, PI / 6, math.log(2) / PI     # one kind with its opposite: energy/T2, nats/T, grains/T


def k1(mut=False):
    """our hole from l and the bits; the least glow on n's side while the size is kept: root 2 over 6 of E"""
    a, b = H
    # unit: E = 1, clock = 1, hbar = 2 pi T with E = 3 S T/2; x = lanes x clocks / S
    hb = 2 * PI / 1.5                                   # hbar S / (E clock)
    T = 1 / 1.5                                         # T S / E
    glow = lambda x: 2 * LANE_E * T * T / hb * x        # both planes
    brings = lambda x: LANE_E / hb * x * (hb / (LANE_S * x))**2     # S nats on all lanes in x
    lo, hi = .1, 100.
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if glow(m) < brings(m) else (lo, m)
    side = glow(lo) / 2 if not mut else glow(lo)
    ok = near(a[0], 8.5e-18, .01) and near(b[0], 2.13e-16, .01) and near(a[1], 1.54e19, .01) and \
        near(b[1], 6.13e17, .01) and near(side, math.sqrt(2) / 6, 1e-9) and near(lo, math.sqrt(72), 1e-9) and \
        glow(2 * lo) / 2 > side
    return ok, "r %.3g; %.3g m, E %.3g; %.3g J, heat %.2f; %.3f GeV; quickest write %.3f S/lanes; a side %.4f E, a " \
        "slower one more" % (a[0], b[0], a[1], b[1], a[3] / EV / 1e9, b[3] / EV / 1e9, lo, side)


def k2(mut=False):
    """who is first at their matter?  share of the first glow's energy that is there before any of the README"""
    out, x = [], np.linspace(1e-4, 25, 60001)
    w = x / (np.exp(x) + 1)
    kinds = ((1, 5.11e-4), (1, .10566), (1, 1.777))
    for i, (r, E, clk, T) in enumerate(H):
        Tg, D, tw = T / EV / 1e9, 390., WRITE[i][0]
        if mut:
            tw = 1e-12
        lost = tot = 0
        for g, m in kinds:
            e = x * Tg
            v = np.sqrt(np.clip(1 - (m / np.maximum(e, m * 1.0001))**2, 1e-12, 1))
            lag = D / C * (1 / v - 1)
            ok = w * (e > m)
            lost += g * float((ok * np.clip(lag / tw, 0, 1)).sum())
            tot += g * float(ok.sum())
        out.append((1 - lost / tot, tw * C))
    return out[0][0] > .85 and out[1][0] > .98, "first by %.0f m; %.0f km at the least; of electrons, muons and taus " \
        "%.2f; %.4f of the energy is there before any README, the slow rest comes with it" % (
            out[0][1], out[1][1] / 1e3, out[0][0], out[1][0])


def k3(mut=False):
    """what it does to 70 kg spread over 390 m; and what the README itself does there"""
    out = []
    for r, E, clk, T in H:
        n1 = math.sqrt(2) / 6 * E / (LANE_E / LANE_N * T)       # grains of the first glow at n
        n2 = S * LANE_N / LANE_S                                # grains of the README, at the least
        dose = lambda n: n / (4 * PI * 390.**2) * (.2e6 * EV if not mut else .2e3 * EV)
        out.append((dose(n1), n2 / n1, dose(n1) * 1.66e-27 / EV, LANE_E / LANE_N * T / EV / 1e9))
    a, b = out
    return near(a[0], 8.6e7) and near(a[0], b[0], 1e-6) and a[0] > 5.1e7 and near(a[1], math.sqrt(2), 1e-6), \
        "%.1e; %.1e J/kg, %.2f eV a nucleon, over the 5.1e7 that holds water's atoms; grains of %.1f; %.2f GeV; the " \
        "README leaves %.2f times as much, 9/8 more if full all along" % (a[0], b[0], a[2], a[3], b[3], a[1])


def shares(k, m, rng, times):
    """k bits tied to a witness, stirred with m bits in one known state: what each share tells of them, 0 to 1"""
    n = k + m
    acc = np.zeros(n + 1)
    for _ in range(times):
        z = rng.normal(size=(2**n, 2**k)) + 1j * rng.normal(size=(2**n, 2**k))
        q = np.linalg.qr(z)[0] / 2**(k / 2)             # columns: images of the 2^k known starts
        for a in range(n + 1):
            t = q.reshape(2**a, 2**(n - a), 2**k)

            def ent(M):
                p = np.linalg.svd(M, compute_uv=False)**2
                p = p[p > 1e-15]
                return -(p * np.log2(p)).sum()
            acc[a] += (k + ent(t.reshape(2**a, -1)) - ent(t.transpose(0, 2, 1).reshape(2**(a + k), -1))) / (2 * k)
    return acc / times


def k4(mut=False):
    """'no share under half holds any': only when the wrapping is far larger than the order"""
    rng = np.random.default_rng(1)
    big, small = shares(1, 9, rng, 6), shares(4, 6, rng, 3)
    ramp = lambda a, k, n: min(1, max(0, (2 * a + k - n) / (2 * k)))
    wide = 1 / (2 * 6e5) if not mut else .2
    ok = big[2] < .02 and .05 < big[4] < .2 and near(big[5], .5, .08) and big[8] > .97 and small[4] > .2 and \
        near(ramp(4, 4, 10), .25, 1e-9) and wide < 1e-5
    return ok, "1 bit in 10: shares 2, 4, 5, 6, 8 hold %.3f %.2f %.2f %.2f %.2f.  4 bits in 10: share 4 holds %.2f " \
        "(law %.2f).  Ours: from %.1e of the whole under half" % (big[2], big[4], big[5], big[6], big[8], small[4],
                                                                    ramp(4, 4, 10), wide)


def k5(mut=False):
    """half of what?  Light that cools takes 0.6 of its energy out in the first half of its grains; stuff counts too"""
    half = 1 - .5**(4 / 3 if not mut else 1)
    out = []
    for i, (r, E, clk, T) in enumerate(H):
        en, t = 1.2357 * E, WRITE[i][1] + LEAVE[i][1]
        R = (t * math.sqrt(2 * en * 3 / (4 * PI * 1000)))**.4
        V = 4 / 3 * PI * R**3
        M = 1000 * V
        a = 4 * SB / C
        lo, hi = 1., 1e10
        for _ in range(200):                            # heat shared by light and stuff
            th = math.sqrt(lo * hi)
            lo, hi = (th, hi) if a * th**4 * V + 1.5 * 13 * M / (18 * MP) * KB * th < en else (lo, th)
        light = 4 / 3 * a * th**3 * V / KB / math.log(2)
        stuff = 0
        for num, mass, g in ((10, 9.109e-31, 2), (2, MP, 2), (1, 16 * MP, 1)):
            n = num * M / (18 * MP) / V
            lam = 2 * PI * HB / math.sqrt(2 * PI * mass * KB * th)
            stuff += n * V * (2.5 + math.log(g / (n * lam**3))) / math.log(2)
        own = 3880 * M / KB / math.log(2)               # water at room warmth, 3.9 kJ/kg K
        out.append((R, light / (light + stuff), .5 + own / (light + stuff) / 2, (light + stuff) / BITS, th * KB / EV))
    s, b = out
    ok = near(half, .603, .01) and near(s[0], 5.4) and near(b[0], 46) and s[1] > .5 and b[1] < .1 and \
        .5 < s[2] < .52 and .5 < b[2] < .6
    return ok, "half the grains carry %.2f of the energy.  Water %.1f; %.0f m: of its disorder light holds %.2f; " \
        "%.3f; order starts past %.3f; %.3f of all; %.1e; %.1e bits a bit; %.1f; %.2f keV" % (
            half, s[0], b[0], s[1], b[1], s[2], b[2], s[3], b[3], s[4] / 1e3, b[4] / 1e3)


def sheet(th0, far=100.):
    """a still sheet without push that starts on the hole's edge at the angle th0 off the axis: its height far off"""
    def f(s, y):                                        # by its own length: R, th, a; a: angle off straight outward
        R, th, a = y
        F = max(1 - R**-2, 1e-14)
        q = math.sqrt(F)                                # weight q (R sin th)^2; turn: slope of ln weight across
        turn = -math.sin(a) * q * (R**-3 / F + 2 / R) + math.cos(a) / R * 2 / math.tan(th)
        return [q * math.cos(a), math.sin(a) / R, turn - q * math.sin(a) / R]
    e, c = 1e-4, 1 / math.tan(th0)
    out = lambda s, y: y[0] - far
    out.terminal = True
    s = solve_ivp(f, (e, 5 * far), [1 + e * e / 2, th0 + c * e * e / 2, c * e], events=out, rtol=1e-10, atol=1e-13,
                  method="DOP853")
    return s.y[0][-1] * math.cos(s.y[1][-1])


def k6(mut=False):
    """a second plane near a hole that is wide against the gap runs into it; and how far down the sky's holes reach"""
    zs = [sheet(t) for t in (.02, .1, .3, .5, .7, .9, 1.1, 1.3, 1.5)]
    top = max(zs)
    reach = [[l * math.log(2 * G * m * SUN / C**2 / l) for m in (3, 1e6)] for l in ELL]
    least = [3 * PI * C**2 * (d / top)**2 / (8 * G * l) for d, l in zip((1.2 * H[0][0], 1.2 * H[1][0]), ELL)]
    if mut:
        reach = [[x * 10 for x in y] for y in reach]
    ok = near(top, .67) and near(zs[0], .61) and near(zs[-1], .071) and near(reach[0][0], 2.0e-8) and \
        near(reach[1][0], 2.2e-4) and max(least) < 1e4
    return ok, "a sheet without push runs into the hole up to %.2f radii off, any under 0.6 does; reach for 3 suns " \
        "%.1e; %.1e m; at 1.2 of our radii off every hole over %.0f; %.0f kg is shared" % (
            top, reach[0][0], reach[1][0], *least)


def k7(mut=False):
    """the wrapped hole: glow, face, depth, growth; and STARS' face against the edge"""
    kap = .034
    L = lambda M: 4 * PI * G * M * C / kap
    R = lambda M, T=5000.: math.sqrt(L(M) / (4 * PI * SB * T**4))
    deep = [kap * m * SUN / (4 * PI * R(m * SUN)**2) for m in (1e4, 1e8)]
    fold = kap * C / (4 * PI * G) / 9 / YR / 1e6
    f = 1590 * AU
    edges = f * C**2 / (2 * G * 2e6 * SUN)
    heavy = f * C**2 / (2 * G * SUN) if not mut else 1.
    return near(R(1e6 * SUN), 1.82e14) and near(deep[0], deep[1], 1e-9) and near(deep[0], 1.63e5) and \
        near(fold, 42.8) and near(edges, 4e4) and near(heavy, 8e10), \
        "1e6 suns: %.2e W, face %.0f earth-suns; %.2e knocks deep at any weight; e-fold %.1f, hole over whole = " \
        "t/%.0f million years; STARS: face %.0f edges, red by 1 in %.0f, by depth alone %.1e suns" % (
            L(1e6 * SUN), R(1e6 * SUN) / AU, deep[0], fold, fold, edges, 2 * edges, heavy)


def k8(mut=False):
    """the weighed dot: if it is wrapped and at its limit, how bright?  (2611.09397: 2e43 erg/s seen, 1e5.2 suns)"""
    lim = 4 * PI * G * 10**7.7 * SUN * C / .034 * 1e7
    seen = 2e43 if not mut else 2e45
    dex = math.log10(lim / seen)
    return near(lim, 7.4e45) and 2.3 < dex < 2.8, "limit %.1e erg/s; the wrapping's own light, 2e43, is %.4f of it, " \
        "%.1f powers of ten short; Nature's 0.02 is by a rule from near-by holes" % (lim, seen / lim, dex)


def k9(mut=False):
    """a white hole in a star: black after how long; and a stroke"""
    m, M = 1e4 * SUN, 1e6 * SUN
    clock = 4 * G * m / C**3
    n = math.log(m * C**2 / (4 * PI * G * M * C / .034 * clock)) if not mut else 60.
    return near(n, 34, .03) and near(n * clock, 6.7) and near(math.sqrt(2 * m / M), .141), \
        "%.1f e-folds of %.3f s: %.1f s; at a stroke %.3f of light's speed" % (n, clock, n * clock, math.sqrt(2 * m / M))


def k10(mut=False):
    """an old hole under l in the Sun's heart: its e-fold, up to which weight, and what then"""
    rho, cs = 1.5e5, 5.05e5
    out = []
    for l in ELL:
        gas = cs / (8 * G * l * rho)                    # pull as 1/R3, stuff that knocks, gamma 5/3
        v = .798 * math.sqrt(.85 * MP / (KB * 1.57e7))  # mean of 1/speed
        dust = 3 * C**2 / (8 * G * l * rho * C**2 * v)  # stuff that doesn't
        top = l * cs**2 / G                             # its reach is l: from here on plain gravity
        plain = cs**3 / (PI * G**2 * top * rho)
        out.append([x / YR / 1e6 for x in (gas, dust, plain)] + [top / SUN])
    b = out[1]
    old = .87 * C**2 * 5 / 3 * 5e5 / (16 * PI * G**2 * 8e4 * b[3] * SUN) / YR / 1e6
    if mut:
        old = 1.
    ok = 15 < b[0] < 25 and 40 < b[1] < 60 and near(b[2] / b[0], 8 / PI, .05) and near(b[3], 2e-14, .05) and old > 4600
    return ok, "%.0f to %.0f million years; %.0e at the smallest; up to %.0e suns, then plain gravity's %.0f or less; " \
        "by the 2023 rate %.0e there" % (b[0], b[1], out[0][1], b[3], b[2], old)


def k11(mut=False):
    """a slip of the fed hole; and what is near enough to answer the flip"""
    slip = math.exp(math.sqrt(2) / 3)
    far = [k / 2 * h[0] * (1 if not mut else 2) for k, h in zip((45, 49), H)]
    return near(slip, 1.602, .001) and near(far[0], 1.9e-16) and near(far[1], 5.2e-15), \
        "a slip grows %.3f times; there and back within %.1e; %.1e m; what was set going beforehand may come from " \
        "farther" % (slip, *far)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11]


def main():
    t = time.time()
    if "--mutants" in sys.argv:
        if not all(f()[0] for f in CHECKS):
            sys.exit("the sums themselves fail: broken copies say nothing")
        bad = [f.__name__ for f in CHECKS if f(True)[0]]
        print("%d broken copies, %d caught%s, %.0f s" % (len(CHECKS), len(CHECKS) - len(bad),
                                                        "; missed: " + ", ".join(bad) if bad else "", time.time() - t))
        return 1 if bad else 0
    good = 0
    for f in CHECKS:
        ok, words = f()
        good += ok
        if "--selftest" not in sys.argv:
            print("%-4s %s  %s\n       %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, words))
    print("%d of %d checks pass, %.0f s" % (good, len(CHECKS), time.time() - t))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
