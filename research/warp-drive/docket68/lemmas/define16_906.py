#!/usr/bin/env python3
"""define16_906.py: the sums behind DEFINE16-906.md (own code; no outside data).
  python3 define16_906.py            prints the tables of the page
  python3 define16_906.py --selftest checks them (s1 to s28)
  python3 define16_906.py --mutants  breaks each check once and asks that it fails
Whole numbers and fractions throughout, unless a check says 'float'.
The empty bulk of eight is the sheet y.y = -1 in nine numbers, 0 and 1 like time, 2 to 8 like space.
G[A]: nine tables of 32 x 32 with G_A G_B + G_B G_A = 2 eta_AB.  A move of the bulk is G_A G_B / 2 (A < B): 36.
J[a]: three tables that leave all G alone.  W = G_0 G_1: the pairing of place with push on the 32 letters.
"""
import sys, math, random, itertools
from fractions import Fraction as F
import numpy as np

BUG = None
def bug(n): return BUG == n
def eye(n): return np.eye(n, dtype=np.int64)
I2 = eye(2); e_ = np.array([[0, 1], [-1, 0]]); a_ = np.array([[0, 1], [1, 0]]); d_ = np.array([[1, 0], [0, -1]])
def kr(*L):
    M = np.array([[1]], dtype=np.int64)
    for x in L: M = np.kron(M, x)
    return M
# ---- the octonions' seven left turns (Cayley and Dickson), 8 x 8: antisymmetric, anticommuting, square -1
def octo():
    def conj(x): return [x[0]] + [-v for v in x[1:]] if len(x) > 1 else list(x)
    def mul(x, y):
        n = len(x)
        if n == 1: return [x[0] * y[0]]
        h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
        p = [u - v for u, v in zip(mul(a, c), mul(conj(d), b))]; q = [u + v for u, v in zip(mul(d, a), mul(b, conj(c)))]
        return p + q
    E = [[int(i == j) for j in range(8)] for i in range(8)]
    return [np.array([mul(E[k], E[j]) for j in range(8)], dtype=np.int64).T for k in range(1, 8)]
LAM = octo()
C9 = [np.kron(e_, l) for l in LAM] + [np.kron(a_, eye(8)), np.kron(d_, eye(8))]     # nine tables 16 x 16, all symmetric
G = [np.kron(C9[7], e_), np.kron(C9[8], e_)] + [np.kron(C9[i], I2) for i in range(7)]
_p = C9[7] @ C9[8]; J = [np.kron(eye(16), e_), np.kron(_p, a_)]; J = J + [J[0] @ J[1]]
ETA = [-1, -1] + [1] * 7
W = G[0] @ G[1]
def prod(idx, base=None):
    P = eye(len((base or G)[0]))
    for i in idx: P = P @ (base or G)[i]
    return P
PAIRS = list(itertools.combinations(range(9), 2))
def lam(k, S=range(9)): return [prod(c) for c in itertools.combinations(S, k)]
MOVES = lam(2)
# every table 32 x 32 is a sum of these 1024: products of even many G's, times 1 or a J (exact: trace-orthogonal, s2)
BASIS = [(k, a, g if a == 0 else J[a - 1] @ g) for k in (0, 1, 2, 3, 4) for g in lam(k) for a in range(4)]
BB = np.array([b for _, _, b in BASIS])
def comm(Xs):
    """which of the 1024 leave every table of Xs alone (each one either commutes or anticommutes with a product)"""
    ix = np.arange(len(BB))
    for X in Xs: B = BB[ix]; ix = ix[((B @ X - X @ B) == 0).all(axis=(1, 2))]
    ok = np.zeros(len(BB), bool); ok[ix] = True; return ok
KEEP = ((np.transpose(BB, (0, 2, 1)) @ W + W @ BB) == 0).all(axis=(1, 2))          # keeps each place with its push: 528
def rankp(M, p=2147483629):
    """rank modulo a prime (a lower bound of the true rank, and equal to it but for bad luck)"""
    M = np.array(M, dtype=object) % p if M.dtype == object else M % p; M = M.astype(np.int64); r = 0
    rows, cols = M.shape
    for c in range(cols):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]
        if k != r: M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, p) % p; o = np.nonzero(M[:, c])[0]; o = o[o != r]
        if len(o): M[o] = (M[o] - M[o, c][:, None] * M[r][None, :]) % p
        r += 1
        if r == rows: break
    return r
SP = 46337                                                                         # small prime, products fit
def rank(M): return rankp(np.array(M), SP)

# ---- 1. the letters
def s1():
    g = G if not bug('s1') else G[:8] + [G[7] @ G[8]]
    ok = all(((g[i] @ g[j] + g[j] @ g[i]) == (2 * ETA[i] if i == j else 0) * eye(32)).all() for i in range(9) for j in
        range(9))
    ok = ok and all((g[i].T == ETA[i] * g[i]).all() for i in range(9)) and (W.T == -W).all() and (W @ W ==
        -eye(32)).all()
    # energy of the clock's move T T' / 2: H = z.S z / 2 with W-flow: S = -W X, X = W/2 -> S = 1/2: H = z.z/4 > 0
    return ok and (-W @ W == eye(32)).all() and sum(1 for X in MOVES if (X.T == -X).all()) == 22
