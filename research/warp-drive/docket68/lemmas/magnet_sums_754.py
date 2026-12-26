#!/usr/bin/env python3
"""magnet_sums_754.py -- item 754, a second hand: half spin from magnetism, and which field can make a wall.

M, 754: "magnetic gravity perhaps?" (for the spin one half that gravity's waves lack) and "it to has to be a magnetic
field of sorts. The impenetrable magnetic tension between to planes who's walls are unalike maybe?" (for the walls).
The page is MAGNET-SUMS-754.md.  Units hbar = c = 1 unless SI is said; charge e with e^2/(4 pi) = 1/137, a pole g with
e g = 2 pi m.

COMPUTED here: every check below.  "exact" = whole numbers, fractions, or an identity of tensors met to 1e-9 at random
points.  "computed" = numbers on a grid.  READ in the record: the shape of 638, a = 1.53 to 6 l5, G8 = (2/15) a^3 G5,
l5^3 = l_P^2 ell, a wall's pull 12/(8 pi G8 a), the heavy field's law (659), 454 TeV for a pole (677), light's strength
cos^2 u (675), the least pole's colour part diag(1/3, 1/3, -2/3) (677), r_h = 1.52e9 l5 (728).
RECALLED, not read: the limits from colliders and on the electron's lopsided charge; that spin and statistics go
together for such pairs; that a tight, light thing has the plain magnetism; the step of light's law at a border.
ASSUMED: Einstein's law, classical fields, thin walls where said, and the plain law of S6 as a stand-in.
Not here: how anyone reads out, finds or uses a share of an entangled state.  Closed, and not touched.

python3 magnet_sums_754.py [--selftest | --mutants]        (one process, some 5 s each)
"""
import itertools
import math
import os
import sys
from collections import Counter
from fractions import Fraction as F

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import scipy.sparse as ss  # noqa: E402
import scipy.sparse.linalg as sl  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.optimize import linprog  # noqa: E402
from scipy.special import gamma  # noqa: E402

MUT = set()
RNG = np.random.default_rng(754)
ALPHA = 1 / 137.035999
HBARC = 197.3269804e-15                                                                          # MeV m
LP, MP = 1.616255e-35, 1.220890e22                                                               # m, MeV
ME, KG = 0.51099895, 1.78266192e-30                                                              # MeV, kg per MeV
G4, C, HB = 6.6743e-11, 2.99792458e8, 1.054571817e-34


def on(m):
    return m in MUT


# ------------------------------------------------------------------ bend of a shape at one point, by machine
def ricci(g, x, at):
    """Ricci and full bend (index down) of the metric g(x) at a point; slopes by algebra, sums in floats"""
    n = len(x)
    num = lambda e: float(e.subs(at)) if getattr(e, "free_symbols", None) else float(e)
    G = np.array([[num(g[i, j]) for j in range(n)] for i in range(n)])
    d1, d2 = np.zeros((n,) * 3), np.zeros((n,) * 4)
    for i in range(n):
        for j in range(i, n):
            if g[i, j] == 0:
                continue
            for a in range(n):
                s = sp.diff(g[i, j], x[a])
                if s == 0:
                    continue
                d1[a, i, j] = d1[a, j, i] = num(s)
                for b in range(n):
                    d2[b, a, i, j] = d2[b, a, j, i] = num(sp.diff(s, x[b]))
    I = np.linalg.inv(G)
    low = (np.einsum("cab->abc", d1) + np.einsum("bac->abc", d1) - d1) / 2                       # Gamma_a,bc
    up = np.einsum("ae,ebc->abc", I, low)
    R = (np.einsum("cbad->abcd", d2) + np.einsum("dabc->abcd", d2) - np.einsum("cabd->abcd", d2)
         - np.einsum("dbac->abcd", d2)) / 2
    R = R + np.einsum("ead,ebc->abcd", low, up) - np.einsum("eac,ebd->abcd", low, up)
    return np.einsum("ac,abcd->bd", I, R), R, G, I


def quad(terms, n):
    g = sp.zeros(n)
    for co, form in terms:
        for i in range(n):
            for j in range(n):
                g[i, j] += co * form[i] * form[j]
    return g


def unit(n, i, **k):
    v = [0] * n
    v[i] = 1
    return v


# ------------------------------------------------------------------ S1  half spin from a charge beside a pole
def turn_integral(R, mu=0.0):
    """J along the line, over e g/(8 pi): charge at the origin, pole at distance R; mu = weight of light"""
    c, wc = np.polynomial.legendre.leggauss(300)
    s, ws = np.polynomial.legendre.leggauss(700)
    r = R * np.exp(18 * s)
    Cc, Rr = np.meshgrid(c, r)
    S = np.sqrt(Rr ** 2 + R ** 2 - 2 * Rr * R * Cc)
    f = Rr * R * (1 - Cc ** 2) / S ** 3 * (1 + mu * S) * np.exp(-mu * S) * Rr
    return float((18 * ws) @ f @ wc)


def s1a():
    v = [turn_integral(R, 1.0 if on("heavy light") else 0.0) for R in (0.1, 1.0, 10.0)]
    c, w = np.polynomial.legendre.leggauss(200)
    ring = max(abs(w @ ((1 - c * c) / (q * q + 1 - 2 * q * c) ** 1.5) * max(q, 1) ** 3 - 4 / 3)
               for q in (0.2, 0.6, 1.7, 5))
    exact = F(4, 3) * (F(1, 2) + 1)  # sum of r (4/3)/max(r, 1)^3 from nought to far off
    return max(abs(x - 2) for x in v) < 2e-3 and ring < 1e-9 and exact == 2, "E x B summed over space is e g/(4 pi) " \
        "exactly.  On a grid, over that: %.4f %.4f %.4f at distances 0.1, 1, 10" % tuple(x / 2 for x in v)


