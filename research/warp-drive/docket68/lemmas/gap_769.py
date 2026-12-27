#!/usr/bin/env python3
"""gap_769.py -- what holds two like sheets a set distance apart, and why the bulk between them isn't bent.
Page: GAP-769.md.

Own code, from the laws; nothing of the record's scripts is imported.  kappa^2 = 8 pi G5 = 1 and l = 1 in the sums with
weight, so half a lone plane's push is 3 and the bulk's own constant is -6.  "Need" is 6 = 2 half pushes per l.
  exact:    C1, C2, C6 (a strip with any number of levels), C7's shape, C12.
  computed: C3, C4, C5 (small shakes of sheets, fields and gravity together, five dimensions), C7's shakes, C9.
  estimate: C8, C10, C11 (sizes).
  read:     l, r_h, a write in clocks, the heavy field's thickness t, the leak 2.6 (the record).
  recalled: 5.3e-10 J/m^3 of dark energy.
  assumed:  Einstein's law; thin sheets that hold a field stiffly at one value (C3 to C5); flat sheets.
The shakes: ds^2 = e^(2A)(1 + 2P) eta + (1 - 4P) dy^2, d_i the fields' shakes, w2 their rate squared, x a sheet's place.
  d_i'' + 4A'd_i' + 6 f_i'P' + 4 V_i P - V_ij d_j + e^(-2A) w2 d_i = 0;   P' + 2A'P = -(1/3) sum f_i'd_i;
  P (3 e^(-2A) w2 - 2 sum f'^2) = sum (f_i'd_i' - f_i''d_i);   at a sheet: d_i = -f_i' x on each side, [P] = -[A'] x.
Run: python3 gap_769.py [--selftest]     (--selftest: every check, then one mutant of each; a crash is not a catch)
"""
import math
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal, expm
from scipy.optimize import brentq

PI, G, C, HB, GEV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-10
HC = HB * C
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                             # metres: l, and r_h at its two ends
SIG = [3 * C ** 4 / (8 * PI * G * l * l) for l in ELL]                          # half a lone plane's push, J/m^3
NEED = [2 * s / l for s, l in zip(SIG, ELL)]                                    # J/m^4
GAP = [3.71 * a for a in A0]                                                    # the least gap of a lined neck (LACK N1)
two = lambda f, s="%.1e": " / ".join(s % f(i) for i in (0, 1))
KEEP = {}


def kept(key, fn):
    if key not in KEEP:
        KEEP[key] = fn()
    return KEEP[key]


# ------------------------------------------------------------------------------------------------ exact, with weight
def c1(mut=False):
    """middle of a mirror-even strip: A' = 0, so sum f'^2/2 = V there; the pushes; a lone half push; N sheets"""
    V, K, l, s = sp.symbols("V K l s", real=True)                               # K = sum f'^2/2 at the middle
    mid = sp.solve(sp.Eq(6 * 0, K - V), V)[0]                                   # 6 A'^2 = kappa^2 (f'^2/2 - V)
    bulk = -6 / l ** 2 if not mut else -3 / l ** 2
    pull = sp.simplify(-bulk - 2 * (3 / l) / l)   # what is missing, less the need
    H2 = sp.simplify((sp.Integer(3) / l / 6) ** 2 - 1 / l ** 2)                 # a lone sheet of half push: its own bend
    N = 5
    slopes = [sp.Rational(N - 2 * j, N) for j in range(N + 1)]                  # A' above sheet j, in 1/l: N like sheets
    ok = mid == K and pull == 0 and H2 == -3 / (4 * l ** 2) and slopes[0] == 1 and slopes[-1] == -1
    return ok, ("at the middle V = sum f'^2/2, nought or more: beside the bulk's own -6 a field must stand 6 = 2 half "
                "pushes per l high. f' only bends A' down (A'' = -f'^2/3), so each sheet has half a lone push or a bit "
                "less. A LONE sheet of half push isn't flat: bent inward, 1/L^2 = 3/4, and it falls in after %s s. N "
                "like sheets: a push of 1/N each, strips bent by (1 - 2j/N), no new constant") % (
                    two(lambda i: PI / 2 / math.sqrt(.75) * ELL[i] / C))


