#!/usr/bin/env python3
"""tops_953.py -- one summit to an arrangement, for planes that lean and move, for planes that spin, for uneven skies;
and what a valley costs (item 953).  Own code.  Exact claims are proved by hand on the page or in Tops953.lean and are
only tried here, in numbers or by symbols; sums are sums.

  Leaning and moving   a01 to a06     Spin   s01 to s07     Uneven skies   u01 to u03     Valleys   v01 to v09

python3 tops_953.py [--selftest | --mutants | --words | --lean]      no argument: the numbers of TOPS-953.md
Units inside a check: light's pace 1 and the reach 1, unless metres and seconds are named.
W is one over the depth factor: clocks run at 1/W, gravity is strongest where W is lowest.
"""
import math
import os
import re
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
C, G, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
LP = math.sqrt(HB * G / C**3)
ELL = (0.667e-9, 10.607e-6)                          # an example; the largest that is allowed
RH = (8.5e-18, 2.1e-16)                              # the README's hole, READ in the record
H0 = 67.4e3 / 3.0857e22                              # recalled
YEAR = 3.156e7
SPIN = 7.6e-10                                       # READ, 1502.01593, abstract: turning over growth, 95 in 100
MUT, OUT, CHECKS = "", {}, []


def m(name):
    return MUT == name


def check(broken, text):
    def deco(fn):
        CHECKS.append((fn.__name__, broken, text, fn))
        return fn
    return deco


# ------------------------------------------------------------------------------------------------ tools
def ricci(g, X, pt):
    """Einstein's bend at one spot, from the shape's height, slope and second slope there (numbers)"""
    n = len(X)
    sub = lambda e: float(sp.sympify(e).subs(pt))
    g0, d1, d2 = np.zeros((n, n)), np.zeros((n, n, n)), np.zeros((n, n, n, n))
    for i in range(n):
        for j in range(i, n):
            e = sp.sympify(g[i, j])
            if e == 0:
                continue
            g0[i, j] = g0[j, i] = sub(e)
            for a in range(n):
                da = sp.diff(e, X[a])
                if da == 0:
                    continue
                d1[a, i, j] = d1[a, j, i] = sub(da)
                for b in range(a, n):
                    v = sub(sp.diff(da, X[b]))
                    d2[a, b, i, j] = d2[a, b, j, i] = d2[b, a, i, j] = d2[b, a, j, i] = v
    gi = np.linalg.inv(g0)
    low = 0.5 * (np.einsum("bac->abc", d1) + np.einsum("cab->abc", d1) - d1)      # a below, then b c
    up = np.einsum("ad,dbc->abc", gi, low)
    dlow = 0.5 * (np.einsum("ebac->eabc", d2) + np.einsum("ecab->eabc", d2) - d2)
    dgi = -np.einsum("ab,ebc,cd->ead", gi, d1, gi)
    dup = np.einsum("ead,dbc->eabc", dgi, low) + np.einsum("ad,edbc->eabc", gi, dlow)
    ric = (np.einsum("aabc->bc", dup) - np.einsum("caab->bc", dup)
           + np.einsum("aad,dbc->bc", up, up) - np.einsum("acd,dab->bc", up, up))
    return g0, ric


def light(rng, n=8):
    v = rng.normal(size=n - 1)
    return np.concatenate([[np.linalg.norm(v)], v])


def boost(v):
    """the frame of someone who moves with v (any way)"""
    v = np.asarray(v, float); n = len(v); s = v @ v; gam = 1 / math.sqrt(1 - s)
    B = np.eye(n + 1); B[0, 0] = gam; B[0, 1:] = B[1:, 0] = gam * v
    B[1:, 1:] += (gam - 1) * np.outer(v, v) / s
    return B


def bare(rng, rooms, n=5, one=False):
    """W as the largest of flat pieces: bare sheets, any lean, any drift (time first, then the hidden ways)"""
    g = np.empty((rooms, n))
    for i in range(rooms):
        u = rng.normal(size=n - 1); u /= np.linalg.norm(u)
        t = rng.normal() * 0.4
        g[i, 0], g[i, 1:] = t, u * (math.sqrt(1 + t * t) if one else rng.uniform(0.3, 2))
    return g, rng.normal(size=rooms) * 0.5


def rises(w):
    """how many separate lowest stretches a row of heights has (W lowest = gravity strongest)"""
    d = np.sign(np.round(np.diff(w), 12)); d = d[d != 0]
    return int(np.sum((d[:-1] < 0) & (d[1:] > 0))) + int(d[0] > 0) + int(d[-1] < 0)


# ------------------------------------------------------------------------------------------------ leaning and moving
@check("wrong_ways", "exact, in all eight, everything moving: weight + push along light = (sky's and hidden ways' own "
                     "bend) "
                     "+ 6 x (how W bends along the light) / W; where nothing weighs below nought and those are flat, W "
                     "bends one way only")
