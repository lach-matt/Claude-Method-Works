#!/usr/bin/env python3
"""check_tie_908.py -- second reader of TIE-908.md and TIEPRINT-908.md (item 908).  Page: CHECK-TIE-908.md.

Own code; h1 to h17 were first written before the pages' scripts were opened.  Only h16 reads a file of the record:
lemmas/gravity_853.py (two balances' data and their torque model).
xi: the tie; blind number: 3/14.  O: the stretch, 1 + |z|/l + (|w1|+|w2|+|w3|)/a.  Units hbar = c = 1 where not said.
exact: whole numbers modulo a prime of 61 bits, or fractions; computed: floating point; estimate: says so.
Run: python3 check_tie_908.py [--selftest | --mutants | --words]
"""
import os
import importlib.util
import itertools
import math
import random
import re
import sys
import time
from fractions import Fraction as Q

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh

sys.dont_write_bytecode = True
MUT, MEMO = set(), {}
P = 2 ** 61 - 1
REC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gravity_853.py")
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "")
HB, C, GN, EV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
LP2 = HB * GN / C ** 3
ELL = (0.667e-9, 10.607e-6)
L5 = tuple((x * LP2) ** (1 / 3) for x in ELL)
D = 8


def inv(a):
    return pow(int(a) % P, P - 2, P)


