#!/usr/bin/env python3
"""tie_908.py -- item 908 (1): what ties a weightless one-number field of eight directions to the bend by just 3/14.
Page: TIE-908.md.  Own code; only t18 reads the record's lemmas/gravity_853.py (two balances' data and torque model).

xi: the tie.  A field here obeys  box f = xi R f.  D: how many directions.  xi_c(D) = (D-2)/(4(D-1)): 3/14 in eight.
L: the bend of the empty bulk of eight, L^-2 = l^-2 + 3 a^-2.  O: 638's factor, 1 + |z|/l + (|w1|+|w2|+|w3|)/a.
exact:    whole numbers and fractions at random spots of random shapes (2-jets), or by whole-number linear algebra
computed: floating point.   estimate: says so.
Run: python3 tie_908.py [--selftest | --mutants]
"""
import importlib.util
import itertools
import math
import os
import random
import sys
import time
from fractions import Fraction as Q

sys.dont_write_bytecode = True
MUT = set()
REC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gravity_853.py")
LP, HC = 1.616255e-35, 1.97327e-16                                                           # m; GeV m
ELL = (0.667e-9, 10.607e-6)                                                                  # m, the record's pair
REACH = ((8.5e-27, 3.4e-26), (2.1e-25, 8.4e-25))                                            
    # m, a at 1.53 and 6 l5 (753)


def xc(D):
    return Q(D - 2, 4 * (D - 1))


# ---------------------------------------------------------------------------------------------- exact 2-jets at a spot
class J:
    """value, slopes, second slopes of a number field at one spot"""
    def __init__(s, v, d, h):
        s.v, s.d, s.h = v, d, h

    def __mul__(s, o):
        n = range(len(s.d))
        return J(s.v * o.v, [s.v * o.d[i] + s.d[i] * o.v for i in n],
                 [[s.v * o.h[i][j] + s.d[i] * o.d[j] + s.d[j] * o.d[i] + s.h[i][j] * o.v for j in n] for i in n])

    def __pow__(s, p):
        n = range(len(s.d))
        a, b = p * s.v ** (p - 1), p * (p - 1) * s.v ** (p - 2)
        return J(s.v ** p, [a * s.d[i] for i in n], [[a * s.h[i][j] + b * s.d[i] * s.d[j] for j in n] for i in n])


def rj(D, rng, v=None, k=3):
    h = [[Q(0)] * D for _ in range(D)]
    for i in range(D):
        for j in range(i, D):
            h[i][j] = h[j][i] = Q(rng.randint(-k, k))
    return J(Q(rng.randint(1, 4)) if v is None else Q(v), [Q(rng.randint(-k, k)) for _ in range(D)], h)


def metric(D, rng, flat=False):
    """a random shape, flat rulers at the spot itself (always possible), one time"""
    g = [[None] * D for _ in range(D)]
    for i in range(D):
        for j in range(i, D):
            v = 0 if i != j else (-1 if i == 0 else 1)
            z = J(Q(v), [Q(0)] * D, [[Q(0)] * D for _ in range(D)]) if flat else rj(D, rng, v, 2)
            g[i][j] = g[j][i] = z
    return g


def bend(g):
    """R, the Ricci bend R_ab, the connection and the inverse at the spot; g = (number) x flat there"""
    D = len(g)
    n = range(D)
    inv = [1 / g[i][i].v for i in n]                                                         # diagonal at the spot
    G = [[[None] * D for _ in n] for _ in n]                                                 # G[e][b][c], e lowered
    for e in n:
        for b in n:
            for c in range(b, D):
                G[e][b][c] = G[e][c][b] = (g[e][b].d[c] + g[e][c].d[b] - g[b][c].d[e]) / 2
    ric = [[Q(0)] * D for _ in n]
    for b in n:
        for d in range(b, D):
            s = Q(0)
            for a in n:
                r = (g[a][d].h[b][a] + g[b][a].h[a][d] - g[a][a].h[b][d] - g[b][d].h[a][a]) / 2
                r += sum(inv[e] * (G[e][b][a] * G[e][a][d] - G[e][b][d] * G[e][a][a]) for e in n)
                s += inv[a] * r
            ric[b][d] = ric[d][b] = s
    return sum(inv[a] * ric[a][a] for a in n), ric, G, inv


def hess(f, G, inv):
    n = range(len(inv))
    return [[f.h[a][b] - sum(inv[e] * G[e][a][b] * f.d[e] for e in n) for b in n] for a in n]


def box(f, G, inv):
    H = hess(f, G, inv)
    return sum(inv[a] * H[a][a] for a in range(len(inv)))


def times(g, w):
    return [[x * w for x in r] for r in g]


