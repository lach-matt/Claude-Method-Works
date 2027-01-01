#!/usr/bin/env python3.11
"""Are the bulk's fields turns of a pair, and which are the parts? (item 1058, helper Y).  Own code.
  python3.11 -B parts_1058.py | --selftest | --mutants"""
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import permutations
from math import comb, pi, sqrt, atan, cos, tan, sin, log, exp
import numpy as np

BROKEN = None


def V(key, good, bad):
    return bad if BROKEN == key else good


# ------------------------------------------------ counting series, lowest step taken out
def series_div(num, k, N):
    """num(q) / (1-q)^k to order N"""
    return [sum(num[i] * comb(n - i + k - 1, k - 1) for i in range(min(n, len(num) - 1) + 1)) for n in range(N + 1)]


def mul(a, b, N):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N + 1)]


def harm(s, n):
    """parts of a like-marked, traceless thing with s marks in n ways"""
    return comb(n + s - 1, s) - (comb(n + s - 3, s - 2) if s > 1 else 0)


def value_part(d, N):
    """one weightless value on an edge of d directions: harm(k, d) places at step k"""
    return [harm(k, d) for k in range(N + 1)]


def turns(d, N, keep=lambda s: True):
    """one weightless bulk field for each own spin s: lowest step s, slopes in d ways, ties taken off"""
    tot = [0] * (N + 1)
    for s in range(N + 1):
        if not keep(s):
            continue
        num = [0] * (s + 2)
        num[s] = harm(s, d)
        if s > 0:
            num[s + 1] = -harm(s - 1, d)
        for i, x in enumerate(series_div(num, d, N)):
            tot[i] += x
    return tot


# ------------------------------------------------ the same with every weight, edge of seven directions (bulk of eight)
VEC7 = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (0, 0, 0)]


def symk(k):
    C = Counter()

    def go(i, left, w):
        if i == len(VEC7) - 1:
            C[tuple(a + left * b for a, b in zip(w, VEC7[i]))] += 1
            return
        for m in range(left + 1):
            go(i + 1, left - m, tuple(a + m * b for a, b in zip(w, VEC7[i])))
    go(0, k, (0, 0, 0))
    return C


def harmw(k):
    C = symk(k)
    if k > 1:
        C.subtract(symk(k - 2))
    return +C


def prod(A, B):
    C = Counter()
    for a, m in A.items():
        for b, n in B.items():
            C[(a[0] + b[0], a[1] + b[1], a[2] + b[2])] += m * n
    return C


def pairs8(N):
    """all weights at step N of two value parts"""
    C = Counter()
    for k in range(N + 1):
        C.update(prod(harmw(k), harmw(N - k)))
    return C


def turns8(N, top):
    C = Counter()
    for s in range(0, min(N, top) + 1):
        C.update(prod(harmw(s), symk(N - s)))
        if 0 < s < N:
            C.subtract(prod(harmw(s - 1), symk(N - s - 1)))
    return Counter({k: v for k, v in C.items() if v})


# ------------------------------------------------ half-turn parts on an edge of seven: pieces (s, 1, .., 1) of height h
def dimB3(l):
    r = [Fr(5, 2), Fr(3, 2), Fr(1, 2)]
    x = [Fr(a) + b for a, b in zip(l, r)]
    p = Fr(1)
    for i in range(3):
        p *= x[i] / r[i]
        for j in range(i + 1, 3):
            p *= (x[i] ** 2 - x[j] ** 2) / (r[i] ** 2 - r[j] ** 2)
    return int(p)


def halfturns(N, hooks=3):
    """value; rows s with columns of height 1..hooks; s = 1 keeps its ties only at height 1"""
    tot = series_div([1], 7, N)                       # the plain value, step 6
    for h in range(1, hooks + 1):
        for s in range(1, N + 2):
            num = [0] * (s + 1)
            num[s - 1] = dimB3([s] + [1] * (h - 1) + [0] * (3 - h))
            if h == 1 or s > 1:
                low = [s - 1] + [1] * (h - 1) + [0] * (3 - h)
                num[s] = -dimB3(low)
            for i, x in enumerate(series_div(num, 7, N)):
                tot[i] += x
    return tot


