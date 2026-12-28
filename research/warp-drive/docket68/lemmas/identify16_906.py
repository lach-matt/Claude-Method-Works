#!/usr/bin/env python3
"""Item 906, identify: what has the sixteen pairs? The sums behind IDENTIFY16-906.md (own code, numpy only).
  python3 identify16_906.py --selftest   runs i1 to i20; whole numbers throughout, ranks modulo a prime
  python3 identify16_906.py --mutants    breaks each check once and asks that it fails
Nine directions of the bent bulk of eight: 0..8, those in TIMES count minus. Letters: a half-turn thing's numbers."""
import sys, os, itertools, time
from fractions import Fraction as Fr
import numpy as np
P = 1000003
HERE = os.path.dirname(os.path.abspath(__file__))
def I(n): return np.eye(n, dtype=np.int64)

# ---------- whole-number algebra
def echelon(A, p=P):
    A = np.array(A, dtype=np.int64) % p; r = 0; piv = []; m, n = A.shape
    for c in range(n):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r] = A[r] * pow(int(A[r, c]), p - 2, p) % p
        rows = np.nonzero(A[:, c])[0]; rows = rows[rows != r]
        A[rows] = (A[rows] - np.outer(A[rows, c], A[r])) % p
        piv.append(c); r += 1
        if r == m: break
    return A, piv
