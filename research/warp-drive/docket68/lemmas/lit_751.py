#!/usr/bin/env python3
"""lit_751.py (item 751, literature): checks of the formulas quoted in LITERATURE-751.md.

COMPUTED here: every number printed by a check.  READ: the formulas under test (source in each check's text).
ASSUMED: test waves on a fixed shape; the hole is empty, round and at rest (4D, or 5D with its face cut by our plane).
"By us" marks a step that is in no source.  Units: hbar = c = k_B = 1 and the mouth's radius r = 1, unless said.

Use:  python3 lit_751.py            run and print
      python3 lit_751.py --selftest run all checks, then every mutant (each must fail its own check)
Needs numpy and scipy.  No file is read or written.
"""
import sys
import time
import numpy as np
from math import pi, sqrt, log, gamma, exp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import hankel1, hankel2, h1vp, h2vp

MUT = None                       # name of the mutant that is switched on
HBAR, C, QE, MPC = 1.054571817e-34, 2.99792458e8, 1.602176634e-19, 3.0856775815e22
GEVM = 1.973269804e-16           # hbar c in GeV m
ALPHA = 1 / 137.035999


def mut(name):
    return MUT == name


# ---------------------------------------------------------------- the hills
def f_of(s, n):
    """h = 1 - r^-(n+1), with s = r - 1 kept apart so that nothing cancels at the face."""
    return -np.expm1(-(n + 1) * np.log1p(s))


def df(r, n):
    return (n + 1) * r ** (-(n + 2))


def hill(kind, s, n=1, l=0):
    """The hill V(r) for each kind.  n = directions beyond our plane (1 for a 5D bulk)."""
    r = 1 + s
    f, d = f_of(s, n), df(r, n)
    if kind == "spinless":       # on the plane
        return f * (l * (l + 1) / r ** 2 + d / r)
    if kind == "half":           # on the plane, massless, l stands for j + 1/2
        w2 = l * l * f / r ** 2
        return w2 + l * (d * np.sqrt(f) / (2 * r) - f ** 1.5 / r ** 2)
    if kind == "light":          # on the plane
        return f * l * (l + 1) / r ** 2
    if kind in ("bulk0", "bulkT", "bulkV"):   # Kodama-Ishibashi, D = n + 4
        dd = n + 4
        p = 2 if kind == "bulkV" else 0
        a = l * (l + dd - 3) + (dd - 2) * (dd - 4) / 4
        return f * (a / r ** 2 + (1 - p * p) * (dd - 2) ** 2 / (4 * r ** (dd - 1)))
    raise ValueError(kind)


NU = {"spinless": lambda l, n: l + .5, "half": lambda l, n: l - .5, "light": lambda l, n: l + .5,
      "bulk0": lambda l, n: l + (n + 1) / 2, "bulkT": lambda l, n: l + (n + 1) / 2,
      "bulkV": lambda l, n: l + (n + 1) / 2}


def tortoise(s, n):
    r = 1 + s
    if n == 0:
        return r + np.log(s)
    if n == 1:
        return r + .5 * np.log(s / (r + 1))
    raise ValueError(n)


def through(w, kind, n=1, l=0, zmax=60., rtol=1e-9):
    """Share of a wave of colour w that gets over the hill (1/|A_in|^2, wave going in at the face)."""
    y0 = -28. if kind == "half" else -22.
    rmax = max(zmax / w, 40.)
    y1 = log(rmax - 1)

    def rhs(y, u):
        s = exp(y)
        f = f_of(s, n)
        g = s / f
        return [u[1] * g, (hill(kind, s, n, l) - w * w) * u[0] * g]
    x0 = tortoise(exp(y0), n)
    p = np.exp(-1j * w * x0)
    sol = solve_ivp(rhs, (y0, y1), [p, -1j * w * p], method="DOP853", rtol=rtol, atol=1e-12)
    psi, dpsi = sol.y[0, -1], sol.y[1, -1]
    nu, z = NU[kind](l, n), w * tortoise(exp(y1), n)
    pre = np.sqrt(pi * z / 2)
    u = pre * hankel1(nu, z)
    du = w * (pre * h1vp(nu, z) + u / (2 * z))
    v, dv = np.conj(u), np.conj(du)
    ain = (psi * du - dpsi * u) / (v * du - dv * u)
    return 1 / abs(ain) ** 2


