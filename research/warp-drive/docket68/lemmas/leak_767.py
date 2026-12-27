#!/usr/bin/env python3
"""leak_767.py -- item 767, the lot "leak": gravity's own leak as the holder of the throat.  The page is LEAK-767.md.

Units: the throat's radius a = 1 on our plane, c = hbar = 1, a clock a/c.  E = 3 pi r_h^2/(8 G5), the README's energy.
The shape: ds2 = -fS dt2 + dr2/(fS fB) + fB dy2 + r2 dO2, fS = 1 - rS/r, fB = 1 - a/r, the planes at y = 0 and y = L.
  exact (sympy or closed form): X1 X2 X3 X5 X6 X9 K1 K2.   computed: X4 (shakes), X7 (light), B1 to B3 (own solver).
  estimates: C1 (lines kept on the planes), C2 (times), C3 (sizes), the one-loop tunnel's weight in X6.
  own solver (B): the still empty bulk over a point x of the plane.  Put x + i s for the place along the plane: the field
    equations become a wave evolution in the depth y, by leapfrog on its own light rays, second order.  Tested on X1.
  read: the record's figures (HOLD-736, AMOUNT-760, OTHERSIDE-684, OPEN-FIELDS-761); in print: see the page.
  assumed: round, still shapes; Einstein's law; mirror planes; the planes' own push and the bulk's bend left out (a/l).
Run: python3 leak_767.py [--selftest | --mutants]    (some 10 s each; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

PI = math.pi
RH = 1.52e9                                             # r_h in l5 (HOLD-736)
ERH = 3 * math.log(2) / (4 * PI) * 2.5e28               # E r_h/(hbar c), a body
A, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)      # metres: the small and the large mouth, and l
WRITE = (3.7e25, 9.3e28)                                # clocks
GN, C0 = 6.6743e-11, 2.99792458e8
KP, KQ = (1 + math.sqrt(3)) / 4, (1 - math.sqrt(3)) / 4


# ---------------------------------------------------------------------------------------------- the exact shape
def ricci(diag, x):
    """R_mm/g_mm of a diagonal metric, by the general formula"""
    n = len(x); g = sp.diag(*diag); gi = g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    return [sp.simplify(gi[b, b] * sum(sp.diff(G[a][b][b], x[a]) - sp.diff(G[a][b][a], x[b]) + sum(
        G[a][a][e] * G[e][b][b] - G[a][b][e] * G[e][b][a] for e in range(n)) for a in range(n))) for b in range(n)]


def x1(mut=False):
    t, r, y, th, ph = sp.symbols("t r y theta phi"); a = sp.symbols("a", positive=True)
    f = 1 - a / r if not mut else 1 - a ** 2 / r ** 2
    five = ricci([-1, 1 / f, f, r ** 2, r ** 2 * sp.sin(th) ** 2], [t, r, y, th, ph])
    four = ricci([-1, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2], [t, r, th, ph])
    half = 2 * sp.pi / sp.diff(f, r).subs(r, a)                                 # half the smooth period
    return all(z == 0 for z in five) and sp.simplify(sum(four)) == 0 and half == 2 * sp.pi * a, \
        "the bulk is empty, exactly; on each plane R4 = 0 and it reads p_r = %s/(8 pi G); smooth for L = %s" % (
            sp.factor(four[1]), half)


def x2(mut=False):
    """a still bulk with lines through the throat: Einstein and Maxwell, P^2 = 3 rS a/(2 kappa^2)"""
    t, r, y, th, ph = sp.symbols("t r y theta phi"); a, s = sp.symbols("a s", positive=True)
    fS, fB = 1 - s / r, 1 - a / r
    R = ricci([-fS, 1 / (fS * fB), fB, r ** 2, r ** 2 * sp.sin(th) ** 2], [t, r, y, th, ph])
    k = sp.Rational(3, 2) * s * a / r ** 4                                      # kappa^2 F_thph F^thph
    k = k * (1 if not mut else 2); F2 = 2 * k
    want = [-F2 / 6, -F2 / 6, -F2 / 6, k - F2 / 6, k - F2 / 6]                   # R_AB = F_AC F_B^C - g F^2/6
    q = sp.sqrt(1 - s / a)
    return all(sp.simplify(u - v) == 0 for u, v in zip(R, want)), "with lines: exact; the gate is %s, and L = 2 " \
        "pi a/gate" % q


def x3(mut=False):
    """weights: M = 2L (2 rS + a)/(4 G5); the hill of still pictures m = 2a - 2 pi a^2/L + k/a"""
    a, L, k, r, m, b = sp.symbols("a L k r m b", positive=True)
    f = 1 - m / r + (b + k * sp.log(r / a)) / r ** 2
    con = sp.simplify(-(sp.diff(f, r, 2) + 4 * sp.diff(f, r) / r + 2 * (f - 1) / r ** 2) - k / r ** 4)
    s = sp.solve([f.subs(r, a), sp.diff(f, r).subs(r, a) - 2 * sp.pi / L], [m, b], dict=True)[0]
    hill = sp.simplify(s[m] - (2 * a - 2 * sp.pi * a ** 2 / L + k / a)) == 0
    neutral = sp.solve(sp.diff(2 * a - 2 * sp.pi * a ** 2 / L, a), a)[0]
    top = float(PI / (3 * PI / 8)) if not mut else 2.0
    q = sp.symbols("q", positive=True); w = sp.Rational(8, 3) * (3 - 2 * q ** 2) / q
    ok = con == 0 and hill and sp.simplify(neutral - L / (2 * sp.pi)) == 0 and abs(top - 8 / 3) < 1e-12
    return ok, "it weighs 8/3 E (a/r_h)^2 bare, on the top of a hill; gate q: 8/3 (3-2q^2)/q: %.2f E at 0.71, " \
        "8/q cold" % \
        float(w.subs(q, 1 / sp.sqrt(2)))


def shake(q2, n=2500, xmax=30., charge=True):
    """lowest w^2 a^2/c^2 of round shakes, as seen in four dimensions with one field (the depth): own derivation"""
    rS, q, al = 1 - q2, math.sqrt(q2), 1 / math.sqrt(6)
    sc = max(q, .05); S = np.sinh(np.linspace(0, math.asinh(math.sqrt(xmax) / sc), n + 1)) * sc; dxds = lambda s: 2 * (
        1 + s * s) ** 1.5 / (q2 + s * s)

    def bg(s):
        r = 1 + s * s; fS, fB = (r - rS) / r, s * s / r; C = r * fB ** .25; Cr = fB ** .25 + .25 / r * fB ** -.75
        pC = -(math.sqrt(6) / 4) / (r * r * fB) / Cr; U = fB ** (-2 * al * -math.sqrt(6) / 4) / (2 * C ** 4)
        return C, fB ** .5 * fS, pC, U, Cr ** 2 * fS * fB ** .5
    sm = (S[1:] + S[:-1]) / 2; C, a2, pC, U, F = bg(sm); U = U * 1.5 * rS * (1 if charge else 0)
    V = a2 * (4 * al * al * U + 2 * C * (-2 * al * U) * pC - pC ** 2 * (1 - C * C * U))
    dx = np.diff(S) * dxds(sm); Cf = np.r_[0, bg(S[1:])[0]]; xc = np.cumsum(dx) - dx / 2; w = C * C * dx
    g = Cf[1:-1] ** 2 / np.diff(xc); d = np.zeros(n); d[:-1] += g; d[1:] += g; d[-1] += Cf[-1] ** 2 / (dx[-1] / 2)
    val, vec = eigh_tridiagonal(d / w + V, -g / np.sqrt(w[:-1] * w[1:]), select="i", select_range=(0, 0))
    mode = vec[:, 0] / np.sqrt(w); mode = mode * np.sign(mode[0])
    src = pC * a2 / F * np.cumsum(np.diff(Cf) / a2) / C ** 2                    # a stream of light along the planes
    return val[0], float((mode * src * w).sum())


def x4(mut=False):
    w0, push = shake(1.0); lo, hi = shake(.52)[0], shake(.45)[0]
    if mut:
        hi = shake(.45, charge=False)[0]
    edge = brentq(lambda z: shake(z, 1500, 200.)[0], .4, .6) if not mut else 0
    return abs(w0 + .7677) < 2e-4 and lo < 0 < hi and abs(edge - .5) < .01 and push < 0, \
        "bare: runs off e-fold in %.3f clocks, and light in the throat pushes it shut; lines steady it for a " \
        "gate under %.3f" % (
            1 / math.sqrt(-w0), math.sqrt(edge))


def x5(mut=False):
    """the way out: endless bulk on the far sides (flat there) makes our plane carry less than nought along the way"""
    a, r = sp.symbols("a r", positive=True)
    kth = -sp.sqrt(a / r ** 3); kr = sp.sqrt(a / r ** 3) / 2; tr = kr + 2 * kth  # Flamm's surface from inside
    gauss = sp.simplify(kr * kth + a / (2 * r ** 3)) == 0 and sp.simplify(kth ** 2 - a / r ** 3) == 0
    rho, pr = -tr, -(kr - tr)
    if mut:
        rho = tr
    nec = sp.simplify((rho + pr) / sp.sqrt(a / r ** 3))
    return gauss and nec == -sp.Rational(1, 2), "if the far sides are endless, our plane must carry rho + p = " \
        "%s sqrt(a/r^3)/(8 pi G5)" % nec


def x6(mut=False):
    """opening out of nothing: half of the five-dimensional round shape, L^3/(8 pi G5)"""
    L = 1.0; R = L / PI; S = 2 * PI ** 2 * R ** 3 / 4; half = S / 2 / 2
    law = L ** 3 / (8 * PI) if not mut else L ** 3 / 8
    B = [x ** 3 / (8 * PI) for x in (2 * PI * RH, ELL[0] / 2 / A[0] * RH, ELL[1] / 2 / A[1] * RH)]
    return abs(half - law) < 1e-12 and all(b > 1e27 for b in B), \
        "a tunnel out of nothing: exp(-%.0e), exp(-%.0e), exp(-%.0e) for L = 2 pi a, and l/2 (small, large)" % tuple(B)


def passes(w, q2):
    """light's simplest wave (l = 1) along the plane"""
    J = lambda s: 2 * (1 + s * s) ** 1.5 / (q2 + s * s); V = lambda s: 2 * (q2 + s * s) / (1 + s * s) ** 3
    S = math.sqrt(300 / w); k = math.sqrt(w * w - V(S))
    so = solve_ivp(lambda s, y: [J(s) * y[1], J(s) * (V(s) - w * w) * y[0]], (S, -S), [1 + 0j, 1j * k], rtol=1e-7,
                   atol=1e-9, method="DOP853")
    p, d = so.y[:, -1]; return 1 / abs((p + d / (1j * k)) / 2) ** 2