def s1b():
    step = 2 if on("double step") else 1  # e g = 2 pi x step, in Dirac's unit
    got = [(q, m) for q in range(-3, 5) for m in range(1, 5) if step * abs(q * m + (1 - q) * m) == 1]
    ok = bool(got) and {m for _, m in got} == {1} and len(got) == 8
    odd = all((q1 * m + q2 * m) % 2 == ((q1 + q2) % 2) * (m % 2) for q1 in range(-3, 4) for q2 in range(-3, 4)
              for m in range(1, 5))
    return ok and odd, "pairs (q, +m) with (1 - q, -m): net charge 1, no net pole, 2J = m.  Spin one half for every " \
        "q, but only with the least pole; a neutral pair always has whole spin"


def parity(parts):
    return sum(q1 * m2 - q2 * m1 for (q1, m1), (q2, m2) in itertools.combinations(parts, 2)) % 2


def s1c():
    kinds = [(q, m) for q in (-1, 0, 1) for m in (-1, 0, 1) if (q, m) != (0, 0)]
    if on("one kind each"):
        kinds = [p for p in kinds if 0 in p]
    least = None
    for n in range(2, 6):
        for parts in itertools.combinations_with_replacement(kinds, n):
            Q, M = sum(p[0] for p in parts), sum(p[1] for p in parts)
            assert parity(parts) == (Q * M - sum(q * m for q, m in parts)) % 2
            if Q == M == 0 and parity(parts) and least is None:
                least = (n, parts)
    return least is not None and least[0] == 3, "a neutral thing of half spin out of whole-spin parts takes %s" % (
        "three, %s, and one of them must carry both kinds" % (least[1],) if least else "more than five")


def levels(q, n=1500):
    """lowest levels of a charge moving round a pole at fixed distance, e g/(4 pi) = q: (value, number of states)"""
    c = np.linspace(-1, 1, n + 1)
    mid, h = (c[1:] + c[:-1]) / 2, 2 / n
    out = []
    for m2 in range(-7, 8):
        m = m2 / 2 + (0 if (2 * q) % 2 else 0.5 * (m2 % 2))
        if (m - q) % 1:
            continue
        w = 1 - c[1:-1] ** 2
        d = (m + q * mid) ** 2 / (1 - mid ** 2)
        d[1:] += w / h ** 2
        d[:-1] += w / h ** 2
        out.append(float(np.min(sl.eigsh(ss.diags([-w / h ** 2, d, -w / h ** 2], [-1, 0, 1], format="csc"), k=1,
                                         sigma=-0.01, return_eigenvectors=False))))
    lo = min(out)
    return lo, sum(abs(x - lo) < 0.02 for x in out)


def s1d():
    lo, count = levels(1.0 if on("two steps") else 0.5)
    c, w = np.polynomial.legendre.leggauss(20)
    mean = float(w @ (c * (1 + c)) / (w @ (1 + c)))                                              # state density 1 + c
    return abs(lo - 0.5) < 5e-3 and count == 2 and abs(mean - 1 / 3) < 1e-12, "a charge round the least pole: " \
        "lowest level %.3f = j(j+1) - 1/4 with j = 1/2, %d states; the line points along the spin by %.4f on the " \
        "mean" % (
            lo, count, mean)


# ------------------------------------------------------------------ S2  gravity's own magnetism
t, r, c_, ph, y, u1, u2, u3 = X8 = sp.symbols("t r c phi y u1 u2 u3", real=True)


def kk(n, twist=1):
    k = 1
    V = 1 + sp.Integer(k) / r
    row = [(-1, unit(n, 0)), (V, unit(n, 1)), (V * r ** 2 / (1 - c_ ** 2), unit(n, 2)),
           (V * r ** 2 * (1 - c_ ** 2), unit(n, 3)), (1 / V, [0, 0, 0, twist * k * c_, 1] + [0] * (n - 5))]
    return quad(row + [(1, unit(n, i)) for i in range(5, n)], n)


def s2a():
    tw = sp.Rational(11, 10) if on("wrong twist") else 1
    bad, K = 0, []
    for n, rr in ((5, F(1, 1000)), (5, F(3, 2)), (8, F(2, 3))):
        Ric, R, _, I = ricci(kk(n, tw), X8[:n], {r: sp.Rational(rr.numerator, rr.denominator), c_: sp.Rational(3, 7)})
        K.append(float(np.einsum("abcd,efgh,ae,bf,cg,dh->", R, R, I, I, I, I)) * (1 + float(rr)) ** 6)
        scale = abs(R).max()
        bad = max(bad, abs(Ric).max() / scale)
    return bad < 1e-9 and max(abs(k - 24) for k in K) < 1e-5, "gravity's pole in five directions, and in eight with " \
        "three flat ones: bend of the empty kind (%.0e), bend^2 = 24 k^2/(r + k)^6, so finite at the middle" % bad


def s2b():
    worst = 0.0
    for _ in range(20):
        rr, th, f, ps = RNG.uniform(0.2, 2), RNG.uniform(0.3, 2.8), RNG.uniform(0, 6), RNG.uniform(0, 12)
        d = RNG.normal(size=4)
        z = lambda p: 2 * np.sqrt(p[0]) * np.array([np.cos(p[1] / 2) * np.exp(0.5j * (p[3] + p[2])),
                                                    np.sin(p[1] / 2) * np.exp(0.5j * (p[3] - p[2]))])
        p, e = np.array([rr, th, f, ps]), 1e-5
        dz = (z(p + e * d) - z(p - e * d)) / (2 * e)
        near = (d[0] ** 2 + rr ** 2 * (d[1] ** 2 + math.sin(th) ** 2 * d[2] ** 2)) / rr
        near += rr * (d[3] + math.cos(th) * d[2]) ** 2
        worst = max(worst, abs(np.vdot(dz, dz).real / near - 1))
    steps = 2 if on("pole of two") else 1
    after = [np.exp(1j * math.pi * n * steps) for n in (1, 2, 3)]  # one full turn of ours: y by 2 pi k
    ok = worst < 1e-8 and [round(x.real) for x in after] == [-1, 1, -1]
    return ok, "near the middle the shape is plain flat space (%.0e).  One full turn of ours moves a wave half way " \
        "round the hidden circle: it comes back as %+d for one hidden step, %+d for two" % (
                   worst, round(after[0].real), round(after[1].real))


