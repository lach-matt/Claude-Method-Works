#!/usr/bin/env python3
"""EMPTY36-902: in the empty bent bulk of eight one kind of move orders the sharing across a cut, and all such moves
together are the 36 (item 902).  Own code; numpy, scipy, sympy, z3, fractions.  No search in here.

The empty bulk: X.X = -L^2 in nine numbers with signs (-,-,+,+,+,+,+,+,+); its 36 moves are the turns of two and seven.
A cut is a pair of unit arrows T (T.T = -1) and S (S.S = +1), T.S = 0; its face is X.T = X.S = 0; its move is the boost
K = T^S.  A sheet is N.X = c.  638's shape: ds^2 = [dx^2 + dy^2]/(1 + k.y)^2, k = (1/ell, 1/a, 1/a, 1/a), 1/L = |k|.
Units in the exact checks: L = 1.  Run: --selftest (one line a check), --mutants (each check broken once must fail),
or nothing (both).  Labels: exact = whole numbers or fractions; computed = floating point; z3 = proved over all reals.
"""
import itertools
import math
import os
import sys
from fractions import Fraction as F

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

MUT = None
ETA = [-1, -1, 1, 1, 1, 1, 1, 1, 1]
PAIRS = list(itertools.combinations(range(9), 2))
P0 = 1000003                                           # a prime, for ranks: rank mod p is never above the true rank


def m(name):
    return MUT == name


def dot(u, v, eta=ETA):
    return sum(e * x * y for e, x, y in zip(eta, u, v))


def e(i, n=9):
    return [F(int(i == j)) for j in range(n)]


def add(u, v, a=1, b=1):
    return [a * x + b * y for x, y in zip(u, v)]


def biv(u, v):
    """u^v as a list of 36 numbers"""
    return [u[i] * v[j] - u[j] * v[i] for i, j in PAIRS]


def act(b, x, eta=ETA):
    """the move u^v on a spot x:  u (v.x) - v (u.x)"""
    out = [F(0)] * 9
    for c, (i, j) in zip(b, PAIRS):
        if c:
            out[i] += c * eta[j] * x[j]
            out[j] -= c * eta[i] * x[i]
    return out


def mat(b, eta=ETA):
    cols = [act(b, e(j), eta) for j in range(9)]
    return [[cols[j][i] for j in range(9)] for i in range(9)]


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def bracket(b, c, eta=ETA):
    """[b, c] as a bivector"""
    A, B = mat(b, eta), mat(c, eta)
    M = [[x - y for x, y in zip(r, s)] for r, s in zip(mul(A, B), mul(B, A))]
    return [M[i][j] * eta[j] for i, j in PAIRS]


def rank(rows):
    """exact rank over the fractions"""
    rows = [[F(x) for x in r] for r in rows]
    r, n = 0, len(rows[0]) if rows else 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        q = rows[r][c]
        rows[r] = [x / q for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


class Span:
    """a growing span mod a prime; its size is a proved lower bound for the true one"""
    def __init__(self):
        self.rows = {}

    def put(self, v):
        v = [int((F(x).numerator * pow(F(x).denominator, -1, P0)) % P0) for x in v]
        for c in range(len(v)):
            if v[c]:
                if c in self.rows:
                    f = v[c]
                    v = [(x - f * y) % P0 for x, y in zip(v, self.rows[c])]
                else:
                    q = pow(v[c], -1, P0)
                    self.rows[c] = [x * q % P0 for x in v]
                    return True
        return False


def modp(b):
    """a move as a 9 x 9 square of whole numbers mod the prime"""
    return np.array([[(x.numerator * pow(x.denominator, -1, P0)) % P0 for x in map(F, r)] for r in mat(b)],
        dtype=np.int64)


def closure(gens):
    """how many moves come of doing these one after another (exact: mod a prime from below, by hand from above)"""
    rows, kept, todo = {}, [], [modp(g) for g in gens]
    while todo:
        A = todo.pop(0)
        v = A.reshape(-1).copy()
        for c in range(81):
            if v[c]:
                if c not in rows:
                    rows[c] = v * pow(int(v[c]), -1, P0) % P0
                    todo += [(A @ B - B @ A) % P0 for B in kept]
                    kept.append(A)
                    break
                v = (v - v[c] * rows[c]) % P0
    return len(kept)


def keepers(vectors, basis=None):
    """the moves that leave each of these arrows alone: how many"""
    basis = basis or [biv(e(i), e(j)) for i, j in PAIRS]
    rows = [sum((act(b, v) for v in vectors), []) for b in basis]
    return len(basis) - rank(rows)


def commuters(K, basis):
    return len(basis) - rank([bracket(b, K) for b in basis])


def nullspace(rows):
    """vectors c with sum c_i rows_i = 0, exact"""
    import sympy as sp
    M = sp.Matrix([[sp.Rational(F(x).numerator, F(x).denominator) for x in r] for r in rows]).T
    return [[F(int(x.p), int(x.q)) for x in v] for v in M.nullspace()]


def algebra(vectors):
    """a basis of the moves that leave the arrows alone"""
    std = [biv(e(i), e(j)) for i, j in PAIRS]
    if not vectors:
        return std
    rows = [sum((act(b, v) for v in vectors), []) for b in std]
    return [[sum(c * b[k] for c, b in zip(cs, std)) for k in range(36)] for cs in nullspace(rows)]


def flat_sheets():
    """638's four sheets on whole numbers: k = (1, 4, 4, 4)/7, so L = 1, l = 7, a = 7/4.  A spot (t, x, y) has
    zeta = 1 + k.y and u_j = v_j.y with v_j at right angles to k; its nine numbers are X+ = 1/zeta,
    X- = (zeta^2 + x^2 + sum u_j^2/n_j - t^2)/zeta and (t, x, u)/zeta.  Returned: the ruler G, the numbers N_i.X as
    covectors (our plane first; on sheet i they are the same everywhere), k"""
    k = [F(1, 7), F(4, 7), F(4, 7), F(4, 7)]
    vs = ([F(0), F(1), F(-1), F(0)], [F(0), F(1), F(1), F(-2)], [F(-12), F(1), F(1), F(1)])
    ns = [sum(x * x for x in v) for v in vs]
    G = [[F(0)] * 9 for _ in range(9)]
    G[0][1] = G[1][0] = F(-1, 2)
    G[2][2] = F(-1)
    for i in (3, 4, 5):
        G[i][i] = F(1)
    for j in range(3):
        G[6 + j][6 + j] = 1 / ns[j]
    cov = []
    for i in range(4):                                 # y_i = k_i (zeta - 1) + sum_j v_j[i] u_j/n_j, over zeta
        c = [F(0)] * 9
        c[0] = -k[i]
        for j in range(3):
            c[6 + j] = vs[j][i] / ns[j]
        cov.append(c)
    return G, cov, k


def six():
    """the moves of our own space at rest: three shifts, three turns; and the clock"""
    out = []
    for i in (3, 4, 5, 2):
        A = [[F(0)] * 9 for _ in range(9)]
        A[i][0], A[1][i] = F(1), F(2 if i > 2 else -2)
        out.append(A)
    clock = out.pop()
    for i, j in ((3, 4), (3, 5), (4, 5)):
        A = [[F(0)] * 9 for _ in range(9)]
        A[i][j], A[j][i] = F(1), F(-1)
        out.append(A)
    return out, clock


def flat_moves(G, covs):
    """the moves A with A^T G + G A = 0 that keep every covector: list of 9x9 matrices, exact"""
    Gi = [[F(0)] * 9 for _ in range(9)]
    Gi[0][1] = Gi[1][0] = F(-2)
    for i in range(2, 9):
        Gi[i][i] = 1 / G[i][i]
    basis = []
    for i, j in PAIRS:
        w = [[F(0)] * 9 for _ in range(9)]
        w[i][j], w[j][i] = F(1), F(-1)
        basis.append(mul(Gi, w))
    if not covs:
        return basis
    rows = [sum(([sum(c[i] * A[i][j] for i in range(9)) for j in range(9)] for c in covs), []) for A in basis]
    out = []
    for cs in nullspace(rows):
        out.append([[sum(c * A[i][j] for c, A in zip(cs, basis)) for j in range(9)] for i in range(9)])
    return out


def flat(A):
    return [x for r in A for x in r]


def comm(A, B):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(mul(A, B), mul(B, A))]


