#!/usr/bin/env python3
"""tops_1059.py: every printed top on an extra pull, turned into what the bulk's layout can't be (item 1059, T).
Reads ../tops_1059.tsv. --selftest runs t01 to t21; --mutants runs the broken copies; --table prints the page's numbers.
Words: top = the most extra pull a print still allows, as a part of Newton's; strength w and weight m of a wave: the
pull on our plane is Newton's times 1 + sum w exp(-m r). Room N = integral of the pace cubed over the hidden way, by
light's count, both sides (one wide way). numpy, scipy; one thread."""
import csv, math, os, sys
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, linprog, minimize, minimize_scalar, nnls
from scipy.special import gamma, j1, jv, y1, yv

PI, MUT = math.pi, set()
HERE = os.path.dirname(os.path.abspath(__file__))
G, HBAR, C0, KB, EPS0 = 6.6743e-11, 1.054572e-34, 2.99792458e8, 1.380649e-23, 8.8541878e-12
HC = 1.973269804e-16                       # GeV m
MPL = 2.435323e18                          # reduced Planck weight, GeV


def k(name, good, bad):
    return bad if name in MUT else good


# ---- the table -------------------------------------------------------------------------------------------------------
def load():
    d = {}
    with open(os.path.join(HERE, "..", "tops_1059.tsv")) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            d.setdefault(r["source"], []).append((float(r["reach_m"]), float(r["top_over_newton"])))
    return {s: np.array(sorted(v)) for s, v in d.items()}


C = load()
NOT_IN_SUM = ("galaxies", "S0-2", "Mars'", "1987A", "LHC", "old neutron")   # single numbers, or not a weighing
SUM = [s for s in C if not any(t in s for t in NOT_IN_SUM)]


def cur(s):
    return C[[q for q in C if s in q][0]]


def top(c, lam):
    """printed top at a reach; nothing drawn there = no reading = infinity"""
    lam = np.atleast_1d(lam).astype(float)
    v = np.exp(np.interp(np.log(lam), np.log(c[:, 0]), np.log(c[:, 1])))
    v[(lam < c[0, 0] * .999) | (lam > c[-1, 0] * 1.001)] = np.inf
    return v


# ---- one wide way: waves of the even bend, of thick turns, of a place that steps the bend, of a plain box -----------
def thin(m, l):
    """strength on our plane for each unit of weight, even bend l, plane without thickness, like sides"""
    x = m * l
    return k("thin", 8, 6) / (3 * PI**2 * m) / (j1(x)**2 + y1(x)**2)


def lncosh(x):
    x = np.abs(x)
    return x + np.log1p(np.exp(-2 * x)) - math.log(2)


def pace(kind, w, l):
    """F = 1/pace by light's count; slope 1/l far in; the turn is w wide. sine: cos^2 hill, four: fourth-power hill,
    both exactly so when w << l"""
    if kind == "sine":
        return (lambda z: 1 + w / l * lncosh(z / w)), (lambda z: np.tanh(z / w) / l), \
               (lambda z: np.cosh(np.minimum(z / w, 300.))**-2. / (w * l)), 18 * w
    return (lambda z: 1 + w / l * (lncosh(z / w) + np.tanh(z / w)**2 / 4)), \
           (lambda z: 1.5 * (np.tanh(z / w) - np.tanh(z / w)**3 / 3) / l), \
           (lambda z: 1.5 * np.cosh(np.minimum(z / w, 300.))**-4. / (w * l)), 18 * w


def room(kind, w, l):
    F, _, _, ze = pace(kind, w, l)
    z = np.linspace(0, ze, 4001)
    return 2 * (np.trapezoid(F(z)**-3., z) + l / (2 * F(np.array([ze]))[0]**2))


