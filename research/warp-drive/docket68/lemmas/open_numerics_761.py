#!/usr/bin/env python3
"""open_numerics_761.py -- item 761, the lot "numerics" (O004, O115 to O119), and a solver in time for item 760.

Units: five dimensions, the throat's radius a = 1 unless said, weights so that f = 1 - M/r^2 + c/r^4 (a hole of weight
1 has the radius 1).  A holder of dust and lines: c = a^4 for the lines, dust of negative weight in layers, each at rest
where the lines' push and the weight's pull cancel.  th1, th2: how far the gates are open; a side weighs 2 a^2 cos th.

  N1 (exact, sympy) The thick holder solves Einstein's equations: g_tt = -1, r'^2 = 1 - c/r^4, dust -6c/r^6.
  N2 (computed) The solver in time: a whole README goes through a throat of its own size; both skies' weights come out
     right, th1 + th2 is kept, and the throat's radius hardly moves.
  N3 (computed) Light both ways through a nearly shut throat: a lean between the two sides grows by e for each th^2 a^2 E
     that goes over.
  N4 (computed) The ripples with the gates 80 degrees open: three lobes 0.2536 + 1.8012i, two lobes 0.0307 + 1.1685i
     per clock.
  N5 (computed) The same with the gates nearly shut: three lobes die out below some 23 degrees, two lobes fall as th^9.
  N6 (computed) A ghost field as holder in place of the dust grows, with lines (0.85 +- 1.07i at Q = 1/4) and without
     (1.73).
  N7 (read; computed) O118: the channel equation gives back every computed row of the spectra index up to Z = 118, and it
     fills the 3,504 blank rows of 119 and 120.
  N8 (computed, exact law) O115: the weight at past null infinity from the data alone, 1.20246 at 801.7 l5^2 and lam_P.
  N9 (computed) O119: waves round Tangherlini's hole on leaning slices ring at 1.5106 - 0.3575i and none grows.

Assumed: general relativity in five dimensions; dust of negative weight, whose nature isn't known; small ripples.
Read: tools/populate.py and COORDINATES-2_13.csv of the repository (N7 only), by path; nothing is written there.
The longer runs: open_numerics_761_work/.   python3 open_numerics_761.py [--selftest | --mutants]
"""
import csv
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
MUT = {}
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


# ---------------------------------------------------------------------------------------------------- N1
def n1():
    import sympy as sp
    x, c = sp.symbols("x c", positive=True)
    r = sp.Function("r")(x)
    dust = -(5 if MUT.get("dust") else 6) * c / r ** 6
    first, second = 1 - c / r ** 4, 2 * c / r ** 5                      # r'^2 and r''
    rho, along = 3 * (1 - first) / r ** 2 - 3 * second / r, -3 * (1 - first) / r ** 2
    round_ = -(1 - first) / r ** 2 + 2 * second / r                       # G_tt, G_xx and G on the sphere
    line = 3 * c / r ** 6
    return [sp.simplify(rho - dust - line), sp.simplify(along + line), sp.simplify(round_ - line)]


