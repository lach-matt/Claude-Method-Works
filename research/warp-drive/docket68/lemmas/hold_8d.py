#!/usr/bin/env python3
"""hold_8d.py -- item 727: can the 8D bulk's own pull, or a spinning hole, hold the early one-surface corridor?

What is computed, read and assumed.
  computed, exact or to 1e-12 (sympy; mpmath at 50 digits with central differences for curvature):
    A  the theorem's premises on the 8D shape g = eta/Omega^2, Omega = 1 + |z|/ell + (|w1|+|w2|+|w3|)/a:
       walls of positive tension keep null energy, thick or thin, kinks included (A1); spheres centred on our place
       have +-theta = 6/R exactly (A2), still positive for thick walls, zero for the marginal control (A3); with the
       exact lifted hole the far spheres are trapped down the walls and meet the horizon (A4); light reaches the
       shape's far edge in a finite affine length a (A5); Tangherlini and Myers-Perry lift exactly, the
       one-surface metric does not (A6).
    B  the construction: the trace-free family and its Ricci at the throat (B1); a corner of two or more walls puts
       no condition on the metric of the crossing, one wall does (B2); gravity's weight (2/15) a^3 and the forced
       growth of the bend (B3); the static bulk beside one wall of a 6D bulk, equations checked by brute force (B4)
       and marched for a homogeneous trace-free stand-in: it ends in a curvature singularity at conformal depth
       1.6 to 1.7 (L^3 rho^2)^(1/5) (B5); a body's numbers (B6, estimate).
    C  spin: Myers-Perry in five dimensions is Ricci-flat, also at r^2 < 0 (C1); the extremal two-spin hole, its
       area, spins and energy at fixed N (C2); the straight-in rays: closing, a focal surface at r = 0, twist in two
       of three sideways directions (C3); the inside (C4); the mirror of a plane turns a spin into the depth about
       (C5); one spin has no kappa = 0 at finite energy (C6).
    D  where the 8D curvature on the horizon reaches the 8D Planck size (D1).
  estimate: B6 (the stand-in's coefficient carried to three walls by the weight), the numbers of C6 and D1.
  assumed: general relativity in 8D with the 638 shape; r_h << ell; the walls cross at right angles; the lifted
    hole pinches off where its sphere is down to a (assumed). Recalled and NOT READ: the tower of outsides of an
    extremal hole, Aretakis-type instability, the Myers-Perry paper's account of r = 0 for one spin.
  READ: nothing new. The record's own reading of Chrusciel, Galloway and Solis 0808.3233 is in bulk/CENSOR5D.md.
Imports nothing from the record. Page: HOLD-8D-727.md.
python3 hold_8d.py [--selftest | --mutants]      (about 20 s; mutants about 30 s)
"""
import math
import sys

import mpmath as mp
import sympy as sp
from scipy.integrate import solve_ivp

sys.dont_write_bytecode = True
mp.mp.dps = 50
MUT = set()
RH_L5 = 1.52e9                                       # a body's r_h in l5 (the board's brief)
A_L5 = (1.53, 6.0)                                   # the walls' depth a in l5 (637)
N_BODY = 2.5e28
F = mp.mpf


