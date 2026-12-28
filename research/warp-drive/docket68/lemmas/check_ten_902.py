#!/usr/bin/env python3
"""Second reader on TEN-902 (item 902).  Own code, written before the page's script was opened.
   python3 check_ten_902.py [--selftest] [--mutants] [--words]
Letters: real matrices built of I, X, Z, E.  g(A)^2 = -1 for the two directions like time, +1 for the others."""
import itertools, math, sys, os, re
from collections import defaultdict
from fractions import Fraction as Fr
import numpy as np

BRK = None                                   # name of the check that is broken on purpose
def bad(n): return BRK == n
M = {'I': np.array([[1, 0], [0, 1]]), 'X': np.array([[0, 1], [1, 0]]), 'Z': np.array([[1, 0], [0, -1]]),
     'E': np.array([[0, 1], [-1, 0]])}
def mat(s):
    m = np.array([[1]])
    for c in s: m = np.kron(m, M[c])
    return m
def ne(s): return s.count('E')
def anti(a, b): return sum(1 for x, y in zip(a, b) if x != 'I' and y != 'I' and x != y) % 2 == 1
MUL = {}
for a in 'IXZE':
    for b in 'IXZE':
        p = M[a] @ M[b]
        MUL[a, b] = [c for c in 'IXZE' if (p == M[c]).all() or (p == -M[c]).all()][0]
def mul(a, b): return ''.join(MUL[x, y] for x, y in zip(a, b))
def cliff(k, first, second, t, w):
    """t strings from the pool `first`, w from `second`, all at odds; exhaustive."""
    S = [''.join(p) for p in itertools.product('IXZE', repeat=k) if set(p) != {'I'}]
    po = [[s for s in S if ne(s) % 2 == first], [s for s in S if ne(s) % 2 == second]]
    def go(ch, cand1, cand2, nt):
        if nt == t:
            if len(ch) == t + w: return ch
            for i, s in enumerate(cand2):
                r = go(ch + [s], cand1, [x for x in cand2[i + 1:] if anti(s, x)], nt)
                if r: return r
            return None
        for i, s in enumerate(cand1):
            r = go(ch + [s], [x for x in cand1[i + 1:] if anti(s, x)], [x for x in cand2 if anti(s, x)], nt + 1)
            if r: return r
        return None
    return go([], po[0], po[1], 0)
CACHE = {}
def bulk(d):
    """strings g[0..1] like time, g[2..d] like space, for so(2, d)."""
    if d not in CACHE: CACHE[d] = cliff({3: 2, 4: 3, 7: 5}[d], 1, 0, 2, d)
    return CACHE[d]
def blade(g, idx):
    s = 'I' * len(g[0])
    for i in idx: s = mul(s, g[i])
    return s
def two(g): return {blade(g, c) for c in itertools.combinations(range(len(g)), 2)}
def three(g): return {blade(g, c) for c in itertools.combinations(range(len(g)), 3)}
def closure(A):
    A = set(A); new = set(A)
    while new:
        add = {mul(a, b) for a in new for b in A if anti(a, b)} - A
        A |= add; new = add
    return A
def refl(x, w, eta):
    q = sum(e * a * b for e, a, b in zip(eta, x, w)); n = sum(e * b * b for e, b in zip(eta, w))
    return [a - 2 * q / n * b for a, b in zip(x, w)]
def dot(x, y): return -x[0] * y[0] - x[1] * y[1] + sum(a * b for a, b in zip(x[2:], y[2:]))
def frac_fall(d, seed):
    rng = np.random.default_rng(seed); eta = [-1, -1] + [1] * d
    I = [[Fr(int(i == j)) for j in range(d + 2)] for i in range(d + 2)]
    u, v = I[0], I[1]
    for _ in range(4):
        while True:
            w = [Fr(int(x)) for x in rng.integers(-3, 4, d + 2)]
            if sum(e * b * b for e, b in zip(eta, w)) != 0: break
        u, v = refl(u, w, eta), refl(v, w, eta)
    return u, v
def vec(g, x, G=None):
    G = G or [mat(s) for s in g]
    return sum((Gi.astype(object) * xi for Gi, xi in zip(G, x)), np.zeros(G[0].shape, dtype=object))
def fvec(G, x): return sum(Gi * float(xi) for Gi, xi in zip(G, x))
def bits(D):
    c, s = math.cosh(D / 2) ** 2, math.sinh(D / 2) ** 2
    return c * math.log2(c) - (s * math.log2(s) if s > 0 else 0)
