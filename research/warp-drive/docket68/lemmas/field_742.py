#!/usr/bin/env python3
"""field_742.py -- item 742, the field's part: may two walls of the heavy field be joined by a neck, and what happens
when they are brought together.  Own code; numpy, scipy, sympy; no script of the record is imported; no
literature searched.

THE FIELD (READ: HEAVY-659.md; ell_heavy.py L1).  u = phi/f, V = (f^2/2t^2) cos^2 u in flat space.  With psi = 2u + pi:
    psi_tt = psi_rr + (2/r) psi_r + psi_zz - sin psi      (units: the wall's thickness t = 1, c = 1)
Sheets of three dimensions, round about a point, in a bulk of four: r in the sheet, z across.  One wall: psi goes by
2 pi, its push is 8 in these units.  All energies are given in pushes sigma times t^3, or against E.
ASSUMED: flat space, no weight, one classical field, all round.  The bulk's own bend is t/ell = 1e-10 to 1e-16.
METHOD: finite volumes in r and z, second order, leapfrog in time, half the space by the mirror z -> -z.

  python3 field_742.py --selftest        every check, and then its mutant (must fail); under a minute
  python3 field_742.py --heavy NAME      one saved run, each under a minute; writes field_742.json (names: --names)
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from scipy.special import ellipk, ellipkinc

HERE = os.path.dirname(os.path.abspath(__file__))
SAVE = os.path.join(HERE, "field_742.json")
TP, PI = 2 * math.pi, math.pi
FINF = ellipk(-1.0)                                       # 1.31103: a sheet can be bent by this many neck radii
G, C, HB, EV = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19


def wall(x):
    return 4 * np.arctan(np.exp(np.clip(x, -600, 300)))


def slope(x):
    return 2 / np.cosh(np.clip(x, -300, 300))


class Box:
    """half the space, z > 0.  par = +1: psi even in z (opposite walls); -1: psi - 2 pi odd (like walls);
    0: all of z, no mirror"""

    def __init__(self, R, Z, dx, par=1, d=3, force=1.0, leaky=False):
        self.dx, self.par, self.force, self.leaky = dx, par, force, leaky
        nr, nz = int(round(R / dx)), int(round(Z / dx))
        self.r, self.z = (np.arange(nr) + 0.5) * dx, (np.arange(nz) + 0.5) * dx - (0 if par else Z / 2)
        e = np.arange(nr + 1) * dx
        self.vol = ((e[1:] ** d - e[:-1] ** d) / d)[:, None]
        self.face = (e[1:-1] ** (d - 1))[:, None]
        self.ball = np.sqrt(self.r[:, None] ** 2 + self.z[None, :] ** 2)

    def acc(self, p):
        dx = self.dx
        a = -self.force * np.sin(p)
        flow = self.face * (p[1:] - p[:-1]) / dx
        q = np.zeros_like(p)
        q[:-1] += flow
        q[1:] -= flow * (0.98 if self.leaky else 1)
        a += q / self.vol
        up = (p[:, 1:] - p[:, :-1]) / dx ** 2
        a[:, :-1] += up
        a[:, 1:] -= up
        if self.par < 0:
            a[:, 0] += (2 * TP - 2 * p[:, 0]) / dx ** 2
        return a

    def dens(self, p, v):
        """energy in each cell, both halves, without the 4 pi"""
        dx = self.dx
        e = self.vol * dx * (v ** 2 / 2 + 2 * np.sin(p / 2) ** 2)
        g = 0.25 * self.face * (p[1:] - p[:-1]) ** 2
        e[:-1] += g
        e[1:] += g
        g = 0.25 * self.vol * (p[:, 1:] - p[:, :-1]) ** 2 / dx
        e[:, :-1] += g
        e[:, 1:] += g
        if self.par < 0:
            e[:, 0] += 0.25 * self.vol[:, 0] * (2 * TP - 2 * p[:, 0]) ** 2 / dx
        return 2 * e if self.par else e

    def run(self, p, v, T, watch, every=1.0, soak=None):
        dt = 0.5 * self.dx
        k, a = max(1, int(round(every / dt))), self.acc(p)
        out = [watch(0.0, p, v)]
        for i in range(1, int(math.ceil(T / dt)) + 1):
            v = v + 0.5 * dt * a
            p = p + dt * v
            a = self.acc(p)
            v = v + 0.5 * dt * a
            if soak is not None:
                v = v * soak
            if i % k == 0:
                out.append(watch(i * dt, p, v))
                if out[-1][-1] == "stop":
                    break
        return p, v, out

    def edge(self, p, lev=PI):
        """the outermost radius on z = 0 where psi crosses lev: the neck's radius.  0: no neck there"""
        q = p[:, 0] - lev
        i = np.nonzero(q[1:] * q[:-1] <= 0)[0]
        return float(self.r[i[-1]] + self.dx * q[i[-1]] / (q[i[-1]] - q[i[-1] + 1])) if len(i) else 0.0