def s2c():
    out = []
    for L in (60, 120, 240):
        n = 3000
        x = (np.arange(n) + 0.5) * L / n
        h = L / n
        V = 1 + 1 / x
        pot = 0.75 / x ** 2 - 0.25 / x ** 2 + 0.25 * (V ** 2 if not on("fixed circle") else 1 + 1 / x ** 2)
        H = ss.diags([-np.ones(n - 1), 2 + pot * h * h, -np.ones(n - 1)], [-1, 0, 1], format="csc") / h ** 2
        w = sl.eigsh(H, k=1, M=ss.diags(V, format="csc"), sigma=0.0, return_eigenvectors=False)[0]
        out.append(4 * w)
    tail = 2 * F(1, 4) - F(1, 4) if not on("fixed circle") else -F(1, 4)     # the b/r term at the rest energy: it pushes
    return tail > 0 and out[0] > out[1] > out[2] > 1, "lowest energy^2 of a wave with one hidden step near the least " \
        "pole, over its rest energy^2, in boxes of 60, 120, 240 k: %.4f %.4f %.4f.  Always over 1: pushed off, not " \
        "held" % tuple(out)


def outer(w, round_=False):
    w = np.asarray(w, float)
    return 1 + (math.sqrt((w ** 2).sum()) if round_ else abs(w[0]) / 7.3 + abs(w[1:]).sum())


def s2d():
    gens = [("slide", i) for i in range(4)] + [("turn", p) for p in itertools.combinations(range(4), 2)]
    rows = []
    for _ in range(40):
        w = RNG.normal(size=4)
        e, g = 1e-6, []
        for kind, i in gens:
            X = np.zeros(4)
            if kind == "slide":
                X[i] = 1
            else:
                X[i[0]], X[i[1]] = -w[i[1]], w[i[0]]
            g.append((outer(w + e * X, on("round")) - outer(w - e * X, on("round"))) / (2 * e))
        rows.append(g)
    left = len(gens) - np.linalg.matrix_rank(np.array(rows), tol=1e-5)
    pts, n = RNG.normal(size=(6, 4)), 0
    for p in itertools.permutations(range(4)):
        for s in itertools.product((1, -1), repeat=4):
            n += all(abs(outer(np.array(s) * q[list(p)]) - outer(q)) < 1e-12 for q in pts)
    return left == 0 and n == 96, "slides and turns of the four outside directions that leave the record's shape " \
        "alone: %d of 10; mirrors and exchanges: %d.  No smooth one, so no kept hidden charge and no pole" % (left, n)


def s2e():
    k = 1.0
    seen = lambda q: abs(np.exp(1j * q * 4 * math.pi * k) - 1)  # round the wire where the gluing fails
    whole = max(seen(n / (2 * k)) for n in range(1, 6))
    q = [n / 2 for n in range(1, 40)] if on("closed") else RNG.uniform(0, 5, 40)
    return whole < 1e-12 and np.mean([seen(x) > 0.05 for x in q]) > 0.8, "the pole's wire can't be seen by hidden " \
        "motion in whole steps of 1/(2k), a closed circle.  Along an endless direction all motions are allowed, and " \
        "%d%% see it" % (
            100 * np.mean([seen(x) > 0.05 for x in q]))


def s2f():
    N, m = sp.Rational(3, 5), sp.Rational(1, 4)
    f = (r ** 2 - 2 * m * r - (N ** 2 if not on("wrong sign") else -N ** 2)) / (r ** 2 + N ** 2)
    g = quad([(-f, [1, 0, 0, 2 * N * c_]), (1 / f, unit(4, 1)), ((r ** 2 + N ** 2) / (1 - c_ ** 2), unit(4, 2)),
              ((r ** 2 + N ** 2) * (1 - c_ ** 2), unit(4, 3))], 4)
    Ric, R, _, _ = ricci(g, X8[:4], {r: sp.Rational(7, 3), c_: sp.Rational(2, 7)})
    th, n_ = sp.symbols("theta n", positive=True)
    w = [1, 0, 0, 2 * n_ * sp.cos(th)]
    x = [t, r, th, ph]
    lie = lambda K: [sp.simplify(sum(K[a] * sp.diff(w[b], x[a]) + w[a] * sp.diff(K[a], x[b]) for a in range(4)))
                     for b in range(4)]
    al = -2 * n_
    Kx = [-al * sp.cos(ph) / sp.sin(th), 0, -sp.sin(ph), -sp.cot(th) * sp.cos(ph)]
    Ky = [-al * sp.sin(ph) / sp.sin(th), 0, sp.cos(ph), -sp.cot(th) * sp.sin(ph)]
    Kz = [0, 0, 0, 1]
    nn = [sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)]
    along = [sp.simplify(sum(a * b for a, b in zip(nn, row))) for row in zip(Kx, Ky, Kz)]
    ok = abs(Ric).max() / abs(R).max() < 1e-9 and lie(Kx) == [0] * 4 and lie(Ky) == [0] * 4
    ok = ok and along == [2 * n_, 0, 0, 0]
    lam = HBARC / ME
    return ok, "the pole of plain gravity: empty (%.0e); its turns give J along the line = 2 N E.  Half a unit for " \
        "an electron at rest takes N = %.2e m, a pole of %.1e kg" % (abs(Ric).max() / abs(R).max(), lam / 4,
                                                                 lam / 4 * C * C / G4)


