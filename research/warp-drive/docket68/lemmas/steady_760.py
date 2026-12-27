#!/usr/bin/env python3
"""steady_760.py -- item 760, task STEADY: does the coin's throat stand still?  The page is STEADY-760.md.  Own
  code throughout.

UNITS.  Lengths in r_h (a hole of the README's energy E), weights in E, G5 so that f_i = 1 - M_i/r^2 + c/r^4.
Q = c/a^4, q_i = sqrt(f_i(a)) the gates, stiffness eta = dp/dsigma, ell(l) = l(l+2) on the three-sphere.
COMPUTED HERE
  S1  (exact) round shakes.  omega^2 = (q1 q2/(q1+q2)) sum H_i/q_i^3 / a^2 by the holder's own clock,
      H = -(1-Q)^2 + f(1+kQ+3 eta(1-Q)) - 2(1+3 eta) f^2, k = 3; against a run of the throat's own equation.
      No lines: never for -1/3 < eta < 7/3, whatever the two weights.
  S2  (exact) the steady region: every stiffness 0..1 at once needs 1/3 < Q < 1.707; at Q = 1: q1 q2 < 2/(1+3 eta).
      The holder's push p/|sigma| = (1 + (1-Q)/(q1 q2))/3.
  S3  the passage, quantum by quantum, size free.  At Q = 1 the size doesn't change (exact).  Least own energy at a size
      a and colours within C: 2a sqrt((C+1)/(C-1)); with gates at most 1 at the start 2C/(C-1), a = 1/sqrt(1-1/C^2).
  S4  lines on our side only: least weight of ours; no passage at a = 1 where theirs pays (a search, no proof).
  S5  lines whose pull goes as r^-k (k = 3 through the three-sphere, 2 stiff lines on our plane, 0 strings and the law
      of 676 when strong, -2 a wall): the least share, and the coin of claim C.
  S6  shakes that aren't round: the linear equations of gravity, the lines' field and the holder.  Tests of them: the
      constraint is kept along the way; the holder's two conservation laws; a mere change of marks gives nothing.
  S7  their growth, waves given off on both sides; short ripples come back to speeds eta and p/|sigma|; with hardly any
      lines the off-centre shake grows as the lines' energy does.
  S8  near cold: growth falls as gate^8 (gate^9 by the far clock); the gate at which it is slower than a write.
  S9  the smooth holder of dust: own energy 2a^2(th1+th2), M_i = 2a^2 cos th_i; layers run through one another.
  S10 how many charges Q = 1 is, by each way of counting; what 15,800 do to the runaway.
  S11 the light thrown back at the hill.
READ in the record: E = 4.14e27 hbar c/r_h, the two l, our plane's push and the law of 676 (tension_sums_750.py,
FIELD-PROOF.md P3), 454 TeV (677), 3.4e13 / 1.4e17 / 3.6e18 (748, 750), a write 3.7e25 to 9.3e28 clocks.
ASSUMED: Einstein's law in five dimensions, a round thin holder that light passes, a perfect fluid unless said.
CLOSED here, not read: how one party finds or reads its share; coupling two entangled sides; states of light.
Run: python3 steady_760.py            the numbers
     python3 steady_760.py --selftest every check, and one mutant for each that must fail
"""
import math
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

MUT = None
S6 = math.sqrt(6.)
near = lambda x, y, t: abs(x - y) <= t


# ---- round ---------------------------------------------------------------------------------------------------------
def H(f, Q, eta, k=3.):
    return -(1 - Q)**2 + f * (1 + k * Q + 3 * eta * (1 - Q)) - 2 * (1 + 3 * eta) * f * f


def rate2(f1, f2, Q1, Q2, eta, a=1., k=3.):
    q1, q2 = math.sqrt(f1), math.sqrt(f2)
    return q1 * q2 / (q1 + q2) * (H(f1, Q1, eta, k) / q1**3 + H(f2, Q2, eta, k) / q2**3) / a**2


def throat_run(M1, M2, c, a0, eta, T, off=1e-6):
    f = lambda r, M: 1 - M / r**2 + c / r**4
    fp = lambda r, M: 2 * M / r**3 - 4 * c / r**5
    q1, q2 = math.sqrt(f(a0, M1)), math.sqrt(f(a0, M2))
    s0 = -(q1 + q2) / a0
    p0 = (fp(a0, M1) / (2 * q1) + fp(a0, M2) / (2 * q2) - 2 * s0) / 3

    def rhs(t, y):
        a, v, s = y
        p = p0 + eta * (s - s0)
        b1, b2 = math.sqrt(f(a, M1) + v * v), math.sqrt(f(a, M2) + v * v)
        return [v, (2 * s + 3 * p - fp(a, M1) / 2 / b1 - fp(a, M2) / 2 / b2) / (1 / b1 + 1 / b2), -3 * (s + p) / a * v]
    y = solve_ivp(rhs, (0, T), [a0 + off, 0, s0 - 3 * (s0 + p0) / a0 * off], rtol=1e-11, atol=1e-14).y[0, -1]
    return (y - a0) / off


