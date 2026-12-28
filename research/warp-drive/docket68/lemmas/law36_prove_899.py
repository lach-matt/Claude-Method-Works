#!/usr/bin/env python3
"""law36_prove_899.py: the law that joins gravity's 36 parts to the table's 36 moves, as theorems (item 899)

Own code. Whole numbers and fractions only, no floating point; z3 for the parts that need "for every real number".
    python3 law36_prove_899.py             the numbers the page quotes
    python3 law36_prove_899.py --selftest  every check, one a line
    python3 law36_prove_899.py --mutants   broken copies, each must fail at least one check
Signs: S a symmetric form (a part), P the pairing that drives (z' = P S z), W = P^-1 the pairing that is kept
(X^T W + W X = 0).  With J standard, J J = -1, both are J up to a sign and X = J S.
Directions 0..7: time, x, y, z (ours), depth, wall 1, wall 2, wall 3 (outside).  G: the bulk's ruler, one time.
"""
import itertools as it
import random
import sys
from fractions import Fraction as Fr

try:
    import z3
except ImportError:
    z3 = None

M = set()  # switches for the broken copies
N = 8
OURS, OUT = range(4), range(4, 8)
PAIRS = [(i, j) for i in range(N) for j in range(i, N)]
TWOS = list(it.combinations(range(N), 2))


# ---- 0. exact tools --------------------------------------------------------------------------------------------------
def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c) if x and y) for c in bt] for r in a]


def tr(a):
    return [list(r) for r in zip(*a)]


def add(a, b, s=1):
    return [[x + s * y for x, y in zip(r, q)] for r, q in zip(a, b)]


def scale(c, a):
    return [[c * x for x in r] for r in a]


def com(a, b):
    return add(mul(a, b), mul(b, a), -1)


def zero(n=N, m=None):
    return [[0] * (m or n) for _ in range(n)]


def one(n=N):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def diag(v):
    return [[v[i] if i == j else 0 for j in range(len(v))] for i in range(len(v))]


def flat(a):
    return [x for r in a for x in r]


def nought(a):
    return not any(flat(a))


class Rows:
    """rows kept in echelon form, sparse and exact"""

    def __init__(s):
        s.piv = {}

    def reduce(s, row):
        if any(isinstance(v, float) for v in row.values()):
            raise TypeError('a number that is not exact')
        row = {k: Fr(v) for k, v in row.items() if v}
        while row:
            k = min(row)
            if k not in s.piv:
                return row
            c = row[k]
            for q, v in s.piv[k].items():
                w = row.get(q, 0) - c * v
                if w:
                    row[q] = w
                else:
                    row.pop(q, None)
        return row

    def put(s, row):
        row = s.reduce(row)
        if row:
            k = min(row)
            c = row[k]
            s.piv[k] = {q: v / c for q, v in row.items()}
            return True
        return False

    def kernel(s, n):
        """a basis of all v with row . v = 0 for every row kept"""
        out = []
        for f in range(n):
            if f in s.piv:
                continue
            v = [Fr(0)] * n
            v[f] = Fr(1)
            for k in sorted(s.piv, reverse=True):
                v[k] = -sum((c * v[q] for q, c in s.piv[k].items() if q != k), Fr(0))
            out.append(v)
        return out


def sparse(v):
    return {i: x for i, x in enumerate(v) if x}


def rank(vecs):
    r = Rows()
    return sum(r.put(sparse(v)) for v in vecs)


def solve_kernel(rows, n):
    r = Rows()
    for v in rows:
        r.put(sparse(v))
    return r.kernel(n)


def inverse(a):
    n = len(a)
    m = [[Fr(x) for x in r] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c]), None)
        if p is None:
            return None
        m[c], m[p] = m[p], m[c]
        d = m[c][c]
        m[c] = [x / d for x in m[c]]
        for r in range(n):
            if r != c and m[r][c]:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [r[n:] for r in m]


def charpoly(a):
    """coefficients of det(t - a), highest first, exact (Faddeev and LeVerrier)"""
    n, c, m = len(a), [Fr(1)], zero(len(a))
    for k in range(1, n + 1):
        m = add(mul(a, m), scale(c[-1], one(n)))
        am = mul(a, m)
        c.append(-Fr(sum(am[i][i] for i in range(n))) / k)
    return c


def signature(s):
    """(plus, minus, nought) of a symmetric form, by exact completion of squares"""
    s = [[Fr(x) for x in r] for r in s]
    n, sig = len(s), [0, 0]
    left = list(range(n))
    while left:
        i = next((i for i in left if s[i][i]), None)
        if i is None:
            ij = next(((i, j) for i in left for j in left if s[i][j]), None)
            if ij is None:
                break
            i, j = ij
            for k in range(n):
                s[i][k] += s[j][k]
            for k in range(n):
                s[k][i] += s[k][j]
        d = s[i][i]
        sig[d < 0] += 1
        for r in left:
            if r != i and s[r][i]:
                f = s[r][i] / d
                for k in range(n):
                    s[r][k] -= f * s[i][k]
                for k in range(n):
                    s[k][r] -= f * s[k][i]
        left.remove(i)
    return sig[0], sig[1], n - sum(sig)


def unit(i, j, sign=1):
    m = zero()
    m[i][j] = 1
    m[j][i] = 1 if i == j else sign
    return m


FORMS = [unit(i, j) for i, j in PAIRS]
KIND = [(i > 3) + (j > 3) for i, j in PAIRS]  # 0 ours x ours, 1 between, 2 outside x outside


def pairing(pairs, sizes=None):
    """W with W(a, b) = size for each pair (a, b), nought else"""
    w = zero()
    for (a, b), c in zip(pairs, sizes or [1] * len(pairs)):
        w[a][b], w[b][a] = Fr(c), -Fr(c)
    return w


STRAIGHT = pairing([(4, 0), (5, 1), (6, 2), (7, 3)])  # ours are places, outside their pushes
P0 = inverse(STRAIGHT)


def random_pairing(seed):
    """a pairing with no pattern at all: 28 whole numbers, nowhere nought"""
    rng = random.Random(seed)
    while True:
        w = zero()
        for i, j in TWOS:
            w[i][j] = rng.randint(-5, 5)
            w[j][i] = -w[i][j] if 'antisymmetric' not in M else w[i][j]
        if inverse(w):
            return w


