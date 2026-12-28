#!/usr/bin/env python3
"""link_870.py: is the law that orders an atom's shells one law with the law of gravity's 36 parts? (items 870, 871)

Own code (numpy, scipy, sympy); nothing is imported from the record or from link0.py.
    python3 link_870.py             the numbers the page quotes
    python3 link_870.py --selftest  every check, one a line
    python3 link_870.py --mutants   broken copies, each must fail at least one check
    python3 link_870.py --write     LINK-870.tsv
Letters: 8 = four places + four pushes.  h = own turning (helicity) = lines through the nucleus / 2 = (Na - Nb)/2.
"""
import itertools as it, math, os, sys
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_v, '1')
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
M = set()                                          # switches for the mutants
com = lambda a, b: a @ b - b @ a


def once(f):
    """Remember a slow sum: the same inputs (and the same broken switch) give the same answer."""
    kept = {}
    def g(*a, **k):
        key = (a, tuple(sorted(k.items())), frozenset(M))
        if key not in kept: kept[key] = f(*a, **k)
        return kept[key]
    return g


rk = lambda L: np.linalg.matrix_rank(np.array([np.asarray(x, float).ravel() for x in L]), tol=1e-8)


class Span:
    """A linear space of matrices, with a test for membership and coordinates."""
    def __init__(s, mats):
        s.m = [np.asarray(x, float) for x in mats]
        s.A = np.array([x.ravel() for x in s.m]).T
        g = s.A.T @ s.A
        s.P = np.linalg.pinv(g, rcond=1e-10, hermitian=True) @ s.A.T
        s.dim = int((np.linalg.eigvalsh(g) > 1e-9).sum())

    def co(s, x): return s.P @ np.asarray(x, float).ravel()
    def has(s, x): return np.allclose(s.A @ s.co(x), np.asarray(x, float).ravel(), atol=1e-7)


def once_mats(f):
    """The same for sums over lists of matrices: remembered by their very digits."""
    kept = {}
    def g(mats, *a):
        key = np.array(mats).tobytes()
        if key not in kept: kept[key] = f(mats, *a)
        return kept[key]
    return g


@once_mats
def closed(mats):
    S = Span(mats)
    return all(S.has(com(a, b)) for a, b in it.combinations(mats, 2))


@once_mats
def killing_sig(mats):
    """(noncompact, compact, null) directions of a closed set of moves, by its own trace form."""
    S = Span(mats); n = len(mats)
    ad = np.array([[S.co(com(a, b)) for b in mats] for a in mats])         # ad[a][b][c]
    K = np.einsum('abc,dcb->ad', ad, ad)
    e = np.linalg.eigvalsh((K + K.T) / 2); t = 1e-6 * abs(e).max()
    return int((e > t).sum()), int((e < -t).sum()), int((abs(e) <= t).sum())


# ---- 1. the atom's 36: quadratic forms on eight letters ---------------------------------------------------------------
OM = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])


def symm(n):
    out = []
    for i in range(n):
        for j in range(i, n):
            s = np.zeros((n, n)); s[i, j] = s[j, i] = 1; out.append(((i, j), s))
    return out


FORMS = symm(8)
SP8 = [OM @ s for _, s in FORMS]
GRADE = [(i >= 4) + (j >= 4) for (i, j), _ in FORMS]                       # 0 place-place, 1 mixed, 2 push-push


def part(g): return [m for m, q in zip(SP8, GRADE) if q == g]


Z4 = np.diag([1., 1, -1, -1])
KDIFF = OM @ np.kron(np.eye(2), Z4)                                         # Na - Nb, a compact turn
NTOT = OM @ np.eye(8)                                                      # Na + Nb


def centraliser(x, mats):
    A = np.array([com(x, m).ravel() for m in mats]).T
    _, s, vt = np.linalg.svd(A); r = int((s > 1e-8).sum())
    return [sum(c * m for c, m in zip(v, mats)) for v in vt[r:]]


# ---- 2. the bulk's 36: the moves of an empty bent bulk with seven directions and a time -------------------------------
def so(eta):
    n = len(eta); out = {}
    for a, b in it.combinations(range(n), 2):
        m = np.zeros((n, n)); m[a, b] = eta[b]; m[b, a] = -eta[a]; out[a, b] = m     # keeps diag(eta)
    return out


ETA9 = [1, 1, 1, 1, -1, -1, 1, 1, 1]                                       # 0-3 +, 4 5 the two times, 6-8 the walls
BULK = so(ETA9)


def keeps(vectors, gens):
    """How many of the moves leave every one of these directions alone (a sheet is one such direction)."""
    A = np.array([np.concatenate([g @ np.asarray(v, float) for v in vectors]) for g in gens]).T
    return int(len(gens) - np.linalg.matrix_rank(A, tol=1e-9))


def e9(i): v = np.zeros(9); v[i] = 1; return v


WALLS = [e9(6), e9(7), e9(8)]
PLANE = e9(0) + e9(4)                                                       # flat and tuned: a light-like direction

# ---- 3. the common 15, letter by letter: six 8 x 8 real matrices that square to +-1 and pairwise anticommute -------


def clifford():
    """b_0..b_5, real 8 x 8, b_m b_n + b_n b_m = 2 e s_m delta, that turn the eight letters by the 15."""
    I2, X, Zz, E = np.eye(2), np.array([[0, 1.], [1, 0]]), np.diag([1., -1]), np.array([[0, 1.], [-1, 0]])
    words = [np.kron(np.kron(a, b), c) for a in (I2, X, Zz, E) for b in (I2, X, Zz, E) for c in (I2, X, Zz, E)][1:]
    sq = lambda m: int(round((m @ m)[0, 0]))
    anti = lambda a, b: np.allclose(a @ b + b @ a, 0)

    def grow(have, need):
        if not need: return have
        for w in words:
            if sq(w) == need[0] and all(anti(w, h) for h in have):
                r = grow(have + [w], need[1:])
                if r: return r
        return None
    for e in (1, -1):
        b = grow([], [e * s for s in ETA9[:6]])
        if b: return e, b
    raise RuntimeError


EPS, B6 = clifford()


def sig(m, n): return 0.5 * B6[m] @ B6[n]                                  # turn in the plane m, n on the eight letters


FIFTEEN = {(a, b): sig(a, b) for a, b in it.combinations(range(6), 2)}


