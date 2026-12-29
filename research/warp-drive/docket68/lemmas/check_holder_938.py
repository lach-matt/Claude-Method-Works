#!/usr/bin/env python3
"""check_holder_938.py -- second reader G of HOLDER-938 (item 938): own code, nothing of the page's script borrowed.
  exact:    g03's heights, g05, g12's matrices.   computed: g01, g02, g04, g06, g08, g11, g13, g14.   estimate: g07,
  g09, g10, g15.
  READ:     FIT, leaks and mass^2 at the swings that fit us (match_938.py); PARTICLES-702's table of loops (s0);
  834's table of holds;
            2211.09105 and 2609.38233, the Sun's limits; r and l of the common brief; 360; 3,100 r (CHECK-ONEHOLE-834).
  recalled: 5.25e-10 J/m^3; 130 GeV, where the hot rule stops; 2,891 a cm^3, the sky's disorder; 0.12, the unseen matter.
Units: gaps in t (the heavy field's thickness), pushes in needs (2 half pushes per l).  Pairs: smallest; largest l.
Run: python3 check_holder_938.py --selftest | --mutants | --words        (numpy, scipy, sympy; each under a minute)
"""
import math
import os
import re
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import kve, zeta

PI, C, G, HB, EV = math.pi, 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
HC = HB * C
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
HALF = [3 * C**4 / (8 * PI * G * l * l) for l in ELL]                    # half a push, J/m^3
NEED = [2 * s / l for s, l in zip(HALF, ELL)]                            # J/m^4
ONE = [(s / 2 * HC**3) ** .25 / EV / 1e12 for s in HALF]                 # strength one: push t^4 = 2 hbar c, TeV
CAS = 3 * math.gamma(2.5) * zeta(5) / (4 * PI) ** 2.5                    # three copies, two hard walls: -CAS hbar c/a^4
TH = lambda tev: HC / (tev * 1e12 * EV)
near = lambda a, b, t: abs(a / b - 1) < t
W, KEEP = {}, {}


def put(k, v, f="%.0e"):
    s = "; ".join(f % x for x in v) if isinstance(v, (list, tuple)) else f % v
    W[k] = re.sub(r"e([+-])0*(\d)", lambda m: "e" + ("-" if m[1] == "-" else "") + m[2], s)
    return W[k]


def once(k, f):
    if k not in KEEP:
        KEEP[k] = f()
    return KEEP[k]


# ------------------------------------------------------------------------------------- the pull and the rest place
def back(k):
    """one wall, strength ((1 + tanh x)/2)^2: what comes back of a wave of imaginary pace k (own Riccati run)"""
    def rhs(x, y):
        s = 1 / (1 + math.exp(-2 * x))
        return [4 * (1 - s) * (1 - 2 * s) + k * k - y[0] ** 2]
    y = solve_ivp(rhs, (-12, 12), [math.sqrt(4 + k * k)], rtol=1e-11, atol=1e-12).y[0, -1]
    return (k - y) / (k + y) * math.exp(24 * k)


def nodes():
    x, w = np.polynomial.legendre.leggauss(40)
    k = np.r_[(x + 1) / 2 * .4, .4 + (x + 1) / 2 * .5]
    return k, np.r_[w * .2, w * .25], np.array([back(a) for a in k])


def pull(i, t, D, l=None):
    k, w, r = once("nodes", nodes)
    e = r * r * np.exp(-2 * k * D)
    n = NEED[i] if l is None else 3 * C**4 / (4 * PI * G * l**3)
    return 3 * float((w * k**4 * 2 * e / (1 - e)).sum()) / (16 * PI**2) * HC / t**5 / n


push = lambda i, t, D, l=None: 2 * (l or ELL[i]) / t * math.exp(-D)


def rest(i, m, h=0., l=None, cop=1.):
    t = TH(m)
    f = lambda D: cop * pull(i, t, D, l) + h - push(i, t, D, l) - 1
    g = np.linspace(10, 60, 260); v = [f(d) for d in g]
    for a, b, u, w in zip(g, g[1:], v, v[1:]):
        if u < 0 <= w:
            return brentq(f, a, b)