def slow_brane(kind, x, n):
    """READ: Kanti, March-Russell 2003, eqs. 45 and 54 (j = 1/2 and 1); s-wave area law for the spinless kind."""
    if kind == "spinless":
        return 4 * x ** 2
    if kind == "half":
        j = .5
        e = -(4 * j + 2) / (n + 1)
        if mut("half"):
            e = -(4 * j + 1) / (n + 1)
        return 2 * pi * x ** (2 * j + 1) * 2 ** e / (2 ** (2 * j) * gamma(j + 1) ** 2)
    j = 1
    g = gamma(j / (n + 1)) * gamma((j + 1) / (n + 1)) * gamma(j + 2) / gamma((2 * j + 1) / (n + 1)) / gamma(2 * j + 2)
    k = 1 if mut("light") else 2
    return 4 * x ** 2 * (2 * x) ** (k * j) / (n + 1) ** 2 * g ** 2


def slow_bulk(x, dd, l, p):
    """READ: Cardoso, Cavaglia, Gualtieri 2005, eq. 48."""
    q = dd - 3
    a = 1 + (2 * l + p * (dd - 2)) / (2 * q)
    b = 1 + (2 * l - p * (dd - 2)) / (2 * q)
    k = dd + 2 * l - 2 - (1 if mut("bulk") else 0)
    return (4 * pi * (x / 2) ** k * (gamma(a) * gamma(b)) ** 2
            / (gamma(1 + 2 * l / q) * gamma(l + (dd - 1) / 2)) ** 2)


def near(a, b, tol):
    return abs(a / b - 1) < tol


def H1():
    """Slow waves over the hill, on our plane: spinless x^2, spin one half x^2, light x^4 (x = colour times r)"""
    ok, out = True, []
    for n in (0, 1):
        for kind, l, x in (("spinless", 0, .004), ("half", 1, .004), ("light", 1, .01)):
            t, r = through(x, kind, n, l), slow_brane(kind, x, n)
            ok &= near(t, r, .04)
            out.append(f"{n + 4}D {kind} {t / r:.3f}")
    out.append(f"5D: spinless 4 x^2, half {slow_brane('half', 1, 1):.4f} x^2, light {slow_brane('light', 1, 1):.4f} x^4")
    return ok, "solved over printed: " + "; ".join(out)


def H2():
    """Slow waves in a 5D bulk: spinless x^3, gravity's waves x^7 (eq. 48)"""
    ok, out = True, []
    for kind, l, p, x in (("bulk0", 0, 0, .02), ("bulkT", 2, 0, .05), ("bulkV", 2, 2, .05)):
        t, r = through(x, kind, 1, l), slow_bulk(x, 5, l, p)
        ok &= near(t, r, .05)
        out.append(f"{kind} {t / r:.3f} (law {slow_bulk(1, 5, l, p):.2e} x^{3 + 2 * l})")
    ok &= abs(slow_bulk(1, 5, 0, 0) - pi / 2) < 1e-12          # area law: sigma = 4 pi G/w^3 = 2 pi^2 r^3
    return ok, "solved over printed: " + "; ".join(out)


KINDS = [("spinless, plane", "spinless", 0), ("spin 1/2, plane", "half", 1), ("light, plane", "light", 1),
         ("spinless, bulk", "bulk0", 0), ("gravity, bulk, vector", "bulkV", 2), ("gravity, bulk, tensor", "bulkT", 2)]


def H3():
    """By us: top of each kind's lowest hill in 5D, and the colour at which half gets over; all have one"""
    out, half = [], {}
    for name, kind, l in KINDS:
        m = minimize_scalar(lambda s: -hill(kind, s, 1, l), bounds=(1e-3, 6), method="bounded")
        top = sqrt(-m.fun)
        h = brentq(lambda w: through(w, kind, 1, l, 40, 1e-7) - .5, .3 * top, 2 * top, xtol=2e-3)
        half[name] = h
        out.append(f"{name} {top:.3f}/{h:.3f}")
        if kind == "light":
            light = (top, 1 + m.x)
    want = 1 / sqrt(2) if not mut("top") else .75
    ok = near(light[0], want, 1e-3) and near(light[1], sqrt(2), 1e-3) and min(half, key=half.get) == "spinless, plane"
    odds = [through(e / 23.2, "light", 1, 1) for e in (10, 15, 23)]                  # the record's own 0.12, 0.58, 0.97
    ok &= all(abs(a - b) < .01 for a, b in zip(odds, (.12, .58, .97)))
    return ok, "sqrt(top)/half through, c/r: " + "; ".join(out)


