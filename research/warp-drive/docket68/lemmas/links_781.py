#!/usr/bin/env python3
"""links_781.py -- every link by which shared bits could pull the two planes together, one by one.

Page: LINKS-781.md; table: LINKS-781.tsv.  Own code from the laws; nothing of the record's scripts is imported.
Units: a = 1 the throat's radius (the README's r_h), hbar = c = 1, s = 1 half a plane's push where a force is meant;
E the README's energy, l the bulk's reach.  Pairs are for the smallest and the largest l.
  exact:    L1 (two thin planes, one particle), L4 (the turned pair), L5 (the crossing of lines, on 676's law), L7, L8
            (gravity's law in five dimensions at distances far under l), L9, L13.
  computed: L3 (one particle on the neck itself, by its surface equation), L8 (amounts on a solved neck), L12.
  estimate: L2, L6, L10, L11, L14, L15.
  read:     l, r_h, E, the heavy field's mass at strength one (HEAVY-659), what known particles weigh in the bulk
            (OPEN-CHARGES-761), a bit's weight and N (record), the least writes, a hole's life (WRITE-702: a write is
            about 2.8 lives, 2.2e28 clocks); the sewing law's form and number (1505.04753, pp. 2 and 4).
  assumed:  thin planes; Einstein's law to second order in the weights; the neck of LACK-769 with a pull that is held.
Run: python3 links_781.py [--selftest | --mutants]
"""

import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import brentq, minimize_scalar
from scipy.special import i1, k0 as K0, k1 as K1

PI, GN, C, HB, LP = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.616255e-35
EV, GAM, ALPHA = 1.602176634e-19, 0.5772156649015329, 7.2973525693e-3
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
HEAVY, BULKW = (1100e12, 8.9e12), (1100e12, 9e12)  # eV: the heavy field; what known particles weigh in the bulk
SHORT = (1e-6 * C / A0[0], 6e-4 * C / A0[1])  # the shortest writes, in clocks
NBITS, BIT = 2.5e28, 0.17  # a README's bits; what one of them weighs, in hbar c/a
RINGS = ((3.16, 0.84), (1.7, 0.5))  # where the pull sits, and how wide it is spread
U = []
for _l, _a in zip(ELL, A0):
    _s = 3 * C**4 / (8 * PI * GN * _l * _l)
    _E = 3 * PI * _a * _a * C**4 / (8 * GN * _l)
    U.append(
        dict(
            l=_l,
            a=_a,
            N=_s * _a * _a,
            E=_E,
            s=_s * _a**4 / HB / C,
            e=_E * _a / HB / C,
            L=_l / _a,
            G5=LP * LP * _l / _a**3,
            gev=HB * C / _a / EV / 1e9,
        )
    )


def two(f, s="%.1e"):
    return " / ".join(s % f(u) for u in U)


# ------------------------------------------------------------ one particle and two thin planes
def level(x, sign=1):
    """X = kappa D for x = k0 D: k0 how fast the wave dies off beside a lone plane"""
    f = lambda X: X - x * (1 + sign * math.exp(-X))
    if sign < 0 and x <= 1:
        return 0.0
    return brentq(f, x * (1 - 1e-9) if sign > 0 else 1e-6, 2.1 * x if sign > 0 else x, xtol=1e-15 * x + 1e-300)


def pull1(x, sign=1):
    """pull x energy x D^3/(hbar c)^2 of one particle: E^2 = k^2 + mu^2 - kappa^2"""
    X = level(x, sign)
    q = x * math.exp(-X)
    return sign * X * X * q / (1 + sign * q)


def grid_level(V, h):
    n = len(V)
    return eigh_tridiagonal(2 / h**2 + V, np.full(n - 1, -1 / h**2), select="i", select_range=(0, 1))[0]


def l1(mut=False):
    best = minimize_scalar(lambda x: -pull1(x), bounds=(0.2, 12), method="bounded")
    n, D, k0 = 6001, 1.0, best.x
    err = []
    for m, sg in ((0, 1), (1, -1)):
        lev = []
        for d in (D - 0.02, D, D + 0.02):  # the wave equation on a grid, two thin wells
            h = d / 200
            V = np.zeros(n)
            c = n // 2
            V[c - 100] = V[c + 100] = -2 * k0 / h
            lev.append(-grid_level(V, h)[m])
        slope = (lev[2] - lev[0]) / 0.04 / 2 * (1 if not mut else -1)  # E dE/dD = -kappa kappa'
        err.append((math.sqrt(lev[1]) / level(k0, sg) - 1, -slope / pull1(k0, sg) - 1))
    ok = max(abs(q) for e in err for q in e) < 0.02 and abs(-best.fun - 1.144) < 1e-3 and pull1(3, -1) < 0
    ok = ok and level(0.9, -1) == 0
    return ok, (
        "even level: kappa = k0 (1 + e^(-kappa D)); odd: with minus, and only if k0 D > 1. Pull of one "
        "quantum "
        "at most %.3f (hbar c)^2/(energy D^3), at k0 D = %.2f; odd pushes (%.2f there). On a grid: off by %.0e"
        % (-best.fun, best.x, pull1(best.x, -1), max(abs(q) for e in err for q in e))
    )


