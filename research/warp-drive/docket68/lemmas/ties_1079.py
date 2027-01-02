#!/usr/bin/env python3
"""TIES-1079: two planes entangled through a field of the bulk: the steps of the proof, tried, and the amounts.
Second reader: CHECK-TIES-1079.md; its t23 is added.  --selftest runs t01 to t23; --mutants runs each with one thing broken (it must fail); --numbers prints what was got;
--words checks the page's form.  Own code.  Lengths in gaps or in ell, as told; bits unless told."""
import math, os, sys, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
L2, PI = math.log(2), math.pi
HB, C, KB, G = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 6.6743e-11
LP2 = HB * G / C ** 3
ELL = (0.667e-9, 10.607e-6)
L53 = [LP2 * l for l in ELL]
RH = [(2 * 2.5e28 * L2 * q / PI ** 2) ** (1 / 3) for q in L53]          # the README's own hole (record: 8.5e-18; 2.1e-16 m)
PAIRS = 1.4e28
ROOMS = dict(hole=None, body=0.07, earth=4 / 3 * PI * 6.371e6 ** 3, sky=3.5e80)      # m^3 of our sky
MUT = None
OUT = {}
def m(k): return MUT == k
def near(a, b, tol=.05): return abs(a - b) <= tol * abs(b)


# ------------------------------------------------------------------ fields as springs
def roots(K, T=0.):
    w, U = np.linalg.eigh(K); w = np.sqrt(np.maximum(w, 1e-300)); co = 1 / np.tanh(w / (2 * T)) if T > 0 else 1.
    return (U * (co / w)) @ U.T / 2, (U * (co * w)) @ U.T / 2
def nus(X, P):
    L = np.linalg.cholesky(X); M = L.T @ P @ L; return np.sqrt(np.maximum(np.linalg.eigvalsh((M + M.T) / 2), 0))
def h(v):
    v = np.maximum(v, .5 + 1e-15); return (v + .5) * np.log2(v + .5) - (v - .5) * np.log2(v - .5)
def S(X, P, i): return float(h(nus(X[np.ix_(i, i)], P[np.ix_(i, i)])).sum())
def EN(X, P, a, b):
    """log-negativity: the sum of the turned-over state's failures"""
    i = np.concatenate([a, b]); t = np.concatenate([np.ones(len(a)), -np.ones(len(b))]); v = nus(X[np.ix_(i, i)], P[np.ix_(i, i)] * np.outer(t, t)); v = v[v < .5 - 1e-13]
    return float(-np.log2(2 * v).sum()) if len(v) else 0.
def MI(X, P, a, b): return S(X, P, a) + S(X, P, b) - S(X, P, np.concatenate([a, b]))
def chain(mass, stiff, k):
    """masses of the cells, springs between them, wave number along the planes"""
    n = len(mass); M = np.zeros((n, n)); i = np.arange(n - 1); M[i, i] += stiff; M[i + 1, i + 1] += stiff; M[i, i + 1] -= stiff; M[i + 1, i] -= stiff
    q = 1 / np.sqrt(mass); M = M * np.outer(q, q); M[np.arange(n), np.arange(n)] += k * k; return M
def grid(gp, reach, maxr, fine=None, st=1.08):
    """cells: a gap of length 1 in gp cells, then out both ways; A, B: cells whose far side is within reach of the gap"""
    hh = 1 / gp; fine = fine or 2 * gp; w = [hh] * fine; x = fine * hh
    while x < maxr: w.append(w[-1] * st); x += w[-1]
    w = np.array(w); cells = np.concatenate([w[::-1], [hh] * gp, w]); n = len(w); k = n if reach is None else max(2, int(np.searchsorted(np.cumsum(w), reach + 1e-9)) + (0 if reach * gp == int(reach * gp) else 1))
    k = min(k, n); return cells, np.arange(n - k, n), np.arange(n + gp, n + gp + k), n
def waves(n, lo, hi):
    """wave numbers along three widths, with their weights"""
    xs, ws = np.polynomial.legendre.leggauss(n); L = math.log(hi / lo)
    for x, w in zip(xs, ws):
        k = lo * math.exp(L * (x + 1) / 2); yield k, w / 2 * L * k ** 3 / (2 * PI ** 2)
def flat(gp=24, reach=None, T=0., n=14):
    """two stretches of a flat bulk of five directions, a gap apart: bits for each gap^3 of our sky, one kind of wave"""
    e = i = 0.
    for k, w in waves(n, .02, 6.):
        c, A, B, _ = grid(gp, reach, max(12, 8 / k), None if reach is None else max(2 * gp, int(reach * gp) + 4)); X, P = roots(chain(c, 2 / (c[1:] + c[:-1]), k), T)
        e += w * EN(X, P, A, B); i += w * MI(X, P, A, B)
    return e, i


