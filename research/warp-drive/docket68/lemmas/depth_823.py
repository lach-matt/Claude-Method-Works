#!/usr/bin/env python3
"""depth_823.py -- item 823: what holds a universe's plane at its depth in the bulk.  Page: DEPTH-823.md.
Own code; nothing of the record's scripts is imported.
  exact:    D1 (one plane alone: only size^4), D3 (fit, how it moves), D4 (which pulls make a hollow), D5 (warm face),
            D10 to D12 (the value law, the misfit it bears, with gravity's weight), D15 (a ladder), D16 (the whole)
  computed: D2, D6 to D9 (the vacuum's unrest: gravity, light, the leaks' copies), D13, D14, D17, D18
  estimate: the times and reaches made from them
  read:     l, r_h, gaps 1.2 to 8.4 r_h (BULKMAP-815); mean leaks, swings, M^2, heights (INSIDE-702, 3);
            light bends right to 2 in 1e5 (TENSION-759); gravity measured down to 5e-5 m (WIDTH-781)
  recalled: age of our sky 4.35e17 s; matter in it 2.4e-10 J/m^3; dark energy 5.25e-10 J/m^3
  assumed:  638's shape at rest; long waves; a value pinned on a plane stays pinned; the wave held at the walls'
            crossing is all that counts between planes (1e9 walls' reaches apart or more)
Units in the sums: l = 1, our plane's stretch 1.  x = e^(-L): the stretch at depth L (in l).  F(x): energy per volume of
ours.  delta: a plane's push less the push that fits its place.  s: 1 - (bend above it)/(bend below it).
u = 8 pi G5 v^2: the value's size.  Vacuum energies in hbar c/(16 pi^2 l^4).
Run: python3 depth_823.py [--selftest | --mutants]
"""
import cmath
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_bvp, solve_ivp
from scipy.optimize import brentq, minimize
from scipy.special import ive, kve

PI, G, C, HB = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34
HC, EV = HB * C, 1.602176634e-19
ELL, RH, AGE, MAT, DARK = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 4.35e17, 2.4e-10, 5.25e-10
XD = 2 ** -.5                                                                   # d(n): half our gravity, x^2 = 1/2
S0 = [3 * C ** 4 / (4 * PI * G * e * e) for e in ELL]                           # our plane's push, J/m^3
RC = [HC / (16 * PI ** 2 * e ** 4) for e in ELL]                                # hbar c/(16 pi^2 l^4), J/m^3
KH = 8 * PI * G / C ** 2                                                        # rate^2 = KH * energy / (3 s x^2)
SWING = {.5: (3.24, -2.74, 1.4e-5), .8: (2.85, -2.95, 3.9e-4), 1.0: (2.64, -2.98, .0022), 1.2: (2.46, -2.95, .0095)}
two = lambda f, s="%.1e": "; ".join(s % f(i) for i in (0, 1))
T3 = lambda z: 4 * z ** 3 - 3 * z


def nodes(cuts, n=24):
    a, w = np.polynomial.legendre.leggauss(n); pq = list(zip(cuts, cuts[1:]))
    return (np.concatenate([(q - p) / 2 * a + (q + p) / 2 for p, q in pq]),
            np.concatenate([(q - p) / 2 * w for p, q in pq]))


grid = lambda x: nodes(np.geomspace(1e-9 / (1 / x - 1), 60 / (1 / x - 1), 80))
SK = lambda p, nu: p * kve(abs(nu - 1), p) / kve(nu, p) + nu - 2                # a wave that dies away downward
SI = lambda p, nu: p * ive(nu - 1, p) / ive(nu, p) + 2 - nu                     # one that is whole upward


def grav(x, s, P=None):
    """gravity's five swings between our plane (alike sides) and one with bend 1 above it, 1/(1-s) below; sheets are
    not mirrors: a wave feels only the step of the bend"""
    p, w = P or grid(x); q = p / x; r = q * (1 - s)
    ro, rn = kve(1, p) / kve(2, p), kve(1, r) / kve(2, r)
    z = ((ive(1, p) - ro * ive(2, p)) / (kve(1, p) + ro * kve(2, p)) * np.exp(2 * (p - q))
         * (kve(1, q) - rn * kve(2, q)) / (ive(1, q) + rn * ive(2, q)))
    return 5 * float((w * p ** 3 * np.log1p(-z)).sum())