# ---------------------------------------------------------------- record's numbers
HBAR, LIGHT, KB, G4 = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 6.6743e-11
LP2 = HBAR * G4 / LIGHT**3
ELL = (0.667e-9, 10.607e-6)
RH, EJ, NBITS = (8.5e-18, 2.15e-16), (1.56e19, 6.2e17), 2.5e28
L5 = tuple((x * LP2) ** (1 / 3) for x in ELL)
OUT = {}


# ---------------------------------------------------------------- the checks
def c01():
    """exact: 36 moves, closed by themselves; 14 of a straight set are boosts, 22 come round"""
    std = [biv(e(i), e(j)) for i, j in PAIRS]
    eta = ETA if not m("c01") else [-1] + [1] * 8
    boosts = sum(eta[i] * eta[j] < 0 for i, j in PAIRS)
    return len(std) == 36 == rank(std) == closure(std) and boosts == 14 and 36 - boosts == 22


def c02():
    """exact: a cut T^S: one move holds every spot of its face, 21 turn the face in itself, 22 keep the cut;
    36 - 22 = 14 is the size of the space of cuts"""
    std = [biv(e(i), e(j)) for i, j in PAIRS]
    T, S = e(0), e(2)
    if m("c02"):
        T = e(3)                                       # both arrows of space: no longer a cut with a boost
    K = biv(T, S)
    keep = commuters(K, std)
    face = [e(i) for i in range(9) if i not in (0, 2)]
    hold = keepers(face)
    turnface = keepers([T, S])
    boost = dot(T, T) * dot(S, S) < 0
    return (keep, hold, turnface, 36 - keep) == (22, 1, 21, 14) and boost


def c03():
    """exact: a place is kept by 28 moves, so 8 lead from place to place; place with its own directions and speed: 36"""
    X = e(1) if not m("c03") else add(e(1), e(2))      # broken: an arrow of no length, no place at all
    k = keepers([X])
    frame = keepers([e(i) for i in range(9)])
    return k == 28 and 36 - k == 8 and 36 - frame == 36 and dot(X, X) == -1


def cayley(rng):
    """a random exact move of the 36, by (1 - A)^-1 (1 + A)"""
    import sympy as sp
    b = [F(rng.randint(-2, 2), 7) for _ in PAIRS]
    A = sp.Matrix(9, 9, lambda i, j: 0)
    M = mat(b)
    A = sp.Matrix(9, 9, lambda i, j: sp.Rational(M[i][j].numerator, M[i][j].denominator))
    I = sp.eye(9)
    g = (I - A).LUsolve(I + A)
    return [[F(int(g[i, j].p), int(g[i, j].q)) for j in range(9)] for i in range(9)]


def app(g, v):
    return [sum(a * b for a, b in zip(r, v)) for r in g]


def refl(n):
    q = dot(n, n)
    return [[F(int(i == j)) - 2 * n[i] * n[j] * ETA[j] / q for j in range(9)] for i in range(9)]


def det(M):
    import sympy as sp
    return sp.Matrix(9, 9, lambda i, j: sp.Rational(M[i][j].numerator, M[i][j].denominator)).det()


def time_sign(g):
    """+1 if the move keeps time's sense: the 2 x 2 corner of the two time numbers has a positive size"""
    d = g[0][0] * g[1][1] - g[0][1] * g[1][0]
    return 1 if d > 0 else -1


def c04():
    """exact: any cut goes to any other by one of the moves: built for 5 random pairs from two or four mirrors, by the
    arrows alone; it is a proper move (size +1, keeps time's sense)"""
    import random
    rng = random.Random(902)
    ok = True
    for _ in range(5):
        g1, g2 = cayley(rng), cayley(rng)
        T1, S1, T2, S2 = app(g1, e(0)), app(g1, e(2)), app(g2, e(0)), app(g2, e(2))
        if m("c04"):
            S2 = add(S2, e(3))                         # broken: not a unit arrow any more
        d = add(T1, T2, 1, -1)
        A = refl(d) if dot(d, d) else None
        if A is None:
            return False
        S1a = app(A, S1)
        d2 = add(S1a, S2, 1, -1)
        if not dot(d2, d2):
            return False
        g = mul(refl(d2), A)
        if time_sign(g) < 0:                           # put it right with two mirrors that leave T2 and S2 alone
            Y, W = app(g2, e(1)), app(g2, e(4))
            g = mul(refl(W), mul(refl(Y), g))
        ok &= app(g, T1) == T2 and app(g, S1) == S2 and det(g) == 1 and time_sign(g) == 1
        ok &= all(dot(app(g, e(i)), app(g, e(j))) == dot(e(i), e(j)) for i in range(9) for j in range(9))
    return ok


def c05():
    """exact: the boosts of cuts, added up, are all 36: 36 named cuts, rank 36.  A plain turn is one cut's boost seen
    at speed less that boost at rest; the bulk's own clock comes the same way.  c = 5/4, s = 3/4"""
    c, s = F(5, 4), F(3, 4)
    T1, T2, Ss = e(0), e(1), [e(i) for i in range(2, 9)]
    cuts = [(T1, S) for S in Ss] + [(T2, S) for S in Ss]
    for i, j in itertools.combinations(range(7), 2):
        cuts.append((add(T1, Ss[i], c, s), Ss[j]))     # T1 carried at speed 3/5 along S_i
    cuts.append((T1, add(Ss[0], T2, c, s)))
    if m("c05"):
        cuts[-1] = (T1, add(Ss[0], Ss[1], F(3, 5), F(4, 5)))   # broken: no cut that uses both times
    good = all(dot(T, T) == -1 and dot(S, S) == 1 and dot(T, S) == 0 for T, S in cuts)
    turn = [(x - c * y) / s for x, y in zip(biv(add(T1, Ss[0], c, s), Ss[1]), biv(T1, Ss[1]))]
    clock = [(x - c * y) / s for x, y in zip(biv(T1, add(Ss[0], T2, c, s)), biv(T1, Ss[0]))]
    return good and len(cuts) == 36 == rank([biv(T, S) for T, S in cuts]) and turn == biv(Ss[0], Ss[1]) and \
        clock == biv(T1, T2)


