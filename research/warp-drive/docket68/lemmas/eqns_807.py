#!/usr/bin/env python3
"""eqns_807.py -- items 807 to 813, EQNS: the field equations each universe its own light, closed and tried.
Own code.  Beside EQNS-807.md.  Not a proof of any ruling (441).

  exact (sympy, rational points): E1 to E5, E7, E10 to E14, E17      computed (floats): E6, E8, E9, E11b, E15, E16
  assumed: Einstein's law, thin planes, classical fields; (a) a clock theta on plane n; (b) a second full metric there.
  recalled: how the short waves on a plane feel the bulk (checked here by its 2:1 rule); 10 % on our sky's gravity.
  READ from the record: l = 0.667 nm, 10.607 um; r_h = 8.5e-18, 2.1e-16 m.
Letters: K = 8 pi G/c^4; k = their light over gravity; g = V_P/V_n, the wave's differential over ours; H growth per metre
(x0 = c t); al, la = alpha, lambda of the clock; Th = 2 + 3 la; Q = (wave number/ruler)^2; R = K rho of their dust.
Usage: --selftest (one line a check), --mutants (one a check; every one must fail).
"""
import math
import random
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import kv

ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
CC, GG, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
LP2 = HB * GG / CC ** 3


def two(x):
    return "%.2g, %.2g" % tuple(x)


def rnd(rng):
    return sp.Rational(rng.randint(3, 40), rng.randint(5, 23))


# ------------------ E1 the wave's differential (811)
def e1(m=0):
    """V_n = whole of the massless wave squared over its height squared at the plane: any warped shape.  The product of
       the four steps gives it only for the endless shape of 638: a second plane leaves the steps and changes V"""
    l, a, L = sp.symbols("l a L", positive=True)
    z = sp.symbols("z1:5", positive=True)
    s = (1 + z[0] / l + (z[1] + z[2] + z[3]) / a) ** -6                       # room Om^-4 times wave Om^-2
    for i in (3, 2, 1, 0):
        s = 2 * sp.integrate(s, (z[i], 0, sp.oo))
    V = sp.simplify(s)
    ok = sp.simplify(V - 2 * l * a ** 3 / 15) == 0
    steps = (-4 / l) * (-4 / a) ** 3
    ok &= sp.simplify(1 / V - sp.Rational(15 if not m else 16, 512) * steps) == 0
    y = sp.Symbol("y", positive=True)
    V5 = sp.simplify(2 * sp.integrate(sp.exp(-2 * y / l), (y, 0, sp.oo)))
    V5L = sp.simplify(2 * sp.integrate(sp.exp(-2 * y / l), (y, 0, L)))        # the far sheet at L, same step at ours
    ok &= V5 == l and sp.simplify(V5L - l * (1 - sp.exp(-2 * L / l))) == 0
    r = float((V5 / V5L).subs({L: l / 2}))
    return ok, "V = 2 l a^3/15 and 1/V = (15/512) x four steps, exact in 638's shape; with a far sheet l/2 down the " \
        "same step stands beside a %.2f times higher share: the sum is the law, the steps are not" % r


# ------------------ E2 which rule gives which light
def e2(m=0):
    """own Planck length by own metres, seconds, kilograms: l_n^2 = g k l_P^2;  t_n (shared seconds) = l_n/(k c)"""
    g, k, lP, tP = sp.symbols("g k lP tP", positive=True)
    ln2 = g * k * lP ** 2
    ln = sp.sqrt(ln2)
    tn = ln / k * tP / lP
    ok = sp.simplify(ln * tn - (g if not m else k) * lP * tP) == 0            # the board's product, iff g = 1
    # 811 alone (l_n^2 = g l_P^2) wants k = 1;  808's sum (k = l_n^2/l_P^2) wants g = 1
    ok &= sp.solve(sp.Eq(ln2, g * lP ** 2), k) == [1] and sp.solve(sp.Eq(ln2, k * lP ** 2), g) == [1]
    ks = sp.solve(sp.Eq(tn ** 2, tP ** 2), k)                                 # one Planck beat for all: k = g
    ok &= ks == [g] and sp.simplify(ln.subs(k, g) - g * lP) == 0
    d = 0.5 * math.log(math.sqrt(2))                                          # g = exp(-2 depth/l) = 0.707
    return ok, "l_n^2 = g k l_P^2, l_n t_n = g l_P t_P: 811 alone gives k = 1, 808's sum g = 1; one Planck beat " \
        "for all gives k = g (then half gravity: both 0.707, %.2f l deeper)" % d


# ------------------ E3 all of plane n on one cone
def e3(m=0):
    k, w, q, M = sp.symbols("k w q M", positive=True)
    v = sp.symbols("v1:4")
    n2 = sum(x * x for x in v)
    gam = 1 / sp.sqrt(1 - n2)
    u = sp.Matrix([-gam] + [gam * x for x in v])
    eta = sp.diag(-1, 1, 1, 1)
    qh = eta + (1 - k ** 2) * u * u.T
    ok = sp.simplify(qh.det() + k ** 2) == 0                                  # push: sqrt(-q^) = k: a plain push
    g0 = sp.diag(1, 1, -1, -1)                                                # spin one half: legs e0 = k u, e_i
    sx = sp.Matrix([[0, 1], [1, 0]])
    g1 = sp.Matrix(sp.BlockMatrix([[sp.zeros(2), sx], [-sx, sp.zeros(2)]]))
    om = sp.Symbol("om")
    D = (g0 * om / (k if not m else 1) - g1 * q - M * sp.eye(4)).det()
    ok &= sp.simplify(D.subs(om, k * sp.sqrt(q ** 2 + M ** 2))) == 0
    X = sp.symbols("x y z")                                                   # its spin's share of the flow is a curl,
    S = [sp.Function("S%d" % i)(*X) for i in range(3)]                        # and theta hears only the flow's div
    curl = [sp.diff(S[2], X[1]) - sp.diff(S[1], X[2]), sp.diff(S[0], X[2]) - sp.diff(S[2], X[0]),
            sp.diff(S[1], X[0]) - sp.diff(S[0], X[1])]
    ok &= sp.simplify(sum(sp.diff(c, x) for c, x in zip(curl, X))) == 0
    c2 = (w + k) / (w + 1 / k)                                                # share w of light's stiffness the bulk's:
    ok &= sp.simplify(c2.subs(w, 0) - k ** 2) == 0 and sp.limit(c2, w, sp.oo) == 1      # w(E^2-B^2)/2+(E^2/k-kB^2)/2
    at = float(sp.sqrt(c2.subs({k: sp.Rational(1, 2), w: sp.Rational(1, 10)})))
    return ok, "push stays plain (k sigma), spin 1/2 runs at k; a spin at rest doesn't stir theta. Light held by the " \
        "bulk's own field runs at sqrt((w+k)/(w+1/k)): %.3f for 0.5 at a share w = 0.1" % at


