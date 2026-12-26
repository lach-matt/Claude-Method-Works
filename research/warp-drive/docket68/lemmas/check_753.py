#!/usr/bin/env python3
"""check_753.py -- a skeptic's own sums on WAVE-753.md.

Shape (M's 638): ds^2 = O^-2 (our four + dz^2 + dw1^2 + dw2^2 + dw3^2), O = 1 + |z|/ell + (|w1| + |w2| + |w3|)/a.  Own
curvature: from R_abcd with all indices down, by numbers at a point, in floats.  Nothing of the page's script is used.
  G1  The constant and the walls: R_AB = -7 (1/ell^2 + 3/a^2) g_AB between them; at a wall 8 pi G8 T = -(12/a) on what
      lies along it, and nought across.
  G2  Waves that all run one way, O^-2 (flat + H du^2), ON a wall and on our plane: does the kink in O with H not nought
      still ask for just the same wall, weighed by the wave's own shape?
  G3  The same wave with NOTHING moving in f (f = 0): the curvature isn't that of the still bulk.  So f doesn't fix the
      shape: two unknowns, not one.
  G4  The still pattern: h the same number everywhere (psi = c O^-3) is no wave and no bend: only other coordinates.
  G5  G = G8 x (height at our place)^2/(sum of the square) = G8 x 15/(2 ell a^3), by adding up the 16 corners.
  G6  Equation (5) with a thing at rest: h_00 alone bends light by half of what Einstein's law does.  With the trace term
      it is all of it.  So as printed it holds for the ripple across, or for the ripple with its trace turned.
  G7  The separate field's -2.69/ell^2 is a mass in the BULK's law.  Gravity's waves have nought there.  What we would
      see of that field, its mass^2 in our four, isn't below nought by that: (15/4 - 2.69)/(z + ell)^2 is a hill.
  G8  The space of shapes: 27 plus, 1 minus.  A stretching whole moves as light only with no constant: with Lambda < 0
      its step has the length 2 Lambda.
Usage: python3 -B check_753.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import numpy as np

D = 8
MUT = None
ETA = np.diag([-1.0] + [1.0] * 7)


def bends(g, d1, d2):
    """R_abcd and R_ab from g, d1[a,b,c] = d_c g_ab, d2[a,b,c,d] = d_c d_d g_ab"""
    gi = np.linalg.inv(g)
    low = 0.5 * (d1 + d1.transpose(0, 2, 1) - d1.transpose(2, 0, 1))                 # low[a,b,c]: a down, b c lower pair
    #  R_abcd = (g_ad,bc + g_bc,ad - g_ac,bd - g_bd,ac)/2 + g^ef (low_ebc low_fad - low_ebd low_fac)
    r = 0.5 * (np.einsum("adbc->abcd", d2) + np.einsum("bcad->abcd", d2) - np.einsum("acbd->abcd", d2)
               - np.einsum("bdac->abcd", d2))
    r = r + np.einsum("ef,ebc,fad->abcd", gi, low, low) - np.einsum("ef,ebd,fac->abcd", gi, low, low)
    return r, np.einsum("ac,abcd->bd", gi, r)


def jet(O, k, kk, M, dM, ddM):
    """g = O^-2 M"""
    P, dP = O**-2, -2 * O**-3 * k
    ddP = 6 * O**-4 * np.outer(k, k) - 2 * O**-3 * kk
    d1 = P * dM + np.einsum("ab,c->abc", M, dP)
    d2 = P * ddM + np.einsum("abc,d->abcd", dM, dP) + np.einsum("abd,c->abcd", dM, dP) + np.einsum("ab,cd->abcd", M, ddP)
    return P * M, d1, d2


def place(seed=1):
    rnd = np.random.default_rng(seed)
    ell, a = 1.7, 0.9
    return rnd, 2.3, np.array([0, 0, 0, 0, 1 / ell, 1 / a, 1 / a, 1 / a]), ell, a


def wave(rnd, O, k, flat=()):
    """H at a point: value, slopes, second slopes, a function of u = t - x and the six others, that solves its own law"""
    S = np.zeros((D, D))
    n = np.array([1.0, -1.0] + [0.0] * 6)
    S += np.outer(n, n)
    H, dH, ddH = 3.7, 2.1 * n, 0.8 * np.outer(n, n)
    for i in range(2, D):
        dH = dH + (0.0 if i in flat else rnd.normal()) * np.eye(D)[i]
        c = rnd.normal()
        ddH = ddH + c * (np.outer(n, np.eye(D)[i]) + np.outer(np.eye(D)[i], n))
    B = rnd.normal(size=(6, 6))
    B = B + B.T
    B += np.eye(6) * (6 * (k @ dH) / O - np.trace(B)) / 6                             # lap H = 6 dO.dH/O
    ddH[2:, 2:] += B
    return S, H, dH, ddH


def g1():
    rnd, O, k, ell, a = place()
    zero = np.zeros((D, D, D)), np.zeros((D, D, D, D))
    g, d1, d2 = jet(O, k, np.zeros((D, D)), ETA, *zero)
    _, r0 = bends(g, d1, d2)
    kap = 1 / ell**2 + 3 / a**2
    n = 7 if MUT != "seven" else 6
    ok = np.abs(r0 + n * kap * g).max() < 1e-12
    kk = np.zeros((D, D))
    kk[5, 5] = 1.0
    _, r1 = bends(*jet(O, k, kk, ETA, *zero))
    dr = r1 - r0
    ein = dr - g * np.einsum("ab,ab->", np.linalg.inv(g), dr) / 2
    want = -6 * O * (g - np.outer(np.eye(D)[5], np.eye(D)[5]) / O**2)                 # per kink; a kink is 2/a
    return ok and np.abs(ein - want).max() < 1e-12, "constant -21 (1/ell^2 + 3/a^2); a kink of 2/a asks for a pull of" \
        " 12/a"


def g2():
    worst = 0.0
    for wall in (4, 5, 7):
        rnd, O, k, ell, a = place(wall)
        k = k.copy()
        k[wall] = 0.0                                                    # on the wall itself: mean slope nought
        S, H, dH, ddH = wave(rnd, O, k, flat=(wall,) if MUT != "sloped" else ())
        M, dM, ddM = ETA + H * S, np.einsum("ab,c->abc", S, dH), np.einsum("ab,cd->abcd", S, ddH)
        g, d1, d2 = jet(O, k, np.zeros((D, D)), M, dM, ddM)
        _, r0 = bends(g, d1, d2)
        kk = np.zeros((D, D))
        kk[wall, wall] = 1.0
        _, r1 = bends(*jet(O, k, kk, M, dM, ddM))
        nn = np.outer(np.eye(D)[wall], np.eye(D)[wall]) / O**2
        law = O * (g + 6 * nn)                                           # 8 pi G8 (T - g T/6) of a wall
        if MUT == "sloped":
            r1 = r1 + 2 * np.outer(dH, dH)                               # a wave with a slope: a kink of its own
        worst = max(worst, np.abs(r1 - r0 - law).max(), np.abs(r0 + 7 * (k @ k) * g).max())
    return worst < 1e-10, "left over on our plane and on two walls, with H = 3.7: %.0e (H has no slope into the" \
        " wall)" % worst


def g3():
    rnd, O, k, ell, a = place(5)
    S, H, dH, ddH = wave(rnd, O, k)
    z = np.zeros((D, D, D)), np.zeros((D, D, D, D))
    still, _ = bends(*jet(O, k, np.zeros((D, D)), ETA, *z))
    g, d1, d2 = jet(O, k, np.zeros((D, D)), ETA + H * S, np.einsum("ab,c->abc", S, dH), np.einsum("ab,cd->abcd", S, ddH))
    full, ric = bends(g, d1, d2)
    kap = 1 / ell**2 + 3 / a**2
    empty = np.abs(ric + 7 * kap * g).max()
    #  the still bulk has R_abcd = -kap (g_ac g_bd - g_ad g_bc): what is over is bend of the wave's own
    own = full + kap * (np.einsum("ac,bd->abcd", g, g) - np.einsum("ad,bc->abcd", g, g))
    own0 = still + kap * (np.einsum("ac,bd->abcd", ETA, ETA) - np.einsum("ad,bc->abcd", ETA, ETA)) * O**-4
    size = np.abs(own).max() if MUT != "one" else 0.0
    return empty < 1e-10 and np.abs(own0).max() < 1e-10 and size > 0.01, "f = 0 for both: law left over %.0e, bend" \
        " beyond the still bulk's: none in one, %.2f in the other" % (empty, size)


def g4():
    rnd, O, k, ell, a = place(8)
    A = rnd.normal(size=(4, 4))
    S = np.zeros((D, D))
    S[:4, :4] = 0.1 * (A + A.T)
    z = np.zeros((D, D, D)), np.zeros((D, D, D, D))
    dM = z[0].copy()
    if MUT == "moves":
        dM[2, 3, 1] = dM[3, 2, 1] = 0.3
    g, d1, d2 = jet(O, k, np.zeros((D, D)), ETA + S, dM, z[1])
    full, _ = bends(g, d1, d2)
    kap = 1 / ell**2 + 3 / a**2
    own = full + kap * (np.einsum("ac,bd->abcd", g, g) - np.einsum("ad,bc->abcd", g, g))
    return np.abs(own).max() < 1e-10, "bend beyond the still bulk's for h the same everywhere: %.0e" % np.abs(own).max()


def g5():
    ell, a = 1.7, 0.9
    n = 40000                                                                        # s = z/ell + sum w/a, volume s^3/6
    y = (np.arange(n) + .5) / n
    s, ds = y / (1 - y), 1 / (1 - y)**2 / n
    p = 6 if MUT != "height" else 3.5
    tot = 16 * ell * a**3 * float(np.sum(s**3 / 6 * (1 + s)**-p * ds))
    want = 2 * ell * a**3 / 15
    return abs(tot / want - 1) < 1e-4, "sum of the square %.5f, 2 ell a^3/15 = %.5f; the share is height^2 over it" % (
        tot, want)


def g6():
    #  a thing at rest, density rho: laplace h = -16 pi G x, x = 1 for h_00 as printed; Einstein: 1/2 in each
    printed = dict(h00=1.0, hxx=0.0) if MUT != "same" else dict(h00=0.5, hxx=0.5)
    newton = printed["h00"] / 0.5                                                    # Newton: laplace h_00 = -8 pi G rho
    light = (printed["h00"] + printed["hxx"]) / printed["h00"] / 2
    return newton == 2 and light == 0.5, "as printed: a thing at rest pulls %.0f times as hard as Newton's, and light" \
        " bends %.1f as much beside that pull as it should" % (newton, light)


def g7():
    M2 = -2.69 if MUT != "low" else -4.5
    hill = 15 / 4 + M2
    return hill > -0.25, "its hill for us %.2f/(z + ell)^2, gravity's own %.2f; not below nought by the bulk while" \
        " over -0.25" % (hill, 15 / 4)


def g8():
    pairs = [(i, j) for i in range(7) for j in range(i, 7)]
    m = np.zeros((28, 28))
    for a, (i, j) in enumerate(pairs):
        for b, (k, l) in enumerate(pairs):
            A, B = np.zeros((7, 7)), np.zeros((7, 7))
            A[i, j] = A[j, i] = 1
            B[k, l] = B[l, k] = 1
            m[a, b] = np.sum(A * B) - np.trace(A) * np.trace(B)
    ev = np.linalg.eigvalsh(m)
    lam = -21.0 if MUT != "none" else 0.0
    #  still space flat: sum of (paces^2) - (sum of paces)^2 = -2 Lambda
    length = -2 * lam
    ok = (np.sum(ev > 0), np.sum(ev < 0)) == (27, 1) and length != 0
    return ok, "%d plus, %d minus; with the bulk's constant the step has the length %.0f (1/ell^2 + 3/a^2)" % (
        np.sum(ev > 0), np.sum(ev < 0), length)


CHECKS = [("G1", g1), ("G2", g2), ("G3", g3), ("G4", g4), ("G5", g5), ("G6", g6), ("G7", g7), ("G8", g8)]
MUTS = [("seven", "G1"), ("sloped", "G2"), ("one", "G3"), ("moves", "G4"), ("height", "G5"), ("same", "G6"),
        ("low", "G7"), ("none", "G8")]


def run():
    good = True
    for n, fn in CHECKS:
        ok, say = fn()
        good &= bool(ok)
        print("%-4s %s  %s" % ("ok" if ok else "FAIL", n, say))
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    good = run()
    if a.selftest or a.mutants:
        for MUT, n in MUTS:
            r = dict(CHECKS)[n]()
            print("%s  mutant %s at %s" % ("caught" if not r[0] else "MISSED", MUT, n))
            good &= not r[0]
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
