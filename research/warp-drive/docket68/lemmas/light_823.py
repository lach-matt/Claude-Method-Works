#!/usr/bin/env python3
"""light_823.py: what the light within the bulk is (item 823).  Beside LIGHT-823.md.  Own code.

638's bulk at rest: g = Om^-2 (eta4 + dy^2), Om = 1 + |z|/l + (|w1| + |w2| + |w3|)/a, four hidden ways, D = 8.
Unrest = ground motion: half a quantum, h-bar omega/2, in each wave.  Grain = l8 = (h-bar G8/c^3)^(1/6).
  exact (by hand and tried in numbers, or in fractions)   T1 to T6 T9 T11 T12 T14 T18, and T13 but for its share
  computed   T7 T8 T13 T15 T17 T20 T21      estimate   T10 T16 T19 and wherever a sum is stopped by hand
  READ in the record: l 0.667 nm to 10.607 um; walls' reach a = 1.53 to 6 l5; r_h; r < 0.033 (LITERATURE-753);
  the heavy field's mass^4 = push/2 at strength one (HEAVY-659, STEP-662); no start hotter than 10 TeV (BORN-675);
  heat of the bulk 9.2e-14, 7.3e-16 K (CHECK-805).  Recalled: 2.1e-9 for the lumps of matter; 3.2e20 eV, the strongest
  cosmic ray; the factor 3x/2 of fast growth on a plane; -571/45 and -23/113400, print's own numbers for T10.
  Assumed: Einstein's law, thin sheets, gravity quantum.  Nothing is summed through a last edge (484).
Usage: --selftest (one line a check), --mutants (one a check, every one must fail), --table (amounts).
"""
import math
import sys
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import jv, yv

C, G, HB, EV, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 1.380649e-23
HC = HB * C
LP2 = HB * G / C ** 3
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.1e-16)
WALL = (1.53, 6.0)
EUV = (10e-9, 121e-9)
GEV = 1e9 * EV


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def l5(l):
    return (LP2 * l) ** (1 / 3)


def grain(l, q):
    a = q * l5(l)
    return (LP2 * 2 * l * a ** 3 / 15) ** (1 / 6), a


def sphere(d):                                                  # size of the unit sphere in d ways to run
    return 2 * math.pi ** (d / 2) / math.gamma(d / 2)


def unrest(d, ways, k):                                         # weight of the unrest up to wave number k, in h-bar c
    return ways * sphere(d) * k ** (d + 1) / (2 * (2 * math.pi) ** d * (d + 1))


def boost(k, y):                                                # k = (omega, k1..kd), speed tanh y along 1
    o = k.copy()
    o[0], o[1] = math.cosh(y) * k[0] - math.sinh(y) * k[1], math.cosh(y) * k[1] - math.sinh(y) * k[0]
    return o


def t1(m=0):
    """one spectrum only is alike at every speed: energy as omega^3 in four dimensions, omega^7 in eight"""
    rng, res = np.random.default_rng(1), []
    for d in (3, 7):
        ps = []
        for _ in range(6):
            v, y = rng.normal(size=d), rng.uniform(.3, 2)
            on = lambda q: np.concatenate([[np.linalg.norm(q)], q])
            f = lambda q: boost(on(q), y)[1:]
            J = np.array([(f(v + 1e-6 * e) - f(v - 1e-6 * e)) / 2e-6 for e in np.eye(d)])
            D = boost(on(v), y)[0] / on(v)[0]                   # colour seen by the one who moves, over ours
            # energy in d^dk is u d omega d Omega, u = omega^p; number of waves is kept, so energy goes as D
            ps.append(d - 1 + (0 if m else 1) * math.log(abs(np.linalg.det(J))) / math.log(D))
        res.append((min(ps), max(ps)))
    ok = near(res[0][0], 3, 1e-5) and near(res[0][1], 3, 1e-5) and near(res[1][0], 7, 1e-5) and near(res[1][1], 7, 1e-5)
    return ok, "power %.4f in four, %.4f in eight dimensions, whichever way and speed" % (res[0][0], res[1][0])


def t2(m=0):
    """its size: h-bar omega^3/(2 pi^2 c^3) for light, h-bar omega^7/(12 pi^4 c^7) for gravity's 20 ways"""
    a = 2 * sphere(3) / (2 * (2 * math.pi) ** 3)
    b = (20 if not m else 8) * sphere(7) / (2 * (2 * math.pi) ** 7)
    tot = unrest(7, 20, math.pi)                                # stopped at half a wave a grain, h-bar c/l8^8
    ok = near(a, 1 / (2 * math.pi ** 2)) and near(b, 1 / (12 * math.pi ** 4)) and near(tot, math.pi ** 4 / 96)
    return ok, "%.5f, %.3e; whole to half a wave a grain pi^4/96 = %.3f, to one radian a grain %.2e h-bar c/l8^8" \
        % (a, b, tot, unrest(7, 20, 1))


