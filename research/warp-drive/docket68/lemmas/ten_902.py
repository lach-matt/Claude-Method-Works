#!/usr/bin/env python3
"""ten_902.py: the sums behind TEN-902.md (own code; no outside data).
  python3 ten_902.py            prints the dictionary of the ten and the numbers of the page
  python3 ten_902.py --selftest checks them (t1 to t20)
  python3 ten_902.py --mutants  breaks each check once and asks that it fails
Whole numbers and fractions unless a check says 'float'.  A bulk of D directions is the sheet y.y = -1 in D + 1
numbers, two of them like time (index 0 and 1), the rest like space; the last one, n, is the way across the sheet.
G[A] are tables with G_A G_B + G_B G_A = 2 eta_AB; W = G_0 G_1 is the pairing of place with push on the letters.
"""
import sys, math, random, itertools
from fractions import Fraction as F
import numpy as np

BUG = None
def bug(n): return BUG == n
I2 = np.array([[1, 0], [0, 1]], dtype=np.int64); e2 = np.array([[0, 1], [-1, 0]]); a2 = np.array([[0, 1], [1, 0]])
d2 = np.array([[1, 0], [0, -1]])
def kr(*L):
    M = np.array([[1]], dtype=np.int64)
    for x in L: M = np.kron(M, x)
    return M
def eye(n): return np.eye(n, dtype=np.int64)
def obj(M): return np.array(M, dtype=object)

# ---- letters.  Four: x1 x2 p1 p2 (first factor place/push, second factor pair one / pair two).
G4 = [kr(a2, e2), kr(d2, e2), kr(I2, a2), kr(e2, e2), kr(I2, d2)]
G5 = [np.kron(x, a2) for x in G4[:4]] + [kr(I2, I2, d2)] + [np.kron(G4[4], a2)]
_g = [kr(a2, I2, I2), kr(d2, I2, I2), kr(e2, e2, a2), kr(e2, e2, d2)]; _w = _g[0] @ _g[1] @ _g[2] @ _g[3]
G8 = [np.kron(x, _w) for x in G4[:4]] + [np.kron(eye(4), x) for x in _g] + [np.kron(G4[4], _w)]
SETS = {4: G4, 5: G5, 8: G8}
def eta(G): return [-1, -1] + [1] * (len(G) - 2)
def prod(G, idx):
    P = eye(len(G[0]))
    for i in idx: P = P @ G[i]
    return P
def lam(G, k): return [prod(G, c) for c in itertools.combinations(range(len(G)), k)]
def keeps(X, W): return not (X.T @ W + W @ X).any()
def good(G):
    n = len(G[0]); s = eta(G)
    return all((G[i].T == s[i] * G[i]).all() and all((G[i] @ G[j] + G[j] @ G[i] ==
               (2 * s[i] if i == j else 0) * eye(n)).all() for j in range(len(G))) for i in range(len(G)))

# ---- rank of whole-number rows, exact (fractions, sparse)
def rank(rows):
    piv = {}; r = 0
    for row in rows:
        v = {i: F(int(x)) if not isinstance(x, F) else x for i, x in enumerate(row) if x != 0}
        while v:
            k = min(v)
            if k in piv:
                c = v[k]; p = piv[k]
                for i, y in p.items():
                    z = v.get(i, 0) - c * y
                    if z == 0: v.pop(i, None)
                    else: v[i] = z
            else:
                c = v[k]; piv[k] = {i: y / c for i, y in v.items()}; r += 1; break
    return r
