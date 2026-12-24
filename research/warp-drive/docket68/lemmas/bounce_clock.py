#!/usr/bin/env python3
"""bounce_clock.py -- item 725, OPEN-702 section 5 line 9: the bounce's clock and its extension.

What is computed here (exact = sympy identity; numeric = quadrature, tolerance stated), on the record's own reduced
system (BOUNCE-PROOF.md L2): H = N C, C = -(2/3) p_xi p_Y - 6 + 2 Lambda Y, the five-dimensional Kantowski-Sachs
interior with a 3-sphere, Y = r^2, xi = -r^2 f, T conjugate to Lambda.

  S1 exact   the classical solution, the constraint's degree in each momentum (one in p_xi, p_Y, Lambda), the two
             constants xi0, T0 and their brackets.
  S2 exact   each clock along a solution: T = T0 - 3Y^2/(2k), T_c = c - 9Y/k, T_G = c + 2k(xi - xi0), xi even in k,
             proper time left and the record's T_left at Lambda = 0.
  S3 exact   the trace K of the extrinsic curvature: K = -(2 xi p_xi + Y p_Y)/(3 Y sqrt(xi)); Raychaudhuri,
             dK/dtau = -K_ij K^ij + 2 Lambda/3 < 0 for Lambda <= 0; K -> +inf at the horizon, -inf at Y = 0.
  S4 exact   density clocks d tau = rho(Y) N dt: the deficiency functions and their norms.  Slow (int_0 rho finite):
             one sign of k for +i, the other for -i.  Fast (int_0 rho infinite): none.
  S5 numeric the two metric clocks.  Y: every mode a pure phase (unitary, no boundary condition).  xi: the norm falls
             for a black-hole packet and for a white-hole packet alike, at the rate |d_xi psi(xi, 0)|^2.
  S6 numeric the curvature clock T_c (rho = 6, slow): the black hole's branch alone loses its norm, with the
             reflection it is kept.  The fast clock rho = 1/Y: the branch alone keeps its norm and <Y> -> 0.
  S7 numeric the extension family alpha(-k) = e^{i chi(k)} alpha(k): time reversal maps it to itself; the sphere's
             distribution does not depend on chi; <xi> carries -theta'(k); xi0_out = chi' - xi0_in.
  S8 numeric K along QB's own solution (L6's closed forms, sharp k = 3, Lambda_c = 0) turns twice between the
             horizons; along the classical branch it never turns.

READ, not computed: the record's L1-L14 (BOUNCE-PROOF.md), the family of L5 (Gielen and Ried's eq. 63, READ there).
Assumed: nothing beyond the record's (H1)-(H2) and the Laplace-Beltrami ordering of L3 carried to each lapse.
Each check has a mutant that must fail.  Standard library plus sympy, numpy, mpmath.  Under a minute.

python3 bounce_clock.py [--selftest | --mutants]
"""
import sys
import numpy as np
import sympy as sp
import mpmath as mp


# ---------------------------------------------------------------- S1
def s1(mut=False):
    t, k, L, Y0, xi0, T0 = sp.symbols('t k Lambda Y0 xi0 T0', real=True)
    Y = Y0 - sp.Rational(2, 3) * k * t
    u = 9 * Y - sp.Rational(3, 2) * L * Y**2
    xi = xi0 - u / k**2 if not mut else xi0 - u / k
    pY = (3 / k) * (L * Y - 3)
    T = T0 - 3 * Y**2 / (2 * k)
    ok = sp.simplify(-sp.Rational(2, 3) * k * pY - 6 + 2 * L * Y) == 0                 # the constraint
    ok &= sp.simplify(sp.diff(xi, t) + sp.Rational(2, 3) * pY) == 0                   # xi' = dH/dp_xi
    ok &= sp.simplify(sp.diff(pY, t) + 2 * L) == 0                                    # p_Y' = -dH/dY
    ok &= sp.simplify(sp.diff(T, t) - 2 * Y) == 0                                     # T' = dH/dLambda
    # degrees
    pxi, pYs, Ys, xis, Ts = sp.symbols('p_xi p_Y Y xi T', real=True)
    C = -sp.Rational(2, 3) * pxi * pYs - 6 + 2 * L * Ys
    ok &= all(sp.Poly(C, v).degree() == 1 for v in (pxi, pYs, L))
    # the constants and their brackets; pairs (xi, p_xi), (Y, p_Y), (T, Lambda)
    pairs = [(xis, pxi), (Ys, pYs), (Ts, L)]

    def pb(f, g):
        return sum(sp.diff(f, q) * sp.diff(g, p) - sp.diff(f, p) * sp.diff(g, q) for q, p in pairs)
    us = 9 * Ys - sp.Rational(3, 2) * L * Ys**2
    X0 = xis + us / pxi**2
    TT0 = Ts + 3 * Ys**2 / (2 * pxi)
    ok &= sp.simplify(pb(X0, pxi) - 1) == 0 and sp.simplify(pb(TT0, L) - 1) == 0
    ok &= sp.simplify(pb(X0, TT0)) == 0 and sp.simplify(pb(X0, L)) == 0 and sp.simplify(pb(TT0, pxi)) == 0
    onC = {pYs: (3 / pxi) * (L * Ys - 3)}
    ok &= sp.simplify(pb(X0, C).subs(onC)) == 0 and sp.simplify(pb(TT0, C).subs(onC)) == 0
    return bool(ok)


