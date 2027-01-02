#!/usr/bin/env python3.11
"""laws_1098.py: own check of the equations printed in LAWS-NOW-1098.md (item 1098).

Each check is a function of `bad`. With bad = 0 it has to hold; with bad = 1 (and 2, where there is one) one sign,
factor or unit in the PRINTED equation is broken, and the check has to fail. Exact: whole fractions, no rounding, except
where "numbers" is said. Nothing is read from the record. Run: python3.11 -B laws_1098.py  (one thread, 44 s of work);
on a busy machine in two halves, each under a minute: laws_1098.py 1 (all but W3) and laws_1098.py 2 (W3 alone).

Engine: every field is a polynomial in the coordinates with whole-fraction coefficients, cut at a given degree, so that
all derivatives at the origin are exact. Signs - + ... +. Curvature: R^A_BCD = d_C Gam^A_DB - ..., a ball's is over 0.
"""
import random
import sys
import time
from fractions import Fraction as Fr
from itertools import product

import sympy as sp
from sympy import QQ, ring
from mpmath import mp, mpf, quad, besselj, bessely, exp, inf, pi as mpi, sqrt as msqrt

random.seed(1098)
mp.dps = 20


def rnd(a=3, b=5):
    return QQ(random.choice([-1, 1]) * random.randint(1, a), random.randint(1, b))


class Jets:
    """Polynomials in n coordinates, cut above degree N."""

    def __init__(self, n, N):
        self.n, self.N = n, N
        self.R, *self.x = ring(['x%d' % i for i in range(n)], QQ)

    def cut(self, p, N=None):
        N = self.N if N is None else N
        return self.R.from_dict({m: c for m, c in p.items() if sum(m) <= N})

    def mul(self, p, q):
        if not p or not q:
            return self.R.zero
        out = {}
        N = self.N
        ql = [(m, sum(m), c) for m, c in q.items()]
        for m1, c1 in p.items():
            d1 = sum(m1)
            for m2, d2, c2 in ql:
                if d1 + d2 <= N:
                    m = tuple(a + b for a, b in zip(m1, m2))
                    out[m] = out.get(m, 0) + c1 * c2
        return self.R.from_dict({m: c for m, c in out.items() if c})

    def inv1(self, p):
        """1/p for a polynomial with p(0) != 0."""
        c = p.coeff(1)
        u = p * (QQ(1) / c) - 1
        out, t = self.R.one, self.R.one
        for _ in range(self.N):
            t = self.mul(t, -u)
            out = out + t
        return out * (QQ(1) / c)

    def d(self, p, i):
        return p.diff(self.x[i])

    def at0(self, p):
        return Fr(int(QQ(p.coeff(1)).numerator), int(QQ(p.coeff(1)).denominator)) if p else Fr(0)

    def inv(self, G):
        """inverse of a matrix of polynomials, by series about its value at the origin."""
        n = len(G)
        G0 = sp.Matrix(n, n, lambda i, j: sp.Rational(str(self.at0(G[i][j]))))
        I0 = G0.inv()
        I = [[self.R(QQ(int(I0[i, j].p), int(I0[i, j].q))) for j in range(n)] for i in range(n)]
        for _ in range(4):
            if 2 ** _ > self.N:
                break
            A = self.mm(G, I)
            B = [[(2 if i == j else 0) - A[i][j] for j in range(n)] for i in range(n)]
            I = self.mm(I, B)
        return I

    def mm(self, A, B):
        n = len(A)
        Z = self.R.zero
        out = [[Z] * n for _ in range(n)]
        for i in range(n):
            for k in range(n):
                if A[i][k]:
                    for j in range(n):
                        if B[k][j]:
                            out[i][j] = out[i][j] + self.mul(A[i][k], B[k][j])
        return out


class Geo:
    """Shape: metric G (matrix of polynomials in J), coordinates used: all n of len(G); those past J.n don't matter."""

    def __init__(self, J, G):
        self.J, self.G, self.D = J, G, len(G)
        D, Z = self.D, J.R.zero
        self.Gi = J.inv(G)
        dG = [[[J.d(G[a][b], c) if c < J.n else Z for c in range(D)] for b in range(D)] for a in range(D)]
        low = [[[(dG[a][b][c] + dG[a][c][b] - dG[b][c][a]) * QQ(1, 2) for c in range(D)] for b in range(D)]
               for a in range(D)]
        self.low = low
        self.Gam = [[[self.up1(low, a, b, c) for c in range(D)] for b in range(D)] for a in range(D)]

    def up1(self, low, a, b, c):
        s = self.J.R.zero
        for e in range(self.D):
            if self.Gi[a][e] and low[e][b][c]:
                s = s + self.J.mul(self.Gi[a][e], low[e][b][c])
        return s

    def dd(self, p, c):
        return self.J.d(p, c) if c < self.J.n else self.J.R.zero

    def riem_up(self, a, b, c, d):
        g, J = self.Gam, self.J
        s = self.dd(g[a][d][b], c) - self.dd(g[a][c][b], d)
        for e in range(self.D):
            if g[a][c][e] and g[e][d][b]:
                s = s + J.mul(g[a][c][e], g[e][d][b])
            if g[a][d][e] and g[e][c][b]:
                s = s - J.mul(g[a][d][e], g[e][c][b])
        return s

    def ricci(self):
        D, J, Z = self.D, self.J, self.J.R.zero
        tr = []
        for b in range(D):
            s = Z
            for a in range(D):
                s = s + self.Gam[a][a][b]
            tr.append(s)
        out = [[Z] * D for _ in range(D)]
        for b in range(D):
            for d in range(b, D):
                s = -self.dd(tr[b], d)
                for a in range(D):
                    s = s + self.dd(self.Gam[a][b][d], a)
                    if tr[a] and self.Gam[a][b][d]:
                        s = s + J.mul(tr[a], self.Gam[a][b][d])
                    for e in range(D):
                        if self.Gam[a][d][e] and self.Gam[e][a][b]:
                            s = s - J.mul(self.Gam[a][d][e], self.Gam[e][a][b])
                out[b][d] = out[d][b] = s
        return out

    def riem_low(self):
        D, J, Z = self.D, self.J, self.J.R.zero
        R = {}
        up = {}
        for a, b, c, d in product(range(D), repeat=4):
            if c < d:
                up[a, b, c, d] = self.riem_up(a, b, c, d)
        for a, b, c, d in product(range(D), repeat=4):
            if c < d:
                s = Z
                for e in range(D):
                    if self.G[a][e] and up[e, b, c, d]:
                        s = s + J.mul(self.G[a][e], up[e, b, c, d])
                R[a, b, c, d] = s
                R[a, b, d, c] = -s
        for a, b, c in product(range(D), repeat=3):
            R[a, b, c, c] = Z
        return R

    def cov(self, T, r):
        """covariant slope of a tensor with r lower places: T[i...] -> out[c, i...]."""
        D, J = self.D, self.J
        out = {}
        for idx in product(range(D), repeat=r):
            for c in range(D):
                s = self.dd(T[idx], c)
                for p in range(r):
                    for e in range(D):
                        g = self.Gam[e][c][idx[p]]
                        if g:
                            t = T[idx[:p] + (e,) + idx[p + 1:]]
                            if t:
                                s = s - J.mul(g, t)
                out[(c,) + idx] = s
        return out


