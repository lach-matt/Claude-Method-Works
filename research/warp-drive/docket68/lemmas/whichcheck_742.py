#!/usr/bin/env python3
"""whichcheck_742.py -- item 742, second hand on WHICH-742.md ("is the corridor the bounce or the one face?").
Own code and own routes; nothing of the record or of which_742.py is imported.  The page is CHECK-742.md, part B.

Units: the mouth's radius r_h = 1, a clock = r_h/c, pull E = 1 unit of mass function.  w = least sphere / mouth.
ds2 = -f dt2 + dx2/f + R2 dOmega_3, R2 = x2 + w2, y = R2 - 1, b2 = 1 - w2.  COLD(A): f = y3/((1+y)(A+y2)); page: A = 1.
K1 pull through any closed surface.  K2 spin.  K3 all at once.  K4 the clocks.  K5 the slack.  K6 the cold shape's
stress and weight.  K7 its inside.  K8 crowding at a face of order three.  K9 what is stirred up, counted in quanta.
K10 the other half of it, met by the README.  K11 edges and one moment.  K12 the cell.  K13 natural numbers.
K14 QB's mean shape pushed out.  K15 the turn's surface.  K16 how blue the README must be.
COMPUTED: all of these.  READ in the record: the glow of one clock 6.4e-29 E; N = 2.5e28; the writes; QB's closed form
(BOUNCE-PROOF L6); the natural x_b 0.27 to 1; what a natural turn stirs, 2e-8 E a clock (STIRRED-734).
RECALLED: Myers and Perry's hole; the area-against-weight theorem.  ASSUMED: field theory near a face; light on our
plane only; a passing lump changes f by its share over R2, as in FACE-END-726.
Run: python3 whichcheck_742.py [--selftest | --mutants]                                          (each under a minute)
"""
import math
import sys
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import gamma, hyp1f1, zeta