def S1():
    """A radial string's own shake has the hill F F'/r: in 4D the printed -F F''/2; in 5D the plane's spinless
    hill (by us)"""
    ok = True
    for n in (0, 1):
        # Nambu-Goto for a small angle th(t, r): L = r^2 th_t^2/(2F) - F r^2 th_r^2/2, so r th obeys the s-wave equation
        for r in (1.2, 2., 5.):
            s, h = r - 1, 1e-4
            f = f_of(s, n)
            fpp = -(n + 1) * (n + 2) * r ** (-(n + 3))
            v = f * df(r, n) / r
            # direct: psi = r th, take th = const: then psi'' (in x) must equal V psi
            x2 = (f_of(s + h, n) - f_of(s - h, n)) / (2 * h) * f          # d2 r/dx2 = f f'
            ok &= near(x2 / r, v, 1e-6) and near(v, hill("spinless", s, n, 0), 1e-12)
            ok &= near(-f * fpp / 2, v, 1e-9) if (n == 0 or mut("string")) else not near(-f * fpp / 2, v, .1)
    return ok, "4D: Frolov, Fursaev eq. 5 agrees; 5D: 2 r_h^2 F/r^4, light's hill is higher (H3)"


# ---------------------------------------------------------------- the tracks along magnetic lines
def L1():
    """Charged massless spin 1/2 on the lines: g(x) = e^(-sigma/2)/R times any F(t - x) solves the equation, no hill"""
    worst = 0.
    shapes = [lambda r: 1 - 1 / r, lambda r: 1 - 1 / r ** 2, lambda r: (1 - 1 / r) ** 2]
    for F in shapes:
        for r in (1.3, 2., 7.):
            h = 1e-5
            f, fp = F(r), (F(r + h) - F(r - h)) / (2 * h)
            # e^(2 sigma) = f, R = r, d/dx = f d/dr.  (d_t + d_x + sigma'/2 + R'/R) psi = 0, psi = g F(t - x)
            g = lambda q: F(q) ** -.25 / q
            dg = f * (g(r + h) - g(r - h)) / (2 * h) / g(r)
            rr = 0. if mut("tracks") else f / r
            worst = max(worst, abs(dg + fp / 4 + rr))
    return worst < 1e-6, f"rest after putting it in: {worst:.1e} (4D hole, the plane of a 5D hole, a cold hole)"


MH, MW = 125.20, 80.37


def L2():
    """Reach of the zone: r_h = sqrt(Q/2)/m_H, r_w = sqrt(Q/2)/m_W; the two teams' numbers agree"""
    rh = lambda q: sqrt(q / 2) / MH * GEVM
    rw = lambda q: sqrt(q / 2) / MW * GEVM
    g2 = .78                                             # their g^2 (weak angle 0.22), m_W^2 = g^2/2, m_H^2 = beta/2
    beta = g2 * (MH / MW) ** 2
    ok = near(1 / sqrt(g2), 1.13, .01) and near(1 / sqrt(beta), .73 if not mut("zone") else 1.0, .01)
    lp = 1.616255e-35
    qew = 4 * pi * ALPHA / (2 * pi) * (GEVM / MW / lp) ** 2
    ok &= near(qew, 3.4e32, .05)
    q1 = [2 * (r * MH / GEVM) ** 2 for r in (8.5e-18, 2.1e-16)]
    q2 = [2 * (r * MW / GEVM) ** 2 for r in (8.5e-18, 2.1e-16)]
    return ok, (f"25,000 charges: {rh(25000):.2e} to {rw(25000):.2e} m; no zone above {qew:.1e} charges; by us: the "
                f"zone starts at the face with {q1[0]:.0f} (small mouth) or {q1[1]:.0f} charges, its rim with "
                f"{q2[0]:.0f} or {q2[1]:.0f}; to reach k mouths takes k^2 times that")