# ------------------------------------------------------------------ the bent bulk, our plane at z = 0, warp ell/(|z| + ell)
def bent(s, k, gp=16):
    zd = math.exp(s) - 1; hh = zd / gp; w = [hh] * (2 * gp); x = 2 * gp * hh; mx = max(12 * zd, 10 / k, 8)
    while x < mx: w.append(w[-1] * 1.08); x += w[-1]
    w = np.array(w); n = len(w); cells = np.concatenate([w[::-1], [hh] * gp, w]); e = np.concatenate([[0], np.cumsum(cells)]) - w.sum(); c = (e[1:] + e[:-1]) / 2
    M3 = lambda z: np.sign(z) * (.5 - .5 / (1 + np.abs(z)) ** 2); I3 = lambda z: np.sign(z) * ((1 + np.abs(z)) ** 4 - 1) / 4
    mass = M3(e[1:]) - M3(e[:-1]); return chain(mass, 1 / (I3(c[1:]) - I3(c[:-1])), k), np.arange(n), np.arange(n + gp, len(cells)), mass, c
def deep(s, gp=16, n=12):
    """our plane with all that lies on our side, against n's place at depth s (in ell) with all beyond: bits per ell^3 of our sky, one kind"""
    zd = math.exp(s) - 1; e = i = low = 0.
    for k, w in waves(n, .004 * min(1, 1 / zd), 6 / zd):
        K, A, B, _, _ = bent(s, k, gp); X, P = roots(K); en = EN(X, P, A, B); e += w * en; i += w * MI(X, P, A, B); low += w * en * (k < .5)
    return e, i, low / e


# ------------------------------------------------------------------ at the least: max(S_A, S_B) - S_AB of one smooth wave a side
def least(s, k, gp=8, nb=6):
    from scipy.optimize import minimize
    K, A, B, mass, z = bent(s, k, gp); X, P = roots(K); F = []
    for idx, zz in ((A, -z[A]), (B, z[B] - z[B][0] + (z[B][1] - z[B][0]) / 2)):
        u = np.log(zz + .5 * np.sort(zz)[6]); c = np.linspace(u.min(), u.max(), nb); F.append(np.exp(-(u[:, None] - c[None, :]) ** 2 / (2 * (c[1] - c[0]) ** 2)) * np.sqrt(mass[idx])[:, None])
    a, b = F; x = a.T @ X[np.ix_(A, A)] @ a, a.T @ X[np.ix_(A, B)] @ b, b.T @ X[np.ix_(B, B)] @ b; p = a.T @ P[np.ix_(A, A)] @ a, a.T @ P[np.ix_(A, B)] @ b, b.T @ P[np.ix_(B, B)] @ b; NA, NB = a.T @ a, b.T @ b
    def o(v):
        fa, ga, fb, gb = v[:nb], v[nb:2 * nb], v[2 * nb:3 * nb], v[3 * nb:]; na, n2 = fa @ NA @ ga, fb @ NB @ gb
        if na <= 1e-12 or n2 <= 1e-12: return 5.
        x1, x0, x2 = fa @ x[0] @ fa, fa @ x[1] @ fb, fb @ x[2] @ fb; p1, p0, p2 = ga @ p[0] @ ga / na ** 2, ga @ p[1] @ gb / na / n2, gb @ p[2] @ gb / n2 ** 2
        t = x1 * p1 + 2 * x0 * p0 + x2 * p2; D = (x1 * x2 - x0 ** 2) * (p1 * p2 - p0 ** 2); q = math.sqrt(max(t * t - 4 * D, 0))
        return -float(max(h(math.sqrt(x1 * p1)), h(math.sqrt(x2 * p2))) - h(math.sqrt((t + q) / 2)) - h(math.sqrt(max((t - q) / 2, .25))))
    best = -9.; j = np.arange(nb)
    for t in (.3, .6): best = max(best, -minimize(o, np.tile(np.exp(-(j - t * nb) ** 2 / (2 * (.3 * nb) ** 2)), 4), method="L-BFGS-B", options=dict(maxiter=200, maxfun=12000)).fun)
    return best
def least_all(s, lo, hi, n=5): return sum(w * max(least(s, k), 0) for k, w in waves(n, lo, hi))


# ------------------------------------------------------------------ two balls in a flat bulk = inside one ball, outside a wider one
def shell(q, l, gp, n=4):
    hh = math.log(q) / gp; ext = min(9., max(3., 40. / (l + 1))); w = [hh] * (2 * gp); x = 2 * gp * hh
    while x < ext: w.append(min(w[-1] * 1.08, .5)); x += w[-1]
    w = np.array(w); d = np.concatenate([w[::-1], [hh] * gp, w]); e = np.concatenate([[0], np.cumsum(d)]) - w.sum(); c = (e[1:] + e[:-1]) / 2; nn = len(w)
    mass = (np.exp(n * e[1:]) - np.exp(n * e[:-1])) / n; cen = l * (l + n - 2) * (np.exp((n - 2) * e[1:]) - np.exp((n - 2) * e[:-1])) / (n - 2)
    K = chain(mass, np.exp((n - 2) * e[1:-1]) / (c[1:] - c[:-1]), 0.); K[np.arange(len(c)), np.arange(len(c))] += cen / mass; return K, np.arange(nn), np.arange(nn + gp, len(c))
def balls(q, gp, tol=2e-4):
    e = i = 0.; l = 0
    while True:
        K, A, B = shell(q, l, gp); X, P = roots(K); en, mi = EN(X, P, A, B), MI(X, P, A, B); g = (l + 1) ** 2; e += g * en; i += g * mi; l += 1
        if g * mi < tol * i and l > 3: return e, i
