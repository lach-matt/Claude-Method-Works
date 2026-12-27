#!/usr/bin/env python3
"""check_face_793.py: second reader of FACE-793.md (item 793).  Own code; nothing imported from the page or its script.

Units: c = the door's or the hole's radius = 1, light = 1, G5 = 1; E = 3 pi/8 is the weight of an empty hole of radius 1.
Shape A: ds2 = -f dv2 + 2 dv dx + R2 dOmega3, R2 = x2 + 1, f = 1 - m/R2.  Shape B: ds2 = -dt2 + (dx - V dt)2.
  exact: k1 k2 k4 k6 k7 k12.  computed: k3 k5 k8 k9 k10 (rays, own amounts).  estimate: k11 k13 (lean on read numbers).
  read: writes 4e25 to 9.3e28 clocks; E = 4.1e27 quanta; ajar by 2e-17, 4e-19; the README's colour 1.03/c.
  assumed: rays of light, no waves (but k8); doors whose shape is given, not held; a flow with one axis.
Run: python3 check_face_793.py [--selftest | --mutants]      (numpy, sympy; each under a minute)
"""
import math
import sys
import time

import numpy as np
import sympy as sp

PI = math.pi
E1 = 3 * PI / 8


# ------------------------------------------------------------------ shape A
def k1(mut=False):
    """A's bill: at the neck's area pi E; on the spheres the light really crosses 4 E at least, A's own endless"""
    x = np.linspace(-60, 60, 240001)
    dx = x[1] - x[0]

    def both(R1):                                                                 # R' given, runs from -1 to 1
        R = np.cumsum(R1) * dx
        R = R - R.min() + 1
        R2 = np.gradient(R1, dx)
        return 2 * (R2 / R).sum() * dx, 2 * (R2 * R**2).sum() * dx                # in E: at the neck's area; on spheres
    neck, own = both(x / np.sqrt(x * x + 1))
    ok = abs(neck - PI) < .05 and abs(own - 4 * math.asinh(60)) < .1
    rows = [both(np.tanh(x / w)) for w in (.02, .1, .5)]
    if mut:
        rows = [(b, a) for a, b in rows]
    ok &= all(b >= 4 - 1e-3 >= 4 - .01 and a <= 4 + .02 for a, b in rows) and rows[0][1] < rows[1][1] < rows[2][1]
    return ok, "A: %.2f E at the neck's area; on its own spheres 4 arsinh X = %.0f E out to 10 c, no end; " \
        "rounded joins %.2f, %.2f, %.2f E" % (neck, 4 * math.asinh(10), *[b for _, b in rows])


def k2(mut=False):
    """A: the two faces are born at the turn; crossing light meets nought there; no clock turns its direction"""
    x, d = sp.symbols('x d', real=True)
    R = sp.sqrt(x**2 + 1)
    f = 1 - (1 + d) / R**2
    ok = sp.simplify(f.subs(x, sp.sqrt(d))) == 0 and sp.simplify(f.subs(x, -sp.sqrt(d))) == 0
    l = lambda g: f / 2 * sp.diff(g, x)                                           # light against the README
    kap = sp.diff(f, x) / 2
    Tll = sp.simplify(-3 * (l(l(R)) - kap * l(R)) / R)                            # 8 pi T(l, l), still shape
    ok &= sp.simplify(Tll.subs(d, 0).subs(x, 0)) == 0
    sgn = lambda xx, dd: (float(l(R).subs({x: xx, d: dd})), float(-sp.diff(R, x).subs(x, xx)))
    a, b = sgn(.1, .04), sgn(-.1, .04)                                            # just inside, either side
    if mut:
        a, b = b, a
    ok &= a[0] < 0 and a[1] < 0 and b[0] > 0 and b[1] > 0
    gvv = [float((-f).subs({d: 0, x: k})) for k in (3, -3)]
    ok &= gvv[0] < 0 and gvv[1] < 0                                               # the still clock runs on, both sides
    return ok, "faces at x = +-root(d); all light closes in at x > 0, spreads at x < 0; T(l,l) = 0 at the turn " \
        "when m = 1; g_vv = %.1f on both sides: time's direction doesn't flip" % gvv[0]


