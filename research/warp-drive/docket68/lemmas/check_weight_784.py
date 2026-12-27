#!/usr/bin/env python3
"""check_weight_784.py -- second hand on WEIGHT-784.md: the body at the exact centre, how the weight goes, press, caps.

Page: CHECK-WEIGHT-784.md.  Own code from the laws.  Only K8 runs the helper's weight_784.py, if it is found, to
show what its answer does when the step in time is halved.  Units: a = c = 1; s = 1 half a plane's push; a weight m in E
is m A, A = pi^2 l/a, times s a^3; a clock is a/c.  Pairs of numbers: smallest and largest l.
  exact:    K1 (sign of a weight against a plane), K2's equation (a thin sheet outside a hole in five dimensions),
            K10's closed form, K12 (three times one hold + the other = nought).
  computed: K2 to K9, K12's sizes.  K6 to K8: heavy rings, a sheet without inertia that is at rest between them; the
            helper's sheet has inertia, so the two roads are independent.
  estimate: K4's amounts, K5's fall (the body's push on the sheet left out), K7's last word, K11.
  read:     l, r_h, the shortest writes, "lines snap at b/r^2 = 2.9 in clocks" (WIDTH-781), the ring's place and spread.
  assumed:  thin planes, round shapes, 676's law for the lines, no rub.
Run: python3 check_weight_784.py [--selftest | --mutants]
"""

import importlib.util
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.special import erfinv

PI = math.pi
AA = (PI**2 * 0.667e-9 / 8.5e-18, PI**2 * 10.607e-6 / 2.1e-16)
WRITE = (4e19, 9e20)
FIT = 2.6220576  # a bare neck's rest gap over sqrt(1 + b^2)
RING = (3.16, 0.84)


def two(v, f="%.1e"):
    return " / ".join(f % x for x in v)


# ------------------------------------------------------------ a thin sheet with lines round a hole of the bulk
def paces(kind, m, r, z):
    """clocks N and lengths p at a point, outside a weight of m E at the middle"""
    R2 = r * r + z * z
    if kind == "cold":
        H = 1 + m / (2 * R2)
        return 1 / H, math.sqrt(H)
    mu = m / (4 * R2)
    return (1 - mu) / (1 + mu), 1 + mu


def cost(kind, m, b, r, z):
    N, p = paces(kind, m, r, z)
    return math.log(N * p) + 0.5 * math.log((r * p) ** 4 + b * b)


def neck(m, b, a=1.0, kind="hole", top=150.0):
    """rest gap that a still neck of waist a wants, and its pull on the far planes"""
    h = 1e-5

    def rhs(s, y):
        r, z, th = y
        gr = (cost(kind, m, b, r + h, z) - cost(kind, m, b, r - h, z)) / (2 * h)
        gz = (cost(kind, m, b, r, z + h) - cost(kind, m, b, r, z - h)) / (2 * h)
        return [math.cos(th), math.sin(th), -math.sin(th) * gr + math.cos(th) * gz]

    out = lambda s, y: y[0] - top
    out.terminal = True
    under = lambda s, y: y[1] + 1e-3
    under.terminal = True
    q = solve_ivp(rhs, (0, 3 * top), [a, 0, PI / 2], events=[out, under], rtol=1e-9, atol=1e-11)
    if not len(q.t_events[0]):
        return float("nan"), float("nan")
    r, z, th = q.y[:, -1]
    c = math.exp(cost(kind, m, b, r, z)) * math.sin(th)
    return 2 * (z + c / r), 4 * PI * (c - m * z / (2 * r))


# ------------------------------------------------------------ heavy rings on a sheet that is at rest between them
_X, _W = np.polynomial.legendre.leggauss(40)
U1, W1 = (_X + 1) / 2, _W / 2
_X, _W = np.polynomial.legendre.leggauss(200)
U2, W2 = (_X + 1) / 2, _W / 2


class Gone(Exception):
    pass