def g01(mut=False):
    off = [math.log(back(k)) / (2 * k) for k in (.003, .01)]
    t = TH(1.9); D = [math.log(2 * l / t) for l in ELL]
    s = put("lead", [pull(i, t, D[i]) for i in (0, 1)])
    hard = 4 * CAS / 29**5 / (3 * float((lambda k, w,
        r: (w * k**4 * 2 * (e := r * r * np.exp(-60 * k)) / (1 - e)).sum())(*once("nodes", nodes))) / (16 * PI**2))
    ok = near(off[0], .5, 1e-3) and near(hard, 1, 6e-3 if not mut else 1e-9) and near(pull(1, t, D[1]), 1e2, .3)
    return ok, ("a copy comes back whole, the wall %.3f t inside; three pull as -%.5f hbar c/(gap - t)^4 (hard "
        "walls: %.3f of it): %s needs at the lead's gap") % (off[0], CAS, hard, s)


def g02(mut=False):
    c = 1. if not mut else 1e-3
    a = rest(0, 1.9, 2.); b = rest(1, 1.9, cop=c); one = [rest(i, ONE[i], cop=c) for i in (0, 1)]
    if None in (b, *one):
        return False, "no rest place"
    ts = [TH(1.9), TH(1.9), TH(ONE[0]), TH(ONE[1])]; g = [a, b] + one
    r = [x * t / RH[i] for x, t, i in zip(g, ts, (0, 1, 0, 1))]
    fl = []
    for i, (lo, hi) in enumerate(((50, 900), (.3, 4))):
        for _ in range(12):
            mid = math.sqrt(lo * hi); lo, hi = (lo, mid) if rest(i, mid) else (mid, hi)
        fl.append(hi)
    lo, hi = 1e-7, 1e-5
    for _ in range(11):
        mid = math.sqrt(lo * hi); lo, hi = (lo, mid) if rest(1, 1.9, l=mid) else (mid, hi)
    edge = [(4 * CAS * HC / n) ** .2 / x for n, x in zip(NEED, RH)]
    put("gapt", g, "%.1f"); put("gapr", r, "%.2g"); put("floor", fl, "%.2g"); put("edge", edge, "%.2g"); put("ell",
        hi * 1e6, "%.1f")
    put("pulls", [pull(1, ts[1], b), pull(0, ts[2], one[0]), pull(1, ts[3], one[1])], "%.2g"); KEEP["g02"] = g
    ok = near(r[0], .284, .01) and near(r[1], .0136, .01) and near(fl[0], 238, .05) and near(fl[1], .81,
        .03) and near(edge[0], .0029, .02)
    return ok, ("gaps %s t = %s r; pulls %s needs; no second wave from %s TeV, for 1.9 TeV from l = %s um; past "
        "%s r it is over") % tuple(
        W[k] for k in ("gapt", "gapr", "pulls", "floor", "ell", "edge"))


def g03(mut=False):
    t = TH(1.9); first = [s / (4 * t) for s in HALF]                    # f^2 = push t/2, height f^2/(2 t^2)
    r = [n / v for n, v in zip(NEED, first)]
    un = NEED[1] / (5 * HC / (120 * PI**2) / t**5) * (1 if not mut else 1e6)
    put("wave2", r); put("unlike", un)
    return near(r[0], 1.25e-9, .01) and near(r[1], 7.8e-14,
        .01) and 5e-10 < un < 5e-9, ("one need over the first wave's height: %s (8 t/l, exact); at the largest l "
            "a kind that weighs unlike by %s drowns it") % (W["wave2"], W["unlike"])


# --------------------------------------------------------------------------------------------------- steady, in time
def well(i, m, h):
    t, D0 = TH(m), rest(i, m, h); f = lambda D: pull(i, t, D) + h - push(i, t, D) - 1
    return t, D0, f, (f(D0 + 1e-3) - f(D0 - 1e-3)) / 2e-3


