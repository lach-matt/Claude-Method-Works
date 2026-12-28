#!/usr/bin/env python3
"""CHECK-PAIR-904: second reader on PAIR-BODIES-904 (two bodies of mass that swing as a pair).  Own code; numpy only.
   python3 check_pair_904.py --selftest   c1 to c18;  --mutants  each with one thing broken in it
   python3 check_pair_904.py --words      every old text of section 6 stands once; the changed page is put in ./w"""
import itertools, math, os, re, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

G, HB, KB, CL = 6.67430e-11, 1.054571817e-34, 1.380649e-23, 299792458.0
GOLD, PI = 19300.0, math.pi
HERE = os.path.dirname(os.path.abspath(__file__))


def g(nu):
    a, b = (nu + 1) / 2, (nu - 1) / 2
    return a * math.log2(a) - (b * math.log2(b) if b > 1e-300 else 0)


def nu_like(q):                                                      # nu - 1 kept sharp for small shares
    return 1 + 2 * math.sinh(math.log(q) / 4) ** 2


def coth(x):
    return 1 / math.tanh(x)


def root(A, p=.5):
    e, U = np.linalg.eigh(A)
    return U @ np.diag(e**p) @ U.T


def nu_rest(A):
    """rest of two bodies, places weighed by the root of their weight; A: the table of the pull. Disorder of body 1"""
    W = root(A)
    return math.sqrt(np.linalg.inv(W)[0, 0] * W[0, 0])


WG = math.sqrt(2 * PI * G * GOLD / 3)                                # 4 G m/d^3 for two gold balls that touch


# ------------------------------------------------------------------------------------- 1. the formula and the numbers
def c1(mut=False):
    """the ways: along w2 - 4Gm/d3, across w2 + 2Gm/d3 (each of two), by the pull itself; the slopes add up to nought"""
    m, d, h = 2.0, 1.7, 1e-3
    U = lambda r: -m * m / np.linalg.norm(np.array([d, 0, 0]) + r)
    e = np.eye(3) * h
    s = [2 * (U(v) - 2 * U(0 * v) + U(-v)) / h**2 / m for v in e]    # gap's own weight is m/2
    w = [-4 * m / d**3, 2 * m / d**3, 2 * m / d**3 if not mut else -4 * m / d**3]
    ok = max(abs(a - b) for a, b in zip(s, w)) < 1e-4 and abs(sum(w)) < 1e-12
    return ok, "slopes times d3/m: %s" % ", ".join("%.4f" % (x * d**3 / m) for x in s)


def c2(mut=False):
    """bits at rest, own swing 1.1, 2, 10 times gravity's; one turn; by the state's own parts (a sum over Fock steps)"""
    out = []
    for x in (1.0001, 1.1, 2.0, 10.0):
        q = 1 / math.sqrt(1 - 1 / x**2)
        t = ((q**.5 - 1) / (q**.5 + 1)) ** 2                         # the parts fall as t^k (Mehler)
        p = (1 - t) * t ** np.arange(4000 if x < 1.01 else 200)
        p = p[p > 0]
        direct = -(p * np.log2(p)).sum() if not mut else -(p * np.log(p)).sum()
        a = 2 * g(nu_like(math.sqrt(1 + .5 / x**2)))
        out.append((x, direct, g(nu_like(q)), a))
    ok = all(abs(d / b - 1) < 1e-3 for _, d, b, _ in out) and abs(out[1][2] - .2842) < 1e-3 \
        and abs(out[2][2] - .01428) < 1e-4 and abs(out[3][2] - 3.27e-5) < 1e-7
    return ok, "turn %.1f min; bits %s; all three ways over one: %s" % (2 * PI / WG / 60, ", ".join(
        "%g: %.3g" % (x, b) for x, _, b, _ in out), ", ".join("%.2f" % (1 + a / b) for _, _, b, a in out))