warnings.filterwarnings("ignore")
N, LN2, LAM = 2.5e28, math.log(2), 6.4e-29
S, E = N * LN2, 1.5 * N * LN2 / (2 * math.pi)                                       # E in hbar c/r_h
RL = (4 * S / (2 * math.pi ** 2)) ** (1 / 3)                                         # the mouth in smallest lengths
WR = {"charges": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
X, w = sp.symbols("x w", positive=True)


def k1(mut=False):
    # empty and still, ANY shape: the lapse n obeys D2 n = 0, so its flow through every closed surface is the same
    r, q = sp.symbols("r q", positive=True); f = 1 - 1 / r ** 2 + (q / r ** 4 if mut else 0)
    flow = sp.simplify(r ** 3 * sp.diff(f, r) / 2)                      # sqrt(g) g^rr dn/dr; at a face: k times area
    y = X ** 2 + w ** 2 - 1; fc = y ** 3 / ((1 + y) * (1 + y ** 2)); R = sp.sqrt(X ** 2 + w ** 2)
    fl = sp.lambdify((X, w), R ** 3 * sp.diff(fc, X) / 2)
    at, far = fl(.8, .6), fl(1e4, .6)
    ks = [1 / a for a in (1., .7, .3)]                                             # k = pull/area; area <= the round one
    return sp.diff(flow, r) == 0 and abs(at) < 1e-12 and abs(far - 1) < 1e-3 and min(ks) == 1, \
        "k x area = the pull, for a mouth of any shape in empty stillness, so k is never nought nor below 1; the " \
        "cold bounce's face gives %.0f of its pull, what is round it all" % at


def k2(mut=False):
    # Myers-Perry: (r2+a2)(r2+c2) = mu r2, area ~ (r2+a2)(r2+c2)/r = 1 (N bits), k = (r4-a2c2)/(r (r2+a2)(r2+c2))
    a = .25 ** (1 / 3); r = a if not mut else 1.1 * a
    k = (r ** 4 - a ** 4) / (r * (r * r + a * a) ** 2); area = (r * r + a * a) ** 2 / r; mu = 4 * a * a
    J = S / (2 * math.pi)                                                          # extreme: S = 2 pi J in each plane
    one = [k ** -.5 for k in (2.6e-25, 1.5e-29)]                               # spin along our plane only: k = (E0/E)^2
    m = 5.; rr = 1 / m; aa = m - rr * rr; k1p = rr / (rr * rr + aa)
    t = [(65 / math.sqrt(p / E)) ** (2 / 3) for p in (1e-2, 1e-5)]                  # its own light spins it off cold
    return abs(k) < 1e-12 and abs(area - 1) < 1e-12 and abs(k1p - 1 / m ** 2) < 1e-12 and abs(J / N - .1103) < 1e-3, \
        "a spinning mouth is empty outside and cold: two equal spins, J = %.2e each (%.3f N), %.2f E; spin along our " \
        "plane alone needs %.0e to %.0e E; its own light warms it after some %.0e to %.0e clocks" % (
            J, J / N, mu, *one, *t)


def burst(t):
    """least energy, over E, of light that carries the README in t clocks through a disc of aim 2: our plane, the bulk"""
    a = (4 / 3) * (math.pi ** 2 / 60) * 16 * math.pi; c = 5 * (8 / 3) / (2 * math.pi) * 1.25 * 24 * zeta(5)
    return .75 * S * (S / (a * t)) ** (1 / 3) / E, .8 * S * (S / (c * t)) ** .25 / E


def k3(mut=False):
    p, b = burst(64. if not mut else 1e60)
    own = [brentq(lambda t: burst(t)[i] - t * t, 1, 1e9) for i in (0, 1)]          # longer than its own hole's radius
    return 5e8 < p < 2e9 and 2e6 < b < 1e7 and min(own) > 64, \
        "all of it within 64 clocks: %.0e E on our plane, %.0e E in the bulk; such light sits inside its own hole " \
        "unless it lasts %.0e or %.0e clocks" % (p, b, *own)


def clocks(width, q_shape=False, lam=LAM):
    """clocks from the sphere 1.5 till the glow (k2 a clock) has shifted the colour twofold; by quadrature on the ray"""
    if not q_shape:
        b = math.sqrt((1 - width) * (1 + width)); top = math.sqrt(2.25 - width ** 2) - b
        y = lambda z: z * (2 * b + z)
        spoil = lambda s: LAM * b * b * quad(lambda q: 2 * (1 + y(math.exp(q))) / y(math.exp(q)) ** 2 * math.exp(q), s,
                                             math.log(top), limit=500, epsrel=1e-8)[0]
        s = brentq(lambda s: math.log(spoil(s)), -79, -1)
        return quad(lambda q: 2 * (1 + y(math.exp(q))) / y(math.exp(q)) * math.exp(q), s, math.log(top), limit=500)[0]
    g = np.exp(np.linspace(-75, math.log(.5), 3000)); R = 1 + g; f = g * (2 + g) / R ** 2
    H = np.array([hq((r / width) ** 2) for r in R]); u = 2 * g / (f * np.sqrt(H)); v = u / (R ** 2 * f); dl = np.diff(
        np.log(g))[0]
    T, I = (np.cumsum(((q[1:] + q[:-1]) / 2 * dl)[::-1]) for q in (u, v))
    return float(np.interp(0, np.log(LAM * hq(1 / width ** 2) * I), T))


Y0 = math.sqrt(2) * gamma(.75) / math.sqrt(math.pi)


def hq(s):
    """QB's mean shape: 1/g_RR = f h, h = (Y Y')2 where Y/Y0 = s = (R/w)2"""
    if s > 300:
        return 1.
    T = brentq(lambda T: hyp1f1(-.25, .5, -T * T) - s, 0, 1e6)
    return (Y0 * Y0 * hyp1f1(-.25, .5, -T * T) * T * hyp1f1(.75, 1.5, -T * T)) ** 2


def k4(mut=False):
    ws = (4.4e-5, .5, .9, .99, .9999); got = [clocks(v if not mut else .999) for v in ws]
    q = [clocks(v, True) for v in ws]; page = (64, 75, 149, 455, 4400); pq = (64, 64, 97, 333, 3300)
    near = lambda a, b: all(abs(i - j) < 2 + .03 * j for i, j in zip(a, b))
    part = [math.log(4 / F) for F in (4e-8, 2e-8)]                                  # K10 for k = 1: F sinh(t)/2 = 1
    return near(got, page) and near(q, pq) and 17 < part[0] < part[1] < 20, "colours off twofold after " + ", ".join(
        "%.0f (%.0f)" % v for v in zip(got, q)) + "; but the natural bounce's own stirred light does it after %.0f to " \
        "%.0f" % tuple(part)


def k5(mut=False):
    out = []
    for n, T in WR.items():
        x = brentq(lambda x: math.log(LAM * T / 2) + math.log(math.sinh(x) / x - 1), 1e-6, 300)
        old = 2 * math.asinh(1 / math.sqrt(LAM)) / T
        out.append((x / T, (x / T) ** (2 if not mut else 1) / 2, old ** 2 / 2))
    ok = all(abs(math.log10(o[1] / p)) < .15 for o, p in zip(out, (3e-50, 7e-57, 1e-58)))
    return ok and 1e-48 < out[0][2] < 2e-48, "1 - w below " + ", ".join("%.1e" % o[1] for o in out) + "; one clock of " \
        "glow alone gives 726's " + ", ".join("%.1e" % o[2] for o in out)


def einstein():
    """-G^t_t, G^x_x, G^th_th for f(x), R(x), from the metric itself"""
    t, a, c, e = sp.symbols("t a c e"); f, R = sp.Function("f")(X), sp.Function("R")(X); co = [t, X, a, c, e]
    g = sp.diag(-f, 1 / f, R ** 2, R ** 2 * sp.sin(a) ** 2, R ** 2 * sp.sin(a) ** 2 * sp.sin(c) ** 2)
    gi, d, n = g.inv(), sp.diff, range(5)
    G = [[[gi[i, i] * (d(g[i, j], co[k]) + d(g[i, k], co[j]) - d(g[j, k], co[i])) / 2 for k in n] for j in n] for i in n]
    ric = [sum(d(G[i][j][j], co[i]) - d(G[i][j][i], co[j]) + sum(G[i][i][m] * G[m][j][j] - G[i][j][m] * G[m][j][i]
                                                                for m in range(5)) for i in range(5)) * gi[j, j]
           for j in range(3)]
    ric = [sp.simplify(v) for v in ric]; s = sp.simplify(ric[0] + ric[1] + 3 * ric[2])
    return [sp.simplify(v) for v in (s / 2 - ric[0], ric[1] - s / 2, ric[2] - s / 2)], f, R


def k6(mut=False):
    (rho, px, ps), f, R = einstein(); y = X ** 2 + w ** 2 - 1; Rc = sp.sqrt(1 + y)
    fc = y ** 3 / ((1 + y) * (1 + y ** 2))
    if mut:
        fc = y / (1 + y)
    put = lambda q: sp.lambdify((X, w), q.subs({f: fc, R: Rc}).doit())
    r, p, s = put(rho), put(px), put(ps); null = sp.simplify((rho + px + 3 * f * sp.diff(R, X, 2) / R)) == 0
    face = [v(.8, .6) for v in (r, p, s)]; x = np.linspace(.801, 30, 200001); den = r(x, .6); neg = x[den < 0]
    side = (den + s(x, .6)).min(); first = math.hypot(neg[0], .6) if len(neg) else 0
    heavy = sp.limit(sp.simplify((1 + y) * (1 - fc * sp.diff(Rc, X) ** 2)), X, sp.oo)
    return null and abs(face[0] - 3) < 1e-9 and abs(face[1] + 3) < 1e-9 and abs(face[2] + 1) < 1e-9 and sp.simplify(
        heavy - 1 - w ** 2) == 0 and side < 0, "at the face density 3, pull 3, side pull 1 (over 8 pi G r_h2); null " \
        "energy -3 w2/R4 along every ray, everywhere; density below nought from R = %.2f on, least %.3f; " \
        "sideways null broken too (%.2f); it weighs 1 + w2" % (first, den.min(), side)


def fcold(x, v, A=1.):
    y = x * x + v * v - 1; return y ** 3 / ((1 + y) * (A + y * y))


def k7(mut=False):
    b = .8; fall = lambda e: quad(lambda x: 1 / math.sqrt(e * e - fcold(x, .6)), -b, b, limit=400, points=(-.79, .79))[0]
    one, slow = fall(1.), [fall(10. ** -n) for n in (3, 4, 5)]; p = math.log10(slow[2] / slow[1])
    y1 = lambda x: (x * x + .36 - 1) / (x * x + .36)                               # the glowing bounce: no such wait
    hot = [quad(lambda x: 1 / math.sqrt(e * e - y1(x)), -b, b, limit=400)[0] for e in (1e-4, 1e-6)]
    return one < 2 * b and abs(p - (1 / 3 if not mut else 0)) < .03 and abs(hot[1] / hot[0] - 1) < .01, \
        "light: %.1f along the ray, no waiting; a faller %.2f clocks; a slow one waits as (1/e)^%.2f without end, " \
        "where the glowing bounce allows %.2f at the most" % (2 * b, one, p, hot[1])


def k8(mut=False):
    c = 8 * .8 ** 3; z, lz = 1., []
    sol = solve_ivp(lambda t, z: -c * z ** (3 if not mut else 2) / 2, (0, 1e8), [.05], method="LSODA", rtol=1e-10,
                    atol=1e-18, t_eval=[1e6, 1e8])
    zz = sol.y[0]; f = c * zz ** 3; power = math.log(f[0] / f[1]) / math.log(100)
    stray = (E / (8 * math.sqrt(c))) ** (2 / 3); slack = (1.46e-29 / (3 * .8)) ** 1.5
    turned = (2.5 / (.025 / 9.3e28 * math.sqrt(c))) ** .4
    return abs(power - 1.5) < .01 and 3e17 < stray < 5e17 and 5e-45 < slack < 3e-44 and 1e12 < turned < 3e12, \
        "what is let go piles up as t^%.2f (one face: t^2); a stray quantum ends it after %.0e clocks, 2.5 %% of E " \
        "turned back in a write after %.0e; the weight must be right to %.0e" % (power, stray, turned, slack)


def beta2(kind, v, ls, om, hf=.4, K=45., n=2500, A=1.):
    """|beta|2 of light on our plane stirred up between the faces.  The share B of the turned wave obeys
    dB = -2i th' B + q a, q = O'/2O, O2 = om2 - l(l+1) f/R2, th' = O/f, followed on a path bent into the
    lower half of the x plane, where the turned wave can be read however small it is."""
    b = math.sqrt((1 - v) * (1 + v)); h = hf * b; l = np.array(ls, float)[:, None]
    L, om = np.broadcast_arrays(l * (l + 1), np.array(om, float)[None, :]); phi = math.atan(2 * hf)

    def g(x):
        y = x * x - b * b; f = y / (1 + y); fp = 2 * x / (1 + y) ** 2
        if kind == "cold":
            k = y * y / (A + y * y); f, fp = f * k, fp * k + f * 4 * x * y * A / (A + y * y) ** 2
        O = np.sqrt(om * om - L * f / (1 + y))
        return O / f, -L * (fp / (1 + y) - 2 * x * f / (1 + y) ** 2) / (4 * O * O)
    t, wt = np.polynomial.legendre.leggauss(60)
    th = sum(q * h / 2 * -1j * g(-1j * h * (s + 1) / 2)[0] for s, q in zip(t, wt))
    if kind == "cold":
        d = np.sqrt(om * math.sin(2 * phi) / (8 * b ** 3 / A * K)) / math.sqrt(b * b + 4 * h * h)
    else:
        d = np.exp(-K * b / (om * phi))
    T = np.arctanh(1 - np.clip(d, 1e-9, .6)); dt = -2 * T / n; tau = T.copy()

    def rhs(tau, Y):
        s = np.tanh(tau); p, q = g(b * s - 1j * h * (1 - s * s)); J = (b + 2j * h * s) * (1 - s * s)
        return np.array([(-2j * p * Y[0] + q * Y[1]) * J, q * Y[0] * J, p * J])
    s = np.tanh(T); p, q = g(b * s - 1j * h * (1 - s * s)); Y = np.array([q / (2j * p), np.ones_like(p), 0 * p])
    for i in range(n):
        a1 = rhs(tau, Y); a2 = rhs(tau + dt / 2, Y + dt / 2 * a1); a3 = rhs(tau + dt / 2, Y + dt / 2 * a2)
        a4 = rhs(tau + dt, Y + dt * a3); Y = Y + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4); tau = tau + dt
        if i == n // 2 - 1:
            mid = Y[2].copy()
    s = np.tanh(tau); p, q = g(b * s - 1j * h * (1 - s * s))
    return np.nan_to_num(np.abs((Y[0] - q / (2j * p) * Y[1]) * np.exp(2j * (th + Y[2] - mid))) ** 2)