def weights(d, spin=1):
    V, S = Counter([spin, -spin] + [0] * (d - 2)), Counter([spin, -spin] + [0] * (d - 3))
    lst = lambda w: list(w.elements())
    s2 = lambda w: Counter(p + q for i, p in enumerate(lst(w)) for q in lst(w)[i:])
    ex = lambda w, k: Counter(sum(x) for x in itertools.combinations(lst(w), k))

    def less(a, *bs):
        a = Counter(a)
        for b in bs:
            a.subtract(b)
        assert min(a.values()) >= 0
        return +a
    all_ = less(s2(ex(V, 2)), ex(V, 4), s2(V))
    el = less(s2(S), Counter([0]))
    ma = less(Counter(a + b for a in lst(ex(S, 2)) for b in lst(S)), ex(S, 3), S)
    return all_, el, ma, less(s2(ex(S, 2)), ex(S, 4), s2(S))


def s2g():
    A, E_, B, W = weights(8, F(1, 2) if on("half") else 1)
    sizes = [sum(x.values()) for x in (A, E_, B, W)]
    whole = all(w == int(w) for w in A)
    h = np.zeros((8, 8))
    x = RNG.normal(size=(6, 6))
    x = x + x.T
    h[1:7, 1:7] = x - np.eye(6) * np.trace(x) / 6
    k = np.array([-1.0] + [0] * 6 + [1])
    R = np.einsum("a,bd,c->abcd", k, h, k)
    R = R - np.swapaxes(R, 0, 1)
    R = R - np.swapaxes(R, 2, 3)
    e2 = (R[0, :, 0, :] ** 2).sum()
    b2 = (R[0, 1:, 1:, 1:] ** 2).sum() / 2
    return sizes == [300, 27, 105, 168] and A == E_ + B + W and whole and abs(b2 / e2 - 1) < 1e-12, \
        "the travelling bend: %d = %d + %d + %d.  Turned about one of our axes every part has whole spin, 2 at " \
        "most.  In a wave the electric and the magnetic part are equally strong (%.3f)" % (*sizes, b2 / e2)


# ------------------------------------------------------------------ S3  what an electron would have to be
def s3a():
    am = 1 / (4 * ALPHA) if not on("electric") else ALPHA  # g^2/(4 pi), least pole
    M = 454e6
    core = am * HBARC / (2 * M)
    pair, d_mu = 2 * M / ME, 3 * ALPHA * HBARC / ME
    edm = core * 100 / 6
    return abs(core / 7.45e-21 - 1) < 0.01 and abs(d_mu / 8.45e-15 - 1) < 0.01, "a pole's field weighs 454 TeV down " \
        "to %.2g m (hbar c over it: %.0f TeV).  Two weigh %.2g electrons.  Two slow poles need %.3g m for the " \
        "electron's magnetism, %.1g times that.  A lopsided pair of that size: charge off centre by %.1g e cm" % (
            core, HBARC / core / 1e6, pair, d_mu, d_mu / core, edm)


def s3e():
    mine = 454e6 / (1 / (4 * ALPHA)) * 2  # hbar c over the size, MeV
    plain, squared = ME / 1e-12, ME / 1e-6                                              # limit on a mass M, from 1e-12
    edm = HBARC / mine * 100 / 6 / 4.1e-30
    if on("squared"):
        plain = squared
    return plain > 1e4 * mine > squared and edm > 1e9, "against recalled limits: g - 2 agrees to 1e-12.  If a made " \
        "electron misses by m/M, M is over %.0e TeV (ours %.0f); if by (m/M)^2, over %.1f.  The lopsided pair is " \
        "%.0e times over the limit on a charge off centre" % (plain / 1e6, mine / 1e6, squared / 1e6, edm)


def s4e():
    h = 67.4e3 / 3.0857e22 / C
    out = [(a * h) ** 2 for a in ((8.5e-27, 8.4e-25) if not on("our size") else (1.0, 1.0))]
    return max(out) < 1e-100, "if the pull along a wall missed its weight by a part d, our own four directions " \
        "would bend by d/a^2 (estimate).  What we see of the sky's growth leaves d under %.0e to %.0e" % tuple(out)


def s3b():
    th = 0.0 if on("plain charges") else math.pi
    q = [n + th / (2 * math.pi) for n in range(-3, 4)]
    even = [(a, b) for a in q for b in q if abs(a + b - 1) < 1e-12 and abs(a - b) < 1e-12]
    same = [F(j, 12) for j in range(12) if (2 * F(j, 12)).denominator == 1]  # n + j/12 -> -(n + j/12)
    return len(even) == 1 and same == [0, F(1, 2)], "a pair that isn't lopsided needs half a unit on each pole: %s. " \
        " Charges n + s on a pole look the same in a mirror for s = 0 and s = 1/2 only" % (even or "none",)


def s3c():
    R = 2 / math.sqrt(ALPHA) if not on("half circle") else 1 / math.sqrt(ALPHA)  # in l_P: 4 G/R^2 = alpha
    wave, pole = 1 / R, R / 8
    k = R / 2
    x = 1e6
    newton = 1 - (1 + k / x) ** -0.5  # -g_tt in Einstein's frame
    ok = abs(newton * x / (2 * pole) - 1) < 1e-4 and abs(R - 23.4) < 0.1
    big = MP ** 2 / (8 * ME)
    return ok, "gravity's pole times the hidden wave's weight = (Planck's weight)^2/8.  With our own electric force " \
        "the circle is %.1f l_P, the wave %.1e GeV (%.0e electrons), the pole %.1f Planck weights.  With the " \
        "electron as the wave the pole weighs %.0e kg" % (R, wave * MP / 1e3, wave * MP / ME, pole, big * KG)


def s3d():
    col = [F(1, 3), F(1, 3), F(-2, 3)] if not on("no colour") else [F(0)] * 3
    up, down = [F(2, 3) + x for x in col], [F(-1, 3) + x for x in col]
    whole = all(x.denominator == 1 for x in up + down)
    return whole and len({x % 2 for x in up}) == 2, "steps of e g/(2 pi) by the plain count on the known particles' " \
        "least pole: electron -1, up quark %s, down quark %s by colour.  The three colours aren't alike, so a quark " \
        "isn't one such pair" % (
            [str(x) for x in up], [str(x) for x in down])