def keeps(x, w):
    return nought(add(mul(tr(x), w), mul(w, x)))


def movers(w):
    """all straight-line flows that keep w: found by solving, not by the law"""
    rows = []
    for i in range(N):
        for j in range(N):
            r = {}
            for k in range(N):  # sum_k X_ki W_kj + W_ik X_kj
                for key, v in ((k * N + i, w[k][j]), (k * N + j, w[i][k])):
                    r[key] = r.get(key, 0) + v
            rows.append([r.get(q, 0) for q in range(N * N)])
    return [[v[N * i:N * i + N] for i in range(N)] for v in solve_kernel(rows, N * N)]


# ---- T1, T2 ----------------------------------------------------------------------------------------------------------
def all_to_all(w):
    """(moves of the law that keep w, size of their span, size of all that keep w, all of these come from forms)"""
    p = inverse(w)
    xs = [mul(p, s) for s in FORMS]
    good = sum(keeps(x, w) for x in xs)
    allm = movers(w)
    back = all(nought(add(mul(w, x), tr(mul(w, x)), -1)) for x in allm)
    return good, rank(map(flat, xs)), len(allm), back


def cayley(x):
    """a finite turn made from a move: (1 - x)^-1 (1 + x)"""
    return mul(inverse(add(one(), x, -1)), add(one(), x))


def alike(w, seed):
    rng = random.Random(seed)
    p = inverse(w)
    s, t = ([[Fr(0)] * N for _ in range(N)] for _ in range(2))
    for m in (s, t):
        for i, j in PAIRS:
            m[i][j] = m[j][i] = Fr(rng.randint(-3, 3), 7)
    a = cayley(mul(p, t))
    if 'any turn' in M:
        a = add(one(), unit(0, 1))
        a[0][0] = 3
    ai = inverse(a)
    left = mul(p, mul(tr(ai), mul(s, ai)))
    right = mul(a, mul(mul(p, s), ai))
    return left == right


def rules(w, turns, anywhere=False):
    """how many linear rules F: forms -> forms (or: forms -> any of the 64 flows) commute with these moves of w.
    A rule to moves is P times a rule to forms, so that is the count of rules from parts to moves.
    """
    p = inverse(w)
    cells = [(i, j) for i in range(N) for j in range(N)] if anywhere else PAIRS
    num = {c: k for k, c in enumerate(cells)}
    m = len(cells)
    at = lambda i, j: num[(i, j)] if anywhere else num[(min(i, j), max(i, j))]
    rows = Rows()
    for x in turns:
        # how x acts on a form: S -> -(x^T S + S x); entry (i, j) of the image
        act = [{(k, l): v for (k, l), v in dict_of(add(mul(tr(x), s), mul(s, x))).items() if k <= l} for s in FORMS]
        sup = [[(k, x[k][i]) for k in range(N) if x[k][i]] for i in range(N)]
        for a in range(36):
            for i, j in cells:
                r = {}
                for (k, l), v in act[a].items():  # F(x . S_a)
                    q = PNUM[k, l]
                    r[q * m + at(i, j)] = r.get(q * m + at(i, j), 0) + v
                for k, v in sup[i]:
                    q = a * m + at(k, j)
                    r[q] = r.get(q, 0) - v
                for k, v in sup[j]:
                    q = a * m + at(i, k)
                    r[q] = r.get(q, 0) - v
                rows.put(r)
    return 36 * m - len(rows.piv)


PNUM = {c: k for k, c in enumerate(PAIRS)}


def dict_of(a):
    return {(i, j): v for i, r in enumerate(a) for j, v in enumerate(r) if v}


def turns_of(w, rulers):
    """the moves of w that keep these rulers too"""
    p = inverse(w)
    basis = [mul(p, s) for s in FORMS]
    rows = []
    for g in rulers:
        im = [flat(add(mul(tr(x), g), mul(g, x))) for x in basis]
        rows += [list(c) for c in zip(*im)]
    return [combine(v, basis) for v in solve_kernel(rows, 36)]


def combine(v, mats):
    out = zero(len(mats[0]))
    for c, m in zip(v, mats):
        if c:
            out = add(out, scale(c, m))
    return out


# ---- T3 --------------------------------------------------------------------------------------------------------------
def blocks(w):
    """for the ten of ours, the sixteen, the ten outside: which (reads, changes) their moves have; o ours, x outside"""
    p = inverse(w)
    out = []
    for k in range(3):
        seen = set()
        for s, q in zip(FORMS, KIND):
            if q == k:
                for (i, j), _ in dict_of(mul(p, s)).items():
                    seen.add('ox'[j > 3] + 'ox'[i > 3])
        out.append(' '.join(sorted(seen)))
    return out


def grading(w):
    """do ours commute, outside commute, between close, and ours with outside give between?"""
    p = inverse(w)
    kind = lambda s: {(i > 3) + (j > 3) for i, j in dict_of(s)}
    got = {}
    for a in range(36):
        for b in range(a + 1, 36):
            c = mul(mul(FORMS[a], p), FORMS[b])
            c = add(c, tr(c))
            got.setdefault((KIND[a], KIND[b]) if KIND[a] <= KIND[b] else (KIND[b], KIND[a]), set()).update(kind(c))
    return got


def ten_of_ours(w):
    """the ten of ours: closed by themselves? how many commute with all ten? (come round, don't, nought) by own trace"""
    p = inverse(w)
    xs = [mul(p, s) for s, q in zip(FORMS, KIND) if q == 0]
    r = rank(map(flat, xs))
    closed = rank(list(map(flat, xs)) + [flat(com(a, b)) for a, b in it.combinations(xs, 2)]) == r
    idle = 10 - rank([sum((flat(com(a, b)) for b in xs), []) for a in xs])
    return closed, idle


def matchings(left=tuple(range(N))):
    if not left:
        yield ()
        return
    a = left[0]
    for b in left[1:]:
        rest = tuple(x for x in left if x not in (a, b))
        for m in matchings(rest):
            yield ((a, b),) + m


def cross(m):
    return sum((a < 4) != (b < 4) for a, b in m)


# ---- T4 --------------------------------------------------------------------------------------------------------------
def bracket(s, p, t):
    a, b = mul(mul(s, p), t), mul(mul(t, p), s)
    return add(a, b, -1 if 'bracket' not in M else 1)


