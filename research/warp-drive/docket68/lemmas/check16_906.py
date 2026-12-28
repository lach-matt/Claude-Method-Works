#!/usr/bin/env python3
"""Second reader on DEFINE16-906, IDENTIFY16-906, PRINT16-906 (item 906).  Own code; e1 to e10 written before the pages'
scripts were opened.   python3 check16_906.py [--selftest] [--mutants] [--words]
Letters: 32 real numbers; G[0], G[1] square to -1 (the two directions like time), G[2..8] to +1."""
import itertools, math, os, re, sys
from collections import defaultdict
from fractions import Fraction as Fr
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')        # shared machine: one thread is quickest
import numpy as np

BRK = None
OUT = {}
def bad(n): return BRK == n
def show(n, *a): OUT[n] = ' '.join(str(x) for x in a)
I2 = np.eye(2, dtype=int); X = np.array([[0, 1], [1, 0]]); Z = np.array([[1, 0], [0, -1]])
E = np.array([[0, 1], [-1, 0]])
def K(*a):
    m = np.array([[1]])
    for x in a: m = np.kron(m, x)
    return m
def seven():
    S = [s for s in (K(*p) for p in itertools.product([I2, X, Z, E], repeat=3)) if (s.T == -s).all()]
    def go(ch, c):
        if len(ch) == 7: return ch
        for i, s in enumerate(c):
            r = go(ch + [s], [t for t in c[i + 1:] if (s @ t + t @ s == 0).all()])
            if r: return r
    return go([], S)
g = [np.kron(E, l) for l in seven()] + [np.kron(X, np.eye(8, dtype=int)), np.kron(Z, np.eye(8, dtype=int))]
G = [np.kron(E, g[0]), np.kron(E, g[1])] + [np.kron(I2, a) for a in g[2:]]
eta = [-1, -1] + [1] * 7
one = np.eye(32, dtype=int)
MV = {(a, b): G[a] @ G[b] for a in range(9) for b in range(a + 1, 9)}
W = MV[0, 1]
qi = np.kron(E, np.eye(16, dtype=int)); qj = np.kron(X, g[0] @ g[1]); qk = qi @ qj
Q = [one, qi, qj, qk]
def ker(rows):
    "matrices x, as vectors, with every (L, R): L x + x R = 0"
    A = np.zeros((1024, 1024))
    for L, R in rows:
        L, R = L.astype(float), R.astype(float)              
            # T = 1 x L + R^T x 1, and A = sum of T^T T, by its four pieces
        A += np.kron(one, L.T @ L) + np.kron(R.T, L.T) + np.kron(R, L) + np.kron(R @ R.T, one)
    return int((np.linalg.eigvalsh(A) < 1e-7).sum())
def eq(a, b): return (a == b).all()

def e1():
    "the letters: nine at odds, 36 moves; four tables leave the 36 alone (1, i, j, k); four forms are kept, one odd"
    ok = all(eq(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * eta[a] * one) for a in range(9) for b in range(9))
    gen = [MV[k] for k in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8))]
    if bad('e1'): gen = gen[:-1]
    c = ker([(m, -m) for m in gen]); f = ker([(m.T, m) for m in gen])
    ok &= all(eq(q @ m, m @ q) for q in Q for m in MV.values())
    ok &= eq(W.T, -W) and all(eq((W @ q).T, W @ q) and sorted(np.linalg.eigvalsh(W @ q).round())[15:17] == [-1, 1] for
        q in Q[1:])
    ok &= all(eq(m.T @ W + W @ m, 0 * W) for m in MV.values())
    show('e1', 'leave alone', c, 'forms', f); return ok and (c, f) == (4, 4)
def so9(l):
    r = [Fr(7, 2), Fr(5, 2), Fr(3, 2), Fr(1, 2)]; n = d = Fr(1)
    for i in range(4):
        a = l[i] + r[i]; n *= a; d *= r[i]
        for j in range(i + 1, 4): b = l[j] + r[j]; n *= a * a - b * b; d *= r[i] ** 2 - r[j] ** 2
    return int(n / d)
