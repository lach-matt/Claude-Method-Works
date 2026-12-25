#!/usr/bin/env python3
"""check_stir.py -- how much the bounce of row QB stirs light on our plane (item 734).

Run with python3.11 (numpy, scipy, sympy, mpmath).  Units: r_h = 1, c = hbar = 1; eps = r_b/r_h.
READ      the mean shape (BOUNCE-PROOF.md L6, L10; k = 3, Lambda = 0, sharp k): Y = eps^2 g(s), s = sigma T,
          g = 1F1(-1/4, 1/2, -s^2), xi = 1 - Y; the place r_b = 6.6e4 l5, r_h = 1.52e9 l5; S = 2.5e28 ln 2.
COMPUTED  |beta|^2 for light (l >= 1) and for round and tensor waves of the bulk, two ways; the kick's constant C; the
          energy per clock on one side, summed; the divergence of the kick's average in QB's own state.
ASSUMED   light rides the mean shape as a test field; our plane is a slice through the middle; the light starts empty in
          waves of fixed w along z (the freely falling state adds a warm bath, which only raises the numbers).
Usage: check_stir.py [--selftest] [--mutants]
"""
import math
import sys
from functools import lru_cache
import numpy as np
import mpmath as mp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

MUT = set()
G34 = math.gamma(0.75)
CHAT = math.pi / (2 * G34 ** 2)                     # 1/sigma = CHAT eps^4, from Y(0) = eps^2 (L6)
RH, RB = 1.52e9, 6.6e4                              # l5, READ
EPS = RB / RH
S_HOLE = 2.5e28 * math.log(2)
E_HOLE = 1.5 * S_HOLE / (2 * math.pi)               # (3/2) T S, T = 1/(2 pi r_h), in hbar c/r_h


@lru_cache(maxsize=200000)
def g(s):
    """1F1(-1/4, 1/2, -s^2): Kummer's series for s^2 < 30, DLMF 13.7.1 beyond"""
    z = s * s
    if z < 30:
        t = tot = 1.0
        n = 0
        while t > 1e-17 * tot:                      # e^(-z) 1F1(3/4, 1/2, z), all terms positive
            t *= (0.75 + n) * z / ((0.5 + n) * (n + 1))
            tot += t
            n += 1
        return math.exp(-z) * tot
    t = tot = 1.0
    for n in range(12):
        t *= (-0.25 + n) * (0.25 + n) / ((n + 1) * z)
        tot += t
    return math.gamma(0.5) / G34 * z ** 0.25 * tot


def kick_constant():
    """K = l(l+1) int dT/(2 Y^(5/2)) = l(l+1) C/eps, C = CHAT int_0^inf g^(-5/2) ds"""
    p = 2.0 if "wrong_power" in MUT else 2.5
    return CHAT * quad(lambda u: g(math.sinh(u)) ** -p * math.cosh(u), 0, 60, limit=400)[0]


def direct(eps, l, w, kind="light", xe=1e-9):
    """the whole wave equation in u = asinh(s) from the bounce to the horizon, twice (even and odd); the mean shape is
    even, so |beta| = |w c s + c' s'/w|.  light: Psi'' + (w^2 + l(l+1) xi/Y^2) Psi = 0, ' = d/d eta,
    d eta = dT/(2 xi sqrt Y);
    bulk: (r^3 f')' + r^3 (w^2 + l(l+2) xi/Y^2) f = 0"""
    a, e2 = CHAT * eps ** 4, eps * eps
    ue = brentq(lambda u: 1 - e2 * g(math.sinh(u)) - xe, 0, 120, xtol=1e-14)
    L = l * (l + 1) if kind == "light" else l * (l + 2)
    sc = max(1.0, L / eps) if kind == "light" else eps ** -3

    def rhs(u, y):
        Y = e2 * g(math.sinh(u))
        q = math.sqrt(Y)
        dT = a * math.cosh(u)
        he = dT / (2 * (1 - Y) * q)
        m = 1.0 if kind == "light" else q ** 3
        B = m * (w * w * he + L * dT / (2 * q ** 5))
        A = he / m
        return [sc * A * y[1], -B * y[0] / sc, sc * A * y[3], -B * y[2] / sc]
    o = solve_ivp(rhs, (0, ue), [1, 0, 0, 1 / sc], method="DOP853", rtol=1e-10, atol=1e-15).y[:, -1]
    c, cp, s, sp = o[0], sc * o[1], o[2], sc * o[3]
    m = [[w ** .5 * c, w ** .5 * s], [cp / w ** .5, sp / w ** .5]]
    M = np.array(m) @ np.array([[m[1][1], m[0][1]], [m[1][0], m[0][0]]])      # H . J H^-1 J
    al2 = ((M[0, 0] + M[1, 1]) ** 2 + (M[1, 0] - M[0, 1]) ** 2) / 4
    be2 = ((M[0, 0] - M[1, 1]) ** 2 + (M[1, 0] + M[0, 1]) ** 2) / 4
    return be2, al2


