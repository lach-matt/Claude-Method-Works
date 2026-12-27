#!/usr/bin/env python3
"""face_793.py: a face that forms, stands and ends, and what then comes out (item 793, with 794).

Units: c = the hole's radius = 1, light = 1, G5 = 1.  E(r) = 3 pi r^2/8 is the weight of an empty hole of radius r in
five dimensions.  A clock is c over light's speed.  README rays run with v constant, crossing rays the other way.
  exact (sympy or closed form): m1 m2 m4 m6 m8, m10 (ball), m11 (axis).  computed (own rays): m3 m5 m7 m10 m11 m13.
  estimate: m9 m12 (they lean on read numbers).
  read in the record: a hole's life 7.9e27/2 clocks at c = a (core_792, check_core_792), writes 4e25 to 9.3e28 clocks,
  64 clocks and 4e10 clocks (WHITE-756), l5 = 1/1.5e9 (TWO-FACES-747), door ajar by 2e-17 or 4e-19 (WHITE-756), turn
  at 4.4e-5 c (OPEN-BOUNCE-761), 4.1e27 = E in hbar c/r_h (QUANTUM-767).
  assumed: round shapes, or a flow with one axis; rays of light, no waves; Einstein's law read off the shape.
Run: python3 face_793.py [--selftest | --mutants]     (numpy, sympy; each under a minute)
"""
import math
import sys

import numpy as np
import sympy as sp

PI = math.pi
E1 = 3 * PI / 8
WRITES = (4e25, 2.2e28, 9.3e28)
LIFE = 7.9e27 / 2
NAT = 1 / 4.1e27                                                                  # hbar c/r_h over E


# ---------------------------------------------------------------- shapes
def ricci(g, X):
    """Ricci tensor, sympy, any size"""
    n = len(X)
    gi = sp.simplify(g.inv())
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]

    def ric(b, c):
        s = 0
        for a in range(n):
            s += sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c])
            for d in range(n):
                s += G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a]
        return s
    return ric, gi


def sphere3(R, a, b):
    return [R**2, R**2 * sp.sin(a)**2, R**2 * sp.sin(a)**2 * sp.sin(b)**2]


def sectors(al, be, ga):
    """near the meeting place R = c + (al l^2 + 2 be l v + ga v^2)/2.  What a README ray (v fixed, l rising) runs
    through between the two outsides: 'black' (all light closes in) or 'white' (all light spreads)"""
    out = []
    for v in (-1., 1.):
        lt, lf = -be * v / al, -ga * v / be                                       # README turns; crossing light turns
        mid = (lt + lf) / 2
        rl, rv = al * mid + be * v, be * mid + ga * v
        out.append('black' if rl < 0 and rv < 0 else 'white' if rl > 0 and rv > 0 else 'none')
    return tuple(out)


def m1(mut=False):
    """the meeting place of the two faces: Einstein's law there, and the order black, then white"""
    l, v, p, q, w, al, be, ga, h1, h2, c = sp.symbols('l v p q w al be ga h1 h2 c')
    R = c + (al * l**2 + 2 * be * l * v + ga * v**2) / 2
    h = 1 + h1 * l + h2 * v
    g = sp.diag(0, 0, *sphere3(R, p, q))
    g[0, 1] = g[1, 0] = -h
    ric, gi = ricci(g, [l, v, p, q, w])
    at = {l: 0, v: 0}
    rll = sp.simplify(ric(0, 0).subs(at))
    rvv = sp.simplify(ric(1, 1).subs(at))
    rlv = sp.simplify(ric(0, 1).subs(at))
    rpp = sp.simplify(ric(2, 2).subs(at))
    scal = sp.simplify(2 * gi[0, 1].subs(at) * rlv + 3 * rpp / c**2)
    glv = sp.simplify(rlv - g[0, 1].subs(at) * scal / 2)
    ok = sp.simplify(rll + 3 * al / c) == 0 and sp.simplify(rvv + 3 * ga / c) == 0
    ok &= sp.simplify(glv - 3 * (c * be + 1) / c**2) == 0                          # so be = -(1 - 8 pi c^2 Tlv/3)/c
    everlasting, mended = sectors(.3, -1., .3), sectors(1.2, -1., 1.2)
    if mut:
        everlasting, mended = mended, everlasting
    ok &= everlasting == ('white', 'black') and mended == ('black', 'white')
    return ok, "light below nought both ways needs root(Tll Tvv) > 3/(8 pi c^2) = %.3f/c^2; saddle %s, least %s" % (
        3 / (8 * PI), everlasting, mended)