# ---------------------------------------------------------------------------------------------------- N2, N3
class Throat:
    """layers of dust labelled by their first angle; state r, U = r_t, W = r'/X, X, K = X_t/X, and light both ways"""
    def __init__(self, a, m1, m2, n):
        t1, t2 = math.acos(m1 / 2 / a ** 2), math.acos(m2 / 2 / a ** 2)
        ph = np.linspace(-t1, t2, n)
        self.a, self.c, self.h, self.t = a, a ** 4, ph[1] - ph[0], 0.0
        z = 0 * ph
        self.dust = z - 3 * a * a
        self.y = np.array([a * np.cos(ph) ** -0.5, z, np.sin(ph), a / 2 * np.cos(ph) ** -1.5, z, z, z])
        self.send = (lambda t: 0.0, lambda t: 0.0)

    def slope(self, q):
        h, d = self.h, np.empty_like(q)
        d[3:-1] = (3 * q[4:] + 10 * q[3:-1] - 18 * q[2:-2] + 6 * q[1:-3] - q[:-4]) / (12 * h)
        d[1] = (-3 * q[0] - 10 * q[1] + 18 * q[2] - 6 * q[3] + q[4]) / (12 * h)
        d[2] = (q[0] - 8 * q[1] + 8 * q[3] - q[4]) / (12 * h)
        d[-1] = (25 * q[-1] - 48 * q[-2] + 36 * q[-3] - 16 * q[-4] + 3 * q[-5]) / (12 * h)
        d[0] = 0
        return d

    def rate(self, y):
        r, u, w, x, k, p, m = y
        c, v = (0.99 if MUT.get("lines") else 1.0) * self.c, 1 / (y[3] * r ** 3)
        push, flow, g = (p + m) * v, (p - m) * v, (1 + u * u - w * w) / r ** 2
        ud = -g * r + c / r ** 5 - r * push / 3
        o = np.empty_like(y)
        o[0], o[1], o[2], o[3] = u, ud, r * flow / 3, k * x
        o[4] = -k * k - 2 * ud / r + g - 2 / 3 * (self.dust * v + push) - 5 * c / r ** 6
        o[5], o[6] = -self.slope(p / x) - k * p, -self.slope((m / x)[::-1])[::-1] - k * m
        return o

    def enter(self, t, y):
        y[5, 0] = 1.5 * self.send[0](t) * y[3, 0] / (-y[2, 0] - y[1, 0])
        y[6, -1] = 1.5 * self.send[1](t) * y[3, -1] / (y[2, -1] - y[1, -1])
        return y

    def to(self, end, cfl=0.9):
        while self.t < end - 1e-12:
            d, y, t = min(cfl * self.h * self.y[3].min(), end - self.t), self.y, self.t
            if not d > 1e-6:
                return False
            k1 = self.rate(y)
            k2 = self.rate(self.enter(t + d / 2, y + d / 2 * k1))
            k3 = self.rate(self.enter(t + d / 2, y + d / 2 * k2))
            k4 = self.rate(self.enter(t + d, y + d * k3))
            self.y, self.t = self.enter(t + d, y + d / 6 * (k1 + 2 * k2 + 2 * k3 + k4)), t + d
        return True

    def weights(self):
        r, u, w = self.y[:3]
        m = r ** 2 * (1 - w ** 2 + u ** 2) + self.c / r ** 2
        return m[0], m[-1]


def pulse(e, span):
    return lambda t: e * (1 - math.cos(2 * math.pi * t / span)) / span if 0 < t < span else 0.0


def n2():
    s, least = Throat(1.0, 0.5, 1.5, 61), 9.0
    s.send = (pulse(1.0, 150.0), lambda t: 0.0)
    for k in range(1, 17):
        s.to(10.0 * k)
        least = min(least, s.y[0].min())
    m1, m2 = s.weights()
    before = math.acos(0.25) + math.acos(0.75)
    return m1, m2, least, math.acos(m1 / 2) + math.acos(m2 / 2) - before


def n3(th=0.4, span=300.0):
    m = 2 * math.cos(th)
    s, seen = Throat(1.0, m, m, 41), []
    s.send = (pulse(1.0, span), pulse(1.0 if MUT.get("matched") else 1 - 1e-3, span))
    for k in range(1, 41):
        t = k * span / 40
        if not s.to(t):
            break
        m1, m2 = s.weights()
        seen.append((t / span - math.sin(2 * math.pi * t / span) / 2 / math.pi, abs(m1 - m2) / 2))
    o = np.array(seen)
    k = (o[:, 1] > 2e-3) & (o[:, 1] < 2e-2) & (o[:, 0] > 0.15)
    return 1 / np.polyfit(o[k, 0], np.log(o[k, 1]), 1)[0] / th ** 2 if k.sum() > 2 else 0.0


