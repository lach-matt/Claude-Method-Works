#!/usr/bin/env python3
"""The thread's four-root warp (entry 8125552635, last paragraph): is it well made, and are its two numbers right?

Closed model of size_mode_759.py: metric F^-2 [eta + h], h the round four-sphere |x|^2 + z^2 = 1, fields phi = y,
H = 3h + 6 Hess F/F, U = 3 F Lap F - 21 |dF|^2.  The warp, as the entry writes it:
  F = 1 + C sum_i [sqrt(d^2 (1 + |v|^2) + v_i^2) - d] + eps A (1 - z)^2/2,   v = sqrt(eps/B) (.1 x1, x2, x3, x4),
  C = 1/(sqrt(1 + d^2) + 3d),   B = C (1 + 4 d^2)/d,   d = .25.
Method, own code: S is any tensor on the sphere with polynomial entries.  Gravity's rules hold at every point:
N = -tr S/2 and 2 H xi = div S - 6 S.dlnF - dN.  m^2 = least of P/K, P = -4 x the still second change of the whole
action (four-dimensional, worked out by hand), K = S^2 + 2 N^2 + 4 xi.H.xi.  So each m^2 is an upper bound.
  F1 exact     what C, B and A do; F is smooth and never below 1; where H stops being above nought
  F2 computed  F, H, U solve the first-order equations; relabelling the hidden places changes nothing
  F3 computed  the record's four numbers: round -0.002618, +0.026714; quadratic with .01 axis -0.003429, +0.023776
  F4 computed  what the roots add at eps^3, against the exact weak formula <8 |dg|^2 - (Lap g)^2>
  F5 computed  the four-root pair: -0.002951 and +0.023803, and not -0.00306219 and +0.02366581
  F6 computed  natural "33 functions", the vector rule kept only on average: none gives the entry's pair
  F7 computed  a coarse sum over the sphere moves both numbers down together, as the entry's are
  F8 computed  other eps and d: signs, and the A at which the sign turns
  F9 computed  shakings of other symmetry: none below 3.9
ASSUMED: Einstein's law, first order in the shake, no quantum terms.  READ: the two entries; FORCE-776.
Usage: four_roots_776.py --selftest | --mutants       numpy, scipy, sympy; under a minute each
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import itertools
import math
import sys
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import scipy.linalg as la  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.special import roots_gegenbauer  # noqa: E402

MUT, I4 = set(), np.eye(4)
ENTRY, KAP = (-.00306219, .02366581), np.array([.1, 1, 1, 1, 0])


def ein(s, *a):
    return np.einsum(s, *a, optimize=True)


# ------------------------------------------------------------------ points on the sphere
def ball(mz=10, ms=10, mc=10, k=3, fold=4):
    """x_i > 0; fold = 4 also uses the swap of x2 and x3"""
    z, wz = roots_gegenbauer(mz, 1.5)
    s, ws = roots_gegenbauer(ms, 1.)
    c, wc = np.polynomial.legendre.leggauss(mc)
    s, ws, c, wc = s[s > 0], ws[s > 0], c[c > 0], wc[c > 0]
    P, W = [], []
    for (a, p), (b, q), (e, r) in itertools.product(zip(z, wz), zip(s, ws), zip(c, wc)):
        for f in (np.arange(k) + .5) * math.pi / (fold * k):
            t = math.sqrt((1 - a * a) * (1 - b * b))
            u = t * math.sqrt(1 - e * e)
            P.append((math.sqrt(1 - a * a) * b, u * math.cos(f), u * math.sin(f), t * e, a))
            W.append(p * q * r)
    return np.array(P), np.array(W) / sum(W)


def coarse(mz, ms, mc, nph):
    """the plain product rule, nph angles round the circle starting at nought"""
    z, wz = roots_gegenbauer(mz, 1.5)
    s, ws = roots_gegenbauer(ms, 1.)
    c, wc = np.polynomial.legendre.leggauss(mc)
    P, W = [], []
    for (a, p), (b, q), (e, r) in itertools.product(zip(z, wz), zip(s, ws), zip(c, wc)):
        for f in np.arange(nph) * 2 * math.pi / nph:
            t = math.sqrt((1 - a * a) * (1 - b * b))
            u = t * math.sqrt(1 - e * e)
            P.append((math.sqrt(1 - a * a) * b, u * math.cos(f), u * math.sin(f), t * e, a))
            W.append(p * q * r)
    return np.array(P), np.array(W) / sum(W)


# ------------------------------------------------------------------ warps with three slopes in the five flat directions
def consts(d):
    C = 1 / (math.sqrt(1 + d * d) + 3 * d)
    return C, C * (1 + 4 * d * d) / d


def cap(x, e, F, F1, F2, F3):
    """e (1 - z)^2/2, e = eps A"""
    z, F1, F2 = x[:, 4], F1.copy(), F2.copy()
    dip = 1. if "F8" not in MUT else 0.
    F1[:, 4] += e * (z - dip)
    F2[:, 4, 4] += e
    return F + e * (1 - 2 * dip * z + z * z) / 2, F1, F2, F3


def roots(x, eps, A, d=.25):
    n, (C, B) = len(x), consts(d)
    k = np.sqrt(eps / B) * KAP
    F, F1, F2, F3 = np.ones(n), np.zeros((n, 5)), np.zeros((n, 5, 5)), np.zeros((n, 5, 5, 5))
    for i in range(4):
        M = 2 * d * d * np.diag(k ** 2)
        M[i, i] += 2 * k[i] ** 2
        a = x @ M
        R = np.sqrt(d * d + (a * x).sum(1) / 2)
        s3 = ein("ab,nc->nabc", M, a) + ein("ac,nb->nabc", M, a) + ein("bc,na->nabc", M, a)
        F = F + C * (R - d)
        F1 = F1 + C * a / (2 * R)[:, None]
        F2 = F2 + C * (M / (2 * R)[:, None, None] - ein("na,nb,n->nab", a, a, 1 / (4 * R ** 3)))
        F3 = F3 + C * 3 * ein("na,nb,nc,n->nabc", a, a, a, 1 / (8 * R ** 5))
        F3 = F3 - C * ein("nabc,n->nabc", s3, 1 / (4 * R ** 3))
    return cap(x, eps * A, F, F1, F2, F3)


def quadratic(x, eps, A, c1=1.):
    n, c = len(x), np.array([c1, 1, 1, 1, 0.])
    return cap(x, eps * A, 1 + eps / 2 * (x * x) @ c, eps * x * c, np.tile(eps * np.diag(c), (n, 1, 1)),
               np.zeros((n, 5, 5, 5)))


# ------------------------------------------------------------------ the shape at rest, in a frame of four directions
def slopes(E, x, F1, F2, F3):
    """first, second, third covariant slopes on the sphere; the newest index first"""
    G, r = ein("nia,na->ni", E, F1), (F1 * x).sum(1)
    e = ein("nia,nab,nb->ni", E, F2, x)
    H = ein("nia,nab,njb->nij", E, F2, E) - r[:, None, None] * I4
    D = ein("nia,njb,nkc,nabc->nijk", E, E, E, F3) - ein("ca,nb->ncab", I4, e) - ein("cb,na->ncab", I4, e)
    return G, H, D - ein("ab,nc->ncab", I4, e + G)


class Shape:
    def __init__(s, x, W, F):
        s.x, s.W, f0, six = x, W, F[0], 6. if "F2" not in MUT else 5.9
        s.E = np.linalg.svd(x[:, None])[2][:, 1:]
        G, HF, D = slopes(s.E, x, *F[1:])
        s.F, s.f, h = f0, G / f0[:, None], HF / f0[:, None, None]
        s.df = h - ein("na,nb->nab", s.f, s.f)
        s.H = 3 * I4 + six * h
        s.dH = six * (D / f0[:, None, None, None] - ein("nab,nc->ncab", h, s.f))
        L = ein("naa->n", HF)
        s.U = 3 * f0 * L - 21 * (G * G).sum(1)
        s.dU = 3 * G * L[:, None] + 3 * f0[:, None] * ein("ncaa->nc", D) - 42 * ein("nca,na->nc", HF, G)
        s.w = W * f0 ** -6.
        s.M = 3 * I4 - s.H + 42 * ein("na,nb->nab", s.f, s.f)
        s.B0 = ein("naa->n", s.M) - 2 * s.U / f0 ** 2


def tensor(g, S0, S1, S2=None):
    """S, dS (and ddS) in the frame from entries and slopes in five flat directions"""
    E, x = g.E, g.x
    S, v = ein("nia,njb,nkab->nkij", E, E, S0), ein("nia,nb,nkab->nki", E, x, S0)
    dS = ein("nic,nja,nlb,nkcab->nkijl", E, E, E, S1) - ein("ca,nkb->nkcab", I4, v) - ein("cb,nka->nkcab", I4, v)
    if S2 is None:
        return S, dS
    q, X = ein("na,nb,nkab->nk", x, x, S0), ein("nc,nja,nlb,nkcab->nkjl", x, E, E, S1)
    V = ein("nic,na,nlb,nkcab->nkil", E, x, E, S1)
    dv = V + S - ein("db,nk->nkdb", I4, q)
    D = ein("nid,njc,nla,nmb,nkdcab->nkijlm", E, E, E, E, S2) - ein("dc,nkab->nkdcab", I4, X)
    D = D - ein("da,nkcb->nkdcab", I4, V) - ein("db,nkca->nkdcab", I4, V)
    return S, dS, D - ein("ca,nkdb->nkdcab", I4, dv) - ein("cb,nkda->nkdcab", I4, dv)


def ruled(g, S, dS, dd):
    """N, dN, xi, dxi from gravity's rules, point by point"""
    c = 3. if "F3" not in MUT else 2.5
    N, dN, ddN = -ein("nkaa->nk", S) / 2, -ein("nkcaa->nkc", dS) / 2, -ein("nkdcaa->nkdc", dd) / 2
    J = ein("nkbab->nka", dS) / 2 - c * ein("nkab,nb->nka", S, g.f) - dN / 2
    dJ = ein("nkdbab->nkda", dd) / 2 - c * ein("nkdab,nb->nkda", dS, g.f) - c * ein("nkab,ndb->nkda", S, g.df) - ddN / 2
    Hi = np.linalg.inv(g.H)
    xi = ein("nab,nkb->nka", Hi, J)
    return N, dN, xi, ein("nab,nkdb->nkda", Hi, dJ - ein("ndab,nkb->nkda", g.dH, xi))


