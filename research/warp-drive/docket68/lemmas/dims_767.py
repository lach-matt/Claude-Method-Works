#!/usr/bin/env python3
"""dims_767.py -- item 767, dims: can gravity hold a throat open by itself, by more directions or by a scalar beside it?

Page: DIMS-767.md.  Own code throughout (the curvature too); nothing of the record or of another helper is imported.
Units: lengths in R0 (the empty throat's own radius) or r_h, weights in E, a clock is length/c, 8 pi G5 = 1 in S2.
The empty throat: S^n of radius r, one hidden direction y, x from 0 (our far end) to pi (theirs), k^2 = 2n/(n-1):
  ds2 = -cos kx (dt2 - dy2) - 2 sin kx dt dy + (sin x)^(-2/(n-1)) (dx2/((n-1)^2 sin^2 x) + dOmega_n).
EXACT: the forms of G1, G2; the turn of G3; G4, G5 (proof on the page, tried here), G6, G10, G11; B1; S1; S2's form; S6.
  G12 is one exact member of a family, its numbers computed.
DEDUCED: B2's use of heat for steadiness (print says it for S2; for S3 it is ours).
COMPUTED: every number.  ESTIMATE: S4.  READ in the record: sizes, masses, thicknesses (HEAVY-659, LIGHTLAW-665,
  MAGNET-754), the floors of the breath (AMOUNT-760).  READ in print: see the page.  RECALLED: the Sun's 4e4.
ASSUMED: round throats, flat hidden directions that can slide, one shake at a time and round.
Run: python3 dims_767.py [--selftest]      (about 20 s; with --selftest under a minute; numpy, scipy, mpmath, sympy)
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize, minimize_scalar

PI, E3 = math.pi, np.diag([-1., 1., -1.])


# ---------------------------------------------------------------- own curvature, by differences at 30 digits
def curvature(g, x, h, act):
    n = len(x)

    def at(*d):
        y = list(x)
        for i, s in d:
            y[i] += s * h
        return g(y)
    g0 = g(list(x))
    gi, Z = g0**-1, mp.zeros(n)
    d1, d2 = [Z] * n, [[Z] * n for _ in range(n)]
    P, M = {i: at((i, 1)) for i in act}, {i: at((i, -1)) for i in act}
    for i in act:
        d1[i], d2[i][i] = (P[i] - M[i]) / (2 * h), (P[i] + M[i] - 2 * g0) / h**2
        for j in act:
            if j < i:
                d2[i][j] = d2[j][i] = (at((i, 1), (j, 1)) - at((i, 1), (j, -1)) - at((i, -1), (j, 1))
                                       + at((i, -1), (j, -1))) / (4 * h * h)
    r = range(n)
    G1 = [[[(d1[b][a, c] + d1[c][a, b] - d1[a][b, c]) / 2 for c in r] for b in r] for a in r]
    Gu = [[[sum(gi[a, e] * G1[e][b][c] for e in r) for c in r] for b in r] for a in r]
    R = mp.zeros(n)
    for b in r:
        for d in range(b, n):
            s = mp.mpf(0)
            for a in r:
                for c in r:
                    if gi[a, c] != 0:
                        t = (d2[b][c][a, d] + d2[a][d][b, c] - d2[a][c][b, d] - d2[b][d][a, c]) / 2
                        s += gi[a, c] * (t + sum(G1[e][b][c] * Gu[e][a][d] - G1[e][b][d] * Gu[e][a][c] for e in r))
            R[b, d] = R[d, b] = s
    return g0, gi, Gu, R


def big(R):
    return max(abs(R[i, j]) for i in range(R.rows) for j in range(R.cols))


# ---------------------------------------------------------------- 1. gravity alone
def g1(mut):
    """the empty throat with one hidden direction: every part of the curvature is nought, 5D (n=2) and 6D (n=3)"""
    mp.mp.dps, out = 30, []
    for n in (2, 3):
        k = mp.sqrt(mp.mpf(2 * n) / (n - 1)) * (mp.mpf('1.01') if mut else 1)

        def g(X):
            x, G = X[2], mp.zeros(3 + n)
            G[0, 0], G[1, 1], G[0, 1] = -mp.cos(k * x), mp.cos(k * x), -mp.sin(k * x)
            G[1, 0], s = G[0, 1], mp.sin(x)**(-mp.mpf(2) / (n - 1))
            G[2, 2] = s / ((n - 1) * mp.sin(x))**2
            for j in range(n):
                G[3 + j, 3 + j] = s
                s *= mp.sin(X[3 + j])**2
            return G
        X = [mp.mpf(0), mp.mpf(0), mp.mpf('.7')] + [mp.mpf('1.1')] * (n - 1) + [mp.mpf(0)]
        out.append(float(big(curvature(g, X, mp.mpf(10)**-8, list(range(2, 2 + n)))[3])))
    return max(out) < 1e-10, "empty: greatest part of the curvature %.0e (5D), %.0e (6D)" % tuple(out)


def norm8(v):
    """v = (S11,S22,S12,S13,S23): ours in terms of E3 A, scaled so that Tr A^2 = -8 (a throat of radius 1)"""
    a, b, c, d, e = v
    t = a * a + b * b + (b - a)**2 - 2 * c * c + 2 * d * d - 2 * e * e
    return None if t > -1e-6 else np.array([[a, c, d], [c, b, e], [d, e, b - a]]) * math.sqrt(-8 / t)


def g2(mut):
    """the general round one in 5D, with hidden electric, hidden magnetic and time-twist (NUT) parts, is empty too"""
    mp.mp.dps, S, out = 30, norm8((.5, -.8, 1.9, .6, 1.2)), []
    A, e3 = mp.matrix((E3 @ S).tolist()), mp.matrix(E3.tolist())
    A *= mp.sqrt(-8 / sum((A * A)[i, i] for i in range(3)))
    for c in (1, 1.1 if mut else -1):
        def g(X):
            x, l = mp.pi / 2 - mp.atan(X[2]), X[2]
            li, it = mp.expm(-A * x) * e3, -(e3 * mp.expm(A * x))[2, 2]
            lam, G = mp.matrix([[li[0, 0], li[0, 1]], [li[1, 0], li[1, 1]]])**-1, mp.zeros(5)
            B = [c * A[0, 2] * mp.cos(X[3]), c * A[1, 2] * mp.cos(X[3])]
            for a in range(2):
                for b in range(2):
                    G[a, b] = lam[a, b]
                    G[a, 4] += lam[a, b] * B[b]
                    G[4, a] += lam[a, b] * B[b]
                    G[4, 4] += lam[a, b] * B[a] * B[b]
            G[2, 2], G[3, 3] = it, it * (1 + l * l)
            G[4, 4] += it * (1 + l * l) * mp.sin(X[3])**2
            return G
        out.append(float(big(curvature(g, [mp.mpf(0)] * 2 + [mp.mpf('.37'), mp.mpf('1.1'), mp.mpf(0)],
                                       mp.mpf(10)**-8, [2, 3])[3])))
    return max(out) < 1e-10, "with a twist of time %.2f and a hidden pole %.2f as well: %.0e" % (
        -S[0, 2], S[1, 2], max(out))


def turn(n):
    return math.sqrt(2 * n / (n - 1))


def g3(mut):
    """light cones tip over by k pi/2 on the way; a closed track in time, y endless, built step by step for n = 3"""
    n, k = 3, 1. if mut else turn(3)
    tip = [math.degrees(turn(m) * PI / 2) for m in (2, 3, 4, 10**6)]
    # through: along the middle of the cone at each place, x' > 0 or < 0, a little slower than light
    xs = np.linspace(.45, PI - .45, 20001)
    rho = 1.01 * np.sin(xs)**(-1 / (n - 1)) / ((n - 1) * np.sin(xs))
    u = np.stack([np.cos(k * xs / 2), np.sin(k * xs / 2)])
    d1 = np.trapezoid(rho * u, xs, axis=1)
    # then along a straight line on our side and on theirs; both must be inside the cone there
    a1, a2 = k * xs[0] / 2 - .24 * PI, k * xs[-1] / 2 + .24 * PI
    v1, v2 = [np.array([math.cos(a), math.sin(a)]) for a in (a1, a2)]
    s = np.linalg.solve(np.stack([v1, v2], 1), -2 * d1)

    def inside(v, x):
        c, w = math.cos(k * x), math.sin(k * x)
        fut = v @ np.array([math.cos(k * x / 2), math.sin(k * x / 2)])
        return -c * (v[0]**2 - v[1]**2) - 2 * w * v[0] * v[1] < 0 and fut > 0
    end = 2 * d1 + s[0] * v1 + s[1] * v2
    ok = s.min() > 0 and inside(v1, xs[0]) and inside(v2, xs[-1]) and np.abs(end).max() < 1e-9
    return ok, "cones tip by %.0f, %.0f, %.0f deg for n = 2, 3, 4, never under %.0f; closed track: %.0f + %.0f" % (
        *tip, s[0], s[1])


def g4(mut):
    """no hidden motion takes free light through an electric one: cos(kx - d) would have to stay above nought"""
    x, d, worst = np.linspace(0, PI, 2001), np.linspace(0, 2 * PI, 1441), []
    for n in range(2, 9):
        k = .9 if mut else turn(n)
        worst.append(np.cos(k * x[None] - d[:, None]).min(1).max())
    return max(worst) < 0, "best light of all: its push at the worst place is %.2f (n = 2) to %.2f (n = 8), under 0" % (
        worst[0], worst[-1])


def g5(mut):
    """one hidden direction, with a pole and a twist of time: a hard search for a ray that passes, to test the proof"""
    frac, rng, best = .6 if mut else 1., np.random.default_rng(3), -9.
    ss = np.linspace(0, PI * frac, 121)

    def score(v, x=ss):
        S = norm8(v[:5])
        if S is None or np.abs(S).max() > 200:
            return 10.
        w, V = np.linalg.eig(E3 @ S)
        Vi = np.linalg.pinv(V)

        def M(q):
            return np.einsum('ij,sj,jk->sik', V, np.exp(q * np.outer(x, w)), Vi).real
        ch, ci = np.einsum('ij,sjk->sik', E3, M(1)), np.einsum('sik,kj->sij', M(-1), E3)
        p = np.array([math.cos(v[5]), math.sin(v[5]), 0.])
        F, it = -np.einsum('i,sij,j->s', p, ci, p), -ch[:, 2, 2]
        nF, nt = np.sqrt(((p @ ci)**2).sum(1)) + 1e-300, np.sqrt((ch[:, 2]**2).sum(1)) + 1e-300
        return -min((F / nF).min(), (it / nt).min())
    with np.errstate(all='ignore'):
        for _ in range(12):
            r = minimize(score, np.r_[rng.normal(size=5) * 3, rng.uniform(0, 3)], method='Nelder-Mead',
                         options=dict(maxiter=700, xatol=1e-7, fatol=1e-9))
            best = max(best, -score(r.x, np.linspace(0, PI * frac, 6001)))
    return best < 1e-6, "12 climbs over pole, twist, charge, hidden motion: best margin %.1e (a ray needs > 0)" % best


def g6(mut):
    """pure light (no hidden motion), n = 3: it turns where the hidden size is nought; its front only bends in"""
    n, k = 3, turn(3)
    x = np.linspace(.05, PI / (2 * k) - 1e-3, 4001)
    r, w = np.sin(x)**(-1 / (n - 1)), np.cos(k * x) * (1 if not mut else 1 / np.cos(k * x)**8)
    ds = r / ((n - 1) * np.sin(x)) / np.sqrt(np.cos(k * x))             # affine step per dx, p_y = 0
    vol = (r**n * np.sqrt(np.abs(w)))**(1 / (n + 1))
    d2 = np.gradient(np.gradient(vol, x) / ds, x)
    rt = math.sin(PI / (2 * k))**(-1 / (n - 1))
    # the ray itself, by its own equation of motion: where does it turn?
    f = solve_ivp(lambda s, y: [math.sqrt(max(math.cos(k * y[0]), 0)) * (n - 1) * math.sin(y[0])**(n / (n - 1))],
                  (0, 60), [.05], rtol=1e-9, max_step=.05)
    low = math.sin(f.y[0, -1])**(-1 / (n - 1))
    ok = d2[5:-5].max() < 1e-5 and abs(low - rt) < 1e-2 and rt > 1
    return ok, "pure light turns back at %.3f R0, short of the throat, where the hidden size is nought" % rt


def wave(n, om, flip=1):
    """a round wave of colour om and no hidden motion sent in from our side: (thrown back, out over there)"""
    k = turn(n)

    def p(x):
        return om * math.sqrt(math.cos(k * x)) * math.sin(x)**(-1 / (n - 1) - 1) / (n - 1)

    def dl(x, h):
        return (p(x + h) - p(x - h)) / (2 * h)
    e = .0012
    X1, h = PI - e, 1e-6 * e
    s = flip * np.sign(math.cos(k * PI / 2))                              # which way "out" runs over there
    y0 = 1 / math.sqrt(p(X1))
    y1 = (1j * s * p(X1) - dl(X1, h) / (2 * p(X1))) * y0
    q = solve_ivp(lambda x, y: [y[1], -om**2 * math.cos(k * x) * math.sin(x)**(-2 / (n - 1) - 2) / (n - 1)**2 * y[0]],
                  (X1, e), [y0 + 0j, y1], rtol=1e-9, atol=1e-12, method='DOP853')
    f, P = q.y[0, -1], p(e)
    d = q.y[1, -1] + dl(e, h) / (2 * P) * f
    a, b = (f + d / (1j * P)) * math.sqrt(P) / 2, (f - d / (1j * P)) * math.sqrt(P) / 2
    return abs(b / a)**2, 1 / abs(a)**2


def g7(mut):
    """the README's own colour (1.035 a clock) as a wave: more comes back than went in"""
    R, T = wave(3, 1.035, -1 if mut else 1)
    return R > 1.005 and abs(R - 1 - T) < 1e-4, "of 100 quanta sent in %.1f come back; %.1f come out there, " \
        "made on the spot" % (100 * R, 100 * T)