def amounts(sigma, w):
    """the four amounts of disorder of a filling with spread sigma: read off det(t - sigma w)"""
    return charpoly(mul(sigma, w))


# ---- T5: the atom's fifteen and the walls' fifteen --------------------------------------------------------------------
def second_form():
    """the atom's second form as a form on four places and four pushes"""
    return diag([1, 1, -1, -1] * 2 if 'second form' not in M else [1] * 8)


def atoms_sixteen(w, k):
    """forms S whose move commutes with the second form's"""
    p = inverse(w)
    kk = mul(p, k)
    im = [flat(com(mul(p, s), kk)) for s in FORMS]
    return [combine(v, FORMS) for v in solve_kernel([list(c) for c in zip(*im)], 36)]


def fifteen(w, k):
    """of the sixteen, those that share nothing with the second form (trace of the product of the two moves is nought)"""
    p = inverse(w)
    s16 = atoms_sixteen(w, k)
    kk = mul(p, k)
    t = [sum(mul(mul(p, s), kk)[i][i] for i in range(N)) for s in s16]
    return [combine(v, s16) for v in solve_kernel([t], len(s16))]


def killing(mats):
    """(don't come round, come round, nought) by the set's own trace, exact"""
    r = Rows()
    n = len(mats)
    cols = [flat(m) for m in mats]
    # coordinates by solving on pivot places
    a = [list(c) for c in zip(*cols)]
    ech, places = Rows(), []
    for i, row in enumerate(a):
        if ech.put(sparse(row)):
            places.append(i)
        if len(places) == n:
            break
    inv = inverse([a[i] for i in places])
    ad = []
    for x in mats:
        c = []
        for y in mats:
            f = flat(com(x, y))
            v = [f[i] for i in places]
            c.append([sum(q * z for q, z in zip(row, v)) for row in inv])
        ad.append(c)
    k = [[sum(ad[i][q][s] * ad[j][s][q] for q in range(n) for s in range(n) if ad[i][q][s]) for j in range(n)]
         for i in range(n)]
    return signature(k)


ETA6 = [1, 1, 1, -1, 1, -1]  # x y z t, and the two more: four like space, two like time


def kron(a, b):
    return [[x * y for x in r for y in q] for r in a for q in b]


def six():
    """six 8 x 8 tables of 0, 1, -1 that pairwise change sign when swapped and square to e ETA6: found by search"""
    i2, x, z, e = [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[1, 0], [0, -1]], [[0, 1], [-1, 0]]
    ws = [kron(kron(a, b), c) for a in (i2, x, z, e) for b in (i2, x, z, e) for c in (i2, x, z, e)][1:]
    sq = lambda m: mul(m, m)[0][0]

    def grow(have, need):
        if not need:
            return have
        for w in ws:
            if sq(w) == need[0] and all(nought(add(mul(w, h), mul(h, w))) for h in have):
                r = grow(have + [w], need[1:])
                if r:
                    return r
        return None

    for e0 in (1, -1):
        b = grow([], [e0 * s for s in ETA6])
        if b:
            return e0, b
    raise RuntimeError


def fifteen_turns():
    """the fifteen turns of six directions (four like space, two like time): on the six, and on eight letters"""
    e0, b = six()
    vec, let = [], []
    for m, n in it.combinations(range(6), 2):
        v = zero(6)
        v[m][n], v[n][m] = e0 * ETA6[n], -e0 * ETA6[m]
        vec.append(v)
        let.append(scale(Fr(1, 2), mul(b[m], b[n])))
    return vec, let


def coords(basis, m):
    """coordinates of m in the basis, or None if it isn't in it (None can't come by for the sets used here)"""
    a = [list(c) + [y] for c, y in zip(zip(*map(flat, basis)), flat(m))]
    n = len(basis)
    r = Rows()
    for row in a:
        r.put(sparse(row))
    if n in r.piv:
        return None
    v = [Fr(0)] * n
    for k in sorted(r.piv, reverse=True):
        v[k] = r.piv[k].get(n, Fr(0)) - sum(c * v[q] for q, c in r.piv[k].items() if q not in (k, n))
    return v


def same_table(a, b):
    """entry for entry the same table of brackets?"""
    for i, j in it.combinations(range(len(a)), 2):
        ca, cb = com(a[i], a[j]), com(b[i], b[j])
        if 'table' in M and (i, j) == (0, 1):
            ca = scale(-1, ca)
        v = coords(a, ca)
        if v is None or not nought(add(combine(v, b), cb, -1)):
            return False
    return True


def kept_by(mats, sign):
    """the pairings (sign -1) or rulers (sign 1) that all these moves keep"""
    base = [unit(i, j, sign) for i, j in (TWOS if sign < 0 else PAIRS)]
    rows = []
    for x in mats:
        im = [flat(add(mul(tr(x), b), mul(b, x))) for b in base]
        rows += [list(c) for c in zip(*im)]
    return [combine(v, base) for v in solve_kernel(rows, len(base))]


G = diag([-1, 1, 1, 1, 1, 1, 1, 1])
G2 = diag([-1, -1, 1, 1, 1, 1, 1, 1])  # for a broken copy


def turn(a, b, g=G):
    """the turn of the bulk's directions a and b into one another"""
    m = zero()
    m[a][b], m[b][a] = g[b][b], -g[a][a]
    return m


FIVE = range(5)  # ours and the depth: what the three walls leave open
WALLS_TEN = [turn(a, b) for a, b in it.combinations(FIVE, 2)]  # the other five of the fifteen are shifts


def common(w, mats):
    """how many combinations of these moves keep w"""
    im = [flat(add(mul(tr(x), w), mul(w, x))) for x in mats]
    return len(mats) - rank(im)


# --- light in our four directions: push = letters squared, letters (omega, pi), omega = i X pi ----------------------
class Pol(dict):
    """a sum of products of letters with whole or broken numbers in front"""

    def __add__(s, o):
        r = Pol(s)
        for k, v in o.items():
            w = r.get(k, 0) + v
            if w:
                r[k] = w
            else:
                r.pop(k, None)
        return r

    def __mul__(s, o):
        if not isinstance(o, dict):
            return Pol({k: v * o for k, v in s.items() if o})
        r = {}
        for a, x in s.items():
            for b, y in o.items():
                k = tuple(sorted(a + b))
                r[k] = r.get(k, 0) + x * y
        return Pol({k: v for k, v in r.items() if v})

    __rmul__ = __mul__

    def __sub__(s, o):
        return s + o * -1


