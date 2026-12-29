#!/usr/bin/env python3
"""check_bulk16_908.py: the second reader's own code on BULK16-908.md (item 908, check16b).
Sums are whole numbers modulo the prime 268435399 (ranks, squares), whole numbers, fractions, or, where said, computed.
  --selftest   every check, one line each        --mutants   every check with one thing broken: it has to fail
  --words      tries the word changes of CHECK-BULK16-908.md on the page (each old text once)
q1 to q15 were written before the page's script was opened; q16 on after it."""
import itertools, math, os, sys, time
from fractions import Fraction as F
import numpy as np

p = 268435399                       # the largest prime under 2^28: a sum of 32 products fits in 64 bits
rng = np.random.default_rng(908)
ETA = [-1, -1] + [1] * 7
et = np.array(ETA, dtype=np.int64)
I32 = np.eye(32, dtype=np.int64)
_b = [np.eye(2, dtype=int), np.array([[0, 1], [1, 0]]), np.array([[1, 0], [0, -1]]), np.array([[0, 1], [-1, 0]])]

def _kron(w):
    M = np.array([[1]])
    for k in w:
        M = np.kron(M, _b[k])
    return M.astype(np.int64)

def _anti(a, b): return sum(1 for x, y in zip(a, b) if x and y and x != y) % 2
def _neg(a): return sum(1 for x in a if x == 3) % 2

def _find(ch, n, q, start, S):
    if n == 2 and q == 7:
        return ch
    for k in range(start, len(S)):
        a = S[k]
        if (_neg(a) and n == 2) or (not _neg(a) and q == 7):
            continue
        if all(_anti(a, b) for b in ch):
            r = _find(ch + [a], n + _neg(a), q + 1 - _neg(a), k + 1, S)
            if r:
                return r
    return None

_S = list(itertools.product(range(4), repeat=5))
_nine = sorted(_find([], 0, 0, 1, _S), key=lambda a: -_neg(a))
G = [_kron(a) for a in _nine]                                   # nine tables, two square to -1, seven to +1
J = [_kron(a) for a in _S if any(a) and all(not _anti(a, b) for b in _nine)]      # the partners
W = G[0] @ G[1]                                                 # the pairing: place with push

# ---- sums modulo p
def mod(A): return np.asarray(A, dtype=np.int64) % p
def mul(*Ms):
    R = mod(Ms[0])
    for M in Ms[1:]:
        R = (R @ mod(M)) % p
    return R
def inv(a): return pow(int(a) % p, p - 2, p)
def dot(a, b, m=et): return int((mod(a) * m % p * mod(b) % p).sum() % p)
def reduce(A):
    A = mod(np.array(A, dtype=np.int64)).copy(); r = 0; piv = []
    for c in range(A.shape[1]):
        if r == A.shape[0]:
            break
        k = np.nonzero(A[r:, c])[0]
        if len(k) == 0:
            continue
        k = k[0] + r
        A[[r, k]] = A[[k, r]]
        A[r] = A[r] * inv(A[r, c]) % p
        o = A[:, c].copy(); o[r] = 0
        A = (A - o[:, None] * A[r][None, :] % p) % p
        piv.append(c); r += 1
    return A, piv
def rank(A): return len(reduce(A)[1])
def null(A):
    A, piv = reduce(A); n = A.shape[1]
    free = [c for c in range(n) if c not in piv]
    B = np.zeros((len(free), n), dtype=np.int64)
    for i, c in enumerate(free):
        B[i, c] = 1
        for j, q in enumerate(piv):
            B[i, q] = -A[j, c]
    return B % p
def rnd(n=9): return rng.integers(1, p, n)
def pick(B): return sum(int(c) * b % p for c, b in zip(rnd(len(B)), B)) % p
def moved(*xs):
    """the same random move of the empty bulk (four mirrors) done to every arrow given"""
    vs = [rnd() for _ in range(4)]; out = []
    for x in xs:
        x = mod(x)
        for v in vs:
            x = (x - 2 * dot(v, x) % p * inv(dot(v, v)) % p * v) % p
        out.append(x)
    return out
