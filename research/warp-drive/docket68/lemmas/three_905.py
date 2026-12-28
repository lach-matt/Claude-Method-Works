#!/usr/bin/env python3
"""three_905.py -- is entanglement between two positions a matter of three? (item 905)            Page: THREE-905.md

Own code; nothing of the record's scripts is imported.  Three sets of 36, never mixed: gravity's PARTS, the empty bulk's
moves (nine numbers, two of them time, eta kept), the TABLE'S moves (four places, four pushes, pairing kept).
exact:    j1, j2, j5, j6, j9 to j22, j24, j25 (whole numbers, fractions, z3, or a closed form tried in floats)
computed: j3, j4, j7, j8, j23
READ:     N = 2.5e28 bits (SHARE-873.md); 344 cells, 8,385 (M's paper, Law 3); the five stages (bulk_index.py, item 216)
recalled: S(n) - S(xn) is a floor for what can be used; the floor of t3b (Giedke and others 2003)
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

N = 2.5e28
BUG = None
ROWS = []


def bug(k):
    return BUG == k


def row(what, val, unit, how):
    r = (what, val, unit, how)
    if r not in ROWS:
        ROWS.append(r)


# ---------------------------------------------------------------- small tools
def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def g(nu):
    a, b = (nu + 1) / 2, (nu - 1) / 2
    return a * math.log2(a) - (b * math.log2(b) if b > 0 else 0.0)


def ent(rho):
    w = np.linalg.eigvalsh(rho)
    return float(-sum(x * math.log2(x) for x in w if x > 1e-14))


def red(psi, dims, keep):
    k = len(dims)
    T = np.asarray(psi, dtype=complex).reshape(dims)
    drop = [i for i in range(k) if i not in keep]
    T = np.transpose(T, list(keep) + drop).reshape(int(np.prod([dims[i] for i in keep])), -1)
    return T @ T.conj().T


def eof(rho):
    """what it costs to make a pair of yes-or-no's (Wootters)"""
    sy = np.array([[0, -1j], [1j, 0]])
    Y = np.kron(sy, sy)
    w = np.sort(np.sqrt(np.abs(np.linalg.eigvals(rho @ Y @ rho.conj() @ Y))))[::-1]
    c = max(0.0, w[0] - w[1] - w[2] - w[3])
    return h2((1 + math.sqrt(max(0.0, 1 - c * c))) / 2), c


def ppt(rho):
    R = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return float(np.linalg.eigvalsh(R)[0])


def rank(M, p=1000003):
    M = [[x % p for x in r] for r in M]
    r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        q = next((i for i in range(r, len(M)) if M[i][c]), None)
        if q is None:
            continue
        M[r], M[q] = M[q], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r


def sym_moves(n):
    """the table's kind for n pairs: X = J S, S any symmetric table on 2n letters"""
    m = 2 * n
    J = np.zeros((m, m), dtype=int)
    J[:n, n:] = np.eye(n, dtype=int)
    J[n:, :n] = -np.eye(n, dtype=int)
    out = []
    for i in range(m):
        for j in range(i, m):
            S = np.zeros((m, m), dtype=int)
            S[i, j] = S[j, i] = 1
            out.append(J @ S)
    return out, J


def bulk_moves(D):
    """the empty bent bulk of D directions: D + 1 numbers, two of them time; X^T eta + eta X = 0"""
    eta = np.diag([-1, -1] + [1] * (D - 1))
    out = []
    for i in range(D + 1):
        for j in range(i + 1, D + 1):
            A = np.zeros((D + 1, D + 1), dtype=int)
            A[i, j], A[j, i] = 1, -1
            out.append(eta @ A)
    return out, eta


# ---------------------------------------------------------------- the checks
def j1():
    """a look at the difference alone makes two that share nothing share a whole bit; neither side has any of it"""
    plus = np.array([1, 1, 1, 1]) / 2.0
    alike, unlike = np.diag([1, 0, 0, 1]), np.diag([0, 1, 1, 0])
    if bug("j1"):
        alike = np.diag([1, 0, 0, 0])
    ok, tot = True, np.zeros((4, 4))
    for P in (alike, unlike):
        v = P @ plus
        p = float(v @ v)
        v = v / math.sqrt(p)
        tot = tot + p * np.outer(v, v)
        r = red(v, (2, 2), [0])
        ok &= abs(p - 0.5) < 1e-12 and np.allclose(r, np.eye(2) / 2) and abs(ent(r) - 1) < 1e-12
    # nobody who has the difference: the two share nothing (no negative number after the half turn)
    ok &= ppt(tot) > -1e-12
    # four differences, two yes-or-no's a pair, and each side alone always the same
    Z, X = np.diag([1, -1]), np.array([[0, 1], [1, 0]])
    ZZ, XX = np.kron(Z, Z), np.kron(X, X)
    ok &= not (ZZ @ XX - XX @ ZZ).any()
    seen = set()
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        P = (np.eye(4) + a * ZZ) @ (np.eye(4) + b * XX) / 4
        w, V = np.linalg.eigh(P)
        ok &= abs(w[-1] - 1) < 1e-12 and abs(w[-2]) < 1e-12
        ok &= np.allclose(red(V[:, -1], (2, 2), [0]), np.eye(2) / 2) and np.allclose(red(V[:, -1], (2, 2), [1]),
            np.eye(2) / 2)
        seen.add((a, b))
    return ok and len(seen) == 4


