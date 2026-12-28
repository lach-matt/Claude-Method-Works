#!/usr/bin/env python3
"""check_halo_854.py -- second reader of HALO-854.md (item 854).  Own code; imports nothing from the page's script.
Units SI unless said.  Pairs: smallest; largest l (0.667 nm; 10.607 um).
exact:    c1, c2, c3 (laws)      computed: c4 to c7      estimate: c8 to c12
READ:     1901.05966 table (../sparc_btfr.txt, 123 of 123 rows equal to its source), 2406.09685 table 2, 1903.09972
          tables 2, 5, 1207.3167 eqs. 53, 79 to 83, 2409.12261, 2408.13305 table II, 2605.28953, 2509.20533,
          Sartoris and others 2014 (ApJL 783, L11), Pizzuti and others 2026 (JCAP 03, 022), Mahdavi and others 2008
recalled: the sky's X-ray light, neutron stars' size and age, shares of a cluster's mass, bumps on the sky
Closed here: how shares are found or read; coupled sides.  No sum through a Cauchy horizon.
Run: --selftest, --mutants, none: both.
"""
import math
import os
import sys
import time

G, C, HB, KB, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
SUN, PC, YR, LY = 1.98841e30, 3.0856775814913673e16, 3.15576e7, 9.4607304725808e15
GEV, PI = 1e9 * EV / C**2, math.pi
AGE, ELL = 13.8e9 * YR, (0.667e-9, 10.607e-6)
RHO = 0.4e6 * GEV                                                       # kg/m^3 near the Sun
MH, RH = 1e12 * SUN, 250e3 * PC
RDM = 0.264 * 3 * (67.4e3 / (1e6 * PC)) ** 2 / (8 * PI * G)
HERE = os.path.dirname(os.path.abspath(__file__))


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def lsim(f, a, b, n=600):
    return simpson(lambda u: f(math.exp(u)) * math.exp(u), math.log(a), math.log(b), n)


def width5(m, e):
    return math.sqrt(8 * G * e * m / (3 * PI)) / C


def heavy5(r, e):
    return 3 * PI * C**2 * r * r / (8 * G * e)


def l5(e):
    return (G * e * HB / C**3) ** (1 / 3)


def c1(mut=False):
    """one plain edge: R over R_s = (c/v)^2/2, and how near the heaviest clusters come"""
    rs = 2 * G * MH / C**2
    v = math.sqrt(G * MH / RH) * (2 if mut else 1)
    m, r = 3e15 * SUN, (3e15 * SUN / (200 * 4 * PI / 3 * 9.2e-27)) ** (1 / 3)
    big = math.sqrt(G * m / r)
    return near(RH / rs, (C / v) ** 2 / 2, 1e-9) and big > 1.9e6, \
        "R/Rs = %.2e = (c/v)^2/2; 1e12 suns: %.2f ly; a cluster of 3e15 suns turns at %.0f km/s: %.1e, so 'under " \
        "20,000' is some 10,000" % (RH / rs, rs / LY, big / 1e3, (C / big) ** 2 / 2)


def c2(mut=False):
    """a hole on another plane: plain only while its width beats that plane's depth; deeper it is a hole of the bulk"""
    rs = 2 * G * MH / C**2
    plain = [math.log(rs / e) for e in ELL]
    same = [math.log(RH / e) for e in ELL]
    out, ok = [], True
    for e in ELL:
        # round hole of the bulk (AdS-Schwarzschild), at rest at depth z0 = RH for one instant; felt E = M l/z0
        x4 = 4 / (3 * PI) * rs * RH / e**2                                          # (r_h/l)^4, wide against l
        x = x4 ** 0.25
        top = RH / (2 * x)
        # the page's flat face for the density felt in the middle: rho0 = 8 E/(pi^2 z0^3), falls as (1 + r^2/z0^2)^-4
        rho0 = 8 * MH / (PI**2 * RH**3) * (3 if mut else 1)
        zh = (3 * C**2 * e**2 / (8 * PI * G * rho0)) ** 0.25
        ok &= near((zh / top) ** 4, 2.0, 1e-9)                                      # 2: only the name of the depth
        out.append((x, math.log(top / e)))
    whole = simpson(lambda u: 4 * PI * u * u / (1 + u * u) ** 4, 0, 60, 20000)
    ok &= near(whole, PI**2 / 8, 1e-4)
    return ok, "plain while the other plane lies under %.0f; %.0f l down; at %.0f; %.0f l it is felt as wide as the " \
        "halo. That is one round hole of the bulk, %.0e; %.0e l wide, its top %.1f; %.1f l below us (the page's " \
        "bulge: 39.5; 34.6): edge as wide as the halo, weight 1e12 suns. Felt density even inside, then r^-8; it " \
        "falls: 1.4 times wider after %.1e yr" % (*plain, *same, out[0][0], out[1][0], out[0][1], out[1][1], RH / C / YR)