def c06():
    """exact: done one after another, the boosts of 5 cuts make all 36, and of 4 never (they reach 8 of the 9
    numbers at most, so one arrow stays put)"""
    import random
    rng = random.Random(5)
    cuts = []
    for _ in range(5):
        g = cayley(rng)
        cuts.append(biv(app(g, e(0)), app(g, e(2))))
    n5, n4 = closure(cuts if not m("c06") else cuts[:4]), closure(cuts[:4])
    OUT["four cuts make"] = n4
    return n5 == 36 and n4 == 28


def chain(drop=None):
    """638's own sheets, one after another: moves left; those that keep a cut straight across our sky; cuts"""
    G, cov, k = flat_sheets()
    order = [1, 2, 3, 0]                               # three walls, then our plane
    # the boost of the cut x1 = 0, t = 0: X^t <-> X^x1
    K = [[F(0)] * 9 for _ in range(9)]
    K[2][3] = K[3][2] = F(1)
    if drop == "slant":
        K = [[F(0)] * 9 for _ in range(9)]             # a cut across a wall's way instead of across our sky
        K[2][6], K[6][2] = G[6][6], F(1)
    rows = []
    for j in range(5):
        alg = flat_moves(G, [cov[i] for i in order[:j]])
        inside = all(sum(cov[i][r] * K[r][c] for r in range(9)) == 0 for i in order[:j] for c in range(9))
        keep = len(alg) - rank([flat(comm(A, K)) for A in alg]) if inside else None
        rows.append((len(alg), keep, len(alg) - keep if keep is not None else None))
    return rows


def c07():
    """exact, on 638's own sheets (l = 7, a = 7/4, L = 1): moves 36, 28, 21, 15, 10; that keep a cut straight across
    our sky 22, 16, 11, 7, 4; the space of such cuts 14, 12, 10, 8, 6"""
    r = chain("slant" if m("c07") else None)
    OUT["chain"] = r
    return r == [(36, 22, 14), (28, 16, 12), (21, 11, 10), (15, 7, 8), (10, 4, 6)]


def c08():
    """exact: with all four sheets the boosts of the cuts that are left add up to just our own ten; with three walls
    to the fifteen: at each step the sharing's moves are the moves that are left"""
    import random
    G, cov, k = flat_sheets()
    rng = random.Random(8)
    ok = True
    for sheetset, want in (([1, 2, 3], 15), ([1, 2, 3, 0], 10)):
        alg = flat_moves(G, [cov[i] for i in sheetset])
        K = [[F(0)] * 9 for _ in range(9)]
        K[2][3] = K[3][2] = F(1)
        sp_, todo = Span(), [K]
        if m("c08"):
            alg = [A for A in alg if all(x == 0 for r in [A[0], A[1]] for x in r)]   # only turns and speeds
        while todo:                                    # the least set that holds K and all its carried copies
            A = todo.pop()
            if sp_.put(flat(A)):
                todo += [comm(B, A) for B in alg]
        ok &= len(sp_.rows) == want
    return ok


def c09():
    """z3: a sheet N.X = c that a boost keeps always runs through the cut's own face.  In the seven numbers of the
    face (one time) a spot with Y.Y = -1 and N.Y = c is always there: N like space, any c; N of no length, c on its
    side; N like time (a swelling sheet), |c| >= 1.  Three spots written down, and no real numbers break them"""
    import z3
    c, r, q = z3.Reals("c r q")
    s = z3.Solver()
    s.set("timeout", 20000)
    # N = (0,1): Y = (r, c), r^2 = 1 + c^2
    s.push(); s.add(r * r == 1 + c * c, z3.Or(-r * r + c * c != -1, 1 + c * c < 0)); a = s.check(); s.pop()
    # N = (1,1) of no length: N.Y = -Y0 + Y1 = c < 0: Y0 = (1 + c^2)/(-2c), Y1 = (1 - c^2)/(-2c)
    s.push()
    y0, y1 = (1 + c * c) / (-2 * c), (1 - c * c) / (-2 * c)
    s.add(c < 0, z3.Or(-y0 * y0 + y1 * y1 != -1, -y0 + y1 != (c if not m("c09") else -c), y0 <= 0))
    b = s.check(); s.pop()
    # N = (1,0): N.Y = -Y0 = c, |c| >= 1: Y1^2 = c^2 - 1
    s.push(); s.add(c * c >= 1, q * q == c * c - 1, -c * c + q * q != -1); d = s.check(); s.pop()
    return a == b == d == z3.unsat


def c10():
    """exact (sympy): a spot at distance r from the face is kept there by a pull with pull^2 = 1/L^2 + 1/(L sinh)^2, so
    its warmth is 1/(2 pi L sinh(r/L)); standing at our place, or anywhere at rest in 638's rooms, the pull is just
    1/L and the warmth nought"""
    import sympy as sp
    r, L, t = sp.symbols("r L t", positive=True)
    # clock's pace across the cut: ds^2 = -(L sinh(r/L))^2 dt^2 + dr^2 + ...
    pace = L * sp.sinh(r / L)
    pull = sp.diff(sp.log(pace), r)
    one = sp.simplify(pull**2 - 1 / L**2 - 1 / pace**2)
    k = sp.symbols("k1:5", positive=True)
    y = sp.symbols("y1:5", positive=True)
    Om = 1 + sum(a * b for a, b in zip(k, y))
    if m("c10"):
        Om = Om**2
    # at rest: pace 1/Om in the ruler dy^2/Om^2: pull^2 = Om^2 |grad ln Om|^2
    p2 = sp.simplify(Om**2 * sum(sp.diff(sp.log(Om), b) ** 2 for b in y) - sum(a**2 for a in k))
    return one == 0 and p2 == 0


def u_of(ds, rho, rho2, ch):
    return np.sqrt((1 + rho**2) * (1 + rho2**2)) * ch - rho * rho2 * np.cosh(ds)


def green(u, D):
    """a field's own unrest between two spots, up to a number: D = 3 or 4 light-like fields, 7 gravity's kind"""
    from scipy.special import hyp2f1
    if D == 3:
        return (u - 1) ** -3.0 + (u + 1) ** -3.0
    if D == 4:
        return (u - 1) ** -3.0 - (u + 1) ** -3.0
    return u ** (-float(D)) * hyp2f1(D / 2, (D + 1) / 2, D - 2.5, 1 / u**2)


