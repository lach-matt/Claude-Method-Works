#!/usr/bin/env python3
"""meet_742.py -- item 742: can our plane and position n's plane meet in the bulk and rejoin on a sphere of
the README's size, with their own weight and tension counted?  The page is MEET-742.md.

Thin sheets of three directions in a bulk of four (five with time).  a: the neck's radius.  D: the sheets' distance.
sigma = 6/(k5 l) = 3 c^4/(4 pi G l^2).  A clock is r_h/c.  Both l throughout: 0.667 nm and 10.607 um.
COMPUTED HERE (own code; no script of the record is imported)
  C1  (exact) a still bulk in any number of dimensions: null energy at or above nought = 1/Omega convex.  So gravity is
      held at one place only.  Checked on 5D and 8D metrics from their Christoffel symbols.
  C2  (exact) a quiet plane's space is a trapped surface: its light leaves the front within l, whatever is on the way.
      Light that comes to us through ONE bounded place would have to stay on the front for as far as our plane goes.
  C3  (exact) two quiet like planes in an empty bulk cut each other on a sphere l sqrt(e^(D/l) - 1) from the near place
  C4  (computed) planes that shrink can meet inside a common hole, only faster than c/l; ours, that grow, can't
  C5  (exact) what light needs between them to land square on ours: null energy of -sigma or less.  To get away along
      our plane -sigma/2 is enough (noway_742.py N8)
  C6  (exact) in a still bulk a second plane of positive push has another bend behind it: no neck fits
  C7  (exact, test sheet) a finger as wide as the README: (8/pi) E (1 - e^(-D/l)); shallow ones by the least sheet
  C8  (exact) the still neck: a = 0.3814 D, 10.98 sigma a^3 above two flat sheets
  C9  (computed) its one falling mode, 1.143 a clock; not-round modes don't grow; what nature's own jitter leaves of it
  C10 (computed) the neck's motion, and what follows a touch on a whole sphere
  C11 (exact) how fast a narrow tube shuts, bare, and with the README's energy on it
  C12 (computed) a magnetic field through the neck gives it a second still width that holds
  C13 (computed) the still neck round a hole of the README's size
  C14 (exact) the null energy somebody on the plane infers, and the sheet's own
  C15 (exact) the leap: a = 0.7132 D, 1.790 sigma D^4/(hbar c)
  C16 (exact) in an even bulk region both universes have one l
ASSUMED: thin sheets; for C7 to C15 the bulk flat over a few r_h (r_h/l is 1e-8 or less) and the sheets' own pull left
out there; for C12 Maxwell's field on the sheet.  READ from the record: sigma, E, S, r_h, the sky's limit on a hole.
Run: python3 meet_742.py [--selftest | --mutants]       numpy, scipy, sympy; about 20 s.
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, minimize_scalar

G, C, HB = 6.6743e-11, 299792458.0, 1.054571817e-34
CASES = [("0.667 nm", 0.667e-9, 8.5e-18), ("10.607 um", 10.607e-6, 2.1e-16)]
sigma = lambda l: 3 * C ** 4 / (4 * math.pi * G * l * l)                    # J/m^3
energy = lambda l, r: 3 * math.pi * C ** 4 * r * r / (8 * G * l)            # J
entropy = lambda l, r: math.pi ** 2 * r ** 3 * C ** 3 / (2 * G * l * HB)    # nats
H0 = 2.2e-18; SKY = C / H0


def two(fun, fmt="%.2g"):
    return " / ".join(fmt % fun(l, r) for _, l, r in CASES)


def reach(n):                                          # integral 1..oo dx/sqrt(x^(2n) - 1)
    return quad(lambda u: 2 * u / math.sqrt((1 + u * u) ** (2 * n) - 1) if u > 0 else 2 / math.sqrt(2 * n), 0,
            np.inf)[0]


I3, I4 = reach(2), reach(3)
WALL3, WALL4 = 8 * math.pi * I3 / 3, math.pi ** 2 * I4            # the still neck's cost over two flat sheets, a = 1


# ---------------------------------------------------------------- place
def ricci_kk(metric, xs, k):
    n = len(xs); inv = [1 / metric[i] for i in range(n)]
    def gam(i, j, m):                                   # diagonal metric
        s = 0
        if i == j: s += sp.diff(metric[i], xs[m])
        if i == m: s += sp.diff(metric[i], xs[j])
        if j == m: s -= sp.diff(metric[j], xs[i])
        return s * inv[i] / 2
    g = [[[gam(i, j, m) for m in range(n)] for j in range(n)] for i in range(n)]
    out = 0
    for j in range(n):
        for m in range(n):
            if k[j] == 0 or k[m] == 0: continue
            r = sum(sp.diff(g[i][j][m], xs[i]) - sp.diff(g[i][j][i], xs[m]) for i in range(n))
            r += sum(g[i][i][p] * g[p][j][m] - g[i][m][p] * g[p][j][i] for i in range(n) for p in range(n))
            out += r * k[j] * k[m]
    return sp.simplify(out)


def c1(mut=False):
    ok = True
    for dim in (5, 8):
        xs = sp.symbols("t x1:%d" % dim); w, v = xs[-1], xs[-2]
        inv = 1 + sp.Rational(1, 3) * w ** 2 + sp.Rational(1, 5) * w * v + v ** 4 / 7      # any 1/Omega of two depths
        om = 1 / inv; met = [-om ** 2] + [om ** 2] * (dim - 1)
        c, s = sp.Rational(3, 5), sp.Rational(4, 5); k = [1] + [0] * (dim - 3) + [c, s]
        second = c * c * sp.diff(inv, v, 2) + 2 * c * s * sp.diff(inv, v, w) + s * s * sp.diff(inv, w, 2)
        pt = {v: sp.Rational(1, 2), w: sp.Rational(2, 7)}
        want = (dim - 2) * second / inv * (1 if not mut else -1)
        ok = ok and sp.simplify((ricci_kk(met, xs, k) - want).subs(pt)) == 0
    return bool(ok), "still bulk, 5D and 8D: null energy = (D - 2)(1/Omega)''/(1/Omega), so 1/Omega is convex and " \
        "has " \
        "one lowest place: one gravity"


def c2(mut=False):
    y, l, lam = sp.symbols("y l lambda", positive=True); s = -1 if not mut else 1
    A = s * y / l                                       # the bulk beside the plane shrinks (or grows, the mutant)
    # light straight out: k^y = e^-A, so d lambda = e^A dy ; theta = 3 A' e^-A
    length = sp.limit(sp.integrate(sp.exp(A), (y, 0, y)), y, sp.oo)
    th = 3 * sp.diff(A, y) * sp.exp(-A); of = sp.solve(sp.integrate(sp.exp(A), (y, 0, y)) - lam, y)
    same = [sp.simplify(th.subs(y, q) + 3 / (l - lam)) for q in of]
    ok = length == l and same == [0]
    # any shape: with null energy >= 0, theta' <= -theta^2/3, so 3/|theta_0| bounds the length; tested on random matter
    rng = np.random.default_rng(3)
    for _ in range(20):
        th0, x, h = -3.0, 0.0, 1e-3; bumps = rng.random(1200) * rng.random() * 5
        while th0 > -1e4 and x < 1.2:
            th0 -= h * (th0 ** 2 / 3 + bumps[min(int(x * 1000), 1199)]); x += h
        ok = ok and x < 1.01
    gap = two(lambda l, r: H0 * l / C)
    return bool(ok), "a quiet plane is a trapped surface: its light leaves the front within l.  Our growth is %s of " \
        "what " \
        "would change that" % gap


def c3(mut=False):
    ok = True; rows = []
    for d in (1e-3, 0.1, 1.0, 5.0):                     # l = 1, half-space z > 0: plane 1 is z = 1, kept z > 1
        # plane 2: a sphere touching z = 0, highest point z = e^d, kept inside
        top = math.exp(d)
        rim = brentq(lambda x: x * x + (1 - top / 2) ** 2 - (top / 2) ** 2, 0, 10 * top)
        rule = math.sqrt(math.exp(d) - 1) if not mut else math.sqrt(d)
        ok = ok and abs(rim / rule - 1) < 1e-6; rows.append(rim)
    far = [2 * l * math.log(SKY / l) for _, l, _ in CASES]
    ok = ok and all(abs(l * math.sqrt(math.expm1(f / l)) / SKY - 1) < 1e-6 for (_, l, _), f in zip(CASES, far))
    return bool(ok), "near at 2.62 r_h, two quiet planes cut each other %s m away; to miss each other over the whole " \
        "sky " \
        "they must stand %.2g / %.2g m apart (%.0f / %.0f l)" % (
            two(lambda l, r: math.sqrt(l * 2 * I3 * r)), far[0], far[1], far[0] / CASES[0][1], far[1] / CASES[1][1])


def c4(mut=False):
    # two like sheets about to touch: the stretch of space (size s, slope ds = (p, q) in time and depth) falls off
    # along both normals into the bulk between, n1 = (sinh a, -cosh a), n2 = (sinh b, cosh b).  Their gap changes at
    # -tanh a - tanh b.
    rng = np.random.default_rng(7); p, q, a, b = rng.normal(size=(4, 200000)); side = 1 if not mut else -1
    fits = (p * np.sinh(a) - q * np.cosh(a) < 0) & (side * (p * np.sinh(b) + q * np.cosh(b)) < 0)
    p, q, a, b = p[fits], q[fits], a[fits], b[fits]
    ok = len(p) > 1000 and np.all(abs(p) > abs(q)) and np.all((np.tanh(a) + np.tanh(b) > 0) == (p < 0))
    # in the bulk with a hole, f = r^2/l^2 - m/r^2 and |ds|^2 = f; the plane's rule makes that r^2 (1/l^2 - H^2), so
    # below nought means H > c/l
    # the hole's face today, over our a (730)
    face = lambda l: (0.04 * 9.2e-5 * H0 ** 2 / C ** 2 * l * l) ** 0.25
    num = quad(lambda u: 2 * u * (1 + u * u) / math.sqrt((1 + u * u) ** 4 - 1) if u > 0 else 1.0, 0, 30)[0]
    ok = ok and abs(2 * num - math.acosh(901 ** 2)) < 1e-6
    d = [l * math.acosh(face(l) ** -2) for _, l, _ in CASES]; t = [l / face(l) / C for _, l, _ in CASES]
    return bool(ok), "two such sheets touch only where their own space shrinks faster than c/l = %s a second, and " \
        "only then " \
        "do they near each other; growing ones part.  Ours grows at %.1e.  With the largest hole the sky allows n's " \
        "plane is " \
        "%.1e / %.1e m off, the face %.0f / %.0f s away" % (two(lambda l, r: C / l), H0, d[0], d[1], t[0], t[1])


def c5(mut=False):
    # A(y) = -|y - ends| smoothed: falls off both planes, so it must turn between them.  int R_kk d lambda, l = 1
    ok = True; vals = []
    for D, w in ((0.02, 0.004), (1.0, 0.1), (3.0, 0.5)):
        y = np.linspace(0, D, 400001); x = (y - D / 2) / w; A1 = np.tanh(x) / math.tanh(D / 2 / w)
        A = np.concatenate([[0], np.cumsum((A1[1:] + A1[:-1]) / 2 * np.diff(y))]); A2 = np.gradient(A1, y)
        f = -3 * A2 * np.exp(-A); vals.append(np.sum((f[1:] + f[:-1]) / 2 * np.diff(y)))
        ok = ok and vals[-1] <= -6 * (1 if not mut else 1.2) + 1e-3
    # 6/(k5 l) is sigma: k5 = 8 pi G l/c^4
    l = CASES[0][1]; ok = ok and abs(6 / (8 * math.pi * G * l / C ** 4 * l) / sigma(l) - 1) < 1e-12
    patch = [4 * math.pi / 3 * r ** 3 * sigma(l) for _, l, r in CASES]
    return bool(ok), "light that lands square on a quiet plane must meet -sigma or less (%s J/m^3): a plane's push " \
        "turned round " \
        "(least here %.2f of 6); over a README-wide patch -%.1e / -%.1e J" % (
            two(lambda l, r: -sigma(l)), -max(vals), *patch)


def c6(mut=False):
    # still bulk: A' falls at each plane by k sigma/3.  Ours: +1 to -1 (l = 1).  The next of positive push: -1 to -b
    rng = np.random.default_rng(1); b = rng.uniform(-3, 3, 4000); push = b - 1 if not mut else abs(b - 1)
    good = b[push > 0]
    ok = np.all(good > 1)                                # the bend behind it is stronger: 1/l' > 1/l, never the same
    return bool(ok), "in a still bulk each second plane of positive push has a shorter l behind it (all %d of %d): " \
        "the two " \
        "outer sides are unlike, and no neck can join them" % (len(good), len(b))


# ---------------------------------------------------------------- cost and neck
# two fingers with a flat tip of radius a, together D deep: least sheet
def dimple(D, a=1.0):
    h = lambda c: quad(lambda u: 2 * u / math.sqrt(max(((a + u * u) / c) ** 4 - 1, 1e-300)), 0, np.inf)[0]
    c = brentq(lambda q: 2 * h(q) - D, 1e-6, a * (1 - 1e-12)) if D < 2 * I3 * a * (1 - 1e-9) else a
    def g(u):
        r = a + u * u; q = math.sqrt(max(1 - (c / r) ** 4, 1e-300))
        return 2 * u * r * r * (c / r) ** 4 / (q * (1 + q))             # r^4/sqrt(r^4 - c^4) - r^2, without cancelling
    return 8 * math.pi * quad(g, 0, np.inf, limit=300)[0]


def c7(mut=False):
    s, l, r, G5, D, y = sp.symbols("sigma l r G D y", positive=True)
    sig = 3 / (4 * sp.pi * G5 * l ** 2); E = 3 * sp.pi * r ** 2 / (8 * G5 * l)
    tube = sp.integrate(4 * sp.pi * r ** 2 * sig * sp.exp(-y / l), (y, 0, D))
    ok = sp.simplify(tube / E - (8 / sp.pi if not mut else 4 / sp.pi) * (1 - sp.exp(-D / l))) == 0
    full = dimple(2 * I3); half = dimple(1.0); quarter = dimple(0.1)
    ok = ok and abs(dimple(0.01) / (math.pi * 0.01 ** 2) - 1) < 0.01                 # shallow: pi sigma r_h D^2
    ok = ok and abs(full - 8 * math.pi * (I3 + 1) / 3) < 1e-5 and quarter < half < full < 4 * math.pi * 2 * I3
    far = -math.log(1 - math.pi / 8)
    rows = ["%s: %s" % (n, ", ".join("%.1e" % (q * sigma(L) * R ** 3 / energy(L, R)) for q in (quarter, half, full)))
            for n, L, R in CASES]
    return bool(ok), "fingers a README wide, over E: D = 0.1, 1, 2.62 r_h cost " + "; ".join(rows) + \
        ".  Long ones (8/pi)(1 - e^(-D/l)) E: %s E at 1000 r_h, 1 E at %.2f l, 2.55 E (%s J) at most" % (
            two(lambda L, R: 8 / math.pi * 1000 * R / L), far, two(lambda L, R: 8 / math.pi * energy(L, R)))


def c8(mut=False):
    n = 2 if not mut else 3
    ratio = 1 / (2 * reach(n)); cost = WALL3; perD = cost * ratio ** 3
    # what D adds is the neck's pull
    ok = abs(ratio - 0.38138) < 1e-4 and abs(3 * perD - 4 * math.pi * ratio ** 2) < 1e-6
    # the same by the area itself
    ok = ok and abs(dimple(2 * I3) - 8 * math.pi / 3 - WALL3) < 1e-5
    top = [(energy(l, r) / (perD * sigma(l))) ** (1 / 3) for _, l, r in CASES]
    return bool(ok), "still neck a = %.4f D, cost %.2f sigma a^3 = %.3f sigma D^3.  At a = r_h: D = %s m, %s J.  E " \
        "would " \
        "pay for one at D = %.1e / %.1e m" % (ratio, cost, perD, two(lambda l, r: r / ratio),
                                              two(lambda l, r: cost * sigma(l) * r ** 3), *top)


def falling(ell=0, sign=1, Rmax=40.0, N=6000):          # largest growth of a small change of the still neck, a = 1
    u = np.linspace(0, math.sqrt(Rmax), 20001); r = 1 + u * u
    g = np.where(u > 0, 2 * u / np.sqrt(np.maximum(1 - r ** -4.0, 1e-300)), 1.0); g[0] = 1.0
    S = np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(u))]); s = np.linspace(0, Rmax, N + 1); h = s[1]
    rr = np.interp(s, S, r); wh = np.interp(s[:-1] + h / 2, S, r) ** 2; W = rr[:-1] ** 2; W[0] /= 2
    d = np.empty(N); d[0] = -wh[0]; d[1:] = -(wh[1:] + wh[:-1])
    d = d / W / h ** 2 + sign * 6 * rr[:-1] ** -6 - ell * (ell + 1) / rr[:-1] ** 2
    e = wh[:-1] / h ** 2 / np.sqrt(W[:-1] * W[1:])
    val, vec = eigh_tridiagonal(d, e, select="i", select_range=(N - 1, N - 1)); f = vec[:, 0] / np.sqrt(W)
    return val[0], float(np.sum((f / f[0]) ** 2 * W) * h)


def c9(mut=False):
    lam, norm = falling(sign=1 if not mut else -1); rate = math.sqrt(max(lam, 0))
    not_round = [falling(q)[0] for q in (1, 2, 3)]
    ok = abs(rate - 1.1426) < 2e-3 and max(not_round) < 1e-2
    last = []
    for _, l, r in CASES:                               # nature's own jitter of that mode: sqrt(hbar/(2 M rate))
        M = 8 * math.pi * sigma(l) * r ** 3 / C ** 2 * norm; jit = math.sqrt(HB / (2 * M * rate * C / r)) if rate else 1
        last.append((jit / r, math.log(r / jit) / rate if rate else 0))
    ok = ok and all(5 < t < 40 for _, t in last)
    return bool(ok), "it falls off its top by a factor e every %.2f clocks (rate %.4f); not-round changes don't grow " \
        "(%.3f " \
        "at most).  Set as well as nature lets one (%.0e / %.0e of a), it is gone in %.0f / %.0f clocks" % (
            1 / rate if rate else 0, rate, max(not_round), last[0][0], last[1][0], last[0][1], last[1][1])


def move(r, z, vr, vz, T, q=0.0, stop=3.0):
    """a round sheet (r(s,t), z(s,t)) under its own push; F = r^2 + q/r^2, q from a magnetic field through the neck.
    Markers of fixed energy: eps x'' = d(F^2 x'/eps) - F F'(r) |x'|^2/eps; light runs at F/eps in s."""
    n = len(r); F = lambda x: x * x + q / x ** 2; dF = lambda x: 2 * x - 2 * q / x ** 3; r, z = r.copy(), z.copy()
    tr, tz = np.gradient(r), np.gradient(z); L = np.hypot(tr, tz); tr, tz = tr / L, tz / L; tr[0], tz[0] = 0, 1
    dot = vr * tr + vz * tz; vr, vz = vr - dot * tr, vz - dot * tz; v2 = vr ** 2 + vz ** 2
    ec = F((r[1:] + r[:-1]) / 2) * np.hypot(np.diff(r), np.diff(z)) / np.sqrt(1 - (v2[1:] + v2[:-1]) / 2)
    eps = np.zeros(n); eps[:-1] += ec / 2; eps[1:] += ec / 2; pr, pz = eps * vr, eps * vz; t = 0.0

    def force():
        dr, dz, rm = np.diff(r), np.diff(z), (r[1:] + r[:-1]) / 2; f2 = F(rm) ** 2 / ec; a, b = np.zeros(n), np.zeros(n)
        a[:-1] += f2 * dr; a[1:] -= f2 * dr; b[:-1] += f2 * dz; b[1:] -= f2 * dz
        g = -F(rm) * dF(rm) * (dr ** 2 + dz ** 2) / ec / 2; a[:-1] += g; a[1:] += g; b[0] = 0
        return a, b
    a, b = force(); lo = hi = r[0]
    while t < T:
        h = min(0.3 * np.min(ec / F((r[1:] + r[:-1]) / 2)), T - t + 1e-12)
        pr += h / 2 * a; pz += h / 2 * b; pz[0] = 0; pr[-1] = pz[-1] = 0
        r = r + h * pr / eps; z = z + h * pz / eps
        if r.min() < 0.04: return "shut", t, lo, hi
        a, b = force(); pr += h / 2 * a; pz += h / 2 * b; t += h; lo, hi = min(lo, r[0]), max(hi, r[0])
        if r[0] > stop: return "grows", t, lo, hi
    return "stays", t, lo, hi


def still(a, q=0.0, Rmax=11.0, n=450):
    F = lambda x: x * x + q / x ** 2; u = np.linspace(0, math.sqrt(Rmax - a), 20 * n); r = a + u * u
    d = np.maximum(F(r) ** 2 - F(a) ** 2, 1e-300)
    g = np.where(u > 1e-9, 2 * u * F(a) / np.sqrt(d), 2 * F(a) / math.sqrt(2 * F(a) * (2 * a - 2 * q / a ** 3)))
    z = np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(u))]); v = np.linspace(0, u[-1], n)
    return a + v * v, np.interp(v, u, z)


