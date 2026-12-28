#!/usr/bin/env python3
"""check_flow_a_892.py: second reader's own sums on FLUID-892, HEAT-892 and FLOWHEAT-PRINT-892.
Pairs: smallest; largest l.  Usage: no argument (numbers), --selftest, --mutants, --words (each old text stands once)."""
import math, os, re, sys
import numpy as np

HB, C, KB, G, EV = 1.054572e-34, 2.99792458e8, 1.380649e-23, 6.6743e-11, 1.602177e-19
LP2 = HB * G / C ** 3
ELL = (0.667e-9, 10.607e-6)
OG = 4.17e-14                      # our old light today, J/m^3
ONE = 7 / 8 * (4 / 11) ** (4 / 3)  # one kind of neutrino over the light
KINDS, NNU, TSKY = 0.107, 3.044, 2.7255
REACH = 4.4e26                     # m, how far light has come by our marks
MUT, OUT = None, {}


def mut(n): return MUT == n
def near(a, b, t): return abs(a / b - 1) < t if b else abs(a) < t
def two(v): return "; ".join("%.2g" % x for x in v)


# ---------------------------------------------------------------- the still whole
def a1():
    """alike for all who move along us: of 36 parts 1 is left of our 10, none of the 16, all 10 of the outside"""
    D, sym = 8, [(i, j) for i in range(8) for j in range(i, 8)]
    gens = []
    for i in range(1, 4):                                      # three boosts
        L = np.zeros((D, D)); L[0, i] = L[i, 0] = 1; gens.append(L)
    if mut("a1"): gens = []
    for i, j in ((1, 2), (1, 3), (2, 3)):                      # three turns
        L = np.zeros((D, D)); L[i, j] = 1; L[j, i] = -1; gens.append(L)
    rows = []
    for i, j in sym:
        T = np.zeros((D, D)); T[i, j] = T[j, i] = 1
        rows.append(np.concatenate([(L @ T + T @ L.T).ravel() for L in gens]))
    M = np.array(rows).T; u, s, vt = np.linalg.svd(M); null = vt[np.sum(s > 1e-9):]
    def left(test):
        return np.linalg.matrix_rank(null[:, [k for k, p in enumerate(sym) if test(*p)]], tol=1e-9)
    n = (left(lambda i, j: j < 4), left(lambda i, j: i < 4 <= j), left(lambda i, j: i >= 4))
    ours = null[:, [sym.index((0, 0)), sym.index((1, 1))]]
    OUT["a1"] = "parts left: ours %d, between %d, outside %d" % n
    return n == (1, 0, 10) and np.allclose(ours[:, 0], -ours[:, 1])


# ---------------------------------------------------------------- the foot
def foot(kinds=KINDS):
    rho = kinds * ONE * OG
    z = [(3 * C ** 4 * e ** 2 / (8 * math.pi * G * rho)) ** .25 for e in ELL]
    return rho, z, [HB * C / (math.pi * KB * a) for a in z]


def a2():
    """where the heat ends up: 44; 39 l down, 8.2e-14; 6.5e-16 K, 30 s; an hour; rub/inertia c z/4; smoothed
    700; 7000 ly"""
    rho, z, T = foot(KINDS * (3 if mut("a2") else 1))
    down = [math.log(a / e) for a, e in zip(z, ELL)]
    nu = [HB * C ** 2 / (4 * math.pi * KB * t) for t in T]
    ly = [2 * math.pi * math.sqrt(n * REACH / C) / 9.461e15 for n in nu]
    OUT["a2"] = "%.3g J/m3; z %s m; T %s K; down %s l; fall %s s; nu %s; smoothed %s ly" % (
        rho, two(z), two(T), two(down), two([a / C for a in z]), two(nu), two(ly))
    return near(rho, 1.0e-15, .03) and near(T[0], 8.2e-14, .02) and near(T[1], 6.5e-16, .02) and near(down[0], 44, .01) \
        and near(ly[0], 700, .1) and near(ly[1], 7000, .15)


def a3():
    """knocks on the fall, five directions: sigma ~ (8 pi G5)^2 E^3, density grows with depth; under 1e-22; 1e-26"""
    rho, z, T = foot(); E = 3 * KB * TSKY; k = E / (HB * C); out = []
    for e, a in zip(ELL, z):
        g5 = 8 * math.pi * LP2 * e; n0 = rho / E / a
        out.append(n0 * g5 ** 2 * k ** 3 * (a / e) ** (6 if not mut("a3") else 9) * a / 7)
    OUT["a3"] = "knocks a fall " + two(out)
    return 1e-25 < out[0] < 1e-21 and 1e-29 < out[1] < 1e-25