def ratio(LR): ch = (LR ** 2 - 2) / 2; return ch + math.sqrt(ch * ch - 1)


# ================================================================== the theorem's steps
def t01():
    """turned-over test, by the page's proof: a state that is full on one side (finite cases, 200 by lot) always fails it, by a = the act that does b*; an unshared one never does"""
    r = np.random.default_rng(1); worst = 9.; prod = 0.
    for _ in range(200):
        d = int(r.integers(2, 5)); D = int(r.integers(d, 6)); psi = r.normal(size=(D, d)) + 1j * r.normal(size=(D, d))           # psi[i,j]: ours i, n's j; rank d
        if m("t01"): psi = np.outer(psi[:, 0], psi[0])
        psi /= np.linalg.norm(psi); b = r.normal(size=(d, d)) + 1j * r.normal(size=(d, d))
        nb = lambda o: np.linalg.norm(psi @ o.T)                          # |o Omega| at n
        if nb(b) > nb(b.conj().T): b = b.conj().T
        a = (psi @ b.conj()) @ np.linalg.pinv(psi); miss = np.linalg.norm(a @ psi - psi @ b.conj())     # b* = conj transpose; psi b*^T = psi conj(b)
        if miss > 1e-9: worst = -1.; break
        lhs = abs(np.vdot(psi, a @ psi @ b.T)) ** 2; rhs = np.linalg.norm(a @ psi) ** 2 * nb(b) ** 2; worst = min(worst, lhs / rhs)
        u = np.linalg.qr(r.normal(size=(D, 1)))[0][:, 0]; v = np.linalg.qr(r.normal(size=(d, 1)))[0][:, 0]; pp = np.outer(u, v)
        aa = r.normal(size=(D, D)); prod = max(prod, abs(np.vdot(pp, aa @ pp @ b.T)) ** 2 / (np.linalg.norm(aa @ pp) ** 2 * np.linalg.norm(pp @ b.T) ** 2))
    return worst > 1 and prod <= 1 + 1e-9, "least overrun of the test's bound %.3f times (must be over 1); unshared at most %.3f" % (worst, prod)
def t02():
    """one spring a side, one spring between: nothing; wider patches of the same field at the same distance in widths: shared, at 1, 2 and 3 widths apart, once they are fine enough"""
    def one(n, far):
        N = 1201; K = chain(np.ones(N), np.ones(N - 1), 1e-4); X, P = roots(K); c = N // 2; g = far * n; return EN(X, P, np.arange(c - n, c), np.arange(c + g, c + g + n))
    N = 601; K = chain(np.ones(N), np.ones(N - 1), 1e-4); X, P = roots(K); single = EN(X, P, np.array([300]), np.array([302])); rows = [(f, n, one(n, f)) for f, n in ((1, 2), (1, 8), (2, 2), (2, 8), (3, 2), (3, 8))]; OUT["t02"] = rows
    if m("t02"): rows = [(f, 1, one(1, f)) for f, n, _ in rows]
    return single == 0 and all(v > 1e-9 for f, n, v in rows if n != 2) and rows[4][2] == 0, "springs: %.1e; (widths apart, grains wide, bits): %s" % (single, ", ".join("(%d, %d, %.1e)" % x for x in rows))
def t03():
    """no wave is silent on a patch: least part on a block of 6 of 120 springs, with a plane (a kick) between; with a mirror some are wholly silent"""
    def quiet(link):
        n = 120; st = np.ones(n - 1); st[59] = link; K = chain(np.ones(n), st, .1); K[60, 60] -= .3 if link else 0; w, U = np.linalg.eigh(K); return float(min(np.linalg.norm(U[20:26], axis=0)))
    a, b = quiet(1. if not m("t03") else 0.), quiet(0.); OUT["t03"] = (a, b); return a > 1e-3 and b < 1e-12, "least part of a wave on the patch: %.1e with a plane, %.0e with a mirror" % (a, b)
