#!/usr/bin/env python3
"""share36_902.py -- which of the 36 make two things share, and how much (item 902)            Page: SHARE36-902.md

Own code; nothing of the record's scripts is imported.
Three sets of 36, never mixed: gravity's 36 PARTS S_ab (forms on eight directions, energy S.pp/2); the empty bulk's 36
moves (not used here); the TABLE'S 36 moves (four places, four pushes, pairing kept).
exact:    h1 to h6, h8, h9, h12 to h14, h17 to h22, h26, h28 (whole numbers, fractions, z3, or closed form)
computed: h7, h10, h11, h15, h25; estimate: h16; h23, h24, h27: READ sizes put into an exact law
READ:     PARTS-864.md, 4 (time x depth 2e-20; 6e-22; the planes' gap 1.2 to 2.0 r); SHARE-873.md, .tsv (r, E, N, a
          clock, 8.5 nats a lane, the write's time); PRINT36-902.md, 4 (the ceiling for two bodies of 70 kg)
recalled: every pure quiet state is S S^T; an exp of quadratics keeps pairings; Lloyd and Braunstein 1999
Closed here: how a side finds, picks, tells apart or reads its partner; any procedure.
Run: --selftest | --mutants | --tsv | no argument: selftest and mutants
"""
import itertools
import math
import os
import random
import sys
import time
from fractions import Fraction as Fr

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HB, CL, GN = 1.054571817e-34, 299792458.0, 6.6743e-11
N, S0 = 2.5e28, 2.5e28 * math.log(2)
ELL = (0.667e-9, 10.607e-6)
RH = [(3.67e-71 * N * l) ** (1 / 3) for l in ELL]                       # READ, STATEMENT-829 by SHARE-873
EJ = [3 * math.pi * r * r * CL**4 / (8 * GN * l) for r, l in zip(RH, ELL)]
CLK = [r / CL for r in RH]
CROSS = (2e-20, 6e-22)                                                  # READ, PARTS-864, 4
WRITE = (2.74e-7, 2.756e-4)                                             # READ, SHARE-873.tsv
LANES = S0 / 8.5                                                        # READ, SHARE-873, 6
ROWS = []


def row(what, a, b, unit, how):
    if (what, a, b, unit, how) not in ROWS:
        ROWS.append((what, a, b, unit, how))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c) if a and b) for c in zip(*B)] for r in A]


def tr(A):
    return [list(c) for c in zip(*A)]


def det(A):
    A, d = [[Fr(x) for x in r] for r in A], Fr(1)
    for i in range(len(A)):
        p = next((k for k in range(i, len(A)) if A[k][i]), None)
        if p is None:
            return Fr(0)
        if p != i:
            A[i], A[p], d = A[p], A[i], -d
        d *= A[i][i]
        for k in range(i + 1, len(A)):
            f = A[k][i] / A[i][i]
            A[k] = [x - f * y for x, y in zip(A[k], A[i])]
    return d