def L3():
    """Tracks for each unit of charge in the zone: 3 in and 3 out a generation, 9 and 9 in all (g* = 18)"""
    from fractions import Fraction as Fr
    y = {"qL": (Fr(1, 6), 6, 1), "uR": (Fr(2, 3), 3, -1), "dR": (Fr(-1, 3), 3, -1), "lL": (Fr(-1, 2), 2, 1),
         "eR": (Fr(-1), 1, -1)}
    if mut("count"):
        y["qL"] = (Fr(1, 2), 6, 1)
    left = sum(abs(q) * m for q, m, h in y.values() if (q > 0) == (h > 0))
    right = sum(abs(q) * m for q, m, h in y.values() if (q > 0) != (h > 0))
    return left == right == 3, f"one way {left}, the other {right} a generation; outside, electrons alone: 1 and 1"


def L4():
    """The glow: P = c pi T^2/12 with c = 9Q; its time 8 pi^(5/2) Q^2 l_p/(3 g'^3) follows from eqs. 3, 15, 16"""
    p = quad(lambda w: w / np.expm1(w), 0, 60)[0] / (2 * pi)
    gp, q = .36, 1e9
    re = q * sqrt(pi) / gp                               # l_p = 1
    c = 9 * q if not mut("glow") else 3 * q
    tau = 2 * pi ** 2 * re ** 3 * 12 / (c * pi)
    return near(p, pi / 12, 1e-9) and near(tau, 8 * pi ** 2.5 * q ** 2 / (3 * gp ** 3), 1e-9), "both follow"


def edge(E, L):
    """Share turned back where a massless track runs into a rest mass 1 that comes up over a length L."""
    k = sqrt(E * E - 1)
    m = (lambda x: 1. if x > 0 else 0.) if L == 0 else (lambda x: .5 * (1 + np.tanh(x / L)))
    X = 1e-9 if L == 0 else 14 * L
    # i d_x a = -E a + m b,  i d_x b = E b - m a ; outgoing on the right: b/a = m/(E + k)
    u0 = [1 + 0j, 1 / (E + k) + 0j]
    s = solve_ivp(lambda x, u: [1j * (E * u[0] - m(x) * u[1]), 1j * (m(x) * u[0] - E * u[1])], (X, -X), u0,
                  method="DOP853", rtol=1e-11, atol=1e-13)
    return abs(s.y[1, -1] / s.y[0, -1]) ** 2


def L5():
    """At the rim a rest mass m comes back: a sharp rim turns back (E - k)/(E + k), a soft one far less; below m
    all (by us)"""
    ok, out = True, []
    for E in (1.05, 2., 5.):
        k = sqrt(E * E - 1)
        want = (E - k) / (E + k) if not mut("rim") else ((E - k) / (E + k)) ** 2
        r0, r1 = edge(E, 0), edge(E, 1.)
        ok &= near(r0, want, 1e-6) and r1 < r0
        out.append(f"E = {E} m: {r0:.1e} sharp, {r1:.0e} soft")
    return ok, "; ".join(out) + f"; electron of 10 GeV: at most {(0.511e-3 / 20) ** 2:.0e}"


def L6():
    """The small hill print puts back: e^2/(4 pi^2 r^2) for one track; Q tracks: Q times that, for the charge wave
    alone (by us)"""
    nu = 4 * pi * ALPHA / (4 * pi ** 2)
    lam = (1 + sqrt(1 + 4 * nu)) / 2
    lo = 1 + nu if not mut("small") else 1 + nu / 4
    ok = near(lam - 1, lo - 1, .01) and near(nu, ALPHA / pi, 1e-12)
    big = 25000 * nu
    return ok, (f"height {nu:.2e}/r^2, power {lam:.5f}; with 25,000 (by us) {big:.0f}/r^2 for one wave of the 25,000, "
                f"as high as light's hill at l = {(-1 + sqrt(1 + 4 * big)) / 2:.1f}")


