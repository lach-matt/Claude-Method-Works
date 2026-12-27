#!/usr/bin/env python3
"""open_walls_761.py -- item 761, the lot "walls" (O074, O075, O081, O082, O086, O088, O103, O104) and what it holds for 760.

Units: five dimensions, a round thin holder of radius a = 1 that light passes without touching.  Side i has
f = 1 - m/r^2 + Q/r^4 (m its weight, 1 = the weight E of a hole of that size; Q the lines through the throat, the same
on both sides), gate q = sqrt(f(1)).  eta = dp/dsigma is the holder's stiffness.  A clock is r_h/c.
COMPUTED or EXACT here: all checks.  ASSUMED: Einstein's law, no quantum terms, lines that are round (a stand-in, as in
hold_760.py), our plane at first order in its pull, one size at a time.  READ in the record: r_h = 1.52e9 l5 for a
body, a wall's reach 1.53 to 6 l5, the ends of the window for ell, G = G8 15/(2 ell a^3), gamma = 1/(n+1).
  W1  (computed) an angle whose SLOPE runs along the corridor pushes along it, and never steadies a throat
  W2  (exact) a SHEET across the throat changes nothing in its steadiness and adds its weight, 4 (r_h/reach) E
  W3  (exact at a cold throat, computed on a grid) threads with density r^-(p+2) steady the size only if p > 2: V'' = 2p
  W4  (exact, a count) with an angle wound through the corridor our plane doesn't run through it any more
  W5  (computed; tested on an exact solution) lines that also feel a one-number field: gravity's own lines never steady
  W6  (computed, two ways) our plane holds a plain throat in the depth; round lines push it off
  W7  (computed) coins of the README's own size that keep both size and depth all through the passage, eta to 1/3
  W8  (exact) a loose holder is pushed off the place where the walls cross unless its push is over 1/3 of its density
  W9  (exact) an 8D fermion in two copies, four masses that turn sign: one hand is held at the crossing, if N > 2
  W10 (exact) one closed direction in place of a wall: our G; its own force; walls on a ring need a pull below nought
  W11 (exact) the bulk's constant IS the reach of like walls, to one part in 10^33 and better
  W12 (estimate) quantum shaking can't have leaned the walls by a degree
  W13 (computed) our exact thick crossing isn't of the kind that the printed junction laws give
  W14 (estimate) how firmly a wall must hold matter that has rest mass
Run: python3 open_walls_761.py | --selftest | --mutants            (each under a minute; numpy, scipy)
"""
import itertools
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.dont_write_bytecode = True
RH, A1, A6 = 1.52e9, 1.53, 6.0                       # a body's hole and a wall's reach, in l5 (READ, 727)
ENDS = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))   # r_h and ell in metres at the two ends of the window (READ)


# ---------- the size: the holder's own law
def size2(f, m1, m2, x, eta, h=1e-4):
    """V'' of a holder at rest at 1, sides f(r, m, x); from d(sigma a^3) = -p d(a^3)"""
    q1, q2 = math.sqrt(f(1, m1, x)), math.sqrt(f(1, m2, x)); s = q1 + q2
    sl = lambda m: (f(1 + h, m, x) - f(1 - h, m, x)) / (2 * h)
    sp = sl(m1) / (2 * q1) + sl(m2) / (2 * q2); spp = -(2 + 3 * eta) * (sp - s)

    def V(r):
        d = r - 1; ss = s + sp * d + spp * d * d / 2
        return f(r, m1, x) - ((ss + (f(r, m1, x) - f(r, m2, x)) / ss) / 2) ** 2
    return (V(1 + h) - 2 * V(1) + V(1 - h)) / h ** 2


LINES = lambda r, m, Q: 1 - m / r ** 2 + Q / r ** 4