def e2():
    "kinds of nine directions up to 32 numbers: 1, 9, 16; an odd form wants 1 and 9 an even number of times: three ways"
    ks = [tuple(Fr(x, 2) for x in l) for l in itertools.product(range(7), repeat=4) if l[0] >= l[1] >= l[2] >= l[3]
          and len({x % 2 for x in l}) == 1]
    d = sorted(x for x in (so9(l) for l in ks) if x <= 32)
    st = 1 if bad('e2') else 2
    ways = [(a, b, c) for a in range(0, 33, st) for b in range(0, 4, st) for c in range(3) if a + 9 * b + 16 * c == 32
        and c != 1]
    noidle = [w for w in ways if w[0] == 0]
    show('e2', d, 'idle, arrows, halves', ways)
    return d == [1, 9, 16] and ways == [(0, 0, 2), (14, 2, 0), (32, 0, 0)] and noidle == [(0, 0, 2)]
def e3():
    "the pairing has a sign left: W and -W aren't joined by anything that leaves the 36 alone; one has a floor, " \
        "the other none"
    j = all(eq(q.T @ W @ q, W) for q in Q)
    en = lambda w: np.linalg.eigvalsh(-(w @ W)).round(9)          # energy = z.(-w W/4).z for the pairing w
    a, b = en(W), en(-W if not bad('e3') else W)
    show('e3', 'energies', set(a.tolist()), set(b.tolist())); return j and set(a) == {1.} and set(b) == {-1.}
def e4():
    "what leaves the 36 alone and keeps the pairing: three moves, all coming round; 528 = 36 + 84 + 3 (1 + 9 + 126)"
    ok = all(eq(q.T @ W + W @ q, 0 * W) and eq(q @ q, -one) for q in Q[1:])
    d = [so9([1, 1, 0, 0]), so9([1, 1, 1, 0]), 1, so9([1, 0, 0, 0]), so9([1, 1, 1, 1])]
    t = d[0] + d[1] + (3 if not bad('e4') else 1) * sum(d[2:]); show('e4', d, t)
    return ok and d == [36, 84, 1, 9, 126] and t == 528
def e5():
    "the sheet's parting: 28 keep it, 8 cross; every mirror of the sheet (all four, u G8) leaves each half where it is"
    P = G[8]; keep = sum(eq(P @ m, m @ P) for m in MV.values())
    ok = eq(P.T @ W, W @ P) and eq(P @ P, one) and np.trace(P) == 0
    mir = [q @ G[8] for q in Q]; ref = all(eq(m @ MV[a, b], (-1) ** (b == 8) * MV[a, b] @ m) for m in mir for a, b in MV)
    stay = all(eq(m @ P, P @ m) and eq(m.T @ W @ m, W) for m in (mir if not bad('e5') else [G[7] @ G[8]]))
    show('e5', keep, 36 - keep); return ok and keep == 28 and ref and stay
def span(fix, flip):
    "tables u G_S (u in 1,i,j,k; S made of the numbers in fix) that are partings' stuff (P^T W = W P); how they " \
        "square, how each turns"
    r = []
    for k in range(len(fix) + 1):
        for S in itertools.combinations(fix, k):
            m = one
            for s in S: m = m @ G[s]
            for n, u in enumerate(Q):
                x = u @ m
                if eq(x.T @ W, W @ x): r.append((x, eq(x @ x, one), S, n))
    return r
def e6():
    "two places (21 moves keep both): six tables could part; the four that turn over all square to -1 and are " \
        "at odds: no parting"
    S = span([0, 8], 8); U, N = [], []
    ok = ker([(MV[a, b], -MV[a, b]) for a, b in MV if b == a + 1 and a > 0 and b < 8]) == 16
    res = []
    for mirror in (Q[:1] if bad('e6') else Q):               # the mirror may turn a partner too
        M = mirror @ G[8]; f = [x for x in S if eq(M @ x[0], -x[0] @ M)]
        res.append((len(f), any(x[1] for x in f), all(eq(a[0] @ b[0], -b[0] @ a[0]) for a, b in
            itertools.combinations(f, 2))))
    show('e6', len(S), res)
    return ok and len(S) == 6 and res[0] == (4, False, True) and len(res) == 4 and all(r[1:] == (False, True) for r in
        res)
