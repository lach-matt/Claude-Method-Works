#!/usr/bin/env python3
"""Second hand on ROUND-742.md and FIELD-742.md (item 742). Own code; the scripts of those pages were opened only after
this working was done. Numbers go to the screen, nothing is written.

computed here, each by its own route:
  C1-C4   the one face: the bend of space worked out exactly at a point from a random shape's own slopes
  C5-C6   the exact hole that spins alike in two planes: the length of its circles on the way in; the README's light
  C7      gravity's tones: the published wave law, and beside it the bare linear equations worked out here
  C8      the squash and ridge that our plane gives an empty hole: the same bare equations with the plane as a source
  C9-C10  powers at the one face for two kinds of lump; what a lump costs, and what the least-weight theorem asks for
  C11-C14 necks: the count of turns, the still neck, a mass that follows a closed angle, the costs
read: sizes and energies from the brief. assumed: thin sheets in flat space for C12 and C14; first order in r_h/l in C8.
recalled: the wave law of C7 (Kodama and Ishibashi), the least-weight theorem's conditions in C10 (Bray and Lee).
usage: roundcheck_742.py [--selftest | --mutants]"""
import math
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import eig, eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import eval_gegenbauer

HBAR, C, G4 = 1.054571817e-34, 2.99792458e8, 6.67430e-11
TURN = 4.3e-5                                                   # the bounce's least size over r_h (read)
CASES = (("small", 0.667e-9, 8.5e-18, 1.54e19), ("large", 10.607e-6, 2.1e-16, 6.1e17))      # l, r_h, E (brief)
Q = sp.Rational
MEMO = {}


def bend(g, X, pt):
    """exact Ricci tensor at a point from the metric's first and second slopes there; also g, its inverse, Gamma"""
    n = len(X); S = dict(zip(X, pt)); R = range(n)

    def ev(e):
        e = sp.sympify(e).subs(S)
        return e if e.is_Rational else sp.N(e, 40)
    g0 = sp.Matrix(n, n, lambda a, b: ev(g[a, b])); gi = g0.inv()
    d = [[[ev(sp.diff(g[a, b], X[c])) for c in R] for b in R] for a in R]
    dd = [[[[ev(sp.diff(g[a, b], X[c], X[e])) if g[a, b] != 0 else 0 for e in R] for c in R] for b in R] for a in R]
    lo = [[[(d[a][b][c] + d[a][c][b] - d[b][c][a]) / 2 for c in R] for b in R] for a in R]
    up = [[[sum(gi[a, e] * lo[e][b][c] for e in R) for c in R] for b in R] for a in R]

    def riem(a, b, c, e):
        return (dd[a][e][b][c] + dd[b][c][a][e] - dd[a][c][b][e] - dd[b][e][a][c]) / 2 + sum(
            lo[k][b][c] * up[k][a][e] - lo[k][b][e] * up[k][a][c] for k in R)
    Rm = sp.zeros(n, n)
    for b in R:
        for e in range(b, n):
            Rm[b, e] = Rm[e, b] = sum(gi[a, c] * riem(a, b, c, e) for a in R for c in R if gi[a, c] != 0)
    return Rm, sum(gi[a, b] * Rm[a, b] for a in R for b in R), g0, gi, up


def face(slope0=0, h_on=1, F=None, Y=None):
    """ds^2 = -(x^2 F + slope0 x) dv^2 + 2 dv dx + 2 x h dy dv + g_ij, a shape with no symmetry; g_ij has a first slope
    in x (not a mirror) whose trace is nought at the test point"""
    X = v, x, a, b, c = sp.symbols("v x a b c"); y = (a, b, c); p = [Q(1, 4), Q(-1, 3), Q(1, 2)]
    if Y is None:
        Y = sp.Matrix([[3 + a * b, c / 4, a / 5], [c / 4, 2 + a ** 2, b * c / 3], [a / 5, b * c / 3, 4 + b + c ** 2]])
    Y0 = Y.subs(dict(zip(y, p)))
    shear = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]]); shear -= Y0 * (Y0.inv() * shear).trace() / 3
    h = [h_on * z for z in (b ** 2 / 2 + c / 3, a * c / 4 + 1, a ** 2 / 3 - b / 5)]
    F = 1 + a ** 2 / 2 + b / 4 + x / 3 if F is None else F
    g = sp.zeros(5, 5); g[0, 0] = -x ** 2 * F - slope0 * x; g[0, 1] = g[1, 0] = 1
    gs = Y + x * shear + x ** 2 * sp.Matrix(3, 3, lambda i, j: 1 + (i == j) + a * b / 7)
    for i in range(3):
        g[0, 2 + i] = g[2 + i, 0] = x * h[i]
        for j in range(3):
            g[2 + i, 2 + j] = gs[i, j]
    return X, y, p, Y, h, F, g