def a01():
    X = t, x, y, z, a, b, c, d = sp.symbols("t x y z a b c d")
    W = 2 + t * a / 3 + x * b / 5 + t**2 / 7 + a**2 + b * c / 4 + d**2 - y * z / 6 + x**2 / 9 + c * t * d / 8
    pt = {t: 0.3, x: 0.2, y: -0.4, z: 0.1, a: 0.5, b: -0.3, c: 0.7, d: 0.25}
    ways = 6 if not m("wrong_ways") else 7
    _, R = ricci(sp.diag(-1, *[1] * 7) / W**2, X, pt)
    H = np.array(sp.hessian(W, X).subs(pt).tolist(), float); w0 = float(W.subs(pt))
    rng = np.random.default_rng(1); ok = True
    for _ in range(40):
        k = light(rng)
        ok &= abs(k @ R @ k - ways * (k @ H @ k) / w0) < 1e-9 * max(1, abs(k @ R @ k))
    # with a growing sky the sky's own part is -3 A''/A for light straight across
    A = 1 + t / 2 + t**2
    W2 = 2 + a**2 + b * c / 4 + d**2 + a / 3
    _, R2 = ricci(sp.diag(-1, A**2, A**2, A**2, 1, 1, 1, 1) / W2**2, X, pt)
    v = rng.normal(size=4); v /= np.linalg.norm(v); k = np.concatenate([[1, 0, 0, 0], v])
    H2 = np.array(sp.hessian(W2, X).subs(pt).tolist(), float)
    acc = float((sp.diff(A, t, 2) / A).subs(pt))
    return bool(ok and abs(k @ R2 @ k - (ways * (k @ H2 @ k) / float(W2.subs(pt)) - 3 * acc)) < 1e-9)


@check("one_pulls", "exact (proof on the page): bare sheets, any number, any lean, any drift, through one another or "
                    "ending at seams, hidden ways that run on: at every straight moment of everyone who drifts one top")
def a02():
    rng = np.random.default_rng(2); ok = True
    for trial in range(400):
        g, d = bare(rng, rng.integers(3, 14), one=trial % 2 == 0)
        W = lambda x: (g @ x + d[:, None]).max(0)
        if m("one_pulls"):
            W = lambda x: np.sort(g @ x + d[:, None], axis=0)[-2]          # some sheets pull: not the largest piece
        v = rng.normal(size=4); v *= rng.uniform(0, 0.95) / np.linalg.norm(v)
        B = boost(v)
        p, q = rng.normal(size=4) * 3, rng.normal(size=4)
        s = np.linspace(-6, 6, 241)
        x = B @ np.vstack([np.full(s.size, rng.normal()), p[:, None] + q[:, None] * s])
        ok &= rises(W(x)) == 1
    return bool(ok)


@check("slow_moment", "computed: on a wavy moment two drifting sheets show several rises, on straight ones and along "
                      "every light line one: so the moment matters, and light doesn't care")
def a03():
    y = np.linspace(-3, 3, 6001); v, c = 0.6, 1.0
    W = lambda t, y: 1 + c * abs(y - v * t) + c * abs(y + v * t)
    wave = lambda y: 2.0 + 0.18 * np.sin(5 * y) * (0 if m("slow_moment") else 1)       # slope 0.9: still a moment
    n_wavy = rises(W(wave(y), y))
    rng = np.random.default_rng(3); ok = True
    for _ in range(200):
        t0, y0, s = rng.normal(), rng.normal() * 2, rng.choice([-1, 1])
        ok &= rises(W(t0 + y, y0 + s * y)) == 1
        u = rng.uniform(-0.95, 0.95)
        ok &= rises(W(t0 + u * y, y)) == 1
    OUT["rises on a wavy moment"] = n_wavy
    return bool(ok and n_wavy >= 3)


@check("no_drift", "exact: with one constant, whole planes that run through one another lean by cos = v1 v2 (light 1), "
                   "and somebody sees all four at rest and square")
def a04():
    rng = np.random.default_rng(4); ok = True
    eta = np.diag([-1.0, 1, 1, 1, 1])
    for _ in range(200):
        Q, _ = np.linalg.qr(rng.normal(size=(4, 4)))                 # four sheets square at rest, seen by one who drifts
        v = rng.normal(size=4); v *= rng.uniform(0.1, 0.9) / np.linalg.norm(v)
        K = np.hstack([np.zeros((4, 1)), Q]) @ boost(v)
        size = np.linalg.norm(K[:, 1:], axis=1)
        n = K[:, 1:] / size[:, None]; pace = -K[:, 0] / size
        want = np.outer(pace, pace) if not m("no_drift") else np.zeros((4, 4))
        ok &= np.abs((n @ n.T - want)[np.triu_indices(4, 1)]).max() < 1e-9
        c1, c2 = rng.uniform(0.2, 2, 2)                              # the four rooms round a crossing have one constant
        room = [(s1 * c1 * K[0] + s2 * c2 * K[1]) for s1 in (1, -1) for s2 in (1, -1)]
        bend = [r @ eta @ r for r in room]
        ok &= max(bend) - min(bend) < 1e-9 * max(bend)
        u = np.linalg.svd(K @ eta)[2][-1]                            # and the one who sees all four at rest
        ok &= np.abs(K @ eta @ u).max() < 1e-9 and u @ eta @ u < 0
    return bool(ok)


@check("third_pace", "exact: light sent out from any spot at one moment closes in from where clocks all round run at "
                     "half "
                     "that spot's pace; tried on leaning, moving sheets")
