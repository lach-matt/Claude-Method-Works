#!/usr/bin/env python3
"""check_pass_807.py -- second reader's own sums on PASS-807 (items 807 to 814).  Beside CHECK-PASS-807.md.

  exact:    K1 (sheet with their light at k, by their own units), K2 (rest's weight; brake on our sky), K7 (stress of
            matter that goes by an own metric, first order, flat, one clock at rest), K10 (814), K11 (step aslant)
  computed: K3, K4 (one round hole between two planes; own road: a light ray in flat drawing, Cartesian), K5 (hills),
            K6 (open tube: where it stands, light over it; layers), K8 (hand-over: unlike lines; a swept pattern)
  estimate: K9 (what two things can show each other, by their width), lengths and bills in K8
  READ:     676's law and its snap 1.4; l; walls' reach; 5e-8, 1e-10 (the page's tie); 1.3e-9, 2.0e-12 E for s a^3
  assumed:  how k goes back to 1 near a still face: 1 - k^2 = (1 - k_n^2) pace^2/(1 + (h/r)^2), h a free reach
  K12:      the page's table: rows by verdict, two sentences looked up in the record
Closed here, not used: how anything is read or sorted there; coupled sides; quiet states at a face.
Run: python3 check_pass_807.py [--selftest | --mutants]
"""
import csv
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.integrate import quad, solve_ivp  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)                                              # the record: this file sits in its lemmas/
KS = (0.9, 0.5, 0.31)
LP, ELL, REACH = 1.616255e-35, (0.667e-9, 10.607e-6), (1.53, 6.0)
SA3 = (1.3e-9, 2.0e-12)                                                 # s a^3 over E (READ, BRIDGE-790)
CLK = (2.2e28, 9.3e28)                                                  # a write in clocks (READ)


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------------------------------------ K1, K2: sheet and sky
def k1(mut=False):
    """rest energy k m c^2 by the shared joule, light k c, atoms as wide: their units, then E, time, G, our Earth"""
    out = {}
    for k in (*KS, .5**.5):
        s = 1 / k if not mut else 1.0                                   # their second (light crosses their metre)
        joule = k                                                       # their joule in ours: a rest energy
        kg = joule * s * s                                              # J s^2/m^2
        out[k] = (1 / joule, 1 / s, kg * s * s * k**4, k * k * s * s)   # E ; lasts ; G (k^4 by shared s) ; our Earth
    e, t, g, w = out[.5]
    return near(e, 2, 1e-9) and near(t, .5, 1e-9) and near(g, .5, 1e-9) and near(w, 1, 1e-9), "; ".join(
        "k %.2f: E %.2f, lasts %.2f, gravity %.2f, our Earth %.2f of 9.8" % (k, *v) for k, v in out.items())


def k2(mut=False):
    """3 H^2 (1 + 3 lam/2) = K (all weight): one growth for planes a hair apart, so their rest brakes us too"""
    lam = lambda k: 2 / 3 * (1 / k**2 - 1)
    brake = {k: 1 / (1 + 1.5 * lam(k)) for k in (*KS, .5**.5)}
    if mut:
        brake = {k: 1.0 for k in brake}
    rest = -1.5 * 2 / (1 + 1.5 * 2)                                      # the rest's own weight over matter's, lam = 2
    top = (1 / .9 - 1) / 1.5                                            # our sky right to a tenth (recalled)
    kmin = 1 / math.sqrt(1 + 1.5 * top)
    share = brentq(lambda w: 2 / 3 * .75 * w / (1 - w + .25 * w) - top, 0, 1)
    ok = near(brake[.5], .25, 1e-9) and near(rest, -.75, 1e-9) and near(kmin, .949, .001) and near(share, .133, .01)
    return ok, "with the rest that halves their sky's gravity, OUR sky reads %s of G at k = 0.9, 0.5, 0.31, 0.71; the " \
        "rest's own weight is %.2f of matter's; a tenth allows lam %.3f, so k over %.2f, or at k = 1/2 under %.2f of " \
        "all weight" % (", ".join("%.2f" % v for v in brake.values()), rest, top, kmin, share)


