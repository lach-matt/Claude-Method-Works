#!/usr/bin/env python3.11
"""Which shell is which field (item 1054, helper Y).  Own code; numpy for one grid only.
  python3.11 -B whichfield_1054.py             the numbers
  python3.11 -B whichfield_1054.py --selftest  checks w01 to w18
  python3.11 -B whichfield_1054.py --mutants   broken copies, each has to fail its own check
"""
import sys
from collections import Counter
from fractions import Fraction as Fr
from math import comb, sqrt, pi

BROKEN = None


def V(key, good, bad):
    """good value, or the broken one when that mutant runs"""
    return bad if BROKEN == key else good


# ---------- turnings of four ways, by weights; a thing is a Counter {weight: how many}
def tensor(A, B):
    C = Counter()
    for (a1, a2), m in A.items():
        for (b1, b2), n in B.items():
            C[(a1 + b1, a2 + b2)] += m * n
    return C


def sym2(A):
    C = Counter()
    L = [w for w, m in A.items() for _ in range(m)]
    for i in range(len(L)):
        for j in range(i, len(L)):
            C[(L[i][0] + L[j][0], L[i][1] + L[j][1])] += 1
    return C


def power(A, k, sym=True):
    """k-fold symmetric (or antisymmetric) power, by letters"""
    L = [w for w, m in A.items() for _ in range(m)]
    C = Counter()

    def go(i, left, w):
        if left == 0:
            C[w] += 1
            return
        for j in range(i, len(L)):
            go(j if sym else j + 1, left - 1, (w[0] + L[j][0], w[1] + L[j][1]))
    go(0, k, (0, 0))
    return C


def su2su2(C):
    """weights (w1,w2) -> highest pieces (2jL, 2jR)"""
    D = Counter()
    for (a, b), m in C.items():
        D[(int(a + b), int(a - b))] += m
    out = Counter()
    while True:
        D = +D
        if not D:
            return out
        top = max(D)
        m = D[top]
        out[top] += m
        for x in range(-top[0], top[0] + 1, 2):
            for y in range(-top[1], top[1] + 1, 2):
                D[(x, y)] -= m
        assert min(D.values(), default=0) >= 0


def shells(C):
    """{order: how many} for the sets of 1, 4, 9, 16, 25; the rest apart"""
    S = su2su2(C)
    on = {a: m for (a, b), m in S.items() if a == b}
    off = {k: m for k, m in S.items() if k[0] != k[1]}
    return dict(sorted(on.items())), off


FOUR = Counter({(1, 0): 1, (-1, 0): 1, (0, 1): 1, (0, -1): 1})
ONE = Counter({(0, 0): 1})


def bulkarrow(n_ours=4):
    C = Counter(FOUR)
    C[(0, 0)] += n_ours
    return C


def size(C):
    return sum(C.values())


# ---------- turnings of three ways: weights are 2m
def spins3(L):
    """list of 2m -> Counter of 2j"""
    C, out = Counter(L), Counter()
    while +C:
        C = +C
        t = max(C)
        m = C[t]
        out[t] += m
        for x in range(-t, t + 1, 2):
            C[x] -= m
    return out


def sq(L):
    return [L[i] + L[j] for i in range(len(L)) for j in range(i, len(L))]


def parts(n, top=None):
    top = top or n
    if n == 0:
        yield []
        return
    for k in range(min(n, top), 0, -1):
        for r in parts(n - k, k):
            yield [k] + r


# ---------- own ways to swing of a weightless field with s like marks, D directions
def swings(s, D):
    n = D - 2
    return comb(n + s - 1, s) - (comb(n + s - 3, s - 2) if s > 1 else 0)


# ---------- hydrogen's places as one set of the fifteen moves; two such sets
def hyd(N):
    """{(n, 2mL, 2mR): count}"""
    C = Counter()
    for n in range(1, N + 1):
        for a in range(-(n - 1), n, 2):
            for b in range(-(n - 1), n, 2):
                C[(n, a, b)] += 1
    return C