# ---------------------------------------------------------------- curvature by numbers, any dimension
def geom(gf, X, h=F(10) ** -16):
    n = len(X); X = [F(x) for x in X]

    def sh(*pairs):
        d = list(X)
        for i, s in pairs:
            d[i] = d[i] + s * h
        return gf(d)
    g0 = gf(X); P = [sh((i, 1)) for i in range(n)]; M = [sh((i, -1)) for i in range(n)]; rg = range(n)
    dg = [[[(P[c][a][b] - M[c][a][b]) / (2 * h) for c in rg] for b in rg] for a in rg]
    dd = [[[[None] * n for _ in rg] for _ in rg] for _ in rg]
    for c in rg:
        for d in range(c, n):
            if c == d:
                m = [[(P[c][a][b] - 2 * g0[a][b] + M[c][a][b]) / h ** 2 for b in rg] for a in rg]
            else:
                q = [sh((c, s1), (d, s2)) for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
                m = [[(q[0][a][b] - q[1][a][b] - q[2][a][b] + q[3][a][b]) / (4 * h * h) for b in rg] for a in rg]
            for a in rg:
                for b in rg:
                    dd[a][b][c][d] = dd[a][b][d][c] = m[a][b]
    gi = mp.matrix(g0) ** -1
    Gl = [[[(dg[a][b][c] + dg[a][c][b] - dg[b][c][a]) / 2 for c in rg] for b in rg] for a in rg]
    Gu = [[[sum(gi[a, e] * Gl[e][b][c] for e in rg) for c in rg] for b in rg] for a in rg]

    def riem(a, b, c, d):
        return (dd[a][d][b][c] + dd[b][c][a][d] - dd[a][c][b][d] - dd[b][d][a][c]) / 2 + sum(
            Gl[e][b][c] * Gu[e][a][d] - Gl[e][b][d] * Gu[e][a][c] for e in rg)
    return g0, gi, Gu, riem


def ricci(gf, X):
    g0, gi, Gu, riem = geom(gf, X); rg = range(len(X))
    return g0, gi, [[sum(gi[a, c] * riem(a, b, c, d) for a in rg for c in rg) for d in rg] for b in rg]


def kretschmann(gf, X):
    g0, gi, Gu, riem = geom(gf, X); n = len(X); rg = range(n)
    Rl = [[[[riem(a, b, c, d) for d in rg] for c in rg] for b in rg] for a in rg]
    for pos in range(4):                              # raise one index at a time
        new = [[[[0] * n for _ in rg] for _ in rg] for _ in rg]
        for a in rg:
            for b in rg:
                for c in rg:
                    for d in rg:
                        idx = [a, b, c, d]; tot = 0
                        for e in rg:
                            if gi[idx[pos], e] != 0:
                                j = list(idx); j[pos] = e; tot += gi[idx[pos], e] * Rl[j[0]][j[1]][j[2]][j[3]]
                        new[a][b][c][d] = tot
        Rl, low = new, Rl if pos == 0 else low
    return sum(Rl[a][b][c][d] * low[a][b][c][d] for a in rg for b in rg for c in rg for d in rg)


def diag(vals):
    n = len(vals); g = [[F(0)] * n for _ in range(n)]
    for i, v in enumerate(vals):
        g[i][i] = v
    return g


def shape8(ell, a, eps, signs=(1, 1, 1, 1)):
    """flat 8D over Omega^2, walls of thickness eps: coordinates t, x1, x2, x3, z, w1, w2, w3"""
    def om(X):
        s = [signs[i] * mp.sqrt(X[4 + i] ** 2 + eps ** 2) for i in range(4)]
        return 1 + s[0] / ell + (s[1] + s[2] + s[3]) / a

    def gf(X):
        o = om(X); return diag([-1 / o ** 2] + [1 / o ** 2] * 7)
    return gf, om


def tangherlini(rh):
    def gf(X):
        t, r, ch, th, ph = X; f = 1 - rh ** 2 / r ** 2
        return diag([-f, 1 / f, r * r, r * r * mp.sin(ch) ** 2, r * r * mp.sin(ch) ** 2 * mp.sin(th) ** 2])
    return gf


def tracefree(rh, r0):
    def gf(X):
        t, r, ch, th, ph = X; f = 1 - rh ** 2 / r ** 2
        nn = f * (1 - r0 ** 2 / r ** 2) / (1 - 2 * rh ** 2 / (3 * r ** 2))
        return diag([-f, 1 / nn, r * r, r * r * mp.sin(ch) ** 2, r * r * mp.sin(ch) ** 2 * mp.sin(th) ** 2])
    return gf


def myers_perry(mu, a, b, usex=False):
    """coordinates t, r (or x = r^2), theta, phi, psi"""
    def gf(X):
        t, r, th, ph, ps = X; x = r if usex else r * r; s2, c2 = mp.sin(th) ** 2, mp.cos(th) ** 2
        sg = x + a * a * c2 + b * b * s2; de = (x + a * a) * (x + b * b) - mu * x
        om = [1, 0, 0, -a * s2, -b * c2]
        g = [[mu / sg * om[i] * om[j] for j in range(5)] for i in range(5)]
        g[0][0] -= 1; g[1][1] += sg / (4 * de) if usex else x * sg / de; g[2][2] += sg
        g[3][3] += (x + a * a) * s2; g[4][4] += (x + b * b) * c2
        return g
    return gf


def lift(gf5, a):
    def gf(X):
        g5 = gf5(X[:5]); o = 1 + (X[5] + X[6] + X[7]) / a; g = [[F(0)] * 8 for _ in range(8)]
        for i in range(5):
            for j in range(5):
                g[i][j] = g5[i][j] / o ** 2
        for i in range(5, 8):
            g[i][i] = 1 / o ** 2
        return g
    return gf


def maxabs(m):
    return max(abs(x) for row in m for x in row)


# ---------------------------------------------------------------- A: the theorem's premises in 8D
def part_a():
    c = []
    ell, a, eps = F(40), F("1.7"), F("0.05")
    signs = (1, 1, 1, 1) if "concave" not in MUT else (1, -1, 1, 1)
    gf, om = shape8(ell, a, eps, signs)
    worst, least = 0, 1
    for X, k in (([0.2, 0.3, -0.1, 0.5, 0.02, 0.01, -0.03, 0.04], [0.3, -0.2, 0.5, 0.1, 0.9, -0.4, 0.2]),
                 ([0.1, 0.0, 0.2, 0.1, 0.7, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0]),
                 ([0.0, 0.4, 0.1, 0.3, -0.5, 1.2, -0.02, 0.6], [0.1, 0.1, 0.1, 0.3, 0.2, 0.9, -0.5])):
        X = [F(str(x)) for x in X]; ks = [F(str(x)) for x in k]
        kv = [mp.sqrt(sum(x * x for x in ks))] + ks
        g0, gi, R = ricci(gf, X); o = om(X)
        rkk = sum(R[i][j] * kv[i] * kv[j] for i in range(8) for j in range(8))
        lens = [ell, a, a, a]
        want = 6 * sum(signs[i] * eps ** 2 / (X[4 + i] ** 2 + eps ** 2) ** F("1.5") / lens[i] * kv[4 + i] ** 2
                       for i in range(4)) / o
        worst = max(worst, abs(rkk - want)); least = min(least, rkk)
    c.append(("A1 walls, thick or thin, kinks included: R_kk = 6 sum Omega_ii k_i^2 / Omega, never negative for "
              "positive tension (least %.3g, error %.1e)" % (least, worst), worst < F(10) ** -12 and least >= 0))
    z, w1, w2, w3, ls, as_ = sp.symbols("z w1 w2 w3 ell a", positive=True)
    xs = sp.symbols("x1 x2 x3", real=True); X = list(xs) + [z, w1, w2, w3]
    Om = 1 + z / ls + (w1 + w2 + w3) / as_ + (w1 ** 2 / as_ ** 2 if "quadratic" in MUT else 0)
    rho = sp.sqrt(sum(q * q for q in X))
    H = sp.simplify(Om ** 7 * sum(sp.diff(Om ** -7 * Om * q / rho, q) for q in X) * rho)
    c.append(("A2 a sphere of radius R centred on our place: +-theta = 6/R exactly, at every point, in every "
              "octant (H R = %s)" % H, H == 6))
    e = sp.symbols("epsilon", positive=True)
    s = lambda u: sp.sqrt(u * u + e * e) - e
    Omt = 1 + s(z) / ls + (s(w1) + s(w2) + s(w3)) / as_
    Ht = sp.simplify(Omt - sum(q * sp.diff(Omt, q) for q in X))            # H R / 6 for thick walls
    lo = sp.limit(sp.limit(sp.limit(sp.limit(Ht, z, sp.oo), w1, sp.oo), w2, sp.oo), w3, sp.oo)
    marg = sp.simplify((Om - 1) - sum(q * sp.diff(Om - 1, q) for q in X))
    c.append(("A3 thick walls: H R/6 is never below %s, positive while the thickness is under ell a/(a + 3 ell)"
              "; control, a sphere centred where Omega = 0: %s, marginal" % (lo, marg),
              sp.simplify(lo - (1 - e / ls - 3 * e / as_)) == 0 and marg == 0))
    r = sp.symbols("r", positive=True); Rr = sp.symbols("R", positive=True)
    f = 1 - 1 / r ** 2; O3 = 1 + (w1 + w2 + w3) / as_; Y = [r, w1, w2, w3]
    Nn = sp.sqrt(4 * r * r * f + 4 * (w1 ** 2 + w2 ** 2 + w3 ** 2))
    nh = [2 * r * f / Nn, 2 * w1 / Nn, 2 * w2 / Nn, 2 * w3 / Nn]; sq = r ** 3 / sp.sqrt(f)
    Hh = O3 * sum(sp.diff(sq * nh[i], Y[i]) for i in range(4)) / sq - 6 * (nh[1] + nh[2] + nh[3]) / as_
    fn = sp.lambdify((r, w1, w2, w3, as_), Hh, "mpmath")
    near = float(fn(30.0 - 1e-13, 1e-6, 1e-6, 1e-6, 1e-3)) * 30.0 / 6.0
    vals = []
    for rr in (29.0, 20.0, 5.0):
        wv = math.sqrt((900.0 - rr * rr) / 3.0); vals.append(float(fn(rr, wv, wv, wv, 1e-3)) * 30.0 / 6.0)
    c.append(("A4 with the exact lifted hole (r_h = 1, a = 1e-3, R = 30) the far sphere is NOT untrapped: H R/6 = "
              "%.4f at our place, %s at r = 29, 20, 5 down the walls; and the horizon r = r_h runs to every depth, "
              "so every far sphere meets it. Premise W3 needs the hole pinched off" % (
                  near, ", ".join("%.0f" % v for v in vals)), abs(near - 1) < 2e-3 and max(vals) < 0))
    u = sp.symbols("u", positive=True)
    c.append(("A5 light reaches the shape's far edge (Omega -> infinity) in affine length a",
              sp.integrate(1 / (1 + u / as_) ** 2, (u, 0, sp.oo)) == as_))
    a8 = F("1.3"); pt = [0.3, 1.9, 0.8, 0.2, 0.5, 0.4, 1.1, 0.2]
    errs = []
    for g5 in (tangherlini(F(1)), myers_perry(F(3), F("0.7"), F("0.4"))):
        g0, gi, R = ricci(lift(g5, a8), pt)
        errs.append(maxabs([[R[i][j] + 21 / a8 ** 2 * g0[i][j] for j in range(8)] for i in range(8)]))
    tf = tracefree(F(1), F(1)) if "notflat" not in MUT else tangherlini(F(1))
    g0, gi, R = ricci(lift(tf, a8), pt); g5, gi5, R5 = ricci(tf, pt[:5])
    left = [[R[i][j] + 21 / a8 ** 2 * g0[i][j] for j in range(5)] for i in range(5)]
    d5 = maxabs([[left[i][j] - R5[i][j] for j in range(5)] for i in range(5)])
    c.append(("A6 the lift is exact for Tangherlini and Myers-Perry (errors %.0e, %.0e); for the one-surface metric "
              "it fails by exactly its own Ricci tensor (size %.3f)" % (errs[0], errs[1], maxabs(R5)),
              max(errs) < F(10) ** -12 and d5 < F(10) ** -12 and maxabs(R5) > 0.1))
    return c


# ---------------------------------------------------------------- B: the construction
def sym_ricci(d, X):
    n = len(X); g = sp.diag(*d); gi = g.inv(); rg = range(n)
    G = [[[sum(gi[a, e] * (sp.diff(g[e, b], X[c]) + sp.diff(g[e, c], X[b]) - sp.diff(g[b, c], X[e])) for e in rg) / 2
           for c in rg] for b in rg] for a in rg]
    ric = lambda b, c: sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c]) + sum(
        G[a][a][e] * G[e][b][c] - G[a][c][e] * G[e][b][a] for e in rg) for a in rg)
    return g, gi, [ric(i, i) for i in rg]