def a05():
    rng = np.random.default_rng(5); ok, seen = True, 0
    for trial in range(300):
        g, d = bare(rng, rng.integers(4, 14))
        p = rng.normal(size=5) * 0.5
        d = d + 1 - (g @ p + d).max() + rng.uniform(0, 1); w0 = (g @ p + d).max()
        for _ in range(60):
            n = rng.normal(size=4); n /= np.linalg.norm(n); k = np.concatenate([[1], n]); r = 10**rng.uniform(-1, 2)
            h = g @ (p + r * k) + d
            w, slope = h.max(), g[h.argmax()] @ k
            opens = 3 / r - 6 * slope / w                          # three hidden ways round, six ways in all
            if w > (2 if not m("third_pace") else 1.2) * w0:
                seen += 1; ok &= opens < 0
    OUT["our summit: light closes in after, s; that far down the depth, m"] = ([l / C for l in ELL],
                                                                              [math.log(2) * l for l in ELL])
    return bool(ok) and seen > 1000


@check("own_front", "exact: a front that is closing can't touch one that is opening from the later side: of two fronts "
                    "that touch, the later one opens at least as fast")
def a06():
    rng = np.random.default_rng(6); ok = True
    for _ in range(300):
        M = rng.normal(size=(6, 6)); P = M @ M.T
        B2 = rng.normal(size=(6, 6)); B2 = B2 + B2.T
        B1 = B2 + P if not m("own_front") else B2 - P              # fronts t = f(x), f1 >= f2, equal at one spot
        ok &= bool(np.trace(B1) >= np.trace(B2))
    r, R = 1.0, 3.0                                                 # flat cones: out of a spot, and into another
    return ok and 2 / r > 0 > -2 / (R - r) and all(abs(a) + abs(R - a) >= R for a in np.linspace(-2, 5, 50))


# ------------------------------------------------------------------------------------------------ spin
@check("counts_push", "exact: at a sheet light closes in at (8 pi G / 2) x its weight there, as told by whoever's "
                      "moment it "
                      "is, less how fast the cut grows: no turning and no flow on the sheet comes in")
def s01():
    rng = np.random.default_rng(7); ok = True
    n = 7; eta = np.diag([-1.0] + [1] * 6)
    for _ in range(300):
        S = rng.normal(size=(n, n)); S = S + S.T                                  # weight, flows, pushes, any
        K = -0.5 * (S - np.trace(eta @ S) / 6 * eta)                              # Israel's rule, like sides, 8 pi G = 1
        v = rng.normal(size=6); v *= rng.uniform(0, 0.95) / np.linalg.norm(v)
        u = boost(v)[:, 0]
        weight = u @ S @ u
        across = np.trace(eta @ K) + u @ K @ u
        ok &= bool(abs(across + 0.5 * weight * (1 if not m("counts_push") else 2)) < 1e-9)
    return ok and abs(u @ (-3 * eta) @ u - 3) < 1e-9              # a bare sheet weighs alike for all who drift along it


def kerr(M=1, a=sp.Rational(3, 5)):
    X = t, r, h, p = sp.symbols("t r h p")
    S, D = r**2 + a**2 * sp.cos(h)**2, r**2 - 2 * M * r + a**2
    A = (r**2 + a**2)**2 - a**2 * D * sp.sin(h)**2
    g = sp.zeros(4)
    g[0, 0] = -(1 - 2 * M * r / S); g[0, 3] = g[3, 0] = -2 * M * a * r * sp.sin(h)**2 / S
    g[1, 1], g[2, 2], g[3, 3] = S / D, S, A * sp.sin(h)**2 / S
    return X, g, sp.sqrt(S * D / A), 2 * M * a * r / A


@check("no_drag", "exact: round a turning hole, for clocks that don't turn, the pace's bend summed over all ways is "
                  "pace x "
                  "(drag squared): drag counts as weight, never as push, so it makes no top")
def s02():
    X, g, N, om = kerr(); t, r, h, p = X
    grr, ghh, gpp = g[1, 1], g[2, 2], g[3, 3]
    root = sp.sqrt(grr * ghh * gpp)
    lap = (sp.diff(root * sp.diff(N, r) / grr, r) + sp.diff(root * sp.diff(N, h) / ghh, h)) / root
    K2 = 2 * ((gpp * sp.diff(om, r) / (2 * N))**2 / (grr * gpp) + (gpp * sp.diff(om, h) / (2 * N))**2 / (ghh * gpp))
    ok = True
    for rr, hh in ((2.5, 0.9), (4.0, 1.3), (9.0, 0.4)):
        pt = {r: rr, h: hh}
        l, k = float(lap.subs(pt)), float((N * K2).subs(pt))
        ok &= abs(l - (k if not m("no_drag") else 0)) < 1e-9 and k > 0
    return bool(ok)


@check("spin_weighs", "exact: for clocks that turn along, spin counts as a push, minus twice the turning squared; "
                      "tried in "
                      "a flat space and round a turning hole; so they can have a top with no plane there")