CHECKS = []


def check(name, nbad=1):
    def deco(f):
        CHECKS.append((name, f, nbad))
        return f
    return deco


# ---------------------------------------------------------------- the law of the eight, from one action
def jet_syms(name, k):
    return sp.symbols(' '.join('%s_%d' % (name, i) for i in range(k)))


def Dy(expr, chain):
    """total slope along y; chain: list of tuples of symbols (value, slope, second slope, ...)."""
    s = 0
    for t in chain:
        for i in range(len(t) - 1):
            s += sp.diff(expr, t[i]) * t[i + 1]
    return s


class EightAction:
    """All 7 directions along a cut and the way off it: ds2 = sum eps_i e^(2 a_i(y)) dx_i2 + n(y)2 dy2; two turning
    fields p, q with a stiffness that isn't flat, a hill V, light with strength f: F_12 = b (magnetic, even), F_y3 =
    w'(y), F_y0 = u'(y). The action is varied outright; nothing of (B1) is used."""

    def __init__(self):
        self.k = sp.Symbol('kappa', positive=True)
        self.a = [jet_syms('a%d' % i, 3) for i in range(7)]
        self.n = jet_syms('n', 2)
        self.p, self.q = jet_syms('p', 3), jet_syms('q', 3)
        self.w, self.u = jet_syms('w', 3), jet_syms('u', 3)
        self.b = sp.Symbol('b')
        self.chain = self.a + [self.n, self.p, self.q, self.w, self.u]
        p, q = self.p[0], self.q[0]
        self.gam = sp.Matrix([[1 + p**2, p * q / 3], [p * q / 3, 2 + q]])
        self.V = -3 + p**2 * q - q**3 / 2 + p
        self.f = 1 + p / 2 + q**2
        self.eps = [-1, 1, 1, 1, 1, 1, 1]
        a, n = self.a, self.n
        rootG = n[0] * sp.exp(sum(t[0] for t in a))
        H = [t[1] / n[0] for t in a]
        dH = [t[2] / n[0]**2 - t[1] * n[1] / n[0]**3 for t in a]
        S1, S2 = sum(H), sum(h**2 for h in H)
        # curvature of such a shape, by the two-planes rule: R = -(2 sum H' + sum H^2 + (sum H)^2)
        self.R = -(2 * sum(dH) + S2 + S1**2)
        e = [sp.exp(-2 * t[0]) for t in a]
        self.F2 = 2 * (self.b**2 * e[1] * e[2] + self.w[1]**2 * e[3] / n[0]**2 - self.u[1]**2 * e[0] / n[0]**2)
        v = sp.Matrix([self.p[1], self.q[1]])
        self.kin = (v.T * self.gam * v)[0] / n[0]**2
        self.L = rootG * (self.R / (2 * self.k) - self.kin / 2 - self.V - self.f * self.F2 / 4)
        self.rootG, self.H, self.dH, self.e = rootG, H, dH, e

    def EL(self, t):
        L = self.L
        s = sp.diff(L, t[0]) - Dy(sp.diff(L, t[1]), self.chain)
        if len(t) > 2:
            s += Dy(Dy(sp.diff(L, t[2]), self.chain), self.chain)
        return s


_EA = None


def EA():
    global _EA
    if _EA is None:
        _EA = EightAction()
    return _EA


def point(E, more=()):
    """random whole-fraction values for every symbol; e^a is kept as a number of its own."""
    sub = {}
    for t in E.chain:
        for i, s in enumerate(t):
            sub[s] = sp.Rational(random.randint(-4, 4) or 1, random.randint(1, 3))
    for t in E.a:
        sub[t[0]] = sp.log(sp.Rational(random.randint(1, 4), random.randint(1, 3)))
    sub[E.n[0]] = sp.Rational(random.randint(1, 5), random.randint(1, 3))
    sub[E.b] = sp.Rational(random.randint(1, 4), 3)
    sub[E.k] = sp.Rational(random.randint(1, 4), 3)
    return sub


def b1_residue(E, bad=0):
    """R_AB less the right side of (B1), one place up, the eight parts on the slant: 7 + the one off the cut."""
    c3 = sp.Rational(1, 6 if bad == 1 else 3)
    c12 = sp.Rational(1, 4 if bad == 2 else 12)
    n, H, dH, e, k = E.n, E.H, E.dH, E.e, E.k
    S1 = sum(H)
    FF = [0] * 8
    yy3 = E.w[1]**2 * e[3] / n[0]**2
    yy0 = -E.u[1]**2 * e[0] / n[0]**2
    mag = E.b**2 * e[1] * e[2]
    FF[1] = FF[2] = mag
    FF[3], FF[0], FF[7] = yy3, yy0, yy3 + yy0
    res = []
    for i in range(8):
        ric = -(dH[i] + H[i] * S1) if i < 7 else -(sum(dH) + sum(h**2 for h in H))
        kin = E.kin if i == 7 else 0
        res.append(ric - k * (kin + c3 * E.V + E.f * (FF[i] - c12 * E.F2)))
    return res


@check("B1  the 8 parts on the slant = what the action gives (hill, stiffness, light at once)", 2)
def c_b1(bad):
    E = EA()
    res = b1_residue(E, bad)
    tr = sum(res)
    for _ in range(2):
        sub = point(E)
        for i in range(8):
            # varying e^(2a_i) by da_i: dS = -(rootG/k)(R^i_i - R/2 - k T^i_i) da_i ;  n: the same with dn/n
            t = E.a[i] if i < 7 else E.n
            lhs = E.EL(t) * (1 if i < 7 else E.n[0])
            rhs = -(E.rootG / E.k) * (res[i] - tr / 2)
            if sp.nsimplify(sp.simplify((lhs - rhs).subs(sub))) != 0:
                return False
    return True


@check("B2  each turning field's law = what the action gives (stiffness not flat)", 2)
def c_b2(bad):
    E = EA()
    p, q = E.p, E.q
    X, gi = [p[0], q[0]], E.gam.inv()
    v, acc = [p[1], q[1]], [p[2], q[2]]
    n = E.n
    Gam = [[[sum(gi[i, l] * (sp.diff(E.gam[l, j], X[k]) + sp.diff(E.gam[l, k], X[j]) - sp.diff(E.gam[j, k], X[l]))
                 for l in range(2)) / 2 for k in range(2)] for j in range(2)] for i in range(2)]
    s = {1: -1}.get(bad, 1)
    quarter = sp.Rational(1, 2 if bad == 2 else 4)
    lhs, rhs = [], []
    for i in range(2):
        box = acc[i] / n[0]**2 - v[i] * n[1] / n[0]**3 + v[i] / n[0] * sum(E.H)
        lhs.append(box + sum(Gam[i][j][k] * v[j] * v[k] for j in range(2) for k in range(2)) / n[0]**2)
        rhs.append(sum(gi[i, j] * (s * sp.diff(E.V, X[j]) + quarter * sp.diff(E.f, X[j]) * E.F2) for j in range(2)))
    for _ in range(2):
        sub = point(E)
        for i, t in enumerate((E.p, E.q)):
            el = E.EL(t)
            mine = E.rootG * sum(E.gam[i, j] * (lhs[j] - rhs[j]) for j in range(2))
            if sp.nsimplify(sp.simplify((el - mine).subs(sub))) != 0:
                return False
    return True


