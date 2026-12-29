#!/usr/bin/env python3
"""THREE-950 (item 950): can one field law carry the three things that a universe one step along a wall asks for?

Own code.  Law A, exact in all eight directions:  lengths shrunk by Om(u) = C + sum [q_i u_i + b2(u_i)], u_i the four
sheets' angles, b2'' = b > 0 a bump once a turn;  L = R/2 - sum 3 b(u_i)/Om (du_i)^2 - U,  U = sum K_i^2 (3 Om b(u_i)
- 21 (q_i + b1(u_i))^2),  C, q_i, K_i kept numbers (each held by a field with seven indexes, as 729 holds its own).
Law B, by own metre along a line:  f^2 u' = 6 S'(u), S = Q + w(u), w' = const sqrt(cos^2 u + e^2),
v = 18 S'^2/f^2 - 21 S^2.  Units: a wall's reach a = 1, 8 pi G8 = 1; X: that reach in grains.
exact: t01 (tried), t02, t04, t11's law, t13;  computed: t03, t05 to t10, t12, t14.
READ: walls 1.53 to 6 l5, 112; 7 and 162 l5 (ONELENGTH-935); 215 l5 (GAPS-8D-727); 0.107, 7.45 kinds; the hole lies
on all down to R = 1e-16 (STEP-943); 1e-19 m (658); r (HOWMUCH-943); 22.4, the strong force's rule (STEP-943, s14).
Every sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --lint PAGE | --lean FILE"""
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import ellipk

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
D68 = os.path.dirname(HERE[:-1]) + "/"
D68 = D68 if os.path.isdir(D68) else os.path.dirname(HERE[:-1]) + "/"
LP, GEVM, ELL, RH = 1.616255e-35, 1.973269804e-16, (0.667e-9, 10.607e-6), (8.49e-18, 2.135e-16)
L5 = tuple((LP * LP * x) ** (1 / 3) for x in ELL)
C8 = (2 / 15) ** (1 / 3)                                     # l8^6 = (2/15) l5^3 a^3: a = C8 X^2 l5, grain = C8 X l5
RS = (.2, .15, .12)
pair = lambda q, f="%.2g": "; ".join(f % x for x in q)
near = lambda a, b, tol: abs(a - b) <= tol * abs(b)


# ---------------------------------------------------------------- law A
class A:
    """b(u) = 2 (1 + s cos 2u)/pi: a bump once a turn (a turn is pi), slope up by 2 a turn, smooth, never nought"""
    s = .8

    def __init__(self, K, q, C, bad=False):
        self.K, self.q, self.C, self.k = np.array(K, float), np.array(q, float), C, 21. if not bad else 20.

    def b(self, u):
        return 2 / math.pi * (1 + self.s * np.cos(2 * u))

    def b1(self, u):
        return 2 / math.pi * (u + self.s * np.sin(2 * u) / 2)

    def b2(self, u):
        return 2 / math.pi * (u * u / 2 - self.s * (np.cos(2 * u) - 1) / 4)

    def Om(self, u):
        return self.C + self.q @ u + self.b2(u).sum()

    def H(self, u):
        return 6 * self.b(u) / self.Om(u)

    def U(self, u):
        return (self.K ** 2 * (3 * self.Om(u) * self.b(u) - self.k * (self.q + self.b1(u)) ** 2)).sum()


def ricci(met, z, e=2e-3):
    n = len(z)
    I = np.eye(n) * e
    d = lambda f, p: np.array([(8 * (f(p + v) - f(p - v)) - f(p + 2 * v) + f(p - 2 * v)) / (12 * e) for v in I])

    def G(p):
        D = d(met, p)
        low = (np.einsum("bac->abc", D) + np.einsum("cab->abc", D) - D) / 2
        return np.einsum("ad,dbc->abc", np.linalg.inv(met(p)), low)
    g, dG = G(z), d(G, z)
    return np.einsum("aabc->bc", dG) - np.einsum("caba->bc", dG) + np.einsum("aae,ebc->bc", g, g) \
        - np.einsum("ace,eba->bc", g, g)


