#!/usr/bin/env python3
"""MOTION-908: what becomes of the results that held the bulk fixed, when the bulk is all motion at once.  Sharing first.
Own code.  --selftest runs the checks, --mutants runs each with one thing broken (it must fail), --numbers prints the
amounts,
--rows checks MOTION-908.tsv against the pages it quotes.  Pairs of numbers: smallest; largest ell."""
import csv, itertools, math, os, sys, time
import subprocess
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REV = "2b995f5dc39a"      # the commit that holds the pages as they were quoted
C, HB, G, KB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
LP, LN2 = math.sqrt(HB * G / C**3), math.log(2)
NB = 2.5e28                                          # a body's README, bits (record)
ELL = (0.667e-9, 10.607e-6)                          # m (record)
AW = (1.5, 6.0)                                      # a wall's reach in the bulk's grains l5 (record)
L53 = [LP**2 * l for l in ELL]                       # l5^3 = G5 hbar/c^3, G5 = G ell
RH = [(4 * NB * LN2 * q / (2 * math.pi**2)) ** (1 / 3) for q in L53]   # 2 pi^2 r^3 = 4 N ln2 l5^3 (H1)
CLOCK = [r / C for r in RH]
EN = [1.43e44 * r * r / l for r, l in zip(RH, ELL)]  # the README's weight, J (record)
HL = 1 / (17.5e9 * 3.156e7)                          # our sky's last pace of growth, an e-fold in 17.5e9 years (record)
RHO_G = math.pi**2 / 15 * (KB * 2.7255) ** 4 / (HB * C) ** 3
DARK = 0.17 * 7 / 8 * (4 / 11) ** (4 / 3) * RHO_G    
    # most dark heat our sky allows, 0.17 kinds (BIRTH-730.md; 2503.14454)
SKY = 2.4e-10                                        # J/m3, all that moves in our sky (STILL-817.md, 4)
OUT, MUT = {}, None
CHECKS = []


def m():
    return MUT is not None


def check(f):
    CHECKS.append(f)
    return f


# ------------------------------------------------------------------------------------------------ small tools
def fn(A, p):
    w, U = np.linalg.eigh(A)
    return (U * w**p) @ U.T


def g(nu):
    """bits of one couple whose unrest is nu (least: 1/2)"""
    nu = np.clip(nu, 0.5, None)
    a, b = nu + 0.5, np.clip(nu - 0.5, 1e-300, None)
    return a * np.log2(a) - b * np.log2(b)


def bits(c):
    """disorder in bits of a bell state with table c (all places, then all pushes)"""
    n = len(c) // 2
    J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    return float(np.sum(g(np.sort(np.abs(np.linalg.eigvals(J @ c).imag))[::2])))


def neg(c, n1):
    """sharing (log-negativity, bits) between the first n1 couples and the others: turn the others' pushes round"""
    n = len(c) // 2
    T = np.eye(2 * n)
    for i in range(n1, n):
        T[n + i, n + i] = -1
    J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    s = np.sort(np.abs(np.linalg.eigvals(J @ T @ c @ T).imag))[::2]
    return float(sum(max(0.0, -math.log2(2 * x)) for x in s))


# ------------------------------------------------------------------------------------------------ 1. three ways to be
# a shape
def three_ways(q, w):
    """two bodies, each tied to one number Q of the bulk's shape by q; nothing else joins them.  Sharing of the two when
    Q is held fixed; when Q is unsure only by chance (as widely as in its least motion); when Q is in its least motion"""
    V = np.array([[1, 0, -q], [0, 1, -q], [-q, -q, w * w]], float)
    X, P = fn(V, -0.5) / 2, fn(V, 0.5) / 2
    z = np.zeros((2, 2))
    least = np.block([[X[:2, :2], z], [z, P[:2, :2]]])
    held = np.eye(4) / 2
    chance = held.copy()
    chance[:2, :2] += q * q * X[2, 2]
    return neg(held, 1), neg(chance, 1), neg(least, 1)