# ------------------------------------------------ gravity from light twice: four waves, one swing pattern
def kltsym():
    rng = np.random.default_rng(3)
    # four pushes without weight that add to nought, complex, by spinors
    lam = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
    til = np.zeros((4, 2), complex)
    til[:2] = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    ang = lambda i, j: lam[i, 0] * lam[j, 1] - lam[i, 1] * lam[j, 0]
    for a in range(2):                                # solve sum lam_i til_i = 0 for the last two
        M = np.array([[lam[2, 0], lam[3, 0]], [lam[2, 1], lam[3, 1]]])
        b = -np.array([lam[0, 0] * til[0, a] + lam[1, 0] * til[1, a], lam[0, 1] * til[0, a] + lam[1, 1] * til[1, a]])
        til[2:, a] = np.linalg.solve(M, b)
    sq = lambda i, j: til[i, 0] * til[j, 1] - til[i, 1] * til[j, 0]
    s = lambda i, j: ang(i, j) * sq(j, i)
    A = lambda p: 1 / (ang(p[0], p[1]) * ang(p[1], p[2]) * ang(p[2], p[3]) * ang(p[3], p[0]))  # colour order p, pattern off
    use = V("p06", True, False)
    vals = [(s(p[0], p[1]) if use else 1) * A(p) * A((p[0], p[1], p[3], p[2])) for p in permutations(range(4))]
    return max(abs(v / vals[0] - 1) for v in vals), abs(A((0, 1, 2, 3)) / A((0, 2, 1, 3)) - 1)


# ------------------------------------------------ holds across the depth, and the hill
def levels(U, lo, hi, n, k):
    x = np.linspace(lo, hi, n + 2)[1:-1]
    h = x[1] - x[0]
    M = np.diag(2 / h ** 2 + U(x)) + np.diag(-np.ones(n - 1) / h ** 2, 1) + np.diag(-np.ones(n - 1) / h ** 2, -1)
    return np.linalg.eigvalsh(M)[:k]


def readback(n=700, L=12.0, spoil=False):
    """gravity's waves on our plane (weight and strength there) -> well -> pace -> the field and its hill.
    One wide way, like sides, flat sky; kappa = l = stiffness = 1; true pace 1/sqrt(1+z^2) = 1/cosh(y)."""
    h = L / n
    z = (np.arange(n) + 0.5) * h
    F = np.sqrt(1 + z * z)
    U = 15 / 4 * (z / F) ** 2 / F ** 2 - 3 / 2 / F ** 4          # record: 15/4 F'^2/F^2 - 3/2 F''/F
    d = 2 / h ** 2 + U
    d[0] = 1 / h ** 2 + U[0]                                      # like sides
    M = np.diag(d) + np.diag(-np.ones(n - 1) / h ** 2, 1) + np.diag(-np.ones(n - 1) / h ** 2, -1)
    E, W = np.linalg.eigh(M)
    w = W[0] ** 2                                                 # all that is handed on: E and w
    if spoil:
        w = np.ones(n) / n                                        # weights alone, strengths thrown away
    Q = np.zeros((n, n))
    Q[0] = np.sqrt(w / w.sum())
    a, b = np.zeros(n), np.zeros(n)
    for j in range(n):
        v = E * Q[j]
        a[j] = Q[j] @ v
        v = v - Q[: j + 1].T @ (Q[: j + 1] @ v)
        v = v - Q[: j + 1].T @ (Q[: j + 1] @ v)
        if j + 1 < n:
            b[j] = np.linalg.norm(v)
            Q[j + 1] = v / b[j]
    p = np.zeros(n)                                               # the wave without weight, from our plane outward
    p[0] = 1
    p[1] = a[0] * p[0] / b[0]
    for j in range(1, n - 1):
        p[j + 1] = (a[j] * p[j] - b[j - 1] * p[j - 1]) / b[j]
    m = int(3.0 / h)
    f = np.abs(p[:m]) ** (-2 / 3)                                 # pace = wave^(2/3) in five
    f1, f2 = np.gradient(f, h, edge_order=2), None
    f2 = np.gradient(f1, h, edge_order=2)
    slope = np.sqrt(np.maximum(3 * f2 / f, 0))                    # the field's slope squared = 3 F''/F
    phi = np.concatenate([[slope[0] * h / 2], slope[0] * h / 2 + np.cumsum((slope[1:] + slope[:-1]) / 2 * h)])
    A1, A2 = -f1 / f, -(f2 / f - (f1 / f) ** 2)
    hill = -1.5 * f ** 2 * (3 * A1 ** 2 + A2)
    return phi, hill, np.abs(a[1:m] - 2 / h ** 2 - U[1:m]).max()


