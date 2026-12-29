#!/usr/bin/env python3
"""ELL-QUANTUM-912: is l (the bulk's bend length) quantum if and only if gravity is?  Own code.
--selftest runs the checks, --mutants runs each with one thing broken (it must fail), --numbers prints the amounts,
--tsv writes ELL-QUANTUM-912.tsv, --lean checks Ell912.lean and that its broken copies are refused.
Pairs of numbers: l = 0.667 nm (an example); 10.607 um (the top).  Units c = 1 where nothing is said."""
import itertools, math, os, re, subprocess, sys, tempfile, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
LEAN = os.environ.get("LEAN", "/root/sci/bin/lean/lean")
C, HB, G = 2.99792458e8, 1.054571817e-34, 6.6743e-11
LP = math.sqrt(HB * G / C**3)
# the sky's constant, 1/m^2 (recalled; the record's 8e-72; 2e-63 come out)
LAM = 1.1056e-52
LH = math.sqrt(3 / LAM)                              # c/H if that constant were alone
ELL = (0.667e-9, 10.607e-6)
AX = (1.53, 6.0)                                     # a wall's reach in l5 (record: 637, ORIGIN-807)
PI = math.pi
OUT, MUT, CHECKS = {}, None, []


def m():
    return MUT is not None


def check(f):
    CHECKS.append(f)
    return f


def near(x, y, t=1e-9):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def shape(l, ax, v=2 / 15):
    """638's shape: l5, a, l8 (m), K8 (1/m^2).  G5 = G l, G8 = (2/15) a^3 G5, l8^6 = hbar G8"""
    l5 = (LP**2 * l) ** (1 / 3)
    a = ax * l5
    return l5, a, (v * a**3 * l5**3) ** (1 / 6), 1 / l**2 + 3 / a**2


# ---------------------------------------------------------------------------------------------- 1. what l is in the
# shape
def ricci(L, x, D=8):
    """brute force: metric eta/Om^2, Om = 1 + sum x_i/L_i over the last four, in one corner; Ricci, metric, Riemann"""
    n = D - 4
    c = np.zeros(D)
    c[4:] = [1 / u for u in L[:n]]
    Om = 1 + float(np.dot(c, x))
    eta = np.diag([-1.0] + [1.0] * (D - 1))
    g, gi = eta / Om**2, eta * Om**2
    dg = np.einsum("k,ab->kab", -2 * c / Om**3, eta)
    ddg = np.einsum("k,l,ab->klab", c, c, 6 / Om**4 * eta)
    low = 0.5 * (np.einsum("cab->abc", dg) + np.einsum("bac->abc", dg) - np.einsum("abc->abc", dg))   # Gamma_a,bc
    R4 = 0.5 * (np.einsum("bcad->abcd", ddg) + np.einsum("adbc->abcd", ddg) - np.einsum("acbd->abcd",
        ddg) - np.einsum("bdac->abcd", ddg))
    R4 += np.einsum("ef,ebc,fad->abcd", gi, low, low) - np.einsum("ef,ebd,fac->abcd", gi, low, low)
    return np.einsum("ac,abcd->bd", gi, R4), g, R4, gi


@check
def q01():
    """exact: 638's shape: Ricci = -7 (sum 1/L^2) metric for any four lengths, unlike too; so 1/l^2 = K8 - 3/a^2 is a
    remainder.
    It has no slack: four pushes and one constant given, no number is left free"""
    rng = np.random.default_rng(1)
    worst = 0
    for _ in range(5):
        L = rng.uniform(0.5, 4, 4)
        Rc, g, _, _ = ricci(L, np.r_[np.zeros(4), rng.uniform(0.1, 2, 4)])
        k = (7 if not m() else 6) * sum(1 / L**2)
        worst = max(worst, np.abs(Rc + k * g).max() / np.abs(k * g).max())
    return worst < 1e-10


@check
def q02():
    """sizes: a, l8, K8 in grains, what is left of the pull (1/l^2 over K8), l over a; and l = sqrt(2/15) x^3 n^(3/2)
    l_P, x = a/l8,
    n = l/a, exactly"""
    ok, rows = True, []
    for l in ELL:
        for ax in AX:
            l5, a, l8, K8 = shape(l, ax)
            x, n = a / l8, l / a
            rows.append((l, ax, l5, a, l8, x, K8 * l8**2, n, 1 / (l * l * K8)))
            f = math.sqrt(2 / 15 if not m() else 1 / 15) * x**3 * n**1.5 * LP
            ok = ok and near(f, l, 1e-9)
    OUT["l, a/l5, l5, a, l8, a/l8, K8 l8^2, n = l/a, share left"] = rows
    return ok and 1e16 < rows[1][7] < 1e17 and 4e19 < rows[2][7] < 6e19