def c2(mut=False):
    """closed form: a strip V0 high (V0 = height - 6), a field that goes from -v on one sheet to +v on the other"""
    y, V0, v = sp.symbols("y V0 v", positive=True); w = sp.sqrt(8 * V0 / 3)
    A = sp.log(sp.cos(w * y)) / 4 * (1 if not mut else 2); f1 = sp.sqrt(2 * V0) / sp.cos(w * y)
    f = sp.sqrt(2 * V0) / w * sp.log((1 + sp.sin(w * y)) / sp.cos(w * y))
    e = [sp.diff(A, y, 2) + f1 ** 2 / 3, 6 * sp.diff(A, y) ** 2 - f1 ** 2 / 2 + V0,
         sp.diff(f1, y) + 4 * sp.diff(A, y) * f1, sp.diff(f, y) - f1]
    zero = max(abs(complex(q.subs({V0: sp.Rational(7, 5), y: sp.Rational(1, 7)}).evalf(30))) for q in e)
    D = lambda V, v: 2 / math.sqrt(8 * V / 3) * math.atan(math.sinh(2 * v / math.sqrt(3)))
    at = complex(f.subs({V0: 1.4, y: D(1.4, .3) / 2}).evalf())
    small = D(6., 1e-4) / (2e-4 / math.sqrt(12.))
    return zero < 1e-20 and abs(at - .3) < 1e-12 and abs(small - 1) < 1e-6, (
        "e^(4A) = cos(wy), f = (sqrt3/2) gd^-1(wy), w^2 = 8 V0/3: still and flat with weight. The gap is D = (2/w) "
        "gd(2v/sqrt3), 2v/sqrt(2 V0) when thin. Unknowns: the slope at one sheet and D (2); asked: the "
        "far value, the two "
        "pushes (3). One number tuned, as for a lone plane, and it isn't the gap")


# ------------------------------------------------------------------------------- small shakes with gravity, numerically
class Pot:
    """V = -6 + U0 + sum m2_i f_i^2/2"""
    def __init__(s, m2, U0=0.):
        s.m2, s.U0, s.n = np.array(m2, float), U0, len(m2)

    def V(s, f):
        return -6 + s.U0 + .5 * (s.m2 * f * f).sum()


def back(p, Y):
    n = p.n; f, g = Y[2:2 + n], Y[2 + n:2 + 2 * n]
    return np.r_[Y[1], -(g * g).sum() / 3, g, -4 * Y[1] * g + p.m2 * f]


def shake(p, Z, w2, k):
    n = p.n; b = Z[:2 + 2 * n]; Ap, f, g = b[1], b[2:2 + n], b[2 + n:]
    W = Z[2 + 2 * n:].reshape(1 + 2 * n, k); P, d, e = W[0], W[1:1 + n], W[1 + n:]
    dP = -2 * Ap * P - g @ d / 3
    de = -4 * Ap * e - 6 * np.outer(g, dP) - 4 * np.outer(p.m2 * f, P) + (p.m2[:, None] - math.exp(-2 * b[0]) * w2) * d
    return np.r_[back(p, b), dP, e.ravel(), de.ravel()]


def run(p, a, b, Y, W, w2):
    k = W.shape[1]
    s = solve_ivp(lambda y, Z: shake(p, Z, w2, k), (a, b), np.r_[Y, W.ravel()], rtol=1e-8, atol=1e-13)
    return s.y[2 + 2 * p.n:, -1].reshape(-1, k)


def strip(p, mid, turned, D):
    """start at the middle: like fields with no slope, the turned one at nought with the slope the middle asks for"""
    f = np.array(mid, float); g = np.zeros(p.n)
    if turned is not None:
        g[turned] = math.sqrt(2 * p.V(f))
    Y = np.r_[0, 0, f, g]
    return Y, solve_ivp(lambda y, Y: back(p, Y), (0, D / 2), Y, rtol=1e-11, atol=1e-13).y[:, -1]