def c11():
    """exact step by z3 + computed: the ground state is warm by the boost, once round = 2 pi.  (i) for boosts by an
    imaginary amount the two spots never meet: u >= 1 (z3, Cauchy's rule); (ii) so what a boosted watcher takes out
    against what he gives is e^(-2 pi w), on any path between: three fields, two paths"""
    import z3
    a, b, x, c = z3.Reals("a b x c")                   # a, b: rho's; x = sqrt((1+a^2)(1+b^2)); c = cos
    s = z3.Solver(); s.set("timeout", 20000)
    s.add(a > 0, b > 0, x > 0, x * x == (1 + a * a) * (1 + b * b), c <= 1, x - a * b * c < 1)
    one = s.check() == z3.unsat
    sig = np.linspace(-14, 14, 56001)
    h = sig[1] - sig[0]
    ok, turn = True, (2 * math.pi if not m("c11") else math.pi)
    for D in (3, 4, 7):
        for w in (0.4, 1.3):
            vals = []
            for th in (0.6, math.pi, 2 * math.pi - 0.6):
                z = sig - 1j * th
                g = green(u_of(z, 0.8, 1.1, 1.05).astype(complex), D)
                vals.append(np.sum(np.exp(-1j * w * z) * g) * h)
            ok &= max(abs(v - vals[0]) for v in vals) < 1e-7 * abs(vals[0])
            z = sig - 1j * 0.6
            back = np.sum(np.exp(1j * w * z) * green(u_of(z, 0.8, 1.1, 1.05).astype(complex), D)) * h
            ok &= abs(vals[0] / back - math.exp(-turn * w)) < 1e-6 * math.exp(-turn * w)
    return bool(one and ok)


def c12():
    """exact: places.  At one moment cosh(d/L) = -X.Y/L^2, one shortest way (record's 2 l arsinh(d/2l) comes out); in
    time not every two places have a straight way between them: -X.Y/L^2 < -1 has none, and two straight ways do it"""
    ok = True
    for d in (0.1, 1.7, 30.0):                         # two spots at one depth, d apart in our metres, l = 1
        ch = 1 + d * d / 2
        ok &= abs(math.acosh(ch) - 2 * math.asinh(d / 2)) < 1e-9 * max(1, d)
    X = e(0)
    c, s = F(5, 4), F(3, 4)
    Y = [-c, F(0), s] + [F(0)] * 6                     # -X.Y = -5/4
    p = -dot(X, Y)
    if m("c12"):
        p = -p
    Z = e(1)                                           # a halfway spot: -X.Z = 0 and -Z.Y = 0: both straight in time
    return ok and dot(Y, Y) == -1 and p < -1 and abs(dot(X, Z)) < 1 and abs(dot(Z, Y)) < 1


def c13():
    """computed + exact: cuts.  At one moment S.S' = cosh(gap/L): the gap is the shortest way between the faces; |S.S'|
    < 1 they cross at that angle.  In general two numbers, and the 36 give the 14 steps seven signs of each kind"""
    from scipy.optimize import minimize
    b = 0.9
    # faces in the bent room of one moment: X = (sqrt(1+|p|^2), p), S = e1, S' = cosh b e1 + sinh b e0
    def spot(p):
        return np.concatenate([[math.sqrt(1 + p @ p)], p])
    E = np.diag([-1.0] + [1] * 7)
    S2 = np.zeros(8); S2[1] = math.cosh(b); S2[0] = math.sinh(b)
    def dist(v):
        p = np.concatenate([[0.0], v[:6]])             # on the first face: X1 = 0
        q = v[6:12]
        # on the second: -sinh b X0 + cosh b X1 = 0
        t = math.tanh(b)
        x0 = math.sqrt((1 + q @ q) / (1 - t * t))
        Y = np.concatenate([[x0, t * x0], q])
        return math.acosh(max(1.0, -(spot(p) @ E @ Y)))
    rng = np.random.default_rng(1)
    best = min(minimize(dist, rng.normal(size=12) * 0.3, method="BFGS").fun for _ in range(3))
    gap = b if not m("c13") else 2 * b
    signs = [0, 0]
    T, S = e(0), e(2)
    for i in range(9):
        if i in (0, 2):
            continue
        for A in (T, S):
            q = dot(A, A) * dot(e(i), e(i))
            signs[q > 0] += 1
    return abs(best - gap) < 1e-3 and signs == [7, 7]


def c14():
    """exact + computed: carry a cut round a closed way in the bulk: it comes back boosted by (area)/L^2, and a way
    inside its face turns it by (area)/L^2.  The same way made of shifts of our own sky leaves nothing"""
    T, S, Y, W = e(0), e(2), e(1), e(3)
    small = bracket(biv(T, Y), biv(S, Y)) in (biv(T, S), [-x for x in biv(T, S)])
    turn = bracket(biv(S, Y), biv(S, W)) in (biv(Y, W), [-x for x in biv(Y, W)])
    # a big way: along the face's own clock for t1, out by d1, back at that distance, home
    t1, d1, n = 0.8, 1.1, 4000
    E3 = np.diag([-1.0, -1.0, 1.0])                    # numbers T, Y, S
    def spot(t, d):
        return np.array([math.cosh(d) * math.sin(t), math.cosh(d) * math.cos(t), math.sinh(d)])
    path = [spot(t1 * i / n, 0) for i in range(n + 1)] + [spot(t1, d1 * i / 200) for i in range(1, 201)] + \
        [spot(t1 * (1 - i / n), d1) for i in range(1, n + 1)] + [spot(0, d1 * (1 - i / 200)) for i in range(1, 201)]
    H = np.eye(3)
    for a, b in zip(path, path[1:]):                   # the plain carrying: two mirrors a step, the least move a to b
        s_ = a + b
        H = (np.eye(3) - 2 * np.outer(s_, s_ @ E3) / (s_ @ E3 @ s_)) @ (np.eye(3) + 2 * np.outer(a, a @ E3)) @ H
    boost = math.asinh(abs(H[2, 0]))
    area = t1 * math.sinh(d1) if not m("c14") else t1 * d1
    OUT["round way"] = (boost, t1 * math.sinh(d1))
    G, cov, k = flat_sheets()
    ten = flat_moves(G, cov)
    shifts = [A for A in ten if all(A[i][j] == 0 for i in range(2, 6) for j in range(2, 6))]
    still = len(shifts) == 4 and all(x == 0 for A in shifts for B in shifts for x in flat(comm(A, B)))
    return small and turn and still and abs(boost - area) < 2e-4 and abs(H[1] @ [0, 1, 0] - 1) < 1e-9


def c15():
    """z3 + sympy: no sheet that keeps the null rule stands still by the boost's clock with a nearest spot to the cut.
    V: the clock's pace on it; at a least V the sheet's own sum of slopes would have to be both >= 0 and < 0.  And
    V^-5 has no top anywhere.  The one with 22 moves (all spots at one distance) breaks the rule outright"""
    import sympy as sp
    import z3
    V, n, g2, H, lap = z3.Reals("V n g2 H lap")
    s = z3.Solver(); s.set("timeout", 20000)
    s.add(V > 0, n > 0, g2 == 0, n * n == 1 + V * V - g2, lap == 6 * V - H * n, lap >= 0)
    if not m("c15"):
        s.add(H * V >= 6 * n)                          # null rule: each way's bend at least the clock's, n/V
    first = s.check() == z3.unsat
    v, q = sp.symbols("v q", positive=True)            # q = |slope|^2 along the sheet
    laptop = 6 * v - 6 * (1 + v**2 - q) / v            # the most the sum of slopes can be
    w = -5 * v**-6 * laptop + 30 * v**-7 * q           # of V^-5, at least
    second = sp.simplify(w - 30 * v**-7) == 0
    rho = sp.symbols("rho", positive=True)             # X.S-size of the sheet with all spots at one distance
    kt, kh = sp.sqrt(rho**2 + 1) / rho, rho / sp.sqrt(rho**2 + 1)
    third = sp.simplify((kh - kt) * rho * sp.sqrt(rho**2 + 1)) == -1
    return first and second and third


