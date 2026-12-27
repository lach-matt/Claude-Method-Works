#!/usr/bin/env python3
"""bridge_790.py -- item 790: the tube as a field of gravity and magnetism in which one plane's values go over into the
other's.  The page is BRIDGE-790.md.

Units: a = 1 the tube's smallest radius, s = 1 our half push 3/(8 pi G5 l), clocks a/c, energies s a^3 (= a/(pi^2 l) E).
Lines b: the field in the waist over the plane's own scale (676's law: energy sqrt(1 + b^2/r^4) a unit of push).
chi: any value, -1 far on their side and +1 far on ours; ka its stiffness, m its mass; T = 2 ka m/3 its edge's pull.
  exact (sympy or closed form): V1 G1 G2 F1.  computed (own shapes, own second variation, sheet, lines, value and edge
  all free to move; in H1 the sheet is held stiff):
  S1 S2 S3 S4 A1 P1 P2 W1 H1.  estimate: G3 U1.  read: the mouths, l, 784's missing holds.
  assumed: thin sheets in a flat bulk near the tube; the strip unbent (LACK-769); the value lives on the plane;
  every value has two rest places of like height; no paper was opened (one search).
Run: python3 bridge_790.py [--selftest | --mutants]      (under a minute each; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded
from scipy.optimize import brentq
from scipy.sparse import csc_matrix, diags
from scipy.sparse.linalg import eigsh

PI = math.pi
A, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)                              # metres
HB, C, GN, LP, EV = 1.0546e-34, 2.998e8, 6.674e-11, 1.616255e-35, 1.602e-19
GAUSS = ((-math.sqrt(.6), 5 / 18), (0., 8 / 18), (math.sqrt(.6), 5 / 18))


def second():
    """second variation of sheet + lines + value for a shake with l lobes, L = l(l + 1).  A point moves by x along the
    normal and e along the sheet; p: the lines' own shake; f: the value's.  Sphere means <Y^2> = 1, <(grad Y)^2> = L"""
    t = sp.symbols("t"); v = sp.symbols("x xs e es p ps f fs"); x, xs, e, es, p, ps, f, fs = [t * q for q in v]
    r, k1, k2, rs, c, cs, L, sg, be, ka, m = sp.symbols("r k1 k2 rs c cs L sg be ka m"); Q = 0
    for Y, G, n in ((1, 0, 1), (0, 1, L)):
        tan = 1 + (es - x * k1) * Y; nor = (xs + e * k1) * Y; rad = r + (e * rs - x * k2 * r) * Y
        hss, huu, hsu = tan ** 2 + nor ** 2, rad ** 2 + (x ** 2 + e ** 2) * G ** 2, (tan * e + nor * x) * G
        d2 = hss * huu - hsu ** 2; det = d2 * rad ** 2; bs, bu = 1 + L * p * Y, ps * G
        lin = hss * bs ** 2 + 2 * hsu * bs * bu + huu * bu ** 2; ds, du, ch = cs + fs * Y, f * G, c + f * Y
        slope = (huu * ds ** 2 - 2 * hsu * ds * du + hss * du ** 2) / d2
        dens = sp.sqrt(sg ** 2 * det + sg * be * lin) + sp.sqrt(det) * ka * (
            slope / 2 + m ** 2 / 8 * (ch ** 2 - 1) ** 2)
        Q += n * sp.diff(dens, t, 2).subs(t, 0)
    H = [sp.diff(Q, a, b) / 2 for a in v for b in v]
    return sp.lambdify((r, k1, k2, rs, c, cs, L, sg, be, ka, m), H, "numpy", cse=True)


HESS = second()


class Tube:
    """two half tubes that meet at an edge of radius re.  side 0 is ours, side 1 theirs: pushes sg, lines' weight be
    (W = sqrt(sg^2 r^4 + sg be)), an edge that pulls with mu, a skin of push tau across the hole; or, instead of a
    thin edge, a smooth value (ka, m), odd about the waist"""
    def __init__(s, sg, be, mu=0., tau=0., re=1., th=(0., 0.), ka=0., m=1.):
        s.sg, s.be, s.mu, s.tau, s.re, s.th, s.ka, s.m, s.w0, s.tc = sg, be, mu, tau, re, th, ka, m, 0., 1e9
        s.ok = True
        if ka:
            s.settle()

    def W(s, i, r):
        return np.sqrt(s.sg[i] ** 2 * r ** 4 + s.sg[i] * s.be[i])

    def rhs(s, i, val=True):
        g, b, ka, m = s.sg[i], s.be[i], s.ka if val else 0., s.m

        def f(t, y):
            r, th, c, w, z = y; W = math.sqrt(g * g * r ** 4 + g * b); U = m * m / 8 * (c * c - 1) ** 2
            up = 2 * g * g * r ** 3 / W + 2 * r * ka * U + ka * r * w * w
            dw = m * m / 2 * c * (c * c - 1) - 2 * math.sin(th) / r * w if val and s.ka else 0.
            return [math.sin(th), math.cos(th) * up / (W + ka * r * r * (U - w * w / 2)), w, dw, math.cos(th)]
        return f

    def settle(s, S=24.):
        up = lambda t, y: y[2] - 1; dn = lambda t, y: y[3]; up.terminal = dn.terminal = True
        run = lambda w: solve_ivp(s.rhs(0), (0, S), [1., 0., 0., w, 0.], rtol=1e-9, atol=1e-11, events=[up, dn],
                                  dense_output=True)
        lim = math.sqrt(2 * (s.W(0, 1.) / s.ka + s.m ** 2 / 8)) * .999999; lo, hi = 0., None
        w = min(max(s.m / 2, .3), lim)
        for _ in range(90):
            q = run(w)
            if q.t_events[0].size:
                hi = w
            else:
                lo = w
                if hi is None and w == lim:
                    s.ok = False; return
            w = (lo + hi) / 2 if hi else min(2 * w, lim)
            if hi and hi - lo < 1e-15 * hi:
                break
        s.w0, s.q, s.tc = w, q.sol, q.t[-1] * .8

    def half(s, i, S):
        """r, angle, value, its slope, height, along one half"""
        go = lambda t0, y0: solve_ivp(s.rhs(i, False), (t0, S * 1.001), y0, rtol=1e-10, atol=1e-12,
                                      dense_output=True).sol
        if not s.ka:
            f = go(0, [s.re, s.th[i], 1., 0., 0.]); return lambda t: f(t)
        yc = s.q(s.tc); f = go(s.tc, [yc[0], yc[1], 1., 0., yc[4]])

        def at(t):
            y = np.where(t <= s.tc, s.q(np.minimum(t, s.tc)), f(np.maximum(t, s.tc)))
            d = (1 - yc[2]) * np.exp(-s.m * (t - s.tc)) * yc[0] / y[0]; far = t > s.tc
            y[2] = np.where(far, 1 - d, y[2]); y[3] = np.where(far, d * (s.m + np.sin(y[1]) / y[0]), y[3]); return y
        return at

    def look(s, S=40.):
        """gap on our side and theirs, energy over two bare sheets, least radius"""
        S = 23.9 if s.ka else S; D, E, low = [], 4 * PI * (s.mu * s.re ** 2 + s.tau * s.re ** 3 / 3), s.re
        for i in (0, 1):
            t = np.linspace(0, 1, 12001) ** 2 * S; r, a, c, w, z = s.half(i, S)(t); R, g = r[-1], s.sg[i]
            D.append(z[-1] + math.cos(a[-1]) * R); low = min(low, r.min())
            e = s.W(i, r) + s.ka * r * r * (w * w / 2 + s.m ** 2 / 8 * (c * c - 1) ** 2) - g * r * r * np.sin(a)
            E += 4 * PI * (np.trapezoid(e, t) - g * s.re ** 3 / 3 + (
                s.be[i] / 2 + g * math.cos(a[-1]) ** 2 * R ** 4 / 2) / R)
        return D[0], D[1], E, low

    def rate(s, l, n=200, S=23., cut=False):
        """the lowest rate^2 of a shake with l lobes; the planes are held far away"""
        L = l * (l + 1); u = np.linspace(0, 1, n + 1); x = S * s.re * np.sinh(3 * u) / math.sinh(3); h = np.diff(x)
        mid = (x[1:] + x[:-1]) / 2; N = 4 + 6 * n; I, J, V, mass = [], [], [], np.zeros(N)
        for i in (0, 1):
            f, K, sg, be = s.half(i, S * s.re * 1.001), 0, s.sg[i], s.be[i]; sz = 1 - 2 * i; off = 4 + 3 * n * i
            for g0, w0 in GAUSS:
                t = mid + g0 * h / 2; f1 = (1 + g0) / 2; r, a, c, w, _ = f(t)
                k1 = -np.array([s.rhs(i, tt <= s.tc)(tt, y)[1] for tt, y in zip(t, np.array([r, a, c, w, r]).T)])
                M = HESS(r, k1, np.cos(a) / r, np.sin(a), c, w, L, sg, be if not cut else 0., s.ka, s.m)
                M = np.array([q * np.ones(n) for q in M]).reshape(8, 8, n); B = np.zeros((n, 8, 8))
                for j in range(4):
                    B[:, 2 * j, j] = 1 - f1; B[:, 2 * j, 4 + j] = f1; B[:, 2 * j + 1, j] = -1 / h
                    B[:, 2 * j + 1, 4 + j] = 1 / h
                K = K + np.einsum("eai,abe,ebj,e->eij", B, M, B, h * w0)
            th = s.th[i]; R = np.zeros((8, 7)); R[0, :2] = -math.cos(th), sz * math.sin(th)
            R[1, :2] = math.sin(th), sz * math.cos(th); R[2, 2] = R[3, 3] = R[4, 4] = R[6, 5] = R[7, 6] = 1
            # chi's slope is counted outward on both sides: on theirs the value and its shake are turned once
            R[3, 3] = sz; ii = np.array([0, 1, 2, 3, off, off + 1, off + 2]); K0 = R.T @ K[0] @ R
            I += list(np.repeat(ii, 7)); J += list(np.tile(ii, 7)); V += list(K0.ravel()); e = np.arange(1, n)
            col = [(o, off + 3 * (e - 1 + (o > 3)) + q) for o, q in ((0, 0), (2, 1), (3, 2), (4, 0), (6, 1), (7, 2))]
            for p, ip in col:
                for q, iq in col:
                    I += list(ip); J += list(iq); V += list(K[1:, p, q])
            r, a, c, w, _ = f(x); hh = np.zeros(n + 1); hh[1:] += h / 2; hh[:-1] += h / 2
            q = np.sqrt(1 + be / (sg * r ** 4)); one = np.ones(n + 1)
            ms = [r * r * (sg * q + s.ka * (w * w / 2 + s.m ** 2 / 8 * (c * c - 1) ** 2)), be * L / q if L else one,
                  s.ka * r * r if s.ka else one]
            for k, at in ((0, 0), (0, 1), (1, 2), (2, 3)):
                mass[at] += (ms[k] * hh)[0]
            for k in range(3):
                mass[off + k:off + 3 * n:3] = (ms[k] * hh)[1:]
        d = np.zeros(N); d[0] = 2 * s.mu * (1 + L / 2) + 2 * s.tau * s.re; d[1] = s.mu * L + s.tau * l * s.re
        mass[:2] += s.mu * s.re ** 2 + 1e-12
        if not (s.mu or s.tau or s.ka) or s.ka:
            d[1] += 1e6 * (not (s.mu or s.tau))                             # a smooth waist: no slip along it
        for k, on in ((1, L), (2, s.ka)):
            if not on:
                d[4 + k::3] += 1e3 * mass[4 + k::3]; d[1 + k] += 1e3 * mass[1 + k]
        for i in (0, 1):
            d[4 + 3 * n * (i + 1) - 3:4 + 3 * n * (i + 1)] += 1e6
        K = csc_matrix((V, (I, J)), shape=(N, N)) + diags(d); q = diags(1 / np.sqrt(mass))
        return float(eigsh((q @ K @ q).tocsc(), k=1, sigma=-12., which="LM", return_eigenvectors=False)[0])


def meet(b, push=1., light=1., mu=0., tau=0.):
    """still tubes of least radius 1 with our lines b, their push, their light's strength (lines weigh 1/light more)"""
    sg, be, out = (1., push), (b * b, b * b / light), []
    W = lambda i, r: math.sqrt(sg[i] ** 2 * r ** 4 + sg[i] * be[i])
    ang = lambda c, i, r, sn: sn * math.acos(min(1., c / W(i, r)))
    for i in (0, 1):                                                        # the waist on side i, the edge beyond it
        c, o = W(i, 1.), 1 - i
        up = lambda j, r, c=c: math.sqrt(max(W(j, r) ** 2 - c * c, 0))
        f = lambda r: up(o, r) - up(i, r) - 2 * mu * r - tau * r * r
        rs = [r for r in np.geomspace(1.0001, 60, 900) if W(o, r) >= c]; fs = [f(r) for r in rs]
        for k in range(len(rs) - 1):
            if fs[k] * fs[k + 1] < 0:
                r = brentq(f, rs[k], rs[k + 1]); th = [0, 0]; th[i], th[o] = ang(c, i, r, -1), ang(c, o, r, 1)
                out.append(Tube(sg, be, mu, tau, r, th))
    g = lambda c: sum(math.sqrt(max(W(i, 1.) ** 2 - c * c, 0)) for i in (0, 1)) - 2 * mu - tau
    c0 = min(W(0, 1.), W(1, 1.))
    if mu + tau == 0 and W(0, 1.) == W(1, 1.):
        out.append(Tube(sg, be))
    elif g(c0) < 0 < g(0):
        c = brentq(g, 0, c0); out.append(Tube(sg, be, mu, tau, 1., (ang(c, 0, 1., 1), ang(c, 1, 1., 1))))
    return out