def swing(i, m, h, kick, eps=None, T=60., sign=1):
    """gap and sky together, gravity in: S = (l + D) R/(2 k5) - U(D).  Time in the gap's own; U' is f; flat sky: U =
    0 at rest"""
    t, D0, f, f1 = well(i, m, h); e = eps or t / ELL[i]; p0 = 1 + e * D0; c = 1.5 * e * e / (p0 * f1)
    g = np.linspace(D0 - 6, D0 + 45, 3000); F = sign * np.array([f(d) for d in g]); U = np.r_[0,
        np.cumsum((F[1:] + F[:-1]) / 2 * np.diff(g))]; U -= np.interp(D0, g, U)

    def rhs(_, y):
        p, u, up = 1 + e * y[0], c * np.interp(y[0], g, U), c * np.interp(y[0], g, F) / e
        H = (-3 * e * y[1] + math.sqrt(9 * (e * y[1]) ** 2 + 12 * p * max(u, 0))) / (6 * p)
        return [y[1], -(2 * p * up - 4 * u) / (3 * e) - 3 * H * y[1]]
    stop = lambda _, y: y[0] - D0 - 40
    stop.terminal = True
    s = solve_ivp(rhs, (0, T), [D0, kick], rtol=1e-8, atol=1e-10, max_step=.3, events=stop)
    return s.y[0].min() - D0, s.y[0].max() - D0


def g04(mut=False):
    # the same rule gives the record's own two rates (GAP-769, 1): a turned value +8k/(l D), an alike one -4 m
    # tanh(mD/2)/l
    D, k, m, v, y = sp.symbols("D k m v y", positive=True); sh, l = sp.symbols("s l", positive=True); nd = 2 * sh / l
    a = sp.simplify(sp.diff(2 * v * v / D + k * nd * D, D, 2).subs(v,
        D * sp.sqrt(k * nd / 2)) / (sh / 2) - 8 * k / (l * D))
    E = v * v * m * sp.tanh(m * D / 2); d1 = sp.diff(E, D); b = sp.simplify((sp.diff(E, D,
        2) / d1).rewrite(sp.exp) + m * sp.tanh(m * D / 2).rewrite(sp.exp))
    r = []
    for i, q, h in ((0, 1.9, 2.), (1, 1.9, 0.), (0, ONE[0], 0.), (1, ONE[1], 0.)):
        t, D0, f, f1 = well(i, q, h); r.append(math.sqrt(ELL[i] * t / (4 * f1 * (1 + D0 * t / ELL[i]))))
    put("reach", r); put("share", [2.4174e-18 / ELL[0], 2.850e-18 / ELL[1]])
    q = -1 if mut else 1                                                 # broken copy: the slope turned, a hilltop
    runs = [swing(1, 1.9, 0., .3, sign=q), swing(1, 1.9, 0., -.3, sign=q), swing(0, ONE[0], 0., .3, sign=q), swing(1,
        ONE[1], 0., -.3, sign=q), swing(1, 1.9, 0., .3, 1e-2, sign=q)]
    far = swing(1, 1.9, 0., 6.); put("back", max(abs(x) for q in runs for x in q), "%.2f")
    ok = a == 0 and b == 0 and all(max(map(abs, q)) < .4 for q in runs) and far[1] >= 39.9
    return ok, ("gravity in: rate^2 = (4/l)(1 + gap/l) x slope, gravity's share %s; it gives GAP-769's two rates "
        "exactly.  Reach %s m.  In time, pushed in or out: never over %s t off; pushed hard enough it runs " \
        "away") % (W["share"], W["reach"], W["back"])


def g05(mut=False):
    """at rest the push is one need UNDER the pull; Lean `steady` of the page asks that it isn't"""
    t, D0, f, _ = well(1, 1.9, 0. if not mut else 2.); p, q = pull(1, t, D0), push(1, t, D0)
    a = [x - 1 for x in KEEP["g02"][1:]] if "g02" in KEEP else [26.4, 19.4, 19.4]
    n = max(x / (x - 5) for x in a); put("over", n, "%.1f")
    return near(p - q, 1,
        1e-6) and q < p and 1.2 < n < 1.5, ("at rest pull less push is %.3f need, so the page's Lean premise "
            "(push not under the pull) never holds without a second wave; right: the pull over %s " \
            "needs") % (p - q, W["over"])