def a12():
    """what heat the bulk has knows one depth only: walls open at 0.7-2.7e23; 0.3-1.1e22 K, foot has 1e6; 69 K
    of its own"""
    l5 = [(LP2 * e) ** (1 / 3) for e in ELL]
    opens = [[HB * C / (KB * m * a) for m in (6, 1.5)] for a in l5]
    own = [HB * C / (math.pi * KB * e) for e in ELL]
    n = 4 if not mut("a12") else 7
    OUT["a12"] = "walls open at %s K; foot's own %s K = %s eV; push 1/%d, inertia %.3f, sound %.3f c; hole 4.3e13 K" % (
        [two(o) for o in opens], two(own), two([KB * t / EV for t in own]), n, 1 + 1 / n, n ** -.5)
    return min(opens[0]) > 1e15 * own[0] and min(opens[1]) > 1e18 * own[1] and 4.3e13 < min(opens[0]) / 1e9 \
        and near(1 + 1 / n, 1.25, 1e-9) and near(own[0] * KB / EV, 94, .01)


# ---------------------------------------------------------------- the mark on the oldest light
def ripples(Rs, Rf, xmax=80., L=100, h=.03):
    """hot sky, light (kept together), heat that streams (its own ladder of moments), heat that flows; x = k x time"""
    Rg, x = 1 - Rs - Rf, 1e-3
    y = np.zeros(L + 6); y[0] = 1 + .4 * Rs; y[1] = y[3] = -2; y[2] = y[4] = x / 2
    y[5], y[6], y[7] = -2, 2 * x / 3, 2 * x * x / 15
    l = np.arange(L + 1); lo, hi = l / (2 * l + 1), (l + 1) / (2 * l + 1)
    def f(x, y):
        F = y[5:]; psi = y[0] - 3 * Rs * F[2] / x ** 2
        d = -psi / x + 2 / x ** 2 * (Rg * y[2] + Rf * y[4] + .75 * Rs * F[1])
        o = np.empty_like(y)
        o[0], o[1], o[2], o[3], o[4] = d, -4 / 3 * y[2] + 4 * d, y[1] / 4 + psi, -4 / 3 * y[4] + 4 * d, y[3] / 4 + psi
        g = np.zeros(L + 1); g[1:] += lo[1:] * F[:-1]; g[:-1] -= hi[:-1] * F[1:]
        g[0] += 4 * d; g[1] += 4 / 3 * psi; g[L] = F[L - 1] - (L + 1) / x * F[L]; o[5:] = g
        return o
    X, Y = [], []
    while x < xmax:
        s = min(h, .05 * x); a = f(x, y); b = f(x + s / 2, y + s / 2 * a); c = f(x + s / 2, y + s / 2 * b)
        y = y + s / 6 * (a + 2 * b + 2 * c + f(x + s, y + s * c)); x += s
        if x > 15: X.append(x); Y.append(y[1])
    X, Y = np.array(X), np.array(Y); w = X / math.sqrt(3); c, s = np.cos(w), np.sin(w)
    q = np.linalg.lstsq(np.stack([c, s, c / X, s / X, c / X ** 2, s / X ** 2, X ** -2.], 1), Y, rcond=None)[0]
    return math.atan2(-q[1], q[0]) / math.pi


def shares(stream, flow):
    t = 1 + ONE * (NNU + stream + flow); return ONE * (NNU + stream) / t, ONE * flow / t