def k3(mut=False):
    """A: every passage at the turn lies on one and the same ray to us: one stroke; and the time to theirs"""
    top = .8 if mut else 1.
    st = lambda u: 0. if u <= 0 else 1. if u >= 1 else u * u * (3 - 2 * u)
    m = lambda v: top * (st(v / 3) - st((v - 33) / 3))
    seen = []
    for v0 in (4., 12., 20., 32.):
        x, v, h = 0., v0, .01
        F = lambda x, v: .5 * (1 - m(v) / (x * x + 1))
        while x < 4:
            a = F(x, v); b = F(x + h / 2 * a, v + h / 2)
            c = F(x + h / 2 * b, v + h / 2); d = F(x + h * c, v + h)
            x += h / 6 * (a + 2 * b + 2 * c + d); v += h
        seen.append(v)
    cross = 2 * (3 - 1 / 3)                                                       # x* = x - 1/x exactly for m = 1
    return max(seen) - min(seen) < .02, "sent 28 clocks apart, seen from here within %.2f; from 3 c here to 3 c there " \
        "%.1f clocks, both far clocks set by v (the page's 3.5 stands in no check)" % (max(seen) - min(seen), cross)


# ------------------------------------------------------------------ shape B: Ricci tensor from the flow
def k4(mut=False):
    """the flow law for the Ricci tensor against brute force, 4 + 1 dimensions, a flow without symmetry, moving"""
    t, a, b, c, d = sp.symbols('t a b c d')
    X, x, q = [t, a, b, c, d], [a, b, c, d], sp.Rational
    V = [a * b / 3 + t * c / 2 + q(1, 4), a - d * d / 5 + t / 3, b * c / 2 - q(1, 3) * a, t * d + a * c / 4 - q(1, 7)]
    n = 5
    g = sp.eye(5); g[0, 0] = -1 + sum(v * v for v in V)
    gi = sp.eye(5); gi[0, 0] = -1
    for i in range(4):
        g[0, i + 1] = g[i + 1, 0] = -V[i]
        gi[0, i + 1] = gi[i + 1, 0] = -V[i]
        for j in range(4):
            gi[i + 1, j + 1] = int(i == j) - V[i] * V[j]
    dg = [[[sp.diff(g[i, j], X[k]) for k in range(n)] for j in range(n)] for i in range(n)]
    G = [[[sp.expand(sum(gi[p, e] * (dg[e][i][j] + dg[e][j][i] - dg[i][j][e]) for e in range(n)) / 2)
           for j in range(n)] for i in range(n)] for p in range(n)]
    pt = dict(zip(X, (q(1, 3), q(1, 5), q(-2, 7), q(1, 2), q(3, 11))))
    N = [[[G[p][i][j].subs(pt) for j in range(n)] for i in range(n)] for p in range(n)]

    def ric(i, j):
        s = 0
        for p in range(n):
            s += sp.diff(G[p][i][j], X[p]).subs(pt) - sp.diff(G[p][i][p], X[j]).subs(pt)
            s += sum(N[p][p][e] * N[e][i][j] - N[p][j][e] * N[e][i][p] for e in range(n))
        return s
    Rc = sp.Matrix(5, 5, lambda i, j: ric(min(i, j), max(i, j)))
    u = sp.Matrix([1] + [v.subs(pt) for v in V])
    K = [[(sp.diff(V[i], x[j]) + sp.diff(V[j], x[i])) / 2 for j in range(4)] for i in range(4)]
    th = sum(K[i][i] for i in range(4))
    D = lambda f: sp.diff(f, t) + sum(V[k] * sp.diff(f, x[k]) for k in range(4))
    s = lambda f: sp.sympify(f).subs(pt)
    bad = abs(s(-D(th) - sum(K[i][j]**2 for i in range(4) for j in range(4))) - (u.T * Rc * u)[0])
    for i in range(4):
        bad += abs(s(sum(sp.diff(K[i][j], x[j]) for j in range(4)) - sp.diff(th, x[i])) - (u.T * Rc)[i + 1])
        for j in range(i, 4):
            F = D(K[i][j]) + (0 if mut else th * K[i][j]) + sum(
                K[k][j] * sp.diff(V[k], x[i]) + K[i][k] * sp.diff(V[k], x[j]) - 2 * K[i][k] * K[k][j] for k in range(4))
            bad += abs(s(F) - Rc[i + 1, j + 1])
    return bad == 0, "all 15 parts agree, difference %s" % ('0' if bad == 0 else '%.2f' % float(bad))