# ---------------------------------------------------------------- S2
def s2(mut=False):
    Y, k, L, xi0 = sp.symbols('Y k Lambda xi0', real=True)
    u = 9 * Y - sp.Rational(3, 2) * L * Y**2
    xi = xi0 - u / k**2
    Ndt = -sp.Rational(3, 2) / k                       # N dt = -(3/2k) dY
    ok = sp.simplify(sp.integrate(2 * Y * Ndt, Y) + 3 * Y**2 / (2 * k)) == 0          # T - T0
    ok &= sp.simplify(sp.integrate(6 * Ndt, Y) + 9 * Y / k) == 0                      # T_c
    TG = sp.integrate((12 - 4 * L * Y) * Ndt, Y)
    ok &= sp.simplify(TG - 2 * k * (xi - xi0)) == 0                                   # T_G = 2k (xi - xi0)
    ok &= sp.simplify(xi - xi.subs(k, -k)) == 0                                       # xi(Y) even in k
    odd = TG if not mut else xi
    ok &= sp.simplify(odd + odd.subs(k, -k)) == 0                                     # T_G odd in k; xi is not
    ok &= sp.simplify(sp.diff(xi, Y) + (9 - 3 * L * Y) / k**2) == 0                   # monotone iff 9 - 3 L Y != 0
    # proper time at Lambda = 0, k = 3: d tau = r dr / sqrt(rh^2 - r^2)
    r, rh, tau = sp.symbols('r r_h tau', positive=True)
    left = sp.integrate(r / sp.sqrt(rh**2 - r**2), (r, 0, r), conds='none')
    ok &= sp.simplify(left - (rh - sp.sqrt(rh**2 - r**2))) == 0
    r2 = 2 * rh * tau - tau**2
    ok &= sp.simplify((rh - sp.sqrt(rh**2 - r2)).subs({rh: 5, tau: 2}) - 2) == 0
    ok &= sp.simplify(3 * (r2**2) / (2 * 3) - r2**2 / 2) == 0                         # T_left = (2 rh tau - tau^2)^2/2
    return bool(ok)


# ---------------------------------------------------------------- S3
def s3(mut=False):
    t, k, L, Y0, xi0 = sp.symbols('t k Lambda Y0 xi0', real=True)
    Y = Y0 - sp.Rational(2, 3) * k * t
    u = 9 * Y - sp.Rational(3, 2) * L * Y**2
    xi = xi0 - u / k**2
    pY = (3 / k) * (L * Y - 3)
    d = lambda f: sp.sqrt(xi) * sp.diff(f, t)          # d/d tau at N = 1
    K = d(sp.log(Y * sp.sqrt(xi)))
    ok = sp.simplify(K + (2 * xi * k + Y * pY) / (3 * Y * sp.sqrt(xi))) == 0
    Kz = d(sp.log(xi / Y)) / 2
    Kth = d(sp.log(Y)) / 2
    coef = sp.Rational(2, 3) if not mut else -sp.Rational(2, 3)
    ok &= sp.simplify(d(K) + Kz**2 + 3 * Kth**2 - coef * L) == 0                      # Raychaudhuri, R_ab = (2L/3) g_ab
    # the limits at Lambda = 0, k = 3, xi0 = mu: K = (2mu - 3Y) * (-2/Y ... ) evaluated
    mu, y = sp.symbols('mu y', positive=True)
    K0 = sp.simplify(K.subs({L: 0, k: 3, xi0: mu}).subs(Y0 - 2 * t, y))
    ok &= sp.simplify(K0 - (3 * y - 2 * mu) / (y * sp.sqrt(mu - y))) == 0
    K5 = K0.subs(mu, 5)
    ok &= K5.subs(y, sp.Rational(1, 10**12)) < -10**6 and K5.subs(y, 5 - sp.Rational(1, 10**12)) > 10**5
    return bool(ok)