def g06(mut=False):
    """a hole through both planes at once has to pinch them together first: the least neck of two sheets (own sum, 4
    round ways)"""
    c = quad(lambda s: 1 / math.sqrt(s**6 - 1), 1, np.inf, limit=200)[0]
    g = lambda s: s**3 * (1 / math.sqrt(1 - s**-6) - 1)
    ex = 4 * PI**2 * (quad(g, 1, 2, limit=300)[0] + quad(g, 2, np.inf, limit=300)[0] - .25)
    B = [ex * (D / (2 * c)) ** 4 * HALF[i] * TH(q) ** 4 / HC for i, q, D in ((0, ONE[0], 20.4 if not mut else 1.), (1,
        ONE[1], 20.4 if not mut else 1.), (1, 1.9, 27.4))]
    put("neck", min(B)); sky = 4 * math.log(4e26 / TH(ONE[0]))
    return min(
        B) > 100 * sky, "it costs e^(-%s) at the least, whatever lies behind the angle; our sky's age asks %.0f" % (W[
            "neck"], sky)


def g07(mut=False):
    """what else is in the strip, over the heavy field's own push at strength one (estimate)"""
    D = 20.4
    light = 12 * 3 * quad(lambda p: p**3 * (math.sqrt(1 + p * p) + 1) / max(math.sqrt(1 + p * p) - 1,
        1e-12) * math.exp(-(math.sqrt(1 + p * p) - (1 if not mut else 1.3)) * D), 0, 3)[0] / (16 * PI**2)
    q = light / 8; grav = [45 / 64 * (x * RH[i] / ELL[i]) ** 2 / (CAS * 16 * PI**2) for i, x in ((0, .2844), (1, .0136))]
    put("light", q); put("grav", grav)
    return q < 2e-2 and max(
        grav) < 1e-15, ("twelve lights that are nought at 3: under %s of the push; gravity's own waves %s of the "
            "copies' pull; the light field passes, as gravity does") % (W["light"], W["grav"])


# --------------------------------------------------------------------------------------------- hand, twin, left-overs
def hop(y, D, m):
    return math.exp(math.lgamma(y + .5) - math.lgamma(y)) / math.sqrt(PI) * 4**y * math.exp(-y * D) * m * 1e12


def g08(mut=False):
    at = [(1.9, 23.28), (1.9, 27.44), (ONE[0], 20.42), (ONE[1], 20.39)]
    u = [hop(1, D if not mut else 0, m) for m, D in at]; firm = lambda x: [brentq(lambda y: math.log(hop(y, D,
        m) * 2 * 8.6e-3 / x), .5, 6) for m, D in at]
    a, b = firm(2e-11), firm(1e-11); slit = max(q - p for p, q in zip(a, b))
    # what stays light when the join is heavier than the tie
    sv = np.linalg.svd(np.array([[.05, 0], [u[1], .05]]))[1]
    s0 = lambda y: math.exp(np.interp(math.log(y), np.log([1, 1.5, 2, 3]), np.log([.0042, .057, .27, 2.2])))
    sh = [3 * s0(a[2]) / 2, 3 * s0(a[3]) / 2]; top = [ONE[i] * (.3 / sh[i]) ** .25 for i in (0, 1)]
    put("join", u[:2]); put("firm", a, "%.1f"); put("slit", slit, "%.2f"); put("mix",
        [.05 / x for x in u[:2]]); put("three", sh, "%.1f"); put("top", top, "%.2g"); put("weigh", [a[1] * 1.9,
            a[2] * ONE[0]], "%.1g")
    ok = near(u[0], 296, .05) and near(a[0], 2.22, .02) and slit < .05 and sv[1] < .02 * .05 and min(sh) > 1
    return ok, ("firmness 1: joined with %s eV, far over the neutrino's own weight, so what stays light is %.0e "
        "of it and does not mix in full; the partner does, by %s.  Under the Sun's limit: %s.  The Sun's window "
        "is %s of firmness wide.  Three such hands at strength one: %s of the plane's push") % (
        W["join"], sv[1] / .05, W["mix"], W["firm"], W["slit"], W["three"])


