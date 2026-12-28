#!/usr/bin/env python3
"""check_flux_839.py -- second reader of FLUX-839 (839, 840): own code, nothing taken from flux_839.py.

exact    : k1 the depth's law by brute force, and where it stops holding.  k2 sound stuff that dies out can only weaken
           gravity.  k4 638's shape with a bent sky: H^2 = (sum of the sheets' bends squared) - K8.  k6 how our push has
           to keep step.  k7 659's law with 729's number can't take up a wall's change.  k13 two laws that would.
           k14 like sides from one constant.
computed : k3 row 1 (integrated outward, no closed form).  k5 row 3.  k8 falls from rest.  k9 the lightest wave on a
           plane whose push stayed behind.  k10 the bubble, and how B goes under 729's own steps.
estimate : k11 the way back and the horizons' areas.  k12 the flicker against our plane's thickness.
READ     : LAW-729 (law, ceiling 9), HEAVY-659 (V, sigma, M^4 = g sigma/2), SIGMA-638 (a = 1.5 to 6 l5).
recalled : a sky's hidden bits = its horizon's area/4; jumps both ways above nought (Lee and Weinberg 1987).
assumed  : thin sheets, right angles, the sky's H0 = 67.4 and dark share 0.685, an age of 13.8e9 years.

python3 check_flux_839.py [--selftest | --mutants]      no argument: the numbers of CHECK-FLUX-839.md
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize, minimize_scalar

LP, C, G, HB = 1.616255e-35, 2.99792458e8, 6.6743e-11, 1.054571817e-34
ELL = (0.667e-9, 10.607e-6)
YEAR, H = 3.15576e7, 67.4e3 / 3.0857e22 * math.sqrt(0.685)
AGE = 13.8e9 * YEAR
BAD = ""


def bad(name):
    return BAD == name


def l5(e):
    return (LP * LP * e) ** (1 / 3)


# ---- Einstein's tensor by brute force ---------------------------------------------------------------------------------
def ricci(g, X):
    n, gi = len(X), g.inv()
    Ga = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sum(
        sp.diff(Ga[a][b][c], X[a]) - sp.diff(Ga[a][b][a], X[c])
        + sum(Ga[a][a][d] * Ga[d][b][c] - Ga[a][c][d] * Ga[d][b][a] for d in range(n)) for a in range(n)))


def k1():
    """G_yy = 6 A'^2 for a flat sky alike for every mover; - 6 H^2/e^(2A) for a bent one; two bends mix if time and
    length fade apart (lines straight down the depth)."""
    t, x, u, v, y, h = sp.symbols("t x u v y h", real=True)
    X, A, N = (t, x, u, v, y), sp.Function("A")(y), sp.Function("N")(y)

    def gyy(g):
        R = ricci(g, X)
        return sp.simplify(R[4, 4] - g[4, 4] * sum(g.inv()[i, i] * R[i, i] for i in range(5)) / 2)
    e, a1 = sp.exp(2 * A), sp.diff(A, y)
    s = sp.exp(2 * h * t)
    flat = gyy(sp.diag(-e, e, e, e, 1))
    sky = gyy(sp.diag(-e, e * s, e * s, e * s, 1))
    two = gyy(sp.diag(-sp.exp(2 * N), e, e, e, 1))
    six = 6 if not bad("five") else 5
    return (sp.simplify(flat - six * a1 ** 2) == 0 and sp.simplify(sky - 6 * a1 ** 2 + 6 * h ** 2 / e) == 0
            and sp.simplify(two - 3 * a1 ** 2 - 3 * a1 * sp.diff(N, y)) == 0)


def room5(ap, y):
    """2 * integral of e^(2A), from the bend ap(y); 1 for ours."""
    dy = np.diff(y)
    A = np.concatenate(([0], np.cumsum((ap[1:] + ap[:-1]) / 2 * dy)))
    w = np.exp(2 * A)
    return float(((w[1:] + w[:-1]) * dy).sum())


def k2():
    """Null energy >= 0 is A'' <= 0.  Then the push across the depth, 6 A'^2 - 6, never falls going down; if it dies out
    it was never above nought, and G <= ours.  A made-up bump of push that dies out breaks null energy."""
    rng, y = np.random.default_rng(5), np.linspace(0, 25, 25001)
    ok = True
    for _ in range(60):
        c, m, w = rng.uniform(0.05, 0.9), rng.uniform(0, 3), rng.uniform(0.2, 2)
        step = (1 + np.tanh((y - m) / w)) / 2
        ap = -(1 - c * (1 - step))                      # A' falls to -1 from above: sound at every depth
        if bad("unsound"):
            ap = -(1 + c * (1 - step))
        ok &= np.all(np.diff(ap) <= 1e-12) and 1 / room5(ap, y) <= 1 + 1e-6
        bump = -np.sqrt(1 + c * np.exp(-((y - m) / w) ** 2))
        ok &= 1 / room5(bump, y) > 1 and np.max(np.diff(bump)) > 1e-6
    return bool(ok)


def slope(s, d=4):
    """Row 1 without its closed form (d = 4 the depth, d = 7 one wall by itself): gravity over ours, the depth of the
    bare edge, and what the edge itself has to push."""
    def rhs(y, v):                                      # A, A', k phi'^2, room
        A, p, f, _ = v
        return [p, -f / (d - 1), -2 * d * p * f, (d - 2) * math.exp((d - 2) * A)]
    k = d * (d - 1) * s * s
    end = lambda y, v: v[0] + 36 / d
    end.terminal = True
    r = solve_ivp(rhs, (0, 60), [0, -math.sqrt(1 + s * s), k, 0], events=end, rtol=1e-11, atol=1e-13, method="DOP853")
    A, p = r.y[0][-1], r.y[1][-1]
    return 1 / r.y[3][-1], r.t[-1], math.exp(d * A) * p


def k3():
    want = {0.01: 1.09, 0.1: 1.36, 1: 3.5, 10: 30.0}
    ok = True
    for s, g in want.items():
        got, edge, share = slope(s)
        ok &= abs(got / g - 1) < 0.02 and abs(share + s * (1 if not bad("edge_sign") else -1)) < 2e-3 * max(1, s)
    ok &= all(abs(slope(s, 7)[0] / g - 1) < 0.02 for s, g in ((0.01, 1.03), (0.1, 1.20), (1, 2.9), (10, 24)))
    return ok and abs(slope(0.1)[1] - 0.75) < 0.01 and abs(slope(1)[1] - 0.22) < 0.01


# ---- 638's shape: four sheets, one constant ---------------------------------------------------------------------------
def k4():
    """Omega = 1 + sum b_i |w_i| + (h/4)(x^2 - t^2 + w^2): each sheet's bend is b_i everywhere on it, the bulk's constant
    is sum b_i^2 - h, the sky's H^2 is h.  And the room is (2/15)/(b1 b2 b3 b0)."""
    t, x, y, z = sp.symbols("t x y z", real=True)
    w = sp.symbols("w0:4", positive=True)
    b = sp.symbols("b0:4", positive=True)
    h = sp.Symbol("h", real=True)
    X = (t, x, y, z) + w
    eta = [-1] + [1] * 7
    Om = 1 + sum(p * q for p, q in zip(b, w)) + h / 4 * sum(e * q * q for e, q in zip(eta, X))
    # conformal to flat space: R_MN = 6 d d Om/Om + eta (box Om/Om - 7 (d Om)^2/Om^2)
    d = [sp.diff(Om, q) for q in X]
    box = sum(e * sp.diff(Om, q, 2) for e, q in zip(eta, X))
    sq = sum(e * p * p for e, p in zip(eta, d))
    K = sum(p * p for p in b) - h * (1 if not bad("sky_sign") else -1)
    ok = True
    for i, j in itertools.combinations_with_replacement(range(8), 2):
        R = 6 * sp.diff(Om, X[i], X[j]) / Om + (eta[i] * (box / Om - 7 * sq / Om ** 2) if i == j else 0)
        ok &= sp.expand(sp.simplify((R + 7 * K * (eta[i] if i == j else 0) / Om ** 2) * Om ** 2)) == 0
    on = {q: 0 for q in w}
    ok &= all(sp.simplify(sp.diff(Om, w[i]).subs(w[i], 0) - b[i]) == 0 for i in range(4))      # the sheet's own bend
    f = Om.subs(on)                                     # our place: Omega^-2 eta in four, H^2 = h
    sky = 4 * 1 * h / 4
    ok &= sp.simplify(f - 1 - h / 4 * (x * x + y * y + z * z - t * t)) == 0 and sky == h
    s = sp.Symbol("s", positive=True)
    return ok and 16 * sp.integrate(s ** 3 / 6 * (1 + s) ** -6, (s, 0, sp.oo)) == sp.Rational(2, 15)


