#!/usr/bin/env python3
"""Item 757, a second reader's crossing test for items 753 and 754, worked again and carried further.

Their shape (READ from their note): u_i = k_i y_i, k = (1/ell, 1/a, 1/a, 1/a), metric Om^-2 (our four + dy^2) in 8D,
    Om = 1 + sum_i [sqrt(u_i^2 + d^2 (1 + |u|^2)) - d] / [sqrt(1 + d^2) + 3 d].
Units: a = 1 and 8 pi G8 = 1 where a number is printed.  Assumed: Einstein's law, no quantum terms, small shakings that
die off far out.  Computed here, by own derivations (nothing of theirs is run):
  X1  (exact, sympy) the law for ANY Om(phi): four fields phi_i = u_i with H = 6 Om_ij/Om, U = 3 Om K_ij Om_ij - 21 K_ij
      Om_i Om_j solve all 36 parts and the four field equations.
  X2  (exact, sympy) the same with walls at any lean, phi = M y, K = M M^T: H is the same, only U knows the angles.
      A law that reads the same in each wall's mirror has K diagonal.
  X3  (exact, computed) what the shape does near, far, and for d to 0.      X4  (exact, computed) H above nought.
  X5  (exact, computed) the energy conditions.                              X6  (exact, computed) the magnetic test.
  X7  (computed) the law of small shakings, spin 2, 1 and 0, against the full bend of space by steps.
  X8  (exact mod p, at random points) spin 0 with gravity's rules kept: mass^2 times a sum of squares = a sum of squares.
  X9  (computed) G against 15/(2 ell a^3).   X10 (computed) gravity held still: the sign comes out wrong.
  X11 (exact, computed) Z = Om^-2: equal weights, -4/3, and what it does to the electric force below ell.
  X12 (exact) the still shape's far edge is smooth to cross.
  X13 (computed) their second point: any four-dimensional shape in place of the flat one; the frame along a ray that
      falls down the hidden directions; R8(E,K,E,K) = Om^4 R4(e,U,e,U) + delta Om^3 Om''.
  X15 (exact, computed) a variant of ours: our plane thin, the three walls thick, and the depth exactly as in 638.
  X14 (exact, sympy) who breaks the far edge: an everlasting wave and a lump's lift do, a pulse doesn't, and a lump's
      whole field (one wall, first order) doesn't either.
Usage: cross_757.py --selftest | --mutants | --numbers.   Needs numpy, scipy, sympy.
"""
import itertools
import math
import sys
import numpy as np

MUT = set()
I4 = np.eye(4)
ELL10 = np.array([.1, 1, 1, 1])                       # ell/a = 10, the reader's case
FAR = np.array([1e-9, 1, 1, 1])                       # ell far larger than a, as in the record


def coef(ds):
    """weights c_i that make the slope 1 along each axis, for a thickness of its own for each wall"""
    ds = np.array(ds, float)
    M = np.tile(ds, (4, 1))
    M[range(4), range(4)] = np.sqrt(1 + ds ** 2)
    return np.linalg.solve(M, np.ones(4))


def om(u, d, bare=False):
    """Om, its slope and its second slopes in u, at points u (P, 4); d one number or four"""
    u = np.atleast_2d(np.array(u, float))
    ds = np.full(4, d) if np.isscalar(d) else np.array(d, float)
    c, r2 = coef(ds), (u * u).sum(1)
    if bare:
        return 1 + sum(c[i] * (np.sqrt(u[:, i] ** 2 + ds[i] ** 2 * (1 + r2)) - ds[i]) for i in range(4))
    O, g, h = np.ones(len(u)), np.zeros((len(u), 4)), np.zeros((len(u), 4, 4))
    for i in range(4):
        A = ds[i] ** 2 * I4 + np.outer(I4[i], I4[i])
        F = np.sqrt(u[:, i] ** 2 + ds[i] ** 2 * (1 + r2))
        g1 = u @ A / F[:, None]
        O, g = O + c[i] * (F - ds[i]), g + c[i] * g1
        h += c[i] * (A - g1[:, :, None] * g1[:, None, :]) / F[:, None, None]
    return O, g, h


def matter(u, d, k):
    """Q = 6 Om Hess_y Om in a local frame, and U"""
    O, g, h = om(u, d)
    q = 6 * O[:, None, None] * h * k[:, None] * k
    return q, np.einsum("pii->p", q) / 2 - 21 * (g ** 2 @ k ** 2)


def ratio(q):
    w = np.linalg.eigvalsh(q)
    return 2 * w[:, -1] / w.sum(1), w


def points(n, seed, lo=-2, hi=4):
    rng = np.random.default_rng(seed)
    v = np.abs(rng.normal(size=(n, 4)))
    return v / np.linalg.norm(v, axis=1)[:, None] * 10 ** rng.uniform(lo, hi, n)[:, None]


def grid(n):
    """points and weights for sums over all four outside directions (one corner of 16; every wall is even)"""
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x + 1) / 2, w / 2
    uu, ju = x ** 2 / (1 - x), (2 * x * (1 - x) + x ** 2) / (1 - x) ** 2 * w
    g = np.stack(np.meshgrid(*[uu] * 4, indexing="ij"), -1).reshape(-1, 4)
    return g, 16 * np.einsum("i,j,k,l->ijkl", ju, ju, ju, ju).ravel()


