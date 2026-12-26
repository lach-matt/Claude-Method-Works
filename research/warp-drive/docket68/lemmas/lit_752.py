#!/usr/bin/env python3
"""lit_752.py (item 752, literature): checks of the formulas quoted in LITERATURE-752.md, and of the steps marked
"by us" there.

COMPUTED here: every number a check prints.  READ: the formulas under test (the source stands in each check's text) and
three figures of the record: r/l5 = 1.5e9 (l5 the bulk's smallest length, l5^3 = G5), the pull a cold mouth may have in
the shortest write, k = 2.6e-25, and the lengths of a write, 3.7e25 to 9.3e28 clocks (a clock is r/c).
ASSUMED: an empty round hole at rest in five flat dimensions; free light, whose quanta don't act on one another, in the
two-place sums (S5, S7); a bell-shaped spread of the mouth's weight (S2).  All orders of magnitude, no more.
"By us" marks a step that is in no source.  Units hbar = c = k_B = 1 and r = 1 unless a check says SI.

Use:  python3 lit_752.py            run and print
      python3 lit_752.py --selftest run all checks, then every mutant (each must fail its own check)
Needs numpy and scipy.  No file is read or written.
"""
import sys
import time
import numpy as np
from itertools import permutations
from math import pi, sqrt, exp, log, log10, gamma, factorial
from scipy.integrate import quad
from scipy.special import zeta

MUT = None                                       # name of the mutant that is switched on
G, C, HBAR = 6.67430e-11, 2.99792458e8, 1.054571817e-34
EPS0, QE = 8.8541878128e-12, 1.602176634e-19
MSUN, MEARTH, AU, REARTH = 1.98892e30, 5.9722e24, 1.495978707e11, 6.371e6
YEAR, UMA = 3.15576e7, 1.66053906660e-27
R_L5, K_COLD, WRITE = 1.5e9, 2.6e-25, (3.7e25, 9.3e28)       # the record's figures (READ)
S_FACE = 2 * pi ** 2 * R_L5 ** 3 / 4             # S = A/(4 G5) of the mouth
E_R = 3 * S_FACE / (4 * pi)                      # E r = (3/2) T S r with T = 1/(2 pi r): E in units of hbar c/r


def mut(name):
    return MUT == name


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------ A. the law
def g1():
    """Shapiro shift with a Gauss-Bonnet term, 1407.5597 eq. 2.19, against its own eq. 2.18 by finite differences."""
    ok, worst = True, 0.0
    rng = np.random.default_rng(1)
    for D in (5, 6, 7, 8):
        m = D - 2
        for _ in range(3):
            b = rng.normal(size=m)
            b *= 3.0 / np.linalg.norm(b)
            lam = rng.uniform(-1, 1)
            e = rng.normal(size=(m, m))
            e = e + e.T
            e -= np.eye(m) * np.trace(e) / m
            h = lambda x: np.linalg.norm(x) ** (4 - D)
            s, H = 1e-3, np.zeros((m, m))
            for i in range(m):
                for j in range(m):
                    a, c = np.eye(m)[i] * s, np.eye(m)[j] * s
                    H[i, j] = (h(b + a + c) - h(b + a - c) - h(b - a + c) + h(b - a - c)) / (4 * s * s)
            ee = np.sum(e * e)
            num = 1 + 4 * lam * np.einsum("ik,jk,ij", e, e, H) / ee / h(b)
            n = b / 3.0
            en = np.sum((e @ n) ** 2)
            c0 = (D - 4) * (D - 2) if not mut("g1") else (D - 4) * (D - 1)
            pr = 1 + 4 * lam * c0 / 9.0 * (en / ee - 1 / (D - 2))
            worst = max(worst, abs(num - pr))
            ok &= abs(num - pr) < 1e-5
    # five dimensions, polarisation square to b: 1 - 4 lam/b^2, so early arrival for b < 2 sqrt(lam) (by us)
    return ok, "eq. 2.19 follows from 2.18 (worst %.1e); in 5D early arrival starts at b = 2 sqrt(lam)" % worst


