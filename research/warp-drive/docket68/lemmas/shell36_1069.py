#!/usr/bin/env python3.11
"""Gravity's 36, the table's 36 and the g of the four hidden ways (item 1069, helper C).  Own code.
  python3.11 -B shell36_1069.py | --selftest | --mutants"""
import importlib.util
import os
import random
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import gamma, pi, sqrt
import numpy as np

BROKEN = None
CHECKS = []


def V(key, good, bad):
    return bad if BROKEN == key else good


def check(f):
    CHECKS.append(f)
    return f


# ---------------------------------------------------------------- kinds under the turns of four ways
# a kind is a pair (A, B) of whole numbers, twice the two spins; s (0,0), p (1,1), d (2,2), f (3,3), g (4,4)
NAME = {(k, k): "spdfghi"[k] for k in range(7)}
size = lambda k: (k[0] + 1) * (k[1] + 1)


def times(a, b):
    return Counter((x, y) for x in range(abs(a[0] - b[0]), a[0] + b[0] + 1, 2)
                   for y in range(abs(a[1] - b[1]), a[1] + b[1] + 1, 2))


S, P, D, F, G = [(k, k) for k in range(5)]


def kinds_of_36():
    """the 36 by weights: every pair of eight marks, four ours (no turn), four hidden (a p)"""
    w = [(0, 0)] * 4 + list(product((1, -1), repeat=2))
    c = Counter((w[i][0] + w[j][0], w[i][1] + w[j][1]) for i in range(8) for j in range(i, 8))
    out = Counter()
    while any(c.values()):
        top = max(k for k, v in c.items() if v)
        out[top] += 1
        for x in range(-top[0], top[0] + 1, 2):
            for y in range(-top[1], top[1] + 1, 2):
                c[(x, y)] -= 1
    return out


@check
def g01():
    "gravity's 36 by turning of the hidden four: 11 s, 4 p, 1 d = 11 + 16 + 9 numbers"
    k = kinds_of_36()
    return k == {S: V("g01", 11, 10), P: 4, D: 1} and sum(size(a) * n for a, n in k.items()) == 36


@check
def g02():
    "two of the 36 laid together: f only from p with d, g only from d with d, once; nothing past the g"
    got = {}
    for a, b in product((S, P, D), repeat=2):
        for k, n in times(a, b).items():
            if k[0] == k[1]:
                got.setdefault(NAME[k], set()).add((NAME[a], NAME[b], n))
    even = sum(size(k) for k in times(D, D) if (k[0] + k[1]) % 4 == 0)
    return (got["g"] == {("d", "d", 1)} and got["f"] == {("p", "d", 1), ("d", "p", 1)} and
            set(got) == set(V("g02", "spdfg", "spdf")) and size(G) == 25 and even == 45 and 81 - even == 36)


@check
def g03():
    "counted as waves the g needs no pair: a label with a pattern over places makes one by itself, 11 + 8 + 3 ways"
    ways = {NAME[a]: [L for L in range(9) if times(a, (L, L))[G]] for a in (S, P, D)}
    return ways == {"s": [4], "p": [3, 5], "d": V("g03", [2, 4, 6], [2, 4])} and 11 * 1 + 4 * 2 + 3 == 22


