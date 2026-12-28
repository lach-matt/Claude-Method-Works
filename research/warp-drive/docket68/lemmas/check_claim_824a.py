#!/usr/bin/env python3
"""check_claim_824a.py: a second reader's own sums on CLAIM-824.md, forms 1, 2, 4, 5.  Beside CHECK-CLAIM-824A.md.
Own code and own roads; nothing is taken from claim_824.py.  l = 1 and c = 1 where nothing else is said.

  our bare plane (form 5)   N1 the trace, exact: lines down the bulk, unlike sides   N2 which shapes it can show
                            N3 light's four marks, and what has only the first   N4 round a stone of ours
                            N5 more hidden directions: the hidden tides are the trace   N6 a loose stone in the bulk
                            N7 a held stone   N8 what keeps its shape has no calm bulk; a runner in the bulk is a beam
                            N9 how far down a beam's bulk runs wild   N10 how much dark heat   N11 the rest itself
  every place (form 4)      N12 flow = pace^2 x momentum, in 3, 4, 7 directions   N13 rest mass passes
                            N14 a law that bends passes, and its waves run slower   N15 one total nought fits any law
  forms 1 and 2             N16 light given off by any motion = the unrest read along it   N17 the shape gives light
                            back, but one turn common to all   N18 one place's unrest holds all beats
Labels: exact (by hand, tried in numbers): N1 N2 N3 N5 N7 N8 N11 to N18.  First order: N4 N6.  Estimate: N9 N10.
READ in the record: l 0.667 nm to 10.607 um; 0.17 and 0.027 kinds (LITERATURE-730).  Recalled: 4.17e-14 J/m^3 of light's
heat, 0.2271 of it a kind, 7.7e-10 J/m^3 of all.
Usage: --selftest, --mutants (each check with a wrong version; every one must fail).
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import j0, jv, kv, yv

sys.dont_write_bytecode = True
ELL = (0.667e-9, 10.607e-6)
RNG = np.random.default_rng


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def diff(f, x, h=1e-3):
    return (8 * (f(x + h) - f(x - h)) - (f(x + 2 * h) - f(x - 2 * h))) / (12 * h)


# ---- our bare plane ---------------------------------------------------------------------------------------------
def sky(V, a):                                                  # bend's trace of an even flat sky with rate^2 = V/a^2
    return 6 * (diff(V, a) / 2 / a + V(a) / a ** 2)


def n1(m=0):
    """moving planes with only their push; (their bend) s = sqrt(f + v^2) on each side, s1 + s2 = 2a"""
    bad, q2, m1, m2 = 0.0, 0.31, 0.9, 0.2
    for a in (0.7, 1.3, 2.4):
        hole = lambda x: x * x - (x * x - m1 / x ** 2)          # alike sides, a hole: v^2 = a^2 - f
        lines = lambda x: x * x - (x * x - m1 / x ** 2 + q2 / x ** 4)
        # the bulk's push straight across, times its strength, from the bulk's own law (5D, flat): G_nn - 6
        f = lambda x: x * x - m1 / x ** 2 + q2 / x ** 4
        across = 1.5 * (a * diff(f, a) + 2 * f(a)) / a ** 2 - 6
        gap = m1 - m2                                           # unlike holes: s1 - s2 = -(m1 - m2)/(2 a^3)

        def unlike(x):
            s1 = x - gap / (4 * x ** 3)
            return s1 ** 2 - (x * x - m1 / x ** 2)
        s1, s2 = a - gap / (4 * a ** 3), a + gap / (4 * a ** 3)
        assert abs(s1 ** 2 - (a * a - m1 / a ** 2) - s2 ** 2 + (a * a - m2 / a ** 2)) < 1e-12
        p = (s1 - s2) / (2 * a)                                 # the mean bend's part: p, p, p, -3p
        pp = 12 * p * p
        want = -2 * across if m == 0 else 0.0
        bad = max(bad, abs(sky(hole, a)), abs(sky(lines, a) - want) / abs(2 * across), abs(sky(unlike, a) + pp) / pp)
    return bad < 1e-7, "trace = -2 x (the bulk's push across, at our plane) - (unlike bend)^2, and nought beside: a "\
        "hole alike on both sides, lines down the bulk, unlike holes, all to %.0e" % bad


def shape(a, b, c, r):                                          # -e^2a, e^2b, e^2c (round): weight, pushes, trace R
    a1, b1, c1 = (diff(g, r) for g in (a, b, c))
    a2, c2 = (diff(lambda x: diff(g, x), r) for g in (a, c))
    eb, ec = math.exp(-2 * b(r)), math.exp(-2 * c(r))
    gt = eb * (2 * c2 + 3 * c1 ** 2 - 2 * b1 * c1) - ec
    gr = eb * (c1 ** 2 + 2 * a1 * c1) - ec
    gs = eb * (a2 + a1 ** 2 - a1 * b1 + c2 + c1 ** 2 + a1 * c1 - b1 * c1)
    return -gt, gr, gs, -(gt + gr + 2 * gs)


def n2(m=0):
    """a tube with weight nought (g_tt = 1, g_rr = 1/(1 - 2/r)) as a bare plane; the bulk by steps in the depth y:
    g(y) = e^-2y (g + y^2 Ric + ...); the rule across, R = K^2 - K.K - 12, must hold on at every step"""
    r, out = 5.3, []
    lg = math.log
    a0, b0, c0 = (lambda x: 0.0), (lambda x: -lg(1 - 2 / x) / 2), lg
    w, pr, ps, R = shape(a0, b0, c0, r)
    ric = lambda x: (0.0, -2 / x ** 3, 1 / x ** 3)              # by hand, mixed marks; R = 0
    squares = pr * pr + 2 * ps * ps + w * w
    hand = max(abs(pr - ric(r)[1]), abs(ps - ric(r)[2]))

    def bend(e):                                                # R of g + e Ric
        g = [(lambda x, f=f, i=i: f(x) + lg(1 + e * ric(x)[i]) / 2) for i, f in enumerate((a0, b0, c0))]
        return shape(*g, r)[3]
    e = 0.5
    second = (8 * (bend(e) - bend(-e)) - (bend(2 * e) - bend(-2 * e))) / (12 * e)
    want = -squares if m == 0 else 0.0                          # K' = Ric (mixed), so K.K gains y^2 Ric.Ric
    out = abs(second - want) / squares
    stone = shape(lambda x: -0.1 / x, lambda x: -lg(1 - 0.2 / x) / 2 + 0.01 * x * x, lg, r)[3]
    ok = max(abs(R), abs(w), hand) < 1e-8 and out < 1e-4 and abs(stone) > 1e-3
    return ok, "a tube of no weight, pushes %.4f and 2 x %.4f, trace %.0e: the empty bulk under it goes on to the "\
        "second step (%.0e). Any shape without trace passes, a shape with one (%.0e) doesn't start" % (
            pr, ps, R, out, stone)


def n3(m=0):
    """light's marks: no trace; (table)^2 one number all over; weight above nought.  1 yes, 0 no"""
    lg, r = math.log, 3.1
    f = lambda q: (lambda x: 1 - 1 / x + q / x ** 2)
    small = 1e-6
    kinds = {"charge": (lambda x: lg(f(.2)(x)) / 2, lambda x: -lg(f(.2)(x)) / 2, lg),
             "tide of a hole": (lambda x: lg(f(-.2)(x)) / 2, lambda x: -lg(f(-.2)(x)) / 2, lg),
             "tube": (lambda x: 0.0, lambda x: -lg(1 - 1 / x) / 2, lg),
             "empty hole": (lambda x: lg(f(0)(x)) / 2, lambda x: -lg(f(0)(x)) / 2, lg)}
    got = {}
    for k, v in kinds.items():
        w, pr, ps, R = shape(*v, r)
        big = max(abs(w), abs(pr), abs(ps))
        t = np.array([-w, pr, ps, ps])
        even = big > small and np.ptp(t * t) < 1e-5 * big ** 2
        got[k] = (int(abs(R) < small), int(even), int(w > small), int(big > small))
    heat = np.array([-3.0, 1, 1, 1])
    got["heat"] = (int(heat.sum() == 0), int(np.ptp(heat ** 2) == 0), 1, 1)
    want = {"charge": (1, 1, 1, 1), "tide of a hole": (1, 1, 0, 1), "tube": (1, 0, 0, 1), "empty hole": (1, 0, 0, 0),
            "heat": (1, 0, 1, 1)}
    if m:
        want["tide of a hole"] = (1, 1, 1, 1)
    return got == want, "no trace / square even / weight above nought / anything there: " + "; ".join(
        "%s %d%d%d%d" % ((k,) + v) for k, v in got.items())