def march(L, rho=1.0, sign=1.0):
    """the static bulk beside one wall of a 6D bulk of radius L; on the wall -dt^2 + rho^2 (S^2 + H^2), still"""
    def rhs(y, u):
        al, g1, g2, p, s1, s2 = u; lw = L * math.exp(y); K = p + 2 * s1 + 2 * s2
        return [lw * v for v in (p, s1, s2, -K * p + (4 * p + K) / lw,
                                 sign * math.exp(-2 * g1) / rho ** 2 - K * s1 + (4 * s1 + K) / lw,
                                 -sign * math.exp(-2 * g2) / rho ** 2 - K * s2 + (4 * s2 + K) / lw)]
    ev = lambda y, u: min(u[1], u[2]) + 12
    ev.terminal = True
    s = solve_ivp(rhs, [0, 40], [0] * 6, events=ev, rtol=1e-11, atol=1e-13, method="DOP853")
    u = s.y[:, -1]; K = u[3] + 2 * u[4] + 2 * u[5]; lw = L * math.exp(s.t[-1])
    con = (2 * math.exp(-2 * u[1]) - 2 * math.exp(-2 * u[2])) / rho ** 2 - K * K + u[3] ** 2 + 2 * u[4] ** 2 \
        + 2 * u[5] ** 2 + 8 * K / lw
    return s.status, L * (math.exp(s.t[-1]) - 1), [u[3] / K, u[4] / K, u[5] / K], abs(con) / (K * K + 1e-300)