def truehill(phi):
    return -6 + 7.5 * np.cos(phi / sqrt(3)) ** 2


CHECKS = []


def check(f):
    CHECKS.append(f)
    return f


@check
def p01():
    "two value parts on the edge = one weightless field of the bulk for each own spin, bulk of 4 to 11, to step 12"
    return all(mul(value_part(D - 1, 12), value_part(D - 1, 12), 12) ==
               turns(D - 1, 12, lambda s: s != V("p01", -1, 2)) for D in range(4, 12))


@check
def p02():
    "the bulk of eight, every weight, to step 4: own spins 0, 1, 2, 3, 4 once each, gravity's kind among them"
    return all(Counter({k: v for k, v in pairs8(N).items() if v}) == turns8(N, V("p02", 9, 2)) for N in range(5))


@check
def p03():
    "the value without a turn: weight squared -4 in five, -10 in eight, over the least allowed (-4, -49/4)"
    f = lambda D: (D - 3) * (D - 3 - (D - V("p03", 1, 2)))
    return f(5) == -4 and f(8) == -10 and f(8) > -Fr(49, 4)


@check
def p04():
    "two half-turn parts, bulk of eight: 64 = 1+7+21+35 lowest; rows once for each s from 1 on; the count to step 10"
    di = series_div([8], 6, 10)
    return ([dimB3([1] * h + [0] * (3 - h)) for h in range(4)] == [1, 7, 21, 35]
            and mul(di, di, 10) == halfturns(10, V("p04", 3, 2)))