def j2():
    """two that share nothing: (spread of the difference) x (spread of the sum of pushes) is never under hbar"""
    import z3
    a, b, c, d = z3.Reals("a b c d")
    lo = z3.RealVal("9/10") if bug("j2") else z3.RealVal(1)
    s = z3.Solver()
    s.set("timeout", 20000)
    # spreads squared of the places a, b; of the pushes c, d, each a c >= 1/4 (hbar = 1)
    s.add(a > 0, b > 0, c > 0, d > 0, a * c >= z3.RealVal("1/4") * lo, b * d >= z3.RealVal("1/4") * lo, (a + b) * (c +
        d) < 1)
    one = s.check() == z3.unsat
    t = z3.Solver()                      # reached: a = b, c = d = 1/4a
    t.set("timeout", 20000)
    t.add(a == b, c == d, a == 1, c == z3.RealVal("1/4"), (a + b) * (c + d) == 1)
    u1, v1, u2, v2, l = z3.Reals("u1 v1 u2 v2 l")
    m = z3.Solver()                      # and mixing never helps
    m.set("timeout", 20000)
    m.add(u1 > 0, v1 > 0, u2 > 0, v2 > 0, l >= 0, l <= 1, u1 * v1 >= 1, u2 * v2 >= 1,
          (l * u1 + (1 - l) * u2) * (l * v1 + (1 - l) * v2) < 1)
    return one and t.check() == z3.sat and m.check() == z3.unsat


def look(ratio):
    """two quiet things, each of spread 1; the difference then known to 1/ratio of that: bits shared"""
    r = math.sqrt(1 + 2 * ratio**2)
    return g((r + 1 / r) / 2)


def j3():
    """bits against sharpness; tried on a grid of places too"""
    x = np.linspace(-9, 9, 401)
    ok = True
    for q in (1.0, 3.0):
        P = np.exp(-(x[:, None]**2 + x[None, :]**2) / 4 - (x[:, None] - x[None, :])**2 * q * q / 4)
        s = np.linalg.svd(P, compute_uv=False)**2
        s = s / s.sum()
        num = -sum(p * math.log2(p) for p in s if p > 1e-16)
        ok &= abs(num - look(q if not bug("j3") else q * 1.1)) < 1e-6
    vals = [look(q) for q in (1, 10, 1000)]
    for q, v in zip((1, 10, 1000), vals):
        row(f"difference known to 1/{q} of the spread", v, "bits", "computed from a closed form")
    return ok and [round(v, 2) for v in vals] == [0.40, 3.27, 9.91]


def j3b():
    """the least that must be shared if spread x spread is hbar/F, any state (recalled); rises with F, nought at 1"""
    def f(F):
        d = 1.0 / F
        cp, cm = (d**-0.5 + d**0.5)**2 / 4, (d**-0.5 - d**0.5)**2 / 4
        return cp * math.log2(cp) - (cm * math.log2(cm) if cm > 0 else 0)
    v = [f(F) for F in (1, 2, 10, 1000)]
    if bug("j3b"):
        v[0] = 0.1
    for F, x in zip((2, 10, 1000), v[1:]):
        row(f"spread x spread = hbar/{F}", x, "bits at least", "recalled formula")
    return abs(v[0]) < 1e-12 and v == sorted(v) and [round(x, 2) for x in v[1:]] == [0.57, 2.77, 9.41]


def known(D):
    """one yes-or-no of a full share; the third tells it with (1 + D)/2: made of; usable at least; the third's
    own count"""
    v = math.sqrt(1 - D * D)
    return 1 - (1 - h2((1 + D) / 2)), 1 - h2((1 + v) / 2), h2((1 + v) / 2), v


def j4():
    """share + what the third can know = all there is, tried by turning the third's look about"""
    ok = True
    for D in (0.1, 0.5, 0.9):
        made, use, sb, v = known(D)
        th = math.acos(v)
        c0, c1 = np.array([1, 0]), np.array([math.cos(th), math.sin(th)])
        psi = (np.kron(np.array([1, 0, 0, 0]), c0) + np.kron(np.array([0, 0, 0, 1]), c1)) / math.sqrt(2)
        rho = red(psi, (2, 2, 2), [0, 1])
        ef, c = eof(rho)
        best = 0
        for t in np.linspace(0, math.pi, 7201):
            e = np.array([math.cos(t), math.sin(t)])
            p0 = np.array([abs(e @ c0)**2, abs(e @ c1)**2])
            tot = 0
            for q in (p0, 1 - p0):
                s = q.sum() / 2
                tot += s * h2(q[0] / q.sum()) if q.sum() > 1e-15 else 0
            best = max(best, 1 - tot)
        third = best if not bug("j4") else best / 2
        ok &= abs(ef + third - 1) < 1e-6 and abs(c - v) < 1e-7 and abs(ef - made) < 1e-7
        ok &= abs(ent(red(psi, (2, 2, 2), [2])) - sb) < 1e-9 and abs(use + sb - 1) < 1e-12
    return ok