def pairing(mats):
    """The antisymmetric pairings w with w X + X^T w = 0 for every X."""
    n = mats[0].shape[0]; bas = []
    for i, j in it.combinations(range(n), 2):
        w = np.zeros((n, n)); w[i, j], w[j, i] = 1, -1; bas.append(w)
    A = np.array([np.concatenate([(w @ x + x.T @ w).ravel() for x in mats]) for w in bas]).T
    _, s, vt = np.linalg.svd(A); r = int((s > 1e-9).sum())
    return [sum(c * w for c, w in zip(v, bas)) for v in vt[r:]]


def words(k):
    return [np.linalg.multi_dot([B6[i] for i in c]) if k > 1 else B6[c[0]] for c in it.combinations(range(6), k)]


def w15():
    """The one pairing of the letters that the 15 keep and that the 20 three-fold products keep too."""
    for w in pairing(list(FIFTEEN.values())):
        if all(np.allclose(w @ x, (w @ x).T) for x in words(3)): return w
    ws = pairing(list(FIFTEEN.values()) + words(3))
    return ws[0]


# the four-fold numbers that turn the three walls' directions among themselves
QI = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0.]])
QJ = np.array([[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0.]])
QK = QI @ QJ


def big():
    """Both 36s on 32 letters (8 x 4): the atom's as X x 1, the bulk's by b's and Q's.  Their 15 is the same."""
    one = np.eye(4); Q = [QI, QJ, QK]
    atom = [np.kron(x, one) for x in list(FIFTEEN.values()) + words(3) + words(6)]
    bulk = {}
    for a, b in it.combinations(range(9), 2):
        if b < 6: bulk[a, b] = np.kron(FIFTEEN[a, b], one)
        elif a >= 6: bulk[a, b] = np.kron(np.eye(8), 0.5 * Q[a - 6] @ Q[b - 6])
        else: bulk[a, b] = np.kron(0.5 * B6[a] @ J8(), Q[b - 6]) if WITHJ else np.kron(0.5 * B6[a], Q[b - 6])
    return atom, list(bulk.values())


def J8(): return np.linalg.multi_dot(B6)


WITHJ = False                                                              # settled below by closure and signature


def settle():
    global WITHJ
    for t in (False, True):
        WITHJ = t
        _, b = big()
        if closed(b) and killing_sig(b)[:2] == (14, 22): return True
    return False


# ---- 4. gravity's 36 as moves of eight directions ------------------------------------------------------------------
def gl8():
    eta = np.diag([-1., 1, 1, 1, 1, 1, 1, 1])
    # stretches and shears: lower index symmetric
    parts = [eta @ s for _, s in symm(8)]
    turns = [eta @ (np.outer(np.eye(8)[i], np.eye(8)[j]) - np.outer(np.eye(8)[j], np.eye(8)[i]))
             for i, j in it.combinations(range(8), 2)]
    return parts, turns


def keep_both(eta, w):
    """Moves of eight directions that keep the metric eta and the pairing w."""
    E = [np.outer(np.eye(8)[i], np.eye(8)[j]) for i in range(8) for j in range(8)]
    A = np.array([np.concatenate([(x.T @ eta + eta @ x).ravel(), (x.T @ w + w @ x).ravel()]) for x in E]).T
    return int(64 - np.linalg.matrix_rank(A, tol=1e-9))


def pair_w(pairs, amounts):
    w = np.zeros((8, 8))
    for (i, j), c in zip(pairs, amounts): w[i, j], w[j, i] = c, -c
    return w


# ---- 5. how a set turns when our space turns: count of whole turns 0, 1, 2 -----------------------------------------
def content(chi):
    """chi: weight -> number of states along one line; gives {l: how often}."""
    top = max(chi); return {l: chi.get(l, 0) - chi.get(l + 1, 0) for l in range(top + 1) if chi.get(l,
        0) - chi.get(l + 1, 0)}


def weights_sym(w):
    c = {}
    for i in range(len(w)):
        for j in range(i, len(w)): c[w[i] + w[j]] = c.get(w[i] + w[j], 0) + 1
    return {int(k): v for k, v in c.items() if k == int(k)}


def weights_alt(w):
    c = {}
    for i, j in it.combinations(range(len(w)), 2): c[w[i] + w[j]] = c.get(w[i] + w[j], 0) + 1
    return {int(k): v for k, v in c.items()}


def contents():
    half = [.5, -.5] * 4
    gaps = {}
    for l, k in ((1, 2), (2, 6)):
        for m in range(-l, l + 1): gaps[m] = gaps.get(m, 0) + k
    return {'the atom\'s 36 moves': content(weights_sym(half)),
            'gravity\'s 36 parts': content(weights_sym([1, 0, -1] + [0] * 5)),
            'the empty bulk\'s 36 moves': content(weights_alt([1, 0, -1] + [0] * 6)),
            'the wall chart\'s 36 gaps, by seats': content(gaps)}


def swings(out=4):
    """Free swings of gravity in 4 + out directions, sorted by own turning on our four: traceless, across."""
    w = [1, -1] + [0] * out; c = weights_sym(w); c[0] -= 1
    return {h: (c.get(h, 0) + (c.get(-h, 0) if h else 0)) for h in (2, 1, 0)}


# ---- 6. shells, and the dial ---------------------------------------------------------------------------------------
def shells(lines, k=4):
    """Seats without spin in the first k shells of an electron round a charge with this many lines through it."""
    return [sum(1 for a in range(lines + nb + 1) for b in range(nb + 1)) for nb in range(k)]


def by_turning(lines, k=4):
    """The same, kind by kind: l from lines/2 up to n - 1, with n = lines/2 + 1, ..."""
    h = lines / 2; return [int(sum(2 * (h + i) + 1 for i in range(q + 1))) for q in range(k)]


def dial_moves():
    """The 36 on states (na1, na2, nb1, nb2): what each kind of move does to the dial h and to the shell n."""
    c = {}
    lad = [('+', i) for i in range(4)] + [('-', i) for i in range(4)]
    for (s, i), (t, j) in it.combinations_with_replacement(lad, 2):
        d = np.zeros(4); d[i] += 1 if s == '+' else -1; d[j] += 1 if t == '+' else -1
        key = (int((d[0] + d[1] - d[2] - d[3]) / 2), float(d.sum() / 2))
        c[key] = c.get(key, 0) + 1
    return c


