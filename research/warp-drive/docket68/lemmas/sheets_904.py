#!/usr/bin/env python3
"""SHEETS-904: sharing by a move with our plane and the three walls in place (item 904).  Own code; no search in here.

638's shape: ds^2 = Om(y)^2 [-dt^2 + dx^2 + dy^2], Om = 1/(1 + |y1|/ell + (|y2|+|y3|+|y4|)/a).  In the depth, for
waves held
at the walls: W^2 = -d^2/dz^2 + k^2 + V, V = 15/(4 (ell+|z|)^2) - (3/ell) delta(z); between two like planes V = 0.
Share: entropy of one side, in bits.  Odds: relative entropy (bits) of the true half against exp(-2 pi sum (distance x
energy)).  Units in the sums: 1/k = 1 or the gap = 1.  --selftest: one line a check; --mutants: each check broken
once must
fail; nothing: both, and the numbers.
"""
import itertools
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import mpmath as mp
import numpy as np
import sympy as sp

MUT = None
OUT = {}
L2 = math.log(2)
HBAR, C, KB, EV = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 1.602176634e-19
LP2 = 2.612280e-70
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.1e-16)
NBITS = 2.5e28
AW = ((9e-27, 3e-26), (2e-25, 8e-25))


def m(x):
    return MUT == x


# ---------------------------------------------------------------- tools
def chain(n, h, k, f):
    """W^2 on n sites; f: the held wave's shape on n + 2 sites, None for a level depth"""
    V = np.zeros(n) if f is None else (f[2:] + f[:-2] - 2 * f[1:-1]) / f[1:-1] / h**2
    o = np.ones(n - 1) / h**2
    return np.diag(2 / h**2 + V + k * k) - np.diag(o, 1) - np.diag(o, -1), V


def xp(A):
    w, U = np.linalg.eigh(A)
    o = np.sqrt(np.clip(w, 1e-14, None))
    return (U / o) @ U.T / 2, (U * o) @ U.T / 2


def share(X, P):
    L = np.linalg.cholesky(X)
    nu = np.sqrt(np.clip(np.linalg.eigvalsh(L.T @ P @ L), 0.25, None))
    a, b = nu + 0.5, np.where(nu - 0.5 > 1e-15, nu - 0.5, 1e-300)
    return float(np.sum(a * np.log(a) - b * np.log(b))) / L2


def odds(X, P, N, M):
    """bits by which the true state differs from exp(-(p N p + q M q)/2)"""
    r = np.sqrt(N)
    e = np.sqrt(np.clip(np.linalg.eigvalsh((r[:, None] * M) * r), 1e-30, None))
    lnz = -np.sum(e / 2 + np.log1p(-np.exp(-e)))
    return float(0.5 * np.sum(N * np.diag(P)) + 0.5 * np.sum(M * X) + lnz) / L2 - share(X, P)


def boost(n, h, pot, turn=2 * math.pi):
    N = turn * h * (np.arange(n) + 0.5)
    l = turn * h * np.arange(0, n + 1) / h**2
    return N, np.diag(l[:-1] + l[1:] + N * pot) - np.diag(l[1:-1], 1) - np.diag(l[1:-1], -1)


def shape(z, ell, d=None):
    e = np.abs(z) if d is None else np.maximum(0, np.maximum(-z, z - d))
    return (1 + e / ell) ** -1.5


_LEVEL = {}


def cut(k, ell, z0, d=None, steps=20, box=13, turn=2 * math.pi):
    """(share, share of a level depth, odds over the level lattice's own) of all deeper than z0"""
    h, n = 1 / k / steps, int(box * steps)
    z = z0 + h * (np.arange(-n - 1, n + 1) + 0.5)
    r = []
    for f in (shape(z, ell, d), None):
        if f is None and (steps, box) in _LEVEL:
            r.append(_LEVEL[steps, box])
            continue
        A, V = chain(2 * n, h, k, f)
        X, P = xp(A)
        R = slice(n, None)
        N, M = boost(n, h, V[R] + k * k, turn if f is not None else 2 * math.pi)
        r.append((share(X[R, R], P[R, R]), odds(X[R, R], P[R, R], N, M)))
        if f is None:
            _LEVEL[steps, box] = r[-1]
    return r[0][0], r[1][0], r[0][1] - r[1][1]


def mfun(A, p):
    E, U = mp.eigsy(A)
    return U * mp.diag([e**p for e in E]) * U.T


def rule(X, P):
    """the true rule exp(-(p N p + q M q)/2) of a half, from its places' and pushes' spreads: steps, N, M"""
    L = mp.cholesky(X)
    E, U = mp.eigsy(L.T * P * L)
    nu = [mp.sqrt(e) for e in E]
    eps = [mp.log((v + 0.5) / (v - 0.5)) for v in nu]
    T = L * U * mp.diag([1 / mp.sqrt(v) for v in nu])
    Ti = mp.inverse(T)
    return eps, T * mp.diag(eps) * T.T, Ti.T * mp.diag(eps) * Ti


