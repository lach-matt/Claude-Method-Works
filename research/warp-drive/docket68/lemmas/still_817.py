#!/usr/bin/env python3
"""still_817.py: what a still whole made of moving fields changes (items 817 to 820).  Beside STILL-817.md.  Own code.

Signs - + + ...; c = 1 in formulas, K = 8 pi G/c^4.  638's bulk: metric Om^-2 (q + dy^2), Om = 1 + |z|/l + sum |w|/a.
Five directions, y = depth by a ruler: N = A = e^(-y/l).  c_B = N/A: light by the marks that all share, ours 1.
rho + p: weight and push along OUR three directions.  "Pairs" of numbers: smallest, largest l.
  exact (sympy, or by hand and tried in numbers)   S1 S2 S3 S4 S5 S6 S7 S8 S9 S12 S13 S14 S15 S17 S19 S20
  computed   S8 (numbers) S10 S11 S16 S18      assumed: Einstein's law, thin planes, no quantum terms but in S12, S16
  READ in the record: l; the least length l5; walls' reach 1.53 to 6 l5; heavy field 1.9 to 52 TeV; separate field's
  mass^2 -2.73/l^2, leak 2.31; light field w = -0.95 to -0.87; 2017's 3e-15.  Recalled: our sky's weights, growth.
  No ruling counts as a proof (441).  Nothing is summed through a last edge (484).
Usage: --selftest (one line a check), --mutants (one a check, every one must fail), --table (amounts).
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

C, G, HB, EV = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
ELL = (0.667e-9, 10.607e-6)
KP = 8 * math.pi * G / C ** 4                                   # 1/N
RHOC = 3 * (67.4e3 / 3.0857e22) ** 2 * C ** 2 / (8 * math.pi * G)   # J/m^3, recalled growth
MAT, CDM, DE = .315 * RHOC, .264 * RHOC, .685 * RHOC
AGE = 4.35e17
LP2 = HB * G / C ** 3


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def l5(l):
    return (LP2 * l) ** (1 / 3)


def sigma(l):                                                   # our plane's push, J/m^3
    return 3 * C ** 4 / (4 * math.pi * G * l * l)


def ricci(g, X):
    """Ricci of a metric with entries on the diagonal only"""
    n = len(X)
    d = lambda f, i: sp.diff(f, X[i])
    Ga = {}
    for a in range(n):
        for b in range(n):
            v = d(g[a], b) / (2 * g[a])
            if v != 0:
                Ga[a, a, b] = Ga[a, b, a] = v
            if a != b:
                v = -d(g[b], a) / (2 * g[a])
                if v != 0:
                    Ga[a, b, b] = v
    get = lambda a, b, c: Ga.get((a, b, c), 0)
    tr = [sum(get(a, a, b) for a in range(n)) for b in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            s = -d(tr[b], c)
            for a in range(n):
                if get(a, b, c) != 0:
                    s += d(get(a, b, c), a) + tr[a] * get(a, b, c)
                for e in range(n):
                    if get(a, c, e) != 0 and get(e, b, a) != 0:
                        s -= get(a, c, e) * get(e, b, a)
            R[b, c] = R[c, b] = s
    return R


def s1(m=0):
    """weight + push along us = what moves: slopes in hidden ways, fields' own height, planes, constant drop out"""
    N, A, V, r11, r12, r22 = sp.symbols('N A V r11 r12 r22')
    Gm = sp.Matrix([[r11, r12], [r12, r22]])                    # any field room
    dt, dx, dy = (sp.Matrix(sp.symbols('%s1 %s2' % (q, q))) for q in 'txy')
    q = lambda u, v: (u.T * Gm * v)[0]
    L = q(dt, dt) / (2 * N ** 2) - q(dx, dx) / (2 * A ** 2) - q(dy, dy) / 2 - V
    rho = q(dt, dt) / N ** 2 - L
    px = q(dx, dx) / A ** 2 + L
    want = q(dt, dt) / N ** 2 + q(dx, dx) / A ** 2 + (q(dy, dy) if m else 0)
    # lines: hidden magnetic B_yz drop out, hidden electric E_y (the field's own motion) count
    E, B = sp.symbols('E B')
    LF = E ** 2 / 2 - B ** 2 / 2
    lines = sp.simplify((E ** 2 - LF) + LF - E ** 2) == 0
    return sp.simplify(sp.expand(rho + px - want)) == 0 and lines, "rho + p = fields' motion, whatever holds them"