def m2(mut=False):
    """one face, any history m(v): what the README meets, and who gives when the face forms"""
    v, x, p, q, w, a = sp.symbols('v x p q w a', positive=True)
    m = sp.Function('m')(v)
    R = sp.sqrt(x**2 + a**2)
    f = 1 - m / R**2
    g = sp.diag(-f, 0, *sphere3(R, p, q))
    g[0, 1] = g[1, 0] = 1
    ric, _ = ricci(g, [v, x, p, q, w])
    txx = sp.simplify(ric(1, 1)) / (8 * sp.pi)
    ray = sp.integrate(txx, (x, -sp.oo, sp.oo)) * 2 * sp.pi**2 * a**3
    per = sp.simplify(ray / (3 * sp.pi * a**2 / 8))
    tvv = sp.simplify(sp.expand(ric(0, 0)).coeff(sp.diff(m, v)))
    far = 2 * sp.pi**2 * R.subs(x, w)**3 / (8 * sp.pi)
    ours, theirs = [sp.limit(tvv.subs(x, s * w) * far, w, sp.oo) for s in (1, -1)]
    ours, theirs = [sp.simplify(k / (3 * sp.pi / 8)) for k in (ours, theirs)]
    if mut:
        per = per + 1
    return per == -sp.pi and ours == 1 and theirs == -1, "%s E on each README ray at a = c, whatever m(v) does; " \
        "forming it: %s E at ours, %s E at theirs" % (per, ours, theirs)


def ramp(v, up, T, dn, top=1.):
    s = lambda u: 0. if u <= 0 else 1. if u >= 1 else u * u * (3 - 2 * u)
    return top * (s(v / up) - s((v - up - T) / dn))


def m3(mut=False):
    """a face that forms (4 clocks), stands T, ends (4 clocks): when is a passage seen from here, and from there?"""
    top, rows = (.9 if mut else 1.), []
    for T in (10., 20., 40.):
        seen = []
        for v1 in np.linspace(5, 3 + T, 7):                                       # README parts at the middle, x = 0
            y, v, dv = 0., v1, .01
            while y < 2.:
                F = lambda s, t: .5 * (1 - ramp(t, 4., T, 4., top) / (s * s + 1))
                k1 = F(y, v); k2 = F(y + dv * k1 / 2, v + dv / 2)
                k3 = F(y + dv * k2 / 2, v + dv / 2); k4 = F(y + dv * k3, v + dv)
                y += dv * (k1 + 2 * k2 + 2 * k3 + k4) / 6
                v += dv
            seen.append(v)
        rows.append((T, max(seen) - min(seen), min(seen) - 4 - T))
    ok = all(r[1] < .02 for r in rows) and all(0 < r[2] < 12 for r in rows)
    return ok, "passed during a stand of 10, 20, 40: seen by us within %.2f, %.2f, %.2f clocks, %.1f after the end " \
        "begins; at theirs spaced as they went in (v is their clock too)" % (*[r[1] for r in rows], rows[0][2])