@check("B3a light's law, slope of (f F), = what the action gives", 1)
def c_b3a(bad):
    E = EA()
    n = E.n
    fac = 1 if bad else E.f
    flow = E.rootG * fac * E.w[1] * E.e[3] / n[0]**2          # rootG f F^(y3)
    for _ in range(2):
        sub = point(E)
        if sp.nsimplify(sp.simplify((E.EL(E.w) - Dy(flow, E.chain)).subs(sub))) != 0:
            return False
    return True


@check("B3b in our four it is Maxwell's law: F_i0 = E_i/c, slope of F^AB = -mu0 j^B, j0 = c x charge", 1)
def c_b3b(bad):
    t, x, y, z, c, mu = sp.symbols('t x y z c mu0', positive=True)
    X = (x, y, z)
    phi = x**2 * y + t * z * x - z**3 * t**2
    A = (y * z * t**2 + x**3, x * t * z**2, x * y**2 - t**3 * y)
    dd = lambda g, i: sp.diff(g, t) / c if i == 0 else sp.diff(g, X[i - 1])
    low = (-phi / c,) + A
    F = [[dd(low[b], a) - dd(low[a], b) for b in range(4)] for a in range(4)]
    eta = (-1, 1, 1, 1)
    Ef = [-sp.diff(phi, X[i]) - sp.diff(A[i], t) for i in range(3)]
    B = [sp.diff(A[2], y) - sp.diff(A[1], z), sp.diff(A[0], z) - sp.diff(A[2], x), sp.diff(A[1], x) - sp.diff(A[0], y)]
    eps0 = 1 / (mu * c**2)
    rho = eps0 * sum(sp.diff(Ef[i], X[i]) for i in range(3))
    curl = [sp.diff(B[2], y) - sp.diff(B[1], z), sp.diff(B[0], z) - sp.diff(B[2], x),
            sp.diff(B[1], x) - sp.diff(B[0], y)]
    j = [c * rho] + [(curl[i] - sp.diff(Ef[i], t) / c**2) / mu for i in range(3)]
    sgn = 1 if bad else -1
    ok = all(sp.expand(F[i + 1][0] - Ef[i] / c) == 0 for i in range(3))
    for b in range(4):
        s = sum(dd(eta[a] * eta[b] * F[a][b], a) for a in range(4))
        ok = ok and sp.expand(s - sgn * mu * j[b]) == 0
    # the push on a charge: U.grad U = (q/mc) F.U, U = (1, v/c) for slow ones: q(E + v x B)/(m c2)
    v, qm = sp.symbols('v1:4'), sp.Symbol('qm')
    U = (1,) + tuple(w / c for w in v)
    vxB = (v[1] * B[2] - v[2] * B[1], v[2] * B[0] - v[0] * B[2], v[0] * B[1] - v[1] * B[0])
    for i in range(3):
        ok = ok and sp.expand(qm / c * sum(F[i + 1][b] * U[b] for b in range(4)) - qm * (Ef[i] + vxB[i]) / c**2) == 0
    return bool(ok)


@check("B1m the crowd's part: M_AB - M G_AB/6, by an even crowd at rest in a growing eight", 1)
def c_b1m(bad):
    t = sp.Symbol('t', positive=True)
    a = t**sp.Rational(2, 7)
    h, acc = sp.diff(a, t) / a, sp.diff(a, t, 2) / a
    rho = 21 * h**2                                            # from the law's own start rule; thins as 1/a^7
    ok = sp.simplify(sp.diff(rho * a**7, t)) == 0
    c6 = sp.Rational(1, 2 if bad else 6)
    M = -rho
    ok = ok and sp.simplify(-7 * acc - (rho - c6 * M * (-1))) == 0
    return bool(ok and sp.simplify(acc + 6 * h**2 - (0 - c6 * M)) == 0)


@check("B5  the start rule holds on every later cut if it holds on one", 1)
def c_b5(bad):
    E = EA()
    res = b1_residue(E)
    C = res[7] - sum(res) / 2                                   # (R_AB - R G_AB/2 - k T_AB) N^A N^B
    if bad:
        C = C + E.k * E.V / 3
    ok = True
    for t in E.a:                                               # no second slope in it: a rule on the start
        ok = ok and sp.simplify(sp.diff(C, t[2])) == 0
    p, q = E.p, E.q
    unk = [t[2] for t in E.a] + [p[2], q[2], E.w[2], E.u[2]]
    eqs = [res[i] for i in range(7)] + [E.EL(t) / E.rootG for t in (p, q, E.w, E.u)]
    for _ in range(1):
        sub = point(E)
        sub2 = {s: v for s, v in sub.items() if s not in unk}
        sub2[E.n[0]], sub2[E.n[1]] = sp.Integer(1), sp.Integer(0)
        sol = sp.solve([sp.nsimplify(sp.simplify(e.subs(sub2))) for e in eqs], unk, dict=True)[0]
        dC = Dy(C, E.chain).subs(sub2)
        Cv = C.subs(sub2)
        S1 = sum(E.H).subs(sub2)
        val = sp.nsimplify(sp.simplify(dC.subs(sol) + 2 * S1 * Cv))
        ok = ok and val == 0
    return bool(ok)


def conf_eight(J, F):
    """our four flat + four hidden ways (the coordinates of J), all over F squared."""
    Fi = J.inv1(F)
    w = J.mul(Fi, Fi)
    eta = (1, 1, 1, 1, 1, 1, 1, -1)
    return [[w * eta[i] if i == j else J.R.zero for j in range(8)] for i in range(8)]


@check("1057 hill and stiffness read off the shape: all 36 parts, any pace in four ways at once", 2)
def c_1057(bad):
    J = Jets(4, 2)
    F = J.R.one * 2
    for i in range(4):
        F = F + J.x[i] * rnd()
        for j in range(i, 4):
            F = F + J.x[i] * J.x[j] * rnd()
    g = Geo(J, conf_eight(J, F))
    ric = g.ricci()
    F0 = J.at0(F)
    d1 = [J.at0(J.d(F, i)) for i in range(4)]
    d2 = [[J.at0(J.d(J.d(F, i), j)) for j in range(4)] for i in range(4)]
    lap, sl = sum(d2[i][i] for i in range(4)), sum(v * v for v in d1)
    kV = 3 * (F0 * lap - (6 if bad == 1 else 7) * sl)
    six = 4 if bad == 2 else 6
    for a in range(8):
        for b in range(8):
            turn = six * d2[a][b] / F0 if a < 4 and b < 4 else 0
            hill = kV / 3 * J.at0(g.G[a][b])
            if J.at0(ric[a][b]) != turn + hill:
                return False
    return True