def flow_ricci(A, Az, Ar, Azz, Azr, Arr, B, Bz, Br, Bzz, Bzr, Brr, r):
    """V = A along z, B outward in the other three directions"""
    zz, zr, rr, ff = Az, (Ar + Bz) / 2, Br, B / r
    th, fz, fr = zz + rr + 2 * ff, Bz / r, (Br - B / r) / r
    tz, tr, qz, qr = Azz + Bzr + 2 * fz, Azr + Brr + 2 * fr, (Azr + Bzz) / 2, (Arr + Bzr) / 2
    D = lambda p, q: A * p + B * q
    sq = zz**2 + rr**2 + 2 * ff**2 + 2 * zr**2
    return (-D(tz, tr) - sq, Azz + qr + 2 * zr / r - tz, qz + Brr + 2 * (rr - ff) / r - tr,
            D(Azz, Azr) + th * zz + 2 * (zz * Az + zr * Bz) - 2 * (zz**2 + zr**2),
            D(qz, qr) + th * zr + zr * Az + rr * Bz + zz * Ar + zr * Br - 2 * zr * (zz + rr),
            D(Bzr, Brr) + th * rr + 2 * (zr * Ar + rr * Br) - 2 * (zr**2 + rr**2),
            D(fz, fr) + th * ff, th**2 - sq)


def worst(uu, uz, ur, zz, zr, rr, ff):
    """least of Ric(k,k) over all directions of light k = rider + unit vector (secular equation, no grid)"""
    d, m, ph = np.sqrt(((zz - rr) / 2)**2 + zr**2), (zz + rr) / 2, .5 * np.arctan2(2 * zr, zz - rr)
    l1, l2 = m - d, m + d
    q2, q1 = uz * np.cos(ph) + ur * np.sin(ph), ur * np.cos(ph) - uz * np.sin(ph)
    lm = np.minimum(l1, ff)
    lo, hi = lm - np.sqrt(uz**2 + ur**2) - 1e-300, lm.copy()
    with np.errstate(all='ignore'):
        for _ in range(45):
            mu = (lo + hi) / 2
            big = np.nan_to_num(q1**2 / (l1 - mu)**2 + q2**2 / (l2 - mu)**2, nan=1e99, posinf=1e99) > 1
            hi, lo = np.where(big, mu, hi), np.where(big, lo, mu)
        n1, n2 = [np.nan_to_num(k, nan=0, posinf=0, neginf=0) for k in (-q1 / (l1 - mu), -q2 / (l2 - mu))]
    s = np.maximum(0, 1 - n1**2 - n2**2)
    n1b = np.where(n1 < 0, -1, 1) * np.sqrt(n1**2 + s)
    low = uu + 2 * (q1 * n1 + q2 * n2) + l1 * n1**2 + l2 * n2**2 + ff * s
    return np.where(l1 < ff, uu + 2 * (q1 * n1b + q2 * n2) + l1 * n1b**2 + l2 * n2**2, low)


def zpart(p, y, L):
    out, p = [], np.array(p, float)
    for k in range(3):
        out.append(np.polynomial.polynomial.polyval(y, p) * np.exp(-y * y) / L**k)
        p = np.polynomial.polynomial.polysub(np.polynomial.polynomial.polyder(p) if len(p) > 1 else [0.],
                                             np.polynomial.polynomial.polymul([0, 2.], p))
    return out