def outer(l, w, rs=2e-3, xe=1e-9):
    """the classical inside, r from 0 to the horizon: u1 (even in r, Pi = l(l+1)/r + ..) and u2 (~ eta)"""
    L = l * (l + 1)

    def f(x, y):
        r = math.tanh(x)
        h, q = 1 - r * r, r * r
        return [q * (y[1] + L / r), -w * w * q * (1 + y[0]) - L * h / q * y[0], q * y[3],
                -(w * w * q + L * h / q) * y[2]]
    y0 = [L * rs ** 2 / 2, -L * L * rs / 2, rs ** 3 / 3, 1 - L * rs ** 2 / 6]
    re = math.sqrt(1 - xe)
    a, b, c, d = solve_ivp(f, (math.atanh(rs), math.atanh(re)), y0, method="DOP853", rtol=1e-10, atol=1e-13).y[:, -1]
    return a + 1, b + L / re, c, d


def matched(eps, l, w):
    """small eps: |beta| = |b0 - (K/2) F|; b0 is the r -> -r continuation, with no kick at the middle"""
    a, b, c, d = outer(l, w)
    F = w * c * c + d * d / w
    b0 = w * a * c + b * d / w
    return (b0 - l * (l + 1) * kick_constant() / eps / 2 * F) ** 2, b0 ** 2, w * F


def planck_b2(lam, wh, smax=3e3):
    """the region of the bounce by itself: eta = eps^3 e, w = wh/eps^3, l = lam/eps:
    Psi'' + (wh^2 + lam^2/g^2) Psi = 0"""
    def rhs(s, y):
        q = math.sqrt(g(s))
        he, B = CHAT / (2 * q), CHAT * (wh * wh + (lam / q / q) ** 2) / (2 * q)
        return [he * y[1], -B * y[0], he * y[3], -B * y[2]]

    def ad(s):
        W = lambda t: math.sqrt(wh * wh + (lam / g(t)) ** 2)
        h = 1e-4 * s
        return W(s), (W(s + h) - W(s - h)) / (2 * h) * 2 * math.sqrt(g(s)) / CHAT
    s = 8.0
    while s < smax and ad(s)[1] ** 2 / ad(s)[0] ** 4 > 4e-5:
        s *= 1.3
    y = solve_ivp(rhs, (0, s), [1, 0, 0, 1], method="DOP853", rtol=1e-8, atol=1e-10).y[:, -1]
    W, Wp = ad(s)
    c, s_ = y[0], y[2]
    cp, sp = y[1] + Wp / (2 * W) * c, y[3] + Wp / (2 * W) * s_
    return (W * c * s_ + cp * sp / W) ** 2