def a5():
    """extra heat that streams moves the ripples +0.47 of a step, heat that flows -0.32; print's fit of our real sky
    (2501.13788, eq. 2.4 to 2.6: 11 steps from 3.044 kinds to 1) gives 0.42 and -0.29"""
    zero, small = ripples(0, 0), ripples(.05, 0)
    base = ripples(*shares(0, 0)); st = ripples(*shares(KINDS, 0)); fl = ripples(*shares(*((0, KINDS) if not mut("a5")
                                                                                         else (KINDS, 0))))
    step = [302 * (v - base) for v in (st, fl)]
    e = lambda s, f, n=NNU: ONE * (n + s) / (1 + ONE * (n + s + f))
    unit = 11 / (e(0, 0) - e(0, 0, 1)); real = [unit * (e(KINDS, 0) - e(0, 0)), unit * (e(0, KINDS) - e(0, 0))]
    OUT["a5"] = "turn per share %.3f pi; steps %.2f, %.2f; by print's fit %.2f, %.2f; a quarter of it at 0.03" % (
        (small - zero) / .05, *step, *real)
    return near((small - zero) / .05, .191, .01) and near(step[0], .47, .04) and near(step[1], -.32, .04) \
        and near(real[0], .42, .03) and near(real[1], -.285, .03)


def top95(mean, sd):
    """most at 95 in 100 if it can't be below nought"""
    x = np.linspace(0, 3, 300001); p = np.exp(-.5 * ((x - mean) / sd) ** 2); c = np.cumsum(p) / p.sum()
    return float(x[np.searchsorted(c, .95)])


def a6():
    """does 0.107 hold for heat that flows?  helium counts heat however it moves; the oldest light by itself bars flowing
    heat harder (0.134 against 0.17, READ 2503.14454, eq. 32, 56).  Together some 0.09 to 0.11 (estimate)"""
    he = (2.976 - NNU, .093); allin = top95(2.990 - NNU, .070); act = top95(2.86 - NNU, .13)
    m = min(np.linspace(-1, 0, 1001), key=lambda m: abs(top95(m, .13) - (.134 if not mut("a6") else .47)))
    w1, w2 = he[1] ** -2, .13 ** -2; both = top95((he[0] * w1 + m * w2) / (w1 + w2), (w1 + w2) ** -.5)
    OUT["a6"] = "redone: all %.3f (print 0.107), light's %.2f (0.17); helium alone %.2f; flowing, both %.3f" % (
        allin, act, top95(*he), both)
    return near(allin, .107, .06) and near(act, .17, .06) and .13 < top95(*he) < .17 and .08 < both < .115


def a7():
    """can the oldest light tell the two apart?  the ripples' turn known to 4.3; 2.5 in 100 of 3.044 kinds (READ)"""
    e = lambda s, f: ONE * (NNU + s) / (1 + ONE * (NNU + s + f)); slope = ONE / (1 + ONE * NNU) ** 2
    gap = lambda k: (e(k, 0) - e(0, k if not mut("a7") else -k)) / slope
    sds = [[gap(k) / (NNU * s) for s in (.043, .025, .0125)] for k in (KINDS, .03)]
    OUT["a7"] = "apart by %.2f kinds' worth; in sd %s at 0.107, %s at 0.03 (next, planned, best possible)" % (
        gap(KINDS), ["%.1f" % s for s in sds[0]], ["%.1f" % s for s in sds[1]])
    return near(sds[0][0], 1.4, .06) and near(sds[1][2], 1.3, .1)


# ---------------------------------------------------------------- a plane in the depth
def a8():
    """load on a plane: pull = energy - 3 push; still and flat: rho(rho+3p) = -2 sigma^2; near the fit only light, and
    then the bulk's own heat is as much below nought: no face at the foot"""
    ok, x, h = True, 1.3, 1e-5
    for w in (0, 1 / 3, 1, -1):                                 # energy by the shared clock per our m^3: x^4 e(x)
        U = lambda x: x ** 4 * x ** (-3 * (1 + w))
        pull = (U(x + h) - U(x - h)) / (2 * h) / x ** 3 / x ** (-3 * (1 + w))
        ok &= near(pull, (1 - 3 * w) if not mut("a8") else (1 + 3 * w), 1e-6) if abs(1 - 3 *
            w) > 1e-9 else abs(pull) < 1e-6
    k = 1.0; kap = 1.0; sig = 6 * k / kap                       # junction: H^2 = (kap rho/6)^2 - k^2 + m
    for e in (1e-4, -.05, .2):
        rho = sig + e; p = (-2 * sig ** 2 / rho - rho) / 3
        m = k ** 2 - (kap * rho / 6) ** 2                       # still: H = 0
        acc = -k ** 2 - kap ** 2 * rho * (2 * rho + 3 * p) / 36 - m
        ok &= abs(acc) < 1e-12
        if e == 1e-4: q = (p + sig) / e; dark = 3 * m * kap ** -2 * 2 * kap / (2 * k) * 1.0 / e
    OUT["a8"] = "near the fit push/energy %.4f; the bulk's heat over the load's %.3f" % (q, dark)
    return ok and near(q, 1 / 3, 1e-3) and near(dark, -1, .01)