def matinv(M):
    n = len(M)
    A = [[int(x) % P for x in r] + [int(i == j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c])
        A[c], A[p] = A[p], A[c]
        k = inv(A[c][c])
        A[c] = [x * k % P for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                k = A[r][c]
                A[r] = [(x - k * y) % P for x, y in zip(A[r], A[c])]
    return np.array([r[n:] for r in A], dtype=object)


def E(s, *a):
    return np.einsum(s, *a) % P


def bend(g, d, dd):
    """inverse, connection, R at a spot, modulo P; d[a,b,c] = d_c g_ab, dd[a,b,c,e]"""
    gi, h = matinv(g), inv(2)
    low = (np.einsum("cba->cab", d) + d - np.einsum("abc->cab", d)) * h % P
    G = E("dc,cab->dab", gi, low)
    dl = (np.einsum("cbae->cabe", dd) + dd - np.einsum("abce->cabe", dd)) * h % P
    dgi = (-E("ab,bce->ace", gi, E("bde,dc->bce", d, gi))) % P
    dG = (E("dce,cab->dabe", dgi, low) + E("dc,cabe->dabe", gi, dl)) % P
    ric = (np.einsum("cabc->ab", dG) - np.einsum("cacb->ab", dG) + E("ccd,dab->ab", G, G) - E("cbd,dac->ab", G, G)) % P
    return gi, G, int(np.einsum("ab,ab->", gi, ric) % P)


def ints(rnd, *s):
    a = np.zeros(s, dtype=object)
    for i in np.ndindex(*s):
        a[i] = rnd.randrange(-9, 10)
    return a


def powers(om, do, ddo, n):
    p = lambda k: pow(om, k, P) if k >= 0 else inv(pow(om, -k, P))
    return p(n), n * p(n - 1) * do % P, (n * p(n - 1) * ddo + n * (n - 1) * p(n - 2) * np.multiply.outer(do, do)) % P


def times(a, b):
    o = np.multiply.outer
    return a[0] * b[0], a[0] * b[1] + b[0] * a[1], a[0] * b[2] + b[0] * a[2] + o(a[1], b[1]) + o(b[1], a[1])


def box(gi, G, f):
    return int((np.einsum("ab,ab->", gi, f[2]) - np.einsum("ab,cab,c->", gi, G, f[1])) % P)


def stretched(g, d, dd, om):
    w, dw, ddw = powers(*om, -2)
    return w * g % P, (w * d + np.multiply.outer(g, dw)) % P, (
        w * dd + np.einsum("abc,e->abce", d, dw) + np.einsum("abe,c->abce", d, dw) + np.multiply.outer(g, ddw)) % P


def h1():
    """3/14 out of the law itself: solved for, not put in; a random shape with no straight rulers, a random stretch"""
    rnd = random.Random(5)
    g = ints(rnd, D, D)
    g = g + g.T + np.diag([-30] + [30] * (D - 1))
    d = ints(rnd, D, D, D)
    d = d + d.transpose(1, 0, 2)
    dd = ints(rnd, D, D, D, D)
    dd = dd + dd.transpose(1, 0, 2, 3)
    dd = dd + dd.transpose(0, 1, 3, 2)
    s = [ints(rnd, D, D) for _ in range(2)]
    om, f = (3, ints(rnd, D), s[0] + s[0].T), (5, ints(rnd, D), s[1] + s[1].T)
    gi, G, R = bend(g, d, dd)
    gi2, G2, R2 = bend(*stretched(g, d, dd, om))
    F = times(powers(*om, 3 if "h1" not in MUT else 2), f)
    o5 = pow(om[0], 5, P)
    xi = (box(gi2, G2, F) - o5 * box(gi, G, f)) * inv(R2 * F[0] - o5 * R * f[0]) % P
    return xi * 14 % P == 3, "the law asked to come back unchanged gives 14 xi = %d" % (xi * 14 % P if xi * 14 % P <
        99 else -1)


def h2():
    """flat times size: bulk part and every spike carry ONE factor, 14 xi - 3; so no tie parts them"""
    rnd, ok = random.Random(7), True
    eta = np.diag([-1] + [1] * 7).astype(object)
    zero3, zero4 = np.zeros((D,) * 3, dtype=object), np.zeros((D,) * 4, dtype=object)
    for _ in range(3):
        s = ints(rnd, D, D)
        om = (4, ints(rnd, D), s + s.T)
        gi, G, R = bend(*stretched(eta, zero3, zero4, om))
        lap = int(sum(eta[i, i] * om[2][i, i] for i in range(D)))
        slope = int(sum(eta[i, i] * om[1][i] ** 2 for i in range(D)))
        ok &= R == (14 * om[0] * lap - 56 * slope) % P
        t = ints(rnd, D, D)
        f = (1, ints(rnd, D), t + t.T)
        F = times(powers(*om, 3), f)
        flat = int(sum(eta[i, i] * f[2][i, i] for i in range(D)))
        for num, den in ((3, 14), (1, 6), (5, 28), (0, 1)):
            xi = num * inv(den)
            left = (box(gi, G, F) - xi * R * F[0]) % P
            k = (14 * xi - 3) if "h2" not in MUT else (14 * xi - 2)
            ok &= left == (pow(4, 5, P) * flat - k * (pow(4, 4, P) * lap - 4 * pow(4, 3, P) * slope)) % P
    return ok, "hill in the flat picture = (14 xi - 3)[O''/O - 4 (O'/O)^2], spikes and bulk alike, any O: " \
        "thick, thin, moving"


def h3():
    """a crossing at a slant: the bulk's constant can't be the same in all rooms, or there is a cone with a
    spike at the edge"""
    rnd, ok = random.Random(3), True
    for _ in range(20):
        c, s = Q(3, 5), Q(4, 5)
        if rnd.random() < .3:
            c, s = Q(0), Q(1)
        k1, k2 = Q(rnd.randint(1, 5)), Q(rnd.randint(1, 5))
        rooms = {(k1 * a + k2 * b * c) ** 2 + (k2 * b * s) ** 2 for a in (1, -1) for b in (1, -1)}
        ok &= max(rooms) - min(rooms) == (4 if "h3" not in MUT else 2) * k1 * k2 * c
        ok &= (len(rooms) == 1) == (c == 0)
    return ok, "square crossing: one constant in all rooms; at a slant the rooms' constants differ by 4 k1 k2 " \
        "cos(angle) (exact)"


def h4():
    """four rooms of one opening A mirrored round the edge: tip of bend 8(pi/2 - A); wider than square it pulls
    the field in"""
    xi = 3 / 14
    out, ok = [], True
    for e in (.1, .3):                                                                       # 4A = 2 pi (1 + e)
        r = np.geomspace(1e-4, 1e14, 400000)
        x = np.log(r)
        # smooth tip: rho'' = e * bump, bump = 2 r exp(-r^2); hill xi R = -2 xi rho''/rho
        rho = r * (1 + e) - e * math.sqrt(math.pi) / 2 * np.array([math.erf(v) if v < 6 else 1. for v in r])
        bump = 2 * r * np.exp(-np.minimum(r, 25) ** 2)
        rho1 = 1 + e * (1 - np.exp(-np.minimum(r, 25) ** 2))
        flux = -2 * xi * e * bump * (1 if "h4" not in MUT else -1)                          
            # d(rho psi')/dr at small kappa
        # zero-energy wave: psi' rho = int flux psi; find where it turns to nought
        psi, q = 1.0, 0.0
        zero = None
        dx = x[1] - x[0]
        for i in range(0, len(r), 40):
            dr = r[i] * dx * 40
            q += flux[i] * psi * dr
            psi += q / rho[i] * dr
            if psi <= 0:
                zero = r[i]
                break
        want = (1 + e) / (2 * xi * e)
        ok &= zero is not None and abs(math.log(zero) - want) < .12 * want + 1.2
        out.append("e %.1f: ln %.1f (7(1+e)/3e = %.1f)" % (e, math.log(zero) if zero else -1, want))
        del rho1
    deg = []
    for l8 in (4.9e-27, 2.5e-25):
        n = math.log(4.35e17 * C / l8)                                                       # our sky's age, in grains
        deg.append(90 * 7 / (3 * n - 7))
    return ok, "; ".join(out) + ": the field gathers at such an edge within the age of our sky if it is over %.1f; " \
    "%.1f degrees " \
        "wider than square (estimate)" % tuple(deg)


def orth(n, m):
    x, w = leggauss(m)
    th, w = (x + 1) * math.pi / 4, w * math.pi / 4
    pts, ws = [], []
    for idx in itertools.product(range(m), repeat=n - 1):
        t, W, y, s = th[list(idx)], np.prod(w[list(idx)]), np.ones(n), 1.
        for j in range(n - 1):
            y[j] = s * math.cos(t[j])
            W *= math.sin(t[j]) ** (n - 2 - j)
            s *= math.sin(t[j])
        y[n - 1] = s
        pts.append(y)
        ws.append(W)
    return np.array(pts), np.array(ws)


def crit(k, deg, m):
    """least excess of the tie, as a part of 3/14, at which the field runs away far out: walls k, all sheets in (Ritz)"""
    n, k = len(k), np.array(k, float)
    ex = [e for e in itertools.product(range(deg + 1), repeat=n) if sum(e) <= deg and e[0] <= 1]
    val = lambda Y: np.stack([np.prod(Y ** np.array(e), 1) for e in ex], 1)
    Y, W = orth(n, m)
    F, G = val(Y), np.zeros((len(Y), len(ex), n))
    for a, e in enumerate(ex):
        for i in range(n):
            if e[i]:
                q = np.array(e)
                q[i] -= 1
                G[:, a, i] = e[i] * np.prod(Y ** q, 1)
    G -= np.einsum("pai,pi->pa", G, Y)[:, :, None] * Y[:, None, :]
    M, T = np.einsum("p,pa,pb->ab", W, F, F), np.einsum("p,pai,pbi->ab", W, G, G)
    V = -12 * (k @ k) * np.einsum("p,pa,pb->ab", W / (Y @ k) ** 2, F, F)
    y, w = orth(n - 1, m) if n > 2 else (np.array([[1.]]), np.array([1.]))
    for i in range(n):
        yb = np.insert(y, i, 0, axis=1)
        f = val(yb)
        if "h5" not in MUT:
            V += np.einsum("p,pa,pb->ab", 3 * k[i] * w / (yb @ k), f, f)
    s, U = np.linalg.eigh(M)
    keep = s > s[-1] * 1e-11
    B = U[:, keep] / np.sqrt(s[keep])
    T, V = [B.T @ q @ B for q in (T, V)]
    return -1 / eigh(V, T + ((n - 2) / 2) ** 2 * np.eye(len(T)), eigvals_only=True)[0]


def h5():
    """how much too strong may the tie be, sheets in"""
    three = [1 / crit([1, 1, 1], d, 20) for d in (2, 6)]
    four = [1 / crit([1, 1, 1, q], 4, 12) for q in (1, .1)]
    ok = abs(three[1] - 37.905) < .01 and abs(three[0] - three[1]) < .02 and four[0] < four[1] < three[1]
    # one sheet: -12 e per side against +3 e; two square ones: per e-fold of distance -96 + 24
    one, two = 2 * -12 + 6, -4 * 12 * 2 + 4 * 6
    ok &= one < 0 and two < 0
    # too small by a part e: O^(-3e) meets every spike just so, and leaves 12 e - 3 e - 9 e^2 >= 0 between the sheets
    ok &= all(12 * Q(i, 40) - 3 * Q(i, 40) - 9 * Q(i, 40) ** 2 >= 0 for i in range(41))
    return ok, "three walls: 1 part in %.2f (%.2f in a smaller basis); our plane, 1e17 times weaker, moves that by " \
    "little (as " \
        "strong as a wall: %.1f; a tenth: %.1f). One sheet or two: any excess runs away. Too small, down to 0: " \
            "never (exact)" % (three[1], three[0], *four)


def h6():
    """no rest weight at a spot?  who passes: a field strength with n marks in eight; quartic lights"""
    rng = np.random.default_rng(3)
    eta = np.diag([-1.] + [1] * 7)

    def form(p):
        F = np.zeros((D,) * p)
        for c in itertools.combinations(range(D), p):
            x = rng.normal()
            for s in itertools.permutations(range(p)):
                F[tuple(c[i] for i in s)] = np.linalg.det(np.eye(p)[list(s)]) * x
        return F

    def up(F):
        for i in range(F.ndim):
            F = np.moveaxis(np.tensordot(eta, F, (1, i)), 0, i)
        return F
    tr = {}
    for p in (2, 3, 4):
        F = form(p)
        U = up(F)
        fa = math.factorial
        rest = list(range(1, p))
        T = np.tensordot(F, U, (rest, rest)) @ eta / fa(p - 1) - eta * np.sum(F * U) / (2 * fa(p))
        tr[p] = np.sum(eta * T) / (np.sum(F * U) / fa(p))
    four = 4 if "h6" not in MUT else 3
    ok = abs(tr[2] + 2) < 1e-9 and abs(tr[3] + 1) < 1e-9 and abs(tr[four]) < 1e-9

    def quart(F):
        M = F @ eta
        return np.sum(F * up(F)) ** 2, np.trace(M @ M @ M @ M)

    def wedge(F):
        s = 0
        for i, j, k, m in itertools.combinations(range(D), 4):
            v = 2 * (F[i, j] * F[k, m] - F[i, k] * F[j, m] + F[i, m] * F[j, k])
            s += v * v * (-1 if i == 0 else 1)
        return s
    A, B = [], []
    for _ in range(4):
        F = form(2)
        A.append(quart(F))
        B.append(wedge(F))
    sol, res = np.linalg.lstsq(np.array(A), np.array(B), rcond=None)[:2]
    ok &= np.allclose(sol, [.5, -1]) and res[0] < 1e-12
    return ok, "energy less pushes over F^2: 2 marks %.0f, 3 marks %.0f, 4 marks %.0f. |F^F|^2 = (F^2)^2/2 - F^4" % (
        tr[2], tr[3], abs(tr[4]))


def h7():
    """lights of the fourth power: both kinds blind to size; the energy has a floor for one mix only, |F^F|^2"""
    # one electric arrow e: (F^2)^2 = 4e^4, F^4 = 2e^4, energy = 3L.  one magnetic plane b: the same numbers, energy = -L
    ok, good = True, []
    for c1, c2 in itertools.product(range(-6, 7), repeat=2):
        if (c1, c2) != (0, 0):
            el, mg = 3 * (4 * c1 + 2 * c2), -(4 * c1 + 2 * c2)
            two = -(c1 * 16 + c2 * 4)                                                        # two equal magnetic planes
            if min(el, mg, two) >= 0:
                good.append(Q(c2, c1))
    ok &= set(good) == {Q(-2) if "h7" not in MUT else Q(2)}
    # L = -(F^2)^2 on a filling b in plane 12: second order in a small wave, by differences; push over swing = speed^2
    def L(e01, f12, f13, h=1e-3):
        F2 = lambda s: 2 * ((1 + s * h * f12) ** 2 + (s * h * f13) ** 2 - (s * h * e01) ** 2)
        return -(F2(1) ** 2 - 2 * F2(0) ** 2 + F2(-1) ** 2) / h ** 2
    speed = math.sqrt(-L(0, 1, 0) / L(1, 0, 0))
    ok &= abs(speed - math.sqrt(3)) < 1e-4 and abs(-L(0, 0, 1) / L(1, 0, 0) - 1) < 1e-4
    return ok, "a floor only for F^4 - (F^2)^2/2, that is a three-mark light made of F^F; and a wave of (F^2)^2 on " \
    "a filling " \
        "runs at up to %.2f c" % speed


def h8():
    """the three-mark light: its ways, what they are to us, and what its even filling does to space"""
    c = math.comb
    ways = c(6, 3)
    ours = [c(2, k) * c(4, 3 - k) for k in range(3)]
    grav = 6 * 7 // 2 - 1
    ok = ways == 20 == grav == sum(ours) and ours == [4, 12, 4]
    # filling b dy1 dy2 dy3 dy4 in the outside four: T = -(b^2/2) g on ours, + on theirs
    K1, K2 = Q(-1), Q(1) if "h8" not in MUT else Q(2)                                        # bends of two rooms of four
    R = 12 * K1 + 12 * K2
    ric = (3 * K1, 3 * K2)
    ok &= R == 0 and ric[0] == -ric[1]
    # Weyl of a product of two evenly bent rooms: sectional parts
    weyl = [K1 - 2 * ric[0] / 6 + R / 42, K2 - 2 * ric[1] / 6 + R / 42, 0 - (ric[0] + ric[1]) / 6 + R / 42]
    ok &= all(x == 0 for x in weyl)
    p = 3 - 1                                                                                # carries sheets of two ways
    ok &= D - p - 4 == p
    return ok, "20 ways, as many as gravity's wave; to us 4 without turning, 6 lights of 2, 4 more. Its even " \
    "filling bends our " \
        "four open and the outside four closed, alike: bend 0 in all, flat eight times a size. Its two kinds of " \
        "charge: both sheets " \
        "of two directions"


def h9():
    """who else breaks 'no rest weight at any spot': 649's field and the heavy field; light only between slopes"""
    five = -Q(273, 100)
    blind5, blind8 = Q(-15, 4), Q(-12)
    ok = five != blind5 and Q(3, 16) * -20 == blind5 and Q(3, 14) * -56 == blind8
    # plain light on its own law: F^2 = 2 slope of (A F): a whole slope, so nought on the mean, as an untied field's
    rng = np.random.default_rng(9)
    eta = np.diag([-1.] + [1] * 7)
    A1, A2 = rng.normal(size=(D, D)), rng.normal(size=(D, D, D))                             # d_a A_b, d_a d_c A_b
    A2 = A2 + A2.transpose(1, 0, 2)
    F = A1 - A1.T
    dF = A2 - A2.transpose(0, 2, 1)                                                          # d_c F_ab = [c, a, b]
    j = np.einsum("ca,cab->b", eta, dF)
    A0 = rng.normal(size=D)
    s = np.einsum("ac,bd,ab,cd->", eta, eta, F, F)
    slope = 2 * (np.einsum("ac,bd,ab,cd->", eta, eta, A1, F) + np.einsum("bd,b,d->", eta, A0, j))
    if "h9" in MUT:
        slope = slope / 2
    ok &= abs(s - (slope - 2 * np.einsum("bd,b,d->", eta, A0, j))) < 1e-9
    return ok, "weight^2 in five of 649's field %.2f where blind is %.2f; the heavy field 1.9 to 52 TeV. Plain " \
    "light's part is " \
        "-F^2, a whole slope: nought on the mean" % (float(five), float(blind5))


def h10():
    """one hand of eight can't have a weight; and the trade law of flat eight brings a plain light along"""
    s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])

    def kr(a):
        r = np.eye(1)
        for x in a:
            r = np.kron(r, x)
        return r
    out = {}
    for d in (4, 8):
        n = d // 2
        g = [kr([s3] * i + [s] + [s0] * (n - i - 1)) for i in range(n) for s in (s1, s2)]
        chi = kr([s3] * n)
        for sg in (1, -1):
            for S in ([x for x in g if np.allclose(x.T, -x)], [x for x in g if np.allclose(x.T, x)]):
                M = np.eye(2 ** n)
                for x in S:
                    M = M @ x
                if all(np.allclose(M @ x, sg * x.T @ M) for x in g):
                    break
            out[d, sg] = (np.allclose(M @ chi, chi.T @ M), np.allclose(M.T, M))
    ok = all(out[8, s] == (True, True) for s in (1, -1)) and all(out[4, s] == (True, False) for s in (1, -1))
    ways = 2 ** (D // 2) // 2
    ok &= ways == 8 == (D - 2) + (2 if "h10" not in MUT else 3)
    return ok, "the weight term of one hand is even in eight (nought for one hand), odd in four; 8 ways = a " \
        "light's 6 + 2 numbers"


def h11():
    """the bulk's own size: tie, sign, weight^2 +8, nine numbers"""
    k = Q(4 * (D - 1), D - 2)
    ok = 1 / k == Q(3, 14) and Q(4, D - 2) == Q(2, 3)
    R, Lam = Q(-56), Q(-21)
    q = Q(2 * D, D - 2)                                                                      # constant's power 8/3
    ok &= 2 * R - 2 * q * Lam == 0                                                          
        # the empty arrangement is an answer
    w2 = (2 * R - 2 * q * (q - 1) * Lam) / (2 * k) if "h11" not in MUT else R * Q(3, 14)
    ok &= w2 == 8 and w2 == D
    E0 = (7 + math.sqrt(49 + 4 * 8)) / 2
    # shifts of size that are only moves: nabla nabla s = g s / L^2, the nine numbers X^M of the bent bulk; spot check
    rng = np.random.default_rng(2)
    et = np.diag([-1.] + [1] * 7 + [-1])
    v = rng.normal(size=9)
    v[8] = math.sqrt(1 + v[:8] @ et[:8, :8] @ v[:8])                                         # X.X = -1
    t = rng.normal(size=9)
    t += (t @ et @ v) * v                                                                    # along the bulk
    acc = (t @ et @ t) * v                                                                  
        # straight line: X'' = (t.t) X
    ok &= abs(acc @ et @ v + t @ et @ t) < 1e-9
    nine = 45 - 36
    return ok and nine == D + 1, "tie %s with both signs turned; weight^2 %s where blind is -12; energy %.0f; " \
        "numbers left %d" % (
        1 / k, w2, E0, nine)


def pv(d, stop="own"):
    """how far gravity's loops move the tie from long range up to a stop K: d(xi) in units of G K^(d-2).
    own: the stop goes with the field's own ruler (Percacci, Vacca, 1501.00888, eq. C.2, small field, no potential)
    fixed: a ruler from outside; the part of the two-mark waves added (own sum, eight only)"""
    cd = 1 / ((4 * math.pi) ** (d / 2) * math.gamma(d / 2 + 1))
    x = (d - 2) / 4 / (d - 1)
    y = 4 * cd * x ** 2 * (1 + (d - 1) * x) * 16 * math.pi / (d - 2) ** 2
    if stop == "fixed":
        b2 = 9 * 10 * 3 / 84                                                                 # their b2 per R (recalled)
        q = b2 / 4 - 27 * .05 / 28
        y += .5 * x * q * 16 * math.pi / (4 * math.pi) ** 4 / 6
    return y


def h12():
    """eq. C.2 against my own route: one operator, size taken out; and nought where the field is a mere ruler"""
    ok = True
    for d in (4, 6, 8):
        x = Q(d - 2, 4 * (d - 1))
        # K = 1 + 2(d-1)/(d-2) F'^2/F must vanish for F = -x f^2/2 (nothing but a ruler)
        ok &= 1 + Q(2 * (d - 1), d - 2) * x ** 2 / (-x / 2) == 0
        # C.2's last term to order f^2: -xi + xi^2 f^2 (2 + 2(d-1) xi)/((d-2) f0): done with fractions
        f0, u = Q(7), Q(1, 10 ** 9)
        f = f0 - x * u / 2
        N = (d - 2) * f * -x + 2 * x * x * u
        Dn = 2 * (d - 1) * x * x * u + (d - 2) * f
        want = x * x * (2 + 2 * (d - 1) * x) / ((d - 2) * f0) if "h12" not in MUT else x * x * 2 / ((d - 2) * f0)
        ok &= abs((N / Dn + x) / u - want) < Q(1, 10 ** 8)
    own, fix = pv(8), pv(8, "fixed")
    unit = 8 * math.pi / (4 * math.pi) ** 4                                                  # TIE's unit, weight^2 L^2
    MEMO["loop"] = own, fix
    ok &= 1.0e-6 < own < 1.1e-6 and 2e-5 < fix < 4e-5
    return ok, "stop at the grain: the tie at long range is LOWER by %.1e (its own ruler) to %.1e (an outside " \
    "ruler), 1 part in %.0f " \
        "to %.0f; TIE's sharpness is 1 in 730. TIE's owed number: %.2f to %.1f (estimate)" % (
            own, fix, 3 / 14 / own, 3 / 14 / fix, 56 * own / unit, 56 * fix / unit)


def h13():
    """why the number isn't a sum alone: in eight a term of its own has room at one loop"""
    fits = [r for r in range(0, 9) if 6 + 2 * r - 6 == 8]                                    # f^2 has 6, a bend 2, G8 -6
    odd = [r for r in range(0, 9) if 5 + 2 * r - 5 == 7] if "h13" not in MUT else [3]        # seven: f^2 5, G -5
    return fits == [4] and odd == [], "in eight G8 f^2 (bend)^4 fits at one loop, with a number that no sum " \
        "gives; in seven none"


def h14():
    """a direct touch of the heavy field on the tied one, at the grain's own strength: the leak it makes"""
    out = []
    for i, l in enumerate(ELL):
        for f in (1.5, 6):
            a = f * L5[i]
            l8 = (2 / 15 * a ** 3 * l * LP2) ** (1 / 6)
            for m in (1.9e12, 52e12):
                t = HB * C / (m * EV)
                out.append(12 / (8 * math.pi) * (t / l8) ** 2)
    lo, hi = min(out), max(out)
    if "h14" in MUT:
        lo = 1 / lo
    return 1e7 < lo < hi < 1e16, "leak x l = c x %.0e to %.0e for a touch c l8^4 (heavy)^2 (tied)^2: c under %.0e " \
    "to %.0e, or " \
        "the tie is lost at our plane (estimate)" % (lo, hi, .006 / lo, .006 / hi)


def h15():
    """what the tied field does feel: our plane's own stuff; thick walls that cross, a plain field each (as at 754)"""
    dense = [4 * math.pi * GN * 1e18 * l * l / 3 / C ** 2 for l in ELL]
    now = [4 * math.pi * GN * 2.7e-27 * l * l / 3 / C ** 2 for l in ELL]
    # thick crossing, each wall one plain field of its own: chi_i'^2 = 6 f_i''/(k O) must hang on y_i alone
    f2 = lambda y: 1 / math.cosh(y) ** 2
    O = lambda y, z: 1 + math.log(2 * math.cosh(y)) + math.log(2 * math.cosh(z))
    r = f2(.3) / O(.3, 0) - f2(.3) / O(.3, 2.)
    if "h15" in MUT:
        r = 0
    return dense[1] < 1e-18 and abs(r) > .05, "(energy)/(our plane's own) at the densest star %.0e; %.0e, today's " \
    "sky %.0e; %.0e; " \
        "thick walls of one plain field each: that field would have to know the other wall, so it isn't size " \
            "alone there" % (*dense, *now)


def h16():
    """the data once more: a cousin that fills five directions only pulls as 1/r^2 in the potential"""
    s = importlib.util.spec_from_file_location("g853", REC)
    g = importlib.util.module_from_spec(s)
    s.loader.exec_module(g)
    x, w = leggauss(28)
    lo, hi = math.log(1e-3), math.log(400)
    q = np.exp((x + 1) / 2 * (hi - lo) + lo)
    w = w / 2 * (hi - lo) * q
    b, e, _ = g.one(w @ g.wave(q))
    sea = g.within(b, e, .95)
    c, fw = g.wuhan(2)
    qq = np.geomspace(1e-6, 700, 6000)
    T = np.trapezoid(g.plates(qq), qq, axis=0) / c
    back = np.trapezoid(g.plates(qq) * np.exp(-.6 * qq)[:, None], qq, axis=0) / c
    lim = []
    for S in (T, T - (back if "h16" not in MUT else 0)):
        b2, s2 = g.four(S, fw)
        i = 1 / e ** 2 + 1 / s2 ** 2
        lim.append(g.within((b / e ** 2 + b2 / s2 ** 2) / i, i ** -.5, .95))
    um = [math.pi * 1e3 * v for v in (sea, *lim)]
    old = math.pi * 1e3 * 4.5e-4                                                            
        # READ hep-ph/0611223, table 1
    ok = 5 < um[0] < 12 and .8 < um[1] < 1.4 and 1.5 < um[2] < 3
    return ok, "out for l over, at 95: Seattle alone %.1f um; with Wuhan's four points %.1f; with its balancing " \
    "plates in %.1f. In " \
        "print since 2007: %.1f at 68" % (*um, old)


def h17():
    """pull in all eight, own sum"""
    out = []
    for i, f in ((0, 1.5), (1, 6)):
        a = f * L5[i]
        k = 5 * 4 * 3 * 2                                                                   
            # int O^-6 over the four outside
        zero = 16 * ELL[i] * a ** 3 / k
        r = 5e-5
        out.append(math.gamma(2.5) / (4 * math.pi ** 3.5 * r ** 5) * zero * 4 * math.pi * r)
    if "h17" in MUT:
        out[0] *= 100
    return abs(math.log10(out[0]) + 72.2) < .3 and abs(math.log10(out[1]) +
        62) < .3, "over gravity at 0.05 mm: %.0e; %.0e" % tuple(out)


TESTS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17]