def n4(m=0):
    """what the empty bulk shows round a still stone M on our plane, first order: Psi's part beyond M/r"""
    mp.mp.dps = 20
    x0 = lambda x: mp.besselk(0, 1j * x) / (1j * x * mp.besselk(1, 1j * x))
    out = []
    for r in (30.0, 100.0):
        val = mp.quad(lambda q: q ** 3 * mp.im(x0(q)) * mp.exp(-q * r), [0, 1 / r, 5 / r, 20 / r, 60 / r])
        out.append(float(val / (6 * mp.pi ** 2 * r)) * 2 * math.pi * r ** 5)
    s = -1 if m == 0 else 1
    ok = near(out[1], s, 0.03) and near(out[0], s, 0.1)
    return ok, "round every stone of ours it shows weight BELOW nought, -M l^2/(2 pi r^5): x %.3f at 30 l, %.3f at "\
        "100 l" % (-out[0], -out[1])


def riemann(met, x, h=6e-3):                                    # R_abcd at x, by second slopes of the shape
    d = len(x)
    e = np.eye(d) * h
    g0 = met(x)
    d1 = np.array([(8 * (met(x + e[i]) - met(x - e[i])) - met(x + 2 * e[i]) + met(x - 2 * e[i])) / (12 * h)
                   for i in range(d)])
    d2 = np.zeros((d, d, d, d))
    c = {-2: 1 / 12, -1: -2 / 3, 1: 2 / 3, 2: -1 / 12}
    for i in range(d):
        d2[i, i] = (16 * (met(x + e[i]) + met(x - e[i])) - 30 * g0
                    - met(x + 2 * e[i]) - met(x - 2 * e[i])) / (12 * h * h)
        for j in range(i):
            d2[i, j] = d2[j, i] = sum(p * q * met(x + s * e[i] + t * e[j]) / h ** 2
                                      for s, p in c.items() for t, q in c.items())
    low = (np.einsum("kij->ijk", d1) + np.einsum("jik->ijk", d1) - d1) / 2        # low[a, b, c], a the first mark
    gi = np.linalg.inv(g0)
    lin = (np.einsum("bcad->abcd", d2) + np.einsum("adbc->abcd", d2) - np.einsum("acbd->abcd", d2)
           - np.einsum("bdac->abcd", d2)) / 2
    q = np.einsum("ebc,ef,fad->abcd", low, gi, low) - np.einsum("ebd,ef,fac->abcd", low, gi, low)
    return lin + q, gi