def e7():
    "asked for less (two places at rest, 15 turns; mirror and a partner's half turn): partings turn over, each " \
        "by its mark"
    S = span([0, 1, 8], 8); M = Q[1] @ G[8]; f = [x for x in S if eq(M @ x[0], -x[0] @ M)]
    ok = ker([(MV[a, b], -MV[a, b]) for a, b in MV if b == a + 1 and a > 1 and b < 8]) == 32
    plus = [x for x in f if x[1]]; minus = [x for x in f if not x[1]]
    mk = all(eq(G[8] @ x[0], x[0] @ G[8]) and x[3] in (2, 3) for x in plus)
    sd = all(eq(G[8] @ x[0], -x[0] @ G[8]) for x in minus)
    M0 = G[8]; none = not any(x[1] for x in S if eq(M0 @ x[0], -x[0] @ M0))
    if bad('e7'): none = not none
    jW = qj @ W; blind = all(eq(jW @ MV[a, b], MV[a, b] @ jW) for a, b in MV if (a >= 2) or (a, b) == (0, 1))
    show('e7', 'plus', [(x[2], 'ijk'[x[3] - 1]) for x in plus], 'minus', len(minus))
    return ok and len(plus) == 4 and mk and sd and none and blind
def bits(D):
    c, s = math.cosh(D / 2) ** 2, math.sinh(D / 2) ** 2; return c * math.log2(c) - (s * math.log2(s) if s else 0)
def share(P, S):
    w, v = np.linalg.eigh(P.astype(float)); B = v[:, w > 0]; o = B.T @ W @ B; s = B.T @ S @ S.T @ B
    n = np.sort(np.abs(np.linalg.eigvals(np.linalg.inv(o) @ s).imag))[::2]
    return sum((x + 1) / 2 * math.log2((x + 1) / 2) - ((x - 1) / 2 * math.log2((x - 1) / 2) if x > 1 + 1e-9 else 0)
        for x in n)
def boost(a, b, D): return math.cosh(D / 2) * one + math.sinh(D / 2) * MV[a, b]
def e8():
    "up and down of the mark: the 22 that keep rest never share, the 14 others always, 8 bits(D); by the sheet: " \
        "only two do"
    P = qj @ W; k = sum(eq(P @ m, m @ P) for m in MV.values())
    a = [share(P, boost(t, b, 1.)) for t in (0, 1) for b in range(2, 9)]
    s = [share(G[8], boost(t, b, 1.)) for t in (0, 1) for b in range(2, 9)]
    if bad('e8'): a = s
    show('e8', k, round(min(a), 4), round(max(a), 4), round(8 * bits(1), 4), sum(x > 1e-6 for x in s))
    return k == 22 and all(abs(x - 8 * bits(1)) < 1e-6 for x in a) and sum(x > 1e-6 for x in s) == 2
PR = 2147483629
sp = [tuple(x) for x in itertools.product((1, -1), repeat=3)]; let = [(s, t) for s in sp for t in (1, -1)]
ix = {l: i for i, l in enumerate(let)}
def rais(f): return [(i, ix[o]) for (s, t), i in ix.items() for o in [f(s, t)] if o]
R7 = [rais(lambda s, t: ((1, -1, s[2]), t) if s[:2] == (-1, 1) else None), rais(lambda s, t: ((s[0], 1, -1), t) if
    s[1:] == (-1, 1) else None),
      rais(lambda s, t: ((s[0], s[1], 1), t) if s[2] == -1 else None), rais(lambda s, t: (s, 1) if t == -1 else None)]