def rank(rows, p=2**31 - 1):
    """rank of whole-number rows, by a prime"""
    rows, piv = [[x % p for x in r] for r in rows], 0
    for c in range(len(rows[0]) if rows else 0):
        k = next((i for i in range(piv, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[piv], rows[k] = rows[k], rows[piv]
        inv = pow(rows[piv][c], p - 2, p)
        rows[piv] = [x * inv % p for x in rows[piv]]
        for i in range(len(rows)):
            if i != piv and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[piv])]
        piv += 1
    return piv


# letters: places 0..n-1, pushes n..2n-1; J standard
def J(n):
    return [[(1 if j == i + n else -1 if i == j + n else 0) for j in range(2 * n)] for i in range(2 * n)]


def drift(S):
    """the net move of gravity's parts, no lines: place += S push"""
    n = len(S)
    M = eye(2 * n)
    for i in range(n):
        for j in range(n):
            M[i][n + j] = S[i][j]
    return M


def split(V, side, n):
    """does a pure quiet state with table V share between side and rest?  pure: unshared iff the mixed block is nought"""
    A = [i for i in range(n) if i in side]
    B = [i for i in range(n) if i not in side]
    A, B = A + [i + n for i in A], B + [i + n for i in B]
    return any(V[i][j] for i in A for j in B)


def part(a, b, n=8, g=1):
    S = [[0] * n for _ in range(n)]
    S[a][b] = S[b][a] = g
    return S


def one_letter_pair(a, b, n):
    """exact net move of the energy (letter a)(letter b): 1 + J H when its square is nought, else a stretch 2, 1/2"""
    H = [[0] * (2 * n) for _ in range(2 * n)]
    if a == b:
        H[a][a] = 1
    else:
        H[a][b] = H[b][a] = 1
    X = mul(J(n), H)
    if any(any(r) for r in mul(X, X)):
        M = eye(2 * n)
        M[a][a], M[b][b] = Fr(2), Fr(1, 2)
        return M
    return [[x + int(i == j) for j, x in enumerate(r)] for i, r in enumerate(X)]


def keeps(M, n):
    return mul(mul(tr(M), J(n)), M) == J(n)


def f_bits(nu):
    if nu <= 1:
        return 0.0
    a, b = (nu + 1) / 2, (nu - 1) / 2
    return a * math.log2(a) - b * math.log2(b)


def bits(k):
    """bits made by a net crossing k = (part x time) x spread x spread / hbar"""
    if k < 1e-5:
        return k * k * (math.log2(1 / (k * k)) + math.log2(math.e)) if k > 0 else 0.0
    return f_bits(math.sqrt(1 + 4 * k * k))


def solve(b):
    lo, hi = 1e-9, 2.0 ** (b + 2)
    for _ in range(200):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if bits(m) < b else (lo, m)
    return lo


def numeric_bits(V, side, n):
    ii = [i for i in range(n) if i in side]
    ii = ii + [i + n for i in ii]
    W = np.array(V, float)[np.ix_(ii, ii)]
    m = len(ii) // 2
    nu = np.sort(np.abs(np.linalg.eigvals(1j * np.array(J(m), float) @ W).real))[::2]
    return sum(f_bits(x) for x in nu if x > 1 + 1e-11)


def expm(A):
    A, n = np.array(A, float), 0
    while np.abs(A).sum(1).max() > 0.5:
        A, n = A / 2, n + 1
    R = T = np.eye(len(A))
    for k in range(1, 24):
        T = T @ A / k
        R = R + T
    for _ in range(n):
        R = R @ R
    return R


# --------------------------------------------------------------------------------------------------- 1. which of the 36
def h1(mut=False):
    """gravity's 36 parts, no lines, every one of the 127 cuts of eight directions: k(8 - k) parts share"""
    n, ok, seen = 8, True, {}
    moves = []
    for a in range(8):
        for b in range(a, 8):
            M = drift(part(a, b))
            moves.append((a, b, mul(M, tr(M))))
    for c in range(1, 128):                                             # each cut once: direction 7 is always "rest"
        side = {i for i in range(8) if c >> i & 1}
        who = [(a, b) for a, b, V in moves if split(V, side, n)]
        k = len(side)
        want = k * (8 - k) if not mut else k * (9 - k)
        ok = ok and len(who) == want and all((a in side) != (b in side) for a, b in who)
        seen.setdefault(min(k, 8 - k), set()).add(len(who))
    ours = sum(split(V, {0, 1, 2, 3}, n) for *_, V in moves)
    return ok and ours == 16, "127 cuts; one against seven 7, two 12, three 15, four 16: %s; ours | outside %d of 36" % (
        {k: sorted(v) for k, v in seen.items()}, ours)


def h2(mut=False):
    """the table's 36 moves, every one of the 7 cuts of four pairs: 4 k (4 - k) share"""
    n, out, ok = 4, {}, True
    ms = [one_letter_pair(a, b, n) for a in range(8) for b in range(a, 8)]
    ok = ok and all(keeps(M, n) for M in ms) and len(ms) == 36
    for c in range(1, 8):
        side = {i for i in range(4) if c >> i & 1}
        k = len(side)
        cnt = sum(split(mul(M, tr(M)), side, n) for M in ms)
        ok = ok and cnt == (4 * k * (4 - k) if not mut else 16)
        out.setdefault(min(k, 4 - k), set()).add(cnt)
    return ok, "seven cuts, by the smaller side: %s of 36" % {k: sorted(v) for k, v in out.items()}


def h3(mut=False):
    """a mix without lines: only the sum over time of the sixteen counts, whatever the order; nought gives nought"""
    rnd, ok = random.Random(3), True
    for trial in range(60):
        parts = []
        for _ in range(4):
            S = [[0] * 8 for _ in range(8)]
            for i in range(8):
                for j in range(i, 8):
                    S[i][j] = S[j][i] = Fr(rnd.randint(-3, 3), rnd.randint(1, 3))
            parts.append(S)
        if trial % 2:                                                   # make the sixteen sum to nought
            last = parts[-1]
            for i in range(4):
                for j in range(4, 8):
                    v = -sum(S[i][j] for S in parts[:-1]) + (1 if mut and i == 0 and j == 4 else 0)
                    last[i][j] = last[j][i] = v
        M = M2 = eye(16)
        for S in parts:
            M = mul(drift(S), M)
        for S in reversed(parts):
            M2 = mul(drift(S), M2)
        K = [[sum(S[i][j] for S in parts) for j in range(4, 8)] for i in range(4)]
        d = [Fr(rnd.randint(1, 5)) for _ in range(8)]                   # an unshared pure start, squeezed at random
        V0 = [[(d[i] if i < 8 else 1 / d[i - 8]) if i == j else Fr(0) for j in range(16)] for i in range(16)]
        got = split(mul(mul(M, V0), tr(M)), {0, 1, 2, 3}, 8)
        ok = ok and M == M2 and got == any(any(r) for r in K) and got == (trial % 2 == 0)
    return ok, "60 mixes of four, any order the same; shares exactly when the sixteen don't sum to nought"


def h4(mut=False):
    """the twenty and all that is built of them never share (the table's kind, any order, any number)"""
    rnd, ok = random.Random(4), True
    n, side = 4, {0, 1}
    good = [one_letter_pair(a, b, n) for a in range(8) for b in range(a, 8) if (a % 4 in side) == (b % 4 in side)]
    if mut:
        good.append(one_letter_pair(0, 6, n))
    for _ in range(40):
        M = eye(8)
        for _ in range(12):
            M = mul(rnd.choice(good), M)
        ok = ok and not split(mul(M, tr(M)), side, n)
    return ok and len(good) == 20, "20 moves, 40 strings of twelve: none shares"


WITS = None


def witnesses(n1, n2):
    """a finite test: unshared pure quiet states that catch every net move that ever shares (page, E1c)"""
    def side(k):
        out = [eye(2 * k)]
        vs = [[int(i == j) for i in range(2 * k)] for j in range(2 * k)]
        vs += [[x + y for x, y in zip(a, b)] for a, b in itertools.combinations(vs, 2)]
        for u in vs:
            ju = [sum(a * b for a, b in zip(r, u)) for r in J(k)]
            for c in (1, -1):
                T = [[int(i == j) + c * u[i] * ju[j] for j in range(2 * k)] for i in range(2 * k)]
                out.append(mul(T, tr(T)))
        return out
    A, B = side(n1), side(n2)
    return [(a, B[0]) for a in A] + [(A[0], b) for b in B]


def blocks(M, k, n):
    A = list(range(k)) + [i + n for i in range(k)]
    B = list(range(k, n)) + [i + n for i in range(k, n)]
    return [[[M[i][j] for j in q] for i in p] for p in (A, B) for q in (A, B)]


def never(M, k, n):
    """does the net move leave every unshared pure quiet state unshared?  (by the finite test)"""
    AA, AB, BA, BB = blocks(M, k, n)
    for Va, Vb in witnesses(k, n - k):
        X, Y = mul(mul(AA, Va), tr(BA)), mul(mul(AB, Vb), tr(BB))
        if any(x + y for r, s in zip(X, Y) for x, y in zip(r, s)):
            return False
    return True


def h5(mut=False):
    """E1c: a net move never shares iff it is one-sided, or a whole trade with one-sided moves; the brief's
    'iff' fails"""
    rnd, ok, tally = random.Random(5), True, [0, 0, 0]
    zero = lambda T: not any(any(r) for r in T)
    for n, k in ((2, 1), (4, 2), (4, 1), (3, 1)):
        allm = [one_letter_pair(a, b, n) for a in range(2 * n) for b in range(a, 2 * n)]
        ins = lambda i: i % n < k
        one = [one_letter_pair(a, b, n) for a in range(2 * n) for b in range(a, 2 * n) if ins(a) == ins(b)]
        trade = eye(2 * n)
        if 2 * k == n:
            p = [(i + k) % n + (i // n) * n for i in range(2 * n)]
            trade = [[int(j == p[i]) for j in range(2 * n)] for i in range(2 * n)]
        for t in range(45):
            M = eye(2 * n)
            for _ in range(5):
                M = mul(rnd.choice(allm if t % 3 == 0 else one), M)
            if t % 3 == 2:
                M = mul(M, trade)
            AA, AB, BA, BB = blocks(M, k, n)
            local, swap = zero(AB) and zero(BA), zero(AA) and zero(BB)
            tally[0 if local else 1 if swap else 2] += 1
            ok = ok and keeps(M, n) and never(M, k, n) == (local or (swap and not mut))
    return ok and min(tally) > 9, "180 net moves: one-sided %d, whole trades %d (they use the sixteen, share " \
    "nothing), " \
        "others %d (each makes some unshared state share)" % tuple(tally)


def h6(mut=False):
    """a trade: a half one leaves two like quiet things unshared, makes unlike ones share; a whole one never"""
    c, s = Fr(3, 5), Fr(4, 5)                                            # a turn with exact sizes
    R = [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, c, -s], [0, 0, s, c]]
    like = [[Fr(int(i == j)) * [2, 2, Fr(1, 2), Fr(1, 2)][i] for j in range(4)] for i in range(4)]
    unlike = [[Fr(int(i == j)) * [2, Fr(1, 2), Fr(1, 2), 2][i] for j in range(4)] for i in range(4)]
    go = lambda V: split(mul(mul(R, V), tr(R)), {0}, 2)
    return keeps(R, 2) and not go(like) and (go(unlike) != mut), "like: none; unlike: shares"


def h7(mut=False):
    """every pure unshared state, quiet or not, shares after any net crossing of the sixteen: numbers for odd shapes"""
    k = np.linspace(-5, 5, 241)
    shapes = {"box": (abs(k) < 2) * 1.0, "two humps": np.exp(-(k - 2) ** 2) + np.exp(-(k + 2) ** 2),
              "one node": k * np.exp(-k**2 / 4), "spikes": ((abs(k - 1) < .2) | (abs(k + 2) < .1)) * 1.0}
    out = []
    for (a, u), (b, v) in itertools.combinations_with_replacement(shapes.items(), 2):
        psi = np.outer(u, v) * np.exp(-0.05j * (np.outer(k, k) if not mut else k[:, None] ** 2 + k[None, :]))
        s = np.linalg.svd(psi / np.linalg.norm(psi), compute_uv=False) ** 2
        out.append(1 - (s**2).sum())
    return min(out) > 1e-7, "ten couples of four shapes, least 1 - purity %.1e" % min(out)


def z3_real(claim, *conds):
    import z3
    s = z3.Solver()
    s.set("timeout", 40000)
    s.add(*conds)
    s.add(z3.Not(claim))
    return s.check() == z3.unsat


def h8(mut=False):
    """the size: after a net crossing theta the spread table of one side has determinant nu^2 = 1 + 4 k^2"""
    import z3
    a, b, th = z3.Reals("a b th")                                        # a, b: push spreads squared, in hbar/2 units
    # place spread of our side: 1/a + th^2 b ; push spread a ; k^2 = th^2 a b / 4
    k2 = th * th * a * b / 4
    ok = z3_real((1 / a + th * th * b) * a == 1 + (4 if not mut else 2) * k2, a > 0, b > 0)
    # the same by brute numbers, all four couples at once: bits add over the four proper sizes of the crossing table
    rng = np.random.default_rng(8)
    K = rng.normal(size=(4, 4))
    S = np.zeros((8, 8))
    S[:4, 4:], S[4:, :4] = K, K.T
    M = np.array(drift(S.tolist()), float)
    sa, sb = rng.uniform(.4, 2, 4), rng.uniform(.4, 2, 4)
    d = np.concatenate([sa, sb])
    V = M @ np.diag(np.concatenate([1 / d, d])) @ M.T
    law = sum(bits(x / 2) for x in np.linalg.svd(np.diag(sa**.5) @ K @ np.diag(sb**.5), compute_uv=False))
    got = numeric_bits(V.tolist(), {0, 1, 2, 3}, 8)
    return ok and abs(got - law) < 1e-8 and abs(bits(.5) - .7982479266) < 1e-9, \
        "nu^2 = 1 + 4 k^2 (z3, all sizes); four couples at once %.6f by the law %.6f bits" % (got, law)


def h9(mut=False):
    """warm things: they share iff 16 k^2 > (na^2 - 1)(nb^2 - 1); one cold side is enough"""
    import z3
    A, B, q = z3.Reals("A B q")                                          # A = na^2, B = nb^2, q = 4 k^2
    # one couple: det a = A + q, det b = B + q, det c = -q, whole = A B; shared iff det a + det b - 2 det c > 1 + whole
    ok = z3_real(((A + q) + (B + q) + 2 * q > 1 + A * B) == (4 * q > (A - 1) * (B - 1 if not mut else B)), A >= 1, B
        >= 1)
    rng, bad = np.random.default_rng(9), 0
    for _ in range(300):                                                 # against the turned-about test itself
        na, nb, k = 1 + rng.exponential(1.5), 1 + rng.exponential(1.5), rng.exponential(.8)
        sa, sb = rng.uniform(.5, 2, 2)
        th = 2 * k / math.sqrt(na * sa * nb * sb)
        M = np.array(drift([[0, th], [th, 0]]), float)
        V = M @ np.diag([na / sa, nb / sb, na * sa, nb * sb]) @ M.T
        P = np.diag([1, 1, 1, -1.0])
        nu = np.abs(np.linalg.eigvals(1j * np.array(J(2), float) @ P @ V @ P)).min()
        bad += (nu < 1 - 1e-9) != (16 * k * k > (na**2 - 1) * (nb**2 - 1) * (1 + 1e-9))
    return ok and bad == 0, "z3 for all; 300 warm couples against the test itself, %d misses" % bad


def grid_bits(H, t, g=1.0):
    k = np.linspace(-6, 6, 301)
    A, B = np.meshgrid(k, k, indexing="ij")
    w = np.exp(-k**2 / 4 / g)
    psi = np.outer(w, w) * np.exp(-1j * t * H(A, B))
    s = np.linalg.svd(psi / np.linalg.norm(psi), compute_uv=False) ** 2
    s = s[s > 1e-28]
    return float(-(s * np.log2(s)).sum())


def h10(mut=False):
    """by our clock: a fast thing shares with nothing on; a slow one hardly; time x outside, even, only shifts"""
    H = lambda m, b=0: (lambda A, B: np.sqrt(m * m + A * A + B * B) + b * B)
    base = [grid_bits(H(m), m) for m in (1, 10, 30)]
    shift = grid_bits(H(10, 0.7), 10)                                    # energy crossing: +b p_out, all alike
    cross = grid_bits(lambda A, B: H(10)(A, B) + (0.07 * A * B), 10)     # a push crossing
    slope = 0.07 if not mut else 0.0
    # energy crossing that differs from place to place: b' x p_out ; x and p_out are letters like any two
    lean = bits(slope * 10)
    ok = base[0] > 100 * base[1] / 2 and base[1] > 20 * base[2] and abs(shift -
        base[1]) < 1e-9 and cross > .5 and lean > .5
    return ok, "even field, nothing on: mass/push 1, 10, 30 give %s bits; an even energy flow adds %.0e; a push that " \
        "crosses gives %.2f; an energy flow with a slope %.2f" % ("; ".join("%.1e" % b for b in base), shift - base[1],
                                                                 cross, lean)


def h11(mut=False):
    """a size that changes along ours AND outside shares too (the twenty never, only where the field is even)"""
    # tide with one foot in ours, one outside: energy g x z ; warped push: p_x^2 z
    tide = split(mul(one_letter_pair(0, 1, 2), tr(one_letter_pair(0, 1, 2))), {0}, 2)
    k = np.linspace(-6, 6, 301)
    warp = grid_bits(lambda A, B: .2 * A * A * B if not mut else .2 * A * A, 1)
    return tide and warp > .05, "a tide x z shares; our push squared times depth: %.2f bits" % warp


# ------------------------------------------------------------------------------------------------- lines: parts x lines
def h12(mut=False):
    """parts x lines: S15 = S26 with lines on 1-2 AND on 5-6 is a trade (whole after a quarter round);
    with lines in ours only there's no trade ever, and after each whole circle the sharing is nought again"""
    def F(in_ours, outside):
        T = [[0] * 4 for _ in range(4)]
        T[0][1], T[1][0], T[2][3], T[3][2] = in_ours, -in_ours, outside, -outside
        return T
    S = [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]
    X = mul(F(1, 1), S)
    whole = mul(X, X) == [[-x for x in r] for r in eye(4)]               # so after a quarter round the move is X itself
    whole = whole and not any(X[i][j] for i in range(2) for j in range(2)) and not any(
        X[i][j] for i in (2, 3) for j in (2, 3))
    Y = mul(F(1, 0 if not mut else 1), S)
    held = not any(any(r) for r in Y[2:])                                # outside pushes never move: no trade
    # full letters x1 x2 x5 P1 P2 P5, lines on 1-2 only, sizes on, and the part 1 x 5
    W = np.zeros((6, 6))
    W[:3, 3:], W[3:, :3] = np.eye(3), -np.eye(3)
    W[3, 4], W[4, 3] = 1, -1
    H = np.zeros((6, 6))
    H[3:, 3:] = [[1, 0, .4], [0, 1, 0], [.4, 0, 1]]
    off = lambda t: np.abs(expm(W @ H * t)[np.ix_([0, 1, 3, 4], [2, 5])]).max()
    return whole and held and off(math.pi) > .5 and off(2 * math.pi) < 1e-9, \
        "both sides on lines: whole trade; ours only: none; mixed block at half a circle %.2f, at a whole %.0e" % (
            off(math.pi), off(2 * math.pi))


# ------------------------------------------------------------------------------------------------ 3. two things, two
# planes
def ruler(n):
    return [-1] + [1] * (n - 1)


def answer(T, U, n=8, share=None):
    """gravity between two things, one exchange: T.U - tr T tr U/(n - 2)"""
    g = ruler(n)
    dot = sum(Fr(g[a] * g[b]) * T[a][b] * U[a][b] for a in range(n) for b in range(n))
    t, u = (sum(Fr(g[a]) * Z[a][a] for a in range(n)) for Z in (T, U))
    return dot - t * u / (n - 2 if share is None else share)


def h13(mut=False):
    """between two things every one of gravity's 36 parts carries; on planes ten, at rest one, crossing 16 more"""
    basis = [part(a, b) for a in range(8) for b in range(a, 8)]
    Q = [[answer(S, T, share=8 if mut else None) for T in basis] for S in basis]    # with /8 one part would be idle
    full = det(Q) != 0
    zero = [[0] * 8 for _ in range(8)]
    still = [r[:] for r in zero]
    still[0][0] = 1
    on = lambda feet: sum(1 for a in range(8) for b in range(a, 8) if feet(a, b))
    planes, over = on(lambda a, b: b < 4), on(lambda a, b: a < 4 <= b)
    rest = answer(still, still)
    rnd, light = random.Random(13), True
    for _ in range(20):                                                  # two light things: just (p.q)^2
        v = []
        for _ in range(2):
            x, y = rnd.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17)]), rnd.sample(range(1, 8), 2)
            p = [0] * 8
            p[0], p[y[0]], p[y[1]] = x[2], x[0] * rnd.choice((1, -1)), x[1]
            v.append(p)
        T, U = ([[a * b for b in p] for a in p] for p in v)
        light = light and answer(T, U) == sum(g * a * b for g, a, b in zip(ruler(8), *v)) ** 2
    return full and planes == 10 and over == 16 and rest == Fr(5, 6) and light, \
        "all 36 carry (the 36 x 36 table isn't nought); planes %d, crossing + %d; at rest %s of weight x weight; " \
        "light with light (p.q)^2 exactly" % (planes, over, rest)