# ---------------------------------------------------------------- Einstein's law at a spot, in numbers modulo a prime
Pm = 1000033                                   # a prime, 1 more than a multiple of 4: so it has a root of -1
assert all(Pm % q for q in range(2, 1001)) and Pm % 4 == 1
I = next(pow(a, (Pm - 1) // 4, Pm) for a in range(2, 50) if pow(a, (Pm - 1) // 2, Pm) == Pm - 1)
inv = lambda a: pow(int(a) % Pm, Pm - 2, Pm)


def e(sub, *t):
    r = t[0]
    lhs, out = sub.split("->")
    parts = lhs.split(",")
    cur = parts[0]
    for k in range(1, len(t)):
        rest = set("".join(parts[k + 1:])) | set(out)
        new = "".join(c for c in dict.fromkeys(cur + parts[k]) if c in rest)
        r = np.einsum(f"{cur},{parts[k]}->{new}", r, t[k]) % Pm
        cur = new
    return np.einsum(f"{cur}->{out}", r) % Pm


def inverse(m):
    n = len(m)
    a = [[int(x) % Pm for x in row] + [int(i == j) for j in range(n)] for i, row in enumerate(m)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c])
        a[c], a[p] = a[p], a[c]
        q = inv(a[c][c])
        a[c] = [x * q % Pm for x in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                f = a[r][c]
                a[r] = [(x - f * y) % Pm for x, y in zip(a[r], a[c])]
    return np.array([row[n:] for row in a], dtype=np.int64)


def bend(g, g1, g2):
    """all four marks down, from the shape, its slopes g1[c,a,b], its second slopes g2[c,d,a,b]"""
    gi = inverse(g)
    low = np.array([[[(g1[c, b, x] + g1[b, c, x] - g1[x, c, b]) % Pm for x in range(len(g))]
                     for b in range(len(g))] for c in range(len(g))], dtype=np.int64) * inv(2) % Pm
    # R_abcd = 1/2 (d_b d_c g_ad + d_a d_d g_bc - d_a d_c g_bd - d_b d_d g_ac) + G_e,bc G^e_ad - G_e,bd G^e_ac
    lin = (np.einsum("bcad->abcd", g2) + np.einsum("adbc->abcd", g2) - np.einsum("acbd->abcd", g2)
           - np.einsum("bdac->abcd", g2)) % Pm * inv(2) % Pm
    up = e("bcx,xy->bcy", low, gi)
    q = (e("bcx,adx->abcd", low, up) - e("bdx,acx->abcd", low, up)) % Pm
    return (lin + q) % Pm, gi, low


def ric(R, gi):
    """two marks left, both down; and one up, one down"""
    low = e("ac,abcd->bd", gi, R)
    return low, e("eb,bd->ed", gi, low)


def rnd(rng, *shape):
    return np.array([rng.randrange(Pm) for _ in range(int(np.prod(shape)))], dtype=np.int64).reshape(shape)


def sym(m):
    return (m + m.T) % Pm


def nullmark(rng, n=8, hid=4, null=True):
    """a mark z along the last four ways with z.z = 0"""
    a, b = rng.randrange(1, Pm), rng.randrange(1, Pm)
    z = np.zeros(n, dtype=np.int64)
    c, s = (a * a - b * b) % Pm, 2 * a * b % Pm              # c^2 + s^2 = (a^2+b^2)^2
    z[n - 4], z[n - 3], z[n - 2] = c, s, I * (a * a + b * b) % Pm
    if not null:
        z[n - 1] = 5
    return z


def shape(t, z, J, W, n=8):
    """(stretch)^2 (flat + t F z z) with jets: J = (F, F_a, F_ab), W the same for the stretch"""
    d = np.eye(n, dtype=np.int64)
    zz = np.outer(z, z) % Pm
    m0 = (d + t * J[0] * zz) % Pm
    m1 = np.einsum("c,ab->cab", t * J[1] % Pm, zz) % Pm
    m2 = np.einsum("cd,ab->cdab", t * J[2] % Pm, zz) % Pm
    w, w1, w2 = W
    u0 = w * w % Pm
    u1 = 2 * w * w1 % Pm
    u2 = 2 * (np.outer(w1, w1) % Pm + w * w2) % Pm
    g = u0 * m0 % Pm
    g1 = (np.einsum("c,ab->cab", u1, m0) + u0 * m1) % Pm
    x = np.einsum("c,dab->cdab", u1, m1) % Pm
    g2 = (np.einsum("cd,ab->cdab", u2, m0) % Pm + x + x.transpose(1, 0, 2, 3) + u0 * m2) % Pm
    return g, g1, g2


FLAT = (1, np.zeros(8, dtype=np.int64), np.zeros((8, 8), dtype=np.int64))


def jets(rng, n=8):
    return rng.randrange(1, Pm), rnd(rng, n), sym(rnd(rng, n, n))


def order2(f):
    """second order of f(t): with f polynomial of low degree, test f(1)+f(-1)-2f(0) = 0 and f(2)-2f(1)+f(0) = 0"""
    a = [f(t) for t in (0, 1, 2, 3)]
    return [(a[2] - 2 * a[1] + a[0]) % Pm, (a[3] - 3 * a[1] + 2 * a[0]) % Pm]


still = lambda x: not any(np.any(y) for y in x)


@check
def g04():
    "marks z with z.z = 0: z z spans the nine, z z z z all 25 members of the g; so one test wave tells for all"
    rng = random.Random(4)
    out = []
    for k in (2, 4):
        rows = []
        for _ in range(40):
            # a null mark in general position: two spinors multiplied
            a, b, c, d = (rng.randrange(Pm) for _ in range(4))
            z = [(a * c + b * d), I * (a * c - b * d), (a * d - b * c), I * (a * d + b * c)]
            z = [x % Pm for x in z]
            if sum(x * x for x in z) % Pm:
                return False
            if BROKEN == "g04":
                z[0] += 1
            rows.append([_mono(z, m) for m in product(range(4), repeat=k) if list(m) == sorted(m)])
        out.append(rank(rows))
    return out == [9, 25]


def _mono(z, m):
    r = 1
    for i in m:
        r = r * z[i] % Pm
    return r


def rank(rows):
    a = [[x % Pm for x in r] for r in rows]
    rk = 0
    for c in range(len(a[0])):
        p = next((r for r in range(rk, len(a)) if a[r][c]), None)
        if p is None:
            continue
        a[rk], a[p] = a[p], a[rk]
        q = inv(a[rk][c])
        for r in range(rk + 1, len(a)):
            if a[r][c]:
                f = a[r][c] * q % Pm
                a[r] = [(x - f * y) % Pm for x, y in zip(a[r], a[rk])]
        rk += 1
    return rk


@check
def g05():
    "flat bulk of eight, a wave F(all eight) z z: the law with one mark up has no second order, nor any higher"
    rng = random.Random(5)
    z = nullmark(rng, null=V("g05", True, False))
    J = jets(rng)

    def law(t):
        R, gi, _ = bend(*shape(t, z, J, FLAT))
        return ric(R, gi)[1]
    return still(order2(law)) and np.any(law(1))


@check
def g06():
    "the same in every bulk of class F (any stretch), with the push of turning fields and of light's lines, and in the fields' own law"
    rng = random.Random(6)
    for _ in range(3):
        z = nullmark(rng)
        J, W = jets(rng), jets(rng)
        p1, p2 = rnd(rng, 8), sym(rnd(rng, 8, 8))
        L = rnd(rng, 8, 8)
        L = (L - L.T) % Pm                                            # lines of light's field, both marks down

        def law(t):
            g, g1, g2 = shape(t, z, J, W)
            if BROKEN == "g06":
                g2 = (g2 + t * t * np.einsum("cd,ab->cdab", J[2], np.outer(z, z) % Pm)) % Pm
            R, gi, low = bend(g, g1, g2)
            push = np.outer(e("ac,c->a", gi, p1), p1) % Pm
            return (ric(R, gi)[1] - push - 11 * e("ac,cd,bd->ab", e("ae,ec->ac", gi, L), gi, L)) % Pm

        def own(t):
            _, gi, low = bend(*shape(t, z, J, W))
            return (e("ab,ab->", gi, p2) - e("ab,abx,xy,y->", gi, low, gi, p1)) % Pm
        if not (still(order2(law)) and still(order2(own))):
            return False
    return True


@check
def g07():
    "with both marks down a second order stands, and it is the wave times the first-order law: nought where that law is kept"
    rng = random.Random(7)
    z, J = nullmark(rng), jets(rng)
    low = lambda t: (lambda R, gi, _: ric(R, gi)[0])(*bend(*shape(t, z, J, FLAT)))
    a0, a1, a2 = low(0), low(1), low(2)
    two = (a2 - 2 * a1 + a0) * inv(2) % Pm
    first = (a1 - a0 - two) % Pm
    h = J[0] * (np.outer(z, z) % Pm) % Pm
    return np.any(two) and np.array_equal(two, V("g07", 1, 2) * e("ac,cb->ab", h, first) % Pm)


@check
def g08():
    "the other kinds of two d's do act: for a wave of the nine that isn't of null marks the second order is there"
    rng = random.Random(8)
    J = jets(rng)
    z = nullmark(rng)
    w = z.copy()
    w[6] = (-w[6]) % Pm                                   # the mirror mark: z.w isn't nought
    if BROKEN == "g08":
        w = 3 * z % Pm

    def law(t):
        g, g1, g2 = shape(t, z, J, FLAT)
        h, h1, h2 = shape(t, w, J, FLAT)
        R, gi, _ = bend((g + h - np.eye(8, dtype=np.int64)) % Pm, (g1 + h1) % Pm, (g2 + h2) % Pm)
        return ric(R, gi)[1]
    return not still(order2(law))


def both(R, gi):
    """two marks up, two down"""
    return e("ae,bf,efcd->abcd", gi, gi, R)


@check
def g09():
    "bend squared, as Gauss and Bonnet have it: nought for such a wave; so no law that keeps to two slopes reads the g"
    rng = random.Random(9)
    z, J = nullmark(rng, null=V("g09", True, False)), jets(rng)
    R, gi, _ = bend(*shape(1, z, J, FLAT))
    M = both(R, gi)
    M2 = both(*bend(*shape(2, z, J, FLAT))[:2])
    Rc = e("abcb->ac", M)
    s = int(np.trace(Rc)) % Pm
    H = (s * Rc - 2 * e("ac,cb->ab", Rc, Rc) - 2 * e("acbd,dc->ab", M, Rc) + e("aecd,cdbe->ab", M, M)) % Pm
    return np.array_equal(M2, 2 * M % Pm) and not np.any(H) and np.any(M)


@check
def g10():
    "a law with the whole bend squared does read it, by four slopes: the sum of R_abcd^2 is (z.F''.z)^2"
    rng = random.Random(10)
    z, J = nullmark(rng), jets(rng)
    M = both(*bend(*shape(1, z, J, FLAT))[:2])
    k = int(e("abcd,cdab->", M, M))
    zfz = int(e("a,ab,b->", z, J[2], z))
    return k == V("g10", 1, 2) * zfz * zfz % Pm and k != 0


def randbend(rng, n=8):
    """a bend with all its symmetries, no more"""
    A = rnd(rng, n, n, n, n)
    A = (A - A.transpose(1, 0, 2, 3)) % Pm
    A = (A - A.transpose(0, 1, 3, 2)) % Pm
    A = (A + A.transpose(2, 3, 0, 1)) % Pm
    return (3 * A - (A + np.einsum("acdb->abcd", A) + np.einsum("adbc->abcd", A))) % Pm


def tide(A, n=8):
    """the bend less all that stuff makes of it: what an empty place may have"""
    d = np.eye(n, dtype=np.int64)
    Rc = np.einsum("abad->bd", A) % Pm
    kn = lambda h: (np.einsum("ac,bd->abcd", h, d) + np.einsum("bd,ac->abcd", h, d) - np.einsum("ad,bc->abcd", h, d) - np.einsum("bc,ad->abcd", h, d)) % Pm
    return (A - inv(n - 2) * kn(Rc) + inv(2) * int(np.trace(Rc)) % Pm * inv((n - 1) * (n - 2)) % Pm * kn(d)) % Pm


def crooked(A, z0, J, n=8):
    """second order of the law, one mark up, at a spot of a bulk with bend A; the wave's marks carried along unturned"""
    gb2 = -inv(3) * (np.einsum("acbd->cdab", A) + np.einsum("adbc->cdab", A)) % Pm    # shape: 1 - (1/3) A x x
    e2 = -inv(6) * (np.einsum("acbd->cdab", A) + np.einsum("adbc->cdab", A)) % Pm     # its square root
    z2 = e("cdab,b->cda", e2, z0)
    zz = np.outer(z0, z0) % Pm
    x = np.einsum("cda,b->cdab", z2, z0) % Pm

    def law(t):
        g = (np.eye(n, dtype=np.int64) + t * J[0] * zz) % Pm
        g1 = np.einsum("c,ab->cab", t * J[1] % Pm, zz) % Pm
        g2 = (gb2 + np.einsum("cd,ab->cdab", t * J[2] % Pm, zz) + t * J[0] * ((x + x.transpose(0, 1, 3, 2)) % Pm)) % Pm
        R, gi, _ = bend(g, g1, g2)
        return ric(R, gi)[1]
    return order2(law)[0] * inv(2) % Pm


@check
def g11():
    "crooked bulks: where it is empty, a hole's tide and an even bend allowed, still nothing; where stuff lies, -1/4 (wave)^2 x stuff's own push along z"
    rng = random.Random(11)
    z, J, A = nullmark(rng), jets(rng), randbend(rng)
    d = np.eye(8, dtype=np.int64)
    even = (np.einsum("ac,bd->abcd", d, d) - np.einsum("ad,bc->abcd", d, d)) % Pm
    empty = (tide(A) + 5 * even) % Pm
    Rc = np.einsum("abad->bd", A) % Pm
    left = -inv(4) * V("g11", 1, 2) * (J[0] * J[0] % Pm) % Pm * int(e("a,ab,b->", z, Rc, z)) % Pm * (np.outer(z, z) % Pm) % Pm
    return np.any(tide(A)) and not np.any(crooked(empty, z, J)) and np.any(left) and np.array_equal(crooked(A, z, J), left)


# ---------------------------------------------------------------- four sheets and the box g
def box_tensor(n=4):
    d = [[int(i == j) for j in range(n)] for i in range(n)]
    return {m: Fr(int(len(set(m)) == 1)) - Fr(1, 6) * (d[m[0]][m[1]] * d[m[2]][m[3]] + d[m[0]][m[2]] * d[m[1]][m[3]]
            + d[m[0]][m[3]] * d[m[1]][m[2]]) for m in product(range(n), repeat=4)}


def label(a):
    return [[Fr(int(i == j == a)) - Fr(int(i == j), 4) for j in range(4)] for i in range(4)]


@check
def g12():
    "four alike sheets: their push labels add up to nought; label with label adds up to a round part and the box g, 1 and 2 of 3"
    T = box_tensor()
    ds = [label(a) for a in range(4)]
    zero = all(sum(d[i][j] for d in ds) == 0 for i in range(4) for j in range(4))
    Q = {m: sum(d[m[0]][m[1]] * d[m[2]][m[3]] for d in ds) for m in T}
    dl = lambda i, j: int(i == j)
    rnd9 = {m: Fr(dl(m[0], m[2]) * dl(m[1], m[3]) + dl(m[0], m[3]) * dl(m[1], m[2]), 2)
            - Fr(dl(m[0], m[1]) * dl(m[2], m[3]), 4) for m in T}              # one on the nine
    c = Fr(1, 3)
    same = all(Q[m] == V("g12", 1, 2) * T[m] + c * rnd9[m] for m in T)
    n2 = lambda X: sum(v * v for v in X.values())
    return zero and same and n2(Q) == 3 and n2(T) == 2 and c * c * n2(rnd9) == 1


@check
def g13():
    "of the 81 places the labels of the sheets there cancel at just 17: the sixteen rooms, where no sheet is, and our own"
    hits = Counter()
    for pl in product((-1, 0, 1), repeat=4):
        on = [a for a in range(4) if pl[a] == 0]
        tot = [sum(label(a)[i][i] for a in on) for i in range(4)]
        if not any(tot):
            hits[len(on)] += 1
    return hits == {0: 16, 4: 1} and sum(hits.values()) == V("g13", 17, 16)


def mean(*pw):
    """mean of |n1|^p1 |n2|^p2 ... over the skin of a ball in four ways"""
    r = gamma(2) / gamma(2 + sum(pw) / 2)
    for q in pw:
        r *= gamma((q + 1) / 2) / gamma(.5)
    return r


def pace_shells():
    """the pace's sum |y1|+..+|y4| = r (c0 + c4 G + ...), G = sum n^4 - 1/2"""
    G2 = 4 * mean(8) + 12 * mean(4, 4) - 4 * mean(4) + .25
    c0 = 4 * mean(1)
    c4 = 4 * (mean(5) + 3 * mean(1, 4) - .5 * mean(1)) / G2
    return c0, c4, G2


@check
def g14():
    "the bare map's pace holds the same g at first order: 1 + k r (16 - (64/7) G + ...)/3pi; so g over round is -(4/7) G"
    c0, c4, G2 = pace_shells()
    share = [c4 / c0 * (1 / n - .5) for n in (1, 2, 3, 4)]                 # off one sheet, two, three, four
    return (abs(c0 - 16 / (3 * pi)) < 1e-12 and abs(c4 + V("g14", 64, 40) / (21 * pi)) < 1e-12 and
            max(abs(a - b) for a, b in zip(share, (-2 / 7, 0, 2 / 21, 1 / 7))) < 1e-12)


@check
def g15():
    "the same c4 by a second road: each sheet's push label times where the sheet lies, a d with a d"
    # second slopes of the pace: 2 delta(y_a) e_a e_a.  Compare the mean of its trace-free 11 part times (n1^2 - 1/4)
    dens = 2 / pi                                                     # share of the skin per step of n1, at n1 = 0
    lhs = dens * 2 * (-.25) - .5 * (dens * (-.25) + 3 * dens * (1 / 3 - .25))
    # the other side: c0 r + c4 r G; second slopes by exact differentiation of r^-3 H4, averaged by a fine product rule
    c0, c4, _ = pace_shells()
    a = avg_second(c0, V("g15", c4, -c4))
    return abs(a - lhs) < 2e-3


@check
def g32():
    "our own bulk, walls far tighter than the depth: along the depth a d leads, -3/5 of the round part, then a g, -1/7"
    d2 = (mean(3) - mean(1) / 4) / (mean(4) - 1 / 16)                     # |n| in n^2 - 1/4
    g4 = 16 * mean(5) - 12 * mean(3) + mean(1)                            # |n| in 16 n^4 - 12 n^2 + 1, whose mean square is 1
    rd = 3 * mean(1)
    one = 256 * mean(8) - 384 * mean(6) + 176 * mean(4) - 24 * mean(2) + 1
    return abs(one - 1) < 1e-12 and abs(3 * d2 * (0 - .25) / rd + V("g32", 3, 2) / 5) < 1e-12 and abs(3 * g4 / rd + 1 / 7) < 1e-12


@check
def g33():
    "second road: the strength of three waves as in print (a square of light's): two waves marked alike give no third, if each runs square to its marks"
    rng = random.Random(33)
    z = nullmark(rng)
    dot8 = lambda a, b: int(np.dot(a, b) % Pm)
    def light(e1, e2, e3, k1, k2, k3):
        return (dot8(e1, e2) * dot8(e3, k1) + dot8(e2, e3) * dot8(e1, k2) + dot8(e3, e1) * dot8(e2, k3)) % Pm
    def run(square):
        k = [rnd(rng, 8) for _ in range(2)]
        if square:
            for v in k:
                v[6] = (-(int(v[4]) * int(z[4]) + int(v[5]) * int(z[5])) * inv(z[6])) % Pm
        k3 = (-k[0] - k[1]) % Pm
        e3 = rnd(rng, 8)
        return (light(z, z, e3, k[0], k[1], k3)**2 + light(z, z, e3, k[1], k[0], k3)**2) % Pm
    return run(V("g33", True, False)) == 0 and run(False) != 0


def avg_second(c0, c4):
    """mean over the skin of the trace-free second slope along way 1 times (n1^2 - 1/4)"""
    import sympy as sp
    y = sp.symbols("y1:5", positive=True)
    r = sp.sqrt(sum(t * t for t in y))
    f = c0 * r + c4 * (sum(t**4 for t in y) / r**3 - r / 2)
    d = [sp.diff(f, t, 2) for t in y]
    ex = sp.lambdify(y, (d[0] - sum(d) / 4) * (y[0]**2 / r**2 - sp.Rational(1, 4)), "numpy")
    # n = (cos a, sin a cos b, sin a sin b cos c, sin a sin b sin c)
    x, w = np.polynomial.legendre.leggauss(24)
    u, wu = (x + 1) * pi / 2, w * pi / 2
    v, wv = (x + 1) * pi, w * pi
    A, B, C = np.meshgrid(u, u, v, indexing="ij")
    wt = np.einsum("i,j,k->ijk", wu * np.sin(u)**2, wu * np.sin(u), wv)
    val = ex(np.cos(A), np.sin(A) * np.cos(B), np.sin(A) * np.sin(B) * np.cos(C), np.sin(A) * np.sin(B) * np.sin(C))
    return float((val * wt).sum() / wt.sum())


@check
def g16():
    "what a g of two d's is: it cuts gravity's nine hidden parts into 3 sizes and 6 askew, 2/3 and -1/3; a four it can't touch"
    T = box_tensor()
    act = lambda h: [[sum(T[(i, j, k, l)] * h[k][l] for k in range(4) for l in range(4)) for j in range(4)] for i in range(4)]
    dia = [[Fr(int(i == j)) * (1, -1, 0, 0)[i] for j in range(4)] for i in range(4)]
    ask = [[Fr(int({i, j} == {0, 1})) for j in range(4)] for i in range(4)]
    sc = lambda c, h: [[c * x for x in row] for row in h]
    return (act(dia) == sc(Fr(2, 3), dia) and act(ask) == sc(V("g16", Fr(-1, 3), Fr(1, 3)), ask) and
            3 * Fr(2, 3) - 6 * Fr(1, 3) == 0 and times(P, P)[G] == 0 and times(S, D)[G] == 0)


@check
def g17():
    "the cut g leaves the three sizes alone and cuts the six askew into 3 and 3: askew (12) with (34)"
    cut = {m: Fr(int(len(set(m)) == 4), 24) for m in product(range(4), repeat=4)}
    act = lambda h: [[24 * sum(cut[(i, j, k, l)] * h[k][l] for k in range(4) for l in range(4)) for j in range(4)] for i in range(4)]
    asks = lambda c: [[c[frozenset((i, j))] if i != j else Fr(0) for j in range(4)] for i in range(4)]
    prs = [frozenset(x) for x in combinations(range(4), 2)]
    vals = Counter()
    for p in prs[:3]:
        q = frozenset(range(4)) - p
        for sg in (1, -1):
            h = asks({x: Fr(int(x == p)) + sg * Fr(int(x == q)) for x in prs})
            if act(h) == [[2 * sg * x for x in row] for row in h]:
                vals[sg] += 1
    dia = [[Fr(int(i == j)) * (1, -1, 0, 0)[i] for j in range(4)] for i in range(4)]
    return vals == {1: 3, -1: V("g17", 3, 6)} and not any(any(r) for r in act(dia))


@check
def g18():
    "a counter-case: a thin sheet's push goes by its area, root(1 - F z1^2): there the g stands, -1/8; four alike sheets: the box g"
    # -1/8 * push * sum_a (z_a)^4 : and sum_a z_a^4 for null marks is T contracted with z z z z
    rng = random.Random(18)
    T = box_tensor()
    for _ in range(5):
        a, b, c, d = (rng.randrange(Pm) for _ in range(4))
        z = [x % Pm for x in ((a * c + b * d), I * (a * c - b * d), (a * d - b * c), I * (a * d + b * c))]
        t = sum(v.numerator * inv(v.denominator) * _mono(z, m) for m, v in T.items()) % Pm
        if t != sum(pow(x, 4, Pm) for x in z) % Pm or t == 0:
            return False
    f = lambda x: sqrt(1 - x)
    h = 1e-3
    return abs((f(h) + f(-h) - 2 * f(0)) / (2 * h * h) + V("g18", 1, 2) / 8) < 1e-5


# ---------------------------------------------------------------- moves, and the atom's four against the fields' four
@check
def g19():
    "the 36 moves of four pairs by turning: 3 s, 6 turnings, 3 d (27); so they go by two shells or by none, never by one"
    w = [x for x in product((1, -1), repeat=2)] * 2                   # places and pushes are p's
    c = Counter((w[i][0] + w[j][0], w[i][1] + w[j][1]) for i in range(8) for j in range(i, 8))
    out = Counter()
    while any(c.values()):
        top = max(k for k, v in c.items() if v)
        out[top] += 1
        for x in range(-top[0], top[0] + 1, 2):
            for y in range(-top[1], top[1] + 1, 2):
                c[(x, y)] -= 1
    steps = {abs(m - L) for L in range(6) for k in out for m in range(9) if times(k, (L, L))[(m, m)]}
    return out == {S: 3, (2, 0): 1, (0, 2): 1, D: 3} and steps == V("g19", {0, 2}, {0, 1, 2}) and not times(D, S)[G] and times(D, D)[G] == 1


@check
def g20():
    "the same 36 told in the atom's letters: 16 keep the dial: 4 up one shell, 8 stay, 4 down; 20 break it"
    # letters a1 a2 (dial +), b1 b2 (dial -): makers and takers
    let = [(1, 1), (1, 1), (1, -1), (1, -1), (-1, -1), (-1, -1), (-1, 1), (-1, 1)]      # (quanta, dial)
    c = Counter()
    for i in range(8):
        for j in range(i, 8):
            q, d = let[i][0] + let[j][0], let[i][1] + let[j][1]
            c[(q // 2, "kept" if d == 0 else "broken")] += 1
    return (c[(1, "kept")], c[(0, "kept")], c[(-1, "kept")]) == (4, V("g20", 8, 16), 4) and sum(v for k, v in c.items() if k[1] == "broken") == 20


@check
def g21():
    "the dial's turning leaves no spot off the middle where it is: so a hill that keeps it has no lone low spot"
    # quarter turn of the dial: (y1,y2,y3,y4) -> (-y2,y1,-y4,y3); and the other hand
    bad = 0
    for s in (1, -1):
        for v in product(range(-2, 3), repeat=4):
            w = (-v[1], v[0], -s * v[3], s * v[2]) if BROKEN != "g21" else (-v[1], v[0], v[2], v[3])
            bad += any(v) and w == v
    return bad == 0


def poly_turn(poly, gen):
    """a turning (i,j) acts on a polynomial {powers: amount}: y_i d_j - y_j d_i"""
    i, j = gen
    out = Counter()
    for m, c in poly.items():
        for a, b, sg in ((i, j, 1), (j, i, -1)):
            if m[b]:
                n = list(m)
                n[b] -= 1
                n[a] += 1
                out[tuple(n)] += sg * c * m[b]
    return {k: v for k, v in out.items() if v}


BOX = {tuple(4 * int(i == j) for j in range(4)): Fr(1, 2) for i in range(4)}
BOX.update({tuple(2 * int(k in p) for k in range(4)): Fr(-1) for p in combinations(range(4), 2)})
CUT = {(1, 1, 1, 1): Fr(1)}


def fac(m):
    r = 1
    for k in m:
        for q in range(2, k + 1):
            r *= q
    return r


dot = lambda a, b: sum(c * b.get(m, 0) * fac(m) for m, c in a.items())


@check
def g22():
    "no turning at all leaves the box g alone, nor the cut g, nor any mixture of the two"
    gens = list(combinations(range(4), 2))
    A = [poly_turn(BOX, x) for x in gens]
    B = [poly_turn(CUT, x) for x in gens]
    X = np.array([[float(dot(a, b)) for b in A] for a in A])
    Y = np.array([[float(dot(a, b)) for b in B] for a in B])
    Z = np.array([[float(dot(a, b) + dot(b, a)) for b in B] for a in A])
    Z = (Z + Z.T) / 2 * V("g22", 1, 0) if BROKEN != "g22" else np.zeros_like(Z) - X
    low = min(np.linalg.eigvalsh(np.cos(t)**2 * X + np.sin(t)**2 * Y + np.sin(t) * np.cos(t) * Z)[0] / np.trace(np.cos(t)**2 * X + np.sin(t)**2 * Y)
              for t in np.linspace(0, pi, 721))
    return low > .05


def dial_share(n, left=True):
    """share of the box g (its square) that a turning along n of one of the two hands leaves alone"""
    L = {1: [((1, 0), 1), ((3, 2), 1)], 2: [((2, 0), 1), ((1, 3), 1)], 3: [((3, 0), 1), ((2, 1), 1)]}
    sg = 1 if left else -1
    gens = {1: [((0, 1), 1), ((2, 3), sg)], 2: [((0, 2), 1), ((3, 1), sg)], 3: [((0, 3), 1), ((1, 2), sg)]}

    def act(p):
        out = Counter()
        for k in (1, 2, 3):
            for (i, j), s in gens[k]:
                for m, c in poly_turn(p, (i, j)).items():
                    out[m] += n[k - 1] * s * c
        return dict(out)
    # eigenvalues of act^2 on the g are 0, -4, -16 (times |n|^2): take out the two others
    sq = lambda p: act(act(p))
    add = lambda p, c, q: {m: p.get(m, 0) + c * q.get(m, 0) for m in set(p) | set(q)}
    N = sum(x * x for x in n)
    a = add(sq(BOX), 4 * N, BOX)
    b = add(sq(a), 16 * N, a)
    b = {m: c / (64 * N * N) for m, c in b.items()}
    return dot(b, b) / dot(BOX, BOX), b


@check
def g23():
    "of the box g at most one half can keep an atom's dial, whichever dial one takes; along the axes one half, along (1,1,1) none"
    f = Fr
    best = max(dial_share([f(a), f(b), f(c)], h)[0] for a, b, c in product(range(-2, 3), repeat=3) if (a, b, c) != (0, 0, 0) for h in (True, False))
    return dial_share([f(1), f(0), f(0)])[0] == V("g23", f(1, 2), f(1)) and dial_share([f(1), f(1), f(1)])[0] == 0 and best == f(1, 2)


@check
def g24():
    "that half, read in the atom's own three ways, is its d: (3/4)(x3^2 - r^2/3) with x3 = y1^2+y2^2-y3^2-y4^2, r = the sum"
    _, b = dial_share([Fr(1), Fr(0), Fr(0)])
    b = {m: c for m, c in b.items() if c}
    q = lambda s: {tuple(2 * int(i == j) for j in range(4)): Fr(s[i]) for i in range(4)}

    def mul(p, r):
        out = Counter()
        for m, c in p.items():
            for n, d in r.items():
                out[tuple(x + y for x, y in zip(m, n))] += c * d
        return out
    x3, r = q((1, 1, -1, -1)), q((1, 1, 1, 1))
    want = mul(x3, x3)
    want.subtract({m: c / 3 for m, c in mul(r, r).items()})
    want = {m: V("g24", Fr(3, 8), Fr(1, 2)) * c for m, c in want.items() if c}
    return b == want


# ---------------------------------------------------------------- the nine sums
@check
def g25():
    "four fields fill 27 of the 36; the nine that stay nought are our own ten less their mean: nine s by the hidden turns"
    rng = random.Random(25)
    p = rnd(rng, 4, 8)                                       # four slopes in eight ways
    rows = []
    for i in range(4):
        for a in range(8):
            dp = np.zeros((4, 8), dtype=np.int64)
            dp[i, a] = 1
            m = (p.T @ dp + dp.T @ p) % Pm
            rows.append([int(m[x, y]) for x in range(8) for y in range(x, 8)])
    rows.append([int(x == y) for x in range(8) for y in range(x, 8)])
    fill = rank(rows if BROKEN != "g25" else rows[:-1])
    # slopes along the hidden four only: the tie on our ten is trace-free part nought
    return fill == 27 and 36 - fill == 10 - 1 == 9


@check
def g26():
    "marks count: what two d's give our ten has at most two slopes to take up marks, a g has four; so no g there, nor in the sixteen"
    feeds = {}
    for free, nm in ((0, "ours"), (1, "between"), (2, "hidden")):
        slots = free + 2                                     # free hidden marks, and two slopes
        feeds[nm] = slots >= V("g26", 4, 3)
    return feeds == {"ours": False, "between": False, "hidden": True}


# ---------------------------------------------------------------- the table
def cypher():
    """the repository's own closure program, looked for upwards from this file and from where one stands"""
    for base in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        while True:
            p = os.path.join(base, "tools", "cypher.py")
            if os.path.exists(p):
                sys.dont_write_bytecode = True
                spec = importlib.util.spec_from_file_location("cypher", p)
                m = importlib.util.module_from_spec(spec)
                sys.modules["cypher"] = m
                spec.loader.exec_module(m)
                return m
            if os.path.dirname(base) == base:
                break
            base = os.path.dirname(base)
    raise SystemExit("tools/cypher.py not found: run from inside the repository")


def orbits(top):
    """seats in the order of n + l, then n: [(n, l)] until top elements are placed"""
    out, k = [], 0
    for s in range(1, 20):
        for l in range((s - 1) // 2, -1, -1):
            out += [(s - l, l)] * (2 * (2 * l + 1))
            if len(out) >= top:
                return out[:top]
    return out


def table(first, last, lmax=None, helium=True):
    """long form: a row begins at each s; kinds stand in the order s, ..., f, d, p; returns (cells, kinds by column)"""
    seats = orbits(last)
    lm = max(l for _, l in seats) if lmax is None else lmax
    order = [0] + list(range(lm, 0, -1))
    col, start = {}, 0
    for l in order:
        for m in range(2 * (2 * l + 1)):
            col[(l, m)] = start + m
        start += 2 * (2 * l + 1)
    row, cells, count, prev = 0, {}, 0, None
    for z, (n, l) in enumerate(seats, 1):
        if (n, l) != prev:
            count, prev = 0, (n, l)
            if l == 0:
                row += 1
        c = col[(l, count)]
        if z == 2 and helium:
            c = start - 1
        cells[z] = (row, c)
        count += 1
    return [cells[z] for z in range(first, last + 1)], {v: k[0] for k, v in col.items()}


def closure(cells):
    """own telling of R for two coordinates: a cell is let in under the furthest that its row's and column's likes reach"""
    X = set(cells)
    R, C = sorted({a for a, _ in X}), sorted({b for _, b in X})
    far_c = {r: max(c for a, c in X if a <= r) for r in R}
    far_r = {c: max(a for a, b in X if b <= c) for c in C}
    return {(r, c) for r in R for c in C if c <= far_c[r] and r <= far_r[c]}


def E(cells, program=True):
    own = len(closure(cells)) - len(set(cells))
    if program:
        m = cypher()
        ix = m.Index("t", ["row", "column"], cells)
        out, _ = m.op_order(ix, {})
        assert len(out) - len(ix.cells) == own, (own, len(out) - len(ix.cells))
    return own


@check
def g27():
    "the wall table by the program's closure and by mine: 36 gaps; helium at 2: 20; f in line 106; g in line 232"
    return (E(wall(1, 118)) == V("g27", 36, 35) and E(table(1, 118)[0]) == 106 and E(table(1, 168)[0]) == 232 and
            E(wall18_he2()) == 20 and E(table(1, 2)[0]) == 0)


def wall18_he2():
    cells, kind = table(1, 118, 3, False)
    keep = sorted(c for c, k in kind.items() if k != 3)
    ren = {c: i for i, c in enumerate(keep)}
    return [(r, ren[c]) for r, c in cells if c in ren]


WIDE = {"1 to 118": (1, 118, None), "1 to 120": (1, 120, None), "1 to 138": (1, 138, None), "1 to 168": (1, 168, None),
        "1 to 170": (1, 170, None), "y(n), 121 to 240": (121, 240, None), "e(n), 1 to 240": (1, 240, None)}


def wall(first, last):
    """18 columns: kinds over d set aside"""
    cells, kind = table(first, last, 5)
    keep = sorted(c for c, k in kind.items() if k <= 2)
    ren = {c: i for i, c in enumerate(keep)}
    return [(r, ren[c]) for r, c in cells if c in ren]


@check
def g28():
    "wider tables by the program: 106, 136, 262, 232, 280, 90, 460; on the wall's 18 columns 36, 52, 18, 52: none is 9, 25, 35 or 45, the g's own, as a whole count"
    a = [E(table(*v)[0]) for v in WIDE.values()]
    b = [E(wall(*x)) for x in ((1, 118), (1, 120), (121, 240), (1, 240))]
    return a == [106, 136, 262, 232, 280, 90, V("g28", 460, 461)] and b == [36, 52, 18, 52] and not set(a + b) & {9, 25, 35, 45}


@check
def g29():
    "by hand: a kind opens in row 2l, so it leaves (2l-1) 2(2l+1) blanks: 6, 30, 70, 126, so 6, 36, 106, 232; rows 48, 42, 42, 32, 32, 18, 18, 0"
    cells, kind = table(1, 168)
    rows = Counter(r for r, _ in cells)
    gaps = [50 - rows[r] for r in range(1, 9)]
    full = closure(cells) - set(cells)
    by = Counter(kind[c] for _, c in full)
    by[1] += by.pop(0)                                                   # helium's own place counts with the p's
    return (gaps == [48, 42, 42, 32, 32, 18, 18, 0] and sum(gaps) == 232 and
            all(by[l] == (2 * l - 1) * 2 * (2 * l + V("g29", 1, 0)) for l in (1, 2, 3, 4)))


@check
def g30():
    "one letter, two things: a table's g is 9 places and 18 seats, a turn of three ways; the hidden four's g is 25, the whole fifth shell"
    fifth = [2 * l + 1 for l in range(5)]
    return size(G) == sum(fifth) == V("g30", 25, 24) and fifth[4] == 9 and 2 * 9 == 18


@check
def g31():
    "named by row, as the record names them, the 50-column chart's blanks are 139 shut, 92 open, 1 helium's; the founding cube's open cells are 92, too"
    cells, kind = table(1, 168)
    full = closure(cells) - set(cells)
    he = {(1, 1)}
    opn = [(r, c) for r, c in full if kind[c] < r and (r, c) not in he]
    cube = sum(1 for n in range(1, 8) for l in range(V("g31", 5, 4)) for k in range(1, 19) if l < n and k <= 2 * (2 * l + 1)) - 118
    small, kd = table(1, 118, 3)
    w = closure(wall(1, 118)) - set(wall(1, 118))
    wopen = sum(1 for r, c in w if r == 3)
    return len(opn) == 92 == cube and len(full) - 92 - 1 == 139 and wopen == 10


def report():
    print("36:", {NAME[k]: n for k, n in kinds_of_36().items()})
    print("d with d:", {(k[0] / 2, k[1] / 2): size(k) for k in times(D, D)})
    print("p with d:", {(k[0] / 2, k[1] / 2): size(k) for k in times(P, D)})
    c0, c4, G2 = pace_shells()
    print("pace: c0 %.6f c4 %.6f mean G^2 %.6f; c4*pi %.6f" % (c0, c4, G2, c4 * pi))
    for k, n in ((1, 1), (2, sqrt(2)), (3, sqrt(3)), (4, 2)):
        Gv = 1 / k - .5
        print("  off %d sheets: sum|n| %.4f, round %.4f, g part %.4f (G %.4f), rest %.4f" % (k, n, c0, c4 * Gv, Gv, n - c0 - c4 * Gv))
    for k, v in WIDE.items():
        cells, kind = table(*v)
        gp = closure(cells) - set(cells)
        print("table", k, "E =", E(cells), "columns", len(set(c for _, c in cells)), "rows", len(set(r for r, _ in cells)),
              "by kind", dict(Counter("spdfgh"[kind[c]] for _, c in gp)))
    print("wall's 18 columns, to 118, 120, y(n), e(n):", E(wall(1, 118)), E(wall(1, 120)), E(wall(121, 240)), E(wall(1, 240)), " helium at 2:", E(wall18_he2()))
    print("dial shares:", [str(dial_share([Fr(a), Fr(b), Fr(c)])[0]) for a, b, c in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 1, 0))])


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
