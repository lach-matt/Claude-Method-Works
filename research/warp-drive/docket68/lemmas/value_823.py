#!/usr/bin/env python3
"""value_823.py -- item 823: M's own field at a value of its own on each universe's plane.  Page: VALUE-823.md.
Own code, own road; nothing of the record's scripts is imported.
  exact:    V1 (one law for plane and field), V2 (a leak that counts from a value), V4 (the hold, by springs in a row),
            V8 (powers), V11 (sigma G l^2 with weight), V13 (table), V14 (beside us), V18 (eight dimensions)
  computed: V3 (thickness), V5 (654's balance; control: INSIDE-702's table), V6 (weight), V7 (a seventh member),
            V9 (small swings), V10 (the field's wave on our plane), V12, V15
  estimate: V11's second pull, V16 (loops, matter), V17 (top of l)
  read:     ends of l; INSIDE-702's table; WIDTH-781 (gravity measured to 5e-5 m); FIELD-ELL-778 (dark energy's length
            88.1 um); HEAVY-659 (strength one; its ripples move the push by 2e-4); OTHERSIDE-684, SMALL-734 (charges)
  recalled: dark energy 5.25e-10 J/m^3
  assumed:  638's shape at rest; spin 0; heavy field's own waves left out (as at 702); planes' leaks alike in the flat
            chart; V6 leaves out how the one swing along the value mixes with gravity (1 of 18)
Units: l = 1; eps = -2 + sqrt(4 + M^2), nu = 2 + eps; the field runs as x^eps, x = stretch at a depth; b = leak;
u = 8 pi G5 v^2, v the value (all copies of one face together); energies hbar c/(16 pi^2 l^4).
Run: python3 value_823.py [--selftest | --mutants]
"""
import math
import sys
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.optimize import brentq, fsolve
from scipy.special import hankel1, ive, kve

warnings.filterwarnings("ignore")
PI, G, C, HB, EV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
HC, LP, DARK, LONG, XD = HB * C, 1.616255e-35, 5.25e-10, 88.1, 2 ** -.5
ELL = (0.667e-9, 10.607e-6)
PUSH = lambda e: 3 * C ** 4 / (4 * PI * G * e * e)
EPS = lambda m2: -2 + math.sqrt(4 + m2)
two = lambda f, s="%.1e": "; ".join(s % f(e) for e in ELL)
CACHE = {}
# ---------------------------------------------------------------- the vacuum's unrest, order by order in thickness
M, P = 5, 8


def mul(a, b):
    o = np.zeros(np.broadcast_shapes(a.shape, b.shape))
    for i in range(M):
        for j in range(M - i):
            o[i + j] = o[i + j] + a[i] * b[j]
    return o


def up(a, n=1):
    o = np.zeros_like(a); o[n:] = a[:-n]; return o


def power(a, k):
    o = np.zeros_like(a); o[0] = 1
    for _ in range(k):
        o = mul(o, a)
    return o


expo = lambda a: sum(power(a, k) / math.factorial(k) for k in range(M))
pm = lambda a, b: np.convolve(a, b)[:P]
pd = lambda a: np.append(a[1:] * np.arange(1, P), 0.)
pint = lambda a: np.append(0., a[:-1] / np.arange(1, P))
pexp = lambda c: np.array([c ** k / math.factorial(k) for k in range(P)])


def pexpo(a):
    o = np.zeros(P); o[0] = 1; p = o.copy()
    for k in range(1, P):
        p = pm(p, a) / k; o = o + p
    return o


class Plane:
    """our plane, a turn of thickness t (series in t), with the value's weight: bend rho = (1-r) + r e^(-2 eps y)"""
    def __init__(s, eps=-.9, r=0., S=15., n=600):
        s.eps, s.r = eps, r; x = np.linspace(0, S, 2 * n + 1); s.x, s.h = x, x[2]
        one = np.zeros((M, len(x))); one[0] = 1; T0, g0 = np.tanh(x), 1 / np.cosh(x) ** 2
        rn = [1.] + [r * (-2 * eps) ** k / math.factorial(k) for k in range(1, M)]
        cum = lambda f: cumulative_simpson(f, x=x, axis=-1, initial=0)
        T = np.zeros_like(one); T[0] = T0
        d = [T0, g0, -T0 * g0, (-2 * g0 ** 2 + 4 * T0 ** 2 * g0) / 6, (16 * T0 * g0 ** 2 - 8 * T0 ** 3 * g0) / 24]
        for _ in range(4 if r else 1):
            L = cum(T); L[0] = x + np.log1p(np.exp(-2 * x)) - math.log(2); Y = up(L)
            rho = sum(rn[k] * power(Y, k) for k in range(M)); ds = cum(rho); ds[0] = 0
            T = sum(d[k] * power(ds, k) for k in range(M))
        g = one - mul(T, T); g[0] = g0; ey = expo(-2 * eps * Y)
        A = -((1 - r) * Y + r * (one - ey) / (2 * eps))
        s.Y, s.E, s.up = Y, expo(-A), expo(A); TT = mul(T, T); s.TT, s.g, s.rho, s.one = TT, g, rho, one
        s.grav = up(1.5 * mul(TT, 2 * eps * r * ey) + 3.75 * mul(TT, mul(rho, rho)), 2) - up(1.5 * mul(g, mul(rho,
            rho)))

    def R(s, b, m2):
        if b is None:
            return mul(s.up, s.grav)
        e = s.eps; q = s.grav + up(m2 * s.TT if m2 is not None else mul(s.TT, e * e * s.one + 4 * e * s.rho), 2)
        return mul(s.up, q + up(mul(s.g, b * s.one if m2 is not None else (b + e) * s.one - e * s.rho)))