def h14(mut=False):
    """a given field, all 36 of it, never makes two things share; one that answers does: the go-between's round"""
    rnd, ok = random.Random(14), True
    for _ in range(20):                                                  # each thing has its own four pairs, own S
        S = [[0] * 8 for _ in range(8)]
        for lo in (0, 4):
            for i in range(lo, lo + 4):
                for j in range(i, lo + 4):
                    S[i][j] = S[j][i] = rnd.randint(-4, 4)
        ok = ok and not split(mul(drift(S), tr(drift(S))), {0, 1, 2, 3}, 8)
    # letters u, v (one of each thing), field place f, field push g.  Pairs: 0 thing one, 1 thing two, 2 field
    def m(a, b, s):
        X = one_letter_pair(a, b, 3)
        return [[int(i == j) + s * (x - int(i == j)) for j, x in enumerate(r)] for i, r in enumerate(X)]
    a, b = 3, 5
    first, second = m(0, 2, a), m(1, 5 if not mut else 2, b)             # u f, then v g
    back = mul(m(1, 5 if not mut else 2, -b), mul(m(0, 2, -a), mul(second, first)))
    want = [m(0, 1, a * b), m(0, 1, -a * b)]
    clean = back in want                                                 # just u v, size a b; the field is as before
    # both use one letter of the field only: no round, no share, however the field starts
    M = mul(m(1, 2, b), m(0, 2, a))
    V = mul(M, tr(M))
    ii = (0, 3, 1, 4)
    W = [[V[i][j] for j in ii] for i in ii]
    A, B, C = det([r[:2] for r in W[:2]]), det([r[2:] for r in W[2:]]), det([r[2:] for r in W[:2]])
    none = A + B - 2 * C <= 1 + det(W)
    return ok and clean and none, "20 given fields: none; the field's round leaves just part one x part two, size a " \
    "b, " \
        "and the field as it was; by one letter of the field alone: none"