def outer(p, want, Ain, y0, span):
    """outside the fields fall to nought; found by going inward from far away until both values fit"""
    lam = np.sqrt(4 + p.m2) - 2; want = np.array(want); eps = want * np.exp(-lam * span)
    for _ in range(20):
        g = -lam * eps; Y = np.r_[0, -math.sqrt(((g * g).sum() / 2 - p.V(eps)) / 6), eps, g]
        end = solve_ivp(lambda y, Y: back(p, Y), (y0 + span, y0), Y, rtol=1e-11, atol=1e-18).y[:, -1]
        r = end[2:2 + p.n] / want
        if abs(r - 1).max() < 1e-11:
            break
        eps = eps / r
    Y[0] = Ain - end[0]
    return Y, end


def misfit(p, ins, out, D, span, w2, turned, odd=False):
    """nought where a shake fits: two free shakes inside, two that fade outside, and the sheet's own place"""
    n = p.n; Y, end = ins; g, f2 = Y[2 + n:], p.m2 * Y[2:2 + n]; W = np.zeros((1 + 2 * n, n)); t = turned
    ev = [i for i in range(n) if i != t]
    if odd:
        if t is not None:
            W[1 + t, 0] = 1
        for k, i in enumerate(ev):
            W[1 + n + i, k + (t is not None)] = 1
    elif t is None:
        for k in range(n):
            W[1 + k, k], W[0, k] = 1, -f2[k] / (3 * w2)
    else:
        W[0, 0], W[1 + n + t, 0] = 1, (3 * w2 - 2 * g[t] ** 2) / g[t]
        for k, i in enumerate(ev):
            W[1 + i, k + 1], W[1 + n + t, k + 1] = 1, f2[i] / g[t]
    Wi = run(p, 0, D / 2, Y, W, w2)
    Z, eo = out; h, W = Z[2 + n:], np.zeros((1 + 2 * n, n)); hot = math.exp(-2 * Z[0]) * w2
    for i in range(n):
        mu = math.sqrt(max(p.m2[i] - hot, 0) + 4) - 2; s = math.exp(-mu * span)
        hh = -4 * Z[1] * h[i] + p.m2[i] * Z[2 + i]
        W[1 + i, i], W[1 + n + i, i] = s, -mu * s
        W[0, i] = -s * (h[i] * mu + hh) / (3 * hot - 2 * (h * h).sum())
    Wo = run(p, D / 2 + span, D / 2, Z, W, w2)
    K = np.zeros((2 * n + 1, 2 * n + 1))
    K[:n, :n], K[n:2 * n, n:2 * n], K[:n, -1], K[n:2 * n, -1] = Wi[1:1 + n], Wo[1:1 + n], end[2 + n:], eo[2 + n:]
    K[-1, :n], K[-1, n:2 * n], K[-1, -1] = -Wi[0], Wo[0], eo[1] - end[1]
    return np.linalg.det(K / abs(K).max(0))


def alike(D, x):
    """one field held at one value on both sheets, mass x/D: the still shape, and its shake"""
    m = x / D; p = Pot([m * m]); ins = strip(p, [math.sqrt(12) / m], None, D); span = 14 / m
    out = outer(p, [ins[1][2]], ins[1][0], D / 2, span); pred = -4 * m * math.tanh(x / 2)
    return brentq(lambda q: misfit(p, ins, out, D, span, q, None), 1.25 * pred, .8 * pred, rtol=1e-6), pred