# ---------- W1: a field of one number whose slope runs along the corridor (odd through the throat), sides alike
def slope(f1, u, Q, eta, sign=1.0, R=200.0):
    """returns (W0, far weight, turn on one side, ripple's log slope).  W0 > 0 and slope < 0: steady"""
    def loc(r, y):
        f = 1 - y[0] / r ** 2 + Q / r ** 4; p = u / (r ** 3 * math.exp(y[1])); mu = y[0] - Q / r ** 2
        fp = 2 * mu / r ** 3 - (sign * r ** 3 * f * p * p / 3 + 2 * Q / r ** 3) / r ** 2
        la = fp / f + sign * r * p * p / 3
        return f, p, fp / f + sign * 2 * r * p * p / 3, la, -u * (2 / r + la) / (r ** 2 * math.exp(y[1]))

    def rhs(x, y):
        r = math.exp(x); f, p, _, la, _ = loc(r, y); return [sign * r ** 4 * f * p * p / 3, r * la, r * p]
    X = math.log(R); s = solve_ivp(rhs, (0, X), [1 + Q - f1, 0, 0], rtol=1e-9, atol=1e-11, dense_output=True,
                                   method="LSODA")

    def rip(x, z):
        r = math.exp(x); y = s.sol(x); A = math.exp(y[1]); g = loc(r, y)[4]
        return [z[1] / (r * r * A), r * (sign * 2 / 3 * u * g) * z[0]]
    A = math.exp(s.sol(X)[1]); o = solve_ivp(rip, (X, 0), [1, -2 * R * R * A], rtol=1e-9, atol=1e-30, method="LSODA")
    lam = o.y[1, -1] / o.y[0, -1]; h = 1e-4; B = [loc(math.exp(k * h), s.sol(k * h))[2] for k in (0, 1, 2)]
    Bp = (-3 * B[0] + 4 * B[1] - B[2]) / (2 * h); f, p, b, _, g = loc(1.0, s.sol(0))
    w = f * (b * b / 2 + Bp + sign * 2 / 3 * p * g - sign * 2 / 3 * p * p * lam) + (2 + 3 * eta) * f * (b - 2)
    return w, s.y[0, -1], s.y[2, -1] + u / (2 * R * R * A), lam


def w1(mut):
    sg = -1.0 if mut else 1.0; bad = 0; best = -9.0; n = 0
    for f1, u in itertools.product((0.1, 0.3, 0.6, 0.95), (0.4, 1.2, 2.5)):
        for eta in (0, 1 / 3, 1):
            w, M, _, lam = slope(f1, u, 0.0, eta, sg)         # against a throat that weighs the same from far
            plain = lambda m: -6 * m - 2 * m * m / (1 - m) + (2 + 3 * eta) * (4 * m - 2)
            if M < 0 and not mut:
                continue
            n += 1; bad += (w > 0 and lam < 0); best = max(best, w); bad += (w > plain(M) + 0.05 * abs(plain(M)))
    push = sg * 0.5 + sg * 0.5                              # rho + p along, for slope 1: never below nought
    a = slope(0.6, 1.0, 0.5, 1 / 3, sg)[0] - slope(0.6, 1e-6, 0.5, 1 / 3, sg)[0]
    return bad == 0 and push > 0, "no steady throat among %d with a slope and no lines (best W %.2f); none is over 5 "\
        "in 100 better than a plain one of the same far weight; with lines (Q = 0.5) a slope moves W by %+.2f" % (
            n, best, a)


def w2(mut):
    """total S, P = holder + sheet (push = -density).  V'' asks only for S + P and eta of the holder"""
    f = lambda r, m, Q: 1 - m / r ** 2 + Q / r ** 4; m1, m2, Q, eta, out = 0.4, 1.4, 0.7, 1 / 3, []
    for T in (0.0, 0.3, 2.0):
        q1, q2 = math.sqrt(f(1, m1, Q)), math.sqrt(f(1, m2, Q)); s = q1 + q2
        sp = (m1 - 2 * Q) / q1 + (m2 - 2 * Q) / q2; S = -s; P = (sp - 2 * S) / 3
        Sh, Ph = S - T, P + T                               # the holder's own part
        dS = -3 * (Sh + Ph); dP = eta * dS if not mut else eta * dS - T
        out.append((-dS + 0 * T) + 3 * (dS + dP))           # s'' at a = 1
    same = max(out) - min(out) < 1e-12
    heavy = [4 * r / l for r, l in ENDS]; wall = [4 * RH / a for a in (A6, A1)]
    I = 8 / (6 * 5 * 4); k = 12 * I / (2 / 15)              # int d3w Omega^-7 = I a^3; G5 = G8/(2 a^3/15): sigma5 = 6/a
    return same and abs(k - 6) < 1e-12, "s'' is the same for any sheet; it weighs %.0e to %.0e E (the heavy field) or "\
        "%.0e to %.0e E (a wall's)" % (heavy[1], heavy[0], wall[0], wall[1])