def inner(a, r1, b, u=U1, w=W1):
    """height at r1 of a sheet that is upright at a"""
    if a >= r1:
        raise Gone("the ring is at the waist")
    x = u * math.sqrt(r1 - a)
    r = a + x * x
    return float((w * math.sqrt(r1 - a) * 2 * math.hypot(a * a, b) / np.sqrt((r + a) * (r * r + a * a))).sum())


def seg(c, r1, r2, b):
    r = r1 + U1 * (r2 - r1)
    return float((W1 * (r2 - r1) * c / np.sqrt(np.maximum(r**4 + b * b - c * c, 1e-9))).sum())


def outer(c, r1, b):
    r = r1 / U1
    return float((W1 / r1 * r * r * c / np.sqrt(np.maximum(r**4 + b * b - c * c, 1e-9))).sum())


def waist(r1, z1, b, a0):
    """the waist that fits the first ring, followed from a0"""
    f = lambda a: inner(a, r1, b) - z1
    a, v = a0, f(a0)
    s = 2e-3 if v > 0 else -2e-3
    for _ in range(3000):
        n = a + s
        if n >= r1 - 1e-6:
            raise Gone("the ring is at the waist")
        if n < 0.2:
            raise Gone("lines snap")
        vn = f(n)
        if v * vn <= 0:
            return brentq(f, min(a, n), max(a, n), xtol=1e-12)
        if abs(vn) > abs(v) + 1e-12:
            raise Gone("no still neck, runs open" if s > 0 else "fold")
        a, v = n, vn
        s *= 1.3 if abs(s) < 0.02 else 1
    raise Gone("lost")


def piece(r1, z1, r2, z2, b):
    """vertical pull of the sheet from one ring to the next (or far away), and which way it leaves the first"""
    dz, top = z2 - z1, math.sqrt(r1**4 + b * b) * (1 - 1e-7)
    f = (lambda q: outer(q, r1, b) - dz) if r2 is None else (lambda q: seg(q, r1, r2, b) - dz)
    if f(top) >= 0 >= f(-top):
        return brentq(f, -top, top, xtol=1e-11), 1
    sg = 1 if dz > 0 else -1  # it has to run inward first, down to a waist of its own

    def g(at):
        if r2 is None:
            return inner(at, r1, b) + inner(at, 60.0, b, U2, W2) + math.hypot(at * at, b) / 60 - abs(dz)
        return inner(at, r1, b) + inner(at, r2, b) - abs(dz)

    at = r1 * (1 - 1e-7)
    if g(at) > 0:
        return sg * top, 1
    while g(at) < 0:
        at -= 0.01 * r1
        if at < 0.3:
            raise Gone("lines snap")
    at = brentq(g, at, min(at + 0.01 * r1, r1 * (1 - 1e-7)), xtol=1e-11)
    return sg * math.hypot(at * at, b), -1


def pulls(R, Z, b, D0, a0):
    o = np.argsort(R)
    r, z, n = R[o], Z[o], len(R)
    a = waist(r[0], z[0], b, a0)
    c, way = [math.hypot(a * a, b)], []
    for i in range(n):
        q = piece(r[i], z[i], *((r[i + 1], z[i + 1]) if i < n - 1 else (None, D0 / 2)), b)
        c.append(q[0])
        way.append(q[1])
    return o, np.array(c), a, np.array(way)


def draw(R, Z, mu, soft):
    """gravity on each hollow ball from all of both planes, for K = A m^2 = 1: outward, upward"""
    a, b = R[:, None], R[None]
    P, M = (a + b) ** 2, (a - b) ** 2
    fr, fz = np.zeros(len(R)), np.zeros(len(R))
    for sg in (-1, 1):
        h = Z[:, None] + sg * Z[None]
        e = soft**2 if sg < 0 else 0
        p, d = P + h * h + e, M + h * h + e
        L = np.log(p / d)
        fr += 0.5 * mu * (((2 * (a + b) / p - 2 * (a - b) / d) / (4 * a * b) - L / (4 * a * a * b)) @ mu)
        fz += 0.5 * mu * ((2 * h * (1 / p - 1 / d) / (4 * a * b)) @ mu)
    return fr, fz