def c3(mut=False):
    r = kept("c3", lambda: [alike(D, x) for D, x in ((.05, 1.), (.02, 1.), (.02, .3), (.02, 3.))])
    q = [a / b / (1 if not mut else .5) for a, b in r]                          # mutant: a whole push on each sheet
    ok = all(a < 0 for a, _ in r) and max(abs(v - 1) for v in q) < .05 and abs(q[1] - 1) < abs(q[0] - 1)
    ef = [.5 * math.sqrt(l * D / math.tanh(.5)) / a for l, D, a in zip(ELL, GAP, A0)]
    fine = [l / (2 * D) * (D / (3.7e25 * a)) ** 2 for l, D, a in zip(ELL, GAP, A0)]
    return ok, ("held ALIKE on both sheets: still, and never steady. w^2 = -4 m tanh(mD/2)/l; with gravity %s times "
                "that. For m = 1/D off e-fold in %s clocks. To outlast 3.7e25 clocks its height must fit "
                "to 1 part in %s") % (
                    ", ".join("%.3f" % v for v in q), "%.0e / %.0e" % tuple(ef),
                    "%.0e / %.0e" % tuple(1 / v for v in fine))


def shelf(D, k, mut=False):
    """C2's strip, height 6k over the need: every shake in which the sheets move against each other, or together"""
    V0 = 6. * k; p = Pot([0.], 6 + V0); Y, e = strip(p, [0.], 0, D); g, ge, Ai = Y[3], e[3], e[1]; pred = 8 * k / D

    def F(w2, odd):
        W = np.array([[0.], [1.], [0.]]) if odd else np.array([[1.], [0.], [(3 * w2 - 2 * g * g) / g]])
        P, d, _ = run(p, 0, D / 2, Y, W, w2)[:, 0]
        return -ge * P * (1 if not mut else 0) - (-1 - Ai) * d                  # mutant: the sheet's place left out
    xs = pred * np.r_[-np.geomspace(100, 1e-3, 24), np.geomspace(1e-3, 1.5, 24)]
    out = []
    for odd in (False, True):
        d = [F(x, odd) for x in xs]
        out.append([brentq(F, a, b, args=(odd,)) / pred for a, b, u, v in zip(xs, xs[1:], d, d[1:]) if u * v < 0])
    return out, (Ai + 1), F(0., False)


def c4(mut=False):
    cases = ((.1, 1.), (.02, 1.), (.005, 1.), (.02, .1), (.02, 10.))
    r = [shelf(D, k, mut) for D, k in cases]; v = [x[0][0] for x in r]
    ok = all(len(q) == 1 and q[0] > 0 for q in v) and all(not x[0][1] for x in r) and all(abs(x[2]) > 1e-3 for x in r)
    ok = ok and abs(v[2][0] - 1) < .02 and abs(v[1][0] - 1) < abs(v[0][0] - 1)
    rng = [math.sqrt(l * D / 8) for l, D in zip(ELL, GAP)]
    return ok, ("value TURNED on the other sheet: steady. One shake of the gap, w^2 = 8k/(l D), k the height left "
                "over the need; with gravity %s times that; none below nought, none at nought. Range %s "
                "m for k = 1, %s MeV") % (
                    ", ".join("%.3f" % q[0] for q in v if q), "%.0e / %.0e" % tuple(rng),
                    "%.1f / %.4f" % tuple(HC / GEV / q * 1e3 for q in rng))


def both(D, x, z, k):
    """a like field (mass x/D) that pulls and a turned one (z/D) that pushes; k = push over need at the middle"""
    m, u = x / D, z / D; p = Pot([m * m, u * u]); ins = strip(p, [math.sqrt(12 * (1 + k)) / m, 0.], 1, D)
    span = 14 / min(m, u); v, t = ins[1][2], ins[1][3]; out = outer(p, [v, t], ins[1][0], D / 2, span)
    E2 = .5 * (u ** 3 * t * t / math.sinh(z / 2) ** 2 / math.tanh(z / 2) - m ** 3 * v * v * math.tanh(x / 2) / math.cosh(
        x / 2) ** 2)
    pred = 2 * E2 / 3; F = lambda q, odd=False: misfit(p, ins, out, D, span, q, 1, odd)
    root = brentq(F, *sorted((.9 * pred, 1.12 * pred)), rtol=1e-4)
    low = [F(q) for q in (-6000., -1500., -300.)] + ([F(-20.)] if pred > 0 else [])
    odd = [F(q, True) for q in (-6000., -1500., -300., -20., 60.)]
    return root / pred, pred, len({q > 0 for q in low}) == 1, len({q > 0 for q in odd}) == 1