def rank(rows):
    return sp.Matrix(rows).rank()


# ---------------------------------------------------------------- 1. a cut through our own sky
def s1():
    """z3: the shadow.  In Om^2 [our sky] + [outside], outside never below nought, what light or anything
    slower can join has
    shadows on our sky that light can join too: x^2 <= t^2.  Any sheets, at rest or growing.  So a field at a depth is a
    field of our sky with a name-tag"""
    import z3
    t, x, h, f = z3.Reals("t x h f")
    s = z3.Solver()
    clock = f if m("s1") else 1                      # broken: clocks and metres not shrunk alike (two light cones)
    s.add(-clock * t * t + x * x + h <= 0, h >= 0, f >= 1, x * x > t * t)
    return s.check() == z3.unsat


def s2():
    """exact: weights.  Gravity's waves: V = (lap Om^3)/Om^3 = 12|k|^2/U^2 in eight, 15/(4 (ell+z)^2) in five,
    so W^2 - k^2 is a
    square and no weight is below nought.  The separate field of 649 (M^2 = -2.69/ell^2): lowest weight nought or
    more if and
    only if b >= 2 - sqrt(4 - 2.69) = 0.855; it has 2.48"""
    y = sp.symbols("y1:5", positive=True)
    k = sp.symbols("k1:5", positive=True)
    U = 1 + sum(a * b for a, b in zip(k, y))
    one = sp.simplify(sum(sp.diff(U**-3, v, 2) for v in y) * U**3 - 12 * sum(a * a for a in k) / U**2) == 0
    z, l = sp.symbols("z l", positive=True)
    two = sp.simplify(sp.diff((1 + z / l) ** sp.Rational(-3, 2), z, 2) * (1 + z / l) ** sp.Rational(3, 2)
                      - sp.Rational(15, 4) / (l + z) ** 2) == 0
    nu = mp.sqrt(4 - mp.mpf("2.69"))
    slope = lambda q: 2 - nu - q * mp.besselk(nu - 1, q) / mp.besselk(nu, q)
    tops = [slope(mp.mpf(q)) for q in ("1e-6", "1e-3", "0.1", "1", "10")]
    b = mp.mpf("2.48") if not m("s2") else mp.mpf("0.5")
    OUT["least b"] = float(2 - nu)
    return one and two and all(a > c for a, c in zip(tops, tops[1:])) and abs(tops[0] - (2 - nu)) < 1e-4 and \
        all(v < b for v in tops)


def algebra(n):
    """the turns of two and n (n + 2 letters, two of them time-like): list of matrices"""
    eta = [-1, -1] + [1] * n
    out = []
    for i, j in itertools.combinations(range(n + 2), 2):
        A = sp.zeros(n + 2)
        A[i, j], A[j, i] = eta[j], -eta[i]
        out.append(A)
    return out


def leave_sky_alone(n):
    """moves of a flat room of n directions with a scale-free field (turns of two and n) that leave our sky's
    three shifts and
    three turns alone.  Letters: 0 and 1 time-like, 2..; light-like pair (1, n+1) makes the shifts: P_i = e_i ^ (e_1
    + e_{n+1})"""
    alg = algebra(n)
    eta = [-1, -1] + [1] * n
    def wedge(u, v):
        A = sp.zeros(n + 2)
        for i in range(n + 2):
            for j in range(n + 2):
                A[i, j] = (u[i] * v[j] - v[i] * u[j]) * eta[j]
        return A
    e = lambda i: [int(i == j) for j in range(n + 2)]
    nul = [a + b for a, b in zip(e(1), e(n + 1))]
    sky = [wedge(e(i), nul) for i in (2, 3, 4)] + [wedge(e(i), e(j)) for i, j in ((2, 3), (2, 4), (3, 4))]
    if m("s3"):
        sky = sky[3:]                                 # broken: only the three turns kept, no shifts
    rows = []
    for S in sky:
        cs = [A * S - S * A for A in alg]
        for i in range(n + 2):
            for j in range(n + 2):
                r = [c[i, j] for c in cs]
                if any(r):
                    rows.append(r)
    free = len(alg) - rank(rows)
    B = wedge(e(0), e(5)) if n >= 5 else None        # time with the depth
    ok = B is not None and all(B * S == S * B for S in sky)
    return free, ok


def s3():
    """exact: a rule that is a move, for a cut between whole skies, must leave our sky's six moves alone (the
    half and the
    still state are the same under them).  Three walls' fifteen: only the clock does.  A level depth and a field that
    feels
    no length, or any field in a level strip: three do, and time-with-depth is among them"""
    a, _ = leave_sky_alone(4)
    b, boosted = leave_sky_alone(5)
    return (a, b, boosted) == (1, 3, True)


