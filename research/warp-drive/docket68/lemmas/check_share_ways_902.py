"""Item 902, second reader A: own sums for SHARE36-902, WAYS36-902 and PRINT36-902.  Own code; numpy, fractions.
Run: plain (values), --selftest, --mutants, --words (each old wording of the page's table stands once in its page).
Letters of the bulk: 0 time, 1 2 3 our ways, 4 the depth, 5 6 7 the walls' ways.  Nine arrows' numbers: ruler
(-,-,+7)."""
import math
import os
import re
import sys
import time
from math import comb

import numpy as np

M = {}                       # the broken copy that is on, if any
CHECKS = []
HB, C, GN, LN2 = 1.054571817e-34, 299792458.0, 6.6743e-11, math.log(2)
R = (8.5e-18, 2.1e-16)       # hole's radius, SHARE-873
EJ = (1.5e19, 6.1e17)        # README's weight as energy, J
CROSS = (2e-20, 6e-22)       # time x depth in the write, PARTS-864, 4
NBITS, LANES = 2.5e28, 2e27
L = (0.667e-9, 10.607e-6)
BETA = max(2 * math.sqrt(q * (1 - q)) * math.log2((1 - q) / q) for q in np.linspace(1e-4, .4999, 200001))


def on(k):
    return M.get('x') == k


def check(name, text):
    def deco(f):
        CHECKS.append((name, text, f))
        return f
    return deco


# ---- tools
def expm(a):
    n = max(0, int(math.ceil(math.log2(max(1e-9, np.abs(a).sum(1).max())))) + 4)
    b, out, term = a / 2 ** n, np.eye(len(a), dtype=a.dtype), np.eye(len(a), dtype=a.dtype)
    for k in range(1, 18):
        term = term @ b / k
        out = out + term
    for _ in range(n):
        out = out @ out
    return out


def g(nu):
    a, b = (max(nu, 1.) + 1) / 2, (max(nu, 1.) - 1) / 2
    return a * math.log2(a) - (b * math.log2(b) if b > 1e-300 else 0)


def Jm(n):
    j = np.zeros((2 * n, 2 * n))
    for i in range(n):
        j[2 * i, 2 * i + 1], j[2 * i + 1, 2 * i] = 1, -1
    return j


def bits(V, modes):
    """shared bits of a quiet pure state, spreads V (rest = 1), one side = the pairs in modes"""
    i = [2 * m + k for m in modes for k in (0, 1)]
    ev = np.sort(np.abs(np.linalg.eigvals(1j * Jm(len(modes)) @ V[np.ix_(i, i)])))[::2]
    return sum(g(e) for e in ev)


def closure(gens, tol=1e-7):
    """how many moves a set makes, one after another (size of the closed set of small steps)"""
    B, q = [], []

    def add(x):
        n0 = np.linalg.norm(x)
        if n0 < tol:
            return
        v = x.flatten() / n0
        for _ in (0, 1):
            for b in B:
                v = v - b * (b @ v)
        n = np.linalg.norm(v)
        if n > tol:
            B.append(v / n)
            q.append(B[-1].reshape(x.shape))
    for x in gens:
        add(x)
    i = 0
    while i < len(q):
        for j in range(i + 1):
            add(q[i] @ q[j] - q[j] @ q[i])
        i += 1
    return len(B)


def sym(n):
    out = []
    for i in range(n):
        for k in range(i, n):
            s = np.zeros((n, n))
            s[i, k] = s[k, i] = 1
            out.append(s)
    return out


J8 = Jm(4)
CROSSING = lambda s: any((a < 4) != (b < 4) for a in range(8) for b in range(8) if s[a, b])
SIXTEEN = [J8 @ s for s in sym(8) if CROSSING(s)]
TWENTY = [J8 @ s for s in sym(8) if not CROSSING(s)]

ETA = np.diag([-1., -1.] + [1.] * 7)


def turn(i, k):
    a = np.zeros((9, 9))
    a[i, k], a[k, i] = 1, -1
    return ETA @ a


ALL36 = [turn(i, k) for i in range(9) for k in range(i + 1, 9)]


def rnd_move(rng, gens, size=.4):
    return expm(sum(rng.normal() * size * x for x in gens))