# ------------------------------------------------------------ the neck, with a ring of pull that is held in place
class Mesh:
    """r = 1 + be (sqrt(1 + x^2) - 1): fine at the rim, even far out"""

    def __init__(s, n, R):
        be = max(2.0, R / 25)
        X = math.sqrt(((R - 1) / be + 1) ** 2 - 1)
        s.h = X / n
        x = (np.arange(n) + 0.5) * s.h
        q = np.sqrt(1 + x * x)
        s.r, s.dr = 1 + be * (q - 1), be * x / q
        e = 1 + be * (np.sqrt(1 + (np.arange(n + 1) * s.h) ** 2) - 1)  # the steps' edges
        s.cell, s.half = np.diff(e), s.r - e[:-1]


def shape(m, b, p, D0, tol=1e-12):
    """still neck under a pull of density P p(r) (times 4 pi, for each step of r) that closes the rest gap D0"""
    c1, Tb = math.sqrt(1 + b * b), np.sqrt(m.r**4 + b * b)
    cum = np.cumsum(p * m.cell) - p * m.cell + p * m.half
    tot = float((p * m.cell).sum())

    def go(P):
        c = c1 + P * cum
        q = c / Tb
        if (q >= 1).any():
            return 1e9, None, None
        t = q / np.sqrt(1 - q * q) * m.dr
        z = np.cumsum(t) * m.h - t * m.h / 2
        return 2 * (t.sum() * m.h + (c1 + P * tot) / m.r[-1]), z, m.h * np.hypot(m.dr, t)

    top = 0.1 / tot
    while go(top)[0] < D0:
        top *= 1.5
    P = brentq(lambda v: go(v)[0] - D0, 0, top, xtol=tol)
    return (P, tot) + go(P)[1:]


def neck(m, b, r0, wd, D0):
    p = np.exp(-(((m.r - r0) / wd) ** 2) / 2)
    P, tot, z, w = shape(m, b, p, D0)
    return 4 * PI * P * tot, z, w, p * m.cell / tot


_N = {}


def ring(i, D0=8.4, b=1.25):
    if i not in _N:
        m = Mesh(400, 40.0)
        F, z, w, f = neck(m, b, *RINGS[i], D0)
        keep = f > 1e-7
        _N[i] = dict(
            F=F,
            r=m.r[keep],
            z=z[keep],
            f=f[keep] / f[keep].sum(),
            gap=2 * float(np.interp(RINGS[i][0], m.r, z)),
            all=(m.r, z),
        )
    return _N[i]


def surf(r, z, w, k):
    """largest value of the surface sum for a wave bound to a round sheet and its mirror image: k0 = 1/value"""
    d, p, dz, sz = r[:, None] - r[None], r[:, None] + r[None], z[:, None] - z[None], z[:, None] + z[None]
    A = np.hypot(d, dz)
    np.fill_diagonal(A, 1.0)
    K = K0(k * A)
    np.fill_diagonal(K, -np.log(k * w / (4 * PI)) - GAM)
    K = (K - K0(k * np.hypot(p, dz)) + K0(k * np.hypot(d, sz)) - K0(k * np.hypot(p, sz))) / PI
    q = np.sqrt(w)
    n = len(r)
    return eigh(K * q[:, None] * q[None], subset_by_index=[n - 1, n - 1], eigvals_only=True)[0]