def j5():
    """a whole of three: in common with n + in common with b = twice its own count; and three counts are a
    triangle's sides"""
    rng = np.random.default_rng(5)
    ok = True
    for dims in ((2, 2, 2), (2, 3, 4), (3, 3, 2), (4, 2, 2)):
        for _ in range(20):
            psi = rng.normal(size=int(np.prod(dims))) + 1j * rng.normal(size=int(np.prod(dims)))
            psi /= np.linalg.norm(psi)
            S = [ent(red(psi, dims, [i])) for i in range(3)]
            P = {(i, j): ent(red(psi, dims, [i, j])) for i in range(3) for j in range(i + 1, 3)}
            Ixn, Ixb = S[0] + S[1] - P[0, 1], S[0] + S[2] - P[0, 2]
            k = 2 if not bug("j5") else 1
            ok &= abs(Ixn + Ixb - k * S[0]) < 1e-9
            ok &= all(S[i] <= S[j] + S[l] + 1e-9 for i, j, l in ((0, 1, 2), (1, 0, 2), (2, 0, 1)))
    return ok


def j6():
    """the counts of three as cells: M's triangle index to the letter: 344 cells, no join fails, 8,385 meets fail"""
    cap = 8
    legs = set()
    for p, q, r in itertools.product(range(2 * cap + 1), repeat=3):      # p: x with n; q: x with b; r: n with b (halves)
        if (p + q) % 2 == 0 and (p + r) % 2 == 0 and (q + r) % 2 == 0:
            t = ((p + q) // 2, (p + r) // 2, (q + r) // 2)
            if max(t) <= cap and min(t) >= 1:                             # M's cells start at one; with noughts 369
                legs.add(t)
    tri = {t for t in itertools.product(range(1, cap + 1), repeat=3) if abs(t[0] - t[1]) <= t[2] <= t[0] + t[1]}
    if bug("j6"):
        tri = {t for t in tri if t[2] < t[0] + t[1]}
    A = np.zeros((cap + 1,) * 3, dtype=bool)
    for t in tri:
        A[t] = True
    L = np.array(sorted(tri))
    jf = mf = 0
    for i in range(len(L)):
        mx, mn = np.maximum(L[i], L[i + 1:]), np.minimum(L[i], L[i + 1:])
        jf += int((~A[mx[:, 0], mx[:, 1], mx[:, 2]]).sum())
        mf += int((~A[mn[:, 0], mn[:, 1], mn[:, 2]]).sum())
    row("cells; joins missing; meets missing, cap 8", f"{len(tri)}; {jf}; {mf}", "", "exact")
    return legs == tri and (len(tri), jf, mf) == (344, 0, 8385)


def wstate():
    p = np.zeros(8)
    p[[1, 2, 4]] = 1 / math.sqrt(3)
    return p


def j7():
    """the two kinds of three: all this or all that; one among three"""
    ghz = np.zeros(8)
    ghz[[0, 7]] = 1 / math.sqrt(2)
    W = wstate()
    if bug("j7"):
        W = ghz
    g2, w2 = red(ghz, (2, 2, 2), [0, 1]), red(W, (2, 2, 2), [0, 1])
    ok = ppt(g2) > -1e-12 and abs(ent(red(ghz, (2, 2, 2), [0])) - 1) < 1e-12
    e, c = eof(w2)
    row("one among three: each cut; two alone, to make", f"{ent(red(W, (2, 2, 2), [0])):.3f}; "
        f"{e:.3f}", "bits", "computed")
    return ok and abs(c - 2 / 3) < 1e-6 and round(e, 2) == 0.55 and round(ent(red(W, (2, 2, 2), [0])), 3) == 0.918


def j8():
    """what the three hold beyond pairs: all of it for all-or-nothing, none of it for one among three; sum
    rule, random"""
    rng = np.random.default_rng(8)
    ok = True

    def tau(psi):
        a = psi.reshape(2, 2, 2)
        d1 = a[0, 0, 0]**2 * a[1, 1, 1]**2 + a[0, 0, 1]**2 * a[1, 1, 0]**2 + a[0, 1, 0]**2 * a[1, 0, 1]**2 + a[1, 0,
            0]**2 * a[0, 1, 1]**2
        d2 = (a[0, 0, 0] * a[1, 1, 1] * a[0, 1, 1] * a[1, 0, 0] + a[0, 0, 0] * a[1, 1, 1] * a[1, 0, 1] * a[0, 1, 0]
              + a[0, 0, 0] * a[1, 1, 1] * a[1, 1, 0] * a[0, 0, 1] + a[0, 1, 1] * a[1, 0, 0] * a[1, 0, 1] * a[0, 1, 0]
              + a[0, 1, 1] * a[1, 0, 0] * a[1, 1, 0] * a[0, 0, 1] + a[1, 0, 1] * a[0, 1, 0] * a[1, 1, 0] * a[0, 0, 1])
        d3 = a[0, 0, 0] * a[1, 1, 0] * a[1, 0, 1] * a[0, 1, 1] + a[1, 1, 1] * a[0, 0, 1] * a[0, 1, 0] * a[1, 0, 0]
        return 4 * abs(d1 - 2 * d2 + (4 if not bug("j8") else 3) * d3)
    for _ in range(40):
        psi = rng.normal(size=8) + 1j * rng.normal(size=8)
        psi /= np.linalg.norm(psi)
        c1, c2 = eof(red(psi, (2, 2, 2), [0, 1]))[1], eof(red(psi, (2, 2, 2), [0, 2]))[1]
        ok &= abs(c1**2 + c2**2 + tau(psi) - 4 * np.linalg.det(red(psi, (2, 2, 2), [0])).real) < 1e-6
    ghz = np.zeros(8)
    ghz[[0, 7]] = 1 / math.sqrt(2)
    return ok and abs(tau(ghz) - 1) < 1e-12 and abs(tau(wstate())) < 1e-12


def j9():
    """pairs are blind to all-this-or-all-that: + and - look alike two by two; one among three they tell"""
    def pairs(v):
        v = np.array(v)
        T = v.reshape(2, 2, 2)
        return [np.einsum("abc,dec->abde", T, T), np.einsum("abc,dbe->acde", T, T), np.einsum("abc,ade->bcde", T, T)]
    a = [1, 0, 0, 0, 0, 0, 0, 1]
    b = [1, 0, 0, 0, 0, 0, 0, -1]
    w1, w2 = [0, 1, 1, 0, 1, 0, 0, 0], [0, 1, 1, 0, -1, 0, 0, 0]
    if bug("j9"):
        b = w2
    same = all((p == q).all() for p, q in zip(pairs(a), pairs(b)))
    diff = any((p != q).any() for p, q in zip(pairs(w1), pairs(w2)))
    return same and diff


STAGES = {"before": (1, 0, 0, 0), "opening": (1, 0, 1, 0), "realized": (1, 1, 1, 1), "closing": (0, 1, 0, 1),
          "after": (0, 1, 0, 0)}                                          # READ, lemmas/bulk_index.py


def j10():
    """217: what pairs let in too much are just the middles of three; order three closes"""
    cells = set(STAGES.values())

    def closure(k):
        return {t for t in itertools.product((0, 1), repeat=4)
                if all(any(all(c[i] == t[i] for i in I) for c in cells) for I in itertools.combinations(range(4), k))}
    mid = lambda a, b, c: tuple(sorted(t)[1] for t in zip(a, b, c))
    cur = set(cells)
    while True:
        new = cur | {mid(a, b, c) for a, b, c in itertools.combinations(sorted(cur), 3)}
        if bug("j10"):
            new = cur
        if new == cur:
            break
        cur = new
    first = {mid(a, b, c) for a, b, c in itertools.combinations(sorted(cells), 3)} - cells
    row("cells let in by pairs; of them middles of three of M's five stages", f"{len(closure(2) - cells)}; "
        f"{len(first)}", "", "exact")
    return closure(2) == cur and len(closure(2) - cells) == 3 and closure(3) == cells


def j11():
    """yes-or-no indexes of three and four coordinates, all of them: pairs suffice just when every three have
    their middle in"""
    ok = True
    for n in (3, 4):
        m = 1 << n
        S = np.arange(1 << m, dtype=np.int64)
        shut = np.ones(len(S), dtype=bool)
        for a, b, c in itertools.combinations(range(m), 3):
            d = (a & b) | (b & c) | (a & c)
            if bug("j11"):
                d = a | b | c
            if d in (a, b, c):
                continue
            shut &= ~(((S >> a) & 1 & (S >> b) & (S >> c)).astype(bool) & ~((S >> d) & 1).astype(bool))
        pair = np.ones(len(S), dtype=bool)
        for t in range(m):
            inn = np.ones(len(S), dtype=bool)
            for i, j in itertools.combinations(range(n), 2):
                mask = sum(1 << c for c in range(m) if (c >> i) & 1 == (t >> i) & 1 and (c >> j) & 1 == (t >> j) & 1)
                inn &= (S & mask) != 0
            pair &= ~(inn & ~((S >> t) & 1).astype(bool))
        ok &= bool((pair == shut).all())
        row(f"indexes of {n} yes-or-no's where pairs suffice", int(pair.sum()), f"of {len(S)}", "exact")
    return ok


def orbit(moves, places, shifts=False):
    """how many numbers of the places the moves can change (rank), exact modulo a prime"""
    R = [[int(x) for p in places for x in X @ p] for X in moves]
    if shifts:
        d = len(places[0])
        R += [[int(i == j) for _ in places for j in range(d)] for i in range(d)]
    return rank(R)


def j12():
    """two places have nothing of their own under the table's moves with shifts; three have one number; and so on"""
    rnd = random.Random(12)
    T, J = sym_moves(4)
    pl = [np.array([rnd.randint(-9, 9) for _ in range(8)]) for _ in range(5)]
    own = [8 * k - orbit(T, pl[:k], True) for k in range(1, 6)]
    alone = [8 * k - orbit(T, pl[:k]) for k in range(1, 5)]
    if bug("j12"):
        own[1] = 1
    row("numbers of their own, table's 36 and 8 shifts, 1 to 5 places", str(own), "", "exact")
    row("the same, table's 36 alone, 1 to 4 places", str(alone), "", "exact")
    return own == [0, 0, 1, 3, 6] and alone == [0, 1, 3, 6]


def j13():
    """the bulk's moves: two places have one number; both sets: 36, 28, 21, 15, 10 as places are held"""
    rnd = random.Random(13)
    B, eta = bulk_moves(8)
    T, J = sym_moves(4)
    ok = len(B) == len(T) == 36
    pl = [np.array([rnd.randint(-9, 9) for _ in range(9)]) for _ in range(4)]
    tp = [np.array([rnd.randint(-9, 9) for _ in range(8)]) for _ in range(4)]
    lb, lt = [36], [36]
    for k in range(1, 5):
        lb.append(36 - orbit(B, pl[:k]))
        lt.append(36 - orbit(T, tp[:k]))
    own = [9 * k - orbit(B, pl[:k]) - k for k in range(1, 5)]            # less the k sizes X.X, fixed in the bulk
    if bug("j13"):
        lb = lb[1:] + [6]
    row("moves left as 0 to 4 places are held, bulk's 36; table's 36", f"{lb}; {lt}", "", "exact")
    return ok and lb == lt == [36, 28, 21, 15, 10] and own == [0, 1, 3, 6]


def j14():
    """three quiet states: the turn of their product is the triangle's area over hbar; and moves of the table keep it"""
    rnd = random.Random(14)
    ok = True
    for _ in range(50):
        z = [(Fr(rnd.randint(-9, 9), rnd.randint(1, 5)), Fr(rnd.randint(-9, 9), rnd.randint(1, 5))) for _ in range(3)]
        ph = sum(Fr(1, 2) * (z[i][0] * z[(i + 1) % 3][1] - z[i][1] * z[(i + 1) % 3][0]) for i in range(3))   # Im a* b
        u, v = [z[1][k] - z[0][k] for k in (0, 1)], [z[2][k] - z[0][k] for k in (0, 1)]
        area = Fr(1, 2) * (u[0] * v[1] - u[1] * v[0])
        ok &= ph == (area if not bug("j14") else 2 * area)
    # in floats, from the states themselves on a grid of places
    x = np.linspace(-14, 14, 4001)
    st = [np.exp(-(x - a)**2 / 2 + 1j * p * (x - a / 2)) for a, p in ((0.3, 1.1), (1.7, -0.4), (-0.8, -1.3))]
    ip = lambda f, h: np.sum(f.conj() * h)
    t = np.angle(ip(st[0], st[1]) * ip(st[1], st[2]) * ip(st[2], st[0]))
    ar = 0.5 * ((1.7 - 0.3) * (-1.3 - 1.1) - (-0.4 - 1.1) * (-0.8 - 0.3))
    return ok and abs(math.remainder(t - ar, 2 * math.pi)) < 1e-9


def j15():
    """two that share fully: a step here and a step there are one step, and the turn left over is the triangle's area"""
    d = 7
    w = np.exp(2j * np.pi / d)
    X = np.roll(np.eye(d), 1, axis=0)
    Z = np.diag([w**k for k in range(d)])
    half = (d + 1) // 2                                                    # w^half is the square root of w
    W = lambda a, b: w**(half * a * b % d) * np.linalg.matrix_power(X, a % d) @ np.linalg.matrix_power(Z, b % d)
    phi = np.eye(d).reshape(-1) / math.sqrt(d)
    ok = True
    for a, b, c, e in ((1, 2, 3, 1), (2, 5, 1, 4), (3, 3, 6, 2), (0, 1, 1, 0)):
        both = np.kron(W(a, b), W(c, e)) @ phi
        one = np.kron(W(a - c, b + e), np.eye(d)) @ phi                    # the far step seen here: (-c, e)
        cross = (b * (-c) - a * e) if not bug("j15") else (b * (-c) + a * e)
        ok &= abs(np.vdot(one, both) - w**(half * cross % d)) < 1e-9
    return ok


def j16():
    """three bodies on a sheet, their common place left out: four places, four pushes, 36 moves; 16 keep their
    common turn"""
    T, J = sym_moves(4)
    R = np.zeros((8, 8), dtype=int)                                        # letters: Z1x Z1y Z2x Z2y and pushes
    for k in (0, 2, 4, 6):
        R[k, k + 1], R[k + 1, k] = -1, 1
    vec = [(R @ X - X @ R).reshape(-1) for X in T]
    keep = 36 - rank([[int(x) for x in v] for v in vec])
    C = [R @ X - X @ R for X in T]
    CC = [R @ Y - Y @ R for Y in C]
    odd = all((R @ (R @ Y - Y @ R) - (R @ Y - Y @ R) @ R == -4 * Y).all() for Y in C)      # the other 20: two turns each
    ok = keep == 16 and rank([[int(x) for x in v] for v in vec]) == 20 and odd
    V = [[int(x) for x in (R @ X - X @ R).reshape(-1)] + [int(x) for x in (X + X.T).reshape(-1)] for X in T]
    ok &= 36 - rank(V) == 8                                                
        # eight of the 16 come round: two and two, as in 870
    # motion: half push squared = |w| pi squared, when nothing turns: hydrogen's own table
    rnd = random.Random(16)
    for _ in range(30):
        x1, y1, x2, y2 = [Fr(rnd.randint(-9, 9)) for _ in range(4)]
        pi = [Fr(rnd.randint(-9, 9), 3) for _ in range(3)]
        L = [[x1, y1, -x2, -y2], [x2, y2, x1, y1], [-y2, x2, y1, -x1]]
        P = [sum(L[i][k] * pi[i] for i in range(3)) for k in range(4)]
        q2 = x1**2 + y1**2 + x2**2 + y2**2
        w = [(x1**2 + y1**2 - x2**2 - y2**2) / 2, x1 * x2 + y1 * y2, x2 * y1 - x1 * y2]
        turn = x1 * P[1] - y1 * P[0] + x2 * P[3] - y2 * P[2]
        fac = Fr(1, 2) if not bug("j16") else Fr(1)
        ok &= sum(t * t for t in w) * 4 == q2 * q2 and turn == 0
        ok &= Fr(1, 2) * sum(p * p for p in P) == fac * q2 * sum(t * t for t in pi)
    row("moves of three bodies on a sheet; that keep the common turn; that change it by two", f"{len(T)}; {keep}; "
        f"{36 - keep}", "", "exact")
    return ok and len(CC) == 36


def j17():
    """three bodies tied by springs on a sheet: as many states as hydrogen's shells; with a common turn J, as
    with J lines"""
    ok = True
    for Jt in range(0, 4):
        for lev in range(0, 12):
            cnt = 0
            for a in range(lev + 1):
                b = lev - a
                cnt += sum(1 for m1 in range(-a, a + 1, 2) for m2 in range(-b, b + 1, 2) if m1 + m2 == Jt)
            n = Fr(lev, 2) + 1
            want = n * n - Fr(Jt, 2)**2 if (lev - Jt) % 2 == 0 and lev >= Jt else 0
            if bug("j17") and Jt == 1:
                want = n * n
            ok &= cnt == want
    return ok


def j18():
    """bodies on a line and bulks of even many directions: 3, 10, 21, 36; what comes round differs from 21 on"""
    ok, tab = True, []
    for n in range(1, 5):
        T, J = sym_moves(n)
        B, eta = bulk_moves(2 * n)
        def round_(gen):                                                    # moves that come round: X^T = - X
            V = [[int(x) for x in (X + X.T).reshape(-1)] for X in gen]
            return len(gen) - rank(V)
        tab.append((len(T), len(B), round_(T), round_(B)))
    if bug("j18"):
        tab[2] = (21, 21, 9, 9)
    row("pairs 1 to 4: table's kind, bulk's kind, come round (table, bulk)", str(tab), "", "exact")
    # of three: every move is of one body or of two
    one, two = 3 * 3, 3 * 4
    ok &= one + two == 21
    left = {(k, D): (lambda p: p * (2 * p + 1))((k - 1) * D) for k in (2, 3, 4, 5) for D in (1, 2, 3, 4)}
    ok &= left[3, 1] == 10 and left[3, 2] == left[2, 4] == left[5, 1] == 36 and left[4, 1] == 21 and left[2, 1] == 3
    return ok and tab == [(3, 3, 1, 1), (10, 10, 4, 4), (21, 21, 9, 11), (36, 36, 16, 22)]


def third(om, Om, c):
    """two alike (swing om) tied to one and the same third (swing Om) by c q (x + n); at rest"""
    K = np.array([[om**2, 0, c], [0, om**2, c], [c, c, Om**2]])
    w, V = np.linalg.eigh(K)
    if w[0] <= 0:
        return None
    X, P = V @ np.diag(1 / (2 * np.sqrt(w))) @ V.T, V @ np.diag(np.sqrt(w) / 2) @ V.T
    A, B = X[:2, :2], P[:2, :2]
    F = np.diag([1, -1])
    nu = np.sqrt(np.abs(np.linalg.eigvals(A @ F @ B @ F)))
    neg = max(0.0, -math.log2(2 * min(nu.real)))
    sb = g(2 * math.sqrt(X[2, 2] * P[2, 2]))
    de = math.sqrt(om**2 * Om**2 - 2 * c * c)
    closed = 0.5 * math.log2(om * math.sqrt(om**2 + Om**2 + 2 * de) / (om**2 + de))
    e = 2.0**-neg
    cp, cm = (e**-0.5 + e**0.5)**2 / 4, (e**-0.5 - e**0.5)**2 / 4          # to make, two alike (recalled, 2003)
    made = cp * math.log2(cp) - (cm * math.log2(cm) if cm > 0 else 0)
    return neg, closed, sb, made


def j19():
    """two that touch only one and the same third share at rest, always, however weak the tie and whatever the third"""
    ok = True
    for Om in (0.1, 1.0, 10.0, 100.0):
        for f in (0.05, 0.3, 0.7, 0.99):
            c = f * Om / math.sqrt(2)
            neg, cl, sb, made = third(1.0, Om, c)
            ok &= cl > 0 and abs(neg - (cl if not bug("j19") else 1.2 * cl)) < 1e-9
    for Om in (0.1, 1.0, 10.0, 100.0):
        r = third(1.0, Om, 0.7 * Om / math.sqrt(2))
        row(f"third's swing {Om:g} of theirs, same pull: two share, to make; third keeps", f"{r[3]:.2g}; "
            f"{r[2]:.2g}", "bits", "computed")
    a, b = third(1.0, 1.0, 0.7 / math.sqrt(2)), third(1.0, 100.0, 70 / math.sqrt(2))
    rng = np.random.default_rng(19)                                        
        # uneven ties, a third of many swings, one mix felt
    for _ in range(200):
        m = int(rng.integers(1, 5))
        u = rng.normal(size=2)
        u /= np.linalg.norm(u)
        M = rng.normal(size=(m, m))
        K = np.zeros((2 + m, 2 + m))
        K[:2, :2] = np.eye(2)
        K[2:, 2:] = M @ M.T + 0.2 * np.eye(m)
        c = rng.normal(size=m)
        c *= math.sqrt(0.6 / (c @ np.linalg.solve(K[2:, 2:], c)))
        K[:2, 2:] = np.outer(u, c)
        K[2:, :2] = K[:2, 2:].T
        w, V = np.linalg.eigh(K)
        X, P = (V @ np.diag(1 / (2 * np.sqrt(w))) @ V.T)[:2, :2], (V @ np.diag(np.sqrt(w) / 2) @ V.T)[:2, :2]
        F = np.diag([1, -1])
        nu = min(np.sqrt(np.abs(np.linalg.eigvals(X @ F @ P @ F))))
        ok &= bool(w[0] > 0 and 2 * nu < 1 - 1e-9 * abs(u[0] * u[1]))
    return ok and a[3] < a[2] and b[3] > 3 * b[2]


def j20():
    """the third joins and lets go: a whole bit; the same joining, not let go: nothing for the two alone, a bit
    with the third"""
    def cn(c, t):
        M = np.zeros((8, 8), dtype=int)
        for s in range(8):
            b = [(s >> 2) & 1, (s >> 1) & 1, s & 1]
            if b[c]:
                b[t] ^= 1
            M[b[0] * 4 + b[1] * 2 + b[2], s] = 1
        return M
    x, n, b = 0, 1, 2
    s0 = np.zeros(8)
    s0[[0, 4]] = 1 / math.sqrt(2)
    held = cn(b, n) @ cn(x, b) @ s0
    free = cn(x, b) @ held
    if bug("j20"):
        free = held
    ef = eof(red(free, (2, 2, 2), [0, 1]))[0]
    eh = eof(red(held, (2, 2, 2), [0, 1]))[0]
    return abs(ef - 1) < 1e-6 and eh < 1e-6 and abs(ent(red(held, (2, 2, 2), [0])) - 1) < 1e-9 and ent(red(free, (2,
        2, 2), [2])) < 1e-9


def j21():
    """the method's trade among three: a yes-or-no with totals kept has three ways, one among three; never
    all-or-nothing"""
    ways = [sum(1 for t in itertools.product((0, 1), repeat=3) if sum(t) == k) for k in range(4)]
    flips = [t for t in itertools.product((0, 1), repeat=3) if sum(t) == sum(1 - a for a in t)]
    ok = ways == [1, 3, 3, 1] and not flips
    # three cells and their middle: the legs are the triangle's
    rnd = random.Random(21)
    for _ in range(200):
        c = [[rnd.randint(0, 9) for _ in range(6)] for _ in range(3)]
        m = [sorted(t)[1] for t in zip(*c)]
        if bug("j21"):
            m = [min(t) for t in zip(*c)]
        d = lambda a, b: sum(abs(p - q) for p, q in zip(a, b))
        ok &= all(2 * d(c[i], m) == d(c[i], c[j]) + d(c[i], c[k]) - d(c[j], c[k]) for i, j, k in ((0, 1, 2), (1, 0,
            2), (2, 0, 1)))
    best = max((h2(p), p) for p in [i / 1000 for i in range(1001)])
    row("a yes-or-no among three: ways; each cut at even weights; two alone", f"3; {h2(1 / 3):.3f}; "
        f"0.550", "bits", "exact, computed")
    return ok and best[1] == 0.5


def j22():
    """seven directions: seven lengths leave two places, eight one; on a sheet two and three"""
    rnd = random.Random(22)
    ok = True
    for D in (2, 3, 7):
        marks = [[Fr(rnd.randint(-9, 9)) for _ in range(D - 1)] + [Fr(0)] for _ in range(D)]
        p = [Fr(rnd.randint(-9, 9)) for _ in range(D - 1)] + [Fr(3)]
        q = p[:-1] + [Fr(-3)]
        dd = lambda a, b: sum((x - y)**2 for x, y in zip(a, b))
        ok &= all(dd(m, p) == dd(m, q) for m in marks)                     # D marks on a face: a mirror twin
        extra = [Fr(rnd.randint(-9, 9)) for _ in range(D - 1)] + [Fr(2) if not bug("j22") else Fr(0)]
        ok &= dd(extra, p) != dd(extra, q)
        A = [[int(2 * (m[k] - extra[k])) for k in range(D)] for m in marks]
        ok &= rank(A) == D                                                 
            # D + 1 lengths: straight equations, one answer
    return ok


def j23():
    """what a little knowing costs of N"""
    out = {}
    for D in (0.01, 0.1, 0.5):
        made, use, sb, v = known(D)
        out[D] = (1 - made, 1 - use)
        row(f"third tells each yes-or-no right in {50 + 50 * D:g} of 100: less to make; less usable at most",
            f"{N * (1 - made):.1e}; {N * (1 - use):.1e}", f"bits of {N:g}", "computed")
    lo, hi = 1e-20, 1e-3                                                    # one usable bit of all N
    f = lambda D: N * (lambda x: x * (math.log2(1 / x) + 1 / math.log(2)))(D * D / 4)
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) < 1 else (lo, mid)
    row("knowing of each that costs one bit of N", lo, "2 x (right - 1/2)", "computed")
    whole = math.sqrt(2 / N)                                                # as one thing of N parts: v^N = 1/e
    row("knowing of each part that ends an all-or-nothing of N parts", whole, "the same", "computed")
    if bug("j23"):
        lo *= 3
    return (f"{out[0.01][0]:.1e}", f"{out[0.01][1]:.1e}") == ("7.2e-05",
        "4.2e-04") and f"{lo:.1e}" == "1.2e-15" and f"{whole:.0e}" == "9e-15"