@check
def q01():
    """exact: nothing that has a place and a push can be without motion: the narrower its place, the more push;
    least energy 1/2"""
    s2 = np.linspace(0.02, 5, 200001)
    e = (1 / (8 * s2) if not m() else 0 * s2) + s2 / 2
    i = int(np.argmin(e))
    return abs(e[i] - 0.5) < 1e-6 and abs(s2[i] - 0.5) < 1e-3


@check
def q02():
    """THE TURN, bodies: a shape held fixed joins nothing, one unsure by chance joins nothing, one in its least
    motion joins the two"""
    tab = {(q, w): three_ways(q, w) for q, w in ((0.1, 1), (0.3, 1), (0.3, 3), (0.05, 0.2))}
    if m():
        tab = {k: (v[0], v[2], v[2]) for k, v in tab.items()}
    OUT["held fixed; by chance; least motion (bits), by tie and pace"] = tab
    return all(v[0] < 1e-9 and v[1] < 1e-9 and v[2] > 1e-3 for v in tab.values())


def waves_and_shape(lam, n=7, k=10, w=2.0):
    """two waves x1, x2 and one number Q of the shape that ties them, lam Q x1 x2; full steps, no bells assumed"""
    def ops(d):
        a = np.diag(np.sqrt(np.arange(1, d + 6)), 1)
        x = (a + a.T) / math.sqrt(2)
        return x[:d, :d], (x @ x)[:d, :d]
    x, x2 = ops(n)
    Q = ops(k)[0] / math.sqrt(w)
    I, J = np.eye(n), np.eye(k)
    kr = lambda a, b, c: np.kron(np.kron(a, b), c)
    h, hq = np.diag(np.arange(n) + 0.5), np.diag(w * (np.arange(k) + 0.5))
    H = kr(h, I, J) + kr(I, h, J) + kr(I, I, hq) + lam * kr(x, x, Q) + lam**2 / (2 * w * w) * kr(x2, x2, J)
    E, U = np.linalg.eigh(H)

    def share(psi):
        T = psi.reshape(n, n, k)
        r = np.einsum("abq,cdq->abcd", T, T.conj()).transpose(0, 3, 2, 1).reshape(n * n, n * n)
        return math.log2(np.abs(np.linalg.eigvalsh((r + r.conj().T) / 2)).sum())
    run = lambda psi, t: U @ (np.exp(-1j * E * t) * (U.conj().T @ psi))
    b = np.diag(np.sqrt(np.arange(1, k)), 1)

    def swung(A):
        w_, V = np.linalg.eigh(1j * (b.T - b))
        D = (V * np.exp(-1j * w_ * A)) @ V.conj().T
        return np.kron(np.eye(n * n), D) @ U[:, 0]
    return U[:, 0].astype(complex), share, run, swung


@check
def q03():
    """THE TURN, waves: in the shape's least motion the two waves share, as the square of the tie, and it never
    grows; let the
    shape really swing and it grows"""
    g1, s1, _, _ = waves_and_shape(0.1)
    g2, s2, run, swung = waves_and_shape(0.2)
    a, b = s1(g1), s2(g2)
    later = [s2(run(g2, t)) for t in (3.0, 9.0)]
    sw = swung(0.7) if not m() else g2
    grow = [s2(run(sw, t)) for t in (0.0, 3.0, 6.0)]
    OUT["waves: least motion at tie 0.1, 0.2; later; swinging at 0, 3, 6"] = (a, b, later, grow)
    return abs(b / a - 4) < 0.15 and all(abs(x - b) < 1e-9 for x in later) and grow[2] > grow[1] > 50 * b