def stirred(v, hf=.4, A=1., lo=1e-3):
    """quanta and energy (hbar c/r_h) stirred up in a clock on one side, cold shape"""
    ls = np.arange(1, 7); om = np.geomspace(lo, 25, 60)
    g = 2 * (2 * ls + 1)[:, None] * beta2("cold", v, ls, om, hf, A=A)
    return tuple(np.trapezoid(g * om ** p, np.log(om), axis=1).sum() / 2 / math.pi for p in (1, 2))


def pile(v, F, t, A=1.):
    """what the README's light, let in t clocks after the opening, meets of a steady flux F (over E) hugging face two"""
    c = 8 * (1 - v * v) ** 1.5 / A; return .4 * F * math.sqrt(c) * t ** 2.5


ROWS = {}


def table():
    if not ROWS:
        for v, hf in ((.3, .12), (.5, .3), (.58, .4), (.6, .4), (.8, .4), (.9, .4), (.95, .4), (.953, .4),
                      (.956, .4), (.959, .4)):
            ROWS[v] = stirred(v, hf)
    return ROWS


def k9(mut=False):
    a, b = (beta2("BB", v, [1], [1.13])[0, 0] for v in (.5, .9))                      # CHECK-735 has .8964, 1.063e-4
    r = table(); gone = [E / r[v][1] for v in (.5, .58)]
    vs = (.95, .953, .956, .959); lq = [-math.log(r[v][0]) for v in vs]
    need = [float(np.interp(math.log(T), lq, vs)) for T in WR.values()]
    if mut:
        need = [.3, .52, .58]                                                      # the page's own least widths
    enough = all(stirred(v)[0] * T < 2 for v, T in zip(need, WR.values())); slow = stirred(.6, .3, 160.)[0]
    return abs(a - .8964) < 1e-3 and abs(b / 1.063e-4 - 1) < .01 and 8e27 < gone[0] < 2e28 and enough and slow < 1e-29, \
        "by 'E is gone' the page's widths hold (E gone after %.0e at 0.5, %.0e at 0.58); quanta a clock %.0e at 0.6, " \
        "%.0e at 0.9; less than one in a write needs w above %.3f, %.3f, %.3f; with a slow inside (A = 160) %.0e at " \
        "0.6" % (
            *gone, r[.6][0], r[.9][0], *need, slow)