def light(x, ends, P=None, n=3):
    """a spin-one wave, three swings; each plane a mirror: N lets it slide free, D pins it (ours first)"""
    p, w = P or grid(x); q = p / x; i, j = ("ND".index(e) for e in ends)
    z = ive(i, p) * kve(j, q) / (kve(i, p) * ive(j, q)) * np.exp(2 * (p - q)) * (1 if i == j else -1)
    return n * float((w * p ** 3 * np.log1p(-z)).sum())


def ring(c3):
    t = math.acos(c3) / 3
    return [math.cos(t + 2 * PI * k / 3) for k in range(3)]


def copies(x, A, c3, sign, P=None):
    """the three copies of the separate field shut in the strip: leak b - A c on our lower face, b - 3 + sign A c on
    n's upper face (b, b - 3: one mean leak in the flat chart)"""
    b, m2, _ = SWING[A]; nu = math.sqrt(4 + m2); p, w = P or grid(x); q = p / x
    e = ive(nu, p) * kve(nu, q) / (kve(nu, p) * ive(nu, q)) * np.exp(2 * (p - q)); tot = 0
    for c in ring(c3):
        b0, bn = b - A * c, b - 3 + sign * A * c
        z = e * (b0 - SI(p, nu)) * (bn - SK(q, nu)) / ((SK(p, nu) + b0) * (SI(q, nu) + bn))
        if z.max() >= 1:
            return float("nan")
        tot += float((w * p ** 3 * np.log1p(-z)).sum())
    return tot


def stiff(f, x, e=2e-3):
    """U, dU/dL and the stiffness d2F/dL2 once the push is set so that nothing pulls: U_LL + 4 U_L"""
    P = grid(min(x * 1.02, .9999)); g = [f(x * math.exp(-j * e), P) for j in (-2, -1, 0, 1, 2)]
    d1 = (g[0] - 8 * g[1] + 8 * g[3] - g[4]) / 12 / e
    d2 = (-g[0] + 16 * g[1] - 30 * g[2] + 16 * g[3] - g[4]) / 12 / e ** 2
    return g[2], d1, d2 + 4 * d1


def rate(E, s, x):
    """1/s: how fast a plane with step s at x moves in a hollow (or off a hill) of stiffness E, J/m^3"""
    return math.sqrt(abs(KH * E / (3 * s * x * x)))


def d1(mut=False):
    Z, y, a = sp.symbols("Z y a", positive=True)
    def over(n, m):                                                             # the walls' m free directions, summed
        f = (Z + y / a) ** (-n)
        for _ in range(m):
            f = sp.integrate(f, (y, 0, sp.oo))
            f = f.subs(Z, Z + y / a)
        return sp.simplify(f.subs(y, 0))
    sheet = 8 * over(7 if not mut else 6, 3); ok = sp.simplify(sheet * Z ** 4 - a ** 3 / 15) == 0
    for walls in (1, 2, 3):                                                     # edges, corners: each even along itself
        ok &= Z not in sp.simplify(over(7 - walls, 3 - walls) * Z ** 4).free_symbols
    heavier = sp.simplify(over(8, 3) / over(6, 3) * Z ** 2); ok &= heavier == sp.Rational(2, 7)   # a field's mass^2
    # a wave's sum over one plane alone knows p/x only, so it goes as x^4 too (light, its slope alike all along)
    one = []
    for x in (1.0, .3):
        p, w = nodes(np.geomspace(1e-6 * x, 40 * x, 60)); q = p / x
        one.append(float((w * p ** 3 * np.exp(-q) * np.log(q * kve(0, q) / kve(1, q))).sum()) / x ** 4)
    ok &= abs(one[0] / one[1] - 1) < 1e-9
    return bool(ok), ("whatever is even on a plane, its push, its edges and corners with the walls, the unrest it "
                      "has by itself, weighs as x^4 at every depth, with one number in front (sheet: a^3/15)")


def d2(mut=False):
    k = 8 if not mut else 4
    t = quad(lambda z: 1 / math.sqrt(1 - (1 + z) ** -k), 0, math.e - 1)[0]
    r = solve_ivp(lambda T, Y: [Y[1], 4 / (1 + Y[0]) * (1 - Y[1] ** 2)], (0, 4), [0, 0], rtol=1e-10, atol=1e-12,
                  events=lambda T, Y: Y[0] - (math.e - 1))
    ok = abs(r.t_events[0][0] / t - 1) < 1e-6
    mis = .1 * 2 * 3 * (2 / 3) / KH * XD ** 2 / (4 * XD ** 4 * AGE ** 2)          # moves 0.1 l in our sky's age, J/m^3
    return ok, ("a push that fits nowhere: the plane falls one l in %.2f l/c = %s s. To move no more than 0.1 l in our "
                "sky's age at d(n) a push like ours may miss by %.1e J/m^3, %s of it"
                % (t, two(lambda i: t * ELL[i] / C), mis, two(lambda i: mis / S0[i])))