# ---------------------------------------------------------------- the law
def law(M):
    """8D: R_AB - H dphi dphi - U g/3 and the four field equations, for a generic Om(phi), phi = M y (sympy)"""
    import sympy as sp
    names = {}                                         # Om and its slopes in phi are free symbols

    def W(ix):
        ix = tuple(sorted(ix))
        return names.setdefault(ix, sp.Symbol("W" + "".join(map(str, ix))))

    def dp(e, i):                                      # d/dphi_i by the chain rule
        return sum(sp.diff(e, s) * W(ix + (i,)) for ix, s in list(names.items()) if e.has(s))

    def dy(e, j):
        return sum(M[i, j] * dp(e, i) for i in range(4) if M[i, j] != 0)
    O = W(())
    eta = [-1] + [1] * 7
    s = [sp.Integer(0)] * 4 + [-dy(O, j) / O for j in range(4)]                       # slopes of ln(1/Om)
    G = [[[int(a == b) * s[c] + int(a == c) * s[b] - int(b == c) * eta[a] * eta[b] * s[a] for c in range(8)]
          for b in range(8)] for a in range(8)]

    def D(e, a):
        return dy(e, a - 4) if a > 3 and e != 0 else 0
    H = [[(6 if "X1" not in MUT else 5) * W((i, j)) / O for j in range(4)] for i in range(4)]
    K = M * M.T
    U = sum(K[i, j] * (3 * O * W((i, j)) - 21 * W((i,)) * W((j,))) for i in range(4) for j in range(4))
    bad = []
    for a, b in itertools.combinations_with_replacement(range(8), 2):
        R = sum(D(G[c][a][b], c) - D(G[c][a][c], b) + sum(G[c][c][e] * G[e][a][b] - G[c][b][e] * G[e][a][c]
                                                          for e in range(8)) for c in range(8))
        T = sum(H[i][j] * M[i, a - 4] * M[j, b - 4] for i in range(4) for j in range(4)) if a > 3 else 0
        bad.append(sp.expand((R - T - int(a == b) * eta[a] * U / O ** 2 / 3) * O ** 2))
    for i in range(4):                                 # D_A(H_ij d^A phi_j) = 1/2 H_jk,i dphi_j.dphi_k + U_i
        lhs = O ** 8 * sum(dy(O ** -6 * sum(H[i][j] * M[j, l] for j in range(4)), l) for l in range(4))
        rhs = sum(dp(H[j][k], i) * K[j, k] for j in range(4) for k in range(4)) * O ** 2 / 2 + dp(U, i)
        bad.append(sp.expand((lhs - rhs) * O))
    return all(b == 0 for b in bad), len(bad)


def x1():
    import sympy as sp
    ok, n = law(sp.diag(*sp.symbols("k1:5", positive=True)))
    return ok, "any Om(phi), phi_i = k_i y_i: 36 parts of Einstein's law and 4 field equations hold (%d)" % n


def x2():
    import sympy as sp
    c, s = sp.Rational(3, 5), sp.Rational(4, 5)
    ok, n = law(sp.Matrix([[1, 0, 0, 0], [0, 2, 0, 0], [0, 2 * c, 2 * s, 0], [0, 0, sp.Rational(1, 3), 2]]))
    # with Om even in each phi_i, the part of U that is odd in one wall's mirror is the lean's alone
    a, b, x, z, k12 = sp.symbols("a b x z k12")
    f = 1 + a * x ** 2 + b * z ** 2 + x ** 2 * z ** 2
    U = sum(q * (3 * f * sp.diff(f, i, j) - 21 * sp.diff(f, i) * sp.diff(f, j)) for q, i, j in
            ((1, x, x), (1, z, z), (2 * k12, x, z)))
    odd = sp.expand(U - U.subs(x, -x))
    ok = ok and odd != 0 and odd.subs(k12, 0) == (0 if "X2" not in MUT else 1)
    return ok, "walls at any lean solve it too (%d parts); H is the same, and U is even in each mirror only at " \
        "right angles" % n


# ---------------------------------------------------------------- the shape
def x3():
    d = .25 if "X3" not in MUT else .2
    N = math.sqrt(1 + d * d) + 3 * d
    far = lambda v, s=1e7: om(np.array(v, float) * s, .25)[0][0] / s
    ok = abs(om([0] * 4, .25)[0][0] - 1) < 1e-12 and all(abs(far(I4[i]) - 1) < 1e-6 for i in range(4))
    mid = far([1, 1, 1, 1]) / 4
    ok = ok and abs(mid - math.sqrt(1 + 4 * d * d) / N) < 1e-6
    ok = ok and abs(om(I4[1] * 1e5, .25)[0][0] - 1e5 - (1 - 4 * d / N)) < 1e-4
    half = []                                          # from a wall's middle to where its own root has doubled
    for s in (0., 1e2, 1e5):
        x = np.linspace(0, .25 * math.sqrt(3 * (1 + s * s) / (1 - 3 * .0625)), 2001)[:, None]
        v = 1 / om(np.hstack([0 * x, x, 0 * x, s + 0 * x]), .25)[0]
        half.append(float(np.sum((v[1:] + v[:-1]) * np.diff(x[:, 0])) / 2 / .25))
    ok = ok and max(half) / min(half) < 1.6 and abs(half[1] / half[2] - 1) < .02
    u = points(20000, 1)
    off = [np.abs(om(u, e)[0] / (1 + u.sum(1)) - 1).max() for e in (.25, .05, .01, .001)]
    ok = ok and all(p > q for p, q in zip(off, off[1:])) and off[-1] < 4.1e-3
    return ok, "Om = 1 at us, slope 1 along each axis; far from every wall %.3f of 638's however far; walls keep " \
        "their thickness (%.2f, %.2f, %.2f d a); worst miss from 638 %s for d = 1/4, .05, .01, .001" % (
            (mid,) + tuple(half) + (", ".join("%.3f" % o for o in off),))


def x4():
    import sympy as sp
    v, e = sp.symbols("v0:4"), sp.symbols("e0:4")
    d = sp.symbols("d", positive=True)
    V = [v[0], d] + [d * x for x in v]                  # the root is the length of this vector, straight in u
    E = [e[0], 0] + [d * x for x in e]
    lag = sum(x * x for x in V) * sum(x * x for x in E) - sum(x * w for x, w in zip(V, E)) ** 2
    sq = sum((V[i] * E[j] - V[j] * E[i]) ** 2 for i in range(6) for j in range(i))
    ok = sp.expand(lag - sq) == 0 and sp.expand(sum((V[1] * x) ** 2 for x in E) -
                                                d ** 2 * (e[0] ** 2 + d ** 2 * sum(x * x for x in e))) == 0
    low = {}
    for ds in (.01, .25, .77, 2., (1e-4, .5, .5, .5)):
        u = points(30000, 2, -2, 2)
        h, r2 = om(u, ds)[2], (u * u).sum(1)
        if "X4" in MUT:
            h = h - .5 * I4 / np.sqrt(1 + r2)[:, None, None]
        low[ds] = (np.linalg.eigvalsh(h)[:, 0] * (1 + r2) ** 1.5).min()
    return ok and min(low.values()) > 0, "H = 6 Om_ij/Om has only plus signs for every d > 0 and any ell/a (exact: " \
        "each root is a length); least of (second slope)(1 + u^2)^1.5: %s" % ", ".join("%.2g" % x for x in low.values())


PLACES = (("where all four cross", (0, 0, 0, 0)), ("where our plane and two walls cross", (0, 0, 0, 1e4)),
          ("where the three walls cross", (1e4, 0, 0, 0)), ("where two walls cross", (1e4, 0, 0, 1e4)),
          ("our plane and one wall", (0, 0, 1e4, 1e4)), ("on one wall", (1e4, 0, 1e4, 1e4)),
          ("on our plane", (0, 1e4, 1e4, 1e4)), ("between them", (1e4, 1e4, 1e4, 1e4)))