def t01(bad=False):
    """law A, four unlike reaches, any kept numbers: u_i = K_i y_i and the metric 1/Om^2 obey all 36 parts of Einstein's
    law and the four fields' own equations, at random spots (from the metric itself)"""
    rng, eta, worst, wf = np.random.default_rng(1), np.diag([-1.] + [1.] * 7), 0, 0
    for _ in range(4):
        L = A(rng.uniform(.3, 1.5, 4), rng.uniform(-1, 1, 4), rng.uniform(2, 4), bad)
        y0 = rng.uniform(-.8, .8, 4)
        z = np.r_[np.zeros(4), y0]
        R = ricci(lambda p: eta / L.Om(L.K * p[4:]) ** 2, z)
        u = L.K * y0
        T = np.zeros((8, 8))
        T[4:, 4:] = np.diag(L.H(u) * L.K ** 2)
        worst = max(worst, np.abs(R - T - eta / L.Om(u) ** 2 * L.U(u) / 3).max())
        e = 1e-4
        for i in range(4):                                   # D(H du) = 1/2 H,i (du)^2 + U,i
            E = np.eye(4)[i] * e
            J = lambda y: L.Om(L.K * y) ** -6 * L.H(L.K * y)[i] * L.K[i]
            left = L.Om(u) ** 8 * (J(y0 + E) - J(y0 - E)) / (2 * e)
            kin = lambda w: (L.H(w) * L.K ** 2).sum() * L.Om(u) ** 2 / 2 + L.U(w)
            wf = max(wf, abs(left - (kin(u + E) - kin(u - E)) / (2 * e)))
    return worst < 1e-6 and wf < 1e-5, dict(parts=worst, fields=wf)


def t02(bad=False):
    """the law itself knows no sheet, no turn and no reach: (a) one whole turn on, with q and C changed, nothing else;
    (b) swap or mirror the four sheets with their numbers, 384 ways; (c) U is a square in each K and H has none"""
    rng, off = np.random.default_rng(2), 0
    L = A(rng.uniform(.3, 1.5, 4), rng.uniform(-1, 1, 4), 5.)
    for _ in range(20):
        u = rng.uniform(-3, 3, 4)
        for i in range(4):
            v, q = u.copy(), L.q.copy()
            v[i] += math.pi
            q[i] -= 2 if not bad else 1.9
            M = A(L.K, q, L.C - math.pi * L.q[i] + math.pi)
            off = max(off, abs(M.Om(v) - L.Om(u)), np.abs(M.H(v) - L.H(u)).max(), abs(M.U(v) - L.U(u)))
    n, u = 0, rng.uniform(-3, 3, 4)
    for p in itertools.permutations(range(4)):
        for s in itertools.product((1, -1), repeat=4):
            s, P = np.array(s), list(p)
            M = A(L.K[P], (s * L.q)[P], L.C)
            n += abs(M.U((s * u)[P]) - L.U(u)) < 1e-9 and np.abs(M.H((s * u)[P]) - L.H(u)[P]).max() < 1e-9
    two = A(2 * L.K, L.q, L.C)
    return off < 1e-9 and n == 384 and near(two.U(u), 4 * L.U(u), 1e-12) and np.allclose(two.H(u), L.H(u)), \
        dict(turn=off, ways=n)


# ---------------------------------------------------------------- law B
def thick(X, g=1.):
    """a wall's half thickness over its reach; strength g = M^7/push, push 12/(8 pi X) (as STEP-943, s07)"""
    return (g * 12 / (8 * math.pi * X)) ** (-1 / 7) / X


step = lambda e: 2 * ellipk(1 / (1 + e * e)) / math.sqrt(1 + e * e)                      # one turn, in half thicknesses
strength = lambda t, e: math.exp(-2 * t * step(e))                                       # the next place's R
small = lambda t, R: brentq(lambda e: strength(t, e) - R, 1e-12, 90)                      # the e that gives an R
cum = lambda y, x: np.r_[0, np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(x))]


