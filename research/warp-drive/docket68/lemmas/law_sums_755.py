#!/usr/bin/env python3
"""law_sums_755.py -- item 755, M's second paragraph: gravity as the shape of space alone, and the one light cone (328)
binding the README only.  The sums behind LAW-SUMS-755.md.

Units: a mouth or throat of radius r = 1 where not said otherwise.  The law is L = R - 12 lam + alpha GB in five
dimensions (lam = Lambda/6, nought or below in our bulk).  x = alpha/r^2.  v = how fast the sphere's radius grows with
true length.  N = the clocks' rate.  E = 3 pi r^2 c^4/(8 G5), a mouth's energy.  A clock is r/c.

COMPUTED HERE (exact unless said; 13, 19 and 21 use READ figures):
  1  gravity's fronts at an empty hole, from the law's own top order (all 15 parts, own code): three speeds round the
     hole, light's own speed straight in and out.
  2  at the face the pull k alone sets them: k^2, 2 k^2 - 1, 3 - 2 k^2.  The window for alpha, the most speed, the
     way out in clocks.
  3  the reduced law for still round shapes (checked against the full curvature by its field equations).
  4  no still empty way through for any alpha: the sign of p_r = N (r/v)(1 + v^2 - 2 lam r^2).
  5  the draw a still throat or a cold face needs is 2E/r for every alpha.
  6  the jump of slope in empty space: for alpha > 0 never; for alpha < 0 it can't rest, and runs off e-fold.
  7  position n on the law's other branch (alpha > 0): the join rises and falls back.
  8  alpha < 0 and a sheet of ordinary matter at the throat: what it weighs, when it falls apart, when it would stand.
  9  alpha < 0: the least empty hole, and what a mouth may weigh.
 10  gravity's own speed through a throat, against light's.
 11  a mouth that is being fed: how far gravity's edge lies from light's edge.
 12  when gravity's wave gets ahead of light from afar: nearer than 2 sqrt|alpha| to a light body; never at an empty
     hole inside the window of 2 (computed).
 13  what 201's definition fixes: alpha alone, or one tie between two numbers.
 14  one more term (cubic): a still, empty, weightless way at one size, and its motion isn't fixed.
 15  a corridor that opens all along its length at once: r r'' = tau/tau_c - 1 - r'^2; an ordinary field does it; bill.
 16  waves are counted: out in n clocks costs write/n in energy.  What growing or running mouths would cost.
 17  gravity exactly turned at position n: the join costs nothing at any size, and the law leaves its motion open.
 18  a wall is a pull along less a pull across: tension between two planes counts the wrong way.
 19  the walls' pull against the corridor's need: how many times too much, and what it would hold.
 20  the walls' pull, the constant and the bend add to nought over the hidden directions.
 21  the room the README needs as plain light of energy E.
 22  alpha < 0: a smooth, still way with energy and null energy nowhere below nought (one found by search).
 23  the number that lets it stand open leaves two of gravity's waves at the throat without a real speed.
 24  how slowly such a way can fall apart, and what that costs.
READ (in the record): r_h/l5 = 1.5e9, the mouths, ell, the writes (COLD-748, HOLD-736); a = 1.53 to 6 l5 and
  G8 = (2/15) a^3 G5 (MAGNET-SUMS-754); N = 2.5e28 bits; the wall field's weight, 0.8 of the bulk's scale (MAGNET-754).
ASSUMED: round shapes; thin sheets; in 14 that the cubic law acts on round shapes as its one function says.
Never used: a Cauchy horizon (484).

python3 law_sums_755.py [--selftest | --mutants]
"""
import itertools
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")            # one process, one thread
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402

RATIO = 1.5e9                                            # r_h / l5 (READ)
RH, ELL = (8.5e-18, 2.1e-16), (6.67e-10, 1.0607e-5)      # m (READ)
WRITE = (3.7e25, 9.3e28)                                 # clocks (READ)
HBARC = 3.1615e-26                                       # J m
BITS = 2.5e28


# --------------------------------------------------------------------------------------------- tools
def levi(n):
    e = np.zeros((n,) * n)
    for p in itertools.permutations(range(n)):
        s = 1
        for i in range(n):
            for j in range(i + 1, n):
                if p[i] > p[j]:
                    s = -s
        e[p] = s
    return e


EPS = levi(5)
ETA = np.diag([-1.0, 1, 1, 1, 1])


def riemann(K, flux=0.0):
    """R[a,b,c,d] = R_ab^cd in a frame, pair by pair; flux: the part R_0i^1i of light falling in"""
    R = np.zeros((5,) * 4)

    def put(a, b, c, d, val):
        for (p, q, s) in ((a, b, 1), (b, a, -1)):
            for (u, w, t) in ((c, d, 1), (d, c, -1)):
                R[p, q, u, w] += s * t * val
    for (a, b), k in K.items():
        put(a, b, a, b, k)
    if flux:
        for i in (2, 3, 4):
            put(0, i, 1, i, flux)
            put(1, i, 0, i, -flux)
    return R


def symbol(xi, R, al):
    """the law's top order as a 15 x 15 table: P(t)^a_b = d3(t xi xi) + alpha d5(t xi xi R)"""
    xi = np.array(xi, float)
    up = ETA @ xi
    pairs = [(i, j) for i in range(5) for j in range(i, 5)]
    d3 = np.einsum("acdxy,befxy->acdbef", EPS, EPS) / 2 * -1
    d5R = np.einsum("acdgh,befij,ghij->acdbef", EPS, EPS, R) * -1
    core = np.einsum("acdbef,d,f->acbe", d3 + al * d5R, xi, up)
    out = np.zeros((15, 15))
    for n, (i, j) in enumerate(pairs):
        t = np.zeros((5, 5))
        t[i, j] = t[j, i] = 1
        P = np.einsum("acbe,ce->ab", core, t @ ETA)
        P = P @ ETA
        out[:, n] = [P[a, b] for a, b in pairs]
    return out