def over(T, light, w, kind, S=45.):
    """share of a wave of colour w that gets over from ours to theirs"""
    f = [T.half(i, S) for i in (0, 1)]; al = (1., light)

    def rhs(i):
        def g(t, y):
            r = f[i](t)[0]
            if kind == "number":
                return [y[1] / r ** 2, -w * w * r * r * y[0]]
            p = math.sqrt(1 + T.be[i] / T.sg[i] / r ** 4)
            return [y[1] * al[i] / p, (2 / r ** 2 / p - w * w * p) * y[0] / al[i]]
        return g

    def far(r, sn, i):
        k = 1j * sn; z = np.exp(k * w * r)
        if kind == "number":
            return np.array([z / r, z * (k * w * r - 1)])
        return np.array([z * (1 + k / w / r), z * (k * w - 1 / r - k / w / r ** 2) / al[i]])
    y = solve_ivp(rhs(1), (S, 0), far(f[1](S)[0], 1, 1), rtol=1e-8, atol=1e-11, method="DOP853").y[:, -1] * [1, -1]
    y = solve_ivp(rhs(0), (0, S), y, rtol=1e-8, atol=1e-11, method="DOP853").y[:, -1]
    r = f[0](S)[0]; inn, back = np.linalg.solve(np.array([far(r, -1, 0), far(r, 1, 0)]).T, y)
    fl = 1 / al[1] if kind == "light" else 1
    return fl / abs(inn) ** 2, abs(back / inn) ** 2