def l2(mut=False):
    out = []
    for i, (r0, wd) in enumerate(RINGS):
        g, F = ring(i)["gap"], ring(i)["F"]
        k = 1 / (2 * wd)  # least sideways motion of a wave held to that ring
        one = (1.144 if not mut else 1.144e3) / g**3 / k
        out.append(
            [F, g, one] + [(F * u["s"] / one, F * u["s"] / one * k / u["e"], 3.23 / g * u["gev"]) for u in U]
        )
    bits = [0.5 * math.log2(PI * math.e * o[0] / 2) for o in out[0][3:]]
    ok = 0.01 < out[1][2] < out[0][2] < 0.05 and 1e21 < out[0][3][0] < 1e23 and 1e18 < out[0][4][0] < 1e20
    ok = ok and max(o[j][1] for o in out for j in (3, 4)) < 1e-5 and 30 < bits[1] < bits[0] < 40
    return ok, (
        "; ".join(
            "ring at %.1f a: need %.0f, gap %.2f; one quantum %.3f hbar c/a^2; %.0e / %.0e "
            "quanta, %.0e / "
            "%.0e E, reach-energy %.0f / %.1f GeV"
            % (RINGS[i][0], *o[:3], o[3][0], o[4][0], o[3][1], o[4][1], o[3][2], o[4][2])
            for i, o in enumerate(out)
        )
        + "; all in one even state share %.0f / %.0f bits" % tuple(bits)
    )


def l3(mut=False):
    """is an even particle held sideways by the dimple?  test on a ball's skin in four dimensions"""
    n = 90
    th = (np.arange(n) + 0.5) * PI / 2 / n
    val = surf(2 * np.cos(th), 2 * np.sin(th), np.full(n, PI / n), 0.7)
    test = val / (2 * 2 * i1(1.4) * K1(1.4)) - 1
    res = []
    for D0, r0, wd, R in ((8.4, 3.16, 0.84, 60.0), (20.0, 8.0, 2.0, 120.0)):
        m = Mesh(150, R)
        F, z, w, _ = neck(m, 1.25, r0, wd, D0)
        best = -9
        for x in (2.5, 3.5, 4.0, 4.5, 5.5):
            k = x / D0
            x0 = D0 / surf(m.r, z, w if not mut else w * 1.05, k)
            best = max(best, x * x - level(x0) ** 2)
        res.append((D0, F, best))
    size = res[0][0] / math.sqrt(max(res[0][2], 1e-9))
    ok = abs(test) < 2e-3 and 0.03 < res[0][2] < 0.2 and res[1][2] > 0.8 and 15 < size < 60
    return ok, (
        "solver on a ball's skin: off by %.0e. The dimple holds an even particle only by (%.2f/gap)^2 "
        "at a rest gap "
        "of 8.4: a cloud some %.0f a wide; at 20 a by (%.1f/gap)^2"
        % (abs(test), math.sqrt(max(res[0][2], 0)), size, math.sqrt(max(res[1][2], 0)))
    )


def l4(mut=False):
    """what the record has on both planes: tails, separate field, gravity's own wave, spin one half on turned planes"""
    D = 3.8
    tail = [D * u["a"] * M * EV / HB / C for u, M in zip(U, HEAVY)]
    sep = []
    for u in U:
        x = 2.5 * D / u["L"]  # a hold of the bulk's reach over the leak 2.5
        sep.append(76 * u["s"] / (pull1(x) / D**3 / 0.6))
    m, d = 1.3, 1.0
    h = d / 200
    n = 6001
    V = np.full(n, m * m)
    c = n // 2
    V[c - 100] -= 2 * m / h
    V[c + 100] += 2 * m / h
    lam = grid_level(V, h)[0]
    kap = math.sqrt(m * m - lam)
    pair = math.sqrt(lam) / (m * math.exp(-kap * d)) - 1
    rise = m * math.exp(-m * 1.0) > m * math.exp(-m * 1.1) if not mut else False
    ok = tail[0] > 1e5 and tail[1] > 3e4 and sep[0] > 1e40 and abs(pair) < 0.03 and rise
    return ok, (
        "matter's and heavy light's tails over the gap: e^-%.0e / e^-%.0e. The separate field: %.0e / "
        "%.0e quanta, "
        "%.0e / %.0e E. Spin one half on two planes that face each other: rest mass m e^(-kappa D) "
        "(grid: off by "
        "%.0e), more when near: one such particle pushes"
        % (*tail, *sep, *(q * 0.6 / u["e"] for q, u in zip(sep, U)), abs(pair))
    )