def c1(mut):
    X, y, p, Y, h, F, g = face(slope0=(1 + y_dep()) if mut else 0)
    Rm, S, g0, gi, up = bend(g, X, [0, 0] + p)
    glow = -sp.diff(g[0, 0], X[1]).subs(X[1], 0) / 2
    room = sum(gi[2 + i, 2 + j] * sp.diff(g[2 + i, 2 + j], X[1]).subs(X[1], 0).subs(dict(zip(y, p)))
               for i in range(3) for j in range(3))
    odd = sp.diff(g[2, 2], X[1]).subs(X[1], 0).subs(dict(zip(y, p)))
    ok = glow == 0 and Rm[0, 0] == 0 and all(Rm[0, 2 + i] == 0 for i in range(3)) and room == 0 and odd != 0
    ok = ok and all(z.is_finite for z in Rm)
    return ok, "random closed-shape patch, not a mirror in x (slope %s): room's first slope %s, glow %s, all 15 bends " \
        "finite, nothing flows along or out of the face: %s" % (sp.N(odd, 3), room, glow, ok)


def y_dep():
    return sp.Symbol("a") ** 2


def c2(mut):
    """both rays' widths on surfaces x = const near a face whose clocks drag: h = 2 k sin(th) on a round 3-sphere,
    room (1 + x^2)^(3/2). out: (f + x^2h^2)/2 d ln(room)/dx - x D.h ; in: -d ln(room)/dx"""
    th = (np.arange(4000) + .5) * np.pi / 4000; w = np.sin(th) ** 2; k = .2; res = []
    for x in (-.05, .05):
        F = -20. if mut else 1.; s = 3 * x / (1 + x * x); hh = (2 * k * np.sin(th)) ** 2 / (1 + x * x)
        div = 2 * k * 3 * np.cos(th) / (1 + x * x)
        out = (x * x * F + x * x * hh) / 2 * s - x * div; inn = -s + 0 * th
        bad = (out * inn > 0) & (abs(inn) > 0)
        res.append((w[bad].sum() / w.sum(), (w * out).sum() / w.sum() * -inn[0]))
    ok = res[0][0] > .3 and res[1][0] > .3 and res[0][1] > 0 and res[1][1] > 0
    return ok, "where clocks drag unevenly, both ways squeeze (or both open) on %.0f%% of a surface just beside the " \
        "face; summed over the whole surface never: %.1e, %.1e above nought" % (100 * res[0][0], res[0][1], res[1][1])


def round_patch():
    a, b, c = sp.symbols("a b c"); k = 1 / (1 + (a * a + b * b + c * c) / 4) ** 2
    return sp.diag(k, k, k)


def c3(mut):
    a, b = sp.symbols("a b")
    X, y, p, Y, h, F, g = face(h_on=0, F=1 + a ** 2 + b, Y=round_patch())
    x = X[1]
    gs = Y * (1 + x ** 2)
    for i in range(3):
        for j in range(3):
            g[2 + i, 2 + j] = gs[i, j]
    ps = []
    for q in (p, [Q(0), Q(1, 2), Q(1, 5)]):
        Rm, S, g0, gi, up = bend(g, X, [0, 0] + q)
        G = Rm - g0 * S / 2; P = G[2, 2] / g0[2, 2]
        alike = sp.simplify(G[2:, 2:] - P * g0[2:, 2:]) == sp.zeros(3, 3)
        want = F.subs(dict(zip(y, q))) - (6 if not mut else 5) / Q(6)
        ps.append((alike, P, want))
    e = Q(1, 10 ** 6); Rm = bend(g, X, [0, e] + p)[0]; g1 = Rm[0, 2:] / e
    dF = [2 * p[0], 1, 0]; side = [sp.N(g1[i] / dF[i], 4) for i in (0, 1)]
    ok = all(z[0] and z[1] == z[2] for z in ps) and ps[0][1] != ps[1][1] and all(abs(z) > .4 for z in side)
    return ok, "round face, h = 0, F uneven: pushes alike in all sideways ways at each place (%s) but %s at one place " \
        "and %s at another; then a sideways flow of %s x dF/dy must run beside the face" % (ps[0][0], ps[0][1],
                                                                                            ps[1][1], side[0])