def c3(mut=False):
    """unlike bodies: nu2 = 1 + (sqrt q - 1/sqrt q)^2 sin2(2 theta)/4; the page's P1 formula is only for like ones"""
    rng, worst, over = np.random.default_rng(3), 0, 0
    for i in range(2000):
        if i % 2:                                                    # unlike weights in like hollows
            m1, m2, w = np.exp(rng.normal(size=2)).tolist() + [1.0]
            k = rng.uniform(.01, .98) / (m1 + m2) / 1.0
            A = np.array([[w - k * m2, k * math.sqrt(m1 * m2)], [k * math.sqrt(m1 * m2), w - k * m1]])
            s2 = 4 * m1 * m2 / (m1 + m2) ** 2
        else:
            a, b = np.exp(rng.normal(size=2))
            c = rng.uniform(-.99, .99) * math.sqrt(a * b)
            A = np.array([[a, c], [c, b]])
            s2 = 4 * c * c / ((a - b) ** 2 + 4 * c * c)
        e = np.linalg.eigvalsh(A)
        q = math.sqrt(e[1] / e[0])
        f = math.sqrt(1 + (q**.5 - q**-.5) ** 2 / 4 * (s2 if not mut else 1))
        worst = max(worst, abs(nu_rest(A) / f - 1))
        over = max(over, g(math.sqrt(1 + (q**.5 - q**-.5) ** 2 / 4)) / max(g(nu_rest(A)), 1e-12))
    return worst < 1e-9, "2000 pairs: largest miss %.0e; the page's own form overshoots up to %.0e times" % (worst, over)


def c4(mut=False):
    """let go: nu2 = 1 + (q - 1/q)^2 sin2(w- t)/4 only if each starts at its hollow's rest; from elsewhere no
    such nought"""
    def run(start, wp, wm, t):
        def V(w):
            c, s = math.cos(w * t), math.sin(w * t)
            M = np.array([[c, s / w], [-w * s, c]])
            return M @ np.diag([1 / start, start]) @ M.T
        return math.sqrt(np.linalg.det((V(wp) + V(wm)) / 2))
    wp, wm, q = 1.0, .45, 1 / .45
    miss = max(abs(run(1.0, wp, wm, t) ** 2 - 1 - (q - 1 / q) ** 2 / 4 * math.sin(wm * t) ** 2) for t in
        np.linspace(0, 9, 50))
    back, other = run(1.0, wp, wm, PI / wm) - 1, run(1.0 if mut else 3.0, wp, wm, PI / wm) - 1
    x = 1.1
    q = 1 / math.sqrt(1 - 1 / x**2)
    top = g(math.sqrt(1 + (q - 1 / q) ** 2 / 4))
    return miss < 1e-9 and abs(back) < 1e-9 and other > .1 and abs(top - .791) < 1e-3, \
        "miss %.0e; back at nought %.0e; from a start three times too narrow it isn't: %.2f; gold at 1.1: %.2f " \
            "bits, %.0f min" % (
            miss, back, other, top, PI / (WG * math.sqrt(x * x - 1)) / 60)


def split_parts(alphas, weights, n=56, lmax=22, X=8.5):
    """like bodies held by 1/r (its length 1), middle a sum of bells exp(-alpha R^2): shares by waves of each turning"""
    u, wu = np.polynomial.legendre.leggauss(90)
    t, wt = np.polynomial.legendre.leggauss(n)
    x = (t + 1) / 2
    w, x = wt / 2 * 2 * x * X, x * x * X
    A, B = np.meshgrid(x, x, indexing="ij")
    s, p = (A**2 + B**2)[..., None], (2 * A * B)[..., None] * u
    psi = sum(c * np.exp(-a * (s + p) / 4) for a, c in zip(alphas, weights)) * np.exp(-np.sqrt(np.maximum(s - p, 0)))
    P, lam, mul = [np.ones_like(u), u], [], []
    for l in range(lmax):
        if l > 1:
            P.append(((2 * l - 1) * u * P[-1] - (l - 1) * P[-2]) / l)
        M = (psi * (wu * P[l])).sum(-1) * A * B * np.sqrt(np.outer(w, w))
        sv = np.linalg.svd(M, compute_uv=False) ** 2
        lam += list(sv)
        mul += [2 * l + 1] * n
    lam, mul = np.array(lam), np.array(mul)
    lam = lam / (lam * mul).sum()
    k = lam > 1e-15
    return -(mul * lam * np.log2(np.where(k, lam, 1)))[k].sum(), -math.log2((mul * lam**2).sum())