def load(b, D0, spot=RING, nr=5, soft=None, core=0.0, A=AA[0]):
    """rings of like weight, the sheet at rest under them, waist 1: the weight on each plane that fits the rest gap"""
    soft = 0.25 * spot[1] if soft is None else soft
    q = (np.arange(nr) + 0.5) / nr
    R, mu = spot[0] + spot[1] * math.sqrt(2) * erfinv(2 * q - 1), np.full(nr, 1 / nr)

    def shape(m, Z):
        f = A * (m * m * draw(R, Z, mu, soft)[1] - m * core * mu * Z / (R * R + Z * Z) ** 2)
        c, z, out = math.hypot(1, b), inner(1.0, R[0], b), []
        for i in range(nr):
            out.append(z)
            c -= f[i] / (4 * PI)
            if abs(c) >= math.sqrt(R[i] ** 4 + b * b):
                return 99.0, None
            if i < nr - 1:
                z += seg(c, R[i], R[i + 1], b)
        return 2 * (z + outer(c, R[-1], b)), np.array(out)

    Z = 1.3 * np.log(R + 0.1)
    for _ in range(400):
        hi = 1e-10
        while shape(hi, Z)[0] < D0:
            hi *= 1.5
        m = brentq(lambda k: shape(k, Z)[0] - D0, 0, hi, xtol=1e-17, rtol=1e-12)
        n = shape(m, Z)[1]
        if abs(n - Z).max() < 1e-10:
            break
        Z = (Z + n) / 2
    return R, Z, mu, m, soft


LAST = {}


def follow(b, D0, A=AA[0], spot=RING, nr=5, core=0.0, borne=0.0, rub=0.0, out=0.0, slope=False, tmax=9000.0, snap=2.9):
    """let the rings go (a part of the inward force borne; rubbed; thrown outward level, or along the plane's slope)"""
    R, Z, mu, m, soft = load(b, D0, spot, nr, None, core, A)
    M, K, st = m * A * mu, A * m * m, [1.0]

    def rhs(y):
        R, Z, V, W = y.reshape(4, nr)
        o, c, a, way = pulls(R, Z, b, D0, st[0])
        fr, fz = draw(R, Z, mu, soft)
        q = A * m * core * mu / (R * R + Z * Z) ** 2
        fr, fz, T2 = K * fr - q * R, K * fz - q * Z, R[o] ** 4 + b * b
        side = way * np.sqrt(np.maximum(T2 - c[1:] ** 2, 0)) - np.sqrt(np.maximum(T2 - c[:-1] ** 2, 0))
        LAST.update(R=R.copy(), Z=Z.copy(), draw=-fr.sum(), sheet=4 * PI * side.sum())
        fz[o] += 4 * PI * (c[1:] - c[:-1])
        fr[o] += 4 * PI * side
        return np.r_[V, W, (1 - borne) * fr / M - rub * V, fz / M]

    th = np.zeros(nr)
    if slope:
        c = pulls(R, Z, b, D0, 1.0)[1]
        T = np.sqrt(R**4 + b * b)
        th = (np.arcsin(c[:-1] / T) + np.arcsin(c[1:] / T)) / 2
    dt = 0.03 / out if out else 0.05 / math.sqrt(m + 3 * core)
    y, t = np.r_[R, Z, out * np.cos(th), out * np.sin(th)], 0.0
    end = "stands"
    try:
        while t < tmax:
            k1 = rhs(y)
            k2 = rhs(y + dt / 2 * k1)
            k3 = rhs(y + dt / 2 * k2)
            y = y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + rhs(y + dt * k3))
            t += dt
            st[0] = pulls(y[:nr], y[nr : 2 * nr], b, D0, st[0])[2]
            if b / st[0] ** 2 > snap:
                end = "lines snap"
                break
            if st[0] > 2.5:
                end = "runs open"
                break
    except Gone as g:
        end = str(g)
    return end, t, st[0], float(y[:nr].min()), float(y[nr : 2 * nr].min()), m