# ------------------------------------------------------------------------------------------------- the checks
def s1(mut=False):
    """the record's neck back, by own code: gap, bill, rates"""
    T = Tube((1., 1.), (1.5625,) * 2); D, D2, E, _ = T.look(); bare = Tube((1., 1.), (1e-9,) * 2)
    ef = 1 / math.sqrt(-bare.rate(0)); r = [T.rate(l, cut=mut) for l in (0, 1, 2, 3)]
    ok = abs(D + D2 - 2.62205755 * math.sqrt(2.5625)) < 1e-4 and abs(E / (10.98 * (1 + 3 * 1.5625)) - 1) < 1e-3
    return ok and abs(ef - .875) < .003 and abs(r[1]) < 1e-3 and min(r) > -1e-3, (
        "no gap in values: gap %.3f a, bill %.1f, bare e-fold %.3f clocks, moved bodily %.4f, 2 and 3 lobes %.3f, %.3f"
        % (D + D2, E, ef, r[1], r[2], r[3]))


def v1(mut=False):
    """what a gap in a value does to the tube against what lines do: the pull on the radius, each at its own equation"""
    r, q, n = sp.symbols("r q n", positive=True); w = sp.Function("w")(r)
    value = lambda w: r ** 2 * w ** 2 / 2; w0 = q / r ** 2                      # r^2 chi' = q along the still tube
    dval = sp.diff(value(w), r).subs(sp.diff(w, r), 0).subs(w, w0)              # the value's slope is kept, not q
    dlin = sp.diff(n ** 2 / (2 * r ** 2), r)                                    # the number of lines is kept
    if mut:
        dval = sp.diff(value(w0), r)
    return sp.simplify(dval - q ** 2 / r ** 3) == 0 and sp.simplify(dlin + n ** 2 / r ** 3) == 0, (
        "a gap in a value draws the tube in by q^2/r^3, lines of the same energy push it out by just as much: exact "
        "opposites, for any value whose slope costs energy")