def g2():
    """2409.16935 eq. 3.7 is the same as 1407.5597 eq. 2.19 (n = (D - 4)/2, x_b^2 |beta| = b^2)."""
    ok = True
    for D in (5, 6, 8, 11):
        for eta in (0.0, 0.2, 0.5):
            n, g_b2 = (D - 4) / 2, 0.37
            a = 1 + 8 * n * g_b2 * (2 * (n + (1 if not mut("g2") else 2)) * eta - 1)
            b = 1 + 4 * g_b2 * (D - 4) * (D - 2) * (eta - 1 / (D - 2))
            ok &= near(a, b, 1e-12)
    return ok, "the ghost paper's eq. 3.7 is eq. 2.19 again"


def g3():
    """2205.01495 eqs. 29, 30: |a-c|/c <= 23/Delta^2 and (a-c)/a = 2 alpha2/R^2, Delta = M R; alpha2/4 multiplies C^2."""
    a2 = 23 / 2.0
    lam = a2 / (4 if not mut("g3") else 2)
    return near(lam, 2.875, 1e-9), \
        "5D: |alpha2| <= %.1f/M^2, so the Gauss-Bonnet length^2 <= %.1f/M^2 (by us)" % (a2, lam)


def g4():
    """5D Gauss-Bonnet hole (action R + alpha GB): f, its slope at the face, and that it is never cold (by us)."""
    ok = True
    for al in (0.01, 0.3, 2.0):
        at, rh = 2 * al, 1.0
        mu = rh ** 2 + at
        f = lambda r: 1 + r * r / (2 * at) * (1 - sqrt(1 + 4 * at * mu / r ** 4))
        for r in (1.2, 2.0, 5.0):
            psi = (1 - f(r)) / r ** 2
            ok &= near(psi + at * psi ** 2, mu / r ** 4, 1e-9)
        d = (f(1 + 1e-5) - f(1 - 1e-5)) / 2e-5
        ok &= near(d, 2 * rh / (rh ** 2 + (4 if not mut("g4") else 2) * al), 1e-6)
    shift = 4 / R_L5 ** 2
    ok &= near(shift, 1.8e-18, 0.02)
    return ok, "slope 2r/(r^2 + 4 alpha), never nought; alpha = l5^2 moves an empty hole's pull by %.1e" % shift


def g5():
    """hep-th/0212160 eq. 1.2: a term with n slopes and m curvatures at L loops has n + 2m = (D-2)L + 2.  And
    2612.37743 footnote 4: n loops meet the R^4 number when n(d-2) = 6."""
    two = 2 if not mut("g5") else 4
    tab = {(D, L): (D - 2) * L + two for D in (4, 5, 6, 8) for L in (1, 2)}
    ok = tab[(8, 1)] == 8 and tab[(5, 2)] == 8 and tab[(5, 1)] % 2 == 1 and tab[(4, 1)] == 4 and tab[(6, 1)] == 6
    for D in (5, 6, 7, 8, 9):
        for L in (1, 2, 3):
            ok &= ((D - 2) * L + two == 8) == (L * (D - 2) == 6)
    return ok, "R^4 first at one loop in 8D and at two in 5D; one loop in 5D gives an odd count, so no such term"


def g6():
    """2612.37743 eq. B16 and footnote 4: f8 = -(pi/192)[1 + 3 log(-s) + 3 log s], so Im f8 = pi^2/64, and with
    s ~ mu^2 the number runs as -(pi/16) log mu."""
    f8 = lambda s: -(pi / 192) * (1 + 3 * (np.log(s) - 1j * pi) + 3 * np.log(s))
    run = (f8(exp(2.0)) - f8(1.0)).real              # s grows by e^2 when mu grows by e
    want = -pi / 16 if not mut("g6") else -pi / 32
    return near(f8(2.0).imag, pi ** 2 / 64, 1e-12) and near(run, want, 1e-12), \
        "Im f8 = pi^2/64 and the running -(pi/16) log(mu) agree: a number that is nought at one scale isn't at the next"