def c3(mut=False):
    """bending over pull: every still, trace-free halo gives 3/4, whatever its push; the print's 18 in 100"""
    ok = True
    for a in (1.0, 1.7, 3.0):                                                        # three pushes, radial, any shape
        p = lambda r: (1 + r * r) ** -a
        dp = lambda r: -2 * a * r * (1 + r * r) ** (-a - 1)
        rho = lambda r: 3 * p(r) + r * dp(r)                                          # still, and trace nought
        for R in (0.5, 2.0, 7.0):
            m = simpson(lambda r: 4 * PI * r * r * rho(r), 0, R)
            pull, curve = m + 4 * PI * R**3 * p(R), m
            ok &= near((pull + curve) / 2 / pull, 0.75 if not mut else 0.8, 1e-6)
    cold = 2 * simpson(lambda q: 2 * 1.0, 0, PI / 2)                                  # of v^2/c^2, cold 1/r^2: 2 pi
    bulk = 2 * simpson(lambda q: 1.5, 0, PI / 2)                                      # print's own metric: 3 pi/2
    ok &= near(cold, 2 * PI, 1e-9) and near(bulk, 4.712, 1e-3) and near(bulk / 4, 1.18, 5e-3)
    # a warm lump that nothing holds: Phi = Psi at every moment
    s3 = 1 / math.sqrt(3)
    g = lambda x: x * math.exp(-x * x)
    den = lambda r, t: (g(r - s3 * t) + g(r + s3 * t)) / (2 * r)
    rs = [0.01 * i for i in range(1, 1201)]

    def psi(t, R):
        m = 0.0
        tot = 0.0
        prev = 0.0
        for r in rs:
            cur = 4 * PI * r * r * den(r, t)
            m += (prev + cur) / 2 * 0.01
            prev = cur
            if r >= R:
                tot -= m / r**2 * 0.01
        return tot - m / rs[-1]
    h = 0.05
    acc = (psi(0.3 + h, 1.0) - 2 * psi(0.3, 1.0) + psi(0.3 - h, 1.0)) / h**2
    ok &= near(acc, 4 * PI * den(1.0, 0.3) / 3, 0.03)
    return ok, "3/4 exact for any still halo of the bulk's bend alone (trace nought, smooth middle), whatever its push; " \
        "1207.3167's own bend 4.712 v^2 against 2 pi v^2 = 6.283 for a cold one: %.3f, speed %.3f (its '18 in 100 more' " \
        "sets 4.712 against 4). A warm lump that nothing holds: Phi = Psi (Psi'' = 4 pi G p, to %.1f in 100), so 1, " \
        "not 3/4" % (bulk / cold, math.sqrt(bulk / cold), 100 * abs(acc / (4 * PI * den(1.0, 0.3) / 3) - 1))


def c4(mut=False):
    """one stream from the Galaxy's middle inside the star S2's path"""
    r0, ap, bh, gg = 8.2e3, 9.4e-3, 4.3e6, 4.30091e-3                                 # pc, suns
    per = 4 * PI * r0**2 * RHO / SUN * PC**3
    even = per * ap

    def slow(v0):
        v = lambda r: math.sqrt(v0**2 + 2 * 220**2 * math.log(r0 / max(r, 1)) + 2 * gg * bh * (1 / r - 1 / r0))
        return per * lsim(lambda r: v0 / v(r), 1e-7, ap)
    a, b, c = slow(500), slow(220 * math.sqrt(2 * math.log(250 / 8.2))), slow(2000)
    lim = 1200 * (100 if mut else 1)
    return a > 10 * lim and near(even, 84000, 0.02) and near(a, 13000, 0.02), \
        "%.0f suns at one speed; %.0f at 500 km/s here, %.0f if it just reaches 250 kpc, %.0f at 2000 km/s; one-sigma " \
        "limit 1200, so 11 to 70 times over" % (even, a, b, c)