def gauss_bits(sig, Om):
    """entropy of a quiet state from its table of squares, by its own turning numbers."""
    ev = np.abs(np.linalg.eigvals(sig @ Om).imag); ev = np.sort(ev)[::2]
    return sum(((x + 1) / 2 * math.log2((x + 1) / 2) - ((x - 1) / 2 * math.log2((x - 1) / 2) if x > 1 + 1e-12 else 0))
        for x in ev)
OUT = {}
def show(n, *a):
    OUT[n] = re.sub(r'np\.(?:True|False)_|np\.(?:float|int)64\(([^)]*)\)', lambda m: m.group(1) or m.group(0)[3:-1], ' '
        ''.join(str(x) for x in a))
    if VERB: print('   ', n, *a)
VERB = False

# ---------------------------------------------------------------- the letters and the counts
def c1():
    "letters 4, 8, 32; the moves are 10, 15, 36 of the 10, 36, 528 forms; positive rest"
    ok = True; r = []
    for d, n in ((3, 4), (4, 8), (7, 32)):
        g = bulk(d); G = [mat(s) for s in g]; Om = G[0] @ G[1]
        ok &= (Om.T == -Om).all() and all(((Om @ x).T == -(Om @ x)).all() for x in G)
        t = two(g); ok &= all(((Om @ mat(s)).T == Om @ mat(s)).all() for s in t)
        ok &= len(t) == ((d + 2) * (d + 1) // 2 if not bad('c1') else d * d + 1)
        ok &= len(G[0]) == n and (Om @ Om == -np.eye(n)).all(); r.append((n, len(t), n * (n + 1) // 2))
    show('c1', r); return ok
def c2():
    "a sheet: moves that keep the parting, that cross it (boosts, turns): 6,2,2; 10,2,3; 28,2,6; table 20,8,8"
    r = []
    for d in (3, 4, 7):
        g = bulk(d); n = g[-1]; t = two(g); x = [s for s in t if anti(s, n)]
        r.append((len(t) - len(x), sum(ne(s) % 2 == 0 for s in x), sum(ne(s) % 2 == 1 for s in x)))
    g = bulk(4); Om = mul(g[0], g[1])
    S = [''.join(p) for p in itertools.product('IXZE', repeat=3)]
    sp = [s for s in S if ne(mul(Om, s)) % 2 == 0]
    x = [s for s in sp if anti(s, g[-1])]
    r.append((len(sp) - len(x), sum(ne(s) % 2 == 0 for s in x), sum(ne(s) % 2 == 1 for s in x)))
    show('c2', r); return r == [(6, 2, 2), (10, 2, 3), (28, 2, 6), (20, 8, 8 if not bad('c2') else 4)]
def c3():
    "the height formula, exact fractions: (half one of uv)^2 = -(1 + a^2 + b^2), in four, five, eight"
    ok = True
    for d in (3, 4, 7):
        g = bulk(d); G = [mat(s) for s in g]; N = len(G[0])
        one = np.array([[Fr(int(i == j)) for j in range(N)] for i in range(N)], dtype=object)
        for seed in range(3 if d < 7 else 1):
            u, v = frac_fall(d, seed); a, b = u[-1], v[-1]
            P = (one + G[-1].astype(object)) * Fr(1, 2); U, V = vec(g, u, G), vec(g, v, G)
            X = P.dot(U).dot(V).dot(P); nu2 = 1 + a * a + b * b
            if bad('c3'): nu2 = 1 + a * a + b * b + a * a * b * b
            ok &= dot(u, v) == 0 and dot(u, u) == -1 and (a, b) != (0, 0) and (X.dot(X) == -nu2 * P).all()
    show('c3', 'exact, 7 falls'); return ok
def c4():
    "amount: k pairs a side, k bits(D); from the quiet state's own squares, and for one pair from its list of steps"
    ok = True; r = []
    rng = np.random.default_rng(5)
    for d, k in ((3, 1), (4, 2), (7, 8)):
        g = bulk(d); G = [mat(s).astype(float) for s in g]; Om = G[0] @ G[1]; N = len(Om)
        for _ in range(3):
            u, v = np.eye(d + 2)[0], np.eye(d + 2)[1]; eta = np.array([-1, -1] + [1] * d)
            for _ in range(4):
                w = rng.normal(size=d + 2); w = w if abs((eta * w * w).sum()) > .5 else w + np.eye(d + 2)[2] * 2
                R = lambda x: x - 2 * (eta * x * w).sum() / (eta * w * w).sum() * w
                u, v = R(u), R(v)
            J = fvec(G, u) @ fvec(G, v); sig = -Om @ J; sig = sig if sig[0, 0] > 0 else -sig
            w_, W = np.linalg.eigh(G[-1]); W1 = W[:, w_ > 0]
            o1 = W1.T @ Om @ W1
            # squares of the letters of one half, and their pairing, in any basis of that half
            ev = np.linalg.eigvals(np.linalg.solve(o1, W1.T @ sig @ W1)); nu = np.sort(np.abs(ev.imag))[::2]
            S = sum((x + 1) / 2 * math.log2((x + 1) / 2) - ((x - 1) / 2 * math.log2((x - 1) / 2) if x > 1 + 1e-9 else
                0) for x in nu)
            D = math.asinh(math.hypot(u[-1], v[-1]))
            ok &= abs(S - (k if not bad('c4') else k + 1) * bits(D)) < 1e-6 * (1 + S)
        r.append((d + 1, k))
    D = 1.7; t = math.tanh(D / 2) ** 2; p = [(1 - t) * t ** n for n in range(4000)]
    ok &= abs(-sum(x * math.log2(x) for x in p if x > 0) - bits(D)) < 1e-9
    show('c4', r); return ok
def c5():
    "numbers: one bit at D = 1.04; bits(1) = 0.951; a length of 2 in the table's: 2.34 to 3.02; twice the way " \
        "isn't twice the share"
    lo, hi = .1, 3
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if bits(m) < 1 else (lo, m)
    a, b = bits(2), 2 * bits(math.sqrt(2))
    r = (round(lo, 3), round(bits(1), 3), round(a, 2), round(b, 2), round(bits(2) / bits(1), 2), round(bits(.2) /
        bits(.1), 2))
    show('c5', r); return r[:4] == (1.037 if not bad('c5') else 1.1, .951, 2.34, 3.02) and abs(r[4] - 2) > .3
def dist(s1, s2):
    ev = np.linalg.eigvals(np.linalg.solve(s1, s2)).real
    return math.sqrt(np.mean(np.log(ev) ** 2))
def expm(X):
    n = max(0, int(np.ceil(np.log2(np.abs(X).sum() + 1))) + 6); Y = X / 2 ** n; R = np.eye(len(X)); T = np.eye(len(X))
    for k in range(1, 14): T = T @ Y / k; R = R + T
    for _ in range(n): R = R @ R
    return R
def c6():
    "O: no unshared quiet state is nearer than D, neither among those the moves make nor in the pairs' whole room"
    rng = np.random.default_rng(2); ok = True; r = []
    for d in (3, 4, 7):
        g = bulk(d); G = [mat(s).astype(float) for s in g]; Om = G[0] @ G[1]; N = len(Om); D = 1.3
        S0 = expm(D / 2 * G[0] @ G[-1]); sig = S0 @ S0.T; base = np.eye(N)
        ok &= abs(dist(base, sig) - D) < 1e-6
        # whole room of unshared states: forms A with Om^-1 A in the pairs' moves and commuting with g(n)
        best = 9
        for k in range(150 if d < 7 else 60):
            A = rng.normal(size=(N, N)); A = A + A.T; X = Om @ A
            X = (X + G[-1] @ X @ G[-1]) / 2
            if bad('c6'): X = -G[0] @ G[-1] * 2.0 * (k + 1) / 40 + 0 * X
            X = X * rng.choice([.02, .1, .4, 1.]) / np.linalg.norm(X) * math.sqrt(N)
            if bad('c6'): X = G[0] @ G[-1] * (k + 1) / 100
            S = expm(X); best = min(best, dist(S @ S.T, sig))
        ok &= best > D - 1e-9; r.append((d + 1, round(best, 4)))
        # first slope nought, exactly: the way's own move is at odds with g(n), those along the unshared aren't
        ok &= anti(mul(g[0], g[-1]), g[-1])
    show('c6', 'D = 1.3; nearest tried', r); return ok
def c7():
    "N: from any quiet state J to any other J' the root of -J'J leads, and it is one of the moves; 36"
    rng = np.random.default_rng(4); ok = True
    for d in (3, 4, 7):
        g = bulk(d); G = [mat(s).astype(float) for s in g]; Om = G[0] @ G[1]; N = len(Om)
        B = [mat(s).astype(float) for s in two(g)]
        def quiet():
            S = expm(sum(rng.normal() * .35 * b for b in B)); return S @ Om @ np.linalg.inv(S)
        J, K = quiet(), quiet(); w, V = np.linalg.eig(-K @ J); R = (V @ np.diag(np.sqrt(w + 0j)) @ np.linalg.inv(V)).real
        ok &= np.allclose(R @ J @ np.linalg.inv(R), K, atol=1e-6) and np.allclose(R.T @ Om @ R, Om, atol=1e-6)
        Ri = np.linalg.inv(R)                # is it a move of the bulk?  it must carry spots to spots
        F = np.array([x.ravel() for x in G]).T
        if bad('c7'): R = R @ expm(.3 * G[0] @ G[1] @ G[2] @ np.diag(np.sign(np.arange(N) - .5))); Ri = np.linalg.inv(R)
        for x in G:
            y = (R @ x @ Ri).ravel(); ok &= np.allclose(F @ np.linalg.lstsq(F, y, rcond=None)[0], y, atol=1e-6)
    show('c7', 'three pairs of states, bulks of four, five, eight'); return ok
def c8():
    "rooms: quiet states 6, 8, 14 of 6, 20, 272; sheets 4, 5, 8; cuts 6, 8, 14, half plus, half minus"
    r = []
    for d, m in ((3, 2), (4, 4), (7, 16)):
        g = bulk(d); t = two(g); J = mul(g[0], g[1]); K = mul(g[0], g[-1])
        q = [s for s in t if anti(s, J)]; cu = [s for s in t if anti(s, K)]
        r.append((len(q), m * (m + 1), sum(anti(s, g[-1]) for s in t), len(cu), sum(ne(s) % 2 == 0 for s in cu)))
    show('c8', r); return r == [(6, 6, 4, 6, 3), (8, 20, 5, 8, 4), (14, 272 if not bad('c8') else 14, 8, 14, 7)]
def c9():
    "the ruler u^v^n: at ten a move of the ten, at fifteen and 36 not; moves that keep fall and sheet: 1, 3, 15"
    r = []
    for d in (3, 4, 7):
        g = bulk(d); t = two(g); R = blade(g, (0, 1, d + 1))
        # D > 0: fall spanned by a tipped u and v: only moves that leave u, v and n each alone keep both
        k = [s for s in t if not any(anti(s, g[i]) for i in (0, 1, d + 1))]
        r.append((R in t, len(k), R in k))
    show('c9', r); return r == [(True, 1, True), (False, 3, False), (False if not bad('c9') else True, 15, False)]
def c10():
    "15 + 20 + 1 = the table's 36; 36 + 84 = 120; the rulers alone, closed, make both; the one = the walls' three"
    g4, g7 = bulk(4), bulk(7); Om = mul(g4[0], g4[1])
    tab = {''.join(p) for p in itertools.product('IXZE', repeat=3)}; tab = {s for s in tab if ne(mul(Om, s)) % 2 == 0}
    a, b = two(g4), three(g4); C = closure(a | b); one = C - a - b
    ok = (len(a), len(b), len(C), len(one)) == (15, 20, 36, 1) and C == tab and closure(b) == tab
    ok &= one == {blade(g4, range(6))}
    A, B = two(g7), three(g7); Q = closure(A | B)
    ok &= (len(A), len(B), len(Q)) == (36, 84, 120) and closure(B) == Q and closure(A) == A
    w = [mul(g7[i], g7[j]) for i, j in ((6, 7), (7, 8), (6, 8))]
    inv = {s for s in Q if not any(anti(s, x) for x in w)}
    six = g7[:6]; ok &= inv == closure(two(six) | three(six)) and len(inv) == (36 if not bad('c10') else 39)
    ok &= blade(g7, (6, 7, 8)) in inv and blade(g7, (6, 7, 8)) not in two(six) | three(six)
    # rulers span: random u ^ v ^ n
    rk = []
    for d in (3, 4, 7):
        rng = np.random.default_rng(1); eta = np.diag([-1., -1.] + [1.] * d); rows = []; e = np.eye(d + 2)
        idx = list(itertools.combinations(range(d + 2), 3))
        for _ in range(len(idx) + 12):
            X = expm(sum(rng.normal() * .3 * (np.outer(e[i], e[j]) - np.outer(e[j], e[i])) @ eta for i in range(d + 2)
                for j in range(i)))
            Y = X[:, [0, 1, d + 1]]; rows.append([np.linalg.det(Y[list(i)]) for i in idx])
        rk.append(np.linalg.matrix_rank(np.array(rows), tol=1e-8))
    ok &= rk == [10, 20, 84]
    show('c10', len(a), len(b), len(one), '|', len(A), len(B), len(Q), '| rulers span', rk); return ok
def c11():
    "the one is itself a ruler: of the parting that a fall makes (the two hands), when both heights are alike"
    g = bulk(4); G = [mat(s).astype(float) for s in g]; I = mat(blade(g, range(6))).astype(float); J0 = G[0] @ G[1]
    Q = J0 @ I; ok = np.allclose(Q @ Q, np.eye(8)); Q = Q
    # a push that opens both hands' pairs alike: boost T-1 crosses that parting
    S = expm(.6 * G[0] @ G[2]); J = S @ J0 @ np.linalg.inv(S); P, P2 = (np.eye(8) + Q) / 2, (np.eye(8) - Q) / 2
    X, Y = P @ J @ P, P2 @ J @ P2; c = math.cosh(1.2)
    turn = X / c - Y / c                      # one half turns as the state seen, the other back
    e = min(np.abs(turn - I).max(), np.abs(turn + I).max()); f = np.abs(J @ turn - turn @ J).max()
    show('c11', 'off by', '%.0e' % e, 'keeps the state', '%.0e' % f)
    return ok and e < 1e-9 and f < 1e-9 and (not bad('c11') or np.allclose(X, P @ J0 @ P))
def c12():
    "no still state on the letters: no form without minus is kept by the 10, 15, 36; so no finite set of a field's pairs"
    r = []; ok = True
    for d in (3, 4, 7):
        g = bulk(d); k = len(g[0]); t = list(two(g)); S = [''.join(p) for p in itertools.product('IXZE', repeat=k)]
        com = [s for s in S if not any(anti(s, x) for x in t)]        # what commutes with all moves
        Om = mul(g[0], g[1]); forms = [mul(Om, s) for s in com]; sym = [s for s in forms if ne(s) % 2 == 0]
        # any kept symmetric form is Om times a mix of these; each has as many minus as plus, and so has any mix
        ok &= all(np.trace(mat(s)) == 0 for s in sym) and 'I' * k not in sym; r.append((d + 1, len(com), len(sym)))
    show('c12', '(directions, commuting, kept symmetric forms, all with trace 0)', r)
    return ok and r == [(4, 1, 0), (5, 2, 1), (8, 4, 3 if not bad('c12') else 0)]
def side(D, n=7, De=4., N=700):
    """a quiet quantum in the bulk of n + 1 directions, its fall at rest D above a sheet: how much of it lies above."""
    h = np.linspace(-9, 9, 2 * N + 1); e = np.linspace(0, 9, N + 1); H, Et = np.meshgrid(h, e, indexing='ij')
    ch = math.cosh(D) * np.cosh(H) * np.cosh(Et) - math.sinh(D) * np.sinh(H)
    f = ch ** (-2 * De - 1) * np.cosh(H) ** (n - 1) * np.sinh(Et) ** (n - 2); wt = np.ones(len(h)); wt[N] = .5
    F = f.sum(axis=1); return (F[h > 0].sum() + F[N] / 2) / F.sum(), F.sum() * (h[1] - h[0]) * (e[1] - e[0])
def c13():
    "one quantum, top of its fall: up the sheet the letters share more, the two sides less (one bit in the sheet)"
    r = []; tot = []
    for D in (0, .5, 1.04, 2.):
        p, T = side(D); tot.append(T); hb = -sum(x * math.log2(x) for x in (p, 1 - p) if x > 0)
        r.append((D, round(p, 3), round(hb, 3), round(8 * bits(D), 2)))
    show('c13', '(D, part above the sheet, bits by place, bits by letters)', r)
    a = [x[2] for x in r]; b = [x[3] for x in r]
    if bad('c13'): a = a[::-1]
    return max(tot) / min(tot) - 1 < 1e-3 and a == sorted(a,
        reverse=True) and b == sorted(b) and a[0] == 1.0 and b[0] == 0
def fock(rank, spin, vecs, roots, ys, Nmax):
    P = [defaultdict(int) for _ in range(Nmax + 1)]; P[0][(0,) * (rank + 1)] = 1
    add = lambda k, w: tuple(a + b for a, b in zip(k, w))
    for y in ys:
        for w in spin:
            for n in range(1, Nmax + 1):
                for k, c in list(P[n - 1].items()): P[n][add(k, w + (y,))] += c
    for v in vecs:
        Q = [defaultdict(int) for _ in range(Nmax + 1)]
        for n in range(Nmax + 1):
            for k, c in P[n].items():
                Q[n][k] += c
                if n + 2 <= Nmax: Q[n + 2][add(k, v + (0,))] -= c
        P = Q
    out = {}
    for n in range(Nmax + 1):
        D = P[n]
        for r in roots:
            F = defaultdict(int)
            for k, c in D.items(): F[k] += c; F[add(k, tuple(-x for x in r) + (0,))] -= c
            D = F
        for k, c in D.items():
            if c and all(k[i] >= k[i + 1] for i in range(rank - 1)) and k[rank - 1] >= 0: out[n,
                k[:rank]] = out.get((n, k[:rank]), 0) + c
    return out
def c14():
    "what lives on sixteen pairs in eight: lowest 4 (no turn), half-turn from 9/2; not the hand 7/2, light 6, gravity 7"
    half = [tuple(s) for s in itertools.product((1, -1), repeat=3)]
    vecs = [(0, 0, 0)] + [tuple(2 * s if i == j else 0 for j in range(3)) for i in range(3) for s in (1, -1)]
    roots = [(2, -2, 0), (2, 0, -2), (0, 2, -2), (2, 2, 0), (2, 0, 2), (0, 2, 2), (2, 0, 0), (0, 2, 0), (0, 0, 2)]
    F = fock(3, half, vecs, roots, (1, -1), 6); E = lambda n: 4 + Fr(n, 2)
    pos = sorted((E(n), k, c) for (n, k), c in F.items() if c > 0)
    has = lambda e, k: any(a == e and b == k for a, b, c in pos)
    ok = has(4, (0, 0, 0)) and has(Fr(9, 2), (1, 1, 1)) and min(a for a, b, c in pos) == 4
    ok &= not has(Fr(7, 2), (1, 1, 1)) and not has(6, (2, 0, 0)) and not has(7, (4, 0, 0)) and has(5, (2, 2, 0))
    # control: in a bulk of four, two sets of its two pairs do hold the weightless half-turn quantum, light and gravity
    G = fock(1, [(1,), (-1,)], [(0,), (2,), (-2,)], [(2,)], (1, -1), 6); E4 = lambda n: 1 + Fr(n, 2)
    p4 = {(E4(n), k[0]) for (n, k), c in G.items() if c > 0}
    ok &= {(Fr(3, 2), 1), (Fr(2), 2), (Fr(3), 4)} <= p4 and (min(e for e, _ in p4) == (1 if not bad('c14') else Fr(1,
        2)))
    show('c14', 'eight:', [(str(a), tuple(str(Fr(x, 2)) for x in b), c) for a, b, c in pos[:6]], '| four, two '
        'sets:', sorted((str(a), str(Fr(b, 2))) for a, b in p4)[:7])
    return ok
def c15():
    "a quantum that turns by itself is never unshared between a sheet's halves: at rest 1, 1.5, 2.03 bits for 1/2, 1, 2"
    g = bulk(4); ok = anti(blade(g, range(6)) if not bad('c15') else blade(g, (0, 1)), g[-1])    
        # the turn by itself has no part within either half
    r = []
    for k in (1, 2, 4):
        p = [math.comb(k, j) / 2 ** k for j in range(k + 1)]; r.append(round(-sum(x * math.log2(x) for x in p), 2))
    # least over all lowest states of light's wave: s1 a1^2 + s2 a2^2
    def light(s1, s2):
        A = np.zeros((3, 3, 3, 3), complex)               # c1, c2 | c1', c2'
        for m, s in ((0, s1), (1, s2)):
            for j in range(3):
                i = [0, 0]; i2 = [0, 0]; i[m] = 2 - j; i2[m] = j
                A[i[0], i[1], i2[0], i2[1]] += s * math.sqrt(math.comb(2, j)) / 2 * (-1j) ** j
        w = np.linalg.svd(A.reshape(9, 9), compute_uv=False) ** 2; return -sum(x * math.log2(x) for x in w if x > 1e-14)
    L = [light(math.cos(t), math.sin(t) * np.exp(1j * f)) for t in np.linspace(0, math.pi / 2, 25) for f in
        np.linspace(0, math.pi, 9)]
    show('c15', r, 'light, least and most at its lowest', round(min(L), 3), round(max(L), 3))
    return ok and r == [1.0, 1.5, 2.03] and abs(min(L) - 1.5) < 1e-6
def c16():
    "half-turn things in eight, one time: 16 numbers (one hand, or its own mirror) or 32; the 36 need all 32"
    r16 = cliff(4, 0, 1, 1, 7)                             # time squares +1, seven ways -1, real 16
    r8 = cliff(3, 0, 1, 1, 7)
    g = bulk(7); k = 5; S = [''.join(p) for p in itertools.product('IXZE', repeat=k)]
    com = [s for s in S if not any(anti(s, x) for x in two(g))]; sq = sorted(ne(s) % 2 for s in com)
    # commuting set: 1 and three that square to -1 and are at odds: quaternions, no part of the 32 is kept
    ok = r16 is not None and r8 is None and sq == [0, 1, 1, 1] and all(anti(a, b) for a, b in
        itertools.combinations([s for s in com if ne(s) % 2], 2))
    # the turns and pushes at one spot (28) do part the 32 into two hands of 16
    spot = [s for s in two(g) if not anti(s, g[0])]; com28 = [s for s in S if not any(anti(s, x) for x in spot)]
    ok &= len(spot) == 28 and (len(com28) == 8) == (not bad('c16'))
    show('c16', '16 numbers:', bool(r16), '; 8:', bool(r8), '; commute with 36:', len(com), '; with 28:', len(com28))
    return ok
def c17():
    "a half-turn field's pairs share by an angle: never over one bit a pair; wave and twin of its cut too"
    f = lambda n: -sum(x * math.log2(x) for x in (n, 1 - n) if 0 < x < 1); g = lambda t: f(math.sin(t) ** 2)
    top = max(g(t) for t in np.linspace(0, math.pi, 1001))
    w = [round(f(1 / (math.exp(2 * math.pi * o) + 1)), 4) for o in (0, .1, .5)]
    b = [round(bits(2 * math.atanh(math.exp(-math.pi * o))), 4) for o in (.1, .5)]
    show('c17', 'top', round(top, 4), 'half-turn wave', w, 'other', b)
    return abs(top - (1 if not bad('c17') else 2)) < 1e-9 and w[0] == 1.0
def c18():
    "cuts: how many of their numbers the boost pairs: 6/6, 8/8, 14/14; our flat plane's ten: 4 of 6"
    r = []
    def rank(Lam, d, keep=None):                           # vector matrices for so(2,d)
        n = d + 2; eta = np.diag([-1.] * 2 + [1.] * d); e = np.eye(n)
        A = [(np.outer(e[i], e[j]) - np.outer(e[j], e[i])) @ eta for i, j in itertools.combinations(range(n), 2)]
        if keep is not None:                               # moves that leave the null direction keep alone
            Q = np.array([a @ keep for a in A]).T; _, s, Vt = np.linalg.svd(Q); nul = Vt[(s > 1e-9).sum():]
            A = [sum(c * a for c, a in zip(x, A)) for x in nul]
        H = (np.outer(e[Lam[0]], e[Lam[1]]) - np.outer(e[Lam[1]], e[Lam[0]])) @ eta
        W = np.array([[np.trace(H @ (a @ b - b @ a)) for b in A] for a in A])
        return len(A), np.linalg.matrix_rank(W, tol=1e-9)
    for d in (3, 4, 7): r.append(rank((0, d), d))
    k = np.zeros(6); k[1] = 1; k[5] = 1                    # null direction of T' and the depth
    r.append(rank((0, 2), 4, k)); show('c18', r)
    # the stabiliser of the cut in the flat ten: boost, one turn, two shifts: 10 - 4 = 6 cut numbers, 4 paired
    return r == [(10, 6), (15, 8), (36, 14), (10, 4 if not bad('c18') else 6)]
def c19():
    "planes: bent inward part the letters, flat and growing ones don't"
    r = []
    for d in (3, 4, 7):
        G = [mat(s) for s in bulk(d)]; n = len(G[0]); G = G if not bad('c19') else G[::-1]
        r.append(((G[-1] @ G[-1] == np.eye(n)).all(), ((G[1] + G[-1]) @ (G[1] + G[-1]) == 0).all(), (G[0] @ G[0] ==
            -np.eye(n)).all()))
    show('c19', r); return all(all(x) for x in r)
def c20():
    "two bodies, each moved as the bulk moves it: what they share never changes; a clock with a pull between them does"
    rng = np.random.default_rng(8); g = bulk(3); G = [mat(s).astype(float) for s in g]; Om = G[0] @ G[1]
    Z = np.zeros((4, 4))
    O2 = np.block([[Om, Z], [Z, Om]]); A = rng.normal(size=(8, 8)); X = O2 @ (A + A.T) * .12; S = expm(X); sig = S @ S.T
    f = lambda s: sum(((x + 1) / 2 * math.log2((x + 1) / 2) - ((x - 1) / 2 * math.log2((x - 1) / 2) if x > 1 + 1e-9
        else 0)) for x in np.sort(np.abs(np.linalg.eigvals(Om @ s[:4, :4]).imag))[::2])
    a = f(sig); m = expm(sum(rng.normal() * .4 * mat(s) for s in two(g))); MM = np.block([[m, Z], [Z, m]])
    b = f(MM @ sig @ MM.T)
    pull = np.block([[Z, .3 * np.eye(4)], [.3 * np.eye(4), Z]]); H = np.eye(8) + pull; T = expm(O2 @ H * .7)
    if bad('c20'): MM = expm(O2 @ pull); b = f(MM @ sig @ MM.T)
    c0, c1_ = f(np.eye(8)), f(expm(O2 @ (np.eye(8) + np.kron(np.array([[0, 1], [1, 0]]), np.diag([.5, 0, 0, 0]))) *
        .7) @ expm(O2 @ (np.eye(8) + np.kron(np.array([[0, 1], [1, 0]]), np.diag([.5, 0, 0, 0]))) * .7).T)
    show('c20', round(a, 6), round(b, 6), 'with a pull', round(c0, 6), round(c1_, 4))
    return abs(a - b) < 1e-8 and a > .01 and c0 < 1e-9 and c1_ > 1e-3
def c21():
    "O again: the moves that never share, with any one that crosses, give all: 10, 15, 36 (and the table's 36)"
    r = []; ok = True
    for d in (3, 4, 7):
        g = bulk(d); t = two(g); keep = {s for s in t if not anti(s, g[-1])}
        ok &= closure(keep) == keep and all(closure(keep | ({x} if not bad('c21') else set())) == t for x in t -
            keep); r.append((len(keep), len(t)))
    g = bulk(4); Om = mul(g[0], g[1])
    T = {s for s in (''.join(p) for p in itertools.product('IXZE', repeat=3)) if ne(mul(Om, s)) % 2 == 0}
    k = {s for s in T if not anti(s, g[-1])}; ok &= all(closure(k | {x}) == T for x in T - k); r.append((len(k), len(T)))
    show('c21', r); return ok
def c22():
    "no number of sets of pairs holds the weightless half-turn quantum in five (lowest 2) or eight (7/2); in four two do"
    low = {4: (Fr(3, 2), lambda P, N: Fr(N + P, 2)), 5: (Fr(2), lambda P, N: Fr(N, 2) + P), 8: (Fr(7, 2), lambda P, N:
        Fr(N, 2) + 4 * P)}
    r = {D: [P for P in range(1, 9) for N in range(1, 12, 2) if f(P, N) == e] for D, (e, f) in low.items()}
    # gravity (7) and light (6) in eight: two sets or more start at 8
    big = [e for e in (6, 7) if e >= 4 * 2]
    show('c22', r, big); return r == {4: [2], 5: [], 8: []} and not big if not bad('c22') else r[8] != []
CH = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22]

NEW = {}
def words(page='CHECK-TEN-902.md', write=None):
    "in the record the changes are worked in: each old wording gone, or standing once"
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    t = open(os.path.join(here, page), encoding='utf8').read()
    n = b = 0
    for f, row in re.findall(r'^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', t, re.M):
        org = open(os.path.join(here, f), encoding='utf8').read()
        for old, new in re.findall(r'«([^»]*)» → «([^»]*)»', row):
            n += 1; k = org.count(old.replace('¦', '|')); b += k > 1 or old == new
    print('words: %d old ones, %d wrong' % (n, b)); return b == 0 and n > 0
def run():
    r = {}
    for f in CH:
        try: r[f.__name__] = bool(f())
        except Exception as e: r[f.__name__] = False; OUT[f.__name__] = 'error ' + repr(e)
    return r
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--words' in a: sys.exit(0 if words() else 1)
    if '--mutants' in a:
        miss = 0
        for f in CH:
            BRK = f.__name__
            try: k = bool(f())
            except Exception: k = False
            print(f.__name__, 'NOT CAUGHT' if k else 'caught'); miss += k
        print('%d of %d broken copies caught' % (len(CH) - miss, len(CH))); sys.exit(1 if miss else 0)
    r = run()
    for f in CH: print('ok  ' if r[f.__name__] else 'FAIL', f.__name__, f.__doc__, '\n        ', OUT.get(f.__name__, ''))
    print('%d of %d' % (sum(r.values()), len(r))); sys.exit(0 if all(r.values()) else 1)
