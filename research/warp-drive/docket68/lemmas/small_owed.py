#!/usr/bin/env python3
"""small_owed.py -- item 734, helper SMALL: small items on the record's open lists that a sum can settle.

The page is SMALL-734.md.  Lengths in A1 to A7 are in t, the thickness of our plane; w is the momentum along the plane.

COMPUTED HERE
  A1 The number PARTICLES-702 section 9 owes, "from a tube instead of a sphere".  To second order in the bend, one
     field's loop on a plane bent to a radius a needs four plain sums on the FLAT plane: A0, A2 (its answer at a point,
     weighed by 1 and by depth^2), B (the square of its answer between two depths) and C (the two halves of a spin-1/2
     field mixed by the bend).  Sphere:  F2 = 3 w^2 A2 - 2 w^4 B - (A0/4, or w^2 C for spin 1/2).  Tube: the same with
     the part of w round the tube only, whose square averages w^2/4 and fourth power w^4/8.  First test: the sphere's
     table in the record (data/particle_part.json, made another way) comes out of it.
  A2 The same formula against the operator itself on tubes of nine real radii, at one momentum round and one along.
  A3 (exact) The large-momentum terms as polynomials in the field's bulk mass nu, by machine; the sphere's first is the
     record's tail_one.
  A4 Control: a weakly held field has a local energy, so its tube number must be nought: exactly nought at first order.
  A5 The tube number T = cA + cB for nu = 1/2 to 1.2 and for the heavy field's ripple.  At nu = 1, T = -1/(96 pi^2)
     (the integrand is three powers and nothing more, to 1 part in 10^8; found, not proved for every power).
  A6 What a hole feels is -cB = (s2 - 16 T)/12 and not s2/12.  The particles' part d over the thickness's, 45 fields.
  A7 The charges a body and the example need, on 684's functions as particle_part.py calls them.
  B1 (exact) 638's shape with our plane set at another depth is the same shape in other units.
  B2 (exact, first order, thin plane, like sides, empty bulk) A ripple in our plane's depth: the plane's two sides fit
     only if there is none.  With no bend of the bulk (l endless) the ripple would be free.
  B3 (estimate) What the walls' angles would have to do to be heard.
  C1 Position n's face over the example's whole write, by face2_release.py's own hold().
  D1 The write's flutter for the example, by write_massless.py's own functions.
  E1 (estimate) How far in the bounce can lie, if Newton's constant is its clock and one patch bounces by itself.
  F1 (estimate, a floor) The spares a README needs on the way in.
READ (in the record) s0, s2 and the table of 702; 684's charges; the light's miss (MOUTH-720 section 7); LISA's reach
and the ceiling (CHASE-646 section 4); the angle's weight, twice our gravity's (GAPS-8D-727 D13); clock_field.py K10.
FROM MEMORY the capacity of a line that loses quanta, 1 - p settled and 1 - 2p unsettled; the count of light kinds.
ASSUMED one loop; 45 spin-1/2 fields all held alike; the record's rule that a hole feels cB alone.

python3 small_owed.py [--selftest | --mutants]        about 40 s
"""
import importlib.util
import json
import math
import os
import sys
from fractions import Fraction as Fr
from functools import lru_cache

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss

sys.dont_write_bytecode = True
D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEM = os.path.join(D68, "lemmas")
sys.path.insert(0, LEM)
PI, MUT, KEEP = math.pi, {}, {}


def load(name):
    if name not in KEEP:
        spec = importlib.util.spec_from_file_location("so_" + name, os.path.join(LEM, name + ".py"))
        KEEP[name] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(KEEP[name])
    return KEEP[name]