class Shake:
    """round shakes that grow as e^(q t): f'' = (q^2 W + U) f along x, for S^n, weight number m"""
    def __init__(s, n, m=0., bad=1.):
        s.n, s.m, s.k, s.bad = n, m, turn(n), bad

    def coef(s, x):
        n, k = s.n, s.k
        q, q1 = np.cos(k * x) - s.m / k * np.sin(k * x), -k * np.sin(k * x) - s.m * np.cos(k * x)
        b1, b2 = -np.cos(x) / np.sin(x) / (n - 1), 1 / (n - 1) / np.sin(x)**2
        P1, P2 = q1 / 2, -(k * k * q * q + q1 * q1) / 2
        U = -2 * (n + 1) * (n * b1**2 * P2 + P1**2 * b2) / (n * b1 * q + P1)**2 * s.bad
        return np.sin(x)**(-2 / (n - 1) - 2) / (n - 1)**2 * q, U

    def meet(s, qs, x0, h=.6, N=1500):
        """Wronskian of the two dying ends: in along the line to 0.5, then round the false poles in the complex plane"""
        mid, res, qs = PI / 2 + 1j * h, [], np.atleast_1d(np.asarray(qs, complex))
        for X, sg in ((x0, 1), (PI - x0, -1)):
            d, W0 = 1e-5 * x0, s.coef(X)[0]
            g = qs * np.sqrt(W0) * sg - (s.coef(X + d)[0] - s.coef(X - d)[0]) / (8 * d * W0)
            y, z, H, C = np.ones_like(qs), g + 0j, 1 / N, X + sg * (.5 - x0)

            def rhs(t, y, z, late):
                x, c = X + (C - X) * (2 * t)**3, (C - X) * 24 * t * t
                if late:
                    x, c = C + (mid - C) * (2 * t - 1), 2 * (mid - C)
                a, b = s.coef(x)
                return z * c, (qs**2 * a + b) * y * c
            for i in range(N):
                T, late = i * H, i >= N // 2
                k1 = rhs(T, y, z, late)
                k2 = rhs(T + H / 2, y + H / 2 * k1[0], z + H / 2 * k1[1], late)
                k3 = rhs(T + H / 2, y + H / 2 * k2[0], z + H / 2 * k2[1], late)
                k4 = rhs(T + H, y + H * k3[0], z + H * k3[1], late)
                y, z = [v + H / 6 * (a + 2 * b + 2 * c + e) for v, a, b, c, e in zip((y, z), k1, k2, k3, k4)]
                size = np.hypot(abs(y), abs(z))
                y, z = y / size, z / size
            res.append((y, z))
        return res[0][0] * res[1][1] - res[0][1] * res[1][0]

    def root(s, z0, x0, **kw):
        z1 = z0 * 1.01
        f0, f1 = s.meet(z0, x0, **kw)[0], s.meet(z1, x0, **kw)[0]
        for _ in range(12):
            if abs(z1 - z0) < 1e-9 or f1 == f0:
                break
            z0, f0, z1 = z1, f1, z1 - f1 * (z1 - z0) / (f1 - f0)
            f1 = s.meet(z1, x0, **kw)[0]
        return z1

    def count(s, x0, K=3., lo=.05, n=70):
        a, b = np.linspace(-K, K, 2 * n + 1), np.linspace(lo, K, n + 1)
        loop = [K + 1j * a, (b[::-1] + 1j * K)[1:], (lo + 1j * a[::-1])[1:], (b - 1j * K)[1:]]
        D = s.meet(np.concatenate(loop), x0, N=900)
        return np.angle(D[1:] / D[:-1]).sum() / (2 * PI)