# ------------------ E4 weak fields on plane n
def e4(m=0):
    """gauge theta = t, flat, by machine from L = (1/2K)[-3 Th z'^2 + 2 Th z' D2psi - la (D2psi)^2 - 4 phi D2z + 2(Dz)^2
       + al (Dphi)^2] - k rho phi + f.Dpsi + k p z.  Every source needs an answer, a beam too (f = p = rho)"""
    t, x = sp.symbols("t x", real=True)
    K, k, la, al, q, om = sp.symbols("K k lambda alpha q omega", positive=True)
    Th = 2 + 3 * la
    ph, ps, z, rho, f, p = fl = [sp.Function(n)(t, x) for n in ("phi", "psi", "z", "rho", "f", "p")]
    zt, p2 = sp.diff(z, t), sp.diff(ps, x, 2)
    L = (-3 * Th * zt ** 2 + 2 * Th * zt * p2 - la * p2 ** 2 - 4 * ph * sp.diff(z, x, 2) + 2 * sp.diff(z, x) ** 2
         + al * sp.diff(ph, x) ** 2) / (2 * K) - k * rho * ph + f * sp.diff(ps, x) + k * p * z
    A = sp.symbols("phi psi z rho f p")
    W = sp.exp(sp.I * (q * x - om * t))
    E = []
    for g in (ph, ps, z):
        o = sp.diff(L, g) - sp.diff(sp.diff(L, sp.diff(g, t)), t) - sp.diff(sp.diff(L, sp.diff(g, x)), x) \
            + sp.diff(sp.diff(L, sp.diff(g, x, 2)), x, 2)
        E.append(sp.expand(sp.simplify(o.subs({y: a * W for y, a in zip(fl, A)}).doit() / W)))
    det = sp.factor(sp.Matrix([[sp.diff(e, v) for v in A[:3]] for e in E]).det())
    ok = det.subs({al: 0, la: 0} if not m else {al: 0}) == 0                    # no law for theta: no answer to a beam
    ok &= sp.simplify(det.subs(al, 0) - 4 * la * q ** 8 / K ** 3) == 0          # one stiffness is enough, at every beat
    st = sp.solve([e.subs({om: 0, A[4]: 0, A[5]: 0}) for e in (E[0], E[2])], [A[0], A[2]], dict=True)[0]
    ok &= sp.simplify(st[A[0]] + K * A[3] / (2 * q ** 2) * k / (1 - al / 2)) == 0
    s = sp.solve([e.subs({al: 0, om: k * q, A[4]: A[3], A[5]: A[3]}) for e in E], A[:3], dict=True)[0]
    Du = sp.factor(sp.simplify(3 * (-sp.I * k * q) * s[A[2]] + q ** 2 * s[A[1]]))
    ok &= sp.simplify(Du * la * q + sp.I * K * A[3] * (1 - k ** 2)) == 0
    return ok, "no law for theta: no answer to a beam. al = 0 and any la: one answer to every source. Still: " \
        "k/(1 - al/2). A beam makes the rest swell, D.u ~ K rho (1 - k^2)/(la q)"


# ------------------ E5 their growing sky over the bulk
def e5(m=0):
    """unlike sides, weight: sum sqrt(X + h_i^2 - mu_i/a^4) = h1 + h2 + (K5/3)(k rho - (9 la/2) X/Kn), X = H^2"""
    t = sp.Symbol("t")
    K, la = sp.symbols("K lambda", positive=True)
    A = sp.Function("a", positive=True)(t)
    H = sp.diff(A, t) / A
    rt = -sp.Rational(9, 2) * la * H ** 2 / K                                  # weight of the rest
    pt = sp.Rational(3, 2) * la * (3 * H ** 2 + 2 * sp.diff(H, t)) / K          # its push
    ok = sp.simplify(sp.diff(rt, t) + 3 * H * (rt + pt)) == 0                  # kept by itself
    rng, worst = random.Random(5), 0
    for _ in range(60):
        h1, h2 = rng.uniform(.3, 3), rng.uniform(.3, 3)
        kk, lam = rng.uniform(.05, 1), rng.uniform(0, 60) if not m else -0.6
        Kn = 2 / (1 / h1 + 1 / h2)
        rho, mu1, mu2 = 10 ** rng.uniform(-6, 5), 10 ** rng.uniform(-6, 1), 10 ** rng.uniform(-6, 1)
        lo = max(0, mu1 - h1 * h1, mu2 - h2 * h2)
        Xs = np.concatenate([[lo], lo + np.logspace(-9, 9, 3000)])
        F = np.sqrt(np.maximum(Xs + h1 * h1 - mu1, 0)) + np.sqrt(np.maximum(Xs + h2 * h2 - mu2, 0)) - h1 - h2 \
            - (kk * rho - 4.5 * lam * Xs / Kn) / 3
        n = int(np.sum(F[:-1] * F[1:] < 0))
        ok &= n <= 1 and bool(np.all(np.diff(F) > 0))
        worst += n if F[0] < 0 else 0
    ok &= worst > 20

    def grow(rho, lam, kk):                                                    # like sides, h = 1, Kn = 1; X + ... exact
        b = 1 + .75 * lam * 1.0                                                # 2 sqrt(X+1) - 2 = kk rho/3 - 1.5 lam X
        f = lambda X: 2 * X / (math.sqrt(X + 1) + 1) - kk * rho / 3 + 1.5 * lam * X
        return brentq(f, 0, kk * rho * b + 1, xtol=1e-300, rtol=1e-14)
    low, high = (3 * grow(r, 2, .5) / .25 / r for r in (1e-7, 1e12))           # own clock: H/k
    ok &= abs(low - 1 / (.5 * 4)) < 1e-4 and abs(high - 1 / (.5 * 3)) < 1e-3
    return ok, "exactly one growth for any weight, any sides, if la >= 0 (la < 0 breaks it). They read G/(k(1+3 " \
        "la/2)): %.3f at k = 1/2, la = 2; when dense %.3f = G/(k 3 la/2): the bulk no longer thins it" % (low, high)


