#!/usr/bin/env python3
"""print16_906.py: checks of the counts and sums used in PRINT16-906.md (own code; no outside data).
  python3 print16_906.py            prints the numbers
  python3 print16_906.py --selftest checks them (q1 to q15)
  python3 print16_906.py --mutants  breaks each check once and asks that it fails
Sets of matrices are floating numbers from whole-number tables; ranks by singular values. Fractions where said.
"""
import sys, os, itertools
from fractions import Fraction as F
import numpy as np

BUG = None
def bug(n): return BUG == n
HERE = os.path.dirname(os.path.abspath(__file__))
s0 = np.eye(2); s1 = np.array([[0, 1], [1, 0]]); s3 = np.diag([1, -1]); s2 = np.array([[0, -1j], [1j, 0]])
def kr(*a):
    m = np.eye(1)
    for x in a: m = np.kron(m, x)
    return m

def oct8():
    """seven real antisymmetric 8 x 8 tables that anticommute and square to -1"""
    e = np.array([[0., 1], [-1, 0]]); a, b, c = s1.astype(float), s3.astype(float), s0
    return [kr(e, c, a), kr(e, c, b), kr(a, e, c), kr(b, e, c), kr(c, a, e), kr(c, b, e), kr(e, e, e)]

def nine():
    """nine real symmetric 16 x 16 tables that anticommute, square +1: the half-turn letters of nine directions"""
    out = [np.block([[np.zeros((8, 8)), E], [E.T, np.zeros((8, 8))]]) for E in oct8()]
    out.append(np.block([[np.zeros((8, 8)), np.eye(8)], [np.eye(8), np.zeros((8, 8))]]))
    out.append(np.diag([1.] * 8 + [-1.] * 8))
    return out

G9 = nine()
def clifford_ok(G): return all(np.allclose(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * np.eye(len(G[0])))
                               for a in range(len(G)) for b in range(len(G)))
def gam(sig):
    """tables for signs sig (+1 like space, -1 like time)"""
    return [G9[k] * (1 if s > 0 else 1j) for k, s in enumerate(sig)]
def pairs_of(G): return [G[a] @ G[b] / 2 for a in range(len(G)) for b in range(a + 1, len(G))]
def rank(L): return int(np.linalg.matrix_rank(np.array([np.asarray(m).ravel() for m in L]), tol=1e-8))
def closed(L):
    """do the brackets of a set lie in its span (over the complex numbers)?"""
    A = np.array([m.ravel() for m in L]).T; Q, _ = np.linalg.qr(A)
    for x, y in itertools.combinations(L, 2):
        v = (x @ y - y @ x).ravel()
        if np.linalg.norm(v - Q @ (Q.conj().T @ v)) > 1e-8: return False
    return True
def real(M):
    M = np.asarray(M); return np.block([[M.real, -M.imag], [M.imag, M.real]])
def null_dim(rows):
    s = np.linalg.svd(rows, compute_uv=False); return int(rows.shape[1] - (s > 1e-8 * s[0]).sum())
def commutant(L):
    n = len(L[0]); I = np.eye(n); N = np.zeros((n * n, n * n))
    for X in L:
        K = np.kron(X, I) - np.kron(I, X.T); N += K.T @ K
    return null_dim(N)
def forms(L, sign):
    """how many real pairings B with X^T B + B X = 0, B symmetric (+1) or antisymmetric (-1)"""
    n = len(L[0]); idx = [(i, j) for i in range(n) for j in range(i if sign > 0 else i + 1, n)]
    N = np.zeros((len(idx), len(idx)))
    for X in L:
        K = np.zeros((n * n, len(idx)))
        for k, (i, j) in enumerate(idx):                  # B = e_i e_j^T + sign e_j e_i^T
            M = np.zeros((n, n)); M[:, j] += X[i]; M[i] += X[j]
            if i != j: M[:, i] += sign * X[j]; M[j] += sign * X[i]
            K[:, k] = M.ravel()
        N += K.T @ K
    return null_dim(N)

BULK = [-1] + [1] * 7 + [-1]            # eight directions, one time; the ninth letter table stands for the second time

def q1():
    """in eight directions: eight single tables and 28 double ones are the 36, closed"""
    d = 7 if bug('q1') else 8
    G = gam(BULK)[:d]; L = [g / 2 for g in G] + pairs_of(G)
    return len(L), rank(L), closed(L), clifford_ok(G9)