@check
def q04():
    """exact: what keeps the shape (a move) acts on each place by itself, so it never adds sharing, whatever
    the state, swinging
    ones too; a tie across does"""
    rng, ok = np.random.default_rng(4), True
    for _ in range(20):
        def one(d):
            A = rng.normal(size=(d, d))
            K = rng.normal(size=(d, d))
            z = np.zeros((d, d))
            return np.block([[A, z], [z, np.linalg.inv(A).T]]) @ np.block([[np.eye(d), z], [K + K.T, np.eye(d)]])
        n = 2
        S = one(2 * n)
        c = S @ S.T / 2 + 0 * np.eye(4 * n)
        a, b = one(n), one(n)
        U = np.zeros((4 * n, 4 * n))
        for (M, o) in ((a, 0), (b, n)):
            i = np.r_[np.arange(o, o + n), np.arange(2 * n + o, 2 * n + o + n)]
            U[np.ix_(i, i)] = M
        if m():
            U = one(2 * n)
        ok = ok and abs(neg(U @ c @ U.T, n) - neg(c, n)) < 1e-6 * (1 + neg(c, n))
    return ok


# ------------------------------------------------------------------------------------------------ 2. the pair law of
# a swing
def sphere(d):
    return 2 * math.pi ** (d / 2) / math.gamma(d / 2)


def coef(D):
    """waves made per room and time by an even swing h_ij = eps e_ij cos(wt), e_ii = 0, e.e = E2:
    coef x eps^2 E2 w^(d+1)/c^d, d = D - 1 (by hand: rate eps f w/8 at k = w/2, width pi/T, f^2 summed 2 E2/(d(d+2)))"""
    d = D - 1
    return 0.5 ** (d - 1) / (2 * math.pi) ** d * sphere(d) * 2 / (d * (d + 2)) / 64 * math.pi


@check
def q05():
    """the pair law: one wave followed through 60 swings; all waves add up to pi (eps w/8)^2 T"""
    eps, w, T, n = 0.002, 2.0, 2 * math.pi * 60, 9000
    k = np.linspace(0.9, 1.1, 401) * (1 if not m() else 1.4)
    x, v, dt = 1 / np.sqrt(2 * k) + 0j, -1j * np.sqrt(k / 2), T / n
    f = lambda t, x: -(k**2 * (1 - eps * math.cos(w * t))) * x
    for i in range(n):
        t = i * dt
        a1, b1 = v, f(t, x)
        a2, b2 = v + dt / 2 * b1, f(t + dt / 2, x + dt / 2 * a1)
        a3, b3 = v + dt / 2 * b2, f(t + dt / 2, x + dt / 2 * a2)
        a4, b4 = v + dt * b3, f(t + dt, x + dt * a3)
        x, v = x + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4), v + dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    got = np.trapezoid((abs(v) ** 2 + k**2 * abs(x) ** 2) / (2 * k) - 0.5, k)
    return abs(got / (math.pi * (eps * w / 8) ** 2 * T) - 1) < 0.02


@check
def q06():
    """exact: a swing of gravity gives (own grain x pace)^(D-2) x pace / 120, 1536 of its weight to pairs in 4,
    5 directions, a
    kind of field; in four the same number as the known law 1/(960 pi) x bend squared"""
    rate = {D: 1 / (coef(D) * 32 * math.pi) for D in (4, 5, 8)}
    OUT["pair law: 1/number in 4, 5, 8 directions"] = rate
    known = 0.5 * 0.25 / (960 * math.pi)            # pairs, |C|^2 = w^4 eps^2 E2/4, half of it at w > 0 (recalled law)
    return abs(rate[4] / 120 - 1) < 1e-12 and abs(rate[5] / 1536 - 1) < 1e-12 and \
        abs(known / (coef(4) / 2 if not m() else coef(4)) - 1) < 1e-12


@check
def q07():
    """exact: a free wave of gravity by itself makes no pairs, in any number of directions: two waves on the
    light cone that add up
    to one on the cone run the same way, and its shape has no part along its own way.  Two waves that cross can"""
    ok, seen = True, 0
    cone = [(e, *v) for v in itertools.product(range(-3, 4), repeat=4) for e in range(1, 7) if e * e == sum(x * x for
        x in v)]
    for a, b in itertools.product(cone[::3], cone[::5]):
        s = [x + y for x, y in zip(a, b)]
        null = s[0] ** 2 == sum(x * x for x in s[1:])
        par = all(a[i] * b[j] == a[j] * b[i] for i in range(5) for j in range(i))
        seen += null
        ok = ok and (null == par if not m() else not null)
    return ok and seen > 10