def g09(mut=False):
    kinds = 8 / 7 * (11 / 4) ** (4 / 3) * (1 if not mut else 0) + 3.044; x = (.107 / kinds) ** .25; MP = 1.22e19

    # quanta made and lost at the rate that the field's strength gives
    def roof(m, i):
        g = min((m / ONE[i]) ** 4, 1)
        rate = lambda q: math.log(g / 50 * q**2.5 * math.exp(-q) * m * 1e3 * MP / (33 * (2 * PI) ** 1.5 * 17 * (m
            * 1e3 / q) ** 2) * q / x**4)
        return m * 1e3 / brentq(rate, 12, 90)
    r = [roof(1.9, 0), roof(1.9, 1), roof(ONE[1], 1), roof(ONE[0], 0)]
    put("x", x, "%.2f"); put("light24", x**-3, "%.0f"); put("roof", r[:2], "%.0f"); put("roof1", r[2:],
        "%.0e"); put("few", x**3, "%.2f")
    return near(kinds, 7.45, 1e-3) and near(x, .346,
        .01) and max(r[:2]) < 130 and r[
            2] > 130, ("7.45 kinds, %s, %s; roof on our sky since they last touched: %s GeV at 1.9 TeV, %s at "
                "strength one; the hot rule needs 130") % (W["x"], W["light24"], W["roof"], W["roof1"])


def g10(mut=False):
    """the strip's own three kinds: weight^2 = 2 (mean leak - 1.5)/(l gap); left over from one common heat"""
    M = [math.sqrt(2 * (b - 1.5) / (l * d)) * HC / EV for b, l, d in ((3.0, ELL[0], 2.417e-18), (2.5, ELL[1],
        2.850e-18))]
    n = zeta(3) / PI**2 / (2 * PI**2 / 45 * 95) * 2891                    # each kind, a cm^3 today
    o = [3 * n * m / 1.054e4 / .12 * (1 if not mut else 1e-6) for m in M]
    put("three_w", ["%.0f MeV" % (M[0] / 1e6), "%.0f keV" % (M[1] / 1e3)], "%s"); put("left", o); put("cool",
        [v ** (-1 / 3) for v in o], "%.2g")
    return o[1] > 24 * 10 and near(M[1], 5.1e4,
        .1), ("the strip's three kinds weigh %s, come in twos and have nothing to end in; from one common heat %s "
            "times the unseen matter: our light alone would have to be made that much more, and c(n) and strip "
            "at %s of our warmth") % (W["three_w"], W["left"], W["cool"])


# ------------------------------------------------------------------------------------------------------ dark energy
FIT = ((3.56083, -2.45238), (2.3255, -2.903)); T3 = lambda X: 4 * X**3 - 3 * X
DARK = [5.25e-10 * 16 * PI**2 * l**4 / HC for l in ELL]


def grid(a, b, n):
    x, w = np.polynomial.legendre.leggauss(20); e = np.r_[0, np.geomspace(a, b, n)]; lo, hi = e[:-1, None], e[1:, None]
    return ((hi - lo) / 2 * x + (hi + lo) / 2).ravel(), ((hi - lo) / 2 * w).ravel()


def outside(p, m2):
    nu = math.sqrt(4 + m2); x = np.minimum(p, 200.)
    return np.where(p > 200, p - 1.5 + (m2 + 3.75) / (2 * p), x * kve(abs(nu - 1), x) / kve(nu, x) + nu - 2)


def amp(i):
    p, w = grid(1e-3, 2e3, 90); X = outside(p, FIT[i][1]) + FIT[i][0]
    return brentq(lambda a: math.log(float((w * p**3 * -np.log1p(-1 / T3(X / a) ** 2)).sum()) / DARK[i]), *((1e-3,
        1e-2), (1.2, 1.372))[i])


def strip(i, D, un, like=False):
    """turned leaks, theirs weaker by a share un: (the bill, three times a turn; the strip's own part, six times a
    turn)"""
    a, (m, m2) = once("amp%d" % i, lambda: amp(i)), FIT[i]; b, s = m - 1.5, (-1 if like else 1) * (1 - un)
    p, w = grid(1e-4, 200 / D,
        120); q = np.sqrt((p * p + m2).astype(complex)); n = (-np.expm1(-2 * q * D) / q).real; e = 1 + np.exp(-2 * q
            * D).real
    a0, a1, a2 = n * (p * p + m2 + b * b) + 2 * e * b, -a * (1 - s) * (n * b + e), -n * a * a * s
    P0 = a0**3 + 1.5 * a0**2 * a2 - .75 * a0 * a1**2 + 9 / 16 * a0 * a2**2
    P1, P2 = a1**3 / 4 - .75 * a0 * a1 * a2 - 3 / 16 * a1 * a2**2, a2**3 / 16
    X = (outside(p, m2) + m) / a; Y = X / abs(s); f = lambda Z, c: np.log1p(c / T3(Z))
    o = w * p**3 * (np.log1p((P1 + P2) / P0) - np.log1p((P2 - P1) / P0) + f(X, 1) - f(X, -1) - np.sign(s) * (f(Y,
        1) - f(Y, -1)))
    return float(o.sum()), float((w * p**3 * np.log1p(P2 / P0)).sum())