def thick(kind, w, l, m):
    """strength per weight for a thick turn: even wave from our plane out (Numerov), two Bessel waves beyond"""
    F, F1, F2, ze = pace(kind, w, l)
    m = np.atleast_1d(m).astype(float)
    n = int(max(900, ze * m.max() * 6))
    h = ze / n
    z = np.arange(n + 1) * h
    f = F(z)
    U = 15 / 4 * (F1(z) / f)**2 - 1.5 * F2(z) / f
    K = m[None, :]**2 - U[:, None]
    c = h * h / 12
    um, u = np.ones_like(m), 1 - K[0] * h * h / 2 + (K[0]**2 - 2 * (K[1] - K[0]) / h**2) * h**4 / 24
    for i in range(1, n):
        ub, um, u = um, u, (2 * (1 - 5 * c * K[i]) * u - (1 + c * K[i - 1]) * um) / (1 + c * K[i + 1])
    up = ((1 + 2 * c * K[n]) * u - (1 + 2 * c * K[n - 2]) * ub) / (2 * h)
    x = m * l * f[n - 1]
    g, gp = um / np.sqrt(x), up / m / np.sqrt(x) - um / (2 * x**1.5)
    a = PI * x / 2 * (g * .5 * (yv(1, x) - yv(3, x)) - gp * yv(2, x))
    b = PI * x / 2 * (gp * jv(2, x) - g * .5 * (jv(1, x) - jv(3, x)))
    return 4 / 3 * room(kind, w, l) / (2 * (a * a + b * b))


_D = {}


def delta(kind, s, r):
    """extra pull (in the potential) at r, in units of l, for a turn s wide"""
    key = (kind, round(s, 9), tuple(sorted(MUT)))
    if key not in _D:
        t = np.linspace(-4.5 * math.log(10), 3 * math.log(10), 420)
        m = np.exp(t)
        if kind == "thin":
            d = thin(m, 1.)
        else:
            d = np.full(len(m), 4 / 3 * room(kind, s, 1.) / PI)
            lo = np.where(m <= min(6 / s, 1e3))[0]
            for b in np.array_split(lo, 6):
                d[b] = thick(kind, s, 1., m[b])
        tt = np.linspace(t[0], t[-1], 6000)
        dd = np.exp(CubicSpline(t, np.log(d))(tt))
        R = np.logspace(-3.2, 3.2, 200)
        mm = np.exp(tt)
        v = np.array([np.trapezoid(dd * mm * np.exp(-mm * x), tt) + dd[-1] * math.exp(-mm[-1] * x) / x for x in R])
        _D[key] = CubicSpline(np.log(R), np.log(v))
    return np.exp(_D[key](np.log(np.atleast_1d(r))))


def cut_lines(l, D, kmax):
    """a hard end at D by light's count: weights and strengths of the waves"""
    f = lambda m: jv(1, m * (D + l)) * yv(1, m * l) - yv(1, m * (D + l)) * jv(1, m * l)
    g = np.linspace(1e-3 / D, (kmax + 1) * PI / D, kmax * 60)
    v = f(g)
    ms = [brentq(f, g[i], g[i + 1]) for i in range(len(g) - 1) if v[i] * v[i + 1] < 0][:kmax]
    N, w, s = l * (1 - (1 + D / l)**-2.), [], np.linspace(0, D, 2000)
    for m in ms:
        a, b = yv(1, m * l), -jv(1, m * l)
        h = (m * (s + l))**2 * (a * jv(2, m * (s + l)) + b * yv(2, m * (s + l)))
        w.append(4 / 3 * N / (2 * np.trapezoid((1 + s / l)**-3. * (h / h[0])**2, s)))
    return np.array(ms), np.array(w)


# ---- the sum rule ----------------------------------------------------------------------------------------------------
def rule_loose(c, dens):
    t = np.linspace(math.log(c[0, 0]), math.log(c[-1, 0]), 3000)
    lam = np.exp(t)
    return np.trapezoid(dens(1 / lam) / lam / top(c, lam), t)


def rule_lines(c, m, w):
    return float(np.sum(np.asarray(w) / top(c, 1 / np.asarray(m))))


def ell(name):
    return 10**brentq(lambda t: rule_loose(cur(name), lambda m: thin(m, 10**t)) - 1, -9, 12)


def box_room(name):
    """room N of the plain box that a printed curve still allows (least of its crossings)"""
    c = cur(name)

    def f(t):
        L = 10**t / 2
        n = np.arange(1, int(L / (PI * c[0, 0])) + 3)
        return rule_lines(c, n * PI / L, np.full(len(n), k("boxw", 8 / 3, 2.))) - 1
    x = np.linspace(-5.5, 0, 1500)
    v = np.array([f(t) for t in x])
    return 10**x[np.where((v[:-1] < 0) & (v[1:] >= 0))[0][0]]