def free(xi, R, al, tol=1e-9):
    """how many shakings run free on this front, beyond the five that are only coordinates"""
    s = np.linalg.svd(symbol(xi, R, al), compute_uv=False)
    return int((s < tol * s[0]).sum()) - 5


def hole(x, m=None):
    """f, slope and the pair curvatures of the empty hole with f(1) = 0, at radius r"""
    m = 1 + 2 * x if m is None else m

    def at(r):
        q = math.sqrt(1 + 8 * x * m / r ** 4) if x else 1.0
        y = m / r ** 4 if not x else (q - 1) / (4 * x)
        yp = -4 * m / r ** 5 / q
        ypp = 20 * m / r ** 6 / q + 4 * m / r ** 5 * (-16 * x * m / r ** 5) / q ** 3
        f, f1 = 1 - r * r * y, -2 * r * y - r * r * yp
        f2 = -2 * y - 4 * r * yp - r * r * ypp
        K = {(0, 1): -f2 / 2}
        for i in (2, 3, 4):
            K[(0, i)] = K[(1, i)] = -f1 / (2 * r)
        for i, j in ((2, 3), (2, 4), (3, 4)):
            K[(i, j)] = y
        return f, f1, q, K
    return at


# --------------------------------------------------------------------------------------------- checks
def c1(mut=False):
    good, note = True, []
    for x in (-0.03, 0.08):
        for r in (1.0, 1.4):
            f, f1, q, K = hole(x)(r)
            A = 1 / q ** 2 if not mut else 1 / q
            R = riemann(K)
            for c, n in ((3 - 2 * A, 2), (A, 2), (2 * A - 1, 1)):
                good = good and free((math.sqrt(c), 0, 1, 0, 0), R, x) == n
            good = good and free((1, 0, 1, 0, 0), R, x) == 0 and free((1, 1, 0, 0, 0), R, x) == 5
            note.append("%.3f" % A)
    good = good and free((1, 0, 1, 0, 0), riemann(hole(0)(1.2)[3]), 0) == 5
    return good, "round an empty hole gravity's fronts run at squared speeds 3 - 2A (two), A (two), 2A - 1 (one), A = " \
        "1/q^2 (%s at the four places tried); straight in and out all five run at light's" % ", ".join(note)


def c2(mut=False):
    x, r, m = sp.symbols("x r m", positive=True)
    k = 1 / (1 + (2 if mut else 4) * x)
    q2 = 1 + 8 * x * (1 + 2 * x)                         # m = r^2 + 2 alpha at a face
    same = sp.simplify(1 / q2 - k ** 2) == 0
    lo, hi = (math.sqrt(2 / 3) - 1) / 4, (math.sqrt(2) - 1) / 4
    ks = [1 / (1 + 4 * hi), 1 / (1 + 4 * lo)]
    way = [64.3 / q for q in ks]
    fast = max(3 - 2 * ks[0] ** 2, 2 * ks[1] ** 2 - 1)
    ok = same and abs(ks[0] ** 2 - .5) < 1e-12 and abs(ks[1] ** 2 - 1.5) < 1e-12 and abs(fast - 2) < 1e-12
    return ok, "at the face A = k^2.  All have a real speed only for %.4f < alpha/r^2 < %.4f: k from %.3f to %.3f, " \
        "speeds below %.3f of light's, and the way out lasts %.0f to %.0f clocks instead of 64" % (
            lo, hi, ks[0], ks[1], math.sqrt(fast), way[1], way[0])


def c3(mut=False):
    s, al, lam = sp.symbols("l alpha lam")
    N, r = sp.Function("N")(s), sp.Function("r")(s)
    v = r.diff(s)
    Kt, Kn, Ki, Kj = -N.diff(s, 2) / N, -N.diff(s) * v / (N * r), -v.diff(s) / r, (1 - v ** 2) / r ** 2

    def K(a, b):
        return Kt if (a, b) == (0, 1) else Kn if a == 0 else Ki if a == 1 else Kj
    P2 = list(itertools.combinations(range(5), 2))
    R = 2 * sum(K(*p) for p in P2)
    GB = 8 * sum(K(*p) * K(*q) for p, q in itertools.combinations(P2, 2) if not set(p) & set(q))
    full = N * r ** 3 * (R + al * GB - 12 * lam)
    F = r ** 2 * v + (2 if mut else 4) * al * (v - v ** 3 / 3)
    short = 3 * (2 * N.diff(s) * F + 2 * N * r * (1 + v ** 2) - 4 * lam * N * r ** 3)
    d = sp.expand(full - short)

    def euler(X, q):
        a, b, c = sp.symbols("a b c")
        Y = X.subs(q.diff(s, 2), c).subs(q.diff(s), b).subs(q, a)
        back = {a: q, b: q.diff(s), c: q.diff(s, 2)}
        e = Y.diff(a).subs(back) - Y.diff(b).subs(back).diff(s) + Y.diff(c).subs(back).diff(s, 2)
        return sp.simplify(sp.expand(e.doit()))
    return euler(d, N) == 0 and euler(d, r) == 0, \
        "still round shapes: L = 3 [2 N' F + 2 N r (1 + v^2) - 4 lam N r^3], " \
        "F = r^2 v + 4 alpha (v - v^3/3); it gives the full law's equations"


