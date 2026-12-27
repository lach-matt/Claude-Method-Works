#!/usr/bin/env python3
"""quantum_767.py -- item 767, the quantum part: how much energy below nought quantum gravity itself can give
  at the throat.

Page: QUANTUM-767.md.  Own code; nothing of the record or of another helper is imported.
Units: r_h = 1 (radius of a hole of the README's energy E), hbar = c = 1, a clock is r_h/c; E = 3 ln2/(4 pi) N = 4.1e27.
  5D, round.  Cold lined tube: AdS2 x S3, F = q^2 + 4 y^2, q the gate.  kappa^2 = 8 pi l5^3.  Q = c/a^4 (lines).
COMPUTED by an own mode sum: V1 (tube against exact zeta sums), V2 (whole throats).  Waves in imaginary frequency, less
  their expansion in 1/n, that expansion summed in 1 - 2 eps time dimensions; in 5D nothing is left free.
EXACT (sympy or closed form): V1's closed values, T1, G1, S1, S2, S4, N1, S5, S6.  ESTIMATE: K1, K2, P1, L1, C1, B1.
READ in the record: N, r_h in l5 (1.52e9), sizes, writes, own bills (AMOUNT-760), 0.27 to 1 for the bounce (OPEN-BOUNCE).
READ in print (page has pages): tube scalings with Gauss-Bonnet 2503.06005; pile-up law 1407.0989 (record's reading).
RECALLED: heat-kernel weights of plain fields (number 1, two-part spinor 1, light -4, in R/12 each).
ASSUMED: a massless plain field stands for each kind in V2; skins and gates weak (first order) in S5, S6.
Run: python3 quantum_767.py [--selftest | --mutants]     (some 5 s each; numpy, scipy, sympy, mpmath)
"""
import math
import sys
from functools import lru_cache

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

PI, LN2, NB, RL5 = math.pi, math.log(2), 2.5e28, 1.52e9
E = 3 * LN2 / (4 * PI) * NB
RH, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)                              # metres, small and large
WRITE = {"large, charges": 3.7e25, "small": 2.2e28, "large": 9.3e28}             # clocks
OWN = {k: 6 * (PI / 2 / t)**(1 / 3) for k, t in WRITE.items()}                   # own bill in E (AMOUNT-760, B1)
UNIT, M = 1.035, 14


# ------------------------------------------------------------------ the mode sum
def mul(a, b): return np.convolve(a, b)[:M]


def inv(a):
    o = np.zeros(M); o[0] = 1 / a[0]
    for k in range(1, M):
        o[k] = -sum(a[i] * o[k - i] for i in range(1, k + 1)) / a[0]
    return o


def sqr(a):
    o = np.zeros(M); o[0] = math.sqrt(a[0])
    for k in range(1, M):
        o[k] = (a[k] - sum(o[i] * o[k - i] for i in range(1, k))) / (2 * o[0])
    return o


def der(a):
    o = np.zeros(M); o[:-1] = a[1:] * np.arange(1, M); return o


ONE = np.zeros(M); ONE[0] = 1


class Throat:
    """gate q at y = 0, smooth over a width q; far off a cold lined hole, f = (1 - 1/r^2)^2"""
    def __init__(s, q): s.q = s.d = q; s.c = 1 - (1 + q)**-2

    def Fr(s, y):
        w = np.sqrt(y * y + s.d**2); return s.q**2 + (1 - (1 + w)**-2)**2 - s.c**2, 1 + w - s.d

    def jet(s, y):
        w = sqr(mul(y, y) + s.d**2 * ONE); i = inv(ONE + w); g = ONE - mul(i, i)
        return mul(g, g) + (s.q**2 - s.c**2) * ONE, ONE * (1 - s.d) + w


class Tube:
    def __init__(s, q): s.q = q
    def Fr(s, y): return s.q**2 + 4 * y * y, np.ones_like(y)
    def jet(s, y): return s.q**2 * ONE + 4 * mul(y, y), ONE.copy()


def series(g, y0):
    """sphere term s = F/r^2 and rest W of a wave's hill, as series in light's own length x (dx = dy/F)"""
    y = np.zeros(M); y[0] = y0
    for k in range(M - 1):
        y[k + 1] = g.jet(y)[0][k] / (k + 1)
    F, r = g.jet(y); ir = inv(r); s = mul(F, mul(ir, ir)); u = mul(r, sqr(r))
    return F, r, s, mul(der(der(u)), inv(u)) - s