def all_light(lmin, lmax=1e13, want=False):
    """the most strength that all waves of reach lmin to lmax can have together: a linear programme and its dual"""
    g = np.logspace(math.log10(lmin), math.log10(lmax), max(3, int(40 * math.log10(lmax / lmin)) + 1))
    T = np.array([top(C[s], g) for s in SUM])
    env = T.min(axis=0)
    A = np.where(np.isfinite(T), env / T, 0)
    sc = env.max()
    r = linprog(-env / sc, A_ub=A, b_ub=np.ones(len(SUM)), method="highs")
    y = -r.ineqlin.marginals
    return (-r.fun * sc, sc, g, r.x * env, y * sc, A, env) if want else -r.fun * sc


# ---- n like ways: the crossing pace 1/(1 + sum|z|/l) -----------------------------------------------------------------
def room_cross(n, l):
    return (2 * l)**n / math.factorial(n + k("roomn", 1, 0))


def ell_from_room(n, N):
    return (N * math.factorial(n + 1))**(1 / n) / 2


def room_collider(n, tev):
    """room from the bulk's scale: M_Pl^2 = R^n M_D^(n+2), room (2 pi R)^n"""
    return (2 * PI)**n * MPL**2 / (tev * 1e3)**(n + 2) * HC**n


LHC = {2: 11.2, 3: 8.5, 4: 7.1}            # TeV, 95 (2102.10874, table 10)
SN_R = {2: HC * 1e9 / .6, 3: HC * 1e9 / 500}        # radius of flat like ways, 1987A (2510.18975, abstract)


# ---- the checks: rows (what, mine, expected, tolerance as a part; or a bool) ----------------------------------------
def t01():
    """many waves, one weighing: signal = sum of parts, so sum w/top <= 1. Two plates, pressure by two roads"""
    rng = np.random.default_rng(1)
    m, w = rng.uniform(.1, 5, 7), rng.uniform(0, 2, 7)
    d, t = 1., 2.
    U = lambda s, mm, ww: 2 * PI * np.sum(ww * np.exp(-mm * s) / mm)          # two sheets, from the sum of waves
    P = lambda mm, ww: quad(lambda z: U(d + z, mm, ww) - U(d + z + t, mm, ww), 0, t)[0]
    whole, parts = P(m, w), sum(P(m[i:i + 1], w[i:i + 1]) for i in range(7))
    smax = k("linear", whole, whole * .5)
    tops = np.array([smax / P(m[i:i + 1], np.ones(1)) for i in range(7)])
    return [("whole over the sum of its parts", whole / parts, 1, 1e-9), ("sum of w/top at the limit", np.sum(w / tops), 1, 1e-9)]


def t02():
    """pull near less pull far is over nought for every weight, and falls off at both ends"""
    x = np.logspace(-4, 2, 400)
    g = lambda q: (1 + q) * np.exp(-q)
    s = g(x) - g(k("nearfar", 5, .2) * x)
    return [("least of near less far", bool(s.min() >= 0), True, 0), ("light waves drop out as m^2", s[0] / (x[0]**2 * 12), 1, 1e-3)]


def t03():
    """the even bend by each printed curve"""
    return [("Wuhan 2020, um (record 14.5; its reader 14.1)", ell("Wuhan 2020") * 1e6, 14.1, .01),
            ("Seattle 2020, um (28; 27)", ell("Seattle 2020") * 1e6, 27.0, .01), ("Seattle 2007, um (21)", ell("Seattle 2007") * 1e6, 20.2, .01),
            ("Wuhan 2012, um (44)", ell("Wuhan 2012") * 1e6, 37.0, .02), ("Indiana 2016, m (0.38)", ell("Indiana") , .50, .02),
            ("far law over 2/3r^2 at r = 300", delta("thin", 0, 300.)[0] * 300**2 * 1.5, 1, .002),
            ("near law over 4/(3 pi r) at .003", delta("thin", 0, .003)[0] * .003 * 3 * PI / 4, 1, .004)]