def bend(x):
    """the still thin neck: z/a at r = a x, the integral of ds/sqrt(s^4 - 1)"""
    return ellipk(-1.0) - ellipkinc(np.arcsin(1 / x), -1.0)


def neck(b, a, D):
    """two opposite walls joined by a neck of radius a, D apart far off: the still thin shape, stretched in z to D"""
    q = np.linspace(PI / 2, math.asin(a / (1.5 * b.r[-1] + a)), 40001)
    r, z = a / np.sin(q), D / 2 * bend(1 / np.sin(q)) / FINF
    R, Z = np.meshgrid(b.r, b.z, indexing="ij")
    d = cKDTree(np.c_[np.r_[r, r], np.r_[z, -z]]).query(np.c_[R.ravel(), Z.ravel()])[0].reshape(R.shape)
    top = np.where(b.r > a, D / 2 * bend(np.maximum(b.r / a, 1.0)) / FINF, -1.0)[:, None]
    return wall(np.where(Z < top, d, -d))


def neck_run(a, D, dx, T, lo=0.6, hi=1.5, every=0.5, **kw):
    b = Box(a + min(T, 1.5 * D + 40) + 4, D / 2 + min(T, 20) + 3, dx, **kw)
    p = neck(b, a, D)
    o = b.run(p, 0 * p, T, lambda t, p, v: (t, b.edge(p), "" if lo * a < b.edge(p) < hi * a else "stop"), every)[2]
    return np.array([x[:2] for x in o])


def threshold(D, dx, lo=0.33, hi=0.42, n=7):
    for _ in range(n):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if neck_run(m * D, D, dx, 2.6 * D, every=1.0)[-1, 1] > m * D else (m, hi)
    return (lo + hi) / 2


def kicked(kind, D, speed, size, width, R, T, dx, like=False, every=1.0, par=None):
    """flat walls D apart; a patch of each (a ball, or a shell at radius size) is sent toward the other"""
    b = Box(R, D / 2 + 22, dx, par=(-1 if like else 1) if par is None else par)
    r, z = b.r[:, None], b.z[None, :]
    sent = 0.5 * (1 - np.tanh((r - size) / width)) if kind == "ball" else np.exp(-((r - size) / width) ** 2)
    V = speed * sent
    g, s = 1 / np.sqrt(1 - V * V), 1 if like else -1
    up, dn = g * (z + D / 2), g * (z - D / 2)
    p, v = wall(up) + s * wall(dn), -g * V * slope(up) + s * g * V * slope(dn)
    e0, extra = b.dens(p, v).sum(), b.dens(p, v).sum() - 16 * b.vol.sum()

    def watch(t, p, v):
        c = p[0] - (3 * PI if like else PI)
        i = np.nonzero(c[1:] * c[:-1] < 0)[0]
        return (t, b.edge(p), float(p[0, 0] / TP), float(b.z[i[0]]) if len(i) else -1.0,
                float((b.dens(p, v).sum() - e0) / extra), float(np.abs(p[:, 0] - TP).max()), "")
    return b.run(p, v, T, watch, every)[2]


def cradle(like, D=12.0, speed=0.8, size=14.0, R=56.0, Z=56.0, T=44.0, dx=0.2):
    """all of z, no mirror put in: only the lower wall's patch is sent up.  Heights of both walls on the axis"""
    b = Box(R, Z, dx, par=0)
    r, z, s = b.r[:, None], b.z[None, :], 1 if like else -1
    V = speed * 0.5 * (1 - np.tanh((r - size) / 1.5))
    g = 1 / np.sqrt(1 - V * V)
    p = wall(g * (z + D / 2)) + s * wall(z - D / 2)
    v = -g * V * slope(g * (z + D / 2))
    e0, extra = b.dens(p, v).sum(), b.dens(p, v).sum() - 16 * b.vol.sum()

    def watch(t, p, v):
        at = []
        for lev in ((PI, 3 * PI) if like else (PI, -PI)):
            q = p[0] - lev
            i = np.nonzero(q[1:] * q[:-1] < 0)[0]
            at += [float(b.z[i[0]]), float(b.z[i[-1]]), len(i)] if len(i) else [99.0, 99.0, 0]
        return [t] + at + [float((b.dens(p, v).sum() - e0) / extra), ""]
    return b.run(p, v, T, watch, 2.0)[2]