def t04():
    """the step owed since 729: what curves (linear Weyl) is blind to marks on a bent empty bulk, its z-part is the slope of h, and that slope obeys a law of the same kind"""
    import sympy as sp
    x = sp.symbols("x0:5"); z = x[4]; f = [sp.Integer(c) * x[i % 5] ** 2 * x[(i + 1) % 5] * (z + 2) + x[(i + 2) % 5] ** 3 for i, c in enumerate((1, 2, -1, 3, 1))]; eta = sp.diag(-1, 1, 1, 1, 1); a = 1 / (1 + z)
    D = lambda q, *i: sp.diff(q, *[x[j] for j in i])
    def weyl(H):
        R = {}
        for A in range(5):
            for B in range(5):
                for U in range(5):
                    for V in range(5): R[A, B, U, V] = (D(H[A, V], B, U) + D(H[B, U], A, V) - D(H[A, U], B, V) - D(H[B, V], A, U)) / 2
        Ric = sp.Matrix(5, 5, lambda B, V: sum(eta[A, A] * R[A, B, A, V] for A in range(5))); s = sum(eta[A, A] * Ric[A, A] for A in range(5)); e = eta
        return lambda A, B, U, V: sp.simplify(R[A, B, U, V] - (e[A, U] * Ric[B, V] - e[A, V] * Ric[B, U] - e[B, U] * Ric[A, V] + e[B, V] * Ric[A, U]) / 3 + s * (e[A, U] * e[B, V] - e[A, V] * e[B, U]) / 12)
    xi = f; Hg = sp.Matrix(5, 5, lambda A, B: D(xi[B], A) + D(xi[A], B) + (2 * sp.diff(a, z) / a * xi[4] * eta[A, B] if not m("t04") else (z * x[0] ** 2 if A == B == 1 else 0)))
    W = weyl(Hg); some = [(0, 1, 0, 1), (4, 1, 2, 3), (4, 1, 4, 2), (0, 1, 2, 3), (4, 0, 1, 0), (1, 2, 1, 2), (4, 3, 4, 3)]; gauge = all(W(*i) == 0 for i in some)
    u = sp.Function("u")(x[0], z); Ht = sp.zeros(5, 5); Ht[1, 1], Ht[2, 2] = u, -u; Wt = weyl(Ht); part = sp.simplify(Wt(4, 1, 1, 0) - sp.diff(u, z, x[0]) / 2) == 0
    w = sp.symbols("w"); F, Az = sp.Function("F")(z), sp.Function("A")(z); law = sp.diff(Az ** 3 * sp.diff(F, z), z) + w * Az ** 3 * F; Gz = Az ** 3 * sp.diff(F, z); second = sp.diff(sp.diff(Gz, z) / Az ** 3, z) + w * Gz / Az ** 3
    kind = sp.simplify(second - sp.diff(law / Az ** 3, z)) == 0
    return gauge and part and kind, "blind to marks %s; its part across is half the slope of h %s; the slope's own law %s" % (gauge, part, kind)
def t05():
    """bound wave and the rest: a product by kind (exact), none by place: the bound wave alone sits on both sides at once, and only the whole field is two separate things"""
    s = .3466; K, A, B, mass, z = bent(s, .3, 16); X, P = roots(K); u = np.sqrt(mass / mass.sum()); kind = abs(float((u @ X @ u) * (u @ P @ u)) - .25)
    wa, wb = float((u[A] ** 2).sum()), float((u[B] ** 2).sum()); lone = math.sqrt(wa * wb); whole = np.abs((X @ P * 4 - np.eye(len(u)))[np.ix_(A, B)]).max(); rest = np.linalg.norm(np.outer(u[A], u[B]))
    if m("t05"): lone = 0.
    OUT["t05"] = (wa, wb); return kind < 1e-9 and near(wb, .5 * math.exp(-2 * s), .02) and near(lone, rest, 1e-9) and whole < 1e-8 and lone > .2, "alone it is in one sure state (miss %.0e); %.2f of it on our side, %.2f beyond n's place; taken alone the two sides' parts get in one another's way by %.2f, the whole field's by %.0e" % (kind, wa, wb, lone, whole)
# ================================================================== the amount
def t06():
    """two halves of a flat bulk a gap apart: print's 1.31e-3 nats in common; of it the proper measure"""
    e, i = flat(32 if not m("t06") else 3); e2, i2 = flat(16); OUT["c"] = (e, i); return near(i * L2, 1.31e-3, .012) and near(e, 8.74e-4, .01) and near(e, e2, .03), "in common %.3e bits = %.3e nats; log-negativity %.2e bits, %.2f of it, for each gap^3, one kind; five kinds %.2e" % (i, i * L2, e, e / i, 5 * e)
def t07():
    """the second road: inside a ball and outside a wider one, all turnings added up; closer and closer it comes to the same numbers"""
    r = [[x * math.log(q) ** 3 / (2 * PI ** 2) for x in balls(q, 20)] for q in ((1.25, 1.15, 1.1) if not m("t07") else (2.5, 2.2, 2.))]; lim = [r[2][j] + (r[2][j] - r[1][j]) * .01 / (.0225 - .01) for j in (0, 1)]; OUT["t07"] = (r, lim)
    return near(lim[0], 8.74e-4, .03) and near(lim[1], 1.896e-3, .015), "log-negativity %s, towards %.2e; in common towards %.3e" % (", ".join("%.2e" % x[0] for x in r), *lim)
def closed(th, k_n=14, gp=16):
    """the bulk ends just outside our plane: our patch is the plane and th/2 inward (all that it reaches), n's is th/2 each way"""
    e = 0.
    for k, w in waves(k_n, .02, 6.):
        hh = 1 / gp; na = int(round(th / 2 * gp)); nb = 2 * na; c = [hh] * (na + gp + nb); x = sum(c); hw = hh
        while x < max(12, 8 / k): hw *= 1.08; c.append(hw); x += hw
        c = np.array(c); X, P = roots(chain(c, 2 / (c[1:] + c[:-1]), k)); e += w * EN(X, P, np.arange(na), np.arange(na + gp, na + gp + nb))
    return e
def t08():
    """how far each patch reaches off its plane, a (half the stretch of time in which the plane is asked), for planes d apart; and with the bulk ending just outside ours"""
    th = (.5, 1, 2, 4); r = [flat(24, x if not m("t08") else None)[0] for x in th]; OUT["t08"] = [(x / 2 / (1 + x), v, v * (1 + x) ** 3) for x, v in zip(th, r)]; cl = [closed(x) for x in th]; OUT["closed"] = cl
    return r[0] < .05 * r[3] and r == sorted(r) and near(r[1], 2.8e-4, .05) and r[3] > 6e-4 and all(x > 0 for x in cl[1:]), "(a / d, per gap^3, per d^3): " + ", ".join("(%.2f, %.1e, %.1e)" % x for x in OUT["t08"]) + "; bulk ending outside our plane, per gap^3: " + ", ".join("%.1e" % x for x in cl)