def hill(g, y, n, e=1e-4):
    F, r = g.Fr(y); h = e * (np.abs(y) + g.q); (Fp, rp), (Fm, rm) = g.Fr(y + h), g.Fr(y - h)
    d1, d2 = (rp**1.5 - rm**1.5) / (2 * h), (rp**1.5 - 2 * r**1.5 + rm**1.5) / h**2
    return F * (F * d2 + (Fp - Fm) / (2 * h) * d1) / r**1.5 + (n * n - 1) * F / r**2


def wkb(s, W, J=5):
    """the wave's equal-place product, order by order: terms c(x) n^2k P^(-1/2-p), P = w^2 + n^2 s"""
    s1 = der(s)

    def dx(D):
        R = {}
        for (k, p), c in D.items():
            R[k, p] = R.get((k, p), 0) + der(c)
            R[k + 1, p + 1] = R.get((k + 1, p + 1), 0) - (.5 + p) * mul(s1, c)
        return R
    h = [{(0, 0): ONE * .5}]; d1 = [dx(h[0])]; d2 = [dx(d1[0])]
    for j in range(1, J + 1):
        R = {}

        def acc(A, B, c0, dp, w=None):
            for (k, p), c in A.items():
                for (l, q), e in B.items():
                    v = mul(c, e) * c0 / 4; v = v if w is None else mul(v, w)
                    R[k + l, p + q + dp + 1] = R.get((k + l, p + q + dp + 1), 0) + v
        for a in range(j):
            acc(h[a], d2[j - 1 - a], 2., 0); acc(d1[a], d1[j - 1 - a], -1., 0); acc(h[a], h[j - 1 - a], -4., 0, W)
        for a in range(1, j):
            acc(h[a], h[j - a], -4., -1)
        h.append(R); d1.append(dx(R)); d2.append(dx(d1[-1]))
    return h, d1, d2


@lru_cache(None)
def zeta(z, a, d=0): return float(mp.zeta(z, a, d))


def reg(D, wj, s, a):
    """sum over n from a on of n^2 times the frequency integral of w^(2 wj) D, in 1 - 2 eps dimensions"""
    fin = 0.; L = math.log(s)
    for (k, p), c in D.items():
        r, z = p - wj, 2 * p - 2 - 2 * k - 2 * wj
        pre = c * s**(-r) / math.sqrt(4 * PI) / math.gamma(.5 + p) / 2**wj
        if r > 0:
            fin += pre * math.gamma(r) * zeta(z, a)
        else:
            fin += pre * (-1)**(-r) / math.factorial(-r) * (zeta(z, a) * (float(mp.psi(0, 1 - r) + mp.euler) - L)
                                                            + 2 * zeta(z, a, 1))
    return fin


def modes(g, n, wl, ys, step=.04):
    """h, h', h'' by the slope of the wave that dies off on the left (fourth-order Magnus steps); mirror for the right"""
    ax = np.array(sorted(set(list(ys) + [-y for y in ys]))); q = g.q; w = np.concatenate(wl)
    U = lambda t: float(hill(g, np.array(q * math.sinh(t)), n)); V = np.empty((len(ax), len(w)))
    tube = isinstance(g, Tube); z = -math.asinh(3e4 if tube else 2e3 / q)
    v = 0 * w + 2 * (1 + n) * abs(q * math.sinh(z)) if tube else np.sqrt(w**2 + U(z)); c = math.sqrt(3) / 6
    for i, yt in enumerate(ax):
        zt = math.asinh(yt / q)
        while z < zt - 1e-12:
            d = min(step / n**1.5, zt - z); za, zb = z + d * (.5 - c), z + d * (.5 + c)
            ja, jb = [q * math.cosh(t) / float(g.Fr(np.array(q * math.sinh(t)))[0]) for t in (za, zb)]
            Qa, Qb = w**2 + U(za), w**2 + U(zb)
            up, lo, dg = d * (ja + jb) / 2, d * (ja * Qa + jb * Qb) / 2, c / 2 * d * d * ja * jb * (Qa - Qb)
            k = np.sqrt(dg**2 + up * lo); th = np.tanh(k) / k
            v = (lo * th + v * (1 - dg * th)) / (1 + dg * th + up * th * v); z += d
        V[i] = v
    at = {round(a, 13): i for i, a in enumerate(ax)}; m = len(wl[0]); out = []
    for j, y in enumerate(ys):
        sl = slice(j * m, (j + 1) * m); a, b = V[at[round(y, 13)]][sl], -V[at[round(-y, 13)]][sl]
        h = 1 / (a - b); h1 = (a + b) * h; K = wl[j]**2 + U(math.asinh(y / q))
        out.append((h, h1, (h1 * h1 + 4 * K * h * h - 1) / (2 * h)))
    return out