# ------------------------------------------------------------ lines of a body at the centre, in the bulk
def field(a, b, shut, n1=30, n2=110, k=40, lo=0.3, hi=300.0):
    """energy of a field of count one that leaves by both mouths; the plane keeps the lines out, or takes their ends"""
    x = np.linspace(0, 1, 4001) ** 2 * math.sqrt(math.log(1e4 / a))
    r, c = a * np.exp(x * x), math.hypot(a * a, b)
    f = np.r_[c / a, c * 2 * x[1:] * r[1:] / np.sqrt(r[1:] ** 4 - a**4)]
    z = np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))]
    la = math.log(a)
    X = np.r_[-np.linspace(1, 0, n1 + 1) * math.sqrt(la - math.log(lo)),
              np.linspace(0, 1, n2 + 1)[1:] * math.sqrt(math.log(hi) - la)]
    top = np.where(X <= 0, PI / 2, np.interp(np.exp(la + np.sign(X) * X * X), np.hypot(r, z), np.arctan2(r, z)))
    eta, j = np.linspace(0, 1, k + 1), np.arange(k)
    at = lambda i, j: i * (k + 1) + j
    rows, cols, vals, g = [], [], [], 1 / math.sqrt(3)
    for i in range(len(X) - 1):
        dx = X[i + 1] - X[i]
        for t in ((1 - g) / 2, (1 + g) / 2):
            xx = X[i] + t * dx
            ro, dr = la + math.copysign(xx * xx, xx), 2 * abs(xx)
            ch, dch = top[i] + t * (top[i + 1] - top[i]), (top[i + 1] - top[i]) / dx
            for s in ((1 - g) / 2, (1 + g) / 2):
                et = eta[:-1] + s / k
                wt = PI * math.exp(2 * ro) * np.sin(et * ch) ** 2 * ch * dr * dx / k
                Nx, Ne = (-(1 - s) / dx, -s / dx, (1 - s) / dx, s / dx), (-(1 - t) * k, (1 - t) * k, -t * k, t * k)
                ids = (at(i, j), at(i, j + 1), at(i + 1, j), at(i + 1, j + 1))
                gr = [(Nx[q] - et * dch / ch * Ne[q]) / dr for q in range(4)]
                for p in range(4):
                    for q in range(4):
                        rows.append(ids[p])
                        cols.append(ids[q])
                        vals.append(wt * (gr[p] * gr[q] + Ne[p] * Ne[q] / ch**2))
    n = len(X) * (k + 1)
    K = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tocsr()
    F, e = np.zeros(n), (np.arange(4000) + 0.5) / 4000
    w = np.sin(e * PI / 2) ** 2
    i, u = (e * k).astype(int), e * k - (e * k).astype(int)
    np.add.at(F, i, w / w.sum() / 2 * (1 - u))
    np.add.at(F, i + 1, w / w.sum() / 2 * u)
    fix = [at(len(X) - 1, q) for q in range(k + 1)] + ([] if shut else [at(i, k) for i in range(len(X)) if X[i] >= 0])
    free = np.setdiff1d(np.arange(n), fix)
    ph = np.zeros(n)
    ph[free] = spsolve(K[free][:, free], F[free])
    return float(F @ ph), FIT * math.sqrt(a * a + b * b / a**2)


# ------------------------------------------------------------ the ring's own press
def along(b, D, spot, nr=24):
    """inward force along the plane on each share, s a^2"""
    R, Z, mu, m, soft = load(b, D, spot, nr, 2.5 * spot[1] / nr)
    fr, fz = draw(R, Z, mu, soft)
    c, T = pulls(R, Z, b, D, 1.0)[1], np.sqrt(R**4 + b * b)
    th = (np.arcsin(c[:-1] / T) + np.arcsin(c[1:] / T)) / 2
    return R, mu, -(fr * np.cos(th) + fz * np.sin(th)) / mu * AA[0] * m * m, m


def squeeze(b, D, spot):
    R, mu, g, m = along(b, D, spot)
    return float((np.exp(-(((R - spot[0]) / spot[1]) ** 2) / 2) / spot[1] / math.sqrt(2 * PI) * g / (8 * PI * R)).max())