def g11(mut=False):
    g = [(0, 2.417e-18), (1, 2.850e-18), (0, 4.29e-21), (1, 5.36e-19)]
    tol = [1e-6 * DARK[i] / abs(strip(i, d / ELL[i], 1e-6)[0]) for i, d in g]; ev = [abs(strip(i, d / ELL[i], 0.,
        mut)[1 if not mut else 0]) / DARK[i] for i, d in g[:2]]
    put("tol", tol[:2]); put("tol1", tol[2:]); put("own", ev)
    e, b, nu, m2 = sp.symbols("e b nu m2"); L = lambda x: sp.expand(sp.series(sp.log(x), e, 0, 5).removeO()).coeff(e, 4)

    def hat(n):
        t = s = sp.Integer(1)
        for k in range(1, 7):
            t = t * (4 * n**2 - (2 * k - 1) ** 2) / (8 * k); s += t * e**k
        return s
    S = lambda n: sp.expand(sp.series(hat(n - 1) / hat(n), e, 0, 6).removeO()) + (n - 2) * e
    out = sp.lambdify((b, nu), L(S(nu) + b * e) + L(hat(nu))); q = sp.sqrt(1 + m2 * e * e)
    wall = sp.lambdify((b, m2),
        L(q + b * e) - L(sp.sqrt(q))); g2 = sp.Integer(2); pair = float(2 * L((1 + S(g2)) / 2) + 2 * L(hat(g2)))

    def left(i, m, mm):
        z = m + once("amp%d" % i, lambda: amp(i)) * np.cos(PI * np.arange(6) / 3)
        return sum(out(v, math.sqrt(4 + mm)) + wall(v - 1.5, mm) for v in z) + 6 * pair
    r = [left(i, *FIT[i]) for i in (0, 1)]; me = [brentq(lambda m: left(0, m, -1.6), 2.5, 3.6),
        brentq(lambda m: left(1, m, -.8), 2, 3)]
    put("log", r, "%.0f"); put("mean", me, "%.1f")
    return max(ev) < 1e-6 and near(r[0], -61.4, .01) and near(r[1], -27.5,
        .01), ("swings opposite to %s, at strength one %s; the strip's own part in our dark energy %s of it; "
            "654's demand: %s left with a lone plane's leaks, nought at a mean of " \
            "%s") % (W["tol"], W["tol1"], W["own"], W["log"], W["mean"])


def g12(mut=False):
    """five directions: a mirror in the depth, or the charge, each turns a rest energy's sign; both together turn
    every phase"""
    s = [np.array(x, complex) for x in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0,
        -1]])]; I, Z = np.eye(2), np.zeros((2, 2))
    g = [np.block([[Z, I], [I, Z]])] + [np.block([[Z, a], [-a, Z]]) for a in s]; g5 = np.block([[-I, Z], [Z,
        I]]); g.append(1j * g5)
    clif = all(np.allclose(g[a] @ g[b] + g[b] @ g[a],
        2 * (a == b) * (1 if a == 0 else -1) * np.eye(4)) for a in range(5) for b in range(5))

    def swap(sign):                                                       # X with X g = sign g^T X, all five
        A = np.vstack([np.kron(np.eye(4), a.T) - sign * np.kron(a.T,
            np.eye(4)) for a in g]); return int((np.linalg.svd(A)[1] < 1e-9).sum())
    plus, minus = swap(1), swap(-1)
    mirror = -1 if np.allclose(g5 @ g[4], g[4] @ g5) and all(np.allclose(g5 @ x, -x @ g5) for x in g[:4]) else 0
    charge = -1 if plus == 1 and minus == 0 else 1
    return clif and mirror * charge == (1 if not mut else
        -1), ("only the charge turn with the plus sign exists (%d; %d), so it turns a rest energy; so does the "
            "mirror; together they keep it, and turn y into y*: the law keeps the move only if each phase goes "
            "by the up and down") % (plus, minus)


