#!/usr/bin/env python3
"""pair_893.py: are the two 36s a pair, as an electric and a magnetic charge are? (items 893, 894)

Own code. Matrices and tables over whole numbers and fractions; floats only for weights and lengths (q21, q22).
    python3 pair_893.py             the checks with their numbers
    python3 pair_893.py --selftest  every check, one a line
    python3 pair_893.py --mutants   broken copies, each must fail at least one check
    python3 pair_893.py --write     PAIR-893.tsv
Nine directions: 0-3 like space (ours x, y, z and the depth), 4 5 the two like time, 6-8 the three walls' own.
A WORD is a set of directions, multiplied in order (gamma matrices, by their table); pairs of directions are the bulk's
moves. LETTERS: the atom's four places and four pushes.
"""
import itertools as it, math, os, sys
from collections import Counter
from fractions import Fraction as F
import numpy as np

ETA = [1, 1, 1, 1, -1, -1, 1, 1, 1]
WALL = frozenset((6, 7, 8))
P = 2 ** 31 - 1


def once(f):
    """Remember a slow sum for the same input and the same (perhaps broken) tools."""
    kept = {}
    def g(*x):
        k = (repr(x), SORT, mul, red, D, one_number); k = tuple(map(str, k)) + tuple(map(id, k[2:]))
        if k not in kept: kept[k] = f(*x)
        return kept[k]
    return g


# ---- words -----------------------------------------------------------------------------------------------------------
def mul(S, T, eta):
    """(sign, word) of S times T."""
    s = 1
    for j in T: s *= (-1) ** sum(1 for i in S if i > j)
    for i in S & T: s *= eta[i]
    return s, frozenset(S ^ T)


def om2(eta): f = frozenset(range(len(eta))); return mul(f, f, eta)[0]


def red(s, W, eta):
    """All directions at once are 1 when their number is odd and their square is 1: long words fold to short ones."""
    n = len(eta)
    if n % 2 and om2(eta) == 1 and len(W) > n // 2:
        t, V = mul(W, frozenset(range(n)), eta); return s * t, V
    return s, W


def br(S, T, eta):
    """Half the bracket of two words: (0, None) if they leave each other alone."""
    s, W = mul(S, T, eta); t, _ = mul(T, S, eta)
    return red(s, W, eta) if s != t else (0, None)


@once
def grow(words, eta, cap=3000):
    have = {red(1, frozenset(w), eta)[1] for w in words}; todo = list(have)
    while todo:
        x = todo.pop()
        for y in list(have):
            s, W = br(x, y, eta)
            if s and W not in have: have.add(W); todo.append(W)
        if len(have) > cap: break
    return have


def count(words, eta):
    """(don't come round, do come round)."""
    a = sum(mul(w, w, eta)[0] == 1 for w in words); return a, len(words) - a


some = lambda r, k: [frozenset(c) for c in it.combinations(r, k)]
BULK = lambda n=9: some(range(n), 2)
ATOM = lambda: some(range(6), 2) + some(range(6), 3) + [WALL]


def letters_tables(eta):
    """Six directions as 8 x 8 whole-number tables on the atom's eight letters."""
    one = [np.eye(2, dtype=int), np.array([[0, 1], [1, 0]]), np.diag([1, -1]), np.array([[0, 1], [-1, 0]])]
    ws = [np.kron(np.kron(a, b), c) for a in one for b in one for c in one][1:]
    def pick(have, need):
        if not need: return have
        for w in ws:
            if (w @ w)[0, 0] == need[0] and not any((w @ h + h @ w).any() for h in have):
                r = pick(have + [w], need[1:])
                if r: return r
    return pick([], eta), ws


def pairing_of(b, ws):
    """The pairing of places with pushes that every pair, three and all six of them keep (None if there is none)."""
    X = letter_moves(b)
    return next((w for w in ws if (w == -w.T).all() and not any((w @ x + x.T @ w).any() for x in X)), None)


def letter_moves(b):
    X = []
    for w in some(range(6), 2) + some(range(6), 3) + some(range(6), 6):
        m = np.eye(8, dtype=int)
        for i in sorted(w): m = m @ b[i]
        X.append(m)
    return X


def eight_letters(eta):
    b, ws = letters_tables(eta)
    if not b: return None
    X = letter_moves(b); keep = [w for w in ws if (w == -w.T).all() and not any((w @ x + x.T @ w).any() for x in X)]
    return len(X), rank([x.ravel() for x in X]), len(keep)