@check
def p05():
    "light's swings twice: 4 = 2+1+1 in our sky, 36 = 20+15+1 in eight; equal to gravity's numbers at D = 1 and 8 only"
    n = V("p05", 6, 5)
    return (harm(2, n), comb(n, 2), 1) == (20, 15, 1) and (harm(2, 2), comb(2, 2), 1) == (2, 1, 1) and \
        [D for D in range(1, 400) if (D - 2) ** 2 == D * (D + 1) // 2] == [1, 8]


@check
def p06():
    "four waves: light's sums twice, times one push squared, no longer know any order, as gravity must; once they do"
    a, b = kltsym()
    return a < 1e-9 and b > 1e-3


@check
def p07():
    "two quarks told as a field across a depth: well z^2 + 3/(4 z^2) has levels 4, 8, 12, 16"
    c = V("p07", 0.75, 0.0)
    e = levels(lambda z: z * z + c / (z * z), 0, 9, 1400, 4)
    return all(abs(x - y) < 0.02 for x, y in zip(e, (4, 8, 12, 16)))


@check
def p08():
    "hill from running: V = -A'^2 (6 - b^2/2), A' = exp(-int b/3); for pace 1/cosh gives -6 + 7.5 cos^2(field/sqrt 3)"
    k = V("p08", 6, 5)
    ok = True
    for f in (0.3, 0.9, 1.7, 2.4):
        b = -sqrt(3) / tan(f / sqrt(3))               # how the field moves as the pace falls by e: dfield/dA
        A1 = exp(-(-3 * log(sin(f / sqrt(3)))) / 3)   # = sin
        ok &= abs(-A1 ** 2 * (k - b * b / 2) - float(truehill(np.array(f)))) < 1e-12
    for y in (0.2, 1.1, 2.0):                         # and the law of five directions itself: field'^2 = -3A'', V = f'^2/2 - 6A'^2
        A1, A2 = -np.tanh(y), -1 / np.cosh(y) ** 2
        f = sqrt(3) * atan(np.sinh(y))
        ok &= abs(-3 * A2 / 2 - 6 * A1 ** 2 - float(truehill(np.array(f)))) < 1e-12
    return bool(ok)


@check
def p09():
    "read back: weights and strengths of gravity's waves on our plane -> the hill, within 0.02 of 7.5"
    phi, hill, du = readback(spoil=V("p09", False, True))
    s = slice(4, -4)
    return np.abs(hill[s] - truehill(phi[s])).max() < 0.02 and phi[-5] > 2


@check
def p10():
    "how many kinds of part a depth of l asks for: 30 pi l^2/l_P^2, counted as values"
    lP2 = 2.612e-70
    k = [30 * pi * l * l / lP2 for l in (0.667e-9, V("p10", 10.607e-6, 1e-6))]
    return abs(k[0] / 1.6e53 - 1) < 0.02 and abs(k[1] / 4.06e61 - 1) < 0.02


@check
def p11():
    "light looked at closely: cut-offs 431, 339 GeV are 4.6e-19, 5.8e-19 m"
    hc = V("p11", 0.1973270e-15, 0.1973270e-14)
    return abs(hc / 431 / 4.58e-19 - 1) < 0.01 and abs(hc / 339 / 5.82e-19 - 1) < 0.01


@check
def p12():
    "a turn that the pull lifts by g over its free step weighs, squared, g (g + 2s) in the even bulk of five; gravity needs g = 0"
    f = lambda s, g: (s + 2 + g + s - 2) * (s + 2 + g - s - V("p12", 2, 1))
    return all(f(s, Fr(g, 7)) == Fr(g, 7) * (Fr(g, 7) + 2 * s) for s in range(1, 7) for g in range(5))


def report():
    print("bulk of eight, two value parts:", mul(value_part(7, 5), value_part(7, 5), 5), turns(7, 5))
    print("half-turn parts:", mul(series_div([8], 6, 5), series_div([8], 6, 5), 5), halfturns(5))
    print("klt", kltsym())
    print("levels", levels(lambda z: z * z + .75 / (z * z), 0, 9, 1400, 5))
    phi, hill, du = readback()
    for i in range(5, len(phi), 25):
        print(round(phi[i], 3), round(hill[i], 4), round(float(truehill(phi[i])), 4))
    print("largest miss", np.abs(hill[4:-4] - truehill(phi[4:-4])).max(), "well", du)
    print("kinds", [30 * pi * l * l / 2.612e-70 for l in (0.667e-9, 10.607e-6)], "known kinds so counted", 12 * 12 + 3 * 45 + 4)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        bad = 0
        for f in CHECKS:
            ok = bool(f())
            bad += not ok
            print("ok  " if ok else "FAIL", f.__name__, f.__doc__)
        print(len(CHECKS) - bad, "of", len(CHECKS))
        sys.exit(bad)
    if "--mutants" in sys.argv:
        c = 0
        for f in CHECKS:
            BROKEN = f.__name__
            try:
                ok = bool(f())
            except Exception:
                ok = False
            c += not ok
            print("caught" if not ok else "MISSED", f.__name__)
        print(c, "of", len(CHECKS), "broken copies caught")
        sys.exit(c != len(CHECKS))
    report()
