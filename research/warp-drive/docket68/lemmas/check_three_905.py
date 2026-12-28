#!/usr/bin/env python3
"""check_three_905.py -- second reader's own sums on THREE-905.md (item 905).  Own code; nothing of three_905.py is used.
python3 check_three_905.py --selftest | --mutants | --words | --print      (numpy; about 15 s, 25 s, 0 s)"""
import itertools
import math
import os
import re
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(os.path.dirname(HERE), "THREE-905.md")
MUT = [None]
OUT = {}
bug = lambda k: MUT[0] == k
N = 2.5e28


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def ent(r):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-13]
    return float(-(w * np.log2(w)).sum())


def red(v, dims, keep):
    v = np.asarray(v).reshape(dims)
    out = [i for i in range(len(dims)) if i not in keep]
    d = int(np.prod([dims[i] for i in keep]))
    m = np.transpose(v, list(keep) + out).reshape(d, -1)
    return m @ m.conj().T


def eof(r):
    """bits to make a pair of yes-or-no's (Wootters)"""
    y = np.array([[0, -1j], [1j, 0]])
    yy = np.kron(y, y)
    l = np.sqrt(np.abs(np.sort(np.linalg.eigvals(r @ yy @ r.conj() @ yy).real)[::-1]))
    c = max(0.0, l[0] - l[1] - l[2] - l[3])
    return h2((1 + math.sqrt(max(0.0, 1 - c * c))) / 2)


def g(v):
    return 0.0 if v <= 1 + 1e-15 else (v + 1) / 2 * math.log2((v + 1) / 2) - (v - 1) / 2 * math.log2((v - 1) / 2)


def weyl(d):
    w = np.exp(2j * np.pi / d)
    return np.diag(w ** np.arange(d)), np.roll(np.eye(d), 1, axis=0).astype(complex)


def rand_rho(rng, d, k):
    a = rng.normal(size=(d, k)) + 1j * rng.normal(size=(d, k))
    r = a @ a.conj().T
    return r / np.trace(r).real


# ---------------------------------------------------------------- 1. the heart
def c1():
    """lists and cells of d steps: both differences sure <=> one state only, a full share; no side has any of it"""
    ok = True
    for d in (2, 3, 5):
        Z, X = weyl(d)
        A, B = np.kron(Z, Z.conj()), np.kron(X, X)
        if bug("c1"):
            B = A
        P = sum(np.linalg.matrix_power(A, k) for k in range(d)) / d
        Q = sum(np.linalg.matrix_power(B, k) for k in range(d)) / d
        ok &= np.allclose(P @ Q, Q @ P) and abs(np.trace(P @ Q).real - 1) < 1e-9
        w, v = np.linalg.eigh((P @ Q + (P @ Q).conj().T) / 2)
        psi = v[:, -1]
        ok &= np.allclose(red(psi, (d, d), [0]), np.eye(d) / d)
        for j, k in itertools.product(range(d), repeat=2):             
            # all d x d differences look alike to n alone and x alone
            q = np.kron(np.linalg.matrix_power(Z, j) @ np.linalg.matrix_power(X, k), np.eye(d)) @ psi
            ok &= np.allclose(red(q, (d, d), [0]), np.eye(d) / d) and np.allclose(red(q, (d, d), [1]), np.eye(d) / d)
    return ok


def c2():
    """ONE difference sure, whoever knows it: no share need be there (two copies of a paper)"""
    r = np.diag([.5, 0, 0, .5]).astype(complex)
    if bug("c2"):
        r[0, 3] = r[3, 0] = .5
    zz = np.kron(np.diag([1, -1]), np.diag([1, -1]))
    return abs(np.trace(r @ zz).real - 1) < 1e-12 and eof(r) < 1e-6