def m4(mut=False):
    """a hair short of a face: f = 1 - (1-g)/(x^2+1)"""
    x, g = sp.symbols('x g', positive=True)
    extra = sp.integrate((1 - g) / (x**2 + g), (x, -sp.oo, sp.oo))
    ok = sp.simplify(extra - sp.pi * (1 - g) / sp.sqrt(g)) == 0
    one = [PI / math.sqrt(k) for k in (2e-17, 4e-19)]
    if mut:
        one = [k * 1e19 for k in one]
    ok &= all(k < 1e-14 * W for k, W in zip(one, (WRITES[0], WRITES[2])))
    shut = [(2 * PI / W)**2 for W in (WRITES[0], WRITES[2])]
    return ok, "still clocks: over in pi/root g, %.0e or %.0e clocks (ajar by 2e-17, 4e-19); nothing back within a " \
        "write below g = %.0e, %.0e" % (*one, *shut)


def m5(mut=False):
    """the closed room with a plain middle, f = 1 - m R^2/(R^4 + m k^2); no white face: what comes out, and when"""
    k2, res = .16, []

    def f(R, m):
        return 1 - m * R * R / (R**4 + m * k2 + 1e-300)

    def fR(R, m):
        q = R**4 + m * k2 + 1e-300
        return -m * (2 * R * q - 4 * R**5) / q**2
    for T in (10., 16., 22.):
        v0 = np.linspace(5, 3 + T, 60)                                            # README parts at the middle, R = 0
        R, v, dv, lnb = np.zeros_like(v0), v0.copy(), .005, np.zeros_like(v0)    # lnb = log dv/du, along a ray
        while v.min() < T + 40:
            m = np.array([ramp(t, 4., T, 4.) for t in v]); mh = np.array([ramp(t + dv / 2, 4., T, 4.) for t in v])
            mid = R + dv / 2 * .5 * f(R, m)
            lnb = lnb - dv * .5 * fR(mid, mh); R = R + dv * .5 * f(mid, mh); v = v + dv
        W = np.exp(lnb).mean(); D = np.exp(-lnb).mean() * (v0[-1] - v0[0])
        res.append((T, D, W, (v0[-1] - v0[0]) / D, (v - 2 * R).max() - 4 - T, np.polyfit(v0[5:-20], lnb[5:-20], 1)[0]))
    x = math.sqrt((1 - math.sqrt(1 - 4 * k2)) / 2)                                # the inner edge while it stands
    kap = abs(fR(x, 1.)) / 2
    ok = all(r[1] < 1 and r[2] >= r[3] and -1 < r[4] < 12 for r in res)
    ok &= abs(-res[-1][5] / kap - 1) < .02
    span = [math.log(kap * W + 1) / kap for W in (WRITES[0], WRITES[2])]
    if mut:
        ok = all(r[1] > .9 * r[0] for r in res)
    return ok, "stands %d, %d, %d: all that fell in is out within %.0e, %.0e, %.0e of a clock, some %.0f clocks " \
        "after the end begins, first in first out; energy up %.0e, %.0e, %.0e; with E the last %.0f or %.0f clocks " \
        "of a write get out (inner pull %.2f)" % (*[r[0] for r in res], *[r[1] for r in res], res[0][4],
                                             *[r[2] for r in res], *span, kap)


def m6(mut=False):
    """one bulk, black for T and then white (an empty hole and its mirror in time, joined under the face), the far end
    of     the inside at t = -T sewn to its opposite points: in at v, out at 2T + v"""
    ok, first = True, None
    for T in (3., 7., 12.):
        for v in np.linspace(-T, 0, 5):
            V = math.exp(v)
            U = 1 / V                                                             # at the turn, deep under the face
            U2, V2 = -V, -U                                                       # the mirror in time
            s = math.exp(2 * T)                                                   # sewn line in the white part: V/U = s
            U3 = V2 / s                                                          # README ray V = V2 meets it there
            back = -math.log(-U3) if not mut else -math.log(-U2)
            ok &= abs(back - (2 * T + v)) < 1e-9
            first = back / T if v == -T else first
    return ok, "in from -T to 0, out from T to 2T; the first part comes %.0f T after the white face forms" % first