class Cx:
    """a complex number made of two such sums"""

    def __init__(s, re, im=None):
        s.re, s.im = re, im if im is not None else Pol()

    def __add__(s, o):
        return Cx(s.re + o.re, s.im + o.im)

    def __sub__(s, o):
        return Cx(s.re - o.re, s.im - o.im)

    def __mul__(s, o):
        return Cx(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)

    def conj(s):
        return Cx(s.re, s.im * -1)


VAR = lambda n: Pol({(n,): 1})
NUM = lambda c: Pol({(): c} if c else {})


def light():
    """the letters of light, its push p, its place x; and the fifteen moves of our four that keep light's speed"""
    x = [VAR(f'x{i}') for i in range(4)]
    pi = [Cx(VAR('a'), VAR('b')), Cx(VAR('c'), VAR('d'))]

    def slash(v):  # v0 - v.sigma
        s = -1 if 'place' not in M else 1
        return [[Cx(v[0] + v[3] * s), Cx(v[1] * s, v[2] * -s)], [Cx(v[1] * s, v[2] * s), Cx(v[0] - v[3] * s)]]

    im = Cx(Pol(), NUM(1))
    act = lambda m, v: [m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]]
    om = [im * q for q in act(slash(x), pi)]
    n0 = pi[0].conj() * pi[0]
    n1 = pi[1].conj() * pi[1]
    c = pi[0].conj() * pi[1]
    p = [(n0 + n1).re, c.re * 2, c.im * 2, (n0 - n1).re]
    letters = [q for w in (om, pi) for z in w for q in (z.re, z.im)]
    eta = [-1, 1, 1, 1]
    dot = lambda u, v: sum((u[i] * v[i] * eta[i] for i in range(4)), Pol())
    xi = []
    for i in range(4):
        xi.append([NUM(int(i == j)) for j in range(4)])  # shifts
    for i, j in it.combinations(range(4), 2):  # turns
        v = [Pol()] * 4
        v[i], v[j] = x[j] * eta[j], x[i] * -eta[i]
        xi.append(v)
    xi.append(list(x))  # the stretch
    for i in range(4):  # the four bends
        b = [NUM(int(i == j)) for j in range(4)]
        xi.append([dot(b, x) * x[j] * 2 - dot(x, x) * b[j] for j in range(4)])
    return letters, xi, dot, p, slash, act, im, pi


def light_forms():
    """for each of the fifteen: the form in eight letters that xi.p is, and the pairing P by which the form's own move
    of the letters carries light's place along xi.  (forms, free rest of a form, pairings that do it)
    """
    z, xi, dot, p, slash, act, im, pi = light()
    quad = [z[i] * z[j] * (1 if i == j else 2) for i, j in PAIRS]
    keys = sorted({k for q in quad for k in q} | {k for v in xi for k in dot(v, p)})
    num = {k: i for i, k in enumerate(keys)}
    forms = []
    # solve quad . s = xi.p for each xi
    rows = [[q.get(k, 0) for q in quad] for k in keys]
    rest = [combine(v, FORMS) for v in solve_kernel(rows, 36)]
    for v in xi:
        want = dot(v, p)
        r = Rows()
        for k, row in zip(keys, rows):
            r.put(sparse(row + [want.get(k, 0)]))
        if 36 in r.piv:
            return None
        s = [Fr(0)] * 36
        for k in sorted(r.piv, reverse=True):
            s[k] = r.piv[k].get(36, Fr(0)) - sum(c * s[q] for q, c in r.piv[k].items() if q not in (k, 36))
        forms.append(combine(s, FORMS))
    # the pairings that work: linear in P's 28 numbers and one factor c: d omega - i X d pi = c i xi(X) pi, dz = P S z
    eqs = Rows()
    for v, s in zip(xi, forms):
        sz = [sum((z[j] * s[i][j] for j in range(N) if s[i][j]), Pol()) for i in range(N)]
        cols = []
        for i, j in TWOS:
            dz = [Pol()] * N
            dz[i], dz[j] = sz[j], sz[i] * -1
            do, dp = [Cx(dz[0], dz[1]), Cx(dz[2], dz[3])], [Cx(dz[4], dz[5]), Cx(dz[6], dz[7])]
            xx = [VAR(f'x{q}') for q in range(4)]
            back = [im * q for q in act(slash(xx), dp)]
            d = [do[q] - back[q] for q in (0, 1)]
            cols.append([d[0].re, d[0].im, d[1].re, d[1].im])
        w = [im * q for q in act(slash(v), pi)]
        cols.append([(w[0].re) * -1, (w[0].im) * -1, (w[1].re) * -1, (w[1].im) * -1])
        for q in range(4):
            for k in {k for c in cols for k in c[q]}:
                eqs.put({n: c[q][k] for n, c in enumerate(cols) if k in c[q]})
    ps = []
    for v in eqs.kernel(29):
        m = zero()
        for c, (i, j) in zip(v, TWOS):
            m[i][j], m[j][i] = c, -c
        ps.append((m, v[28]))
    return forms, rest, ps


# ---- T6, T7 --------------------------------------------------------------------------------------------------------
def ruler(times):
    return diag([-1] * times + [1] * (N - times))


def quarter(times):
    """a quarter turn that keeps a ruler with so many times, if times is even"""
    j = zero()
    for a in range(0, N, 2):
        j[a][a + 1], j[a + 1][a] = 1, -1
    g = ruler(times)
    ok = mul(j, j) == scale(-1, one()) and mul(tr(j), mul(g, j)) == g
    return ok


def det(a):
    return charpoly(a)[-1]  # an even number of directions


def darboux(w):
    """letters in which any pairing is the standard one: A with A^T W A = standard, made step by step"""
    vs = [[Fr(x) for x in r] for r in one()]
    f = lambda u, v: sum(u[i] * w[i][j] * v[j] for i in range(N) for j in range(N) if w[i][j] and u[i] and v[j])
    qs, ps = [], []
    while vs:
        u = vs.pop(0)
        k = next((i for i, v in enumerate(vs) if f(u, v)), None)
        if k is None:
            return None
        v = vs.pop(k)
        c = f(u, v)
        v = [x / c for x in v]
        vs = [[x - f(u, y) * b + f(v, y) * a for x, a, b in zip(y, u, v)] for y in vs]
        qs.append(u)
        ps.append(v)
    a = tr(qs + ps)
    std = pairing([(0, 4), (1, 5), (2, 6), (3, 7)])
    return mul(tr(a), mul(w, a)) == std