def c3():
    """a third that alone has the record WHICH difference it is: sure of it, has nothing of x, nothing of n --
    and x, n share nothing"""
    Z, X = weyl(2)
    bell = np.array([1, 0, 0, 1]) / math.sqrt(2)
    B4 = [np.kron(np.linalg.matrix_power(Z, j) @ np.linalg.matrix_power(X, k), np.eye(2)) @ bell for j in (0, 1) for k
        in (0, 1)]
    p = [.25] * 4 if not bug("c3") else [.85, .05, .05, .05]
    rxnb = np.zeros((16, 16), complex)
    for i, v in enumerate(B4):
        e = np.zeros(4)
        e[i] = 1
        w = np.kron(v, e)
        rxnb += p[i] * np.outer(w, w.conj())
    T = rxnb.reshape(2, 2, 4, 2, 2, 4)
    xb = np.einsum("anbcnd->abcd", T).reshape(8, 8)
    nb = np.einsum("xabxcd->abcd", T).reshape(8, 8)
    xn = np.einsum("abkcdk->abcd", T).reshape(4, 4)
    info = lambda r, da, db: ent(np.einsum("abcb->ac", r.reshape(da, db, da, db))) + ent(np.einsum("abad->bd",
        r.reshape(da, db, da, db))) - ent(r)
    told = sum(p[i] * eof(np.outer(v, v.conj())) for i, v in enumerate(B4))
    # one yes-or-no in doubt, wrong with chance e: what is left to use 1 - h(e), to make h(1/2 + sqrt(e(1-e)))
    left = []
    for e in (0.0, 0.01, 0.1, 0.5):
        r = (1 - e) * np.outer(B4[0], B4[0].conj()) + e * np.outer(B4[2], B4[2].conj())
        left.append((e, 1 - ent(r), eof(r)))
        if abs(1 - ent(r) - (1 - h2(e))) > 1e-9 or abs(eof(r) - h2(.5 + math.sqrt(e * (1 - e)))) > 1e-6:
            return False
    OUT["c3 doubt in one difference, left to use, to make"] = left
    return info(xb, 2, 4) < 1e-9 and info(nb, 2, 4) < 1e-9 and eof(xn) < 1e-6 and abs(told - 1) < 1e-6


def c4():
    """nearly sure, yes-or-no's: bits >= 1 - h(e) - h(e'); unshared needs e + e' >= 1/2"""
    rng = np.random.default_rng(4)
    ZZ, XX = np.kron(np.diag([1, -1]), np.diag([1, -1])), np.fliplr(np.eye(4))
    bell = np.array([1, 0, 0, 1]) / math.sqrt(2)
    seen = 0
    for _ in range(4000):
        t = rng.random() * .35
        r = (1 - t) * np.outer(bell, bell) + t * rand_rho(rng, 4, int(rng.integers(1, 5)))
        e, f = (1 - np.trace(r @ ZZ).real) / 2, (1 - np.trace(r @ XX).real) / 2
        low = 1 - h2(e) - h2(f) if not bug("c4") else 1 - .5 * h2(e) - .5 * h2(f)
        seen += low > .05
        if eof(r) < low - 1e-9:
            return False
    for _ in range(2000):                                               # unshared ones
        a, b = rand_rho(rng, 2, 1), rand_rho(rng, 2, 1)
        r = np.kron(a, b)
        if (1 - np.trace(r @ ZZ).real) / 2 + (1 - np.trace(r @ XX).real) / 2 < .5 - 1e-9:
            return False
    return seen > 300


def gauss2(rng):
    """a clean state of two pairs, by random moves of the table's kind from rest; table of spreads (x x' p p'),
    hbar = 1"""
    J = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
    S = rng.normal(size=(4, 4)) * .45
    G = J @ (S + S.T)
    M, t = np.eye(4), np.eye(4)
    for k in range(1, 40):
        t = t @ G / k
        M = M + t
    return M @ M.T / 2


def c5():
    """nearly sure, places and pushes: bits >= g((D + 1/D)/2), D = spread of the difference x spread of the sum
    of pushes / hbar"""
    rng = np.random.default_rng(5)
    close = 9
    for _ in range(6000):
        V = gauss2(rng)
        D = math.sqrt((V[0, 0] + V[1, 1] - 2 * V[0, 1]) * (V[2, 2] + V[3, 3] + 2 * V[2, 3]))
        if D < 1:
            E = g(2 * math.sqrt(np.linalg.det(V[np.ix_([0, 2], [0, 2])])))
            low = g((D + 1 / D) / 2)
            if bug("c5"):
                low *= 1.5
            if E < low - 1e-7:
                return False
            close = min(close, E - low)
    OUT["c5 bits at least, D = 1/2, 1/10, 1/1000"] = [round(g((D + 1 / D) / 2), 3) for D in (.5, .1, .001)]
    for r, a, b in ((10, 3.26, 3.76), (1000, 9.91, 10.41)):              
        # their 3.3; 9.9: against the unshared difference; against each one's own spread
        u, w = math.sqrt(2 * r * r - 1), math.sqrt(4 * r * r - 1)
        if abs(g((u + 1 / u) / 2) - a) > .01 or abs(g((w + 1 / w) / 2) - b) > .01:
            return False
    return close < .35


