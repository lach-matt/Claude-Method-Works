#!/usr/bin/env python3
"""poles_768.py -- item 768, poles: what gravity and magnetism do together at the exact centre between two
  opposite poles.

Page: POLES-768.md.  Own code; nothing of the record or of another helper is imported.
Units: G = c = 1 in P1 to P6 (law R_ab = 2(F_ac F_b^c - g_ab F^2/4)), lengths in the throat's radius a in P7 to P9.
COMPUTED here: P1 the two poles' shape solves every part of Einstein's and Maxwell's laws (30 digits); P2 the strut and
  its law (1 + Bq)^4 = 1 + 4F, also for poles whose weight and charge are free; P3 the balance is unsteady; P4 clock,
  field, bend and pull at the centre; P5 light on the axis; P6 light into gravity's waves; P7 how wide the free bundle
  is; P8 the skin in the middle of a throat; P9 to P11 the terms that join bend and field; P12 spin; P13 sizes.
READ: the shapes (hep-th/9906160 eqs. 8 to 12; hep-th/0104206 eqs. 14 to 25), the wormhole of P10 (0704.1224 eqs. 33 to
  42), the loop numbers of P9 (0812.4849 eqs. 1.6, 5.5), the bound of P13 (2503.19236 p. 1), the record's sizes.
ASSUMED: Einstein's law in the bulk; round throats in P7 to P11; the skin of the common brief.
CLOSED here and not touched: finding or reading a share, coupling entangled sides, light that keeps a face quiet.
Run: python3 poles_768.py [--selftest]      (--selftest: every check, then one mutant for each; under a minute)
"""
import math
import sys
import time

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad

mp.mp.dps = 30
MUT = None
R4 = range(4)


def bad(name):
    return MUT == name


# ------------------------------------------------------ shapes: g_tt, g_11, g_22, g_ff, A as functions of x1, x2
def dihole(M, a, B):
    """two opposite poles in an outer field B: coordinates r and theta; A is A_phi"""
    def fn(r, th):
        s2, S, D = mp.sin(th)**2, r * r - a * a * mp.cos(th)**2, r * r - 2 * M * r - a * a
        u = (r * r - a * a)**2 + D * a * a * s2
        L = (D + a * a * s2 + 2 * B * M * a * r * s2 + B * B / 4 * s2 * u) / S
        H = L * L * S**4 / (D + (M * M + a * a) * s2)**(3.1 if bad("P1") else 3)
        return -L * L, H / D, H, D * s2 / L**2, (2 * M * r * a + B / 2 * u) * s2 / (L * S)
    return fn