def fall(kind, n=700, zmax=14.):
    z = (np.arange(n) + .5) * zmax / n
    A = {"even": (1 + z)**-3., "round": (1 + z * z)**-1.5, "steps": np.where(z < 1, 1., np.where(z < 3, .5, np.where(z < 6, .1, 1e-9))),
         "box": np.where(z < 3, 1., 1e-12), "late": 1 / (1 + np.exp(4 * (z - 2.5))), "dip": np.where(z < 1, 1., np.where(z < 2, .2, np.where(z < 4, .9, 1e-9))),
         "bump": np.where(z < 1, 1., np.where(z < 2, 3., 1e-9))}[kind]
    return z, A


def kernel(kind, r):
    """N x (wave spread at our place after r): 1 + sum of strengths, straight from the walker's matrix"""
    z, A = fall(kind)
    h = z[1] - z[0]
    half = np.sqrt(A[1:] * A[:-1]) if kind != "box" else np.where((A[1:] > .5) & (A[:-1] > .5), 1., 0.)
    d = np.zeros(len(z))
    d[:-1] += half / h**2
    d[1:] += half / h**2
    e, v = eigh_tridiagonal(d / A, -half / h**2 / np.sqrt(A[1:] * A[:-1]))
    p = v[0]**2 / (h * A[0])
    L = np.sum(A) * h / A[0]
    e = np.sqrt(np.maximum(e, 0))
    return L, np.array([L * np.sum(p * np.exp(-e * x)) for x in np.atleast_1d(r)])


def t04():
    """of all paces nowhere quicker than ours, with one and the same room, the plain box pulls least (proof on the page)"""
    r = np.array([.5, 1., 2., 4., 8.])
    out = []
    for s in ("even", "round", "steps", "late", "dip", k("falls", "box", "bump")):
        L, q = kernel(s, r)
        out.append((s + ": least of pull over box, less one", bool(np.min(q * np.tanh(PI * r / (2 * L))) > .985), True, 0))
    L, q = kernel("box", r)
    return out + [("the box itself, by both roads", q[2] * math.tanh(PI * r[2] / (2 * L)), 1, .004)]


def t05():
    """so each curve gives a top on the room, whatever the hill"""
    b = {s: box_room(s) for s in ("Seattle 2020", "Wuhan 2020", "Seattle 2007")}
    return [("Seattle 2020, um", b["Seattle 2020"] * 1e6, 187, .01), ("Wuhan 2020, um", b["Wuhan 2020"] * 1e6, 256, .01),
            ("Seattle 2007, um", b["Seattle 2007"] * 1e6, 274, .01), ("a flat ring's radius, um (print 30)", b["Seattle 2020"] * 1e6 / 2 / PI, 29.8, .01)]


def t21():
    """Seattle's printed curve is a positive reading of the pull at some distances, so the box rule may be used on it"""
    c = cur("Seattle 2020")
    r = np.logspace(-5, -1.5, 300)
    A = np.exp(-r[None, :] / c[:, :1]) * c[:, 1:]
    x = nnls(A, np.ones(len(c)))[0]
    f = A @ x
    N = 10**brentq(lambda u: np.sum(x * 4 / 3 * (1 / np.tanh(PI * r / 10**u) - 1)) * k("read", 1, 3) - 1, -6, -2)
    i = np.where(x > 1e-9 * x.max())[0]
    return [("worst misfit under a fifth", bool(f.min() > .8 and f.max() < 1.2), True, 0), ("nearest distance read, um", r[i[0]] * 1e6, 60, .05), ("farthest, um", r[i[-1]] * 1e6, 169, .05),
            ("room by it, um", N * 1e6, 187, .01)]


def t06():
    """all waves together, by reach: a programme, and its dual as the proof"""
    want = {1e6: 1.1e-5, 1e2: 2.5e-3, 1e-2: 3.0e-3, 1e-3: 4.8e-3, 3e-4: 8.9e-3, 1e-4: .032, 5.2e-5: .37, 3.86e-5: .99, 1e-5: 3.0e3, 1e-6: 5.9e6, 1e-7: 1.0e11, 1e-8: 1.4e18}
    out = []
    for l, v in want.items():
        W, one, g, x, y, A, env = all_light(l, want=True)
        out.append(("reach over %.3g m: together" % l, W, v, .03))
        if l in (1e-3, 1e-4):
            y = np.maximum(y, 0) * k("dual", 1, 2)
            for i in range(len(env)):                    # mend the solver's last digits: then y.A >= env everywhere,
                lack = env[i] - y @ A[:, i]              # and sum y is a proved bound
                y[np.argmax(A[:, i])] += max(lack, 0)
            out.append(("its dual, a proved bound, over it", y.sum() / W, 1, 1e-5))
    return out


