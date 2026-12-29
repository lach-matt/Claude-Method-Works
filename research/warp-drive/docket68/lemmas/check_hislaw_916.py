#!/usr/bin/env python3
"""check_hislaw_916.py -- the second reader's own sums on item 916 (hislaw, once, self, print).
Written before the four pages' scripts were opened. Every check takes bad=True, a broken copy which has to fail.
--selftest runs the checks; --mutants the broken copies; --words tries section 6 of CHECK-HISLAW-916.md on the pages.
python3.11; sympy, numpy, scipy."""
import os, re, sys, math, time, itertools
from fractions import Fraction as F
import numpy as np
import sympy as sp

CHECKS = []
def check(name, what):
    def deco(f):
        CHECKS.append((name, what, f)); return f
    return deco

# ---------- his law at a moment of rest ----------
def ricci_diag(co, g):
    n = len(co); G = {}
    for a, b, c in itertools.product(range(n), repeat=3):
        s = 0
        if a == b: s += sp.diff(g[a], co[c])
        if a == c: s += sp.diff(g[a], co[b])
        if b == c: s -= sp.diff(g[b], co[a])
        G[a, b, c] = s / (2 * g[a]) if s != 0 else 0
    out = []
    for b in range(n):
        s = 0
        for a in range(n):
            s += sp.diff(G[a, b, b], co[a]) - sp.diff(G[a, b, a], co[b])
            for e in range(n): s += G[a, a, e] * G[e, b, b] - G[a, b, e] * G[e, b, a]
        out.append(sp.simplify(s))
    return out

@check("k01", "a bulk at rest, eight ways: Laplace N = N (5 weight + seven pushes - 2 Lambda)/6, from the whole law")
def k01(bad=False):
    x = sp.symbols("x"); N, A, B = [sp.Function(f)(x) for f in "NAB"]; L = sp.symbols("Lam")
    co = [sp.symbols("t0"), x] + list(sp.symbols("y2:8")); g = [-N**2, A**2] + [B**2] * 6
    Ric = ricci_diag(co, g); S = sum(Ric[i] / g[i] for i in range(8))
    T = [Ric[i] / g[i] - S / 2 + L for i in range(8)]          # 8 pi G times the mixed parts
    rho, p = -T[0], sum(T[1:]); vol = A * B**6
    lap = sp.diff(vol * sp.diff(N, x) / A**2, x) / vol
    return sp.simplify(lap / N - ((6 if bad else 5) * rho + p - 2 * L) / 6) == 0

@check("k02", "the same sum holds on 638 as drawn, which is open: bulk, sheets, and nought at the far end (any l, a)")
def k02(bad=False):
    u = sp.symbols("u1:5", positive=True); k = sp.symbols("k1:5", positive=True); W = 1 + sum(ki * ui for ki,
        ui in zip(k, u))
    # shape: flat/W^2, clock 1/W; sqrt(h) = W^-7, h^ii = W^2
    lap = sum(W**7 * sp.diff(W**-7 * W**2 * sp.diff(1 / W, ui), ui) for ui in u) * W      # over N
    if sp.simplify(lap - 7 * sum(ki**2 for ki in k)) != 0: return False                   # = -2 Lambda/6
    def corner(n, m):                                            # integral of (1+sum u)^-m over n positive half-lines
        v = sp.Integer(1)
        for j in range(1, n + 1): v /= (m - j)
        return v
    P = sp.prod(k); bulk = 16 / P * 7 * sum(ki**2 for ki in k) * corner(4, 8)
    # a sheet: weight s, six pushes -s: 5 s - 6 s = -s; the crease asks 8 pi G s = 12 k, so -s/6 -> -2k
    share = {"sheet": 5 - 6, "bad": 5 - 5}["bad" if bad else "sheet"]
    sheets = sum(sp.Rational(share * 12, 6) * ki * 8 * ki / P * corner(3, 7) for ki in k)
    r = sp.symbols("r", positive=True); far = sp.limit(r**3 * (1 + r)**-7, r, sp.oo)
    return sp.simplify(bulk + sheets) == 0 and far == 0