def c5(mut=False):
    r = kept("c5", lambda: [both(.02, 1., 1., 1.), both(.02, 1., 1., .2)])
    rule = lambda k, x, z: k / (1 + k) - x * math.tanh(x / 2) / (z / math.tanh(z / 2)) * (1 if not mut else 0)
    ok = r[0][1] > 0 > r[1][1] and all(abs(q[0] - 1) < .05 for q in r) and r[0][2] and r[0][3] and r[1][3]
    ok = ok and rule(1., 1, 1) > 0 > rule(.2, 1, 1)
    return ok, ("a like field and a turned one together (LACK H1), with gravity: steady for k = 1, "
                "unsteady for k = 0.2, "
                "w^2 %.3f and %.3f of the plain sum. Rule: k/(1 + k) over m tanh(mD/2)/(u coth(uD/2)); at m = u = 1/D "
                "that is k over %.2f, for a pulling field much lighter than 1/D hardly anything") % (
                    r[0][0], r[1][0], brentq(lambda k: rule(k, 1, 1), 1e-3, 5) if not mut else 0)


def c6(mut=False):
    """the strip's energy is -ln <b|e^(-HD)|b'>; for a sheet and its own turned self b = b'"""
    n = 60; q = np.diag(np.sqrt(np.arange(1, n)), 1); x = (q + q.T) / math.sqrt(2); pp = (q - q.T) / math.sqrt(2)
    rng = np.random.default_rng(3); worst, best = -9., 9.
    for _ in range(12):
        c = rng.uniform(.1, 1, 4)
        H = -c[0] * pp @ pp / 2 + c[1] * x @ x + c[2] * x + c[3] * np.linalg.matrix_power(x, 4)
        b = rng.normal(size=n) * np.exp(-.3 * np.arange(n)); b2 = b * (-1.) ** np.arange(n)   # b2: the field turned
        E = [-math.log(abs(b @ expm(-H * D) @ (b if not mut else b2))) for D in (.3, .4, .5, .6, .7)]
        worst = max(worst, max(np.diff(E, 2)))
        E = [-math.log(abs(b @ expm(-H * D) @ b2)) for D in (.3, .4, .5, .6, .7)]; best = min(best, -max(np.diff(E, 2)))
    return worst <= 1e-9 and best < -1e-4, (
        "ln of a sum of weights times e^(-E D) can only curve up: the pull between a sheet and its own "
        "turned self never "
        "grows with distance, whatever fields the strip has (most %.0e). Against a push that is the same at every "
        "distance, as the bulk's own, that is a hilltop. With the value turned it can curve the other way" % worst)


def spec(R, back_=False, n=5000):
    """flat shakes of tan u = sinh(y)/cosh R (goes on) or -cosh(y)/sinh R (comes back), t = 1"""
    y = np.linspace(-2 * R - 18, 2 * R + 18, n); h = y[1] - y[0]
    u = np.arctan(-np.cosh(y) / math.sinh(R)) if back_ else np.arctan(np.sinh(y) / math.cosh(R))
    e2 = -1 / math.sinh(R) ** 2 if back_ else 1 / math.cosh(R) ** 2; c2, s2 = np.cos(u) ** 2, np.sin(u) ** 2
    d = np.cos(4 * u) + e2 * (6 * c2 * s2 - 2 * c2 ** 2)                        # V = cos^2 u (sin^2 u + e2 cos^2 u)/2
    return eigh_tridiagonal(2 / h ** 2 + d[1:-1], -np.ones(n - 3) / h ** 2, select="i", select_range=(0, 2),
                            eigvals_only=True), abs(e2)