# ------------------ E6 the clock's own wave on a thin plane
def kern(x):
    return 2 * kv(1, x) / (x * kv(2, x))                                       # 1 far, 2/x near


def e6(m=0):
    """q = 1.  F = -(s/3)(Phi+Psi)^2/p2 + (6wPsi - 4Psi + 2Phi)^2/(12 p2) + al(Phi-Z)^2/2 - la(3 om Psi + Z/om)^2/2,
       w = om^2, p2 = 1 - w, s = the bulk's share in spin 2 (spin 0 keeps K_n)"""
    P, S, Z, w, s, al, la = sp.symbols("Phi Psi Z w s alpha lambda")
    p2 = 1 - w
    F = -(s / 3) * (P + S) ** 2 / p2 + (6 * w * S - 4 * S + 2 * P) ** 2 / (12 * p2) + al / 2 * (P - Z) ** 2 \
        - la / 2 * (9 * w * S ** 2 + 6 * S * Z + Z ** 2 / w)
    D = sp.simplify(sp.hessian(F, (P, S, Z)).det() * w * p2)
    want = 2 * (3 * al * s * (3 * la + 2) * w ** 2 - 6 * s * (al * la + al + la) * w + al * la * s - 4 * al * la
                + 6 * la * s) / 3
    ok = sp.simplify(D - want) == 0
    c2 = la * (2 - al) / (al * (2 + 3 * la))
    ok &= sp.simplify(D.subs(s, 1).subs(w, c2)) == 0                            # far: print's speed
    ok &= sp.simplify(D.subs(al, 0) - 4 * la * s * (1 - w)) == 0                # al = 0: no wave of its own at all
    G = sp.hessian(F.subs({al: 0, la: 0, w: 0}), (P, S))                        # 2:1 rule of a still body's near field
    r = G.LUsolve(sp.Matrix([1, 0]))
    ok &= sp.simplify(sp.diff(r[0], s) - 2 * sp.diff(r[1], s)) == 0
    f = sp.lambdify((w, s, al, la), D)
    out = []
    for A, L in ((0.1, 2.0), (0.01, 2.0), (0.01, 0.05)):
        lv = 4 * A / (6 + A)
        x0 = 2 / lv if 2 / lv > 600 else brentq(lambda x: kern(x) - lv, 1, 600)
        for y in (0.5 * x0, 1.5 * x0):
            v = [f(-W, (kern(z) if z < 600 else 2 / z), A if not m else 0.0, L)
                 for W, z in ((W, y * math.sqrt(1 + W)) for W in np.logspace(-6, 4, 2000))]
            out.append(min(v) < 0 < max(v))
    ok &= out == [False, True] * 3
    l5 = [(LP2 * x) ** (1 / 3) for x in ELL]
    lim = [3 * a / (2 * math.pi * b) for a, b in zip(l5, ELL)]                  # 2 pi l (2 al/6) < l5
    return ok, "al > 0: waves shorter than some 2 al l run away (om^2 < 0), any la; down to the bulk's least length " \
        "that leaves al < %s. al = 0: no wave, no runaway, at any length" % two(lim)