def g8(mut):
    """the shake's equation against own curvature: a small round shake built from it leaves empty space empty (5D)"""
    mp.mp.dps = 24
    n, k, x0, q = 2, mp.mpf(2), mp.mpf('.31'), mp.mpf(1)
    bad = mp.mpf('1.05') if mut else 1

    def bg(x):
        t = mp.tan(k * x)
        return -k * t / 2, -k * k * (1 + t * t) / 2, -mp.cot(x), 1 / mp.sin(x)**2

    def rhs(x, Y):
        f, g, dg, _ = Y
        p1, p2, b1, b2 = bg(x)
        D, D1 = n * b1 + p1, n * b2 + p2
        U = -2 * (n + 1) * (n * b1**2 * p2 + p1**2 * b2) / D**2 * bad
        da, db = (p1 - b1) / D * f, -f / n
        da1 = ((p2 - b2) / D - (p1 - b1) * D1 / D**2) * f + (p1 - b1) / D * g
        return [g, (q * q * mp.cos(k * x) / mp.sin(x)**4 + U) * f, da1 + 2 * (p2 * (da - f) + n * b2 * (da - db)) / D,
                -k / mp.cos(k * x)**2 * (da - n * db + dg - 3 * f)]
    F = mp.odefun(rhs, x0 - mp.mpf('.004'), [mp.mpf('.7'), mp.mpf('-.4'), mp.mpf(0), mp.mpf(0)])

    def R(eps):
        def g(X):
            x, G = X[2], mp.zeros(5)
            f, _, dg, dV = F(x)
            p1, _, b1, _ = bg(x)
            e, c, v = 2 * eps * mp.exp(q * X[0]), mp.cos(k * x), -mp.tan(k * x) + eps * mp.exp(q * X[0]) * dV
            Y = c * mp.exp(e * f)
            G[1, 1], G[0, 1], G[1, 0], G[0, 0] = Y, Y * v, Y * v, Y * v * v - mp.exp(e * dg) / c
            G[2, 2] = mp.exp(e * (p1 - b1) / (n * b1 + p1) * f) / mp.sin(x)**4
            G[3, 3] = mp.exp(-e * f / n) / mp.sin(x)**2
            G[4, 4] = G[3, 3] * mp.sin(X[3])**2
            return G
        return curvature(g, [mp.mpf('.2'), mp.mpf(0), x0, mp.mpf('1.1'), mp.mpf(0)], mp.mpf(10)**-5, [0, 2, 3])[3]
    ep = mp.mpf(10)**-4
    b = float(big((R(ep) - R(-ep)) / (2 * ep)))
    return b < 1e-5, "a small shake that obeys the equation bends space by %.0e of its size" % b