def t09():
    """a warm bulk shares less and never nothing: half at kT = 0.23 hbar c / gap; at 1 what is left grows with a finer count"""
    f = [flat(16, None, T)[0] for T in (0, .1, .2, .25, .3, .5)]; half = np.interp(-f[0] / 2, [-v for v in f], (0, .1, .2, .25, .3, .5)); fine = [flat(g, None, .5)[0] for g in (8, 24)]
    K = [half * HB * C / KB / l for l in ELL]; OUT["warm"] = K
    if m("t09"): f = f[::-1]
    return near(half, .225, .05) and f == sorted(f, reverse=True) and f[-1] > 0, "cold %.2e, at 0.1, 0.2, 0.25, 0.3, 0.5: %s; half at %.3f: %.1e; %.0f K for a gap of ell" % (f[0], ", ".join("%.1e" % v for v in f[1:]), half, *K)
def t10():
    """two balls of radius R, centres L apart, flat bulk: what is in common falls as (R/L)^6, what is shared as an exponential"""
    LR = (2.1, 2.25, 2.5, 3., 4., 5.); r = [balls(ratio(x), g) for x, g in zip(LR, (16, 24, 40, 50, 60, 60))]; e = [v[0] for v in r]; i = [v[1] for v in r]; OUT["balls"] = list(zip(LR, e, i))
    co = i[-1] * 5 ** 6 / (math.sqrt(PI) * 6 / (4 * math.gamma(4.5)) / L2); beta = -2 * math.log(e[4] / e[3]), -2 * math.log(e[5] / e[4])
    if m("t10"): beta = (1., 1.)
    th = []
    for x in (3., 4.5): K, A, B = shell(ratio(x), 0, 40, 3); X, P = roots(K); th.append(EN(X, P, A, B))
    b3 = math.log(th[0] / th[1]) / .75; OUT["beta"] = beta, b3; return 1 < co < 1.35 and all(8 < b < 12 for b in beta) and 7 < b3 < 9.5 and e[2] < 6e-4, "(L/R, shared, in common): %s; last against print's law %.2f; exp(-b gap/width) with b = %.1f, %.1f in the bulk's four widths, %.1f in our three (print: 2.8 and 5.3 for one and two, some 7.7 guessed for three)" % (", ".join("(%g, %.1e, %.1e)" % x for x in OUT["balls"]), co, *beta, b3)
def t11():
    """print's ceiling (Hollands and Sanders, Theorem 14) lies above every one of my numbers for two balls"""
    def top(r): # ln of the sum over all local amounts of one weightless kind in five directions
        one = lambda y: y ** 1.5 * (1 - y * y) / (1 - y) ** 5; return sum(one(r ** j) / j for j in range(1, 400))
    r = [(x, balls(ratio(x), 24)[0] * L2, top(1 / ratio(x)) * (1 if not m("t11") else 1e-4)) for x in (2.1, 2.5, 3.)]; OUT["t11"] = r
    return all(b > a for _, a, b in r), "(L/R, mine, print's ceiling, nats): " + ", ".join("(%g, %.1e, %.1e)" % x for x in r)
def t12():
    """the bent bulk: our plane with our side, n's place with all beyond, at depth s ell"""
    S_ = (.05, .3466, 1., 2., 3., 5.); r = [deep(s, 24) for s in S_]; OUT["deep"] = [(s, 5 * v[0], v[1] * 5, v[2], v[0] * (s ** 3)) for s, v in zip(S_, r)]
    if m("t12"): r[0] = r[1]
    return near(r[0][0] * .05 ** 3, 8.74e-4, .05) and near(r[1][0], 1.285e-2, .03) and near(r[2][0], 9.2e-5, .05) and r[3][2] > .9, "(depth, shared, in common per ell^3, five kinds, part of it from waves over 12 ell): " + ", ".join("(%g, %.1e, %.1e, %.2f)" % x[:4] for x in OUT["deep"])
def t13():
    """at the least (hashing rule), two kinds of wave: what one smooth wave a side gives"""
    r = [(s, 2 * least_all(s, lo, hi)) for s, lo, hi in ((.05, .2, 3.), (.3466, .05, .5))]; OUT["least"] = r
    if m("t13"): r = [(s, v * 100) for s, v in r]
    return 1e-3 < r[0][1] < 1e-2 and 1e-6 < r[1][1] < 3e-6 and r[1][1] < .1 * 5 * 1.285e-2, "(depth, pairs per ell^3 at the least): " + ", ".join("(%g, %.1e)" % x for x in r)