def part_b():
    c = []
    R, rh, r0, ch, th = sp.symbols("R r_h R_0 chi theta", positive=True); t, ph = sp.symbols("t phi")
    f = 1 - rh ** 2 / R ** 2; nn = f * (1 - r0 ** 2 / R ** 2) / (1 - 2 * rh ** 2 / (3 * R ** 2))
    g, gi, ric = sym_ricci([-f, 1 / nn, R ** 2, R ** 2 * sp.sin(ch) ** 2, R ** 2 * sp.sin(ch) ** 2 * sp.sin(th) ** 2],
                           [t, R, ch, th, ph])
    mix = [sp.simplify(ric[i] * gi[i, i]) for i in range(5)]
    at = [sp.limit(m.subs(r0, rh), R, rh) * rh ** 2 for m in mix]
    c.append(("B1 the trace-free family: R = 0 for every throat; at the one surface its Ricci tensor is (%s)/r_h^2"
              % ", ".join(str(x) for x in at), sp.simplify(sum(mix)) == 0 and at == [-3, -3, 2, 2, 2]))
    x, y, w1, w2 = sp.symbols("x y w1 w2", real=True); co = sp.symbols("c1:7"); Nf = sp.Function("N")(x)

    def gww(d, X, i):
        g, gi, ric = sym_ricci(d, X); sc = sum(ric[j] * gi[j, j] for j in range(len(X)))
        return sp.simplify((ric[i] - g[i, i] * sc / 2).subs({w1: 0, w2: 0}))
    one = gww([-Nf ** 2 * (1 + co[0] * w1 ** 2), 1 + co[1] * w1 ** 2, sp.cosh(x) ** 2 * (1 + co[2] * w1 ** 2), 1],
              [t, x, y, w1], 3)
    two = gww([-Nf ** 2 * (1 + co[0] * w1 ** 2 + co[3] * w2 ** 2), 1 + co[1] * w1 ** 2 + co[4] * w2 ** 2,
               sp.cosh(x) ** 2 * (1 + co[2] * w1 ** 2 + co[5] * w2 ** 2), 1, 1], [t, x, y, w1, w2], 3)
    free1 = one.free_symbols & set(co); free2 = two.free_symbols & set(co)
    if "onewall" in MUT:
        free2 = free1
    c.append(("B2 one wall: G_ww on it is fixed by the wall's own metric (a condition, the trace); two walls or more:"
              " at the crossing it holds the bulk's own second derivatives (%d of them here), so no condition"
              % len(free2), len(free1) == 0 and len(free2) >= 2))
    a, L, s, sg = sp.symbols("a L s sigma", positive=True)
    pw = 6 if "weight" not in MUT else 4
    v8 = 8 * sp.integrate(sg ** 2 / 2 * (1 + sg / a) ** -pw, (sg, 0, sp.oo))
    V = 8 * sp.integrate(sg ** 2 / 2 * (1 + sg / a) ** -6, (sg, 0, s))
    kn = sp.simplify(V * (1 + s / a) ** 6 / (4 * sp.sqrt(3) * s ** 2))     # mean of dH/dn over 2 R5
    lim8 = sp.limit(kn / s ** 4, s, sp.oo) * a ** 3
    k6 = ((s + L) ** 4 / L ** 3 - (s + L)) / 3                             # one wall: k = S k6, k' = S + 4k/(L+s)
    ok6 = sp.simplify(sp.diff(k6, s) - 1 - 4 * k6 / (L + s)) == 0 and k6.subs(s, 0) == 0
    c.append(("B3 gravity's weight over the three is %s; the mean bend on the shell at depth s is forced: k_n/R5 -> "
              "%s s^4/a^3 (three walls), k/R5 -> s^4/(3 L^3) (one wall): no bounded bulk" % (v8, lim8),
              sp.simplify(v8 - sp.Rational(2, 15) * a ** 3) == 0 and sp.simplify(lim8 - sp.sqrt(3) / 90) == 0 and ok6))
    w, rho = sp.symbols("w rho", positive=True); ps = sp.symbols("psi")
    al, g1, g2 = [sp.Function(n)(w) for n in ("alpha", "gamma1", "gamma2")]
    Om = 1 + w / L; X6 = [w, t, th, ph, ch, ps]
    d6 = [1, -sp.exp(2 * al), sp.exp(2 * g1) * rho ** 2, sp.exp(2 * g1) * rho ** 2 * sp.sin(th) ** 2,
          sp.exp(2 * g2) * rho ** 2, sp.exp(2 * g2) * rho ** 2 * sp.sinh(ch) ** 2]
    g, gi, ric = sym_ricci([q / Om ** 2 for q in d6], X6)
    p, s1, s2 = sp.diff(al, w), sp.diff(g1, w), sp.diff(g2, w); K = p + 2 * s1 + 2 * s2
    mine = {sp.diff(al, w, 2): -K * p + (4 * p + K) / (L + w),
            sp.diff(g1, w, 2): sp.exp(-2 * g1) / rho ** 2 - K * s1 + (4 * s1 + K) / (L + w),
            sp.diff(g2, w, 2): -sp.exp(-2 * g2) / rho ** 2 - K * s2 + (4 * s2 + K) / (L + w)}
    con = 2 * sp.exp(-2 * g1) / rho ** 2 - 2 * sp.exp(-2 * g2) / rho ** 2 - K ** 2 + p ** 2 + 2 * s1 ** 2 \
        + 2 * s2 ** 2 + 8 * K / (L + w)
    E = [sp.simplify(((ric[i] + 5 / L ** 2 * g[i, i]) / g[i, i]).subs(mine)) for i in (1, 2, 4)]
    Ew = sp.simplify(((ric[0] + 5 / L ** 2 * g[0, 0]) / g[0, 0]).subs(mine) + Om ** 2 * con)
    c.append(("B4 the marching equations and their constraint are 6D gravity with its constant, by brute force",
              all(q == 0 for q in E) and Ew == 0))
    sign = 1.0 if "flatdata" not in MUT else 0.0
    out = [march(Lv, 1.0, sign) for Lv in (1e-2, 1e-3, 1e-4)]
    ratio = [o[1] / Lv ** 0.6 for o, Lv in zip(out, (1e-2, 1e-3, 1e-4))]
    ks = out[2][2]; s1k = ks[0] + 2 * ks[1] + 2 * ks[2]; s2k = ks[0] ** 2 + 2 * ks[1] ** 2 + 2 * ks[2] ** 2
    c.append(("B5 marched: the bulk ends at conformal depth %s (L^3 rho^2)^(1/5) for L/rho = 1e-2, 1e-3, 1e-4, in a "
              "Kasner end (%.3f, %.3f, %.3f; sums %.4f, %.4f): curvature without bound; constraint kept to %.0e"
              % (", ".join("%.3f" % q for q in ratio), ks[0], ks[1], ks[2], s1k, s2k, max(o[3] for o in out)),
              all(o[0] == 1 for o in out) and all(1.45 < q < 1.75 for q in ratio) and abs(s1k - 1) < 1e-3
              and abs(s2k - 1) < 1e-3 and max(abs(q) for q in ks) < 0.9 and max(o[3] for o in out) < 1e-5))
    rows = []
    for av in A_L5:
        c6 = ratio[2]; c8 = c6 * (1 / 3.0 / (9 / (30 * math.sqrt(3)))) ** 0.2      # same forced bend, three walls
        db = c8 * (av ** 3 * RH_L5 ** 2 / 3.0) ** 0.2; sb = math.sqrt(3) * db; ob = 1 + sb / av
        rows.append((av, sb, ob, math.log(ob), math.log(RH_L5 / av), db / RH_L5, (av / RH_L5) ** 3))
    c.append(("B6 a body (estimate): the static bulk of the one surface fails at Omega = %s, proper depth %s a, "
              "where the hole's own rim is at %s a; light from our place is there in %s clocks; a bulk without "
              "that growth gives %s of the pull needed"
              % tuple(" and ".join(f % r[i] for r in rows) for i, f in ((2, "%.3g"), (3, "%.1f"), (4, "%.1f"),
                                                                        (5, "%.1e"), (6, "%.0e"))),
              all(8 < r[3] < 10 and r[3] < 0.5 * r[4] and r[5] < 1e-4 for r in rows)))
    return c