# ----------------------------------------------------------------------------------- K3, K4: one hole, two planes
def one(r):
    return 1.0


def kof(k, h):
    if h is None:                                                       # kept up to the face (a rest that falls in)
        return lambda r: k
    return lambda r: math.sqrt(1 - (1 - k * k) * (1 - 1 / r**2) / (1 + (h / r) ** 2))


def ray(T0, P, wt, push, L=400.):
    """a still plane = a ray in the flat drawing, index (1 - u) root(p^2 R^4 + p w P^2), u = 1/(4 rho^2)"""
    def lw(X, Z):
        q = X * X + Z * Z
        u = 1 / (4 * q)
        r, R = math.sqrt(q) * (1 + u), (1 + u) * X
        p = push(r)
        return .5 * math.log(p * p * R**4 + p * wt(r) * P * P)

    def g(s, y):
        X, Z, a = y
        q = X * X + Z * Z
        e, c = 1e-5 * math.sqrt(q), 1 / (2 * q * q * (1 - 1 / (4 * q)))
        gx = (lw(X + e, Z) - lw(X - e, Z)) / (2 * e) + X * c
        gz = (lw(X, Z + e) - lw(X, Z - e)) / (2 * e) + Z * c
        return [math.cos(a), math.sin(a), -math.sin(a) * gx + math.cos(a) * gz]
    y = [.5001 * math.cos(T0), .5001 * math.sin(T0), T0]
    X, Z, a = solve_ivp(g, [0, L], y, rtol=1e-8, atol=1e-10, method="LSODA").y[:, -1]
    q = X * X * math.tan(a)
    z = Z + q / X
    return z, (q - z / (2 * L)) * push(1e6)


_C = {}


def curve(P, wt, push, tag=None):
    if tag and (tag, P) in _C:
        return _C[tag, P]
    b = P * math.sqrt(wt(1.) / push(1.))
    if b >= 1.4:
        return None
    top, u = math.acos(math.sqrt(b / 1.4)), np.linspace(0, 1, 11)
    v = np.array([(0., 0.)] + [ray(x * top, P, wt, push) for x in u[1:]])
    c = PchipInterpolator(u, v[:, 0]), PchipInterpolator(u, v[:, 1])
    if tag:
        _C[tag, P] = c
    return c


def rests(wt, push, Ps):
    """all rests that hold: (gap, the hole's share of it from our side)"""
    out = []
    for P in Ps:
        o, t = curve(P, one, one, "ours"), curve(P, wt, push)
        if o is None or t is None:
            continue
        w = np.linspace(0, 1, 161)
        for u in np.linspace(.03, 1, 60):
            f = float(o[1](u))
            g = t[1](w) - f
            for i in np.nonzero(g[:-1] * g[1:] <= 0)[0]:
                v = brentq(lambda s: float(t[1](s)) - f, w[i], w[i + 1])
                a, b = float(o[0](u, 1)), float(t[0](v, 1))
                if f > 0 and a > 0 and b > 0 and float(o[1](u, 1)) / a + float(t[1](v, 1)) / b > 0:
                    out.append((float(o[0](u) + t[0](v)), float(o[0](u) / (o[0](u) + t[0](v)))))
    return out


def say(o):
    return "none" if not o else "%.2f at %.2f" % max(o)


