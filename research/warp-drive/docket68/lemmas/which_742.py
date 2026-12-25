#!/usr/bin/env python3
"""which_742.py -- item 742: is the corridor the bounce or the one face?  The page is WHICH-742.md.

Shapes: ds2 = -f dt2 + dx2/f + R2 dOmega_3 (five dimensions).  Units: the mouth's radius r_h = 1, a clock = r_h/c, the
pull's mass = 1.  w = least sphere / mouth.  k = the pull at the face, r_h kappa/c2.  y = R2 - 1.  E = the README's
energy = 4.14e27 hbar c/r_h for N = 2.5e28 bits, whatever l is.  T = clocks of a write.
  BB:   f = y/(1+y), R2 = x2 + w2.     TF, QB: the same f by R, another g_RR.     COLD: f = y3/((1+y)(1+y2)), new here.
Checks: W1 the family.  W2 QB's own mean shape, pushed out.  W3 what ordinary energy makes.  W4 which w a quantum law
gives.  W5 the glow.  W6 a little too wide.  W7 cold faces and an inside.  W8 what is stirred up.  W9 the README's own
light turned back.  W10 the leap's own lump.  W11 the price and who can pay it.  W12 whole, and then let go.  W13 edges.
W14 the weight.  W15 Wall's rule.  W16 two faces that merge in time.  W17 the README's energy at a fixed size.  W18 the
guess's surface.  W19 the map.  W20 what kind of holder is alike for every README.
COMPUTED HERE: all of these, with own code.  No script of the record is imported.
READ in the record: the glow's power per clock, 6.4e-29 E (FACE-END-726); QB's closed form (BOUNCE-PROOF, L6); natural
x_b from 0.27 to 1 (L13); the writes in clocks (725, 726); N; that light on our plane sees the hill f l(l+1)/R2 (734).
ASSUMED: round; the shape stands still but for W16, W17; position n's sky is empty and cold; field theory holds near a
face; the README goes as light along the line (734's picture B).
Run: python3 which_742.py [--selftest | --mutants]                       (some 20 s each; numpy, scipy, sympy)
"""
import functools
import math
import sys

import numpy as np
import sympy as sp
from mpmath import mp, mpf
from scipy.optimize import brentq
from scipy.special import gamma, hyp1f1