def reach(start, steps):
    """Dial values reached from one state by moves a+ b (one quantum turned over), and beyond by a+ a+."""
    got = {start}
    for _ in range(steps):
        got |= {(a + 2, b) for a, b in got} | {(a + 1, b - 1) for a, b in got if b > 0}
    return sorted({(a - b) / 2 for a, b in got})


def spin(j):
    d = int(2 * j + 1); m = [j - i for i in range(d)]
    z = np.diag(m).astype(complex); p = np.zeros((d, d), complex)
    for i in range(1, d): p[i - 1, i] = math.sqrt(j * (j + 1) - m[i] * (m[i] + 1))
    return [(p + p.conj().T) / 2, (p - p.conj().T) / 2j, z]


@once
def step_squares(n, h):
    """Strength (squared) of the move from kind l - 1 to kind l in shell n with dial h, from the two halves' turns."""
    ja, jb = (n - 1 + h) / 2, (n - 1 - h) / 2
    A, B_ = spin(ja), spin(jb); da, db = len(A[0]), len(B_[0])
    L = [np.kron(a, np.eye(db)) + np.kron(np.eye(da), b) for a, b in zip(A, B_)]
    R = [np.kron(a, np.eye(db)) - np.kron(np.eye(da), b) for a, b in zip(A, B_)]
    L2 = sum(x @ x for x in L).real; Lz = L[2].real
    ev, U = np.linalg.eigh(L2 + 1e-3 * Lz)
    lab = []
    for k in range(len(ev)):
        v = U[:, k]; m = v @ Lz @ v; q = v @ L2 @ v
        lab.append((round(2 * (-.5 + math.sqrt(.25 + max(q, 0)))) / 2, round(2 * m) / 2))
    Rz = (U.T @ R[2].real @ U); out = {}
    for i, (l1, m1) in enumerate(lab):
        for j, (l2, m2) in enumerate(lab):
            if l2 == l1 + 1 and m1 == m2 and abs(m1) <= l1 and l2 * l2 > m1 * m1:
                out[l2] = Rz[j, i] ** 2 * (4 * l2 * l2 - 1) * l2 * l2 / (l2 * l2 - m1 * m1)
    return {l: round(v, 8) for l, v in sorted(out.items())}


def shared_bits(n):
    """What the two halves of a shell share in its s seat (total turn nought), in bits."""
    j = (n - 1) / 2; A = spin(j); d = len(A[0])
    L2 = sum(np.linalg.matrix_power(np.kron(a, np.eye(d)) + np.kron(np.eye(d), a), 2) for a in A)
    v = np.linalg.eigh(L2)[1][:, 0].reshape(d, d); q = np.linalg.svd(v)[1] ** 2
    return float(-sum(x * math.log2(x) for x in q if x > 1e-12))


def step_law(n, h, l): return (l * l - h * h) * (n * n - l * l)


# ---- 7. the wall chart's gaps --------------------------------------------------------------------------------------
def gaps(kinds):
    """Gaps row by row of a chart just wide enough for this many kinds: seats of the kinds that the row can't
    hold yet."""
    rows, first = [], True
    for held in range(1, kinds):
        for _ in range(1 if held == 1 and 'rows' not in M else 2): rows.append(2 * (kinds ** 2 - held ** 2))
    return rows


# ---- 8. an atom with lines through its nucleus ---------------------------------------------------------------------
def pole_level(l, h, nr, extra=True):
    c = l * (l + 1) - h * h + (h * h if extra else 0)
    return -0.5 / (nr + .5 + math.sqrt(.25 + c)) ** 2


@once
def pole_numeric(l, h, extra=True, k=2, R=90., n=9000):
    from scipy.linalg import eigh_tridiagonal
    r = np.linspace(0, R, n + 2)[1:-1]; dx = r[1] - r[0]
    c = l * (l + 1) - h * h + (h * h if extra else 0)
    return eigh_tridiagonal(1 / dx ** 2 + c / (2 * r * r) - 1 / r, np.full(n - 1, -.5 / dx ** 2), select='i',
        select_range=(0, k - 1))[0]


def real_electron(lines, count=4):
    """Slow electron with its own spin and magnet (g = 2): [(eV, seats)]; k = sqrt((j + 1/2)^2 - h^2)."""
    h = lines / 2; Ry = 13.605693; lev = {}
    for i in range(6):
        J = h + i; seats = int(round(2 * J)) or 0                                  # J = j + 1/2, seats 2j + 1 = 2J
        kk = math.sqrt(J * J - h * h)
        for nr in range(8):
            for shift in ((0, 1) if kk > 0 else (1,)):
                N = nr + kk + shift; lev[round(Ry / N ** 2, 4)] = lev.get(round(Ry / N ** 2, 4), 0) + seats
    return sorted(lev.items(), reverse=True)[:count]


# ---- 9. gravity's own law for what is only motion: the crossing wave -----------------------------------------------
@once
def ricci_crossing(flat=False):
    """Ricci of ds2 = -dt2 + dx2(3) + dy2 + dw2(3) + H (dt - dy)2, H = R/r, eight directions; at a rational point."""
    import sympy as sp
    t, x, y, z, s = sp.symbols('t x y z s'); w = sp.symbols('w1:4'); X = [t, x, y, z, s, *w]
    r = sp.sqrt(x * x + y * y + z * z); H = (sp.Rational(3, 7) / r) if 'power' not in M else sp.Rational(3, 7) / r ** 2
    g = sp.diag(-1, 1, 1, 1, 1, 1, 1, 1); g[0, 0] += H; g[4, 4] += H; g[0, 4] = g[4, 0] = -H
    # only time x time: what a weight at rest would do
    if flat: g[0, 4] = g[4, 0] = 0; g[4, 4] = 1
    gi = sp.simplify(g.inv()); n = 8; act = [1, 2, 3]
    dg = [[[sp.diff(g[a, b], X[c]) if c in act else 0 for c in range(n)] for b in range(n)] for a in range(n)]
    G = [[[sp.together(sum(gi[a,
        d] * (dg[d][b][c] + dg[d][c][b] - dg[b][c][d]) for d in range(n)) / 2) for c in range(n)]
          for b in range(n)] for a in range(n)]
    pt = {x: sp.Rational(2, 1), y: sp.Rational(3, 1), z: sp.Rational(6, 1)}
    Gn = [[[sp.sympify(G[a][b][c]).subs(pt) for c in range(n)] for b in range(n)] for a in range(n)]
    d = lambda a, b, c, e: sp.diff(G[a][b][c], X[e]).subs(pt) if e in act and G[a][b][c] != 0 else 0
    Ric = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            v = sum(d(a, b, c, a) - d(a, b, a, c) for a in range(n)) + sum(
                Gn[a][a][e] * Gn[e][b][c] - Gn[a][c][e] * Gn[e][b][a] for a in range(n) for e in range(n))
            Ric[b, c] = Ric[c, b] = sp.nsimplify(sp.simplify(v))
    return Ric, (H, -H, H)