def c4(mut):
    X, y, p, Y, h, F, g = face(); Rm, S, g0, gi, up = bend(g, X, [0, 0] + p)
    RY, SY, Y0, Yi, up3 = bend(Y, y, p); at = dict(zip(y, p)); h0 = [z.subs(at) for z in h]
    h2 = sum(Yi[i, j] * h0[i] * h0[j] for i in range(3) for j in range(3))
    div = sum(Yi[i, j] * (sp.diff(h[i], y[j]).subs(at) - sum(up3[k][i][j] * h0[k] for k in range(3)))
              for i in range(3) for j in range(3))
    dens = -(Rm[0, 1] - S / 2); want = SY / (2 if not mut else 3) - h2 / 4 + div / 2
    x = X[1]; q = round_patch() * (1 + x * x); gg = sp.zeros(5, 5); gg[0, 0] = -x * x / (1 + x * x)
    gg[0, 1] = gg[1, 0] = 1; gg[2:, 2:] = q
    Rb, Sb, gb, _, _ = bend(gg, X, [0, 0] + p); d0 = -(Rb[0, 1] - Sb / 2); xx = Rb[1, 1]
    ok = sp.simplify(dens - want) == 0 and d0 == 3 and xx == -3
    return ok, "density for any shape = R/2 - h^2/4 + D.h/2 exactly: %s; round one face %s/r_h^2; one who falls " \
        "across with energy e per weight meets %s(1 - e^2)/r_h^2: nought from rest, below nought if faster" % (
            sp.simplify(dens - want) == 0, d0, -xx)


def stretch(a, r):
    """circles along the spin against circles across it, on the sphere of size r (r_h = 1), exact spinning hole"""
    return math.sqrt(1 + a * a / r ** 4)


def c5(mut):
    X = t, R, c, ph, ps = sp.symbols("t R c ph ps"); a = Q(1, 3); f = 1 - 1 / R ** 2 + a ** 2 / R ** 4
    be = 1 + a ** 2 / R ** 4; om = a / (R ** 4 + (a ** 2 if not mut else 2 * a ** 2)); e = [-2 * om, 0, 0, c, 1]
    g = sp.Matrix(5, 5, lambda i, j: R ** 2 / 4 * be * e[i] * e[j])
    g[0, 0] -= f / be; g[1, 1] += 1 / f; g[2, 2] += R ** 2 / 4 / (1 - c ** 2); g[3, 3] += R ** 2 / 4 * (1 - c ** 2)
    empty = all(sp.simplify(bend(g, X, [0, r, Q(1, 4), 0, 0])[0]) == sp.zeros(5, 5) for r in (Q(3, 2), Q(2, 5)))
    inner = brentq(lambda r: r ** 4 - r ** 2 + TURN ** 2, TURN / 2, .1)
    one = TURN ** 2; ten = TURN ** 2 * math.sqrt(1.1 ** 2 - 1)
    at = [stretch(z, TURN) for z in (4.3e-5, 7.6e-8, one)]
    ok = empty and abs(inner / TURN - 1) < 1e-3 and abs(at[0] * TURN - 1) < 1e-3 and 40 < at[1] < 43
    return ok, "exact spinning hole is empty: %s. a/r_h = 4.3e-5 only keeps the inner horizon off the turn; there the " \
        "turn is already %.0f times longer one way. at the record's 7.6e-8: %.0f times. root two at " \
        "%.1e; round to a tenth below %.1e" % (empty, at[0], at[1], one, ten)


def c6(mut):
    out = []; ok = True
    for nm, l, r, E in CASES:
        K = E * r / (HBAR * C); grow = TURN ** (-2 if not mut else -1)
        j1 = 2 / 3 * K * TURN; j2 = 2 / 3 * K * TURN ** 2 * math.sqrt(.21); n = 1e27; rnd = 1.5 * math.sqrt(n) / K
        aim = j1 / K
        out.append("%s: %.1e hbar in all; no inner horizon below %.1e (1 in %.0f of 1e27), turn round to a tenth below "
                   "%.1e (1 in %.1e); at random a/r_h %.1e, turn off by %.0e; aim off centre below %.0e r_h" % (
                       nm, K, j1, n / j1, j2, n / j2, rnd, (rnd / TURN ** 2) ** 2 / 2, aim))
        ok = ok and 1.1e23 < j1 < 1.3e23 and 7000 < n / j1 < 9000 and 5.2e8 < grow < 5.6e8 and rnd / TURN ** 2 < 1e-4
    return ok, "growth %.1e as 1/r^2; " % TURN ** -2 + "; ".join(out)


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N); c = np.r_[2, np.ones(N - 1), 2] * (-1.) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T; D = np.outer(c, 1 / c) / (X - X.T + np.eye(N + 1)); D -= np.diag(D.sum(1))
    return 2 * D, (x + 1) / 2


def tones(kind, d, N=40, slip=0.):
    """gravity's waves on the empty five-dimensional hole as e^(-s t): the published wave law, u = r_h/r, on slices that
    end on both horizons; returns the slowest settled s"""
    def run(N):
        D, u = cheb(N); x = u * u; k2 = d * (d + 2); I = np.eye(N + 1); g = 1 - 2 * x
        if kind == "egg":
            m = k2 - 3; H = m + 6 * x
            W = (1296 * x ** 3 + 12 * (52 * m - 12) * x ** 2 - 36 * (12 - m) * m * x + 16 * m ** 3 + 60 * m * m) \
                / (16 * H * H)
        else:
            W = k2 + .75 + (9 / 4 if kind == "even" else -27 / 4) * x
        A = D @ np.diag((1 - x) * x) @ D - np.diag(W + slip); B = -2 * np.diag(g) @ D + np.diag(4 * u)
        Z = np.zeros_like(I)
        w = eig(np.block([[Z, I], [-A, -B]]), np.block([[I, Z], [Z, -4 * I]]), right=False)
        return w[np.isfinite(w)]
    a, b = run(N - 6), run(N)
    return min((z for z in b if min(abs(a - z)) < 1e-6 and z.imag > 1e-6), key=lambda z: z.real)