def planck_sum(nl=12, nw=13, lmax=7.0, wmax=12.0):
    """I = (2/pi) int lam d lam int wh d wh |beta|^2: energy per clock on one side = I eps^-8 (hbar c/r_h)"""
    x, a = np.polynomial.legendre.leggauss(nl)
    y, b = np.polynomial.legendre.leggauss(nw)
    tot = tail = 0.0
    for xi_, ai in zip(x, a):
        lam = lmax * ((xi_ + 1) / 2) ** 2
        jl = lmax * (xi_ + 1) / 2
        for yj, bj in zip(y, b):
            wh = wmax * ((yj + 1) / 2) ** 2
            t = ai * bj * jl * wmax * (yj + 1) / 2 * lam * wh * planck_b2(lam, wh)
            tot += t
            tail += t if (lam > lmax / 2 or wh > wmax / 2) else 0.0
    return 2 / math.pi * tot, 2 / math.pi * tail


def fscale(x):
    """w F for w >> l, as a function of x = w/(l(l+1))^(3/2)"""
    r1 = 1e-3
    f = lambda r, y: [r * r * y[1], -(x * x * r * r + 1 / (r * r)) * y[0]]
    W = lambda r: math.sqrt(x * x + r ** -4)
    ad = lambda r: 2 * r ** -5 / W(r) / (r * r)
    r = 0.5
    while abs(ad(r)) / W(r) ** 2 > 1e-3 and r < 1e3:
        r *= 1.2
    p, q = solve_ivp(f, (r1, r), [r1 ** 3 / 3, 1.0], method="DOP853", rtol=1e-9, atol=1e-14).y[:, -1]
    w = W(r)
    q += -ad(r) / (2 * w) * p
    return x * (w * p * p + q * q / w)


def harsh_sum(eps, omax, lcap=10 ** 9):
    """only waves whose energy on the spot at the bounce, sqrt(w^2 eps^2 + l(l+1)/eps^2), is under omax; b0 dropped"""
    xs = np.logspace(-2, 3, 26)
    f2 = np.array([fscale(x) ** 2 for x in xs])
    C, tot, l = kick_constant(), 0.0, 1
    while l * (l + 1) / eps ** 2 < omax ** 2 and l <= lcap:
        L = l * (l + 1)
        wm = math.sqrt(omax ** 2 - L / eps ** 2) / eps
        lo, hi = math.log(max(l, 1e-2 * L ** 1.5) / L ** 1.5), math.log(wm / L ** 1.5)
        t = np.linspace(lo, hi, 400)
        v = np.interp(t, np.log(xs), f2, right=1.0)
        tot += (2 * l + 1) * L * L * float(np.sum((v[1:] + v[:-1]) / 2 * np.diff(t)))
        l += 1
    return C * C / (4 * math.pi * eps * eps) * tot, l - 1


def readme_only(eps, wmax=3.0):
    """l = 1 alone, w r_h from 0.1 to 3: (1/pi)(2l + 1) int w |beta|^2 dw"""
    t = np.linspace(math.log(0.1), math.log(wmax), 25)
    v = [math.exp(2 * x) * matched(eps, 1, math.exp(x))[0] for x in t]
    return 3 / math.pi * float(np.sum((np.array(v[1:]) + np.array(v[:-1])) / 2 * np.diff(t)))


def cut_average(ymin, T=0.0, p=2.5):
    """<Y^-p> in QB's state, cut off at |y| > ymin (sigma = 1): int |y|^(-p/2) exp(-(y + T)^2) dy / sqrt(pi)"""
    f = lambda v: math.exp(v * (1 - p / 2)) * (math.exp(-(math.exp(v) + T) ** 2) + math.exp(-(math.exp(v) - T) ** 2))
    return quad(f, math.log(ymin), 3, limit=400)[0] / math.sqrt(math.pi)