def c10(mut=False):
    r, z = still(1.0); out = []
    for k in (-0.02, 0.02):
        k = k if not mut else -k
        out.append(move(r + k * np.exp(-(r - 1) / 0.5), z, 0 * r, 0 * r, 9))
    ok = out[0][0] == "shut" and out[1][0] == "grows"
    after = []                                          # two sheets that have just touched on the sphere r = 1
    for wid, far, v in ((0.5, 1.0, 0.0), (1.0, 2.0, 0.5), (1.0, 5.0, 0.0), (2.0, 2.0, 0.5), (1.0, 0.6, 0.0)):
        u = np.linspace(0, math.sqrt(13), 500); r = 1 + u * u; g = np.exp(-((r - 1) / wid) ** 2)
        z = I3 * far * (1 - g) + 0.02 * np.sqrt(1 - (1 - np.minimum((r - 1) / 0.02, 1)) ** 2) * g
        after.append((far,) + move(r, z, 0 * r, -v * g, 10))
    ok = ok and all(q[1] == ("shut" if q[0] >= 1 else "grows") for q in after)
    shut = [q for q in after if q[1] == "shut"]
    return bool(ok), "2 percent narrow: shut in %.1f clocks; 2 percent wide: three times as wide in %.1f.  After a " \
        "touch " \
        "on a sphere it first widens (to %.2f-%.2f), then shuts in %.1f-%.1f clocks, or, with the sheets nearer than " \
        "2.62 a " \
        "all round, grows for good" % (out[0 if not mut else 1][1], out[1 if not mut else 0][1],
                min(q[4] for q in shut),
                                       max(q[4] for q in shut), min(q[2] for q in shut), max(q[2] for q in shut))