def g9(mut):
    """does it stand still? no: a slow swinging shake grows, and above it a ladder of pure ones without an end"""
    out, bad = [], 1.3 if mut else 1.
    for n, z, x0 in ((2, .478 + 1.392j, .06), (3, .933 + 1.856j, .06)):
        w = Shake(n, bad=bad)
        q = np.linspace(4, 16, 90)
        D = w.meet(q, .1).real
        real = [(q[i] * D[i + 1] - q[i + 1] * D[i]) / (D[i + 1] - D[i])
                for i in range(len(q) - 1) if D[i] * D[i + 1] < 0]
        out += [w.root(z, x0), w.root(z, x0 * 1.3, h=-.9), w.count(.1), real]
    a, a2, na, la, b, b2, nb, lb = out
    ok = abs(a - (.4783 + 1.3924j)) < 1e-3 and abs(b - (.9335 + 1.8557j)) < 1e-3 and abs(a - a2) + abs(b - b2) < 2e-3
    ok = ok and abs(na - 2) + abs(nb - 2) < .1 and len(la) > 3 and abs(la[0] - 5.127) < .02 and abs(lb[0] - 8.156) < .02
    return ok, ("slowest: e-fold in %.1f clocks (5D), %.1f (6D), swinging; then pure growth at %.1f, %.1f, %.1f ... "
                "and %.1f, %.1f ... a clock, no end" % (1 / a.real, 1 / b.real, *la[:3], *lb[:2]))


