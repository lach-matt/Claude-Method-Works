#!/usr/bin/env python3
"""law_sums_752.py -- item 752, first half: is gravity in the bulk exactly Einstein's?  The sums behind LAW-SUMS-752.md.

Units: the mouth's radius r_h = 1 where not said otherwise; l5 is the bulk's least length; the law is written as
L = R + alpha GB + beta L3 + a R^2 + b Ric^2, or F(phi) R - (Z/2)(d phi)^2.  "Front" = the fastest part of a wave.

COMPUTED HERE (exact unless said): 1 to 12, 14 and 15; 13 and 16 are estimates.
  1  the two extra Lovelock terms of eight dimensions, folded over the three walls: what is left in five.
  2  fronts in eight dimensions: a gravity wave ends alpha, a hole drawn out through the depth ends beta.
  3  a term b Ric^2 (or a R^2): its top-order fronts are light's, and Gauss-Bonnet has no top-order part to be seen.
  4  the cubic member of the towers (five dimensions): top-order fronts on the empty hole; signs; and plain Riem^3.
  5  F(phi) R: every front keeps light's cone, as long as F isn't nought and the field is ordinary.
  6  F(phi) R read in rescaled lengths is Einstein's law with ordinary matter: no way through while F > 0 (round).
  7  a mouth's pull is the same in both lengths.
  8  a five-dimensional way through in a law with one cone: F = 1 - p^2 turns its sign at the throat.
  9  that law's cold hole: whole in four dimensions, a bad point in five; no other still face in five has k = 0.
  10 the way through of 8 falls apart by itself: its own growing round wave.
  11 Gauss-Bonnet: a mouth's pull, the throat's price, and that no measurement on our plane could see it.
  12 a tower with regular holes: cold at one size only, alpha = r_h^2/2, and light in it never turns (R'' = 0).
  13 how large the quantum corrections are at the mouth.
  14 what a small fixed correction does to a cold mouth: k = 2 sqrt(share).
  15 a mouth of one size that takes in E: by how much gravity's strength at its face has to fall.
  16 a massive graviton: the range it needs against the range that is seen.
READ (in the record, not worked again): r_h/l5 = 1.5e9, the two mouths, ell, the writes (HOLD-736, COLD-748); the walls'
  reach of 1.5 to 6 l5 (BOUNCE-8D-727); the vacuum's 1e-31 to 2e-27 of the need (HOLD-736); the cold mouth's 1e-48 to
  1e-55 (COLD-748); the heavy field's 3 to 10 TeV (LIGHT-664, BORN-675); fronts in five (gb_cone.py).
RECALLED (no search made): the cubic density of Myers and Robinson (tested here in 4), the heat-kernel number 1/180, the
  static family with a massless field in 9, the bounds on a graviton's mass.
ASSUMED: round and still shapes in 6 to 12; thin walls with reach a alike in 1; first order in alpha and beta in 1.
Never used: a Cauchy horizon (484).  In 12 only the outside down to the face is looked at.

python3 law_sums_752.py [--selftest | --mutants]
"""
import itertools
import math
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

RATIO = 1.5e9                                   # r_h / l5 (READ)
RH, ELL = (8.5e-18, 2.1e-16), (6.67e-10, 1.0607e-5)
WRITE = (3.7e25, 9.3e28)
STANDS = (1e-48, 1e-55)


# ---------------------------------------------------------------------------------------------- double forms (1, 2)
def matchings(s):
    if not s:
        yield []
        return
    a, rest = s[0], s[1:]
    for i, b in enumerate(rest):
        for m in matchings(rest[:i] + rest[i + 1:]):
            yield [(a, b)] + m


def lovelock(k, K, dirs):
    """L_k of a pair-diagonal curvature over the directions dirs: 2^k k! times the sum over disjoint pairs"""
    tot = 0
    for s in itertools.combinations(dirs, 2 * k):
        for m in matchings(list(s)):
            p = 1
            for a, b in m:
                p = p * K[(a, b)]
            tot = tot + p
    return 2 ** k * math.factorial(k) * tot


def merge(I, J):
    """sign and union of two sorted index tuples, 0 if they meet"""
    if set(I) & set(J):
        return 0, None
    inv = sum(1 for a in I for b in J if a > b)
    return (-1) ** inv, tuple(sorted(I + J))


def wedge(A, B):
    out = {}
    for (I, J), x in A.items():
        for (P, Q), y in B.items():
            s, U = merge(I, P)
            if s:
                u, V = merge(J, Q)
                if u:
                    out[(U, V)] = out.get((U, V), 0) + s * u * x * y
    return {k: v for k, v in out.items() if v != 0}


def trace(A):
    return sum(v for (I, J), v in A.items() if I == J)


def one_form(M):
    n = len(M)
    return {((i,), (j,)): M[i][j] for i in range(n) for j in range(n) if M[i][j] != 0}


def front_form(xi, t, s, R, eta, al, be):
    """second variation at top order of R + al GB + be L3, between the shakings t and s (mixed indices)"""
    n = len(eta)
    X = one_form([[xi[i] * xi[j] * eta[j] for j in range(n)] for i in range(n)])
    T = one_form([[t[i][j] * eta[j] for j in range(n)] for i in range(n)])
    S = one_form([[s[i][j] * eta[j] for j in range(n)] for i in range(n)])
    base = wedge(wedge(T, X), S)
    q = trace(base)
    if al != 0 or be != 0:
        b1 = wedge(base, R)
        q += 4 * al * trace(b1)
        if be != 0:
            q += 12 * be * trace(wedge(b1, R))
    return q