def d3(mut=False):
    """the exact join at a moving plane: sqrt(k2^2 a^2 + a'^2) - sqrt(k1^2 a^2 - m/a^2 + a'^2) = q a, q = k2 - k1"""
    k1, k2, v, m, a = sp.symbols("k1 k2 v m a", positive=True); e = sp.symbols("e")
    j = sp.sqrt(k2 ** 2 * a ** 2 + e * v ** 2) - sp.sqrt(k1 ** 2 * a ** 2 - e * m / a ** 2 + e * v ** 2)
    first = sp.solve(sp.diff(j, e).subs(e, 0), m)[0]                             # bulk mass left between, per v^2
    ok = sp.simplify(first / v ** 2 / a ** 2 - (k2 - k1) / k2) == 0
    # energy on our plane: 3 m/(2 k1 K); motion's weight c_n = (3/K)(1/k1 - 1/k2); compare (deep plane)
    K = sp.symbols("K", positive=True)
    cn = 3 / K * (1 / k1 - 1 / k2) * (1 if not mut else k2 / k1)
    ok &= sp.simplify(3 * first / (2 * k1 * K) / (a ** 2 * v ** 2 / 2) - cn) == 0
    # free gap: their gravity is x^2 (spread) + 2/(3 s) (the gap's own pull), so two thirds of ours or more
    s = np.linspace(.01, 1, 50); least = min(2 / 3 / s)
    lim = 3 * 2e-5 / XD ** 2                                                     # 1 - gamma = s x^2/3 < 2e-5
    return bool(ok) and abs(least - 2 / 3) < 1e-9, (
        "motion weighs (3/8piG5)(1/k1 - 1/k2) (exact, from the join). Gap free: things there read x^2 + 2/(3s) of our "
        "G, never under 2/3; and light here bends right only if s < %.1e, a push under %.0e of ours" % (lim, lim / 2))


HOLD = {"threads from plane to plane": (lambda x: -x, 1),
        "lines along the walls, in the strip": (lambda x: -math.log(x), 1),
        "a turning field on their plane": (lambda x: .5 / x ** 2, 1), "their matter": (lambda x: x, -1),
        "the bulk's heat, from afar": (lambda x: -x ** -4, -1), "anything even": (lambda x: 3 * x ** 4, 0)}


def d4(mut=False):
    out, ok = [], True
    for nm, (f, want) in HOLD.items():
        for x in (.2, XD, .95):
            e = 1e-3; g = [f(x * math.exp(-j * e)) for j in (-1, 0, 1)]
            k = (g[0] + g[2] - 2 * g[1]) / e ** 2 + (4 if not mut else -4) * (g[2] - g[0]) / 2 / e
            ok &= (0 if abs(k) < 1e-3 * abs(g[1]) else math.copysign(1, k)) == want
        out.append("%s: %s" % (nm, {1: "hollow", -1: "hill", 0: "flat"}[want]))
    h = lambda x: x / (1 - x)                                                    # N grains of a wave shut in the strip
    kk = [(h(x * math.exp(-1e-3)) + h(x * math.exp(1e-3)) - 2 * h(x)) / 1e-6
          + 4 * (h(x * math.exp(-1e-3)) - h(x * math.exp(1e-3))) / 2e-3 for x in (.59, .61)]
    return ok and kk[0] < 0 < kk[1], (
        "; ".join(out) + "; grains of a shut-in wave: hollow above %.2f l only" % -math.log(.6))


def d5(mut=False):
    """over a warm face: V = push sqrt(w^2 - w) - fit w, w = (stretch over the face's)^4 > 1"""
    g = lambda w: (w - .5) / math.sqrt(w * w - w) if not mut else (w + .5) / math.sqrt(w * w + w) * w ** .3
    w = 1 + np.geomspace(1e-6, 1e6, 4000); v = np.array([g(t) for t in w])
    return bool(np.all(np.diff(v) <= 1e-12)), ("dV/dw falls all the way from the face up, whatever the push: one "
                                               "top at most, never a hollow; it pulls planes in")