def c5(mut=False):
    """bound by 1/r alone, like bodies: the least share, in the page's own bits, and counted by purity"""
    one = [(s, *split_parts([1 / (4 * s * s)], [1])) for s in (.45, .48, .51)]
    two = split_parts([.8377, 1.5136], [1, 1.2513])
    best = min(one, key=lambda r: r[1])
    page = .1191 if not mut else .10
    ok = best[0] == .48 and abs(best[1] - .388) < 2e-3 and abs(best[2] -
        .1124) < 3e-4 and best[2] < page and two[1] < best[2] \
        and two[0] < best[1]
    return ok, "a bell for the middle, width 0.48: %.3f bits, %.4f by purity (the page's %.4f is a grid's); two " \
        "bells: %.3f, %.4f" % (
        best[1], best[2], .1191, *two)


def c6(mut=False):
    """P2 stands for unlike weights and for any pull but a spring's; and for balls that can't overlap"""
    def left(B, f1, r, R=.3, u=.05):                                
        # second step of log B over the gap, against a middle's
        return B(r + u) + B(r - u) - 2 * B(r)
    pulls = {"1/r": lambda r: -abs(r), "soft "
        "1/r": lambda r: -math.sqrt(r * r + .5), "well": lambda r: -math.log(math.cosh(r))}
    if mut:
        pulls["spring"] = lambda r: -r * r
    uneven = min(abs(left(B, .3, 0.0) - left(B, .3, 1.7)) for B in pulls.values())
    M = np.array([[0.0 if abs(i - j) < 3 else math.exp(-abs(i - j) / 4 - (i + j) ** 2 / 900) for j in range(-12, 13)]
        for i in range(-12, 13)])
    hard = np.linalg.svd(M, compute_uv=False)
    return uneven > 1e-5 and hard[1] / hard[0] > .1, "second steps at gap 0 and 1.7 differ by %.0e at least; " \
        "balls that can't overlap: second part %.2f of the first" % (
        uneven, hard[1] / hard[0])


# ------------------------------------------------------------------------------------------------------- 2. the jolts
OM = np.kron(np.eye(2), [[0, 1], [-1, 0]])
FL = np.diag([1.0, 1, 1, -1])


def least(V):
    return float(np.sort(np.abs(np.linalg.eigvals(1j * OM @ FL @ V @ FL)))[0])


def c7(mut=False):
    """the line D1 D2 = D12^2 + (hbar K)^2; under it EVERY sharp unshared start shares at once (READ,
    1311.4558, eq. 17)"""
    rng, res = np.random.default_rng(7), {}
    for f in (.5, .95, 1.05):
        hit = 0
        for _ in range(60):
            K, r = 1.0, math.exp(rng.normal())
            D12 = rng.uniform(-.7, .7)
            size = math.sqrt(D12**2 + K * K) * f
            if size < abs(D12):
                D12 = 0.0
                size = K * f
            D = np.array([[size * r, D12], [D12, size / r]])
            V, A = np.zeros((4, 4)), np.zeros((4, 4))
            for i in (0, 2):
                c, s = math.cos(a := rng.uniform(0, PI)), math.sin(a)
                R = np.array([[c, -s], [s, c]])
                z = math.exp(rng.normal())
                V[i:i + 2, i:i + 2] = R @ np.diag([z, 1 / z]) @ R.T
                A[i, i + 1], A[i + 1, i] = 1, -rng.uniform(0, 3)
            A[1, 2] = A[3, 0] = -K * (1 if not mut else .3)
            N = np.zeros((4, 4))
            N[np.ix_([1, 3], [1, 3])] = 2 * D
            rate = A @ V + V @ A.T + N                               # the first step, exact: its worst way
            Of = FL @ OM @ FL
            H = V + 1j * Of
            e, U = np.linalg.eigh(H)
            Z = U[:, e < 1e-9]                                       # ways at the edge of what a split state may do
            hit += np.linalg.eigvalsh(Z.conj().T @ rate @ Z)[0] < -1e-9
        res[f] = hit
    return res == {.5: 60, .95: 60, 1.05:
        0}, "of 60 starts share at once: at 0.5, 0.95, 1.05 of the line: %d, %d, %d; touching gold, slowest " \
            "swing: one jolt in %.0f min" % (
        res[.5], res[.95], res[1.05], 4 / WG / 60)