def c4(mut=False):
    r, al, lam, f, v = sp.symbols("r alpha lam f v")
    fp = (2 * r * (1 - f) - 4 * lam * r ** 3) / (r ** 2 + 4 * al * (1 - f))     # empty: r^2(1-f)+2al(1-f)^2 = m+lam r^4
    pn = v * fp / (2 * f) * (r ** 2 + 4 * al * (1 - f)) + 2 * r * v
    want = r / v * (1 + v ** 2 - (0 if mut else 2) * lam * r ** 2)
    same = sp.simplify((pn - want).subs(f, v ** 2)) == 0
    # two sides with gravity of their own, strengths 1/g1, 1/g2 and constants lam1, lam2: the sum that must be nought
    rng = np.random.default_rng(3)
    p, q, g1, g2 = 10 ** rng.uniform(-2, 2, (4, 20000))
    l1, l2 = -10 ** rng.uniform(-3, 3, (2, 20000))
    least = ((1 + p ** 2 - 2 * l1) / p / g1 + (1 + q ** 2 - 2 * l2) / q / g2).min()
    return same and least > 0, "in empty space p_r = N (r/v)(1 + v^2 - 2 lam r^2), and it can't jump where no matter " \
        "is.  So v keeps its sign, for any alpha and lam <= 0: no still empty way through, smooth or with jumps, " \
        "even if n's gravity has a strength of its own.  It takes strength below nought at n, or 2 lam_n r^2 > 1"


def c5(mut=False):
    r, al, k, dm = sp.symbols("r alpha k dm")
    N1, F, v, N = sp.symbols("N1 F v N")
    # draw along the way: vary the length scale e in L = N1 F(v) 2 + 2 N r (1 + v^2), N1 -> N1/e, v -> v/e, times e
    e = sp.symbols("e", positive=True)
    Fe = r ** 2 * v / e + 4 * al * (v / e - (v / e) ** 3 / 3)
    L = e * 3 * (2 * N1 / e * Fe + 2 * N * r * (1 + v ** 2 / e ** 2))
    at_throat = sp.simplify(L.diff(e).subs(e, 1).subs(v, 0))
    ok1 = sp.simplify(at_throat - 6 * N * r) == 0
    # a face: m(r) = r^2 (1-f) + 2 al (1-f)^2, slope with f = 0, f' = 2k/r
    slope = 2 * r - 2 * k / r * (r ** 2 + 4 * al)
    kk = sp.solve(slope - dm, k)[0]
    cold = sp.solve(kk, dm)[0]
    ok2 = sp.simplify(cold - (2 * r + (4 * al if mut else 0))) == 0
    tau = [2 * 3 * math.pi / 8 * RATIO ** 3 * HBARC / q ** 2 for q in RH]
    return ok1 and ok2 and 3.3e36 < tau[0] < 3.7e36, \
        "a still throat, and a cold face, need the same draw 3 pi r/(4 G5) = " \
        "2E/r for every alpha: %.1e and %.1e N.  The pull is k = (1 - draw/that) r^2/(r^2 + 4 alpha)" % tuple(tau)


def rest_size(m, A=0.25):
    """least radius at which the empty join is at rest, alpha = -A, both sides alike, weight m; in units 2 sqrt A"""
    def V(a):
        return 1 - a * a / (8 * A) * (2 + math.sqrt(1 - 8 * A * m / a ** 4))
    lo, hi = max(8 * A * m, 0) ** 0.25 + 1e-13, 50.0
    if V(lo) <= 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if V(mid) > 0 else (lo, mid)
    return lo / (2 * math.sqrt(A))


def c6(mut=False):
    p, q, Q, a, A, s, ad2 = sp.symbols("p q Q a A s ad2", positive=True)
    # the jump: F(-p) = F(q), F(v) = v (a^2 + 4 al (1 + ad2)) - 4 al v^3/3
    al = sp.symbols("al")
    F = lambda v: v * (a ** 2 + 4 * al * (1 + ad2)) - 4 * al * v ** 3 / 3
    red = sp.simplify((F(q) - F(-p)) / (p + q) - (a ** 2 + 4 * al * (1 + ad2) - sp.Rational(4, 3) * al
                                                  * (p ** 2 - p * q + q ** 2)))
    # alpha > 0, our own branch on both sides: p^2, q^2 <= Q = 1 + ad2 + a^2/(4 al), and p^2 - pq + q^2 must be 3 Q
    rng = np.random.default_rng(1)
    u, w = rng.uniform(0, 1, (2, 200000)) ** .5
    most = (u * u - u * w + w * w).max()
    never = most <= 1 + 1e-12
    # alpha = -A: ad2 = -V, V = 1 - (a^2/8A)(2 + s); no still one since V' < 0
    m = sp.symbols("m", real=True)
    S = sp.sqrt(1 - 8 * A * m / a ** 4)
    V = 1 - (2 * a ** 2 + sp.sqrt(a ** 4 - 8 * A * m)) / (8 * A)
    f = 1 - a ** 2 / (4 * A) * (1 - S)
    law = sp.simplify(((f - V) - 3 * (1 - V - a ** 2 / (4 * A))).subs(sp.sqrt(a ** 4 - 8 * A * m), a ** 2 * S))
    Vp = sp.simplify(V.diff(a) + a / (2 * A) + a ** 3 / (4 * A * sp.sqrt(a ** 4 - 8 * A * m)))
    sizes = [rest_size(q) for q in (-1.999, 0.0, 0.499999)]
    r0 = math.sqrt(8 / 3) / 2 if not mut else 1 / math.sqrt(2)
    ok = red == 0 and never and sp.simplify(law) == 0 and Vp == 0 and abs(sizes[1] - r0) < 1e-9 and sizes[0] < 0.03 \
        and abs(sizes[2] - 1) < 1e-2
    return ok, \
        "a jump of slope in empty space.  alpha > 0: never (at most a third of what it takes).  alpha < 0: yes, " \
        "but never at rest for good; with no weight its least radius is %.4f x 2 sqrt|alpha| and it grows as cosh, " \
        "e-fold in one of its clocks.  Weights from -8|alpha| to +2|alpha| in r^2 have a rest, sizes 0 to 1" % r0