def c11(mut=False):
    # r^2 gamma kept: a long tube
    bare = quad(lambda u: 2 * u / math.sqrt(1 - (1 - u * u) ** 4) if u > 0 else 1.0, 0, 1)[0]
    # a round left-over
    ball = quad(lambda u: 2 * u / math.sqrt(1 - (1 - u * u) ** 6) if u > 0 else 2 / math.sqrt(6), 0, 1)[0]
    ok = abs(bare - I3) < 1e-6 and abs(ball - 1.2143) < 1e-3
    x = sp.symbols("x", positive=True); ratio = []
    # the README's E on the tube: E x'' = -8 pi sigma x D c^2, D = 2.62 r_h
    for _, l, r in CASES:
        q = energy(l, r) / (sigma(l) * r ** 3) * (1 if not mut else 1e-6)
        ok = ok and abs(q * r / l / (math.pi ** 2 / 2) - 1) < 1e-9
        ratio.append((q, math.pi / 2 * math.sqrt(q / (8 * math.pi * 2 * I3))))
    return bool(ok), "a narrow tube shuts in %.2f clocks (%s s), the left-over in about 1 to %.1f.  With the " \
        "README's E on it " \
        "(%.1e / %.1e sigma r_h^3) its own push needs %.1e / %.1e clocks, its weight about 1" % (
            bare, two(lambda l, r: bare * r / C), ball, ratio[0][0], ratio[1][0], ratio[0][1], ratio[1][1])