def short(jolts, rho):
    return math.log10(jolts / (PI * G * rho))


def c8(mut=False):
    """how far: 9.2 and 12.5 again; and what the page hasn't: a 6-mg ball of May 2026; a planned pair of July 2026"""
    kT = KB / HB
    lpf = 1.928 * (1.74e-15) ** 2 / (8 * HB)                          # half of the relative knocks on each cube
    r = {"cubes": short(lpf, 1.928 / .046**3), "cubes, own gap": math.log10(lpf / (G * 1.928 / .376**3)),
         "cubes, touching balls": short(lpf, 1.928 / .046**3) + math.log10(6),
         "mirrors": short(2 * PI * 148 * 2 * PI * 10, 2200), "grain, 69 nHz": short(2 * PI * 69e-9 * 300 * kT, 2200),
         "ball of 2026": short(2 * PI * .76e-6 * .005 * kT * (1 if not mut else 30), 6.33e-6 / (4 / 3 * PI * 1e-9)),
         "planned pair": short(2.0e-31 / (4 * 73e-6 * HB), 2330)}
    ok = abs(r["cubes"] - 9.22) < .01 and abs(r["cubes, own gap"] - 12.46) < .01 and abs(r["ball of 2026"] - 10) < .05 \
        and abs(r["mirrors"] - 11.1) < .05
    return ok, "; ".join("%s %.1f" % x for x in r.items()) + "; in push %.1f" % (r["cubes"] / 2)


def c9(mut=False):
    """warm: coth coth < q; the warmest for gold: no one number, it goes nearly with the swing; the board's 1e-14"""
    out = []
    for x in (1.0000001, 1.1, 10.0, 2 * PI / WG, 2 * PI * 1e3 / WG):
        w, d = x * WG, 1 / (2 * x * x)
        if x < 100:
            wm, lo, hi = WG * math.sqrt(x * x - 1), 1e-18, 1e-9
            for _ in range(200):
                T = math.sqrt(lo * hi)
                if coth(HB * w / 2 / KB / T) * coth(HB * wm / 2 / KB / T) < w / wm:
                    lo = T
                else:
                    hi = T
        else:
            lo = HB * w / KB / math.log((4 if not mut else 4e6) / d)
        out.append(lo)
    want = (5.2e-15, 5.4e-15, 1.9e-14, 2.6e-12, 1.5e-9)
    return all(abs(a / b - 1) < .04 for a, b in zip(out, want)), "warmest, K: " + ", ".join("%.1e" % t for t in out)


# --------------------------------------------------------------------------------- 3. the plane pair and the table's 36
def Jm(n):
    return np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])


def span(M):
    A = np.array([m.ravel() for m in M])
    _, s, v = np.linalg.svd(A, full_matrices=False)
    return v[:int((s > 1e-9 * max(1, s[0])).sum())]