def door_bill(L, w, ga=(1,), pb=(0,), n=(241, 301)):
    """A = ga(y) e^-y2 h(r), B = L pb(y) e^-y2 h'(r), y = z/L, h = 1 up to r = 1 and 0 from 1 + w; amounts in E:
    riders, worst light, light that runs with the README; and the most that a README ray meets inside r < 1"""
    z, r = np.linspace(-4.5 * L, 4.5 * L, n[0]), np.linspace(1e-3, 1 + w, n[1])
    Z, X = np.meshgrid(z, r, indexing='ij')
    s = np.clip((X - 1) / w, 0, 1); on = (s > 0) & (s < 1)
    h, h1 = 1 - 10 * s**3 + 15 * s**4 - 6 * s**5, (-30 * s**2 + 60 * s**3 - 30 * s**4) / w
    h2, h3 = (-60 * s + 180 * s**2 - 120 * s**3) / w**2, (-60 + 360 * s - 360 * s**2) * on / w**3
    (g, g1, g2), (P, P1, P2) = zpart(ga, Z / L, L), [L * k for k in zpart(pb, Z / L, L)]
    R = flow_ricci(g * h, g1 * h, g * h1, g2 * h, g1 * h1, g * h2,
                   P * h1, P1 * h1, P * h2, P2 * h1, P1 * h2, P * h3, X)
    dv = 4 * PI * X**2 * (z[1] - z[0]) * (r[1] - r[0]) / E1
    up = R[0] + 2 * R[1] + R[3]
    return ((R[7] * dv).sum() / 16 / PI, (worst(*R[:7]) * dv).sum() / 8 / PI, (up * dv).sum() / 8 / PI,
            np.abs(up[:, r < .99]).max())


BEST = (.329, .541, (1, 0, -1.155, 0, -.128), (0, .544, 0, .108, 0, -.004))


def k5(mut=False):
    """B's bill again, by another road, and cheaper doors"""
    old = [door_bill(L, w) for L, w in ((.3, .5), (.7, 1.), (1.5, .5))]
    calm = door_bill(.5, 1., (1, 0, -2), (0, 0 if mut else 1))                    # the flow is a pure slope: no whirl
    best = door_bill(*BEST)
    ok = all(abs(a[1] - b) < .15 for a, b in zip(old, (-4.6, -6.8, -17.3))) and max(a[3] for a in old) < 1e-9
    ok &= abs(calm[0]) < 2e-3 and abs(calm[2]) < 5e-3 and -4 < calm[1] < -3.6 and -3.7 < best[1] < -3.3
    return ok, "the page's three: %.1f, %.1f, %.1f E (riders %.2f, %.2f, %.2f); a flow without whirl: riders %.3f, " \
        "light along the README's way %.3f, worst light %.1f E; the best I found %.1f E (riders %.2f)" % (
            *[a[1] for a in old], *[a[0] for a in old], calm[0], calm[2], calm[1], best[1], best[0])


def k6(mut=False):
    """the disc: one-way, exact; no turn of clock; a pace saved of 0.75 clocks; two caps; fast onlookers"""
    z, L, v = sp.symbols('z L v', positive=True)
    V = sp.exp(-(z / L)**2)
    ok = V.subs(z, 0) - 1 == 0                                                    # best a signal can do against it
    g_tt = -(1 - V**2)
    side = [float(g_tt.subs(L, .7).subs(z, k)) for k in (-1., -.5, .5, 1.)]
    ok &= all(k < 0 for k in side) and g_tt.subs(z, 0) == 0
    s = np.linspace(-3, 3, 60001)
    over = float((1 / (1 + (0 if mut else 1) * np.exp(-(s / .7)**2))).sum() * (s[1] - s[0]))
    ok &= abs(over - 5.25) < .01
    cap = .7 * math.sqrt(math.log(1.3))                                           # flow 1.3: where it is light's speed
    speed = lambda zz: 1.3 * math.exp(-(zz / .7)**2)
    ok &= abs(speed(cap) - 1) < 1e-12 and speed(0) > 1 and speed(1.1 * cap) < 1
    T = [[-.10, .02], [.02, .05]]                                                 # any place where T(k,k) < 0
    rush = [((T[0][0] + 2 * b * T[0][1] + b * b * T[1][1]) / (1 - b * b)) for b in (0, .9, .999)]
    ok &= rush[2] < 50 * rush[0]
    return ok, "still clock nought on the disc, forward on both sides; README 6 c in %.2f clocks, 6 without a door; " \
        "flow 1.3: black cap at -%.2f c, white at +%.2f c, one closed body, one time" % (over, cap, cap)