@check("k03", "what pulls: a sheet with p ways of its own counts 5 - p: only one with all six ways pulls back")
def k03(bad=False):
    v = [5 - p for p in range(0, 7)]; const = 5 - 7
    return [p for p in range(0, 7) if v[p] < 0] == ([5, 6] if bad else [6]) and const == -2 and v[3] == 2

@check("k04", "638's far end: the moment is complete, light never gets there, a stone does in pi/2 = 1.571 l/c; "
              "a far end that light reaches in finite time is the other kind (print's worry), and 638 has none")
def k04(bad=False):
    y, z, t = sp.symbols("y z t", positive=True)
    length = sp.integrate(1 / (1 + y), (y, 0, sp.oo)); light = sp.integrate(sp.Integer(1), (y, 0, sp.oo))
    stone = sp.integrate(sp.sqrt(1 - sp.diff(sp.sqrt(1 + t**2), t)**2) / sp.sqrt(1 + t**2), (t, 0, sp.oo))
    # the other kind: shape 1/z^2 followed outwards, where lengths grow: z from 1 down to 0
    other_len = sp.limit(-sp.log(z), z, 0); other_light = sp.integrate(sp.Integer(1), (z, 0, 1))
    ok = length == sp.oo and light == sp.oo and sp.simplify(stone - sp.pi / 2) == 0
    return ok and other_len == sp.oo and (other_light == sp.oo if bad else other_light == 1)

@check("k05",
    "the shape alone may pass through rest and move on (a field runs in it): 'never' is for the whole with all in it")
def k05(bad=False):
    a, k, fd, V, V1, c = sp.symbols("a k fd V V1 c", positive=True)     # c = 8 pi G; closed even sky of three ways
    # speed 0: k/a^2 = c(fd^2/2 + V)/3;  a''/a = -c(fd^2 - V)/3 = 0 -> V = fd^2;  then a'''/a from f'' = -V1
    acc = -c * (fd**2 - V) / 3; acc0 = acc.subs(V, fd**2)
    third = -c * (2 * fd * (-V1) - V1 * fd) / 3                          # time slope of acc at speed nought
    ksq = sp.simplify(c * (fd**2 / 2 + fd**2) / 3)
    return acc0 == 0 and ksq.is_positive and sp.simplify(third - (0 if bad else c * V1 * fd)) == 0

@check("k06", "the fall of warmth with redshift doesn't by itself tell growth from a bulk at rest with an uneven clock: "
              "T(1+z) in both; evenness of the sky does the work. One thing moving against another settles it alone")
def k06(bad=False):
    T0, a0, a1, N0, N1 = sp.symbols("T0 a0 a1 N0 N1", positive=True)
    z_g = a0 / a1 - 1; T_g = T0 * a0 / a1                                 # growth
    z_s = N0 / N1 - 1; T_s = T0 * N0 / N1                                 # at rest: warmth x clock rate even
    same = sp.simplify(T_g / (1 + z_g) - T_s / (1 + z_s)) == 0
    # at rest every plain number between two things stays: distance x2-x1 through sqrt(h) has no time in it
    X, t = sp.symbols("X t"); h = sp.Function("h")(X); d = sp.Integral(sp.sqrt(h), (X, 1, 2))
    return same and sp.diff(d, t) == 0 and abs(2.725 * 1.68 - 4.50) < (0.01 if bad else 0.17)

# ---------- our identity in his law ----------
@check("k07", "push over hbar = sqrt(h)(K^ij - h^ij K)/(16 pi l^(D-2)), for 3, 4, 7 ways of space, by own slopes; "
              "so [h, sqrt(h)(K - hK)] = i 16 pi l^(D-2) x unit x point-weight")
def k07(bad=False):
    rng = np.random.default_rng(3)
    for n in (3, 4, 7):
        M = rng.integers(-2, 3, (n, n)); h = sp.Matrix((M @ M.T + 6 * np.eye(n, dtype=int)).tolist())
        V = rng.integers(-3, 4, (n, n)); v = sp.Matrix((V + V.T).tolist()); hi = h.inv(); e = sp.symbols("e")
        def L(w):                                                   # N = 1, K = v/2; without sqrt(h)/(16 pi l^(D-2))
            K = w / 2; mix = hi * K; return (mix * mix).trace() - mix.trace()**2
        for i, j in ((0, 0), (0, 1), (n - 2, n - 1)):
            E = sp.zeros(n); E[i, j] += sp.Rational(1, 2); E[j, i] += sp.Rational(1, 2)
            push = sp.diff(sp.expand(L(v + e * E)), e).subs(e, 0)
            K = v / 2; want = (hi * K * hi)[i, j] - hi[i, j] * (hi * K).trace() * (sp.Rational(1, 2) if bad else 1)
            if sp.simplify(push - want) != 0: return False
    return True