# ---- SHARE
@check('c1', 'gravity\'s sixteen: any unshared state shares, uneven ones too; the twenty never; there and back nothing')
def c1():
    rng, n = np.random.default_rng(1), 64
    p = np.linspace(-4, 4, n)

    def share(f, h, K, own=0.):
        a = np.exp(-1j * K * np.outer(p, p)) * np.outer(f, h) * np.exp(-1j * own * (p[:, None] ** 2 + 2 * p[None] ** 2))
        s = np.linalg.svd(a / np.linalg.norm(a), compute_uv=False) ** 2
        return -sum(x * math.log2(x) for x in s if x > 1e-15)
    got = []
    for _ in range(12):
        f, h = (np.exp(-(p - rng.normal()) ** 2 / rng.uniform(.5, 4)) * (1 + rng.normal() * p) * np.exp(1j *
            rng.normal() *
                p ** 2) for _ in 'ab')
        got.append((share(f, h, .3), share(f, h, 0 if not on('c1') else .3, 1.7)))
    return min(a for a, _ in got) > 1e-3 and max(b for _, b in
        got) < 1e-9, 'least with, most without: %.3f, %.0e bits' % (
        min(a for a, _ in got), max(b for _, b in got))


@check('c2', 'the table\'s moves, two pairs against two: 16 and 20; letter by letter all 16 share from rest; as turns '
    'and '
             'stretches 8 do, 8 don\'t')
def c2():
    def rest(x):
        m = expm(.3 * x)
        return bits(m @ m.T, [0, 1])
    tu, st = [], []
    for a in (0, 1):
        for b in (2, 3):
            e = lambda i, k: J8 @ (np.eye(8)[:, [i]] @ np.eye(8)[[k]] + np.eye(8)[:, [k]] @ np.eye(8)[[i]])
            xx, pp, xp, px = e(2 * a, 2 * b), e(2 * a + 1, 2 * b + 1), e(2 * a, 2 * b + 1), e(2 * a + 1, 2 * b)
            tu += [xx + pp, xp - px]
            st += [xx - pp, xp + px]
    if on('c2'):
        tu[0] = tu[0] + .5 * st[0]
    lett = [rest(x) for x in SIXTEEN]
    ok = len(SIXTEEN) == 16 and len(TWENTY) == 20 and min(lett) > .1 and min(map(rest, st)) > .1 and max(map(rest,
        tu)) < 1e-9
    return ok and closure(st) == 15, 'letters %.3f each; stretches %.3f, turns %.0e; the 8 stretches make %d' % (
        min(lett), min(map(rest, st)), max(map(rest, tu)), closure(st))


@check('c3', 'WHAT SHARES IS WHAT LEADS EVERYWHERE, the table\'s 36: one-sided moves and one whole move make all 36 if '
    'and '
             'only if that move can make a share')
def c3():
    rng = np.random.default_rng(3)
    one = expm(sum(.3 * rng.normal() * x for x in TWENTY))
    trade = np.zeros((8, 8))
    trade[:4, 4:] = trade[4:, :4] = np.eye(4)
    some = expm(.4 * SIXTEEN[5])
    half = expm(math.pi / 4 * swapgen())
    made = lambda S: closure(TWENTY + [S @ x @ np.linalg.inv(S) for x in TWENTY])
    got = [made(S) for S in (one, trade @ one, some if not on('c3') else one, half)]
    return got == [20, 20, 36, 36], 'one-sided %d, whole trade %d, a small mix %d, half a trade %d' % tuple(got)


def swapgen():
    """the turn that trades the two halves, whole at a half round"""
    x = np.zeros((8, 8))
    for a, b in ((0, 2), (1, 3)):
        for i, k in ((2 * a, 2 * b), (2 * a + 1, 2 * b + 1)):
            s = np.zeros((8, 8))
            s[i, k] = s[k, i] = 1
            x = x + J8 @ s
    return x


@check('c4', 'the same for two cells of 2 and of 3 letters (READ: quant-ph/0108062, Th. 1.3, 1.4): half a trade makes '
    'all, a '
             'whole one nothing new')