def n5(m=0):
    """empty holes in 5, 6, 8 dimensions, cut by a plane of mirror symmetry through their middle; no push, so K = 0"""
    out = []
    for D in (5, 6, 8):
        n = D - 3

        def met(X, D=D, n=n):                                   # the hole in even marks
            s = 0.3 / np.sum(X[1:] ** 2) ** (n / 2)
            return np.diag([-((1 - s) / (1 + s)) ** 2] + [(1 + s) ** (4 / n)] * (D - 1))
        x = np.zeros(D); x[1:4] = 0.9, -0.5, 1.1
        Rm, gi = riemann(met, x)
        ric = np.einsum("ac,abcd->bd", gi, Rm)
        R4, g4 = riemann(lambda y: met(np.concatenate([y, np.zeros(D - 4)]))[:4, :4], x[:4])
        tr = np.einsum("ac,bd,abcd", g4, g4, R4)
        hid = sum(Rm[i, j, i, j] * gi[i, i] * gi[j, j] for i in range(4, D) for j in range(4, D) if i != j)
        s = 0.3 / np.sum(x ** 2) ** (n / 2)
        rr = math.sqrt(np.sum(x ** 2)) * (1 + s) ** (2 / n)
        out.append((D, np.max(abs(ric)), tr, hid, (n - 1) * (n - 2) * 1.2 / rr ** (n + 2)))
    if m:
        out = [(D, e, t, 0.0, w) for D, e, t, _, w in out]
    ok = all(e < 1e-5 and abs(t - h) < 1e-5 and abs(t - w) < 1e-5 for D, e, t, h, w in out) and abs(out[2][2]) > 0.01
    return ok, "trace seen on the cut = the bulk's tides among the hidden directions: %s; with one hidden direction "\
        "there is no such pair" % ", ".join("%dD %.4f (tides %.4f)" % (o[0], o[2], o[3]) for o in out)