def j24():
    """a tie that sees only the difference always holds an amount of the one times one of the other; frames; planes"""
    ok = True
    # flat, D ways: - d/dx d/dy f(|x - y|): numbers f'' along, f'/r across: both nought only if f is even
    for D, pw in ((2, -1), (3, -1), (7, -6), (3, 2)):
        r = Fr(3)
        f1, f2 = pw * r**(pw - 1), pw * (pw - 1) * r**(pw - 2)
        ok &= (f2, f1 / r) != (0, 0)
    # on a line one exception, an even pull; with a way across there is none
    f1, f2 = Fr(5), Fr(0)
    ok &= f2 == 0 and f1 / Fr(3) != 0
    # two whole skies, planes and walls in: six moves of our sky, two spots: one number is left, how far apart along
    # the sky
    mv = []
    for i in range(3):
        mv.append([int(k == i) for k in range(3)] * 2)
    s, t = [2, 5, -3], [7, -1, 4]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        v = []
        for q in (s, t):
            u = [0, 0, 0]
            u[i], u[j] = q[j], -q[i]
            v += u
        mv.append(v)
    left = 6 - rank(mv if not bug("j24") else mv[:3])
    # whom one asks: seen by the third the two share nothing, seen by the first the other two share a bit
    seen_c = np.array([1, 0, 1, 0]) / math.sqrt(2)                          # first in doubt, second not
    CN = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
    seen_a = CN @ seen_c
    ok &= ent(red(seen_c, (2, 2), [0])) < 1e-9 and abs(ent(red(seen_a, (2, 2), [0])) - 1) < 1e-9
    return ok and left == 1