def t3(m=0):
    """real light on top of the unrest always shows who moves: its weight is g^2(1 + v^2/7) times as much for them"""
    y, d = math.atanh(.6), 7
    n = lambda w: 1 / math.expm1(w)                             # any crowd; warm light taken
    # by the one who moves: sum over directions of the crowd's own colours, omega' = omega g(1 - v cos)
    ang = quad(lambda t: math.sin(t) ** (d - 2) * (math.cosh(y) - math.sinh(y) * math.cos(t)) ** 2, 0, math.pi)[0] \
        / quad(lambda t: math.sin(t) ** (d - 2), 0, math.pi)[0]
    en = quad(lambda w: w ** d * n(w), 0, 60)[0]
    want = 1.5625 * (1 + .36 / d)
    top = [quad(lambda w: w ** d * 1e-6, 0, k)[0] for k in (10, 100)]   # the same few quanta in every wave: no end
    ok = near(ang if not m else 1., want) and en > 0 and near(top[1] / top[0], 1e8)
    return ok, "at 0.6 c a crowd weighs %.3f times as much; the same share of a quantum in every wave has no end" % ang


def t4(m=0):
    """a plain stop at the grain: push 1/7 of the weight, so weight + push is 8/7 of it and light comes out unlike"""
    y, d = 1.0, 7
    ch, sh = math.cosh(y), math.sinh(y)
    # moving, the stop lies at k(cos) = K/(g(1 + v cos)); the unrest below it is the same as ever
    num = quad(lambda t: math.sin(t) ** (d - 2) * (ch + sh * math.cos(t)) ** (-(d + 1)), 0, math.pi)[0]
    ratio = num / quad(lambda t: math.sin(t) ** (d - 2), 0, math.pi)[0]
    push = (1 / d if not m else -1.)
    seen = ch * ch + sh * sh * push                             # by the law for weight and push
    span = [8 * math.pi * (1 + push) * unrest(7, 20, math.pi) * (q * l5(1.) / grain(1., q)[0]) ** 2 for q in WALL]
    return near(ratio, seen, 1e-6) and span[0] > 50, \
        "at rapidity 1 the stopped unrest weighs %.3f = %.3f times; ln(light) would shift by %.0f to %.0f over a" \
        " wall's reach" % (ratio, seen, *span)


def t5(m=0):
    """a cloud of grains, so many a piece of space and time, marks no speed; a regular grid of them does"""
    rng = np.random.default_rng(3)
    out = []
    for y, tries in ((0., 1500), (2., 400)):
        ch, sh = math.cosh(y), math.sinh(y)
        L = 6 * (ch + sh)                                       # far enough to hold the box 6 by 6 of the one who moves
        ax = np.arange(-int(L) - 2, int(L) + 3)
        grid = np.stack(np.meshgrid(ax, ax), -1).reshape(-1, 2)
        cl, gr = [], []
        for _ in range(tries):
            q = grid + rng.uniform(0, 1, 2)
            p = rng.uniform(-L, L, (rng.poisson((2 * L) ** 2), 2)) if not m else q
            for pts, lst in ((p, cl), (q, gr)):
                T, X = ch * pts[:, 0] - sh * pts[:, 1], ch * pts[:, 1] - sh * pts[:, 0]
                lst.append(((abs(T) < 3) & (abs(X) < 3)).sum())
        out.append((np.mean(cl), np.var(cl), np.mean(gr), np.var(gr)))
    a, b = out
    p, q = (np.concatenate([[np.linalg.norm(v)], v]) for v in rng.normal(size=(2, 7)))
    joint = lambda p, q: (p[0] + q[0]) ** 2 - ((p + q)[1:] ** 2).sum()      # two waves' joint energy, squared
    ok = near(joint(p, q), joint(boost(p, 1.7), boost(q, 1.7)), 1e-9) \
        and near(a[0], 36, .02) and near(b[0], 36, .04) and near(a[1], 36, .15) and near(b[1], 36, .25) \
        and abs(b[3] - a[3]) > 1
    return ok, "box of 36: cloud %.1f +- %.1f at rest, %.1f +- %.1f moving; grid's spread %.1f, %.1f" \
        % (a[0], a[1] ** .5, b[0], b[1] ** .5, a[3] ** .5, b[3] ** .5)


def slope(f, x, h=1e-3):
    """first slopes of f at x, d_i f as row i, by differences of fourth order"""
    return np.array([(8 * (f(x + e) - f(x - e)) - f(x + 2 * e) + f(x - 2 * e)) / (12 * h) for e in np.eye(len(x)) * h])