# the distance of the sheets for a still neck a with a field, b = 1
def gap(a, q=1.0):
    F = lambda x: x * x + q / x ** 2
    f = lambda u: 2 * F(a) / math.sqrt((2 * a + u * u) * (1 - q / ((a + u * u) * a) ** 2) * (F(a + u * u) + F(a)))
    return 2 * quad(f, 0, np.inf, limit=400)[0]


def c12(mut=False):
    q = 1.0 if not mut else 0.0
    m = minimize_scalar(lambda a: gap(a, q), bounds=(1.0001, 3), method="bounded")
    ok = abs(m.fun - 4.6767) < 1e-3 and abs(m.x - 1.370) < 5e-3 and gap(1.001, q) > 9
    r, z = still(1.08, 1.0); tests = [move(r + k * np.exp(-(r - 1.08) / 0.5), z, 0 * r, 0 * r, 30, q,
            4) for k in (-.03, .05)]
    ok = ok and all(t[0] == "stays" and t[2] > 0.97 and t[3] < 1.2 for t in tests)
    r, z = still(1.8, 1.0); ok = ok and move(r + 0.04 * np.exp(-(r - 1.8) / 0.5), z, 0 * r, 0 * r, 16, q,
            4)[0] == "grows"
    # Born and Infeld
    born = minimize_scalar(lambda a: 2 * I3 * math.sqrt(a ** 4 + q) / a, bounds=(0.2, 3), method="bounded")
    ok = ok and abs(born.x - 1) < 1e-3 and abs(born.fun - 2 * I3 * math.sqrt(2)) < 1e-6
    B = [math.sqrt(2 * 4e-7 * math.pi * sigma(l)) for _, l, _ in CASES]; one = 6.62607015e-34 / 1.602176634e-19
    n = [b * 4 * math.pi * r * r / one for b, (_, _, r) in zip(B, CASES)]
    return bool(ok), "a field through it, b wide where it pulls as hard as the push: a still neck of 1 to %.2f b " \
        "holds, if D " \
        "is at least %.2f b (30 clocks run, pushed 3 to 5 percent).  At r_h: %.1e / %.1e T, %.1e / %.1e charges " \
        "(%.2f of " \
        "that at the widest).  By Born and Infeld's law: up to b, D at least %.2f b" % (
            m.x, m.fun, B[0], B[1], n[0], n[1], 1 / m.x ** 2, born.fun)