def g10(mut):
    """what is felt far off, n = 3: g_tt = -(1 - M/r2), g_ty = b/r2 with b2 = M2 + 3 R0^4; no charge, no throat"""
    rows = []
    for M in (0., 1.):
        N = np.array([[-M, 0], [0, M]]) + math.sqrt(M * M + 3) * np.array([[0, 1], [-1, 0]]) * (0 if mut else 1)
        w = np.linalg.eigvals(N)
        x = 1e-5
        ex = np.eye(2) + x * N
        lam = np.diag([-1., 1.]) @ ex
        rows.append((abs(w.imag).max(), (1 + lam[0, 0]) / x * 1, abs(lam[0, 1]) / x))
    ok = all(abs(r[0] - turn(3)) < 1e-9 for r in rows) and abs(rows[1][1] - 1) < 1e-3
    return ok, "throat r_h wide: weight 0 goes with hidden charge %.2f E, weight E with %.2f E (theirs then -E)" % (
        rows[0][2], rows[1][2])


def g11(mut):
    """our plane laid across the 5D one at y = 0, both sides alike and the leak's sign turned: what must it carry?"""
    mp.mp.dps = 30

    def g(X):
        x, G = X[2], mp.zeros(5)
        G[0, 0], G[1, 1] = -mp.cos(2 * x), mp.cos(2 * x)
        G[0, 1] = G[1, 0] = 0 if mut else -mp.sin(2 * x)
        G[2, 2], G[3, 3] = mp.sin(x)**-4, mp.sin(x)**-2
        G[4, 4] = G[3, 3] * mp.sin(X[3])**2
        return G
    X = [mp.mpf(0), mp.mpf(0), mp.mpf('.5'), mp.mpf('1.1'), mp.mpf(0)]
    _, gi, Gu, _ = curvature(g, X, mp.mpf(10)**-8, [2, 3])
    N = 1 / mp.sqrt(gi[1, 1])
    K = [abs(float(N * Gu[1][i][j])) for i, j in ((0, 0), (2, 2), (3, 3), (0, 2))]
    # flow through a sphere, by each clock far off: 4 pi r^2 * 2 K_tl / (8 pi G5), times the gate / N = 1/(gate)
    r, gate = 1 / math.sin(.5), math.sqrt(math.cos(1.))
    flow = 4 * PI * r * r * 2 * K[3] * math.sin(.5)**2 / (8 * PI) * gate
    return max(K[:3]) < 1e-9 and abs(flow - 1) < 1e-6, "no weight, no push, only a stream: %.2f E each clock" % (
        flow * 8 / (3 * PI))


def g12(mut):
    """TWO hidden directions, charge and pole together, empty 6D: light with hidden motion does pass; what it costs"""
    al, u, half, e4 = .6, 1.9, PI / 2, np.diag([-1., 1., 1., -1.])
    be, G = math.sqrt(2 + al * al) * (1.02 if mut else 1), np.diag([1., -1., 1., -1.])
    A = np.zeros((4, 4))
    A[:2, :2], A[2:, 2:] = [[al, -be], [be, al]], [[-al, -be], [be, -al]]
    c, s = math.cos(u / 2), math.sin(u / 2)
    e, P = np.array([c, s, c, -s]), np.array([c, -s, -c, -s])    # corner and light: P.e = 0

    def ex(M, x):
        w, V = np.linalg.eig(M)
        return (V @ np.diag(np.exp(w * x)) @ np.linalg.inv(V)).real
    X0 = G @ ex(A, half)
    X0 = (X0 + X0.T) / 2
    pu, base, sg = np.linalg.solve(X0, P), [], []
    for v in [pu, e] + list(np.eye(4)):                    # our far frame: the light at rest in it, then e
        for b, q in zip(base, sg):
            v = v - q * (v @ X0 @ b) * b
        q = v @ X0 @ v
        if abs(q) > 1e-6 and len(base) < 4:
            base.append(v / math.sqrt(abs(q)))
            sg.append(1 if q > 0 else -1)
    T = np.stack([base[0], base[2], base[3], base[1]], 1)
    B = np.linalg.solve(T, A @ T)                                         # B[:3, 3]: the poles; B[0, 3]: twist of time
    x = np.linspace(0, PI, 1201)
    inv = np.array([ex(B, v) @ e4 for v in x])
    corner = np.array([-(e4 @ ex(-B, v))[3, 3] for v in x])
    lam, n = np.linalg.inv(inv[:, :3, :3]), B[:3, 3]
    ring = np.einsum('i,sij,j->s', n, lam, n) / (n @ np.diag([-1., 1, 1]) @ n)
    push = -inv[:, 0, 0]
    mp.mp.dps = 30
    Bm, em = mp.matrix(B.tolist()), mp.matrix(e4.tolist())

    def g(X):
        v, M, l = mp.pi / 2 - mp.atan(X[3]), mp.zeros(6), X[3]
        I, it = mp.expm(Bm * v) * em, -(em * mp.expm(-Bm * v))[3, 3]
        L = mp.matrix([[I[i, j] for j in range(3)] for i in range(3)])**-1
        a = [Bm[i, 3] * mp.cos(X[4]) for i in range(3)]
        for i in range(3):
            for j in range(3):
                M[i, j] = L[i, j]
                M[i, 5] += L[i, j] * a[j]
                M[5, i] += L[i, j] * a[j]
                M[5, 5] += L[i, j] * a[i] * a[j]
        M[3, 3], M[4, 4] = it, it * (1 + l * l)
        M[5, 5] += it * (1 + l * l) * mp.sin(X[4])**2
        return M
    r = float(big(curvature(g, [mp.mpf(0)] * 3 + [mp.mpf('.37'), mp.mpf('1.1'), mp.mpf(0)], mp.mpf(10)**-8, [3, 4])[3]))
    share = abs(n[0]) / math.sqrt(n[1]**2 + n[2]**2)
    ok = r < 1e-10 and corner.min() > 0 and push.min() > .5 and ring.min() < 0 and share > .1
    return ok, ("empty to %.0e, smooth (%.2f), light's push never under %.2f of that far off; the pole's ring turns "
                "to time (%.2f); %.0f%% of the light's motion is hidden" % (
                    r, corner.min(), push.min(), ring.min(), 100 * share))