# ------------------------------------------------------------ the checks
def k1(mut=False):
    """force law T1.T2 - tr tr/3 for a weight at rest and a plane -s eta (along t, x, y, z; w across)"""
    eta = np.diag([-1.0, 1, 1, 1, 1])
    wall = -eta @ np.diag([1.0, 1, 1, 1, 0])
    low = lambda T: eta @ T @ eta
    tr = lambda T: float((eta * T).sum())
    f = lambda T: float((T * low(wall)).sum()) - tr(T) * tr(wall) / (3 if not mut else 5)
    rest = f(np.diag([1.0, 0, 0, 0, 0]))
    other = [f(np.diag([0.0] * i + [1.0] + [0.0] * (4 - i))) for i in (1, 4)]
    r = (np.arange(400000) + 0.5) * 1e-3
    flat = lambda h: PI * (float((r * r / (r * r + h * h) - 1).sum()) * 1e-3 - h * (PI / 2 - math.atan(400 / h)))
    push = (flat(1.999) - flat(2.001)) / 2e-3
    ok = abs(rest + 1 / 3) < 1e-12 and abs(push / (PI**2 / 2) - 1) < 1e-3 and other[0] > 0 and other[1] > 0
    return ok, (
        "draw of a plane on a weight at rest: %.3f of weight x s (under nought: it pushes); of a press along it %.3f, "
        "across it %.3f. So only what presses with (along, all three) + 4 (across) > its weight draws. Flat plane: "
        "%.3f s a^2 for each E, at any distance" % (rest, *other, push)
    )


def k2(mut=False):
    """the neck in the outside of a hole (or a cold magnetic one) at the exact centre, not only at first order"""
    ms = (0.0, 0.1, 0.5, 1.0, 2.0) if not mut else (0.0, -0.1, -0.2, -0.4, -0.6)
    gaps = {k: [neck(m, 1.4, kind=k)[0] for m in ms] for k in ("hole", "cold")}
    far, need = [], []
    for b in (1.25, 1.4):
        D0, F = FIT * math.sqrt(1 + b * b), []
        for m in (-0.01, 0.01):
            a = brentq(lambda a: neck(m, b, a)[0] - D0, 0.9, 1.1, xtol=1e-7)
            F.append(neck(m, b, a)[1])
        far.append((F[0] - F[1]) / 0.02)
        need.append(brentq(lambda m: neck(m, b)[0] - 5.6, -1.2, -0.5, xtol=1e-3))
    ok = all(x > y for g in gaps.values() for x, y in zip(g, g[1:])) and 0.7 < -need[1] < 0.8
    ok = ok and abs(far[0] - 22) < 0.5 and abs(far[1] - 17.6) < 0.4
    return ok, (
        "with 0, 0.1, 0.5, 1, 2 E at the centre the neck fits rest gaps of %s (cold and magnetic: %s): it pushes, at "
        "any weight. Push on the far planes %s s a^2 for each E (b 1.25, 1.4). To stand at 5.6 as with the ring: %s E, "
        "not -1.4" % (*(", ".join("%.2f" % x for x in g) for g in gaps.values()), two(far, "%.1f"), two(need, "%.2f"))
    )


def k3(mut=False):
    """lines and rest gap kept, weight added at the centre: when do the lines snap?"""
    out = []
    for b in (1.25, 1.4):
        D0, a = FIT * math.sqrt(1 + b * b), math.sqrt(b / 2.9)
        for k in ("hole", "cold"):
            out.append(brentq(lambda m: neck(m, b, a, k)[0] - D0, 0.05, 0.6, xtol=1e-3) * (1 if not mut else 9))
    ok = all(0.2 < q < 0.4 for q in out)
    return ok, (
        "a neck that needs no ring (rest gap 4.2, 4.5) has its lines snapped by %.2f E at the centre (cold %.2f), %.2f "
        "(%.2f) at b 1.4" % tuple(out)
    )


