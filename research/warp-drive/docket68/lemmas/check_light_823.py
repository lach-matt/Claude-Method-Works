#!/usr/bin/env python3
"""check_light_823.py: second reader's sums on LIGHT-823.md and LIGHTREC-823.md (item 823).  Own code, own roads.

638's bulk at rest, eight dimensions; l8, l5, lP the least lengths of eight, five and four; a the walls' reach.
  exact      Q1 to Q3, Q7 (its two signs), Q8, Q9, Q10 (that a circling state stirs the twist)
  computed   Q4 Q5 Q11 Q13 Q14 Q15        estimate   Q6 Q12, and wherever a sum is stopped by hand
  READ in the record: l 0.667 nm to 10.607 um; a = 1.53 to 6 l5; heavy field's mass^4 = push/2 (HEAVY-659); no start
  over 10 TeV (BORN-675); hidden heat today 1.0e-15 J/m^3 at most (LIT-823, 4); 6.9 nW/m^2 sr (LIT-823, 5).
  Recalled: 3.2e20 eV; the Galaxy's field 1e-10 T, its gas 1e6 atoms/m^3, hydrogen's pliancy 6.7e-31 m^3.
  Assumed: Einstein's law, thin sheets.  Nothing is summed through a last edge (484).
Usage: --selftest (one line a check), --mutants (one wrong version a check; every one must fail).
"""
import math
import os
import sys
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import ai_zeros, airy, exp1, jv, yv

C, G, HB, EV, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 1.380649e-23
HC, PI = HB * C, math.pi
LP = math.sqrt(HB * G / C ** 3)
ELL, WALL, EUV, GEV = (0.667e-9, 10.607e-6), (1.53, 6.0), (10e-9, 121e-9), 1e9 * EV
T0 = 2.7255 * KB / HC * (3.91 / 106.75) ** (1 / 3)              # today's heat, 1/m, by all known kinds of matter
CASES = [(l, q) for l in ELL for q in WALL]


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def least(l, q):                                                # l5, the walls' reach a, l8
    l5 = (LP ** 2 * l) ** (1 / 3)
    a = q * l5
    return l5, a, (LP ** 2 * 2 * l * a ** 3 / 15) ** (1 / 6)


def q1(m=0):
    """who passes 822: a settled field does; waves only with the same share in every one, so with no end on top"""
    eta = np.diag([-1.] + [1.] * 7)
    rng = np.random.default_rng(2)
    B = np.eye(8)
    for _ in range(3):                                          # any three moves, hidden ways too
        i, y = rng.integers(1, 8), rng.uniform(.3, 1.5)
        L = np.eye(8)
        L[0, 0] = L[i, i] = math.cosh(y)
        L[0, i] = L[i, 0] = math.sinh(y)
        B = L @ B
    settled = -.7 * eta if not m else np.diag([.7] + [.1] * 7)
    same = np.abs(B @ settled @ B.T - settled).max()
    # warm baths summed evenly over all speeds up to rapidity Y: weight of the sum, and what one more e-fold adds
    ms = lambda f, Y: quad(lambda y: math.sinh(y) ** 6 * f(y), 0, Y)[0]
    w = [ms(lambda y: math.cosh(y) ** 2 + math.sinh(y) ** 2 / 7, Y) / ms(lambda y: 1, Y) for Y in (4, 5, 6)]
    # share n(k) alike at every speed must be one number: weight on top up to K goes as K^8
    top = [quad(lambda k: .01 * k ** 7, 0, K)[0] for K in (1, 10)]
    return same < 1e-9 and near(w[2] / w[1], math.e ** 2, .01) and near(top[1] / top[0], 1e8), \
        "settled field alike to %.0e; baths over all speeds weigh %.0f, %.0f, %.0f times one: no end; an even " \
        "share on top grows as K^8" % (same, *w)


