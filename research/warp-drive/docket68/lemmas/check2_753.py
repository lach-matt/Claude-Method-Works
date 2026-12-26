#!/usr/bin/env python3
"""check2_753.py -- a skeptic's third round on item 753: four claims of the second hand (WAVE-SUMS-753.md).

Shape: g = O^-2 flat, O = 1 + k.|x|, four outside directions, k = (1/ell, 1/a, 1/a, 1/a).  Curvature: my own, check_753.py.
  S1  Spin 0: from my curvature the two wave equations, and m^2 (S^2 + 2 N^2) = T^2/2 + 3 Q^2 + a flow, at a random
      point.
  S2  The wall's own term, 12 c u^2 - 48 c m^2 zeta^2 with u_l = 2 d_l zeta - S_0l: with gravity let go (S = 0) it must
      be a plain skin's: m^2 = q^2, with energy above nought.
  S3  The edges.  What is left over there is c zeta_0 [u_1], the jump of u_1 = 2 d_1 zeta_0 - S_01 across the other wall.
      In coordinates that keep the walls at x_0 = 0 and x_1 = 0 it is just the change of the angle between them, the same
      on both sides.  So nothing is left.  By symbols, with the angle free.
  S4  A wave with a mass held at our place?  For spin 2, by stretching all outside directions by one factor:
      2 int r |dh|^2 = 24 K2 int h^2/O^9 - 3 sum k_i (walls) h^2/O^8, r = O^-6.  With it no held wave has m^2 over 9 K2,
      K2 = 1/ell^2 + 3/a^2.  Checked: the identity on test shapes (two directions, by adding up).
  S5  Right angles: the slopes on the four sides of two walls.  With a push on the edge other angles stand still too.
  S6  Free waves in a universe that moves through the bulk: momentum along flat coordinates stays, so all parts fall as
      1/s.  Off a wall that moves at speed v the change is of order v: small only for slow growth.
Usage: python3 -B check2_753.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import numpy as np
import sympy as sp

from check_753 import ETA, bends, jet

MUT = None


def jets(seed):
    """S, dS, ddS (four outside directions) at a point, with d_j S_ij - d_i N - 6 (S k)_i/O = 0 and its slopes nought"""
    rnd = np.random.default_rng(seed)
    k, O = rnd.uniform(.3, 1.5, 4), rnd.uniform(1.2, 3)
    pq = [(i, j) for i in range(4) for j in range(i, 4)]
    n = 10 * 15

    def unpack(x):
        S, dS, ddS = np.zeros((4, 4)), np.zeros((4, 4, 4)), np.zeros((4, 4, 4, 4))     # slopes in the first places
        for a, (i, j) in enumerate(pq):
            S[i, j] = S[j, i] = x[a]
            for l in range(4):
                dS[l, i, j] = dS[l, j, i] = x[10 + 10 * l + a]
            for b, (l, m) in enumerate(pq):
                for u, v in ((l, m), (m, l)):
                    ddS[u, v, i, j] = ddS[u, v, j, i] = x[50 + 10 * b + a]
        return S, dS, ddS

    def rule(x):
        S, dS, ddS = unpack(x)
        dN, ddN = -np.einsum("ljj->l", dS) / 2, -np.einsum("mljj->ml", ddS) / 2
        c = np.einsum("jij->i", dS) - dN - 6 * S @ k / O
        dc = np.einsum("ljij->li", ddS) - ddN - 6 * np.einsum("lij,j->li", dS, k) / O + 6 * np.outer(k, S @ k) / O**2
        return np.r_[c, dc.ravel()]
    A = np.array([rule(e) for e in np.eye(n)]).T
    _, s, vt = np.linalg.svd(A)
    r = int((s > 1e-10).sum())
    return (k, O) + unpack(vt[r:].T @ rnd.normal(size=n - r)) + (rnd,)


def s1():
    k, O, S, dS, ddS, rnd = jets(3)
    N, dN, ddN = -np.trace(S) / 2, -np.einsum("ljj->l", dS) / 2, -np.einsum("mljj->ml", ddS) / 2
    p, dp, ddp = 0.8, rnd.normal(size=4), rnd.normal(size=(4, 4))
    ddp = ddp + ddp.T
    box = -ddp[0, 0] + ddp[1, 1] + ddp[2, 2] + ddp[3, 3]
    M, dM, ddM = np.zeros((8, 8)), np.zeros((8, 8, 8)), np.zeros((8, 8, 8, 8))
    e4 = ETA[:4, :4]
    for P, dP, ddP, w in ((N, dN, ddN, "a"), (S, dS, ddS, "b")):
        sl = slice(0, 4) if w == "a" else slice(4, 8)
        base = (lambda q: np.multiply.outer(e4, q)) if w == "a" else (lambda q: np.moveaxis(q, (-2, -1), (0, 1)))
        M[sl, sl] = base(P) * p
        dM[sl, sl, :4] = np.multiply.outer(base(P), dp)
        dM[sl, sl, 4:] = base(dP) * p
        ddM[sl, sl, :4, :4] = np.multiply.outer(base(P), ddp)
        ddM[sl, sl, 4:, 4:] = base(ddP) * p
        x = np.einsum("abl,c->abcl", base(dP), dp)
        ddM[sl, sl, :4, 4:] = x
        ddM[sl, sl, 4:, :4] = x.transpose(0, 1, 3, 2)
    eps = 1e-20j
    kk = np.r_[np.zeros(4), k]
    g, d1, d2 = jet(O, kk, np.zeros((8, 8)), ETA + eps * M, eps * dM, eps * ddM)
    _, r = bends(g, d1, d2)
    got = -2 * ((r + 7 * (k @ k) * g).imag / 1e-20)
    Sk = S @ k
    f = 6 if MUT != "tie" else 5
    LS = np.einsum("llij->ij", ddS) - 6 * np.einsum("l,lij->ij", k, dS) / O + (
        f * (np.outer(Sk, k) + np.outer(k, Sk)) - 2 * np.eye(4) * (k @ Sk)) / O**2
    LN = np.trace(ddN) - 6 * k @ dN / O - 2 * k @ Sk / O**2
    want = np.zeros((8, 8))
    want[:4, :4] = e4 * (box * N + p * LN)
    want[4:, 4:] = box * S + p * LS
    a = np.abs(got - want).max()

    def flow(e):
        S1, dS1 = S + np.einsum("lij,l->ij", dS, e), dS + np.einsum("mlij,m->lij", ddS, e)
        N1, dN1, O1, I = N + dN @ e, dN + ddN @ e, O + k @ e, np.eye(4)
        q = S1 @ k / O1
        T = dS1 - np.einsum("ilj->lij", dS1) - np.einsum("lj,i->lij", I, q) + np.einsum("ij,l->lij", I, q)
        Q = dN1 + q
        return T, Q, (np.einsum("ij,lij->l", S1, T) + 2 * N1 * Q + S1 @ Q) / O1**6
    T, Q, _ = flow(np.zeros(4))
    h = 1e-4
    div = sum((flow(h * v)[2][l] - flow(-h * v)[2][l]) / (2 * h) for l, v in enumerate(np.eye(4))) * O**6
    b = -(np.sum(S * LS) + 2 * N * LN) - (np.sum(T * T) / 2 + 3 * Q @ Q - div)
    return a < 1e-9 and abs(b) < 1e-5, "left over: in the equations %.0e, in the sum of squares %.0e (T^2 is %.1f)" % (
        a, abs(b), np.sum(T * T))


def s2():
    q, c = 1.7, 0.6
    lean = 2 if MUT != "once" else 1
    grad, mass = 12 * c * (lean * q)**2, 48 * c
    return abs(grad / mass - q * q) < 1e-12 and mass > 0, "a skin alone: m^2 = %.2f, q^2 = %.2f; its weight %.0f c," \
        " over nought" % (grad / mass, q * q, mass / c)


def s3():
    x0, x1 = sp.symbols("x0 x1", real=True)
    a = sp.symbols("a0:9")
    side = sp.Symbol("side")                          # what may differ from side to side of a wall: second slopes across
    C0 = x0 * (a[0] + a[1] * x0 + a[2] * x1 + side * x1**2)
    C1 = x1 * (a[3] + a[4] * x1 + a[5] * x0 + side * x0**2)
    E = a[6] * x0 * x1 + a[7] * x0**2 + a[8] * x1**2 + side * x1**2 * x0**2
    angle = sp.Symbol("angle")                        # h_01 where the walls meet
    if MUT == "free":
        angle = angle * (1 + side)                    # a shape that jumps at the wall
    b0, b1 = sp.diff(E, x0) / 2 - C0, sp.diff(E, x1) / 2 - C1
    S01 = angle + sp.diff(b1, x0) + sp.diff(b0, x1)
    at = {x0: 0, x1: 0}
    u = sp.simplify((2 * sp.diff(b0, x1) - S01).subs(at))
    jump = sp.simplify(u - u.subs(side, -side))
    zeta = sp.simplify((b0 - b0.subs(side, -side)).subs(at))
    return jump == 0 and zeta == 0, "on the edge u_1 = %s, its jump %s, the wall's shift jumps by %s" % (u, jump, zeta)


def s4():
    #  two outside directions, r = O^-p; any h flat into the walls: identity with its rest term, by adding up
    p, m2, k = 6, 0.7, np.array([1.0, 0.6])
    n, L = 1600, 9.0
    y = (np.arange(n) + .5) * L / n
    z, w = np.meshgrid(y, y, indexing="ij")
    dA = (L / n)**2
    O = 1 + k[0] * z + k[1] * w
    c = lambda t: np.exp(-t * t / 3)
    h = c(z) * c(w) * (1 + 0.8 * np.cos(z * z) * w * w)
    d = L / n
    hz, hw = np.gradient(h, d, axis=0, edge_order=2), np.gradient(h, d, axis=1, edge_order=2)
    r = O**-p
    lap = np.gradient(r * hz, d, axis=0, edge_order=2) + np.gradient(r * hw, d, axis=1, edge_order=2)
    rest = -lap - m2 * r * h                                          # nought for a true held wave
    G2 = hz**2 + hw**2
    I = lambda f: float(f.sum() * dA)
    #  2 int r |dh|^2 = int div(r x)(|dh|^2 - m2 h^2) - 2 int (x.dh) rest
    div = r * (2 - p + p / O) if MUT != "stretch" else r * (2 - p)
    left, right = 2 * I(r * G2), I(div * (G2 - m2 * h * h)) + 2 * I((z * hz + w * hw) * rest)
    off = abs(left - right) / left
    #  the second step: int (r/O)(|dh|^2 - m2 h^2) = (p + 2) K2/2 int h^2/O^(p+3) - half the walls' part + rest
    on = (c(y) * (1 + 0.8 * y * y), c(y))                              # h along each wall
    edge = sum(k[i] * float(np.sum(on[i]**2 * (1 + k[1 - i] * y)**-(p + 2)) * d) for i in (0, 1))
    one, two = I(r / O * (G2 - m2 * h * h)), (p + 2) / 2 * (k @ k) * I(h * h * O**-(p + 3)) - edge / 2
    off = max(off, abs(one - two - I(h / O * rest)) / I(r / O * G2))
    best = min((3 * s * s / (2 * s - 3), s) for s in np.linspace(1.6, 9, 7401))
    return off < 5e-3 and abs(best[0] - 9) < 1e-4, "identities left over %.0e; so a held wave needs m^2 under %.2f K2" \
        " (best at s = %.2f)" % (off, best[0], best[1])


def s5():
    A, B, th, t = sp.symbols("A B theta t", real=True)
    n1, n2 = sp.Matrix([1, 0]), sp.Matrix([sp.cos(th), sp.sin(th)])
    k1, k2 = A * n1 + B * n2, -A * n1 + B * n2
    diff = sp.simplify(k1.dot(k1) - k2.dot(k2))
    want = 4 * A * B * sp.cos(th) if MUT != "any" else 0
    ok = sp.simplify(diff - want) == 0
    #  with a push on the edge the sides close with a missing angle t: like walls, four like sides of (2 pi - t)/4: every
    #  slope along the middle of its side, all of one length, whatever t
    like = [sp.simplify(sp.Matrix([sp.cos(j * (2 * sp.pi - t) / 4), sp.sin(j * (2 * sp.pi - t) / 4)]).norm()**2)
            for j in range(4)]
    return ok and all(q == 1 for q in like), "sides differ by %s: nought at right angles only; with a push on the" \
        " edge the sides can be (2 pi - t)/4 for any t" % diff


def s6():
    v = 1e-3
    s = 50.0
    E, p, q = 5.0, 3.0, 4.0
    loc = [x / s for x in (E, p, q)] if MUT != "kept" else [math.hypot(p / s, q), p / s, q]
    fall = math.log(loc[0] * s**-3 / E) / math.log(s)
    kick = (1 + v) / (1 - v) - 1
    return abs(fall + 4) < 1e-12 and kick < 3 * v, "energy for each volume falls as s^%.2f; one bounce off a wall at" \
        " speed %.0e of light's changes it by %.0e" % (fall, v, kick)


CHECKS = [("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("S5", s5), ("S6", s6)]
MUTS = [("tie", "S1"), ("once", "S2"), ("free", "S3"), ("stretch", "S4"), ("any", "S5"), ("kept", "S6")]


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