def k4(mut=False):
    """a cold body's own lines in the bulk: which way they move the planes"""
    out = []
    for shut in (True, False):
        for b in (1.25, 1.4):
            (u1, d1), (u2, d2) = field(0.97, b, shut), field(1.03, b, shut)
            out.append((u1 - u2) / (d1 - d2) * (1 if not mut else -1))
    cold = 2 * PI**2 * out[1]  # its count is 2 pi^2 A m^2 squared: like cold bodies are in balance
    beat = [17.6 / (cold * A) for A in AA] if cold > 0 else [9, 9]
    ring = [math.sqrt(17.6 * 0.75 / (cold * A)) for A in AA] if cold > 0 else [9, 9]
    ok = min(out[:2]) > 0 > max(out[2:]) and max(ring) < 1e-3
    return ok, (
        "energy of the lines for each a more of rest gap, count one: kept out by our plane %+.3f, %+.3f (b 1.25, 1.4: "
        "they draw the planes together); ending on it %+.3f, %+.3f (they push). Kept out they beat the weight's push "
        "from %s E, and do the ring's work at 5.6 with some %s E" % (*out, two(beat), two(ring))
    )


def k5(mut=False):
    """a body at the centre draws weights that lie on both planes: how much less they may be, and how they go"""
    rows = []
    for A in AA:
        for core in (0.0, 0.1):
            m = load(1.4, 5.6, core=core if not mut else 0.0, A=A)[3]
            q = follow(1.4, 5.6, A, core=core if not mut else 0.0)
            rows.append((m, m * A * 0.399 / RING[1] / (4 * PI * RING[0] ** 2), q[1], q[0]))
    ok = rows[1][0] < rows[0][0] / 50 and rows[3][0] < rows[2][0] / 1000 and all(q[3] == "lines snap" for q in rows)
    return ok, (
        "ring at 3.16 a, rest gap 5.6: %s E alone, %s with 0.1 E at the centre; packing %s against %s s; let go the "
        "lines snap after %s against %s clocks"
        % tuple(two((rows[i][j], rows[i + 2][j]), f) for j, f in enumerate(("%.1e", "%.0e", "%.0f")) for i in (0, 1))
    )


def k6(mut=False):
    """let go freely"""
    kw = dict(borne=0.0 if not mut else 0.95)
    a = [follow(1.4, 5.5, A, **kw) for A in AA] + [follow(1.25, 8.4, A, **kw) for A in AA]
    near = [follow(b, 5.6, spot=(1.7, 0.3), **kw) for b in (1.25, 1.4)]
    one = follow(1.4, 5.5, nr=1, **kw)
    ok = all(q[0] == "lines snap" for q in a + near + [one]) and 210 < a[0][1] < 265 and 145 < a[2][1] < 185
    return ok, (
        "let go, all snap: after %s clocks at 5.5, %s at 8.4; one thin ring %.0f; ring at 1.7 a, 5.6: %.0f, %.0f. "
        "Nearest ring then %.2f to %.2f a out and %.2f to %.2f above the middle"
        % (two([q[1] for q in a[:2]], "%.0f"), two([q[1] for q in a[2:]], "%.0f"), one[1], near[0][1], near[1][1],
           *(f(q[j] for q in a + near) for j in (3, 4) for f in (min, max)))
    )


def k7(mut=False):
    """let down slowly: where the weight ends"""
    rows = []
    for kw in (dict(borne=0.5), dict(borne=0.8), dict(borne=0.95), dict(borne=0.98), dict(rub=0.02), dict(rub=0.1)):
        q = follow(1.4, 5.5, **(kw if not mut else {}))
        rows.append((kw, q, LAST["draw"], LAST["sheet"]))
    snap = [q[0] == "lines snap" for _, q, _, _ in rows]
    low = [q for kw, q, _, _ in rows if q[0] != "lines snap"]
    ok = snap == [True, True, False, False, True, False] and all(q[4] < 0.2 and q[3] - q[2] < 0.05 for q in low)
    ok = ok and all(d > 5 * abs(s) for _, q, d, s in rows if q[0] != "lines snap")
    return ok, "rest gap 5.5, b 1.4. " + "; ".join(
        "%s: %s after %.0f, waist %.2f, first ring %.2f out, %.2f up%s"
        % ("%s %.2f" % list(kw.items())[0], q[0], q[1], q[2], q[3], q[4],
           "" if q[0] == "lines snap" else " (its draw inward %.0f, the sheet's push outward %.0f)" % (d, s))
        for kw, q, d, s in rows
    )