@check("R   mean bend = k8 (slopes2 + 8V/3 + f F2/3 - M/3)", 1)
def c_trace(bad):
    k, kin, V, fF, M = sp.symbols('k kin V fF M')
    tr = k * (kin + sp.Rational(8, 3) * V + fF - sp.Rational(8, 12) * fF + M - sp.Rational(8, 6) * M)
    return sp.expand(tr - k * (kin + 8 * V / 3 + fF / (2 if bad else 3) - M / 3)) == 0


@check("972 gravity's wave across the hidden ways: U, and its held wave F^-3", 2)
def c_kernel(bad):
    y = sp.symbols('y1:5')
    F = sp.Function('F')(*y)
    psi = sp.Function('psi')(*y)
    w = sp.Symbol('w')
    grad2 = sum(sp.diff(F, t)**2 for t in y)
    lap = lambda s: sum(sp.diff(s, t, 2) for t in y)
    U = (6 if bad == 1 else 12) * grad2 / F**2 - 3 * lap(F) / F
    h = psi * F**3                                              # a small ripple of our four: box h = 0 in F^-2(flat)
    box = sum(sp.diff(F**-6 * sp.diff(h, t), t) for t in y) + F**-6 * w**2 * h
    ok = sp.simplify(sp.expand(-box * F**3 - (-lap(psi) + U * psi - w**2 * psi))) == 0
    held = F**(-2 if bad == 2 else -3)
    return bool(ok and sp.simplify(-lap(held) + U * held) == 0)


@check("B6/N3 room: our four's share of the action = W2 rootg, light's = f rootg with no W", 1)
def c_room(bad):
    # our four: a sky that grows evenly, pace W(y), one wide way; only the part with H2 in it counts
    J = Jets(2, 2)                                              # x0 = time, x1 = y
    H = QQ(2, 3)
    a2 = J.cut(1 + 2 * H * J.x[0] + 2 * H**2 * J.x[0]**2)       # e^(2Ht)
    W = 2 + J.x[1] * QQ(1, 3) + J.x[1]**2 * QQ(1, 5)
    W2 = J.mul(W, W)
    out = []
    for HH in (0, 1):
        s = a2 if HH else J.R.one
        d = [-W2, J.R.one] + [J.mul(W2, s)] * 3
        G = [[d[i] if i == j else J.R.zero for j in range(5)] for i in range(5)]
        g = Geo(J, G)
        r = g.ricci()
        out.append(sum(J.at0(g.Gi[i][i]) * J.at0(r[i][i]) for i in range(5)))
    W0 = J.at0(W)
    four = 12 * Fr(4, 9)                                        # R of our four's own shape
    power = 4 if bad else 2
    ok = (out[1] - out[0]) * W0**4 == four * W0**power
    return ok and W0**4 * (1 / W0**2)**2 == 1                   # light: rootG x G^-1 x G^-1, W drops out


@check("638 room of four even ways: 16 a1a2a3a4/120, so G = 15 G8/(2 l a^3)", 1)
def c_638(bad):
    u = sp.symbols('u1:5', positive=True)
    s = (1 + sum(u))**(-6)
    for t in u:
        s = sp.integrate(s, (t, 0, sp.oo))
    room = 16 * s                                               # times a1 a2 a3 a4
    fac = sp.Rational(5 if bad else 15, 2)
    return room == sp.Rational(16, 120) and 1 / room == fac


@check("638 own constant -21 sum 1/a2 over k8, each turn's push 12/(k8 a) at any width", 1)
def c_638b(bad):
    y, eps, a = sp.symbols('y epsilon a', positive=True)
    F = 1 + eps * sp.log(sp.cosh(y / eps)) / a                  # a turn of any width eps
    kturn = 6 * sp.diff(F, y, 2) / F
    kV = 3 * (F * sp.diff(F, y, 2) - 7 * sp.diff(F, y)**2)
    far = -21 / a**2
    ok = sp.simplify(sp.limit(kV.rewrite(sp.exp), y, sp.oo) - far) == 0
    push = sp.simplify((kturn * F**2 / 2 + kV + 21 * sp.diff(F, y)**2) / F)     # weight on own rulers, along y
    want = (6 if bad else 12) / a
    tot = sp.integrate(sp.simplify(push * 1).rewrite(sp.exp).simplify(), (y, 0, sp.oo)) * 2
    return bool(ok and sp.simplify(tot - want) == 0)


# ---------------------------------------------------------------- the law of five, and at the plane
def five(k5, L5, T):
    """R_AB by (A1) in an orthonormal frame, T: list of the 5 eigen-pushes T^A_A."""
    tr = sum(T)
    return [k5 * (t - Fr(1, 3) * tr) + Fr(2, 3) * L5 for t in T]


@check("A1  five directions: even bend, and a growing five with matter", 2)
def c_a1(bad):
    third = Fr(1, 2) if bad == 1 else Fr(1, 3)
    tw = Fr(1, 3) if bad == 2 else Fr(2, 3)
    # even bend: F = 1 + y/l, constant -6/l2, R^A_A = -4/l2
    l = Fr(3, 2)
    ok = tw * (-6 / l**2) == -4 / l**2
    # growing, flat rooms: R^0_0 = 4(h' + h2), R^i_i = h' + 4 h2 ; start rule 6 h2 = k rho + L
    h, hd, k5, L = Fr(2, 3), Fr(-5, 7), Fr(4, 5), Fr(1, 9)
    rho = (6 * h**2 - L) / k5
    p = (-3 * hd - k5 * rho) / k5                               # from rho' = -4h(rho+p)
    T = [-rho, p, p, p, p]
    tr = sum(T)
    rhs = [k5 * (t - third * tr) + tw * L for t in T]
    return ok and rhs[0] == 4 * (hd + h * h) and rhs[1] == hd + 4 * h * h