def j25():
    """three single pairs, from rest by any of the table's moves: whatever all three share, some two of them
    share alone"""
    rng = np.random.default_rng(25)
    T, J = sym_moves(3)
    ok = True
    for _ in range(300):
        G = sum(rng.normal() * 0.5 * X for X in T)
        S = np.eye(6)
        term = np.eye(6)
        for k in range(1, 40):
            term = term @ G / k
            S = S + term
        s = S @ S.T
        loc = lambda k: [k, k + 3]
        a2 = [np.linalg.det(s[np.ix_(loc(k), loc(k))]) for k in range(3)]
        some = False
        for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
            idx = [i, j, i + 3, j + 3]
            t = s[np.ix_(idx, idx)]
            F = np.diag([1, 1, 1, -1 if not bug("j25") else 1])
            Om = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
            nu = min(abs(np.linalg.eigvals(1j * Om @ F @ t @ F)))
            sh = nu < 1 - 1e-9
            ok &= sh == (a2[k] < a2[i] + a2[j] - 1 - 1e-9)
            some |= bool(sh)
        ok &= some
    return ok


CHECKS = [j1, j2, j3, j3b, j4, j5, j6, j7, j8, j9, j10, j11, j12, j13, j14, j15, j16, j17, j18, j19, j20, j21, j22,
    j23, j24, j25]