def far(eps, r, copy, m2=None):
    """a wave's fall off the plane, less k, in powers of 1/k: d1 .. d3 as series in the depth"""
    one = np.zeros(P); one[0] = 1; rho = (1 - r) * one + r * pexp(-2 * eps); eA = pexpo(-pint(rho))
    q = 3.75 * pm(rho, rho) - 1.5 * pd(rho)
    if copy:
        q = q + (m2 * one if m2 is not None else eps * eps * one + 4 * eps * rho)
    U = pm(pm(eA, eA), q); dz = lambda f: pm(eA, pd(f)); d1 = U / 2; d2 = dz(d1) / 2
    d3 = (dz(d2) - pm(d1, d1)) / 2; return (d1, d2, d3, (dz(d3) - 2 * pm(d1, d2)) / 2), pexpo(pint(rho))


def gl(cuts, n):
    a, w = np.polynomial.legendre.leggauss(n); z = list(zip(cuts, cuts[1:]))
    return (np.concatenate([(q - p) / 2 * a + (q + p) / 2 for p, q in z]),
            np.concatenate([(q - p) / 2 * w for p, q in z]))


QI, WI = gl((.02, .1, .3, 1, 2.5, 5), 9); XT = np.linspace(5, 14, 24); KI = np.concatenate([QI, XT])
KL, WL = gl((0, .02, .1, .3, 1), 12); KH, WH = gl((1, 2, 4, 8, 16, 30), 12); KK = np.concatenate([KL, KH, [30.]])
KB, WB = gl((0, .01, .05, .2, .6, 1.5, 4, 10, 30, 100, 400, 1500), 20)


def inside(pl, b, m2=None):
    """fourth order in thickness of ln(fall/k) and of the wave's height, for waves as short as the plane is thick"""
    d, em = far(pl.eps, pl.r, b is not None, m2); YS = pl.Y[:, -1][:, None]; kap = KI

    def at(c):
        o, p = np.zeros((M, 1)), np.zeros((M, 1)); p[0] = 1
        for q in c[:M]:
            o = o + q * p; p = mul(p, YS)
        return o
    W = np.zeros((M, len(kap))); W[0] = kap; N = np.zeros_like(W)
    for j in (1, 2, 3, 4):
        W = W + (up(at(d[j - 1]), j + 1) * kap ** -float(j) if j < 4 else 0)
        N = N - up(at(pint(pm(em, d[j - 1]))), j) * kap ** -float(j)
    E, R, h = pl.E, pl.R(b, m2), pl.h

    def f(i, W):
        V = W.copy(); V[0] = 0; e = E[:, i][:, None]; WW = mul(V, V + 2 * (W - V))
        return mul(e, WW) - R[:, i][:, None], mul(e, V)
    for i in range(len(pl.x) - 1, 0, -2):
        a = f(i, W); q = f(i - 1, W - h / 2 * a[0]); c = f(i - 1, W - h / 2 * q[0]); e = f(i - 2, W - h * c[0])
        W, N = W - h / 6 * (a[0] + 2 * q[0] + 2 * c[0] + e[0]), N + h / 6 * (a[1] + 2 * q[1] + 2 * c[1] + e[1])
    x = W / kap; x[0] = 0; return sum((-1) ** (k + 1) * power(x, k) / k for k in range(1, M))[4], N[4], d


def lnc(d, b):
    """coefficients of 1/k .. 1/k^4 in ln((fall + b)/k)"""
    x = np.array([0, b, d[0][0], d[1][0], d[2][0]]); ln, p = np.zeros(5), np.eye(5)[0]
    for k in range(1, 5):
        p = np.convolve(p, x)[:5]; ln += (-1) ** (k + 1) * p / k
    return ln[1:]


def fin(order, log):
    y = KI ** 3 * order; n = len(QI); pw = [2, 0, -2, -4, -6]; a = np.array([(XT / 5) ** float(p) for p in pw]).T
    c = np.linalg.lstsq(a, y[n:], rcond=None)[0]
    return float((WI * (y[:n] - np.where(QI < 1, log / QI, 0))).sum() - sum(5 * k / (p + 1) for p, k in zip(pw, c))
                 + (y[0] - log / QI[0]) * .02)


def fout(lnf, c):
    m = len(KL); g = lnf - sum(c[i] * KK ** -(i + 1.) for i in range(4))
    return float((WL * KL ** 3 * lnf[:m]).sum() + (WH * KH ** 3 * g[m:-1]).sum() + g[-1] * 30. ** 4
                 - sum(c[i] / (3 - i) for i in range(3)))


fall = lambda nu, k: k * kve(abs(nu - 1), k) / kve(nu, k) + nu - .5
high = lambda nu, k: np.log(np.sqrt(2 * k / PI) * kve(nu, k))
MON = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (1, 1), (2, 1), (0, 2)]


def cn_(nu):
    a = [0., 1.]; m = 4 * nu * nu; s = [1.]
    for k in range(1, 5):
        s.append(s[-1] * (m - (2 * k - 1) ** 2) / (8 * k))
    x = np.array([0] + s[1:]); ln, p = np.zeros(5), np.eye(5)[0]
    for k in range(1, 5):
        p = np.convolve(p, x)[:5]; ln += (-1) ** (k + 1) * p / k
    return ln[1:]