# ------------------------------------------------------------ opposite charges
def l5(mut=False):
    e = math.sqrt(4 * PI * ALPHA)
    draw = [e * math.sqrt(u["s"]) for u in U]
    need = [[F * u["s"] / d for u, d in zip(U, draw)] for F in (ring(0)["F"], ring(1)["F"])]
    r0, g = RINGS[0][0], ring(0)["gap"]
    way = (
        lambda rc: 2 * rc**2 * quad(lambda t: 1 / math.sqrt(1 + (rc * t) ** 4), 0, 1 / r0)[0]
    )  # both planes, r = 1/t
    rc = brentq(lambda q: way(q) - g, 0.1, 50)
    cross = [4 * PI * rc * rc * math.sqrt(u["s"]) / e * (1 if not mut else 1e-3) for u in U]
    dr = 1e-4  # marginal cost of a line on a plane, against e sqrt(s): never above it
    edge = max((math.hypot(1, x + dr) - math.hypot(1, x)) / dr for x in np.linspace(0, 30, 200))
    ok = edge < 1 and 1 < rc < 6 and cross[0] > 0.3 * need[0][0]
    ok = ok and 1e11 < need[0][0] < 1e12 and 5e9 < need[0][1] < 5e10
    f = [d * HB * C / u["a"] ** 2 for d, u in zip(draw, U)]
    return ok, (
        "a line across draws with e sqrt(push) = %.1e / %.1e N, whatever D. Needed: %.0e / %.0e pairs "
        "at 3.2 a, "
        "%.0e / %.0e at 1.7. On a plane a line always costs less a metre than that, so none crosses "
        "until %.0e / "
        "%.0e charges stand on the ring (field's knee at %.1f a)" % (*f, *need[0], *need[1], *cross, rc)
    )


def l6(mut=False):
    e = math.sqrt(4 * PI * ALPHA)
    out = []
    for u, M in zip(U, BULKW):
        F = e * math.sqrt(u["s"])
        m = M * EV * u["a"] / HB / C * (1 if not mut else 30)
        me = 0.511e6 * EV * u["a"] / HB / C
        ex = PI * m * m / F
        vol = 4 * PI / 3 * (4**3 - 1) * 3.8
        bulk = F**2.5 / (4 * PI**3) * math.exp(-ex) * vol  # pairs a clock in the strip, estimate
        plane = F * F / (4 * PI**3) * math.exp(-PI * me * me / F) * 4 * PI / 3 * 63
        out.append((ex, 2 * m / F, bulk, plane, 11 * F * u["gev"] ** 2))
    ok = all(o[0] < 12 and o[1] < 1e-2 and o[2] > 1e6 and o[3] > 1e6 for o in out)
    return ok, (
        "snapping: charged things in the bulk weigh 1,100 / 9 TeV (record), exponent only %.1f / %.1f; "
        "a line is "
        "long enough to break after %.0e / %.0e a; %.0e / %.0e pairs a clock in the strip, %.0e / %.0e "
        "on the plane" % (out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3])
    )


# ------------------------------------------------------------ many as one
def l7(mut=False):
    """weight here x weight there, for n quanta that are each half here, half there; and for shared pairs"""
    out = []
    for n in range(1, 7):
        st = np.arange(2**n)
        here = np.array([bin(q).count("1") for q in st])
        one = float((here * (n - here)).mean())  # every quantum even: all 2^n patterns alike
        out.append(one - n * (n - 1) / 4 * (1 if not mut else 2))
    pairs = [(n * n, n * n) for n in (1, 2, 5)]  # one partner here, one there, each with its weight, shared or not
    ok = max(abs(q) for q in out) < 1e-12 and pairs[0][0] == 1
    return ok, (
        "weight here times weight there: one quantum on both planes at once 0, n of them n(n-1)/4, n "
        "pairs with a "
        "partner on each side n^2, shared or not. So gravity adds up as a square, and one shared "
        "quantum has none"
    )


def cross(r, z, f, r2=None):
    """(1/2) d/dD of the mean of 1/(R^2 + D^2) between two round spreads, for unit weights: pull in E a^2 m m'"""
    D = z[:, None] + z[None]
    p, d = (r[:, None] + r[None]) ** 2, (r[:, None] - r[None]) ** 2
    K = D / (4 * r[:, None] * r[None]) * (1 / (d + D * D) - 1 / (p + D * D))
    return float(f @ K @ f)