def dHdrho(k_in, k_out, mirrored, h=1e-6):
    """how a bit of weight changes the sky's growth squared"""
    if mirrored: f = lambda H2: 2 * math.sqrt(k_in ** 2 + H2)
    else: f = lambda H2: math.sqrt(k_in ** 2 + H2) - math.sqrt(k_out ** 2 + H2)
    return 1 / (3 * (f(h) - f(0)) / h)


def a9():
    """the same law has two signs: a plane the bulk runs past is sunk by matter, a summit like ours is driven up by it"""
    past, top = dHdrho(3., 1., mut("a9")), dHdrho(1., 1., True)
    # by the bulk's own marks: x'' = (D/2) x^3 (e - 3p), D = d(growth^2)/d(weight)
    OUT["a9"] = "D passed-by %.3f, summit %.3f (8 pi G/3 = kappa^2 k/3 = %.3f)" % (past, top, 1 / 3)
    return past < 0 < top and near(top, 1 / 3, 1e-3) and near(past / top, -3, .01)


def a10():
    """a plane like ours, set free at 0.71 in the hot start: gone when our sky was 2,900 times smaller; empty,
    3.4 l deeper"""
    s, X0, zeq = 2 / 3, 2 ** -.5, 3400
    x, xp, a, ap, u, h = 0., X0, 0., 1., 0., 1e-5
    while True:
        xp -= h * (2 / s if not mut("a10") else -2 / s); ap += h; x += h * xp; a += h * ap; u += h
        if x <= 0 or u > 3: break
    v = math.sqrt(1 + zeq) - 1; empty = math.log((v + v * v / 2) / v)
    OUT["a10"] = "gone at 1/%.0f; empty: %.1f l deeper by now" % (zeq / (2 * a), empty)
    return near(zeq / (2 * a), 2900, .02) and near(empty, 3.4, .03)


def a11():
    """what floats: too heavy a plane, load with push over 1/3 of its weight.  a circling field is that only if
    its motion
    is over twice its hill; circling in a plain bowl (motion = hill) it weighs like matter"""
    rng = np.random.default_rng(1); ok = True; seen = 0
    for _ in range(3000):
        m, b, w = rng.uniform(-1, 1), rng.uniform(.01, 1), rng.uniform(-1, 1); n = 1 - 3 * w
        if abs(m) < .01 or m * n >= 0 or 4 - n < .1: continue
        x = (-n * b / (4 * m)) ** (1 / (4 - n)); c = 12 * m * x ** 2 + n * (n - 1) * b * x ** (n - 2)
        if c > 0: seen += 1; ok &= m > 0 and w > 1 / 3
    pull = lambda K, V: ((K + V) - 3 * (K - V)) / (K + V)
    v = (pull(1, 0), pull(1, .5), pull(1, 1 if not mut("a11") else 0))
    OUT["a11"] = "%d hollows; a circling field's pull over its energy: no hill %.0f, hill half %.0f, plain bowl " \
        "%.0f" % (seen, *v)
    return ok and seen > 50 and np.allclose(v, (-2, 0, 1))


# ---------------------------------------------------------------- heat
def ricci(metric, D, x, h=2e-3):
    """parts of the bend of a shape that is square everywhere, by differences"""
    def gam(x):
        g = metric(x); d = np.zeros((D, D))
        for k in range(D):
            e = np.zeros(D); e[k] = h; d[k] = (metric(x + e) - metric(x - e)) / (2 * h)      # d[k][i] = dk g_ii
        Ga = np.zeros((D, D, D))
        for i in range(D):
            for j in range(D):
                Ga[i, i, j] += d[j][i] / (2 * g[i]); Ga[i, j, i] += d[j][i] / (2 * g[i]) * (i != j)
                if i != j: Ga[i, j, j] = -d[i][j] / (2 * g[i])
        return Ga
    G0 = gam(x); dG = np.zeros((D,) * 4)
    for k in range(D):
        e = np.zeros(D); e[k] = h; dG[k] = (gam(x + e) - gam(x - e)) / (2 * h)
    return np.einsum("aabc->bc", dG) - np.einsum("caba->bc", dG) \
        + np.einsum("aad,dbc->bc", G0, G0) - np.einsum("acd,dba->bc", G0, G0)


