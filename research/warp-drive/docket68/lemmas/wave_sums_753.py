#!/usr/bin/env python3
"""wave_sums_753.py -- item 753, a second hand: Einstein's equations for the whole 8D bulk, read as a wave equation.

M, 753: "can we also describe gravity in the bulk as a primordial wave/field, considering the bulk is the motion of all
matter? If so, let us use Einstein's field equations to develop the field equations for the primordial gravity of the
8D bulk".  The page is WAVE-SUMS-753.md.  Units c = 1 unless SI is said.  Directions: 0 time, 1-3 ours, 4 the depth z,
5-7 the walls' w.  The shape of 638: g = Omega^-2 (flat), Omega = 1 + |z|/ell + (|w1| + |w2| + |w3|)/a,
K2 = 1/ell^2 + 3/a^2.

COMPUTED, how.  "mod p" is an exact test: the metric and every slope of it at a point are random whole numbers modulo a
28-bit prime, all 36 components, all 8 directions; both sides of an identity are worked out in full and compared.  A
wrong identity passes by luck about once in 10^8.  "sympy" is exact algebra.  "float" is ordinary numbers.
READ in the record: the shape (637), a = 1.53 to 6 l5, ell = 0.667 nm to 10.607 um, l5^3 = l_P^2 ell, G5 = G ell.
ASSUMED: Einstein's law alone (row B8, 328), walls that are a plain push with nothing on their edges, no quantum terms.
RECALLED, not read: Isaacson's average, DeWitt's metric on shapes, Lovelock's tensors.  Each is tested here.

python3 wave_sums_753.py [--selftest | --mutants]        (one process, some 10 s and some 25 s)
"""
import itertools
import math
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402

MUT = set()
P, D, ORD = 268435399, 8, 3
OURS, OUT = [0, 1, 2, 3], [4, 5, 6, 7]
ETA = np.diag([-1] + [1] * 7)
RNG = np.random.default_rng(753)

# ------------------------------------------------------------------ slopes at a point, modulo a prime
MON = [m for k in range(ORD + 1) for m in sorted(x for x in itertools.product(range(k + 1), repeat=D) if sum(x) == k)]
AT = {m: i for i, m in enumerate(MON)}
DEG = np.array([sum(m) for m in MON])


def _pairs(o):
    t = np.array(sorted((AT[tuple(x + y for x, y in zip(a, b))], i, j) for i, a in enumerate(MON)
                        for j, b in enumerate(MON) if DEG[i] + DEG[j] <= o))
    cut = np.flatnonzero(np.r_[True, t[1:, 0] != t[:-1, 0]])
    return t[:, 1], t[:, 2], cut, t[cut, 0]


PAIR = {o: _pairs(o) for o in range(ORD + 1)}
STEP = [[(i, AT[tuple(m[k] + (k == v) for k in range(D))], m[v] + 1) for i, m in enumerate(MON) if DEG[i] < ORD]
        for v in range(D)]


def mul(A, B, spec, o=ORD):
    """product of two jets (first axis: powers of a small number e; second: slopes), indices summed by spec"""
    i, j, cut, k = PAIR[o]
    left, right = spec.split("->")[0].split(",")
    s = "n%s,n%s->n%s" % (left, right, spec.split("->")[1])
    A, B, out = A % P, B % P, None
    for e1 in range(A.shape[0]):
        for e2 in range(A.shape[0] - e1):
            c = np.einsum(s, A[e1][i], B[e2][j]) % P
            c = np.add.reduceat(c, cut, axis=0) % P
            if out is None:
                out = np.zeros((A.shape[0], len(MON)) + c.shape[1:], dtype=np.int64)
            out[e1 + e2][k] += c
    return out % P


def grad(A, ix=range(D)):
    """slope of a jet; the new index comes first"""
    out = np.zeros(A.shape[:2] + (len(list(ix)),) + A.shape[2:], dtype=np.int64)
    for n, v in enumerate(ix):
        t = np.array(STEP[v])
        out[:, t[:, 0], n] = A[:, t[:, 1]] * t[:, 2].reshape((1, -1) + (1,) * (A.ndim - 2)) % P
    return out


def tr(A, spec):
    return np.einsum("en%s->en%s" % tuple(spec.split("->")), A) % P


def rat(a, b=1):
    return int(a) * pow(int(b), -1, P) % P


HALF = rat(1, 2)