def s2(mut=False):
    """a gap in value and no lines: never steady"""
    out = [Tube((1., 1.), (1e-9 if not mut else 1.5625,) * 2, ka=k, m=m).rate(0, 400)
           for k, m in ((.2, 1.), (.5, 1.), (.5, .5))]     # nearer tearing the grid has to be finer
    return max(out) < -1, "without lines, a sign that turns: rate^2 %s; it runs off like the bare tube, -1.31" % (
        ", ".join("%.2f" % v for v in out))


def s3(mut=False):
    """the sign turned from ours to theirs, smooth or thin, with 676's lines"""
    row, ok = [], True
    for ka, m in ((.5, .5), (.5, 1.), (.3, 3.)):
        T = Tube((1., 1.), (1.5625,) * 2, ka=ka * (1 if not mut else 6), m=m)
        if not T.ok:
            return False, "torn"
        D, D2, E, _ = T.look(); r = [T.rate(l, 150) for l in (0, 1, 2)]; ok &= min(r) > -1e-3 and abs(r[1]) < 2e-3
        row.append("ka %.1f m %.1f: gap %.2f, bill %.0f, rates %.3f %.4f %.3f" % (ka, m, D + D2, E, *r))
    e = meet(1.25, mu=.6)[0]; D, D2, E, _ = e.look(); ok &= abs(D + D2 - 3.25) < .03
    return ok, "; ".join(row) + "; a thin edge of 0.6: %.2f, %.0f" % (D + D2, E)