E = np.eye(9, dtype=np.int64)
def sl(v): return sum(int(v[a]) * G[a] for a in range(9)) % p
def P(y, j=0): return mul(J[j], sl(y))                           # the parting that a spot y makes
def common(A, B): return 32 - rank(np.vstack([A - I32, B - I32]))
def quad(z, T): return int((z * (mul(T) @ z % p) % p).sum() % p)
def marks(z): return [quad(z, W @ j) for j in J]
def amounts(z):
    R = np.zeros((9, 9), dtype=np.int64); q = inv(4)
    for a, b in itertools.combinations(range(9), 2):
        v = -q * quad(z, W @ G[a] @ G[b]) % p
        R[a, b] = v; R[b, a] = -v % p
    return R
def orbit(z): return rank(np.array([mul(G[a], G[b]) @ z % p for a, b in itertools.combinations(range(9), 2)]))

# ---- 1. the alphabet
def q1(bad=False):
    "nine tables, 3 partners; 528 = 36 + 84 + 3 (1 + 9 + 126); a spot parts the 32 into 16 + 16, a pairing's two halves"
    sym = lambda T: (T == T.T).all()
    def pr(c):
        T = I32
        for a in c: T = T @ G[a]
        return T
    n = {k: sum(1 for c in itertools.combinations(range(9), k) if sym(W @ pr(c))) for k in range(5)}
    nj = {k: sum(1 for c in itertools.combinations(range(9), k) for j in J if sym(W @ j @ pr(c))) for k in range(5)}
    y, = moved(E[0]); Q = P(y) if not bad else mul(J[0], sl(moved(E[2])[0]))
    return (len(J) == 3 and n == {0: 0, 1: 0, 2: 36, 3: 84, 4: 0} and nj == {0: 3, 1: 27, 2: 0, 3: 0, 4: 378}
            and (mul(Q, Q) == I32).all() and ((mul(Q.T, W, Q) + W) % p == 0).all() and rank(Q - I32) == 16)

def q2(bad=False):
    "28 of the 36 keep a spot's halves; ways off a parting: 8 by the 36, 64 by the 120, 272 by the 528"
    Q = J[0] @ G[0]
    com = lambda T: (T @ Q == Q @ T).all()
    two = [G[a] @ G[b] for a, b in itertools.combinations(range(9), 2)]
    three = [G[a] @ G[b] @ G[c] for a, b, c in itertools.combinations(range(9), 3)]
    k2 = sum(map(com, two)); k3 = sum(map(com, three))
    inner = [j @ T for j in J for T in [I32] + G + [G[a] @ G[b] @ G[c] @ G[d]
             for a, b, c, d in itertools.combinations(range(9), 4)]]
    k4 = sum(map(com, inner))
    return (k2, 36 - k2, 120 - k2 - k3, 528 - k2 - k3 - k4) == (28, 8, 64, 272 if not bad else 256)

def q3(bad=False):
    "tr(P P')/32 = -y.y'; same hand in common: 8 letters if light joins the two spots, else none; the length is in y.y'"
    a, b = moved(E[0], E[0] + 5 * (E[1] + E[2])); c, = moved(E[0])
    if bad: b = moved(E[0])[0]
    tr = int(np.trace(mul(P(a), P(c))) % p) == -32 * dot(a, c) % p
    return tr and dot(a - b, a - b) == 0 and common(P(a), P(b)) == 8 and common(P(a), P(c)) == 0

def q4(bad=False):
    "ONE partner has to be singled out for all spots: with unlike partners light-joined spots have no letter in " \
    "common," \
    " spots a quarter round apart (y.y' = 0) have eight; partners at an angle: just if -y.y' is its cosine"
    a, b, q = moved(E[0], E[0] + 5 * (E[1] + E[2]), E[1])
    k = 0 if bad else 1
    c, s = 3 * inv(5) % p, 4 * inv(5) % p            # a partner turned by the angle whose cosine is 3/5
    u, v = moved(E[0], (c * E[0] + s * E[1]) % p); T = mul((c * J[0] + s * J[k]) % p, sl(v)) if k else P(v)
    return (common(P(a, 0), P(b, k)) == 0 and common(P(a, 0), P(q, k)) == 8 and common(P(a), P(q)) == 0
            and (-dot(u, v)) % p == c and common(P(u), T) == 8)

def q5(bad=False):
    "the one hand of y and the OTHER hand of y' have eight in common if light joins y' to the far end -y"
    a, b = moved(E[0], -E[0] - 5 * (E[1] + E[2]))
    if bad: b = (-b) % p
    return common(P(a), (-P(b)) % p) == 8 and common(P(a), P(b)) == 0