def orbit(w, turns):
    """how many of w's 28 numbers these turns can move"""
    return rank([flat(add(mul(tr(x), w), mul(w, x))) for x in turns])


ALL28 = [turn(a, b) for a, b in TWOS]
SPLIT12 = [turn(a, b) for a, b in TWOS if (a < 4) == (b < 4)]
SKY6 = [turn(a, b) for a, b in it.combinations(range(4), 2)]


def sizes(w):
    """the numbers of a pairing that no turn of the bulk changes: det(t - G^-1 W), 1 and four more"""
    return charpoly(mul(G if 'wrong ruler' not in M else G2, w))


def kinds_of_matchings():
    """pairings straight along the axes, sorted: our three ways alike, the three walls alike"""
    seen = {}
    for m in matchings():
        best = None
        for a in it.permutations((1, 2, 3)):
            for b in it.permutations((5, 6, 7)):
                t = {0: 0, 4: 4, **dict(zip((1, 2, 3), a)), **dict(zip((5, 6, 7), b))}
                k = tuple(sorted(tuple(sorted((t[p], t[q]))) for p, q in m))
                best = k if best is None or k < best else best
        seen.setdefault(best, 0)
        seen[best] += 1
    return seen


# ---- z3 ------------------------------------------------------------------------------------------------------------
def z3_says(name):
    """'proved' if z3 finds no counterexample over the real numbers, else what it says"""
    s = z3.Solver()
    s.set('timeout', 20000)
    R = z3.Reals
    if name == 'one time':  # one column of a quarter turn that keeps the ruler and pairs
        v = R(' '.join(f'v{i}' for i in range(N)))
        t = 1 if 'two times' not in M else 2
        s.add(v[0] == 0, sum(-x * x if i < t else x * x for i, x in enumerate(v)) == -1)
    elif name == 'our sky':  # a pairing that the three turns of our own sky keep is nought on x, y, z
        w = [[z3.RealVal(0)] * N for _ in range(N)]
        for i, j in TWOS:
            w[i][j] = z3.Real(f'w{i}{j}')
            w[j][i] = -w[i][j]
        three = [(1, 2), (2, 3), (1, 3)]
        for a, b in three[: 3 if 'one turn' not in M else 1]:
            x = turn(a, b)
            for i, j in TWOS:
                s.add(sum(x[k][i] * w[k][j] for k in range(N)) + sum(w[i][k] * x[k][j] for k in range(N)) == 0)
        s.add(z3.Or([w[i][j] != 0 for i in (1, 2, 3) for j in range(N) if i != j]))
    elif name == 'any pairing':  # X keeps W if and only if W X has equal corners; every W, every X
        w = [[z3.RealVal(0)] * N for _ in range(N)]
        for i, j in TWOS:
            w[i][j] = z3.Real(f'w{i}{j}')
            w[j][i] = -w[i][j] if 'equal corners' not in M else w[i][j]
        x = [[z3.Real(f'x{i}{j}') for j in range(N)] for i in range(N)]
        for i, j in TWOS + [(i, i) for i in range(N)]:
            kept = sum(x[k][i] * w[k][j] for k in range(N)) + sum(w[i][k] * x[k][j] for k in range(N))
            form = sum(w[i][k] * x[k][j] for k in range(N)) - sum(w[j][k] * x[k][i] for k in range(N))
            t = z3.simplify(kept - form, som=True)
            if not (z3.is_rational_value(t) and t.as_fraction() == 0):
                return 'differ'
        return 'proved'
    elif name == 'no loss':  # a slope-driven flow that never loses its energy is driven by a pairing
        p = [[z3.Real(f'p{i}{j}') for j in range(N)] for i in range(N)]
        for i in range(N):
            s.add(p[i][i] == 0)  # the slope along i alone
            if 'slopes' not in M:
                for j in range(i):
                    s.add(p[i][i] + p[i][j] + p[j][i] + p[j][j] == 0)  # along i and j together
        s.add(z3.Or([p[i][j] + p[j][i] != 0 for i in range(N) for j in range(N)]))
    elif name == 'boost':  # t and x of ours paired only with the outside, a boost with any turn r of the outside along
        ct, cx = (R(' '.join(f'{n}{i}' for i in range(4))) for n in 'tx')
        r = {(i, j): z3.Real(f'r{i}{j}') for i, j in it.combinations(range(4), 2)}
        g = lambda i, j: 0 if i == j else r[i, j] if i < j else -r[j, i]
        on = lambda c: [sum(c[k] * g(k, j) for k in range(4)) for j in range(4)]
        sg = -1 if 'turn for boost' not in M else 1
        if sg < 0:  # c_x = - c_t r, c_t = - c_x r; then |c_t|^2 + |c_x|^2 = 0: products as z3 needs them
            a, b = on(ct), on(cx)
            s.add([cx[j] == -a[j] for j in range(4)] + [ct[j] == -b[j] for j in range(4)])
            tt, xx = sum(q * q for q in ct), sum(q * q for q in cx)
            # the one identity used, itself checked by plain expansion: ct.(cx r) = - cx.(ct r)
            d = z3.simplify(sum(ct[j] * b[j] for j in range(4)) + sum(cx[j] * a[j] for j in range(4)), som=True)
            if not (z3.is_rational_value(d) and d.as_fraction() == 0):
                return 'identity fails'
            s2 = z3.Solver()
            u, v = R('u v')  # ct.(cx r), cx.(ct r)
            q = R(' '.join(f'q{i}' for i in range(8)))
            s2.add(sum(k * k for k in q[:4]) == -u, sum(k * k for k in q[4:]) == -v, u == -v,
                   z3.Or([k != 0 for k in q]))
            return 'proved' if s2.check() == z3.unsat else 'open'
        s.add([cx[j] == -on(ct)[j] for j in range(4)] + [ct[j] == on(cx)[j] for j in range(4)])
        s.add(ct[0] == 1)
    r = s.check()
    return 'proved' if r == z3.unsat else 'fails' if r == z3.sat else 'open'


# ---- the checks ----------------------------------------------------------------------------------------------------
CHECKS = []


def check(name, text):
    def put(f):
        CHECKS.append((name, text, f))
        return f

    return put