# ---------------------------------------------------------------- C: spin
def part_c():
    c = []
    mu, a, b = F(3), F("0.7"), F("0.4")
    e1 = maxabs(ricci(myers_perry(mu, a, b), [0.3, 1.9, 0.8, 0.2, 0.5])[2])
    e2 = maxabs(ricci(myers_perry(mu, a, b, True), [0.3, -0.05, 0.8, 0.2, 0.5])[2])
    c.append(("C1 Myers-Perry with two spins is Ricci-flat, outside and at r^2 < 0 (%.0e, %.0e)" % (e1, e2),
              max(e1, e2) < F(10) ** -12))
    A, B, x, Rr, G = sp.symbols("a b x R G", positive=True)
    if "onespin" in MUT:
        B = sp.Integer(0)
    mue = (A + B) ** 2; De = sp.expand((x + A * A) * (x + B * B) - mue * x)
    xp = A * B; area = 2 * sp.pi ** 2 * mue * sp.sqrt(xp)
    kap = sp.simplify(sp.diff(De, x).subs(x, xp))                          # kappa = Delta'(r+)/(2 Pi), r dr = dx/2
    Ja, Jb = sp.pi * mue * A / (4 * G), sp.pi * mue * B / (4 * G)
    ent = sp.simplify(area / (4 * G) - 2 * sp.pi * sp.sqrt(Ja * Jb))
    eq = sp.simplify((mue / (mue * sp.sqrt(xp)) ** sp.Rational(2, 3)).subs(B, A)) if B != 0 else sp.nan
    c.append(("C2 extremal, two spins: Delta = (r^2 - ab)^2, never negative: one surface radius, no surface gravity,"
              " no trapped sphere; area/4G = 2 pi sqrt(J1 J2) exactly; equal spins: E = %s E_T, each J = N hbar "
              "ln2/(2 pi) = %.3g hbar for a body" % (eq, N_BODY * math.log(2) / (2 * math.pi)),
              sp.factor(De) == (x - A * B) ** 2 and kap == 0 and ent == 0 and area != 0
              and sp.simplify(eq - 2 ** sp.Rational(2, 3)) == 0))
    gf = myers_perry(mu, a, b)

    def lvec(X):
        g = gf(X); r = X[1]
        Kv = [F(1), 0, 0, a / (r * r + a * a), b / (r * r + b * b)]
        kk = sum(g[i][j] * Kv[i] * Kv[j] for i in range(5) for j in range(5))
        al = mp.sqrt(-g[1][1] / kk); v = [al * q for q in Kv]; v[1] = F(-1)
        return v, al
    X0 = [F("0.3"), F("1.9"), F("0.8"), F("0.2"), F("0.5")]
    g0, gi, Gu, riem = geom(gf, X0); l0, al0 = lvec(X0); h = F(10) ** -20
    Bm = [[0] * 5 for _ in range(5)]
    for bb in range(5):
        Xp = list(X0); Xm = list(X0); Xp[bb] += h; Xm[bb] -= h; lp, lm = lvec(Xp)[0], lvec(Xm)[0]
        for aa in range(5):
            Bm[aa][bb] = (lp[aa] - lm[aa]) / (2 * h) + sum(Gu[aa][bb][e] * l0[e] for e in range(5))
    r, th = X0[1], X0[2]; chi2 = a * a * mp.cos(th) ** 2 + b * b * mp.sin(th) ** 2; sg = r * r + chi2
    pi_, de = (r * r + a * a) * (r * r + b * b), (r * r + a * a) * (r * r + b * b) - mu * r * r
    null = sum(g0[i][j] * l0[i] * l0[j] for i in range(5) for j in range(5))
    geo = max(abs(sum(Bm[aa][bb] * l0[bb] for bb in range(5))) for aa in range(5))
    theta = sum(Bm[i][i] for i in range(5)); trb2 = sum(Bm[i][j] * Bm[j][i] for i in range(5) for j in range(5))
    Bl = [[sum(g0[i][e] * Bm[e][j] for e in range(5)) for j in range(5)] for i in range(5)]
    An = [[(Bl[i][j] - Bl[j][i]) / 2 for j in range(5)] for i in range(5)]
    Au = [[sum(gi[i, e] * gi[j, f] * An[e][f] for e in range(5) for f in range(5)) for j in range(5)]
          for i in range(5)]
    tw = sum(An[i][j] * Au[i][j] for i in range(5) for j in range(5))
    one = 1 / r if "kerrlike" not in MUT else 0
    errs = [abs(null), geo, abs(al0 - pi_ / de), abs(theta + one + 2 * r / sg),
            abs(trb2 - one ** 2 - 2 * (r * r - chi2) / sg ** 2), abs(tw - 2 * chi2 / sg ** 2)]
    rs, cs = sp.symbols("r chi", positive=True)
    ray = sp.simplify(-sp.diff(-(1 / rs + 2 * rs / (rs ** 2 + cs ** 2)), rs)
                      + 1 / rs ** 2 + 2 * (rs ** 2 - cs ** 2) / (rs ** 2 + cs ** 2) ** 2)
    c.append(("C3 the straight-in rays: null, geodesic, spread = -(1/r + 2r/Sigma); the twist 2 chi^2/Sigma^2 pays "
              "for two sideways directions, the third closes to a focal surface at r = 0 (1/r); the focusing law "
              "holds with R_kk = 0 (errors below %.0e)" % max(errs), max(errs) < F(10) ** -12 and ray == 0))
    gx = myers_perry(mu, a, b, True)
    k0 = kretschmann(gx, [0.3, 0.0, 0.8, 0.2, 0.5]); k1 = kretschmann(gx, [0.3, 0.001, 0.8, 0.2, 0.5])
    g00 = gx([F(0), F(0), F("0.8"), F("0.2"), F("0.5")])
    Kv = [F(1), 0, 0, 1 / a, 1 / b]; kk0 = sum(g00[i][j] * Kv[i] * Kv[j] for i in range(5) for j in range(5))
    xs = -(a * a * mp.cos(F(1)) ** 2 + b * b * mp.sin(F(1)) ** 2)
    kn = [kretschmann(gx, [0.3, xs + d, 1.0, 0.2, 0.5]) for d in (F("0.05"), F("0.005"))]
    ctc = min(gx([F(0), -b * b - F(j) / 40, F("1.45"), F(0), F(0)])[4][4] for j in range(1, 6))
    c.append(("C4 inside: r = 0 is a regular place (curvature %.3g) where the rays turn (their tangent there is the "
              "null Killing line, g(K,K) = %.0e); behind it circles turn timelike (g_psipsi = %.3f) and the "
              "curvature has no bound at Sigma = 0 (it grows %.2g times over one decade)"
              % (k0, abs(kk0), ctc, kn[1] / kn[0]), abs(k0) < 1e6 and abs(k1 / k0 - 1) < 0.1
              and abs(kk0) < F(10) ** -30 and ctc < 0
              and kn[1] / kn[0] > 1e5))
    pt = [F("0.3"), F("1.9"), F("0.8"), F("0.2"), F("0.5")]; flip = [1, 1, 1, 1, -1]
    ga, gb = myers_perry(mu, a, b)(pt), myers_perry(mu, a, -b)(pt)
    mir = maxabs([[ga[i][j] * flip[i] * flip[j] - gb[i][j] for j in range(5)] for i in range(5)])
    same = maxabs([[ga[i][j] * flip[i] * flip[j] - ga[i][j] for j in range(5)] for i in range(5)])
    c.append(("C5 the mirror in our plane turns a spin into the depth about (J -> -J, error %.0e); a hole alike on "
              "both sides has none, so one spin at most" % mir, mir < F(10) ** -40 and same > F("0.01")))
    rp, m1 = sp.symbols("r_p mu", positive=True)
    kap1 = rp / m1                                                           # (r+^2 - r-^2)/(mu r+) at r- = 0
    e_of = sp.simplify((m1 / Rr ** 2).subs(m1, Rr ** 3 / rp)); kR = sp.simplify((kap1 * Rr).subs(m1, Rr ** 3 / rp))
    need = [math.sqrt(2 * q) for q in (1.8e-48, 2.9e-55)]
    c.append(("C6 one spin, area fixed: kappa R = (r+/R)^2 and E = E_T/sqrt(kappa R): no kappa = 0 at any finite "
              "energy; the one surface's %.0e to %.0e would cost %.0e to %.0e E_T"
              % (need[0], need[1], need[0] ** -0.5, need[1] ** -0.5),
              sp.simplify(e_of - Rr / rp) == 0 and sp.simplify(kR - rp ** 2 / Rr ** 2) == 0))
    return c