def k10(mut=False):
    c = 8 * .8 ** 3; t = 1e9; z = 1 / math.sqrt(c * t)
    y = lambda q: -q * (1.6 - q); f = lambda q: y(q) ** 3 / ((1 + y(q)) * (1 + y(q) ** 2))     # q: from face two inward
    full = 2 * quad(lambda s: math.exp(s) / (f(math.exp(s)) ** 2 * (1 + y(math.exp(s)))), math.log(z), math.log(.5),
                    limit=500)[0]
    out = {}
    for v in (.6, .8, .9, .95):
        q, en = table()[v]; F = en / E; T = (1 / pile(v, F, 1.)) ** .4
        out[v] = max(T, 1 / q) if not mut else E / en
    ok = abs(full / pile(.6, 1., t) - 1) < .01 and 1e11 < out[.6] < 2e12 and out[.9] < 1e20
    return ok, "the other half of what is stirred up hugs face two from within, and all later light crosses it: " \
        "the way out ends after " + ", ".join("%.0e clocks (w %.2f)" % (T, v) for v, T in out.items())


def k11(mut=False):
    def creep(x0, v=.6):
        g = lambda t, x: [fcold(x[0], v) / 2]
        return solve_ivp(g, (0, 1e7), [x0], method="LSODA", rtol=1e-9, atol=1e-12).y[0, -1]
    inn, out = creep(0. if not mut else .81), creep(-2.); x = np.linspace(-60, 60, 200001)
    flat = 2 - fcold(x, .6)                                                        # v = x is a moment: ds2 = (2-f) dx2
    # both kinds of ray cross it once: v = const once; the other has dx/dv = f/2 < 1 along it
    return abs(inn + .8) < 1e-3 and abs(out + .8) < 1e-3 and flat.min() > 1 and (fcold(x, .6) / 2).max() < 1, \
        "light the other way creeps up on face two from within (%.4f) and from position n (%.4f) at a finite length: " \
        "an edge there if it stands for good, none on the README's way; v = x is one moment for all of it" % (inn, out)