@check("A2, A3, N2  plane that grows in unlike sides: jump, kept weight, and our own four's law", 4)
def c_plane(bad):
    # sides with bends k1, k2; the plane's sky grows at H, changing at Hd.  s_i = root(H2 + k_i2) whole fractions
    H, k1, k2, Hd, k5 = Fr(12), Fr(5), Fr(9), Fr(-7, 3), Fr(3, 4)
    s1, s2 = Fr(13), Fr(15)
    # plane's bend in side i, mixed: rooms s, time s + Hd/s ;  off the plane: right -s1.., left +s2..
    Kp = [-(s1 + Hd / s1)] + [-s1] * 3
    Km = [+(s2 + Hd / s2)] + [+s2] * 3
    jump = [a - b for a, b in zip(Kp, Km)]
    mean = [(a + b) / 2 for a, b in zip(Kp, Km)]
    # (A2) solved for S:  S = -( [K] - [K]h )/k5
    tr = sum(jump)
    S = [-(j - tr) / k5 for j in jump]
    trS = sum(S)
    thr = Fr(1, 4) if bad == 1 else Fr(1, 3)
    ok = all(j == -k5 * (s - thr * trS) for j, s in zip(jump, S))
    # (A3): S^ab<K_ab> = [T_ss], the bulk's constant counted in T: T_ss = -L/k5 = +6 k2/k5
    L1, L2 = -6 * k1**2, -6 * k2**2
    lhs = sum(a * b for a, b in zip(S, mean))
    ok = ok and lhs == (0 if bad == 4 else -(L1 - L2) / k5)       # bad 4: the constant's step left out
    # kept: weight S_00 = E, push P: E' = -3H(E+P); E = 3(s1+s2)/k5, E' = 3 H Hd(1/s1+1/s2)/k5
    E, P = -S[0], S[1]
    ok = ok and 3 * H * Hd * (1 / s1 + 1 / s2) / k5 == -3 * H * (E + P)
    # (N2) with any split of S into push sigma and matter t
    sig = Fr(7)
    t = [x + sig for x in S]
    tt = sum(t)
    t2 = sum(x * x for x in t)
    Kn = k5**2 * sig / (3 if bad == 2 else 6)
    Ln = k5**2 * sig**2 / 12 + (L1 + L2) / 4
    Km_, K2 = sum(mean), sum(x * x for x in mean)
    Ein = [-3 * H**2] + [-(2 * Hd + 3 * H**2)] * 3
    for i in range(4):
        pi_ = tt * t[i] / 12 - t[i]**2 / 4 + (3 * t2 - tt**2) / 24
        Q = Km_ * mean[i] - mean[i]**2 - (Km_**2 - K2) / 2
        if bad == 3:
            Q = -Q
        if Ein[i] != -Ln + Kn * t[i] + k5**2 * pi_ + Q:
            ok = False
    return ok


@check("A2b lone plane's push: 6 c4/(8 pi G5 l) = 3c4/(4 pi G l2), G = G5/l", 1)
def c_push(bad):
    k5, l, G5, c = sp.symbols('k5 l G5 c', positive=True)
    sig = sp.Symbol('sig')
    k = 1 / l                                                   # sides bend alike: [K_ab] = -2k h_ab
    sol = sp.solve(-2 * k + k5 * (-sig + 4 * sig / 3), sig)[0]
    sol = sol.subs(k5, 8 * sp.pi * G5 / c**4)
    y = sp.Symbol('y', positive=True)
    room = 2 * sp.integrate(sp.exp(-2 * y / l), (y, 0, sp.oo))
    G = G5 / room
    want = (3 if not bad else 6) * c**4 / (4 * sp.pi * G * l**2)
    return sp.simplify(sol - want) == 0


@check("N1  a place's own curvature in eight: any surface in four ways off it", 1)
def c_gauss(bad):
    J = Jets(2, 3)
    x, y = J.x
    off = [x**2 * rnd() + x * y * rnd() + y**2 * rnd() + x * rnd() + y * rnd() for _ in range(4)]
    d = lambda p, i: J.d(p, i)
    h = [[(1 if i == j else 0) + sum((J.mul(d(o, i), d(o, j)) for o in off), J.R.zero) for j in range(2)]
         for i in range(2)]
    g = Geo(J, h)
    R = J.at0(g.riem_low()[0, 1, 0, 1])
    # bend: second slopes of the place less their part along it; flat room outside
    X1 = [[Fr(int(i == a)) for i in range(2)] + [J.at0(d(o, a)) for o in off] for a in range(2)]
    X2 = {(a, b): [Fr(0)] * 2 + [J.at0(d(d(o, a), b)) for o in off] for a in range(2) for b in range(2)}
    hi = [[J.at0(g.Gi[i][j]) for j in range(2)] for i in range(2)]
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))

    def perp(u):
        co = [dot(u, X1[a]) for a in range(2)]
        return [u[i] - sum(hi[a][b] * co[a] * X1[b][i] for a in range(2) for b in range(2)) for i in range(6)]
    K = {ab: perp(v) for ab, v in X2.items()}
    val = dot(K[0, 0], K[1, 1]) - dot(K[0, 1], K[1, 0])
    return R == (-val if bad else val)


@check("N4  gravity close up, even bend, one wide way: 2(l/r)2/3 far, (4/3pi) l/r near (numbers)", 1)
def c_near(bad):
    f43 = mpf(1 if bad else 4) / 3

    def extra(r):                                               # r in units of l; own waves' strength at the plane
        dens = lambda m: 2 / (mpi**2 * m * (besselj(1, m)**2 + bessely(1, m)**2))
        pts = [mpf(0), mpf(1) / 10, 1, 5, 20, 100, 1000] if r < 1 else [mpf(0), 1 / (10 * r), 1 / r, 5 / r, 40 / r]
        return f43 * quad(lambda m: dens(m) * exp(-m * r) if m > 0 else mpf(0), pts + ([inf] if r < 1 else []))
    far, near = extra(mpf(300)), extra(mpf(1) / 300)
    return abs(far * 300**2 * 3 / 2 - 1) < 0.01 and abs(near / 300 * 3 * mpi / 4 - 1) < 0.03


@check("1053 a side with the next term: 6k2 - 12 al k4 = k5 (push along), plane: sum(3k - 4 al k3) = k5 push", 2)
def c_gb(bad):
    # ds2 = e^(2A) flat + n2 dy2 in five; own count of R and of the next term L2 = Riem2 - 4Ric2 + R2
    al, k5, n, e0, x = sp.symbols('alpha k5 n e0 x')
    A = jet_syms('A', 3)
    N = jet_syms('N', 2)
    h = A[1] / N[0]
    hd = (A[2] / N[0] - A[1] * N[1] / N[0]**2) / N[0]
    a, b = -(hd + h**2), -h**2                                  # two-planes with y; without
    R = 2 * (4 * a + 6 * b)
    Riem2 = 4 * (4 * a**2 + 6 * b**2)
    Ric2 = (4 * a)**2 + 4 * (a + 3 * b)**2
    L2 = sp.expand(Riem2 - 4 * Ric2 + R**2)
    Lg = sp.exp(4 * A[0]) * N[0] * ((R + al * L2) / (2 * k5) + e0)       # standing push e0 = -(standing weight)
    ch = [A, N]
    EL = sp.diff(Lg, N[0]) - Dy(sp.diff(Lg, N[1]), ch)
    val = sp.simplify(EL.subs({N[1]: 0, N[0]: 1}) * sp.exp(-4 * A[0]))
    k = A[1]
    f12, f4 = (24 if bad == 1 else 12), (3 if bad == 2 else 4)
    ok = sp.simplify(val * 2 * k5 - 2 * (k5 * e0 - 6 * k**2 + f12 * al * k**4)) == 0
    # across the plane: slope of A goes from +k to -k ; integrate the law of A there, push sig: L = -e^(4A) sig
    ELA = sp.diff(Lg, A[0]) - Dy(sp.diff(Lg, A[1]), ch) + Dy(Dy(sp.diff(Lg, A[2]), ch), ch)
    co = sp.diff(sp.expand(sp.simplify(ELA.subs({N[1]: 0, N[0]: 1}) * sp.exp(-4 * A[0]))), A[2])
    K = sp.Symbol('K', positive=True)
    step = sp.integrate(sp.expand(co).subs(A[1], x), (x, K, -K))         # = 4 sig
    return bool(ok and sp.simplify(step / 4 - 2 * (3 * K - f4 * al * K**3) / k5) == 0)