def plain():
    """no weight: gravity (both kinds) and the insides as polynomials in leak and mass^2"""
    if "plain" not in CACHE:
        pl = Plane(); cn = cn_(2.); ln, N, d = inside(pl, None); cw = lnc(d, -1.5); L = 1 / KI ** 4
        ge = np.array([fout(np.log((fall(2., KK) - 1.5) / KK) + high(2., KK), cw + cn) + fin(ln + N + cn[3] * L, cw[3]
                                                                                            + cn[3]), cw[3] + cn[3]])
        go = np.array([fout(high(2., KK), cn) + fin(N + cn[3] * L, cn[3]), cn[3]])
        pts = [(b, m) for b in (-1., .2, 1.4, 2.8, 4.2) for m in (-3.6, -2.9, -2.2)]; ev, od = [], []
        for b, m in pts:
            ln, N, d = inside(pl, b, m); c = cn_(math.sqrt(4 + m))[3]; l = lnc(d, b - 1.5)[3] + c
            ev.append(fin(ln + N + c * L, l)); od.append(fin(N + c * L, c))
        a = np.array([[b ** i * m ** j for i, j in MON] for b, m in pts])
        CACHE["plain"] = ge, go, [np.linalg.lstsq(a, np.array(y), rcond=None)[0] for y in (ev, od)]
    return CACHE["plain"]


def one(b, m2, odd=False):
    nu = math.sqrt(4 + m2); cn = cn_(nu); d = far(0, 0., True, m2)[0]; poly = plain()[2][odd]
    c = cn if odd else lnc(d, b - 1.5) + cn; lnf = high(nu, KK) + (0 if odd else np.log((fall(nu, KK) + b - 1.5) / KK))
    return np.array([fout(lnf, c) + sum(p * b ** i * m2 ** j for p, (i, j) in zip(poly, MON)), c[3]])


def demands(b, m2, A, extra=None, sides=2):
    """654's two demands at rest: what is left over, and how it runs with the witness"""
    ge, go, _ = plain(); s = 6 * (ge + go) if sides == 2 else 6 * ge
    s = s + sum(one(b + A * math.cos(PI * k / 3), m2) for k in range(6))
    if extra is not None:
        b7 = b if extra == "mean" else extra; s = s + one(b7, m2) + one(b7, m2, True)
    return s


def height(b, m2, A):
    X = (fall(math.sqrt(4 + m2), KB) - 1.5 + b) / A
    return float((WB * KB ** 3 * np.log1p(2 / (np.cosh(6 * np.arccosh(np.maximum(X, 1))) - 1))).sum())


ell_of = lambda D: LONG * (D / (16 * PI ** 2)) ** .25                              # um, light field at its top


def rest(A, extra=None, st=None, sides=2):
    """mean leak and M^2 for a swing A; A = None: the swing's end, where the lowest leak meets the floor"""
    key = (A, extra, sides)
    if key not in CACHE:
        top = lambda p: (1 - 1e-9) * (p[0] + EPS(p[1])) if A is None else A

        def f(p):
            return demands(p[0], p[1], top(p), extra,
                sides) if p[1] > -3.99 and p[0] + EPS(p[1]) >= top(p) > 0 else [9, 9]
        st = st or ((2.33, -2.95) if A is None else (3.56 - .9 * A ** 1.6 if A < .9 else 3.5 - .86 * A, -2.45 - .53
            * min(A, 1)))
        s, info, ier, _ = fsolve(f, st, xtol=1e-9, full_output=True)
        CACHE[key] = (float(s[0]), float(s[1]), top(s)) if ier == 1 and max(map(abs, f(s))) < 1e-6 else None
    return CACHE[key]


# ------------------------------------------------------------------------------------------------ checks
def v1(mut=False):
    a, f, F, K, e = sp.symbols("a f F K eps", real=True); w = 6 / K - e * f ** 2      # F: the heavy field's size^2
    W = sp.sin(a) * w; V = sp.diff(W, a) ** 2 / (8 * F) + sp.diff(W, f) ** 2 / 8 - K * W ** 2 / 6
    a1, f1, A1 = sp.diff(W, a) / (2 * F), sp.diff(W, f) / 2, -K * W / 6
    if mut:
        V = V + f ** 2 * sp.cos(a) ** 2 / 50                                          # wrong: push not following
    D = lambda q: sp.diff(q, a) * a1 + sp.diff(q, f) * f1
    left = [F * (D(a1) + 4 * A1 * a1) - sp.diff(V, a), D(f1) + 4 * A1 * f1 - sp.diff(V, f),
            D(A1) + K / 3 * (F * a1 ** 2 + f1 ** 2), 6 * A1 ** 2 - K * ((F * a1 ** 2 + f1 ** 2) / 2 - V)]
    ok = all(sp.simplify(q) == 0 for q in left)
    m2 = sp.simplify(sp.diff(V, f, 2).subs({a: sp.pi / 2, f: 0})); ok &= sp.simplify(m2 - e * (4 + e)) == 0
    # conformal tie, xi R f^2 : mass^2 = -20 xi, leak 8 xi; the leak meets its floor -eps only at xi = 3/16
    x = sp.symbols("x"); r = sp.solve(sp.Eq(-20 * x, -8 * x * (4 - 8 * x)), x); ok &= set(r) == {0, sp.Rational(3, 16)}
    return ok, ("659's law with the plane's size following the value, W = sin a (6/K - eps f^2): all four "
                "equations hold for every value at every depth; push = 2 W; mass^2 = eps(4 + eps). A tie to "
                "curvature follows by itself only at 3/16: mass^2 -15/4, leak 3/2 at its floor")