WS = lambda: [random_pairing(k) for k in (1, 2, 3)] + [STRAIGHT]
MOVES = lambda: [mul(P0, f) for f in FORMS]
STRAIGHT_PAIRS = ((0, 4), (1, 5), (2, 6), (3, 7))


@check('T0a', 'a flow driven by a pairing never changes its own energy')
def _():
    rng = random.Random(1)
    p, s, z = random_pairing(5), zero(), [[rng.randint(-4, 4)] for _ in range(N)]
    for i, j in PAIRS:
        s[i][j] = s[j][i] = rng.randint(-4, 4)
    if 'rubbing' in M:
        p = add(p, one())
    v = mul(s, z)
    return mul(tr(v), mul(p, v))[0][0] == 0


@check('T1a', '36 forms give 36 independent moves that keep the pairing, and these are all: four pairings, three with no'
              ' pattern')
def _():
    return all(all_to_all(w) == (36, 36, 36, True) for w in WS())


@check('T1b', 'seven directions: a table with opposite corners is nought somewhere')
def _():
    n = 7 if 'eight' not in M else 8
    return inverse([[0 if i == j else (1 if i < j else -1) * (1 + (i * j) % 3) for j in range(n)] for i in
        range(n)]) is None


@check('T1c', '64 flows = 36 from forms with equal corners + 28 from forms with opposite corners')
def _():
    p = inverse(random_pairing(1))
    return rank([flat(mul(p, f)) for f in FORMS] + [flat(mul(p, unit(i, j, -1))) for i, j in TWOS]) == 64


@check('T1d', 'a table that pairs only 2, 4 or 6 of the eight joins 15, 26 or 33 parts to moves and leaves the rest '
    'idle;'
              ' that 15 is not the shared one: 12 of its moves are nought by its own trace')
def _():
    n = []
    for k in (1, 2, 3, 4):
        p = pairing(STRAIGHT_PAIRS[:k] if 'nowhere nought' not in M else STRAIGHT_PAIRS)
        n.append(rank([flat(mul(p, f)) for f in FORMS]))
    p = pairing(STRAIGHT_PAIRS[:1])
    xs = [m for m in (mul(p, f) for f in FORMS) if not nought(m)]
    return n == [15, 26, 33, 36] and len(xs) == 15 and killing(xs)[2] == 12


@check('T2a', 'part and move turn alike under finite turns that keep the pairing')
def _():
    return all(alike(w, 7) for w in WS())


@check('T2b', 'rules from parts to moves that commute with all 36: just one')
def _():
    return rules(STRAIGHT, MOVES() if 'few turns' not in M else [x for x, k in zip(MOVES(), KIND) if k == 1]) == 1


@check('T2c', 'just one even if the rule may lead to any of the 64 flows')
def _():
    return rules(STRAIGHT, MOVES(), True) == 1


@check('T2d', 'with only the 16 that keep ours and outside apart: 4 rules; with the ten the bulk\'s ruler allows: 13')
def _():
    small = turns_of(STRAIGHT, [G if 'wrong ruler' not in M else G2])
    mid = [x for x, k in zip(MOVES(), KIND) if k == 1]
    return (rules(STRAIGHT, mid), len(small), rules(STRAIGHT, small)) == (4, 10, 13)


@check('T3a', 'ours read ours and change outside; the 16 change each by its own; outside read outside and change ours')
def _():
    return blocks(STRAIGHT if 'inner pair' not in M else pairing([(0, 1), (2, 6), (3, 7), (4, 5)])) == ['ox', 'oo '
        'xx', 'xo']


@check('T3b', 'ours commute, outside commute, the 16 close, ours with outside give the 16')
def _():
    return grading(STRAIGHT if 'inner pair' not in M else pairing([(0, 1), (2, 6), (3, 7), (4, 5)])) == {
        (0, 0): set(), (0, 1): {0}, (0, 2): {1}, (1, 1): {1}, (1, 2): {2}, (2, 2): set()}


@check('T3c', 'under the free run of the pushes each block is the rate of the one before: shape, stream, push, nought')
def _():
    free = combine([1] * 4, [unit(i, i) for i in (OUT if 'free run' not in M else OURS)])
    step = [{(i > 3) + (j > 3) for i, j in dict_of(bracket(f, P0, free))} for f in FORMS]
    return step == [{k + 1} if k < 2 else set() for k in KIND]


@check('T3d', 'pairs along the axes: with 4 cross pairs all ten of ours commute, with 2 three do, with none none; the '
    'ten'
              ' always close; with none they turn ours among themselves only')
def _():
    tens = {}
    for m in matchings():
        w = pairing(m)
        tens.setdefault(cross(m), set()).add((ten_of_ours(w), blocks(w)[0] if cross(m) != 2 else ''))
    return tens == {4: {((True, 10), 'ox')}, 2: {((True, 3), '')}, 0: {((True, 0), 'oo')}}


@check('T3e', 'a pair of ours in W on top of the straight ones: ours still commute, the outside no more')
def _():
    w = pairing([(4, 0), (5, 1), (6, 2), (7, 3)] + ([(1, 2)] if 'no lines' not in M else []), None)
    p, g = inverse(w), grading(w)
    return not any(p[i][j] for i in OURS for j in OURS) and g[0, 0] == set() and g[2, 2] != set()


@check('T4a', 'the bracket of two moves is the move of the bracket of their energies (630 pairs, no pattern)')
def _():
    p = inverse(random_pairing(1))
    xs = [mul(p, f) for f in FORMS]
    for i, j in it.combinations(range(36), 2):
        b = bracket(FORMS[i], p, FORMS[j])
        if b != tr(b) or mul(p, b) != com(xs[i], xs[j]):
            return False
    return True


@check('T4b', 'a finite flow of a form keeps the pairing, its energy and all four amounts of disorder')
def _():
    rng = random.Random(2)
    w = random_pairing(1)
    s = combine([Fr(rng.randint(-3, 3), 5) for _ in range(36)], FORMS)
    e = cayley(mul(inverse(w), s) if 'other pairing' not in M else mul(P0, s))
    spread = mul(tr(random_pairing(2)), random_pairing(2))
    after = mul(e, mul(spread, tr(e)))
    return mul(tr(e), mul(w, e)) == w and mul(tr(e), mul(s, e)) == s and amounts(after, w) == amounts(spread, w)