def w3(mut):
    fp = lambda p: (lambda r, m, x: 1 - m / r ** 2 + x / r ** p); cold = []
    for p in (2.5, 3, 3.5, 4, 5):
        x = 2 / (p - 2); m = p / (p - 2) - 1e-7
        cold += [abs(size2(fp(p), m, m, x, e, 1e-5) - (2 * p if not mut else p)) for e in (0, 1 / 3, 1)]
    top = {}
    for p in (-1, 0, 1, 1.5, 4):
        g = [-9]
        for x in np.linspace(0.03, 0.99, 17) if p < 2 else (0.6, 0.8, 1.0):
            X = x if p > 2 else -x
            for m1, m2 in itertools.combinations_with_replacement(np.linspace(0, 1 + X - 0.004, 12), 2):
                g += [size2(fp(p), m1, m2, X, e) for e in (0, 1 / 3, 1)]
        top[p] = max(g)
    ok = max(cold) < 2e-2 and all(top[p] < 0 for p in (-1, 0, 1, 1.5)) and top[4] > 0
    return ok, "at a cold throat V'' = 2p to %.0e; best V'' for planes %.2f, a knot of angles %.2f, strings %.2f, "\
        "lines %.1f" % (max(cold), top[-1], top[0], top[1], top[4])


def w4(mut):
    """sheets across the two halves of the throat: below |w|, above |w + s - 1|.  The plane runs on only if both are 0"""
    run = [(w, s) for w in range(-3, 4) for s in (1, -1) if abs(w) + abs(w + s - (0 if mut else 1)) == 0]
    corner = 2 * 1.0 - math.sqrt(2)                           # two like sheets that cross at a right angle can shorten
    return run == [(0, 1)] and corner > 0, "through and unbroken only for (winding, turn) in %s" % run


# ---------- W5: lines whose energy goes as e^{-b psi}
KK = math.sqrt(16 / 3)


def scalar_lines(f1, Q, b, eta, n=240, d=1e-3):
    def out(F, p, a):
        def rhs(x, y):
            r = a * np.exp(x); mu, lA, ps, P = y; f = 1 - mu / r ** 2; A = np.exp(lA); pp = P / (r ** 3 * A)
            L = Q * np.exp(-b * ps); mp = r ** 3 * f * pp ** 2 / 3 + 2 * L / r ** 3; g = 2 * mu / r ** 3 - mp / r ** 2
            return np.array([r * mp, r * (g / f + r * pp ** 2 / 3), r * pp, r * (A / f) * (-3 * b * L / r ** 3)])
        X = math.log(40.0); xs = X * np.linspace(0, 1, n + 1) ** 2; y = np.array([(1 - F) * a * a, 0 * F, p, 0 * F])
        for i in range(n):
            h = xs[i + 1] - xs[i]; x = xs[i]; k1 = rhs(x, y); k2 = rhs(x + h / 2, y + h / 2 * k1)
            k3 = rhs(x + h / 2, y + h / 2 * k2); y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + rhs(x + h, y + h * k3))
        R = a * math.exp(X); Pi = y[3] / np.exp(y[1]); L = Q * np.exp(-b * y[2])
        B = (2 * (1 - F) / a - 2 * Q * np.exp(-b * p) / a ** 5) / F
        return y[0] + (Pi ** 2 / 3 + 2 * L) / (2 * R * R), y[2] + Pi / (2 * R * R), B
    f1 = np.asarray(f1, float); M, psi, B = out(f1, 0 * f1, 1.0); acc = []
    for a in (1 + d, 1 - d):
        F, p, e = f1.copy(), 0 * f1, 1e-6
        for _ in range(5):
            o, oF, op = out(F, p, a), out(F + e, p, a), out(F, p + e, a); r0, r1 = o[0] - M, o[1] - psi
            a11, a21, a12, a22 = (oF[0] - o[0]) / e, (oF[1] - o[1]) / e, (op[0] - o[0]) / e, (op[1] - o[1]) / e
            D = a11 * a22 - a12 * a21; F = F - (a22 * r0 - a12 * r1) / D; p = p - (a11 * r1 - a21 * r0) / D
        o = out(F, p, a); acc.append(np.where(abs(o[0] - M) < 1e-7, F ** .5 * o[2] / 2, np.nan))
    q = f1 ** .5; dS = -(q * B - 2 * q); return q * ((acc[0] - acc[1]) / d - (2 + 3 * eta) * dS), M