def c6():
    """page's D3: knowing of N, and the pull of 'all there is': usable = x's count - what all else has in
    common with x"""
    rng = np.random.default_rng(6)
    for _ in range(200):
        v = rng.normal(size=16) + 1j * rng.normal(size=16)
        v /= np.linalg.norm(v)
        sx, sn, sb = (ent(red(v, (2, 2, 4), [i])) for i in range(3))
        common = sx + sb - ent(red(v, (2, 2, 4), [0, 2]))
        if abs((sx - common) - (sn - sb)) > 1e-9:
            return False
    know = lambda p: (N * (1 - h2(p)), N * h2((1 - math.sqrt(1 - (2 * p - 1) ** 2)) / 2))
    a, b = know(.505), know(.75)
    lo, hi = 1e-17, 1e-13
    for _ in range(200):
        m = math.sqrt(lo * hi)
        x = m * m                                                        # (1 - sqrt(1 - 4m^2))/2 for small m
        lo, hi = (m, hi) if N * (x * math.log2(1 / x) + x * 1.4427) < 1 else (lo, m)
    OUT["c6 one bit lost at even plus"] = lo
    good = [abs(q / w - 1) < .03 for q, w in zip(a + b + (lo,), (1.8e24, 1.0e25 if not bug("c6") else 1.0e24, 4.7e27,
        8.9e27, 6.2e-16))]
    return all(good[:1] + good[2:]) and abs(a[1] / (1.0e25 if not bug("c6") else 1e24) - 1) < .06


# ---------------------------------------------------------------- 2. the tie that sees only the difference
def split_left(F, ways, near, rng, n=9):
    """how much of the tie is no 'one amount for this and one for that' (largest second difference over a set
    of spots)"""
    x = rng.normal(size=(n, ways)) * near
    y = rng.normal(size=(n, ways)) * near + 3.0
    M = np.array([[F(a - b) for b in y] for a in x])
    return np.abs(M - M.mean(0) - M.mean(1)[:, None] + M.mean()).max() / max(1e-300, np.abs(M).max())


def c7():
    """D4: right with turns; with shifts alone an even pull falls apart; our sky's six do it as well as the 36"""
    rng = np.random.default_rng(7)
    gap = 1.3
    pull = lambda d: 1 / math.sqrt(d @ d + gap * gap) ** 3                # two planes, gap fixed, as along our sky
    spring = lambda d: d @ d
    even = lambda d: float(d[0])                                          # shifts keep it, turns don't
    flat = lambda d: 1.0
    s = [split_left(f, w, .4, rng) for f, w in ((pull, 3), (spring, 3), (even, 3), (flat, 3), (lambda d: abs(d[0]), 1))]
    if bug("c7"):
        s[2] = s[0]
    return s[0] > 1e-3 and s[1] > 1e-3 and s[2] < 1e-12 and s[3] < 1e-12 and s[4] < 1e-12


def c8():
    """such a tie leaves the sum of pushes exactly as unsure as it was: of the heart's two differences it
    speaks of one"""
    n = 48
    k = np.fft.fftfreq(n, 1 / n)
    x = np.arange(n) * 2 * np.pi / n
    a = np.exp(-(np.minimum(x, 2 * np.pi - x) ** 2) * 3)
    a = a / np.linalg.norm(a)
    X, Y = np.meshgrid(x, x, indexing="ij")
    psi = np.outer(a, a).astype(complex)
    F = -np.cos(X - Y) * 1.7 if not bug("c8") else -np.cos(X) * np.cos(Y) * 1.7
    KX, KY = np.meshgrid(k, k, indexing="ij")
    tot = lambda s: np.array([(np.abs(np.fft.fft2(s, norm="ortho")) ** 2)[(KX + KY) == m].sum() for m in range(-20, 21)])
    t0, s0 = tot(psi), np.linalg.svd(psi, compute_uv=False)
    dt = .02
    for _ in range(60):
        psi = psi * np.exp(-1j * F * dt)
        psi = np.fft.ifft2(np.fft.fft2(psi) * np.exp(-.5j * (KX ** 2 + KY ** 2) * dt))
    q = np.linalg.svd(psi, compute_uv=False) ** 2
    share = float(-(q[q > 1e-15] * np.log2(q[q > 1e-15])).sum())
    OUT["c8 bits after"] = share
    return np.abs(tot(psi) - t0).max() < 1e-9 and share > .05