def m7(mut=False):
    """number of wave crests is kept: out over D in place of T costs at least T/D times the energy (any smooth map)"""
    rng, worst = np.random.default_rng(3), 9e9
    for _ in range(300):
        T, D = 10**rng.uniform(0, 4), 10**rng.uniform(-1, 2)
        s = rng.random(400)**rng.uniform(.3, 4) + 1e-3
        du = s / s.sum() * D; dv = T / 400
        W = (dv / du * dv / T).sum()                                              # energy out over energy in
        worst = min(worst, W / (T / D))
    if mut:
        worst -= 1
    return worst >= 1 - 1e-12, "a write let go in 3 clocks: %.0e to %.0e times its energy, at least" % (
        WRITES[0] / 3, WRITES[2] / 3)


def m8(mut=False):
    """the turn at depth b under a face of radius 1: the sphere closes in at 1 and opens at 1"""
    n = 1 if mut else 2
    bill = lambda b: 2 * 3 / (8 * PI) * 2 * PI**2 * b**n / E1                      # kick 2, area 2 pi^2 b^3, over b
    ok = abs(bill(1.) - 4) < 1e-12 and abs(bill(4.4e-5) / 7.7e-9 - 1) < .02
    return ok, "%.1f E with the turn at the faces' own place, %.1e E at 4.4e-5 c" % (bill(1.), bill(4.4e-5))


def m9(mut=False):
    """the hole's own glow as the giver.  Its energy below nought is E in all, over its life"""
    rate = 1 / (2 * LIFE)                                                         # E a clock, at the start
    done = [1 - math.sqrt(max(0, 1 - W / LIFE)) for W in WRITES]
    share = [LIFE / W for W in WRITES]
    short = 4 / rate
    if mut:
        short = rate
    ok = 1e28 < short < 1e29 and abs(share[1] - .18) < .01 and abs(share[2] - .042) < .002
    return ok, "all of E in by %.1e clocks: %.0f, %.2f, %.2f writes; after the shortest %.4f E; on one " \
        "README ray it is %.0e times short of 4 E; quantum gravity's plain size %.1e E" % (
            LIFE, *share, done[0], short, NAT)


# ---------------------------------------------------------------- the door with a rim: ds2 = -dt2 + (dx - V dt)^2
def shear(L, w, n=(361, 601), ang=(41, 48)):
    """V = g(z) h(r) along z, 1 on a disc of radius 1, falling to 0 over w: riders' energy, worst light"""
    z, r = np.linspace(-5 * L, 5 * L, n[0]), np.linspace(1e-3, 1 + w, n[1])
    Z, X = np.meshgrid(z, r, indexing='ij')
    g = np.exp(-(Z / L)**2); g1 = -2 * Z / L**2 * g; g2 = (-2 / L**2 + 4 * Z**2 / L**4) * g
    s = np.clip((X - 1) / w, 0, 1)
    h = 1 - 10 * s**3 + 15 * s**4 - 6 * s**5; h1 = (-30 * s**2 + 60 * s**3 - 30 * s**4) / w
    h2 = (-60 * s + 180 * s**2 - 120 * s**3) / w**2
    V, Vz, Vzz, Vx, Vxx, Vzx = g * h, g1 * h, g2 * h, g * h1, g * h2, g1 * h1
    nn = -V * Vzz - Vx**2 / 2 - Vz**2; nz = Vxx / 2 + Vx / X; nx = -Vzx / 2
    zz = V * Vzz - Vx**2 / 2 + Vz**2; xx = Vx**2 / 2; zx = (V * Vzx + 2 * Vx * Vz) / 2
    dv = 4 * PI * X**2 * (z[1] - z[0]) * (r[1] - r[0])
    low = np.zeros_like(V)
    for c in np.linspace(-1, 1, ang[0]):
        for b in np.linspace(0, PI, ang[1]):
            sx = math.sqrt(1 - c * c) * math.cos(b)
            low = np.minimum(low, nn + 2 * c * nz + 2 * sx * nx + c * c * zz + sx * sx * xx + 2 * c * sx * zx)
    axis = np.abs((nn + 2 * nz + zz)[:, r < .98]).max()
    return (-Vx**2 / 2 / (16 * PI) * dv).sum() / E1, (low / (8 * PI) * dv).sum() / E1, axis