def ring_spread(b, m2, A, n=6):
    e = EPS(m2); v = [sum(1 / (b + e + A * math.cos(t + 2 * PI * k / n)) for k in range(n)) for t in np.linspace(0,
        PI / n, 9)]
    return (max(v) - min(v)) / 2


def v2(mut=False):
    b, e, v, f, A, c, h = sp.symbols("b eps v f A c h")
    s = b * (f - v) ** 2 / 2 - e * v * f * (1 + h) + e * v ** 2 / 2; E = s + e * f ** 2 / 2  # plane + the bulk's run
    f0 = sp.solve(sp.diff(E, f), f)[0]; E0 = sp.simplify(E.subs(f, f0))
    ok = sp.simplify(E0 + h * e * v ** 2 + (h * e * v) ** 2 / (2 * (b + e))) == 0 and sp.diff(s, f, 2) == b
    ok &= sp.simplify(E0.subs(h, 0 if not mut else sp.Rational(1, 10))) == 0
    b1, m2, _ = rest(1.); sp6, ep = ring_spread(b1, m2, 1.), EPS(m2)
    most = lambda l: DARK / (PUSH(l) / 6 * ep ** 2 * sp6)                              # u if h = 1
    need = {ELL[0]: 5.3e-10, ELL[1]: .13}; match = [math.sqrt(most(l) / need[l]) for l in ELL]
    CACHE["match"] = match
    return ok and 1e-30 < match[1] < 4e-30, (
        "a leak that counts from v: the curve's bend is still b, the energy at rest is nought for every leak and "
        "value. If the push misses the run's pull by a part h: -(h eps v)^2/2(b + eps), and the ring's turn feels "
        "it. Missing all (h = 1): u a copy at most %s; with the u that holds d(n), h under %s" %
        (two(most), "; ".join("%.1e" % q
        for q in match)))


def leaks_in(t, e, n=6):
    """energy that a leak costs at rest on a plane of thickness t, for the value runs a little inside it:
    the parts that go as the leak, its square, .. (v = 1)"""
    s = np.linspace(0, 22, 8801); L = np.logaddexp(s, -s) - math.log(2); f = np.exp(-e * t * L)
    fallof, w = np.exp(-(4 + 2 * e) * t * L), np.exp(-4 * t * L) / np.cosh(s) ** 2
    I = lambda y: float(simpson(y, x=s))
    cum = lambda y: cumulative_simpson(y, x=s, initial=0); den = I(w * f * f); q = np.full_like(s, I(w * f) / den)
    out, src = [-.5 * I(w * (f * q - 1))], w * f * (f * q - 1)
    for _ in range(1, n):
        q = cum(t * cum(src) / fallof); q = q - I(w * f * f * q) / den; out.append(-.5 * I(w * f * q))
        src = w * f * f * q
    return out


def v3(mut=False):
    b, m2, A = rest(1.); e = EPS(m2); a, c = leaks_in(.02, e), leaks_in(.01, e); n = 5 if not mut else 2
    pw = [math.log2(abs(x / y)) for x, y in zip(a, c)]; t = 2.4e-15; k = 6 * a[0] * (b + e) / .02 ** 2
    left = abs(a[5]) * (t / .02) ** 7 * 6 * 2 / 32 * PUSH(ELL[1]) / 6 / DARK
    return abs(pw[n] - 7) < .2, (
        "our plane's own thickness t spoils the match a little (%.2f t^2 v^2 for six), but in powers of each leak, "
        "and the ring's turn feels the sixth only: it goes as t^%.1f, at t = 2.4e-15 l %.0e of what it may be" %
        (k, pw[5], left))


def ktot(b0, b1, e, x):
    nu = 2 + e; k = 2 * nu * x ** (2 * nu) / -math.expm1(2 * nu * math.log(x))
    return 1 / (1 / b0 + 1 / k + 1 / (b1 * x ** (2 * nu)))


def stiff(A, x, extra=None):
    """second slope of energy against depth, in v^2 of one copy; three copies of the ring in the strip, or a seventh"""
    b, m2, _ = rest(A); e = EPS(m2)
    if extra:
        return e * e * ktot(b + e, b - 3 - e, e, x)
    c = lambda t: [A * math.cos(t + 2 * PI * k / 3) for k in range(3)]
    return e * e * min(sum(ktot(b + e - q, b - 3 - e + q, e, x) for q in c(t)) for t in np.linspace(0, 2 * PI / 3, 13))


# u that hides the gap's wave
need = lambda l, k, x=XD, s=2 / 3: (l / 5e-5) ** 2 * 3 * s * x * x * (1 - s * x * x / 2) ** -1 / k