def t14():
    """each plane holds a bound wave of its own and the two are tied (one weightless, one with weight mu): full pairs for each (1/mu)^3 of sky; the state of the two is pure, so the count is exact"""
    def pair(k, tie=1.):
        K = np.array([[k * k + tie / 2, -tie / 2], [-tie / 2, k * k + tie / 2]]); X, P = roots(K); return EN(X, P, np.array([0]), np.array([1])), S(X, P, np.array([0])), .5 * math.log2(math.sqrt(k * k + tie) / k)
    chk = max(abs(pair(k)[0] - pair(k)[2]) for k in (.1, 1, 3.)); full = [sum(w * pair(k, 1. if not m("t14") else 1e-9)[1] for k, w in waves(40, 1e-3, hi)) for hi in (30., 300.)]; none = pair(1., 0.)[0]; OUT["two"] = full
    return chk < 1e-9 and near(full[0], full[1], .15) and near(full[1], 1.14e-2, .05) and full[1] > 1e-3 and none == 0, "log-negativity = half of log2(pace/pace), miss %.0e; %.2e full pairs a kind; untied %g" % (chk, full[1], none)
def t15():
    """a sum over arrangements: known to a third, it adds nothing; known to both sides and to nobody else, the log of their number once; what each arrangement shares stays (200 by lot)"""
    r = np.random.default_rng(3); bad = 0; add = 0
    neg = lambda rho, d: math.log2(np.abs(np.linalg.eigvalsh(rho.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(d * d, d * d))).sum())
    for _ in range(200):
        c = int(r.integers(2, 4)); p = r.dirichlet(np.ones(c)); psis = []
        for a in range(c): v = r.normal(size=(2, 2)) + 1j * r.normal(size=(2, 2)); psis.append(v / np.linalg.norm(v))
        d = 2 * c; big = np.zeros((d, d), complex); mix = np.zeros((d * d, d * d), complex)
        for a in range(c):
            t = np.zeros((d, d), complex); t[2 * a:2 * a + 2, 2 * a:2 * a + 2] = psis[a]; big += math.sqrt(p[a]) * t; mix += p[a] * np.outer(t.ravel(), t.conj().ravel())
        ent = lambda v: -sum(x * math.log2(x) for x in np.linalg.svd(v, compute_uv=False) ** 2 if x > 1e-15); mean = sum(p[a] * ent(psis[a]) for a in range(c)); H = -sum(x * math.log2(x) for x in p)
        en = [neg(np.outer(v.ravel(), v.conj().ravel()), 2) for v in psis]; third = neg(mix, d); law = math.log2(sum(p[a] * 2 ** en[a] for a in range(c)))
        if m("t15"): law = sum(p) * math.log2(c) + sum(en)
        bad += abs(ent(big) - mean - H) > 1e-9 or abs(third - law) > 1e-9 or third < sum(p[a] * en[a] for a in range(c)) - 1e-9; add = max(add, H)
    return bad == 0, "%d of 200 off; the most that the sum itself added %.2f bits, never over log2 of their number" % (bad, add)
def t16():
    """blank: whatever is done on our side alone, n's side by itself stays as it was; and the two share the same whoever's README it is"""
    r = np.random.default_rng(5); K = chain(np.ones(60), np.ones(59), .05); X, P = roots(K); V = np.block([[X, np.zeros((60, 60))], [np.zeros((60, 60)), P]]); n = np.arange(40, 60); k = np.concatenate([n, n + 60]); worst = 0
    for _ in range(20):
        A = r.normal(size=(40, 40)); H = (A + A.T) / 8; J = np.block([[np.zeros((20, 20)), np.eye(20)], [-np.eye(20), np.zeros((20, 20))]]); w = np.eye(40)
        for _j in range(30): w = w + J @ H @ w / 30 / 3
        M = np.eye(120); o = np.concatenate([np.arange(20), np.arange(60, 80)]); M[np.ix_(o, o)] = w
        if m("t16"): M[45, 3] = .3
        worst = max(worst, np.abs((M @ V @ M.T - V)[np.ix_(k, k)]).max())
    return worst < 1e-9, "n's side moved by %.0e at the most" % worst
def t17():
    """pairs by width and distance, and how many kinds of field 1.4e28 would take"""
    c5 = 5 * 8.74e-4; d5 = {s: 5 * v for s, v in ((.3466, 1.285e-2), (1., 9.12e-5), (3., 2.23e-9), (5., 8.4e-14))}; rows = []
    for j in (0, 1):
        for name, V in ROOMS.items():
            V = V or 4 / 3 * PI * RH[j] ** 3
            for lab, dens in (("r", c5 / RH[j] ** 3),) + tuple((s, v / ELL[j] ** 3) for s, v in d5.items()):
                wide = V ** (1 / 3) > 5 * (RH[j] if lab == "r" else ELL[j] * (math.exp(lab) - 1)); rows.append((j, name, lab, V * dens, 5 * PAIRS / (V * dens), wide))
    OUT["rows"] = rows; g = lambda j, n, l: next(x[3] for x in rows if x[:3] == (j, n, l)); need = [PAIRS * ELL[j] ** 3 / d5[.3466] for j in (0, 1)]; low = [PAIRS * ELL[j] ** 3 / 1.0e-6 for j in (0, 1)]; near_ = [(c5 * .07 / PAIRS) ** (1 / 3)]; OUT["need"] = need, low, near_
    if m("t17"): need = [x / 30 for x in need]
    return near(g(0, "body", 1.), 1.08e23, .05) and near(g(1, "earth", 1.), 4.1e32, .05) and near(need[0], 65, .05) and near(need[1], 2.6e14, .05), "a body at ell %.1e; %.1e; the Earth %.1e; %.1e; 1.4e28 at half our gravity: room %.0f; %.1e m3 at the least room, %.1e; %.1e m3 by the sure rule; a body's room holds them within %.1e m" % (g(0, "body", 1.), g(1, "body", 1.), g(0, "earth", 1.), g(1, "earth", 1.), *need, *low, *near_)