def c16():
    """z3 + exact: in the theorem's bulk of five every straight cut that enters the bulk runs through our plane (moment
    at rest, plane at zeta = 1: upright cuts do, a ball x^2 + zeta^2 = R^2 does if R > 1, and else isn't in the bulk).
    In all eight an upright cut does part the two places of parallel planes, but then it meets each wall at a slant"""
    import z3
    R, x, z = z3.Reals("R x z")
    s = z3.Solver(); s.set("timeout", 20000)
    s.push(); s.add(R > 1, x * x == R * R - 1, x * x + 1 != R * R); a = s.check(); s.pop()
    s.push(); s.add(R > 0, R <= (1 if not m("c16") else 2), x * x + z * z == R * R, z > 1); b = s.check(); s.pop()
    k = [F(1, 7), F(4, 7), F(4, 7), F(4, 7)]
    D = F(3)
    S = [F(int(i == 0)) - k[0] * k[i] for i in range(4)]   # sideways part of the depth's own arrow
    here, there = F(0), S[0] * D
    return a == b == z3.unsat and here < there / 2 < there and all(w != 0 for w in S[1:])


def c17():
    """exact: a cut straight across our sky, outside and all, weighs just our own gravity: the outside four add up to
    G8/G4 = (2/15) a^3 l, so one nat for four of OUR least areas; 3/4 of it nearer than l, half nearer than 0.414 l"""
    import sympy as sp
    z, u, a, l = sp.symbols("z u a l", positive=True)
    c = 1 + z / l
    walls = 8 * a**3 * sp.integrate(sp.apart(u**2 / 2 * (1 + u) ** (-6 if not m("c17") else -7), u), (u, 0, sp.oo))
    alls = sp.simplify(2 * walls * sp.Integral(c**-3, (z, 0, sp.oo)).doit())
    near = 1 - sp.Integer(1 + 1) ** -2
    half = sp.simplify((1 + (sp.sqrt(2) - 1)) ** -2)
    f = sp.lambdify(u, 1 - 30 * sp.integrate(u**2 * (1 + u) ** -6, u) + 30 * sp.integrate(
        u**2 * (1 + u) ** -6, u).subs(u, 0))
    lo, hi = 0.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0.5 else (lo, mid)
    OUT["half within, walls (sum of steps)/a"] = lo
    return sp.simplify(alls - sp.Rational(2, 15) * a**3 * l) == 0 and near == sp.Rational(3, 4) and \
        half == sp.Rational(1, 2)


def c18():
    """computed: the amounts, in the record's numbers"""
    bitarea = 1 / (4 * LP2 * math.log(2))
    OUT["bits per m^2 across our sky"] = bitarea
    OUT["patch for N, m^2; radius"] = (NBITS / bitarea, math.sqrt(NBITS / bitarea / math.pi))
    OUT["N under the hole's width"] = [math.pi * r * r * bitarea / NBITS for r in RH]
    rows = []
    for l, l5 in zip(ELL, L5):
        for f in (1.5, 6.0):
            a = f * l5
            L = 1 / math.sqrt(1 / l**2 + 3 / a**2)
            l8 = (2 / 15 * a**3 * l * LP2) ** (1 / 6)
            rows.append((l, a, L, l8, L / l8, 0.6585 * L / l8, (L / l8) ** 6 / 4 / math.log(2)))
    OUT["l, a, L, l8, L/l8, farthest from a wall/l8, bits on a patch L^6"] = rows
    OUT["warmth at 1 m from the cut, K"] = HBAR * LIGHT / (2 * math.pi * KB)
    g = 2
    OUT["light's own share beyond 1 m, bits per m^2"] = g / (360 * math.pi) / math.log(2)
    OUT["N in light within, of 1 m^2, m"] = math.sqrt(g / (360 * math.pi) / math.log(2) / NBITS)
    x = [NBITS * math.log(2) * HBAR * LIGHT / (2 * math.pi * E) for E in EJ]
    OUT["least distance of a thing E with N from a cut; over r"] = [(a, a / r) for a, r in zip(x, RH)]
    ok = abs(bitarea / 1.381e69 - 1) < 2e-3 and all(0.5 < r[4] < 2.1 for r in rows)
    want = 2 / 3 if not m("c18") else 1.0
    return ok and all(abs(a / r - want) < 0.02 for a, r in zip(x, RH))


def c19():
    """exact: one cut's own number out of gravity's 36 is part(T, T).  Carried to 36 speeds at one spot it gives all
    36 parts; by light's ways alone 35"""
    c = [F(5, 4), F(3, 4)]
    ups = []
    for i in range(1, 8):
        for s in (1, -1):
            v = [F(0)] * 8
            v[0], v[i] = c[0], s * c[1]
            ups.append(v)
    for i, j in itertools.combinations(range(1, 8), 2):
        v = [F(0)] * 8
        v[0], v[i], v[j] = F(3, 2), F(1), F(1, 2)      # 9/4 - 1 - 1/4 = 1
        ups.append(v)
    ups.append([F(1)] + [F(0)] * 7)
    q = [(i, j) for i in range(8) for j in range(i, 8)]
    sq = lambda v: [v[i] * v[j] for i, j in q]
    allT = all(-v[0] ** 2 + sum(x * x for x in v[1:]) == -1 for v in ups)
    lights = []
    for i in range(1, 8):
        for s in (1, -1):
            v = [F(0)] * 8; v[0], v[i] = F(1), F(s); lights.append(v)
    for i, j in itertools.combinations(range(1, 8), 2):
        for s in (1, -1):
            v = [F(0)] * 8; v[0], v[i], v[j] = F(5), F(3), F(4 * s); lights.append(v)
    if m("c19"):
        ups = lights
    OUT["speeds needed"] = len(ups)
    return len(ups) == 36 == rank([sq(v) for v in ups]) and allT and rank([sq(v) for v in lights]) == 35


def c20():
    """exact: copies of our whole arrangement: 36 - 10 = 26 numbers; with the walls kept 15 - 10 = 5.  Two flat planes
    over one foot lie at one distance everywhere, l ln(ratio)"""
    r = chain()
    l1, l2 = 1.0, 3.0
    d = [math.acosh(1 + ((l1 - l2) ** 2 + x * x) / (2 * l1 * l2)) for x in (0.0, 0.5, 2.0)]
    want = (26, 5) if not m("c20") else (28, 5)
    return (r[0][0] - r[4][0], r[3][0] - r[4][0]) == want and abs(min(d) - math.log(3)) < 1e-12 and d[0] == min(d)


def c21():
    """computed: nowhere in 638's rooms is one farther from a wall than 0.658 L = 0.38 a (l >> a)"""
    rng = np.random.default_rng(3)
    th = math.acos(1 / math.sqrt(3))
    ct = 1 / math.tan(th)
    kv = np.ones(3) / math.sqrt(3)
    best = 0.0
    for _ in range(40000):
        y = rng.random(3) ** 2 * 10 ** rng.uniform(-2, 5)
        zeta = 1 + kv @ y
        # distance to wall i: asinh((sideways - cot)/zeta) + asinh(cot), sideways arrow of e_i off k
        d = []
        for i in range(3):
            ei = np.eye(3)[i]
            side = (ei - kv[i] * kv) / math.sin(th)
            d.append(math.asinh((side @ y - ct) / zeta) + math.asinh(ct))
        best = max(best, min(d))
    top = math.asinh(ct) if not m("c21") else 0.5
    OUT["farthest from a wall, in L and in a"] = (math.asinh(ct), math.asinh(ct) / math.sqrt(3))
    return best <= top + 1e-9 and best > 0.6