def modinv(M):
    n = len(M)
    A = [[int(x) % P for x in r] + [int(i == j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        r = next(r for r in range(c, n) if A[r][c])
        A[c], A[r] = A[r], A[c]
        f = pow(A[c][c], -1, P)
        A[c] = [x * f % P for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % P for x, y in zip(A[r], A[c])]
    return np.array([r[n:] for r in A], dtype=np.int64)


def inverse(g, o=ORD):
    n = g.shape[2]
    X = np.zeros_like(g)
    X[0, 0] = modinv(g[0, 0])
    two = np.zeros_like(g)
    two[0, 0] = 2 * np.eye(n, dtype=np.int64)
    for _ in range(3):
        X = mul(X, (two - mul(g, X, "ab,bc->ac", o)) % P, "ab,bc->ac", o)
    return X


def rnd(dims=(), sym=False, E=1, only=None, hi=P):
    """a jet of random slopes; only = the directions it may depend on"""
    A = RNG.integers(0, hi, size=(E, len(MON)) + tuple(dims))
    if sym:
        A = (A + np.swapaxes(A, -1, -2)) % P
    if only is not None:
        A[:, [i for i, m in enumerate(MON) if any(m[v] for v in range(D) if v not in only)]] = 0
    return A


def const(x, E=1):
    x = np.asarray(x, dtype=np.int64) % P
    A = np.zeros((E, len(MON)) + x.shape, dtype=np.int64)
    A[0, 0] = x
    return A


def sinv(f):
    return inverse(f[..., None, None])[..., 0, 0]


def power(f, n):
    out = const(1, f.shape[0])
    for _ in range(n):
        out = mul(out, f, ",->")
    return out


def gamma(g, gi, o, ix=range(D)):
    dg = grad(g, ix)
    low = (np.einsum("enbac->enabc", dg) + np.einsum("encab->enabc", dg) - dg) * HALF % P
    return mul(gi, low, "ad,dbc->abc", o), low


def ricci(g, o=0, ix=range(D)):
    gi = inverse(g, o + 2)
    G, _ = gamma(g, gi, o + 1, ix)
    dG = grad(G, ix)
    t = tr(G, "aad->d")
    R = tr(dG, "aabc->bc") - np.einsum("encb->enbc", grad(t, ix)) + mul(t, G, "d,dbc->bc", o)
    return (R - mul(G, G, "acd,dab->bc", o)) % P, gi, G


def einstein(g, o=0, ix=range(D)):
    R, gi, G = ricci(g, o, ix)
    s = mul(gi, R, "ab,ab->", o)
    return (R - HALF * mul(g, s, "ab,->ab", o)) % P, R, s, gi, G


def upto(A, o):
    return A[:, DEG <= o] % P


def zero(A, o=0):
    return not np.any(upto(A, o))


def shape(E=1):
    """Omega on one side of every wall: random value and random steepness; and K2"""
    Om = const(0, E)
    Om[0, 0] = RNG.integers(1, P)
    k = np.zeros(D, dtype=np.int64)
    k[OUT] = RNG.integers(1, 2 ** 13, size=4)
    for v in OUT:
        Om[0, AT[tuple(int(j == v) for j in range(D))]] = k[v]
    return Om, k, int((k * k).sum()) % P


def on_shape(H):
    """g = Omega^-2 (flat + e H), first order in e"""
    Om, k, K2 = shape(2)
    w = mul(sinv(Om), sinv(Om), ",->")
    hat = const(ETA, 2)
    hat[1] = H[0]
    return mul(hat, w, "ab,->ab"), Om, k, K2


# ------------------------------------------------------------------ E1 the full law on this shape
def e1a():
    """the rule for a change of scale, any metric, any Omega"""
    gh, Om = rnd((D, D), True), rnd()
    w = mul(sinv(Om), sinv(Om), ",->")
    R, _, _ = ricci(mul(gh, w, "ab,->ab"))
    Rh, gi, G = ricci(gh)
    dO = grad(Om)
    DD = (grad(dO) - mul(G, dO, "cab,c->ab")) % P
    box, sq = mul(gi, DD, "ab,ab->"), mul(mul(gi, dO, "ab,b->a"), dO, "a,a->")
    i1 = sinv(Om)
    n = 7 if "rule" not in MUT else 6
    s = (mul(box, i1, ",->") - n * mul(sq, mul(i1, i1, ",->"), ",->")) % P
    want = Rh + 6 * mul(DD, i1, "ab,->ab") + mul(gh, s, "ab,->ab")
    return zero(R - want), "R_AB[g/Om^2] = R_AB + 6 DDOm/Om + g_AB(boxOm/Om - 7|dOm|^2/Om^2), any 8D metric (mod p)"


def e1b():
    """the shape, off the walls: R_AB = -7 K2 g, Lambda8 = -21 K2"""
    Om, k, K2 = shape()
    g = mul(const(ETA), mul(sinv(Om), sinv(Om), ",->"), "ab,->ab")
    G, R, _, _, _ = einstein(g)
    lam = -21 * K2 if "lambda" not in MUT else -28 * K2
    ok = zero(R + 7 * K2 * g) and zero(G + lam % P * g)
    return ok, "off the walls R_AB = -7 K2 g_AB and G_AB + Lambda8 g_AB = 0 with Lambda8 = -21 (1/ell^2 + 3/a^2) (mod p)"


def e1c():
    """a wall: G_AB in full for any Omega on flat space, then a kink"""
    Om = rnd()
    g = mul(const(ETA), mul(sinv(Om), sinv(Om), ",->"), "ab,->ab")
    G = einstein(g)[0]
    dO, i1 = grad(Om), sinv(Om)
    DD = grad(dO)
    box, sq = mul(const(ETA), DD, "ab,ab->"), mul(mul(const(ETA), dO, "ab,b->a"), dO, "a,a->")
    want = 6 * mul(DD - mul(const(ETA), box, "ab,->ab"), i1, "ab,->ab") % P
    want = want + 21 * mul(const(ETA), mul(sq, mul(i1, i1, ",->"), ",->"), "ab,->ab")
    w, L, e = sp.symbols("w L e", positive=True)
    jump = sp.integrate(sp.diff(sp.tanh(w / e) / L, w), (w, -sp.oo, sp.oo))         # the bend Om'' of a thick wall
    push = (6 if "push" not in MUT else 3) * jump                                    # -8 pi G8 T^0_0 across the wall
    ok = zero(G - want) and sp.simplify(push - 12 / L) == 0
    return ok, "a wall of steepness 1/L has 8 pi G8 sigma = %s, the same in all its 7 directions, none across" % push


def e1d():
    """turned round: R_AB = (Lambda8/3) g_AB + 8 pi G8 (T_AB - T g_AB/6)"""
    g, T = rnd((D, D), True)[0, 0], rnd((D, D), True)[0, 0]
    gi, lam = modinv(g), int(RNG.integers(1, P))
    t = int(np.sum(gi * T % P) % P)
    six = 6 if "trace" not in MUT else 2
    R = (rat(lam, 3) * g + T - rat(t, six) * g) % P
    r = int(np.sum(gi * R % P) % P)
    return not np.any((R - HALF * r % P * g + lam * g - T) % P), \
        "R_AB = (Lambda8/3) g_AB + 8 pi G8 (T_AB - T g_AB/6) is the same law (mod p)"


# ------------------------------------------------------------------ E2 the exact wave form
def e2a():
    """harmonic form, any metric in 8D"""
    g = rnd((D, D), True)
    R, gi, G = ricci(g)
    low = gamma(g, gi, 1)[1]                                                         # low[a,b,c] = Gamma_{a bc}
    C = mul(gi, G, "cd,acd->a", 1)
    ddg = grad(grad(g))
    lead = mul(gi, ddg, "cd,cdab->ab", 0) * (-HALF) % P
    dC = mul(grad(C), g, "bc,ca->ab", 0)
    drift = (dC + np.swapaxes(dC, 2, 3)) * HALF + mul(C, low, "c,abc->ab", 0) * HALF
    drift = drift + mul(C, low, "c,bac->ab", 0) * HALF
    q = mul(gi, G, "cd,eca->eda", 0)
    a1 = mul(q, low, "eda,bed->ab", 0)
    N = a1 + np.swapaxes(a1, 2, 3) + mul(q, low, "edb,ead->ab", 0) * int("quadratic" not in MUT)
    return zero(R - lead - drift - N), \
        "R_AB = -1/2 g^CD d_C d_D g_AB + N_AB(slopes squared) + terms in Gamma^A = -box x^A, any 8D metric (mod p)"


def linear(h, lamfac=-21):
    """L_AB[h]: the first-order part of G_AB + Lambda8 g_AB on the shape, off the walls, with its slopes"""
    g, Om, k, K2 = on_shape(h)
    G, R, s, gi, Gm = einstein(g, 1)
    return (G + lamfac * K2 % P * g) % P, R, g, gi, Gm, K2, Om, k


def e2b():
    """L_AB[h] is conserved on the shape for every h whatever, so matter's motion + t_AB is"""
    E, _, g, gi, Gm, _, _, _ = linear(rnd((D, D), True), -21 if "unbalanced" not in MUT else -20)
    L, bi, bG = E[1:], gi[:1], Gm[:1]
    dL = grad(L) - mul(bG, L, "dca,db->cab", 0) - mul(bG, L, "dcb,ad->cab", 0)
    ok = zero(E[:1], 1) and zero(mul(bi, dL % P, "ca,cab->b", 0)) and not zero(L)
    return ok, "the linear part L_AB[h] has no divergence on the shape, any h of 36 parts (mod p): T + t is conserved"


def e2c():
    """its wave form: the linear part of R_AB + 7 K2 g_AB"""
    _, R, g, gi, Gm, K2, _, _ = linear(rnd((D, D), True))
    E = (R + 7 * K2 * g)[1:] % P
    b, bi, G, h = g[:1], gi[:1], Gm[:1], g[1:]
    d1 = (grad(h) - mul(G, h, "dca,db->cab") - mul(G, h, "dcb,ad->cab")) % P         # D_c h_ab
    d2 = grad(d1) - mul(G, d1, "fec,fab->ecab") - mul(G, d1, "fea,cfb->ecab") - mul(G, d1, "feb,caf->ecab")
    box = mul(bi, d2 % P, "ec,ecab->ab", 0)
    t = mul(bi, h, "ab,ab->")
    v = (mul(bi, d1, "ca,cab->b") - HALF * grad(t)) % P
    dv = (grad(v) - mul(G, v, "cab,c->ab")) % P
    two = 2 if "pull" not in MUT else 0
    wave = (box + two * K2 * h - 2 * K2 * mul(b, t, "ab,->ab")) % P
    want = HALF * (dv + np.swapaxes(dv, 2, 3) - wave)
    return zero(E - want), "with D^A(h_AB - h g_AB/2) = 0:  box h_AB + 2 K2 (h_AB - g_AB h) = -16 pi G8 (..) (mod p)"


def e2d():
    """against 'a field': bent coordinates on empty flat space give t_AB not nought"""
    X = rnd((D,))
    J = grad(X)                                                                      # J[a, C] = d_a X^C
    if "straight" in MUT:
        J = const(J[0, 0])
    g = mul(mul(J, const(ETA), "ac,cd->ad"), J, "ad,bd->ab")
    G = einstein(g)[0]
    h = np.concatenate([const(ETA), (g - const(ETA)) % P])
    return zero(G) and not zero(einstein(h)[0][1:]), \
        "empty flat space in bent coordinates: G_AB = 0 and yet L_AB[h] = 8 pi G8 t_AB is not nought (mod p)"


def e2e():
    """eight of the 36 equations hold no second slope in time: they are not waves"""
    g = rnd((D, D), True)
    g2 = g.copy()
    g2[0, AT[(2,) + (0,) * 7]] = rnd((D, D), True)[0, 0]
    row = [0] if "row" not in MUT else [1]
    up = [mul(mul(gi, G, "ac,cd->ad", 0), gi, "ad,db->ab", 0) for G, _, _, gi, _ in (einstein(g), einstein(g2))]
    d = upto(up[0] - up[1], 0)[0, 0]
    return not np.any(d[row]) and np.all(d[1:, 1:] != 0), \
        "G^0A (8 of the 36) holds no second slope in time, any metric (mod p); 36 = 20 waves + 8 constraints + 8 choices"


# ------------------------------------------------------------------ E3 small waves on the shape
def flux(F, Om, k, o=0):
    """Om^6 d_M(Om^-6 d^M F) = box F - 6 (dOm.dF)/Om"""
    dF = grad(F)
    box = mul(const(ETA), grad(dF), "ab,ab->", o)
    return (box - 6 * mul(mul(const(k), dF, "a,a->"), sinv(Om), ",->", o)) % P


def first(H):
    g, Om, k, K2 = on_shape(H)
    return ((ricci(g)[0] + 7 * K2 * g)[1:]) % P, Om[:1], k, K2


def e3a():
    """h_mu nu, transverse and traceless in our directions: the plain scalar equation, exactly"""
    F = rnd(only=[0, 3] + OUT)
    H = const(np.zeros((D, D)))
    H[..., 1, 2] = H[..., 2, 1] = F
    if "slanted" in MUT:
        H[..., 1, 5] = H[..., 5, 1] = F
    E, Om, k, _ = first(H)
    want = const(np.zeros((D, D)))
    want[..., 1, 2] = want[..., 2, 1] = -HALF * flux(F, Om, k) % P
    return zero(E - want), "h_12(t, x3, outside) = Om^-2 H obeys Om^6 d_M(Om^-6 d^M H) = 0 and nothing else (mod p)"


def e3b():
    """psi = Om^-3 H: V, its walls, and the factors that keep m^2 from going below nought"""
    y = sp.symbols("y1:4")
    O, f = sp.Function("O")(*y), sp.Function("f")(*y)
    d = lambda q, i: sp.diff(q, y[i])
    three = 3 if "power" not in MUT else sp.Rational(5, 2)
    V = 12 * sum(d(O, i) ** 2 for i in range(3)) / O ** 2 - 3 * sum(d(d(O, i), i) for i in range(3)) / O
    A = lambda q, i: d(q, i) + three * d(O, i) / O * q
    Ad = lambda q, i: -d(q, i) + three * d(O, i) / O * q
    fac = sum(Ad(A(f, i), i) for i in range(3)) - (-sum(d(d(f, i), i) for i in range(3)) + V * f)
    wave = O ** -3 * sum(O ** 6 * d(O ** -6 * d(O ** 3 * f, i), i) for i in range(3))
    wave = wave - (sum(d(d(f, i), i) for i in range(3)) - V * f)
    still = [A(O ** -3, i) for i in range(3)]
    ok = all(sp.simplify(x) == 0 for x in [fac, wave] + still)
    return ok, "V = 12 K2/Om^2 - 3 lap(Om)/Om, -lap + V = sum A_i^+ A_i, A_i = d_i + 3 d_i Om/Om, A_i Om^-3 = 0 (sympy)"


def e3c():
    """the still wave's norm and our gravity"""
    s, u, ell, a = sp.symbols("s u ell a", positive=True)
    p = 6 if "weight" not in MUT else 5
    n = 2 * 8 * ell * a ** 3 * sp.integrate(sp.integrate(s ** 2 / 2 * (1 + u + s) ** -p, (u, 0, sp.oo)), (s, 0, sp.oo))
    r = np.random.default_rng(1).random((400000, 4))
    y = r / (1 - r)                                                                  # four depths, each 0 to infinity
    mc = 16 * np.mean((1 + y.sum(1)) ** -6 / np.prod((1 - r) ** 2, axis=1))
    ok = sp.simplify(n - sp.Rational(2, 15) * ell * a ** 3) == 0 and abs(mc / (2 / 15) - 1) < .03
    return ok, "norm of Om^-3 = %s (sympy; by chance points %.4f): G4 = G8 * 15/(2 ell a^3)" % (n, mc)


def e3d():
    """h_mu i: not the same equation; a weighted Maxwell law"""
    F = rnd((4,), only=[0, 3] + OUT)
    H = const(np.zeros((D, D)))
    H[..., 1, 4:] = H[..., 4:, 1] = F
    E, Om, k, K2 = first(H)
    kk = const(k[4:])
    div = (tr(grad(F, OUT), "aa->") - 6 * mul(mul(kk, F, "a,a->"), sinv(Om), ",->")) % P
    want = const(np.zeros((D, D)))
    dF = grad(F, OUT)
    B = (dF - np.swapaxes(dF, 2, 3)) % P                                             # B[j, i] = d_j F_i - d_i F_j
    dB = (tr(grad(B, OUT), "jji->i") - 6 * mul(mul(kk, B, "j,ji->i"), sinv(Om), "i,->i")) % P
    dd = grad(grad(F, [0, 3]), [0, 3])
    want[..., 1, 4:] = want[..., 4:, 1] = -HALF * (dd[:, :, 1, 1] - dd[:, :, 0, 0] + dB * int("curl" not in MUT)) % P
    for n, v in enumerate((0, 3)):
        want[..., 1, v] = want[..., v, 1] = HALF * grad(div, [0, 3])[:, :, n] % P
    return zero(E - want), \
        "h_1i obeys box4 H_i + Om^6 d_j(Om^-6 (d_j H_i - d_i H_j)) = 0 and d_i(Om^-6 H_i) = 0 (mod p)"


def scalar_forms(N, S, dN, dS, ddN, ddS, k, Om):
    """the scalar pieces' equations at a point, without the mass term, times -2: (mu nu), (mu i), (i j)"""
    I = np.eye(4, dtype=np.asarray(S).dtype)
    trS, dtr, ddtr = np.trace(S), np.einsum("ljj->l", dS), np.einsum("mljj->ml", ddS)
    div, ddiv = np.einsum("jij->i", dS), np.einsum("ljij->li", ddS)                   # d_j S_ij ; d_l d_j S_ij
    pull = -2 * (div - (4 * dN + dtr) * HF) @ k * Om + 14 * (k @ S @ k) * Om * Om     # Om here is 1/Omega
    e_n = np.trace(ddN) - 6 * (k @ dN) * Om - pull
    e_i = div - 3 * dN - dtr - 6 * (S @ k) * Om
    gam = np.einsum("ijl,l->ij", dS, k)
    e_ij = -(ddiv + ddiv.T - np.einsum("llij->ij", ddS) - 4 * ddN - ddtr)
    e_ij = e_ij + 6 * (gam + gam.T - np.einsum("lij,l->ij", dS, k)) * Om - I * pull
    return e_n, e_i, e_ij, trS


HF = 0.5


def e3e():
    """h_ij and the trace: the equations in full, checked against the linear Ricci tensor"""
    global HF
    phi, N, S = rnd(only=OURS), rnd(only=OUT), rnd((4, 4), True, only=OUT)
    H = const(np.zeros((D, D)))
    H[..., :4, :4] = mul(const(ETA[:4, :4]), mul(phi, N, ",->"), "ab,->ab")
    H[..., 4:, 4:] = mul(S, phi, "ab,->ab")
    E, Om, k, _ = first(H)
    at = lambda A: [int(x) for x in np.ravel(A[0, 0])]
    big = lambda A: np.array(at(A), dtype=object).reshape(A[0, 0].shape)
    HF = HALF
    e_n, e_i, e_ij, trS = scalar_forms(big(N), big(S), big(grad(N, OUT)), big(grad(S, OUT)),
                                       big(grad(grad(N, OUT), OUT)), big(grad(grad(S, OUT), OUT)),
                                       np.array([int(x) for x in k[4:]], dtype=object), int(sinv(Om)[0, 0]))
    HF = 0.5
    f, df, ddf = int(phi[0, 0]), big(grad(phi, OURS)), big(grad(grad(phi, OURS), OURS))
    bf = int(-ddf[0, 0] + ddf[1, 1] + ddf[2, 2] + ddf[3, 3])
    want = np.zeros((D, D), dtype=object)
    eta4 = np.array(ETA[:4, :4], dtype=object)
    two = 2 if "stress" not in MUT else 4
    want[:4, :4] = -ddf * (two * big(N) + trS) - eta4 * (bf * big(N) + f * e_n)
    want[:4, 4:] = np.outer(df, e_i)
    want[4:, :4] = want[:4, 4:].T
    want[4:, 4:] = -(bf * big(S) + f * e_ij)
    got = big(E) * 2
    return not np.any((got - want) % P), \
        "h_ij: 2 N + S = 0, d_j(Om^-6 S_ij) = Om^-6 d_i N, and two wave equations with extra terms in 1/Om^2 (mod p)"


def null_vector(M, rng):
    _, s, vt = np.linalg.svd(M)
    r = int((s > 1e-9 * s[0]).sum())
    return vt[r:].T @ rng.normal(size=vt.shape[0] - r)


def TQ(N, S, dN, dS, k, i1, gam=-1.0):
    """T_lij = d_l S_ij - d_i S_lj - (d_lj S_ik - d_ij S_lk)/Om ; Q_i = d_i N + S_ik/Om ; and the flow X_l"""
    I, Sk = np.eye(4), S @ k
    T = dS - np.einsum("ilj->lij", dS) + gam * (np.einsum("lj,i->lij", I, Sk) - np.einsum("ij,l->lij", I, Sk)) * i1
    Q = dN + Sk * i1
    return T, Q, np.einsum("ij,lij->l", S, T) + 2 * N * Q + S @ Q


def e3f():
    """h_ij: m^2 K = squares, at every point off the walls"""
    rng = np.random.default_rng(5)
    mons = [m for q in range(3) for m in itertools.combinations_with_replacement(range(4), q)]
    pq = [(i, j) for i in range(4) for j in range(i, 4)]
    n = len(mons) * len(pq)
    k, i1 = rng.uniform(.3, 2, 4), 1 / rng.uniform(1, 3)
    basis = []
    for b in range(n):
        m, (i, j) = mons[b % len(mons)], pq[b // len(mons)]
        S, dS, ddS = np.zeros((4, 4)), np.zeros((4, 4, 4)), np.zeros((4, 4, 4, 4))
        if len(m) == 0:
            S[i, j] = S[j, i] = 1
        elif len(m) == 1:
            dS[m[0], i, j] = dS[m[0], j, i] = 1
        else:
            for u, v in {(m[0], m[1]), (m[1], m[0])}:
                ddS[u, v, i, j] = ddS[u, v, j, i] = 1
        basis.append((S, dS, ddS))

    def rows(S, dS, ddS):                                                            # the constraint and its slopes
        dN, ddN = -np.einsum("ljj->l", dS) / 2, -np.einsum("mljj->ml", ddS) / 2
        c = np.einsum("jij->i", dS) - dN - 6 * S @ k * i1
        dc = np.einsum("ljij->li", ddS) - ddN - 6 * np.einsum("lij,j->li", dS, k) * i1
        return np.r_[c, (dc + 6 * np.outer(k, S @ k) * i1 ** 2).ravel()]
    x = null_vector(np.array([rows(*b) for b in basis]).T, rng)
    S, dS, ddS = (sum(c * b[q] for c, b in zip(x, basis)) for q in range(3))
    N, dN, ddN = -np.trace(S) / 2, -np.einsum("ljj->l", dS) / 2, -np.einsum("mljj->ml", ddS) / 2
    e_n, e_i, e_ij, _ = scalar_forms(N, S, dN, dS, ddN, ddS, k, i1)
    g = -1.0 if "square" not in MUT else -.8

    def flow(e):                                                                     # X_l near the point, for its slope
        S1 = S + np.einsum("lij,l->ij", dS, e)
        dS1, N1, dN1 = dS + np.einsum("mlij,m->lij", ddS, e), N + dN @ e, dN + ddN @ e
        i2 = 1 / (1 / i1 + k @ e)
        return i2 ** 6 * TQ(N1, S1, dN1, dS1, k, i2, g)[2]
    h = 1e-4
    div = sum((flow(h * v)[l] - flow(-h * v)[l]) / (2 * h) for l, v in enumerate(np.eye(4))) / i1 ** 6
    T, Q, _ = TQ(N, S, dN, dS, k, i1, g)
    left = -(np.sum(S * e_ij) + 2 * N * e_n)
    right = np.sum(T * T) / 2 + 3 * Q @ Q - div
    Sk, box = S @ k, np.einsum("llij->ij", ddS) - 6 * np.einsum("l,lij->ij", k, dS) * i1
    short = box + 6 * (np.outer(Sk, k) + np.outer(k, Sk)) * i1 ** 2 - 2 * np.eye(4) * (k @ Sk) * i1 ** 2
    brief = np.trace(ddN) - 6 * k @ dN * i1 - 2 * k @ Sk * i1 ** 2                   # the page's short forms
    ok = max(np.abs(e_i).max(), np.abs(short - e_ij).max(), abs(brief - e_n)) < 1e-9
    ok = ok and abs(left - right) < 1e-6 * (abs(left) + np.sum(T * T))
    return ok, "h_ij: S.E + 2 N E_N = -(T^2/2 + 3 Q^2) + a divergence, at a random point (float, off by %.0e)" % abs(
        left - right)


def e3g():
    """the walls' part of it, with walls that may bend: also a sum of squares.  Random slopes at a point of one wall"""
    rng = np.random.default_rng(8)
    c, kt, Om = rng.uniform(.5, 2), np.r_[0, rng.uniform(-1, 1, 3)], rng.uniform(1, 3)
    names, lin = {}, []

    def new(key):
        if key not in names:
            names[key] = len(names)
        return names[key]
    size = 400

    def J(field, m, side):
        """slope of a smooth-gauge field as a row; m counts slopes per direction; those with 2 or more across differ"""
        r = np.zeros(size)
        r[new((field, m, side if m[0] > 1 else 0))] = 1
        return r
    e = lambda *ix: tuple(sum(int(i == v) for i in ix) for v in range(4))
    z = np.zeros(size)

    def side(s):
        k = kt + np.r_[s * c, 0, 0, 0]
        E = lambda *ix: J("E", e(*ix), s)
        C = lambda l, *ix: J("C%d" % l, e(*ix), s) if l else z
        S0 = lambda i, j, *ix: J("S%d%d" % (min(i, j), max(i, j)), e(*ix), s) if i and j else z
        b = lambda l, *ix: E(l, *ix) / 2 - C(l, *ix)                                 # a = -E/2, b_l = -C_l - d_l a
        kb = lambda *ix: sum(k[l] * b(l, *ix) for l in range(4))
        N, dN = J("N", e(), s) - 2 * kb() / Om, [J("N", e(l), s) - 2 * kb(l) / Om + 2 * kb() * k[l] / Om ** 2
                                                 for l in range(4)]
        S = [[S0(i, j) + b(j, i) + b(i, j) - 2 * (i == j) * kb() / Om for j in range(4)] for i in range(4)]
        dS = [[[S0(i, j, l) + b(j, i, l) + b(i, j, l) - 2 * (i == j) * (kb(l) / Om - kb() * k[l] / Om ** 2)
                for j in range(4)] for i in range(4)] for l in range(4)]
        lin.append(2 * N + sum(S[i][i] for i in range(4)))
        for l in range(4):
            lin.append(2 * dN[l] + sum(dS[l][i][i] for i in range(4)))
            lin.append(sum(dS[j][l][j] - 6 * S[l][j] * k[j] / Om for j in range(4)) - dN[l])
        return k, N, dN, S, dS, b
    up, dn = side(1), side(-1)
    m2 = rng.uniform(.5, 2)
    lin.append(4 * J("N", e(0), 0) + sum(J("S%d%d" % (l, l), e(0), 0) for l in (1, 2, 3)) + m2 * J("E", e(0), 0))
    x = np.zeros(size)
    n = len(names)
    x[:n] = null_vector(np.array(lin)[:, :n], rng)
    val = lambda q: np.array(q) @ x
    flow = [TQ(val(q[1]), val(q[3]), val(q[2]), val(q[4]), q[0], 1 / Om)[2][0] for q in (up, dn)]
    b = up[5]
    zeta, dz = val(b(0)), np.array([val(b(0, l)) for l in (1, 2, 3)])
    u = np.array([val(b(0, l)) - val(b(l, 0)) for l in (1, 2, 3)])
    du = sum(val(b(0, l, l)) - val(b(l, 0, l)) for l in (1, 2, 3))
    slide = u @ dz + zeta * du - 7 * zeta * (u @ kt[1:]) / Om                        # Om^7 d_l(Om^-7 zeta u_l)
    four = 4 if "bent" not in MUT else 2
    got, want = flow[0] - flow[1], (12 * c * (u @ u - four * m2 * zeta ** 2) - 24 * c * slide) / Om
    return abs(got - want) < 1e-8 * (abs(got) + abs(want)) and abs(got) > 1e-6, \
        "at a wall free to bend: + 12 c (u^2 - 4 m^2 zeta^2)/Om, so m^2 (K + 48 c zeta^2) = squares (float, %.0e)" % abs(
            got - want)


def e3h():
    """the same on a whole known wave: one wall, a leaning wave that bends the wall (float, by steps)"""
    c, M, q, Dd, G = .7, 1.3, .9, .6, .35
    m2 = M * M + q * q
    F = Dd * m2 / q
    A = (-F - 2 * G + Dd * q) / 3
    B = (-Dd * q - A) / m2
    n, Y = 40000, 6.0
    s = np.linspace(0, Y, n + 1)
    hs = s[1]
    f, g = np.zeros(n + 1), np.zeros(n + 1)
    g[0] = 1.0 if "still wall" not in MUT else 0.0
    f[0] = 0.0 if "still wall" not in MUT else 1.0
    acc = lambda y, f0, g0: 6 * c / (1 + c * y) * g0 - M * M * f0
    for i in range(n):                                                               # Runge-Kutta, one step
        y, a0, b0 = s[i], f[i], g[i]
        k1 = (b0, acc(y, a0, b0))
        k2 = (b0 + hs / 2 * k1[1], acc(y + hs / 2, a0 + hs / 2 * k1[0], b0 + hs / 2 * k1[1]))
        k3 = (b0 + hs / 2 * k2[1], acc(y + hs / 2, a0 + hs / 2 * k2[0], b0 + hs / 2 * k2[1]))
        k4 = (b0 + hs * k3[1], acc(y + hs, a0 + hs * k3[0], b0 + hs * k3[1]))
        f[i + 1] = a0 + hs / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        g[i + 1] = b0 + hs / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    Om = 1 + c * s
    f2 = 6 * c / Om * g - M * M * f
    f3 = 6 * c / Om * f2 - 6 * c * c / Om ** 2 * g - M * M * g
    k = np.array([c, 0, 0, 0])
    mean = {"K": 0, "P": 0, "X": 0}
    for th in (0.0, math.pi / 2):                                                    # the mean over y2
        co, si = math.cos(th), math.sin(th)
        NS, S, dN = np.zeros(n + 1), np.zeros((4, 4, n + 1)), np.zeros((4, n + 1))
        dS = np.zeros((4, 4, 4, n + 1))
        b1, b1p, b1pp = B * f2 * 0 + B * g / 2 * co, B * f2 / 2 * co, B * f3 / 2 * co  # b_1 = d_1 E/2
        kb, kbp = c * b1, c * b1p
        b2 = (-Dd - B * q / 2) * f * si
        NS = A * f * co - 2 * kb / Om
        dN[0] = A * g * co - 2 * kbp / Om + 2 * kb * c / Om ** 2
        dN[1] = -q * (A * f - c * B * g / Om) * si
        dia = -2 * kb / Om
        diap, dia2 = -2 * kbp / Om + 2 * kb * c / Om ** 2, q * c * B * g / Om * si
        b2q = (-Dd - B * q / 2) * q * f * co
        S[0, 0], S[1, 1] = 2 * b1p + dia, F * f * co + 2 * b2q + dia
        S[2, 2] = S[3, 3] = G * f * co + dia
        S[0, 1] = S[1, 0] = (-Dd - B * q / 2) * g * si - q * B * g / 2 * si
        dS[0, 0, 0], dS[0, 1, 1] = 2 * b1pp + diap, F * g * co + 2 * (-Dd - B * q / 2) * q * g * co + diap
        dS[0, 2, 2] = dS[0, 3, 3] = G * g * co + diap
        dS[0, 0, 1] = dS[0, 1, 0] = (-Dd - B * q) * f2 * si
        dS[1, 0, 0] = -q * B * f2 * si + dia2
        dS[1, 1, 1] = -q * F * f * si - 2 * q * q * (-Dd - B * q / 2) * f * si + dia2
        dS[1, 2, 2] = dS[1, 3, 3] = -q * G * f * si + dia2
        dS[1, 0, 1] = dS[1, 1, 0] = q * (-Dd - B * q) * g * co
        Sk = np.einsum("ijn,j->in", S, k) / Om
        I = np.eye(4)
        T = dS - np.einsum("iljn->lijn", dS) - np.einsum("lj,in->lijn", I, Sk) + np.einsum("ij,ln->lijn", I, Sk)
        Q = dN + Sk
        X = np.einsum("ijn,ijn->n", S, T[0]) + 2 * NS * Q[0] + np.einsum("jn,jn->n", S[0], Q)
        tot = lambda v: hs * (v.sum() - (v[0] + v[-1]) / 2)
        mean["K"] += tot((np.einsum("ijn,ijn->n", S, S) + 2 * NS ** 2) / Om ** 6) / 2
        mean["P"] += tot((np.einsum("lijn,lijn->n", T, T) / 2 + 3 * np.einsum("in,in->n", Q, Q)) / Om ** 6) / 2
        mean["X"] += (X / Om ** 6)[[0, -1]] / 2
        assert np.abs(np.einsum("iin->n", S) + 2 * NS).max() < 1e-8
    zeta2 = (B * g[0] / 2) ** 2 / 2                                                  # mean over y2
    u2 = ((Dd + B * q / 2) * g[0] - B * q * g[0] / 2) ** 2 / 2
    wall = 12 * c * (u2 - 4 * m2 * zeta2)
    off = m2 * mean["K"] - mean["P"] - wall / 2 + mean["X"][1]
    ok = abs(off) < 1e-5 * mean["P"] and abs(2 * mean["X"][0] - wall) < 1e-8 and abs(wall) > 1e-3
    return ok, "on a known wave that bends the wall: m^2 K = squares + wall (off by %.0e of %.2f)" % (off, mean["P"])


def e3i():
    """no still wave among the vectors and scalars: where the squares vanish, S comes from one U with lap U - 6 k.dU/Om
    = q/Om; and such a U grows as R^s with s(s - 4) = mu, mu not below 0: never between 0 and 4"""
    rng = np.random.default_rng(3)
    k, i1 = rng.uniform(.3, 2, 4), .6
    sy = lambda A: sum(np.transpose(A, p) for p in itertools.permutations(range(A.ndim))) / math.factorial(A.ndim)
    U1, U2, U3 = rng.normal(size=4), sy(rng.normal(size=(4, 4))), sy(rng.normal(size=(4, 4, 4)))
    # Om lap U - 6 k.dU = q: its slope must vanish at the point: Om d_i lap U + k_i lap U = 6 (U2 k)_i
    want = (6 * U2 @ k - k * np.trace(U2)) * i1
    U3 += sy(np.einsum("ij,l->ijl", np.eye(4), want - np.einsum("ijj->i", U3))) * 3 / 6
    N, dN = -np.trace(U2) / 6, -np.einsum("ijj->i", U3) / 6
    S, dS = U2 + N * np.eye(4), U3 + np.einsum("l,ij->lij", dN, np.eye(4))
    if "free" in MUT:
        dN = dN + .1
    T, Q, _ = TQ(N, S, dN, dS, k, i1)
    c = np.einsum("jij->i", dS) - dN - 6 * S @ k * i1
    r = [2 + s * math.sqrt(4 + mu) for mu in (0, .1, 1, 7, 50) for s in (1, -1)]
    ok = max(np.abs(T).max(), np.abs(Q).max(), np.abs(c).max()) < 1e-10 and not any(1e-12 < v < 4 - 1e-12 for v in r)
    return ok and abs(np.trace(S) + 2 * N) < 1e-12, \
        "where the squares vanish S_ij = d_i d_j U - ..; U may grow as R^s, s = 2 +- sqrt(4 + mu): no s in (0, 4)"


def e3j():
    """our gravity in full strength: any empty 4D shape set at every depth, here a strong plane wave"""
    f, g = rnd(only=[0]), rnd(only=[0])                                              # u = x0, v = x1, x = x2, y = x3
    x, y = const(0), const(0)
    x[0, AT[(0, 0, 1) + (0,) * 5]] = y[0, AT[(0, 0, 0, 1) + (0,) * 4]] = 1
    x[0, 0], y[0, 0] = 5, 7
    H = mul(f, mul(x, x, ",->") - mul(y, y, ",->") * int("lump" not in MUT), ",->") + mul(g, mul(x, y, ",->"), ",->")
    g4 = const(np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]))
    hat = const(np.eye(D))
    hat[..., :4, :4] = g4
    hat[..., 0, 0] = H % P
    Om, k, K2 = shape()
    G = mul(hat, mul(sinv(Om), sinv(Om), ",->"), "ab,->ab")
    return zero(ricci(G)[0] + 7 * K2 * G), \
        "a strong gravity wave of our own directions, the same at every depth, solves the 8D law exactly (mod p)"


def e3k():
    """by numbers: two directions of the four, walls in; the lowest is still, and the next comes down with the box"""
    def low(L, n=44, ell=1.0, a=.6):
        y = (np.arange(n) + .5) * L / n
        z, w = np.meshgrid(y, y, indexing="ij")
        O = lambda z, w: 1 + z / ell + w / a
        W = O(z, w) ** -6
        A = np.zeros((n * n, n * n))
        at = lambda i, j: i * n + j
        for i in range(n):
            for j in range(n):
                for di, dj in ((1, 0), (0, 1)):
                    if i + di < n and j + dj < n:
                        f = O(y[i] + di * L / n / 2, y[j] + dj * L / n / 2) ** -6 * (n / L) ** 2
                        p, r = at(i, j), at(i + di, j + dj)
                        A[p, p] += f / W[i, j]
                        A[r, r] += f / W[i + di, j + dj]
                        A[p, r] = A[r, p] = -f / math.sqrt(W[i, j] * W[i + di, j + dj])
        if "no walls" in MUT:                                                        # psi held to nought at the walls
            for i in range(n):
                A[at(i, 0), at(i, 0)] += 2 * (n / L) ** 2
                A[at(0, i), at(0, i)] += 2 * (n / L) ** 2
        return np.linalg.eigvalsh(A)[:2]
    s, b = low(10), low(20)
    ok = max(abs(s[0]), abs(b[0])) < 1e-9 and 2.5 < s[1] / b[1] < 5.5
    return ok, "by numbers: lowest m^2 %.0e and %.0e, the next %.4f and %.4f in a box twice as wide" % (
        s[0], b[0], s[1], b[1])


def e3l():
    """the angle between two walls is not free: a still shape with fixed pushes has right angles only"""
    kx, ky, c, s1, s2 = sp.symbols("kx ky c s1 s2", real=True)
    n2 = (c, sp.sqrt(1 - c ** 2))
    eqs = []
    for e1, e2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):                              # the four sides of two walls
        K = (kx + e1 * s1 + e2 * s2 * n2[0], ky + e2 * s2 * n2[1])                   # Om = 1 + K.y; kinks 2 s1, 2 s2
        eqs.append(sp.expand(K[0] ** 2 + K[1] ** 2))                                 # each must be the same K2
    if "three sides" in MUT:
        eqs = eqs[:3]
    first_order = sp.Matrix([e - eqs[0] for e in eqs[1:]]).jacobian([kx, ky, c]).subs({kx: 0, ky: 0, c: 0})
    at_right = [sp.simplify((e - eqs[0]).subs({kx: 0, ky: 0, c: 0})) for e in eqs]
    lean = sp.simplify((eqs[0] - eqs[1] - eqs[2] + eqs[-1]) / 4) if len(eqs) == 4 else 0
    ok = not any(at_right) and first_order.rank() == 3 and sp.simplify(lean - 2 * c * s1 * s2) == 0
    return ok, "each wall's push fixed: the four sides agree on Lambda8 only if cos(angle) = 0: %s = 0 (sympy)" % lean


# ------------------------------------------------------------------ E4 hidden motion as mass
def crowd(n=4000, seed=4):
    r = np.random.default_rng(seed)
    p = r.normal(size=(n, 7)) * r.exponential(size=(n, 1)) * np.r_[np.ones(3), 2 * np.ones(4)]
    return np.c_[np.linalg.norm(p, axis=1), p]


def e4a():
    """a crowd of 8D waves: traceless, null energy never below nought; to us between dust and radiation"""
    p = crowd()
    if "heavy" in MUT:
        p[:, 0] += 1
    T = np.einsum("na,nb->ab", p, p / p[:, :1]) / len(p)
    low = np.diag(ETA)
    trace = (low * np.diag(T)).sum()
    r = np.random.default_rng(1)
    v = r.normal(size=(3000, 7))
    nul = np.c_[-np.ones(3000), v / np.linalg.norm(v, axis=1)[:, None]]
    least = np.einsum("na,ab,nb->n", nul, T, nul).min()
    m2, E, q2 = (p[:, 4:] ** 2).sum(1), p[:, 0], (p[:, 1:4] ** 2).sum(1)
    gap = (T[0, 0] - np.trace(T[1:4, 1:4])) - np.mean(m2 / E)                        # rho - 3 P = mean of m^2/E
    slow, fast = [np.mean(q2 * s * s / np.sqrt(q2 * s * s + m2)) / 3 / np.mean(np.sqrt(q2 * s * s + m2))
                  for s in (1e-3, 1e3)]
    ok = abs(trace) < 1e-12 * T[0, 0] and least > 0 and abs(gap) < 1e-12 and slow < 1e-6 and abs(fast - 1 / 3) < 1e-5
    return ok, "a crowd: 8D trace %.0e, least null energy %.2f; to us rho - 3P = mean m^2/E; P/rho %.0e slow, %.5f " \
               "fast" % (trace, least, slow, fast)


def e4b():
    """the energy of a wave, from Einstein's own second order: k_A k_B, no trace"""
    k = np.array([-5, 3, 0, 0, 4, 0, 0, 0])                                          # k_A k^A = 0, part of it outside
    if "tilted" in MUT:
        k = np.array([-5, 3, 0, 0, 3, 0, 0, 0])
    x, y, c = 2, 5, 11                                                               # the wave shakes directions 2 and 5
    f = RNG.integers(1, P, size=4)
    F = const(0)
    for i, m in enumerate(MON):                                                      # f(k.x) as a jet
        n, v = sum(m), 1
        for j in range(D):
            v = v * pow(int(k[j]) % P, m[j], P) * rat(1, math.factorial(m[j])) % P
        F[0, i] = int(f[n]) * v % P
    pol = np.zeros((D, D), dtype=np.int64)
    pol[x, x], pol[y, y], pol[x, y], pol[y, x] = 1, -1, c, c
    g = const(ETA, 3)
    g[1] = mul(F, const(pol), ",ab->ab")[0]
    G, R, s, _, _ = einstein(g)
    kk, e2 = np.outer(k, k), int((pol * pol).sum())
    want = e2 * (HALF * int(f[0]) * int(f[2]) + rat(1, 4) * int(f[1]) ** 2) % P * kk % P
    ok = not np.any(upto(G, 0)[1, 0]) and not np.any((upto(G, 0)[2, 0] - want) % P)
    return ok, "second order of one wave h = e f(k.x): G_AB = e.e (f f''/2 + f'^2/4) k_A k_B; on average t = k_A k_B " \
               "<h'^2>/(32 pi G8) (mod p)"


def e4c():
    """what turns they show us: 20 = 5 + 9 + 6 at rest to us, and no half turn"""
    pairs = [(i, j) for i in range(6) for j in range(i, 6)]                          # 0-2 ours, 3-5 the outside across q
    basis = []
    for i, j in pairs:
        M = np.zeros((6, 6))
        M[i, j] = M[j, i] = 1 if i == j else math.sqrt(.5)
        basis.append(M)
    B = np.array(basis).reshape(21, 36)
    B = B - np.outer(B @ np.eye(6).ravel() / 6, np.eye(6).ravel())
    u, s, vt = np.linalg.svd(B)
    V = vt[:20].reshape(20, 6, 6)
    J2 = np.zeros((20, 20))
    for a, b in ((1, 2), (2, 0), (0, 1)):
        L = np.zeros((6, 6))
        L[a, b], L[b, a] = 1, -1
        if "half" in MUT:
            L = L / 2
        act = np.array([L @ v - v @ L for v in V])
        M = np.einsum("nij,mij->nm", V, act)
        J2 -= M @ M
    ev = np.linalg.eigvalsh(J2)
    n = [int((abs(ev - j * (j + 1)) < 1e-9).sum()) for j in (0, 1, 2)]
    ok = s[19] > 1e-9 and (len(s) < 21 or s[20] < 1e-9) and n == [6, 9, 5]
    return ok, "at rest to us the 20 kinds are %d of spin 2, %d of spin 1, %d of spin 0; whole turns only" % (
        n[2], n[1], n[0])


def e4d():
    """in a universe that grows by moving through the bulk, free waves thin as a^-4 at any speed"""
    p = crowd(seed=9)
    rho = lambda s: s ** -3 * np.mean(p[:, 0] / s)                                    # E, p and q all fall as 1/s
    if "held" in MUT:                                                                # a mass that stays
        rho = lambda s: s ** -3 * np.mean(np.sqrt((p[:, 1:4] ** 2).sum(1) / s ** 2 + (p[:, 4:] ** 2).sum(1)))
    q2, m2, E = (p[:, 1:4] ** 2).sum(1), (p[:, 4:] ** 2).sum(1), p[:, 0]
    fall = 3 * (np.mean(E) + np.mean(q2 / E) / 3) + np.mean(m2 / E)
    e = math.log(rho(1e4) / rho(1)) / math.log(1e4)
    return abs(e + 4) < 1e-9 and abs(fall - 4 * np.mean(E)) < 1e-9, \
        "free waves thin as a^%.3f in a universe that grows through the bulk, slow ones too: not as dust, a^-3" % e


# ------------------------------------------------------------------ E5 made, or free
def e5a():
    """a wave on a line, whole numbers: with nought before the source starts, all of it is the source's"""
    r = np.random.default_rng(2)
    n, T = 200, 60
    src = np.zeros((T, n), dtype=np.int64)
    src[5:15, 90:110] = r.integers(-9, 9, size=(10, 20))

    def run(u0, u1, s, back=False):
        U = [u0, u1]
        for t in range(1, T - 1):
            now = s[T - 1 - t] if back else s[t]
            U.append(np.roll(U[-1], 1) + np.roll(U[-1], -1) - U[-2] + now)
        return np.array(U)
    o = np.zeros(n, dtype=np.int64)
    pulse = o.copy()
    pulse[40:50] = r.integers(-9, 9, size=10)
    made, full, free = run(o, o, src), run(pulse, np.roll(pulse, 1), src), run(pulse, np.roll(pulse, 1), 0 * src)
    if "leak" in MUT:
        free = free + 1
    late = run(o, o, src, True)[::-1]                                                # same source, ends in nought
    other = made - late
    wave = lambda U: U[2:] - np.roll(U[1:-1], 1, 1) - np.roll(U[1:-1], -1, 1) + U[:-2]
    ok = np.array_equal(full - made, free) and not made[:5].any() and not wave(other).any() and other.any()
    return ok, "field = made by the source + free, exactly; the free part hangs on 'nought before' or 'nought after'"


def weyl_parts(g):
    gi = inverse(g)
    G, _ = gamma(g, gi, 2)
    dG = grad(G)                                                                     # dG[c, a, d, b]
    r1 = np.einsum("encadb->enabcd", dG) + mul(G, G, "ace,edb->abcd", 1)
    Rm = (r1 - np.swapaxes(r1, 4, 5)) % P                                            # R^a_bcd
    R = tr(Rm, "abad->bd")
    s = mul(gi, R, "ab,ab->", 1)
    Rl = mul(g, Rm, "ae,ebcd->abcd", 1)
    S = rat(1, 6) * ((R - rat(1, 14) * mul(g, s, "ab,->ab", 1)) % P) % P              # Schouten
    C = Rl.copy()
    for (a, b), sg in ((("ac", "bd"), -1), (("ad", "bc"), 1), (("bd", "ac"), -1), (("bc", "ad"), 1)):
        C = C + sg * mul(g, S, "%s,%s->abcd" % (a, b), 1)
    return C % P, S, gi, G


def e5b():
    """the travelling curvature C obeys D^A C_ABCD = 5 (D_C S_BD - D_D S_BC): its only source is matter's change"""
    g = rnd((D, D), True)
    C, S, gi, G = weyl_parts(g)
    dC = grad(C)
    for spec in ("fea,fbcd->eabcd", "feb,afcd->eabcd", "fec,abfd->eabcd", "fed,abcf->eabcd"):
        dC = dC - mul(G, C, spec, 0)
    div = mul(gi, dC % P, "ea,eabcd->bcd", 0)
    dS = grad(S) - mul(G, S, "fea,fb->eab", 0) - mul(G, S, "feb,af->eab", 0)         # D_e S_ab
    five = 5 if "count" not in MUT else 4
    want = five * (np.einsum("encbd->enbcd", dS) - np.einsum("endbc->enbcd", dS))
    Om, k, K2 = shape()
    flat = weyl_parts(mul(const(ETA), mul(sinv(Om), sinv(Om), ",->"), "ab,->ab"))[0]
    return zero(div - want) and zero(flat) and not zero(C), \
        "D^A C_ABCD = 5 (D_C S_BD - D_D S_BC), any 8D metric; on the still shape C = 0: no wave in it (mod p)"


# ------------------------------------------------------------------ E6 the whole
def e6a():
    """the two constraints in 7 space directions"""
    g = rnd((D, D), True)
    G, _, _, gi, _ = einstein(g)
    ix = range(1, 8)
    h, beta, N2 = g[..., 1:, 1:], g[..., 0, 1:], (-sinv(gi[..., 0, 0])) % P
    hi = inverse(h, 2)
    Gm, _ = gamma(h, hi, 2, ix)
    db = grad(beta, ix) - mul(Gm, beta, "kij,k->ij", 1)
    kij = HALF * (grad(g, [0])[:, :, 0, 1:, 1:] - db - np.swapaxes(db, 2, 3)) % P      # K_ij = -k_ij/N
    R7 = mul(hi, ricci(h, 0, ix)[0], "ab,ab->", 0)
    kup = mul(hi, kij, "ab,bc->ac", 1)                                               # k^a_c
    k = tr(kup, "aa->")
    sq = mul(kup, kup, "ab,ba->", 0)
    ham = (R7 + (mul(k, k, ",->", 0) - int("sign" not in MUT) * sq) * pow(int(N2[0, 0]), -1, P)) % P
    up = mul(mul(gi, G, "ac,cd->ad", 0), gi, "ad,db->ab", 0)
    c1 = zero(ham - 2 * mul(N2, up[..., 0, 0], ",->", 0))
    M = (kup - mul(const(np.eye(7)), k, "ab,->ab", 1)) % P                            # k^j_i - delta k
    dM = grad(M, ix) + mul(Gm, M, "aeb,bc->eac", 0) - mul(Gm, M, "bec,ab->eac", 0)
    lnN = mul(grad(N2, ix), sinv(N2), "a,->a", 0) * HALF
    mom = tr(dM % P, "aac->c") - mul(lnN, M, "a,ac->c", 0)
    mix = mul(gi, G, "ac,cb->ab", 0)[..., 0, 1:]                                     # G^0_i
    c2 = zero(mom + mul(N2, mix, ",a->a", 0))                                        # k = -N K, n_A = (-N, 0)
    return c1 and c2, \
        "R7 + K^2 - K_ij K^ij = 2 G_nn and D_j(K^j_i - K d^j_i) = -G_ni, any 8D metric: 1 + 7 conditions (mod p)"


def e6b():
    """the metric over shapes: 27 and 1 at every point; and for two sizes 1 and 1"""
    n = 7
    r = np.random.default_rng(6)
    A = r.normal(size=(n, n))
    h = A @ A.T + np.eye(n)
    hi = np.linalg.inv(h)
    pq = [(i, j) for i in range(n) for j in range(i, n)]
    bas = []
    for i, j in pq:
        M = np.zeros((n, n))
        M[i, j] = M[j, i] = 1
        bas.append(M)
    part = 1 / (n - 1) if "part" not in MUT else 1 / (n + 1)
    G = lambda a, b: np.trace(h @ a @ h @ b) - part * np.trace(h @ a) * np.trace(h @ b)   # on the momenta
    Gu = lambda a, b: np.trace(hi @ a @ hi @ b) - np.trace(hi @ a) * np.trace(hi @ b)     # on the shapes' speeds
    sg = []
    for f in (G, Gu):
        e = np.linalg.eigvalsh([[f(a, b) for b in bas] for a in bas])
        sg.append((int((e > 0).sum()), int((e < 0).sum())))
    e = np.linalg.eigvalsh([[3 - 9, -12], [-12, 4 - 16]])                             # ours and the outside, two sizes
    v = Gu(h, h)
    ok = sg == [(27, 1), (27, 1)] and e[0] < 0 < e[1] and abs(v + 42) < 1e-9
    return ok, "metric over shapes at each point: %d plus, %d minus (both ways up); the minus one is the volume" % sg[0]


def e6c():
    """the still shape meets the constraint; and an 8D bulk of two changing sizes runs along that metric's cone"""
    Om, k, K2 = shape()
    Om = rnd(only=OUT)
    h = mul(const(np.eye(7)), mul(sinv(Om), sinv(Om), ",->"), "ab,->ab")
    R, hi, _ = ricci(h, 0, range(1, 8))
    s = mul(hi, R, "ab,ab->", 0)
    dO = grad(Om, OUT)
    lap, sq = tr(grad(dO, OUT), "aa->"), mul(dO, dO, "a,a->")
    want = (12 if "slice" not in MUT else 14) * mul(Om, lap, ",->", 0) - 42 * sq     # = 2 Lambda8 + 16 pi G8 rho(walls)
    p, q = sp.symbols("p q")
    sol = sp.solve([3 * p + 4 * q - 1, 3 * p ** 2 + 4 * q ** 2 - 1], [p, q])
    cone = [sp.simplify(3 * a ** 2 + 4 * b ** 2 - (3 * a + 4 * b) ** 2) for a, b in sol]
    grow = [(sp.N(a, 3), sp.N(b, 3)) for a, b in sol]
    ok = zero(s - want) and cone == [0, 0] and all(a * b < 0 for a, b in grow)
    return ok, "still slice: R7 = 12 Om lap(Om) - 42 |dOm|^2 = 2 Lambda8 + 16 pi G8 rho; empty bulk: ours t^p, " \
               "outside t^q, (p, q) = %s" % grow


# ------------------------------------------------------------------ E7 one light cone
class Forms:
    """double forms in n directions: Lovelock's tensors and what a sharp front feels"""
    def __init__(self, n):
        self.n = n
        self.sets = {q: list(itertools.combinations(range(n), q)) for q in range(n + 1)}
        self.at = {q: {s: i for i, s in enumerate(v)} for q, v in self.sets.items()}
        self.w = {}

    @staticmethod
    def sign(seq):
        return (-1) ** sum(a > b for a, b in itertools.combinations(seq, 2))

    def wedge(self, X, Y, p, q):
        if p + q > self.n:
            return np.zeros((1, 1))
        if (p, q) not in self.w:
            t = np.zeros((len(self.sets[p + q]), len(self.sets[p]), len(self.sets[q])))
            for i, I in enumerate(self.sets[p + q]):
                for A in itertools.combinations(I, p):
                    B = tuple(x for x in I if x not in A)
                    t[i, self.at[p][A], self.at[q][B]] = self.sign(A + B)
            self.w[p, q] = t
        t = self.w[p, q]
        Z = np.einsum("iab,ac->ibc", t, X)
        Z = np.einsum("ibc,bd->icd", Z, Y)
        return np.einsum("icd,jcd->ij", Z, t)

    def star(self, X, q):
        """E^A_B = sum over sets I, J of delta^{A I}_{B J} X^J_I"""
        E = np.zeros((self.n, self.n))
        for i, I in enumerate(self.sets[q]):
            for a in range(self.n):
                if a in I:
                    continue
                full = tuple(sorted((a,) + I))
                for b in full:
                    J = tuple(x for x in full if x != b)
                    E[a, b] += self.sign((a,) + I) * self.sign((b,) + J) * X[self.at[q][J], i]
        return E

    def symbol(self, K, xi, low, coef):
        """the front's matrix on the symmetric t: mixed parts, K = curvature of each pair of directions"""
        n, two = self.n, self.sets[2]
        R = np.diag([K[a, b] for a, b in two])
        R2 = self.wedge(R, R, 2, 2)
        cols = []
        for i in range(n):
            for j in range(i, n):
                t = np.zeros((n, n))
                t[i, j] = t[j, i] = 1                                                # both indices down
                M = np.zeros((len(two), len(two)))
                for r, (a, b) in enumerate(two):
                    for s, (c, d) in enumerate(two):                                 # -(1/2)(..), indices a b raised
                        v = xi[b] * xi[c] * t[a, d] + xi[a] * xi[d] * t[b, c] - xi[a] * xi[c] * t[b, d]
                        M[r, s] = -.5 * (v - xi[b] * xi[d] * t[a, c]) * low[a] * low[b]
                E = coef[0] * self.star(M, 2) * -1
                if coef[1]:
                    E = E - 4 * coef[1] * self.star(self.wedge(M, R, 2, 2), 4)
                if coef[2] and n >= 7:
                    E = E - 12 * coef[2] * self.star(self.wedge(M, R2, 2, 4), 6)
                E = low[:, None] * E
                cols.append([E[a, b] for a in range(n) for b in range(a, n)])
        return np.array(cols).T

    def silent(self, *a):
        """how many t the front does not feel"""
        s = np.linalg.svd(self.symbol(*a), compute_uv=False)
        return int((s < 1e-9 * s[0]).sum()), s


F8, F5 = Forms(8), Forms(5)
LOW = np.array([-1.0] + [1.0] * 7)


def pair_curv(n, K1, K2, K3):
    """0 time, 1 out, the rest round"""
    K = np.full((n, n), float(K3))
    K[0, :] = K[:, 0] = K[1, :] = K[:, 1] = K2
    K[0, 1] = K[1, 0] = K1
    return K


def e7a():
    """Einstein's law: a front off the light cone feels all but the 8 coordinate changes; on it 20 waves run free"""
    K = pair_curv(8, -6 * .3, .3, -.4 * .3)
    on, off = np.array([-3., 2, 0, 0, 2, 1, 0, 0]), np.array([-2., 2, 0, 0, 2, 1, 0, 0])
    c = (1, 0, 0) if "extra" not in MUT else (1, .1, 0)
    a, b = F8.silent(K, on, LOW, c)[0], F8.silent(K, off, LOW, c)[0]
    return (a, b) == (28, 8), "Einstein: %d shakings run free on the light cone, %d off it (coordinates only): %d " \
                              "waves" % (a, b, a - b)


def e7b():
    """with the two further terms: nothing changes on the empty shape, it breaks at a hole"""
    on, side = np.array([-3., 2, 0, 0, 2, 1, 0, 0]), np.array([-1., 0, 1, 0, 0, 0, 0, 0])
    empty = F8.silent(pair_curv(8, -1, -1, -1), on, LOW, (1, .01, .002))[0]
    x = .3 if "no hole" not in MUT else 0.0
    hole = [F8.silent(pair_curv(8, -6 * x - s, x - s, -.4 * x - s), side, LOW, c)[0]
            for s, c in ((0, (1, .01, 0)), (0, (1, 0, .002)), (1, (1, .01, .002)))]
    W = pair_curv(8, -1, -1, -1)                                                     # inside a wall across direction 4
    W[4, :] = W[:, 4] = -1 + .5
    along, across = [F8.silent(W, np.array(v, float), LOW, (1, .01, 0))[0]
                     for v in ((-3, 2, 2, 1, 0, 0, 0, 0), (-1, 0, 0, 0, 1, 0, 0, 0))]
    v2 = (1 + 4 * .01 * -10) / (1 + 4 * .01 * (-6 - 4 * .5))                         # the short formula, across it
    slow = F8.silent(W, np.array([-math.sqrt(v2), 0, 0, 0, 1, 0, 0, 0]), LOW, (1, .01, 0))[0]
    ok = empty == 28 and all(v < 28 for v in hole) and along == 28 and across < 28 and slow > 8
    return ok, "one more term: still %d free off the walls, %d along one; %d across a wall, %s along a hole's face" % (
        empty, along, across, hole)


def weight(n, K, al, be, i, j, a):
    """what a front along a feels of t_ij: 1 + 4 al sum K + 24 be sum K K over disjoint pairs that miss i, j, a"""
    rest = [x for x in range(n) if x not in (i, j, a)]
    pr = list(itertools.combinations(rest, 2))
    s1 = sum(K[p] for p in pr)
    s2 = sum(K[p] * K[q] for p, q in itertools.combinations(pr, 2) if not set(p) & set(q))
    return 1 + 4 * al * s1 + (24 if "cubic" not in MUT else 8) * be * s2


def e7c():
    """the speed squared of a wave along the face, by a short formula and by the full matrix; five dimensions again"""
    out = []
    for F, al, be, x in ((F5, .02, 0, None), (F8, .015, .003, .3)):
        n = F.n
        K = pair_curv(5, -3 * .25, .25, -.25) if n == 5 else pair_curv(8, -6 * x, x, -.4 * x)
        i, j = (3, 4)
        c = weight(n, K, al, be, i, j, 2)
        c = c / weight(n, K, al, be, i, j, 0)
        xi = np.zeros(n)
        xi[0], xi[2] = -math.sqrt(c), 1
        n1 = F.silent(K, xi, LOW[:n], (1, al, be))[0]
        xi[0] *= 1.01
        out.append((c, n1, F.silent(K, xi, LOW[:n], (1, al, be))[0]))
    five = (1 + .08 * -.75) / (1 + .08 * .25)                                        # the record's (1+4aK1)/(1+4aK2)
    ok = abs(out[0][0] - five) < 1e-12 and all(a > b for _, a, b in out) and abs(out[1][0] - 1) > 1e-3
    return ok, "front speed^2 along a hole's face: %.4f in 5D (the record's formula), %.4f in 8D, both found in the " \
               "full matrix" % (out[0][0], out[1][0])


CHECKS = [("E1a", e1a), ("E1b", e1b), ("E1c", e1c), ("E1d", e1d), ("E2a", e2a), ("E2b", e2b), ("E2c", e2c),
          ("E2d", e2d), ("E2e", e2e), ("E3a", e3a), ("E3b", e3b), ("E3c", e3c), ("E3d", e3d), ("E3e", e3e),
          ("E3f", e3f), ("E3g", e3g), ("E3h", e3h), ("E3i", e3i), ("E3j", e3j), ("E3k", e3k), ("E3l", e3l),
          ("E4a", e4a),
          ("E4b", e4b), ("E4c", e4c), ("E4d", e4d), ("E5a", e5a), ("E5b", e5b), ("E6a", e6a), ("E6b", e6b),
          ("E6c", e6c), ("E7a", e7a), ("E7b", e7b), ("E7c", e7c)]
MUTANTS = {"rule": "E1a", "lambda": "E1b", "push": "E1c", "trace": "E1d", "quadratic": "E2a", "unbalanced": "E2b",
           "pull": "E2c", "straight": "E2d", "row": "E2e", "slanted": "E3a", "power": "E3b", "weight": "E3c",
           "curl": "E3d", "stress": "E3e", "square": "E3f", "bent": "E3g", "still wall": "E3h", "free": "E3i",
           "lump": "E3j", "no walls": "E3k", "three sides": "E3l", "heavy": "E4a", "tilted": "E4b", "half": "E4c",
           "held": "E4d",
           "leak": "E5a", "count": "E5b", "sign": "E6a", "part": "E6b", "slice": "E6c", "extra": "E7a",
           "no hole": "E7b", "cubic": "E7c"}


def numbers():
    """SI, for the record's window"""
    G, c, hb = 6.6743e-11, 2.99792458e8, 1.054571817e-34
    lp2 = G * hb / c ** 3
    rows = []
    for ell in (6.67e-10, 8.24e-6, 1.0607e-5):
        for x in (1.53, 6.0):
            l5 = (lp2 * ell) ** (1 / 3)
            a = x * l5
            nor = 2 / 15 * ell * a ** 3
            G8 = G * nor
            l8 = (lp2 * nor) ** (1 / 6)
            s = lambda L: 12 * c ** 4 / (8 * math.pi * G8 * L)
            rows.append((ell, x, l5, a, -21 * (1 / ell ** 2 + 3 / a ** 2), G8, 1 / nor, l8, s(ell), s(a)))
    return rows


def run(name, fn):
    global RNG
    RNG = np.random.default_rng(sum(map(ord, name)))
    try:
        ok, text = fn()
    except (AssertionError, StopIteration, ValueError, ZeroDivisionError) as e:
        ok, text = False, "stopped: %r" % (e,)
    return bool(ok), text


def main():
    if "--mutants" in sys.argv:
        got = 0
        fns = dict(CHECKS)
        for m, c in MUTANTS.items():
            MUT.clear()
            MUT.add(m)
            bad = not run(c, fns[c])[0]
            MUT.clear()
            got += bad
            print("mutant %-11s %s %s" % (m, c, "caught" if bad else "NOT CAUGHT"))
        left = [c for c, _ in CHECKS if c not in MUTANTS.values()]
        print("%d/%d mutants caught; checks without one: %s" % (got, len(MUTANTS), left or "none"))
        return 0 if got == len(MUTANTS) and not left else 1
    good = 0
    for name, fn in CHECKS:
        ok, text = run(name, fn)
        good += ok
        print("%s %s  %s" % ("ok  " if ok else "FAIL", name, text))
    if "--selftest" not in sys.argv:
        print("ell (m)  a/l5  l5 (m)  a (m)  Lambda8 (m^-2)  G8 (SI)  psi0^2 (m^-4)  l8 (m)  our push, a wall's (J/m^6)")
        for r in numbers():
            print("%.3e %.2f " % r[:2] + " ".join("%.3e" % v for v in r[2:]))
    print("wave_sums_753: %d/%d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