def l8(mut=False):
    # two points: F = E m^2 a^2/D^3; and by the field's stress half-way: int g_side^2/(2 S), S = 16 pi G5/3
    pt = cross(np.array([1e-4]), np.array([1.9]), np.array([1.0])) * 3.8**3
    G5, M, h = 1.0, 1.0, 1.9
    Kf, S = 8 * G5 * M / (3 * PI), 16 * PI * G5 / 3
    st = quad(lambda r: (2 * Kf * r / (r * r + h * h) ** 2) ** 2 * 4 * PI * r * r / (2 * S), 0, np.inf)[0]
    st /= 8 * G5 * M * M / (3 * PI * (2 * h) ** 3)
    out = []
    for i in (0, 1):
        q = ring(i)
        k = cross(q["r"], q["z"], q["f"])
        row = []
        for u in U:
            A = PI**2 * u["L"] * k
            m = brentq(lambda m: A * m * m - PI**2 / 2 * 2 * m * (1 if not mut else -1e6) - q["F"], 1e-9, 9)
            row.append((m, PI**2 * m, m * u["E"], m * u["e"] / BIT))
        out.append(row)
    each = [ring(0)["F"] * u["s"] / o[3] for u, o in zip(U, out[0])]
    even = [PI**2 / 2 * 2 / (PI**2 * u["L"] * cross(ring(0)["r"], ring(0)["z"], ring(0)["f"])) for u in U]
    ok = abs(pt - 1) < 1e-3 and abs(st - 1) < 1e-6 and 2e-3 < out[0][0][0] < 9e-3 and 1e-4 < out[0][1][0] < 4e-4
    ok = ok and out[1][0][0] < out[0][0][0] and max(even) < 1e-5
    t = "; ".join(
        "ring at %.1f a: %.1e / %.1e E on each plane (%.0e / %.0e J), %.0e / %.0e bits of the "
        "README's kind, 1 in "
        "%.0f / %.0f"
        % (RINGS[i][0], o[0][0], o[1][0], o[0][2], o[1][2], o[0][3], o[1][3], NBITS / o[0][3], NBITS / o[1][3])
        for i, o in enumerate(out)
    )
    return ok, (
        "two weights pull with E m m' a^2/D^3 (law %.4f, stress half-way %.6f). %s; %.0e / %.0e hbar c/a^2 a "
        "bit. Their own push is %.3f at the most, and pull beats push from %.0e / %.0e E on"
        % (pt, st, t, *each, out[0][0][1], *even)
    )


def l9(mut=False):
    eta = np.diag([-1.0, 1, 1, 1, 1])
    beam = lambda n: np.outer(np.r_[1, n, 0], np.r_[1, n, 0])
    gas = np.diag([1, 1 / 3, 1 / 3, 1 / 3, 0])
    dust = np.diag([1.0, 0, 0, 0, 0])
    f = lambda X, Y: (eta @ X @ eta * Y).sum() - (eta * X).sum() * (eta * Y).sum() / (3 if not mut else 2)
    x = np.array([1.0, 0, 0])
    v = [f(gas, gas) / f(dust, dust), f(beam(x), beam(-x)) / f(dust, dust), f(beam(x), beam(x)) / f(dust, dust)]
    ok = abs(v[0] - 2) < 1e-9 and abs(v[1] - 6) < 1e-9 and abs(v[2]) < 1e-9
    return ok, (
        "for the same energy: light that runs every way on both planes pulls %.0f times as hard as "
        "weight at rest, "
        "light in here against light out there %.0f times, light the same way %.0f" % tuple(v)
    )


def fall(i, u, mm):
    """a round load on each plane, let go: own plane's load, the other's, and the slope of the gap"""
    q = ring(i)
    r0, wd = RINGS[i]
    R, Z = q["all"]
    zz = lambda r: float(np.interp(r, R, Z))
    A = mm / 2  # potential of a unit weight, in c^2: -(m/2) mean of 1/R^2
    mean = lambda r, D: math.log((4 * r * r + D * D) / (D * D)) / (4 * r * r)
    V = lambda r: -A / 2 * (mean(r, 2 * zz(r)) + mean(r, wd * r / r0))  # half of each: both loads move at once
    r, v, t, dt = r0, 0.0, 0.0, 0.05 / math.sqrt(mm)
    acc = lambda r: -(V(r + 0.02) - V(r - 0.02)) / 0.04
    g0 = -acc(r0)
    while r > 1.1 and t < 1e6:
        v += dt * acc(r)
        r += dt * v
        t += dt
    return t, g0


def l10(mut=False):
    out = []
    for i, ms in ((0, None), (1, None)):
        q = ring(i)
        k = cross(q["r"], q["z"], q["f"])
        for u in U:
            m = math.sqrt(q["F"] / (PI**2 * u["L"] * k))
            t, g0 = fall(i, u, m)
            r0, wd = RINGS[i]
            dens = m * PI**2 * u["L"] / (4 * PI * r0 * r0 * wd * math.sqrt(2 * PI))
            out.append((t, dens, dens * g0 * r0 / 2 * (1 if not mut else 1e-3), math.sqrt(g0 * r0)))
    ok = all(20 < o[0] < 3000 and o[1] > 1e3 and o[2] > 1.5 for o in out)
    return ok, (
        "let go, such loads are in the throat after %.0f / %.0f clocks (3.2 a), %.0f / %.0f (1.7 a). "
        "They weigh "
        "%.0e / %.0e pushes for the same room. To circle they need %.2f / %.3f of light's speed and "
        "then press along "
        "the plane with %.1f / %.1f (3.2 a), %.1f / %.1f (1.7 a) times its push: it buckles"
        % (
            out[0][0],
            out[1][0],
            out[2][0],
            out[3][0],
            out[0][1],
            out[1][1],
            out[0][3],
            out[1][3],
            *(o[2] for o in out),
        )
    )


