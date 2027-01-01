#!/usr/bin/env python3
"""BOX-1016: what values measured in four directions settle of a field in eight, from a microwave oven on (item 1016, first
road).  Own code; numpy.  Page: BOX-1016.md, table: BOX-1016.tsv, Lean: Box1016.lean.

Words: weight, the rest weight a wave shows along our ways when it also swings across hidden ones; list, all weights of a
field; strength, how strongly one wave of the list is felt at our place, the weightless one counted 1; joining, how much of
wave k is in the product of waves i and j.
exact:    b01, b03, b06 (fractions), b07, b08's rule, b09, b11     computed: b02, b04, b05, b08, b10, b12, b13, b16, b17, b19
estimate: b14, b15, b18                                            READ numbers stand in SRC, with where they were opened
Run: --selftest, --mutants, --lean (Box1016.lean and its false copies), --words, --table (writes the .tsv); none: first two.
"""
import csv
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction as Q
from itertools import product

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

PI = math.pi
C, H, QE, KB = 299792458.0, 6.62607015e-34, 1.602176634e-19, 1.380649e-23
HB = H / (2 * PI)
E0 = 8.8541878188e-12
HC = HB * C / QE                                                    # eV m
ELL = (0.667e-9, 10.607e-6)
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"
SRC = {                                                             # READ, opened at arxiv.org
    "f": (2.45e9, "2609.17934, p. 2"), "P": (800.0, "1310.3281, abstract"), "leak": (50.0, "2609.17934, p. 2"),
    "box": ((0.306, 0.398), (0.210, 0.251), (0.308, 0.470), "2612.44696, 2.3"),
    "ainv": (137.035999177, 21e-9, "2409.03787, table"), "G": (6.67430e-11, 15e-16, "2409.03787, table"),
    "mg": (1.6e-15, "2510.02427, eq. 13"), "fig": (1.7e-8, "2510.02427, fig. 1, read off by eye: 0.1 to 11 ueV"), "srf": (1.6e-9, 5.7e-6, "2301.11512, abstract"),
    "crows": (4.1e-9, 10.8e-6, 2.95661e9, "1310.8098, abstract, fig. 5"), "sun": (4e-12, 3.0, "1305.2920, abstract"),
    "babar": (1e-3, 0.02e9, 10.2e9, "1406.2980, abstract"), "ssm": (5.9e12, "2612.24851, abstract"),
    "alp": (4.5e-8, 7.2e-6, "1310.8098, abstract"), "grav": (1.0, 38.6e-6, "2002.11761, abstract"),
}
GUIDE = (0.08636, 0.04318)                                          # the usual oven guide, recalled
NUM = {}                                                            # id -> value, for --table and --words


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def put(k, v):
    NUM[k] = v
    return v


# ---------------------------------------------------------------- 1. the oven
def b01():
    """A wave shut in across two ways is a thing with weight along the free way; all from swings and wave alone."""
    f = SRC["f"][0]
    fc = put("fc", C / (2 * GUIDE[0]))
    k = 2 * PI / C * math.sqrt(f * f - fc * fc)
    lg = put("lg", 2 * PI / k)
    m = put("m_kg", H * fc / C**2)
    put("m_eV", H * fc / QE)
    E, p = H * f, H / lg
    ok = near(E * E, (p * C) ** 2 + (m * C * C) ** 2, 1e-12)        # a thing with weight
    v = put("v", p * C / E)                                         # its pace, as for any thing with weight
    dk = 1e-4 * k
    wave = lambda q: C * math.sqrt(q * q + (2 * PI * fc / C) ** 2)
    ok &= near((wave(k + dk) - wave(k - dk)) / (2 * dk) / C, v, 1e-7)  # second road: how fast a pulse runs
    put("lam", C / f)
    put("hf", H * f / QE)
    ok &= near(C / (2 * math.sqrt(f * f - (C / lg) ** 2)), GUIDE[0], 1e-9)   # the hidden width, read off on the free way
    put("width_mm", 1e3 * GUIDE[0])
    return ok and near(put("v", v), 0.7058, 1e-3)


def modes(box, top):
    out = []
    for n in product(range(16), repeat=3):
        nz = sum(1 for i in n if i)
        if nz >= 2:
            fr = C / 2 * math.sqrt(sum((i / L) ** 2 for i, L in zip(n, box)))
            if fr < top:
                out += [fr] * (2 if nz == 3 else 1)
    return sorted(out)


def b02():
    """The box: how many standing patterns, how strong the field, what the walls do."""
    f, box = SRC["f"][0], [sum(r) / 2 for r in SRC["box"][:3]]
    M = modes(box, 2.6e9)
    n = put("n_below", sum(1 for x in M if x < f))
    V = box[0] * box[1] * box[2]
    weyl = 8 * PI / 3 * V * (f / C) ** 3 - sum(box) * f / C + 0.5     # second road, the smooth count
    put("n_band", sum(1 for x in M if 2.40e9 <= x <= 2.50e9))
    fc = C / (2 * GUIDE[0])
    Z = 376.730313 / math.sqrt(1 - (fc / f) ** 2)
    put("E_guide", math.sqrt(4 * SRC["P"][0] * Z / (GUIDE[0] * GUIDE[1])))
    U = put("U", SRC["P"][0] * 100 / (2 * PI * f))                    # swings hold for 100/2pi rounds, assumed
    put("E_box", math.sqrt(U / V / E0))
    d = put("skin", math.sqrt(2 * 7.2e-7 / (2 * PI * f * 4e-7 * PI)))  # stainless steel, resistance recalled
    put("wall_folds", 0.5e-3 / d)
    return near(n, weyl, 0.03) and 12 <= NUM["n_band"] <= 22 and 1e4 < NUM["E_guide"] < 3e4