def s03():
    ok = True
    for flat in (True, False):
        X, g, _, _ = kerr() if not flat else kerr(0, 0)
        t, r, h, p = X
        Om = sp.Rational(1, 20)
        N2 = -(g[0, 0] + 2 * Om * g[0, 3] + Om**2 * g[3, 3])
        det = sp.sqrt(g[1, 1] * g[2, 2] * (g[0, 3]**2 - g[0, 0] * g[3, 3]))
        ln = sp.log(N2) / 2
        div = (sp.diff(det * sp.diff(ln, r) / g[1, 1], r) + sp.diff(det * sp.diff(ln, h) / g[2, 2], h)) / det
        at, ap = (g[0, 0] + Om * g[0, 3]) / N2, (g[0, 3] + Om * g[3, 3]) / N2
        pt = {r: 5.0, h: 1.1}
        f = lambda e: float(sp.sympify(e).subs(pt))
        gi = np.linalg.inv(np.array([[f(g[0, 0]), f(g[0, 3])], [f(g[0, 3]), f(g[3, 3])]]))
        curl = 0.0
        for q, gq in ((r, g[1, 1]), (h, g[2, 2])):
            c = np.array([f(sp.diff(at, q)), f(sp.diff(ap, q))]); curl += c @ gi @ c / f(gq)
        w2 = f(N2) * curl / 4                                         # the turning squared
        ok &= abs(f(div) - (-2 if not m("spin_weighs") else 2) * w2) < 1e-10 and w2 > 0
    return bool(ok)


@check("still_ring", "computed: the one level ring: clocks that turn with a heavy body are fastest at 42,164 km from "
                     "the "
                     "Earth's middle, along the way out, and slowest there across it: a pass and no top")
def s04():
    GM, day = 3.986004e14, 86164.0905
    Om = 2 * math.pi / day * (1 if not m("still_ring") else 2)
    r = (GM / Om**2)**(1 / 3)
    phi = lambda R, z: -GM / math.hypot(R, z) - 0.5 * Om**2 * R * R
    e = 1e4
    out = phi(r + e, 0) + phi(r - e, 0) - 2 * phi(r, 0); up = phi(r, e) + phi(r, -e) - 2 * phi(r, 0)
    OUT["the Earth's level ring, km"] = r / 1e3
    return out < 0 < up and abs(r / 1e3 - 42164) < 2


@check("arm_through", "exact, by the sheet's own law, its gravity left out: no sheet can turn steadily about a "
                      "crossing in "
                      "hidden ways, whatever it weighs out there: from the middle it has to be straight, and past c "
                      "over "
                      "the turning it would outrun light")
def s05():
    # (r x')^2 (w^2 r^2 - j^2) = j^2 (1 - r^2 O^2): x the sheet's angle, w its weight at r, j the turning force handed on
    rng = np.random.default_rng(8); ok = True
    for _ in range(300):
        O, j, p = rng.uniform(0.1, 3), 10**rng.uniform(-3, 1), rng.uniform(0, 7)
        r = np.geomspace(1e-9, 0.999 / O, 4000); w = (1 + r)**-p
        top, low = j**2 * (1 - r**2 * O**2), w**2 * r**2 - j**2 * (1 if not m("arm_through") else -1)
        # so no real angle near the middle unless j is nought
        ok &= bool((low[:50] < 0).all() and (top > 0).all())
    return ok and 1 - 1.01**2 < 0


@check("keeps_turn", "exact for small tilts: a plane given a twist within a length L swings back to its old line L/c "
                     "later")
def s06():
    L, Om = 1.0, 0.3

    def vel(x):
        return Om * x * ((abs(x) < L) if not m("keeps_turn") else 1)

    def y(x, t):
        s = np.linspace(x - t, x + t, 20001)
        return 0.5 * np.trapezoid(vel(s), s)
    early = y(0.05, 0.5) / 0.05; late = max(abs(y(x, 1.2)) for x in np.linspace(-0.15, 0.15, 7))
    return bool(abs(early - Om * 0.5) < 1e-3 and late < 1e-4)


@check("spun_up", "exact: outside a turning hole of the bulk (five ways, both spins alike) the mean metre across light "
                  "bends inward only; and our sky's own turning, by its measured limit")
def s07():
    r, q = sp.symbols("r q", positive=True)
    V = r * sp.sqrt(r**4 + q); pace = sp.sqrt(r**4 + q) / r**2
    A = V**sp.Rational(1, 3)
    two = sp.simplify(pace * sp.diff(pace * sp.diff(A, r), r) / A)
    ok = all(float(two.subs({r: a, q: b})) < 0 for a in (0.5, 1, 2, 10) for b in (0.01, 1, 5))
    OUT["mean metre's bend round a turning hole"] = sp.factor(two)
    w = SPIN * H0
    OUT["our sky's turning at most: rad/s; years for one turn; its rim over our sky's reach"] = (
        w, 2 * math.pi / w / YEAR, 1 / SPIN)
    OUT["twice the turning squared over the depth's bend 7/l^2"] = [2 * (w * l / C)**2 / 7 for l in ELL]
    if m("spun_up"):
        return float(two.subs({r: 1, q: 1})) > 0
    return ok and sp.simplify(two.subs(q, 0)) == 0


# ------------------------------------------------------------------------------------------------ uneven skies
@check("ripple_counts", "exact: both sides of a cut that doesn't grow close in together by the weight there; so where "
                        "light "
                        "closes in both ways a sheet stands that weighs, and a ripple in an empty stretch is no summit")