def k8(mut=False):
    """thrown outward: level, or along the plane's own slope; and the helper's run with finer steps"""
    lev = [follow(1.4, 5.5, out=v) for v in (0.03, 0.1, 0.3)]
    slo = [follow(1.4, 5.5, out=v, slope=not mut) for v in (0.03, 0.1, 0.3)]
    here = os.path.dirname(os.path.abspath(__file__))
    seen = "weight_784.py not found"
    for p in (here, os.path.join(here, "..", "..", "r784", "weight")):
        p = os.path.join(p, "weight_784.py")
        if os.path.exists(p) and not mut:
            sys.dont_write_bytecode = True
            sp = importlib.util.spec_from_file_location("weight_784", p)
            w = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(w)
            g = lambda dt, v: "%s after %.1f" % w.go(1.4, 5.5, w.U[0]["A"], vout=v, tmax=60, dt=dt)[:2]
            seen = "the helper's own run, level, steps of 0.025, 0.0125, 0.00625: " + "; ".join(
                "at %.2f c %s" % (v, ", ".join(g(dt, v) for dt in (0.025, 0.0125, 0.00625))) for v in (0.03, 0.1)
            )
            break
    ok = all(q[0] != "lines snap" for q in lev) and all(q[0] == "lines snap" for q in slo)
    return ok, (
        "at 0.03, 0.1, 0.3 c: level %s; along the slope %s. %s"
        % ("; ".join("%s after %.0f" % q[:2] for q in lev), "; ".join("%s after %.0f" % q[:2] for q in slo), seen)
    )


def k9(mut=False):
    """the press of a ring that bears itself; and of a stiff ball farther out from which it hangs"""
    spots = ((1.7, 0.5), RING, (4.2, 1.1))
    p = [[squeeze(1.4, D, s) for D in (8.4, 6.0, 5.6, 5.3)] for s in spots[1:]]
    p17 = squeeze(1.4, 8.4, (1.7, 0.3))
    R, mu, g, m = along(1.4, 8.4, RING)
    F = float((g * mu).sum())
    hung = [F * 0.399 / (x / 4) / (8 * PI * x) * (1 if not mut else 30) for x in (3.16, 5.0, 8.0)]
    G = 4 * PI * RING[0] ** 2
    ok = 2.2 < p[0][0] < 2.7 and 6 < p17 < 8 and hung[1] < 1.1 and hung[2] < 0.5
    return ok, (
        "press at rest gaps 8.4, 6, 5.6, 5.3: %s s at 3.16 a, %s at 4.2; %.1f at 1.7 (8.4, spread 0.3). The whole "
        "inward force at 8.4 is %.0f s a^2; borne by a stiff ball at 5 or 8 a (spread a quarter) that ball presses "
        "with %.2f or %.2f s, and the ring's ropes draw with %.1f s"
        % (", ".join("%.2f" % x for x in p[0]), ", ".join("%.2f" % x for x in p[1]), p17, F, hung[1], hung[2], F / G)
    )


def k10(mut=False):
    """the most the neck's lines bear if the stuff also leans on stuff nearer in, along the lines"""
    cap = lambda q: q - math.sqrt(1 + q * q) + 1  # sum of 2 q (1 - q/sqrt(1 + q^2))/r over r, q = b/r^2
    r = np.linspace(1.2, 400, 4000001)
    q = 1.4 / r**2
    f = 2 * q * (1 - q / np.sqrt(1 + q * q)) / r
    same = abs(float(((f[1:] + f[:-1]) / 2).sum() * (r[1] - r[0])) / cap(1.4 / 1.44) - 1)

    def asked(b, D):
        R, mu, g, m = along(b, D, RING, 12)
        return float((g * mu / (4 * PI * R * R)).sum())

    out = []
    for b in (1.25, 1.4):
        for rin in (2.1, 1.2):
            c = cap(b / rin**2) * (1 if not mut else 0.1)
            lo = FIT * math.sqrt(1 + b * b) + 0.1
            out.append(brentq(lambda D: asked(b, D) - c, lo, 8.4, xtol=0.01) if asked(b, lo) < c else lo)
    part = [cap(1.4 / x**2) / asked(1.4, D) for D in (8.4, 5.6) for x in (2.1, 1.2)]
    ok = same < 1e-3 and 4.6 < out[0] < out[1] < 5.4 and 4.8 < out[2] < out[3] < 5.6
    return ok, (
        "lines can bear the ring at 3.16 a up to rest gaps of %.2f (stuff down to 2.1 a) or %.2f (down to 1.2 a) at b "
        "1.25, %.2f or %.2f at 1.4; of what is asked: %.2f, %.2f at 8.4, %.2f, %.2f at 5.6" % (*out, *part)
    )