def c22():
    """exact: the cut's mirror (T and S both turned) swaps the halves, isn't one of the 36's carried moves (it turns
    time's sense) and leaves the boost itself alone"""
    J = [[F(int(i == j)) * (-1 if i in (0, 2) else 1) for j in range(9)] for i in range(9)]
    if m("c22"):
        J = [[F(int(i == j)) * (-1 if i in (2, 3) else 1) for j in range(9)] for i in range(9)]
    K = mat(biv(e(0), e(2)))
    X = [F(1, 2), F(5), F(1)] + [F(0)] * 6
    Y = app(J, X)
    swap = X[2] > abs(X[0]) and -Y[2] > abs(Y[0])
    return swap and det(J) == 1 and time_sign(J) == -1 and mul(J, K) == mul(K, J)


def c23():
    """exact: a sheet like our plane (bend 1/l) and its mirror stand at one distance L artanh(L/l) each from the cut
    at the moment of rest; each comes out of the white part and is in the black one after 2 R arcsin(L/l), R its own"""
    kl = 0.4
    c = kl / math.sqrt(1 - kl * kl)                    # N.X = c L
    d = math.asinh(c)
    R7 = math.sqrt(1 + c * c)
    t = R7 * math.asin(c / R7)
    # follow a thing at rest on the sheet: X = c N + R7 (cos s, sin s): X.T = R7 sin s reaches X.S = c
    s = math.asin(c / R7)
    ok = abs(d - math.atanh(kl)) < 1e-12 and abs(c / R7 - (kl if not m("c23") else 2 * kl)) < 1e-12
    ok &= abs(R7 * math.sin(s) - c) < 1e-12 and abs(t - R7 * math.asin(kl)) < 1e-12
    f = 6.0
    OUT["our plane so, without walls: distance over L5"] = [
        (a := f * l5, L := a / math.sqrt(3), L * math.atanh(L / l) / l5) [2] for l, l5 in zip(ELL, L5)]
    return ok


def boost_in(alg):
    """is there a boost among these moves (tr A^2 > 0)?  returns the strongest and how many leave it alone"""
    M = [np.array([[float(x) for x in r] for r in A]) for A in alg]
    if not M:
        return False, 0
    Q = np.array([[np.trace(A @ B) for B in M] for A in M])
    w, U = np.linalg.eigh(Q)
    if w[-1] < 1e-9:
        return False, 0
    B = sum(c * A for c, A in zip(U[:, -1], M))
    rows = np.array([(A @ B - B @ A).reshape(-1) for A in M])
    return True, len(M) - np.linalg.matrix_rank(rows, tol=1e-8)


def c24():
    """exact: two whole skies as the two sides.  Their boost has to leave our space's six moves alone.  Of the moves
    left by no sheet, one, two, three walls and our plane too, 10, 6, 3, 1, 1 do; a boost is among them for no wall,
    one, two, and with the third wall there is none: only the clock.  Such cuts: 6, 4, 2, none, none"""
    G, cov, k = flat_sheets()
    sixm, clock = six()
    if m("c24"):
        sixm = sixm[:2]                                # broken: only two shifts to be left alone
    got = []
    for j in range(5):
        alg = flat_moves(G, [cov[i] for i in [1, 2, 3, 0][:j]])
        rows = [sum((flat(comm(A, B)) for B in sixm), []) for A in alg]
        free = [[[sum(c * A[i][q] for c, A in zip(cs, alg)) for q in range(9)] for i in range(9)] for cs in
                nullspace(rows)]
        yes, keep = boost_in(free)
        got.append((len(free), yes, len(free) - keep if yes else 0))
    OUT["leave our space alone: moves, a boost among them, cuts"] = got
    ok = all(all(x == 0 for x in flat(comm(clock, B))) for B in sixm)
    return ok and got == [(10, True, 6), (6, True, 4), (3, True, 2), (1, False, 0), (1, False, 0)]


def c25():
    """exact: why.  In a shape at rest, a boost that parts whole skies, put together with the clock, is a shift along
    an outside direction (a bracket).  So the shape would be the same all along it, endlessly, and hold no wave at our
    place: gravity there wouldn't be ours"""
    G, cov, k = flat_sheets()
    _, clock = six()
    B = [[F(0)] * 9 for _ in range(9)]
    B[2][6], B[6][2] = G[6][6], F(1)                   # time with the first sideways direction
    if m("c25"):
        B = [[F(0)] * 9 for _ in range(9)]
        B[6][7], B[7][6] = 1 / G[6][6], -1 / G[7][7]   # broken: a turn of two outside ways: nothing comes of it
    C = comm(B, clock)
    shift = [[F(0)] * 9 for _ in range(9)]
    shift[6][0], shift[1][6] = F(1), 2 * G[6][6]
    allowed = all(sum(G[i][r] * B[r][j] for r in range(9)) == -sum(G[j][r] * B[r][i] for r in range(9))
                  for i in range(9) for j in range(9))
    return allowed and (C == shift or C == [[-x for x in r] for r in shift])


def c26():
    """exact (sympy) + the eight squares of signs: a field that feels no length doesn't see our plane or the
    walls at all.
    (i) one number, tied to the bend with 3/14: its law in ds^2 = dY^2/Om^2 is Om^5 times the flat one, whatever Om is;
    (ii) half a turn, weightless: the same with Om^(7/2) (the bend's part of its law is 7/2 slope of ln Om);
    (iii) gravity's wave does see them: 12/(L Om)^2 in every room"""
    import sympy as sp
    y = sp.symbols("y1:4")
    Om = sp.Function("Om")(*y)
    chi = sp.Function("chi")(*y)
    D = 8
    xi = sp.Rational(3, 14) if not m("c26") else 0
    def box(f):
        return sum(Om**D * sp.diff(Om ** (2 - D) * sp.diff(f, v), v) for v in y)
    sg = -sp.log(Om)
    R = -Om**2 * (2 * (D - 1) * sum(sp.diff(sg, v, 2) for v in y) + (D - 1) * (D - 2) * sum(
        sp.diff(sg, v) ** 2 for v in y))
    one = sp.simplify(box(Om**3 * chi) - xi * R * Om**3 * chi - Om**5 * sum(sp.diff(chi, v, 2) for v in y)) == 0
    p = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2)]
    def kr(*a):
        out = np.eye(1)
        for x in a:
            out = np.kron(out, x)
        return out
    g = []
    for q in range(4):
        g += [kr(*[p[2]] * q, p[0], *[p[3]] * (3 - q)), kr(*[p[2]] * q, p[1], *[p[3]] * (3 - q))]
    sl = np.array([.3, -1.1, .7, .2, .9, -.4, .5, 1.3])
    left = sum(g[i] @ (0.25 * sum(((i == b) * sl[c] - (i == c) * sl[b]) * g[b] @ g[c] for b in range(8)
                                  for c in range(8))) for i in range(8))
    two = np.allclose(left, 3.5 * sum(sl[c] * g[c] for c in range(8)))
    k = sp.symbols("k1:4", positive=True)
    room = 1 + sum(a * b for a, b in zip(k, y))
    three = sp.simplify(room**3 * sum(sp.diff(room**-3, v, 2) for v in y) - 12 * sum(a**2 for a in k) / room**2) == 0
    return bool(one and two and three)