def k3(mut=False):
    Ps, rows, r = (.6, .7, .8, .9, 1.0, 1.15), [], {}
    for k in (.9, .5):
        for h in (None, 0, 1, 3, 10):
            r[k, h] = rests(kof(k, h if not mut else 30), one, Ps)
        rows.append("k %.1f: kept %s; back to 1 over 0, 1, 3, 10 radii: %s" % (
            k, say(r[k, None]), ", ".join(say(r[k, h]) for h in (0, 1, 3, 10))))
    r71 = rests(kof(.5**.5, None), one, (.7, .8, .9, 1.0))
    at1 = [x[1] for x in r[.5, None] if .95 < x[0] < 1.05] or [0]
    a = max(rests(one, one, (.6,)))
    ok = near(a[0], 2, .01) and near(max(r[.5, None])[0], 1.42, .01) and near(max(r[.5, None])[1], .34, .04) \
        and max(r[.5, 10])[0] > 1.88 and max(r[.5, 10])[1] > .47 and max(r[.5, 3])[0] > 1.7
    return ok, "widest gap and the hole's place, plain push, alike %s. %s. k 0.71 kept: %s. At a gap of 1.0, k = 1/2 " \
        "kept: %.2f to %.2f" % (say([a]), "; ".join(rows), say(r71), min(at1), max(at1))


def k4(mut=False):
    ride, Ps = {}, (.7, .9, 1.1, 1.3)
    for k, h in ((.9, 0), (.8, 0), (.7, 0), (.5, 0), (.5, 3), (.9, 3)):
        kr = kof(k, h)
        ride[k, h] = rests(kr, (lambda r: kr(r) / k) if not mut else one, Ps)
    weak = {}
    for n, s, Ps in (("e", .31, (.3, .4, .5, .6, .7)), ("b", .2, (.2, .3, .4, .5, .6))):
        weak[n] = (rests(one, one, (.6,)), rests(one, lambda r: s, Ps),
                   rests(lambda r: kof(s, 0)(r) / s, lambda r: s, (.15, .2, .25, .3, .35, .4, .45)))
    ok = bool(ride[.9, 0]) and bool(ride[.8, 0]) and not ride[.7, 0] and not ride[.5, 0] and not ride[.5, 3] \
        and near(max(weak["e"][0])[1], .5, .01) and max(weak["e"][1])[0] < 1.8
    return ok, "push on their own metric and k back to 1: " + "; ".join(
        "k %.1f, over %d radii %s" % (*q, say(v)) for q, v in ride.items()) + ". Light as fast as strong: " + "; ".join(
            "%s(n) our push %s, push as weak too %s (k kept), %s (k back at once)" % (n, *(say(x) for x in v))
            for n, v in weak.items())


# --------------------------------------------------------------------------------------- K5, K6: light on its way
def layers(A, S, V, d, om, y):
    q2 = (om * om * S - V) / A
    q = np.sqrt(q2.astype(complex))
    c, s = np.cos(q * d), np.sin(q * d) / q
    for i in range(len(d)):
        y = np.array([c[i] * y[0] + s[i] / A[i] * y[1], -A[i] * q2[i] * s[i] * y[0] + c[i] * y[1]])
    return y


def wave(z):
    return np.exp(1j * z) * (1 + 1j / z), np.exp(1j * z) * (1j - 1 / z - 1j / z**2)


def hill(om, k, h, R=60., n=5000):
    """share over one hill, one lobe, light on an own metric (both swings alike there)"""
    kr, s = kof(k, h), np.linspace(math.log(1e-6), math.log(R - 1), n + 1)
    r = 1 + np.exp((s[1:] + s[:-1]) / 2)
    kk, N = np.array([kr(x) for x in r]), 1 - 1 / r**2
    f, g = wave(om * R / kr(R))
    y = layers((kk * N / (r - 1))[::-1], ((r - 1) / (kk * N))[::-1], ((r - 1) * 2 * kk / r**2)[::-1],
               np.diff(s)[::-1], om, np.array([f, -om * g]))
    return 1 / abs((y[0] - y[1] / (1j * om)) / 2) ** 2


def k5(mut=False):
    rec = [100 * hill(w, 1, 0) ** 2 for w in (.85, 1.03, 1.2)]
    ours = hill(1.03, 1, 0)
    home = {k: [100 * (1 - ours * hill(1.03, k if not mut else 1, h)) for h in (None, 0, 3, 10)] for k in KS}
    ok = near(rec[0], 81.3, .003) and near(rec[1], 95.5, .003) and near(rec[2], 98.8, .003) \
        and all(near(home[k][1], v, .02) for k, v in zip(KS, (3.9, 3.0, 2.9)))
    shift = math.log(hill(1.03, .5, 0) / ours)
    return ok, "over both hills %.1f, %.1f, %.1f. Sent home, k kept / back over 0, 3, 10 radii: " % tuple(rec) + \
        "; ".join("%.2f: %.1f / %.1f, %.1f, %.1f" % (k, *v) for k, v in home.items()) + \
        ". Row RL's 35.8 clocks move by %.2f through the lower hill" % shift