# ------------------ E7 lumps in a growing sky, by machine
def e7(m=0):
    """second-order action about a growing sky: their dust on q^, ours on q, dark energy.  Claims:
       phi + psi' + H psi + z = 0;  al Th (phi' + H phi) = 2 la Q psi - R (k^2 Th - 2) s - R0 (Th - 2) s0"""
    t, x, e = sp.symbols("t x e")
    K, k, la, al, q, Vh = sp.symbols("K k lambda alpha q V", positive=True)
    a, r, r0 = (sp.Function(n, positive=True)(t) for n in ("a", "r", "r0"))
    fl = [sp.Function(n)(t, x) for n in ("phi", "psi", "z", "s", "d", "s0", "d0")]
    ph, ps, z, s, d, s0, d0 = fl
    N, h, Nx = 1 + e * ph, a ** 2 * sp.exp(2 * e * z), e * sp.diff(ps, x)
    Ga = sp.diff(h, x) / (2 * h)
    Ex, Ey = (sp.diff(h, t) - 2 * (sp.diff(Nx, x) - Ga * Nx)) / 2, (sp.diff(h, t) - 2 * Ga * Nx) / 2
    sq = a ** 3 * sp.exp(3 * e * z)
    R3 = -(4 * e * sp.diff(z, x, 2) + 2 * e ** 2 * sp.diff(z, x) ** 2) / h
    L = sq / (2 * K) * (((Ex ** 2 + 2 * Ey ** 2) / h ** 2 - (1 + la) * ((Ex + 2 * Ey) / h) ** 2) / N + N * R3
                        + al * sp.diff(N, x) ** 2 / (N * h)) - k * N * sq * Vh

    def dust(kk, rr, dd, ss):
        St, Sx = kk + e * sp.diff(ss, t), e * sp.diff(ss, x)
        return -kk * N * sq * rr * (1 + e * dd) * (1 - (St - Nx / h * Sx) ** 2 / (kk * N) ** 2 + Sx ** 2 / h) / 2
    L2 = sp.expand((sp.diff(L + dust(k, r, d, s) + dust(1, r0, d0, s0), e, 2) / 2).subs(e, 0).doit())
    T = [sp.Function(y.func.__name__ + "_")(t) for y in fl]

    def EL(g):
        o = sp.diff(L2, g) - sp.diff(sp.diff(L2, sp.diff(g, t)), t) - sp.diff(sp.diff(L2, sp.diff(g, x)), x)
        o += sp.diff(sp.diff(L2, sp.diff(g, x, 2)), x, 2) + sp.diff(sp.diff(L2, sp.diff(g, t, x)), t, x)
        return sp.expand(o.subs({y: Y * sp.cos(q * x) for y, Y in zip(fl, T)}).doit()).subs(x, 0)
    ham, mom, ze = EL(ph), EL(ps), EL(z)
    dham, dmom = sp.diff(ham, t), sp.diff(mom, t)
    rng, ok, z2 = random.Random(3), True, sp.Symbol("z2")
    for _ in range(2):
        v = {c: rnd(rng) for c in (K, k, la, al, q)}
        A, HH, B1, B0 = rnd(rng), rnd(rng), rnd(rng), rnd(rng)
        th = 2 + 3 * v[la]
        kR, R0, R = v[k] * v[K] * B1, v[K] * B0, v[K] * B1
        v[Vh] = (sp.Rational(3, 2) * th * HH ** 2 - kR - R0) / (v[k] * v[K])
        Hd, Q = -(kR + R0) / th, v[q] ** 2 / A ** 2
        Z, PS, S, D1, S0, D0 = (rnd(rng) for _ in range(6))
        PH = (kR * D1 + R0 * D0 + 3 * HH * (R * S + R0 * S0) - 2 * Q * Z - 2 * HH * Q * PS) / (v[al] * Q)
        Zt = HH * PH - (R * S + R0 * S0 + v[la] * Q * PS) / th
        PSt = -PH - HH * PS - Z
        PHt = -HH * PH + (2 * v[la] * Q * PS - R * (v[k] ** 2 * th - 2) * S - R0 * (th - 2) * S0 * (1 if not m else 2)) \
            / (v[al] * th)
        St, S0t = v[k] * PH, PH
        Dt, D0t = -3 * Zt - Q * (PS + v[k] * S), -3 * Zt - Q * (PS + S0)
        val = {T[0]: (PH, PHt), T[1]: (PS, PSt), T[2]: (Z, Zt), T[3]: (S, St), T[4]: (D1, Dt), T[5]: (S0, S0t),
               T[6]: (D0, D0t), a: (A, A * HH), r: (B1, -3 * HH * B1), r0: (B0, -3 * HH * B0)}
        dd = {sp.diff(a, t, 2): A * (Hd + HH ** 2), sp.diff(T[3], t, 2): v[k] * PHt, sp.diff(T[5], t, 2): PHt,
              sp.diff(T[2], t, 2): z2}

        def put(E):
            E = E.subs(dd).subs({sp.diff(y, t): p[1] for y, p in val.items()})
            return sp.expand(E.subs({y: p[0] for y, p in val.items()}).subs(v))
        ok &= put(ham) == 0 and put(mom) == 0
        zz = sp.solve(put(dmom), z2)[0]
        ok &= sp.simplify(put(dham).subs(z2, zz)) == 0 and sp.simplify(put(ze).subs(z2, zz)) == 0
    return ok, "the laws of small lumps on plane n, their dust and ours, dark energy in: exact at two random points"


# ------------------ E8 does their rest stay with their matter?
def rhs(n, y, k, la, al, X0):
    X, Th = X0 * math.exp(n), 2 + 3 * la
    R = 1.5 * Th / k
    ph, P, S, z = y
    return [-ph + (2 * la * X * P - (k * k * Th - 2) * R * S) / (al * Th), -2.5 * P - ph - z, -1.5 * S + k * ph,
            ph - (R * S + la * X * P) / Th]