def q2():
    """the 36 of two and seven on sixteen complex = 32 real numbers: what leaves them alone, what pairs them"""
    def one(sig):
        r = np.random.default_rng(36); G = gam(sig); S = [real(m) for m in pairs_of(G)]
        L = [sum(c * m for c, m in zip(r.normal(size=36), S)) for _ in range(2)]      # two such moves make all 36
        made = [L[0], L[1]]
        while rank(made) < 36: made = made + [x @ y - y @ x for x in made[:2] for y in made[-6:]]
        return L
    L = one([1] * 9 if bug('q2') else [-1, -1] + [1] * 7)
    return (commutant(L), forms(L, -1), forms(L, 1), len(L[0]), real_letters(L)), real_letters(one([1] * 9))
def real_letters(L):
    """can the letters be sixteen real ones? yes if something that leaves the 36 alone squares to plus one"""
    n = len(L[0]); I = np.eye(n); N = np.zeros((n * n, n * n))
    for X in L:
        K = np.kron(X, I) - np.kron(I, X.T); N += K.T @ K
    w, V = np.linalg.eigh(N); B = [V[:, k].reshape(n, n) for k in range(int((w < 1e-8 * w[-1]).sum()))]
    B = [b - np.trace(b) / n * I for b in B]
    g = np.linalg.eigvalsh(np.array([[np.trace(x @ y) for y in B] for x in B])); return bool((g > 1e-9).any())
def q3():
    """36 + 3 + 27 = 66: the moves of ten flat directions act on the same sixteen pairs, closed; one pairing"""
    S = [np.kron(m, s0) for m in pairs_of(G9)]; T = [np.kron(np.eye(16), s / 2) for s in (s1, s2, s3)]
    X = [np.kron(g, s) / 2 for g in G9 for s in (s1, s2, s3)]
    if bug('q3'): X = X[:-1]
    L = S + T + X; P = np.kron(np.eye(16), 1j * s2)
    keep = all(np.allclose(m.T @ P + P @ m, 0) for m in L)
    return len(S), len(T), len(X), rank(L), closed(L) if len(L) == 66 else False, keep, bool(np.allclose(P.T, -P))
def q4():
    """lowest energy of n free pairs, n/4, beside that of a weightless wave in d flat directions, d/2 - 1 (fractions)"""
    per = F(1, 2) if bug('q4') else F(1, 4)
    return {d: (n, n * per, F(d, 2) - 1) for d, n in ((3, 2), (4, 4), (6, 8), (10, 16), (7, 16), (8, 16))}
def q5():
    """sixteen real letters: the push is weightless in ten flat directions; in eight and seven its weight is the rest"""
    r = np.random.default_rng(906); worst = [0, 0, 0]; w8 = []
    for _ in range(200):
        l = r.normal(size=16); p0 = l @ l; p = [l @ g @ l for g in G9]
        if bug('q5'): p = p[:-1] + [0.]
        worst[0] = max(worst[0], abs(p0**2 - sum(x * x for x in p)) / p0**2)
        w8.append((p0**2 - sum(x * x for x in p[:7])) / p0**2)
    return worst[0] < 1e-12, min(w8) > 0
def q6():
    """places and pushes of a body with weight and any spin in such a bulk: (moves - rank)/2; beside half-turn pairs"""
    c = {4: (10, 2, 2), 5: (15, 3, 4), 8: (36, 4, 16)}
    return {k: ((m - (r if not bug('q6') else 0)) / 2, h) for k, (m, r, h) in c.items()}
def q7():
    """a boost of eight directions: on two arrows, and on a thing with two hands; is a hand real?"""
    G = gam(BULK)[:8]; B = G[0] @ G[1] / 2
    if bug('q7'): B = G[1] @ G[2] / 2 * 0
    hand = int((np.abs(np.linalg.eigvals(B)) > 1e-9).sum())
    b = np.zeros((8, 8)); b[0, 1] = b[1, 0] = 1; arrow = 2 * int((np.abs(np.linalg.eigvals(b)) > 1e-9).sum())
    hel = G[0]
    for g in G[1:]: hel = hel @ g
    w, V = np.linalg.eig(hel); one = V[:, np.abs(w - w[0]) < 1e-6]; Q, _ = np.linalg.qr(one)
    L = [real(Q.conj().T @ (G[a] @ G[a + 1] / 2) @ Q) for a in range(7)]
    arr = []
    for a in range(7):
        m = np.zeros((8, 8)); m[a, a + 1] = 1; m[a + 1, a] = 1 if a == 0 else -1; arr.append(m)
    return hand, arrow, Q.shape[1], commutant(L), commutant(arr)
def fock():
    a = []; z = s3; low = np.array([[0, 1], [0, 0]])
    for k in range(5): a.append(kr(*([z] * k + [low] + [s0] * (4 - k))))
    return a
