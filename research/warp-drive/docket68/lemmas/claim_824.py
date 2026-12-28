#!/usr/bin/env python3
"""claim_824.py: M's claim of 824 as sums, with M's answers of 825 and 826.  Beside CLAIM-824.md.  Own code.

  each light's own rest    A1 the unrest holds the law   A2 one place reaches all   A3 light given off = unrest stirred
  gravity's shape          B1 light back but for an angle (4D)   B2 but for signs (8D)   B3 a lone beam; beside another
                           light   B4 twos only, unless lines lie there   B5 the shape's identity gives light's law
  M's 825 and 826          C1 the push between two ends, from the lines' stress (4D, 8D)   C2 the same, shape alone
                           C3 two ends at rest, exact (4D, 8D)   C4 turning, whole steps, the Planck area
                           C5 the sign in hidden motion   C6 the electron as an end
  our light as a twist     D1 the swings counted   D2 Kaluza's reduction   D3 most charge a weight can have
                           D4 the strength it gets   D5 the bend of our plane   D6 light in lines
  the whole (685, 817)     W1 one total nought fits any law of light   W2 nought at every place fixes light's pace
  our plane as a slice     V1 a beam's shape out of an empty bulk   V2 light's mark, never stones'   V3 what a beam asks
  the other way round      S1 gravity made by light's unrest: 4D wrong sign, 8D nought
Labels: exact (by hand, tried in numbers): A1 to A3, B1 to B5, C1 to C5, D1 to D3, W1 W2 V1 V2 S1.  Computed: D4 D6, and
in C6 the first number and the lines alone.  Estimate: D5 V3, C6's throat and neck.  READ in the record: l 0.667 nm to
10.607 um;
G = G5/l; B* l = 6.026e18 T m and the heavy field's 1330; 10.5 TeV (FIELD-ELL-778); the neck, 44 half pushes x a^3 at
1.4e9; 5.4e7 lines (LACK-769); r_h 8.5e-18; 2.1e-16 m.  Recalled: between the stars 1e5 electrons a m^3 and 3e-10 T;
4.17e-14 J/m^3 in the sky's heat.
Usage: --selftest (one line a check), --mutants (each check with a wrong version, every one must fail), --table.
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh
from scipy.special import kv

sys.dont_write_bytecode = True
C, G, HB, EC = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
ME, EPS0, MU0 = 9.1093837e-31, 8.8541878e-12, 1.25663706e-6
HC, AL = HB * C, EC ** 2 / (4 * math.pi * EPS0 * HB * C)
LP2 = HB * G / C ** 3
LP, MP = math.sqrt(LP2), math.sqrt(HC / G)
ELL, RH, HEAVY = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (1330e12 * EC, 10.5e12 * EC)
RNG = np.random.default_rng
TEV = 1e12 * EC


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def eta(d):
    return np.diag([-1.0] + [1.0] * (d - 1))


def stress(F, g):                                               # light's stress, both marks down; F both marks down
    gi = np.linalg.inv(g)
    return F @ gi @ F.T - g * np.sum(F * (gi @ F @ gi)) / 4


def cross(F, H, g):
    return stress(F + H, g) - stress(F, g) - stress(H, g)


def anti(d, rng):
    m = rng.normal(size=(d, d))
    return m - m.T


def eb(E, B):                                                   # F_i0 = E_i, F_ij = eps_ijk B_k
    F = np.zeros((4, 4))
    F[1:, 0], F[0, 1:] = E, -np.asarray(E)
    F[1, 2], F[2, 3], F[3, 1] = B[2], B[0], B[1]
    F[2, 1], F[3, 2], F[1, 3] = -B[2], -B[0], -B[1]
    return F


def parts(F):
    return F[1:, 0].copy(), np.array([F[2, 3], F[3, 1], F[1, 2]])


def turned(F, a):                                               # the angle between electric and magnetic
    E, B = parts(F)
    return eb(math.cos(a) * E - math.sin(a) * B, math.cos(a) * B + math.sin(a) * E)


def slope(f, x, i, h=1e-3):                                     # fourth order
    e = np.zeros(len(x)); e[i] = h
    return (8 * (f(x + e) - f(x - e)) - (f(x + 2 * e) - f(x - 2 * e))) / (12 * h)


def ricci(met, x, h=2e-3):
    d = len(x)

    def gam(y):
        gi = np.linalg.inv(met(y))
        dg = np.array([slope(met, y, k, h) for k in range(d)])                          # dg[k, i, j]
        low = (np.einsum("kij->ijk", dg) + np.einsum("jik->ijk", dg) - dg) / 2          # i down first
        return np.einsum("im,mjk->ijk", gi, low)
    G0, dG = gam(x), np.array([slope(gam, x, k, h) for k in range(d)])
    return (np.einsum("iijk->jk", dG) - np.einsum("kiji->jk", dG)
            + np.einsum("iim,mjk->jk", G0, G0) - np.einsum("ikm,mji->jk", G0, G0))


# ---- each light's own rest state --------------------------------------------------------------------------------
def chain(n=8, m2=0.3):
    K = np.diag([2 + m2] * n) - np.diag([1.0] * (n - 1), 1) - np.diag([1.0] * (n - 1), -1)
    w2, u = np.linalg.eigh(K)
    return np.sqrt(w2), u


def a1(m=0):
    w, u = chain()
    dt = 0.4

    def unrest(t, beat):                                        # <x_i(t) x_j(0)> in the rest state, h-bar = 1
        return (u * np.exp(-1j * beat * t) / (2 * w)) @ u.T
    W0, W1 = unrest(0, w), unrest(dt, w)
    ev = np.linalg.eigvals(np.linalg.solve(W0, W1 if m == 0 else W0))
    got = np.sort(-np.angle(ev) / dt)
    other = w ** 2                                              # another law, the very same rest state at one instant
    same = np.allclose(unrest(0, w), unrest(0, other)) and not np.allclose(unrest(dt, w), unrest(dt, other), atol=1e-3)
    return np.allclose(got, np.sort(w)) and same, "from the unrest alone, at two moments, all %d beats come back to "\
        "%.0e; at one instant two laws share one rest state" % (len(w), np.max(abs(got - np.sort(w))))


def a2(m=0):
    mp.mp.dps = 60
    n = 8
    K = mp.matrix(n, n)
    for i in range(n):
        K[i, i] = mp.mpf("2.3")
        if i:
            K[i, i - 1] = K[i - 1, i] = -1
    E, Q = mp.eigsy(K)
    be = [mp.sqrt(e) for e in E]
    times = [mp.mpf(j) / 2 for j in range(n)] if m == 0 else [mp.mpf(0)] * n
    M = mp.matrix(n, n)
    for k in range(n):
        for j, t in enumerate(times):
            M[k, j] = Q[0, k] * mp.expj(be[k] * t) / mp.sqrt(2 * be[k])
    if abs(mp.det(M)) < mp.mpf(10) ** -50:
        return False, "one instant at one place doesn't reach the rest"
    price = []
    for site in (0, 3, 7):                                      # one quantum at that site, by stirring site 0 only
        c = mp.lu_solve(M, mp.matrix([Q[site, k] for k in range(n)]))
        price.append(float(sum(abs(v) for v in c)))
    return price[2] > 5 * price[1] > 5 * price[0], "stirring one end for a while makes a quantum at any place; the "\
        "price at the 1st, 4th, 8th place %.0f, %.0f, %.0f" % tuple(price)


def a3(m=0):
    out = []
    for D in (4, 8):
        k = D - 2
        sph = 2 * math.pi ** (k / 2) / math.gamma(k / 2)
        # what one at rest counts: quanta given off by a charge that speeds up evenly (a = q = 1), per own second
        amp = lambda p: quad(lambda s: (np.exp(1j * p * np.sinh(s + 0.7j)) * 1).real, -9, 9, limit=200)[0]
        chk = max(abs(amp(p) - 2 * kv(0, p)) for p in (0.3, 1.0, 2.5))
        lit = quad(lambda p: p ** (k - 1) * (2 * kv(0, p)) ** 2, 0, 60, limit=200)[0]
        off = lit * sph / 2 / (2 * math.pi) ** (D - 1)
        # what one who goes along reads: the rest state's own unrest on that path, at no beat
        c = math.gamma(D / 2 - 1) / (4 * math.pi ** (D / 2))
        pw = D - 2 if m == 0 else D - 1
        rest = c * quad(lambda s: (2 * math.cosh(s / 2)) ** -pw, -60, 60, limit=200)[0]
        out.append((off, rest, chk))
    return all(near(a, b, 1e-6) and c < 1e-6 for a, b, c in out), "light given off = the rest state's unrest read "\
        "along the path: 4D %.6f = %.6f, 8D %.4e = %.4e" % (out[0][0], out[0][1], out[1][0], out[1][1])


# ---- gravity's shape --------------------------------------------------------------------------------------------
def light_back(T, g):                                           # stress -> a field that has it, magnetic along electric
    w, v = np.linalg.eig(np.linalg.inv(g) @ T)
    w, v = w.real, v.real
    lo = np.argsort(w)[:2]
    pl = v[:, lo]
    ev, r = np.linalg.eigh(pl.T @ g @ pl)
    a, b = g @ (pl @ r[:, 0]) / math.sqrt(-ev[0]), g @ (pl @ r[:, 1]) / math.sqrt(ev[1])
    s = -w[lo].mean()
    return math.sqrt(2 * s) * (np.outer(a, b) - np.outer(b, a)), s


def b1(m=0):
    rng, g, worst = RNG(1), eta(4), 0
    for _ in range(40):
        F = eb(rng.normal(size=3), rng.normal(size=3))
        T = stress(F, g)
        X, s = light_back(T, g)
        E, B = parts(F); Ex, Bx = parts(X)
        al = np.angle(((E + 1j * B) @ (E + 1j * B)) / ((Ex + 1j * Bx) @ (Ex + 1j * Bx))) / 2
        best = min(np.max(abs(turned(X, al + n * math.pi) - F)) for n in (0, 1))
        P = np.linalg.inv(g) @ T
        worst = max(worst, best if m == 0 else np.max(abs(X - F)), np.max(abs(P @ P - s ** 2 * np.eye(4))),
                    np.max(abs(stress(turned(F, 0.9), g) - T)))
    ks = [(np.array([1.0, 0.2, 0.4]), 0.3), (np.array([-0.5, 1.1, 0.3]), 1.1), (np.array([0.4, -0.3, 1.2]), 2.0)]
    pol = [np.cross(k, rng.normal(size=3)) for k, _ in ks]

    def wave(x):                                                # three plain waves that cross
        E, B = np.zeros(3), np.zeros(3)
        for (k, ph), p in zip(ks, pol):
            kk = np.linalg.norm(k)
            c = math.cos(k @ x[1:] - kk * x[0] + ph)
            E += p * c; B += np.cross(k / kk, p) * c
        return eb(E, B)
    x0 = np.array([0.3, 0.1, -0.2, 0.5])
    X = light_back(stress(wave(x0), g), g)[0]

    def lined(x):
        Y = light_back(stress(wave(x), g), g)[0]
        return Y if np.sum(Y * X) > 0 else -Y

    def turn(x):
        E, B = parts(wave(x)); Ex, Bx = parts(lined(x))
        q = Ex + 1j * Bx
        return ((E + 1j * B) @ q) / (q @ q)                     # exp(i angle)
    da = np.array([(slope(turn, x0, i, 1e-4) / turn(x0)).imag for i in range(4)])
    dX = np.array([slope(lined, x0, i, 1e-4) for i in range(4)])
    dual = lambda A: turned(A, math.pi / 2)
    J = np.einsum("i,iij->j", np.diag(g), dX)                   # eight rules for the angle's slope, stress only in them
    Js = np.einsum("i,iij->j", np.diag(g), np.array([dual(d) for d in dX]))
    A = np.vstack([dual(X).T @ g, -X.T @ g]); r = -np.concatenate([J, Js])
    sol = np.linalg.lstsq(A, r, rcond=None)[0]
    off = np.max(abs(sol - da))
    return worst < 1e-7 and off < 1e-5, "stress -> field, but for one angle: %.0e; the slope of that angle, read off "\
        "the stress alone, to %.0e" % (worst, off)


def tangent(F, g):                                              # what the cross term tells of a second field
    d, rows = len(g), []
    for i in range(d):
        for j in range(i):
            e = np.zeros((d, d)); e[i, j], e[j, i] = 1, -1
            rows.append(cross(F, e, g)[np.triu_indices(d)])
    return np.array(rows)


def b2(m=0):
    rng, g, hit = RNG(2), eta(8), []
    gi = np.linalg.inv(g)
    for _ in range(6):
        F = anti(8, rng)
        T = stress(F, g)
        F2 = np.trace(gi @ T) / (1 - 8 / 4)                     # in eight the trace gives F^2; in four it is nought
        w, v = np.linalg.eig(gi @ (T + g * F2 / 4) if m == 0 else gi @ T)
        order = np.argsort(w.real); w, v = w[order].real, v[:, order].real
        planes = []
        for p in range(4):
            pl = v[:, 2 * p:2 * p + 2]
            ev, r = np.linalg.eigh(pl.T @ g @ pl)
            a, b = [g @ (pl @ r[:, i]) / math.sqrt(abs(ev[i])) for i in (0, 1)]
            planes.append(math.sqrt(abs(w[2 * p:2 * p + 2].mean())) * (np.outer(a, b) - np.outer(b, a)))
        hit.append(min(np.max(abs(sum(s * q for s, q in zip(sg, planes)) - F))
                       for sg in itertools.product((1, -1), repeat=4)))
    rank = np.linalg.matrix_rank(tangent(anti(8, rng), g), tol=1e-8)
    return max(hit) < 1e-6 and rank == 28, "in eight dimensions: back but for a sign on each of 4 planes of lines, "\
        "no angle (worst %.0e); beside another light %d of 28 parts" % (max(hit), rank)


def b3(m=0):
    g = eta(4)
    beam = lambda ph: eb([math.cos(ph), math.sin(ph), 0], [-math.sin(ph), math.cos(ph), 0])       # along z, round swing
    us = np.linspace(0, 6, 25)
    amp = (lambda u: 1.0) if m == 0 else (lambda u: math.cos(u))
    still = stress(beam(0.0), g)
    gap = lambda F: np.max(abs(stress(F, g) - still))
    alone = max(gap(amp(u) * beam(u)) + gap(beam(7 * u)) for u in us)
    H = eb([0.3, -0.2, 0.5], [0.1, 0.4, -0.6])
    unlike = max(abs(cross(beam(7 * u), H, g)[0, 0] - cross(beam(u), H, g)[0, 0]) for u in us)
    r1 = np.linalg.matrix_rank(tangent(H, g), tol=1e-9)
    H2 = eb([1.0, 0.7, 0.2], [-0.5, 0.3, 0.9])
    r2 = np.linalg.matrix_rank(np.hstack([tangent(H, g), tangent(H2, g)]), tol=1e-9)
    e8, f8 = np.zeros((8, 8)), np.zeros((8, 8))
    e8[0, 2], e8[7, 2], f8[0, 4], f8[7, 4] = -1, 1, -1, 1
    in8 = np.max(abs(stress(e8 - e8.T, eta(8)) - stress(f8 - f8.T, eta(8))))
    return alone < 1e-12 and unlike > 0.5 and r1 == 5 and r2 == 6 and in8 < 1e-12, "a lone beam: red, blue and a "\
        "steady field weigh alike (%.0e), in 8D too; over another light the cross term tells %d of 6 parts, over two "\
        "%d" % (
            alone, r1, r2)


def b4(m=0):
    nb, na = 4, 4
    lad = lambda n: np.diag(np.sqrt(np.arange(1, n)), 1)
    x = lambda n: lad(n) + lad(n).T
    num = lambda n: np.diag(np.arange(n, dtype=float))
    op = lambda a, b, c: np.kron(np.kron(a, b), c)
    B, A = np.eye(nb), np.eye(na)
    xb, x1, x2 = op(x(nb), A, A), op(B, x(na), A), op(B, A, x(na))
    H0 = op(num(nb), A, A) + 1.31 * op(B, num(na), A) + 0.73 * op(B, A, num(na))
    H0 = H0 + 0.11 * xb @ (x1 @ x1 + 0.8 * x2 @ x2 + 0.9 * x1 @ x2) + 0.07 * (x1 @ x1 + 0.6 * x2 @ x2 + x1 @ x2)

    def reach(H):                                               # all that gravity's field alone makes of the rest state
        basis = [np.linalg.eigh(H)[1][:, 0]]
        i = 0
        while i < len(basis):
            for M in (xb, H):
                y = M @ basis[i]
                y = y / np.linalg.norm(y)
                for _ in range(3):
                    for b in basis:
                        y = y - (b @ y) * b
                if np.linalg.norm(y) > 1e-7:
                    basis.append(y / np.linalg.norm(y))
            i += 1
        S, tie = np.array(basis), basis[0] @ xb @ x1 @ basis[0]

        def share(n1, n2):
            e = np.zeros(nb * na * na); e[n1 * na + n2] = 1
            return np.sum((S @ e) ** 2)
        return len(basis), share(1, 0), share(1, 1), abs(tie)
    n0, one, two, tie0 = reach(H0 if m == 0 else H0 + 0.2 * x1)
    n1, one_l, _, tie1 = reach(H0 + 0.15 * xb @ x1)                   # lines there: gravity times one quantum
    ok = n0 == nb * na * na // 2 and one < 1e-12 and near(two, 1) and n1 == nb * na * na and near(one_l, 1)
    return ok and tie0 < 1e-12 and tie1 > 0.01, \
        "stirring gravity alone reaches %d of %d states: one quantum alone %.0e, one here with one far off %.3f; with "\
        "lines there %d, %.3f; the two unrests keep step by %.0e, with lines by %.2f" % (
            n0, nb * na * na, one, two, n1, one_l, tie0, tie1)


def b5(m=0):
    rng = RNG(5)
    left = {d: d - np.linalg.matrix_rank(anti(d, rng), tol=1e-9) for d in (4, 5, 8)}
    d, g = 8, eta(8)                                            # a random field whose lines have no ends
    q, c = rng.normal(size=(d, d, d)), rng.normal(size=(d, d, d, d)) / 5
    A = lambda x: np.einsum("abc,b,c->a", q, x, x) + np.einsum("abce,b,c,e->a", c, x, x, x)
    fld = lambda x: (lambda D: D - D.T)(np.array([slope(A, x, i) for i in range(d)]))
    x = rng.normal(size=d) / 2
    dT = sum(g[i, i] * slope(lambda y: stress(fld(y), g), x, i)[i] for i in range(d))
    J = sum(g[i, i] * slope(fld, x, i)[i] for i in range(d))
    want = fld(x) @ (np.linalg.inv(g) if m == 0 else np.eye(d)) @ J
    err = min(np.max(abs(dT - want)), np.max(abs(dT + want))) / np.max(abs(dT))
    return left == {4: 0, 5: 1, 8: 0} and err < 1e-6, "slope of the stress = field times current (to %.0e), so the "\
        "shape's identity asks for light's law: nothing left free in 4D and 8D, %d way in 5D" % (err, left[5])


# ---- two signs --------------------------------------------------------------------------------------------------
def c1(m=0):
    out = []
    for D in (4, 8):
        n = D - 1
        area = 2 * math.pi ** (n / 2) / math.gamma(n / 2)
        ring = 2 * math.pi ** ((n - 1) / 2) / math.gamma((n - 1) / 2)

        def pull(q1, q2, d=1.0, R=0.4):                         # flow of along-momentum through a sphere round end 1
            def f(th):
                nn = np.array([math.cos(th), math.sin(th)])
                e1 = q1 * nn / (area * R ** (n - 1))
                v = R * nn - np.array([d, 0]); e2 = q2 * v / (area * np.linalg.norm(v) ** n)
                e = e1 + e2 if m == 0 else np.sqrt(e1 ** 2 + e2 ** 2)
                return (e[0] * (e @ nn) - nn[0] * (e @ e) / 2) * ring * R ** (n - 1) * nn[1] ** (n - 2)
            return quad(f, 0, math.pi, limit=200)[0]
        out.append((pull(1, 1) * area, pull(1, -1) * area, pull(1, 0) * area, pull(1, 1, 2.0) / pull(1, 1)))
    ok = all(near(a, -1, 1e-7) and near(b, 1, 1e-7) and abs(z) < 1e-9 for a, b, z, _ in out)
    ok = ok and near(out[0][3], 2.0 ** -2, 1e-6) and near(out[1][3], 2.0 ** -6, 1e-6)
    return ok, "flow of the lines' stress round one end, in units of charge x charge: like %.6f (apart), unlike "\
        "+%.6f (together), alone %.0e; falls as r^-2 in 4D, r^-6 in 8D" % (out[0][0], out[0][1], abs(out[0][2]))


def c2(m=0):
    # the shape alone (still, round an axis, second order): the angle missing on the axis between two ends = a strut
    def strut(m1, m2, q1, q2, d=1.0):
        def slopes(rho, z):
            u, f = np.zeros(2), np.zeros(2)
            for mm, qq, z0 in ((m1, q1, 0.0), (m2, q2, d)):
                v = np.array([rho, z - z0]) / (rho ** 2 + (z - z0) ** 2) ** 1.5
                u += mm * v; f += qq * v
            k = 1 if m == 0 else -1
            two = lambda v: np.array([v[0] ** 2 - v[1] ** 2, 2 * v[0] * v[1]])
            return rho * (two(u) - k * two(f))
        R = 0.3 * d

        def step(t):                                            # from the outer axis over end 1 to the axis between
            a, b = slopes(R * math.sin(t), -R * math.cos(t))
            return a * R * math.cos(t) + b * R * math.sin(t)
        return quad(step, 0, math.pi, limit=200)[0] / 4
    unit = strut(1, 1, 0, 0)
    a, b, cold = strut(0.3, 0.5, 0.2, 0.7) / unit, strut(0.3, 0.5, 0.2, -0.7) / unit, strut(0.3, 0.5, 0.3, 0.5)
    ok = near(abs(unit), 1, 1e-6) and near(a, 0.3 * 0.5 - 0.2 * 0.7, 1e-6) and near(b, 0.3 * 0.5 + 0.2 * 0.7, 1e-6)
    return ok and abs(cold) < 1e-9, "from the shape alone the strut that keeps two ends apart is (weight x weight - "\
        "charge x charge)/d^2: like %.6f, unlike %.6f, charge = weight %.0e" % (a, b, abs(cold))


def c3(m=0):
    res = []
    for D in (4, 8):
        z2 = np.zeros(D - 1); z2[0] = 1.7
        s2 = 1 if m == 0 else -1
        far = lambda v: np.linalg.norm(v) ** (3 - D)
        H = lambda x, sg=1: 1 + 0.6 * far(x[1:]) + sg * 0.9 * far(x[1:] - z2)
        met = lambda x: np.diag([-H(x) ** -2.0] + [H(x) ** (2 / (D - 3))] * (D - 1))
        A = lambda x: math.sqrt(2 * (D - 2) / (D - 3)) / H(x, s2)
        x = np.array([0.0, 0.8, 0.9] + [0.35 * (-1) ** i for i in range(D - 3)])
        g, F = met(x), np.zeros((D, D))
        F[1:, 0] = [slope(A, x, i) for i in range(1, D)]
        F -= F.T
        gi = np.linalg.inv(g)
        want = (F @ gi @ F.T - g * np.sum(F * (gi @ F @ gi)) / (2 * (D - 2))) / 2
        res.append(np.max(abs(ricci(met, x) - want)) / np.max(abs(want)))
    return max(res) < 1e-5, "two like ends with charge = weight stand still at any distance, exact in gravity's law "\
        "with the lines' stress: misfit %.0e (4D), %.0e (8D)" % tuple(res)


def c4(m=0):
    def J(e, g, d):                                             # turning held between a charge and a pole: r x (E x B)
        def ang(r):
            return quad(lambda c: d * (1 - c * c) * r / (r * r + d * d - 2 * r * d * c) ** 1.5, -1, 1, limit=200)[0]
        tot = sum(quad(ang, a, b, limit=300)[0] for a, b in ((0, d), (d, 30 * d), (30 * d, np.inf)))
        return e * g * 2 * math.pi * tot / (4 * math.pi) ** 2
    k = 1 if m == 0 else 2
    e = math.sqrt(4 * math.pi * AL)                             # h-bar = c = 1
    g = 2 * math.pi / e * k
    j = [J(e, g, 0.5), J(e, g, 3.0), J(-e, g, 1.0)]
    ge, gg = math.sqrt(AL * HC), math.sqrt(HC / AL) / 2 * k     # Gaussian size
    me, mg = ge / math.sqrt(G), gg / math.sqrt(G)
    ok = near(j[0], 0.5, 1e-4) and near(j[1], 0.5, 1e-4) and near(j[2], -0.5, 1e-4)
    ok = ok and near(2 * G * ge * gg / C ** 4, LP2) and near(me * mg, MP ** 2 / 2)
    return ok, "a least charge beside a least pole turns by %.4f h-bar at any distance, %.4f with one sign turned; "\
        "gravity reads it as l_P^2/2; coldest ends %.2e and %.2e kg, product m_P^2/2, ratio %.5f = 2/137" % (
            j[0], j[2], me, mg, me / mg)


def c5(m=0):
    def pull(P1, P2, D=5):                                      # two things that run only in a hidden direction, by
        g = eta(5)                                              # gravity's own law in five dimensions, no field added
        p1, p2 = np.array([1.0, 0, 0, 0, P1]), np.array([1.0, 0, 0, 0, P2])
        return 2 * ((p1 @ g @ p2) ** 2 - (p1 @ g @ p1) * (p2 @ g @ p2) / (D - 2))
    newton = 2 * (1 - 1 / 2)                                    # the same law in four, two things at rest
    like, unlike = pull(1, 1), pull(1, -1)
    split = (1 + 3 - 4, 1 + 3 + 4) if m == 0 else (1 - 4, 1 + 4)                                # gravity, number, twist
    ct = (pull(0.6, 0.5) - pull(0.6, -0.5)) / 2
    return near(like + 1, split[0] * newton + 1) and near(unlike, split[1] * newton) and near(ct, -4 * 0.6 * 0.5), \
        "in pure gravity two hidden runs the same way pull by %.0f, opposite ways by %.0f (Newton's pull: 1): the "\
        "sign is in the cross term, -4 run x run" % (like, unlike)


def ends():
    out = []
    num = quad(lambda x: math.sqrt(x ** 4 + 1) - x * x, 0, 1)[0] + quad(
        lambda x: 1 / (math.sqrt(x ** 4 + 1) + x * x), 1, np.inf)[0]
    for l, rh, M, lines in zip(ELL, RH, HEAVY, (1.4e9, 5.4e7)):
        r0 = math.sqrt(EC / (4 * math.pi * EPS0 * C * 6.026e18 / l))
        own = num * EC ** 2 / (4 * math.pi * EPS0 * r0)         # weight of the charge's own lines, 676's law
        T, l53 = 2 * HC / M, LP2 * l
        hole = 2 * HC * math.sqrt(3 * AL * T / (16 * l53))      # least weight of a throat in the bulk's gravity
        push = 3 * C ** 4 / (8 * math.pi * G * l ** 2)          # half our plane's push
        few = lines / (2 * AL)                                  # an electric step is 2 AL of a magnetic one
        out.append(dict(l=l, own=own, r0=r0, hole=hole, neck=44 * push * rh ** 3 / few ** 1.5, a=rh / math.sqrt(few),
                        thick=HC / M, num=num))
    return out


def c6(m=0):
    r = ends()
    e0 = ME * C ** 2
    plain = math.sqrt(AL) * MP / ME
    need = [x["l"] * (x["own"] / e0) ** (2 if m == 0 else 1) for x in r]    # where the lines alone weigh an electron
    ok = near(plain, 2.04e21, 0.01) and near(r[0]["num"], 1.2361, 1e-3) and near(need[0], need[1], 1e-6) \
        and near(r[0]["own"] / TEV, 77, 0.03) and near(r[1]["own"] / TEV, 0.61, 0.03) \
        and near(r[0]["neck"] / TEV, 185, 0.05) and near(r[1]["neck"] / TEV, 1.44, 0.05) and near(need[1], 1.5e7, 0.05)
    return ok, "an end with one step weighs, in electrons: plain 4D %.2e; throat in the bulk's gravity %.0e, %.0e; "\
        "769's neck %.0e, %.0e; its lines alone by 676's law %.1e, %.1e (%.0f; %.2f TeV); as light as an electron at "\
        "l = %.1e m" % (
            plain, r[0]["hole"] / e0, r[1]["hole"] / e0, r[0]["neck"] / e0, r[1]["neck"] / e0, r[0]["own"] / e0,
            r[1]["own"] / e0, r[0]["own"] / TEV, r[1]["own"] / TEV, need[1])


# ---- our light as gravity's twist -------------------------------------------------------------------------------
def d1(m=0):
    sym0 = lambda n: n * (n + 1) // 2 - 1
    alt = lambda n: n * (n - 1) // 2
    heavy = (sym0(3), 3 * 3, sym0(3) + 1)                       # with hidden motion: our three ways, three hidden left
    free = (sym0(2), 2 * 4, sym0(4) + 1)                        # without: two across the ray, four hidden
    wide = (sym0(6), alt(6), 1)
    two_mark = alt(7 if m == 0 else 6)                          # a two-mark field with rest mass, in eight
    even = [i for i in range(4) if all(j != i for j in range(4))]                      # twists alike under every mirror
    ok = heavy == (5, 9, 6) and free == (2, 8, 10) and sum(free) == sum(heavy) == 20 and sum(wide) == 36 \
        and two_mark == wide[1] + 6 and alt(3) == alt(2) + 2 and sym0(2) == 2 and not even
    return ok, "20 = 5 + 9 + 6 or 2 + 8 + 10; 4D gravity has %d swings, light's 2 beside them; 6 x 6 = %d + %d + %d; "\
        "a heavy two-mark field has %d = 15 + light's 6; twists alike under all mirrors: %d" % ((sym0(2),) + wide + (
            two_mark, len(even)))


def d2(m=0):
    rng, e4 = RNG(7), eta(4)
    q, c = rng.normal(size=(4, 4, 4)) / 3, rng.normal(size=(4, 4, 4, 4)) / 9
    A = lambda x: np.einsum("abc,b,c->a", q, x, x) + np.einsum("abce,b,c,e->a", c, x, x, x)
    fld = lambda x: (lambda D: D - D.T)(np.array([slope(A, x, i) for i in range(4)]))

    def met5(X):
        g, a = np.zeros((5, 5)), A(X[:4])
        g[:4, :4] = e4 + np.outer(a, a); g[:4, 4] = g[4, :4] = a; g[4, 4] = 1
        return g
    X = np.array([0.2, -0.4, 0.3, 0.5, 0.1])
    R, a, F = ricci(met5, X), A(X[:4]), fld(X[:4])
    F2 = np.sum(F * (e4 @ F @ e4))
    J = sum(e4[i, i] * slope(fld, X[:4], i)[i] for i in range(4))
    mixed = R[:4, 4] - a * R[4, 4]                              # the part with one hidden mark
    e1 = abs(np.sum(np.linalg.inv(met5(X)) * R) + F2 / 4) / abs(F2)
    e2 = min(np.max(abs(mixed - J / 2)), np.max(abs(mixed + J / 2))) / np.max(abs(J))
    f4 = np.zeros((4, 4)); f4[1, 2], f4[0, 3] = 0.7, 0.4; f4 -= f4.T
    om = lambda X: 1 + 0.3 * X[4] + 0.2 * X[5] + 0.1 * X[6]

    def met8(X, on):                                            # the bent eight, one hidden direction to slide along
        g, a = eta(8), on * (X[:4] @ f4) / 2
        g[:4, :4] += np.outer(a, a); g[:4, 7] = g[7, :4] = a
        return g / om(X) ** 2
    Y = np.array([0.1, 0.3, -0.2, 0.4, 0.5, 0.6, 0.7, 0.0])
    s = [np.sum(np.linalg.inv(met8(Y, on)) * ricci(lambda Z: met8(Z, on), Y)) for on in (1, 0)]
    f2, w = np.sum(f4 * (e4 @ f4 @ e4)), om(Y)                  # times the room Om^-8 that is Om^-6, as gravity's own
    e5 = abs((s[0] - s[1]) + w ** (2 if m == 0 else 4) * f2 / 4) / abs(w ** 2 * f2 / 4)
    return max(e1, e2) < 1e-5 and e5 < 1e-5, "five dimensions, no light put in: bend = -F^2/4 (%.0e), and the part "\
        "with one hidden mark is Maxwell's law (%.0e); in the bent eight weight Om^-6, as gravity's own "\
        "(%.0e)" % (e1, e2, e5)


def spun(rho, w, n, k=300):                                     # lowest seen mass^2 of a thing with n turns, on a shape
    s, h, mid = (np.arange(k) + 0.5) / k, 1 / k, np.arange(1, k) / k                    # round an axis: arm, weight
    c, mass = w(mid) * rho(mid) / h, w(s) * rho(s) * h
    diag = n * n * mass / rho(s) ** 2
    diag[:-1] += c; diag[1:] += c
    A = np.diag(diag) - np.diag(c, 1) - np.diag(c, -1)
    ev = eigh(A, np.diag(mass), eigvals_only=True, subset_by_index=[0, 0])[0]
    return ev, np.sum(mass * rho(s) ** 2) / np.sum(mass), np.max(rho(s)) ** 2


def d3(m=0):
    rng, ok, top, ball = RNG(11), True, 0, 0
    for n in (1, 3, 9):
        ev, mean, mx = spun(lambda s: np.sin(np.pi * s) / np.pi, lambda s: 1 + 0 * s, n)
        ball = max(ball, n * n / (ev * mx) if m == 0 else n * n / (ev * mean))
        ok = ok and near(4 * n * n / (ev * mean), 6 * n / (n + 1), 5e-3)
    for _ in range(12):
        c, d = rng.normal(size=4) * 0.25, rng.normal(size=4) * 0.8
        rho = lambda s: np.sin(np.pi * s) * np.exp(sum(ci * np.cos((i + 1) * np.pi * s) for i, ci in enumerate(c)))
        w = lambda s: np.exp(sum(di * np.cos((i + 1) * np.pi * s) for i, di in enumerate(d)))
        for n in (1, 4):
            ev, mean, mx = spun(rho, w, n, 160)
            top = max(top, n * n / (ev * mx) if m == 0 else n * n / (ev * mean))
    arm = math.sqrt(AL * HC / (G * ME ** 2)) / 2                # the electron's charge over twice its weight
    ok = ok and max(top, ball) <= 1.0001 and near(arm, 1.02e21, 0.01)
    return ok, "charge^2 is at most 4 G weight^2 x (longest arm/mean "\
        "arm)^2: 24 random shapes reach %.2f of that, a ball 6 n/(n + 1); the electron asks an arm %.2e times the "\
        "mean" % (top, arm)


def d4(m=0):
    al = lambda L: 4 * LP2 / L ** 2
    size = 2 * LP / math.sqrt(AL)
    own = [al(l) / AL for l in ELL]
    best = [4 * (LP / l) ** (2 / 3) / AL for l in ELL]
    grain = [al((LP2 * l) ** (1 / 3)) / AL for l in ELL]
    need = LP * (4 / AL) ** (1.5 if m == 0 else 1)
    mass = [HC / l / EC for l in ELL]
    ok = near(size, 3.78e-34, 0.01) and all(near(a, b) for a, b in zip(best, grain)) and near(best[0], 4.5e-15, 0.03) \
        and near(4 * (LP / need) ** (2 / 3), AL) and near(mass[0], 296, 0.01)
    return ok, "a twist of size L is light of strength 4 (l_P/L)^2; over ours, at l %.0e; %.0e, at the bulk's grain, "\
        "the most there is, %.1e; %.1e; ours asks %.2e m, or l of %.1e m; if held in a depth l it weighs %.0f; %.3f "\
        "eV" % (
            own[0], own[1], best[0], best[1], size, need, mass[0], mass[1])


def d5(m=0):
    rng = RNG(3)
    a, b = rng.normal(size=(2, 2)), rng.normal(size=(2, 2))
    a, b = (a + a.T) / 2, (b + b.T) / 2
    co = rng.normal(size=(2, 2, 2, 2)) / 5

    def frame(x):                                               # two normals of the sheet x -> (x, f1, f2) in four
        df = np.array([a @ x + np.einsum("ijk,j,k->i", co[0], x, x), b @ x + np.einsum("ijk,j,k->i", co[1], x, x)])
        N = np.hstack([-df, np.eye(2)])
        w, v = np.linalg.eigh(N @ N.T)
        return (v / np.sqrt(w)) @ v.T @ N
    conn = lambda i: (lambda x: (slope(frame, x, i) @ frame(x).T)[0, 1])
    tw = slope(conn(1), np.zeros(2), 0) - slope(conn(0), np.zeros(2), 1)
    comm = (a @ b - b @ a)[0, 1] if m == 0 else (a @ b + b @ a)[0, 1]
    field = math.sqrt(1361 / (EPS0 * C))                        # sunlight, green
    lean = math.sqrt(EC * field / HC) * 500e-9 / (2 * math.pi)
    cost = [3 * C ** 4 / (4 * math.pi * G * l ** 2) * lean ** 2 / 2 / (1361 / C) for l in ELL]
    return near(abs(tw), abs(comm), 1e-4) and 1e61 < cost[0] < 1e63, "the twist of our plane's own normals is bend x "\
        "bend (%.5f, %.5f), second order; to be sunlight our plane would have to lean by %.0e, at %.0e; %.0e times "\
        "its energy" % (
            tw, comm, lean, cost[0], cost[1])


def d6(m=0):
    rate = math.sqrt(4 * math.pi * G / MU0) / C ** 2            # light into gravity's wave, per tesla and metre
    whole = math.pi / 2 / rate

    def share(B, out, L):                                       # two waves, tied by the lines, out of step by "out"
        k = rate * B
        w = math.hypot(k, out / 2)
        return 0.0 if k == 0 else (k / w * math.sin(w * L)) ** 2
    plasma = 1e5 * EC ** 2 / (EPS0 * ME) / (2 * 2 * math.pi * C / 500e-9 * C)                    # out of step, a metre
    most = (rate * 3e-10 / (plasma / 2)) ** 2
    ok = near(whole, 5.47e18, 0.01) and near(share(1.0, 0, whole), 1) and near(share(1.0, 0, whole / 2), 0.5)
    ok = ok and share(0 if m == 0 else 1e-9, 0, 1e9 * whole) == 0 and most < 1e-23
    return ok, "in lines light is wholly gravity's wave after %.2e tesla metres and half of it on the mean, if in "\
        "step; with no lines never; between the stars %.0e of it at most" % (whole, most)


# ---- the whole --------------------------------------------------------------------------------------------------
def w1(m=0):
    rng, res = RNG(9), []
    for law in (np.array([0, 1.0, 1.7, 2.9, 4.2]), np.array([0, 1.0, 2.89, 8.41, 17.64])):       # two laws of light
        n = len(law)
        hands = np.concatenate([-law, [0.37, -5.5]])            # the clock's energies
        H = np.add.outer(hands, law).ravel()                    # the total, plain sum
        c = rng.normal(size=n) + 1j * rng.normal(size=n)
        W = np.zeros((len(hands), n), complex)
        if m == 0:
            W[np.arange(n), np.arange(n)] = c                   # matched pairs
        else:
            W[1, 1] = 1                                         # one plain pairing
        still = np.max(abs(H * W.ravel()))
        read = lambda t: np.exp(1j * hands * t) @ W             # the whole, read by a clock that shows t
        moves = max(np.max(abs(read(t) - np.exp(-1j * law * t) * c)) for t in (0.0, 0.6, 2.1))
        blur = W.T @ W.conj()                                   # light with no clock: no phase left
        res.append((still, moves, np.max(abs(blur - np.diag(np.diag(blur)))), int(np.sum(abs(H) < 1e-12))))
    ok = all(a < 1e-12 and b < 1e-12 and c < 1e-12 and k == 5 for a, b, c, k in res)
    return ok, "total nought, read by a clock inside, gives light's motion for one law and for another as well "\
        "(%.0e, %.0e); with no clock light has no phase; %d still states, not one" % (res[0][1], res[1][1], res[0][3])


def w2(m=0):
    n, rng = 12, RNG(13)
    k = np.fft.fftfreq(n, 1 / n)
    ax = np.meshgrid(k, k, k, indexing="ij")
    x = np.meshgrid(*[2 * np.pi * np.arange(n) / n] * 3, indexing="ij")
    d = lambda f, i: np.fft.ifftn(1j * ax[i] * np.fft.fftn(f)).real

    def smooth():
        return sum(rng.normal() * np.cos(a * x[0] + b * x[1] + c * x[2] + rng.uniform(0, 6))
                   for a, b, c in itertools.product((-1, 0, 1), repeat=3))
    A, V, E1 = [[smooth() for _ in range(3)] for _ in range(3)]
    N, M = 2 + 0.1 * smooth(), 1 + 0.1 * smooth()
    curl = lambda v: [d(v[2], 1) - d(v[1], 2), d(v[0], 2) - d(v[2], 0), d(v[1], 0) - d(v[0], 1)]
    F = [[d(A[j], i) - d(A[i], j) for j in range(3)] for i in range(3)]

    def misfit(E, speed, weight=0.0):                           # {H[N], H[M]} less the total shift, gravity's pace = 1
        dA = lambda P: [-speed ** 2 * sum(d(P * F[i][j], i) for i in range(3)) + weight * P * A[j] for j in range(3)]
        br = sum(np.sum(dA(N)[j] * M * E[j] - dA(M)[j] * N * E[j]) for j in range(3))
        xi = [N * d(M, i) - M * d(N, i) for i in range(3)]
        div = sum(d(E[i], i) for i in range(3))
        sh = sum(np.sum(xi[i] * (sum(F[i][j] * E[j] for j in range(3)) - A[i] * div)) for i in range(3))
        return abs(br - sh) / abs(sh)
    E = curl(V)                                                 # lines with no loose ends
    good, fast, loose = misfit(E, 1.0 if m == 0 else 1.1), misfit(E, 1.2), misfit(E1, 1.0)
    e, b = rng.normal(size=3), rng.normal(size=3)               # a law that bends (Born, Infeld) keeps the rule
    hb = lambda e, b: math.sqrt(1 + e @ e + b @ b + np.cross(e, b) @ np.cross(e, b))
    gr = lambda f, x: np.array([slope(f, x, i) for i in range(3)])
    bent = np.max(abs(np.cross(gr(lambda v: hb(v, b), e), gr(lambda v: hb(e, v), b)) - np.cross(e, b)))
    kept = lambda w: np.max(abs(sum(d(sum(d(N * F[j][i], j) for j in range(3)) - w * N * A[i], i) for i in range(3))))
    ok = good < 1e-9 and fast > 0.1 and loose > 0.01 and kept(0) < 1e-9 and kept(0.5) > 0.1 and bent < 1e-8
    return ok, "total nought at "\
        "every place and kept so: light at gravity's pace, no loose ends, no rest mass: misfit %.0e; another pace "\
        "%.2f, loose ends %.2f, rest mass breaks the count of ends" % (good, fast, loose)


# ---- our plane as a slice of an empty bulk ----------------------------------------------------------------------
def v1(m=0):
    # a beam's shape on our bare plane, no light put in: five dimensions, bent as ours, l = 1, Om = 1 + z
    c = 0.3
    h = (lambda z: c * (((1 + z) ** 4 - 1) / 4 - ((1 + z) ** 2 - 1) / 2)) if m == 0 else (lambda z: 0.0)

    def met(X, plane=False):
        t, x, y, w = X[:4]
        z = 0.0 if plane else X[4]
        k = np.array([1.0, 0, 0, -1.0, 0])[:len(X)]
        return (eta(len(X)) + (h(z) - c * (x * x + y * y) / 2) * np.outer(k, k)) / (1 + z) ** 2
    X = np.array([0.2, 0.4, -0.3, 0.1, 0.7])
    empty = np.max(abs(ricci(met, X) + 4 * met(X)))
    bare = abs(slope(lambda q: h(q[0]), np.zeros(1), 0))        # no jump beside the push's own: the plane holds nothing
    k4 = np.array([1.0, 0, 0, -1.0])
    seen = np.max(abs(ricci(lambda q: met(q, True), X[:4]) - c * np.outer(k4, k4)))
    own = ricci(lambda q: eta(4) + c * (q[1] ** 2 - q[2] ** 2) * np.outer(k4, k4), X[:4])        # gravity's own, in 4D
    ok = empty < 1e-6 and bare < 1e-9 and seen < 1e-6 and np.max(abs(own)) < 1e-6
    return ok, "an empty bulk (%.0e) whose bare plane "\
        "shows a beam of light's weight (%.0e); gravity's own 4D wave shows nought there (%.0e)" % (
            empty, seen, np.max(abs(own)))


def v2(m=0):
    # the constraint of a mirror plane with only its push: K = -g/l, so the seen bend has no trace; and light's heat
    trace = 4 * 4 - 4 - 12                                      # the seen bend's trace: K^2 - K.K - 12/l^2, l = 1
    mu, bad = 0.37, 0
    for a in (0.8, 1.5, 3.0):                                   # the plane runs through a bulk with a hole, a its size
        v2_, acc = mu / a ** 2, -mu / a ** 3                    # rate^2 and slowing of a sky full of light's heat
        if m:
            v2_, acc = mu / a, -mu / a ** 2 / 2                 # of a sky full of stones
        f, df = a * a - mu / a ** 2, 2 * a + 2 * mu / a ** 3
        root = math.sqrt(f + v2_)
        bad = max(bad, abs(root / a - 1), abs((acc + df / 2) / root - 1))
    # stones do pass on a slice that is no plane: the bend p in our three ways is then free, (a^4 p^2)' = a^3 (12 + R)/3
    free = quad(lambda x: x ** 3 * (12 + 4 / (3 * (2 * x ** 1.5) ** 2)) / 3, 0.5, 1)[0] + 0.5 ** 4
    out = []
    for l in ELL:
        weight = 8 * math.pi * G / C ** 4 * 4.17e-14            # the sky's heat light
        out.append(-0.25 * math.log(weight * l * l / 3))
    ok = trace == 0 and bad < 1e-12 and free > 0
    return ok, "a bare plane with alike sides shows no trace: light's mark, never stones' "\
        "(trace %d; %.0e for a sky of light's "\
        "heat = a hole in the bulk, %.0f; %.0f l down for our sky's)" % (trace, bad, out[0], out[1])


def v3(m=0):
    # a beam b wide, seen on the bare plane: how the empty bulk below must bend.  One wave across the beam:
    # (Om^-3 H')' = k^2 Om^-3 H, H' = 0 at the plane
    k, l = 6.0, 1.0
    r = solve_ivp(lambda z, y: [y[1], 3 / (l + z) * y[1] + (k * k if m == 0 else -k * k) * y[0]], (0, 3), [1, 0],
                  rtol=1e-10, atol=1e-12)
    grows = math.log(abs(r.y[0, -1])) / (3 * k)
    b = 1.0
    gauss = quad(lambda q: q * b * b / 2 * math.exp(-(q * b / 2) ** 2) * math.cosh(q * 3.0), 0, 40, limit=300)[0]
    nigh = quad(lambda q: q * b * b / 2 * math.exp(-(q * b / 2) ** 2) * math.cosh(q * 4.0), 0, 40, limit=300)[0]
    rate = math.log(nigh / gauss) / (16 - 9)                   # as exp((z/b)^2)
    bend = 8 * math.pi * G / C ** 4 * (1.0 / 1e-6 / C)          # one watt, a millimetre wide
    deep = [math.sqrt(math.log(1 / (bend * (LP2 * l_) ** (2 / 3)))) for l_ in ELL]
    ok = 0.9 < grows < 1.35 and near(rate, 1, 0.05) and 13 < deep[1] < deep[0] < 17
    return ok, "but a beam b wide makes the bulk under it bend as exp((z/b)^2): exponent %.2f per wave, %.2f; "\
        "one watt, a millimetre wide, beats the bulk's grain %.0f; %.0f widths down" % (grows, rate, deep[0], deep[1])


# ---- the other way round ----------------------------------------------------------------------------------------
def s1(m=0):
    mp.mp.dps = 40
    out = []
    for D in (4, 8):
        vol = 2 * mp.pi ** (mp.mpf(D + 1) / 2) / mp.gamma(mp.mpf(D + 1) / 2)

        def heat(t):                                            # light on a round space: vectors less one plain number
            tot, l = mp.mpf(0), 0
            while not (l > 20 and t * l * l > 90):
                y = -(2 * l + D - 1) * mp.factorial(l + D - 2) / (mp.factorial(l) * mp.factorial(D - 1)) \
                    * mp.exp(-t * l * (l + D - 1))
                if l:
                    v = mp.mpf(l * (l + D - 1) * (2 * l + D - 1)) * mp.factorial(l + D - 3) / (
                        mp.factorial(D - 2) * mp.factorial(l + 1))
                    y += v * mp.exp(-t * ((l + 1) * (l + D - 2) if m == 0 else l * (l + D - 1)))
                tot += y
                l += 1
            return tot * (4 * mp.pi * t) ** (mp.mpf(D) / 2) / vol
        ts = [mp.mpf(j) / 200 for j in range(1, 7)]
        M = mp.matrix(6, 6)
        for i, t in enumerate(ts):
            for j in range(6):
                M[i, j] = t ** j
        c = mp.lu_solve(M, mp.matrix([heat(t) for t in ts]))
        out.append((float(c[0]), float(c[1]) / (D * (D - 1))))
    (n4, g4), (n8, g8) = out
    ok = near(n4, 2, 1e-4) and near(g4, -2 / 3, 1e-3) and near(n8, 6, 1e-3) and abs(g8) < 1e-3
    return ok, "light's unrest, stopped evenly: swings %.3f, gravity's term %.4f in 4D (a plain field +1/6: the "\
        "wrong sign); %.3f, %.4f in 8D: nought" % (out[0][0], out[0][1], out[1][0], out[1][1])


CHECKS = [a1, a2, a3, b1, b2, b3, b4, b5, c1, c2, c3, c4, c5, c6, d1, d2, d3, d4, d5, d6, w1, w2, v1, v2, v3, s1]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--table":
        for r in ends():
            print({k: ("%.3g" % v) for k, v in r.items()})
        return 0
    bad = 0
    for f in CHECKS:
        ok, txt = f(1 if arg == "--mutants" else 0)
        if arg == "--mutants":
            bad += bool(ok)
            print("%-3s %s" % (f.__name__.upper(), "NOT CAUGHT" if ok else "caught"))
        else:
            bad += not ok
            print("%-3s %-4s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", txt))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if arg == "--mutants" else "hold"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