# ---------------------------------------------------------------------------------------------------- N4, N5
def ripple_rows(r, w, a0, a1, a2, rh, s, lap):
    """d/dx of (S, F, b, b') for growth exp(s t) and lap = l (l + 2), the clock's ripple N taken from the constraint.
    The metric: -A^2 (1 + 2 N Y) dt^2 + 2 S Y dt dx + (1 - 2 (N + F) Y) dx^2 + r^2 (1 + 2 F Y) dOm; b the lines' ripple;
    a0, a1, a2 = A, A', A''; rh the dust.  Derived in edge1.py, edge2.py of the _work folder; checked there against a second gauge"""
    x, r4, r6 = s * s, r ** 4, r ** 6
    d, al = 2 * a0 ** 2 * rh - 3 * x, a1 / a0
    z = 0 * s
    m = [[2 * a0 ** 2 * rh / s - 2 * s, -w / r - al, 2 * s, 12 * s / r4, z],
         [(3 * w * x - w * rh * a0 ** 2 - a0 * a1 * rh * r) / (r * d),
          s * (-24 * a0 - 3 * a0 * lap * r4 + 18 * a1 * w * r ** 5 + 6 * a2 * r6 - r6 * a0 * rh) / (6 * r6 * a0 * d),
          (-2 * a0 ** 3 * w * rh + 6 * a0 * w * x - 3 * x * a1 * r - rh * a0 ** 2 * a1 * r) / (r * a0 * d), z,
          -6 * rh * a0 ** 2 / (r4 * d)],
         [z, z, z, z, 1 + z], [z, z, 4 / r ** 2 + z, lap / r ** 2 + x / a0 ** 2, w / r - al + z]]
    top = (-3 * lap * x * a0 * r4 - 18 * a0 * x + 12 * a0 ** 3 * rh - 27 * x * a1 * w * r ** 5 + 18 * a0 * x * r4
           - 9 * a0 * r4 * w ** 2 * x + 2 * lap * r4 * rh * a0 ** 3 + 6 * rh * a0 ** 3 * w ** 2 * r4
           + 15 * a1 * w * r ** 5 * rh * a0 ** 2 - 12 * rh * a0 ** 3 * r4 + 3 * a1 ** 2 * r6 * a0 * rh)
    n = -top / (r6 * d * a0)
    cs = -s / (2 * r6 * d * a0 ** 2) * (
        -6 * a1 * a2 * r6 + 3 * lap * r4 * a0 * a1 + 9 * x * w * r ** 5 - 6 * rh * a0 ** 2 * w * r ** 5
        - 18 * w * r ** 5 * a1 ** 2 + 24 * a0 * a1 + a1 * r6 * a0 * rh)
    cf = (x * r6 * (9 * x - 6 * rh * a0 ** 2) - 24 * a0 ** 2 * d + 2 * d * a0 ** 2 * r4 * (6 - lap)
          + a0 ** 2 * r4 * (-3 * rh * r ** 2 * a1 ** 2 + 36 * x * w ** 2 - 12 * rh * a0 ** 2 * w ** 2
                            - 12 * rh * a1 * r * a0 * w)
          + x * r4 * (27 * a0 * a1 * r * w - 18 * a0 ** 2 * w ** 2 - 9 * r ** 2 * a1 ** 2)) / (r6 * a0 ** 2 * d)
    cp = 18 * (3 * w * x - a0 * rh * (a1 * r + 2 * a0 * w)) / (d * r ** 5)
    con = [cs, cf, -6 * lap / r6 + z, cp]
    col = [2 * a0 ** 2 * rh / s - 2 * s, (3 * w * x - w * rh * a0 ** 2 - a0 * a1 * rh * r) / (r * d), z, z]
    out = np.empty((len(s), 4, 4), complex)
    for i in range(4):
        for k in range(4):
            out[:, i, k] = m[i][k + 1] - col[i] * con[k] / n
    return out