mp.dps = 80
N, LN2 = 2.5e28, math.log(2)
E = 1.5 * N * LN2 / (2 * math.pi)                                                   # in hbar c/r_h
RL5 = (4 * N * LN2 / (2 * math.pi ** 2)) ** (1 / 3)                                 # the mouth in smallest lengths
LAM = 6.4e-29                                                         # READ: glow of one clock over E, at k = 1
WRITES = {"charges, large l": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
X, B2 = sp.symbols("x b2", real=True)


def shape(kind, w2=None):
    y = X ** 2 - B2 if w2 is None else X ** 2 - (1 - w2)
    f = y / (1 + y)
    return (f if kind == "BB" else f * y ** 2 / (1 + y ** 2)), sp.sqrt(1 + y)


def w1(mut=False):
    w = sp.symbols("w", positive=True); b = sp.sqrt(1 - w ** 2); out = []
    f, R = shape("BB", w ** 2)
    out.append(sp.simplify(sp.diff(f, X).subs(X, b) / 2 - b) == 0)                  # k = sqrt(1-w2)
    r = sp.symbols("r", positive=True)
    h = (1 - w ** 2 / r ** 2) / (1 - sp.Rational(2, 3) / r ** 2)                    # TF
    k = sp.simplify(sp.diff(1 - 1 / r ** 2, r).subs(r, 1) / 2 * sp.sqrt(h.subs(r, 1)))
    out.append(sp.simplify(k - sp.sqrt(3) * b) == 0)
    one = sp.series(f.subs(w, 1 if not mut else sp.Rational(9, 10)), X, 0, 4).removeO()
    out.append(sp.simplify(one - X ** 2) == 0)                                      # a double nought, and nothing below
    return all(out), "k = sqrt(1-w2), or sqrt3 times it; at w = 1 f = x2 near the face"


def qb(n=200001, top=60.0):
    """QB's mean shape, k sharp, Lambda = 0: xi = 1 - Y, so f = 1 - 1/R2; 1/g_RR = f h, h = (Y Y')2, s = (R/w)2"""
    T = np.linspace(0, top, n)[1:]; g = math.sqrt(2) * gamma(.75) / math.sqrt(math.pi)
    Y = g * hyp1f1(-.25, .5, -T * T); Yp = g * T * hyp1f1(.75, 1.5, -T * T)
    return Y / g, (Y * Yp) ** 2, 2 * g ** 4


def w2(mut=False):
    s, h, slope = qb(); near = h[5] / (s[5] - 1)
    kq = lambda w: math.sqrt(np.interp(1 / w ** 2, s, h))
    ok = abs(near / slope - 1) < 1e-4 and abs(kq(6e-1) - 1) < .05 and kq(.999) < .07
    m = s * (1 - (1 - 1 / s) * h) if not mut else s * (1 - (1 - 1 / s) * (1 - 1 / s))
    dip = s[m.argmin()] ** .5
    R = np.sqrt(s); d2 = np.gradient(h, R) / 2; cost = 4 * np.trapezoid(R ** 2 * d2 / np.sqrt(h), R)
    return bool(ok and abs(m[-1] - 1) < 2e-3 and m.max() > 1.1 and m.min() < .95), \
        "k2 = %.2f (1-w) near w = 1, so it ends ON the one face, cold; far off it weighs %.3f E (highest %.2f E " \
        "at R = " \
        "%.2f, lowest %.2f E at %.2f, so some density below nought); turned light %.2f E net" % (
            2 * slope, m[-1], m.max(), s[m.argmax()] ** .5, m.min(), dip, -cost)


def w3(mut=False):
    # a ray that goes in closing (R' = -1) and comes out opening (R' = +1): 8 pi G T_kk = -3 R''/R must be below nought
    R = sp.Function("R")(X); tot = 1 - (-1)
    for g in (sp.sqrt(X ** 2 + B2), (X ** 4 + 1) ** sp.Rational(1, 4)):
        g = g.subs(B2, 1); tot = tot if sp.simplify(sp.limit(sp.diff(g, X), X, sp.oo) - 1) == 0 else None
    r = sp.symbols("r", positive=True); F = sp.Function("F")
    eq = sp.dsolve(sp.Eq(r * F(r).diff(r), 2 * (1 - F(r))), F(r)).rhs                # empty and round: only this
    c1 = [z for z in eq.free_symbols if z != r][0]; glow = sp.diff(eq.subs(c1, -1), r).subs(r, 1) / 2
    m, w = sp.symbols("m w", positive=True); push = sp.diff(w ** 2 / m, m)       # weight comes in, throat fixed
    ok = tot == 2 and sp.simplify(eq - 1 - c1 / r ** 2) == 0 and glow == (1 if not mut else 0)
    return bool(ok and sp.simplify(push + w ** 2 / m ** 2) == 0), \
        "a turning of 2 on every way through, none from ordinary energy; empty outside means k = 1; weight lowers w"


def w4(mut=False):
    xh = math.sqrt(72) / RL5 ** 2; w = [(xh / xb) ** .25 for xb in (1, .27)]
    bits = [2 * math.pi ** 2 / (4 * LN2) * (math.sqrt(72) / xb) ** 1.5 for xb in (1, .27)]
    q = 2 / 3 if not mut else 0                                                     # w by a law with one length
    f = lambda n: (math.sqrt(72) / (4 * n * LN2 / (2 * math.pi ** 2)) ** q) ** .25
    p = math.log(f(2 * N) / f(N)) / math.log(2)
    return abs(p + 1 / 6) < 1e-9 and 4.3e-5 < w[0] < 4.5e-5 and all(abs(f(b) - (xh2 / 1) ** .25) < 1e-9 for b, xh2 in
        ((bits[0], 1), (bits[1], .27))), \
        "natural w = %.2e to %.2e, the same for both l; w falls as N^(-1/6), so least sphere ~ N^(1/6) and mouth ~ " \
        "N^(1/3); w = 1 needs x_b = %.1e, %.0e off; the two are one object at %.0f to %.0f bits" % (
            w[0], w[1], xh, .27 / xh, bits[0], bits[1])


def spoil(k, t, p, flux=False):
    """how much p per clock, falling in from the start, changes light that leaves at age t; the glow is p = LAM k2"""
    c = math.atanh(min(k / 1.313, .999999)); a = k * t
    if a > 1e-4:
        I = (math.exp(a + 2 * c) - math.exp(2 * c) - math.exp(-a - 2 * c) + math.exp(-2 * c)) / (4 * k) - t / 2
        return p * I / k ** 2
    return p * ((t / 2 + 1 / 1.313) ** 3 - 1.313 ** -3) * 2 / 3


def life(k, p=None):
    q = lambda lt: math.log(spoil(k, math.exp(lt), LAM * k * k if p is None else p))
    return math.exp(brentq(q, 0, math.log(690 / k)))


def tolerance(T):
    return math.exp(brentq(lambda lk: math.log(spoil(math.exp(lk), T, LAM * math.exp(2 * lk))), math.log(1e-3 / T),
                           math.log(600 / T)))


def w5(mut=False):
    s, h, slope = qb(40001, 40.); out = []; tol = {}
    for w in (4.4e-5, .5, .9, .99, .9999):
        kb = math.sqrt((1 - w) * (1 + w)); kq = math.sqrt(np.interp(1 / w ** 2, s, h))
        out.append((w, life(kb), life(kq)))
    for n, T in WRITES.items():
        k = tolerance(T); tol[n] = (k, k * k / 2, k * k / (2 * slope), k * k / 6)
    t0 = out[0][1] if not mut else life(1e-3)
    ok = 60 < t0 < 68 and all(1e-59 < v[1] < 1e-47 for v in tol.values()) and out[-1][1] < 1e5
    close = (math.log(4 / math.e ** 2 * RL5 ** 2), 2 * RL5)  # light within a smallest length of the face
    return ok, "within a smallest length of the face after %.0f clocks (k = 1), %.0e (one face); " % close + \
        "clocks till colours are off twofold: " + ", ".join("w %.4g: %.0f (QB's shape %.0f)" % o for o in out) + \
        ". A write needs " + "; ".join("%s: k < %.1e, 1-w < %.1e" % (n, v[0], v[1]) for n, v in tol.items())


def w6(mut=False):
    # w > 1: light back takes the sum of 2/f - 2 over the way = 2 pi/sqrt(w2-1)
    e = sp.symbols("e", positive=True); f = 1 - 1 / (X ** 2 + 1 + e)
    back = sp.integrate(sp.simplify(2 / f - 2), (X, -sp.oo, sp.oo)); ok = sp.simplify(back - 2 * sp.pi / sp.sqrt(e)) == 0
    lim = {n: 2 * math.pi ** 2 / (T if not mut else 100.) ** 2 for n, T in WRITES.items()}
    return ok and all(v < 2e-50 for v in lim.values()), "one way for a whole write asks w - 1 < " + \
        ", ".join("%.1e" % v for v in lim.values())


def w7(mut=False):
    p, c = sp.symbols("p c", positive=True); z = sp.symbols("z", positive=True); f = c * z ** p
    T = sp.simplify((2 * f * sp.diff(f, z, 2) - sp.diff(f, z) ** 2) * 4 / f ** 2 * z ** 2)
    law = sp.simplify(T - 4 * p * (p - 2)) == 0                               # stress met on the way out ~ p(p-2)/z2
    g, R = shape("cold" if not mut else "BB"); b = sp.sqrt(B2); face = {X: b}
    flat = [sp.simplify(sp.diff(g, X, n).subs(face)) for n in (0, 1, 2)] == [0, 0, 0]
    third = sp.simplify(sp.diff(g, X, 3).subs(face) - 48 * b ** 3) == 0
    q = sp.symbols("q", positive=True); s = q ** 3 / ((1 + q) * (1 + q ** 2))
    far = sp.limit((1 - s) * q, q, sp.oo) == 1                                      # the pull is the README's
    inside = all(sp.N(g.subs({B2: v, X: u * sp.sqrt(v)})) < 0 for v in (.2, .6) for u in (0, .5, .9))
    outside = all(sp.N(g.subs({B2: v, X: u * sp.sqrt(v)})) > 0 for v in (.2, .6) for u in (1.1, 2, 9))
    # vacuum on a cold face of third order: the shift of the last light out after T clocks, z ~ 1/sqrt(cT)
    shift = 3 / (96 * math.pi) * math.sqrt(9.3e28 * 8) / E
    return bool(law and flat and third and far and inside and outside and shift < 1e-10), \
        "stress at a face of order p goes as p(p-2); f = y3/((1+y)(1+y2)) has an inside, a turn at w, both " \
        "faces cold, " \
        "the README's pull, for every w below 1; empty space shifts its light by %.0e in the longest write" % shift


def stirred(w, kind, ls, om, n=12000):
    """light on our plane through the inside: u'' + (om2 + |f| l(l+1)/R2) u = 0 along dx/|f|.  quanta made per wave"""
    b = math.sqrt((1 - w) * (1 + w)); sc = min(1., 2 * w); q1 = 14. if kind == "BB" else 9.
    p = np.linspace(-math.asinh(q1 / sc), math.asinh(q1 / sc), n + 1); q = sc * np.sinh((p[1:] + p[:-1]) / 2)
    dq = np.diff(sc * np.sinh(p)); y = -(b / np.cosh(q)) ** 2; F = -y / (1 + y)
    F = F if kind == "BB" else F * y * y / (1 + y * y); d = b / np.cosh(q) ** 2 * dq / F; V = F / (1 + y)
    W, L = om[None, :] ** 2, (ls * (ls + 1.))[:, None]
    O0 = np.sqrt(W + L * V[0]); u = np.ones((len(ls), len(om)), complex); v = -1j * O0
    for i in range(n):
        O = np.sqrt(W + L * V[i]); c, s = np.cos(O * d[i]), np.sin(O * d[i]); u, v = c * u + s / O * v, c * v - O * s * u
    return np.abs(u - 1j * v / O) ** 2 / 4 * O / O0, np.abs((np.abs(u + 1j * v / O) ** 2 - np.abs(u - 1j * v / O) ** 2)
                                                            / 4 * O / O0 - 1).max()


def eats(w, kind, n=12000):
    ls = np.arange(1, 7); om = np.geomspace(1e-3, 30., 90); B, bad = stirred(w, kind, ls, om, n)
    rate = (2 * (2 * ls + 1) * np.trapezoid(B * om * om, np.log(om), axis=1)).sum() / (2 * math.pi)
    return E / rate if bad < 1e-6 else 0.


@functools.lru_cache(None)
def least():
    """clocks till E is gone, and the least w for which that outlasts a write, hot faces and cold"""
    hw, cw = (.2, .35, .5, .75, .9), (.3, .4, .5, .6)
    hot, cold = [eats(w, "BB") for w in hw], [eats(w, "cold") for w in cw]
    li = lambda x, xs, ys: float(np.interp(math.log(x), np.log(ys), xs))
    return hot, cold, {n: (li(T, hw, hot), li(T, cw, cold)) for n, T in WRITES.items()}


def w8(mut=False):
    hot, cold, need = least()
    w0 = (math.sqrt(72) / RL5 ** 2) ** .25; B, _ = stirred(1e-3, "BB", np.array([1, 2]), np.array([30., 1e3]), 20000)
    # a kick of pi l(l+1)/w at the turn
    kick = B[:, 1] * 1e3 ** 2 / (math.pi * np.array([2, 6] if not mut else [1, 3]) / 2e-3) ** 2
    lm = np.arange(1, int(1e-3 * w0 * RL5) + 1); L = lm * (lm + 1.)
    r0 = (2 * (2 * lm + 1) * (math.pi * L / 2 / w0) ** 2 * np.log(1e-3 * RL5 / w0 / lm ** 3.)).sum() / 2 / math.pi / E
    ok = all(.8 < v < 1.05 for v in kick) and 1e-8 < r0 < 1e-7 and hot == sorted(hot) and cold == sorted(cold)
    return bool(ok), "clocks till E is gone: hot faces, w .2 .35 .5 .75 .9: " + ", ".join("%.0e" % v for v in hot) + \
        "; cold, w .3 .4 .5 .6: " + ", ".join("%.0e" % v for v in cold) + "; least w for a write (hot, cold): " + \
        "; ".join("%s %.2f, %.2f" % (n, *v) for n, v in need.items()) + "; natural bounce %.0e of E a clock" % r0


def hill(l, om):
    """what the hill on side n turns back goes as exp(-this); by light's own length s it is l(l+1)/(s2+4)"""
    L = l * (l + 1.); y2 = 4 - L / om ** 2; t = (np.arange(120) + .5) / 120 * math.pi / 2
    yt = np.sqrt(np.maximum(y2, 0))[..., None]; y = yt * np.sin(t)
    return np.where(y2 > 0, 4 * np.sum(np.sqrt(np.maximum(om[..., None] ** 2 - L / (4 - y * y), 0)) * yt * np.cos(t), -1)
                    * math.pi / 240, 0)


def clean(T, cut=63.):
    """least energy, in E, of light that carries N bits in T clocks with less than one quantum turned back in all"""
    om = np.linspace(.05, 60, 1200); d = om[1] - om[0]; lanes = np.zeros_like(om)
    for l in range(1, 90):
        lanes += 2 * (2 * l + 1) * (hill(l, om) > cut)

    def sums(z):
        n = 1 / np.expm1(np.minimum(math.exp(z) * om, 600)); q = T / 2 / math.pi * d
        return q * np.sum(lanes * ((1 + n) * np.log1p(n) - n * np.log(n))), q * np.sum(lanes * n * om)
    return sums(brentq(lambda z: math.log(sums(z)[0] / (N * LN2)), -6, 4))[1] / E


def w9(mut=False):
    om = np.array([1., 1.4]); s = np.linspace(300, -300, 40001); u = np.ones(2, complex)
    O0 = np.sqrt(om ** 2 - 2 / 90004); v = 1j * O0
    for a, b in zip(s[:-1], s[1:]):                                                 # the hill itself, l = 1, as a check
        O = np.sqrt(om ** 2 - 2 / (((a + b) / 2) ** 2 + 4)); c, q = np.cos(O * (b - a)), np.sin(O * (b - a))
        u, v = c * u + q / O * v, c * v - O * q * u
    back = np.abs((u - v / (1j * O0)) / (u + v / (1j * O0))) ** 2; ratio = back / np.exp(-hill(1, om))
    need = {n: clean(T if not mut else T * 1e30) for n, T in WRITES.items()}
    share = .025 / 9e28; ends = (life(1e-30, share), life(1., share), (2.5 / share / 1.6 ** 1.5) ** .4,
                                    2 * math.sqrt(E / 8), (E / 8) ** (2 / 3) / 1.6)            # READ: 2.5 % (CHECK-741)
    ok = all(.1 < r <= 1 for r in ratio) and min(need.values()) > 3 and ends[0] < 1e11 and ends[1] < 70
    return bool(ok), "to turn back less than one quantum the light must carry " + ", ".join(
        "%.1f E (%s)" % (v, n) for n, v in need.items()) + "; at W = E the way out ends after %.0e clocks (one " \
        "face), %.0f (bounce), %.0e (cold bounce); one quantum ends the one face after %.0e, the cold bounce %.0e" % ends


def w10(mut=False):
    # the shape begins at one moment, in empty space: what falls in keeps (hbar/192 pi)(f'2 - 2 f f'') from where it was
    f = X ** 2 / (1 + X ** 2) if not mut else X ** 2
    lump = sp.simplify((sp.diff(f, X) ** 2 - 2 * f * sp.diff(f, X, 2)) * 2 / f)
    lump = sp.integrate(lump, (X, 0, sp.oo)) / (192 * sp.pi)
    ok = sp.simplify(lump - sp.Rational(1, 128)) == 0; eps = 1 / 128 / E
    t = 2 / math.sqrt(eps); cold = (1 / eps) ** (2 / 3) / 2
    return bool(ok and t < 1e16 < WRITES["charges, large l"]), \
        "the opening itself leaves %s of a quantum on the far face; " \
        "that ends it after %.1e clocks, and %.0e on a cold face of third order" % (lump, t, cold)


def w11(mut=False):
    w = sp.symbols("w", positive=True); flat = sp.integrate(w ** 2 / (X ** 2 + w ** 2) ** 2, (X, -sp.oo, sp.oo))
    least = 2 * 2 * w ** 2                                                          # 2E R2 R'' summed, all at the throat
    thr = sp.simplify(2 * w ** 3 * flat)                                            # BB, by the throat's own area
    w0 = (math.sqrt(72) / RL5 ** 2) ** .25; vac = lambda v: (1 / RL5 / v ** (2 if not mut else 1)) ** 3
    slope = math.log(vac(.5) / vac(1)) / math.log(2)
    return bool(sp.simplify(thr - sp.pi * w ** 2) == 0 and abs(slope - 6) < 1e-9 and vac(w0) > .01), \
        "at least 4 w2 E: %.0e E at QB's place, 4 E at w = 1 (pi w2 E by the other count); a quantum source of " \
        "natural " \
        "size gives %.2f of it at QB's place and %.0e at w = 1, as w^-6" % (float(least.subs(w, w0)), vac(w0), vac(1))


def w12(mut=False):
    # last part in at (v = T, x = +10), first part out at (v = 0, x = -10).  Light back needs the sum of 2/f
    def back(w, cut):
        g = np.geomspace(cut, 10, 20001); y = g * g + (w - 1) * (w + 1); return 2 * np.trapezoid(2 * (1 + y) / y, g)
    one = [back(1., 10. ** -n) for n in (3, 6, 9)]; wide = back(1.05, 1e-9)
    ok = one[0] < one[1] < one[2] and one[2] > 1e9 and abs(wide - (40 + 2 * math.pi / math.sqrt(1.05 ** 2 - 1))) < 1
    v = sp.symbols("v", positive=True); d = sp.symbols("d", positive=True)
    near = sp.simplify(2 * sp.integrate(2 / X ** 2, (X, d, 1)))                     # a moment that runs along the face
    return bool(ok and sp.limit(near * d, d, 0) == (4 if not mut else 0)), \
        "for w <= 1 no part is out before any part is " \
        "in (no way back); a moment has the whole README within 4/T of the one face; for w = 1.05 it's false " \
        "after %.0f " \
        "clocks" % wide


def w13(mut=False):
    # the other light: dx/dv = f/2, and x is its own even measure.  Does it reach the face at a finite x while v -> oo?
    def reach(w, kind="BB"):
        x, v = -2., 0.
        while v < 4000 and x < 3:
            y = x * x + w * w - 1; f = y / (1 + y); f = f if kind == "BB" else f * y * y / (1 + y * y)
            h = min(.05, .05 / (abs(f) + 1e-9)); x += h * f / 2; v += h
        return x
    a = [reach(.6), reach(1.), reach(.6, "cold"), reach(1.05 if not mut else .9)]
    m = sp.symbols("m", positive=True); slice_ok = sp.simplify(2 - (1 - 1 / m ** 2)) > 0  # v = x is a moment for all w
    return bool(slice_ok and abs(a[0] + .8) < .01 and abs(a[1]) < .01 and a[2] < -.79 and a[3] > 2.9), \
        "from position n light creeps up on the face for ever (x -> %.2f, %.3f, %.2f) at a finite length: an " \
        "edge if it " \
        "stands for good, the bounce and the one face alike; too wide, it goes through" % tuple(a[:3])


def w14(mut=False):
    r, w = sp.symbols("r w", positive=True); f = 1 - 1 / r ** 2; m = lambda h: sp.limit(r ** 2 * (1 - f * h), r, sp.oo)
    bb = sp.simplify(m(1 - w ** 2 / r ** 2))
    tf = sp.simplify(m((1 - w ** 2 / r ** 2) / (1 - sp.Rational(2, 3) / r ** 2)))
    s, h, _ = qb(); q = s[-1] * (1 - (1 - 1 / s[-1]) * h[-1])
    want = sp.Rational(1, 3) if not mut else 0
    return bool(sp.simplify(bb - 1 - w ** 2) == 0 and sp.simplify(tf - w ** 2 - want) == 0 and abs(q - 1) < 2e-3), \
        "weight: 1 + w2 (BB), 1/3 + w2 (TF), %.3f at every w (QB's shape), in E" % q


def w15(mut=False):
    # the last light that can reach a runner at position n is one ray v = const: its sphere, from here to there
    x = np.linspace(1e4, 0, 1001) if not mut else np.linspace(0, 1e4, 1001); ok = []
    for w in (4.4e-5, .5, 1., 1.2):
        A = (x * x + w * w) ** 1.5; ok.append(bool(np.all(np.diff(A) < 0)) and A[0] / A[-1] > 1e10)
    room = [w ** 3 for w in (4.4e-5, .5, 1.)]
    return all(ok), "the runner's horizon shrinks from any size to w3 N bits (%.0e, %.2f, 1 of N): " \
        "the fall has no bound for any w, so the rule, if it holds, shuts them all" % tuple(room[:2])


def w16(mut=False):
    # throat a(v) from 0.3 to 1 in 10 clocks, mouth fixed.  README: v = const, x its own even measure whatever a(v) does
    v, l = sp.symbols("v l"); F, Rf = sp.Function("F")(v, X), sp.Function("R")(v, X)
    xl, vl = sp.Function("xl")(l), sp.Function("vl")(l); xd, vd = sp.symbols("xd vd")
    Lg = -F * vd ** 2 + 2 * vd * xd                                                 # straight in: v stays, x'' = 0
    straight = sp.diff(Lg, X).subs(vd, 0) == 0 and sp.diff(Lg, v).subs(vd, 0) == 0
    a = lambda t: .3 if mut else .3 + .7 * min(max(t / 10, 0), 1) ** 2 * (3 - 2 * min(max(t / 10, 0), 1)); out = {}
    x0 = np.array([-.9, -.5, -.05, .3, .9, .95387, .954, 1.]); x, t = x0.copy(), 0.
    while t < 4000:
        f = 1 - 1 / (x * x + a(t) ** 2); h = .02 if t < 40 else .2; k1 = f / 2; xm = x + h * k1 / 2
        x = x + h * (1 - 1 / (xm * xm + a(t + h / 2) ** 2)) / 2; t += h
    home, stay = int(((x > 10) & (x0 < math.sqrt(.91))).sum()), int((np.abs(x) < .1).sum())
    tail = 3.5 / WRITES["charges, large l"]; flash = 2 / math.sqrt(LAM)  # one clock of glow before the merger
    return bool(straight and home >= 1 and stay == 5 and tail < 1e-24), \
        "the README's light goes on through whatever the faces do; light the other way that was inside: %d of " \
        "%d comes home, " \
        "%d end at the face; a merger at the end is crossed by %.0e of the README; one clock of glow before it " \
        "ends the " \
        "cold face after %.0e clocks" % (home, len(x) - 2, stay, tail, flash)


def w17(mut=False):
    # a throat of fixed size; the README's light brings W; w2 = 1/(1 + W/E); while it comes k2 = p v
    end = [1 / math.sqrt(1 + W) for W in (.8, 1., 1.5)]; t = []
    for T in (3.7e25, 9.3e28 if not mut else 1e40):
        g = lambda lv: math.log(LAM / 4) + 2 / 3 * math.sqrt(1 / T) * math.exp(1.5 * lv)    # squeeze exp(sum of k)
        t.append(math.exp(brentq(g, 0, 90)))
    y, d, b = sp.symbols("y d b", positive=True)
    cold = sp.simplify((3 * y ** 2 * b).subs(y, d ** sp.Rational(1, 3)) - 3 * b * d ** sp.Rational(2, 3)) == 0
    dcold = (tolerance(9.3e28) / 3) ** 1.5; dhot = tolerance(9.3e28) ** 2
    return bool(cold and t[1] < 1e12 and .6 < end[2] < end[0] < .75), \
        "with W = 0.8, 1, 1.5 E the one face ends at w = " \
        "%.2f, %.2f, %.2f, two faces with a glow; it's spoilt after %.0e to %.0e clocks unless -W goes with it. " \
        "Slack in the " \
        "weight: 1 in %.0e (one face), 1 in %.0e (cold bounce)" % (*end, *t, 1 / dhot, 1 / dcold)


def w18(mut=False):
    # second change of R along time at the least sphere: bounce (x is time, dtau2 = dx2/|f|), and the empty hole's bridge
    w = sp.Rational(1, 2); f, R = shape("BB", w ** 2); d = sp.diff(R, X, 2).subs(X, 0) * (-f.subs(X, 0))
    r = sp.symbols("r", positive=True); bridge = sp.diff(1 / r ** 2 - 1, r).subs(r, 1) / 2  # R'2 = 1/R2 - 1
    return bool((d > 0) == (not mut) and bridge < 0), \
        "at the bounce's turn the sphere is least in time (%s), on the still " \
        "bridge greatest (%s): the count of shared bits wants the second" % (d, bridge)


def meet(*rows):
    lo = max(r[0] for r in rows); hi = min(r[1] for r in rows); return lo, hi, lo <= hi


def w19(mut=False):
    big = mpf(10); short = 1. if not mut else 1e-27; nat = (mpf(4.38e-5), mpf(6.07e-5)); ok = True; txt = []
    for n, T in WRITES.items():
        T = T * short; eps = mpf(tolerance(T)) ** 2 / 2
        way = (mpf(0), 1 + 2 * mp.pi ** 2 / mpf(T) ** 2); quiet = (1 - eps, big)
        hs, cs = (mpf(v) for v in least()[2][n])
        empty = life(1.) >= T                                                       # an empty outside: k = 1 for every w
        law = meet(nat, quiet)[2] or meet(nat, (hs, big))[2]
        hot = meet(way, quiet, (hs, big)); cold = meet((mpf(0), mpf(1)), way, (cs, big))
        ok = ok and not empty and not law and hot[2] and cold[2]
        inside = 2 * mp.sqrt(2 * eps); ok = ok and inside < 1 / mpf(RL5)
        txt.append("%s: hot faces, w = 1 to %.0e (inside at most %.0e mouths wide); cold faces, w from %.2f to 1" % (
            n, float(hot[1] - hot[0]), float(inside), float(cold[0])))
    return ok, "an empty outside never lasts a write, and no natural w does; what does: " + "; ".join(txt)


def w20(mut=False):
    # a holder of natural strength that fills all but c of the four ways of space: hbar c/l5 (r/l5)^(4-c), against E
    share = lambda c, r: r ** (4 - c) / (3 * math.pi / 8 * r ** 2)                  # r = the mouth in smallest lengths
    q = {c: math.log(share(c, 2e9) / share(c, 1e9)) / math.log(2) for c in (1, 2, 3, 4)}
    free = [c for c, v in q.items() if abs(v) < 1e-9]
    return free == ([2] if not mut else [1]), \
        "only a holder that is a surface with two ways to walk round it is alike for " \
        "every README (against E: %s)" % ", ".join("c = %d: r^%.0f" % (c, v) for c, v in q.items())


CHECKS = [("W%d" % i, fn) for i, fn in enumerate((w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16,
                                                  w17, w18, w19, w20), 1)]


def main():
    mut = "--mutants" in sys.argv; bad = 0
    for n, fn in CHECKS:
        ok, note = fn(mut) if mut else fn()
        bad += ok if mut else not ok
        print(n, ("NOT CAUGHT" if ok else "caught") if mut else "%s  %s" % ("ok " if ok else "BAD", note), flush=True)
    print("%s: %d of %d" % ("mutants caught" if mut else "selftest", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