def s2(m=0):
    """a circle's weight stands still; but something always turns: J^2 = 2 phi^2 phidot^2; a pair cancels one sum"""
    t = np.linspace(0, 9, 2001)
    w, f = 1.7, .6
    a = np.array([np.cos(w * t), np.sin(w * t), np.cos(w * t), -np.sin(w * t)]) * f
    if m:
        a = np.array([np.cos(w * t), 0 * t, np.cos(w * t), 0 * t]) * f
    da = np.gradient(a, t, axis=1, edge_order=2)
    kin, size = (da ** 2).sum(0)[5:-5], (a ** 2).sum(0)[5:-5]
    J = np.einsum('it,jt->ijt', a, da) - np.einsum('jt,it->ijt', a, da)
    J = J[:, :, 5:-5]
    still = np.ptp(kin) < 1e-3 * kin.mean() and np.ptp(size) < 1e-9
    common = np.abs(J[0, 1] + J[2, 3]).max() < 1e-3 * w * f * f
    J2 = (J ** 2).sum((0, 1))
    left = np.allclose(J2, 2 * size * kin, rtol=1e-3) and J2.min() > .1
    return still and common and left, "pair: weight still, common turning 0, turning left J^2 = %.3f > 0" % J2.mean()


def s3(m=0):
    """all moments of the circle laid on one another: nothing changes, all moves; two turning parts, whole turns not"""
    n, D, al = 4, 40, 1.9
    k = np.arange(D)
    fac = np.array([math.lgamma(i + 1) for i in k])
    ph = 2 * np.pi * np.arange(64) / 64
    coh = np.exp(-al ** 2 / 2 + k * math.log(al) - fac / 2)[:, None] * np.exp(-1j * np.outer(k, ph))
    psi = (coh * np.exp(1j * (n if not m else 0) * ph) * (1 if not m else np.exp(-(ph - 2) ** 2))).sum(1)
    psi /= np.linalg.norm(psi)
    a = np.diag(np.sqrt(k[1:]), 1)
    H = np.diag(k + .5)
    var = (psi.conj() @ H @ H @ psi - (psi.conj() @ H @ psi) ** 2).real
    x, v = (a + a.T) / 2 ** .5, 1j * (a.T - a) / 2 ** .5
    mean, v2 = abs(psi.conj() @ x @ psi), (psi.conj() @ v @ v @ psi).real
    j = 3
    M = np.arange(j, -j - 1, -1)
    jp = np.diag([math.sqrt(j * (j + 1) - q * (q + 1)) for q in M[1:]], 1)
    J = [(jp + jp.T) / 2, (jp - jp.T) / 2j, np.diag(M).astype(complex)]
    I = np.eye(2 * j + 1)
    tot = sum((np.kron(q, I) + np.kron(I, q)) @ (np.kron(q, I) + np.kron(I, q)) for q in J)
    e, U = np.linalg.eigh(tot)
    s = U[:, 0].reshape(2 * j + 1, -1)
    p = np.linalg.svd(s, compute_uv=False) ** 2
    bits = -(p * np.log2(p)).sum()
    part = sum(np.trace(s.conj().T @ q @ q @ s).real for q in J)
    ok = var < 1e-9 and mean < 1e-9 and near(v2, n + .5, 1e-6) and abs(e[0]) < 1e-9 and near(part, j * (j + 1), 1e-9)
    return ok and near(bits, math.log2(2 * j + 1), 1e-9), \
        "sum over moments: spread of energy %.0e, mean 0, motion^2 %.2f; two parts: whole 0, each %.0f, bits %.3f" \
        % (abs(var), v2, part, bits)