def empty(r, cth):
    """outside the dust: A = sqrt(f)/sin th and its two slopes, r' = sqrt(f)"""
    m = 2 * cth
    f, f1, f2 = 1 - m / r ** 2 + 1 / r ** 4, 2 * m / r ** 3 - 4 / r ** 5, -6 * m / r ** 4 + 20 / r ** 6
    k, w = 1 / math.sqrt(1 - cth ** 2), math.sqrt(f)
    return w, w * k, k * f1 / 2, k * w * f2 / 2


def runge(f, y, a, m, b, h):
    k1 = f(a, y)
    k2 = f(m, y + h / 2 * k1)
    k3 = f(m, y + h / 2 * k2)
    y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + f(b, y + h * k3))
    return y / np.abs(y).max(axis=(1, 2))[:, None, None]


def leaving(r, cth, sg, lap, order, h=0.02):
    """far out, the two waves that leave: (F, b') from (S, b), to a set order in 1/r"""
    w, a, a1, a2 = empty(r, cth)
    p = [0, 2, 1, 3]
    m = ripple_rows(r, w, a, a1, a2, 0.0, sg, lap)[:, p][:, :, p]
    if order == 0:
        out = []
        for k, one in enumerate(m):
            e, v = np.linalg.eig(one)
            v = v[:, np.argsort(np.abs(e + sg[k] / a))[:2]]
            out.append(v[2:] @ np.linalg.inv(v[:2]))
        return np.array(out)
    slope = leaving(r * (1 + h), cth, sg, lap, order - 1) - leaving(r * (1 - h), cth, sg, lap, order - 1)
    slope = slope / (2 * h * r) * w
    z, two = leaving(r, cth, sg, lap, order - 1), np.eye(2)
    aa, ab, ba, bb = m[:, :2, :2], m[:, :2, 2:], m[:, 2:, :2], m[:, 2:, 2:]
    for _ in range(4):
        left = ba + bb @ z - z @ aa - z @ ab @ z - slope
        big = np.einsum("nij,kl->nikjl", bb - z @ ab, two) - np.einsum("ij,nlk->nikjl", two, aa + ab @ z)
        z = z - np.linalg.solve(big.reshape(-1, 4, 4), left.reshape(-1, 4, 1)).reshape(-1, 2, 2)
    return z