def e8(m=0):
    """dust sky, n = ln a, x = Q/H^2.  Far waves by E7: H s ~ a^p, p = 1.5(m - 1),
       m = 1/6 + sqrt(1/36 - (4/3)(b - 1)/al), b = k^2(1 + 3la/2).
       p > 0, the rest outruns the sky, iff b < 1 - al/2, that is iff G_still < G_sky"""
    b_, al_, m_ = sp.symbols("b al m")
    edge = sp.solve((m_ ** 2 - m_ / 3 + sp.Rational(4, 3) * (b_ - 1) / al_).subs(m_, 1), b_)[0]
    ok = sp.simplify(edge - (1 - al_ / 2)) == 0
    y0, txt = [1e-5, 0, 1e-6, 1e-5], []
    for k, la, al in ((.5, 1., .1), (.5, 1.9, .001), (.9, .05, .01), (.5, 1.9, .1), (.5, 2.2, .1)):
        b = k * k * (1 + 1.5 * la)
        g = 1.5 * (1 / 6 + np.sqrt(complex(1 / 36 - 4 / 3 * (b - 1) / al))).real - 1.5
        arg = (k, la, al if not m else 2 * al, 1e-9)
        s = solve_ivp(rhs, (0, 8), y0, args=arg, method="DOP853", rtol=1e-9, atol=1e-30)
        A, i = np.abs(s.y[2]), np.searchsorted(s.t, 5)
        num = math.log(A[-1] / A[i]) / (s.t[-1] - s.t[i])
        ok &= (abs(num - g) < 0.01) if b < 1 - al / 2 else num < 0
        txt.append(num)
    for k, la, al in ((.5, 2., 1e-2), (.5, 4., 1e-2)):                          # small lumps: G_still/G_sky drives them
        s = solve_ivp(rhs, (0, 14), y0, args=(k, la, al, 1e-3), method="LSODA", rtol=1e-8, atol=1e-13)
        z, i = np.abs(s.y[3]), np.searchsorted(s.t, 12.5)
        num = math.log(z[-1] / z[i]) / (s.t[-1] - s.t[i]) + 1
        ok &= abs(num - (-.5 + math.sqrt(.25 + 6 * k * k * (1 + 1.5 * la) / (1 - al / 2))) / 2) < 0.02
    k, la = .5, 1.                                                              # al = 0: phi (1 - x*/x) = -z
    b = k * k * (1 + 1.5 * la)
    Xs = 1.5 * (2 + 3 * la) * (1 - b) / la

    def f0(n, y):
        ph = -y[0] / (1 - Xs / math.exp(n))
        return [ph - 1.5 * b * y[1] / k, -1.5 * y[1] + k * ph]
    n0 = math.log(Xs)
    s = solve_ivp(f0, (n0 - 3, n0 - 1e-6), [1e-5, 1e-6], method="LSODA", rtol=1e-9, atol=1e-16)
    z = np.abs(s.y[0])
    i, j = np.searchsorted(s.t, n0 - 1e-3), np.searchsorted(s.t, n0 - 1e-5)
    ok &= abs(math.log(z[j] / z[i]) / math.log((n0 - s.t[j]) / (n0 - s.t[i])) + 1) < 0.02
    return ok, "a sky of their own dust is sound only if la >= (2/3)(1/k^2 - 1) - al/(3k^2), i.e. G_still >= G_sky; " \
        "below, their rest runs off (al = 0.1, la = 1: a^%.1f; al = 0: each wave blows up at x* = %.1f)" % (txt[0], Xs)


# ------------------ E9 a still heavy body
def e9(m=0):
    """rest tilted by v over matter held still: +(1-k^2) rho v^2/(2k); least stiffness that holds a ball of radius 1"""
    k, w, v, e, r, mu = sp.symbols("k w v e r mu", positive=True)
    g2 = 1 / (1 - e * e * v * v)
    Lp = -sp.sqrt(1 - e * e * w * w - (1 - k * k) * g2 * (1 - e * e * v * w) ** 2)
    c = sp.simplify(sp.diff(Lp, e, 2).subs(e, 0) / 2)
    ok = sp.simplify(c - (w * w + (1 - k * k) * (v * v - 2 * v * w)) / (2 * k)) == 0

    def lap(f, l):
        return sp.diff(r ** 2 * sp.diff(f, r), r) / r ** 2 - l * (l + 1) * f / r ** 2
    x = {}
    for l in (1, 2):
        rows = []
        for f, i in ((sp.expand_func(sp.jn(l, mu * r)), 1), (r ** l, 1), (r ** (-l - 1), 0), (r ** (1 - l), 0)):
            X = lap(f, l)
            rows.append([(1 if i else -1) * y for y in (f, sp.diff(f, r), X, sp.diff(X, r) + (i if not m else 0)
                                                        * mu ** 2 * sp.diff(f, r))])
        d = sp.lambdify(mu, sp.simplify(sp.Matrix(rows).subs(r, 1).det()), "math")
        g = [0.3 + 0.05 * i for i in range(200)]
        x[l] = next((brentq(d, a, b) for a, b in zip(g, g[1:]) if d(a) * d(b) < 0), 0)
    ok &= abs(x[1] - 2.672) < 1e-3 and x[2] > x[1]
    need = 6 / x[1] ** 2                                                       # la > need * Phi (1-k^2)/k^2
    phi = (2 / 3) / need                                                       # at la = (2/3)(1/k^2-1): good up to
    ok &= phi > 4 / 9
    return ok, "a ball held still needs la > %.2f (GM/rc^2) (1/k^2 - 1); the sky's own la = (2/3)(1/k^2 - 1) is " \
        "enough up to GM/rc^2 = %.2f, more than any still ball has (4/9)" % (need, phi)