# ---------------------------------------------------------------- S4
def s4(mut=False):
    Y, k, L0 = sp.symbols('Y k Lambda0', real=True, nonzero=True)
    R = sp.Function('R')(Y)
    rho = sp.diff(R, Y)
    ok = True
    for sgn in (1, -1):
        g = sp.exp(-sp.I * sp.Rational(3, 2) / k * (6 * Y - L0 * Y**2) + sgn * sp.Rational(3, 2) / k * R)
        # h* phi = sgn i phi with phi = e^{i k xi} g, h = (1/rho)((2/3) d_xi d_Y - 6 + 2 L0 Y)
        lhs = (sp.Rational(2, 3) * sp.I * k * sp.diff(g, Y) + (-6 + 2 * L0 * Y) * g) / rho
        ok &= sp.simplify(lhs / g - sgn * sp.I) == 0
    # |g|^2 = exp(sgn 3 R/k); the norm is int exp(c R) dR over the range of R, c = sgn 3/k
    c, Rv = sp.symbols('c R_v', real=True)
    slow = sp.integrate(sp.exp(-sp.Rational(3, 7) * Rv), (Rv, 0, sp.oo))              # c < 0 on (0, inf): finite
    ok &= slow == sp.Rational(7, 3)
    ok &= sp.integrate(sp.exp(sp.Rational(3, 7) * Rv), (Rv, 0, sp.oo)) == sp.oo       # c > 0: not normalisable
    lo = 0 if mut else -sp.oo                           # the fast clock's R = ln Y runs over the whole line
    for cc in (sp.Rational(3, 7), -sp.Rational(3, 7)):
        ok &= sp.integrate(sp.exp(cc * Rv), (Rv, lo, sp.oo)) == sp.oo
    # the ranges: R(0+) for rho = 2Y, 6, 6 - 2 L Y (slow) and 1/Y (fast)
    y = sp.symbols('y', positive=True)
    ok &= all(sp.integrate(f, (y, 0, 1)).is_finite for f in (2 * y, sp.Integer(6), 6 + 2 * y))
    ok &= sp.integrate(1 / y, (y, 0, 1)) == sp.oo
    return bool(ok)


# ---------------------------------------------------------------- S5
def s5(mut=False):
    # the Y clock: psi(k; Y) = a(k) exp(i (3/k)(L Y^2/2 - 3Y)), a real multiplication operator's flow
    kk = np.linspace(-6, 6, 2401)
    kk = kk[np.abs(kk) > 0.5]
    a = np.exp(-(np.abs(kk) - 3) ** 2 / 0.5) * np.exp(1j * 0.7 * kk)
    n0 = np.sum(np.abs(a) ** 2)
    ok = True
    for Yv in (5.0, 1.0, 0.0):
        psi = a * np.exp(1j * (3 / kk) * (-0.4 * Yv ** 2 / 2 - 3 * Yv))
        ok &= abs(np.sum(np.abs(psi) ** 2) / n0 - 1) < 1e-13
    # the xi clock: psi(xi, u) = int dk a(k) exp(i k (xi - xi0) - i u/k) on u > 0, norm int |psi|^2 du
    u = np.linspace(0.0, 400.0, 20001)
    du = u[1] - u[0]
    res = []
    for k0 in (3.0, -3.0):
        k = np.linspace(k0 - 1.2, k0 + 1.2, 481)
        dk = k[1] - k[0]
        amp = np.exp(-(k - k0) ** 2 / (2 * 0.2 ** 2))

        def psi(x, uu):
            return (amp * np.exp(1j * k * x - 1j * np.outer(uu, 1 / k))).sum(axis=1) * dk

        def norm(x):
            p = np.abs(psi(x, u)) ** 2
            return (p.sum() - 0.5 * (p[0] + p[-1])) * du
        n = [norm(x) for x in (-14.0, 0.0, 14.0)]
        res.append([v / n[0] for v in n])
        h = 1e-3
        rate = (norm(h) - norm(-h)) / (2 * h)
        dpsi0 = (psi(h, np.array([0.0])) - psi(-h, np.array([0.0]))) / (2 * h)
        flux = -abs(dpsi0[0]) ** 2 if not mut else abs(dpsi0[0]) ** 2
        ok &= abs(rate / flux - 1) < 2e-3
    for rr in res:                                      # both orientations run into u = 0 and are lost
        ok &= abs(rr[0] - 1) < 1e-12 and 0.4 < rr[1] < 0.6 and rr[2] < 1e-3
    return bool(ok), res


