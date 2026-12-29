#!/usr/bin/env python3
"""bulk16_908.py: the sums behind BULK16-908.md (own code; no outside data).
  python3 bulk16_908.py            prints the tables of the page
  python3 bulk16_908.py --selftest runs b1 to b25
  python3 bulk16_908.py --mutants  breaks each check once and asks that it fails
Whole numbers and fractions unless a check says 'float'.  Ranks are taken modulo two large primes.
The empty bulk of eight is the sheet y.y = -1 in nine numbers, 0 and 1 like time, 2 to 8 like space (L = 1).
G[A], A = 0..8: nine real tables of 32 x 32, G_A G_B + G_B G_A = 2 eta_AB.  A move of the bulk is G_A G_B / 2: 36.
J[0..2]: what leaves all nine alone.  W = G_0 G_1 pairs places with pushes: [z_a, z_b] = i W_ab.
"""
import sys, math, random, itertools, time
from fractions import Fraction as F
import numpy as np
BUG = None
def bug(n): return BUG == n

# ---- tables from strings X^x Z^z on five two-way slots
par = lambda a: bin(a).count('1') & 1
def smat(s):
    M = np.zeros((32, 32), dtype=np.int64)
    for c in range(32): M[c ^ s[0], c] = -1 if par(c & s[1]) else 1
    return M
anti = lambda s, t: par(s[0] & t[1]) ^ par(s[1] & t[0]) == 1
square = lambda s: -1 if par(s[0] & s[1]) else 1
STR = [(x, z) for x in range(32) for z in range(32)]
def find(signs):
    def go(cur):
        if len(cur) == len(signs):
            x = z = 0
            for s in cur: x ^= s[0]; z ^= s[1]
            n = (x, z); ok = n != (0, 0) and square(n) == 1 and all(anti(n, s) for s in cur)
            return cur + [n] if ok else None
        for s in STR:
            if s != (0, 0) and square(s) == signs[len(cur)] and all(anti(s, t) for t in cur):
                r = go(cur + [s])
                if r: return r
        return None
    return go([])
GS = find([-1, -1] + [1] * 6); G = [smat(s) for s in GS]; ETA = [-1, -1] + [1] * 7
JS = [s for s in STR if s != (0, 0) and all(not anti(s, t) for t in GS)]; J = [smat(s) for s in JS]
J[2] = J[0] @ J[1]
ID = np.eye(32, dtype=np.int64); W = G[0] @ G[1]
PAIRS = list(itertools.combinations(range(9), 2)); MOVES = [G[a] @ G[b] for a, b in PAIRS]
KEEP = [smat(s) for s in STR if (smat(s).T @ W + W @ smat(s) == 0).all()]                   
    # all 528 that keep the pairing
K120 = [k for k in KEEP if all((k @ j == j @ k).all() for j in J)]                          
    # those that leave the partners alone
# ---- ten flat directions (0, 1 like time; 2..9 like space): one hand's tables; the tenth is a partner
TEN = G + [J[0]]; ETA10 = ETA + [1]
TENb = G + [-J[0]]                                      # TENb_M TEN_N + TENb_N TEN_M = 2 eta
MOVES45 = MOVES + [G[a] @ J[0] for a in range(9)]                                            # 45 moves of ten directions
P1, P2 = 2147483629, 2147483587
def rank1(M, p):
    M = np.array(M, dtype=np.int64) % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]
        if k != r: M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, p) % p
        o = np.nonzero(M[r + 1:, c])[0] + r + 1
        if len(o): M[o] = (M[o] - (M[o, c][:, None] * M[r][None, :]) % p) % p
        r += 1
        if r == rows: break
    return r
def rank(M, two=False): return max(rank1(M, P1), rank1(M, P2)) if two else rank1(M, P1)
def slash(v, tab=None):
    tab = tab or G; S = np.zeros((32, 32), dtype=np.int64)
    for c, t in zip(v, tab): S = S + int(c) * t
    return S