def q6(bad=False):
    "the bulk's edge: a spot there is 16 letters with no partner needed, 8 in common if light joins two, else none"
    a, b = moved(E[0] + E[2], E[0] + E[2] + E[1] + E[3]); c, = moved(E[0] + E[2])
    if bad: b = c
    k = lambda u, v: 32 - rank(np.vstack([sl(u), sl(v)]))
    return 32 - rank(sl(a)) == 16 and k(a, b) == 8 and k(a, c) == 0

def _letter_on(y): return pick(null(P(y) - I32))

def q7(bad=False):
    "EIGHT conditions tie a letter to some spot: such letters fill 24 of 32 numbers, a ray's letters 21; most " \
        "sit on none"
    y, y2 = moved(E[0], E[0] + E[1] + E[2]); B = null(P(y) - I32); z = pick(B)
    perp = null((y * et % p)[None, :])
    on = rank(np.vstack([B] + [(mul(J[0], sl(d)) @ z % p)[None, :] for d in perp]))
    zl = pick(null(np.vstack([P(y) - I32, P(y2) - I32])))
    free = rnd(32)
    if bad: free = z
    def sits(z):                                     # is there a y at all with J y.G z = z ? (nine unknowns)
        C = np.array([mul(J[0], G[a]) @ z % p for a in range(9)])
        return rank(C) == rank(np.vstack([C, z]))
    return on == 24 and orbit(zl) == 21 and marks(zl) == [0, 0, 0] and sits(z) and sits(zl) and not sits(free)

def q8(bad=False):
    "partners' marks nought ISN'T enough for a light ray: such letters fill 29, the 36 amounts then have rank 6 (a" \
    " weightless thing with own turning) and no spot holds them; on a ray rank 2, on no condition rank 8"
    A = G[0] @ G[2] @ G[3]                           # squares to 1, turns the pairing over, leaves the partners alone
    z = pick(null(A - I32))
    X = sum(int(c) * (G[a] @ G[b]) for c, (a, b) in zip(rnd(36), itertools.combinations(range(9), 2))) % p
    X = (X + sum(int(c) * (G[a] @ G[b] @ G[d]) for c, (a, b, d) in zip(rnd(84), itertools.combinations(range(9),
        3)))) % p
    R = np.hstack([(I32 - X) % p, ((I32 + X) @ z % p)[:, None]])     
        # one of the 120's moves done to it: any such letter
    z = reduce(R)[0][:, 32]
    if bad: z = _letter_on(moved(E[0])[0])
    C = [np.array([mul(j, G[a]) @ z % p for a in range(9)]) for j in J]
    alone = all(rank(c) < rank(np.vstack([c, z])) for c in C)
    grads = rank(np.array([(W @ j) @ z % p for j in J]))
    return marks(z) == [0, 0, 0] and grads == 3 and rank(amounts(z)) == 6 and alone and rank(amounts(rnd(32))) == 8

def q9(bad=False):
    "a letter on y: the 36 amounts are y x p and no more, 16 p^2 = -(S2^2 + S3^2); y x mark, and p, are its squares"
    y, = moved(E[0]); z = _letter_on(y); M = amounts(z); yl = y * et % p
    q = M @ y % p; S = marks(z)
    wedge = (np.outer(yl, q) - np.outer(q, yl)) % p
    v = [np.array([quad(z, W @ j @ G[a]) for a in range(9)]) for j in J]
    k = 16 if not bad else 4
    return ((wedge == M).all() and S[0] == 0 and (k * dot(q, q) + S[1] ** 2 + S[2] ** 2) % p == 0
            and rank([v[0], q]) == 1 and rank([v[1], yl]) == 1 and rank([v[2], yl]) == 1)

def q10(bad=False):
    "a sheet parts the letters into 8 + 8 pairs; a whole round of the clock turns every letter's sign, half a round " \
    "trades" \
    " the hands only of spots on the clock's own middle line"
    n, = moved(E[4]); N = sl(n)
    halves = rank(N - I32) == 16 and ((mul(N.T, W, N) - W) % p == 0).all()
    h = W                                            # exp(pi/2 G1 G2) = G1 G2, half a round
    mid = (mul(h, P(E[0]), -h) == (-P(E[0])) % p).all()
    y, = moved(E[0]) if not bad else (E[0],)
    off = (mul(h, P(y), -h) == (-P(y)) % p).all()
    return halves and (h @ h == -I32).all() and mid and not off