def d6(mut=False):
    near = [grav(math.exp(-D), .5) * D * D / (-5 * 9 / 64 * 2 * 1) for D in (1e-2, 1e-3)]
    want = 1 if not mut else 2
    ok = abs(near[1] / want - 1) < .01
    ok &= all(stiff(lambda x, P=None, s=s: grav(x, s, P), x)[2] < 0 for s in (.01, .5, .9) for x in (.05, .3, XD, .95))
    up = stiff(lambda x, P=None: grav(x, -.5, P), XD)[2]                         # their push below nought: turned round
    k = stiff(lambda x, P=None: grav(x, .01, P), XD)[2] / .01
    t = [1 / rate(k * RC[i], 1, XD) / 3.156e7 for i in (0, 1)]
    tn = []
    for i in (0, 1):
        d = 4.2 * RH[i] / ELL[i]; E = 6 * 5 * 9 / 64 * 2 / d ** 4 * RC[i]
        tn.append(1 / rate(E, 1, 1))
    return ok and up > 0, ("gravity's unrest: near by -5 hbar c (8piG5)^2 push x push/(1024 pi^2 D^2); a hill at every "
                           "depth, a hollow only if one push is below nought. At d(n) it tips a light plane e-fold in "
                           "%s years; 4.2 r_h off in %s s" % (two(lambda i: t[i], "%.2g"), two(lambda i: tn[i])))


def d7(mut=False):
    sgn = {"NN": -1, "DD": -1, "ND": 1, "DN": 1}; ok, row = True, []
    for e, want in sgn.items():
        for x in (.01, .1, .3, XD, .9):
            ok &= math.copysign(1, stiff(lambda x, P=None: light(x, e, P), x)[2]) == (want if not mut else -want)
        U, U1, K = stiff(lambda x, P=None: light(x, e, P), XD)
        row.append("%s %.0f, %.2g" % (e, U, K))
        if e == "ND":
            keep = U, U1, K
    U, U1, K = keep; d = U1 / (4 * XD ** 4)
    L = np.linspace(-math.log(XD), 2.5, 40)                                      # how much matter there it bears
    Fl = [stiff(lambda x, P=None: light(x, "ND", P), math.exp(-l))[1] - 4 * d * math.exp(-4 * l) for l in L]
    M = max(f / math.exp(-l) for f, l in zip(Fl, L)) * XD
    z = [(M * RC[i] / MAT) ** (1 / 3) - 1 for i in (0, 1)]
    lam = [C / rate(K * RC[i], 2 / 3, XD) for i in (0, 1)]
    left = [(U + U1 / 4) * RC[i] for i in (0, 1)]     # sign put right by the second reader (W)
    far = lambda l: -stiff(lambda x, P=None: light(x, "ND", P), math.exp(-l))[1] / (4 * math.exp(-4 * l))   # |delta|
    return ok and abs(U - 46.0) < .2, (
        "energy and stiffness at d(n): " + "; ".join(row) + ". Alike: hill at every depth. Unlike: hollow at every "
        "depth. There the push must miss by %s of ours; stiffness %s J/m^3; the gap's wave reaches %s m; it bears "
        "matter up to %s J/m^3 (ours was so dense at %s times smaller); %s J/m^3 are left for our own push to "
        "balance. Free on ours, pinned on theirs it rests 3, 10, 35 l down at |delta| = %s; the other way round, 3 "
        "and 10, %s" % (
            two(lambda i: d * RC[i] / S0[i]), two(lambda i: K * RC[i]), two(lambda i: lam[i]),
            two(lambda i: M * RC[i]), two(lambda i: z[i] + 1, "%.2g"), two(lambda i: left[i]),
            ", ".join("%.2g" % abs(far(l)) for l in (3, 10, 35)),
            ", ".join("%.0e" % abs(stiff(lambda x, P=None: light(x, "DN", P), math.exp(-l))[1] / 4 / math.exp(-4 * l))
                      for l in (3, 10))))