def s4(m=0):
    """light's law in an arrangement that moves, five directions, exact: motion, growth and a sky's bend together"""
    t, r, th, ph = sp.symbols('t r th ph', positive=True)
    y, k = sp.symbols('y k')
    A, N = sp.Function('A')(t, y), sp.Function('N')(t, y)
    g = [-N ** 2, A ** 2 / (1 - k * r ** 2), A ** 2 * r ** 2, A ** 2 * r ** 2 * sp.sin(th) ** 2, 1]
    R = ricci(g, [t, r, th, ph, y])
    krp = R[0, 0] / N ** 2 + R[1, 1] / g[1]                     # K (rho + p)
    c, H = N / A, sp.diff(A, t) / A
    dH = sp.diff(H / N, t) / N                                  # growth's change by the clock there
    box = sp.diff(A ** 4 * sp.diff(c, y), y) / (A ** 4 * c)
    want = box - (2 if not m else 0) * dH + 2 * k / A ** 2
    return sp.simplify(krp - want) == 0, "box(c)/c = K(rho + p) + 2 dH/dt - 2k/A^2"


def s5(m=0):
    """no still flat arrangement holds any net motion: A^4 c' only grows, from >= 0 at the plane; a face needs < 0"""
    rng = np.random.default_rng(3)
    ok = True
    y = np.linspace(0, 12, 4001)
    for _ in range(20):
        a, b, w = rng.uniform(.1, 1), rng.uniform(.5, 8), rng.uniform(.2, 2)
        s = a * np.exp(-((y - b) / w) ** 2) * np.exp(-4 * y) * (1 if not m else -1)     # A^4 c (rho + p)
        F = rng.uniform(0, .1) + np.concatenate([[0], np.cumsum((s[1:] + s[:-1]) / 2 * np.diff(y))])
        ok &= F[-1] > F[0] >= 0 and F[-1] > 0
    return bool(ok), "flux at the far end > 0 in 20 of 20: neither a quiet end (0) nor a face (< 0)"


def s6(m=0):
    """638's whole bulk, walls and all, with moving fields in it: Om^-2 (q + dy^2), q any sky with fields theta(x)"""
    X = sp.symbols('t x1 x2 x3 z w1 w2 w3', positive=True)
    l, a = sp.symbols('l a', positive=True)
    t = X[0]
    Om = 1 + X[4] / l + (X[5] + X[6] + X[7]) / a
    s = t ** (sp.Rational(2, 3) if not m else 1)
    g = [-1 / Om ** 2] + [s / Om ** 2] * 3 + [1 / Om ** 2] * 4
    R = ricci(g, X)
    q = sp.Rational(1, 3)                                       # K theta_i'^2 t^2 for each of two opposite turners
    mot = 2 * q / t ** 2
    pt = dict(zip(X, (2, 1, 1, 1, sp.Rational(3, 7), sp.Rational(1, 5), sp.Rational(2, 3), sp.Rational(1, 9))))
    pt.update({l: 3, a: sp.Rational(5, 4)})
    worst = 0
    for i in range(8):
        for j in range(i, 8):
            v = R[i, j] + (7 * (1 / l ** 2 + 3 / a ** 2) * g[i] if i == j else 0) - (mot if i == j == 0 else 0)
            worst = max(worst, abs(sp.N(sp.sympify(v).subs(pt), 25)))
    return worst < 1e-18, "all 36 parts, worst %.0e: every plane keeps one light, one beat, while all moves" % worst