# a still neck round a hole r_h = 1; isotropic coordinates of five dimensions
def round_hole(aR, k=0.25, far=300.0):
    rho = (aR + math.sqrt(aR * aR - 4 * k)) / 2

    def f(s, y):
        r, z, th = y; p = r * r + z * z; u = k / p; d = (-1 / (1 - u) + 2 / (1 + u)) * (-2 * k / p ** 2)
        return [math.cos(th), math.sin(th), -math.sin(th) * (d * r + 2 / r) + math.cos(th) * d * z]
    s = solve_ivp(f, (0, far), [rho, 0, math.pi / 2], rtol=1e-9, atol=1e-11)
    return 2 * s.y[1, -1]


def c13(mut=False):
    k = 0.25 if not mut else 0.0
    a = np.array([1.001, 1.05, 1.2, 1.5, 2, 3, 6]); D = np.array([round_hole(q, k) for q in a])
    ok = abs(round_hole(1.0,
            0.0) - 2 * I3) < 0.01 and np.all(np.diff(D) > 0) and D[0] < 0.45 and abs(D[-1] / a[-1] - 2.6) < .05
    at = brentq(lambda q: round_hole(q, k) - 2 * I3, 1.0 + 1e-4, 3)
    return bool(ok), "round a README's hole the still neck is wider: %.2f r_h at D = 2.62 r_h, 2 r_h at %.2f; as D " \
        "goes to " \
        "nought it lies on the hole's face.  It has one still width for each D, and no second one that holds" % (at,
                D[4])