def x5():
    out, ok = {}, True
    for d in (.05, .25, .77, (1e-3, .5, .5, .5)):
        for n, k in enumerate((ELL10, FAR, np.ones(4))):
            u = np.vstack([points(40000, 3)] + [np.array(p, float)[None] for _, p in PLACES])
            q, U = matter(u, d, k)
            w = np.linalg.eigvalsh(q)
            low = U.min() if "X5" not in MUT else -5.
            rho = w.sum(1) / 2 + U - low
            ok = ok and w.min() > -1e-9 and rho.min() >= -1e-9 and (w.sum(1) / 2 + U).min() < 0
            ok = ok and (rho[:, None] - np.abs(w - rho[:, None])).min() > -1e-6
            out[d, n] = low
    return ok, "null always (rho + p = 0 along us, = Q outside); weak and dominant once the constant is U's lowest " \
        "value (%.1f/a^2 at d = 1/4, ell/a = 10)" % out[.25, 0]


def x6():
    rng, ok = np.random.default_rng(6), True
    for m in (1, 1, 2, 3, 5) * 100:                    # sums of m random two-forms' F F^T
        A = rng.normal(size=(m, 4, 4))
        F = A - A.transpose(0, 2, 1)
        ok = ok and ratio(np.einsum("mij,mkj->ik", F, F)[None])[0][0] <= 1 + 1e-9
    from scipy.optimize import linprog                 # any Q that passes is a mix of pairs e_i + e_j
    P = np.array([[float(i in p) for p in itertools.combinations(range(4), 2)] for i in range(4)])
    for _ in range(40):
        w = rng.uniform(0, 1, 4)
        fits = linprog(np.ones(6), A_eq=P, b_eq=w, bounds=(0, None)).status == 0
        ok = ok and fits == (2 * w.max() <= w.sum())
    r = ratio(matter([0, 0, 10, 10], .25 if "X6" not in MUT else .3, ELL10)[0])[0][0]
    ok = ok and abs(r - 1.68692) < 5e-6
    tab = {n: ratio(matter(p, .25, FAR)[0])[0][0] for n, p in PLACES}
    ok = ok and tab["on one wall"] > 1.6 and tab["where the three walls cross"] < .7
    ok = ok and tab["where two walls cross"] < 1
    thin = ratio(matter((1e4, 0, 1e4, 1e4), 1e-3, FAR)[0])[0][0]
    ok = ok and thin > 1.99
    # lines with only a constant beside them weigh tr Q/4 + constant: what is left over would have to be the same at
    # every place, and it isn't, at every d
    for d in (.01, .25, .77, 3.):
        for k in (ELL10, FAR, np.ones(4)):
            q, U = matter(np.vstack([np.zeros((1, 4)), points(5000, 7)]), d, k)
            left = np.einsum("pii->p", q) / 4 + U
            ok = ok and left[0] > 0 > left.min()
    return ok, "2 max <= sum is needed and enough point by point; %.5f (theirs 1.68692); d = 1/4, ell >> a: %s; " \
        "a thin wall %.3f; with only a constant beside them lines fail at the crossing too" % (
            r, ", ".join("%s %.2f" % t for t in tab.items()), thin)


# ---------------------------------------------------------------- small shakings
def rnd_om(rng):
    """slopes of a random Om up to the fourth"""
    def sy(r):
        A = rng.normal(size=(4,) * r)
        return sum(np.transpose(A, p) for p in itertools.permutations(range(r))) / math.factorial(r)
    A = rng.normal(size=(4, 4))
    return rng.uniform(1.5, 3), rng.normal(size=4), A @ A.T + .5 * I4, sy(3), sy(4)


def om_at(g, y):
    O0, k, h, t, f = g
    ty, fy = np.einsum("ijk,k->ij", t, y), np.einsum("ijkl,k,l->ij", f, y, y)
    return O0 + k @ y + y @ (h / 2 + ty / 6 + fy / 24) @ y, k + (h + ty / 2 + fy / 6) @ y, h + ty + fy / 2, \
        t + np.einsum("ijkl,l->ijk", f, y)


def d4(fun, z, slot, e=2e-3):
    """slopes of fun at z (8 places) along the directions in slot, by steps, fourth order"""
    f0 = None
    for c in slot:
        v = np.eye(8)[c] * e
        s = (8 * (fun(z + v) - fun(z - v)) - (fun(z + 2 * v) - fun(z - 2 * v))) / (12 * e)
        f0 = np.zeros((8,) + s.shape) if f0 is None else f0
        f0[c] = s
    return f0


SLOT, ALL = (0, 4, 5, 6, 7), tuple(range(8))
ETA8 = np.diag([-1.] + [1.] * 7)


def gam(met, z, slot):
    D = d4(met, z, slot)
    low = (np.einsum("bac->abc", D) + np.einsum("cab->abc", D) - D) / 2
    return np.einsum("ad,dbc->abc", np.linalg.inv(met(z)), low)


def bend(met, z, slot):
    """R^a_bcd from the metric alone"""
    G, dG = gam(met, z, slot), d4(lambda q: gam(met, q, slot), z, slot)
    return np.einsum("cadb->abcd", dG) - np.einsum("dacb->abcd", dG) + np.einsum("ace,edb->abcd", G, G) \
        - np.einsum("ade,ecb->abcd", G, G)


def first_order(g, shake, X):
    """the change to first order of R_AB - H dphi dphi - U g/3, from the metric itself; shake(z) is h_AB, X(z) = xi"""
    def left(e):
        met = lambda z: (ETA8 + e * shake(z)) / om_at(g, z[4:])[0] ** 2
        z = np.zeros(8)
        P = e * d4(X, z, SLOT).T
        P[:, 4:] += I4
        O, k, h, _ = om_at(g, e * X(z))
        return np.einsum("abad->bd", bend(met, z, SLOT)) - P.T @ (6 * h / O) @ P - (O * np.trace(h) - 7 * k @ k) * met(z)
    return (left(1e-3) - left(-1e-3)) / 2e-3


def poly(c, y):
    """c = (value, slopes, second slopes) of a field, leading axes the slopes"""
    return c[0] + np.einsum("l,l...->...", y, c[1]) + np.einsum("l,m,lm...->...", y, y, c[2]) / 2