@check
def q03():
    """exact: the mean bend at a spot doesn't swing with gravity's waves.  Through any direction the seven bends add
    to -7 K8 in 638's
    shape; a wave changes the single ones and leaves the sum (20 kinds, tried)"""
    rng = np.random.default_rng(2)
    L = [1.0, 2.0, 3.0, 0.7]
    Rc, g, R4, gi = ricci(L, np.r_[np.zeros(4), [0.3, 0.2, 0.5, 0.1]])
    K8 = sum(1 / u**2 for u in L)
    sec = [R4[1, j, 1, j] / (g[1, 1] * g[j, j]) for j in range(8) if j != 1]
    ok = near(sum(sec), -7 * K8, 1e-9)
    single = 0
    for _ in range(20):
        k = rng.normal(size=7)
        k /= np.linalg.norm(k)
        P = np.eye(7) - np.outer(k, k)
        h = rng.normal(size=(7, 7))
        h = P @ (h + h.T) @ P
        h -= P * np.trace(h) / (6 if not m() else 5)
        E = 0.5 * h                                  # R_0i0j of a wave of pace 1: h/2 for each unit of h
        single = max(single, abs(E[0, 0]))
        ok = ok and abs(np.trace(E)) < 1e-12 and np.abs(E @ k).max() < 1e-12
    return ok and single > 0.1


# ------------------------------------------------------------------------------------------ 2. (a) l's least swing,
# one patch
def least(d, Gd, s, what="bend"):
    """root mean square, in gravity's least motion, of one stretch h_11 ("length") or one bend R_0101 ("bend"), over
    a soft ball of
    width s in d ways of space, flat; Gd = hbar G in length^(d-1).  h = 2 kappa phi for each kind, kappa^2 = 8 pi G"""
    kinds, share = (d + 1) * (d - 2) / 2, 2 / (d * (d + 2))
    ball = 2 * PI ** (d / 2) / math.gamma(d / 2) / (2 * PI) ** d
    p = d - 2 if what == "length" else d + 2           # k^(d-1) / k, times k^4 for a bend
    I = 0.5 * math.gamma((p + 1) / 2) / s ** (p + 1)
    return math.sqrt(4 * 8 * PI * Gd * kinds * share * ball / 2 * I) * (1 if what == "length" else 0.5)


def dl(l, s):
    """l's least swing over itself, read off one bend over a patch s: (1/2) l^2 x the bend's swing; five ways under
    l, our four above"""
    return 0.5 * l * l * (least(4, LP**2 * l, s) if s <= l else least(3, LP**2, s))


@check
def q04():
    """l read off one bend over a patch of its own size is open by 0.17 l_P at every l (4e-27; 2.5e-31 of itself);
    the sum over waves
    done again by brute force; the share of a kind in one bend by trying"""
    rng = np.random.default_rng(3)
    d, s = 4, 1.0
    k = np.linspace(1e-6, 12, 200001)
    ball = 2 * PI**2 / (2 * PI) ** 4
    acc = 0
    n = 4000
    for _ in range(n):                               # sum over kinds of (e_11)^2, by trying ways k
        u = rng.normal(size=d)
        u /= np.linalg.norm(u)
        P = np.eye(d) - np.outer(u, u)
        acc += P[0, 0] ** 2 * (1 - 1 / (d - 1))      # sum over kinds e_11 e_11 = P11^2 - P11^2/(d-1)
    y = k ** (d - 1) * k**4 / (2 * k) * np.exp(-(k * s) ** 2)
    num = 0.5 * math.sqrt(4 * 8 * PI * ball * acc / n * float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(k))))
    ok = abs(num / least(4, 1.0, 1.0) - 1) < 0.02
    a = [dl(l, l) for l in ELL]
    OUT["least swing of l, one look over a patch l"] = a
    OUT["the same in l_P (five ways; ours); as a length"] = (a[0] * ELL[0] / LP, 0.5 * ELL[0] ** 2 * least(3, LP**2,
        ELL[0]) * ELL[0] / LP,
                                                             0.5 * least(4, LP**2 * ELL[0], ELL[0],
                                                                 "length") * ELL[0] / LP)
    want = 0.166 if not m() else 0.3
    return ok and all(abs(x * l / LP - want) < 0.002 for x, l in zip(a, ELL))


