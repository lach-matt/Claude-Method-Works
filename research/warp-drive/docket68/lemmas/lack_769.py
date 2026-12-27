#!/usr/bin/env python3
"""lack_769.py -- items 769 to 772, "not a place, but a lack of a place".  The page is LACK-769.md.

Units: hbar = c = 1; r_h = 1 the README's radius; E = 3 pi r_h^2/(8 G5), l5^3 = G5, r_h = 1.52e9 l5 (a body); a clock is
r_h/c.  The bubble: fS = 1 - s/r, fB = 1 - b/r, gate q = sqrt(1 - s/b), the planes L = 2 pi b/q apart (LEAK-767).
  exact (sympy or closed form): A1 B1 F1 G1 H1 H4 H5 N4 C1 D1 D2.  computed: B2 F2 N1 N2 N3.  estimate: H2.
  read: the record's figures (LEAK-767, MEET-742, OPEN-CHARGES-761, SKIN-760, HOLD-736); print: see the page.
  assumed: Einstein's law, round still shapes; thin sheets; the bulk's own bend left out near a throat (r_h/l).
  N1 is a second hand on MEET-742's C8, C9 and C12, by another road (a line of least energy in the half plane).
  N2, N3: the sheet and its own lines, both free to move, to second order; test: a neck moved bodily costs nought.
Run: python3 lack_769.py [--selftest | --mutants]      (some 5 s and 5 s; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.linalg import eig_banded
from scipy.optimize import brentq, minimize_scalar

PI, RH, AL = math.pi, 1.52e9, 1 / 137.036
A, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)                              # metres: the mouths, and l
LP, WRITE = 1.616255e-35, 9.3e28                                                # Planck's length (m); a write, clocks


def a1(mut=False):
    """what counts missing middles only: Gauss-Bonnet's sum over a still moment dl^2 + r^2 dO3, and its law on light"""
    x, l, al = sp.symbols("x l alpha"); r = sp.sqrt(1 + l ** 2)
    dens = -24 * sp.diff(r, l, 2) * (1 - sp.diff(r, l) ** 2)                    # r^3 GB4
    whole = sp.simplify(2 * sp.pi ** 2 * sp.integrate(sp.simplify(dens), (l, -sp.oo, sp.oo)))
    R, N, B = (sp.Function(n)(l) for n in "RNB")                                # B: the length's own scale, for p along
    d = lambda u: sp.diff(u, l) / B
    act = N * B * (6 * (-R ** 2 * d(d(R)) + R * (1 - d(R) ** 2)) - 24 * al * d(d(R)) * (1 - d(R) ** 2))
    eul = lambda f: sum((-1) ** k * sp.diff(sp.diff(act, sp.diff(f, l, k)), l, k) for k in range(3))
    at = {sp.diff(R, l, 2): x, sp.diff(R, l): 0, sp.diff(N, l, 2): 0, sp.diff(N, l): 0}
    put = lambda e: sp.simplify(e.subs(B, 1).doit().subs(at).subs({N: 1}))
    rho, pr = put(eul(N)) / (2 * R ** 3), -put(eul(B)) / (2 * R ** 3)           # kappa^2 rho, kappa^2 p along
    fac = sp.simplify((rho + pr) / (-3 * x / R) if not mut else (rho - pr) / (-3 * x / R))
    ok = whole == -64 * sp.pi ** 2 and sp.simplify(fac - 1 - 4 * al / R ** 2) == 0
    return ok, "Gauss-Bonnet's sum is -32 pi^2 for each missing middle, whatever the shape; as a law it weighs %.1e E " \
        "a pair (alpha = l5^2), and light at a throat reads the need times 1 + 4 alpha/a^2, %.1e off" % (
            32 / 3 / RH ** 2, 4 / RH ** 2)