# ---- 638: ten flat numbers. Axes 0..8 are the nine tables, axis 9 is the partner J[0]
e10 = np.array(ETA + [1], dtype=np.int64)
def sl10(q): return (sum(int(q[a]) * G[a] for a in range(9)) + int(q[9]) * J[0]) % p
def ker10(*qs): return 32 - rank(np.vstack([sl10(q) for q in qs]))
def arrow(x):
    "x: eight flat numbers, x[0] the clock; the null arrow of ten"
    x = [int(a) % p for a in x]; s = (-x[0] ** 2 + sum(a * a for a in x[1:])) % p; h = inv(2)
    return np.array([x[0], (1 + s) * h % p] + x[1:] + [(1 - s) * h % p], dtype=np.int64)
FAR = np.array([0, -1] + [0] * 7 + [1], dtype=np.int64)          # the far end: FAR . arrow = 1
def room(sg, k):
    "the fixed arrow of a room: signs of z, w1, w2, w3 (axes 5 to 8), slopes k"
    v = FAR.copy()
    for i in range(4): v[5 + i] = sg[i] * k[i]
    return v % p
K = [3, 7, 7, 7]
def d10(a, b): return dot(a, b, e10)

def q11(bad=False):
    "638: the size is 1/(I.Q) in each of sixteen rooms, I.I = the sum of the slopes' squares = 1/L^2, one size " \
        "on a sheet"
    ok = True
    for sg in itertools.product([1, -1], repeat=4):
        I = room(sg, K); x = [int(a) for a in rng.integers(1, 1000, 8)]
        for i in range(4): x[4 + i] *= sg[i]
        om = 1 + sum(k * abs(a) for k, a in zip(K, x[4:]))
        ok &= d10(I, arrow(x)) == om % p and d10(I, I) == sum(k * k for k in K) % p and d10(arrow(x), arrow(x)) == 0
        x[5] = 0 if not bad else x[5]
        t = list(sg); t[1] = -t[1]
        ok &= d10(room(sg, K), arrow(x)) == d10(room(t, K), arrow(x))
    return bool(ok)

def q12(bad=False):
    "moves that keep light's cones 45, one room's arrow 36, then with the walls one by one 28, 21, 15, with our plane 10"
    pairs = list(itertools.combinations(range(10), 2))
    def left(arrows):
        rows = []
        for v in arrows:
            for c in range(10):
                row = [0] * 45
                for n, (a, b) in enumerate(pairs):
                    if c == a: row[n] = int(e10[b] * v[b])
                    if c == b: row[n] = -int(e10[a] * v[a])
                rows.append(row)
        return 45 - (rank(rows) if rows else 0)
    def only(axes):                                  # walls along the axes named, no slope along the others
        return [room(s, [K[i] if i in axes else 0 for i in range(4)]) for s in itertools.product([1, -1], repeat=4)]
    got = [left([]), left([room((1, 1, 1, 1), K)]), left(only([1])), left(only([1, 2])), left(only([1, 2, 3])),
           left(only([0, 1, 2, 3]))]
    return got == [45, 36, 28, 21, 15, 10 if not bad else 9]

def q13(bad=False):
    "638: light's rule holds from room to room (letters hang on the null arrow alone), and a ray keeps its eight " \
    "letters" \
    " through all four sheets"
    x = rng.integers(-999, 999, 8); n = np.array([10, 0, 0, 0, 1, 3, 3, 9])            # -100 + 1 + 9 + 9 + 81 = 0
    x[4:] = [-10, -60, -90, -360]                    # the four sheets are met at t = 10, 20, 30, 40
    pts = [arrow(x + t * n) for t in (5, 15, 25, 35, 45)]
    if bad: pts[2] = arrow(x + 1)
    apart = arrow(x + np.array([1, 5, 0, 0, 0, 0, 0, 0]))
    return ker10(pts[0]) == 16 and ker10(*pts) == 8 and ker10(pts[0], apart) == 0

def second(I, Q): return (2 * d10(I, Q) * I - d10(I, I) * Q) % p      # the arrow of the other hand, up to size