# ---------------------------------------------------------------- holes that send nothing back, wormholes
def step_T(w, hills):
    """Transmission through a row of flat hills [(height, from, to)] by matching."""
    xs = sorted({x for h in hills for x in h[1:]})
    ks = [w + 0j]
    for a, b in zip(xs[:-1], xs[1:]):
        v = sum(h[0] for h in hills if h[1] <= a and b <= h[2])
        ks.append(np.sqrt(w * w - v + 0j))
    ks.append(w + 0j)
    M = np.eye(2, dtype=complex)
    for i, x in enumerate(xs):
        a, b = ks[i], ks[i + 1]
        M = M @ (np.array([[(a + b) * np.exp(1j * (b - a) * x), (a - b) * np.exp(-1j * (a + b) * x)],
                           [(a - b) * np.exp(1j * (a + b) * x), (a + b) * np.exp(-1j * (b - a) * x)]]) / (2 * a))
    return 1 / abs(M[0, 0]) ** 2


def W1():
    """Flat hill: nothing comes back at w^2 = V0 + (n pi/2L)^2 (Tuncer and others, eq. 5; 5.09 and 7.45)"""
    L, V0 = .5, 16.
    ws = [sqrt((n * pi / (2 * L)) ** 2 + V0) for n in (1, 2)]
    if mut("flat"):
        ws[0] = 6.
    ts = [step_T(w, [(V0, -L, L)]) for w in ws]
    ok = all(abs(t - 1) < 1e-9 for t in ts) and near(ws[1], 7.45, 1e-3)
    return ok, f"colours {ws[0]:.3f}, {ws[1]:.3f}; through 1; at 6.0 only {step_T(6., [(V0, -L, L)]):.3f}"


def W2():
    """Two like hills let some slow colours through whole, two unlike hills don't (a wormhole; not one surface)"""
    def best(h2):
        w = np.linspace(.3, 1.9, 1601)
        t = np.array([step_T(x, [(4., 0, 1), (h2, 7, 8)]) for x in w])
        i = 1 + np.argmax(t[1:-1])
        m = minimize_scalar(lambda x: -step_T(x, [(4., 0, 1), (h2, 7, 8)]), bounds=(w[i - 1], w[i + 1]),
                            method="bounded", options={"xatol": 1e-12})
        return -m.fun, m.x
    a, b = best(4. if not mut("twins") else 5.), best(9.)
    return a[0] > .9999 and b[0] < .9, f"like: {a[0]:.5f} at {a[1]:.2f}, under a top of 2; unlike: {b[0]:.2f} at best"


def W3():
    """By us: a round open throat of size a lets slow spinless waves by as (2 w a/pi)^2, a tenth of the hole's
    4 (w a)^2"""
    w, X = .01, 6000.
    s = solve_ivp(lambda x, u: [u[1], (1 / (1 + x * x) ** 2 - w * w) * u[0]], (X, -X),
                  [np.exp(1j * w * X), 1j * w * np.exp(1j * w * X)], method="DOP853", rtol=1e-9, atol=1e-11)
    psi, d = s.y[0, -1], s.y[1, -1]
    t = 1 / abs((psi + d / (1j * w)) / 2) ** 2
    law = (2 * w / pi) ** 2 if not mut("throat") else (2 * w) ** 2
    return near(t, law, .05), f"solved over law {t / law:.3f}"


