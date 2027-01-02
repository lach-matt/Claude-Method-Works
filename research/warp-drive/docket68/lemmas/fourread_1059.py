#!/usr/bin/env python3.11
"""fourread_1059.py (item 1059, R): gravity weighed at many distances on our plane -> the layout of the fields' energy.

  --read FILE            the machine: a plain table (distance, extra pull as a part of Newton's, its error) -> the hill
  --make NOISE [WHICH]   prints a made-up table (WHICH: sech, even, far, four) to try the machine on; nothing in it is measured
  --selftest --mutants   the numbered checks r01 to r25; the same with a slip put into each, which must fail
  
Input: lines "distance  extra  error"; '#' starts a remark; "# ways: one" (one wide way, like sides) or "# ways: four" (four
alike, mirrored, hill of fourth order; "# own: 0.003" the table's own error); "# light" if the table is light's bending and not the pull of bodies at rest.
Second reader (X, 1059): a finer net beside the first, the refusal told for what it is, r25; the rest is the author's.
Own code. Words: w = 1/pace, 1 on our plane; w = 1 + sum f_i(s_i) by light's count; gravity's waves: -div(w^-q grad y) = m^2 w^-q y
with q = open ways + 2; extra pull = (4/3) sum (strength on our plane / that of the weightless wave) e^(-m r); light: 1 in place of 4/3.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys
from fractions import Fraction as Fr
from itertools import product
from math import factorial, gamma, log, pi, prod, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicHermiteSpline, CubicSpline, RectBivariateSpline
from scipy.linalg import eigh
from scipy.optimize import brentq, least_squares, minimize_scalar
from scipy.special import j1, y1

HERE = os.path.dirname(os.path.abspath(__file__))
BROKEN = None


def V(name, good, bad):
    return bad if BROKEN == name else good


# ------------------------------------------------------------------ pieces of a line, each with a polynomial on it
def gll(p):
    P = np.polynomial.legendre.Legendre.basis(p)
    x = np.concatenate([[-1], np.sort(P.deriv().roots().real), [1]])
    w = 2 / (p * (p + 1) * P(x) ** 2)
    X = x[:, None] - x[None]
    np.fill_diagonal(X, 1)
    c = 1 / X.prod(1)
    D = (c[None] / c[:, None]) / X
    np.fill_diagonal(D, 0)
    np.fill_diagonal(D, -D.sum(1))
    return x, w, D


def mesh(ed, p):
    x, w, _ = gll(p)
    W = np.zeros((len(ed) - 1) * p + 1)
    X = np.zeros_like(W)
    for k, (a, b) in enumerate(zip(ed[:-1], ed[1:])):
        X[k * p:k * p + p + 1] = (a + b) / 2 + (b - a) / 2 * x
        W[k * p:k * p + p + 1] += w * (b - a) / 2
    return X, W


def spectrum1(wf, ed, p=6, n=1, q=3):
    "one way (n = 1, like sides) or a round heap in n ways: weights, strengths on our plane against the weightless wave's"
    _, w, D = gll(p)
    X, W = mesh(ed, p)
    r = wf(X) ** -float(q) * X ** (n - 1)
    M, N = W * r, len(X)
    K = np.zeros((N, N))
    for k, (a, b) in enumerate(zip(ed[:-1], ed[1:])):
        s = slice(k * p, k * p + p + 1)
        K[s, s] += D.T @ ((w * r[s] * 2 / (b - a))[:, None] * D)
    if n == 1:
        s, z = 1 / np.sqrt(M), np.sqrt(M / M.sum())                                 # the weightless wave is moved out of the way,
        E, U = eigh(K * s[:, None] * s[None] + (30 / ed[1]) ** 2 * z[:, None] * z[None], check_finite=False)       # so it can't mix
        y0 = (U[0] - z[0] * (z @ U)) ** 2 / M[0]
    else:
        k = K[0, 1:] / K[0, 0]
        s, z = 1 / np.sqrt(M[1:]), np.sqrt(M[1:] / M.sum())
        E, U = eigh((K[1:, 1:] - np.outer(K[1:, 0], k)) * s[:, None] * s[None] + (30 / ed[1]) ** 2 * z[:, None] * z[None], check_finite=False)
        y0 = (k @ (s[:, None] * U) + (z @ U) / sqrt(M.sum())) ** 2
    return np.sqrt(np.maximum(E, 0)), y0 * M.sum(), M.sum()


def sumrule(wf, r, lo, hi, n=1, q=3, p=6, step=.75):
    "S(r): all loose waves, each by its strength and e^(-m r)"
    ed = np.concatenate([[0], np.geomspace(lo, hi, int(np.log(hi / lo) / step) + 2)])
    m, y, _ = spectrum1(wf, ed, p, n, q)
    return (y * np.exp(-np.outer(np.atleast_1d(r), m))).sum(1)


class Ways:
    "n crossing ways, like sides each, w = 1 + sum f_i(s_i): tensor grid, rational Krylov from our place, waves of the flat room as helper"
    def __init__(s, fs, eds, p, q):
        n = s.n = len(fs)
        _, w, D = gll(p)
        X, W, F, s.bi, G = [], [], [], [], []
        R = s.R = lambda a, i: a.reshape([-1 if j == i else 1 for j in range(n)])
        for f, ed in zip(fs, eds):
            a, b = mesh(ed, p)
            ne = len(ed) - 1
            g, bi = np.zeros((ne * (p + 1), len(a))), np.zeros(ne * (p + 1), int)
            for k in range(ne):
                h, c = ed[k + 1] - ed[k], slice(k * (p + 1), (k + 1) * (p + 1))
                g[c, k * p:k * p + p + 1] = D * (2 / h) * np.sqrt(w * h / 2)[:, None]
                bi[c] = np.arange(k * p, k * p + p + 1)
            X.append(a), W.append(b), F.append(f(a)), s.bi.append(bi), G.append(g / np.sqrt(b)[None])
        we, Wt = 1., 1.
        for i in range(n):
            we, Wt = we + R(F[i], i), Wt * R(W[i], i)
        rho = we ** -float(q)
        s.sh, s.G, s.W = [len(a) for a in X], G, W
        s.M, s.is2 = rho * Wt, 1 / np.sqrt(rho)
        s.r = [np.take(rho, s.bi[i], axis=i) for i in range(n)]
        ev = [np.linalg.eigh(g.T @ g) for g in G]
        s.Q, s.lam = [e[1] for e in ev], 0.
        for i in range(n):
            s.lam = s.lam + R(ev[i][0], i)
        s.z = np.sqrt(s.M / s.M.sum())

    def ax(s, A, v, i):
        sh = v.shape
        a, b = int(np.prod(sh[:i])), int(np.prod(sh[i + 1:]))
        o = A @ v.reshape(sh[i], b) if i == 0 else (v.reshape(a, sh[i]) @ A.T if b == 1 else np.matmul(A, v.reshape(a, sh[i], b)))
        return o.reshape(sh[:i] + (A.shape[0],) + sh[i + 1:])

    def op(s, v):
        u, y = v * s.is2, np.zeros_like(v)
        for i in range(s.n):
            y += s.ax(s.G[i].T, s.ax(s.G[i], u, i) * s.r[i], i)
        return y * s.is2

    def solve(s, b, c, tol):
        def pre(v):
            for i in range(s.n):
                v = s.ax(s.Q[i].T, v, i)
            v = v / (s.lam + c)
            for i in range(s.n):
                v = s.ax(s.Q[i], v, i)
            return v - s.z * (s.z * v).sum()
        x, r = np.zeros_like(b), b.copy()
        d = h = pre(r)
        g, b0 = (r * h).sum(), sqrt((b * b).sum())
        for _ in range(500):
            a = s.op(d) + c * d
            al = g / (d * a).sum()
            x, r = x + al * d, r - al * a
            if sqrt((r * r).sum()) < tol * b0:
                break
            h = pre(r)
            g, g0 = (r * h).sum(), g
            d = h + g / g0 * d
        return x - s.z * (s.z * x).sum()

    def waves(s, poles, rounds=3, tol=1e-7):
        v = -s.z * s.z.flat[0]
        v.flat[0] += 1
        c0 = sqrt((v * v).sum())
        Q = [s.z.ravel(), v.ravel() / c0]
        for _ in range(rounds):
            for c in poles:
                v, B = s.solve(Q[-1].reshape(s.sh), c, tol).ravel(), np.array(Q)
                v = v - B.T @ (B @ v)
                v -= B.T @ (B @ v)
                nn = np.linalg.norm(v)
                if nn > 1e-10:
                    Q.append(v / nn)
        B = np.array(Q[1:])
        H = B @ np.array([s.op(b.reshape(s.sh)).ravel() for b in B]).T
        E, U = np.linalg.eigh((H + H.T) / 2)
        return np.sqrt(np.maximum(E, 0)), (U[0] * c0) ** 2 / s.z.flat[0] ** 2

    def curve(s, r, poles, rounds=3, tol=1e-7):
        m, y = s.waves(poles, rounds, tol)
        return (y * np.exp(-np.outer(np.atleast_1d(r), m))).sum(1)

    def mend(s, r):
        "what the grid does to a flat room, taken away"
        wt = 1.
        for i in range(s.n):
            wt = wt * s.R((s.Q[i][0] / sqrt(s.W[i][0])) ** 2, i)
        m = np.sqrt(np.maximum(s.lam, 0)).ravel()
        return s.M.sum() * np.array([flat(s.n) * 2 ** s.n / x ** s.n - (wt.ravel() * np.exp(-m * x)).sum() for x in r])


def flat(n):
    "flat room of n ways: all waves at one spot, sum of e^(-m r) = flat(n)/r^n"
    return 2 * pi ** (n / 2) / gamma(n / 2) * gamma(n) / (2 * pi) ** n


def two(f1, f2, r, lo=.1, hi=3000., k=10, p=6, tol=1e-8):
    ed = np.concatenate([[0], np.geomspace(lo, hi, k)])
    return Ways([f1, f2], [ed] * 2, p, 4).curve(r, np.geomspace(1e-5, 2e3, 8), 4, tol)


thick = lambda l, d=1.: (lambda s: (np.sqrt(d * d + s * s) - d) / l)
thin = lambda l: (lambda s: s / l)


# ------------------------------------------------------------------ the even bend, exact
def even_exact(x):
    "S for one thin plane, one even way: x = r/l (Bessel's waves)"
    g = lambda m: np.exp(-m * x) / (m * (j1(m) ** 2 + y1(m) ** 2))
    return 2 / pi ** 2 * (quad(g, 0, 1, limit=200, epsabs=0)[0] + quad(g, 1, 1 + 40 / x, limit=800, epsabs=0)[0])


_u = np.log(np.geomspace(1e-4, 1e4, 241))
_tab = CubicSpline(_u, np.log(np.concatenate([sumrule(lambda s: 1 + s, x, .1 * min(x[0], 1), 1e4 * max(x[-1], 1), p=8)
                                              for x in np.split(np.exp(_u), range(30, 241, 30)) if len(x)])))


def even(x):
    "the same from a table, at any x"
    x = np.log(x)
    return np.exp(np.where(x < _u[0], _tab(_u[0]) - (x - _u[0]), np.where(x > _u[-1], _tab(_u[-1]) - 2 * (x - _u[-1]), _tab(np.clip(x, _u[0], _u[-1])))))


# ------------------------------------------------------------------ the machine, one wide way
class Shape:
    """w' = g exp(-int_s^inf e dln s).  e = dln w'/dln s, a smooth curve through knots in ln s; e >= 0: nothing below nought.
    A thin plane with an even way has e = 0 throughout; a plane made by a smooth field has e = 1 in its middle."""
    def __init__(s, kn, sub=8):
        s.kn = np.asarray(kn)
        d = s.kn[1] - s.kn[0]
        h = s.h = d / sub
        lo = int(np.ceil(7 / h))
        s.x = s.kn[0] + h * (np.arange(lo + len(kn) * sub + 1) - lo)
        kx = np.append(s.kn, s.kn[-1] + d)
        sp = CubicSpline(kx, np.eye(len(kx))[:, :-1], bc_type='natural')
        s.B, s.Bm = sp(np.clip(s.x, kx[0], kx[-1])), sp(np.clip(s.x[1:] - h / 2, kx[0], kx[-1]))
        s.sx, s.sm = np.exp(s.x), np.exp(s.x[1:] - h / 2)

    def prof(s, p):
        g, e, h = np.exp(p[0]), np.asarray(p[1:]), s.h
        ex, em = s.B @ e, s.Bm @ e
        I = np.concatenate([[0], np.cumsum(h / 6 * (ex[:-1] + 4 * em + ex[1:]))])
        fp = g * np.exp(I - I[-1])
        fm = g * np.exp(I[:-1] + h * (5 * ex[:-1] + 8 * em - ex[1:]) / 24 - I[-1])
        f = fp[0] * s.sx[0] / (1 + ex[0]) + np.concatenate([[0], np.cumsum(h / 6 * (fp[:-1] * s.sx[:-1] + 4 * fm * s.sm + fp[1:] * s.sx[1:]))])
        return ex, fp, f

    def w(s, p):
        ex, fp, f = s.prof(p)
        H = CubicHermiteSpline(s.x, np.log(f), fp * s.sx / f)

        def W(t):
            t = np.asarray(t, float)
            y, o = np.log(np.maximum(t, 1e-300)), np.zeros_like(t)
            a, b = y < s.x[0], y > s.x[-1]
            c = ~(a | b)
            o[c] = np.exp(H(y[c]))
            o[b] = f[-1] + fp[-1] * (t[b] - s.sx[-1])
            o[a] = f[0] * np.exp((y[a] - s.x[0]) * (1 + ex[0]))
            return 1 + o
        return W

    def hill(s, p, at):
        "slope w'; kappa5 V = -6 w'^2 + 1.5 w w''; field, sqrt(kappa5 stiffness) = int sqrt(3 w''/w) ds  (one wide way, flat sky)"
        ex, fp, f = s.prof(p)
        w, w2 = 1 + f, np.maximum(ex * fp / s.sx, 0)
        k = V("r11", 6, 5)
        v, t = -k * fp ** 2 + 1.5 * w * w2, np.sqrt(3 * w2 / w)
        ph = t[0] * s.sx[0] + np.concatenate([[0], np.cumsum(np.diff(s.sx) * (t[1:] + t[:-1]) / 2)])
        return np.array([np.interp(np.log(at), s.x, a) for a in (fp, v, ph)])


def prior(kn, sd, L):
    K = sd ** 2 * np.exp(-(kn[:, None] - kn[None]) ** 2 / 2 / L ** 2) + 1e-6 * np.eye(len(kn))
    return np.linalg.inv(np.linalg.cholesky(K))


def evenfit(r, E, sg, fac):
    "one number: the best even bend, its chi^2, that of no bend, and the 95 edges"
    chi = lambda x: (((E - fac * even(r / np.exp(x))) / sg) ** 2).sum()
    g = np.linspace(np.log(r.min()) - 14, np.log(r.max()) + 4, 800)
    k = int(np.argmin([chi(x) for x in g]))
    m = minimize_scalar(chi, bounds=(g[max(k - 1, 0)], g[min(k + 1, 799)]), method='bounded', options=dict(xatol=1e-10))
    f = lambda x: chi(x) - m.fun - 2.71
    return dict(l=np.exp(m.x), chi=m.fun, none=((E / sg) ** 2).sum(), lo=np.exp(brentq(f, g[0], m.x)) if f(g[0]) > 0 else 0.,
                hi=np.exp(brentq(f, m.x, g[-1])) if f(g[-1]) > 0 else np.inf)


def fit(r, E, sg, fac=4 / 3, dx=.35, sd=.7, L=1., n=1, q=3, low=0., l0=None, a=.15, b=3.):
    "slope of the pace against depth, free in form; prior: e is smooth over about one e-fold of depth, of size 0.7"
    kn = np.log(a * r.min()) + dx * np.arange(int(np.ceil(np.log(b * r.max() / (a * r.min())) / dx)) + 1)
    S, P = Shape(kn), prior(kn, sd, L)
    l0 = l0 or evenfit(r, E, sg, fac)['l']
    lo, hi = .15 * min(r.min(), l0), 1e4 * max(r.max(), l0)
    mod = lambda p: fac * sumrule(S.w(p), r, lo, hi, n, q)
    p = np.r_[-np.log(l0), np.full(len(kn), .2)]
    lb, ub = np.r_[-60, np.full(len(kn), low)], np.r_[60, np.full(len(kn), 50.)]
    for fl in [x for x in (.1, 1e-2, 1e-3, 1e-4, 1e-5) if x > (sg / np.abs(E)).min()] + [0.]:
        s_ = np.maximum(sg, fl * np.abs(E))

        def jac(p, h=1e-4):
            f0 = mod(p)
            return np.r_[np.array([(mod(p + h * u) - f0) / h / s_ for u in np.eye(len(p))]).T, np.c_[np.zeros(len(kn)), P]]
        o = least_squares(lambda p: np.r_[(mod(p) - E) / s_, P @ p[1:]], np.clip(p, lb + 1e-9, ub - 1e-9), jac, bounds=(lb, ub),
                          x_scale='jac', max_nfev=25, ftol=1e-4 if fl else 1e-6, xtol=1e-6)
        p = o.x
    return S, p, np.linalg.inv(o.jac.T @ o.jac), (o.fun[:len(r)] ** 2).sum(), o.jac[:len(r)], P


def read_one(r, E, sg, fac=4 / 3, quiet=False):
    """-> dict with 'says': 'only a top' | 'no such hill fits' | 'bend, no hill' | 'hill', and the table (depth, slope, hill, field, each with its error, read?)"""
    sg = np.sqrt(sg ** 2 + (1e-6 * E) ** 2)                                           # the machine's own error, 1 in a million
    ev = evenfit(r, E, sg, fac)
    out = dict(even=ev, says='only a top')
    if V("r12", ev['none'] - ev['chi'] < 9 or not ev['lo'] > 0, False):
        return out
    nets = [fit(r, E, sg, fac), fit(r, E, sg, fac, dx=.25, sd=1.5, L=.5)]              # second reader: a finer, looser net beside it;
    fine = V("r25", nets[0][3] > nets[1][3] + 9, False)                               # if that fits better, a turn is sharper than an e-fold
    (S, p, C, chi, J, P), other = nets[::-1] if fine else nets
    gain, nread = ev['chi'] - chi, np.trace(C @ J.T @ J)
    out.update(chi=chi, gain=gain, numbers=nread, points=len(r), fine=fine)
    if V("r23", chi > len(r) + 4 * sqrt(2 * len(r)), False):
        out['says'] = 'no such hill fits'
        return out
    if V("r13", gain < 9 + 2 * (nread - 1), False):
        out['says'] = 'bend, no hill'
        return out
    at = np.geomspace(.2 * r.min(), 2 * r.max(), int(np.log(10 * r.max() / r.min()) / .5) + 2)
    h0 = S.hill(p, at)
    G = np.array([(S.hill(p + 1e-4 * u, at) - h0) / 1e-4 for u in np.eye(len(p))])
    err = np.sqrt(np.einsum('ikj,il,lkj->kj', G, C, G))
    if not fine and V("r25", True, False):
        err = np.maximum(err, np.abs(other[0].hill(other[1], at) - h0))               # what the two nets say unlike is an error, too
    Be = np.array([np.interp(np.log(at), S.x, c) for c in S.B.T]).T                 # e at the depths asked for
    sde = np.sqrt(np.einsum('ji,ik,jk->j', Be, C[1:, 1:], Be))                       # e's error; the prior's own is 0.7
    few = .54 if fine else .25                                                        # a third of what the net itself allows
    span = np.ptp(h0[1][sde < few]) if (sde < few).any() else 0.
    out.update(says='hill', at=at, slope=h0[0], V=h0[1], field=h0[2], err=err, sde=sde, told=(sde < few) & (err[1] < .1 * span))
    if V("r13", out['told'].sum() < 3, False):
        out['says'] = 'bend, no hill'
    return out


# ------------------------------------------------------------------ four alike fields, hill of fourth order: three numbers
def turn(b):
    "one sheet of V = -a r^2/2 + alpha sum Phi^4/4 + beta sum Phi_I^2 Phi_J^2/2 (a = 2, alpha = 1, beta = b): one turns, three look on"
    from scipy.integrate import solve_bvp
    a, v = 2., sqrt(2. / (1 + 3 * b))
    f = lambda s, y: np.array([y[1], -a * y[0] + y[0] ** 3 + 3 * b * y[0] * y[2] ** 2, y[3], -a * y[2] + y[2] ** 3 + b * y[2] * (y[0] ** 2 + 2 * y[2] ** 2)])
    x = np.linspace(0, 14, 281)
    o = solve_bvp(f, lambda l, r: np.array([l[0], l[3], r[0] - v, r[2] - v]), x, np.array([v * np.tanh(x), v / np.cosh(x) ** 2, v + 0 * x, 0 * x]), tol=1e-8, max_nodes=20000)
    s = np.linspace(0, 14, 2801)
    h, y, m = s[1], o.sol(s), o.sol(s[1:] - s[1] / 2)
    d, dm = y[1] ** 2 + 3 * y[3] ** 2, m[1] ** 2 + 3 * m[3] ** 2
    fp = np.concatenate([[0], np.cumsum(h / 6 * (d[:-1] + 4 * dm + d[1:]))])
    c = fp[-1]
    fp = fp / c
    return s, fp, c, ((1 - fp)[1:] + (1 - fp)[:-1]).sum() / 2 * h, y


def sheet(b, width, l=1.):
    "w - 1 along one way; width = int (1 - w'/w'_far) ds"
    s, fp, _, t1, _ = turn(b)
    dl = width / t1
    F = CubicHermiteSpline(s, fp, np.gradient(fp, s)).antiderivative()
    return lambda t: np.where(t / dl < s[-1], F(np.minimum(t / dl, s[-1])), F(s[-1]) + (t / dl - s[-1])) * dl / l


def table4():
    "fourways_1059.tsv: ln of S(r/l) for widths and beta/alpha; made by --table"
    A = np.loadtxt(os.path.join(HERE, "fourways_1059.tsv"), comments="#")
    b, t, rg = np.unique(A[:, 0]), np.unique(A[:, 1]), np.geomspace(.4, 16, 17)
    A = A[np.lexsort((A[:, 1], A[:, 0]))]
    return b, t, rg, np.log(A[:, 3:]).reshape(len(b), len(t), -1)


class Four:
    def __init__(s):
        s.b, s.t, s.rg, T = table4()
        s.sp = [RectBivariateSpline(s.b, np.log(s.t), T[:, :, k], kx=3, ky=3) for k in range(T.shape[2])]

    def __call__(s, r, l, width, b):
        y = np.array([float(f(b, np.log(width / l))[0, 0]) for f in s.sp])
        return np.exp(CubicSpline(np.log(s.rg), y)(np.log(r / l)))


def read_four(r, E, sg, fac=4 / 3, own=0.):
    "three numbers of four alike fields: l, width over l, beta/alpha; own: the table's own error, part of E, added"
    F, sg = Four(), np.sqrt(sg ** 2 + (own * E) ** 2)
    best = None
    lb, ub = np.array([log(r.max() / 16), log(F.t[0]), F.b[0]]), np.array([log(r.min() / .4), log(F.t[-1]), F.b[-1]])
    if (ub <= lb).any():
        return dict(says='distances reach wider than the table: 0.4 to 16 l')
    res = lambda p: (fac * F(r, np.exp(p[0]), np.exp(p[0] + p[1]), p[2]) - E) / sg
    for t0 in (.45, .9, 1.6):
        for b0 in (.0, .6):
            p0 = np.clip([(lb[0] + ub[0]) / 2, log(t0), b0], lb + 1e-3 * (ub - lb), ub - 1e-3 * (ub - lb))
            o = least_squares(res, p0, bounds=(lb, ub), x_scale=[.1, .3, .3], diff_step=1e-4, max_nfev=60)
            best = o if best is None or o.cost < best.cost else best
    C = np.linalg.pinv(best.jac.T @ best.jac)
    e = np.sqrt(np.diag(C))
    out = dict(chi=2 * best.cost, l=np.exp(best.x[0]), dl=np.exp(best.x[0]) * e[0], width=np.exp(best.x[1]), dwidth=np.exp(best.x[1]) * e[1], b=best.x[2], db=e[2])
    out['says'] = 'only a top' if (E / sg).max() < 3 else 'three numbers' if e[1] < .3 and e[2] < .2 else 'two numbers' if e[1] < .3 else 'bend, no hill'
    s, fp, c, t1, _ = turn(out['b'])
    dl = out['width'] / t1                     # a = 2/dl^2 ; 6 w''/w = kappa (Phi1'^2 + 3 eta'^2): kappa x (scale)^2 x c/dl = 6/l
    amp = 6 * dl / c                           # kappa x (field's unit)^2, in units l = 1
    out.update(t=dl, a=2 / dl ** 2, kalpha=(2 / dl ** 2) / 2 / amp, valley=sqrt(amp * 2 / (1 + 3 * out['b'])))
    return out


# ------------------------------------------------------------------ made-up tables, and reading a file
def made(which, noise, seed=1059, n=40):
    rng = np.random.default_rng(seed)
    if which == 'four':
        r = np.geomspace(.5, 10, 24)
        E = 4 / 3 * Four()(r, 1., .8, .3)
    elif which == 'far':
        r = np.geomspace(300, 3000, 12)
        return r, 2 / 3 / r ** 2 + noise * rng.normal(size=12), np.full(12, noise)
    else:
        r = np.geomspace(.1, 30, n)
        E = 4 / 3 * sumrule((lambda s: np.sqrt(1 + s * s)) if which == 'sech' else (lambda s: 1 + s), r, .01, 1e6, p=8)
    sg = np.maximum(noise, 1e-9) * E
    return r, E + noise * E * rng.normal(size=len(r)), sg


def parse(path):
    rows, ways, light, own = [], 'one', False, .003
    for ln in open(path, encoding='utf8'):
        t = ln.strip()
        if t.startswith('#'):
            if t.lower().startswith('# ways:'):
                ways = t.split(':')[1].split()[0].lower()
            light |= t.lower().startswith('# light')
            own = float(t.split(':')[1]) if t.lower().startswith('# own:') else own
        elif t:
            rows.append([float(x) for x in t.replace(',', ' ').split()[:3]])
    a = np.array(sorted(rows))
    if a.ndim != 2 or a.shape[1] != 3 or len(a) < 4 or (a[:, 0] <= 0).any() or (a[:, 2] <= 0).any():
        raise SystemExit("refused: at least four lines 'distance extra error', distances and errors over nought")
    return a[:, 0], a[:, 1], a[:, 2], ways, light, own


def show(path):
    r, E, sg, ways, light, own = parse(path)
    fac = 1. if light else 4 / 3
    if any('made up' in ln.lower() for ln in open(path, encoding='utf8') if ln.startswith('#')):
        print("THE TABLE CALLS ITSELF MADE UP: nobody has measured it.")
    print(f"{len(r)} distances from {r.min():.4g} to {r.max():.4g}; ways: {ways}; {'light' if light else 'bodies at rest'}")
    if ways == 'four':
        o = read_four(r, E, sg, fac, own)
        print("says:", o['says'], "(the table's own error, %g of the pull, counted in)" % own)
        if 'l' in o:
            print(f"  l = {o['l']:.4g} +- {o['dl']:.2g}   width/l = {o['width']:.4g} +- {o['dwidth']:.2g}   touch beta/alpha = {o['b']:.3g} +- {o['db']:.2g}   chi^2 {o['chi']:.1f};  half thickness t/l = {o['t']:.4g}")
            if o['says'] == 'three numbers':
                print(f"  V = -a/2 r^2 + alpha/4 sum Phi^4 + beta/2 sum Phi^2 Phi^2:  a l^2 = {o['a']:.4g}, alpha l^2/kappa8 = {o['kalpha']:.4g}, valley x sqrt(kappa8) = {o['valley']:.4g}")
        return o
    o = read_one(r, E, sg, fac)
    ev = o['even']
    print("says:", o['says'])
    if o['says'] == 'only a top':
        print(f"  flat within errors: only l under {ev['hi']:.4g} (95 in 100, even way, like sides). No hill can be told.")
        return o
    print(f"  even bend: l = {ev['l']:.5g}, 95 edges {ev['lo']:.5g} to {ev['hi']:.5g}, chi^2 {ev['chi']:.1f}; free shape: chi^2 {o['chi']:.1f} at {o['points']} points, {o['numbers']:.1f} numbers told")
    if o['says'] == 'no such hill fits':
        print("  none of the shapes that I can draw (one wide way, like sides, nothing below nought, no turn sharper than half an e-fold of depth) gives this table:"
              " more ways, sides unlike, a closed way, another light kind, a sharper turn, or errors told too small.")
        return o
    if o['says'] == 'bend, no hill':
        print("  an even bend does as well as any other shape: the hill is not told." if o['gain'] < 9 + 2 * (o['numbers'] - 1) else
              "  it is no even bend, but the shape isn't told at three depths or more.")
        return o
    if o['fine']:
        print("  a turn sharper than an e-fold of depth is in it: read with the finer net, errors wider.")
    print("  depth (light's count) | slope of 1/pace | hill x kappa5 | field x sqrt(kappa5) |   units: those of the distances")
    for k in range(len(o['at'])):
        e = o['err'][:, k]
        print(f"  {o['at'][k]:10.4g}  {o['slope'][k]:10.4g} +- {e[0]:8.2g}  {o['V'][k]:10.4g} +- {e[1]:8.2g}  {o['field'][k]:7.3f} +- {e[2]:.3f}  {'read' if o['told'][k] else 'NOT read'}")
    return o

# ------------------------------------------------------------------ checks
CHECKS = []


def check(f):
    CHECKS.append(f)
    return f


def near(l, r):
    "thin walls: room, first two steps of S + 1 close up. e1 = sum 1/l, p2 = sum 1/l^2, e2 = pairs"
    n, q = len(l), len(l) + 2
    N, e1, p2 = 2 ** n * prod(l) / factorial(n + 1), sum(1 / x for x in l), sum(1 / x ** 2 for x in l)
    e2 = (e1 ** 2 - p2) / 2
    c1, c2 = sqrt(pi) / 2 * q * e1, q * (q - 2) / 4 * p2 + (pi * q * q / 4 - 2 * q / pi) * e2
    a = gamma((n + 1) / 2)
    return N * flat(n) / r ** n * (1 + c1 * r / 2 * gamma(n / 2) / a + c2 * r * r / 4 * gamma((n - 1) / 2) / a)


@check
def r01():
    "one way: the sum over waves agrees with the exact even bend (Bessel's waves) to 1e-5, near and far"
    q = V("r01", 3, 4)
    r = np.array([.05, .3, 1, 5, 20])
    return np.abs(sumrule(lambda s: 1 + s, r, .005, 1e6, q=q, p=7) / [even_exact(x) for x in r] - 1).max() < 1e-5


@check
def r02():
    "two crossing ways, unlike, solved on a grid: close up 1 + S = l1 l2/(3 pi r^2) with my two next steps, to 1 in 100"
    l, r = (1., 1.7), np.array([.1, .14, .2])
    S = two(thin(1.), thin(1.7), r) + V("r02", 1, 0)
    return np.abs(near(l, r) / S - 1).max() < .012


@check
def r03():
    "the same pair far off: S -> (l1^2 + l2^2)/(2 r^2), squares added"
    r = np.array([80., 160.])
    S = two(thin(1.), thin(1.7), r, hi=6000., k=14)
    c = S * r * r / (V("r03", 1 + 1.7 ** 2, 2.7 ** 2) / 2)
    return .985 < c[0] < c[1] < 1.001


@check
def r04():
    "a wide way and a narrow one (1 and 0.01): 1/r between them as one way alone, 1/r^2 nearer; they cross at l2/3"
    r = np.array([.0004, .1])
    ed = [np.concatenate([[0], np.geomspace(1.5e-4, 300, 14)]), np.concatenate([[0], np.geomspace(1.5e-4, 300, 14)])]
    S = Ways([thin(1.), thin(.01)], ed, 6, 4).curve(r, np.geomspace(1e-3, 1e8, 8), 4, 1e-8) + 1
    one = 1 + even_exact(.1)
    x = V("r04", .01 / 3, .01)                                                       # where l1/(pi r) = l1 l2/(3 pi r^2)
    return abs(S[1] / one - 1) < .04 and abs(S[0] / near((1., .01), .0004) - 1) < .02 and abs(1 / x - .01 / (3 * x * x)) < 1e-9


@check
def r05():
    "four unlike thin walls out of four readings of one curve: room, sum 1/l, sum 1/l^2, sum l^2 -> the four lengths"
    l = [1., 1.5, 2.2, 3.4]
    N, e1, p2, far = 16 * prod(l) / 120, sum(1 / x for x in l), sum(1 / x ** 2 for x in l), sum(x * x for x in l)
    e4, e2 = 16 / (120 * N), (e1 ** 2 - p2) / 2
    e3 = sqrt(e4 ** 2 * far + V("r05", 2, -2) * e2 * e4) if e4 ** 2 * far + V("r05", 2, -2) * e2 * e4 > 0 else 0.
    return np.abs(np.sort(1 / np.roots([1, -e1, e2, -e3, e4]).real) - l).max() < 1e-6


def heat(n, K):
    """local sums at our place, w = 1 + sum_i sum_j c_ij s_i^(2j): a_1..a_K of the heat law, exact; returns polynomials in the c_ij as dicts.
    (k + x.grad) a_k = Lap a_(k-1) - U a_(k-1)"""
    from sympy import ring, QQ
    names = ["s%d" % i for i in range(n)] + ["c%d_%d" % (i, j) for i in range(n) for j in range(1, K + 1)]
    R, *g = ring(names, QQ)
    s, c = g[:n], {(i, j): g[n + i * K + j - 1] for i in range(n) for j in range(1, K + 1)}
    q = n + 2
    cut = lambda p, d: R.from_dict({m: v for m, v in p.items() if sum(m[:n]) <= d})
    top = 2 * K - 2
    w1 = sum(c[i, j] * s[i] ** (2 * j) for i in range(n) for j in range(1, K + 1))
    inv, t = R(1), R(1)
    for _ in range(K):
        t = cut(-t * w1, top)
        inv += t
    g2, lap = sum(w1.diff(x) ** 2 for x in s), sum(w1.diff(x).diff(x) for x in s)
    U = cut(QQ(q * (q + 2), 4) * cut(g2, top) * cut(inv * inv, top) - QQ(q, 2) * cut(lap, top) * inv, top)
    a, out = R(1), []
    for k in range(1, K + 1):
        d = 2 * (K - k)
        b = cut(sum(a.diff(x).diff(x) for x in s) - U * a, d)
        a = R.from_dict({m: v / (k + sum(m[:n])) for m, v in b.items()})
        out.append(R.from_dict({m: v for m, v in a.items() if sum(m[:n]) == 0}))
    return R, c, out


@check
def r06():
    "order by order the curve gives one number, in which the newest terms of all ways stand with one and the same weight, never nought"
    ok = True
    for n, K in ((2, 4), (4, 2)):
        R, c, a = heat(n, K)
        for k in range(1, K + 1):
            new = [a[k - 1].coeff(c[i, k]) for i in range(n)]
            want = Fr((n + 2) * factorial(k - 1) * factorial(2 * k), 2 * factorial(2 * k - 1))
            ok &= all(Fr(int(x.numerator), int(x.denominator)) == want * V("r06", 1, 2) for x in new)
            if k < K:
                ok &= all(a[k - 1].coeff(c[i, k + 1]) == 0 for i in range(n))
    return ok


@check
def r07():
    "a part of the hold that isn't round counts nought at first go: the g over a Gaussian cloud; and w^2(s1^2 - s2^2) only squared"
    m2, m4 = 1, 3                                                                    # one way's even moments, width 1
    g = 4 * m4 - Fr(V("r07", 1, 2), 2) * (4 * m4 + 12 * m2 * m2)
    K = lambda x: sqrt(x / np.sinh(x)) * sqrt(x / np.sin(x))
    return g == 0 and abs((K(.02) - 1) / (K(.01) - 1) - 16) < .1                       # x^2 ~ strength: x^4 is strength squared


@check
def r08():
    "two crossing fields have a round twin: one heap round our place, nothing below nought, same curve to 2e-5"
    r = np.geomspace(.2, 15, 14)
    A = two(thick(1.), thick(1.), r, k=10)
    S, p, C, chi, _, _ = fit(r, A, 1e-5 * A, 1., dx=.5, n=V("r08", 2, 1), q=4, l0=1., a=.12)
    return sqrt(chi / len(r)) * 1e-5 < 2e-5 and p[1:].min() >= 0


# an unlike pair found by search: way 1 (length, width of a thick turn); way 2: ln far slope, first knot, e at eight knots 0.7 apart
TWIN = (1.12, 0.986383216, 0.136846291, log(.25),
        (0.9677077, 0.8039608, 0.5280291, 0.2066274, 0.0559909, 0.0032539, 0.0045563, 0.0132489))


@check
def r09():
    "an unlike pair (slopes 0.89 and 1.15 far in) has the like pair's curve (1 and 1) to 4e-5; nothing below nought in either"
    l1, d1, lnf, kn0, e = TWIN
    r, ed, po = np.geomspace(.2, 15, 16), np.concatenate([[0], np.geomspace(.16, 400, 9)]), np.geomspace(3e-5, 3e2, 6)
    S = Shape(kn0 + .7 * np.arange(len(e)))
    w2 = S.w(np.r_[lnf + V("r09", 0, .05), e])
    c = lambda f, g: Ways([f, g], [ed] * 2, 5, 4).curve(r, po, 3, 1e-8)
    return np.abs(c(thick(l1, d1), lambda s: w2(s) - 1) / c(thick(1.), thick(1.)) - 1).max() < 4e-5 and min(e) >= 0


@check
def r10():
    "finite and exact: a 3 x 3 net of two ways and a chain of one way give our spot the same answers (moments 0 to 12, in fractions)"
    w = lambda i, j: 1 + Fr(i * i, 3) + Fr(j * j, 5)
    pts = [(i, j) for i in range(3) for j in range(3)]
    H = [[Fr(0)] * 9 for _ in pts]
    for a, x in enumerate(pts):
        H[a][a] = 4 + 3 / w(*x)
        for b, y in enumerate(pts):
            if abs(x[0] - y[0]) + abs(x[1] - y[1]) == 1:
                H[a][b] = Fr(-1)
    mul = lambda A, v: [sum(x * y for x, y in zip(row, v)) for row in A]
    dot = lambda u, v: sum(x * y for x, y in zip(u, v))
    v, u, al, be, nn = [Fr(1)] + [Fr(0)] * 8, [Fr(0)] * 9, [], [], Fr(1)
    n0 = nn
    for k in range(7):                                                               # three-term rule without roots
        h = mul(H, v)
        nn = dot(v, v)
        al.append(dot(v, h) / nn)
        x = [a - al[-1] * b - (be[-1] if be else 0) * c for a, b, c in zip(h, v, u)]
        u, v = v, x
        be.append(dot(v, v) / nn)
    T = [[al[i] if i == j else (be[j - 1] if j == i + 1 else 1 if j == i - 1 else Fr(0)) for j in range(7)] for i in range(7)]
    if V("r10", 0, 1):
        T[1][1] += Fr(1, 100)
    a, b = [Fr(1)] + [Fr(0)] * 8, [Fr(1)] + [Fr(0)] * 6
    ok = True
    for k in range(13):
        ok &= a[0] == b[0]
        a, b = mul(H, a), mul(T, b)
    return ok


@check
def r11():
    "the machine, noise 1e-4: pace 1/cosh gives back V = -6 + 7.5 cos^2(field/sqrt 3), within 4 errors where it says 'read', 0.05 between nearest and farthest"
    o = read_one(*made('sech', 1e-4))
    at, k = o['at'], o['told']
    true = -6 + 7.5 / (1 + at ** 2)
    miss, mid = np.abs(o['V'] - true), (at > .1) & (at < 30)
    return o['says'] == 'hill' and k.sum() >= 12 and (miss[k] < 4 * o['err'][1][k] + .01).all() and miss[k & mid].max() < .05


@check
def r12():
    "the machine refuses flat data: only l under so much (0.01 in 300: under 30)"
    o = read_one(*made('far', 1e-5))
    return o['says'] == 'only a top' and 1 < o['even']['hi'] < 3


@check
def r13():
    "the machine refuses the hill where an even bend does as well (thin plane, noise 1 in 100), and gives l to 1 in 100"
    o = read_one(*made('even', 1e-2))
    return o['says'] == 'bend, no hill' and abs(o['even']['l'] - 1) < .01


def singular(r1, r2, per=10):
    "how the curve's ln answers small changes of w'' spread over ln depth, like sides, pace 1/cosh; size of each independent answer"
    r = np.geomspace(r1, r2, int(per * log(r2 / r1)) + 1)
    dx = .12
    kn = np.log(r1 * .02) + dx * np.arange(int(log(r2 / r1 * 1500) / dx))
    S = Shape(kn)
    p = np.r_[0., 1 / (1 + np.exp(2 * kn))]
    mod = lambda p: np.log(sumrule(S.w(p), r, .1 * r1, 1e5 * r2, p=7))
    f0 = mod(p)
    J = np.array([(mod(p + 1e-4 * u) - f0) / 1e-4 for u in np.eye(len(p))[1:]]).T
    return np.linalg.svd(J / sqrt(dx) * sqrt(log(r2 / r1) / (len(r) - 1)), compute_uv=False)


@check
def r14():
    "how many numbers a curve tells: (2/pi^2) ln(1/noise) for each e-fold of distance; slope found by singular values, to 15 in 100"
    a, b = singular(.1, 10), singular(.1, 1000)
    n = lambda s, e: np.interp(-log(e), -np.log(s), np.arange(1, len(s) + 1))
    got = (n(b, 1e-6) - n(a, 1e-6) - n(b, 1e-3) + n(a, 1e-3)) / (log(1e3) * log(100))
    return abs(got / (2 / pi ** V("r14", 2, 1)) - 1) < .15


@check
def r15():
    "why: one distance hears a change at depth s as arctan(2s/r), whose waves in ln s die as e^(-pi w/2)"
    ok = True
    for w in (1., 3., 5.):
        # Int_-inf^inf e^(iwx) d/dx arctan(2 e^x) dx = (pi/2)/cosh(pi w/2) x phase
        x = np.linspace(-30, 30, 120001)
        f = 2 * np.exp(x) / (1 + 4 * np.exp(2 * x))
        z = abs((f * np.exp(1j * w * x)).sum() * (x[1] - x[0]))
        ok &= abs(z / (pi / 2 / np.cosh(pi * w / V("r15", 2, 1))) - 1) < 1e-6
    g = lambda s, r: quad(lambda m: np.exp(-m * r) * np.sin(2 * m * s) / m, 0, 60 / r, limit=400)[0]
    return ok and abs(g(.7, 1.1) - np.arctan(1.4 / 1.1)) < 1e-8


@check
def r16():
    "four alike fields: l, width, beta/alpha come back from a made-up curve of noise 1e-4, within 4 errors"
    r, E, sg = made('four', 1e-4)
    o = read_four(r, E, sg, V("r16", 4 / 3, 1.3))
    return o['says'] == 'three numbers' and abs(o['l'] - 1) < 4 * o['dl'] and abs(o['width'] - .8) < 4 * o['dwidth'] and abs(o['b'] - .3) < 4 * o['db'] and o['chi'] < 60


@check
def r17():
    "pull and light: with k ways open bodies read 2(1+k)/(2+k) of the sum, 4/3, 3/2, 8/5, 5/3, light 1 (weight x weight less trace)"
    ok = True
    for k, want in zip(range(1, 5), (Fr(4, 3), Fr(3, 2), Fr(8, 5), Fr(5, 3))):
        D = 4 + k
        body, ray = lambda d: 1 - Fr(1, d - V("r17", 2, 1)), lambda d: 1
        ok &= body(D) / body(4) == want and ray(D) == ray(4)
    return ok


@check
def r18():
    "the grid in four ways against a second road: w = 1 + sum s_i^2/20 is a sum and is round; one line of depth gives the same, to 3 in 1,000"
    ed, r = np.array([0, 1.2, 3, 7, 14.]), np.array([1.5, 2., 3.])
    W = Ways([lambda s: s * s / 20] * 4, [ed] * 4, 4, 6)
    a = W.curve(r, np.geomspace(.05, 20, 3), 3, 1e-4) + W.mend(r)
    b = sumrule(lambda s: 1 + s * s / 20, r, .1, 3000, n=4, q=V("r18", 6, 5), p=7)
    return np.abs(a / b - 1).max() < 3e-3


@check
def r19():
    "one way, half thickness t far under l, touch 0: the hill is 0.69 t/l of the extra pull at t/10, nought near t, -0.34 at 3t, whatever t is"
    ok = True
    for t in (.01, .001):
        r = np.array([.1, 1., 3.]) * t
        g = sheet(0., turn(0.)[3] * t)
        part = (1 - even(r) / sumrule(lambda s: 1 + g(s), r, .01 * t, 3e4, p=8, step=.5)) / (t if V("r19", True, False) else sqrt(t))
        ok &= np.abs(part - [.685, -.04, -.343]).max() < .01
    return ok


@check
def r20():
    """four slopes part what one height can't: newest terms come in as 1 for other ways, 2k + 1 for the way's own, never singular for k >= 1
    (k = 0, the bends right at our place, come in as a sum only: three numbers stay open)"""
    for k in range(1, 6):
        M = np.ones((4, 4)) + V("r20", 2 * k, 0) * np.eye(4)
        if abs(np.linalg.det(M) / ((2 * k) ** 3 * (2 * k + 4)) - 1) > 1e-9:
            return False
    return True


@check
def r21():
    "four alike crossing fields (width 0.8 l) have a round twin, too: one heap, nothing below nought, same curve to 1 in 1,000"
    F = Four()
    r = F.rg[1:]
    E = F(r, 1., .8, 0.)
    _, p, _, chi, _, _ = fit(r, E, 3e-3 * E, 1., dx=.5, n=V("r21", 4, 2), q=6, l0=.5, a=.12)
    return sqrt(chi / len(r)) * 3e-3 < 1e-3 and p[1:].min() >= 0


@check
def r22():
    "four alike fields: noise times 0.2 is the error of ln l, times 1 that of ln width, times 28 to 43 that of beta/alpha"
    F, r, h = Four(), np.geomspace(.5, 10, 24), .02
    for b in (0., .3, .7):
        g = lambda l, t, b: np.log(F(r, l, t * l, b))
        f0 = g(1., .8, b)
        J = np.array([(g(np.exp(h), .8, b) - f0) / h, (g(1., .8 * np.exp(h), b) - f0) / h, (g(1., .8, b + h) - f0) / h]).T
        e = np.sqrt(np.diag(np.linalg.inv(J.T @ J))) * V("r22", 1, 2)
        if not (e[0] < .6 and .5 < e[1] < 1.6 and 25 < e[2] < 50):
            return False
    return True


@check
def r23():
    "a closed flat way isn't taken for a hill: none of the smooth shapes that the machine draws fits it, noise 1 in 100 (a steep end could)"
    r = np.geomspace(.1, 12, 26)
    E = 4 / 3 * 2 / (np.exp(r) - 1)
    sg = .01 * E
    o = read_one(r, E + sg * np.random.default_rng(3).normal(size=26), sg)
    return o['says'] == 'no such hill fits'


def walls(f, r, s):
    """our bulk's case: one way so wide that it is flat at these distances, three alike walls across it (lengths in the walls' reach):
    the pull over that of the wide way alone, l/(pi r).  Waves of three ways, each spread over the free one: sum y m r K_1(m r)"""
    from scipy.special import k1
    ed = np.array([0, .5 * s, 1.3 * s, 3 * s + .6, 3 * s + 3, 3 * s + 12, 3 * s + 60])
    W = Ways([f] * 3, [ed] * 3, 4, V("r24", 6, 5))
    r = np.atleast_1d(r)
    m, y = W.waves(np.geomspace(3e-3, 300 / s ** 2, 6), 4, 1e-7)
    x = np.maximum(m * r[:, None], 1e-12)
    return 1 + (y * x * k1(x)).sum(1)


@check
def r24():
    "one wide way, three alike walls (1054's count for our bulk): 1/r turns into 1/r^4 near a third of their reach; reach, width, touch are all in the curve"
    g = walls(thin(1.), np.array([.1, .3169, 10.]), .4)
    ok = abs(g[2] - 1) < .01 and 4.9 < g[1] < 5.3 and 1.65 < g[0] * 1e-3 * 10 * pi < 1.78
    r, h = np.geomspace(.3, 10, 12), .03
    G = lambda la, lw, b: np.log(walls(sheet(b, .8 * np.exp(lw)), r / np.exp(la), .8))
    f0 = G(0, 0, .3)
    J = np.array([(G(h, 0, .3) - f0) / h, (G(0, h, .3) - f0) / h, (G(0, 0, .3 + h) - f0) / h]).T
    e = np.sqrt(np.diag(np.linalg.inv(J.T @ J)))
    return ok and 10 < e[0] < 60 and 40 < e[1] < 200 and 500 < e[2] < 3000


@check
def r25():
    "second reader: a lawful hill with a second turn farther in (another plane there) is read, not refused, and lies within 4 told errors"
    from math import cosh, tanh
    r = np.geomspace(1, 200, 36)
    lc = lambda x: np.abs(x) + np.log1p(np.exp(-2 * np.abs(x))) - log(2)
    st = lambda s: 6 * (lc((s - 60) / 12) + s / 12)
    w = lambda s: 1 + (5 * lc(s / 5) + 1.5 * (st(s) - st(0 * s))) / 15
    E = 4 / 3 * sumrule(w, r, .05, 1e6, p=8, step=.4)
    sg = .002 * E
    o = read_one(r, E + sg * np.random.default_rng(5).normal(size=36), sg)
    if o['says'] != 'hill':
        return False
    k = o['told'] & (o['at'] < 100)
    s = o['at'][k]
    a, b = (np.tanh(s / 5) + .75 * (1 + np.tanh((s - 60) / 12))) / 15, (1 / np.cosh(s / 5) ** 2 / 5 + .0625 / np.cosh((s - 60) / 12) ** 2) / 15
    return k.sum() >= 5 and (np.abs(o['V'][k] + 6 * a * a - 1.5 * w(s) * b) < 4 * o['err'][1][k]).all()


def main(a):
    global BROKEN
    import time
    if "--read" in a:
        show(a[a.index("--read") + 1])
        return 0
    if "--make" in a:
        nz = float(a[a.index("--make") + 1])
        which = a[a.index("--make") + 2] if len(a) > a.index("--make") + 2 else 'sech'
        r, E, sg = made(which, nz)
        print("# MADE UP by fourread_1059.py --make: no one has measured this. kind %s, noise %g, lengths in l" % (which, nz))
        if which == 'four':
            print("# own: 0")
        print("# ways: %s\n# distance  extra pull (part of Newton's)  error" % ('four' if which == 'four' else 'one'))
        for x in zip(r, E, sg):
            print("%.6g  %.9g  %.3g" % x)
        return 0
    only = [x for x in a if x.startswith("r") and x[1:].isdigit()]
    todo = [f for f in CHECKS if not only or f.__name__ in only]
    bad = 0
    if "--selftest" in a:
        for f in todo:
            t = time.time()
            ok = bool(f())
            bad += not ok
            print("ok  " if ok else "FAIL", f.__name__, f.__doc__.split("\n")[0], "(%.1f s)" % (time.time() - t), flush=True)
        print(len(todo) - bad, "of", len(todo))
        return bad
    if "--mutants" in a:
        caught = 0
        for f in todo:
            BROKEN, t = f.__name__, time.time()
            try:
                ok = bool(f())
            except Exception:
                ok = False
            caught += not ok
            print("caught" if not ok else "MISSED", f.__name__, "(%.1f s)" % (time.time() - t), flush=True)
        BROKEN = None
        print(caught, "of", len(todo), "broken copies caught")
        return len(todo) - caught
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