def t07():
    """n like ways: rooms, and l by collider, star, balance"""
    q = [quad(lambda s, n=n: s**(n - 1) / math.factorial(n - 1) * (1 + s)**-(n + 2.), 0, np.inf)[0] * 2**n / room_cross(n, 1.) for n in (1, 2, 3, 4)]
    l = {n: ell_from_room(n, room_collider(n, LHC[n])) for n in LHC}
    s = {n: ell_from_room(n, (2 * PI * SN_R[n])**n) for n in SN_R}
    return [("room, %d ways, sum over formula" % (i + 1), v, 1, 1e-6) for i, v in enumerate(q)] + \
        [("LHC, two ways, um", l[2] * 1e6, 29.5, .01), ("LHC, three, nm", l[3] * 1e9, .914, .01), ("LHC, four, pm (record 5.4)", l[4] * 1e12, 5.35, .01),
         ("1987A, two, um", s[2] * 1e6, 2.53, .01), ("1987A, three, nm", s[3] * 1e9, 3.58, .01), ("balance, two, um", ell("Wuhan 2020") * 1e6 / math.sqrt(2), 9.97, .01),
         ("three ways at 0.667 nm: bulk's scale, TeV", 8.5 * (l[3] / .667e-9)**.6, 10.3, .01)]


def t08():
    """a place that steps the bend hard, D away by light's count: the largest l that both balances leave"""
    W, S = cur("Wuhan 2020"), cur("Seattle 2020")

    def f(t, D):
        m, w = cut_lines(10**t, D, max(3, int(D / (PI * 6e-6)) + 2))
        return max(rule_lines(c, m, w) for c in (W, S)) - 1
    out = []
    for D, v in ((1000, 14.2), (500, 17.1), (300, 26.8), (200, 48.9), (100, 511)):
        out.append(("D = %d um: l under, um" % D, 10**brentq(lambda t: f(t, D * k("far", 1e-6, 2e-6)), -6.5, -1, xtol=1e-4) * 1e6, v, .01))
    return out + [("D = 90 um: any l will do", bool(f(-1, 90e-6) < 0), True, 0)]


def t09():
    """thick turns: room, far pull = l^3/room, and what the balances leave"""
    W, S = cur("Wuhan 2020"), cur("Seattle 2020")

    def worst(kind, w, l):
        v = []
        for c in (W, S):
            t = np.linspace(math.log(c[0, 0]), math.log(c[-1, 0]), 160)
            lam = np.exp(t)
            v.append(np.trapezoid(thick(kind, w / l, 1., l / lam) * l / lam / top(c, lam), t))
        return max(v) - 1
    lm = lambda kind, s: 10**brentq(lambda t: worst(kind, s * 10**t, 10**t), -7.2, -3.5, xtol=1e-3) * 1e6
    far = delta("sine", 1., 300.)[0] * 300**2 * 1.5 * room("sine", 1., 1.)
    a, b = lm("sine", 1.), lm("four", 1.)
    c, d = lm("sine", 100.), lm("four", 100.)
    return [("far pull x room / l^3, width l", k("farlaw", far, far * room("sine", 1., 1.)), 1, .02), ("cos^2 hill as wide as the bend: l under, um", a, 19.4, .01),
            ("fourth-power hill", b, 18.1, .01), ("round top: root of width x l, um", 10 * c, 70, .02), ("the same, fourth power", 10 * d, 85.5, .02),
            ("its room, um", room("sine", 100., 1.) * c, 117, .02)]


def misfit(d, r, models, start, step=.3):
    f = lambda p: np.max(np.abs(d - models(p, r)))
    if len(start) == 1:
        return min((minimize_scalar(lambda a: f([a]), bounds=(x - .15, x + .15), method="bounded", options=dict(xatol=1e-7)).fun for x in np.linspace(-.6, .9, 9)))
    return minimize(f, start, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-13, maxiter=400)).fun


WID = np.round(np.logspace(-1.2, .6, 37), 6)