def exact_ring(b, s=1.3, k=0.6):
    """the known ring-charged hole: H = 1 + s/rho^2, F = 1 - k/rho^2, psi = ln H/sqrt3.  psi's own law, ratio - 1"""
    rho = np.linspace(1.2, 3, 20001); H = 1 + s / rho ** 2; F = 1 - k / rho ** 2; r = rho * H ** (1 / 6)
    g = lambda y: np.gradient(y, r, edge_order=2); h = H ** (-2 / 3) * F
    f = F * H ** (-1 / 3) * np.gradient(r, rho) ** 2
    psi = np.log(H) / math.sqrt(3); mu = (1 - f) * r * r; L = (g(mu) - r ** 3 * f * g(psi) ** 2 / 3) * r ** 3 / 2
    A = np.sqrt(h * f); return float(abs(g(r ** 3 * A * g(psi)) / ((A / f) * (-3 * b * L / r ** 3)) - 1)[300:-300].max())


def w5(mut):
    b = KK if not mut else 0.6; f = np.array([0.1, 0.2, 0.35, 0.6, 1.0]); t = exact_ring(b); o = {}
    Q, F = (z.ravel() for z in np.meshgrid([0.35, 0.5, 0.7, 1.0], f))
    for bb, eta in ((0.0, 1 / 3), (1.1, 1 / 3), (1.5, 1 / 3), (b, 0.0), (b, 1 / 3), (b, 1.0)):
        w, M = scalar_lines(F, Q, bb, eta); o[(round(bb, 2), round(eta, 2))] = float(np.nanmax(np.where(M >= 0, w, -9)))
    ring = [v for k, v in o.items() if k[0] == round(b, 2)]
    ok = t < 1e-3 and max(ring) < 0 and o[(0.0, 0.33)] > 0 and o[(1.1, 0.33)] > 0 > o[(1.5, 0.33)]
    return ok, "exact ring solution met to %.0e; best steadiness, light gas: %.1f plain, %.1f at b = 1.1, %.1f at 1.5; "\
        "gravity's own lines (b = 2.31), any stiffness: %.1f at best" % (
            t, o[(0.0, 0.33)], o[(1.1, 0.33)], o[(1.5, 0.33)], max(ring))


# ---------- W6: our plane through the throat, first order in its pull: (f r^4 e')' + 2 r^2 e = 0, e = z/r + b/r^2 far
def tails(M, Q, neg=False, R=400.0, n=900):
    Q = -Q if neg else Q; f = lambda r: 1 - M / r ** 2 + Q / r ** 4; g = lambda x, y: np.array(
        [y[1] / (f(math.exp(x)) * math.exp(3 * x)), -2 * math.exp(3 * x) * y[0]])
    xs = np.linspace(math.log(R), 0, n + 1)
    out = []
    for y in (np.array([1 / R, -f(R) * R * R]), np.array([1 / R ** 2, -2 * f(R) * R])):
        I = 0.0
        for i in range(n):
            h, x = xs[i + 1] - xs[i], xs[i]; e0 = y[0]; k1 = g(x, y); k2 = g(x + h / 2, y + h / 2 * k1)
            k3 = g(x + h / 2, y + h / 2 * k2); y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + g(x + h, y + h * k3))
            I -= h / 2 * (e0 * math.exp(-2 * x) + y[0] * math.exp(-2 * xs[i + 1]))
        out.append((y[0], y[1], I))
    return out, f(1.0)