def sym(n, i, j):
    M = [[0] * n for _ in range(n)]
    M[i][j] = M[j][i] = 1
    return M


def diag_ricci(g, X):
    """Christoffels and a function for the Ricci tensor (lower) of a diagonal metric"""
    n = len(X)
    G = [[[(sp.diff(g[i] if i == j else 0, X[m]) + sp.diff(g[i] if i == m else 0, X[j])
            - sp.diff(g[j] if j == m else 0, X[i])) / (2 * g[i]) for m in range(n)] for j in range(n)]
         for i in range(n)]

    def ric(j, m):
        return sum(sp.diff(G[i][j][m], X[i]) - sp.diff(G[i][j][i], X[m])
                   + sum(G[i][i][q] * G[q][j][m] - G[i][m][q] * G[q][j][i] for q in range(n)) for i in range(n))
    return G, ric


# --------------------------------------------------------------------------------------------------------- the checks
def c1(mut=False):
    """the fold: alpha_5 = 10 (alpha_8 + 54 beta_8/a^2), first order"""
    # the curvature of Om(z)^2 (g5 + dz^2), Om on one z: pair by pair, against a direct reckoning
    r, z, th, ps, t, ph, z2, z3 = sp.symbols("r z th ps t ph z2 z3", positive=True)
    f, Om = 1 - 1 / r ** 2, 1 + z / 3 + z ** 2 / 5
    g = [-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2, r ** 2 * sp.sin(th) ** 2 * sp.sin(ps) ** 2, 1, 1, 1]
    X = [t, r, th, ps, ph, z, z2, z3]
    gh = [Om ** 2 * c for c in g]
    at = {r: sp.Rational(3), z: sp.Rational(1, 2), th: sp.Rational(1), ps: sp.Rational(1), ph: 0}

    def sect(a, b):                              # K^ab_ab of a diagonal metric, two directions
        ga, gb, s = gh[a], gh[b], 0
        s -= (sp.diff(gb, X[a], 2) + sp.diff(ga, X[b], 2)) / 2
        s += (sp.diff(ga, X[b]) ** 2 / ga + sp.diff(ga, X[a]) * sp.diff(gb, X[a]) / ga) / 4
        s += (sp.diff(gb, X[a]) ** 2 / gb + sp.diff(gb, X[b]) * sp.diff(ga, X[b]) / gb) / 4
        s -= sum(sp.diff(ga, X[c]) * sp.diff(gb, X[c]) / gh[c] for c in range(8) if c not in (a, b)) / 4
        return sp.N((s / (ga * gb)).subs(at), 25)
    k5 = {(0, 1): Fr(3, 81)}
    for i in (2, 3, 4):
        k5[(0, i)] = k5[(1, i)] = Fr(-1, 81)
    for i, j in itertools.combinations((2, 3, 4), 2):
        k5[(i, j)] = Fr(1, 81)
    ph1 = sp.diff(sp.log(Om), z)
    S0 = (ph1 ** 2 / 2).subs(at)
    Sz = (sp.diff(ph1, z) - ph1 ** 2 / 2).subs(at)
    O2 = (Om ** 2).subs(at)
    worst = 0
    for a, b in itertools.combinations(range(8), 2):
        kb = k5.get((a, b), Fr(0))
        want = (sp.Rational(kb.numerator, kb.denominator) - sum(Sz if c == 5 else S0 for c in (a, b))) / O2
        worst = max(worst, abs(float(sect(a, b) - want)))
    # integrals over the depth: Om = 1/(1 + sum |z|/a), a = 1: int Om^n = 8/((n-1)(n-2)(n-3))
    I = lambda n: Fr(8, (n - 1) * (n - 2) * (n - 3))
    wall = Fr(0) if mut else -6 * 4 * Fr(1, 2)            # the walls' own bend: three walls, int Om^3 on each
    lap = 3 * I(4) + wall                                  # int Om^2 (lap phi); (grad phi)^2 = 3 Om^2
    beta = -18 * (lap + 3 * I(4))                          # three L2(four of five) x L1(the other four directions)
    byparts = 18 * 3 * I(4)                                # the same by parts
    ok = worst < 1e-18 and I(6) == Fr(2, 15) and beta == byparts and beta / I(4) == 54 and I(4) / I(6) == 10
    return ok, "in five dimensions is left alpha_5 = %s (alpha_8 + %s beta_8/a^2): one number of the two (exact at " \
        "first order; curvature checked pair by pair to %.0e)" % (I(4) / I(6), beta / I(4), worst)