@check("P2  two strengths for two planes on one way: bodies draw with (4Gw - Gs)/3", 1)
def c_two(bad):
    x, l, k5 = sp.symbols('x l k5', positive=True)              # x: size of the second over the first ; G5 = 1 unit
    # print's far law (2) gives S = (l/2k) Int [ (1-x2) R - 6 (dx)2 ] ; own count of the pull by Brans and Dicke's rule
    for plane in (1, 2):
        Gs = 1 / l if plane == 1 else -1 / l
        Gw = 1 / (l * (1 - x**2)) if plane == 1 else 1 / (l * (1 / x**2 - 1))
        if plane == 1:
            Phi, kin = 1 - x**2, 6 / (4 * x**2)                 # 6 dx2 = kin dPhi2
        else:                                                   # told in the second's own size z = 1/x
            z = 1 / x
            Phi, kin = z**2 - 1, -6 / (4 * z**2)
        om = kin * Phi
        pull = (1 / (l * Phi)) * (2 * om + 4) / (2 * om + 3)
        mine = (4 * Gw - Gs) / 3 if not bad else (4 * Gw + Gs) / 3
        if sp.simplify(pull - mine) != 0:
            return False
    return True


# ---------------------------------------------------------------- gravity as a wave of the whole bulk
def bumpy(N):
    J = Jets(4, N)
    x = J.x
    G = [[J.R.zero] * 4 for _ in range(4)]
    dia = (-2, 1, 3, 1)
    for i in range(4):
        G[i][i] = J.R(QQ(dia[i])) + x[(i + 1) % 4] * rnd() + x[(i + 2) % 4] * x[i] * rnd() + x[(i + 1) % 4]**2 * rnd()
    G[0][1] = G[1][0] = x[2] * rnd() + x[3]**2 * rnd() + QQ(1, 3)
    G[2][3] = G[3][2] = x[0] * x[1] * rnd() + x[0] * rnd()
    if N > 2:
        G[1][1] = G[1][1] + x[0]**3 * rnd() + x[2]**2 * x[3] * rnd()
        G[2][2] = G[2][2] + x[1]**4 * rnd() + x[3]**3 * rnd()
    return J, Geo(J, G)


@check("W1  curvature's first law: its source is how matter changes from place to place", 1)
def c_w1(bad):
    J, g = bumpy(3)
    R = g.riem_low()
    S = {(b, d): p for b, row in enumerate(g.ricci()) for d, p in enumerate(row)}
    dR = g.cov(R, 4)
    dS = g.cov(S, 2)
    s = 1 if not bad else -1
    Gi = [[J.at0(v) for v in r] for r in g.Gi]
    z = {k: J.at0(v) for k, v in dR.items()}
    q = {k: J.at0(v) for k, v in dS.items()}
    for b, c, d in product(range(4), repeat=3):
        lhs = sum(Gi[a][e] * z[e, a, b, c, d] for a in range(4) for e in range(4))
        if lhs != s * (q[c, b, d] - q[d, b, c]):
            return False
        for e, a in product(range(4), repeat=2):
            if z[e, a, b, c, d] + z[a, b, e, c, d] + z[b, e, a, c, d] != 0:
                return False
    return True


@check("W2  the law as a wave law of the shape itself", 2)
def c_w2(bad):
    J, g = bumpy(2)
    D = range(4)
    ric = g.ricci()
    G0i = [[J.at0(v) for v in r] for r in g.Gi]
    H = []                                                      # H_A = -G^BC Gam_ABC (what the clocks and rulers are)
    for a in D:
        s = J.R.zero
        for b in D:
            for c in D:
                if g.Gi[b][c] and g.low[a][b][c]:
                    s = s - J.mul(g.Gi[b][c], g.low[a][b][c])
        H.append(s)
    dH = g.cov({(a,): H[a] for a in D}, 1)
    d1 = [[[J.at0(g.dd(g.G[a][b], c)) for b in D] for a in D] for c in D]
    lw = [[[J.at0(g.low[a][b][c]) for c in D] for b in D] for a in D]
    two = -2 if bad != 1 else 2
    for a in D:
        for b in D:
            lhs = sum(G0i[c][d] * J.at0(g.dd(g.dd(g.G[a][b], c), d)) for c in D for d in D)
            qu = Fr(0)
            for c, d, e, f in product(D, repeat=4):
                w = G0i[c][d] * G0i[e][f]
                if w:
                    qu += w * (d1[e][c][a] * d1[f][d][b] - lw[a][c][e] * lw[b][d][f])
            rhs = two * J.at0(ric[a][b]) - (J.at0(dH[a, b]) + J.at0(dH[b, a])) + (2 if bad != 2 else 1) * qu
            if lhs != rhs:
                return False
    return True


@check("W3  the wave law of the curvature itself, which bends its own waves", 2)
def c_w3(bad):
    J, g = bumpy(4)
    D = range(4)
    R = g.riem_low()
    S = {(b, d): p for b, row in enumerate(g.ricci()) for d, p in enumerate(row)}
    dR = g.cov(R, 4)
    Gi = [[J.at0(v) for v in r] for r in g.Gi]
    Jc = {}
    dS = g.cov(S, 2)
    for b, c, d in product(D, repeat=3):
        Jc[b, c, d] = dS[c, b, d] - dS[d, b, c]
    dJ = g.cov(Jc, 3)
    r0 = {k: J.at0(v) for k, v in R.items()}
    s0 = {k: J.at0(v) for k, v in S.items()}
    j0 = {k: J.at0(v) for k, v in dJ.items()}
    gam = [[[J.at0(v) for v in r] for r in m] for m in g.Gam]
    want = [(0, 1, 0, 1), (0, 1, 2, 3), (1, 2, 0, 2), (0, 2, 1, 3), (2, 3, 2, 3)]
    Rm = {}                                                     # R_E A B F with first and last place raised
    for e, a, b, f in product(D, repeat=4):
        Rm[e, a, b, f] = sum(Gi[e][p] * Gi[f][q] * r0[p, a, b, q] for p in D for q in D)
    Sm = {(a, f): sum(Gi[f][q] * s0[a, q] for q in D) for a in D for f in D}
    z = {k: J.at0(v) for k, v in dR.items()}

    def Q(a, b, c, d):
        s = sum(Sm[a, f] * r0[f, b, c, d] for f in D)
        sg = -1 if bad == 2 else 1
        for e, f in product(D, repeat=2):
            s += Rm[e, a, b, f] * r0[e, f, c, d]
            s += sg * Rm[e, a, c, f] * r0[e, b, f, d]
            s += Rm[e, a, d, f] * r0[e, b, c, f]
        return s
    for idx in want:
        a, b, c, d = idx
        box = Fr(0)
        for m, n in product(D, repeat=2):
            if not Gi[m][n]:
                continue
            s = J.at0(g.dd(dR[(n,) + idx], m))
            for e in D:
                s -= gam[e][m][n] * z[(e,) + idx]
                for p in range(4):
                    s -= gam[e][m][idx[p]] * z[(n,) + idx[:p] + (e,) + idx[p + 1:]]
            box += Gi[m][n] * s
        src = j0[a, b, c, d] - j0[b, a, c, d]
        if bad == 1:
            src = -src
        if box != src + Q(a, b, c, d) - Q(b, a, c, d):
            return False
    return True