# ---------------------------------------------------------------- S6
def s6(mut=False):
    sg, k = 1.0, 3.0
    a2 = lambda s: np.exp(-sg ** 2 * s ** 2)
    out = {}
    # slow, rho = 6: R = 6Y, y = 3R/(2k) = 9Y/k; measure rho dY
    Yg = np.linspace(0, 12, 240001)
    dY = Yg[1] - Yg[0]
    tot = np.sqrt(np.pi) / sg * (2 * k / 3)
    bh, wh = [], []
    for tau in (-3.0, 0.0, 3.0):
        bh.append(np.sum(a2(tau + 9 * Yg / k)) * 6 * dY / tot)
        wh.append(np.sum(a2(tau - 9 * Yg / k)) * 6 * dY / tot)
    out['slow'] = (bh, wh)
    ok = abs(bh[0] - 1) < 1e-4 and abs(bh[1] - 0.5) < 1e-4 and bh[2] < 1e-4
    keep = [b + w for b, w in zip(bh, wh)] if not mut else bh
    ok &= all(abs(v - 1) < 2e-4 for v in keep)
    # fast, rho = 1/Y: R = ln Y over the whole line, y = 3 ln Y/(2k)
    Rg = np.linspace(-40, 40, 400001)
    dR = Rg[1] - Rg[0]
    nf, yb = [], []
    for tau in (-3.0, 0.0, 3.0):
        w = a2(tau + 3 * Rg / (2 * k))
        nf.append(np.sum(w) * dR)
        yb.append(np.sum(w * np.exp(Rg)) / np.sum(w))
    out['fast'] = (nf, yb)
    ok &= abs(nf[0] / nf[1] - 1) < 1e-12 and abs(nf[2] / nf[1] - 1) < 1e-12           # the branch alone is unitary
    ok &= abs(yb[2] / yb[1] / np.exp(-2 * k * 3.0 / 3) - 1) < 1e-9                    # <Y> = c exp(-(2k/3) tau) -> 0
    return bool(ok), out


# ---------------------------------------------------------------- S7
def _state(T, chi, dchi, xin=None, kc=3.0, sk=0.15, sg=1.0, nk=721, nY=3001, Ymax=7.0, delay=0.0):
    """psi-hat(k, Y, T) on both sectors.  theta(k) = -chi/2 (time-symmetric) or -xin k (given xi0_in) on k > 0;
    the boundary condition gives theta(-k) = theta(k) + chi(k).  Returns k, Y, psi-hat (sector +), (sector -)."""
    k = np.linspace(kc - 6 * sk, kc + 6 * sk, nk)
    Y = np.linspace(0.0, Ymax, nY)
    G = np.exp(-(k - kc) ** 2 / (2 * sk ** 2))
    th = -chi(k) / 2 if xin is None else -xin * k
    a = lambda s: np.exp(-sg ** 2 * s ** 2 / 2)
    Yc = Y[:, None]
    plus = G * np.exp(1j * th) * a(T + 3 * Yc ** 2 / (2 * k)) * np.exp(-9j * Yc / k)
    minus = G * np.exp(1j * (th + chi(k))) * a(T + delay - 3 * Yc ** 2 / (2 * k)) * np.exp(9j * Yc / k)
    return k, Y, plus, minus