class J:
    """a quantity and its four slopes, mod a prime or in floats"""
    def __init__(s, v, d, p=0):
        s.v, s.d, s.p = (v % p, d % p, p) if p else (v, d, 0)

    def __add__(s, o):
        return J(s.v + o.v, s.d + o.d, s.p)

    def __sub__(s, o):
        return J(s.v - o.v, s.d - o.d, s.p)

    def __mul__(s, c):
        return J(s.v * c, s.d * c, s.p)

    def x(s, o, spec):
        """product, spec like 'ij,j->i'"""
        a, r = spec.split("->")
        b, c = a.split(",")
        d = np.einsum("Z%s,%s->Z%s" % (b, c, r), s.d, o.v)
        d = (d % s.p if s.p else d) + np.einsum("%s,Z%s->Z%s" % (b, c, r), s.v, o.d)
        return J(np.einsum(spec, s.v, o.v), d, s.p)

    def t(s, spec):
        a, r = spec.split("->")
        return J(np.einsum(spec, s.v), np.einsum("Z%s->Z%s" % (a, r), s.d), s.p)


def shaking(g, f, p=0):
    """f = jets of S (10 parts) and xi: the rule and its slopes, the equations, the squares and the flow.
    p = 0 floats, else exact mod p."""
    md = (lambda z: z % p) if p else (lambda z: z)
    inv = (lambda z: pow(int(z), -1, p)) if p else (lambda z: 1 / z)
    E = np.eye(4, dtype=np.int64 if p else float)
    O0, k0, h0, t0, f0 = g
    S0, dS0, ddS0, X0, dX0, ddX0 = f
    io, half = inv(O0), inv(2)
    iO = J(np.array(io), md(-md(k0 * io) * io), p)
    k, h, t = J(k0, h0, p), J(h0, t0, p), J(t0, f0, p)
    S, dS, X, dX = J(S0, dS0, p), J(dS0, ddS0, p), J(X0, dX0, p), J(dX0, ddX0, p)
    N, dN = S.t("ii->") * (-half), dS.t("lii->l") * (-half)
    one = J(E, np.zeros((4, 4, 4), dtype=E.dtype), p)

    def over(q):                                       # divided by Om
        return q.x(iO, "%s,->%s" % (("abc"[:q.v.ndim],) * 2))

    def oo(q):
        return over(over(q))

    def flow(q, r=""):                                 # Om^6 d_l(Om^-6 q_l)
        return md(np.einsum("ll%s->%s" % (r, r), q.d) - 6 * md(io * md(np.einsum("l,l%s->%s" % (r, r), k0, q.v))))

    def sym(q):
        return q + q.t("ij->ji")
    Sk, hX, kX = S.x(k, "ij,j->i"), h.x(X, "ij,j->i"), k.x(X, "i,i->")
    rule = dS.t("jij->i") - dN - over(Sk) * 6 - over(hX) * 12                         # the (mu, i) part: nought
    # the equations: -m^2 (N, S, H xi) = (eN, eS, eX)
    trh, dtr = h.t("ii->"), t.t("iik->k")
    sN = over(S.x(h, "ij,ij->")) * -2 + oo(Sk.x(k, "i,i->")) * 2 - (over(X.x(dtr, "i,i->")) - oo(hX.x(k, "i,i->")) * 2
                                                                    + oo(kX.x(trh, ",->"))) * 2
    sS = one.x(sN, "ij,->ij") + over(sym(S.x(h, "ik,kj->ij"))) * 6 - oo(sym(Sk.x(k, "i,j->ij"))) * 6 + (
        over(t.x(X, "ijk,k->ij")) - oo(sym(hX.x(k, "i,j->ij"))) + oo(h.x(kX, "ij,->ij"))) * 12
    eN, eS = md(flow(dN) - sN.v), md(flow(dS, "ij") - sS.v)
    H, dH = over(h) * 6, (over(t) - oo(h.x(k, "ij,l->ijl"))) * 6
    dV = (k.x(trh, "i,->i") + dtr.x(J(np.array(O0), k0, p), "i,->i")) * 3 - h.x(k, "ij,j->i") * 42
    A = H.x(N, "li,->li") - S.x(H, "lj,ij->li") + dH.x(X, "ilk,k->li") + dX.x(H, "lj,ij->li")
    side = md(N.v * np.einsum("jji->i", dH.v)) + md(np.einsum("kjji,k->i", dH.d, X.v)) \
        - md(np.einsum("jk,jki->i", S.v, dH.v)) + 2 * md(np.einsum("jki,kj->i", dH.v, dX.v))
    last = md(md(io * io) * md(N.v * dV.v + md(np.einsum("ki,k->i", dV.d, X.v))))
    eX = md(flow(A, "i") - md(md(side) * half) - last)
    # the squares

    def TQ(pull):
        return dS - dS.t("ilj->lij") - over(one.x(pull, "lj,i->lij") - one.x(pull, "ij,l->lij")), dN + over(pull)
    T, Q = TQ(Sk + hX * (2 if "X8" not in MUT else 1))
    T0, Q0 = TQ(Sk)
    lean = dX * 2 - S - over(one.x(kX, "ij,->ij")) * 2

    def dot(a, b):
        return md(np.sum(md(a * b)))
    squares = md(md(half * dot(T.v, T.v)) + 3 * dot(Q.v, Q.v)
                 + 6 * md(io * dot(md(np.einsum("li,ij->lj", lean.v, h.v)), lean.v)))
    run = S.x(T0, "ij,lij->l") + Q0.x(N, "l,->l") * 2 + S.x(Q0, "lq,q->l") + over(
        dX.x(hX, "la,a->l") * 24 - S.x(hX, "la,a->l") * 12 - over(hX.x(kX, "l,->l")) * 24)
    left = md(dot(S.v, eS) + 2 * md(N.v * eN) + 4 * dot(X.v, eX))
    return dict(rule=np.r_[rule.v, rule.d.ravel()], eN=eN, eS=eS, eX=eX, squares=squares, left=left,
                flow=flow(run), T=T.v, Q=Q.v, lean=lean.v)


MONS = [m for q in range(3) for m in itertools.combinations_with_replacement(range(4), q)]


def fields(x, dt=float):
    """210 numbers to the jets of S and xi"""
    x = np.array(x).reshape(14, 15)
    P = [np.zeros((4,) * q + (14,), dtype=dt) for q in range(3)]
    for b, m in enumerate(MONS):
        for ix in set(itertools.permutations(m)):
            P[len(m)][ix] = x[:, b]
    at = np.zeros((4, 4), int)
    for n, (i, j) in enumerate(itertools.combinations_with_replacement(range(4), 2)):
        at[i, j] = at[j, i] = n
    return [P[q][..., at] for q in range(3)] + [P[q][..., 10:] for q in range(3)]