@check
def q05():
    """the wider the patch, the more settled: as (l/s)^(7/2) under l, (l/s)^3 above.  Under 2.3e-17; 2.3e-14 m one
    look can't show l
    at all: the least motion of a bend is larger than 1/l^2.  The README's hole (8.5e-18; 2.1e-16 m) is narrower than
    that,
    but its own bend, 1/r^2, is 2e14 times the swing there"""
    ok, st = True, []
    for l in ELL:
        p = math.log(dl(l, l / 100) / dl(l, l / 10)) / math.log(10)
        q = math.log(dl(l, 10 * l) / dl(l, 100 * l)) / math.log(10)
        ok = ok and near(p, 3.5 if not m() else 3, 1e-9) and near(q, 3, 1e-9)
        s = l * (2 * dl(l, l)) ** (2 / 7)
        ok = ok and near(least(4, LP**2 * l, s) * l * l, 1, 1e-9)
        st.append(s)
    OUT["patch at which one look's swing is 1/l^2 itself (m)"] = st
    OUT["l over a millimetre; a metre; our sky, least swing"] = [[dl(l, s) for s in (1e-3, 1.0, LH)] for l in ELL]
    own = [1 / (least(4, LP**2 * l, r) * r * r) for l, r in zip(ELL, (8.5e-18, 2.1e-16))]
    OUT["the hole's own bend over the swing there"] = own
    return ok and st[0] > 8.5e-18 and st[1] > 2.1e-16 and min(own) > 1.5e14


# ------------------------------------------------------------------------------------------ 3. (c) l's own push
@check
def q06():
    """exact: the bulk's constant and its eight-volume are a pair; carried into our four, spread(1/l^2) x
    spread(four-volume) is at
    least (4 pi/3) l_P^2, whatever l and a.  And that is word for word the pair of our own sky's constant (H^2) with
    the four-volume:
    one pair, not two.  Hidden sums by brute force: 2/15 for gravity, 2/105 for volume"""
    ok = True
    x, w = np.polynomial.legendre.leggauss(400)
    t = (x + 1) / 2                                   # y = t/(1-t); sum of four y has weight y^3/6
    y, jac = t / (1 - t), w / 2 / (1 - t) ** 2
    room = [16 * float(np.sum(jac * y**3 / 6 * (1 + y) ** (-p))) for p in (6, 8)]
    ok = ok and near(room[0], 2 / 15, 1e-6) and near(room[1], 2 / 105, 1e-6)
    r = room[1] if not m() else room[0]
    # Lambda = -21 K8, [Lambda/k8, V8] = i: spread K8 >= k8/(42 V8), V8 = r l a^3 V4, G8 = (2/15) l a^3 G
    bulk = 8 * PI * (2 / 15) / (42 * r)
    ours = 8 * PI / (2 * 3)                           # [3 H^2/(8 pi G), V4] = i
    OUT["least spread(1/l^2) x spread(V4), in l_P^2: by the bulk; by our sky"] = (bulk, ours)
    return ok and near(bulk, 4 * PI / 3, 1e-6) and near(ours, 4 * PI / 3)


def flow(hg, hc, gather=1.0, t=1.7):
    """a shape's number q with push p, the constant c with partner T; one energy p^2/2 + q^2 + c(1 + q/2); T gathers
    1 + q/2 (x gather).
    How the orders [.,.] stand after a time t, if they start as hg for (q,p), hc for (T,c)"""
    A = np.zeros((4, 4))                              # order q, p, T, c
    A[0, 1] = 1
    A[1, 0], A[1, 3] = -2, -0.5
    A[2, 0] = 0.5 * gather
    J = np.zeros((4, 4))
    J[0, 1], J[1, 0], J[2, 3], J[3, 2] = hg, -hg, hc, -hc
    M, term = np.eye(4), np.eye(4)
    for i in range(1, 60):
        term = term @ A * t / i
        M = M + term
    return M @ J @ M.T - J


@check
def q07():
    """exact in a small model: a constant with a push of its own, tied to size.  The orders keep only if the two
    quanta are one: gravity
    quantum and the constant plain breaks, the other way round breaks, alike holds.  A bare number (nothing gathers,
    no partner)
    holds beside a quantum gravity"""
    alike = np.abs(flow(1, 1)).max()
    broken = [np.abs(flow(*x)).max() for x in ((1, 0), (0, 1), (1, 0.5))]
    bare = np.abs(flow(1, 0, gather=0.0)).max()
    if m():
        broken[0] = np.abs(flow(1, 1)).max()
    OUT["orders lost: alike; g only; c only; half; bare number"] = (alike, *broken, bare)
    return alike < 1e-12 and min(broken) > 0.05 and bare < 1e-12