def n6(m=0):
    """a stone loose in the empty bulk, at rest at depth z0 at t = 0, as our plane shows it (z0 well over l)"""
    z0 = 1.0

    def table(t, r):
        ta, ch = math.atan(t + r) + math.atan(t - r), math.atan(t + r) - math.atan(t - r)      # tan((ta+-ch)/2) = t+-r
        W = math.cos(ta) + math.cos(ch)
        p, q = 1 / (1 + (t + r) ** 2), 1 / (1 + (t - r) ** 2)
        tt, ct, tr, cr = p + q, p - q, p - q, p + q                       # slopes of ta, ch along t and r
        eps = 1 if m == 0 else 0.0
        side = eps / 3
        T00 = W * W * (tt * tt + ct * ct * side)
        T01 = W * W * (tt * tr + ct * cr * side)
        T11 = W * W * (tr * tr + cr * cr * side)
        Tss = W * W * (math.sin(ch) / max(r, 1e-12)) ** 2 * side
        return T00, T01, T11, Tss
    tot, mid, trace, kept = [], [], 0.0, 0.0
    for t in (0.0, 1.0, 5.0, 20.0):
        w = lambda r: 4 * math.pi * r * r * table(t, r)[0]
        cut = [0, max(t - 5, 0) + 1e-9, t, t + 5, 400]
        E = sum(quad(w, a, b, limit=400)[0] for a, b in zip(cut, cut[1:]))
        tot.append(E)
        mid.append(sum(quad(lambda r: r * w(r), a, b, limit=400)[0] for a, b in zip(cut, cut[1:])) / E)
        for r in (0.4, 2.0, 7.0):
            a, b, c, d = table(t, r)
            trace = max(trace, abs(-a + c + 2 * d) / a)
            flow = diff(lambda s: table(s, r)[0], t) - diff(lambda s: s * s * table(t, s)[1], r) / r ** 2
            kept = max(kept, abs(flow) / a)
    pace = (mid[3] - mid[2]) / 15
    ok = trace < 1e-9 and kept < 1e-6 and max(abs(x / tot[0] - 1) for x in tot) < 1e-3 and 0.97 < pace < 1.0
    return ok, "a loose stone in the bulk shows as a ball of weight without trace (%.0e), its whole kept (%.0e), that "\
        "opens at %.3f of light's pace: it can't gather" % (trace, kept, pace)


def n7(m=0):
    """a still stone at depth y, m each side: it wants to fall with 1/l; who holds it decides the trace"""
    k5, l, ms, y = 0.7, 1.3, 2.1, 0.9
    a = math.exp(-y / l)
    # a rod from our plane: its pull p(y') obeys p' = p/l down to the stone (weight of a pull falls with the clock)
    foot = solve_ivp(lambda s, p: [p[0] / l], (y, 0), [ms / l], rtol=1e-11, atol=1e-13).y[0, -1]
    tr = 2 * k5 * foot                                          # trace = -2 k5 T_nn, a pull is T_nn below nought
    dust = (k5 / l) * 2 * ms * a                                # what dust of the same far weight has: k4 rho
    if m:
        dust /= 2
    # held from elsewhere: no trace anywhere on our plane, so 2 Psi = Phi, and light's bending is Phi + Psi
    bend = (1 + 0.5) / (1 + 1)
    return near(tr, dust, 1e-8) and bend == 0.75, "held by a rod that stands on our plane it shows a stone's whole "\
        "trace at the foot (%.6f of dust's); held from elsewhere none, and it bends light %.2f as much as a stone that "\
        "pulls as hard" % (tr / dust, bend)