# ------------------ E10 two planes near each other share one sky
def e10(m=0):
    """each plane: its outer side + or - the strip's side; the strip drops out of the sum"""
    So, Ss, K5, sg, r1, r2, X, la = sp.symbols("So Ss K5 sigma r1 r2 X lambda", positive=True)
    e1_, e2_ = So + Ss - K5 * (sg / 2 + r1) / 3, So - Ss - K5 * (sg / 2 + r2) / 3
    ok = sp.simplify(e1_ + e2_ - (2 * So - K5 * (sg + r1 + r2) / 3)) == 0
    R0, Rn = sp.symbols("R0 Rn", positive=True)                                # K rho of ours; K k rho of theirs
    H2 = sp.solve(sp.Eq(3 * X, R0 + Rn - sp.Rational(9, 2) * la * X), X)[0]
    ok &= sp.simplify(3 * H2 / (R0 + Rn) - 1 / (1 + (3 if not m else 1) * la / 2)) == 0
    top = 2 * .1 / 3 / (1 - .1)                                                # our sky's gravity within 10 % (recalled)
    kk, w = .5, sp.Symbol("w", positive=True)                                  # E7, our dust in: their share w
    wm = sp.solve(3 * top * (kk ** 2 * w + 1 - w) - 2 * (1 - kk ** 2) * w, w)[0]
    near = [1 - math.exp(-2 * b / a) for a, b in zip(ELL, RH)]
    y, d, l = sp.symbols("y d l", positive=True)                               # a plane at any depth d
    A = sp.exp(-d / l)
    Vn = 2 * sp.integrate(sp.exp(-2 * y / l), (y, 0, sp.oo)) / A ** 2           # 1/K_n = V_n/K5
    ok &= sp.simplify(Vn * A ** 4 * A ** -2 - l) == 0                           # la_n weighs the same at any depth
    ball = top / (.84 * (1 / kk ** 2 - 1))
    kmin = 1 / math.sqrt(1 + 1.5 * top)
    return ok, "their la slows OUR sky, at any depth: we'd read G/(1+3la/2), 1/4 at la = 2; 10 %% leaves la < %.3f: k " \
        "> %.2f, or at k = 1/2 under %.2f of all weight and no ball there over GM/rc^2 = %.3f; a gap leaves g "\
        "= 1 to %s" % (
            top, kmin, wm, ball, two(near))


# ------------------ E11 their clock round a still hole
def e11(m=0):
    r, a, k = sp.symbols("r a k", positive=True)
    f = 1 - a ** 2 / r ** 2                                                    # README's hole as the plane cuts it
    C = a ** 2 / 2
    ur, ut = -C / r ** 2, -(1 - a ** 2 / (2 * r ** 2))                         # u^r, u_t : falls in
    ok = sp.simplify(-ut ** 2 / f + ur ** 2 / f + 1) == 0                      # length 1
    ok &= sp.simplify(sp.diff(r ** (2 if not m else 3) * ur, r)) == 0          # D.u = 0: no weight, no push (al = 0)
    F = sp.simplify(f - (1 - k ** 2) * ut ** 2)
    rf = a * sp.sqrt((1 + k) / (2 * k))
    ok &= sp.simplify(F.subs(r, rf)) == 0
    heat = sp.simplify(sp.diff(F, r).subs(r, rf) / (2 * k) * a)                # over gravity's own 1/a
    ok &= sp.simplify(heat - (2 * k / (1 + k)) ** sp.Rational(3, 2)) == 0
    vals = [(float(rf.subs({a: 1, k: y})), float(heat.subs(k, y))) for y in (.5, .9)]

    def big(y):                                                                # r_h >> l: f = 1 - 1/r, C^2 = 27/256
        s = brentq(lambda s: y * y * (1 - 1 / s) - (1 - y * y) * 27 / 256 / s ** 4, .7501, 500)
        return s, (y * y / s ** 2 + (1 - y * y) * 27 / 64 / s ** 5) / (2 * y) * 2
    ok &= abs(1 - 4 / 3 + 27 / 256 * (4 / 3) ** 4) < 1e-12
    b = big(.5)

    def T(d):                                                                  # far clock at the leaf C = 1/2 - d
        c = .5 - d                                                             # they crowd at a/sqrt2
        rm = math.sqrt((1 + math.sqrt(1 - 4 * c * c)) / 2)
        x1, x2 = 1 / rm ** 2, rm ** 2 / c ** 2

        def g(th):
            s = rm + (.98 - rm) * th * th
            dx = (s - rm) * (s + rm) / (s * rm) ** 2                           # x1 - 1/s^2
            return -c / (s * s - 1) / (c * math.sqrt(dx * (dx + x2 - x1))) * 2 * th * (.98 - rm)
        return quad(g, 1e-9, 1, limit=600, points=[1e-3, 1e-2, .1])[0], rm
    (t1, r1), (t2, r2) = T(1e-6), T(1e-9)
    rate = math.log((r1 - math.sqrt(.5)) / (r2 - math.sqrt(.5))) / (t2 - t1)
    ok &= abs(rate / (2 * math.sqrt(2)) - 1) < 0.02
    return ok, "by its own law theta falls in and weighs nothing. Their face at r_h sqrt((1+k)/2k), heat " \
        "(2k/(1+k))^1.5: %.3f, %.3f at 1/2; %.3f, %.3f at 0.9; big hole %.3f, %.3f at 1/2; last face "\
        "0.707 r_h; e-fold %.2f r_h/c" % (
            vals[0] + vals[1] + b + (1 / rate,))


# ------------------ E12 a rest that stands, with al
def e12(m=0):
    """ds^2 = -F^s dt^2 + F^-s (dr^2 + r^2 F dOm), F = 1 - 2/r, s = 1/sqrt(1 - al/2): solves N(R3 + al a^2); no face"""
    r, al = sp.symbols("r alpha", positive=True)
    N, A, B = (sp.Function(n, positive=True)(r) for n in "NAB")
    Np, Bp = sp.diff(N, r), sp.diff(B, r)
    L = 2 * N * A + 2 * N * Bp ** 2 / A + 4 * Np * B * Bp / A + al * B ** 2 * Np ** 2 / (A * N)
    s = 1 / sp.sqrt(1 - al / 2) if not m else 1 + al
    F = 1 - 2 / r
    sol = {N: F ** (s / 2), A: F ** (-s / 2), B: r * F ** ((1 - s) / 2)}
    ok = True
    for y in (N, A, B):
        E = sp.diff(L, y) - sp.diff(sp.diff(L, sp.diff(y, r)), r)
        ok &= abs(sp.N(E.subs(sol).doit().subs({al: sp.Rational(3, 10), r: sp.Rational(17, 5)}), 30)) < 1e-20
    ss = 1 / math.sqrt(1 - .01 / 2)
    lap = ((ss - 1) / (ss + 1)) ** (ss / 2)                                    # clocks at the throat, r = 1 + s
    amp = [a / b for a, b in zip(ELL, RH)]
    return ok, "a standing rest with al > 0 has no face at all, only a throat (al = 0.01: clocks %.3f); at the " \
        "README's hole al counts %s times over. With al = 0 it stands, weightless" % (lap, two(amp))