def c7(mut=False):
    # 4 alpha = 1.  ours: v = q, q^2 = Q - sL; theirs, other branch: p^2 = Q + sR.  p^2 - pq + q^2 = 3Q
    def ad2(a, m, M):
        sL, sR = math.sqrt(a ** 4 + 2 * m), math.sqrt(a ** 4 + 2 * M)
        if sR < 2 * sL:
            return None
        Q = (sR * sR + sL * sL - sR * sL) / ((3 if not mut else 1) * (sR - sL))
        p, q = math.sqrt(Q + sR), math.sqrt(max(Q - sL, 0))
        return Q - 1 - a * a if abs(p * p - p * q + q * q - 3 * Q) < 1e-6 * Q else float("nan")
    lives = []
    for M in (5.0, 10.0, 1e2, 1e4):
        top = (2 * M / 3) ** 0.25
        aa = np.linspace(1e-6, top * (1 - 1e-7), 8001)
        v = np.array([ad2(a, 0.0, M) for a in aa], float)
        if np.isnan(v).any():
            return False, "the join's own rule fails"
        n = int(np.argmax(v <= 0))
        if n == 0 or (v[n:] > 0).any():
            return False, "it doesn't fall back"
        t = 2 * np.sum(np.diff(aa[:n + 1]) / np.sqrt(np.clip(v[:n], 1e-9, None)))
        lives.append(t / aa[n])
    return min(lives) > 0.3 and max(lives) < 20, \
        "position n on the law's other branch (alpha > 0): the join starts from " \
        "nought, turns and falls back in %.1f to %.1f of its own clocks" % (min(lives), max(lives))


def c8(mut=False):
    A, a, p, w, eta = sp.symbols("A a p w eta", positive=True)
    # sheet at a still throat, alpha = -A: rho = (3/(4 pi G a^3)) [4A(p - p^3/3) - a^2 p],  P = (1 + p^2)/(4 pi G a p)
    rho = 3 / (4 * sp.pi * a ** 3) * (4 * A * (p - p ** 3 / 3) - a ** 2 * p)
    P = (1 + p ** 2) / (4 * sp.pi * a * p)
    lit = sp.solve((P - rho / (3 if not mut else 1)).subs(p, 1), A)[0]
    E = 3 * sp.pi * a ** 2 / 8
    M = sp.simplify((2 * sp.pi ** 2 * a ** 3 * rho).subs(p, 1).subs(A, lit) / E)
    # motion, no weight outside: (8A/3) p^3 - a^2 p = S(a), p^2 = 1 + ad^2;  ad2 = -(G_aa/G_p)(da)^2
    S0, S2 = sp.symbols("S0 S2")
    r_ = sp.Rational(8, 3) * A - 1
    Pn = sp.Rational(2, 3)                              # in units where rho = r_ at a = 1
    S2 = -6 * Pn + 9 * eta * (r_ + Pn)                  # S = a^3 rho, S' = -3 a^2 P
    grow = (2 + S2) / (8 * A - 1)
    light = grow.subs(A, sp.Rational(9, 8)).subs(eta, sp.Rational(1, 3))
    soft = sp.solve(grow, eta)[0].subs(A, sp.Rational(9, 8))
    in_l5 = float(lit.subs(a, 1)) * RATIO ** 2
    ok = sp.simplify(lit - sp.Rational(9, 8) * a ** 2) == 0 and M == 8 and light == sp.Rational(3, 4) \
        and soft == sp.Rational(1, 12)
    return ok, \
        "alpha < 0 and a sheet at the throat, flat and weightless outside: any radius below %.3f sqrt|alpha|, with " \
        "energy and pressure above nought.  A sheet of light: alpha = -9/8 r^2 = -%.1e l5^2, energy 8E, falls apart " \
        "e-fold in %.2f clocks.  It would stand if its stiffness dP/drho were under 1/12 (round shakes)" % (
            math.sqrt(8 / 3), in_l5, 1 / math.sqrt(float(light)))


def c9(mut=False):
    r, A, m = sp.symbols("r A m", positive=True)
    # face: y = 1/r^2 on our branch, y <= 1/(4A)  ->  r^2 >= 4A;  m = r^2 - 2A
    least = sp.solve(1 / r ** 2 - 1 / ((4 if not mut else 2) * A), r)[0]
    # real fronts outside a mouth with no face, at r: 3 - 2/q^2 > 0, q^2 = 1 - 8Am/r^4
    top = sp.solve(3 * (1 - 8 * A * m / r ** 4) - 2, m)[0]
    share = sp.simplify(top.subs(A, r ** 2 * sp.Rational(9, 8)) / r ** 2)
    return sp.simplify(least - 2 * sp.sqrt(A)) == 0 and share == sp.Rational(1, 27), \
        "alpha < 0: no empty hole is smaller than 2 sqrt|alpha|, so at -9/8 r^2 none of the README's size exists.  A " \
        "mouth round a sheet of light may weigh at most E x %s before a gravity wave outside loses its front" % share


def c10(mut=False):
    good, seen = True, []
    for al, r2, n1 in ((-0.4, 0.7, 0.0), (0.2, 0.5, 0.0), (-0.3, 0.4, 0.25)):
        # throat r = 1: K_1i = -r'' , K_0i = 0 (v = 0), K_ij = 1, K_01 = -N''/N
        K = {(0, 1): -n1}
        for i in (2, 3, 4):
            K[(0, i)], K[(1, i)] = 0.0, -r2
        for i, j in ((2, 3), (2, 4), (3, 4)):
            K[(i, j)] = 1.0
        c = 1 / (1 - 4 * al * r2) if not mut else 1.0
        good = good and free((math.sqrt(c), 1, 0, 0, 0), riemann(K), al) == 5
        seen.append(c)
    return good and seen[0] < 1 < seen[1], \
        "through a still throat all five of gravity's waves run at speed^2 = 1/(1 - 4 " \
        "alpha r''/r): slower than light for alpha < 0 (the sign that helps), faster for alpha > 0"