def s1():
    rows = [(1, 1, 0, 1.5, 1.), (.25, .29, 0, 1., .3), (.7, 1.7, 1., 1., .33), (.7, 1.7, 1., 1., 1.),
            (.2, 1.2, 1.1, 1., .1)]
    worst = 0
    for M1, M2, c, a, eta in rows:
        Q = c / a**4
        w = rate2(1 - M1 / a**2 + Q, 1 - M2 / a**2 + Q, Q, Q, eta if MUT != "S1" else eta + .2, a)
        said = math.cos(math.sqrt(w) * 3) if w > 0 else math.cosh(math.sqrt(-w) * 3)
        worst = max(worst, abs(throat_run(M1, M2, c, a, eta, 3.) / said - 1))
    f = np.concatenate([np.linspace(1e-4, 1, 4000), np.linspace(1, 40, 4000)])
    top = {e: max(H(f, 0., e)) for e in (-.33, 0., 1., 2.33, 2.4)}
    ok = worst < 1e-3 and all(top[e] < 0 for e in (-.33, 0., 1., 2.33)) and top[2.4] > 0
    return ok, "run against formula to %.0e; no lines: best H at stiffness 0, 1: %.3f, %.3f (never above nought)" % (
        worst, top[0.], top[1.])


def s2():
    f = np.linspace(.001, 4, 8000)
    lo = {}
    for Q in np.arange(.2, 1.9, .002):
        both = (H(f, Q, 0.) > 0) & (H(f, Q, 1.) > 0) & (f > max(0, math.sqrt(Q) - 1)**2 * (Q > 1))
        if both.any():
            lo[round(Q, 3)] = (f[both][0], f[both][-1])
    ends = (min(lo), max(lo))
    k = 2. if MUT != "S2" else 1.5
    rng, bad = np.random.default_rng(2), 0
    for _ in range(3000):
        a, b, e = rng.uniform(.05, 2), rng.uniform(.05, 2), rng.uniform(0, 1)
        bad += (rate2(a * a, b * b, 1., 1., e) > 0) != (a * b < k / (1 + 3 * e))
    ok = near(ends[0], 1 / 3, .004) and near(ends[1], 1 + math.sqrt(.5), .004) and bad == 0
    return ok, "every stiffness at once: Q %.3f to %.3f; clock rates squared at Q = 0.5 %.2f to %.2f, " \
        "1 %.2f to %.2f, 1.5 %.2f to %.2f" % (*ends, *lo[.5], *lo[1.], *lo[1.5])


# ---- the passage ---------------------------------------------------------------------------------------------------
def passage(f1, f2, Q1, Q2, a0, eta, k=3., W=1., n=40):
    """rows a f1 f2 omega^2 own; None if it lets go or a face comes.  Own law p = p0 + eta (sigma - sigma0)"""
    def st(y):
        a, f1, f2 = y
        if min(f1, f2) < 1e-9:
            return None
        z = (a / a0)**(-k - 1)
        return Q1 * z, Q2 * z, rate2(f1, f2, Q1 * z, Q2 * z, eta, a, k)

    def d(y):
        s = st(y)
        if s is None or s[2] <= 0:
            return None
        a, f1, f2 = y
        q1, q2 = math.sqrt(f1), math.sqrt(f2)
        g = s[2] * (q1 + q2) / (q1 * q2)
        p1, p2 = (2 * (1 - f1) - 2 * s[0]) / a, (2 * (1 - f2) - 2 * s[1]) / a
        da = -(1 / (a**3 * q1) + p1 / (4 * a * a * q1**3) - q2 / q1 * (1 / (a**3 * q2) + p2 / (4 * a * a * q2**3))) / g
        return np.array([da, -1 / a**2 + p1 * da, q2 / q1 / a**2 + p2 * da])
    y, h, out = np.array([a0, f1, f2], float), W / n, []
    for i in range(n + 1):
        s = st(y)
        if s is None or s[2] <= 0:
            return None
        if k == 3 and any(Q > 1 and f <= (math.sqrt(Q) - 1)**2 for Q, f in zip(s[:2], y[1:])):
            return None
        out.append([*y, s[2], 2 * y[0]**2 * (math.sqrt(y[1]) + math.sqrt(y[2]))])
        if i == n:
            return np.array(out)
        ks = []
        for w in (0, .5, .5, 1):
            v = d(y + h * w * ks[-1] if ks else y)
            if v is None:
                return None
            ks.append(v)
        y = y + h / 6 * (ks[0] + 2 * ks[1] + 2 * ks[2] + ks[3])
        if not abs(y[0] / a0 - 1) < .6:
            return None


def coin(C, a, Q, eta, k=3., n=40):
    return passage(C * C / ((C * C - 1) * a * a), 1 / ((C * C - 1) * a * a), Q, Q, a, eta, k, n=n)


def stiffest(C, a, k=3., Qs=np.arange(.5, 2.3, .04)):
    best = (-1., 0.)
    for Q in Qs:
        if coin(C, a, Q, max(best[0], 0.), k, 24) is None:
            continue
        lo, hi = max(best[0], 0.), 1.6
        while hi - lo > 3e-3:
            m = (lo + hi) / 2
            lo, hi = (lo, m) if coin(C, a, Q, m, k, 24) is None else (m, hi)
        best = (lo, Q)
    return best