def sizes(D):
    g = math.gamma; n = D - 1
    # one kind, squared, l = s = 1
    one = 32 * math.pi * g((n - 1) / 2) / (2**(n + 1) * math.pi**(n / 2) * g(n / 2))
    return math.sqrt(D * (D - 3) / 2 * one), 16 * math.pi / (4 * math.pi)**(n / 2)

@check("k08",
    "sizes: 1.60, 1.19, 0.293 at least motion; 1.13, 0.32, 0.0071 in any state; grains and openness at 638's walls")
def k08(bad=False):
    want = {4: (1.60, 1.13), 5: (1.19, 0.32), 8: (0.293, 0.0071)}
    for D, (a, b) in want.items():
        s, m = sizes(D)
        if abs(s / a - 1) > 0.01 or abs(m / b - 1) > 0.012: return False
    # own weight for one kind by a sum over waves, D = 8: 32 pi x int d^7k/(2pi)^7 e^{-k^2}/(2k)
    k = np.linspace(1e-6, 12, 200001); S6 = 2 * math.pi**3.5 / math.gamma(3.5)
    num = 32 * math.pi * S6 / (2 * math.pi)**7 * np.trapezoid(k**5 * np.exp(-k * k) / 2, k)
    if abs(math.sqrt(20 * num) / sizes(8)[0] - 1) > 1e-4: return False
    out = []
    for a in (1.53, 6.0):
        r6 = (2 / (13 if bad else 15)) / a**3; out += [r6**(-1 / 6), sizes(8)[0] * math.sqrt(r6), sizes(8)[1] * r6]
    want = [1.73, 0.0565, 2.66e-4, 3.43, 0.00728, 4.4e-6]
    return all(abs(x / y - 1) < 0.012 for x, y in zip(out, want))

@check("k09", "blur x shake: what a record of two pushes b1, b2 under a shake tells is e^(-(db)^2 L/8s2), so "
              "root(blur x shake) >= db/4, and with db = 8 pi l^(D-2) unlikeness that is 2 pi")
def k09(bad=False):
    x = np.linspace(-60, 60, 240001)
    for db, s2, L in ((0.7, 1.3, 2.0), (1.1, 0.4, 5.0), (0.2, 2.2, 9.0)):
        v = s2 * L; p = lambda m: np.exp(-(x - m)**2 / (2 * v)) / math.sqrt(2 * math.pi * v)
        over = np.trapezoid(np.sqrt(p(0) * p(db * L)), x); blur = -math.log(over) / L; shake = s2 / 2
        if abs(math.sqrt(blur * shake) - db / (2 if bad else 4)) > 1e-6: return False
    return abs(8 * math.pi / 4 - 2 * math.pi) < 1e-12

@check("k10", "hbar to nought with G and l kept: by light's own count shape and bend stay just as open (16 pi l^(D-2)); "
              "by a clock outside the pairing goes as c, so both pages are right, of two different laws")
def k10(bad=False):
    for D in (4, 5, 8):
        # powers of (G, l, hbar): c = (hbar G/l^(D-2))^(1/3)
        c = (F(1, 3), F(-(D - 2), 3), F(1, 3)); G = (F(1), F(0), F(0)); hb = (F(0), F(0), F(1))
        by_light = tuple(hb[i] + G[i] - 3 * c[i] for i in range(3))          # hbar G/c^3
        outside = tuple(hb[i] + G[i] - 2 * c[i] for i in range(3))           # hbar G/c^2: speed by an outside clock
        if by_light != (0, D - 2, 0) or outside[2] != F(1, 3): return False
        coup = tuple(G[i] - 4 * c[i] for i in range(3))
        if coup != (F(-1, 3), F(4 * (D - 2), 3), F(-1 if bad else -4, 3)): return False
    return True