def flat(L): return [np.asarray(m).ravel() for m in L]
def null(rows, n):
    """basis of all v with row.v = 0, exact"""
    piv = []; M = [[F(int(x)) for x in r] for r in rows]; col = 0; r = 0
    while r < len(M) and col < n:
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None: col += 1; continue
        M[r], M[p] = M[p], M[r]; c = M[r][col]; M[r] = [x / c for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                c = M[i][col]; M[i] = [x - c * y for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1; col += 1
    out = []
    for f in (c for c in range(n) if c not in piv):
        v = [F(0)] * n; v[f] = F(1)
        for i, p in enumerate(piv): v[p] = -M[i][f]
        out.append(v)
    return out

# ---- finite moves, exact: half angles from whole-number triangles
TRI = [(3, 4, 5), (4, 3, 5), (5, 12, 13)]
def finite(G, k, rng, idx=None):
    """product of k random finite moves; returns S and den (the move is S/den)"""
    n = len(G[0]); S = obj(eye(n)); den = 1; idx = list(range(len(G))) if idx is None else idx
    for _ in range(k):
        i, j = sorted(rng.sample(idx, 2)); B = obj(G[i] @ G[j]); x, y, z = rng.choice(TRI); s = rng.choice((1, -1))
        if j < 2 or i >= 2: S = S @ (x * obj(eye(n)) + s * y * B); den *= z
        else: S = S @ (z * obj(eye(n)) + s * y * B); den *= x
    return S, den
def fall(G, S, den):
    """the two numbers-lists u, v that span the fall made from the still one"""
    n = len(G[0]); W = G[0] @ G[1]; Si = -W @ S.T @ W; s = eta(G)
    vec = lambda M: [F(int(np.trace(M @ G[A])), n * den ** 2) * s[A] for A in range(len(G))]
    return vec(S @ G[0] @ Si), vec(S @ G[1] @ Si)
def dot(G, p, q): return sum(s * a * b for s, a, b in zip(eta(G), p, q))

# ---- t1 to t4: the ten, twice
def t1():
    G = G4; W = G[0] @ G[1]; L = lam(G, 2); P = list(itertools.combinations(range(5), 2))
    ok = good(G) and good(G5) and good(G8)
    vec = lambda X, C: [F(int(np.trace((X @ G[C] - G[C] @ X) @ G[A])), 8) * eta(G)[A] for A in range(5)]
    R = [np.array([vec(X, C) for C in range(5)], dtype=object).T for X in L]          # 5 x 5, for X/2
    E = np.diag(eta(G)); keep = all(not (r.T @ E + E @ r).any() for r in R)
    br = all(np.array_equal((R[a] @ R[b] - R[b] @ R[a]),
             np.array([vec(F(1, 2) * obj(L[a] @ L[b] - L[b] @ L[a]), C) for C in range(5)], dtype=object).T)
             for a in range(10) for b in range(10))
    allW = 16 - rank([(np.kron(W, eye(4)) * 0 + 0).ravel() for _ in range(0)] + sympl_rows(W))
    if bug('t1'): allW += 1
    return ok and keep and br and all(keeps(X, W) for X in L) and rank(flat(L)) == 10 == rank(flat(R)) == allW
def sympl_rows(W):
    n = len(W); rows = []
    for i in range(n):
        for j in range(n):
            r = np.zeros((n, n), dtype=np.int64)
            for k in range(n): r[k, i] += W[k, j]; r[k, j] += W[i, k]
            rows.append(r.ravel())
    return rows
NAMES = ['T', "T'", '1', '2', 'n']; LET = ['x1', 'x2', 'p1', 'p2']
def energy(X):
    """X/2 as an energy in the letters: z' = W grad H, H = z.S z/2"""
    W = G4[0] @ G4[1]; S = -W @ X; t = []
    for i in range(4):
        for j in range(i, 4):
            c = F(int(S[i, j]), 4) * (1 if i == j else 2)
            if c: t.append(f"{'+' if c > 0 else '-'}{abs(c)} {LET[i]}{LET[j] if j != i else '^2'}")
    return ' '.join(t)
def dictionary():
    out = []
    for (i, j) in itertools.combinations(range(5), 2):
        X = G4[i] @ G4[j]; turn = (X.T == -X).all(); still = turn; cross = j == 4
        out.append((NAMES[i] + NAMES[j], 'turn' if turn else 'boost', 'crosses' if cross else 'keeps the sheet',
                    'keeps the still state' if still else 'stirs it', energy(X)))
    return out
def t2():
    d = dictionary(); f = lambda a, b: sum(1 for r in d if r[1] == a and r[2] == b)
    want = (2, 4, 2, 2) if not bug('t2') else (3, 3, 2, 2)
    loc = all(('x1x2' not in r[4] and 'p1p2' not in r[4] and 'x1p2' not in r[4] and 'x2p1' not in r[4]) ==
              (r[2] == 'keeps the sheet') for r in d)
    return (f('turn', 'keeps the sheet'), f('boost', 'keeps the sheet'), f('turn', 'crosses'),
            f('boost', 'crosses')) == want and loc
def t3():
    """every parting of the four letters into two pairs is a sheet: N^T W = W N, no trace -> N = y.G, N^2 = y.y"""
    W = G4[0] @ G4[1]; rows = []
    for i in range(4):
        for j in range(4):
            r = np.zeros((4, 4), dtype=np.int64)
            for k in range(4): r[k, i] += W[k, j]; r[k, j] -= W[i, k]
            rows.append(r.ravel())
    rows.append(eye(4).ravel()); G = G4 if not bug('t3') else G4[:4] + [G4[0] @ G4[1]]
    return 16 - rank(rows) == 5 == rank(flat(G)) and rank(rows + []) == rank(rows) and \
        all(all(int(np.dot(r, g.ravel())) == 0 for r in rows) for g in G)
def cutmove(G): return G[0] @ G[3]                       # twice the boost of a cut by light; its face crosses the sheet
def weights(L, h, W=None):
    """how the set L falls apart under h/2 (h h = 1): numbers of moves of weight -1, 0, 1"""
    z = [X for X in L if not (h @ X - X @ h).any()]; o = [X for X in L if (h @ X + X @ h == 0).all()]
    assert len(z) + len(o) == len(L)
    up = rank(flat([X + h @ X for X in o])); dn = rank(flat([X - h @ X for X in o])); return dn, len(z), up
def t4():
    h = cutmove(G4) if not bug('t4') else G4[4]
    W = G4[0] @ G4[1]; P = eye(4) + h; M = eye(4) - h
    free = not (P.T @ W @ P).any() and not (M.T @ W @ M).any()            
        # each half: letters that leave one another alone
    n = G4[4]; Q = eye(4) + n; paired = (Q.T @ W @ Q).any()                # the sheet's halves: a place with its push
    keepcut = sum(1 for X in lam(G4, 2) if not (h @ X - X @ h).any())
    keepsheet = sum(1 for X in lam(G4, 2) if not (n @ X - X @ n).any())
    return (h @ h == eye(4)).all() and free and paired and keepcut == 4 and keepsheet == 6 and weights(lam(G4, 2),
        h) == (3, 4, 3)

# ---- t5 to t8: how much is shared, and what rules it
def height(G, S, den):
    """a fall, its height over the sheet squared (sinh^2), and is each half's disorder just cosh^2 for every couple?"""
    n = len(G[0]); W = G[0] @ G[1]; u, v = fall(G, S, den)
    assert dot(G, u, u) == -1 == dot(G, v, v) and dot(G, u, v) == 0
    s2 = u[-1] ** 2 + v[-1] ** 2; Q = obj(eye(n) + G[-1]); A = Q @ (S @ S.T) @ Q @ W; L = A @ A
    nu2 = 1 + (s2 if not bug('t5') else u[-1] ** 2); c = -8 * den ** 4 * nu2
    return s2, all(F(int(L[i, j])) == c * int(Q[i, j]) for i in range(n) for j in range(n))
def t5():
    rng = random.Random(902); hit = 0
    for D, G in SETS.items():
        for _ in range(12):
            S, den = finite(G, 9, rng); s2, ok = height(G, S, den); hit += s2 > 0
            if not ok: return False
    return hit > 20
def one(G, i, j, S0=None):
    n = len(G[0]); B = obj(G[i] @ G[j]); turn = j < 2 or i >= 2
    S = (3 if turn else 5) * obj(eye(n)) + (4 if turn else 4) * B
    den = 5 if turn else 3
    if S0 is not None: S = S @ S0[0]; den *= S0[1]
    return height(G, S, den)[0]
def t6():
    """from rest the crossing boosts share, the crossing turns don't; from an uneven start they do; the rest never"""
    out = []
    for G in SETS.values():
        n = len(G) - 1; up = (5 * obj(eye(len(G[0]))) + 4 * obj(G[0] @ G[2]), 3)
        out.append((sum(one(G, i, n) > 0 for i in range(2)), sum(one(G, i, n) > 0 for i in range(2, n)),
                    sum(one(G, i, n, up) > 0 for i in (2,)), sum(one(G, i, j) > 0 for i, j in
                        itertools.combinations(range(n), 2))))
    return out == [(2, 0 if not bug('t6') else 2, 1, 0)] * 3
def t7():
    """moves that keep the sheet leave every share as it is; a crossing one doesn't"""
    rng = random.Random(7)
    for G in SETS.values():
        for _ in range(4):
            S, d = finite(G, 6, rng); L, dl = finite(G, 6, rng, list(range(len(G) - (1 if not bug('t7') else 0))))
            if height(G, S, d)[0] != height(G, L @ S, dl * d)[0]: return False
    return True
def three(G, u, v):
    """the move of the three directions that a fall and the sheet's way across span, times den"""
    n = len(G[0]); m = 1
    for x in u + v: m = m * x.denominator // math.gcd(m, x.denominator)
    U = sum(int(a * m) * obj(g) for a, g in zip(u, G)); V = sum(int(a * m) * obj(g) for a, g in zip(v, G))
    N = obj(G[-1])
    A = (U @ V - V @ U) @ N; return (A + N @ (U @ V - V @ U)), U @ V, m          # fully antisymmetric part, times 4 m^2
def inspan(X, L):
    """is X in the span of L? (L trace-orthogonal, as products of the G are)"""
    n = len(X); R = obj(X) * 1; R = np.array([[F(int(x)) for x in r] for r in X], dtype=object)
    for m in L:
        c = F(int(np.sum(X * m)), n)
        if c: R = R - c * m
    return not (R != 0).any()
def t8():
    rng = random.Random(8); res = []
    for D, G in SETS.items():
        while True:
            S, d = finite(G, 7, rng); u, v = fall(G, S, d)
            if u[-1] or v[-1]: break
        T, UV, m = three(G, u, v); N = G[-1]; W = G[0] @ G[1]; s2 = u[-1] ** 2 + v[-1] ** 2
        ok = not (T @ UV - UV @ T).any() and not (T @ N - N @ T).any() and keeps(T, W)           
            # keeps state and halves
        Q = obj(eye(len(N)) + N)
        red = Q @ UV @ Q                      # 4 m^2 x the state's own turn, seen from one half
        ok = ok and not (Q @ T @ Q - 4 * red).any() if not bug('t8') else not (Q @ T @ Q - 2 * red).any()
        res.append((ok, inspan(T, lam(G, 2)), inspan(T, lam(G, 3))))
    return res == [(True, True, True), (True, False, True), (True, False, True)]
def t9():
    """the moves, with what rules the sharing, close: 10, 36, 120; the 36 are all that keep four pairs"""
    def key(M): f = M.ravel(); k = np.nonzero(f)[0][0]; return (M * int(np.sign(f[k]))).tobytes()
    def close(seed):
        S = {key(M): M for M in seed}; new = list(S.values())
        while new:
            nx = []; cur = list(S.values())
            for A in new:
                for B in cur:
                    C = A @ B - B @ A
                    if C.any():
                        C = C // np.abs(C).max(); k = key(C)
                        if k not in S: S[k] = C; nx.append(C)
            new = nx
        return S
    c = []
    for G in SETS.values():
        n = len(G) - 1; seed = lam(G, 2) + ([prod(G, (0, 1, n))] if not bug('t9') else [])
        K = close(seed); assert all(keeps(M, G[0] @ G[1]) for M in K.values()); c.append(len(K))
    sub = close([prod(G8, p) for p in itertools.combinations(range(6), 2)] + [prod(G8, (0, 1, 5))])   # five of the eight
    big = close(lam(G8, 2) + [prod(G8, (0, 1, 8))])
    return c == [10, 36, 120] and 64 - rank(sympl_rows(G5[0] @ G5[1])) == 36 and len(sub) == 36 and set(sub) <= set(big)

# ---- t10 to t13: ways and distances
def dist(G, p, q):
    """length of the shortest way between two falls, float"""
    M = np.array([[-float(dot(G, a, b)) for b in q] for a in p]); s = np.linalg.svd(M, compute_uv=False)
    return math.hypot(*[math.acosh(max(1., x)) for x in s])
def t10():
    """float: nearest fall inside the sheet lies at just the height D, and none is nearer"""
    rng = random.Random(10); low = 9
    for G in SETS.values():
        for _ in range(25):
            u, v = fall(G, *finite(G, 4, rng)); a, b = u[-1], v[-1]; s2 = float(a * a + b * b)
            if not s2 or s2 > 1e4: continue
            D = math.asinh(math.sqrt(s2)); c, s = float(a) / math.sqrt(s2), float(b) / math.sqrt(s2)
            U = [c * float(x) + s * float(y) for x, y in zip(u, v)]
            V = [-s * float(x) + c * float(y) for x, y in zip(u, v)]
            U0 = [x / math.cosh(D) for x in U[:-1]] + [0.]
            if abs(dist(G, (U, V), (U0, V)) - D) > 1e-6 * max(1, D): return False
            for _ in range(6):
                p = fall(G, *finite(G, 5, rng, list(range(len(G) - 1)))) if not bug('t10') else (u, v)  
                    # broken: off the sheet
                low = min(low, dist(G, (u, v), p) - D)
    return low > -1e-6
def expm(A):
    k = max(0, int(math.ceil(math.log2(max(np.abs(A).sum(), 1e-9)))) + 5); X = A / 2 ** k; R = T = np.eye(len(A))
    for i in range(1, 18): T = T @ X / i; R = R + T
    for _ in range(k): R = R @ R
    return R
def t11():
    """float: length on the letters and length in the bulk agree: t1^2 + t2^2 = 2 (r1^2 + r2^2), four letters"""
    rng = np.random.default_rng(11); W = G4[0] @ G4[1]; B = [X for X in lam(G4, 2) if (X.T == X).all()]
    for _ in range(20):
        S = expm(sum(c * b / 2 for c, b in zip(rng.normal(size=6), B))); V = S @ S.T
        ev = np.log(np.linalg.eigvalsh(V)) / 2
        r2 = float(np.sum(ev[2:] ** 2)); Si = -W @ S.T @ W
        vec = lambda M: [float(np.trace(M @ G4[A])) / 4 * eta(G4)[A] for A in range(5)]
        u, v = vec(S @ G4[0] @ Si), vec(S @ G4[1] @ Si); z = ([1, 0, 0, 0, 0], [0, 1, 0, 0, 0])
        if abs(dist(G4, (u, v), z) ** 2 - (2 if not bug('t11') else 1) * r2) > 1e-6: return False
    return True
def rooms():
    """numbers of: falls, cuts by light, sheets; and the signs of the ruler on the room of cuts"""
    out = {}
    for D, G in SETS.items():
        L = lam(G, 2); h = cutmove(G); W = G[0] @ G[1]; cut = [X for X in L if (h @ X - X @ h).any()]
        plus = sum(1 for X in cut if (X.T == X).all()); out[D] = (sum(1 for X in L if (W @ X - X @ W).any()), len(cut),
            sum(1 for X in L if (G[-1] @ X - X @ G[-1]).any()), plus, len(cut) - plus)
    return out
def table_rooms():
    """the same for all moves of four pairs: quiet states, cuts of places from pushes, partings two against two"""
    G = G5; L = lam(G, 2) + lam(G, 3) + lam(G, 6); W = G[0] @ G[1]
    f = lambda h: sum(1 for X in L if (h @ X - X @ h).any())
    x = [X for X in L if (G[-1] @ X - X @ G[-1]).any()]
    assert sum(1 for X in x if (X.T == -X).all()) == 8 and len(x) == 16
    return f(W), f(cutmove(G)), f(G[-1]), len(L)
def t12():
    a = rooms(); b = table_rooms(); w = {4: (6, 6, 4, 3, 3), 5: (8, 8, 5, 4, 4), 8: (14, 14, 8, 7, 7)}
    return a == w and b == ((20, 20, 16, 36) if not bug('t12') else (20, 16, 20, 36))
def pairing(h, L):
    """rank of <h, [X, Y]> on the set L"""
    return rank([[int(np.trace(h @ (X @ Y - Y @ X))) for Y in L] for X in L])
def t13():
    """the sharing's move pairs the room of cuts whole: 6, 8, 14, 20; the pairs' ruler pairs 2 of the sheets' 4"""
    c = [pairing(cutmove(G), lam(G, 2)) for G in SETS.values()] + [pairing(cutmove(G5), lam(G5, 2) + lam(G5, 3) +
        lam(G5, 6))]
    R = prod(G4, (0, 1, 4)); sh = [G4[i] @ G4[4] for i in range(4)]
    # our flat plane in a bulk of five: the moves that keep n = e0 + e5 (a direction of light)
    L = lam(G5, 2); N = G5[0] + G5[5]; A = null(np.array([(X @ N - N @ X).ravel() for X in L]).T, 15)
    P = [sum(int(c * 1) * X for c, X in zip(v, L)) for v in A]; hP = G5[1] @ G5[3]
    # our growing plane: the moves that keep a direction like time
    Q = [G5[i] @ G5[j] for i, j in itertools.combinations(range(1, 6), 2)]
    flatp = (len(P), pairing(hP, P), len(P) - (rank([(hP @ X - X @ hP).ravel() for X in P])))
    grow = (len(Q), pairing(hP, Q), sum(1 for X in Q if not (hP @ X - X @ hP).any()))
    want = [6, 8, 14, 20] if not bug('t13') else [6, 8, 14, 16]
    return c == want and pairing(R, sh) == 2 and flatp == (10, 4, 4) and grow == (10, 6, 4)

# ---- t14 to t17: from ten to 36
def t14():
    """one boost, three sets: 4, 7, 4 of the fifteen; 7, 22, 7 of the bulk's 36; 10, 16, 10 of the table's 36"""
    a = weights(lam(G5, 2), cutmove(G5)); b = weights(lam(G8, 2), cutmove(G8))
    c = weights(lam(G5, 2) + lam(G5, 3) + lam(G5, 6), cutmove(G5) if not bug('t14') else G5[-1])
    return a == (4, 7, 4) and b == (7, 22, 7) and c == (10, 16, 10)
def t15():
    """the ten of a bulk of four, inside the table's 36, isn't the ten of two of its four pairs"""
    L36 = lam(G5, 2) + lam(G5, 3) + lam(G5, 6); T = [G5[i] @ G5[j] for i, j in itertools.combinations(range(5), 2)]
    cen = lambda S: 36 - rank(np.array([np.concatenate([(X @ Y - Y @ X).ravel() for Y in S]) for X in L36]))
    Pj = [np.kron(m, kr(I2) + d2) for m in lam(G4, 2)] if not bug('t15') else T       
        # acts on one couple of pairs alone
    W4 = np.kron(G4[0] @ G4[1], I2); L = [M for M in Pj]; allm = null(np.array(sympl_rows(W4)), 64)
    A = [np.array([int(x) if x.denominator == 1 else None for x in v], dtype=object).reshape(8, 8) for v in allm]
    cj = len(A) - rank(np.array([np.concatenate([(X @ Y - Y @ X).ravel() for Y in L]) for X in A]))
    return len(A) == 36 and cen(T) == 1 and cj == 10
def onehalf(G):
    """moves of the set that touch one half of the letters only"""
    L = [X for X in lam(G, 2) if not (G[-1] @ X - X @ G[-1]).any()]; Q = eye(len(G[0])) - G[-1]
    return len(L), len(L) - rank([(X @ Q).ravel() for X in L])
def t16():
    return [onehalf(G) for G in SETS.values()] == [(6, 3 if not bug('t16') else 0), (10, 0), (28, 0)]
def t17():
    """only a sheet of the third kind parts the letters: flat plane N N = 0, growing plane N N = -1, bent sheet +1"""
    ok = True
    for G in SETS.values():
        n = len(G[0]); f = G[0] + G[-1]; g = G[0]; b = G[-1] if not bug('t17') else G[1]
        ok = ok and not (f @ f).any() and (g @ g == -eye(n)).all() and (b @ b == eye(n)).all() and int(np.trace(b)) == 0
    turns = lambda L: sum(1 for X in L if (X.T == -X).all())
    Q = [G5[i] @ G5[j] for i, j in itertools.combinations(range(1, 6), 2)]             # our growing plane's ten
    return ok and turns(Q) == 6 and turns(lam(G4, 2)) == 4

# ---- t18: the quantum whose letters these are has no weight of its own (bulks of four and five; not of eight)
def lightlike(G, tries=8):
    """kicks along the cut's own D - 1 directions, as pushes p_A(z) of the letters: is p.p = 0, and is the
    energy of one sign?"""
    n = len(G[0]); h = cutmove(G); W = G[0] @ G[1]; rng = random.Random(18); s = eta(G); low = eye(n) - h
    zero = big = True; sg = set()
    for _ in range(tries):
        z = low @ np.array([rng.randint(-5, 5) for _ in range(n)]); p = 0
        for A in (A for A in range(len(G)) if A not in (0, 3)):
            K = next(K for K in (G[A] @ (G[0] + G[3]), G[A] @ (G[0] - G[3])) if (h @ K - K @ h == 2 * K).all())
            assert keeps(K, W); q = int(z @ W @ K @ z); p += s[A] * q * q
            if A == 1: sg.add(q > 0)
        zero = zero and p == 0
    return zero, len(sg) == 1
def t18(): return [lightlike(G) for G in SETS.values()] == ([(True, True), (True, True), (False, True)] if not
    bug('t18') else
                                                            [(True, True)] * 3)

# ---- amounts, float
def bits(D):
    """what one couple of pairs shares, in bits, for a fall that rises to D (in units of the bulk's bend)"""
    c, s = math.cosh(D / 2) ** 2, math.sinh(D / 2) ** 2
    return c * math.log2(c) - (s * math.log2(s) if s > 0 else 0)
def beta(D): return -2 * math.log(math.tanh(D / 2))
def inverse(b, k=1):
    lo, hi = 1e-9, 60.
    for _ in range(200):
        m = (lo + hi) / 2; lo, hi = (m, hi) if k * bits(m) < b else (lo, m)
    return lo
def band(L): return bits(L), 2 * bits(L / math.sqrt(2))
def t19():
    ok = abs(bits(2 * math.asinh(1)) - 2) < 1e-12 and all(band(L)[0] < band(L)[1] for L in (.5, 1, 2, 4))
    for L in (1., 2., 4.):                                   # every other share of the length lies between the two ends
        v = [bits(L * math.cos(t)) + bits(L * math.sin(t)) for t in np.linspace(0, math.pi / 4, 50)]
        ok = ok and all(y > x - 1e-12 for x, y in zip(v, v[1:]))
    w = .3 if not bug('t19') else .4
    return ok and abs(beta(2 * math.atanh(math.exp(-math.pi * .3))) - 2 * math.pi * w) < 1e-9 \
        and abs(1 / math.tanh(beta(1.3) / 2) - math.cosh(1.3)) < 1e-12
def skywarmth(gyr=17.5):
    return 1.054571817e-34 / (2 * math.pi * 1.380649e-23 * gyr * 1e9 * 3.15576e7)
def t20(): return abs(skywarmth(17.5 if not bug('t20') else 14) / 2.2e-30 - 1) < .02

T = {f't{i}': globals()[f't{i}'] for i in range(1, 21)}
def show():
    print('the ten: name, kind, sheet, still state, energy in the letters (n is the way across the sheet)')
    for r in dictionary(): print('  ', ' | '.join(r))
    print('rooms (falls, cuts by light, sheets, plus, minus):', rooms(), ' table:', table_rooms())
    print('moves that keep the sheet, and of these on one half only:', {D: onehalf(G) for D, G in SETS.items()})
    for D in (.1, .5, 1, 2, 3, 5): print(f'  rises to {D}: {bits(D):.4f} bits a couple, 8 couples {8 * bits(D):.3f}; '
        f'ruler x {beta(D):.3f}')
    print(f'one bit: {inverse(1):.4f} (one couple), {inverse(1, 2):.4f} (two), {inverse(1, 8):.4f} (eight); two bits '
        f'{inverse(2):.4f}')
    for L in (1, 2, 4): print(f'table, length {L}: {band(L)[0]:.3f} to {band(L)[1]:.3f} bits')
    print(f'warmth of our sky in the end: {skywarmth():.2e} K')
if __name__ == '__main__':
    if '--selftest' in sys.argv:
        bad = 0
        for k, f in T.items():
            r = f(); bad += not r; print(k, 'ok' if r else 'FAIL')
        print(len(T) - bad, 'of', len(T)); sys.exit(bad > 0)
    elif '--mutants' in sys.argv:
        caught = 0
        for k, f in T.items():
            BUG = k
            try: r = f()
            except Exception: r = False
            caught += not r; print(k, 'caught' if not r else 'MISSED')
        print(caught, 'of', len(T), 'caught'); sys.exit(caught < len(T))
    else: show()