def _xi_mean(k, Y, plus, minus):
    """<xi> = Re int conj(psi-hat) i d_k psi-hat 6Y dY dk / norm, the k derivative numerical; sector - has k -> -k."""
    w = 6 * Y[:, None]
    num = np.sum(np.conj(plus) * 1j * np.gradient(plus, k, axis=1) * w).real
    num += np.sum(np.conj(minus) * 1j * np.gradient(minus, -k, axis=1) * w).real
    np_, nm = np.sum(np.abs(plus) ** 2 * w), np.sum(np.abs(minus) ** 2 * w)
    cw = w * 9 * Y[:, None] / k ** 2
    cl = -(np.sum(np.abs(plus) ** 2 * cw) + np.sum(np.abs(minus) ** 2 * cw))
    return num / (np_ + nm), cl / (np_ + nm), np_ / (np_ + nm), np_, nm


def s7(mut=False):
    kc, sk = 3.0, 0.15
    c3 = 4.0
    chi = lambda k: 10.0 * k + c3 * (k - kc) ** 3
    dchi = lambda k: 10.0 + 3 * c3 * (k - kc) ** 2
    ok = True
    out = {}
    # (a) time reversal maps the family to itself: alpha'(k) = conj alpha(-k)
    rng = np.random.default_rng(7)
    kp = np.linspace(0.5, 6, 200)
    ap = rng.normal(size=200) + 1j * rng.normal(size=200)
    am = np.exp(1j * chi(kp)) * ap                       # alpha(-k)
    tp, tm = np.conj(am), np.conj(ap)                    # the reversed state on k > 0 and on -k
    ok &= np.max(np.abs(tm - np.exp(1j * chi(kp)) * tp)) < 1e-12
    # a rule that mixes |k|, alpha(-k) = e^{i chi(k)} alpha(1.3 k), is not mapped to itself
    al = lambda q: np.exp(-(q - 3) ** 2 + 2j * q ** 2)
    rev_m = np.conj(al(kp))                              # reversed state at -k
    rev_p = lambda q: np.exp(-1j * chi(q)) * np.conj(al(1.3 * q))   # reversed state at +q
    out['mixing rule residual'] = float(np.max(np.abs(rev_m - np.exp(1j * chi(kp)) * rev_p(1.3 * kp))))
    ok &= out['mixing rule residual'] > 0.1
    # (b) the sphere's distribution does not depend on chi: position-space brute force at one Y, T = 0
    xg = np.linspace(-60, 60, 6001)

    def marg(ch, delay=0.0):
        k, Y, plus, minus = _state(0.0, ch, None, kc=kc, sk=sk, nY=2, Ymax=2.0, delay=delay)
        row = 1                                          # Y = 2
        ph = np.exp(1j * np.outer(xg, k))
        psi = (plus[row] * ph).sum(axis=1) + (minus[row] * np.conj(ph)).sum(axis=1)
        return np.sum(np.abs(psi) ** 2)
    m1, m2 = marg(chi), marg(lambda k: 3.0 * k - 2.0 / k)
    m3 = marg(chi, delay=0.8 if mut else 0.0)
    out['marginal ratio'] = m2 / m1
    ok &= abs(m2 / m1 - 1) < 1e-9 and abs(m3 / m1 - 1) < 1e-9
    # (c) <xi>(T) = <-theta'> + classical term; time-symmetric state: the offset is <chi'>/2 at every T
    G2 = lambda k: np.exp(-(k - kc) ** 2 / sk ** 2)
    kq = np.linspace(kc - 6 * sk, kc + 6 * sk, 241)
    offs = []
    for T in (-3.0, 0.0, 3.0):
        k, Y, plus, minus = _state(T, chi, dchi)
        xm, cl, share, np_, nm = _xi_mean(k, Y, plus, minus)
        wk = (np.abs(plus) ** 2 + np.abs(minus) ** 2) * 6 * Y[:, None]
        want = np.sum(wk * dchi(k) / 2) / np.sum(wk)
        offs.append((xm - cl, want, share))
        ok &= abs((xm - cl) - want) < 2e-3
    out['offset, want, black share'] = offs
    ok &= abs(offs[1][1] - (5.0 + 1.5 * c3 * sk ** 2 / 2)) < 5e-3     # = <chi'>/2 over G^2
    # (d) a state off the pivot: xi0 in = 3, out = <chi'> - 3
    xin = 3.0
    lo = _xi_mean(*_state(-3.5, chi, dchi, xin=xin))
    hi = _xi_mean(*_state(3.5, chi, dchi, xin=xin))
    xout = (np.sum(G2(kq) * dchi(kq)) / np.sum(G2(kq))) - xin
    if mut:
        xout = xin
    out['xi0 in, out, want'] = (lo[0] - lo[1], hi[0] - hi[1], xout)
    ok &= abs(lo[0] - lo[1] - xin) < 2e-3 and abs(hi[0] - hi[1] - xout) < 2e-3
    return bool(ok), out