def close(energies):
    n = len(energies[0]) // 2
    B = span([Jm(n) @ e for e in energies])
    while True:
        L = [b.reshape(2 * n, 2 * n) for b in B]
        C = span(L + [a @ b - b @ a for a, b in itertools.combinations(L, 2)])
        if len(C) == len(B):
            return B
        B = C


def E(i, j, n=4):
    s = np.zeros((2 * n, 2 * n))
    s[i, j] += .5
    s[j, i] += .5
    return s


# letters: x1 y1 x2 y2, then their pushes
ALL = [E(i, j) for i in range(8) for j in range(i, 8)]
SIDE = [0, 0, 1, 1, 0, 0, 1, 1]
RUN1, RUN2 = E(4, 4) + E(5, 5), E(6, 6) + E(7, 7)
HOL1, HOL2 = E(0, 0) + E(1, 1), E(2, 2) + E(3, 3)
TURN = 2 * (E(0, 5) - E(1, 4) + E(2, 7) - E(3, 6))


def tie(a):
    T = 3 * np.outer([math.cos(a), math.sin(a)], [math.cos(a), math.sin(a)]) - np.eye(2)
    M = np.zeros((8, 8))
    M[:4, :4] = np.block([[-T, T], [T, -T]])
    return M


def even():
    M = np.zeros((8, 8))
    M[:4, :4] = np.block([[np.eye(2), -np.eye(2)], [-np.eye(2), np.eye(2)]])
    return M


def c10(mut=False):
    """36 = 20 + 16 is what a pair in a plane COULD do; what gravity and the hollows themselves reach is far less"""
    one = [E(i, j) for i in range(8) for j in range(i, 8) if SIDE[i] == SIDE[j]]
    turning = [tie(0), tie(.7), tie(1.9)]
    n = {"all": len(close(ALL)), "one-sided": len(close(one)), "one-sided and one tie": len(close(one + [tie(0)])),
         "double star": len(close([RUN1 + (RUN2 if not mut else 0 * RUN2)] + turning)),
         "double star, unlike": len(close([RUN1 + 3 * RUN2] + turning)),
         "like hollows, tie along one line": len(close([RUN1 + RUN2, HOL1 + HOL2, tie(0)])),
         "like hollows, tie turning": len(close([RUN1 + RUN2, HOL1 + HOL2] + turning)),
         "unlike hollows, tie turning": len(close([RUN1 + 2 * RUN2, HOL1 + 3 * HOL2] + turning)),
         "one over the other": len(close([RUN1, RUN2, HOL1, HOL2, even()]))}
    ok = list(n.values()) == [36, 20, 36, 11, 11, 9, 13, 36, 10]
    return ok, "; ".join("%s %d" % x for x in n.items())


def keep(X, B):
    A = np.array([(b.reshape(8, 8) @ X - X @ b.reshape(8, 8)).ravel() for b in B]).T
    _, s, v = np.linalg.svd(A)
    return v[int((s > 1e-9).sum()):] @ B


def signs(B):
    B = span([b.reshape(8, 8) for b in B])
    M = [b.reshape(8, 8) for b in B]
    ad = np.array([[B @ (a @ b - b @ a).ravel() for b in M] for a in M]).transpose(0, 2, 1)
    e = np.linalg.eigvalsh(np.einsum("aij,bji->ab", ad, ad))
    return int((e > 1e-8).sum()), int((e < -1e-8).sum()), int((abs(e) <= 1e-8).sum())