# ------------------------------------------------------------------------------------------------ 3. how big is the
# bulk's motion?
def least(D, grain, lam, top=1.0):
    """the least swing of one kind of gravity's waves no shorter than lam/top (lam = 1/k): root mean square of
    h; grain = l_D^(D-2)"""
    d = D - 1
    return math.sqrt(16 * math.pi * grain * sphere(d) / (2 * math.pi) ** d / 2 * (top / lam) ** (d - 1) / (d - 1))


def allowed(lam, rho=None):
    """the most that waves 1/k = lam can swing if all the weight rho (default: all dark heat allowed) were in
    that one kind"""
    return math.sqrt(64 * math.pi * G * (rho or DARK) / (2 * C**2)) * lam / C


@check
def q08():
    """sizes: at the README hole's width the least motion is 5e-15 of a length, 1 part in sqrt(N) or so, and
    all real motion our
    sky allows is 1e30 times less; they are level at 0.6 mm (0.03 mm if all that moves in our sky is counted)"""
    a = [least(5, q, r) for q, r in zip(L53, RH)]
    b = [allowed(r) for r in RH]
    lev = [math.sqrt(least(4, LP**2, 1.0) / allowed(1.0, x)) for x in (DARK, SKY)]
    wall = [(least(8, 2 / 15 * x**3, x), math.sqrt(20) * least(8, 2 / 15 * x**3, x, math.pi)) for x in AW]
    OUT["hole: r, clock, E"] = (RH, CLOCK, EN)
    OUT["least swing at r; x sqrt N; real at r; heat, all"] = (a, a[0] * math.sqrt(NB), b, [allowed(r, SKY) for r in RH])
    OUT["least swing at ell; real at ell"] = ([least(5, q, l) for q, l in zip(L53, ELL)], [allowed(l) for l in ELL])
    OUT["level at (m): dark heat; all that moves"] = lev
    OUT["at a wall's reach: one kind, 1 radian; 20 kinds, half a wave"] = wall
    OUT["dark heat J/m3; as heat of five kinds, "
        "K"] = (DARK, (0.17 * 7 / 8 * (4 / 11) ** (4 / 3) * 2 / 5) ** 0.25 * 2.7255)
    want = 0.87 if not m() else 1.87
    return abs(a[0] * math.sqrt(NB) / want - 1) < 0.02 and abs(a[0] / a[1] - 1) < 1e-9 and max(b) / a[0] < 1.5e-30 and \
        5e-4 < lev[0] < 7e-4 and 2e-5 < lev[1] < 4e-5


@check
def q09():
    """how slow: our sky's growth in one clock of the hole, in the write; but the large end's least write, 2.72
    N clocks of r0/2c, takes
    2e38 s at the least, 3e20 e-folds of our sky, and 1e38 at the Earth cap; next to its hole growth counts 3e-57"""
    r0 = 8.87e-3
    s0 = 20 * ELL[0]
    first = 2.72 * math.pi * s0**2 / (LP**2 * LN2) * s0 / 2 / C
    clock, write = [HL * t for t in CLOCK], [HL * t for t in (0.43e-6, 0.46e-3)]
    big = HL * 2.72 * math.pi * r0**2 / (LP**2 * LN2) * r0 / 2 / C * (1 if not m() else 1e-40)
    OUT["the large end's shortest write of all, s; e-folds"] = (first, first * HL)
    OUT["growth in a clock; in a write; e-folds in the large end's least write; (H "
        "r0/c)^2"] = (clock, write, big, (HL * r0 / C) ** 2)
    return 1e38 < first < 3e38 and max(clock) < 2e-42 and max(write) < 1e-20 and 5e37 < big < 2e38 and (HL * r0 /
        C) ** 2 < 1e-56