def q14(bad=False):
    "the other hand: from the size; across a sheet none in common; in a FLAT bulk (no slope) it is one and the same " \
    "for" \
    " all spots; the bend makes it each spot's own"
    x = [int(a) for a in rng.integers(1, 999, 8)]; y = [int(a) for a in rng.integers(1, 999, 8)]
    I = room((1, 1, 1, 1), K); a, b = second(I, arrow(x)), second(I, arrow(y))
    own = d10(a, a) == 0 and ker10(a) == 16 and ker10(a, arrow(x)) == 0 and rank([a, b]) == 2
    f1, f2 = second(FAR if not bad else I, arrow(x)), second(FAR if not bad else I, arrow(y))
    x[5] = 0; I2 = room((1, -1, 1, 1), K)
    across = ker10(second(I, arrow(x)), second(I2, arrow(x))) == 0
    return own and across and rank([f1, f2]) == 1 and ker10(f1) == 16

def q15(bad=False):
    "by 638's clock a set's energy is sixteen like squares of letters that leave one another alone: open " \
        "downward, never 0"
    Nn = G[1] + G[2]                                 # a null way N; G[0] the clock's own way
    H = W @ G[0] @ Nn if not bad else W @ G[0] @ G[1]
    H = -(H + H.T)
    ev = np.linalg.eigvalsh(H.astype(float)); ev = ev if ev.sum() > 0 else -ev
    n0 = int((abs(ev) < 1e-9).sum()); npos = int((ev > 1e-9).sum())
    com = (Nn @ np.linalg.inv(W).round().astype(int) @ Nn.T == 0).all()
    return n0 == 16 and npos == 16 and np.ptp(ev[ev > 1e-9]) < 1e-9 and bool(com)

# ---- 2. sharing fully.  A set and its run-back twin: the whole is a function f(z) of the 32 letters, a move only
# moves z
def tr2(T): return int(np.trace(T @ T))
OPEN = [G[a] @ G[i] for a in (0, 1) for i in range(2, 9)]
SHUT = [G[0] @ G[1]] + [G[i] @ G[j] for i, j in itertools.combinations(range(2, 9), 2)]

def q16(bad=False):
    "the tightest pair-state, squeezed as hard as you like: all 22 shut totals nought, but EACH of the 14 open " \
    "totals keeps" \
    " a spread of 2 (square 4), at every squeezing; it never falls"
    # f = exp(-z.z/2s): a total X = half a table T: X f = -(z.Tz)/(2s) f; mean of (z.Tz)^2 is 2 tr(T^2) (s/2)^2 for
    # even T
    sq = []
    for s in (F(1, 1000), F(1), F(10 ** 6)):
        for T in OPEN:
            assert (T == T.T).all()
            sq.append(2 * tr2(T) * (s / 2) ** 2 / (2 * s) ** 2)
    shut = all((T == -T.T).all() for T in SHUT)
    return shut and len(OPEN) == 14 and len(SHUT) == 22 and set(sq) == {F(4) if not bad else F(0)}

def q17(bad=False):
    "for EVERY true state of n sets and their n run-back twins the 14 open totals' squares add up to 18 at least"
    # by hand: q_i = z.X_i z / z.z ; sum_i X_i q_i = 14 (1/2) - 2 Q ; Q = sum q_i^2 <= 1/2 ; so ||X f||^2 >=
    # (7-2Q)^2/(4Q)
    unit = all((T @ T == I32).all() for T in OPEN)
    same = all((OPEN[i] @ OPEN[j] + OPEN[j] @ OPEN[i] == 0).all() for i, j in itertools.combinations(range(7), 2))
    same &= all((OPEN[7 + i] @ OPEN[7 + j] + OPEN[7 + j] @ OPEN[7 + i] == 0).all()
                for i, j in itertools.combinations(range(7), 2))
    Q = F(1, 4) + F(1, 4)                            # seven that anticommute: their arrow is no longer than 1/2, twice
    low = (7 - 2 * Q) ** 2 / (4 * Q)
    tops = 0.0
    for _ in range(4000):
        z = rng.normal(size=32); z /= math.sqrt(z @ z)
        tops = max(tops, sum((z @ T @ z / 2) ** 2 for T in OPEN))
    # tried on uneven bells f = exp(-z.Az/2): sum over i of 2 tr(BCBC), B = the even part of A X_i, C = A^-1/2
    worst = 1e9
    for k in range(30):
        R = rng.normal(size=(32, 32)) * (0.05 + 0.3 * (k % 5)); A = R @ R.T + np.eye(32); C = np.linalg.inv(A) / 2; t = 0
        for T in OPEN:
            B = A @ T / 2; B = (B + B.T) / 2; t += 2 * np.trace(B @ C @ B @ C)
        worst = min(worst, t)
    return unit and same and low == (18 if not bad else 0) and tops <= 0.5 and worst >= 18