@once
def advance(kind, Rg=1., v0=.45, r0=6., turns=3):
    """Angle between nearest points, over a full turn, of a light-like track in eight directions (or of a slow
    weight)."""
    # light-like: g^AB pA pB = 0 with hidden push k = -m;  p^2 = E^2 - m^2 + (Rg/r)(E + m)^2  for the crossing wave
    m = 1.; pt = m * v0 / math.sqrt(1 - v0 ** 2)                               # push at r0, across
    if kind == 'crossing':
        def en(E): return pt ** 2 - (E * E - m * m) - Rg / r0 * (E + m) ** 2
        E = bis(en, -.999 * m, 1.6 * m)
        force = lambda q: -Rg * (E + m) ** 2 / 2 * q / np.linalg.norm(q) ** 3
    elif kind == 'light':                                                      # light's own pull, body at speed
        al = Rg; E = math.sqrt(m * m + pt * pt) - al / r0
        force = lambda q: -(E * al / np.linalg.norm(q) ** 3 + al * al / np.linalg.norm(q) ** 4) * q
    q, p = np.array([r0, 0.]), np.array([0., pt]); dt = .004 * r0 / pt / 2
    acc = lambda q: force(q)
    peri, th, last, prev = [], 0., math.atan2(q[1], q[0]), None
    f = lambda s: np.concatenate([s[2:], acc(s[:2])]); s = np.concatenate([q, p]); hist = []
    for i in range(200000):
        k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3)
        s2 = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        a = math.atan2(s2[1], s2[0]); d = (a - last + math.pi) % (2 * math.pi) - math.pi
        r1, r2 = s[:2] @ s[2:], s2[:2] @ s2[2:]
        if r1 < 0 <= r2: peri.append(th + d * (-r1) / (r2 - r1))
        th += d; last = a; s = s2
        if len(peri) == turns: break
    return (peri[-1] - peri[0]) / (len(peri) - 1) / (2 * math.pi), E


def bis(f, a, b):
    fa = f(a)
    for _ in range(200):
        c = (a + b) / 2; fc = f(c)
        if fa * fc <= 0: b = c
        else: a, fa = c, fc
    return (a + b) / 2


def wave_levels(kind, strength, N):
    """E/m of shell N, kinds l = 0 .. N - 1, for a wave without rest mass whose hidden push counts as m = 1."""
    out = []
    for l in range(N):
        if kind == 'crossing':     # -phi'' + l(l+1)/r2 phi - R (E+1)^2 / r phi = (E^2 - 1) phi ;  strength R = 2 a
            a = strength
            E = bis(lambda E: (1 - E) - a * a * (E + 1) ** 3 / (4 * N * N), 0., 1.)
        else:                      # light's pull alone: (E + a/r)^2 - p^2 - 1 = 0
            a = strength; g = math.sqrt((l + .5) ** 2 - a * a); E = 1 / math.sqrt(1 + a * a / (N - l - .5 + g) ** 2)
        out.append(E)
    return out


@once
def wave_numeric(l, N, a, n=6000):
    """The crossing wave's level from the radial equation itself (grid), strength a, shell N."""
    from scipy.linalg import eigh_tridiagonal
    def f(E):
        c = a * (E + 1) ** 2 / 2; R = 40. * N * N / max(c, 1e-9) / 2; r = np.linspace(0, R, n + 2)[1:-1]; d = r[1] - r[0]
        ev = eigh_tridiagonal(2 / d ** 2 + l * (l + 1) / r ** 2 - 2 * c / r, np.full(n - 1, -1 / d ** 2), select='i',
                              select_range=(N - l - 1, N - l - 1))[0][0]
        return ev - (E * E - 1)
    return bis(f, .02, 1 - 1e-9)


def pull(speed, way):
    """Pull between two things that are only motion, over that of two weights at rest; way: angle of their
    hidden ways."""
    g = 1 / math.sqrt(1 - speed ** 2); return 2 * (g - math.cos(way)) ** 2


def mixed_over_own(v, D=8):
    """time x way over time x time, for a weight going along that way at speed v (bend = source less its
    trace's share)."""
    g2 = 1 / (1 - v * v) if v < 1 else None
    if v >= 1: return 1.0
    return v * g2 / (g2 - 1 / (D - 2))


# ---- 10. the stretch -----------------------------------------------------------------------------------------------
AL, ME, MP, MD = 1 / 137.035999, 510998.95, 1836.152673, 3670.482967


def stretch(light=1., weight=1.):
    """(size, depth, time) of every slow atom, ours 1; light over ours, all electrons' weight over ours."""
    return 1 / (light * weight), light ** 2 * weight, 1 / (light ** 2 * weight)


def two_electron(lam, light, seed=870):
    """Kinetic and pull of helium's electrons at random spots: checks V(x / lam) = lam V(x) with light's
    strength in front."""
    rng = np.random.default_rng(seed); x, y = rng.normal(size=3), rng.normal(size=3)
    V = lambda x, y, L: L * (-2 / np.linalg.norm(x) - 2 / np.linalg.norm(y) + 1 / np.linalg.norm(x - y))
    return V(x / lam, y / lam, light), V(x, y, 1.)


def isotope_shift(f=2466061413187035.):
    mh, md = 1 / (1 + 1 / MP), 1 / (1 + 1 / MD)
    return f * (md / mh - 1)