def pr(s, u): return [(1, ix[(s, 1)], ix[(u, -1)]), (-1, ix[(s, -1)], ix[(u, 1)])]
LOW = pr((1, 1, 1), (1, -1, -1)) + [(-c, a, b) for c, a, b in pr((1, 1, -1), (1, -1, 1))]
def spaces(N):
    D = defaultdict(list); wt = [s + (t,) for s, t in let]
    def go(i, left, w, m):
        if i == 15:
            w = tuple(a + left * b for a, b in zip(w, wt[15]))
            if w[0] >= w[1] >= w[2] >= 0 and w[3] >= 0: D[w].append(m + (left,))
            return
        for k in range(left + 1): go(i + 1, left - k, tuple(a + k * b for a, b in zip(w, wt[i])), m + (k,))
    go(0, N, (0, 0, 0, 0), ()); return D
def rank(A):
    A = A % PR; r = 0; n, m = A.shape
    for c in range(m):
        nz = np.nonzero(A[r:, c])[0]
        if not len(nz): continue
        k = r + nz[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r] = A[r] * pow(int(A[r, c]), -1, PR) % PR; o = np.nonzero(A[r + 1:, c])[0] + r + 1
        if len(o): A[o] = (A[o] - (A[o, c][:, None] * A[r]) % PR) % PR
        r += 1
        if r == n: break
    return r
def kinds(N):
    out = {}
    for w, ms in spaces(N).items():
        row = {}; ent = []
        for j, m in enumerate(ms):
            for t, ra in enumerate(R7):
                for a, b in ra:
                    if m[a]: n = list(m); n[a] -= 1; n[b] += 1; ent.append((row.setdefault((t, tuple(n)), len(row)),
                        j, m[a]))
            for c, a, b in (LOW if not bad('e9') else []):
                if m[a] * m[b]: n = list(m); n[a] -= 1; n[b] -= 1; ent.append((row.setdefault((9, tuple(n)),
                    len(row)), j, c * m[a] * m[b]))
        if not row: out[w] = len(ms); continue
        A = np.zeros((len(row), len(ms)), dtype=np.int64)
        for i, j, c in ent: A[i, j] += c
        k = len(ms) - rank(A)
        if k: out[w] = k
    return out
def want(N): return {(s, s, min(s, j), j): 1 for s in range(N % 2, N + 1, 2) for j in range(N % 2, N + 1, 2) if max(s,
    j) == N}
def e9(top=7):
    "all lowest states, level by level, found and counted with no rule remembered: just the page's list, to 7 " \
        "letters (8 by hand)"
    r = []
    for N in range((5 if BRK else top) + 1): k = kinds(N); r.append(len(k) if k == want(N) else -1)
    show('e9', r); return r == [N + 1 - N % 2 for N in range(len(r))]
def b3(a, b, c):
    f = lambda x: x[0] * x[1] * x[2] * (x[0] ** 2 - x[1] ** 2) * (x[0] ** 2 - x[2] ** 2) * (x[1] ** 2 - x[2] ** 2)
    return int(f([Fr(a + 5, 2), Fr(b + 3, 2), Fr(c + 1, 2)]) / f([Fr(5, 2), Fr(3, 2), Fr(1, 2)]))
def e10():
    "with the weightless kinds' rule the list makes up every state, for all levels (60 agree; both sides of set " \
        "degree under 12)"
    def B(N):
        t = sum((j + 1) * b3(s, s, min(s, j)) for s, _, _, j in want(N)); n = N - 2; m = N - 4
        if n >= 0: t -= sum((j + 1) * b3(n, n - 2, j) for j in range(n % 2, n, 2))
        if m >= 0 and not bad('e10'): t += sum((j + 1) * b3(m - 2, m - 2, j) for j in range(m % 2, m, 2))
        return t
    rh = lambda N: sum(math.comb(7, k) * math.comb(N - k + 8, 8) for k in range(8) if N >= k)
    # the rule's second row, by the squares' sum: the step [s, s-1, j] has size E - (s + 4)
    c2 = lambda l: l[0] * (l[0] + 5) + l[1] * (l[1] + 3) + l[2] * (l[2] + 1)
    nul = all(4 + s + Fr(1, 2) * (c2((s, s - 1, j)) - c2((s, s, j)) - 6) == 0 for s in range(1, 9) for j in range(s))
    show('e10', [B(N) for N in range(6)]); return all(B(N) == rh(N) for N in range(60)) and nul