def row(t, e, turns=3, n=200001):
    M, u = 1 / t, np.linspace(-math.pi / 2, (turns + .5) * math.pi, n)
    r = np.sqrt(np.cos(u) ** 2 + e * e)
    N = cum(r, u)
    N1 = np.interp(math.pi / 2, u, N)
    S = (N - np.interp(0, u, N)) * 2 / N1
    f2 = 12 / (M * N1)
    w = cum(1 / (M * r), u)
    w -= np.interp(0, u, w)
    L = cum(S, w)
    L -= np.interp(0, w, L)
    y = cum(np.exp(L), w)
    return dict(u=u, w=w, S=S, L=L, y=y - np.interp(0, w, y), f2=f2, up=M * r, M=M, N1=N1, e=e)


def t03(bad=False):
    """law B: the first-order way obeys the field's own equation and both of gravity's; the n-th place has R^(n^2)
    exactly, at every e; and R = (e/4)^(4 t/a) for small e"""
    r = row(.1, .3, 2, 400001)
    u, up, S, M, f2 = r["u"], r["up"], r["S"], r["M"], r["f2"]
    Sp = f2 * up / 6
    Spp = 2 / r["N1"] * -np.cos(u) * np.sin(u) / np.sqrt(np.cos(u) ** 2 + r["e"] ** 2)
    v = 18 * Sp ** 2 / f2 - 21 * S ** 2
    vu = 36 * Sp * Spp / f2 - 42 * S * Sp
    g = lambda x: np.gradient(x, r["w"])
    k = slice(50, -50)
    off = [np.abs(f2 * (g(up) - 7 * S * up) - vu)[k].max() / np.abs(vu).max(),
           np.abs(g(S) - f2 * up ** 2 / 6)[k].max() / S.max(), np.abs(S ** 2 - (f2 * up ** 2 / 2 - v) / 21).max()]
    law = {}
    for t, e in ((thick(17.8), .026), (thick(12), .1), (.1, .5)):
        q = row(t, e)
        R = [math.exp(-2 * np.interp(k * math.pi, q["u"], q["L"])) for k in (1, 2, 3)]
        p = (4, 9) if not bad else (2, 3)
        law[(round(t, 3), e)] = (R[0], (e / 4) ** (4 * t))
        off += [abs(R[1] / R[0] ** p[0] - 1), abs(R[2] / R[0] ** p[1] - 1), abs(strength(t, e) / R[0] - 1)]
    return max(off) < 1e-4 and all(near(a, b, .03) for a, b in law.values()), dict(off=max(off), law=law)


def t04(bad=False):
    """never alone: S any smooth build-up of the turns.  Lift its slope till it just touches nought: at that rest place
    the field's weight, the bend of v = 18 S'^2/f^2 - 21 S^2, is nought.  659's own law, S = sin u: it has weight at its
    rest place, and there the next turn takes back what the last one gave.  So one, or endless: no other number"""
    rng, light, heavy = np.random.default_rng(4), 0, 9
    for _ in range(200):
        c, S0, f2 = rng.normal(size=3), rng.uniform(1, 4), rng.uniform(.2, 2)
        w = 2 * np.arange(1, 4)
        dS = lambda x: float(c @ np.cos(w * x))              # slope of S less its even part
        x = np.linspace(0, math.pi, 2001)
        x0 = x[int(np.argmin(np.cos(np.outer(x, w)) @ c))]
        for _ in range(30):                                  # Newton to the lowest slope
            x0 -= float(-(c * w) @ np.sin(w * x0)) / float(-(c * w * w) @ np.cos(w * x0))
        up = -dS(x0) + (0 if not bad else .2)
        v = lambda z: 18 * (dS(x0 + z) + up) ** 2 / f2 - 21 * (
            S0 + up * z + float((c / w) @ (np.sin(w * (x0 + z)) - np.sin(w * x0)))) ** 2
        h = 1e-4
        light = max(light, abs(v(h) + v(-h) - 2 * v(0)) / h ** 2)
    v = lambda u: 18 * math.cos(u) ** 2 / .5 - 21 * math.sin(u) ** 2
    q, h = math.pi / 2, 1e-3
    m2, nxt = (v(q + h) + v(q - h) - 2 * v(q)) / h ** 2, math.sin(3 * q) - math.sin(q)
    return light < .02 and m2 > 100 and nxt == -2, dict(light=light, m2=m2, next=nxt)