def at_once(a, D, R, Z, T, dx, part="both", every=1.0, soak=False, **kw):
    """CHECK-741's start: at t = 0 both sheets, at rest, touch on the whole sphere r = a.  part = inner: only the
    closed piece that is left over; outer: only the joined sheet"""
    b = Box(R, Z, dx, **kw)
    r = b.r[:, None]
    h = D / 2 * np.abs(r * r - a * a) / (r * r + a * a)
    h = np.where(r < a, h, 0) if part == "inner" else np.where(r > a, h, 0) if part == "outer" else h
    p = wall(b.z[None, :] + h) - wall(b.z[None, :] - h)
    e0 = b.dens(p, 0 * p).sum()
    far = min(R, Z)
    damp = np.exp(-0.25 * dx * np.clip((b.ball - 0.55 * far) / (0.45 * far), 0, 1) ** 2) if soak else None

    def watch(t, p, v):
        e = b.dens(p, v)
        return t, b.edge(p), float(p[0, 0] / TP), float(e[b.ball < 8].sum()), float(e[b.ball < a].sum()), \
            float(e.sum() / e0 - 1), ""
    return b.run(p, 0 * p, T, watch, every, damp)[2]


# ---------------------------------------------------------------------------------------------- saved runs
def rnd(o, n=5):
    return [[round(float(x), n) for x in row if not isinstance(x, str)] for row in o]


def h_shape():
    """the threshold for CHECK-741's own shape, held at rest at the start, D = 20"""
    lo, hi = 0.25, 0.5
    for _ in range(7):
        a = 10 * (lo + hi)
        r = next((x[1] for x in at_once(a, 20, a + 48, 34, 44, 0.25, "outer") if not 0.4 * a < x[1] < 1.8 * a), a)
        lo, hi = (lo, a / 20) if r > a else (a / 20, hi)
    return (lo + hi) / 2


def h_rate():
    A = [neck_run(x * 20, 20.0, 0.2, 60, 0.5, 1.6) for x in (0.3742, 0.3750)]
    n = min(map(len, A))
    t, gap = A[0][:n, 0], np.log(np.abs(A[1][:n, 1] - A[0][:n, 1]))
    k = (t > 8) & (t < 32)
    s = float(np.polyfit(t[k], gap[k], 1)[0])
    return {"rate_per_t": s, "rate_times_a": s * 0.3746 * 20}


def h_grid():
    shut = {}
    for dx in (0.4, 0.2, 0.1):
        o = neck_run(6.0, 20.0, dx, 9, 0.0, 9)
        shut[str(dx)] = float(np.interp(8.0, o[:, 0], o[:, 1]))
    left = {str(dx): rnd([at_once(12, 12, 50, 50, 30, dx, "inner", 5.0)[-1]])[0] for dx in (0.4, 0.2, 0.1)}
    s = [shut[k] for k in ("0.4", "0.2", "0.1")]
    return {"neck a=6 D=20: radius at t=8": shut, "order": math.log2((s[0] - s[1]) / (s[1] - s[2])),
            "left-over at t=30: t, edge, axis, E<8, E<a, drift": left}