def t1():
    """the tie at which the size drops out of a field's law, for any shape at all and any size field"""
    rng, ok, out = random.Random(1), True, []
    for D in (3, 4, 5, 6, 7, 8):
        xi = xc(D) if "t1" not in MUT else Q(1, 6)
        for _ in range(2):
            g0, w, f = metric(D, rng), rj(D, rng), rj(D, rng)                                # O = w^2, so O^h is whole
            R0, _, G0, i0 = bend(g0)
            g = times(g0, w ** -4)
            R, _, G, inv = bend(g)
            F = (w ** (D - 2)) * f
            left = box(F, G, inv) - xi * R * F.v
            right = w.v ** (D + 2) * (box(f, G0, i0) - xi * R0 * f.v)
            ok &= left == right
            for bad in (Q(0), Q(1, 6), Q(3, 16), Q(3, 14)):
                if bad != xc(D):
                    ok &= box(F, G, inv) - bad * R * F.v != w.v ** (D + 2) * (box(f, G0, i0) - bad * R0 * f.v)
        out.append("%d: %s" % (D, xc(D)))
    return ok, "the size drops out at just one tie, any shape, any size field; " + ", ".join(out)


def t2():
    """gravity's law with the size taken out: g = p^(2/3) g', root(g) R = root(g') [p^2 R' - (14/3) p box' p]"""
    rng, ok = random.Random(2), True
    for D in (4, 8):
        for _ in range(2):
            m = 1 if D == 4 else 3                                                           # p = w^m
            g0, w = metric(D, rng), rj(D, rng)
            R0, _, G0, i0 = bend(g0)
            R = bend(times(g0, w ** 2))[0]
            p = w ** m
            k = Q(4 * (D - 1), D - 2) if "t2" not in MUT else Q(4)
            ok &= w.v ** D * R == p.v ** 2 * R0 - k * p.v * box(p, G0, i0)
    k = Q(14, 3)
    tie, sign = 1 / k, "+k (dp)^2 where a common field has minus"
    ok &= tie == Q(3, 14)
    return ok, "size x shape: p^2 R' + (14/3)(dp)^2 after one step by parts, so the tie is %s, exactly; sign: " \
        "%s" % (tie, sign)


def t3():
    """powers of the size field p, g = p^(2/3) g': what each push does; and which of them need a ruler"""
    P = lambda n: Q(n, 3)                                                                    # n directions of stuff
    have = {"the bulk's own pull": P(8), "a sheet's push": P(7), "a push on our plane alone": P(4), "a thing's "
        "weight": P(1)}
    ok = have["the bulk's own pull"] == Q(8, 3) and have["a sheet's push"] == Q(7, 3)
    # without a ruler a term over n directions needs total weight n; the field weighs 3 (it scales as O^3)
    w = 3 if "t3" not in MUT else 2
    ok &= all(w * q == n for q, n in zip(have.values(), (8, 7, 4, 1)))
    ok &= w * 2 + 2 == 8                                                                     # p^2 R and (dp)^2: fit
    ok &= w * 2 != 8 and w * 2 != 7                                                         
        # p^2 alone, a leak: need one
    return ok, "powers: " + ", ".join("%s "
        "%s" % (a, b) for a, b in have.items()) + "; light on our plane 0. All are just the " \
        "powers that need no ruler; p^2 alone (a weight) and p^2 on a sheet (a leak) do need one"


def t4():
    """the size about the bulk's own value: weight +8/L^2, and only nine numbers, all marks"""
    D, rng, ok = 8, random.Random(4), True
    # chart: g = flat / y^2 with y the last direction, L = 1; the nine: 1/y, x/y (7), (x.x + y^2)/y ... built as jets
    eta = [-1] + [1] * 7
    pt = [Q(rng.randint(-3, 3)) for _ in range(7)] + [Q(2)]
    c = lambda i: J(pt[i], [Q(int(j == i)) for j in range(D)], [[Q(0)] * D for _ in range(D)])
    y = c(7)
    iy = y ** -1
    sq = J(sum(eta[i] * pt[i] ** 2 for i in range(D)), [2 * eta[i] * pt[i] for i in range(D)],
           [[Q(2 * eta[i] * int(i == j)) for j in range(D)] for i in range(D)])
    nine = [iy] + [c(i) * iy for i in range(7)] + [sq * iy]
    g = times(metric(D, rng, True), iy ** 2)
    R, ric, G, inv = bend(g)
    ok &= R == -56 and all(ric[a][b] == -7 * g[a][b].v for a in range(D) for b in range(D))
    for X in nine:
        H = hess(X, G, inv)
        ok &= all(H[a][b] == g[a][b].v * X.v for a in range(D) for b in range(D))
        ok &= box(X, G, inv) == 8 * X.v
    rank = rk([[X.v] + X.d for X in nine])
    ok &= rank == 9 == 1 + D
    # linear law of the size with the bulk's pull in: box s - (3/14) R s + (4/7)(5/3) Lam s = 0, Lam = -21
    lam = Q(-21)
    m2 = Q(3, 14) * R - Q(4, 7) * Q(5, 3) * lam if "t4" not in MUT else Q(3, 14) * R
    ok &= m2 == 8
    # all 36 laws: -6 DDs - g box s = -14 g s, so DDs = g s: value and 8 slopes fix it
    ok &= -6 * 1 - 8 == -14
    return ok, "weight of the size about the bulk's value: %s/L^2 (the free field: -12); all 36 laws leave %d " \
    "numbers, the " \
        "nine places of the bent bulk: marks; 36 + 9 = 45" % (m2, rank)