def grav(y, r):
    """G over ours when the walls push y times as hard; r = ell/a; nan where nothing stands still."""
    q2 = 1 + 3 * r * r * (1 - y * y)
    return y ** 3 * math.sqrt(q2) if q2 >= 0 else float("nan")


def k5():
    """Row 4: strongest with all four sheets alike, among unlike walls too; the hair above 1.  Row 3, two points."""
    r = 300.0
    K = 3 * r * r + 1                                   # in 1/ell^2
    f = lambda p: -p[0] * p[1] * p[2] * math.sqrt(max(K - sum(q * q for q in p), 0)) / r ** 3
    best = minimize(f, [0.7 * r, 0.3 * r, 0.5 * r], method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-12})
    p = list(best.x) + [math.sqrt(K - sum(q * q for q in best.x))]
    ok = max(p) / min(p) - 1 < 1e-3 and abs(-best.fun / ((K / 4) ** 2 / r ** 3) - 1) < 1e-6
    ok &= abs(-best.fun / (9 * r / 16) - 1) < 1e-3 and abs(p[0] / r - math.cos(math.pi / 6)) < 1e-3
    top = 1 / (6 * r * r)                               # gravity thins to nought over this hair above 1
    ok &= abs(grav(1 + 0.75 * top, r) - 0.5) < 1e-2 and math.isnan(grav(1 + 1.01 * top, r))
    ok &= abs(grav(1 - 3 * top, r) - 2) < 1e-2
    for nu, want in ((0.9, 0.2345), (0.5, 1.91)):
        ok &= abs(closed(nu)[0] / want - 1) < 5e-3
    return ok and closed(0.9)[1] > 0