def s4(mut=False):
    """how much edge the tube bears: it tears when the edge's pull reaches the tube's own, sqrt(1 + b^2)"""
    b = 1.25; top = math.sqrt(1 + b * b); r = []
    for mu in (.3, .8, 1.2, 1.5):
        T = meet(b, mu=mu); D = sum(T[0].look()[:2]); r.append((mu, D, min(T[0].rate(l, 150) for l in (0, 2))))
    none = not meet(b, mu=top * (1.01 if not mut else .9)); ok = none and min(q[2] for q in r) > 0
    return ok, "edges of %s bear gaps of %s a, all steady; at %.2f it is torn" % (
        ", ".join("%.1f" % q[0] for q in r), ", ".join("%.2f" % q[1] for q in r), top)


def a1(mut=False):
    """another strength of light: their lines weigh more or less"""
    row, ok = [], True
    for b, al, mu in ((1.25, .8, .3), (1.25, .5, .3), (1.25, .31, .3),
                      (1.25, .25, .3), (1.25, .31, .05), (2.5, 4., .3)):
        T = meet(b if not mut else .7 * b, light=al, mu=mu)
        if not T:
            return False, "none"
        T = T[0]; d = T.look(); own = [math.sqrt(q) / (1 if t <= 0 else T.re ** 2) for q, t in zip(T.be, T.th)]
        r = [T.rate(l, 150) for l in (0, 2, 3)]; ok &= min(r) > 0 and max(own) < 1.55
        row.append("%.2f edge %.2f: at %.2f a, gap %.2f, bill %.0f, own b %.2f, %.2f" % (
            al, mu, T.re, d[0] + d[1], d[2], *own))
    return ok, "their light's strength over ours, all steady. " + "; ".join(row)