def fall_bits(tau, n=1):
    """two like free things, coupled by the slope of their pull, from their best still start; time in fall times"""
    s = tau / 2                                                          # start spread squared, hbar/M x t_fall units
    H = np.zeros((4, 4))
    H[:2, :2] = [[-1, 1], [1, -1]]                                       # -(x - x')^2/2 : tide along the line of fall
    H[2:, 2:] = np.eye(2)
    M = expm(np.array(J(2), float) @ H * tau)
    V = M @ np.diag([2 * s, 2 * s, 1 / (2 * s), 1 / (2 * s)]) @ M.T
    return numeric_bits(V.tolist(), {0}, 2)


def h15(mut=False):
    """how fast two things share by gravity's pull: the first bit in about the time in which they'd fall together"""
    early, one, two = fall_bits(.1), fall_bits(1), fall_bits(2)
    t1 = math.sqrt(1.0**3 / (2 * GN * 70))                               # 2 G M / D^3 = 1/t^2
    hole = [math.sqrt(math.pi * d**4 / (8 * 3 * math.pi / 8)) for d in (1.2, 2.0)]   # in clocks; 8/pi G l M/D^4
    pair = HB * CL / (RH[0] * EJ[0])                                     # one lane's energy, hbar c/r, over E
    lane = [bits(1 / (h * h) * pair / 2) for h in hole]
    row("two of 70 kg, a metre apart: their time to fall together", t1, t1, "s", "exact law")
    row("  shared by then, cold and left alone", one, one, "bit, one couple", "computed")
    row("README and README at the planes' gap, 1.2; 2.0 r: time to fall "
        "together", hole[0], hole[1], "clocks", "computed")
    row("  two single lanes there, in one clock", lane[0], lane[1], "bits", "estimate")
    ok = early < .01 and (.3 < one < 1.5) != mut and two > one and 9e3 < t1 < 1.2e4
    return ok, "0.1, 1, 2 fall times: %.1e, %.2f, %.2f bits a couple; 70 kg at 1 m: %.1f hours; README's hole: %.1f; " \
        "%.1f clocks; two lanes there %.0e; %.0e bits a clock" % (early, one, two, t1 / 3600, hole[0], hole[1], *lane)