def s4():
    """exact: a growing sky.  In five: V = 9/4 + 15/(4 sinh^2) (in our growth's units): held wave of weight
    nought, all others
    over 3/2.  In eight: four sheets that push a little harder have arrows with one time-like mix; what is left for
    our moves
    is one and four letters: ten turns of that kind, whatever the walls"""
    z = sp.symbols("z", positive=True)
    p = sp.Rational(3, 2)
    five = sp.simplify(sp.diff(sp.sinh(z) ** -p, z, 2) * sp.sinh(z) ** p - sp.Rational(9, 4)
                       - sp.Rational(15, 4) / sp.sinh(z) ** 2) == 0
    # arrows N_i.N_j = delta_ij - k_i k_j (L = 1): one time-like mix if and only if |k| > 1
    k = [sp.Rational(1, 7), sp.Rational(4, 7), sp.Rational(4, 7), sp.Rational(4, 7) + (sp.Rational(1, 50) if not
        m("s4") else
                                                                                    -sp.Rational(1, 50))]
    G = sp.Matrix(4, 4, lambda i, j: int(i == j) - k[i] * k[j])
    minus = sum(1 for v in np.linalg.eigvalsh(np.array(G.tolist(), float)) if v < 0)
    left = (2 - minus, 7 - (4 - minus))               # time-like, space-like letters left
    H = 67.4e3 / 3.0857e22 * math.sqrt(0.69)
    OUT["growing sky: horizon m, warmth K, bits"] = (C / H, HBAR * H / (2 * math.pi * KB),
                                                     4 * math.pi * (C / H) ** 2 / (4 * LP2 * L2))
    return five and left == (1, 4) and sum(left) * (sum(left) - 1) // 2 == 10


def s5():
    """computed: numbers.  Warmth at 1 m; N of the hole from its radius (five directions); a patch of the cut
    between our plane
    and n's, as wide as the hole, counts 2/(3 pi) of N on the rule of one nat to four least areas"""
    T = HBAR * C / (2 * math.pi * KB)
    n = [2 * math.pi**2 * r**3 / (4 * LP2 * l * L2) for r, l in zip(RH, ELL)]
    ratio = (4 / 3 * math.pi) / (2 * math.pi**2)
    OUT["K m; N; patch/N"] = (T, n, ratio)
    return abs(T / 3.644e-4 - 1) < 1e-3 and all(abs(x / NBITS - 1) < 0.08 for x in n) and \
        abs(ratio - (2 / (3 * math.pi) if not m("s5") else 1 / math.pi)) < 1e-12


# ---------------------------------------------------------------- 4. the cut between our plane and n's
def s6():
    """exact: carry the wave law along by the boost: what is left over is t V'(z).  So the rule can be the
    boost only where the
    depth is level; gravity's isn't, anywhere off the planes: never exactly the boost"""
    t, z, k = sp.symbols("t z k")
    V, w = sp.Function("V")(z), sp.Function("w")(t, z)
    law = lambda g: -sp.diff(g, t, 2) + sp.diff(g, z, 2) - (V + k**2) * g
    B = lambda g: z * sp.diff(g, t) + t * sp.diff(g, z)
    left = sp.simplify(B(law(w)) - law(B(w)))
    want = -t * sp.diff(V, z) * w if not m("s6") else 0
    return sp.simplify(left - want) == 0


def random_mirror(n, seed, even=True):
    rng = np.random.default_rng(seed)
    v = [mp.mpf(float(x)) for x in rng.uniform(-0.15, 0.6, 2 * n)]
    A = mp.zeros(2 * n)
    for i in range(2 * n):
        A[i, i] = mp.mpf("2.2") + (v[i] if (not even or i >= n) else v[2 * n - 1 - i])
        if i:
            A[i, i - 1] = A[i - 1, i] = -1
    return A


def s7():
    """by hand, tried in 60 digits: a cut halfway in a shape that is its own mirror image.  Let F, G be the
    half's own law with a
    free and with a fixed end at the cut.  Then the rule's steps e are given by tanh^2(e/4) = G^-1/2 F^1/2, whatever the
    shape.  Six random shapes"""
    mp.mp.dps, ok, n = 60, True, 6
    for seed in range(6):
        A = random_mirror(n, seed, even=not m("s7"))
        X, P = mfun(A, mp.mpf(-0.5)) / 2, mfun(A, mp.mpf(0.5)) / 2
        R = lambda Q: mp.matrix(n, n) + Q[n:2 * n, n:2 * n]
        eps, _, _ = rule(R(X), R(P))
        half = R(A)
        c = mp.zeros(n)
        c[0, 0] = 1
        G4 = mfun(half + c, mp.mpf(-0.25))
        g = mp.eigsy(G4 * mfun(half - c, mp.mpf(0.5)) * G4, eigvals_only=True)
        a = sorted(4 * mp.atanh(mp.sqrt(x)) for x in g)
        ok = ok and max(abs(x / y - 1) for x, y in zip(a, sorted(eps))) < mp.mpf("1e-20")
    mp.mp.dps = 15
    return bool(ok)