def ricci(metric, X, h=1e-3):
    """Ricci of any metric at a point; metric(X) -> D x D"""
    def gam(x):
        gi, dg = np.linalg.inv(metric(x)), slope(metric, x, h)  # dg[c, a, b]
        low = (np.einsum('cab->abc', dg) + np.einsum('bac->abc', dg) - dg) / 2
        return np.einsum('ad,dbc->abc', gi, low)
    Ga, dG = gam(X), slope(gam, X, h)                               # dG[e, a, b, c]
    return np.einsum('aabc->bc', dG) - np.einsum('caab->bc', dG) + np.einsum('aad,dbc->bc', Ga, Ga) \
        - np.einsum('acd,dab->bc', Ga, Ga)


def t6(m=0):
    """a field that ignores size has omega^7 in the bent bulk too, at every depth, sheets and all: no trace of Om"""
    k = np.array([.3, .5, .2, .4])
    q = np.array([.7, -.4, .5, .3])                             # any shape of Om will do, so sheets too
    Om = lambda y: 1 + k @ y + .15 * (y @ y)
    met = lambda X: np.diag([-1.] + [1.] * 7) / Om(X[4:]) ** 2
    X = np.array([.1, .2, 0, 0, .3, .1, .2, .15])
    R = float(np.einsum('ab,ab->', np.linalg.inv(met(X)), ricci(met, X)))
    y = X[4:]
    lap, gr = .3 * 4, k + .3 * y
    want = 14 * Om(y) * lap - 56 * gr @ gr
    chi = lambda y: math.cos(q @ y)                             # its own wave in flat space, mass^2 q.q
    phi = lambda y: Om(y) ** 3 * chi(y)
    div = np.trace(slope(lambda y: Om(y) ** -6 * slope(phi, y), y))
    xi = 3 / 14 if not m else 0.
    lhs = Om(y) ** 8 * div - xi * R * phi(y)                    # (box - xi R) phi without our own four's part
    rhs = -Om(y) ** 5 * (q @ q) * chi(y)
    return near(R, want, 1e-5) and near(lhs, rhs, 1e-5), "bend %.4f = %.4f; its law is flat space's: %.6f = %.6f" \
        % (R, want, lhs, rhs)


def held_free(w, m=0):                                          # gravity at our plane, five dimensions, l = 1
    f = lambda t: w * w * math.sin(t) ** 2 / math.cos(t) / sum(b(1, w * math.cos(t)) ** 2 for b in (jv, yv))
    return (w * w if not m else 0.), 2 / math.pi ** 2 * quad(f, 0, math.pi / 2, limit=400)[0]


def t7(m=0):
    """gravity's own unrest at our plane: cube for waves longer than l, then fourth power; where the two meet"""
    lg = lambda w: math.log(w * sum(held_free(w, m)))
    sl = lambda w: (lg(w * 1.001) - lg(w / 1.001)) / (2 * math.log(1.001))
    x = brentq(lambda w: held_free(w)[0] - held_free(w)[1], .5, 20)
    s = [sl(w) for w in (.01, 3.3, 300.)]
    ok = near(s[0], 3, 1e-3) and near(s[2], 4, 1e-2) and 3.3 < s[1] < 3.6 and near(x, 4.861, 1e-3)
    return ok, "powers %.3f, %.3f, %.3f; held and free alike at omega l/c = %.3f, a wave of %.3f l" \
        % (*s, x, 2 * math.pi / x)


def t8(m=0):
    """the bulk's measure (L2, L4) and where the weight sits"""
    r = [grain(l, q) for l in ELL for q in WALL]
    g8 = [x[0] for x in r]
    e = [HC / x / GEV for x in g8]
    room = [x[1] / x[0] for x in r]                             # a wall's reach in grains
    half = 1 - 2 ** (-1 / (8 if not m else 4))
    lam = [2 * math.pi * l for l in ELL]
    k = [2 * math.pi / x for x in EUV]
    # held wave's unrest in the band at our place against all of it, stopped at half a wave a grain
    sh = [15 / (2 * l * (q * l5(l)) ** 3) * unrest(3, 2, k[0]) / (unrest(7, 20, math.pi) / grain(l, q)[0] ** 8)
          for l in ELL for q in WALL]
    ok = near(g8[0], 4.94e-27, .01) and near(g8[3], 2.46e-25, .01) and near(e[0], 4e10, .01) and near(half, .083, .01) \
        and near(lam[0], 4.19e-9, .01) and near(room[0], 1.73, .01)
    return ok, "l8 %.1e-%.1e m, %.1e-%.1e s, %.1e-%.1e GeV; a = %.2f-%.2f grains; half the weight in the last " \
        "%.1f in 100; EUV's share %.0e to %.0e; 2 pi l %.2g to %.2g m" \
        % (g8[0], g8[3], g8[0] / C, g8[3] / C, e[0], e[3], room[0],
                                                              room[1], 100 * half, min(sh), max(sh), *lam)