def modes(D, LM=46, nq=36):
    """how many separate amounts a smooth pull 1/(D^2 + |x - y|^2) can tell apart: its proper sizes, two balls,
    radius 1"""
    x, w = np.polynomial.legendre.leggauss(nq)
    r, w = (x + 1) / 2, 3 * w / 2 * ((x + 1) / 2) ** 2
    u, wu = np.polynomial.legendre.leggauss(120)
    ker = 1 / (D * D + r[:, None, None] ** 2 + r[None, :, None] ** 2 - 2 * r[:, None, None] * r[None, :, None] * u)
    out = []
    for L in range(LM):
        K = (ker * np.polynomial.legendre.legval(u, [0] * L + [1]) * wu).sum(-1) / 2
        e = np.linalg.svd(np.sqrt(w)[:, None] * K * np.sqrt(w)[None, :], compute_uv=False)
        out += [(v, 2 * L + 1) for v in e if v > 1e-14]
    return out


def h16(mut=False):
    """smooth pull, few amounts: even if everything stayed within r for the whole write"""
    whole = .5 * 3 * S0 / (4 * math.pi) / LANES                          # half E r/(hbar c), over the lanes
    out = []
    for D in (1.2, 2.0):
        lam = modes(D)
        b = [sum(m * bits(whole * v * 10.0**c) for v, m in lam) for c in (0, 5, 10)]
        p = math.log(b[2] / b[1]) / math.log(2)                          # grows as a power of the time's logarithm
        top = [b[2] * (math.log10(w / c) / 10) ** p for w, c in zip(WRITE, CLK)]
        out.append((b, p, max(top)))
    worst = max(o[2] for o in out)
    row("two READMEs' energies kept at the gap for the whole write: bits by their "
        "pull", worst, worst, "bits", "estimate")
    ok = worst < (1e7 if not mut else 1e3) and out[0][0][0] < 5
    return ok, "in 1; 1e5; 1e10 clocks %s bits (gap 1.2 r); over the whole write some %.0e, of %.1e" % (
        "; ".join("%.2g" % x for x in out[0][0]), worst, N)


# ---------------------------------------------------------------------------------------------------- 4. the method's
# trade
def flat(T, j0, th):
    """two cells hold j0 and T - j0 of one coordinate; a trade of the table's kind by the angle th; chance of
    each split"""
    X = np.zeros((T + 1, T + 1))
    for j in range(T):
        X[j + 1, j] = math.sqrt((j + 1) * (T - j))
        X[j, j + 1] = -X[j + 1, j]
    return expm(X * th)[:, j0] ** 2


def ent(p):
    p = p[p > 1e-300]
    return float(-(p * np.log2(p)).sum())