def vacuum(g, ys, N=4, ng=60):
    """for each y, summed over the sphere: null energy T_tt + T_xx, <phi^2>, <phi_t^2> of a plain massless 5D field"""
    t = np.linspace(-6, 3.4, ng); wt = np.full(ng, t[1] - t[0]); wt[-1] /= 2; wt[0] = wt[0] / 2 + 1; res = []
    J = [series(g, y) for y in ys]; ex = {}
    for n in range(1, N + 1):
        wl = [n * math.sqrt(j[2][0]) * np.exp(t) for j in J]; ex[n] = (wl, modes(g, n, wl, ys))
    for i, (F, r, s, W) in enumerate(J):
        rx, H, s0, W0 = der(r)[0] / r[0], wkb(s, W), s[0], W[0]; T = P2 = Et = 0.
        parts = []
        for lo in (slice(0, 3), slice(3, 6)):
            S = [{}, {}, {}]
            for a in range(3):
                for D in H[a][lo]:
                    for k, c in D.items():
                        S[a][k] = S[a].get(k, 0) + c[0]
            parts.append(S)
        for n in range(1, N + 1):
            w, h = ex[n][0][i], ex[n][1][i]; P = w**2 + n * n * s0
            d = [a - sum(c * n**(2 * k) * P**(-.5 - p) for (k, p), c in D.items()) for a, D in zip(h, parts[0])]
            m = lambda f: 2 * n * n * float((f * w * wt).sum()) / (2 * PI)
            T += m(.5 * d[2] - (2 * w**2 + n * n * s0 + W0) * d[0] - 1.5 * rx * d[1] + 2.25 * rx**2 * d[0])
            P2 += m(d[0]); Et += m(-w**2 * d[0])
        for S, a in ((parts[0], 1), (parts[1], N + 1)):
            A = {}
            for D, c, dk in ((S[2], .5, 0), (S[0], -s0, 1), (S[0], 2.25 * rx**2 - W0, 0), (S[1], -1.5 * rx, 0)):
                for (k, p), v in D.items():
                    A[k + dk, p] = A.get((k + dk, p), 0) + v * c
            neg = {k: -v for k, v in S[0].items()}; e = reg(neg, 1, s0, a)
            T += reg(A, 0, s0, a) + 2 * e; P2 += reg(S[0], 0, s0, a); Et += e
        res.append((F[0], T, P2, Et))
    return np.array(res)


def v1(mut):
    c = [mp.mpf(1) / 6, -mp.mpf(7) / 60, mp.mpf(31) / 126, -mp.mpf(127) / 120]              # psi((1+n)/2) - ln(n/2)

    def S(poly):                                                  # sum of poly(n) times -(1/2 pi) psi((1+n)/2), by zeta
        tot = sum(sum(co * mp.mpf(n)**p for p, co in poly.items()) * (mp.psi(0, (1 + mp.mpf(n)) / 2) - mp.log(
            mp.mpf(n) / 2) - sum(a * mp.mpf(n)**(-2 * j - 2) for j, a in enumerate(c))) for n in range(1, 40))
        for p, co in poly.items():
            tot += co * (-mp.zeta(-p, 1, 1) - mp.log(2) * mp.zeta(-p) + sum(a * mp.zeta(2 * j + 2 - p)
                                                                            for j, a in enumerate(c)))
        return float(-tot / (2 * mp.pi))
    f2, A = S({2: 1}), S({4: 1, 2: -1})
    R = vacuum(Tube(.1), [0., .05, .3]); want = -1 / (5 * PI) if not mut else 1 / (5 * PI)
    ok = abs(f2 * 12 * PI - 1) < 1e-6 and abs(A / want - 1) < 1e-6
    ok &= np.abs(R[:, 2] * 12 * PI - 1).max() < 1e-3
    ok &= np.abs(R[:, 3] / R[:, 0] * 10 * PI + 1).max() < 5e-3 and np.abs(R[:, 1] / R[:, 0]).max() < 1e-4
    dens = -1 / (20 * PI**3); lens = [math.log(4 * 6 / o) for o in OWN.values()]     # own length, both ways
    return ok, "cold tube, one plain field: density -1/(20 pi^3) = %.2e, push along +%.2e, across %.2e; the null sum " \
        "%.0e by the mode sum; whole tube %.2f to %.2f hbar c/r_h by its own clocks" % (
            dens, -dens, 2 * dens / 3, np.abs(R[:, 1] / R[:, 0]).max(), 2 * PI**2 * dens * min(lens),
            2 * PI**2 * dens * max(lens))