def q8():
    """one family on ten letters-of-kind: which of the known twelve lie in the 36 that leave one of the ten alone"""
    gm = []
    for i in range(3):
        for j in range(3):
            if i < j:
                for c in (1, 1j):
                    m = np.zeros((5, 5), complex); m[i, j] = c; m[j, i] = np.conj(c); gm.append(1j * m)
    gm += [1j * np.diag([1, -1, 0, 0, 0]), 1j * np.diag([1, 1, -2, 0, 0])]
    for c in (1, 1j):
        m = np.zeros((5, 5), complex); m[3, 4] = c; m[4, 3] = np.conj(c); gm.append(1j * m)
    gm.append(1j * np.diag([0, 0, 0, 1, -1])); Y = [2, 2, 2, -3, -3]
    gm.append(1j * np.diag(Y))
    R = [real(m) for m in gm]
    def left(k):
        v = np.zeros(10); v[k] = 1; return 12 - rank([r @ v for r in R])
    a = fock(); ad = [x.T for x in a]; N = sum(ad[k] @ a[k] for k in range(5))
    even = [k for k in range(32) if round(N[k, k].real) % 2 == 0]
    if bug('q8'): even = list(range(32))
    T = [(ad[3] @ a[4] + ad[4] @ a[3]) / 2, (ad[3] @ a[4] - ad[4] @ a[3]) / 2j, (ad[3] @ a[3] - ad[4] @ a[4]) / 2]
    C = sum(t @ t for t in T)[np.ix_(even, even)]
    blind = int((np.abs(np.linalg.eigvalsh((C + C.conj().T) / 2)) < 1e-9).sum())
    S = [G9[0] @ G9[1] / 2j, G9[1] @ G9[2] / 2j, G9[2] @ G9[0] / 2j]
    C9 = sum(t @ t for t in S); blind9 = int((np.abs(np.linalg.eigvalsh((C9 + C9.conj().T) / 2)) < 1e-9).sum())
    return rank(R), left(3), left(0), len(even), blind, blind9
def q9():
    """atoms of more directions: counts for 0805.0840 (n = 4), 0704.2936 (n = 3), math-ph/0702086 (n = 4)"""
    n = 3 if bug('q9') else 4
    so = lambda k: k * (k - 1) // 2
    return (4 * n - 3, 4 * n, so(4 * n), 4 * n * (8 * n + 1)), (6, so(9)), (9, so(12)), 36 + 84