def u01():
    rng = np.random.default_rng(9); ok = True
    for _ in range(500):
        k, grow, weight = rng.normal(), 0.0, rng.choice([0.0, rng.exponential()])
        one, two = grow + k - weight / 2, grow - k - weight / 2
        if m("ripple_counts"):
            two = grow + k
        ok &= not (one < 0 and two < 0) or weight > 0
    return bool(ok)


@check("lumps_pull_down", "computed: on our plane light closes in at 6/l a metre; our sky's growth is 2e-36; 4e-32 of "
                          "that, "
                          "the quickest thing we know outside a face, holes of 2.6 Suns, 3e-14; 5e-10")
def u02():
    grow = [H0 * l / (2 * C) for l in ELL]
    rs = 2 * G * 2.6 * 1.989e30 / C**2
    fast = [l / (3 * rs) if not m("lumps_pull_down") else 1.0 for l in ELL]
    more = [4 * math.pi * G * 2.3e17 * l**2 / (3 * C**2) for l in ELL]       # what weighs there makes it close in faster
    OUT["growth over closing; quickest hole over closing; nuclear matter's own part"] = (grow, fast, more)
    return max(grow) < 1e-31 and max(fast) < 1e-9 and max(more) < 1e-18


@check("flat_sky_only", "exact: any empty sky, with holes that turn and waves in it, goes under the same W: tried "
                        "with a "
                        "turning hole's sky and the four hidden ways")
def u03():
    X4, g4, _, _ = kerr(); t, r, h, p = X4
    a, b, c, d = sp.symbols("a b c d")
    X = (*X4, a, b, c, d); ks = (0.7, 1.1, 1.1, 1.1)
    W = 1 + sum(k * y for k, y in zip(ks, (a, b, c, d)))                      # one room between the four sheets
    g = sp.zeros(8); g[:4, :4] = g4
    for i in range(4, 8):
        g[i, i] = 1
    if m("flat_sky_only"):
        g[1, 1] = g[1, 1] * (1 + r / 50)
    g0, R = ricci(g / W**2, X, {t: 0.0, r: 6.0, h: 1.0, p: 0.0, a: 0.4, b: 0.2, c: 0.3, d: 0.1})
    bend = 7 * sum(k * k for k in ks)
    return bool(np.abs(R + bend * g0).max() < 1e-7 * np.abs(bend * g0).max())


# ------------------------------------------------------------------------------------------------ valleys
@check("no_fall", "exact: two tops with a valley between, in closed skies that fall back: light that leaves the first "
                  "while it is a summit arrives when the second falls in at least as fast as its slope, at any distance")
def v01():
    ok = True; rng = np.random.default_rng(10); worst = 9.0; n = 0
    for _ in range(4000):
        y0 = 10**rng.uniform(-2, 1); g = 2 * math.atan(math.tanh(y0 / 2))
        t1 = rng.uniform(0.01, math.pi - 0.01)
        t2 = t1 + (2 * g if not m("no_fall") else 0)
        if 1 / math.tan(t1) - math.sinh(y0) >= 0 or t2 >= math.pi:          # no summit yet, or the sky has ended
            continue
        arrives = 1 / math.tan(t2) + math.sinh(y0); n += 1
        worst = min(worst, -arrives / math.cosh(y0)); ok &= arrives <= 1e-9 * math.cosh(y0)
    OUT["how near a second top came to being a summit when light arrived; tries"] = (worst, n)
    return bool(ok) and n > 500


@check("walls_shut", "exact: where skies that fall back have no end, the far ends of the two planes touch: light "
                     "needs less "
                     "and less time across, the farther out")
def v02():
    cross = 4 * math.atan(math.tanh(0.5))
    far = lambda out: cross / math.cosh(out if not m("walls_shut") else 0)
    return far(0) > 1 and far(20) < 1e-7


@check("heavy_trembling", "estimate: the least trembling between two like planes could carry a valley only if they lay "
                          "within 7e-23; 9e-21 m of one another")
def v03():
    one = lambda n: math.gamma(n / 2) * float(sp.zeta(n)) / (4 * math.pi)**(n / 2)   # a kind's weight between plates
    if abs(one(4) - math.pi**2 / 1440) > 1e-12:
        return False
    A = 5 * one(5)                                                      # gravity's five kinds, five dimensions
    d = [(8 * math.pi * 5 * A * LP**2 * l * l / 6)**0.25 for l in ELL]   # weight + push across: -5 A hbar c/d^5
    if m("heavy_trembling"):
        d = [x * 1e6 for x in d]
    OUT["planes near enough for trembling to carry a valley, m; the hole over that"] = (d, [r / x for r, x in zip(RH,
        d)])
    return 5e-23 < d[0] < 9e-23 and 7e-21 < d[1] < 1.2e-20 and min(r / x for r, x in zip(RH, d)) > 1e4


@check("two_sided", "exact: an endless crowd of planes in one arrangement, hidden ways that run on: one top, no lowest "
                    "place between any two, all others on its slope")