# ------------------------------------------------------------------ S4  which field can make a wall
def pulls(k, D, sheet, balanced=False, pot=False):
    """least possible (push/energy) for the worst direction along a sheet with that many space directions; for fields
    with legs in space only (first) and with one leg in time (second), any mixture at all"""
    n, out = D - 1, []
    for el in (0, 1):
        A = np.array([[(-1 if i in L else 1) * (1 if el else -1) for i in range(n)]
                      for L in itertools.combinations(range(n), k - el)], float).reshape(-1, n)
        if pot:
            A = np.r_[A, [[-1.0] * n]]
        if not len(A):
            out.append(None)
            continue
        m = len(A)
        Aeq, beq = [np.r_[np.ones(m), 0]], [1]
        if balanced:
            Aeq, beq = Aeq + [np.r_[A[:, i], 0] for i in range(sheet, n)], beq + [0] * (n - sheet)
        s = linprog(np.r_[np.zeros(m), 1], A_ub=np.c_[A[:, :sheet].T, -np.ones(sheet)], b_ub=np.zeros(sheet),
                    A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * m + [(None, None)])
        out.append(round(s.fun, 9) if s.status == 0 else None)
    return out


def s4a():
    tab = {k: pulls(k, 8, 6, pot=on("filling")) for k in range(1, 9)}
    can = [(k, i) for k, v in tab.items() for i in (0, 1) if v[i] is not None and abs(v[i] + 1) < 1e-9]
    ok = can == [(1, 0), (7, 1), (8, 1)] and abs(tab[2][0] + 2 / 3) < 1e-8
    return ok, "pull along a wall over its weight, best of all mixtures, legs in space: " + ", ".join(
        "k=%d %.2f" % (k, 0.0 - v[0] + 0.0) for k, v in tab.items() if v[0] is not None) + ".  Only k = 1, and 7 " \
        "with a leg in time, reach 1; k = 8 does it in all directions alike, so it's a constant and no wall"


def s4b():
    b = not on("loose")
    a, p, one = pulls(2, 8, 6, b), pulls(2, 8, 6, b, True), pulls(1, 8, 6, b, True)
    return abs(a[0] + 0.5) < 1e-8 and abs(p[0] + 5 / 6) < 1e-8 and abs(one[0] + 1) < 1e-8, "in balance across the " \
        "wall too, plain magnetism reaches %.3f of its weight, %.3f with a filling beside it; the one-leg field " \
        "with a filling %.3f" % (-a[0], -p[0], -one[0])


def s4c():
    bad = []
    for D in range(4, 9):
        for p in range(1, D - 1):
            for k in range(1, D):
                v = pulls(k, D, p)
                for i, need in ((0, D - 1 - p + (1 if on("one more") else 0)), (1, p + 1)):
                    hit = v[i] is not None and abs(v[i] + 1) < 1e-9
                    if hit != (k <= need if i == 0 else k >= need):
                        bad.append((D, p, k, i))
    return not bad, "a sheet with p space directions in D: legs in space only, all across it, at most D-1-p; or " \
        "time and all p along it.  So a wall in 8D takes 1 leg (partner 7), and a line on our plane 2: light's " \
        "magnetism.  %d misses" % (
            len(bad))


def s4d():
    low, worst = 9.0, 0.0
    for _ in range(300):
        A = RNG.normal(size=(7, 7)) * RNG.choice([1, 0.1, 0], size=(7, 7))
        A[6] *= RNG.choice([1, 30])
        A = A - A.T
        f2 = (A ** 2).sum()
        if f2 == 0:
            continue
        T = A @ A.T - np.eye(7) * f2 / (4 if not on("half trace") else 2)  # magnetic field, 7 space ways
        rho = f2 / 4
        x = (A ** 2).sum(1) / (f2 / 2)
        worst = max(worst, abs(np.diag(T) / rho - (2 * x - 1)).max())
        low = min(low, np.diag(T)[:6].mean() / rho)
    return worst < 1e-12 and -2 / 3 - 1e-9 < low < -0.6, "300 magnetic fields at random, tangled or not, whole " \
        "tensor: the mean pull along the wall is never over 2/3 of the weight (best met %.3f)" % -low


# ------------------------------------------------------------------ S5  the size of the pull
def scales():
    rows = []
    for ell, heavy in ((6.67e-10, 1100.0), (8.24e-6, 10.0), (1.0607e-5, 8.9)):
        for q in (1.53, 6.0):
            l5 = (LP ** 2 * ell) ** (1 / 3)
            a = q * l5 * (1e5 if on("wide walls") else 1)
            l8 = (2 / 15 * a ** 3 * l5 ** 3) ** (1 / 6 if not on("cube") else 1 / 5.5)
            sig = 12 / (8 * math.pi) * l8 / a                                                     # in 1/l8^7
            t1 = (2 / sig) ** (1 / 7) * l8  # strength M^6/f^2 = 1
            top = (4 * math.pi) ** 4 * 6  # where a field theory ends
            rows.append(dict(ell=ell, q=q, a=a, l8=l8, sig=sig, t=t1 / a, tl=t1 / l8, tt=t1 / a * top ** (-1 / 7),
                             E=HBARC / l8 / 1e6, th=HBARC / (heavy * 1e6) / a,
                             low=(heavy / (HBARC / l8 / 1e6)) ** 7 / sig, ours=sig * a / ell))
    return rows


def s5a():
    x, z = scales()[2:4]
    ok = abs(x["sig"] - 0.276) < 0.002 and abs(z["sig"] - 0.139) < 0.002 and abs(x["t"] - 0.767) < 0.01
    return ok, "a wall's pull is %.3f and %.3f of one bulk unit (1/l8^7).  At strength one it is %.2f and %.2f l8 " \
        "thick (half its body): %.2f and %.2f of its own reach a; at the strongest a field can be, %.2f and %.2f.  " \
        "Its middle holds %.2f and %.2f of the bulk's greatest density" % (
            x["sig"], z["sig"], x["tl"], z["tl"], x["t"], z["t"], x["tt"], z["tt"], x["sig"] / 2 / x["tl"],
            z["sig"] / 2 / z["tl"])