# ---------------------------------------------------------------- 1b. the hidden direction that ends in the throat
def b1(mut):
    """bubble with lines: -fS dt2 + fB dy2 + dr2/(fS fB) + r2 dOmega_n, fX = 1 - (rX/r)^(n-1); y ends smoothly at rB"""
    mp.mp.dps, out, sizes = 30, [], []
    for n, rS in ((2, mp.mpf('.7')), (3, mp.mpf('.8'))):
        m = n - 1

        def g(X):
            r, G = X[2], mp.zeros(3 + n)
            S, B = 1 - (rS / r)**m, 1 - 1 / r**(m + (1 if mut else 0))
            G[0, 0], G[1, 1], G[2, 2], s = -S, B, 1 / (S * B), r * r
            for j in range(n):
                G[3 + j, 3 + j] = s
                s *= mp.sin(X[3 + j])**2
            return G
        for r in (mp.mpf('1.2'), mp.mpf(2)):
            X = [mp.mpf(0), mp.mpf(0), r] + [mp.mpf('1.1')] * (n - 1) + [mp.mpf(0)]
            g0, gi, _, R = curvature(g, X, mp.mpf(10)**-8, list(range(2, 2 + n)))
            Ri = gi * R
            c = [Ri[j, j] * r**(2 * n) for j in range(3 + n)]
            # by hand from the lines' own energy: kappa P^2 = (n-1)(n+1)/2 (rS rB)^(n-1), less the trace's share
            q = rS**m
            want = [-q / 2] * 3 + [q] * 2 if n == 2 else [-2 * q] * 3 + [2 * q] * 3
            out.append(max(abs(float(c[j] - want[j])) for j in range(3 + n)))
        sizes.append(float((4 if n == 2 else 2) * mp.pi / mp.sqrt(1 - rS**m)))
    return max(out) < 1e-9, ("held by lines through the sphere and nothing else (5D, 6D: %.0e); full circle %.1f, %.1f "
                             "throat radii at gates 0.55, 0.60" % (max(out), *sizes))


def b2(mut):
    """steady? the swap of t and y makes it a hole with lines; the bad shake is there when that hole's heat is bad"""
    def edge(n, p):                                    # hole radius x, p = (rS rB)^(n-1): T^2 ~ (1 - p/x^2(n-1))/x^2
        q = (n - 1) * (1.2 if mut else 1)
        x = brentq(lambda x: -2 + (2 + 2 * q) * p / x**(2 * q), .5, 9)
        return x**(2 * (n - 1)) / p                          # = (rS/rB)^(n-1) where the heat turns
    X = np.linspace(.05, 30, 4000)                           # gravity's own pole, 1: T = 1/X, bits X^3/sqrt(1 + X^2)
    never = (np.diff(X**3 / np.sqrt(1 + X * X)) > 0).all()
    e = [edge(n, 1.) for n in (2, 3)]
    ok = abs(e[0] - 2) < 1e-9 and abs(e[1] - 3) < 1e-9 and never
    return ok, "steady if (rB/rS)^(n-1) is under %.0f (S2, as in print), %.0f (S3); gravity's pole: never" % tuple(e)