@check("k11",
    "'sort of a qubit': its three numbers are never all settled: spreads squared add to 2 of 3 or more; a bit's may be")
def k11(bad=False):
    rng = np.random.default_rng(5); s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
        np.diag([1, -1]).astype(complex)]
    low = 9.0
    for _ in range(4000):
        v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= np.linalg.norm(v)
        low = min(low, sum(1 - (v.conj() @ m @ v).real**2 for m in s))
    return abs(low - (0 if bad else 2)) < 1e-9

# ---------- sharing ----------
@check("k12", "a settled side shares nothing; but a shape that lies, with fields at least motion in it, shares: "
              "so 'no patch at rest' is said of the fields, not of the shape")
def k12(bad=False):
    n = 24; K = np.diag(np.full(n, 2.01)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)
    w, U = np.linalg.eigh(K); X = U @ np.diag(1 / (2 * np.sqrt(w))) @ U.T; P = U @ np.diag(np.sqrt(w) / 2) @ U.T
    a = slice(0, n // 2); nu = np.sqrt(np.linalg.eigvals(X[a, a] @ P[a, a]).real); nu = np.maximum(nu, 0.5 + 1e-15)
    ent = float(np.sum((nu + .5) * np.log(nu + .5) - (nu - .5) * np.log(nu - .5)))        # even, unchanging net
    cov = X[0:12, 12:]; bound = np.sqrt(np.outer(np.diag(X)[:12], np.diag(X)[12:]))
    settled = 0.0 * bound                                                                   # spread nought on one side
    return (ent < 0.01 if bad else ent > 0.2) and np.all(abs(cov) <= bound) and np.all(settled == 0)

# ---------- true each time ----------
def dark_middle(dens, times, L, nb, nx, vmax, nv):
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix, eye, hstack, vstack
    edges = np.linspace(-L, L, nb + 1); xx, vv = [q.ravel() for q in np.meshgrid(np.linspace(-L, L, nx),
        np.linspace(-vmax, vmax, nv), indexing="ij")]
    m = len(xx); T = len(times); n = nb + 2; b = []; rows = []
    for j, t in enumerate(times):
        rows.append(j * n + np.digitize(xx + vv * t, edges)); fine = np.linspace(-L, L,
            nb * 40 + 1); mid = (fine[1:] + fine[:-1]) / 2
        d = dens(mid, t).reshape(nb, 40).sum(1) * (fine[1] - fine[0]); o = max(0,
            (1 - d.sum()) / 2); b.append(np.concatenate([[o], d, [o]]))
    A = csr_matrix((np.ones(m * T), (np.concatenate(rows), np.tile(np.arange(m), T))), shape=(T * n,
        m)); R = T * n; I = eye(R, format="csr")
    Aeq = vstack([hstack([A, I, -I]), csr_matrix((np.ones(m), (np.zeros(m, int), np.arange(m))), shape=(1, m + 2 * R))])
    r = linprog(np.concatenate([np.zeros(m), np.full(2 * R, .5 / T)]), A_eq=Aeq, b_eq=np.concatenate(b + [[1]]),
        bounds=(0, None), method="highs-ipm")
    return r.fun

@check("k13", "the dark middle, my own state x e^(-x^2/2), 11 times, all chances on 9,801 straight lines: "
              "7.8 finds in 100 at least come out wrong; the even hill beside it: none")
def k13(bad=False):
    ts = np.tan(np.linspace(-1.2, 1.2, 11))
    odd = lambda x, t: 2 / math.sqrt(math.pi) * x * x / (1 + t * t)**1.5 * np.exp(-x * x / (1 + t * t))
    hill = lambda x, t: np.exp(-x * x / (1 + t * t)) / math.sqrt(math.pi * (1 + t * t))
    v = dark_middle(hill if bad else odd, ts, 8, 64, 81, 6, 121); w = dark_middle(hill, ts, 8, 64, 81, 6, 121)
    return abs(v - 0.078) < 0.002 and w < 0.004

@check("k14",
    "911's theorem with chances only: 0 <= A <= P gives A = P A P, so what is read later goes together with the "
              "spans; tried on a law that isn't whole with an idle partner (a mirror of the order)")
def k14(bad=False):
    rng = np.random.default_rng(7)
    for _ in range(200):
        d = 6; r = rng.integers(1, 5); Q = np.linalg.qr(rng.normal(size=(d, d)))[0]; P = Q[:, :r] @ Q[:,
            :r].T; O = np.eye(d) - P
        B1 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d,
            d)); E = B1 @ B1.conj().T; E /= np.linalg.eigvalsh(E)[-1] * 1.01
        # a reading that goes together with the spans at the end
        Fz = E if bad else P @ E @ P + O @ E @ O
        # chances kept, spans kept, not whole with a partner
        back = Fz.T
        if np.linalg.norm(back @ P - P @ back) > 1e-9: return False
        A = P @ E @ P; v = np.linalg.eigvalsh(P - A)                    # below P
        if v[0] < -1e-9 or np.linalg.norm(A - P @ A @ P) > 1e-9: return False
    return True