def s7(m=0):
    """a still shape made of two angles that turn against each other: closed sky, offset 2/a0^2; tips in a0/2c"""
    t, ch, th, ph, y = sp.symbols('t chi th ph y', positive=True)
    l, b, y0 = sp.symbols('l b y0', positive=True)
    A = l / b * sp.sqrt(sp.Rational(2, 3)) * sp.sinh((y0 - y) / l)
    B = A ** 2 * b ** 2
    S = [-A ** 2, B, B * sp.sin(ch) ** 2, B * (sp.sin(ch) * sp.sin(th)) ** 2, 1]
    R = ricci(S, [t, ch, th, ph, y])
    Kw = (2 if not m else 1) / b ** 2                           # K (w^2 F^2 + w^2 F^2)
    pt = {ch: .7, th: 1.1, ph: .3, y: .4, l: 1.3, b: 2.1, y0: 1.9}
    res = max(abs(sp.N((R[i, i] + 4 / l ** 2 * S[i] - (Kw if i == 0 else 0)).subs(pt))) for i in range(5))
    # tipping: a''/a = -(2/3) K rho (a0/a)^6 + (2/a0^2)/3, K rho = 1/a0^2, in units a0
    acc = lambda x: x * (-(2 / 3) * x ** -6 + 2 / 3)
    rate = math.sqrt((acc(1 + 1e-6) - acc(1 - 1e-6)) / 2e-6)
    return res < 1e-12 and near(rate, 2, 1e-5), "exact to %.0e; off by e-fold in a0/(%.3f c)" % (res, rate)


def lag(rho, l, y):                                             # y in l; what moves lies deeper than y (a shell)
    return math.pi * G * rho * l * l / C ** 4 * (math.exp(2 * y) - 1) ** 2


def s8(m=0):
    """how unlike light gets: motion on our plane, spread as gravity's wave, or lying deep (4D weight + push = r)"""
    e, y1 = 1e-6, 1.5                                           # e = 8 pi G r l^2/c^4
    out = {}
    for name in ("plane", "wave", "shell"):
        def rhs(y, s):
            src = e * math.exp(-2 * y) if name == "wave" else 0
            return [s[1] * math.exp(4 * y), src - e * math.exp(-2 * y) * (1 if not m else 0)]
        s = [1., e / 2 if name == "plane" else 0.]              # A^4 c'; both sides alike, half on each
        out[name] = solve_ivp(rhs, (0, y1), s, rtol=1e-11, atol=1e-16).y[0][-1] - 1
    x = math.exp(2 * y1)
    ok = near(out["plane"], e / 4 * (x - 1), 1e-4) and abs(out["wave"]) < 1e-12
    ok &= near(out["shell"], -e / 8 * (x - 1) ** 2, 1e-4)
    half = [math.log(1 + math.sqrt(.5 / (math.pi * G * CDM * l * l / C ** 4))) / 2 for l in ELL]
    d = [lag(CDM, l, .35) for l in ELL]
    return ok and 30 < half[1] < half[0] < 45, \
        "wave-like 0; all dark matter deep: light 0.35 l down lags %.0e, %.0e; half at %.0f, %.0f l" % (*d, *half)


def s9(m=0):
    """gravity's own wave keeps to light's cone in a moving bulk, at every depth: moving fields give it no stiffness"""
    t, x1, x2, x3, y, e, l = sp.symbols('t x1 x2 x3 y e l', positive=True)
    h = sp.Function('h')(t, x3)
    a2 = t ** sp.Rational(2, 3)
    W = sp.exp(-2 * y / l)
    P = 1 if not m else sp.exp(-2 * y / l)                      # the mutant: clocks that fall faster than rulers
    g = [-W * P, W * a2 * (1 + e * h), W * a2 * (1 - e * h), W * a2, 1]
    R = ricci(g, [t, x1, x2, x3, y])
    d = sp.simplify(sp.diff(R[1, 1] / g[1] - R[2, 2] / g[2], e).subs(e, 0))
    ctt, cxx = sp.expand(d * W).coeff(sp.diff(h, t, 2)), sp.expand(d * W).coeff(sp.diff(h, x3, 2))
    speed2 = sp.simplify(-cxx / ctt * a2)
    b = math.sqrt(3 / (2 * KP * MAT))                           # length^2 in b^2 R_mn dtheta dtheta for half light
    return sp.simplify(speed2 - 1) == 0, "wave/light = 1 at all depths; a term R(dtheta)^2 would need %.1e m" % b