def x7(mut=False):
    T = [passes(1.03, 1 if not mut else .1), passes(2., 1), passes(1.03, .5), passes(1.03, .1)]
    F = lambda R: 2 * (math.sqrt(R * (R - 1)) + math.atanh(math.sqrt(1 - 1 / R))) - 2 * PI * math.sqrt(1 - 1 / R)
    cross = brentq(F, 1.5, 10)
    return T[0] < .06 and T[1] > .99 and .6 < T[2] < .75 and T[3] > .99 and 1.9 < cross < 1.93, \
        "light at 1.03 c/a gets over: %.0f in 100 bare, %.0f at a gate of 0.71, %.0f at 0.32; at 2 c/a bare: " \
        "%.0f; beyond r = " \
        "%.2f a the bulk is the shorter way" % (100 * T[0], 100 * T[2], 100 * T[3], 100 * T[1], cross)


def x9(mut=False):
    """a ring at P = (rP, half way): two sheets of X1 joined round it.  One full turn too much."""
    turn = 2 * PI if not mut else PI
    e = -4 * PI * turn / (8 * PI) / (3 * PI / 8)                                # E (R/r_h)^2, G5 = 1
    return abs(e + 8 / 3) < 1e-12, "with n's plane in another stretch of bulk: one ring a corridor, a full turn " \
        "too much, " \
        "%.2f E (R/r_h)^2, R >= a; at bend 1/l5^2 its radius is sqrt(2) l5" % e


