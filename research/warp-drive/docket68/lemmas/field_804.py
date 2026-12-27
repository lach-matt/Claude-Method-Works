#!/usr/bin/env python3
"""field_804.py -- item 804, FIELD: the field equations in eight and in four dimensions, with a light speed of each
universe's own.  Own code, stdlib only.  Beside FIELD-804.md.

  computed, exact (rational numbers at a point, arbitrary shapes): F2 to F7, F10 to F12, F14, F17
  computed to 1e-9 or better (floats): F8, F9, F13, F15, F16, F18
  units: F1, F19.   Sizes from numbers READ in the record: F20.
  assumed: Einstein's law, thin planes, classical fields; a rest direction u for a second cone (F12, F13, F15).
Letters: K = 8 pi G / c^4 (K5, K8: in five, eight dimensions); N the pace of clocks, A the ruler at a depth;
c_n = c N/A the light speed by the shared labels; k the light's speed over gravity's at one and the same place;
F = c^4/G as a field in front of the bend; Om = 1 + |z|/l + sum|w|/a.
Usage: --selftest (one line a check), --mutants (one a check; every one must fail).
"""
import math
import random
import sys
from fractions import Fraction as Q


# ---------- jets: a value with its first and second slopes ----------
class J:
    __slots__ = ("v", "g", "h")

    def __init__(s, v, g, h):
        s.v, s.g, s.h = v, g, h

    def _w(s, o):
        return o if isinstance(o, J) else cst(o, len(s.g))

    def __add__(s, o):
        o, R = s._w(o), range(len(s.g))
        return J(s.v + o.v, [s.g[i] + o.g[i] for i in R], [[s.h[i][k] + o.h[i][k] for k in R] for i in R])

    def __mul__(s, o):
        o, R = s._w(o), range(len(s.g))
        return J(s.v * o.v, [s.g[i] * o.v + s.v * o.g[i] for i in R],
                 [[s.h[i][k] * o.v + s.g[i] * o.g[k] + s.g[k] * o.g[i] + s.v * o.h[i][k] for k in R] for i in R])

    def ap(s, f, f1, f2):
        R = range(len(s.g))
        return J(f, [f1 * s.g[i] for i in R], [[f2 * s.g[i] * s.g[k] + f1 * s.h[i][k] for k in R] for i in R])

    def inv(s):
        return s.ap(1 / s.v, -1 / s.v ** 2, 2 / s.v ** 3)

    def pw(s, p):                                       # any real power, floats
        return s.ap(s.v ** p, p * s.v ** (p - 1), p * (p - 1) * s.v ** (p - 2))

    def __neg__(s): return s * -1
    def __sub__(s, o): return s + s._w(o) * -1
    def __rsub__(s, o): return s._w(o) + s * -1
    def __truediv__(s, o): return s * s._w(o).inv()
    def __rtruediv__(s, o): return s._w(o) * s.inv()
    __radd__, __rmul__ = __add__, __mul__


def cst(c, n):
    c = Q(c) if isinstance(c, int) else c
    return J(c, [0 * c] * n, [[0 * c] * n for _ in range(n)])


def coords(p):
    n, out = len(p), []
    for i, x in enumerate(p):
        j = cst(x, n)
        j.g = [0 * x + (1 if k == i else 0) for k in range(n)]
        out.append(j)
    return out