def s3():
    o = coin(2., 1., 1., .5)
    size = np.ptp(o[:, 0])
    out, ok = [], size < 1e-9 and near(o[-1, 1], 1 / 3, 1e-6)
    want = {1.5: .261, 2.: .555, 3.: 1.02}
    for C in (1.5, 2., 3.):
        own = 2 * math.sqrt((C + 1) / (C - 1)) if MUT != "S3" else 2 * C / (C - 1)
        e, Q = stiffest(C, 1.)
        r = coin(C, 1., 1., 0.)
        a = 1 / math.sqrt(1 - 1 / C**2)
        g = coin(C, a, 1., 0.)
        ok = ok and near(r[:, 4].max(), own, 1e-6) and near(e, want[C], .05) and near(g[0, 1], 1, 1e-9)
        ok = ok and near(g[:, 4].max(), 2 * C / (C - 1), 1e-6)
        out.append("C %.1f: a = 1 own %.2f, ours from %.2f, stiffness to %.2f (Q %.2f); gates <= 1: a %.3f own "
                   "%.2f to %.2f" % (
            C, own, 2 - r[0, 1], e, Q, a, 2 * C / (C - 1), (8 * C * C / (C + 1)**2 - 1) / 3))
    M1, M2, a, Q = .694, 1.708, .987, 1.107
    e = max(x for x in np.arange(0, 1, .01) if passage(1 + Q - M1 / a**2, 1 + Q - M2 / a**2, Q, Q, a, x) is not None)
    out.append("the brief's coin (a 0.99, Q 1.1) gets through up to stiffness %.2f" % e)
    rng, low = np.random.default_rng(4), 9
    for _ in range(700):                                        # no coin beats the bound at a = 1 and colours within 2
        Q = rng.uniform(.6, 1.6)
        r = passage(rng.uniform(1, 2.2), rng.uniform(.1, 1.), Q, Q, 1., rng.uniform(0, .5), n=16)
        if r is not None and max(r[0, 1] / r[0, 2], r[-1, 2] / r[-1, 1]) < 4 and r[-1, 0] >= .999:
            low = min(low, r[:, 4].max())
    return ok and low > 3.46, "; ".join(out) + "; least own, random coins within 2: %.2f" % low


def s4():
    q1, q2 = np.linspace(.01, 3, 300)[:, None, None], np.linspace(.05, 1.6, 200)[None, :, None]
    Q = np.linspace(0, 4, 201)[None, None, :]
    least = []
    for eta in (0., 1 / 3, 1.):
        h = H(q1**2, Q, eta) / q1**3 + H(q2**2, 0. if MUT != "S4" else 1., eta) / q2**3
        m = 1 + Q - q1**2
        least.append(np.where((h > 0) & ~((Q > 1) & (m >= 2 * np.sqrt(Q))), m, 9).min())
    rng, got = np.random.default_rng(0), {}
    for a in (1., 1.5):
        n = 0
        for _ in range(3000 if a == 1 else 1500):
            Q = rng.uniform(.5, 4)
            o = passage(1 / a**2 + 2.5 * rng.uniform()**2, rng.uniform(.05, 1.), Q, 0., a, 0., n=10)
            n += o is not None and 1 - o[-1, 2] >= 0            # theirs has no lines: what is left is (1 - f2) a^2
        got[a] = n
    ok = all(near(x, y, .03) for x, y in zip(least, (1., 1.3, 1.31))) and got[1.] == 0 < got[1.5]
    return ok, "lines on ours only: ours weighs at least %.2f, %.2f, %.2f a^2 E (stiffness 0, 1/3, 1); passages " \
        "where theirs pays: %d of 3000 at a = 1, %d of 1500 at a = 1.5" % (*least, got[1.], got[1.5])


def s5():
    f = np.linspace(.0005, 3, 6000)
    out, ok = [], True
    for k, want in ((3, (.3137, .3333, .2929)), (2, (.3787, .4, .3558)), (0, (.6464, .6667, .6236))):
        got = []
        for eta in (0., 1 / 3, 1.):
            got.append(brentq(lambda Q: max(H(f, Q, eta, k if MUT != "S5" else 3)), .05, .95))
        ok = ok and all(near(x, y, 2e-3) for x, y in zip(got, want))
        out.append("k %d: least share %.3f %.3f %.3f" % (k, *got))
    wall = max(H(f, Q, e, -2.).max() for Q in np.arange(0, 6, .05) for e in (0., .5, 1.))
    st = {(k, C): stiffest(C, 1., k)[0] for k in (2, 0) for C in (1.5, 2., 3.)}
    ok = ok and wall <= 1e-3 and near(st[2, 2.], 1 / 3, .02) and st[0, 2.] < 0 and st[0, 1.5] < 0
    out.append("a = 1, stiffest holder that gets through: " + ", ".join("k %d C %.1f %s" % (
        *z, "none" if v < 0 else "%.2f" % v) for z, v in st.items()))
    slow = {e: 2 * math.sqrt(2 * (1 + 3 * e)) - 1 - 3 * e for e in (0., 1 / 3, 1.)}
    out.append("no lines: runs off at %.2f, %.2f, %.2f a clock at the slowest" % tuple(map(math.sqrt, slow.values())))
    return ok, "; ".join(out)