def p1(mut=False):
    """another push: a skin of push tau closes the hole, 729's cell wall, at the least |s - s_n|"""
    row, ok = [], True
    for b, s, x in ((1.2, .8, 1.5), (.95, .5, 1.1), (.95, .5, 1.5), (.7, .25, 1.5), (1.3, 2., 1.5), (1.4, 4., 1.5)):
        T = meet(b, push=s, tau=x * abs(1 - s) * (1 if not mut else .5))
        if not T:
            return False, "none"
        T = T[0]; d = T.look(); r = [T.rate(l, 150) for l in (0, 2, 3)]; ok &= min(r) > 0
        row.append("%.2f, skin %.1f times the least: at %.2f a, gap %.2f, bill %.0f" % (s, x, T.re, d[0] + d[1], d[2]))
    return ok, "their push over ours, all steady. " + "; ".join(row)


def p2(mut=False):
    """sign, push and light at once"""
    row, ok = [], True
    for b, s, al in ((.7, .5, .5), (1.25, .5, 2.), (1.25, 2., .5)):
        T = meet(b if not mut else b * .55, push=s, light=al, mu=.3, tau=1.5 * abs(1 - s))
        if not T:
            return False, "none"
        d = T[0].look(); r = [T[0].rate(l, 150) for l in (0, 2, 3)]; ok &= min(r) > 0
        row.append("push %.1f light %.1f: gap %.2f, bill %.0f, slowest %.4f" % (s, al, d[0] + d[1], d[2], min(r)))
    return ok, "a turned sign (edge 0.3), another push and another light at once: " + "; ".join(row)


def w1(mut=False):
    """the README over the steps, at its own colour 1.03"""
    out, ok = [], True
    for tag, kw, al in (("nothing but a sign", dict(b=1.25, mu=.3), 1.),
                        ("light 0.5", dict(b=1.25, light=.5, mu=.3), .5),
                        ("light 0.31", dict(b=1.25, light=.31, mu=.3), .31),
                        ("push 0.5", dict(b=.95, push=.5, tau=.75), 1.)):
        T = meet(**kw)[0]; n, k = over(T, al, 1.03, "number"), over(T, al if not mut else 1., 1.03, "light")
        ok &= abs(sum(n) - 1) < 1e-4 and abs(sum(k) - 1) < 1e-4; out.append((tag, 100 * n[0], 100 * k[0]))
    step = 100 * 4 * .31 / 1.31 ** 2
    return ok and out[2][2] < step, "over in 100, one number and light along the lines: " + "; ".join(
        "%s %.0f, %.0f" % q for q in out) + "; a sharp step of 0.31 in free light lets %.0f by" % step


def g1(mut=False):
    """gravity's own strength lies in depth.  still pair any distance apart, a strip bent by q, both pushes over 0"""
    q, D, l1, l2, y, G5, a, R = sp.symbols("q D l1 l2 y G5 a R", positive=True)
    p1, p2 = 1 / l1 + q, 1 / l2 - q                                             # the junctions; push x kappa^2/3
    slopes = [1 / l1, -q, -1 / l2]; still = [slopes[0] - slopes[1] - p1, slopes[1] - slopes[2] - p2]
    ratio = sp.exp(-2 * q * D)                                              # G_n/G = stretch^2; clocks: stretch
    clock = sp.exp(-q * D); E = 3 * sp.pi * a ** 2 / (8 * G5)
    wall = 4 * sp.pi * a ** 2 * 2 * 3 * p1 / (8 * sp.pi * G5)                   # push + lines, a cylinder: W = 2 r^2
    price = sp.simplify(sp.integrate(wall * sp.exp(-q * y), (y, 0, D)) / E)
    want = 8 / sp.pi * (1 - clock) * p1 / q * (1 if not mut else 2)
    same = sp.simplify((1 / clock) * sp.sqrt(ratio)) == 1                       # E by their clocks x sqrt(G_n)
    ok = all(sp.simplify(v) == 0 for v in still) and sp.simplify(price - want) == 0 and same
    half = 8 / PI * (1 - math.sqrt(.5))
    return ok, ("a depth D gives G_n/G = e^(-2qD). A tube of the README's width down to it costs "
                "(8/pi)(1 - sqrt(G_n/G)) "
                "E x its push over the strip's bend: %.2f E for a half, %.2f for nine tenths, "
                "at the least with one push; "
                "E x sqrt(G) reads the same at both ends" % (half, 8 / PI * (1 - math.sqrt(.9))))