def linear(n, still):
    """the bare linear equations of a lump c(r) S(m) e^(-s t) on the empty hole with an n-sphere, r_h = 1, in the gauge
    h = (-f H0, H1; H2/f; r^2 K): the slopes c', c'' are letters, so all is rational"""
    if (n, still) in MEMO:
        return MEMO[n, still]
    t, r, m, s, k2 = sp.symbols("t r m s k2"); X = [t, r, m]; names = ["H0", "H1", "H2", "K"]; V = range(3)
    J = {a: ([sp.S(0)] * 3 if still and a == "H1" else sp.symbols(a + "_0:3")) for a in names}; S = sp.symbols("S0 S1")
    f = 1 - 1 / r ** (n - 1); q = 1 - m * m; live = [a for a in names if J[a][0] != 0]

    def d1(x, a):
        if x == 0:
            return x
        if a == 0:
            return sp.S(0) if still else -s * x
        if a == 1:
            return sp.diff(x, r) + sum(sp.diff(x, J[b][i]) * J[b][i + 1] for b in live for i in (0, 1))
        return sp.diff(x, m) + sp.diff(x, S[0]) * S[1] + sp.diff(x, S[1]) * (n * m * S[1] - k2 * S[0]) / q
    g0 = sp.diag(-f, 1 / f, r ** 2 / q); gi = g0.inv(); h = sp.zeros(3)
    h[0, 0] = -f * J["H0"][0] * S[0]; h[1, 1] = J["H2"][0] * S[0] / f; h[0, 1] = h[1, 0] = J["H1"][0] * S[0]
    h[2, 2] = r ** 2 / q * J["K"][0] * S[0]
    A = [[[gi[a, a] * (sp.diff(g0[a, b], X[c]) + sp.diff(g0[a, c], X[b]) - sp.diff(g0[b, c], X[a])) / 2 for c in V]
          for b in V] for a in V]
    cov = [[[sp.expand(d1(h[b, c], e) - sum(A[k][e][b] * h[k, c] + A[k][e][c] * h[b, k] for k in V)) for e in V]
            for c in V] for b in V]
    B = [[[sp.expand(gi[a, a] * (cov[a][b][c] + cov[a][c][b] - cov[b][c][a]) / 2) for c in V] for b in V] for a in V]
    P0 = r ** 2 * q; P1 = P0 * J["K"][0] * S[0]; dP0 = [sp.diff(P0, z) for z in X]; dP1 = [d1(P1, a) for a in V]

    def hs0(a, b):
        return sp.diff(P0, X[a], X[b]) - sum(A[c][a][b] * dP0[c] for c in V)

    def hs1(a, b):
        return d1(dP1[a], b) - sum(A[c][a][b] * dP1[c] + B[c][a][b] * dP0[c] for c in V)
    out = {}
    for nm, (b, c) in dict(tt=(0, 0), tr=(0, 1), rr=(1, 1), tm=(0, 2), rm=(1, 2)).items():
        if still and nm in ("tr", "tm"):
            continue
        z = 0
        for a in V:
            z += d1(B[a][b][c], a) - d1(B[a][a][b], c)
            for e in V:
                z += A[a][a][e] * B[e][b][c] - A[e][a][b] * B[a][e][c] - A[e][a][c] * B[a][b][e] \
                    + A[e][c][b] * B[a][a][e]
        y = (hs1(b, c) / P0 - hs0(b, c) * P1 / P0 ** 2) / 2 - (dP1[b] * dP0[c] + dP0[b] * dP1[c]) / (4 * P0 ** 2) \
            + P1 * dP0[b] * dP0[c] / (2 * P0 ** 3)
        out[nm] = sp.expand(sp.cancel(sp.together(sp.expand(z - (n - 1) * y))))
    box = sum(gi[a, a] * hs1(a, a) for a in V) - sum(gi[a, a] * h[a, b] * gi[b, b] * hs0(a, b) for a in V for b in V)
    gr0 = sum(gi[a, a] * dP0[a] ** 2 for a in V)
    gr1 = sum(2 * gi[a, a] * dP0[a] * dP1[a] for a in V) - sum(
        gi[a, a] * h[a, b] * gi[b, b] * dP0[a] * dP0[b] for a in V for b in V)
    out["sp"] = sp.expand(sp.cancel(sp.together(sp.expand(
        (-box / 2 - (n - 3) * (gr1 / (4 * P0) - gr0 * P1 / (4 * P0 ** 2))) / q))))
    MEMO[n, still] = out, (r, s, k2, S, J)
    return MEMO[n, still]