def h17(mut=False):
    """yes-or-no coordinates: a half trade is the method equation exactly, log2 d; both kinds of count"""
    p = flat(1, 0, math.pi / 4)
    whole = flat(1, 0, math.pi / 2 if not mut else math.pi / 3)
    # Pauli's kind: the hop c'd + d'c on 00, 01, 10, 11 : square is 1 on the middle two, nought on the ends
    hop = [[0, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]]
    sq = mul(hop, hop)
    pauli = sq == [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]
    ok = abs(p[0] - .5) < 1e-12 and abs(ent(p) - 1) < 1e-12 and abs(whole[0]) < 1e-12 and pauli
    return ok, "half a trade: 1/2, 1/2, 1 bit = log2 2; a whole one: 0 bits, all gone over; Pauli's kind: 0, 1, 0 " \
    "bits " \
        "for (0,0), (0,1), (1,1), as d says"


def h18(mut=False):
    """larger steps: never exactly; the best a trade gives, against log2 d"""
    out, ok = [], True
    for D in (1, 2, 3, 10, 100):
        p = flat(D, 0, math.pi / 4)
        exact = [math.comb(D, j) / 2**D for j in range(D + 1)]
        ok = ok and max(abs(a - b) for a, b in zip(p, exact)) < 1e-9
        fit = sum(math.sqrt(x) for x in exact) ** 2 / (D + 1)
        best = max(ent(flat(D, 0, t)) for t in np.linspace(.05, math.pi / 2, 40)) if D < 11 else ent(p)
        ok = ok and best <= ent(p) + 1e-9
        out.append((D, ent(p), math.log2(D + 1), fit))
        row("a trade over a step of %d: bits made; asked, log2 d" % D, ent(p), math.log2(D + 1), "bits", "exact")
    ok = ok and all(b < c - .05 for D, b, c, _ in out if D > 1) and abs(out[0][1] - 1) < 1e-12
    # between two that are both not empty it goes outside the interval: (1,1) has d = 1, yet it shares a bit
    hom = flat(2, 1, math.pi / 4)
    ok = ok and abs(hom[1]) < 1e-12 and abs(ent(hom) - 1) < 1e-12
    # hand proof's two lines, exact: flat needs s^2 = D c^2 and s = c
    ok = ok and all((D == 1) == (Fr(D, D + 1) == Fr(1, 2 if not mut else 3)) for D in range(1, 50))
    return ok, "step, bits, log2 d, likeness: " + "; ".join("%d: %.2f of %.2f (%.2f)" % o for o in out) + \
        "; (1,1): d says 0, the trade gives 1"


def lie_size(gens, cap):
    """size of what a few whole-number tables make by brackets"""
    p, n = 2**31 - 1, len(gens[0])
    flatn = lambda A: [x for r in A for x in r]
    span, todo = [], list(gens)
    while todo:
        A = todo.pop()
        if rank([flatn(B) for B in span] + [flatn(A)]) > len(span):
            for B in span:
                P, Q = mul(A, B), mul(B, A)
                todo.append([[(x - y) % p for x, y in zip(r, s)] for r, s in zip(P, Q)])
            span.append(A)
            if len(span) >= cap:
                break
    return len(span)


def h19(mut=False):
    """least to add for larger steps: one energy of the fourth order, count x count, and in ONE of the two cells"""
    out = []
    for T in (2, 3, 4):
        up = [[(T - j if i == j + 1 else 0) for j in range(T + 1)] for i in range(T + 1)]
        dn = [[(j if i == j - 1 else 0) for j in range(T + 1)] for i in range(T + 1)]
        cnt = [[(j if i == j else 0) for j in range(T + 1)] for i in range(T + 1)]
        sq = mul(cnt, cnt) if not mut else cnt
        out.append((T, lie_size([up, dn, cnt], 99), lie_size([up, dn, cnt, sq], (T + 1) ** 2), (T + 1) ** 2))
    return all(a == 4 and b == c for _, a, b, c in
        out), "total T, moves by trades alone, with count^2 in one cell, all: %s" \
        % out


def h20(mut=False):
    """many steps are one step: trades with totals kept make a closed set of n^2; across two cells of two: 8 of 16"""
    n = 4
    keepers = []
    for a in range(n):
        for b in range(a, n):
            for s in ((1, 0) if a != b else (1,)):
                H = [[0] * 8 for _ in range(8)]
                if s:
                    for i, j in ((a, b), (b, a)):
                        H[i][j] = H[i + n][j + n] = 1
                else:
                    for i, j, v in ((a, b + n, 1), (b, a + n, -1)):
                        H[i][j] = H[j][i] = v
                keepers.append((a, b, mul(J(n), H)))
    vec = [[x for r in X for x in r] for *_, X in keepers]
    R = rank(vec)
    more = []
    for (_, _, X), (_, _, Y) in itertools.combinations(keepers, 2):
        P, Q = mul(X, Y), mul(Y, X)
        more.append([x - y for r, s in zip(P, Q) for x, y in zip(r, s)])
    if mut:
        more.append([x for r in mul(J(n), part(0, 5, 8)) for x in r])
    across = sum((a < 2) != (b < 2) for a, b, _ in keepers)
    return R == 16 and rank(vec +
        more) == 16 and across == 8, "16 of the table's 36 keep the total, closed; %d across" % across


# -------------------------------------------------------------------------------------------------- 5. what the 36 can't
def bracket(P, Q, n):
    out = {}
    for a, x in P.items():
        for b, y in Q.items():
            for i in range(n):
                for s, u, v in ((1, i, i + n), (-1, i + n, i)):
                    if a[u] and b[v]:
                        e = [p + q for p, q in zip(a, b)]
                        e[u] -= 1
                        e[v] -= 1
                        e = tuple(e)
                        out[e] = out.get(e, 0) + s * x * y * a[u] * b[v]
    return {k: v for k, v in out.items() if v}


def monos(deg, m):
    return [t for t in itertools.product(range(deg + 1), repeat=m) if sum(t) == deg]


def h21(mut=False):
    """energies with two letters stay among themselves; one with three or four climbs without end; gravity's
    own is four"""
    n, m = 2, 4
    two = [{e: 1} for e in monos(2, m)]
    closed = all(sum(k) == 2 for P in two for Q in two for k in bracket(P, Q, n))
    def grow(seed, deg):
        base, span, todo = monos(deg, m), [], [seed]
        while todo:
            P = todo.pop()
            v = [P.get(e, 0) for e in base]
            if rank(span + [v]) > len(span):
                span.append(v)
                todo += [bracket(P, Q, n) for Q in two]
        return len(span), len(base)
    three = grow({(3, 0, 0, 0): 1}, 3)
    four = grow({(0, 0, 2, 2): 1}, 4)                                    # push^2 of one x push^2 of the other: gravity
    up = {sum(k) for k in bracket({(0, 0, 2, 2): 1}, {(2, 2, 0, 0): 1}, n)}
    ok = closed and three == (20, 20) and four == (35, 35) and up == ({6} if not mut else {4})
    return ok, "two with two gives two; from one of three all %d; from gravity's push^2 x push^2 all %d of four; four " \
        "with four gives %s" % (three[0], four[0], sorted(up))