@check("k15", "his ties close with one quantum only: (hbar - hbar') x flow is what is left over (three-spot net)")
def k15(bad=False):
    # weight at a spot for two hopping spots: T_x = half the hop to each side; [T1, T2] = i x flow for matter; the
    # shape's by hbar'
    n = 5; hop = lambda i: sp.Matrix(n, n, lambda a, b: 1 if {a, b} == {i, i + 1} else 0)
    T = [(hop(i - 1) + hop(i)) / 2 for i in range(1, 4)]; com = T[0] * T[1] - T[1] * T[0]
    flow = com / sp.I; q, q2 = sp.symbols("q q2"); left = sp.I * (q - q2) * flow
    zero_same = left.subs(q2, q) == sp.zeros(n); plain = left.subs(q2, 0) == sp.zeros(n)
    return flow != sp.zeros(n) and zero_same and (plain if bad else not plain)

@check("k16",
    "a record's leap: 1/2 and 1/2 before, 1 and 0 after, nothing flowed: what must pay is -1/2 and +1/2, sum nought")
def k16(bad=False):
    before = [F(1, 2), F(1, 2)]; after = [F(1), F(0)]; purse = [b - a for a, b in zip(after, before)]
    return purse == [F(-1, 2), F(1, 2)] and sum(purse) == (1 if bad else 0)

@check("k17",
    "one field at its least motion leaves the bend over a metre (and its light-time) open by some 1e-71 per m^2 (own sum)")
def k17(bad=False):
    w = np.linspace(1e-3, 5, 220); c = np.linspace(-1, 1, 161); W, V, C = np.meshgrid(w, w, c, indexing="ij")
    f = (W * V)**3 * (1 + C)**2 * np.exp(-2 * W * W - 2 * V * V - 2 * W * V * (1 + C))
    I = np.trapezoid(np.trapezoid(np.trapezoid(f, c, axis=2), w, axis=1), w) * 8 * math.pi**2 / 8 / (2 * math.pi)**6
    lp = 1.616255e-35; bend = 8 * math.pi * lp**2 * math.sqrt(I)
    return (1e-60 if bad else 2e-72) < bend < (1e-59 if bad else 4e-71)

# ---------- do they fit ----------
@check("k18",
    "four gravities, one swing of shape tied to one swing of matter: the shape may rest only under 'the mean only'; "
              "matter's spread x spread is 1/2 or more wherever it is quantum")
def k18(bad=False):
    g = 0.3; out = {}
    K = np.array([[1, g], [g, 1.0]]); w, U = np.linalg.eigh(K)
    X = U @ np.diag(1 / (2 * np.sqrt(w))) @ U.T; P = U @ np.diag(np.sqrt(w) / 2) @ U.T
    out["quantum"] = (X[0, 0] * P[0, 0], X[1, 1] * P[1, 1])               # spreads squared: shape, matter
    out["mean only"] = (0.0, 0.25)                                        # h = 0, <q> = 0 stays; matter at least motion
    blur = 0.05; s2 = g * g / (8 * blur)                                  # shake needed by k09
    # plain, answers each thing: spread of h and push after time t from nought, driven by white pushes s2
    t = 3.0; vp = s2 * (t / 2 + math.sin(2 * t) / 4); vh = s2 * (t / 2 - math.sin(2 * t)
        / 4); out["each thing"] = (vh * vp, 0.25)
    # plain all through: energy kept, so the unrest is; no spread
    h, p, q, r = 0.1, 0.0, 0.0, 0.2; E0 = .5 * (h*h + p*p + q*q + r*r) + g * h * q; dt = 1e-3; least = 9
    for _ in range(20000):
        p -= dt / 2 * (h + g * q); r -= dt / 2 * (q + g * h); h += dt * p; q += dt * r; p -= dt / 2 * (h + g
            * q); r -= dt / 2 * (q + g * h)
        least = min(least, .5 * (h*h + p*p + q*q + r*r))
    rests = [k for k, (a, b) in out.items() if a == 0]
    return rests == ([] if bad else ["mean only"]) and all(b >= 0.25 - 1e-12 for a,
        b in out.values()) and least > 0.5 * E0