def neck(a, P, w, mu):
    """open tube, waist a on their side, lines P (theirs weigh w <= 1), a skin of edge mu on our side: gap, skin"""
    Bo, Bt = P * P, w * P * P
    Q2 = a**4 + Bt

    def f(r):
        return math.sqrt(max(r**4 + Bo - Q2, 0)) - math.sqrt(max(r**4 + Bt - Q2, 0)) - 2 * mu * r
    if f(a) <= 0:
        return None
    rs = brentq(f, a, 80 * a)

    def high(B, lo, hi):
        def g(x):
            return 2 * x * math.sqrt(Q2 / max((lo + x * x) ** 4 + B - Q2, 1e-300))
        top = math.sqrt(hi - lo) if hi else 1
        return quad(g, 0, top, limit=200)[0] + (0 if hi else quad(g, 1, np.inf, limit=200)[0])
    return high(Bt, a, None) + high(Bt, a, rs) + high(Bo, rs, None), rs


def over(P, k, rs, swing=1, om=1.03, R=45., n=4000):
    """share sent home in the tube with waist 1; swing 1: electric side along the lines; 2: the other, sheet at rest"""
    Bo, Bt = P * P, k * P * P

    def leg(B, lo, hi, m):
        x = np.linspace(0, math.sqrt(hi - lo), m + 1)
        y = (x[1:] + x[:-1]) / 2
        r = lo + y * y
        return r, 2 * y * np.diff(x) / np.sqrt(1 - (1 + Bt) / (r**4 + B))
    a, b, c = leg(Bt, 1., R, n), leg(Bt, 1., max(rs, 1 + 1e-9), 200), leg(Bo, max(rs, 1 + 1e-9), R, n)
    r, d = np.r_[a[0][::-1], b[0], c[0]], np.r_[a[1][::-1], b[1], c[1]]
    th = np.arange(len(r)) < n + 200
    kk, p = np.where(th, k, 1.), np.sqrt(1 + np.where(th, Bt, Bo) / r**4)
    if swing == 1:
        A, S, V = kk * p, p / kk, 2 * kk / (r * r * p)
    else:
        A, S, V = kk / p, 1 / (kk * p), 2 * kk / (r * r * p**3)
    f, g = wave(om * R / k)
    y = layers(A, S, V, d, om, np.array([f, -om * g]))
    f, g = wave(om * R)
    M = np.array([[np.conj(f), f], [om * np.conj(g), om * g]])
    a, b = np.linalg.solve(M, y)
    return 100 * abs(b / a) ** 2