HEAVY = {
    "thr6": lambda: threshold(6, 0.2), "thr8": lambda: threshold(8, 0.2), "thr12": lambda: threshold(12, 0.2),
    "thr12fine": lambda: threshold(12, 0.125), "thr20": lambda: threshold(20, 0.2),
    "thr30": lambda: threshold(30, 0.2), "thr40": lambda: threshold(40, 0.25),
    "thrshape": h_shape, "rate": h_rate, "grid": h_grid,
    "tube": lambda: rnd(neck_run(8.0, 40.0, 0.15, 13, 0.0, 9)),
    "ball": lambda: rnd(kicked("ball", 12, 0.6, 14, 1.5, 60, 40, 0.1, every=2)),
    "shell": lambda: rnd(kicked("shell", 12, 0.8, 24, 5, 60, 28, 0.1, every=2)),
    "smallpatch": lambda: rnd(kicked("ball", 30, 0.97, 6, 0.8, 50, 56, 0.1, every=2)),
    "like": lambda: rnd(kicked("ball", 12, 0.6, 14, 1.5, 60, 60, 0.2, like=True, every=2)),
    "likefast": lambda: rnd(kicked("ball", 12, 0.95, 14, 1.5, 60, 60, 0.1, like=True, every=2)),
    "cradle": lambda: rnd(cradle(True)), "cradleopp": lambda: rnd(cradle(False)),
    "once": lambda: rnd(at_once(12, 12, 58, 28, 40, 0.1, every=2)),
    "oncesmall": lambda: rnd(at_once(10, 40, 60, 42, 60, 0.2, every=2)),
    "left12": lambda: rnd(at_once(12, 12, 60, 60, 600, 0.25, "inner", 20, True)),
    "left12fine": lambda: rnd(at_once(12, 12, 45, 45, 600, 0.15, "inner", 20, True)),
    "left24": lambda: rnd(at_once(24, 12, 80, 80, 400, 0.25, "inner", 20, True)),
}


def heavy(name):
    old = json.load(open(SAVE)) if os.path.exists(SAVE) else {}
    t0 = time.time()
    old[name] = {"made by": "python3 field_742.py --heavy " + name, "result": HEAVY[name]()}
    old[name]["seconds"] = round(time.time() - t0, 1)
    with open(SAVE, "w") as fh:
        json.dump(old, fh, indent=None, separators=(",", ":"))
        fh.write("\n")
    print(name, old[name]["seconds"], "s", str(old[name]["result"])[:400])


def saved(name):
    return json.load(open(SAVE))[name]["result"]


if __name__ == "__main__" and "--heavy" in sys.argv:
    heavy(sys.argv[sys.argv.index("--heavy") + 1])
    sys.exit(0)
if __name__ == "__main__" and "--names" in sys.argv:
    print(" ".join(HEAVY))
    sys.exit(0)


# ------------------------------------------------------------------------------------------------ the checks
def c1(mut):
    """KIND (exact): go up through the neck's hole and down again outside.  The hole gives no turn; the two walls give
    s1 + s2.  A field with a value everywhere needs 0.  Counted also on a drawn field, by its own steps round a loop"""
    r0, w = 10.0, np.linspace(0, TP, 4001)
    r, z = r0 + 7 * np.cos(w), 9 * np.sin(w)
    got = {}
    for name, s in (("opposite", -1), ("like", 1)):
        h = np.where(r > r0, 5 * (r * r - r0 * r0) / (r * r + r0 * r0), 0)
        p = np.where(r > r0, wall(z + h) + s * wall(z - h), 0.0)
        step = np.diff(p)
        step = (step + PI) % TP - PI if not mut else np.abs((step + PI) % TP - PI) * np.sign(z[1:])
        got[name] = float(step.sum() / TP)
    ok = abs(got["opposite"]) < 1e-6 and abs(abs(got["like"]) - 2) < 1e-6
    return ok, "turns left over round the neck's edge: opposite walls %.3f, like walls %.3f" % (
        got["opposite"], got["like"])


def c2(mut):
    """like walls forced: the edge costs (pi/4) n^2 f^2 ln(t/core) for n turns, f^2 = sigma t/2: it grows for ever as
    the core is made smaller.  Two edges of one turn cost half of one edge of two turns, and need no neck"""
    def cost(n, dx):
        x = (np.arange(int(12 / dx)) - 6 / dx + 0.5) * dx
        X, Y = np.meshgrid(x, x)
        p = n * np.arctan2(Y, X)
        e = 0
        for ax in (0, 1):
            q = (np.diff(p, axis=ax) + PI) % TP - PI
            e += 0.5 * (q ** 2).sum()
        return e
    two, one = [(cost(n, 0.05) - cost(n, 0.1)) / math.log(2) for n in (2, 1)]
    want = (4 * PI, PI) if not mut else (2 * PI, PI)
    ok = abs(two / want[0] - 1) < 0.02 and abs(one / want[1] - 1) < 0.02
    return ok, "edge of 2 turns: %.2f a halving's log (4 pi = %.2f); of 1 turn %.2f; 2 x 1 turn is %.2f of it" % (
        two, 4 * PI, one, 2 * one / two)