def k12(mut=False):
    y = X ** 2 + w ** 2 - 1; kinds = {"charged, cold end": (y / (1 + y)) ** 2, "cold room": y ** 2 / (1 + y + y ** 2),
                                      "cold bounce": y ** 3 / ((1 + y) * (1 + y ** 2)), "glowing": y / (1 + y)}
    b = sp.sqrt(1 - w ** 2); marks = {}
    for n, f in kinds.items():
        glow = sp.simplify(sp.diff(f, X).subs(X, b)) != 0; trapped = f.subs({X: 0, w: sp.Rational(3, 5)}) < 0
        marks[n] = ((1, int(glow), 1, 0), bool(trapped), sp.limit((1 - f) * (1 + y), X, sp.oo))
    if mut:
        marks["cold bounce"] = marks["glowing"]
    three = [marks[n] for n in ("charged, cold end", "cold room", "cold bounce")]
    end = sp.series(kinds["cold bounce"].subs(w, 1), X, 0, 8).removeO()
    return all(m[0] == (1, 0, 1, 0) for m in three) and [m[1] for m in three] == [False, False, True] and \
        three[1][2] == 1 and sp.simplify(end - X ** 6) == 0, "one cell (1,0,1,0) holds three: the record's charged " \
        "one and a neutral 'cold room' y2/(1+y+y2), with a still place between two cold faces and nothing stirred, " \
        "and the cold bounce, trapped between; at w = 1 the cold bounce is x^6, not 741's x^2"