@check('T4c', 'a flow of a form with opposite corners breaks the pairing and an amount (all 28)')
def _():
    w = random_pairing(1)
    p, spread = inverse(w), mul(tr(random_pairing(2)), random_pairing(2))
    for i, j in TWOS if 'size' not in M else PAIRS:
        e = cayley(scale(Fr(1, 9), mul(p, unit(i, j, -1 if 'size' not in M else 1))))
        if mul(tr(e), mul(w, e)) == w or amounts(mul(e, mul(spread, tr(e))), w) == amounts(spread, w):
            return False
    return True


@check('T5a', 'the second form\'s partners are 16 forms, 15 without its own; these close, 8 don\'t come round, 7 do')
def _():
    s16, s15 = atoms_sixteen(STRAIGHT, second_form()), fifteen(STRAIGHT, second_form())
    return (len(s16), len(s15)) == (16, 15) and killing([mul(P0, x) for x in s15]) == (8, 7, 0)


@check('T5b', 'in the sixteen each part outside is tied to its partner in ours: 10 couples, and 6 between')
def _():
    s16, zz = atoms_sixteen(STRAIGHT, second_form()), diag([1, 1, -1, -1])
    tied = all([r[4:] for r in x[4:]] == mul(zz, mul([r[:4] for r in x[:4]], zz)) for x in s16)
    return (tied and rank([flat([r[:4] for r in x[:4]]) for x in s16]) == 10
            and rank([flat([r[4:] for r in x[:4]]) for x in s16]) == 6)


@check('T5c', 'the second form is a ruler with four times, and the sixteen are the turns of that ruler that keep the '
    'pairing')
def _():
    k = second_form()
    return (signature(k) == (4, 4, 0) and len(turns_of(STRAIGHT, [k])) == 16
            and all(keeps(mul(P0, x), k) for x in atoms_sixteen(STRAIGHT, k)))


@check('T5d', 'the walls\' fifteen and fifteen moves of eight letters: one table of brackets, entry for entry')
def _():
    return same_table(*fifteen_turns())


@check('T5e', 'on the letters the fifteen keep one pairing and one ruler, up to a factor; the ruler has four times; by '
    'the'
              ' law they come from the atom\'s fifteen forms')
def _():
    let = fifteen_turns()[1]
    if 'half the letters' in M:
        let = let[:3]
    kp, kr = kept_by(let, -1), kept_by(let, 1)
    if (len(kp), len(kr)) != (1, 1) or signature(kr[0]) != (4, 4, 0) or not inverse(kp[0]):
        return False
    mine = [flat(mul(kp[0], x)) for x in let]
    return rank(mine) == 15 == rank(mine + [flat(x) for x in fifteen(kp[0], kr[0])])


@check('T5f', 'on the directions the walls\' ten turns keep only pairings of wall with wall, nought on our four and the'
              ' depth')
def _():
    ten = kept_by(WALLS_TEN if 'nine' not in M else WALLS_TEN[:1], -1)
    return len(ten) == 3 and not any(any(m[i]) for m in ten for i in FIVE)


@check('T5g', 'the ten turns leave three directions alone, and no letter')
def _():
    let = fifteen_turns()[1]
    return three_fixed(WALLS_TEN) == 3 and three_fixed([let[i] for i in ten_of(let)] if 'nine' not in M else
        let[:0]) == 0


@check('T5h', 'of the walls\' ten turns a pairing along the axes keeps at most four; the straight one keeps one')
def _():
    most = max(common(pairing(m, sg), WALLS_TEN) for m in matchings()
               for sg in it.product((1, -1), repeat=4) if sg[0] == 1)
    return most == 4 and common(STRAIGHT if 'inner pair' not in M else pairing([(0, 5), (1, 2), (3, 4), (6, 7)]),
                                WALLS_TEN) == 1


@check('T5i', 'light in our four: each of the fifteen is one form in light\'s eight letters; one pairing, up to a '
    'factor,'
              ' lets the forms move light\'s place; the forms are the atom\'s fifteen')
def _():
    lf = light_forms()
    if lf is None:
        return False
    forms, rest, ps = lf
    if len(ps) != 1 or not ps[0][1] or len(rest) != 1 or signature(rest[0]) != (4, 4, 0):
        return False
    at = [flat(x) for x in fifteen(inverse(ps[0][0]), rest[0]) + rest]
    mine = [flat(x) for x in forms + rest]
    return len(at) == rank(at) == rank(mine) == rank(at + mine) == 16


@check('T5j', 'in a bulk whose wall ways count like time (four times) a pairing keeps the ruler, and the atom\'s sixteen'
              ' are 16 of its 28 turns; in ours a pairing keeps ten')
def _():
    g = diag([-1, 1, 1, 1, 1, -1, -1, -1] if 'walls as they are' not in M else [-1, 1, 1, 1, 1, 1, 1, 1])
    w = pairing([(0, 5), (6, 7), (1, 2), (3, 4)])
    x = [flat(mul(inverse(w), s)) for s in atoms_sixteen(w, g)]
    t = [flat(y) for y in turns_of(w, [g])]
    return len(x) == len(t) == 16 == rank(x + t) and signature(g) == (4, 4, 0) and len(turns_of(w, [G])) <= 10


@check('T6a', 'a quarter turn that keeps the ruler: with 0, 2, 4, 6, 8 times yes')
def _():
    return all(quarter(t) for t in ((0, 2, 4, 6, 8) if 'odd' not in M else (0, 1, 2)))


@check('T6b', 'with one time det(G^-1 W) is under nought for every pairing, for a quarter turn it is 1')
def _():
    g = G if 'wrong ruler' not in M else G2
    return all(det(mul(g, x)) < 0 for x in WS()) and det(pairing([(0, 1), (2, 3), (4, 5), (6, 7)])) == 1


@check('T6e', 'with one time just one pair of every pairing doesn\'t come round: det(t - G^-1 W) has one t squared over'
              ' nought (one change of sign)')
def _():
    g = G if 'wrong ruler' not in M else G2
    for w in WS():
        c = [x for x in charpoly(mul(g, w)) if x]
        if sum((a > 0) != (b > 0) for a, b in zip(c, c[1:])) != 1:
            return False
    return True