# ---------------------------------------------------------------- a plane that is a turn, with our light held in it
@check("F1  lines along a plane that is one turn: (B2) weighs T root(1 + b2), no slack across, light down by b2/2", 3)
def c_turn(bad):
    """Flat, one hidden way z, one field u from -1 to 1, hill (1-u2)2/2, light c(1-u2)2, even lines: F2/4 = S/2."""
    z, S, c, k = sp.symbols('z S c k', positive=True)
    u = sp.Symbol('u')
    V, f = (1 - u**2)**2 / 2, c * (1 - u**2)**2
    sol = sp.tanh(k * z)
    half = 1 if bad == 1 else sp.Rational(1, 2)
    law = sp.diff(sol, z, 2) - (sp.diff(V, u) + half * S * sp.diff(f, u)).subs(u, sol)
    kk = sp.sqrt(1 + c * S)
    at = lambda e: sp.simplify(e.subs(z, sp.atanh(sp.Rational(1, 3)) / k).subs(k, kk))
    ok = sp.simplify(at(law)) == 0
    sech4 = sp.Rational(4, 3) / k                               # Int of (1-u2)2 over z
    T = sp.Rational(4, 3)
    c0 = 1 / T                                                  # weak light is ours: Int f dz = 1
    weight = (k**2 / 2 + sp.Rational(1, 2) + c * S / 2) * sech4
    across = (-k**2 / 2 - sp.Rational(1, 2) + c * S / 2) * sech4         # T_xx, x square to the lines
    b2 = S / T
    w = sp.simplify(weight.subs(k, kk).subs(c, c0))
    a = sp.simplify(across.subs(k, kk).subs(c, c0))
    want = T * (1 + b2 / 2) if bad == 2 else T * sp.sqrt(1 + b2)         # bad 2: plain light
    ok = ok and sp.simplify(w - want) == 0 and sp.simplify(a + T / sp.sqrt(1 + b2)) == 0
    light = sp.simplify((c * sech4).subs(k, kk).subs(c, c0))            # Int f dz = H/B, light's strength in the lines
    ok = ok and sp.simplify(light - (1 + b2)**(-sp.Rational(1, 4 if bad == 3 else 2))) == 0
    # any other way of fading with the same weak light weighs less (Jensen); tried on f = c(1-u2)3 in numbers
    c3 = 1 / quad(lambda v: (1 - v * v)**2, [-1, 1])
    for s in (mpf(1) / 3, mpf(2), mpf(20)):
        e3 = quad(lambda v: (1 - v * v) * msqrt(1 + s * c3 * (1 - v * v)), [-1, 1])
        ok = ok and e3 < mpf(4) / 3 * msqrt(1 + s * 3 / 4)
        h3 = quad(lambda v: c3 * (1 - v * v)**2 / msqrt(1 + s * c3 * (1 - v * v)), [-1, 1])
        ok = ok and h3 < 1 / msqrt(1 + s * 3 / 4)                       # its light falls more, too (Jensen again)
    return bool(ok)


# ---------------------------------------------------------------- units and sizes
UN = {'m': (1, 0, 0, 0), 'J': (0, 1, 0, 0), 's': (0, 0, 1, 0), 'T': (0, 0, 0, 1)}


@check("659 one field on one closed angle in five ways: its hill, its turn, its push 6/(k5 l) at any width", 2)
def c_659(bad):
    s, c, t, l, k, f2 = sp.symbols('s c t l k f2', positive=True)   # s = tanh(y/t) = sin u, c = 1/cosh(y/t) = cos u

    def d(p):                                                   # slope along y
        return sp.diff(p, s) * c**2 / t - sp.diff(p, c) * s * c / t

    def nought(p):
        return sp.expand(sp.expand(sp.together(p)).subs(c**4, c**2 * (1 - s**2)).subs(c**2, 1 - s**2)) == 0

    f2v = 3 * t / (k * l) if bad != 1 else 2 * t / (k * l)
    a1 = -s / l                                                 # A' for A = -(t/l) ln cosh(y/t)
    a2 = d(a1)
    V = (sp.Rational(3, 2) / (t * l) * c**2 - (6 if bad != 2 else 3) / l**2 * s**2) / k
    fy = c / t                                                  # u' ; the field is sqrt(f2) u
    # (B1) with five directions: R_ab = k (d d + 2 V G/3): along our four, and along the way
    if not nought(-(a2 + 4 * a1**2) - k * sp.Rational(2, 3) * V):
        return False
    if not nought(-4 * (a2 + a1**2) - k * (f2v * fy**2 + sp.Rational(2, 3) * V)):
        return False
    # (B2): f2 (u'' + 4 A' u') = dV/du, with ds/du = c, dc/du = -s
    dV = sp.diff(V, s) * c - sp.diff(V, c) * s
    if not nought(sp.cancel((f2v * (d(fy) + 4 * a1 * fy) - dV) / c)):
        return False
    # push = sum of f2 u'^2 over y = f2/t x (sum of ds) = 2 f2/t
    return sp.simplify(f2v / t * sp.integrate(1, (s, -1, 1)) - 6 / (k * l)) == 0


@check("823 a field with its own value on each plane, no weight: run x^e, mass2 e(4+e)/l2, energy off the run", 2)
def c_823(bad):
    y, l, d, v0, vn = sp.symbols('y l d v0 vn', positive=True)     # even bend: our metres shrink as exp(-y/l)
    for e in (sp.Integer(1), sp.Rational(-3, 4)):
        m2 = e * ((4 if bad != 1 else 3) + e) / l**2
        nu = 2 + e if bad != 2 else 1 + e
        run = sp.exp(-e * y / l)
        other = sp.exp((4 + e) * y / l)
        for w in (run, other):                                    # phi'' - 4 phi'/l = mass2 phi, both answers
            if sp.simplify((sp.diff(w, y, 2) - 4 * sp.diff(w, y) / l - m2 * w) / w) != 0:
                return False
        # ends held at v0 (ours) and vn (d down); energy above the plain run = 1/2 (phi' + e phi/l)^2, weighed by x^4
        x = sp.exp(-d / l)
        b = (vn - v0 * x**e) / (sp.exp((4 + e) * d / l) - x**e)
        u = b * (4 + 2 * e) / l
        q = sp.Symbol('q', positive=True)                         # q = exp(d/(4 l)): all powers become whole
        got = u**2 / 2 * (sp.exp((4 + 2 * e) * d / l) - 1) * l / (4 + 2 * e)
        say = x**4 * nu / l * (vn - v0 * x**e)**2 / (1 - x**(2 * nu))
        gap = (got - say).subs(d, 4 * l * sp.log(q))
        if sp.simplify(sp.powsimp(sp.expand_log(gap.subs(l, 1), force=True))) != 0:
            return False
    return True