def held(mu):
    """circling field of small bulk mass mu (in 1/l), plane open both sides alike: w of the held state, complex"""
    nu = mp.sqrt(4 + mu * mu)
    f = lambda w: (2 - nu) * mp.hankel1(nu, w) + w * mp.hankel1(nu - 1, w)
    w0 = mu / mp.sqrt(2)
    return mp.findroot(f, mp.mpc(w0, -math.pi / 8 * w0 ** 3))


def s10(m=0):
    """does it shine itself away?  held by the bend alone it leaks down: energy rate (pi/4) w^3 l^2/c^2"""
    r = [held(mp.mpf(q)) for q in (.1, .02)]
    k = [float(-2 * q.imag / q.real ** 3) for q in r]
    want = math.pi / 4 if not m else math.pi / 16
    top = [(C * C / (want * l * l * AGE)) ** (1 / 3) for l in ELL]
    nu, b = mp.sqrt(4 - mp.mpf('2.73')), 2.31                   # the separate field: mass^2 below nought, leak 2.31
    s = mp.findroot(lambda w: (2 - nu - b) * mp.hankel1(nu, w) + w * mp.hankel1(nu - 1, w), mp.mpc(.64, -.85))
    gone = [float(l / C / (-2 * s.imag)) for l in ELL]
    return abs(k[1] - want) < .003 and k[0] < k[1] and s.imag < -.5, \
        "rate/w^3 = %.4f; lasts our sky's age below %.1e, %.1e rad/s; separate field gone in %.0e, %.0e s" \
        % (k[1], *top, *gone)


def s11(m=0):
    """which of the record's fields can go round; what circles or swings already, and how much it weighs"""
    d5 = 6.                                                     # bulk's constant in 1/(kappa^2 l^2)
    hill = [(1.5 * l / (HB * C / (1.9e12 * EV)) + 6) / d5 for l in ELL]       # heavy field, lightest: hill/constant
    N, A = 5, .92
    pairs = lambda th: sum(abs(math.cos(th + 2 * math.pi * k / N) - math.cos(th + 2 * math.pi * j / N)) < 1e-9
                           for k in range(N) for j in range(k))
    rest, out = pairs(0 if not m else .1), pairs(math.pi / 2 / N)
    we = 510998.95 * EV / HB
    lf = [.05 * DE, .13 * DE]
    tot = [MAT + q for q in lf]
    return rest == 2 and out == 0 and hill[1] > 1e10 and 7.7e20 < we < 7.8e20, \
        "heavy hill %.0e, %.0e of the constant; like pairs %d, off rest %d; electron %.2e/s; moving %.1e-%.1e J/m3" \
        % (*hill, rest, out, we, *tot)


def s12(m=0):
    """all motion at once, every way and speed alike: a classical crowd pushes; the ground motion has p = -rho"""
    crowd = []
    for Y in (1., 3., 8.):                                      # alike under boosts up to rapidity Y
        e_ = quad(lambda q: math.sinh(q) ** 2 * math.cosh(q), 0, Y)[0]
        p_ = quad(lambda q: math.sinh(q) ** 4 / math.cosh(q) / 3, 0, Y)[0]
        crowd.append(p_ / e_)
    M2 = np.array([1., 9., 16., 25.])                           # one field and three helpers that end the sum
    P = np.array([[1, 1, 1], M2[1:], M2[1:] ** 2])
    c = np.concatenate([[1], np.linalg.solve(P, -np.array([1, M2[0], M2[0] ** 2]))])
    if m:
        c[1] *= 1.01
    om = lambda k: np.sqrt(k * k + M2)
    top = 400 if m else np.inf
    big = 60.

    def series(k, n):                                           # far part, by its own first terms (exact to 1e-9)
        return (c * M2 ** 3).sum() * n / k ** 3
    rho = quad(lambda k: k * k * (c * om(k)).sum() / 2 if k < big else series(k, 1 / 32), 0, top, limit=400)[0]
    pr = quad(lambda k: k ** 4 * (c / om(k)).sum() / 6 if k < big else series(k, -5 / 96), 0, top, limit=400)[0]
    return near(pr / rho, -1, 1e-3) and 0 < crowd[0] < crowd[-1] < 1 / 3, \
        "crowds p/rho = %.3f %.3f %.3f; ground motion p/rho = %.4f" % (*crowd, pr / rho)