def s5b():
    rows = scales()
    ok = all(v["th"] > 1e3 and v["low"] < 1e-20 for v in rows)
    v = rows[2]
    return ok, "the heavy field at 10 TeV is %.0e a thick; a field with every scale at 10 TeV pulls %.0e of what is " \
        "needed.  The bulk's own unit is %.1e TeV" % (v["th"], v["low"], v["E"])


def s5c():
    y_, tt, L = sp.symbols("y t L", positive=True)
    kf2 = (6 if not on("light field") else 5) * tt / L
    A = -tt / L * sp.log(sp.cosh(y_ / tt))
    s, up = sp.tanh(y_ / tt), 1 / (tt * sp.cosh(y_ / tt))
    kV = kf2 / (2 * tt ** 2) * (1 - s ** 2) - 21 * s ** 2 / L ** 2
    e1 = sp.simplify((sp.diff(A, y_, 2) + kf2 * up ** 2 / 6).rewrite(sp.exp))
    e2 = sp.simplify((21 * sp.diff(A, y_) ** 2 - kf2 * up ** 2 / 2 + kV).rewrite(sp.exp))
    f = lambda q: (lambda p: p / 2 * math.sqrt(math.pi) * gamma(p / 2) / gamma((p + 1) / 2))(5 * q)
    return e1 == 0 and e2 == 0, "one smooth wall of the heavy field's kind solves the 8D law exactly at any " \
        "thickness.  At 0.77 and 0.43 of its reach it holds %.1f and %.1f times the weight of a thin " \
        "one" % (f(0.767), f(0.427))


def s5d():
    x = sp.symbols("x0:8", real=True)
    a = sp.Rational(7, 5)
    bump = lambda w: sp.sqrt(w ** 2 + sp.Rational(1, 4))
    Om = 1 + x[4] / 9 + (bump(x[5]) + bump(x[6]) + bump(x[7])) / a
    eta = np.diag([-1.0] + [1.0] * 7)
    at = {x[i]: sp.Rational(v, 10) for i, v in enumerate((0, 0, 0, 0, 3, 2, 5, -4))}
    Ric, _, G, I = ricci(sp.diag(*[int(e) / Om ** 2 for e in np.diag(eta)]), x, at)
    E = Ric - G * np.einsum("ab,ab->", I, Ric) / 2
    s1 = np.array([float(sp.diff(Om, v).subs(at)) for v in x])
    s2 = np.array([float(sp.diff(Om, v, 2).subs(at)) for v in x])
    om = float(Om.subs(at))
    want = 6 * (np.diag(s2) / om + eta * (-s2.sum() / om + 3.5 * (s1 ** 2).sum() / om ** 2))
    here = lambda wj: Om.subs({x[4]: 0, x[7]: 0, x[6]: wj if not on("alone") else 0})
    need = lambda wj: 6 * sp.diff(bump(x[5]), x[5], 2) / a / here(wj)
    v = [float(need(w).subs(x[5], 0)) for w in (0, a)]  # at the crossing; one reach along
    return abs(E - want).max() < 1e-9 and abs(v[1] / v[0] - 1) > 0.05, "three smooth walls in the crossing shape: " \
        "the slope^2 that wall 1 needs goes as 1/Omega.  One reach along wall 2 it is %.0f%% less.  A field of wall " \
        "1 alone can't do that: the shape is exact for thin walls only" % (
            100 * abs(v[1] / v[0] - 1))


# ------------------------------------------------------------------ S6  a border between two unlike fillings
def border(lam, lp, n=3001):
    """still border between M0 = 1 and M1 = 1 for |dM0|^2 + |dM1|^2 + lam/2 (M0^2 + M1^2 - 1)^2 + lp M0^2 M1^2"""
    m = math.sqrt(lp)
    L = 14 / min(m, math.sqrt(2 * lam))
    x = np.linspace(-L, L, n)
    h = x[1] - x[0]
    chi = np.arctan(np.exp(m * x))
    A, B = np.cos(chi), np.sin(chi)
    D2 = ss.diags([np.ones(n - 3), -2 * np.ones(n - 2), np.ones(n - 3)], [-1, 0, 1]) / h ** 2
    for _ in range(30):
        a, b = A[1:-1], B[1:-1]
        s = a * a + b * b - 1
        f = np.r_[(A[2:] - 2 * a + A[:-2]) / h ** 2 - lam * s * a - lp * a * b * b,
                  (B[2:] - 2 * b + B[:-2]) / h ** 2 - lam * s * b - lp * b * a * a]
        off = -ss.diags(2 * (lam + lp) * a * b)
        J = ss.bmat([[D2 - ss.diags(lam * (s + 2 * a * a) + lp * b * b), off],
                     [off, D2 - ss.diags(lam * (s + 2 * b * b) + lp * a * a)]], format="csc")
        d = sl.spsolve(J, -f)
        A[1:-1] += d[:n - 2]
        B[1:-1] += d[n - 2:]
        if abs(d).max() < 1e-8:
            break
    K = (np.diff(A) ** 2 + np.diff(B) ** 2) / h ** 2
    am, bm = (A[1:] + A[:-1]) / 2, (B[1:] + B[:-1]) / 2
    U = lam / 2 * (am ** 2 + bm ** 2 - 1) ** 2 + lp * am ** 2 * bm ** 2
    return (K + U).sum() * h, abs(K - U).max() / K.max(), abs(A - B[::-1]).max()


def s6a():
    out = [(q, *border(1.0, q)) for q in (0.01, 0.1, 2.0)]
    ratio = [o[1] / math.sqrt(o[0]) for o in out]
    exact = 2 / 3 if not on("half wall") else 1 / 3
    ok = abs(ratio[2] - exact) < 1e-5 and abs(ratio[0] - 1) < 5e-3 and ratio[0] > ratio[1]
    ok = ok and all(o[2] < 1e-4 and o[3] < 1e-2 for o in out)
    return ok, "a still border between two fillings: weight for each area / (v^3 sqrt(lambda')) = %.4f, %.4f, %.4f " \
        "at lambda'/lambda = 0.01, 0.1, 2 (exact: 1 at nought, 2/3 at 2).  Nothing pushes across it (%.0e), its two " \
        "sides mirror each other" % (*ratio, max(o[2] for o in out))