@check("k19",
    "an even growth has no idle move that runs in time everywhere (4,000 tries, five numbers), so no moment of rest; "
              "ours is off it by 0.47 now, 1e-4 in 50, 2e-8 in 100, 3e-75 in 1,000 billion years")
def k19(bad=False):
    rng = np.random.default_rng(11); eta = np.diag([-1.0, 1, 1, 1, 1])
    for _ in range(4000):
        # a move that keeps the hyperboloid (five numbers: one is left alone)
        M = rng.normal(size=(5, 5)); w = eta @ (M - M.T)
        v = np.linalg.svd(w)[2][-1]; q = v @ eta @ v
        if q > 0: X = v / math.sqrt(q)                                    # a spot of the growth where the move is nought
        else:
            # then it is a turning: never in time
            X = np.concatenate([[0.0], rng.normal(size=4)]); X[1:] /= np.linalg.norm(X[1:])
        if abs(X @ eta @ X - 1) > 1e-9 or (w @ X) @ eta @ (w @ X) < -1e-9: return False
    H = 67.4 * math.sqrt(0.685) / 977.8; f = lambda t: 1.5 * 0.315 / (0.315 + 0.685 * math.exp(3 * H * t))
    want = {0: 0.47, 50: 1.3e-4, 100: 2.5e-8, 1000: 3.2e-75 if not bad else 0.0}
    return all(abs(f(t) - v) <= 0.15 * max(f(t), v) for t, v in want.items())

@check("k20",
    "two small ones: reach as a hole x quantum width = 2 (four), r^5 w = 5/(2 pi^2) (eight); depth of our sky's light 73 to 82 l")
def k20(bad=False):
    def prod(D):
        n = D - 2; S = 2 * math.pi**((n + 1) / 2) / math.gamma((n + 1) / 2); return 16 * math.pi / (n * S)
    ok = abs(prod(4) - 2) < 1e-12 and abs(prod(8) - 5 / (2 * math.pi**2)) < 1e-12
    eta = 4.4e26; d = [math.log(eta / l) for l in (0.667e-9, 10.607e-6)]
    return ok and abs(d[0] - 82.5) < 0.5 and abs(d[1] - 72.8) < 0.5 and (d[1] * 10.607e-6 < (1e-4 if bad else 1e-3))

# ---------- what lies in our sky ----------
@check("k21",
    "the sky's sum (our 804, eq. 9; redone in eight, with both parts free along two outside ways): slope-sum of "
              "ln(clock/ruler), weighed by clock x ruler^3, = 8 pi G (weight + push along our sky) and nothing else")
def k21(bad=False):
    co = sp.symbols("t x1 x2 x3 y1 y2 y3 y4"); y1, y2 = co[4], co[5]
    N, B, C, E = [sp.Function(f)(y1, y2) for f in "NBCE"]; g = [-N**2] + [B**2] * 3 + [C**2, C**2, E**2, E**2]
    # = 8 pi G (T^x_x - T^t_t): the constant is gone
    R = ricci_diag(list(co), g); diff = R[1] / g[1] - R[0] / g[0]
    w = N * B**(2 if bad else 3) * C**2 * E**2
    return sp.simplify(diff - sum(sp.diff(w / C**2 * sp.diff(sp.log(N / B), v), v) for v in (y1, y2)) / w) == 0