def c11(mut=False):
    # S_ab = (second slope of r)/r = -R_ai^bi; light falling in adds a part along its ray.  A front xi on the way in or
    # out runs free where M^ab xi_a xi_b = 0, M = g (1 - 4 alpha S) + 4 alpha S^ab: tried on the 15 x 15 table
    x, r = 0.06, 1.3
    f, f1, q, K = hole(x)(r)
    good = True
    for flux in (0.05, -0.05):
        K2 = dict(K)
        for i in (2, 3, 4):
            K2[(0, i)] = K[(0, i)] + flux
            K2[(1, i)] = K[(1, i)] - flux
        R = riemann(K2, -flux)
        w = 1 + 4 * x * K[(0, 2)]
        T = np.array([[flux, -flux], [-flux, flux]])      # the added part, along the ray
        M = np.diag([-w, w]) + 4 * x * (0.5 if mut else 1) * T
        best = []
        for sg in (1, -1):
            for cc in np.roots([M[0, 0], 2 * M[0, 1] * sg, M[1, 1]]):
                best.append(free((cc, sg, 0, 0, 0), R, x, 1e-7))
        good = good and best == [5] * 4
    # the edge of a fed mouth: shift = 2 |al| |df/dv| / (r w f'), over a write that brings W = E
    shift = max(xx * (1 + 4 * xx) / T for xx in (0.0459, 0.1036) for T in WRITE)
    return good and shift < 5e-27, "a mouth fed over a write: gravity's edge lies within %.0e of a radius of light's " \
        "edge.  So a mouth is one-way for gravity's waves too, to that" % shift


def lead(front, r0, R, f, n=240):
    """far time of a front that turns at r0, less light's in flat space between the same two far points"""
    g = lambda r: r * r / (f(r) * front(r))
    y, w = np.polynomial.legendre.leggauss(n)
    ym = np.arctan(math.sqrt((R / r0) ** 2 - 1))
    t = np.tan((y + 1) / 2 * ym)
    r, dr = r0 * np.sqrt(1 + t * t), r0 * t * np.sqrt(1 + t * t)
    rad, b2 = 1 - g(r0) / g(r), g(r0)
    if (rad <= 0).any():
        return None
    wt = w / 2 * ym * dr / np.sqrt(rad)
    return 2 * np.sum(wt / f(r)) - 2 * R * math.sin(np.sum(wt * math.sqrt(b2) * front(r) / r ** 2))


def shape(x, m):
    q = lambda r: np.sqrt(1 + 8 * x * m / r ** 4)
    return (lambda r: 1 + r * r / (4 * x) * (1 - q(r))), (lambda r: 1 / q(r) ** 2)


def c12(mut=False):
    ok, m = True, 1e-4
    for al, kind in ((1.0, "T"), (-1.0, "S")):           # a light body, |alpha| = 1: the two square roots are 2
        f, A = shape(al, m)
        front = (lambda r: 3 - 2 * A(r)) if kind == "T" else (lambda r: 2 * A(r) - 1)
        if mut:
            front = lambda r: 1 + 0 * r
        near, far = lead(front, 1.9, 200.0, f), lead(front, 2.1, 200.0, f)
        ok = ok and near < 0 < far
    least = 1e9
    for x in (-0.0458, 0.1035):
        f, A = shape(x, 1 + 2 * x)
        for front in ((lambda r: 3 - 2 * A(r)), (lambda r: 2 * A(r) - 1), A):
            for r0 in np.concatenate([np.linspace(1.01, 3, 60), np.geomspace(3, 30, 15)]):
                z = lead(front, r0, 100.0, f)
                least = least if z is None else min(least, z)
    return ok and least > 0, "beside a light body one of gravity's waves gets ahead of light from afar if it passes " \
        "nearer than 2 sqrt|alpha|, whichever alpha's sign; round an empty hole inside the window none does"


def c13(mut=False):
    k, K = sp.symbols("k K", positive=True)
    al, mu = sp.symbols("alpha mu", real=True)
    h1 = lambda y: 1 + 4 * al * y + 3 * mu * y ** 2
    num = sp.integrate(h1(-K ** 2), (K, 0, k))
    den = k * 2 * k * (h1(-k ** 2) / (2 * k) + sp.integrate(sp.diff(h1(K), K).subs(K, -K ** 2), (K, 0, k)))
    ratio = sp.simplify(num / den)
    s = sp.symbols("s", positive=True)
    gb = sp.simplify(ratio.subs(mu, 0).subs(al, (1 - s) / (4 * k ** 2)) - (2 + s) / (3 * (2 - s)))
    line = sp.solve(sp.numer(sp.together(ratio - 1)), al)[0]
    only = sp.solve(sp.numer(sp.together(ratio.subs(mu, 0) - 1)), al)
    want = sp.Rational(3, 10) * mu * k ** 2 if not mut else mu * k ** 2
    edge = sp.simplify(den.subs(mu, 0) - k * (1 + 4 * al * k ** 2)) == 0     # gravity on our plane ends at -ell^2/4
    off = [16 / 3 * 0.25 * (RH[i] / ELL[i]) ** 2 for i in (0, 1)]
    return edge and gb == 0 and sp.simplify(line - want) == 0 and only == [0], \
        "201's coefficient 3/(4 pi) makes alpha nought if it is the only extra number; with a cubic one mu it leaves " \
        "the line alpha = 3 mu/(10 ell^2).  An alpha of -r_h^2/4 would shift the coefficient by %.0e and %.0e.  Our " \
        "plane's own gravity needs only |alpha| < ell^2/4" % tuple(off)