def k7(mut=False):
    """a real way through with a rim: two flat bulks sewn on the disc; all of its bill sits in the ring"""
    turn = 4 * PI if not mut else 3 * PI                                          # full angle once round the ring
    push = (2 * PI - turn) / (8 * PI)                                             # weight a unit of ring area
    bill = push * 4 * PI / E1
    return abs(bill + 8 / 3) < 1e-12, "ring of push %.2f/G5 (print, 4D: -1/4G), round a disc of c: %.2f E for " \
        "everyone at rest and for the worst light; nought on the disc" % (push, bill)


def k8(mut=False):
    """how much of a wave of the README's colour fits through the flat part of the disc"""
    def share(wc, n=120):
        x, w = np.polynomial.legendre.leggauss(n)
        r, w = (x + 1) / 2 * wc, w / 2 * wc
        P, Q = np.meshgrid(r, r, indexing='ij')
        K = (np.sinc((P - Q) / PI) - (0 if mut else 1) * np.sinc((P + Q) / PI)) / PI
        return np.linalg.eigvalsh(np.sqrt(w)[:, None] * K * np.sqrt(w)[None])[-1]
    a, b = share(1.03), share(4.)
    return abs(a - .068) < .002 and abs(b - .912) < .003, "colour 1.03/c: at most %.1f in 100; for %.0f in 100 the " \
        "disc has to be %.1f c wide, %.0f times the bill" % (100 * a, 100 * b, 4 / 1.03, (4 / 1.03)**2)


# ------------------------------------------------------------------ what drifts up
def flow(U=1.1, L=1., x0=2.4, S=1., zs=.7, Ls=1., p=8, am=0., Om=1.5, ph=0.):
    """U e^-(z/L)2 h(r) along z, S r e^-((z-zs)/Ls)2 h(r) outward, h = e^-(r/X)^p, X = x0 (1 + am sin(Om t))"""
    def f(t, z, r):
        X = x0 * (1 + am * np.sin(Om * t + ph))
        u = np.minimum((r / X)**p, 300); h = np.exp(-u)
        g, W = U * np.exp(-(z / L)**2) * h, S * r * np.exp(-((z - zs) / Ls)**2) * h
        return g, W, -2 * z / L**2 * g, -g * p * u / r, -2 * (z - zs) / Ls**2 * W, W / r * (1 - p * u)
    return f


def run(f, Y, T, dt, t=0.):
    """rays of H = |k| + V.k, four directions of space; colours kept apart as logarithms"""
    ln = np.zeros(len(Y))

    def rhs(t, Y):
        z, x, kz, kx = Y[:, 0], Y[:, 1:4], Y[:, 4], Y[:, 5:]
        r = np.sqrt((x**2).sum(1)) + 1e-12
        k, e = np.sqrt(kz**2 + (kx**2).sum(1)), x / r[:, None]
        A, B, Az, Ar, Bz, Br = f(t, z, r)
        kr = (kx * e).sum(1)
        o = np.empty_like(Y)
        o[:, 0] = A + kz / k; o[:, 1:4] = B[:, None] * e + kx / k[:, None]
        o[:, 4] = -(Az * kz + Bz * kr)
        o[:, 5:] = -(Ar * kz + Br * kr)[:, None] * e - (B / r)[:, None] * (kx - kr[:, None] * e)
        return o
    for _ in range(int(round(T / dt))):
        a = rhs(t, Y); b = rhs(t + dt / 2, Y + dt / 2 * a)
        c = rhs(t + dt / 2, Y + dt / 2 * b); d = rhs(t + dt, Y + dt * c)
        Y = Y + dt / 6 * (a + 2 * b + 2 * c + d); t += dt
        k = np.sqrt((Y[:, 4:]**2).sum(1)); Y[:, 4:] /= k[:, None]; ln += np.log(k)
    return Y, ln