def c7(mut=False):
    """one turn in two halves, with weight: tan u = sinh(y/t)/cosh(D/2t), A' = -P(u)/3 (kappa = f = t = 1)"""
    y, R, s = sp.symbols("y R s", positive=True); e = 1 / sp.cosh(R); c = 1 - e ** 2
    u = sp.atan(sp.sinh(y) / sp.cosh(R)); sn = sp.sin(u)
    P = (s * sp.sqrt(e ** 2 + c * s ** 2) + e ** 2 / sp.sqrt(c) * sp.asinh(sp.sqrt(c) * s / e)) / 2   # odd in s = sin u
    Pp = lambda w: sp.cos(w) * sp.sqrt(e ** 2 + c * sp.sin(w) ** 2)             # dP/du
    at = {R: sp.Rational(3, 2), y: sp.Rational(9, 10)}; num = lambda q: abs(complex(q.subs(at).evalf(25)))
    w = sp.symbols("w"); V = Pp(w) ** 2 / 2 - sp.Rational(2, 3) * P.subs(s, sp.sin(w)) ** 2
    Ap = -P.subs(s, sn) / 3 * (1 if not mut else 2)
    eq = [sp.diff(u, y) - Pp(u), sp.diff(Ap, y) + sp.diff(u, y) ** 2 / 3,
          sp.diff(u, y, 2) + 4 * Ap * sp.diff(u, y) - sp.diff(V, w).subs(w, u)]
    ok = max(num(q) for q in eq) < 1e-18 and P.subs(s, 0) == 0 and sp.simplify(V.subs(w, 0) - e ** 2 / 2) == 0
    go, ret = kept("c7", lambda: [spec(q) for q in (3, 4)]), kept("c7r", lambda: spec(4, True))
    ok = ok and all(abs(q[0][0]) < 1e-4 and abs(q[0][1] / 2 / q[1] - 1) < .04 for q in go) and ret[0][0] / ret[1] < -1.9
    return ok, ("the double sheet, exact with weight: V = P'^2/2 - (2/3) P^2, P odd in the angle, so the "
                "bend at the middle "
                "is nought by the mirror and V there is e^2/2, over nought; D = 2t arccosh(1/e). Steady: slowest shake "
                "%.2f e^2/t^2. A half turn and BACK, the pair a bare neck can join: %.2f e^2/t^2, unsteady") % (
                    go[1][0][1] / go[1][1], ret[0][0] / ret[1])


# ------------------------------------------------------------------------------------------------------------- sizes
def c8(mut=False):
    """D = t ln(2l/(k t)): half push = f^2/2t, hill = half push/t, middle = k needs"""
    d = lambda t, l, k=1.: t * math.log(2 * l / (k * t)) * (1 if not mut else 20)
    t = (9.9e-20, 3.8e-21); q = [[d(x, l) / x for x in t] for l in ELL]
    ok = abs(q[0][0] - 23) < 1 and abs(q[1][0] - 33) < 1 and abs(q[0][1] - 27) < 1 and abs(q[1][1] - 36) < 1
    need = [brentq(lambda z: d(math.exp(z), l) - g, math.log(1e-21), math.log(1e-13)) for l, g in zip(ELL, GAP)]
    r = [d(t[0], l) for l in ELL]; a = [x / 3.71 for x in r]
    return ok, ("a natural middle height gives D = t ln(2l/t) = %.0f and %.0f t at 2 TeV, %.0f and %.0f "
                "t at 52 TeV (the "
                "record's own balance: 23, 33, 27, 36 t): %s m, short by %s. The README's gap asks for a "
                "heavy field of %s "
                "GeV. That D fits a neck of %s m, a README of %s of a body's bits; the strip's first own "
                "wave is %s TeV") % (
                    q[0][0], q[1][0], q[0][1], q[1][1], "%.1e / %.1e" % tuple(r), "%.0f / %.0f" % tuple(
                        g / x for g, x in zip(GAP, r)), "%.0f / %.0f" % tuple(HC / GEV / math.exp(z) for z in need),
                    "%.1e / %.1e" % tuple(a), "%.0e / %.0e" % tuple((x / y) ** 3 for x, y in zip(a, A0)),
                    "%.2f / %.2f" % tuple(PI * HC / GEV / x / 1e3 for x in r))