def rk(M):
    M = [[Q(x) for x in r] for r in M]
    r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                q = M[i][c]
                M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def t5():
    """638's sheets: the spike of the bend against the field's own jump, one sheet and where sheets cross"""
    D, rng, ok = 8, random.Random(5), True
    zero = [[Q(0)] * D for _ in range(D)]
    base = J(Q(3), [Q(0)] * 4 + [Q(1), Q(1, 2), Q(1, 2), Q(1, 2)], zero)                    # O at a spot between sheets
    R0 = bend(times(metric(D, rng, True), base ** -2))[0]
    out = []
    for i, step in ((4, Q(1)), (5, Q(1, 2))):                                                # O'' = 2 step delta
        h = [r[:] for r in zero]
        h[i][i] = Q(1)
        R1 = bend(times(metric(D, rng, True), J(base.v, base.d, h) ** -2))[0]
        spike = (R1 - R0) * 2 * step                                                         # weight of the spike in R
        f = Q(5)
        phi = base.v ** 3 * f
        jump = 3 * base.v ** 2 * 2 * step * f                                                # jump of the slope of O^3 f
        tie = Q(3, 14) if "t5" not in MUT else Q(5, 28)
        ok &= base.v ** 2 * jump == tie * spike * phi                                        # box g has O^2 d^2
        ok &= spike == 28 * base.v * step
        out.append(str(spike / base.v / step))
    # crossing: a mixed second slope of O never enters R, and 638's O has none
    h = [r[:] for r in zero]
    h[4][5] = h[5][4] = Q(7)
    ok &= bend(times(metric(D, rng, True), J(base.v, base.d, h) ** -2))[0] == R0
    ok &= R0 == -56 * (1 + 3 * Q(1, 4))                                                      # between sheets -56/L^2
    return ok, "spike of R at a sheet: %s O/l; times 3/14 it is 6 O/l, just the field's own jump; crossings add " \
    "nothing" \
        % out[0]


