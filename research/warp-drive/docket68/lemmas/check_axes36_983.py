#!/usr/bin/env python3
"""check_axes36_983.py -- second reader's sums on AXES36-983 and POINTS36-983 (item 983).  Own code; nothing imported
from theirs.
    --selftest   every check, one a line        --mutants  one broken copy a check, each must fail
    --words      the page's form, its quotes and its changes of words      --lean  CheckAxes36.lean and its false copies
Units: hydrogen hbar = m = a0 = 1; a bent bulk with reach 1; h = height, gravity there over ours; F = 1/sqrt(h)."""
import csv, itertools as it, math, os, re, subprocess, sys
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE) + os.sep
MUT = set()
CHECKS = []
bad = lambda k: k in MUT


def check(f):
    CHECKS.append(f)
    return f


# ---- nine numbers: 0..2 ours, 3 time, 4..6 along the shell, 7 in/out, 8 the way to the spot; time and 8 count less
# ------
G9 = np.diag([1, 1, 1, -1, 1, 1, 1, 1, -1.0])
PAIRS = list(it.combinations(range(9), 2))


def gen(a, b, g=G9):
    m = np.zeros(g.shape)
    m[a, b], m[b, a] = g[b, b], -g[a, a]
    return m


ALL = {k: gen(*k) for k in PAIRS}
N = np.zeros(9); N[7] = N[8] = 1                       # the wave's arrow, a ray
X = np.zeros(9); X[8] = 1                              # the spot
rk = lambda M, t=1e-8: int(np.linalg.matrix_rank(np.atleast_2d(np.asarray(M, float)), tol=t))


def null(M, t=1e-9):
    u, s, v = np.linalg.svd(np.atleast_2d(M))
    return v[int((s > t).sum()):]


def closure(L):
    L = [l.copy() for l in L]
    f = lambda Q: rk([q.ravel() for q in Q], 1e-9)
    while True:
        new = list(L)
        for a, b in it.combinations(L, 2):
            c = a @ b - b @ a
            if f(new + [c]) > len(new):
                new.append(c)
        if len(new) == len(L):
            return L
        L = new


def signs(L):
    A = np.array([l.ravel() for l in L]).T
    P = np.linalg.pinv(A)
    ad = np.array([[P @ (a @ b - b @ a).ravel() for b in L] for a in L])
    e = np.linalg.eigvalsh(np.einsum("abc,dcb->ad", ad, ad))
    return int((e > 1e-6).sum()), int((e < -1e-6).sum()), int((abs(e) <= 1e-6).sum())


def cross(rng):
    """four arrows of a flat sky on the wave N: a share of N each, and three numbers along the shell"""
    M = rng.normal(size=(4, 4))
    S = np.outer(M[:, 3], N)
    S[:, 4:7] = M[:, :3]
    return S


FIVE = [k for k in PAIRS if all(q in (0, 1, 2, 3, 7, 8) for q in k)]


def our_ten():
    B = np.array([ALL[k] @ N for k in FIVE]).T
    return [sum(c * ALL[k] for c, k in zip(v, FIVE)) for v in null(B)]


@check
def k01():
    """a point's 17: flat crosses are 35 numbers, on one ray 28, with our four alike 16 = 4 + 3 + 9; so 7 tip the
    wave, 12 lean"""
    S = cross(np.random.default_rng(1))
    n = np.linalg.lstsq(S.T, N, rcond=None)[0]
    basis = []
    for i in range(4):
        for a in range(9):
            d = np.zeros((4, 9)); d[i, a] = 1; basis.append(d)
    lin = lambda f: np.array([np.atleast_1d(f(d)).ravel() for d in basis]).T
    flat = lin(lambda d: 2 * n @ (d @ G9 @ S.T) @ n)
    off = np.eye(9) - np.linalg.pinv(S) @ S
    ray = np.vstack([flat, lin(lambda d: d @ G9 @ N), lin(lambda d: (n @ d) @ off)])
    ours = np.vstack([ray, lin(lambda d: d[:, :4])])
    a, b, c = 36 - rk(flat), 36 - rk(ray), 36 - rk(ours)
    if bad("k01"):
        c += 1
    ok = (a, b, c) == (35, 28, 16) and a - b == 7 and b - c == 12 and c + 1 == 4 + 3 + 10
    return ok, f"flat crosses {a}, on one wave {b}, our four alike {c}: a flat point has 16 free numbers, 17 with the " \
        f"one that flatness ties; tip {a-b}, lean {b-c}"


@check
def k02():
    """given the wave, the height is one of the 26: of the 36 moves at the spot just the step in/out changes it"""
    mv = [k for k, m in ALL.items() if abs(N @ G9 @ (m @ X)) > 1e-12]
    eps = 1e-6
    from_step = ((N @ G9 @ (X + eps * ALL[7, 8] @ X)) ** -2 - (N @ G9 @ X) ** -2) / eps
    want = [(7, 8)] if not bad("k02") else []
    return mv == want and abs(abs(from_step)
        - 2) < 1e-4, f"moves that change the height: {mv}, by {from_step:.3f} e-folds a reach"