def neck(a, F, T):
    """gap of a still neck with least radius a, 676's lines F = b a^2, and an edge of T (half push x length) round it"""
    top = math.sqrt(a ** 4 + F * F - (a * T) ** 2); h = lambda r: r ** 4 - a ** 4 + (a * T) ** 2
    g = lambda u: 2 * a * u / math.sqrt(h(a * (1 + u * u)))
    return 2 * top * (quad(g, 0, 1, limit=200)[0] + quad(g, 1, np.inf, limit=200)[0])


def c9(mut=False):
    """where a steady neck begins, with an edge on the throat; the edge's weight; the holder's hand on the tube"""
    def edge(T):
        f = lambda a: (neck(a + 2e-3, 1., T) - neck(a - 2e-3, 1., T))
        a = brentq(f, .8, 1.1); return 1 / a ** 2, neck(a, 1., T) / a, T / a
    e = [edge(T if not mut else 0) for T in (0, .1, .3, .5)]
    ok = abs(e[0][0] - 1) < 1e-3 and abs(e[0][1] - 3.708) < 2e-3
    ok = ok and all(p[0] < q[0] and p[1] > q[1] for p, q in zip(e, e[1:]))
    hand = [(1 + 2) * 2 * a / l for a, l in zip(A0, ELL)]; bill = 10.983 * (1 + 3 * 1.25 ** 2)
    soft = [16 * 4.2 ** 2 * a / l / bill for a, l in zip(A0, ELL)]              # value turned on the wall, x k ln
    least = [3 * g / l for g, l in zip(GAP, ELL)]          # 2T/r under (2k + 1) need D: it runs off, k = 1
    ring = [PI / 2 * t / a for t, a in ((9.9e-20, A0[0]), (9.9e-20, A0[1]))]
    return ok and max(least) < 1e-6, (
        "with an edge of %s of the wall's own pull the steady neck begins at b = %s, gap %s a. Under %s of it (k = 1) "
        "the edge would run off along the sheet, and the value turn back all over. The heavy field's edge: (pi/2)(t/a) "
        "ln = %s x ln. A softly held value turned on the wall: %s of the bill x k ln. The strip's holder pulls the wall "
        "outward "
        "with (1 + 2k) 2a/l = %s of its own pull") % (
            ", ".join("%.2f" % q[2] for q in e[1:]), ", ".join("%.2f" % q[0] for q in e[1:]),
            ", ".join("%.2f" % q[1] for q in e[1:]), "%.0e / %.0e" % tuple(least), "%.0e / %.0e" % tuple(ring),
            "%.0e / %.0e" % tuple(soft), "%.0e / %.0e" % tuple(hand))


def c10(mut=False):
    """the record's fields against the need, 2 half pushes per l"""
    u = math.gamma(2.5) * 1.0369277551 / (4 * PI) ** 2.5                        # one kind, sheets that throw all back
    far = 1 if not mut else .01                     # mutant: the pull at a hundredth of the gap
    cas = [4 * 11 * u * HC / (far * D) ** 5 / n for D, n in zip(GAP, NEED)]
    leak = [c * (2.6 * D / 2 / l) ** 2 for c, D, l in zip(cas, GAP, ELL)]
    light = [5.3e-10 / (n * D) for n, D in zip(NEED, GAP)]
    heavy = [D / 9.9e-20 for D in GAP]
    ok = 5e-16 < cas[0] < 5e-15 and 1e-10 < cas[1] < 1e-9 and all(v < 1e-50 for v in light) and min(heavy) > 300
    return ok, ("need %s J/m^4, over the gap %s of a half push. Of it: the light field's height %s; the quantum pull of "
                "gravity and six copies thrown back whole %s, with the leaks as they are %s; the heavy field as it is "
                "e^-%.0f / e^-%.0f; the separate field held off nought: wrong sign, its mass^2 is -2.73/l^2") % (
                    two(lambda i: NEED[i]), two(lambda i: 2 * GAP[i] / ELL[i]), two(lambda i: light[i], "%.0e"),
                    two(lambda i: cas[i], "%.0e"), two(lambda i: leak[i], "%.0e"), *heavy)