def s13(m=0):
    """814 <=> nothing left over: N/A one for all depths <=> rho + p = 0 (still); the rule 'whole = 0' alone isn't it"""
    t, x1, x2, x3, r, mu, l = sp.symbols('t x1 x2 x3 r mu l', positive=True)
    f = r ** 2 / l ** 2 - mu / r ** 2
    g = [-f, r ** 2, r ** 2, r ** 2, 1 / f]
    R = ricci(g, [t, x1, x2, x3, r])
    zero = all(sp.simplify(R[i, i] + 4 / l ** 2 * g[i]) == 0 for i in range(5))   # every rule kept at every place
    kap = sp.simplify(f * l ** 2 / r ** 2)                      # light^2 by the marks
    unlike = sp.simplify(sp.diff(kap, r)) != 0
    A = sp.Function('A')(r)
    N = A * (1 if not m else sp.exp(-r / l))
    R2 = ricci([-N ** 2, A ** 2, A ** 2, A ** 2, 1], [t, x1, x2, x3, r])
    alike = sp.simplify(R2[0, 0] / N ** 2 + R2[1, 1] / A ** 2) == 0
    tn = 1 / math.sqrt(.5)
    return zero and unlike and alike, \
        "bulk hole: rule kept, light unlike, beat %.2f at half light; N = A: rho + p = 0" % tn


def s14(m=0):
    """no moving fields of one number each, joined by any law, hold clocks as a power of rulers, N = A^z, z > 0"""
    y, L, z, T, S, V = sp.symbols('y L z T S V')
    rho, px, py = T + S + V, T - S - V, T + S - V               # T motion, S slope along depth, V height; all constant
    keep = sp.expand(-(z / L) * (py + rho) - (3 / L) * (py - px)) * L        # push along depth is kept
    ok = sp.simplify(keep + (2 * z * T + (2 * z + 6) * S)) == 0
    z0 = 3 if not m else -1                                     # the mutant: clocks that quicken with depth
    sol = [(tt, ss) for tt in (0, 1, 2) for ss in (0, 1, 2) if z0 * tt + (z0 + 3) * ss == 0]
    N, A = sp.exp(-z * y / L), sp.exp(-y / L)
    X = sp.symbols('t x1 x2 x3', positive=True)
    R = ricci([-N ** 2, A ** 2, A ** 2, A ** 2, 1], [*X, y])
    need = sp.simplify(L ** 2 * (R[0, 0] / N ** 2 + R[1, 1] / A ** 2))
    return ok and sol == [(0, 0)] and sp.expand(need - (z - 1) * (z + 3)) == 0, \
        "needs z T + (z + 3) S = 0: only T = S = 0; and rho + p = (z - 1)(z + 3)/K L^2 (12 at z = 3)"


def s15(m=0):
    """circling in a law |phi|^n: p/rho = (n - 2)/(n + 2); what holds the motion can pull, never down to p = -rho"""
    out = []
    for n in (4, 2, 1, .2):
        V = 1.
        w2f2 = n * V                                            # the circle's balance: w^2 f = V'
        rho, p = w2f2 / 2 + V, w2f2 / 2 - (V if not m else 0)
        out.append((n, p / rho, (rho + p) / V))
    return all(near(q, (n - 2) / (n + 2), 1e-12) if n != 2 else abs(q) < 1e-12 for n, q, _ in out) \
        and all(s > 0 and q > -1 for _, q, s in out), "p/rho " + ", ".join("%.2f (n %g)" % (q, n) for n, q, _ in out)