def rows():
    out = []
    for line in open(os.path.join(HERE, "data", "sparc_btfr.txt")):
        if line.strip() and line[0] != "#":
            n, m, em, v, ev = line.split()
            out.append((float(m), float(em), math.log10(float(v)), float(ev) / float(v) / math.log(10)))
    return out


def ortho(q):
    """straight line by turning the axes: own spread across the line fitted; errors by dropping one tenth at a time"""
    def fit(w):
        best = (1e99, 0, 0)
        for sig in (0.0, 0.02, 0.026, 0.035, 0.05):
            lo, hi = math.atan(2.0), math.atan(6.0)
            for _ in range(45):
                t = [lo + (hi - lo) * k for k in (0.382, 0.618)]
                val = []
                for th in t:
                    c, s = math.cos(th), math.sin(th)
                    ww = [1 / ((em * c) ** 2 + (ev * s) ** 2 + sig**2) for m, em, v, ev in w]
                    d = [m * c - v * s for m, em, v, ev in w]
                    b = sum(x * y for x, y in zip(ww, d)) / sum(ww)
                    val.append((sum(x * (y - b) ** 2 - math.log(x) for x, y in zip(ww, d)), th, b))
                if val[0][0] < val[1][0]:
                    hi = t[1]
                else:
                    lo = t[0]
            best = min(best, min(val))
        return math.tan(best[1]), best[2] / math.cos(best[1])
    s, a = fit(q)
    drop = [fit([x for i, x in enumerate(q) if i % 10 != k])[0] for k in range(10)]
    m = sum(drop) / 10
    return s, a, math.sqrt(0.9 * sum((x - m) ** 2 for x in drop))


def c5(mut=False):
    """matter against flat speed; and what the cocoon paper's own table says about one strength for all"""
    q = rows()
    s, a, e = ortho(q)
    F = lambda x: x * x * (I(0, x / 2) * K(0, x / 2) - I(1, x / 2) * K(1, x / 2))
    disc, dark = F(3.2), 1 - math.exp(-3.2) * 4.2
    lk = []
    for mag in (-19.5, -21.0, -23.08):                                                # 1903.09972, eqs. 25, 26
        al, be = max(-1.56 - 0.076 * mag, 0), -2.14 - 0.117 * mag
        lk.append(2 * be / disc * dark / (1 - al - be))                               # L_KT / R_D
    want = 2.0 if not mut else 3.8
    return len(q) == 123 and near(s, 3.84, 0.03) and (s - want) / 0.25 > 5 and lk[2] > 5 * lk[0], \
        "123 galaxies: M ~ V^%.2f +- %.2f (page 3.84 +- 0.09), one strength asks V^2. The paper's own fit already " \
        "lets the strength differ: L over the disc's length %.1f, %.1f, %.1f at magnitudes -19.5, -21, -23.1" \
        % (s, e, *lk)


def I(n, x):
    return sum((x / 2) ** (2 * k + n) / (math.factorial(k) * math.factorial(k + n)) for k in range(25))


def K(n, x):
    return simpson(lambda t: math.exp(-x * math.cosh(t)) * math.cosh(n * t), 0, 8, 800)