def c27():
    """exact + computed: for such a field the boost that parts whole skies, time with the depth, is in each room one of
    the 36 but for a part L/l: depth's arrow = (L/l) x (the bend's own way) + sideways, and the sideways boost keeps
    the room's shape"""
    k = [F(1, 7), F(4, 7), F(4, 7), F(4, 7)]
    side = [F(int(i == 0)) - k[0] * k[i] for i in range(4)]
    keep = sum(a * b for a, b in zip(side, k)) == 0 and sum(x * x for x in side) == 1 - k[0] ** 2
    rows = [(f * l5 / math.sqrt(3)) / l for l, l5 in zip(ELL, L5) for f in (1.5, 6.0)]
    OUT["part of that boost outside the 36"] = rows
    top = 1e-16 if not m("c27") else 1e-21
    return keep and all(r < top for r in rows)


def c28():
    """computed: with our plane in, the boost across our sky orders the sharing between depths as well: gravity's wave
    from our plane to a place 2 l down, summed over all its weights, is warm by just 2 pi, on two paths"""
    from scipy.special import kv
    h, Z = 0.1, 20
    z = h * np.arange(-200, 201)
    f, fe = (np.abs(z) + 1) ** -1.5, (np.abs(np.r_[z[0] - h, z, z[-1] + h]) + 1) ** -1.5
    V = (fe[2:] + fe[:-2] - 2 * f) / f / h**2
    w, U = np.linalg.eigh(np.diag(2 / h**2 + V) - np.diag(np.ones(400) / h**2, 1) - np.diag(np.ones(400) / h**2, -1))
    if w.min() < -1e-9:
        return False
    sel = np.arange(0, 401, 5)
    ms, am = np.sqrt(np.clip(w[sel], 1e-6, None)), (U[200] * U[220])[sel]
    sig = np.linspace(-20, 20, 16001)
    def F2(zz):
        r = np.sqrt((0.8**2 + 1.1**2 + 0.3 - 2 * 0.8 * 1.1 * np.cosh(zz)).astype(complex))
        return sum(c * q * kv(1, q * r) / r for c, q in zip(am, ms))
    ok, turn = True, (2 * math.pi if not m("c28") else 6.0)
    for om in (0.5, 1.2):
        v = [np.trapezoid(np.exp(-1j * om * q) * F2(q), sig) for q in (sig - 1.0j, sig - 4.0j)]
        back = np.trapezoid(np.exp(1j * om * (sig - 1.0j)) * F2(sig - 1.0j), sig)
        OUT.setdefault('two paths, odds', []).append((abs(v[1] / v[0] - 1), abs(v[0] / back / math.exp(-turn * om) - 1)))
        ok &= abs(v[0] - v[1]) < 1e-4 * abs(v[0]) and abs(v[0] / back / math.exp(-turn * om) - 1) < 1e-3
    return bool(ok)


def ent(nu):
    a, b = nu + 0.5, np.where(nu - 0.5 > 1e-13, nu - 0.5, 1e-300)
    return float(np.sum(a * np.log(a) - b * np.log(b)))


def gapshare(xs, n, g, wide, kind):
    """what all at depth <= 0 (our plane and beyond) shares with all deeper than g, for one wave of ours with g x (its
    number) = xs; n steps in the gap; kind: "free" (feels no length), "gravity" (l = 1), "hand" (half a turn)"""
    h, M = g / n, int(wide * n)
    z = h * np.arange(-M, M + 1)
    A, C, B = slice(0, M + 1), slice(M + 1, M + n), slice(M + n, None)
    out = []
    if kind == "hand":                                 # one-way steps, light pairs: one field of two hands
        off = np.ones(2 * M) * 0.5j / h
        for x in xs:
            H = np.diag(off, 1) - np.diag(off, -1) + np.diag((-1.0) ** np.arange(2 * M + 1)) * x / g
            w, U = np.linalg.eigh(H)
            U = U[:, w < 0]
            t = 0.0
            for s_, i in ((1, A), (1, B), (-1, C)):
                nu = np.clip(np.linalg.eigvalsh(U[i] @ U[i].conj().T), 1e-14, 1 - 1e-14)
                t -= s_ * float(np.sum(nu * np.log(nu) + (1 - nu) * np.log(1 - nu)))
            out.append(t)
        return np.array(out)
    V = 0 * z
    if kind == "gravity":
        f, fe = (np.abs(z) + 1) ** -1.5, (np.abs(np.r_[z[0] - h, z, z[-1] + h]) + 1) ** -1.5
        V = (fe[2:] + fe[:-2] - 2 * f) / f / h**2
    w, U = np.linalg.eigh(np.diag(2 / h**2 + V) - np.diag(np.ones(2 * M) / h**2, 1) - np.diag(np.ones(2 * M) / h**2, -1))
    for x in xs:
        o = np.sqrt(np.clip(w, 0, None) + (x / g) ** 2)
        X, P = (U / o) @ U.T / 2, (U * o) @ U.T / 2
        t = 0.0
        for s_, i in ((1, A), (1, B), (-1, C)):
            Lc = np.linalg.cholesky(X[i, i])
            t += s_ * ent(np.sqrt(np.clip(np.linalg.eigvalsh(Lc.T @ P[i, i] @ Lc), 0.25, None)))
        out.append(t)
    return np.array(out)


XS = np.array([.05, .15, .3, .5, .75, 1, 1.4, 2, 3, 4, 5.5])


def kappa(g, kind, power=2, wide=8):
    """share per our volume x gap^3 (power 2); steps 12 and 24 in the gap, carried to endless"""
    x = np.r_[0, XS]
    norm = {0: 1 / math.pi, 1: 1 / (2 * math.pi), 2: 1 / (2 * math.pi**2)}[power]
    v = []
    for n in (12, 24):
        I = gapshare(XS, n, g, wide, kind)
        head = 0.0 if power else I[0]
        v.append(np.trapezoid(np.r_[head, XS**power * I], x) * norm)
    return 2 * v[1] - v[0]