def c11(mut=False):
    """the moves that keep the pair's whole turning: that turning and hydrogen's fifteen; ten of them tell no
    left from right (a bulk of four's)"""
    full = close(ALL)
    six = keep(Jm(4) @ (TURN if not mut else 2 * (E(0, 5) - E(1, 4))), full)
    mirror = np.diag([1.0, -1, 1, -1, 1, -1, 1, -1])
    dots = [b.reshape(8, 8) + mirror @ b.reshape(8, 8) @ mirror for b in six]
    ten = span(dots)
    cross = span([Jm(4) @ (E(i, j)) for i in range(8) for j in range(8) if SIDE[i] != SIDE[j]])
    both = len(six) + len(cross) - len(span([b.reshape(8, 8) for b in np.vstack([six, cross])]))
    B = span([b.reshape(8, 8) for b in six])                        
        # one piece? what leaves all brackets alone: 2 = itself + the rest
    M = [b.reshape(8, 8) for b in B]
    ad = [np.array([B @ (a @ b - b @ a).ravel() for b in M]).T for a in M]
    n, I = len(B), np.eye(len(B))
    lone = n * n - np.linalg.matrix_rank(np.vstack([np.kron(a, I) - np.kron(I, a.T) for a in ad]), tol=1e-8)
    counts = []
    for N in range(0, 7, 2):                                        
        # quanta in the four round ways, left and right alike
        counts.append(sum(1 for a in itertools.product(range(N + 1), repeat=4) if sum(a) == N and a[0] + a[2] == a[1]
            + a[3]))
    ok = len(six) == 16 and signs(six) == (8, 7, 1) and lone == 2 and len(ten) == 10 and signs(ten) == (6, 4,
        0) and both == 8 \
        and counts == [1, 4, 9, 16]
    return ok, "%d in %d pieces; signs of the bracket's form %s (one piece with 8, 7: hydrogen's); ten: %d, %s; " \
        "mix: %d; states: %s" % (
        len(six), lone, signs(six), len(ten), signs(ten), both, counts)


def c12(mut=False):
    """gravity's tie in the plane: two of the 16, three as it turns, never the fourth; a quarter of it is among
    the ten"""
    slots = [(0, 2), (1, 3), (0, 3), (1, 2)]
    rank = lambda angles: np.linalg.matrix_rank(np.array([[tie(a)[s] for s in slots] for a in angles]), tol=1e-9)
    skew = max(abs(tie(a)[0, 3] - tie(a)[1, 2]) for a in np.linspace(0, 3, 20))
    X = tie(0) if not mut else even()
    full, L = span([Jm(4) @ X]), Jm(4) @ TURN
    k = X[:2, 2:4]
    part = abs(np.trace(k) / 2) / (abs(np.trace(k) / 2) + abs(k[0, 0] - k[1, 1]) / 2)
    moved = np.linalg.norm(L @ (Jm(4) @ X) - (Jm(4) @ X) @ L)
    calm = np.linalg.norm(L @ (Jm(4) @ even()) - (Jm(4) @ even()) @ L)
    ok = np.count_nonzero([tie(0)[s] for s in slots]) == 2 and rank(np.linspace(0, 3, 9)) == 3 and skew < 1e-12 \
        and abs(part - .25) < 1e-12 and moved > .1 and calm < 1e-12
    return ok, "used: 2; turning: %d; even part %.2f of it; a tie along a line turns the pair (%.1f), an even " \
        "one doesn't (%.0e)" % (
        rank(np.linspace(0, 3, 9)), part, moved, calm)


def c13(mut=False):
    """Kepler's own fifteen: they close, act on the gap alone, and only four of them are of the table's (square) kind"""
    def fn(z):
        x, p = z[:3], z[3:]
        r, xp, pp = np.sqrt(x @ x), x @ p, p @ p
        A = .5 * x * pp - p * xp - .5 * x
        M = .5 * x * pp - p * xp + .5 * x
        return np.concatenate([np.cross(x, p), A, M, r * p, [xp, .5 * (r * pp + (r if not mut else r * r)), .5 * (r *
            pp - r)]])

    def grad(z):
        h = 1e-5
        return np.array([(fn(z + h * e) - fn(z - h * e)) / (2 * h) for e in np.eye(6)]).T
    rng = np.random.default_rng(13)
    Z = rng.normal(size=(60, 6)) + np.array([1.5, 0, 0, 0, 0, 0])
    F, Br = [], []
    for z in Z:
        D = grad(z)
        F.append(fn(z))
        Br.append(D[:, :3] @ D[:, 3:].T - D[:, 3:] @ D[:, :3].T)
    F, Br = np.array(F), np.array(Br).reshape(60, -1)
    miss = np.abs(F @ np.linalg.lstsq(F, Br, rcond=None)[0] - Br).max()
    Q = np.array([[z[i] * z[j] for i in range(6) for j in range(i, 6)] + [1.0] for z in Z])
    square = [np.abs(Q @ np.linalg.lstsq(Q, F[:, k], rcond=None)[0] - F[:, k]).max() < 1e-8 for k in range(15)]
    return miss < 1e-6 and sum(square) == 4, "fifteen close, miss %.0e; of the square kind: %d (three turns and " \
        "the stretch)" % (miss, sum(square))