# ---------------------------------------------------------------- A: the four sums on the flat plane
def flat_sums(w, mu, cs, far=22.0, h=0.01):
    """H = -d2/dy2 + w^2 + mu^2 - c sech^2(y) for each c in cs, all w at once (Runge and Kutta, step h)"""
    w, n = np.asarray(w, float), len(cs)
    c, k = np.array(cs, float)[:, None], np.sqrt(np.asarray(w, float) ** 2 + mu * mu)
    m = int(round(4 * far / h))
    s = h / 2
    y = -far + s * np.arange(m + 1)
    slope = np.empty((m + 1, n, len(w)))
    slope[0] = x = np.broadcast_to(k, (n, len(w))).copy()

    def pot(z):
        return k * k - c / np.cosh(z) ** 2
    for i in range(m):
        u0, u1, u2 = pot(y[i]), pot(y[i] + s / 2), pot(y[i] + s)
        a = u0 - x * x
        b = u1 - (x + s / 2 * a) ** 2
        e = u1 - (x + s / 2 * b) ** 2
        x = x + s / 6 * (a + 2 * b + 2 * e + u2 - (x + s * e) ** 2)
        slope[i + 1] = x
    g, g0 = 1 / (slope + slope[::-1]), 1 / (2 * k)                    # the field's answer at a point; with no plane
    simp = np.ones(m + 1)
    simp[1:-1:2], simp[2:-1:2] = 4, 2
    dg = g - g0
    a0, a2 = np.tensordot(simp * s / 3, dg, 1), np.tensordot(simp * s / 3 * y * y, dg, 1)

    def march(rhs):
        z = np.zeros_like(rhs(0, 0.0))
        out = [z]
        for i in range(0, m, 2):
            p = rhs(i, z)
            q = rhs(i + 1, z + h / 2 * p)
            r = rhs(i + 1, z + h / 2 * q)
            z = z + h / 6 * (p + 2 * q + 2 * r + rhs(i + 2, z + h * r))
            out.append(z)
        return np.array(out)
    j0 = (y[:, None] * g0 - g0 * g0) * g0
    dj = march(lambda i, z: y[i] * dg[i] - (j0[i] + z) / g[i] + j0[i] / g0)
    simp = simp[:m // 2 + 1].copy()
    simp[-1] = 1
    simp *= h / 3
    ye = y[::2]
    b = 2 * np.tensordot(simp, ye[:, None, None] * g[::2] * (j0[::2][:, None, :] + dj)
                         - (ye[:, None] * g0 * j0[::2])[:, None, :], 1)
    mix = np.zeros(len(w))
    if n == 2:
        gg, rate = np.sqrt(g[:, 0] * g[:, 1]), 0.5 * (1 / g[:, 0] + 1 / g[:, 1])
        dm = march(lambda i, z: gg[i] - rate[i] * (g0 * g0 + z))
        mix = 2 * np.tensordot(simp, gg[::2] * (g0 * g0 + dm) - g0 ** 3, 1)
    return a0, a2, b, mix


def wells(kind, x):
    return (x, (x * (x + 1), x * (x - 1))) if kind == "half" else (1.0, (x,))


def second(kind, sums, k2, k4):
    """F2 with the part of the momentum that goes round: its square k2 and fourth power k4"""
    a0, a2, b, mix = sums
    v = 3 * k2 * a2.sum(0) - 2 * k4 * b.sum(0)
    if kind == "half":
        return (v - (0 if MUT.get("unmixed") else 1) * k2 * mix) / 2
    return v - a0.sum(0) / 4


def rounds(shape, w):
    if shape == "ball" or MUT.get("ballcount"):
        return w ** 2, w ** 4
    return w ** 2 / 4, w ** 4 / 8


# ---------------------------------------------------------------- A3: the large-momentum terms, exact
TOP = 11                                                             # powers of 1/k kept


def p_add(a, b, s=1):
    r = dict(a)
    for m, c in b.items():
        r[m] = r.get(m, 0) + s * c
        if not r[m]:
            del r[m]
    return r


def p_mul(a, b, n):
    r = {}
    for (i, j, p, q), c in a.items():
        for (i2, j2, p2, q2), d in b.items():
            if q + q2 <= n:
                m = (i + i2, j + j2, p + p2, q + q2)
                r[m] = r.get(m, 0) + c * d
    return {m: c for m, c in r.items() if c}


def p_diff(a):
    """d/dy of a polynomial in nu, y, T = tanh y and 1/k"""
    r = {}
    for (i, j, p, q), c in a.items():
        for m, d in (((i, j - 1, p, q), c * j), ((i, j, p - 1, q), c * p), ((i, j, p + 1, q), -c * p)):
            if d:
                r[m] = r.get(m, 0) + d
    return {m: c for m, c in r.items() if c}


def p_scale(a, s, up=0):
    return {(i, j, p, q + up): c * s for (i, j, p, q), c in a.items()}


ONE, HALF = {(0, 0, 0, 0): Fr(1)}, Fr(1, 2)


def p_root(e, n, power=HALF):
    r, p, b = dict(ONE), dict(ONE), Fr(1)
    for j in range(1, 8):
        p, b = p_mul(p, e, n), b * (power - (j - 1)) / j
        if not p:
            break
        r = p_add(r, p, b)
    return r


def p_answer(c, n=TOP):
    """2k times the answer at a point, from 4 (k^2 + v) g^2 = 1 + 2 g g'' - g'^2, v = -c sech^2"""
    v, q = p_mul(c, {(0, 0, 0, 0): Fr(-1), (0, 0, 2, 0): Fr(1)}, n), dict(ONE)
    for _ in range(6):
        d = p_diff(q)
        e = p_scale(p_add(p_scale(p_mul(q, p_diff(d), n), 2), p_mul(d, d, n), -1), Fr(1, 4), 2)
        e = p_add(e, p_scale(p_mul(v, p_mul(q, q, n), n), 1, 2), -1)
        q = p_root({m: x for m, x in e.items() if m[3] <= n}, n)
    return q


def p_run(src, g, n):
    j = {}
    for _ in range(n + 2):
        j = p_mul(p_add(src, p_diff(j), -1), g, n)
    return j


@lru_cache(None)
def part(a, b):
    """the integral of y^a sech^2 T^b, as (r0, r1) for r0 + r1 pi^2"""
    if (a + b) % 2:
        return Fr(0), Fr(0)
    if a == 0:
        return Fr(2, b + 1), Fr(0)
    if a == 1:
        return sum(part(0, 2 * j)[0] for j in range((b + 1) // 2)) / (b + 1), Fr(0)
    if b == 0:
        return Fr(0), Fr(1, 6)
    p, q = part(2, b - 2), part(1, b - 1)
    return ((b - 1) * p[0] + 2 * q[0]) / (b + 1), ((b - 1) * p[1] + 2 * q[1]) / (b + 1)


def large(kind, shape):
    """{power of 1/k: {power of nu: (r0, r1)}} of F2"""
    if (kind, shape) in KEEP:
        return KEEP[(kind, shape)]
    n, y = TOP, {(0, 1, 0, 0): Fr(1)}
    if kind == "half":
        cs, mu2 = ({(1, 0, 0, 0): Fr(1), (2, 0, 0, 0): Fr(1)}, {(1, 0, 0, 0): Fr(-1), (2, 0, 0, 0): Fr(1)}), 2
    else:
        cs, mu2 = ({(1, 0, 0, 0): Fr(1)},), 0
    w2 = {(0, 0, 0, 0): Fr(1), (mu2, 0, 0, 2): Fr(-1)}               # w^2/k^2
    k2, k4 = (Fr(1), Fr(1)) if shape == "ball" else (Fr(1, 4), Fr(1, 8))
    qs, g0, tot = [p_answer(c) for c in cs], p_scale(ONE, HALF, 1), {}
    for q in qs:
        g = p_scale(q, HALF, 1)
        dg = p_add(g, g0, -1)
        tot = p_add(tot, p_mul(w2, p_mul(p_mul(y, y, n), dg, n + 2), n + 2), 3 * k2)
        run, run0 = p_run(p_mul(y, g, n + 2), g, n + 2), p_run(p_mul(y, g0, n + 2), g0, n + 2)
        two = p_add(p_mul(p_mul(y, g, n + 2), run, n + 4), p_mul(p_mul(y, g0, n + 2), run0, n + 4), -1)
        tot = p_add(tot, p_scale(p_mul(p_mul(w2, w2, n), two, n + 4), 1, -2), -4 * k4)
        if kind != "half":
            tot = p_add(tot, p_scale(dg, 1, 2), Fr(-1, 4))
    if kind == "half":
        both = p_mul(qs[0], qs[1], n)
        h = p_scale(p_root(p_add(both, ONE, -1), n), HALF, 1)
        mean = p_add(p_scale(p_add(*qs), HALF), ONE, -1)
        g = p_scale(p_mul(both, p_root(mean, n, Fr(-1)), n), HALF, 1)
        two = p_add(p_mul(h, p_run(h, g, n + 2), n + 4), {(0, 0, 0, 3): Fr(1, 8)}, -1)
        tot = p_scale(p_add(tot, p_mul(w2, two, n + 4), -2 * k2), HALF)
    out, rows = {}, {}
    for (i, j, p, q), c in tot.items():
        rows.setdefault((i, q - 2, j), {})[p] = c
    for (i, q, j), pol in rows.items():
        rem = [pol.get(p, Fr(0)) for p in range(max(pol) + 1)]
        for p in range(len(rem) - 1, 1, -1):                         # divide by sech^2 = 1 - T^2
            c, rem[p] = -rem[p], Fr(0)
            rem[p - 2] -= c
            v = part(j, p - 2)
            o = out.setdefault(q, {}).setdefault(i, [Fr(0), Fr(0)])
            o[0], o[1] = o[0] + c * v[0], o[1] + c * v[1]
        assert not any(rem)
    KEEP[(kind, shape)] = {q: {i: tuple(v) for i, v in d.items() if any(v)} for q, d in out.items() if q <= TOP - 2}
    return KEEP[(kind, shape)]


def at(kind, shape, x):
    return {q: sum((float(r) + float(p) * PI ** 2) * x ** i for i, (r, p) in d.items())
            for q, d in large(kind, shape).items()}


def cont(q, mu):
    """the continued integral of w^3/k^q"""
    return 0.5 * math.gamma(q / 2 - 2) / math.gamma(q / 2) * mu ** (4 - q)


def moments(kind, x, n=36, top=7.0):
    """the continued integral of w^3 F2 for the sphere and for the tube"""
    if (kind, x, "m") in KEEP and not MUT:
        return KEEP[(kind, x, "m")]
    mu, cs = wells(kind, x)
    a, wt = leggauss(n)
    lo, hi = math.log(3e-3), math.log(top)
    w, wt = np.exp((hi - lo) / 2 * a + (hi + lo) / 2), wt * (hi - lo) / 2
    sums, k, out = flat_sums(w, mu, cs), np.sqrt(w * w + mu * mu), {}
    for shape in ("ball", "tube"):
        e, end = at(kind, shape, x), math.hypot(top, mu)
        rest = second(kind, sums, *rounds(shape, w)) - sum(e.get(q, 0) * k ** -q for q in (1, 3, 5, 7))
        out[shape] = float((wt * w ** 4 * rest).sum()) + sum(e.get(q, 0) * cont(q, mu) for q in (1, 3, 5, 7)) + e.get(
            9, 0) * (end ** -5 / 5 - mu * mu * end ** -7 / 7)
    if not MUT:
        KEEP[(kind, x, "m")] = out
    return out


def tube_number(kind, x):
    return (-2.0 if kind == "half" else 0.5) / (8 * PI ** 2) * moments(kind, x)["tube"]


def direct(kap, q, x, kind, h=0.01, far=22.0):
    """F1 and F2 from the operator on tubes of nine radii; kap = momentum round, q = along"""
    mu2 = wells(kind, x)[0] ** 2
    a = 28.0 * np.array([1, 1.2, 1.5, 1.9, 2.4, 3, 3.8, 4.8, 6])

    def rate(y, z, wall):
        r, s = a + y, wall / math.cosh(y) ** 2
        u = (kap * a / r) ** 2 + q * q + mu2
        if kind == "half":
            return np.array([u - x * (x + 1) * s - z[0] ** 2 - z[2] ** 2, u - x * (x - 1) * s - z[1] ** 2 - z[2] ** 2,
                             kap * a / r ** 2 - z[2] * (z[0] + z[1])])
        return np.array([u - 0.25 / r ** 2 - x * s - z[0] ** 2])

    def trace(z):
        return z[:2].sum(0) if kind == "half" else z[0]
    start = np.zeros((3 if kind == "half" else 1, len(a)))
    start[:2] = np.sqrt((kap * a / (a - far)) ** 2 + q * q + mu2)
    ends = []
    for wall in (1.0, 0.0):
        z, tot = start.copy(), np.zeros(len(a))
        for i in range(int(2 * far / h)):
            y = -far + i * h
            k1 = rate(y, z, wall)
            k2 = rate(y + h / 2, z + h / 2 * k1, wall)
            k3 = rate(y + h / 2, z + h / 2 * k2, wall)
            new = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + rate(y + h, z + h * k3, wall))
            tot = tot + h / 2 * (trace(z) + trace(new)) + h * h / 12 * (trace(k1) - trace(rate(y + h, new, wall)))
            z = new
        ends.append(tot)
    fit = np.linalg.lstsq(np.array([[1 / v ** j for j in range(7)] for v in a]), ends[0] - ends[1], rcond=None)[0]
    w = math.hypot(kap, q)
    say = second(kind, flat_sums([w], *wells(kind, x)), kap ** 2, kap ** 4)[0] * (2 if kind == "half" else 1)
    return fit[1], fit[2], say


def particles():
    pp = load("particle_part")
    out = {}
    for kind, x, n in (("half", 0.5, 45), ("half", 0.75, 45), ("half", 1.0, 45), ("half", 1.2, 45), ("spin0", 2.0, 1)):
        mu, c1, c2 = (x, x * x - x, -x) if kind == "half" else (1.0, x, 0.0)
        one, three = pp.moments_f0(mu, c1, c2)
        g, d3, d1 = (-1.0, 2 / 3, -2 / 3) if kind == "half" else (0.5, 1 / 3, -1 / 12)
        m = moments(kind, x)
        s0, s2 = 3 / (8 * PI ** 2) * g * d3 * three, 3 / (8 * PI ** 2) * g * (d3 * m["ball"] + d1 * one)
        t = tube_number(kind, x)
        felt = s2 + (16 if MUT.get("sign") else -16) * t
        out[(kind, x)] = {"s0": s0, "s2": s2, "T": t, "old": n * (s2 / PI ** 2 - s0 / 2),
                          "new": n * (felt / PI ** 2 - s0 / 2)}
    thick = pp.al.OWN["strength one"]
    ds = [0.0] + [out[("half", x)]["new"] for x in (0.5, 0.75, 1.0, 1.2)]
    out["charges"] = {n: [pp.charges(n, thick * (1 + d)) for d in ds] for n in (2.5e28, pp.al.hc.BODY, 2.74e15)}
    return out


# ---------------------------------------------------------------- B: how loud the early waves are
def same_shape():
    """B1: the metric's size at a place, with the plane at a depth where the size is c, against c = 1 in units c"""
    z, l, a, c, w1, w2, w3 = sp.symbols("z l a c w1 w2 w3", positive=True)
    size = lambda b, *p: 1 / (b + p[0] / l + (p[1] + p[2] + p[3]) / a) ** 2
    return sp.simplify(c ** 2 * size(c, c * z, c * w1, c * w2, c * w3) - size(1, z, w1, w2, w3))


def ripple():
    """B2: h+ - h- at the plane is (2/l) times the step in depth, times the flat metric, plus a change of coordinates;
    the bulk's own waves have no trace and no divergence.  Odd ripple: the two conditions on (xi, zeta).  Even ripple:
    what is left at p^2 = 0 is p_a p_b, a change of coordinates; its curvature"""
    p2, l = sp.symbols("p2 l", positive=True)
    bend = 0 if MUT.get("flatbulk") else 2 / l
    odd = sp.Matrix([[4 * bend, -p2], [bend, -p2]])                  # trace; divergence
    p = sp.symbols("p0:4")
    h = [[p[i] * p[j] for j in range(4)] for i in range(4)]
    curv = {sp.expand(p[b] * p[c] * h[a][d] + p[a] * p[d] * h[b][c] - p[a] * p[c] * h[b][d] - p[b] * p[d] * h[a][c])
            for a in range(4) for b in range(4) for c in range(4) for d in range(4)}
    free = [v for m in (odd, odd.subs(p2, 0)) for v in m.nullspace() if v[0] != 0]
    return sp.factor(odd.det()), len(free), curv == {0}


def loud():
    """B3: a lean of the angle that differs by th over one horizon carries th^2/3 of all energy there (the field is
    sqrt(2) M th); its waves carry about the square of that; today times 3.5e-5"""
    now = 5.4e-5 * 106.75 / 2 * (3.91 / 106.75) ** (4 / 3)
    lean = lambda part_: math.sqrt(3 * math.sqrt(part_ / now))
    lp2 = 2.6122802e-70
    ratio = [ell / (6 * (lp2 * ell) ** (1 / 3)) for ell in (6.67e-10, 1.0607e-5)]
    return now, math.degrees(lean(2e-13)), math.degrees(lean(7e-7)), ratio, now * (2.1e-9) ** 2


# ---------------------------------------------------------------- C, D, E, F
def far_face():
    f = load("face2_release")
    spans = (2.0,) if MUT.get("twoclocks") else (2.1e15, 2.7e15)      # WRITE-702 section 6: the example by light alone
    out = []
    for t in spans:
        h = f.hold(t, 4.0)
        hits = h["cnt_s"]
        out.append((t, h["ratio_s"], [next(v for k, v in hits.items() if n in k) for n in ("3 K", "air", "nucleus")]))
    return out


def flutter():
    m = load("write_massless")
    n = 2.742570311524972e15
    w = m.write(n, m.LOW)
    if MUT.get("onelife"):
        w["energy"] = w["energy"] / 4.5
    return n, m.moves(w, n)


def deepest():
    c = load("clock_field")
    need = c.numbers()["small"]["patch"]["newton"]                   # the spread of w at x_b = 1, one patch
    seen = c.G_KNOWN                                                 # our G goes as the push times G5^2, as w does
    return need, seen, (seen / need) ** 0.8                          # the spread goes as x_b^(1/2) x_b^(3/4)


def spares():
    return [(p, p / (1 - p), p / (1 - 2 * p)) for p in (0.004, 0.02)]


# ---------------------------------------------------------------- the checks
def c_a1():
    pp = load("particle_part")
    with open(os.path.join(LEM, "data", "particle_part.json"), encoding="utf-8") as f:
        tab = json.load(f)
    worst, whole = 0.0, 0.0
    for name, kind, x in (("half0.5", "half", 0.5), ("half1", "half", 1.0), ("half2", "half", 2.0),
                          ("ripple", "spin0", 2.0)):
        t = tab[name]
        pick = [i for i in range(0, 40, 6)]
        w = np.array([t["p"][i] for i in pick])
        mine = second(kind, flat_sums(w, *wells(kind, x)), w ** 2, w ** 4)
        worst = max(worst, max(abs(m / t["f2"][i] - 1) for m, i in zip(mine, pick)))
        if name != "half2":
            whole = max(whole, abs(moments(kind, x)["ball"] - pp.moment_f2(t)))
    return worst < 2e-5 and whole < 1e-5, ("the flat plane's sums give the record's sphere table to %.0e (28 entries, 4 "
                                           "fields) and its integrals to %.0e" % (worst, whole))


def c_a2():
    rows = [direct(*v) for v in ((0.8, 0.6, 1.0, "half"), (1.0, 0.4, 0.75, "half"), (0.8, 0.6, 2.0, "spin0"))]
    return all(abs(f1) < 1e-7 and abs(f2 / say - 1) < 1e-4 for f1, f2, say in rows), "on real tubes F2 = " + "; ".join(
        "%.5f against %.5f" % (f2, say) for _, f2, say in rows)


def c_a3():
    tail = load("particle_part").tail_one
    gaps = [at("half", "ball", nu).get(3, 0) - tail(nu, nu * nu - nu, -nu) for nu in (0.5, 1.0, 2.0)]
    gaps.append(at("spin0", "ball", 2.0)[3] - tail(1.0, 2.0, 0.0))
    one = large("half", "tube")
    add = {q: (sum(v[0] for v in d.values()), sum(v[1] for v in d.values())) for q, d in one.items()}
    ok = add[1] == (0, Fr(1, 64)) and add[3] == (Fr(-1, 64), Fr(1, 192)) and add[5] == (Fr(1, 64), 0)
    ok = ok and all(add.get(q, (0, 0)) == (0, 0) for q in (7, 9))
    return ok and max(abs(g) for g in gaps) < 1e-10, ("the sphere's first term is the record's; at nu = 1 the tube's "
        "terms are pi^2/64, (pi^2 - 3)/192, 1/64 and then nought at 1/k^7 and 1/k^9 (exact)")


def c_a4():
    first = sum((float(r) + float(p) * PI ** 2) * cont(q, 1.0) for q, d in large("spin0", "tube").items()
                for i, (r, p) in d.items() if i == 1)
    if MUT.get("noquarter"):
        first += 0.125 * cont(3, 1.0)
    weak = moments("spin0", 0.01)["tube"] / 0.01
    return abs(first) < 1e-14 and abs(weak) < 1e-4, ("a weakly held field's tube number is %.0e at first order, and "
                                                     "%.0e of the well at a well of 0.01" % (abs(first), abs(weak)))


def c_a5():
    t = {x: tube_number("half", x) for x in (0.5, 0.75, 1.0, 1.2)}
    w = np.array([0.05, 0.4, 1.0, 2.5, 6.0])
    k = np.sqrt(w * w + 1)
    closed = PI ** 2 / 64 / k + (PI ** 2 - 3) / 192 / k ** 3 + 1 / (64 * k ** 5)
    off = np.max(np.abs(second("half", flat_sums(w, *wells("half", 1.0)), *rounds("tube", w)) / closed - 1))
    return abs(-96 * PI ** 2 * t[1.0] - 1) < 1e-6 and off < 1e-7, (
        "T = " + ", ".join("%.6f (nu = %g)" % (v, x) for x, v in t.items()) + "; the ripple %.6f; at nu = 1, -96 pi^2 "
        "T = %.7f, and the integrand is the three powers to %.0e" % (
            tube_number("spin0", 2.0), -96 * PI ** 2 * t[1.0], off))


def c_a6():
    o = KEEP.get("particles") or particles()
    if not MUT:
        KEEP["particles"] = o
    rows = [(x, o[("half", x)]) for x in (0.5, 0.75, 1.0, 1.2)]
    d = [r["new"] for _, r in rows]
    ok = abs(o[("half", 1.0)]["old"] - 0.1028) < 2e-4 and 0.17 < d[2] < 0.19 and d == sorted(d) and d[0] > 0
    return ok and d[3] < 0.40, "the particles' part over the thickness's, before and now: " + "; ".join(
        "nu = %g: %+.3f, %+.3f" % (x, r["old"], r["new"]) for x, r in rows) + "; the ripple %+.4f" % o[("spin0", 2.0)][
            "new"]


def c_a7():
    o = KEEP.get("particles") or particles()
    c = o["charges"]
    body, ex = c[2.5e28], c[2.74e15]
    return 15000 < body[0] < body[1] < body[4] < 16600 and ex[4] < 0.8, (
        "charges with the thickness alone, then nu = 1/2, 3/4, 1, 1.2: " + "; ".join(
            "%.3g bits: %s" % (n, ", ".join("%.4g" % x for x in v)) for n, v in c.items()))


def c_b1():
    v = same_shape()
    return v == 0, "our plane at another depth, in 638's shape, is the same shape in other units: difference %s" % v


def c_b2():
    det, free, gauge = ripple()
    return free == 0 and det != 0 and gauge, ("odd ripple: determinant %s, %d free; even ripple: what is left bends "
                                              "nothing: %s" % (det, free, gauge))


def c_b3():
    now, least, most, ratio, bend = loud()
    return 0.5 < least < 1.5 and 30 < most < 45 and min(ratio) > 1e16 and bend < 2e-13 / 1e6, (
        "waves of length l are %.0e to %.0e times the walls' reach; LISA would hear a lean uneven by %.1f degrees; the "
        "ceiling allows %.0f; matter's own unevenness gives %.0e at the most" % (*ratio, least, most, bend))


def c_c1():
    o = far_face()
    return max(r for _, r, _ in o) < 1e-12 and max(h[0] for _, _, h in o) < 1e-30 and 0.5 < o[0][2][2] < 1.5, "; ".join(
        "%.2g clocks: empty space ends the face at %.1e of it; hits in all: %.0e in a 3 K sky, %.0e in air, %.2g inside "
        "a nucleus" % (t, r, *h) for t, r, h in o)


def c_d1():
    n, m = flutter()
    return 2.6e8 < m["bits"] < 2.8e8 and 5.4e8 < m["grown"] < 5.7e8 and 1.4e-16 < m["match"] < 1.6e-16, (
        "the example's face flutters by %.2g bits (%.1e of N), %.2g by the end; the light has to match its glow to %.1e"
        % (m["bits"], m["bits"] / n, m["grown"], m["match"]))


def c_e1():
    need, seen, x = deepest()
    return 2.4e-6 < need < 2.7e-6 and 4 < x < 8, ("one patch needs a spread of %.1e at the record's place; at most %.1e "
                                                  "is seen; so the bend there is at most %.1f of the bulk's Planck unit"
                                                  % (need, seen, x))


def c_f1():
    s = spares()
    return all(a < b < 2.2 * a for _, a, b in s), "; ".join(
        "%.1f in 100 lost: %.2f in 100 more to send, settled; %.2f in 100 more room, unsettled" % (100 * p, 100 * a,
                                                                                            100 * b) for p, a, b in s)


CHECKS = [("A1", "computed", c_a1), ("A2", "computed", c_a2), ("A3", "exact", c_a3), ("A4", "exact; computed", c_a4),
          ("A5", "computed", c_a5), ("A6", "computed", c_a6), ("A7", "computed on 684's functions", c_a7),
          ("B1", "exact", c_b1), ("B2", "exact, first order", c_b2), ("B3", "estimate", c_b3),
          ("C1", "computed on 491's functions", c_c1), ("D1", "computed on 702's functions", c_d1),
          ("E1", "estimate", c_e1), ("F1", "estimate, a floor", c_f1)]
MUTANTS = {"unmixed": ("the bend's mixing of a spin-1/2 field's halves left out", c_a1),
           "ballcount": ("the tube counted as a sphere", c_a5),
           "noquarter": ("the tube's own small term left out", c_a4),
           "sign": ("the tube number put in with the other sign", c_a6),
           "flatbulk": ("a bulk with no bend: the ripple is free", c_b2),
           "twoclocks": ("position n's face asked to last two clocks", c_c1),
           "onelife": ("the write as short as the record's old one", c_d1)}


def selftest(quiet=False):
    good = 0
    for tag, label, fn in CHECKS:
        ok, text = fn()
        good += bool(ok)
        if not quiet:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, label, text), flush=True)
    if not quiet:
        print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for name, (say, fn) in MUTANTS.items():
        MUT[name] = True
        try:
            ok = bool(fn()[0])
        finally:
            MUT.clear()
        caught += not ok
        print("  [%s] %s: %s" % ("caught" if not ok else "MISSED", name, say), flush=True)
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