def t05(bad=False):
    """law B's row holds still, gravity counted: spin 0 in the flat drawing, -F'' + V F = m^2 F, V = -4 A'' - 2 p' A' +
    (3A + p)'' ... = h''/h with h = A' exp(-3A)/phi' (own derivation, both forms agree); lowest m^2 over nought"""
    out = {}
    for t, e in ((thick(12), .11), (thick(17.8), .026)):
        r = row(t, e, 1)
        u = np.r_[-r["u"][::-1][:-1], r["u"]][::1]
        k = u.argsort(kind="stable")
        y, L = np.r_[-r["y"][::-1][:-1], r["y"]][k], np.r_[r["L"][::-1][:-1], r["L"]][k]
        p = np.log(np.r_[r["up"][::-1][:-1], r["up"]][k])
        y, j = np.unique(y, return_index=True)
        Y = np.linspace(y[0], y[-1], 6001)
        L, p = np.interp(Y, y, L[j]), np.interp(Y, y, p[j])
        h = Y[1] - Y[0]
        d = lambda f: np.gradient(f, h, edge_order=2)
        A_, p = -L, p - L                                    # by the drawing's own ruler
        B = -3 * A_ - p
        V = -4 * d(d(A_)) - 2 * d(p) * d(A_) + d(d(B)) + d(B) ** 2
        if bad:
            V = V - 2 * d(d(B))
        q = eigh_tridiagonal(2 / h ** 2 + V[3:-3], -np.ones(len(Y) - 7) / h ** 2, select="i", select_range=(0, 0))[0]
        # second form: d/dy[ln(A' e^B)] away from the top
        th = d(A_) * np.exp(B)
        m = (Y > .3 * Y[-1]) & (Y < .5 * Y[-1])
        two = np.median(np.abs(d(d(th))[m] / th[m] - V[m]) / (1 + np.abs(V[m])))
        out[(round(t, 3), e)] = (float(q[0]), float(two))
    return all(a > 0 and b < .02 for a, b in out.values()), out


def light(t, e, k):
    """1/strength of a light with cos^2 of each wall's angle, at the place k turns along one wall (our plane is thin)"""
    G = []
    for n in (k, 0, 0):
        r = row(t, e, 2, 60001)
        c, lc, yc = (np.interp(n * math.pi, r["u"], r[x]) for x in "uLy")
        j = abs(r["u"] - n * math.pi) <= math.pi / 2
        Y = (r["y"][j] - yc) * math.exp(-lc)
        g = np.linspace(Y[0], Y[-1], 140)
        G.append((g, np.interp(g, Y, np.exp(r["L"][j] - lc)) - 1, np.interp(g, Y, np.cos(r["u"][j]) ** 2)))
    O = 1 + G[0][1][:, None, None] + G[1][1][None, :, None] + G[2][1][None, None, :]
    f = O ** -4. * G[0][2][:, None, None] * G[1][2][None, :, None] * G[2][2][None, None, :]
    return f.sum() * np.prod([g[1] - g[0] for g, _, _ in G])


def t06(bad=False):
    """its own light: cos^2 u is nought once between any two neighbours, in law A and in law B, melted or not; so as
    many lights as places.  How strong it is there beside ours, by own metre, and what that does to nuclei"""
    cuts = []
    for e in (.02, .3, 3.):
        r = row(.1, e, 3)
        cuts.append([int(((np.cos(r["u"][:-1]) * np.cos(r["u"][1:]) < 0) & (r["u"][:-1] > a * math.pi)
                          & (r["u"][1:] < (a + (1 if not bad else 2)) * math.pi)).sum()) for a in (0, 1, 2)][:2])
    weak = {}
    for X in (5.6, 12, 17.8, 40):
        t = thick(X)
        e = small(t, .15)
        weak[X] = light(t, e, 1) / light(t, e, 0)
    k = 2 * math.pi / (7 * .04)
    return all(c == [1, 1] for c in cuts) and near(weak[17.8], 1.10, .01) and near(weak[12], 1.17, .02), \
        dict(weak=weak, nuclei={X: math.exp(-k * (x - 1)) for X, x in weak.items()})