def v2(mut):
    out = {}; u, w = np.polynomial.legendre.leggauss(24)
    for q in (.4, .2, .1, .05, .025):
        zm = math.asinh(30 / q); z = (u + 1) / 2 * zm; ys = q * np.sinh(z); wy = w / 2 * zm * q * np.cosh(z)
        R = vacuum(Throat(q), list(ys)); out[q] = 2 * (R[:, 1] / R[:, 0]**2 * wy).sum()
    want = {.4: -.0273, .2: -.0176, .1: .0062, .05: .0301, .025: .0470}
    ok = all(abs(out[q] - want[q]) < 4e-4 for q in out)
    ok &= (out[.025] < .1) if not mut else (out[.025] > 1 / (12 * .025))
    return ok, "whole throats, sum on a ray over the sphere, hbar c/r_h: %s; the need is 6 E = %.1e: %.0e of it" % (
        ", ".join("gate %g %+.3f" % (q, v) for q, v in out.items()), 6 * E, out[.025] / (6 * E))


def t1(mut):
    y, q = sp.symbols("y q", positive=True); F = q**2 + 4 * y**2
    bend = 2 * sp.integrate(sp.simplify((sp.diff(F, y) / F)**2), (y, 0, sp.oo)) / (48 * sp.pi)
    L = 2 * sp.integrate(1 / F, (y, 0, sp.oo)); I = 2 * sp.integrate(1 / F**2, (y, 0, sp.oo))
    k = 1 if not mut else 2                                                      # below: 0 open, 1 turned back, 4 a ring
    tot = lambda m: sp.simplify(bend * k - m * sp.pi * I / (12 * L**2))
    ok = tot(0) == 1 / (12 * q) and tot(1) == 0 and tot(4) == -1 / (4 * q)
    return ok, "a wave with no weight in the tube, on a ray: open %s, turned back at both " \
        "ends %s, closed in a ring %s" % (tot(0), tot(1), tot(4))


def g1(mut):
    l = sp.symbols("l", positive=True); m2 = (l - 1) * (l + 3)
    mat = sp.Matrix([[(l + 1)**2 + 12, sp.sqrt(12 * m2)], [sp.sqrt(12 * m2), m2]])          # lines' waves with gravity's
    if mut:
        mat[0, 0] -= 2
    ev = [sp.simplify(sp.expand((e - (l + 1)**2 - 4)**2) - 12 * (l + 1)**2 - 16) for e in mat.eigenvals()]
    h = lambda L: sp.Rational(L, 2)                                              # lowest egg-shaped waves: h = l/2
    gam = lambda al: sp.Rational(1, 2) * (-1 + sp.sqrt(1 + 24 * al))             # READ: 2503.06005 (2.24), r = 1
    ok = all(e == 0 for e in ev) and h(2) == 1 and gam(0) == h(2) - 1 and gam(-sp.Rational(1, 24)) == -sp.Rational(1, 2)
    at = gam(-sp.Rational(1, 4)); ok &= at.is_real is False and sp.re(at) == -sp.Rational(1, 2)
    # heat sums of the seam as a mirror: even waves minus odd ones, by n; leading (tension) and next (bend) weight
    n, s = sp.symbols("n s", positive=True)
    even = 2 * (n**2 - 4) + 2 * (n**2 + 4); odd = -4 * (n**2 - 1) * (1 - 5 * s + s**2 * (12 * n**2 + 16) / 2)
    g = {0: sp.sqrt(sp.pi / s) / 2, 2: sp.sqrt(sp.pi) / (4 * s**sp.Rational(3, 2)),
         4: 3 * sp.sqrt(sp.pi) / (8 * s**sp.Rational(5, 2))}
    p = sp.Poly(sp.expand(even + odd), n); tot = sp.expand(sum(c * g[m[0]] for m, c in p.terms()))
    lead = sp.limit(tot * s**sp.Rational(3, 2), s, 0); nxt = sp.limit(tot * sp.sqrt(s), s, 0)
    ok &= lead == 0 and sp.simplify(nxt + 2 * sp.sqrt(sp.pi)) == 0
    return bool(ok), "in the tube 9 egg-shaped waves of gravity (l = 2) have h = 1: no weight; " \
        "Gauss-Bonnet at -a^2/4 gives h = 1/2 + i root(5)/2: the tube breaks (from -a^2/24 on); a mirror seam: " \
        "tensions cancel (%s), bend term left, wrong sign" % lead