def t6():
    """a plain weight -12/L^2 in place of the tie, spikes left out: each sheet draws the field to it and it runs away"""
    import numpy as np
    j = 6.0 if "t6" not in MUT else 0.0                                                      # missing jump, in f / l
    n, X = 4000, 6.0
    h = 2 * X / n
    d = np.full(n - 1, 2 / h ** 2)
    d[n // 2 - 1] -= j / h
    from scipy.linalg import eigh_tridiagonal
    e = eigh_tridiagonal(d, np.full(n - 2, -1 / h ** 2), select="i", select_range=(0, 0))[0][0]
    ok = abs(e + 9) < .1
    c = 2.998e8
    return ok, "lowest weight^2 at our plane %.2f/l^2 (exact -9): it grows e-fold in l/3c = %.1e; %.1e s, at the " \
    "walls " \
        "sooner. With the spikes in: none" % (e, ELL[0] / 3 / c, ELL[1] / 3 / c)


def t7():
    """the place of a sheet of p directions in an empty bent bulk of p + 1, its push fitting: swing in a closed
    round sky"""
    import sympy as sp
    r, v = sp.symbols("r v", positive=True)
    ok, out = True, []
    for p in (4, 5, 7, 8):
        lag = -(r ** (p - 1) * sp.sqrt(1 + r ** 2 - v ** 2 / (1 + r ** 2)) - r ** p)
        kin = sp.simplify(sp.diff(lag, v, 2).subs(v, 0))
        pot = sp.simplify(-lag.subs(v, 0))
        A = sp.limit(kin / r ** (p - 4), r, sp.oo)                                           # r'^2 A r^(p-4)/2
        B = sp.limit(pot / r ** (p - 2), r, sp.oo)
        s = sp.Rational(p - 2, 2)                                                            # f = r^s
        w2 = 2 * B * s ** 2 / A                                                              # its swing, squared
        R = (p - 1) * (p - 2) if "t7" not in MUT else p * (p - 1)
        ok &= w2 / R == sp.Rational(p - 2, 4 * (p - 1))
        out.append("%d: %s" % (p, w2 / R))
    return ok, "a sheet's place, as a wave on it, is tied to the sheet's own bend; by its directions " + ", ".join(out)


def t8():
    """two planes with gravity awake: a^2 R + 6 (da)^2 for each end of a room (t2 at D = 4); sign and pull of the gap"""
    def gap(out, above, below, x):
        """L = F R - 6 s (dx)^2, F = 1 - s x^2, x the stretch at n's plane; extra pull s x^2 / 3 on what is at rest"""
        s = Q(above - below) / Q(out + above)
        F, dF, K = 1 - s * x ** 2, -2 * s * x, 6 * s
        w = F * K / dF ** 2                                                                  # Brans and Dicke's number
        return s, 1 / (2 * w + 3)
    k = Q(1, 6) if "t8" not in MUT else Q(3, 14)
    ok = 1 / Q(4 * 3, 2) == k                                                                # -6 (dx)^2 - x^2 R: tie 1/6
    s, pull = gap(Q(3), Q(3), Q(1), Q(5, 7))
    ok &= s == Q(1, 3) and pull == s * Q(25, 49) / 3
    s2, p2 = gap(Q(1), Q(1), Q(1, 3), Q(1, 2))
    ok &= p2 == Q(1, 36)
    ok &= gap(Q(1), Q(1), Q(2), Q(1, 2))[0] < 0                                             
        # push below nought: wrong sign
    return ok, "the gap's wave: tie %s, of our four; good sign just when n's push is above nought; pull s x^2/3: at " \
    "x^2 = 1/2 " \
        "with a push like ours 1/18 of gravity" % k


def t9():
    """a law without a ruler: what it lets stand, and what it doesn't forbid"""
    rng, ok = random.Random(9), True
    D = 8
    # (i) an angle t beside the size x: x^2 (dt)^2 keeps when g -> O^-2 g, x -> O^3 x, t -> t; it has no tie at all
    g0, w, x, t = metric(D, rng, True), rj(D, rng), rj(D, rng), rj(D, rng)
    g = times(g0, w ** -2)
    inv0, inv = bend(g0)[3], bend(g)[3]
    X = (w ** 3) * x
    a = sum(inv0[i] * t.d[i] ** 2 for i in range(D)) * x.v ** 2
    b = sum(inv[i] * t.d[i] ** 2 for i in range(D)) * X.v ** 2 * w.v ** -8                   # root(g) = O^-8
    ok &= a == b
    # (ii) a mixed push x^(8/3) (1 + f p^2/x^2): weight of p in the empty bulk, L^2 m^2 = -12 - 9 f
    lam, xi = Q(-21), Q(3, 14)
    m2 = lambda f: xi * Q(8, 3) * lam + 2 * f * xi * lam
    ok &= m2(0) == -12 and m2(1) == -21
    one = Q(-4, 3) if "t9" not in MUT else Q(0)                                             
        # (x^2 - p^2)^(4/3) to 2nd order
    ok &= m2(one) == 0
    edge = (Q(-49, 4) + 12) / -9
    ok &= edge == Q(1, 36)
    # (iii) a common one-number field alone, no size field: strength of gravity 1/(16 pi G) = -(3/28) p^2
    alone = -xi / 2
    ok &= alone < 0
    return ok, "without a ruler: a field with a size of its own 3/14, an angle 0; a mixed push p^2 x^(2/3) is " \
    "allowed and " \
        "makes its weight^2 anything, -12 - 9 f; if size and field are alike it is 0. One field alone: gravity %s " \
        "p^2, " \
        "it pushes" % alone


def zeta0(d):
    """zeta(0) of the weightless tied field on a round sphere of d directions: levels (n + (d-1)/2)^2 - 1/4"""
    # count of a level as a polynomial in m = n + (d-1)/2; then sum over m by Bernoulli's polynomials
    import sympy as sp
    m = sp.symbols("m")
    n = m - sp.Rational(d - 1, 2)
    deg = sp.expand((2 * n + d - 1) * sp.prod([n + i for i in range(1, d - 1)]) / sp.factorial(d -
        1)) if d > 2 else 2 * m
    c = sp.Poly(sp.expand(deg), m)
    # sum deg (m^2 - 1/4)^-s at s = 0: expand; the k-th term brings (1/4)^k s(s+1).../k! zeta_H(2s + 2k - j)
    start = sp.Rational(d - 1, 2)
    tot = 0
    for (j,), q in c.terms():
        H = -sp.bernoulli(j + 1, start) / (j + 1)
        tot += q * H
        if j % 2:                                                                            # pole at 2k - j = 1
            k = (j + 1) // 2
            tot += q * sp.Rational(1, 4) ** k / k / 2
    return sp.nsimplify(tot)


def t10():
    """what quantum sums do: a number in even counts of directions, none in odd; how big in 638's bulk"""
    import sympy as sp
    z = {d: zeta0(d) for d in (2, 4, 6, 8, 3, 5, 7)}
    want = {2: Q(-1, 3) * -1, 4: Q(1, 90), 6: Q(1, 756), 8: Q(23, 113400)}
    ok = all(abs(z[d]) == abs(sp.Rational(want[d].numerator, want[d].denominator)) for d in (4, 6, 8))
    ok &= all(z[d] == 0 for d in (3, 5, 7))
    vol = 32 * math.pi ** 4 / 105
    out = []
    for u in (1.0, 2.0):                                                                    
        # L in the bulk's grains (902)
        trace = 23 / 113400 / vol                                                            # hbar c / L^8
        law = 8 * 21 / (8 * math.pi) * u ** 6 if "t10" not in MUT else 8 * 21 / (8 * math.pi) / u ** 6
        out.append(trace / law)
    ok &= out[0] < 1e-5 and out[1] < out[0]
    loop = [8 * math.pi / (4 * math.pi) ** 4 / u ** 6 for u in (1.0, 2.0)]
    return ok, "left-over trace of the free field: 23/113400 in eight, 1/90 in four, 0 in 3, 5, 7; beside the " \
    "bulk's own pull " \
        "%.0e to %.0e. One loop of gravity moves the weight^2 by some %.0e to %.0e/L^2 times a number (estimate)" % (
            out[0], out[1], loop[0], loop[1])


def t11():
    """no rest weight at any spot: trace of the field's energy and push, 7 (xi - 3/14) box(f^2), on its own law"""
    rng, ok = random.Random(11), True
    for D in (4, 8):
        for xi in (xc(D), Q(0), Q(1, 6), Q(3, 16)):
            g, f = metric(D, rng), rj(D, rng)
            R, ric, G, inv = bend(g)
            f.h[1][1] += xi * R * f.v - box(f, G, inv)                                       # now box f = xi R f
            f2 = f * f
            H, B = hess(f2, G, inv), box(f2, G, inv)
            dd = sum(inv[a] * f.d[a] ** 2 for a in range(D))
            T = [[f.d[a] * f.d[b] - g[a][b].v * dd / 2 + xi * (f2.v * (ric[a][b] - g[a][b].v * R / 2) + g[a][b].v * B
                  - H[a][b]) for b in range(D)] for a in range(D)]
            tr = sum(inv[a] * T[a][a] for a in range(D))
            c = xc(D) if "t11" not in MUT else Q(0)
            ok &= tr == (D - 1) * (xi - c) * B
            ok &= (tr == 0) == (xi == xc(D))
    light = Q(4 - 8, 4)                                                                      # plain light: (4 - D)/4 F^2
    ok &= light == -1
    return ok, "trace = 7 (xi - 3/14) box(f^2): nought in every motion at just 3/14 (four: 3, 1/6). Plain light in " \
    "eight: " \
        "%s F^2, not nought; a weightless hand: nought" % light


def gam():
    """whole-number gamma matrices of eight directions (one time), 16 x 16"""
    import numpy as np
    s1, s3 = np.array([[0, 1], [1, 0]]), np.array([[1, 0], [0, -1]])
    s2 = np.array([[0, -1j], [1j, 0]])
    I, out = np.eye(2), []
    for k in range(4):
        for s in (s1, s2):
            m = np.eye(1)
            for q in range(4):
                m = np.kron(m, s3 if q < k else s if q == k else I)
            out.append(m)
    out[0] = 1j * out[0]                                                                     # squares to -1: time
    return out


def t12():
    """the weightless hand and the field: the bulk's own half-turn frames trade one for the other, sheets in"""
    import numpy as np
    g, rng, ok = gam(), np.random.default_rng(12), True
    eta = np.diag([-1.0] + [1.0] * 7)
    for a in range(8):
        for b in range(8):
            ok &= np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * eta[a, b] * np.eye(16))
    up = [eta[a, a] * g[a] for a in range(8)]                                                # gamma^a
    x = rng.integers(-3, 4, 8).astype(float)
    f, d = 2.0, rng.integers(-3, 4, 8).astype(float)
    h = rng.integers(-3, 4, (8, 8)).astype(float)
    h = h + h.T
    h[1, 1] -= np.trace(eta @ h)                                                             # box f = 0
    e0, e1 = rng.integers(-3, 4, 16) + 0j, rng.integers(-3, 4, 16) + 0j
    k = 6.0 if "t12" not in MUT else 3.0
    xs = sum(x[a] * g[a] for a in range(8))
    # psi = (gamma.df)(e0 + x.gamma e1) + k f e1; its own law: gamma^b d_b psi
    law = sum(up[b] @ up[a] * h[a, b] for a in range(8) for b in range(8)) @ (e0 + xs @ e1)
    law = law + sum(up[b] @ up[a] * d[a] @ g[b] for a in range(8) for b in range(8)) @ e1
    law = law + k * sum(up[b] * d[b] for b in range(8)) @ e1
    ok &= np.abs(law).max() < 1e-9
    # back: a frame times the hand obeys the field's law; its weight in the empty bulk of D: D/4 - D(D-1)/4
    ok &= all(Q(D, 4) - Q(D * (D - 1), 4) == xc(D) * -D * (D - 1) for D in range(3, 12))
    # a hand of weight c (in 1/L) hands on c^2 +- c - D(D-2)/4: in five c^2 +- c - 15/4, as in print (recalled)
    part = lambda D, c, s: Q(D, 4) - Q(D * (D - 1), 4) + c * c + s * c
    ok &= part(5, Q(0), 1) == Q(-15, 4) and part(8, Q(0), 1) == -12 and part(8, Q(1, 2), -1) < -12
    return ok, "field -> hand by 16 + 16 frames, and back, with every sheet in; in the empty bulk of D a hand of " \
    "weight c/L " \
        "hands on weight^2 c^2 +- c - D(D-2)/4: with c = 0 just the tie (D-2)/(4(D-1)); in eight -12"