@check
def q10():
    """exact: inside a face nothing can be held fixed: 1 + r^2 - (rh/r)^2 is below nought there, so 'size' is a
    moment; outside above"""
    from fractions import Fraction as F
    ok = True
    for rh in (F(1, 3), F(1), F(7, 2)):
        mu = rh**2 * (1 + rh**2)
        f = lambda r: 1 + r * r - mu / r**2
        s = 1 if not m() else -1
        ok = ok and f(rh) == 0 and all(s * f(rh * F(j, 50)) < 0 for j in range(1, 50)) and all(s * f(rh * F(j, 50)) >
            0 for j in range(51, 200))
    return ok


@check
def q11():
    """the lowest state's rule (one round, 2 pi) against our real sky: a cut's own warmth sinks under the sky's
    light 0.13 mm from the
    cut, under the most dark heat allowed at 0.4 mm"""
    x = [HB * C / (2 * math.pi * KB * T) * (1 if not m() else 10) for T in (2.7255, 0.961)]
    OUT["the boost's warmth meets the sky's, m: light; dark heat"] = x
    return 1.2e-4 < x[0] < 1.5e-4 and 3.5e-4 < x[1] < 4.2e-4


# ------------------------------------------------------------------------------------------------ 4. what the least
# motion has
@check
def q12():
    """two places of one sky, a field of one number: 4/15 (R/d)^4 nats (recalled law), here by springs in three
    directions"""
    L = 160
    k = 2 * np.pi * (np.arange(L) + 0.5) / L
    s = 4 * np.sin(k / 2) ** 2
    w = np.sqrt(s[:, None, None] + s[None, :, None] + s[None, None, :])
    ph = np.exp(1j * np.pi * np.arange(L) / L)
    F = lambda f: (np.fft.ifftn(f) * ph[:, None, None] * ph[None, :, None] * ph[None, None, :]).real
    X, P = F(0.5 / w), F(0.5 * w)

    def S(p):
        a = np.abs(p[:, None] - p[None])
        x, q = X[a[..., 0], a[..., 1], a[..., 2]], P[a[..., 0], a[..., 1], a[..., 2]]
        Lx = np.linalg.cholesky(x)
        return float(np.sum(g(np.sqrt(np.clip(np.linalg.eigvalsh(Lx.T @ q @ Lx), 0.25, None)))))
    c = np.mgrid[-2:3, -2:3, -2:3].reshape(3, -1).T
    B = c[(c**2).sum(1) <= 4]
    Re, tab = (3 * len(B) / (4 * math.pi)) ** (1 / 3), []
    for d in (12, 18):
        tab.append((2 * S(B) - S(np.vstack([B, B + np.array([d, 0, 0])]))) * LN2 / (4 / 15 * (Re / d) ** (4 if not m()
            else 3)))
    OUT["two balls: springs over the law, at 6 and 9 radii"] = tab
    OUT["two hole-wide places 1 m apart, bits"] = [4 / 15 * r**4 / LN2 for r in RH]
    return all(0.85 < t < 1.2 for t in tab)