def action(g, N, dN, S, dS, xi, dxi):
    """matrices P = -4 x still second change and K, and the first change"""
    n, k = N.shape

    def dot(a, b, w=g.w):
        a = a.reshape(n, k, -1) * w[:, None, None]
        return a.transpose(0, 2, 1).reshape(-1, k).T @ b.reshape(n, k, -1).transpose(0, 2, 1).reshape(-1, k)
    s, ds, div, f = ein("nkaa->nk", S), ein("nkcaa->nkc", dS), ein("nkbab->nka", dS), g.f
    tV, fN, Sf = ds - div, ein("na,nka->nk", f, dN), ein("nkab,nb->nka", S, f)
    c = (ein("nkabc->nkcab", dS) + ein("nkbac->nkcab", dS) - dS) / 2
    B = dot(ein("nkcad->nkacd", c), ein("nkdac->nkacd", c)) - dot(ds / 2, div - ds / 2) + 2 * dot(dN, tV)
    B += 3 * dot(dN, dN) + 24 * dot(N, fN) + 24 * dot(Sf, dN) + dot(S, ein("nkad,ndb->nkab", S, g.M))
    B -= 6 * (dot(S, ein("nb,nkcdb->nkcd", f, dS)) - dot(S, ein("nb,nkbcd->nkcd", f, dS)) - dot(Sf, tV))
    one, B1 = s / 2 + 2 * N, -6 * ein("nb,nkb->nk", f, tV) - 24 * fN - ein("nkab,nab->nk", S, g.M)
    w0 = g.w * g.B0
    B += dot(one, B1) + dot(s, s, w0) / 8 - dot(S, S, w0) / 4 + dot(N, N, w0) + dot(s, N, w0)
    # the map: its own second change is had from the cross piece, since moving all labels does nothing
    al = ein("nka,na->nk", xi, f)
    LH = ein("nkc,ncab->nkab", xi, g.dH) + ein("nkac,ncb->nkab", dxi, g.H) + ein("nkbc,nca->nkab", dxi, g.H)
    S1 = S - (dxi + dxi.swapaxes(2, 3)) / 2 + al[:, :, None, None] * I4
    tr = 4 * (N + al) + ein("nkaa->nk", S1)
    B += dot(S1, LH) - dot(tr, ein("nkaa->nk", LH)) / 2 - dot(tr, ein("nka,na->nk", xi, g.dU) / g.F[:, None] ** 2)
    K = dot(S, S) + (2 if "F5" not in MUT else 1) * dot(N, N) + 4 * dot(xi, ein("nab,nkb->nka", g.H, xi))
    return -2 * (B + B.T), K, g.w @ (one * g.B0[:, None] + B1)