def v4(mut=False):
    b, m2, _ = rest(1.); e = EPS(m2); ok = True
    for x in (.3, .7, .95):                                                          # springs in a row against a grid
        L, vn = -math.log(x), 1.3 * x ** e; y = np.linspace(0, L, 4001); h = y[1]; ym = (y[1:] + y[:-1]) / 2
        b0, b1 = b + e, 1.1; k = np.exp(-(4 + 2 * e) * ym) / h; n = len(y)
        dg = np.r_[k, 0] + np.r_[0, k]; dg[0] += b0; dg[-1] += b1 * x ** (4 + 2 * e)
        from scipy.linalg import solveh_banded
        mu = vn * x ** -e - 1; rhs = np.zeros(n); rhs[-1] = b1 * x ** (4 + 2 * e) * mu
        q = solveh_banded(np.array([np.r_[0, -k], dg]), rhs); E = .5 * b1 * x ** (4 + 2 * e) * mu * (mu - q[-1])
        ok &= abs(E / (.5 * mu * mu * ktot(b0, b1 if not mut else 1.2, e, x)) - 1) < 1e-4
    r = {A: stiff(A, XD) for A in (.5, 1., 1.2)}; s7 = stiff(1., XD, 1); near = stiff(1., 1 - 1e-9)
    CACHE["u3"], CACHE["u7"] = [need(l, r[1.]) for l in ELL], [need(l, s7) for l in ELL]
    ok &= abs(CACHE["u3"][1] / .133 - 1) < .02
    return ok, ("energy off the fit = (v_n x^-eps - v)^2/2 over (1/lock + strip + 1/lock). Stiffness at d(n), "
                "three copies: %s for swings 0.5, 1, 1.2; a seventh alone %.2f; beside us %.2f, no stiffer than "
                "that. u that hides the gap's wave: %.1e; %.2f a copy, or %.1e; %.2f for the seventh" % (
                    ", ".join("%.2f" % q for q in r.values()), s7, near, *CACHE["u3"], *CACHE["u7"]))


def v5(mut=False):
    want = {.2: (3.51, -2.51, 4.2e-8), .5: (3.24, -2.74, 1.4e-5), 1.: (2.64, -2.98, .0022), 1.2: (2.46, -2.95, .0095),
            1.3: (2.38, -2.92, .020)}
    got = {A: rest(A, None, None, 1 if mut else 2) for A in want}; ok = all(got.values())
    if ok:
        got = {A: (*q[:2], height(*q)) for A, q in got.items()}
        ok = all(abs(got[A][0] - w[0]) < .01 and abs(got[A][1] - w[1]) < .015 and abs(got[A][2] / w[2] - 1) < .05
                 for A, w in want.items())
    if mut:
        return ok, ""
    q = rest(None); L = ell_of(height(*q)); ok &= abs(L - 10.66) < .05
    return ok, ("control: 702's table by my own road, gravity's five and the light field on both faces, six "
                "copies: %s; the swing ends at %.2f, l at %.2f um (702: 10.66). A free field's unrest doesn't know "
                "its value: with no weight the balance is the same to the digit for every v (exact)" % (
                    "; ".join("%.1f: %.2f, %.2f, %.2g" % (A, *v) for A, v in got.items()), q[2], L))


def outw(eps, r, copy):
    """fall and height of a wave at our plane in the bent run, by its own equation from far down"""
    rho = lambda y: (1 - r) + r * np.exp(-2 * eps * y)
    A = lambda y: -((1 - r) * y + r * (1 - np.exp(-2 * eps * y)) / (2 * eps))
    q = lambda y: 3.75 * rho(y) ** 2 + 3 * eps * r * np.exp(-2 * eps * y) + (eps * eps + 4 * eps * rho(y) if copy
        else 0)
    out = []
    for k in KK:
        y = next(t for t in np.arange(.25, 60, .25) if k * math.exp(-A(t)) > 6000 or A(t) < -60)
        U = q(y) * math.exp(2 * A(y))
        s = solve_ivp(lambda t, Y: [(2 * k * Y[0] + Y[0] ** 2) * math.exp(-A(t)) - q(t) * math.exp(A(t)),
                                    -Y[0] * math.exp(-A(t))], (y, 0), [U / 2 / k, 0.], method="LSODA", rtol=1e-10,
                                    atol=1e-13)
        yy = np.linspace(y, y + 16, 801)
        out.append((s.y[0, -1], s.y[1, -1] + simpson(q(yy) * np.exp(A(yy)), x=yy) / 2 / k
                                                      - U / 4 / k ** 2))
    yy = np.linspace(0, 40, 80001); a = np.maximum(A(yy), -700); qq = q(yy); d = far(eps, r, copy)[0]
    cn = np.array([simpson(qq * np.exp(a), x=yy) / 2, -d[0][0] / 2, -d[1][0] / 2 - simpson(qq ** 2 * np.exp(3 * a),
        x=yy) / 8,
                   -.5 * (d[2][0] - d[0][0] ** 2 / 2)])
    f, N = np.array(out).T; return f + KK, N, cn, d


def weigh(b, m2, A, u):
    """the two demands and the light field's height with the value's weight u"""
    eps = EPS(m2); r = -eps * u / 6 / (1 - eps * u / 6); pl = Plane(eps, r); L = 1 / KI ** 4
    f, N, cn, d = outw(eps, r, False); cw = lnc(d, -1.5); ln, n4, _ = inside(pl, None)
    s = 6 * np.array([fout(np.log((f - 1.5) / KK) + N, cw + cn) + fout(N, cn) + fin(ln + n4 + cn[3] * L, cw[3] + cn[3])
                      + fin(n4 + cn[3] * L, cn[3]), cw[3] + 2 * cn[3]])
    f, N, cn, d = outw(eps, r, True); bs = np.array([-1., .2, 1.5, 3., 4.2]); v = []
    for x in bs:
        ln, n4, _ = inside(pl, x); c = lnc(d, x - 1.5)[3]; v.append(fin(ln + n4 + cn[3] * L, c + cn[3]))
    pol = np.polyfit(bs, v, 4)
    for k in range(6):
        x = b + A * math.cos(PI * k / 3); c = lnc(d, x - 1.5)
        s = s + [fout(np.log((f + x - 1.5) / KK) + N, c + cn) + np.polyval(pol, x), c[3] + cn[3]]
    T = np.cosh(6 * np.arccosh(np.maximum((f - 1.5 + b) / A, 1))); w = np.r_[WL, WH, 0]
    return s, float((w * KK ** 3 * np.log1p(2 / (T - 1))).sum())