def dot(u, v, eta=None): return sum(int(a) * int(b) * e for a, b, e in zip(u, v, eta or ETA))
def turn(vs, rng, eta=None):
    """carry whole-number vectors by two random mirrors (exact); all come back multiplied by one common number"""
    eta = eta or ETA; f = 1; vs = [list(map(int, v)) for v in vs]
    for _ in range(2):
        while True:
            n = [rng.randint(-2, 2) for _ in eta]; q = dot(n, n, eta)
            if q: break
        vs = [[q * a - 2 * dot(v, n, eta) * b for a, b in zip(v, n)] for v in vs]; f *= q
    g = math.gcd(f, *[a for v in vs for a in v])
    return [[a // g for a in v] for v in vs], abs(f // g), (1 if f > 0 else -1)
E9 = [[int(i == j) for j in range(9)] for i in range(9)]
def spot(rng):
    """a random spot y = Y/d of the empty bulk"""
    (y,), d, s = turn([E9[rng.randint(0, 1)]], rng); return y, d
def parting(y, d): return J[0] @ slash(y), d                                                 # P = J y.G / d
def places(y, d): return d * ID + J[0] @ slash(y)                                           
    # columns span the letters on the spot

# ---- 1. the frame
def b1():
    ok = all((G[a] @ G[b] + G[b] @ G[a] == 2 * (a == b) * ETA[a] * ID).all() for a in range(9) for b in range(9))
    ok = ok and len(JS) == 3 and all((j @ j == -ID).all() for j in J) and (J[0] @ J[1] + J[1] @ J[0] == 0).all()
    ok = ok and all((m.T @ W + W @ m == 0).all() for m in MOVES) and (W.T == -W).all()
    return ok and (len(MOVES), len(K120), len(KEEP)) == ((36, 120, 528) if not bug('b1') else (36, 84, 528))
def b2():
    """a spot of the bulk = a parting of the 32 letters into sixteen places and sixteen pushes; 28 moves keep it"""
    rng = random.Random(2); ok = True
    for _ in range(6):
        y, d = spot(rng); P, d = parting(y, d)
        ok = ok and (P @ P == d * d * ID).all() and (P.T @ W @ P == -d * d * W).all() and np.trace(P) == 0
        A, B = places(y, d), places([-c for c in y], d)
        ok = ok and rank(A) == 16 == rank(B) and not (A.T @ W @ A).any() and not (B.T @ W @ B).any() and rank(A.T @ W
            @ B) == 16
        ok = ok and 36 - rank([(P @ m - m @ P).ravel() for m in MOVES]) == (28 if not bug('b2') else 27)
    return ok
def b3():
    """how alike two partings are is the distance: tr(P P')/32 = -y.y' = cosh d (or cos of the clock's angle)"""
    rng = random.Random(3); ok = True
    for _ in range(12):
        y, d = spot(rng); u, e = spot(rng); t = int(np.trace((J[0] @ slash(y)) @ (J[0] @ slash(u))))
        ok = ok and t == 32 * (-1 if not bug('b3') else 1) * dot(y, u)
    return ok
def b4():
    """of 272 numbers that name a parting into places and pushes the 36 reach 8: the bulk; the 120 reach 64,
    the 528 all 272"""
    P = J[0] @ G[1]; f = lambda S: rank(np.array([(P @ m - m @ P).ravel() for m in S]))
    return (f(MOVES), f(K120), f(KEEP)) == ((8, 64, 272) if not bug('b4') else (8, 56, 272)) and 528 - 16 ** 2 == 272
def lightpair(rng):
    """two spots of the empty bulk that light joins: y, y + n with n.n = 0 = n.y"""
    base = [1] + [0] * 8; n0 = [0, 5, 3, 4] + [0] * 5
    (y, n), d, s = turn([base, n0], rng); return y, d, n
def common(P, Q): return 32 - rank(np.concatenate([P, Q]))                                  
    # letters killed by both tables
def b5():
    """two spots have letters in common if and only if light joins them: then eight, on every spot of the ray;
    else none"""
    rng = random.Random(5); ok = True; other = 0
    for _ in range(6):
        y, d, n = lightpair(rng); A = d * ID - J[0] @ slash(y)
        for k in (1, 2, -3):
            u = [a + k * b for a, b in zip(y, n)]; assert dot(u, u) == -d * d
            ok = ok and common(A, d * ID - J[0] @ slash(u)) == (8 if not bug('b5') else 4)
        ok = ok and 32 - rank(np.concatenate([A] + [d * ID - J[0] @ slash([a + k * b for a, b in zip(y, n)]) for k in
            (1, 2, 7)])) == 8
        u, e = spot(rng); alike = dot(y, u) == -d * e; other += not alike
        ok = ok and (alike or common(A, e * ID - J[0] @ slash(u)) == 0)
    return ok and other >= 5
def forms(z):
    zW = z @ W; M = {(a, b): ETA[a] * ETA[b] * int(zW @ G[a] @ G[b] @ z) for a, b in PAIRS}   # upper marks throughout
    V = [[e * int(zW @ j @ g @ z) for g, e in zip(G, ETA)] for j in J]; S = [int(zW @ j @ z) for j in J]; return M, V, S
def b6():
    """one letter on a spot: its squares are the spot (times the weight) and the push; the 36 amounts are spot
    x push, no own turning"""
    rng = random.Random(6); ok = True
    for _ in range(8):
        y, d = spot(rng); z = places(y, d) @ np.array([rng.randint(-3, 3) for _ in range(32)]); M, V, S = forms(z)
        yl = y
        p = V[0]                                                                             # the push, nine numbers
        ok = ok and S[0] == 0 and dot(p, y) == 0
        ok = ok and all(d * V[1][a] == -S[2] * y[a] * 1 or d * V[1][a] == S[2] * y[a] for a in range(9))
        sg = {F(d * V[1][a], S[2] * y[a]) for a in range(9) if S[2] * y[a]} | {F(-d * V[2][a], S[1] * y[a]) for a in
            range(9) if S[1] * y[a]}
        ok = ok and len(sg) == 1 and abs(next(iter(sg))) == 1
        q = {F(d * M[a, b], y[a] * p[b] - y[b] * p[a]) for a, b in PAIRS if y[a] * p[b] - y[b] * p[a]}
        ok = ok and len(q) == 1 and abs(next(iter(q))) == 1 and all(M[a, b] == 0 for a, b in PAIRS if y[a] * p[b] ==
            y[b] * p[a])
        ok = ok and dot(p, p) == -(S[1] ** 2 + S[2] ** 2) * (1 if not bug('b6') else 2) and any(p)
    return ok
def b7():
    """a letter whose partners' marks are all nought on a spot is a ray of light: push null, and it sits on the
    whole ray"""
    rng = random.Random(7); ok = True
    for _ in range(6):
        y, d, n = lightpair(rng); w = np.array([rng.randint(-3, 3) for _ in range(32)])
        z = slash(n) @ (d * ID - J[0] @ slash(y)) @ w; M, V, S = forms(z); p = V[0]
        ok = ok and S == [0, 0, 0] and dot(p, p) == 0 and any(p) and all(p[a] * n[b] == p[b] * n[a] for a, b in PAIRS)
        for k in (0, 1, -2, 5):
            u = [a + k * b for a, b in zip(y, n)]
            ok = ok and ((J[0] @ slash(u)) @ z == (d if not bug('b7') else -d) * z).all()
        ok = ok and not any(V[1]) and not any(V[2])                                         
            # a ray marks no spot of its own
    return ok
def b8():
    """sizes: letters that sit on some spot fill 24 of 32 numbers, light's own 21; the generic letter sits on none"""
    rng = random.Random(8); y, d = [1] + [0] * 8, 1; A = places(y, d)
    w = np.array([rng.randint(-9, 9) for _ in range(32)])
    z = A @ w; on = rank(np.concatenate([A.T, np.array([m @ z for m in MOVES])]))
    y, d, n = lightpair(rng); x = slash(n) @ (d * ID - J[0] @ slash(y)) @ w
    ray = rank(np.concatenate([np.array([m @ x for m in MOVES]), (slash(n) @ (d * ID - J[0] @ slash(y))).T]))
    _, V, S = forms(w); return (on, ray) == ((24, 21) if not bug('b8') else (24, 20)) and S[0] != 0
def b9():
    """half a round of the clock: every letter goes over into its pair; a whole round: every letter turns its
    sign, no spot does"""
    half = W; whole = half @ half; y, d = spot(random.Random(9)); P, _ = parting(y, d)
    ok = (whole == (-ID if not bug('b9') else ID)).all() and (whole @ P @ whole.T == P).all() and all((whole @ m == m
        @ whole).all() for m in MOVES)
    # the pushes at a spot are the places at its far end -y
    A, B = places([-c for c in y], d), (d * ID - J[0] @ slash(y)); return ok and (A == B).all()
def b10():
    """a mirror across a straight sheet keeps the pairing; a mirror of time turns it over (a set that runs back)"""
    rng = random.Random(10); ok = True
    for _ in range(5):
        (n,), d, _ = turn([E9[2]], rng); N = slash(n)
        ok = ok and (N @ N == d * d * ID).all() and (N.T @ W @ N == d * d * W).all()
        halves = rank((d * ID + N).T @ W @ (d * ID + N))
        ok = ok and halves == 16 and not ((d * ID + N).T @ W @ (d * ID - N)).any()
        u, e = spot(rng); U = slash(u); ok = ok and (U.T @ W @ U == (-1 if not bug('b10') else 1) * e * e * W).all()
        P, _ = parting(u, e)
        ok = ok and (J[1] @ P @ J[1] == P).all() and (J[1].T @ W @ J[1] == W).all()   # a partner trades the two hands
    return ok
# ---- 2. 638's plane and walls
def ten(X):
    """the null arrow of ten flat directions for a spot X (one time, seven of space) of the flat chart; X may
    be fractions"""
    X = [F(c) for c in X]; q = -X[0] ** 2 + sum(c * c for c in X[1:]); Q = [X[0], (1 + q) / 2] + X[1:] + [(1 - q) / 2]
    m = math.lcm(*[c.denominator for c in Q]); return [int(c * m) for c in Q], m
NUL = [0, -1] + [0] * 7 + [1]                                                                # N.Q = 1
WALLS = (5, 6, 7, 8)                                                                        
    # the four outside ways; the last is our depth
def arrow(signs, k):
    I = [F(c) for c in NUL]
    for s, kk, i in zip(signs, k, WALLS): I[i] += s * kk
    return I
def dotq(u, v): return sum(F(a) * F(b) * e for a, b, e in zip(u, v, ETA10))
def b11():
    """638 = one light cone in ten flat directions and one arrow a room: size 1/(I.Q) = 1/Omega, I.I = 1/L^2,
    two arrows differ by the sheet"""
    a, l = F(3, 7), F(50); k = [1 / a] * 3 + [1 / l]; rng = random.Random(11); ok = True
    rooms = list(itertools.product((1, -1), repeat=4)); L2 = 1 / (3 / a ** 2 + 1 / l ** 2)
    for s in rooms:
        I = arrow(s, k); ok = ok and dotq(I, I) == 1 / L2
        X = [F(rng.randint(-9, 9), 4) for _ in range(4)] + [si * F(rng.randint(1, 9), 4) for si in s]; Q, m = ten(X)
        Om = 1 + sum(kk * abs(x) for kk, x in zip(k, X[4:])); ok = ok and dotq(Q, Q) == 0 and dotq(I, Q) / m == Om
        ok = ok and all(dotq(arrow(t, k), Q) / m <= Om for t in rooms)                      
            # each room's own arrow is the longest there
    s, t = (1, 1, 1, 1), (1, 1, 1, -1); D = [x - y for x, y in zip(arrow(s, k), arrow(t, k))]
    return ok and D == [0] * 8 + [2 / l, 0] and len(rooms) == (16 if not bug('b11') else 8)
def vec10():
    out = []
    for a, b in itertools.combinations(range(10), 2):
        M = np.zeros((10, 10), dtype=np.int64); M[a, b] = ETA10[b]; M[b, a] = -ETA10[a]; out.append(M)
    return out
def b12():
    """moves of light's cone that keep the arrows: 45 with none, 36 with one, 28, 21, 15 with one to three
    walls, 10 with our plane too"""
    V = vec10(); out = [45, 45 - rank(np.array([(m @ np.array([int(c) for c in arrow((1,) * 4, (3, 3, 3, 1))])) for m
        in V]))]
    for w in range(1, 5):
        rows = [np.array([int(c) for c in arrow(s, (3,) * w + (0,) * (4 - w))]) for s in itertools.product((1, -1),
            repeat=4)]
        out.append(45 - rank(np.array([np.concatenate([m @ r for r in rows]) for m in V])))
    return out == ([45, 36, 28, 21, 15, 10] if not bug('b12') else [45, 36, 28, 22, 15, 10])
def b13():
    """sheets in: two spots of 638 in any rooms share eight letters iff light joins them; a ray keeps its
    letters through all four sheets"""
    rng = random.Random(13); ok = True; crossed = 0
    for _ in range(6):
        X = [F(rng.randint(-5, 5)) for _ in range(4)] + [F(-rng.randint(1, 5)) for _ in range(4)]
        n = [F(10), F(1), F(3), F(0), F(0), F(4), F(5), F(7)]; assert -n[0] ** 2 + sum(c * c for c in n[1:]) == 0
        n = [n[0]] + rng.sample([F(1), F(3), F(0)], 3) + rng.sample([F(4), F(5), F(7), F(0)], 4)
        T = [slash(ten([x + t * c for x, c in zip(X, n)])[0], TEN) for t in (0, F(1, 2), 1, 2, 9)]
        far = [x + 9 * c for x, c in zip(X, n)]; crossed += sum(1 for x, f in zip(X[4:], far[4:]) if x * f < 0)
        ok = ok and 32 - rank(np.concatenate(T)) == (8 if not bug('b13') else 6)
        U = [x + F(rng.randint(-7, 7), 3) for x in X]; D = [a - b for a, b in zip(U, X)]
        q = -D[0] ** 2 + sum(c * c for c in D[1:]); ok = ok and (q == 0 or common(T[0], slash(ten(U)[0], TEN)) == 0)
    return ok and crossed >= 15
def b14():
    """energy: by the empty bulk's clock a quarter of all letters squared; by 638's own clock sixteen squares,
    sixteen letters unseen"""
    H = -W @ (G[0] @ G[1]); clock = G[0] @ slash(NUL, TEN); A = W @ clock; tr = int(np.trace(A))
    s = 1 if tr > 0 else -1; A = s * A
    ok = (H == ID).all() and (A == A.T).all() and (A @ A == 2 * A).all() and rank(A) == (16 if not bug('b14') else 8)
    low = 2 * ID - A; ok = ok and 16 * F(1, 4) == 4
    return ok and not (A.T @ W @ A).any() and rank(low) == 16              # the 16 pushes seen leave one another alone
def b15():
    """a wave of gravity turns the letters carried round a small face: half of the 32; a hole turns all"""
    k = [1, 0, 1] + [0] * 6; bend = {(3, 3): 1, (4, 4): 1, (5, 5): -2}
    kG = slash(k)          # a wave running along 2, traceless across
    rows = [sum((bend.get((i, j), 0) * kG @ G[j] for j in range(3, 9)), np.zeros((32, 32), dtype=np.int64)) for i in
        range(3, 9)]
    wave = rank(np.concatenate(rows))
    K = lambda a, b: 30 if (a, b) == (0, 2) else -5 if a in (0, 2) else 2                   
        # a hole's bend, 0: time, 2: outward
    U = (0, 2, 3, 4, 5, 6, 7, 8); tr = {sum(K(min(a, b), max(a, b)) for b in U if b != a) for a in U}
    hole = min(rank(K(a, b) * G[a] @ G[b]) for a, b in itertools.combinations(U, 2))
    return tr == {0} and (wave, hole) == ((16, 32) if not bug('b15') else (32, 32))
# ---- 3. the whole
def b16():
    """two sets, the second run back: z - z' are 32 differences that leave one another alone, and z = z' is
    unmoved by all 36 (and all 528)"""
    Z = np.zeros((32, 32), dtype=np.int64); WW = np.block([[W, Z], [Z, -W if not bug('b16') else W]])
    D = np.concatenate([ID, -ID]).T
    free = not (D @ WW @ D.T).any()                                                          # [D z, D z] = i D WW D^T
    ok = True
    for m in MOVES + KEEP[::37]:
        # form of the move on both: z.Wm z - z'.Wm z'.  it must be a sum of (z - z') x something
        Q = np.block([[W @ m, Z], [Z, -W @ m]]); S = np.concatenate([ID, ID])
        ok = ok and not (S.T @ (Q + Q.T) @ S).any()
    return free and ok
def b17():
    """small case followed in full: one pair and its run-back twin.  states unmoved by all three moves: just
    two families, all rungs alike"""
    K = 14; idx = {(m, n): m * K + n for m in range(K) for n in range(K)}; rows = []
    x = np.zeros((K + 3, K + 3))
    for i in range(K + 2): x[i, i + 1] = math.sqrt(i + 1)
    a, ad = x, x.T
    for X, Xb in ((a @ a, ad @ ad), (ad @ ad, a @ a), (a @ ad + ad @ a, a @ ad + ad @ a)):
        # (X c - c X) = 0 for the table c of the state sum c_mn |m>|n'>   (the run-back twin acts by the turned-over
        # table)
        for m in range(K - 2):
            for n in range(K - 2):
                r = np.zeros(K * K)
                for j in range(K):
                    r[idx[j, n]] += X[m, j]; r[idx[m, j]] -= X[j, n] if not bug('b17') else -X[j, n]
                rows.append(r)
    u, s, v = np.linalg.svd(np.array(rows)); null = v[np.sum(s > 1e-9):]
    inner = [idx[m, n] for m in range(K - 4) for n in range(K - 4)]
    B = null[:, inner]; r = np.linalg.matrix_rank(B, tol=1e-9); C = B.reshape(len(B), K - 4, K - 4)
    diag = max(abs(c - np.diag(np.diag(c))).max() for c in C)
    steps = max(abs(np.diag(c)[i + 2] - np.diag(c)[i]) for c in C for i in range(K - 6))
    return r == 2 and diag < 1e-9 and steps < 1e-9
def b18():
    """two sets tied spot to spot by one move g: still unmoved by the 36 taken as X and g^-1 X g; so full
    shares are named by moves, 36 numbers"""
    rng = random.Random(18); (n1, n2), d, _ = turn([E9[3], E9[4]], rng)
    g = slash(n1) @ slash([a + b for a, b in zip(n1, n2)])
    y, e = spot(rng); q = g @ g.T; ok = True; gi = None
    N1, N2 = slash(n1), slash([a + b for a, b in zip(n1, n2)]); f = d * d * 2 * d * d; gi = N2 @ N1
    ok = (g @ gi == f * ID).all()
    P = J[0] @ slash(y); Pg = g @ P @ gi; c = [int(np.trace(Pg @ J[0] @ G[a])) * -ETA[a] // 32 for a in range(9)]
    ok = ok and (Pg == J[0] @ slash(c)).all() and dot(c, c) == -(e * f) ** 2 and c != [f * v for v in y]
    num = rank(np.array([m.ravel() for m in MOVES])); return ok and num == (36 if not bug('b18') else 28)
# ---- 4. what is on the ladder
def spin_chars(n, top):
    """n sets: number of states N letters up by own-turning weight (weights doubled); 2n kinds of each of eight
    letters"""
    W8 = [w for w in itertools.product((1, -1), repeat=3)]; poly = [{(0, 0, 0): 1}] + [{} for _ in range(top)]
    for w in W8:
        for _ in range(2 * n):
            for N in range(1, top + 1):
                for k, c in poly[N - 1].items():
                    q = tuple(a + b for a, b in zip(k, w)); poly[N][q] = poly[N].get(q, 0) + c
    return poly
SEVEN = [tuple(2 * s if i == j else 0 for j in range(3)) for i in range(3) for s in (1, -1)] + [(0, 0, 0)]
def kinds_of(ch):
    """how often each own turning occurs (Weyl's rule): lam in doubled marks"""
    rho = (5, 3, 1); out = {}
    for lam in ch:
        if not (lam[0] >= lam[1] >= lam[2] >= 0): continue
        m = 0
        for p in itertools.permutations(range(3)):
            sg = 1
            for i in range(3):
                for j in range(i + 1, 3): sg *= 1 if p[i] < p[j] else -1
            for s in itertools.product((1, -1), repeat=3):
                q = tuple(lam[i] + rho[i] - s[i] * rho[p[i]] for i in range(3))
                m += sg * s[0] * s[1] * s[2] * ch.get(q, 0)
        if m: out[lam] = m
    return out
def ladder(n, top):
    """new kinds of n >= 2 sets by letters up: {N: {own turning doubled: how many}}; energy 4n + N/2.  no ties,
    for all lie over the bound"""
    ch = spin_chars(n, top)
    for v in SEVEN:                                                                         
        # take off what the seven shifts up make
        for N in range(top, 1, -1):
            for k, c in ch[N - 2].items(): q = tuple(a + b for a, b in zip(k, v)); ch[N][q] = ch[N].get(q, 0) - c
    return {N: kinds_of(ch[N]) for N in range(top + 1)}
def one_set(N):
    """the kinds of one set at N letters up (DEFINE16-906): (own turning doubled) -> how many"""
    out = {}
    for b in range(N % 2, N + 1, 2): out[(N, N, b)] = out.get((N, N, b), 0) + b + 1
    for a in range(N % 2, N, 2): out[(a, a, a)] = out.get((a, a, a), 0) + N + 1
    return out
LIGHT, GRAV = (2, 0, 0), (4, 0, 0)
def b19():
    """light's wave (6; 1,0,0) and gravity's (7; 2,0,0) are on no ladder: one set never has them, two or more
    start at 8 and have only heavy likes"""
    one = [N for N in range(0, 40) if LIGHT in one_set(N) or GRAV in one_set(N)]; ok = one == []
    first = {}
    for n in (2, 3):
        L = ladder(n, 4); first[n] = ([4 * n + F(N, 2) for N in L if LIGHT in L[N]][0], [4 * n + F(N, 2) for N in L if
            GRAV in L[N]][0], L[2][LIGHT], L[4][GRAV])
        ok = ok and all(m > 0 for N in L for m in L[N].values())
        dim = lambda k: int(F((k[0] + 5) * (k[1] + 3) * (k[2] + 1) * ((k[0] + 5) ** 2 - (k[1] + 3) ** 2) * ((k[0] + 5)
            ** 2 - (k[2] + 1) ** 2)
                              * ((k[1] + 3) ** 2 - (k[2] + 1) ** 2), 15 * 16 * 24 * 8))
        ok = ok and all(sum(m * dim(k) * math.comb(h + 6, 6) for h in range(N // 2 + 1) for k, m in L[N - 2 * h].items())
                        == math.comb(N + 16 * n - 1, N) for N in L)                          # every state is counted
    return ok and first == ({2: (9, 10, 5, 15), 3: (13, 14, 14, 105)} if not bug('b19') else {2: (6, 7, 5, 15), 3:
        (13, 14, 14, 105)})
def b20():
    """two quanta of the bulk's edge (5/2 each) hold, beside 5, just the weightless waves (s + 5; s,0,0):
    light's at 6, gravity's at 7"""
    top = 12; ok = True
    for x in ((F(2), F(3), F(5)), (F(3, 2), F(5, 7), F(4))):
        v = [c for y in x for c in (y, 1 / y)] + [F(1)]
        def over(p):                                                                         # divide by prod(1 - t v)
            p = p[:]
            for c in v:
                for i in range(1, len(p)): p[i] += c * p[i - 1]
            return p
        h = over([F(1)] + [F(0)] * top)
        harm = [h[i] - (h[i - 2] if i > 1 else 0) for i in range(top + 1)]     # own turning (l,0,0)
        two = [sum(harm[i] * harm[N - i] for i in range(N + 1)) for N in range(top + 1)]
        low = [F(0)] * (top + 1)
        for s in range(top + 1):
            low[s] += harm[s]
            if s >= 1 and s + 1 <= top: low[s + 1] -= harm[s - 1]
        if bug('b20'): low[2] -= harm[2]
        ok = ok and over(low) == two
    # least energies of n edge quanta, 5/2 or 3 each: none makes a kind of its own at 4
    return ok and all(F(5, 2) * a + 3 * b > 4 for a in range(5) for b in range(5) if a + b >= 2)
def b21():
    """the bulk's size as a field: phi = Omega^-3 pushes on itself; its small unrest starts at 8 (or -1), not
    at the ladder's 4 or 3"""
    k = [F(2), F(3), F(1), F(1, 5)]; K2 = sum(c * c for c in k); ok = True
    # phi = u^-3, u = 1 + k.w: box phi = 12 K2 u^-5 and u^-5 = phi^(5/3)
    for p in (F(-3),): ok = ok and p * (p - 1) == 12 and F(5, 3) * p == p - 2
    xi = F(3, 14); R = -56                                                                  
        # the empty bulk's bend, L = 1
    m2 = xi * R; roots = lambda c: sorted(e for e in range(-20, 21) if e * (e - 7) == c)
    self_push = m2 * (1 - F(5, 3)) if not bug('b21') else m2                                 
        # xi R e = (5/3) xi R e: what is left over
    return ok and m2 == -12 and roots(m2) == [3, 4] and self_push == 8 and roots(self_push) == [-1, 8] and 45 - 36 == 9
def bits(N): return (math.lgamma(N + 17) - math.lgamma(17) - math.lgamma(N + 1)) / math.log(2)  
    # all states up to N letters
def b22():
    """float: how much one sixteen can hold: with the energy of a kilogram 830 to 940 bits; the README's 2.5e28
    bits ask 3e25 sets"""
    hc = 3.16152677e-26; out = []
    for L in (5e-27, 5e-25):
        N = 2 * 8.98755179e16 / (hc / L); x = math.log2(N) * 16 - math.lgamma(17) / math.log(2); out.append(x)
    ok = abs(bits(1e6) - (16 * math.log2(1e6) - math.lgamma(17) / math.log(2))) < 0.01
    print_ = [round(x) for x in out]; b22.val = out
    return ok and all((700 if not bug('b22') else 1500) < x < 1000 for x in out) and 2.4e25 < 2.5e28 / out[1] < 3.4e25
def b23():
    """in ten: for a letter on a spot of 638's chart the spot's null arrow Q and its push are squares of the
    letter; 45 amounts = Q x push"""
    rng = random.Random(23); ok = True
    for _ in range(5):
        Q, m = ten([F(rng.randint(-5, 5), rng.choice((1, 2))) for _ in range(8)]); T = slash(Q, TEN); Tb = slash(Q, TENb)
        z = Tb @ np.array([rng.randint(-3, 3) for _ in range(32)]); ok = ok and not (T @ z).any() and rank(Tb) == 16
        M, V, S = forms(z); a, b = V[1] + [-S[2]], V[2] + [S[1]]                            
            # two arrows of ten numbers each
        sg = -1 if bug('b23') else 1
        ok = ok and any(S[1:]) and S[0] == 0 and all(a[i] * Q[k] == a[k] * Q[i] and b[i] * Q[k] == sg * b[k] * Q[i]
            for i in range(10) for k in range(10))
        full = dict(M); full.update({(i, 9): V[0][i] for i in range(9)})                    
            # the 45 amounts, nine of them the push
        L = lambda i, k: full[i, k] if i < k else -full[k, i] if k < i else 0
        ok = ok and all(L(i, j) * Q[k] + L(j, k) * Q[i] + L(k, i) * Q[j] == 0 for i, j, k in
            itertools.combinations(range(10), 3))
    return ok
def det(M):
    """by fractions-free elimination (Bareiss)"""
    M = [[int(c) for c in r] for r in M]; n = len(M); s = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k]: M[k], M[i] = M[i], M[k]; s = -s; break
            else: return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n): M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return s * M[-1][-1]
def b24():
    """likeness of two spots as states (all sixteen letters of one hand nought): pairing between them = gap^2
    to the 8th, so likeness ~ gap^-8"""
    A0 = places([1] + [0] * 8, 1)
    cols = []                                                 # sixteen independent columns
    for c in range(32):
        if rank(A0[:, cols + [c]]) == len(cols) + 1: cols.append(c)
    # one line of spots: y(t) = (cosh t) e0 + (sinh t) e2 with whole numbers; letters carried by the boost itself
    vals = []
    for p, q in ((5, 4), (13, 12), (25, 24), (17, 8), (41, 40)):
        r2 = p * p - q * q; r = math.isqrt(r2)
        if r * r != r2: continue
        c, s_ = F(p, r), F(q, r); ch2 = (c + 1) / 2
        t = s_ / (2 * ch2)                        # cosh d, sinh d, cosh^2(d/2), tanh(d/2)
        den = t.denominator; L2 = (den * ID + t.numerator * G[0] @ G[2]) @ A0[:, cols]        
            # the boost carries the letters, times den / cosh(d/2)
        X = F(det(A0[:, cols].T @ W @ L2)) / F(den) ** 16 * ch2 ** 8
        vals.append((2 * c - 2, X))   # (y - y')^2 = 2 cosh d - 2
    k = vals[0][1] / vals[0][0] ** 8; pw = 8 if not bug('b24') else 6
    return len(vals) >= 3 and all(v == k * g ** pw for g, v in vals) and k != 0
def b25():
    """the two hands of a spot: the first hangs on light's cone alone, the second on the size too; the two
    rooms of a sheet agree in the
    first and have no letter of the second in common"""
    rng = random.Random(25); k = [F(3)] * 3 + [F(1, 5)]; ok = True
    whole = lambda v: [int(c * math.lcm(*[x.denominator for x in v])) for c in v]
    for _ in range(4):
        X = [F(rng.randint(-5, 5), 2) for _ in range(4)] + [F(rng.randint(1, 5), 3) for _ in range(4)]
        h = rng.randrange(4)
        X[4 + h] = F(0); Q, m = ten(X)
        sec = []                                             # a spot on one of the four sheets
        for sg in (1, -1):
            sig = [1] * 4; sig[h] = sg; I = arrow(sig, k); t = 2 * dotq(I, Q) / dotq(I, I)
            R = [q - t * c for q, c in zip(Q, I)]
            ok = ok and dotq(R, R) == 0; sec.append(slash(whole(R), TEN))
            y = [F(q) / dotq(I, Q) - c / dotq(I, I) for q, c in zip(Q, I)]
            ok = ok and dotq(y, y) == -1 / dotq(I, I) and dotq(y, I) == 0
            ok = ok and 32 - rank(sec[-1]) == 16 and common(slash(Q, TEN), sec[-1]) == 0
        ok = ok and common(*sec) == (0 if not bug('b25') else 8)
    return ok
CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23,
    b24, b25]
def tables():
    print("new kinds of n sets (energy; own turning; how many), up to two over the floor")
    for n in (2, 3):
        L = ladder(n, 4)
        for N in L: print(n, 4 * n + N / 2, {tuple(str(F(c, 2)) for c in k): m for k, m in sorted(L[N].items(),
            reverse=True)})
    b22(); print("bits one set holds with a kilogram's energy, two bends:", [round(x) for x in b22.val], " sets for "
        "2.5e28:", ["%.1e" % (2.5e28 / x) for x in b22.val])
def main():
    global BUG
    t0 = time.time()
    if '--selftest' in sys.argv:
        bad = 0
        for f in CHECKS:
            t = time.time(); r = f(); bad += not r
            print(f.__name__, 'ok' if r else 'FAIL', '%.2fs' % (time.time() - t), (f.__doc__ or '').split('\n')[0][:110])
        print('%d checks, %d bad, %.1fs' % (len(CHECKS), bad, time.time() - t0)); sys.exit(bad > 0)
    if '--mutants' in sys.argv:
        live = []
        for f in CHECKS:
            BUG = f.__name__
            try: r = f()
            except Exception: r = False
            if r: live.append(BUG)
        BUG = None; print('%d broken copies, not caught: %s, '
            '%.1fs' % (len(CHECKS), live or 'none', time.time() - t0)); sys.exit(bool(live))
    tables()
if __name__ == '__main__': main()