def q18(bad=False):
    "and for every round state (alike all round the 32) at least 896/17 = 52.7, where the squeezed one has 56 (Hardy)"
    qbar = sum(F(2 * tr2(T), 4 * 32 * 34) for T in OPEN)           # mean of q_i^2 over all ways of 32
    return qbar * 16 ** 2 == (F(896, 17) if not bad else F(56)) and 14 * 4 == 56

def q19(bad=False):
    "one pair in full: the totals ask that every rung weighs the same as the next, one state, whose weight then grows" \
    " with every rung added; cut it off anywhere and the last total isn't nought: no true state"
    def sols(n, cut):                                # rows: c(k) - c(k-1), k = 1 .. n-1, and at a cut the last - c(n-1)
        R = [[int(j == k) - int(j == k - 1) for j in range(n)] for k in range(1, n + (1 if cut else 0))]
        return n - rank(R)
    return all(sols(n, False) == 1 and sols(n, not bad) == 0 for n in (3, 10, 40))

def q20(bad=False):
    "an address g on the one part: totals that don't keep g are then NOT nought: 14 for a plain push, 8 for a half " \
    "round" \
    " in four planes; so with all 36 ties in force there is one address, up to marks"
    c, s = F(5, 3), F(4, 3)                          # a push: exp(half G1 G3) with cosh 5/3
    g = [[c * int(I32[i, j]) + s * int((G[0] @ G[2])[i, j]) for j in range(32)] for i in range(32)]
    gi = [[c * int(I32[i, j]) - s * int((G[0] @ G[2])[i, j]) for j in range(32)] for i in range(32)]
    ga = np.array([[int(3 * x) for x in r] for r in g]); gb = np.array([[int(3 * x) for x in r] for r in gi])
    if bad: ga = gb = 3 * I32
    still = sum(1 for a, b in itertools.combinations(range(9), 2) if (ga @ G[a] @ G[b] @ gb == 9 * G[a] @ G[b]).all())
    four = G[0] @ G[1] @ G[2] @ G[3] @ G[4] @ G[5] @ G[6] @ G[7]
    keep = sum(1 for a, b in itertools.combinations(range(9), 2) if (four @ G[a] @ G[b] == G[a] @ G[b] @ four).all())
    return bool((ga @ gb == 9 * I32).all()) and 36 - still == 14 and 36 - keep == 8

def q21(bad=False):
    "turns alone DO give true states and finite amounts: a whole without own turning: a part of kind d shares log2 " \
    "d at" \
    " least: 1 bit for half a turn in our sky, 2.81 (arrow) and 3 (half a turn) in seven ways"
    def singlet(gens):                               # states of kind x kind* that every turn leaves alone
        n = len(gens[0]); one = np.eye(n)
        A = np.vstack([np.kron(g, one) + np.kron(one, np.conj(g)) for g in gens])
        u, w, v = np.linalg.svd(A); k = int((w < 1e-9).sum()) + max(0, n * n - len(w))
        psi = v[-1].reshape(n, n); lam = np.linalg.svd(psi)[1] ** 2; lam = lam[lam > 1e-12]
        return k, float(-(lam * np.log2(lam)).sum())
    s = [np.array([[0, 1], [1, 0]]) * .5j, np.array([[0, -1j], [1j, 0]]) * .5j, np.array([[1, 0], [0, -1]]) * .5j]
    arrow7 = []
    for i, j in itertools.combinations(range(7), 2):
        g = np.zeros((7, 7)); g[i, j] = 1; g[j, i] = -1; arrow7.append(g)
    a, b = singlet(s), singlet(arrow7 if not bad else arrow7[:3])
    return a[0] == 1 and abs(a[1] - 1) < 1e-9 and b[0] == 1 and abs(b[1] - math.log2(7)) < 1e-9

# ---- 3. what falls
HALVES = list(itertools.product((1, -1), repeat=3))              # twice the half-turn's marks
ARROWS = [(0, 0, 0)] + [tuple(2 * s if i == k else 0 for i in range(3)) for k in range(3) for s in (1, -1)]
def pmul(A, B, top):
    R = {}
    for (n, w), c in A.items():
        for (k, v), d in B.items():
            if n + k <= top:
                key = (n + k, tuple(x + y for x, y in zip(w, v))); R[key] = R.get(key, 0) + c * d
    return {k: v for k, v in R.items() if v}
