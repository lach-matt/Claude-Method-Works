#!/usr/bin/env python3
"""CHECK-LIGHT3-908, the second reader's own sums (own code).  The sums of m01 to m06 and m09 to m12 were made before
the pages'
scripts were opened; m07, m08, m13 to m19 and this file after.
--selftest runs the checks, --mutants runs each with one thing broken (it must fail), --numbers prints the amounts,
--lean checks
CheckLight3908.lean and that broken copies are refused, --words tries the word changes of CHECK-LIGHT3-908.md, 9.
Pairs of numbers: l = 0.667 nm; 10.607 um.  One arrangement of the bulk is held fixed for each sum: a tool, not the
bulk."""
import itertools, math, os, re, subprocess, sys, tempfile, time
from collections import Counter
from fractions import Fraction as F
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
S915 = os.path.dirname(HERE)
LEAN = "/root/sci/bin/lean/lean"
HB, C, G, PI = 1.054571817e-34, 2.99792458e8, 6.6743e-11, math.pi
P2 = HB * G / C**3                                  # Planck area
ELL, XS = (0.667e-9, 10.607e-6), (1.53, 6.0)        # l; a wall's reach in l5 (record: 1.53, printed "1.5")
MUT, OUT = None, {}


def mu(k):
    return MUT == k


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def shape(l, x):
    a = x * (P2 * l) ** (1 / 3)
    V = 2 * l * a**3 / 15                           # gravity's own room at our place
    return a, (P2 * V) ** (1 / 6), V, 1 / l**2 + 3 / a**2


def alt(D, k, rng, legs=None):
    T = np.zeros((D,) * k)
    for c in ([legs] if legs else itertools.combinations(range(D), k)):
        v = 1.0 if legs else rng.normal()
        for p in itertools.permutations(range(k)):
            s = 1
            for i in range(k):
                for j in range(i):
                    if p[j] > p[i]: s = -s
            T[tuple(c[i] for i in p)] = s * v
    return T


def stress(T, g):
    k, D, gi, up = T.ndim, T.shape[0], np.linalg.inv(g), T
    for q in range(k):
        up = np.moveaxis(np.tensordot(gi, up, axes=(1, q)), 0, q)
    F2 = float((T * up).sum()) / math.factorial(k)
    mixed = T.reshape(D, -1) @ up.reshape(D, -1).T / math.factorial(k - 1)      # one leg up
    return mixed - 0.5 * np.eye(D) * F2, F2


def m01():
    "blind to size: in eight only three marks have a push and weight without trace; three marks have it in eight only"
    rng, blind = np.random.default_rng(11), []
    for D, k in [(8, k) for k in (2, 3, 4, 5)] + [(D, 4) for D in (6, 7, 9, 10)]:
        M = rng.normal(size=(D, D)); g = M @ np.diag([-1.0] + [1.0] * (D - 1)) @ M.T
        A = alt(D, k, rng); T, F2 = stress(A, g); T2, _ = stress(A, 2.25 * g)
        if abs(np.trace(T) / F2) < 1e-8: blind.append((D, k))
        if not np.allclose(T2 * 1.5 ** (2 * k), T, rtol=1e-7, atol=1e-7 * abs(T).max()): return False
    return blind == ([(8, 4)] if not mu("m01") else [(8, 3)])


def sixes(a, b, c):
    return [a, -a, b, -b, c, -c]


def grav(*t):
    v = sixes(*t); m = Counter(v[i] + v[j] for i in range(6) for j in range(i, 6)); m[0] -= 1
    return m


def light(*t):
    return Counter(sum(q) for q in itertools.combinations(sixes(*t), 3))


def tr(m, n, p=1):
    return sum(k * math.cos(2 * PI * w * p / n) for w, k in m.items())


def m02():
    "20 ways; along us 12 with light's spin and 8 with none; gravity 2 + 8 + 10; hidden motion 18 + 2 and 5 + 9 + 6"
    g, l = grav(1, 0, 0), light(1, 0, 0)
    six = [1, 0, -1, 0, 0, 0]                        # our three sideways ways; three outside ones: turns of ours only
    s = Counter(sum(q) for q in itertools.combinations(six, 3)); h = [s[0] - s[1], s[1] - s[2]]
    e = Counter(six[i] + six[j] for i in range(6) for j in range(i, 6)); e[0] -= 1
    hg = [e[0] - e[1], e[1] - e[2], e[2]]
    return sum(l.values()) == 20 == sum(g.values()) and (l[1] + l[-1], l[0]) == (12, 8 if not mu("m02") else 10) \
        and (g[2] + g[-2], g[1] + g[-1], g[0]) == (2, 8, 10) and h == [2, 6] and hg == [6, 3, 1]