def t18():
    """what can be tied afresh: no more than passes; what passes is bounded by its energy (heat's law, four widths, one way) and by the face"""
    u1 = 2 * PI ** 2 / (2 * PI) ** 4 * 24 * 1.0369277551; cosm = 2 / (3 * PI)
    def energy(N, V, tau, g=5):        # N = 5/(4 ln2) U/T , U = V tau g c cosm u1 T^5/(hbar c)^4
        a = V * tau * g * C * cosm * u1 / (HB * C) ** 4; return (N * 4 * L2 / 5) ** 1.25 * a ** -.25
    num = np.trapezoid([x ** 4 / math.expm1(x) for x in np.linspace(1e-6, 60, 60001)], np.linspace(1e-6, 60, 60001)) * 2 * PI ** 2 / (2 * PI) ** 4
    body = energy(PAIRS, .07, 1.); m3 = energy(PAIRS, 1., 1.); hole = [energy(PAIRS, 2 * PI ** 2 * r ** 3, r / C) for r in RH]; face = [1 / (4 * q * L2) for q in L53]; grow = energy(2 * PAIRS, 1., 1.) / m3; OUT["rate"] = (body, m3, hole, face)
    if m("t18"): grow = 2.
    return near(num, u1, 1e-4) and near(grow, 2 ** 1.25, 1e-6), "1.4e28 pairs in a second under a body's room take %.1e J, under 1 m3 %.1e J; in one beat over the face of the README's hole %.1e; %.1e J; the face lets %.0e; %.0e bits a m3 pass; twice the pairs %.2f times the energy" % (body, m3, *hole, *face, grow)
# ================================================================== the finite model, and what goes against it
def t19():
    """three springs in whole numbers (Lean has them too): S = the root of the law K, K12 = 0: the ends don't touch, and share"""
    Sg = np.array([[2, -1, -2], [-1, 2, -2], [-2, -2, 9]], float); K = Sg @ Sg; X, P = np.linalg.inv(Sg) / 2, Sg / 2
    if m("t19"): P = np.diag(np.diag(P)); X = np.diag(.25 / np.diag(P))
    return K[0, 1] == 0 and np.linalg.eigvalsh(Sg).min() > 0 and near(EN(X, P, np.array([0]), np.array([1])), .5 * math.log2(3), 1e-9), "K12 = %g; log-negativity of the ends %.4f bits = half of log2 3" % (K[0, 1], EN(X, P, np.array([0]), np.array([1])))
def t20():
    """a strict failure stays one when the state moves a little: the bulk needn't be in its very lowest state"""
    c, A, B, _ = grid(12, None, 12); X, P = roots(chain(c, 2 / (c[1:] + c[:-1]), 1.)); e0 = EN(X, P, A, B); r = np.random.default_rng(7); out = []
    n = len(c); q = r.normal(size=(n, 3)) * np.sqrt(np.diag(X))[:, None]; z = r.normal(size=(n, 3)) * np.sqrt(np.diag(P))[:, None]
    for eps in (1e-5, 1e-4, 1e-3, 1e-2): out.append(EN(X + eps * q @ q.T, P + eps * z @ z.T, A, B) / e0)
    if m("t20"): out[0] = 0.
    OUT["t20"] = out; return out[0] > .5, "what is left of the share when noise of 1e-5, 1e-4, 1e-3, 1e-2 of its own least motion is added: " + ", ".join("%.2f" % v for v in out)
def t21():
    """a wall that turns back every wave, or a field kept to each plane: nought, exactly"""
    n = 80; st = np.ones(n - 1); st[40] = 0. if not m("t21") else .2; X, P = roots(chain(np.ones(n), st, .2)); a = EN(X, P, np.arange(20, 38), np.arange(43, 60)); half = []
    for thru in (1., .3, .1, .01): st[40] = thru; X, P = roots(chain(np.ones(n), st, .2)); half.append(EN(X, P, np.arange(0, 41), np.arange(41, 80)))
    OUT["t21"] = half; return a == 0 and half == sorted(half, reverse=True) and half[-1] > 0, "wall: %g; a plane that lets 1, 0.3, 0.1, 0.01 of the spring through: %s bits" % (a, ", ".join("%.3f" % v for v in half))
def t22():
    """a bulk with a grain: a patch n grains wide shares out to some n widths and then stops (row of springs); so «at any distance» needs a field without grain"""
    N = 2401; X, P = roots(chain(np.ones(N), np.ones(N - 1), 1e-5)); c = N // 2; far = []
    for n in (4, 6, 8):
        lo, hi = 1, 300
        while hi - lo > 1:
            g = (lo + hi) // 2
            if EN(X, P, np.arange(c - n, c), np.arange(c + g, c + g + n)) > 1e-12: lo = g
            else: hi = g
        far.append(lo / n ** 2)
    if m("t22"): far = [x * (4 + 2 * i) for i, x in enumerate(far)]
    l5 = [q ** (1 / 3) for q in L53]; reach = [r * r / l for r, l in zip(RH, l5)]; OUT["t22"] = (far, reach); return max(far) / min(far) < 1.4, "last shared distance / (width^2 in grains): %s (print 1.1); for the README's hole some %.0e; %.0e m" % (", ".join("%.2f" % x for x in far), *reach)