def back(w, kind, l, zmax=70.):
    """5D: (wave thrown back)/(wave sent in) for a complex colour w; r is turned so that w r is real far off."""
    a, b = (l * (l + 1), 0.) if kind == "light" else (l * (l + 2) + .75, -6.75)
    U = lambda r: a / r ** 2 + b / r ** 4                                  # hill over f
    e, u0, u1 = 1e-4, a + b, -2 * a - 4 * b                                # q = 1 + q1 e + q2 e^2 at the face
    q1 = u0 / (2 - 2j * w)
    q2 = (u0 * q1 + u1 + 6 * q1) / (2 * (4 - 2j * w))

    def rhs(t, u, c, d):
        r = c + d * t
        return [u[1] * d, d * (U(r) * u[0] - (2 / r ** 3 - 2j * w) * u[1]) / (1 - r ** -2)]
    kw = dict(method="DOP853", rtol=1e-11, atol=1e-13)
    s = solve_ivp(rhs, (0, 1), [1 + q1 * e + q2 * e * e, q1 + 2 * q2 * e], args=(1 + e, 1 - e), **kw)
    turn, T = np.exp(-1j * np.angle(w)), zmax / abs(w)
    s = solve_ivp(rhs, (0, T), s.y[:, -1], args=(2., turn), **kw)
    r = 2 + turn * T
    x = r + .5 * np.log((r - 1) / (r + 1))
    ex = np.exp(-1j * w * x)
    psi, d = ex * s.y[0, -1], ex * ((1 - r ** -2) * s.y[1, -1] - 1j * w * s.y[0, -1])
    nu, z = (l + .5 if kind == "light" else l + 1.), w * x
    pre = np.sqrt(pi * z / 2)
    h1, h2 = pre * hankel1(nu, z), pre * hankel2(nu, z)
    d1, d2 = w * (pre * h1vp(nu, z) + h1 / (2 * z)), w * (pre * h2vp(nu, z) + h2 / (2 * z))
    return (psi * d2 - d * h2) / (h1 * d - d1 * psi)


def W4():
    """Shaped waves in 5D: gravity's printed one, r w = 1.89632443230 i, comes out of a face whole while it grows; light
    has none (by us: growing up to e^1.2 a clock, any pitch up to 2.2, sent in; without pitch up to 2.6, coming out)"""
    k = 1.89632443230 if not mut("shaped") else 1.8
    z = abs(back(-1j * k, "gravity", 2))                 # out of the face with +i k is into it with -i k
    a, b, c, d = -2.2, 2.2, .1, 1.2
    p = np.concatenate([np.linspace(a, b, 60) + 1j * c, b + 1j * np.linspace(c, d, 15), np.linspace(b, a, 60) + 1j * d,
                        a + 1j * np.linspace(d, c, 15)])
    v = np.array([back(q, "light", 1) for q in p])
    turn = np.angle(v[1:] / v[:-1])
    low = min(abs(back(-1j * q, "light", 1)) for q in np.arange(.15, 2.61, .07))
    ok = z < 1e-3 and abs(turn.sum()) < .5 and abs(turn).max() < 1.5 and low > .3
    return ok, (f"gravity's: {z:.0e} thrown back; light: {round(turn.sum() / (2 * pi))} in the box, at least {low:.2f} "
                f"thrown back")


# ---------------------------------------------------------------- bits on one track
def H(p, s):
    return 0. if p <= 0 or (s < 0 and p >= 1) else (1 + p) * log(1 + p) - p * log(p) if s > 0 else \
        -p * log(p) - (1 - p) * log(1 - p)


def C1():
    """One track, one way: bits/s = sqrt(pi P/(3 hbar))/ln 2 for light; one massless fermion kind with its antiparticle
    the same; without the antiparticle 1/sqrt 2 of it (Pendry; Blencowe, Vitelli)"""
    be = lambda x: 1 / np.expm1(x)
    fd = lambda x: 1 / (np.exp(x) + 1)
    P1, S1_ = [quad(g, 1e-12, 60)[0] / (2 * pi) for g in (lambda x: x * be(x), lambda x: H(be(x), 1))]
    P2, S2 = [quad(g, 0, 60)[0] / (2 * pi) for g in (lambda x: x * fd(x), lambda x: H(fd(x), -1))]
    b, one, both = S1_ ** 2 / P1, S2 ** 2 / P2, (2 * S2) ** 2 / (2 * P2)
    want = pi / 3 if not mut("track") else pi / 6
    ok = near(b, want, 1e-6) and near(both, want, 1e-6) and near(one, want / 2, 1e-6)
    k = sqrt(pi / (3 * HBAR)) / log(2)
    ok &= near(pi / log(2) * sqrt(2 / (3 * 2 * pi * HBAR)), k, 1e-9)       # Blencowe-Vitelli eq. 19, h = 2 pi hbar
    return ok, f"{k:.3e} bits a second at 1 W; N like tracks sharing the power: sqrt(N) times"