def m03():
    """the two twenties: all six directions turned over: +20 against -20; no slow turn is kept (sums of squares 16 :
    12); half a turn in
    one plane +4, -4; half turns in two planes at once are kept; a quarter turn adds up alike, 8 and 8, but twice it
    doesn't"""
    over = (tr(grav(1, 1, 1), 2), tr(light(1, 1, 1), 2))
    sq = lambda m: sum(n * k * k for k, n in m.items())
    slow = all(sq(grav(*t)) * 12 == sq(light(*t)) * (16 if not mu("m03") else 12) and sq(grav(*t)) > 0
               for t in itertools.product(range(4), repeat=3) if any(t))
    one = (round(tr(grav(1, 0, 0), 2)), round(tr(light(1, 0, 0), 2)))
    two = (round(tr(grav(1, 1, 0), 2)), round(tr(light(1, 1, 0), 2)))
    q = (round(tr(grav(1, 0, 0), 4)), round(tr(light(1, 0, 0), 4)))
    return near(over[0], 20) and near(over[1], -20) and slow and one == (4, -4) and two == (4, 4) and q == (8, 8)


def m04():
    "one table: (8 + 8) x (8 + 8) = 256 holds gravity's twenty once (light x light) and this light's once (hand x like hand)"
    # doubled charges
    V = [(s if i == 0 else 0, s if i == 1 else 0, s if i == 2 else 0) for i in range(3) for s in (2, -2)]
    H = {e: [t for t in itertools.product((1, -1), repeat=3) if t[0] * t[1] * t[2] == e] for e in (1, -1)}
    x = lambda A, B: Counter(tuple(i + j for i, j in zip(p, q)) for p in A for q in B)
    three = Counter(tuple(map(sum, zip(*q))) for q in itertools.combinations(V, 3))
    six, one = Counter(V), Counter({(0, 0, 0): 1})
    two = Counter(tuple(map(sum, zip(*q))) for q in itertools.combinations(V, 2))
    gr = x(V, V); gr.subtract(two); gr.subtract(one); gr = +gr
    like = x(H[1], H[1]) + x(H[-1], H[-1]) if not mu("m04") else x(H[1], H[-1]) + x(H[-1], H[1])
    return sum(gr.values()) == 20 and like == three + six + six and x(V, V) == gr + two + one and (6 + 2 + 8) ** 2 == 256


def m05():
    "a filling of the outside four: pull 1/2 along ours, push 1/2 along the outside, sum nought; with no constant both bend alike, L = R"
    T, _ = stress(alt(8, 4, None, (4, 5, 6, 7)), np.diag([-1.0] + [1.0] * 7))
    d = np.diag(T); s = 1 if not mu("m05") else -1
    return np.allclose(d, [-0.5] * 4 + [0.5 * s] * 4) and abs(d.sum()) < 1e-12