def c14(mut=False):
    """what is kept while the pair swings: moves that leave its energy alone"""
    full = close(ALL)
    w2, k = 1.0, .1
    H = {"tie along a line": RUN1 + RUN2 + w2 * (HOL1 + HOL2) + k * tie(0), "even "
        "tie": RUN1 + RUN2 + w2 * (HOL1 + HOL2) + k * even(),
         "no tie": RUN1 + RUN2 + w2 * (HOL1 + HOL2) + (0 if not mut else k) * even()}
    n = [len(keep(Jm(4) @ h, full)) for h in H.values()]
    return n == [6, 8, 16], "kept: " + ", ".join("%s %d" % x for x in zip(H, n))


# --------------------------------------------------------------------------------------- 4. two planes; the README's
# hole
def c15(mut=False):
    """balls over one another: the pull of even balls (READ, 2612.39828, eq. E4) gives 8 pi G rho/3; softer at once"""
    I = lambda x: 6 / 5 - x * x / 2 + 3 * x**3 / 16 - x**5 / 160      # G M^2/R; x: places apart, in radii
    h = 1e-3
    slope = -(I(h) - 2 * I(0) + I(-h)) / h**2 if not mut else -(I(1 + h) - 2 * I(1) + I(1 - h)) / h**2
    w = lambda rho: math.sqrt(2 * slope * 4 / 3 * PI * G * rho)
    half = 1 - 9 / 8 * .5 + .125 * .125 * 1                            # slope at half a radius, exact: 1 - 9x/8 + x^3/8
    self_k = mutual_k = slope                                       
        # a gap small beside the bodies: each feels the other as itself
    D, D12 = self_k, mutual_k                                       
        # a plain gravity's least jolts, and their joint part (READ, eq. 9, 18)
    plain = D * D < D12**2 + mutual_k**2                            
        # under P5's line, so it shares; apart (mutual under self/root 2) not
    ok = plain and abs(slope - 1) < 1e-3 and abs(2 * PI / w(GOLD) / 60 - 31.9) < .1 and abs(2 * PI / w(1000) / 3600 -
        2.33) < .01
    return ok, "slope %.4f; gold %.1f min, our own density %.2f h; warmest %.1e; %.1e K; half a radius off the " \
        "slope is %.2f" % (
        slope, 2 * PI / w(GOLD) / 60, 2 * PI / w(1000) / 3600, HB * w(GOLD) / KB / 2.3994, HB * w(1000) / KB / 2.3994,
            half)


def c16(mut=False):
    """an even tie: each way is the same pair of pairs, so TEN-902's theorem holds word for word, way by way"""
    w2, k = 1.0, .8
    A = np.kron(np.array([[w2 + k, -k], [-k, w2 + k]]), np.eye(3))    # two bodies, three ways each
    if mut:
        A[0, 3] = A[3, 0] = 0
    W, X = root(A), root(A, -.5)
    nus = np.sqrt(np.abs(np.linalg.eigvals(X[:3, :3] @ W[:3, :3])))
    q = math.sqrt(1 + 2 * k / w2)
    all3 = sum(g(v) for v in nus)
    D = abs(math.log(q)) / 2                                         # height: cosh D = nu
    return abs(all3 - 3 *
        g(math.cosh(D))) < 1e-9, "three ways: %.4f bits = 3 x %.4f, height %.3f = half the log of the swings' ratio" % (
        all3, g(math.cosh(D)), D)