# ---------------------------------------------------------------- D: the quantum rim
def part_d():
    a8 = F("1.3"); g8 = lift(tangherlini(F(1)), a8); out = []
    for X in ([0.3, 1.9, 0.8, 0.2, 0.5, 0.4, 1.1, 0.2], [0.3, 1.4, 0.8, 0.2, 0.5, 2.0, 0.3, 0.9]):
        om = 1 + (F(str(X[5])) + F(str(X[6])) + F(str(X[7]))) / a8
        k = kretschmann(g8, X); pw = 4 if "depth" not in MUT else 2
        out.append(abs((k - 1008 / a8 ** 4) / om ** pw - 72 / F(str(X[1])) ** 8))
    rows = []
    for av in A_L5:
        l8 = (2.0 / 15.0 * av ** 3) ** (1.0 / 6.0); oq = RH_L5 / (72 ** 0.25 * l8)
        rows.append((oq, 72 ** 0.25 * l8 / av, math.log(oq), av * (oq - 1) / RH_L5 / math.sqrt(3), av * oq / RH_L5,
                     math.sqrt(72) / RH_L5 ** 2))
    return [("D1 on the lifted horizon the 8D curvature is 1008/a^4 + 72 Omega^4 r_h^4/r^8 (errors %.0e, %.0e); it "
             "is at the 8D Planck size where Omega = %s: a sphere of %s a, proper depth %s a, and %s to %s r_h "
             "from our place by light; at our place itself it is %.1e of Planck's"
             % (out[0], out[1], " and ".join("%.2g" % r[0] for r in rows), " and ".join("%.2f" % r[1] for r in rows),
                " and ".join("%.1f" % r[2] for r in rows), "%.2f" % min(r[3] for r in rows),
                "%.2f" % max(r[4] for r in rows), rows[0][5]),
             max(out) < F(10) ** -12 and all(0.3 < r[3] and r[4] < 1.3 for r in rows))]