def h22(mut=False):
    """a thing's shares go along with it: what is done to one half alone changes no share (exact)"""
    n, V0 = 3, None
    pair = one_letter_pair(0, 1, n)                                      # things 0 and 1 share; 2 is an empty place
    V0 = mul(pair, tr(pair))
    p = [0, 2, 1, 3, 5, 4]
    over = [[int(j == p[i]) for j in range(6)] for i in range(6)]        # thing 1 goes over whole to place 2
    V = mul(mul(over, V0), tr(over))
    ok = split(V0, {0}, n) and split(V, {0}, n) and not split(V, {1}, n) != mut
    a, b = numeric_bits(V0, {0}, n), numeric_bits(V, {0}, n)
    return ok and abs(a - b) < 1e-9 and numeric_bits(V, {2},
        n) > .5, "%.3f bits before, %.3f after, now with the far place" % (a, b)


# ----------------------------------------------------------------------------------------------------- 2. the write,
# in bits
def h23(mut=False):
    """one lane that crosses in a clock, its push spread half its push hbar/r: k = part x clocks / 4"""
    k = [c / 4 for c in CROSS]
    one = [bits(x) for x in k]
    allb = [LANES * b for b in one]
    short = [N / b for b in allb]
    row("one lane, one clock: net crossing k", *k, "-", "estimate of its spread")
    row("  bits it makes between ours and outside", *one, "bits", "exact on k")
    row("all lanes, each a clock", *allb, "bits", "the same")
    row("  the write asks for more, times", *short, "", "the same")
    slope = [(1 - 1 / 4) * 1 * .5 * c for c in CROSS]                   
        # a quarter is left one radius off; place spread r
    ok = all(1e38 < s < (1e44 if not mut else 1e30) for s in short) and 1.9e27 < LANES < 2.2e27
    ok = ok and all(1 < s / x < 2 for s, x in zip(slope, k))            
        # time x depth by its slope: as much, at most x 1.5
    return ok, "a lane %s bits; all %.1e lanes %s; short by %s" % ("; ".join("%.0e" % b for b in one), LANES,
        "; ".join("%.0e" % b for b in allb), "; ".join("%.0e" % s for s in short))


def h24(mut=False):
    """what it would take: 12.3 bits a lane; field x clocks 25 (three couples) or 7,200 (one)"""
    need = N / LANES
    k3, k1 = solve(need / 3), solve(need)
    clocks = [4 * k3 / c for c in CROSS]
    secs = [c * t for c, t in zip(clocks, CLK)]
    stay = [LANES * bits(c * w / t / 4) for c, w, t in zip(CROSS, WRITE, CLK)]
    row("k that a lane needs, over three couples; over one", k3, k1, "-", "exact")
    row("a lane would have to stay in the crossing, clocks", *clocks, "clocks", "exact on k")
    row("  that is", *secs, "s", "the same")
    row("if every lane stayed for the whole write", *stay, "bits", "the same")
    ok = abs(need - 12.26) < .02 and 5 < k3 < 8 and 1500 < k1 < 2100 and all(1e24 < s < 1e27 for s in stay)
    if mut:
        ok = ok and need < 12
    return ok, "%.2f bits a lane; k %.1f; %.0f; to stay %s clocks, %s s, the write lasts %s s; all staying: %s " \
        "bits, 1 in %s" % (
        need, k3, k1, "; ".join("%.0e" % c for c in clocks), "; ".join("%.1e" % s for s in secs),
        "; ".join("%.1e" % w for w in WRITE), "; ".join("%.0e" % s for s in stay), "; "
        "".join("%.0f" % (N / s) for s in stay))


def h25(mut=False):
    """the law's two ends: k^2 (log2 1/k^2 + 1.44) when small, log2(e k) when large; never more than that a couple"""
    ok = True
    for k in (1e-3, 1e-2):
        ok = ok and abs(f_bits(math.sqrt(1 + 4 * k * k)) / (k * k * (math.log2(1 / k**2) + math.log2(math.e))) - 1) < .01
    for k in (10, 1e3):
        ok = ok and abs(bits(k) - math.log2(math.e * k)) < .01
    whole = 3 * S0 / (4 * math.pi)                                       # E r/(hbar c): the README's action in one clock
    top = [math.log2(math.e * whole * w / c) for w, c in zip(WRITE, CLK)]
    row("most bits in one couple of amounts, the whole README's action in it for the whole "
        "write", *top, "bits", "computed")
    row("  couples of amounts that the write then needs at least", N / top[0], N / top[1], "", "computed")
    return ok and all(150 < x < 165 for x in
        top) != mut, "k 0.1, 1, 10, 1000: %s bits; the README's whole action, %.0e a " \
        "clock, all write long: %.0f; %.0f bits; couples needed %.1e" % ("; "
        "".join("%.3g" % bits(k) for k in (.1, 1, 10, 1000)),
                                                                        whole, *top, N / top[1])


# ------------------------------------------------------------------------------- after the print page of 902 (its 4,
# 5, 0.8)
CEIL = max(2 * math.sqrt(x * (1 - x)) * math.log2(x / (1 - x)) for x in np.linspace(.5, .9999, 200001))


def h26(mut=False):
    """from rest: of the table's 36 only 8 directions make a share, for the turns don't; of gravity's parts all 16 do"""
    def first(H, n, side):                                              
        # change of the rest state's mixed block, at once
        X = mul(J(n), H)
        V = [[x + y for x, y in zip(r, s)] for r, s in zip(X, tr(X))]
        A = [i for i in range(2 * n) if i % n in side]
        B = [i for i in range(2 * n) if i % n not in side]
        return [V[i][j] for i in A for j in B]
    hs, h1s = [], []
    for a in range(8):
        for b in range(a, 8):
            H = [[0] * 8 for _ in range(8)]
            H[a][b] = H[b][a] = 1
            hs.append(first(H, 4, {0, 1}))
            h1s.append(first(H, 4, {0}))
    ps = []
    for a in range(8):
        for b in range(a, 8):
            H = [[0] * 16 for _ in range(16)]
            H[8 + a][8 + b] = H[8 + b][8 + a] = 1
            ps.append(first(H, 8, {0, 1, 2, 3}))
    t, g, o = rank(hs), rank(ps), rank(h1s)
    row("table's moves, two pairs against two: directions that share from rest; from some state", t, 16, "of "
        "36", "exact")
    row("gravity's parts, ours against outside: from rest; from some state", g, 16, "of 36", "exact")
    return t == (8 if not mut else 16) and g == 16 and o == 6, "table %d of its 16, the other 8 are plain turns; one " \
        "pair against three %d of 12; gravity %d of 16" % (t, o, g)