# --------------------------------------------------------------------------------------------------------- the hole
def sheet(a, P, far=400.):
    def rhs(R, y):
        f, rho = 1 - 1 / R**2, R * math.cos(y[0]); w2, g = rho**4 + P * P, f * R * R; u = y[1] / math.sqrt(max(w2 * g
            * g - y[1] ** 2 * g, 1e-300))
        return [u, -math.sqrt(1 + g * u * u) * 2 * rho**3 * R * math.sin(y[0]) / math.sqrt(w2)]
    c, s = math.cos(a), math.sin(a); t = -c**3 * s / (c**4 + P * P); e = 1e-6
    th, p = solve_ivp(rhs, (1 + e, far), [a + t * e, 2 * e * t * math.sqrt(c**4 + P * P)], rtol=1e-10, atol=1e-13,
        method="LSODA").y[:, -1]
    R, f = far, 1 - 1 / far**2; rho = R * math.cos(th); w2, g = rho**4 + P * P, f * R * R; u = p / math.sqrt(w2 * g
        * g - p * p * g)
    q = rho**2 * (math.sin(th) + R * math.cos(th) * u) / (math.cos(th) - R * math.sin(th) * u)
    return R * math.sin(th) + q / rho, q


def hold(P, D):
    at = lambda d: sheet(brentq(lambda a: sheet(a, P)[0] - d, 0, 1.), P)[1]
    h = 1e-3; return 8 * PI * (at(D / 2 + h) - at(D / 2 - h)) / (2 * h)


def g13(mut=False):
    rec = [hold(.7, .5), hold(1., .5)]; new = [hold(P, D) for D in (.2844, .0136) for P in (.7, 1.35)]
    left = [(d / (2.01 if not mut else 1.)) ** 2 for d in (.2844, .01357, 5.044e-4,
        2.555e-3)]; row = [int(2 / d) + 1 for d in (.2844, .01348)]
    put("hold", new, "%.1f"); put("behind", left); put("row", row, "%d")
    return near(rec[0], 3.4, .03) and near(rec[1], 6.1, .03) and near(left[0], 2e-2,
        .05), ("834's table comes back (%.1f, %.1f at 0.5 r); hold %s s r^2; left behind %s E; %s planes under "
            "one hole") % (*rec, W["hold"], W["behind"], W["row"])


def trip(i, m, w, T, dr, h=0.):
    """two half planes round the hole: a dent w wide and w high runs off as a round wave; what gap does it leave? 
    Exact stepping"""
    t, D0 = TH(m), rest(i, m, h); d0 = D0 * t / RH[i]; g = np.geomspace(D0 - 6, 400,
        2500); x = np.log(g * t / RH[i]); L = ELL[i] / RH[i]
    F = np.array([pull(i, t, d) + h - push(i, t, d) - 1 for d in g]); F = np.maximum(F,
        -50 * F.max()); n = int((T * 1.02 + w) / dr) + 4; r = np.arange(n) * dr
    v = r * np.where(r < w / 2, np.cos(PI * r / w) ** 2, 0); I = np.r_[0,
        np.cumsum((v[1:] + v[:-1]) / 2 * dr)]; s0, s1 = np.zeros(n), np.zeros(n); s1[1:-1] = (I[2:] - I[:-2]) / 2
    for k in range(1, int(T / dr)):
        M = min(n, k + int(w / 2 / dr) + 4); z = np.empty(M); z[1:] = d0 + s1[1:M] / r[1:M]; z[0] = z[1]
        a = -r[:M] * 4 / L * np.where(z > math.exp(x[-1]), h - 1. if h else -1., np.interp(np.log(np.maximum(z,
            math.exp(x[0]))), x, F))
        s2 = np.zeros(n); s2[1:-1] = s1[2:] + s1[:-2] - s0[1:-1]; s2[1:M - 1] += dr * dr / 2 * (a[2:] + a[:
            -2]); s0, s1 = s1, s2
    q = int(.2 * T / dr); return d0, float(np.median(d0 + s1[q:2 * q] / r[q:2 * q]))