def d8(mut=False):
    c = light(math.exp(-1e-3), "ND") * 1e-12; want = 3 * 15 / 16 * 6 * 1.0369277551 / 16 * (1 if not mut else 16 / 15)
    ok = abs(c / want - 1) < .01; lam, mis = {}, {}
    for f in (1.2, 4.2, 8.4):
        lam[f] = [C / rate(20 * want / (f * RH[i] / ELL[i]) ** 6 * RC[i], 2 / 3, 1) for i in (0, 1)]
        mis[f] = [want / (f * RH[i] / ELL[i]) ** 5 * RC[i] / S0[i] for i in (0, 1)]
    # far off: U -> -+ (number) x^4/ln(1/x), a slow law, so depths of many l come from a small number
    far = [light(x, "ND") / x ** 4 * (math.log(1 / x) + .1) for x in (1e-3, 1e-4)]
    ok &= abs(far[0] / far[1] - 1) < .06
    return ok and lam[8.4][1] < 5e-5, (
        "beside us +%.3f/d^4: with the planes unlike to it the gap's wave reaches %s m at 1.2, 4.2, 8.4 r_h, under the "
        "5e-5 m that tests see. The push misses by %s of ours at 4.2" % (
            want, ", ".join(two(lambda i: lam[f][i]) for f in lam), two(lambda i: mis[4.2][i])))


def d9(mut=False):
    ok, row, lon = True, [], {}
    for A in SWING:
        b, m2, h = SWING[A]; nu = math.sqrt(4 + m2); p, w = nodes(np.geomspace(1e-6, 3e3, 100))
        X, Y = (SK(p, nu) + b) / A, (SI(p, nu) + b - 3) / A
        lone = float((w * p ** 3 * np.log1p(2 / (2 * T3(X) ** 2 - 2))).sum()); lon[A] = lone
        ok &= abs(lone / h - (1 if not mut else 1.2)) < .04
        r = {}
        for sg in (1, -1):
            f = lambda c, sg=sg: np.log1p(sg * c / T3(Y)) + np.log1p(-sg * c / T3(X))   # sg bound (W)
            r[sg] = lambda x, sg=sg, f=f, A=A, lone=lone: (
                x ** 4 * float((w * p ** 3 * (f(1.) - f(-1.))).sum())
                + copies(x, A, 1., sg) - copies(x, A, -1., sg)) / lone
        row.append("%.1f: %.2g, %.2g" % (A, abs(r[1](XD)), abs(r[-1](XD))))
        if A == 1.0:
            deep = -math.log(brentq(lambda x: abs(r[1](x)) - .1, .1, .5))
    e = 1e-3; near = (copies(math.exp(-e), 1.0, 1., -1) - copies(math.exp(-e), 1.0, -1., -1)) * e * e
    ok &= abs(near / -.496 - 1) < .01                                            # OPEN-FIELDS-784, V1: 0.496 (l/D)^2
    ks = [stiff(lambda x, P=None: copies(x, A, c, sg, P) + grav(x, .01, P), x)[2]
          for A in (.8, 1.0) for c in (1., -1.) for sg in (1, -1) for x in (.05, .3, XD, .9)]
    k = stiff(lambda x, P=None: copies(x, 1.0, 1., 1, P), XD)[2]
    t = [1 / rate(k * RC[i], 2 / 3, XD) / 3.156e7 for i in (0, 1)]
    return ok and max(ks) < 0, (
        "a second plane at d(n) changes the dark energy's height by (swing: with the leaks turned from plane to plane, "
        "not turned) " + "; ".join(row) + " times; turned, it is under a tenth below %.1f l. The copies' unrest makes "
        "a hill at every depth; at d(n) e-fold in %s years" % (deep, two(lambda i: t[i], "%.2g")))


def U_val(x, eps, v1, v0=1.0):
    """the value law: a field with mass^2 = eps^2 + 4 eps, held at v0 on our plane and v1 on theirs, endless below"""
    nu = 2 + eps
    return nu * x ** 4 * (v1 - v0 * x ** eps) ** 2 / (1 - x ** (2 * nu))


def d10(mut=False):
    ok = True
    for eps, x, v1 in ((.5, XD, .7), (.5, .3, .9), (1., .6, -.4), (-.9, XD, 1.2), (.25, .97, .5)):
        L = -math.log(x); m2 = eps ** 2 + 4 * eps
        f = lambda y, Y: np.vstack([Y[1], np.exp(4 * y) * 0 + 4 * Y[1] + m2 * Y[0]])
        r = solve_bvp(f, lambda a, b: np.array([a[0] - 1, b[0] - v1]), np.linspace(0, L, 60), np.ones((2, 60)),
                      tol=1e-9)
        y, w = nodes(np.linspace(0, L, 30)); q = r.sol(y)
        E = float((w * np.exp(-4 * y) * .5 * (q[1] ** 2 + m2 * q[0] ** 2)).sum()) + .5 * eps * v1 ** 2 * x ** 4
        ok &= abs(E - .5 * eps - U_val(x, eps, v1) * (1 if not mut else 1.01)) < 1e-6 * max(1, abs(E))
    val = {e: XD ** e for e in (.25, .5, 1., -.99)}
    return ok, ("U = nu x^4 (v1 - v0 x^eps)^2/(1 - x^(2 nu)), nu = 2 + eps, against the field solved by grid: never "
                "below nought, nought where the bulk's own run of the value is theirs: x = (v1/v0)^(1/eps). d(n) "
                "asks v1/v0 = "
                + ", ".join("%.3f (eps %.2f)" % (v, e) for e, v in val.items()))