def k1(mut):
    rows, kap = [], .05                                                          # what one kind gives, sign aside (V2)
    for k, o in OWN.items():
        nk = o * E / kap; rows.append((k, o * E, nk, nk**(1 / 3), (o / 4 / 1.5)**-1 * UNIT / RL5))
    both = (6 * E * UNIT / (kap * RL5))**(1.5 if not mut else 1)                 # and the README's light not too short
    lmin = both**(1 / 3) / RL5
    ok = all(1e19 < r[2] < 1e22 for r in rows) and lmin > 1
    a = (rows[1][2] * 6 * PI**2 * 7.5 / 20)**(1 / 3)                              # reach of the walls that has so many
    v3 = 2 / 15 * (a * RL5)**3; l8 = v3**(1 / 6) / RL5
    few = [20 * 2 / 15 * (x / RL5)**3 / (6 * PI**2) for x in (6, 1000)]
    r8 = (2 / 15 * a**3 * 3 * PI / 8 * 16 * PI / (6 * 16 * PI**3 / 15))**.2
    return ok, "own bill in hbar c/r_h and kinds needed: %s; smallest length then %.0e to %.0e l5; with the README's " \
        "light longer than it, %.0e kinds and a length of %.1f r_h; waves of the hidden directions in a throat: %.0e " \
        "(reach 6 l5), %.0e (1,000); a reach of %.0e r_h has enough, the hole is then 8D, %.0e r_h wide, l8 = %.3f " \
        "r_h = %.0e, %.0e m" % ("; ".join("%s %.0e, %.0e" % r[:3] for r in rows), min(r[3] for r in rows), max(
            r[3] for r in rows), both, lmin, *few, a, r8, l8, l8 * RH[0], l8 * RH[1])


def k2(mut):
    bend = math.sqrt(76); out = {}                                               # cold lined tube, in 1/r_h^2
    for b in (.5, 1., 2.):
        full = lambda part: (part * RL5**(2 - b) / bend)**(1 / b if not mut else b)
        out[b] = [full(o / 4) for o in OWN.values()] + [full(1.)]
    own = [t * o / 6 for t, o in zip(WRITE.values(), OWN.values())]              # a write by the throat's own clocks
    ok = all(v < min(own) for b in out for v in out[b][:3]) and out[1.][3] < min(own) < out[.5][3]
    return ok, "pile-up reaches the own bill after %s own clocks; full strength after %s; a write is %.0e to %.0e own " \
        "clocks" % ("; ".join("b = %g: %.0e to %.0e" % (b, min(v[:3]), max(v[:3])) for b, v in out.items()),
                    ", ".join("%.0e" % v[3] for v in out.values()), min(own), max(own))


def p1(mut):
    """light's easiest wave on our plane into one cold mouth, and what a throat 2 l5 wide would ask of the README"""
    def share(w):
        f = lambda r: (1 - 1 / r**2)**2; x = lambda r: r + .75 * math.log((r - 1) / (r + 1)) - r / (2 * (r * r - 1))
        r0, R = 1 + w / 400, max(60 / w, 200); x0 = x(r0); e = np.exp(-1j * w * x0); m = 1j * .25 / (w * x0)

        def rhs(t, y):
            r = 1 + math.exp(t); F = f(r); j = math.exp(t) / F; return [j * y[1], j * (2 * F / r**2 - w * w) * y[0]]
        s = solve_ivp(rhs, (math.log(r0 - 1), math.log(R)), np.array([e * (1 + m), -1j * w * e * (1 + m) - e * m / x0]),
                      method="DOP853", rtol=1e-8, atol=1e-30).y[:, -1]
        r = 1 + R; z = w * r; h = np.exp(1j * z) * (1 + 1j / z); d = 1j * w * h - 1j * w * np.exp(1j * z) / z**2
        A = np.linalg.solve(np.array([[np.conj(h), h], [np.conj(d), d]]), s); return 1 / abs(A[0])**2
    pw = 3 + math.sqrt(3); a, b = share(.01), share(.02); C = a / .01**pw
    fit = math.log(b / a) / LN2
    blue = [(2 / (C * t))**(1 / pw) * RL5 / 2 / UNIT for t in WRITE.values()]
    ok = abs(fit - (pw if not mut else 6)) < .06 and 300 < min(blue) < max(blue) < 4e3
    return ok, "a mouth of radius a lets %.1f (wa)^%.2f in; own colour at 2 l5: %.0e a try; one try a clock for a " \
        "write needs %s times bluer, so as many E" % (
            C, pw, C * (2 * UNIT / RL5)**pw, ", ".join("%.0f" % v for v in blue))


