#!/usr/bin/env python3
"""clock_field.py -- item 732, points 5 and 6: is the bounce's clock row B10's field, and what ties the two positions?

Words.  q is the push's number (729's law: V = q^2 V0(u) with the term q F5, F5 = dA4).  a is A4's amount on a slice, for
one cell.  Lambda = -c q^2 is the bulk's constant.  k is the momentum along the line inside the hole; k > 0 falls here,
k < 0 rises there.  y is the volume left before the middle (y > 0 here) or gone since (y < 0 there).  w is (1/2k5)^2,
Newton's constant of the bulk upside down, squared.  sigma is the plane's push.  Units of the record's L2 inside.

exact    : K1  729's law with the heavy field at rest, on the inside of the hole, is L2 with Lambda = -c q^2; q is kept;
               a runs at (dLambda/dq) times the five-volume's rate; q a' and Lambda T' differ by a total derivative.
           K2  two slots: the constraint is -(2/3)PP - 6 w - (sigma^2/12) Y.  Newton's constant is in one, the push in
               the other, and neither is in the other's (the tuning of 659 does it).
           K3  the field's strength adds up to nought along the depth of a flat plane, for every q.  In a small hole our
               own plane's part of the clock is ell/(pi r) times the bulk's, and of the other sign (thin plane; estimate
               as an average over the sphere).  Newton's clock feels the plane by 2r/(pi ell) only.
           K5  a constant that can only be of one sign: the share in the other position is never nought.
           K6  every joint at all, k kept or not: the inside is one line, the joint can be turned away, nothing stays at
               the middle, no delay.  A thing put there by hand does hold it a while.
           K7  a joint that is the same at every reading keeps the constant; one that shifts it reads the clock, and is a
               wall's charge met at the middle, where the wall's own volume is nought.
           K8  Newton's clock with unlike pushes: the deficiency functions, the far hole, the masses.
computed : K4  B10's clock: the share here falls at a rate that is a sum of squares, for either sign of q; L5's joint
               keeps the whole.
           K9  Newton's clock with unlike pushes: the whole kept, the least sphere, two horizons only (the mean of xi is
               a constant less a convex function), and the same by a brute-force wave.
           K10 the numbers: spreads, steps, patches, for the record's hole at both ends of ell's window.
           K11 whole steps: the clock is an angle, and over whole turns the state is half here and half there for ever.
READ     : L2, L3, L5 of BOUNCE-PROOF; Theorem D of BOUNCE-CLOCK-725; push_law L1 to L3; the hole's sizes.
recalled : G is measured to 2.2 parts in 10^5.
assumed  : an empty round inside (H2); the inner product of L3; thin walls.

python3 clock_field.py [--selftest | --mutants]
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp

LP2, RH = 2.6121e-70, 1.52e9
ENDS = {"small": dict(ell=0.667e-9, rh=8.5e-18, write=600.0), "large": dict(ell=10.607e-6, rh=2.1e-16, write=64800.0)}
CC, G_KNOWN = 2.99792458e8, 2.2e-5


# ------------------------------------------------------------------------------------------------ K1
def k1(power=2):
    t = sp.symbols("t", real=True)
    k5, f, c0 = sp.symbols("k5 f c", positive=True)
    xi, Y, N, q, a, T = [sp.Function(s)(t) for s in ("xi", "Y", "N", "q", "a", "T")]
    u = sp.symbols("u", real=True)
    P0 = f ** 2 * c0 * sp.sin(u)
    V0 = sp.diff(P0, u) ** 2 / (2 * f ** 2) - 2 * k5 / 3 * P0 ** 2
    rest = sp.simplify(sp.diff(V0, u).subs(u, sp.pi / 2)) == 0          # the field may rest there
    B0 = -V0.subs(u, sp.pi / 2)
    c = sp.simplify(k5 * B0)
    X, Yv, Nv = sp.symbols("X Yv Nv", positive=True)
    volume = sp.simplify(Nv / sp.sqrt(X) * sp.sqrt(X / Yv) * Yv ** sp.Rational(3, 2) - Nv * Yv) == 0
    # 2 k5 (R/2k5 - q^2 V0) sqrt(-g) + 2 k5 q F5, with R's part from L2 (READ) and a = 2 k5 times A4's amount
    L = -sp.Rational(3, 2) / N * xi.diff(t) * Y.diff(t) + 6 * N - 2 * k5 * q ** power * V0.subs(u, sp.pi / 2) * N * Y \
        + q * a.diff(t)
    el = lambda x: sp.diff(L, x) - sp.diff(sp.diff(L, x.diff(t)), t)    # noqa: E731
    Lam = -c * q ** 2
    kept = sp.simplify(el(a) + q.diff(t)) == 0
    rate = sp.solve(el(q), a.diff(t))[0]
    runs = sp.simplify(rate - sp.diff(Lam, q) * 2 * N * Y) == 0                       # T' = 2 N Y
    same = sp.simplify(L - q * a.diff(t) - (-sp.Rational(3, 2) / N * xi.diff(t) * Y.diff(t) + 6 * N
                                            - 2 * Lam * N * Y)) == 0
    a_of = sp.diff(Lam, q) * T
    total = sp.simplify(q * a_of.diff(t) - Lam * T.diff(t) - sp.diff(q * a_of - Lam * T, t)
                        + (q.diff(t) * a_of - Lam.diff(t) * T)) == 0 and sp.simplify(
                            q.diff(t) * a_of - Lam.diff(t) * T) == 0
    bend = sp.simplify(Lam + 6 * (k5 / 3 * q * f ** 2 * c0) ** 2) == 0                # Lambda = -6/ell^2
    ok = rest and volume and kept and runs and same and total and bend
    return ok, "Lambda = -(%s) q^2; q' = 0; a' = (dLambda/dq) x 2NY = -4 c q N Y" % c


# ------------------------------------------------------------------------------------------------ K2
def k2(tuned=True):
    k5, f, c0, q, Y, pp = sp.symbols("k5 f c q Y PP", positive=True)
    al = 1 / (2 * k5)
    V = -2 * k5 / 3 * q ** 2 * f ** 4 * c0 ** 2 if tuned else -q ** 2 * f ** 4 * c0 ** 2
    Lam, push = k5 * V, 2 * q * f ** 2 * c0
    # H = N[-(2/(3 al)) PP - 6 al + 2 al Lam Y]; a lapse al N makes it C
    C = sp.expand(al * (-sp.Rational(2, 3) / al * pp - 6 * al + 2 * al * Lam * Y))
    ok = sp.simplify(C + sp.Rational(2, 3) * pp + 6 * al ** 2 + push ** 2 / 12 * Y) == 0
    w, s = sp.symbols("w s", positive=True)
    Gs = 8 * sp.pi / 3 * s / 2 * (1 / (16 * sp.pi * sp.sqrt(w))) ** 2                  # G = G5/ell, 1/ell = k5 s/6
    ok &= sp.simplify(sp.diff(sp.log(Gs), w) * w + 1) == 0
    ok &= sp.simplify(sp.diff(sp.log(Gs), s) * s - 1) == 0
    return bool(ok), "C = -(2/3)PP - 6 (1/2k5)^2 - (push^2/12) Y; G goes as the push, and as one over w"


# ------------------------------------------------------------------------------------------------ K3
def k3(sign=1):
    k5, f, c0, q, r = sp.symbols("k5 f c q r", positive=True)
    U = sp.symbols("U", real=True)
    up, ap = q * c0 * sp.cos(U), -sign * k5 / 3 * q * f ** 2 * c0 * sp.sin(U)
    V = q ** 2 * (f ** 2 * c0 ** 2 * sp.cos(U) ** 2 / 2 - 2 * k5 / 3 * f ** 4 * c0 ** 2 * sp.sin(U) ** 2)
    # d/dy(e^{4A} A') = e^{4A}(A'' + 4 A'^2) must be -(2k/3) e^{4A} V: so the strength 2V/q adds up to a surface term
    surf = sp.simplify(sp.diff(ap, U) * up + 4 * ap ** 2 + 2 * k5 / 3 * V) == 0
    ell = 3 / (k5 * q * f ** 2 * c0)
    B0 = 2 * k5 / 3 * f ** 4 * c0 ** 2
    plane = 2 * f ** 2 * c0 * 4 * sp.pi * r                                 # 2q x (the potential's half of the push)/q^2
    bulk = -2 * q * B0 * 2 * sp.pi ** 2 * r ** 2
    ratio = sp.simplify(plane / bulk + ell / (sp.pi * r)) == 0
    # the same from the constraint with a thin plane in it: C = ... - 6 al^2 - (s^2/12) Y + (2/pi) al s sqrt(Y)
    al, s = sp.symbols("al s", positive=True)
    C = -6 * al ** 2 - s ** 2 / 12 * r ** 2 + 2 / sp.pi * al * s * r
    here = {s: 12 * al / sp.Symbol("ell", positive=True)}                    # push = 6/(k5 ell), al = 1/(2 k5)
    L_ = sp.Symbol("ell", positive=True)
    ratio &= sp.simplify((2 / sp.pi * al * r / (s / 6 * r ** 2)).subs(here) - L_ / (sp.pi * r)) == 0
    newton = sp.simplify((-sp.diff(C, al) / (2 * al)).subs(here) - 6 * (1 - 2 * r / (sp.pi * L_))) == 0
    return bool(surf and ratio and newton), "sum along the depth = 0 for every q; in the hole plane/bulk is " \
        "-ell/(pi r) for the push's clock, and -2r/(pi ell) for Newton's"


# ------------------------------------------------------------------------------------------------ K4
def k4(joint=True, sgn=1):
    c = 1.0
    q = np.linspace(0.6, 3.4, 561)
    dq = q[1] - q[0]
    al = np.exp(-(q - 2) ** 2 / (2 * 0.22 ** 2)) * np.exp(0.4j * q ** 2)
    al = al - al[0]
    qs = sgn * q
    y = np.linspace(0, 40, 16001)
    dy = y[1] - y[0]

    def branch(a, side):
        g = np.zeros(len(y), complex)
        for i in range(0, len(q), 40):
            s = slice(i, i + 40)
            g += (al[s] * np.exp(1j * qs[s] * a - 1j * c * side * np.outer(y, q[s] ** 2))).sum(axis=1) * dq
        d = np.abs(g) ** 2
        return (d.sum() - 0.5 * (d[0] + d[-1])) * dy
    whole = np.pi / c * (np.abs(al) ** 2 / q).sum() * dq
    out, ok = [], True
    for a in (-14.0, -1.0, 0.0, 1.0, 14.0):
        here, there = branch(a, 1), branch(a, -1) if joint else 0.0
        out.append((here / whole, (here + there) / whole))
        ok &= abs((here + there) / whole - 1) < 4e-3
    h = 0.02
    slope = (branch(0.5 + h, 1) - branch(0.5 - h, 1)) / (2 * h)
    ker = 1 / (c * sgn * (q[:, None] + q[None, :]))
    v = al * np.exp(1j * qs * 0.5)
    rate = (np.conj(v) @ ker @ v).real * dq * dq
    ok &= abs(slope / rate - 1) < 5e-3 and rate * sgn > 0
    return bool(ok), "share here %s; here + there %s; the rate is the sum of squares to %.0e" % (
        " ".join("%.3f" % o[0] for o in out), " ".join("%.4f" % o[1] for o in out), abs(slope / rate - 1))


# ------------------------------------------------------------------------------------------------ K5
def k5(both_signs=False):
    s, X = sp.symbols("s X", positive=True)
    L = sp.symbols("L", positive=True)                       # L = -Lambda > 0, amplitude L e^{-L}
    f = sp.integrate(L * sp.exp(-L) * sp.exp(-sp.I * L * s), (L, 0, sp.oo), conds="none")
    form = sp.simplify(f - 1 / (1 + sp.I * s) ** 2) == 0
    share = sp.integrate(1 / (1 + s ** 2) ** 2, (s, X, sp.oo)) / (sp.pi / 2)
    lead = sp.limit(share * X ** 3, X, sp.oo)
    if both_signs:                                           # the bell of L6: gone faster than any power
        share = sp.erfc(X) / 2
        lead = sp.limit(share * X ** 3, X, sp.oo)
    ok = form and lead == sp.Rational(2, 3) / sp.pi
    return bool(ok), "a one-signed constant: the share there, X clocks before, is still %s/X^3" % lead


# ------------------------------------------------------------------------------------------------ K6
def k6(point=False):
    rng = np.random.default_rng(732)
    n = 3
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    s = np.linspace(-60, 60, 6001)
    ds = s[1] - s[0]
    amp = np.array([[0.7], [0.5j], [-0.3]]) * np.exp(-(s - np.array([[0.3], [-0.8], [1.1]])) ** 2 / 2)
    amp = amp / math.sqrt((np.abs(amp) ** 2).sum() * ds)
    ok, rows = True, []
    out = U @ amp                                            # what passed the middle at reading s, on its way up
    if point:                                                # a thing with a level of its own at the middle
        Lm = 2 * np.pi * np.fft.fftfreq(len(s), ds)
        g = 0.4
        out = np.fft.ifft(np.fft.fft(out, axis=1) * (Lm - 1j * g / 2) / (Lm + 1j * g / 2), axis=1)
    for T in (-20.01, -1.01, 0.01, 1.01, 20.01):       # half a step off the grid
        here = (np.abs(amp[:, s > T]) ** 2).sum() * ds       # f(y + T), y > 0
        there = (np.abs(out[:, s < T]) ** 2).sum() * ds
        rows.append((here, there, here + there))
        ok &= abs(here + there - 1) < 1e-9
    ok &= rows[0][1] < 1e-12 and rows[-1][0] < 1e-12         # wholly here before, wholly there after
    late = (s * (np.abs(out) ** 2).sum(0)).sum() / (np.abs(out) ** 2).sum()
    early = (s * (np.abs(amp) ** 2).sum(0)).sum() / (np.abs(amp) ** 2).sum()
    delay = late - early
    ok &= abs(delay) < 1e-9
    # the turned-away form: F = U f here, f there, is one unbroken wave on the whole line
    jump = np.abs(U @ amp[:, 3000] - out[:, 3000]).max()
    ok &= jump < 1e-12
    return bool(ok), "a joint that mixes k: here %.3f %.3f %.3f, sum %.6f at the turn; delay %.1e; missing %.3f" % (
        rows[0][0], rows[2][0], rows[-1][0], rows[2][2], delay, 1 - min(r[2] for r in rows))


# ------------------------------------------------------------------------------------------------ K7
def k7(kept_volume=False):
    s = np.linspace(-40, 40, 8001)
    ds = s[1] - s[0]
    f = np.exp(-s ** 2 / 2) * np.exp(1.5j * s)
    f /= math.sqrt((np.abs(f) ** 2).sum() * ds)
    mean = lambda g: (np.conj(g) * -1j * np.gradient(g, ds)).sum().real * ds / ((np.abs(g) ** 2).sum() * ds)  # noqa
    step = 0.9
    plain, shifted = np.exp(0.7j) * f, np.exp(1j * step * s) * f
    same = abs(mean(plain) - mean(f)) < 1e-9
    moved = abs(mean(shifted) - mean(f) - step) < 1e-3
    keeps = max(abs((np.abs(f[s > T]) ** 2).sum() + (np.abs(shifted[s < T]) ** 2).sum()
                    - (np.abs(f) ** 2).sum()) * ds for T in (-1.003, 0.003, 1.003)) < 1e-9
    # does it do the same at every reading?  Run a half-here, half-there state from T = 0, and from T = c
    c = 1.1
    twice = 0.5 * (1 + np.exp(1j * step * c))                # the overlap of the two outcomes
    reads = abs(twice) < 0.99
    # 729's wall, on the slice at the middle: its push times its volume, and its charge
    N, xi, Y, tau, e = sp.symbols("N xi Y tau e", positive=True)
    vol = sp.sqrt(xi / Y) * Y ** sp.Rational(3, 2)
    gone = sp.limit(tau * vol, Y, 0) == 0
    t, tm = sp.symbols("t t_m", real=True)
    Q, a = sp.Function("Q")(t), sp.Function("a")(t)
    lag = Q * a.diff(t) - e * a * sp.DiracDelta(t - tm)
    eq = sp.diff(lag, a) - sp.diff(sp.diff(lag, a.diff(t)), t)
    jump = sp.simplify(eq + Q.diff(t) + e * sp.DiracDelta(t - tm)) == 0
    if kept_volume:
        gone = sp.limit(tau * Y ** sp.Rational(3, 2) * xi / Y ** sp.Rational(3, 2), Y, 0) == 0
    ok = same and moved and keeps and reads and gone and jump
    return bool(ok), "a plain joint keeps the constant; one that moves it by %.1f keeps the whole and reads the clock " \
        "(overlap %.2f); it is a wall's charge, whose volume there is %s" % (step, abs(twice), "0" if gone else "not 0")


# ------------------------------------------------------------------------------------------------ K8
def k8(own_bend=True):
    xi, Y, t = sp.symbols("xi Y tau", positive=True)
    k = sp.symbols("k", real=True, nonzero=True)
    w, x0, m = sp.symbols("w xi0 mu", positive=True)
    L1, L2 = sp.symbols("Lambda1 Lambda2", negative=True)
    ok = True
    for L in (L1, L2):
        psi = sp.exp(sp.I * (k * xi - sp.Rational(3, 2) / k * (6 * w * Y - w * L * Y ** 2) - w * t))
        # C with w standing by itself (a2 = w L held, a number of its own on each side)
        a2 = w * L
        psi_ = psi.subs(L, sp.Symbol("a2") / w)
        res = sp.Rational(2, 3) * sp.diff(psi_, xi, Y) - 6 * w * psi_ + 2 * sp.Symbol("a2") * Y * psi_
        ok &= sp.simplify(res / psi_) == 0
        ok &= sp.simplify(sp.I * sp.diff(psi_, t) / psi_ - w) == 0          # w is what the clock's reading turns on
        curve = x0 - sp.Rational(3, 2) / k ** 2 * (6 * w * Y - a2 * Y ** 2)
        bend = L if own_bend else L1
        F = 1 - m / Y - bend * Y / 6
        ok &= sp.simplify(curve.subs(x0, 9 * w * m / k ** 2) + 9 * w / k ** 2 * Y * F) == 0   # xi = -Y f, bend L, mass m
        # deficiency functions at +-i for this side
        for sg in (1, -1):
            g = sp.exp(sp.Rational(3, 2) * sp.I / k * sp.Symbol("a2") * Y ** 2 + sg * 9 * Y / k)
            lhs = (sp.Rational(2, 3) * sp.I * k * sp.diff(g, Y) + 2 * sp.Symbol("a2") * Y * g) / 6
            ok &= sp.simplify(lhs / g - sg * sp.I) == 0                      # |g|^2 = exp(18 sg Y/k): no L in it
    # equal bits on the two faces: the masses' difference, and what the joint must have
    r, l1, l2 = sp.symbols("r l1 l2", positive=True)
    mass = lambda l: r ** 2 + r ** 4 / l ** 2                                # noqa: E731
    d = sp.simplify(mass(l1) - mass(l2) - r ** 4 * (1 / l1 ** 2 - 1 / l2 ** 2)) == 0
    return bool(ok and d), "each side its own bend, the clock's rate 6N on both; indices equal; mu_in + mu_out = " \
        "k^2 chi'/(9w), no bend in it"


# ------------------------------------------------------------------------------------------------ K9
def k9(alone=False, wrong=False):
    sg, k = 1.0, 3.0
    A1, A2 = (-0.40, -0.05) if not wrong else (1.2, -0.05)   # a2 on each side (push^2/24 with its sign)
    y = np.linspace(0, 60, 60001)
    dy = y[1] - y[0]
    p = lambda s: np.exp(-sg ** 2 * s ** 2) * sg / math.sqrt(math.pi)                    # noqa: E731
    integ = lambda v: (v.sum() - 0.5 * (v[0] + v[-1])) * dy                              # noqa: E731
    Ys = k * y / 9
    wc, x0 = 2.0, 6.0
    T = np.linspace(-14, 14, 281)
    tot, Ym, xm = [], [], []
    for t in T:
        h, r = p(t + y), p(t - y)
        n = integ(h) + (0 if alone else integ(r))
        tot.append(n)
        Ym.append(integ(Ys * h) + integ(Ys * r))
        xm.append(x0 - 9 * wc / k ** 2 * Ym[-1] + 1.5 / k ** 2 * (A1 * integ(Ys ** 2 * h) + A2 * integ(Ys ** 2 * r)))
    tot, Ym, xm = map(np.array, (tot, Ym, xm))
    ok = np.abs(tot - 1).max() < 1e-6 and abs(Ym[140] - k / 9 / math.sqrt(math.pi)) < 1e-6 and Ym.argmin() == 140
    ok &= np.abs(Ym - Ym[::-1]).max() < 1e-9                 # the sphere's mean size doesn't know the two pushes
    ok &= np.diff(xm, 2).max() < 1e-9 and int((xm[1:] * xm[:-1] < 0).sum()) == 2
    # the measure and rate each with their own bend (fixed ell on each side, G5 alone moving): the whole is still kept
    Yg = np.linspace(0, 40, 400001)
    dYg = Yg[1] - Yg[0]
    for t in (-2.0, 0.0, 2.0):
        n = 0
        for L, side in ((-0.8, 1), (-0.2, -1)):
            R, rho = 6 * Yg - L * Yg ** 2, 6 - 2 * L * Yg
            n += (p(t + side * 1.5 * R / k) * rho).sum() * dYg * 1.5 / k
        ok &= abs(n - 1) < 2e-4
    # brute force: the wave itself, xi = i d/dk, unlike a2, equal xi0 on both sides by chi = 2 x0 k
    kk = np.linspace(2.4, 3.6, 901)
    yy = np.linspace(0, 6, 901)[:, None]
    G = np.exp(-(kk - 3) ** 2 / (2 * 0.12 ** 2))
    worst = 0
    for t in (-2.5, 0.0, 1.0):
        parts, nn, want = 0, 0, 0
        for side, a2 in ((1, A1), (-1, A2)):
            kap = side * kk
            s = t + 9 * yy / kap
            ps = G * np.exp(-1j * x0 * kap) * np.exp(-s ** 2 / 2 - 1j * wc * s) * np.exp(1.5j / kap * a2 * yy ** 2)
            parts += (np.conj(ps) * 1j * np.gradient(ps, kap, axis=1)).sum().real
            d = np.abs(ps) ** 2
            nn += d.sum()
            want += (d * (x0 - 9 * wc / kk ** 2 * yy + 1.5 / kk ** 2 * a2 * yy ** 2)).sum()
        worst = max(worst, abs(parts - want) / nn)
    ok &= worst < 2e-3
    return bool(ok), "the whole kept to %.0e with unlike pushes; least size %.4f at reading 0; two horizons; the wave " \
        "itself agrees to %.0e" % (np.abs(tot - 1).max(), Ym[140], worst)


# ------------------------------------------------------------------------------------------------ K10
def numbers():
    out = {}
    with mp.workdps(30):
        coef = float(4 * mp.sqrt(2) / 3 * mp.gamma(mp.mpf(3) / 4) ** 2 / mp.pi ** 2)    # sigma_Lambda = coef l5/(Lz mu)
        ncoef = float(8 / (3 * mp.pi ** mp.mpf("1.5") * mp.mpf(72) ** mp.mpf("0.25")))  # sigma_w/w = ncoef l5^2/(Lz rh)
    mu = RH ** 2
    rb = (math.sqrt(72) * mu) ** 0.25                        # l5: the record's place, x_b = 1
    patch = rb ** 3 / (3 * mu)                               # l5, along z as marked off
    xh = math.sqrt(72) / mu
    out["coef"], out["ncoef"], out["rb"], out["patch"], out["x_h"] = coef, ncoef, rb, patch, xh
    for name, e in ENDS.items():
        l5 = (LP2 * e["ell"]) ** (1 / 3)
        ell = e["ell"] / l5
        lam = 6 / ell ** 2
        write = e["write"] * CC / e["rh"] * RH               # l5
        d = {"ell/l5": ell, "clocks": write / RH}
        for tag, Lz in (("write", write), ("patch", patch)):
            sig = coef / (Lz * mu)
            d[tag] = {"sigma/|Lambda|": sig / lam, "dG/G": sig / lam / 2, "N spread": 2 * lam / sig,
                      "N no repeat": 2 * lam * Lz * mu ** 2 / (16 * 1), "newton": ncoef / (Lz * RH)}
        d["least cell, clocks"] = coef / (2 * G_KNOWN * lam * mu) / RH
        # patch by patch: a patch is (r_h/3)(x_h/x_b)^(3/4) long, and x_b = sigma Lz mu/coef; the deepest place a cell of
        # one patch can reach with G as steady as it is seen
        far = 2 * G_KNOWN * lam * mu * (RH / 3) / coef
        d["one patch, deepest x_b"] = far ** (4 / 7) * xh ** (3 / 7)
        d["one patch, r/r_h there"] = (xh / d["one patch, deepest x_b"]) ** 0.25
        d["plane/bulk at r_h"], d["plane/bulk at r_b"] = ell / (math.pi * RH), ell / (math.pi * rb)
        d["least cell, patches"] = d["least cell, clocks"] * RH / patch
        d["least cell with the plane's part, patches"] = d["least cell, patches"] / d["plane/bulk at r_b"]
        d["mass gap"] = 0.75 * RH ** 2 / ell ** 2
        out[name] = d
    return out


def k10(coef_mut=1.0):
    n = numbers()
    s, g = n["small"], n["large"]
    ok = abs(n["coef"] * coef_mut - 0.287) < 5e-4 and abs(n["patch"] - 4.3e-5) < 1e-6
    ok &= 2.0e23 < s["write"]["N spread"] < 2.4e23 and 2.0e18 < g["write"]["N spread"] < 2.8e18
    ok &= s["patch"]["sigma/|Lambda|"] > 1e18 and 1e-14 < s["one patch, deepest x_b"] < 1e-13
    ok &= min(s["least cell with the plane's part, patches"], g["least cell with the plane's part, patches"]) > 1e11
    ok &= 2.4e-6 < s["patch"]["newton"] < 2.7e-6 < G_KNOWN
    return bool(ok), "the push's spread for the write %.1e, %.1e; steps N >> %.1e, %.1e; one patch by Newton's clock " \
        "needs %.1e" % (s["write"]["dG/G"], g["write"]["dG/G"], s["write"]["N spread"], g["write"]["N spread"],
                        s["patch"]["newton"])


# ------------------------------------------------------------------------------------------------ K11
def k11(stepped=True):
    gap = 0.5                                                # one step of the constant (evenly spaced near our number)
    P = 2 * math.pi / gap
    s = (np.arange(-24000, 24000) + 0.5) * P / 4000          # six turns of the angle on each side
    n = np.arange(-12, 13)
    weigh = np.exp(-(n * gap) ** 2 / (2 * 1.5 ** 2))
    if stepped:
        d = np.abs((weigh[:, None] * np.exp(1j * gap * np.outer(n, s))).sum(0)) ** 2
    else:
        d = np.exp(-(1.5 * s) ** 2)
    share, near = [], []
    for T in (-9.0, -2.0, 0.0, 2.0, 9.0):
        j = int(np.argmin(np.abs(s - T)))
        L, R = d[j - 16000:j].sum(), d[j:j + 16000].sum()    # four whole turns on each side of the middle
        share.append(L / (L + R))
        L, R = d[j - 1000:j].sum(), d[j:j + 1000].sum()      # within a quarter turn of the middle
        near.append(L / (L + R))
    ok = max(abs(v - 0.5) for v in share) < 1e-9 and near[1] < 0.01 and near[3] > 0.99
    return bool(ok), "whole steps: the share there, over whole turns, %.6f at every reading; seen close to the middle " \
        "it still goes %.3f to %.3f" % (share[0], near[1], near[3])


CHECKS = [("K1", k1), ("K2", k2), ("K3", k3), ("K4", k4), ("K4-", lambda: k4(sgn=-1)), ("K5", k5), ("K6", k6),
          ("K7", k7), ("K8", k8), ("K9", k9), ("K10", k10), ("K11", k11)]
MUTANTS = [("the law in q and not its square", lambda: k1(power=1)),
           ("659's tuning undone: the push's slot must hold Newton's constant", lambda: k2(tuned=False)),
           ("the plane's warp turned round", lambda: k3(sign=-1)),
           ("B10's clock with the falling part alone", lambda: k4(joint=False)),
           ("a constant of either sign", lambda: k5(both_signs=True)),
           ("a thing with a level of its own at the middle", lambda: k6(point=True)),
           ("a wall whose volume doesn't vanish at the middle", lambda: k7(kept_volume=True)),
           ("the far hole given our bend", lambda: k8(own_bend=False)),
           ("Newton's clock with the falling part alone", lambda: k9(alone=True)),
           ("a bulk's constant of the wrong sign here", lambda: k9(wrong=True)),
           ("a constant without steps", lambda: k11(stepped=False)),
           ("the clock's spread twice as wide", lambda: k10(coef_mut=2.0))]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        caught = 0
        for name, fn in MUTANTS:
            bad = not fn()[0]
            caught += bad
            print("%s  %s" % ("caught" if bad else "MISSED", name))
        print("mutants: %d of %d caught" % (caught, len(MUTANTS)))
        return 0 if caught == len(MUTANTS) else 1
    good = 0
    for name, fn in CHECKS:
        ok, text = fn()
        good += bool(ok)
        print("%-4s %s  %s" % (name, "ok  " if ok else "FAIL", text))
    print("selftest: %d of %d" % (good, len(CHECKS)))
    if "--numbers" in sys.argv:
        for key, v in numbers().items():
            print(key, v)
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