def s6b():
    v, lp, ux = sp.symbols("v lambda_p u_x", positive=True)
    uu = sp.symbols("u", real=True)
    chi = (uu / 2 + sp.pi / 4) if not on("whole angle") else uu + sp.pi / 4
    M0, M1 = v * sp.cos(chi), v * sp.sin(chi)
    kin = sp.simplify((sp.diff(M0, uu) ** 2 + sp.diff(M1, uu) ** 2) * ux ** 2)
    f2, M2 = v ** 2 / 2, lp * v ** 2
    a = sp.simplify(kin - f2 * ux ** 2 / 2)
    b = sp.simplify(sp.expand_trig(lp * M0 ** 2 * M1 ** 2 - f2 * M2 * sp.cos(uu) ** 2 / 2))
    c = sp.simplify(sp.expand_trig(4 * M0 ** 2 * M1 ** 2 / v ** 4 - sp.cos(uu) ** 2))
    A_, B_ = sp.symbols("A B", positive=True)                                # 659's law: A cos^2 u - B sin^2 u
    d = sp.simplify(A_ * sp.cos(uu) ** 2 - B_ * sp.sin(uu) ** 2 - ((A_ + B_) * sp.cos(uu) ** 2 - B_))
    return a == b == c == d == 0, "with the total fixed, the share of the two fillings is an angle u with " \
        "just the heavy field's law: f^2 = v^2/2, mass^2 = lambda' v^2, energy ~ cos^2 u.  675's strength of light " \
        "is 4 |M0|^2 |M1|^2/v^4"


def s6c():
    free = lambda p, f: p[0] * f[1] - p[1] * f[0] == 0
    left, right = (0, 1), ((1, 1) if not on("alike") else (0, 1))
    poles = sum(free((0, m), (0, 1)) for m in range(-4, 5) if m)
    both = [(q, m) for q in range(-4, 5) for m in range(-4, 5) if (q, m) != (0, 0) and free((q, m), left)
            and free((q, m), right)]
    det = left[0] * right[1] - left[1] * right[0]
    split = [(i, j) for i in range(-3, 4) for j in range(-3, 4)
             if (i * left[0] + j * right[0], i * left[1] + j * right[1]) == (1, 0)]
    return not both and abs(det) == 1 and split == [(-1, 1)], "nothing with a charge of either kind is free in both " \
        "fillings (80 tried).  A unit charge at the border comes apart: one unit of the right filling, less one of " \
        "the left.  With like fillings all %d poles tried pass" % poles


def s6d():
    lab = 1 if not on("no step") else 0
    lo, hi = 0.0, 1.5
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.tan(mid) < 2 * ALPHA * lab else (lo, mid)
    return abs(lo - math.atan(2 * ALPHA)) < 1e-12 and lo > 0.01, "light on a border d wide gets a rest mass %.4f " \
        "hbar/(c d) from one whole step of the label: %.0f GeV if d is the heavy field's 10 TeV length.  Our light " \
        "has none" % (
            lo, lo * 1e4)


def s6e():
    th = 0.5 if not on("same place") else 0.0
    pair = [(n + th, 1) for n in (0, -1)] if th else [(0.0, 1), (0.0, 1)]
    mir = lambda p: (-p[0], p[1])                                                     # mirror, then all signs turned
    points = {D: D - 4 for D in range(4, 9)}
    ok = mir(pair[0]) == pair[1] and pair[0] != pair[1] and [D for D, s in points.items() if s == 0] == [4]
    return ok, "the fillings %s and %s are each other's mirror image, so they are equally deep.  A magnetic charge " \
        "of light is a point in four dimensions only; it has %d space directions in five and %d in eight" % (
            pair[0], pair[1], points[5], points[8])


def s6f():
    n, L = 90, 8.0
    h = L / n
    x = np.arange(1, n + 1) * h
    g = 2 * np.arctan(np.tanh(x / 2))
    D = ss.lil_matrix(ss.diags([np.ones(n - 1), -2 * np.ones(n), np.ones(n - 1)], [-1, 0, 1]))
    D[n - 1, n - 2] = 2
    Lap = (ss.kron(D.tocsr(), ss.identity(n)) + ss.kron(ss.identity(n), D.tocsr())).tocsc() / h ** 2
    u = np.minimum.outer(g, g).ravel()
    for _ in range(20):
        d = sl.spsolve(Lap + ss.diags(np.cos(2 * u)), -(Lap @ u + np.sin(2 * u) / 2))
        u = u + d
        if abs(d).max() < 1e-9:
            break
    U = np.zeros((n + 1, n + 1))
    U[1:, 1:] = u.reshape(n, n)
    w = np.ones(n + 1)
    w[0] = w[-1] = 0.5
    own = lambda V: 4 * h * h * (0.5 * (np.diff(V, axis=0) ** 2 @ w).sum() / h ** 2 + 0.5 * (
        w @ np.diff(V, axis=1) ** 2).sum() / h ** 2 + 0.5 * (np.cos(V) ** 2 * np.outer(w, w)).sum())
    one = np.r_[0, g]
    line = 2 * h * (0.5 * (np.diff(one) ** 2).sum() / h ** 2 + 0.5 * (np.cos(one) ** 2 * w).sum())
    edge = own(U) - 2 * line * 2 * L
    first = np.outer(one, np.ones(n + 1))
    apart = own(first) + own(first.T) - 2 * line * 2 * L
    N = n + 1
    D = ss.lil_matrix(ss.diags([np.ones(N - 1), -2 * np.ones(N), np.ones(N - 1)], [-1, 0, 1]))
    D[0, 1] = D[N - 1, N - 2] = 2
    lap = (ss.kron(D.tocsr(), ss.identity(N)) + ss.kron(ss.identity(N), D.tocsr())) / h ** 2
    low = lambda V: float(min(sl.eigs((-lap - ss.diags(np.cos(2 * V).ravel())).tocsc(), k=2, sigma=-1.5,
                                      return_eigenvectors=False).real))
    a, b = low(U), low(first)
    if on("own fields"):
        edge, a = apart, b
    return -7.6 < edge < -7.1 and a < -0.3 and abs(apart) < 1e-9 and abs(b) < 0.02, "two crossing borders of ONE " \
        "pair of fillings: the edge weighs %.2f border-thicknesses and the crossing comes apart (rate^2 %.2f).  Of " \
        "two pairs that don't feel each other: %.0e, and it stays (%.3f)" % (edge / 2, a, apart, abs(b))