def e11():
    "eight and a ball's face of its own size: the weightless field of flat ten is just the kinds [0,0,0] at 4 + " \
        "j, each 2j + 1 times"
    n = 40; a = [0] * n
    for l in range(n):
        for k in range(n - l): a[l + k] += (2 * l + 1) * math.comb(k + 6, 6)
    b = [math.comb(k + 8, 8) + (math.comb(k + 7, 8) if k else 0) for k in range(n)]
    lad = all((4 + l) * (4 + l - 7) == -12 + l * (l + 1) for l in range(50))
    tie = Fr(8, 36) * (-56 + (2 if not bad('e11') else 0))
    show('e11', a[:4], b[:4], tie); return a == b and lad and tie == -12 and 66 == 36 + 3 + 27
def e12():
    "3/14: -12 in eight, energies 3 or 4; 3/16: -15/4 in five; and the tie takes up the spikes of two crossing " \
        "sheets to the last digit"
    t8, t5 = Fr(3, 14) * -56, Fr(3, 16) * -20; r = [e for e in range(8) if e * (e - 7) == t8]
    x, w = np.polynomial.legendre.leggauss(30); x = (x + 1) / 2; w = w / 2; l, a = 1., .3
    xi = 3 / 14 if not bad('e12') else 3 / 16; L = S = 0
    for sz, sy in itertools.product((1, -1), repeat=2):
        z, y = np.meshgrid(x * sz, x * sy, indexing='ij'); w2 = np.outer(w, w); h = 1 + abs(z) / l + abs(y) / a
        O = 1 / h
        A, B = (1 - z * z) ** 2, (1 - y * y) ** 2; P = 1 + .4 * z - .7 * y + .5 * z * y; c = A * B * P
        cz = -4 * z * (1 - z * z) * B * P + A * B * (.4 + .5 * y)
        cy = -4 * y * (1 - y * y) * A * P + A * B * (-.7 + .5 * z)
        f = c * h ** 3; fz = cz * h ** 3 + 3 * c * h * h * sz / l; fy = cy * h ** 3 + 3 * c * h * h * sy / a
        L += ((cz ** 2 + cy ** 2) * w2).sum()
        S += ((O ** 6 * (fz ** 2 + fy ** 2) - 56 * xi * (1 / l ** 2 + 1 / a ** 2) * O ** 8 * f * f) * w2).sum()
    for s in (1, -1):
        for q, o_, k in ((l, a, -.7), (a, l, .4)):
            t = x * s; o = 1 / (1 + abs(t) / o_); f = (1 - t * t) ** 2 * (1 + k * t) / o ** 3
            S += (w * xi * 28 * o ** 7 / q * f * f).sum()
    show('e12', t8, t5, r, round(L, 10), round(S, 10))
    return t8 == -12 and t5 == Fr(-15, 4) and r == [3, 4] and abs(L - S) < 1e-9
def e13():
    "with 638's sheets in, that field is two kinds, 3 and 4, and only 4 is on the ladder; no other kind on it " \
        "is blind to sheets"
    n = 40; a = [math.comb(k + 6, 6) + (math.comb(k + 5, 6) if k else 0) for k in range(n)]           # 3 and 4
    b = [math.comb(k + 7, 7) - (math.comb(k + 5, 7) if k > 1 else 0) for k in range(n)]                 
        # flat eight's own
    if bad('e13'): a = [math.comb(k + 6, 6) for k in range(n)]
    lad = {(s, s, min(s, j), 8 + max(s, j)) for s in range(30) for j in range(30) if (s + j) % 2 == 0}   # doubled
    blind = {(s, s, s, s + 6) for s in range(30)} | {(0, 0, 0, 8)}; show('e13', lad & blind)
    return a == b and lad & blind == {(0, 0, 0, 8)}