def t13():
    """does the tie run?  One loop, the one push without a ruler f^(8/3) (six: f^3, four: f^4)"""
    ok = True
    # the heat sum's fourth term, V^4/24 + V V'^2/12 + V''^2/120, tried on V = -2/cosh^2, whose sum is known in full
    I = lambda n, m: sum(Q((-1) ** i * math.comb(n, i) * 2, 2 * (i + m) + 1) for i in range(n + 1))  
        # int (1-u^2)^n u^2m
    v4, vv, v2 = 16 * I(3, 0), -32 * I(2, 1), 16 * (Q(2) - Q(14, 3) + 6 - Q(18, 7))
    ok &= v4 / 24 + vv / 12 + v2 / 120 == Q(4 * 8, 105)
    out = []
    # U = c f^(4/(D-2)): c^3 [A (df)^2 + B (xi - 1/6) R f^2]; fixed where B (xi - 1/6)/A = xi
    for D, A, B in ((6, Q(1, 12), Q(1, 2)), (8, Q(1, 12) * Q(4, 9), Q(1, 6))):
        s = Q(1, 6) if "t13" not in MUT else Q(1, 5)
        fix = B * s / (B - A)
        ok &= fix == xc(D)
        out.append("%d: %s" % (D, fix))
    ok &= xc(4) == Q(1, 6)
    slope = 2 * (Q(1, 6) - Q(1, 27))                                                        
        # d ln(xi - 3/14)/d ln mu, c^3/(4pi)^4
    ok &= slope == Q(7, 27)
    g1 = float(slope) / (4 * math.pi) ** 4
    keep = math.exp(-float(slope) * math.log(2.0))
    return ok, "one tie stays put, " + ", ".join(out) + "; it draws the others in at long range, %.0e an e-fold at " \
    "c = 1, 0.26 at " \
        "most; from the grain to the bend (a factor 1 to 2) %.2f of a miss is left even then. Without that " \
            "push: no run" % (
            g1, keep)