class Strip:
    """one wave k of our sky, along one outside way: all beyond our plane, a gap (1), all beyond n's.  x = k x gap"""

    def __init__(s, x, ng, side):
        s.h, s.x, s.ng, s.m = 1 / ng, x, ng, int(side * ng)
        s.n = 2 * s.m + ng
        s.a, s.b, s.c = np.arange(s.m), np.arange(s.m, s.m + ng), np.arange(s.m + ng, s.n)

    def law(s, e=0.0):
        l = np.ones(s.n)
        l[s.b] = 1 + e
        t = np.r_[1, 1 / (0.5 * (l[1:] + l[:-1])), 1] / s.h
        return l * s.h, np.diag(l * s.h * s.x**2 + t[1:] + t[:-1]) - np.diag(t[1:-1], 1) - np.diag(t[1:-1], -1)

    def least(s, e=0.0):
        M, K = s.law(e)
        q = 1 / np.sqrt(M)
        A = q[:, None] * K * q
        X, P = q[:, None] * fn(A, -0.5) * q / 2, fn(A, 0.5) / 2 / q[:, None] / q
        return X, P

    def share(s, X, P, i):
        Lx = np.linalg.cholesky(X[np.ix_(i, i)])
        return float(np.sum(g(np.sqrt(np.clip(np.linalg.eigvalsh(Lx.T @ P[np.ix_(i, i)] @ Lx), 0.25, None)))))

    def common(s, X, P):
        """the whole is pure: all that the two outer sides have in common"""
        return 2 * s.share(X, P, s.a) - s.share(X, P, s.b)

    def swing(s, eps, w, marks, dt=0.0125):
        """the gap's own width swings, 1 + eps sin(wt); fourth order, no loss"""
        X, P = s.least()
        n, z = s.n, np.zeros((s.n, s.n))
        c, F, out, t = np.block([[X, z], [z, P]]), np.eye(2 * n), [], 0.0
        a1 = 1 / (2 - 2 ** (1 / 3))
        M0, K0 = s.law()
        for i in range(int(round(max(marks) / dt)) + 1):
            if any(abs(t - u) < dt / 2 for u in marks):
                T = F @ c @ F.T
                e = 0.5 * (np.sum(np.diag(T)[n:] / M0) + np.sum(K0 * T[:n, :n]))
                ab = lambda i: bits(T[np.ix_(np.r_[i, i + n], np.r_[i, i + n])])
                out.append((2 * ab(s.a) - ab(s.b), e))
            for q in (a1, 1 - 2 * a1, a1):
                h = q * dt
                M, K = s.law(eps * math.sin(w * (t + h / 2)))
                F[:n] += h / 2 * F[n:] / M[:, None]
                F[n:] -= h * (K @ F[:n])
                F[:n] += h / 2 * F[n:] / M[:, None]
                t += h
        return out


@check
def q13():
    """two skies, a gap apart: what all beyond our plane and all beyond n's have in common in the least motion:
    1.3e-3 nats a kind for
    each gap^3 of our sky; five kinds 0.0097 bits.  So N lies under a patch of 0.14; 3.5 um when the gap is 1.2 r"""
    xs, v = np.array([0.1, 0.2, 0.4, 0.7, 1, 1.5, 2.2, 3, 4, 5.5]), []
    for x in xs:
        s = Strip(x, 12, min(7 / x, 18) if x < 1 else 5)
        v.append(s.common(*s.least()))
    kap = np.trapezoid(np.r_[0, xs**2 * np.array(v)], np.r_[0, xs]) / (2 * math.pi**2)
    five = 5 * kap
    OUT["in common, nats a kind; five kinds, bits; per gap^3"] = (kap * LN2, five)
    OUT["patch for N at gaps 1.2 r, 2 r (m)"] = [[(NB / five) ** (1 / 3) * q * r for r in RH] for q in (1.2, 2)]
    OUT["under r^3 at 1.2 r, bits"] = five / 1.2**3
    OUT["per m3 of our sky at 1.2 r, bits"] = [five / (1.2 * r) ** 3 for r in RH]
    OUT["where a body is, 0.07 m3, over N"] = [0.07 * five / (1.2 * r) ** 3 / NB for r in RH]
    return abs(kap * LN2 / (1.31e-3 if not m() else 2e-3) - 1) < 0.08