def c14(mut=False):
    r, a = sp.symbols("r a", positive=True); slope2 = 1 - a ** 4 / r ** 4              # (dr/ds)^2 on the still neck
    # G_kk = -2 r''/r for -dt2+ds2+r2 dO
    rpp = sp.diff(slope2, r) / 2; seen = -2 * rpp / r
    k2 = a ** 2 / r ** 3; k1 = -2 * k2 * (1 if not mut else -1)                        # the sheet's bends in the bulk
    # R_kk of the sheet: k1(k1+2k2) - k1^2
    gauss = (k1 * 2 * k2)
    ok = sp.simplify(seen - gauss) == 0 and sp.simplify(seen.subs(r, a) + 4 / a ** 2) == 0
    tot = -2 * quad(lambda u: 2 * u * 2 / (1 + u * u) ** 6 / math.sqrt(1 - (1 + u * u) ** -4.0) if u > 0 else 0, 0,
            np.inf)[0] * 2
    ok = ok and abs(tot + 4 * 0.874019) < 1e-4
    F4 = C ** 4 / (8 * math.pi * G); lump = [F4 * 4 * math.pi * R * tot for _, _, R in CASES]
    go = 2 * quad(lambda u: 2 * u / math.sqrt(1 - (1 + u * u) ** -4.0) if u > 0 else 1.0, 0, 1)[0]
    return bool(ok), "on the plane one infers null energy -4/a^2 at the neck (-%.1e / -%.1e J/m^3), %.2f/a along a " \
        "ray, as if " \
        "%.1e / %.1e J.  The sheet's own is nought, the bulk's is nought.  Light: %.2f clocks from 2a to 2a, either " \
        "way" % (
            F4 * 4 / CASES[0][2] ** 2, F4 * 4 / CASES[1][2] ** 2, tot, lump[0], lump[1], go)