def c6(mut=False):
    """light against motion: discs, and the clusters where it has been done in print"""
    s, a, e = ortho(rows())
    discs = ((10.08, 137.4, 11.9), (10.66, 180.1, 13.6), (10.95, 200.5, 11.9), (11.23, 236.1, 15.9))
    every = ((10.10, 137.3, 11.5), (10.66, 182.1, 10.8), (10.96, 204.7, 8.2), (11.29, 260.2, 6.2))
    res = []
    for t in (discs, every):
        q = [(v * 10 ** ((a - m) / s), ev * 10 ** ((a - m) / s)) for m, v, ev in t]
        w = [1 / y**2 for x, y in q]
        res.append((sum(x * z for (x, y), z in zip(q, w)) / sum(w), sum(w) ** -0.5))
    sy = 10 ** (0.1 / s) - 1
    hot = math.sqrt(0.75) if not mut else 1.0
    sig = [(x - hot) / math.hypot(d, sy) for x, d in res]
    d = 0.85                                                                          # dark share of a cluster
    ratio = (1 - d + 2 * d) / (1 - d + 1.5 * d)                                        # pull over bending
    w = d / 3 / math.hypot(0.15, 0.08)
    eta = 1 / (1 + d)
    return near(sig[0], 1.5, 0.12) and 1.7 < sig[1] < 2.2 and near(res[0][0], 0.971, 0.012), \
        "discs %.3f +- %.3f, all %.3f +- %.3f, +- %.3f: light-like off by %.1f; %.1f (the second sets round galaxies " \
        "against discs). In print: push %.2f of the weight expected in a cluster, seen 0.00 +- 0.15 +- 0.08 (%.1f " \
        "sigma); Psi/Phi %.2f expected, seen 0.93 -0.18 (-0.40 at 2 sigma) +- 0.47; gas over lensing %.2f expected, " \
        "seen 1.03 +- 0.07" % (*res[0], *res[1], sy, *sig, d / 3, w, eta, ratio)


def c7(mut=False):
    """the least holes, and how long what is left must last"""
    out = []
    for e in ELL:
        need = RDM / GEV / 1e6 / 2891.0 * 1e9 * EV                                     # J a bit of heat

        def gap(x, g=106.75):
            t = 22.5 * PI**2 * x**4 / 110 * l5(e) / C                                    # exact with b = 2r, 110 kinds
            rho = 3 * (2 / (3 * t)) ** 2 / (8 * PI * G) * C**2
            T = (30 * rho * (HB * C) ** 3 / (PI**2 * g)) ** 0.25
            return 0.75 * T / x**2 - need * (1e6 if mut else 1)
        lo, hi = 1.0, 1e12
        for _ in range(100):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if gap(mid) > 0 else (lo, mid)
        out.append((heavy5(l5(e), e), heavy5(lo * l5(e), e), math.log(AGE * C / l5(e)) / math.log(lo),
                    22.5 * PI**2 * lo**4 / 110 * l5(e) / C, lo * l5(e)))
    tp, mp = math.sqrt(HB * G / C**5), math.sqrt(HB * C / G)
    k = [math.log(AGE / tp) / math.log(m / 1e3 / mp) for m in (6.8e5, 1.14e6)]
    m5 = mp * 1e3 * (AGE / tp) ** 0.2                                                   # lightest mother under M^5
    ok = near(out[0][0], 7.4e-17, 0.02) and near(out[1][0], 3.0e-18, 0.02) and near(out[0][1], 2.9e-5, 0.05)
    return ok and near(out[1][1], 5.2e-7, 0.05) and near(k[0], 5.8, 0.01) and m5 > 5e6, \
        "least hole %.1e; %.1e kg; mothers %.1e; %.1e kg at the most, gone after %.0e; %.0e s; life size^%.1f; %.1f. " \
        "Plain: M^%.2f for 6.8e5 g, M^%.2f for the print's 1.14e6 g (print M^7); under M^5 the mother is over %.1e g, " \
        "where its leftovers can't be enough" % (out[0][0], out[1][0], out[0][1], out[1][1], out[0][3], out[1][3],
                                                 out[0][2], out[1][2], *k, m5)


SKY = ((0.5, 8), (1, 11), (3, 21), (10, 43), (30, 45), (60, 36), (100, 25), (200, 14), (500, 7), (1e3, 4))


def taken(u):
    """what a hole takes in of light, over its seen disc: a barrier for each turn (rough, own)"""
    s = 0.0
    for k in range(1, 30):
        y = k + 0.5
        s += (2 * k + 1) / (1 + math.exp(min(600, PI * (y * y - u * u) / y)))
    return s / u**2


def glow(m, e):
    r = width5(m, e)
    T = HB * C / (2 * PI * r)

    def rate(E):
        u = 2 * r * E / (HB * C)
        return u * u * taken(u) / (PI * HB) / math.expm1(min(E / T, 600))
    return r, T, rate