def d11(mut=False):
    x, eps, r = sp.symbols("x eps r", positive=True); nu = 2 + eps; Y = 1 - r * x ** eps
    B = nu * Y ** 2 / (1 - x ** (2 * nu)); q = nu * Y / (1 - x ** (2 * nu))
    delta = -x * sp.diff(B, x) / 4 - B                                           # from d/dL [x^4 (delta + B)] = 0
    ok = all(abs(float((delta - q * (eps - q) / 2 * (1 if not mut else 2)).subs(
        {x: a, eps: b, r: c}))) < 1e-12 for a, b, c in ((.7, .5, 1.1), (.3, 1.2, .8), (.9, -.7, .9)))
    st = {}
    for e in (.25, .5, 1.):
        n = 2 + e; h = 1e-3; L = -math.log(XD)
        g = [U_val(math.exp(-(L + j * h)), e, 1., XD ** -e) for j in (-1, 0, 1)]
        st[e] = (g[0] + g[2] - 2 * g[1]) / h ** 2
        ok &= abs(st[e] / (2 * n * e * e * XD ** 4 / (1 - XD ** (2 * n))) - 1) < 1e-4
    return ok, ("a missing push delta is borne where delta = v1^2 q(eps - q)/2, q = nu(1 - v0 x^eps/v1)/(1 - x^(2nu)): "
                "up to eps^2 v1^2/8, which is eps^2 u/48 of our push, and any amount below. Stiffness at d(n), in "
                "v1^2/l: "
                + ", ".join("%.3f (eps %.2f)" % (v, e) for e, v in st.items()))


def d12(mut=False):
    """gravity's weight in: W = 6k/K - eps P^2; P' = W_P/2, A' = -K W/6, V = W_P^2/8 - K W^2/6"""
    y, k, K, e, p0 = sp.symbols("y k K e p0", positive=True); P = p0 * sp.exp(-e * y)
    W = 6 * k / K - e * P ** 2
    A = -k * y + (K / 12 if not mut else K / 6) * (p0 ** 2 - P ** 2)
    V = (2 * e * P) ** 2 / 8 - K * W ** 2 / 6
    ok = all(sp.simplify(z) == 0 for z in (sp.diff(A, y) + K * W / 6, sp.diff(A, y, 2) + K / 3 * sp.diff(P, y) ** 2,
                                           sp.diff(A, y) ** 2 - K / 12 * sp.diff(P, y) ** 2 + K * V / 6))
    f = math.exp(.2 * (1 - XD ** 2) / 12)
    return bool(ok), ("with weight, exact for one law of the field: stretch = (v_n/v_0)^(1/eps) "
                      "e^(u0(1 - (v_n/v_0)^2)/12); at u0 = 0.2, eps = 1 that moves d(n)'s stretch by %.1e of "
                      "itself" % (f - 1))


def Gsum(p, x, eps):
    """how hard the pinned value answers a wave of number p on the plane; p = -i w gives a wave in time"""
    import mpmath as mp
    nu, w = 2 + eps, p / x
    I, K = lambda z: mp.besseli(nu, z), lambda z: mp.besselk(nu, z)
    dI = lambda z: (mp.besseli(nu - 1, z) + mp.besseli(nu + 1, z)) / 2
    dK = lambda z: -(mp.besselk(nu - 1, z) + mp.besselk(nu + 1, z)) / 2
    return (2 + w * (dI(w) * K(p) - dK(w) * I(p)) / (I(w) * K(p) - K(w) * I(p))) - (2 + w * dK(w) / K(w))


def reach(eps, u1, s, x=XD):
    """the gap's own wave: its place in w, in units of c/l (first guess, then the root with loss into the depth)"""
    import mpmath as mp
    w = math.sqrt(eps ** 2 * u1 * x * x * 2 * (2 + eps) / (1 - x ** (4 + 2 * eps)) / (3 * s))
    r = mp.findroot(lambda p: 3 * s * x * x * p * p + eps ** 2 * u1 * x ** 4 * Gsum(p, x, eps), mp.mpc(-1e-3 * w, -w))
    return complex(r)