def hold(M1, M2, Q, neg=False):
    """force on each mouth is -(4 pi sigma) K z; K, the least w^2 (units (r_h/ell)/clock^2, holder's clock), sum rule"""
    (u1, v1), f1 = tails(M1, Q, neg); (u2, v2), f2 = tails(M2, Q, neg); q1, q2 = f1 ** .5, f2 ** .5
    A = np.array([[v1[0], -v2[0]], [v1[1] / q1, v2[1] / q2]])
    K = -np.linalg.solve(A, np.array([[-u1[0], u2[0]], [-u1[1] / q1, -u2[1] / q2]])); b = -K @ np.array([1.0, 1.0])
    rule = max(abs(2 * Q * (u[2] + bb * v[2]) - (u[1] + bb * v[1]) - f * (u[0] + bb * v[0]) - bb)
               for (u, v), f, bb in (((u1, v1), f1, b[0]), ((u2, v2), f2, b[1])))
    D = np.diag([1 / (max(M1, 1e-6) * f1), 1 / (max(M2, 1e-6) * f2)])
    return K, float(np.linalg.eigvals(D @ K).real.min() * 8 / math.pi), rule


def w6(mut):
    flat = hold(0, 0, 0, mut)[0] @ np.ones(2); hole = hold(0.999999, 0.999999, 0, mut)[0] @ np.ones(2)
    plain = min(hold(m, 0.5 - m + 1e-6, 0, mut)[1] for m in (0.0, 0.1, 0.25, 0.4, 0.5))     # 1.41 wide: m = E/2 in all
    a = hold(0.655, 1.655, 1.01, mut); b = hold(1.155, 1.312, 1.01, mut)
    ok = max(abs(flat - 0.5)) < 1e-3 and max(abs(hole)) < 5e-3 and plain > 0 and a[1] < 0 and b[1] < 0
    ok = ok and max(a[2], b[2]) < 2e-3
    for Q in (0.6, 1.0):                                    # kept if the two gates' product is over some 0.8 Q
        for x in (0.6, 0.75, 0.9):
            w = [hold(1 + Q - (k * Q / x) ** 2, 1 + Q - x * x, Q, mut)[1] for k in (0.68, 0.88)]
            ok = ok and w[0] < 0 < w[1]
    t = lambda w, k: 1 / math.sqrt(abs(w) * ENDS[k][0] / ENDS[k][1])
    return ok, "flat throat 1/2, plain hole %.0e (nothing), sum rule met to %.0e; Q = 1.01: slides off, e-fold in "\
        "%.1e to %.1e clocks" % (max(abs(hole)), max(a[2], b[2]), t(a[1], 0), t(b[1], 1))


def coin(M1, M2, c, eta, n=12, W=1.0):
    """the README (W = E) goes over; the size follows from the holder's law; rows (m1, m2, Q, a, q1, q2)"""
    f = lambda r, M: 1 - M / r ** 2 + c / r ** 4; fp = lambda r, M: 2 * M / r ** 3 - 4 * c / r ** 5
    h = lambda r, M: fp(r, M) / (2 * math.sqrt(f(r, M))); S0 = -math.sqrt(f(1, M1)) - math.sqrt(f(1, M2))
    K = S0 + (h(1, M1) + h(1, M2) - 2 * S0) / 3; k = 3 * (1 + eta); S = lambda r: S0 + K / (1 + eta) * (r ** -k - 1)
    q = lambda r, M: math.sqrt(f(r, M)); rows, a = [], 1.0

    def rest(a, M1, M2):                                     # the nearest place where it can rest
        G = lambda r: h(r, M1) + h(r, M2) + S(r) - 3 * K * r ** -k
        t = next(t for t in np.linspace(5e-4, 0.12, 240) if min(f(a * g, M) for g in (1 - t, 1 + t) for M in
                 (M1, M2)) > 0 and min(G(a) * G(a * (1 + t)), G(a) * G(a * (1 - t))) <= 0)
        return brentq(G, a, a * (1 + t)) if G(a) * G(a * (1 + t)) <= 0 else brentq(G, a * (1 - t), a)
    for i in range(n + 1):
        rows.append((M1 / a ** 2, M2 / a ** 2, c / a ** 4, a, q(a, M1), q(a, M2)))
        if i < n:                                            # what comes in at ours leaves theirs, by the two paces
            d = W / n; x, y = M1 + d / 2, M2 - d / 2 * q(a, M2) / q(a, M1); e = rest(a, x, y)
            M1, M2 = M1 + d, M2 - d * q(e, y) / q(e, x); a = rest(e, M1, M2)
    return rows, M2