def k11(mut=False):
    """circling pieces, like poles, held light, by mean densities"""
    R, mu, g, m0 = along(1.4, 8.4, RING)
    F, out = float((g * mu).sum()), []
    for A, held in zip(AA, (1e-7, 2e-10)):
        m = m0 * math.sqrt(AA[0] / A)
        v = math.sqrt(F * RING[0] / (m * A))
        V = 2 * math.sqrt(PI) * RING[1] * 4 * PI * RING[0] ** 2  # one over the mean density of a share
        out.append((V * math.sqrt(2) * v / (2 * PI * m), F / (4 * PI * 1.3 * m * 1.4 / RING[0] ** 2),
                    2 * (held / m) ** 2 * (1 if not mut else 1e9), v))
    ok = 150 < out[0][0] < 600 and out[0][1] > 1e4 and out[0][2] < 1e-8 and out[1][2] < 1e-10
    return ok, (
        "at 8.4: circling pieces meet after some %s clocks (pace %s c); like poles on holes too weak by %s; light in "
        "lines gives %s of the pull"
        % tuple(two([q[j] for q in out], f) for j, f in ((0, "%.0f"), (3, "%.4f"), (1, "%.0e"), (2, "%.0e")))
    )


def k12(mut=False):
    """is the body held at the centre by the sheet? first order, all of both planes"""
    out = []
    for b in (1.05, 1.25, 1.4):
        x = np.linspace(0, 1, 200001)[1:] * math.sqrt(300)
        r, dx = 1 + x * x, x[1] - x[0]
        T2, root = r**4 + b * b, np.sqrt((r + 1) * (r * r + 1))
        zp = 2 * math.hypot(1, b) / root
        z = np.cumsum(zp) * dx - zp * dx / 2
        w, R2 = 4 * PI * T2 / root * (2 * r**4 / T2 - 1) * dx, r * r + z * z
        out.append((float((w * (8 * z * z / R2**3 - 2 / R2**2)).sum()),
                    float((w * (8 * r * r / 3 / R2**3 - 2 / R2**2)).sum()) * (1 if not mut else -1)))
    worst = max(abs(a + 3 * c) for a, c in out)
    ok = worst < 1e-6 and all(a * c < 0 for a, c in out)
    slow = [math.sqrt(A / abs(q)) for A in AA for q in (max(min(a, c) for a, c in out), min(min(a, c) for a, c in out))]
    return ok, (
        "holds along the tube and across it, b 1.05, 1.25, 1.4: %s; one + 3 x the other = %.0e: always one way out, "
        "e-fold %.0e to %.0e, or %.0e to %.0e clocks"
        % (", ".join("%.2f, %.2f" % q for q in out), worst, slow[1], slow[0], slow[3], slow[2])
    )


ALL = (k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12)


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for i, f in enumerate(ALL):
        t1 = time.time()
        if mut:
            try:
                ok = f(True)[0]
            except Exception as x:  # a crash is no catch
                ok = True
                print("    K%d crashed: %s" % (i + 1, x))
            print("K%d mutant" % (i + 1), "NOT CAUGHT" if ok else "caught", "[%.0f s]" % (time.time() - t1), flush=True)
            bad += bool(ok)
        else:
            ok, text = f()
            print("K%d" % (i + 1), "ok  " if ok else "FAIL", text, "[%.0f s]" % (time.time() - t1), flush=True)
            bad += not ok
    print("%s, %.0f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