def c8(mut=False):
    """the foot of the window for small holes that glow; the oldest light doesn't lift it"""
    def most(m, e, part):
        r, T, rate = glow(m, e)
        n = 1.2e22 / (m / GEV) * (1e-4 if mut else 1)
        worst = 0.0
        for (a, x), (b, y) in zip(SKY, SKY[1:]):
            for j in range(6):
                E = a * (b / a) ** (j / 6)
                worst = max(worst, E * E * rate(E * 1e3 * EV) * 1e3 * EV * n / (4 * PI) /
                            (part * x * (y / x) ** (j / 6)))
        return 1 / worst
    out = []
    for e in ELL:
        for part in (1.0, 0.1):
            lo, hi = 1e7, 1e17
            for _ in range(40):
                m = math.sqrt(lo * hi)
                lo, hi = (m, hi) if most(m, e, part) < 1 else (lo, m)
            r, T, rate = glow(lo, e)
            P = lsim(lambda E: E * rate(E), T / 100, T * 40, 200)
            out.append((lo * 1e3, T / EV / 1e3, lo * C * C / P))
    a, a1, b, b1 = out
    return near(a[0], 6.2e15, 0.5) and near(b[0], 4.0e13, 0.5) and a[2] > 4.3e24 and b[2] > 1e25, \
        "own foot %.1e; %.1e g (page 6.2e15; 4.0e13), %.0f; %.1f keV; %.1e; %.1e g if nine tenths of the X-ray sky are " \
        "other things. The oldest light asks that the weight last 4e24; 1e25 s in such light (2408.13305): here %.0e; " \
        "%.0e s, so it doesn't lift the foot" % (a[0], b[0], a[1], b[1], a1[0], b1[0], a[2], b[2])


def c9(mut=False):
    """our own: old neutron stars against small holes in our bulk (they are wide, so they sweep up more)"""
    M, R, T = 1.4 * SUN, 1.2e4, 5e9 * YR
    comp = 2 * G * M / R / C**2
    gam = 1 / math.sqrt(1 - comp)
    beta = math.sqrt(1 - 1 / gam**2)
    # a five-dimensional hole takes in what comes nearer than r (1 + v)/v (exact)
    L = lambda b: b * gam * beta                                                        # turn at that aim, r = 1
    top = lambda q: max((1 - y) * (1 + q * q * y) for y in [i / 5000 for i in range(1, 5000)])
    aim = (1 + beta) / beta
    ok = near(top(L(aim)), gam**2, 1e-3)
    out = []
    for e in ELL:
        per = PI * aim**2 * 8 * G * e / (3 * PI * C**2)                                   # m^2 per kg of hole
        dm = per * M / (PI * R * R)                                                       # share swept in one pass
        loss = gam**2 * beta**2 * C**2 * dm * math.sqrt(1 - comp) * (1e-6 if mut else 1)
        vc = math.sqrt(2 * loss)

        def seldom(m):
            """holes caught in T, star at 150 km/s, halo's v0 = 220 km/s"""
            v0, u = 220e3, 150e3
            slow = 4 * PI / (PI**1.5 * v0**3) * vc**2 / 2 * math.exp(-(u / v0) ** 2)      # mean of 1/v under vc
            return RHO / m * PI * R * R * 2 * G * M / R / (1 - comp) * slow * T
        eat = 1 / (PI * 8 * G * e / (3 * PI * C**2) * 1e18 * 0.3 * C)                     # s, e-fold inside
        out.append((vc, seldom(1.0) / 3 * 1e3, eat))
    return ok and out[1][1] > 10 * 4e13 and out[0][1] < 6e15, \
        "one pass slows a hole enough if it came slower than %.2f; %.1f km/s; one star 5e9 yr old has then caught over 3 " \
        "unless the holes weigh %.0e; %.0e g or more; once in, the hole grows e-fold in %.0e; %.0e s. So at the largest " \
        "l the foot rises from 4e13 to some 1e15 g; at the smallest nothing changes" \
        % (out[0][0] / 1e3, out[1][0] / 1e3, out[0][1], out[1][1], out[0][2], out[1][2])