def w7(mut):
    """(eta, Q, our gate squared); with the size free to follow the holder's law"""
    best = []
    for eta, Q, hi in ((0.0, 0.75, 1.3), (0.2, 0.75, 1.3), (1 / 3, 0.9, 1.4)):
        if mut:
            eta, Q, hi = 1 / 3, 1.01, 1.355                # hold_760's own coin: steady in size, not in depth
        r, left = coin(1 + Q - hi, 2 + Q - hi, Q, eta)
        V = min(size2(LINES, x[0], x[1], x[2], eta) for x in r); w = min(hold(*x[:3])[1] for x in r[::4])
        s = max(x[3] for x in r) / min(x[3] for x in r) - 1; bill = max(2 * x[3] ** 2 * (x[4] + x[5]) for x in r)
        clear = all(max(x[0], x[1]) < 2 * math.sqrt(x[2]) for x in r)                     # no face anywhere outside
        best.append((V > 0 and w > 0 and s < 0.05 and clear and left >= 0, V, w, s, bill, r[0], r[-1], left))
    b = best[2]; t = [2 * math.pi / math.sqrt(abs(b[2]) * x / y) for x, y in ENDS]
    try:
        coin(1 + 0.7 - 1.3, 2 + 0.7 - 1.3, 0.7, 1 / 3); early = False
    except StopIteration:
        early = True                                            # the coin of my first message has no rest half way
    return all(z[0] for z in best) and early, "light gas, Q = 0.9: ours %.2f E, theirs %.2f (left %.2f), V'' from "\
        "%.2f, depth w^2 from %.2f (a swing in %.0e to %.0e clocks), size %.0f in 100, colours %.2f to %.2f, holder "\
        "-%.2f E; eta 0 and 0.2, Q = 0.75: V'' %.1f and %.1f, -%.2f E" % (
            b[5][0], b[5][1], b[7], b[1], b[2], t[0], t[1], 100 * b[3], b[5][5] / b[5][4], b[6][5] / b[6][4], b[4],
            best[0][1], best[1][1], best[0][4])