def rate(d, s, nu):
    """one round of a field of spin s in a bent bulk of d + 1 dimensions, d odd: its count per l^(d+1), a fraction of
    1/pi^2 (d = 3) or 1/pi^4 (d = 7).  nu: how it falls off.  The sum over waves is ended by no cut (zeta function)."""
    P = [F(0), F(1)]                                            # polynomial in u, times u
    mul = lambda P, c: [(P[i - 2] if i > 1 else 0) + c * (P[i] if i < len(P) else 0) for i in range(len(P) + 2)]
    P = mul(P, F(2 * s + d - 2, 2) ** 2)
    for j in range(1, d - 3, 2):
        P = mul(P, F(j, 2) ** 2)
    B = {2: F(1, 6), 4: F(1, 30), 6: F(1, 42), 8: F(1, 30)}
    tot = F(0)
    for n, c in enumerate(P):
        if n % 2 and c:
            p = n + 1
            tot += c * (F((-1) ** (p // 2)) * F(nu) ** p / p - (1 - F(1, 2 ** (p - 1))) * B[p] / p)
    ways = F((2 * s + d - 2) * math.factorial(s + d - 3), math.factorial(d - 2) * math.factorial(s))
    return ways * tot * {3: F(1, 8), 7: F(1, 768)}[d]


def t9(m=0):
    """what of the unrest needs no stop at all, so is alike at every speed: exact in the empty bent bulk"""
    g = 1 if not m else -1
    grav = lambda d: rate(d, 2, F(d, 2)) - g * rate(d, 1, F(d + 2, 2))
    plain4, plain8 = rate(3, 0, F(1, 2)) * F(4, 3), rate(7, 0, F(1, 2)) * F(32, 105)
    four = grav(3) * F(4, 3)
    allspins = [rate(7, s, F(2 * s + 3, 2)) - (rate(7, s - 1, F(2 * s + 5, 2)) if s else 0) for s in range(7)]
    # by how the count changes with the bend: any term of fourth power in the bend, put in by hand, drops out of it
    # as a polynomial in s + 2 it is even and nought at 0 and 1, so the sum over all spins is nought (known in print)
    xs = [s + 2 for s in range(7)]
    V = [[F(x) ** (2 * j) for j in range(7)] for x in xs]
    co = solve(V, allspins)
    x8 = sum(c * F(9) ** (2 * j) for j, c in enumerate(co))
    even = x8 == rate(7, 7, F(17, 2)) - rate(7, 6, F(19, 2)) and co[0] == 0 and sum(co) == 0
    w = [float(abs(x)) / math.pi ** 4 / 8 for x in (rate(7, 0, F(1, 2)), grav(7))]    # weight, h-bar c/L^8
    share = [[v * 8 * math.pi / 21 * (grain(1., q)[0] / (q * l5(1.) / 3 ** .5)) ** 6 for q in WALL] for v in w]
    # weight = -count/(D l^D): in four dimensions 1/(960 pi^2 l^4), above nought, print's own (recalled)
    ok = plain4 == F(-1, 180) and plain8 == F(-23, 113400) and four == F(-571, 90) and even \
        and -rate(3, 0, F(1, 2)) / 4 == F(1, 960) and rate(7, 0, F(1, 2)) < 0 and grav(7) < 0
    return ok, "print met: %s, %s, %s; gravity (%s)/pi^4; both above nought; of the bulk's constant: plain field " \
        "%.0e-%.0e, gravity %.3f-%.2f" % (plain4, four, plain8, grav(7), *share[0][::-1], *share[1][::-1])


def solve(A, b):
    n = len(b)
    M = [r[:] + [v] for r, v in zip(A, b)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0)
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]


def t10(m=0):
    """the plainest count, a stop by hand, against what holds the bulk: right size, by the choice of the stop"""
    con = [63 / (8 * math.pi) * (grain(1., q)[0] / (q * l5(1.))) ** 2 for q in WALL]
    stop = [(c / unrest(7, 20 if not m else 1, 1.)) ** (1 / 8) / math.pi for c in con]
    many = [(c / unrest(7, 28, 1.)) ** (1 / 8) / math.pi for c in con]
    shake = math.sqrt(16 * math.pi * sphere(7) * math.pi ** 6 / 6 / (2 * (2 * math.pi) ** 7))
    ok = near(con[0], .837, .01) and near(con[1], .213, .01) and .8 < stop[1] < stop[0] < 1
    return ok, "constant -%.2f to -%.2f h-bar c/l8^8: gravity has its size, not its sign, if stopped at %.2f-%.2f of " \
        "half a wave a grain, 28 kinds at %.2f-%.2f; there each way shakes space by %.1f" \
        % (*con[::-1], *stop[::-1], *many[::-1], shake)


def ways(D, hidden):
    """gravity's free ways to swing in D dimensions for one wave: transverse, no trace, less the free choices; sorted by
    how they turn.  hidden: 0 = runs along us only, 1 = at rest to us, all its motion hidden"""
    eta = np.diag([-1.] + [1.] * (D - 1))
    p = np.zeros(D)
    p[0], p[4 if hidden else 3] = 1, 1
    pl = eta @ p
    idx = [(i, j) for i in range(D) for j in range(i, D)]

    def mat(v):
        h = np.zeros((D, D))
        for c, (i, j) in zip(v, idx):
            h[i, j] = h[j, i] = c
        return h
    vec = lambda h: np.array([h[i, j] for i, j in idx])
    rows = np.array([np.concatenate([mat(e) @ (eta @ pl), [np.trace(eta @ mat(e))]]) for e in np.eye(len(idx))]).T
    null = np.linalg.svd(rows)[2][np.linalg.matrix_rank(rows, 1e-9):].T
    xis = np.linalg.svd(np.array([p]))[2][1:]                   # free choices that keep the rules: p.xi = 0
    pure = np.array([vec(np.outer(pl, x) + np.outer(x, pl)) for x in xis]).T
    Q = np.linalg.qr(pure)[0][:, :np.linalg.matrix_rank(pure, 1e-9)]
    U, s, _ = np.linalg.svd(null - Q @ (Q.T @ null), full_matrices=False)
    U = U[:, s > 1e-9]

    def turn(i, j):
        J = np.zeros((D, D))
        J[i, j], J[j, i] = 1, -1
        return U.T @ np.array([(lambda h: vec(J @ h - h @ J))(mat(U[:, c])) for c in range(U.shape[1])]).T
    if not hidden:
        lam = np.round(np.abs(np.linalg.eigvals(turn(1, 2)).imag), 6)
    else:
        lam = np.round(np.linalg.eigvals(-sum(turn(*q) @ turn(*q) for q in ((1, 2), (1, 3), (2, 3)))).real, 6)
    return U.shape[1], [int((lam == v).sum()) for v in ((2, 1, 0) if not hidden else (6, 2, 0))]


def t11(m=0):
    """count of gravity's ways: 2 + 8 + 10 along us only; 5 + 9 + 6 with hidden motion; five dimensions 2 + 2 + 1, 5"""
    r = [ways(8, 0), ways(8, 1 if not m else 0), ways(5, 0), ways(5, 1)]
    ok = r == [(20, [2, 8, 10]), (20, [5, 9, 6]), (5, [2, 2, 1]), (5, [5, 0, 0])]
    return ok, "eight: %s, %s; five: %s, %s (spin 2, 1, 0)" % tuple(x[1] for x in r)


def t12(m=0):
    """gravity's twist, its spin-one part, obeys light's own law, Maxwell's, with a strength that goes as Om^6"""
    k = np.array([.3, .5, .2, .4])
    Om = lambda y: 1 + k @ y
    w, q = .9, .4
    H = lambda y: np.array([math.sin(y[1] + .3 * y[2]), y[0] * y[3], math.cos(y[0] - y[2]), .5 * y[1] ** 2])
    A = lambda X: math.cos(q * X[1] - w * X[0] + .3)
    e = 1e-3

    def met(X, s):
        g = np.diag([-1.] + [1.] * 7)
        g[2, 4:] = g[4:, 2] = s * e * A(X) * H(X[4:])
        return g / Om(X[4:]) ** 2
    X = np.array([.1, .2, 0, 0, .3, .1, .2, .15])
    Ri = [ricci(lambda x, s=s: met(x, s), X, 4e-3) for s in (1, -1)]
    left = (Ri[0][2, 4:] - Ri[1][2, 4:]) / (2 * e) + 7 * (k @ k) * A(X) * H(X[4:]) / Om(X[4:]) ** 2
    y, p = X[4:], (6 if not m else 4)
    fld = lambda y: (lambda d: (d - d.T) * Om(y) ** -p)(slope(H, y))    # strength of twist, d_j H_i - d_i H_j
    cur = np.einsum('jji->i', slope(fld, y)) * Om(y) ** p
    right = -.5 * A(X) * ((w * w - q * q) * H(y) + cur)
    return bool(np.allclose(left, right, atol=2e-6)), "eight dimensions, four parts: %s = %s" \
        % (np.round(left, 5).tolist(), np.round(right, 5).tolist())


def t13(m=0):
    """no wave of the twist is held anywhere; sheets push it off; its share at our place with two walls"""
    # rest mass nought: H = slope of chi, div(Om^-6 slope chi) = 0, chi = r^s far off: s(s - 4) = n >= 0, so s >= 4
    s0 = [2 + math.sqrt(4 + n) if not m else 2 - math.sqrt(4 + n) for n in (0, 1, 5)]
    held = [2 * s - 2 - 6 + 4 < 0 for s in s0]                  # would its weight have an end?
    g = lambda t: math.cos(t) + math.sin(t)
    end = lambda L: solve_ivp(lambda t, y: [y[1] / g(t) ** 4, -L * g(t) ** 4 * y[0]], (0, math.pi / 2), [0, 1],
                              rtol=1e-10, atol=1e-12).y[1, -1]
    s = -2 + math.sqrt(4 + brentq(end, .1, 4))
    at = HC / (12.1 * EV)
    small = [(WALL[i] * l5(l) / at) ** (2 + 2 * s) for i, l in enumerate(ELL)]
    # twist: psi = Om^2 Phi, hill lap(Om^2)/Om^2; gravity's held wave: lap(Om^-2)/Om^-2.  Across a thin smooth sheet:
    sheet = [quad(lambda t: p * (p - 1) * (t / R(t)) ** 2 / O(t) ** 2 + p * e * e / R(t) ** 3 / O(t), -.02, .02,
                  points=[0], limit=200)[0] for e in (1e-4,) for R in (lambda t: math.hypot(t, e),)
             for O in (lambda t: 1 + R(t),) for p in (2, -2)]
    floor = [HC / (q * l5(l)) / GEV for l, q in ((ELL[1], WALL[1]), (ELL[0], WALL[0]))]
    return not any(held) and near(s, .194, .01) and sheet[0] > 3.8 and sheet[1] < -3.5, \
        "far off it grows as r^%.0f or faster: not held; a sheet's part %+.1f, for gravity's held wave %+.1f; two " \
        "walls: share (m a)^%.2f, %.0e, %.0e at 12 eV; h-bar c/a %.0e to %.0e GeV" \
        % (s0[0], *sheet, 2 + 2 * s, *small, *floor)


def t14(m=0):
    """what moves the twist: motion across our plane.  Held light and lines have none; held matter nought on the mean"""
    rng = np.random.default_rng(5)
    f = np.zeros((8, 8))                                        # light held to our plane: alike all through it
    b = rng.normal(size=(4, 4))
    f[:4, :4] = b - b.T
    eta = np.diag([-1.] + [1.] * 7)
    T = f @ eta @ f.T - eta * np.einsum('ab,cd,ac,bd->', f, f, eta, eta) / 4
    x = np.linspace(0, 2 * math.pi, 4001)[:-1]
    right, left = lambda a, t: a * np.sin(x - t), lambda b, t: b * np.sin(x + t)
    run = lambda a, b: -np.mean([np.mean((right(a, t) - left(b, t)) * (right(a, t) + left(b, t)))
                                 for t in np.linspace(0, 2 * math.pi, 41)[:-1]])   # energy's flow across
    one, both = run(1, 0), run(1, 1 if not m else .5)
    return np.abs(T[:4, 4:]).max() < 1e-12 and abs(both) < 1e-12 and near(abs(one), .5, 1e-6), \
        "held light, lines and all: %.0e; hidden motion one way %.2f, both ways %.0e" \
        % (np.abs(T[:4, 4:]).max(), one, both)


def t15(m=0):
    """extreme ultraviolet: which l puts a mark of the depth there, and how deep our clocks read the grain so"""
    a = [x / (2 * math.pi) * 1e9 for x in EUV]
    x = 2 * math.pi / 4.861
    b = [q / x * 1e9 for q in EUV]
    glow = [q / (2 * math.pi) * 1e9 for q in (153e-9, 236e-9)]
    gr = [grain(l, q)[0] for l in ELL for q in WALL]
    dep = [math.log(q / (2 * r)) if not m else math.log(q / l) for q in EUV for r, l in zip(gr, (*ELL, *ELL))]
    rd = [2 * math.pi * r / 1.03 for r in RH]
    ok = near(a[0], 1.59, .01) and near(a[1], 19.3, .01) and 37 < min(dep) and max(dep) < 45
    return ok, "2 pi l: %.2f-%.1f nm; where depth shows, %.2f l: %.1f-%.0f nm; glow %.0f, %.0f nm; grain reads EUV " \
        "%.1f to %.1f l down; README's %.1e, %.1e m" % (*a, x, *b, *glow, min(dep), max(dep), *rd)


def t16(m=0):
    """the one extreme-ultraviolet wave of gravity an atom can give: hydrogen's third shell to its first"""
    e = 13.605693 * 8 / 9 * .999456 * EV
    om = e / HB
    I = 8 / (81 * math.sqrt(30)) * 720 * .75 ** (7 if not m else 5)     # r^2 between the two shells
    ga = 2 * G * om ** 5 / (5 * HB * C ** 5) * I ** 2 * 2 / 15 * (9.10938e-31 * 5.29177e-11 ** 2) ** 2
    extra = [(lambda h: h[1] / h[0])(held_free(om * l / C)) for l in (1.59e-9, 19.3e-9)]
    star = [(3e7 * EV * l5(l) / HC) ** 3 for l in (1.59e-9, ELL[1])]     # an exploding star, 30 MeV: share of one knock
    return near(ga, 5.7e-40, .01), "%.2f eV, %.1f nm: %.2e a second, once in %.0e years; the depth adds %.1e, %.2f " \
        "of it; in an exploding star %.0e, %.0e a knock" \
        % (e / EV, 2 * math.pi * C / om * 1e9, ga, 1 / ga / 3.156e7, *extra, *star)


def t17(m=0):
    """the bulk's own relic light: unrest made real by growth.  Its strength is (24/pi)(l5 H/c)^3; its waves today"""
    MP2 = 1 / (8 * math.pi * LP2)                               # 1/m^2
    top = .033 * 2.1e-9
    loud = lambda x: 1 / (math.sqrt(1 + x * x) - x * x * math.asinh(1 / x))     # recalled; 1 slow, 3x/2 fast
    out = []
    for l in ELL:
        H = (top * math.pi * (1 / 24 if not m else 1)) ** (1 / 3) / l5(l)      # 1/m, fast growth, H l >> 1
        same = 2 * H ** 2 / (math.pi ** 2 * MP2) * 1.5 * H * l
        rho = 6 * MP2 * H / l                                   # 1/m^4, the plane's own law when fast
        T = (rho / (math.pi ** 2 / 30 * 106.75)) ** .25         # heat if it all turns to heat at once
        T0 = 2.7255 * KB / HC
        k = H * T0 / T * (3.91 / 106.75) ** (1 / 3)
        out.append((H * HC / GEV, rho ** .25 * HC / GEV, 2 * math.pi / k, same / top, H * l))
    cold = []
    for l in ELL:                                               # a start no hotter than 10 TeV (BORN-675)
        T = 1e4 * GEV / HC
        r = math.pi ** 2 / 30 * 106.75 * T ** 4
        H = math.sqrt(r / (3 * MP2) * (1 + r * l * l / (12 * MP2)))
        cold.append((2 * math.pi / (H * T0 / T * (3.91 / 106.75) ** (1 / 3)),
                     2 * H * H / math.pi ** 2 / MP2 * loud(H * l)))
    ok = near(loud(300.), 450, 1e-3) and near(loud(1e-3), 1, 1e-2) \
        and all(near(x[3], 1, 1e-6) and x[4] > 1e3 for x in out) \
        and near(out[1][1], 1.2e8, .05) and near(out[0][1], 3e9, .05)
    heat = [2 * math.pi * HC / (3.92 * KB * t) for t in (9.2e-14, 7.3e-16)]
    grainlight = 2 * math.pi / (T0 * (3.91 / 106.75) ** (1 / 3))
    return ok, "growth at most %.1e, %.1e GeV, energy %.1e, %.1e GeV, shortest wave now %.1f, %.1f m; start under " \
        "10 TeV: %.0e, %.0e m, strength %.0e, %.0e; the bulk's heat peaks near %.0e, %.0e m; what was as hot as its " \
        "own wave: %.3f m" \
        % (*(o[i] for i in range(3) for o in out), *(o[i] for i in range(2) for o in cold),
           *heat, grainlight)


def plates(d):                                                  # pull between two sheets, one way to swing, h-bar c/D^d
    return math.gamma((d + 1) / 2) * sum(n ** -(d + 1.) for n in range(1, 4000)) / (4 * math.pi) ** ((d + 1) / 2)


def t18(m=0):
    """on a ray of light: nought from what is alike at every speed; between sheets below nought, by the law of plates"""
    eta = np.diag([-1.] + [1.] * 7)
    T = -.37 * eta if not m else np.diag([.37] + [.37 / 7] * 7) # alike at every speed: only this form is left
    k = np.array([1, .6, 0, 0, .8, 0, 0, 0])
    on = float(k @ T @ k)
    known = near(2 * plates(3), math.pi ** 2 / 720, 1e-6)       # light between two mirrors, Casimir's own
    # weight + push straight across: E/A = -c/D^d, so rho + p = -(d + 1) c/D^(d + 1); times 8 pi l^(D-2) it is a bend
    eight, five = 8 * math.pi * 8 * 20 * plates(7), 8 * math.pi * 5 * 5 * plates(4)
    return abs(on) < 1e-12 and known, "unrest on a ray %.0e; squeezed to L: bend -%.3f (l8/L)^6/L^2 in eight, -%.2f " \
        "(l5/L)^3/L^2 in five" % (on, eight, five)


def t19(m=0):
    """what two sheets D apart feel from gravity's unrest (flat strip, five dimensions, both sheets mirrors)"""
    c = (5 if not m else 1) * plates(4)
    sig = lambda l: 3 * C ** 4 / (4 * math.pi * G * l * l)
    dark = 5.3e-10
    r = [(D, c * HC / D ** 4, c * HC / D ** 4 / sig(l), c * HC / D ** 4 / dark) for l, D in
         ((ELL[0], 3.8 * RH[0]), (ELL[1], 3.8 * RH[1]), (ELL[0], .35 * ELL[0]), (ELL[1], .35 * ELL[1]))]
    ok = near(c, .01231, .01) and r[0][2] < 1e-20 and r[3][3] > 1e3
    return ok, "-%.4f h-bar c/D^4; " % c + "; ".join("D %.1e m: %.0e J/m^3, %.0e of our push, %.0e dark energies" % x
                                                     for x in r)


def t20(m=0):
    """the strongest cosmic ray is shorter than a shortest wave at rest with us; what the far-ultraviolet glow asks"""
    ray = 2 * math.pi * HC / (3.2e20 * EV)
    st = [2 * grain(l, q)[0] for l in ELL for q in WALL]
    turn = 4 * math.pi * G * (1e-10 * 3.09e19) ** 2 / (4e-7 * math.pi * C ** 4) / (1 if not m else 1e-18)
    glow = 4 * math.pi * 6.9e-9 / C                             # J/m^3, 6.9 nW/m^2 sr (READ, LITLIGHT-823)
    need = glow / turn / 5.3e-10
    # a hidden light that is a field of its own: weight of its even wave, sum of s^3/(1 + s)^4, grows as a logarithm
    lg = [quad(lambda u: (math.exp(u) / (1 + math.exp(u))) ** 4, -30, x)[0] for x in (40, 80)]
    return ray < min(st) and need > 1e10 and near(lg[1] - lg[0], 40, 1e-6), \
        "wave %.1e m against %.1e to %.1e; glow from gravity's waves in the Galaxy's field: %.0e of them turn, %.0e " \
        "dark energies needed; own bulk light: weight %.1f, %.1f, no end" % (ray, min(st), max(st), turn, need, *lg)


def t21(m=0):
    """a wave of the bulk's own grain, shaken loose when our plane was as hot as its heavy field weighs: now"""
    T0 = 2.7255 * KB / HC * (3.91 / 106.75) ** (1 / 3)          # every known kind of matter counted
    heavy = lambda l: (3 * C ** 4 / (8 * math.pi * G * l * l) / HC) ** .25      # strength one, 1/m (HEAVY-659)
    grow = lambda l: heavy(l) / T0                              # how much the sky has stretched since
    now = lambda l, q, x: x * grain(l, q)[0] * grow(l)          # x = 2, half a wave a grain, or 2 pi, one radian
    r = [now(l, q, x) * 1e9 for l in ELL for q in WALL for x in (2, 2 * math.pi)]
    law = math.log(now(ELL[1], 2, 2) / now(ELL[0], 2, 2)) / math.log(ELL[1] / ELL[0])
    tev = [heavy(l) * HC / GEV / 1e3 for l in ELL]
    ten = [x * grain(l, q)[0] * 1e4 * GEV / HC / T0 * 1e9 for l, q, x in
           ((ELL[0], WALL[0], 2), (ELL[1], WALL[1], 2 * math.pi))]
    hard = [2 * math.pi / T0 / q for q in EUV[::-1]]
    ok = near(law, -1 / 6 if not m else 1 / 3, 1e-6) and near(tev[1], 8.9, .03) and near(tev[0], 1100, .05)
    return ok, "heat %.0f, %.1f TeV: now %.0f-%.0f, %.0f-%.0f nm, as l^%.3f; at 10 TeV %.1f-%.0f nm; the change was " \
        "slower than a grain's beat by %.0e, %.0e; to come as EUV: born %.1e-%.1e times harder than the heat" \
        % (*tev, r[0], r[3], r[4], r[7], law, *ten, *(1 / (heavy(l) * grain(l, 1.53)[0]) for l in ELL), *hard)


CHECKS = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    bad = 0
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
            if mode == '--table':
                print("      ", f.__doc__)
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mode == '--mutants' else "pass"))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