def c14(mut=False):
    a, v, p, r = sp.symbols("a v p r", positive=True)
    al, mu = sp.symbols("alpha mu", real=True)
    h1 = lambda y: 1 + 4 * al * y + 3 * mu * y ** 2      # slope of y + 2 alpha y^2 + mu y^3
    F = lambda R, top: sp.integrate(2 * R ** 2 * h1((1 - v ** 2) / R ** 2), (v, 0, top))
    # flat on both sides (f = 1, v = 1): F = 0 and its slope in r = 0
    sol = sp.solve([F(r, 1), sp.diff(F(r, 1), r)], [al, mu], dict=True)[0]
    want = (-sp.Rational(3, 4) * r ** 2, sp.Rational(5, 8) * r ** 4 * (2 if mut else 1))
    ok = sp.simplify(sol[al] - want[0]) == 0 and sp.simplify(sol[mu] - want[1]) == 0
    # moving: p^2 = 1 + ad^2 with y = (p^2 - v^2)/a^2: a double root at p^2 = a^2/r^2
    Fm = sp.integrate(a ** 2 * h1((p ** 2 - v ** 2) / a ** 2), (v, 0, p)).subs(sol)
    dbl = sp.simplify(Fm - a ** 2 * p * (1 - p ** 2 * r ** 2 / a ** 2) ** 2)
    return ok and dbl == 0, \
        "with a cubic term too: a still, empty, weightless way between two flat skies, at one size, " \
        "alpha = -3/4 r^2 = -%.1e l5^2, mu = 5/8 r^4 = %.1e l5^4.  There a^2 = r^2 (1 + a'^2) twice over, so the law " \
        "also lets it run off as cosh" % (0.75 * RATIO ** 2, 0.625 * RATIO ** 4)


def c15(mut=False):
    t = sp.symbols("t")
    r, G = sp.Function("r")(t), sp.symbols("G", positive=True)
    rd, rdd = r.diff(t), r.diff(t, 2)
    along = -(3 * rdd / r + 3 * (1 + rd ** 2) / r ** 2)   # G^x_x of -dt^2 + b^2 dx^2 + r^2 dOmega3: no b in it
    tau = sp.symbols("tau")
    tc = 3 * sp.pi * r / (4 * G)
    eq = sp.solve(along - 8 * sp.pi * G * (-tau / (2 * sp.pi ** 2 * r ** 3)), rdd)[0]
    ok = sp.simplify(eq * r - (tau / (tc if not mut else 2 * tc) - 1 - rd ** 2)) == 0
    # a field wound round the sphere: rho = -p_x = 3 e/(2 r^2), p_side = -e/(2 r^2): ordinary; f = 1 - s, r' = sqrt(s-1)
    rho, px, ps = 1.5, -1.5, -0.5
    ordinary = rho > 0 and rho + px >= 0 and rho + ps > 0 and abs(ps) <= rho
    bill = [2 * T / n * (1 + 1 / n ** 2) for T in WRITE for n in (64,)]
    return ok and ordinary, \
        "a corridor's width obeys r r'' = tau/(2E/r) - 1 - r'^2, whatever its length does: once it " \
        "opens it keeps opening everywhere along itself if the draw is above 2E/r.  A field wound round it does that " \
        "with energy above nought.  Bill to open a stretch as long as a write in n clocks: 2E x write/n; n = 64: " \
        "%.0e and %.0e E" % tuple(bill)


def c16(mut=False):
    # waves are counted: phase over a write is the same on both sides; mouth's edge run at speed w towards the light
    b = sp.symbols("b", positive=True)
    dv = 1 + b                                           # our light met per tick of a sheet growing at speed b
    du = 1 - b                                           # theirs laid down per tick
    shorter, bluer = du / dv, (dv / du if not mut else dv)
    ok = sp.simplify(shorter * bluer) == 1
    grow = [(T / 64) ** 2 for T in WRITE]
    sweep = 1 / (1 + math.sqrt(2))
    return ok, \
        "shorter by a factor means bluer by the same factor (exact, round).  An edge that runs over the README at " \
        "gravity's best speed, sqrt 2, saves the write down to %.2f of itself; a mouth grown to a 64th of a write " \
        "takes %.0e to %.0e E" % (sweep, grow[0], grow[1])


def c17(mut=False):
    a, ad, m, al, g = sp.symbols("a ad m alpha g", real=True)
    f = sp.Function("f")(a)
    v = sp.sqrt(f + ad ** 2)
    F = lambda u: u * (a ** 2 + 4 * al * (1 + ad ** 2)) - 4 * al * u ** 3 / 3
    G2 = -1 if not mut else 1                            # n's gravity, over ours
    balance = sp.simplify(F(v) / G2 - F(-v))
    return balance == 0, "with n's gravity exactly turned, the join needs no matter at any size, weight or speed: " \
        "0 = 0.  So the law says nothing about how it moves"


def c18(mut=False):
    y = sp.symbols("w")
    Om = sp.Function("Om")(y)
    b = 1 / Om
    d = lambda q: Om * q.diff(y)                         # true length across: dw/Om
    side = -d(d(b)) / b                                  # pair across-along
    face = -(d(b) / b) ** 2                              # pair along-along
    across = -21 * face                                  # G^w_w: minus the pairs without w
    along = -(6 * side + 15 * face)
    ok = sp.simplify(across - along - 6 * Om * Om.diff(y, 2)) == 0
    # the wall: Om'' = (2/a) delta -> pull along less pull across = 12/(8 pi G8 a).  Lines from plane to plane, u:
    u = 1.0
    lines = {"across": -u, "along": u, "time": -u}
    if mut:
        lines = {"across": u, "along": -u, "time": -u}
    helps = lines["across"] - lines["along"]
    uneven = lines["time"] != lines["along"]
    mix = [q * lines["along"] + (1 - q) * (5 * u - u) / 6 for q in np.linspace(0, 1, 101)]    # tangled lines, along
    return ok and helps < 0 and uneven and min(mix) > 0, \
        "6 Om Om'' = 8 pi G8 (pull along - pull across): a wall is worth " \
        "12/(8 pi G8 a) of it.  Lines from plane to plane give -2u: they pull across and push along, and treat time " \
        "and space along the wall unlike.  A steady filling gives 0"