def closed(nu):
    """A round closed three-room with lines round it, five more directions, one constant.  R_mn = 2/R^2 = 2F/3 + c,
    R_yy = -4/L^2 = -F/3 + c; F the lines' k|F|^2 = n^2/R^6.  Ours: R = 1, L endless.  Returns G ell-free, and c."""
    c = 2 / 3 if not bad("inward_room") else -2 / 3     # from 2 = 2F/3 + c and 0 = -F/3 + c
    n2 = nu * nu * (2 - c) * 1.5
    R = brentq(lambda R: 2 / R ** 2 - (2 / 3) * n2 / R ** 6 - c, 0.05, 1.0 if nu < 1 else 1.2)
    bend2 = (n2 / R ** 6 / 3 - c) / 4
    return math.sqrt(bend2) / R ** 3, c


# ---- does our plane's push keep step? ---------------------------------------------------------------------------------
def step(y, r):
    """What our plane's push has to be, over ours, for a flat sky when the walls push y times as hard."""
    return math.sqrt(1 + 3 * r * r * (1 - y * y))


def k6():
    r = 40.0
    ok = True
    for y in (0.9999, 0.99, 0.6):
        b0 = brentq(lambda q: q * q + 3 * y * y * r * r - (1 + 3 * r * r), 0, 3 * r)
        ok &= abs(b0 / step(y, r) - 1) < 1e-12
        lag = 1 - (1 + 3 * r * r * (1 - y * y))         # H^2 ell^2 if it stays ours
        ok &= abs(lag + 3 * r * r * (1 - y * y)) < 1e-9
    e = 1e-7                                            # one wall alone: ours moves r times as much, the other way
    one = math.sqrt(1 + r * r - (r - e) ** 2) - 1
    ok &= abs(one / e / (r if not bad("no_lever") else r / 2) - 1) < 1e-4
    # what the sheets weigh per our own volume: (2/15)/2 of a^3 for ours, a^2 ell for a wall; first order, sum nought
    s, x = sp.symbols("s x", positive=True)
    ours = 8 * sp.integrate(s ** 2 / 2 * (1 + s) ** -7, (s, 0, sp.oo))
    inner = sp.integrate(s * (1 + x + s) ** -7, (s, 0, sp.oo))
    wall = 2 * 4 * sp.integrate(sp.simplify(inner), (x, 0, sp.oo))          # both sides of our plane
    return ok and ours == sp.Rational(1, 15) and wall == sp.Rational(1, 15)