@check("k22",
    "a sheet or a constant gives nought to that sum; matter at rest gives its weight, warmth 4/3 of it. A round sky "
              "could hold it only with a bend 0.47 of the critical, some hundred times and more what is measured")
def k22(bad=False):
    rho = F(1); parts = {"plane": rho - rho, "wall": rho - rho, "constant": rho - rho, "matter": rho + 0,
        "warmth": rho + rho / 3}
    need = 1.5 * (0.315 + 4 / 3 * 9e-5)
    ok = [k for k, v in parts.items() if v == 0] == ["plane", "wall", "constant"] and parts["warmth"] == F(4, 3)
    # 0.0007 +- 0.0019, two sigma
    return ok and abs(need - 0.473) < 0.002 and need / 0.0045 > (1000 if bad else 100)

@check("k23",
    "one sheet with matter at rest on it, exact in eight: the far end has to tear (bend^2 grows as z^14 without end); "
              "a hole there instead would ask weight + push below nought")
def k23(bad=False):
    z, m = sp.symbols("z m", real=True); f = 1 + m * z**7; d = lambda q: z * sp.sqrt(f) * sp.diff(q, z)
    co = [sp.symbols("t0")] + list(sp.symbols("a1:7")) + [z]; g = [-f / z**2] + [1 / z**2] * 6 + [1 / (z**2 * f)]
    # obeys his law off the sheet
    if any(sp.simplify(r / q + 7) != 0 for r, q in zip(ricci_diag(co, g), g)): return False
    N, B = sp.sqrt(f) / z, 1 / z
    K = 4 * ((d(d(N)) / N)**2 + 6 * (d(N) * d(B) / (N * B))**2 + 6 * (d(d(B)) / B)**2 + 15 * (d(B) / B)**4)
    if sp.simplify(K - 112 - 1260 * m**2 * z**14) != 0: return False
    # sheet at z = 1, both sides z > 1: weight and push from the crease
    w = (-12 * d(B) / B).subs(z, 1); p = (2 * (5 * d(B) / B + d(N) / N)).subs(z, 1); s = sp.simplify(w + p)
    return sp.simplify(s - 7 * m / sp.sqrt(1 + m)) == 0 and (s.subs(m, sp.Rational(1, 9)) < 0) == bad and s.subs(m,
        -sp.Rational(1, 9)) < 0

@check("k24",
    "638 with a little weight on our plane, small: clock over ruler runs off as r^4 down the depth, the bend it makes "
              "as r^4 too, against a shape whose own bend stays even: so its far end can't take the sum up")
def k24(bad=False):
    # weigh N B^3 sqrt(g) g^ab = W^-6 on four flat outside ways
    r = sp.symbols("r", positive=True); W = 1 + r
    slope = W**6 / r**3; e = sp.integrate(sp.expand(slope), r)
    grow = sp.limit(e / r**4, r, sp.oo); bend = sp.limit(W**2 * sp.diff(slope, r) / r**4, r, sp.oo)
    flat_out = sp.limit(sp.integrate(1 / r**3, (r, 1, r)), r, sp.oo)   # room without end instead: stays small
    return grow == sp.Rational(1, 4) and bend == 3 and (flat_out == sp.oo if bad else flat_out == sp.Rational(1, 2))

def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    for line in open(os.path.join(here, "..", "CHECK-HISLAW-916.md"), encoding="utf-8"):
        m = re.match(r"\| (?:\*\*In )?`([^`]+)`(?::\*\*)?[^|]* \| (.*) \|$", line.rstrip("\n"))
        if not m or not os.path.exists(os.path.join(here, "..", m[1])): continue
        text = " ".join(open(os.path.join(here, "..", m[1]), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").replace("⏎", " ").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


def run(bad):
    n = miss = 0; t0 = time.time()
    for name, what, f in CHECKS:
        try: r = bool(f(bad))
        except Exception as e: r = False; print("   ", name, "stopped:", type(e).__name__, e) if not bad else None
        good = (not r) if bad else r; n += 1; miss += not good
        print(("ok  " if good else "MISS"), name, "" if bad else what)
    print("%d %s, %d missed, %.1f s" % (n, "broken copies" if bad else "checks", miss, time.time() - t0)); return miss

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--words" in a:
        sys.exit(words())
    sys.exit(1 if run("--mutants" in a) else 0)