def c4():
    out = []
    for d in (2, 3):
        gens = []
        for i in range(d):
            for k in range(d):
                e = np.zeros((d, d), complex)
                e[i, k] = 1
                gens += [e - e.conj().T, 1j * (e + e.conj().T)]
        one = [np.kron(x, np.eye(d)) for x in gens] + [np.kron(np.eye(d), x) for x in gens]
        sw = np.array([[float(i // d == k % d and i % d == k // d) for k in range(d * d)] for i in range(d * d)])
        real = lambda x: np.block([[x.real, -x.imag], [x.imag, x.real]])
        made = lambda V: closure([real(x) for x in one + [V @ x @ V.conj().T for x in one]])
        out += [made(sw), made((np.eye(d * d) + 1j * sw) / math.sqrt(2) if not on('c4') else sw)]
    return out == [7, 16, 17, 81], 'two letters: whole %d, half %d of 16; three: whole %d, half %d of 81' % tuple(out)


@check('c5', 'A GIVEN GRAVITY MAKES A FIELD SHARE: one field over two places, unshared; a given ruler between them '
    'alone; and '
             'a given stretch makes pairs')
def c5():
    J2, out = Jm(2), []
    for c in (0, .5, 2):
        H = np.zeros((4, 4))
        H[1, 1] = H[3, 3] = 1
        H[0, 0] = H[2, 2] = 1 + c
        H[0, 2] = H[2, 0] = -c if not on('c5') else 0
        m = expm(J2 @ H)
        out.append(bits(m @ m.T, [0]))
    n = (2 - 1) ** 2 / (4 * 2)                                           # a wave's swing doubled at a stroke
    pair = g(2 * n + 1)
    return out[0] < 1e-9 and out[1] > .1 and out[2] > .4 and abs(pair - .566) < 1e-3, \
        'ruler across 0, 0.5, 2: %.3f, %.3f, %.3f bits; a wave and its opposite, swing doubled: %.3f bits' % (*out, pair)


@check('c6', 'which of a given gravity\'s 36 parts make pairs: 28, any weight; the eight with a foot in time are marks')
def c6():
    rng, eta, res = np.random.default_rng(6), np.diag([-1.] + [1.] * 7), []
    for m in (0., .7):
        rows = []
        for _ in range(120):
            k = rng.normal(size=7)
            k *= .8 / np.linalg.norm(k)
            w = math.sqrt(.64 + m * m)
            p, q = np.array([-w, *k]), np.array([-w, *(-k if not on('c6') else k)])
            T = -(np.outer(p, q) + np.outer(q, p)) + eta * (p @ eta @ q - m * m)
            rows.append([T[a, b] * (1 if a == b else 2) for a in range(8) for b in range(a, 8)])
        rows = np.array(rows)
        res.append((int(np.linalg.matrix_rank(rows, tol=1e-9)), float('%.0e' % np.abs(rows[:, :8]).max())))
    return all(r == 28 and t < 1e-12 for r, t in res), 'parts that make pairs, size of time\'s row: %s' % res


@check('c7', 'gravity that answers: 36 amounts at each end, 28 free for things that keep their flow; weight x weight '
    '5/6, 2/3, '
             '1/2 as 8, 5, 4 directions carry')
def c7():
    eta = np.diag([-1.] + [1.] * 7)
    B = sym(8)
    Q = np.array([[np.trace(eta @ a @ eta @ b) - np.trace(eta @ a) * np.trace(eta @ b) / 6 for b in B] for a in B])
    k = np.array([0, .3, 0, 0, 1., 0, 0, 0])
    keep = 36 - np.linalg.matrix_rank(np.array([(k @ eta @ b) for b in B]).T)
    w = [1 - 1 / (D - 2 if not on('c7') else D) for D in (8, 5, 4)]
    n = [D * (D + 1) // 2 for D in (8, 5, 4)]
    gam = [1 / (1 + e) for e in (4, 1, 0)]                                 # TENSION-759: nearer than a, a to l, far off
    ok = np.linalg.matrix_rank(Q) == 36 and keep == 28 and np.allclose(w, [5 / 6, 2 / 3, 1 / 2]) and n == [36, 15, 10]
    return ok and np.allclose(gam, [.2, .5,
        1]), 'idle 0, free %d; weight x weight %.3f, %.3f, %.3f; parts %s; crossing down ' \
        'the depth 4 more at the gap' % (keep, *w, n)


@check('c8', 'the crossing\'s share: 4e39; 4e42 too little by itself, 6e20; 2e22 at the ceiling, 1.6e20; 5e21 with '
    'every '
             'joule at its most')
def c8():
    out = []
    for i in (0, 1):
        k = CROSS[i] / 4                                                 # two spreads of half hbar/r, one clock
        low = LANES * k * k * (math.log2(1 / k ** 2) + 1 / LN2)
        ceil = LANES * BETA * CROSS[i] / 2
        most = BETA * CROSS[i] * EJ[i] * (R[i] / C) / HB
        out.append([NBITS / x for x in (low, ceil, most)])
    if on('c8'):
        out[0][1] /= 1e3
    ok = all(a / 1.5 < b < a * 1.5 for a, b in zip(sum(out, []), (4e39, 6e20, 1.6e20, 4e42, 2e22, 5.5e21)))
    return ok and abs(BETA - 1.91227) < 1e-4, 'short by ' + '; '.join('%.1e, %.1e, %.1e' % tuple(o) for o in out)


@check('c9', 'two READMEs at the planes\' gap: at the ceiling all N in 25; 100 clocks; two of 70 kg: 1.7e27 a second, '
    'the '
             'first bit or two as they fall together')
def c9():
    act = NBITS * LN2 * 3 / (4 * math.pi)                                  # E x clock / hbar, five directions
    clocks = [NBITS / (BETA * act / 2 * (1 / d ** 2 - 1 / (d ** 2 + 4)) / 2) for d in (1.2, 2.0)]
    ends = [EJ[i] * R[i] / C / HB / act for i in (0, 1)]
    u = .3
    seventy = BETA * GN * 4900 / HB * 2 * u * u / (1 - 4 * u * u)

    def fall(s):
        h = np.array([[-2., 0, 2, 0], [0, 1, 0, 0], [2, 0, -2, 0], [0, 0, 0, 1]])
        m = expm(math.pi / 4 * Jm(2) @ h)                                 # the time to fall together, own unit
        return bits(m @ np.diag([s, 1 / s, s, 1 / s]) @ m.T, [0])
    b = [fall(s) for s in (.5, 1, 2)]
    t = math.pi / 2 / math.sqrt(2 * GN * 140) / (1 if not on('c9') else 9)
    ok = 20 < clocks[0] < 30 and 85 < clocks[1] < 115 and max(abs(e - 1) for e in
        ends) < .06 and 1.6e27 < seventy < 1.75e27
    return ok and 1e4 < t < 1.2e4 and 1 < min(b) and max(b) < 3, '%.0f; %.0f clocks; E x clock %.2f; %.2f of ' \
        'it; %.1e a ' \
        'second; 70 kg: %.1f h, %.1f to %.1f bits' % (*clocks, *ends, seventy, t / 3600, min(b), max(b))


@check('c10', 'a warm couple shares if and only if 16k^2 > (n^2 - 1)(n\'^2 - 1), k by its own warm spreads, not the '
    'quiet ones')
def c10():
    rng, bad, badq = np.random.default_rng(10), 0, 0
    for _ in range(3000):
        a, b = 1 + rng.exponential(2, 2)
        k = rng.exponential(2)
        q = k / math.sqrt(a * b)
        m = np.eye(4)
        m[0, 3] = m[2, 1] = 2 * q
        V = m @ np.diag([a, a, b, b]) @ m.T
        P = np.diag([1, 1, 1, -1])
        s = min(np.abs(np.linalg.eigvals(1j * Jm(2) @ P @ V @ P))) < 1 - 1e-9
        bad += s != ((16 if not on('c10') else 8) * k * k > (a * a - 1) * (b * b - 1))
        badq += s != (16 * q * q > (a * a - 1) * (b * b - 1))
    return bad == 0 and badq > 100, 'misses of 3,000: own spreads %d, quiet spreads %d' % (bad, badq)


@check('c11', 'M\'s equation: half a trade over a step D gives the bits of D tossed coins: log2 d for D = 1 only')
def c11():
    out = []
    for D in (1, 2, 3, 10, 100):
        th = math.pi / 4 if not on('c11') else math.pi / 5
        p = [comb(D, i) * math.cos(th) ** (2 * i) * math.sin(th) ** (2 * (D - i)) for i in range(D + 1)]
        out.append((-sum(x * math.log2(x) for x in p if x), math.log2(D + 1)))
    want = (1, 1.5, 1.811, 2.706, 4.369)
    return all(abs(a - w) < 2e-3 for (a, _), w in zip(out, want)) and all(a < b for a, b in out[1:]), \
        '; '.join('%.2f of %.2f' % o for o in out)


@check('c12', 'lines: on our side only the share is nought after a whole circle; on both, a trade, whole after a '
    'quarter round')
def c12():
    j = Jm(2)                                                              # letters: our two turning pushes, two outside
    def flow(both, t, gc):
        S = np.zeros((4, 4))
        S[0, 2] = S[2, 0] = gc
        if both:
            S[1, 3] = S[3, 1] = gc
        P = j.copy()
        if not both:
            P[2:, 2:] = 0                                                  # outside pushes leave one another alone
            S[0, 0] = S[1, 1] = 1
        return expm(t * P @ S)
    rnd = np.diag([1.4, 1 / 1.4, .6, 1 / .6])
    mixed = lambda m: np.abs((m @ rnd @ m.T)[:2, 2:]).max()
    a = [mixed(flow(False, t, .4)) for t in (math.pi, 2 * math.pi)]
    m = flow(True, math.pi / 2 if not on('c12') else 1., 1.)
    return a[0] > .1 and a[1] < 1e-9 and np.abs(m[:2, :2]).max() < 1e-9 and np.abs(m[2:, 2:]).max() < 1e-9, \
        'half circle %.2f, whole %.0e; quarter round: own part left %.0e' % (*a, np.abs(m[:2, :2]).max())


# ---- WAYS
def ranks(N):
    where = np.linalg.matrix_rank(np.array([(x @ N.T).flatten() for x in ALL36]), tol=1e-9)
    rows = []
    for a in range(len(N)):
        for b in range(a, len(N)):
            d = np.zeros_like(N)
            d[a] += ETA @ N[b]
            d[b] += ETA @ N[a]
            rows.append(d.flatten())
    return 9 * len(N), int(where), int(np.linalg.matrix_rank(np.array(rows), tol=1e-9))


def corner(rng, k):
    """638's corner: flat sky, right angles, slopes k with sum k^2 = 1 (bulk's bend 1); each sheet N.X = 1"""
    Q, _ = np.linalg.qr(np.column_stack([k, rng.normal(size=(4, 3))]))
    Q = Q if Q[:, 0] @ k > 0 else -Q
    out = []
    for m in Q:
        n = np.zeros(9)
        n[0] = n[8] = m[0]
        n[5:8] = -m[1:]
        out.append(ETA @ n / m[0])
    return np.array(out), Q


@check('c13', 'a corner of any four sheets: 36 numbers = 26 where + 10 what; 638\'s own the same; a fifth sheet 45 = '
    '30 + 15, '
              'n\'s plane straight down 1 more')
def c13():
    rng = np.random.default_rng(13)
    any4, any5, two = (ranks(rng.normal(size=(n, 9))) for n in (4 if not on('c13') else 3, 5, 8))
    N, Q = corner(rng, np.array([.1, .7, .5, .5]))
    own = ranks(N)
    n = np.zeros(9)
    n[0] = n[8] = Q[0][0] + .3
    n[5:8] = -Q[0][1:]
    N5 = np.vstack([N, ETA @ n / Q[0][0]])
    par = ranks(N5)
    ok = any4 == (36, 26, 10) and any5 == (45, 30, 15) and two == (72, 36, 36) and own[:2] == (36, 26) and par[1] == 26
    return ok and np.linalg.matrix_rank(N5,
        tol=1e-9) == 4, 'any four %s, five %s, two universes %s, 638\'s own %s, with ' \
        'n\'s plane straight down: where %d' % (any4, any5, two, own, par[1])


@check('c14', 'like tens are always joined by one true move, hand and time\'s arrow kept (built by mirrors, 20 cases)')
def c14():
    rng, ok, done = np.random.default_rng(14), True, 0
    mir = lambda v: np.eye(9) - 2 * np.outer(v, ETA @ v) / (v @ ETA @ v)
    iu = np.triu_indices(4)
    while done < 20:
        N, P = rng.normal(size=(4, 9)), rng.normal(size=(4, 9))
        G = N @ ETA @ N.T
        for _ in range(100):                                            
            # another corner with the same ten, not by a move
            F = P @ ETA @ P.T - G
            rows = []
            for a, b in zip(*iu):
                d = np.zeros((4, 9))
                d[a] += ETA @ P[b]
                d[b] += ETA @ P[a]
                rows.append(d.flatten())
            P = P - (np.linalg.pinv(np.array(rows)) @ F[iu]).reshape(4, 9)
            if np.abs(F).max() < 1e-13:
                break
        if np.abs(P @ ETA @ P.T - G).max() > 1e-9 or np.abs(P).max() > 30:
            continue
        cur, T = N.copy(), np.eye(9)
        for a in range(4):
            for _ in range(60):
                d = cur[a] - P[a]
                if np.linalg.norm(d) < 1e-9:
                    break
                if abs(d @ ETA @ d) < 1e-3:                                 # step aside once, first arrows held
                    d = rng.normal(size=9)
                    if a:
                        B = P[:a] @ ETA
                        d = d - np.linalg.pinv(B) @ (B @ d)
                    if abs(d @ ETA @ d) < .2:
                        continue
                T, cur = mir(d) @ T, cur @ mir(d).T
        left = np.linalg.svd(P @ ETA)[2][4:]                             # ways that all four sheets leave alone
        w, U = np.linalg.eigh(left @ ETA @ left.T)
        plus, minus = left.T @ U[:, -1], left.T @ U[:, 0]
        if w[0] > -1e-6 or w[-1] < 1e-6:
            continue
        if np.linalg.det(T[:2, :2]) < 0:
            T = mir(minus) @ T
        if np.linalg.det(T) < 0:
            T = mir(plus) @ T
        true = np.linalg.det(T) > 0 and np.linalg.det(T[:2, :2]) > 0 and np.abs(T.T @ ETA @ T - ETA).max() < 1e-5
        ok = ok and true and np.abs(N @ T.T - (P if not on('c14') else -P)).max() < 1e-5
        done += 1
    return ok, '%d of 20 joined by a move that keeps hand and time' % (20 if ok else 0)


@check('c15', 'the ten and the sky: bends and angles give the sky\'s own bend; with 638\'s right angles and a flat sky '
    'three '
              'of the ten are free')
def c15():
    rng, off = np.random.default_rng(15), []
    while len(off) < 20:
        N = rng.normal(size=(4, 9))
        G = N @ ETA @ N.T
        D = G + 1
        if np.linalg.eigvalsh(D)[0] < .05:
            continue
        c = 1 / np.sqrt(np.diag(D))
        a = c @ np.linalg.solve(D * np.outer(c, c), c) - (1 if not on('c15') else 0)
        off.append(abs(a - 1 / (-1 - np.ones(4) @ np.linalg.solve(G, np.ones(4)))) / abs(a))
    N, _ = corner(rng, np.array([.5, .5, .5, .5]))
    G = N @ ETA @ N.T
    D = G + 1
    right = np.abs(D - np.diag(np.diag(D))).max() < 1e-9
    slopes = 1 / np.sqrt(np.diag(D))
    return max(off) < 1e-6 and right and abs((slopes ** 2).sum() - 1) < 1e-9 and abs(np.linalg.det(G)) < 1e-9, \
        'two ways agree to %.0e; own corner: right angles, slopes squared add to %.6f: 10 - 6 - 1 = 3 free; ' \
            'four rooms ' \
        'round a crossing close at 90 degrees' % (max(off), (slopes ** 2).sum())


@check('c16', 'signs: the ten all plus by the plain ruler and as our sky\'s gravity weighs them, 9 and 1 by the '
    'bulk\'s own '
              'rule; all 36: 29 and 7, 28 and 8')
def c16():
    def sig(n, lam, t):
        e = np.diag([-1.] * t + [1.] * (n - t))
        B = sym(n)
        Q = np.array([[np.trace(e @ a @ e @ b) + lam * np.trace(e @ a) * np.trace(e @ b) for b in B] for a in B])
        w = np.linalg.eigvalsh(Q)
        return int((w > 1e-9).sum()), int((w < -1e-9).sum())
    got = sig(4, 0, 0), sig(4, .5, 0), sig(4, -1 if not on('c16') else 0, 0), sig(8, 0, 1), sig(8, -1, 1), sig(7, -1, 0)
    return got == ((10, 0), (10, 0), (9, 1), (29, 7), (28, 8), (27,
        1)), 'plain %s, our sky\'s %s, bulk\'s own %s; 36: %s, ' \
        '%s; 28 of seven ways %s' % got


@check('c17', 'gravity\'s strength by the ten: the four sizes at first order, the six angles at second; 7.5 x G8 x '
    'four slopes')
def c17():
    s = np.array([1., 3, 3, 3])
    up = np.diag(s ** 2)
    G = lambda u: math.sqrt(np.linalg.det(u))
    first, second = 0, 0
    for b in sym(4):
        hi, lo = G(up + 1e-4 * b), G(up - 1e-4 * b)
        first += abs(hi - lo) / 2e-4 > 1e-3
        second += abs(hi + lo - 2 * G(up)) / 1e-8 > 1e-3 and abs(hi - lo) / 2e-4 < 1e-3
    tot = 16 / math.factorial(3) * (math.gamma(4) * math.gamma(2) / math.gamma(6)) * (1 if not on('c17') else 2)
    return first == 4 and second == 6 and abs(1 / tot -
        7.5) < 1e-9, 'first order %d, second %d; G = %.2f G8 x slopes' % (
        first, second, 1 / tot)


@check('c18', 'reach and hydrogen: two kicks; 8 in 27 the most of 2s; light 1.19, 1.62; half gravity 0.35 l, 0.41 l of '
    'light')
def c18():
    rng, worst = np.random.default_rng(18), 0
    for _ in range(200):
        a, b = rng.normal(size=8), rng.normal(size=8)
        if _ % 3 == 0:
            b = 2 * a
        kick = lambda u, z, c: z + c * (u @ J8 @ z) * u
        way = [a]
        if abs(a @ J8 @ b) < 1e-9:
            m = rng.normal(size=8)
            way.append(m)
        way.append(b)
        z = a
        for w in way[1:]:
            u = w - z
            z = kick(u, z, 1 / (u @ J8 @ z))
        worst = max(worst, np.abs(z - b).max())
    best = 0
    for _ in range(40000):
        s = np.tanh(np.abs(rng.normal(size=4)) * rng.uniform(0, 1.5))
        best = max(best, s.sum() ** 2 / 8 * math.sqrt(np.prod(1 - s * s)))
    x = 1 / math.sqrt(3)
    top = 2 * x * x * (1 - x * x) ** (2 if not on('c18') else 1)
    d = [math.log(1 / .305), math.log(1 / .198), LN2 / 2 * L[0], (math.sqrt(2) - 1) * L[1], math.log(33e6 / .45)]
    ok = worst < 1e-6 and best <= 8 / 27 + 1e-9 and best > .28 and abs(top - 8 / 27) < 1e-12
    return ok and abs(d[0] - 1.187) < 1e-3 and abs(d[1] - 1.619) < 1e-3 and abs(d[2] / 2.31e-10 -
        1) < .01 and abs(d[3] / 4.39e-6
        - 1) < .01 and d[4] > 18, 'off by %.0e; best found %.4f of %.4f; %.2f, %.2f e-folds; %.2e m; %.2e m; ' \
            '%.1f' % (worst, best,
        8 / 27, *d)


# ---- E, N and O together
@check('c19', 'the bulk\'s 36: the boosts of five cuts make all 36, of four 28; with our plane and walls three cuts '
    'across our '
              'sky make our ten')
def c19():
    rng = np.random.default_rng(19)
    H = turn(0, 2)
    full = [closure([H] + [(lambda t: t @ H @ np.linalg.inv(t))(rnd_move(rng, ALL36)) for _ in range(n - 1)]) for n in
        (4, 5)]
    ten = [turn(0, m) + turn(8, m) for m in (1, 2, 3, 4)] + [turn(1, j) for j in (2, 3, 4)] + [turn(2, 3), turn(2, 4),
        turn(3, 4)]
    b = turn(1, 2)
    own = [closure([b] + [(lambda t: t @ b @ np.linalg.inv(t))(rnd_move(rng, ten if not on('c19') else ALL36)) for _ in
           range(n - 1)]) for n in (3, 4)]
    return full == [28, 36] and own == [10, 10], 'four cuts %d, five %d; our own sky, three %d, four %d' % (*full, *own)


@check('c20', 'the sharing\'s move pairs the 14 ways of leading on, but in one moment\'s seven the pairing is nought '
              '(READ: 2305.16384, 4.72, 4.84)')
def c20():
    H = turn(0, 2)                                                        # the boost of the cut (time 0, way 2)
    lead = [x for x in ALL36 if np.abs(H @ x - x @ H).max() > 1e-9]
    W = np.array([[np.trace(H @ (x @ y - y @ x)) for y in lead] for x in lead])
    still = [x for x in lead if np.abs(x[0]).max() < 1e-9]                # those that keep the moment X0 = 0
    if on('c20'):
        still.append([x for x in lead if np.abs(x[0]).max() > 0][-1])
    w = np.array([[np.trace(H @ (x @ y - y @ x)) for y in still] for x in still])
    keepers = 36 - len(lead)
    ok = len(lead) == 14 and keepers == 22 and np.linalg.matrix_rank(W) == 14 and len(still) == 7
    return ok and np.abs(w).max() < 1e-9, \
        '14 ways, pairing of rank %d; within one moment %d ways, pairing %.0e' % (np.linalg.matrix_rank(W), len(still),
                                                                                 np.abs(w).max())


# ---- runs
def run():
    out = []
    for name, text, f in CHECKS:
        try:
            ok, val = f()
        except Exception as e:                                           # a broken copy may fall over: that is a catch
            ok, val = False, repr(e)[:90]
        out.append((name, bool(ok), text, val))
    return out


def mutants():
    missed = []
    for name, _, f in CHECKS:
        M['x'] = name
        try:
            ok, val = f()
        except Exception as e:
            ok, val = False, repr(e)[:90]
        M.clear()
        print('caught ' if not ok else 'MISSED ', name, val)
        if ok:
            missed.append(name)
    print(len(CHECKS), 'broken copies,', len(missed), 'missed', missed)
    return not missed


def words():
    """each old wording of the page's table stands just once in the page it names"""
    here = os.path.dirname(os.path.abspath(__file__))
    page = next(p for p in (os.path.join(here, 'CHECK-SHARE-WAYS-902.md'), os.path.join(here, '..',
        'CHECK-SHARE-WAYS-902.md'))
                if os.path.exists(p))
    txt, ok, n = open(page, encoding='utf-8').read(), True, 0
    for line in txt.splitlines():
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', line)
        if not m:
            continue
        p = os.path.join(here, '..', m[1])
        body = ' '.join(open(p, encoding='utf-8').read().split()).replace('|', '¦')
        for o, w in re.findall(r'«(.*?)» → «(.*?)»', m[2]):
            n += 1
            if body.count(o) > 1:   # in the record the wordings are worked in: each old one is gone, or stands once
                ok = False
                print(body.count(o), 'times in', m[1], ':', o)
            body = body.replace(o, w) if body.count(o) == 1 else body
    long = [i + 1 for i, l in enumerate(txt.splitlines()) if len(l) > 121 and not l.startswith('|')]
    last = txt[txt.rindex('**For M, in plain words.**'):]
    print(n, 'old wordings,', 'each stands once' if ok else 'NOT all right', '; lines', len(txt.splitlines()), '; too '
        'long',
          long, '; words for M', len(last.replace('**For M, in plain words.**', '').split()))
    return ok and not long and len(txt.splitlines()) <= 115


if __name__ == '__main__':
    t0 = time.time()
    if '--mutants' in sys.argv:
        good = mutants()
        print('%.0f s' % (time.time() - t0))
        sys.exit(not good)
    if '--words' in sys.argv:
        sys.exit(not words())
    res = run()
    for n, ok, t, v in res:
        print('ok  ' if ok else 'FAIL', n, t if '--selftest' in sys.argv and ok else '%s\n        %s' % (t, v))
    print(sum(r[1] for r in res), 'of', len(res), 'hold; %.0f s' % (time.time() - t0))
    sys.exit(not all(r[1] for r in res))