def b1(mut=False):
    """own road to the weight: the first law, dM = (the pull between the planes) dL, the lines kept"""
    b, p, G, q = sp.symbols("b p G q", positive=True); s = p ** 2 / b
    L = 2 * sp.pi * b ** 2 / sp.sqrt(b ** 2 - p ** 2); M = 2 * L * (2 * s + b) / (4 * G) * (1 if not mut else b)
    pull = 2 * (s + 2 * b) / (4 * G)                                            # read off far away: c_t - 2 c_y
    law = sp.simplify(sp.diff(M, b) / sp.diff(L, b) - pull)
    inE = sp.simplify((M / (3 * sp.pi / (8 * G))).subs(p, b * sp.sqrt(1 - q ** 2)).subs(b, 1))
    ok = law == 0 and sp.simplify(inE - sp.Rational(8, 3) * (3 - 2 * q ** 2) / q) == 0
    return ok, "the first law holds, so the weight (8/3)(3 - 2q^2)/q E is right; the tube pulls the planes together, " \
        "always, by (4/3 pi)(3 - q^2) E/r_h"


def march(V, w, x):
    """light's wave over a hill, Numerov, from the left (out) to the right (in); the part that gets over"""
    h = x[1] - x[0]; f = 1 + h * h / 12 * (w * w - V); k = math.sqrt(w * w - V[0]); a, b = 1 + 0j, np.exp(-1j * k * h)
    g = 12 - 10 * f
    for i in range(1, len(x) - 1):
        a, b = b, (g[i] * b - f[i - 1] * a) / f[i + 1]
    k = math.sqrt(w * w - V[-1]); return 1 / abs(((a + b) / 2 + (b - a) / h / (-1j * k)) / 2) ** 2


def b2(mut=False):
    out = []
    for q2 in (1., .5, .1):
        s = np.linspace(0, 8, 40001); J = 2 * (1 + s * s) ** 1.5 / (q2 + s * s)
        x = np.concatenate([[0], np.cumsum((J[1:] + J[:-1]) / 2 * np.diff(s))])
        g = np.linspace(-.98 * x[-1], .98 * x[-1], 12001)
        out.append(march(np.interp(abs(g), x, (2 if not mut else 6) * (q2 + s * s) / (1 + s * s) ** 3), 1.03, g))
    return out[0] < .05 and abs(out[1] - .68) < .01 and out[2] > .99, "own road to the light: %.1f, %.1f and " \
        "%.1f in 100 of " \
        "the README's colour get over at a gate of 1, 0.71 and 0.32" % tuple(100 * t for t in out)