def c2(mut=False):
    """eight dimensions: the wave and the drawn-out hole"""
    n, eta = 8, (-1,) + (1,) * 7
    # a plane wave: l = dt - dx ; profile over six directions, trace nought
    ll, prof = [1, 1] + [0] * 6, (2, 1, -1, -2, 1, -1)
    l_up = [ll[i] * eta[i] for i in range(n)]
    R = {}
    for a, b in itertools.combinations(range(n), 2):
        for c, d in itertools.combinations(range(n), 2):
            v = 0
            for i, h in enumerate(prof):
                m = [1 if q == i + 2 else 0 for q in range(n)]
                v += h * (ll[a] * m[b] - m[a] * ll[b]) * (l_up[c] * m[d] - m[c] * l_up[d])
            if v:
                R[((a, b), (c, d))] = v
    al, be, w, y = sp.symbols("alpha beta w y")
    res = {}
    for pr in ((2, 3), (4, 5)):
        t = sym(n, *pr)
        q = sp.expand(front_form([-w, -1] + [0] * 6, t, t, R, eta, al, be))
        others = 0
        for i, j in itertools.combinations_with_replacement(range(2, n), 2):
            if (i, j) != pr:
                s = sym(n, i, j) if i != j else [[1 if (p, q2) == (i, i) else 0 for q2 in range(n)] for p in range(n)]
                others += abs(front_form([-3, -1] + [0] * 6, t, s, R, eta, 1, 1))
        res[pr] = (sp.factor(q), others)
    q1, q2 = res[(2, 3)][0], res[(4, 5)][0]
    fan = q1.has(al) and q2.has(al) and not q1.has(be) and not q2.has(be) and res[(2, 3)][1] == res[(4, 5)][1] == 0
    # against the plain part (w^2 - 1), the two sit on opposite sides
    base1, base2 = q1.subs(al, 0), q2.subs(al, 0)
    side = sp.simplify(((q1 - base1) / base1 * (w ** 2 - 1)) / ((q2 - base2) / base2 * (w ** 2 - 1)))
    # the hole of five dimensions times flat depth: m/r^4 = y
    K = {p: 0 for p in itertools.combinations(range(n), 2)}
    K[(0, 1)] = 3 * y
    for i in (2, 3, 4):
        K[(0, i)] = K[(1, i)] = -y if not mut else 3 * y
    for i, j in itertools.combinations((2, 3, 4), 2):
        K[(i, j)] = y if not mut else 3 * y                # the mutant: a bulk with no tide in it
    solves = all(lovelock(3, K, [d for d in range(n) if d != a]) == 0 for a in range(n))
    top = 1 + 3 * be * lovelock(2, K, [0, 1, 2, 3, 4])      # goes with the depth part of the front
    bot = 1 + 3 * be * lovelock(2, K, [1, 2, 3, 4, 5])      # goes with the clock part
    v2 = sp.factor(top / bot)
    good = sp.simplify(v2 - (1 + 216 * be * y ** 2) / (1 - 72 * be * y ** 2)) == 0
    return fan and side == -1 and solves and good, \
        "a wave leaves alpha alone to be seen, off light's cone both ways (ratio %s), beta silent; on the drawn-out " \
        "hole v^2 = %s, not 1 for any beta but 0" % (side, v2)


# --------------------------------------------------------------------------------- top-order fronts in five (3, 4)
D5 = 5
ETA = np.array([-1, 1, 1, 1, 1])


def ein(s, *a):
    return np.einsum(s, *a, optimize=True)


def riem(k1, k2, k3):
    R = np.zeros((D5,) * 4, dtype=np.int64)
    K = {(0, 1): k1}
    for i in (2, 3, 4):
        K[(0, i)] = K[(1, i)] = k2
    for i, j in itertools.combinations((2, 3, 4), 2):
        K[(i, j)] = k3
    for (a, b), v in K.items():
        R[a, b, a, b] = R[b, a, b, a] = v
        R[a, b, b, a] = R[b, a, a, b] = -v
    return R


def ric(R):
    return ein("acbc->ab", R)


def shake(xi, t):
    A = ein("b,c,ad->abcd", xi, xi, t) + ein("a,d,bc->abcd", xi, xi, t) - ein("a,c,bd->abcd", xi, xi, t) \
        - ein("b,d,ac->abcd", xi, xi, t)
    return ein("abcd,c,d->abcd", A, ETA, ETA)


def ric2(A, B):
    return int(ein("ab,ba->", ric(A), ric(B)))


def rr(A, B):
    return int(np.trace(ric(A)) * np.trace(ric(B)))


def riem2(A, B):
    return int(ein("abcd,cdab->", A, B))


def riem3(A, B, C):
    return int(ein("abcd,cdef,efab->", A, B, C))


def z5(A, B, C, c21=21):
    """56 times the cubic density of Myers and Robinson (recalled), one factor from each"""
    a, b, c = [ein("acbd,c,b->acbd", R, ETA, ETA) for R in (A, B, C)]             # R_a^c_b^d
    s = 56 * int(ein("acbd,cedf,eafb->", a, b, c))
    p, q, o = ric(A), ric(B), ric(C)
    tp, tq, to = (int(np.trace(v)) for v in (p, q, o))
    s += c21 * int(ein("abcd,cdab->", A, B)) * to - 72 * int(ein("abcd,cdeb,ea->", A, B, o))
    s += 120 * int(ein("abcd,ca,db->", A, q, o)) + 144 * int(ein("ab,bc,ca->", p, q, o))
    return s - 132 * int(ein("ab,ba->", p, q)) * to + 15 * tp * tq * to