def selftest(loud=True):
    bad = 0
    for f in CHECKS:
        t = time.time()
        try:
            ok = bool(f())
        except Exception as e:                                              # a check that breaks has failed
            ok = False
            if loud:
                print("   ", type(e).__name__, e)
        bad += not ok
        if loud:
            print(f"{'ok  ' if ok else 'FAIL'} {f.__name__:4s} {time.time() - t:5.2f}s  {f.__doc__}")
    return bad


def mutants():
    global BUG
    left = []
    for f in CHECKS:
        BUG = f.__name__
        try:
            if f():
                left.append(BUG)
        except Exception:
            pass
    BUG = None
    print(f"{len(CHECKS)} broken copies, {len(CHECKS) - len(left)} caught", left or "")
    return len(left)


if __name__ == "__main__":
    a = sys.argv[1:]
    rc = 0
    if not a or "--selftest" in a or "--tsv" in a:
        rc = selftest("--tsv" not in a)
    if not a or "--mutants" in a:
        rc += mutants()
    if "--tsv" in a or "--rows" in a:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "THREE-905.tsv"), "w") as fh:
            fh.write("what\tvalue\tunit\thow\n")
            for r in ROWS:
                fh.write("\t".join(f"{x:.4g}" if isinstance(x, float) else str(x) for x in r) + "\n")
    sys.exit(1 if rc else 0)