# ------------------------------------------------------------------ S7  the corridor's own tension
def s7a():
    ls = [F(9), F(7, 5), F(7, 5), F(7, 5)]
    K2 = sum(1 / v ** 2 for v in ls)
    P = ls[0] * ls[1] * ls[2] * ls[3]
    bulk = -7 * K2 * 16 * P / (7 * 6 * 5 * 4)                                         # sum of Omega^-8 over 16 corners
    pull = [F(12) if i else F(12) * (F(101, 100) if on("one percent") else 1) for i in range(4)]
    wall = sum(p / 6 / v * 8 * P / v / (6 * 5 * 4) for p, v in zip(pull, ls))         # sum of Omega^-7 over 8 corners
    return bulk + wall == 0, "pull of the walls and our plane, the bulk's constant and the bend, summed over the " \
        "outside: %s.  Nothing is left over for a corridor" % (bulk + wall)


def s7b():
    out = []
    for ell in (6.67e-10, 1.0607e-5):
        l5 = (LP ** 2 * ell) ** (1 / 3)
        rh = 1.52e9 * l5
        out.append((3 * rh ** 2 / ell) / (3 * math.pi * rh / 4))                      # sigma 4 pi r^2 against 2E/r
    ok = abs(out[0] / 1.6e-8 - 1) < 0.1 and abs(out[1] / 2.6e-11 - 1) < 0.1
    slope, fill = 1, 1 if not on("no filling") else 0                       # a border at rest: half slope, half filling
    across, along = F(slope - fill, slope + fill), F(-slope - fill, slope + fill)
    return ok and across == 0 and along == -1, "a sheet that lies along the corridor and has our plane's pull fills " \
        "%.1e or %.1e of the sum 2E/r.  One that stands across it draws %d of its weight along the corridor, and " \
        "bends light inward by its weight" % (out[0], out[1], across)


CHECKS = [("S1a", s1a), ("S1b", s1b), ("S1c", s1c), ("S1d", s1d), ("S2a", s2a), ("S2b", s2b), ("S2c", s2c),
          ("S2d", s2d), ("S2e", s2e), ("S2f", s2f), ("S2g", s2g), ("S3a", s3a), ("S3b", s3b), ("S3c", s3c),
          ("S3d", s3d), ("S3e", s3e), ("S4a", s4a), ("S4b", s4b), ("S4c", s4c), ("S4d", s4d),
          ("S4e", s4e), ("S5a", s5a), ("S5b", s5b),
          ("S5c", s5c), ("S5d", s5d), ("S6a", s6a), ("S6b", s6b), ("S6c", s6c), ("S6d", s6d), ("S6e", s6e),
          ("S6f", s6f), ("S7a", s7a), ("S7b", s7b)]
MUTANTS = {"heavy light": "S1a", "double step": "S1b", "one kind each": "S1c", "two steps": "S1d",
           "wrong twist": "S2a", "pole of two": "S2b", "fixed circle": "S2c", "round": "S2d", "closed": "S2e",
           "wrong sign": "S2f", "half": "S2g", "electric": "S3a", "plain charges": "S3b", "half circle": "S3c",
           "no colour": "S3d", "squared": "S3e", "our size": "S4e", "filling": "S4a", "loose": "S4b",
           "one more": "S4c", "half trace": "S4d", "cube": "S5a", "wide walls": "S5b", "light field": "S5c",
           "alone": "S5d", "half wall": "S6a", "whole angle": "S6b", "alike": "S6c", "no step": "S6d",
           "same place": "S6e", "own fields": "S6f", "one percent": "S7a", "no filling": "S7b"}


def run(name, fn):
    global RNG
    RNG = np.random.default_rng(sum(map(ord, name)))
    try:
        ok, text = fn()
    except (AssertionError, StopIteration, ValueError, ZeroDivisionError) as e:
        ok, text = False, "stopped: %r" % (e,)
    return bool(ok), text


def main():
    fns = dict(CHECKS)
    if "--mutants" in sys.argv:
        got = 0
        for m, c in MUTANTS.items():
            MUT.clear()
            MUT.add(m)
            bad = not run(c, fns[c])[0]
            MUT.clear()
            got += bad
            print("mutant %-14s %s %s" % (m, c, "caught" if bad else "NOT CAUGHT"))
        left = [c for c, _ in CHECKS if c not in MUTANTS.values()]
        print("%d/%d mutants caught; checks without one: %s" % (got, len(MUTANTS), left or "none"))
        return 0 if got == len(MUTANTS) and not left else 1
    good = 0
    for name, fn in CHECKS:
        ok, text = run(name, fn)
        good += ok
        print("%s %s  %s" % ("ok  " if ok else "FAIL", name, text))
    if "--selftest" not in sys.argv:
        print("ell (m)   a/l5  a (m)     l8 (m)    unit (TeV) wall's pull  ours (1/l8^7)  t/a  t/a least  heavy " \
            "field/a")
        for v in scales():
            print("%.3e %.2f %.3e %.3e %.2e   %.3f        %.1e      %.2f  %.2f      %.0e" % (
                v["ell"], v["q"], v["a"], v["l8"], v["E"], v["sig"], v["ours"], v["t"], v["tt"], v["th"]))
    print("magnet_sums_754: %d/%d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