def h27(mut=False):
    """the ceiling for any start and any one-sided help: 1.912 bits x (the part that can't be split) x time / hbar"""
    m = 70.0
    u = .3
    print70 = CEIL * GN * m * m / HB * 2 * u * u / (1 - 4 * u * u)       # READ, PRINT36-902, 4: 1.7e27 a second
    cross = [LANES * CEIL * c / 2 for c in CROSS]                        # J = h c p/2 a lane, p = hbar/r, one clock
    short = [N / c for c in cross]
    stay = [c * w / t for c, w, t in zip(cross, WRITE, CLK)]
    whole = .5 * 3 * S0 / (4 * math.pi)                                  # two whole READMEs at r: phase a clock
    gap = [CEIL * whole * (1 / (d * d) - 1 / (d * d + 4)) / 2 for d in (1.2, 2.0)]
    clocks = [N / g for g in gap]
    row("ceiling, two of 70 kg a metre apart, each free in 0.3 m", print70, print70, "bits a second", "READ law, "
        "computed")
    row("ceiling, all lanes crossing, a clock each", *cross, "bits", "the same")
    row("  the write asks for more, times", *short, "", "the same")
    row("ceiling, if all lanes stayed for the whole write", *stay, "bits", "the same")
    row("ceiling, README against README at the gap 1.2; 2.0 r: bits a clock", *gap, "bits", "estimate")
    row("  clocks for all N at that ceiling", *clocks, "clocks", "estimate")
    small = all(bits(k) <= CEIL * k for k in np.logspace(-6, 3, 60))
    ok = abs(CEIL - 1.9123) < 1e-3 and 1.6e27 < print70 < 1.8e27 and all(1e20 < s < 1e23 for s in short) and small
    if mut:
        ok = ok and max(cross) > N
    return ok, "1.912; 70 kg %.1e a second; crossing at most %s bits, short by %s; staying %s; two READMEs at the gap " \
        "%s a clock, all N in %s clocks" % (print70, *("; "
        "".join("%.0e" % x for x in v) for v in (cross, short, stay, gap)),
                                            "; ".join("%.0f" % x for x in clocks))


def h28(mut=False):
    """marks: which part of the FIELD carries is a choice; what is shared isn't, once each thing keeps its own flow"""
    rnd, ok, moved, g = random.Random(28), True, 0, ruler(8)
    for _ in range(30):
        k = [0, rnd.randint(-3, 3), 0, 0, rnd.randint(1, 4), 0, 0, 0]    # the slope between still things
        kk = sum(g[i] * k[i] ** 2 for i in range(8))
        T = [[0] * 8 for _ in range(8)]
        for _ in range(3):                                               # a thing that keeps its flow: k.T = 0
            v = [rnd.randint(-2, 2) for _ in range(8)]
            s = sum(g[i] * k[i] * v[i] for i in range(8))
            w = [kk * x - s * y for x, y in zip(v, k)] if not mut else v
            T = [[o + x * y for o, y in zip(r, w)] for r, x in zip(T, w)]
        z = [rnd.randint(1, 3) for _ in range(8)]
        dh = [[k[i] * z[j] + k[j] * z[i] for j in range(8)] for i in range(8)]       # new marks
        ok = ok and sum(g[i] * g[j] * T[i][j] * dh[i][j] for i in range(8) for j in range(8)) == 0
        moved += any(dh[i][j] for i in range(4) for j in range(4, 8))    # the sixteen of the field do change
    # an even crossing at one spot can be turned away; but the turn mixes ours into outside, so the cut goes along
    S = [[Fr(int(i == j)) for j in range(8)] for i in range(8)]
    S[1][4] = S[4][1] = Fr(1, 3)
    L = [[Fr(int(i == j)) for j in range(8)] for i in range(8)]
    L[4][1] = -Fr(1, 3)
    Z = mul(mul(L, S), tr(L))
    away = not any(Z[i][j] for i in range(4) for j in range(4, 8)) and any(L[i][j] for i in range(4, 8) for j in
        range(4))
    return ok and moved == 30 and away, "30 things: new marks change the field's sixteen, the answer by nought; an " \
    "even " \
        "crossing goes away with the cut"


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22, h23,
    h24, h25, h26, h27, h28]


def selftest():
    t0, bad = time.time(), 0
    for h in CHECKS:
        t = time.time()
        ok, msg = h()
        bad += not ok
        print("%-4s %s  %s\n       %s  [%.1f s]" % (h.__name__, "ok "
            "" if ok else "BAD", h.__doc__.split("\n")[0], msg, time.time() - t))
    print("%d checks, %d bad, %.0f s" % (len(CHECKS), bad, time.time() - t0))
    return bad


def mutants():
    t0, missed = time.time(), []
    for h in CHECKS:
        try:
            ok = h(True)[0]
        except Exception as e:                                           # a crash would hide a broken control
            missed.append("%s crashed: %r" % (h.__name__, e))
            continue
        if ok:
            missed.append(h.__name__)
    print("%d broken copies, %d not caught %s, %.0f s" % (len(CHECKS), len(missed), missed, time.time() - t0))
    return len(missed)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--tsv":
        for h in CHECKS:
            h()
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "SHARE36-902.tsv"), "w") as fh:
            fh.write("what\tsmallest l (or first)\tlargest l (or second)\tunit\thow sure\n")
            for w, a, b, u, s in ROWS:
                fh.write("%s\t%.4g\t%.4g\t%s\t%s\n" % (w, a, b, u, s))
        print(len(ROWS), "rows")
        sys.exit(0)
    rc = 0
    if arg in ("", "--selftest"):
        rc += selftest()
    if arg in ("", "--mutants"):
        rc += mutants()
    sys.exit(1 if rc else 0)