# ------------------------------------------------------------------ polynomials and trial shapes
def pder(a, i):
    o = {}
    for m, v in a.items():
        if m[i]:
            q = m[:i] + (m[i] - 1,) + m[i + 1:]
            o[q] = o.get(q, 0) + v * m[i]
    return o


def padd(a, b, c=1.):
    o = dict(a)
    for m, v in b.items():
        o[m] = o.get(m, 0) + c * v
    return o


def pmul(a, b):
    o = {}
    for (m, u), (q, v) in itertools.product(a.items(), b.items()):
        k = tuple(i + j for i, j in zip(m, q))
        o[k] = o.get(k, 0) + u * v
    return o


def pval(a, x):
    r = np.zeros(len(x))
    for m, v in a.items():
        r = r + v * np.prod([x[:, i] ** m[i] for i in range(5) if m[i]] + [np.ones(len(x))], axis=0)
    return r


def jets(T, x, two=True):
    """list of tensors {(a, b): polynomial}, a <= b: entries, slopes, second slopes"""
    n, k = len(x), len(T)
    S = [np.zeros((n, k) + (5,) * r) for r in (2, 3, 4)[:2 + two]]
    for j, t in enumerate(T):
        for (a, b), p in t.items():
            S[0][:, j, a, b] = S[0][:, j, b, a] = pval(p, x)
            for c in range(5):
                q = pder(p, c)
                if q:
                    S[1][:, j, c, a, b] = S[1][:, j, c, b, a] = pval(q, x)
                for e in range(5 if two and q else 0):
                    r = pder(q, e)
                    if r:
                        S[2][:, j, e, c, a, b] = S[2][:, j, e, c, b, a] = pval(r, x)
    return S