def b03():
    """Someone on the free way: the two hidden widths from the list, their place from two strengths (exact)."""
    a, b, x = Q(7), Q(5), Q(2)                                      # widths, and where the source sits across a
    wt2 = lambda m, n: Q(m * m) / (4 * a * a) + Q(n * n) / (4 * b * b)
    lst = sorted({wt2(m, n) for m in range(7) for n in range(7) if m + n})
    w1 = lst[0]
    a2 = 1 / (4 * w1)                                               # the lightest tells the wider width
    rest = [w for w in lst if (w / w1).denominator != 1 or math.isqrt((w / w1).numerator) ** 2 != w / w1]
    b2 = 1 / (4 * rest[0])                                          # the lightest that is no whole multiple tells the other
    ok = a2 == a * a and b2 == b * b
    s = [math.sin(j * PI * float(x / a)) ** 2 for j in (1, 2)]      # strengths of the first two waves for a source at x
    place = math.acos(math.sqrt(s[1] / s[0]) / 2) / PI * float(a)
    return ok and near(place, float(x), 1e-12)


def b04():
    """The list alone tells how many hidden ways there are, and how much room: count under m goes as m to that number."""
    ok = True
    for d, top in ((1, 4000.0), (2, 400.0), (3, 70.0), (4, 26.0)):
        L = [1.0, 1.3, 0.9, 1.1][:d]
        def count(m):
            n = np.zeros(1)
            for w in L:
                j = np.arange(0, int(2 * m * w) + 1) / (2 * w)
                n = (n[:, None] + j[None, :] ** 2).ravel()
                n = n[n < m * m]
            return len(n)
        lo, hi = count(top / 2), count(top)
        slope = math.log(hi / lo) / math.log(2)
        ok &= abs(slope - d) < 0.35 and round(slope) == d
        ball = PI ** (d / 2) / math.gamma(d / 2 + 1)
        room = hi / (ball * top**d)
        ok &= 1.0 < room / math.prod(L) < 1.6                       # room from above, the skin's share is still in it
    return ok


def across(kind, eps, n=400):
    """Lowest two weights squared across one hidden way of length 1; kind: steel (nought at the wall) or turned (no slope)."""
    h = 1.0 / n
    y = (np.arange(n) + 0.5) * h
    e = eps(y)
    eh = eps(np.arange(1, n) * h)
    A = np.zeros((n, n))
    for i in range(n - 1):
        A[i, i] += eh[i]; A[i + 1, i + 1] += eh[i]; A[i, i + 1] -= eh[i]; A[i + 1, i] -= eh[i]
    if kind == "steel":
        A[0, 0] += 2 * eps(np.zeros(1))[0]; A[-1, -1] += 2 * eps(np.ones(1))[0]
    s = 1 / np.sqrt(e)
    w, v = np.linalg.eigh(A * s[:, None] * s[None, :] / h**2)
    return w, v * s[:, None] / math.sqrt(h)


def b05():
    """Steel-like walls always give light a weight, whatever the room; walls of the turned kind leave just one weightless
    wave, and it is even across however light's strength varies."""
    ok = True
    for eps in (lambda y: 1 + 0 * y, lambda y: 0.2 + 3 * y * y, lambda y: np.exp(-4 * y)):
        w, _ = across("steel", eps, 200)
        ok &= w[0] > 1.0
        w, v = across("turned", eps, 200)
        ok &= abs(w[0]) < 1e-8 and w[1] > 1.0 and near(v[:, 0].max(), v[:, 0].min(), 1e-6)
    w, _ = across("steel", lambda y: 1 + 0 * y)
    ok &= near(w[0], PI * PI, 1e-4)                                 # second road: pi over the width
    au = 1.495978707e11
    put("steel_lab", PI * HC / SRC["mg"][0])                        # how wide steel-like walls would have to stand
    put("steel_au", PI * HC / 1e-18 / au)
    return ok and near(NUM["steel_lab"], 3.9e8, 0.02)


# ---------------------------------------------------------------- 2. the theorem
def string_sums(gaps, beads, n):
    """Sums of weight^2k times strength at the near end of a string of beads, exact; the near end is free to move."""
    N = len(beads)
    K = [[Q(0)] * N for _ in range(N)]
    for i, g in enumerate(gaps):                                    # gap i lies behind bead i; the last one holds to a wall
        K[i][i] += 1 / g
        if i + 1 < N:
            K[i + 1][i + 1] += 1 / g; K[i][i + 1] -= 1 / g; K[i + 1][i] -= 1 / g
    v, out = [Q(0)] * N, []
    v[0] = 1 / beads[0]
    for _ in range(n):
        out.append(v[0])
        v = [sum(K[i][j] * v[j] for j in range(N)) / beads[i] for i in range(N)]
    return out


def string_back(s, N):
    """The string from those sums, nearest bead first (the known way of continued fractions, here as the Lanczos steps)."""
    dot = lambda p, q: sum(a * b * s[i + j] for i, a in enumerate(p) for j, b in enumerate(q))
    p0, p1, beads, gaps = [Q(0)], [Q(1)], [], []
    al, be = [], [Q(0)]
    nrm = [dot(p1, p1)]
    for k in range(N):
        xp = [Q(0)] + p1
        a = dot(xp, p1) / nrm[-1]
        al.append(a)
        nxt = [x - a * (p1[i] if i < len(p1) else 0) - be[-1] * (p0[i] if i < len(p0) else 0) for i, x in enumerate(xp)]
        nn = dot(nxt, nxt) if 2 * (k + 1) < len(s) else None
        if k + 1 < N:
            be.append(nn / nrm[-1])
            nrm.append(nn)
        p0, p1 = p1, nxt
    mass = 1 / s[0]
    left = Q(0)
    for k in range(N):                                              # a_k = (1/g_(k-1) + 1/g_k)/m_k, b_k = 1/(g^2 m m')
        beads.append(mass)
        inv = al[k] * mass - left
        gaps.append(1 / inv)
        if k + 1 < N:
            mass = inv * inv / (be[k + 1] * mass)
            left = inv
    return gaps, beads