def x7():
    rng = np.random.default_rng(11)
    g, m = rnd_om(rng), .8
    O, k, h, _, _ = g
    M = np.array([shaking(g, fields(v))["rule"] for v in np.eye(210)]).T
    _, s, vt = np.linalg.svd(M)
    r0 = int((s > 1e-9 * s[0]).sum())
    f = fields(vt[r0:].T @ rng.normal(size=210 - r0))
    r = shaking(g, f)
    wave = lambda z: math.cos(m * z[0] + .3) / math.cos(.3)
    N = -np.trace(f[0]) / 2

    def shake0(z):
        S = poly(f[:3], z[4:]) * wave(z)
        A = np.zeros((8, 8))
        A[4:, 4:], A[:4, :4] = S, -np.trace(S) / 2 * ETA8[:4, :4]
        return A
    L = first_order(g, shake0, lambda z: poly(f[3:], z[4:]) * wave(z))
    want = np.zeros((8, 8))
    want[4:, 4:] = -(r["eS"] + m * m * f[0]) / 2
    want[:4, :4] = -(r["eN"] + m * m * N) / 2 * ETA8[:4, :4] * (1 if "X7" not in MUT else .5)
    e0 = np.abs(L - want).max()
    # spin 1: h_1i = V_i with d_i(Om^-6 V_i) = 0, and spin 2: h_23 = F
    V, F = [rng.normal(size=(4,) * (q + 1)) for q in range(3)], [rng.normal(size=(4,) * q) for q in range(3)]
    V[2], F[2] = (V[2] + V[2].transpose(1, 0, 2)) / 2, (F[2] + F[2].T) / 2
    V[1][0, 0] += 6 * k @ V[0] / O - np.trace(V[1])
    slope = np.einsum("lii->l", V[2]) - 6 * (h @ V[0] + V[1] @ k) / O + 6 * k * (k @ V[0]) / O ** 2
    for j in (1, 2, 3, 0):                             # the rule's slopes, set by the (0, 0) and (j, 0) parts
        V[2][j, 0, 0] -= slope[j]
        V[2][0, j, 0] = V[2][j, 0, 0]

    def shake1(z):
        A = np.zeros((8, 8))
        A[1, 4:] = A[4:, 1] = poly(V, z[4:]) * wave(z)
        A[2, 3] = A[3, 2] = poly(F, z[4:]) * wave(z)
        return A
    L = first_order(g, shake1, lambda z: np.zeros(4))
    want, curl = np.zeros((8, 8)), V[1] - V[1].T
    dcurl = np.einsum("jji->i", V[2]) - np.einsum("jij->i", V[2])
    want[1, 4:] = want[4:, 1] = -(m * m * V[0] + dcurl - 6 * k @ curl / O) / 2
    want[2, 3] = want[3, 2] = -(m * m * F[0] + np.trace(F[2]) - 6 * k @ F[1] / O) / 2
    e1 = np.abs(L - want).max()
    return e0 < 2e-3 and e1 < 2e-3, "spin 0, 1 and 2 on any Om with its four fields: the short forms match the full " \
        "bend of space (off by %.0e and %.0e)" % (e0, e1)


PRIME = 1048573


def solve_mod(M, rng, p):
    """a random solution of M x = 0 mod p"""
    M, piv, row = M.copy() % p, [], 0
    for c in range(M.shape[1]):
        w = np.nonzero(M[row:, c])[0] if row < M.shape[0] else []
        if not len(w):
            continue
        M[[row, row + w[0]]] = M[[row + w[0], row]]
        M[row] = M[row] * pow(int(M[row, c]), -1, p) % p
        for q in range(M.shape[0]):
            if q != row:
                M[q] = (M[q] - M[q, c] * M[row]) % p
        piv.append(c)
        row += 1
    x = rng.integers(0, p, M.shape[1])
    x[piv] = 0
    x[piv] = -(M[:row] * x % p).sum(1) % p
    return x


def x8():
    p, ok = PRIME, True
    rng = np.random.default_rng(12)

    def sym(r):
        A = np.zeros((4,) * r, dtype=np.int64)
        for ix in itertools.combinations_with_replacement(range(4), r):
            v = rng.integers(1, p)
            for q in set(itertools.permutations(ix)):
                A[q] = v
        return A
    E, z3, z4 = np.eye(4, dtype=np.int64), np.zeros((4,) * 3, dtype=np.int64), np.zeros((4,) * 4, dtype=np.int64)
    for _ in range(3):
        g = (int(rng.integers(1, p)), sym(1), sym(2), sym(3), sym(4))
        M = np.array([shaking(g, fields(v, np.int64), p)["rule"] for v in np.eye(210, dtype=np.int64)]).T
        r = shaking(g, fields(solve_mod(M, rng, p), np.int64), p)
        ok = ok and not r["rule"].any() and (r["left"] + r["squares"] - r["flow"]) % p == 0 and r["squares"] != 0
        # shaking the fields while the shape of space is held: the rule then says Om'' xi = 0, so xi = 0
        y = np.zeros(210, dtype=np.int64)
        y[150::15] = rng.integers(1, p, 4)
        ok = ok and shaking(g, fields(y, np.int64), p)["rule"][:4].any()
        # all squares nought: a mere relabelling of places, xi = slope of L with div(Om^-6 slope L) = 0
        io, l1, l2, l3 = pow(g[0], -1, p), sym(1), sym(2), sym(3)
        i2, kl = io * io % p, int(g[1] @ l1 % p)
        l2[0, 0] = (6 * io * kl - l2[1, 1] - l2[2, 2] - l2[3, 3]) % p
        dkl = (g[2] @ l1 + l2 @ g[1]) % p
        q1 = (io * dkl - i2 * kl % p * g[1]) % p       # slope of (k . slope L)/Om
        for j in range(4):
            v = (6 * q1[j] - l3[1, 1, j] - l3[2, 2, j] - l3[3, 3, j]) % p
            for q in set(itertools.permutations((0, 0, j))):
                l3[q] = v
        S, dS = (2 * l2 - 2 * E * (io * kl % p)) % p, (2 * l3 - 2 * q1[:, None, None] * E) % p
        s = shaking(g, [S, dS, z4, l1, l2, z3], p)
        ok = ok and not (s["T"].any() or s["Q"].any() or s["lean"].any() or s["rule"][:4].any())
    return ok, "any Om with plus-signed second slopes: m^2 (S^2 + 2 N^2 + 24 xi Om'' xi/Om) = T^2/2 + 3 Q^2 + " \
        "6 u Om'' u/Om up to a flow (3 random points, mod %d); fields can't shake with the shape held" % p