# ---------------------------------------------------------------------------------------------- the break: own solver
def path(f, u0, x0, Y, n):
    u0 = np.array(u0, complex)
    if x0:
        u0 = solve_ivp(f, (0, x0), u0, rtol=1e-11, atol=1e-12, method="DOP853").y[:, -1]
    s = np.linspace(0, Y, n + 1)
    so = solve_ivp(lambda s, u: 1j * np.array(f(s, u)), (0, Y), u0, t_eval=s, rtol=1e-10, atol=1e-11, method="DOP853")
    return s[1], [np.r_[z[:0:-1].conj(), z] for z in so.y]


def like(M):
    """like weights by five-dimensional pull: N^2 = 1 - M/R^2, R4 = 0, throat at 1 (HOLD-736's shape is M = 1)"""
    c = math.sqrt(2 / M - 1)
    g1 = lambda R: c * (2 * R / M) / (2 * R * R / M - 1) ** 1.5
    return (lambda s, u: [u[1] * u[2], M * u[2] / u[0] ** 3, g1(u[0]) * u[1] / 2]), \
        [1, math.sqrt(1 - M), 0]


def march(R, N, h, dR=None, vmin=-9.):
    """depth by depth; returns depth, R, N, nu and the slopes over the point itself"""
    def F(U, Uy, Us):
        R, N, v = U; dNR = Uy[1] * Uy[0] - Us[1] * Us[0]; dRR = Uy[0] ** 2 - Us[0] ** 2
        LN, LR = -2 * dNR / R, (np.exp(2 * v) - dRR - R * dNR / N) / R
        return np.array([LR, LN, -(LN / N + 2 * LR / R) / 2])
    ds = lambda U: (U[:, 2:] - U[:, :-2]) / (2 * h)
    U0 = np.array([R, N, 0 * R]); V0 = np.zeros_like(U0) if dR is None else dR; U = U0[:, 1:-1]
    lap = U0[:, 2:] - 2 * U + U0[:, :-2]
    P, B = U0, U + h * V0[:, 1:-1] + .5 * (lap + h * h * F(U, V0[:, 1:-1], ds(U0))); out = []
    with np.errstate(all="ignore"):
        while B.shape[1] >= 5:
            old = P[:, 2:-2]; base = B[:, 2:] + B[:, :-2] - old; Us = ds(B); Uc = B[:, 1:-1]
            New = base + h * h * F(Uc, (Uc - old) / h, Us)
            for _ in range(3):
                New = base + h * h * F(Uc, (New - old) / (2 * h), Us)
            c = B.shape[1] // 2; mid = New[:, c - 1]
            out.append(np.r_[B[:, c], (mid - P[:, c + 1]) / (2 * h)].real); P, B = B, New
            if not np.all(np.isfinite(mid)) or mid[2].real < vmin or abs(mid[0]) > 1e3:
                break
    out = np.array(out); e = np.exp(out[:, 2])
    return h * (np.cumsum(e) - e / 2 + .5), out