def m10(mut=False):
    """the door: README through in a few of our clocks, nothing on its own way; the bill in the rim"""
    x, t, U = sp.symbols('x t U', positive=True)
    z, r = sp.symbols('z r', positive=True)
    Q = z**2 + r**2
    Vz = U * (sp.Rational(2, 3) * (1 / Q + 2 * z**2 / Q**2) + sp.Rational(1, 3) * (1 / Q**2 - 4 * z**2 / Q**3))
    Vr = U * (sp.Rational(4, 3) * z * r / Q**2 - sp.Rational(4, 3) * z * r / Q**3)
    div = sp.simplify(sp.diff(Vz, z) + sp.diff(Vr, r) + 2 * Vr / r)
    K2 = sp.diff(Vz, z)**2 + sp.diff(Vr, r)**2 + 2 * (Vr / r)**2 + (sp.diff(Vz, r) + sp.diff(Vr, z))**2 / 2
    K2 = sp.simplify(K2.subs({z: x * sp.cos(t), r: x * sp.sin(t)}))
    K2 = sp.integrate(sp.expand(sp.simplify(K2 * 4 * sp.pi * sp.sin(t)**2)), (t, 0, sp.pi))
    I = sp.integrate(K2 * x**3, (x, 1, sp.oo))
    ball = sp.simplify(-I / (16 * sp.pi) / (3 * sp.pi / 8) / U**2)
    s = np.linspace(-3, 3, 6001)
    over = np.trapezoid(1 / (1 + np.exp(-(s / .7)**2)), s) if hasattr(np, 'trapezoid') else np.trapz(
        1 / (1 + np.exp(-(s / .7)**2)), s)
    rows = [shear(L, w, (181, 301), (21, 24)) for L, w in ((.3, .5), (.7, 1.), (1.5, .5))]
    fine = shear(.7, 1., (361, 601), (41, 48))
    thin = 2 * 3 / (8 * PI) * 2 * PI**2 * 4 / E1    # one round face, riders' colour (1+1)^2
    if mut:
        ball = -ball
    ok = div == 0 and ball == -sp.Rational(4, 9) and over < 6 and max(k[2] for k in rows) < 1e-9
    ok &= abs(fine[1] / rows[1][1] - 1) < .02
    return ok, "over in %.2f clocks of ours (6 c apart); ball of c at light's speed %s E; doors: riders %.2f, %.2f, " \
        "%.2f E, worst light %.1f, %.1f, %.1f E (a thin round face, same count: -%.0f E); on the README's way %.0e" % (
            over, ball, *[k[0] for k in rows], *[k[1] for k in rows], thin, max(k[2] for k in rows))


def door(U=1., L=.7, p=8, x0=1.3, S=0., xw=1.3, zs=.5):
    """flow for the ray tracer: Vz = g h, and a spread S r on the white side"""
    def f(z, r):
        g = U * np.exp(-(z / L)**2); u = np.minimum((r / x0)**p, 200); h = np.exp(-u)
        gw = S * np.exp(-((z - zs) / L)**2); uw = np.minimum((r / xw)**8, 200); hw = np.exp(-uw); W = r * gw * hw
        return g * h, W, -2 * z / L**2 * g * h, -g * h * p * u / r, -2 * (z - zs) / L**2 * W, gw * hw * (1 - 8 * uw)
    return f