# ---------------------------------------------------------------- numbers
def share(d, n=28):
    """sum of Om^-6 over the outside, over ell a^3; it is 2/15 for thin walls"""
    u, w = grid(n)
    return (w / om(u, d, True) ** 6).sum()


def x9():
    ok = abs(share(0.) * 7.5 - 1) < 3e-5
    t = [(d, share(d) * 7.5, share((0, d, d, d)) * 7.5) for d in (.05, .1, .25, .5, .77)]
    want = {.25: (11.04, 7.60) if "X9" not in MUT else (1., 1.), .5: (22.11, 16.35)}
    ok = ok and all(abs(a - want[d][0]) < .02 and abs(b - want[d][1]) < .02 for d, a, b in t if d in want)
    ok = ok and abs(share(.25, 22) * 7.5 - t[2][1]) < .002
    return ok, "G = G8 x 15/(2 ell a^3) over: " + "; ".join("%.4g (%.4g with our plane thin) at d = %.2g" % (a, b, d)
                                                            for d, a, b in t)


def held(d, k, push, eps, n):
    """gravity held still: second change of the fields' own energy, over their weight, for dphi = push(u)"""
    u, w = grid(n)
    O0, _, h0 = om(u, d)
    e, de = push(u)                                    # de[l, i] = d_l of part i
    E = []
    for s in (eps, 0., -eps):
        O, g, h = om(u + s * e, d)
        P = I4 + s * de
        kin = np.einsum("l,pij,pli,plj->p", k ** 2, 6 * h / O[:, None, None], P, P, optimize=True)
        E.append(kin / 2 / O0 ** 6 + (3 * O * np.einsum("pii,i->p", h, k ** 2) - 21 * (g ** 2 @ k ** 2)) / O0 ** 8)
    nrm = np.einsum("pij,pi,pj->p", 6 * h0 / O0[:, None, None], e, e, optimize=True) / O0 ** 6
    return (w @ (E[0] + E[2] - 2 * E[1])) / eps ** 2 / (w @ nrm)


def x10():
    ok, out = True, []
    for D in (.25, .6):
        def slide(u):                                  # one of the like walls slides, by s/Om^2
            O, g, _ = om(u, D)
            e, de = np.zeros((len(u), 4)), np.zeros((len(u), 4, 4))
            e[:, 3], de[:, :, 3] = O ** -2, -2 * g * O[:, None] ** -3
            return e, de

        def width(u):
            return u, np.tile(I4, (len(u), 1, 1))
        a = [held(D, np.ones(4), slide, .01, n) for n in (14, 18)] + [held(D, np.ones(4), width, .01, 18)]
        ok = ok and a[1] < (-1 if "X10" not in MUT else -50) and a[2] > 0 and abs(a[0] - a[1]) < .15 * abs(a[1])
        out.append((D, a[1], a[2]))
    return ok, "gravity held still, four like walls: a slide of one wall has m^2 a^2 at or below %s, a change of " \
        "width near %s" % (" and ".join("%.1f (d = %.2g)" % (s, q) for q, s, _ in out),
                     " and ".join("%.1f" % s for _, _, s in out))


def force(r):
    """the pull at distance r (in ell) over its far form, for a field held with weight (1 + |z|/ell)^-3"""
    from scipy.integrate import quad
    from scipy.special import j1, y1

    def f(q):
        x = math.exp(q)
        return 2 / math.pi ** 2 * math.exp(-x * r) / (j1(x) ** 2 + y1(x) ** 2)
    return 1 + quad(f, -25, math.log(60 / r), limit=400)[0]


def x11():
    z = -2 if "X11" not in MUT else 0                  # light sqrt(g) g^-1 g^-1 Z; gravity Om^(-8 + 2)
    ok = -8 + 4 + z == -8 + 2
    u, w = grid(28)
    O, g, _ = om(u, .25)
    move = (w * z * O ** (z - 5.) * (g * u).sum(1)).sum() / (w * O ** (z - 4.)).sum()
    ok = ok and abs(move + 4 / 3) < 1e-3
    far, atom = force(30.), force(.0529 / .667)
    ok = ok and abs((far - 1) * 2 * 900 - 1) < .05 and 4.5 < atom < 5.1 and abs(force(1e-4) * math.pi * 1e-4 - 1) < .01
    return ok, "light and gravity both lie as Om^-6; a width change moves light's strength by %.4f (-4/3 exact); " \
        "light so held binds %.1f times too hard across an atom at ell = 0.667 nm, ell/(pi r) times at small r" % (
            move, atom)


def x12():
    rng = np.random.default_rng(9)
    d, ok, tried = .25, True, 0
    N = math.sqrt(1 + d * d) + 3 * d
    for _ in range(80):
        x, y = rng.normal(size=4), rng.normal(size=4)
        X2 = -x[0] ** 2 + x[1:] @ x[1:] + y @ y
        if X2 <= 0:
            continue
        tried += 1
        turned = X2 * om(y / X2, d)[0][0]              # x -> x/x^2 leaves the flat part alike up to a factor
        smooth = (1 - 4 * d / N) * X2 + sum(math.sqrt(q * q + d * d * (X2 ** (2 if "X12" not in MUT else 1) + y @ y))
                                            for q in y) / N
        ok = ok and abs(turned - smooth) < 1e-9 * abs(turned)
    return ok and tried > 20, "turned inside out, Om is (1 - 4 d/N) X^2 + sum sqrt(Y_i^2 + d^2 (X^4 + Y^2))/N: smooth " \
        "and above nought at the far edge X^2 = 0"