def sine_any(s, r):
    x, X = math.log(s), np.log(WID)
    i = int(np.clip(np.searchsorted(X, x) - 2, 0, len(X) - 4))
    Y = [np.log(delta("sine", WID[j], r)) for j in range(i, i + 4)]
    L = [np.prod([(x - X[i + b]) / (X[i + a] - X[i + b]) for b in range(4) if b != a]) for a in range(4)]
    return np.exp(sum(p * q for p, q in zip(L, Y)))


def numbers(s, r1):
    """first, second, third number at distances from r1 up (in l): the pull; what no l can hide of the turn's width;
    what no l and no width can hide of the hill's kind. In parts of Newton's pull"""
    r = np.logspace(math.log10(r1), math.log10(min(30 * r1, 1e3)), 60)
    d = delta("four", s, r)
    two = misfit(d, r, lambda p, q: delta("thin", 0, q * math.exp(-p[0])), [0.])
    three = misfit(d, r, lambda p, q: sine_any(min(max(s * math.exp(p[1]), WID[0]), WID[-1]), q * math.exp(-p[0])), [0., -.4])
    return d[0], two, three


def t10():
    """first, second and third number of a turn, by distance"""
    a, b, c = numbers(1., 1.), numbers(1., 3.), numbers(1., 10.)
    e = math.log(b[1] / c[1]) / math.log(10 / 3)
    return [("first at r = l, width l", a[0], .248, .01), ("second", a[1], .0115, .03), ("third", a[2], 7.9e-5, .1),
            ("second fades as r to the minus", k("fade", e, e - 2), 3.7, .1), ("third at 3 l", b[2], 3.0e-6, .15),
            ("narrow turns: second at r = l goes by the width to the", math.log(numbers(.1, 1.)[1] / numbers(.05, 1.)[1]) / math.log(2), 2.8, .05),
            ("narrow turn, a tenth of l: second at r = l", numbers(.1, 1.)[1], 8.1e-5, .05), ("and at r = its width", numbers(.1, .1)[1], .0287, .05)]


def t11():
    """the same numbers told for each l and distance: the pull itself"""
    out = []
    for l, r, v in ((10.607e-6, 3e-4, 8.2e-4), (10.607e-6, 1e-5, .28), (1e-6, 1e-5, 6.1e-3), (1e-7, 1e-6, 6.1e-3), (1.2e-8, 1e-6, 9.5e-5), (.667e-9, 1e-7, 3.0e-5), (.667e-9, 1e-8, 2.8e-3)):
        out.append(("bend %.3g m at %.0e m" % (l, r), delta("thin", 0, r / l)[0], v, .03))
    return out


SKY, GRAIN = 4.4e26, 1.616e-35


def t12():
    """how many bits: l alone, and the curve by powers of ten"""
    dec = lambda a, b: math.log10(a / b)
    whole, left = dec(SKY, GRAIN), dec(14.1e-6, GRAIN)
    return [("powers of ten, sky to the Planck length", whole, 61.4, .002), ("left for l", left, 29.9, .005), ("bits had", math.log2(whole / left), 1.04, .01),
            ("bits by ten times nearer", math.log2(left / (left - k("ten", 1, 2))), .049, .02),
            ("one wave as strong as Newton's: cut, powers of ten, 1e13 m to 39 um", dec(1e13, 3.86e-5), 17.4, .01),
            ("four like ways: bits", math.log2(whole / dec(5.35e-12, GRAIN)), 1.39, .01)]


def t13():
    """how many numbers a curve of pulls can hold: shrink of a ripple in log weight, |Gamma(1/2 + iq)|"""
    shrink = lambda q: math.sqrt(PI / math.cosh(PI * q))
    num = lambda e: 2 * brentq(lambda q: shrink(q) / shrink(0) - e, 0, 200) * math.log(10) / (2 * PI)
    m = np.linspace(-40, 6, 400001)
    q = 1.3
    I = np.trapezoid(np.exp(m / 2 - np.exp(m)) * np.exp(1j * q * m), m)
    step = math.exp(k("price", PI**2 / (2 * math.log(10)), PI / 2))
    return [("shrink, sum over formula", abs(I) / shrink(q), 1, 1e-3), ("numbers to a power of ten at 1 in 100", num(1e-2), 2.3, .02),
            ("at 1 in 10,000", num(1e-4), 4.5, .02), ("one more costs, times finer", num(1e-4 / step) - num(1e-4), 1, .01), ("that is", step, 8.5, .01)]