def ripple(th, l, sg, inner=300, q=0.02, far=30.0):
    """a number that is nought where a ripple with l lobes grows at the rate sg (alike on the two sides)"""
    sg = np.asarray(sg, complex)
    lap, cth, sth, one = l * (l + 2.0), math.cos(th), math.sin(th), np.eye(4)
    rb, size = cth ** -0.5, np.abs(sg)
    start = max(far * max(1, l / 3) / (sth * size.min()), 20.0)
    y = np.empty((len(sg), 4, 2), complex)
    y[:, [0, 2]], y[:, [1, 3]] = np.eye(2), leaving(start, cth, sg, lap, 2)
    g = [0.0]
    while g[-1] < start - rb:
        r = rb + g[-1]
        g.append(g[-1] + min(q * (g[-1] + 0.3 * sth), 0.25 / (size.max() * sth)
                             * math.sqrt(max(1 - 2 * cth / r ** 2 + 1 / r ** 4, sth ** 2))))
    g[-1] = start - rb

    def out(r, y):
        w, a, a1, a2 = empty(r, cth)
        return (ripple_rows(r, w, a, a1, a2, 0.0, sg, lap) + (sg / a)[:, None, None] * one) @ y / w
    for r1, r2 in zip(g[:0:-1], g[-2::-1]):
        r1, r2 = rb + r1, rb + r2 + 1e-13
        y = runge(out, y, r1, (r1 + r2) / 2, r2, r2 - r1)
    ph = np.linspace(0, th, 20001)
    f = 0.5 * np.cos(ph) ** -1.5
    xb = float(np.sum((f[1:] + f[:-1]) / 2) * (ph[1] - ph[0]))
    u = np.linspace(0, 1, 2 * inner + 1)
    x = xb * (u - 0.25j * np.sin(np.pi * u))                              # a path that keeps off the dust's own pace
    rr, ww = [1 + 0j], [0j]
    for k in range(2 * inner):
        h, a, b = (x[k + 1] - x[k]) / 3, rr[-1], ww[-1]
        for _ in range(3):
            k1 = (b, 2 / a ** 5)
            k2 = (b + h / 2 * k1[1], 2 / (a + h / 2 * k1[0]) ** 5)
            k3 = (b + h / 2 * k2[1], 2 / (a + h / 2 * k2[0]) ** 5)
            k4 = (b + h * k3[1], 2 / (a + h * k3[0]) ** 5)
            a, b = (a + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
                    b + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
        rr.append(a)
        ww.append(b)
    grain = 6 if MUT.get("plus") else -6

    def dusty(i, y):
        return ripple_rows(rr[i], ww[i], 1.0, 0.0, 0.0, grain / rr[i] ** 6, sg, lap) @ y
    for k in range(2 * inner, 0, -2):
        y = runge(dusty, y, k, k - 1, k - 2, x[k - 2] - x[k])
    return y[:, 0, 0] * y[:, 3, 1] - y[:, 0, 1] * y[:, 3, 0]


def root(th, l, z, **kw):
    for _ in range(25):
        v = ripple(th, l, [z, z + 1e-5, z - 1e-5], **kw)
        d = v[0] / ((v[1] - v[2]) / 2e-5)
        d = d if abs(d) < 0.05 else d / abs(d) * 0.05
        z -= d
        if abs(d) < 1e-9:
            return z
    return complex("nan")


def n4():
    wide = math.radians(80)
    return root(wide, 3, 0.25 + 1.8j), root(wide, 2, 0.03 + 1.17j)


def n5():
    deg = math.radians
    three = root(deg(16), 3, -5e-5 + 2.4j)
    a = root(deg(10), 2, 4.9e-6 + 1.936j, q=0.01, inner=600)
    b = root(deg(8), 2, 6.5e-7 + 1.9577j, q=0.01, inner=600)
    return three, a, b, math.log(a.real / b.real) / math.log(math.sin(deg(10)) / math.sin(deg(8)))


# ---------------------------------------------------------------------------------------------------- N6
def ghost_still(q, x):
    """a ghost field with lines, alike on both sides: r, ln A^2, the field, on the points x >= 0"""
    k = 1 - q

    def f(y):
        r2 = 2 * k / y[0] ** 5 + y[1] * y[3]
        return np.array([y[1], r2, y[3], -3 * r2 / y[0] + 6 * k / y[0] ** 6 + 8 * q * math.exp(y[2]) / y[0] ** 6,
                         math.sqrt(k) / y[0] ** 3])
    y, out = np.array([1.0, 0, 0, 0, 0]), []
    out.append(y)
    for a, b in zip(x, x[1:]):
        h = (b - a) / 4
        for _ in range(4):
            k1 = f(y)
            k2 = f(y + h / 2 * k1)
            k3 = f(y + h / 2 * k2)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + f(y + h * k3))
        out.append(y)
    return np.array(out).T