def depth(q, u0=0.0):
    """bend 1, our four flat, one depth r, three like ways across; sizes e^A, e^C; q: the filling's bend at us, q
    e^(-8A) further down.
    A' = -1 + u, C' = -1 + v, v from the tie; returns the end, A, C, the slopes, and the rest after the filling
    reaches 14"""
    def v_(u, x):
        c0, b = 12 * u * u - 48 * u - 2 * x, 36 - 24 * u
        r = math.sqrt(b * b - 24 * c0)
        return 2 * c0 / (b + r) if b > 0 else (b - r) / 12
    def f(r, y):
        x = q * math.exp(max(-600, min(600, (8 if not mu("m06") else 4) * (r - y[0])))); v = v_(y[2], x)
        return (y[2], v, x + 11 * y[2] + 3 * v - 4 * y[2] ** 2 - 3 * y[2] * v), x, v
    r, y, mark = 0.0, [0.0, 0.0, u0], None
    for _ in range(60000):
        k1, x, v = f(r, y)
        if mark is None and x >= 14: mark = r
        if max(abs(y[2]),
            abs(v)) > 1e5: return r, y[0] - r, y[1] - r, y[2] - 1, v - 1, None if mark is None else r - mark
        h = 1 / max(60, 60 * abs(y[2]), 60 * abs(v), 60 * math.sqrt(x))
        g = lambda k, c: [y[i] + c * k[i] for i in range(3)]
        k2 = f(r + h / 2, g(k1, h / 2))[0]; k3 = f(r + h / 2, g(k2, h / 2))[0]; k4 = f(r + h, g(k3, h))[0]
        y = [y[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(3)]; r += h
    return None


def m06():
    "any even filling ends the deep: at ln(1/q)/8 + 0.23 bends; the three ways shut, ours turns and grows; 5.8 (ln part) for q = 1e-20"
    off = []
    for p in (16, 20, 40):
        e = depth(10.0**-p); off.append(e[0] - p * math.log(10) / 8)
        if not (e[4] < -1e4 and e[3] > 1e4): return False
    OUT["end of the deep beyond ln(1/q)/8"] = off
    return all(abs(o - 0.2327) < 2e-3 for o in off) and near(20 * math.log(10) / 8, 5.76, 1e-3)


def m07():
    """with plane, walls, crossing and all rooms in.  Off the sheets the bend that gathers lines, along any outside
    way, is x - 7K (x: the
    filling's, q/size^8); a sheet that pulls adds s(1/6 + n^2) > 0.  A line on which size falls to nought has x over
    14K from some spot on; a
    shortest line can't then be longer than pi/sqrt K (seven sideways ways, weights sin^2): 1.8 a in 638's rooms.  So
    no such line is endless"""
    K, ok = 1.0, True
    for x in (14.0, 20.0, 1e3):
        L = PI / math.sqrt(K) * 1.0001; n = 4000; h = L / n                  # second change of length, trapezoid
        s = sum(h * (7 * (PI / L * math.cos(PI * i * h / L)) ** 2 - (x - 7 * K) * math.sin(PI * i * h / L) ** 2)
            * (0.5 if i in (0, n) else 1) for i in range(n + 1))
        ok &= s < 0
    for nn in (0.0, 0.3, 1.0):
        # sheet's face turned: across is direction 4
        T = np.eye(8); u = np.zeros(8); u[4], u[5] = math.sqrt(nn), math.sqrt(1 - nn)
        T = -(np.eye(8) - np.outer(np.eye(8)[4], np.eye(8)[4])); R = T - np.eye(8) * np.trace(T) / 6
        ok &= near(float(u @ R @ u), 1 / 6 + nn) and (u @ R @ u) > 0
    # a start in which our size does fall to nought: what is left is under pi
    rest = depth(1e-10, -1e-3)[5]
    a, _, _, k8 = shape(ELL[0], XS[0]); OUT["longest rest of a line, in a"] = PI / math.sqrt(k8) / a
    return ok and (rest < PI if not mu("m07") else rest > PI) and near(OUT["longest rest of a line, in a"],
        PI / math.sqrt(3), 1e-6)


def m08():
    "steps that fit in a share alike in all ways, by the spike's own measure (6.4 K, m06): 0.5 to 4 at the corners, the same for every share and l"
    r = []
    for l in ELL:
        for x in XS:
            a, l8, _, _ = shape(l, x)
            for s in (117e-6, 1e-2):
                b = 8 * PI**2 * l8**6 / s**8 * (1.5 * s / a) ** 8
                r.append(math.sqrt(math.exp(8 * 0.2327) * 3 / a**2 / b))
    OUT["steps that fit at the corners"] = (r[0], r[2])
    return near(r[0], r[1]) and near(r[0], r[4],
        1e-6) and abs(r[0] - 0.5) < 0.02 and (3.7 < r[2] < 4.1 if not mu("m08") else r[2] > 7)


def m09():
    "a counted filling runs off: N steps in a room V weigh pi N^2/V, less in a wider one; out of gravity's room in a/c; at its front it bends alike for ever"
    E = lambda V: PI / V if not mu("m09") else PI * V
    OUT["a/c, s"] = [shape(l, x)[0] / C for l in ELL for x in XS]
    # (steps per room)^2 / size^8 at a corner of a share of side t
    front = [(1 / t**4) ** 2 * (t / 3) ** 8 for t in (1.0, 1e3, 1e9)]
    return E(2) < E(1) < E(0.5) and near(front[0],
        front[2]) and 2.7e-35 < OUT["a/c, s"][0] < 3e-35 and 2.7e-33 < OUT["a/c, s"][3] < 2.9e-33


def m10():
    """one step in gravity's own room bends 165 to 2.7 times 1/l^2, weighs 28 to 0.46 of our push, alike at every l;
    a/l8 = 1.73, 3.43; the other
    reader's 1.5 to 11.5 is the same law in the room 16 l a^3.  Set against the whole pull 7 K8 the count goes as l"""
    r = []
    for l in ELL:
        for x in XS:
            a, l8, V, K = shape(l, x)
            bend = 8 * PI**2 * l8**6 / V**2 * l * l
            push = (12 / l) * (a**3 / 15) / (8 * PI * l8**6)
            other = 1 / math.sqrt(8 * PI / 3 * P2 * PI * l * l / (16 * l * a**3))
            r.append((bend, PI / V / push, a / l8, other, math.sqrt(7 * K / (8 * PI**2 * l8**6)) * V))
    OUT["bend; over our push; a/l8; the other reader's count; count against the whole pull"] = r
    if mu("m10"): r[2] = (r[2][0] * 1.1,) + r[2][1:]
    return all(near(r[i][j], r[i + 2][j], 1e-9) for i in (0,
        1) for j in range(4)) and 164 < r[0][0] < 166 and abs(r[1][0] - 2.74) < 0.01 \
        and abs(r[0][1] - 27.6) < 0.1 and abs(r[1][1] - 0.457) < 0.001 and abs(r[0][3]
            - 1.475) < 0.01 and abs(r[1][3] - 11.46) < 0.02 \
        and near(r[2][4] / r[0][4], (ELL[1] / ELL[0]) ** (2 / 3), 1e-6)


def m11():
    "own four and four: L^3 goes as N l8^3, L as N times the Planck length of those who live in it: both pages right, in two rulers"
    l8, N, g2, ok = 1.0, 7.0, 2 * PI, True
    for N in (1.0, 7.0, 1e6):
        # 3/L^2 = 8 pi l8^6 (2 pi N/(8 pi^2 L^4/3))^2/(2 g2)
        L = (3 * N**2 / (4 * PI * g2)) ** (1 / 6) * l8
        lhs = 3 / L**2; rhs = 8 * PI * l8**6 * (2 * PI * N / (8 * PI**2 * L**4 / 3)) ** 2 / (2 * g2)
        lp = math.sqrt(l8**6 / (8 * PI**2 * L**4 / 3))
        ok &= near(lhs, rhs) and near(L, N * lp * (1 if not mu("m11") else N))
    OUT["N for L = l: by l8; by the Planck length there"] = [((l / shape(l, x)[1]) ** 3 * math.sqrt(8 * PI**2 / 3),
        l / math.sqrt(P2)) for l in ELL for x in XS]
    return ok


def bern(n):
    B = [F(1)]
    for q in range(1, n + 1): B.append(-sum(math.comb(q + 1, k) * B[k] for k in range(q)) / F(q + 1))
    return B


BN = bern(16)


def sideways(d, k):
    "zeta(0) of the sideways k-marks on a round space of d directions"
    h = F(d - 1, 2); fac = [j for j in range(d) if j not in (k, d - 1 - k)]; p = [F(0), F(2)]
    for j in fac:
        q = [F(0)] * (len(p) + 1)
        for i, a in enumerate(p): q[i] += a * (j - h); q[i + 1] += a
        p = q
    z = F(0)
    for i, a in enumerate(p):
        a = a / (math.factorial(k) * math.factorial(d - 1 - k)); u = 1 + h
        z += a * (-sum(math.comb(i + 1, j) * BN[j] * u ** (i + 1 - j) for j in range(i + 2)) / F(i + 1))
        if i % 2: z += (h - k) ** (i + 1) * a / (i + 1)
    return z


def m12():
    """its own break of blindness: -8051/5670; the rule met in two, four, six (1/3, -31/45, 221/210).  Beside the
    bulk's constant in 638, whose
    rooms are bent by the walls: 7e-3 to 1e-4; the 3e-53; 1e-61 of the print page holds for a bulk bent by l alone,
    with a room l^4"""
    B = lambda p: sum((-1) ** (p - k) * sideways(2 * p + 2, k) for k in range(p + 1)) + (-1) ** p * (p + 1)
    b = [B(p) for p in range(4)]; t = 8051 / 5670 / (32 * PI**4 / 105)
    part = [8 * PI * l8**6 * t * K**3 / 8 / 21 for a, l8, V, K in (shape(l, x) for l in ELL for x in XS)]
    alone = [t * 8 * PI * P2 / l**2 / 21 for l in ELL]
    OUT["break over the constant: 638; a bulk bent by l alone"] = (part, alone)
    return b == [F(1, 3), F(-31, 45), F(221, 210), F(-8051, 5670) if not mu("m12") else F(-31,
        45)] and abs(part[0] - 7.2e-3) < 1e-4 \
        and abs(part[1] - 1.19e-4) < 2e-6 and 2e-53 < alone[0] < 4e-53 and 0.5e-61 < alone[1] < 2e-61


def m13():
    "heat: 0.027 a way (own: 4/7 (43/427)^(4/3)); 20 ways 0.54, 12 ways 0.32, allowed 0.107; but that counts a thing of four directions"
    w = 4 / 7 * (43 / 4 / 106.75) ** (4 / 3)
    return abs(w - 0.0268) < 1e-4 and abs(20 * w - 0.535) < 0.01 and (20 * w > 0.107 if not mu("m13") else 3 * w > 0.107)


def m14():
    """held at a plane?  Weight of an even wave over the outside, Size^(D - 2 legs): eight, three marks: 0, no end,
    not held; gravity 6, held.
    In five: no marks +3, held; one mark +1, not; three marks -3, but its twin is the field with no marks: +3, held"""
    e = lambda D, marks: D - 2 * (marks + 1)
    twin = lambda D, marks: max(e(D, marks), e(D, D - 2 - marks))
    # n outside ways, size falls as 1/r: int r^(n-1) r^-p; in one's own ruler p > n
    held = lambda p, n: p > n
    r = [held(twin(8, 3), 4), held(6, 4), held(twin(5, 0), 1), held(twin(5, 1), 1), held(twin(5, 3), 1)]
    return r == ([False, True, True, False, True] if not mu("m14") else [False, True, True, False, False])


def betti(sph):
    p = [1]
    for s in sph:
        q = [0] * (len(p) + s)
        for i, c in enumerate(p): q[i] += c; q[i + s] += c
        p = q
    return p + [0] * 8


def m15():
    """a charge of it needs a closed four-face round the hole: none if the hole is round (six ways), none if it is
    drawn out along the three walls
    (three ways round, three without end); one if drawn out in two.  Sheets miss our place, 2 + 3 < 7, and moving
    too, 3 + 4 < 8; 676's meet it"""
    b = [betti((6,))[4], betti((3,))[4], betti((4,))[4]]
    return b == ([0, 0, 1] if not mu("m15") else [0, 1, 1]) and 2 + 3 < 7 == 4 + 3 and 3 + 4 < 8 == 4 + 4 + 0


def m16():
    "the register: 11 rows rest on MB by name, 22 with those that rest on them"
    dep = {}
    for line in open(os.path.join(D68, "WARPTHEOREM.md"), encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split(" | ")]
        if re.match(r"\| [A-Z] \| ",
            line) and len(c) >= 5 and c[1] and "(" not in c[3] and c[1].split()[0] not in dep: dep[c[1].split()[
                0]] = c[3].split()
    one = {k for k, v in dep.items() if "MB" in v}; S = {"MB"}
    while True:
        n = {k for k, v in dep.items() if S & set(v)} - S
        if not n: break
        S |= n
    OUT["rows on MB; with the rows on them"] = (len(one), len(S) - 1)
    return (len(one), len(S) - 1) == ((11, 22) if not mu("m16") else (11, 11))


def kept(k):
    "how many fields of k legs in 4 + 4 look alike to all who move and turn along our four"
    L = list(itertools.combinations(range(8), k)); ix = {c: i for i, c in enumerate(L)}; rows = []
    for a, b in itertools.combinations(range(4), 2):
        J = np.zeros((8, 8)); J[a, b] = 1; J[b, a] = 1 if a == 0 else -1
        M = np.zeros((len(L), len(L)))
        for c in L:
            for s in range(k):
                for t in range(8):
                    if J[t, c[s]] and (t not in c or t == c[s]):
                        d = list(c); d[s] = t; o = sorted(range(k), key=lambda i: d[i]); sg = 1
                        for i in range(k):
                            for j in range(i):
                                if o[j] > o[i]: sg = -sg
                        M[ix[tuple(sorted(d))], ix[c]] += sg * J[t, c[s]]
        rows.append(M)
    u, s, v = np.linalg.svd(np.vstack(rows)); null = v[(s > 1e-9).sum():]
    return len(null), sorted({sum(i < 4 for i in L[j]) for r in null for j in range(len(L)) if abs(r[j]) > 1e-9})


def m17():
    """638's rooms: of its field's 70 numbers just 2 look alike to all who move along us, one with all four legs
    along us, one with none; of a sheet's
    56 world ways just 4 do, and none has time in it.  So no wall can hold its charge, and both numbers are the same
    in all 16 rooms"""
    f, s = kept(4), kept(3)
    OUT["alike along us: field; sheets (count; legs along us)"] = (f, s)
    return f == ((2, [0, 4]) if not mu("m17") else (2, [2])) and s == (4, [0])


def m18():
    """the turn angle: across a wall where it jumps by d the filling across jumps by d times the one along us, so by
    nought if there is none; the angle's
    own term has no shape in it, so no weight and no pull; a wall needs a pull whose trace is seven times its weight,
    the light has nought"""
    jump = lambda d, along: d * along
    T, _ = stress(alt(8, 4, np.random.default_rng(3)), np.diag([-1.0] + [1.0] * 7))
    wall = np.diag([-1.0] * 7 + [0.0])
    return jump(0.7, 0) == 0 and jump(0.7,
        1) != 0 and abs(np.trace(T)) < 1e-10 and np.trace(wall) == (-7 if not mu("m18") else 0)


def m19():
    "the full law: one such light at a level spot holds no lines; two laid crosswise do"
    lev = lambda L: sum(e * e - g * g for e, g in L) == 0 and sum(e * g for e, g in L) == 0
    one = [(e, g) for e in range(-6, 7) for g in range(-6, 7) if lev([(e, g)])]
    return one == [(0, 0)] and lev([(3, 0), (0, 3)] if not mu("m19") else [(3, 0), (3, 0)])


CH = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12, m13, m14, m15, m16, m17, m18, m19]