def ballflow(U=1.):
    def f(z, r):
        q = np.maximum(z * z + r * r, 1e-9); A, B, o = 2 / 3, 1 / 3, 0 * z
        out = (A * (1 / q + 2 * z * z / q**2) + B * (1 / q**2 - 4 * z * z / q**3),
               A * 2 * z * r / q**2 - 4 * B * z * r / q**3,
               A * (2 * z / q**2 - 8 * z**3 / q**3) + B * (-12 * z / q**3 + 24 * z**3 / q**4),
               A * (-2 * r / q**2 - 8 * z * z * r / q**3) + B * (-4 * r / q**3 + 24 * z * z * r / q**4),
               A * (2 * r / q**2 - 8 * z * z * r / q**3) - 4 * B * (r / q**3 - 6 * z * z * r / q**4),
               A * (2 * z / q**2 - 8 * z * r * r / q**3) - 4 * B * (z / q**3 - 6 * z * r * r / q**4))
        return [np.where(q < 1, U if i == 0 else o, U * k) for i, k in enumerate(out)]
    return f


def ringflow(U=1.2, m=4):
    """a flow without swelling that comes back round the outside, like a magnet's lines (slopes by differences)"""
    def V(z, r):
        R = np.sqrt(z * z + r * r) + 1e-9; q = R**m; h = 1 / (1 + q); A = -U * m * q / (3 * R * R) * h * h
        return U * h + A * r * r, -A * z * r

    def f(z, r):
        e = 1e-5; r = np.maximum(r, 1e-4); a, b, c, d = V(z + e, r), V(z - e, r), V(z, r + e), V(z, r - e)
        return (*V(z, r), (a[0] - b[0]) / 2 / e, (c[0] - d[0]) / 2 / e, (a[1] - b[1]) / 2 / e, (c[1] - d[1]) / 2 / e)
    return f