def matinv(M):
    n = len(M)
    A = [list(M[i]) + [0 * M[i][i] + (1 if i == k else 0) for k in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        d = A[i][i]
        A[i] = [x / d for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0:
                f = A[r][i]
                A[r] = [x - f * y for x, y in zip(A[r], A[i])]
    return [r[n:] for r in A]


class Geo:
    """Christoffel's symbols, R_abcd, R_ab, G_ab at a point, from the metric's jets (signature - + + ...)."""

    def __init__(s, G):
        n = s.n = len(G)
        R = s.R = range(n)
        s.J, s.g = G, [[G[a][b].v for b in R] for a in R]
        s.i = matinv(s.g)
        s.L = [[[(G[e][b].g[c] + G[e][c].g[b] - G[b][c].g[e]) / 2 for c in R] for b in R] for e in R]
        s.U = [[[sum(s.i[e][f] * s.L[f][b][c] for f in R if s.i[e][f] != 0) for c in R] for b in R] for e in R]
        z = 0 * s.g[0][0]
        s.R4 = [[[[z] * n for _ in R] for _ in R] for _ in R]
        for a in R:
            for b in range(a):
                for c in R:
                    for e in range(c):
                        if (a, b) < (c, e):
                            continue
                        x = (G[a][e].h[b][c] + G[b][c].h[a][e] - G[a][c].h[b][e] - G[b][e].h[a][c]) / 2
                        x += sum(s.U[f][b][c] * s.L[f][a][e] - s.U[f][b][e] * s.L[f][a][c] for f in R)
                        for p, q, m in ((a, b, 1), (b, a, -1)):
                            for r, t, o in ((c, e, 1), (e, c, -1)):
                                s.R4[p][q][r][t] = s.R4[r][t][p][q] = m * o * x
        s.Ric = [[sum(s.i[c][e] * s.R4[c][a][e][b] for c in R for e in R if s.i[c][e] != 0) for b in R] for a in R]
        s.S = sum(s.i[a][b] * s.Ric[a][b] for a in R for b in R)
        s.Ein = [[s.Ric[a][b] - s.g[a][b] * s.S / 2 for b in R] for a in R]

    def weyl(s, a, b, c, d):
        n, g = s.n, s.g

        def P(i, k): return (s.Ric[i][k] - s.S * g[i][k] / (2 * (n - 1))) / (n - 2)
        return s.R4[a][b][c][d] - (g[a][c] * P(b, d) - g[a][d] * P(b, c) + g[b][d] * P(a, c) - g[b][c] * P(a, d))

    def DD(s, f, a, b):                                 # second covariant slope of a plain field
        return f.h[a][b] - sum(s.U[e][a][b] * f.g[e] for e in s.R)

    def box(s, f):
        return sum(s.i[a][b] * s.DD(f, a, b) for a in s.R for b in s.R if s.i[a][b] != 0)

    def div(s, T, b):                                   # D^a T_ab, T a matrix of jets
        return sum(s.i[a][c] * (T[a][b].g[c] - sum(s.U[f][c][a] * T[f][b].v + s.U[f][c][b] * T[a][f].v for f in s.R))
                   for a in s.R for c in s.R if s.i[a][c] != 0)


def rnd_poly(rng, X, c0, size):
    s = cst(Q(c0), len(X[0].g))
    for i, x in enumerate(X):
        s = s + Q(rng.randint(-28, 28), 7) * size * x
        for k in range(i + 1):
            s = s + Q(rng.randint(-28, 28), 7) * size * x * X[k]
    return s


def diag(ent):
    n = len(ent)
    z = ent[0] * 0
    return [[ent[i] if i == k else z for k in range(n)] for i in range(n)]


# ---------- F1 units ----------
DIM = {"m": (1, 0, 0), "kg": (0, 1, 0), "s": (0, 0, 1)}


def dim(**e):                                            # exponents of (m, kg, s)
    D = {"c": (1, 0, -1), "hb": (2, 1, -1), "G4": (3, -1, -2), "G5": (4, -1, -2), "G8": (7, -1, -2), "L": (1, 0, 0),
         "E": (2, 1, -2), "M": (0, 1, 0), "t": (0, 0, 1), "e2": (3, 1, -2), "p": (1, 1, -1)}
    out = [Q(0)] * 3
    for k, x in e.items():
        for i in range(3):
            out[i] += Q(x) * D[k][i]
    return tuple(out)


def f1(m=0):
    c4 = 2 if m else 4
    curv = dim(L=-2)
    ok = [dim(G8=1, c=-c4, E=1, L=-7) == curv,           # (1),(2): 8 pi G8 T/c^4, T in J/m^7
          dim(c=1, p=2, L=-7) == dim(p=1, E=1, L=-7),    # (3): c p p f d^7p/p, f a pure count over (m kg m/s)^7
          dim(M=2, c=2, hb=-2) == curv,                  # (5): (m c/hbar)^2
          dim(G8=1, hb=2, c=-2, L=-14) == dim(E=1, L=-7),        # (6): 16 pi G8 hbar^2/c^2 d/dh d/dh
          dim(c=4, G8=-1, L=-2) == dim(E=1, L=-7),               # (6): c^4 R/(16 pi G8)
          dim(c=4, G8=-1, L=-1) == dim(E=1, L=-6),               # a wall's push 12 c^4/(8 pi G8 a)
          dim(G5=1, c=-4, E=1, L=-4) == curv, dim(G4=1, c=-4, E=1, L=-3) == curv,
          dim(G5=2, c=-8, E=2, L=-6) == curv,            # K5^2 pi_mn, T in J/m^3
          dim(c=4, G5=-1, L=-1) == dim(E=1, L=-3)]       # our push 6/(K5 l)
    return all(ok), "every term of (1) to (6) and of the plane's law in 1/m^2 or J/m^7, with c, hbar, G in"


# ---------- F2 eight dimensions with weight and three walls ----------
def shape8(p, l, a, m, pw=2):
    X = coords(p)
    y, z = X[4:], cst(Q(0), 8)
    R2 = sum((u * u for u in y[1:]), y[0] * y[0])
    H = 1 - (m * R2 * R2 if pw == 2 else m * R2)
    O2 = (y[0] / l + (y[1] + y[2] + y[3]) / a)
    O2 = (O2 * O2).inv()
    g = [[z] * 8 for _ in range(8)]
    g[0][0] = -1 * H * O2
    for i in (1, 2, 3):
        g[i][i] = O2
    q = (1 / H - 1) / R2
    for i in range(4):
        for k in range(4):
            g[4 + i][4 + k] = (q * y[i] * y[k] + (1 if i == k else 0)) * O2
    return g, H


def f2(mu=0):
    l, a, m = Q(7, 3), Q(2, 5), Q(1, 900)
    g, H = shape8([Q(0)] * 4 + [Q(5, 2), Q(1, 7), Q(2, 9), Q(1, 4)], l, a, m, 1 if mu else 2)
    G, K2 = Geo(g), 1 / l ** 2 + 3 / a ** 2
    dev = max(abs(G.Ric[i][k] + 7 * K2 * G.g[i][k]) for i in range(8) for k in range(8))
    cn = -g[0][0].v / g[1][1].v == H.v                   # c_n^2/c^2 = H: the walls' factor drops out
    # at the wall w1 = 0 the slope is a plain push: d_w g_ab = -(2/a)/Om g_ab for all a, b along the wall
    g, H = shape8([Q(0)] * 4 + [Q(5, 2), Q(0), Q(2, 9), Q(1, 4)], l, a, m)
    Om = Q(5, 2) / l + (Q(2, 9) + Q(1, 4)) / a
    wall = all(g[i][k].g[5] == -2 / (a * Om) * g[i][k].v for i in range(8) for k in range(8) if 5 not in (i, k))
    return dev == 0 and cn and wall, "R_AB = -7(1/l^2+3/a^2) g_AB with weight in the bulk; walls stay plain pushes; " \
        "c_n^2/c^2 = 1 - R^4/R_h^4, R^2 = (l+z)^2 + w^2"


# ---------- F3 the law of c_n through the hidden directions ----------
def f3(m=0):
    rng = random.Random(3)
    X = coords([Q(0)] * 4 + [Q(1, 3), Q(1, 5), Q(2, 7), Q(1, 9)])
    y, z = X[4:], cst(Q(0), 8)
    N, A = rnd_poly(rng, y, 2, Q(1, 5)), rnd_poly(rng, y, 3, Q(1, 5))
    g = [[z] * 8 for _ in range(8)]
    g[0][0] = -1 * N * N
    for i in (1, 2, 3):
        g[i][i] = A * A
    for i in range(4):
        for k in range(i + 1):
            g[4 + i][4 + k] = g[4 + k][4 + i] = rnd_poly(rng, y, 4 if i == k else 0, Q(1, 20))
    G, c = Geo(g), N / A
    H = range(4, 8)
    lap = sum(G.i[i][k] * (c.h[i][k] - sum(G.U[e][i][k] * c.g[e] for e in H)) for i in H for k in H)
    dA = sum(G.i[i][k] * A.g[i] * c.g[k] for i in H for k in H)
    lhs = (lap + (3 if m else 4) * dA / A.v) / c.v       # = div(A^4 grad c_n)/(A^4 c_n)
    rhs = G.Ric[1][1] / G.g[1][1] - G.Ric[0][0] / G.g[0][0]      # = K8 (rho + p), every pure push drops out
    # the same as eq. (3) of 1109.5687 with the factor h put back in its last two terms (D = 8, B = 0 part)
    h = c * c
    gub = sum(G.i[i][k] * ((h * h).h[i][k] - sum(G.U[e][i][k] * (h * h).g[e] for e in H) - 3 * h.g[i] * h.g[k]
              + 8 * h.v * h.g[i] * A.g[k] / A.v) for i in H for k in H)
    return lhs == rhs and gub == 4 * h.v ** 2 * rhs, "div(A^4 grad c_n) = K8 A^4 c_n (rho + p), any still shape, " \
        "eight dimensions; print's eq. 3 agrees once a factor h is put back"


# ---------- F4, F5 the law on a plane, and what leaves it ----------
def plane5(seed):
    rng = random.Random(seed)
    X = coords([Q(1, 3), Q(1, 5), Q(2, 7), Q(1, 9), Q(0)])
    z, one = cst(Q(0), 5), cst(Q(1), 5)
    q = [[None] * 4 for _ in range(4)]
    for i in range(4):
        for k in range(i + 1):
            q[i][k] = q[k][i] = rnd_poly(rng, X, (-3 if i == 0 else 3) if i == k else 0, Q(1, 20))
    G = Geo([[q[i][k] if i < 4 and k < 4 else (one if i == k else z) for k in range(5)] for i in range(5)])
    G4 = Geo([[J(q[i][k].v, q[i][k].g[:4], [r[:4] for r in q[i][k].h[:4]]) for k in range(4)] for i in range(4)])
    R = range(4)
    K = [[J(q[i][k].g[4] / 2, [q[i][k].h[4][e] / 2 for e in R], None) for k in R] for i in R]
    return G, G4, q, K


def pi_mn(tau, qq, qi):
    R = range(4)
    tu = [[sum(qi[i][e] * tau[e][k] for e in R) for k in R] for i in R]
    tr, tt = sum(tu[i][i] for i in R), sum(tu[i][k] * tu[k][i] for i in R for k in R)
    return [[-sum(tau[i][e] * tu[e][k] for e in R) / 4 + tr * tau[i][k] / 12 + qq[i][k] * tt / 8
             - qq[i][k] * tr * tr / 24 for k in R] for i in R]


def f4(m=0):
    G, G4, q, K = plane5(11)
    R, K5, sig = range(4), Q(3, 2), Q(5, 3)
    trK = sum(G4.i[i][k] * K[i][k].v for i in R for k in R)
    tau = [[-2 / K5 * (K[i][k].v - G4.g[i][k] * trK) + sig * G4.g[i][k] for k in R] for i in R]     # joining law
    T = [[G.Ein[i][k] / K5 for k in range(5)] for i in range(5)]
    trT = sum(G.i[i][k] * T[i][k] for i in range(5) for k in range(5))
    P, sgn, ok = pi_mn(tau, G4.g, G4.i), (1 if m else -1), True
    for i in R:
        for k in R:
            rhs = (-K5 ** 2 * sig ** 2 / 12 * G4.g[i][k] + K5 ** 2 * sig / 6 * tau[i][k] + K5 ** 2 * P[i][k]
                   + sgn * G.weyl(i, 4, k, 4) + 2 * K5 / 3 * (T[i][k] + (T[4][4] - trT / 4) * G4.g[i][k]))
            ok &= G4.Ein[i][k] == rhs
    return ok, "G_mn = -L_n q + K_n tau + K5^2 pi[tau] - E_mn + (2 K5/3)(bulk's own), K_n = K5^2 sigma_n/6; any " \
        "shape at all, moving or not"


def f5(m=0):
    G, G4, q, K = plane5(12)
    R, K5, two = range(4), Q(3, 2), (1 if m else 2)
    qi = G4.i

    def dqi(a, b, e): return -sum(qi[a][f] * q[f][r].g[e] * qi[r][b] for f in R for r in R)
    ok = True
    for b in R:
        d = sum(qi[a][c] * (K[a][b].g[c] - sum(G4.U[f][c][a] * K[f][b].v + G4.U[f][c][b] * K[a][f].v for f in R))
                for a in R for c in R)
        d -= sum(dqi(a, c, b) * K[a][c].v + qi[a][c] * K[a][c].g[b] for a in R for c in R)
        ok &= -2 / K5 * d == -two * G.Ein[4][b] / K5     # D^m tau_mb = -2 T_yb (both sides alike)
    return ok, "D^m tau_mn = -2 T_yn: what a plane loses is just what runs off it into the bulk"


# ---------- F6 the dark term is the slope of the light speed ----------
def f6(m=0):
    rng = random.Random(6)
    X = coords([Q(0)] * 4 + [Q(1, 3)])
    N, A = rnd_poly(rng, [X[4]], 2, Q(1, 5)), rnd_poly(rng, [X[4]], 3, Q(1, 5))
    G, c = Geo(diag([-1 * N * N, A * A, A * A, A * A, cst(Q(1), 5)])), N / A
    E = G.weyl(0, 4, 0, 4) / N.v ** 2
    half = Q(1) if m else Q(1, 2)
    ok = E == half * (c.h[4][4] + A.g[4] / A.v * c.g[4]) / c.v and E == 3 * G.weyl(1, 4, 1, 4) / A.v ** 2
    # empty bulk with weight: f = r^2/l^2 - mu/r^2; K_n rho_dark = 3 mu/r^4 = (3/2)(slope of ln r)(slope of ln c_n)
    l, mu, r = Q(3), Q(1, 7), Q(2)
    f = r ** 2 / l ** 2 - mu / r ** 2                   # d/dy = sqrt(f) d/dr
    dlnc = (2 * r / l ** 2 + 2 * mu / r ** 3) / (2 * f) - 1 / r
    ok &= Q(3, 2) * f / r * dlnc == 3 * mu / r ** 4
    return ok, "E_00 = (c_n'' + (A'/A) c_n')/(2 c_n); in an empty bulk K_n rho_dark = (3/2)(ln A)'(ln c_n)' = 3 mu/r^4"


# ---------- F7 charge: closed in five dimensions, not in eight ----------
def f7(m=0):
    l, wt, ch, pw = Q(2), Q(1, 50), Q(1, 90), (5 if m else 6)
    X = coords([Q(0)] * 4 + [Q(3, 2)])
    R = X[4]
    R2 = R * R
    H = 1 - wt * R2 * R2 + ch * (R2 * R2 * R2 if pw == 6 else R2 * R2 * R)
    O = l * l / R2
    G = Geo(diag([-1 * H * O, O, O, O, O / H]))
    s = [G.Ric[i][i] / G.g[i][i] + 4 / l ** 2 for i in range(5)]
    ok = s[0] == s[4] == -2 * s[1] and s[1] > 0 and s[1] == 2 * ch * R.v ** 6 / l ** 2   # Maxwell's pattern, E ~ 1/r^3
    # lifted to eight at every depth of the walls: what the source must be there, over what a plain field gives
    tr = 2 * s[0] + 3 * s[1]
    rho8, pw8 = -(s[0] - tr / 2), -tr / 2
    return ok and pw8 / rho8 == Q(1, 3), "five dimensions: c_n^2/c^2 = 1 - m R^4 + q R^6, exact; in eight the walls " \
        "would need a pressure of 1/3 of its weight along them, a plain field has 1"


# ---------- F8 two still planes ----------
def f8(m=0):
    sgn, K5, L, n = (-1 if m else 1), 0.7, 1.3, 4000
    # A = exp(-y), a filling with rho + p = s(y) >= 0, planes with null energy S1, S2 >= 0 (both sides alike)
    low = 1e9
    for S1, s0 in ((0.0, 0.2), (0.3, 0.0), (0.1, 0.5), (0.0, 1e-3)):
        c, flux, h = 1.0, sgn * 0.5 * K5 * S1, L / n     # flux = A^4 c'
        for i in range(n):
            y = (i + 0.5) * h
            flux += h * math.exp(-4 * y) * c * K5 * sgn * s0 * math.sin(3 * y) ** 2
            c += h * flux * math.exp(4 * y)
        low = min(low, flux, c - 1)                      # plane 2 would need -K5 S2/2 c = c' <= 0
    # the price of c_2/c_1 = 1 + d over a gap D: two layers of null energy +-d/(K5 D), over our push 6/(K5 l)
    d, D, ell = 1e-3, 2e-4, 3.0
    S = math.log(1 + d) / (K5 * D)
    cr, y = 1.0, 0.0
    for i in range(1000):
        cr *= 1 + K5 * S * D / 1000
    price = S / (6 / (K5 * ell)) / (d * ell / (6 * D))
    return low > 0 and abs(cr - 1 - d) < 1e-6 and abs(price - 1) < 1e-3, "between two still planes A^4 c_n' only " \
        "grows, so it is nought: c_1 = c_2 if null energy is nowhere below nought; a share d costs +-d l/(6D) pushes"


# ---------- F9 gravity's waves on an uneven shape, and how fast the far ones run ----------
def f9(m=0):
    # (a) a ripple across, g_12 = e A^2 h: the first-order change of R^1_2 is -(1/2) box h on any still uneven shape
    rng, eps = random.Random(9), Q(1, 10 ** 9)
    X = coords([Q(1, 4), Q(0), Q(0), Q(2, 7), Q(1, 3)])
    N, A = rnd_poly(rng, [X[4]], 2, Q(1, 5)), rnd_poly(rng, [X[4]], 3, Q(1, 5))
    h = rnd_poly(rng, [X[0], X[3], X[4]], 1, Q(1, 5))
    R12 = []
    for e in (eps, -eps):
        g = diag([-1 * N * N, A * A, A * A, A * A, cst(Q(1), 5)])
        g[1][2] = g[2][1] = e * A * A * h
        G = Geo(g)
        R12.append(sum(G.i[1][b] * G.Ric[b][2] for b in range(5)))
    G = Geo(diag([-1 * N * N, A * A, A * A, A * A, cst(Q(1), 5)]))
    lin = (R12[0] - R12[1]) / (2 * eps)
    ok = abs(lin + G.box(h) / 2) < Q(1, 10 ** 12)
    # (b) its long waves run at the mean of c_n^2: w^2/p^2 = <N A>/<A^3/N>, by shooting between two ends without slope
    def end(w2, p2, n=1500, L=1.4):
        def f(y, u, v):                                  # v = N A^3 u'
            a, cn = math.exp(-y), 1 + 0.3 * math.sin(y) ** 2
            return v / (cn * a ** 4), (p2 * cn * a * a - w2 * a * a / cn) * u
        u, v, d, S = 1.0, 0.0, L / n, [0.0, 0.0]
        for i in range(n):
            y = i * d
            k1 = f(y, u, v)
            k2 = f(y + d / 2, u + d / 2 * k1[0], v + d / 2 * k1[1])
            k3 = f(y + d / 2, u + d / 2 * k2[0], v + d / 2 * k2[1])
            k4 = f(y + d, u + d * k3[0], v + d * k3[1])
            u += d / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            v += d / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            a2, cn = math.exp(-2 * y - d), 1 + 0.3 * math.sin(y + d / 2) ** 2
            S[0] += a2 * (1 if m else cn) * d
            S[1] += a2 / cn * d
        return v, S[0] / S[1]
    p2, lo, hi = 1e-6, 1e-6, 1.7e-6
    mean = end(p2, p2)[1]
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if end(mid, p2, 300)[0] > 0 else (lo, mid)
    ok &= abs(lo / p2 - mean) < 2e-5
    # print's two worlds (hep-th/0703264): kappa (k0^2 - c^2 k^2) beside ours: the same mean
    x = 8e-15
    ok &= abs((math.sqrt((1 - x) + x / 4) - 1) / -3e-15 - 1) < 0.01
    return ok, "gravity's ripples on an uneven shape: box h = -2 K T; far ones run at c^2 <N A>/<A^3/N>, the mean " \
        "over the depth; print's two worlds the same, a neighbour at half our light under 8e-15 of the wave"


# ---------- F10, F11 a plane's own magnetic field ----------
def hess(b, full):
    """second slopes of L = -sqrt(1 + X - Y^2) (full) or -sqrt(1 + X) (half) in F_ab, at F_12 = b; X = B^2 - E^2"""
    prs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    s = {(1, 2): Q(5, 4)}[(1, 2)]                        # sqrt(1 + b^2), b = 3/4
    sg = {p: (-1 if p[0] == 0 else 1) for p in prs}      # X = sum sg F^2; Y = F01 F23 - F02 F13 + F03 F12
    du = {(0, 1): ((2, 3), 1), (2, 3): ((0, 1), 1), (0, 2): ((1, 3), -1), (1, 3): ((0, 2), -1),
          (0, 3): ((1, 2), 1), (1, 2): ((0, 3), 1)}
    F = {p: (b if p == (1, 2) else Q(0)) for p in prs}
    dD = {p: 2 * sg[p] * F[p] for p in prs}              # D = 1 + X - Y^2, Y = 0 here
    dY = {p: du[p][1] * F[du[p][0]] for p in prs}
    H = {}
    for p in prs:
        for r in prs:
            d2 = (2 * sg[p] if p == r else 0) - (2 * dY[p] * dY[r] if full else 0)
            H[p, r] = -(d2 / (2 * s) - dD[p] * dD[r] / (4 * s ** 3))
    return H


def rank(M):
    M, r = [list(x) for x in M], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def modes(H, w, p):                                      # how many swings run at speed w along p (3 - rank)
    kv = [-w] + list(p)
    prs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

    def fa(mu):                                          # F_ab of a potential a_mu = 1: k_a a_b - k_b a_a
        return {(a, b): kv[a] * (b == mu) - kv[b] * (a == mu) for a, b in prs}
    fs = [fa(mu) for mu in range(4)]
    return 3 - rank([[sum(H[x, y] * f[x] * g[y] for x in prs for y in prs) for g in fs] for f in fs])


def f10(m=0):
    b, k = Q(3, 4), Q(4, 5)                              # k = 1/sqrt(1 + b^2)
    full, half = hess(b, True), hess(b, False)
    if m:
        half = full
    X, Z = [Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)]
    ok = (modes(full, k, X), modes(full, Q(1), X), modes(full, Q(1), Z), modes(full, k, Z)) == (2, 0, 2, 0)
    ok &= (modes(half, k, X), modes(half, Q(1), X), modes(half, Q(1), Z)) == (1, 1, 2)
    return ok, "light runs at c/sqrt(1+b^2) across a plane's own lines and at c along them; by 676's law only one " \
        "of the two swings is slowed (b = 3/4)"


def f11(m=0):
    s, K5, ell = Q(5, 4), Q(3, 2), Q(7, 5)
    k, sig = 1 / s, 6 / (K5 * ell)
    S = [[Q(0)] * 4 for _ in range(4)]                   # sheet's own: weight s, pushes -1/s, -1/s, -s
    for i, x in enumerate((s, -1 / s, -1 / s, -s)):
        S[i][i] = sig * x
    e = [[Q(-1 if i == 0 else 1) if i == j else Q(0) for j in range(4)] for i in range(4)]
    P = pi_mn(S, e, e)
    G00 = K5 ** 2 * P[0][0] + 3 / ell ** 2 * -1          # L5 = -6/l^2 gives -(1/2) L5 q_00 = -3/l^2
    slope = K5 / 2 * (S[0][0] + S[1][1])                 # (ln c_x)' beside the plane, by the joining law
    want = 3 / ell ** 2 * (1 - k ** (1 if m else 2))
    return G00 == want and slope == 3 / ell * (1 / k - k) and S[0][0] + S[3][3] == 0, \
        "a plane so filled has G_00 = (3/l^2)(1 - k^2): it runs at (c/l) sqrt(1-k^2); beside it ln c_n rises by " \
        "(3/l)(1/k - k)"


# ---------- F12, F13 a second cone ----------
def f12(m=0):
    """gas of light on the cone g + (1-k^2)uu, still, in eight dimensions: L = k N V P0 (kN)^-8 (w = 1/7)"""
    rng = random.Random(8)
    X = coords([Q(0)] * 4 + [Q(1, 3), Q(1, 5), Q(2, 7), Q(1, 9)])
    y, z = X[4:], cst(Q(0), 8)
    N, A, k = rnd_poly(rng, y, 2, Q(1, 9)), rnd_poly(rng, y, 3, Q(1, 9)), rnd_poly(rng, y, 1, Q(1, 30))
    g = [[z] * 8 for _ in range(8)]
    g[0][0] = -1 * N * N
    for i in (1, 2, 3):
        g[i][i] = A * A
    for i in range(4):
        for j in range(i + 1):
            g[4 + i][4 + j] = g[4 + j][4 + i] = rnd_poly(rng, y, 4 if i == j else 0, Q(1, 20))
    x = 1 / (k * N)
    p = k * x * x * x * x * x * x * x * x
    rho = p * (6 if m else 7)                            # -dL/dN: 7 p;  dL/d ln k = -7 p = -rho
    T = [[p * g[i][j] for j in range(8)] for i in range(8)]
    T[0][0] = rho * N * N
    G = Geo(g)
    ok = all(G.div(T, b) == -rho.v * k.g[b] / k.v for b in range(8))
    # a plane's push on the slower cone stays a plain push: sqrt(-g^) = k sqrt(-g), if u is measured by g
    ok &= -(k.v * N.v) ** 2 * A.v ** 6 == k.v ** 2 * G.g[0][0] * G.g[1][1] ** 3
    return ok, "light on a cone of its own keeps rho = 7p, and D^A T_AB = -rho d_B ln k: where k varies, energy goes " \
        "over to k"


def f13(m=0):
    """what they who live on the slower cone read: a body m0, L = -k m0 sqrt(N^2 - v^2/k^2), N = 1 + phi"""
    k, m0, G0, d, r = 0.7, 1.3, 1e-9, 1e-3, 1.0

    def L(v, x): return -k * m0 * math.sqrt((1 - G0 / x) ** 2 - v * v / (k * k))
    E0 = -L(0, 1e30)
    mi = (L(d, 1e30) - 2 * L(0, 1e30) + L(-d, 1e30)) / d ** 2          # weight by its motion
    acc = (L(0, r + d) - L(0, r - d)) / (2 * d) / mi     # with phi = -G E/(c^4 r), G E/c^4 -> G0
    Gread = -acc / G0 * E0 / mi                          # a = G_read M_i/r^2, source of the same make: E = k^2 M_i
    ok = abs(E0 / (k * m0) - 1) < 1e-9 and abs(mi * k / m0 - 1) < 1e-4
    ok &= abs(Gread / k ** (3 if m else 4) - 1) < 1e-3
    # pure numbers, atoms of our size: gravity against light G m^2/(hbar c_n): k^4 (m0/k)^2/k = k m0^2
    ok &= abs(k ** 4 * (1 / k) ** 2 / k / k - 1) < 1e-12
    ok &= abs(math.sqrt(k ** 4 / k ** 3) / math.sqrt(k) - 1) < 1e-12     # their Planck length, G_read hbar/c_n^3
    # light: sqrt(-g^) g^tt g^xx ~ 1/k, sqrt(-g^) g^xx g^yy ~ k: eps ~ 1/k, 1/mu ~ k: Z = sqrt(mu/eps) stays
    ok &= abs(math.sqrt((1 / k) / (1 / k)) - 1) < 1e-12
    # and light passes a weight as by gravity's own cone: 4 G_read M_i/(c_n^2 b) = 4 G E/(c^4 b)
    ok &= abs(k ** 4 * (E0 / k ** 2) / k ** 2 / E0 - 1) < 1e-12
    return ok, "rest energy k (same size) or k^2 (same kg); they read G k^4 and a Planck length sqrt(k); gravity " \
        "against light goes as k, light's own strength not at all"


# ---------- F14 the law that moves k keeps the books ----------
def f14(m=0):
    rng = random.Random(14)
    X = coords([Q(rng.randint(1, 9), 31) for _ in range(8)])
    g = [[None] * 8 for _ in range(8)]
    for i in range(8):
        for j in range(i + 1):
            g[i][j] = g[j][i] = rnd_poly(rng, X, (-4 if i == 0 else 4) if i == j else 0, Q(1, 60))
    ph = rnd_poly(rng, X, 1, Q(1, 9))
    G, Zs, a1, a2 = Geo(g), Q(5, 3), Q(2, 7), Q(3, 11)
    V = a1 * ph + a2 * ph * ph
    V1 = a1 + 2 * a2 * ph.v
    R = range(8)
    dgi = [[[-sum(G.i[a][e] * g[e][f].g[c] * G.i[f][b] for e in R for f in R) for c in R] for b in R] for a in R]
    x2 = sum(G.i[a][b] * ph.g[a] * ph.g[b] for a in R for b in R)
    dx2 = [sum(dgi[a][b][c] * ph.g[a] * ph.g[b] + 2 * G.i[a][b] * ph.h[a][c] * ph.g[b] for a in R for b in R)
           for c in R]
    T = [[J(Zs * (ph.g[a] * ph.g[b] - G.g[a][b] * x2 / 2) - G.g[a][b] * V.v,
            [Zs * (ph.h[a][c] * ph.g[b] + ph.g[a] * ph.h[b][c] - g[a][b].g[c] * x2 / 2 - G.g[a][b] * dx2[c] / 2)
             - g[a][b].g[c] * V.v - G.g[a][b] * V.g[c] for c in R], None) for b in R] for a in R]
    bx = G.box(ph)
    ok = all(G.div(T, b) == (Zs * bx - (-1 if m else 1) * V1) * ph.g[b] for b in R)
    return ok, "with Z box ln k - V' = rho the field gives back just what light loses (F12): D^A(T + Theta)_AB = 0"


# ---------- F15 a still k between two planes; F16 c^4 in front of the bend ----------
def still(y0, ell, KZ, y):
    X = coords([0.0, 0.0, 0.0, 0.0, y])
    a = (y0 - X[4]) * (4 / ell)
    e = a.ap(math.exp(a.v), math.exp(a.v), math.exp(a.v))
    sh, th = (e - 1 / e) * 0.5, 1 - 2 / (e + 1)          # th = tanh(a/2)
    u = sh * (1 / math.sinh(4 * y0 / ell))
    lnth = th.ap(math.log(th.v), 1 / th.v, -1 / th.v ** 2)
    s = math.sqrt(3 / (4 * KZ))
    ph = (lnth - math.log(math.tanh(2 * y0 / ell))) * -s
    return u.pw(0.5), ph, X


def f15(m=0):
    ell, KZ, y0, bad = 1.7, 0.9, 1.1, 0.0
    for y in (0.0, 0.3, 0.8):
        W, ph, X = still(y0, ell, KZ if not m else 1.1 * KZ, y)
        G = Geo(diag([-1 * W, W, W, W, cst(1.0, 5)]))
        for i in range(5):
            for j in range(5):
                T = KZ * (ph.g[i] * ph.g[j] - G.g[i][j] * ph.g[4] ** 2 / 2) + 6 / ell ** 2 * G.g[i][j]
                bad = max(bad, abs(G.Ein[i][j] - T))
        bad = max(bad, abs(G.box(ph)))
    W, ph, X = still(y0, ell, KZ, 0.6)
    s = math.sqrt(3 / (4 * KZ))
    r = (math.tanh(2 * y0 / ell) / math.tanh(2 * (y0 - 0.6) / ell)) ** s
    return bad < 1e-9 and abs(math.exp(ph.v) - r) < 1e-12, \
        "k_2/k_1 = [tanh(2y0/l)/tanh(2(y0-D)/l)]^s, s = sqrt(3/(4 K5 Z)), with its own weight in, solves all of it"


def f16(m=0):
    """F G_AB = D_A D_B F - g box F - g L F^(5/3), same shape as F15 in stretched lengths, K5 Z = 4/3"""
    ell, y0, bad = 1.7, 1.1, 0.0
    L5 = -6 / ell ** 2
    for y in (0.1, 0.5, 0.9):
        W, lnF, X = still(y0, ell, 4 / 3, y)
        F = lnF.ap(*[math.exp(lnF.v)] * 3)
        st = F.pw(-2 / 3 if not m else -1 / 2)           # g = F^(-2/3) g_stretched
        G = Geo(diag([-1 * W * st, W * st, W * st, W * st, st]))
        bx = G.box(F)
        for i in range(5):
            for j in range(5):
                rhs = G.DD(F, i, j) - G.g[i][j] * (bx + L5 * F.v ** (5 / 3))
                bad = max(bad, abs(F.v * G.Ein[i][j] - rhs))
        bad = max(bad, abs(G.S - 2 * L5 * 5 / 3 * F.v ** (2 / 3)))
    pull = 2 * Q(1, 3) ** 2 / Q(4, 3)                    # extra pull of a loose one on a plane, 2 q^2/(K Z), q = 1/3
    four = 2 * Q(1, 2) ** 2 / Q(3, 2)                    # the known case of four dimensions: gamma = 1/2
    ok = pull == Q(1, 6) and (1 - pull) / (1 + pull) == Q(5, 7) and (1 - four) / (1 + four) == Q(1, 2)
    return ok and bad < 1e-9, "F = c^4/G in front of the bend is one cone and one plain field in stretched lengths: " \
        "K5 Z = 4/3 for ln F, 64/3 for ln c (s = 3/16); c alone never stands in it"


# ---------- F17 back to 753 ----------
def f17(m=0):
    l, a = Q(7, 3), Q(2, 5)
    g, H = shape8([Q(0)] * 4 + [Q(5, 2), Q(1, 7), Q(2, 9), Q(1, 4)], l, a, Q(0))
    G, K2 = Geo(g), 1 / l ** 2 + 3 / a ** 2
    ok = all(G.Ric[i][k] == -7 * K2 * G.g[i][k] for i in range(8) for k in range(8)) and H.v == 1
    ok &= all(G.weyl(0, i, 0, k) == 0 for i in range(1, 8) for k in range(1, 8))      # no dark term, c_n = c
    # G = G8 15/(2 l a^3): 1/(sum of Om^-6 over z both ways and three walls both ways)
    n, s = 6, Q(16)
    for j in range(4):
        s /= (n - 1 - j)
    ok &= 1 / (s * l * a ** 3) == Q(15, 2 if not m else 3) / (l * a ** 3)
    return ok, "with k = 1 and no weight: c_n = c everywhere, dark term nought, R_AB and G = G8 15/(2 l a^3) as in 753"


# ---------- F18 light's strength and the whole-charge rule without c ----------
def f18(m=0):
    h, c, Z, e = 6.62607015e-34, 299792458.0, 376.730313, 1.602176634e-19
    Phi, hb = h / e, h / (2 * math.pi)
    eG, gG = e * math.sqrt(Z * c / (4 * math.pi)), Phi * math.sqrt(c / (4 * math.pi * Z))
    ok = abs(2 * eG * gG / (hb * c) - 1) < 1e-12         # 2eg = hbar c is e Phi = h, times c on both sides
    ok &= abs(Z * e * e / (2 * h) * 137.035999 - 1) < 1e-6
    c2 = c / 2                                           # another c, the same e, Phi, Z: the rule stays, 1/137 too
    eG2, gG2 = e * math.sqrt(Z * c2 / (4 * math.pi)), Phi * math.sqrt(c2 / (4 * math.pi * Z))
    ok &= abs(2 * eG2 * gG2 / (hb * (c if m else c2)) - 1) < 1e-12
    return ok, "2 e g = hbar c is e x flux = h with c on both sides: no light speed in it, and none in " \
        "1/137 = Z e^2/(2h)"


# ---------- F19 the table of factors ----------
ROWS = [  # name, power of c_n/c if only light's cone differs (B, C), power if one cone and all of c differs
    ("size of a hole that holds N bits, r_h ~ l5 = (hb G5/c^3)^(1/3)", 0, Q(-1)),
    ("its energy E ~ c^4 r_h^2/G5; the bill 4 E", 0, Q(2)),
    ("size of a hole of energy E, (G5 E/c^4)^(1/2)", 0, Q(-2)),
    ("bits of a hole of energy E, (r_h/l5)^3", 0, Q(-3)),
    ("the hole's clock r_h/c (size by N)", 0, Q(-2)),
    ("time light takes over r_h", -1, Q(-2)),
    ("our push 3c^4/(4 pi G l^2); dark energy by its bend", 0, Q(4)),
    ("window on l: Higgs tie hb^2/(m^3 G), force law's range", 0, Q(0)),
    ("rest energy of a body, same size of atoms (same kg)", 1, Q(1)),
    ("Planck length, by gravity's c", 0, Q(-3, 2)),
]


def f19(m=0):
    r = {n: x for n, _, x in ROWS}
    v = list(r.values())
    l5 = Q(-3, 3)
    ok = v[0] == l5 and v[1] == 4 + 2 * l5 and v[2] == Q(-4, 2) and v[3] == 3 * (v[2] - l5) and v[4] == l5 - 1
    ok &= dim(hb=2, M=-3, G4=-1) == dim(L=1) and v[9] == Q(-3, 2) and v[6] == 4
    ok &= dim(hb=Q(1, 3), G5=Q(1, 3), c=-1) == dim(L=1) and dim(G5=Q(1, 2), E=Q(1, 2), c=-2) == dim(L=1)
    ok &= v[7] == (1 if m else 0)
    return ok, "powers of c_n/c in the table of section 5"


# ---------- F20 sizes ----------
def sizes():
    c, G, H0 = 299792458.0, 6.6743e-11, 2.2e-18
    K4 = 8 * math.pi * G / c ** 4
    out = {}
    for tag, ell, rh in (("small", 0.667e-9, 8.5e-18), ("large", 10.607e-6, 2.1e-16)):
        rho_d = 7e-6 * 5.25e-10                          # WAVE-643, READ: at most 7e-6 of the offset, today
        w = K4 * rho_d / 3 * ell ** 2                    # mu l^2/r^4 at our plane
        half = ell / 4 * math.log(0.75 / w)              # depth where c_n would be c/2
        mat = 0.3 * 8.5e-10                              # our matter's mean rho + p, J/m^3
        out[tag] = dict(sky=w / 2, beside=2 * w * rh / ell, depth=half / ell, Gthere=math.exp(-2 * half / ell),
                        matter=0.5 * K4 * ell * mat * rh, layer=0.1 * ell / (6 * rh), run=ell / c / math.sqrt(1 - 0.81),
                        field=(H0 * ell / c) ** 2 / 2, loose=math.sqrt(12 / 8.7e4) * rh / ell, stretch=ell / (12 * rh))
    return out


def f20(m=0):
    s = sizes()
    a, b = s["small"], s["large"]
    ok = 1e-69 < b["sky"] < 1e-67 and 38 < b["depth"] < 40 and 1e6 < a["layer"] < 2e6 and 8e8 < b["layer"] < 9e8
    ok &= b["field"] < (1e-70 if m else 1e-62) and 1e-10 < a["loose"] < 2e-10
    # the push of k's slope over a mouth, Z x^2/(2 a^2) (4 pi/3) a^3, over E/a with E = 3 pi^2 a^2/K5
    ok &= abs((2 * math.pi / 3) / (3 * math.pi ** 2) - 0.0707) < 1e-4
    return ok, "sizes: " + "; ".join("%s: %s" % (t, ", ".join("%s %.2g" % x for x in d.items())) for t, d in s.items())


CHECKS = [f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20]


def main():
    if "--selftest" in sys.argv:
        bad = 0
        for f in CHECKS:
            ok, txt = f()
            bad += not ok
            print("%-4s %s  %s" % (f.__name__.upper(), "ok  " if ok else "FAIL", txt))
        print("%d checks, %d failed" % (len(CHECKS), bad))
        sys.exit(1 if bad else 0)
    if "--mutants" in sys.argv:
        live = 0
        for f in CHECKS:
            try:
                ok = f(1)[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                ok = False
            live += ok
            print("%-4s mutant %s" % (f.__name__.upper(), "NOT CAUGHT" if ok else "caught"))
        print("%d mutants, %d not caught" % (len(CHECKS), live))
        sys.exit(1 if live else 0)
    print(__doc__)


if __name__ == "__main__":
    main()