@check
def q08():
    """gravity quantum, l any real number: waves in the depth keep every order for 25 lengths drawn at random (so
    quantum gravity's
    waves ask for no steps); and 729's plain law has l = l1/n with no quantum in it (so steps ask for no quantum
    gravity)"""
    rng = np.random.default_rng(5)
    ok = True
    for _ in range(25):
        l = rng.uniform(0.3, 30)
        z = np.linspace(-20, 20, 41)
        wv = (1 + np.abs(z) / l) ** (-3.0)            # gravity's weight in the depth
        mid = (wv[1:] + wv[:-1]) / 2
        K = np.zeros((41, 41))
        for i in range(40):
            K[i, i] += mid[i]; K[i + 1, i + 1] += mid[i]
            K[i, i + 1] -= mid[i]; K[i + 1, i] -= mid[i]
        A = np.block([[np.zeros((41, 41)), np.diag(1 / wv)], [-K, np.zeros((41, 41))]])
        J = np.block([[np.zeros((41, 41)), np.eye(41)], [-np.eye(41), np.zeros((41, 41))]])
        if m():
            A[41, 1] += 0.1
        ok = ok and np.abs(A @ J + J @ A.T).max() < 1e-12 and np.linalg.eigvalsh(K).min() > -1e-12
    k, f2c, l1 = 0.7, 1.3, 3 / (0.7 * 1.3)
    for n in range(1, 8):                             # LAW-729: 1/l = (k/3) Q f^2 c; bend and push balance at every n
        l = 3 / (k * n * f2c)
        ok = ok and near(l, l1 / n) and near((k * (2 * n * f2c) / 6) ** 2, 1 / l**2)
    return ok


# ------------------------------------------------------------------------------------------ 4. (b) steps
@check
def q09():
    """exact: one kind of eight-index line, its charges sheets like ours.  Its weight (a square) is alike in all 16
    corners only if at
    most one sheet has a charge; with a kind for each sheet it is alike always"""
    s = list(itertools.product((1, -1), repeat=4))
    rng = np.random.default_rng(4)
    ok = True
    def alike(f0, e):
        v = [(f0 + sum(a * b / 2 for a, b in zip(x, e))) ** 2 for x in s]
        return max(v) - min(v) < 1e-12
    for on in itertools.product((0, 1), repeat=5):
        v = [o * rng.uniform(0.5, 2) for o in on]
        ok = ok and alike(v[0], v[1:]) == (sum(on) <= (1 if not m() else 2))
    e = rng.uniform(0.5, 2, 4)
    each = [sum((a * b / 2) ** 2 for a, b in zip(x, e)) for x in s]
    return ok and max(each) - min(each) < 1e-12


@check
def q10():
    """a law of four counts (ours, a test): sheet i is n_i least sheets of push t and charge e, a kind of line for
    each sheet.
    tau = k8 t/12, eps = k8 e^2/168.  Then 1/l = m tau, 1/a = n tau, K8 = Kb - eps S = tau^2 S, S the sum of the four
    squares: flat
    just when S = Kb/(tau^2 + eps).  The least sheets hold together just when tau^2 >= eps, and then no bubble can
    grow either"""
    ok = True
    rng = np.random.default_rng(6)
    for _ in range(200):
        tau, eps = rng.uniform(0.1, 1), rng.uniform(0.01, 1)
        n = rng.integers(1, 9, 4)
        S = int((n**2).sum())
        Kb = (tau**2 + eps) * S
        k8 = rng.uniform(0.5, 2)
        t, e = 12 * tau / k8, math.sqrt(168 * eps / k8)
        K8 = Kb - k8 / 42 * sum((x * e / 2) ** 2 for x in n)
        ok = ok and near(K8, sum((k8 * x * t / 12) ** 2 for x in n), 1e-9)
        # two least sheets a little apart: what the push does, 7 t <slope>, against what the lines do, e^2/2
        pull, shove = 7 * t * tau, e * e / 2
        ok = ok and (pull >= shove) == (tau**2 >= (eps if not m() else 2 * eps))
        if tau**2 >= eps:                            # a bubble: one step less in sheet i's lines, a deeper bulk
            for x in n:
                deeper = 4 * eps * (int(x) - 1)
                ok = ok and 2 * tau >= math.sqrt(K8 + deeper) - math.sqrt(K8) - 1e-12
    return ok