def c3(mut):
    """ORIENTATION (exact): our wall turned round in space is the opposite wall, and every angle between is a still wall
    too.  Carried along a neck, one and the same wall faces the other way on the far sheet"""
    import sympy as sp
    x, y, q = sp.symbols("x y q", real=True)
    s = x * sp.sin(q) + y * sp.cos(q) * (1 if not mut else sp.Rational(11, 10))
    psi = 4 * sp.atan(sp.exp(s))
    rest = sp.diff(psi, x, 2) + sp.diff(psi, y, 2) - sp.sin(psi)
    left = max(abs(float(rest.subs({x: a, y: b, q: c}).evalf(30))) for a, b, c in
               ((0.3, 0.7, 0.0), (-0.4, 0.2, 1.1), (0.9, -0.5, 2.0), (0.1, 0.6, PI)))
    turned = max(abs(float(wall(-v) - (TP - wall(v)))) for v in np.linspace(-5, 5, 21))
    k = np.linspace(-PI / 2 + 1e-3, PI / 2 - 1e-3, 4001)                    # along the neck, from sheet 1 to sheet 2
    rr = 1 / np.cos(k)
    zz = np.sign(k) * bend(np.maximum(rr, 1 + 1e-15))
    tx, tz = np.gradient(rr), np.gradient(zz)
    m = np.hypot(tx, tz)
    n = np.c_[-tz / m, tx / m]
    smooth = float((n[1:] * n[:-1]).sum(1).min())
    ok = left < 1e-9 and turned < 1e-12 and smooth > 0.99 and n[0, 1] * n[-1, 1] < -0.99
    return ok, "field equation left over at four angles %.0e; turned wall against opposite wall %.0e; the wall's " \
        "facing on the two sheets of one neck: %.3f and %.3f" % (left, turned, n[0, 1], n[-1, 1])


def c4(mut):
    """HANDS (exact): turning a wall round turns which hand it holds, seen in one fixed frame.  And a mass that has one
    value at each angle ends where it began over a full turn, so it holds as many of either hand: none in sum"""
    s0, sx = np.eye(2), [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]
    g0 = np.kron(sx[0], s0)
    g = [np.kron(1j * sx[1], q) for q in sx]
    g5 = 1j * g0 @ g[0] @ g[1] @ g[2]
    S = g[0] @ (1j * g5)
    turned = np.linalg.inv(S) @ g5 @ S
    kept = np.linalg.inv(S) @ g[1] @ S
    ok1 = np.allclose(turned, -g5) and np.allclose(kept, g[1])
    psi = wall(np.linspace(-40, 40, 9))
    net = {}
    for name, mass in (("sin u", np.sin((psi - PI) / 2)), ("one value at each angle", np.cos(psi) - 0.3)):
        net[name] = int(round((np.sign(mass[-1]) - np.sign(mass[0])) / 2))
    ok = ok1 and net["sin u"] == 1 and net["one value at each angle"] == (0 if not mut else 1)
    return ok, "turned round: the held hand changes sign %s; net hands held: %s" % (ok1, net)


def c5(mut):
    """UNLIKE PUSHES (LAW-729: V = Q^2 V0, Q the same all through a stretch with no cell wall).  Both ways of facing are
    still planes with the same positive push, for every Q; and a region's bend is Q's alone"""
    import sympy as sp
    k, f, c, Q, u = sp.symbols("k f c Q u", positive=True)
    res = []
    for s in (1, -1):
        up = s * Q * c * sp.cos(u)
        A1 = -k / 3 * Q * f ** 2 * c * sp.sin(u) * (s if not mut else 1)
        V = Q ** 2 * (f ** 2 * c ** 2 * sp.cos(u) ** 2 / 2 - 2 * k / 3 * f ** 4 * c ** 2 * sp.sin(u) ** 2)
        res += [f ** 2 * (sp.diff(up, u) * up + 4 * A1 * up) - sp.diff(V, u),
                sp.diff(A1, u) * up + k / 3 * f ** 2 * up ** 2, 6 * A1 ** 2 - k * (f ** 2 * up ** 2 / 2 - V)]
        push = sp.integrate(f ** 2 * Q * c * sp.cos(u), (u, -sp.pi / 2, sp.pi / 2))
    zero = [sp.simplify(x) for x in res]
    ok = zero == [0] * 6 and sp.simplify(push - 2 * Q * f ** 2 * c) == 0
    return ok, "left over, both ways of facing: %s; push %s; bend of the rest place (k/3) Q f^2 c, so unlike Q " \
        "can't be one region" % (zero, push)