def plates(l, d, t, rho=19300.):
    """extra pressure by the far law, Newton's own, for two like plates"""
    return 4 * PI / 3 * G * rho**2 * l**2 * math.log((d + t)**2 / (d * (d + 2 * t))), 2 * PI * G * rho**2 * t * t


def t14():
    """amounts for small bodies"""
    e, n = plates(1e-6, 2e-5, 2e-5)
    rho, l, d, t = 19300., 1e-6, 2e-5, 2e-5
    U = lambda s: 2 * PI * G * rho**2 * (2 * l * l / 3) / s
    direct = quad(lambda z: U(d + z) - U(d + z + t), 0, t)[0]
    shake = math.sqrt(4 * KB * 300 * .01 * (2 * PI / 600) / 3000 / 86400)
    return [("extra pressure, sum over formula", direct / e, 1, 1e-6), ("same at 1 um and 20 um", plates(1e-6, 1e-6, 1e-6)[0] / e, 1, 1e-9),
            ("share, over (l/gap)^2", e / n * 400 * k("share", 1, 3), .1918, .001), ("1 um bend on 10 cm^2, N", e * 1e-3, 3.0e-17, .02),
            ("1 kg and 10 g at 5 cm, N", G * .01 / .0025, 2.67e-10, .01), ("warm balance of 10 g, a day, N", shake, 8.2e-17, .03),
            ("1 mV over 50 um on 10 cm^2, N", EPS0 * 1e-6 / 2 / (5e-5)**2 * 1e-3, 1.77e-12, .01),
            ("Casimir over Newton, 1 um plates and gap", PI**2 * HBAR * C0 / 240 / 1e-24 / plates(1e-6, 1e-6, 1e-6)[1], 8.3e9, .02)]


def t15():
    """stand-ins: what an even bend adds there against what may hide"""
    near = lambda l, r: delta("thin", 0, r / l)[0] if r / l > 1e-3 else 4 * l / (3 * PI * r)
    w4 = 4 / 3 * 2.5**0 * room_cross(4, 5.35e-12) * gamma(2.5) / PI**2.5 / (1e-19)**4
    return [("neutrons, 0.1 nm, l 10.607 um: adds", near(10.607e-6, 1e-10), 4.5e4, .01), ("may hide over it", top(cur("neutrons"), 1e-10)[0] / near(10.607e-6, 1e-10), 3.6e17, .05),
            ("four like ways of 5.35 pm at 1e-19 m add", k("four", w4, w4 * 1e3), 1.1e29, .05)]


def t16():
    """gravity's own waves by the star of 1987: strength of all that weigh under its warmth, one wide way"""
    N, T = 2 * PI * 163., 30e-3 / HC
    F = lambda y: 2 * y**.11 * math.exp(-1.045 * y)
    W = 4 / 3 * N / PI * T * quad(F, 0, np.inf)[0] / F(1)
    return [("room N, km (record 1.0)", N / 1e3, 1.02, .01), ("all waves of reach over 7 fm, together", k("star", W, W * 30), 1.7e17, .1)]


def t17():
    """the sum rule against a print's own word: Wuhan's top on a pull that fades as r^-3, 7.5e-5 at 1 mm at 68 in 100"""
    own = math.sqrt(1.5 * 7.5e-5) * 1e-3 * math.sqrt(1.96 * k("conf", 1, 2))
    return [("sum rule over Wuhan's own word, both at 95", ell("Wuhan 2020") / own, .95, .02)]


def t18():
    """many ways at once: paces that are products obey the box rule way by way; any crossing of falling ways the flat floor"""
    r = np.array([1., 2., 4.])
    (L1, a), (L2, b) = kernel("even", r), kernel("round", r)
    n = 4
    flat = gamma((n + 1) / 2) / PI**((n + 1) / 2)
    rad = quad(lambda q: q**(n - 1) * math.exp(-q), 0, np.inf)[0] * 2 * PI**(n / 2) / gamma(n / 2) / (2 * PI)**n
    return [("flat floor in four ways, by two roads", k("floor", flat, flat * 2) / rad, 1, 1e-6), ("both ways over their boxes", bool(np.all(a * np.tanh(PI * r / 2 / L1) > .985) and np.all(b * np.tanh(PI * r / 2 / L2) > .985)), True, 0),
            ("four ways: visible at r once l is over, in r", ((1 / flat) * math.factorial(5) / 16)**.25, 3.15, .01)]