def a13():
    """HEAT's sum: A^4 x (change of light's pace) = 8 pi G5 x warmth x all disorder below: the bend's own identity, and a
    face's part is just its area over 4 G5"""
    N = lambda y: 1.2 + .5 * y + .3 * y * y; A = lambda y: .9 + .2 * math.sin(y)
    y0, h = .6, 1e-3; met = lambda x: np.array([-N(x[4]) ** 2] + [A(x[4]) ** 2] * 3 + [1.])
    R = ricci(met, 5, np.array([0, 0, 0, 0, y0]))
    J = lambda y: A(y) ** 4 * (N(y + h) / A(y + h) - N(y - h) / A(y - h)) / (2 * h)
    left = (J(y0 + h) - J(y0 - h)) / (2 * h) / (N(y0) * A(y0) ** 3)
    right = -(R[0, 0] / met(np.array([0, 0, 0, 0, y0]))[0] - R[1, 1] / A(y0) ** 2)
    m, r = 1.0, 2.0; f = lambda r: r * r - m / r ** 2                                        # flat warm face, k = 1
    face = r ** 4 * math.sqrt(f(r)) * (math.sqrt(f(r + h)) / (r + h) - math.sqrt(f(r - h)) / (r - h)) / (2 * h)
    rh = m ** .25; T = 4 * rh / (4 * math.pi); want = 8 * math.pi * T * rh ** 3 / (4 if not mut("a13") else 2)
    OUT["a13"] = "bend's identity %.6f = %.6f; face %.6f = %.6f" % (left, right, face, want)
    return near(left, right, 1e-3) and near(face, want, 1e-4)


def a14():
    """holes: E = 3/2, 6/5 x warmth x disorder in 5, 8; the leaving: 9/2 is the least time if law 2 holds at
    every moment;
    for the sum alone it would be 4"""
    ok = all(near((D - 2) / (D - 3), v, 1e-12) for D, v in ((5, 1.5), (8, 1.2)))
    n = 200000; w = (np.arange(n) + .5) / n; T = w ** (-1 / 3) / (2 * math.pi)               # S = r = lanes = 1
    P = math.pi * T ** 2 / 3 * (1 if not mut("a14") else .5)                                  
        # most power that carries dE/T out
    step = float(np.sum(T / n / P)); E = 1.5 / (2 * math.pi); whole = 3 / (math.pi * E)
    OUT["a14"] = "at every moment %.3f, in the sum only %.3f S/lanes; 4 E = %.0f of disorder" % (step, whole, 4 * 1.5)
    return ok and near(step, 4.5, 1e-3) and near(whole, 4, 1e-9)