def selftest(show=False):
    t, bad = time.time(), 0
    for f in CH:
        ok = bool(f()); bad += not ok
        print(("ok   " if ok else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split())[:150])
    if show:
        for k, v in OUT.items(): print(" *", k, ":", v)
    print("%d checks, %d bad, %.1f s" % (len(CH), bad, time.time() - t)); return bad


def mutants():
    global MUT
    miss, t = 0, time.time()
    for f in CH:
        MUT = f.__name__
        try: r = bool(f())
        except Exception: r = False
        if r: miss += 1; print("MISSED", MUT)
    MUT = None
    print("%d broken copies, %d missed, %.1f s" % (len(CH), miss, time.time() - t)); return miss


BROKEN = [("4 * (-h) + 4 * h = 0", "4 * (-h) + 3 * h = 0"), ("6 * (n * n) + 7", "6 * (n * n) + 5"), ("≤ 7 * (a * a",
    "≤ 6 * (a * a"),
          ("+ 4 * (a*a + b*b + c*c) := by", "+ 8 * (a*a + b*b + c*c) := by"), ("(-1) * (-1) * (-1) * x ≠ x",
              "(-1) * (-1) * x ≠ x"),
          ("= b2 + th * e2) :", "= b2 - th * e2) :"), ("b1 + d * 0", "b1 + d * 1"), ("15 * V = 2 * l * a3",
              "15 * V = 2 * a3"),
          ("(h2 : e * g = 0) : e = 0 ∧", "(h2 : e * g = 1) : e = 0 ∧"), ("(0 * 0 - e * e)", "(e * e - 0 * 0)")]