def U(**k):
    return tuple(Fr(k.get(x, 0)) for x in ('m', 'J', 's', 'T'))


def mu(*us):
    return tuple(sum(v) for v in zip(*us))


@check("units: every term of (B1), (B2), (B3), (A1), (A2), (N2), (N3) in one unit", 1)
def c_units(bad):
    k8, k5 = U(m=5, J=-1), U(m=2, J=-1)
    V, gam, phi = U(J=1, m=-7), U(J=1, m=-5), U()
    per = U(m=-1)
    F, f = U(T=1), U(J=1, m=-7, T=-2)
    if bad:
        f = U(J=1, m=-3, T=-2)
    L = U(m=-2)
    ok = all(mu(k8, t) == L for t in (mu(gam, per, per, phi), V, mu(f, F, F)))            # (B1)
    ok = ok and mu(per, per) == mu(tuple(-v for v in gam), V) == mu(tuple(-v for v in gam), f, F, F)   # (B2), 1/m2
    room = U(m=4)
    ok = ok and mu(f, room) == U(J=1, m=-3, T=-2)                                         # = 1/mu0
    T5, S, K = U(J=1, m=-4), U(J=1, m=-3), per
    ok = ok and mu(k5, T5) == L and mu(k5, S) == K and mu(k5, k5, S, S) == L              # (A1), (A2), (N2)
    return ok and mu(k8, tuple(-v for v in room)) == U(m=1, J=-1)                         # (N3): 8 pi G/c4


C, GN, MU0 = mpf(299792458), mpf('6.67430e-11'), mpf('1.25663706127e-6')
K4 = 8 * mpi * GN / C**4


def sizes():
    out = {}
    for ell in (mpf('0.667e-9'), mpf('10.607e-6')):
        sig = 3 * C**4 / (4 * mpi * GN * ell**2)
        row = {'push': sig, 'B1': msqrt(MU0 * sig), 'B1half': msqrt(MU0 * sig / 2),
               'B141': msqrt(2 * MU0 * sig), 'B141half': msqrt(MU0 * sig)}
        for B in (mpf('1e20'), mpf('3e23')):
            w = B**2 / (2 * MU0)
            row[B] = {'w': w, 'w/push': w / sig, 'w/half': 2 * w / sig, 'sq/lin': mpf(3) / 2 * w / sig,
                      'bend': K4 * w, 'of 1/l2': K4 * w * ell**2}
        out[ell] = row
    return out


@check("sizes: a field's squared part beside its plain part in (N2) is 3/2 x weight/push", 1)
def c_sq(bad):
    w, s, k5 = Fr(5, 7), Fr(11), Fr(2, 3)
    t = [-w, w, w, -w]                                          # magnetic along the third: mixed parts
    tt, t2 = sum(t), sum(x * x for x in t)
    pi_ = [tt * x / 12 - x * x / 4 + (3 * t2 - tt**2) / 24 for x in t]
    plain = k5**2 * s / 6 * w
    fac = Fr(1, 2) if bad else Fr(3, 2)
    return all(abs(k5**2 * p) == fac * w / s * plain for p in pi_) and all(p == w * w / 4 for p in pi_)


@check("sizes: weight and bend of 1e20 T and 3e23 T, and the plane's marks (numbers)", 1)
def c_sizes(bad):
    S = sizes()
    a, b = S[mpf('0.667e-9')], S[mpf('10.607e-6')]
    near = lambda x, y, tol=0.01: abs(x / mpf(y) - 1) < tol
    half = 2 if bad else 1
    lo, hi = mpf('1e20'), mpf('3e23')
    return bool(near(a['push'] * half, '6.49e61') and near(b['push'] * half, '2.57e53') and near(a['B1'], '9.03e27')
                and near(b['B1'], '5.68e23') and near(a['B141'], '1.28e28') and near(b['B141'], '8.03e23')
                and near(a[lo]['w'], '3.98e45') and near(a[hi]['w'], '3.58e52') and near(a[hi]['w/push'], '5.52e-10')
                and near(b[hi]['w/push'], '0.1395') and near(b[lo]['w/push'], '1.55e-8')
                and near(a[lo]['w/push'], '6.13e-17'))


def main():
    t0 = time.time()
    good = caught = nb = 0
    half = sys.argv[1] if len(sys.argv) > 1 else ''
    todo = [c for c in CHECKS if not half or c[0].startswith('W3') == (half == '2')]
    for name, f, nbad in todo:
        t1 = time.time()
        ok = bool(f(0))
        bads = [not f(i) for i in range(1, nbad + 1)]
        good += ok
        caught += sum(bads)
        nb += nbad
        word = 'ok' if ok else 'FAIL'
        print('%-4s broken caught %d/%d  %5.1f s  %s' % (word, sum(bads), nbad, time.time() - t1, name))
        sys.stdout.flush()
    print('\n%d of %d hold; %d of %d broken copies caught; %.0f s' % (good, len(todo), caught, nb, time.time() - t0))
    if half == '2':
        return 0 if good == len(todo) and caught == nb else 1
    b01 = msqrt(1 / mpf('0.99')**2 - 1)                         # 1/root(1 + b2) = 0.99
    for ell, r in sizes().items():
        rad = mpf('7.0e-18') if ell < 1e-8 else mpf('1.77e-16')
        print('\nhole\'s own bend 1/r2 %s /m2, r = %s m; held light down by 1 in 100 at %s T' % (
            mp.nstr(1 / rad**2, 2), mp.nstr(rad, 3), mp.nstr(r['B1'] * b01, 3)))
        print('l = %s m: lone plane\'s push %s J/m3; b = 1 at %s T (half a push %s); b = 1.41 at %s T (half %s)' % (
            mp.nstr(ell, 5), *(mp.nstr(r[k], 3) for k in ('push', 'B1', 'B1half', 'B141', 'B141half'))))
        for B in (mpf('1e20'), mpf('3e23')):
            print('  %s T: ' % mp.nstr(B, 2) + '; '.join('%s %s' % (k, mp.nstr(v, 3)) for k, v in r[B].items()))
    return 0 if good == len(todo) and caught == nb else 1


if __name__ == '__main__':
    sys.exit(main())