def d13(mut=False):
    ok = all(float(Gsum(p, x, e).real if hasattr(Gsum(p, x, e), "real") else Gsum(p, x, e)) > 0
             for e in (-.9, .5, 1.) for x in (.2, XD, .99) for p in (.01, 1., 20.))
    ok &= abs(float(Gsum(1e-3, XD, .5)) / (5 / (1 - XD ** 5)) - (1 if not mut else 1.1)) < 1e-3
    r = {u: reach(1., u, 2 / 3) for u in (.03, .1)}
    lam = {u: [e / abs(z.imag) for e in ELL] for u, z in r.items()}
    need = [(e / 5e-5) ** 2 * 2 * (1 - XD ** 6) / (6 * XD ** 2) for e in ELL]
    dead = abs(r[.1].real / r[.1].imag); ok &= abs(1 / abs(r[.1].imag) - 2.44) < .01
    return ok, ("no shake grows, at any wave number (eps -0.9 to 1). Their push like ours (s = 2/3), eps = 1: the "
                "gap's wave reaches %s m at u = 0.03, %s m at 0.1, and loses %.0e of itself a swing. To hide under "
                "5e-5 m it takes u over %s" % (two(lambda i: lam[.03][i]), two(lambda i: lam[.1][i]), dead,
                                     two(lambda i: need[i])))


def d14(mut=False):
    """beside us.  A like value: v1/v0 = 1 - eps d.  A turned one, no mass: delta = -v^2/(2 d^2); half a push of ours"""
    ok = True
    for d in (1e-4, 1e-6):
        x = math.exp(-d); q = 2 * 2 / (-math.expm1(-4 * d))
        ok &= abs((q * (0 - q) / 2) / (-1 / (2 * d * d)) - 1) < 1e-3
    M5 = [(2.435e18 ** 2 * (HC / e / EV / 1e9)) ** (1 / 3) for e in ELL]          # GeV
    D = [4.2 * r / e for r, e in zip(RH, ELL)]
    u = [(6 if not mut else 12) * d * d for d in D]                               # delta = push/2: u = 12 d^2 x 1/2
    sc = [(a ** .5 * m ** 1.5) ** (2 / 3) / 1e3 for a, m in zip(u, M5)]
    ok &= abs(sc[0] / 230 - 1) < .5 and abs(sc[1] / .121 - 1) < .5                # GAP-769: 230 TeV, 121 GeV
    lam = [e * math.sqrt(2 * d / .1) for e, d in zip(ELL, D)]
    return ok, ("a like value at 1.2 to 8.4 r_h: unlike ours by eps x %s to %s; the gap's wave reaches %s m "
                "(u 0.1, eps 1). A turned value that holds two half pushes 4.2 r_h apart: u = %s, a field of %s TeV, "
                "as GAP-769 found; at u = 0.1 a turned plane comes no nearer than %.2f l" % (
                    two(lambda i: 1.2 * RH[i] / ELL[i]), two(lambda i: 8.4 * RH[i] / ELL[i]), two(lambda i: lam[i]),
                    two(lambda i: u[i]), two(lambda i: sc[i], "%.2g"), math.sqrt(.1 / 12)))


def d15(mut=False):
    """planes beyond planes, a whole turn of an angle between each two, each push short by delta: sum of
    A w_j w_(j+1)/(w_j - w_(j+1)) - |delta| w_j, w = x^4"""
    A, dl, n = 1.0, 5 / 3, 14
    def E(t):
        w = np.concatenate([[1.0], np.exp(-np.cumsum(np.exp(t)))])
        return float((A * w[:-1] * w[1:] / (w[:-1] - w[1:])).sum() - dl * w[1:].sum())
    best = [minimize(E, np.full(n, g), method="BFGS", options={"gtol": 1e-10}).x for g in (0., .8)]
    w = np.exp(-np.cumsum(np.exp(best[0]))); step = [w[0]] + list(w[1:3] / w[:2])
    ok = np.allclose(best[0][:3], best[1][:3], atol=2e-3)
    want = (dl - A) / (dl + A) if not mut else dl / (dl + A)
    a, b = sp.symbols("a b", positive=True); H = sp.hessian(a * b / (a - b), (a, b))
    ok &= sp.simplify(H.det()) == 0 and sp.simplify(H[0, 0] - 2 * b ** 2 / (a - b) ** 3) == 0     # a bowl for a > b
    # deep in an endless ladder: w_(j+1)/w_j = r with A(1 + r)/(1 - r) = |delta|
    r = sp.symbols("r", positive=True); root = sp.solve(sp.Eq(A * (1 + r) / (1 - r), sp.Rational(5, 3)), r)[0]
    ok &= abs(float(root) - want) < 1e-9
    one = 1 - math.sqrt(A / (16 / 9)); ok &= abs(one - .25) < 1e-12      # a single plane: x^4 = 1 - sqrt(A/|delta|)
    return ok, ("one plane: x^4 = 1 - sqrt(A/|delta|). Many: one resting arrangement, a bowl. Endless: equal steps by "
                "ruler, x^4 falls each step by (|delta| - A)/(|delta| + A); a quarter at |delta| = 5/3 A: own Planck "
                "lengths 0.71, 0.5, 0.35 of ours; a short ladder starts %s" % ", "
                "".join("%.3f" % float(t) for t in step))