# ---------------------------------------------------------------- the reach
def t07(bad=False):
    """Einstein's law in the bulk of eight: its next term counts as the bend squared, R_abcd R^abcd x grain^4.  The
    empty bulk with three walls: 2 D (D - 1) (3/a^2)^2 = 1008/X^4.  Where we stand, in the middle of three walls of
    half thickness 1/M, it is 108 M^2/X^4; in the room beyond the place (k1, k2, k3) 112 (sum (2 k + 1)^2)^2/X^4.
    Row M1's mark is 1 in 100"""
    D, g = 8, np.diag([-1.] + [1.] * 7)
    R = np.einsum("ac,bd->abcd", g, g) - np.einsum("ad,bc->abcd", g, g)
    up = np.einsum("abcd,ae,bf,cg,dh->efgh", R, g, g, g, g)
    n = float((R * up).sum()) * 9 * (1 if not bad else 2)
    X = lambda m: (n / m) ** .25
    gr = lambda x: math.sqrt(x / C8)
    P = np.diag([0., 0, 0, 0, 0, 1, 1, 1])                   # second slopes of Om there, in M/a^2; Om = 1, level
    Q = np.einsum("ac,bd->abcd", g, P)
    Q = Q - Q.transpose(0, 1, 3, 2) - Q.transpose(1, 0, 2, 3) + Q.transpose(1, 0, 3, 2)
    c = float((Q * np.einsum("abcd,ae,bf,cg,dh->efgh", Q, g, g, g, g)).sum())
    here = lambda X: c / (thick(X) ** 2 * X ** 4)
    far = lambda q: (n / 9) * sum((2 * abs(k) + 1) ** 2 for k in q) ** 2
    good = {x: sum(far(q) <= x ** 4 for q in itertools.product(range(-9, 10), repeat=3)) for x in (5.7, 12, 17.8, 20.5)}
    return near(n, 1008, 1e-9) and good[17.8] == 33 and near(n / gr(1.53) ** 4, 112, .01) and near(n / gr(6) ** 4,
        7.3, .02) \
        and near(C8 * X(.01) ** 2, 162, .005) and near(c, 108, 1e-9), dict(
        beyond_n=far((1, 0, 0)) ** .25, good=good, here={x: here(x) for x in (3.43, 5.6, 12, 17.8)},
            here_one=brentq(lambda x: here(x) - 1, 1, 99),
        here_hundred=brentq(lambda x: here(x) - .01, 1, 999), n=n, one=X(1), hundred=X(.01), l5=C8 * X(.01) ** 2,
            top=gr(215),
                                                  top_mark=n / gr(215) ** 4)


XS = (1.73, 3.43, 5.6, 10, 12, 17.8, 20.5)


def t08(bad=False):
    """two or one: a dip stays between them while e < 1; so R under strength(t, 1).  e for some R; strengths g"""
    first = {X: strength(thick(X), 1) for X in XS}
    es = {X: [small(thick(X), R) for R in RS] for X in XS}
    gs = {g: [strength(thick(X, g), 1) for X in (5.6, 17.8)] for g in (.01, 1, 100)}
    span = {X: [strength(thick(X), e) for e in (.3, .1, .03, .01, .001)] for X in (12, 17.8)}
    return near(first[17.8], .61, .01) and near(first[5.6], .264, .01) and first[1.73] < (.03 if not bad else .001) \
        and all(x < 1 for x in es[12]), dict(first=first, e=es, g=gs, span=span)