def v6(mut=False):
    if "w" not in CACHE:
        b, m2, A = rest(1.); g = {u: weigh(b, m2, A, u) for u in (0., .3)}
        J = np.array([(demands(b + h, m2 + k, A) - demands(b, m2, A)) / 1e-4 for h, k in ((1e-4, 0), (0, 1e-4))]).T
        CACHE["w"] = g, J, m2
    g, J, m2 = CACHE["w"]; s = -np.linalg.solve(J if not mut else -J, g[.3][0] - g[0.][0]) / .3
    ok = abs(g[0.][0][0]) < .06 and abs(g[0.][0][1]) < 1e-5 and -.7 < s[0] < -.3 and m2 + s[1] > -4
    CACHE["shift"] = s
    return ok, ("with the value's weight the balance is met again a little further on: mean leak %+.2f u, M^2 "
                "%+.2f u at a swing of 1 (worked at u = 0.3); the light field's height x %.2f there before the "
                "shift, so l x %.2f" % (
                    s[0], s[1], g[.3][1] / g[0.][1], (g[.3][1] / g[0.][1]) ** .25))


def v7(mut=False):
    o = {}
    for ex in ("mean", 2., 3.):
        q = rest(None, ex if not mut else 5.);
        if q is None:
            return False, ""
        o[ex] = ell_of(height(*q)), q
    r = {A: rest(A, "mean") for A in (1e-3, 1.)}; ok = all(9.9 < v[0] < 11 for v in o.values()) and all(r.values())
    CACHE["seven"] = o
    return ok, ("a seventh member that goes through our plane, has a leak and no swing: 654's balance stands. Its "
                "leak = the mean: leak, M^2 = %.2f, %.2f at next to no swing, %.2f, %.2f at 1; l up to %.1f um; "
                "its leak 2 or 3: up to %.1f, %.1f. No balance with its leak at 5" %
                (*r[1e-3][:2], *r[1.][:2], o["mean"][0], o[2.][0],
                o[3.][0]))


def v8(mut=False):
    six = {A: rest(A)[1] for A in (1e-3, .5, .9, 1., 1.1, 1.3)}; low = min(six.values())
    sev = [(A, rest(A, "mean")[1]) for A in (.9, 1., 1.2, 1.3)]
    cross = brentq(lambda A: rest(A, "mean")[1] + 3, .9, 1.05, xtol=1e-3)
    pw = {A: 2 / EPS(m) for A, m in six.items()}
    ok = low > (-3 if not mut else -2.9) and sev[0][1] > -3 > sev[1][1]; CACHE["pw"] = pw
    return ok, ("own gravity = (value there/ours)^(2/eps): power %s for swings 0, 0.5, 0.9, 1, 1.1, 1.3. Exactly "
                "-2 needs M^2 = -3: six copies stop at %.3f; with the seventh it is met at a swing of %.2f, %.1f "
                "um at the top, and within 1 in 100 from 0.9 to 1.3" %
                (", ".join("%.2f" % q for q in pw.values()), low, cross,
                                                      ell_of(height(*rest(cross, "mean")))))


def swing(l, q=1.):
    """the swing that a given l (um) asks, light field at its top (q = 1) or a quarter turn out (q = 2)"""
    want = math.log(q * 16 * PI ** 2 * (l / LONG) ** 4)
    return math.exp(brentq(lambda a: math.log(height(*rest(math.exp(a)))) - want,
                                                                           math.log(.002), math.log(1.3), xtol=1e-4))


def v9(mut=False):
    s = {l: swing(l) for l in (6.67e-4, .01, .121, 1., 8.24)}
    ok = abs(s[8.24] - 1.23) < .01 and abs(height(*rest(.02)) / height(
        *rest(.01)) / (64 if not mut else 32) - 1) < .03
    CACHE["sw"] = s; m = rest(s[.01])[1]
    return ok, ("small swings: the height goes as the swing^6. l = 0.667; 10; 121 nm asks a swing of %.4f; "
                "%.3f; %.3f at the top (%.3f; %.3f for the last two a quarter turn out), 1 um %.2f, 8.24 um %.2f "
                "(702: 1.23). There M^2 = %.2f and "
                "own gravity = value^%.2f"
                % (s[6.67e-4], s[.01], s[.121], swing(.01, 2), swing(.121, 2), s[1.], s[8.24], m, 2 / EPS(m)))