# ------------------ E13 (b): a full second metric
def tie(M, k, A=1.3, B=.4, C=-.9, Mt=.7):
    lam = np.sort(np.linalg.eigvals(M).real)
    i = int(np.argmin(np.abs(lam - k * k)))
    L, S = .5 * math.log(lam[i] / k ** 2), .5 * np.log(np.delete(lam, i))
    return .5 * (A * L * L + 2 * B * L * S.sum() + C * S.sum() ** 2 + Mt * (S * S).sum())


def e13(m=0):
    k, eta = .5, np.diag([-1., 1, 1, 1])
    gh = np.diag([-k * k, 1, 1, 1])

    def cost(i, j, e=1e-3):
        d = np.zeros((4, 4))
        d[i, j] += e / 2
        d[j, i] += e / 2
        return tie(np.linalg.inv(eta) @ (gh + d), k) / e ** 2
    c00, c0i, cij = cost(0, 0), cost(0, 1), cost(1, 2)
    ok = abs(c0i if not m else cij) < 1e-4 and abs(c00) > .1
    b = .6                                                                     # slide the whole rest: no cost at all
    g = 1 / math.sqrt(1 - b * b)
    Lb = np.eye(4)
    Lb[:2, :2] = [[g, g * b], [g * b, g]]
    ok &= abs(tie(np.linalg.inv(eta) @ (Lb.T @ gh @ Lb), k)) < 1e-12
    a1, a2, Q, w, kk, Mm, c1 = sp.symbols("a1 a2 Q w k M c1", positive=True)   # waves across, a1 = 1/Kn, a2 = 1/K^
    P = sp.expand((a1 * (w - Q) - Mm) * (a2 * (w / kk - kk * Q) - Mm) - Mm ** 2)
    slow = sp.solve(sp.expand(P.subs(w, c1 * Q)).coeff(Q, 1), c1)[0]
    ok &= sp.simplify(slow - (a1 + kk * a2) / (a1 + a2 / kk)) == 0
    heavy = [x for x in sp.solve(P.subs(Q, 0), w) if x != 0][0]
    ok &= sp.simplify(heavy - Mm * (1 / a1 + kk / a2)) == 0
    return ok, "(b): the tie costs nothing when the rests slide (0i: %.0e, 00: %.2f): so it carries no flow of energy " \
        "at first order. Waves across: sound for M > 0, long ones at the mean speed, one with weight" % (abs(c0i), c00)


# ------------------ E14 (b): a still ball
def e14(m=0):
    """tie's weight is stuck at what it was (0): A dphi + B(e - 3 dpsi) = 0; no slope of its push:
       B dphi + C(e - 3 dpsi) + M(e - dpsi) = 0, e = D2 dE.  Then D2(Phi^ - Psi^) = +- (K^/k) M e: a pull that grows"""
    A, B, C, M, Kh, k, r, mm, dp, dph, e = sp.symbols("A B C M Kh k r m dpsi dphi eps")
    s = sp.solve([A * dph + B * (e - 3 * dp), B * dph + C * (e - 3 * dp) + M * (e - dp)], [dph, e], dict=True)[0]
    c = C - B ** 2 / A
    gam = (3 * c + M) / (c + M)
    ok = sp.simplify(s[e] - gam * dp) == 0
    Psi = -Kh * mm / (8 * sp.pi * r)                                           # wholly their own; bulk side: none
    ext = Kh * M * gam / k * (-Kh * mm / (8 * sp.pi)) * r / (2 if not m else 1)
    ok &= sp.simplify(sp.diff(r ** 2 * sp.diff(ext, r), r) / r ** 2 - Kh * M * gam / k * Psi) == 0
    ok &= sp.simplify(ext / Psi - Kh * M * gam / (2 * k) * r ** 2) == 0
    yr = CC / 9.8 / 3.156e7
    return ok, "(b): a still ball pulls with G^ = own, wholly, none of it from the bulk; beside it a pull that grows " \
        "as (K^ M gam/2k) r^2; and nothing holds the two rests together: at 9.8 m/s^2 they part in %.1f years" % yr


# ------------------ E15 (b): their growing sky
def e15(m=0):
    k, Kh, Kn = .5, .5, 1.0
    A, B, C = 300., 60., -300.

    def parts(n, Y, X):
        a, x, L = math.exp(n), math.exp(X), -3 * B * X / A
        for _ in range(30):
            d = ((A * L + 3 * B * X) * math.exp(-L) / k - Y / a ** 3) / ((A - A * L - 3 * B * X) * math.exp(-L) / k)
            L -= d
            if abs(d) < 1e-15:
                break
        y = k * math.exp(L)
        V = A * L * L / 2 + 3 * B * L * X + 4.5 * C * X * X
        H2 = Kn * (V - Y * y / a ** 3) / 3
        Hh2 = y * y * Kh * (math.exp(-3 * (n + X)) + Y / a ** 3 / x ** 3) / 3
        return a, L, y, H2, Hh2

    def f(n, u):
        a, L, y, H2, Hh2 = parts(n, *u)
        q = math.sqrt(Hh2 / H2)
        return [a ** 3 * (3 * B * L + 9 * C * u[1]) * q / y, q - 1]
    want = k / (1 / Kn + 1 / (k * Kh)) if not m else k * k * Kh
    s = solve_ivp(f, (0, 1.5), [-want / Kn / k, 0.], method="LSODA", rtol=1e-7, atol=1e-10)
    rat = [3 * parts(n, Y, X)[3] / (want * math.exp(-3 * (n + X))) for n, Y, X in zip(s.t, *s.y)]
    ok = s.success and s.t[-1] == 1.5 and max(abs(x - 1) for x in rat) < 0.03
    kk, a_, b_ = sp.symbols("k Kn Kh", positive=True)
    own = sp.simplify(kk / (1 / a_ + 1 / (kk * b_)) / kk ** 2)                  # over rho^, own clock
    ok &= sp.simplify(own - b_ / (1 + kk * b_ / a_)) == 0
    return ok, "(b): tied skies grow together and read G^/(1 + k K^/K_n): never above their still G^ (%.2f of it at " \
        "k = 1/2, K^ = k K_n); a loose tie leaves G^ itself" % (1 / 1.25)


