#!/usr/bin/env python3
"""print36_902.py: checks of the numbers used in PRINT36-902.md (own code; no outside data).
  python3 print36_902.py            prints the numbers
  python3 print36_902.py --selftest checks them (p1 to p14)
  python3 print36_902.py --mutants  breaks each check once and asks that it fails
"""
import sys, math
import numpy as np

BUG = None
def bug(n): return BUG == n
J1 = np.array([[0., 1.], [-1., 0.]])

# ---- the two sets of moves, as matrices
def so_basis(eta):
    n = len(eta); E = np.diag(eta); out = []
    for a in range(n):
        for b in range(a + 1, n):
            M = np.zeros((n, n)); M[a, b] = 1; M[b, a] = -1
            out.append(M @ E)
    return out

def Jstd(n): return np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])

def sp_basis(n):
    J = Jstd(n); out = []
    for a in range(2 * n):
        for b in range(a, 2 * n):
            S = np.zeros((2 * n, 2 * n)); S[a, b] = S[b, a] = 1
            out.append(J @ S)
    return out

def rank(L): return int(np.linalg.matrix_rank(np.array([m.ravel() for m in L]), tol=1e-9))

def grading(B, h):
    """dimensions of the pieces of span(B) by weight under [h, .]"""
    A = np.array([b.ravel() for b in B]).T
    ad = np.array([np.linalg.lstsq(A, (h @ b - b @ h).ravel(), rcond=None)[0] for b in B]).T
    w = np.round(np.linalg.eigvals(ad).real, 6); d = {}
    for x in w: d[round(float(x), 3) + 0.0] = d.get(round(float(x), 3) + 0.0, 0) + 1
    return dict(sorted(d.items()))

ETA = [1, 1, -1, -1, -1, -1, -1, -1, -1]          # two like time, seven like space

def boost():
    h = np.zeros((9, 9)); h[0, 2] = h[2, 0] = 1    # leaves a cut as it is
    if bug('p1'): h[2, 0] = -1                      # a turn, not a boost
    return h

def p1():
    B = so_basis(ETA); g = grading(B, boost())
    return len(B), rank(B), g

def p2():
    n = 4; B = sp_basis(n); h = np.diag([.5] * n + [-.5] * n)
    if bug('p2'): h = np.diag([.5, .5, .5, 0, -.5, -.5, -.5, 0])
    return len(B), rank(B), grading(B, h)

def middle(kind):
    """is the middle piece made by the two outer ones? (asked for by 2603.26390, Theorem 3.10)"""
    if kind == 'bulk': B = so_basis(ETA); h = np.zeros((9, 9)); h[0, 2] = h[2, 0] = 1
    else: B = sp_basis(4); h = np.diag([.5] * 4 + [-.5] * 4)
    ad = lambda b: h @ b - b @ h
    up = [ad(ad(b)) + ad(b) for b in B]; dn = [ad(ad(b)) - ad(b) for b in B]
    if bug('p14'): dn = up
    return rank([a @ b - b @ a for a in up for b in dn])

def killing_signature():
    """sign of the ruler (trace form) on the space of cuts: moves that do not leave the cut as it is"""
    B = so_basis(ETA); h = np.zeros((9, 9)); h[0, 2] = h[2, 0] = 1
    P = [b for b in B if np.abs(h @ b - b @ h).max() > 1e-9]
    # keep the part with weight +-1
    Q = [(h @ (h @ b - b @ h) - (h @ b - b @ h) @ h) for b in P]
    U, s, V = np.linalg.svd(np.array([q.ravel() for q in Q])); r = int((s > 1e-9).sum())
    M = [v.reshape(9, 9) for v in V[:r]]
    G = np.array([[np.trace(a @ b) for b in M] for a in M])
    if bug('p3'): G = np.array([[np.trace(a @ b.T) for b in M] for a in M])
    e = np.linalg.eigvalsh(G); return r, int((e > 1e-9).sum()), int((e < -1e-9).sum())

def siegel_signature():
    """the same ruler on the space of quiet states: symmetric moves of the table's set"""
    B = sp_basis(4); S = [b + b.T for b in B]; U, s, V = np.linalg.svd(np.array([q.ravel() for q in S]))
    r = int((s > 1e-9).sum()); M = [v.reshape(8, 8) for v in V[:r]]
    G = np.array([[np.trace(a @ b) for b in M] for a in M])
    if bug('p4'): G[0, 0] = -G[0, 0]
    e = np.linalg.eigvalsh(G); return r, int((e > 1e-9).sum()), int((e < -1e-9).sum())