def q10():
    """sixteen real half-turn letters make 2^8 states; the three pieces of nine directions"""
    m = 16 if not bug('q10') else 14
    return 2 ** (m // 2), 9 * 10 // 2 - 1, 9 * 8 * 7 // 6, 16 * 9 - 16
def q11():
    """walls: what one wall holds of the sixteen, and two that cross at right angles"""
    G = gam(BULK)[:8]; P = lambda g: (np.eye(16) + g) / 2
    one = rank_m(P(G[4])); M = np.vstack([np.eye(16) - P(G[4]), np.eye(16) - P(G[4] if bug('q11') else G[5])])
    return one, 16 - rank_m(M)
def rank_m(M): return int(np.linalg.matrix_rank(M, tol=1e-9))
def q12():
    """eight bent directions times a ball's face: is it flat but for a stretch? (Weyl's table, fractions)"""
    def weyl(K1, K2, p=8, q=2):
        n = p + q; side = lambda a: 0 if a < p else 1; K = (K1, K2)
        sec = lambda a, b: K[side(a)] if side(a) == side(b) else F(0)
        ric = [sum(sec(a, b) for b in range(n) if b != a) for a in range(n)]; R = sum(ric)
        return max(abs(sec(a, b) - (ric[a] + ric[b]) / F(n - 2) + R / F((n - 1) * (n - 2)))
                   for a in range(n) for b in range(a + 1, n))
    k = F(1, 4) if bug('q12') else F(1)
    return weyl(F(-1), k), weyl(F(-1), F(1, 4)), weyl(F(-1), F(4))
def q13():
    """every least set of the 36 up to 44 numbers (Weyl's formula for nine directions, fractions)"""
    rho = [F(7, 2), F(5, 2), F(3, 2), F(1, 2)]
    roots = [tuple((1 if k == i else (s if k == j else 0)) for k in range(4))
             for i in range(4) for j in range(i + 1, 4) for s in (1, -1)]
    roots += [tuple(1 if k == i else 0 for k in range(4)) for i in range(4)]
    dot = lambda x, y: sum(a * b for a, b in zip(x, y)); out = []
    for d in itertools.product(range(4), repeat=4):
        l = [d[0] + d[1] + d[2] + F(d[3], 2), d[1] + d[2] + F(d[3], 2), d[2] + F(d[3], 2), F(d[3], 2)]
        v = F(1)
        for r in roots: v *= dot([a + b for a, b in zip(l, rho)], r) / dot(rho, r)
        if v <= 44: out.append(int(v) + (1 if bug('q13') and v == 16 else 0))
    return sorted(out)
def q14():
    """one hand of eight directions as ours times outside: which of the outside's two half-turns goes with which hand"""
    G = gam(BULK)[:8]; four = [0, 1, 2, 3]; out = [4, 5, 6, 7]
    h4 = 1j * G[0] @ G[1] @ G[2] @ G[3]; k4 = G[4] @ G[5] @ G[6] @ G[7]; hel = h4 @ k4
    if bug('q14'): hel = h4
    P = (np.eye(16) + hel) / 2; w, V = np.linalg.eigh((P + P.conj().T) / 2); Q = V[:, w > .5]
    T = lambda s: [(G[a] @ G[b] + s * G[c] @ G[d]) / 4j for a, b, c, d in ((5, 6, 4, 7), (6, 4, 5, 7), (4, 5, 6, 7))]
    r = []
    for hand in (1, -1):
        Ph = Q.conj().T @ (np.eye(16) + hand * h4) / 2 @ Q
        r.append(tuple(round(float(np.trace(Ph @ Q.conj().T @ sum(t @ t for t in T(s)) @ Q).real), 6) for s in (1, -1)))
    shift = bool(np.allclose(G[4] @ hel + hel @ G[4], 0) and np.allclose(G[0] @ hel + hel @ G[0], 0))
    return Q.shape[1], sorted(r), shift
def q15():
    """the page and its table: line lengths, words of the end, counts named in the head"""
    p = os.path.join(HERE, '..', 'PRINT16-906.md'); t = os.path.join(HERE, '..', 'PRINT16-906.tsv')
    if not (os.path.exists(p) and os.path.exists(t)): return None
    L = open(p, encoding='utf-8').read().rstrip('\n').split('\n'); T = '\n'.join(L)
    long = [i + 1 for i, x in enumerate(L) if len(x) > (100 if bug('q15') else 121) and not x.startswith('|') and
        'http' not in x]
    end = T[T.index('**For M, in plain words**'):].split()[12:]
    rows = [r.split('\t') for r in open(t, encoding='utf-8').read().rstrip('\n').split('\n')][1:]
    opened = sum(r[5] == 'READ' for r in rows); head = ' '.join(L[:8])
    return dict(long=long, lines=len(L), end=len(end), works=len(rows), opened=opened, cols=all(len(r) == 7 for r in
        rows),
                named=f'({len(rows)} works, {opened} opened)' in head, no2='Second reader:' in head,
                marks=sorted({r[5] for r in rows}), missing=[r[0] for r in rows if r[0] not in T])

WANT = {
 'q1': lambda r: r == (36, 36, True, True),
 'q2': lambda r: r == ((4, 1, 3, 32, False), True),
 'q3': lambda r: r == (36, 3, 27, 66, True, True, True),
 'q4': lambda r: all(r[d][1] == r[d][2] for d in (3, 4, 6, 10)) and r[7][1:] == (4, F(5, 2)) and r[8][1:] == (4, 3),
 'q5': lambda r: r == (True, True),
 'q6': lambda r: r == {4: (4, 2), 5: (6, 4), 8: (16, 16)},
 'q7': lambda r: r == (16, 4, 8, 2, 1),
 'q8': lambda r: r == (12, 9, 7, 16, 8, 0),
 'q9': lambda r: r == ((13, 16, 120, 528), (6, 36), (9, 66), 120),
 'q10': lambda r: r[0] == 256 == sum(r[1:]) and r[1:] == (44, 84, 128),
 'q11': lambda r: r == (8, 0),
 'q12': lambda r: r[0] == 0 and r[1] > 0 and r[2] > 0,
 'q13': lambda r: r == [1, 9, 16, 36, 44],
 'q14': lambda r: r == (8, [(0.0, 3.0), (3.0, 0.0)], True),
 'q15': lambda r: r is not None and not r['long'] and r['lines'] <= 135 and r['end'] <= 150 and r['cols'] and r['named']
                  and r['no2'] and r['marks'] == ['READ', 'abstract'],
}
def main():
    global BUG
    a = sys.argv[1:]; ok = True
    for k, want in WANT.items():
        if '--mutants' in a: BUG = k
        try: r = globals()[k](); good = bool(want(r))
        except Exception as x: r, good = repr(x), False
        if '--mutants' in a:
            print(k, 'caught' if not good else 'MISSED'); ok &= not good
        elif '--selftest' in a:
            print(k, 'ok' if good else 'FAILS', '' if good else r); ok &= good
        else: print(k, globals()[k].__doc__.split('\n')[0], '\n   ', r)
        BUG = None
    if a: print('all well' if ok else 'NOT WELL'); sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