def c6(mut):
    """THE CODE against exact flat solutions: an opposite pair passes through itself, a like pair bounces, a pair let go
    from rest meets after (pi/4) e^(D/2t)"""
    worst, dx, sp = {}, 0.1, 0.5
    g = 1 / math.sqrt(1 - sp * sp)

    def pair(t, z):
        return 4 * np.arctan(np.sinh(g * sp * t) / (sp * np.cosh(g * z)))

    def like(t, z):
        return TP + 4 * np.arctan(sp * np.sinh(g * z) / np.cosh(g * sp * t))
    for name, fn, par in (("opposite", pair, 1), ("like", like, -1)):
        b = Box(0.5, 24, dx, par, force=1.0 if not mut else 0.97)
        z, e = np.repeat(b.z[None, :], len(b.r), 0), 1e-5
        p, v = fn(-10.0, z), (fn(-10 + e, z) - fn(-10 - e, z)) / 2 / e
        p, v, _ = b.run(p, v, 20.0, lambda t, p, v: (t, ""))
        worst[name] = float(np.abs(p - fn(10.0, z)).max())
    w = 0.1                                                                  # a breather, let go from rest
    D0, meet = 2 * math.acosh(math.sqrt(1 - w * w) / w) / math.sqrt(1 - w * w), PI / 2 / w
    b = Box(0.5, 24, dx, force=1.0 if not mut else 0.97)
    p = np.repeat(4 * np.arctan(math.sqrt(1 - w * w) / w / np.cosh(math.sqrt(1 - w * w) * b.z))[None, :], len(b.r), 0)
    o = np.array([x[:2] for x in b.run(p, 0 * p, 20.0, lambda t, p, v: (t, p[0, 0], ""), 0.05)[2]])
    i = int(np.nonzero(o[:, 1] < 0)[0][0])
    ok = max(worst.values()) < 0.05 and abs(o[i, 0] - meet) < 0.1 and abs(PI / 4 * math.exp(D0 / 2) / meet - 1) < 0.03
    return ok, "worst miss after passing %.3f (of 2 pi), after bouncing %.3f; from rest %.2f t apart they meet at " \
        "%.2f (exact %.2f; pi/4 e^(D/2) = %.2f)" % (
            worst["opposite"], worst["like"], D0, o[i, 0], meet, PI / 4 * math.exp(D0 / 2))


def touch(gap):
    """thin sheets: energy, in sigma a^3, to bring a patch of radius a of both sheets together from gap (in a)"""
    def half(s):
        return math.sqrt(s) * quad(lambda x: 1 / math.sqrt(1 - x ** 4), 0, math.sqrt(s))[0]

    def cost(s):
        def root(x):
            return math.sqrt(1 - s * s * x ** 4)
        return quad(lambda x: s * s / (root(x) * (1 + root(x))), 0, 1)[0]
    s = brentq(lambda s: 2 * half(s) - gap, 1e-9, 1 - 1e-12) if gap < 2 * FINF - 1e-4 else 1 - 1e-12
    return 8 * PI * cost(s)


def growth():
    """thin sheets: the still neck's one loose motion grows as e^(k c T/a); k from f'' + 2(r'/r) f' + 6 f/r^6 = k^2 f"""
    def end(k):
        def rhs(s, y):
            r = y[2]
            drag = 2 * math.sqrt(max(0.0, 1 - r ** -4)) / r
            return [y[1], -drag * y[1] - (6 / r ** 6 - k * k) * y[0], y[3], 2 / r ** 5]
        return solve_ivp(rhs, (0, 14), [1, 0, 1, 0], rtol=1e-9, atol=1e-11).y[0, -1]
    return brentq(end, 0.9, 1.5)