def b3(mut):
    """the same at the README's size: weights, lengths, light's time (S3, a hidden wall direction; S2, the depth)"""
    qmax = math.sqrt(1 - 1 / 3)
    need = 2 * PI / qmax                                                     # least full circle, in rB, S3
    q = .5
    rS2 = 1 - q * q
    late = PI * rS2 / q                                                      # light's delay in the throat
    u = np.tan(np.linspace(-PI / 2, PI / 2, 200001)[1:-1])
    num = np.trapezoid(rS2 / (u * u + (0 if mut else q * q) + 1e-12), u)
    five = [(2 * PI * rh / l, 4 / PI * l / rh) for rh, l in ((8.5e-18, .667e-9), (2.1e-16, 10.607e-6))]
    slack = [f[0]**2 * f[1] for f in five]
    ok = abs(num - late) < 1e-2 * late and late < PI / q
    return ok, ("S3: whole weight %.2f to 1.33 E, circle at least %.1f r_h; S2 between planes one reach apart: gate "
                "%.0e, %.0e, weight %.0e, %.0e E, slack %.0e, %.0e E" % (
                    2 / 3, need, *[f[0] for f in five], *[f[1] for f in five], *slack))


# ---------------------------------------------------------------- 2. the scalar beside it
def s1(mut):
    """F R_kk = phi'^2 + F'': the light's sphere, measured by gravity's strength, only bends inward while F > 0"""
    s = sp.symbols('s')
    n, K = sp.symbols('n K', positive=True)
    r, F = sp.Function('r')(s), sp.Function('F')(s)
    rr = -r * (K + F.diff(s, 2) * (-1 if mut else 1)) / (n * F)                    # K = phi'^2, r'' from the ray law
    big_r = F**(1 / n) * r

    def D(u):
        return u.diff(s) / F**(2 / n)
    left = D(D(big_r)).subs(r.diff(s, 2), rr)
    right = -big_r / n * F**(-4 / n) * (K / F + (n + 1) / n * (F.diff(s) / F)**2)
    vals = {n: 3, K: sp.Rational(7, 5)}
    d = sp.simplify((left - right).subs(vals).subs({r: 2 + s**2 + s**3 / 3, F: 1 + s / 3 - s**2 / 7}).doit())
    v = [abs(float(d.subs(s, z))) for z in (.1, .4, .9)]
    return max(v) < 1e-12, "(F^(1/3) r)'' = -(above nought) while F > 0: no way through in 5D either (%.0e)" % max(v)


def s2(mut):
    """the round throat of a field with xi = 3/16 in five dimensions: every equation of gravity is met"""
    mp.mp.dps, n, a, h = 30, 3, mp.mpf('.7'), mp.mpf(10)**-8
    xi = mp.mpf(n) / (4 * (n + 1)) * (mp.mpf('1.02') if mut else 1)

    def H(w):
        return (1 + a * w) / (1 + a)

    def g(X):
        w, G = X[1], mp.zeros(2 + n)
        c = H(w)**(mp.mpf(4) / n)
        s = c * (1 - w * w)**(-mp.mpf(2) / (n - 1))
        G[0, 0], G[1, 1] = -c, s * 4 / ((n - 1) * (1 - w * w))**2
        for j in range(n):
            G[2 + j, 2 + j] = s
            s *= mp.sin(X[2 + j])**2
        return G

    def phi(w):
        return (1 - a * w) / (1 + a * w) / mp.sqrt(mp.mpf(3) / 16)
    out = []
    for w in ('.4', '-.45', '-.8'):
        w = mp.mpf(w)
        g0, gi, Gu, R = curvature(g, [mp.mpf(0), w] + [mp.mpf('1.1')] * (n - 1) + [mp.mpf(0)], h, list(range(1, 1 + n)))
        N, F = 2 + n, 1 - xi * phi(w)**2
        F1, F2, f1 = mp.diff(lambda v: phi(v)**2, w) * -xi, mp.diff(lambda v: phi(v)**2, w, 2) * -xi, mp.diff(phi, w)
        Hs = mp.matrix(N, N)
        for i in range(N):
            for j in range(N):
                Hs[i, j] = (F2 if i == j == 1 else 0) - Gu[1][i][j] * F1
        box, Rs = sum(gi[i, i] * Hs[i, i] for i in range(N)), sum(gi[i, i] * R[i, i] for i in range(N))
        Eq = F * (R - g0 * Rs / 2) - Hs + g0 * box + g0 * gi[1, 1] * f1**2 / 2
        Eq[1, 1] -= f1**2
        out.append(float(big(gi * Eq)))
    return max(out) < 1e-9, "all equations met on our side, past the turn and in the throat's far side: %.0e" % max(out)


def throat(a, n=3):
    def r(w):
        return ((1 + a * w) / (1 + a))**(2 / n) * (1 - w * w)**(-1 / (n - 1))
    w = minimize_scalar(r, bounds=(-1 + 1e-9, 0), method='bounded', options=dict(xatol=1e-13)).x
    q = r(w)**2
    return dict(w=w, ours=2 / 3 * a / (1 + a) / q, theirs=-2 / 3 * a / (1 - a) * ((1 - a) / (1 + a))**(4 / 3) / q,
                gate=((1 + a * w) / (1 + a))**(2 / n), F=lambda v: 4 * a * v / (1 + a * v)**2 / (4 * a / (1 + a)**2),
                sky=(1 - a) / (1 + a), mid=(1 - a * w) / (1 + a * w))