def equation_check():
    """sympy: with ds^2 = h(-d eta^2 + dz^2) + Y dOmega_2^2, both kinds of light give
    Psi'' + (w^2 + l(l+1) h/Y) Psi = 0"""
    import sympy as sp
    e, z, w, L = sp.symbols("eta z w L", positive=True)
    h, Y, P = sp.Function("h")(e), sp.Function("Y")(e), sp.Function("P")(e)
    # odd kind: sqrt(-g) = h Y, so g^ee g^ang sqrt(-g) = 1 and L (g^ang)^2 sqrt(-g) = L h/Y
    kin = sp.simplify(h * Y / (h * Y))
    odd = sp.expand(sp.diff(kin * sp.diff(P, e), e) + w ** 2 * kin * P + L * h * Y / Y ** 2 * P)
    # even kind: Phi = (Y/h) F_ez; Maxwell gives A_z = Phi'/L, A_e = d_z Phi/L up to a sign; F_ez = h Phi/Y closes it
    Ph = P * sp.exp(sp.I * w * z)
    F = -(sp.diff(Ph, e, 2) - sp.diff(Ph, z, 2)) / L
    even = sp.expand(sp.simplify((F - h * Ph / Y) * sp.exp(-sp.I * w * z) * (-L)))
    want = sp.diff(P, e, 2) + (w ** 2 + L * h / Y) * P
    return sp.simplify(odd - want) == 0 and sp.simplify(even - want) == 0


def checks(full=False):
    out = []
    ck = lambda n, ok, v="": out.append((n, bool(ok), v))
    ck("E1 both kinds of light, one equation (sympy)", equation_check())
    with mp.workdps(30):
        ref = [float(mp.hyp1f1(-mp.mpf(1) / 4, mp.mpf(1) / 2, -mp.mpf(s) ** 2)) for s in (0.3, 2, 5.4, 5.5, 40)]
    ck("E2 g against mpmath", max(abs(g(s) / r - 1) for s, r in zip((0.3, 2, 5.4, 5.5, 40), ref)) < 1e-9)
    C = kick_constant()
    ck("E3 C = 2.4717", abs(C - 2.47172) < 1e-4, "%.5f" % C)
    d = {(e, l, w): direct(e, l, w) for e in (0.5, 0.05) for l in (1, 2, 3) for w in (0.3, 1.0, 3.0)}
    ck("E4 |alpha|^2 - |beta|^2 = 1", max(abs(a - b - 1) / (1 + b) for b, a in d.values()) < 1e-6)
    m = max(abs(matched(0.05, l, w)[0] / d[0.05, l, w][0] - 1) for l in (1, 2, 3) for w in (0.3, 1.0, 3.0))
    ck("E5 the two ways agree at eps = 0.05", m < 0.02, "%.4f" % m)
    r = matched(1e-4, 1, 1.0)[0] / matched(1e-3, 1, 1.0)[0]
    ck("E6 |beta|^2 goes as r_b^-2", abs(r - 100) < 1, "%.2f" % r)
    b = matched(EPS, 1, 1.0)[0]
    ck("E7 l = 1, w = 1 at the record's place: 5e8", 4.5e8 < b < 5.5e8, "%.3g" % b)
    s = [direct(e, 0, 1.0, "bulk")[0] for e in (0.1, 0.03, 0.01)]
    ck("E8 a round bulk wave grows as a logarithm only", s[2] < 20 and s[2] / s[0] < 10, str([round(x, 2) for x in s]))
    c1 = cut_average(1e-8) / cut_average(1e-7)
    ck("E9 <Y^-5/2> has no limit: 10^(1/4) a decade", abs(c1 - 10 ** 0.25) < 0.02, "%.4f" % c1)
    lam, wh = math.sqrt(110) * 0.1, 0.5
    pb, db = planck_b2(lam, wh), direct(0.1, 10, wh / 0.1 ** 3)[0]
    ck("E11 the bounce's own region against the whole equation (l = 10, eps = 0.1)", abs(pb / db - 1) < 0.1,
       "%.4g %.4g" % (pb, db))
    ck("E12 the scaled F against the whole one (l = 3, w = 60)",
       abs(fscale(60 / 12 ** 1.5) / matched(EPS, 3, 60.0)[2] - 1) < 0.05,
       "%.4f %.4f" % (fscale(60 / 12 ** 1.5), matched(EPS, 3, 60.0)[2]))
    ck("E10 <Y^-3/2> has one", abs(cut_average(1e-12, p=1.5) / cut_average(1e-11, p=1.5) - 1) < 0.01)
    return out