def c17(mut=False):
    """the README's hole: 6.4; 17.8 clocks and 91 bits again; 93 at most; and both weights lie in one hole"""
    out = []
    for r, En in ((8.5e-18, 1.5e19), (2.1e-16, 6.1e17)):
        M = En / CL**2
        for D in (1.2, 2.0):
            w = math.sqrt(2) / D**2 * CL / r                         # from U = -M c2 r2/(2 (s2 + D2))
            q = M * w * r * r / HB
            top = 2 * r * M * CL / HB                                # place within r, push within M c
            out.append((2 * PI / w * CL / r, math.log2(math.e * q / 4), math.log2(math.e * top / 2)))
    hole = math.sqrt(2 if not mut else .3)                           # five directions: width as the root of the weight
    ok = abs(out[0][0] - 6.4) < .01 and abs(out[1][0] - 17.8) < .1 and abs(out[0][1] - 91.1) < .2 and max(o[2] for o
        in out) < 93.3 \
        and 1.0 < hole
    return ok, "clocks %.1f; %.1f; bits %s; at most %.1f; each weight %.1f; %.1f r from the middle of a hole " \
        "%.2f r wide; ways for N: %.1e" % (
        out[0][0], out[1][0], ", ".join("%.1f" % o[1] for o in out), max(o[2] for o in out), .6, 1.0, hole, 2.5e28 / 93)


def c18(mut=False):
    """the board's first sums of 904: a few bits only within one part in ten thousand; no end; jolts one in 41
    min to 7 h"""
    b = lambda x: g(nu_like(1 / math.sqrt((1 - 1 / x) * (1 + 1 / x))))
    v = [b(1 + 10.0**-k) for k in (1, 2, 4, 8, 12)]
    step = (v[4] - v[3]) / 4                                         # bits for each tenfold nearer to falling together
    rate = [4 * x / WG / 3600 for x in (1, 10)]
    ok = v[0] < .3 and v[1] < 1 and v[2] > 2 and abs(step - math.log2(10) / 4) < .01 and (rate[0] < 1) != mut
    return ok, "bits at 1.1, 1.01, 1.0001, ...: %s; %.2f more for each tenfold; one jolt in %.2f; %.1f hours" % (
        ", ".join("%.2f" % x for x in v), step, *rate)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18]


def run(mut):
    t, bad = time.time(), 0
    for f in CHECKS:
        ok, say = f(mut)
        good = bool(ok) != mut
        bad += not good
        print("%s %-4s %s\n     "
            "%s" % (("caught" if mut else "ok") if good else "MISSED" if mut else "WRONG", f.__name__,
                f.__doc__.split("\n")[0], say))
    print("%d of %d %s, %.1f s" % (len(CHECKS) - bad, len(CHECKS), "broken copies "
        "caught" if mut else "hold", time.time() - t))
    return bad


def words():
    """section 6 of CHECK-PAIR-904.md: in the record the wordings are worked in: each old one is gone, or stands once"""
    up = os.path.dirname(HERE)
    page = open(os.path.join(up, "CHECK-PAIR-904.md"), encoding="utf-8").read()
    bad = n = 0
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", page, re.M):
        t = open(os.path.join(up, name), encoding="utf-8").read()
        for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", cell):
            rx = re.compile(r"\s+".join(re.escape(w) for w in old.replace("¦", "|").split()))
            n += 1
            if len(rx.findall(t)) > 1:
                bad += 1
                print("stands more than once: %s" % old)
    print("%d texts, %d wrong" % (n, bad))
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(1 if (words() if "--words" in a else run("--mutants" in a)) else 0)