def c7(mut):
    """THIN SHEETS (computed): the numbers the field is held against"""
    ratio, k = 1 / (2 * FINF) if not mut else 1 / FINF, growth()
    tube = quad(lambda x: 1 / math.sqrt(1 - x ** 4), 0, 1)[0]
    hill = 4 * PI / 3 * 2 * FINF
    top = touch(2 * FINF)
    ok = abs(ratio - 0.3814) < 1e-4 and abs(k - 1.1426) < 1e-3 and abs(tube - 1.3110) < 1e-3 \
        and abs(top - hill - 8 * PI / 3) < 0.01 and abs(touch(0.1) / (PI * 0.01) - 1) < 1e-3
    return ok, "still neck a = %.4f D, loose at %.4f c/a; a long tube shuts in %.3f a/c; the hilltop %.2f sigma " \
        "a^3; to touch from D = 0.1, 1, 2.62 a: %.4f, %.2f, %.2f sigma a^3" % (
            ratio, k, tube, hill, touch(0.1), touch(1.0), top)


def c8(mut):
    """(b) THE THRESHOLD: live at D = 12 t; saved at 6 to 40 t, on its way to 0.381 as 1/D^2"""
    kw = {"d": 2} if mut else {}
    shut, wide = [neck_run(x * 12, 12.0, 0.3, 30, every=1.0, **kw)[-1, 1] / (x * 12) for x in (0.33, 0.40)]
    D = np.array([20.0, 30.0, 40.0])
    y = np.array([saved("thr%d" % d) for d in D])
    fit = np.polyfit(1 / D ** 2, y, 1)
    r = saved("rate")["rate_times_a"]
    tube = saved("tube")
    gone = next(x[0] for x in tube if x[1] < 0.05 * 8) / 8
    ok = shut < 0.7 and wide > 1.4 and abs(fit[1] - 0.3814) < 0.002 and abs(r - 1.1426) < 0.03 \
        and abs(gone - 1.311) < 0.06
    return ok, "live: 0.33 D goes to %.2f a, 0.40 D to %.2f a.  Saved: %s at D = 20, 30, 40, limit %.4f; loose rate " \
        "%.3f c/a; a tube (a = 0.2 D) shuts in %.2f a/c" % (shut, wide, np.round(y, 4), fit[1], r, gone)


def c9(mut):
    """ENERGY and the SECOND GRID"""
    b = Box(30, 24, 0.25, leaky=mut)
    p = neck(b, 6.0, 20.0)
    e0 = b.dens(p, 0 * p).sum()
    q, v, _ = b.run(p, 0 * p, 12.0, lambda t, p, v: (t, ""))
    off = float((b.dens(q, v).sum() - e0) / (8 * 6.0 ** 3 * 2 * FINF / 3))
    s = saved("grid")
    left = s["left-over at t=30: t, edge, axis, E<8, E<a, drift"]
    ok = abs(off) < 3e-3 and 1.7 < s["order"] < 2.3 and abs(left["0.2"][4] / left["0.1"][4] - 1) < 0.02
    return ok, "energy kept to %.0e of the hilltop's over a shutting neck; order of the grid %.2f; the left-over's " \
        "energy at t = 30 on two grids %.0f, %.0f" % (off, s["order"], left["0.2"][4], left["0.1"][4])


def c10(mut):
    """(a) TWO PATCHES SENT TOGETHER.  Opposite: joined, and the neck runs off.  Like: never joined, back to still"""
    opp = kicked("ball", 12, 0.6, 14, 1.5, 44, 24, 0.3, every=1)
    lik = kicked("ball", 12, 0.6, 14, 1.5, 44, 40, 0.3, like=not mut, every=1)
    ok = opp[-1][1] > 14 and max(x[1] for x in lik) == 0 and abs(lik[-1][3] - 6) < 0.6 and min(x[3] for x in lik) > 0.6
    b, s, m, cr = [saved(x) for x in ("ball", "shell", "smallpatch", "cradle")]
    ok = ok and b[-1][1] > 30 and s[-1][1] > 40 and m[-1][1] == 0 and abs(m[-1][3] - 15) < 0.5
    ok = ok and max(x[5] for x in cr[:12]) > 8 and abs(cr[-1][1] + 6) < 0.5 and abs(cr[-1][4] - 6) < 0.5
    speed = (b[-1][1] - b[-6][1]) / (b[-1][0] - b[-6][0])
    return ok, "live: opposite, neck %.1f and growing; like, nearest %.1f from the middle, then back at %.1f.  " \
        "Saved: neck's edge at %.2f c; small far patch: apart again; one like patch sent up hands its motion on " \
        "(upper wall from 5.9 to %.1f)" % (
            opp[-1][1], min(x[3] for x in lik), lik[-1][3], speed, max(x[5] for x in cr[:12]))