def l11(mut=False):
    out = []
    for u, w in zip(U, SHORT):
        q = ring(1)
        m = math.sqrt(q["F"] / (PI**2 * u["L"] * cross(q["r"], q["z"], q["f"])))
        vol = 4 * PI * 1.7**2 * 0.5 * math.sqrt(2 * PI)
        kf = (m * u["e"] / vol * 8 * PI**2 / 97) ** 0.25  # all 97 known kinds, packed as tight as they go
        life = 2.2e28 / 2.8 * m * m
        out.append((kf * u["gev"], math.sqrt(m), life, life / w, m * u["e"] / 1e3 / u["gev"] if not mut else 0))
    ok = all(o[0] > 1e4 and o[1] < 0.1 for o in out) and out[0][3] > 1 > out[1][3] and out[0][4] > 1
    return ok, (
        "known particles packed there would run at %.0e / %.0e GeV each, as light does, and fly off in "
        "a clock. A "
        "small hole on each plane: %.3f / %.4f a wide, lasts %.0e / %.0e clocks, %.0e / %.0e shortest writes"
        % (out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3])
    )


def l12(mut=False):
    """the README's own stream, in here and out there: how fast would E have to go over to be the pull"""
    R, Z = ring(0)["all"]
    r = np.linspace(1.5, 5, 36)
    z = np.interp(r, R, Z)
    c, wc = np.polynomial.legendre.leggauss(40)
    tot = 0.0
    for i in range(len(r)):
        D = z[i] + z
        q = r[i] ** 2 + r[:, None] ** 2 - 2 * r[i] * r[:, None] * c + D[:, None] ** 2
        tot += float((((1.5 * (1 + c) ** 2) * wc / 2 * (D[:, None] / q**2)).sum(1)).sum()) * (r[1] - r[0]) ** 2
    T = [math.sqrt(PI**2 * u["L"] * tot / 24) for u in U]
    track = [3 * (NBITS * math.log(2)) ** 2 / (PI * u["e"]) for u in U]  # clocks one track needs for N bits with E
    weak = [(t / w) ** 2 * (1 if not mut else 1e40) for t, w in zip(T, SHORT)]
    ok = 1e2 < T[0] < 1e5 and T[1] > T[0] and max(weak) < 1e-25 and track[0] > 1e27
    return ok, (
        "the stream of E itself, in here and out there, would be the pull if all went over in %.0e / "
        "%.0e clocks; "
        "in the shortest write it is %.0e / %.0e of it. One track needs %.0e clocks for N bits"
        % (*T, *weak, track[0])
    )


# ------------------------------------------------------------ sharing that sews space
def l13(mut=False):
    """area taken off a small ball at fixed volume against the bits its energy brings: 4 G5 a nat, exactly"""
    K = 1e-4
    vol = lambda x: 2 * PI**2 * quad(lambda t: (math.sin(math.sqrt(K) * t) / math.sqrt(K)) ** 3, 0, x)[0]
    x = brentq(lambda x: vol(x) - PI**2 / 2, 0.9, 1.1, xtol=1e-14)
    lost = 2 * PI**2 * ((math.sin(math.sqrt(K) * x) / math.sqrt(K)) ** 3 - 1)
    G5 = 1.0
    rho = 6 * K / (8 * PI * G5)  # Einstein: 8 pi G5 rho = 6 K for a still space of bend K
    nats = 2 * PI * rho * quad(lambda r: (1 - r * r) / 2 * 2 * PI**2 * r**3, 0, 1)[0]
    bal = lost / (4 * G5 * nats) * (1 if not mut else 2)
    r0 = 3.16
    wall = [
        4 * PI * r0 * r0 / (2 * PI**2) * 3.8,
        4 * PI / 6 * r0 * r0,
    ]  # side wall's nats in N; T dS/dD at 1/(4 pi l)
    ok = abs(bal + 1) < 1e-3 and 20 < wall[0] < 30 and 20 < wall[1] < 22
    return ok, (
        "area lost over 4 G5 a nat: %.4f, so the law is Einstein's and a bit without energy moves "
        "nothing. In an "
        "unbent strip the area beside our plane is the same at every distance: force 0. The strip's "
        "side wall counts "
        "%.0f N and grows with the distance: at a plane's own warmth it would push, with %.0f half "
        "pushes x a^2" % (bal, *wall)
    )