def s2():
    """what leaves the 36 alone: four tables, 1 and three quarter turns with the quaternions' rule; so no part
    is left alone"""
    T = BB.reshape(1024, -1); full = (np.abs(T @ T.T - 32 * np.eye(1024, dtype=np.int64)) == 0).all()
    c = comm(MOVES); n = int(c.sum()); k = [(BASIS[i][0], BASIS[i][1]) for i in np.nonzero(c)[0]]
    q = all((J[a] @ J[a] == -eye(32)).all() for a in range(3)) and (J[0] @ J[1] == J[2]).all() and (J[0] @ J[1] + J[1]
        @ J[0] == 0).all()
    return full and q and k == [(0, 0), (0, 1), (0, 2), (0, 3)] and n == (4 if not bug('s2') else 1)
def s3():
    """pairings kept by all 36: B = W c, c one of the four; one is odd (place with push), three are even, 16
    plus and 16 minus"""
    odd = even = 0; sg = []
    for c in [eye(32)] + J:
        B = W @ c; assert all((X.T @ B + B @ X == 0).all() for X in MOVES)
        if (B.T == -B).all(): odd += 1
        elif (B.T == B).all(): even += 1; sg.append((int(np.trace(B)), bool((B @ B == eye(32)).all())))
    return (odd, even) == ((1, 3) if not bug('s3') else (2, 2)) and sg == [(0, True)] * 3