def c15(mut=False):
    n = 3 if not mut else 2
    ratio = 1 / (2 * reach(n)); per = WALL4 * ratio ** 4
    ok = abs(4 * per - 2 * math.pi ** 2 * ratio ** 3) < 1e-6 and abs(ratio - 0.71317) < 1e-4
    act = lambda l, D: per * sigma(l) * D ** 4 / (HB * C); rows = []
    # the plane's thickness: HEAVY-659
    for (name, l, r), M in zip(CASES, ((1.9, 1100.0, 5800.0), (1.9, 8.9, 46.0))):
        t = [HB * C / (m * 1.602176634e-7) for m in M]; S = entropy(l, r); top = act(l, 2 * I3 * r)
        rows.append("%s: D = t %s; 0.1, 1, 2.62 r_h: %.1e, %.1e, %.1e (%.1e S); neck of r_h at once: D = %.2f r_h, " \
            "%.1e; "
                    "1 at D = %.1e m" % (name, ", ".join("%.1g" % act(l, x) for x in t), act(l, .1 * r), act(l, r),
                            top, top / S,
                                         1 / ratio, act(l, r / ratio), (HB * C / per / sigma(l)) ** .25))
        ok = ok and abs(top / S / (r / l) - per * (2 * I3) ** 4 * 3 / (2 * math.pi ** 3)) < 1e-6
    return bool(ok), "the leap: a = %.4f D, action/hbar = %.3f sigma D^4/(hbar c) = 4.09 (r_h/l) S at 2.62 r_h.  " % (
        ratio, per) + " | ".join(rows)