def gam(l, D, x):
    """2303.07358 eq. 17, x = d0 kappa^2/r^2"""
    return l / (D - 3) - 1 - x * 8 * (D - 4) * l * (l + D - 3) / ((D - 2) * (D - 3) ** 2 * (2 * l - D + 3))


def g7():
    c = 8 / 3 if not mut("g7") else 4 / 3
    ok = gam(2, 5, 0) == 0 and near(gam(2, 5, 0.01), -c * 0.01, 1e-12) and gam(2, 4, 0.3) == gam(2, 4, 0)
    ok &= all(gam(l, D, 0.01) < gam(l, D, 0) for D in (5, 6, 8) for l in (D - 1, D, D + 1))
    return ok, "5D, l = 2: gamma = 0 - (8/3) d0 kappa^2/r^2, below nought for d0 > 0; no change in 4D"


def g8():
    """Sizes near our mouth, each term's number taken as 1 in units of l5; and the pull k = 2.8 sqrt(share) they would
    give a cold mouth whose hold stays as it was (the rule is the record's, item 748, S2) (by us)."""
    a, b, c = R_L5 ** -2, R_L5 ** -3, R_L5 ** -6
    ok = near(a, 4.4e-19, 0.02) and near(b, 3.0e-28, 0.02) and near(b * S_FACE, pi ** 2 / 2, 1e-9)
    if mut("g8"):
        ok = near(b, a, 0.1)
    ks = [2.8 * sqrt(x) for x in (a, b, c)]
    ok &= ks[0] > ks[1] > K_COLD > ks[2]
    return ok, "R^2 term %.1e, one loop %.1e (= 4.9/S), R^4 term %.0e; at a cold mouth pulls of %.0e, %.0e, %.0e" % (
        (a, b, c) + tuple(ks))


def g9():
    """How many of Lovelock's terms count in D: k = 1 .. floor((D-1)/2)."""
    n = {D: sum(1 for k in range(1, 9) if (2 * k < D if not mut("g9") else 2 * k <= D)) for D in range(4, 9)}
    return n == {4: 1, 5: 2, 6: 2, 7: 3, 8: 3}, "terms beside the constant: 4D 1, 5D 2, 6D 2, 7D 3, 8D 3"


# ------------------------------------------------------------ B. two places at once
def s1():
    """hep-th/9308044 eqs. 3 to 5: a charge that went through a mouth of sharp charge leaves an orthogonal state."""
    n = 24
    ph = np.exp(2j * pi * np.arange(n) / n)
    sharp = [abs(np.sum(ph ** q) / n) for q in (0, 1, 3)]
    ok = near(sharp[0], 1, 1e-12) and max(sharp[1:]) < 1e-12
    flux = abs(ph[5] ** 3)                           # a mouth of sharp flux and unsharp charge: only a phase
    if mut("s1"):
        flux = sharp[1]
    return ok and near(flux, 1, 1e-12), \
        "sharp charge: paths through and past don't interfere (0); sharp flux: they do (1)"


def s2():
    """The same for weight (by us): a mouth whose weight has a bell-shaped spread d; through or not shifts it by e."""
    vis = lambda e, d: exp(-e * e / (8 * d * d))
    e, d = 0.7, 0.4
    psi = lambda x: (2 * pi * d * d) ** -0.25 * exp(-x * x / (4 * d * d))
    num = quad(lambda x: psi(x) * psi(x - e), -9, 9)[0]
    ok = near(num, vis(e, d) if not mut("s2") else exp(-e * e / (2 * d * d)), 1e-8)
    heat = sqrt(3 * S_FACE) / (2 * pi)               # spread of a hole in balance with its own heat: dE^2 = 2 E T
    ok &= near(heat ** 2, 2 * E_R / (2 * pi), 1e-9)
    return ok, ("E is %.1e quanta of the mouth's size.  Heat spread %.1e quanta: one quantum loses %.0e of its fringe, "
                "the whole README keeps 10^-%.0e.  A mouth sharp to one quantum in ten: 10^-%.0f for one quantum"
                % (E_R, heat, 1 / (8 * heat ** 2), (E_R / heat) ** 2 / 8 / log(10), 100 / 8 / log(10)))