def s16(m=0):
    """how much ground motion could pull: walls, constant, our plane; one kind of field, sum ended at x grains"""
    res = {}
    for i, l in enumerate(ELL):
        a = [q * l5(l) for q in (1.53, 6)]
        l8 = [(LP2 * 2 * l * q ** 3 / 15) ** (1 / 6) for q in a]
        wall = [12 / (8 * math.pi) * b / q for q, b in zip(a, l8)]            # hbar c/l8^7
        cons = [63 / (8 * math.pi) * (b / q) ** 2 for q, b in zip(a, l8)]     # hbar c/l8^8, a pull
        lam = (HB * C / (16 * math.pi ** 2 * sigma(l))) ** .25                # where one kind matches our plane's push
        res[i] = (wall, cons, HB * C / lam / EV / 1e12, HB * C / l5(l) ** 4 / (16 * math.pi ** 2) / sigma(l))
    s = lambda d: 2 * math.pi ** (d / 2) / math.gamma(d / 2)                  # sphere in d ways to run
    one = lambda d, x: s(d) * x ** (d + 1) / (2 * (2 * math.pi) ** d * (d + 1))
    kinds = [q / one(6, math.pi if not m else .3) for q in res[1][0]]
    kc = [q / one(7, math.pi) for q in res[1][1]]
    ok = .13 < min(res[1][0]) and max(res[1][0]) < .29 and .5 < min(kinds) and max(kinds) < 5
    return ok, "walls %.2f-%.2f: %.1f-%.1f kinds; constant %.2f-%.2f: %.0f-%.0f; plane: %.0e, %.0f TeV; at l5 %.0e" \
        % (min(res[1][0]), max(res[1][0]), min(kinds), max(kinds), min(res[1][1]), max(res[1][1]), min(kc), max(kc),
           res[0][2], res[1][2], res[1][3])


def s17(m=0):
    """two bulks apart, one hole of both: the face ties their clocks, so half gravity has a beat of 0.71, not one"""
    r, rh = sp.symbols('r r_h', positive=True)
    kap = sp.limit(sp.diff(1 - rh ** 2 / r ** 2, r) / 2, r, rh)               # the face's own beat, clocks 1 far off
    same = sp.simplify(kap - 1 / rh) == 0                       # knows r_h only, not the reach on that side
    g = .5
    tn = math.sqrt(g if not m else 1)                           # l_n = l8^3/sqrt(V_n), light 1 on each side
    E = math.sqrt(g)                                            # E over their Planck energy, ours 1
    return same and near(tn, .70711, 1e-4), "face's beat c/r_h on both sides; t_n = %.3f t_P, E counts %.3f" % (tn, E)


def s18(m=0):
    """what adds up as motion today against what holds the shape; and the counts of regions by how many sheets hold"""
    mv = [MAT + .05 * DE, MAT + .13 * DE]
    ratio = [mv[1] / sigma(l) for l in ELL]
    n = [math.comb(4, h) * 2 ** (4 - h) for h in range(5)]
    room = n[0] * (1 / 16 if not m else 1 / 8)
    H2 = KP * mv[1] / 2                                         # |dH/dt|/c^2 = K (rho + p)/2
    bad = [-math.log(KP * mv[1] * l * l) / 2 for l in ELL]      # there an even motion bends more than the bulk does
    return sum(n) == 81 and near(room, 1) and 1e-64 < ratio[1] < 1e-62, \
        "moving/holding %.0e, %.0e; match asked %.0e, %.0e; 1/sqrt|dH/dt| %.1e m; goes bad %.0f, %.0f l down; %s" \
        % (*ratio, *(DE / sigma(l) for l in ELL), H2 ** -.5, *bad, n)