def l1(mut):
    gb = [4 / x**(2 if not mut else 1) for x in (RL5, 2)]    # share of any own bill, |alpha| = l5^2
    loop = lambda x, q: 8 / (18 * PI) / (q * x**3) * .05                          # one kind, radius x in l5, gate q
    q = min(OWN.values()) / 6; big = loop(RL5, q); size = (8 * .05 / (18 * PI * q))**(1 / 3)
    blue = [loop(x, UNIT / x) for x in (RL5, 2.)]                 # light no shorter than l5 in the throat
    four, five = 1 / RL5, 1 / RL5**2                                               # skin length s in l5 if smooth
    ok = gb[0] < 2e-18 and gb[1] == 1 and big < 1e-18 and blue[1] < 1 and blue[0] < 1e-18
    return ok, "share of the own bill at natural numbers: Gauss-Bonnet %.0e at r_h, %.0f at 2 l5, at any gate; loops " \
        "%.0e a kind at r_h, all of it at %.0f l5, but there the README's light is too short; with light no shorter " \
        "than l5 %.0e at r_h, %.0e at 2 l5; a smooth centre gives a skin length of %.0e l5 (loops %.0e)" % (
            *gb, big, size, *blue, four, five)


def b1(mut):
    x = [(v / math.sqrt(76))**(.5 if not mut else 1) for v in (.27, 1.)]; lam = [[v * r for v in x] for r in RH]
    off = .27 * RL5**2 / math.sqrt(76); kinds = [(v * RL5)**3 for v in x]
    ell = [e / r[1] for e, r in zip(ELL, lam)]; wide = [e / v for e in ELL for v in x]
    ok = 5e16 < off < 1e17 and min(ell) > 1e8 and .15 < x[0] < x[1] < .35
    gev = [.1973e-15 / v for l in lam for v in l]
    return ok, "the bounce sits at a cold throat if the pixel is %.3f to %.3f a: %.1e to %.1e m (small), %.1e to " \
        "%.1e m (large), %.0f to %.0f GeV; l5 is %.0e too short, l is %.0e and %.0e too long and would make throats " \
        "%.0e to %.0e m wide; by the count of kinds: %.0e to %.0e" % (
            *x, *lam[0], *lam[1], min(gev), max(gev), x[0] * RL5, *ell, min(wide), max(wide), *kinds)


# ------------------------------------------------------------------ the skin
def s1(mut):
    """a skin with density d < 0 and push w d: lines Q = 1 + (1+3w) q1 q2, a(q1+q2) = L or s Q; cold rate^2 = 4"""
    a, v, q1, q2, w = sp.symbols("a v q1 q2 w", positive=True); Q = 1 + (1 + 3 * w) * q1 * q2
    f = lambda q: 1 - (1 + Q - q**2) / a**2 + Q / a**4
    G = sp.sqrt(f(q1) + v) + sp.sqrt(f(q2) + v) - (q1 + q2) / a**(2 + 3 * w); z = {a: 1, v: 0}
    still = sp.simplify(G.subs(z)) == 0 and sp.simplify(sp.diff(G, a).subs(z)) == 0
    r2 = sp.factor(sp.simplify((sp.diff(G, a, 2) / (2 * sp.diff(G, v))).subs(z)))
    X2 = sp.simplify(r2.subs(w, 1) - 4 * (1 + 2 * q1 * q2 - 4 * q1**2 - 4 * q2**2)) == 0
    cold = sp.simplify(r2.subs({q1: 0, q2: 0})) == (4 if not mut else 1)
    q = sp.symbols("q", positive=True); Fm = sp.simplify(1 - (2 + 3 * q**2)**2 / (4 * (1 + 4 * q**2)))
    face = sp.simplify(Fm - q**2 * (4 - 9 * q**2) / (4 * (1 + 4 * q**2))) == 0
    s = [o / 2 * RL5 for o in OWN.values()]
    return bool(still and X2 and cold and face), "lines-only skin: Q = 1 + 4 q1 q2, a(q1+q2) = s Q, rate^2 = 4(1 + " \
        "2q1q2 - 4q1^2 - 4q2^2); alike sides: steady to gate %.2f, no face to %.2f; s at the floor %s l5" % (
            6**-.5, 2 / 3, ", ".join("%.1f" % x for x in s))