def w8(mut):
    """w'' = (1 - 3P/S) (dOmega/dw)/Omega for stuff at rest on t x S3, from the 8D connection; then the coin's"""
    O = lambda w: 1 + 0.37 * w; h = 1e-5; g = lambda w: np.array([-1.0, 1, 1, 1]) / O(w) ** 2
    Gam = -0.5 * O(0) ** 2 * (g(h) - g(-h)) / (2 * h); out = []
    for S, P in ((1, 0), (1, 1 / 3), (-1, 2 / 3), (-1, -0.5)):
        T = np.array([S, P, P, P]); acc = -float((T * Gam).sum()) / S; out.append(acc / 0.37 - (1 - 3 * P / S))
    lines = -float((np.array([1, -1, 1, 1, 1]) * np.r_[Gam, Gam[1]]).sum()) / 0.37    # rho, -rho, +rho x3: drawn in
    def ps(m1, m2, Q):
        q1, q2 = math.sqrt(1 - m1 + Q), math.sqrt(1 - m2 + Q); s = q1 + q2
        return ((m1 - 2 * Q) / q1 + (m2 - 2 * Q) / q2 + 2 * s) / (-3 * s), Q - 1 - (2 if not mut else 1) * q1 * q2
    rule = all((ps(a, b, Q)[0] > 1 / 3) == (ps(a, b, Q)[1] > 0) for Q in (0.7, 1.4, 2.7) for a in (0.2, 0.9, 1.4, 2.6)
               for b in (0.3, 1.2, 2.7) if max(a, b) < 1 + Q)
    both, drawn = 0, 0                                        # drawn to the walls' crossing AND kept by our plane?
    for Q in (1.1, 1.4, 1.9, 2.6, 3.6):
        top = 2 * math.sqrt(Q)
        for m1, m2 in itertools.combinations_with_replacement(np.linspace(0.05, top - 0.02, 7), 2):
            if ps(m1, m2, Q)[0] > 1 / 3:
                drawn += 1; both += hold(m1, m2, Q)[1] > 0
    return max(map(abs, out)) < 1e-6 and lines < 0 and rule and both == 0 and drawn > 5, "dust is pushed off at "\
        "c^2/reach, a light gas not at all, lines are drawn in; a holder is drawn in if Q > 1 + 2 q1 q2; 760's own "\
        "coin has P/S = %.2f; of %d coins drawn to the crossing our plane keeps %d" % (
            ps(0.655, 1.655, 1.01)[0], drawn, both)


def w9(mut):
    sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); I = np.eye(2); G = []
    kr = lambda *m: m[0] if len(m) == 1 else np.kron(m[0], kr(*m[1:]))
    for k in range(5):
        G += [kr(*([sz] * k + [s] + [I] * (4 - k))) for s in (sx, sy)]
    G.append(kr(sz, sz, sz, sz, sz)); n = len(G)
    ok = n == 11 and all(np.allclose(G[i] @ G[j] + G[j] @ G[i], 2 * (i == j) * np.eye(32)) for i in range(n)
                         for j in range(i, n))
    al, be = G[:7], G[7:]; P = np.eye(32)
    for i in range(4):
        P = P @ (np.eye(32) + 1j * al[3 + i] @ be[i]) / 2 if not (mut and i == 3) else P
    v, U = np.linalg.eigh(P); Z = U[:, v > 0.5]; s = [Z.conj().T @ a @ Z for a in al[:3]]
    hand = s[0] @ s[1] @ s[2] * -1j
    one = Z.shape[1] == 2 and np.allclose(hand, np.trace(hand) / Z.shape[1] * np.eye(Z.shape[1]))
    # size: int d4 Omega^-2N is finite iff 2N > 4; the mass terms N d ln Omega are curl-free, so one factor does it
    tail = lambda N: 2 * N - 4
    return ok and one and tail(2.1) > 0 > tail(1.9), "11 matrices need 32 rows, two 8D fermions; %d states are held, "\
        "all of one hand; held if N > 2" % Z.shape[1]


def w10(mut):
    num = lambda k: 2 / (k - 1); w4 = num(6) * num(5) * num(4) * num(3)                   # z and three walls, Omega^-6
    w3_ = num(6) * num(5) * num(4) if not mut else num(6) * num(5)      # z, two walls; the ring gives L
    gam = lambda n: 1 / (n + 1); y = np.linspace(0, 2 * np.pi, 400, endpoint=False); worst = -9
    for s in range(20):
        rng = np.random.default_rng(s)
        O = 3 + sum(rng.normal() / k * np.cos(k * y + rng.uniform(0, 6)) for k in (1, 2, 3))
        worst = max(worst, float((np.roll(O, 1) + np.roll(O, -1) - 2 * O).min()))
    ok = abs(w4 - 2 / 15) < 1e-12 and abs(w3_ - 2 / 15) < 1e-12 and gam(1) == 0.5 and worst < 0
    return ok, "G = G8 15/(2 ell a^2 L)"\
        ": the ring's length stands for a wall's reach; gamma = 1/2; no closed way has kinks of one sign only"