# ---- shakes that aren't round --------------------------------------------------------------------------------------
def Nmat(l, r, M, c, LL):
    """y' = N y for h_tt = f A, h_tr = lam b, h_rr = (A-D)/f, h_ij = r^2 D (times the ripple), field u, lam w"""
    s, p, o, k2 = math.sqrt(c), r**4 - M * r * r + c, np.zeros_like(r), l * (l + 2.)
    wr, ur = (-M * r**2 + 3 * c - r**4) / (r * p), r**8 / p**2
    if l == 1:
        R = [[(-2 * M * r**2 + 3 * c + r**4) / (r * p), (LL * r**4 - M + 2 * r**2) / p, 2 * S6 * s * r / p, o],
             [o, (-M * r**2 + 3 * c - 2 * r**4) / (r * p), o, 2 * S6 * s / r**3],
             [S6 * s / (2 * r**3), S6 * s / (2 * r**4), o, LL - 3 * M / r**4 + 3 * c / r**6 + 3 / r**2],
             [o, o, ur, wr]]
    else:
        R = [[(-3 * M * r**2 + 5 * c + r**4) / (r * p), (5 * M * r**2 - 8 * c - 2 * r**4) / (r * p),
              (3 * LL * r**6 - 2 * M * k2 * r**2 + 2 * c * k2 + 2 * k2 * r**4) / (3 * r**2 * p), 2 * S6 * s * r / p, o],
             [1 / r, (3 * M * r**2 - 4 * c - 2 * r**4) / (r * p), k2 / (3 * r**2), o, o],
             [r**4 / p, r**4 / p, wr, o, 2 * S6 * s / r**3],
             [o, 2 * S6 * s / r**3, o, o, LL - M * k2 / r**4 + c * k2 / r**6 + k2 / r**2], [o, o, o, ur, wr]]
    return np.moveaxis(np.array([[np.broadcast_to(z, r.shape) for z in w] for w in R], complex), (0, 1), (-2, -1))


def tie(l, r, M, c, LL):
    s, p, k2 = math.sqrt(c), r**4 - M * r * r + c, l * (l + 2.)
    if l == 1:
        L = [9 * r**3 * (2 * M * r**2 - 3 * c) * p, 9 * r**2 * (LL * r**6 + M * r**2 - 2 * c) * p,
             -18 * S6 * s * r**5 * p, -18 * S6 * s * p**2]
    else:
        L = [r**3 * p * (6 * M * r**2 - 9 * c + k2 * r**4 - 3 * r**4),
             r**5 * (-3 * LL * r**8 + 6 * M**2 * r**2 - 3 * M * c + 2 * M * k2 * r**4 - 9 * M * r**4
                     - 2 * c * k2 * r**2 - 6 * c * r**2 - 2 * k2 * r**6 + 6 * r**6),
             r**2 * (3 * LL * r**6 + M * k2 * r**2 - 2 * c * k2) * p, -6 * S6 * s * r**5 * p, -2 * S6 * s * k2 * p**2]
    return np.moveaxis(np.array([np.broadcast_to(z, np.shape(r)) for z in L], complex), 0, -1)