def g2(mut=False):
    """676's lines hold no long tube, the plain law's do; so the depth a tube of 676 can span; and light's cut-off"""
    r, b = sp.symbols("r b", positive=True); up = sp.diff(sp.sqrt(r ** 4 + b ** 2), r)
    plain = sp.solve(sp.diff(r ** 2 + b ** 2 / 2 / r ** 2, r), r)
    none = sp.simplify(up * sp.sqrt(r ** 4 + b ** 2) / (2 * r ** 3)) == 1 and len(plain) == 1
    near = [2 * 4.5 * a / l * (1 if not mut else 100) for a, l in zip(A, ELL)]; far = [2 * k * a / l for k, a, l in zip(
        (1000, 8000), A, ELL)]; deep = [math.log(2) / 2 * l / a for a, l in zip(A, ELL)]
    return none and near[0] < 2e-7, ("676: the radius of a long tube only shrinks, plain law: r^4 = b^2/2. "
        "So G_n/G - 1 up to "
        "%.1e / %.1e; with all of E in dimples %.1e / %.1e. A half lies %.1e / %.1e a deep, and light of colour 1.03 "
        "needs a tube %.2f times as wide" % (*near, *far, *deep, math.sqrt(2) / 1.03))


def g3(mut=False):
    """gravity's strength as a field of the plane, reach Planck's x sqrt((2w + 3)/2) in ln G, over the same tube"""
    lnr = [[a / l * math.sqrt(6 * 4 * (2. if not mut else 2e14) / (2 * w + 3)) for a, l in zip(A, ELL)]
           for w in (0, 4e4)]
    cost = [3 * math.log(2) ** 2 * l / a / (3 * PI * 2.62) for a, l in zip(A, ELL)]
    sky = [math.log(2) ** 2 / 6 * l / 4.2 / a for a, l in zip(A, ELL)]
    return max(max(q) for q in lnr) < 1e-6, ("it tears the tube beyond |ln G_n/G| = %.0e / %.0e "
        "(%.0e / %.0e by the Sun's "
        "test, recalled); a half would cost %.0e / %.0e E; as a field of the bulk %.0e / %.0e half pushes "
        "over all the sky" % (
            *lnr[0], *lnr[1], *cost, *sky))


def u1(mut=False):
    """in the measures of particle physics: what one tube bears in edges, and what known scales would ask"""
    out = []
    for a, l in zip(A, ELL):
        sig = 3 * HB * C / (8 * PI * LP ** 2 * l * l); E = PI ** 2 * sig * a * a * l
        g3 = 1.4 * sig * a * (HB * C) ** 2 / EV ** 3 / 1e27
        out.append((sig * a ** 3 / E, g3 ** (1 / 3), 2 / 3 * 125 * 246 ** 2 / g3 * (1 if not mut else 1e20),
                    HB * C / a / EV / 1e9))
    return max(q[2] for q in out) < 1e-8, ("the unit s a^3 is %.1e / %.1e E; edges bear up to (%.0e / %.0e GeV)^3; "
        "a turn of "
        "the Higgs's value is %.0e / %.0e of that; hc-bar/a = %.0f / %.2f GeV" % tuple(v for q in zip(*out) for v in q))