def weyl7():
    R = {(0, (0, 0, 0)): 1}
    pos = [(2, 0, 0), (0, 2, 0), (0, 0, 2)] + [t for i, j in ((0, 1), (0, 2), (1, 2)) for t in
           (tuple(2 if k in (i, j) else 0 for k in range(3)), tuple(2 if k == i else -2 if k == j else 0 for k in
               range(3)))]
    for r in pos:
        R = pmul(R, {(0, (0, 0, 0)): 1, (0, tuple(-x for x in r)): -1}, 0)
    return R
def kinds(char, top):
    "own turnings (twice the marks) and how many, level by level"
    R = pmul(char, weyl7(), top)
    return {k: v for k, v in R.items() if k[1][0] >= k[1][1] >= k[1][2] >= 0}
def sets(n, top):
    ch = {(0, (0, 0, 0)): 1}
    for a in HALVES:
        for _ in range(2 * n):
            ch = pmul(ch, {(k, tuple(k * x for x in a)): 1 for k in range(top + 1)}, top)
    return ch

def q22(bad=False):
    "two and three sets: new kinds [1,0,0] 5 and 14 at 4n + 1, [2,0,0] 15 and 105 at 4n + 2; none lower; from 8 and 12"
    want = {2: (5, 15), 3: (14, 105)}; ok = True
    for n in (2, 3):
        ch = sets(n, 4)
        for v in ARROWS: ch = pmul(ch, {(0, (0, 0, 0)): 1, (2, v): -1}, 4)      # take off what the moves make
        k = kinds(ch, 4)
        light = {l: c for (l, w), c in k.items() if w == (2, 0, 0)}
        grav = {l: c for (l, w), c in k.items() if w == (4, 0, 0)}
        ok &= light.get(2, 0) == want[n][0] and grav == {4: want[n][1] + (1 if bad else 0)} and min(light) == 2
    one = kinds(sets(1, 4), 4)
    lone = pmul(sets(1, 4), {(0, (0, 0, 0)): 1}, 4)
    for v in ARROWS: lone = pmul(lone, {(0, (0, 0, 0)): 1, (2, v): -1}, 4)
    first = kinds(lone, 2)
    return ok and first.get((2, (2, 0, 0)), 0) == 0