def q2(m=0):
    """the totals, by counting waves in a box one by one: 20 half quanta a wave in eight, 2 in four dimensions"""
    N = 900
    one = np.zeros(N + 1)
    for i in range(-30, 31):
        one[i * i] += 1
    r, got = np.array([1.] + [0.] * N), {}
    for d in range(1, 8):
        r = np.convolve(r, one)[:N + 1]                         # number of waves with n.n = N in d ways to run
        got[d] = (r * np.sqrt(np.arange(N + 1))).sum() / 2 / (2 * PI) ** d
    K = math.sqrt(N + .5)
    a, b = 2 * got[3] / (K ** 4 / (8 * PI ** 2)), (20 if not m else 8) * got[7] / (K ** 8 / (96 * PI ** 4))
    return near(a, 1, .01) and near(b, 1, .01), "counted over formula: %.4f in four, %.4f in eight; their colours " \
        "are the slopes, w^3/(2 pi^2) and w^7/(12 pi^4)" % (a, b)


def q3(m=0):
    """beside a sheet the unrest is alike for all who move along it, not for one who moves across"""
    D, z, h = 8, .7, 1e-3
    s = 1 if not m else 0
    img = lambda X, Y: s / (((X - Y)[1:7] ** 2).sum() - (X[0] - Y[0]) ** 2 + (X[7] + Y[7]) ** 2) ** ((D - 2) / 2)
    X = np.array([0.] * 7 + [z])
    e = np.eye(8) * h
    d = np.array([[(img(X + a, X + b) - img(X + a, X - b) - img(X - a, X + b) + img(X - a, X - b)) / (4 * h * h)
                   for b in e] for a in e])
    eta = np.diag([-1.] + [1.] * 7)
    T = d - eta * np.einsum('ab,ab->', eta, d) / 2
    along, across = T[0, 0] + T[1, 1], T[0, 0] + T[7, 7]
    return abs(along) < 1e-3 * abs(T[0, 0] + 1e-9) and abs(across) > .9 * abs(T[0, 0]) and abs(T[0, 0]) > 1, \
        "plain field by a mirror: weight + push along %.1e, across %.2f of the weight" \
        % (along, across / (T[0, 0] or 1))


def q4(m=0):
    """a plain stop: light over a wall's reach by the law itself, not by its first step"""
    out = []
    for q in WALL:
        _, a, g = least(1., q)
        r = 8 * PI * 8 / 7 * PI ** 4 / 96 * (a / g) ** 2        # bend from weight + push, times a^2
        p = 7 if not m else -7                                  # rulers shrink as e^(-y/a), eight dimensions
        s = solve_ivp(lambda y, c: [c[1], p * c[1] + r * c[0]], (0, 1), [1, 0], rtol=1e-9, atol=1e-9)
        out.append((r, math.log(s.y[0, -1])))
    return near(out[0][0], 87, .01) and near(out[0][1], 12.3, .02) and near(out[1][1], 21.4, .02), \
        "first step says e^%.0f, e^%.0f; the law gives e^%.1f, e^%.1f (what light does back to the shape left out)" \
        % (out[0][0], out[1][0], out[0][1], out[1][1])


def q5(m=0):
    """a cloud of grains keeps 822 but has no tick: next grains lie at any beat, and there is no end of them"""
    rng = np.random.default_rng(8)
    out = []
    for Y in (2., 4., 6.):                                      # seen up to rapidity Y each way, 1 + 1 dimensions
        n, beats = 0, []
        for _ in range(300):
            k = rng.poisson(2 * Y * 6)                          # tau^2/2 =: v is even in (0, 6), rapidity in (-Y, Y)
            v, y = rng.uniform(0, 6, k), rng.uniform(-Y, Y, k)
            if m:
                v = np.full(k, 1.)
            t, x = np.sqrt(2 * v) * np.cosh(y), np.sqrt(2 * v) * np.sinh(y)
            u, w = t - x, t + x
            for i in range(k):
                if not ((u < u[i]) & (w < w[i])).any():         # nothing in between
                    n += 1
                    beats.append(math.sqrt(2 * v[i]))
        out.append((n / 300, np.std(beats) / np.mean(beats)))
    grow = [(out[i + 1][0] - out[i][0]) for i in (0, 1)]
    return near(grow[0], grow[1], .15) and grow[0] > 1.5 and out[2][1] > .3, \
        "next grains: %.1f, %.1f, %.1f as faster ones are let in; their beat spreads by %.2f of itself" \
        % (*(o[0] for o in out), out[2][1])