def t14():
    """ten flat directions: the bulk of eight with a round sheet as bent as itself"""
    ok, R = True, Q(-56 + 2)
    s = xc(10) if "t14" not in MUT else xc(8)
    ok &= s * R == -12
    for j in range(6):
        ok &= (4 + j) * (4 + j - 7) == xc(10) * R + j * (j + 1)                              # DEFINE16: from 4 + j
    # flat ten: r^j Y_j is smooth at r = 0; read by rulers that grow as r it falls as r^(4 + j): the 4, not the 3
    ok &= all(j * (j - 1) + 2 * j - j * (j + 1) == 0 for j in range(6))
    # held by a pole's lines B through the sheet and a pull: -B/8 + P = -7, 7B/8 + P = 1
    B = Q(8)
    P = -7 + B / 8
    ok &= Q(7, 8) * B + P == 1 and 4 * P == -24
    off = xc(10) - xc(8)                                                                    
        # 638's spikes feel ten's tie
    ok &= off == Q(1, 126)
    return ok, "tie 2/9 in ten is just 3/14 in eight for what is alike round the sheet; the rest starts at 4 + j, " \
    "2j + 1 " \
        "times, as in the ladder; smooth in the middle picks the 4. It takes lines, 8/L^2, and a pull, -24/L^2; at " \
        "638's " \
        "spikes it is %s off" % off


def t15():
    """649's balance (its formula, READ in LEAK-649.md, 2): what a truly tied field adds to it in five"""
    F = lambda M, b: (16 * M ** 2 - 64 * M * b ** 2 + 128 * M * b + 24 * M + 32 * b ** 4 - 192 * b ** 3 + 192 * b ** 2
                      + 48 * b + 27) / 128
    b = Q(3, 2) if "t15" not in MUT else Q(2)
    tied = F(Q(-15, 4), b)
    own = F(-2.6948, 2.4882)
    ok = tied == 0 and abs(own + 135 / 128) < 2e-3
    return ok, "tied by 3/16 it adds %s, exactly; 649's own field %.4f against gravity's %.4f; its weight^2 -2.69 " \
    "is a tie of " \
        "%.3f, not %.4f" % (tied, own, 135 / 128, 2.6948 / 20, 3 / 16)


def t16():
    """how sharp must the tie be?  A miss e of the tie, between two skies one l apart, 638's sheets in"""
    import numpy as np
    n = 1200
    u = (np.arange(n) + .5) / n
    c, p = np.meshgrid(u, u * math.pi / 2, indexing="ij")                                    # one eighth of the ball
    q = np.sqrt(1 - c ** 2)
    S = c + q * (np.cos(p) + np.sin(p))
    s2 = float((S ** -2).mean())
    line = float((1 / (np.cos(u * math.pi / 2) + np.sin(u * math.pi / 2))).mean()) / 2       # spikes: <delta/S>
    v = 28 * 3 * line - 56 * 3 * s2                                                          # w^2 V for e = 1
    if "t16" in MUT:
        v = 28 * 3 * line
    ok = abs(line - math.sqrt(2) * math.log(1 + math.sqrt(2)) / math.pi) < 1e-5 and v < 0
    logs = [math.log(ELL[0] / REACH[0][0]), math.log(ELL[1] / REACH[1][1])]
    one = [1 / (2 * abs(v) * x) for x in logs]                                              
        # a miss that changes it e-fold
    edge = Q(49, 4) / 56
    ok &= edge == Q(7, 32) and edge / Q(3, 14) == Q(49, 48)
    lp = [8 * math.pi / (4 * math.pi) ** 4 / w ** 6 / 56 * 2 * abs(v) * 45 for w in (1.0, 2.0)]
    late = 1 / (4 * abs(v))                                                                 
        # the even wave alone falls in here
    rule = [x * math.log(2) / 45 for x in lp]                                               
        # the walls' part keeps the boost
    ok &= 1 / 224 < late < .01
    return ok, "a miss e changes what crosses by 2 e x %.1f x ln(gap/a) = %.0f; %.0f e at one l; e-fold for %.1e, 1 " \
    "part in " \
        "%.0f of the tie. All runs away over 7/32 in the empty bulk, 1 in 48 above; with sheets at the latest 1 in " \
        "%.0f. " \
        "Gravity's loop: %.0e to %.0e of what crosses, %.0e to %.0e of the rule (estimate)" % (
            abs(v), 2 * abs(v) * logs[0], 2 * abs(v) * logs[1], one[0], 3 / 14 / one[0], 3 / 14 / late, *lp, *rule)