def c11(mut=False):
    """what a holder must be: height, turned value; the number a field of one scale would give"""
    mu = [(n / GEV * (HC / GEV) ** 4) ** .2 for n in NEED]                      # GeV
    v = [(D * D * n / (2 if not mut else 1) / GEV * (HC / GEV) ** 2) ** (1 / 3) for D, n in zip(GAP, NEED)]
    one = [math.sqrt(2) * HC / GEV / m for m in mu]
    back_ = [2 * w ** 1.5 / math.sqrt(2 * m ** 5) * HC / GEV for w, m in zip(v, mu)]
    ok = all(abs(b / D - 1) < 1e-9 for b, D in zip(back_, GAP)) and 3 < mu[0] / 1e3 < 5 and 10 < mu[1] < 13
    return ok, ("height over the bulk: more than (%s GeV)^5; turned value for k = 1: (%s GeV)^(3/2). A "
                "field with that one "
                "scale would give D = %s m, %s times too small; so its turned value must be that much over its scale's. "
                "The strip's first own wave: %s GeV") % (
                    "%.0f / %.1f" % tuple(mu), "%.1e / %.0f" % tuple(v), two(lambda i: one[i]),
                    two(lambda i: GAP[i] / one[i], "%.0f"), two(lambda i: PI * HC / GEV / GAP[i], "%.1f"))


def c12(mut=False):
    """where the record's own rules put our light and matter in a double sheet; and the count of turns round a neck"""
    R = 23.3 / 2; cos2 = lambda y: 1 / (1 + (math.sinh(y) / math.cosh(R)) ** 2)
    part = quad(cos2, 0, R)[0] / (quad(cos2, 0, R)[0] + quad(cos2, R, R + 30)[0])
    fall = math.asinh(1 / math.tanh(R)) - math.asinh(1 / math.sinh(R))     # sin u summed, middle to half wall
    side = {"O": 1, "S": -1}                                                    # 694: a leak's sign goes with the side
    neck_pair = [side["S"], side["S"]]                                          # strip side of either sheet: O S O
    copy_pair = [side["S"], side["O"]] if not mut else [side["S"], side["S"]]   # a copy shifted: O|S ... O|S
    turns = {"half and back": .5 - .5, "half and half on": .5 + .5}
    ok = part > .9 and abs(fall - .8814) < .001 and neck_pair[0] == neck_pair[1] and copy_pair[0] == -copy_pair[1]
    return ok and turns["half and back"] == 0 and turns["half and half on"] == 1, (
        "in a double sheet 23 t wide %.0f in 100 of light's strength (675, cos^2 u) lies BETWEEN the "
        "sheets, and what sin u "
        "holds (659) thins by only e^(-%.2f g) from the middle to a half wall, g near 1: it fills the "
        "strip. 694's turned "
        "leaks: both strip sides read alike on a pair a neck can join, unlike on a pair it can't. Turns "
        "round a neck: half "
        "and back 0; half and half on 1, one whole edge, the least there is") % (100 * part, 2 * fall)


CHECKS = [(n, globals()[n]) for n in ("c%d" % i for i in range(1, 13))]


def main():
    bad, t0 = 0, time.time()
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-4s%s %s" % (n.upper(), "ok " if ok else "BAD", note), flush=True)
    print("checks: %d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    if "--selftest" in sys.argv:
        got = []
        for n, fn in CHECKS:
            try:
                got.append(not fn(True)[0])
            except Exception as x:                                              # a crash is no catch
                print(n, "mutant crashed:", x); got.append(False)
        print("mutants caught: %d of %d, %.0f s; missed: %s" % (
            sum(got), len(got), time.time() - t0, [n for (n, _), g in zip(CHECKS, got) if not g]))
        bad += len(got) - sum(got)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