# ---- checks --------------------------------------------------------------------------------------------------------
def checks():
    c = []
    a = lambda name, ok, show='': c.append((name, bool(ok), show))
    p0, p1, p2 = part(0), part(1), part(2)
    a('k1 the atom: 36 forms, closed; 10, 16, 10; the 16 close, each 10 disturbs nothing in itself',
      len(SP8) == 36 and rk(SP8) == 36 and closed(SP8) and (len(p0), len(p1), len(p2)) == (10, 16, 10) and closed(p1)
      and all(np.allclose(com(x, y), 0) for q in (p0, p2) for x in q for y in q))
    ck, cn = centraliser(KDIFF, SP8), centraliser(NTOT, SP8)
    s16 = [killing_sig(x) for x in (p1, ck, cn)]
    a('k2 three different sixteens: places x pushes (9, 6, 1), dial kept (8, 7, 1), shell kept (0, 15, 1)',
      len(ck) == 16 and s16 == [(9, 6, 1), (8, 7, 1), (0, 15, 1)], str(s16))
    AK = np.array([Span(SP8).co(com(KDIFF, m)) for m in SP8]).T
    ev = np.linalg.eigvals(AK)
    a('k3 beside the dial\'s 16 the other 20 turn into one another: no real pair of tens', abs(ev.real).max() < 1e-8
      and sorted(np.round(ev.imag).astype(int).tolist()) == [-2] * 10 + [0] * 16 + [2] * 10)
    bulk = list(BULK.values())
    sa, sb = killing_sig(SP8), killing_sig(bulk)
    a('k4 two sets of 36, not one: atom (20, 16), empty bulk (14, 22)', len(bulk) == 36 and closed(bulk)
      and sa == (20, 16, 0) and sb == (14, 22, 0), f'{sa} {sb}')
    w = w15() if 'pair' not in M else OM
    six = {k: v for k, v in BULK.items() if k[1] < 6}; S6 = Span(list(six.values())); S8 = Span(list(FIFTEEN.values()))
    keys = list(six); same = all(np.allclose(S6.co(com(six[x], six[y])), S8.co(com(FIFTEEN[x], FIFTEEN[y])) * SIGN,
        atol=1e-7)
                                 for x, y in it.combinations(keys, 2))
    letters36 = list(FIFTEEN.values()) + words(3) + words(6)
    a('k5 the common 15: the bulk\'s with three walls and the atom\'s with the dial kept have one and the'
      ' same table of brackets',
      same and len(keys) == 15 and rk(letters36) == 36 and closed(letters36) and killing_sig(letters36) == (20, 16, 0)
      and all(np.allclose(w @ x + x.T @ w, 0) for x in letters36) and abs(np.linalg.det(w)) > 1e-9)
    ch = [keeps(v, bulk) if v else 36 for v in ([], WALLS[:1], WALLS[:2], WALLS, WALLS + [PLANE])]
    a('k6 the bulk: 36, 28, 21, 15 with the walls, 10 with our plane', ch == [36, 28, 21, 15, 10], str(ch))
    D = BULK[0, 4]; broken = [k for k, g in six.items() if np.linalg.norm(g @ PLANE) > 1e-9]
    a('k7 our plane breaks five of the 15, the stretch one of them: it moves the plane to another depth',
      15 - keeps([PLANE], list(six.values())) == 5 and np.allclose(D @ PLANE / np.linalg.norm(D @ PLANE),
          PLANE / np.linalg.norm(PLANE) * np.sign((D @ PLANE)[0])))
    P, T = gl8(); SP, ST = Span(P), Span(T)
    b2 = [com(x, y) for x, y in it.combinations(P, 2)]
    a('k8 gravity\'s 36 parts as moves don\'t close: two of them make a turn, never a part; with the 28'
      ' turns they are 64',
      SP.dim == 36 and ST.dim == 28 and all(ST.has(x) for x in b2) and rk(b2) == 28 and rk(P + T) == 64)
    e7 = np.diag([-1., 1, 1, 1, 1, 1, 1, 1]); q = [(0, 4), (1, 5), (2, 6), (3, 7)]
    kb = [keep_both(e7, pair_w(q, (1, 1, 1, 1))), keep_both(np.eye(8), pair_w(q, (1, 1, 1, 1))),
          keep_both(np.diag([1., 1, 1, 1, -1, -1, -1, -1]), pair_w([(0, 1), (2, 3), (4, 5), (6, 7)], (1, 1, 1, 1)))]
    rng = np.random.default_rng(871); top = 0
    for _ in range(40):
        x = rng.normal(size=(8, 8)); top = max(top, keep_both(e7, x - x.T))
    a('k9 calling eight directions the eight letters keeps 10 of gravity\'s 28 turns with our one time (16'
      ' with none or four)',
      kb == [10, 16, 16] and top <= 10, f'{kb}, at random {top}')
    R3 = [np.outer(np.eye(8)[i], np.eye(8)[j]) - np.outer(np.eye(8)[j], np.eye(8)[i]) for i, j in ((1, 2), (1, 3), (2,
        3))]
    inv = pairing(R3); mx = max(np.linalg.matrix_rank(sum(rng.normal() * w_ for w_ in inv), tol=1e-9) for _ in range(20))
    a('k10 no such call survives a turn of our own space: what it leaves pairs at most four of the eight',
        len(inv) == 10 and mx == 4, f'{len(inv)}, {mx}')
    con = contents()
    a('k11 how the four 36s turn with our space', con == {'the atom\'s 36 moves': {0: 6, 1: 10},
        'gravity\'s 36 parts': {0: 16, 1: 5, 2: 1},
      'the empty bulk\'s 36 moves': {0: 15, 1: 7}, 'the wall chart\'s 36 gaps, by seats': {1: 2, 2: 6}}, str(con))
    ok = settle(); at, bu = big(); both = at + bu
    ww = np.kron(w15(), np.eye(4))
    S = Span(both); more = [com(x, y) for x in at for y in bu]
    basis, Qb = [], []
    # keep what is new, by taking off what is there
    for x in both + more:
        v = x.ravel() - sum((q @ x.ravel()) * q for q in Qb)
        if np.linalg.norm(v) > 1e-6: basis.append(x); Qb.append(v / np.linalg.norm(v))
    sg = killing_sig(basis)
    a('k12 one set that holds both, sharing just those 15: 120 moves of the 32 numbers of a half-turn thing of the bulk',
      ok and len(both) - S.dim == 15 and len(basis) == 120 and closed(basis) and sg == (56, 64, 0)
      and all(np.allclose(ww @ x + x.T @ ww, 0) for x in basis), f'{S.dim}, {len(basis)}, {sg}')
    a('k13 gravity\'s free swings by own turning 2, 1, 0: two, eight, ten', swings() == {2: 2, 1: 8, 0: 10},
        str(swings()))
    tab = {k: shells(k) for k in (0, 1, 2, 4)}
    a('k14 shells: 1 4 9 16; 2 6 12 20; 3 8 15 24; 5 12 21 32; both counts agree, n^2 - h^2',
      tab == {0: [1, 4, 9, 16], 1: [2, 6, 12, 20], 2: [3, 8, 15, 24], 4: [5, 12, 21,
          32]} and all(shells(k) == by_turning(k) for k in range(7))
      and all(abs(v - ((k / 2 + 1 + i) ** 2 - (k / 2) ** 2)) < 1e-9 for k in range(7) for i,
          v in enumerate(shells(k))), str(tab))
    a('k32 with the electron\'s spin 2, 8, 18 = half a turn, both hands: 2 + 0, 6 + 2, 12 + 6; an s seat'
      ' shares log2 n bits',
      all(2 * n * n == shells(1, 9)[n - 1] + (shells(1, 9)[n - 2] if n > 1 else 0) for n in range(1, 9))
      and all(abs(shared_bits(n) - math.log2(n)) < 1e-9 for n in range(2, 7)))
    dm = dial_moves()
    a('k15 of the 36, 16 leave the dial, 10 turn it up by one and 10 down; four of each leave the shell;'
      ' it never stops at 2',
      sum(v for (d, n), v in dm.items() if d == 0) == 16 and sum(v for (d, n), v in dm.items() if d == 1) == 10
      and dm[1, 0.0] == 4 and reach((3, 3), 3)[-1] == 3 and {0, 1, 2} <= set(reach((3, 3), 2)), str(dm))
    good = True
    for n2 in range(2, 11):
        for h2 in range(0, n2 - 1):
            n, h = n2 / 2, h2 / 2
            if (n - 1 - h) != int(n - 1 - h) or n - 1 - h < 0: continue
            for l, v in step_squares(n, h).items(): good &= abs(v - step_law(n, h, l)) < 1e-6
    sh = [step_law(n, 0, l) for n, l in ((1, 1), (2, 2), (1, 2), (3, 2))]
    a('k16 the step to kind l goes as (l2 - h2)(n2 - l2): nought for 1p and 2d, under nought for 1d, 20 for 3d',
        good and sh == [0, 0, -12, 20], str(sh))
    a('k17 gaps for charts of 2, 3, 4, 5 kinds: 6, 36, 106, 232; ours 16, 10, 10 = twice shell 3 with two'
      ' and four lines',
      [sum(gaps(k)) for k in (2, 3, 4, 5)] == [6, 36, 106, 232] and gaps(3) == [16, 10, 10]
      and gaps(3)[:2] == [2 * shells(2)[1], 2 * shells(4)[0]], str([gaps(k) for k in (3, 4)]))
    num = [pole_numeric(1, 1), pole_numeric(1, 1, False), pole_numeric(2, 2, False)]
    want = [[pole_level(1, 1, i) for i in (0, 1)], [pole_level(1, 1, i, False) for i in (0, 1)], [pole_level(2, 2, i,
        False) for i in (0, 1)]]
    a('k18 lines through a nucleus: the neat shells need an extra push h2/2r2; without it 1 / 1.618^2 for 1 / 4',
      np.allclose(num, want, atol=4e-4) and abs((-.5 / pole_level(1, 1, 0,
          False)) ** .5 - 1.618034) < 1e-5 and abs(pole_level(1, 1, 0) + 1 / 8) < 1e-12,
      str([round(float((-.5 / x) ** .5), 3) for x in num[1]]))
    re1, re4 = real_electron(1), real_electron(4, 3)
    a('k19 a real slow electron by one line: 13.61 (1 seat), 6.80 (3), 3.40 (1), 2.33 eV (6)', [s for _,
        s in re1] == [1, 3, 1, 6]
      and np.allclose([e for e, _ in re1], [13.6057, 6.8028, 3.4014, 2.3343], atol=2e-3), f'{re1} {re4}')
    Ric, H3 = ricci_crossing(); Ric0, _ = ricci_crossing(flat=True)
    a('k20 a stream along one outside way is a true solution of the empty law in all eight, with three equal parts on',
      all(v == 0 for v in Ric) and H3[0] == H3[2] == -H3[1] and any(v != 0 for v in Ric0))
    adv = [advance('crossing', v0=v, r0=r)[0] for v, r in ((.1, 60.), (.45, 6.), (.7, 3.))]; al_ = advance('light',
        .35, .3, 6.)[0]
    a('k21 what is only motion goes round it in closed tracks at any speed; under light\'s pull alone it doesn\'t',
      all(abs(x - 1) < 2e-5 for x in adv) and al_ > 1.005, f'{[round(float(x), 6) for x in adv]} {al_:.4f}')
    lv = wave_levels('crossing', .5, 3); ll = wave_levels('light', .4, 3); nw = [wave_numeric(l, 3,
        .5) for l in range(3)]
    a('k22 and its wave has the atom\'s own shells, 1, 4, 9, at any strength; light\'s pull at speed parts them',
      np.allclose(nw, lv, atol=2e-4) and max(lv) - min(lv) < 1e-12 and max(ll) - min(ll) > 1e-3,
          f'{[round(float(x), 5) for x in nw]} {lv[0]:.5f} {[round(x, 5) for x in ll]}')
    a('k23 what crosses at light\'s speed: time x way is as big as time x time (slow: 6/5 of the speed)',
      abs(mixed_over_own(1e-4) / 1e-4 - 1.2) < 1e-6 and
      abs(mixed_over_own(1 - 1e-9) - 1) < 1e-6 and mixed_over_own(1.) == 1)
    # the crossing wave's H is 4GM/r (no trace), its pull H (E - k)^2 / 2m, so at rest 4 (1 - cos)^2 / 2
    a('k31 two streams pull 0, 2, 8 times as hard as two weights at rest: the same way, crosswise, head on',
      [round(pull(0, w_), 9) for w_ in (0, math.pi / 2, math.pi)] == [0, 2,
          8] and all(abs(4 * (1 - math.cos(w_)) ** 2 / 2 - pull(0, w_)) < 1e-12 for w_ in (.3, 1., 2.)))
    L = .305; sz, dp, tm = stretch(light=L); v1, v0 = two_electron(L, L)
    a('k24 weaker light stretches every slow atom, all electrons at once: sizes 3.28, times 10.75',
        abs(v1 - L * L * v0) < 1e-12 * abs(v0) * 10
      and abs(sz - 3.279) < 1e-3 and abs(tm - 10.75) < .01, f'{sz:.3f} {dp:.4f} {tm:.2f}')
    s2, d2, t2 = stretch(weight=1 / 1.3)
    a('k25 a step down the bulk stretches lengths and times alike; weaker light doesn\'t: size x depth is'
      ' light\'s own number',
      abs(s2 - t2) < 1e-12 and abs(sz * dp - L) < 1e-12 and abs(s2 * d2 - 1) < 1e-12 and abs(tm - sz ** 2) < 1e-9)
    a('k26 a(n): element n with 2n half-charged electrons is our 2n under a quarter of light',
      all(abs(Z * .5 - (2 * Z) * .25) < 1e-15 for Z in range(1, 121)) and .5 * .5 == .25)
    hd = isotope_shift()
    a('k27 the same stretch in our own world: one neutron more, 671.013 GHz; measured 670.994',
        abs(hd / 1e9 - 671.013) < .002 and abs(hd / 670.994334606e9 - 1) < 1e-4,
            f'{hd/1e9:.3f} GHz, {hd/670.994334606e9-1:.1e}')
    f = lambda L, Z: (AL * L * Z) ** 2
    a('k28 fast electrons: (light x Z)^2, iron 3.6 in 100, gold 33; in e(n) iron 0.33, its 240 as our 73',
      abs(f(1, 26) - .036) < 5e-4 and abs(f(1, 79) - .332) < 2e-3 and abs(f(L,
          26) - .00335) < 1e-4 and round(240 * L) == 73, f'{f(1,26):.4f} {f(1,79):.3f} {f(L,26):.5f}')
    phi0, a0 = 4.135667696e-15, 5.29177e-11
    bf = phi0 / (4 * math.pi * a0 ** 2)
    grav = 6.6743e-11 * 1.67262e-27 * 9.10938e-31 / (AL * 1.054571817e-34 * 2.99792458e8)
    a('k29 one line\'s field at an atom\'s radius 1.2e5 T; gravity over light in hydrogen 4.4e-40; a pole'
      ' is 4.4e5 protons',
      abs(bf / 1.175e5 - 1) < .01 and abs(grav / 4.4e-40 - 1) < .01 and abs(410e12 / 938.272e6 / 4.37e5 - 1) < .01,
          f'{bf:.3g} {grav:.2e}')
    split = AL ** 4 * ME / 32 / 4.135667696e-15 / 1e9
    a('k33 the second shell of hydrogen lies 10.95 GHz apart by speed (measured 10.97, recalled); level if'
      ' light had an outside part as strong',
      abs(split - 10.95) < .02, f'{split:.2f} GHz')
    sun = 6.6743e-11 * 1.98841e30 / 2.99792458e8 ** 2
    merc = 6 * math.pi * sun / (5.7909e10 * (1 - .20563 ** 2)) * 36525 / 87.969 * 206264.806
    a('k30 Mercury would not turn its oval at all if all three kinds pulled; ours x ours alone gives 43'
      ' seconds of arc', abs(merc - 42.98) < .05, f'{merc:.2f}')
    return c