def rank(A): return len(echelon(A)[1])
def null(A):
    E, piv = echelon(A); n = E.shape[1]; out = []
    for f in [c for c in range(n) if c not in piv]:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for i, c in enumerate(piv): v[c] = (-E[i, f]) % P
        v[v > P // 2] -= P; out.append(v)
    return out
def commutant(gen):
    n = gen[0].shape[0]; J = I(n)
    return [v.reshape(n, n) for v in null(np.vstack([np.kron(J, A.T) - np.kron(A, J) for A in gen]))]
def forms(gen, sign):
    n = gen[0].shape[0]; J = I(n)
    idx = [(i, j) for i in range(n) for j in range(i if sign > 0 else i + 1, n)]
    B = np.zeros((n * n, len(idx)), dtype=np.int64)
    for k, (i, j) in enumerate(idx):
        B[i * n + j, k] = 1
        if i != j: B[j * n + i, k] = sign
    return [(B @ v).reshape(n, n) for v in null(np.vstack([(np.kron(A.T, J) + np.kron(J, A.T)) @ B for A in gen]))]

# ---------- nine real 16 x 16 tables that square to one and anticommute
s0, s1, s3 = I(2), np.array([[0, 1], [1, 0]]), np.diag([1, -1]); ep = np.array([[0, 1], [-1, 0]])
def kr(*l):
    o = I(1)
    for a in l: o = np.kron(o, a)
    return o
LAM = [kr(ep, ep, ep), kr(s0, s1, ep), kr(s0, s3, ep), kr(s1, ep, s0), kr(s3, ep, s0), kr(ep, s0, s1), kr(ep, s0, s3)]
G9 = [np.kron(ep, l) for l in LAM] + [np.kron(s1, I(8)), np.kron(s3, I(8))]
def wide(k, M):
    """M times i^k as a real table twice as wide"""
    return np.kron([s0, -ep, -s0, ep][k % 4], M)
PAIRS = [(a, b) for a in range(9) for b in range(a + 1, 9)]
def moves(times):
    """twice the 36 moves on the 32 real letters"""
    return {(a, b): wide((a in times) + (b in times), G9[a] @ G9[b]) for a, b in PAIRS}
TIMES = (0, 1)
_c = {}
def base():
    if not _c:
        R = moves(TIMES); gen = [R[(a, a + 1)] for a in range(8)]
        w = forms(gen, -1); com = commutant(gen)
        _c.update(R=R, gen=gen, w=w, com=com)
    return _c['R'], _c['gen'], _c['w'], _c['com']
def kind(gen):
    """real, complex or fourfold letters: signs of tr(x x) on all that commutes"""
    C = commutant(gen); T = np.array([[int(np.trace(a @ b)) for b in C] for a in C], dtype=float)
    ev = np.linalg.eigvalsh(T); return int((ev > 1e-6).sum()), int((ev < -1e-6).sum())

# ---------- the checks; each takes brk (False, or True for the broken copy)
def i1(brk):
    "least set: 32 numbers, one pairing, three partner moves, no half of it alone; the 36 sit among 528 moves"
    R, gen, w, com = base()
    if brk: gen = gen[:7]; w = forms(gen, -1); com = commutant(gen)
    ok = len(com) == 4 and len(w) == 1 and len(forms(gen, 1)) == 3 and kind(gen) == (1, 3)
    W = w[0]; quad = [W @ R[k] for k in PAIRS]
    ok &= all((q == q.T).all() for q in quad) and rank(np.array([q.ravel() for q in quad])) == 36
    part = len(com) - rank(np.array([(c.T @ W + W @ c).ravel() for c in com]))
    return ok and part == 3 and 32 * 33 // 2 == 528
def i2(brk):
    "one table of brackets for the bulk's 36 and the closed form's 36, but for the two minus signs; 22 and 14, " \
        "or 36 and 0"
    def test(times, eta):
        R = moves(times); d = lambda a, b: eta[a] if a == b else 0
        def M(a, b):
            if a == b: return np.zeros((32, 32), dtype=np.int64)
            return R[(a, b)] if a < b else -R[(b, a)]
        good = all((M(a, b) @ M(c, e) - M(c, e) @ M(a, b) == 2 * (d(b, c) * M(a, e) - d(a, c) * M(b, e)
                   - d(b, e) * M(a, c) + d(a, e) * M(b, c))).all() for a, b in PAIRS for c, e in PAIRS)
        rnd = sum((R[k] @ R[k] == -I(32)).all() for k in PAIRS)
        return good, rnd
    e27 = [-1, -1] + [1] * 7
    return test((0,) if brk else TIMES, e27) == (True, 22) and test((), [1] * 9) == (True, 36)
def i3(brk):
    "one whole round turns the letters' sign and brings an arrow home"
    R, *_ = base(); M = R[(2, 3)]                          # exp(t M/2) = cos(t/2) + M sin(t/2), as M M = -1
    letters = np.rint(np.cos(np.pi) * I(32) + np.sin(np.pi) * M).astype(int)
    a = np.zeros((9, 9)); a[2, 3], a[3, 2] = 1, -1
    r = 2 * np.pi * (0.5 if brk else 1); arrow = I(9) + np.sin(r) * a + (1 - np.cos(r)) * a @ a
    return (M @ M == -I(32)).all() and (letters == -I(32)).all() and np.allclose(arrow, I(9))
def i4(brk):
    "what the 36 see of the letters: 28 numbers, 26 of them paired; 13 + 1 + 2 = 16"
    R, gen, w, com = base(); W = w[0]; rng = np.random.default_rng(7)
    z = rng.integers(-60, 60, 32)
    if brk: z[1:] = 0
    g = np.array([W @ R[k] @ z for k in PAIRS]) % P; Wi = -W
    if not (W @ W == -I(32)).all(): return False
    part = [c for c in com if ((c.T @ W + W @ c) == 0).all()]
    g3 = np.vstack([g] + [(W @ c @ z % P)[None] for c in part])
    see, paired, al = rank(g), rank(g @ Wi % P @ g.T % P), rank(g3)
    return (see, paired, al, len(part)) == (28, 26, 30, 3) and paired // 2 + 1 + (see - paired) == 16
def rot(n, a, b):
    m = np.zeros((n, n), dtype=np.int64); m[a, b] = 1; m[b, a] = -1; return m
def orbit(n, l):
    X = sum(v * rot(n, 2 * i, 2 * i + 1) for i, v in enumerate(l))
    B = [rot(n, a, b) for a in range(n) for b in range(a + 1, n)]
    return rank(np.array([(X @ b - b @ X).ravel() for b in B])) // 2
def i5(brk):
    "a body in the bulk: 7 pairs at rest in itself, 12, 15, 16 when it tumbles in one, two, three planes; 13 if alike"
    got = [orbit(9, l) for l in ([9, 0, 0, 0], [9, 1, 0, 0], [9, 1, 2, 0], [9, 1, 2, 2 if brk else 3], [9, 2, 2, 2])]
    return got == [7, 12, 15, 16, 13] and (orbit(5, [9, 0]), orbit(5, [9, 1])) == (3, 4) and (36 - 4) // 2 == 16
def i6(brk):
    "under our plane with its depth (fifteen moves) the letters are four like quanta: the moves beside them are " \
        "all turns, 16"
    R, gen, w, com = base(); W = w[0]; top = 6 if brk else 5
    C = commutant([R[(a, a + 1)] for a in range(top)])
    keep = [sum(int(x) * c for x, c in zip(v, C)) for v in null(np.array([(c.T @ W + W @ c).ravel() for c in C]).T)]
    T = np.array([[int(np.trace(a @ b)) for b in keep] for a in keep], dtype=float); ev = np.linalg.eigvalsh(T)
    en = W @ R[(0, 1)]; pos = len(set(np.sign(np.linalg.eigvalsh(en.astype(float))))) == 1
    return len(C) == 32 and len(keep) == 16 and (ev < -1e-6).all() and pos

# ---------- the ladder of single things, step by step (whole numbers)
OCC = list(itertools.product((0, 1), repeat=3)); IX = {o: i for i, o in enumerate(OCC)}
def hop(i, up):
    m = np.zeros((8, 8), dtype=np.int64)
    for o in OCC:
        if o[i] == (0 if up else 1):
            q = list(o); q[i] = 1 - q[i]; m[IX[tuple(q)], IX[o]] = (-1) ** sum(o[:i])
    return m
def ladder_tools():
    V = [hop(0, 1), hop(1, 1), hop(2, 1), hop(0, 0), hop(1, 0), hop(2, 0), np.diag([(-1) ** sum(o) for o in OCC])]
    turns = [V[i] @ V[j] - V[j] @ V[i] for i in range(7) for j in range(i + 1, 7)]
    C = forms(turns, 1); assert len(C) == 1 and not forms(turns, -1)
    K = [C[0] @ v for v in V]; assert all((k == -k.T).all() for k in K)
    return K, [V[0] @ V[4], V[1] @ V[5], V[2] @ V[6]]
WT = [tuple(2 * x - 1 for x in o) for o in OCC]
def comps(n, k):
    if k == 1: yield (n,); return
    for a in range(n + 1):
        for r in comps(n - a, k - 1): yield (a,) + r
def states(N, lam):
    if (N + lam[3]) % 2 or abs(lam[3]) > N: return []
    def table(n):
        T = {}
        for c in comps(n, 8): T.setdefault(tuple(sum(c[a] * WT[a][k] for a in range(8)) for k in range(3)), []).append(c)
        return T
    A, B = table((N + lam[3]) // 2), table((N - lam[3]) // 2)
    return [c + d for w, l in A.items() for c in l for d in B.get(tuple(lam[k] - w[k] for k in range(3)), [])]
def lowest(N, lam, K, up):
    """how many single things begin at step N with turning lam/2 and mark lam[3]/2: none lower, topmost of their kind"""
    B = states(N, lam)
    if not B: return 0
    row, ent = {}, []
    def put(tag, f, c, v): ent.append((row.setdefault((tag, tuple(f)), len(row)), c, v))
    for c, e in enumerate(B):
        for t, k in enumerate(K):
            for a, b in zip(*np.nonzero(k)):
                if e[a] and e[b + 8]:
                    f = list(e); f[a] -= 1; f[b + 8] -= 1; put(t, f, c, int(k[a, b]) * e[a] * e[b + 8])
        for t, g in enumerate(up):
            for s in (0, 8):
                for b, a in zip(*np.nonzero(g)):
                    if e[a + s]:
                        f = list(e); f[a + s] -= 1; f[b + s] += 1; put(10 + t, f, c, int(g[b, a]) * e[a + s])
        for a in range(8):
            if e[a + 8]:
                f = list(e); f[a + 8] -= 1; f[a] += 1; put(20, f, c, e[a + 8])
    M = np.zeros((max(1, len(row)), len(B)), dtype=np.int64)
    for r, c, v in ent: M[r, c] += v
    return len(B) - rank(M)
def i7(brk):
    "the ladder: 4 no turning; 4 1/2 half-turn, twofold; 5 ...; no light (6), no gravity (7), no weightless hand (3 1/2)"
    K, up = ladder_tools()
    if brk: up = up[:2]
    got = {}
    for N in range(5):
        for l in itertools.product(range(N + 1), repeat=3):
            if l[0] >= l[1] >= l[2] and all((x - N) % 2 == 0 for x in l):
                for m in range(N % 2, N + 1, 2):
                    n = lowest(N, l + (m,), K, up)
                    if n: got[(N, l, m)] = n
    want = {(0, (0, 0, 0), 0), (1, (1, 1, 1), 1), (2, (0, 0, 0), 2), (2, (2, 2, 0), 0), (2, (2, 2, 2), 2),
            (3, (1, 1, 1), 3), (3, (3, 3, 1), 1), (3, (3, 3, 3), 3), (4, (0, 0, 0), 4), (4, (2, 2, 2), 4),
            (4, (4, 4, 0), 0), (4, (4, 4, 2), 2), (4, (4, 4, 4), 4)}
    light = any((4, (2, 0, 0), m) in got for m in range(5))
    grav = sum(lowest(6, (4, 0, 0, m), K, up) for m in (0, 2, 4, 6))
    return set(got) == want and set(got.values()) == {1} and not light and grav == 0 and Fr(7, 2) < 4
def i8(brk):
    "split by the count, up against down: the 22 that keep rest never mix the two halves, the 14 others always do"
    R, gen, w, com = base(); W = w[0]; H = R[(0, 1)]
    T = next(c for c in com if ((c.T @ W + W @ c) == 0).all() and (c @ c == -I(32)).all()); S = H @ T
    if brk: S = np.kron(s0, G9[8])                         # the sheet's split instead
    ok = (S @ S == I(32)).all() and int(np.trace(S)) == 0 and (W @ S == S @ W).all() and (W @ H == H @ W).all()
    keep = [k for k in PAIRS if (R[k] @ S == S @ R[k]).all()]
    cross = [k for k in PAIRS if (R[k] @ S == -S @ R[k]).all()]
    return ok and len(keep) == 22 and len(cross) == 14 and all((R[k] @ R[k] == -I(32)).all() for k in keep) \
        and all((R[k] @ R[k] == I(32)).all() for k in cross) and all((R[k] @ T == T @ R[k]).all() for k in PAIRS)
def i9(brk):
    "and how much: after a boost by D, any way, and any turn, each of the eight up pairs has unrest cosh D"
    R, gen, w, com = base(); W = w[0]; H = R[(0, 1)]
    T = next(c for c in com if ((c.T @ W + W @ c) == 0).all() and (c @ c == -I(32)).all()); S = H @ T
    if brk: S = np.kron(s0, G9[8])                         # the sheet's split: a step along the sheet shares nothing
    up = null(S - I(32)); U = np.array(up)
    def show(X, s, c, m):                                   # g = (c + s X)/m, c c - s s = m m ; V = g g^T
        g = c * I(32) + s * X; V = g @ g.T
        A = U @ V @ U.T; B = U @ U.T; ch = c * c + s * s    # V on the up half is ch/m^2 times the rest's
        return (A == ch * B).all() and (c * c - s * s == m * m)
    X = R[(0, 2)]; Y = 3 * R[(0, 2)] + 4 * R[(1, 5)]        # a step one way; a push another way, mixed 3 : 4
    ok = all((R[k] @ R[k] == I(32)).all() for k in ((0, 2), (1, 5)))
    ok &= show(X, 3, 5, 4) and show(R[(1, 8)], 5, 13, 12)
    Z = 3 * R[(0, 2)] + 4 * R[(0, 7)]; ok &= (Z @ Z == 25 * I(32)).all()
    g = 5 * 5 * I(32) + 3 * Z; V = g @ g.T; ok &= ((U @ V @ U.T) == (625 + 225) * (U @ U.T)).all()
    q = 5 * I(32) + 3 * X; t = 4 * I(32) + 3 * R[(2, 6)]; h = t @ q; V = h @ h.T
    ok &= ((U @ V @ U.T) == 25 * 34 * (U @ U.T)).all()
    return ok and len(up) == 16 and Fr(5, 4) ** 2 + Fr(3, 4) ** 2 == Fr(34, 16)      # cosh D from cosh, sinh of D/2
def hand_letters(t):
    """one hand's 28 turns in eight directions, t of them like time, as 16 real numbers"""
    def low(M): return M[:8, :8]
    gen = []
    for a in range(7): gen.append(np.kron([s0, -ep, -s0][(a < t) + (a + 1 < t)], low(G9[a] @ G9[a + 1])))
    return gen
def i10(brk):
    "an arrow and the two hands are of one size, eight, only if none, four or all of the eight count as time"
    ks = [kind(hand_letters(t)) for t in range(9)]
    name = {(3, 1): 'real', (1, 1): 'two', (1, 3): 'four'}
    got = [name.get(k, '?') for k in ks]
    want = ['real', 'two', 'four', 'two', 'real', 'two', 'four', 'two', 'real']
    if brk: want[2] = 'real'
    return got == want
def i11(brk):
    "two like bodies are never the two hands: like things can be turned into one another beside the 28, the hands can't"
    arrow = [2 * rot(8, a, a + 1) for a in range(7)]
    up = [(G9[a] @ G9[a + 1])[:8, :8] for a in range(7)]; dn = [(G9[a] @ G9[a + 1])[8:, 8:] for a in range(7)]
    def join(A, B): return len(commutant([np.block([[x, 0 * x], [0 * x, y]]) for x, y in zip(A, B)]))
    # G9[7] is off the diagonal: the eighth direction; turns with it keep the two halves too
    ok = all((G9[a] @ G9[b])[:8, 8:].any() == False for a in range(8) for b in range(8))
    return ok and (join(arrow, arrow), join(up, dn), join(arrow, up)) == (4, 4 if brk else 2, 2)
def i12(brk):
    "one hand of eight = our left x a pair + our right x another pair; just the sixteen mixed turns change our hand"
    ours, out = ((0, 2, 3, 4), (5, 6, 7, 8)) if not brk else ((0, 2, 3), (4, 5, 6, 7, 8))
    pr = lambda l: (lambda o: [o := o @ G9[a] for a in l][-1])(I(16))
    g5, go = pr(ours), pr(out)
    inn = [(a, b) for l in (ours, out) for a in l for b in l if a < b]; mix = [(a, b) for a in ours for b in out]
    cm = lambda A, B: (A @ B == B @ A).all(); an = lambda A, B: (A @ B == -B @ A).all()
    ok = len(inn) == 12 and len(mix) == 16 and all(cm(g5, G9[a] @ G9[b]) for a, b in inn)
    ok &= all(an(g5, G9[a] @ G9[b]) for a, b in mix)
    if not ok: return False
    a, b, c, d = out; hand8 = g5 @ go                       # the hand in eight; both signs of hand8 have 8 letters
    L3 = [G9[a] @ G9[b] + G9[c] @ G9[d], G9[a] @ G9[c] - G9[b] @ G9[d], G9[a] @ G9[d] + G9[b] @ G9[c]]
    R3 = [G9[a] @ G9[b] - G9[c] @ G9[d], G9[a] @ G9[c] + G9[b] @ G9[d], G9[a] @ G9[d] - G9[b] @ G9[c]]
    s = 1 if (L3[0] @ (I(16) + go) == 0).all() else -1
    ok &= all((x @ (I(16) + s * go) == 0).all() for x in L3) and all((x @ (I(16) - s * go) == 0).all() for x in R3)
    dim = lambda e, f: rank((I(16) + e * g5) @ (I(16) + f * go))
    shift = [G9[1] @ G9[k] for k in ours + out]             # direction 1 is the bend's own: the eight shifts
    return ok and all(dim(e, f) == 4 for e in (1, -1) for f in (1, -1)) and all(an(hand8, x) for x in shift) \
        and all(cm(hand8, G9[a] @ G9[b]) for a, b in inn + mix)
def forces():
    e = lambda a, b: rot(10, a, b); su3 = []
    for i in range(3):
        for j in range(i + 1, 3):
            su3 += [e(2 * i, 2 * j) + e(2 * i + 1, 2 * j + 1), e(2 * i, 2 * j + 1) - e(2 * i + 1, 2 * j)]
    su3 += [e(0, 1) - e(2, 3), e(2, 3) - e(4, 5)]
    wL = [e(6, 7) + e(8, 9), e(6, 8) - e(7, 9), e(6, 9) + e(7, 8)]
    Y = 3 * (e(6, 7) - e(8, 9)) + 2 * (e(0, 1) + e(2, 3) + e(4, 5))
    return su3, wL, Y
def i13(brk):
    "of the twelve moves of the known forces at most nine lie in a 36 that acts on the whole family: colour and charge"
    su3, wL, Y = forces(); F = su3 + wL + [Y]
    closed = rank(np.array([x.ravel() for x in F] + [(x @ y - y @ x).ravel() for x in F for y in F])) == 12
    stab = lambda v: 12 - rank(np.array([x @ v for x in F]))
    v4, v6 = np.zeros(10, dtype=int), np.zeros(10, dtype=int); v4[6] = 1; v6[0] = 1
    rng = np.random.default_rng(2); gen = [stab(rng.integers(-9, 9, 10)) for _ in range(5)]
    charge = [s * 3 * wL[0] + Y for s in (1, -1)]           # electric charge is weak + Y, in these units
    nine = all((x @ v4 == 0).all() for x in su3) and any((q @ v4 == 0).all() for q in charge)
    return closed and nine and stab(v4) == (12 if brk else 9) and stab(v6) == 7 and set(gen) == {4}
def family():
    """(colour marks, weak, Y, Q) of the sixteen: five half-steps with an even count of minus"""
    out = []
    for s in itertools.product((1, -1), repeat=5):
        if np.prod(s) != 1: continue
        c = s[:3]; wk = Fr(s[3] + s[4], 4); r = Fr(s[3] - s[4], 4); bl = Fr(-sum(c), 3)
        lone = len(set(c)) == 1
        out.append((None if lone else c, wk, r + bl / 2, wk + r + bl / 2))
    return out
def i14(brk):
    "one family with the other hand: sixteen kinds, just one of which none of the twelve touches; under the " \
        "nine it is even"
    f = family(); 
    if brk: f = [(c, w, y + Fr(1, 2), q) for c, w, y, q in f]
    dark = [k for k in f if k[0] is None and k[1] == 0 and k[2] == 0]
    q = sorted(k[3] for k in f); y = sorted(k[2] for k in f)
    want = sorted([Fr(0)] * 2 + [Fr(1), Fr(-1)] + [Fr(2, 3)] * 3 + [Fr(-2, 3)] * 3 + [Fr(1, 3)] * 3 + [Fr(-1, 3)] * 3)
    return len(f) == 16 and len(dark) == 1 and q == want and q == sorted(-x for x in q) and y != sorted(-x for x in
        y) and sum(y) == 0
def i15(brk):
    "the other fit, all twelve in the 36, has no letter that the weak force leaves alone: seen left hands only"
    a, b, c = 6, 7, 8
    W3 = [G9[a] @ G9[b], G9[b] @ G9[c], G9[a] @ G9[c]]
    if brk: W3 = [G9[a] @ G9[b] + G9[c] @ G9[5], G9[a] @ G9[c] - G9[b] @ G9[5], G9[a] @ G9[5] + G9[b] @ G9[c]]
    S = sum(x @ x for x in W3)                              # -4 x j(j+1): -3 on every letter means pairs only
    return (S == -3 * I(16)).all()
def i16(brk):
    "sixteen half-turn numbers are a push at light's speed in ten directions; in eight, a push with a weight"
    n = 8 if brk else 9
    T = sum(np.einsum('ij,kl->ijkl', g, g) for g in G9[:n]); T = T + T.transpose(0, 2, 1, 3) + T.transpose(0, 3, 2, 1)
    d = np.einsum('ij,kl->ijkl', I(16), I(16)); d = d + d.transpose(0, 2, 1, 3) + d.transpose(0, 3, 2, 1)
    rng = np.random.default_rng(3); z = rng.integers(-9, 9, 16); p = [int(z @ g @ z) for g in G9]
    m2 = int(z @ z) ** 2 - sum(x * x for x in p[:7])
    return (T == d).all() and m2 == p[7] ** 2 + p[8] ** 2 > 0
def i17(brk):
    "ways to swing in eight directions: gravity 20, light 6, one hand 4; passages: 16 less 4 ties = 12 with a " \
        "push; 28 less 7 + 1"
    D = 8 if not brk else 7
    return (D * (D - 3) // 2, D - 2, 2 ** ((D - 2) // 2 - 1)) == (20, 6,
        4) and 4 * 4 - 4 == 12 and 3 * 4 == 12 and 28 - 8 == 20
def i18(brk):
    "a like count: any thing moved by the table's 36, four amounts fixed, has sixteen pairs too"
    J = np.kron(ep, I(4)); B = []
    for i in range(8):
        for j in range(i, 8):
            q = np.zeros((8, 8), dtype=np.int64); q[i, j] = q[j, i] = 1; B.append(J @ q)
    X = J @ np.diag([1, 2, 3, 4 if not brk else 3] * 2)
    return len(B) == 36 and rank(np.array([(X @ b - b @ X).ravel() for b in B])) == 32
def i19(brk):
    "the lightest half-turn thing on the ladder: hbar/(c L), in GeV, and its reach L; L = 0.58 a, a = 9e-27; 8e-25 m"
    hbarc = 1.97327e-16                                     # GeV m
    w = [hbarc / (0.58 * a) for a in ((9e-27, 8e-25) if not brk else (9e-26, 8e-25))]
    return abs(w[0] / 3.8e10 - 1) < 0.02 and abs(w[1] / 4.3e8 - 1) < 0.02
def i20(brk):
    "the table of things: every row whole, and none passes all five asks"
    p = os.path.join(HERE, '..', 'IDENTIFY16-906.tsv')
    rows = [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8')]; h = rows[0]; rows = rows[1:]
    col = {k: i for i, k in enumerate(h)}
    if brk: rows[0][col['sixteen']] = rows[0][col['half_turn']] = rows[0][col['seen']] = 'yes'
    ok = len(rows) == 35 and all(len(r) == len(h) for r in rows) and [int(r[0]) for r in rows] == list(range(1, 36))
    return ok and not [r for r in rows if r[col['sixteen']] == r[col['half_turn']] == r[col['seen']] == 'yes']
CHECKS = [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, i13, i14, i15, i16, i17, i18, i19, i20]
def run(brk):
    good = 0; t0 = time.time()
    for f in CHECKS:
        try: r = bool(f(brk))
        except Exception as e: r = False if brk else print('   ', type(e).__name__, e) or False
        ok = (not r) if brk else r; good += ok
        print(f"{f.__name__:4s} {('caught' if ok else 'NOT CAUGHT') if brk else ('ok' if ok else 'FAILED')}  "
            f"{f.__doc__}")
    print(f"{good} of {len(CHECKS)} {'broken copies caught' if brk else 'checks passed'}; {time.time() - t0:.0f} s")
    return good == len(CHECKS)
if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('--selftest', '--mutants'): print(__doc__); sys.exit(2)
    sys.exit(0 if run(sys.argv[1] == '--mutants') else 1)