def f1(mut=False):
    """one bulk field like light: its magnetic lines through the S^2 hold the bubble, its electric ones through the
    S^3 are the c/r^4 of the skin and of claim B: R_AB = F_AC F_B^C - g F^2/6 (kappa5 = 1)"""
    t, r, y, th, ph, z = sp.symbols("t r y theta phi psi"); s, b, m, c = sp.symbols("s b m c", positive=True)

    def left(g, F, X):
        n = 5; gi = g.inv()
        G = [[[sum(gi[i, d] * (sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d]))
                                        for d in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
        up = gi * F * gi; sq = sum(F[i, j] * up[i, j] for i in range(n) for j in range(n)); out = []
        for j in range(n):
            R = sum(sp.diff(G[i][j][j], X[i]) - sp.diff(G[i][j][i], X[j]) + sum(
                G[i][i][e] * G[e][j][j] - G[i][j][e] * G[e][i][j] for e in range(n)) for i in range(n))
            FF = sum(F[j, i] * F[j, k] * gi[i, k] for i in range(n) for k in range(n))
            out.append(sp.simplify(R - FF + g[j, j] * sq / 6))
        return out
    fS, fB = 1 - s / r, 1 - b / r; P = sp.sqrt(3 * s * b / 2) * sp.sin(th); F = sp.zeros(5); F[3, 4], F[4, 3] = P, -P
    one = left(sp.diag(-fS, 1 / fS / fB, fB, r ** 2, r ** 2 * sp.sin(th) ** 2), F, [t, r, y, th, ph])
    f = 1 - m / r ** 2 + c / r ** 4; e = sp.sqrt((6 if not mut else 3) * c) / r ** 3; H = sp.zeros(5)
    H[0, 1], H[1, 0] = e, -e
    two = left(sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(z) ** 2, r ** 2 * sp.sin(z) ** 2 * sp.sin(th) ** 2), H,
            [t, r, z, th, ph])
    return all(v == 0 for v in one + two), "one field like light, free in the bulk, does both: magnetic lines " \
        "through the " \
        "planes' sphere (P^2 = 3sb/2) and electric ones through the round three-sphere (c/r^4)"


def f2(mut=False):
    """how many lines, n = 2 r_h sqrt(3 (1 - q^2) g^2/(16 pi l5^3)), and what lines kept on our plane can weigh"""
    n = lambda g, q: 2 * RH * math.sqrt(3 * (1 - q * q) * g / (16 * PI)) * (1 if not mut else 1e6)
    nat = n(1, .5); own = [n(4 * PI * AL * l * RH / a, .5) for l, a in zip(ELL, A)]
    kept = [m ** 2 / (8 * AL) * 2 / (3 * math.log(2) / (4 * PI) * 2.5e28) for m in (2.9e9, 1.2e8)]
    return 5e8 < nat < 8e8 and 5e16 < own[0] < 8e16 and max(kept) < 1e-6, "lines at a gate of 0.5: %.0e if the " \
        "field's strength " \
        "is l5's own, %.0e to %.0e if it is as weak as our light spread over l; the strongest kept on the planes " \
        "weigh " \
        "%.0e and %.0e E" % (nat, *own, *kept)


def pinned(m, L, v0, v1):
    """energy of a still field between the planes, pinned to v0 and v1"""
    k = (v1 - v0 * math.cosh(m * L)) / math.sinh(m * L)
    return quad(lambda y: .5 * (m * (v0 * math.sinh(m * y) + k * math.cosh(m * y))) ** 2
                + .5 * (m * (v0 * math.cosh(m * y) + k * math.sinh(m * y))) ** 2, 0, L)[0]


def h1(mut=False):
    m, L, d = .3, 1.7, 1e-3; e = lambda L: pinned(m, L, 1, 1); o = lambda L: pinned(m, L, 1, -1 if not mut else 1)
    ok = abs(e(L) - m * math.tanh(m * L / 2)) < 1e-9 and abs(o(L) - m / math.tanh(m * L / 2)) < 1e-9
    pull, push = -(e(L + d) - e(L - d)) / 2 / d, -(o(L + d) - o(L - d)) / 2 / d
    m, ve, vo = 1e-3, 1., 1e-3; tot = lambda L: pinned(m, L, ve, ve) + pinned(1e-6, L, vo, -vo)
    x = minimize_scalar(tot, bounds=(.2, 20), method="bounded").x
    return ok and pull < 0 < push and abs(x / (2 * vo / (m * ve)) - 1) < .01, "a field pinned to the same value " \
        "on both planes " \
        "pulls them together (%.3f), one whose value turns its sign pushes them apart (+%.3f); together they hold L = " \
        "2 v'/(m v), v' the turned one" % (pull, push)


def h2(mut=False):
    """the empty-space pull between two such planes: gravity's five kinds, mirror planes; the time to fall together"""
    u = 5 * 3 * 1.0369278 / (8 * PI ** 2) / 16                                  # V = -u/L^4
    fall = lambda x: x / math.sqrt(u * 8 * PI) * (x * RH) ** 1.5 * (1 if not mut else 1e20)     # clocks, L = x r_h
    near = brentq(lambda z: fall(math.exp(z)) - WRITE, 0, 60); sig = [3 / (4 * PI * LP ** 2 * l * l) for l in ELL]
    sh = [u / (2 * PI * a) ** 4 / s for a, s in zip(A, sig)]; far = [fall(l / 2 / a) for l, a in zip(ELL, A)]
    # sheets free to move, D = 4.2, half the push
    free = [4.2 / math.sqrt(8 * u / (4.2 * a) ** 4 / s) for a, s in zip(A, sig)]
    return 1e15 < fall(2 * PI) < 1e17 and 5e5 < math.exp(near) < 2e6 and min(far) > WRITE and max(sh) < 1e-15, \
        "empty space pulls the planes together with %.0e and %.0e of our plane's own push at L = 2 pi r_h, and " \
        "they'd meet in " \
        "%.0e clocks; from L = %.0e r_h on it takes longer than a write; at l/2 %.0e and %.0e clocks. " \
        "Sheets free to move, 4.2 r_h apart: %.0e and %.0e clocks at the soonest" % (
            *sh, fall(2 * PI), math.exp(near), *far, *free)


def h4(mut=False):
    """two flat planes that both push as ours, facing: horospheres of the bent bulk, l = 1.  c = exp(D/2)"""
    c = 7.; R = math.sqrt(c * c - 1)
    s1 = lambda t: brentq(lambda s: math.cos(t) + math.cos(s) - c * math.sin(s), 1e-12, PI / 2)
    # leaves at -t, comes at +t, midway in time
    t = brentq(lambda t: 2 * t - (PI - 2 * s1(t)), .1, PI / 2 + .1)
    T = 2 * math.sin(t) / math.sin(s1(t)); want = 2 * (c - 1) if not mut else 2 * R
    last = brentq(lambda t: t - s1(t), .01, 1.5); tau = math.sin(last) / math.sin(s1(last))
    ck = [l / a for l, a in zip(ELL, A)]
    return abs(T - want) < 1e-9 and abs(tau - 1) < 1e-9, "if both push as ours: light midway in time takes " \
        "2l(e^(D/2l) - 1), " \
        "and the last that ever gets over leaves l/c after their nearest moment, whatever D: %.0e and %.0e " \
        "clocks" % tuple(ck)


def h5(mut=False):
    """still and flat: A'/A steps down by kappa^2 sigma/3 at a sheet and can't rise between; two like sheets, " \
        "unbent strip"""
    lo, D, G, y, sg = sp.symbols("l_o D G5 y sigma", positive=True)             # kappa^2 = 8 pi G5
    jump = 8 * sp.pi * G * sg / 3; s = sp.symbols("s")
    sol = sp.solve([1 / lo - s - jump, s + 1 / lo - jump], [s, sg], dict=True)[0]
    reach = 2 * sp.integrate(sp.exp(-2 * y / lo), (y, 0, sp.oo)) + D * (1 if not mut else 0)
    ok = sol[s] == 0 and sp.simplify(sol[sg] - 3 / (8 * sp.pi * G * lo)) == 0 and sp.simplify(reach - lo - D) == 0
    return ok, "two sheets with one like push stand still at any D if the strip between is unbent: outside reach l_o, " \
        "G = G5/(l_o + D). Two MIRROR planes can't: their pushes must add to nought or less"


# ------------------------------------------------- the neck: our sheet runs on into theirs, magnetic lines on it
# throat radius 1, push 1, field B = b/r^2 (b: the field over the plane's own scale, x = b^2/2 its weight over the push)
_x, _e, _k1, _k2, _B = sp.symbols("x e k1 k2 B")
_A, _C = 1 - _x * _k1, 1 - _x * _k2
_SUM = {"plain": _A * _C ** 2 * (1 + (_B + _e) ** 2 / _C ** 4 / 2),
        "676": _A * _C ** 2 * sp.sqrt(1 + (_B + _e) ** 2 / _C ** 4)}
_CO = {n: [sp.lambdify((_k1, _k2, _B), sp.diff(g, *v).subs({_x: 0, _e: 0}), "numpy") for v in (
    (_x, _x), (_x, _e), (_e, _e), (_x,))] for n, g in _SUM.items()}


def shape(kind, b, S, n):
    """r and the two bends along the sheet; the line of least W = r^2 (sheet and lines together)"""
    W, Wp = (lambda r: r * r + b * b / 2 / r ** 2, lambda r: 2 * r - b * b / r ** 3) if kind == "plain" else (
        lambda r: np.sqrt(r ** 4 + b * b), lambda r: 2 * r ** 3 / np.sqrt(r ** 4 + b * b))
    W0 = W(1.); so = solve_ivp(lambda s, y: [y[1], W0 ** 2 / W(y[0]) ** 3 * Wp(y[0])], (0, S), [1., 0],
                               t_eval=np.linspace(0, S, n + 1), rtol=1e-11, atol=1e-13); r, rp = so.y; z = W0 / W(r)
    m = lambda a: np.r_[a[:0:-1], a]
    return m(r), m(-W0 * Wp(r) / W(r) ** 2 * rp * rp - W0 ** 2 / W(r) ** 3 * Wp(r) * z), m(z / r), S / n


def system(kind, b, l, S, n):
    """second-order sums for a shake of the sheet (xi) and of its own lines (a), l lobes: weights, hills, coupling"""
    r, k1, k2, h = shape(kind, b, S, n); B = b / r ** 2; L = l * (l + 1); one = np.ones_like(r); q = np.sqrt(1 + B * B)
    T, N, F = (1 + B * B / 2, 1 - B * B / 2, one) if kind == "plain" else (q, 1 / q, 1 / q)
    c = [g(k1, k2, B) * one for g in _CO[kind]]
    return r, h, r * r * T, r * r * c[0] + L * N, L * F, L * L / r ** 2 * c[2], L * c[1], abs(c[3]).max()


def lowest(kind, b, l, S=24., n=600, free=False):
    r, h, M1, V1, M2, V2, X, res = system(kind, b, l, S, n); m = len(r)
    def tri(M):
        k = (M[1:] + M[:-1]) / 2 / h ** 2; d = np.zeros(m); d[1:] += k; d[:-1] += k; return d, k
    (d1, e1), (d2, e2) = tri(M1), tri(M2)
    if l == 0:
        a = np.zeros((2, m)); a[1] = (d1 + V1) / M1; a[0, 1:] = -e1 / np.sqrt(M1[1:] * M1[:-1])
    else:
        a = np.zeros((3, 2 * m)); a[2, 0::2] = (d1 + V1) / M1; a[2, 1::2] = (d2 + V2) / M2
        a[1, 1::2] = 0 if free else X / np.sqrt(M1 * M2)
        a[0, 2::2] = -e1 / np.sqrt(M1[1:] * M1[:-1]); a[0, 3::2] = -e2 / np.sqrt(M2[1:] * M2[:-1])
    return eig_banded(a, select="i", select_range=(0, 0), eigvals_only=True)[0], res


def gap(kind, b):
    if kind == "676":
        return 2.62205755 * math.sqrt(1 + b * b)
    W = lambda r: r * r + b * b / 2 / r ** 2; W0 = W(1.)
    g = lambda u: 2 * u * W0 / math.sqrt((W(1 + u * u) - W0) * (W(1 + u * u) + W0)) if u > 1e-5 else 2 * W0 / math.sqrt(
        2 * W0 * (2 - b * b))
    return 2 * (quad(g, 0, 1)[0] + quad(g, 1, 60)[0] + 2 * W0 / 60 ** 2 / 2)


def bill(kind, b):
    """energy over two flat sheets with no lines, in push x radius^3"""
    W = (lambda r: r * r + b * b / 2 / r ** 2) if kind == "plain" else (lambda r: math.sqrt(r ** 4 + b * b)); W0 = W(1.)
    g = lambda u: 2 * u * (W(1 + u * u) / math.sqrt((1 - W0 / W(1 + u * u)) * (1 + W0 / W(1 + u * u)))
                           - (1 + u * u) ** 2)
    return 8 * PI * (quad(g, 1e-4, 1)[0] + quad(g, 1, 7, epsabs=1e-7)[0] + quad(g, 7, 40, epsabs=1e-4)[0] - 1 / 3)


def n1(mut=False):
    edge = brentq(lambda b: (gap("plain", b + 1e-3) / (1 if not mut else b) - gap("plain", b - 1e-3)) if mut else
                  (gap("plain", b + .01) * (bbar(b + .01)) - gap("plain", b - .01) * bbar(b - .01)), .6, 1.1)
    bare = lowest("plain", 1e-6, 0)[0]; e = [bill("plain", 1e-6), bill("676", 1.), bill("676", 1.5)]
    unit = [1.5 / (PI * PI) * (2 / 3) * a / l for a, l in zip(A, ELL)]           # half the lone plane's push, in E
    sig = [3 / (8 * PI * LP ** 2 * l * l) for l in ELL]
    n = [math.sqrt(16 * PI * AL * s) * a * a for s, a in zip(sig, A)]
    ok = abs(edge ** 2 / 2 - .284) < .002 and abs(1 / math.sqrt(-bare) - .875) < .01 and abs(e[0] - 10.98) < .02
    return ok, "bare it is off e-fold in %.3f clocks. Plain law: stands from lines of %.3f of the push up to 1, " \
        "D from 3.41 up. " \
        "676's law: from b = 1, D from %.2f; at b = 1.5 D = %.2f. Bill %.0f to %.0f units: %.0e to %.0e E, %.0e " \
        "to %.0e E. " \
        "Lines %.1e to %.1e, %.1e to %.1e" % (1 / math.sqrt(-bare), edge ** 2 / 2, gap("676", 1.), gap("676", 1.5),
                e[1], e[2],
                                              *[u * v for u in unit for v in e[1:]], *[k * f for k in n for f in (1,
                                              1.5)])


def bbar(b):
    return b ** -.5                                                             # radius over the lines' own length


def n3(mut=False):
    """every shake, the lines answering too: l = 1 must give nought (the neck moved bodily), the rest above nought"""
    zero = [lowest("plain", b, 1, free=mut)[0] for b in (1e-6, .9)] + [lowest("676", 1.25, 1, free=mut)[0]]
    rnd = [lowest(k, b, 0)[0] for k, b in (("plain", .6), ("plain", .9), ("676", .8), ("676", 1.25))]
    lob = [lowest(k, b, l)[0] for k, b in (("plain", .9), ("plain", 1.3), ("676", 1.), ("676", 1.5)) for l in range(2,
            9)]
    # the long tube: k1 = 0, k2 = 1/r, B^2 = 2
    B2, L, r = sp.symbols("B2 L r", positive=True)
    mix = (2 * sp.sqrt(B2) * L / r ** 3) ** 2 / (2 * L ** 2 / r ** 4)
    dent = sp.simplify((1 / r ** 2 + 3 * B2 / 2 / r ** 2 - mix).subs(B2, 2))
    ok = dent == 0 and max(map(abs, zero)) < 1e-3 and rnd[0] < -.1 and rnd[2] < -.05 and min(rnd[1],
            rnd[3]) > -1e-3 and min(lob) > 0
    return ok and lowest("676", 1.25, 2)[1] < 1e-8, "every shake with 0 to 8 lobes, the lines answering: none " \
        "grows for " \
        "x = 0.41 and 0.85 (plain law) or b = 1, 1.25 and 1.5 (676's); too few lines: round shakes run off, " \
        "e-fold %.1f and " \
        "%.1f clocks" % (1 / math.sqrt(-rnd[0]), 1 / math.sqrt(-rnd[2]))


def over(kind, b, w, S=60., n=5000):
    """light with one lobe whose own lines lie along the sheet's lines mixes with shakes of the sheet itself"""
    r, h, M1, V1, M2, V2, X, _ = system(kind, b, 1, S, n); s = np.linspace(-S, S, len(r)); R = r[-1]
    f = [CubicSpline(s, q) for q in (1 / M1, V1 - w * w * M1, X, 1 / M2, V2 - w * w * M2)]
    H = lambda sg: (np.exp(sg * 1j * w * R) * (1 + sg * 1j / w / R),
            np.exp(sg * 1j * w * R) * (sg * 1j * w - 1 / R - sg * 1j / w / R ** 2))
    (go, dgo), (gi, dgi) = H(1), H(-1); m1, m2, u = M1[-1], M2[-1], math.sqrt(2)

    def rhs(t, y):
        a, p, x, d, e = [q(t) for q in f]; Y = y.reshape(4, 2)
        return np.concatenate([a * Y[1], p * Y[0] + x * Y[2], d * Y[3], x * Y[0] + e * Y[2]])
    y0 = np.array([[go / R, 0], [m1 * (dgo / R - go / R ** 2), 0], [0, go / u], [0, m2 * dgo / u]], complex)
    y = solve_ivp(rhs, (S, -S), y0.reshape(-1), rtol=1e-8, atol=1e-10, method="DOP853").y[:, -1].reshape(4, 2)
    A1 = np.array([[gi / R, go / R], [-(dgi / R - gi / R ** 2), -(dgo / R - go / R ** 2)]])
    A2 = np.array([[gi, go], [-dgi, -dgo]]) / u
    I = np.array([[np.linalg.solve(A1, [y[0, j], y[1, j] / m1]),
            np.linalg.solve(A2, [y[2, j], y[3, j] / m2])] for j in (0, 1)])
    t = np.linalg.inv(I[:, :, 0].T); back = I[:, :, 1].T @ t
    return abs(t[1, 1]) ** 2, abs(t[0, 1]) ** 2, abs(back[1, 1]) ** 2, abs(back[0, 1]) ** 2


def lone(kind, b, w, l=1, spin0=False, S=60., n=6000):
    """the waves that don't mix: light of the other kind (l = 1), and a field that is one number (l = 0 allowed)"""
    r, _, _, h = shape(kind, b, S, n)
    p = np.sqrt(1 + b * b / r ** 4) if kind == "676" and not spin0 else np.ones_like(r)
    V = l * (l + 1) / r ** 2 / p + (np.gradient(np.gradient(r, h), h) / r if spin0 else 0)
    s = np.linspace(-S, S, len(r))
    a, q = CubicSpline(s, 1 / p), CubicSpline(s, V - w * w * p); k = math.sqrt(w * w - V[-1])
    y = solve_ivp(lambda t, y: [a(t) * y[1], q(t) * y[0]], (S, -S), [1 + 0j, 1j * k * p[-1]], rtol=1e-10, atol=1e-12,
                  method="DOP853").y[:, -1]
    return 1 / abs((y[0] + y[1] / p[0] / (1j * k)) / 2) ** 2


def n2(mut=False):
    m = over("676", 1.25, 1.03); m2 = over("plain", .9, 1.03); lon = [lone("676", b, 1.03) for b in (1., 1.25, 1.5)]
    pl = lone("plain", .9, 1.03), lone("plain", .9, 1.7)
    num = lone("676", 1.25, 1.03, 0, True), lone("676", 1.25, 1.5, 0, True)
    old = lone("plain", .9, 1.03, 0, True), m2[1], m2[0]
    slow = [lone("plain", .9, w, S=300.) / w ** 6 for w in (.1, .2)]
    green = [3 * slow[0] * (2 * PI * a / 5.3e-7) ** 4 for a in A]
    tot = sum(m) if not mut else sum(m[:3])
    ok = abs(tot - 1) < 1e-3 and abs(sum(m2) - 1) < 1e-3 and min(lon) > .7 and pl[0] < .12 and pl[1] > .9 and num[0] > .8
    old = [100 * v for v in old]
    return ok and abs(slow[0] / slow[1] - 1) < .1 and old[0] > 70, "over, at the README's colour 1.03: a " \
        "one-number field %.0f in 100 (%.0f at 1.5); " \
        "light of one kind %.0f, %.0f, %.0f (b = 1, 1.25, 1.5; plain law %.0f, and %.0f at 1.7); of the other " \
        "kind %.0f, and %.0f more " \
        "come out as shakes of the sheet (plain law %.0f; %.0f and %.0f). Green light on the mouth's face: 1 " \
        "part in %.0e, %.0e" % (
            *[100 * v for v in num], *[100 * v for v in lon], *[100 * v for v in pl], 100 * m[0], 100 * m[1],
            old[0], old[2], old[1],
            *[1 / g for g in green])


def n4(mut=False):
    """nothing below nought: any light ray k that meets the sheet's push and lines; what the sheet itself reads"""
    rng = np.random.default_rng(1); low = 9.
    for _ in range(4000):
        v = rng.normal(size=4); v /= np.linalg.norm(v); b = rng.uniform(0, 1.5)  # v: along, round, round, off the sheet
        push = v[3] ** 2 * (1 if not mut else -1); lines = b * b * (v[1] ** 2 + v[2] ** 2); low = min(low, push + lines)
    read = [-4 * (1 - x) / (1 + x) for x in (0, .5)] + [-4 / (1 + 1.25 ** 2)]
    r, k1, k2, h = shape("676", 1.25, 1., 2000); i = len(r) // 2; rpp = (r[i + 1] - 2 * r[i] + r[i - 1]) / h ** 2
    return low >= 0 and abs(-2 * rpp - read[2]) < 1e-3, "every ray meets nought or more, push and lines alike; " \
        "the README's own, " \
        "along the lines, meets nought. Our plane reads %.2f/a^2 bare, %.2f/a^2 with " \
        "the lines at b = 1.25" % (read[0], read[2])


def g1(mut=False):
    """each sheet's own measure of the bulk's one gravity: G_i = G5 A_i^2/(sum of A^2); a strip bent by s between them"""
    s, D, P, y = sp.symbols("s D P y", positive=True)                           # P = kappa^2 sigma/3
    l1, l2 = 1 / (P + s), 1 / (P - s); A2 = sp.exp(s * D)                       # 1/l1 - s = P = 1/l2 + s
    if mut:
        A2 = sp.exp(2 * s * D)
    ratio = sp.simplify(A2 ** 2 - sp.exp(2 * s * D)) == 0; far = [2 * 4.7 * a / l for a, l in zip(A, ELL)]
    return ratio and sp.simplify(1 / l1 - 1 / l2 - 2 * s) == 0 and max(far) < 2e-7, "own measures of one " \
        "gravity: alike if the " \
        "outsides are one bulk; else they differ by e^(2sD) at the most, 2D/l = %.0e and %.0e" % tuple(far)


def c1(mut=False):
    """an edge with nothing on it: K_ab - K h_ab = 0; and a tube cut round a line, whose turn round has K = -1/s"""
    k = sp.symbols("k0:4"); h = sp.diag(-1, 1, 1, 1); K = sp.diag(*k); tr = sum(h[i, i] * k[i] for i in range(4))
    free = sp.solve([K[i, i] - tr * h[i, i] for i in range(4)], k, dict=True) == [{q: 0 for q in k}]
    s = sp.symbols("s", positive=True); Kt = sp.diag(0, 0, 0, -1 / s); trt = -1 / s
    S = -(Kt - trt * h) if not mut else sp.zeros(4); mu = sp.simplify(2 * sp.pi * s * S[0, 0])
    return free and mu == 2 * sp.pi and S[3, 3] == 0, "an edge with nothing on it can't bend at all, so it is a " \
        "mirror; a hole " \
        "round a line needs an edge that weighs one full turn, above nought (kappa^2 mu = %s)" % mu


def d1(mut=False):
    """a slab s thick of the cold tube AdS2 (a/2) x S^3 (a), in s/(kappa^2 a^2): energy, push round, push along"""
    a = sp.symbols("a", positive=True); own = [3 / a ** 2, -1 / a ** 2, -3 / a ** 2]            # the sphere's own bend
    deep = [0, 4 / a ** 2, 0]; lines = [3 / a ** 2, 3 / a ** 2, -3 / a ** 2]                    # AdS2's; Q = 1
    whole = all(sp.simplify(o + d - l) == 0 for o, d, l in zip(own, deep, lines))
    skin = [-3, 1]; ok = whole and skin == [-own[0] * a ** 2, -own[1] * a ** 2] and lines[0] + lines[2] == 0
    if mut:
        ok = ok and [-lines[0] * a ** 2, -lines[1] * a ** 2] == skin
    return ok, "lines and bend of a slab cancel exactly. The skin is minus the sphere's OWN bend (-3, +1); lines " \
        "alone are " \
        "(-3, -3): the same weight, another push. And light reads the lines as nought, weight and pull together"


def d2(mut=False):
    """a slab with no lines' weight, their pull kept: q1 + q2 = s Q/a^5, push = density"""
    a, Q, q, s = sp.symbols("a Q q s", positive=True); M = 1 + Q - q ** 2; f = 1 - M / a ** 2 + Q / a ** 4
    V = f - (s * Q / (2 * a ** (5 if not mut else 3))) ** 2; at = {s: 2 * q / Q}
    Qs = sp.solve(sp.diff(V, a).subs(a, 1).subs(at), Q)[0]
    rate = sp.simplify(sp.diff(V, a, 2).subs(a, 1).subs(at).subs(Q, Qs) / 2); lobe = [4 - l * (l + 2) for l in (1, 2, 3)]
    return sp.simplify(Qs - 1 - 4 * q ** 2) == 0 and sp.simplify(rate - 4 + 24 * q ** 2) == 0 and lobe == [1, -4, -11], \
        "a slab whose lines pull but don't weigh stands at Q = 1 + 4 q1 q2, size s/(q1 + q2), round shakes at 2; " \
        "but two lobes " \
        "run off, rate^2 = %d" % lobe[1]


CHECKS = [("A1", a1), ("B1", b1), ("B2", b2), ("F1", f1), ("F2", f2), ("H1", h1), ("H2", h2), ("H4", h4), ("H5", h5),
          ("G1", g1), ("N1", n1), ("N2", n2), ("N3", n3), ("N4", n4), ("C1", c1), ("D1", d1), ("D2", d2)]


def main():
    if "--mutants" in sys.argv:
        got = []
        for n, fn in CHECKS:
            try:
                got.append((n, not fn(True)[0]))
            except Exception:                                                   # a crash counts as a failure
                got.append((n, True))
        print("  ".join("%s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got))); return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok; print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note), flush=True)
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