def c29():
    """computed: how much our plane and all beyond it shares with all deeper than g, at rest, per volume of our sky:
    kappa/g^3.  A field that feels no length: 1.3e-3 (print's number, recalled: 1.31e-3), whatever the plane does;
    the weightless half-turn field its own; gravity's wave, five kinds, for three gaps in l"""
    free = kappa(1.0, "free")
    hand = 2 * kappa(1.0, "hand")                      # in five directions four letters: two of these
    OUT["kappa: no length; half-turn weightless"] = (free, hand)
    grav = {g: kappa(g, "gravity") for g in (0.1, 1.0, 5.0, 20.0)}
    OUT["kappa: gravity's wave, one kind, at g/l"] = grav
    def heavy(w):                                      # the hand with a weight w (in hbar/(c g)), flat depth
        x = np.r_[0, XS]
        v = [np.trapezoid(np.r_[0, XS**2 * gapshare(np.sqrt(XS**2 + w * w), n, 1.0, 8, "hand")], x) / math.pi**2
             for n in (12, 24)]
        return 2 * v[1] - v[0]
    OUT["hand's share left at weight 1 and 2"] = (heavy(1) / hand, heavy(2) / hand)
    need = NBITS * math.log(2)
    OUT["side of the cube of our sky that shares N with all deeper than g, in g: gravity at l; hand"] = (
        (need / (5 * grav[1.0])) ** (1 / 3), (need / hand) ** (1 / 3))
    want = 1.31e-3 if not m("c29") else 2.6e-3
    return abs(free / want - 1) < 0.08 and grav[1.0] > free > grav[20.0]


def c30():
    """exact: which of gravity's 36 parts the cuts answer for, one number a cut, part(T, T): cuts at all speeds
    in 8, 7, 6, 5,
    4 directions give 36, 28, 21, 15, 10.  It is no map from move to part: all cuts through one spot have boosts that
    make only 28 of the bulk's 36 moves, not 36"""
    c, s_ = F(5, 4), F(3, 4)
    got = []
    for n in (8, 7, 6, 5, 4):
        vs = [[F(1)] + [F(0)] * (n - 1)]
        for i in range(1, n):
            for sg in (1, -1):
                v = [F(0)] * n; v[0], v[i] = c, sg * s_; vs.append(v)
        for i, j in itertools.combinations(range(1, n), 2):
            if m("c30") and i == 1:
                continue                               # broken: no speeds slantwise to the first direction
            v = [F(0)] * n; v[0], v[i], v[j] = F(3, 2), F(1), F(1, 2); vs.append(v)
        got.append(rank([[v[i] * v[j] for i in range(n) for j in range(i, n)] for v in vs]))
    here = [i for i in range(9) if i != 1]             # directions at the spot e(1)
    cuts = [biv(e(0), e(i)) for i in here[1:]]
    cuts += [biv(add(e(0), e(i), c, s_), e(j)) for i, j in itertools.permutations(here[1:], 2)]
    r = rank(cuts)
    return got == [36, 28, 21, 15, 10] and r == 28


def c31():
    """computed: what a thing may add to the share, at most 2 pi (energy x distance to the cut)/hbar c; N asks for
    87 J m.  And the lattice's numbers against print's (recalled): three directions 0.0397 and, half-turn, 0.0722; four
    5.54e-3"""
    need = NBITS * math.log(2) * HBAR * LIGHT / (2 * math.pi)
    OUT["energy x distance for N, J m; bits per J m"] = (need, NBITS / need)
    k3, k3h, k4 = kappa(1.0, "free", 0, 16), kappa(1.0, "hand", 0, 16), kappa(1.0, "free", 1)
    OUT["lattice against print"] = (k3, k3h, k4)
    w = 0.0722 if not m("c31") else 0.0361
    return abs(need / 87.2 - 1) < 0.01 and abs(k3h / w - 1) < 0.12 and abs(k4 / 5.54e-3 - 1) < 0.1


def c32():
    """exact + computed: the shortest way at one moment in 638's own shape, walls and plane in.  Between two spots of our
    sky d apart it arches off all the sheets into a room and is 2 L asinh(d/2L); light along it takes pi/2 times d/c.
    To the place of a parallel plane at depth D: L acosh(1 + D^2/(2 L^2 (1 + D/l)))"""
    k = np.array([1, 4, 4, 4]) / 7.0                   # L = 1, l = 7
    ok = True
    for d in (0.5, 20.0, 3000.0):
        R = math.sqrt(d * d / 4 + 1)
        th0 = math.atan2(1, d / 2)
        t = np.linspace(th0, math.pi - th0, 200001)
        x, zeta = d / 2 - R * np.cos(t), R * np.sin(t)
        y = np.outer(zeta - 1, k)                      # off the sheets along the bend's own way: all four y >= 0
        Om = 1 + y @ (k if not m("c32") else k / 2)
        step = np.sqrt(np.diff(x) ** 2 + (np.diff(y, axis=0) ** 2).sum(1))
        ok &= y.min() > -1e-9 and abs(np.sum(step / ((Om[1:] + Om[:-1]) / 2)) / (2 * math.asinh(d / 2)) - 1) < 1e-4
    ok &= abs(step.sum() / d - math.pi / 2) < 1e-3
    D = 5.0                                            # the plane at depth D: sideways D sqrt(1 - 1/49), zeta = 1 + D/7
    ok &= abs(1 + (D * D * (48 / 49) + (D / 7) ** 2) / (2 * (1 + D / 7)) - (1 + D * D / (2 * (1 + D / 7)))) < 1e-12
    rows = []
    for l, l5 in zip(ELL, L5):
        for f_ in (1.5, 6.0):
            L = f_ * l5 / math.sqrt(3)
            rows.append((l, f_, 2 * L * math.asinh(1 / (2 * L)), L * math.acosh(1 + l * l / (4 * L * L))))
    OUT["l, a/l5, 1 m of our sky by the bulk's ruler, a plane at depth l by it (m)"] = rows
    return bool(ok)


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21,
          c22, c23, c24, c25, c26, c27, c28, c29, c30, c31, c32]


def table():
    """EMPTY36-902.tsv: the chain of 638's sheets"""
    names = ["no sheet (the empty bulk)", "one wall", "two walls", "three walls", "three walls and our plane"]
    c24()
    rows = zip(names, chain(), OUT["leave our space alone: moves, a boost among them, cuts"], (36, 28, 21, 15, 10))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "EMPTY36-902.tsv"), "w") as f:
        f.write("what is there\tof the empty bulk's 36 moves are left\tkeep a cut across our sky\tsuch cuts, numbers\t"
                "leave our space alone\ta boost parts whole skies\tsuch cuts, numbers\tof gravity's 36 parts answered "
                "for\n")
        for n, a, b, p in rows:
            f.write("\t".join(map(str, (n, *a, b[0], "yes" if b[1] else "no", b[2], p))) + "\n")


def main():
    global MUT
    import time
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    bad = 0
    if mode == "--tsv":
        table()
        return 0
    if mode in ("", "--selftest"):
        t0 = time.time()
        for f in CHECKS:
            t = time.time()
            r = bool(f())
            bad += not r
            print(f"{f.__name__} {'ok  ' if r else 'FAIL'} {time.time() - t:5.1f}s  {' '.join(f.__doc__.split())}")
        print(f"{len(CHECKS) - bad}/{len(CHECKS)} hold, {time.time() - t0:.0f} s")
        for k, v in OUT.items():
            print("  ", k, "=", v)
    if mode in ("", "--mutants"):
        t0, caught = time.time(), 0
        for f in CHECKS:
            MUT = f.__name__
            try:
                r = bool(f())
            except Exception:
                r = False
            caught += not r
            if r:
                print("NOT CAUGHT", f.__name__)
        MUT = None
        print(f"{caught}/{len(CHECKS)} broken copies caught, {time.time() - t0:.0f} s")
        bad += caught != len(CHECKS)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