def slice_off(t, G2=2.):
    """a wall of law B (e = 0) far out from the crossing, where two other walls bend it: its own bend squared comes out
    G2 (1 + d), not G2, if the fields feel one another by gravity only"""
    M = 1 / t
    f2 = 6 / M

    def run(k2):
        s = M * M + 42 * (k2 - G2) / f2
        if s <= 0:
            return False

        def F(w, q):
            u, p, A_, B = q
            return [p, -7 * B * p - (f2 * M * M + 42) * math.sin(u) * math.cos(u) / f2, B,
                    -f2 * p * p / 6 + k2 * math.exp(-2 * A_)]
        over, back = (lambda w, q: q[0] - math.pi / 2 - .3), (lambda w, q: q[1] + 1e-3)
        over.terminal = back.terminal = True
        r = solve_ivp(F, (0, 6), [0, math.sqrt(s), 0, 0], events=(over, back), rtol=1e-10, atol=1e-12)
        return len(r.t_events[0]) > 0
    lo, hi = .3 * G2, 1.7 * G2
    for _ in range(45):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if run(m) else (m, hi)
    return lo / G2 - 1


def t09(bad=False):
    """how well law B crosses: the misfit goes with the thickness, some hundredths, and to nought for thin walls"""
    d = {X: slice_off(thick(X) * (1 if not bad else 0.01)) for X in (5.6, 12, 17.8, 200)}
    return .06 < d[17.8] < .1 and d[5.6] > d[12] > d[17.8] > d[200] > 0 and d[200] < .02, d


def t10(bad=False):
    """what moves with the reach"""
    out = {}
    for X in XS:
        a, l8 = [C8 * X * X * q for q in L5], [C8 * X * q for q in L5]
        px = 2 * X / math.sqrt(3)
        n = math.sqrt(2 / 15) * px ** 3
        out[X] = dict(al5=C8 * X * X, a=a, l8=l8, pixel=px, own=n, bits=n * n / (4 * math.log(2)),
                      strongest=[9 * e / 16 / q for e, q in zip(ELL, a)], N=[e * math.sqrt(3) / 2 / q for e, q in
                      zip(ELL, a)], field=[GEVM / (thick(X) * q) for q in a], hole=[r / q for r, q in zip(RH, a)],
                      end=176 * (C8 * X) ** 3, wave=[e / q for e, q in zip(ELL, l8)])
    r = out[1.73]
    return near(r["a"][0], 8.5e-27, .02) and near(out[3.43]["a"][1], 8.4e-25, .02) and near(r["pixel"], 2, .01) and \
        near(r["strongest"][0], 4.5e16 if not bad else 1e16, .03) and near(out[3.43]["end"], 944, .02), out


def t11(bad=False):
    """M's pixel of one qubit (606) against two places: the narrowest universe holds 0.114 X^6 bits on a face; one bit
    asks a reach of 1.43 grains, where two walls show only for R under 0.01"""
    c = 2 / 15 * (4 / 3) ** 3 / (4 * math.log(2)) * (1 if not bad else 2)
    one = c ** (-1 / 6)
    return near(one, 1.436, .005) and near(C8 * one ** 2, 1.05, .01), dict(c=c, one=one, first=strength(thick(one), 1),
                                                                          bits={X: c * X ** 6 for X in XS})


# ---------------------------------------------------------------- the places
def t12(bad=False):
    """the row by own metre, corners added as the shape adds them: places under one hole, their warmth and matter"""
    out, cnt = {}, {}
    om = lambda s, q: 1 + sum(math.exp(s * n * n) - 1 for n in q)
    for R in RS:
        s = .5 * math.log(1 / R)
        k = int(math.sqrt(math.log(1e8) / s))
        T = [om(s, q) for q in itertools.product(range(-k, k + 1), repeat=3)]
        cnt[R] = (sum(x <= 1e8 for x in T), 1 + 6 * k)
        sq = sum(x ** -4 for x in T) - (1 if not bad else 0)
        out[R] = (sq, (.107 / 7.45 / sq) ** .25)

    def full(R):
        s = .5 * math.log(1 / R)
        return sum(om(s, q) ** -4 for q in itertools.product((-1, 0, 1), repeat=3)) - 1 - .107 / 7.45
    alike = brentq(full, 1e-3, .2)
    return cnt[.15] == (729, 25) and near(out[.15][0], .182, .01), dict(count=cnt, sums=out, alike=alike,
        share={R: (1 / cnt[R][0], R ** -.5 / cnt[R][0]) for R in RS})