def s8():
    """the same: the sharing's own mirror is the shape's mirror with time turned.  Places across the cut, laid
    over by the
    mirror, are a square (never below nought) and just (C^2 - 1/4)^1/2 C^-1 X; pushes the same with a minus"""
    mp.mp.dps, ok, n = 60, True, 5
    for seed in range(5):
        A = random_mirror(n, seed, even=not m("s8"))
        X, P = mfun(A, mp.mpf(-0.5)) / 2, mfun(A, mp.mpf(0.5)) / 2
        XR, PR = mp.matrix(X[n:2 * n, n:2 * n]), mp.matrix(P[n:2 * n, n:2 * n])
        cross = mp.matrix(n, n)
        push = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                cross[i, j], push[i, j] = X[n + i, n - 1 - j], P[n + i, n - 1 - j]
        L = mp.cholesky(XR)
        E, U = mp.eigsy(L.T * PR * L)
        T = L * U
        want = T * mp.diag([mp.sqrt(1 - 1 / (4 * e)) for e in E]) * T.T
        sym = max(abs(cross[i, j] - cross[j, i]) for i in range(n) for j in range(n))
        dif = max(abs(cross[i, j] - want[i, j]) for i in range(n) for j in range(n))
        ok = ok and sym < 1e-30 and dif < 1e-20 and min(mp.eigsy((push + push.T) / 2, eigvals_only=True)[i] for i in
                                                        range(n)) < 0 < -max(mp.eigsy((push + push.T) / 2,
                                                                                      eigvals_only=True)) + mp.mpf("1e-30")
    mp.mp.dps = 15
    return bool(ok)


def s9():
    """by hand, tried on a grid: the hold between.  (1 - 3/(2 k ell)) W0^2 <= W^2 <= (1 + 15/(4 k^2 ell^2))
    W0^2, W0 the level
    depth, ruled exactly by the boost.  Reason: psi(0)^2 <= |psi| |psi'| <= (|psi'|^2 + k^2 |psi|^2)/2k.  One plane or two"""
    ok = True
    for kl in (4.0, 10.0, 100.0):
        for d in (None, 0.7):
            h, n = 0.05, 280
            z = h * (np.arange(-n - 1, n + 1) + 0.5) + (0.35 if d else 0)
            A, _ = chain(2 * n, h, 1.0, shape(z, kl, d))
            A0, _ = chain(2 * n, h, 1.0, None)
            Li = np.linalg.inv(np.linalg.cholesky(A0))
            w = np.linalg.eigvalsh(Li @ A @ Li.T)
            lo = 1.5 / kl if not m("s9") else 0.5 / kl
            ok = ok and w[0] >= 1 - lo and w[-1] <= 1 + 15 / 4 / kl**2 + 1e-9
            if d is None:
                OUT.setdefault("least of W^2/W0^2, against the bound", []).append((kl, float(w[0]), 1 - 1.5 / kl))
    OUT["share of the law off the boost's, waves of the hole's radius"] = [1.5 * r / l for r, l in zip(RH, ELL)]
    return ok


def s10():
    """by hand to second order, tried on a grid: the whole depth's still state against the level one:
    -ln(overlap^2) = 9/(16 pi^2
    (k ell)^2); no reading of a half can do better"""
    kl, h, n, r = 60.0, 0.05, 300, []
    for hh in (0.08, 0.04):
        n = int(11 / hh)
        z = hh * (np.arange(-n - 1, n + 1) + 0.5)
        A, _ = chain(2 * n, hh, 1.0, shape(z, kl))
        A0, _ = chain(2 * n, hh, 1.0, None)
        W, W0 = (2 * xp(B)[1] for B in (A, A0))
        ld = lambda Q: np.linalg.slogdet(Q)[1]
        r.append((ld((W + W0) / 2) - 0.5 * ld(W) - 0.5 * ld(W0)) * kl**2)
    want = 9 / (16 * math.pi**2) * (1 if not m("s10") else 2)
    OUT["-ln overlap x (k ell)^2, grid; by hand"] = (r, want)
    lo = [math.sqrt(want) / (l / q) for q, l in zip(RH, ELL)]
    OUT["at most by so much can any one reading tell, waves of the hole's radius"] = lo
    return abs(r[1] / want - 1) < 0.12