def n8(m=0):
    """waves across the plane, (Om^-3 H')' = k^2 Om^-3 H, Om = z, plane at z = 1"""
    ks = (0.01, 0.3, 2.0, 9.0)
    slope = [diff(lambda z: z * z * kv(2, k * z), 1.0) / kv(2, k) for k in ks]        # the one that is calm below
    held = all(near(s, -k * kv(1, k) / kv(2, k), 1e-5) and s < 0 for s, k in zip(slope, ks))
    # with rest mass M (waves that change shape) both are calm, so the bare rule can be met:
    M = 1.7
    calm = lambda z: z * z * (yv(1, M) * jv(2, M * z) - jv(1, M) * yv(2, M * z))
    bare = abs(diff(calm, 1.0)) < 1e-6 and max(abs(calm(z)) / z ** 1.5 for z in (30, 100, 300)) < 3
    # something without rest mass that runs beside our plane, z0 down (z0 well over l): what our bare plane shows
    z0, prof = 3.0, []
    for x in (0.0, 1.0, 3.0, 6.0):
        F = lambda q: q * j0(q * x) * ((q * z0) ** 2 * kv(2, q * z0) / 2 if q > 1e-9 else 1.0)
        prof.append(quad(F, 0, 40 / z0, limit=400)[0])
    want = [(1 + (x / z0) ** 2) ** (-3 if m == 0 else -2) for x in (0.0, 1.0, 3.0, 6.0)]
    ok = held and bare and all(near(p / prof[0], w, 1e-4) for p, w in zip(prof, want))
    return ok, "what keeps its shape along us (a beam, a pulse, a still thing) has no calm empty bulk at any width; "\
        "what spreads has. But a runner without rest mass z0 down in the bulk shows here as a beam, (1 + x^2/z0^2)^-3"\
        ", weight above nought (%.3f, %.3f at 1, 2 z0)" % (prof[2] / prof[0], prof[3] / prof[0])


def n9(m=0):
    lp2, G, C = 2.6123e-70, 6.6743e-11, 299792458.0
    out = []
    for l in ELL:
        b = 1e-3
        bend = 8 * math.pi * G / C ** 4 * (1 / b ** 2 / C)
        grain = (lp2 * l) ** (1 / 3)
        need = math.log(1 / (bend * grain ** 2))
        w = math.sqrt(need) if m == 0 else need
        for _ in range(30):                                     # the tide a faller there meets grows as Om^4 beside
            w2 = math.sqrt(need - 4 * math.log(1 + w * b / l))
        out.append((w, w2, math.log(1 + w * b / l), need))
    ok = 14 < out[1][0] < out[0][0] < 16 and near(out[0][2], 16.9, 0.02) and near(out[1][2], 7.25, 0.02)
    return ok, "a watt, a millimetre wide, soft-edged: wild %.1f; %.1f widths down (%.1f; %.1f for a faller), by the "\
        "ruler only %.1f; %.1f l; a beam with no wave finer than its width: %.0f; %.0f" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3])


def n10(m=0):
    G, C, heat, kind, allof = 6.6743e-11, 299792458.0, 4.17e-14, 0.2271, 7.7e-10
    most, least = 0.17 * kind * heat, 0.027 * kind * heat
    deep = [-0.25 * math.log(8 * math.pi * G / C ** 4 * most * l * l / 3) for l in ELL]
    share = most / allof if m == 0 else heat / allof
    ok = near(most, 1.61e-15, 0.02) and near(share, 2.1e-6, 0.03) and 38 < deep[1] < deep[0] < 45
    return ok, "dark heat allowed: at most %.1e J/m^3, %.1f in 100 of the sky's light heat, %.1e of all there is; at "\
        "least expected %.1e; the hole's face %.0f; %.0f l down" % (
            most, 100 * most / heat, share, least, deep[0], deep[1])


def n11(m=0):
    """tables alike at every speed: only a number times the shape; without trace: nought"""
    eta = np.diag([-1.0, 1, 1, 1])
    gens = []
    for a, b in itertools.combinations(range(4), 2):
        if m and a == 0:
            continue                                            # turns only, no speeds
        g = np.zeros((4, 4)); g[a, b], g[b, a] = 1, -1
        gens.append(eta @ g)
    basis = []
    for i in range(4):
        for j in range(i, 4):
            s = np.zeros((4, 4)); s[i, j] = s[j, i] = 1
            basis.append(s)
    rows = np.array([np.concatenate([(g.T @ s + s @ g).ravel() for g in gens] + [[np.trace(eta @ s)]]) for s in basis])
    left = 10 - np.linalg.matrix_rank(rows, tol=1e-9)
    return left == 0, "what is alike at every speed (822) and has no trace is nought: ways left %d. The bulk's rest "\
        "shows nothing on our bare plane this way; only what is stirred does" % left