def free_poles(m, kp, km):
    """two opposite charges whose weight and charge are free: coordinates rho and z; A is A_t"""
    q_k = mp.sqrt((kp**2 - m * m) * (m * m - km**2))
    K0 = (8 * kp**2 * km**2 * (kp**2 - km**2))**2

    def fn(ro, z):
        Rp, Rm, rp, rm = [mp.sqrt(ro**2 + (z + s * (kp + e * km))**2) for s, e in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
        A = (-(Rp - Rm) * (rp - rm) * ((kp**2 + km**2) * (m**4 + kp**2 * km**2) - 4 * m**2 * kp**2 * km**2)
             - 2 * (kp**2 - km**2) * (Rp * Rm + rp * rm) * (m**4 - (kp * km)**2)
             + (kp**2 - km**2) * (Rp + Rm) * (rp + rm) * (m**4 + (kp * km)**2))
        b = 4 * m * (kp**2 - km**2) * kp * km * ((Rp + Rm + rp + rm) * kp * km - (Rp + Rm - rp - rm) * m * m)
        C = 4 * q_k * kp * km * ((Rp - Rm + rp - rm) * (kp**2 - m * m) * km - (Rp - Rm - rp + rm) * (km**2 - m * m) * kp)
        n = A * A - b * b + C * C
        f, e2g = n / (A + b)**2, n / (K0 * Rp * Rm * rp * rm)
        return -f, e2g / f, e2g / f, ro**2 / f, -C / (A + b)
    return fn


def bend(fn, x, y, kind):
    """Riemann (own axes), misses of Einstein's and Maxwell's laws, field; diagonal metric of two coordinates"""
    g = fn(x, y)
    f = [lambda X, Y, k=k: fn(X, Y)[k] for k in range(5)]
    D = lambda k, i, j: mp.diff(f[k], (x, y), (i, j))
    dg = [[0, D(k, 1, 0), D(k, 0, 1), 0] for k in R4]
    dd = [[[0] * 4 for _ in R4] for _ in R4]
    for k in R4:
        dd[k][1][1], dd[k][2][2] = D(k, 2, 0), D(k, 0, 2)
        dd[k][1][2] = dd[k][2][1] = D(k, 1, 1)

    def low(a, b, c):
        return ((dg[a][c] if a == b else 0) + (dg[a][b] if a == c else 0) - (dg[b][a] if b == c else 0)) / 2

    def dlow(e, a, b, c):
        return ((dd[a][c][e] if a == b else 0) + (dd[a][b][e] if a == c else 0) - (dd[b][a][e] if b == c else 0)) / 2

    def riem(a, b, c, d):                                       # R_abcd, plus on spheres
        v = dlow(c, a, b, d) - dlow(d, a, b, c)
        return v + sum((low(e, a, d) * low(e, b, c) - low(e, a, c) * low(e, b, d)) / g[e] for e in R4)
    n = [mp.sqrt(abs(v)) for v in g]
    K = {(a, b, c, d): riem(a, b, c, d) / (n[a] * n[b] * n[c] * n[d])
         for a in R4 for b in R4 for c in R4 for d in R4 if a != b and c != d}
    eta = [-1, 1, 1, 1]
    ric = [[sum(eta[e] * K.get((e, b, e, d), 0) for e in R4) for d in R4] for b in R4]
    c = 3 if kind == "phi" else 0
    F = [[mp.mpf(0)] * 4 for _ in R4]
    for i in (1, 2):
        v = D(4, i == 1, i == 2) / (n[i] * n[c])
        F[i][c], F[c][i] = v, -v
    F2 = sum(F[a][b]**2 * eta[a] * eta[b] for a in R4 for b in R4)
    miss = max(abs(ric[a][b] - 2 * (sum(F[a][e] * F[b][e] * eta[e] for e in R4) - (eta[a] * F2 / 4 if a == b else 0)))
               for a in R4 for b in R4)

    def cur(i, X, Y):                                           # sqrt(-g) g^ii g^cc: Maxwell in divergence form
        G = fn(X, Y)
        return mp.sqrt(-G[0] * G[1] * G[2] * G[3]) / (G[i] * G[c])
    w1 = mp.diff(lambda X: cur(1, X, y), x) * D(4, 1, 0) + cur(1, x, y) * D(4, 2, 0)
    w2 = mp.diff(lambda Y: cur(2, x, Y), y) * D(4, 0, 1) + cur(2, x, y) * D(4, 0, 2)
    return K, ric, F, miss, abs(w1 + w2) / (abs(w1) + mp.mpf(10)**-20)


def P1():
    """every part of both laws, at 5 places of three shapes with an outer field and 2 of the shape with free charge"""
    w = [0, 0]
    for M, a, B, r, th in ((1, .7, 0, 3.1, .9), (1, 1.3, .05, 3.9, 1.2), (.6, 2, -.1, 4.2, .4), (1, .7, .3, 2.9, 2.2),
                           (1, 3, .049, 4.4, 1.5)):
        _, _, _, e, m = bend(dihole(*map(mp.mpf, (M, a, B))), mp.mpf(r), mp.mpf(th), "phi")
        w = [max(w[0], e), max(w[1], m)]
    for m, kp, km, ro, z in ((1, 2.5, .6, .8, .7), (.8, 1.6, .5, 1.1, 2.3)):
        _, _, _, e, x = bend(free_poles(*map(mp.mpf, (m, kp, km))), mp.mpf(ro), mp.mpf(z), "t")
        w = [max(w[0], e), max(w[1], x)]
    return max(w) < 1e-18, "worst miss of Einstein's law %.0e, of Maxwell's %.0e (7 places, 6 shapes)" % (
        float(w[0]), float(w[1]))


def angle(fn, kind, M=None, a=None, kp=None):
    """turn round the middle axis over 2 pi, read off the metric next to it"""
    if kind == "phi":
        rp, e = M + mp.sqrt(M * M + a * a), mp.mpf(10)**-12
        g = fn(rp + e, mp.mpf(1.1))                             # ring's size over its reach; reach = 2 e root(g_11)
        return mp.sqrt(g[3] / g[1]) / (2 * e)
    ro = mp.mpf(10)**-8
    g = fn(ro, kp / 3)
    return mp.sqrt(g[3] / g[1]) / ro


def P2():
    """the strut: 1 + 4F = turn over 2 pi; F = 0 where (1 + Bq)^4 = 1 + 4 F(0), q the charge without outer field"""
    w, rows = 0, []
    for M, a in ((1, 10), (1, 3), (1, 1), (1, .3)):
        M, a = mp.mpf(M), mp.mpf(a)
        c, rp = mp.sqrt(M * M + a * a), M + mp.sqrt(M * M + a * a)
        q = M * rp / a
        K0 = (1 + M * M / a**2)**2
        w = max(w, abs(angle(dihole(M, a, 0), "phi", M, a) / K0 - 1))
        for B in (mp.mpf(".02"), mp.mpf(".11")):
            w = max(w, abs(angle(dihole(M, a, B), "phi", M, a) * (1 + B * q)**(3 if bad("P2") else 4) / K0 - 1))
        Bs = (c - a) / (M * rp)                                 # the field that takes the strut away
        w = max(w, abs(angle(dihole(M, a, Bs), "phi", M, a) - 1), abs((1 + Bs * q)**4 / K0 - 1))
        rows.append("a = %g: F = %.3g, Bq = %.3g" % (a, (K0 - 1) / 4, Bs * M * rp / c))
    for m, kp, km in ((1, 2.5, .6), (.8, 1.6, .5), (1, 40, .3)):
        m, kp, km = map(mp.mpf, (m, kp, km))
        F = (m * m * (kp**2 - m * m) + kp**2 * (m * m - km**2)) / (4 * (kp**2 - m * m)**2)
        K = kp**2 * (kp**2 - km**2) / (kp**2 - m * m)**2
        w = max(w, abs(angle(free_poles(m, kp, km), "t", kp=kp) / K - 1), abs(1 + 4 * F - K))
    Q2 = (kp + m) * (m * m - km**2) / (kp - m)                  # the last: far apart, F = (weight^2 + charge^2)/d^2
    return w < 1e-6 and abs(F * (2 * kp)**2 / (m * m + Q2) - 1) < .06, "strut's law off by %.0e; %s" % (
        w, "; ".join(rows))


def P3():
    """hold the true charge q and the field B, move the poles: the strut that is needed falls with distance: unsteady"""
    ok, out = True, []
    for be in (.02, .1, .4, .8):                                # be = B q
        s2 = (1 + be if bad("P3") else 1 - be)**2               # mutant: the outer field turned round
        turn = lambda d: (s2 * (1 + be / (d * (1 - be)))**2 / (1 + 2 * be / (d * (1 - be))))**2     # d = B a
        x = ((1 - s2) + math.sqrt(abs(1 - s2))) / s2
        d0 = be / ((1 - be) * x)
        ds = np.geomspace(d0 / 50, d0 * 50, 400)
        k = np.array([turn(d) for d in ds])
        M, a = 1.0, None                                        # the same through the metric's own numbers
        a = math.sqrt(1 / (1 / (1 - be)**2 - 1)) * M            # 1 - be = a/c
        c = math.hypot(M, a)
        B = (c - a) / (M * (M + c))
        ok &= abs(turn(d0) - 1) < 1e-9 and abs(B * a - d0) < 1e-9
        ok &= bool((np.diff(k) < 0).all())
        out.append("%.2f at Bq = %g" % (d0, be))
    return ok, "one balance for each Bq from 0 to 1 (B a = %s); the pull inward falls with distance: it runs away" % (
        ", ".join(out))


def centre(M, a, B):
    M, a, B = map(mp.mpf, (M, a, B))
    c = mp.sqrt(M * M + a * a)
    rp = M + c
    w = a + B * M * rp
    clock, tide = w * w / rp**2, -4 * M * c**6 / (w**4 * rp**5)
    K, ric, F, _, _ = bend(dihole(M, a, B), rp + mp.mpf(10)**-9, mp.pi / 2, "phi")
    return clock, tide, K, ric, F, rp, w


def P4():
    """at the exact centre: pull nought, clock w^2/r+^2, tide along the axis -4 M c^6/(w^4 r+^5), field^2 = R_tt"""
    out, w = [], 0
    for M, a, bal in ((1, 10, 1), (1, 3, 1), (1, 1, 1), (1, 3, 0)):
        B = (mp.sqrt(mp.mpf(M)**2 + a * a) - a) / (M * (M + mp.sqrt(mp.mpf(M)**2 + a * a))) if bal else mp.mpf(0)
        clock, tide, K, ric, F, rp, _ = centre(M, a, B)
        fn = dihole(mp.mpf(M), mp.mpf(a), B)
        g = fn(rp + mp.mpf(10)**-12, mp.pi / 2)
        pull = mp.diff(lambda t: mp.log(-fn(rp + mp.mpf(10)**-9, t)[0]) / 2, mp.pi / 2) / mp.sqrt(g[2])
        off = mp.diff(lambda t: mp.log(-fn(rp + mp.mpf(10)**-9, t)[0]) / 2, mp.mpf(1.2)) / mp.sqrt(g[2])
        ez, ex, b2 = K[0, 2, 0, 2], K[0, 1, 0, 1], F[1][3]**2
        w = max(w, abs(mp.sqrt(-g[0]) / clock - 1), abs(ez / tide - (1.01 if bad("P4") else 1)), abs(pull), abs(F[2][3]),
                abs(ric[0][0] / b2 - 1), abs((ez + 2 * ex) / b2 - 1))
        out.append((a, bal, float(clock), float(abs(F[1][3])), float(ez), float(ex), float(abs(off))))
    ok = w < 1e-6 and all(o[4] < 0 < o[5] and o[6] > 1e-4 for o in out)
    return ok, "pull < 1e-20; (a, balanced?): clock, field, tide along, across: " + "; ".join(
        "(%g, %d) %.3f, %.3g, %.2g, %.2g" % o[:6] for o in out)


def P5():
    """light along the axis: R_kk and R_kakb fall as the distance off it squared; across it they do not"""
    M, a = mp.mpf(1), mp.mpf(3)
    c = mp.sqrt(M * M + a * a)
    fn = dihole(M, a, (c - a) / (M * (M + c)))
    got = []
    for e in (mp.mpf(10)**-4, mp.mpf(10)**-6):
        K, ric, F, _, _ = bend(fn, M + c + e, mp.mpf(1.0), "phi")
        k = [1, 0, 1, 0] if not bad("P5") else [1, 1, 0, 0]     # time and along the axis
        kk = sum(ric[i][j] * k[i] * k[j] for i in R4 for j in R4)
        sh = [sum(K.get((i, s, j, s), 0) * k[i] * k[j] for i in R4 for j in R4) for s in (1, 3)]
        got.append([abs(kk)] + [abs(v) for v in sh] + [2 * abs(F[1][3])**2])
    fall = [float(got[0][i] / got[1][i]) for i in range(3)]
    mid = bend(fn, mp.mpf(9), mp.pi / 2, "phi")                 # in the middle plane, far out: still nothing along
    far = sum(mid[1][i][j] for i in (0, 2) for j in (0, 2))
    K, ric, F, _, _ = bend(fn, M + c + mp.mpf(10)**-9, mp.pi / 2, "phi")
    acr = [K[0, s, 0, s] + K[1, s, 1, s] for s in (2, 3)]       # light across, swing along the axis or round it
    ok = all(abs(f / 100 - 1) < .01 for f in fall) and abs(far) < 1e-18 and got[1][0] < 1e-6 * got[1][3]
    ok &= abs(sum(acr) / (2 * F[1][3]**2) - 1) < 1e-6 and abs(acr[0] - acr[1]) > 1e-3 * abs(acr[1])
    return ok, "100 times nearer in square: %s times less; middle plane %.0e; across: bend %.3g and %.3g by swing" % (
        ", ".join("%.1f" % f for f in fall), abs(far), *acr)


def P6():
    """light in a field turns into gravity's waves only by the field's part across the ray; the bend terms the same"""
    t, z, h1, h2, b1, b2 = sp.symbols("t z h1 h2 b1 b2")
    X = [t, sp.Symbol("x"), sp.Symbol("y"), z]
    P, f = sp.Function("p")(t - z), sp.Function("f")(t - z)
    eta = sp.diag(-1, 1, 1, 1)
    h = sp.zeros(4)
    h[1, 1], h[2, 2], h[1, 2], h[2, 1] = h1 * P, -h1 * P, h2 * P, h2 * P
    d = sp.diff
    Ri = lambda a, b, c, e: (d(h[a, e], X[b], X[c]) + d(h[b, c], X[a], X[e])
                             - d(h[a, c], X[b], X[e]) - d(h[b, e], X[a], X[c])) / 2
    A = [0, b1 * f, b2 * f, 0]
    w = sp.Matrix(4, 4, lambda i, j: d(A[j], X[i]) - d(A[i], X[j]))
    up = lambda m: eta * m * eta
    res = {}
    for name, (i, j) in (("along", (1, 2)), ("across", (2, 3))):
        if bad("P6"):
            i, j = 2, 3
        F0 = sp.zeros(4)
        F0[i, j], F0[j, i] = 1, -1
        T = F0 * eta * w.T + w * eta * F0.T - eta * sum(up(F0)[a, b] * w[a, b] for a in R4 for b in R4) / 2
        tt = [sp.simplify(T[1, 1] - T[2, 2]), sp.simplify(T[1, 2])]
        U, V = up(F0), up(w)
        rff = sp.simplify(sum(Ri(a, b, c, e) * U[a, b] * V[c, e] for a in R4 for b in R4 for c in R4 for e in R4))
        ricc = [[sum(eta[a, a] * Ri(a, b, a, e) for a in R4) for e in R4] for b in R4]
        flat = all(sp.simplify(v) == 0 for r in ricc for v in r)
        res[name] = (tt, rff, flat)
    ok = res["along"][0] == [0, 0] and res["along"][1] == 0 and res["across"][0] != [0, 0] and res["along"][2]
    return ok, "along the lines: %s and bend term %s; across: %s, bend term %s" % (*res["along"][:2], *res["across"][:2])


def P7():
    """five dimensions, f = 1 - M/r^2 + c/r^4: the lines on a ray of throw b give 6 c b^2/r^8; beside the skin's own"""
    r, M, c, b = sp.symbols("r M c b", positive=True)
    f = 1 - M / r**2 + c / r**4
    d = sp.diff
    Rtt = -(d(f, r, 2) / 2 + 3 * d(f, r) / (2 * r))             # mixed parts; the along part is the same
    Rth = 2 * (1 - f) / r**2 - d(f, r) / r
    law = sp.simplify((Rth - Rtt) * b**2 / r**2 - (6 if not bad("P7") else 5) * c * b**2 / r**8)

    def share(x, Q, q):                                         # a = 1; sides alike; need = jump of light's spreading
        m = 1 + Q - q * q
        F = lambda s: 1 - m / s**2 + Q / s**4
        got = 2 * quad(lambda s: 6 * Q * x * x / s**8 / math.sqrt(1 - F(s) * x * x / s**2), 1, np.inf)[0]
        return got / (6 * math.sqrt(1 - q * q * x * x))
    small = share(.02, 1, .5) / (2 / 7 * .02**2)
    one = math.sqrt(.01 * 7 / 2)
    plane, lowest = math.sqrt(2) / 1.035, math.sqrt(3) / 1.035  # lowest turn: our plane; three-sphere
    return law == 0 and abs(small - 1) < 1e-3 and abs(share(one, 1, .1) / .01 - 1) < .05, \
        "law exact; lines over skin on a ray (2/7) Q (b/a)^2; 1 in 100 at b = %.2f a; the README's own light has \
b = %.2f to %.2f a: %.2f to %.2f (gate 0.1); 1 in 100 from %.1f to %.1f units of colour" % (
            one, plane, lowest, share(plane, 1, .1), share(lowest, 1, .1), math.sqrt(2) / one, math.sqrt(3) / one)


def P8():
    """the skin in the middle: its two laws, the free thing beside it, the push on it as a whole, the README's passage"""
    rng, w = np.random.default_rng(5), 0
    for _ in range(40):
        q1, q2 = rng.uniform(.2, 1.4, 2)
        Q, g1, g2 = rng.uniform(.3, 1.7), *rng.uniform(-.2, .2, 2)          # g: a filling's own weight, f gains g r^2
        m = [1 + Q + g - q * q for q, g in ((q1, g1), (q2, g2))]
        f = [lambda s, m=mm, g=g: 1 - m / s**2 + Q / s**4 + g * s * s for mm, g in zip(m, (g1, g2))]
        t = -sum((1 - Q + 2 * g) / q for q, g in ((q1, g1), (q2, g2))) / (2 if not bad("P8") else 1)
        L = q1 + q2 + t
        rest = lambda s: sum(math.sqrt(F(s)) for F in f) - L / s + t * s
        w = max(w, abs(rest(1)), abs((rest(1 + 1e-5) - rest(1 - 1e-5)) / 2e-5))
    q1, q2, d = .9, .4, 1e-4                                                # Q = 1, t = 0
    fs = [lambda s, q=q: 1 - (2 - q * q) / s**2 + s**-4 for q in (q1, q2)]
    acc = [(math.sqrt(F(1 + d)) - math.sqrt(F(1 - d))) / (2 * d) for F in fs]            # outward, each side
    free = (acc[0] - acc[1]) / 2                                            # which way a loose thing goes: + to side 2
    net = 3 * (acc[0] - acc[1]) / 2 - 3 * (q2 - q1) / 2   # own Einstein term (3; -1, -1, -1) on mean bend
    G = lambda s, v2: sum(math.sqrt(F(s) + v2) for F in fs) - (q1 + q2) * (1 + v2) / s
    h = 1e-3
    rate = (G(1 + h, 0) - 2 * G(1, 0) + G(1 - h, 0)) / h**2 / (2 * (G(1, h * h) - G(1, 0)) / h**2)
    s0 = math.sqrt(2) + 1                                                   # weights 0 and E, a = 1, Q = 1
    over = [(x, math.sqrt(2 - x), s0 - math.sqrt(2 - x)) for x in (0, .25, .5, .75, 1)]
    pulls = [(b - a) / 2 for _, a, b in over]
    even = 2 - (s0 / 2)**2
    ok = w < 1e-6 and abs(free - (q2 - q1) / 2) < 1e-6 and abs(net) < 1e-6
    ok &= abs(rate * (1 - 2 * q1 * q2) / 4 - 1) < 1e-3
    ok &= abs(over[-1][2] - math.sqrt(2)) < 1e-12 and abs(pulls[0] + pulls[-1]) < 1e-12
    return ok, "both laws %.0e; loose thing (q2 - q1)/2a; skin as a whole %.0e; rate^2 = 4/(1 - 2 q1 q2); README over, \
from (0, E): pull %s c^2/a, nought at %.3f E" % (w, abs(net), ", ".join("%+.3f" % p for p in pulls), even)


# ---------------------------------------------------------------- the terms that join bend and field
l_, X_, k_, R0, Y0 = sp.symbols("l X kappa a y", positive=True)
a1, a2, a3 = sp.symbols("a1 a2 a3", real=True)
A_, B_, r_ = [sp.Function(n)(l_) for n in "ABr"]


def parts(n):
    """R/2k - F^2/4 + a1 R F^2 + a2 Ric F F + a3 Riem F F; ds^2 = -A^2 + B^2 dl^2 + r^2 dS_n, field P/r^n on it"""
    d = lambda f: sp.diff(f, l_)
    Ktl, Kts = -d(d(A_) / B_) / (A_ * B_), -d(A_) * d(r_) / (A_ * r_ * B_**2)
    Kls, Ks = -d(d(r_) / B_) / (r_ * B_), (1 - d(r_)**2 / B_**2) / r_**2
    R, x = 2 * (Ktl + n * Kts + n * Kls + sp.Rational(n * (n - 1), 2) * Ks), X_ / r_**(2 * n)
    if bad("P9"):
        R = R + Kls
    L = A_ * B_ * r_**n * (R / (2 * k_) - x / 2 + 2 * a1 * R * x
                              + 2 * a2 * (Kts + Kls + (n - 1) * Ks) * x + 4 * a3 * Ks * x)
    EA = sp.diff(L, A_) - d(sp.diff(L, d(A_))) + sp.diff(sp.diff(L, sp.diff(A_, l_, 2)), l_, 2)
    EB = sp.diff(L, B_) - d(sp.diff(L, d(B_)))
    Er = sp.diff(L, r_) - d(sp.diff(L, d(r_))) + sp.diff(sp.diff(L, sp.diff(r_, l_, 2)), l_, 2)
    return EA, EB, Er


def P9():
    """on the ray along the lines: only r'' times (1 - 4 k a1 P^2/r^2n), and r'^2; what a throat asks of a1, a2, a3"""
    d, note, ok = lambda f: sp.diff(f, l_), [], True
    for n in (2, 3):
        EA, EB, _ = [e.subs(B_, 1).doit() for e in parts(n)]
        kk = sp.expand(sp.simplify((EA * A_ - EB) / (A_ * r_**n)))
        r2, r11 = kk.coeff(d(d(r_))), kk.coeff(d(r_), 2)
        ok &= sp.simplify(r2 + n / (k_ * r_) * (1 - 4 * k_ * a1 * X_ / r_**(2 * n))) == 0
        ok &= sp.simplify(kk - r2 * (d(d(r_)) - d(A_) * d(r_) / A_) - r11 * d(r_)**2) == 0
        con = sp.simplify(EB / (A_ * r_**n)).subs(d(r_), 0).subs(r_, R0)
        x0 = R0**(2 * n) / (4 * k_ * a1)
        s1 = sp.expand(sp.simplify(con.subs(X_, x0) * R0**2)).subs(R0, sp.sqrt(Y0))
        # near the throat r = a + r2 l^2/2: (1 - ..) = 2n (r - a)/a; order l^2 of the ray's law
        s2 = sp.simplify(-n / k_ * n / R0**2 + r11.subs(r_, R0).subs(X_, x0))
        smooth = sp.solve(s2, a3)[0]
        note.append((sp.factor(r11 * r_**(2 * n + 2) / X_), smooth, sp.factor(sp.solve(s1, Y0)[0])))
    ok &= sp.simplify(note[0][1] + 12 * a1 + 2 * a2) == 0
    size4 = sp.simplify(note[0][2].subs(a2, (-12 * a1 - a3) / 2))
    ok &= sp.simplify(size4 - (6 * a3 - 8 * a1)) == 0
    r, D = r_, sp.Symbol("D")                                   # electric lines through the three-sphere, first order
    Ktl, Kts = -d(d(A_) / B_) / (A_ * B_), -d(A_) * d(r) / (A_ * r * B_**2)
    Kls, Ks = -d(d(r) / B_) / (r * B_), (1 - d(r)**2 / B_**2) / r**2
    R = 2 * (Ktl + 3 * Kts + 3 * Kls + 3 * Ks)
    L = A_ * B_ * r**3 * R / (2 * k_) - A_ * B_ * D**2 / (2 * r**3) * (
        1 + 4 * a1 * R + 2 * a2 * (2 * Ktl + 3 * Kts + 3 * Kls) + 8 * a3 * Ktl)
    EA = sp.diff(L, A_) - d(sp.diff(L, d(A_))) + sp.diff(sp.diff(L, sp.diff(A_, l_, 2)), l_, 2)
    kk = sp.expand(sp.simplify(((EA * A_ - sp.diff(L, B_) + d(sp.diff(L, d(B_)))).subs(B_, 1).doit()) / (A_ * r**3)))
    ok &= sp.simplify(kk.coeff(d(d(r))) + 3 / (k_ * r) * (1 + 2 * k_ * D**2 * (2 * a1 + a2 + 2 * a3) / r**6)) == 0
    e = {a1: 5, a2: -26, a3: 2}                                 # the electron's loop, times alpha/(720 pi m^2)
    lead, need = (10 * a1 + 2 * a2 + a3).subs(e), (12 * a1 + 2 * a2 + a3).subs(e)
    worst = max(12 * nf - 6 * ns - (100 * nf + 10 * ns) / 3 for nf in range(9) for ns in range(9) if nf + ns)
    return ok and lead == 0 and need == 10 and worst < 0, "4D: r'^2 part %s, smooth throat a3 = %s, then a^2 = %s; 5D: \
a3 = %s, a^2 = %s; the electron's loop: %d along the lines, %d where a throat needs 0; \
loops of spin 0 and 1/2: a^2 <= %g" % (
        note[0][0], note[0][1], size4, note[1][1], note[1][2], lead, need, worst)


def P10():
    """the wormhole in print solves all three laws of P9 (4D), by my own equations"""
    a, k = mp.mpf(1), mp.mpf("2.2")                             # k: their charge number; a^2 > k/4 is open
    q1 = a**4 / k
    q2 = -10 * q1 / 3 - a * a / 6
    q3 = -12 * q1 - 4 * q2
    val = {k_: 1, X_: k, a1: q1 / 4 * (1.01 if bad("P10") else 1), a2: q2 / 2, a3: q3 / 4}
    J = lambda s: mp.quad(lambda x: x * x / (x * x + a * a)**1.5 / mp.sqrt(x * x + 2 * a * a)
                          * (x * x + 2 * a * a - k / 2), [0, s])
    N = lambda s: (s * s + a * a)**1.5 / (s**3 * mp.sqrt(s * s + 2 * a * a)) * J(s)
    sg = lambda s: mp.sqrt((s * s + a * a) / (s * s + 2 * a * a))
    fs = [lambda s: sg(s) * mp.sqrt(N(s)), lambda s: 1 / mp.sqrt(N(s)), lambda s: mp.sqrt(s * s + a * a)]
    sy = [[sp.Symbol("%s%d" % (n, i)) for i in range(5)] for n in "ABr"]
    worst = 0
    exprs = []
    for e in parts(2):
        e = e.doit()
        for F, s in zip((A_, B_, r_), sy):
            for i in (4, 3, 2, 1):
                e = e.subs(sp.diff(F, l_, i), s[i])
            e = e.subs(F, s[0])
        exprs.append(sp.lambdify([v for s in sy for v in s], e.subs(val), "mpmath"))
    for s in (mp.mpf(".5"), mp.mpf("1.4")):
        v = [mp.diff(F, s, i) for F in fs for i in range(5)]
        v2 = [x * (1 if i % 5 else mp.mpf("1.01")) for i, x in enumerate(v)]
        for e in exprs:
            worst = max(worst, abs(e(*v)) / (abs(e(*v2)) + mp.mpf(10)**-9))
    gate = sg(0) * mp.sqrt((a * a - k / 4) / (3 * a * a))
    return worst < 1e-8, "all three laws to %.0e at two places; a = 1, 4 k a1 P^2/a^4 = 1; clock at its middle %.2f" % (
        worst, gate)


def P11():
    """at the centre between two poles: the Riemann term prices lines by their lean to the axis; light across splits"""
    _, _, K, _, F, *_ = centre(1, 3, (mp.sqrt(10) - 3) / (1 + mp.sqrt(10)))
    ez, ex, b2 = K[0, 2, 0, 2], K[0, 1, 0, 1], F[1][3]**2
    # a small extra field lying along n: energy -a3 R_abcd f^ab f^cd = -4 a3 K(plane across n) f^2
    along, over = -4 * K[1, 3, 1, 3], -4 * K[2, 3, 2, 3]
    kxy = K[1, 3, 1, 3]
    ok = abs(kxy + ez - (1 if bad("P11") else 2) * b2) < 1e-6 * b2       # empty space gives -ez; the rest: the field
    split = (K[0, 2, 0, 2] + K[1, 2, 1, 2]) - (K[0, 3, 0, 3] + K[1, 3, 1, 3])
    far = centre(1, 2000, 0)
    e1 = far[2][0, 2, 0, 2]
    ok &= abs(far[2][1, 3, 1, 3] / -e1 - 1) < 3e-3 and abs(e1 * mp.mpf(2000)**3 / -4 - 1) < 3e-3
    return ok, "energy of extra lines per a3 f^2: along %.3g, across %.3g (a = 3, balanced); far apart +4 E and -2 E, \
E = -4M/a^3; light across the axis, two swings apart by 8 a3 x %.3g" % (along, over, split)


def P12():
    """spin: Kerr's own turn makes a magnet of a charge (g = 2), and draws charge 2BJ in an outer field"""
    M, s = mp.mpf(1), mp.mpf(".6")

    def g(r, th):
        S, sn = r * r + s * s * mp.cos(th)**2, mp.sin(th)**2
        return (-(1 - 2 * M * r / S), -2 * M * s * r * sn / S, (r * r + s * s + 2 * M * s * s * r * sn / S) * sn,
                S / (r * r - 2 * M * r + s * s), S)

    def charge(which, r):                                       # flux of F^tr for A = Killing's own field, lowered
        def dens(th):
            tt, tf, ff, rr, S = g(r, th)
            i, j = (0, 1) if which == "t" else (1, 2)
            dt, df = [mp.diff(lambda x: g(x, th)[c], r) for c in (i, j)]
            det = tt * ff - tf * tf
            return S * mp.sin(th) * (ff * dt - tf * df) / (det * rr)    # sqrt(-g) g^rr (g^tt F_rt + g^tf F_rf)
        return mp.quad(dens, [0, mp.pi / 2, mp.pi]) / 2
    qt = [charge("t", r) for r in (3, 20)]
    qf = [charge("f", r) for r in (3, 20)]
    J = M * s
    r = mp.mpf(10)**7
    lever = abs(g(r, mp.pi / 2)[1] * r) / abs((g(r, mp.pi / 2)[0] + 1) * r)      # A_f r / (A_t r) = moment over charge
    gy = 2 * M * lever / J * (1 if not bad("P12") else 1.5)
    wald = abs(qf[0]) / 2 / J                                                    # field (B/2) x turn: charge over B J
    ok = abs(qt[0] / qt[1] - 1) < 1e-9 and abs(qf[0] / qf[1] - 1) < 1e-9 and abs(gy - 2) < 1e-6 and abs(wald - 2) < 1e-9
    return ok, "moment/charge = J/M: g = %.6f; a spinning hole in a field B: charge %.6f B J" % (gy, wald)


def P13():
    """sizes at our two mouths"""
    out, ok = [], True
    for n, rh, ell in (("small", 8.5e-18, .667e-9), ("large", 2.1e-16, 10.607e-6)):
        l5 = rh / 1.52e9
        lines = (15800 / 2.3e13)**(1 if bad("P13") else 2)      # the pull goes as the square of the count
        fill = 2 * (rh / ell)**2
        need = 1 / 24
        comp = 3.8616e-13 / rh
        out.append("%s: 15,800 lines carry %.1e of Q = 1; filling %.0e; term at l5: %.0e, needed 1/24, short %.0e; \
loop's length %.0e a; largest allowed %.0e a" % (n, lines, fill, 24 * (l5 / rh)**2, need / (l5 / rh)**2, comp,
                                          math.sqrt(26) * 1e6 / rh))
        ok &= abs(lines / 4.7e-19 - 1) < .02 and need / (l5 / rh)**2 > 1e16
    hc = 1.97327e-16
    a3e = 2 / 137.036 / (720 * math.pi) * 3.8616e-13**2         # the electron's own Riemann term, square metres
    out.append("electron's preference for the axis beside the Earth %.0e" % (8 * a3e * 4.435e-3 / 6.371e6**3))
    out.append("a skin made by the lines alone: gates 1e-9 ask for a length %.1e a = %.1e l5; l5 gives gates %.0e" % (
        2e-9**(1 / 3), 2e-9**(1 / 3) * 1.52e9, 1.52e9**-3 / 2))
    out.append("README's colour %.2g and %.2g GeV" % (1.035 * hc / 8.5e-18, 1.035 * hc / 2.1e-16))
    return ok, "; ".join(out)


CHECKS = [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13]


def main():
    global MUT
    good, t0 = True, time.time()
    for c in CHECKS:
        MUT = None
        ok, note = c()
        good &= bool(ok)
        print("%-4s %s  %s" % (c.__name__, "holds" if ok else "FAILS", note))
    if "--selftest" in sys.argv:
        caught = 0
        for c in CHECKS:
            MUT = c.__name__
            try:
                ok = c()[0]
            except Exception as e:                              # a crash is not a catch
                print("mutant %s crashed: %s" % (c.__name__, e))
                ok = True
            caught += not ok
        MUT = None
        print("%d mutants, %d caught" % (len(CHECKS), caught))
        good &= caught == len(CHECKS)
    print("%s, %.0f s" % ("all hold" if good else "NOT ALL HOLD", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