def t17():
    """a bulk that is all motion: what the tied field still doesn't feel, and how far its rule is off"""
    rng, ok = random.Random(17), True
    # any sky q(x), any O(x, z, w), moving at will: the field sees q x flat four, neither plane nor walls
    D = 8
    g0 = metric(D, rng, True)
    sky = metric(4, rng)
    for i in range(4):
        for j in range(4):
            e = sky[i][j]
            pad = lambda r: r + [Q(0)] * 4
            g0[i][j] = J(e.v, pad(e.d), [pad(r) for r in e.h] + [[Q(0)] * D for _ in range(4)])
    w, f = rj(D, rng), rj(D, rng)
    R0, _, G0, i0 = bend(g0)
    g = times(g0, w ** -2)
    R, _, G, inv = bend(g)
    F = (w ** 3) * f
    xi = Q(3, 14) if "t17" not in MUT else Q(1, 8)
    ok &= box(F, G, inv) - xi * R * F.v == w.v ** 5 * (box(f, G0, i0) - xi * R0 * f.v)
    ok &= xi * 42 == 9                                                                      
        # closed round sky: swings at 3, any size
    H = 1.37e26
    grow = [(x / H) ** 2 for x in ELL]
    unrest = [(LP / x) ** 2 for x in ELL]                                                    # (l5/l)^3 = (l_P/l)^2
    return ok, "exact for any sky and any moving size; what our sky's growth spoils at one l: (l H/c)^2 = %.0e; " \
    "%.0e; gravity's " \
        "own unrest: (l_P/l)^2 = %.0e; %.0e (estimate)" % (grow[0], grow[1], unrest[0], unrest[1])


def rec():
    s = importlib.util.spec_from_file_location("g853", REC)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    m.MEMO.clear()
    return m


def t18():
    """a second pull from data already taken: the field in all eight, r^-5; one that fills five only, r^-2"""
    import numpy as np
    g = rec()
    m, S = g.grid()
    c, fw = g.wuhan(2)
    out, ok, lim = [], True, {}
    for n in (1, 2, 4):                                                                      # (1 mm / r)^n of Newton
        w = m ** (n - 1) / math.gamma(n)
        b, s, _ = g.one(np.trapezoid(w[:, None] * S, m, axis=0))
        q = np.geomspace(1e-5, 700, 6000)
        T = np.trapezoid((q ** (n - 1) / math.gamma(n))[:, None] * g.plates(q), q, axis=0) / c
        b2, s2 = g.four(T, fw)
        i = 1 / s ** 2 + 1 / s2 ** 2
        bb, ss = (b / s ** 2 + b2 / s2 ** 2) / i, i ** -.5
        lim[n] = g.within(bb, ss, .95 if "t18" not in MUT else .05)
        out.append("n %d: %.1e +- %.1e; %.1e +- %.1e; 95: %.1e" % (n, b, s, b2, s2, lim[n]))
    ok &= 1e-4 < lim[2] < 4e-4 and lim[4] < lim[2] < lim[1]
    five = [lim[1] * 1e-3 * math.pi / x for x in ELL]                                       
        # strength over gravity's in five
    vol = [2 * ELL[i] * REACH[i][k] ** 3 / 15 for i, k in ((0, 0), (1, 1))]                  # G8/G4, m^4
    om6 = 16 * math.pi ** 3 / 15
    eight = [4 * math.pi * v / (5 * om6) / (5e-5) ** 4 for v in vol]                         # extra pull at 0.05 mm
    may = [lim[4] * 1e-12 * 5 * om6 / (4 * math.pi * v) for v in vol]
    return ok, "; ".join(out) + ".  In all eight, as strong as gravity there: %.0e; %.0e of Newton at 0.05 mm, may " \
    "be %.0e; %.0e " \
        "times stronger.  In five only: at most %.2g; %.2g of gravity's strength there" % (*eight, *may, *five)