def lean():
    src, bad = open(os.path.join(HERE, "CheckLight3908.lean"), encoding="utf-8").read(), 0
    def run(t):
        with tempfile.TemporaryDirectory(dir=os.path.join(HERE, "w")) as d:
            p = os.path.join(d, "M.lean"); open(p, "w", encoding="utf-8").write(t)
            return subprocess.run([LEAN, p], capture_output=True, timeout=30).returncode == 0
    if not run(src): bad += 1; print("Lean file refused")
    for a, b in BROKEN:
        if src.count(a) != 1: bad += 1; print("not once:", a, src.count(a)); continue
        if run(src.replace(a, b)): bad += 1; print("MISSED", b)
    print("Lean: file and %d broken copies, %d bad" % (len(BROKEN), bad)); return bad




def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    for line in open(os.path.join(here, "..", "CHECK-LIGHT3-908.md"), encoding="utf-8"):
        m = re.match(r"\| (?:\*\*In )?`([^`]+)`(?::\*\*)?[^|]* \| (.*) \|$", line.rstrip("\n"))
        if not m or not os.path.exists(os.path.join(here, "..", m[1])): continue
        text = " ".join(open(os.path.join(here, "..", m[1]), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").replace("⏎", " ").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(1 if {"--selftest": selftest, "--mutants": mutants, "--numbers": lambda: selftest(True), "--lean": lean,
        "--words": words}[a]() else 0)