TURNS = [(0,) + p + (4,) for p in itertools.permutations((1, 2, 3))]


def trial(n, par=(0, 0, 0, 0)):
    """all tensors of degree <= n with these parities under x_i -> -x_i; the even ones alike under turns of 2, 3, 4"""
    seen, out = set(), []
    for m in itertools.product(range(n + 1), repeat=5):
        if sum(m) > n or m[4] > 1:
            continue
        for a, b in itertools.combinations_with_replacement(range(5), 2):
            if any((m[i] + (a == i) + (b == i)) % 2 != par[i] for i in range(4)):
                continue
            orb = set()
            for q in TURNS if not any(par) else TURNS[:1]:
                orb.add((tuple(m[q.index(i)] for i in range(5)), tuple(sorted((q[a], q[b])))))
            if frozenset(orb) not in seen:
                seen.add(frozenset(orb))
                T = {}
                for mm, ab in orb:
                    T[ab] = padd(T.get(ab, {}), {mm: 1.})
                out.append(T)
    return out


_basis = {}


def basis(x, W, n, par=(0, 0, 0, 0)):
    """the independent ones among them, once laid on the sphere"""
    if (n, par) not in _basis:
        T = trial(n, par)
        P = np.eye(5) - ein("na,nb->nab", x, x)
        t = ein("nac,nkcd,ndb->nkab", P, jets(T, x, False)[0], P)
        G = ein("n,nkab,nlab->kl", W, t, t)
        d = np.where(np.diag(G) > 1e-14, 1 / np.sqrt(np.maximum(np.diag(G), 1e-30)), 0)
        w, v = np.linalg.eigh((G * d).T * d)
        k = w > 1e-9 * w[-1]
        _basis[n, par] = T, v[:, k] * d[:, None] / np.sqrt(w[k])
    return _basis[n, par]


def least(P, K, m=2):
    d = 1 / np.sqrt(np.diag(K))
    w, v = np.linalg.eigh((K * d).T * d)
    k = w > 1e-10 * w[-1]
    T = v[:, k] / np.sqrt(w[k])
    e = np.linalg.eigvalsh(T.T @ ((P * d).T * d) @ T)
    return e[:m], w[0] > -1e-10 * w[-1]