# ---------------------------------------------------------------- 3. the bulk as third
def c9():
    """T1's 'whatever the two were': a third may give the two a ready-made share, take what they were, and end
    otherwise each time"""
    rng = np.random.default_rng(9)
    bell = np.array([1, 0, 0, 1]) / math.sqrt(2)
    ends = []
    for _ in range(5):
        v = rng.normal(size=4) + 1j * rng.normal(size=4)
        v /= np.linalg.norm(v)
        w = np.kron(v, bell).reshape(2, 2, 2, 2)
        w = np.transpose(w, (2, 3, 0, 1)) if not bug("c9") else w          # change x, n about with the third's pair
        r = red(w.reshape(-1), (4, 4), [0])
        if abs(eof(r) - 1) > 1e-6:
            return False
        ends.append(red(w.reshape(-1), (4, 4), [1]))
    return max(np.abs(ends[0] - e).max() for e in ends) > .1


def c10():
    """a corridor that holds a second copy of the text: nought for x and n alone; a corridor that IS their
    sharing: all for them"""
    ghz = np.zeros(8)
    ghz[[0, 7]] = 1 / math.sqrt(2)
    two = red(ghz, (2, 2, 2), [0, 1])
    w = np.zeros(8)
    w[[1, 2, 4]] = 1 / math.sqrt(3)
    W = red(w, (2, 2, 2), [0, 1])
    pair = np.kron([1, 0, 0, 1], [1, 0]) / math.sqrt(2)
    if bug("c10"):
        pair = ghz
    free = red(pair, (2, 2, 2), [0, 1])
    return eof(two) < 1e-6 and abs(ent(red(ghz, (2, 2, 2), [0])) - 1) < 1e-9 and abs(eof(W) -
        .55) < .001 and abs(eof(free) - 1) < 1e-6


def rabi(w, Om, c, eps, n=60):
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    x, p2 = (a + a.T) / math.sqrt(2 * w), -(a - a.T) @ (a - a.T) * w / 2
    sz, sx, I = np.diag([1., -1]), np.array([[0, 1.], [1, 0]]), np.eye(2)
    H = np.kron(w * a.T @ a, I) + c * np.kron(x, sz) - Om / 2 * np.kron(np.eye(n), sx) + eps * np.kron(np.eye(n), sz)
    e, v = np.linalg.eigh(H)
    z = v.T @ np.kron(np.eye(n), sz) @ v[:, 0]
    psi = v[:, 0].reshape(n, 2)
    E = e - e[0]
    law = w / 2 - sum(c * c * z[k] ** 2 * E[k] / (2 * w * (E[k] + w) ** 2) for k in range(1, len(e)))
    return float(np.trace(psi.T @ p2 @ psi)), law, psi @ psi.T


def c11():
    """T2 for ANY third: spread(push)^2 of the felt mix = w/2 - sum c^2 |Z_k0|^2 E_k / (2w (E_k + w)^2); a
    third with a settled amount: no share"""
    ok = True
    for w, Om, c, eps in ((1, 1, .5, 0), (1, .3, 1, .5), (1.7, 2, .8, .2), (1, 5, .1, 0)):
        p, law, _ = rabi(w, Om, c, eps)
        ok &= abs(p - (law if not bug("c11") else w / 2)) < 1e-9 and p < w / 2 - 1e-6
    p, law, r = rabi(1, 0, .8, .1)                                      
        # the third never changes: a pull that is only given
    ok &= abs(p - .5) < 1e-9
    # and then the two alike are each in a sure state of their own: the felt mix is one clean bell
    return ok and abs(np.trace(r @ r) - 1) < 1e-9