def sent(rng, N, wide=1.5, slant=.5, z0=1.5):
    d = rng.normal(size=(N, 3)); q = rng.normal(size=(N, 3))
    x = d / np.linalg.norm(d, axis=1)[:, None] * wide * rng.random(N)[:, None]**(1 / 3)
    q *= (slant * rng.random(N) / np.linalg.norm(q, axis=1))[:, None]
    return np.concatenate([np.full((N, 1), z0), x, -np.sqrt(1 - (q**2).sum(1))[:, None], q], 1)


near = lambda Y: (np.abs(Y[:, 0]) < 6) & ((Y[:, 1:4]**2).sum(1) < 36)


def k9(mut=False):
    """a door that stands still: rays of nought far energy never leave, and the mean of colour^-3 stays 1 (exact law,
    tried here); 40 doors at random"""
    rng = np.random.default_rng(4)
    f, N = flow(1.3, .7, 1.3, .6, .5, .7, 4), 200000
    z, d = rng.uniform(-.7, .7, N), rng.uniform(-1.5, 1.5, (N, 3))
    r = np.sqrt((d**2).sum(1)); A, B = f(0, z, r)[:2]; v = np.sqrt(A * A + B * B); on = v > 1
    z, d, r, A, B, v = [k[on] for k in (z, d, r, A, B, v)]
    e = np.concatenate([(A / v)[:, None], (B / v / r)[:, None] * d], 1)
    g = rng.normal(size=e.shape); g -= (g * e).sum(1)[:, None] * e; g /= np.linalg.norm(g, axis=1)[:, None]
    k, w = -e / v[:, None] + np.sqrt(1 - 1 / v**2)[:, None] * g, np.sqrt(1 - 1 / v**2) / v
    Y, ln = run(f, np.concatenate([z[:, None], d, k], 1), .4, .02)
    law = (w * np.exp((-2 if mut else -3) * ln)).sum() / w.sum()
    up = (w * ln).sum() / w.sum()
    ok = abs(law - 1) < .03 and up > .02 and near(Y).all()
    stay, grow = [], []
    for i in range(3 if mut else 40):
        o = flow(rng.choice([1., 1.05, 1.2, 1.5, 2.]), rng.uniform(.4, 2), rng.uniform(.8, 2), rng.uniform(-.5, 2),
                 rng.uniform(-.5, 1.2), rng.uniform(.3, 1.5), int(rng.choice([2, 4, 8])))
        Y, a = run(o, sent(rng, 200), 25, .06); Y, b = run(o, Y, 25, .06); n = near(Y)
        light = [np.exp(np.minimum(q, 300))[n].sum() for q in (a, a + b)]
        stay.append(n.mean()); grow.append(light[1] / max(light[0], 1e-300))
    ok &= min(stay) > 0 and min(grow) > 1.2
    return ok, "mean of colour^-3 after 0.4 clocks %.3f, mean log colour +%.2f; 40 still doors: at least %.1f in 100 " \
        "of what drifts up stays, and brightens at least %.1f-fold from 25 to 50 clocks" % (
            law, up, 100 * min(stay), min(grow))


def k10(mut=False):
    """a door whose middle is always shut and whose rim breathes: does what waits slip off?"""
    am, X, rng, top, left, gone = (0. if mut else .65), 2., np.random.default_rng(3), 0., 0., 0
    shut = X * (1 - am) * math.log(1.05)**(1 / 8)                                 # out to here the flow is always over 1
    for j in range(8):                                                            # eight moments of the breath
        f = flow(U=1.05, x0=X, am=am, Om=1.8, ph=j * PI / 4)
        Y, S = sent(rng, 900), 0.                                                 # energy-weighted: bright rays are kept
        for i in range(40):
            Y, ln = run(f, Y, 1., .0833333333, t=float(i))
            w = np.exp(ln) * near(Y)
            if w.sum() == 0:
                S, gone = -99., max(gone, i + 1)
                break
            S += math.log(w.mean()); top = max(top, S)
            Y = Y[rng.choice(len(Y), len(Y), p=w / w.sum())] + 1e-4 * rng.normal(size=Y.shape)
            Y[:, 4:] /= np.linalg.norm(Y[:, 4:], axis=1)[:, None]
        Y, ln = run(f, sent(rng, 500, 3., .95, 2.5), 48., .0833333333)
        left += near(Y).mean() / 8
        if mut:
            break
    return top < 3 and left < .002, "middle always shut out to %.2f, rim from %.1f to %.1f and back in 3.5 clocks: " \
        "never more than %.0f times what was sent waits, by energy; the last of it left after %d clocks; %.2f of 100 " \
        "slow and slanting rays there after 48" % (shut, X * (1 - am), X * (1 + am), math.exp(top), gone, 100 * left)