SIGN = 1.
_S6 = [k for k in BULK if k[1] < 6]
_x, _y = (0, 1), (1, 2)
_a = Span([BULK[k] for k in _S6]).co(com(BULK[_x],
    BULK[_y])); _b = Span([FIFTEEN[k] for k in _S6]).co(com(FIFTEEN[_x], FIFTEEN[_y]))
_i = int(np.argmax(abs(_a))); SIGN = float(np.sign(_a[_i]) * np.sign(_b[_i]))


def mutants():
    G = globals(); res = []

    def run(name, **kw):
        old = {k: G[k] for k in kw if k in G}; flags = kw.pop('flag', None)
        for k, v in kw.items(): G[k] = v
        if flags: M.add(flags)
        try: bad = [n.split()[0] for n, ok, _ in checks() if not ok]
        except Exception as ex: bad = ['raises ' + type(ex).__name__]
        for k, v in old.items(): G[k] = v
        M.clear(); settle(); res.append((name, bad))
    base = dict(G)
    run('the dial counts all four alike', KDIFF=OM @ np.kron(np.eye(2), np.diag([1., 1, 1, -1])))
    run('the bulk with one time', BULK=so([1, 1, 1, 1, 1, -1, 1, 1, 1]))
    run('two walls that are one', WALLS=[e9(6), e9(7), e9(7)])
    run('our plane bent', PLANE=e9(0) + .5 * e9(4))
    run('the letters paired as places and pushes', flag='pair')
    run('shells one short', shells=lambda k, n=4, f=base['shells']: [x - 1 for x in f(k, n)])
    run('gravity in seven directions', swings=lambda out=3, f=base['swings']: f(out))
    run('the step law without the dial', step_law=lambda n, h, l: l * l * (n * n - l * l))
    run('two first rows', flag='rows')
    run('the extra push doubled', pole_level=lambda l, h, nr,
        extra=True: -0.5 / (nr + .5 + math.sqrt(.25 + l * (l + 1) + (h * h if extra else -h * h))) ** 2)
    run('a pull that falls as the square', flag='power')
    run('light taken for the crossing wave', wave_levels=lambda k, s, N, f=base['wave_levels']: f('light', s, N))
    run('slow streams in five directions', mixed_over_own=lambda v, D=5, f=base['mixed_over_own']: f(v, 5))
    run('sizes go as light squared', stretch=lambda light=1., weight=1.: (1 / (light ** 2 * weight),
        light ** 2 * weight, 1 / (light ** 2 * weight)))
    run('deuterium as heavy as three', MD=5496.9)
    run('our light twice as strong', AL=2 / 137.035999)
    run('no real electron\'s magnet', real_electron=lambda k, c=4: [(13.6057, 2), (3.4014, 6), (3.4, 2), (1.5, 6)][:c])
    run('the third fourfold number like the first', QK=QI)
    run('letters that turn whole', contents=lambda f=base['contents']: {**f(),
        'the atom\'s 36 moves': content(weights_sym([1, 0, -1, 0] * 2))})
    run('tracks under light\'s pull', advance=lambda k, *a, f=base['advance'], **kw: f('light', .35, .3, 6.))
    run('both kept with no time at all', keep_both=lambda e, w, f=base['keep_both']: f(abs(e), w))
    run('a dial that stops at 2', reach=lambda s, n, f=base['reach']: [x for x in f(s, n) if x <= 2])
    run('streams pull like weights', pull=lambda v, w: 2 / (1 - v * v) - 1)
    run('gravity\'s parts with the turns left in', gl8=lambda f=base['gl8']: (f()[0][:35] + [f()[1][0]], f()[1]))
    return res