# ---------------------------------------------------------------- 4. the counts
def tri(lo, cap):
    C = [t for t in itertools.product(range(lo, cap + 1), repeat=3) if abs(t[0] - t[1]) <= t[2] <= t[0] + t[1]]
    S = set(C)
    j = m = 0
    for a, b in itertools.combinations(C, 2):
        j += tuple(map(max, a, b)) not in S
        m += tuple(map(min, a, b)) not in S
    return len(C), j, m, sum((a + b + c) % 2 for a, b, c in C), (cap, cap, 0) in S


def c12():
    """M's triangle index: 344, 0, 8,385 with counts from one up; the full share N, N, 0 isn't in it; with
    nought in: 369, 0, 12,489"""
    lo = 0 if bug("c12") else 1
    a, b = tri(lo, 8), tri(0, 8)
    OUT["c12"] = (a, b)
    ok = a[:3] == (344, 0, 8385) and not a[4] and b[:3] == (369, 0, 12489) and b[4]
    ok &= [tri(1, c)[2] for c in (3, 4, 5, 6, 7)] == [12, 111, 477, 1488, 3780]
    for a1, b1, c1_ in itertools.product(range(9), repeat=3):            
        # made of whole bits two by two, and one 'all this or all that' if odd
        if abs(a1 - b1) <= c1_ <= a1 + b1:
            o = (a1 + b1 + c1_) % 2
            legs = [Fr(a1 + b1 - c1_ - o, 2), Fr(a1 + c1_ - b1 - o, 2), Fr(b1 + c1_ - a1 - o, 2)]
            ok &= all(q >= 0 and q.denominator == 1 for q in legs)
    return ok


def spn(n):
    J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]]).astype(int)
    T = []
    for i in range(2 * n):
        for j in range(i, 2 * n):
            S = np.zeros((2 * n, 2 * n), int)
            S[i, j] = S[j, i] = 1
            T.append(J @ S)
    return T, J


def c13():
    """bodies x ways: who has 36; x and n in our sky's three ways; and what keeps a common turn"""
    cnt = lambda bodies, ways, common: (lambda k: k * (2 * k + 1))((bodies - (0 if common else 1)) * ways)
    ok = cnt(3, 2, False) == 36 and cnt(2, 2, True) == 36 and cnt(2, 1, True) == 10 and cnt(3, 1, False) == 10
    ok &= cnt(2, 3, False) == 21 and cnt(3, 3, False) == 78 and cnt(5, 1, False) == 36 and cnt(2, 4,
        False) == 36 and cnt(4, 1, True) == 36
    T, J = spn(4)
    R = np.kron(np.array([[0, -1], [1, 0]]), np.eye(2, dtype=int))        # turn of the sheet on two gaps
    L = np.block([[R, np.zeros((4, 4), int)], [np.zeros((4, 4), int), R]])
    M = np.array([(X @ L - L @ X).ravel() for X in T])
    keep = len(T) - np.linalg.matrix_rank(M if not bug("c13") else M[:20])
    return ok and len(T) == 36 and keep == 16


def c14():
    """the area is of places WITH their pushes: the moves keep that one, not the area of three places in space,
    nor a distance"""
    rng = np.random.default_rng(14)
    T, J = spn(4)
    ok, plain, dist = True, 0.0, 0.0
    for _ in range(40):
        G = sum(rng.normal() * .12 * X for X in T)
        M, t = np.eye(8), np.eye(8)
        for k in range(1, 40):
            t = t @ G / k
            M = M + t
        s = rng.normal(size=8)
        P = rng.normal(size=(3, 8))
        Q = P @ M.T + s
        om = lambda A: (A[1] - A[0]) @ J @ (A[2] - A[0])
        ar = lambda A: math.sqrt(max(0, np.linalg.det((A[1:, :4] - A[0, :4]) @ (A[1:, :4] - A[0, :4]).T)))
        ok &= abs(om(P) - om(Q)) < 1e-9 * (1 + abs(om(P))) if not bug("c14") else abs(ar(P) - ar(Q)) < 1e-9
        plain = max(plain, abs(ar(P) - ar(Q)))
        dist = max(dist, abs(np.linalg.norm(P[0, :4] - P[1, :4]) - np.linalg.norm(Q[0, :4] - Q[1, :4])))
    return ok and plain > .1 and dist > .1