def b1(mut=False):
    err = []
    for n in (400, 800):
        h, (R, G) = path(lambda s, u: [u[1], .5 / u[0] ** 2], [1, 0], 0, 1.5, n)
        d, o = march(R, 0 * R + 1, h, None if not mut else np.array([.1 * R, 0 * R, 0 * R])); r = abs(o[-1, 0])
        err.append(abs(d[-1] - math.sqrt(abs(r * (r - 1))) - math.atanh(math.sqrt(abs(1 - 1 / r)) if r > 1 else 0)))
    return err[1] < 1e-5 and 3 < err[0] / err[1] < 5, "the solver on the exact shape: the distance over the " \
        "throat is out by " \
        "%.0e and, twice as fine, %.0e" % tuple(err)


_S = {}


def strip(M, n=700):
    """the sheet over the throat: its distance, growth, half length along the plane, and the bill by far clocks"""
    if M in _S:
        return _S[M]
    f, u0 = like(M)

    def at(x, m=n, deep=-9.):
        h, (R, N, G) = path(f, u0, x, 3.2, m); d, o = march(R, N, h, None, deep); R, N, v, Ry, Ny, vy = o[-2]
        if not (R > 1.8 and abs(N) < .5 and v < -3 and abs(Ny / N / vy - 1) < .35):
            return None
        fl = np.array([-R * R * Ny, -R * R * N * vy, -R * N * Ry]) * 4 * PI; s = fl[0] + fl[1] + 2 * fl[2]
        return d[-2], fl / s, fl[1] + 2 * fl[2]            # the last: for the edge's own energy
    lo, hi = 0., 4.6
    for _ in range(7):
        m = (lo + hi) / 2; lo, hi = (m, hi) if at(m) else (lo, m)
    X, W = np.polynomial.legendre.leggauss(6); v = [(at(.97 * lo * (z + 1) / 2), w) for z, w in zip(X, W)]
    I = sum(q[2] * w for q, w in v if q) / sum(w for q, w in v if q) * lo; a0 = at(0., 1400, -8.)
    _S[M] = a0[0], a0[1], lo, -4 * I / (3 * PI ** 2)                            # two faces, two halves
    return _S[M]