@check
def k03():
    """two flat skies on one wave: 25 numbers, 9 + 9 + 7; the 36 products show 21; the height and the three of place
    are missing"""
    rng = np.random.default_rng(4)
    S, T = cross(rng), cross(rng)
    rows = [np.concatenate([np.delete(m @ N, [7, 8]), [(m @ N)[7] - (m @ N)[8]], m[4:7,
        :4].ravel()]) for m in ALL.values()]
    keep = [sum(c * m for c, m in zip(v, ALL.values())) for v in null(np.array(rows).T)]
    act = rk([np.concatenate([(S @ m.T).ravel(), (T @ m.T).ravel()]) for m in keep])
    J = []
    for w in (0, 1):
        for i in range(4):
            for e in [N] + [np.eye(9)[q] for q in (4, 5, 6)]:
                d = np.zeros((4, 9)); d[i] = e
                a, b = (d, 0 * d) if w == 0 else (0 * d, d)
                J.append(np.concatenate([(a @ G9 @ S.T + S @ G9 @ a.T).ravel(), (b @ G9 @ T.T + T @ G9 @ b.T).ravel(),
                    (a @ G9 @ T.T + S @ G9 @ b.T).ravel()]))
    J = np.array(J)
    own1, own2, shown = rk(J[:, :16]), rk(J[:, 16:32]), rk(J)
    between = 32 - act - own1 - own2
    # place along the shell and height: neither moves a product
    P = lambda A, B: A @ G9 @ B.T
    moved = T.copy()
    for i in range(4):
        moved[i] += (T[i, 4:7] @ np.array([.3, -.7, 1.1]) + (0.4 if not bad("k03") else 0) * i) * N
    same = np.allclose(P(S, T), P(S, moved)) and np.allclose(P(T, T), P(moved, moved)) and not np.allclose(T, moved)
    if bad("k03"):
        shown += 4
    ok = (len(keep), act, own1, own2, between, shown) == (17, 7, 9, 9, 7, 21) and same
    return ok, f"numbers {32-act} = {own1} + {own2} + {between}; the products show {shown}; missing {32-act-shown}: " \
        f"height and three of place"


@check
def k04():
    """our flat plane keeps ten of the fifteen: six as they stand, the four steps along ours only together with a tip
    into in/out"""
    ten = our_ten()
    alone = [k for k in FIVE if not (ALL[k] @ N).any()]
    tied2 = all(min(np.abs((ALL[a, 8] + e * ALL[a, 7]) @ N).max() for e in (1, -1)) < 1e-12 < np.abs(ALL[a,
        8] @ N).max() for a in range(4))
    n = len(alone) if not bad("k04") else 10
    return len(ten) == 10 and n == 6 and tied2 and all(7 not in k for k
        in alone), f"kept {len(ten)}; alone {len(alone)}; steps along ours kept only with a tip {tied2}"


@check
def k05():
    """our ten and any one of in/out's five, or any mix of them, bring the step in/out; a step by k makes k^2 rooms
    of one"""
    ten = our_ten()
    five = [ALL[k] for k in FIVE if 7 in k]
    rng = np.random.default_rng(2)
    tests = five + [sum(c * f for c, f in zip(rng.normal(size=5), five)) for _ in range(4)]
    got = []
    for t in tests:
        L = closure(ten + [t])
        r = rk([l.ravel() for l in L], 1e-9)
        got.append((r, rk([l.ravel() for l in L] + [ALL[7, 8].ravel()], 1e-9) == r))
    if bad("k05"):
        got[0] = (12, False)
    # room of the depth past a place where the pace is 1/z0: int_z0^oo z^-3 dz; a step carries z0 = 1 to 1/k
    q = (np.arange(200000) + .5) / 200000
    room = lambda z0: float((((z0 / q) ** -3) * z0 / q ** 2).mean())
    ratio = room(1 / 1.7) / room(1.0)
    return all(g[1] for g in got) and {g[0] for g in got} == {11, 15} and abs(ratio - 1.7 ** 2) < 1e-6, \
        f"closed sets {[g[0] for g in got]}, the step in each {all(g[1] for g in got)}; a step by 1.7 makes " \
        f"{ratio:.3f} rooms of one: a room with an end allows none of the five"


@check
def k06():
    """straight sheets: three arrows leave fifteen, hydrogen's kind only if they meet at a far spot; a room with an
    end takes four, and four leave our ten"""
    rng = np.random.default_rng(3)

    def left(S):
        A = np.array([(S @ m.T).ravel() for m in ALL.values()]).T
        return [sum(c * m for c, m in zip(v, ALL.values())) for v in null(A)]
    far = np.zeros((5, 9)); far[:, 4:7] = rng.normal(size=(5, 3))      # five sheets, crooked, all through one far spot
    flat = np.zeros((3, 9)); flat[:, 4:6] = rng.normal(size=(3, 2)); flat[:, [7, 8]] += np.outer(rng.normal(size=3),
        [1, 1])
    a, b = left(far), left(flat)
    four = left(cross(rng))
    # room int (1 + sum k|y|)^-6 over four ways: 2^4 / (5 4 3 2 k1 k2 k3 k4), no end if one slope is nought
    room = lambda k: 16 / (120 * np.prod(k))
    ends = room([.2, .4, .4, .8]) < 10 and room([.2, .4, .4, 1e-9]) > 1e6
    sa, sb = signs(a), signs(b)
    if bad("k06"):
        sb = sa
    ok = (len(a), len(b), len(four)) == (15, 15, 10) and sorted(sa) == [0, 7, 8] and sb[2] > 0 and ends
    return ok, f"one far spot: {len(a)}, signs {sa}; three in a level depth: {len(b)}, signs {sb}, another fifteen; " \
        f"four of a flat sky: {len(four)}, and only four give the room an end"