def c15():
    """two that share fully (a finite stand-in of d steps): a step here, a step there = one step, and a turn by
    the area"""
    d = 7
    Z, X = weyl(d)
    om = np.exp(2j * np.pi / d)
    phi = np.eye(d).reshape(-1) / math.sqrt(d)
    mp = np.linalg.matrix_power
    ok = True
    for (a, b), (c, e) in (((1, 2), (3, 1)), ((2, 5), (4, 4)), ((1, 0), (0, 1))):
        A, B = mp(X, a) @ mp(Z, b), mp(X, c) @ mp(Z, e)
        two = np.kron(A, B.T) @ phi                                       
            # there: the mirror of B; seen here it is A then B
        one = np.kron(mp(X, a + c) @ mp(Z, b + e), np.eye(d)) @ phi
        turn = np.vdot(one, two)
        ok &= abs(turn - om ** ((b * c) if not bug("c15") else (b * c + 1))) < 1e-9
        ok &= abs(np.vdot(np.kron(B @ A, np.eye(d)) @ phi, np.kron(A @ B, np.eye(d)) @ phi) - om ** (b * c - a *
            e)) < 1e-9   # twice the triangle
    return ok


def c16():
    """held places: 36, 28, 21, 15, 10 for the bulk's moves and the table's (with its still centre); three
    clean pairs: some two always share"""
    T, J = spn(4)
    eta = np.diag([-1, -1] + [1] * 7)
    so = []
    for i in range(9):
        for j in range(i + 1, 9):
            A = np.zeros((9, 9), int)
            A[i, j], A[j, i] = 1, -1
            so.append(np.linalg.inv(eta).astype(int) @ A)
    rng = np.random.default_rng(16)
    got = []
    for S, n in ((T, 8), (so, 9)):
        v = [rng.normal(size=n) for _ in range(4)]
        got.append([len(S) - (np.linalg.matrix_rank(np.array([np.concatenate([X @ u for u in v[:k]]) for X in S])) if
            k else 0) for k in range(5)])
    ok = got[0] == got[1] == [36, 28, 21, 15, 10 if not bug("c16") else 9]
    a = np.linspace(1, 6, 60)                                             
        # (i, j) unshared iff a_k^2 >= a_i^2 + a_j^2 - 1 (clean three): all three only at 1, 1, 1
    A, B, C = np.meshgrid(a, a, a, indexing="ij")
    none = (C ** 2 >= A ** 2 + B ** 2 - 1 - 1e-12) & (A ** 2 >= B ** 2 + C ** 2 - 1 - 1e-12) & (B ** 2 >= A ** 2 + C
        ** 2 - 1 - 1e-12)
    return ok and none.sum() == 1


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]


def run(loud=True):
    bad = 0
    for f in CHECKS:
        try:
            ok = bool(f())
        except Exception as e:
            ok = False
            if loud:
                print("     ", type(e).__name__, e)
        bad += not ok
        if loud:
            print("ok  " if ok else "FAIL", f"{f.__name__:4s}", f.__doc__)
    return bad


def mutants():
    missed = 0
    for f in CHECKS:
        MUT[0] = f.__name__
        try:
            caught = not f()
        except Exception:
            caught = True
        MUT[0] = None
        missed += not caught
        print("caught" if caught else "MISSED", f.__name__)
    return missed


def words():
    page, mine = open(PAGE, encoding="utf-8").read(), open(os.path.join(os.path.dirname(HERE), "CHECK-THREE-905.md"),
        encoding="utf-8").read()
    row = [l for l in mine.splitlines() if l.startswith("| **In `THREE-905.md`:**")]
    bad = n = 0
    for l in row:
        for old, new in re.findall(r"«(.*?)» → «(.*?)»", l):
            old, new, n = old.replace("¦", "|"), new.replace("¦", "|"), n + 1
            if page.count(old) > 1 or old == new:       # in the record they are worked in: gone, or standing once
                bad += 1
                print("stands", page.count(old), "times:", old[:100])
    long = [i + 1 for i, l in enumerate(mine.splitlines()) if len(l) > 121 and not l.startswith("|")]
    print(n, "changes,", bad, "bad;", len(mine.splitlines()), "lines; too long:", long)
    return bad + len(long)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    r = mutants() if "--mutants" in a else words() if "--words" in a else run()
    if "--print" in a:
        for k, v in OUT.items():
            print(k, v)
    print("bad:", r)
    sys.exit(1 if r else 0)