ROWS = [  # what | the law that orders the shells | the law of gravity's 36 | status | check
    ('number 36', 'forms on 8 letters', 'parts in 8 directions, 8 x 9 / 2', 'same; trivial for every 8', 'k1'),
    ('split 10, 16, 10', 'place-place, place-push, push-push', 'ours, mixed, outside',
        'same; trivial for every 4 + 4', 'k1'),
    ('three sixteens', 'places x pushes; dial kept; shell kept', '-',
        'three different sets; only "dial kept" holds the 15; exact', 'k2, k3'),
    ('closes by itself', 'yes, 36', 'no: two parts make a turn; 36 of 64', 'unlike, exact', 'k8'),
    ('the other 36 of gravity: moves of the empty bulk', '(20, 16)', '(14, 22)', 'two sets, not one; exact', 'k4'),
    ('the common 15', 'moves that keep the dial', 'moves that three walls leave', 'one and the same, exact', 'k5, k6'),
    ('the other 21', '1 + 20: turn the dial', '3 + 18: lead off the walls', 'unlike, exact', 'k2, k11, k15'),
    ('five of the 15', '-', 'broken by our plane: the stretch and four more', 'exact', 'k7'),
    ('calling directions letters', 'pairs of letters', 'one time among eight',
        'keeps 10 of 28 turns at most; none of our space\'s; exact', 'k9, k10'),
    ('ones, threes, fives', '6, 10, 0', 'parts 16, 5, 1; moves 15, 7, 0', 'unlike, exact', 'k11'),
    ('one set holding both', '120 moves on 32 numbers', 'the same', 'exists, exact; no law known has it', 'k12'),
    ('free waves', 'own turning 0: shells n2', 'own turning 2, 1, 0: 2, 8, 10 swings; shells n2 - h2',
        'one law with a dial, exact', 'k13, k14'),
    ('electron with its spin', '2, 8, 18', 'half a turn, both hands', 'the same numbers, exact', 'k32'),
    ('dial turned by moves', 'yes, without end', 'stops at 2', 'needs waves of 3, 4, ...; none known', 'k15'),
    ('bound, slow', 'light\'s pull 1/r', 'time x time alone, 1/r', 'one law in form, exact; strengths 4.4e-40 apart',
        'k29'),
    ('bound, any speed', '1, 4, 9, 16 as for slow ones', 'three equal parts, one of each kind',
        'one law, exact, if both are only motion (635)', 'k20, k21, k22'),
    ('how hard two streams pull', '-', '0, 2, 8 times two weights at rest', 'exact', 'k31'),
    ('between lumps in our sky', '-', 'ours x ours alone', 'measured: Mercury 43, not 0', 'k30'),
    ('light with an outside part', 'the same law for charges', '-', 'measured no: 10.95 GHz in shell 2', 'k33'),
    ('light\'s strength: e, y, b', 'a stretch: sizes 1/L, depths L2, times 1/L2', '-',
        'exact for slow electrons, all at once', 'k24'),
    ('a step along the depth: d', 'nothing by its own metre', 'one of the five; sizes and times alike',
        'exact; not light\'s strength', 'k7, k25'),
    ('electron\'s charge half: a', 'our element 2n, four times the size', '-', 'exact, slow', 'k26'),
    ('neutrons: z', 'a stretch, and a mixed part', '-', 'exact for one electron', 'k27'),
    ('sign: c', 'dial the same when charge and lines both turn; hydrogen has 0', '-', 'a mirror, exact', 'k14'),
    ('weak force, neutrinos\' weight', 'none of the 36', 'none', 'outside', '-'),
    ('fast electrons', '(light x Z)2: iron 0.036, gold 0.33', '-', 'the stretch stops here', 'k28'),
    ('shells\' order', 'not given', 'not given', 'two pure numbers: Z, and light x Z', 'k28'),
    ('gaps 16, 10, 10', 'kinds from 1, 2, 2 on', 'light\'s kinds, gravity\'s kinds, gravity\'s kinds',
        'exact, but the same subtraction', 'k16, k17'),
    ('nucleus with lines', 'n2 - h2 with an extra push', '-', 'exact; a real slow electron: 1, 3, 1, 6 seats',
        'k18, k19'),
    ('what crosses at light\'s speed', '-', 'time x way as big as time x time', 'exact', 'k23'),
]


def main():
    if '--mutants' in sys.argv:
        r = mutants(); n = sum(bool(b) for _, b in r)
        for name, b in r: print(('caught  ' if b else 'MISSED  ') + name + ': ' + ', '.join(b))
        print(f'{n} of {len(r)} caught'); sys.exit(n != len(r))
    if '--write' in sys.argv:
        with open(os.path.join(HERE, '..', 'LINK-870.tsv'), 'w') as f:
            f.write('what\tthe law that orders the shells\tgravity\'s 36\tstatus\tcheck\n')
            for r in ROWS: f.write('\t'.join(r) + '\n')
        print(len(ROWS), 'rows'); return
    r = checks()
    for n, ok, s in r:
        print(('ok    ' if ok else 'FAIL  ') + n + (('   [' + s + ']') if s and '--selftest' not in sys.argv else ''))
    print(f'{sum(o for _, o, _ in r)} of {len(r)}'); sys.exit(any(not o for _, o, _ in r))


if __name__ == '__main__':
    main()