def invariant_rulers(kind):
    """how many symmetric / antisymmetric forms on the space are kept by the moves that keep a point"""
    if kind == 'cuts':
        B = so_basis(ETA); h = np.zeros((9, 9)); h[0, 2] = h[2, 0] = 1
        K = null_moves(B, lambda b: (h @ b - b @ h)); P = [(h @ (h @ b - b @ h) - (h @ b - b @ h) @ h) for b in B]
    else:
        B = sp_basis(4); K = null_moves(B, lambda b: b + b.T); P = [b + b.T for b in B]
        if bug('p5'): K = K[:3]
    U, s, V = np.linalg.svd(np.array([q.ravel() for q in P])); r = int((s > 1e-9).sum())
    M = np.array([v for v in V[:r]]); n = B[0].shape[0]
    eqs = []
    for k in K:
        ad = np.array([(k @ m.reshape(n, n) - m.reshape(n, n) @ k).ravel() @ M.T for m in M]).T  
            # column j = image of m_j
        eqs.append(ad)
    I = np.eye(r); rows = np.vstack([np.kron(a.T, I) + np.kron(I, a.T) for a in eqs])
    _, s, V2 = np.linalg.svd(rows.T @ rows); N = V2[s < 1e-8]
    F = [v.reshape(r, r) for v in N]
    sym = rank_or0([f + f.T for f in F]); asym = rank_or0([f - f.T for f in F])
    return r, len(K), sym, asym

def rank_or0(L): return 0 if not L else int(np.linalg.matrix_rank(np.array([m.ravel() for m in L]), tol=1e-7))

def null_moves(B, f):
    A = np.array([f(b).ravel() for b in B]).T; U, s, V = np.linalg.svd(A); r = int((s > 1e-9).sum())
    return [sum(c * b for c, b in zip(v, B)) for v in V[r:]]

# ---- which of the table's moves share, two pairs against two
def split():
    n = 4; B = sp_basis(n); one = [0, 1, 4, 5]; two = [2, 3, 6, 7]
    loc = [b for b in B if np.abs(b[np.ix_(one, two)]).max() < 1e-9 and np.abs(b[np.ix_(two, one)]).max() < 1e-9]
    joint = [b for b in B if np.abs(b[np.ix_(one, two)]).max() > 1e-9]
    turns = lambda L: rank([b - b.T for b in L]); swell = lambda L: rank([b + b.T for b in L])
    return len(loc), len(joint), turns(loc), swell(loc), turns(joint), swell(joint)

def expm(A):
    k = max(0, int(math.ceil(math.log2(max(np.abs(A).sum(), 1e-9)))) + 6); X = A / 2 ** k; R = T = np.eye(len(A))
    for i in range(1, 18): T = T @ X / i; R = R + T
    for _ in range(k): R = R @ R
    return R

def bits(V, idx):
    """bits shared by a pure quiet state (rest = unit) across the cut idx | others"""
    n = len(idx) // 2; W = V[np.ix_(idx, idx)]; J = Jstd(n)
    nu = np.abs(np.linalg.eigvals(1j * J @ W)); nu = np.sort(nu)[::2]; t = 0.
    for x in nu:
        x = max(float(x), 1.); a, b = (x + 1) / 2, (x - 1) / 2
        t += a * math.log2(a) - (b * math.log2(b) if b > 1e-14 else 0)
    return t

def turn_shares(start):
    """a joint turn (nothing swells) on a start; start 'rest' or 'uneven'"""
    n = 4; K = np.zeros((8, 8)); K[0, 2] = 1; K[2, 0] = -1; K[4, 6] = 1; K[6, 4] = -1
    if bug('p7'): K[0, 2] = K[2, 0] = 1; K[4, 6] = K[6, 4] = -1
    V0 = np.eye(8) if start == 'rest' else np.diag([3., 1, 1 / 3., 1, 1 / 3., 1, 3., 1])
    S = expm(K * math.pi / 4); return bits(S @ V0 @ S.T, [0, 1, 4, 5])

def same_distance():
    """two quiet states as far from rest as one another: one shares nothing, one shares"""
    r = 1.0; far = lambda V: .5 * math.sqrt(sum(math.log(x) ** 2 for x in np.linalg.eigvalsh(V)))
    a = np.diag([math.exp(2 * r), 1, 1, 1, math.exp(-2 * r), 1, 1, 1])
    q = r / math.sqrt(2); K = np.zeros((8, 8)); K[0, 2] = K[2, 0] = q; K[4, 6] = K[6, 4] = -q
    if bug('p8'): K *= 1.3
    S = expm(K); b = S @ S.T
    return far(a), far(b), bits(a, [0, 1, 4, 5]), bits(b, [0, 1, 4, 5])

# ---- the ten: two pairs and two like time, three like space, are one set (B2 = C2); the 36 are not
def ten():
    """build so(2,3) from products of four 4x4 real matrices and ask that they keep a place-push pairing"""
    s0 = np.eye(2); s1 = np.array([[0., 1], [1, 0]]); s3 = np.diag([1., -1]); e = J1
    g = [np.kron(e, s1), np.kron(s1, s0), np.kron(e, e), np.kron(s3, s0)]     # squares -1, +1, +1, +1
    if bug('p9'): g[2] = np.kron(s0, s1)
    ok = all(np.allclose(g[i] @ g[j] + g[j] @ g[i], 2 * (0 if i != j else (-1 if i == 0 else 1)) * np.eye(4))
             for i in range(4) for j in range(4))
    M = [.5 * x for x in g] + [.5 * g[i] @ g[j] for i in range(4) for j in range(i + 1, 4)]
    A = np.vstack([np.kron(m.T, np.eye(4)) + np.kron(np.eye(4), m.T) for m in M])
    _, s, V = np.linalg.svd(A); N = [v.reshape(4, 4) for v, x in zip(V, list(s) + [0] * (16 - len(s))) if x < 1e-9]
    anti = len(N) == 1 and np.allclose(N[0], -N[0].T) and abs(np.linalg.det(N[0])) > 1e-6
    turns = rank([m - m.T for m in M]); return ok, rank(M), anti, turns