def c11(mut):
    """(c) ALL AT ONCE ON A SPHERE: the closed piece that is left over runs in, turns through itself, sheds waves, and
    ends as a small ringing ball that is the same from either start"""
    o = at_once(12, 12, 44, 44, 40, 0.4, "inner", 1.0, force=1.0 if not mut else 0.0)
    e = [x[4] / o[0][4] for x in o]
    axis = next(x[0] for x in o if x[1] < 0.1 * 12) / 12
    one, two, fine = [saved(x) for x in ("left12", "left24", "left12fine")]
    lump = [4 * PI * x[-1][3] / 8 for x in (one, two, fine)]
    big = [x[4] / two[0][4] for x in two]
    ok = axis < 1.0 and e[12] > 0.8 and 0.3 < e[36] < 0.7 and max(lump) / min(lump) < 1.12 \
        and one[0][4] / two[0][4] < 0.2 and big[-1] < 0.02
    return ok, "live, a = 12: in at %.2f a/c, energy within a %.2f after 1 a/c, %.2f after 3.  Saved, a = 24: " \
        "%.2f, %.2f, %.2f after 1.7, 5, 10 a/c.  The ball left: %.0f, %.0f, %.0f sigma t^3" % (
            axis, e[12], e[36], big[2], big[6], big[12], *lump)


def scale(mut=False):
    out = []
    for ell, rh in ((0.667e-9, 8.5e-18), (10.607e-6, 2.1e-16)):
        sig = 3 * C ** 4 / (4 * PI * G * ell ** 2)
        E = 3 * PI * C ** 4 * rh ** 2 / (8 * G * ell)
        for M in (2.0, 52.0):
            t = HB * C / (M * 1e12 * EV) * (TP if mut else 1)
            q = rh / t
            out.append({"ell": ell, "rh": rh, "M": M, "t": t, "t/rh": t / rh, "sigma": sig, "E": E,
                        "unit": sig * rh ** 3 / E,
                        "shift": 1.05 / q ** 2, "snap": math.log(4 * q / 3),
                        "grav": math.log(2 * ell / t), "clock": 2 * math.log(4 * q / PI),
                        "lump/E": 850 * sig * t ** 3 / E, "edge/E": 4 * t / ell})
    return out


def c12(mut):
    """SCALE (computed from the brief's sizes)"""
    s = scale(mut)
    ok = 6.4e61 < s[0]["sigma"] < 6.6e61 and 1.5e19 < s[0]["E"] < 1.58e19 and 5.9e17 < s[2]["E"] < 6.3e17 \
        and abs(s[0]["t"] - 9.87e-20) < 1e-22 and abs(s[0]["unit"] / (2 / PI ** 2 * s[0]["rh"] / s[0]["ell"]) - 1) < 1e-6
    lines = []
    for x in s:
        lines.append("ell %.3g, %2.0f TeV: t %.2e m, t/r_h %.1e, threshold off by %.0e; a patch snaps shut within "
                     "%.1f t = %.0e r_h; a flat pair at rest meets in a clock from %.1f t; weight wins beyond %.0f t; "
                     "to touch from r_h %.1e E, from 2.62 r_h %.1e E; left-over %.1e E; ball %.0e E; edge %.0e E ln" % (
                         x["ell"], x["M"], x["t"], x["t/rh"], x["shift"], x["snap"], x["snap"] * x["t/rh"], x["clock"],
                         x["grav"], touch(1.0) * x["unit"], touch(2 * FINF) * x["unit"], 8 * PI / 3 * x["unit"],
                         x["lump/E"], x["edge/E"]))
    tube = 4 * PI * s[0]["unit"] * s[0]["ell"] / s[0]["rh"]
    lines.append("a tube of r_h over a gap ell costs %.3f E at either ell (8/pi)" % tube)
    return ok, "\n      ".join([""] + lines)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]


def selftest():
    good = 0
    for c in CHECKS:
        t0 = time.time()
        ok, text = c(False)
        try:
            bad = not c(True)[0]
        except Exception as exc:                                             # noqa: BLE001
            bad = "stopped: " + type(exc).__name__
        good += bool(ok) and bool(bad)
        print("[%s; mutant %s] %s %s (%.1f s)" % ("ok" if ok else "FAIL", "caught" if bad else "MISSED",
                                                  c.__name__.upper(), text, time.time() - t0), flush=True)
    print("selftest: %d/%d, each with its mutant" % (good, len(CHECKS)))
    return good == len(CHECKS)


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1)