# ---- nought at every place --------------------------------------------------------------------------------------
def jets(d, rng):                                               # value, slopes, second slopes at one place
    s = lambda *k: rng.normal(size=k)
    two = lambda n: (lambda a: (a + a.transpose(0, 2, 1)) / 2)(s(n, d, d))
    return s(d), s(d, d), two(d), s(d), s(d, d), two(d), 1.7, s(d), two(1)[0]


def rate(d, rng, pace=1.0, mass=0.0, loose=True, cost=False):
    """how fast light's own part of the total changes at one place, and the slope of N^2 x momentum over N"""
    A, dA, ddA, E, dE, ddE, N, dN, ddN = jets(d, rng)           # dA[i, j] = slope along j of A_i
    if not loose:                                               # lines with no ends: E_i = slope along j of (E_ij)
        V = rng.normal(size=(d, d, d, d)); V = V - V.transpose(1, 0, 2, 3); V = V + V.transpose(0, 1, 3, 2)
        U = rng.normal(size=(d, d, d)); U = U - U.transpose(1, 0, 2)
        W = rng.normal(size=(d,) * 5); W = W - W.transpose(1, 0, 2, 3, 4)
        W = sum(W.transpose((0, 1) + p) for p in itertools.permutations((2, 3, 4)))
        E, dE, ddE = np.einsum("ijj->i", U), np.einsum("ijjk->ik", V), np.einsum("ijjkl->ikl", W)
    F = dA.T - dA                                               # F[j, i] = slope_j A_i - slope_i A_j
    dF = np.einsum("ijk->jik", ddA) - ddA                       # dF[j, i, k]
    div, ddiv = np.trace(dE), np.einsum("iik->k", ddE)
    c2 = pace ** 2
    Ed = c2 * (np.einsum("j,ji->i", dN, F) + N * np.einsum("jij->i", dF)) - N * mass ** 2 * A
    dAd = np.outer(E, dN) + N * dE                              # slope of N E
    out = E @ Ed + c2 * np.sum(F * dAd.T)
    if mass:
        Ad = N * E
        if cost:                                                # loose ends may cost energy: + (div E)^2/(2 mass^2)
            Ad = Ad - (dN * div + N * ddiv) / mass ** 2
            out += -div * (dN @ A + N * np.trace(dA))           # div E x its own change
        out += mass ** 2 * A @ Ad
    P = F @ E - A * div
    dP = np.einsum("jij,i->", dF, E) + np.sum(F * dE.T) - np.trace(dA) * div - A @ ddiv
    return out, 2 * dN @ P + N * dP


def n12(m=0):
    rng, worst, off, ends = RNG(4), 0, 9, 9
    for d in (3, 4, 7):
        a, b = rate(d, rng, loose=False)
        worst = max(worst, abs(a - b) / abs(b))
        a, b = rate(d, rng, pace=1.1 if m == 0 else 1.0, loose=False)
        off = min(off, abs(a - b) / abs(b))
        a, b = rate(d, rng, loose=True)
        ends = min(ends, abs(a - b) / abs(b))
    return worst < 1e-10 and off > 0.1 and ends > 1e-3, "kept nought at every place <=> energy's flow = (gravity's "\
        "pace)^2 x momentum: at that pace %.0e, at 1.1 of it %.2f off, with loose ends %.2f off (3, 4, 7 ways)" % (
            worst, off, ends)


def n13(m=0):
    rng, worst, plain = RNG(6), 0, 9
    for d in (3, 4, 7):
        a, b = rate(d, rng, mass=0.8, cost=(m == 0))
        worst = max(worst, abs(a - b) / abs(b))
        a, b = rate(d, rng, mass=0.8, cost=False)
        plain = min(plain, abs(a - b) / abs(b))
    ok = worst < 1e-10 and plain > 1e-3
    return ok, "light WITH rest mass and loose ends passes the rule as soon as a loose end "\
        "may cost energy of its own: misfit %.0e (without that %.2f): so the rule doesn't forbid rest mass" % (
            worst, plain)