def run():
    bad = 0
    for t in TESTS:
        t0 = time.time()
        ok, say = t()
        bad += not ok
        print("%-4s %-4s %4.1fs %s" % (t.__name__, "ok" if ok else "BAD", time.time() - t0, say))
    print("%d checks, %d bad" % (len(TESTS), bad))
    return bad


def mutants():
    left = []
    for t in TESTS:
        MUT.clear()
        MUT.add(t.__name__)
        try:
            ok = bool(t()[0])
        except Exception:
            ok = False
        if ok:
            left.append(t.__name__)
    MUT.clear()
    print("%d broken copies, %d caught%s" % (len(TESTS), len(TESTS) - len(left), "; NOT: " + " "
        "".join(left) if left else ""))
    return len(left)


def words():
    page = open(HERE + "CHECK-TIE-908.md", encoding="utf-8").read()
    lines = page.split("\n")
    long_ = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("| **In `")]
    print("lines", len(lines) - (lines[-1] == ""), "too long:", long_)
    bad = len(long_)
    where = {"TIE-908.md": HERE + "TIE-908.md", "TIEPRINT-908.md": HERE + "TIEPRINT-908.md"}
    for name, path in where.items():
        text = open(path, encoding="utf-8").read()
        row = [x for x in lines if x.startswith("| **In `%s`:**" % name)]
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", row[0]) if row else []
        new = text
        for old, neu in pairs:
            old, neu = old.replace("¦", "|"), neu.replace("¦", "|")
            n = text.count(old)
            if n > 1:           # in the record they are worked in: gone, or standing once
                bad += 1
                print(name, "stands", n, "times:", old[:80])
            new = new.replace(old, neu)
        m = new.split("For M, in plain words")[-1]
        cnt = len(re.findall(r"[A-Za-z0-9][\w'’./-]*", m))
        print(name, len(pairs), "changes; words for M:", cnt)
        for x in re.finditer(r"(?i)\b(at rest|static|still(?=[ ,.]).{0,20}|quiet|motionless|undisturbed)\b", new):
            print("   look:", new[max(0, x.start() - 50):x.end() + 20].replace("\n", " "))
    mine = page.split("For M, in plain words")[-1]
    print("my words for M:", len(re.findall(r"[A-Za-z0-9][\w'’./-]*", mine)))
    return bad


if __name__ == "__main__":
    sys.exit(bool(mutants() if "--mutants" in sys.argv else words() if "--words" in sys.argv else run()))