def e14():
    "649's own sum at the tie 3/16: (b - 3/2)^4 / 4, never under nought: such a field can't balance gravity's " \
        "135/128 at any leak"
    f = lambda m, b: (16 * m * m - 64 * m * b * b + 128 * m * b + 24 * m + 32 * b ** 4 - 192 * b ** 3 + 192 * b * b +
        48 * b + 27) / Fr(128)
    m = Fr(-15, 4) if not bad('e14') else Fr(-269, 100)
    ok = all(f(m, Fr(k, 7)) == (Fr(k, 7) - Fr(3, 2)) ** 4 / 4 for k in range(-20, 40))
    v = float(f(Fr(-269, 100), Fr(248, 100))); show('e14', round(v, 4), -135 / 128)
    return ok and abs(v + 135 / 128) < 2e-3
def e15():
    "a growing sky: in the flat chart our plane is straight at rest or at a constant rate, else bent; the " \
        "bend's odd part is (rho + p)/sigma"
    r = []
    for H, rate in ((.3, 'const'), (.3, 'stuff')):                             
        # l = 1; size s(T), depth 1/s, chart time t
        s = (lambda T: math.exp(H * T)) if rate == 'const' or bad('e15') else (lambda T: (1 + 2 * H * T) ** .5)
        d = lambda F, T, h=1e-4: (F(T + h) - F(T - h)) / (2 * h)
        dt = lambda T: math.sqrt(1 + (d(s, T) / s(T)) ** 2) / s(T); z = lambda T: 1 / s(T); v = lambda T: d(z, T) / dt(T)
        r.append(abs(d(v, 1., 1e-3) / dt(1.)))
    c, Gn = 2.998e8, 6.674e-11; rho = .31 * 7.7e-10
    q = [rho / (3 * c ** 4 / (4 * math.pi * Gn * l * l)) for l in (.667e-9, 10.607e-6)]
    show('e15', ['%.1e' % x for x in r], ['%.0e' % x for x in q])
    return r[0] < 1e-5 and r[1] > 1e-2 and 1e-72 < q[0] < 1e-71 and 1e-64 < q[1] < 1e-63
def e16():
    "the size of space as a field: tie just 3/14, sign minus; but with its push on itself a small swing has +8, " \
        "not -12: energy 8, leak -1"
    # g = f^(2/3) h in eight: R-law = f^2 R(h) + (14/3)(grad f)^2; check on h flat, f = a wave in one way: law of R by
    # hand
    xi = Fr(1) / Fr(14, 3); p = Fr(8, 3) if not bad('e16') else Fr(2); push = -12 + 12 * (p - 1)
    E8 = [e for e in range(1, 12) if e * (e - 7) == push]
    leak = 3 - 3 * (Fr(7, 3) - 1)
    # R[f^(2/3) flat] f^(8/3) = -(14/3) f f'' : tried at f = 1/(1+z)^3, where it has to be -56 with L = 1
    z = Fr(2, 5); f = (1 + z) ** -3; f2 = 12 * (1 + z) ** -5; R = -Fr(14, 3) * f2 / (1 + z) ** -5
    show('e16', xi, push, E8, leak, R); return xi == Fr(3, 14) and push == 8 and E8 == [8] and leak == -1 and R == -56
def corr(n, N, ks):
    M = 1 << 15; p = 2 * np.pi * np.arange(M) / M; a = np.r_[np.arange(N), np.arange(N) + N + n - 1]
    d = np.abs(a[:, None] - a[None]); r = []
    def S(x, y):
        v = np.sqrt(np.maximum(np.linalg.eigvals(x @ y).real, .25)); v = v[v > .5 + 1e-10]
        return float(((v + .5) * np.log(v + .5) - (v - .5) * np.log(v - .5)).sum())
    for k in ks:
        o = np.sqrt((k / n) ** 2 + 4 * np.sin(p / 2) ** 2)
        x, y = np.fft.ifft(.5 / o).real[d], np.fft.ifft(.5 * o).real[d]
        r.append(2 * S(x[:N, :N], y[:N, :N]) - S(x, y))
    return np.array(r)