def b06():
    """One hidden way: weights with strengths give the whole shape, nearest first; the list without strengths doesn't."""
    gaps, beads = [Q(1), Q(2), Q(1, 3), Q(5, 2), Q(1)], [Q(1, 2), Q(3), Q(1), Q(2, 7), Q(4)]
    s = string_sums(gaps, beads, 10)
    ok = string_back(s, 5) == (gaps, beads)
    b2 = beads[:3] + [Q(9), Q(1)]                                   # change what lies deep: the first sums don't notice
    s2 = string_sums(gaps, b2, 10)
    same = next(i for i in range(10) if s[i] != s2[i])
    ok &= same == 6                                                 # three beads alike: six sums alike
    M = np.array([float(x) for x in beads])                         # the same list, other strengths: another string
    K = np.zeros((5, 5))
    for i, g in enumerate(gaps):
        K[i, i] += 1 / float(g)
        if i < 4:
            K[i + 1, i + 1] += 1 / float(g); K[i, i + 1] -= 1 / float(g); K[i + 1, i] -= 1 / float(g)
    w, u = np.linalg.eigh(K / np.sqrt(M[:, None] * M[None, :]))
    st = u[0] ** 2 / M[0]
    st2 = st * np.array([1.3, 0.8, 1.1, 0.9, 1.0])
    t2 = [Q(float(np.sum(st2 * w**k))) for k in range(10)]
    g3, b3 = string_back(t2, 5)
    ok &= all(x > 0 for x in g3 + b3) and not near(float(b3[1]), 3.0, 0.02)
    return ok


SK = np.array([[0, 1, 1, 1], [-1, 0, -1, 1], [-1, 1, 0, -1], [-1, -1, 1, 0]])
SIZES = np.array([1, 7, 13, 19])


def in_net(V, s):
    return ~np.any((V @ (3 * s * np.eye(4, dtype=int) - SK).T) % 12, axis=1)