def plane(Q, D, t):
    """659's plane at number Q (reach 1 at Q = 1, thickness t), the bulk deepened by D from the walls: the sky's H^2."""
    f2 = 3 * t
    V0 = lambda u: 1.5 / t * math.cos(u) ** 2 - 6 * math.sin(u) ** 2
    dV = lambda u: -(3 / t + 12) * math.sin(u) * math.cos(u)
    V = lambda u: Q * Q * V0(u) - (6 * D if not bad("tied") else 0)

    def miss(h2):
        go = 2 / f2 * (V(0) - 6 * h2)
        rhs = lambda y, v: [v[1], -4 * v[3] * v[1] + Q * Q * dV(v[0]) / f2, v[3],
                            -f2 * v[1] ** 2 / 3 - h2 * math.exp(-2 * v[2])]
        over = lambda y, v: v[0] - math.pi / 2
        back = lambda y, v: v[1]
        over.terminal = back.terminal = True
        s = solve_ivp(rhs, (0, 60 * t / Q), [0, math.sqrt(go), 0, 0], events=(over, back), rtol=1e-11, atol=1e-13)
        return 1 if len(s.t_events[0]) else -1
    lo, hi = -3 * abs(D) - 1, 3 * abs(D) + 1            # a slower sky: more start, over the top
    for _ in range(46):
        mid = (lo + hi) / 2
        if miss(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def k7():
    """The sky stays flat at every number while the walls stay; once they change, it bends alike at every number, and no
    number mends it.  The part our plane takes up by itself goes as its thickness."""
    ok = abs(plane(1, 0, 0.02)) < 1e-6 and abs(plane(2, 0, 0.02)) < 1e-6
    a, b, c = plane(1, 1.25, 0.02), plane(2, 1.25, 0.02), plane(3, 1.25, 0.02)
    ok &= all(abs(v / -1.25 - 1) < 0.12 for v in (a, b, c))
    m1, m2 = plane(1, 1.25, 0.02) / -1.25 - 1, plane(1, 1.25, 0.01) / -1.25 - 1
    return ok and 1.7 < m1 / m2 < 2.3


# ---- lives ------------------------------------------------------------------------------------------------------------
def fall(n):
    """From rest to nothing, in L/c: the sky below nought holds stuff thinning as a^-n (2: empty and open)."""
    rhs = lambda t, v: [v[1], -v[0] - (n - 2) / 2 * v[0] ** (1 - n)]
    end = lambda t, v: v[0] - 1e-5
    end.terminal = True
    return solve_ivp(rhs, (0, 9), [1, 0], events=end, rtol=1e-11, atol=1e-13).t[-1]


def k8():
    q = [fall(2), fall(3), fall(4)]
    want = [math.pi / 2, math.pi / 3, math.pi / 4 if not bad("slow_fall") else math.pi]
    ok = all(abs(a / b - 1) < 2e-3 for a, b in zip(q, want))
    whole = [math.pi * e / C / math.sqrt(1.5 ** 2 - 1) for e in ELL]
    return ok and abs(whole[0] / 6.2e-18 - 1) < 0.02 and abs(whole[1] / 9.9e-14 - 1) < 0.02


def lightest(g):
    """A plane whose push stayed ours in a bulk g times as deep: its sky's size over its bulk's reach, and the least
    m^2 (in the sky's size) of gravity's waves that are held at all."""
    c = math.atanh(1 / g)

    def end(lam):
        s = solve_ivp(lambda y, v: [v[1], -4 * math.tanh(y) * v[1] - lam / math.cosh(y) ** 2 * v[0]], (-c, 14), [1, 0],
                      rtol=1e-10, atol=1e-13, method="DOP853")
        return s.y[0][-1]
    if bad("still_held"):
        return math.cosh(c), 0.0
    lo, hi = 1e-9, 1e-9
    while end(hi) > 0:
        lo, hi = hi, hi * 2 if hi > 1e-3 else hi * 10
    return math.cosh(c), brentq(end, lo, hi, xtol=1e-12)


def k9():
    L, m2 = lightest(1.0001)
    ok = abs(m2 * L * L / 1.5 - 1) < 0.03               # known: 3/2 (reach/size)^2 while the sky is wide
    L, m2 = lightest(1.5)
    return ok and abs(L - 1.5 / math.sqrt(1.25)) < 1e-9 and m2 > 0.3


# ---- the bubble -------------------------------------------------------------------------------------------------------
def inside(q, r):
    """integral of r^2 sqrt(1 + q^2 r^2)."""
    x = q * r
    return r ** 3 / 3 * (1 + 0.3 * x * x) if x < 1e-3 else (x * math.sqrt(1 + x * x) * (1 + 2 * x * x)
                                                         - math.asinh(x)) / (8 * q ** 3)


def B(e, qa, qb, tau):
    """Exponent of a round bubble of bend qa in a bulk of bend qb (over ours), wall tau of 3/(k5 ell); G5 as ours.  The
    top of the action over the radius, from the closed form."""
    f = lambda lr: -(3 * tau * math.exp(4 * lr) - 12 * (inside(qa, math.exp(lr)) - inside(qb, math.exp(lr))))
    m = minimize_scalar(f, bounds=(math.log(1e-3 / qa), math.log(30 / qb)), method="bounded", options={"xatol": 1e-10})
    return 8 * math.pi ** 2 / 3 * e ** 2 / (8 * math.pi * LP * LP) * -m.fun, math.exp(m.x) * e


def k10():
    a, b = B(ELL[0], 1.5, 1, 0.25)[0], B(ELL[1], 1.5, 1, 0.25)[0]
    ok = abs(a / 1.0e49 - 1) < 0.05 and abs(b / 2.6e57 - 1) < 0.05
    ok &= abs(B(ELL[0], 15, 10, 2.5)[0] / a * 1000 - 1) < 1e-6              # 1/g^3 if wall and step grow with g
    if bad("wall_grows"):
        n = [B(ELL[0], 1.5 * k / 2, k / 2, 0.25 * k / 2)[0] for k in (40, 80)]
    else:
        n = [B(ELL[0], (k + 1) / 2, k / 2, 0.25)[0] for k in (40, 80)]
    return ok and abs(math.log2(n[0] / n[1]) - 4) < 0.1                     # 729's one wall, equal steps: 1/g^4


def steps_age(e):
    """The number of our gravities at which a universe of 729's (ours two steps) lives our age, were there no ceiling."""
    big = B(e, 400.5, 400, 0.25)[0] * 400 ** 4
    return (big / 470) ** 0.25, B(e, 9.5, 9, 0.25)[0]


def k11():
    """No round bubble of a shallower bulk within a deeper one, at any size; but above nought the horizons differ."""
    r = np.logspace(-6, 6, 4001)
    lift = 0.25 - (np.sqrt(1 / r ** 2 + 1) - np.sqrt(1 / r ** 2 + 2.25)) * (1 if not bad("turned") else -1)
    ent = math.pi * (C / H / LP) ** 2
    return bool(np.all(lift > 0)) and abs(ent / 3.3e122 - 1) < 0.03


def k12():
    ok = True
    for e, want in zip(ELL, (2.1e-22, 2.6e-20)):
        sig = 3 * C ** 4 / (4 * math.pi * G * e * e)
        r = (HB * C / (sig / 4)) ** 0.25
        mass4 = sig / 2 * (HB * C) ** 3                 # strength one: M^4 = sigma/2, energies in J
        thick = HB * C / mass4 ** 0.25
        ok &= abs(r / want - 1) < 0.05 and abs(r / thick - (2 if not bad("thick") else 8) ** 0.25) < 1e-9
    return ok


def k13():
    """Law A: walls with a number of their own, their share of the constant going with it: flat, ours unchanged, G = y^3.
    Law B: every corner holds one arrow of one length, a sheet's push is half the difference across it: flat always."""
    r, y = 50.0, 1.7
    KA = 1 + 3 * (y * r) ** 2
    ok = abs(1 + 3 * (y * r) ** 2 - KA) == 0 and abs((y * r) ** 3 / r ** 3 - y ** 3) < 1e-9
    rng = np.random.default_rng(1)
    for _ in range(50):
        p = np.abs(rng.normal(size=4))
        p /= np.linalg.norm(p)
        if bad("grows"):
            p *= 1.1
        push = []
        for i in range(4):
            q = p.copy()
            q[i] = -q[i]
            push.append(np.linalg.norm(p - q) / 2)
        ok &= abs(sum(v * v for v in push) - 1) < 1e-12
    th = minimize_scalar(lambda t: -math.sin(t) * math.cos(t) ** 3, bounds=(0.1, 1.4), method="bounded").x
    return bool(ok) and abs(math.degrees(th) - 30) < 1e-3


def k14():
    """Two straight pieces of the depth factor that agree on a sheet differ by a part along its normal only.  With one
    constant their steepness is one: no sheet at all, or its mirror.  So like sides aren't a second assumption."""
    b, n, lam = sp.symbols("b1:5", real=True), sp.symbols("n1:5", real=True), sp.Symbol("lam", real=True)
    dot = lambda p, q: sum(x * y for x, y in zip(p, q))
    c = [x + lam * y for x, y in zip(b, n)]
    unlike = sp.Symbol("e") if bad("two_constants") else 0
    sol = sp.solve(sp.expand(dot(c, c) - dot(b, b) - unlike).subs(n[3] ** 2, 1 - sum(x * x for x in n[:3])), lam)
    back = [sp.simplify(dot(b, n) + v + dot(b, n)) for v in sol]            # slope along n beyond, plus slope before
    return len(sol) == 2 and 0 in [sp.simplify(v) for v in sol] and 0 in back


def less(r):
    """By an even count of the arrow's directions: the part of all arrangements with less gravity than ours."""
    c = mp.mpf(1) / (mp.sqrt(3) * r) / 3 ** mp.mpf(1.5)
    f = lambda s: mp.gamma((1 + s) / 2) ** 4 / mp.pi ** 2 / mp.gamma(2 + 2 * s) * c ** (-s) / (-s)
    return abs(mp.quad(lambda a: f(-1 + mp.expjpi(2 * a) / 2) * mp.expjpi(2 * a) / 2, [0, 0.25, 0.5, 0.75, 1]))


CHECKS = [("k%d" % i, globals()["k%d" % i]) for i in range(1, 15)]
SAYS = {
    "k1": "6 bend^2 = 6/l^2 + push: for a flat sky and stuff alike for every mover; not for lines down the depth",
    "k2": "sound stuff that dies out below only weakens gravity; a push that dies out breaks null energy",
    "k3": "row 1 again; its bare edge has to push below nought, s of the plane's own unit",
    "k4": "638's shape with a bent sky, exact: H^2 = sum of the four bends squared - K8; room 2/15",
    "k5": "row 4: strongest with all four alike, 9 l/16a; a hair above 1 it thins to nought; row 3 at two points",
    "k6": "our push^2 = K8 - the walls'^2; a wall's change asks l/a times as much of ours; the sheets' weights",
    "k7": "659 with 729's number: flat at every number, and mends no change of the walls at any",
    "k8": "falls from rest: pi/2, pi/3, pi/4 of L/c; pi L/c at the most",
    "k9": "a push left behind: gravity's wave has a mass, and there is no far gravity to be stronger",
    "k10": "B for us; 1/g^3 if the wall grows with g, 1/g^4 for 729's one wall",
    "k11": "no small bubble back; our horizon's area",
    "k12": "a flicker is as wide as our plane is thick, times N^(1/4), at strength one",
    "k13": "two laws that would keep step",
    "k14": "one constant gives like sides by itself",
}
MUTANTS = {"five": "k1", "unsound": "k2", "edge_sign": "k3", "sky_sign": "k4", "inward_room": "k5", "no_lever": "k6",
           "tied": "k7", "slow_fall": "k8", "still_held": "k9", "wall_grows": "k10", "turned": "k11", "thick": "k12",
           "grows": "k13", "two_constants": "k14"}


def selftest():
    miss = 0
    for n, f in CHECKS:
        ok = bool(f())
        miss += not ok
        print(("ok   " if ok else "FAIL ") + n + ": " + SAYS[n])
    print("%d of %d" % (len(CHECKS) - miss, len(CHECKS)))
    return miss


def mutants():
    global BAD
    miss = 0
    for name, chk in MUTANTS.items():
        clean = bool(globals()[chk]())
        BAD = name
        try:
            caught = not globals()[chk]()
        except (ValueError, ZeroDivisionError, OverflowError):
            caught = True
        BAD = ""
        miss += not (clean and caught)
        print(("caught " if clean and caught else "MISSED ") + name + " by " + chk)
    print("%d of %d broken copies caught" % (len(MUTANTS) - miss, len(MUTANTS)))
    return miss


def numbers():
    P = print
    for s in (0.01, 0.1, 1, 10):
        P("row 1, s = %g: G %.3f, edge at %.3f, edge's share %.4f" % ((s,) + slope(s)))
    for e in ELL:
        for m in (1.5, 6):
            a = m * l5(e)
            r = e / a
            P("ell %.3g a %.1f l5: r %.2e; top %.2e; y 0.99: G %.2e, our push x %.2e; y 0.1: %.2e; hair to 2: "
              "%.1e, to 0: %.1e; ours again at %.1e" % (e, m, r, 9 * r / 16, grav(0.99, r), step(0.99, r), grav(0.1, r),
                                           0.5 / r ** 2, 1 / (6 * r * r), (1 / (math.sqrt(3) * r)) ** (1 / 3)))
            P("   row 3, one of ten less %.2e, half %.2e; at the top push left behind, whole life %.1e s; less "
              "gravity than ours: %s of all" % (closed(0.9)[0] * r, closed(0.5)[0] * r,
                                              math.pi * a / C / math.sqrt(0.75),
                                    mp.nstr(less(r), 2)))
            P("   walls must fit to %.1e for our age" % ((math.pi * a / (C * AGE)) ** 2 / 6))
        P("  push must fit to %.1e for our age" % (0.5 * (math.pi * e / (C * AGE)) ** 2))
        for g in (1.5, 9):
            L = e / math.sqrt(g * g - 1)
            P("  g %g: whole life %.1e s, from rest with waves %.1e s" % (g, math.pi * L / C, math.pi / 4 * L / C))
        b = B(e, 1.5, 1, 0.25)
        P("  B %.3g radius %.2f ell; 729's steps: at 9 B %.2g (life 10^%.1e); our age at g %.1e (cube law %.1e)" % (
            b[0], b[1] / e, steps_age(e)[1], steps_age(e)[1] / math.log(10), steps_age(e)[0], (b[0] / 470) ** (1 / 3)))
    for g in (1.005, 1.01, 1.1, 1.5, 9):
        L, m2 = lightest(g)
        P("push left behind, g %g: sky's size %.2f of our reach; m^2 %.3f; wave's reach %.2f of our reach" % (
            g, L / g, m2, L / g / math.sqrt(m2)))
    for t in (0.04, 0.02, 0.01):
        P("thickness %.2f: H^2 for D = 1.25 at numbers 1, 2, 3: %.4f %.4f %.4f" % (
            t, plane(1, 1.25, t), plane(2, 1.25, t), plane(3, 1.25, t)))
    ent = math.pi * (C / H / LP) ** 2
    P("our horizon's area/4: %.2e; at 1.5 times the gravity, same growth %.2e" % (ent, ent / 1.5))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    if "--mutants" in sys.argv:
        sys.exit(1 if mutants() else 0)
    numbers()