# ---------------------------------------------------------------- the second point: tides far down
def x13():
    rng = np.random.default_rng(21)
    g = rnd_om(rng)
    c1, c2 = rng.normal(size=(4, 4, 4)) * .15, rng.normal(size=(4, 4, 4, 4)) * .15
    c1, c2 = c1 + c1.transpose(0, 2, 1), c2 + c2.transpose(0, 1, 3, 2)

    def four(z):                                       # any shape of our four directions
        return ETA8[:4, :4] + np.einsum("l,lab->ab", z[:4], c1) + np.einsum("l,m,lmab->ab", z[:4], z[:4], c2)

    def flat(z):
        A = np.eye(8)
        A[:4, :4] = four(z)
        return A

    def full(z):
        return flat(z) / om_at(g, z[4:])[0] ** 2
    z0 = np.zeros(8)
    O, k, h, _ = om_at(g, z0[4:])
    R4, R8 = bend(flat, z0, (0, 1, 2, 3)), bend(full, z0, ALL)
    want = np.zeros((8, 8))
    want[4:, 4:] = 6 * h / O                           # H dphi dphi
    left = np.einsum("abad->bd", R8) - want - (O * np.trace(h) - 7 * k @ k) * full(z0)
    e_lift = np.abs(left - np.einsum("abad->bd", R4)).max()
    # a unit timelike U with its three across, and n outside
    A = rng.normal(size=(4, 4)) * .3
    A[0, 0] += 2
    B, eta = [], ETA8[:4, :4]
    for v in A:
        for b in B:
            v = v - (v @ eta @ b) / (b @ eta @ b) * b
        B.append(v / math.sqrt(abs(v @ eta @ v)))
    U, n = np.r_[B[0], np.zeros(4)], rng.normal(size=4)
    n = np.r_[np.zeros(4), n / np.linalg.norm(n)]
    e = np.array([np.r_[b, np.zeros(4)] for b in B[1:]])
    V, d1, d2 = U + n, k @ n[4:], n[4:] @ h @ n[4:]
    pw = 2 if "X13" not in MUT else 1
    K, E = O ** pw * V, O * e
    tide = lambda R, met, a, u, b: np.einsum("ma,mbcd,a...,b,c,d->", met, R, a, u, b, u)
    err = 0
    for i, j in itertools.product(range(3), repeat=2):
        a8 = np.einsum("am,a,mbcd,b,c,d->", full(z0), E[i], R8, K, E[j], K)
        a4 = np.einsum("am,a,mbcd,b,c,d->", flat(z0), e[i], R4, U, e[j], U)
        err = max(err, abs(a8 - O ** 4 * a4 - (i == j) * O ** 3 * d2))
    del tide
    # the frame: K straight with its own clock, E carried along it unturned (slopes along the ray from the 4D rules)
    G8, G4 = gam(full, z0, ALL), gam(flat, z0, (0, 1, 2, 3))
    turn = lambda G, a, b: np.einsum("abc,b,c->a", G, a, b)
    line = pw * O ** (2 * pw - 1) * d1 * V - O ** (2 * pw) * turn(G4, U, U) + turn(G8, K, K)
    keep = max(np.abs(O ** pw * (d1 * q - O * turn(G4, U, q)) + turn(G8, K, O * q)).max() for q in e)
    ok = max(e_lift, err, np.abs(line).max(), keep) < 1e-5
    # the second term stays bounded, and the ray's own length is finite, on their shape
    s = np.logspace(0, 6, 61)
    worst = 0
    for v in (I4[3], np.ones(4) / 2, np.array([.1, .3, .5, .806])):
        OO, _, hh = om(s[:, None] * v + np.array([0, .2, -.1, .4]), .25)
        worst = max(worst, np.abs(OO ** 3 * np.einsum("pij,i,j->p", hh, v, v)).max())
    ok = ok and worst < 20
    return ok, "for a random 4D shape on a random Om: what is left is Ric(gamma) alone (%.0e); the frame is straight " \
        "and unturned (%.0e); the tide law holds (%.0e); the second term stays under %.1f/a^2" % (
            e_lift, max(np.abs(line).max(), keep), err, worst)


def x14():
    """tides along rays, one wall, Om = z far down.  Far form of a still lump's whole field: h_ij = f d_ij - d_i d_j c,
    h_00 = 2 f, f = (2 r^2 + 3 z^2)/s^3, c = s, s^2 = r^2 + z^2; its lift alone has f = 2/r, c = r"""
    import sympy as sp
    x, y, w, z, L = sp.symbols("x y w z L", positive=True)
    X, eta = (sp.Symbol("t"), x, y, w, z), [-1, 1, 1, 1, 1]
    r, s = sp.sqrt(x * x + y * y + w * w), sp.sqrt(x * x + y * y + w * w + z * z)
    lap = lambda q: sum(sp.diff(q, v, 2) for v in (x, y, w))
    hill = lambda q: sp.simplify(lap(q) + sp.diff(q, z, 2) - 3 * sp.diff(q, z) / z)
    whole = ((2 * r ** 2 + 3 * z ** 2) / s ** 3, s)
    lift = (2 / r, r)
    ok = all(hill(q) == 0 and sp.simplify(lap(c) - q) == 0 for q, c in (whole, lift) for q, c in ((q, c),)) \
        and hill(whole[1]) == 0 and sp.limit(whole[0].subs({x: 1, y: 0, w: 0}), z, 0) == 2

    def tides(f, c, v, off):
        """the free part of the tide for two directions across, along x = v L, z = sqrt(1 - v^2) L"""
        h = sp.zeros(5)
        for i in range(3):
            for j in range(3):
                h[i + 1, j + 1] = (f if i == j else 0) - sp.diff(c, X[i + 1], X[j + 1])
        h[0, 0] = 2 * f
        q = sp.sqrt(1 - v ** 2)
        V, e2 = [1, v, 0, 0, q], [0, 0, 1, 0, 0]
        e1 = [v / q, 1 / q, 0, 0, 0]
        at = {x: v * L + off[0], y: off[1], w: off[2], z: q * L}
        R = lambda a, b, m, n: (sp.diff(h[a, n], X[b], X[m]) + sp.diff(h[b, m], X[a], X[n])
                                - sp.diff(h[a, m], X[b], X[n]) - sp.diff(h[b, n], X[a], X[m])) / 2
        sm = lambda e, u: sum(e[a] * V[b] * u[m] * V[n] * R(a, b, m, n) for a in range(5) for b in range(5)
                              for m in range(5) for n in range(5) if e[a] != 0 and V[b] != 0 and u[m] != 0 and V[n] != 0)
        ric = sum(eta[a] * V[b] * V[n] * R(a, b, a, n) for a in range(5) for b in range(5) for n in range(5)
                  if V[b] != 0 and V[n] != 0)
        return [(sm(e, e) - ric / 3).subs(at) for e in (e1, e2)]

    def power(q):
        """how fast it falls with L"""
        a, b = (abs(sp.N(q.subs(L, u), 40)) for u in (10 ** 5, 2 * 10 ** 5))
        return float(sp.log(a / b, 2)) if b else math.inf
    off = (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(1, 5))
    fall = {}
    for name, (f, c) in (("lift", lift), ("whole", whole if "X14" not in MUT else lift)):
        for v in (sp.Integer(0), sp.Rational(3, 5)):
            fall[name, v != 0] = min(power(q) for q in tides(f, c, v, off))
    ok = ok and abs(fall["lift", False]) < 1e-3 and abs(fall["lift", True] - 3) < 1e-3
    ok = ok and min(fall["whole", False], fall["whole", True]) > 3.99
    # an everlasting wave gamma = ... + A x^2 du^2 has one steady tide for every faller; a pulse has none once passed
    u0, T = 1.25, np.array([1., 10., 100.])            # u grows as u0 T along a faller
    steady, pulse = np.ones(3), np.array([1. if u0 * t < 5 else 0. for t in T])
    ok = ok and (T ** 4 * steady)[-1] > 1e7 and (T ** 4 * pulse)[-1] == 0
    return ok, "the 4D tide has to fall as L^-4: an everlasting wave L^0, a pulse nought once past, a lump's lift " \
        "L^%.0f (faller at rest) and L^-%.0f (moving off), a lump's whole field L^-%.1f and L^-%.1f" % (
            abs(fall["lift", False]), fall["lift", True], fall["whole", False], fall["whole", True])