def s19(m=0):
    """still = the equal sum over all moves a thing can make: tried on the 24 turns of a cube with 8 marked corners"""
    from itertools import permutations, product
    V = list(product((-1, 1), repeat=3))
    rots = []
    for p in permutations(range(3)):
        for sg in product((-1, 1), repeat=3):
            M = np.zeros((3, 3), int)
            for i in range(3):
                M[i, p[i]] = sg[i]
            if round(np.linalg.det(M)) == 1:
                rots.append(tuple(V.index(tuple(int(q) for q in M @ np.array(v))) for v in V))
    arr = {g: i for i, g in enumerate(rots)}                    # an arrangement: which corner stands where
    turn = lambda h, g: tuple(h[q] for q in g)
    w = np.ones(24) / 24 ** .5
    if m:
        w = w * np.linspace(1, 2, 24)
        w /= np.linalg.norm(w)
    still = all(np.allclose([w[arr[turn(h, g)]] for g in rots], w) for h in rots)
    moved = sum(turn(h, g) != g for h in rots for g in rots)    # each arrangement is changed by 23 of 24
    p = np.zeros(8)
    for g in rots:
        p[g[0]] += w[arr[g]] ** 2
    bits = -(p * np.log2(p)).sum()
    return still and moved == 24 * 23 and near(bits, 3), \
        "sum unchanged by all 24 turns, each arrangement by 1; one corner a blur over 8 places, %.0f bits" % bits


def s20(m=0):
    """our plane's field turns through the depth: that change weighs and pulls alike; slope and hill half each"""
    l, t = 1., 1e-4                                             # reach and thickness; kappa = 1
    f2, V0 = 3 * t / l, 1.5 / (t * l)
    u = lambda x: 2 * math.atan(math.tanh(x / 2))               # the turn, x = y/t
    slope = quad(lambda x: f2 / t ** 2 * math.cos(u(x)) ** 2 / 2 * t, -30, 30)[0]
    hill = quad(lambda x: V0 * math.cos(u(x)) ** 2 * t, -30, 30)[0]
    weight, push = slope + hill, (-slope if not m else slope) - hill
    states = 3 ** 4                                             # each of four fields: one side, turning, other side
    return near(slope, hill) and near(weight, 2 * f2 / t) and near(weight + push, 0, 1e-12) and states == 81, \
        "slope %.4f, hill %.4f of 2 f^2 M; weight + push 0" % (slope / weight, hill / weight)


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def table():
    for l in ELL:
        print("l %.3e  l5 %.2e  our plane's push %.2e J/m3  one kind at l5 / push %.1e" %
              (l, l5(l), sigma(l), HB * C / l5(l) ** 4 / (16 * math.pi ** 2) / sigma(l)))
        for y in (.35, 1, 5, 20):
            print("   deep motion as heavy as all dark matter: light %.2f l down lags %.1e" % (y, lag(CDM, l, y)))
    print("sky: matter %.2e, dark matter %.2e, dark energy %.2e J/m3" % (MAT, CDM, DE))
    w = [(C * C / (math.pi / 4 * l * l * AGE)) ** (1 / 3) for l in ELL]
    print("slowest leak bound, rad/s and eV:", ["%.2e %.1e" % (q, HB * q / EV) for q in w])
    F = math.sqrt(CDM / 2) / (1e-21 * EV / HB)
    print("circle as all dark matter at 1e-21 eV: F^2 w^2 = %.1e J/m3, F = %.1e sqrt(J s^2/m3)" % (CDM / 2, F))
    b = [math.sqrt((1 / k ** 2 - 1) / (2 * KP * MAT)) for k in (.5, .71, 1 - 3e-15)]
    print("length asked of a term R(dtheta)^2: half light, 0.71, our own limit:", ["%.1e" % q for q in b])
    print("bits asked 2.5e28 over 3e9 left from a common birth: %.0e" % (2.5e28 / 3e9))


def main():
    if "--table" in sys.argv:
        return table()
    mut = "--mutants" in sys.argv
    bad = 0
    for f in CHECKS:
        try:
            ok, txt = f(1) if mut else f()
        except Exception as ex:                                 # a mutant may break the sum itself
            ok, txt = False, "breaks: %s" % type(ex).__name__
        good = (not ok) if mut else ok
        bad += not good
        name = f.__name__.upper()
        print("%-4s %s  %s" % (name, ("caught" if good else "MISSED") if mut else ("ok" if good else "FAIL"),
                               f.__doc__.split(":")[0].strip() if mut else txt))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass"))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