def shakings(w):
    """a front along the sphere at speed w: the ten shakings across it, whole numbers"""
    xi = np.array([-w, 0, 1, 0, 0])
    e = [np.array([-1, 0, w, 0, 0])] + [np.eye(D5, dtype=np.int64)[i] for i in (1, 3, 4)]
    ts = []
    for i, j in itertools.combinations_with_replacement(range(4), 2):
        t = np.outer(e[i], e[j])
        ts.append(t + t.T if i != j else t)
    return [shake(xi, t) for t in ts]


def top_matrix(form, w, R0=None):
    d = shakings(w)
    M = [[0] * 10 for _ in range(10)]
    for i in range(10):
        for j in range(i, 10):
            fac = (d[i], d[j]) if R0 is None else (R0, d[i], d[j])
            M[i][j] = M[j][i] = sum(form(*p) for p in itertools.permutations(fac))
    return M


W = sp.symbols("w")


def top_poly(form, R0=None, deg=8):
    xs = list(range(2, 3 + deg))
    ms = [top_matrix(form, x, R0) for x in xs]
    return sp.Matrix(10, 10, lambda i, j: sp.interpolate([(x, m[i][j]) for x, m in zip(xs, ms)], W))


def only_null(p):
    p = sp.factor(p)
    return p != 0 and sp.simplify(p / (W ** 2 - 1) ** (sp.degree(p, W) // 2)).is_number


def c3(mut=False):
    c = 3 if mut else 4
    gb = lambda A, B: riem2(A, B) - c * ric2(A, B) + rr(A, B)
    silent = all(v == 0 for w in (2, 3, 7) for row in top_matrix(gb, w) for v in row)
    d1, d2 = top_poly(ric2).det(), top_poly(lambda A, B: 7 * ric2(A, B) + rr(A, B)).det()
    rank_rr = sp.Matrix(top_matrix(rr, 3)).rank()
    # the empty mouth: Ric = 0 makes both terms and their first change nought
    hole = riem(3, -1, 1)
    empty = not ric(hole).any()
    k, b = sp.symbols("k b", positive=True)               # k = the front's square, the plain waves' form k (1 + b k)
    ap = sp.apart(1 / (k * (1 + b * k)), k)
    ghost = sp.limit(ap * k, k, 0) == 1 and sp.limit(ap * (k + 1 / b), k, -1 / b) == -1
    return silent and only_null(d1) and only_null(d2) and rank_rr == 1 and empty and ghost, \
        "with b Ric^2 in the law every top-order front is light's (det ~ (w^2-1)^%d), Gauss-Bonnet has no part there, " \
        "R^2 shakes 1 of 10; the empty mouth solves both; b brings a second wave of the wrong sign" % (
            sp.degree(d1, W) // 2)


def c4(mut=False):
    dens = lambda A, B, C: z5(A, B, C, 20 if mut else 21)
    k1, k2, k3, r = sp.symbols("k1 k2 k3 r", positive=True)
    mons = [(i, j, 3 - i - j) for i in range(4) for j in range(4 - i)]
    pts = [(1, 2, 3), (2, -1, 1), (3, 1, -2), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1),
           (1, 1, 1), (2, 1, 0), (1, -1, 2)]
    A = sp.Matrix([[p[0] ** a * p[1] ** b * p[2] ** c for a, b, c in mons] for p in pts])
    y = sp.Matrix([dens(*(riem(*p),) * 3) for p in pts])
    c = A[:, :].solve_least_squares(y)
    dl = sum(c[i] * k1 ** a * k2 ** b * k3 ** q for i, (a, b, q) in enumerate(mons))
    f = sp.Function("f")(r)
    act = r ** 3 * dl.subs({k1: -f.diff(r, 2) / 2, k2: -f.diff(r) / (2 * r), k3: (1 - f) / r ** 2})
    whole = sp.simplify(sp.euler_equations(act, f, r)[0].lhs) == 0      # its round, still sum is a pure edge term
    hole = riem(3, -1, 1)
    I5 = np.eye(5, dtype=np.int64)
    s = lambda i, j: np.outer(I5[i], I5[j]) + np.outer(I5[j], I5[i])

    def strength(t, xi):
        d = shake(np.array(xi), t)
        sq = sum(int(ETA[i]) * xi[i] ** 2 for i in range(5))
        return sp.Rational(sum(dens(*p) for p in itertools.permutations((hole, d, d))), sq)
    one = all(strength(s(3, 4), (-w, p, q, 0, 0)) == -2304 * q * q
              for w, p, q in ((2, 0, 1), (5, 2, 3), (1, 3, 1), (3, 1, 0)))
    # the whole ten by ten: each entry is a number times (w^2 - 1)^(1 + half the count of u's), so null fronts only
    top = top_poly(dens, hole, 8)
    us = [2, 1, 1, 1, 0, 0, 0, 0, 0, 0]
    cone = top.rank() == 9 and all(sp.cancel(top[i, j] ** 2 / (W ** 2 - 1) ** (2 + us[i] + us[j])).is_number
                                   for i in range(10) for j in range(10))
    other = all(strength(s(1, 3), (-w, 0, q, 0, 0)) == 1152 * q * q for w, q in ((2, 1), (3, 2), (5, 3)))
    simple = sp.factor(top_poly(riem3, hole, 10).det())
    bad = sp.simplify(simple / ((W ** 2 + 1) ** 4 * (3 * W ** 2 + 1))).is_polynomial(W)
    return whole and one and other and cone and bad, \
        "the towers' cubic member keeps light's cone at top order on the empty hole, but two kinds of shaking get " \
        "strengths of opposite sign, -2 to 1, growing with the square of their waves along the sphere and nought " \
        "straight in; plain Riem^3 has fronts with v^2 = -1 and -1/3: no waves"


def c5(mut=False):
    # the change of the curvature under a shaking t across xi: Ric ~ xi^2 t + xi xi h (scale and sign fixed by one entry)
    xi = np.array([-3, 1, 2, 0, 0])
    n2 = int((xi * xi * ETA).sum())
    proj = lambda v: n2 * v - int((xi * ETA * v).sum()) * xi
    vs = [proj(np.eye(5, dtype=np.int64)[i]) for i in range(5)]
    t = np.outer(vs[1], vs[3]) + np.outer(vs[3], vs[1]) + np.outer(vs[4], vs[4])
    h = int((np.diag(t) * ETA).sum())
    got = ein("ab,b->ab", ric(shake(xi, t)), ETA)
    want = -(n2 * t + h * np.outer(xi, xi))
    lin = bool((got == want).all())
    F, Fp, Z, q, w = sp.symbols("F Fp Z q w")              # q = xi^2
    kin = Z * q + (w ** 2 if mut else 0)                    # the mutant: a field with a speed of its own
    two = sp.Matrix([[3 * F * q / 16, Fp * q / 2], [Fp * q / 2, -kin / 2]])
    det = sp.factor((-F * q / 4) ** 9 * two.det())
    ok = lin and sp.simplify(det / q ** 11).has(q, w) is False and sp.simplify(
        det - (F * q) ** 9 / 4 ** 9 * q ** 2 * (3 * F * Z + 8 * Fp ** 2) / 32) == 0
    return ok, "F(phi) R: det = (front^2)^11 F^9 (3 F Z + 8 F'^2)/(32 4^9): every front is light's; only at F = 0 is " \
        "there no front at all to speak of"


def c6(mut=False):
    lam = sp.symbols("lam")
    R, F = sp.Function("R")(lam), sp.Function("F")(lam)
    p = sp.Rational(1, 2) if mut else sp.Rational(2, 3)    # lengths^2 stretched by F^p
    dl = lambda f: sp.diff(f, lam) / F ** p
    Rt = F ** (p / 2) * R
    left = -3 * dl(dl(Rt)) / Rt * F ** (2 * p)
    right = -3 * sp.diff(R, lam, 2) / R - sp.diff(F, lam, 2) / F + sp.Rational(4, 3) * (sp.diff(F, lam) / F) ** 2
    same = sp.simplify(left - right) == 0
    # the law on a ray: F R_kk = T_kk + Z phi'^2 + F''  ->  R~_kk = (T_kk + Z phi'^2)/F + (4/3)(F'/F)^2 >= 0 for F > 0
    T, F0, F1, F2, G = sp.symbols("T F0 F1 F2 G", positive=True)
    Rkk = (T + F2) / F0
    meets = T / F0 + sp.Rational(4, 3) * (F1 / F0) ** 2
    sq = sp.simplify(Rkk - F2 / F0 + sp.Rational(4, 3) * (F1 / F0) ** 2 - meets) == 0
    return same and sq, "in stretched lengths light meets T/F + (4/3)(F'/F)^2, never below nought while F > 0: a " \
        "sphere of light that closes can't open again, by any such law, f(R) included (exact, round)"


def c7(mut=False):
    A, B, O, Ap, Op, e = sp.symbols("A B O Ap Op e", positive=True)
    old = sp.sqrt(B / A) * Ap / 2
    new = sp.sqrt((B if mut else B / O) / (O * A)) * (O * Ap + Op * A) / 2       # clocks O A, true lengths B/O
    d = sp.simplify(new - old - Op / (2 * O) * sp.sqrt(A * B))
    edge = sp.limit(sp.sqrt(e * e), e, 0) == 0              # A and B go as the distance from the face
    return d == 0 and edge, \
        "the pull in stretched lengths differs by (O'/2 O) sqrt(A B), nought at a face: the same pull in both"


XX = sp.symbols("x")


def round_law(N, C, R, phi, xi_inv, n):
    """for ds^2 = -N dt^2 + C dx^2 + R^2 dOm_n and F = 1 - p^2: the four equations of (F/2) Ric - (xi_inv/2)(dp)^2,
    mixed: F G - DD F + box F - xi_inv (dp dp - (dp)^2/2), and xi_inv box p - p Ric"""
    D = lambda f: sp.diff(f, XX)
    a, b = D(N) / (2 * N), D(C) / (2 * C)
    acc = D(a) + a ** 2 - a * b
    rt = -(acc + n * a * D(R) / R) / C
    rx = -(acc + n * (D(D(R)) / R - b * D(R) / R)) / C
    ro = (n - 1) / R ** 2 - (D(D(R)) / R + (n - 1) * (D(R) / R) ** 2 + (a - b) * D(R) / R) / C
    Rs = rt + rx + n * ro
    F = 1 - phi ** 2
    hs = lambda s: (a * D(s) / C, (D(D(s)) - b * D(s)) / C, D(R) / R * D(s) / C)
    box = lambda s: hs(s)[0] + hs(s)[1] + n * hs(s)[2]
    h, dp2 = hs(F), D(phi) ** 2 / C
    kin = (-dp2 / 2, dp2 / 2, -dp2 / 2)
    return [F * (q - Rs / 2) - h[i] + box(F) - xi_inv * kin[i] for i, q in enumerate((rt, rx, ro))] \
        + [xi_inv * box(phi) - phi * Rs], (rt, rx, ro)


def formula_holds(n):
    """the three round Ricci formulas against the metric itself, for any N, C, R of x"""
    t, th, ps, ph = sp.symbols("t th ps ph")
    N, C, R = (sp.Function(q)(XX) for q in "NCR")
    ang = [1, sp.sin(th) ** 2, sp.sin(th) ** 2 * sp.sin(ps) ** 2][:n]
    g = [-N, C] + [R ** 2 * q for q in ang]
    rc = diag_ricci(g, [t, XX, th, ps, ph][:n + 2])[1]
    got = round_law(N, C, R, sp.Integer(0), 1, n)[1]
    return all(sp.simplify(rc(i, i) / g[i] - got[i]) == 0 for i in range(3))


def c8(mut=False):
    x = XX
    a, b, w = 1, sp.Rational(2, 5), 1
    Xf = x / sp.sqrt(x ** 2 + w ** 2)
    W4 = (a + b * Xf) ** (sp.Rational(2) if mut else sp.Rational(4, 3))
    phi = (a - b * Xf) / (a + b * Xf)
    eqs = round_law(W4, W4, sp.sqrt(W4 * (x ** 2 + w ** 2)), phi, sp.Rational(16, 3), 3)[0]
    import mpmath as mp
    mp.mp.dps = 50
    fast = [sp.lambdify(x, e, "mpmath") for e in eqs]
    worst = max(float(abs(q(mp.mpf(v)))) for q in fast for v in ("-1.4", "0.3", "2"))
    be, u, e = sp.symbols("beta u e", positive=True)
    Fsign = sp.simplify((1 - ((1 - be * u) / (1 + be * u)) ** 2) - 4 * be * u / (1 + be * u) ** 2) == 0
    # what is felt far off: g_tt = -(1 - s/x^2), X = +-(1 - w^2/(2 x^2)), e = w^2/x^2
    slope = lambda sgn: sp.simplify(sp.diff(((1 + sgn * be * (1 - e / 2)) / (1 + sgn * be)) ** sp.Rational(4, 3), e)
                                    .subs(e, 0))
    pulls = sp.simplify(slope(1) + 2 * be / (3 * (1 + be))) == 0 \
        and sp.simplify(slope(-1) - 2 * be / (3 * (1 - be))) == 0
    # the throat's least size when ours pulls like an empty mouth of radius 1: w^2 = 1.5 (1 + beta)/beta
    sizes = []
    for bv in (0.3, 0.9, 0.988):
        w2 = 1.5 * (1 + bv) / bv
        xs = np.sinh(np.linspace(-12, 12, 200001)) * math.sqrt(w2)
        R = ((1 + bv * xs / np.sqrt(xs ** 2 + w2)) / (1 + bv)) ** (2 / 3) * np.sqrt(xs ** 2 + w2)
        sizes.append("%s: %.2f r_h, %.1f, %.0e" % (bv, R.min(), ((1 + bv) / (1 - bv)) ** (2 / 3),
                                                    ((1 - bv) / (1 + bv)) ** 2))
    return formula_holds(3) and worst < 1e-30 and Fsign and pulls, \
        "ds^2 = (a + b X)^(4/3) (-dt^2 + dx^2 + (x^2 + w^2) dOm^2), X = x/sqrt(x^2 + w^2), p = (a - bX)/(a + bX) " \
        "solves it (to %.0e); F has the sign of x; ours pulls, theirs pushes; b/a: throat, colour, G there over " \
        "ours: %s" % (
            worst, "; ".join(sizes))


def c9(mut=False):
    x = XX
    f = (1 - 1 / x) ** 2
    eqs = round_law(f, 1 / f, x, 1 / (x - 1), sp.Integer(6), 2)[0]
    four = all(sp.simplify(e) == 0 for e in eqs) and formula_holds(2)
    cold = sp.diff(f, x).subs(x, 1) == 0
    # five: the same member shrinks where 1 + X -> 0: size ~ (1 + X)^(2/3) |x|
    y = sp.symbols("y", positive=True)                      # y = 1/x^2, 1 - X = 1 - (1 + y)^(-1/2) ~ y/2
    lead = sp.limit((1 - 1 / sp.sqrt(1 + y)) / y, y, 0)
    power = 1 - 2 * (sp.Rational(1, 2) if mut else sp.Rational(2, 3))     # size ~ |x|^power
    # the whole still family: size^2 ~ X^(1 - g - 4c/3) at its face, c^2 = 9 (1 - g^2)/32
    g = sp.symbols("g", real=True)
    roots = sp.solve(sp.Rational(9, 32) * (1 - g ** 2) - (sp.Rational(3, 4) * (1 - g)) ** 2, g)
    clock = [sp.simplify(2 * q - (1 - q)) for q in roots]    # g_tt ~ X^(3g - 1) there: 2 = plain hole, 0 = no face
    return four and cold and lead == sp.Rational(1, 2) and power == -sp.Rational(1, 3) \
        and set(roots) == {1, sp.Rational(1, 3)} and sorted(clock) == [0, 2], \
        "in four dimensions this law has a whole cold hole, in empty space but for its field; in five its likeness " \
        "shrinks to a point as |x|^(-1/3); of the family only the plain hole and the way through are whole"


def c10(mut=False):
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    x, k = sp.symbols("x kappa", positive=True)
    # background in stretched lengths: size^3 = x (x^2 + 1), clock^2 = X^(2/3), field p ln X with kappa p^2 = 4/3
    R = (x * (x ** 2 + 1)) ** sp.Rational(1, 3)
    e2 = R ** 2 / (x ** 2 + 1)
    ph = sp.sqrt(sp.Rational(4, 3) / k) / (x * (x ** 2 + 1))
    a1 = sp.diff(sp.log(e2), x) / 2
    # the plain law on the background, and the reply that the shaking calls up
    R1 = sp.diff(R, x)
    bg = sp.simplify(3 * a1 * R1 / R + 3 * R1 ** 2 / R ** 2 - 3 * e2 / R ** 2 - k * ph ** 2 / 2) == 0
    q1 = sp.simplify(sp.diff(R * ph / sp.diff(R, x), x) + 2 * e2 * ph / sp.diff(R, x) ** 2) == 0
    pull = sp.simplify(4 * k * e2 * ph ** 2 / (3 * sp.diff(R, x) ** 2))
    form = sp.simplify(pull - 16 / ((x ** 2 + 1) * (3 * x ** 2 + 1) ** 2)) == 0
    fr = sp.simplify(3 * sp.diff(R, x) / R - (3 * x ** 2 + 1) / (x * (x ** 2 + 1))) == 0
    pot = 0.0 if mut else 16.0

    def end(Om):
        x0 = 1e-3
        v0 = Om ** 2 - pot
        fun = lambda s, Y: [Y[1], -(3 * s * s + 1) / (s * (s * s + 1)) * Y[1]
                            + (Om ** 2 - pot / ((s * s + 1) * (3 * s * s + 1) ** 2)) * Y[0]]
        so = solve_ivp(fun, (x0, 40.0), [1 + v0 * x0 ** 2 / 4, v0 * x0 / 2], rtol=1e-9, atol=1e-12)
        return so.y[0][-1] * math.exp(-Om * 40)
    try:
        Om = brentq(end, 0.3, 3.0, xtol=1e-6)
    except ValueError:
        return False, "no growing round wave"
    clocks = math.sqrt(3) / Om
    return bg and q1 and form and fr and 1.26 < Om < 1.28, \
        "it has a round wave that grows e-fold in w/%.3f: %.2f clocks or more, whole at the throat; nothing holds it" \
        % (Om, clocks)


def c11(mut=False):
    r, al, m = sp.symbols("r alpha m", positive=True)
    s = -1 if mut else 1
    y = sp.Function("y")(r)
    yp = sp.solve(sp.diff(y + 2 * s * al * y ** 2 - m / r ** 4, r), sp.diff(y, r))[0]
    fp = -2 * r * y - r ** 2 * yp
    k = sp.simplify((r / 2 * fp).subs(y, 1 / r ** 2).subs(m, r ** 2 + 2 * s * al))
    good = sp.simplify(k - r ** 2 / (r ** 2 + 4 * al)) == 0
    need = RATIO ** 2 / 4
    seen = [RH[i] ** 2 / 4 / ELL[i] ** 2 for i in (0, 1)]
    return good and 5e17 < need < 6e17 and max(seen) < 1e-15, \
        "an empty mouth's pull is r^2/(r^2 + 4 alpha): cold only for alpha without end; at the throat's price alpha = " \
        "-r^2/4 = -%.1e l5^2 it has no end itself; on our plane that alpha moves gravity by %.0e and %.0e" % (
            need, seen[0], seen[1])


def c12(mut=False):
    r, al, m, lam = sp.symbols("r alpha m lam", positive=True)
    f = 1 - (m / r ** 4 if mut else m / (r ** 4 + al * m)) * r ** 2     # h = y/(1 - al y) = m/r^4; the mutant: plain law
    u = sp.symbols("u", positive=True)
    num = sp.numer(sp.together(f.subs(r, sp.sqrt(u))))
    disc = sp.factor(sp.discriminant(num, u))
    sols = [q for q in sp.solve(disc, al) if q != 0]
    if not sols:
        return False, "no cold size"
    al0 = sols[0]
    u0 = sp.solve(num.subs(al, al0), u)[0]
    ratio = sp.simplify(al0 / u0)
    # light straight in: with clocks and lengths tied (g_tt g_rr = -1) R is its own even measure: R'' = 0
    straight = sp.diff(lam, lam, 2) == 0
    return ratio == sp.Rational(1, 2) and straight, \
        "cold at r_h^2 = 2 alpha and at no other size: alpha = %.1e l5^2; and R runs evenly along light, so nothing " \
        "in such a hole turns a sphere of light" % (RATIO ** 2 / 2)


def c13(mut=False):
    p = 2 if mut else 3
    xh = math.sqrt(72) / RATIO ** 2                         # bend at the face in the bulk's least lengths
    c1l = 16 * math.pi * math.sqrt(math.pi) / (180 * (4 * math.pi) ** 2.5)   # alpha from one heavy field, l5^3 M
    walls = [xh * c1l / a for a in (6.0, 1.5)]              # M = 1/reach
    l5 = [q / RATIO for q in RH]
    M5 = [1.97327e-16 / q for q in l5]                      # GeV
    heavy = [xh * c1l * 1e4 / M for M in M5]                # 10 TeV
    light = 8 * math.pi * 1.2e-4 / RATIO ** p               # one bulk field without mass, READ stress 1.2e-4
    need = [xh / math.sqrt(72) * 4 * s for s in (1.0,)][0]  # natural alpha = l5^2 against alpha = r^2/4
    ok = 3e-18 < xh < 4e-18 and 8e-4 < c1l < 9e-4 and 5e-22 < walls[0] < walls[1] < 3e-21 and 1e-31 < light < 1e-29 \
        and min(light, *heavy) / STANDS[0] > 1e15 and 1e-18 < need < 2e-18
    return ok, "share of the mouth's own bend: a leftover of l5's size %.1e; one field in the walls %.0e to %.0e; the " \
        "heavy field at 10 TeV %.0e, %.0e; one light bulk field %.0e.  A cold mouth stands 1e-48 to 1e-55.  Of what " \
        "holds the way open the first is %.1e" % (xh, walls[0], walls[1], heavy[0], heavy[1], light, need)


def c14(mut=False):
    d = sp.symbols("d", positive=True)
    u = sp.symbols("u", positive=True)
    f = (1 - u) ** 2 - d * u                                # u = 1/R^2, cold for d = 0, d = share of extra weight
    ut = min(sp.solve(f, u), key=lambda q: float(q.subs(d, 0.01)))
    k = sp.simplify((-u * sp.diff(f, u)).subs(u, ut))
    lead = sp.limit(k / (d if mut else sp.sqrt(d)), d, 0)
    if lead != 2:
        return False, "k doesn't go as the root"
    none = [q for q in sp.solve(f.subs(d, sp.Rational(-1, 100)), u) if q.is_real]
    shares = (1e-31, 2.1e-21)                               # the smallest and the largest that B8 leaves (13)
    ks = [2 * math.sqrt(q) for q in shares]
    may = [64 / T for T in WRITE]
    digits = [-math.log10(q) for q in shares] + [-math.log10(q) for q in STANDS]
    return not none and ks[0] / may[0] > 1e8, \
        "left out of the balance, a share s warms the face to k = 2 sqrt(s): %.0e to %.0e, where a write stands %.0e " \
        "to %.0e; with the other sign there's no face.  Einstein's law gives the first %d to %d digits of 'cold', of " \
        "%d to %d" % (ks[0], ks[1], may[0], may[1], math.floor(digits[1]), math.floor(digits[0]), digits[2], digits[3])


def c15(mut=False):
    n = 4 if mut else 5
    r, G = sp.symbols("r G", positive=True)
    M = r ** (n - 3) / G                                    # weight, up to a number
    A = r ** (n - 2)
    T = 1 / r
    c = sp.simplify(sp.diff(M, r) / (T * sp.diff(A / G, r)))   # dM = c T d(A/G)
    dS = sp.simplify(M / (c * T) / (A / G))                 # weight E more at one size: d(F A)/(F A)
    grow = 1 + dS
    return grow == sp.Rational(5, 2) and 2 ** 0.5 > 1.41, \
        "at one size, taking in E more, F has to go up %s times (gravity's strength at the face down to %s); under " \
        "Einstein's law the mouth widens 1.41 times instead" % (grow, 1 / grow)


def c16(mut=False):
    seen = 1e-16 if mut else 1e16                           # metres, recalled
    f = [seen / q for q in RH]
    return min(f) > 1e30, "a graviton heavy enough to matter at the mouth reaches no further than it: short by " \
        "%.0e and %.0e against what is seen" % (f[0], f[1])


CHECKS = [("1 fold", c1), ("2 eight", c2), ("3 squares", c3), ("4 towers", c4), ("5 one cone", c5), ("6 no way", c6),
          ("7 pull", c7), ("8 way", c8), ("9 cold", c9), ("10 falls", c10), ("11 GB", c11), ("12 regular", c12),
          ("13 quantum", c13), ("14 warms", c14), ("15 one size", c15), ("16 massive", c16)]


def run(mut=False):
    good = 0
    for n, f in CHECKS:
        try:
            ok, text = f(mut)
        except Exception as ex:
            ok, text = False, "raised %s: %s" % (type(ex).__name__, ex)
        good += (not ok) if mut else ok
        if mut:
            print("  mutant %-12s %s" % (n, "caught" if not ok else "NOT CAUGHT"))
        else:
            print("  [%s] %s: %s" % ("ok" if ok else "FAIL", n, text))
    print("%s: %d/%d" % ("mutants caught" if mut else "checks", good, len(CHECKS)))
    return good == len(CHECKS)


if __name__ == "__main__":
    if "--time" in sys.argv:
        import time
        for n, f in CHECKS:
            t0 = time.time()
            f()
            print(n, round(time.time() - t0, 2))
        sys.exit(0)
    if "--mutants" in sys.argv:
        sys.exit(0 if run(True) else 1)
    if "--selftest" in sys.argv:
        sys.exit(0 if run() and run(True) else 1)
    run()