# ---------------------------------------------------------------- S8
def s8(mut=False):
    mp.mp.dps = 25
    sg, mu = mp.mpf(1), mp.mpf(50)
    c = mp.sqrt(2) * mp.gamma(mp.mpf(3) / 4) / (mp.sqrt(mp.pi) * mp.sqrt(sg))

    def Yq(T):
        return c * mp.hyp1f1(-mp.mpf(1) / 4, mp.mpf(1) / 2, -sg ** 2 * T ** 2)

    def dYq(T):
        return c * sg ** 2 * T * mp.hyp1f1(mp.mpf(3) / 4, mp.mpf(3) / 2, -sg ** 2 * T ** 2)

    def Ycl(T):
        return mp.sqrt(2 * abs(T))

    def dYcl(T):
        return -1 / mp.sqrt(2 * abs(T))
    Yf, dYf = (Ycl, dYcl) if mut else (Yq, dYq)

    def K(T):                                            # K = Y'(2 xi - Y)/sqrt(xi), xi = mu - Y
        y = Yf(T)
        return dYf(T) * (2 * mu - 3 * y) / mp.sqrt(mu - y)
    Th = mp.findroot(lambda T: Yq(T) - mu, mu ** 2 / 2)
    Tg = mu ** 2 / 2 if mut else Th
    ok = abs(Yq(0) - c) < mp.mpf(10) ** -20 and Yq(0) > 0.9
    neg = sorted(-Tg * (1 - mp.mpf(10) ** (-e / mp.mpf(40))) for e in range(1, 400))
    grid = neg + [-g for g in reversed(neg)] if not mut else neg
    vals = [K(T) for T in grid]
    dif = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    turns = sum(1 for i in range(len(dif) - 1) if dif[i] * dif[i + 1] < 0)
    zeros = sum(1 for i in range(len(vals) - 1) if vals[i] * vals[i + 1] < 0)
    ok &= turns == 2 and zeros == 3 and vals[0] > 0 and vals[-1] < 0
    return bool(ok), dict(T_h=float(Th), Y_min=float(c), turns=turns, zeros=zeros)


CHECKS = [('S1 the solution, the degrees, the constants', s1), ('S2 each clock along a solution', s2),
          ('S3 the trace K and Raychaudhuri', s3), ('S4 density clocks: the deficiency functions', s4),
          ('S5 the metric clocks Y and xi', s5), ('S6 the curvature clock and a fast clock', s6),
          ('S7 the family of extensions', s7), ('S8 K through the bounce', s8)]


def run(mut):
    allok = True
    for name, f in CHECKS:
        r = f(mut)
        ok, extra = (r if isinstance(r, tuple) else (r, None))
        if mut:
            good = not ok
            print("  mutant of %-46s %s" % (name, "fails, as it must" if good else "PASSES -- BAD"))
        else:
            good = ok
            print("  %-56s %s" % (name, "ok" if ok else "FAILED"))
            if extra is not None and '--selftest' not in sys.argv:
                print("      ", extra)
        allok &= good
    return allok


def selftest():
    return run(False)


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        good = run(True)
    elif '--selftest' in sys.argv:
        good = run(False) and run(True)
    else:
        good = run(False)
    print("ALL OK" if good else "SOMETHING FAILED")
    sys.exit(0 if good else 1)