XW, FEW = ball(), ball(8, 8, 8, 3)


def mode(F, n, pts=XW, par=(0, 0, 0, 0), build=XW):
    """m^2: two lowest, with gravity's rules kept at every point; and the size of the first change"""
    (x, W), (T, C), P, K, one = pts, basis(*build, n, par), 0, 0, 0
    F = F(x)
    for i in range(0, len(x), 150):
        q = slice(i, i + 150)
        g = Shape(x[q], W[q], [a[q] for a in F])
        S, dS, dd = tensor(g, *[ein("nk...,kl->nl...", a, C) for a in jets(T, g.x)])
        N, dN, xi, dxi = ruled(g, S, dS, dd)
        a, b, c = action(g, N, dN, S, dS, xi, dxi)
        P, K, one = P + a, K + b, one + c
    e, good = least(P, K)
    return e[0], e[1], np.abs(one).max(), good


# ------------------------------------------------------------------ the checks
def f1():
    x, (d, eps, A) = sp.symbols("x1:6", real=True), sp.symbols("d eps A", positive=True)
    C = 1 / (sp.sqrt(1 + d ** 2) + 3 * d)
    B = C * ((1 + 4 * d ** 2) if "F1" not in MUT else (1 + 3 * d ** 2)) / d
    s = sp.symbols("s", positive=True)

    def F(X):
        v = [sp.sqrt(eps / B) * k * X[i] for i, k in enumerate((sp.Rational(1, 10), 1, 1, 1))]
        r = sum(q * q for q in v)
        return 1 + C * sum(sp.sqrt(d ** 2 * (1 + r) + q * q) - d for q in v) + eps * A * (1 - X[4]) ** 2 / 2
    # north pole: z = sqrt(1 - |x|^2); second slopes there
    Fn = F(list(x[:4]) + [sp.sqrt(1 - sum(q * q for q in x[:4]))])
    at = {q: 0 for q in x[:4]}
    k2 = sp.diag(sp.Rational(1, 100), 1, 1, 1)
    top = all(sp.simplify(sp.diff(Fn, x[i], x[j]).subs(at) - eps * k2[i, j]) == 0 for i in range(4)
              for j in range(i, 4))
    # far out along one wall's direction the sum in v grows with slope one: that is C
    far = C * (sp.sqrt(d ** 2 * (1 + s * s) + s * s) + 3 * sp.sqrt(d ** 2 * (1 + s * s))) / s
    far = sp.simplify(sp.limit(far, s, sp.oo))
    weak = sp.diff(F(x), eps).subs(A, 0)
    weak = sp.simplify(sp.limit(weak.subs(dict(zip(x, (1, 2, 3, 5, 7)))), eps, 0)) == sp.Rational(3801, 200)
    # far pole, along x1: Hess = eps (1/100 - 2A), F = 1 + 2 eps A
    Fs = F(list(x[:4]) + [-sp.sqrt(1 - sum(q * q for q in x[:4]))])
    h = 3 + 6 * sp.diff(Fs, x[0], 2).subs(at) / Fs.subs(at)
    end = sp.solve(sp.simplify(h), eps)[0]
    C0, B0 = consts(.25)
    ok = top and far == 1 and weak and sp.simplify(end - 1 / (2 * A - sp.Rational(1, 50))) == 0
    return ok, "C = %.6f: slope 1 far out; B = %.6f: second slopes eps (.01, 1, 1, 1) at z = 1, all d, A; H > 0 at " \
        "z = -1 needs eps < 1/(2A - .02) = %.4f at A = 1; wall reach a = %.2f R, thickness d a = %.2f R at eps .1" % (
            C0, B0, 1 / 1.98, math.sqrt(B0 / .1), .25 * math.sqrt(B0 / .1))