def selftest():
    MUT.clear()
    o = checks()
    for n, ok, v in o:
        print("  %-4s %s %s" % ("ok" if ok else "FAIL", n, v))
    return all(x[1] for x in o)


def mutants():
    n = 0
    for m in ("wrong_power",):
        MUT.add(m)
        bad = [x[0] for x in checks() if not x[1]]
        MUT.clear()
        print("  mutant %s: %s" % (m, "caught by " + "; ".join(x.split()[0] for x in bad) if bad else "NOT CAUGHT"))
        n += "E5 the two ways agree at eps = 0.05" in bad
    global CHAT
    keep, CHAT = CHAT, CHAT * 1.2                    # the clock's rate off: not the classical inside
    bad = [x[0] for x in checks() if not x[1]]
    CHAT = keep
    print("  mutant clock_rate: %s" % ("caught by " + "; ".join(x.split()[0] for x in bad) if bad else "NOT CAUGHT"))
    return n + ("E5 the two ways agree at eps = 0.05" in bad) == 2


def report():
    print("C = %.5f; eps at the record's place = %.4g; the hole = %.3g hbar c/r_h" % (kick_constant(), EPS, E_HOLE))
    ws = (0.3, 1.0, 3.0, 10.0)
    for e in (0.5, 0.2, 0.05):
        for l in (1, 2, 3):
            print("light direct  eps %-8g l %d " % (e, l), ["%.3g" % direct(e, l, w)[0] for w in ws])
    for e in (1e-2, 1e-3, EPS):
        for l in (1, 2, 3):
            print("light matched eps %-8.3g l %d " % (e, l), ["%.3g" % matched(e, l, w)[0] for w in ws])
    for l in (1, 2, 3):
        print("no kick at the middle (r -> -r)  l %d " % l, ["%.3g" % matched(EPS, l, w)[1] for w in ws],
              " w F", ["%.3f" % matched(EPS, l, w)[2] for w in ws])
    for l in (0, 2):
        for e in (0.1, 1e-3, EPS):
            print("bulk l %d eps %-8.3g" % (l, e), ["%.3g" % direct(e, l, w, "bulk")[0] for w in ws])
    r = readme_only(EPS)
    print("l = 1, w from 0.1 to 3: %.3g hbar c/r_h a clock; the hole's energy after %.3g clocks" % (r, E_HOLE / r))
    q = matched(EPS, 1, 1.0)[0]
    print("a state of light alike on both sides: %.3g quanta in each wave (l = 1, w = 1), on each side" % (
        (math.sqrt(1 + q) - 1) / 2))
    t = np.linspace(math.log(0.1), math.log(3), 25)
    v = np.array([math.exp(2 * x) * matched(EPS, 1, math.exp(x))[1] for x in t])
    k0 = 3 / math.pi * float(np.sum((v[1:] + v[:-1]) / 2 * np.diff(t)))
    print("no kick at the middle, l = 1, w to 3: %.3g a clock, %.3g holes over 2.1e28 clocks" % (
        k0, k0 * 2.1e28 / E_HOLE),
          " b0^2 at w = 10, 30, 100, 300:", ["%.3g" % matched(EPS, 1, w)[1] for w in (10., 30., 100., 300.)])
    h, lm = harsh_sum(EPS, 1e-3 * RH)
    print("harsh count (l to %d): %.3g a clock; the hole's energy after %.3g clocks" % (lm, h, E_HOLE / h))
    I, tail = planck_sum()
    print("everything: I = %.4g (outer half of the box %.2g), a clock %.3g = %.3g holes" % (
        I, tail, I * EPS ** -8, I * EPS ** -8 / E_HOLE))
    print("cut average of Y^-5/2, cut 1e-2 .. 1e-10:", ["%.3g" % cut_average(10.0 ** -k) for k in (2, 4, 6, 8, 10)])


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report()