def s11():
    """computed: share and odds of the cut at our plane (planes together), wave by wave"""
    tab, ok = [], True
    for kl in (100, 30, 10, 3, 1, 0.3, 0.1):
        s, s0, D = cut(1.0, kl, 0.0, turn=2 * math.pi if not m("s11") else 5.5)
        tab.append((kl, s - s0, s, D))
    OUT["planes together: k ell; share over level; share on this grid; odds"] = tab
    d = [t[3] for t in tab]
    ok = all(a < b for a, b in zip(d, d[1:])) and d[0] < 3e-5 and 0.1 < d[4] < 0.3 and d[6] > 2
    return ok and abs(d[1] / d[2] - 1 / 9) < 0.03


def s12():
    """computed: deeper cuts: the odds against the boost by distance u = k z0 off our plane"""
    tab = {kl: [cut(1.0, kl, u)[2] for u in (0.1, 0.5, 1, 2)] for kl in (10, 1, 0.1)}
    OUT["odds at k z0 = 0.1, 0.5, 1, 2"] = tab
    lim = 0.01 if not m("s12") else 1e-4
    return all(v[3] < lim and v[0] > v[1] for v in tab.values())


def s13():
    """computed: planes a gap d apart, cut halfway, all of gravity's five kinds and all waves together: odds =
    5 V I/(2 pi^2 d
    ell^2): one bit under a volume of our sky of some 60 d ell^2"""
    xs = np.array([0.3, 0.5, 0.75, 1, 1.4, 2, 3, 4])
    v = np.array([cut(x, 60.0, 0.5, d=1.0, steps=max(20, int(20 / x)), box=13 if x > 0.7 else 8)[2] * 3600 for x in xs])
    if m("s13"):
        v = v / xs**2
    y = np.r_[0.16, v * xs**2, 0.0]
    I = np.trapezoid(y, np.r_[0, xs, 7.0])
    unit = 2 * math.pi**2 / 5 / I
    dd = [1.2 * r for r in RH]
    OUT["one bit under a volume (d ell^2); its side, m; under the hole, bits"] = (
        unit, [(unit * d * l * l) ** (1 / 3) for d, l in zip(dd, ELL)],
        [4 / 3 * math.pi * r**3 / (unit * d * l * l) for r, d, l in zip(RH, dd, ELL)])
    return 40 < unit < 80


def s14():
    """computed: what all on our side of our plane shares with all beyond n's plane: 1.34e-3 nats a kind per
    volume/d^3 (print's
    number, recalled: 1.31e-3).  Under the hole's width, and how wide a patch shares N"""
    xs, v = np.array([0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1, 1.4, 2, 3, 4, 5.5]), []
    for x in xs:
        n, h = 16, 1 / 16
        mm = min(int(9 / min(x, 1) * n), 500)
        A, _ = chain(2 * mm + n, h, x, None)
        X, P = xp(A)
        a, b, c = slice(0, mm), slice(mm, mm + n), slice(mm + n, None)
        v.append((share(X[a, a], P[a, a]) + share(X[c, c], P[c, c]) - share(X[b, b], P[b, b])) * L2)
    kap = np.trapezoid(np.r_[0, xs**2 * np.array(v)], np.r_[0, xs]) / (2 * math.pi**2)
    bits = 5 * kap / L2
    OUT["kappa; bits under the hole at gaps 1.2, 2, 8.4 r; side for N at 1.2 r, m"] = (
        kap, [bits * 4 / 3 * math.pi / g**3 for g in (1.2, 2, 8.4)], [(NBITS / bits) ** (1 / 3) * 1.2 * r for r in RH])
    return abs(kap / (1.31e-3 if not m("s14") else 2.62e-3) - 1) < 0.06


