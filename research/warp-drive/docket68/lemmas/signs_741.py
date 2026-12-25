#!/usr/bin/env python3
"""signs_741.py -- item 741: what an outside observer could measure of the one surface.

Shapes (r_h = 1 in five dimensions, m = 1 in four; x is smooth through the throat, x > 0 side 1, x < 0 side n):
  BB   f = x^2/(x^2+1), R^2 = x^2+1, dr*/dx = 1/f            TF   the same f and R, dr*/dx = sqrt(1 - 2/(3R^2))/f
  E17  Bronnikov and Kim's eq. 17 at r0 = 2m: R = 2 + x^2, f = x^2/R, 1/g_RR = (1-2/R)^2/(1-3/(2R))
  T5, S4  the plain holes of five and four dimensions (controls);  RN  the cold charged hole of five (a control)
computed: everything the checks print.  ASSUMED: a test wave without spin, on a shape that stands still; one massless
  field in two dimensions for the small flash (S9).  RECALLED: the plain holes' tones in S4 (used as a control only).
READ at source, 2026-12-25 (alphaXiv, pages): 2004.07187 p. 11, 2409.12261 p. 3, 2311.09484 p. 23, 2509.08099 p. 4.
READ in the record: r_h, E, N, the write's length, the stray-quantum rule sqrt(2E/eps) clocks (one_surface_5d.py).
Run: python3 signs_741.py [--selftest | --mutants]        (each under a minute; numpy, scipy, sympy, mpmath)
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np
import scipy.linalg as sl
import sympy as sp
from scipy.optimize import brentq, least_squares

MUT = set()
X = sp.symbols("X")
CACHE = {}
HB, C, QE = 1.054571817e-34, 2.99792458e8, 1.602176634e-19
PEAK0 = {"BB": 1.0, "TF": 1.0, "T5": 2 ** 0.5, "E17": 1.0, "S4": 3.0}


def shape(name):
    """R(X), f(X), dr*/dX, and the sphere's dimension"""
    if name in ("BB", "TF"):
        f = X ** 2 / (X ** 2 + 1)
        return sp.sqrt(X ** 2 + 1), f, (1 if name == "BB" else sp.sqrt(1 - sp.Rational(2, 3) / (X ** 2 + 1))) / f, 3
    if name == "E17":
        R = 2 + X ** 2
        return R, X ** 2 / R, 2 * R * sp.sqrt(R - sp.Rational(3, 2)) / X ** 2, 2
    f = 1 - 1 / X ** 2 if name == "T5" else 1 - 2 / X
    return X, f, 1 / f, 3 if name == "T5" else 2


def funcs(name):
    """dX/dr*, the angular part f/R^2 and the curvature part of the hill, as functions"""
    if name not in CACHE:
        R, f, dr, n = shape(name)
        g, h = 1 / dr, R ** sp.Rational(n, 2)
        U = sp.simplify(g * sp.diff(g * sp.diff(h, X), X) / h)
        CACHE[name] = (n, sp.lambdify(X, g, "numpy"), sp.lambdify(X, sp.simplify(f / R ** 2), "numpy"),
                       sp.lambdify(X, U, "numpy"))
    return CACHE[name]


def hill(name, l):
    n, g, A, U = funcs(name)
    c = 0.0 if "no_curv" in MUT else 1.0
    return g, lambda x: l * (l + n - 1) * A(x) + c * U(x)