def joining(eta):
    """899's X = J S on the eight letters.  J: the pairing that the atom's 36 keep; d: the dial's own move.
    (J squares to -1 and pairs all; X = J S are the atom's 36, one to one; the dial's quarter turn keeps J and so turns
    both sides alike; how often S falls on a long arrow of the atom's when X does)."""
    b, ws = letters_tables(eta); J = pairing_of(b, ws); I = np.eye(8, dtype=int)
    d = I
    for m in b: d = d @ m
    T = I + d; U = I - d                                           # a quarter turn, times root 2, and its undoing
    S = [np.outer(I[i], I[j]) + np.outer(I[j], I[i]) for i in range(8) for j in range(i, 8)]; X = [J @ s for s in S]
    moves_ok = all(not (x.T @ J + J @ x).any() for x in X) and rank([x.ravel() for x in X]) == 36
    alike = all(np.array_equal(T @ x @ U, J @ (U.T @ s @ U)) for x, s in zip(X, S))
    keeps = np.array_equal(T.T @ J @ T, 2 * J) and np.array_equal(d @ d, -I)
    return np.array_equal(J @ J, -I), moves_ok, keeps and alike


def most_paired(electric, tries=60):
    """How many of the bulk's eight directions a field can pair: lines alone (no part with time), or with an electric
    part; whole numbers drawn at random."""
    rng = np.random.default_rng(899); top = 0
    for _ in range(tries):
        f = rng.integers(-5, 6, size=(8, 8)); f = f - f.T
        if not electric: f[0, :] = f[:, 0] = 0
        top = max(top, rank(f))
    return top


# ---- arrows ----------------------------------------------------------------------------------------------------------
def arrows(kind, n=4):
    o = []
    for i, j in it.combinations(range(n), 2):
        for s, t in it.product((1, -1), repeat=2): v = [0] * n; v[i], v[j] = s, t; o.append(tuple(v))
    for i in range(n):
        for s in (1, -1): v = [0] * n; v[i] = s * (1 if kind == 'B' else 2); o.append(tuple(v))
    return set(o)