def C2():
    """By us: a track that loses a share 1 - g of every wave still carries sqrt(g) of the bits (power sent held)"""
    def cap(g, lam):
        n = lambda w: 1 / np.expm1(lam * w / g) / g
        top = 50 * g / lam
        w = np.exp(np.linspace(log(1e-9), log(top), 200001))
        i = np.trapezoid([H(g * m, 1) * v for m, v in zip(n(w), w)], np.log(w))
        return i / sqrt(np.trapezoid(w * n(w) * w, np.log(w)))
    r = cap(.25, 1.) / cap(1., 1.)
    want = .5 if not mut("loss") else .25
    return near(r, want, 1e-4), f"a quarter through: {r:.4f} of the bits"


# ---------------------------------------------------------------- limits, and the cold hole
def M1():
    """The printed limits on speeds and masses hang together"""
    lag = 1.74 * C / (26 * MPC)
    ph = 4.83e-51 * C * C / QE
    srf = 2.9e-51 * C * C / QE
    if mut("limits"):
        lag *= 2
    gr = .5 * (1.92e-23 / (2 * pi * 100 * HBAR / QE)) ** 2
    nu = .5 * (.45 / 1e10) ** 2
    ok = near(lag, 7e-16, .1) and near(ph, 2.7e-15, .02)
    return ok, (f"gravity faster by at most {lag:.1e}; photon under {ph:.1e} eV (sky), {srf:.1e} eV (laboratory); "
                f"by us: a graviton at its limit lags 1 - v/c = {gr:.0e} at 100 Hz, a neutrino of 0.45 eV and "
                f"10 GeV {nu:.0e}")


def Q1():
    """Cold hole, quantum gap: light needs E_b, gravity's waves 3 E_b, E_b = pi/(S r) (Emparan, Trezzi); it is the cost
    of a first turn of a cold charged hole (by us)"""
    q, lp2 = 1e3, 1.                                     # r = q, S = pi q^2/lp2
    eb = pi / (pi * q * q / lp2 * q)
    j2 = (2., 6.) if not mut("gap") else (1., 4.)        # J(J + 1) for J = 1, 2; cold: M^2 = (J/M)^2 + q^2
    # M^2 = m solves m^2 - q^2 m - J^2 = 0; the cost M - q without cancellation
    cost = []
    for j in j2:
        d = 2 * j / (q * q + sqrt(q ** 4 + 4 * j))       # m - q^2
        cost.append(d / (sqrt(q * q + d) + q))
    ok = near(cost[0], eb, 1e-5) and near(cost[1], 3 * eb, 1e-5)
    return ok, f"cost/E_b {cost[0] / eb:.5f}, {cost[1] / eb:.5f}; at 2.5e28 bits E_b = {pi / 1.73e28:.1e} c/r"


CHECKS = [("H1", H1, ["half", "light"]), ("H2", H2, ["bulk"]), ("H3", H3, ["top"]), ("S1", S1, ["string"]),
          ("L1", L1, ["tracks"]), ("L2", L2, ["zone"]), ("L3", L3, ["count"]), ("L4", L4, ["glow"]),
          ("L5", L5, ["rim"]), ("L6", L6, ["small"]), ("W1", W1, ["flat"]), ("W2", W2, ["twins"]),
          ("W3", W3, ["throat"]), ("W4", W4, ["shaped"]), ("C1", C1, ["track"]), ("C2", C2, ["loss"]),
          ("M1", M1, ["limits"]),
          ("Q1", Q1, ["gap"])]


def main():
    global MUT
    t0, bad = time.time(), 0
    for name, fn, _ in CHECKS:
        ok, msg = fn()
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}  {' '.join(fn.__doc__.split())}\n       {msg}")
    print(f"{len(CHECKS) - bad} of {len(CHECKS)} checks hold")
    if "--selftest" in sys.argv:
        live = 0
        for name, fn, muts in CHECKS:
            for m in muts:
                MUT = m
                ok, _ = fn()
                MUT = None
                live += ok
                print(f"mutant {m:8s} on {name}: {'SURVIVES' if ok else 'caught'}")
        bad += live
        print("selftest", "passed" if not bad else "FAILED")
    print(f"{time.time() - t0:.1f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