def s15():
    """recalled theorem, tried in 120 digits: cuts one inside the other are in order: the rule of the wider
    part less that of the
    narrower, on what lies in both, is never below nought.  Four random depths"""
    mp.mp.dps, ok, n = 120, True, 16
    for seed in range(4):
        A = random_mirror(n // 2, seed, even=False)
        X, P = mfun(A, mp.mpf(-0.5)) / 2, mfun(A, mp.mpf(0.5)) / 2
        got = []
        for a in ((8, 10) if not m("s15") else (10, 8)):
            got.append((a, *rule(mp.matrix(X[a:n, a:n]), mp.matrix(P[a:n, a:n]))[1:]))
        (a, Na, Ma), (b, Nb, Mb) = got
        s = max(a, b)
        for Q, R in ((Na, Nb), (Ma, Mb)):
            q, r = Q[s - a:n - a, s - a:n - a], R[s - b:n - b, s - b:n - b]
            ok = ok and min(mp.eigsy(q - r, eigvals_only=True)) > -mp.mpf("1e-20")
    mp.mp.dps = 15
    return bool(ok)


def s16():
    """by hand, with one number computed: with all three walls in, gravity's law parts into waves even across
    the walls (the five
    of the theorem's bulk) and the rest, but for c a/ell, c = 6/sqrt(least) some 3"""
    import scipy.sparse as ssp
    from scipy.optimize import brentq
    from scipy.sparse.linalg import splu
    res = []
    for n, T in ((10, 5.0), (16, 6.0)):
        x, xe = np.expm1((np.arange(n) + 0.5) * T / n), np.expm1(np.arange(n + 1) * T / n)
        dx = np.diff(xe)
        g = np.array(np.meshgrid(x, x, x, indexing="ij"))
        vol = dx[:, None, None] * dx[None, :, None] * dx[None, None, :]
        U = 1 + g.sum(0)
        B, w6 = (U**-8 * vol).ravel(), (U**-6 * vol).ravel()
        idx = np.arange(n**3).reshape(n, n, n)
        K = ssp.csr_matrix((n**3, n**3))
        for ax in range(3):
            sh = [1, 1, 1]
            sh[ax] = n - 1
            sd = [1, 1, 1]
            sd[ax] = n
            a, b = np.take(idx, range(n - 1), ax).ravel(), np.take(idx, range(1, n), ax).ravel()
            Uf = np.take(U - g[ax], range(n - 1), ax) + xe[1:-1].reshape(sh)
            c = (Uf**-6 * np.take(vol / dx.reshape(sd), range(n - 1), ax) / np.diff(x).reshape(sh)).ravel()
            K = K + ssp.csr_matrix((np.r_[-c, -c, c, c], (np.r_[a, b, a, b], np.r_[b, a, a, b])), shape=K.shape)
        f = lambda s: w6 @ splu((K - s * ssp.diags(B)).tocsc()).solve(w6)
        res.append((T / n, brentq(f, 0.05, 11, xtol=1e-3)))
    (h1, l1), (h2, l2) = res
    least = l2 - (l1 - l2) / (h1 - h2) * h2
    c = 6 / math.sqrt(least) if not m("s16") else 6 / least**2
    OUT["walls: least; c; c a/ell"] = (least, c, [(c * a[0] / l, c * a[1] / l) for a, l in zip(AW, ELL)])
    return 2.5 < c < 4


def s17():
    """exact counts: waves down the depth in eight: 20 = 5 (ours by ours) + 9 (ours by wall) + 5 (wall by wall)
    + 1; held at the
    walls: just the five.  The face of a cut across the depth holds six sizes, ours 3 and walls' 3; no other of the 36 moves its
    size at first order"""
    n, w = 3, 3
    kinds = (n * (n + 1) // 2 - 1, n * w, w * (w + 1) // 2 - 1, 1)
    h = sp.symbols("h0:36")
    g = sp.zeros(8)
    names = list(itertools.combinations_with_replacement(range(8), 2))   # 0 time, 1-3 ours, 4 depth, 5-7 walls
    for s, (i, j) in zip(h, names):
        g[i, j] = g[j, i] = s
    face = (1, 2, 3, 5, 6, 7)
    e = sp.symbols("e")
    F = sp.eye(6) + e * g.extract(face, face)
    d1 = sp.diff(F.det(method="berkowitz"), e).subs(e, 0) / 2
    felt = [names[i] for i, s in enumerate(h) if sp.diff(d1, s) != 0]
    want = [(i, i) for i in face]
    if m("s17"):
        want.append((0, 0))
    return kinds == (5, 9, 5, 1) and sum(kinds) == 8 * 5 // 2 and felt == want


def s18():
    """computed: the hand of 884, loose, 1.3 keV: what bends its rule at waves as long as the hole: its weight
    times the bend,
    and its tie to a neutrino of 0.05 eV, one length of 0.1 m"""
    lam = HBAR * C / (1300 * EV)
    tie = HBAR * C / (0.05**2 / 1300 * EV)
    OUT["hand: reach; tie's length; weight x bend; tie at the hole; share left in weight"] = (
        lam, tie, [r / lam * r / l for r, l in zip(RH, ELL)], [r / tie for r in RH], [r / lam for r in RH])
    return abs(tie / 0.1026 - 1) < 0.01 and all(r / l * r / lam < 1e-15 for r, l in zip(RH, ELL)) != m("s18")


# ---------------------------------------------------------------- 5. balls on our plane
def ball(x, n=20, J=8, l=0, box=3, na=400, turn=1.0):
    """x = ball's radius/ell: (share, odds) of the half ball round a spot of our plane, for waves with turning
    l about it"""
    h, mm = 1 / n, int(box * n)
    rho = h * (np.arange(mm) + 0.5)
    al, da = (np.arange(na) + 0.5) * math.pi / 2 / na, math.pi / 2 / na
    K = np.diag(2 / da**2 + l * (l + 1) / np.cos(al) ** 2) - np.diag(np.ones(na - 1) / da**2, 1) - np.diag(
        np.ones(na - 1) / da**2, -1)
    K[0, 0] -= 1 / da**2
    if l == 0:
        K[-1, -1] += 1 / da**2
    w, U = np.linalg.eigh(K)
    mu2, c = w[:J], U[:, :J].T / math.sqrt(da)
    A, ix, pot = np.zeros((mm * J, mm * J)), (lambda i: slice(i * J, (i + 1) * J)), []
    for i in range(mm):
        v = np.diag((mu2 - 0.25) / rho[i] ** 2)
        if x > 0:
            v = v + (c * (15 / 4 * x * x / (1 + x * rho[i] * np.sin(al)) ** 2)) @ c.T * da - 1.5 * x * np.outer(
                c[:, 0], c[:, 0]) / rho[i]
        pot.append(v)
        A[ix(i), ix(i)] = v + np.eye(J) * 2 / h**2
        if i:
            A[ix(i), ix(i - 1)] = A[ix(i - 1), ix(i)] = -np.eye(J) / h**2
    X, P = xp(A)
    a = n * J
    be = lambda r: math.pi * (1 - r * r) * turn
    N, M = np.repeat(be(rho[:n]), J), np.zeros((a, a))
    for i in range(n):
        M[ix(i), ix(i)] = be(rho[i]) * pot[i] + np.eye(J) * (be(i * h) + be((i + 1) * h)) / h**2
        if i:
            M[ix(i), ix(i - 1)] = M[ix(i - 1), ix(i)] = -np.eye(J) * be(i * h) / h**2
    return share(X[:a, :a], P[:a, :a]), odds(X[:a, :a], P[:a, :a], N, M)


def s19():
    """computed: cuts round a ball on our plane, one stand-in wave a kind: the ball's own boost holds for balls
    far smaller and far
    larger than ell; worst at 3 to 5 ell, 0.012 bits of some 4 (no turning), 0.001 (gravity's least turning, 2)"""
    tab = {}
    for l in (0, 2):
        s0, d0 = ball(0, l=l, J=10, n=26)
        tab[l] = [(x, *ball(x, l=l, J=10, n=26, turn=1.0 if not m("s19") else 0.8)) for x in (0.1, 1, 3, 5, 10, 30)]
        tab[l] = [(x, s, d - d0) for x, s, d in tab[l]]
    OUT["ball: radius/ell, share, odds; turning 0 and 2"] = tab
    return max(t[2] for t in tab[0]) < 0.02 and max(t[2] for t in
        tab[2]) < 0.003 and tab[0][2][2] > 5 * tab[0][1][2] and \
        tab[0][5][2] < 0.002


def s20():
    """computed in 160 digits: the rule's local strength over the boost's, at the mirror place, by distance
    from the cut (1/k = 1)"""
    mp.mp.dps, n, h, tab = 160, 18, mp.mpf("0.25"), {}
    for kl in (100, 1, 0.1):
        f = [(1 + h * (i + mp.mpf("0.5")) / kl) ** mp.mpf("-1.5") for i in range(n + 1)]
        A = mp.zeros(n)
        for i in range(n):
            A[i, i] = ((f[i - 1] if i else f[0]) + f[i + 1]) / f[i] / h**2 + 1
            if i:
                A[i, i - 1] = A[i - 1, i] = -1 / h**2
        c = mp.zeros(n)
        c[0, 0] = 1 / h**2
        q = mp.mpf("0.5")
        X = (mfun(A - c, -q) + mfun(A + c, -q)) / 4
        P = (mfun(A - c, q) + mfun(A + c, q)) / 4
        eps, N, _ = rule(X, P)
        turn = 2 * mp.pi if not m("s20") else mp.pi
        tab[kl] = ([float(mp.fsum(N[i, j] for j in range(n)) / (turn * h * (i + q))) for i in (0, 1, 3, 7, 10)],
                   [float(e) for e in sorted(eps)[:3]])
    mp.mp.dps = 15
    OUT["local strength at 0.1, 0.4, 0.9, 1.9, 2.6 over the boost's; first steps"] = tab
    return all(abs(v - 1) < 0.01 for v in tab[100][0]) and all(0.7 < v < 1.02 for v in tab[1][0]) and \
        tab[0.1][1][0] < tab[1][1][0] < tab[100][1][0]


def hand(k, Mw, ell, steps=20, box=12, turn=2 * math.pi):
    """the half-turn field of five, wave k, weight Mw/(1 + depth/ell) (ell None: level): share, odds of the cut
    at our plane"""
    h = 1 / math.hypot(k, Mw) / steps
    n = int(box * steps)
    q = math.sqrt(1 / h**2 + k * k / 4)
    N = 4 * n
    H, pos = np.zeros((N, N)), (np.arange(N) - 2 * n + 0.5) * h / 2
    for i in range(N - 1):
        H[i, i + 1] = H[i + 1, i] = q + k / 2 if i % 2 == 0 else k / 2 - q
    H += np.diag((Mw + 0 * pos if ell is None else Mw / (1 + np.abs(pos) / ell)) * (-1.0) ** np.arange(N))
    w, U = np.linalg.eigh(H)
    U, R = U[:, w < 0], slice(2 * n, N)
    CC, p, K = U[R] @ U[R].T, pos[R], turn * H[R, R]
    for i in range(2 * n):
        K[i, i] *= p[i]
        if i:
            K[i, i - 1] *= (p[i] + p[i - 1]) / 2
            K[i - 1, i] = K[i, i - 1]
    nu = np.clip(np.linalg.eigvalsh(CC), 1e-15, 1 - 1e-15)
    s = -float(np.sum(nu * np.log(nu) + (1 - nu) * np.log(1 - nu)))
    e = np.linalg.eigvalsh(K)
    return s / L2, (float(np.sum(CC * K)) + float(np.sum(np.logaddexp(0, -e))) - s) / L2


def s21():
    """computed: the half-turn field of five at our plane.  Weightless: the boost.  With the weight of our own
    neutrinos' loose hand,
    1.3 keV, 4.4 of the smallest ell's bend: the share ends at its reach, the rule stays near a boost for every wave"""
    a = 4.4 if not m("s21") else 0.3
    tab = []
    for k in (0.03, 1, 3):
        x, y = hand(k, a, 1.0), hand(k, a, None)
        tab.append((k, x[0] - y[0], x[1] - y[1]))
    OUT["hand, weight x ell = 4.4: k ell, share over level, odds"] = tab
    f = hand(1.0, 0.0, None)
    OUT["hand, weightless, level lattice's own odds"] = f
    return max(t[2] for t in tab) < 0.012 and f[1] < 1e-3


def s22():
    """computed: gravity's kinds with one turning about the wave: V = 3/(4 (ell+z)^2) + (3/ell) delta (the
    partner law, deduced);
    W0^2 <= W^2 <= (1 + 3/(2 k ell) + 3/(4 k^2 ell^2)) W0^2; odds against a boost"""
    tab, h, n = [], 0.05, 260
    z = h * (np.arange(-n, n) + 0.5)
    A0, _ = chain(2 * n, h, 1.0, None)
    X0, P0 = xp(A0)
    R, ok = slice(n, None), True
    N, M = boost(n, h, np.ones(n))
    d0, s0 = odds(X0[R, R], P0[R, R], N, M), share(X0[R, R], P0[R, R])
    Li = np.linalg.inv(np.linalg.cholesky(A0))
    for kl in (100.0, 10.0, 3.0, 1.0, 0.3, 0.1):
        V = 0.75 / (kl + np.abs(z)) ** 2
        V[n - 1] += 1.5 / kl / h
        V[n] += 1.5 / kl / h
        A = A0 + np.diag(V)
        w = np.linalg.eigvalsh(Li @ A @ Li.T)
        top = 1.5 / kl + 0.75 / kl**2
        ok = ok and w[0] > 1 - 1e-9 and w[-1] < 1 + (top if not m("s22") else top / 4)
        X, P = xp(A)
        N, M = boost(n, h, V[R] + 1.0)
        tab.append((kl, share(X[R, R], P[R, R]) - s0, odds(X[R, R], P[R, R], N, M) - d0))
    OUT["gravity, turning 1: k ell, share over level, odds"] = tab
    return ok and max(t[2] for t in tab) < 0.08


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def run(which):
    global MUT
    bad = 0
    for f in CHECKS:
        t0 = time.time()
        if which == "self":
            MUT = None
            ok = f()
            print(("ok  " if ok else "FAIL"), f.__name__, "%.1fs" % (time.time() - t0), " "
                "".join(f.__doc__.split())[:150])
        else:
            MUT = f.__name__
            _LEVEL.clear()
            ok = not f()
            print(("caught " if ok else "MISSED "), f.__name__, "%.1fs" % (time.time() - t0))
        bad += not ok
        sys.stdout.flush()
    MUT = None
    print(which, len(CHECKS) - bad, "of", len(CHECKS))
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    bad = 0
    if "--mutants" not in a:
        bad += run("self")
        if "--selftest" not in a:
            for k, v in OUT.items():
                print("*", k, ":", v)
    if "--selftest" not in a and "--numbers" not in a:
        bad += run("mutants")
    sys.exit(bool(bad))