def n14(m=0):
    H = (lambda v: math.sqrt(1 + v @ v + np.sum(np.cross(v[:3], v[3:]) ** 2))) if m == 0 else (lambda v: v @ v / 2)
    grad = lambda v: np.array([diff(lambda s: H(v + s * np.eye(6)[i]), 0.0) for i in range(6)])
    rng = RNG(8)
    v = rng.normal(size=6)
    g = grad(v)
    rule = np.max(abs(np.cross(g[:3], g[3:]) - np.cross(v[:3], v[3:])))
    b0 = np.array([0, 0, 0, 0.9, 0, 0])                         # still lines, a wave straight across them
    hess = np.array([diff(lambda s: grad(b0 + s * e), 0.0) for e in np.eye(6)])
    J = np.zeros((6, 6)); J[0, 4], J[1, 3], J[3, 1], J[4, 0] = -1, 1, 1, -1               # along the third direction
    sp = np.sort(abs(np.linalg.eigvals(J @ hess).real))[-4:]
    ok = rule < 1e-7 and np.allclose(sp, 1 / math.sqrt(1 + 0.81), atol=1e-5)
    return ok, "a law that bends keeps the rule (%.0e), yet across lines of 0.9 its waves run at %.4f of gravity's "\
        "pace" % (rule, sp[0])


def n15(m=0):
    """a clock of K ticks and anything at all: Sum_t |t> U^t |psi> doesn't change when both move on together"""
    rng, K, worst = RNG(10), 9, 0
    for n in (2, 5):
        X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        Q = np.linalg.qr(X)[0]
        U = Q @ np.diag(np.exp(2j * np.pi * rng.integers(0, K, n) / K)) @ Q.conj().T          # any law, K ticks round
        psi = rng.normal(size=n) + 0j
        whole = np.array([np.linalg.matrix_power(U, t) @ psi for t in range(K)])
        step = np.roll(whole, 1, axis=0) @ (U.T if m == 0 else np.eye(n))
        worst = max(worst, np.max(abs(step - whole)))
    return worst < 1e-10, "one total at rest: any law whatever, light's or a stone's, sits in it (%.0e)" % worst


# ---- forms 1 and 2 ----------------------------------------------------------------------------------------------
def n16(m=0):
    n = 6
    K = np.diag([2.4] * n) - np.diag([1.0] * (n - 1), 1) - np.diag([1.0] * (n - 1), -1)
    w2, u = np.linalg.eigh(K)
    w = np.sqrt(w2)
    path = lambda t: 2.5 + 1.8 * math.sin(0.9 * t) + 0.5 * math.sin(2.3 * t)                      # a restless charge
    f = lambda t: math.exp(-(t / 4) ** 2) * np.exp(-(np.arange(n) - path(t)) ** 2)
    s = solve_ivp(lambda t, y: np.concatenate([y[n:], f(t) - K @ y[:n]]), (-22, 22), np.zeros(2 * n), rtol=1e-10,
                  atol=1e-12, method="DOP853").y[:, -1]
    x, v = u.T @ s[:n], u.T @ s[n:]
    given = np.sum((v ** 2 + w2 * x ** 2) / (2 * w))            # quanta given off: energy over beat
    ts = np.linspace(-22, 22, 2201)
    src = np.array([f(t) for t in ts])
    dt = ts[1] - ts[0]
    beat = w if m == 0 else w2
    unrest = lambda t: np.einsum("ik,k,jk->ij", u, np.exp(-1j * beat * t) / (2 * w), u)     # rest state, place by place
    lag = np.array([unrest(t) for t in np.arange(-2200, 2201) * dt])
    ft = np.fft.fft
    L = 8192
    a, b = ft(src, L, axis=0), ft(lag, L, axis=0)
    con = np.fft.ifft(np.einsum("tj,tij->ti", a, b), axis=0)[2200:2200 + 2201]
    read = np.sum(src * con).real * dt * dt
    return near(given, read, 1e-6), "a charge that runs to and fro at will: quanta given off %.8f, the rest state's "\
        "unrest read along its path %.8f" % (given, read)