def bare(sv, d=2, N=24):
    """how nearly the bare equations have a wave e^(-sv t), out at both ends: the least singular value (nought = yes)"""
    out, (r, s, k2, S, J) = linear(3, False)
    if "bare" not in MEMO:
        eqs = []
        for nm, part, mul in (("tr", 0, 1 - 1 / r ** 2), ("tm", 1, 1), ("rm", 1, 1 - 1 / r ** 2),
                              ("rr", 0, (1 - 1 / r ** 2) ** 2), ("sp", 0, 1 / r)):
            e = out[nm].coeff(S[part]).subs({J["H0"][i]: -J["H2"][i] - J["K"][i] for i in range(3)}) * mul
            e = sp.expand(e.subs(k2, d * (d + 2)))
            eqs.append([[sp.lambdify((r, s), sp.cancel(sp.together(sp.diff(e, J[a][i])))) for i in range(3)]
                        for a in ("H1", "H2", "K")])
        MEMO["bare"] = eqs
    D, u = cheb(N); k = np.arange(1, N); R = 1 / u[k]; Dr = -u[:, None] ** 2 * D
    P0, P1, P2 = np.eye(N + 1)[k], Dr[k], (Dr @ Dr)[k]; F = 1 - 1 / R ** 2; dF = 2 / R ** 3; jets = []
    for sg, p in ((-.5, 1), (-.5, 1), (.5, 0)):
        g = 1 - 2 / R ** 2
        q = -sg / R - p * dF / F + sv * g / F
        dq = sg / R ** 2 - p * (-6 / R ** 4 / F - dF ** 2 / F ** 2) + sv * (4 / R ** 3 / F - g * dF / F ** 2)
        w = (R ** (-sg) * F ** (-p))[:, None]
        jets.append((w * P0, w * (P1 + q[:, None] * P0), w * (P2 + 2 * q[:, None] * P1 + (dq + q * q)[:, None] * P0)))
    M = np.vstack([np.hstack([sum((e[a][i](R, sv) * np.ones_like(R))[:, None] * jets[a][i] for i in range(3))
                              for a in range(3)]) for e in MEMO["bare"]])
    return np.linalg.svd(M / np.abs(M).max(1)[:, None], compute_uv=False)[-1]


def c7(mut):
    all_ = {(k, d): tones(k, d, slip=.3 if mut else 0.) for k in ("egg", "twist", "even") for d in (2, 3, 4)}
    w = min(all_.values(), key=lambda z: z.real); on, off = bare(w), bare(w + .01)
    t1 = math.log(.1 / 1e-3) / w.real; t2 = math.log(.1 / 8e-15) / w.real
    ok = abs(w.real - .2561) < 1e-4 and w == all_["egg", 2] and on < 1e-8 and off > 1e4 * on and abs(t1 - 18) < .2
    return ok, "slowest of nine tones: egg, degree 2, %.4f c/r_h (twist %.4f, even %.4f); the bare equations have it " \
        "too (%.0e on it, %.0e beside it); 0.1 to 0.001 in %.1f clocks, to 8e-15 in %.0f; an echo fading as t^-7 is " \
        "then about %.0e of the lump" % (w.real, all_["twist", 2].real, all_["even", 2].real, on, off, t1, t2, t2 ** -7)