def k13(mut=False):
    xh = math.sqrt(72) / RL ** 2; nat = [(xh / xb) ** .25 for xb in (1, .27)]
    bits = [2 * math.pi ** 2 / (4 * LN2) * (math.sqrt(72) / xb) ** 1.5 for xb in (1, .27)]
    cost, vac = 4 * nat[0] ** 2, [RL ** -3 * v ** -6 for v in (nat[0], 1)]
    fold, short = [], []
    for n in bits:                                                                  # E ~ r2, k2 = 1.83 (r/r0-1)
        e = 1.5 * n * LN2 / (2 * math.pi); fold.append(2 * e / (LAM * E * 1.8278))
        short.append((.5 * 1.8278 / 2 / e) ** 2 / 3.6556)
    ok = 4.3e-5 < nat[0] < 4.5e-5 and abs(bits[0] - 176) < 1 and abs(bits[1] - 1254) < 5 and 7e-9 < cost < 9e-9
    return ok and .03 < vac[0] < .05 and 2e-28 < vac[1] < 4e-28 and min(fold) > (50 if not mut else 1e9), \
        "w %.2e to %.2e; %.0f to %.0f bits; 4 w2 E = %.0e E; a quantum source gives %.2f and %.0e of it; the ageing " \
        "bounce nears w = 1 only as e^(-t/%.0f) to e^(-t/%.0f), and whole quanta stop it %.0e to %.0e short" % (
            *nat, *bits, cost, *vac, *fold, *short)