def f2():
    x, W = XW
    F = roots(x, .1, 1.)
    g = Shape(x, W, F)
    T, C = basis(x, W, 3)
    S, dS, dd = tensor(g, *[ein("nk...,kl->nl...", a, C) for a in jets(T, x)])
    sets = [ruled(g, S, dS, dd)]
    sets = [(sets[0][0], sets[0][1], S, dS, sets[0][2], sets[0][3])]

    def scalar(p):
        F1 = np.stack([pval(pder(p, a), x) for a in range(5)], 1)
        F2 = np.stack([np.stack([pval(pder(pder(p, a), b), x) for b in range(5)], 1) for a in range(5)], 1)
        F3 = np.stack([np.stack([np.stack([pval(pder(pder(pder(p, a), b), c), x) for c in range(5)], 1)
                                 for b in range(5)], 1) for a in range(5)], 1)
        return (pval(p, x),) + slopes(g.E, x, F1, F2, F3)
    z, one = {(0, 0, 0, 0, 1): 1.}, {(0,) * 5: 1.}
    q4 = {(0, 4, 0, 0, 0): 1., (0, 0, 4, 0, 0): 1., (0, 0, 0, 4, 0): 1.}
    for q, c in ((one, z), (one, q4), (z, {(2, 0, 0, 0, 0): 1.}), (q4, z)):       # places moved by q grad c
        q0, q1, q2, _ = scalar(q)
        _, c1, c2, c3 = scalar(c)
        xi = q0[:, None] * c1
        dx = ein("na,nb->nab", q1, c1) + q0[:, None, None] * c2
        ddx = ein("nca,nb->ncab", q2, c1) + ein("na,ncb->ncab", q1, c2) + ein("nc,nab->ncab", q1, c2)
        ddx = ddx + q0[:, None, None, None] * c3
        al = (g.f * xi).sum(1)
        da = ein("nca,na->nc", g.df, xi) + ein("nca,na->nc", dx, g.f)
        s = dx + dx.swapaxes(1, 2) - 2 * al[:, None, None] * I4
        ds = ddx + ddx.swapaxes(2, 3) - 2 * ein("nc,ab->ncab", da, I4)
        sets.append([a[:, None] for a in (-2 * al, -2 * da, s, ds, xi, dx)])
    P, _, one = action(g, *[np.concatenate(q, 1) for q in zip(*sets)])
    m = C.shape[1]
    a, b = np.abs(one).max(), np.abs(P[m:]).max() / np.abs(P[:m, :m]).max()
    return a < 1e-6 and b < 1e-6, "first change of the action %.0e; four relabellings against %d shapes: %.0e" % (
        a, m, b)


def f3():
    want = {(0, 1.): -.002618, (1, 1.): .026714, (0, .01): -.003429, (1, .01): .023776}
    got = {k: mode(lambda x, k=k: quadratic(x, .1, *k), 4, FEW)[0] for k in want}
    return all(abs(got[k] - w) < 1e-6 for k, w in want.items()), "A, c1: " + "; ".join(
        "%d %g: %.6f" % (*k, v) for k, v in got.items())