# ------------------ E16 light faster than gravity
def e16(m=0):
    """one quantum E^2 = k^2(p^2 + M^2) gives off a wave of gravity (w = q): possible only if its speed can pass 1"""
    def can(k, M):
        for p in (1., 10., 100., 1e3):
            for q in np.linspace(.01, .9, 40) * p:
                d = k * math.hypot(p, M) - q
                if d > 0 and (p - q) ** 2 <= d * d / k ** 2 - M * M <= (p + q) ** 2:
                    return True
        return False
    ok = not any(can(k, M) for k in (.01, .5, .9, .999) for M in (0., 1.))
    ok &= all(can(k if not m else 1 / k, M) for k in (1.1, 2.) for M in (0., 1.))
    return ok, "k < 1: nothing on plane n can shed gravity's waves by running; k > 1: all of it does"


# ------------------ E17 two counts of grains (812), and print's names
def e17(m=0):
    """Gravity's action on plane n by THEIR clock (N^ = k N): (1/2K_D)[V_x R3 + V_t (K_ij K^ij - ..)]; V_x counts for
       length, V_t for time.  k^2 = V_t/V_x.  Bulk bent unlike: weights int N A and int A^3/N"""
    k, V, N, Nh, Kij, la, al, be, ga, R3 = sp.symbols("k V N Nh E lambda alpha beta gamma R3", positive=True)
    act = N * V * (R3 + (Kij / N) ** 2)                                        # E = K N: h' and shift, no clock in it
    own = sp.expand(act.subs(N, Nh / k))
    Vx, Vt = own.coeff(R3) / Nh, own.coeff(Kij ** 2) * Nh
    ok = sp.simplify(Vx - V / k) == 0 and sp.simplify(Vt - k * V) == 0
    ok &= sp.simplify(Vx * Vt - V ** 2) == 0 and sp.simplify(Vt / Vx - k ** 2) == 0       # (a): product held by the law
    Nn, An, WX, WT = sp.symbols("N_n A_n W_x W_t", positive=True)              # bulk bent unlike
    vx, vt = WX / (Nn * An), WT * Nn / An ** 3
    ok &= sp.simplify(vt / vx - (Nn / An) ** 2 / (WX / WT)) == 0                # (light there/the wave's mean)^2
    ok &= sp.simplify(vx * vt - WX * WT / An ** 4) == 0                         # product: whatever the bulk gives
    r, r0, e = sp.symbols("r r0 e", positive=True)                             # a black face: time's count endless
    ok &= sp.limit(sp.integrate(r ** 5 / (r ** 4 - 1), (r, 1 + e, 2)), e, 0) == sp.oo
    ok &= sp.integrate(r, (r, r0, 2 * r0)) == sp.Rational(3, 2) * r0 ** 2
    # print's names: k^2 = 1 - beta, 1 + gamma = k^2 (1 + lambda)
    lam = sp.solve(sp.Eq(1 + ga, (1 - be) * (1 + la)), la)[0]
    ok &= sp.simplify(lam - (ga + be) / (1 - be)) == 0
    still, sky = 1 / (1 - al / 2), 1 / (1 + (be + 3 * ga) / 2)                  # print's two gravities, over kG
    back = {be: 1 - k ** 2, ga: k ** 2 * (1 + la) - 1}
    ok &= sp.simplify(k * sky.subs(back) - 1 / (k * (1 + 3 * la / 2))) == 0 and still.has(al)
    # a body that moves against their rest: crosswise drag 1/k^2 of what it should be; 1 + a1/8 = (1 - al/2)/k^2
    a1 = 8 * ((1 - al / 2) / k ** (2 if not m else 1) - 1)
    ok &= sp.simplify(a1 - 4 * (2 * (1 - k ** 2) - al) / k ** 2) == 0 and a1.subs({k: sp.Rational(1, 2), al: 0}) == 24
    return ok, "(a): length fills N/k grains, time N k, by the box's own action: product N^2 held, ratio k^2. Bulk " \
        "bent unlike: two counts too, product not held, time's without end over a black face. (b): one count. " \
        "Drag number 24"


CHECKS = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17]


def main():
    if "--selftest" in sys.argv or "--mutants" in sys.argv:
        mut, bad = "--mutants" in sys.argv, 0
        for f in CHECKS:
            try:
                ok, txt = f(1 if mut else 0)
            except (ValueError, ZeroDivisionError, OverflowError, TypeError, IndexError, RuntimeError) as err:
                ok, txt = False, "raised %s %s" % (type(err).__name__, str(err)[:60])
            bad += bool(ok) if mut else not ok
            print("%-4s %s" % (f.__name__.upper(), ("mutant NOT CAUGHT" if ok else "mutant caught") if mut else
                               ("ok    " if ok else "FAIL  ") + txt), flush=True)
        print("%d %s, %d %s" % (len(CHECKS), "mutants" if mut else "checks", bad, "not caught" if mut else "failed"))
        sys.exit(1 if bad else 0)
    print(__doc__)


if __name__ == "__main__":
    main()