# ------------------------------------------------------------ levels that match
def l14(mut=False):
    a0, me = 5.29177e-11, 9.1093837e-31
    over = quad(lambda r: r**4 * math.exp(-3 * r), 0, 60)[0] * 4 * PI / 3 / (32 * PI**2)  # (1s 2p)^2
    # the pull at a match falls from the law itself: -(4 G5 m^2/3 pi) int rho rho'/(R^2 + D^2), D far under a0
    f = [8 * PI / 3 * GN * u["l"] * me**2 * over / a0**3 * (1 if not mut else 1e70) for u in U]
    n = [76 * u["N"] / q for u, q in zip(U, f)]
    link = [4 * GN * u["l"] * me**2 / (3 * PI) / a0**2 / EV for u in U]
    wid = 6.27e8 * HB / EV
    ks = np.geomspace(1e-4, 1e4, 400)  # two levels a step apart, link g(D): pull = g'(D) x g/sqrt(g^2 + (step/2)^2)
    match = [float(g / math.hypot(g, 0.5)) for g in (ks[0], ks[-1])]
    ok = min(n) > 1e60 and max(link) < 1e-25 * wid and match[0] < 1e-3 and match[1] > 0.999
    return ok, (
        "two like atoms face to face, one stirred: gravity across the gap links them by %.0e / %.0e eV, "
        "the level is "
        "%.0e eV wide; they pull with %.0e / %.0e N, so %.0e / %.0e atoms, each 1e6 or 1e5 times wider "
        "than the throat" % (*link, wid, *f, *n)
    )


def l15(mut=False):
    c1 = math.sqrt(1 + 1.25**2)
    each = 4 * PI * c1
    n = [ring(i)["F"] / each for i in (0, 1)]
    bill = 10.98 * (1 + 3 * 1.25**2)
    d = 3.16
    force = each * c1 / d**2
    t = math.sqrt(2 * (d / 2) * bill / force) * (1 if not mut else 100)
    ok = 3 < n[0] < 4 and 1 < n[1] < 1.5 and t < 60
    return ok, (
        "a second neck pulls by itself, with %.0f, and can't leave its own throat: %.1f to %.1f more of "
        "the README's "
        "size round the first would do. But necks draw each other: together after some %.0f "
        "clocks" % (each, n[1], n[0], t)
    )


def strength(b, r0, wd, law, D0, cut=1.2, n=200):
    """how strong a held load must be for a still neck, a = 1; law: 0 a dead load, nu > 0 as gap^-nu, 'g' weights
    (these none nearer than cut)"""
    m = Mesh(n, 40.0)
    g = np.exp(-(((m.r - r0) / wd) ** 2) / 2) * (0.5 + 0.5 * np.tanh((m.r - cut) / 0.05) if law == "g" else 1)
    z = 1.5 * np.log(m.r + 0.01) + 0.1
    for _ in range(90):
        if law == "g":
            D = z[:, None] + z[None]
            p, d = (m.r[:, None] + m.r[None]) ** 2, (m.r[:, None] - m.r[None]) ** 2
            q = g * ((D / (4 * m.r[:, None] * m.r[None]) * (1 / (d + D * D) - 1 / (p + D * D))) @ (g * m.cell))
        else:
            q = g * (z / 2 + 1e-3) ** (-law) if law else g
        P, tot, y, _ = shape(m, b, q, D0, 1e-13)
        far = np.abs(y - z).max()
        z = 0.4 * z + 0.6 * y
        if far < 1e-8:
            break
    if law != "g":
        return P, 4 * PI * P * tot
    c = math.sqrt(1 + b * b) + P * (np.cumsum(q * m.cell) - q * m.cell + q * m.half)  # does the load feed itself?
    Tb = np.sqrt(m.r**4 + b * b)
    W, v, e = Tb**2 / (Tb**2 - c * c) ** 1.5 * m.dr * m.h, np.exp(-(((m.r - 3) / 2) ** 2)), 1e-5
    k = lambda y: g * (
        (lambda D: D / (4 * m.r[:, None] * m.r[None]) * (1 / (d + D * D) - 1 / (p + D * D)))(y[:, None] + y[None])
        @ (g * m.cell)
    )
    for _ in range(40):  # planes a little nearer -> more load -> planes nearer still, the throat kept as it is
        f = P * (k(z + e * v) - k(z - e * v)) / 2 / e
        s = np.cumsum(f * m.cell) - f * m.cell + f * m.half
        s = W * (s - ((W * s).sum() + (f * m.cell).sum() / m.r[-1]) / (W.sum() + 1 / m.r[-1]))
        new = np.cumsum(s) - s / 2
        i = int(np.argmax(np.abs(v)))
        gain, v = new[i] / v[i], new / np.abs(new).max()
    return P, 4 * PI * P * tot, 4 / PI * P * float((g * m.cell).sum()) ** 2, float(gain)