def shift(N):
    """a slope in the rim's four ways adds one step and turns as an arrow"""
    return [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]


def spinfield(s, N):
    """a weightless field of own spin s in the even bulk of five: lowest step s+2, parts (s+1)^2, slopes; ties taken off"""
    def tower(E, j):
        C = Counter()
        for a in range(-j, j + 1, 2):
            for b in range(-j, j + 1, 2):
                C[(E, a, b)] += 1
        for d in shift(N):                       # times 1/(1 - x_d), cut at N
            new = Counter()
            for (e, a, b), m in sorted(C.items()):
                k = 0
                while e + k <= N:
                    new[(e + k * d[0], a + k * d[1], b + k * d[2])] += m
                    k += 1
            C = new
        return C
    C = tower(s + 2, s)
    if s > 0:
        T = tower(s + 3, s - 1)
        for k, m in T.items():
            C[k] -= m
    return +C


def two_sets(N, which="all"):
    H = hyd(N)
    L = [k for k, m in H.items() for _ in range(m)]
    C = Counter()
    for i, x in enumerate(L):
        for j, y in enumerate(L):
            if x[0] + y[0] > N:
                continue
            if which == "like" and j < i:
                continue
            if which == "unlike" and j <= i:
                continue
            C[(x[0] + y[0], x[1] + y[1], x[2] + y[2])] += 1
    return C


# ---------- masses: PDG 2026 as held in the repository (captures/PDG-2026.tsv), GeV; spins 1, 2, 3, 4
LINES = {
    "rho/a": [0.77511, 1.3182, 1.6888, 1.967],
    "omega/f": [0.78266, 1.2754, 1.667, 2.018],
    "K*": [0.89188, 1.4273, 1.779, 2.048],
    "phi/f'": [1.01946, 1.5173, 1.854],
}
HIGH = {"rho/a": {5: 2.330, 6: 2.450}, "omega/f": {5: 2.250, 6: 2.469}, "K*": {5: 2.382}}   # READ 1402.5603, table 8


def foretell(m1, m2, J, pw=2):
    return (m1 ** pw + (J - 1) * (m2 ** pw - m1 ** pw)) ** (1.0 / pw)


def first_of(l, rule):
    """the element at which orbit kind l is first filled, two seats a place"""
    Z = 0
    todo = [(n, k) for n in range(1, 12) for k in range(n)]
    key = {"sum": lambda t: (t[0] + t[1], t[0]), "n": lambda t: (t[0], t[1])}[rule]
    for n, k in sorted(todo, key=key):
        if k == l:
            return Z + 1
        Z += 2 * (2 * k + 1)