def d16(mut=False):
    a, X, al, c = sp.symbols("a X alpha c", positive=True); f = sp.Function("f")
    psi = f(a * sp.sqrt(4 * al) + X * sp.sqrt(2 * c))
    H = sp.diff(psi, a, 2) / (4 * al) - sp.diff(psi, X, 2) / (2 * c) * (1 if not mut else 2)
    ok = sp.simplify(H.doit()) == 0
    wander = [math.sqrt(HB * AGE / (S0[i] / 3 * XD ** 2 / C ** 2)) for i in (0, 1)]     # for a cubic metre
    # a push that misses upward: the lowest state of p^2/2m + V x^4: x of about (hbar^2/(m V))^(1/6)
    deep = []
    for i in (0, 1):
        for vol in (RH[i] ** 3, 4e80):
            m = S0[i] * vol / C ** 2 * ELL[i] ** 2; deep.append(-math.log((HB ** 2 / (m * S0[i] * vol)) ** (1 / 6)))
    return bool(ok), ("'the total is nought' lets every depth stand, in any shares, for a push that fits (exact). With "
                      "even shares in x a plane deeper than L has the share e^-L: gravity of half ours or more, %.2f. "
                      "Left alone a place blurs by %s m for a cubic metre in our sky's age. A push that is too big "
                      "has a lowest state %.0f; %.0f l down for a hole's room, %.0f; %.0f for a sky's" % (
                          1 - XD, two(lambda i: wander[i]), deep[0], deep[2], deep[1], deep[3]))


def d17(mut=False):
    s, lam = 2 / 3, 5e-5
    E = 3 * C ** 4 / (8 * PI * G) * s * XD ** 2 / lam ** 2 * (1 if not mut else 2)
    ok = abs(C / rate(E, s, XD) / lam - 1) < 1e-9
    sky = C / rate(MAT, s, XD)                                                   # what weighs like matter or light
    fall = .5 * KH * MAT / (3 * s * XD ** 2) * AGE ** 2             # their matter, ours in amount, gap free
    return ok, ("to hide its own wave under 5e-5 m a hollow has to be %.1e J/m^3 stiff, whatever l is; all that our "
                "sky's matter could give reaches %.0e m. Their matter alone, as much as ours, sinks a free plane %.2f "
                "l in our sky's age. That wave pulls here with s x^2/6 = %.3f of "
                "gravity" % (E, sky, fall, s * XD ** 2 / 6))


def d18(mut=False):
    """the light field a half turn on from plane to plane: strength A/our push = (pi^2/3)(reach)^2; lock: the height"""
    a = PI ** 2 / 3 * (1 if not mut else 2)
    lock = [a * S0[i] / (.0022 * RC[i]) for i in (0, 1)]
    k = [XD ** 0 * 16 / 9 * a]
    return abs(a - 3.29) < .01, ("the light field, half a turn on: it pushes with %.2f of our push x reach^2, and d(n) "
                                 "needs their push short by %.1f x reach^2 of ours; what would keep it turned is %s "
                                 "times too weak"
                                 % (a, k[0], two(lambda i: lock[i], "%.0e")))


CHECKS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18]


def main(arg):
    bad = 0
    for f in CHECKS:
        ok, msg = f(mut=arg == "--mutants")
        if arg == "--mutants":
            print("%-4s wrong version %s" % (f.__name__.upper(), "NOT caught" if ok else "caught")); bad += bool(ok)
        else:
            print("%-4s %s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", msg)); bad += not ok
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if arg == "--mutants" else "hold"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "--selftest"))