def g14(mut=False):
    a, b = trip(0, ONE[0], 360 if not mut else 60, 700, .1), trip(0, ONE[0], 60, 700, .1); c, d = trip(0, 1.9, 360,
        1000, .25, 2.), trip(1, 1.9, 3100, 9000, 2.)
    dr = [2 * w * w * RH[i] / ELL[i] for i, w in ((0, 360), (1, 3100))]; put("drift", dr); put("open", a[1], "%.1g")
    return a[1] > .0029 and all(near(q[0], q[1], .05) for q in (b, c,
        d)), ("after the wave of a stroke, 360 r: smallest l, no second wave, the gap stands at %.4f r and grows "
            "(rest %.4f, hold ends 0.0029); a wave of 60 r does no harm; with a second wave %.3f (rest %.3f); "
            "largest l, 1.9 TeV %.4f (rest %.4f)") % (a[1], a[0], c[1], c[0], d[1], d[0])


def g15(mut=False):
    out = []
    for i, m in ((0, ONE[0]), (1, ONE[1])):
        t, D0, f, _ = well(i, m, 0.); g = np.geomspace(D0, 1000, 3000); F = np.array([f(d) for d in g]); I = np.r_[0,
            np.cumsum((F[1:] + F[:-1]) / 2 * np.diff(g))].max() * t
        ve = math.sqrt(8 * I / ELL[i]); ro = .75 * ELL[i] * ve; E = 3 * PI * C**4 * RH[i] ** 2 / (8 * G * ELL[i])
        out.append((ro / RH[i], 4 * PI / 3 * ro**3 * NEED[i] * I / E * (1 if not mut else 1e6)))
    put("patch", [x[0] for x in out]); put("cost", [x[1] for x in out])
    return out[0][1] < 1e-2 and out[1][
        1] > 10, ("a patch that goes on opening by itself: over %s r wide, at strength one; to open it takes %s "
            "of E") % (W["patch"], W["cost"])


CHECKS = [(n, f) for n, f in sorted(globals().items()) if re.fullmatch(r"g\d\d", n)]


def run(mut):
    good, t0 = 0, time.time()
    for n, f in CHECKS:
        try:
            ok, say = f(mut)
        except (ValueError, TypeError, ZeroDivisionError) as x:
            ok, say = False, "a sum inside failed: %s" % x
        hit = bool(ok) != mut; good += hit
        print(n, ("caught" if hit else "MISSED") if mut else ("ok" if hit else "BAD"), "" if mut else say, flush=True)
    print("%d of %d %s, %.0f s" % (good, len(CHECKS), "broken copies caught" if mut else "checks pass",
        time.time() - t0))
    return good == len(CHECKS)


def words():
    here = os.path.dirname(os.path.abspath(__file__)); page = open(os.path.join(here, "..",
        "CHECK-HOLDER-938.md")).read(); L = page.rstrip("\n").split("\n")
    long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]; m = page.split("**For M, in "
        "plain words.**")[1].split(); bad = []; n = 0
    for l in L:
        k = re.match(r"\| \*\*In `(.+?)`:\*\* \| (.*) \|$", l)
        if k:
            t = re.sub(r"\s+", " ", open(os.path.join(here, "..", k[1])).read())
            for o, a in re.findall(r"«(.+?)» → «(.*?)»(?= ·| \||$)", k[2] + " |"):
                n += 1; a = "Second reader: `CHECK-HOLDER-938.md`" if o.startswith("No second") else a; bad += [
                    ] if t.count(a) == 1 else [(k[1], t.count(a), a[:60])]
    print("lines %d (100), too long %s, For M %d words (130), quotes %d, not once: %s" % (len(L), long, len(m), n, bad))
    miss = {k: v for k, v in W.items() if v not in page}
    print("numbers from here in the page's own wording: %d; only in the script: %s" % (len(W) - len(miss), miss))
    return len(L) <= 100 and not long and len(m) <= 130 and not bad


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    ok = run(a == "--mutants")
    sys.exit(0 if ok and (a != "--words" or words()) else 1)