def rk(g, y, h):
    k1 = g(y); k2 = g(y + h * k1 / 2); k3 = g(y + h * k2 / 2); k4 = g(y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6


def tones(name, l, S=45.0, N=300):
    """the ringing tones: the wave law on a line of r* turned into the complex plane; those that two turns agree on"""
    g, V = hill(name, l)
    out = []
    for th in (0.75, 0.9):
        ph = np.exp(1j * th); ds = S / N; x = np.zeros(2 * N + 1, complex); x[N] = PEAK0[name]
        for sg in (1, -1):
            y = x[N]
            for k in range(1, N + 1):
                for _ in range(12):
                    y = rk(lambda q: ph * g(q), y, sg * ds / 12)
                x[N + sg * k] = y
        i = np.arange(2 * N + 1); d = i[:, None] - i[None, :]
        D2 = np.where(d == 0, -np.pi ** 2 / 3, -2.0 * (-1.0) ** d / np.where(d == 0, 1, d) ** 2) / ds ** 2
        w = np.sqrt(sl.eigvals(-np.exp(-2j * th) * D2 + np.diag(V(x))) + 0j); w = np.where(w.real < 0, -w, w)
        out.append(w[(w.imag < 0) & (w.real > 0.02)])
    good = [z for z in out[0] if np.min(abs(out[1] - z)) < 3e-4]
    return min(good, key=lambda z: -z.imag)


def wkb3(name, l):
    """the lowest tone by the third-order WKB rule of Iyer and Will, at the hill's top"""
    g, V = hill(name, l)
    dv = lambda x: (V(x + 1e-5) - V(x - 1e-5)) / 2e-5
    x0 = brentq(dv, 0.6 * PEAK0[name], 1.6 * PEAK0[name], xtol=1e-14) if name != "S4" else brentq(dv, 2.4, 4.0)
    M, rho = 64, 0.35 if name != "S4" else 1.0
    vals = []
    for k in range(M):                                   # Taylor coefficients in r* from a circle (Cauchy)
        y = x0 + 0j
        for _ in range(40):
            y = rk(lambda q: np.exp(2j * np.pi * k / M) * g(q), y, rho / 40)
        vals.append(V(y))
    c = np.fft.fft(vals) / M
    V0, _, V2, V3, V4, V5, V6 = [(c[j] / rho ** j * math.factorial(j)).real for j in range(7)]
    a, q = 0.5, math.sqrt(-2 * V2)
    L2 = ((V4 / V2) * (0.25 + a * a) / 8 - (V3 / V2) ** 2 * (7 + 60 * a * a) / 288) / q
    L3 = (5 / 6912 * (V3 / V2) ** 4 * (77 + 188 * a * a) - (V3 ** 2 * V4 / V2 ** 3) * (51 + 100 * a * a) / 384
          + (V4 / V2) ** 2 * (67 + 68 * a * a) / 2304 + (V3 * V5 / V2 ** 2) * (19 + 28 * a * a) / 288
          - (V6 / V2) * (5 + 4 * a * a) / 288) / (-2 * V2)
    w = np.sqrt(V0 + q * L2 - 1j * a * q * (1 + L3) + 0j)
    return w if w.real > 0 else -w


def run(a, l, w0, sig, L, dx, vmax, v0=6.0, xo=10.0):
    """a pulse from side 1's far end on the whole line of -f dv^2 + 2 dv dx + (x^2+a^2) dOmega_3^2, by light's clock v"""
    x = np.arange(-int(L / dx), int(L / dx) + 1) * dx; N = len(x)
    R2 = x * x + a * a; f = 1 - 1 / R2
    W = l * (l + 2) / R2 + 3 * x * x / R2 ** 3 + f * (1.5 / R2 - 0.75 * x * x / R2 ** 2)
    ga = lambda v: np.exp(-((v - v0) / sig) ** 2 / 2)
    g = lambda v: ga(v) * np.cos(w0 * (v - v0))
    gd = lambda v: ga(v) * (-(v - v0) / sig ** 2 * np.cos(w0 * (v - v0)) - w0 * np.sin(w0 * (v - v0)))

    def psi_of(p, top):
        q = np.empty(N - 1); q[1:-1] = (13 * (p[1:-2] + p[2:-1]) - p[:-3] - p[3:]) / 24
        q[0] = (p[0] + p[1]) / 2; q[-1] = (p[-1] + p[-2]) / 2
        c = np.concatenate(([0.0], np.cumsum(q))) * dx
        return top - c[-1] + c

    def rhs(v, p, top):
        F = f * p; d = np.empty(N)
        d[2:-1] = (F[:-3] - 6 * F[1:-2] + 3 * F[2:-1] + 2 * F[3:]) / 6
        d[0] = F[0]; d[1] = F[1] - F[0]; d[-1] = (3 * F[-1] - 4 * F[-2] + F[-3]) / 2
        return -0.5 * d / dx + 0.5 * W * psi_of(p, top), -0.5 * f[-1] * p[-1] + gd(v)
    dv = 1.6 * dx; n = int(vmax / dv); p = np.zeros(N); top = 0.0; rec = np.zeros((n, 5))
    io, ic = np.argmin(abs(x - xo)), N // 2
    for k in range(n):
        v = k * dv
        k1 = rhs(v, p, top); k2 = rhs(v + dv / 2, p + dv / 2 * k1[0], top + dv / 2 * k1[1])
        k3 = rhs(v + dv / 2, p + dv / 2 * k2[0], top + dv / 2 * k2[1])
        k4 = rhs(v + dv, p + dv * k3[0], top + dv * k3[1])
        p = p + dv / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        top += dv / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        s = psi_of(p, top); rec[k] = (v + dv, top - g(v + dv), s[io], s[ic], s[0])
    E = np.sum(gd(rec[:, 0]) ** 2)                        # back on side 1; through the throat; out on side n
    return rec, [np.sum(np.gradient(rec[:, j], dv) ** 2) / E for j in (1, 3, 4)]


def fit(t, y, q0, double):
    """one damped tone, or one whose size grows as A + B t before it dies"""
    def res(q):
        e = np.exp(-q[1] * (t - t[0])); cs = [e * np.cos(q[0] * t), e * np.sin(q[0] * t)]
        A = np.column_stack(cs + ([(t - t[0]) * z for z in cs] if double else []))
        return A @ np.linalg.lstsq(A, y, rcond=None)[0] - y
    s = least_squares(res, q0, x_scale=[0.01, 0.01])
    return s.x, float(np.sqrt(np.mean(s.fun ** 2) / np.mean(y ** 2)))


def through(l, w, light=False, S=400.0, h=0.01):
    """what BB's hill lets through and turns back, for many tones at once (Numerov in r*, with x = (s+sqrt(s^2+4))/2)"""
    s = np.arange(-S, S + h / 2, h); w = np.asarray(w, float)
    if light:
        V = l * (l + 1) / (s * s + 4)                    # light held to our plane: exact
    else:
        V = hill("BB", l)[1]((s + np.sqrt(s * s + 4)) / 2)
    q = w[None, :] ** 2 - V[:, None]; k0, k1 = np.sqrt(q[0]), np.sqrt(q[-1])
    a, b = np.ones_like(w) + 0j, np.exp(-1j * k0 * h); c = 1 + h * h / 12 * q
    for i in range(1, len(s) - 1):
        a, b = b, ((12 - 10 * c[i]) * b - c[i - 1] * a) / c[i + 1]
    e = np.exp(-1j * k1 * h)                              # b = I + O, a = I/e + O e  (one step back)
    O = (a - b / e) / (e - 1 / e); I = b - O
    return k0 / k1 / abs(I) ** 2, abs(O / I) ** 2


def bend(kind, R0):
    """the whole bending of light whose nearest sphere is R0, by quadrature; and its aim b"""
    five = kind in ("BB", "TF", "T5")
    f = (lambda R: 1 - 1 / R ** 2) if five else (lambda R: 1 - 2 / R)
    extra = {"T5": lambda R: 1, "S4": lambda R: 1, "BB": lambda R: 1 / f(R),
             "TF": lambda R: (1 - mp.mpf(2) / 3 / R ** 2) / f(R),
             "E17": lambda R: (1 - mp.mpf(3) / 2 / R) / f(R)}[kind]          # g_tt g_RR with the sign off
    b = R0 / mp.sqrt(f(R0))

    def h(s):
        R = R0 / (1 - s * s)
        if five:
            gap = (R * R * (R0 ** 2 - 1) - R0 ** 2) * R0 ** 2 * (1 + R0 / R) / R ** 2 / (R0 ** 2 - 1) / R0 ** 2
        else:
            gap = (R * R0 * (R + R0) - 2 * (R * R + R * R0 + R0 ** 2)) / (R * R * (R0 - 2))
        return mp.sqrt(extra(R)) * b / R ** 2 / mp.sqrt(gap) * 2 * R * R / R0       # 1 - f b^2/R^2 = s^2 gap
    return 2 * mp.quad(h, [0, 0.3, 0.7, 1]) - mp.pi, b


def orbit(eq17, p, e):
    """how far a long orbit turns each round, over 6 pi m/p (exact turning points, quadrature)"""
    p = mp.mpf(p); u3 = mp.mpf(1) / 2 - 2 / p

    def h(ch):
        u = (1 + e * mp.cos(ch)) / p
        return mp.sqrt((1 - mp.mpf(3) / 2 * u) / (1 - 2 * u) if eq17 else 1) / mp.sqrt(2 * (u3 - u))
    return (2 * mp.quad(h, [0, mp.pi / 2, mp.pi]) - 2 * mp.pi) / (6 * mp.pi / p)


# the marks: value per column.  Ours first, then the plain hole, the white hole, the still bridge, the open wormhole, and
# a control nobody asked for, the cold charged hole.  "any" = can be made to agree with ours, or can't be read there.
COLS = ("one surface", "black hole", "white hole", "still bridge", "open wormhole", "cold charged")
MARKS = {
    "1: weight over pull": ("not 1", "1", "1", "1", "any", "1"),
    "1: glow": ("none", "glows", "bursts", "glows", "none", "none"),
    "1: a lamp dropped in": ("fades as 1/t^2", "e-fold", "e-fold", "e-fold", "seen again beyond", "fades as 1/t^2"),
    "1: ring for the pull": ("2 r_h", "2 r_h", "2 r_h", "2 r_h", "any", "1.837 r_h"),
    "1: fade of the tones": ("slower", "plain", "plain", "plain", "any", "other"),
    "1: echo": ("none", "none", "none", "none", "yes", "none"),
    "n: a lamp dropped in": ("fades as 1/t^2", "e-fold", "e-fold", "e-fold", "seen again beyond", "fades as 1/t^2"),
    "n: the disc shows side 1's sky": ("yes", "no", "no", "no", "yes", "no"),
    "both: in at 1 and out at n, never back": ("yes", "no", "no", "no", "no", "no"),
}


def splits(names, others):
    ok = lambda k, j: MARKS[k][j] not in ("any", MARKS[k][0])
    return all(any(ok(k, j) for k in names) for j in others)


def least(side, others):
    ks = [k for k in MARKS if k.startswith(side)]
    for n in range(1, len(ks) + 1):
        hit = [c for c in itertools.combinations(ks, n) if splits(c, others)]
        if hit:
            return hit
    return []


class Stop(Exception):
    pass


def checks(say=True, stop=None):
    res = []

    def chk(tag, ok, text):
        res.append((tag, bool(ok)))
        if say:
            print("%-4s %s  %s" % (tag, "PASS" if ok else "FAIL", text), flush=True)
        if tag == stop:
            raise Stop
    want = lambda t: stop in (None, t)
    try:
        body(chk, want)
    except Stop:
        pass
    return res


def body(chk, want):
    mp.mp.dps = 18
    if want("S1"):
        R, a = sp.symbols("R a", positive=True)
        grr = {"BB": 1 / ((1 - 1 / R ** 2) * (1 - a ** 2 / R ** 2)),
               "TF": (1 - sp.Rational(2, 3) / R ** 2) / ((1 - 1 / R ** 2) * (1 - a ** 2 / R ** 2)),
               "T5": 1 / (1 - 1 / R ** 2)}
        mu = {k: sp.limit((v.subs(a, 0 if "no_throat" in MUT else 1) - 1) * R ** 2, R, sp.oo) for k, v in grr.items()}
        g17 = sp.limit(((1 - sp.Rational(3, 2) / R) / (1 - 2 / R) ** 2 - 1) * R / 2, R, sp.oo)
        want5 = {k: (2 + mu[k]) / 4 for k in mu}          # bending = pi want5 r_h^2/b^2, by the two potentials
        num = {k: bend(k, mp.mpf(2000)) for k in ("T5", "BB", "TF", "S4", "E17")}
        c5 = {k: num[k][0] * num[k][1] ** 2 / mp.pi for k in ("T5", "BB", "TF")}
        c4 = {k: num[k][0] * num[k][1] for k in ("S4", "E17")}
        chk("S1", (mu["T5"], mu["BB"], mu["TF"], g17) == (1, 2, sp.Rational(4, 3), sp.Rational(5, 4))
            and all(abs(c5[k] - float(want5[k])) < 1e-5 for k in c5) and abs(c4["E17"] / c4["S4"] - 1.125) < 5e-4,
            "weight/pull 1, 2, 4/3 (five), 5/4 (four); bending x b^2/(pi r_h^2) = %s: %s, %s of the hole's; "
            "four: %.4f"
            % (", ".join(mp.nstr(c5[k], 6) for k in ("T5", "BB", "TF")), want5["BB"] / want5["T5"],
               want5["TF"] / want5["T5"], c4["E17"] / c4["S4"]))
    if want("S2"):
        k_of = (lambda b: 1 / b) if "modulus" in MUT else (lambda b: 2 / b)
        d1 = max(abs(bend("BB", mp.mpf(R0))[0] - (2 * mp.ellipk(k_of(bend("BB", mp.mpf(R0))[1]) ** 2) - mp.pi))
                 for R0 in (1.5, 1.8, 3.0))
        sw = lambda b: 2 * mp.quad(lambda t: b / mp.sqrt((t * t + 4) * (t * t + 4 - b * b)), [-mp.inf, 0, mp.inf])
        lag = lambda b: 2 * mp.quad(lambda t: mp.sqrt((t * t + 4) / (t * t + 4 - b * b)) - 1, [-mp.inf, 0, mp.inf])
        d2 = max(abs(sw(b) - 2 * b * mp.ellipk(b * b / 4))
                 + abs(lag(b) - 8 * (mp.ellipk(b * b / 4) - mp.ellipe(b * b / 4))) for b in (0.5, 1.0, 1.9))
        whole = mp.findroot(lambda b: 2 * b * mp.ellipk(b * b / 4) - mp.pi, 0.9)
        chk("S2", d1 < 1e-9 and d2 < 1e-9, "BB exact: bending 2K(2/b) - pi past it; through it, a turn of 2bK(b/2) and "
            "a lag behind the middle ray of 8(K-E) clocks (b = 1: %.3f, 1.9: %.2f); side 1's whole sky inside b = %.3f; "
            "one who falls through counts %.2f clocks from 2 r_h to 2 r_h"
            % (lag(1.0), lag(1.9), whole, 2 * mp.quad(lambda z: mp.sqrt(z * z + 1), [0, mp.sqrt(3)])))
    if want("S3"):
        R = sp.symbols("R", positive=True)
        rows = {}
        for k, f, gRR, Rp, bc in (("BB", 1 - 1 / R ** 2, (1 - 1 / R ** 2) ** 2, sp.sqrt(2), 2),
                                  ("TF", 1 - 1 / R ** 2, (1 - 1 / R ** 2) ** 2 / (1 - sp.Rational(2, 3) / R ** 2),
                                   sp.sqrt(2), 2),
                                  ("T5", 1 - 1 / R ** 2, 1 - 1 / R ** 2, sp.sqrt(2), 2),
                                  ("E17", 1 - 2 / R, (1 - 2 / R) ** 2 / (1 if "no_den" in MUT else 1 - 3 / (2 * R)), 3,
                                   3 * sp.sqrt(3)), ("S4", 1 - 2 / R, 1 - 2 / R, 3, 3 * sp.sqrt(3))):
            V = f / R ** 2
            ok = sp.simplify(sp.diff(V, R).subs(R, Rp)) == 0 and sp.simplify(V.subs(R, Rp) - 1 / sp.S(bc) ** 2) == 0
            lam = sp.sqrt(sp.simplify((-sp.diff(V, R, 2) * f * gRR / (2 * V)).subs(R, Rp)))
            rows[k] = (ok, sp.simplify(lam), float(sp.exp(sp.pi * bc * lam)))
        r = lambda p, q: sp.simplify((rows[p][1] / rows[q][1]) ** 2)
        chk("S3", all(z[0] for z in rows.values()) and (r("BB", "T5"), r("TF", "T5"), r("E17", "S4"))
            == (sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(2, 3)),
            "the ring: R = sqrt2 r_h, aim 2 r_h; 3m, 3 sqrt3 m: the hole's own. High tones: same pitch, fading %.3f, "
            "%.3f, %.3f as fast. Each next ring thinner by %s" % (0.5 ** 0.5, 0.75 ** 0.5, (2 / 3) ** 0.5,
                                                          ", ".join("%s %.1f" % (k, z[2]) for k, z in rows.items())))
    if want("S4"):
        tab = {(k, l): (tones(k, l), wkb3(k, l)) for k in ("BB", "TF", "T5", "E17", "S4") for l in (1, 2)}
        lit = {("S4", 2): 0.483644 - 0.096759j, ("S4", 1): 0.292936 - 0.097660j, ("T5", 2): 1.51057 - 0.35754j}
        ok = all(abs(tab[k][0] - z) < 2e-5 for k, z in lit.items())
        ok &= all(abs(z - w) / abs(z) < (0.004 if k[1] == 2 else 0.02) for k, (z, w) in tab.items())
        tau = tab[("S4", 2)][0].imag / tab[("E17", 2)][0].imag
        chk("S4", ok and abs(tau - 1.224) < 0.002, "tones (turned path | WKB 3): " + "; ".join(
            "%s l=%d %.4f%.4fi | %.4f%.4fi" % (*k, z.real, z.imag, w.real, w.imag) for k, (z, w) in tab.items())
            + "; eq. 17's l = 2 lasts %.3f of the hole's" % tau)
    if want("S5") or want("S6"):
        a = 1.05 if "ajar" in MUT else 1.0
        rec, _ = run(a, 2, 1.5, 0.7, 120.0, 0.04, 125.0); v = rec[:, 0]
        peak = lambda r, lo, hi: abs(r[(v > lo) & (v < hi), 2]).max()
        m = (v > 20) & (v < 45)
        if want("S5"):
            q, _ = fit(v[m], rec[m, 3], [1.48, 0.25], False)
            wide, _ = run(1.05, 2, 1.5, 0.7, 120.0, 0.04, 125.0)
            back = 4 + 4 / math.sqrt(1.05 ** 2 - 1) * math.atan(1 / math.sqrt(1.05 ** 2 - 1))
            chk("S5", abs(q[0] - 1.48381) < 1e-3 and abs(q[1] - 0.25410) < 1e-3 and peak(rec, 100, 110) < 1e-6
                and peak(wide, 100, 110) > 1e-4, "in time, l = 2: the tone at the throat %.4f-%.4fi; on side 1 the ring "
                "falls from %.2f to %.0e in some 85 clocks, no echo; a throat 5%% wider still gives %.0e there (its "
                "echoes come %.1f clocks apart)" % (q[0], q[1], peak(rec, 20, 30), peak(rec, 100, 110),
                                                    peak(wide, 100, 110), back))
        if want("S6"):
            one, two = [fit(v[m], rec[m, 4], [1.48, 0.25], d) for d in (False, "single" not in MUT)]
            chk("S6", two[1] < 1e-3 < 20 * two[1] < one[1] and abs(two[0][0] - 1.4838) < 2e-3,
                "on side n the ring goes as (A + Bt) times the same tone: misfit %.0e, against %.0e for a plain one"
                % (two[1], one[1]))
    if want("S7"):
        _, en = run(1.0, 1, 1.0, 2.0, 60.0, 0.04, 190.0, v0=12.0)
        w = np.linspace(0.05, 2.6, 52); T, Rb = through(1, w)
        g = (w * (np.exp(-2 * (w - 1) ** 2) + np.exp(-2 * (w + 1) ** 2))) ** 2; g /= g.sum()
        out = (g * (T if "no_far_hill" in MUT else T ** 2)).sum()
        sp_ = [(g * (1 - T)).sum(), (g * T).sum(), out]
        T0, T1, T2 = [through(l, [0.3, 0.7, 1.0, 1.5, 2.0])[0] for l in (0, 1, 2)]
        chk("S7", max(abs(T + Rb - 1)) < 1e-6 and all(abs(p - q) < 0.012 for p, q in zip(en, sp_)),
            "a pulse of l = 1 near the hill's top: back %.3f, through the throat %.3f, out on side n %.3f in time; 1-T, "
            "T, T^2 = %.3f, %.3f, %.3f by tones; the rest, %.3f, hugs the white face. T at 0.3, 0.7, 1, 1.5, 2: l=0 %s; "
            "l=1 %s; l=2 %s" % (*en, *sp_, sp_[1] - sp_[2], *[" ".join("%.2g" % z for z in q) for q in (T0, T1, T2)]))
    if want("S8"):
        def slope(kind):
            """d ln(colour)/d ln t late, for a lamp dropped from rest far off: colour = f/(1 + sqrt(1-f)), u = -2r*"""
            if kind == "T5":
                f, u = (lambda e: 1 - 1 / (1 + e) ** 2), (lambda e: -2 * (1 + e + mp.log(e / (2 + e)) / 2))
            elif kind == "RN":
                f = lambda e: (1 - 1 / (1 + e) ** 2) ** 2
                rs = mp.taylor(lambda z: z * z / (1 - 1 / (1 + z) ** 2) ** 2, mp.mpf("1e-9"), 1)
                u = lambda e: 2 * (rs[0] / e - rs[1] * mp.log(e))
            else:
                f, u = (lambda e: e * e / (e * e + 1)), (lambda e: 2 / e - 2 * e)
            col = lambda e: f(e) / (1 + mp.sqrt(1 - f(e)))
            e1, e2 = mp.mpf("1e-5"), mp.mpf("0.9e-5")
            return mp.log(col(e2) / col(e1)) / mp.log(u(e2) / u(e1)), col(e1) * u(e1) ** 2, \
                mp.log(col(e2) / col(e1)) / (u(e2) - u(e1))
        ours = slope("T5" if "lamp_bh" in MUT else "BB"); bh = slope("T5"); rn = slope("RN")
        near = {}                                            # late colour x t^2, from f and dr*/dx at the throat
        for k in ("BB", "TF", "E17"):
            _, f, dr, _ = shape(k)
            near[k] = sp.simplify(sp.limit(f / X ** 2, X, 0) / 2 * (2 * sp.limit(dr * X ** 2, X, 0)) ** 2)
        s4 = 1e2; e17 = float(near["E17"]) / s4 ** 2
        chk("S8", abs(ours[0] + 2) < 1e-4 and abs(ours[1] - 2) < 1e-4 and abs(bh[2] + 1) < 1e-3
            and abs(rn[0] + 2) < 1e-2 and list(near.values()) == [2, sp.Rational(2, 3), 8],
            "a dropped lamp's colour fades as 2 (r_h/ct)^2 (slope %.4f), the hole's e-fold each clock (%.4f), the cold "
            "charged one's as a square too (%.3f). TF: 2/3 for the 2. Eq. 17: 8 (m/t)^2: at t = 100 m %.0e, where the "
            "hole has %.0e"
            % (ours[0], bh[2], rn[0], e17, math.exp(-s4 / 4)))
    if want("S9"):
        x = sp.symbols("x", positive=True)
        f = x ** 2 / (x ** 2 + 1) * (1 + x / 5 if "odd" in MUT else 1)
        du = -2 / f                                          # du/dx along a line of constant v
        Sch = sp.simplify(sp.diff(du, x, 2) / du - sp.Rational(3, 2) * (sp.diff(du, x) / du) ** 2)
        F = sp.simplify(Sch / du ** 2 / (24 * sp.pi))
        still = (2 * f * sp.diff(f, x, 2) - sp.diff(f, x) ** 2) / (192 * sp.pi)
        tot = sp.integrate(sp.simplify(-F * du), (x, 0, sp.oo)) if "odd" not in MUT else sp.nan
        U = -2 * sp.sqrt(1 + x ** 2)                          # the other start: a falling shell with an empty inside
        S2 = sp.diff(U, x, 3) / sp.diff(U, x) - sp.Rational(3, 2) * (sp.diff(U, x, 2) / sp.diff(U, x)) ** 2
        F2 = -(S2 - Sch) / du ** 2 / (24 * sp.pi)
        late = sp.limit(sp.simplify(F2 * 4 / x ** 2), x, 0)       # u goes as 2/x
        tot2 = mp.quad(sp.lambdify(x, -F2 * du, "mpmath"), [mp.mpf("1e-4"), 1, 10, 100])
        chk("S9", sp.simplify(F - x ** 4 / (16 * sp.pi * (x ** 2 + 1) ** 4)) == 0 and tot == sp.Rational(1, 128)
            and sp.simplify(F + still) == 0 and late == 1 / (16 * sp.pi) and 0 < tot2 < 0.1, "the flash after it " \
            "starts: hbar r_h^2/(pi c^2 t^4) late, hbar c/(128 r_h) "
            "in all: under one quantum, and then nothing. (If it starts quiet by the smooth clock x. "
            "From a falling shell: hbar/(16 pi t^2) late, %.3f in all.)" % tot2)
    if want("S10"):
        gam = sp.Integer(1) if "vac" in MUT else sp.Rational(5, 4)
        bet = gam                                             # g_tt is the hole's own by R, so beta = gamma
        ppn = (2 + 2 * gam - bet) / 3
        num, ctl = orbit(True, 2e5, 0.5), orbit(False, 2e5, 0.5)
        au, msun = 1.495978707e11, 1476.625
        p = 0.125058 * 8246.7 * (1 - 0.884649 ** 2) * au / (4.261e6 * msun); gr = 6 * math.pi / p * 180 / math.pi * 60
        chk("S10", ppn == sp.Rational(13, 12) and abs(num - 13 / 12) < 1e-4 and abs(ctl - 1) < 1e-4
            and abs(gr - 12.1) < 0.1,
            "eq. 17: gamma = beta = 5/4, an orbit turns %s = %.5f of the hole's (by quadrature %s); S2: %.2f' a round "
            "against %.2f'" % (ppn, ppn, mp.nstr(num, 7), gr * 13 / 12, gr))
    if want("S11"):
        f17 = 13 / 12 if "sky" not in MUT else 1.6
        s2 = {"2020, S2": (1.10, 0.19), "2024, S2": (0.918, 0.128), "2024, four stars": (1.135, 0.110)}
        off = {k: (f17 - c) / s for k, (c, s) in s2.items()}; offg = {k: (1 - c) / s for k, (c, s) in s2.items()}
        ring = 3 * 3 ** 0.5
        tau = 0.224; sig = (tau + 0.01) / (0.10 / 1.645)
        chk("S11", max(abs(z) for z in off.values()) < 2 and 4.5 < ring < 5.5 and 4.3 < ring < 5.3 and sig > 3,
            "f_SP 1.083 lies %s sigma off (Einstein's 1: %s): allowed. Ring 5.196 m in 4.5-5.5 and 4.3-5.3: allowed. "
            "GW250114's first tone lasts -1 (+10, -9)%% off Kerr; ours +22%%: %.1f sigma, IF the test wave's factor "
            "holds"
            % (", ".join("%s %+.1f" % kv for kv in off.items()), ", ".join("%+.1f" % z for z in offg.values()), sig))
    if want("S12"):
        w = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0]); T, Rb = through(1, w, light=True)
        ex = 4 if "half_exp" in MUT else 8
        born = lambda q: (math.pi / (2 * q)) ** 2 * math.exp(-ex * q + (math.log(q) + 2.65) / q)     # 2.65 is fitted
        rat = [z / born(q) for z, q in zip(Rb[3:], w[3:])]
        Erh = 4.1e27                                          # E r_h/(hbar c), READ in the record
        need = brentq(lambda q: math.log(Erh / q * born(q)), 2, 40)

        def lanes_for(W, T):
            """lanes that N bits want in W times E and T clocks, all colours above `need` (few quanta in each slot)"""
            bt = brentq(lambda b: b + 1 / (need + 1 / b) - 2.5e28 * math.log(2) / (W * Erh), 0.02, 20)
            return W * Erh / (T / (2 * math.pi) * math.exp(-bt * need) * (need / bt + 1 / bt ** 2))
        lanes, dear, have = lanes_for(1.5, 9e28), lanes_for(15, 3e26), 2 * ((int(2 * need) + 1) ** 2 - 1)
        gev = [need * HB * C / r / QE / 1e9 for r in (8.5e-18, 2.1e-16)]
        chk("S12", max(abs(z - 1) for z in rat) < 0.05 and 7 < need < 7.6 and lanes > 1e6 and dear < have,
            "light on our plane, l = 1, turned back at the hill: %s "
            "at %s c/r_h (law (pi/2w)^2 e^(-8w + (ln w + 2.65)/w), to %.0f%%). For less than one quantum of E turned "
            "back at side n: colours above %.1f c/r_h = %.0f and %.1f GeV; N bits in 1.5 E and the longest write "
            "then want %.0e lanes, 15 E and 210 s at the largest l %.0f; light on our plane has %d; one such quantum "
            "turned back ends the white face after %.0e clocks"
            % (" ".join("%.1e" % z for z in Rb), " ".join("%.1f" % z for z in w), 100 * max(abs(z - 1) for z in rat),
               need, *gev, lanes, dear, have, math.sqrt(2 * Erh / need)))
    if want("S13"):
        lamps = ("1: a lamp dropped in", "n: a lamp dropped in"); keep = MARKS[lamps[0]]
        for k in lamps if "blind" in MUT else ():
            MARKS[k] = keep[:4] + ("any",) + keep[5:]
        four, five = range(1, 5), range(1, 6)
        a, b, c, d, e = [least(q, z) for q, z in (("1", four), ("1", five), ("both", five), ("n", four), ("n", five))]
        for k in lamps:
            MARKS[k] = keep
        chk("S13", a == [("1: a lamp dropped in",)] and len(b[0]) == 2 and len(c[0]) == 1
            and d == [("n: a lamp dropped in",)] and len(e[0]) == 2,
            "from side 1 one mark parts ours from the four: the lamp; with the cold charged hole two are needed: %s. "
            "From both sides one does: %s. From side n: the lamp, with the lit disc against the cold charged one"
            % ("; or ".join(" + ".join(k[3:] for k in z)
                         for z in b), c[0][0][6:]))
    if want("S14"):
        den = 4 if "four_d" in MUT else 2
        kT = [HB * C / (den * math.pi * r) / QE / 1e9 for r in (8.5e-18, 2.1e-16)]
        clk = [r / C for r in (8.5e-18, 2.1e-16)]
        ajar = [2 * math.pi ** 2 / (1.0 / c) ** 2 for c in clk]; mass = [E / C ** 2 for E in (1.54e19, 6.1e17)]
        area = [math.pi * (2 * r) ** 2 / 1e-31 for r in (8.5e-18, 2.1e-16)]
        tone = [1.4838 * HB * C / r / QE / 1e9 for r in (8.5e-18, 2.1e-16)]
        chk("S14", abs(kT[0] / 3.69 - 1) < 0.01 and abs(kT[1] / 0.1496 - 1) < 0.01,
            "at our sizes: a plain hole glows at %.1f and %.2f GeV; the l = 2 tone is %.0f and %.1f GeV; pull of %.0f "
            "and %.1f kg; light caught over %.2g and %.2g mb; no echo and no glow in a second only says |a/r_h - 1| < "
            "%.0e and %.0e"
            % (*kT, *tone, *mass, *area, *ajar))


MUTANTS = {"no_throat": "S1", "modulus": "S2", "no_den": "S3", "no_curv": "S4", "ajar": "S5", "single": "S6",
           "no_far_hill": "S7", "lamp_bh": "S8", "odd": "S9", "vac": "S10", "sky": "S11", "half_exp": "S12",
           "blind": "S13", "four_d": "S14"}


def main():
    if "--mutants" in sys.argv:
        good = 0
        for m, tag in MUTANTS.items():
            MUT.clear(); MUT.add(m); CACHE.clear()
            try:
                bad = "" if dict(checks(False, tag)).get(tag, True) else "fails, as it must"
            except (ValueError, ZeroDivisionError, TypeError, IndexError) as err:
                bad = "breaks: %s" % err
            print("mutant %-12s must fail %-4s %s" % (m, tag, bad or "PASSES (bad)"), flush=True)
            good += bad.startswith("fails")
        MUT.clear()
        print("mutants: %d/%d caught" % (good, len(MUTANTS)))
        return 0 if good == len(MUTANTS) else 1
    res = checks()
    n = sum(ok for _, ok in res)
    print("selftest: %d/%d" % (n, len(res)))
    return 0 if n == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