def t19():
    """gaps and thickness: which one distance next. Share that plates as thick as their gap need for l = 1.41 um"""
    need = lambda d: .1918 * (1.41e-6 / d)**2
    return [("at 0.3 mm", need(3e-4), 4.2e-6, .02), ("at 20 um", need(2e-5), 9.5e-4, .01), ("at 5 um", need(k("gap", 5e-6, 5e-5)), 1.5e-2, .02), ("force on 10 cm^2, N", plates(1.41e-6, 1e-5, 1e-5)[0] * 1e-3, 6.0e-17, .02)]


def t20():
    """the table itself: no gap from 1e13 m to 1e-11 m, and single tops as the prints have them"""
    g = np.logspace(-11.4, 13, 600)
    env = np.min([top(C[s], g) for s in SUM], axis=0)
    one = brentq(lambda t: math.log(top(cur("Seattle 2020"), 10**t)[0]), -5, -4)
    return [("no gap", bool(np.isfinite(env).all() and len(SUM) == k("count", 14, 11)), True, 0), ("strength 1 out over, um (print 38.6)", 10**one * 1e6, 38.6, .01), ("Indiana at 1 um", top(cur("Indiana"), 1e-6)[0], 5.9e6, .02)]


CHECKS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21]
MUTANTS = {"linear": t01, "nearfar": t02, "thin": t03, "falls": t04, "boxw": t05, "dual": t06, "roomn": t07, "far": t08, "farlaw": t09, "fade": t10,
           "ten": t12, "price": t13, "share": t14, "four": t15, "star": t16, "conf": t17, "floor": t18, "gap": t19, "count": t20, "read": t21}


def run(f, loud=True):
    good = True
    for what, mine, want, tol in f():
        ok = (mine == want) if isinstance(want, bool) else abs(mine / want - 1) <= tol
        good &= bool(ok)
        if loud:
            print("  %-4s %-62s %-12s want %s" % ("ok" if ok else "BAD", what, mine if isinstance(mine, bool) else "%.4g" % mine, want))
    return good


def table():
    print("reach over, m | all waves together at most")
    for l in (1e10, 1e8, 1e6, 1e4, 1e2, 1, .1, .01, 1e-3, 3e-4, 1e-4, 5.2e-5, 3.86e-5, 3e-5, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11):
        print("%.3g\t%.2g" % (l, all_light(l)))
    L = (10.607e-6, 1e-6, 1e-7, 1.2e-8, .667e-9)
    print("distance | first number for", L, "| second, third: a turn as wide as the bend")
    sec = [(r1,) + numbers(1., r1)[1:] for r1 in (.03, .1, .3, 1, 3, 6)]
    for r in (3e-4, 1e-4, 5.2e-5, 2e-5, 1e-5, 1e-6, 1e-7, 1e-8):
        a = []
        for l in L:
            x = r / l
            f = delta("thin", 0, x)[0] if 1e-3 < x < 1e3 else (2 / (3 * x * x) if x > 1 else 4 / (3 * PI * x))
            if x < 6:
                q = np.array(sec)
                s2, s3 = [math.exp(np.interp(math.log(max(x, .03)), np.log(q[:, 0]), np.log(q[:, j]))) for j in (1, 2)]
            else:
                s2, s3 = sec[-1][1] * (6 / x)**4, sec[-1][2] * (6 / x)**6
            a.append("%.1e %.0e %.0e" % (f, s2, s3))
        print("%.1e\t" % r + "\t".join(a))


if __name__ == "__main__":
    if "--table" in sys.argv:
        table()
    elif "--mutants" in sys.argv:
        bad = 0
        for m, f in MUTANTS.items():
            MUT.clear()
            MUT.add(m)
            try:
                caught = not run(f, False)
            except Exception:
                caught = True
            bad += not caught
            print("%-8s in %s: %s" % (m, f.__name__, "caught" if caught else "NOT CAUGHT"))
        sys.exit(bad)
    else:
        n = 0
        for f in CHECKS:
            print(f.__name__, (f.__doc__ or "").split("\n")[0])
            n += run(f)
        print("%d of %d checks stand" % (n, len(CHECKS)))
        sys.exit(n != len(CHECKS))