def v10(mut=False):
    m = np.linspace(.02, 40, 40000); o = {}
    for A in (1e-3, 1.):
        b, m2, _ = rest(A); nu = math.sqrt(4 + m2)
        for c in ((0,) if A < .1 else (-1, 0, 1)):
            I = np.abs(np.imag(1 / (m * hankel1(nu - 1, m) / hankel1(nu, m) + nu - 2 + b + c * A))); i = I.argmax()
            o[A, c] = 2 * PI / m[i], m[I > I[i] / 2][[0, -1]], m[i]
    # control: a massless wave's answer with b = 0 falls as 1/m^2, a held gravity
    h = lambda q: abs(1 / (q * hankel1(1, q) / hankel1(2, q))) * q * q * (1 if not mut else q)
    ok = abs(h(1e-3) / h(1e-4) - 1) < .02 and all(1.5 < v[0] < 6.5 for v in o.values()); CACHE["hump"] = o
    a, b = o[1e-3, 0], o[1., 0]
    return ok, ("the field answers a push on our plane most at a wave of %.2f l for next to no swing, %.1f l at a "
                "swing of 1 (copies %.1f to %.1f), a hump whose ends lie a factor %.0f apart, no line. Extreme "
                "ultraviolet for l of %.1f to %.0f nm; by 606's letter, l itself, 10 to 121" %
                (a[0], b[0], o[1., 1][0], o[1., -1][0], b[1][1]
                / b[1][0],
                                                                       10 / a[0], 121 / a[0]))


def room(u, e):
    y = np.linspace(0, 40, 200001)
    return float(simpson(np.exp(np.maximum(-2 * y - u / 6 * np.expm1(np.minimum(-2 * e * y, 60)), -700)), x=y))


def v11(mut=False):
    e = EPS(rest(1.)[1]); o = {}
    for u in (.01, .1, .4):
        I = room(u, e); g = (math.log(room(u * 1.001, e)) - math.log(room(u / 1.001, e))) / math.log(1.001) / 1.0
        b = rest(1.)[0] + e; o[u] = (1 + abs(e) * u / 6) / (2 * I), g, g * g / (4 * b * u)
    ok = abs(room(0, e) - (.5 if not mut else .6)) < 1e-6 and o[.4][0] < 1.3 and all(v[2] < .03 for v in o.values())
    CACHE["G"] = o
    two_i = 2 * room(CACHE.get("u7", [0, .24])[1], e)
    return ok, ("3/(4 pi) of 201 moves by the weight: sigma G l^2 is %.3f, %.3f, %.2f times that at u = 0.01, 0.1, "
                "0.4 (l the bend with no value). The value's own second pull on a lone plane: %.0e, %.0e, %.0e of "
                "gravity at r = l, nothing far off (a pull that doesn't spread). At u = 0.24 G5 = %.2f G l: a "
                "small hole's E up %.0f in 100" % (
                    *(v[0] for v in o.values()), *(v[2] for v in o.values()), two_i, 100 * (two_i ** (-1 / 3) - 1)))


def v12(mut=False):
    e = EPS(rest(1.)[1]); deep = lambda u, k=1.: math.log(6 * k / u / abs(e)) / 2 / abs(e)
    us = [sum(3 * [q]) for q in CACHE.get("u3", [5.3e-10, .133])]
    grain = [(ELL[i] / (LP ** 2 * ELL[i]) ** (1 / 3)) for i in (0, 1)]
    foot = [6 / abs(e) * math.exp(-2 * abs(e) * f) for f in (82, 73)]
    ok = abs(deep(us[1]) - (1.4 if not mut else 3)) < .3
    return ok, ("the value grows downward: with the u that holds d(n) the bulk's bend has doubled %.0f; %.1f l "
                "down, reaches the grain %.0f; %.0f l down, before the foot at 82; 73. It leaves the bulk alone to "
                "the foot only for u under %.0e; %.0e" %
                (deep(us[0]), deep(us[1]), deep(us[0], grain[0]), deep(us[1], grain[1]), *foot))


def v13(mut=False):
    e = {A: EPS(rest(A)[1]) for A in (1e-3, 1.)}; ok = True; o = []
    for q in e.values():
        v = XD ** q; ok &= abs(v ** (2 / q if not mut else -2) - .5) < 1e-9; o.append(v)
    F, Fm = sp.symbols("j k", positive=True)
    r = {(a, b): (b / a) ** (2 / e[1.]) for a, b in ((1, 2), (2, 3), (5, 7), (12, 17))}
    return ok, ("d(n), half our gravity, 0.35 l down: their value over ours %.2f (small swing) to %.2f; the leak "
                "by its own metre the same number for all; own Planck length 0.71, beat 1. If the plane's curve is "
                "a circle with like floors, values go as whole numbers: 1 to 2 gives gravity %.2f, 2 to 3 %.2f, 5 "
                "to 7 %.2f, 12 to 17 %.2f" % (
                    o[0], o[1], *r.values()))


def v14(mut=False):
    b, m2, _ = rest(1.); e = EPS(m2); L = 1 / (b + e) + 1 / (b - 3 - e); o = []
    for i in (0, 1):
        D = 4.2 * (8.5e-18, 2.1e-16)[i] / ELL[i]
        o.append((abs(e) * D, (D / (L + D)) ** (2 if not mut else 0), 1.5 * L * L))
    return o[0][1] < 1e-10 and o[1][2] > 1, (
        "beside us, 4.2 hole radii off: a like value is off ours by %.0e; %.0e. A turned one (c(n)) isn't held by "
        "such a lock: the strip drags both to nought, the pull is %.0e; %.0e of a pinned one's, and half a push "
        "asks u = %.0f. So this field isn't GAP-769's holder" % (o[0][0], o[1][0], o[0][1], o[1][1], o[0][2]))