def e17():
    "what the two sides of a gap g have in common of it, in nats: 0.0049/g^2 in four (as in print), 0.0013/g^3 " \
        "in five, 6e-5/g^6 in eight"
    ks = np.linspace(0, 8, 17)[1:]; h = .5; res = []; ns = (14, 20, 30)
    def simp(y): y = np.r_[0, y]; return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())
    for n in ns:
        f = corr(n, 5 * n, ks)
        res.append([simp(ks * f) / (2 * np.pi), simp(ks ** 2 * f) / (2 * np.pi ** 2), simp(ks ** 5 * f) / (64 * np.pi
            ** 3)])
    k = np.linalg.solve(np.array([[1, 1 / n, 1 / n ** 2] for n in ns]), np.array(res))[0]
    if bad('e17'): k = k * 2
    show('e17', ['%.3g' % x for x in k])
    return abs(k[0] - .0049) < 1e-4 and abs(k[1] - 1.33e-3) < 3e-5 and abs(k[2] - 6.4e-5) < 5e-6
def e18():
    "no echo behind a flash in the empty bent bulk: one tie does it in four directions (1/6), three in eight " \
        "(3/14, 5/28, 3/28)"
    def ties(D):                                      
        # the echo at the flash's own edge: product of nu^2 - (k + 1/2)^2, k < D/2 - 1
        r = []
        for k in range(D // 2 - (1 if not bad('e18') else 2)):
            r.append(((Fr(D - 1, 2)) ** 2 - Fr(2 * k + 1, 2) ** 2) / (D * (D - 1)))
        return r
    show('e18', ties(4), ties(8)); return ties(4) == [Fr(1, 6)] and ties(8) == [Fr(3, 14), Fr(5, 28), Fr(3, 28)]
def e19():
    "such a field, tied to nothing else, pulls between two kilograms a millimetre apart: under 1e-100 of their " \
        "gravity (estimate)"
    r = []
    for l, a in ((.667e-9, 8.6e-27), (10.607e-6, 8.6e-25)):
        V = 2 / 15 * a ** 3 * l; lam = 3 / 14 * (2 / 6) * 8 * math.pi * 6.674e-11 / 2.998e8 ** 2 * V; d = 1e-3
        r.append(3.16e-26 * lam ** 2 / d ** 11 / (6.674e-11 / d))
    if bad('e19'): r = [1.]
    show('e19', ['%.0e' % x for x in r]); return max(r) < 1e-100
def e20():
    "one hand of eight, real numbers, by how many of the eight count as time: 8 16 16 16 8 16 16 16 8; an arrow " \
        "always has 8"
    r = [{0: 8, 4: 8}.get((8 - 2 * t) % 8, 16) if (8 - 2 * t) % 8 != 4 else 16 for t in range(9)]
    # tried on tables: one time: the hands' sign (product of eight) squares to -1, so a hand needs i; none or four: +1
    q = [(-1) ** (8 * 7 // 2 + t) for t in range(9)]
    if bad('e20'): q[1] = 1
    show('e20', r, q); return r == [8, 16, 16, 16, 8, 16, 16, 16, 8] and q[1] == q[3] == -1 and q[0] == q[4] == 1
def e21():
    "one family of 16: which of the twelve known moves can sit in a 36 that acts on all of it? colour's 8 and " \
        "charge, no more"
    F = [(3, 2, Fr(1, 6), 1), (3, 1, Fr(-2, 3), -1), (3, 1, Fr(1, 3), -1), (1, 2, Fr(-1, 2), 1), (1, 1, Fr(1), 0), (1,
        1, Fr(0), 0)]
    def wts(a, b):                                    
        # a T3 + b Y: a move of such a 36 has as many +x as -x, colour by colour
        L = defaultdict(int)
        for c, n, y, k in F:
            for t in ((Fr(1, 2), -Fr(1, 2)) if n == 2 else (0,)): L[k if c == 3 else 0, a * t + b * y] += 1
        return all(L[-k, -x] == v for (k, x), v in list(L.items()))
    ok = [(a, b) for a in range(0, 4) for b in range(0, 4) if (a, b) != (0, 0) and wts(a, b)]
    show('e21', ok); return ok == ([(1, 1), (2, 2), (3, 3)] if not bad('e21') else [(1, 0)])
def e22():
    "a push stretches all 32 letters, but 8 of two bodies' 32 numbers; two bodies' tables never turn over by a " \
        "whole round"
    L = np.zeros((8, 8)); L[0, 1] = L[1, 0] = 1; two = np.kron(np.eye(4), L); a = np.linalg.matrix_rank(two)
    b = np.linalg.matrix_rank(MV[1, 2])
    c = MV[2, 3]; full = math.cos(math.pi) * one + math.sin(math.pi) * c; ok = np.allclose(full, -one)
    if bad('e22'): b = a
    show('e22', a, b); return a == 8 and b == 32 and ok
def e23():
    "a body that tumbles: (36 - 4)/2 = 16 = 7 + 9; a thing of weight and three like turnings 13; the least kind 7"
    r = [(36 - x) // 2 for x in (4, 1 + 9, 1 + 21 if not bad('e23') else 9)]; show('e23', r); return r == [16, 13, 7]
def e24():
    "held at the walls' crossing (five, 3/16) and pulling as hard as gravity, it would add l/(pi r): 3.4e-3 at " \
        "1 mm for the largest l; limit 4.5e-4"
    lim = 4.5e-4 if not bad('e24') else 4.5e-2; r = [l / (math.pi * 1e-3) for l in (.667e-9, 10.607e-6)]
    show('e24', ['%.1e' % x for x in r], 'strength allowed at the largest l: %.2f' % (lim / r[1]), 'free below l = '
        '%.1e m' % (lim * math.pi * 1e-3)); return r[0] < lim < r[1]
def e25():
    "both 36s act on the one thing: what leaves the walls' three turns and the three partners alone is all " \
        "tables of 8, and keeps 36 moves"
    six = [MV[6, 7], MV[7, 8], qi, qj] if not bad('e25') else [MV[6, 7], MV[7, 8], qi]
    c = ker([(m, -m) for m in six])                          # tables that commute with the six
    d = 0; A = np.zeros((1024, 1024)); T = np.arange(1024).reshape(32, 32).T.reshape(-1)
    for m in six: B = (np.kron(one, m) - np.kron(m.T, one)).astype(float); A += B.T @ B
    F = np.kron(one, W).astype(float); B = F - F[T]             # W x symmetric: x is a move
    A += B.T @ B; d = int((np.linalg.eigvalsh(A) < 1e-7).sum()); show('e25', c, d); return c == 64 and d == 36
CH = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19, e20, e21, e22, e23, e24, e25]

def words():
    here = os.path.dirname(os.path.abspath(__file__))
    t = open(os.path.join(here, '..', 'CHECK16-906.md'), encoding='utf8').read(); n = b = 0
    fold = {'DEFINE16-906.md': 'define', 'IDENTIFY16-906.md': 'identify', 'PRINT16-906.md': 'print'}
    for f, row in re.findall(r'^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', t, re.M):
        for p in (os.path.join(here, '..', fold[f], f), os.path.join(here, '..', f), os.path.join(here, f)):
            if os.path.exists(p): break
        org = open(p, encoding='utf8').read()
        for old, new in re.findall(r'«([^»]*)» → «([^»]*)»', row):
            n += 1; k = org.count(old.replace('¦', '|'))
            # in the record they are worked in: gone, or standing once
            if k > 1 or old == new: b += 1; print('  ', f, k, old[:80])
    print('words: %d old ones, %d wrong' % (n, b)); return b == 0 and n > 0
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
    good = 0
    for f in CH:
        try: r = bool(f())
        except Exception as x: r = False; OUT[f.__name__] = 'error ' + repr(x)
        good += r; print('ok  ' if r else 'FAIL', f.__name__, f.__doc__, '\n        ', OUT.get(f.__name__, ''))
    print('%d of %d' % (good, len(CH))); sys.exit(0 if good == len(CH) else 1)