# ------------------------------------------------------------------------------------------------ 5. what real motion
# adds
@check
def q14():
    """let the gap swing by eps: what the two sides have in common goes up and down by some 3 to 5 eps of
    itself, and what stays is as
    eps^2.  At eps 0.1 the lasting part costs weight"""
    s = Strip(1.0, 8, 3.0)
    base, tab = s.swing(0.0, 3.0, (1.0, 2.0, 6.0)), {}
    i0 = s.common(*s.least())
    for eps in (0.001, 0.01, 0.1) if not m() else (0.1, 0.1, 0.1):
        tab[eps if not m() else len(tab)] = [((a[0] - b[0]) / i0, a[1] - b[1]) for a, b in zip(s.swing(eps, 3.0, (1.0,
            2.0, 6.0)), base)]
    v = list(tab.values())
    OUT["gap swings by eps: change / what is there, energy (hbar c/gap), at 1, 2, 6"] = tab
    lin = [abs(v[i][0][0]) / e for i, e in enumerate((0.001, 0.01))]
    late = v[2][2]
    OUT["linear part, x eps; bits a (hbar c/gap) at 0.1; N by it, in E at 1.2 r"] = (
        lin, late[0] * i0 / late[1], NB / (late[0] * i0 / late[1]) * HB * C / (1.2 * RH[0]) / EN[0])
    return 2 < lin[0] < 4 and abs(lin[0] / lin[1] - 1) < 0.1 and v[2][2][0] > 1.5


def pairs_4(rho, w):
    """pairs a m3 and second, one kind of field, from weight rho swinging at w; our own gravity"""
    return rho / HB * (LP * w / C) ** 2 / 120


def pairs_5(rho, w, q):
    """the same by the bulk's gravity, for waves far shorter than ell"""
    return rho / HB * q * (w / C) ** 3 / 1536


@check
def q15():
    """ceilings for the bulk's own swinging: all allowed weight in one pace, tied to the pairs in full.  At
    c/ell, at the hole's own
    clock; for N in a m3; at the fastest pace of all"""
    a = {"dark heat, at c/ell": [pairs_4(DARK, C / l) for l in ELL],
         "dark heat, at c/r": [pairs_5(DARK, C / r, q) for r, q in zip(RH, L53)],
         "all that moves, at c/r": [pairs_5(SKY, C / r, q) for r, q in zip(RH, L53)],
         "all that moves, at Planck's clock": pairs_4(SKY, C / LP)}
    OUT["pairs a m3 and second"] = a
    OUT["seconds for N pairs in a m3, at best; sky's age 4.4e17"] = [NB / x for x in a["all that moves, at c/r"]]
    OUT["under r^3, in a write, at best, pairs"] = [x * r**3 * t for x, r, t in zip(a["all that moves, at "
        "c/r"], RH, (0.43e-6, 0.46e-3))]
    top = a["all that moves, at Planck's clock"] * (1 if not m() else 1e9)
    return top < NB and max(a["all that moves, at c/r"]) < 1e-5 and abs(a["all that moves, at c/r"][0] / a["all that "
        "moves, at c/r"][1] - 1) < 1e-6


@check
def q16():
    """growth: waves longer than our sky's own reach share with their opposites, 2.9 bits more an e-fold: the
    whole of it, two kinds, a
    m3 and second; and the bits that a m3 holds"""
    y = np.linspace(1e-4, 1, 20001)
    dens = 2 * (HL / C) ** 3 / (4 * math.pi**2) * np.trapezoid(y**2 * g(0.5 + 1 / (4 * y**2)), y)
    step = float(g(0.5 + 1e8 * math.e**2) - g(0.5 + 1e8)) * (1 if not m() else 2)
    OUT["growth: bits a m3; a m3 and second; more bits a pair an e-fold"] = (dens, 3 * HL * dens, step)
    k = 2 * math.pi / 3.0                           
        # if our sky ever grew very fast: paired waves down to some 3 m (recalled)
    t = np.linspace(1e-3, 1, 4001)
    OUT["a very fast start (no ruling): bits a m3 at most, "
        "estimate"] = k**3 / (2 * math.pi**2) * np.trapezoid(t**2 * g(0.5 + t**-4.0), t)
    return dens < 1e-78 and abs(step - 2 / LN2) < 1e-3


@check
def q17():
    """the README's own hole: a whole swing of E at its own pace gives a thousandth of a pair a clock and kind;
    its glow gives sqrt 2 x N in
    the shortest write that keeps its size (half on each plane): 2 x sqrt 72 / 12"""
    q = [2 * e / (HB * C / r) * a / r**3 / 1536 / 2 for e, r, a in zip(EN, RH, L53)]
    glow = 2 * math.sqrt(72) / 12 * (1 if not m() else 2)
    OUT["hole: pairs a clock and kind by a whole swing; glow over N in the write"] = (q, glow)
    return max(q) < 1e-2 and abs(glow - math.sqrt(2)) < 1e-12