def q23(bad=False):
    "two edge quanta (2 1/2 each): one kind at 5, then [s,0,0] at s + 5; ONE sort of quantum gives even s only: " \
    "gravity's" \
    " wave, but light's only from two unlike sorts"
    top = 6; one = {(0, (0, 0, 0)): 1}
    geo = lambda v, step=1: {(k * step, tuple(k * step * x for x in v)): 1 for k in range(top // step + 1)}
    full = dict(one)
    for v in ARROWS: full = pmul(full, geo(v), top)
    rac = pmul(full, {(0, (0, 0, 0)): 1, (2, (0, 0, 0)): -1}, top)
    sq = pmul(rac, rac, top)
    dbl = {(2 * n, tuple(2 * x for x in w)): c for (n, w), c in rac.items() if 2 * n <= top}
    sym = {k: F(sq.get(k, 0) + dbl.get(k, 0), 2) for k in set(sq) | set(dbl)}
    def strip(ch):
        for v in ARROWS: ch = pmul(ch, {(0, (0, 0, 0)): 1, (1, v): -1}, top)
        return kinds(ch, top)
    # what is left: + [s,0,0] at s, and - [s-1,0,0] at s + 1 (the weightless kinds' missing part)
    def want(ss):
        R = {}
        for s in ss:
            R[(s, (2 * s, 0, 0))] = R.get((s, (2 * s, 0, 0)), 0) + 1
            if s > 0 and s + 1 <= top: R[(s + 1, (2 * s - 2, 0, 0))] = R.get((s + 1, (2 * s - 2, 0, 0)), 0) - 1
        return R
    return strip(sq) == want(range(top + 1)) and strip(sym) == want(range(0, top + 1, 2) if not bad else range(top + 1))

def q24(bad=False):
    "the size as a field: tie 3/14, push 5/3, a small unrest has E(E-7) = 8, so 8 or -1, not 4"
    D = 8; xi = F(D - 2, 4 * (D - 1)); R = -D * (D - 1); push = F(D + 2, D - 2)
    m2 = xi * R - push * xi * R if not bad else xi * R
    return xi == F(3, 14) and push == F(5, 3) and m2 == 8 and [e for e in range(-9, 12) if e * (e - (D - 1)) ==
        m2] == [-1, 8]

# ---- 4. gravity's bend, overlaps, counts
def q25(bad=False):
    "carried round a small face: a plane wave turns half of the letters; a hole all of them, but on a face " \
        "along light half"
    nul = (G[0] + G[2])                              # light's way; G[1] is no way of the bulk: eight ways are 0, 2..8
    wave = nul @ (3 * G[3] - 1 * G[4])               # the face (light's way, 3 G3 - G4), evenly stretched and squeezed
    n = 6; cr, ct, cs = F(n * (n - 1), 2), F(n - 1, 2), 1        # an even hole: (t r), (t or r, side), (side, side)
    hole = [G[0] @ G[2] * int(cr), G[0] @ G[3] * int(2 * ct), G[2] @ G[3] * int(2 * ct), G[3] @ G[4]]
    lightface = (G[0] + G[2]) @ G[3] * int(2 * ct)
    return rank(wave) == (16 if not bad else 32) and all(rank(h) == 32 for h in hole) and rank(lightface) == 16

def q26(bad=False):
    "two spots as states overlap as (2 sinh(d/2L))^-8"
    B = np.linalg.svd((J[0] @ G[0] - I32).astype(float))[2][16:].T
    val = []
    for d in (0.7, 1.9):
        g = math.cosh(d / 2) * I32 + math.sinh(d / 2) * (G[0] @ G[2]); C = g @ B
        val.append(abs(np.linalg.det(B.T @ W @ C)) ** -0.5 * (2 * math.sinh(d / 2)) ** (8 if not bad else 7))
    return abs(val[0] / val[1] - 1) < 1e-9

def q27(bad=False):
    "one set with at most a kilogram's energy: 830 and 937 bits at L = 5e-27 and 5e-25 m; the README would take " \
        "3e25 sets"
    out = []
    for L in (5e-27, 5e-25):
        n = 2 * 2.99792458e8 * L / 1.054571817e-34                # letters up; states up to there: C(n + 16, 16)
        out.append(16 * math.log2(n) - math.log2(math.factorial(16)))
    return round(out[0], -1) == 830 and abs(out[1] - 937) < 2 and round(2.5e28 / out[0] / 1e25) == (3 if not bad else 4)

CHECKS = [v for k, v in sorted(((k, v) for k, v in globals().items() if k[0] == 'q' and k[1:].isdigit()),
                               key=lambda t: int(t[0][1:]))]

def words():
    here = os.path.dirname(os.path.abspath(__file__))
    page = open(os.path.join(here, '..', 'BULK16-908.md'), encoding='utf8').read()
    mine = open(os.path.join(here, '..', 'CHECK-BULK16-908.md'), encoding='utf8').read()
    row = [l for l in mine.splitlines() if l.startswith('| **In `BULK16-908.md`:**')]
    assert len(row) == 1
    cell = row[0].split('|')[2]; n = bad = 0
    for part in cell.split('» · «'):
        old, new = part.strip().strip('«»').split('» → «')
        old, new = old.replace('¦', '|'), new.replace('¦', '|'); n += 1
        c = page.count(old)
        if c > 1 or old == new: bad += 1; print('  stands', c, 'times:', old[:80])      # worked in: gone, or once
    print(n, 'changes,', bad, 'wrong'); return page if not bad else None

if __name__ == '__main__':
    t0 = time.time()
    if '--words' in sys.argv:
        sys.exit(0 if words() else 1)
    if '--mutants' in sys.argv:
        r = []
        for q in CHECKS:
            try: r.append(not q(bad=True))
            except AssertionError: r.append(True)
            if not r[-1]: print('NOT CAUGHT', q.__name__)
        print(sum(r), 'of', len(r), 'broken copies caught, %.1f s' % (time.time() - t0)); sys.exit(0 if all(r) else 1)
    r = []
    for q in CHECKS:
        ok = bool(q()); r.append(ok); print('ok  ' if ok else 'FAIL', q.__name__, q.__doc__)
    print(sum(r), 'of', len(r), 'pass, %.1f s' % (time.time() - t0)); sys.exit(0 if all(r) else 1)