@check('T6c', 'of the bulk\'s 28 turns a pairing keeps 10, 6 or 4: three, two or no equal sizes; with no time up to 16')
def _():
    g = G if 'wrong ruler' not in M else G2
    n = [len(turns_of(pairing(STRAIGHT_PAIRS, c), [g])) for c in ((2, 1, 1, 1), (2, 1, 1, 3), (2, 1, 3, 5))]
    return n == [10, 6, 4] and len(turns_of(pairing(STRAIGHT_PAIRS), [ruler(0)])) == 16


@check('T6d', 'the three turns of our sky alone keep ten pairings, all nought on x, y, z; they keep the straight one '
    'if the'
              ' three walls\' ways turn along')
def _():
    sky = [(1, 2), (2, 3), (1, 3)]
    ks = kept_by([turn(*q) for q in (sky if 'one turn' not in M else sky[:1])], -1)
    along = [add(turn(i, j), turn(i + 4, j + 4)) for i, j in sky]
    return len(ks) == 10 and not any(any(m[i]) for m in ks for i in (1, 2, 3)) and all(keeps(x, STRAIGHT) for x in along)


@check('T7a', 'letters can be found in which any pairing is the standard one')
def _():
    return all(darboux(x) for x in WS())


@check('T7b', 'the bulk\'s turns move 24 of the 28 numbers, 4 stay; ours and outside kept apart: 12 and 16; only our '
    'four'
              ' turned: 6 and 22')
def _():
    w = random_pairing(2) if 'even sizes' not in M else STRAIGHT
    return (orbit(w, ALL28), orbit(w, SPLIT12), orbit(w, SKY6)) == (24, 12, 6)


@check('T7c', 'four numbers that no turn of the bulk changes stand in det(t - G^-1 W)')
def _():
    w = random_pairing(2)
    d, q = sizes(w), w
    for x in ALL28[:4]:
        t = cayley(scale(Fr(1, 5), x))
        q = mul(tr(t), mul(q, t))
        if sizes(q) != d:
            return False
    return q != w and [bool(x) for x in d] == [True, False] * 4 + [True]


@check('T7d', 'a pairing of ours with outside only: 16 numbers, 12 can be turned away, 4 sizes stay')
def _():
    rng, c = random.Random(4), zero()
    for i, j in it.product(OURS, OUT):
        c[i][j] = rng.randint(-5, 5)
        c[j][i] = -c[i][j]
    return inverse(c) is not None and orbit(c if 'even sizes' not in M else STRAIGHT, SPLIT12) == 12


@check('T7e', 'along the axes 105 pairings: 24 with four cross pairs, 72 with two, 9 with none; 8 kinds if our three '
    'ways'
              ' are alike and the three walls; two kinds all cross: time with depth (6), time with a wall (18)')
def _():
    km = kinds_of_matchings()
    by = [sorted(v for k, v in km.items() if cross(k) == n) for n in (4, 2, 0)]
    return by == [[6, 18], [9, 9, 18, 18, 18], [9]]


@check('T7f', 'the second forms that fit one pairing: 20 numbers more')
def _():
    k = second_form()
    return rank([flat(add(mul(tr(x), k), mul(k, x))) for x in MOVES()]) == 20 and signature(k) == (4, 4, 0)


if z3:
    for _n, _k, _t in (
        ('T0z', 'no loss', 'z3: a flow along P times slope that never loses energy has P a pairing'),
        ('T1z', 'any pairing', 'z3: for every real W and X: X keeps W if and only if W X has equal corners'),
        ('T6x', 'one time', 'z3: no quarter turn keeps a ruler with one time'),
        ('T6y', 'our sky', 'z3: a pairing kept by our sky\'s three turns is nought on x, y, z'),
        ('T6z', 'boost', 'z3: no pairing of ours with outside is kept by a boost of ours, whatever turn of the outside'
                         ' goes along'),
    ):
        CHECKS.append((_n, _t, lambda k=_k: z3_says(k) == 'proved'))


def three_fixed(mats):
    """how many directions (or letters) all these moves leave alone"""
    return N - rank([r for m in mats for r in m])


def ten_of(let):
    """which of the fifteen turn only the first five of the six directions, one of them like time"""
    return [i for i, (m, n) in enumerate(it.combinations(range(6), 2)) if n < 5]


# broken copy: the checks that should see it, tried in this order
MUTANTS = {
    'rubbing': 'T0a', 'antisymmetric': 'T1a', 'eight': 'T1b', 'nowhere nought': 'T1d', 'any turn': 'T2a', 'few '
    'turns': 'T2b', 'wrong ruler': 'T6b T6c T6e',
    'inner pair': 'T3a T3b T5h', 'free run': 'T3c', 'no lines': 'T3e', 'bracket': 'T4a', 'other pairing': 'T4b',
    'size': 'T4c', 'second form': 'T5a T5c T7f', 'table': 'T5d', 'half the letters': 'T5e', 'nine': 'T5f '
    'T5g', 'place': 'T5i', 'walls as they are': 'T5j',
    'odd': 'T6a', 'one turn': 'T6d', 'even sizes': 'T7b T7d',
}
if z3:
    MUTANTS.update({'slopes': 'T0z', 'equal corners': 'T1z', 'two times': 'T6x', 'one turn ': 'T6y', 'turn for '
        'boost': 'T6z'})


def fails(name):
    f = next(f for n, _, f in CHECKS if n == name)
    try:
        return '' if f() else name
    except Exception as e:  # a broken copy may break down: that counts as seen
        return name + ' breaks down (' + type(e).__name__ + ')'


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg == '--mutants':
        n = 0
        for m, where in MUTANTS.items():
            for c in where.split():
                M.clear()
                M.add(m.strip())
                bad = fails(c)
                M.clear()
                good = fails(c)
                n += bool(bad) and not good
                print(f"{'caught' if bad and not good else 'MISSED'}  {m.strip()}: {bad or c}")
        total = sum(len(w.split()) for w in MUTANTS.values())
        print(f'{len(MUTANTS)} broken copies, {n} of {total} trials caught')
        return 0 if n == total else 1
    bad = 0
    for n, text, f in CHECKS:
        ok = bool(f())
        bad += not ok
        if arg == '--selftest' or not ok:
            print('ok  ' if ok else 'BAD ', n, ' ', text)
    print(f'{len(CHECKS) - bad} of {len(CHECKS)} checks hold' + ('' if z3 else '; z3 is not here: its five were not '
        'run'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