def k6(mut=False):
    alike = [over(b, 1, 1.) for b in (1., 1.25, 1.5)]
    turn, page, mend = {}, {}, {}
    for k in KS:
        for mu in (.05, .3):
            bs = np.linspace(.6, 1.6, 41)                               # their field at the waist, lines kept (P = 1)
            v = [neck(math.sqrt(math.sqrt(k) / b), 1., k, .8 * mu) for b in bs]
            v = [(x[0], b) for x, b in zip(v, bs) if x]
            turn[k, mu] = min(v)[1] if v else None                      # the gap is least here: it stands above only
            for P, box in ((1.25, page), (1.25 / math.sqrt(k) if not mut else 1.25, mend)):
                g = neck(1., P, k, mu)
                rs = g[1] if g else 1.
                box[k, mu] = (math.sqrt(k) * P, P / rs**2, over(P, k, rs), over(P, k, rs, 2))
    ok = near(alike[0], 23.9, .01) and near(alike[1], .85, .02) and .9 <= turn[.5, .05] <= 1.05 \
        and page[.5, .3][0] < turn[.5, .3] and page[.31, .3][0] < turn[.31, .3] \
        and all(mend[k, m][0] > 1.2 and mend[k, m][1] < 1.4 for k in KS for m in (.05, .3)) \
        and near(page[.5, .3][2], 9.3, .02) and max(mend[k, m][2] for k in (.5, .31) for m in (.05, .3)) < 7.5

    def row(box, k):
        return "%.2f: waist field %.2f, home %.1f, %.1f (other swing %.1f, %.1f)" % (
            k, box[k, .05][0], box[k, .05][2], box[k, .3][2], box[k, .05][3], box[k, .3][3])
    return ok, "alike %.1f, %.1f, %.1f home at b = 1, 1.25, 1.5. The tube stands only over a waist field of %.2f, " \
        "%.2f (k 0.5), %.2f, %.2f (0.31). The page's: %s. With 1/root k as many lines: %s; our field at the skin at " \
        "most %.2f" % (*alike, turn[.5, .05], turn[.5, .3], turn[.31, .05], turn[.31, .3],
                       "; ".join(row(page, k) for k in KS), "; ".join(row(mend, k) for k in KS),
                       max(v[1] for v in mend.values()))


# ---------------------------------------------------------------------------- K7: what gravity feels of their matter
def k7(mut=False):
    k, v, c = sp.symbols("k v c", positive=True)
    g = sp.symbols("a:f")
    up = sp.Matrix([[g[0], g[1], g[2]], [g[1], g[3], g[4]], [g[2], g[4], g[5]]])
    flat = dict(zip(g, (-1, 0, 0, 1, 0, 1)))
    lo = sp.Matrix([-1, 0, 0]) / sp.sqrt(-up[0, 0])                     # the clock is held, its norm goes with gravity's
    hat = up + (1 - 1 / k**2) * (up * lo) * (up * lo).T

    def stress(p, m2):
        L = -k / (2 * sp.sqrt(-up.det())) * ((p.T * hat * p)[0] + m2)
        t = sp.zeros(3)
        for (i, j), s in zip(((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)), g):
            t[i, j] = t[j, i] = sp.simplify(sp.diff(L, s).subs(flat)) * (-2 if i == j else -1)
        return sp.simplify(t / t[0, 0])

    def null(t):                                                        # along a ray of gravity's, c = cos to the beam
        return sp.simplify(t[0, 0] + 2 * c * t[0, 1] + c * c * t[1, 1] + (1 - c * c) * t[2, 2])
    light = stress(sp.Matrix([-1, 1 / k, 0]), 0)
    dust = stress(sp.Matrix([-1, v / k**2, 0]), 1 / k**2 - v**2 / k**4)
    if mut:
        light = sp.Matrix([[1, -1, 0], [-1, 1, 0], [0, 0, 0]])
    steady = sp.simplify(null(light).subs(c, 1) - 2 * (1 - 1 / k))
    x = 1 / k - k                                                       # what the rest adds in a wave along the beam
    whole = sp.simplify(null(light + sp.Matrix([[0, x, 0], [x, -k * x, 0], [0, 0, -k * x]])) - (c - k) ** 2)
    slow = brentq(lambda s: float(null(dust).subs({c: 1, k: .5, v: s})), .01, .45)
    kick = [q for q in (1 - 1 / z for z in KS)], [1 - z for z in KS]
    hold = [max(abs(q) for q in kick[0]) / (w * s) for w, s in zip(CLK, SA3)]
    return steady == 0 and whole == 0 and near(slow, .134, .01) and max(hold) < 2e-17, \
        "their light's null sum along itself, steady beam: 2(1 - 1/k) of its weight, %s; their matter at k = 1/2 is " \
        "below nought from %.2f c on; a wave along the beam with its rest: (cos - k)^2, never below. The page's kick " \
        "%s E/c; with what the rest takes, wide beam, %s; over a write %.0e, %.0e of the hold's push s a^2" % (
            ", ".join("%.2f" % (2 * (1 - 1 / z)) for z in KS), slow, ", ".join("%.2f" % q for q in kick[0]),
            ", ".join("+%.2f" % q for q in kick[1]), *hold)