def squash(n, top=32, N=44, flip=1.):
    """first order in r_h/l: the plane as a sheet source at the waist of the still hole. returns pole-to-pole over waist
    less one, and the size of the high harmonics against a ridge of 2 r_h/l"""
    out, (r, s, k2, S, J) = linear(n, True); D, u = cheb(N); I = np.eye(N + 1); idx = np.arange(N); ui = u[idx]
    R = 1 / ui; f = 1 - 1 / r ** (n - 1); lam = (n - 1) / 2; tot = 0.; terms = []; key = ("sq", n)
    if key not in MEMO:
        co = {}
        for nm, mul, part in (("tt", 1 / r, 0), ("rr", f ** 2, 0), ("rm", f * r, 1), ("sp", 1 / r, 0)):
            e = sp.expand(out[nm].coeff(S[part]) * mul)
            co[nm] = [sp.lambdify((r, k2), sp.cancel(sp.together(sp.diff(e, J[a][i])))) for a in ("H0", "H2", "K")
                      for i in range(3)]
        MEMO[key] = co
    jets = (R[:, None] * I[idx], I[idx] - ui[:, None] * D[idx], ui[:, None] ** 3 * (D @ D)[idx])   # r p(u) and slopes
    for d in range(2, top + 1, 2):
        kk = d * (d + n - 1)
        nl = quad(lambda t: eval_gegenbauer(d, lam, math.cos(t)) ** 2 * math.sin(t) ** (n - 1), 0, np.pi, limit=200)[0]
        c = eval_gegenbauer(d, lam, 0.) / nl; F = 1 - 1 / R ** (n - 1); one = np.ones_like(R)
        src = dict(tt=-F * 2 * c / R ** 2, rr=F * 2 * c / R * flip, rm=0 * R, sp=(4 - 2 * kk / (kk - n)) * c * one)
        M = [np.hstack([sum((MEMO[key][nm][3 * a + i](R, kk) * one)[:, None] * jets[i] for i in range(3))
                        for a in range(3)]) for nm in src]
        M = np.vstack(M + [np.hstack([I[idx], I[idx], (n - 2) * I[idx]])]); b = np.r_[tuple(src.values())]
        b = np.r_[b, 4 * n * c / (kk - n) * one]; sc = np.abs(M).max(1); go = sc > 1e-9
        x = np.linalg.lstsq(M[go] / sc[go, None], b[go] / sc[go], rcond=1e-13)[0]; K = x[2 * N + 2]
        av = quad(lambda t: eval_gegenbauer(d, lam, math.cos(t)), 0, np.pi, limit=200)[0] / np.pi
        terms.append(K * (av - eval_gegenbauer(d, lam, 0.)) / 2); ridge = K * kk / (4 * c)
        worst = np.abs(M[go] / sc[go, None] @ x - b[go] / sc[go]).max()
    d = np.arange(top + 2, 200000, 2)                                       # the tail, by the ridge alone
    if n == 3:
        tail = -(4 / (np.pi / 2) / (d * (d + 2)))[d % 4 == 2].sum()
    else:
        pd = np.exp(np.cumsum(np.r_[0, np.log((d[1:] - 1) / d[1:])])) * abs(eval_gegenbauer(top + 2, .5, 0.))
        tail = ((2 * d + 1) / (d * (d + 1)) * (np.where(d % 4 == 0, 1, -1) * pd ** 3 - pd ** 2)).sum()
    return sum(terms) + tail, ridge, worst


def c8(mut):
    five, ridge, w5 = squash(3, flip=.5 if mut else 1.); four, _, w4 = squash(2, flip=.5 if mut else 1.)
    ok = abs(five + .186) < 2e-3 and abs(ridge - 1) < 2e-3 and abs(four + 4 / math.pi - 1) < 3e-3 and w5 < 1e-9
    return ok, "pole to pole less the waist: %.4f r_h/l (five dimensions), %.4f (four; the exact hole gives " \
        "1 - 4/pi = %.4f): shorter over the poles. ridge %.4f of 2 r_h/l; %.1e and %.1e" % (
            five, four, 1 - 4 / math.pi, ridge, 2 * CASES[0][2] / CASES[0][1], 2 * CASES[1][2] / CASES[1][1])


def power(rhs):
    return (-1 + math.sqrt(1 + 4 * rhs)) / 2


def c9(mut):
    """an even squash (three left-turning widths) and a true egg S = 4c^2 - 1, put into the full equations beside the
    face; F0 = 1 + P. the egg has poles, the even squash has none"""
    X = t, x, c, ph, ps = sp.symbols("t x c ph ps"); e = Q(1, 10 ** 8); P = Q(1, 2); f = (1 + P) * x ** 2; at = Q(1, 3)

    def even(gam):
        def Rm(s):
            w = [sp.Rational(1, 4) * (1 + 2 * s * k * x ** gam) for k in (1, 1, -2)]
            g = sp.zeros(5, 5); g[0, 0] = -f; g[1, 1] = 1 / f; g[2, 2] = w[0] / (1 - c ** 2)
            v = [0, 0, 0, c, 1]
            for i in range(5):
                for j in range(5):
                    g[i, j] += w[2] * v[i] * v[j]
            g[3, 3] += w[1] * (1 - c ** 2)
            M, S, g0, gi, _ = bend(g, X, [0, at, Q(1, 4), 0, 0]); U = gi * M
            return U[2, 2] - (U[2, 2] + U[3, 3] + U[4, 4]) / 3
        return float((Rm(e) - Rm(-e)) / (2 * e * at ** gam))
    g1 = power(8 / 1.5) if not mut else power(8.0); r_even = even(sp.Float(g1, 30))

    def egg(gam):
        """clocks H0, rays H2, shape K with no push that leans; returns what is left of (along) - (clock) and of
        (up the sphere) - (round it)"""
        K = 1; H2 = (gam - 1) / (gam + 2); H0 = -H2 - K

        def go(s):
            S = (4 * c ** 2 - 1) * x ** gam * s; q = (1 - ph ** 2)
            g = sp.diag(-f * (1 + H0 * S), (1 + H2 * S) / f, (1 + S) / (1 - c ** 2), (1 + S) * (1 - c ** 2) / q,
                        (1 + S) * (1 - c ** 2) * q)
            M, _, _, gi, _ = bend(g, X, [0, at, Q(1, 4), Q(1, 5), 0]); U = gi * M
            return U[0, 0] - U[1, 1], U[2, 2] - U[3, 3], U[1, 2]
        a, b = go(e), go(-e)
        return [abs(float((p - q) / (2 * e * at ** gam))) for p, q in zip(a, b)]
    g2 = power(8 / 1.5 + 2); left = egg(sp.Float(g2, 30)); old = egg(sp.Float(power(8 / 1.5), 30))
    p0 = [power(d * (d + 2)) for d in (1, 2, 3)]
    ok = abs(r_even) < 1e-6 and max(left) < 1e-6 and max(old) > .1 and abs(p0[1] - 2.372) < 1e-3
    return ok, "even squash at P = 1/2: power %.3f fits (left over %.0e). a true egg with the same holder (push " \
        "along = minus density, nothing leaning) needs %.3f (%.0e), not that (%.2f). at P = 0: waves %.2f %.2f " \
        "%.2f; such an " \
        "egg %.2f" % (g1, abs(r_even), g2, max(left), max(old), *p0, power(10))