def s3(mut):
    """that throat at the README's size with E on our side"""
    a = brentq(lambda a: throat(a)['ours'] - 1, .3, .97)
    t = throat(a)
    F1, F2 = t['F'](t['w']), t['F'](1. if mut else -1.)
    ok = abs(a - .802) < .01 and t['theirs'] < 0 and F1 < 0 and F2 < 0
    return ok, ("ours E, theirs %.2f E; gravity's strength turns over before the throat (1/G: 1, then %.0f, %.0f); "
                "the field is %.2f of its limit in our sky, %.1f times it in the throat" % (
                    t['theirs'], F1, F2, t['sky'], t['mid']))


def s4(mut):
    """our own fields: what coupling xi each would need to turn gravity over, xi kappa phi^2 = 1"""
    hc = 1.9732698e-16                                                                      # GeV m
    heavy = [1 / (3 * (hc / m) / l * (PI / 2)**2) for l, m in ((.667e-9, 1900.), (8.24e-6, 1e4), (10.607e-6, 4.6e4))]
    walls = [1 / (6 * t * (PI / 2)**2) for t in (.8, .4)]
    light, sun = 1 / PI**2, 5e-3 / (2 * PI / 2) * (100 if mut else 1)                       # sun: F'^2 < F/4e4
    G4, c4, hbc = 6.674e-11, 2.998e8**4, 3.1615e-26
    cost = [PI**2 / 4 * c4 / G4 * r / (4.1e27 * hbc / r) for r in (8.5e-18, 2.1e-16)]
    sep = 2 / (3 * 3 / 16)                                        # its slope's energy, phi as 1/r^2 outside r_h
    ok = heavy[0] > 1e8 and sun < light / 10 and max(walls) < 1
    return ok, ("heavy field: xi of %.0e to %.0e; walls' angles %.2f to %.2f; light field %.2f, the Sun allows %.4f, "
                "one turn costs %.0e to %.0e E; separate field at xi 3/16: some %.1f E" % (
                    heavy[0], heavy[2], walls[0], walls[1], light, sun, *cost, sep))


def s5(mut):
    """the uneven stretch: a hole of weight E, stretched along the field's slope by a law of length b, is a throat"""
    def b_of(r0):
        return r0 / (1 - math.sqrt(1 - 1 / r0**2))
    b1, wide = b_of(1 + 1e-12), brentq(lambda r: b_of(r) - 1e3, 1.001, 100)
    # is it a throat? r' = 0 and r'' > 0 at r0, and light comes in and goes out with its clock never stopped
    r0 = 1.3
    b = b_of(r0)

    def f(r):
        h = 1 - 1 / r**2
        return h * (1 - b * (1 - math.sqrt(h)) / r * (-1 if mut else 1))
    slope = (f(r0 + 1e-6) - f(r0)) / 1e-6
    own, l5 = (2.1e-8, 2.5e-9, 1.5e-9), 1.52e9
    ok = abs(f(r0)) < 1e-9 and slope > 0 and abs(wide - 500**(1 / 3)) < .1
    return ok, ("the law's length b must be r_h or more: b = %.4f r_h cold and just as wide; b = 1000 r_h: %.1f r_h "
                "wide. As a thin skin: length %.0f, %.1f, %.1f l5 at the breath's floor" % (
                    b1, wide, *[o / 2 * l5 for o in own]))


def s6(mut):
    """round shakes of S2's throat, any n: a well -1/(4 z^2) where gravity turns over; a smooth one can't grow"""
    out = []
    for n in (2, 3, 5):
        x = 9.
        W = [(2 * math.exp(-v) / (1 - math.exp(-2 * v)))**(2 / (n - 1) + 2) / (n - 1)**2 * (1 if not mut else 1 + v)
             * (2 * math.exp(-v))**(-2 / (n - 1)) for v in (x - .01, x, x + .01)]
        # f'' = q^2 W f with W -> C e^(-2x): z = sqrt(C) e^(-x), y = f z^(1/2): y'' = (q^2 - 1/(4 z^2)) y
        rate = -(math.log(W[2]) - math.log(W[0])) / .02
        out.append(rate)
    # the smooth one: f = I0(q z) near the turn, f'' > 0 on, so it can't die off towards the sky
    q = solve_ivp(lambda x, y: [y[1], math.sinh(x)**-3 / 2 * y[0]], (12, .05), [1., 0.], rtol=1e-9)
    ok = all(abs(o - 2) < 1e-3 for o in out) and q.y[0, -1] > 10
    return ok, "well of depth 1/4 for n = 2, 3, 5 (print, 4D: grows without limit); a smooth shake only rises " \
        "outward, to %.0e" % q.y[0, -1]


CHECKS = dict(G1=g1, G2=g2, G3=g3, G4=g4, G5=g5, G6=g6, G7=g7, G8=g8, G9=g9, G10=g10, G11=g11, G12=g12,
              B1=b1, B2=b2, B3=b3, S1=s1, S2=s2, S3=s3, S4=s4, S5=s5, S6=s6)


def main():
    test, bad = '--selftest' in sys.argv, 0
    for name, fn in CHECKS.items():
        ok, line = fn(False)
        caught = not fn(True)[0] if test else None
        bad += (not ok) or (caught is False)
        print('%-4s%s%s %s' % (name, 'ok  ' if ok else 'FAIL',
                               '' if not test else ('mutant caught ' if caught else 'MUTANT MISSED '), line))
    if test:
        print('%d checks, %d mutants, %s' % (len(CHECKS), len(CHECKS), 'all good' if not bad else '%d BAD' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