def s3():
    """Penrose's time hbar/E_G for the README in two places a mouth apart, E_G ~ G5 E^2/r^2 (by us, order)."""
    g5 = R_L5 ** -3
    m = 3 * pi / (8 * g5)                            # 5D: r^2 = 8 G5 M/(3 pi)
    ok = near(m, E_R, 1e-9)                          # and the first law gives the same weight
    whole, one = 1 / (g5 * m * m), 1 / g5
    if mut("s3"):
        one = 1 / m
    ok &= whole < 1e-26 and WRITE[0] < one < WRITE[1]
    return ok, "whole README %.0e clocks; one quantum %.0e, inside the span of a write (%.1e to %.1e)" % ((whole, one)
                                                                                                      + WRITE)


def s4():
    """2205.06279 eqs. 15, 16, 19, 20, SI.  Its text also has "5 minutes" for the electron at b = 6GM/c^2: eq. 15 as
    printed doesn't give that (by us)."""
    b6 = 6 if not mut("s4") else 5
    em = lambda b, M: EPS0 * HBAR * C ** 6 * b ** b6 / (G ** 3 * M ** 3 * QE ** 2 * 1.0 ** 2)
    gr = HBAR * C ** 10 * AU ** 10 / (G ** 6 * MSUN ** 5 * MEARTH ** 2 * REARTH ** 4)
    yr, days, us = em(AU, MSUN) / YEAR, em(6 * G * MSUN / C ** 2, MSUN) / 86400, gr * 1e6
    ok = 42 < log10(yr) < 44 and 30 < days < 120 and 1 < us < 100
    return ok, "electron 1 m apart, a black Sun at 1 AU: 10^%.1f years; the Earth %.0f us; at 6GM/c^2 %.0f days, not " \
        "the 5 minutes of the text" % (log10(yr), us, days)


def s5():
    """Free light at a hill (by us, exact): N quanta sent from one side.  Nothing beats T^N for all of them over."""
    rng = np.random.default_rng(3)
    ok, top = True, 0.0
    T = np.array([0.95, 0.80])                       # two colours, each with its own share over
    u = np.zeros((4, 4), complex)                    # basis: left 1, left 2, right 1, right 2
    for c in (0, 1):
        t, r = sqrt(T[c]), 1j * sqrt(1 - T[c])
        u[c, c], u[c + 2, c], u[c, c + 2], u[c + 2, c + 2] = r, t, t, r
    ok &= np.allclose(u.conj().T @ u, np.eye(4))
    for N in (2, 3, 4):
        for _ in range(4):
            psi = np.zeros((4,) * N, complex)
            sub = rng.normal(size=(2,) * N) + 1j * rng.normal(size=(2,) * N)
            sub = sum(np.transpose(sub, p) for p in permutations(range(N)))
            psi[(slice(0, 2),) * N] = sub
            psi /= np.linalg.norm(psi)
            for ax in range(N):
                psi = np.moveaxis(np.tensordot(u, psi, axes=(1, ax)), 0, ax)
            over = np.sum(np.abs(psi[(slice(2, 4),) * N]) ** 2)
            ok &= over <= T.max() ** (N if not mut("s5") else 2 * N) + 1e-12
            top = max(top, over / T.max() ** N)
    both = u.conj().T @ np.array([0, 0, 1, 0])       # what must come in for all of colour 1 to leave on the right
    ok &= near(abs(both[0]) ** 2, T[0], 1e-12) and near(abs(both[2]) ** 2, 1 - T[0], 1e-12)
    q = E_R * -log10(0.95)
    return ok, ("best %.3f of T^N; all %.0e quanta over at T = 0.95: 1 in 10^(%.0e).  Fed from both sides, shares T and "
                "1 - T in step: all out at one face" % (top, E_R, q))