def c19(mut=False):
    out = []
    for a in (1.53, 6.0):
        walls = 36 / a ** 2 if not mut else 36 / RATIO ** 2          # in c^4/(8 pi G5), l5 = 1, folded to five
        need = 3 / RATIO ** 2
        l8 = (2 / 15 * a ** 3) ** (1 / 6)
        line = (0.8 / l8) ** 2                                       # one thread of the wall's field, hbar c/l5^2
        out.append((walls / need, math.sqrt(3 / walls), 3 * math.pi / 4 * RATIO / line))
    g = out
    return 1e19 < g[0][0] < 2e19 and 7e17 < g[1][0] < 8e17, \
        "the three walls' pull over a mouth is %.0e and %.0e times " \
        "what the corridor needs; as a tension along a corridor it would hold one of radius %.2f and %.1f l5.  As " \
        "threads between two planes that field needs %.0e and %.0e of them" % (
            g[0][0], g[1][0], g[0][1], g[1][1], g[0][2], g[1][2])


def c20(mut=False):
    # folded over w1, w2, w3 with Om = 1 + s (ell endless), in units a = 1, 8 pi G8 = 1
    s = sp.symbols("s", positive=True)
    room = 8 * sp.integrate((1 + s) ** -6 * s ** 2 / 2, (s, 0, sp.oo))
    wall = 3 * 12 * 4 * sp.integrate((1 + s) ** -7 * s, (s, 0, sp.oo))
    vol = 8 * sp.integrate((1 + s) ** -8 * s ** 2 / 2, (s, 0, sp.oo))
    lam = -21 * 3
    const = -lam * vol
    bend = sp.Rational(4, 3) * lam * vol + sp.Rational(7, 6) * wall     # half of R: off the walls, and at them
    if mut:
        bend = sp.Rational(4, 3) * lam * vol
    per = lambda q: sp.nsimplify(q / room)
    return room == sp.Rational(2, 15) and per(wall) == 36 and sp.simplify(-wall + const + bend) == 0, \
        "folded to five, in c^4/(8 pi G5 a^2): walls -%s, constant +%s, bend +%s: nought in all" % (
            per(wall), per(const), per(bend))


def c21(mut=False):
    e = 3 * math.pi / 8 * RATIO ** 3                     # E in hbar c/r_h
    s = BITS * math.log(2)
    rad = math.pi ** 2 / 15
    V = (0.75 * s) ** 4 / (rad * e ** 3)
    R = (3 * V / (4 * math.pi)) ** (1 / 3)
    if mut:
        R = R ** 0.5
    return 4e9 < R < 7e9, "as plain light with energy E the README needs a ball of %.0e mouth radii: %.0e and %.0e m" % (
        R, R * RH[0], R * RH[1])


WHOLE = (0.8, 1.203, 0.644, (-1.451, -0.388, 0.44), (-2.002, 0.238))     # found by search; 4|alpha| = 1, alpha < 0


def whole(n=3000, eps=1e-4, al=-0.25):
    """a smooth still way for alpha = -1/4: throat r0, empty beyond r1 with weight m.  r'^2 = v2(r) = 1 - r^2 - h(r),
    h from 1 - r0^2 down through nought to the empty hole's; N from v2 (ln N)_r = -(r^2 + h)_r/2 - h g^2"""
    r0, r1, m, a, b = WHOLE
    P, D = np.polynomial.polynomial, r1 - r0
    e = -math.sqrt(r1 ** 4 - 2 * m)
    e1, e2 = 2 * r1 ** 3 / e, 6 * r1 ** 2 / e - 4 * r1 ** 6 / e ** 3
    c = np.array([1 - r0 ** 2] + list(a))
    M = np.array([[1, 1, 1], [4, 5, 6], [12, 20, 30]], float)
    rest = [e - P.polyval(1, c), e1 * D - P.polyval(1, P.polyder(c)), e2 * D * D - P.polyval(1, P.polyder(c, 2))]
    h = np.concatenate([c, np.linalg.solve(M, rest)])
    g = P.polymul([1, -1], [math.sqrt(-(2 * r0 + h[1] / D) / (2 * h[0]))] + list(b))
    s = np.linspace(eps, 1, n)
    r, H, H1, H2 = r0 + D * s, P.polyval(s, h), P.polyval(s, P.polyder(h)) / D, P.polyval(s, P.polyder(h, 2)) / D ** 2
    G, G1 = P.polyval(s, g), P.polyval(s, P.polyder(g)) / D
    u, u1, v2 = r * r + H, 2 * r + H1, 1 - r * r - H
    top, top1 = -u1 / 2 - H * G * G, -(2 + H2) / 2 - H1 * G * G - 2 * H * G * G1
    L, L1 = top / v2, top1 / v2 + top * u1 / v2 ** 2
    K = (-(L * L * v2 + v2 * L1 - L * u1 / 2), -v2 * L / r, u1 / (2 * r), u / r ** 2)       # 01, 0i, 1i, ij
    k01, k0, k1, kj = K
    rho = 3 * (k1 + kj + 4 * al * k1 * kj)
    pr = -3 * (k0 + kj + 4 * al * k0 * kj)
    ps = -(k01 + 2 * k0 + 2 * k1 + kj + 4 * al * (k01 * kj + 2 * k0 * k1))
    return r, v2, rho, pr, ps, K


def c22(mut=False):
    r, v2, rho, pr, ps, K = whole(al=0.0 if mut else -0.25)
    r0, r1, m = WHOLE[:3]
    fout = 1 - 2 * r1 ** 2 * (1 - math.sqrt(1 - 2 * m / r1 ** 4)) / 2
    tiny = 1e-9
    books = abs(np.gradient(pr, r) - K[1] * r / v2 * (rho + pr) + 3 / r * (pr - ps))[30:-30].max()    # nothing gets lost
    ok = v2.min() > 0 and rho.min() > -tiny and (rho + pr).min() > -tiny and (rho + ps).min() > -tiny \
        and books < 1e-2 * abs(pr).max() \
        and abs(v2[-1] - fout) < 1e-9 and abs(rho[-1]) + abs(pr[-1]) + abs(ps[-1]) < 1e-6
    return ok, "a smooth, still, round way through, energy and null energy nowhere below nought, empty beyond %.2f " \
        "throat radii, no edge: alpha = %.2f r^2 = %.1e l5^2, and it pulls as %.2f E on both sides (one found by " \
        "search; the matter in it is only a stress that keeps the rule)" % (
            r1 / r0, -0.25 / r0 ** 2, -0.25 / r0 ** 2 * RATIO ** 2, m / r0 ** 2)