@check
def q11():
    """whole numbers: every whole number is a sum of four squares and not of three (four sheets reach every rung);
    r4(M) = 8 x the
    divisors not in fours, by count; the share of flat arrangements in which one sheet is a single step, 4 x 4/(pi
    sqrt M)"""
    top = 160
    R = 13
    r3, r4 = [0] * (top + 1), [0] * (top + 1)
    for x in itertools.product(range(-R, R + 1), repeat=3):
        q = sum(i * i for i in x)
        if q <= top:
            r3[q] += 1
    for q in range(top + 1):
        r4[q] = sum(r3[q - i * i] for i in range(-R, R + 1) if i * i <= q)
    jac = [8 * sum(d for d in range(1, M + 1) if M % d == 0 and (d % 4 or m())) for M in range(1, top + 1)]
    miss = [M for M in range(1, top + 1) if r3[M] == 0]
    form = [M for M in range(1,
        top + 1) if (lambda z: z % 8 == 7)(M // 4 ** next(k for k in range(9) if M % 4 ** (k + 1)))]
    M = np.arange(60, top + 1)
    seen = sum(8 * r3[i - 1] for i in M) / sum(r4[i] for i in M)
    want = float(np.mean(4 * 4 / (PI * np.sqrt(M))))
    OUT["one sheet a single step: counted, by the rule"] = (seen, want)
    rows = []
    for l in ELL:
        for ax in AX:
            n = l / shape(l, ax)[1]
            rows.append((n, 1 + 3 * n * n, 16 / (PI * math.sqrt(3) * n)))
    OUT["walls' count n if ours is 1; S; share of flat arrangements with one such sheet"] = rows
    return r4[1:] == jac and min(r4[1:]) > 0 and miss == form and abs(seen / want - 1) < 0.1


@check
def q12():
    """the steps of l, law by law, beside l's least swing (one look over a patch l)"""
    rows = []
    for l in ELL:
        N = math.sqrt(PI / 2) * l / LP                # five bent, five closed (recalled): l^3/G5 = 2 N^2/pi, G5 = G l
        rows.append(("ten directions, five bent", l, N, 1 / N))
        for ax in AX:
            n = l / shape(l, ax)[1]
            rows.append(("four counts, ours 1 step", l, n, 1.5 / n))
        rows.append(("least swing", l, None, dl(l, l)))
    OUT["law, l, N, one step over l"] = rows
    st = rows[0][3] * ELL[0] / LP
    OUT["ten directions: step in l_P at our G; step over least swing"] = (st, rows[0][3] / dl(ELL[0], ELL[0]))
    # with G held, G5 = G l: N^2 ~ l^2, so l goes by whole steps; with G5 held N^2 ~ l^3
    f = lambda N: N * math.sqrt(2 / PI)
    want = 0.798 if not m() else 0.5
    return abs(f(8.0) - f(7.0) - st) < 1e-9 and abs(st - want) < 0.001 and rows[1][3] > 1e6 * dl(ELL[0], ELL[0])


@check
def q13():
    """the strong test: can a whole number make our balance (half of l^2 H^2: 8e-72; 2e-63)?  In four counts a miss
    of one step of S
    is a sky bent as sharply as l itself, so the law's own number has to be whole to some 71; 62 digits: no N mends
    it.  For one step to be
    as fine as the dark energy: our own push 2.5e35; 1.6e31 steps; the constant alone in one kind of line 2e101 to
    2e105"""
    half = [(l / LH) ** 2 / 2 for l in ELL]
    ours = [LH / l for l in ELL]
    one = [[2 * shape(l, ax)[3] * LH**2 for ax in AX] for l in ELL]
    left = [2 * (LH / l) ** 2 for l in ELL]
    OUT["the balance of our plane"] = half
    OUT["steps in our push for one step = dark energy"] = ours
    OUT["steps in K8 if all of it is lines; if only what is left"] = (one, left)
    ok = True
    for l, n in zip(ELL, ours):                       # H^2 = (S - Kb/alpha) alpha, alpha = 1/(m l)^2
        ok = ok and near(1 / (n * l) ** 2, 1 / LH**2)
    lo, hi = (8.1e-72, 2.0e-63) if not m() else (8.1e-70, 2.0e-63)
    return ok and near(half[0], lo, 0.03) and near(half[1], hi, 0.05)


def kinds(width, q=0.1, depth=1.0):
    """how many unlike kinds of eight-index line, each of charge about q in grains, before some whole numbers land
    within `width` (in
    1/l8^2) of a given K8; a kind's step is 0.598 q^2 n^2; `depth`: what the lines have to take off (usual count of a
    ball's points)"""
    c = 8 * PI / 42 * q * q
    R2 = depth / c
    for J in range(2, 2000):
        lg = math.log(J / 2) + J / 2 * math.log(PI) - math.lgamma(J / 2 + 1) + (J / 2
            - 1) * math.log(R2) + math.log(width / c)
        if lg >= 0:
            return J
    return None


@check
def q14():
    """many kinds of line at once (in print for our four since 2000): for l alone some 35 to 44 kinds would do, for
    the dark energy as
    well some 163 to 171 (estimate; charges a tenth of a grain's).  Then l is one landing out of 1e34 to 1e39, picked
    by nothing"""
    r1, r2 = [], []
    for l in ELL:
        for ax in AX:
            l8 = shape(l, ax)[2]
            r1.append(kinds((l8 / l) ** 2))
            r2.append(kinds((l8 / LH) ** 2 if not m() else 1.0))
    small = sum(1 for x in itertools.product(range(-20, 21), repeat=3) if 100 <= sum(i * i for i in x) < 110)
    guess = 3 / 2 * PI**1.5 / math.gamma(2.5) * 105**0.5 * 10
    OUT["kinds of line for l; for l and the dark energy; ball's points counted, by the rule"] = (r1, r2, small, guess)
    OUT["one step of a single kind at strength one, over 1/l^2"] = [[8 * PI / 42 * (l / shape(l,
        ax)[2]) ** 2 for ax in AX] for l in ELL]
    return max(r1) < 80 and min(r2) > 2 * max(r1) and abs(small / guess - 1) < 0.15


# ------------------------------------------------------------------------------------------ 5. what data say, and the
# record's bounce
@check
def q15():
    """if the bulk's constant swings by itself, every sky goes with it: H^2 = pushes - K8.  The sky's constant is
    known to some 2 in 100
    (recalled), so in what lies around us 1/l^2 is settled to 3e-73; 8e-65 of itself.  Along 729's road (push and
    constant together,
    all flat) only G tells: 2 parts in 1e5"""
    b = [0.02 * (l / LH) ** 2 for l in ELL]
    OUT["1/l^2 settled, around us, if K8 goes alone"] = b
    rng = np.random.default_rng(7)
    ok = True
    for _ in range(50):
        u = rng.uniform(0.2, 1, 4)
        K = float((u**2).sum())
        d = 1e-6
        H2 = lambda K8, w: float((w**2).sum()) - K8
        alone = H2(K + d, u) - H2(K, u)
        w = u.copy()
        w[0] = math.sqrt(u[0] ** 2 + (d if not m() else 2 * d))
        ok = ok and near(alone, -d, 1e-6) and abs(H2(K + d, w)) < 1e-9
    return ok and 2e-73 < b[0] < 5e-73 and 5e-65 < b[1] < 1.2e-64


@check
def q16():
    """READ, checked word for word: the record's bounce (QB) needs l open, whichever clock runs it: by the push's
    clock 4.6e-24; 4.2e-19
    of itself, by Newton's 1.7e-48; 4e-49 (half of w's spread, since 1/l goes as G5 and w as 1/G5^2); at one sharp
    value it is half
    here, half there, for ever"""
    t = " ".join(open(os.path.join(D68, "CLOCK-732.md"), encoding="utf-8").read().split())
    want = ["| 4.6 x 10^-24 of itself | 4.2 x 10^-19 |", "spread of w, the whole write | 3.4 x 10^-48 | 7.7 x 10^-49 |",
            "at one sharp value of G5 the state is half falling here and half rising there, for ever",
            "The bend 1/ell belongs to both, as 8 pi G5 sigma/6", "w is (1/16 pi G5)^2"]
    ok = all(x in t for x in want)
    f = lambda w: math.sqrt(w)                        # l ~ 1/G5 ~ sqrt(w)
    e = 1e-6
    half = (f(1 + e) / f(1) - 1) / e
    OUT["QB asks l open by: push's clock; Newton's"] = ((4.6e-24, 4.2e-19), (half * 3.4e-48, half * 7.7e-49))
    return ok and near(half, 0.5 if not m() else 1.0, 1e-5)


@check
def q17():
    """how far off data are: the balance at 52 um (l = the top: 2.2 parts in 100 more pull, READ; to 1 in 100), a
    swing, a step, QB's
    spread; the hum of gravity's waves at a hundred beats a second; our G alike from place to place to 2.2e-5"""
    l, r = ELL[1], 52e-6
    need = 0.01 / (2 * 0.022 if not m() else 2e-6)    # the extra pull goes as l^2
    swing, step10, step4 = dl(l, r), 1 / (math.sqrt(PI / 2) * l / LP), 1.5 * shape(l, 6.0)[1] / l
    rows = {"swing, one look": swing, "step, ten directions": step10, "step, four counts": step4, "QB's spread": 4.2e-19}
    OUT["balance: powers of ten short"] = {k: math.log10(need / v) for k, v in rows.items()}
    lam = C / 100
    OUT["hum at 100 Hz: least swing of a length; powers short of 1e-23"] = (least(3, LP**2, lam, "length"),
                                                                             math.log10(1e-23 / least(3, LP**2, lam,
                                                                                 "length")))
    OUT["G alike to 2.2e-5: steps at least"] = 1 / 2.2e-5
    return 0.1 < need < 0.5 and 31 < math.log10(need / swing) < 33 and 17 < math.log10(need / step4) < 19


def tsv():
    """one row a statement: part, what, smallest l, largest l, label, by what"""
    for f in CHECKS:
        f()
    e = lambda x: f"{x:.2g}"
    sh, st, bal = OUT["l, a/l5, l5, a, l8, a/l8, K8 l8^2, n = l/a, share left"], OUT[
        "law, l, N, one step over l"], OUT["balance: powers of ten short"]
    two = lambda i: tuple(f"{e(sh[j + 1][i])} to {e(sh[j][i])}" if sh[j + 1][i] < sh[j][i]
        else f"{e(sh[j][i])} to {e(sh[j + 1][i])}" for j in (0, 2))
    T = "Ell912.lean "
    rows = [
        ("meaning a1",
            "one bend or length read off the shape over a patch: gravity quantum => it is open (never settled with its push)", "", "", "proved", T + "never_both_read"),
        ("meaning a1", "the other way: this reading quantum => gravity quantum", "", "", "proved",
            T + "ell_quantum_gravity_quantum"),
        ("meaning a2",
            "the mean bend at a bare spot: is -56 K8, no swing from gravity's waves; takes the constant's verdict, not the waves'", "", "", "exact", "q03"),
        ("meaning c",
            "the constant an amount with a push of its own: its quantum and gravity's are one number, both ways", "",
                "", "proved; hypotheses on the page", T + "volume_tie, one_verdict; q07"),
        ("meaning c", "plain gravity at one bare spot makes the constant plain", "", "", "proved", T + "bare_spot"),
        ("meaning b",
            "steps => gravity quantum: not steps put in by a plain law (LAW-729 has l = l1/n); steps of an angle, yes, by the theorem", "", "", "exact, by example", "q08"),
        ("meaning b",
            "gravity quantum => steps: not by gravity's waves (they are sound at every real l); whole law: open, print leans to yes (ELLPRINT-912.md)", "", "", "exact, by example", "q08"),
        ("meaning d", "a bare number: nothing pushes it; sound beside quantum gravity's waves; no verdict", "", "",
            "proved", T + "bare_number; q07, q08"),
        ("source", "638, 641: 1/l^2 = K8 - 3/a^2, a remainder: share of the pull left", *two(8), "exact in the shape",
            "q01, q02"),
        ("source", "a wall's reach a (m)", *two(3), "computed", "q02"),
        ("source", "l over a", *two(7), "computed", "q02"),
        ("source", "201: our plane's push, an amount that says which universe is ours", "", "", "ruling",
            "M-RULINGS 201, 687"),
        ("source",
            "659, 660: 1/l = kappa^2 f^2 M/3, a bare number of the heavy field's law; then all universes alike", "",
                "", "READ", "ELL-SOURCE-890.md 1; FOURTH-663.md 1"),
        ("source",
            "729: the push an amount Q kept by a field with one index less than the bulk; l = l1/Q; whole steps assumed", "", "", "READ", "LAW-729.md 1, 4"),
        ("source",
            "676: the bulk's magnetic lines count what a pole or a hole holds; no closed face in an endless bulk", "",
                "", "deduced", "LAW-729.md 8; page 4"),
        ("source", "640, 663: four-index lines through the outside count the dark energy, not l; set aside at 664",
            "", "", "READ", "SECOND-640.md; FOURTH-663.md"),
        ("swing", "one look over a patch l: l's least swing over itself",
            e(OUT["least swing of l, one look over a patch l"][0]),
                e(OUT["least swing of l, one look over a patch l"][1]), "computed, flat waves", "q04"),
        ("swing", "patch under which one look can't show l at all (m)",
            *(e(x) for x in OUT["patch at which one look's swing is 1/l^2 itself (m)"]), "computed", "q05"),
        ("swing", "spread(1/l^2) x spread(four-volume), least, in l_P^2, constant alone", "4.19 = 4 pi/3", "the same",
            "exact", "q06"),
        ("swing", "1/l^2 settled around us, over itself, if K8 goes alone (sky's constant to 2 in 100, recalled)",
            *(e(x) for x in OUT["1/l^2 settled, around us, if K8 goes alone"]), "estimate", "q15"),
        ("swing", "QB asks l open by, push's clock", "4.6e-24", "4.2e-19", "READ", "CLOCK-732.md 4; q16"),
        ("swing", "QB asks l open by, Newton's clock",
            *(e(x) for x in OUT["QB asks l open by: push's clock; Newton's"][1]), "computed from READ",
                "CLOCK-732.md 4; q16"),
        ("steps", "one eight-index line, strength one: one step over 1/l^2", *(f"{e(b)} to {e(a)}" for a,
            b in OUT["one step of a single kind at strength one, over 1/l^2"]), "estimate", "q14"),
        ("steps", "ten directions, five bent: N", e(st[0][2]), e(st[4][2]), "computed on a recalled law", "q12"),
        ("steps", "the same: one step over l (0.80 l_P at our G)", e(st[0][3]), e(st[4][3]),
            "computed on a recalled law", "q12"),
        ("steps", "four counts, our plane one step: the walls' count n", *two(7), "computed", "q10, q12"),
        ("steps", "the same: one step over l", f"{e(st[1][3])} to {e(st[2][3])}", f"{e(st[5][3])} to {e(st[6][3])}",
            "computed", "q12"),
        ("steps", "the same: share of flat arrangements with a one-step sheet",
            *(f"{e(OUT['walls' + chr(39) + ' count n if ours is 1; S; share of flat arrangements with one such sheet'][j][2])} to {e(OUT['walls' + chr(39) + ' count n if ours is 1; S; share of flat arrangements with one such sheet'][j + 1][2])}" for j in (0, 2)), "computed", "q11"),
        ("balance", "how exactly our push has to fit", *(e(x) for x in OUT["the balance of our plane"]), "computed",
            "q13"),
        ("balance", "steps in our push for one step to be the dark energy",
            *(e(x) for x in OUT["steps in our push for one step = dark energy"]), "computed", "q13"),
        ("balance", "kinds of eight-index line at once: for l alone; for the dark energy as well",
            "35 to 36; 170 to 171", "43 to 44; 163 to 164", "estimate", "q14"),
        ("test",
            "balance at 52 um, powers of ten short: least swing; step of ten directions; step of four counts; QB's spread", "", "; ".join(f"{v:.0f}" for v in bal.values()), "estimate", "q17"),
        ("test", "hum at 100 beats a second, least motion against 1e-23: powers of ten short", "19", "19", "estimate",
            "q17"),
        ("test", "our G alike from place to place to 2.2e-5 (CLOCK-732.md 4): number of steps over", "4.5e4", "4.5e4",
            "computed", "q17"),
    ]
    p = os.path.join(tempfile.gettempdir(), "ELL-QUANTUM-912.tsv")
    with open(p, "w", encoding="utf-8") as f:
        f.write("part\tstatement\tat 0.667 nm\tat 10.607 um\tlabel\tby\n")
        for r in rows:
            assert len(r) == 6, r
            f.write("\t".join(r) + "\n")
    print(len(rows), "rows ->", p)


def run(mut):
    global MUT
    bad = 0
    for f in CHECKS:
        MUT = f.__name__ if mut else None
        t = time.time()
        try:
            r = bool(f())
        except Exception as e:                        # a broken copy may crash: that is caught too, and said
            r = False
            if not mut:
                print("   error:", repr(e))
        ok = (not r) if mut else r
        bad += not ok
        d = " ".join(f.__doc__.split())
        print(
            f"{'ok  ' if ok else 'FAIL'} {f.__name__} {'(broken copy caught)' if mut and ok else ''} {time.time() - t:.2f}s  {d if not mut else ''}")
    print(f"{len(CHECKS) - bad}/{len(CHECKS)}", "broken copies caught" if mut else "checks pass")
    return bad


BROKEN = [("(two : br p T = 0) (actP", "(two : br p T = br p T) (actP"), ("(actT : D T = v)\n    (sT",
    "(actT : D T = v + v)\n    (sT"),
          ("(pw : Plain w)", "(pw : w = w)"), ("(pk : Plain k)", "(pk : k = k)"), ("(one : v * w = 1)",
              "(one : v * w = v * w)"),
          ("h : ∀ x, S x → Plain x) {l : R} (r : Read S l) : Plain l",
              "h : ∀ x, S x → S x) {l : R} (r : Read S l) : Plain l"),
          ("(dc : D c = 0)", "(dc : D c = D c)"), ("(st : s * t = 1) : hc = hg", "(st : t = t) : hc = hg"),
          ("f * a = 0 ∧ f * b = 0 ∧ a * b = 0", "f = 0 ∧ a = 0"), ("(hk : k ≠ 0)", "(hk : k = k)"),
          ("(undo : t * g = 1)", "(undo : t = t)"), ("(push : Settled act p v)", "(push : Settled act l v)"),
              ("(pair : br l p = g)", "(pair : br l l = g)")]


def lean():
    src = open(os.path.join(HERE, "Ell912.lean"), encoding="utf-8").read()
    bad = 0
    with tempfile.TemporaryDirectory(dir=HERE) as d:
        def go(txt):
            p = os.path.join(d, "x.lean")
            open(p, "w", encoding="utf-8").write(txt)
            r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55)
            return r.returncode == 0 and "sorry" not in r.stdout
        ok = go(src)
        print("Ell912.lean", "accepted" if ok else "REFUSED")
        bad += not ok
        for a, b in BROKEN:
            assert a in src, a
            r = go(src.replace(a, b))
            bad += r
            print("  broken copy", "ACCEPTED (bad)" if r else "refused", "|", b[:70].replace("\n", " "))
    return bad


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--lean":
        sys.exit(1 if lean() else 0)
    if a == "--tsv":
        tsv()
        sys.exit(0)
    if a == "--numbers":
        for f in CHECKS:
            f()
        for k, v in OUT.items():
            print(k, ":", v)
        sys.exit(0)
    sys.exit(1 if run(a == "--mutants") else 0)