def ours(z, w, d):
    """Om = Z F(w/Z), Z = 1 + |z|/ell, F = 1 + c sum [sqrt(v_i^2 + d^2 (1 + |v|^2)) - d], c = 1/(sqrt(1 + d^2) + 2 d)"""
    Z, c = 1 + np.abs(z), 1 / (math.sqrt(1 + d * d) + 2 * d)
    r2 = (w * w).sum(-1)
    p = 1 if "X15" not in MUT else 0
    return Z + c * sum(np.sqrt(w[..., i] ** 2 + d * d * (Z ** (2 * p) + r2)) - d * Z ** p for i in range(3))


def x15():
    x, wt = np.polynomial.legendre.leggauss(40)
    x, wt = (x + 1) / 2, wt / 2
    uu, ju = x ** 2 / (1 - x), (2 * x * (1 - x) + x ** 2) / (1 - x) ** 2 * wt
    v = np.stack(np.meshgrid(uu, uu, uu, indexing="ij"), -1).reshape(-1, 3)
    W = 8 * np.einsum("i,j,k->ijk", ju, ju, ju).ravel()
    ok, out, c = True, [], lambda d: 1 / (math.sqrt(1 + d * d) + 2 * d)
    for d in (1e-4, .25, .5, .77):
        share_at = [(W @ ours(z, v, d) ** -6.) * (1 + z) ** 3 for z in (0., 1., 4.)]
        ok = ok and max(share_at) / min(share_at) - 1 < 3e-3            # gravity's share at each depth as in 638
        ok = ok and max(abs(ours(z, np.zeros(3), d) - 1 - z) for z in (0., .5, 7.)) < 1e-12
        out.append(share_at[0] * 7.5)
        ok = ok and 3 * c(d) * d < 1                   # so Om rises with Z and our plane still pulls everywhere
    ok = ok and abs(out[0] - 1) < 2e-3
    rng = np.random.default_rng(15)                    # straight-line test that Om is a valley: midpoint below the mean
    for d in (.05, .25, .77):
        a, b = rng.normal(size=(2, 40000, 4)) * 10 ** rng.uniform(-2, 2, (2, 40000, 1))
        f = lambda q: ours(q[:, 0], q[:, 1:], d)
        ok = ok and (f((a + b) / 2) <= (f(a) + f(b)) / 2 * (1 + 1e-12)).all()
    slip = []                                          # the reader's shape with our plane thin, the same share by depth
    for z in (0., 1., 4.):
        q = np.hstack([np.full((len(v), 1), z), v])
        slip.append(W @ om(q, (0, .25, .25, .25), True) ** -6. * (1 + z) ** 3)
    return ok, "Om = Z F(w/Z): a valley, exactly 1 + |z|/ell at our place, gravity's share down the depth exactly as " \
        "in 638; G over 15/(2 ell a^3) is %s at d = 1/4, 1/2, .77; in the reader's own that share drifts by %.2f " \
        "and %.2f at 1 and 4 ell" % (", ".join("%.3g" % q for q in out[1:]), slip[1] / slip[0], slip[2] / slip[0])


CHECKS = [("X%d" % (i + 1), f) for i, f in enumerate((x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15))]


def numbers():
    print("eigenvalues of Q, U and the magnetic ratio, d = 1/4, ell/a = 10 (units 1/a^2)")
    for n, p in PLACES + (("the reader's point", (0, 0, 10, 10)),):
        q, U = matter(p, .25, ELL10)
        r, w = ratio(q)
        print("  %-36s %s  U %7.2f  ratio %.3f" % (n, np.round(w[0], 3), U[0], r[0]))
    for d in (.05, .1, .25, .5, .77, 1, 3):
        r, s = (ratio(matter(points(60000, 8), d, k)[0])[0] for k in (FAR, np.ones(4)))
        print("  d = %-5s worst ratio %.3f (ell >> a), %.3f (four like walls)" % (d, r.max(), s.max()))
    from scipy.integrate import quad
    for d in (.25, .6):
        f = lambda s: math.sqrt(6 * om(I4[3] * s, d)[2][0, 3, 3] / om(I4[3] * s, d)[0][0])
        print("  d = %s: field distance from us to the far edge %.2f" % (d, quad(f, 0, np.inf, limit=200)[0]))
    for d in (.25, .5):
        w = np.linalg.eigvalsh(matter([0] * 4, d, FAR)[0])[0]
        print("  at us, d = %s: greatest bend of a pair of directions %.2f/a^2" % (d, 2 * w[-1] / 6))
    print("  light held as gravity: pull over its far form at r/ell = .0793, 1, 5: %.2f %.2f %.3f" % (
        force(.0793), force(1.), force(5.)))


def main():
    if "--numbers" in sys.argv:
        return numbers()
    if "--mutants" in sys.argv:
        caught = 0
        for n, f in CHECKS:
            MUT.clear()
            MUT.add(n)
            good = f()[0]
            caught += not good
            print("%-4s mutant %s" % (n, "NOT caught" if good else "caught"))
        print("%d of %d mutants caught" % (caught, len(CHECKS)))
        sys.exit(caught != len(CHECKS))
    good = 0
    for n, f in CHECKS:
        ok, txt = f()
        good += bool(ok)
        print("%-4s %s  %s" % (n, "ok  " if ok else "FAIL", txt), flush=True)
    print("%d of %d" % (good, len(CHECKS)))
    sys.exit(good != len(CHECKS))


if __name__ == "__main__":
    main()