def a15():
    """one single state or a mere list?  two spins: both are alike however you turn them, one has no disorder, one log 4.
    and a state that stands still keeps its counted disorder too; one that moves out of a small corner gains it"""
    X = np.array([[0, 1], [1, 0]], complex) / 2; Y = np.array([[0, -1j], [1j, 0]]) / 2
    Z = np.diag([.5, -.5]).astype(complex)
    J = [np.kron(s, np.eye(2)) + np.kron(np.eye(2), s) for s in (X, Y, Z)]
    v = np.array([0, 1, -1, 0]) / math.sqrt(2); pure, mix = np.outer(v, v).astype(complex), np.eye(4) / 4
    alike = all(np.allclose(j @ r - r @ j, 0) for j in J for r in (pure, mix))
    S = lambda r: -sum(p * math.log(p) for p in np.linalg.eigvalsh(r) if p > 1e-12)
    half = pure.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3)
    rng = np.random.default_rng(0); d = [2, 20, 200]; n = sum(d); H = rng.normal(size=(n, n))
    H = (H + H.T) / math.sqrt(8 * n)
    e, U = np.linalg.eigh(H); lab = np.repeat(np.arange(3), d); logd = np.log(np.array(d))
    cnt = lambda psi: float(sum((abs(psi[lab == i]) ** 2).sum() * logd[i] for i in range(3)))
    go = lambda p0, t: U @ (np.exp(-1j * e * t) * (U.T @ p0))
    start = np.zeros(n); start[0] = 1; still = U[:, n // 2] if not mut("a15") else start
    mv = [cnt(go(start, t)) for t in (0, 1, 4, 20)]; st = [cnt(go(still, t)) for t in (0, 1, 4, 20)]
    OUT["a15"] = "disorder %.2f, %.2f; a half of the first %.2f; counted: moving %.1f to %.1f, still %.1f to %.1f" % (
        S(pure), S(mix), S(half), mv[0], mv[-1], st[0], st[-1])
    return alike and abs(S(pure)) < 1e-9 and near(S(mix), math.log(4), 1e-9) and near(S(half), math.log(2), 1e-9) \
        and mv[-1] > 4 * mv[0] and max(st) - min(st) < 1e-9


def a16():
    """gravity out of heat: all rays at a point fix 35 of 36, law 1 fixes f = -R/2 + one number in any count of
    directions"""
    rng = np.random.default_rng(5); D = 8; rows = []
    for _ in range(120):
        k = rng.normal(size=D - 1); k = np.concatenate([[np.linalg.norm(k) if not mut("a16") else rng.normal()], k])
        rows.append([(1 + (i != j)) * k[i] * k[j] for i in range(D) for j in range(i, D)])
    r = np.linalg.matrix_rank(np.array(rows), tol=1e-8)
    # what is kept: div(Ricci) = half the slope of its trace, tried on a bent shape in 4 and 5
    ok = True
    for D in (4, 5):
        met = lambda x: np.array([-(1 + .2 * x[1]) ** 2] + [math.exp(.3 * x[-1] + .1 * i * x[1]) for i in range(1, D)])
        x0, h = np.full(D, .3), 1e-2
        mix = lambda x: ricci(met, D, x) / met(x)[:, None]       # R^a_b
        div = 0; b = D - 1; g0 = met(x0)
        lg = np.array([(np.log(abs(met(x0 + h * np.eye(D)[a]))) - np.log(abs(met(x0 - h * np.eye(D)[a])))) / (2 * h)
                       for a in range(D)])                        # lg[a][i] = da ln g_ii
        Rm = mix(x0)
        for a in range(D):
            e = np.eye(D)[a] * h; div += (mix(x0 + e)[a, b] - mix(x0 - e)[a, b]) / (2 * h) + .5 * lg[a].sum() * Rm[a, b]
        div -= .5 * sum(lg[b][i] * Rm[i, i] for i in range(D))
        e = np.eye(D)[b] * h; tr = (np.trace(mix(x0 + e)) - np.trace(mix(x0 - e))) / (2 * h)
        ok &= abs(div - tr / 2) < 2e-3 * max(1, abs(tr))
    OUT["a16"] = "%d of 36 by rays; what is kept fits in 4 and 5: %s" % (r, ok)
    return r == 35 and ok


def a17():
    """638's shape in eight: no bend at all between two outside directions, so each sheet stands by itself;
    push 12/l each"""
    a = [1., 1.3, 1.7, 2.1]; eps = .35
    om = lambda x: 1 + sum(math.sqrt(x[4 + i] ** 2 + eps ** 2) / a[i] for i in range(4))
    if mut("a17"): om = lambda x, o=om: o(x) + .3 * x[4] * x[5]
    met = lambda x: np.array([-1.] + [1.] * 7) / om(x) ** 2
    R = ricci(met, 8, np.array([0, 0, 0, 0, .1, .2, -.15, .05]), h=4e-3)
    off = max(abs(R[i, j]) for i in range(8) for j in range(8) if i != j)
    e1 = .001; o1 = lambda x: 1 + math.sqrt(x[4] ** 2 + e1 ** 2) / a[1]                      
        # one sheet, its push summed across
    m1 = lambda x: np.array([-1.] + [1.] * 7) / o1(x) ** 2
    def weight(s):
        x = np.array([0, 0, 0, 0, s, 0, 0, 0.]); g = m1(x); r = ricci(m1, 8, x, h=5e-5); r = np.diag(r) / g
        return r.sum() / 2 - r[0]
    s = np.sinh(np.linspace(-6, 6, 121)) * e1; far = weight(1.)
    w = np.array([(weight(v) - far) / o1([0] * 4 + [v]) for v in s])
    push = float(np.sum((w[1:] + w[:-1]) / 2 * np.diff(s)))
    OUT["a17"] = "largest part between two directions %.1e; push x 8 pi G8 x l = %.2f" % (off, push * a[1])
    if abs(push * a[1] / 12 - 1) > .03: return False
    return off < 1e-4


def a18():
    """forms in any number of directions, and the least rub: 0.64, 0.4375, 0.4187 of 1/4pi in 5, 7, 8 (known form)"""
    n = np.array([3, 4, 7]); four = 12 / (n * (n + 2)); bead = math.pi / np.sqrt(n - 1 - (0 if mut("a18") else 1))
    rub = (n + 1) / (n + 2); wait = 1 / (4 * math.pi) / (rub / (n + 1))
    gb = {D: 1 - 2 * (D - 1) / (D - 3) * (D - 3) * (D - 4) * (D * D - 3 * D + 8) / (4 * (D * D - 5 * D + 10) ** 2)
          for D in (5, 7, 8)}
    OUT["a18"] = "rough %s; bead %s widths; rub %s; wait %s; least %s" % (
        *[np.round(v, 3) for v in (four, bead, rub, wait)], {k: round(v, 4) for k, v in gb.items()})
    return near(four[2], 4 / 21, 1e-9) and near(bead[2], 1.405, 1e-3) and near(rub[2], 8 / 9, 1e-9) \
        and near(wait[2], .716, 2e-3) and near(gb[5], .64, 1e-9) and near(gb[8], 121 / 289, 1e-9)


def a19():
    """never at one warmth: at 2.73 K the bulk would hold 3e52; 8e60 times our light; as its face our light 1e13; 2e15"""
    z = HB * C / (math.pi * KB * TSKY); over = [3 * C ** 4 * e ** 2 / (8 * math.pi * G * z ** 4) / OG for e in ELL]
    face = [HB * C / (math.pi * KB * (3 * C ** 4 * e ** 2 / (8 * math.pi * G * OG)) ** .25) for e in ELL]
    dis = [(TSKY / t) ** (1 if not mut("a19") else 2) for t in face]
    OUT["a19"] = "weight %s; disorder %s" % (two(over), two(dis))
    return near(over[0], 3e52, .05) and near(over[1], 7.7e60, .06) and near(dis[0], 1.3e13, .05) and near(dis[1],
        1.66e15, .05)


def a4():
    """what is free at n: law 2 keeps back 5e-12; 1e-10 of E; a 70 kg body's rest energy is 0.42; 10 of E"""
    E = (1.5e19, 6.1e17); N = 2.5e28; keep = [N * math.log(2) * KB * 300 / e for e in E]
    rest = [70 * C ** 2 / e * (1 if not mut("a4") else 1e-3) for e in E]
    OUT["a4"] = "kept back %s of E; rest energy of 70 kg %s of E" % (two(keep), two(rest))
    return near(keep[0], 4.8e-12, .05) and near(rest[0], .42, .02) and near(rest[1], 10.3, .02)


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19]