def charges(l, bits):
    h = {}; r = (2 * bits * math.log(2) / PI ** 2 * LP ** 2 * l) ** (1 / 3); s = PUSH(l); heat = HC / (2 * PI * r)
    w = math.log(.15 * .315 * bits); hmin = math.sqrt(w * heat * .27 / (PI * s * r ** 3))
    own = 2 / 15 * 15 * LP * (l / ELL[1]) ** (1 / 3) * 1.18 * l / r ** 2; e = max(0, (hmin + own - .42 * r / l) / .79)
    q = math.sqrt(2 * e * s * 4e-7 * PI) * 4 * PI * r * r / (2 * PI * HB / EV)
    return q, r, 3 * PI * C ** 4 * r * r / (8 * G * l), heat / EV


def v15(mut=False):
    o = []; ex, body = 2742570311524972, 2.5e28
    for l in (ELL[0], 1e-8, 1.21e-7, ELL[1]):
        M4 = (PUSH(l) / 2 * (HC if not mut else 8 * HC) ** 3) ** .25 / EV / 1e12; q = charges(l, body)
        x = charges(l, ex)
        o.append((l, PUSH(l), M4, HC / l / EV, (LP ** 2 * l) ** (1 / 3), x[1], x[2], x[3] / 1e9, q[1], q[0], .35 * l))
    ok = abs(o[3][2] / 8.9 - 1) < .03 and abs(o[3][6] / 1.40394e9 - 1) < .01 and abs(o[3][9] / 15800
        - 1) < .06 and o[0][9] == 0
    ok &= charges(4.3e-8, 1.088e29)[0] == 0 < charges(4.8e-8, 1.088e29)[0]                # 702: none below about 46 nm
    return ok, "for l = 0.667 nm, 10 nm, 121 nm, 10.607 um: " + "; ".join("%s %s" % (n, ", ".join(f % r[i]
        for r in o)) for n, i, f in (
        ("push", 1, "%.1e"), ("heavy field TeV", 2, "%.0f"), ("hbar c/l eV", 3, "%.2g"), ("l5", 4, "%.1e"),
        ("example's hole", 5, "%.1e"),
        ("its E", 6, "%.2e"), ("its heat GeV", 7, "%.0f"), ("body's hole", 8, "%.1e"), ("charges for a body", 9,
        "%.0f"), ("d(n) m", 10, "%.1e")))


def v16(mut=False):
    h = 4 * 2e-4; m = CACHE.get("match", [1.4e-30, 1.5e-30]); r = h / max(m) * (1 if not mut else 1e-30)
    rho = 2e34; drag = rho / PUSH(ELL[1])
    return r > 1e20, ("by hand or by loops? The heavy field's ripples move the push by 2e-4 (READ), as the 4th "
                      "power of its size here: the push then follows the run to %.0e only, %.0e times too roughly "
                      "for the ring. A seventh member with no swing doesn't care: such a force only moves its "
                      "value (V2), and what is left is one fixed number, 653's. Matter as dense as a nucleus is "
                      "%.0e of our push" % (h, r, drag))


def v17(mut=False):
    k3, k7 = stiff(1., XD), stiff(1., XD, 1); o = {}
    for u in (.01, .1, 1.):
        o[u] = [5e-5 * math.sqrt(u / n * k / (3 * (2 / 3) * .5 / (1 - 1 / 6 if not mut else 100))) * 1e6 for n,
            k in ((3, k3), (1, k7))]
    uv = [need(l, stiff(1e-3, XD, 1)) for l in (1e-8, 1.21e-7)]; K = lambda l: 8 * PI * G * l / C ** 4
    size = [(u / K(l) / HC) ** (1 / 3) * HC / EV / 1e9 for u, l in zip(uv, (1e-8, 1.21e-7))]
    return 1 < o[.1][0] < 12, ("no value for l, but a ceiling by the weight one allows: if d(n) is held and "
                               "hidden, l under %s um for u in all 0.01, 0.1, 1 (ring), %s (the seventh). At l = "
                               "10; 121 nm the seventh needs u of %.0e; %.0e only, a value of the size of %.0e; "
                               "%.0e GeV" % (", ".join("%.1f" % v[0] for v in o.values()),
                                                                  ", ".join("%.1f" % v[1] for v in o.values()), *uv,
                                                                  *size))


def v18(mut=False):
    q, z, l, a = sp.symbols("q z l a", positive=True); w = sp.symbols("w1:4", positive=True)
    O = 1 + z / l + sum(w) / a; f = O ** q; D = 8 if not mut else 7
    box = O ** 8 * sum(sp.diff(O ** (2 - D) * sp.diff(f, s), s) for s in (z, *w)) / f
    ok = sp.simplify(box - q * (q - 7) * (1 / l ** 2 + 3 / a ** 2)) == 0
    return bool(ok), ("in all eight dimensions the run goes by the depth factor alone, value = Omega^q with mass^2 "
                      "= q(q - 7)(1/l^2 + 3/a^2): so along a wall as in the depth own gravity is the value to the "
                      "power -2/q (floor -49/4)")


CHECKS = [v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18]


def main(arg):
    import time
    bad = 0; mut = arg == "--mutants"
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg = f(mut=mut)
        except Exception as x:                                                       # noqa: BLE001
            ok, msg = False, "%s: %s" % (type(x).__name__, x)
        if mut:
            print("%-4s wrong version %s" % (f.__name__.upper(), "NOT caught" if ok else "caught")); bad += bool(ok)
        else:
            print("%-4s %s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", msg)); bad += not ok
        if arg == "--time":
            print("     %.1f s" % (time.time() - t))
        sys.stdout.flush()
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "hold")); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "--selftest"))