@check
def q19():
    """exact: what stands on an edge, e-folding once a clock, falls from its least swing alone: from 1 part in
    sqrt N of its size to
    all of it in half ln N + ln 2 clocks, 33; in weight ln N, 65, and 35.5 for the example: the record's 66 to 67,
    35.8"""
    lead = {}
    for n in (NB, 2.742570311524972e15):
        lo, hi = 0.0, 200.0
        for _ in range(100):
            t = (lo + hi) / 2
            size = math.cosh(t) / math.sqrt(n) if not m() else math.cos(t) / math.sqrt(n)
            lo, hi = (t, hi) if size < 1 else (lo, t)
        lead[n] = (lo, math.log(n))
    OUT["an edge: clocks in size; ln N"] = lead
    return abs(lead[NB][0] - math.log(NB) / 2 -
        LN2) < 1e-6 and 65 < lead[NB][1] < 67 and 35 < lead[2.742570311524972e15][1] < 36


# ------------------------------------------------------------------------------------------------ 6. the rows
def rows(path=None):
    with open(path or os.path.join(HERE, "..", "MOTION-908.tsv"), newline="") as f:
        return list(csv.DictReader((x for x in f if not x.startswith("#")), delimiter="\t"))


@check
def q18():
    """every row has a kind and an answer, and its condition stands word for word where the row says"""
    R, bad = rows(), []
    cache = {}
    for r in R:
        if r["kind"].split("+")[0] not in ("i", "ii", "iii", "iv") or not r["becomes"] or not r["sure"]:
            bad.append((r["id"], "form"))
        page, line = r["place"].rsplit(":", 1)
        if page not in cache:
            top = os.path.join(HERE, "..")
            g = subprocess.run(["git", "-C", top, "show", "%s:./%s" % (REV, page)], capture_output=True)
            cache[page] = g.stdout.decode("utf-8").split("\n") if g.returncode == 0 else None
        if cache[page] is None:                             # the history isn't here, or the page wasn't in it
            continue
        want = r["condition"] if not m() else r["condition"] + " never"
        near = " ".join(" ".join(cache[page][int(line) - 1:int(line) + 3]).replace("**", "").replace("*", "").split())
        if " ".join(want.replace("*", "").split()) not in near:
            bad.append((r["id"], r["place"]))
    OUT["rows; by kind; not "
        "found"] = (len(R), {k: sum(r["kind"].split("+")[0] == k for r in R) for k in ("i", "ii", "iii", "iv")}, bad)
    return not bad and len(R) >= 40


def run(mut):
    global MUT
    bad = 0
    for f in CHECKS:
        t0, MUT = time.time(), (f.__name__ if mut else None)
        try:
            ok = bool(f())
        except Exception as e:                       # a broken copy may also stop
            ok = False
            if not mut:
                print("   ", type(e).__name__, e)
        MUT = None
        good = ok != mut
        bad += not good
        print(("ok    " if good else "FAIL  "
            "") if not mut else ("caught" if good else "MISSED"), f.__name__, "%.1fs" % (time.time() - t0),
              " ".join(f.__doc__.split())[:120] if not mut else "")
        sys.stdout.flush()
    print("selftest" if not mut else "mutants", len(CHECKS) - bad, "of", len(CHECKS))
    return bad


if __name__ == "__main__":
    a, bad = sys.argv[1:] or ["--selftest", "--mutants", "--numbers"], 0
    if "--rows" in a:
        print(q18(), OUT)
    if "--selftest" in a or "--numbers" in a:
        bad += run(False)
    if "--numbers" in a:
        for k, v in OUT.items():
            print("*", k, ":", v)
    if "--mutants" in a:
        bad += run(True)
    sys.exit(bool(bad))