def s6():
    """1708.09353 eqs. 3, 4 (d = 0.0576, 17.37) and hep-th/9511147 eq. 79 (F levels off at about 1.65)."""
    d = 16 * factorial(8) * zeta(9) / (9 * pi) * 27 ** 3 / (4 * pi) ** (9 if not mut("s6") else 8)
    F = lambda y: quad(lambda x: np.log1p((np.sin(x * y) / np.sinh(x)) ** 2), 1e-12, 30, limit=4000)[0]
    ok = near(d, 0.0576, 0.003) and near(1 / d, 17.37, 0.003) and near(F(40.0), pi ** 2 / 6, 0.02)
    return ok, "d = %.4f, 1/d = %.2f; F(40) = %.3f against pi^2/6 = 1.645 (the closed form is by us)" % (
        d, 1 / d, F(40.0))


def s7():
    """One shape for the mean against a shape for each branch, free light, share T over (by us)."""
    N, T = E_R, 0.95
    p = np.random.default_rng(5).binomial(10 ** 6, T, 200000) / 10 ** 6
    ok = near(p.std(), sqrt(T * (1 - T) / 10 ** 6), 0.02)
    sp = sqrt(T * (1 - T) / N)
    k = 2.8 * sqrt(sp)                               # the record's S2: a share 1e-28 of the weight gives k = 2.8e-14
    ok &= near(2.8 * sqrt(1e-28), 2.8e-14, 1e-9) and k > K_COLD * (1e10 if not mut("s7") else 1e30)
    return ok, "branches differ from the mean by %.0e of E; for a cold mouth that is a pull of %.0e (needs %.1e)" % (
        sp, k, K_COLD)


def s8():
    """Two like hills with a gap (2606.12528 [rec] has the perfect passage in a wormhole): share over at any phase."""
    T = 1e-3
    R = 1 - T
    f = lambda th: T * T / (1 + R * R - 2 * R * np.cos(th)) if not mut("s8") else T * T / (1 + R * R + 2 * R)
    th = np.linspace(-pi, pi, 400001)
    width = quad(f, -pi, pi, points=[0], limit=2000)[0] / (2 * pi)
    ok = near(f(0.0), 1, 1e-9) and near(width, T / (2 - T), 1e-6) and np.max(f(th)) <= 1 + 1e-9
    return ok, "one hill lets 1 in 1000 by, two let all by in step, and on the mean T/(2 - T) = %.1e" % width


def s9():
    """A clump that moves as one (by us, WKB): weight N m, hill N V, energy N e.  Under the hill it pays N times the
    exponent of one, like N free quanta; over it, all or none."""
    m, V, e, w = 1.0, 2.0, 1.2, 1.5
    s1_ = 2 * w * sqrt(2 * m * (V - e))
    ok = all(near(2 * w * sqrt(2 * (n * m) * n * (V - e)), n * s1_ if not mut("s9") else s1_, 1e-12)
             for n in (2, 6, 100))
    x = 170e3 * UMA
    return ok and near(x, 2.8e-22, 0.02), "exponent N times that of one; the 2026 record, 170 kDa, is %.1e kg" % x


CHECKS = [g1, g2, g3, g4, g5, g6, g7, g8, g9, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def run(show=True):
    res = {}
    for f in CHECKS:
        try:
            ok, txt = f()
        except Exception as err:                     # a check that breaks counts as failed
            ok, txt = False, "broke: %r" % err
        res[f.__name__] = bool(ok)
        if show:
            print("  [%s] %s %s" % ("ok" if ok else "FAIL", f.__name__.upper(), txt))
    return res


def main():
    global MUT
    t0 = time.time()
    print("lit_752.py -- item 752, checks of the literature")
    res = run()
    good = all(res.values())
    print("checks: %d/%d" % (sum(res.values()), len(res)))
    if "--selftest" in sys.argv:
        caught = 0
        for f in CHECKS:
            MUT = f.__name__
            bad = not run(show=False)[f.__name__]
            caught += bad
            print("  mutant %s %s" % (MUT, "caught" if bad else "NOT CAUGHT"))
        MUT = None
        print("mutants: %d/%d caught" % (caught, len(CHECKS)))
        good &= caught == len(CHECKS)
    print("%.1f s" % (time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