def s4():
    """four turns that leave one another alone mark the letters by four signs; all 16 marks occur, twice each:
    no fewer do"""
    H = [prod(p) for p in ((0, 1), (2, 3), (4, 5), (6, 7))]                     # each squares to -1
    cnt = []
    R = [H[0] @ H[i] for i in (1, 2, 3)]                                       
        # squares +1, real signs: the marks up to one all-over sign
    for s in itertools.product((1, -1), repeat=3):
        Q = eye(32)
        for x, r in zip(s, R): Q = Q @ (eye(32) + x * r)
        cnt.append(int(np.trace(Q)) // 8)
    # half a turn in the plane (3, 8) turns the sign of the mark of (2, 3) and of no other: G3 G8 anticommutes with
    # H[1] only
    f = G[3] @ G[8]; flips = [((f @ h + h @ f) == 0).all() for h in H]
    return cnt == [4 if not bug('s4') else 2] * 8 and flips == [False, True, False, False]
def dimB4(l):
    """size of an irreducible set of the 36 (complex), from its four marks l1 >= l2 >= l3 >= l4 >= 0, all whole
    or all half"""
    r = [F(7, 2), F(5, 2), F(3, 2), F(1, 2)]; v = [F(x) + y for x, y in zip(l, r)]; n = d = F(1)
    for i in range(4):
        n *= v[i]; d *= r[i]
        for j in range(i + 1, 4): n *= v[i] ** 2 - v[j] ** 2; d *= r[i] ** 2 - r[j] ** 2
    return int(n / d)
def small(limit):
    out = []
    for tw in itertools.product(range(0, 9), repeat=4):                         # twice the marks
        if list(tw) != sorted(tw, reverse=True) or len({x % 2 for x in tw}) > 1: continue
        n = dimB4([F(x, 2) for x in tw])
        if n <= limit: out.append((n, tw))
    return sorted(out)
def s5():
    """the only sets of at most 32 numbers: nothing (1), an arrow (9), the half-turn set (16 complex, so 32 real)"""
    a = small(32); b = small(36)
    ways = [(h, v) for h in range(2) for v in range(0, 4) if 32 * h + 9 * v <= 32 and v % 2 == 0]       
        # arrows pair only in twos
    if bug('s5'): ways = [(h, v) for h in range(2) for v in range(0, 4) if 32 * h + 9 * v <= 32]
    return a == [(1, (0, 0, 0, 0)), (9, (2, 0, 0, 0)), (16, (1, 1, 1, 1))] and b[-1] == (36, (2, 2, 0,
        0)) and ways == [(0, 0), (0, 2), (1, 0)]
def s6():
    """the square of the letters: 528 = 36 + 84 + 3 x (1 + 9 + 126)"""
    n = {}
    for i in np.nonzero(KEEP)[0]: k, a, _ = BASIS[i]; n[(k, min(a, 1))] = n.get((k, min(a, 1)), 0) + 1
    return n == {(2, 0): 36, (3, 0): 84, (0, 1): 3, (1, 1): 27, (4, 1): 378 if not bug('s6') else
        126} and int(KEEP.sum()) == 528
def key(M): f = M.ravel(); k = np.nonzero(f)[0][0]; return (M * int(np.sign(f[k]))).astype(np.int8).tobytes()
def s7():
    """the same sixteen pairs carry the empty bulks of 8, 9, 10 and 11 directions: 36, 45, 55, 66 moves, 3, 1,
    0, 0 beside"""
    out = []; G9 = [np.kron(g, a_) for g in G] + [np.kron(j, e_) for j in J]              # twelve tables of 64
    s = ETA + [1, 1, 1]
    ok = all(((G9[i] @ G9[k] + G9[k] @ G9[i]) == (2 * s[i] if i == k else 0) * eye(64)).all() for i in range(12) for k
        in range(12))
    for extra in range(4):
        M = MOVES + [j @ g for j in J[:extra] for g in G] + [J[i] @ J[k] for i, k in
            itertools.combinations(range(extra), 2)]
        S = {key(m) for m in M}
        for x, y in itertools.product(M[:9] + M[-9:], M):
            z = x @ y - y @ x
            if z.any(): ok = ok and key(z // 2) in S
        ok = ok and all((m.T @ W + W @ m == 0).all() for m in M)
        out.append((len(S), int((comm(M) & KEEP).sum())))
    return ok and out == ([(36, 3), (45, 1), (55, 0), (66, 0)] if not bug('s7') else [(36, 3), (45, 0), (55, 0), (66,
        0)])

# ---- 2. how the sixteen part
PLACE = [prod(c) for c in PAIRS if 1 not in c]                
    # the 28 turns that leave the place y = (0,1,0..) where it is
SHEET = [prod(c) for c in PAIRS if 8 not in c]                 # the 28 that keep the sheet y8 = 0
FIFTEEN = [prod(c) for c in PAIRS if max(c) < 6]
WALLS = [prod(c) for c in itertools.combinations((6, 7, 8), 2)]
TABLE36 = FIFTEEN + lam(3, range(6)) + [prod(range(6))]
def s8():
    """one hand at a place: its 16 numbers leave one another alone, the other hand's are their pushes; no odd
    pairing on one hand"""
    N = J[0] @ G[1]; P = eye(32) + N; Q = eye(32) - N
    ok = (N @ N == eye(32)).all() and all((N @ X - X @ N == 0).all() for X in PLACE)
    ok = ok and not (P.T @ W @ P).any() and not (Q.T @ W @ Q).any() and rank(P.T @ W @ Q) == 16 == rank(P)
    # pairings that the 28 keep on one hand: B = W c, c of the 1024, commuting with the 28, cut down to that hand
    c = [BB[i] for i in np.nonzero(comm(PLACE))[0]]; B = [P.T @ W @ x @ P for x in c]
    odd = rank([(b - b.T).ravel() for b in B]); even = rank([(b + b.T).ravel() for b in B])
    # our own four directions, a lone hand of two complex numbers: turns s_i, pushes i s_i; pairings kept
    sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])
    real = lambda M: np.block([[M.real, -M.imag], [M.imag, M.real]]).astype(np.int64)
    L = [real(1j * s) for s in (sx, sy, sz)] + [real(s.astype(complex)) for s in (sx, sy, sz)]
    rows = np.concatenate([np.kron(m.T, eye(4)) + np.kron(eye(4), m.T) for m in L])
    o = np.array([(np.eye(4, dtype=np.int64)[:, [i]] @ np.eye(4,
        dtype=np.int64)[[j], :]).ravel() + (np.eye(4, dtype=np.int64)[:, [j]] @ np.eye(4, dtype=np.int64)[[i],
            :]).ravel() for i in range(4) for j in range(i, 4)])
    kept = 16 - rank(rows); oddkept = 16 - rank(np.concatenate([rows, o]))
    return ok and len(c) == 8 and (odd, even) == ((0, 2) if not bug('s8') else (1, 1)) and (kept, oddkept) == (2, 2)