def q6(m=0):
    """the strongest cosmic ray is a bound thing: its parts' waves are longer, and rule out little or nothing"""
    ray = 2 * PI * HC / (3.2e20 * EV)
    st = [2 * least(l, q)[2] for l, q in CASES]
    parts = [ray * n for n in ((6, 6 * 56) if not m else (1, 1))]
    ball = 6.62607015e-34 / (.4 * 30)                           # a football's wave, by the same count
    out = [sum(s > p for s in st) for p in (ray, *parts)]
    return out == [4, 2, 0] and ball < 1e-34, "whole %.1e m, a sixth of a proton %.1e, of iron's nucleons %.1e, " \
        "against %.1e to %.1e: %d, %d, %d of 4 cases out; a football's %.0e m would rule out every grain" \
        % (ray, *parts, min(st), max(st), *out, ball)


def q7(m=0):
    """the sign goes by the stop: on the action itself, alike at every speed, it is the right one, and the size fits"""
    ways = 36 - 2 * 8                                           # the shape's 36 parts less two sets of 8 free choices
    S7 = 2 * PI ** 4 / 6                                        # unit sphere in eight ways, time turned
    f = quad(lambda k: k ** 7 * exp1(k * k), 0, 12)[0] * S7 / (2 * PI) ** 8 / 2     # half ln k^2, soft end at k = 1
    act = -f if not m else f
    con, stop = [], []
    for q in WALL:
        _, a, g = least(1., q)
        con.append(-63 / (8 * PI) * (g / a) ** 2)               # bulk's constant as a weight, h-bar c/l8^8
        stop.append((con[-1] / (ways * act)) ** (1 / 8) / PI if con[-1] / act > 0 else 0)
    four = -quad(lambda k: k ** 3 * exp1(k * k), 0, 12)[0] * 2 * PI ** 2 / (2 * PI) ** 4 / 2
    points = 3 / (8 * (4 * PI) ** 4)                            # pulled-apart points: T = B eta (1 - D/2)
    shift = [1 / (36 * (4 * PI) ** 4) * (s * PI) ** 6 * 16 * PI for s in stop]
    ok = near(act, -1 / (8 * (4 * PI) ** 4), 1e-6) and near(four, -1 / (64 * PI ** 2), 1e-6) and points > 0 \
        and near(stop[0], .984, .01) and near(stop[1], .829, .01)
    return ok, "%d ways at %.2e each: constant -%.2f, -%.2f met at %.2f, %.2f of half a wave a grain; in four " \
        "%.5f as in 652; points pulled apart %+.1e; the bulk's gravity shifts by %.2f, %.2f a plain field" \
        % (ways, act, -con[0], -con[1], *stop, four, points, *shift)


def crowd(terms, d):
    """the part in 1/t of coth(t/2)/(2t) times a sum of c e^(-at) over (1 - e^-t)^d, in fractions"""
    N = d + 3
    ex = lambda a: [F(-a) ** i / math.factorial(i) for i in range(N)]
    mul = lambda a, b: [sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(N)]
    w = [F((-1) ** i, math.factorial(i + 1)) for i in range(N)]                     # (1 - e^-t)/t
    inv = [F(1)]
    for n in range(1, N):
        inv.append(-sum(w[k] * inv[n - k] for k in range(1, n + 1)))
    f = [sum(F(c) * ex(F(a))[i] for c, a in terms) for i in range(N)]
    one = ex(F(1))
    one[0] += 1
    f = mul(f, one)
    for _ in range(d + 1):
        f = mul(f, inv)
    return f[d + 1] / 2