def s2(mut):
    """the Einstein skin closed round nothing: 1 - root(f_out) = -L/a + t a"""
    a, L, t = sp.symbols("a L t", positive=True); m = sp.expand(a**2 * (1 - (1 + L / a - t * a)**2))
    ok = sp.expand(m.subs(t, 0) + 2 * a * L + L**2) == 0
    edge = sp.solve(L / a - t * a, t)[0]                                         # bubble weighs nought / throat shuts
    ok &= sp.simplify(m.subs(t, edge)) == 0
    need = RL5**2; ok &= bool(sp.simplify(m.subs(t, 0).subs(L, a * (1 if not mut else 2))) == -3 * a**2)
    return bool(ok) and need > 1e18, "a bubble of the Einstein skin round nothing weighs -(2aL + L^2) E; the " \
        "tension that quiets bubbles down to l5 is %.0e times the most that the throat bears" % need


def s3(mut):
    per = 8 * PI / (96 * PI**2); s = [o / 2 * RL5 for o in OWN.values()]          # L per plain kind, cut at 1/l5, in l5
    kinds = [[x / (per * c * c) for x in s] for c in (1, 2 * PI)]
    ten = [(c * (RL5 if not mut else 1))**2 / 2 for c in (1, 2 * PI)]    # one kind's tension over the need
    w = {"number": 1, "spinor": 1, "light": -4}; pair = 2 * w["number"] + w["spinor"]; bose = 2 - 2
    ok = 1e18 < ten[0] < 2e18 and pair == 3 and bose == 0 and per < .03
    return ok, "loops cut off at 1/l5: L = %.3f l5 a plain kind (light: -4 of it), so %.0f to %.0f kinds, or %.0f to " \
        "%.0f if cut at 2 pi/l5; one kind's tension is %.0e of the need; 2 numbers + 1 spinor: tension nought, L " \
        "three units" \
        % (per, min(kinds[0]), max(kinds[0]), min(kinds[1]), max(kinds[1]), ten[0])


def s4(mut):
    """no throat from bend-times-field terms: null part of the reduced law at a narrowest place"""
    l, b, k, al, P, K2 = sp.symbols("l b k alpha P K2"); n, r, h, A = [sp.Function(x)(l) for x in "nrhA"]
    D = lambda f: sp.diff(f, l); EL = lambda L, f: sp.diff(L, f) - D(sp.diff(L, D(f)))
    grav = 3 / K2 * (D(n) * r**2 * D(r) / h + n * r * (h + D(r)**2 / h)
                     + (4 if not mut else 3) * al * D(n) * (D(r) / h - D(r)**3 / (3 * h**3)))
    U = sp.Function("U"); N, R, Rl, Ap = sp.symbols("N R Rl Ap", positive=True)

    def at(L):
        e = sp.expand((n * EL(L, n) - EL(L, h)).subs(h, 1).doit())
        e = e.subs(sp.diff(r, (l, 2)), Rl).subs(D(r), 0)
        return sp.factor(sp.simplify(e.subs(D(A), Ap).subs(n, N).subs(r, R)))
    two = at(grav + D(A)**2 * (r**3 + b * r * (1 - D(r)**2 / h**2)) / (2 * n * h))
    non = at(grav + n * h * r**3 * U(D(A)**2 / (n * h)**2))
    three = at(grav.subs(al, 0) - n * h * P**2 / (2 * r**3) + k * P**2 * D(n) * D(r) / (r**4 * h))
    four = at((2 * D(n) * r * D(r) / h + n * (h + D(r)**2 / h)) / K2 - n * h * P**2 / (2 * r**2)
              + k * P**2 * D(n) * D(r) / (r**3 * h))
    want = -3 * N * Rl * (R**2 + 4 * al) / K2
    ok = all(sp.simplify(x - want) == 0 for x in (two, non))
    k5, k4 = sp.solve(three / Rl, k)[0], sp.solve(four / Rl, k)[0]
    ok &= sp.simplify(k5 + 3 * R**6 / (K2 * P**2)) == 0 and sp.simplify(k4 + 2 * R**4 / (K2 * P**2)) == 0
    return bool(ok), "at a narrowest place the bend outward must be nought for any b and any law of the lines alone " \
        "(only alpha = -a^2/4 frees it); three-index lines: k = %s, i.e. -a^2/2 at Q = 1; 4D magnetic lines: k = %s" % (
            k5, k4)