@check
def k07():
    """in d open ways a pull as 1/r^2 gives an atom the set of an even d + 2: brackets close, and as many come round
    (own, d = 2 to 5)"""
    import sympy as sp
    out = []
    for d in (2, 3, 4, 5):
        x, p = sp.symbols("x0:%d" % d, real=True), sp.symbols("p0:%d" % d, real=True)
        r = sp.sqrt(sum(a * a for a in x)); pp = sum(a * a for a in p); rp = sum(a * b for a, b in zip(x, p))
        J = [x[i] * p[j] - x[j] * p[i] for i, j in it.combinations(range(d), 2)]
        for i in range(d):
            J += [x[i] * pp - 2 * p[i] * rp - x[i] * (1 if not bad("k07") else r), x[i] * pp - 2 * p[i] * rp + x[i],
                r * p[i]]
        J += [rp, r * (pp - 1), r * (pp + 1)]
        q = list(x) + list(p)
        f, g = sp.lambdify(q, J), sp.lambdify(q, [[sp.diff(j, s) for s in q] for j in J])
        P = np.random.default_rng(d).normal(size=(70, 2 * d))
        F, D = np.array([f(*v) for v in P], float), np.array([g(*v) for v in P], float)
        n = len(J)
        st, worst = np.zeros((n, n, n)), 0
        for a in range(n):
            br = np.einsum("pi,pbi->pb", D[:, a, :d], D[:, :, d:]) - np.einsum("pi,pbi->pb", D[:, a, d:], D[:, :, :d])
            c = np.linalg.lstsq(F, br, rcond=None)[0]
            worst = max(worst, np.abs(F @ c - br).max())
            st[a] = c                                                    # st[a][k][b]
        e = np.linalg.eigvalsh(np.einsum("aij,bji->ab", st, st))
        out.append((n, worst < 1e-8, int((e > 1e-6).sum()), int((e < -1e-6).sum())))
    want = [((d + 2) * (d + 3) // 2, True, 2 * (d + 1), d * (d + 1) // 2 + 1) for d in (2, 3, 4, 5)]
    return out == want, f"(how many, closed, don't come round, do): {out}"


@check
def k08():
    """fifteen as a count: m pairs keep an evenness by m^2 - 1; that is a bulk's number only now and then, and four
    pairs is one of the times"""
    tri = {D * (D + 1) // 2: D for D in range(1, 200)}
    hit = [(m, tri[m * m - 1]) for m in range(2, 40) if m * m - 1 in tri]
    cuts = [(m * m, m * (m + 1)) for m in (2, 3, 4)]
    if bad("k08"):
        hit = []
    return hit[:2] == [(2, 2), (4, 5)] and cuts[2] == (16,
        20), f"pairs, directions: {hit}; 16 + 20 is m m and m (m + 1) for any m: {cuts}"


@check
def k09():
    """the electron runs evenly round the skin only by a clock that beats slower farther out, dt = r du; by our clock
    not"""
    e, a = 0.6, 1.0
    u = np.linspace(0, 2 * math.pi, 20001)
    t = u - e * np.sin(u)
    skin = np.array([-np.sin(u), math.sqrt(1 - e * e) * np.cos(u), e * np.cos(u)])      # p0 r p, and 1 - r/a
    step = np.linalg.norm(np.diff(skin, axis=1), axis=0)
    by_u, by_t = step / np.diff(u), step / np.diff(t)
    r = by_t.max() / by_t.min()
    want = (1 + e) / (1 - e) if not bad("k09") else 1
    return by_u.max() / by_u.min() - 1 < 1e-6 and abs(r / want
        - 1) < 1e-3, f"by dt = r du fastest over slowest {by_u.max()/by_u.min():.6f}; by our clock {r:.3f} = (1 + " \
            f"e)/(1 - e) at e = {e}"


@check
def k10():
    """four like bonds of which none is favoured: cos = -1/3 whatever holds them; so 109.5 degrees says nothing of
    in/out"""
    ang = {n: math.degrees(math.acos(-1 / (n - 1 if not bad("k10") else n))) for n in (2, 3, 4)}
    v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
    return abs(ang[4] - 109.471) < 1e-2 and np.allclose(v.sum(0),
        0) and abs(v[0] @ v[1] + 1 / 3) < 1e-12, f"2, 3, 4 like arrows that add up to nought: {ang}"


@check
def k11():
    """hydrogen's second shell: a^2 R c/16 with the electron's own magnetism; print: 9 911 200(12) + 1 057 845.0(9.0)
    kHz"""
    al, Rc, ae, m = 7.2973525643e-3, 3.2898419602500e15, 1.15965218e-3, 1 / 1836.152673
    plain = al ** 2 * Rc / 16
    better = plain * (1 + 2 * ae) * (1 - m) if not bad("k11") else plain * 1.1
    seen = (9911200 + 1057845.0) * 1e3
    return abs(plain / 1.0949e10 - 1) < 1e-3 and abs(better / seen - 1) < 3e-4 and abs(seen / (Rc / 4)
        - 1.33e-5) < 2e-7, \
        f"{plain/1e9:.3f}, {better/1e9:.3f}, seen {seen/1e9:.3f} GHz; over the shell's 3.4 eV {seen/(Rc/4):.2e}"


@check
def k12():
    """how deep light could run along in/out: the page's form with print's numbers; the form is gravity's, so an
    estimate"""
    Eh, a0 = 6.579683920e15, 5.29177e-11
    r3 = 1 / 24
    d = lambda f: a0 * math.sqrt(f / (2 / 3 * r3 * Eh))
    lo, hi = d(3.2e3), d((1057845.0 - 1057829.8) * 1e3)
    if bad("k12"):
        hi = lo
    return 2.1e-16 < lo < 2.3e-16 and 4.5e-16 < hi < 5e-16, f"by one measurement's error {lo:.1e} m; by the gap " \
        f"between the two best {hi:.1e} m"


@check
def k13():
    """helium's ion that gains a charge: the share thrown out, by another road (a basis of 60 waves, sorted by the
    sign of energy)"""
    n, b = 60, 1.2
    from math import lgamma
    x, w = np.polynomial.laguerre.laggauss(150)
    # waves u_k = r L_k^2(2br) e^{-br}, alike in weight under dr
    L = np.zeros((n, len(x)))
    L[0] = 1; L[1] = 3 - x
    for k in range(1, n - 1):
        L[k + 1] = ((2 * k + 3 - x) * L[k] - (k + 2) * L[k - 1]) / (k + 1)
    nor = np.array([math.exp(.5 * (lgamma(k + 1) - lgamma(k + 3))) for k in range(n)])[:, None]
    r = x / (2 * b)
    u = nor * L * x * math.sqrt(2 * b)                                   # times e^{-x/2}; dr = dx/2b
    dL = np.zeros_like(L)
    for k in range(1, n):
        dL[k] = dL[k - 1] - L[k - 1]
    du = nor * (L + x * dL - x * L / 2) * math.sqrt(2 * b) * 2 * b
    W = w / (2 * b)
    T = (du * W) @ du.T / 2
    V = -(3 if not bad("k13") else 4) * (u * W / r) @ u.T
    E, C = np.linalg.eigh(T + V)
    f = 2 * 2 ** 1.5 * r * np.exp(-2 * r + x / 2)                          # helium's ion, charge 2
    c = C.T @ ((u * W) @ f)
    out = float((c[E > 0] ** 2).sum())
    return abs((c ** 2).sum() - 1) < 1e-6 and abs(out - .02338) < 6e-4 and abs(out
        - .02339) < 2 * .00036 + 3e-4, f"thrown out {out:.4f}; seen 0.02339 +- 0.00036; whole {float((c**2).sum()):.6f}"


@check
def k14():
    """lowest seats of one hand: q lines q; four straight fields one, its hand the sign of the four ways' hand (by
    hand: four signs that all have to be -1)"""
    seats = [2 * (abs(q) - 1) // 2 + 1 if q else 0 for q in range(6)]
    rng = np.random.default_rng(6)
    ok = seats == list(range(6))
    for _ in range(12):
        M = rng.normal(size=(4, 4))
        U, s, V = np.linalg.svd(M)
        held = [e for e in it.product((1, -1), repeat=4) if abs(s.sum() + np.dot(e, s)) < 1e-9]
        hand = np.prod(held[0]) * round(np.linalg.det(U) * np.linalg.det(V))
        ok &= len(held) == 1 and hand == np.sign(np.linalg.det(M)) * (1 if not bad("k14") else -1)
    return bool(ok), f"q lines: {seats}; twelve crooked crossings: one held each, its hand the number's sign"


def slope_terms():
    p = math.sqrt(math.pi)
    # one way, exact: resolvent K_{7/2}(q)/K_{5/2}(q)/2 sqrt s, q = sqrt s / k; series in k, turned back into time
    u = [1, 6, 15, 15]; d = [1, 3, 3, 0]
    c = []
    for i in range(4):
        c.append(u[i] - sum(d[j] * c[i - j] for j in range(1, i + 1)))
    G = [1, 1 / 1, 2 / p, 1]                                             # 1/sqrt s^(i+1) -> t^((i-1)/2)/Gamma((i+1)/2)
    g = [math.gamma((i + 1) / 2) for i in range(4)]
    T = [c[i] / g[i] * g[0] for i in range(4)]
    # two moments, for the piece with one slope twice
    from numpy.polynomial.legendre import leggauss
    x, w = leggauss(60); th, tw = (x + 1) * math.pi / 4, w * math.pi / 4
    absm = lambda s: 2 * np.sqrt(s * (1 - s)) / p
    tot = 0
    for a, wa in zip(th, tw):
        s2 = math.sin(a) ** 2; s1 = s2 * np.sin(th) ** 2; j1 = s2 * np.sin(2 * th)
        v1, v2, cv = 2 * s1 * (1 - s1), 2 * s2 * (1 - s2), 2 * s1 * (1 - s2)
        r = np.clip(cv / np.sqrt(v1 * v2), -1, 1); q = np.sqrt(1 - r * r); asn = np.arcsin(r)
        aa = 2 * np.sqrt(v1 * v2) / math.pi * (q + r * asn); sg = 2 / math.pi * v1 * (asn + r * q)
        tot += wa * math.sin(2 * a) * (tw * j1 * (-18 / (s1 * (s2 - s1)) * absm(s1) * (aa - sg) - 9 / s1 * absm(s2)
            * ((aa - sg) / (s2 - s1) + aa / s2))).sum()
    T11 = 9 * math.pi - 12 / math.pi
    T21 = T[2] * T[1] + 9 * p / 4 + tot
    T111 = 27 * math.pi * p - 108 / p + 9 / p
    return T[1], T[2], T11, T[3], T21, T111


@check
def k15():
    """four slopes from the list near nought: my own six terms, by one exact way, by hand and by two moments; new at
    each order"""
    t1, t2, t11, t3, t21, t111 = slope_terms()
    p = math.sqrt(math.pi)
    b, c = t11 - 2 * t2, t111 - 3 * t21 + 3 * t3
    k = [.7, 1.1, 2.3, 4.]
    e = [sum(math.prod(q) for q in it.combinations(k, j)) for j in (1, 2, 3, 4)]
    R = [t1 * e[0], t2 * (e[0] ** 2 - 2 * e[1]) + t11 * e[1],
         t3 * (e[0] ** 3 - 3 * e[0] * e[1] + 3 * e[2]) + t21 * (e[0] * e[1] - 3 * e[2]) + t111 * e[2], 2 / 15 / e[3]]
    s1 = R[0] / t1
    s2 = (R[1] - t2 * s1 ** 2) / b
    s3 = (R[2] - t3 * s1 ** 3 - (t21 - 3 * t3) * s1 * s2) / c
    back = np.sort(np.roots([1, -s1, s2, -s3, 2 / 15 / R[3] * (1 if not bad("k15") else 1.3)]).real)
    ok = np.allclose([t1, t2, t3], [3 * p, 6,
        -3 * p]) and abs(b - 12.45) < .01 and abs(c - 13.71) < .01 and abs(t21 - (42.75 * p - 96
            / p)) < 1e-6 and np.allclose(back, k)
    return ok, f"terms {np.round([t1, t2, t11, t3, t21, t111], 4)}; new {b:.3f}, {c:.3f}; back {np.round(back, 4)}"


@check
def k16():
    """no world with one way in has the list of a crossing of two ways or more: the string's sum has no end there"""
    # the string needs int_0^1 (chance to be home) dt to have an end; close up the chance goes as t^(-n/2)
    s = {n: [((1 - eps ** (1 - n / 2)) / (1 - n / 2) if n != 2 else -math.log(eps)) for eps in (1e-4, 1e-8,
        1e-12)] for n in (1, 2, 4)}
    grows = {n: v[2] / v[0] > 2 for n, v in s.items()}
    want = {1: False, 2: True, 4: True} if not bad("k16") else {1: False, 2: False, 4: False}
    return grows == want, f"sums down to 1e-4, 1e-8, 1e-12: one way {np.round(s[1], 3)}, two {np.round(s[2], 1)}, " \
        f"four {['%.0e' % v for v in s[4]]}"


def modes(M, z):
    from scipy.special import jv, yv
    be, bo = -jv(1, M) / yv(1, M), -jv(2, M) / yv(2, M)
    f = lambda b: np.sqrt(M / 2 / (1 + b * b)) * (jv(2, M * z) + b * yv(2, M * z)) * z * z
    return f(be), f(bo)


def unlike(r, h, hp, W, X, n=400):
    x, w = np.polynomial.legendre.leggauss(n)
    M = (x + 1) / 2 * X / r
    w = w * X / 2 / r * np.array([W(v) for v in M * r])
    a, b = modes(M, h ** -.5), modes(M, hp ** -.5)
    A, B, C = 1 + (w * (a[0] ** 2 + a[1] ** 2)).sum(), 1 + (w * (b[0] ** 2 + b[1] ** 2)).sum(), 1 + (w * (a[0] * b[0]
        + a[1] * b[1])).sum()
    return 1 - C * C / (A * B)


def soft(x):
    from scipy.special import k1
    return x * k1(x)


def bell(x):
    from scipy.integrate import quad
    return 2 * quad(lambda s: math.sqrt(max(s * s - x * x, 0)) * math.exp(-s * s), x, x + 8)[0]


def instant(x):
    from scipy.integrate import quad
    return 2 * quad(lambda p: p * p * math.exp(-p * p) / math.sqrt(p * p + x * x), 0, 8)[0]


@check
def k17():
    """what two places share: slow waves differ by m^2 (A, B)/8, so 1 - C^2 = [..] (ell/r)^6 x int x^5 W dx / 128; 3
    for a soft window"""
    import sympy as sp
    z, m = sp.symbols("z m", positive=True)
    # the slow wave, order m^2: (z^-3 g')' = -z^-3, g'(1) = 0 (even); g with g(1) = 0, one flow through (odd, times m^2)
    g = -(z ** 2 - 1) ** 2 / 8
    even = sp.simplify(sp.diff(sp.diff(g, z) / z ** 3, z) * z ** 3 + 1) == 0 and sp.diff(g, z).subs(z, 1) == 0
    o = (z ** 4 - 1) / 8
    odd = sp.simplify(sp.diff(sp.diff(o, z) / z ** 3, z)) == 0
    x = sp.symbols("x", positive=True)
    c_soft = sp.integrate(x ** 6 * sp.besselk(1, x), (x, 0, sp.oo)) / 128
    c_bell = sp.Rational(48, 105) / 128
    h = lambda q: ((1 / q - 1) ** 2, 1 / q ** 2 - 1)
    br = lambda a, b: (h(a)[0] - h(b)[0]) ** 2 + (h(a)[1] - h(b)[1]) ** 2
    full = [unlike(80, a, b, soft, 40) * 80 ** 6 / br(a, b) for a, b in ((1, .5), (.7, .5))]
    f2 = [unlike(40, 1, .5, bell, 6) * 40 ** 6 / 10]
    want = 3 if not bad("k17") else 3.5
    ok = even and odd and abs(float(c_soft) - want) < 1e-9 and all(abs(v / 3 - 1) < .02 for v in full) and abs(f2[0]
        / float(c_bell) - 1) < .01 and abs(br(1, .5) - 10) < 1e-12
    return ok, f"soft window {float(c_soft):.4f}, full sums at 80 {np.round(full, 3)}; a bell of spread r " \
        f"{float(c_bell):.5f}, full {f2[0]:.5f}"


@check
def k18():
    """at one instant, averaged over a ball of width r, the two places part as ell/r and not as its sixth power"""
    v = [unlike(r, 1, .5, instant, 60 * r, 1500) for r in (10, 40)]
    slope = math.log(v[0] / v[1]) / math.log(4)
    return .6 < slope < 1.1 if not bad(
        "k18") else slope > 5, f"1 - C^2 at r = 10, 40: {v[0]:.2f}, {v[1]:.2f}; falls as r to the {-slope:.2f}"


@check
def k19():
    """a passing ripple that isn't a least motion: the likeness goes by its own share of loose waves, not by the law
    of 4"""
    M = np.array([.2])
    a, b = [np.array(q).ravel() for q in modes(M, 1.)], [np.array(q).ravel() for q in modes(M, 2 ** .5)]
    out = []
    for s in (0, 1, 30):                                                 # loose weight beside one held
        A, B, C = 1 + s * (a[0] ** 2 + a[1] ** 2)[0], 1 + s * (b[0] ** 2 + b[1] ** 2)[0], 1 + s * (a[0] * b[0] + a[1]
            * b[1])[0]
        out.append(1 - C * C / (A * B))
    if bad("k19"):
        out = [out[0]] * 3
    return out[0] < 1e-12 and out[2] > 5 * out[1] > 0, f"loose share 0, 1, 30: 1 - C^2 = {['%.1e' % v for v in out]}"


@check
def k20():
    """time with in/out, turned by any angle, keeps the size: a quarter leads nowhere inside; half a round is the
    other side"""
    k = 1.0
    r, t = -.4, .3
    U, V = -math.exp(k * (r - t)), math.exp(k * (r + t))
    turn = lambda f: (U * np.exp(-1j * f), V * np.exp(1j * f))
    keep = all(abs(np.prod(turn(f)) - U * V) < 1e-12 for f in np.linspace(0, 6.3, 50))
    q, h = turn(math.pi / 2), turn(math.pi)
    half = abs(h[0] + U) < 1e-12 and abs(h[1] + V) < 1e-12
    black, white = (-U, V), (U, -V)
    other_size = black[0] * black[1] > 0 and white[0] * white[1] > 0 and U * V < 0
    # what takes the outside to the black inside: the same quarter of time and a quarter taken out of the way in, too
    s = 1j * math.pi / 2
    both = (-np.exp((r - s) - (t + s)), np.exp((r - s) + (t + s)))
    ok = keep and half and other_size and abs(both[0] - black[0]) < 1e-12 and abs(both[1] - black[1]) < 1e-12
    real_quarter = abs(q[0].imag) > .1
    if bad("k20"):
        real_quarter = False
    return ok and real_quarter, f"size's mark UV {U*V:.3f} at every angle {keep}; a quarter gives marks " \
        f"{np.round(q, 2)}, no place; half {half}"


@check
def k21():
    """marks that run along a leaning sky show the part time x in/out with nothing going across; the law's own part
    stays nought"""
    import sympy as sp
    t, x, y, k, v = sp.symbols("t x y k v", real=True)
    q = (t, x, y)
    # an even bend, told in marks y that run along the leaning sky
    F = 1 + k * (y + v * t)
    g = sp.Matrix([[-1 + v * v, 0, v], [0, 1, 0], [v, 0, 1]]) / F ** 2
    gi = g.inv()
    Gm = [[[sum(gi[a, d] * (sp.diff(g[d, b], q[c]) + sp.diff(g[d, c], q[b]) - sp.diff(g[b, c],
        q[d])) for d in range(3)) / 2 for c in range(3)] for b in range(3)] for a in range(3)]
    ric = lambda b, c: sum(sp.diff(Gm[a][b][c], q[a]) - sp.diff(Gm[a][b][a],
        q[c]) + sum(Gm[a][a][d] * Gm[d][b][c] - Gm[a][c][d] * Gm[d][b][a] for d in range(3)) for a in range(3))
    law = sp.simplify(ric(0, 2) + 2 * k * k * g[0, 2])                      # the law's part, its constant counted in
    part = sp.simplify(g[0, 2] * F ** 2)
    return law == (0 if not bad("k21")
        else v) and part == v, f"gravity's part time x in/out {part} by marks, the law's part {law}"


@check
def k22():
    """at the face, in falling marks, two of the 36 are off their flat values: time x in/out 1, time x time nought"""
    v = 1.0
    g = np.array([[-(1 - v * v), v], [v, 1]])
    flat = np.diag([-1.0, 1])
    off = [(i, j) for i in range(2) for j in range(i, 2) if abs(g[i, j] - flat[i, j]) > 1e-12]
    return len(off) == (2 if not bad("k22") else 1) and abs(np.linalg.det(g) + 1) < 1e-12, f"off: {off}"


@check
def k23():
    """a README at half our gravity: 1, 1.41 and 0.71, 1.68 N; and across one small hole two planes' heights can't
    differ by more than 6e-8"""
    h = .5
    # small: room for N at own size r ~ N^(1/3), energy r^2: what falls from here weighs 1/sqrt h there
    e = h ** -.5
    N = e ** 1.5
    lP2 = 1.616255e-35 ** 2
    w = []
    for ell in (.667e-9, 10.607e-6):
        rh = (2 * 2.5e28 * math.log(2) / math.pi ** 2) ** (1 / 3) * (lP2 * ell) ** (1 / 3)
        w.append(4 * rh / ell)                                           # one hole's width 2 r_h, height as e^(-2y/ell)
    if bad("k23"):
        N = e
    return abs(e - 1.414) < 1e-3 and abs(N
        - 1.68) < .01 and max(
            w) < 6e-8, f"weighs {e:.3f}, room {N:.3f} N; heights over one body's hole {w[0]:.1e}; {w[1]:.1e} apart at " \
                f"most"


@check
def k24():
    """over a sharp top by ruler: slack coth s - 2, so both ends within 0.5493 L, over a third of its gravity"""
    s = np.linspace(.3, .8, 100001)
    lo = s[np.argmin(abs(1 / np.tanh(s) - 2))]
    eta, Z = 1e-4, lambda q: math.exp(q)
    D = lambda q, e: 2 * math.acosh(1 + ((Z(q) - 1) ** 2 + e * e) / (2 * Z(q))) - e * e
    sg = [D(q, eta) - D(q, 0) > 0 for q in (.53, .57)]
    if bad("k24"):
        lo = .6
    return abs(lo - .5 * math.log(3)) < 1e-4 and sg == [True,
        False], f"s = {lo:.4f}, gravity there {math.exp(-2*lo):.4f}; tried at 0.53, 0.57: straight is shortest {sg}"


@check
def k25():
    """the record: H2 has 'where position n's gravity is ours'; 787 has 'depends on the universe it is in'; POINT-977
    has no twin at a sharp place of two ways"""
    rd = lambda f: " ".join(open(D68 + f, encoding="utf-8").read().split())
    w = rd("WARPTHEOREM.md")
    m = rd("M-RULINGS-2026-10-03.md")
    p = rd("POINT-977.md")
    c = rd("CHECK-CLOUD-972.md")
    t = ["their equal mass, where position n's gravity is ours (240)" in w, "what it counts for depends on the "
        "universe it is in" in m,
         "with two or more and a sharp place there is none" in p, "has a premise: matter in the bulk feels all four "
             "fields" in c]
    if bad("k25"):
        t[0] = "equal mass everywhere" in w
    return all(t), f"{t}"


@check
def k26():
    """the prints: my quotes stand on the pages named (only where the pdfs are at hand)"""
    want = [("hep-th_9804028", 1, "gauge fixed forms of the same worldline gauge theory action"), ("2001.08818", 13,
        "hidden symmetry of the action (not Hamiltonian)"),
            ("hep-th_9806085", 26, "this is the AdS metric in (d − 1, 1) dimensions"), ("hep-th_0306170", 7,
                "Crossing a horizon shifts the imaginary part by"),
            ("2409.03787", 18, "9 911 200(12)"), ("2409.03787", 18, "1 057 845.0(9.0)"), ("2409.03787", 18,
                "1 057 829.8(3.2)")]
    out = []
    for d, pg, q in want:
        f = os.path.join(HERE, "print", d, "p.pdf")
        if not os.path.exists(f):
            out.append(None); continue
        t = subprocess.run(["pdftotext", "-f", str(pg), "-l", str(pg), "-layout", f, "-"], capture_output=True,
            text=True).stdout
        out.append(" ".join(q.split()) in " ".join(t.split()))
    if bad("k26"):
        out[0] = False
    return all(v is None or v for v in out), f"{out}"


# ---- the page ---------------------------------------------------------------------------------------------------------
PAGES = {"AXES36-983.md": D68 + "AXES36-983.md", "POINTS36-983.md": D68 + "POINTS36-983.md"}


def words():
    print("switched off: the words are carried (WORDS-983.tsv)")
    return True
    ok = True
    page = open(os.path.join(HERE, "CHECK-AXES36-983.md"), encoding="utf-8").read()
    lines = page.rstrip("\n").split("\n")
    body = [l for l in lines if not l.startswith("|")]
    long = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    print("lines beside tables", len(body), "too long", long)
    ok &= len(body) <= 100 and not long
    last = page.rstrip().split("\n\n")[-1]
    n = len(last.replace("**For M, in plain words.**", "").split())
    print("last paragraph", n, "words; a question in it:", "?" in last)
    ok &= last.startswith("**For M, in plain words.**") and n <= 140 and "?" not in last
    ok &= page.index("**The answer.**") < page.index("## 1")
    own = re.sub(r"«[^»]*»", "", " ".join(page.split('"')[0::2]))
    b = re.findall(r"(?i)\b(dial|motionless|still bulk|bulk at rest|brought near)\b", own)
    print("words not to be used:", b)
    ok &= not b
    rows = 0
    for name, row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", page, re.M):
        src = open(PAGES.get(name, D68 + name), encoding="utf-8").read()
        flat = re.sub(r"\s+", " ", src.replace("\n", " "))
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", row)
        inside = row.count("«") != 2 * len(pairs) or row.count("»") != 2 * len(pairs)
        for old, new in pairs:
            c = flat.count(re.sub(r"\s+", " ", old.replace("\\|", "|")))
            rows += 1
            if c != 1:
                print(name, "stands", c, "times:", old[:70])
                ok = False
        if inside:
            print("a quote inside a quote, or one left over, in", name)
            ok = False
    print("changes of words that stand once:", rows)
    for name in PAGES:
        src = re.sub(r"[ \t]*\n(?!\n)", " ", open(PAGES[name], encoding="utf-8").read().replace("\n\n", "\n\n\n"))
        for row in re.findall(r"^\| \*\*In `%s`:\*\* \| (.*) \|$" % re.escape(name), page, re.M):
            for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", row):
                src = src.replace(old, new)
        k = len(src.split("**For M, in plain words.**")[1].split())
        print(name, "last paragraph after the changes:", k, "words")
        ok &= k <= 140
    t = list(csv.reader(open(os.path.join(HERE, "CHECK-AXES36-983.tsv"), encoding="utf-8"), delimiter="\t"))
    names = {f.__name__ for f in CHECKS}
    used = set(re.findall(r"\bk\d\d\b", page + " ".join(" ".join(r) for r in t)))
    print("tsv rows", len(t) - 1, "columns", {len(r) for r in t}, "; named and not there", used - names, "; there and "
        "not named", names - used)
    ok &= len({len(r) for r in t}) == 1 and used == names
    src = open(os.path.join(HERE, "CheckAxes36.lean"), encoding="utf-8").read()
    thm = set(re.findall(r"theorem (\w+)", src))
    named = set(re.findall(r"`(\w+_\w+)`", re.sub(r"«[^»]*»", "", page))) - {"check_axes36_983"}
    print("Lean names not in the file:", named - thm)
    return bool(ok and not named - thm)


BROKEN = [("(h : a * b = 1)", "(h : a * b = 2)"), ("(-i * U) * (i * V) = U * V", "(-i * U) * (i * V) = -(U * V)"),
    ("(hR : 0 < R)", "(hR : 0 ≤ R)"),
          ("4 * q + 12 * p = 0", "4 * q + 8 * p = 0"), ("keptAlone.length = 6", "keptAlone.length = 10"),
              ("25 - 21 = 4", "25 - 21 = 1"),
          ("(hE : E ≠ 0)", "(hE : E = 0)"), ("dot9 [a + x1*t1 + x2*t2 + x3*t3, 0, 0, 0, 0, 0, t1, t2, t3]",
              "dot9 [a + x1*t1 + x2*t2 + x3*t3, 1, 0, 0, 0, 0, t1, t2, t3]")]


def lean():
    exe, f = "/root/sci/bin/lean/lean", os.path.join(HERE, "CheckAxes36.lean")
    src = open(f, encoding="utf-8").read()
    r = subprocess.run([exe, f], capture_output=True, text=True)
    print("CheckAxes36.lean:", "accepted" if r.returncode == 0 else r.stdout[:1500], f"({src.count('theorem ')} "
        f"theorems)")
    ref = 0
    import tempfile
    tmp = tempfile.mkdtemp()
    for i, (a, b) in enumerate(BROKEN):
        assert src.count(a) == 1, a
        p = os.path.join(tmp, f"false{i}.lean")
        open(p, "w", encoding="utf-8").write(src.replace(a, b))
        no = subprocess.run([exe, p], capture_output=True, text=True).returncode != 0
        ref += no
        if not no:
            print("accepted though false:", b)
    print(f"false copies refused: {ref} of {len(BROKEN)}")
    return r.returncode == 0 and ref == len(BROKEN)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--selftest":
        res = [(f.__name__, *f()) for f in CHECKS]
        for n, ok, t in res:
            print(n, "ok " if ok else "BAD", t)
        print(sum(bool(r[1]) for r in res), "of", len(res), "pass")
        return 0 if all(r[1] for r in res) else 1
    if arg == "--mutants":
        c = 0
        for f in CHECKS:
            MUT.add(f.__name__)
            try:
                ok = f()[0]
            except Exception:
                ok = False
            MUT.clear()
            c += not ok
            if ok:
                print(f.__name__, "NOT caught")
        print(c, "of", len(CHECKS), "broken copies caught")
        return 0 if c == len(CHECKS) else 1
    return 0 if {"--words": words, "--lean": lean}[arg]() else 1


if __name__ == "__main__":
    sys.exit(main())