def h1(mut=False):
    """the hold: a hollow ball of weight, heavier where the value isn't at rest, j(r)(1 - chi^2), each plane its own"""
    R, k = 4.2, 1.0; q = lambda d, k: np.trapezoid(np.exp(-k * np.sqrt(R * R + d * d - 2 * R * d * CU)) / np.sqrt(
        R * R + d * d - 2 * R * d * CU), CU) / 2
    CU = np.linspace(-1, 1, 20001); two = lambda k: (q(.02, k) + q(-.02, k) - 2 * q(0, k)) / 4e-4 / q(0, k)
    law = abs(two(k) - (k * k / 3 if not mut else 0)) < 1e-3 and abs(two(1e-9)) < 1e-4; row = []
    for R0, j, need in ((3.2, .4, 1.2), (4.2, .2, .40), (6., .1, .08)):
        T = Tube((1., 1.), (1.5625,) * 2, ka=.5, m=1.); n = 1200; u = np.linspace(0, 1, n + 1)
        x = 22 * np.sinh(3 * u) / math.sinh(3); r, _, c, _, _ = T.half(0, 22.1)(x); h = np.diff(x); ka = .5
        P = ((r[1:] + r[:-1]) / 2) ** 2 / h * ka; vol = np.zeros(n + 1); vol[1:] += h / 2; vol[:-1] += h / 2
        vol *= r * r
        g = R0 / 4; js = j * ka * np.exp(-(r - R0) ** 2 / 2 / g ** 2)

        def band(d):
            B = np.zeros((3, n + 1)); d = d.copy(); d[:-1] += P; d[1:] += P; B[1] = d; B[0, 1:] = -P; B[2, :-1] = -P
            B[1, 0], B[0, 1] = 1, 0; return B
        for _ in range(80):                                                     # the value settles round the weight
            f = vol * (ka / 2 * c * (c * c - 1) - 2 * js * c); f[:-1] -= P * np.diff(c); f[1:] += P * np.diff(c)
            f[0] = 0
            dc = solve_banded((1, 1), band(vol * (ka / 2 * (3 * c * c - 1) - 2 * js)), -f)
            c = c + min(1, .5 / abs(dc).max()) * dc
            if abs(dc).max() < 1e-10:
                break
        lap = js * ((r - R0) ** 2 / g ** 4 - 1 / g ** 2 - 2 * (r - R0) / g ** 2 / r)
        F = -vol * js * (r - R0) / g ** 2 * 2 * c; F[0] = 0
        ans = solve_banded((1, 1), band(vol * (ka / 2 * (3 * c * c - 1) - 2 * js + 2 * ka / r ** 2)), F)
        hold = 2 * 4 * PI / 3 * ((vol * (1 - c * c) * lap).sum() - (F * ans).sum())
        row.append((R0, hold, need, 4 * PI * (vol * js).sum()))
    ok = law and all(v[1] > v[2] for v in row); u = [PI ** 2 * l / a for a, l in zip(A, ELL)]
    f = [row[1][3] / (w * v) for w, v in zip((3.5e-3, 1.4e-4), u)]
    return ok, ("a value that fades as e^(-mr)/r holds by m^2/3 of what it costs, each way alike; "
        "one without mass by nought "
        "(exact). " + "; ".join("ball at %.1f a: hold %.2f, wanted %.2f" % v[:3] for v in row)
        + "; the weight at 4.2 a must be heavier by %.0e / %.0e where the value is nought" % tuple(f))


def f1(mut=False):
    """a face at the middle: clocks stand there, N = 0.  a still value obeys (N r^2 chi')' = N r^2 U'"""
    x, q, e = sp.symbols("x q e", positive=True); N = x if not mut else sp.Integer(1)    # x: true length from the face
    gap = sp.limit(sp.integrate(q / N, (x, e, 1)), e, 0); push = sp.limit((q / N) ** 2, x, 0)
    c0, c2, m = sp.symbols("c0 c2 m"); U = m ** 2 / 2 * c0 * (c0 ** 2 - 1)               # chi = c0 + c2 x^2 + ...
    sol = sp.solve(sp.diff(x * 2 * c2 * x, x) - x * U, c2)[0]
    return gap == sp.oo and push == sp.oo and sp.simplify(sol.subs(c0, 0)) == 0, (
        "a value that runs through a still face: its slope squared has no end there. "
        "A smooth one leaves the face alike on "
        "both sides, chi = c0 + (U'(c0)/4) x^2, and nought at the face is nought all over")


CHECKS = [("S1", s1), ("V1", v1), ("S2", s2), ("S3", s3), ("S4", s4), ("A1", a1), ("P1", p1), ("P2", p2), ("W1", w1),
          ("G1", g1), ("G2", g2), ("G3", g3), ("U1", u1), ("H1", h1), ("F1", f1)]


def main(arg):
    bad = 0
    for name, f in CHECKS:
        if arg == "--mutants":
            try:
                caught = not f(True)[0]
            except (ValueError, IndexError, np.linalg.LinAlgError):
                caught = True
            bad += not caught; print("%s mutant %s" % (name, "caught" if caught else "MISSED"), flush=True)
        else:
            ok, say = f(); bad += not ok; print("%s %s  %s" % (name, "ok  " if ok else "FAIL", say), flush=True)
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "--selftest"))