def c16(mut=False):
    # one empty stretch between them has one bend; each plane has like sides; so l_n = l and G_n = G5/l_n = G
    G5 = G * CASES[1][1]; l_between = CASES[1][1]; ln = l_between if not mut else 2 * l_between
    ok = abs(G5 / ln / G - 1) < 1e-12
    apart = [math.sqrt(2 * I3 * l / r) for _, l, r in CASES]                       # clocks to part by D under 2c^2/l
    return bool(ok), "in one stretch of bulk position n has our l and our G.  Near ones push apart at 2c^2/l = %s " \
        "m/s^2, " \
        "slowly for a neck: %.0e / %.0e clocks to double 2.62 r_h" % (two(lambda l, r: 2 * C * C / l), *apart)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]


def main(argv):
    if "--mutants" in argv or "--selftest" in argv:
        bad = 0
        for f in CHECKS:
            good = f()[0] if "--selftest" in argv else True
            try: caught = not f(True)[0]
            except (ValueError, ZeroDivisionError, FloatingPointError): caught = True
            bad += (not good) + (not caught)
            print("%-4s %s  mutant %s" % (f.__name__.upper(), "ok  " if good else "FAIL",
                    "caught" if caught else "MISSED"))
        print("%d checks, %d faults" % (len(CHECKS), bad)); return 1 if bad else 0
    print("sigma %s J/m^3; E %s J; S %s nats; r_h/l %s" % (two(lambda l, r: sigma(l)), two(energy), two(entropy),
                                                          two(lambda l, r: r / l)))
    for f in CHECKS:
        ok, text = f(); print("%-4s %s  %s" % (f.__name__.upper(), "ok  " if ok else "FAIL", text))
    return 0


if __name__ == "__main__":
    np.seterr(all="ignore"); sys.exit(main(sys.argv[1:]))