def f4():
    """m^2(four roots) - m^2(quadratic) = 2 eps^3 <8 dg1.dg2 - Lap g1 Lap g2> + ..., exact averages"""
    d, (C, B), eight = .25, consts(.25), 8 if "F4" not in MUT else 7
    sq = [{tuple(2 * (i == j) for j in range(5)): KAP[i] ** 2} for i in range(4)]
    r2, g2 = {}, {}
    for s in sq:
        r2 = padd(r2, s)
    for s in sq:
        t = padd(s, r2, d * d)
        g2 = padd(g2, pmul(t, t), -C / (8 * d ** 3 * B * B))

    def lap(p):
        o = {}
        for m, v in p.items():
            o = padd(o, {m: -v * sum(m) * (sum(m) + 3)})
            for i in range(5):
                o = padd(o, pder(pder({m: v}, i), i))
        return o

    def mean(p):
        t = 0.
        for m, v in p.items():
            if not any(k % 2 for k in m):
                v *= math.prod(math.prod(range(1, k, 2)) for k in m)
                t += v / math.prod(5 + 2 * i for i in range(sum(m) // 2))
        return t
    out, ok = [], True
    for A in (0, 1):
        g1 = padd({k: v / 2 for k, v in r2.items()}, {(0,) * 5: A / 2, (0, 0, 0, 0, 1): -A, (0, 0, 0, 0, 2): A / 2})
        want = 2 * (-eight * mean(pmul(g1, lap(g2))) - mean(pmul(lap(g1), lap(g2))))
        r = [(mode(lambda x, e=e: roots(x, e, A), 4, FEW)[0]
              - mode(lambda x, e=e: quadratic(x, e, A, .01), 4, FEW)[0]) / e ** 3 for e in (.005, .01)]
        lim = 2 * r[0] - r[1]
        ok &= abs(lim / want - 1) < .01
        out.append("A = %d: %.4f for %.4f" % (A, lim, want))
    return ok, "change by the roots over eps^3 as eps -> 0, against the weak formula: " + "; ".join(out)


def f5():
    out, ok = [], True
    for A, w in ((0, -.0029510), (1, .0238035)):
        v = [mode(lambda x: roots(x, .1, A), n) for n in (2, 4, 6)]
        ok &= abs(v[2][0] - w) < 2e-7 and abs(v[2][0] - v[1][0]) < 2e-7 and v[2][1] > 3.9 and v[2][3]
        ok &= v[2][0] - ENTRY[A] > 1e-4
        out.append("A = %d: %s (next %.2f), entry %.8f, below by %.2e" % (
            A, ", ".join("%.8f" % q[0] for q in v), v[2][1], ENTRY[A], v[2][0] - ENTRY[A]))
    return ok, "degree 2, 4, 6: " + "; ".join(out)


def plain(n):
    return [{(i, 0, 0, 0, t - i): 1.} for t in range(n + 1) for i in range(0, t + 1, 2)]


def cubic(n):
    """also with x2^4 + x3^4 + x4^4"""
    q = {tuple(4 * (j == i) for j in range(5)): 1. for i in (1, 2, 3)}
    return plain(n) + ([pmul(q, p) for p in plain(n - 4)] if n >= 4 else [])


def loose(F, fa, fb, fc, pts=XW, fy=None):
    """S = a h + Hess0 b, xi = grad c, the vector rule kept only on average against grad y; m^2 nearest to nought"""
    (x, W), F, h = pts, F(pts[0]), {(i, i): 1 for i in range(5)}
    P = K = R = 0
    one, z = {(0,) * 5: 1.}, {(0, 0, 0, 0, 1): 1.}
    b, c, y = [p for p in fb if p not in (one, z)], [p for p in fc if p != one], fy or [p for p in fc if p != one]
    T = [{k: p for k in h} for p in fa]
    for p in b:
        e = {m: v * sum(m) for m, v in p.items()}
        T.append({(i, j): padd(pder(pder(p, i), j), e, -1.) if i == j else pder(pder(p, i), j)
                  for i in range(5) for j in range(i, 5)})
    na, nt, nc = len(fa), len(T), len(c)
    for i in range(0, len(x), 200):
        q = slice(i, i + 200)
        g = Shape(x[q], W[q], [a[q] for a in F])
        m = len(g.x)
        S, dS = tensor(g, *jets(T, g.x, False))
        t, dt = ein("nkaa->nk", S[:, na:]) / 4, ein("nkcaa->nkc", dS[:, na:]) / 4
        S[:, na:] -= t[:, :, None, None] * I4
        dS[:, na:] -= dt[:, :, :, None, None] * I4

        def grad(l):
            v = np.stack([np.stack([pval(pder(p, a), g.x) for a in range(5)], 1) for p in l], 1)
            d = np.stack([np.stack([np.stack([pval(pder(pder(p, a), e), g.x) for a in range(5)], 1)
                                    for e in range(5)], 1) for p in l], 1)
            return ein("nia,nka->nki", g.E, v), ein("nie,nja,nkea->nkij", g.E, g.E, d) - ein(
                "ab,nk->nkab", I4, ein("na,nka->nk", g.x, v))
        xi, dx = grad(c)
        S, dS = np.concatenate([S, np.zeros((m, nc, 4, 4))], 1), np.concatenate([dS, np.zeros((m, nc, 4, 4, 4))], 1)
        xi, dx = np.concatenate([np.zeros((m, nt, 4)), xi], 1), np.concatenate([np.zeros((m, nt, 4, 4)), dx], 1)
        N, dN = -ein("nkaa->nk", S) / 2, -ein("nkcaa->nkc", dS) / 2
        a, e, _ = action(g, N, dN, S, dS, xi, dx)
        r = 2 * ein("nab,nkb->nka", g.H, xi) - ein("nkbab->nka", dS) + 6 * ein("nkab,nb->nka", S, g.f) + dN
        P, K, R = P + a, K + e, R + ein("n,nja,nka->jk", g.w, grad(y)[0], r)
    d = 1 / np.sqrt(np.diag(K))
    R = R * d
    Z = la.null_space(R / np.linalg.norm(R, axis=1)[:, None], rcond=1e-9) * d[:, None]
    return least(Z.T @ P @ Z, Z.T @ K @ Z)[0][0], na + len(b) + nc


def f6():
    rows, ok = [], True
    cases = (("x1, z to degree 5", plain(5), plain(5), plain(5)), ("6, 2, 6", plain(6), plain(2), plain(6)),
             ("x1, z to degree 4", plain(4), plain(4), plain(4)), ("with x_i^4, degree 4",) + (cubic(4),) * 3)
    for nm, a, b, c in cases:
        fy = None if "F6" not in MUT else [p for p in plain(3)[1:]]
        v = [loose(lambda x, A=A: roots(x, .1, A), a, b, c, fy=fy) for A in (0, 1)]
        ok &= v[0][0] > -.0029511 and v[1][0] > .0238034 and abs(v[0][0] + .0029) < 1e-4 and abs(v[1][0] - .0239) < 1e-4
        rows.append("%s (%d): %.6f, %.6f" % (nm, v[0][1], v[0][0], v[1][0]))
    return ok, "; ".join(rows) + ". All above F5's"


def f7():
    pts = coarse(8, 5, 6, 8) if "F7" not in MUT else ball()
    v = [mode(lambda x: roots(x, .1, A), 3, pts) for A in (0, 1)]
    r = [mode(lambda x: quadratic(x, .1, A), 3, pts)[0] for A in (0, 1)]
    s = [v[0][0] + .0029510, v[1][0] - .0238035]
    ok = max(s) < -1e-4 and abs(r[0] + .002618) < 2e-6 and abs(r[1] - .026714) < 2e-6
    return ok, "8 x 5 x 6 x 8 points: round pair still %.6f, %.6f; four roots %.6f, %.6f, off by %.1e, %.1e (the " \
        "entry: %.1e, %.1e); first change %.0e" % (*r, v[0][0], v[1][0], *s, ENTRY[0] + .0029510, ENTRY[1] - .0238035,
                                                   v[0][2])


def f8():
    rows, ok = [], True
    for d, e in ((.1, .1), (.25, .02), (.25, .3), (1., .1), (1., .3)):
        v = [mode(lambda x, A=A: roots(x, e, A, d), 3) for A in (0, 1)]
        ok &= v[0][0] < 0 < v[1][0] and v[0][3] and v[1][3]
        rows.append("d %g eps %g: %.5f, %.5f" % (d, e, v[0][0], v[1][0]))
    f = lambda A: mode(lambda x: roots(x, .1, A), 2, FEW)[0]
    t = brentq(f, .2, .35, xtol=1e-4) if f(.2) * f(.35) < 0 else float("nan")
    return ok and abs(t - .2656) < 5e-4, "A = 0, 1: " + "; ".join(rows) + \
        "; at d .25, eps .1 the sign turns at A = %.3f" % t


def f9():
    pts, out = ball(8, 8, 8, 5, 2), []
    odd = ((1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (0, 1, 1, 0))
    for par in odd if "F9" not in MUT else ((0, 0, 0, 0),):
        out.append(min(mode(lambda x: roots(x, .1, A), 2, pts, par, pts)[0] for A in (0, 1)))
    return min(out) > 3.9, "least m^2 for shakings odd in x1; x2; x1 and x2; x2 and x3: " + ", ".join(
        "%.2f" % q for q in out)


CHECKS = [("F%d" % (i + 1), f) for i, f in enumerate((f1, f2, f3, f4, f5, f6, f7, f8, f9))]


def main():
    mutants = "--mutants" in sys.argv
    if not mutants and "--selftest" not in sys.argv:
        print(__doc__)
        return 0
    good = 0
    for n, f in CHECKS:
        MUT.clear()
        _basis.clear()
        if mutants:
            MUT.add(n)
        ok, txt = f()
        good += bool(ok) != mutants
        print("%-3s %s" % (n, ("NOT caught" if ok else "caught") if mutants else ("ok    " if ok else "FAIL  ") + txt),
              flush=True)
    print("%d of %d %s" % (good, len(CHECKS), "mutants caught" if mutants else "checks"))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main())