def dying(l, M, c, a, lam, n, tol):
    """the solutions that die out (or run outward) far off, at r = a, along a turned path; fixed steps or adaptive"""
    m, nd = (4, 1) if l == 1 else (5, 2)
    LL = lam * lam
    ph = np.exp(1j * np.clip(-np.angle(lam), -1.25, 1.25))
    X = np.maximum(28 / np.abs(lam) / np.cos(np.angle(lam) + np.angle(ph)), 3 * a)
    zz = np.expm1(9 * np.linspace(0, 1, 3001)) / np.expm1(9)
    xx = X[:, None] * zz
    rr = a + xx * ph[:, None]
    pp = rr**4 - M * rr * rr + c
    den = 2 / (a + xx) + np.abs(lam)[:, None] * np.abs(rr**4 / pp) + 2 * np.abs((4 * rr**3 - 2 * M * rr) / pp)
    cum = np.cumsum((den[:, 1:] + den[:, :-1]) / 2 * np.diff(xx, axis=1), 1)
    cum = np.concatenate([np.zeros((len(lam), 1)), cum], 1)
    x = np.array([np.interp(np.linspace(1, 0, 2 * n + 1) * w[-1], w, z) for w, z in zip(cum, xx)])
    rng = np.random.default_rng(1)
    Y = np.repeat((rng.normal(size=(m, nd)) + 1j * rng.normal(size=(m, nd)))[None], len(lam), 0)
    g = tie(l, a + x[:, 0] * ph, M, c, LL)
    g = g / np.linalg.norm(g, axis=1, keepdims=True)
    Y = Y - np.einsum("ni,nj,njk->nik", np.conj(g), g, Y)
    if tol:                                                     # one lam at a time, for very slow growth
        for j in range(len(lam)):
            for x0, x1 in zip(x[j, :-1:n // 6], x[j, n // 6::n // 6]):
                fun = lambda z, y: (ph[j] * Nmat(l, np.array(a + z * ph[j]), M, c, LL[j]) @ y.reshape(m, nd)).ravel()
                y = solve_ivp(fun, (x0, x1), Y[j].ravel(), method="DOP853", rtol=tol, atol=1e-14).y[:, -1]
                Y[j] = np.linalg.qr(y.reshape(m, nd))[0]
        return Y
    N = Nmat(l, a + x * ph[:, None], M, c, LL[:, None]) * ph[:, None, None, None]
    for i in range(n):
        x0, xm, x1 = x[:, 2 * i], x[:, 2 * i + 1], x[:, 2 * i + 2]
        h, t = (x1 - x0)[:, None, None], ((xm - x0) / (x1 - x0))[:, None, None]
        A0, Am, A1 = N[:, 2 * i], N[:, 2 * i + 1], N[:, 2 * i + 2]
        Ah = (.5 - t) * -.5 / t * A0 + -.25 / (t * (t - 1)) * Am + .5 * (.5 - t) / (1 - t) * A1
        k1 = A0 @ Y
        k2 = Ah @ (Y + h / 2 * k1)
        k3 = Ah @ (Y + h / 2 * k2)
        Y = Y + h / 6 * (k1 + 2 * k2 + 2 * k3 + A1 @ (Y + h * k3))
        if i % 8 == 7:
            Y = np.linalg.qr(Y)[0]
    return Y


def side(l, M, c, a, T, n=260, tol=0, Y=None):
    """what one side brings to the holder: first the dying waves, then the shifts R (outward), T (time), L (along)"""
    T = np.atleast_1d(np.asarray(T, complex))
    q, e = math.sqrt(1 - M / a**2 + c / a**4), math.sqrt(6 * c)
    lam = T * q
    Y = dying(l, M, c, a, lam, n, tol) if Y is None else Y
    m, nd = Y.shape[1:]
    dY = Nmat(l, np.full(len(T), a + 0j), M, c, lam * lam) @ Y
    if l == 1:
        A, b, u, w = (Y[:, i] for i in range(4))
        D, dD, C, dA, du = 0 * A, 0 * A, -b / a, dY[:, 0], dY[:, 2]
    else:
        A, D, b, u, w = (Y[:, i] for i in range(5))
        C, dA, dD, du = A - D, dY[:, 0], dY[:, 1], dY[:, 3]
    L, t = lam[:, None], T[:, None]
    J, G = M + 3 * a * a * q * q - 2 * a * a, M + 2 * a * a * q * q - 2 * a * a

    def row(amp, R=0, Tt=0, Lz=0):
        o = np.zeros((len(T), nd + 3), complex)
        o[:, :nd], o[:, nd], o[:, nd + 1], o[:, nd + 2] = amp, R, Tt, Lz
        return o
    sg = 1 if MUT != "S6" else -1
    return dict(
        tt=row(A, 2 * G / (a**3 * q * q), -2 * T * q), tc=row(0, 0, -q, a * a * T), D=row(D, 2 / a),
        Kt=row(t * L * b + G / (2 * a**3 * q) * C - q / 2 * dA,
               (-M * M + 3 * M * a * a * q * q + 4 * M * a * a + a**6 * T * T * q * q + 6 * a**4 * q**4
                - 2 * a**4 * q * q - 4 * a**4) / (a**6 * q**3)),
        X=row(-sg * q / (2 * a) * C + q / 2 * dD, -J / (a**4 * q)), Y=row(0, -1 / (a * a * q)),
        Ft=row(-u / q, e / (a**3 * q)), Kc=row(L * b / 2, T / q, -J / a**3),
        Fn=row(du - e / (2 * a**3) * A + e / (2 * a**3) * C - t * q * L * w, 3 * e / a**4))


def matrix(l, M1, M2, c, a, eta, T, cs2=0., n=260, tol=0):
    """the holder's conditions; nought for some T (growth per holder's clock) means a shake that keeps its shape"""
    k2, T = l * (l + 2), np.atleast_1d(np.asarray(T, complex))
    s1 = side(l, M1, c, a, T, n, tol)
    s2 = s1 if M1 == M2 else side(l, M2, c, a, T, n, tol)
    J = lambda x, y: np.concatenate([x, y], 1)
    nd = s1["tt"].shape[1] - 3
    rows = [J(s1["tt"], -s2["tt"]), J(s1["tc"], -s2["tc"])]
    if l == 1:
        h1, h2 = s1["D"].copy(), s2["D"].copy()
        h1[:, -1] = h2[:, -1] = -2
        rows.append(J(h1, -h2))
        X1, X2 = s1["X"] - s1["Y"], s2["X"] - s2["Y"]
    else:
        rows.append(J(s1["D"], -s2["D"]))
        X1, X2, t = s1["X"] - k2 / 3 * s1["Y"], s2["X"] - k2 / 3 * s2["Y"], T[:, None]
        qq = [math.sqrt(1 - M / a**2 + c / a**4) for M in (M1, M2)]
        w = sum((2 * M / a**3 - 4 * c / a**5) / (2 * q) - q / a for M, q in zip((M1, M2), qq))
        aa = t * t * a * a                                      # cs2: a solid pushes back sideways too
        rows.append(J(s1["Y"], s2["Y"]) if not cs2 else J(
            aa * s1["Y"] + 2 * cs2 * t * (s1["Kc"] + w * s1["tc"]), aa * s2["Y"] + 2 * cs2 * t * s2["Kc"]))
        z = np.zeros_like(rows[0])
        z[:, nd + 2], z[:, -1] = 1, -1
        rows.append(z)
    rows += [J(s1["Kt"] + (2 + 3 * eta) * X1, s2["Kt"] + (2 + 3 * eta) * X2), J(-s1["Ft"], -s2["Ft"]),
             J(-s1["Fn"], s2["Fn"])]
    P = np.stack(rows, 1)
    return P[:, :, [i for i in range(P.shape[2]) if i not in (nd + 1, nd + 2)]]


def settle(l, M, eta, x, it=14, **kw):
    """follow a guess to a shake that keeps its shape; growth + i beat, and how well it fits"""
    x = np.atleast_1d(np.asarray(x, complex)).copy()
    for _ in range(it):
        h = 1e-5 * (1 + np.abs(x))
        P = matrix(l, *M, eta, np.concatenate([x, x + h]), **kw)
        P0, P1 = P[:len(x)], P[len(x):]
        for ax in (2, 1):
            s = np.linalg.norm(P0, axis=ax, keepdims=True)
            P0, P1 = P0 / s, P1 / s
        U, s, V = np.linalg.svd(P0)
        u, v = np.conj(U[:, :, -1]), np.conj(V[:, -1, :])
        dx = -np.einsum("ni,nij,nj->n", u, P0, v) / np.einsum("ni,nij,nj->n", u, (P1 - P0) / h[:, None, None], v)
        dx = dx * np.minimum(1, .25 / np.maximum(np.abs(dx), 1e-300))
        x = x + dx
        if np.all(np.abs(dx) < 1e-10):
            break
    return x, s[:, -1]


BOARD = (.655, 1.655, 1.01, 1.)


def s6():
    worst = 0
    for l in (1, 2, 3, 7):
        M, c, a, T = .7, 1.1, 1.05, .3 + .8j
        q, k2, LL = math.sqrt(1 - M / a**2 + c / a**4), l * (l + 2), (.3 + .8j)**2
        s = side(l, M, c, a, T, 60)                             # (i) the holder's two laws, any waves and shifts
        k0, kt, F0 = q / a, (2 * M / a**3 - 4 * c / a**5) / (2 * q), -math.sqrt(6 * c) / a**3
        L = np.zeros_like(s["D"])
        L[:, -1] = 1
        one = T * s["Kc"] - s["Kt"] - 2 * s["X"] + 2 * s["Y"] - .5 * s["tt"] * (k0 - kt) - F0 * s["Ft"]
        two = T * (-3 * s["X"] + k2 * s["Y"]) - k2 / a**2 * ((k0 - kt) * s["tc"] - s["Kc"]) + .5 * T * (
            3 * s["D"] - 2 * k2 * L) * (kt - k0)
        r, h = np.array([1.3 + .2j]), 1e-5                  # (ii) the constraint is kept: g' + gN is g times a number
        z = (tie(l, r + h, M, c, LL) - tie(l, r - h, M, c, LL)) / (2 * h) + np.einsum("ni,nij->nj", tie(
            l, r, M, c, LL), Nmat(l, r, M, c, LL))
        z = z / tie(l, r, M, c, LL)
        worst = max(worst, np.abs(one).max(), np.abs(two).max(), np.abs(z / z[0, 0] - 1).max())
    M, c, r, lam = .7, 1.1, 1.05, .3 + .8j                      # (iii) l = 1: only new marks
    f, fp, e = 1 - M / r**2 + c / r**4, 2 * M / r**3 - 4 * c / r**5, math.sqrt(6 * c)
    Tt = lam * r * r / f
    b = -2 * r + (r * r * fp + 2 * r) / f
    y = np.array([-fp * r / f - 2 * lam * Tt, b, -e / r**2, e / (r * f)]).reshape(1, 4, 1)
    s = side(1, M, c, r, lam / math.sqrt(f), Y=y)
    v = np.array([1, -r, -Tt, -1])
    s["D"][:, -1] = -2
    s["XY"] = s.pop("X") - s.pop("Y")
    marks = max(abs((s[k] @ v)[0]) for k in s)
    M1, M2, c, a = BOARD                                        # (iv) a round push gives S1's rate again
    r1 = lambda T, eta: sum((z["Kt"] + (2 + 3 * eta) * z["X"])[0, -3] for z in (
        side(2, M, c, a, T, Y=np.zeros((1, 5, 2), complex)) for M in (M1, M2)))
    w = math.sqrt(rate2(1 - M1 + c, 1 - M2 + c, c, c, .3))
    rnd = abs(r1(1j * w, .3) / r1(1j * w * 1.1, .3))
    ok = worst < 1e-6 and marks < 1e-12 and rnd < 1e-10
    return ok, "laws and constraint to %.0e, change of marks to %.0e, round shake to %.0e" % (worst, marks, rnd)


def s7():
    M = BOARD if MUT != "S7" else (.3, .6, 1e-6, 1.)
    rows, ok = {}, True
    for eta, g in ((0., {1: .028 + .41j, 2: .231 + 1.02j, 3: .228 + 1.57j, 4: .129 + 2.01j}),
                   (1 / 3, {1: .044 + 1.22j, 2: .165 + 1.14j, 3: .239 + 2.65j, 4: .338 + 3.36j, 6: .4535 + 4.8j,
                            8: .4588 + 6.23j, 12: .167 + 8.85j, 24: .001 + 15.68j}),
                   (.5, {2: .189 + 2.27j, 3: .253 + 3.09j, 12: .562 + 10.2j})):
        for l, x in g.items():
            y, r = settle(l, M, eta, x, n=200)
            ok = ok and r[0] < 1e-7 and near(y[0].real, x.real, .012) and near(y[0].imag, x.imag, .03)
            rows[eta, l] = y[0].real
    solid = settle(2, M, .2, .077 + 1.2j, cs2=1 / 3)[0][0]
    flat = settle(40, M, .2, [.005 + 22.4j, .005 + 19.65j], n=400)[0].imag**2 / (40 * 42)
    weak = [settle(1, (.3, .6, c, 1.), 1 / 3, x)[0][0].real for c, x in ((1e-2, .003 + .807j), (1e-4, .8257j))]
    ok = ok and near(solid.real, .077, .01) and .19 < flat[1] < .24 and .28 < flat[0] < .334
    ok = ok and 85 < weak[0] / weak[1] < 105
    say = "board's coin, growth a clock: " + ", ".join("eta %.2f l%d %.3f" % (*k, v) for k, v in rows.items())
    return ok, say + "; solid l2 %.3f; speeds^2 at l = 40: %.3f %.3f (1/3 and 0.2 far on); off centre with c = 0.01, " \
        "0.0001: %.1e %.1e" % (solid.real, *flat, *weak)


def s8():
    out = []
    for q, x in ((.18, 1.989e-5 + 2.15304j), (.1, 1.095e-7 + 2.32534j), (.065, 2.9e-9 + 2.40952j)):
        y, r = settle(2, (2 - q * q, 2 - q * q, 1., 1.), 1 / 3, x, it=4, n=120, tol=1e-12)
        out.append((q, y[0].real, r[0]))
    slope = math.log(out[2][1] / out[1][1]) / math.log(.65)
    p = 9 if MUT != "S8" else 3                                 # by the far clock
    gate = [.05 * (1 / (T * .05 * 3.35e-10))**(1 / p) for T in (3.7e25, 9.3e28)]
    mid = [settle(2, (2 - q * q, 2 - q * q, 1., 1.), 1 / 3, x, n=700)[0][0].real for q, x in (
        (.25, .1433 + 1.749j), (.1, .0986 + 1.8032j), (.06, 1.752j))]
    ok = 8 < slope < 8.7 and near(gate[0], 1.1e-3, 1e-4) and near(gate[1], 4.8e-4, 5e-5)
    ok = ok and mid[0] > .14 and mid[1] > .09 and abs(mid[2]) < 1e-5
    return ok, "l = 2, like gates, Q = 1: growth %s; falls as gate^%.1f; slower than a write for gates under %.1e " \
        "and %.1e; a second shake grows %.3f, %.3f, %.0e at gates .25, .1, .06" % (
            ", ".join("%.1e at %.3g" % z[1::-1] for z in out), slope, *gate, *mid)


# ---- the smooth holder, the counts, the hill ------------------------------------------------------------------------
def dust(C):
    y = brentq(lambda y: math.cos(y) - math.cos(math.asin(C * math.sin(y))) - .5, 1e-6, math.asin(1 / C) - 1e-9)
    return math.asin(C * math.sin(y)), y


def layers(kick, T, N=150, dt=.02):
    th = np.linspace(.3, 1.2, N + 1)
    mid, dm = (th[1:] + th[:-1]) / 2, 2 * (np.cos(th[:-1]) - np.cos(th[1:]))
    r0 = 1 / np.sqrt(np.cos(mid))
    r, v, cross = r0.copy(), kick * np.sin(9 * mid + 1.), None

    def pull(r):
        o = np.argsort(r, kind="stable")
        m = np.empty(N)
        m[o] = 2 * math.cos(.3) - np.cumsum(dm[o]) + dm[o] / 2
        return -m / r**3 + 2 / r**5
    g = pull(r)
    for i in range(int(T / dt)):
        v += dt / 2 * g
        r = r + dt * v
        g = pull(r)
        v += dt / 2 * g
        if cross is None and np.any(np.diff(r) <= 0):
            cross = i * dt
    return cross, math.sqrt(np.mean((np.sort(r) - r0)**2)) / kick


def s9():
    own = {C: 2 * sum(dust(C)) for C in (1.5, 2., 3.)}
    if MUT == "S9":
        own = {C: 2 * sum(math.sin(t) for t in dust(C)) for C in own}
    x, y = dust(2.)
    m1, m2, n = 2 * math.cos(x), 2 * math.cos(y), 4000
    g = lambda m: math.sqrt(1 - m * m / 4)
    for _ in range(n):
        h1, h2 = m1 + .5 / n, m2 - .5 / n * g(m2) / g(m1)
        m1, m2 = m1 + 1 / n, m2 - g(h2) / g(h1) / n
    kept = 2 * (math.acos(m1 / 2) + math.acos(m2 / 2))
    c1, c2 = layers(.02, 60), layers(.01, 120)
    ok = near(kept, own[2.], 1e-5) and near(own[2.], 3.304, .002) and near(own[1.5], 4., .01) and near(
        2 * (math.acos(.25) + math.acos(.75)), 4.08, .01) and near(c1[0] / c2[0], .5, .05)
    return ok, "own energy at a = 1, colours within 1.5, 2, 3: %.2f, %.2f, %.2f; ours %.2f, theirs %.2f; its rest " \
        "weight is kept (%.4f); layers meet after %.0f and %.0f clocks for kicks of .02 and .01" % (
            *own.values(), 2 * math.cos(x), 2 * math.cos(y), kept, c1[0], c2[0])


def s10():
    E0, LP2, al = 4.14e27, 2.612e-70, 7.2973525693e-3
    ee = math.sqrt(4 * math.pi * al)
    out, ok = [], True
    for name, ell, want in (("small", .667e-9, 1.4e17), ("large", 10.607e-6, 3.6e18)):
        rh = (8 * E0 * LP2 * ell / (3 * math.pi))**(1 / 3)
        sig, F = 3 / (4 * math.pi * LP2 * ell**2), 2 * E0 / rh**2
        stiff = math.sqrt(16 * al * E0) if MUT != "S10" else math.sqrt(al * E0)
        plane = 4 * math.pi * rh**2 * sig / F
        b = math.sqrt((1 + 1 / plane)**2 - 1)
        own = b * 4 * math.pi * rh**2 * math.sqrt(sig) / (2 * math.pi / ee)
        M = (sig / 2)**.25
        rho, e5 = F / (2 * math.pi**2 * rh**3), 2 * ee**2 / M
        flux = 2 * math.pi**2 * rh**3 * math.sqrt(2 * rho / e5)
        tev = math.sqrt(130 * e5 * flux / (2 * math.pi**2 * rh**3) / math.pi) * 1.9733e-19
        q = (15800 / stiff)**2
        slower = (4 * math.sqrt(2) - 1) * q / 2 / (4 * math.sqrt(2) - 4)
        ok = ok and .5 < stiff / 3.4e13 < 1 and .8 < own / want < 1.2 and q < 1e-17 and rho / (sig * M / 4) > 1e3
        out.append("%s: Q = 1 is %.1e charges (stiff), %.1e (676), %.1e strings of the bulk, %.0e steps of electric "
                   "flux that ask for no charged matter under %.0f TeV; 15,800 give %.0e of it and slow the runaway "
                   "by %.0e"
                   % (name, stiff, own, F * (LP2 * ell)**(2 / 3), flux, tev, q, slower))
    return ok, "; ".join(out)


def through(M1, M2, c, a, w1):
    f = lambda r, M: 1 - M / r**2 + c / r**4
    q1, q2 = math.sqrt(f(a, M1)), math.sqrt(f(a, M2))

    def leg(M, w):
        R = max(40 * a, 60 / w)
        rhs = lambda r, z: [z[1] / f(r, M), (2 * f(r, M) / r**2 - w * w) / f(r, M) * z[0]]
        g = lambda r: np.exp(1j * w * r) * (1 + 1j / (w * r))
        z0 = np.array([g(R), (g(R + 1e-4) - g(R - 1e-4)) / 2e-4 * f(R, M)])
        z = solve_ivp(rhs, (R, a), z0, rtol=1e-7, atol=1e-10, method="DOP853").y[:, -1]
        return z / math.sqrt(abs((np.conj(z0[0]) * z0[1]).imag))
    (p1, d1), (p2, d2) = leg(M1, w1), leg(M2, w1 * q2 / q1)
    A = np.linalg.solve([[np.conj(p1), p1], [np.conj(d1) / q1, d1 / q1]], [p2, -d2 / q2])
    return q1 / q2 / abs(A[0])**2


def back(C, a, Q):
    q1, q2 = C / math.sqrt(C * C - 1) / a, 1 / math.sqrt(C * C - 1) / a
    T = []
    for s in (np.arange(8) + .5) / 8:
        k1 = math.sqrt(q1 * q1 - s / a**2)
        k2 = q1 + q2 - k1
        T.append(through((1 + Q - k1**2) * a * a, (1 + Q - k2**2) * a * a, Q * a**4, a, 1. if MUT != "S11" else 3.))
    return T[0], 1 - 1 / np.mean(1 / np.array(T))


def s11():
    flat = through(0, 0, 0, 1., 1. if MUT != "S11" else 3.)
    r = {z: back(*z) for z in ((1.5, 1., 1.), (2., 1., 1.), (2., 1.1547, 1.))}
    old = through(0, 1., 0, 2**.5, 1.035)                       # 758's coin: the record has 0.85 at first
    ok = near(flat, .5, .01) and near(r[2., 1., 1.][1], .56, .04) and near(r[2., 1.1547, 1.][1], .18, .04)
    ok = ok and near(old, .84, .03)
    return ok, "of light of one unit, thrown back in all: " + ", ".join(
        "%.0f in 100 (C %.1f, a %.2f)" % (100 * v[1], k[0], k[1]) for k, v in r.items())


CHECKS = {"S%d" % i: f for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11), 1)}


def main(argv):
    global MUT
    t0, bad = time.time(), 0
    for name, fun in CHECKS.items():
        t = time.time()
        ok, say = fun()
        bad += not ok
        print("%s %s %s [%.1f s]" % ("ok  " if ok else "FAIL", name, say, time.time() - t), flush=True)
    if "--selftest" in argv:
        caught = 0
        for name, fun in CHECKS.items():
            MUT = name
            try:
                ok = fun()[0]
            except Exception as err:                            # a mutant that crashes counts as not caught
                print("mutant", name, "crashed:", err)
                ok = True
            caught += not ok
            print("mutant %s %s" % (name, "NOT caught" if ok else "caught"), flush=True)
        MUT = None
        print("%d checks, %d failed; %d of %d mutants caught; %.0f s" % (
            len(CHECKS), bad, caught, len(CHECKS), time.time() - t0))
        bad += caught != len(CHECKS)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