PARTS = (part_a, part_b, part_c, part_d)
MUTANTS = {"concave": "A1", "quadratic": "A2", "notflat": "A6", "onewall": "B2", "weight": "B3", "flatdata": "B5",
           "onespin": "C2", "kerrlike": "C3", "depth": "D1"}


def run(parts=PARTS):
    res = []
    for p in parts:
        res += p()
    return res


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for m, tag in MUTANTS.items():
            MUT.clear(); MUT.add(m)
            part = {"A": part_a, "B": part_b, "C": part_c, "D": part_d}[tag[0]]
            try:
                hit = [ok for name, ok in part() if name.startswith(tag)]
                failed = hit and not hit[0]
            except Exception:
                failed = True
            print("mutant %-9s must fail %s: %s" % (m, tag, "fails, as it must" if failed else "PASSES (bad)"))
            bad += 0 if failed else 1
        MUT.clear()
        print("mutants: %d of %d caught" % (len(MUTANTS) - bad, len(MUTANTS)))
        sys.exit(1 if bad else 0)
    res = run()
    for name, ok in res:
        print("%s  %s" % ("ok  " if ok else "FAIL", name))
    good = sum(1 for _, ok in res if ok)
    print("selftest: %d of %d" % (good, len(res)))
    sys.exit(0 if good == len(res) else 1)


if __name__ == "__main__":
    main()