def c10(mut=False):
    """making them at the start: how rare, how high the bumps; and the leftovers' own way out"""
    out = []
    for e, m in zip(ELL, (6e12, 4e10)):                                                  # kg, the foot
        r = width5(m, e)
        rho = 3 * C**2 / (4 * PI * G * e * r)                                             # early law: H = c/r
        T = (30 * rho * C**2 * (HB * C) ** 3 / (PI**2 * 106.75)) ** 0.25
        beta = RDM / GEV / 1e6 / 2891.0 * 1e9 * EV / (0.75 * T) * (1e14 if mut else 1)
        lo, hi = 1.0, 40.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if math.erfc(mid / math.sqrt(2)) / 2 > beta else (lo, mid)
        out.append((T / EV / 1e9, beta, 0.45 / lo))
    rule = []
    for e, x in zip(ELL, (6.3e5, 4.2e5)):                                                 # c7's mothers
        r, te = x * l5(e), 22.5 * PI**2 * x**4 / 110 * l5(e) / C
        tc = e / 2 / C
        rule.append((tc / (r / 4 / C)) ** -0.25 * (te / tc) ** -0.5)
    return all(b < 1e-14 for _, b, _ in out) and all(1e-8 < x < 1e-4 for x in rule), \
        "glowing ones: heat %.0e; %.0e GeV, one place in %.0e; %.0e may fall in (fewer if they feed at the start), bumps " \
        "%.2f high where the sky's are 5e-5; leftovers: any share over 1 in %.0e; %.0e gives the same amount, for " \
        "mothers of the one weight" % (out[0][0], out[1][0], 1 / out[0][1], 1 / out[1][1], out[0][2], 1 / rule[0],
                                       1 / rule[1])


def c11(mut=False):
    """LIGO against leftovers: which mothers does 2509.20533 speak of?"""
    M = lambda T: 2e5 * SUN * 1e3 * (1e-3 / T) ** 2                                       # its eq. 5, g; T in GeV
    lo, hi = M(1e11), M(3e9)
    if mut:
        lo *= 1e-6
    f = 734 * 6000 * (5e5) ** (2 / 3 - 1.5)                                                # 2303.07661, eqs. 10, 11
    return lo > 1e6 and near(f, 80, 0.1), "its mothers weigh %.0e to %.0e g, over the 1e6 g that can leave enough; those " \
        "of 5e5 g that ruled the early sky would sound at %.0f Hz, in LIGO's band: a test" % (lo, hi, f)


def c12(mut=False):
    """others' corridors: counts, and the limit if what they bring ends as gamma rays"""
    E = [heavy5(r, e) for r, e in zip((8.5e-18, 2.1e-16), ELL)]
    n = [MH / x for x in E]
    cube = LY**3 / AGE
    a = [0.0049 * RDM / 0.264 * cube / x for x in E]
    b = [x / (1e-14 / C**2 * cube) for x in E]
    gam = 4 * PI / C * 7.2e-6 * 1.32 / 0.32 * 0.1 * 1e9 * EV * 1e4                         # J/m^3 over 100 MeV, recalled
    if mut:
        n = [x * 1e3 for x in n]
    return near(n[0], 1.2e40, 0.05) and near(a[0], 0.47, 0.05) and near(b[0], 794, 0.05), \
        "%.1e; %.1e to a halo; %.1f; %.0f a second in a cubic light year by ordinary matter, one in %.0f; %.0f s by the " \
        "sky's light; if as gamma rays over 100 MeV one in %.1f yr; %.0f days" \
        % (*n, *a, *b, b[0] * 1e-14 / gam / YR, b[1] * 1e-14 / gam / 86400)


ALL = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    bad = 0
    if arg in ("", "--selftest"):
        for f in ALL:
            t = time.time()
            ok, txt = f()
            bad += not ok
            print("%-4s %s  %s [%s; %.1f s]" % (f.__name__, "ok  " if ok else "FAIL", f.__doc__.split("\n")[0], txt,
                                                time.time() - t))
        print("selftest: %d of %d" % (len(ALL) - bad, len(ALL)))
    if arg in ("", "--mutants"):
        caught = 0
        for f in ALL:
            ok, _ = f(mut=True)
            caught += not ok
            if ok:
                print("not caught:", f.__name__)
        print("mutants: %d of %d caught" % (caught, len(ALL)))
        bad += len(ALL) - caught
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