def cones(d, R, al):
    """squared speeds of gravity's fronts towards d, times taken to be even: from the 10 x 10 space part"""
    keep = [n for n, (i, j) in enumerate((i, j) for i in range(5) for j in range(i, 5)) if i > 0]
    S = lambda xi: symbol(xi, R, al)[np.ix_(keep, keep)]
    A, C = S((1, 0, 0, 0, 0)), S((0,) + tuple(d))
    if abs(S((1,) + tuple(d)) - A - C).max() > 1e-9:
        raise ValueError("time and space mix")
    return np.sort_complex(np.linalg.eigvals(-np.linalg.solve(A, C)))


def c23(mut=False):
    al = -0.25
    # light meets, at a still throat, rho + p = -(3/r) r'' (1 + 4 alpha/r^2): not below nought only if 1 + 4 al/r^2 <= 0
    x, r, v1 = sp.symbols("x r v1", real=True)
    null = sp.factor(3 * (-v1 / r + 1 / r ** 2 - 4 * x * v1 / r ** 3) - 3 / r ** 2)
    ok = sp.simplify(null + 3 * v1 / r * (1 + 4 * x / r ** 2)) == 0
    vals = []
    for r0, r2, k01 in ((0.8, 0.9, -1.0), (0.95, 0.4, 0.3), (1.2, 0.5, 0.2)):
        K = {(0, 1): k01}
        for i in (2, 3, 4):
            K[(0, i)], K[(1, i)] = 0.0, -r2 / r0
        for p in ((2, 3), (2, 4), (3, 4)):
            K[p] = 1 / r0 ** 2
        c = 1 / (1 + 4 * al / r0 ** 2) if not mut else 1 + 4 * al / r0 ** 2
        z = cones((0, 1, 0, 0), riemann(K), al)
        ok = ok and int((abs(z - c) < 1e-7).sum()) == 2
        vals.append(c)
    r, v2, rho, pr, ps, K = whole()
    Kd = {(0, 1): K[0][0]}
    for i in (2, 3, 4):
        Kd[(0, i)], Kd[(1, i)] = K[1][0], K[2][0]
    for p in ((2, 3), (2, 4), (3, 4)):
        Kd[p] = K[3][0]
    z = cones((0, 1, 0, 0), riemann(Kd), al).real
    bad = int((z < -1e-6).sum())
    return ok and vals[0] < 0 and vals[1] < 0 < vals[2] and bad == 3, \
        "at a still throat two of gravity's waves run round it at speed^2 = 1/(1 + 4 alpha/r^2).  Ordinary stuff " \
        "holds it only if 1 + 4 alpha/r^2 is below nought.  So the same number that opens it leaves them with no real " \
        "speed: they grow without limit.  In the shape of 22, %d of the 5 (%.1f, %.1f, %.1f)" % (bad, z[0], z[1], z[2])


def c24(mut=False):
    # a weightless throat of ordinary stuff with a large |alpha| = X r^2: slow, but dear
    out = []
    for i in (0, 1):
        X = (ELL[i] / RH[i]) ** 2 / 4                    # the most our plane's own gravity lets by
        if mut:
            X = X ** 2
        w = (2 / 3) / (8 * X / 3 - 1)
        fold = math.sqrt((8 * X - 1) / (4 + 6 * w))
        out.append((fold, WRITE[i] / 64, 4 * (8 * X / 3 - 1), 16 / 3 * fold ** 2))
    one = math.log(3 * math.pi / 8 * RATIO ** 3) / math.sqrt(0.75)
    ok = all(a[0] < 1e-12 * a[1] and abs(a[2] / a[3] - 1) < 1e-6 for a in out) and 72 < one < 75
    return ok, "a throat with a sheet falls apart slower for a larger |alpha|, e-fold in n clocks for (16/3) n^2 E.  " \
        "The most our plane allows gives n = %.0e and %.0e; a write asks %.0e and %.0e.  A sheet of light upset by " \
        "one quantum lasts %.0f clocks" % (out[0][0], out[1][0], out[0][1], out[1][1], one)


CHECKS = [("1 fronts", c1), ("2 face", c2), ("3 short law", c3), ("4 no still way", c4), ("5 draw", c5), ("6 jump", c6),
          ("7 other branch", c7), ("8 sheet", c8), ("9 least hole", c9), ("10 throat", c10), ("11 fed", c11),
          ("12 ahead", c12), ("13 201", c13), ("14 cubic", c14), ("15 opens", c15), ("16 counted", c16),
          ("17 turned", c17), ("18 wall", c18), ("19 scale", c19), ("20 nought", c20), ("21 room", c21),
          ("22 whole", c22), ("23 no front", c23), ("24 slow", c24)]


def run(mut=False):
    good = 0
    for n, f in CHECKS:
        try:
            ok, text = f(mut)
        except Exception as ex:
            ok, text = False, "raised %s: %s" % (type(ex).__name__, ex)
        good += (not ok) if mut else ok
        if mut:
            print("  mutant %-16s %s" % (n, "NOT CAUGHT" if ok else "caught (%s)" % (text[:60] if "raised" in text
                                                                                     else "the check fails")))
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
    elif "--mutants" in sys.argv:
        sys.exit(0 if run(True) else 1)
    else:
        sys.exit(0 if run(False) else 1)