def k11(mut=False):
    """the door ajar: at most 1/g bluer, over in pi L/root g; what it bears"""
    W, N, L, out = (4e25, 9.3e28), 4.1e27, .7, []
    for g, T in zip((2e-17, 4e-19), W):
        z = np.sinh(np.linspace(-1, 1, 200001) * math.asinh(6 / (math.sqrt(g)))) * math.sqrt(g)
        gap = g - np.expm1(-z * z) * (1 - g)                                   # 1 less the flow, exact near nought
        mid, dz = (gap[1:] + gap[:-1]) / 2, np.diff(z) * L
        load, wait = (dz / mid**2).sum(), (dz / mid).sum()
        out.append((wait, load, T / load))                                        # README streams it bears
    if mut:
        out = [(a, b, c / 100) for a, b, c in out]
    ok = abs(out[0][0] / (PI * .7 / math.sqrt(2e-17)) - 1) < .01 and out[0][2] > 1 and out[1][2] > 1
    return ok, "through after %.0e or %.0e clocks, up to 5e16 or 2.5e18 times bluer on the way; it bears a stream of " \
        "strays %.0f or %.0f times the README's own (N = %.0e quanta)" % (out[0][0], out[1][0], out[0][2], out[1][2], N)


def k12(mut=False):
    """one round face: one colour by one clock; read with the clock turned, the other colour; sewn or not"""
    R = lambda U, V: 1 - .3 * U * V                                               # near the meeting sphere
    e = 1e-6

    def colour(U, V, clock):
        a, b = (R(U + e, V) - R(U - e, V)) * clock, (R(U, V + e) - R(U, V - e)) * clock
        return 'black' if max(a, b) <= 1e-12 else 'white' if min(a, b) >= -1e-12 else 'none'
    ours, both = (0., .5), []
    sewn = (-ours[0], -ours[1])                                                   # opposite point, time turned
    both = [colour(*ours, 1), colour(*ours, -1), colour(*sewn, 1), colour(*sewn, -1)]
    if mut:
        both[1] = both[0]
    return both == ['black', 'white', 'white', 'black'], "the same piece of face: ours %s, clock turned %s; its sewn " \
        "point %s, clock turned %s; the angle never enters" % tuple(both)


def k13(mut=False):
    """a cold white face and the README's own light: 1 in 100 turned back (READ), each gaining as time^2/4"""
    t = [(12 * W / (.01 if not mut else 1e-9))**(1 / 3) for W in (4e25, 9.3e28)]
    return 3e9 < t[0] < 5e9 and 4e10 < t[1] < 6e10, "ends after %.0e clocks (shortest write), %.0e (longest)" % tuple(t)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]


def main(argv):
    t0 = time.time()
    if '--mutants' in argv:
        bad = 0
        for c in CHECKS:
            got = c(True)[0]; bad += bool(got)
            print("mutant %-4s %s" % (c.__name__, "NOT CAUGHT" if got else "caught"), flush=True)
        print("%d of %d caught, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
        return 1 if bad else 0
    good = 0
    for c in CHECKS:
        ok, txt = c(); good += bool(ok)
        print("%s %-4s %s\n          %s" % ("ok  " if ok else "FAIL", c.__name__, ' '.join(c.__doc__.split()), txt),
              flush=True)
    print("%d of %d, %.0f s" % (good, len(CHECKS), time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