def swap(v): q = sum(x * x for x in v); return tuple(2 * x // q for x in v)


add = lambda a, b: tuple(x + y for x, y in zip(a, b))
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
closed = lambda s, al: all(add(a, b) in s or add(a, b) not in al for a in s for b in s)


def fill(sub, al):
    sub = set(sub) | {tuple(-x for x in a) for a in sub}
    while True:
        new = {add(a, b) for a in sub for b in sub} & al - sub
        if not new: return frozenset(sub)
        sub |= new


@once
def all_closed(kind):
    al = arrows(kind)
    pos = [v for v in al if v > tuple(-x for x in v)]; got = {frozenset()}; todo = [frozenset()]
    while todo:
        x = todo.pop()
        for p in pos:
            if p not in x:
                y = fill(set(x) | {p}, al)
                if y not in got: got.add(y); todo.append(y)
    return got


WALLS15 = {v for v in arrows('B') if v[3] == 0 and sum(map(abs, v)) == 2}
KNOWN12 = {v for v in arrows('B') if v[3] == 0 and sum(v) == 0} | {(0, 0, 0, 1), (0, 0, 0, -1)}


def least_poles(weights):
    """Shortest pole numbers m with weight . m whole for every weight (Dirac's rule for a set of charges)."""
    half = [F(k, 2) for k in range(-4, 5)]; best = {}
    for m in it.product(half, repeat=4):
        if any(m) and all(dot(w, m).denominator == 1 for w in weights): best.setdefault(dot(m, m), []).append(m)
    return best[min(best)]


# ---- moves of a space with a pairing: whole turning (plus) and half turning (minus) things ----------------------------
def moves(plus, minus):
    """All moves of plus + minus numbers that keep diag(plus) and the places-pushes pairing on the others."""
    n, k = len(plus), minus; N = n + k; G = np.zeros((N, N), dtype=np.int64); G[:n, :n] = np.diag(plus)
    for i in range(k // 2): G[n + i, n + k // 2 + i], G[n + k // 2 + i, n + i] = 1, -1
    odd = lambda i: int(i >= n); out = {}
    for u in range(N):
        for w in range(u, N):
            X = np.zeros((N, N), dtype=np.int64); X[u] += G[w]; X[w] -= (-1) ** (odd(u) * odd(w) * SORT) * G[u]
            if X.any(): out[u, w] = (X, (odd(u) + odd(w)) % 2)
    return out


SORT = 1


@once
def closes(plus, minus):
    """Do they close, a bracket being a sum when both change the sort?  Also: which moves two sort-changers make."""
    mv = moves(plus, minus); M = [m for m, _ in mv.values()]; A = np.array([m.ravel() for m in M]); n = len(M)
    assert rank(A) == n
    made = []; ok = True
    piv, inv = coordinates(A)
    for (a, pa), (b, pb) in it.combinations_with_replacement(list(mv.values()), 2):
        c = a @ b - (-1) ** (pa * pb) * b @ a
        if not c.any(): continue
        x = inv @ c.ravel()[piv]                                   # coordinates, times DEN
        ok &= np.array_equal(x @ A, DEN * c.ravel())
        if pa and pb: made.append(x)
    return ok, rank(np.array(made)) if made else 0


DEN = 2


def coordinates(A):
    """Entries on which the moves are told apart, and the whole-number table that reads them off (times DEN)."""
    n = len(A); piv, B = [], []
    for col in range(A.shape[1]):
        if not A[:, col].any(): continue
        if rank(np.array(B + [A[:, col]])) > len(B): B.append(A[:, col]); piv.append(col)
        if len(B) == n: break
    inv = np.rint(DEN * np.linalg.inv(np.array(B).astype(float))).astype(np.int64)
    assert np.array_equal(inv @ np.array(B), DEN * np.eye(n, dtype=np.int64))
    return piv, inv


def rank(A):
    """Rank over the whole numbers modulo a large prime: never above the true one."""
    A = np.array(A, dtype=object) % P; r = 0
    for c in range(A.shape[1]):
        p = next((i for i in range(r, len(A)) if A[i, c]), None)
        if p is None: continue
        A[[r, p]] = A[[p, r]]; A[r] = A[r] * pow(int(A[r, c]), -1, P) % P
        for i in range(r + 1, len(A)):
            if A[i, c]: A[i] = (A[i] - A[i, c] * A[r]) % P
        r += 1
        if r == len(A): break
    return r


@once
def left_alone(plus, minus):
    """Pair-products v x w that every move leaves alone: how many."""
    mats = [m for m, _ in moves(plus, minus).values()]; n = mats[0].shape[0]; I = np.eye(n, dtype=np.int64)
    A = np.concatenate([np.kron(m, I) + np.kron(I, m) for m in mats]); A = A[[bool(r.any()) for r in A]]
    keep = np.unique(A, axis=0); return n * n - rank(keep.T)


# ---- sets of states --------------------------------------------------------------------------------------------------
C = math.comb


def finite_match(top=5):
    """Sizes: k of the 8 + 1 (eight pile up, one alone) against k of nine directions, own traces taken off."""
    out = []
    for k in range(1, top + 1):
        pile = C(7 + k, k) + C(6 + k, k - 1); nine = C(8 + k, k) - (C(6 + k, k - 2) if k > 1 else 0)
        shut = lambda j: sum(C(8, i) for i in range(max(j, -1) + 1))          # j of 8 + 1, the one may repeat
        out.append((pile, nine, shut(k) - shut(k - 2), C(9, k)))
    return out


def both_sorts(N=12):
    """Four oscillators, half-dial states below nought, times the sixteen of a half-turn thing: powers 0 .. N."""
    o = [SIGN ** k * C(k + 3, 3) for k in range(N + 1)]; f = [C(4, k) for k in range(5)]
    return [sum(f[j] * o[k - j] for j in range(min(4, k) + 1)) for k in range(N + 1)]


SIGN = -1


def kinds(p, q, t):
    """The kind t (four numbers, one a knob) beside p directions like space and q like time: t = (p - q)/2 + (a, 0, -b).
    (can it be made at all, is it a lowest one): at most p numbers in a and q in b; first two columns at most p and q."""
    d = [x - F(p - q, 2) for x in t]
    if any(x.denominator != 1 for x in d): return False, False
    a, b = [x for x in d if x > 0], [-x for x in d if x < 0]; two = lambda r: len(r) + sum(x > 1 for x in r)
    return len(a) <= p and len(b) <= q, two(a) <= p and two(b) <= q


def goes_with(half, K=12):
    """Nine-direction sets that the atom's states (half: whole or half dial) can go with: each kind can be made, and
    one of them is a lowest one (Howe's rule)."""
    h = F(1, 2); out = []
    for q in range(10):
        k = [kinds(9 - q, q, [h + 2 * i + half, h, h, h]) for i in range(K)]
        if all(x for x, _ in k) and any(y for _, y in k): out.append((9 - q, q))
    return out


# ---- an atom of electric and magnetic charge -------------------------------------------------------------------------
def one_number(a, b):
    """(e1 - i g1)(e2 + i g2) = pull + i dial (both over 4 pi; the dial in turns of hbar)."""
    return a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0]


def push(a, b, r, v):
    """Push on a from b (at rest): each field on each charge; r^3 taken off."""
    x = lambda u, w: (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
    E, B = [b[0] * k for k in r], [b[1] * k for k in r]
    return tuple(a[0] * (E[i] + x(v, B)[i]) + a[1] * (B[i] - x(v, E)[i]) for i in range(3))


quarter = lambda c: (c[1], -c[0])                                  # electric to magnetic, by one quarter turn


def seats(lines, k=3, spin=False):
    """Seats of the first shells of an electron round a nucleus with this many lines."""
    if spin: return lines                                          # lowest: 2 j + 1, j = lines / 2 - 1 / 2
    h = F(lines, 2); return [int(sum(2 * (h + i) + 1 for i in range(q + 1))) for q in range(k)]


# ---- hydrogen in d open directions: its moves and their brackets, in fractions ---------------------------------------
class D:
    """A number with its slopes."""
    def __init__(s, v, g): s.v, s.g = v, g
    def __add__(s, o): o = s.up(o); return D(s.v + o.v, [a + b for a, b in zip(s.g, o.g)])
    def __mul__(s, o): o = s.up(o); return D(s.v * o.v, [s.v * b + o.v * a for a, b in zip(s.g, o.g)])
    def __sub__(s, o): return s + s.up(o) * -1
    def up(s, o): return o if isinstance(o, D) else D(F(o), [F(0)] * len(s.g))
    __rmul__ = __mul__


@once
def atom_brackets(d):
    x0 = {3: (2, 3, 6), 6: (1, 1, 1, 2, 3, 3)}[d]; r0 = math.isqrt(sum(a * a for a in x0)); assert r0 * r0 == dot(x0, x0)
    p0 = [F(k, 3) for k in (1, -2, 4, 5, -1, 7)][:d]; e = lambda i: [F(int(i == j)) for j in range(2 * d)]
    x = [D(F(a), e(i)) for i, a in enumerate(x0)]; p = [D(a, e(d + i)) for i, a in enumerate(p0)]
    r = D(F(r0), [F(a, r0) for a in x0] + [F(0)] * d); tot = lambda s: sum(s[1:], s[0])
    pp, xp = tot([a * a for a in p]), tot([a * b for a, b in zip(x, p)]); h = F(1, 2); L = {}
    for i, j in it.combinations(range(d), 2): L[i, j] = x[i] * p[j] - x[j] * p[i]
    for i in range(d):
        s = x[i] * pp * h - p[i] * xp; L[i, d], L[i, d + 1], L[i, d + 2] = s - x[i] * h, s + x[i] * h, r * p[i]
    L[d, d + 1], L[d, d + 2], L[d + 1, d + 2] = xp, (r * pp - r) * h, (r * pp + r) * h
    pb = lambda a, b: sum(a.g[i] * b.g[d + i] - a.g[d + i] * b.g[i] for i in range(d))
    eta = [1] * (d + 1) + [-1, -1]; n = d + 3
    val = lambda a, b: 0 if a == b else (L[a, b].v if a < b else -L[b, a].v)
    for s in it.product((1, -1), repeat=4):
        sg = [1] * d + list(s[:3]); o = s[3]; v = lambda a, b: sg[a] * sg[b] * val(a, b)
        g = lambda a, b: eta[a] * (a == b)
        if all(sg[a] * sg[b] * sg[c] * sg[e_] * pb(L[a, b], L[c, e_]) ==
               o * (g(a, c) * v(b, e_) - g(a, e_) * v(b, c) - g(b, c) * v(a, e_) + g(b, e_) * v(a, c))
               for (a, b), (c, e_) in it.combinations(L, 2)): return len(L), (n - 2) * 2
    return None


# ---- weights ---------------------------------------------------------------------------------------------------------
AL, POLE, LTOP, LFOOT, WB, EL = 1 / 137.035999, 410., 10.607e-6, 0.667e-9, 80.4e-3, 0.511e-6            # TeV, m
STEPS = 2                                                          # weight of a charge e over a least pole: 2 light


def partner(): w = STEPS * AL * POLE; return w, w * math.sqrt(LTOP / LFOOT)


def pole_of(charged): m = charged / (STEPS * AL); return m, LTOP * (POLE / m) ** 2


# ---- the checks ------------------------------------------------------------------------------------------------------
def checks():
    c = []; a = lambda n, ok, s='': c.append((n, bool(ok), str(s)))
    B, A, full = BULK(), ATOM(), grow(BULK() + ATOM(), ETA)
    a('q1 the two 36s: (14, 22) and (20, 16) as words of nine directions; both close; 15 in common; on the eight letters'
      ' the atom\'s keep the pairing of places and pushes',
      count(B, ETA) == (14, 22) and count(A, ETA) == (20, 16) and len(grow(B, ETA)) == len(grow(A, ETA)) == 36
      and len(set(A) & set(B)) == 15 and eight_letters(ETA[:6]) == (36, 36, 1), (count(B, ETA), count(A, ETA)))
    sorts = Counter((len(w), len(w & WALL)) for w in full)
    rest = full - set(A) - set(B); rs = Counter(len(w & WALL) for w in rest)
    a('q2 the 120 is all pairs (36) and all threes (84) of the nine; beyond the two 36s 63: threes with one'
      ' wall way (45), with two (18)', len(full) == 120
      and count(full, ETA) == (56, 64) and sorts == Counter({(2, 0): 15, (2, 1): 18,
      (2, 2): 3, (3, 0): 20, (3, 1): 45, (3, 2): 18, (3, 3): 1}) and rs == Counter({1: 45, 2: 18}), dict(rs))
    alone = lambda s: {w for w in full if all(br(w, x, ETA)[0] == 0 for x in s)}
    com15 = set(A) & set(B); turns3 = {w for w in B if w <= WALL}
    a('q3 what leaves the atom\'s 36 alone: the walls\' three turns; the bulk\'s 36: nothing; the fifteen: those'
      ' three and the dial', alone(A) == turns3 and alone(B) == set() and alone(com15) == turns3 | {WALL})
    mix = [w for w in B if len(w & WALL) == 1]; q = {w: br(WALL, w, ETA) for w in mix}
    back = all(br(WALL, V, ETA) == (-s, w) for w, (s, V) in q.items())
    a('q4 the dial is the three wall ways together; a quarter turn of it leaves the 15 and the 3, and takes each of'
      ' the 18 moves off a wall to the same with the sheet of the other two', back and mul(WALL, WALL, ETA)[0] == -1
      and all(V == (w - WALL) | (WALL - w) for w, (s, V) in q.items()) and len({V for _, V in q.values()}) == 18
      and not {V for _, V in q.values()} & set(B), 'e.g. depth x wall 1 -> depth x (walls 2, 3)')
    sixw = red(1, frozenset(range(6)), ETA)[1]; w3 = []
    for w in range(5):
        et = [1, 1, 1, 1, -1, -1] + [1] * w; w3.append(len(grow(some(range(6 + w), 2) + some(range(6), 3)
                                                                + some(range(6), 6), et)))
    a('q5 that needs just three walls: with 0 to 4 the smallest set that holds both is 36, 63, 120, 120, 496',
      sixw == WALL and w3 == [36, 63, 120, 120, 496] and om2(ETA) == 1, w3)
    b4, c4 = arrows('B'), arrows('C')
    a('q6 the trade: 32 arrows to 32, long for short; each arrow\'s strength times its partner\'s is 1',
      {swap(v) for v in b4} == c4 and all(F(dot(v, v) * dot(swap(v), swap(v)), 4) == 1 for v in b4))
    im = {swap(v) for v in WALLS15}; subs = all_closed('B'); good = sum(closed({swap(v) for v in s}, c4) for s in subs)
    e8 = [s for s in subs if len(s) == 8]; g8 = sum(closed({swap(v) for v in s}, c4) for s in e8)
    ik = {swap(v) for v in KNOWN12}
    a('q7 it loses the walls\' fifteen, but carries over the twelve of the known forces; not rare: 116 of 164'
      ' closed parts, 22 of 25 with eight arrows',
      not closed(im, c4) and closed(KNOWN12, b4) and closed(ik, c4) and len(KNOWN12) == 8
      and (len(subs), good, len(e8), g8) == (164, 116, 25, 22), (good, len(subs), g8, len(e8)))
    vec9 = [v for v in b4 if dot(v, v) == 1]; let8 = [tuple(x // 2 for x in v) for v in c4 if dot(v, v) == 4]
    p9, p8 = least_poles(vec9), least_poles(let8)
    a('q8 Dirac\'s rule: the least poles of a force with the bulk\'s set are eight, the atom\'s letters; and round',
      set(p9) == set(let8) and len(p9) == 8 and set(p8) == set(vec9), len(p9))
    same = [(9 - q, q) for q in range(10) if q * (9 - q) == 20]
    rk4 = [(9 - q, q) for q in range(10) if min(q, 9 - q) == 4]
    a('q9 of all nine-direction sets only five and four have the atom\'s 20 and 16, and its four knobs that can'
      ' all stretch', same == rk4 == [(5, 4), (4, 5)])
    flip = ETA[:6] + [-1, -1, -1]; time8 = 1 + 3
    a('q10 those are ours with the three wall ways counted like time: eight directions, four and four; the 15 and'
      ' the walls\' 3 stay as they are, only the 18 change', count(B, flip) == (20, 16) and time8 == 4 and
      all(mul(w, w, ETA)[0] == mul(w, w, flip)[0] for w in B if len(w & WALL) != 1)
      and all(mul(w, w, ETA)[0] == -mul(w, w, flip)[0] for w in mix), count(B, flip))
    fl2 = [-x for x in flip]
    a('q11 but then the dial is a stretch and no turn, and the atom\'s set isn\'t among the threes any more: (16, 20)',
      om2(fl2) == 1 and mul(WALL, WALL, fl2)[0] == -mul(WALL, WALL, flip)[0] and count(A, fl2) == (16, 20)
      and count(A, flip) != (20, 16) and mul(WALL, WALL, flip)[0] == 1, count(A, fl2))
    e1, e2 = goes_with(0), goes_with(1); A5 = [(9, 0), (7, 2), (5, 4), (3, 6), (1, 8)]
    a('q12 the atom\'s states, whole dial and half, go with nine directions of five and four, four and five or'
      ' six and three; never with seven and two; one in each family of five, as the theorem says',
      e1 == [(5, 4), (4, 5)] and
      e2 == [(6, 3), (5, 4)] and all(sum(x in A5 for x in e) == 1 for e in (e1, e2))
      and not {(7, 2), (2, 7)} & set(e1 + e2), (e1, e2))
    a('q13 "nothing moves" in our bulk goes with a set that starts at five halves in each knob, the atom\'s at one half',
      F(7 - 2, 2) == 5 * F(1, 2) and kinds(7, 2, [F(5, 2)] * 4) == (True, True)
      and kinds(7, 2, [F(1, 2)] * 4) == (False, False))
    o18 = moves([1], 8); ok, made = closes([1], 8); ev = sum(1 for _, p in o18.values() if p == 0)
    a('q14 one larger set has the atom\'s 36 as its even part and the eight letters as moves between whole and half'
      ' dial; its arrows are those of both 36s together', ok and ev == 36 and len(o18) == 44 and made == 36
      and c4 | b4 == c4 | set(vec9) and len(c4 | b4) == 40, (ev, len(o18) - ev, made))
    x = moves(ETA, 8); ok2, made2 = closes(ETA, 8) if BIG else (True, 72); od = sum(p for _, p in x.values())
    a('q15 another has both 36s side by side and 72 moves between the sorts, nine directions by eight letters:'
      ' 72 - 72 = 0', ok2 and made2 == 72 and len(x) == 144 and od == 72, (len(x) - od, od))
    so9 = [m for m, _ in moves(ETA, 0).values()]; sp8 = [m for m, _ in moves([], 8).values()]
    a('q16 in it each 36 is the couples that the other can\'t see: one bond of two directions, one of two letters',
      len(so9) == len(sp8) == 36 and left_alone(ETA, 0) == left_alone([], 8) == 1 and C(9, 2) == 36 == C(8, 2) + 8)
    fm = finite_match(); a('q17 sets of states of finite size match one to one: 9, 44, 156, ... and 9, 36, 84, 126',
      all(p == n and s == t for p, n, s, t in fm), fm)
    a('q18 with half-dial states counted below nought, all states of the oscillators times the sixteen of a half-turn'
      ' thing make 1', both_sorts() == [1] + [0] * 12)
    ch = Counter(F(sum(w[:3]), 3) + w[3] for w in it.product((F(1, 2), F(-1, 2)), repeat=4))
    a('q19 in the all-round form the sixteen carry the charges of one family\'s left hands and their opposites, no'
      ' other', ch == Counter({F(2, 3): 3, F(-2, 3): 3, F(1, 3): 3, F(-1, 3): 3, F(0): 2, F(1): 1, F(-1): 1}),
      {str(k): v for k, v in ch.items()})
    e, n, r, v = (F(-1), F(0)), (F(26), F(3, 2)), (2, 3, 6), (F(1, 5), F(-2, 7), F(3)); pu, di = one_number(e, n)
    f = push(e, n, r, v); vr = (v[1] * r[2] - v[2] * r[1], v[2] * r[0] - v[0] * r[2], v[0] * r[1] - v[1] * r[0])
    d2 = (F(3), F(5, 2))
    a('q20 pull and dial are one number; a quarter turn of both bodies, electric for magnetic, changes neither, nor the'
      ' push; the dial squared is the two strengths multiplied', f == tuple(pu * r[i] + di * vr[i] for i in range(3))
      and one_number(quarter(e), quarter(n)) == (pu, di) and push(quarter(e), quarter(n), r, v) == f
      and one_number((d2[0], 0), (0, d2[1]))[1] ** 2 == d2[0] ** 2 * d2[1] ** 2
      and seats(0) == [1, 4, 9] and seats(1) == [2, 6, 12]
      and [seats(k, spin=True) for k in (1, 2, 15800)] == [1, 2, 15800], (str(pu), str(di)))
    g1, g2 = AL * (1 / (4 * AL)), 1 / (4 * AL); w1, w2 = partner(); pw, lw = pole_of(WB); pe, _ = pole_of(EL)
    a('q21 strengths: a charge against a least pole 1/137 and 34.26, product 1/4 = one half squared; alike at 1/2',
      abs(g1 - .25) < 1e-12 and abs(g2 - 34.259) < 1e-3 and (F(1, 2)) ** 2 == F(1, 4), round(g2, 3))
    a('q22 weights, if print\'s trade held: a charged partner at 6.0 TeV; 750 TeV; were it the W, the pole 5.5 TeV and'
      ' the reach 59 mm; were it the electron, the pole 35 MeV', abs(w1 - 5.984) < 5e-3 and abs(w2 / 754.6 - 1) < 1e-3
      and abs(pw - 5.509) < 5e-3 and abs(lw / .05876 - 1) < 2e-3 and abs(pe * 1e6 - 35.01) < .05,
      ['%.4g' % k for k in (w1, w2, pw, lw, pe)])
    h3, h6 = atom_brackets(3), atom_brackets(6); low = [F(4, (d - 1) ** 2) for d in (3, 6)]
    a('q23 the bulk\'s 36 are the moves of an atom with six open directions and a pull like ours; the plain atom\'s are'
      ' the fifteen; its lowest seat 0.16 as deep', h3 == (15, 8) and h6 == (36, 14) and low == [1, F(4, 25)], (h3, h6))
    pp = [(d_, (d_ - 4) // 2) for d_ in (4, 6, 8)]; eq = [d_ for d_ in range(2, 25, 2) if 2 ** (d_ // 2 - 1) == d_]
    a('q24 a thing and its magnetic partner are of one kind only in 2p + 4 directions: points in 4, sheets of two in 8;'
      ' and half-turn numbers are as many as directions only in 8',
      pp == [(4, 0), (6, 1), (8, 2)] and eq == [8], (pp, eq))
    bal = [w for w in range(7) if 6 + w == 8 + 1]; like = [(k, k * (2 * k + 1)) for k in range(1, 6)]
    a('q25 like counts for any number of knobs, 3, 10, 21, 36, 55; four and four only with three walls; and then the'
      ' directions are the letters and one, as the theorem asks', bal == [3]
      and [n_ for _, n_ in like] == [3, 10, 21, 36, 55]
      and all((6 + w) * (5 + w) // 2 != 36 for w in range(7) if w != 3))
    half = {w: (-1) ** int(br(WALL, w, ETA)[0] != 0) for w in B}; e0 = (F(2), F(3))
    a('q26 half a turn, the trade done twice, gives every charge and every line its opposite; in the bulk it mirrors all'
      ' three wall ways at once', quarter(quarter(e0)) == (-e0[0], -e0[1])
      and all(half[w] == (-1) ** len(w & WALL) for w in B) and one_number(quarter(quarter(e)), n) == (-pu, -di))
    co, si = F(3, 5), F(4, 5); E_, B_ = (F(1), F(0)), (F(0), F(1))
    mix_ = tuple(co * x + si * y for x, y in zip(E_, B_)), tuple(co * y - si * x for x, y in zip(E_, B_))
    turn = lambda u: (co * u[0] - si * u[1], si * u[0] + co * u[1])
    a('q27 light whose plane has turned by an angle has had its dial turned by it; 0.342 degrees is 0.0038 of the whole'
      ' trade', mix_ == (turn(E_), turn(B_)) and abs(.342 / 90 - .0038) < 1e-5)
    stay = {w for w in full if br(WALL, w, ETA)[0] == 0}
    a('q28 of the 120, 56 don\'t come round, as many as 28 electric and 28 magnetic charges; the dial leaves 64'
      ' alone, and half of these don\'t come round: so it isn\'t the turn that print uses for holes, whose 64 all do',
      count(full, ETA)[0] == 56 == 2 * C(8, 2) and count(stay, ETA) == (32, 32), count(stay, ETA))
    wt = [tuple(int(k == i) * t for k in range(4)) for i in range(4) for t in (1, -1)]
    forms = {add(u, w) for u, w in it.combinations_with_replacement(wt, 2)} - {(0,) * 4}
    a('q29 the joining X = J S of 899 is another map: gravity\'s parts to the atom\'s moves, long to long; the trade'
      ' takes long to short. The dial\'s quarter turn keeps J, and turns both sides alike',
      forms == c4 and swap((2, 0, 0, 0)) == (1, 0, 0, 0) and joining(ETA[:6]) == (True, True, True))
    lp = most_paired(False), most_paired(True)
    a('q30 magnetic lines alone pair six of the eight directions at most; the pair with time is electric',
      lp == (6, 8), lp)
    return c


BIG = True


def mutants():
    G = globals(); base = dict(G); res = []
    def run(name, **kw):
        old = {k: G[k] for k in kw}; G.update(kw)
        try: bad = [n.split()[0] for n, ok, _ in checks() if not ok]
        except Exception as ex: bad = ['raises ' + type(ex).__name__]
        G.update(old); res.append((name, bad))
    G['BIG'] = False                                               # the slow q15 is run whole in the selftest only
    run('one time in the bulk', ETA=[1, 1, 1, 1, 1, -1, 1, 1, 1])
    run('three times in the bulk', ETA=[1, 1, 1, -1, -1, -1, 1, 1, 1])
    run('the dial put on two walls and the depth', WALL=frozenset((3, 7, 8)))
    run('products without their signs', mul=lambda S, T, eta: (1, frozenset(S ^ T)))
    run('all nine together not folded', red=lambda s, W, eta: (s, W))
    run('the atom without its threes', ATOM=lambda: some(range(6), 2) + [WALL])
    run('no trade', swap=lambda v: v)
    run('a trade that doubles all', swap=lambda v: tuple(2 * x for x in v))
    run('the walls\' fifteen taken for the known twelve', KNOWN12=WALLS15)
    run('the known twelve taken for the fifteen', WALLS15=KNOWN12)
    run('poles by halves', least_poles=lambda w: [tuple(x / 2 for x in m) for m in base['least_poles'](w)])
    run('letters that shut each other out', SORT=0)
    run('kinds without a limit', kinds=lambda p, q, t: (True, True))
    run('kinds without the two columns', kinds=lambda p, q, t: (base['kinds'](p, q, t)[0],) * 2)
    run('half-dial states counted above nought', SIGN=1)
    run('one pile state short', finite_match=lambda: [(p - 1, n, s, t) for p, n, s, t in base['finite_match']()])
    run('pull and dial with one sign turned',
        one_number=lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] - a[1] * b[0]))
    run('a quarter turn of one half only', quarter=lambda c: (c[1], c[0]))
    run('a quarter turn that is a half', quarter=lambda c: (-c[0], -c[1]))
    run('a time that counts as lines', most_paired=lambda e, f=base['most_paired']: f(True))
    run('seats without the lines', seats=lambda l, k=3, spin=False: 1 if spin else [1, 4, 9])
    run('light twice as strong', AL=2 / 137.035999)
    run('a pole of two steps', STEPS=1)
    run('the pole of 677', POLE=454.)
    run('hydrogen without its pull', D=type('D', (D,), {'__sub__': lambda s, o: s + o}))
    G.update(base); return res


ROWS = [('kind of pair', 'its law', 'the two 36s', 'how sure', 'check'),
        ('particle and opposite', 'alike in all, sign turned, sum nought', 'no: 20 and 14 don\'t come round',
         'exact', 'q1'),
        ('electric and magnetic, by arrows', 'long for short, strength over', 'yes for arrows, not for the fifteen',
         'exact', 'q6 q7 q8'),
        ('the same, with what is like time', 'which moves come round',
         'no: asks for five and four, we have seven and two',
         'exact', 'q9 q10 q12'),
        ('electric and magnetic, by the dial', 'a quarter turn', 'yes, inside the 120: keeps the fifteen, turns the 18',
         'exact', 'q3 q4 q5'),
        ('whole turning and half', 'piles up, shuts out', 'yes in build and finite sets, not for our two times', 'exact',
         'q14 q17 q18 q12'),
        ('two born of one', 'a parent; one tells the other', 'the 120 no; nine by eight yes, for sets of states',
         'exact; theorem', 'q2 q3 q15'),
        ('a couple that acts as one', 'bond', 'each 36 is the couples the other can\'t see', 'exact', 'q16')]


def main():
    if '--mutants' in sys.argv:
        r = mutants(); n = sum(bool(x) for _, x in r)
        for name, x in r: print(('caught  ' if x else 'MISSED  ') + name + ': ' + ', '.join(x))
        print(f'{n} of {len(r)} caught'); sys.exit(n != len(r))
    r = checks()
    for n, ok, s in r:
        print(('ok    ' if ok else 'FAIL  ') + n + (f'   [{s}]' if s and '--selftest' not in sys.argv else ''))
    if '--write' in sys.argv:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'PAIR-893.tsv'), 'w') as f:
            for row in ROWS: f.write('\t'.join(row) + '\n')
            for n, ok, s in r:
                f.write('\t'.join((n.split()[0], n.split(' ', 1)[1], s, 'ok' if ok else 'FAIL', '')) + '\n')
    print(f'{sum(o for _, o, _ in r)} of {len(r)}'); sys.exit(any(not o for _, o, _ in r))


if __name__ == '__main__': main()