def ghost_run(q, span, n, push):
    """two light directions u, v: the square 0..span, its two near edges given; returns the middle's radius"""
    s = np.linspace(0, span, n + 1)
    d = s[1]
    st = ghost_still(q, s / 2)
    bump = lambda t: push * np.exp(-((t - 1) / 0.5) ** 2)
    edge = []
    for sign in (1, -1):                                                  # the edge towards v, then the one towards u
        g = lambda t: sign * np.interp(t, s, st[4]) + (bump(t) if sign > 0 else 0)
        half = (s[1:] + s[:-1]) / 2
        a1 = np.interp(np.concatenate([s, half]), s, st[3]) / 2
        gs = (sign * np.interp(np.concatenate([s, half]), s, math.sqrt(1 - q) / st[0] ** 3) / 2
              + (-(2 * (np.concatenate([s, half]) - 1) / 0.25) * bump(np.concatenate([s, half])) if sign > 0 else 0))
        r, p, rs = 1.0, 0.0, [1.0]
        for i in range(n):
            f = lambda r, p, j: (p, p * a1[j] + 2 * r * gs[j] ** 2)
            k1 = f(r, p, i)
            k2 = f(r + d / 2 * k1[0], p + d / 2 * k1[1], n + 1 + i)
            k3 = f(r + d / 2 * k2[0], p + d / 2 * k2[1], n + 1 + i)
            k4 = f(r + d * k3[0], p + d * k3[1], i + 1)
            r, p = (r + d / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
                    p + d / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
            rs.append(r)
        edge.append(np.array([np.array(rs), st[2], g(s)]))
    old, now, mid = None, np.array([edge[0][:, :1]]).reshape(3, 1), [1.0]
    for k in range(1, 2 * n + 1):                                         # slices i + j = k
        lo, hi = max(0, k - n), min(k, n)
        new = np.empty((3, hi - lo + 1))
        off = max(0, k - 1 - n)
        i = np.arange(lo, hi + 1)
        inside = (i > 0) & (i < k)
        if k <= n:
            new[:, 0], new[:, -1] = edge[0][:, k], edge[1][:, k]
        if k > 1:
            j = i[inside]
            east, west = now[:, j - 1 - off], now[:, j - off]              # (i-1, j) and (i, j-1)
            south = old[:, j - 1 - max(0, k - 2 - n)]
            north = east + west - south
            for _ in range(3):
                c = (north + east + west + south) / 4
                du, dv = (north - east + west - south) / 2 / d, (north - west + east - south) / 2 / d
                om, r = np.exp(c[1]), c[0]
                cube = -(om / 2) * (3 * r - 3 * q / r ** 3)
                bend = (cube - 6 * r * du[0] * dv[0]) / (3 * r ** 2)
                sign = -1 if MUT.get("plain") else 1
                north = np.array([
                    np.cbrt(east[0] ** 3 + west[0] ** 3 - south[0] ** 3 + d * d * cube),
                    east[1] + west[1] - south[1]
                    + d * d * (-3 * bend / r + sign * 6 * du[2] * dv[2] - 2 * q * om / r ** 6),
                    east[2] + west[2] - south[2] - d * d * 1.5 / r * (du[0] * dv[2] + dv[0] * du[2])])
            new[:, inside] = north
        old, now = now, new
        if k % 2 == 0:
            mid.append(now[0, k // 2 - lo])
    return s, np.array(mid)


def n6():
    s, a = ghost_run(0.0, 3.6, 500, 1e-4)
    d = a - ghost_run(0.0, 3.6, 500, -1e-4)[1]
    one = np.polyfit(s[330:470], np.log(np.abs(d[330:470])), 1)[0]
    s, a = ghost_run(0.25, 7.0, 900, 3e-4)
    d = a - ghost_run(0.25, 7.0, 900, -3e-4)[1]
    y, q = d[380:760], 40
    c = np.linalg.lstsq(np.array([y[q:-q], y[:-2 * q]]).T, y[2 * q:], rcond=None)[0]
    two = np.log(np.roots([1, -c[0], -c[1]]).astype(complex)) / (q * s[1])
    return one, two[np.argmax(two.imag)]


# ---------------------------------------------------------------------------------------------------- N7
def n7():
    sys.path.insert(0, os.path.join(REPO, "tools"))
    import populate as pop
    keep, off, n, filled, blank = pop.H_COEFF, 0, 0, 0, 0
    pop.H_COEFF = 0.55 if MUT.get("coefficient") else keep
    with open(os.path.join(REPO, "drive", "The Method Materials", "COORDINATES-2_13.csv"), encoding="utf-8") as h:
        for r in csv.DictReader(h):
            if r["grade"] != "computed":
                continue
            z, c, l = int(r["Z"]), int(r["charge"]), int(r["l"])
            d = pop.channel_delta(z, c, l, "aufbau")
            if z <= 118:
                n, off = n + 1, max(off, abs(d - float(r["delta"])))
            else:
                blank, filled = blank + (float(r["delta"]) == 0), filled + (abs(d) > 5e-5)
    first = [round(pop.channel_delta(119, 1, l, "aufbau"), 2) for l in range(5)]
    pop.H_COEFF = keep
    return n, off, blank, filled, first


# ---------------------------------------------------------------------------------------------------- N8
def n8(seed=801.7):
    lam = (64 * math.pi ** 2 / 3) ** (1 / 3) / math.sqrt(seed)
    x = np.cos(np.pi * np.arange(25) / 24)
    even = np.array([0 if k % 2 else 1 / (1 - k * k) for k in range(25)], float)
    area = np.linalg.solve(np.cos(np.outer(np.arccos(np.clip(x, -1, 1)), np.arange(25))).T, even)
    v = np.linspace(0.5, 3.5, 6001)
    al, w = np.pi * (v - 0.5) / 3, np.pi / 3
    e0, e1 = np.sin(al) ** 4, 4 * np.sin(al) ** 3 * np.cos(al) * w
    sn, cs = np.sin(v / lam), np.cos(v / lam)
    if MUT.get("phase"):
        lam *= 2
    f, g = lam * e1 * sn + e0 * cs, lam * e1 * cs - e0 * sn
    c2, s2 = (1 + x) / 2, (1 - x) / 2
    h = np.sqrt(2 / (1 + x ** 2))
    p = (2 * c2 * h * g[:, None] - s2 * h * f[:, None]) / 3
    q = (2 * s2 * h * f[:, None] - c2 * h * g[:, None]) / 3
    rate = 4 / 3 * ((p * p + p * q + q * q) @ area)
    return 1 + float(np.sum((rate[1:] + rate[:-1]) / 2) * (v[1] - v[0]))


# ---------------------------------------------------------------------------------------------------- N9
def n9(n=18, l=2):
    """phi = exp(s T) y^(3/2) u(y), y = 1/r, on slices T that lean out to the far light: a square problem in s"""
    t = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.hstack([2, np.ones(n - 1), 2]) * (-1) ** np.arange(n + 1)
    m = np.tile(t, (n + 1, 1)).T
    d = np.outer(c, 1 / c) / (m - m.T + np.eye(n + 1))
    d, y, one, dg = 2 * (d - np.diag(d.sum(1))), (t + 1) / 2, np.eye(n + 1), np.diag
    f, lap = 1 - y ** 2, l * (l + 2) * (-1 if MUT.get("lobes") else 1)
    a0 = (dg(f * y ** 2) @ d @ d + dg(5 * f * y - 2 * y ** 3 - 3 * f * y) @ d
          + dg(f * 15 / 4 - 1.5 * (2 * y ** 2 + 3 * f) - lap))
    lean = 2 * (1 + y ** 2)
    a1 = -2 * d + dg(2 * f * lean) @ d + dg(4 * f * y - 2 * y * lean)
    a2 = dg(-4 * (1 + y ** 2) * y ** 2)
    s = 1.37
    big = a0 + s * a1 + s * s * a2
    mu = np.linalg.eigvals(np.block([[-np.linalg.solve(big, a1 + 2 * s * a2), -np.linalg.solve(big, a2)],
                                     [one, 0 * one]]))
    w = s + 1 / mu[np.abs(mu) > 1e-6]
    return w[np.argmin(np.abs(w - (-0.3575 + 1.5106j)))], float(w.real.max())


# ----------------------------------------------------------------------------------------------------
def checks(only=None):
    out = []

    def want(k):
        return only is None or k in only
    if want("N1"):
        v = n1()
        out.append(("N1", "the thick holder solves the equations: what is left over is %s" % v, all(q == 0 for q in v)))
    if want("N2"):
        m1, m2, least, slip = n2()
        out.append(("N2", "a README through its own size: ours 0.5 to %.4f, theirs 1.5 to %.4f, least radius %.4f, "
                    "th1 + th2 off by %.0e" % (m1, m2, least, slip),
                    abs(m1 - 1.5) < 2e-3 and abs(m2 - 0.5) < 2e-3 and 0.99 < least < 1.001))
    if want("N3"):
        v = n3()
        out.append(("N3", "a lean grows by e for each %.3f th^2 E that goes over" % v, abs(v - 1) < 0.15))
    if want("N4"):
        a, b = n4()
        out.append(("N4", "ripples of the wide holder: three lobes %.4f %+.4fi, two lobes %.4f %+.4fi" % (
            a.real, a.imag, b.real, b.imag), abs(a - (0.2536 + 1.8012j)) < 1e-3 and abs(b - (0.0307 + 1.1685j)) < 1e-3))
    if want("N5"):
        three, a, b, p = n5()
        out.append(("N5", "nearly shut: three lobes %.1e at 16 degrees; two lobes %.2e at 10, %.2e at 8, as th^%.2f" % (
            three.real, a.real, b.real, p), three.real < 0 and abs(p - 9.2) < 0.2 and abs(a.real / 4.95e-6 - 1) < 0.03))
    if want("N6"):
        a, b = n6()
        out.append(("N6", "a ghost field grows: %.3f without lines, %.3f %+.3fi with Q = 1/4" % (a, b.real, b.imag),
                    abs(a - 1.73) < 0.04 and abs(b - (0.847 + 1.071j)) < 0.05))
    if want("N7"):
        n, off, blank, filled, first = n7()
        out.append(("N7", "O118: %d computed rows given back to %.0e; %d blanks, %d get a shift; 119: %s" % (
            n, off, blank, filled, first), n == 100041 and off < 5.1e-6 and blank == 3504 and filled == 1744))
    if want("N8"):
        v = n8()
        out.append(("N8", "O115: the weight from the data alone %.5f" % v, abs(v - 1.20246) < 2e-5))
    if want("N9"):
        w, top = n9()
        out.append(("N9", "O119: ring %.4f %+.4fi, fastest growth %.0e" % (w.real, w.imag, top),
                    abs(w - (-0.3575 + 1.5106j)) < 2e-4 and top < 1e-6))
    return out


MUTANTS = (("dust", "N1"), ("lines", "N2"), ("matched", "N3"), ("plus", "N4"), ("plus", "N5"), ("plain", "N6"),
           ("coefficient", "N7"), ("phase", "N8"), ("lobes", "N9"))


def main(argv):
    import warnings
    warnings.filterwarnings("ignore")
    if "--mutants" in argv:
        good = True
        for name, k in MUTANTS:
            MUT.clear()
            MUT[name] = True
            try:
                caught = not all(q[2] for q in checks((k,)))
            except (ValueError, ZeroDivisionError, FloatingPointError, np.linalg.LinAlgError, IndexError, TypeError):
                caught = True
            good &= caught
            print("mutant %-12s %s %s" % (name, k, "caught" if caught else "MISSED"), flush=True)
        MUT.clear()
        return 0 if good else 1
    ok = True
    for k, words, good in checks():
        ok &= good
        print("[%s] %s %s" % ("ok" if good else "FAIL", k, words), flush=True)
    print("open_numerics_761.py: %s" % ("all checks pass" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