def q8(m=0):
    """the part that needs no stop, by another road: gravity's waves on a sphere told by how they ring down"""
    dim = lambda s, n: (1, n, n * (n + 1) // 2 - 1)[s]
    plain = lambda d: crowd([(1, F(d - 1, 2)), (1, F(d + 1, 2))], d)

    def grav(d):
        inner = [(dim(2, d), d), (dim(2, d), 0), (-dim(1, d), d + 1), (-dim(1, d), -1)]
        edge = [(dim(1, d + 2), d - 1), (dim(1, d + 2), -1), (-1, d), (-1, -2)]
        return crowd(inner, d) - (crowd(edge, d - 2) if not m else 0)
    r = [plain(3), plain(7), grav(3), grav(7)]
    ok = r[:3] == [F(-1, 90), F(-23, 113400), F(-571, 45)] and r[3] == F(-198851, 1728) * F(32, 105)
    sh = [float(-r[3] / F(32, 105)) / PI ** 4 / 8 * 8 * PI / 21 * (least(1., q)[2] / least(1., q)[1] * 3 ** .5) ** 6
          for q in WALL]
    return ok, "%s, %s, %s as in print; gravity in eight %s: the page's own -198851/1728; %.2f to %.3f of the " \
        "constant, above nought" % (*r, *sh)


def q9(m=0):
    """5 + 9 + 6 and 2 + 8 + 10 by turning weights alone; nine twentieths of the unrest has light's spin.  Maxwell's
    form holds for our own gravity's wave as well"""
    # a vector of six ways to swing; turning about our axis: weights 1, -1 and four 0; pairs of them, no trace
    v = [1, -1, 0, 0, 0, 0]
    pair = sorted(abs(v[i] + v[j]) for i in range(6) for j in range(i, 6))
    along = [pair.count(2), pair.count(1), pair.count(0) - 1]
    w = [1, 0, -1] + [0, 0, 0]                                  # hidden motion: three of ours turn as one
    pr = [w[i] + w[j] for i in range(6) for j in range(i, 6)]
    n2, n1 = pr.count(2), pr.count(1) - pr.count(2)
    hid = [5 * n2, 3 * n1, 21 - 5 * n2 - 3 * n1 - 1]
    # one warped depth: Ricci at first order for g(2,a) = Om^-2 e B_a, a = 3 (our own wave) and a = y (the twist)
    k, D = .37, 5
    Om = lambda y: 1 + k * y
    Bs = {3: lambda X: math.cos(.8 * X[1] - 1.1 * X[0]) * math.sin(.9 * X[4] + .2),
          4: lambda X: math.cos(.8 * X[1] - 1.1 * X[0]) * math.exp(.4 * X[4])}
    X0, eps, h, err = np.array([.2, .1, 0, 0, .3]), 1e-3, 2e-3, []
    eta = np.diag([-1.] + [1.] * 4)
    p = 3 if not m else 2
    E = np.eye(5) * h

    def ricci(met, X):
        dif = lambda f, X: np.array([(8 * (f(X + e) - f(X - e)) - f(X + 2 * e) + f(X - 2 * e)) / (12 * h) for e in E])

        def gam(X):
            dg, gi = dif(met, X), np.linalg.inv(met(X))
            return np.einsum('ad,dbc->abc', gi, dg.transpose(1, 0, 2) + dg.transpose(1, 2, 0) - dg) / 2
        g, dG = gam(X), dif(gam, X)
        return np.einsum('aabc->bc', dG) - np.einsum('caab->bc', dG) + np.einsum('aad,dbc->bc', g, g) \
            - np.einsum('acd,dab->bc', g, g)
    for a, B in Bs.items():
        def met(X, s):
            q = eta.copy()
            q[2, a] = q[a, 2] = s * eps * B(X)
            return q / Om(X[4]) ** 2
        R = [ricci(lambda X, s=s: met(X, s), X0)[2, a] for s in (1, -1)]
        left = (R[0] - R[1]) / (2 * eps) + 4 * k * k * B(X0) / Om(X0[4]) ** 2
        run = (lambda x: (B(X0 + x) - 2 * B(X0) + B(X0 - x)) / h ** 2)
        val = -run(E[0]) + run(E[1])
        if a == 3:                                              # twist's own slope along the depth is no strength
            f = lambda y: (B(X0 + [0, 0, 0, 0, y + h]) - B(X0 + [0, 0, 0, 0, y - h])) / (2 * h) * Om(X0[4] + y) ** -p
            val += Om(X0[4]) ** p * (f(h) - f(-h)) / (2 * h)
        err.append(abs(left + val / 2) / abs(left))
    ok = along == [2, 8, 10] and hid == [5, 9, 6] and max(err) < 1e-3
    return ok, "along us %s, hidden %s: light's spin has 9 of 20; Maxwell's form is met by our own wave to " \
        "%.0e, by the twist to %.0e" % (along, hid, *err)


def q10(m=0):
    """held matter that circles in two like hidden ways stirs the twist, with two signs; straight across it doesn't"""
    a0, a1 = -ai_zeros(1)[1][0], -ai_zeros(1)[0][0]             # |x| holds: an even and an odd state
    x = np.linspace(-9, 9, 1201)
    f, g = airy(abs(x) - a0)[0], np.sign(x) * airy(abs(x) - a1)[0]
    dx = x[1] - x[0]
    f, g = f / math.sqrt((f * f).sum() * dx), g / math.sqrt((g * g).sum() * dx)
    df, dg = np.gradient(f, dx), np.gradient(g, dx)
    out = []
    for s in (1, -1):
        ph = 1j * s if not m else s
        psi = np.outer(g, f) + ph * np.outer(f, g)
        jx = (psi.conj() * (np.outer(dg, f) + ph * np.outer(df, g))).imag / 2
        jy = (psi.conj() * (np.outer(g, df) + ph * np.outer(f, dg))).imag / 2
        out.append((jx.sum() * dx * dx, (x[:, None] * jy - x[None, :] * jx).sum() * dx * dx))
    return abs(out[0][0]) < 1e-9 and out[0][1] > .5 and near(out[0][1], -out[1][1], 1e-9), \
        "net run across %.0e; round %+.2f, %+.2f (in h-bar); both weigh alike, %.3f + %.3f, and stand still" \
        % (out[0][0], out[0][1], out[1][1], a0, a1)


def now(l, q, x, T=None):                                       # a grain's wave today, let go at heat T (GeV)
    heavy = (3 * C ** 4 / (8 * PI * G * l * l) / HC) ** .25
    return x * least(l, q)[2] * (T * GEV / HC if T else heavy) / T0


def q11(m=0):
    """the road to ultraviolet from nothing: the sky's heat length times (lP/l)^(1/6); it hangs on the heat chosen"""
    r = [now(l, q, x) * 1e9 for l, q in CASES for x in (2, 2 * PI)]
    form = [x / T0 * (3 / (8 * PI)) ** .25 * (2 * q ** 3 / 15) ** (1 / 6) * (LP / l) ** (1 / 6 if not m else 1 / 3)
            * 1e9 for l, q in CASES for x in (2, 2 * PI)]
    cap = [[now(l, q, x, 1e4) * 1e9 for q, x in ((1.53, 2), (6, 2 * PI))] for l in ELL]
    low, high = now(ELL[0], 1.53, 2, 1.9e3), now(ELL[1], 6, 2 * PI, 1.2e8)      # colliders' floor to T17's top
    band = math.log(121 / 10) / math.log(high / low)
    ok = all(near(u, v, 1e-9) for u, v in zip(r, form)) and near(min(r[:4]), 141, .01) and near(max(r[4:]), 175, .01) \
        and cap[0][1] < 10
    return ok, "%.0f-%.0f, %.0f-%.0f nm; held to 10 TeV (675): %.1f-%.1f, %.0f-%.0f nm; for any heat from 1.9 TeV to " \
        "1.2e8 GeV: %.1e to %.1e m, the band %.2f of that" % (min(r[:4]), max(r[:4]), min(r[4:]), max(r[4:]), *cap[0],
                                                              *cap[1], low, high, band)


def q12(m=0):
    """could it be seen as light: hidden heat's most, turned in the Galaxy's field; gas breaks the step"""
    B, L, lam = 1e-10, 3.09e19, 150e-9
    k = 2 * PI / lam
    whole = 4 * PI * G * (B * L) ** 2 / (4e-7 * PI * C ** 4)
    off = 2 * PI * 6.7e-31 * 1e6 * k if not m else 1e-25        # hydrogen's drag on light's step, 1/m
    gas = whole * min(1, (2 / (off * L)) ** 2)
    glow = [1.0e-15 * C / (4 * PI) * p for p in (whole, gas)]
    return near(whole, 7.9e-19, .02) and gas < 1e-4 * whole and glow[0] < 1e-17 * 6.9e-9, \
        "turned: %.0e, with gas %.0e at most; so %.0e, %.0e of the unexplained glow; to be that glow it takes %.0e " \
        "dark energies, not 7e11" \
        % (whole, gas, glow[0] / 6.9e-9, glow[1] / 6.9e-9, 4 * PI * 6.9e-9 / C / gas / 5.3e-10)


def q13(m=0):
    """which lengths of the bulk's own reach 10 to 121 nm: of all lP^s l^(1-s) only s near nought, so l itself (606)"""
    s = [math.log(l / x) / math.log(l / LP) for l, x in ((ELL[0], EUV[1]), (ELL[1], EUV[0]))]
    own = {'l': 0., 'l5 and l8': 2 / 3, 'lP': 1.} if not m else {'l': .5}
    fit = [n for n, v in own.items() if s[0] <= v <= s[1]]
    x = 2 * PI / 4.861
    marks = [(EUV[0] / u * 1e9, EUV[1] / u * 1e9) for u in (1, x, 2 * PI)]
    return fit == ['l'] and near(s[1], .101, .02), "s from %.2f to %.2f: %s; as long as l: %.0f-%.0f nm; where held " \
        "and free weigh alike: %.1f-%.0f; once round: %.1f-%.0f" % (*s, fit, *marks[0], *marks[1], *marks[2])


def q14(m=0):
    """three of their amounts afresh: 1.29 l; (24/pi)(l5 H)^3; an atom once in 6e31 years"""
    def free(w):                                                # sum over the weights mu of the free waves, l = 1
        def g(u):
            x = math.exp(u)
            return math.sqrt(w * w - x * x) * 2 / PI ** 2 / (jv(1, x) ** 2 + yv(1, x) ** 2)
        return quad(g, -14, math.log(w), limit=400)[0]
    lo, hi = 2., 9.
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if free(mid) < mid else (lo, mid)
    H, l = 1e20, 1e-6                                           # fast growth, 1/m; H l far over 1
    x = H * l
    big = 2 * H * H / PI ** 2 * 8 * PI * LP ** 2 * (1.5 * x if not m else 1)
    rel = big / (24 / PI * (LP ** 2 * l) * H ** 3)
    a, me = 5.29177e-11, 9.10938e-31
    I = quad(lambda r: r ** 4 * 2 * math.exp(-r) * 4 / (81 * math.sqrt(30)) * r * r * math.exp(-r / 3), 0, 80)[0]
    om = 13.605693 * 8 / 9 * .999456 * EV / HB
    ga = 2 * G * om ** 5 / (5 * HB * C ** 5) * (me * a * a * I) ** 2 * 2 / 15
    return near(2 * PI / lo, 1.2926, 1e-3) and near(rel, 1) and near(ga, 5.7e-40, .01), \
        "%.3f l; ratio %.6f; %.2e a second, once in %.0e years; at large l free over held in the band %.0f: their " \
        "3e-86 is the held part only" % (2 * PI / lo, rel, ga, 1 / ga / 3.156e7, free(2 * PI * ELL[1] / EUV[0]) /
                                         (2 * PI * ELL[1] / EUV[0]))


QUOTES = """lemmas/FIELD-PROOF.md|71|The next waves start at the heavy field's mass M
lemmas/FIELD-PROOF.md|260|is not established by anyone
BULKWAY-RECORD-722.md|142|closed, on 676
HORIZON-GLOW-745.md|113|no single wave is too
WAVE-753.md|65|All 36 parts run on the same light cone
SOUND-731.md|78|it can't be raised from here
MOVED-776.md|20|Light never crosses: ours goes out and theirs comes on
WAVE-753.md|187|Nobody has seen a free wave
NEAR-793.md|13|ground motion turns the light round
STILL-817.md|87|4 to 16 kinds, if they pull
PRIMORDIAL-767.md|28|Only the ground motion of the fields can do otherwise
MOTION-723.md|17|arrives, so it has no speed"""


def q15(m=0):
    """twelve quotes of LIGHTREC-823.md at their lines"""
    base = os.environ.get('DOCKET68', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    bad = []
    for q in QUOTES.split('\n'):
        f, n, words = q.split('|')
        n = int(n) + (40 if m else 0)
        with open(os.path.join(base, f), encoding='utf-8') as h:
            near_by = ' '.join(h.read().split('\n')[max(0, n - 2):n + 2])
        if words not in near_by:
            bad.append(q)
    return not bad, "missing: %s" % (bad or "none")


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15]


def main():
    mode, bad = (sys.argv + ['--selftest'])[1], 0
    for f in CHECKS:
        name = f.__name__.upper()
        if mode == '--mutants':
            try:
                ok = f(1)[0]
            except Exception:                                   # a wrong version that breaks down is caught as well
                ok = False
            bad += bool(ok)
            print(name, "NOT CAUGHT" if ok else "caught")
        else:
            ok, msg = f()
            bad += not ok
            print("%-4s %s %s" % (name, "ok  " if ok else "FAIL", msg))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mode == '--mutants' else "pass"))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