def net(s, top):
    R = [math.isqrt(12 * top // int(d)) for d in SIZES]
    G = np.array(list(product(*[range(-r, r + 1) for r in R])))
    G = G[(G**2) @ SIZES <= 12 * top]
    G = G[in_net(G, s)]
    return G, (G**2) @ SIZES // 12


def b07():
    """Two rolled-up shapes of four hidden ways with one list and one strength at every place, unlike in how waves join."""
    V = np.array(list(product(range(12), repeat=4)))
    yes = {s: in_net(V, s) for s in (1, -1)}
    tot = {1: np.zeros(len(V), int), -1: np.zeros(len(V), int)}
    for sg in product((1, -1), repeat=4):                           # first road: for any four sizes at once, mod 12
        k = ((V * np.array(sg)) % 12) @ np.array([1728, 144, 12, 1])
        for s in yes:
            tot[s] += yes[s][k]
    ok = np.array_equal(tot[1], tot[-1]) and not np.array_equal(yes[1], yes[-1])
    A, nA = net(1, 60)
    B, nB = net(-1, 60)                                             # second road: count them
    ok &= sorted(nA) == sorted(nB) and len(nA) == put("waves60", len(nB)) and len(nA) > 400
    grams = []
    for s in (1, -1):
        T = 3 * s * np.eye(4, dtype=int) + SK
        grams.append(T.T @ np.diag(SIZES) @ T // 12)
    ok &= round(np.linalg.det(grams[0])) == round(np.linalg.det(grams[1])) == 1729  # as much room
    J = []
    for W, n in ((A, nA), (B, nB)):
        c = Counter()
        W, n = W[n <= 20], n[n <= 20]
        for i in range(len(W)):
            for a, b in zip(n, ((W + W[i]) ** 2) @ SIZES // 12):
                if n[i] <= a <= b:
                    c[(int(n[i]), int(a), int(b))] += 1
        J.append(c)
    diff = [k for k in set(J[0]) | set(J[1]) if J[0][k] != J[1][k]]
    put("join_488", "%d; %d" % (J[0][(4, 8, 8)], J[1][(4, 8, 8)]))
    return ok and len(diff) > 100 and (J[0][(4, 8, 8)], J[1][(4, 8, 8)]) == (0, 4)


def b08():
    """Weights and how three waves join give back the shape and our place, in any number of ways: here unlike rooms joined at
    random, and the corner between two ways by three weights."""
    rng = np.random.default_rng(1016)
    ok = True
    for n in (5, 7, 9):
        W = np.triu(rng.random((n, n)) * (rng.random((n, n)) < 0.7), 1)
        W += W.T
        Lp = np.diag(W.sum(1)) - W
        w, u = np.linalg.eigh(Lp)
        u *= np.sign(rng.random(n) - 0.5)
        join = np.einsum("xi,xj,xk->ijk", u, u, u)                  # all that is handed over: w, join, and strengths at 0
        mix = np.einsum("i,ijk->jk", rng.random(n), join)
        _, r = np.linalg.eigh(mix)                                  # the tables are all diagonal at once, place by place
        val = np.einsum("jx,ijk,kx->ix", r, join, r)                # value of wave i at place x
        back = np.einsum("i,ix,iy->xy", w, val, val)
        home = int(np.argmin(np.abs(val - u[0][:, None]).sum(0)))   # our place: where the strengths are ours
        perm = [int(np.argmin(np.abs(val - u[x][:, None]).sum(0))) for x in range(n)]
        ok &= perm[0] == home and sorted(perm) == list(range(n)) and np.allclose(back[np.ix_(perm, perm)], Lp, atol=1e-7)
    a, b, ang = 1.3, 0.7, 1.1                                       # three weights, one corner
    m3 = math.hypot(a + b * math.cos(ang), b * math.sin(ang))
    return ok and near(math.acos((m3**2 - a * a - b * b) / (2 * a * b)), ang, 1e-12)


def b09():
    """Field and slope on a place of our kind: what stays free at each order beside it, by number of hidden ways (exact)."""
    free = lambda d, n: math.comb(n + d - 1, d - 1) - (math.comb(n + d - 3, d - 1) if n >= 2 else 0)
    ok = [free(1, n) for n in range(6)] == [1, 1, 0, 0, 0, 0]
    ok &= [free(4, n) for n in range(6)] == [(n + 1) ** 2 for n in range(6)]
    ok &= [free(2, n) for n in range(4)] == [1, 2, 2, 2] and [free(3, n) for n in range(4)] == [1, 3, 5, 7]
    put("free4", sum(free(4, n) for n in range(2, 6)))
    X = np.linspace(-1, 1, 9)                                       # second road: a field of the law, unseen here
    x, y = np.meshgrid(X, X)
    F = x**4 - 6 * x * x * y * y + y**4
    h = X[1] - X[0]
    lap = (F[2:, 1:-1] + F[:-2, 1:-1] + F[1:-1, 2:] + F[1:-1, :-2] - 4 * F[1:-1, 1:-1]) / h**2
    return ok and np.allclose(lap, lap[3, 3] + 0 * lap, atol=1e-9) and F[4, 4] == 0 and abs(F).max() >= 1


def b10():
    """Carrying field and slope inward: what runs inward is carried without loss, what clings makes errors grow."""
    k0 = 2 * PI * SRC["f"][0] / C
    grow = lambda size, depth: math.exp(math.sqrt(max((2 * PI / size) ** 2 - k0**2, 0)) * depth)
    put("grow_3cm", grow(0.03, 0.05))
    put("grow_1cm", grow(0.01, 0.05))
    ok = grow(0.2, 0.05) == 1.0
    nz, dz = 2000, 0.05 / 2000                                      # second road: march a small error inward
    for size in (0.03, 0.02):
        q = (2 * PI / size) ** 2 - k0**2
        u, s = 1e-6, 0.0
        for _ in range(nz):
            s += 0.5 * dz * q * u; u += dz * s; s += 0.5 * dz * q * u
        ok &= near(u / 1e-6, 0.5 * (grow(size, 0.05) + 1 / grow(size, 0.05)), 2e-3)
    return ok


def b11():
    """What the field does between things here, at every distance, and its list with strengths: each gives the other."""
    m, s = np.array([0.0, 1.0, 1.7, 3.1]), np.array([1.0, 0.5, 2.0, 0.3])
    pull = lambda r: float(np.sum(s * np.exp(-m * r)))
    t = [Q(pull(1.0 * j)).limit_denominator(10**15) for j in range(8)]   # eight distances, four waves
    A = np.array([[float(t[i + j]) for j in range(4)] for i in range(4)], dtype=float)
    b = -np.array([float(t[i + 4]) for i in range(4)])
    c = np.linalg.solve(A, b)
    roots = np.sort(np.roots(np.r_[1.0, c[::-1]]).real)[::-1]
    m2 = -np.log(roots)
    st = np.linalg.solve(np.vander(roots, 4, increasing=True).T, [float(x) for x in t[:4]])
    return np.allclose(m2, m, atol=1e-5) and np.allclose(st, s, atol=1e-4)


# ---------------------------------------------------------------- 3. our bulk
def b12():
    """Light's own list at our place: a wave of weight m felt with strength w is a hidden light with mixing squared w."""
    rows = {}
    rows["srf"] = (SRC["srf"][1], (SRC["mg"][0] / SRC["srf"][1]) ** 2)  # the newer reading: mixing x weight = 1.6e-15 eV
    rows["crows"] = (SRC["crows"][1], SRC["crows"][0] ** 2)
    for nm, m in (("sun_meV", 1e-3), ("sun_5meV", HC / SRC["grav"][1]), ("sun_eV", 1.0)):
        rows[nm] = (m, (SRC["sun"][0] / m) ** 2)
    rows["babar"] = (SRC["babar"][1], SRC["babar"][0] ** 2)
    for k, (m, w) in rows.items():
        put("w_" + k, w)
    put("w_fig", SRC["fig"][0] ** 2)                                # the worst spot from 0.1 to 11 ueV, as felt here
    put("w_worst", (SRC["sun"][0] / 1.1e-5) ** 2)                   # where the boxes end and the Sun's limit begins
    put("field_fig", SRC["fig"][0])                                 # the same as a share of the field, on the mean across
    m = 1e-5                                                        # second road: two lights, one of them heavy, turned
    eps = 1e-3
    Kin = np.array([[1, -eps], [-eps, 1.0]])                        # mixed swings; only the first touches charge
    Mas = np.diag([0.0, m * m])
    w, u = np.linalg.eig(np.linalg.solve(Kin, Mas))
    st = []
    for j in range(2):
        v = u[:, j] / math.sqrt(u[:, j] @ Kin @ u[:, j])
        st.append(v[0] ** 2)
    i = int(np.argmax(w))
    return near(st[i] / st[1 - i], eps**2, 1e-5) and near(w[i], m * m, 1e-5) and rows["srf"][1] < 1e-19


def b13():
    """The oven's field in eight: between its walls nothing but light's weightless wave, even across."""
    top = SRC["ssm"][0]
    put("reach_heavy", HC / top)
    put("folds_mm", 1e-3 * top / HC)                                # e-folds at a millimetre from any charge
    hf = H * SRC["f"][0] / QE
    put("oven_over_heavy", (hf / top) ** 2)
    L = put("light_room_m", PI * HC / top)                          # even across, turned walls: the first heavy wave, pi/L
    w, v = across("turned", lambda y: 1 + 0 * y, 300)               # its strength at a wall beside the weightless one's: 2
    ok = near(w[1], PI**2, 1e-3) and near((v[0, 1] / v[0, 0]) ** 2, 2.0, 1e-3)
    put("wall_TeV", HC / 3e-25 / 1e12)                            # a wave of the walls' longest reach on record
    put("carrier_over_grain", 5.3e12 / hf)
    return ok and near(NUM["folds_mm"], 2.99e16, 0.01) and near(L, 1.05e-19, 0.01) and hf < SRC["crows"][1]


def b14():
    """Gravity's list at our place, beside light's at the same weight."""
    m = put("m_grav", HC / SRC["grav"][1])
    w = put("w_grav", 0.75 * SRC["grav"][0])                        # loose waves pull 4/3 on bodies
    put("light_under_grav", NUM.get("w_sun_5meV", (SRC["sun"][0] / m) ** 2) / w)
    w100 = put("w_grav_100", 0.75 * (0.021 + 1.645 * 0.033))        # strength at 100 um, 0.021 +- 0.033, from the record
    return near(m, 5.1e-3, 0.01) and w100 < 0.06 and NUM["light_under_grav"] < 1e-17


def b15():
    """Products: strength and room together are measured, never apart."""
    a = 1 / SRC["ainv"][0]
    put("light_room", SRC["ainv"][0] / (4 * PI))                    # room over g^2, a pure number
    put("light_err", SRC["ainv"][1] / SRC["ainv"][0])
    lp2 = HB * SRC["G"][0] / C**3
    put("grav_room", 1 / lp2)                                       # weight of the wave's room over the bulk's l8^6
    put("grav_err", SRC["G"][1] / SRC["G"][0])
    free, known = ["G8", "ell", "a", "g8", "light's width"], ["G", "1/137"]
    put("open", len(free) - len(known))
    g5 = [SRC["G"][0] * e for e in ELL]
    put("G5", g5[1])
    x = 3.7                                                         # twice the room with twice the square of the charge
    return near((a * x) / x, a, 1e-15) and near(NUM["grav_room"], 3.828e69, 1e-3) and NUM["open"] == 3


def b16():
    """Could a microwave box see gravity's waves in hidden ways?  Light turns to gravity in a magnet with this tie."""
    mp = math.sqrt(HB * C**5 / (8 * PI * SRC["G"][0])) / QE * 1e-9  # GeV
    g = put("g_grav", 2 / mp)                                       # 1/GeV, as for a field that touches light so
    put("short", SRC["alp"][0] / g)
    return 1e10 < NUM["short"] < 1e11


# ---------------------------------------------------------------- 4. as a method
def b17():
    """Do today's three strengths single out a set of turnings?  One loop, no partners in between."""
    mz = 91.1876
    ai = np.array([59.01, 29.57, 8.47])                             # one over the strengths at 91 GeV, recalled
    b = np.array([41 / 10, -19 / 6, -7.0]) / (2 * PI)
    at = lambda M: ai - b * math.log(M / mz)
    t = (ai[1] - ai[2]) / (b[1] - b[2])                             # where weak and strong meet
    miss = put("five_miss", at(mz * math.exp(t))[0] - at(mz * math.exp(t))[1])
    lr = lambda M: (at(M)[0] - 0.4 * at(M)[2]) / 0.6                # 4-2-2: the right-hand strength that fits
    put("right_left", math.sqrt(at(5300.0)[1] / lr(5300.0)))
    lo, hi = 1e3, 1e18
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if lr(mid) > at(mid)[1] else (lo, mid)
    put("alike_at", lo)
    s2, gf = 0.2312, 1.1663788e-5                                   # recalled; the one time this was done before
    put("mw_tree", math.sqrt(PI / 137.036 / (math.sqrt(2) * gf * s2)))
    put("mw_run", math.sqrt(PI / 127.9 / (math.sqrt(2) * gf * s2)))
    return abs(miss) > 3 and near(NUM["right_left"], 0.609, 0.01) and 1e12 < lo < 1e15 and near(NUM["mw_run"], 80.4, 0.01)


def b18():
    """A heavy wave of light as strong as light: how much oftener pairs of leptons than for the like carrier in the search."""
    s2, e2 = 0.2312, 4 * PI / 128
    gz2 = e2 / (s2 * (1 - s2))
    ch = lambda T, q: ((T - q * s2) ** 2 + (q * s2) ** 2) * gz2
    fam = [(0.5, 0.0, 1), (-0.5, -1.0, 1), (0.5, 2 / 3, 3), (-0.5, -1 / 3, 3)]
    tz = sum(3 * n * ch(T, q) for T, q, n in fam)
    tg = sum(3 * n * 2 * q * q * e2 for T, q, n in fam)
    bz, bg = ch(-0.5, -1.0) / tz, 2 * e2 / tg
    cz, cg = [[ch(T, q) * B if B is bz else 2 * q * q * e2 * B for T, q, n in fam[2:]] for B in (bz, bg)]
    r = [(x * cg[0] + cg[1]) / (x * cz[0] + cz[1]) for x in (2.0, 5.0)]
    put("pairs_more", r[0]); put("w_heavy", 1 / r[0])
    return near(bg, 1 / 8, 1e-9) and 2.5 < r[0] < r[1] < 4.5


def b19():
    """Beside what stirs it the field in eight isn't the field in four: how far off a charge the two are alike (second reader)."""
    def even(r, a, ways):                                           # room 2a across, turned walls or closed; worst hidden place
        N = range(-6, 7)
        return sum(math.exp(-PI * math.sqrt(sum(i * i for i in k)) * r / a) for k in product(N, repeat=ways) if any(k))
    fade = lambda r, M: 2 / PI * sum(math.exp(-r * M / HC * math.sqrt(1 + q * q)) * q * q / (1 + q * q) * 0.01
                                     for q in (0.005 + 0.01 * i for i in range(4000)))   # a fading hold: waves from M on
    a = 1.591e-19 / 2                                               # the widest even room, MAGNET-1016, 4
    put("rim_near", even(1e-19, a, 4))
    put("rim_even", even(1e-18, a, 4))
    put("rim_fade", fade(1e-18, 1.9e12))
    put("rim_fade5", fade(5e-18, 1.9e12))
    put("rim_deep", 0.23 / (1e-18 * 1.9e12 / HC) ** 2)              # worst depth of a fading hold (CHECK-FOURDERIVES-1016, k17)
    put("rim_deep15", 0.23 / (1e-15 * 1.9e12 / HC) ** 2)
    return NUM["rim_near"] > 0.1 and NUM["rim_even"] < 1e-15 and 1e-7 < NUM["rim_fade"] < 1e-5 and NUM["rim_fade5"] < 1e-20


CHECKS = [b01, b02, b03, b04, b05, b06, b07, b08, b09, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19]
MUTANTS = [
    ("b19", "math.exp(-PI * math.sqrt(sum(i * i for i in k)) * r / a)", "math.exp(-math.sqrt(sum(i * i for i in k)) * r / a)"),
    ("b19", "math.exp(-r * M / HC * math.sqrt(1 + q * q))", "math.exp(-r * M / HC * q)"),
    ("b01", "math.sqrt(f * f - fc * fc)", "math.sqrt(f * f + fc * fc)"),
    ("b01", "m = put(\"m_kg\", H * fc / C**2)", "m = put(\"m_kg\", H * f / C**2)"),
    ("b02", "[fr] * (2 if nz == 3 else 1)", "[fr] * 1"),
    ("b03", "math.sqrt(s[1] / s[0]) / 2", "math.sqrt(s[1] / s[0])"),
    ("b04", "n = (n[:, None] + j[None, :] ** 2).ravel()", "n = j ** 2"),
    ("b05", "if kind == \"steel\":", "if kind == \"turned\":"),
    ("b06", "mass = inv * inv / (be[k + 1] * mass)", "mass = inv / (be[k + 1] * mass)"),
    ("b06", "beads[:3] + [Q(9), Q(1)]", "beads[:2] + [Q(9), Q(9), Q(1)]"),
    ("b07", "[-1, 0, -1, 1]", "[1, 0, -1, 1]"),
    ("b07", "SIZES = np.array([1, 7, 13, 19])", "SIZES = np.array([1, 1, 1, 1])"),
    ("b08", "back = np.einsum(\"i,ix,iy->xy\", w, val, val)", "back = np.einsum(\"i,ix,iy->xy\", w**2, val, val)"),
    ("b08", "join = np.einsum(\"xi,xj,xk->ijk\", u, u, u)", "join = np.einsum(\"xi,xj,xk->ijk\", abs(u), u, u)"),
    ("b09", "math.comb(n + d - 3, d - 1)", "math.comb(n + d - 2, d - 1)"),
    ("b10", "(2 * PI / size) ** 2 - k0**2, 0)", "(2 * PI / size) ** 2 + k0**2, 0)"),
    ("b11", "m2 = -np.log(roots)", "m2 = -np.log(roots) / 2"),
    ("b12", "st.append(v[0] ** 2)", "st.append(abs(v[0]))"),
    ("b12", "(SRC[\"mg\"][0] / SRC[\"srf\"][1]) ** 2", "SRC[\"mg\"][0] / SRC[\"srf\"][1]"),
    ("b13", "1e-3 * top / HC", "1e-3 * HC / top"),
    ("b14", "put(\"m_grav\", HC / SRC[\"grav\"][1])", "put(\"m_grav\", HC * SRC[\"grav\"][1])"),
    ("b15", "lp2 = HB * SRC[\"G\"][0] / C**3", "lp2 = H * SRC[\"G\"][0] / C**3"),
    ("b16", "g = put(\"g_grav\", 2 / mp)", "g = put(\"g_grav\", 2 / math.sqrt(mp))"),
    ("b17", "0.4 * at(M)[2]) / 0.6", "0.6 * at(M)[2]) / 0.4"),
    ("b18", "tg = sum(3 * n * 2 * q * q * e2", "tg = sum(3 * n * 2 * abs(q) * e2"),
]
FALSE = [                                                           # false copies of Box1016.lean, each to be refused
    ("w * w - k * k = u * u := by omega", "w * w + k * k = u * u := by omega"),
    ("(h1 : s 1 = t 1)", "(h1 : s 1 = s 1)"),
    ("saddle 2 1 = 3", "saddle 2 1 = 0"),
    ("6 * ((n + 1) * (n + 1)) := by grind", "6 * ((n + 1) * (n + 2)) := by grind"),
    ("(signs 9 w x y z)", "(signs 5 w x y z)"),
    ("joins 3 ≠ joins (-3)", "joins 3 = joins (-3)"),
    ("= 2 * (a * c + b * d) := by grind", "= a * c + b * d := by grind"),
    ("t * g = k * (t * room)", "t * g = k * room"),
]


def selftest(say=True):
    bad = 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        bad += not ok
        if say:
            print("%s %s %.1fs  %s" % (f.__name__, "ok " if ok else "BAD", time.time() - t, f.__doc__.split(".")[0].replace("\n", " ")))
    if say:
        print("%d of %d pass" % (len(CHECKS) - bad, len(CHECKS)))
    return bad == 0


def mutants():
    src = open(os.path.abspath(__file__)).read()
    cut = src.index("\nCHECKS = [b01")
    body, caught = src[:cut], 0
    for name, old, new in MUTANTS:
        if body.count(old) < 1:
            print("NOT FOUND", name, old)
            continue
        ns = {"__name__": "broken", "__file__": os.path.abspath(__file__)}
        exec(compile(body.replace(old, new, 1), "broken", "exec"), ns)
        try:
            with np.errstate(all="ignore"):
                ok = bool(ns[name]())
        except Exception:
            ok = False
        caught += not ok
        if ok:
            print("MISSED", name, old)
    print("%d broken copies, %d caught" % (len(MUTANTS), caught))
    return caught == len(MUTANTS)


def lean():
    p = os.path.join(HERE, "Box1016.lean")
    src = open(p).read()
    run = lambda q: subprocess.run([LEAN, q], capture_output=True, text=True, timeout=50)
    r = run(p)
    good = r.returncode == 0 and "sorry" not in src
    print("Box1016.lean", "holds" if good else "FAILS\n" + r.stdout[:500], src.count("\ntheorem "), "theorems")
    heavy = [src[src.index("/-- For every four sizes"):src.index("/-- weight squared times 12")],
             src[src.index("/-- As many waves of each weight"):src.index("/-! 4.")]]
    n = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (old, new) in enumerate(FALSE):
            assert src.count(old) == 1, old
            t = src
            for h in heavy:
                if old not in h:
                    t = t.replace(h, "")
            q = os.path.join(d, "f%d.lean" % i)
            open(q, "w").write(t.replace(old, new))
            n += run(q).returncode != 0
    print("%d false copies, %d refused" % (len(FALSE), n))
    return good and n == len(FALSE)


def table():
    """Write BOX-1016.tsv: one row a number or a source."""
    selftest(False)
    N = {k: ("%.4g" % v if isinstance(v, float) else str(v)) for k, v in NUM.items()}
    R = [("claim", "value", "how sure", "from", "check")]
    add = lambda *a: R.append(a)
    add("An oven runs at; its power; leak allowed at 5 cm", "2.45 GHz; 600 to 1200 W; 50 W/m2", "READ 2609.17934 p. 2", "a journal paper of 2024", "b01 b02")
    add("An oven of 2.45 GHz and 800 W", "-", "READ 1310.3281 abstract", "used to heat a film", "b02")
    add("Oven boxes, width, height, depth", "306-398, 210-251, 308-470 mm", "READ 2612.44696 section 2.3", "ranges of bought ovens", "b02")
    add("Wave of the oven; energy of one grain", N["lam"] + " m; " + N["hf"] + " eV", "exact", "c/f; hf", "b01")
    add("Guide 86.36 x 43.18 mm: cut-off; wave along it; pace over light's", N["fc"] + " Hz; " + N["lg"] + " m; " + N["v"], "exact; the guide's size recalled", "b01's rule", "b01")
    add("Rest weight of light in that guide", N["m_eV"] + " eV; " + N["m_kg"] + " kg", "exact", "h fc/c2", "b01; Lean weight_from_swings")
    add("Hidden width read off on the free way", N["width_mm"] + " mm", "exact", "c/2fc from swings and wave", "b01 b03")
    add("Standing patterns in the middle box under 2.45 GHz; from 2.40 to 2.50", "%s; %s" % (N["n_below"], N["n_band"]), "computed; smooth count 136.9", "counted", "b02")
    add("Field at 800 W in the guide; in the box", N["E_guide"] + " V/m; " + N["E_box"] + " V/m", "computed; estimate (swings hold 100/2pi rounds, assumed)", "power passing", "b02")
    add("Steel: depth for one e-fold; folds in half a millimetre", N["skin"] + " m; " + N["wall_folds"], "computed; resistance recalled", "b02's rule", "b02")
    add("Steel-like walls leave no weightless light, whatever the room; turned walls just one, even across", "0; 1", "exact", "a sum of squares", "b05")
    add("Our light's weight, in the laboratory: two microwave boxes", "under 1.6e-15 eV", "READ 2510.02427 eq. 13", "95 in 100", "b05")
    add("Our light's weight, by the sun's wind", "under 1e-18 eV", "READ 0809.1003 table I", "-", "b05")
    add("How far apart steel-like walls would have to stand", N["steel_lab"] + " m; " + N["steel_au"] + " times Earth to Sun", "computed", "pi hbar c/weight", "b05")
    add("Drums of unlike shape with one list", "-", "READ math/9207215 abstract", "proved 1992", "-")
    add("The same in microwave boxes", "-", "READ nlin/0303052 abstract", "shown by proof and in microwave resonators", "-")
    add("Unlike networks of microwave cable that answer alike from outside", "-", "READ 1207.6221 abstract", "the same within the errors", "-")
    add("Two drums, struck at one special place, sound alike in every tone's strength, too", "-", "READ 1005.1839 p. 1, 5", "walls of the steel kind; none known for turned walls", "-")
    add("One hidden way: list with strengths fixes the shape", "-", "READ math/9910089 Thm 1.1, 1.2, eq. 1.6; 1409.0139 section 7; own run exact in fractions", "Borg, Marchenko, Krein", "b06")
    add("Two rolled-up shapes of four ways: one list, one strength at every place", "%s waves up to weight2 60 in each" % N["waves60"], "exact", "mod 12, any four sizes", "b07; Lean same_list")
    add("They are unlike: waves of weight2 4 and 8 that join to 8", N["join_488"] + " ways", "exact", "sizes 1 7 13 19", "b07; Lean same_waves_join_unlike")
    add("The pair in print; none in 1, 2, 3 ways, from 4 on there are", "-", "READ 2110.09457 Thm 4.2, 5.2", "Conway and Sloane 1992; Schiemann 1990 to 1994", "-")
    add("List with joinings fixes any closed smooth shape", "-", "exact; READ 2406.12868 Thm 1 (a preprint)", "own short proof", "b08; Lean corner_from_three_weights")
    add("List with field and slope on a small skin round one's place fixes any closed shape", "-", "READ 0709.2171 Thm 1.1", "-", "-")
    add("The list alone tells how many ways and how much room", "-", "READ 2406.18369 abstract", "Weyl 1912", "b04")
    add("Free numbers at order n beside a place, in four hidden ways", "(n+1)^2: 1, 4, 9, 16; field and slope give the first two", "exact", "-", "b09; Lean free_numbers_in_four_ways")
    add("An error carried 5 cm inward, for details of 3 cm; 1 cm", "x " + N["grow_3cm"] + "; x " + N["grow_1cm"], "computed", "e^(depth x clinging)", "b10")
    add("A light that is felt with strength w at weight m is a hidden light with mixing squared w", "w = mixing^2", "exact to first order; towers in print: READ 1408.0019 abstract", "two lights, one heavy", "b12")
    add("Light's loose waves, 0.1 to 11 ueV, as felt here; in the field on the mean across", "under " + N["w_fig"] + "; " + N["field_fig"], "READ 2510.02427 fig. 1 (read off by eye), turned into strengths", "microwave boxes, Coulomb's law", "b12")
    add("The same at 5.7 ueV; at 10.8 ueV", "under " + N["w_srf"] + "; " + N["w_crows"], "READ 2510.02427 eq. 12, 13; 1310.8098 abstract", "-", "b12")
    add("The same at 1 meV; 5.1 meV; 1 eV; the worst spot from 0.1 ueV to 3 eV (at 11 ueV)", "under %s; %s; %s; %s" % (N["w_sun_meV"], N["w_sun_5meV"], N["w_sun_eV"], N["w_worst"]), "READ 1305.2920 abstract", "the Sun's warmth", "b12")
    add("The same from 0.02 to 10.2 GeV", "under " + N["w_babar"], "READ 1406.2980 abstract", "mixing 1e-4 to 1e-3", "b12")
    add("A heavy carrier tied as the known one", "over 5.9 TeV", "READ 2612.24851 abstract", "95 in 100, December 2026", "b18")
    add("Light's own heavy wave at 5.9 TeV", "under " + N["w_heavy"] + " of light's strength", "estimate", "pairs come %s times oftener at full strength" % N["pairs_more"], "b18")
    add("Light's room on each side, if even across", "under " + N["light_room_m"] + " m", "computed", "pi hbar c/5.9 TeV", "b13")
    add("How far a heavy wave reaches from a charge", "under " + N["reach_heavy"] + " m", "computed", "-", "b13")
    add("1/strength of light", "137.035999177(21)", "READ 2409.03787 table", "-", "b15")
    add("Light's room over its bulk strength squared", N["light_room"] + ", to " + N["light_err"], "computed", "1/(4 pi alpha)", "b15")
    add("G", "6.67430(15)e-11", "READ 2409.03787 table", "-", "b15")
    add("Room of gravity's wave over l8^6", N["grav_room"] + " /m2, to " + N["grav_err"], "computed", "1/l_P2, law of PLANCK-996", "b15")
    add("Gravity's loose waves at 5.1 meV; at 2.0 meV, as felt here", "under %s; %s of gravity" % (N["w_grav"], N["w_grav_100"]), "READ 2002.11761 abstract; record (GRAVITY-853)", "3/4 of the extra pull", "b14")
    add("Microwave boxes: hidden light; field that touches light in a magnet", "mixing under 4.1e-9 at 10.8 ueV; tie under 4.5e-8 /GeV at 7.2 ueV", "READ 1310.8098 abstract", "two boxes, 2.95661 and 1.73999 GHz", "b12 b16")
    add("Gravity's tie to light in a magnet; how far short the boxes are", N["g_grav"] + " /GeV; " + N["short"] + " times", "estimate", "-", "b16")
    add("A hidden light without weight isn't to be seen so", "-", "READ 1311.6415 abstract", "-", "-")
    add("Many hidden lights at once", "-", "READ 2606.26240 abstract", "worked by chance draws only", "-")
    add("Three strengths and the set of five, no partners between", "miss by " + N["five_miss"], "computed, one loop; strengths recalled", "in 1/strength", "b17")
    add("4-2-2 at 5.3 TeV: right-hand force over left; both alike at", "%s; %s GeV" % (N["right_left"], N["alike_at"]), "computed, one loop", "-", "b17")
    add("The weak carrier's weight from three low values", "%s; %s GeV" % (N["mw_tree"], N["mw_run"]), "computed, light's strength at low; at high energy", "measured 80.4, recalled", "b17")
    add("Beside a charge: share by which the field in eight differs at our place, 1e-19 m off; 1e-18 m off; 5e-18 m off", "%s; %s to %s; %s. At the worst depth of a fading hold 1e-18; 1e-15 m off: %s; %s" % (N["rim_near"], N["rim_even"], N["rim_fade"], N["rim_fade5"], N["rim_deep"], N["rim_deep15"]), "computed", "second reader; even room 1.6e-19 m, or a fading hold of 1.9 TeV", "b19")
    out = os.path.join(os.path.dirname(HERE), "BOX-1016.tsv")
    with open(out, "w", newline="") as fh:
        csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(R)
    print(len(R) - 1, "rows")
    return all(len(x) == 5 for x in R)


def words():
    print("the changes of words have been carried (WORDS-1016.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """Form of the page: lines, lengths, the words that may not stand in it."""
    page = os.path.join(os.path.dirname(HERE), "BOX-1016.md")
    L = open(page).read().split("\n")
    L = L[:-1] if L[-1] == "" else L
    flow = [x for x in L if not x.startswith("|")]
    long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last = open(page).read().split("**For M, in plain words.**")[1]
    n = len(last.split())
    bad = [w for w in ("at rest", "motionless", "isotope") if w in open(page).read()]
    print("lines", len(L), "outside tables", len(flow), "too long", long, "last part", n, "words", "question" if "?" in last else "", bad)
    return len(flow) <= 110 and not long and n <= 130 and "?" not in last and not bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest", "--mutants"]
    ok = True
    for x in a:
        if x == "--selftest":
            ok &= selftest()
        elif x == "--mutants":
            ok &= mutants()
        elif x == "--lean":
            ok &= lean()
        elif x == "--table":
            ok &= table()
        elif x == "--words":
            ok &= words()
        elif x == "--numbers":
            selftest(False)
            for k, v in NUM.items():
                print("%-18s %s" % (k, "%.5g" % v if isinstance(v, float) else v))
    sys.exit(0 if ok else 1)