def s9():
    """ours times outside: six turns and pushes of ours, six turns of the outside; each touches every pair; 4 x
    4 complex"""
    ours = [prod(c) for c in itertools.combinations((0, 2, 3, 4), 2)]
    out = [prod(c) for c in itertools.combinations((5, 6, 7, 8), 2)]
    ok = all((x @ y == y @ x).all() for x in ours for y in out) and all((np.abs(x @ x) == eye(32)).all() for x in ours
        + out)
    # the letters as complex numbers (i = J[0]), 16 of them; metric of the pairs: B = W J[0], 16 plus and 16 minus
    # real, 8 and 8 complex
    B = W @ J[0]; plus = rank(eye(32) + B) // 2
    # marks: ours (spin along 23 with boost 0-4) x outside (56, 78): 4 x 4 marks, once each (2 real numbers)
    M = [J[0] @ prod((2, 3)), prod((0, 4)), J[0] @ prod((5, 6)), J[0] @ prod((7, 8))]; n = []
    for s in itertools.product((1, -1), repeat=4):
        Q = eye(32)
        for x, m in zip(s, M): Q = Q @ (eye(32) + x * m)
        n.append(int(np.trace(Q)) // 16)
    # one hand of eight = our left with one couple of outside's kinds, our right with the other: the eight tables
    # multiply to +-G_1
    tie = (np.abs(prod((0, 2, 3, 4)) @ prod((5, 6, 7, 8))) == np.abs(G[1])).all() and (comm([G[1]]) &
        comm(MOVES)).sum() == 4
    return ok and tie and plus == 8 and n == [2 if not bug('s9') else 1] * 16
def s10():
    """what leaves a set alone (keeping the pairing): the 36: 3; a sheet's 28: 6; the fifteen: 16; the table's 36: 6"""
    f = lambda S: int((comm(S) & KEEP).sum()); c = comm(TABLE36) & KEEP; six = [BB[i] for i in np.nonzero(c)[0]]
    want = {key(x) for x in WALLS + J}; turn = all((x.T == -x).all() for x in six)
    fours = int(comm(TABLE36).sum()); fif = [BB[i] for i in np.nonzero(comm(FIFTEEN) & KEEP)[0]]
    return ({key(x) for x in six} == want and turn and all((x.T == -x).all() for x in fif) and fours == 16 and
            [f(MOVES), f(SHEET), f(FIFTEEN), f(TABLE36), f(PLACE)] == ([3, 6, 16, 6, 6] if not bug('s10') else [3, 3,
                16, 6, 6]))
def fours():
    """four sheets of eight letters, each carried by the fifteen and by the table's 36 alone"""
    A = WALLS[0] @ J[0]; B = WALLS[1] @ J[1]
    assert (A @ B == B @ A).all() and (A @ A == eye(32)).all() and (B @ B == eye(32)).all()
    return [(eye(32) + s * A) @ (eye(32) + t * B) for s in (1, -1) for t in (1, -1)]
def s11():
    E = fours(); ok = all(all((x @ X == X @ x).all() for X in TABLE36) for x in E) and [rank(x) for x in E] == [8] * 4
    ok = ok and all(not (E[i].T @ W @ E[j]).any() for i in range(4) for j in range(4) if i != j) and all(rank(x.T @ W
        @ x) == 8 for x in E)
    K = {key(x) for x in TABLE36}                                            # the table's 36 close by themselves
    for x in TABLE36[::5]:
        for y in TABLE36:
            z = x @ y - y @ x; ok = ok and (not z.any() or key(z // 2) in K)
    mix = [sum(1 for X in S if all((x @ X == X @ x).all() for x in E)) for S in (FIFTEEN, WALLS, MOVES)]
    return ok and mix == ([15, 0, 15] if not bug('s11') else [15, 3, 18])
def kicks(dirs, a=0, b=8, base=None):
    """for each direction the move that kicks along light's cut (a, b): commuting shifts, as pushes of the letters"""
    g = base or G; return [g[A] @ (g[a] + g[b]) for A in dirs]
def quad(K, z, w=None): return int(z @ (W if w is None else w) @ K @ z)
def s12():
    """on our flat plane: p = the four shifts of our sky, of a thing with letters z: p.p never above nought;
    nought if all four agree"""
    rng = random.Random(12); dirs = (1, 2, 3, 4); s = (-1, 1, 1, 1); K = kicks(dirs, 0, 5)
    ok = all((x @ y == y @ x).all() for x in K for y in K); some = 0
    f = lambda z: sum(t * quad(k, z) ** 2 for t, k in zip(s, K))
    for _ in range(40):
        z = np.array([rng.randint(-4, 4) for _ in range(32)]); v = f(z); ok = ok and v <= 0; some += v < 0
    for x in fours():
        for _ in range(5): z = x @ np.array([rng.randint(-4, 4) for _ in range(32)]); ok = ok and f(z) == 0
    # the ten of our flat plane, and what leaves them alone: 28
    N = G[0] + G[5]; ten = K + [prod(c) for c in itertools.combinations(dirs, 2)]
    assert all((X @ N - N @ X == 0).all() for X in ten)
    keepers = [BB[i] for i in np.nonzero(KEEP)[0]]; tests = K + [prod(c) for c in ((1, 2), (2, 3), (3, 4))]
    rows = np.array([np.concatenate([((X @ Y - Y @ X))[:, ::1].ravel() for Y in tests]) for X in keepers])
    rng2 = np.random.default_rng(3)
    rows = rows @ rng2.integers(0, 50, size=(rows.shape[1], 540)); n = 528 - rank(rows)
    return ok and some == 40 and n == (28 if not bug('s12') else 16)

# ---- 3. what states it has
def dimB3(s):
    r = [F(5, 2), F(3, 2), F(1, 2)]; v = [F(x) + y for x, y in zip(s, r)]; n = d = F(1)
    for i in range(3):
        n *= v[i]; d *= r[i]
        for j in range(i + 1, 3): n *= v[i] ** 2 - v[j] ** 2; d *= r[i] ** 2 - r[j] ** 2
    return int(n / d)
def kinds(N):
    """the kinds whose lowest rung is N letters up: (twice s, twice j, own turning, weightless?).  s: own
    turning; j: partner's"""
    out = []
    for b in range(N % 2, N + 1, 2): out.append((N, b, (F(N, 2), F(N, 2), F(b, 2)), b < N or N == 0))
    for a in range(N % 2, N, 2): out.append((a, N, (F(a, 2),) * 3, False))
    return out
def series(top):
    """sum over all kinds of (states N letters up) x (2j + 1), with the ties of the weightless ones taken off"""
    low = [0] * (top + 1)
    for N in range(top + 1):
        for a, b, r, free in kinds(N):
            m = b + 1; low[N] += m * dimB3(r)
            if free and N > 0:
                s, t = r[0], r[2]
                if N + 2 <= top: low[N + 2] -= m * dimB3((s, s - 1, t))
                if N + 4 <= top: low[N + 4] += m * dimB3((s - 1, s - 1, t))
    if bug('s13'): low[2] += 1
    out = [0] * (top + 1)
    for k in range(0, top // 2 + 1):
        c = math.comb(k + 6, 6)
        for N in range(top + 1 - 2 * k): out[N + 2 * k] += c * low[N]
    return out
def s13():
    """all states, N letters up: C(N + 15, 15), for N to 90; both sides are, for even and odd N, polynomials of
    degree under 30"""
    return series(90) == [math.comb(N + 15, 15) for N in range(91)]
def s14():
    """by counting: states that no move lowers, N letters up, sorted by the partner's mark: exactly the kinds
    of the list"""
    mons = {}
    def mon(k): 
        if k not in mons: mons[k] = list(itertools.combinations_with_replacement(range(8), k))
        return mons[k]
    top = 6
    for N in range(0, top + 1):
        for a in range((N + 1) // 2, N + 1):
            b = N - a; cols = {}
            blocks = {}
            for x in mon(a):
                for y in mon(b):
                    g = 0
                    for i in x + y: g ^= i
                    blocks.setdefault(g, []).append((x, y))
            total = len(mon(a)) * len(mon(b)); rk = 0
            if a and b:
                R = {}
                for x in mon(a - 1):
                    for y in mon(b - 1):
                        g = 0
                        for i in x + y: g ^= i
                        for c in range(7): R.setdefault(g ^ (c + 1), []).append((c, x, y))
                for g, cs in blocks.items():
                    ix = {m: i for i, m in enumerate(cs)}; M = np.zeros((len(R.get(g, [])), len(cs)), dtype=np.int64)
                    for r, (c, x, y) in enumerate(R.get(g, [])):
                        for i in range(8):
                            k = i ^ (c + 1); M[r, ix[tuple(sorted(x + (i,))), tuple(sorted(y +
                                (k,)))]] += int(LAM[c][i, k])
                    if len(M): rk += rank(M)
            want = sum(dimB3(r) for _, j2, r, _ in kinds(N) if j2 >= a - b)
            if bug('s14') and N == 2: want += 7
            if total - rk != want: return False
    return True
def chi(s, u):
    """the own turning's marks at one angle set: x_i = u_i^2, by Weyl's rule"""
    l = [F(s[0]) + F(5, 2), F(s[1]) + F(3, 2), F(s[2]) + F(1, 2)]
    det = lambda L: (lambda m: m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] -
        m[1][2] * m[2][0])
                     + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))([[u[i] ** int(2 * L[j]) - u[i] ** int(-2 *
                         L[j]) for j in range(3)] for i in range(3)])
    return det(l) / det([F(5, 2), F(3, 2), F(1, 2)])
def s15():
    """the same with every turn's mark kept, at two sets of angles, N to 9 (fractions)"""
    for u, v in (((F(2), F(3), F(5)), F(7)), ((F(3, 2), F(5, 3), F(7, 4)), F(4, 5))):
        top = 9; L = [F(1)] + [F(0)] * top
        for sg in itertools.product((1, -1), repeat=3):
            c0 = u[0] ** sg[0] * u[1] ** sg[1] * u[2] ** sg[2]
            for c in (c0 * v, c0 / v):
                for N in range(1, top + 1): L[N] += c * L[N - 1]
        low = [F(0)] * (top + 1); y = lambda b: sum(v ** (b - 2 * i) for i in range(b + 1))
        for N in range(top + 1):
            for a, b, r, free in kinds(N):
                low[N] += y(b) * chi(r, u); s, t = r[0], r[2]
                if free and N:
                    if N + 2 <= top: low[N + 2] -= y(b) * chi((s, s - 1, t), u)
                    if N + 4 <= top: low[N + 4] += y(b) * chi((s - 1, s - 1, t), u)
        R = low[:]
        for c in [u[i] ** (2 * q) for i in range(3) for q in (1, -1)] + ([F(1)] if not bug('s15') else [F(2)]):
            for N in range(2, top + 1): R[N] += c * R[N - 2]
        if R != L: return False
    return True
KNOWN = {'a half-turn quantum without weight': (F(7, 2), (F(1, 2),) * 3), "light's "
    "wave": (F(6), (1, 0, 0)), "gravity's wave": (F(7), (2, 0, 0)),
         'the edge quantum, one number': (F(5, 2), (0, 0, 0)), 'the edge quantum, half a turn': (F(3), (F(1, 2),) * 3)}
def s16():
    """known waves of eight directions (lowest energy, own turning): none is in the list; and none but those
    listed is on the bound"""
    L = [(4 + F(N, 2), tuple(F(x) for x in r)) for N in range(0, 30) for _, _, r, _ in kinds(N)]
    miss = all((e, tuple(F(x) for x in r)) not in L for e, r in KNOWN.values()); kindsof = {r for _, r in L}
    no_kin = (F(1), F(0), F(0)) not in kindsof and (F(2), F(0), F(0)) not in kindsof
    # the least energy a thing with own turning s1 >= s2 >= s3 may have: s1 + 6 - p, p: how many are as large as s1
    # (recalled)
    bound = lambda r: r[0] + 6 - sum(1 for x in r if x == r[0])
    on = all((e == bound(r)) == (r[1] == r[0] and r[2] < r[0]) and e >= bound(r) for e, r in L if r[0] >= 1)
    two = 2 * 4 > 7 and 2 * 4 > 6                      
        # two such things weigh 8 at least: above light's 6 and gravity's 7
    return miss and no_kin and on and two and ((F(5), (F(1), F(1), F(0))) in L) and L[0][0] == (4 if not bug('s16')
        else F(7, 2))
def s17():
    """in ten directions: bulk of eight x a round sheet of radius L.  lowest energies 4 + j by the wave law;
    the bend's share"""
    R8 = -8 * 7; R2 = 2; xi10 = F(8, 36); xi8 = F(6, 28)
    ok = xi8 == F(3, 14) and xi8 * R8 == -12 and xi10 * (R8 + R2) == -12
    for j in range(0, 30):
        m2 = -12 + j * (j + 1); D = 4 + j if not bug('s17') else 3 + j
        ok = ok and D * (D - 7) == m2
        # half a turn: weight j + 1/2 on the round sheet, lowest energy 7/2 + weight = 4 + j for j = 1/2, 3/2, ...
        h = F(2 * j + 1, 2); ok = ok and F(7, 2) + (h + F(1, 2)) == 4 + h
    return ok
def s18():
    """light-like?  p.p of the thing's own shifts: eight's seven: no; ten flat directions: always; each half on
    the sheet's edge: always"""
    rng = random.Random(18); z = [np.array([rng.randint(-4, 4) for _ in range(32)]) for _ in range(12)]
    s7_ = [-1] + [1] * 6; K = kicks((1, 2, 3, 4, 5, 6, 7), 0, 8)
    a = [sum(t * quad(k, x) ** 2 for t, k in zip(s7_, K)) for x in z]
    # ten: the seven and three more, J_a (G0 + G8)
    K10 = K + [j @ (G[0] + G[8]) for j in J]
    assert all((x.T @ W + W @ x == 0).all() and (x @ y == y @ x).all() for x in K10 for y in K10)
    b = [sum(t * quad(k, x) ** 2 for t, k in zip(s7_ + [1, 1, 1], K10)) for x in z]
    K6 = kicks((1, 2, 3, 4, 5, 6), 0, 7); h = [(eye(32) + s * G[8]) for s in (1, -1)]
    c = [sum(t * quad(k, q @ x) ** 2 for t, k in zip(s7_[:6], K6)) for x in z for q in h]
    d = [sum(t * quad(k, x) ** 2 for t, k in zip(s7_[:6], K6)) for x in z]
    if bug('s18'): b = a
    return all(v < 0 for v in a) and not any(b) and not any(c) and all(v < 0 for v in d)

# ---- 5. the halves
def s19():
    """the sheet's halves: 8 pairs each; 28 moves keep them, 2 boosts and 6 turns cross; none acts on one half
    alone; 56 of the 120 do"""
    n = G[8]; P = eye(32) + n; Q = eye(32) - n; k = [X for X in MOVES if (X @ n == n @ X).all()]
    x = [X for X in MOVES if (X @ n != n @ X).any()]
    ok = rank(P.T @ W @ P) == 16 == rank(Q.T @ W @ Q) and not (P.T @ W @ Q).any()
    b = (sum(1 for X in x if (X.T == X).all()), sum(1 for X in x if (X.T == -X).all()))
    alone = len(k) - rank([(X @ Q).ravel() for X in k])
    S = MOVES + lam(3); k2 = [X for X in S if (X @ n == n @ X).all()]
    a2 = 2 * (len(k2) - rank([(X @ Q).ravel() for X in k2]))
    return ok and len(k) == 28 and b == (2, 6) and alone == (0 if not bug('s19') else 28) and len(k2) == 56 == a2
def mirrorsof(sgn):
    """tables S with S G_A S^-1 = +- the mirrored G_A, seen on the 36: S X = sign S-side"""
    B = BB
    for (i, j), X in zip(PAIRS, MOVES): s = sgn[i] * sgn[j]; B = B[((B @ X - s * X @ B) == 0).all(axis=(1, 2))]
    return list(B)
def s20():
    """the mirror across the sheet leaves each half where it is; half a turn that lays the sheet over changes
    them round"""
    n = G[8]; M = mirrorsof([1] * 8 + [-1]); keepw = all((s.T @ W @ s == W).all() for s in M)
    stay = all((s @ n == n @ s).all() for s in M)
    T = mirrorsof([1] * 7 + [-1, -1]); swap = all((s @ n == -n @ s).all() for s in T)
    if bug('s20'): stay = not stay
    return len(M) == 4 and keepw and stay and len(T) == 4 and swap
def s21():
    """no parting into 8 + 8 pairs is kept by all that keep two places and turned over by the mirror that swaps them"""
    both = [prod(c) for c in PAIRS if not {1, 8} & set(c)]                      
        # places y = (0, cosh, 0.., +- sinh along 8)
    c = [BB[i] for i in np.nonzero(comm(both))[0]]
    sa = [x for x in c if (x.T @ W == W @ x).all()]           # partings N: N^T W = W N
    S = G[8]; swapped = [x for x in sa if (S @ x == -x @ S).all()]              # the mirror turns N over
    sq = all((x @ x == -eye(32)).all() for x in swapped) and all((x @ y == -y @ x).all() for x, y in
        itertools.combinations(swapped, 2))
    # so every sum N of them has N N = -(sum of squares): never 1; with the partner's turns mixed into the mirror: u
    # S, u in the four: same
    return len(both) == 21 and len(c) == 16 and len(sa) == 6 and len(swapped) == 4 and (sq if not bug('s21') else not sq)
TRI = [(3, 4, 5), (4, 3, 5), (5, 12, 13)]
def obj(M): return np.array(M, dtype=object)
def finite(k, rng, idx=range(9)):
    S = obj(eye(32)); den = 1
    for _ in range(k):
        i, j = sorted(rng.sample(list(idx), 2)); B = obj(G[i] @ G[j]); x, y, z = rng.choice(TRI); s = rng.choice((1, -1))
        if j < 2 or i >= 2: S = S @ (x * obj(eye(32)) + s * y * B); den *= z
        else: S = S @ (z * obj(eye(32)) + s * y * B); den *= x
    return S, den
def s22():
    """what one half shares: disorder squared = 1 + height^2 for each of its eight pairs, after any moves (exact)"""
    rng = random.Random(22); hit = 0
    for _ in range(10):
        S, d = finite(9, rng); Si = -obj(W) @ S.T @ obj(W)
        f = lambda g: F(int(np.trace(S @ g @ Si @ G[8])), 32 * d * d)
        s2_ = f(G[0]) ** 2 + f(G[1]) ** 2; hit += s2_ > 0
        Q = obj(eye(32) + G[8]); A = Q @ (S @ S.T) @ Q @ obj(W); L = A @ A
        c = -8 * d ** 4 * (1 + s2_ if not bug('s22') else s2_)
        if not all(F(int(L[i, j])) == c * int(Q[i, j]) for i in range(32) for j in range(32)): return False
    return hit > 3
def bits(D):
    c, s = math.cosh(D / 2) ** 2, math.sinh(D / 2) ** 2; return c * math.log2(c) - (s * math.log2(s) if s > 0 else 0)
def inverse(b, k):
    lo, hi = 1e-9, 60.
    for _ in range(200): m = (lo + hi) / 2; lo, hi = (m, hi) if k * bits(m) < b else (lo, m)
    return lo
def s23(): return abs(8 * bits(1.0) - 7.607) < .01 and abs(inverse(1, 8) - (.27 if not bug('s23') else .5)) < .02     
    # float

# ---- 4. the tests, on the four sightings
def s24():
    """(c) the closed form of the 36 on one family's sixteen: real 16, one even pairing, none odd; doubled:
    every move keeps the rest"""
    M = [C9[i] @ C9[j] for i, j in PAIRS]
    ok = all(((C9[i] @ C9[j] + C9[j] @ C9[i]) == 2 * (i == j) * eye(16)).all() for i in range(9) for j in range(9))
    rows = np.concatenate([np.kron(m.T, eye(16)) + np.kron(eye(16), m.T) for m in (M[k] for k in (0, 8, 15, 21, 26,
        30, 33, 35))]) % SP
    rng = np.random.default_rng(1); mix = rng.integers(0, 40, size=(300, rows.shape[0])); kept = 256 - rank(mix @ rows)
    turns = sum(1 for m in M if (m.T == -m).all())
    # a growing bulk's 36 (one like time): boosts C_1..C_8, turns C_i C_j; 16 real numbers do, and keep one even
    # pairing, C_9
    rows = np.concatenate([np.kron(m.T, eye(16)) + np.kron(eye(16), m.T) for m in C9[:8]]) % SP
    grow = 256 - rank(rng.integers(0, 40, size=(300, rows.shape[0])) @ rows)
    ok = ok and all((m.T @ C9[8] + C9[8] @ m == 0).all() for m in C9[:8])
    return ok and grow == 1 and kept == 1 and turns == (36 if not bug('s24') else 22)
def s25():
    """(d) two bodies: places and pushes are four arrows of eight.  A push along one way stretches 8 of 32 and
    leaves 24; letters: all 32"""
    b = np.zeros((8, 8), dtype=np.int64); b[0, 1] = b[1, 0] = 1; arrows = np.kron(b, eye(4)); half = G[0] @ G[2]
    still = 32 - rank(arrows); r = 32 - rank(half)
    # a whole round: arrows come back, letters turn their sign: exp(2 pi X/2) with X X = -1 is -1
    X = G[2] @ G[3]; t = np.zeros((8, 8), dtype=np.int64); t[1, 2], t[2, 1] = 1, -1
    whole_half = (X @ X == -eye(32)).all()
    whole_arrow = (t @ t @ t == -t).all()                       # marks +-1/2 against 0, +-1
    return (still, r) == ((24, 0) if not bug('s25') else (0, 0)) and whole_half and whole_arrow
def s26():
    """862's sixteen passages: 12 of the 28 turns at a place keep them among themselves; of the sixteen 12 have
    a push of their own"""
    keepers = 0
    for i, j in itertools.combinations(range(8), 2):
        o = 0
        for a in range(4):
            for b in range(4, 8):
                h = np.zeros((8, 8), dtype=np.int64); h[a, b] = h[b, a] = 1; t = np.zeros((8, 8), dtype=np.int64)
                s = -1 if i == 0 else 1; t[i, j] = 1; t[j, i] = -s; k = t @ h + h @ t.T
                o += np.abs(k[:4, :4]).sum() + np.abs(k[4:, 4:]).sum()
        keepers += o == 0
    push = sum(1 for a in range(4) for b in range(4, 8) if a != 0)
    return (keepers, push) == ((12, 12) if not bug('s26') else (28, 16))
def s27():
    """Pauli's kind: an even pairing with all signs plus is kept by the 22 turns only; and finitely many still
    waves can't be: a push stretches"""
    turns = sum(1 for X in MOVES if (X.T + X == 0).all()); st = [X for X in MOVES if (X @ X == eye(32)).all()]
    return turns == (22 if not bug('s27') else 36) and len(st) == 14 and all(int(np.trace(X)) == 0 for X in st)
def s28():
    """numbers: rest energy 4 hc/L at 638's bend (a: 9e-27; 8e-25 m, L = 0.58 a), GeV; poles of the two-footed
    field: 8 - 1 - 3 = 4 world ways"""
    e = [4 * 1.973270e-16 / (.58 * a) for a in (9e-27, 8e-25)]; pole = 8 - 1 - 3
    return abs(e[0] / 1.5e11 - 1) < .03 and abs(e[1] / 1.7e9 - 1) < .03 and pole == (4 if not bug('s28') else 5)

T = {f's{i}': globals()[f's{i}'] for i in range(1, 29)}
def show():
    print('the square of the letters: 528 = 36 + 84 + 3 x (1 + 9 + 126)')
    print('rung by rung (energy in hc/L; states; new kinds: own turning, times 2j + 1, weightless or not)')
    for N in range(0, 7):
        k = '; '.join(f"[{','.join(str(x) for x in r)}] x{b + 1}{' weightless' if f else ''}" for a, b, r, f in kinds(N))
        print(f'  {4 + F(N, 2)}: {math.comb(N + 15, 15)} states; {k}')
    print('sets of at most 40 numbers:', small(40))
    print(f'share at a height of 1 bend: {8 * bits(1):.2f} bits; one bit at {inverse(1, 8):.3f}; at 5: '
        f'{8 * bits(5):.1f}')
    print('4 hc/L at 638\'s bend, GeV:', [f'{4 * 1.973270e-16 / (.58 * a):.2e}' for a in (9e-27, 8e-25)])
if __name__ == '__main__':
    import time
    if '--selftest' in sys.argv:
        bad = 0
        for k, f in T.items():
            t0 = time.time(); r = bool(f()); bad += not r; print(k, 'ok' if r else 'FAIL', f'{time.time() - t0:.1f}s')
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