def cube_fixed(maxl):
    """waves of order l in four ways that the cube's 384 moves leave as they are: by counting even-even-even-even polynomials"""
    def npoly(d):                                # symmetric polynomials in four squares, degree d
        return 0 if d % 2 else sum(1 for p in parts(d // 2, d // 2 or 1) if len(p) <= 4) if d else 1
    return [npoly(l) - (npoly(l - 2) if l >= 2 else 0) for l in range(maxl + 1)]


def held(N, n=1600, L=14.0):
    """levels under the edge of -N(N+1)/cosh^2, as frequency over the edge"""
    import numpy as np
    x = np.linspace(-L, L, n)
    h = x[1] - x[0]
    d = 2 / h ** 2 + N * N - N * (N + 1) / np.cosh(x) ** 2
    M = np.diag(d) + np.diag(-np.ones(n - 1) / h ** 2, 1) + np.diag(-np.ones(n - 1) / h ** 2, -1)
    e = np.linalg.eigvalsh(M)
    return [sqrt(max(v, 0)) / N for v in e if v < N * N - 0.05]


# ---------- hide two of five known fields
KNOWN = {"gravity": 2, "light": 1, "weak": 1, "strong": 1, "value": 0}
TURN_SHAPES = {                                   # four hidden ways closed up: what gravity's turnings give
    "flat ring of four": {"light", "value"},      # four lights of the plain kind, sizes as values
    "ball's skin of four": {"value"},             # ten turnings, SO(5): none of the known sets alone
    "CP2": {"strong", "value"},                   # eight turnings
    "ball's skin of two, two rings": {"light", "weak", "value"},
}


def hide():
    from itertools import combinations
    res = {}
    pairs = list(combinations(KNOWN, 2))
    for sh, gives in TURN_SHAPES.items():
        res["A " + sh] = [p for p in pairs if "gravity" not in p and set(p) <= gives]
    res["A shape picked afterwards"] = sorted({p for s in TURN_SHAPES for p in res["A " + s]})

    def byspin(rule):
        ok = []
        for p in pairs:
            left = {KNOWN[k] for k in KNOWN if k not in p}
            ask = set(range(max(left) + 1)) - left if rule == "below the top" else set(range(5)) - left
            if all(KNOWN[k] in ask for k in p) and len({KNOWN[k] for k in p}) == 2:
                ok.append(p)
        return ok
    res["B no gap below the top"] = byspin("below the top")
    res["B up to g"] = byspin("up to g")
    res["C heavy partners"] = []
    return pairs, res


CHECKS = []


def check(f):
    CHECKS.append(f)
    return f


@check
def w01():
    "gravity's 36 under the four hidden ways: 11 s, 4 p, 1 d"
    on, off = shells(sym2(bulkarrow(V("w01", 4, 3))))
    return on == {0: 11, 1: 4, 2: 1} and not off


@check
def w02():
    "light 8 = 4 s + 1 p; three marks 56 = 4 s + 7 p + 24 on no shell; a half-turn field 16 on no shell"
    L = shells(bulkarrow())
    T = power(bulkarrow(), V("w02", 3, 2), sym=False)
    t, toff = shells(T)
    half = Counter()
    for a in (1, -1):
        half[(Fr(a, 2), Fr(a, 2))] += 4
        half[(Fr(a, 2), Fr(-a, 2))] += 4
    hs = su2su2(half)
    return (L == ({0: 4, 1: 1}, {}) and size(T) == 56 and t == {0: 4, 1: 7}
            and sum((a + 1) * (b + 1) * m for (a, b), m in toff.items()) == 24
            and all(a != b for a, b in hs) and sum((a + 1) * (b + 1) * m for (a, b), m in hs.items()) == 16)


@check
def w03():
    "gravity's 36 under our own three ways: 16 s, 5 p, 1 d, and not 1+3+5+7+9+11"
    L = [2, 0, -2] + [0] * V("w03", 5, 4)
    return spins3(sq(L)) == Counter({0: 16, 2: 5, 4: 1})


@check
def w04():
    "no turning of three ways, however it acts on eight directions, parts 36 into 1+3+5+7+9+11"
    want = Counter({2 * k: 1 for k in range(V("w04", 6, 1))})
    hits, n = 0, 0
    tot = V("w04", 8, 1)
    for p in parts(tot):
        n += 1
        L = [x for k in p for x in range(-(k - 1), k, 2)]
        hits += spins3(sq(L)) == want
    return n == 22 and hits == 0


@check
def w05():
    "a field with r like marks has hidden orders 0 to r only: a g first at r = 4; the bend (336) stops at d"
    tops = [max(shells(power(bulkarrow(), r))[0]) for r in range(V("w05", 5, 4))]
    two = power(bulkarrow(), 2, sym=False)
    B = sym2(two)
    B.subtract(power(bulkarrow(), 4, sym=False))
    on, off = shells(+B)
    return tops == [0, 1, 2, 3, 4] and size(+B) == 336 and max(on) == 2 and on.get(4) is None


@check
def w06():
    "two d's, alike: 45 = 1+9+25+10; unlike: 36 = 3+3+15+15; four p's alike: 35 = 1+9+25"
    d = Counter({(a + b) and (0, 0) or (0, 0): 0 for a in (0,) for b in (0,)})
    s2 = sym2(FOUR)
    s2[(0, 0)] -= 1
    d = +s2
    assert size(d) == 9
    on, off = shells(sym2(d))
    un = power(d, 2, sym=V("w06", False, True))
    o2, f2 = shells(un)
    o4, f4 = shells(power(FOUR, 4))
    return (on == {0: 1, 2: 1, 4: 1} and off == {(4, 0): 1, (0, 4): 1} and size(un) == 36
            and o2 == {} and sorted((a + 1) * (b + 1) for a, b in f2) == [3, 3, 15, 15]
            and o4 == {0: 1, 2: 1, 4: 1} and not f4)


@check
def w07():
    "weightless fields of the bulk: five directions 1, 3, 5, 7, 9; eight 1, 6, 20, 50, 105; four 1, 2, 2, 2, 2"
    f = lambda D: [swings(s, D) for s in range(5)]
    return f(V("w07", 5, 6)) == [1, 3, 5, 7, 9] and f(8) == [1, 6, 20, 50, 105] and f(4) == [1, 2, 2, 2, 2]


@check
def w08():
    "one hidden way singled out: the fifth set of 25 parts into 1+3+5+7+9"
    l = V("w08", 4, 3)
    L = [a + b for a in range(-l, l + 1, 2) for b in range(-l, l + 1, 2)]
    return spins3(L) == Counter({0: 1, 2: 1, 4: 1, 6: 1, 8: 1}) and len(L) == 25


@check
def w09():
    "two hydrogen sets = one weightless field of the even bulk of five for each own spin, to step 9, every weight"
    N = 9
    R = Counter()
    for s in range(0, V("w09", N - 1, 5)):        # broken: stop at g
        R.update(spinfield(s, N))
    return R == two_sets(N)


@check
def w10():
    "pairs that swapping leaves alone: own spins 0, 2, 4, ...; pairs that change sign: 1, 3, 5, ..."
    N = 7
    a, b = Counter(), Counter()
    for s in range(0, N - 1):
        (a if s % 2 == V("w10", 0, 1) else b).update(spinfield(s, N))
    return a == two_sets(N, "like") and b == two_sets(N, "unlike")


@check
def w11():
    "the lowest wave of own spin s has (s+1)^2 parts: 1, 4, 9, 16, 25; the value's step 2 gives weight -4"
    low = [sum(m for (e, _a, _b), m in spinfield(s, s + 2).items() if e == s + 2) for s in range(5)]
    E = V("w11", 2, 4)
    return low == [1, 4, 9, 16, 25] and E * (E - 4) == -4 and min(x * (x - 4) for x in range(0, 9)) == -4


@check
def w12():
    "a slope of the value in the even bulk: pace squared solves its law; its width against what light shows"
    m2, k = -4, V("w12", 2, 3)                    # f = e^(-k y): k^2 - 4k - m2 = 0
    ok = k * k - 4 * k - m2 == 0
    widths = [x / 2 for x in (0.667e-9, 10.607e-6)]
    return ok and all(w > 1e9 * 1e-19 for w in widths)


@check
def w13():
    "first g in an atom: element 121 by n + l, 93 by n; each new kind of orbit at 1, 5, 21, 57, 121"
    return (first_of(4, V("w13", "sum", "n")) == 121 and first_of(4, "n") == 93
            and [first_of(l, "sum") for l in range(5)] == [1, 5, 21, 57, 121])


@check
def w14():
    "own spins 3 and 4 hidden: foretold from 1 and 2 by equal steps of mass squared, 7 of 7 within 6 in 100"
    worst = 0
    worst1 = 0
    n = 0
    for k, L in LINES.items():
        for J in range(3, len(L) + 1):
            n += 1
            worst = max(worst, abs(foretell(L[0], L[1], J, V("w14", 2, 1)) / L[J - 1] - 1))
            worst1 = max(worst1, abs(foretell(L[0], L[1], J, 1) / L[J - 1] - 1))
    return n == 7 and worst < 0.06 and worst1 > 0.15


@check
def w15():
    "the pull read off the shells: 0.18 GeV^2, 0.9 GeV a femtometre, from the printed slope 0.882"
    T = 1 / (2 * pi * V("w15", 0.882, 0.441))
    return abs(T - 0.180) < 0.002 and abs(T / 0.1973270 - 0.914) < 0.01


@check
def w16():
    "the cube's moves leave one wave of order 0, none of 1, 2, 3, one of 4 (then 0, 1, 0, 2)"
    return cube_fixed(V("w16", 8, 4)) == [1, 0, 0, 0, 1, 0, 1, 0, 2]


@check
def w17():
    "a sheet's well: 1 held wave for the sine hill, 2 for the fourth power, 5 at N = 5; sqrt(3)/2; 3/5, 4/5, .917, .980"
    a = held(2)
    b = held(V("w17", 5, 4))
    want = [0, 3 / 5, 4 / 5, sqrt(21) / 5, sqrt(24) / 5]
    return (len(held(1)) == 1 and len(a) == 2 and abs(a[1] - sqrt(3) / 2) < 1e-3
            and len(b) == 5 and all(abs(x - y) < 4e-3 for x, y in zip(b[1:], want[1:])))


@check
def w18():
    "ten pairs hidden: A gives back 3 by one shape at the most, 4 if it's picked afterwards; B 0 or 1; C 0; 12 > 10 turnings"
    pairs, r = hide()
    best = max(len(r["A " + s]) for s in TURN_SHAPES)
    n = V("w18", 4, 5)
    return (len(pairs) == 10 and best == 3 and len(r["A shape picked afterwards"]) == 4
            and len(r["B no gap below the top"]) == 0 and len(r["B up to g"]) == 1
            and n * (n + 1) // 2 < 1 + 3 + 8)


def run():
    out = {}
    for f in CHECKS:
        try:
            out[f.__name__] = bool(f())
        except Exception as e:                    # a broken copy may crash: that is a failure of the check
            out[f.__name__] = False
            if BROKEN is None:
                print("   ", f.__name__, repr(e))
    return out


def report():
    print("gravity, four hidden ways:", shells(sym2(bulkarrow())))
    print("light:", shells(bulkarrow()), " three marks:", shells(power(bulkarrow(), 3, sym=False)))
    print("four marks, 330 parts:", size(power(bulkarrow(), 4)), shells(power(bulkarrow(), 4)))
    print("gravity, our three ways (2j: how many):", dict(spins3(sq([2, 0, -2] + [0] * 5))))
    print("swings: D=5", [swings(s, 5) for s in range(6)], "D=8", [swings(s, 8) for s in range(6)])
    for k, L in LINES.items():
        print(k, [(J, round(foretell(L[0], L[1], J), 3), L[J - 1], f"{100*(foretell(L[0], L[1], J)/L[J-1]-1):+.1f}%",
                   f"equal steps of mass {100*(foretell(L[0], L[1], J, 1)/L[J-1]-1):+.1f}%") for J in range(3, len(L) + 1)],
              [(J, round(foretell(L[0], L[1], J), 3), m, f"{100*(foretell(L[0], L[1], J)/m-1):+.1f}%")
               for J, m in HIGH.get(k, {}).items()],
              "next", [(J, round(foretell(L[0], L[1], J), 2)) for J in (7, 8)])
    T = 1 / (2 * pi * 0.882)
    print("pull from slope 0.882:", T, "GeV^2 =", T / 0.1973270, "GeV/fm")
    pairs, r = hide()
    for k, v in r.items():
        print("hide two:", k, len(v), "of", len(pairs), v)
    print("first g:", first_of(4, "sum"), first_of(4, "n"))
    print("held N=5:", held(5))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        r = run()
        for f in CHECKS:
            print("ok  " if r[f.__name__] else "FAIL", f.__name__, f.__doc__)
        print(sum(r.values()), "of", len(r))
        sys.exit(0 if all(r.values()) else 1)
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            BROKEN = f.__name__
            try:
                good = bool(f())
            except Exception:
                good = False
            caught += not good
            print("caught" if not good else "MISSED", f.__name__)
        print(caught, "of", len(CHECKS), "broken copies caught")
        sys.exit(0 if caught == len(CHECKS) else 1)
    report()