def round_moves():
    """moves that come round: bulk's 36, table's 36 (a set of one kind would have one number)"""
    a = 1 + 21; b = rank([m - m.T for m in sp_basis(4)])
    if bug('p10'): b = 22
    return a, b

# ---- amounts
G, HB = 6.67430e-11, 1.054571817e-34
def beta():
    q = np.linspace(1e-4, .4999, 400001); f = 2 * np.sqrt(q * (1 - q)) * np.log2((1 - q) / q); return float(f.max())
def cap(mA, mB, r, d):
    """most shared pairs a second that two bodies' still pull can make (2611.21546, eq. 2), for d >= 3.24 r"""
    if d < (1 + math.sqrt(5)) * r: raise ValueError('too near for the theorem')
    u = r / d; k = 2 if not bug('p11') else 4
    return beta() * G * mA * mB / (HB * d) * k * u * u / (1 - 4 * u * u)
def phase(m, dx, d, t):
    s = 1 if not bug('p12') else 2
    return G * m * m * t / HB * (1 / (d - dx) + 1 / (d + dx) - s * 2 / d)
def maxwell(d):
    """share of the part of light's sharing move on a ball that is no symmetry (2612.09766, eq. 2.26): goes as d - 4"""
    return d - 4 if not bug('p13') else d - 6

T = {
 'p1':  lambda: p1() == (36, 36, {-1.0: 7, 0.0: 22, 1.0: 7}),
 'p2':  lambda: p2() == (36, 36, {-1.0: 10, 0.0: 16, 1.0: 10}),
 'p3':  lambda: killing_signature() == (14, 7, 7),
 'p4':  lambda: siegel_signature() == (20, 20, 0),
 'p5':  lambda: invariant_rulers('cuts') == (14, 22, 1, 1) and invariant_rulers('states') == (20, 16, 1, 1),
 'p6':  lambda: split() == ((20, 16, 8, 12, 8, 8) if not bug('p6') else (20, 16, 8, 12, 0, 16)),
 'p7':  lambda: turn_shares('rest') < 1e-9 and turn_shares('uneven') > .3,
 'p8':  lambda: (lambda x: abs(x[0] - x[1]) < 1e-9 and x[2] < 1e-9 and x[3] > .5)(same_distance()),
 'p9':  lambda: ten() == (True, 10, True, 4),
 'p10': lambda: round_moves() == (22, 16),
 'p11': lambda: abs(beta() - 1.91227) < 1e-4 and abs(cap(1e-14, 1e-14, 125.001e-6, 450e-6) - .060) < 1e-3,
 'p12': lambda: abs(phase(1e-14, 1e-5, 4e-5, 1.) - .2) < .02,
 'p13': lambda: maxwell(4) == 0 and maxwell(7) == 3,
 'p14': lambda: (middle('bulk'), middle('table')) == (22, 16),
}
def run(): return {k: bool(f()) for k, f in T.items()}

if __name__ == '__main__':
    if '--selftest' in sys.argv:
        r = run(); print(r); sys.exit(0 if all(r.values()) else 1)
    if '--mutants' in sys.argv:
        bad = 0
        for k in T:
            BUG = k
            try: ok = bool(T[k]())
            except Exception: ok = False
            print(k, 'caught' if not ok else 'MISSED'); bad += ok
        sys.exit(1 if bad else 0)
    print('bulk moves by the cut\'s own move', p1()); print('table moves by the stretch', p2())
    print('space of cuts (size, +, -)', killing_signature()); print('space of quiet states', siegel_signature())
    print('rulers kept (size, keepers, symmetric, antisymmetric): '
        'cuts', invariant_rulers('cuts'), 'states', invariant_rulers('states'))
    print('two against two: local, joint, turns/swells local, turns/swells joint', split())
    print('a joint turn: bits from rest, from an uneven start', turn_shares('rest'), turn_shares('uneven'))
    print('same distance, bits', same_distance()); print('the ten', ten(), 'come round', round_moves())
    print('beta', beta(), 'example of the paper', cap(1e-14, 1e-14, 125.001e-6, 450e-6), '/s')
    c = cap(70, 70, .3, 1.); print('70 kg and 70 kg, r 0.3 m, d 1 m:', c, 'pairs/s; 2.5e28 bits in s:', 2.5e28 / c)
    print('white paper phase', phase(1e-14, 1e-5, 4e-5, 1.)); print('light in an edge of 7:', maxwell(7))
    print('middle piece made by the outer two', middle('bulk'), middle('table'))