def n17(m=0):
    rng = RNG(12)
    c3 = lambda: rng.normal(size=3) + 1j * rng.normal(size=3)                                 # E + iB
    dy = lambda F: np.outer(F, F.conj())                        # weight = trace, flow = its odd part, pushes = its even
    F, H, H2 = c3(), c3(), c3()
    w, v = np.linalg.eigh(dy(F))
    X = v[:, 2] * math.sqrt(w[2])
    ph = np.vdot(X, F) / abs(np.vdot(X, F))
    back = np.max(abs(ph * X - F))
    lone = dy(np.array([1, 1j, 0]))
    same = np.max(abs(dy(np.exp(0.7j) * np.array([1, 1j, 0])) - lone))

    def rank(known):
        rows = []
        for i in range(6):
            e = np.zeros(6); e[i] = 1
            f = e[:3] + 1j * e[3:]
            rows.append(np.concatenate([(lambda c: np.concatenate([c.real.ravel(), c.imag.ravel()]))(
                np.outer(f, k.conj()) + np.outer(k, f.conj())) for k in known]))
        return np.linalg.matrix_rank(np.array(rows), tol=1e-9)
    al = np.exp(0.9j)
    allof = np.max(abs(dy(al * F + al * H + al * H2) - dy(F + H + H2)))
    alone = np.max(abs(dy(al * F + H + H2) - dy(F + H + H2)))
    if m:
        allof = alone
    eta8 = np.diag([-1.0] + [1.0] * 7)                          # eight: four planes of lines, signs only
    st = lambda f: f @ eta8 @ f.T - eta8 * np.sum(f * (eta8 @ f @ eta8)) / 4
    pl = [(0, 1, .7), (2, 3, 1.1), (4, 5, .4), (6, 7, 1.6)]
    tab = []
    for sg in itertools.product((1, -1), repeat=4):
        f = np.zeros((8, 8))
        for s, (i, j, q) in zip(sg, pl):
            f[i, j], f[j, i] = s * q, -s * q
        tab.append(st(f))
    signs = max(np.max(abs(t - tab[0])) for t in tab)
    ok = back < 1e-12 and same < 1e-12 and rank([H]) == 5 and rank([H, H2]) == 6 and allof < 1e-12 and alone > 0.1 \
        and signs < 1e-12
    return ok, "back but for one turn (%.0e); beside one known light %d of 6 parts, beside two %d; a turn common to "\
        "ALL stays unseen (%.0e); in eight all 16 signs weigh alike" % (back, rank([H]), rank([H, H2]), allof)


def n18(m=0):
    mp.mp.dps = 50
    n = 6
    K = mp.matrix(n, n)
    for i in range(n):
        K[i, i] = mp.mpf("2.4") + mp.mpf(i) / 10
        if i:
            K[i, i - 1] = K[i - 1, i] = -1
    E, Q = mp.eigsy(K)
    w = [mp.sqrt(e) for e in E]
    W = lambda j: sum(Q[0, k] ** 2 / (2 * w[k]) * mp.expj(-w[k] * j / 2) for k in range(n))       # one place only
    A, B = mp.matrix(n, n), mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            A[i, j], B[i, j] = W(i + j), W(i + j + 1 if m == 0 else i + j)
    ev = mp.eig(mp.inverse(A) * B, left=False, right=False)
    got = sorted(float(-mp.arg(z) * 2) for z in ev)
    err = max(abs(a - float(b)) for a, b in zip(got, sorted(w)))
    return err < 1e-9, "the unrest at ONE place, read for a while, holds all %d beats of the whole (%.0e)" % (n, err)


CHECKS = [n1, n2, n3, n4, n5, n6, n7, n8, n9, n10, n11, n12, n13, n14, n15, n16, n17, n18]


def main():
    wrong = "--mutants" in sys.argv
    good = 0
    for f in CHECKS:
        ok, txt = f(1 if wrong else 0)
        good += (not ok) if wrong else bool(ok)
        print("%-4s%s" % (f.__name__.upper(), ("NOT CAUGHT" if ok else "caught") if wrong else (
            ("ok   " if ok else "FAIL ") + txt)))
    print("%d of %d %s" % (good, len(CHECKS), "caught" if wrong else "hold"))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