def t19():
    """the moves of the tied field with the sheets in: 45, and in them every room's own 36"""
    n = 10                                                                                   # two times, eight places
    eta = [-1, -1] + [1] * 8                                                                
        # 0: time, 1 and 9: the null pair
    pairs = list(itertools.combinations(range(n), 2))

    def moved(V):
        """rows: what each of the 45 turns does to the arrow V"""
        rows = []
        for a, b in pairs:
            r = [Q(0)] * n
            r[a] += eta[b] * V[b]
            r[b] -= eta[a] * V[a]
            rows.append(r)
        return rows

    def keep(Vs):
        M = [sum(rs, []) for rs in zip(*[moved(V) for V in Vs])]                             # 45 rows
        return len(pairs) - rk(M), M
    walls = []
    for s in itertools.product((1, -1), repeat=4):                                          
        # O = 1 + s.w: V = null + sum
        V = [Q(0)] * n
        V[1] = V[9] = Q(1, 2)
        for i, e in enumerate(s):
            V[4 + i] = Q(e, 1 if i == 0 else 3)
        walls.append(V)
    one, M0 = keep(walls[:1])
    three = keep([V for V in walls if V[4] > 0])[0]
    allw = keep(walls)[0]
    if "t19" in MUT:
        allw = keep(walls[:2])[0]
    ok = (one, three, allw) == (36, 15, 10)
    # do the rooms' 36s together make all 45?  span of the null spaces
    sp = []
    for V in (walls[0], walls[1], walls[5]):
        sp += null(moved(V))
    ok &= rk(sp) == 45
    # the least states: flat eight's one wave = the 3 and the 4 of the bent bulk
    dim = lambda d, j: math.comb(j + d - 1, d - 1) - (math.comb(j + d - 3, d - 1) if j > 1 else 0)
    for N in range(8):
        three_ = sum(dim(7, j) for j in range(N, -1, -2))
        four_ = sum(dim(7, j) for j in range(N - 1, -1, -2))
        ok &= three_ + four_ == dim(8, N)
    return ok, "45 moves, all sheets in; one room's own %d, with three walls %d, with our plane %d; any three " \
    "rooms' 36s span 45. " \
        "Its states are the 3 and the 4 together: the sixteen's least kind (4) is the half that is nought at " \
            "the edge" % (
            one, three, allw)


def null(rows):
    """all combinations of the rows that give nought (rows: 45 x n)"""
    m, n = len(rows), len(rows[0])
    M = [[rows[i][k] for i in range(m)] for k in range(n)]                                   # n x 45
    r, piv = 0, []
    for c in range(m):
        p = next((i for i in range(r, n) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] != 0:
                q = M[i][c]
                M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    out = []
    for f in range(m):
        if f in piv:
            continue
        v = [Q(0)] * m
        v[f] = Q(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        out.append(v)
    return out


def t20():
    """nothing left behind the front: which ties leave no tail in an empty bulk, and which pass a sheet unturned"""
    # tail of a one-number wave in the empty bulk of eight ~ the third slope of P_(nu-1/2): none for nu = 1/2, 3/2, 5/2
    ties = [(Q(49, 4) - Q(k, 2) ** 2) / 56 for k in (1, 3, 5, 7)]
    ok = ties == [Q(3, 14), Q(5, 28), Q(3, 28), Q(0)]
    from scipy.special import hankel1

    def back(xi, k=1.0):
        """share thrown back by one sheet (bends l on both sides, l = 1), tie on the spike too"""
        e = xi - 3 / 14
        nu = math.sqrt(49 / 4 - 56 * xi)
        h = lambda z: math.sqrt(z) * hankel1(nu, k * z)
        d = (h(1 + 1e-5) - h(1 - 1e-5)) / 2e-5 / h(1)                                        # slope of what runs off
        lam = d - 14 * e                                                                     # half of the spike 28 e
        f = d.conjugate() - 14 * e
        even, odd = -(f / lam) * (h(1).conjugate() / h(1)), -(h(1).conjugate() / h(1))
        return abs((even + odd) / 2) ** 2
    r = [max(back(float(x) if "t20" not in MUT else 3 / 14, k) for k in (.5, 2.0)) for x in ties]
    ok &= r[0] < 1e-8 and min(r[1:]) > 1e-3
    return ok, "no tail in the empty bulk for " + ", ".join(str(x) for x in
        ties[:3]) + "; with one sheet in, thrown back at " \
        "waves of 2 l and l/2, the most: " + ", ".join("%.2g" % x for x in
            r) + " (the last: no tie). Only 3/14 goes through whole"


ALL = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20]


def main():
    t0, only = time.time(), [a for a in sys.argv[1:] if a.startswith("t")]
    checks = [f for f in ALL if not only or f.__name__ in only]
    if "--mutants" in sys.argv:
        caught = 0
        for f in checks:
            MUT.clear()
            MUT.add(f.__name__)
            try:
                good = bool(f()[0])
            except Exception:
                good = False
            caught += not good
            print("%-4s %s" % (f.__name__, "caught" if not good else "NOT CAUGHT"))
        print("%d of %d broken copies caught, %.0f s" % (caught, len(checks), time.time() - t0))
        return caught != len(checks)
    bad = 0
    for f in checks:
        ok, msg = f()
        bad += not ok
        print("%-4s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", msg if "--selftest" not in sys.argv else ""))
    print("%d of %d hold, %.0f s" % (len(checks) - bad, len(checks), time.time() - t0))
    return bad != 0


if __name__ == "__main__":
    sys.exit(main())