def c10(mut):
    """room at given weight for a still start u^2 (flat), u = 1 + 1/r^2 + c Y/r^(d+2), Y zonal: the least surface at
    second order, by numbers"""
    out = []
    for d in (2, 3, 6):
        th = (np.arange(6000) + .5) * np.pi / 6000; w = np.sin(th) ** 2; w /= w.sum()
        Y = np.sin((d + 1) * th) / np.sin(th); Y /= math.sqrt((w * Y * Y).sum()); dY = np.gradient(Y, th); c = 1e-3
        basis = np.array([np.ones_like(th), Y, Y * Y])

        def room(k):
            s = k @ basis; ds = np.gradient(s, th); a = np.exp(s) + np.exp(-s) + c * Y * np.exp(-(d + 1) * s)
            return (w * a ** 3 * np.sqrt(1 + ds ** 2)).sum()
        k2 = d * (d + 2); sg = 3 * (d + 1) * c / (2 * (3 + k2)) * (0 if mut else 1)
        A = min(room(np.array([0., sg * z, 0.])) for z in (.98, 1., 1.02))
        out.append((-(2 / 3) * (A / 8 - 1) / (c / 2) ** 2, (k2 - 3) / (k2 + 3)))
    x = [z[2] / z[1] for z in CASES]
    ok = all(abs(a / b - 1) < 5e-3 for a, b in out)
    return ok, "extra weight at given room over (rms dR/R)^2: " + ", ".join("%.4f (%.4f)" % z for z in out) + \
        "; so 10%% (rms) is 0.45%% of E. but the bulk's own bend is minus 12/l^2, below nought, and our plane's " \
        "correction is r_h/l = %.1e, %.1e, linear in the lump: the lightest is squashed by about that" % tuple(x)