def v04():
    rng = np.random.default_rng(11); ok = True
    for _ in range(300):
        n = rng.integers(6,
            200); s = np.sort(rng.normal(size=n) * 5); c = rng.exponential(size=n) * 10**rng.uniform(-2, 0, n)
        if m("two_sided"):
            c[n // 3: 2 * n // 3] *= -1
        y = np.sort(np.concatenate([s, np.linspace(-20, 20, 801)]))
        W = 1 + (c[:, None] * abs(y - s[:, None])).sum(0)
        ok &= rises(W) == 1
    return bool(ok)


@check("level_strip", "exact: two like planes with a level strip between: light that leaves inward keeps its size, so "
                      "they "
                      "are one summit with two planes on it, and the law doesn't part them")
def v05():
    k, push = 1.0, 1.0 if not m("level_strip") else 2.0                  # outward it closes at k; both sides: the push
    outer = -k; inner = -push - outer
    return abs(inner) < 1e-12 and outer < 0


@check("ours_alone", "exact: along light the bends of the six metres across it add up to minus (weight + push): so "
                     "ours turn "
                     "up again only if the others close in as hard; tried where a hidden way closes at one spot")
def v06():
    r, q, E = sp.symbols("r q E", positive=True)
    f = 1 - q / r**4                                                    # empty bulk that ends at r^4 = q; five ways
    pace = E * sp.sqrt(f)
    bend = lambda M: sp.simplify(pace * sp.diff(pace * sp.diff(M, r), r) / M)
    ours, hidden = bend(r), bend(r * sp.sqrt(f))
    total = 2 * ours + hidden if not m("ours_alone") else 2 * ours
    return sp.simplify(total) == 0 and bool(ours.subs({r: 2, q: 1, E: 1}) > 0)


BALL = {}


def ball(stretch=1.0, d=0.25, k=(0.1, 1.0, 1.0, 1.0)):
    """the closed, round hidden space of our partner's draft (its B.9, B.31), built again: lengths in a wall's reach"""
    key = (stretch, d, k)
    if key in BALL:
        return BALL[key]
    CC = 1 / (math.sqrt(1 + d * d) + 3 * d); b = CC * (1 + 4 * d * d) / d
    L = stretch / (2 * max(k) * math.sqrt(b))
    E = lambda t: np.where(t > 0, np.exp(-1 / np.where(t > 0, t, 1)), 0.0)
    P = lambda t: E(t) / (E(t) + E(1 - t))
    rho = np.linspace(0, 2 * L, 40001); step = rho[1] - rho[0]
    s1 = 1 - 2 * P(rho / L - 0.5)
    s = np.concatenate([[0], np.cumsum((s1[1:] + s1[:-1]) / 2)]) * step
    s2 = np.gradient(s1, step)

    def F(u):
        q = [np.sqrt(d * d + d * d * (u * u).sum(0) + u[i]**2) for i in range(4)]
        return 1 + CC * sum(x - d for x in q)
    BALL[key] = (L, rho, step, s, s1, s2, F, np.array(k), b)
    return BALL[key]


def along(shape, n):
    """down one line from pole to pole: W, weight + push along light, light's mean metre, all six bends"""
    L, rho, step, s, s1, s2, F, k, _ = shape
    W = F((k * n)[:, None] * s[None, :])
    W2 = np.gradient(np.gradient(W, step), step)
    mid = slice(200, -200)
    null = -3 * s2[mid] / s[mid] + 6 * W2[mid] / W[mid]
    return W, null, np.sqrt(np.abs(s)) / W


@check("belt_free", "exact and computed: a closed, round hidden space with a copy of our crossing at each pole has "
                    "two tops "
                    "and a valley at its belt with nothing below nought; the hidden ways' own closing pays, and light "
                    "from a pole goes on opening till the belt: tops, but no summits by light's law")
def v07():
    shape = ball(); L, rho, step, s, *_ = shape
    rng = np.random.default_rng(12); ok = True; low, high, worst = 9.0, 0.0, 9.0
    dirs = [np.eye(4)[i] for i in range(4)] + [v / np.linalg.norm(v) for v in rng.normal(size=(40, 4))]
    half = len(rho) // 2
    for n in dirs:
        W, null, A = along(shape, n)
        if m("belt_free"):
            null = null - 6 * 1.0
        ok &= rises(W) == 2 and abs(W[0] - 1) < 1e-9 and abs(W[-1] - 1) < 1e-3       # lowest W at both poles
        ok &= null.min() > -1e-6 * abs(null).max()
        ok &= bool(np.all(np.diff(A[: half - 5]) > 0))                                # opening all the way to the belt
        low, high = min(low, W[half]), max(high, W[half]); worst = min(worst, null.min())
    OUT["the draft's ball: pole to belt over a wall's reach; W at the belt, least and most"] = (L, low, high)
    return bool(ok)


@check("grows_free", "computed and exact: opposite a copy of our crossing the ball has to close before clocks have "
                     "fallen to "
                     "half their pace on any way out: made larger the same build goes below nought")
def v08():
    n = np.array([0, 1.0, 0, 0]); size, last = 1.0, None
    for size in np.arange(1, 9, 0.1):
        shape = ball(stretch=float(size))
        W, null, _ = along(shape, n)
        if null.min() < -1e-3 * abs(null).max():
            break
        last = (size, shape[0], W.max())
    OUT["the largest such ball: times the draft's; pole to belt over a wall's reach; W at the belt"] = last
    # by the exact step: opening to the belt, W bent upward in the flat core: rho W' <= W/2 and W - 1 <= rho W' give W
    # <= 2
    top = max(w for w in np.linspace(1, 5, 4001) if w - 1 <= w / 2 + 1e-12) if not m("grows_free") else 5
    return last is not None and 1 < last[0] < 8 and abs(top - 2) < 2e-3


@check("steeper_rooms", "exact: with one constant every straight way from the top leads down for good, without end by "
                        "the "
                        "ruler, whatever the crowd; a growing sky has it so by straight moments, and by its own "
                        "moments a "
                        "foot, which light from here never reaches by our clocks")
def v09():
    rng = np.random.default_rng(13); ok = True; r = np.geomspace(1e-3, 1e8, 6000)
    for _ in range(200):
        n = rng.integers(8, 60); g = rng.normal(size=(n, 4)); g /= np.linalg.norm(g, axis=1)[:, None]
        g = np.vstack([g, -g]); d = -rng.exponential(size=2 * n) * 3; d[0] = d[n] = 0            # rooms of one steepness
        way = rng.normal(size=4); way /= np.linalg.norm(way)
        h = 1 + (g @ way)[:, None] * r + d[:, None]
        W = np.maximum(h.max(0), 1.0)                                                      # the top's own level room
        if m("steeper_rooms"):
            W = W + r**1.5
        length = np.trapezoid(1 / W * r, np.log(r))
        ok &= bool((np.diff(W) >= -1e-9).all()) and length > 0.9 * math.log(1 + r[-1])
    pace = [H0 * math.sqrt(0.685) * l / C for l in ELL]
    foot = [math.asinh(1 / p) for p in pace]
    # a bare growing sky (five ways, metres and clocks over z): along T = const the ruler gives ln z, without end; along
    # the sky's own moments, T^2 - z^2 = const, from the plane at angle x0 on, it gives ln coth(x0/2), which ends
    x0 = 0.01; x = np.linspace(x0, 60, 2000001)
    own = np.trapezoid(1 / np.sinh(x), x); ends = math.log(1 / math.tanh(x0 / 2))
    ok &= abs(own - ends) < 1e-2 and math.log(1e30) > 10 * ends and abs(ends - math.asinh(1 / math.sinh(x0))) < 1e-9
    OUT["a growing sky's foot by its own moments: in l; m"] = (foot, [f * l for f, l in zip(foot, ELL)])
    return bool(ok) and 81 < foot[0] < 83 and 72 < foot[1] < 74


# ------------------------------------------------------------------------------------------------ the words
def fmt(v):
    return re.sub(r"e([-+])0?(\d)", lambda q: "e" + ("-" if q[1] == "-" else "") + q[2], "%.0e" % v)


def words():
    run(); bad = []; o = dict(OUT)
    page = open(os.path.join(D68, "TOPS-953.md"), encoding="utf-8").read()
    lines = page.rstrip("\n").split("\n"); flat = re.sub(r"\s+", " ", page)
    if len(lines) > 125:
        bad.append("lines %d" % len(lines))
    bad += ["wide: line %d (%d)" % (i + 1, len(x)) for i,
        x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    tail = flat[flat.index("**For M, in plain words.**") + 26:]
    if len(tail.split()) > 160:
        bad.append("for M: %d words" % len(tail.split()))
    k = o["our sky's turning at most: rad/s; years for one turn; its rim over our sky's reach"]
    s = o["our summit: light closes in after, s; that far down the depth, m"]
    q = o["growth over closing; quickest hole over closing; nuclear matter's own part"]
    d = o["planes near enough for trembling to carry a valley, m; the hole over that"]
    w = o["twice the turning squared over the depth's bend 7/l^2"]
    b = o["the draft's ball: pole to belt over a wall's reach; W at the belt, least and most"]
    big = o["the largest such ball: times the draft's; pole to belt over a wall's reach; W at the belt"]
    pair = lambda p: "%s; %s" % (fmt(p[0]), fmt(p[1]))
    for txt in (fmt(k[1]), fmt(k[2]), pair(s[0]), pair(q[0]), pair(q[1]), pair(q[2]), pair(d[0]), pair(w),
                "%.2f nm; %.1f µm" % (s[1][0] * 1e9, s[1][1] * 1e6),
                    "{:,.0f} km".format(o["the Earth's level ring, km"]),
                "%.2f of a wall's reach" % b[0], "%.0f; %.0f ℓ" % tuple(o["a growing sky's foot by its own moments: "
                    "in l; m"][0]), "%.0f in 100" % (100 * (1 - 1 / b[2])), "at most %.1f in this build" % big[1]):
        if txt not in flat:
            bad.append("not on the page: " + txt)
    own = re.sub(r"«.*?»", "", flat)
    for x in ("still bulk", "bulk at rest", "static bulk", "quiet bulk", "motionless", "dial", "brought near"):
        if x in own:
            bad.append("word: " + x)
    n = 0
    for x in lines:                                                          # old sentences stand once
        hit = re.match(r"\| \*\*In `([^`]+)`:\*\* \|", x)
        if hit:
            text = open(os.path.join(D68, hit[1]), encoding="utf-8").read()
            for old in re.findall(r"«([^»]*)» → «", x):
                n += 1
                if text.count(old) != 1:
                    bad.append("%s holds %d times: %s" % (hit[1], text.count(old), old[:70]))
    rows = [r.split("\t") for r in open(os.path.join(D68, "TOPS-953.tsv"),
        encoding="utf-8").read().rstrip("\n").split("\n")]
    if len({len(r) for r in rows}) != 1:
        bad.append("the table's rows are not alike: %s" % sorted({len(r) for r in rows}))
    names = {c[0] for c in CHECKS}
    lean = open(os.path.join(HERE, "Tops953.lean"), encoding="utf-8").read()
    for place, text in [("page", page)] + [("table", r[-1]) for r in rows[1:]]:
        bad += ["%s: no such check: %s" % (place, c) for c in re.findall(r"\b[asuv]0\d\b", text) if c not in names]
        bad += ["%s: no such theorem: %s" % (place, c) for c in re.findall(r"Lean `(\w+)`",
            text) if "theorem " + c not in lean]
    val = open(os.path.join(D68, "VALLEYS-953.md"), encoding="utf-8").read()
    count = len(re.sub(r"[#*_]", " ", val).split())
    if count > 220:
        bad.append("VALLEYS.md: %d words" % count)
    svg = open(os.path.join(D68, "VALLEYS-953.svg"), encoding="utf-8").read()
    box = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg)[1].split()]
    if box[2] != 360 or box[3] > 300:
        bad.append("picture's size %s" % box)
    sizes = [float(v) for v in re.findall(r"font-size[:=]\s*\"?([\d.]+)", svg)]
    if not sizes or min(sizes) < 13.5:
        bad.append("picture's letters %s" % sizes)
    if re.search(r'\b(fill|stroke|color)="(?!none|currentColor)[^"]*"',
        svg) or "style=" in svg or re.search("#[0-9a-fA-F]{3}", svg):
        bad.append("a fixed colour in the picture")
    print("%d old sentences, %d lines, for M %d words, valleys %d words, %d rows" % (
        n, len(lines), len(tail.split()), count, len(rows) - 1))
    print("\n".join(bad) if bad else "all right")
    return not bad