def n1(mut):
    """sigma(X) is the null energy on a flat skin: a healthy wall in which the lines cost less, Z > 1"""
    # the wall's V is chosen so that V + P^2/2Z = (1-f^2)^2/4 for each strength P of the lines
    x = np.linspace(-14, 14, 28001); worst, line = 9., 0.
    for P in (0., .5, 1., 2.):
        for z in (0., 1., 5.):
            f = np.tanh(x / math.sqrt(2)); fp = np.gradient(f, x); Z = 1 + z * (1 - f * f)
            lines = P * P / 2 * (1 / Z - 1); V = (1 - f * f)**2 / 4 - lines
            sig = np.trapezoid(fp**2 / 2 + V + lines * (not mut), x); null = np.trapezoid(fp**2, x)
            if abs(sig - null) > 1e-4:
                return False, ""
            worst = min(worst, sig); line = min(line, np.trapezoid(lines, x))
    ok = worst > .9 and line < -2
    return ok, "healthy walls in lines: the lines' own share down to %.1f, yet sigma never " \
        "under %.2f = the sum of slope squared" % (line, worst)


def s5(mut):
    """ripples of a weak skin at the middle of a cold tube, height xi: rate^2 from the second variation"""
    e, xi, xt, xq, E2 = sp.symbols("e xi xt xq E2"); F = 1 + 4 * e**2 * xi**2
    g2 = F - e**2 * xt**2 / F + e**2 * xq**2                                     # |d(y - e xi)|^2; root(h) = its root
    lag = lambda f: sp.series(f, e, 0, 3).removeO().coeff(e, 2)
    rate = lambda q: sp.simplify((q.coeff(xq, 2) * sp.Symbol("k2") + q.coeff(xi, 2)) / -q.coeff(xt, 2))
    ten = rate(sp.expand(lag(-sp.sqrt(g2)))); X2 = rate(sp.expand(lag((F - e**2 * xt**2 / F) / sp.sqrt(g2))))
    k2 = sp.Symbol("k2"); ok = sp.simplify(ten - 4 - k2) == 0 and sp.simplify(X2 - 4 + k2) == 0
    tang = sp.expand(lag((F - e**2 * xt**2 / F) / sp.sqrt(g2))) - sp.Symbol("u") * xq**2 * -1    # u = u0/s
    both = rate(sp.expand(tang)); ok &= sp.simplify(both - 4 - (2 * sp.Symbol("u") - 1) * k2) == 0
    law = lambda w, l: 4 - w * l * (l + (2 if not mut else 1))
    ein = [law(-1 / 3, l) for l in (2, 3)]; lin = [law(1, l) for l in (1, 2, 3)]
    ok &= lin == [1, -4, -11]
    grow = [1 / (3 * o / 2) for o in OWN.values()]
    return bool(ok), "ripples, rate^2 = 4 - w l(l+2): lines-only skin (w = 1) l = 1, 2, 3: %s; Einstein skin " \
        "(w = -1/3) l = 2, 3: %.1f, %.1f; its ripples weigh below nought.  If waves could get away they would grow in " \
        "%.0e to %.0e own clocks; in a cold throat they are shut in and none grows to first order (check_760_steady.py, " \
        "E5); with an ordinary light term u0 rate^2 = 4 + (2u0/s - 1) l(l+2)" % (lin, *ein, min(grow), max(grow))


def s6(mut):
    w, s = sp.symbols("w s", positive=True); gain = w * (1 - sp.sqrt(1 - s / w))
    ok = sp.limit(gain, w, sp.oo) == s / 2 and sp.simplify(gain.subs(w, s)) == s
    X = math.sqrt(6 / (8 * PI)) / (RL5 if not mut else 1); t1_, t4 = 1 / X, X**2
    t0 = [8 * PI * RL5**2 / (3 * o / 2 * RL5) for o in OWN.values()]
    ok &= 2e9 < t1_ < 5e9 and t4 < 2e-19 and 1e18 < min(t0) < max(t0) < 1e20
    return bool(ok), "the lines' own light gains s/2 to s in crossing; the lines at the skin are X = %.1e of the " \
        "natural strength: natural T0 %.0e to %.0e times the need, T1 some %.0e, X^4 %.0e of X^2" % (
            X, min(t0), max(t0), t1_, t4)


CHECKS = [v1, v2, t1, g1, k1, k2, p1, l1, b1, s1, s2, s3, s4, n1, s5, s6]


def main():
    mut = "--mutants" in sys.argv; bad = 0
    for c in CHECKS:
        ok, txt = c(mut); good = (not ok) if mut else bool(ok); bad += not good
        print("%-3s %s  %s" % (c.__name__.upper(), ("caught" if good else "MISSED") if mut else (
            "ok" if good else "FAIL"), "" if mut else txt), flush=True)
    print("%s: %d of %d" % ("mutants caught" if mut else "selftest", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