def c11(mut):
    """field = turn of the distance from the joined sheet; two flat walls z = 0 and z = D away from the hole"""
    D, a = 20., 8.
    turn = [1, -1 if not mut else 1]

    def wall(z):
        return 4 * np.arctan(np.exp(np.clip(z, -300, 300)))
    z = np.linspace(-30, 50, 8001); field = turn[0] * wall(z) + turn[1] * wall(z - D)
    outside = (field[-1] - field[0]) / (2 * np.pi)
    gap = field[(z > 2) & (z < D - 2)]; low = np.sign(field[np.argmin(abs(z - 2))] - gap[len(gap) // 2])
    up = np.sign(field[np.argmin(abs(z - D + 2))] - gap[len(gap) // 2])
    like = 2                                                                   # up through two like walls
    ring = like - 2                                                  # a bulk that is itself a ring of two turns
    ok = abs(outside) < 1e-9 and low == up and ring == 0
    return ok, "up through the hole 0 turns, down across an opposite pair %.0f, a like pair %d: only the first closes " \
        "in a bulk with no hole of its own (a bulk that is a ring with %d turns built in lets the like pair " \
        "pass). seen " \
        "from the gap both walls show the same side: %s" % (abs(outside), like, like, low == up)


def c12(mut):
    p = 4 if not mut else 6                                                    # 6: one more direction along the sheet
    half = quad(lambda t: 1 / math.sqrt(1 - t ** p), 0, 1)[0]                   # t = a/r along the neck's side
    n = 24001; L = 60.; q = np.linspace(-L, L, n); dq = q[1] - q[0]; r = np.sqrt(1 + q * q)
    ds = np.sqrt(q * q / r ** 2 / (1 - 1 / r ** 4 + 1e-300)); ds[n // 2] = 1 / math.sqrt(2)      # length per q
    wm = 4 * np.pi * r * r * ds; k = r * r / ds; km = (k[1:] + k[:-1]) / 2 * 4 * np.pi
    dg = np.zeros(n); dg[1:] += km; dg[:-1] += km; dg = dg / dq ** 2 / wm - 6 / r ** 6
    ev = eigh_tridiagonal(dg, -km / dq ** 2 / np.sqrt(wm[1:] * wm[:-1]), select="i", select_range=(0, 1))[0]
    ok = abs(1 / (2 * half) - .3814) < 2e-4 and ev[0] < -1 and ev[1] > -1e-3
    return ok, "still neck: a = %.4f D; one way downhill only (%.4f, next %.4f): it slips at %.3f c/a. a hilltop. " \
        "4e25 clocks on top asks for %.1e digits" % (1 / (2 * half), ev[0], ev[1], math.sqrt(max(-ev[0], 0)),
                                               4e25 * math.sqrt(max(-ev[0], 0)) / math.log(10))


def c13(mut):
    """net handedness held = how many masses change sign from one side to the other. angle u from -pi/2 to pi/2"""
    rng = np.random.default_rng(1); ends = []

    def herm():
        A = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6)); return A + A.conj().T
    for _ in range(300):
        A0, A1, B1 = herm(), herm(), herm()
        full = (lambda u: A0 + A1 * np.cos(2 * u) + B1 * np.sin(2 * u))        # one value at each closed-angle place
        if mut:
            full = (lambda u: A1 * np.cos(u) + B1 * np.sin(u))
        ends.append(sum(np.linalg.eigvalsh(full(np.pi / 2)) < 0) - sum(np.linalg.eigvalsh(full(-np.pi / 2)) < 0))
    half = (np.sin(np.pi / 2) - np.sin(-np.pi / 2)) / 2; mirror = -np.sin(-np.pi / 2) == np.sin(np.pi / 2)
    ok = not any(ends) and half == 1 and mirror
    return ok, "300 random sets of six masses with one value at each place of a closed angle: net handedness %d in " \
        "all; 659's sin u: %d held, and sin(u + pi) = -sin u, so its two ends are one place only if the turn also " \
        "swaps left and right" % (sum(abs(z) for z in ends), half)


def c14(mut):
    out = []; ok = True
    H = quad(lambda t: 1 / math.sqrt(1 - t ** 4), 0, 1)[0]

    def bent(half):
        def z(c):
            return quad(lambda t: c * c / math.sqrt(1 - c ** 4 * t ** 4), 0, 1)[0]            # t = 1/r
        c = brentq(lambda c: z(c) - half, 1e-6, 1 - 1e-12) if half < H else 1.
        g = quad(lambda s: s * s * (1 / math.sqrt(1 - (c / s) ** 4) - 1), 1 + 1e-13, 40, limit=400)[0] + c ** 4 / 80
        return 8 * math.pi * g
    a, b = bent(.5), bent(H); ok = abs(a - 3.10) < .02 and abs(b - 19.4) < .1; least = 8 * math.pi * H / 3
    for nm, l, r, E in CASES:
        sig = 3 * C ** 4 / (4 * math.pi * G4 * l * l) * (1 if not mut else 2); u = sig * r ** 3 / E
        tube = E / (4 * math.pi * r * r * sig) / l; stay = (E / (least * sig)) ** (1 / 3) * 2 * H
        ok = ok and abs(tube - math.pi / 8) < .013              # pi/8 but for the brief's rounding
        out.append("%s: %.1e, %.1e of E; tube up to %.3f l; a join that does not shut only up to %.1e m = %.0f r_h" % (
            nm, a * u, b * u, tube, stay, stay / r))
    head = "touching discs of size r_h cost %.2f (gap r_h) and %.2f (2.62 r_h) push x r_h^3; " % (a, b)
    return ok, head + "; ".join(out)


CHECKS = [("C1 R-a", c1), ("C2 R-a", c2), ("C3 R-b", c3), ("C4 R-c", c4), ("C5 R-d", c5), ("C6 R-d", c6), ("C7 R-e", c7),
          ("C8 R-f", c8), ("C9 R-g", c9), ("C10 R-h", c10), ("C11 F-a", c11), ("C12 F-b", c12), ("C13 F-c", c13),
          ("C14 F-d", c14)]


def main():
    t0 = time.time(); mut = "--mutants" in sys.argv; good = 0
    for nm, fn in CHECKS:
        t = time.time()
        try:
            ok, text = fn(mut)
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError) as e:
            ok, text = False, "stopped: %s" % e
        good += (not ok) if mut else ok
        head = ("caught" if not ok else "MISSED") if mut else ("ok" if ok else "FAIL")
        print("[%s] %s (%.1f s) %s" % (head, nm, time.time() - t, text))
    print("%s: %d/%d in %.0f s" % ("mutants caught" if mut else "selftest", good, len(CHECKS), time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