def fixed(gens, deg):
    """how many polynomials of one degree in (x, y) a set of 2 x 2 moves leaves alone"""
    rng = np.random.default_rng(5)
    P = rng.normal(size=(3 * deg + 6, 2))
    mon = lambda p: np.array([p[:, 0] ** (deg - j) * p[:, 1] ** j for j in range(deg + 1)]).T
    M = np.vstack([mon(P @ g.T) - mon(P) for g in gens])
    return deg + 1 - int((np.linalg.svd(M, compute_uv=False) > 1e-9).sum())


def t13(bad=False):
    """the light field as a pair: turned a third when the walls trade places, half when our plane's sides do.  Then
    nothing under the sixth power can hang on its angle, wherever the copies live; one wall unlike: from the second"""
    rot = lambda a: np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    sw = np.diag([1., -1.])
    all3 = [rot(2 * math.pi / 3), rot(math.pi if not bad else 0), sw]
    one = [rot(math.pi), sw]
    a = [fixed(all3, d) - (d % 2 == 0) for d in range(1, 7)]  # less the plain length, alike at every angle
    b = [fixed(one, d) - (d % 2 == 0) for d in range(1, 7)]
    no_side = [fixed(all3[:1] + [sw], d) - (d % 2 == 0) for d in range(1, 7)]
    return a == [0, 0, 0, 0, 0, 1] and b[1] == 1, dict(all3=a, one=b, no_side=no_side)


def t14(bad=False):
    """four alike?  In law A one form for all four gives our plane the walls' thickness in reaches, t/a x l; and by law
    B's e the next plane would lie some ten thicknesses behind ours"""
    t = {X: thick(X) for X in (12, 17.8)}
    plane = {X: [x * l for l in ELL] for X, x in t.items()}
    own = [thick(l / (C8 * 17.8 * q)) * l for l, q in zip(ELL, L5)]                       # at strength one in eight
    nxt = step(small(t[17.8], .15)) * 1e-19
    return min(plane[17.8]) / 1e-19 > (1e8 if not bad else 1e12) and max(own) < 1e-19, dict(plane=plane, own=own,
        next=nxt, over=[x / 1e-19 for x in plane[17.8]])


CHECKS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14]


def show(x):
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (k, show(v)) for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple)):
        return "(" + "; ".join(show(v) for v in x) + ")"
    return "%.3g" % x if isinstance(x, (float, np.floating)) else str(x)


def words():
    for f in CHECKS:
        print(f.__name__, show(f()[1]))


def lint(path):
    bad, L = 0, open(path, encoding="utf8").read().split("\n")
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); bad += 1
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at rest|still|static|quiet"
                     r"|motionless)", l):
            print("word, line %d: %s" % (i, l[:90])); bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    print("%d lines, %d words for M, %d faults" % (len(L) - (L[-1] == ""), n, bad))
    return bad == 0 and n <= 170 and len(L) <= 160


def lean(path):
    exe, src, here = "/root/sci/bin/lean/lean", open(path, encoding="utf8").read(), os.path.dirname(
        os.path.abspath(path))

    def run(t):
        f = tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, dir=here)
        f.write(t); f.close()
        r = subprocess.run([exe, f.name], capture_output=True, text=True, timeout=55)
        os.unlink(f.name)
        return r
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    bad = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " "), re.M)
    base = src.split("/- broken copies")[0]
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bad)
    print("broken copies refused: %d of %d" % (ref, len(bad)))
    return good.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        words(); return 0
    if a[0] in ("--lint", "--lean"):
        f, own = {"--lint": (lint, D68 + "THREE-950.md"), "--lean": (lean, HERE + "Three950.lean")}[a[0]]
        return 0 if f(a[1] if len(a) > 1 else own) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, FloatingPointError, ZeroDivisionError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            got = bool(f()[0])
            print(("ok   " if got else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split())[:150])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