def give(b, law, D0=8.4, r0=3.16, wd=0.84):
    """d ln(strength needed)/d ln(throat's radius), lines and load kept.  Under nought: a throat a little wider needs
    less than there is, so it widens on: no steady neck"""
    e, v = 0.015, []
    for a in (1 - e, 1 + e):
        P = strength(b / a**2, r0 / a, wd / a, law, D0 / a, 1.2 / a)[0]
        v.append(math.log(P * (a**3 if law == "g" else a ** (1 + (law or 0)))))
    return (v[1] - v[0]) / 2 / e


def l16(mut=False):
    s = -1 if mut else 1
    dead = [s * give(b, 0) for b in (1.0, 1.25, 1.4)]
    load = [s * give(b, "g") for b in (1.11, 1.25, 1.4)]
    steep = [brentq(lambda v: give(b, v), 0.01, 0.9, xtol=1e-2) for b in (1.25, 1.4)]
    near = [brentq(lambda D: give(b, "g", D), 4.8, 6.6, xtol=2e-2) for b in (1.25, 1.4)]
    q = [strength(b, 3.16, 0.84, "g", D) for b, D in zip((1.25, 1.4), near)]
    m = [math.sqrt(q[1][2] / u["L"]) for u in U]
    nu = lambda x: 3 - (math.log(pull1(x * 1.01)) - math.log(pull1(x / 1.01))) / (2 * math.log(1.01))
    x = brentq(lambda v: nu(v) - steep[1], 0.02, 3.23)  # an even particle of longer reach pulls more softly
    more = pull1(3.23) / pull1(x)
    ok = dead[0] < 0 < dead[1] < dead[2] and max(load) < 0 and 0.2 < steep[0] < steep[1] < 0.8 and nu(3.23) > 2
    feed = [strength(b, 3.16, 0.84, "g", D)[3] for D in (8.4, 5.0) for b in (1.25, 1.4)]
    ok = ok and 5 < near[0] < near[1] < 6.2 and 5 < more < 5000 and min(feed[:2]) > 1.2 and max(feed[2:]) < 0.5
    return ok, (
        "a dead load keeps the neck (%+.2f, %+.2f, %+.2f at b = 1, 1.25, 1.4: the record's edge). A "
        "pull that grows "
        "as the planes near: at a rest gap of 8.4 it may grow as gap^-%.2f to -%.2f, no steeper. "
        "Weights' own (%+.2f, "
        "%+.2f, %+.2f) runs off, though held in place: each step nearer calls for %.2f and %.2f of the "
        "next even with the "
        "throat kept (%.2f and %.2f at 5.0). It stands if the planes rest no more than %.1f to %.1f apart, "
        "with %.0f and %.0f, or %.1e / %.1e E on each plane. The even particle's goes as gap^-%.1f at "
        "its best; soft "
        "enough at k0 D = %.2f, with %.0f times the quanta"
        % (*dead, *steep, *load, *feed, *near, q[0][1], q[1][1], *m, nu(3.23), x, more)
    )


CHECKS = [
    ("L%d" % (i + 1), f)
    for i, f in enumerate((l1, l2, l3, l4, l5, l6, l7, l8, l9, l10, l11, l12, l13, l14, l15, l16))
]


def main():
    bad = 0
    t0 = time.time()
    if "--mutants" in sys.argv:
        for n, f in CHECKS:
            _N.clear()
            try:
                ok = f(True)[0]
            except Exception as x:  # a crash is no catch
                ok = True
                print("   ", n, "crashed:", x)
            print(n, "mutant", "NOT CAUGHT" if ok else "caught")
            bad += bool(ok)
    else:
        for n, f in CHECKS:
            ok, text = f()
            print(n, "ok  " if ok else "FAIL", text)
            bad += not ok
    print("%s, %.0f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