def words():
    here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
    dirs = [os.path.join(up, d) for d in ("fluid", "heat",
        "print")] + [up]
    bad = n = 0
    for line in open(os.path.join(up, "CHECK-FLOW-A-892.md"), encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", line.strip())
        if not m: continue
        page = next(p for p in (os.path.join(d, m.group(1)) for d in dirs) if os.path.exists(p))
        text = re.sub(r"\s+", " ", open(page, encoding="utf-8").read())
        for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", m.group(2)):
            n += 1; k = text.count(old.replace("¦", "|"))
            if k == 0 and text.count(new.replace("¦", "|")) == 1: print("already put in, by another "
                "hand:", m.group(1)); continue
            if k != 1: bad += 1; print(k, "times in", m.group(1), ":", old[:90])
    print("%d changes, %d don't stand once" % (n, bad)); return bad


def main():
    global MUT
    if "--words" in sys.argv: return 1 if words() else 0
    if "--mutants" in sys.argv:
        missed = []
        for c in CHECKS:
            MUT = c.__name__
            if c(): missed.append(MUT)
        MUT = None; print("%d of %d broken copies caught" % (len(CHECKS) - len(missed), len(CHECKS)), missed or "")
        return len(missed)
    fails = [c.__name__ for c in CHECKS if not c()]
    if "--selftest" not in sys.argv:
        for c in CHECKS: print(c.__name__, OUT[c.__name__])
    print("%d of %d hold" % (len(CHECKS) - len(fails), len(CHECKS)), fails or ""); return len(fails)


if __name__ == "__main__":
    sys.exit(main())