def w11(mut):
    miss = []
    for (rh, l), a in itertools.product(ENDS, (A1, A6)):
        am = a * rh / RH; Lam = 21 * (1 / l ** 2 + 3 / am ** 2)
        miss.append(abs(math.sqrt((63 if not mut else 21) / Lam) / am - 1))
        miss[-1] = max(miss[-1], (am / l) ** 2 / 6)
    return max(miss) < 1e-13, "reach = sqrt(63/|constant|), off by (reach/ell)^2/6 = %.0e at most" % max(
        (A6 * r / RH / l) ** 2 / 6 for r, l in ENDS)


def w12(mut):
    MP, As, r = 2.435e18, 2.1e-9, 0.035; H = math.pi * MP * math.sqrt(As * r / 2)
    deg = math.degrees(0.7 * H / (2 * math.pi * MP))
    if mut:
        deg *= 1e5
    late = [math.degrees(0.7 * 1.973e-16 / l / (2 * math.pi * MP)) for _, l in ENDS]       # rate c/ell, in GeV
    return deg < 1e-3, "at the fastest early growth the sky allows (%.1e GeV) %.1e of a degree, %.0e of what is "\
        "needed in loudness; at the rate c/ell %.0e to %.0e" % (H, deg, deg ** 2, late[1], late[0])


def w13(mut):
    """printed laws (hep-th/9911083, eq. 3 and 41) need Laplace_H ln|grad Omega|^2 = D - 2 = 4 in six dimensions"""
    F = lambda y: np.log(2 * np.cosh(y)); h = 1e-3; got = []
    d = lambda g, i, y: (g(*(y + h * np.eye(2)[i])) - g(*(y - h * np.eye(2)[i]))) / (2 * h)
    Om = lambda u, v: 1 + F(u) + F(v); F1 = lambda y: np.tanh(y); F2 = lambda y: 1 / np.cosh(y) ** 2
    ln = lambda u, v: math.log(F1(u) ** 2 + F1(v) ** 2); a = lambda u, v: math.sqrt(F2(v) / F2(u))
    for y in (np.array([0.3, 0.5]), np.array([0.8, 0.4]), np.array([1.2, 1.1]), np.array([0.6, 1.6])):
        lap = d(lambda u, v: a(u, v) * d(ln, 0, np.array([u, v])), 0, y) + d(
            lambda u, v: d(ln, 1, np.array([u, v])) / a(u, v), 1, y)
        got.append(lap * Om(*y) / (4 * math.sqrt(F2(y[0]) * F2(y[1]))))
    return max(got) - min(got) > (0.5 if not mut else 50), "it should be 4 at every place; it is %s" % ", ".join(
        "%.1f" % g for g in got)


def w14(mut):
    yr = 3.156e7; need = 1e28 * yr; out = []
    for (rh, l), a in itertools.product(ENDS, (A1, A6)):
        x = 0.511e6 * a * rh / RH / 1.973e-7; rate = 0.511e6 / 6.582e-16
        out.append((3 + math.log(1 / (need * rate)) / math.log(x)) / 2 if not mut else 0.0)
    one = lambda N: 2 * N - 1                                # one wall: the exponent READ in hep-th/0006046, p. 11
    return 3.5 < min(out) and max(out) < 4.5 and one(1) == 1, "an electron made of bulk matter stays 10^28 years if N "\
        "is over %.1f to %.1f" % (min(out), max(out))


CHECKS = [("W%d" % (i + 1), f) for i, f in enumerate((w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14))]


def main():
    if "--mutants" in sys.argv:
        got = []
        for n, f in CHECKS:
            try:
                got.append((n, not f(True)[0]))
            except (ValueError, ZeroDivisionError, FloatingPointError) as e:
                got.append((n, True)); print(n, "breaks:", e)
        print("\n".join("%-4s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("%d/%d mutants caught" % (sum(c for _, c in got), len(got))); return 0 if all(c for _, c in got) else 1
    res = [(n,) + f(False) for n, f in CHECKS]
    for n, ok, note in res:
        print("%-5s %-4s %s" % ("ok" if ok else "FAIL", n, note))
    print("walls: %d/%d" % (sum(bool(r[1]) for r in res), len(res))); return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    np.seterr(all="ignore"); sys.exit(main())