def k14(mut=False):
    s1 = 1 + 1e-6; slope = hq(s1) / (s1 - 1); R = np.concatenate([np.linspace(1.0001, 3, 1500), [10., 17.]])
    m = np.array([r * r * (1 - (1 - r ** -2) * (hq(r * r) if not mut else 1 - r ** -2)) for r in R])
    near = R < 3.01; hi, lo = R[near][m[near].argmax()], R[near][m[near].argmin()]
    return abs(2 * slope - 3.6556) < 1e-3 and abs(m[-1] - 1) < .01 and 1.1 < hi < 1.16 and 1.4 < lo < 1.46, \
        "k2 = %.3f (1-w); weight %.3f E far off, %.2f E at R = %.2f, %.2f E at %.2f, so density below nought between " \
        "them" % (2 * slope, m[-1], m[near].max(), hi, m[near].min(), lo)


def k15(mut=False):
    # at the turn both kinds of light neither open nor close (R' = 0): it is extremal, though least in time
    R = sp.sqrt(X ** 2 + w ** 2); f = fcold(X, w); opening = sp.diff(R, X).subs(X, 0 if not mut else sp.Rational(1, 5))
    second = sp.simplify(sp.diff(R, X, 2).subs(X, 0) * -f.subs(X, 0)).subs(w, sp.Rational(3, 5))
    return opening == 0 and second > 0, "the turn has no opening either way, so it is a surface of the kind that " \
        "counts, by the first form of the rule; it is least in time (%.2f), which the second form forbids" \
        % float(second)


def blue(T, cut=63.):
    """least W/E of light with N bits in T clocks when every lane used turns back less than e^-cut"""
    om = np.arange(.1, 60, .05); t, q = np.polynomial.legendre.leggauss(80)
    a = (t + 1) * math.pi / 4; q = q * math.pi / 4
    lanes = np.zeros_like(om)
    for l in range(1, 90):
        L = l * (l + 1.); y0 = np.sqrt(np.maximum(4 - L / om ** 2, 0))[:, None]; y = y0 * np.sin(a)
        dip = np.sqrt(np.maximum(om[:, None] ** 2 - L / (4 - y * y + 1e-300), 0)) * y0 * np.cos(a)
        lanes += 2 * (2 * l + 1) * (4 * (dip * q).sum(1) > cut)

    def both(b):
        n = 1 / np.expm1(np.minimum(b * om, 600)); u = T * .05 / (2 * math.pi) * lanes
        return (u * ((1 + n) * np.log1p(n) - n * np.log(n))).sum(), (u * n * om).sum()
    return both(math.exp(brentq(lambda z: math.log(both(math.exp(z))[0] / S), -6, 4)))[1] / E


def k16(mut=False):
    got = [blue(T, 63. if not mut else 1.) for T in WR.values()]
    return all(abs(g / p - 1) < .05 for g, p in zip(got, (16.4, 5.4, 4.5))), "%.1f E (charges' write), %.1f E, %.1f " \
        "E; the page prints the last two" % tuple(got)


CHECKS = [("K%d" % (i + 1), fn) for i, fn in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15,
                                                        k16))]


def main():
    mut = "--mutants" in sys.argv or "--selftest" in sys.argv; bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok; line = "%-3s %s  %s" % (n, "ok " if ok else "BAD", note)
        if mut:
            hit = not fn(True)[0]; bad += not hit; line += "  [mutant %s]" % ("caught" if hit else "NOT CAUGHT")
        print(line, flush=True)
    print("%d checks%s, %d bad" % (len(CHECKS), ", a mutant each" if mut else "", bad)); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