def strays(field, N=250, T=40., dt=.04, still=False):
    """light that drifts up to the white side, H = |k| + V.k, four directions of space; energy left anywhere within 6 c,
    over what was sent, after 10, 20, 40 clocks"""
    rng = np.random.default_rng(1)
    d = rng.normal(size=(N, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    x = d * rng.random(N)[:, None]**(1 / 3)
    q = rng.normal(size=(N, 3)); q *= (.3 * rng.random(N) / np.linalg.norm(q, axis=1))[:, None]
    Y = np.concatenate([np.full((N, 1), 1.2), x, -np.sqrt(1 - (q**2).sum(1))[:, None], q], 1)

    def rhs(Y):
        z, x, kz, kx = Y[:, 0], Y[:, 1:4], Y[:, 4], Y[:, 5:8]
        r = np.sqrt((x**2).sum(1)) + 1e-12; k = np.sqrt(kz**2 + (kx**2).sum(1)); e = x / r[:, None]
        V, W, Vz, Vr, Wz, Wr = field(z, r)
        kr = (kx * e).sum(1); kt = kx - kr[:, None] * e
        return np.concatenate([(V + kz / k)[:, None], W[:, None] * e + kx / k[:, None], -(Vz * kz + Wz * kr)[:, None],
                               -(Vr * kz + Wr * kr)[:, None] * e - (W / r)[:, None] * kt], 1)
    out = []
    for i in range(1, int(T / dt) + 1):
        a = rhs(Y); b = rhs(Y + dt / 2 * a); c = rhs(Y + dt / 2 * b); g = rhs(Y + dt * c)
        Y = Y + dt / 6 * (a + 2 * b + 2 * c + g)
        if i in (int(10 / dt), int(20 / dt), int(40 / dt)):
            near = (np.abs(Y[:, 0]) < 6) & ((Y[:, 1:4]**2).sum(1) < 36)
            out.append(np.sqrt((Y[:, 4:]**2).sum(1))[near].sum() / N)
    return out


def m11(mut=False):
    """does a rim let what waits slip away?  First the law on the axis, then nine doors"""
    la, ka, si, b = sp.symbols('la ka si b')
    M = sp.Matrix([[si, 1], [-b, -(si + ka)]])                                    # x' = si x + q, q' = -(si+ka) q - b x
    ok = sp.expand(M.charpoly(la).as_expr() - (la**2 + ka * la + b - si * (si + ka))) == 0
    cold = lambda s, bb: s * s - bb > 0                                           # does it slip off, at a cold door
    ok &= all(not cold(s, bb) for s in (0, .2, .5) for bb in (s * s + .01, s * s + 1))    # |V| greatest there: never
    fl = dict(flat=door(), round=ballflow(), soft=door(p=2), over=door(U=1.05), ball12=ballflow(1.2),
              sp1=door(1.3, S=1.), sp2=door(1.3, S=1., xw=2.5), sp3=door(1.05, S=.8, xw=2.5, zs=.3), ring=ringflow())
    if mut:
        fl = {k: door(U=.8) for k in fl}
    got = {k: strays(f) for k, f in fl.items()}
    ok &= all(v[2] > 1.8 * v[1] for v in got.values())
    ok &= all(3.2 < got[k][2] / (got[k][1] + 1e-9) < 6.2 for k in ('flat', 'round', 'soft'))   # as time squared
    return ok, "energy of what waits, after 20 and 40 clocks: " + "; ".join(
        "%s %.0e %.0e" % (k, *v[1:]) for k, v in got.items())


def m13(mut=False):
    """a face that pulses (shape one, m swinging from .7 to 1.1 every 12 clocks): does what drifts up still pile up?"""
    lo = 1.1 if mut else .7
    m = lambda v: (1.1 + lo) / 2 + (1.1 - lo) / 2 * np.sin(2 * PI * v / 12)
    x, v, dv = np.full(40, -3.), np.linspace(0, 24, 40), .01
    lnb, most, over = np.zeros(40), np.zeros(40), np.full(40, np.nan)
    for i in range(20000):
        k = .5 * (1 - m(v) / (x * x + 1)); y = x + dv / 2 * k; mh = m(v + dv / 2)
        inside = x < 3
        lnb = np.where(inside, lnb - dv * mh * y / (y * y + 1)**2, lnb); most = np.maximum(most, lnb)
        x = np.where(inside, x + dv * .5 * (1 - mh / (y * y + 1)), x); v = v + dv
        over[np.isnan(over) & (x >= 3)] = (i + 1) * dv
    ok = not np.isnan(over).any() and most.max() < 6
    return ok, "all of it is over to our side within %.0f clocks, never more than %.0f times bluer; the README's " \
        "rays don't feel the pulse at all (m2)" % (
            np.nanmax(over) if not np.isnan(over).all() else -1, math.exp(min(most.max(), 99)))


def m12(mut=False):
    """how long the white side lasts, and how much of the README is out by then"""
    pull = math.log(2 * 4.1e27)
    cold = math.sqrt(2 * 4.1e27)
    if mut:
        pull = WRITES[0] * 2
    sh = [k / W for k in (64, 4e10) for W in (WRITES[0], WRITES[2])]
    return 60 < pull < 68 and 5e13 < cold < 2e14 and max(sh) < 1e-14, "one quantum waiting: %.0f clocks with a " \
        "pull, %.0e cold; share out: %.0e, %.0e at 64 clocks; %.0e, %.0e at 4e10" % (pull, cold, *sh)


CHECKS = [m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13]


def main(argv):
    if '--mutants' in argv:
        bad = [c.__name__ for c in CHECKS if c(True)[0]]
        for c in CHECKS:
            print("mutant %-4s %s" % (c.__name__, "NOT CAUGHT" if c.__name__ in bad else "caught"))
        return 1 if bad else 0
    res = [(c, *c()) for c in CHECKS]
    for c, ok, txt in res:
        print("%s %-4s %s\n          %s" % ("ok  " if ok else "FAIL", c.__name__, c.__doc__.split('\n')[0], txt))
    print("%d of %d" % (sum(1 for r in res if r[1]), len(res)))
    return 0 if all(r[1] for r in res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