def layers(s, k, fr, gp=24, tries=8):
    """the hashing rule for one smooth wave a side; each side only the layer within fr gaps of its own plane (fr = None: all that lies beyond)"""
    from scipy.optimize import minimize
    K, A, B, mass, z = bent(s, k, gp); X, P = roots(K); zd = math.exp(s) - 1; r = np.random.default_rng(2); sq = np.sqrt(mass); nb = 5
    if fr: A, B = np.where(abs(z) <= fr * zd)[0], np.where(abs(z - zd) <= fr * zd)[0]
    F = [np.linalg.qr(np.exp(-abs(z[i] - o)[:, None] / (zd * np.array([.25, .8, 2.5, 8., 25.]) * (fr or 1))) * sq[i][:, None])[0] for i, o in ((A, 0), (B, zd))]
    x, p = [[F[0].T @ M[np.ix_(A, A)] @ F[0], F[0].T @ M[np.ix_(A, B)] @ F[1], F[1].T @ M[np.ix_(B, B)] @ F[1]] for M in (X, P)]
    def o(v):
        fa, ga, fb, gb = v.reshape(4, nb); na, n2 = fa @ ga, fb @ gb
        if min(abs(na), abs(n2)) < 1e-9: return 5.
        x1, x0, x2 = fa @ x[0] @ fa, fa @ x[1] @ fb, fb @ x[2] @ fb; p1, p0, p2 = ga @ p[0] @ ga / na ** 2, ga @ p[1] @ gb / na / n2, gb @ p[2] @ gb / n2 ** 2
        u = x1 * p1 + 2 * x0 * p0 + x2 * p2; D = (x1 * x2 - x0 ** 2) * (p1 * p2 - p0 ** 2); q = math.sqrt(max(u * u - 4 * D, 0))
        return -float(max(h(math.sqrt(x1 * p1)), h(math.sqrt(x2 * p2))) - h(math.sqrt((u + q) / 2)) - h(math.sqrt(max((u - q) / 2, .25))))
    return max(-minimize(o, r.normal(size=4 * nb), method="BFGS", options=dict(maxiter=300)).fun for _ in range(tries))
def t23():
    """second reader: the sure number is there for all our side against all beyond n's place, and not for the two planes with a layer each: there the rule gives none"""
    w = None if m("t23") else .4; a = [layers(.3466, k, None, 8) for k in (.05, .2)]; b = [layers(.3466, k, w, 24) for k in (.05, .2)]; OUT["layers"] = a, b
    return min(a) > 5e-4 and max(b) <= 0, "waves of 1/0.05 and 1/0.2 ell, n at half our gravity: all of both sides %s; planes with a layer of 0.4 gaps %s" % tuple(", ".join("%.1e" % v for v in q) for q in (a, b))


CHECKS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21, t22, t23]
def run(show=True):
    ok = 0; t0 = time.time()
    for f in CHECKS:
        t1 = time.time(); g, s = f(); ok += bool(g)
        if show: print("%s %s  %s\n      %s  [%.1f s]" % (f.__name__, "ok  " if g else "FAIL", f.__doc__.strip().split("\n")[0], s, time.time() - t1), flush=True)
    print("selftest: %d of %d, %.0f s" % (ok, len(CHECKS), time.time() - t0)); return ok == len(CHECKS)
def mutants():
    global MUT; caught = 0; t0 = time.time()
    for f in CHECKS:
        MUT = f.__name__
        try: g = f()[0]
        except Exception: g = False
        caught += not g; print("%s broken: %s" % (MUT, "caught" if not g else "NOT CAUGHT"), flush=True)
    MUT = None; print("mutants: %d of %d caught, %.0f s" % (caught, len(CHECKS), time.time() - t0)); return caught == len(CHECKS)
def words():
    here = os.path.dirname(os.path.abspath(__file__)); t = open(os.path.join(here, "..", "TIES-1079.md"), encoding="utf-8").read().rstrip("\n").split("\n"); free = [l for l in t if not l.startswith("|")]
    long_ = [i for i, l in enumerate(t, 1) if len(l) > 121 and not l.startswith("|")]; last = "\n".join(t).split("**For M, in plain words.**")[-1]
    print("%d lines outside tables; too long %s; last paragraph %d words, question marks %d" % (len(free), long_, len(last.split()), last.count("?"))); return len(free) <= 120 and not long_ and len(last.split()) <= 120 and "?" not in last


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--only":
        for f in CHECKS:
            if f.__name__ in a[1:]: t1 = time.time(); print(f.__name__, *f(), "[%.1f s]" % (time.time() - t1), flush=True)
        sys.exit()
    sys.exit(0 if {"--selftest": run, "--mutants": mutants, "--words": words, "--numbers": lambda: (run(False), print(OUT))[0]}[a[0]]() else 1)