# ------------------------------------------------------------------------------------------------ Lean, whole and broken
BROKEN = [("(fun x => max (f x) (g x))", "(fun x => min (f x) (g x))"), ("2 * W (add a b) ≤", "2 * W (add a b) + 1 ≤"),
          (": W (add a b) ≤ W (add a a)", ": W (add a b) < W (add a a)"), ("(touch : mid2 ≤ mid1)", "(touch : mid1 ≤ "
              "mid2)"),
          ("(half : 2 * W0 < W)", "(half : W0 < W)"), ("(steady : 0 ≤ grow)", "(steady : grow ≤ 0)"),
          ("(drags : drag ≠ 0)", "(drags : drag = drag)"), ("(near : low < 0)", "(near : 0 < low)"),
          ("(nought : 0 ≤ weighs) : others", "(nought : weighs ≤ 0) : others"),
          ("weighs < 0 ∨ others < 0 := by", "weighs < 0 := by"), ("(opens : 2 * rise ≤ W)", "(opens : rise ≤ W)"),
          ("(nn : s - 2 * p - 2 * q + 2 * m = k)", "(nn : s = s)"), ("(top : W 0 ≤ W 1)", "(top : W 1 ≤ W 0)")]


def lean():
    import subprocess
    import tempfile
    src = open(os.path.join(HERE, "Tops953.lean"), encoding="utf-8").read()

    def goes(text):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=HERE, encoding="utf-8") as f:
            f.write(text); f.flush()
            r = subprocess.run(["/root/sci/bin/lean/lean", f.name], capture_output=True, text=True, check=False)
        return r.returncode == 0 and "sorry" not in r.stdout
    whole = goes(src); refused = 0
    for old, new in BROKEN:
        if src.count(old) < 1:
            print("no such place:", old); continue
        refused += not goes(src.replace(old, new, 1))
    print("whole: %s; %d of %d broken copies refused" % ("through" if whole else "REFUSED", refused, len(BROKEN)))
    return whole and refused == len(BROKEN)


# ------------------------------------------------------------------------------------------------ runs
def run(mut=""):
    global MUT
    MUT = mut; OUT.clear(); res = []
    for name, broken, text, fn in CHECKS:
        if mut and broken != mut:
            continue
        try:
            res.append((name, bool(fn()), text, ""))
        except Exception as e:                                                         # noqa: BLE001
            res.append((name, False, text, "%s: %s" % (type(e).__name__, e)))
    MUT = ""
    return res


def selftest():
    res = run()
    for n, ok, t, e in res:
        print("%s %s  %s %s" % ("ok  " if ok else "FAIL", n, t if not ok else t[:130], e))
    print("%d of %d" % (sum(r[1] for r in res), len(res)))
    return all(r[1] for r in res)


def mutants():
    caught = 0
    for name, broken, _t, _f in CHECKS:
        r = run(broken)[0]; bad = not r[1] and not r[3]
        caught += bad
        print("%s %-16s %s" % (name, broken, "caught" if bad else "MISSED " + r[3]))
    print("%d of %d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    if "--words" in sys.argv:
        sys.exit(0 if words() else 1)
    if "--lean" in sys.argv:
        sys.exit(0 if lean() else 1)
    run()
    for key, v in OUT.items():
        print(key, ":", v)