# ------------------------------------------------------------------------------------------------- K8: the hand-over
def k8(mut=False):
    def lines(k, theirs):                                               # ours so strong that both lights keep step
        return math.sqrt((1 + theirs**2) / k**2 - 1)
    f = (5e-8, 1e-10)                                                   # out of step by f: a half gets over (READ)
    b1 = lines(.9, .1)
    off = math.sqrt(1.01) / .9 / math.sqrt(1 + b1 * b1) - 1 if not mut else .1
    share = 1 / (1 + (off / f[1]) ** 2)
    least = brentq(lambda k: lines(k, .1) - 1.4, .4, .9)
    rate = 2 * math.pi / math.log(100)                                  # a swept pattern: all but 1 in 100 over

    def go(z, y):
        return [-1j * (rate * z / 2 * y[0] + y[1]), -1j * (y[0] - rate * z / 2 * y[1])]
    left = abs(solve_ivp(go, [-80, 80], np.array([1, 0], complex), rtol=1e-8, atol=1e-10).y[0, -1]) ** 2
    long = [[2 / rate * 2 * (1 / k - 1) / (q / 2) / (math.pi / 2) / 2 for q in f] for k in KS]
    ok = share > .99 and near(least, .584, .01) and left < .02
    return ok, "k = 0.9: lines of %.2f here and 0.10 there keep step, %.4f over; works down to k = %.2f, where ours " \
        "snap. Below: a line pattern swept along the way, %.3f left behind; for colours 1 to 3 it is %s hand-over " \
        "lengths long" % (b1, share, least, left, "; ".join("%.0e, %.0e (k %.2f)" % (*v, k)
                                                            for v, k in zip(long, KS)))


# ------------------------------------------------------------------------------------------- K9: two grains, or one?
def k9(mut=False):
    """the least change of distance that two things of width r can show: r x gravity's own shake at that width"""
    rows, ok = [], True
    for l, q in zip(ELL, REACH):
        l5 = (LP**2 * l) ** (1 / 3)
        a = q * l5
        l8 = (LP**2 * 2 * l * a**3 / 15) ** (1 / 6)
        small, mid = l8**3 / a**2, l5**1.5 / math.sqrt(a)
        at = l5**1.5 / math.sqrt(l if not mut else a)
        ok &= near(at, LP, 1e-9) and l8 > small > LP and mid > LP
        rows.append("as wide as l8 %.0e, as the walls' reach %.0e to %.0e, as l and wider %.2f" % (
            l8 / LP, small / LP, mid / LP, at / LP))
    return ok, "in l_P: " + "; ".join(rows)


# --------------------------------------------------------------------------------- K10: one Planck beat for all (814)
def k10(mut=False):
    """l^2 = g k by their own metre; t = root(g/k) by their own second, over their clocks' pace by the shared one"""
    def way(g, k, pace):
        return math.sqrt(g * k), math.sqrt(g / k), math.sqrt(g / k) / pace, g * k, 1 / (k * pace)
    rows, half, quarter = [], .5**.5, .5
    cases = {"square, beside us": (1, .5, 1), "a bend of its own, k = g": (half, half, 1),
             "deeper, k = g": (half, half, half**.5), "leak a half, deeper, k = g": (quarter, quarter, half),
             "deeper, bulk as it is": (.5, 1 if not mut else .9, half)}
    v = {n: way(*c) for n, c in cases.items()}
    for n, (l, t, ts, g, e) in v.items():
        rows.append("%s: length %.2f, beat own %.2f, shared %.2f, light %.2f, still gravity %.2f, E %.2f" % (
            n, l, t, ts, cases[n][1], g, e))
    plain = v["deeper, bulk as it is"]                                  # their metre over the shared second: k x pace
    ok = near(v["deeper, k = g"][1], 1, 1e-9) and near(plain[2], 1, 1e-9) and near(plain[0], half, 1e-9) \
        and near(v["deeper, k = g"][4], 1.68, .01)
    steps = [.25 / s for s in (1, .5, .25)]                             # a(n): strength x k = 1/4, l = k
    return ok, "; ".join(rows) + ". In the bulk as it is light runs at l_n per one shared beat, exact. a(n) by l = k: " \
        "%.2f, %.2f, %.2f at strength 1, 1/2, 1/4; depth for g = 0.71: %.2f l" % (*steps, math.log(1 / half) / 2)