def b2(mut=False):
    s = [strip(M) for M in (.05, .5, .998)]; p = s[2][1]
    dip = brentq(lambda r: r + math.log(r - 1), 1.01, 2)
    far = math.sqrt(dip * (dip - 1)) + math.atanh(math.sqrt(1 - 1 / dip))
    want = (KP, KP, KQ) if not mut else (.5, .5, 0)
    return max(abs(x - y) for x, y in zip(p, want)) < .004 and abs(s[0][0] - far) < .02 and s[0][2] < .07 and all(
        1.1 < z[0] < 1.3 for z in s) and .9 < -s[2][3] < 1.4 and s[0][3] > -.15, \
        "the old break lies %.2f, %.2f, %.2f a over the throat (gate 0.97, 0.71, 0.04); it is a sheet: clocks " \
        "and length " \
        "shrink as d^%.3f, the sphere grows as d^%.3f; its half length %.2f, %.2f, %.2f a and its bill by far " \
        "clocks %.2f, %.2f, " \
        "%.2f E go with the mouths' weight; as that goes to nought it is a point %.3f a off" % (
            s[0][0], s[1][0], s[2][0], p[0], p[2], s[0][2], s[1][2], s[2][2], s[0][3], s[1][3], s[2][3], far)


def b3(mut=False):
    """unlike weights, and lines kept on the plane: the break stays"""
    out = []
    for lam in (.1, .5):
        h, (R, G) = path(lambda s, u: [u[1], .5 / u[0] ** 2], [1, 0], 0, 1.569, 700); d, o = march(R,
            1 - lam + lam * G, h)
        out.append(d[-1])
    for M, p in ((.5, .3), (.95, .3)):
        nr = lambda R: M / R ** 3 / (1 - M / R ** 2); w = lambda R: 1 - M / R ** 2
        nn = lambda R: -3 * M / R ** 4 / w(R) - nr(R) ** 2
        acc = lambda R, V: (2 * (1 - V * V) / R ** 2 - 4 * nr(R) * V * V / R - 2 * nn(R) * V * V + 4 * p * p / R ** 8
                            ) / (4 / R + 2 * nr(R))
        f = lambda s, u: [u[1], acc(u[0], u[1])]
        h, (R, V) = path(f, [1, 0], .03, 3.1, 700); N = np.sqrt(w(R))
        for i in range(1, len(N)):
            N[i] = N[i] if abs(N[i] - N[i - 1]) <= abs(N[i] + N[i - 1]) else -N[i]
        N = N * np.sign(N[len(N) // 2].real); e = p / R ** 4; d, o = march(R, N, h, np.array([-e * R, e * N, e]))
        out.append(d[-1])
    return all(1.05 < z < (1.6 if not mut else 1.2) for z in out), "unlike weights (0.9 and 0.5 the gate): the " \
        "bulk ends %.2f, %.2f a " \
        "over the throat; with lines on our plane, like weights: %.2f and %.2f a" % tuple(out)


def k1(mut=False):
    """the sheet's own numbers"""
    p, q = KP, KQ; s1, s2 = 2 * p + 2 * q, 2 * p * p + 2 * q * q
    K = 4 * (2 * (p * (1 - p)) ** 2 + 2 * (q * (1 - q)) ** 2 + p ** 4 + q ** 4 + 4 * p * p * q * q)
    rho, px, pth = -(1 - p), 1 - p, 1 - q
    if mut:
        K *= 2
    norm = 1 - 2 * p > -1                                                       # both of a wave's ends there count
    return abs(s1 - 1) < 1e-12 and abs(s2 - 1) < 1e-12 and abs(K - 15 / 8) < 1e-12 and norm and p + 2 * q > 0, \
        "bend = sqrt(15/8)/d^2: it is 1/l5^2 at %.2f l5; an edge there carries rho = %.3f, p along = +%.3f, p " \
        "round = +%.3f, " \
        "all over 8 pi G5 d; light that leaves it opens (+%.3f/d)" % (K ** .25, rho, px, pth, p + 2 * q)


def k2(mut=False):
    """two rules for the place: full turns of angle against a clock moved out to the throat"""
    ring = 2 * PI if not mut else 2 * PI * RH; bend = 1 / RH ** 2
    return 1 < ring < 10 and 1e-19 < bend < 1e-18, "the ring's number is %.2f for every README; at the README's " \
        "own path the " \
        "bend is only %.0e of the bulk's limit" % (ring, bend)


def c1(mut=False):
    n = [math.sqrt(8 / 3 * ERH * 2 * al) for al in (1 / 128, 1 / 137)]
    tear = [32 * n[0] * (.19733 / (1e15 * a)) ** 2 / 4.54e5 ** 2 for a in A]
    if mut:
        n = [25000.] * 2
    return 1e13 < n[1] < 2e13 and min(tear) > 1e3, "lines kept on the planes: %.1e charges at the least " \
        "(record: 25,000); they " \
        "are %.0e and %.0e times too strong for empty space" % (n[0], *tear)


def c2(mut=False):
    g = math.sqrt(.76766); jit = math.log(RH ** 1.5) / g; kick = [math.log(w) / g for w in WRITE]
    apart = [math.sqrt(l * 2 * PI * a) / a for l, a in zip(ELL, A)]; far = [l / a for l, a in zip(ELL, A)]
    if mut:
        jit *= 1e25
    return 30 < jit < 40 and kick[1] < 80 and max(far) < 1e11 < WRITE[0], \
        "bare it lasts %.0f clocks from its own quantum unrest, %.0f to %.0f from the README's light; planes " \
        "that both push fly " \
        "apart in %.0e to %.0e clocks at L = 2 pi a, under %.0e at L = l/2" % (jit, *kick, *apart, far[1])


def c3(mut=False):
    big = [l / (4 * PI * a) for l, a in zip(ELL, A)]; gate = [1 / b for b in big]
    kg = [3 * a * C0 ** 2 / (4 * GN) for a in A]
    wide = [l / (4 * PI) for l in ELL]; blue = [1 / (RH * q) for q in gate]; load = [PI / (4 * w) / q ** 3 for w,
        q in zip(
        (2.2e28, 9.3e28), gate)]
    if mut:
        big = [1.] * 2
    return min(big) > 1e6 and 1e-10 < gate[1] < gate[0] < 1e-6 and blue[1] > 1 > blue[0], \
        "planes 2 pi a apart everywhere: gravity %.0e and %.0e times too strong; at L = l/2 the gate is %.1e, " \
        "%.1e, it weighs " \
        "%.0e, %.0e kg, light in it is %.0e, %.1f of the bulk's limit and weighs %.0e, %.1f of what the gate " \
        "bears; bare it would " \
        "be %.0e to %.0e m wide" % (*big, *gate, *kg, *blue, *load, *wide)


CHECKS = [("X1", x1), ("X2", x2), ("X3", x3), ("X4", x4), ("X5", x5), ("X6", x6), ("X7", x7), ("X9", x9), ("B1", b1),
          ("B2", b2), ("B3", b3), ("K1", k1), ("K2", k2), ("C1", c1), ("C2", c2), ("C3", c3)]


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        print("  ".join("%s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got))); return 0 if all(c for _,
            c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok; print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note), flush=True)
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