def k11(mut=False):
    """a sharp step of speed alone, strength alike, light aslant: both swings"""
    n = 100000
    th = (np.arange(n) + .5) * math.pi / 2 / n
    wt, rows, ok = 2 * np.sin(th) * np.cos(th) * math.pi / 2 / n, [], True

    def home(x, k):                                                     # eps = mu = 1/k beyond the step
        c1, c2 = np.cos(x), np.sqrt((1 - (k * np.sin(x)) ** 2).astype(complex))
        z = 1.0 if not mut else k                                       # wave resistance beyond over here
        return abs((z * c1 - c2) / (z * c1 + c2)) ** 2, abs((c1 - z * c2) / (c1 + z * c2)) ** 2
    for k in KS:
        a, b = home(th, k)
        back = home(th, 1 / k)[0]
        head = home(np.array([1e-9]), k)[0][0]
        ok &= np.allclose(a, b) and head < 1e-15
        rows.append("%.2f: at 45, 60 degrees %.1f, %.1f, evenly from all sides %.1f; theirs to us %.0f" % (
            k, *(100 * home(np.array([math.radians(q)]), k)[0][0] for q in (45, 60)), 100 * np.sum(a * wt),
            100 * np.sum(back * wt)))
    return ok, "home of 100, both swings alike, head on 0: " + "; ".join(rows)


# ------------------------------------------------------------------------------------------------------ K12: the table
def k12(mut=False):
    with open(os.path.join(D68, "PASS-807.tsv"), encoding="utf-8") as f:
        t = list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
    rows = [r for r in t if r[0].startswith("row ")]
    n = [sum(r[2] == v for r in rows) for v in ("stands", "wants a word", "wants a new sum")]
    square = sorted(r[0].replace("row ", "") for r in rows if "(l_n/l_P)^2" in r[3])
    files = {r[1].split(" ")[0] for r in t if r[0] == "length" and r[2] != "stands"}

    def tidy(p):
        return re.sub(r"\s+", " ", open(os.path.join(D68, p), encoding="utf-8").read().replace("*", ""))
    said = "551's smallest length is the smallest that two things can show each other" in tidy(
        "M-RULINGS-2026-10-03.md")
    now = 1 / .3  # a blueshift where the clocks' pace is 0.3
    ratio = (1 / .3 / 1.0) / (1 / .5)                                   # by their clocks: k is 1 there, 1/2 far off
    page = os.path.join(D68, "CHECK-PASS-807.md")
    lines = open(page, encoding="utf-8").read().split("\n")[:-1] if os.path.isfile(page) else []
    wide = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    ok = n == [81, 18, 0] and said and near(ratio / now, .5 if not mut else 2, 1e-9) and len(lines) <= 110 and not wide
    return ok, "%d stand, %d a word, %d a new sum; the square law is written out in %s; Planck length to reword in " \
        "%d files; a blueshift by their own clocks is %.1f of the shared one, not 2; my page: %d lines, too long: %s" % (
            *n, ", ".join(square), len(files), ratio / now, len(lines), wide or "none")


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12]


def main():
    t0, bad, mutants = time.time(), 0, "--mutants" in sys.argv
    for f in CHECKS:
        ok, text = f(mutants)
        good = bool(ok) != mutants
        bad += not good
        name = f.__name__.upper()
        print("%s %s" % (name, "caught" if good else "NOT CAUGHT") if mutants
              else "%s %s: %s" % (name, "ok" if good else "FAILS", text))
    print("%s in %.0f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
